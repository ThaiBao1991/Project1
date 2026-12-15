# Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0

> **Mã khóa:** `k2_ai_llm_scratch` · **Tổng số ngày:** 186 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Lộ trình chuyên sâu nhất biến bạn từ người mới thành người tự xây, huấn luyện, căn chỉnh (SFT/LoRA/Unsloth/DPO/GRPO), chưng cất, giải mã nội tại (Interpretability) và triển khai mô hình AI/LLM chuẩn 2025–2026.

> **Lưu ý phần cứng / môi trường:** Các bài Toán, ML, micrograd, makemore, BPE và Mini-LLM (10M–30M) chạy trực tiếp trên CPU hoặc GPU 6–8GB. | Các bài Triton GPU, FP8, Unsloth 7B+ và Distributed FSDP có đánh dấu `cloud_gpu_recommended` kèm mô phỏng CPU/Colab miễn phí.

# Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học)

## Day 1 — NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số thực.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm) (Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `tensor_memory_lab.py` trực quan hóa strides, transpose zero-copy và đo sai số `fp32` vs `fp16`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `tensor_memory_lab.py` trực quan hóa strides, transpose zero-copy và đo sai số `fp32` vs `fp16`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số thực.
- Bài 2: Triển khai & kiểm chứng Script `tensor_memory_lab.py` trực quan hóa strides, transpose zero-copy và đo sai số `fp32` vs `fp16`
- Sản phẩm đầu ra kiểm chứng: Script `tensor_memory_lab.py` trực quan hóa strides, transpose zero-copy và đo sai số `fp32` vs `fp16`

**Tags:** #k2_ai_llm_scratch #day1 #numpy #tensors #strides #fp16

---

## Day 2 — Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục): Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số thực.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine (Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `einsum_ops.py` cài 8 phép biến đổi tensor thường gặp trong AI nhanh hơn vòng lặp Python ≥ 50×
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `einsum_ops.py` cài 8 phép biến đổi tensor thường gặp trong AI nhanh hơn vòng lặp Python ≥ 50×; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attentio
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.
- Bài 2: Triển khai & kiểm chứng Module `einsum_ops.py` cài 8 phép biến đổi tensor thường gặp trong AI nhanh hơn vòng lặp Python ≥ 50×
- Sản phẩm đầu ra kiểm chứng: Module `einsum_ops.py` cài 8 phép biến đổi tensor thường gặp trong AI nhanh hơn vòng lặp Python ≥ 50×

**Tags:** #k2_ai_llm_scratch #day2 #broadcasting #einsum #vectorization

---

## Day 3 — Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục): Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số thực.; Day 2 (Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)): Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b` (Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phép `matmul`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ tìm kiếm ngữ nghĩa mini `cosine_matcher.py` xếp hạng câu gần nghĩa nhất từ ma trận vector nhúng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ tìm kiếm ngữ nghĩa mini `cosine_matcher.py` xếp hạng câu gần nghĩa nhất từ ma trận vector nhúng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.
- Bài 2: Triển khai & kiểm chứng Bộ tìm kiếm ngữ nghĩa mini `cosine_matcher.py` xếp hạng câu gần nghĩa nhất từ ma trận vector nhúng
- Sản phẩm đầu ra kiểm chứng: Bộ tìm kiếm ngữ nghĩa mini `cosine_matcher.py` xếp hạng câu gần nghĩa nhất từ ma trận vector nhúng

**Tags:** #k2_ai_llm_scratch #day3 #vectors #dot_product #cosine_similarity

---

## Day 4 — Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phép `matmul`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục): Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số thực.; Day 2 (Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)): Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.; Day 3 (Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine): Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA (Hiểu phân rã hạng thấp (Low-Rank Decomposition $W \approx A B$) tiết kiệm tham số thế nào.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `linear_transform_viz.py` vẽ biến đổi lưới điểm 2D qua ma trận và tính FLOPs cho batch `(64, 512) @ (512, 2048)`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `linear_transform_viz.py` vẽ biến đổi lưới điểm 2D qua ma trận và tính FLOPs cho batch `(64, 512) @ (512, 2048)`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phé
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phép `matmul`.
- Bài 2: Triển khai & kiểm chứng Script `linear_transform_viz.py` vẽ biến đổi lưới điểm 2D qua ma trận và tính FLOPs cho batch `(64, 512) @ (512, 2048)`
- Sản phẩm đầu ra kiểm chứng: Script `linear_transform_viz.py` vẽ biến đổi lưới điểm 2D qua ma trận và tính FLOPs cho batch `(64, 512) @ (512, 2048)`

**Tags:** #k2_ai_llm_scratch #day4 #matmul #linear_algebra #flops

---

## Day 5 — Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu phân rã hạng thấp (Low-Rank Decomposition $W \approx A B$) tiết kiệm tham số thế nào.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục): Hiểu tensor nhiều chiều `(B, T, C)` trong RAM, view vs copy và kiểm soát độ chính xác số thực.; Day 2 (Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)): Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.; Day 3 (Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine): Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.; Day 4 (Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`): Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phép `matmul`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Trị Riêng (Eigenvalues), Phân Rã Giá Trị Kỳ Dị (SVD) & PCA Từ Con Số 0 (Tự cài PCA giảm chiều dữ liệu chỉ bằng `np.linalg.svd` và nén ảnh xám giữ 95% năng lượng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `low_rank_approx.py` nén ma trận trọng số $512\times 512$ xuống hạng $r=16$ và đo tỉ lệ nén + sai số tái tạo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `low_rank_approx.py` nén ma trận trọng số $512\times 512$ xuống hạng $r=16$ và đo tỉ lệ nén + sai số tái tạo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu phân rã hạng thấp (Low-Rank Decomposition $W \approx A B$) tiết kiệm tham số thế nào.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu phân rã hạng thấp (Low-Rank Decomposition $W \approx A B$) tiết kiệm tham số thế nào.
- Bài 2: Triển khai & kiểm chứng Script `low_rank_approx.py` nén ma trận trọng số $512\times 512$ xuống hạng $r=16$ và đo tỉ lệ nén + sai số tái tạo
- Sản phẩm đầu ra kiểm chứng: Script `low_rank_approx.py` nén ma trận trọng số $512\times 512$ xuống hạng $r=16$ và đo tỉ lệ nén + sai số tái tạo

**Tags:** #k2_ai_llm_scratch #day5 #matrix_rank #low_rank #lora_math

---

## Day 6 — Trị Riêng (Eigenvalues), Phân Rã Giá Trị Kỳ Dị (SVD) & PCA Từ Con Số 0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài PCA giảm chiều dữ liệu chỉ bằng `np.linalg.svd` và nén ảnh xám giữ 95% năng lượng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)): Quy tắc broadcasting đa chiều và viết phép nhân tensor gọn gàng bằng `einsum` cho attention.; Day 3 (Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine): Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.; Day 4 (Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`): Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phép `matmul`; Day 5 (Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA): Hiểu phân rã hạng thấp (Low-Rank Decomposition $W \approx A B$) tiết kiệm tham số thế nào.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Chuẩn Hóa Vector (L2 Norm, LayerNorm, RMSNorm) & Softmax Ổn Định Số Học (Vì sao `exp(x)` gây tràn số `inf`/`NaN` và kỹ thuật trừ `max(x)` (`log-sum-exp` trick).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `svd_image_compressor.py` nén ảnh ma trận với $k=10, 30, 80$ và vẽ biểu đồ sai số tái tạo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `svd_image_compressor.py` nén ảnh ma trận với $k=10, 30, 80$ và vẽ biểu đồ sai số tái tạo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự cài PCA giảm chiều dữ liệu chỉ bằng `np.linalg.svd` và nén ảnh xám giữ 95% năng lượng.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Trị Riêng (Eigenvalues), Phân Rã Giá Trị Kỳ Dị (SVD) & PCA Từ Con Số 0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài PCA giảm chiều dữ liệu chỉ bằng `np.linalg.svd` và nén ảnh xám giữ 95% năng lượng.
- Bài 2: Triển khai & kiểm chứng Script `svd_image_compressor.py` nén ảnh ma trận với $k=10, 30, 80$ và vẽ biểu đồ sai số tái tạo
- Sản phẩm đầu ra kiểm chứng: Script `svd_image_compressor.py` nén ảnh ma trận với $k=10, 30, 80$ và vẽ biểu đồ sai số tái tạo

**Tags:** #k2_ai_llm_scratch #day6 #svd #eigenvalues #pca

---

## Day 7 — Chuẩn Hóa Vector (L2 Norm, LayerNorm, RMSNorm) & Softmax Ổn Định Số Học
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao `exp(x)` gây tràn số `inf`/`NaN` và kỹ thuật trừ `max(x)` (`log-sum-exp` trick).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 3 (Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine): Ý nghĩa hình học của tích vô hướng trong tìm kiếm ngữ nghĩa (embeddings) và đo góc giữa 2 vector.; Day 4 (Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`): Hiểu trực quan phép xoay/co giãn không gian của ma trận và chi phí tính toán FLOPs của phép `matmul`; Day 5 (Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA): Hiểu phân rã hạng thấp (Low-Rank Decomposition $W \approx A B$) tiết kiệm tham số thế nào.; Day 6 (Trị Riêng (Eigenvalues), Phân Rã Giá Trị Kỳ Dị (SVD) & PCA Từ Con Số 0): Tự cài PCA giảm chiều dữ liệu chỉ bằng `np.linalg.svd` và nén ảnh xám giữ 95% năng lượng.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `stable_math_ops.py` cài `stable_softmax`, `log_softmax` và `rmsnorm` vượt qua test giá trị cực lớn $10^4$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `stable_math_ops.py` cài `stable_softmax`, `log_softmax` và `rmsnorm` vượt qua test giá trị cực lớn $10^4$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao `exp(x)` gây tràn số `inf`/`NaN` và kỹ thuật trừ `max(x)` (`log-sum-exp` trick).
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuẩn Hóa Vector (L2 Norm, LayerNorm, RMSNorm) & Softmax Ổn Định Số Học
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao `exp(x)` gây tràn số `inf`/`NaN` và kỹ thuật trừ `max(x)` (`log-sum-exp` trick).
- Bài 2: Triển khai & kiểm chứng Module `stable_math_ops.py` cài `stable_softmax`, `log_softmax` và `rmsnorm` vượt qua test giá trị cực lớn $10^4$
- Sản phẩm đầu ra kiểm chứng: Module `stable_math_ops.py` cài `stable_softmax`, `log_softmax` và `rmsnorm` vượt qua test giá trị cực lớn $10^4$

**Tags:** #k2_ai_llm_scratch #day7 #softmax #rmsnorm #numerical_stability

---

## Day 8 — Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Giải tích Vi phân, Gradient & Tối ưu hóa | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm giải tích.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến (Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích `grad_checker.py` đối chiếu đạo hàm giải tích và đạo hàm số học sai số $< 10^{-6}$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tiện ích `grad_checker.py` đối chiếu đạo hàm giải tích và đạo hàm số học sai số $< 10^{-6}$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm giải tích.
- Bài 2: Triển khai & kiểm chứng Tiện ích `grad_checker.py` đối chiếu đạo hàm giải tích và đạo hàm số học sai số $< 10^{-6}$
- Sản phẩm đầu ra kiểm chứng: Tiện ích `grad_checker.py` đối chiếu đạo hàm giải tích và đạo hàm số học sai số $< 10^{-6}$

**Tags:** #k2_ai_llm_scratch #day8 #derivatives #gradient_check #calculus

---

## Day 9 — Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Giải tích Vi phân, Gradient & Tối ưu hóa | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)): Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm giải tích.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph) (Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpropagation.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `contour_gradient.py` vẽ đường đồng mức hàm 2 biến và mũi tên bước đi ngược gradient về đáy cực tiểu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `contour_gradient.py` vẽ đường đồng mức hàm 2 biến và mũi tên bước đi ngược gradient về đáy cực tiểu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.
- Bài 2: Triển khai & kiểm chứng Script `contour_gradient.py` vẽ đường đồng mức hàm 2 biến và mũi tên bước đi ngược gradient về đáy cực tiểu
- Sản phẩm đầu ra kiểm chứng: Script `contour_gradient.py` vẽ đường đồng mức hàm 2 biến và mũi tên bước đi ngược gradient về đáy cực tiểu

**Tags:** #k2_ai_llm_scratch #day9 #gradient #jacobian #multivariable

---

## Day 10 — Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Giải tích Vi phân, Gradient & Tối ưu hóa | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpropagation.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)): Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm giải tích.; Day 9 (Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến): Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0 (Hiện tượng dao động khe hẹp, bùng nổ khi LR quá lớn và cách Momentum làm mượt quỹ đạo hội tụ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `manual_chain_rule.py` tính tay và xác minh bằng số đạo hàm 1 biểu thức 6 nút lồng nhau
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `manual_chain_rule.py` tính tay và xác minh bằng số đạo hàm 1 biểu thức 6 nút lồng nhau; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpropagation.
- Bài 2: Triển khai & kiểm chứng Script `manual_chain_rule.py` tính tay và xác minh bằng số đạo hàm 1 biểu thức 6 nút lồng nhau
- Sản phẩm đầu ra kiểm chứng: Script `manual_chain_rule.py` tính tay và xác minh bằng số đạo hàm 1 biểu thức 6 nút lồng nhau

**Tags:** #k2_ai_llm_scratch #day10 #chain_rule #comp_graph #backprop_math

---

## Day 11 — Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Giải tích Vi phân, Gradient & Tối ưu hóa | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiện tượng dao động khe hẹp, bùng nổ khi LR quá lớn và cách Momentum làm mượt quỹ đạo hội tụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)): Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm giải tích.; Day 9 (Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến): Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.; Day 10 (Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)): Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpropagation.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: RMSProp, Adam & AdamW (Decoupled Weight Decay) — Bộ Tối Ưu Chuẩn Của LLM (Cơ chế ước lượng moment bậc 1/bậc 2, hiệu chỉnh bias và vì sao AdamW tốt hơn L2 regularization trong Adam.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `optimizer_race.py` so sánh số vòng hội tụ của GD, SGD và Momentum trên hàm Rosenbrock
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `optimizer_race.py` so sánh số vòng hội tụ của GD, SGD và Momentum trên hàm Rosenbrock; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiện tượng dao động khe hẹp, bùng nổ khi LR quá lớn và cách Momentum làm mượt quỹ đạo hội
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiện tượng dao động khe hẹp, bùng nổ khi LR quá lớn và cách Momentum làm mượt quỹ đạo hội tụ.
- Bài 2: Triển khai & kiểm chứng Lab `optimizer_race.py` so sánh số vòng hội tụ của GD, SGD và Momentum trên hàm Rosenbrock
- Sản phẩm đầu ra kiểm chứng: Lab `optimizer_race.py` so sánh số vòng hội tụ của GD, SGD và Momentum trên hàm Rosenbrock

**Tags:** #k2_ai_llm_scratch #day11 #gradient_descent #sgd #momentum

---

## Day 12 — RMSProp, Adam & AdamW (Decoupled Weight Decay) — Bộ Tối Ưu Chuẩn Của LLM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Giải tích Vi phân, Gradient & Tối ưu hóa | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế ước lượng moment bậc 1/bậc 2, hiệu chỉnh bias và vì sao AdamW tốt hơn L2 regularization trong Adam.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)): Tính đạo hàm xấp xỉ trung tâm `(f(x+h)-f(x-h))/(2h)` để tự kiểm chứng công thức đạo hàm giải tích.; Day 9 (Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến): Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.; Day 10 (Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)): Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpropagation.; Day 11 (Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0): Hiện tượng dao động khe hẹp, bùng nổ khi LR quá lớn và cách Momentum làm mượt quỹ đạo hội tụ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Lịch Trình Learning Rate: Warmup Tuyến Tính, Cosine Decay & Gradient Clipping (Tại sao mọi mô hình Transformer đều cần Warmup đầu trận và cắt chuẩn gradient (`clip_grad_norm`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_adamw.py` tự cài AdamW bằng NumPy thuần và huấn luyện hồi quy phi tuyến hội tụ mượt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_adamw.py` tự cài AdamW bằng NumPy thuần và huấn luyện hồi quy phi tuyến hội tụ mượt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế ước lượng moment bậc 1/bậc 2, hiệu chỉnh bias và vì sao AdamW tốt hơn L2 regulariza
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: RMSProp, Adam & AdamW (Decoupled Weight Decay) — Bộ Tối Ưu Chuẩn Của LLM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế ước lượng moment bậc 1/bậc 2, hiệu chỉnh bias và vì sao AdamW tốt hơn L2 regularization trong Adam.
- Bài 2: Triển khai & kiểm chứng Module `my_adamw.py` tự cài AdamW bằng NumPy thuần và huấn luyện hồi quy phi tuyến hội tụ mượt
- Sản phẩm đầu ra kiểm chứng: Module `my_adamw.py` tự cài AdamW bằng NumPy thuần và huấn luyện hồi quy phi tuyến hội tụ mượt

**Tags:** #k2_ai_llm_scratch #day12 #adam #adamw #weight_decay

---

## Day 13 — Lịch Trình Learning Rate: Warmup Tuyến Tính, Cosine Decay & Gradient Clipping
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Giải tích Vi phân, Gradient & Tối ưu hóa | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tại sao mọi mô hình Transformer đều cần Warmup đầu trận và cắt chuẩn gradient (`clip_grad_norm`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến): Vì sao vector gradient chỉ hướng tăng nhanh nhất và hướng ngược gradient giảm hàm mất mát.; Day 10 (Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)): Truyền ngược đạo hàm qua các phép cộng, nhân, lũy thừa, `exp`, `tanh` — cốt lõi của Backpropagation.; Day 11 (Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0): Hiện tượng dao động khe hẹp, bùng nổ khi LR quá lớn và cách Momentum làm mượt quỹ đạo hội tụ.; Day 12 (RMSProp, Adam & AdamW (Decoupled Weight Decay) — Bộ Tối Ưu Chuẩn Của LLM): Cơ chế ước lượng moment bậc 1/bậc 2, hiệu chỉnh bias và vì sao AdamW tốt hơn L2 regularization trong
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `lr_scheduler_viz.py` vẽ đường cong Warmup + Cosine Decay và mô phỏng chặn bước nhảy gradient đột biến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `lr_scheduler_viz.py` vẽ đường cong Warmup + Cosine Decay và mô phỏng chặn bước nhảy gradient đột biến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tại sao mọi mô hình Transformer đều cần Warmup đầu trận và cắt chuẩn gradient (`clip_grad_
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lịch Trình Learning Rate: Warmup Tuyến Tính, Cosine Decay & Gradient Clipping
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tại sao mọi mô hình Transformer đều cần Warmup đầu trận và cắt chuẩn gradient (`clip_grad_norm`).
- Bài 2: Triển khai & kiểm chứng Module `lr_scheduler_viz.py` vẽ đường cong Warmup + Cosine Decay và mô phỏng chặn bước nhảy gradient đột biến
- Sản phẩm đầu ra kiểm chứng: Module `lr_scheduler_viz.py` vẽ đường cong Warmup + Cosine Decay và mô phỏng chặn bước nhảy gradient đột biến

**Tags:** #k2_ai_llm_scratch #day13 #lr_schedule #warmup #cosine_decay #grad_clip

---

## Day 14 — Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t | x_{<t})$.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming (Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ lọc văn bản `naive_bayes_scratch.py` tự cài từ 0 phân loại email spam/ham bằng log-probability
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ lọc văn bản `naive_bayes_scratch.py` tự cài từ 0 phân loại email spam/ham bằng log-probability; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t | x_{<t})$.
- Bài 2: Triển khai & kiểm chứng Bộ lọc văn bản `naive_bayes_scratch.py` tự cài từ 0 phân loại email spam/ham bằng log-probability
- Sản phẩm đầu ra kiểm chứng: Bộ lọc văn bản `naive_bayes_scratch.py` tự cài từ 0 phân loại email spam/ham bằng log-probability

**Tags:** #k2_ai_llm_scratch #day14 #probability #bayes #log_prob

---

## Day 15 — Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0): Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t | x_{<t})
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL) (Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất từ tiếp theo.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `init_variance_lab.py` mô phỏng mạng 20 tầng để chứng minh phương sai ổn định với Kaiming/Xavier init
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `init_variance_lab.py` mô phỏng mạng 20 tầng để chứng minh phương sai ổn định với Kaiming/Xavier init; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.
- Bài 2: Triển khai & kiểm chứng Script `init_variance_lab.py` mô phỏng mạng 20 tầng để chứng minh phương sai ổn định với Kaiming/Xavier init
- Sản phẩm đầu ra kiểm chứng: Script `init_variance_lab.py` mô phỏng mạng 20 tầng để chứng minh phương sai ổn định với Kaiming/Xavier init

**Tags:** #k2_ai_llm_scratch #day15 #gaussian #xavier_init #kaiming_init

---

## Day 16 — Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất từ tiếp theo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0): Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t | x_{<t}); Day 15 (Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming): Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM (Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo độ 'bối rối' của AI.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mle_fit_demo.py` ước lượng tham số phân phối bằng tối ưu hóa NLL và đối chiếu kết quả giải tích
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mle_fit_demo.py` ước lượng tham số phân phối bằng tối ưu hóa NLL và đối chiếu kết quả giải tích; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất từ tiếp theo.
- Bài 2: Triển khai & kiểm chứng Script `mle_fit_demo.py` ước lượng tham số phân phối bằng tối ưu hóa NLL và đối chiếu kết quả giải tích
- Sản phẩm đầu ra kiểm chứng: Script `mle_fit_demo.py` ước lượng tham số phân phối bằng tối ưu hóa NLL và đối chiếu kết quả giải tích

**Tags:** #k2_ai_llm_scratch #day16 #mle #nll #statistics

---

## Day 17 — Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo độ 'bối rối' của AI.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0): Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t | x_{<t}); Day 15 (Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming): Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.; Day 16 (Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)): Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO (Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình gốc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `info_theory_metrics.py` tính Entropy, Cross-Entropy và Perplexity cho bảng xác suất dự đoán từ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `info_theory_metrics.py` tính Entropy, Cross-Entropy và Perplexity cho bảng xác suất dự đoán từ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo độ 'bối rối' của AI.
- Bài 2: Triển khai & kiểm chứng Module `info_theory_metrics.py` tính Entropy, Cross-Entropy và Perplexity cho bảng xác suất dự đoán từ
- Sản phẩm đầu ra kiểm chứng: Module `info_theory_metrics.py` tính Entropy, Cross-Entropy và Perplexity cho bảng xác suất dự đoán từ

**Tags:** #k2_ai_llm_scratch #day17 #entropy #cross_entropy #perplexity

---

## Day 18 — KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0): Hiểu xác suất hậu nghiệm $P(y|x)$ và vì sao mô hình ngôn ngữ thực chất là ước lượng $P(x_t | x_{<t}); Day 15 (Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming): Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.; Day 16 (Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)): Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất t; Day 17 (Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM): Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo (Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `kl_penalty_demo.py` tính $D_{KL}(P \| Q)$ bằng tay và minh họa tác dụng giữ ổn định khi căn chỉnh AI
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `kl_penalty_demo.py` tính $D_{KL}(P \| Q)$ bằng tay và minh họa tác dụng giữ ổn định khi căn chỉnh AI; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình gốc.
- Bài 2: Triển khai & kiểm chứng Script `kl_penalty_demo.py` tính $D_{KL}(P \| Q)$ bằng tay và minh họa tác dụng giữ ổn định khi căn chỉnh AI
- Sản phẩm đầu ra kiểm chứng: Script `kl_penalty_demo.py` tính $D_{KL}(P \| Q)$ bằng tay và minh họa tác dụng giữ ổn định khi căn chỉnh AI

**Tags:** #k2_ai_llm_scratch #day18 #kl_divergence #information_theory #alignment_math

---

## Day 19 — Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming): Vì sao khởi tạo trọng số quá lớn hay quá nhỏ làm chết gradient ngay từ bước đầu tiên.; Day 16 (Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)): Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất t; Day 17 (Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM): Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo ; Day 18 (KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO): Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan (Tránh ngộ nhận cải tiến giả (noise) khi so sánh 2 mô hình AI bằng Bootstrap confidence interval.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `token_samplers.py` tự cài Greedy, Temperature, Top-k, Top-p và so sánh phân phối đầu ra
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `token_samplers.py` tự cài Greedy, Temperature, Top-k, Top-p và so sánh phân phối đầu ra; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ.
- Bài 2: Triển khai & kiểm chứng Module `token_samplers.py` tự cài Greedy, Temperature, Top-k, Top-p và so sánh phân phối đầu ra
- Sản phẩm đầu ra kiểm chứng: Module `token_samplers.py` tự cài Greedy, Temperature, Top-k, Top-p và so sánh phân phối đầu ra

**Tags:** #k2_ai_llm_scratch #day19 #temperature #top_p #top_k #sampling

---

## Day 20 — Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh ngộ nhận cải tiến giả (noise) khi so sánh 2 mô hình AI bằng Bootstrap confidence interval.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)): Chứng minh tối thiểu hóa MSE chính là MLE dưới nhiễu Gaussian và tối thiểu hóa NLL là học xác suất t; Day 17 (Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM): Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo ; Day 18 (KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO): Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình g; Day 19 (Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo): Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Trực Quan Hóa Toán AI: Đường Cong Loss, Histogram Gradient & Bản Đồ Nhiệt Attention (Dùng `matplotlib` xây bảng điều khiển theo dõi sức khỏe huấn luyện mạng nơ-ron.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `bootstrap_eval.py` tính khoảng tin cậy 95% độ chính xác của 2 mô hình trên tập test nhỏ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `bootstrap_eval.py` tính khoảng tin cậy 95% độ chính xác của 2 mô hình trên tập test nhỏ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh ngộ nhận cải tiến giả (noise) khi so sánh 2 mô hình AI bằng Bootstrap confidence int
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh ngộ nhận cải tiến giả (noise) khi so sánh 2 mô hình AI bằng Bootstrap confidence interval.
- Bài 2: Triển khai & kiểm chứng Script `bootstrap_eval.py` tính khoảng tin cậy 95% độ chính xác của 2 mô hình trên tập test nhỏ
- Sản phẩm đầu ra kiểm chứng: Script `bootstrap_eval.py` tính khoảng tin cậy 95% độ chính xác của 2 mô hình trên tập test nhỏ

**Tags:** #k2_ai_llm_scratch #day20 #bootstrap #hypothesis_testing #evaluation

---

## Day 21 — Trực Quan Hóa Toán AI: Đường Cong Loss, Histogram Gradient & Bản Đồ Nhiệt Attention
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng `matplotlib` xây bảng điều khiển theo dõi sức khỏe huấn luyện mạng nơ-ron.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 17 (Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM): Ý nghĩa số bit trung bình để mã hóa thông tin và vì sao Perplexity = $\exp(\text{CrossEntropy})$ đo ; Day 18 (KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO): Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình g; Day 19 (Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo): Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ.; Day 20 (Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan): Tránh ngộ nhận cải tiến giả (noise) khi so sánh 2 mô hình AI bằng Bootstrap confidence interval.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng Toán Học AI Bằng Code (Tổng hợp Đại số tuyến tính, Giải tích Gradient, AdamW, Cross-Entropy, KL-Divergence và Sampling.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `train_diagnostics_plot.py` vẽ biểu đồ Train/Val Loss, phân phối gradient từng tầng và heatmap 8×8
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `train_diagnostics_plot.py` vẽ biểu đồ Train/Val Loss, phân phối gradient từng tầng và heatmap 8×8; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng `matplotlib` xây bảng điều khiển theo dõi sức khỏe huấn luyện mạng nơ-ron.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Trực Quan Hóa Toán AI: Đường Cong Loss, Histogram Gradient & Bản Đồ Nhiệt Attention
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `matplotlib` xây bảng điều khiển theo dõi sức khỏe huấn luyện mạng nơ-ron.
- Bài 2: Triển khai & kiểm chứng Module `train_diagnostics_plot.py` vẽ biểu đồ Train/Val Loss, phân phối gradient từng tầng và heatmap 8×8
- Sản phẩm đầu ra kiểm chứng: Module `train_diagnostics_plot.py` vẽ biểu đồ Train/Val Loss, phân phối gradient từng tầng và heatmap 8×8

**Tags:** #k2_ai_llm_scratch #day21 #matplotlib #diagnostics #attention_heatmap

---

## Day 22 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng Toán Học AI Bằng Code
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) | Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp Đại số tuyến tính, Giải tích Gradient, AdamW, Cross-Entropy, KL-Divergence và Sampling.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO): Đo khoảng cách bất đối xứng giữa 2 phân phối xác suất để phạt mô hình AI không trôi quá xa mô hình g; Day 19 (Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo): Cách biến logits đầu ra thành văn bản sáng tạo hay chính xác mà không rơi vào vòng lặp chữ.; Day 20 (Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan): Tránh ngộ nhận cải tiến giả (noise) khi so sánh 2 mô hình AI bằng Bootstrap confidence interval.; Day 21 (Trực Quan Hóa Toán AI: Đường Cong Loss, Histogram Gradient & Bản Đồ Nhiệt Attention): Dùng `matplotlib` xây bảng điều khiển theo dõi sức khỏe huấn luyện mạng nơ-ron.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ 20 bài toán ngắn có đáp án chi tiết + kiểm thử toàn bộ thư viện `math_ai_kit.py` tự viết
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ 20 bài toán ngắn có đáp án chi tiết + kiểm thử toàn bộ thư viện `math_ai_kit.py` tự viết; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp Đại số tuyến tính, Giải tích Gradient, AdamW, Cross-Entropy, KL-Divergence và Sam
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng Toán Học AI Bằng Code
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp Đại số tuyến tính, Giải tích Gradient, AdamW, Cross-Entropy, KL-Divergence và Sampling.
- Bài 2: Triển khai & kiểm chứng Bộ 20 bài toán ngắn có đáp án chi tiết + kiểm thử toàn bộ thư viện `math_ai_kit.py` tự viết
- Sản phẩm đầu ra kiểm chứng: Bộ 20 bài toán ngắn có đáp án chi tiết + kiểm thử toàn bộ thư viện `math_ai_kit.py` tự viết

**Tags:** #k2_ai_llm_scratch #day22 #review #math_for_ai #numpy

---

# Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng

## Day 23 — Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước khi chia tập.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn` (Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `leak_free_split.py` chứng minh sự chênh lệch điểm giả tạo khi fit scaler trên toàn tập vs chỉ tập train
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `leak_free_split.py` chứng minh sự chênh lệch điểm giả tạo khi fit scaler trên toàn tập vs chỉ tập train; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước khi chia tập.
- Bài 2: Triển khai & kiểm chứng Pipeline `leak_free_split.py` chứng minh sự chênh lệch điểm giả tạo khi fit scaler trên toàn tập vs chỉ tập train
- Sản phẩm đầu ra kiểm chứng: Pipeline `leak_free_split.py` chứng minh sự chênh lệch điểm giả tạo khi fit scaler trên toàn tập vs chỉ tập train

**Tags:** #k2_ai_llm_scratch #day23 #bias_variance #data_leakage #ml_basics

---

## Day 24 — Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage): Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước khi chia tập
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng (Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi phí kinh doanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `housing_regressor.py` tự cài hồi quy tuyến tính gradient descent và đối chiếu `Ridge`/`Lasso` sklearn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `housing_regressor.py` tự cài hồi quy tuyến tính gradient descent và đối chiếu `Ridge`/`Lasso` sklearn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.
- Bài 2: Triển khai & kiểm chứng Module `housing_regressor.py` tự cài hồi quy tuyến tính gradient descent và đối chiếu `Ridge`/`Lasso` sklearn
- Sản phẩm đầu ra kiểm chứng: Module `housing_regressor.py` tự cài hồi quy tuyến tính gradient descent và đối chiếu `Ridge`/`Lasso` sklearn

**Tags:** #k2_ai_llm_scratch #day24 #linear_regression #ridge #lasso

---

## Day 25 — Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi phí kinh doanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage): Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước khi chia tập; Day 24 (Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`): Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: `scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng (Đóng gói toàn bộ xử lý thiếu dữ liệu, mã hóa hạng mục và mô hình thành 1 đối tượng xuất/nhập gọn sạch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `fraud_threshold_tuner.py` vẽ đường cong PR/ROC và tối ưu ngưỡng phân loại theo F1/chi phí
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `fraud_threshold_tuner.py` vẽ đường cong PR/ROC và tối ưu ngưỡng phân loại theo F1/chi phí; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi phí kinh doanh.
- Bài 2: Triển khai & kiểm chứng Script `fraud_threshold_tuner.py` vẽ đường cong PR/ROC và tối ưu ngưỡng phân loại theo F1/chi phí
- Sản phẩm đầu ra kiểm chứng: Script `fraud_threshold_tuner.py` vẽ đường cong PR/ROC và tối ưu ngưỡng phân loại theo F1/chi phí

**Tags:** #k2_ai_llm_scratch #day25 #logistic_regression #roc_auc #imbalanced

---

## Day 26 — `scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói toàn bộ xử lý thiếu dữ liệu, mã hóa hạng mục và mô hình thành 1 đối tượng xuất/nhập gọn sạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage): Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước khi chia tập; Day 24 (Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`): Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.; Day 25 (Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng): Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi phí kinh 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Cây Quyết Định (Gini/Entropy) & Rừng Ngẫu Nhiên (Random Forest) (Tự cài thuật toán tách nút theo Entropy/Information Gain và hiểu cơ chế Bagging giảm phương sai.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `tabular_churn_pipeline.py` chạy 5-fold Stratified CV và lưu mô hình bằng `joblib`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `tabular_churn_pipeline.py` chạy 5-fold Stratified CV và lưu mô hình bằng `joblib`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói toàn bộ xử lý thiếu dữ liệu, mã hóa hạng mục và mô hình thành 1 đối tượng xuất/nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói toàn bộ xử lý thiếu dữ liệu, mã hóa hạng mục và mô hình thành 1 đối tượng xuất/nhập gọn sạch.
- Bài 2: Triển khai & kiểm chứng Pipeline `tabular_churn_pipeline.py` chạy 5-fold Stratified CV và lưu mô hình bằng `joblib`
- Sản phẩm đầu ra kiểm chứng: Pipeline `tabular_churn_pipeline.py` chạy 5-fold Stratified CV và lưu mô hình bằng `joblib`

**Tags:** #k2_ai_llm_scratch #day26 #sklearn #pipeline #cross_validation

---

## Day 27 — Cây Quyết Định (Gini/Entropy) & Rừng Ngẫu Nhiên (Random Forest)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài thuật toán tách nút theo Entropy/Information Gain và hiểu cơ chế Bagging giảm phương sai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage): Nhận diện Overfitting/Underfitting và các lỗi rò rỉ dữ liệu kín đáo khi chuẩn hóa trước khi chia tập; Day 24 (Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`): Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.; Day 25 (Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng): Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi phí kinh ; Day 26 (`scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng): Đóng gói toàn bộ xử lý thiếu dữ liệu, mã hóa hạng mục và mô hình thành 1 đối tượng xuất/nhập gọn sạc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: KNN, Cây KD-Tree & Support Vector Machine (Margin & Kernel Trick) (Hiểu siêu phẳng lề cực đại, ảnh hưởng của chuẩn hóa đặc trưng lên khoảng cách và kernel RBF.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_decision_tree.py` tự cài cây phân loại 2 chiều và so sánh độ ổn định với `RandomForestClassifier`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_decision_tree.py` tự cài cây phân loại 2 chiều và so sánh độ ổn định với `RandomForestClassifier`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự cài thuật toán tách nút theo Entropy/Information Gain và hiểu cơ chế Bagging giảm phươn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cây Quyết Định (Gini/Entropy) & Rừng Ngẫu Nhiên (Random Forest)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài thuật toán tách nút theo Entropy/Information Gain và hiểu cơ chế Bagging giảm phương sai.
- Bài 2: Triển khai & kiểm chứng Module `my_decision_tree.py` tự cài cây phân loại 2 chiều và so sánh độ ổn định với `RandomForestClassifier`
- Sản phẩm đầu ra kiểm chứng: Module `my_decision_tree.py` tự cài cây phân loại 2 chiều và so sánh độ ổn định với `RandomForestClassifier`

**Tags:** #k2_ai_llm_scratch #day27 #decision_tree #random_forest #bagging

---

## Day 28 — KNN, Cây KD-Tree & Support Vector Machine (Margin & Kernel Trick)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu siêu phẳng lề cực đại, ảnh hưởng của chuẩn hóa đặc trưng lên khoảng cách và kernel RBF.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 24 (Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`): Ý nghĩa hình học của phạt L1 tạo trọng số thưa (chọn đặc trưng) vs L2 co nhỏ trọng số.; Day 25 (Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng): Vì sao Accuracy vô nghĩa trên bài toán gian lận 1% và cách chọn ngưỡng quyết định theo chi phí kinh ; Day 26 (`scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng): Đóng gói toàn bộ xử lý thiếu dữ liệu, mã hóa hạng mục và mô hình thành 1 đối tượng xuất/nhập gọn sạc; Day 27 (Cây Quyết Định (Gini/Entropy) & Rừng Ngẫu Nhiên (Random Forest)): Tự cài thuật toán tách nút theo Entropy/Information Gain và hiểu cơ chế Bagging giảm phương sai.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `boundary_visualizer.py` vẽ ranh giới quyết định của KNN, Linear SVM và RBF SVM trên dữ liệu phi tuyến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `boundary_visualizer.py` vẽ ranh giới quyết định của KNN, Linear SVM và RBF SVM trên dữ liệu phi tuyến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu siêu phẳng lề cực đại, ảnh hưởng của chuẩn hóa đặc trưng lên khoảng cách và kernel RB
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: KNN, Cây KD-Tree & Support Vector Machine (Margin & Kernel Trick)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu siêu phẳng lề cực đại, ảnh hưởng của chuẩn hóa đặc trưng lên khoảng cách và kernel RBF.
- Bài 2: Triển khai & kiểm chứng Script `boundary_visualizer.py` vẽ ranh giới quyết định của KNN, Linear SVM và RBF SVM trên dữ liệu phi tuyến
- Sản phẩm đầu ra kiểm chứng: Script `boundary_visualizer.py` vẽ ranh giới quyết định của KNN, Linear SVM và RBF SVM trên dữ liệu phi tuyến

**Tags:** #k2_ai_llm_scratch #day28 #svm #knn #kernel_trick

---

## Day 29 — Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping (Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SHAP`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mini_gbdt.py` tự cài Gradient Boosting hồi quy trong ~70 dòng Python và xem lỗi giảm qua từng cây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mini_gbdt.py` tự cài Gradient Boosting hồi quy trong ~70 dòng Python và xem lỗi giảm qua từng cây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.
- Bài 2: Triển khai & kiểm chứng Script `mini_gbdt.py` tự cài Gradient Boosting hồi quy trong ~70 dòng Python và xem lỗi giảm qua từng cây
- Sản phẩm đầu ra kiểm chứng: Script `mini_gbdt.py` tự cài Gradient Boosting hồi quy trong ~70 dòng Python và xem lỗi giảm qua từng cây

**Tags:** #k2_ai_llm_scratch #day29 #gradient_boosting #gbdt #residuals

---

## Day 30 — Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SHAP`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)): Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding (Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Notebook/Script `credit_risk_gbdt.py` so sánh 3 thư viện boosting và xuất top-10 đặc trưng SHAP
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Notebook/Script `credit_risk_gbdt.py` so sánh 3 thư viện boosting và xuất top-10 đặc trưng SHAP; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hìn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SHAP`.
- Bài 2: Triển khai & kiểm chứng Notebook/Script `credit_risk_gbdt.py` so sánh 3 thư viện boosting và xuất top-10 đặc trưng SHAP
- Sản phẩm đầu ra kiểm chứng: Notebook/Script `credit_risk_gbdt.py` so sánh 3 thư viện boosting và xuất top-10 đặc trưng SHAP

**Tags:** #k2_ai_llm_scratch #day30 #xgboost #lightgbm #catboost #shap

---

## Day 31 — Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)): Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.; Day 30 (Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping): Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SH
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering (Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `fe_toolbox.py` bổ sung 12 đặc trưng mới giúp tăng điểm CV của mô hình dự báo bán lẻ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `fe_toolbox.py` bổ sung 12 đặc trưng mới giúp tăng điểm CV của mô hình dự báo bán lẻ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.
- Bài 2: Triển khai & kiểm chứng Module `fe_toolbox.py` bổ sung 12 đặc trưng mới giúp tăng điểm CV của mô hình dự báo bán lẻ
- Sản phẩm đầu ra kiểm chứng: Module `fe_toolbox.py` bổ sung 12 đặc trưng mới giúp tăng điểm CV của mô hình dự báo bán lẻ

**Tags:** #k2_ai_llm_scratch #day31 #feature_engineering #target_encoding

---

## Day 32 — Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)): Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.; Day 30 (Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping): Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SH; Day 31 (Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding): Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`) (Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `customer_segmenter.py` tự cài K-Means++ bằng NumPy và phân nhóm khách hàng RFM
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `customer_segmenter.py` tự cài K-Means++ bằng NumPy và phân nhóm khách hàng RFM; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.
- Bài 2: Triển khai & kiểm chứng Module `customer_segmenter.py` tự cài K-Means++ bằng NumPy và phân nhóm khách hàng RFM
- Sản phẩm đầu ra kiểm chứng: Module `customer_segmenter.py` tự cài K-Means++ bằng NumPy và phân nhóm khách hàng RFM

**Tags:** #k2_ai_llm_scratch #day32 #kmeans #dbscan #clustering

---

## Day 33 — Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)): Hiểu cách mỗi cây nhỏ mới sửa lỗi của tổng các cây trước theo hướng đạo hàm hàm mất mát.; Day 30 (Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping): Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SH; Day 31 (Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding): Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.; Day 32 (Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering): Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA (Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightGBM có đặc trưng trễ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `sensor_anomaly_detector.py` cài Isolation Forest phát hiện điểm dị biệt và xuất cảnh báo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `sensor_anomaly_detector.py` cài Isolation Forest phát hiện điểm dị biệt và xuất cảnh báo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.
- Bài 2: Triển khai & kiểm chứng Script `sensor_anomaly_detector.py` cài Isolation Forest phát hiện điểm dị biệt và xuất cảnh báo
- Sản phẩm đầu ra kiểm chứng: Script `sensor_anomaly_detector.py` cài Isolation Forest phát hiện điểm dị biệt và xuất cảnh báo

**Tags:** #k2_ai_llm_scratch #day33 #umap #isolation_forest #anomaly_detection

---

## Day 34 — Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightGBM có đặc trưng trễ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping): Xử lý biến phân loại tự nhiên, đặt early stopping trên tập validation và giải thích mô hình bằng `SH; Day 31 (Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding): Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.; Day 32 (Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering): Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.; Day 33 (Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)): Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow` (Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `demand_forecaster.py` chạy walk-forward validation dự báo nhu cầu 14 ngày tới
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `demand_forecaster.py` chạy walk-forward validation dự báo nhu cầu 14 ngày tới; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightG
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian
- Bài 2: so sánh mô hình thống kê ARIMA với LightGBM có đặc trưng trễ.
- Sản phẩm đầu ra kiểm chứng: Module `demand_forecaster.py` chạy walk-forward validation dự báo nhu cầu 14 ngày tới

**Tags:** #k2_ai_llm_scratch #day34 #time_series #walk_forward #sarima

---

## Day 35 — Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding): Tạo đặc trưng chu kỳ sin/cos, thống kê nhóm out-of-fold không rò rỉ và lựa chọn đặc trưng.; Day 32 (Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering): Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.; Day 33 (Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)): Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.; Day 34 (Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA): Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightGBM có đặc 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble) (Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều họ mô hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `optuna_mlflow_run.py` chạy 30 trial tối ưu LightGBM và lưu model tốt nhất vào MLflow cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `optuna_mlflow_run.py` chạy 30 trial tối ưu LightGBM và lưu model tốt nhất vào MLflow cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.
- Bài 2: Triển khai & kiểm chứng Script `optuna_mlflow_run.py` chạy 30 trial tối ưu LightGBM và lưu model tốt nhất vào MLflow cục bộ
- Sản phẩm đầu ra kiểm chứng: Script `optuna_mlflow_run.py` chạy 30 trial tối ưu LightGBM và lưu model tốt nhất vào MLflow cục bộ

**Tags:** #k2_ai_llm_scratch #day35 #optuna #mlflow #hyperparameter_tuning

---

## Day 36 — Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều họ mô hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering): Chọn số cụm bằng Elbow/Silhouette và dùng DBSCAN tìm cụm hình dáng bất kỳ kèm lọc nhiễu.; Day 33 (Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)): Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.; Day 34 (Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA): Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightGBM có đặc ; Day 35 (Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`): Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower) (Phân rã ma trận người dùng–sản phẩm xử lý cold-start và đánh giá bằng NDCG@K / Recall@K.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `calibrated_stacker.py` kết hợp Logistic + LightGBM + RandomForest giảm Brier Score trên tập kiểm định
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `calibrated_stacker.py` kết hợp Logistic + LightGBM + RandomForest giảm Brier Score trên tập kiểm định; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều họ mô hình.
- Bài 2: Triển khai & kiểm chứng Script `calibrated_stacker.py` kết hợp Logistic + LightGBM + RandomForest giảm Brier Score trên tập kiểm định
- Sản phẩm đầu ra kiểm chứng: Script `calibrated_stacker.py` kết hợp Logistic + LightGBM + RandomForest giảm Brier Score trên tập kiểm định

**Tags:** #k2_ai_llm_scratch #day36 #calibration #stacking #ensemble

---

## Day 37 — Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân rã ma trận người dùng–sản phẩm xử lý cold-start và đánh giá bằng NDCG@K / Recall@K.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)): Trực quan hóa cụm dữ liệu nhiều chiều và phát hiện giao dịch/cảm biến bất thường không cần nhãn.; Day 34 (Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA): Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightGBM có đặc ; Day 35 (Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`): Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.; Day 36 (Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)): Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều họ mô hình.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Dự Án Nhỏ Chương 2: Hệ Thống Dự Báo & Giải Thích Rủi Ro Hoàn Chỉnh (Kết nối tiền xử lý, Feature Engineering, Optuna, SHAP và API dự đoán đơn giản.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `movie_recommender_svd.py` gợi ý phim theo lịch sử đánh giá và đo Recall@10
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `movie_recommender_svd.py` gợi ý phim theo lịch sử đánh giá và đo Recall@10; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân rã ma trận người dùng–sản phẩm xử lý cold-start và đánh giá bằng NDCG@K / Recall@K.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân rã ma trận người dùng–sản phẩm xử lý cold-start và đánh giá bằng NDCG@K / Recall@K.
- Bài 2: Triển khai & kiểm chứng Engine `movie_recommender_svd.py` gợi ý phim theo lịch sử đánh giá và đo Recall@10
- Sản phẩm đầu ra kiểm chứng: Engine `movie_recommender_svd.py` gợi ý phim theo lịch sử đánh giá và đo Recall@10

**Tags:** #k2_ai_llm_scratch #day37 #recommender #matrix_factorization #ndcg

---

## Day 38 — Dự Án Nhỏ Chương 2: Hệ Thống Dự Báo & Giải Thích Rủi Ro Hoàn Chỉnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối tiền xử lý, Feature Engineering, Optuna, SHAP và API dự đoán đơn giản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA): Tuyệt đối không trộn ngẫu nhiên chuỗi thời gian; so sánh mô hình thống kê ARIMA với LightGBM có đặc ; Day 35 (Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`): Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.; Day 36 (Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)): Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều họ mô hình.; Day 37 (Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower)): Phân rã ma trận người dùng–sản phẩm xử lý cold-start và đánh giá bằng NDCG@K / Recall@K.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Ôn Tập Tích Lũy Chương 2: Bản Đồ Thuật Toán Học Máy Cổ Điển (Tổng hợp quy trình chống leakage, chọn thuật toán theo bài toán và bộ 20 câu hỏi phỏng vấn ML kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dự án `tabular_ml_suite/` hoàn chỉnh từ huấn luyện, đánh giá công bằng đến xuất file dự đoán
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dự án `tabular_ml_suite/` hoàn chỉnh từ huấn luyện, đánh giá công bằng đến xuất file dự đoán; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối tiền xử lý, Feature Engineering, Optuna, SHAP và API dự đoán đơn giản.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dự Án Nhỏ Chương 2: Hệ Thống Dự Báo & Giải Thích Rủi Ro Hoàn Chỉnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối tiền xử lý, Feature Engineering, Optuna, SHAP và API dự đoán đơn giản.
- Bài 2: Triển khai & kiểm chứng Dự án `tabular_ml_suite/` hoàn chỉnh từ huấn luyện, đánh giá công bằng đến xuất file dự đoán
- Sản phẩm đầu ra kiểm chứng: Dự án `tabular_ml_suite/` hoàn chỉnh từ huấn luyện, đánh giá công bằng đến xuất file dự đoán

**Tags:** #k2_ai_llm_scratch #day38 #ml_project #end_to_end #tabular

---

## Day 39 — Ôn Tập Tích Lũy Chương 2: Bản Đồ Thuật Toán Học Máy Cổ Điển
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng | Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp quy trình chống leakage, chọn thuật toán theo bài toán và bộ 20 câu hỏi phỏng vấn ML kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`): Tìm kiếm Bayesian TPE, cắt nhánh thử nghiệm kém (`MedianPruner`) và lưu vết tham số/artifact.; Day 36 (Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)): Dùng Platt Scaling / Isotonic Calibration để xác suất dự đoán đúng thực tế và ghép nhiều họ mô hình.; Day 37 (Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower)): Phân rã ma trận người dùng–sản phẩm xử lý cold-start và đánh giá bằng NDCG@K / Recall@K.; Day 38 (Dự Án Nhỏ Chương 2: Hệ Thống Dự Báo & Giải Thích Rủi Ro Hoàn Chỉnh): Kết nối tiền xử lý, Feature Engineering, Optuna, SHAP và API dự đoán đơn giản.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tài liệu so sánh 10 thuật toán ML + script kiểm chứng lại pipeline sạch không rò rỉ dữ liệu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tài liệu so sánh 10 thuật toán ML + script kiểm chứng lại pipeline sạch không rò rỉ dữ liệu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp quy trình chống leakage, chọn thuật toán theo bài toán và bộ 20 câu hỏi phỏng vấn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Bản Đồ Thuật Toán Học Máy Cổ Điển
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình chống leakage, chọn thuật toán theo bài toán và bộ 20 câu hỏi phỏng vấn ML kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Tài liệu so sánh 10 thuật toán ML + script kiểm chứng lại pipeline sạch không rò rỉ dữ liệu
- Sản phẩm đầu ra kiểm chứng: Tài liệu so sánh 10 thuật toán ML + script kiểm chứng lại pipeline sạch không rò rỉ dữ liệu

**Tags:** #k2_ai_llm_scratch #day39 #review #classical_ml

---

# Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX

## Day 40 — Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: Tự Code Động Cơ Autograd & Mạng Nơ-ron Bằng Python Thuần (`micrograd`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo kiểu số thực theo dõi lịch sử phép toán (`_prev`, `_op`) và vẽ đồ thị tính toán Mermaid.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát (Tự cài lan truyền ngược tự động qua sắp xếp topo trên đồ thị tính toán và cộng dồn gradient khi 1 nút dùng nhiều lần.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_micrograd/engine.py` (phần 1) cài toán tử `+`, `*`, `-`, `/`, `**`, `exp`, `tanh`, `relu`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_micrograd/engine.py` (phần 1) cài toán tử `+`, `*`, `-`, `/`, `**`, `exp`, `tanh`, `relu`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo kiểu số thực theo dõi lịch sử phép toán (`_prev`, `_op`) và vẽ đồ thị tính toán Mermai
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo kiểu số thực theo dõi lịch sử phép toán (`_prev`, `_op`) và vẽ đồ thị tính toán Mermaid.
- Bài 2: Triển khai & kiểm chứng File `my_micrograd/engine.py` (phần 1) cài toán tử `+`, `*`, `-`, `/`, `**`, `exp`, `tanh`, `relu`
- Sản phẩm đầu ra kiểm chứng: File `my_micrograd/engine.py` (phần 1) cài toán tử `+`, `*`, `-`, `/`, `**`, `exp`, `tanh`, `relu`

**Tags:** #k2_ai_llm_scratch #day40 #micrograd #autograd #value_class

---

## Day 41 — Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: Tự Code Động Cơ Autograd & Mạng Nơ-ron Bằng Python Thuần (`micrograd`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài lan truyền ngược tự động qua sắp xếp topo trên đồ thị tính toán và cộng dồn gradient khi 1 nút dùng nhiều lần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa): Tạo kiểu số thực theo dõi lịch sử phép toán (`_prev`, `_op`) và vẽ đồ thị tính toán Mermaid.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Tự Code `micrograd` — Phần 3/4: Xây `Neuron`, `Layer`, `MLP` & Vòng Lặp Huấn Luyện (Tự viết module mạng nơ-ron hướng đối tượng, quên `zero_grad()` gây lỗi gì và huấn luyện phân loại 2 vòng xoắn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện `Value.backward()` và đối chiếu kết quả gradient khớp 100% với PyTorch đến $10^{-6}$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện `Value.backward()` và đối chiếu kết quả gradient khớp 100% với PyTorch đến $10^{-6}$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự cài lan truyền ngược tự động qua sắp xếp topo trên đồ thị tính toán và cộng dồn gradien
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài lan truyền ngược tự động qua sắp xếp topo trên đồ thị tính toán và cộng dồn gradient khi 1 nút dùng nhiều lần.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện `Value.backward()` và đối chiếu kết quả gradient khớp 100% với PyTorch đến $10^{-6}$
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện `Value.backward()` và đối chiếu kết quả gradient khớp 100% với PyTorch đến $10^{-6}$

**Tags:** #k2_ai_llm_scratch #day41 #micrograd #backpropagation #toposort

---

## Day 42 — Tự Code `micrograd` — Phần 3/4: Xây `Neuron`, `Layer`, `MLP` & Vòng Lặp Huấn Luyện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: Tự Code Động Cơ Autograd & Mạng Nơ-ron Bằng Python Thuần (`micrograd`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự viết module mạng nơ-ron hướng đối tượng, quên `zero_grad()` gây lỗi gì và huấn luyện phân loại 2 vòng xoắn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa): Tạo kiểu số thực theo dõi lịch sử phép toán (`_prev`, `_op`) và vẽ đồ thị tính toán Mermaid.; Day 41 (Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát): Tự cài lan truyền ngược tự động qua sắp xếp topo trên đồ thị tính toán và cộng dồn gradient khi 1 nú
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Tự Code `micrograd` — Phần 4/4: Nâng Cấp Lên `TinyTensor` Autograd Trên Mảng NumPy (Mở rộng từ số vô hướng sang ma trận (`matmul`, `sum`, `softmax`, `cross_entropy`) kèm unbroadcasting gradient.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_micrograd/nn.py` huấn luyện MLP 2 tầng đạt accuracy ≥ 95% trên bài toán phân loại phi tuyến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_micrograd/nn.py` huấn luyện MLP 2 tầng đạt accuracy ≥ 95% trên bài toán phân loại phi tuyến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự viết module mạng nơ-ron hướng đối tượng, quên `zero_grad()` gây lỗi gì và huấn luyện ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code `micrograd` — Phần 3/4: Xây `Neuron`, `Layer`, `MLP` & Vòng Lặp Huấn Luyện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự viết module mạng nơ-ron hướng đối tượng, quên `zero_grad()` gây lỗi gì và huấn luyện phân loại 2 vòng xoắn.
- Bài 2: Triển khai & kiểm chứng File `my_micrograd/nn.py` huấn luyện MLP 2 tầng đạt accuracy ≥ 95% trên bài toán phân loại phi tuyến
- Sản phẩm đầu ra kiểm chứng: File `my_micrograd/nn.py` huấn luyện MLP 2 tầng đạt accuracy ≥ 95% trên bài toán phân loại phi tuyến

**Tags:** #k2_ai_llm_scratch #day42 #micrograd #mlp #zero_grad

---

## Day 43 — Tự Code `micrograd` — Phần 4/4: Nâng Cấp Lên `TinyTensor` Autograd Trên Mảng NumPy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: Tự Code Động Cơ Autograd & Mạng Nơ-ron Bằng Python Thuần (`micrograd`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mở rộng từ số vô hướng sang ma trận (`matmul`, `sum`, `softmax`, `cross_entropy`) kèm unbroadcasting gradient.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa): Tạo kiểu số thực theo dõi lịch sử phép toán (`_prev`, `_op`) và vẽ đồ thị tính toán Mermaid.; Day 41 (Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát): Tự cài lan truyền ngược tự động qua sắp xếp topo trên đồ thị tính toán và cộng dồn gradient khi 1 nú; Day 42 (Tự Code `micrograd` — Phần 3/4: Xây `Neuron`, `Layer`, `MLP` & Vòng Lặp Huấn Luyện): Tự viết module mạng nơ-ron hướng đối tượng, quên `zero_grad()` gây lỗi gì và huấn luyện phân loại 2 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện nhỏ `tiny_tensor_autograd.py` huấn luyện mạng nhận diện chữ số nhỏ chỉ bằng NumPy thuần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện nhỏ `tiny_tensor_autograd.py` huấn luyện mạng nhận diện chữ số nhỏ chỉ bằng NumPy thuần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mở rộng từ số vô hướng sang ma trận (`matmul`, `sum`, `softmax`, `cross_entropy`) kèm unbr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code `micrograd` — Phần 4/4: Nâng Cấp Lên `TinyTensor` Autograd Trên Mảng NumPy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mở rộng từ số vô hướng sang ma trận (`matmul`, `sum`, `softmax`, `cross_entropy`) kèm unbroadcasting gradient.
- Bài 2: Triển khai & kiểm chứng Thư viện nhỏ `tiny_tensor_autograd.py` huấn luyện mạng nhận diện chữ số nhỏ chỉ bằng NumPy thuần
- Sản phẩm đầu ra kiểm chứng: Thư viện nhỏ `tiny_tensor_autograd.py` huấn luyện mạng nhận diện chữ số nhỏ chỉ bằng NumPy thuần

**Tags:** #k2_ai_llm_scratch #day43 #tensor_autograd #unbroadcasting #numpy_dl

---

## Day 44 — PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_mode()`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: `nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict` (Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `pytorch_basics_bench.py` đo tốc độ nhân ma trận, kiểm tra đồ thị autograd và giải phóng VRAM an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `pytorch_basics_bench.py` đo tốc độ nhân ma trận, kiểm tra đồ thị autograd và giải phóng VRAM an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_mode()`.
- Bài 2: Triển khai & kiểm chứng Script `pytorch_basics_bench.py` đo tốc độ nhân ma trận, kiểm tra đồ thị autograd và giải phóng VRAM an toàn
- Sản phẩm đầu ra kiểm chứng: Script `pytorch_basics_bench.py` đo tốc độ nhân ma trận, kiểm tra đồ thị autograd và giải phóng VRAM an toàn

**Tags:** #k2_ai_llm_scratch #day44 #pytorch #tensors #autograd

---

## Day 45 — `nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)): Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_mode()`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: `Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory (Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GPU chờ đói.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `custom_blocks.py` viết tầng Linear & RMSNorm tự tạo, gắn forward hook ghi lại phân phối kích hoạt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `custom_blocks.py` viết tầng Linear & RMSNorm tự tạo, gắn forward hook ghi lại phân phối kích hoạt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp che
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạch.
- Bài 2: Triển khai & kiểm chứng Module `custom_blocks.py` viết tầng Linear & RMSNorm tự tạo, gắn forward hook ghi lại phân phối kích hoạt
- Sản phẩm đầu ra kiểm chứng: Module `custom_blocks.py` viết tầng Linear & RMSNorm tự tạo, gắn forward hook ghi lại phân phối kích hoạt

**Tags:** #k2_ai_llm_scratch #day45 #nn_module #state_dict #hooks

---

## Day 46 — `Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GPU chờ đói.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)): Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_mode()`.; Day 45 (`nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`): Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping (Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng thái RNG.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `dynamic_batch_loader.py` tạo `collate_fn` đệm động theo batch dài nhất giúp giảm 40% padding thừa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `dynamic_batch_loader.py` tạo `collate_fn` đệm động theo batch dài nhất giúp giảm 40% padding thừa; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GPU chờ đói.
- Bài 2: Triển khai & kiểm chứng Module `dynamic_batch_loader.py` tạo `collate_fn` đệm động theo batch dài nhất giúp giảm 40% padding thừa
- Sản phẩm đầu ra kiểm chứng: Module `dynamic_batch_loader.py` tạo `collate_fn` đệm động theo batch dài nhất giúp giảm 40% padding thừa

**Tags:** #k2_ai_llm_scratch #day46 #dataloader #collate_fn #iterable_dataset

---

## Day 47 — Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng thái RNG.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)): Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_mode()`.; Day 45 (`nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`): Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạ; Day 46 (`Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory): Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GP
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm (Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `clean_trainer.py` hỗ trợ dừng giữa chừng (Ctrl+C) rồi chạy tiếp từ đúng epoch/step không mất dữ liệu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `clean_trainer.py` hỗ trợ dừng giữa chừng (Ctrl+C) rồi chạy tiếp từ đúng epoch/step không mất dữ liệu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng thái RNG.
- Bài 2: Triển khai & kiểm chứng File `clean_trainer.py` hỗ trợ dừng giữa chừng (Ctrl+C) rồi chạy tiếp từ đúng epoch/step không mất dữ liệu
- Sản phẩm đầu ra kiểm chứng: File `clean_trainer.py` hỗ trợ dừng giữa chừng (Ctrl+C) rồi chạy tiếp từ đúng epoch/step không mất dữ liệu

**Tags:** #k2_ai_llm_scratch #day47 #training_loop #grad_accumulation #checkpointing

---

## Day 48 — Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)): Quản lý bộ nhớ tensor trên GPU/CPU, phân biệt `with torch.no_grad()` vs `torch.inference_mode()`.; Day 45 (`nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`): Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạ; Day 46 (`Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory): Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GP; Day 47 (Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping): Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI (Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `deep_net_stability.py` huấn luyện mạng 16 tầng so sánh trực tiếp Post-Norm vs Pre-RMSNorm + Residual
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `deep_net_stability.py` huấn luyện mạng 16 tầng so sánh trực tiếp Post-Norm vs Pre-RMSNorm + Residual; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + S
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.
- Bài 2: Triển khai & kiểm chứng Lab `deep_net_stability.py` huấn luyện mạng 16 tầng so sánh trực tiếp Post-Norm vs Pre-RMSNorm + Residual
- Sản phẩm đầu ra kiểm chứng: Lab `deep_net_stability.py` huấn luyện mạng 16 tầng so sánh trực tiếp Post-Norm vs Pre-RMSNorm + Residual

**Tags:** #k2_ai_llm_scratch #day48 #gelu #swiglu #layernorm #rmsnorm

---

## Day 49 — Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 45 (`nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`): Phân biệt tham số học được vs buffer cố định (như causal mask/running mean) và lưu/nạp checkpoint sạ; Day 46 (`Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory): Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GP; Day 47 (Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping): Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng ; Day 48 (Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm): Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: `torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn (Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profiler`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `amp_benchmark.py` so sánh VRAM và tốc độ bước huấn luyện giữa FP32, FP16+GradScaler và BF16
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `amp_benchmark.py` so sánh VRAM và tốc độ bước huấn luyện giữa FP32, FP16+GradScaler và BF16; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.
- Bài 2: Triển khai & kiểm chứng Script `amp_benchmark.py` so sánh VRAM và tốc độ bước huấn luyện giữa FP32, FP16+GradScaler và BF16
- Sản phẩm đầu ra kiểm chứng: Script `amp_benchmark.py` so sánh VRAM và tốc độ bước huấn luyện giữa FP32, FP16+GradScaler và BF16

**Tags:** #k2_ai_llm_scratch #day49 #amp #bf16 #mixed_precision

---

## Day 50 — `torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profiler`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (`Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory): Tối ưu đường ống nạp dữ liệu đa tiến trình, đệm chuỗi độ dài khác nhau (`pad_sequence`) không làm GP; Day 47 (Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping): Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng ; Day 48 (Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm): Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.; Day 49 (Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI): Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM) (Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô hình lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `compile_fusion_lab.py` đo tốc độ hàm kích hoạt ghép trước và sau `@torch.compile`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `compile_fusion_lab.py` đo tốc độ hàm kích hoạt ghép trước và sau `@torch.compile`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profiler`.
- Bài 2: Triển khai & kiểm chứng Script `compile_fusion_lab.py` đo tốc độ hàm kích hoạt ghép trước và sau `@torch.compile`
- Sản phẩm đầu ra kiểm chứng: Script `compile_fusion_lab.py` đo tốc độ hàm kích hoạt ghép trước và sau `@torch.compile`

**Tags:** #k2_ai_llm_scratch #day50 #torch_compile #torch_profiler #fusion

---

## Day 51 — Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô hình lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping): Tách sạch cấu trúc Trainer, mô phỏng batch lớn trên GPU nhỏ bằng Gradient Accumulation và lưu trạng ; Day 48 (Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm): Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.; Day 49 (Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI): Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.; Day 50 (`torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn): Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss (Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `checkpointed_mlp.py` cài hàm autograd tùy chỉnh (pass `gradcheck`) và bật `torch.utils.checkpoint`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `checkpointed_mlp.py` cài hàm autograd tùy chỉnh (pass `gradcheck`) và bật `torch.utils.checkpoint`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô hình lớn.
- Bài 2: Triển khai & kiểm chứng Module `checkpointed_mlp.py` cài hàm autograd tùy chỉnh (pass `gradcheck`) và bật `torch.utils.checkpoint`
- Sản phẩm đầu ra kiểm chứng: Module `checkpointed_mlp.py` cài hàm autograd tùy chỉnh (pass `gradcheck`) và bật `torch.utils.checkpoint`

**Tags:** #k2_ai_llm_scratch #day51 #custom_autograd #activation_checkpointing

---

## Day 52 — Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm): Hiểu nguyên nhân vanishing/exploding gradients và vì sao LLM hiện đại chọn Pre-RMSNorm + SwiGLU.; Day 49 (Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI): Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.; Day 50 (`torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn): Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profi; Day 51 (Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)): Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector (Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạo embedding tìm kiếm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `contrastive_encoder.py` huấn luyện bộ mã hóa cặp tương đồng dùng InfoNCE Loss
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `contrastive_encoder.py` huấn luyện bộ mã hóa cặp tương đồng dùng InfoNCE Loss; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Em
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).
- Bài 2: Triển khai & kiểm chứng Module `contrastive_encoder.py` huấn luyện bộ mã hóa cặp tương đồng dùng InfoNCE Loss
- Sản phẩm đầu ra kiểm chứng: Module `contrastive_encoder.py` huấn luyện bộ mã hóa cặp tương đồng dùng InfoNCE Loss

**Tags:** #k2_ai_llm_scratch #day52 #contrastive_loss #infonce #label_smoothing

---

## Day 53 — Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạo embedding tìm kiếm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI): Vì sao BF16 có dải số rộng như FP32 nên không cần `GradScaler`, giảm 50% VRAM và tăng tốc ~2×.; Day 50 (`torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn): Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profi; Day 51 (Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)): Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô; Day 52 (Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss): Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad) (Hiểu triết lý biến đổi hàm của JAX (trụ cột thứ 2 song song PyTorch trong nghiên cứu AI/TPU) và PRNG tường minh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mini_biencoder.py` huấn luyện bi-encoder trên cặp câu hỏi–đáp và kiểm tra Top-1 retrieval
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mini_biencoder.py` huấn luyện bi-encoder trên cặp câu hỏi–đáp và kiểm tra Top-1 retrieval; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạo embedding tìm kiếm.
- Bài 2: Triển khai & kiểm chứng Script `mini_biencoder.py` huấn luyện bi-encoder trên cặp câu hỏi–đáp và kiểm tra Top-1 retrieval
- Sản phẩm đầu ra kiểm chứng: Script `mini_biencoder.py` huấn luyện bi-encoder trên cặp câu hỏi–đáp và kiểm tra Top-1 retrieval

**Tags:** #k2_ai_llm_scratch #day53 #embeddings #bi_encoder #metric_learning

---

## Day 54 — Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu triết lý biến đổi hàm của JAX (trụ cột thứ 2 song song PyTorch trong nghiên cứu AI/TPU) và PRNG tường minh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 50 (`torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn): Cơ chế hợp nhất phép toán (operator fusion) tránh ghi đọc HBM lặp lại và đọc bảng trace `torch.profi; Day 51 (Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)): Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô; Day 52 (Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss): Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).; Day 53 (Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector): Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạo embeddin
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Kiến Trúc Phần Cứng GPU Cho Kỹ Sư AI: SM, Warp, SRAM vs HBM & Arithmetic Intensity (Hiểu nút cổ chai băng thông bộ nhớ (Memory-bound vs Compute-bound) — chìa khóa hiểu FlashAttention và Quantization.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `jax_mlp_demo.py` cài vòng lặp huấn luyện MLP dùng `jax.value_and_grad`, `jax.vmap` và `jax.jit`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `jax_mlp_demo.py` cài vòng lặp huấn luyện MLP dùng `jax.value_and_grad`, `jax.vmap` và `jax.jit`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu triết lý biến đổi hàm của JAX (trụ cột thứ 2 song song PyTorch trong nghiên cứu AI/TP
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu triết lý biến đổi hàm của JAX (trụ cột thứ 2 song song PyTorch trong nghiên cứu AI/TPU) và PRNG tường minh.
- Bài 2: Triển khai & kiểm chứng Script `jax_mlp_demo.py` cài vòng lặp huấn luyện MLP dùng `jax.value_and_grad`, `jax.vmap` và `jax.jit`
- Sản phẩm đầu ra kiểm chứng: Script `jax_mlp_demo.py` cài vòng lặp huấn luyện MLP dùng `jax.value_and_grad`, `jax.vmap` và `jax.jit`

**Tags:** #k2_ai_llm_scratch #day54 #jax #flax #vmap #functional_dl

---

## Day 55 — Kiến Trúc Phần Cứng GPU Cho Kỹ Sư AI: SM, Warp, SRAM vs HBM & Arithmetic Intensity
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu nút cổ chai băng thông bộ nhớ (Memory-bound vs Compute-bound) — chìa khóa hiểu FlashAttention và Quantization.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)): Tự định nghĩa `forward`/`backward` riêng và đánh đổi tính toán để giảm bộ nhớ kích hoạt khi train mô; Day 52 (Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss): Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).; Day 53 (Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector): Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạo embeddin; Day 54 (Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad)): Hiểu triết lý biến đổi hàm của JAX (trụ cột thứ 2 song song PyTorch trong nghiên cứu AI/TPU) và PRNG
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Ôn Tập Tích Lũy Chương 3: Nối `micrograd` Với Kiến Trúc PyTorch 2.x & Phần Cứng (Hệ thống hóa Autograd, `nn.Module`, Mixed Precision, Activation Checkpointing, JAX và mô hình bộ nhớ GPU.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ tính toán `roofline_calculator.py` ước lượng tốc độ lý thuyết (FLOPs vs HBM GB/s) cho tầng Attention và MLP
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ tính toán `roofline_calculator.py` ước lượng tốc độ lý thuyết (FLOPs vs HBM GB/s) cho tầng Attention và MLP; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu nút cổ chai băng thông bộ nhớ (Memory-bound vs Compute-bound) — chìa khóa hiểu FlashA
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Phần Cứng GPU Cho Kỹ Sư AI: SM, Warp, SRAM vs HBM & Arithmetic Intensity
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu nút cổ chai băng thông bộ nhớ (Memory-bound vs Compute-bound) — chìa khóa hiểu FlashAttention và Quantization.
- Bài 2: Triển khai & kiểm chứng Công cụ tính toán `roofline_calculator.py` ước lượng tốc độ lý thuyết (FLOPs vs HBM GB/s) cho tầng Attention và MLP
- Sản phẩm đầu ra kiểm chứng: Công cụ tính toán `roofline_calculator.py` ước lượng tốc độ lý thuyết (FLOPs vs HBM GB/s) cho tầng Attention và MLP

**Tags:** #k2_ai_llm_scratch #day55 #gpu_architecture #hbm #sram #roofline

---

## Day 56 — Ôn Tập Tích Lũy Chương 3: Nối `micrograd` Với Kiến Trúc PyTorch 2.x & Phần Cứng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX | Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa Autograd, `nn.Module`, Mixed Precision, Activation Checkpointing, JAX và mô hình bộ nhớ GPU.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss): Chọn và tự cài hàm mất mát phù hợp cho dữ liệu mất cân bằng và học biểu diễn ngữ nghĩa (Embedding).; Day 53 (Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector): Cách mô hình học đặt khái niệm tương tự gần nhau trong không gian $d$ chiều và cách đào tạo embeddin; Day 54 (Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad)): Hiểu triết lý biến đổi hàm của JAX (trụ cột thứ 2 song song PyTorch trong nghiên cứu AI/TPU) và PRNG; Day 55 (Kiến Trúc Phần Cứng GPU Cho Kỹ Sư AI: SM, Warp, SRAM vs HBM & Arithmetic Intensity): Hiểu nút cổ chai băng thông bộ nhớ (Memory-bound vs Compute-bound) — chìa khóa hiểu FlashAttention v
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ 20 câu hỏi chuyên sâu có đáp án + bài thực hành sửa 4 lỗi kinh điển trong vòng lặp huấn luyện PyTorch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ 20 câu hỏi chuyên sâu có đáp án + bài thực hành sửa 4 lỗi kinh điển trong vòng lặp huấn luyện PyTorch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa Autograd, `nn.Module`, Mixed Precision, Activation Checkpointing, JAX và mô h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Nối `micrograd` Với Kiến Trúc PyTorch 2.x & Phần Cứng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa Autograd, `nn.Module`, Mixed Precision, Activation Checkpointing, JAX và mô hình bộ nhớ GPU.
- Bài 2: Triển khai & kiểm chứng Bộ 20 câu hỏi chuyên sâu có đáp án + bài thực hành sửa 4 lỗi kinh điển trong vòng lặp huấn luyện PyTorch
- Sản phẩm đầu ra kiểm chứng: Bộ 20 câu hỏi chuyên sâu có đáp án + bài thực hành sửa 4 lỗi kinh điển trong vòng lặp huấn luyện PyTorch

**Tags:** #k2_ai_llm_scratch #day56 #review #pytorch #autograd

---

# Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi

## Day 57 — Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệu huấn luyện.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`) (Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ tầng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `image_aug_pipeline.py` tạo 8 biến thể ảnh an toàn giữ nguyên tọa độ bounding box
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `image_aug_pipeline.py` tạo 8 biến thể ảnh an toàn giữ nguyên tọa độ bounding box; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệu huấn luyện.
- Bài 2: Triển khai & kiểm chứng Pipeline `image_aug_pipeline.py` tạo 8 biến thể ảnh an toàn giữ nguyên tọa độ bounding box
- Sản phẩm đầu ra kiểm chứng: Pipeline `image_aug_pipeline.py` tạo 8 biến thể ảnh an toàn giữ nguyên tọa độ bounding box

**Tags:** #k2_ai_llm_scratch #day57 #opencv #albumentations #computer_vision

---

## Day 58 — Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ tầng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 57 (Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation): Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệu huấn luy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D (Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mini_resnet.py` tự cài khối Residual Block bằng PyTorch huấn luyện nhận diện ảnh nhỏ đạt ≥ 85%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mini_resnet.py` tự cài khối Residual Block bằng PyTorch huấn luyện nhận diện ảnh nhỏ đạt ≥ 85%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ tầng.
- Bài 2: Triển khai & kiểm chứng Module `mini_resnet.py` tự cài khối Residual Block bằng PyTorch huấn luyện nhận diện ảnh nhỏ đạt ≥ 85%
- Sản phẩm đầu ra kiểm chứng: Module `mini_resnet.py` tự cài khối Residual Block bằng PyTorch huấn luyện nhận diện ảnh nhỏ đạt ≥ 85%

**Tags:** #k2_ai_llm_scratch #day58 #cnn #resnet #convolution

---

## Day 59 — Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 57 (Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation): Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệu huấn luy; Day 58 (Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)): Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn (Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị giác tổng quát.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mini_vit.py` tự cài lớp PatchEmbedding + ViT Classifier (~80 dòng PyTorch)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mini_vit.py` tự cài lớp PatchEmbedding + ViT Classifier (~80 dòng PyTorch); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.
- Bài 2: Triển khai & kiểm chứng Module `mini_vit.py` tự cài lớp PatchEmbedding + ViT Classifier (~80 dòng PyTorch)
- Sản phẩm đầu ra kiểm chứng: Module `mini_vit.py` tự cài lớp PatchEmbedding + ViT Classifier (~80 dòng PyTorch)

**Tags:** #k2_ai_llm_scratch #day59 #vit #vision_transformer #patches

---

## Day 60 — Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị giác tổng quát.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 57 (Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation): Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệu huấn luy; Day 58 (Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)): Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ t; Day 59 (Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D): Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression (Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riêng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mini_mae_patch.py` tự cài lớp che ngẫu nhiên patch ảnh và tái tạo ảnh bằng Encoder-Decoder nhẹ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mini_mae_patch.py` tự cài lớp che ngẫu nhiên patch ảnh và tái tạo ảnh bằng Encoder-Decoder nhẹ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị giác tổng quát.
- Bài 2: Triển khai & kiểm chứng Script `mini_mae_patch.py` tự cài lớp che ngẫu nhiên patch ảnh và tái tạo ảnh bằng Encoder-Decoder nhẹ
- Sản phẩm đầu ra kiểm chứng: Script `mini_mae_patch.py` tự cài lớp che ngẫu nhiên patch ảnh và tái tạo ảnh bằng Encoder-Decoder nhẹ

**Tags:** #k2_ai_llm_scratch #day60 #dinov2 #mae #self_supervised_vision

---

## Day 61 — Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riêng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 57 (Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation): Đọc/biến đổi ảnh BGR/RGB/HSV, phát hiện biên Canny, biến đổi hình học và tăng cường dữ liệu huấn luy; Day 58 (Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)): Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ t; Day 59 (Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D): Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.; Day 60 (Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn): Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động (Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `nms_and_yolo.py` tự cài hàm `iou()` + `nms()` bằng NumPy và chạy suy luận phát hiện vật thể
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `nms_and_yolo.py` tự cài hàm `iou()` + `nms()` bằng NumPy và chạy suy luận phát hiện vật thể; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riêng.
- Bài 2: Triển khai & kiểm chứng Script `nms_and_yolo.py` tự cài hàm `iou()` + `nms()` bằng NumPy và chạy suy luận phát hiện vật thể
- Sản phẩm đầu ra kiểm chứng: Script `nms_and_yolo.py` tự cài hàm `iou()` + `nms()` bằng NumPy và chạy suy luận phát hiện vật thể

**Tags:** #k2_ai_llm_scratch #day61 #yolo #object_detection #nms #iou

---

## Day 62 — Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 58 (Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)): Hiểu receptive field, stride, padding và vì sao kết nối tắt (skip connection) giúp train mạng 100+ t; Day 59 (Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D): Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.; Day 60 (Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn): Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị; Day 61 (Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression): Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation (Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chính xác qua từng khung hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `kalman_iou_tracker.py` tự cài bộ theo dõi đa hộp giới hạn theo khung hình kèm ghép cặp Hungarian
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `kalman_iou_tracker.py` tự cài bộ theo dõi đa hộp giới hạn theo khung hình kèm ghép cặp Hungarian; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.
- Bài 2: Triển khai & kiểm chứng Module `kalman_iou_tracker.py` tự cài bộ theo dõi đa hộp giới hạn theo khung hình kèm ghép cặp Hungarian
- Sản phẩm đầu ra kiểm chứng: Module `kalman_iou_tracker.py` tự cài bộ theo dõi đa hộp giới hạn theo khung hình kèm ghép cặp Hungarian

**Tags:** #k2_ai_llm_scratch #day62 #object_tracking #kalman_filter #bytetrack

---

## Day 63 — Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chính xác qua từng khung hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 59 (Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D): Chuyển ảnh thành chuỗi token giống văn bản để dùng chung kiến trúc Transformer cho cả Ảnh và Chữ.; Day 60 (Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn): Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị; Day 61 (Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression): Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riên; Day 62 (Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động): Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing) (Ghép phát hiện vùng chữ + nhận dạng dòng chữ + sắp xếp thứ tự đọc bảng biểu từ ảnh scan/PDF.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `segment_mask_tool.py` tính Dice Loss/mIoU và tạo mặt nạ tách vật thể từ ảnh đầu vào
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `segment_mask_tool.py` tính Dice Loss/mIoU và tạo mặt nạ tách vật thể từ ảnh đầu vào; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chín
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chính xác qua từng khung hình.
- Bài 2: Triển khai & kiểm chứng Script `segment_mask_tool.py` tính Dice Loss/mIoU và tạo mặt nạ tách vật thể từ ảnh đầu vào
- Sản phẩm đầu ra kiểm chứng: Script `segment_mask_tool.py` tính Dice Loss/mIoU và tạo mặt nạ tách vật thể từ ảnh đầu vào

**Tags:** #k2_ai_llm_scratch #day63 #segmentation #sam2 #dice_loss

---

## Day 64 — OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép phát hiện vùng chữ + nhận dạng dòng chữ + sắp xếp thứ tự đọc bảng biểu từ ảnh scan/PDF.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 60 (Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn): Hiểu cách che 75% patch ảnh bắt mô hình tái tạo lại (MAE) và tự chưng cất (DINOv2) tạo đặc trưng thị; Day 61 (Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression): Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riên; Day 62 (Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động): Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.; Day 63 (Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation): Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chính xác qua 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Học Đa Phương Thức `CLIP` & `SigLIP`: Ghép Không Gian Ảnh–Văn Bản Để Tìm Ảnh Bằng Chữ (Huấn luyện đối chiếu ảnh–mô tả (InfoNCE vs Sigmoid loss trong SigLIP) và phân loại Zero-Shot không cần train lại.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `vn_doc_ocr.py` trích xuất văn bản tiếng Việt từ ảnh hóa đơn mẫu ra JSON có tọa độ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `vn_doc_ocr.py` trích xuất văn bản tiếng Việt từ ảnh hóa đơn mẫu ra JSON có tọa độ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghép phát hiện vùng chữ + nhận dạng dòng chữ + sắp xếp thứ tự đọc bảng biểu từ ảnh scan/PD
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép phát hiện vùng chữ + nhận dạng dòng chữ + sắp xếp thứ tự đọc bảng biểu từ ảnh scan/PDF.
- Bài 2: Triển khai & kiểm chứng Công cụ `vn_doc_ocr.py` trích xuất văn bản tiếng Việt từ ảnh hóa đơn mẫu ra JSON có tọa độ
- Sản phẩm đầu ra kiểm chứng: Công cụ `vn_doc_ocr.py` trích xuất văn bản tiếng Việt từ ảnh hóa đơn mẫu ra JSON có tọa độ

**Tags:** #k2_ai_llm_scratch #day64 #ocr #paddleocr #document_ai

---

## Day 65 — Học Đa Phương Thức `CLIP` & `SigLIP`: Ghép Không Gian Ảnh–Văn Bản Để Tìm Ảnh Bằng Chữ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Huấn luyện đối chiếu ảnh–mô tả (InfoNCE vs Sigmoid loss trong SigLIP) và phân loại Zero-Shot không cần train lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression): Hiểu bản chất tính IoU, lọc hộp trùng bằng NMS, đánh giá mAP và fine-tune YOLO trên tập dữ liệu riên; Day 62 (Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động): Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.; Day 63 (Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation): Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chính xác qua ; Day 64 (OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing)): Ghép phát hiện vùng chữ + nhận dạng dòng chữ + sắp xếp thứ tự đọc bảng biểu từ ảnh scan/PDF.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Mạng Nơ-ron Đồ Thị (`GNN`: GCN, GraphSAGE & GAT Với `PyTorch Geometric`) Cho Mạng Xã Hội & Phân Tử (Truyền thông điệp (Message Passing) trên dữ liệu không dạng lưới (đồ thị giao dịch, phân tử thuốc, mạng tri thức).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `zero_shot_image_search.py` tìm kiếm kho ảnh cục bộ bằng mô tả tự do dùng CLIP/SigLIP embeddings
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `zero_shot_image_search.py` tìm kiếm kho ảnh cục bộ bằng mô tả tự do dùng CLIP/SigLIP embeddings; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Huấn luyện đối chiếu ảnh–mô tả (InfoNCE vs Sigmoid loss trong SigLIP) và phân loại Zero-Sh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Học Đa Phương Thức `CLIP` & `SigLIP`: Ghép Không Gian Ảnh–Văn Bản Để Tìm Ảnh Bằng Chữ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Huấn luyện đối chiếu ảnh–mô tả (InfoNCE vs Sigmoid loss trong SigLIP) và phân loại Zero-Shot không cần train lại.
- Bài 2: Triển khai & kiểm chứng Công cụ `zero_shot_image_search.py` tìm kiếm kho ảnh cục bộ bằng mô tả tự do dùng CLIP/SigLIP embeddings
- Sản phẩm đầu ra kiểm chứng: Công cụ `zero_shot_image_search.py` tìm kiếm kho ảnh cục bộ bằng mô tả tự do dùng CLIP/SigLIP embeddings

**Tags:** #k2_ai_llm_scratch #day65 #clip #siglip #multimodal #zero_shot

---

## Day 66 — Mạng Nơ-ron Đồ Thị (`GNN`: GCN, GraphSAGE & GAT Với `PyTorch Geometric`) Cho Mạng Xã Hội & Phân Tử
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền thông điệp (Message Passing) trên dữ liệu không dạng lưới (đồ thị giao dịch, phân tử thuốc, mạng tri thức).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động): Gán ID nhất quán cho từng vật thể xuyên suốt khung hình video ngay cả khi bị che khuất tạm thời.; Day 63 (Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation): Phân biệt Semantic/Instance/Panoptic Segmentation và dùng prompt điểm/hộp để tách nền chính xác qua ; Day 64 (OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing)): Ghép phát hiện vùng chữ + nhận dạng dòng chữ + sắp xếp thứ tự đọc bảng biểu từ ảnh scan/PDF.; Day 65 (Học Đa Phương Thức `CLIP` & `SigLIP`: Ghép Không Gian Ảnh–Văn Bản Để Tìm Ảnh Bằng Chữ): Huấn luyện đối chiếu ảnh–mô tả (InfoNCE vs Sigmoid loss trong SigLIP) và phân loại Zero-Shot không c
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mini_gcn_scratch.py` tự cài tầng Graph Convolution $D^{-1/2} A D^{-1/2} X W$ phân loại nút trên đồ thị mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mini_gcn_scratch.py` tự cài tầng Graph Convolution $D^{-1/2} A D^{-1/2} X W$ phân loại nút trên đồ thị mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truyền thông điệp (Message Passing) trên dữ liệu không dạng lưới (đồ thị giao dịch, phân t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mạng Nơ-ron Đồ Thị (`GNN`: GCN, GraphSAGE & GAT Với `PyTorch Geometric`) Cho Mạng Xã Hội & Phân Tử
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền thông điệp (Message Passing) trên dữ liệu không dạng lưới (đồ thị giao dịch, phân tử thuốc, mạng tri thức).
- Bài 2: Triển khai & kiểm chứng Module `mini_gcn_scratch.py` tự cài tầng Graph Convolution $D^{-1/2} A D^{-1/2} X W$ phân loại nút trên đồ thị mẫu
- Sản phẩm đầu ra kiểm chứng: Module `mini_gcn_scratch.py` tự cài tầng Graph Convolution $D^{-1/2} A D^{-1/2} X W$ phân loại nút trên đồ thị mẫu

**Tags:** #k2_ai_llm_scratch #day66 #gnn #pytorch_geometric #message_passing

---

## Day 67 — Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc trưng giọng nói.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`) (Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề SRT.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `audio_mel_extractor.py` trích xuất Mel-Spectrogram từ tệp WAV và lưu hình phổ trực quan
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `audio_mel_extractor.py` trích xuất Mel-Spectrogram từ tệp WAV và lưu hình phổ trực quan; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc trưng giọng nói.
- Bài 2: Triển khai & kiểm chứng Script `audio_mel_extractor.py` trích xuất Mel-Spectrogram từ tệp WAV và lưu hình phổ trực quan
- Sản phẩm đầu ra kiểm chứng: Script `audio_mel_extractor.py` trích xuất Mel-Spectrogram từ tệp WAV và lưu hình phổ trực quan

**Tags:** #k2_ai_llm_scratch #day67 #mel_spectrogram #stft #torchaudio

---

## Day 68 — Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề SRT.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`): Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc trưng giọn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 69: Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder) (Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát tốc độ/ngữ điệu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `vn_transcriber_srt.py` tự chuyển đoạn âm thanh thành tệp phụ đề `.srt` có mốc thời gian chuẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `vn_transcriber_srt.py` tự chuyển đoạn âm thanh thành tệp phụ đề `.srt` có mốc thời gian chuẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và x
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề SRT.
- Bài 2: Triển khai & kiểm chứng Công cụ `vn_transcriber_srt.py` tự chuyển đoạn âm thanh thành tệp phụ đề `.srt` có mốc thời gian chuẩn
- Sản phẩm đầu ra kiểm chứng: Công cụ `vn_transcriber_srt.py` tự chuyển đoạn âm thanh thành tệp phụ đề `.srt` có mốc thời gian chuẩn

**Tags:** #k2_ai_llm_scratch #day68 #whisper #asr #vad #subtitles

---

## Day 69 — Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát tốc độ/ngữ điệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`): Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc trưng giọn; Day 68 (Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)): Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 70: NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0 (Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng hậu`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `offline_tts_lab.py` tạo giọng đọc tiếng Việt đa câu có ghép khoảng nghỉ tự nhiên và chuẩn hóa âm lượng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `offline_tts_lab.py` tạo giọng đọc tiếng Việt đa câu có ghép khoảng nghỉ tự nhiên và chuẩn hóa âm lượng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát tốc độ/ngữ điệu.
- Bài 2: Triển khai & kiểm chứng Module `offline_tts_lab.py` tạo giọng đọc tiếng Việt đa câu có ghép khoảng nghỉ tự nhiên và chuẩn hóa âm lượng
- Sản phẩm đầu ra kiểm chứng: Module `offline_tts_lab.py` tạo giọng đọc tiếng Việt đa câu có ghép khoảng nghỉ tự nhiên và chuẩn hóa âm lượng

**Tags:** #k2_ai_llm_scratch #day69 #tts #speech_synthesis #vocoder

---

## Day 70 — NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng hậu`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`): Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc trưng giọn; Day 68 (Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)): Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề; Day 69 (Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)): Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 71: Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh (Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `word2vec_scratch.py` tự cài Skip-Gram Negative Sampling bằng PyTorch trên kho văn bản tiếng Việt nhỏ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `word2vec_scratch.py` tự cài Skip-Gram Negative Sampling bằng PyTorch trên kho văn bản tiếng Việt nhỏ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam +
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng hậu`).
- Bài 2: Triển khai & kiểm chứng Script `word2vec_scratch.py` tự cài Skip-Gram Negative Sampling bằng PyTorch trên kho văn bản tiếng Việt nhỏ
- Sản phẩm đầu ra kiểm chứng: Script `word2vec_scratch.py` tự cài Skip-Gram Negative Sampling bằng PyTorch trên kho văn bản tiếng Việt nhỏ

**Tags:** #k2_ai_llm_scratch #day70 #word2vec #tfidf #nlp

---

## Day 71 — Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`): Chuyển tín hiệu âm thanh 1D thành ảnh phổ tần số theo thời gian 2D để mạng nơ-ron học đặc trưng giọn; Day 68 (Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)): Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề; Day 69 (Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)): Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát ; Day 70 (NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0): Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 72: Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention) (Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transformer.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_lstm_cell.py` tự viết công thức cổng Forget/Input/Output khớp kết quả `nn.LSTMCell`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_lstm_cell.py` tự viết công thức cổng Forget/Input/Output khớp kết quả `nn.LSTMCell`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.
- Bài 2: Triển khai & kiểm chứng Module `my_lstm_cell.py` tự viết công thức cổng Forget/Input/Output khớp kết quả `nn.LSTMCell`
- Sản phẩm đầu ra kiểm chứng: Module `my_lstm_cell.py` tự viết công thức cổng Forget/Input/Output khớp kết quả `nn.LSTMCell`

**Tags:** #k2_ai_llm_scratch #day71 #rnn #lstm #gru #sequence

---

## Day 72 — Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transformer.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 68 (Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)): Cơ chế Encoder-Decoder của Whisper, lọc khoảng lặng bằng VAD để chống ảo giác lặp chữ và xuất phụ đề; Day 69 (Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)): Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát ; Day 70 (NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0): Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng; Day 71 (Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh): Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 73: Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN` (Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Replay Buffer ổn định mạng Q.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `seq2seq_attention.py` cài dịch đảo chuỗi ngày tháng kèm in ma trận trọng số chú ý
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `seq2seq_attention.py` cài dịch đảo chuỗi ngày tháng kèm in ma trận trọng số chú ý; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transformer.
- Bài 2: Triển khai & kiểm chứng Module `seq2seq_attention.py` cài dịch đảo chuỗi ngày tháng kèm in ma trận trọng số chú ý
- Sản phẩm đầu ra kiểm chứng: Module `seq2seq_attention.py` cài dịch đảo chuỗi ngày tháng kèm in ma trận trọng số chú ý

**Tags:** #k2_ai_llm_scratch #day72 #seq2seq #attention #bahdanau

---

## Day 73 — Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Replay Buffer ổn định mạng Q.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 69 (Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)): Hiểu luồng Text → Phoneme → Acoustic Tokens → Waveform (HiFi-GAN / Neural Audio Codec) và kiểm soát ; Day 70 (NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0): Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng; Day 71 (Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh): Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.; Day 72 (Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)): Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transfo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 74: Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)` (Nền tảng trực tiếp của RLHF/PPO/GRPO: tối ưu trực tiếp xác suất hành động $\nabla \log \pi_\theta(a|s) \cdot A_t$ giảm p)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `dqn_gridworld.py` tự cài DQN nhỏ với Target Network và Replay Buffer giải bài toán mê cung có bẫy
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `dqn_gridworld.py` tự cài DQN nhỏ với Target Network và Replay Buffer giải bài toán mê cung có bẫy; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Rep
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Replay Buffer ổn định mạng Q.
- Bài 2: Triển khai & kiểm chứng Script `dqn_gridworld.py` tự cài DQN nhỏ với Target Network và Replay Buffer giải bài toán mê cung có bẫy
- Sản phẩm đầu ra kiểm chứng: Script `dqn_gridworld.py` tự cài DQN nhỏ với Target Network và Replay Buffer giải bài toán mê cung có bẫy

**Tags:** #k2_ai_llm_scratch #day73 #reinforcement_learning #dqn #bellman

---

## Day 74 — Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nền tảng trực tiếp của RLHF/PPO/GRPO: tối ưu trực tiếp xác suất hành động $\nabla \log \pi_\theta(a|s) \cdot A_t$ giảm phương sai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 70 (NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0): Hiểu bước chuyển từ biểu diễn túi từ rời rạc sang vector dày đặc mang nghĩa (`vua - nam + nữ ≈ hoàng; Day 71 (Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh): Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.; Day 72 (Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)): Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transfo; Day 73 (Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`): Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Replay Buffer
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 75: Học Tăng Cường (`RL`) — Phần 3/3: Thiết Kế Hàm Thưởng (`Reward Shaping`) & Tránh Lách Luật Thưởng (Phân tích các tình huống AI lợi dụng khe hở hàm thưởng (specification gaming) và kỹ thuật chuẩn hóa thưởng an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `a2c_cartpole.py` tự cài Actor-Critic có ưu thế (Advantage) hội tụ mượt gấp 3× REINFORCE thuần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `a2c_cartpole.py` tự cài Actor-Critic có ưu thế (Advantage) hội tụ mượt gấp 3× REINFORCE thuần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nền tảng trực tiếp của RLHF/PPO/GRPO: tối ưu trực tiếp xác suất hành động $\nabla \log \pi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nền tảng trực tiếp của RLHF/PPO/GRPO: tối ưu trực tiếp xác suất hành động $\nabla \log \pi_\theta(a|s) \cdot A_t$ giảm phương sai.
- Bài 2: Triển khai & kiểm chứng Script `a2c_cartpole.py` tự cài Actor-Critic có ưu thế (Advantage) hội tụ mượt gấp 3× REINFORCE thuần
- Sản phẩm đầu ra kiểm chứng: Script `a2c_cartpole.py` tự cài Actor-Critic có ưu thế (Advantage) hội tụ mượt gấp 3× REINFORCE thuần

**Tags:** #k2_ai_llm_scratch #day74 #policy_gradient #actor_critic #advantage

---

## Day 75 — Học Tăng Cường (`RL`) — Phần 3/3: Thiết Kế Hàm Thưởng (`Reward Shaping`) & Tránh Lách Luật Thưởng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích các tình huống AI lợi dụng khe hở hàm thưởng (specification gaming) và kỹ thuật chuẩn hóa thưởng an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 71 (Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh): Tự cài 1 ô RNN và LSTM để thấy tận mắt vì sao xử lý tuần tự chậm và quên thông tin ở khoảng cách xa.; Day 72 (Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)): Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transfo; Day 73 (Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`): Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Replay Buffer; Day 74 (Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)`): Nền tảng trực tiếp của RLHF/PPO/GRPO: tối ưu trực tiếp xác suất hành động $\nabla \log \pi_\theta(a|
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 76: Ôn Tập Tích Lũy Chương 4: Liên Kết Vision, Speech, Sequence & RL (Hệ thống hóa CNN/ViT, CLIP, Whisper/TTS, RNN→Attention và Policy Gradient làm bệ phóng vào chuyên đề LLM.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thí nghiệm `reward_shaping_lab.py` so sánh 3 hàm thưởng trên cùng môi trường để minh họa lỗi lách thưởng và cách sửa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thí nghiệm `reward_shaping_lab.py` so sánh 3 hàm thưởng trên cùng môi trường để minh họa lỗi lách thưởng và cách sửa; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích các tình huống AI lợi dụng khe hở hàm thưởng (specification gaming) và kỹ thuật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Học Tăng Cường (`RL`) — Phần 3/3: Thiết Kế Hàm Thưởng (`Reward Shaping`) & Tránh Lách Luật Thưởng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích các tình huống AI lợi dụng khe hở hàm thưởng (specification gaming) và kỹ thuật chuẩn hóa thưởng an toàn.
- Bài 2: Triển khai & kiểm chứng Thí nghiệm `reward_shaping_lab.py` so sánh 3 hàm thưởng trên cùng môi trường để minh họa lỗi lách thưởng và cách sửa
- Sản phẩm đầu ra kiểm chứng: Thí nghiệm `reward_shaping_lab.py` so sánh 3 hàm thưởng trên cùng môi trường để minh họa lỗi lách thưởng và cách sửa

**Tags:** #k2_ai_llm_scratch #day75 #reward_shaping #specification_gaming #rl_safety

---

## Day 76 — Ôn Tập Tích Lũy Chương 4: Liên Kết Vision, Speech, Sequence & RL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi | Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa CNN/ViT, CLIP, Whisper/TTS, RNN→Attention và Policy Gradient làm bệ phóng vào chuyên đề LLM.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 72 (Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)): Bước ngoặt lịch sử giải phóng mô hình khỏi 1 vector ngữ cảnh cố định — cầu nối trực tiếp tới Transfo; Day 73 (Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`): Hiểu phương trình Bellman, cân bằng Exploration vs Exploitation ($\epsilon$-greedy) và Replay Buffer; Day 74 (Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)`): Nền tảng trực tiếp của RLHF/PPO/GRPO: tối ưu trực tiếp xác suất hành động $\nabla \log \pi_\theta(a|; Day 75 (Học Tăng Cường (`RL`) — Phần 3/3: Thiết Kế Hàm Thưởng (`Reward Shaping`) & Tránh Lách Luật Thưởng): Phân tích các tình huống AI lợi dụng khe hở hàm thưởng (specification gaming) và kỹ thuật chuẩn hóa 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đề tự kiểm định 20 câu kèm đáp án + sơ đồ tiến hóa kiến trúc AI từ CNN/RNN sang Transformer đa phương thức
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Đề tự kiểm định 20 câu kèm đáp án + sơ đồ tiến hóa kiến trúc AI từ CNN/RNN sang Transformer đa phương thức; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa CNN/ViT, CLIP, Whisper/TTS, RNN→Attention và Policy Gradient làm bệ phóng vào
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Liên Kết Vision, Speech, Sequence & RL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa CNN/ViT, CLIP, Whisper/TTS, RNN→Attention và Policy Gradient làm bệ phóng vào chuyên đề LLM.
- Bài 2: Triển khai & kiểm chứng Đề tự kiểm định 20 câu kèm đáp án + sơ đồ tiến hóa kiến trúc AI từ CNN/RNN sang Transformer đa phương thức
- Sản phẩm đầu ra kiểm chứng: Đề tự kiểm định 20 câu kèm đáp án + sơ đồ tiến hóa kiến trúc AI từ CNN/RNN sang Transformer đa phương thức

**Tags:** #k2_ai_llm_scratch #day76 #review #cv #audio_ai #rl

---

# Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8

## Day 77 — Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm mượt Laplace.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 78: Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy) (Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `vn_names_bigram.py` huấn luyện trên danh sách tên Việt, tính NLL và sinh ra 20 tên mới tự nhiên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `vn_names_bigram.py` huấn luyện trên danh sách tên Việt, tính NLL và sinh ra 20 tên mới tự nhiên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm mượt Laplace.
- Bài 2: Triển khai & kiểm chứng Script `vn_names_bigram.py` huấn luyện trên danh sách tên Việt, tính NLL và sinh ra 20 tên mới tự nhiên
- Sản phẩm đầu ra kiểm chứng: Script `vn_names_bigram.py` huấn luyện trên danh sách tên Việt, tính NLL và sinh ra 20 tên mới tự nhiên

**Tags:** #k2_ai_llm_scratch #day77 #makemore #bigram #language_model

---

## Day 78 — Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 77 (Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt): Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm mượt Lapl
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 79: Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh (Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train/dev/test.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `bigram_neural.py` huấn luyện bằng PyTorch cho thấy loss tiến sát đúng mốc lý thuyết của bảng đếm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `bigram_neural.py` huấn luyện bằng PyTorch cho thấy loss tiến sát đúng mốc lý thuyết của bảng đếm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.
- Bài 2: Triển khai & kiểm chứng Script `bigram_neural.py` huấn luyện bằng PyTorch cho thấy loss tiến sát đúng mốc lý thuyết của bảng đếm
- Sản phẩm đầu ra kiểm chứng: Script `bigram_neural.py` huấn luyện bằng PyTorch cho thấy loss tiến sát đúng mốc lý thuyết của bảng đếm

**Tags:** #k2_ai_llm_scratch #day78 #bigram #cross_entropy #neural_lm

---

## Day 79 — Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train/dev/test.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 77 (Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt): Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm mượt Lapl; Day 78 (Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)): Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 80: Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d` (Kiểm tra histogram kích hoạt/gradient từng tầng, tỉ lệ cập nhật trọng số (`update:data ratio`) và cài BatchNorm từ 0.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `makemore_mlp.py` giảm rõ rệt val loss so với Bigram và vẽ không gian nhúng 2D các nguyên âm/phụ âm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `makemore_mlp.py` giảm rõ rệt val loss so với Bigram và vẽ không gian nhúng 2D các nguyên âm/phụ âm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train/dev/test.
- Bài 2: Triển khai & kiểm chứng Module `makemore_mlp.py` giảm rõ rệt val loss so với Bigram và vẽ không gian nhúng 2D các nguyên âm/phụ âm
- Sản phẩm đầu ra kiểm chứng: Module `makemore_mlp.py` giảm rõ rệt val loss so với Bigram và vẽ không gian nhúng 2D các nguyên âm/phụ âm

**Tags:** #k2_ai_llm_scratch #day79 #mlp_lm #embeddings #bengio

---

## Day 80 — Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm tra histogram kích hoạt/gradient từng tầng, tỉ lệ cập nhật trọng số (`update:data ratio`) và cài BatchNorm từ 0.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 77 (Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt): Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm mượt Lapl; Day 78 (Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)): Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.; Day 79 (Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh): Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train/dev/test.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 81: Backprop Ninja: Tự Viết Đạo Hàm Ngược Thủ Công Qua Cross-Entropy, Linear & BatchNorm (Không gọi `.backward()` của PyTorch — tự tính `dlogits`, `dW`, `db`, `dgamma`, `dbeta` để làm chủ tuyệt đối giải tích ma)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `activation_diagnostics.py` phát hiện tầng bị bão hòa 99% và khắc phục bằng Kaiming init + `MyBatchNorm1d`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `activation_diagnostics.py` phát hiện tầng bị bão hòa 99% và khắc phục bằng Kaiming init + `MyBatchNorm1d`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kiểm tra histogram kích hoạt/gradient từng tầng, tỉ lệ cập nhật trọng số (`update:data rat
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra histogram kích hoạt/gradient từng tầng, tỉ lệ cập nhật trọng số (`update:data ratio`) và cài BatchNorm từ 0.
- Bài 2: Triển khai & kiểm chứng Script `activation_diagnostics.py` phát hiện tầng bị bão hòa 99% và khắc phục bằng Kaiming init + `MyBatchNorm1d`
- Sản phẩm đầu ra kiểm chứng: Script `activation_diagnostics.py` phát hiện tầng bị bão hòa 99% và khắc phục bằng Kaiming init + `MyBatchNorm1d`

**Tags:** #k2_ai_llm_scratch #day80 #batchnorm #dead_neurons #diagnostics

---

## Day 81 — Backprop Ninja: Tự Viết Đạo Hàm Ngược Thủ Công Qua Cross-Entropy, Linear & BatchNorm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Không gọi `.backward()` của PyTorch — tự tính `dlogits`, `dW`, `db`, `dgamma`, `dbeta` để làm chủ tuyệt đối giải tích ma trận.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 77 (Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt): Xây bộ sinh tên người Việt đầu tiên chỉ bằng ma trận đếm xác suất chuyển tiếp ký tự và làm mượt Lapl; Day 78 (Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)): Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.; Day 79 (Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh): Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train/dev/test.; Day 80 (Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d`): Kiểm tra histogram kích hoạt/gradient từng tầng, tỉ lệ cập nhật trọng số (`update:data ratio`) và cà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 82: Kiến Trúc Phân Cấp Kiểu WaveNet: Mở Rộng Cửa Sổ Ngữ Cảnh Bằng Tích Chập Giãn Nở (Gom cặp token phân tầng (2 → 4 → 8 → 16) giúp mô hình tiếp nhận ngữ cảnh dài mượt mà hơn MLP phẳng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `backprop_ninja.py` pass 100% kiểm tra `torch.allclose(..., atol=1e-5)` so với autograd PyTorch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `backprop_ninja.py` pass 100% kiểm tra `torch.allclose(..., atol=1e-5)` so với autograd PyTorch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Không gọi `.backward()` của PyTorch — tự tính `dlogits`, `dW`, `db`, `dgamma`, `dbeta` để
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Backprop Ninja: Tự Viết Đạo Hàm Ngược Thủ Công Qua Cross-Entropy, Linear & BatchNorm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không gọi `.backward()` của PyTorch — tự tính `dlogits`, `dW`, `db`, `dgamma`, `dbeta` để làm chủ tuyệt đối giải tích ma trận.
- Bài 2: Triển khai & kiểm chứng File `backprop_ninja.py` pass 100% kiểm tra `torch.allclose(..., atol=1e-5)` so với autograd PyTorch
- Sản phẩm đầu ra kiểm chứng: File `backprop_ninja.py` pass 100% kiểm tra `torch.allclose(..., atol=1e-5)` so với autograd PyTorch

**Tags:** #k2_ai_llm_scratch #day81 #manual_backprop #cross_entropy_grad #batchnorm_grad

---

## Day 82 — Kiến Trúc Phân Cấp Kiểu WaveNet: Mở Rộng Cửa Sổ Ngữ Cảnh Bằng Tích Chập Giãn Nở
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gom cặp token phân tầng (2 → 4 → 8 → 16) giúp mô hình tiếp nhận ngữ cảnh dài mượt mà hơn MLP phẳng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 78 (Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)): Chứng minh mạng nơ-ron tuyến tính tối ưu bằng gradient descent hội tụ về đúng bảng xác suất đếm.; Day 79 (Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh): Mở rộng ngữ cảnh lên 3–8 ký tự bằng bảng tra cứu `C[X]`, tầng ẩn `tanh` và phân chia train/dev/test.; Day 80 (Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d`): Kiểm tra histogram kích hoạt/gradient từng tầng, tỉ lệ cập nhật trọng số (`update:data ratio`) và cà; Day 81 (Backprop Ninja: Tự Viết Đạo Hàm Ngược Thủ Công Qua Cross-Entropy, Linear & BatchNorm): Không gọi `.backward()` của PyTorch — tự tính `dlogits`, `dW`, `db`, `dgamma`, `dbeta` để làm chủ tu
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `makemore_wavenet.py` cài `FlattenConsecutive` + mạng phân cấp đạt val loss thấp nhất dòng `makemore`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `makemore_wavenet.py` cài `FlattenConsecutive` + mạng phân cấp đạt val loss thấp nhất dòng `makemore`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gom cặp token phân tầng (2 → 4 → 8 → 16) giúp mô hình tiếp nhận ngữ cảnh dài mượt mà hơn M
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Phân Cấp Kiểu WaveNet: Mở Rộng Cửa Sổ Ngữ Cảnh Bằng Tích Chập Giãn Nở
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gom cặp token phân tầng (2 → 4 → 8 → 16) giúp mô hình tiếp nhận ngữ cảnh dài mượt mà hơn MLP phẳng.
- Bài 2: Triển khai & kiểm chứng Module `makemore_wavenet.py` cài `FlattenConsecutive` + mạng phân cấp đạt val loss thấp nhất dòng `makemore`
- Sản phẩm đầu ra kiểm chứng: Module `makemore_wavenet.py` cài `FlattenConsecutive` + mạng phân cấp đạt val loss thấp nhất dòng `makemore`

**Tags:** #k2_ai_llm_scratch #day82 #wavenet #dilated_conv #hierarchical_lm

---

## Day 83 — Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngôn ngữ kể cả tiếng Việt/emoji.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 84: Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode) (Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` chuẩn 2 chiều.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_bpe/base.py` thống kê cặp byte liền kề và cài phép gộp `merge(ids, pair, new_id)` có test biên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_bpe/base.py` thống kê cặp byte liền kề và cài phép gộp `merge(ids, pair, new_id)` có test biên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngôn ngữ kể cả tiếng Việt/emoji.
- Bài 2: Triển khai & kiểm chứng Module `my_bpe/base.py` thống kê cặp byte liền kề và cài phép gộp `merge(ids, pair, new_id)` có test biên
- Sản phẩm đầu ra kiểm chứng: Module `my_bpe/base.py` thống kê cặp byte liền kề và cài phép gộp `merge(ids, pair, new_id)` có test biên

**Tags:** #k2_ai_llm_scratch #day83 #tokenizer #bpe #utf8_bytes

---

## Day 84 — Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` chuẩn 2 chiều.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 83 (Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến): Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngôn ngữ kể c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 85: Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt (Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs tiếng Anh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_bpe/basic.py` train từ vựng 512 token trên văn bản tiếng Việt và pass 100% round-trip `decode(encode(s)) == s`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_bpe/basic.py` train từ vựng 512 token trên văn bản tiếng Việt và pass 100% round-trip `decode(encode(s)) == s`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` chuẩn 2 chiều.
- Bài 2: Triển khai & kiểm chứng File `my_bpe/basic.py` train từ vựng 512 token trên văn bản tiếng Việt và pass 100% round-trip `decode(encode(s)) == s`
- Sản phẩm đầu ra kiểm chứng: File `my_bpe/basic.py` train từ vựng 512 token trên văn bản tiếng Việt và pass 100% round-trip `decode(encode(s)) == s`

**Tags:** #k2_ai_llm_scratch #day84 #bpe #encode_decode #vocab

---

## Day 85 — Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs tiếng Anh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 83 (Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến): Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngôn ngữ kể c; Day 84 (Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)): Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 86: Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp (Xử lý thẻ đặc biệt cho hội thoại multi-turn, tool calling và chống lỗi injection thẻ đặc biệt từ input người dùng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_bpe/regex_bpe.py` cài biểu thức tách từ Unicode và benchmark tỉ lệ nén tiếng Việt giảm 35% số token
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_bpe/regex_bpe.py` cài biểu thức tách từ Unicode và benchmark tỉ lệ nén tiếng Việt giảm 35% số token; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs tiếng Anh.
- Bài 2: Triển khai & kiểm chứng File `my_bpe/regex_bpe.py` cài biểu thức tách từ Unicode và benchmark tỉ lệ nén tiếng Việt giảm 35% số token
- Sản phẩm đầu ra kiểm chứng: File `my_bpe/regex_bpe.py` cài biểu thức tách từ Unicode và benchmark tỉ lệ nén tiếng Việt giảm 35% số token

**Tags:** #k2_ai_llm_scratch #day85 #regex_bpe #vietnamese_nlp #compression_ratio

---

## Day 86 — Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý thẻ đặc biệt cho hội thoại multi-turn, tool calling và chống lỗi injection thẻ đặc biệt từ input người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 83 (Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến): Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngôn ngữ kể c; Day 84 (Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)): Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` ; Day 85 (Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt): Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs tiếng Anh.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 87: Tự Code Tokenizer — Phần 5/5: Đối Chiếu `tiktoken`, `SentencePiece` & HuggingFace `tokenizers` (Rust) (So sánh BPE vs Unigram LM, tăng tốc tách từ hàng triệu dòng văn bản bằng `tokenizers` viết bằng Rust.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nâng cấp `my_bpe` hỗ trợ `special_tokens`, lưu/đọc JSON model và kiểm thử an toàn khi text chứa chuỗi `<|eos|>`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Nâng cấp `my_bpe` hỗ trợ `special_tokens`, lưu/đọc JSON model và kiểm thử an toàn khi text chứa chuỗi `<|eos|>`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý thẻ đặc biệt cho hội thoại multi-turn, tool calling và chống lỗi injection thẻ đặc b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý thẻ đặc biệt cho hội thoại multi-turn, tool calling và chống lỗi injection thẻ đặc biệt từ input người dùng.
- Bài 2: Triển khai & kiểm chứng Nâng cấp `my_bpe` hỗ trợ `special_tokens`, lưu/đọc JSON model và kiểm thử an toàn khi text chứa chuỗi `<|eos|>`
- Sản phẩm đầu ra kiểm chứng: Nâng cấp `my_bpe` hỗ trợ `special_tokens`, lưu/đọc JSON model và kiểm thử an toàn khi text chứa chuỗi `<|eos|>`

**Tags:** #k2_ai_llm_scratch #day86 #special_tokens #chatml #tokenizer_security

---

## Day 87 — Tự Code Tokenizer — Phần 5/5: Đối Chiếu `tiktoken`, `SentencePiece` & HuggingFace `tokenizers` (Rust)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh BPE vs Unigram LM, tăng tốc tách từ hàng triệu dòng văn bản bằng `tokenizers` viết bằng Rust.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 83 (Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến): Làm việc trực tiếp trên chuỗi byte `0..255` để không bao giờ gặp token `<UNK>` với mọi ngôn ngữ kể c; Day 84 (Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)): Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` ; Day 85 (Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt): Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs tiếng Anh.; Day 86 (Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp): Xử lý thẻ đặc biệt cho hội thoại multi-turn, tool calling và chống lỗi injection thẻ đặc biệt từ inp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 88: Ôn Tập Tích Lũy Chương 5: Trình Phân Tích Tokenizer & Mô Hình Ngôn Ngữ Sơ Khai (Kết nối dòng tiến hóa Bigram → MLP → WaveNet và BPE Tokenizer; giải thích 8 hiện tượng lỗi do tokenizer gây ra.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `train_vn_fast_tokenizer.py` huấn luyện tokenizer 16K từ vựng trên corpus lớn chỉ trong vài giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `train_vn_fast_tokenizer.py` huấn luyện tokenizer 16K từ vựng trên corpus lớn chỉ trong vài giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh BPE vs Unigram LM, tăng tốc tách từ hàng triệu dòng văn bản bằng `tokenizers` viết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Tokenizer — Phần 5/5: Đối Chiếu `tiktoken`, `SentencePiece` & HuggingFace `tokenizers` (Rust)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh BPE vs Unigram LM, tăng tốc tách từ hàng triệu dòng văn bản bằng `tokenizers` viết bằng Rust.
- Bài 2: Triển khai & kiểm chứng Script `train_vn_fast_tokenizer.py` huấn luyện tokenizer 16K từ vựng trên corpus lớn chỉ trong vài giây
- Sản phẩm đầu ra kiểm chứng: Script `train_vn_fast_tokenizer.py` huấn luyện tokenizer 16K từ vựng trên corpus lớn chỉ trong vài giây

**Tags:** #k2_ai_llm_scratch #day87 #tiktoken #sentencepiece #hf_tokenizers

---

## Day 88 — Ôn Tập Tích Lũy Chương 5: Trình Phân Tích Tokenizer & Mô Hình Ngôn Ngữ Sơ Khai
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 | Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối dòng tiến hóa Bigram → MLP → WaveNet và BPE Tokenizer; giải thích 8 hiện tượng lỗi do tokenizer gây ra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 84 (Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)): Lặp gộp cặp tần suất cao nhất đạt kích thước từ vựng `vocab_size`, xây hàm `encode()` và `decode()` ; Day 85 (Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt): Ngăn BPE gộp bừa chữ cái với dấu câu/con số, đo tỉ lệ nén (chars/token) cho tiếng Việt vs tiếng Anh.; Day 86 (Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp): Xử lý thẻ đặc biệt cho hội thoại multi-turn, tool calling và chống lỗi injection thẻ đặc biệt từ inp; Day 87 (Tự Code Tokenizer — Phần 5/5: Đối Chiếu `tiktoken`, `SentencePiece` & HuggingFace `tokenizers` (Rust)): So sánh BPE vs Unigram LM, tăng tốc tách từ hàng triệu dòng văn bản bằng `tokenizers` viết bằng Rust
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ CLI `tok_inspector.py` tô màu ranh giới token tiếng Việt + bộ 15 câu hỏi kiểm chứng kèm đáp án
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ CLI `tok_inspector.py` tô màu ranh giới token tiếng Việt + bộ 15 câu hỏi kiểm chứng kèm đáp án; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối dòng tiến hóa Bigram → MLP → WaveNet và BPE Tokenizer; giải thích 8 hiện tượng lỗi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 5: Trình Phân Tích Tokenizer & Mô Hình Ngôn Ngữ Sơ Khai
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối dòng tiến hóa Bigram → MLP → WaveNet và BPE Tokenizer
- Bài 2: giải thích 8 hiện tượng lỗi do tokenizer gây ra.
- Sản phẩm đầu ra kiểm chứng: Công cụ CLI `tok_inspector.py` tô màu ranh giới token tiếng Việt + bộ 15 câu hỏi kiểm chứng kèm đáp án

**Tags:** #k2_ai_llm_scratch #day88 #review #tokenizer #makemore

---

# Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba)

## Day 89 — Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nhanh gọn hơn LayerNorm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 90: Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask) (Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm token tương lai.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_llm/layers.py` (phần 1) cài `RMSNorm` và chứng minh giảm tham số tầng `lm_head` bằng Weight Tying
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_llm/layers.py` (phần 1) cài `RMSNorm` và chứng minh giảm tham số tầng `lm_head` bằng Weight Tying; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nhanh gọn hơn LayerNorm.
- Bài 2: Triển khai & kiểm chứng File `my_llm/layers.py` (phần 1) cài `RMSNorm` và chứng minh giảm tham số tầng `lm_head` bằng Weight Tying
- Sản phẩm đầu ra kiểm chứng: File `my_llm/layers.py` (phần 1) cài `RMSNorm` và chứng minh giảm tham số tầng `lm_head` bằng Weight Tying

**Tags:** #k2_ai_llm_scratch #day89 #transformer #rmsnorm #weight_tying

---

## Day 90 — Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm token tương lai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 89 (Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`): Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nhanh gọn hơ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 91: Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation) (Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ thuộc khoảng cách tươ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `causal_attn_test.py` kiểm chứng toán học rằng thay đổi token $t+1$ cho đạo hàm lên vị trí $t$ bằng đúng 0
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `causal_attn_test.py` kiểm chứng toán học rằng thay đổi token $t+1$ cho đạo hàm lên vị trí $t$ bằng đúng 0; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm token tương lai.
- Bài 2: Triển khai & kiểm chứng Script `causal_attn_test.py` kiểm chứng toán học rằng thay đổi token $t+1$ cho đạo hàm lên vị trí $t$ bằng đúng 0
- Sản phẩm đầu ra kiểm chứng: Script `causal_attn_test.py` kiểm chứng toán học rằng thay đổi token $t+1$ cho đạo hàm lên vị trí $t$ bằng đúng 0

**Tags:** #k2_ai_llm_scratch #day90 #self_attention #causal_mask #sdpa

---

## Day 91 — Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ thuộc khoảng cách tương đối $m - n$.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 89 (Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`): Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nhanh gọn hơ; Day 90 (Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)): Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm tok
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 92: Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache (So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache gấp 4–8×.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `rope_invariance_test.py` chứng minh bất biến dịch chuyển tương đối của RoPE với sai số $< 10^{-6}$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `rope_invariance_test.py` chứng minh bất biến dịch chuyển tương đối của RoPE với sai số $< 10^{-6}$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ thuộc khoảng cách tương đối $m - n$.
- Bài 2: Triển khai & kiểm chứng Script `rope_invariance_test.py` chứng minh bất biến dịch chuyển tương đối của RoPE với sai số $< 10^{-6}$
- Sản phẩm đầu ra kiểm chứng: Script `rope_invariance_test.py` chứng minh bất biến dịch chuyển tương đối của RoPE với sai số $< 10^{-6}$

**Tags:** #k2_ai_llm_scratch #day91 #rope #positional_encoding #complex_rotation

---

## Day 92 — Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache gấp 4–8×.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 89 (Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`): Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nhanh gọn hơ; Day 90 (Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)): Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm tok; Day 91 (Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)): Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 93: Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block (Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/Qwen.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_llm/attention_rope_gqa.py` cài RoPE + GQA, test shape `(B, T, C)` và đo giảm bộ nhớ KV-Cache 4×
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_llm/attention_rope_gqa.py` cài RoPE + GQA, test shape `(B, T, C)` và đo giảm bộ nhớ KV-Cache 4×; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache gấp 4–8×.
- Bài 2: Triển khai & kiểm chứng Module `my_llm/attention_rope_gqa.py` cài RoPE + GQA, test shape `(B, T, C)` và đo giảm bộ nhớ KV-Cache 4×
- Sản phẩm đầu ra kiểm chứng: Module `my_llm/attention_rope_gqa.py` cài RoPE + GQA, test shape `(B, T, C)` và đo giảm bộ nhớ KV-Cache 4×

**Tags:** #k2_ai_llm_scratch #day92 #gqa #mqa #kv_cache #attention

---

## Day 93 — Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/Qwen.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 89 (Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`): Khởi tạo bảng nhúng đầu vào/đầu ra dùng chung trọng số (Weight Tying) và viết `RMSNorm` nhanh gọn hơ; Day 90 (Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)): Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm tok; Day 91 (Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)): Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ t; Day 92 (Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache): So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 94: Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs (Xếp chồng $L$ block, thêm khởi tạo chuẩn $\sigma / \sqrt{2L}$ cho projection residual và tính chính xác tổng tham số + F)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_llm/block.py` ghép hoàn chỉnh 1 `TransformerBlock` (Pre-RMSNorm → GQA+RoPE → Pre-RMSNorm → SwiGLU)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_llm/block.py` ghép hoàn chỉnh 1 `TransformerBlock` (Pre-RMSNorm → GQA+RoPE → Pre-RMSNorm → SwiGLU); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/Qwen.
- Bài 2: Triển khai & kiểm chứng File `my_llm/block.py` ghép hoàn chỉnh 1 `TransformerBlock` (Pre-RMSNorm → GQA+RoPE → Pre-RMSNorm → SwiGLU)
- Sản phẩm đầu ra kiểm chứng: File `my_llm/block.py` ghép hoàn chỉnh 1 `TransformerBlock` (Pre-RMSNorm → GQA+RoPE → Pre-RMSNorm → SwiGLU)

**Tags:** #k2_ai_llm_scratch #day93 #swiglu #transformer_block #residual_stream

---

## Day 94 — Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xếp chồng $L$ block, thêm khởi tạo chuẩn $\sigma / \sqrt{2L}$ cho projection residual và tính chính xác tổng tham số + FLOPs/token.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 90 (Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)): Hiểu ma trận $Q, K, V$, vì sao chia cho $\sqrt{d_k}$ và dùng mặt nạ tam giác dưới ngăn nhìn trộm tok; Day 91 (Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)): Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ t; Day 92 (Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache): So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache ; Day 93 (Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block): Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/Qwen.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 95: Tự Code Transformer — Phần 6/7: Cài Đặt `KV-Cache` & Vòng Sinh Văn Bản Tăng Tốc 10× (Phân biệt pha Prefill (song song) và Decode (từng token), lưu lại $K, V$ quá khứ để giảm độ phức tạp từ $O(T^2)$ xuống $)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_llm/model.py` khởi tạo cấu hình 10M/50M/124M tham số, chạy forward + loss và in bảng đếm tham số từng tầng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_llm/model.py` khởi tạo cấu hình 10M/50M/124M tham số, chạy forward + loss và in bảng đếm tham số từng tầng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xếp chồng $L$ block, thêm khởi tạo chuẩn $\sigma / \sqrt{2L}$ cho projection residual và t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xếp chồng $L$ block, thêm khởi tạo chuẩn $\sigma / \sqrt{2L}$ cho projection residual và tính chính xác tổng tham số + FLOPs/token.
- Bài 2: Triển khai & kiểm chứng File `my_llm/model.py` khởi tạo cấu hình 10M/50M/124M tham số, chạy forward + loss và in bảng đếm tham số từng tầng
- Sản phẩm đầu ra kiểm chứng: File `my_llm/model.py` khởi tạo cấu hình 10M/50M/124M tham số, chạy forward + loss và in bảng đếm tham số từng tầng

**Tags:** #k2_ai_llm_scratch #day94 #llama_scratch #gpt_scratch #parameter_accounting

---

## Day 95 — Tự Code Transformer — Phần 6/7: Cài Đặt `KV-Cache` & Vòng Sinh Văn Bản Tăng Tốc 10×
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt pha Prefill (song song) và Decode (từng token), lưu lại $K, V$ quá khứ để giảm độ phức tạp từ $O(T^2)$ xuống $O(T)$.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 91 (Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)): Biểu diễn góc xoay vị trí trên cặp chiều chẵn/lẻ bằng số phức để tích vô hướng $q_m^T k_n$ chỉ phụ t; Day 92 (Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache): So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache ; Day 93 (Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block): Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/Qwen.; Day 94 (Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs): Xếp chồng $L$ block, thêm khởi tạo chuẩn $\sigma / \sqrt{2L}$ cho projection residual và tính chính 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 96: Tự Code Transformer — Phần 7/7: Giải Mã Nâng Cao — `Beam Search`, `Min-P`, `Repetition Penalty` & Dừng Chuỗi (`Stop Sequences`) (Ngăn mô hình lặp câu vô tận, cân bằng độ sáng tạo mượt hơn Top-p bằng `Min-P Sampling` và hỗ trợ `Beam Search` cho dịch )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_llm/generate.py` đo tốc độ tokens/giây có KV-Cache vs không KV-Cache và kiểm tra output khớp 100% từng logit
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_llm/generate.py` đo tốc độ tokens/giây có KV-Cache vs không KV-Cache và kiểm tra output khớp 100% từng logit; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt pha Prefill (song song) và Decode (từng token), lưu lại $K, V$ quá khứ để giảm đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 6/7: Cài Đặt `KV-Cache` & Vòng Sinh Văn Bản Tăng Tốc 10×
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt pha Prefill (song song) và Decode (từng token), lưu lại $K, V$ quá khứ để giảm độ phức tạp từ $O(T^2)$ xuống $O(T)$.
- Bài 2: Triển khai & kiểm chứng Module `my_llm/generate.py` đo tốc độ tokens/giây có KV-Cache vs không KV-Cache và kiểm tra output khớp 100% từng logit
- Sản phẩm đầu ra kiểm chứng: Module `my_llm/generate.py` đo tốc độ tokens/giây có KV-Cache vs không KV-Cache và kiểm tra output khớp 100% từng logit

**Tags:** #k2_ai_llm_scratch #day95 #kv_cache #prefill_decode #autoregressive

---

## Day 96 — Tự Code Transformer — Phần 7/7: Giải Mã Nâng Cao — `Beam Search`, `Min-P`, `Repetition Penalty` & Dừng Chuỗi (`Stop Sequences`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn mô hình lặp câu vô tận, cân bằng độ sáng tạo mượt hơn Top-p bằng `Min-P Sampling` và hỗ trợ `Beam Search` cho dịch thuật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 92 (Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache): So sánh trực diện MHA vs MQA vs GQA, viết hàm `repeat_kv` chuẩn xác và tính tiết kiệm VRAM KV-Cache ; Day 93 (Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block): Hiểu kiến trúc Pre-Norm Residual Stream và cổng nhân phi tuyến SwiGLU trong LLaMA/Mistral/Qwen.; Day 94 (Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs): Xếp chồng $L$ block, thêm khởi tạo chuẩn $\sigma / \sqrt{2L}$ cho projection residual và tính chính ; Day 95 (Tự Code Transformer — Phần 6/7: Cài Đặt `KV-Cache` & Vòng Sinh Văn Bản Tăng Tốc 10×): Phân biệt pha Prefill (song song) và Decode (từng token), lưu lại $K, V$ quá khứ để giảm độ phức tạp
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nâng cấp `my_llm/decoding_strategies.py` cài Min-P, Repetition/Frequency Penalty và Beam Search kèm benchmark chất lượng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Nâng cấp `my_llm/decoding_strategies.py` cài Min-P, Repetition/Frequency Penalty và Beam Search kèm benchmark chất lượng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn mô hình lặp câu vô tận, cân bằng độ sáng tạo mượt hơn Top-p bằng `Min-P Sampling` và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Transformer — Phần 7/7: Giải Mã Nâng Cao — `Beam Search`, `Min-P`, `Repetition Penalty` & Dừng Chuỗi (`Stop Sequences`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn mô hình lặp câu vô tận, cân bằng độ sáng tạo mượt hơn Top-p bằng `Min-P Sampling` và hỗ trợ `Beam Search` cho dịch thuật.
- Bài 2: Triển khai & kiểm chứng Nâng cấp `my_llm/decoding_strategies.py` cài Min-P, Repetition/Frequency Penalty và Beam Search kèm benchmark chất lượng
- Sản phẩm đầu ra kiểm chứng: Nâng cấp `my_llm/decoding_strategies.py` cài Min-P, Repetition/Frequency Penalty và Beam Search kèm benchmark chất lượng

**Tags:** #k2_ai_llm_scratch #day96 #min_p #beam_search #repetition_penalty

---

## Day 97 — Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $W_Q$ khi suy luận để tăng tốc decode.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 98: Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE` (Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượng KV-Cache vs MHA và)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mla_absorption_proof.py` kiểm chứng toán học phép gộp ma trận $Q W_{UK}^T c_{KV}$ khớp 100% bản chưa gộp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mla_absorption_proof.py` kiểm chứng toán học phép gộp ma trận $Q W_{UK}^T c_{KV}$ khớp 100% bản chưa gộp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $W_Q$ khi suy luận để tăng tốc decode.
- Bài 2: Triển khai & kiểm chứng Script `mla_absorption_proof.py` kiểm chứng toán học phép gộp ma trận $Q W_{UK}^T c_{KV}$ khớp 100% bản chưa gộp
- Sản phẩm đầu ra kiểm chứng: Script `mla_absorption_proof.py` kiểm chứng toán học phép gộp ma trận $Q W_{UK}^T c_{KV}$ khớp 100% bản chưa gộp

**Tags:** #k2_ai_llm_scratch #day97 #mla #matrix_absorption #kv_compression

---

## Day 98 — Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượng KV-Cache vs MHA và GQA.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 97 (Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)): Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $W_Q$ khi s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 99: Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params (Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưng chạy siêu nhanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_llm/mla_attention.py` tự cài MLA hoàn chỉnh bằng PyTorch và so sánh giảm 85% bộ nhớ KV-Cache so với MHA
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_llm/mla_attention.py` tự cài MLA hoàn chỉnh bằng PyTorch và so sánh giảm 85% bộ nhớ KV-Cache so với MHA; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượng KV-Cache vs MHA và GQA.
- Bài 2: Triển khai & kiểm chứng Module `my_llm/mla_attention.py` tự cài MLA hoàn chỉnh bằng PyTorch và so sánh giảm 85% bộ nhớ KV-Cache so với MHA
- Sản phẩm đầu ra kiểm chứng: Module `my_llm/mla_attention.py` tự cài MLA hoàn chỉnh bằng PyTorch và so sánh giảm 85% bộ nhớ KV-Cache so với MHA

**Tags:** #k2_ai_llm_scratch #day98 #mla #deepseek #decoupled_rope

---

## Day 99 — Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưng chạy siêu nhanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 97 (Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)): Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $W_Q$ khi s; Day 98 (Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`): Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 100: Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ (Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Free bias balancing (ki)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_llm/moe_basic.py` cài tầng `TopKRouter` + 8 Expert và xác nhận chỉ 2/8 expert được tính cho mỗi token
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_llm/moe_basic.py` cài tầng `TopKRouter` + 8 Expert và xác nhận chỉ 2/8 expert được tính cho mỗi token; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hìn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưng chạy siêu nhanh.
- Bài 2: Triển khai & kiểm chứng Module `my_llm/moe_basic.py` cài tầng `TopKRouter` + 8 Expert và xác nhận chỉ 2/8 expert được tính cho mỗi token
- Sản phẩm đầu ra kiểm chứng: Module `my_llm/moe_basic.py` cài tầng `TopKRouter` + 8 Expert và xác nhận chỉ 2/8 expert được tính cho mỗi token

**Tags:** #k2_ai_llm_scratch #day99 #moe #sparse_routing #experts

---

## Day 100 — Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Free bias balancing (kiểu DeepSeek-V3).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 97 (Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)): Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $W_Q$ khi s; Day 98 (Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`): Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượn; Day 99 (Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params): Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 101: Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa (Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nâng cấp `my_llm/moe_v3.py` thêm 2 Shared Experts + cơ chế tự cân bằng tải không làm nhiễu hàm mất mát chính
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Nâng cấp `my_llm/moe_v3.py` thêm 2 Shared Experts + cơ chế tự cân bằng tải không làm nhiễu hàm mất mát chính; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliar
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Free bias balancing (kiểu DeepSeek-V3).
- Bài 2: Triển khai & kiểm chứng Nâng cấp `my_llm/moe_v3.py` thêm 2 Shared Experts + cơ chế tự cân bằng tải không làm nhiễu hàm mất mát chính
- Sản phẩm đầu ra kiểm chứng: Nâng cấp `my_llm/moe_v3.py` thêm 2 Shared Experts + cơ chế tự cân bằng tải không làm nhiễu hàm mất mát chính

**Tags:** #k2_ai_llm_scratch #day100 #fine_grained_moe #shared_experts #load_balancing

---

## Day 101 — Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 97 (Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)): Hiểu cách nén $(K, V)$ thành 1 vector ẩn $c_{KV}$ siêu nhỏ và nhân gộp ma trận chiếu vào $W_Q$ khi s; Day 98 (Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`): Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượn; Day 99 (Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params): Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưn; Day 100 (Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ): Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Fre
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 102: Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain (Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn đạp Speculative Dec)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `moe_routing_stats.py` huấn luyện mini-MoE trên dữ liệu hỗn hợp (Code + Văn xuôi) và vẽ biểu đồ phân bổ expert
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `moe_routing_stats.py` huấn luyện mini-MoE trên dữ liệu hỗn hợp (Code + Văn xuôi) và vẽ biểu đồ phân bổ expert; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng vă
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.
- Bài 2: Triển khai & kiểm chứng Script `moe_routing_stats.py` huấn luyện mini-MoE trên dữ liệu hỗn hợp (Code + Văn xuôi) và vẽ biểu đồ phân bổ expert
- Sản phẩm đầu ra kiểm chứng: Script `moe_routing_stats.py` huấn luyện mini-MoE trên dữ liệu hỗn hợp (Code + Văn xuôi) và vẽ biểu đồ phân bổ expert

**Tags:** #k2_ai_llm_scratch #day101 #moe_capacity #routing_analysis

---

## Day 102 — Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn đạp Speculative Decoding.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 98 (Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`): Tách nhánh mang thông tin vị trí RoPE riêng để không phá vỡ phép nén ma trận, đo trực tiếp dung lượn; Day 99 (Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params): Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưn; Day 100 (Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ): Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Fre; Day 101 (Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa): Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 103: Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention (Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_llm/mtp_head.py` gắn tầng dự đoán 2 token tương lai vào `MiniLLaMA` và tính tổng loss có trọng số
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_llm/mtp_head.py` gắn tầng dự đoán 2 token tương lai vào `MiniLLaMA` và tính tổng loss có trọng số; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn đạp Speculative Decoding.
- Bài 2: Triển khai & kiểm chứng Module `my_llm/mtp_head.py` gắn tầng dự đoán 2 token tương lai vào `MiniLLaMA` và tính tổng loss có trọng số
- Sản phẩm đầu ra kiểm chứng: Module `my_llm/mtp_head.py` gắn tầng dự đoán 2 token tương lai vào `MiniLLaMA` và tính tổng loss có trọng số

**Tags:** #k2_ai_llm_scratch #day102 #mtp #multi_token_prediction #deepseek

---

## Day 103 — Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 99 (Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params): Cách chia FFN thành nhiều Expert nhỏ, chỉ kích hoạt Top-k chuyên gia mỗi token giúp mô hình lớn nhưn; Day 100 (Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ): Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Fre; Day 101 (Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa): Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.; Day 102 (Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain): Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 104: Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$ (Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu token với bộ nhớ cố đị)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `rope_yarn_extrapolation.py` cài YaRN scaling và kiểm chứng Perplexity trên độ dài gấp 4× lúc huấn luyện
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `rope_yarn_extrapolation.py` cài YaRN scaling và kiểm chứng Perplexity trên độ dài gấp 4× lúc huấn luyện; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.
- Bài 2: Triển khai & kiểm chứng Script `rope_yarn_extrapolation.py` cài YaRN scaling và kiểm chứng Perplexity trên độ dài gấp 4× lúc huấn luyện
- Sản phẩm đầu ra kiểm chứng: Script `rope_yarn_extrapolation.py` cài YaRN scaling và kiểm chứng Perplexity trên độ dài gấp 4× lúc huấn luyện

**Tags:** #k2_ai_llm_scratch #day103 #yarn #long_context #sliding_window

---

## Day 104 — Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu token với bộ nhớ cố định.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 100 (Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ): Giải quyết lỗi sụp đổ định tuyến (Router Collapse) bằng Shared Experts cố định và Auxiliary-Loss-Fre; Day 101 (Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa): Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.; Day 102 (Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain): Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn; Day 103 (Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention): Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 105: Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào (Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin chọn lọc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_ssm/discretize_ssm.py` cài SSM tuyến tính dạng truy hồi (recurrent) và dạng tích chập khớp nhau hoàn toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_ssm/discretize_ssm.py` cài SSM tuyến tính dạng truy hồi (recurrent) và dạng tích chập khớp nhau hoàn toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu token với bộ nhớ cố định.
- Bài 2: Triển khai & kiểm chứng Module `my_ssm/discretize_ssm.py` cài SSM tuyến tính dạng truy hồi (recurrent) và dạng tích chập khớp nhau hoàn toàn
- Sản phẩm đầu ra kiểm chứng: Module `my_ssm/discretize_ssm.py` cài SSM tuyến tính dạng truy hồi (recurrent) và dạng tích chập khớp nhau hoàn toàn

**Tags:** #k2_ai_llm_scratch #day104 #ssm #state_space #linear_time

---

## Day 105 — Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin chọn lọc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 101 (Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa): Xử lý mất cân bằng batch trên phần cứng và thống kê xem từng Expert học chuyên sâu mảng văn bản nào.; Day 102 (Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain): Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn; Day 103 (Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention): Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.; Day 104 (Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$): Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu to
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 106: Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron) (Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫn độ chuẩn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_ssm/mini_mamba.py` tự cài 1 khối Selective SSM (Mamba Block) bằng PyTorch thuần chạy bài toán ghi nhớ chọn lọc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_ssm/mini_mamba.py` tự cài 1 khối Selective SSM (Mamba Block) bằng PyTorch thuần chạy bài toán ghi nhớ chọn lọc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin chọn lọc.
- Bài 2: Triển khai & kiểm chứng Module `my_ssm/mini_mamba.py` tự cài 1 khối Selective SSM (Mamba Block) bằng PyTorch thuần chạy bài toán ghi nhớ chọn lọc
- Sản phẩm đầu ra kiểm chứng: Module `my_ssm/mini_mamba.py` tự cài 1 khối Selective SSM (Mamba Block) bằng PyTorch thuần chạy bài toán ghi nhớ chọn lọc

**Tags:** #k2_ai_llm_scratch #day105 #mamba #selective_scan #ssm

---

## Day 106 — Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫn độ chuẩn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 102 (Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain): Thêm các đầu dự đoán nối tiếp $t+1, t+2, t+3$ giúp mô hình lập kế hoạch ngữ nghĩa sâu hơn và làm bàn; Day 103 (Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention): Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.; Day 104 (Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$): Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu to; Day 105 (Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào): Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 107: Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors) (Đọc tệp `safetensors`, đối chiếu tên tensor từng tầng và xác minh mô hình tự viết sinh ra cùng chuỗi chữ như bản gốc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_ssm/hybrid_lm.py` lắp ráp mô hình lai Mamba-Attention và so sánh RAM tiêu thụ ở độ dài chuỗi 4.096
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_ssm/hybrid_lm.py` lắp ráp mô hình lai Mamba-Attention và so sánh RAM tiêu thụ ở độ dài chuỗi 4.096; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫn độ chuẩn.
- Bài 2: Triển khai & kiểm chứng File `my_ssm/hybrid_lm.py` lắp ráp mô hình lai Mamba-Attention và so sánh RAM tiêu thụ ở độ dài chuỗi 4.096
- Sản phẩm đầu ra kiểm chứng: File `my_ssm/hybrid_lm.py` lắp ráp mô hình lai Mamba-Attention và so sánh RAM tiêu thụ ở độ dài chuỗi 4.096

**Tags:** #k2_ai_llm_scratch #day106 #hybrid_llm #jamba #mamba_attention

---

## Day 107 — Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc tệp `safetensors`, đối chiếu tên tensor từng tầng và xác minh mô hình tự viết sinh ra cùng chuỗi chữ như bản gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 103 (Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention): Kéo dài cửa sổ ngữ cảnh từ 2K lên 32K–128K token bằng hiệu chỉnh tần số RoPE và cơ chế cửa sổ trượt.; Day 104 (Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$): Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu to; Day 105 (Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào): Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin c; Day 106 (Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)): Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫn độ chuẩn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 108: Tăng Tốc Sinh Văn Bản Không Giảm Chất Lượng: Speculative Decoding Từ Số 0 (Dùng mô hình nháp nhỏ (hoặc đầu MTP) sinh nhanh $K$ token rồi xác minh song song trong 1 bước của mô hình lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `load_gpt2_into_custom.py` nạp trọng số GPT-2 124M vào lớp tự viết và xác nhận đầu ra khớp hoàn toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `load_gpt2_into_custom.py` nạp trọng số GPT-2 124M vào lớp tự viết và xác nhận đầu ra khớp hoàn toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc tệp `safetensors`, đối chiếu tên tensor từng tầng và xác minh mô hình tự viết sinh ra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc tệp `safetensors`, đối chiếu tên tensor từng tầng và xác minh mô hình tự viết sinh ra cùng chuỗi chữ như bản gốc.
- Bài 2: Triển khai & kiểm chứng Script `load_gpt2_into_custom.py` nạp trọng số GPT-2 124M vào lớp tự viết và xác nhận đầu ra khớp hoàn toàn
- Sản phẩm đầu ra kiểm chứng: Script `load_gpt2_into_custom.py` nạp trọng số GPT-2 124M vào lớp tự viết và xác nhận đầu ra khớp hoàn toàn

**Tags:** #k2_ai_llm_scratch #day107 #safetensors #weight_loading #reproduce_gpt2

---

## Day 108 — Tăng Tốc Sinh Văn Bản Không Giảm Chất Lượng: Speculative Decoding Từ Số 0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng mô hình nháp nhỏ (hoặc đầu MTP) sinh nhanh $K$ token rồi xác minh song song trong 1 bước của mô hình lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 104 (Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$): Hiểu hệ phương trình trạng thái liên tục → rời rạc hóa (ZOH) và vì sao SSM xử lý chuỗi hàng triệu to; Day 105 (Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào): Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin c; Day 106 (Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)): Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫn độ chuẩn; Day 107 (Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors)): Đọc tệp `safetensors`, đối chiếu tên tensor từng tầng và xác minh mô hình tự viết sinh ra cùng chuỗi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 109: Ôn Tập Tích Lũy Chương 6: Bảng So Sánh Toàn Cảnh Kiến Trúc LLM 2019–2026 (So sánh trực diện MHA/GQA/MLA, Dense/MoE, NTP/MTP và Transformer/Mamba/Hybrid qua 20 câu thiết kế kiến trúc kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `speculative_decode_lab.py` tự cài thuật toán kiểm định chấp nhận/từ chối đảm bảo giữ nguyên phân phối gốc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `speculative_decode_lab.py` tự cài thuật toán kiểm định chấp nhận/từ chối đảm bảo giữ nguyên phân phối gốc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng mô hình nháp nhỏ (hoặc đầu MTP) sinh nhanh $K$ token rồi xác minh song song trong 1 b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tăng Tốc Sinh Văn Bản Không Giảm Chất Lượng: Speculative Decoding Từ Số 0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng mô hình nháp nhỏ (hoặc đầu MTP) sinh nhanh $K$ token rồi xác minh song song trong 1 bước của mô hình lớn.
- Bài 2: Triển khai & kiểm chứng Script `speculative_decode_lab.py` tự cài thuật toán kiểm định chấp nhận/từ chối đảm bảo giữ nguyên phân phối gốc
- Sản phẩm đầu ra kiểm chứng: Script `speculative_decode_lab.py` tự cài thuật toán kiểm định chấp nhận/từ chối đảm bảo giữ nguyên phân phối gốc

**Tags:** #k2_ai_llm_scratch #day108 #speculative_decoding #inference_speedup

---

## Day 109 — Ôn Tập Tích Lũy Chương 6: Bảng So Sánh Toàn Cảnh Kiến Trúc LLM 2019–2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) | Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh trực diện MHA/GQA/MLA, Dense/MoE, NTP/MTP và Transformer/Mamba/Hybrid qua 20 câu thiết kế kiến trúc kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 105 (Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào): Biến ma trận $\Delta, B, C$ thành hàm của input $x_t$ giúp mô hình tự chọn nhớ hoặc quên thông tin c; Day 106 (Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)): Kết hợp 7 tầng Mamba siêu nhanh + 1 tầng Attention truy xuất chính xác để đạt cả tốc độ lẫn độ chuẩn; Day 107 (Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors)): Đọc tệp `safetensors`, đối chiếu tên tensor từng tầng và xác minh mô hình tự viết sinh ra cùng chuỗi; Day 108 (Tăng Tốc Sinh Văn Bản Không Giảm Chất Lượng: Speculative Decoding Từ Số 0): Dùng mô hình nháp nhỏ (hoặc đầu MTP) sinh nhanh $K$ token rồi xác minh song song trong 1 bước của mô
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test kiến trúc `test_all_llm_blocks.py` chạy xác minh shape, gradient và KV-Cache cho cả MiniLLaMA, MLA, MoE và Mamba
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test kiến trúc `test_all_llm_blocks.py` chạy xác minh shape, gradient và KV-Cache cho cả MiniLLaMA, MLA, MoE và Mamba; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh trực diện MHA/GQA/MLA, Dense/MoE, NTP/MTP và Transformer/Mamba/Hybrid qua 20 câu t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 6: Bảng So Sánh Toàn Cảnh Kiến Trúc LLM 2019–2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh trực diện MHA/GQA/MLA, Dense/MoE, NTP/MTP và Transformer/Mamba/Hybrid qua 20 câu thiết kế kiến trúc kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bộ test kiến trúc `test_all_llm_blocks.py` chạy xác minh shape, gradient và KV-Cache cho cả MiniLLaMA, MLA, MoE và Mamba
- Sản phẩm đầu ra kiểm chứng: Bộ test kiến trúc `test_all_llm_blocks.py` chạy xác minh shape, gradient và KV-Cache cho cả MiniLLaMA, MLA, MoE và Mamba

**Tags:** #k2_ai_llm_scratch #day109 #review #llm_architecture #2026

---

# Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336)

## Day 110 — Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII nhạy cảm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 111: Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication) (Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận; cài MinHash LSH bằng Python.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `corpus_cleaner.py` làm sạch bộ văn bản thô, thống kê tỉ lệ giữ lại và loại bỏ văn bản rác
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `corpus_cleaner.py` làm sạch bộ văn bản thô, thống kê tỉ lệ giữ lại và loại bỏ văn bản rác; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII nhạy cảm.
- Bài 2: Triển khai & kiểm chứng Pipeline `corpus_cleaner.py` làm sạch bộ văn bản thô, thống kê tỉ lệ giữ lại và loại bỏ văn bản rác
- Sản phẩm đầu ra kiểm chứng: Pipeline `corpus_cleaner.py` làm sạch bộ văn bản thô, thống kê tỉ lệ giữ lại và loại bỏ văn bản rác

**Tags:** #k2_ai_llm_scratch #day110 #data_engineering #fineweb #text_cleaning

---

## Day 111 — Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận; cài MinHash LSH bằng Python.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 110 (Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)): Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII nhạy cảm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 112: Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing (Lưu trước token dạng mảng nhị phân `uint16`/`uint32` `memmap` và đóng gói chuỗi không lãng phí token đệm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `minhash_dedup.py` phát hiện và loại bỏ văn bản trùng gần giống ≥ 80% trên 20.000 đoạn văn trong vài giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `minhash_dedup.py` phát hiện và loại bỏ văn bản trùng gần giống ≥ 80% trên 20.000 đoạn văn trong vài giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận; cài MinHash L
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận
- Bài 2: cài MinHash LSH bằng Python.
- Sản phẩm đầu ra kiểm chứng: Module `minhash_dedup.py` phát hiện và loại bỏ văn bản trùng gần giống ≥ 80% trên 20.000 đoạn văn trong vài giây

**Tags:** #k2_ai_llm_scratch #day111 #minhash #lsh #deduplication

---

## Day 112 — Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu trước token dạng mảng nhị phân `uint16`/`uint32` `memmap` và đóng gói chuỗi không lãng phí token đệm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 110 (Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)): Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII nhạy cảm.; Day 111 (Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)): Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận; cài MinHash LSH bằng Py
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 113: Bộ Lọc Chất Lượng Bằng Mô Hình Nhỏ (`FastText` / `DeBERTa` Classifier Kiểu `FineWeb-Edu`) (Chấm điểm giá trị giáo dục 0–5 cho từng tài liệu bằng bộ phân loại siêu nhẹ để giữ lại tinh hoa tri thức thay vì chỉ lọc)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `bin_shard_builder.py` nén văn bản thành `.bin` memmap đọc ngẫu nhiên $O(1)$ không tốn RAM
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `bin_shard_builder.py` nén văn bản thành `.bin` memmap đọc ngẫu nhiên $O(1)$ không tốn RAM; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lưu trước token dạng mảng nhị phân `uint16`/`uint32` `memmap` và đóng gói chuỗi không lãng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu trước token dạng mảng nhị phân `uint16`/`uint32` `memmap` và đóng gói chuỗi không lãng phí token đệm.
- Bài 2: Triển khai & kiểm chứng Công cụ `bin_shard_builder.py` nén văn bản thành `.bin` memmap đọc ngẫu nhiên $O(1)$ không tốn RAM
- Sản phẩm đầu ra kiểm chứng: Công cụ `bin_shard_builder.py` nén văn bản thành `.bin` memmap đọc ngẫu nhiên $O(1)$ không tốn RAM

**Tags:** #k2_ai_llm_scratch #day112 #memmap #sequence_packing #data_sharding

---

## Day 113 — Bộ Lọc Chất Lượng Bằng Mô Hình Nhỏ (`FastText` / `DeBERTa` Classifier Kiểu `FineWeb-Edu`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chấm điểm giá trị giáo dục 0–5 cho từng tài liệu bằng bộ phân loại siêu nhẹ để giữ lại tinh hoa tri thức thay vì chỉ lọc regex.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 110 (Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)): Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII nhạy cảm.; Day 111 (Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)): Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận; cài MinHash LSH bằng Py; Day 112 (Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing): Lưu trước token dạng mảng nhị phân `uint16`/`uint32` `memmap` và đóng gói chuỗi không lãng phí token
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 114: Đọc Luồng Dữ Liệu Tốc Độ Cao (`WebDataset` / `StreamingDataset`) & Kiểm Tra Nhiễm Tập Test (Decontamination) (Đảm bảo dữ liệu đánh giá benchmark không bị lọt vào tập huấn luyện bằng đối chiếu n-gram.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `edu_quality_scorer.py` huấn luyện bộ phân loại nhẹ chấm điểm chất lượng văn bản tiếng Việt/Anh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `edu_quality_scorer.py` huấn luyện bộ phân loại nhẹ chấm điểm chất lượng văn bản tiếng Việt/Anh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chấm điểm giá trị giáo dục 0–5 cho từng tài liệu bằng bộ phân loại siêu nhẹ để giữ lại tin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bộ Lọc Chất Lượng Bằng Mô Hình Nhỏ (`FastText` / `DeBERTa` Classifier Kiểu `FineWeb-Edu`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chấm điểm giá trị giáo dục 0–5 cho từng tài liệu bằng bộ phân loại siêu nhẹ để giữ lại tinh hoa tri thức thay vì chỉ lọc regex.
- Bài 2: Triển khai & kiểm chứng Script `edu_quality_scorer.py` huấn luyện bộ phân loại nhẹ chấm điểm chất lượng văn bản tiếng Việt/Anh
- Sản phẩm đầu ra kiểm chứng: Script `edu_quality_scorer.py` huấn luyện bộ phân loại nhẹ chấm điểm chất lượng văn bản tiếng Việt/Anh

**Tags:** #k2_ai_llm_scratch #day113 #fineweb_edu #quality_filtering #fasttext

---

## Day 114 — Đọc Luồng Dữ Liệu Tốc Độ Cao (`WebDataset` / `StreamingDataset`) & Kiểm Tra Nhiễm Tập Test (Decontamination)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo dữ liệu đánh giá benchmark không bị lọt vào tập huấn luyện bằng đối chiếu n-gram.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 110 (Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)): Trích văn bản sạch từ HTML, lọc ngôn ngữ tiếng Việt/Anh, loại dòng rác, quảng cáo và PII nhạy cảm.; Day 111 (Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)): Vì sao văn bản lặp làm LLM học vẹt (memorization) và giảm năng lực suy luận; cài MinHash LSH bằng Py; Day 112 (Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing): Lưu trước token dạng mảng nhị phân `uint16`/`uint32` `memmap` và đóng gói chuỗi không lãng phí token; Day 113 (Bộ Lọc Chất Lượng Bằng Mô Hình Nhỏ (`FastText` / `DeBERTa` Classifier Kiểu `FineWeb-Edu`)): Chấm điểm giá trị giáo dục 0–5 cho từng tài liệu bằng bộ phân loại siêu nhẹ để giữ lại tinh hoa tri 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `decontaminate_check.py` quét 13-gram phát hiện trùng lặp giữa tập train và tập benchmark
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `decontaminate_check.py` quét 13-gram phát hiện trùng lặp giữa tập train và tập benchmark; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đảm bảo dữ liệu đánh giá benchmark không bị lọt vào tập huấn luyện bằng đối chiếu n-gram.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đọc Luồng Dữ Liệu Tốc Độ Cao (`WebDataset` / `StreamingDataset`) & Kiểm Tra Nhiễm Tập Test (Decontamination)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo dữ liệu đánh giá benchmark không bị lọt vào tập huấn luyện bằng đối chiếu n-gram.
- Bài 2: Triển khai & kiểm chứng Script `decontaminate_check.py` quét 13-gram phát hiện trùng lặp giữa tập train và tập benchmark
- Sản phẩm đầu ra kiểm chứng: Script `decontaminate_check.py` quét 13-gram phát hiện trùng lặp giữa tập train và tập benchmark

**Tags:** #k2_ai_llm_scratch #day114 #decontamination #webdataset #data_hygiene

---

## Day 115 — Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B–8B hiện đại được train vượt chuẩn (1000+ tokens/param) để rẻ lúc suy luận.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 116: Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn (Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate theo quy tắc căn bậc )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `scaling_budget_planner.py` tính bảng đánh đổi chi phí Train vs chi phí Serving cho mô hình 1B/3B/8B
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `scaling_budget_planner.py` tính bảng đánh đổi chi phí Train vs chi phí Serving cho mô hình 1B/3B/8B; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B–8B hiện đại được train vượt chuẩn (1000+ tokens/param) để rẻ lúc suy luận.
- Bài 2: Triển khai & kiểm chứng Công cụ `scaling_budget_planner.py` tính bảng đánh đổi chi phí Train vs chi phí Serving cho mô hình 1B/3B/8B
- Sản phẩm đầu ra kiểm chứng: Công cụ `scaling_budget_planner.py` tính bảng đánh đổi chi phí Train vs chi phí Serving cho mô hình 1B/3B/8B

**Tags:** #k2_ai_llm_scratch #day115 #scaling_laws #chinchilla #overtraining

---

## Day 116 — Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate theo quy tắc căn bậc hai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 115 (Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)): Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B–8B hiện đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 117: Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số) (Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định kỳ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `batch_scaling_exp.py` đo đường cong loss trên batch 16/64/256 để xác định ngưỡng hiệu quả phần cứng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `batch_scaling_exp.py` đo đường cong loss trên batch 16/64/256 để xác định ngưỡng hiệu quả phần cứng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate theo quy tắc căn bậc hai.
- Bài 2: Triển khai & kiểm chứng Lab `batch_scaling_exp.py` đo đường cong loss trên batch 16/64/256 để xác định ngưỡng hiệu quả phần cứng
- Sản phẩm đầu ra kiểm chứng: Lab `batch_scaling_exp.py` đo đường cong loss trên batch 16/64/256 để xác định ngưỡng hiệu quả phần cứng

**Tags:** #k2_ai_llm_scratch #day116 #batch_size #gradient_noise_scale #scaling

---

## Day 117 — Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định kỳ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 115 (Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)): Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B–8B hiện đ; Day 116 (Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn): Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 118: Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss` (Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuật QK-Norm + z-loss.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `pretrain_mini_llm.py` chạy huấn luyện thật 500 bước trên CPU/GPU nhỏ thấy val loss giảm và mẫu sinh chữ rõ dần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `pretrain_mini_llm.py` chạy huấn luyện thật 500 bước trên CPU/GPU nhỏ thấy val loss giảm và mẫu sinh chữ rõ dần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 +
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định kỳ.
- Bài 2: Triển khai & kiểm chứng Script `pretrain_mini_llm.py` chạy huấn luyện thật 500 bước trên CPU/GPU nhỏ thấy val loss giảm và mẫu sinh chữ rõ dần
- Sản phẩm đầu ra kiểm chứng: Script `pretrain_mini_llm.py` chạy huấn luyện thật 500 bước trên CPU/GPU nhỏ thấy val loss giảm và mẫu sinh chữ rõ dần

**Tags:** #k2_ai_llm_scratch #day117 #pretraining #mini_llm #adamw

---

## Day 118 — Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuật QK-Norm + z-loss.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 115 (Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)): Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B–8B hiện đ; Day 116 (Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn): Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate t; Day 117 (Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)): Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 119: Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization) (Tìm Learning Rate tối ưu trên mô hình nháp 10M rồi giữ nguyên LR khi phóng to lên 1B+ mà không phải dò lại tốn kém.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `train_pathology_fix.py` cố tình gây 3 sự cố `NaN`/loss spike rồi khắc phục bằng QK-Norm, clip norm và skip-batch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `train_pathology_fix.py` cố tình gây 3 sự cố `NaN`/loss spike rồi khắc phục bằng QK-Norm, clip norm và skip-batch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuậ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuật QK-Norm + z-loss.
- Bài 2: Triển khai & kiểm chứng Lab `train_pathology_fix.py` cố tình gây 3 sự cố `NaN`/loss spike rồi khắc phục bằng QK-Norm, clip norm và skip-batch
- Sản phẩm đầu ra kiểm chứng: Lab `train_pathology_fix.py` cố tình gây 3 sự cố `NaN`/loss spike rồi khắc phục bằng QK-Norm, clip norm và skip-batch

**Tags:** #k2_ai_llm_scratch #day118 #nan_loss #qk_norm #train_debugging

---

## Day 119 — Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tìm Learning Rate tối ưu trên mô hình nháp 10M rồi giữ nguyên LR khi phóng to lên 1B+ mà không phải dò lại tốn kém.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 115 (Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)): Tính ngân sách FLOPs ($C \approx 6ND$), tỉ lệ vàng 20 tokens/param và lý do mô hình nhỏ 1B–8B hiện đ; Day 116 (Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn): Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate t; Day 117 (Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)): Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định; Day 118 (Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`): Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuật QK-Norm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 120: Lịch Trình Dữ Liệu (Data Curriculum) & Pha Anneal/Mid-Training (Kéo Dài Ngữ Cảnh & Dữ Liệu Chất Lượng Cao) (Kỹ thuật WSD (Warmup-Stable-Decay) và tăng tỉ trọng sách/code/toán ở 10% bước cuối để nhảy vọt trí thông minh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mup_scaling_demo.py` kiểm chứng đồ thị LR tối ưu ổn định qua 3 độ rộng tầng `d_model = 64, 128, 256`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mup_scaling_demo.py` kiểm chứng đồ thị LR tối ưu ổn định qua 3 độ rộng tầng `d_model = 64, 128, 256`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tìm Learning Rate tối ưu trên mô hình nháp 10M rồi giữ nguyên LR khi phóng to lên 1B+ mà k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tìm Learning Rate tối ưu trên mô hình nháp 10M rồi giữ nguyên LR khi phóng to lên 1B+ mà không phải dò lại tốn kém.
- Bài 2: Triển khai & kiểm chứng Script `mup_scaling_demo.py` kiểm chứng đồ thị LR tối ưu ổn định qua 3 độ rộng tầng `d_model = 64, 128, 256`
- Sản phẩm đầu ra kiểm chứng: Script `mup_scaling_demo.py` kiểm chứng đồ thị LR tối ưu ổn định qua 3 độ rộng tầng `d_model = 64, 128, 256`

**Tags:** #k2_ai_llm_scratch #day119 #mup #hyperparameter_transfer #scaling

---

## Day 120 — Lịch Trình Dữ Liệu (Data Curriculum) & Pha Anneal/Mid-Training (Kéo Dài Ngữ Cảnh & Dữ Liệu Chất Lượng Cao)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kỹ thuật WSD (Warmup-Stable-Decay) và tăng tỉ trọng sách/code/toán ở 10% bước cuối để nhảy vọt trí thông minh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 116 (Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn): Hiểu vì sao tăng batch size vượt ngưỡng gây tốn FLOPs lãng phí và cách tự điều chỉnh learning rate t; Day 117 (Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)): Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định; Day 118 (Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`): Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuật QK-Norm ; Day 119 (Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization)): Tìm Learning Rate tối ưu trên mô hình nháp 10M rồi giữ nguyên LR khi phóng to lên 1B+ mà không phải 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 121: Pha Huấn Luyện Mở Rộng Ngữ Cảnh Dài (`Continued Pretraining` 4K → 32K/128K + `Ring Attention`) (Điều chỉnh tham số tần số gốc `rope_theta`, trộn dữ liệu sách dài và hiểu kỹ thuật `Ring Attention` chia chuỗi dài lên n)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `wsd_scheduler.py` cài lịch WSD và cấu hình chuyển đổi tỉ lệ dữ liệu ở pha decay
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `wsd_scheduler.py` cài lịch WSD và cấu hình chuyển đổi tỉ lệ dữ liệu ở pha decay; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kỹ thuật WSD (Warmup-Stable-Decay) và tăng tỉ trọng sách/code/toán ở 10% bước cuối để nhảy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lịch Trình Dữ Liệu (Data Curriculum) & Pha Anneal/Mid-Training (Kéo Dài Ngữ Cảnh & Dữ Liệu Chất Lượng Cao)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kỹ thuật WSD (Warmup-Stable-Decay) và tăng tỉ trọng sách/code/toán ở 10% bước cuối để nhảy vọt trí thông minh.
- Bài 2: Triển khai & kiểm chứng Module `wsd_scheduler.py` cài lịch WSD và cấu hình chuyển đổi tỉ lệ dữ liệu ở pha decay
- Sản phẩm đầu ra kiểm chứng: Module `wsd_scheduler.py` cài lịch WSD và cấu hình chuyển đổi tỉ lệ dữ liệu ở pha decay

**Tags:** #k2_ai_llm_scratch #day120 #wsd_schedule #mid_training #data_curriculum

---

## Day 121 — Pha Huấn Luyện Mở Rộng Ngữ Cảnh Dài (`Continued Pretraining` 4K → 32K/128K + `Ring Attention`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điều chỉnh tham số tần số gốc `rope_theta`, trộn dữ liệu sách dài và hiểu kỹ thuật `Ring Attention` chia chuỗi dài lên nhiều GPU.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 117 (Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)): Ghép memmap shards + `MiniLLaMA` + AdamW (tách weight decay 2D vs 1D) + Cosine LR + BF16 + Eval định; Day 118 (Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`): Chẩn đoán nguyên nhân bùng nổ số học (attention logit lớn, LR cao, dữ liệu lỗi) và kỹ thuật QK-Norm ; Day 119 (Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization)): Tìm Learning Rate tối ưu trên mô hình nháp 10M rồi giữ nguyên LR khi phóng to lên 1B+ mà không phải ; Day 120 (Lịch Trình Dữ Liệu (Data Curriculum) & Pha Anneal/Mid-Training (Kéo Dài Ngữ Cảnh & Dữ Liệu Chất Lượng Cao)): Kỹ thuật WSD (Warmup-Stable-Decay) và tăng tỉ trọng sách/code/toán ở 10% bước cuối để nhảy vọt trí t
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `ring_attention_sim.py` tính Attention chính xác trên chuỗi dài được cắt làm 4 khúc xoay vòng qua 4 nút
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `ring_attention_sim.py` tính Attention chính xác trên chuỗi dài được cắt làm 4 khúc xoay vòng qua 4 nút; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Điều chỉnh tham số tần số gốc `rope_theta`, trộn dữ liệu sách dài và hiểu kỹ thuật `Ring A
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Pha Huấn Luyện Mở Rộng Ngữ Cảnh Dài (`Continued Pretraining` 4K → 32K/128K + `Ring Attention`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều chỉnh tham số tần số gốc `rope_theta`, trộn dữ liệu sách dài và hiểu kỹ thuật `Ring Attention` chia chuỗi dài lên nhiều GPU.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `ring_attention_sim.py` tính Attention chính xác trên chuỗi dài được cắt làm 4 khúc xoay vòng qua 4 nút
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `ring_attention_sim.py` tính Attention chính xác trên chuỗi dài được cắt làm 4 khúc xoay vòng qua 4 nút

**Tags:** #k2_ai_llm_scratch #day121 #ring_attention #long_context_training #rope_theta

---

## Day 122 — Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK_SIZE`) giảm ghi đọc HBM.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 123: Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM (Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Entropy theo khối (Chun)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `triton_kernels/fused_softmax.py` cài Fused Softmax bằng Triton kèm bản fallback PyTorch kiểm tra trên CPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `triton_kernels/fused_softmax.py` cài Fused Softmax bằng Triton kèm bản fallback PyTorch kiểm tra trên CPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel
- **Cảnh báo / Lưu ý đặc thù:** cloud_gpu_recommended
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK_SIZE`) giảm ghi đọc HBM.
- Bài 2: Triển khai & kiểm chứng File `triton_kernels/fused_softmax.py` cài Fused Softmax bằng Triton kèm bản fallback PyTorch kiểm tra trên CPU
- Sản phẩm đầu ra kiểm chứng: File `triton_kernels/fused_softmax.py` cài Fused Softmax bằng Triton kèm bản fallback PyTorch kiểm tra trên CPU

**Tags:** #k2_ai_llm_scratch #day122 #triton #gpu_kernel #fused_softmax

---

## Day 123 — Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Entropy theo khối (Chunked/Liger Kernel).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 122 (Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel): Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK_SIZE`) gi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 124: FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM (Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma trận $N\times N$ tr)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `chunked_ce_loss.py` cài Chunked Cross-Entropy giảm 65% đỉnh bộ nhớ logits khi `vocab_size = 64.000`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `chunked_ce_loss.py` cài Chunked Cross-Entropy giảm 65% đỉnh bộ nhớ logits khi `vocab_size = 64.000`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Entropy theo khối (Chunked/Liger Kernel).
- Bài 2: Triển khai & kiểm chứng Script `chunked_ce_loss.py` cài Chunked Cross-Entropy giảm 65% đỉnh bộ nhớ logits khi `vocab_size = 64.000`
- Sản phẩm đầu ra kiểm chứng: Script `chunked_ce_loss.py` cài Chunked Cross-Entropy giảm 65% đỉnh bộ nhớ logits khi `vocab_size = 64.000`

**Tags:** #k2_ai_llm_scratch #day123 #liger_kernel #chunked_cross_entropy #vram_saving

---

## Day 124 — FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma trận $N\times N$ trong HBM.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 122 (Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel): Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK_SIZE`) gi; Day 123 (Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM): Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Ent
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 125: Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới (Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi train FP8.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `flash_attention_tiling_sim.py` chạy hoàn toàn trên CPU chứng minh kết quả khớp chuẩn Attention và giảm bộ nhớ $O(N^2) \rightarrow O(N)$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `flash_attention_tiling_sim.py` chạy hoàn toàn trên CPU chứng minh kết quả khớp chuẩn Attention và giảm bộ nhớ $O(N^2) \rightarrow O(N)$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma trận $N\times N$ trong HBM.
- Bài 2: Triển khai & kiểm chứng Script `flash_attention_tiling_sim.py` chạy hoàn toàn trên CPU chứng minh kết quả khớp chuẩn Attention và giảm bộ nhớ $O(N^2) \rightarrow O(N)$
- Sản phẩm đầu ra kiểm chứng: Script `flash_attention_tiling_sim.py` chạy hoàn toàn trên CPU chứng minh kết quả khớp chuẩn Attention và giảm bộ nhớ $O(N^2) \rightarrow O(N)$

**Tags:** #k2_ai_llm_scratch #day124 #flash_attention #online_softmax #tiling

---

## Day 125 — Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi train FP8.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 122 (Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel): Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK_SIZE`) gi; Day 123 (Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM): Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Ent; Day 124 (FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM): Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 126: Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology (Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `torch.distributed`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `fp8_block_scaling_sim.py` mô phỏng lượng tử hóa khối FP8 E4M3/E5M2 và đo sai số tích ma trận so với BF16
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `fp8_block_scaling_sim.py` mô phỏng lượng tử hóa khối FP8 E4M3/E5M2 và đo sai số tích ma trận so với BF16; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới
- **Cảnh báo / Lưu ý đặc thù:** cloud_gpu_recommended
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi train FP8.
- Bài 2: Triển khai & kiểm chứng Script `fp8_block_scaling_sim.py` mô phỏng lượng tử hóa khối FP8 E4M3/E5M2 và đo sai số tích ma trận so với BF16
- Sản phẩm đầu ra kiểm chứng: Script `fp8_block_scaling_sim.py` mô phỏng lượng tử hóa khối FP8 E4M3/E5M2 và đo sai số tích ma trận so với BF16

**Tags:** #k2_ai_llm_scratch #day125 #fp8 #flash_attention_3 #block_scaling

---

## Day 126 — Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `torch.distributed`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 122 (Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel): Viết kernel chạy trực tiếp trên lõi GPU bằng cú pháp Python (`tl.load`, `tl.store`, `BLOCK_SIZE`) gi; Day 123 (Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM): Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Ent; Day 124 (FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM): Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma; Day 125 (Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới): Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi tra
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 127: Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp (Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu giữa các rank.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `dist_collectives_lab.py` chạy giả lập 2–4 tiến trình CPU bằng backend `gloo` kiểm chứng `all_reduce` và `all_gather`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `dist_collectives_lab.py` chạy giả lập 2–4 tiến trình CPU bằng backend `gloo` kiểm chứng `all_reduce` và `all_gather`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `torch.distributed`.
- Bài 2: Triển khai & kiểm chứng Script `dist_collectives_lab.py` chạy giả lập 2–4 tiến trình CPU bằng backend `gloo` kiểm chứng `all_reduce` và `all_gather`
- Sản phẩm đầu ra kiểm chứng: Script `dist_collectives_lab.py` chạy giả lập 2–4 tiến trình CPU bằng backend `gloo` kiểm chứng `all_reduce` và `all_gather`

**Tags:** #k2_ai_llm_scratch #day126 #distributed #all_reduce #torch_distributed

---

## Day 127 — Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu giữa các rank.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 123 (Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM): Tránh hiện thực hóa ma trận logits `(B*T, Vocab)` khổng lồ trong bộ nhớ bằng kỹ thuật tính Cross-Ent; Day 124 (FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM): Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma; Day 125 (Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới): Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi tra; Day 126 (Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology): Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `to
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 128: ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số (Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ GPU.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `train_ddp_mini.py` chạy được trên 2 process CPU (`gloo`) hoặc nhiều GPU (`nccl`) và ghi checkpoint chỉ từ `rank 0`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `train_ddp_mini.py` chạy được trên 2 process CPU (`gloo`) hoặc nhiều GPU (`nccl`) và ghi checkpoint chỉ từ `rank 0`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp
- **Cảnh báo / Lưu ý đặc thù:** cloud_gpu_recommended
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu giữa các rank.
- Bài 2: Triển khai & kiểm chứng Script `train_ddp_mini.py` chạy được trên 2 process CPU (`gloo`) hoặc nhiều GPU (`nccl`) và ghi checkpoint chỉ từ `rank 0`
- Sản phẩm đầu ra kiểm chứng: Script `train_ddp_mini.py` chạy được trên 2 process CPU (`gloo`) hoặc nhiều GPU (`nccl`) và ghi checkpoint chỉ từ `rank 0`

**Tags:** #k2_ai_llm_scratch #day127 #ddp #torchrun #data_parallel

---

## Day 128 — ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ GPU.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 124 (FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM): Tự cài thuật toán Online Softmax chia khối (tiling) bằng Python/NumPy để chứng minh KHÔNG cần tạo ma; Day 125 (Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới): Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi tra; Day 126 (Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology): Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `to; Day 127 (Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp): Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 129: 3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE) (Khi 1 tầng cũng không vừa 1 GPU: tách cột/hàng ma trận MLP/Attention, chạy đường ống 1F1B và giao tiếp All-to-All cho Mo)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `vram_memory_calculator.py` tính bảng phân bổ VRAM chi tiết (Weights/Grads/Optimizer/Activations) cho DDP vs ZeRO-1/2/3
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `vram_memory_calculator.py` tính bảng phân bổ VRAM chi tiết (Weights/Grads/Optimizer/Activations) cho DDP vs ZeRO-1/2/3; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ G
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số
- **Cảnh báo / Lưu ý đặc thù:** cloud_gpu_recommended
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ GPU.
- Bài 2: Triển khai & kiểm chứng Công cụ `vram_memory_calculator.py` tính bảng phân bổ VRAM chi tiết (Weights/Grads/Optimizer/Activations) cho DDP vs ZeRO-1/2/3
- Sản phẩm đầu ra kiểm chứng: Công cụ `vram_memory_calculator.py` tính bảng phân bổ VRAM chi tiết (Weights/Grads/Optimizer/Activations) cho DDP vs ZeRO-1/2/3

**Tags:** #k2_ai_llm_scratch #day128 #fsdp #zero #deepspeed #vram_accounting

---

## Day 129 — 3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khi 1 tầng cũng không vừa 1 GPU: tách cột/hàng ma trận MLP/Attention, chạy đường ống 1F1B và giao tiếp All-to-All cho MoE.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 125 (Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới): Cơ chế scaling theo khối (fine-grained block scaling kiểu DeepSeek-V3) giữ độ ổn định số học khi tra; Day 126 (Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology): Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `to; Day 127 (Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp): Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu g; Day 128 (ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số): Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ GPU.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 130: Vận Hành Cụm Huấn Luyện Dài Ngày: `Async Checkpointing`, Tự Phục Hồi Khi Chết Nút & Giám Sát `MFU` (Đo hiệu suất sử dụng GPU thật (`Model FLOPs Utilization — MFU`), ghi checkpoint bất đồng bộ không làm dừng GPU và phục h)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `megatron_tp_sim.py` tự cài `ColumnParallelLinear` + `RowParallelLinear` mô phỏng tách ma trận khớp kết quả đơn GPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `megatron_tp_sim.py` tự cài `ColumnParallelLinear` + `RowParallelLinear` mô phỏng tách ma trận khớp kết quả đơn GPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khi 1 tầng cũng không vừa 1 GPU: tách cột/hàng ma trận MLP/Attention, chạy đường ống 1F1B
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: 3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi 1 tầng cũng không vừa 1 GPU: tách cột/hàng ma trận MLP/Attention, chạy đường ống 1F1B và giao tiếp All-to-All cho MoE.
- Bài 2: Triển khai & kiểm chứng Module `megatron_tp_sim.py` tự cài `ColumnParallelLinear` + `RowParallelLinear` mô phỏng tách ma trận khớp kết quả đơn GPU
- Sản phẩm đầu ra kiểm chứng: Module `megatron_tp_sim.py` tự cài `ColumnParallelLinear` + `RowParallelLinear` mô phỏng tách ma trận khớp kết quả đơn GPU

**Tags:** #k2_ai_llm_scratch #day129 #tensor_parallel #pipeline_parallel #expert_parallel

---

## Day 130 — Vận Hành Cụm Huấn Luyện Dài Ngày: `Async Checkpointing`, Tự Phục Hồi Khi Chết Nút & Giám Sát `MFU`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo hiệu suất sử dụng GPU thật (`Model FLOPs Utilization — MFU`), ghi checkpoint bất đồng bộ không làm dừng GPU và phục hồi sạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 126 (Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology): Hiểu chính xác dữ liệu chạy qua dây nối NVLink/InfiniBand như thế nào bằng các phép toán tập thể `to; Day 127 (Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp): Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu g; Day 128 (ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số): Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ GPU.; Day 129 (3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE)): Khi 1 tầng cũng không vừa 1 GPU: tách cột/hàng ma trận MLP/Attention, chạy đường ống 1F1B và giao ti
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 131: Ôn Tập Tích Lũy Chương 7: Thiết Kế Bản Vẽ Hạ Tầng Pretraining Từ A→Z (Tổng hợp lọc dữ liệu, Scaling Laws, Pretraining, Debug NaN, FlashAttention/FP8 và Phân tán DDP/FSDP/TP.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mfu_and_async_ckpt.py` tính MFU thực tế từ thời gian bước chạy và lưu checkpoint nền không chặn vòng lặp train
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mfu_and_async_ckpt.py` tính MFU thực tế từ thời gian bước chạy và lưu checkpoint nền không chặn vòng lặp train; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo hiệu suất sử dụng GPU thật (`Model FLOPs Utilization — MFU`), ghi checkpoint bất đồng b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vận Hành Cụm Huấn Luyện Dài Ngày: `Async Checkpointing`, Tự Phục Hồi Khi Chết Nút & Giám Sát `MFU`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo hiệu suất sử dụng GPU thật (`Model FLOPs Utilization — MFU`), ghi checkpoint bất đồng bộ không làm dừng GPU và phục hồi sạch.
- Bài 2: Triển khai & kiểm chứng Module `mfu_and_async_ckpt.py` tính MFU thực tế từ thời gian bước chạy và lưu checkpoint nền không chặn vòng lặp train
- Sản phẩm đầu ra kiểm chứng: Module `mfu_and_async_ckpt.py` tính MFU thực tế từ thời gian bước chạy và lưu checkpoint nền không chặn vòng lặp train

**Tags:** #k2_ai_llm_scratch #day130 #mfu #async_checkpoint #cluster_reliability

---

## Day 131 — Ôn Tập Tích Lũy Chương 7: Thiết Kế Bản Vẽ Hạ Tầng Pretraining Từ A→Z
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) | Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp lọc dữ liệu, Scaling Laws, Pretraining, Debug NaN, FlashAttention/FP8 và Phân tán DDP/FSDP/TP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 127 (Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp): Biến script huấn luyện đơn GPU thành đa GPU chuẩn bằng `torchrun` + DDP không bị trùng lặp dữ liệu g; Day 128 (ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số): Tính chính xác bộ nhớ 16 bytes/param của AdamW FP32 và cách ZeRO-3/FSDP chia đều lên $N$ GPU.; Day 129 (3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE)): Khi 1 tầng cũng không vừa 1 GPU: tách cột/hàng ma trận MLP/Attention, chạy đường ống 1F1B và giao ti; Day 130 (Vận Hành Cụm Huấn Luyện Dài Ngày: `Async Checkpointing`, Tự Phục Hồi Khi Chết Nút & Giám Sát `MFU`): Đo hiệu suất sử dụng GPU thật (`Model FLOPs Utilization — MFU`), ghi checkpoint bất đồng bộ không là
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bài toán thiết kế hệ thống train mô hình 1B/7B kèm lời giải tính toán FLOPs, VRAM, thời gian và 15 câu kiểm định
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bài toán thiết kế hệ thống train mô hình 1B/7B kèm lời giải tính toán FLOPs, VRAM, thời gian và 15 câu kiểm định; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp lọc dữ liệu, Scaling Laws, Pretraining, Debug NaN, FlashAttention/FP8 và Phân tán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 7: Thiết Kế Bản Vẽ Hạ Tầng Pretraining Từ A→Z
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp lọc dữ liệu, Scaling Laws, Pretraining, Debug NaN, FlashAttention/FP8 và Phân tán DDP/FSDP/TP.
- Bài 2: Triển khai & kiểm chứng Bài toán thiết kế hệ thống train mô hình 1B/7B kèm lời giải tính toán FLOPs, VRAM, thời gian và 15 câu kiểm định
- Sản phẩm đầu ra kiểm chứng: Bài toán thiết kế hệ thống train mô hình 1B/7B kèm lời giải tính toán FLOPs, VRAM, thời gian và 15 câu kiểm định

**Tags:** #k2_ai_llm_scratch #day131 #review #cs336 #distributed_training

---

# Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất

## Day 132 — Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và tránh học vẹt định dạng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 133: Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số (Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và `merge_and_unload()`)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `sft_dataset_builder.py` chuyển hội thoại JSONL sang input_ids + labels có mask `-100` chính xác từng token
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `sft_dataset_builder.py` chuyển hội thoại JSONL sang input_ids + labels có mask `-100` chính xác từng token; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và tránh học vẹt định dạng.
- Bài 2: Triển khai & kiểm chứng Module `sft_dataset_builder.py` chuyển hội thoại JSONL sang input_ids + labels có mask `-100` chính xác từng token
- Sản phẩm đầu ra kiểm chứng: Module `sft_dataset_builder.py` chuyển hội thoại JSONL sang input_ids + labels có mask `-100` chính xác từng token

**Tags:** #k2_ai_llm_scratch #day132 #sft #chatml #loss_masking

---

## Day 133 — Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và `merge_and_unload()`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 132 (Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt): Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và tránh học 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 134: `QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes` (Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU 8–12GB VRAM.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_lora.py` bọc `nn.Linear` thành `LoRALinear`, đóng băng 99% tham số gốc và xác nhận trọng số sau merge khớp 100%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_lora.py` bọc `nn.Linear` thành `LoRALinear`, đóng băng 99% tham số gốc và xác nhận trọng số sau merge khớp 100%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và `merge_and_unload()`.
- Bài 2: Triển khai & kiểm chứng File `my_lora.py` bọc `nn.Linear` thành `LoRALinear`, đóng băng 99% tham số gốc và xác nhận trọng số sau merge khớp 100%
- Sản phẩm đầu ra kiểm chứng: File `my_lora.py` bọc `nn.Linear` thành `LoRALinear`, đóng băng 99% tham số gốc và xác nhận trọng số sau merge khớp 100%

**Tags:** #k2_ai_llm_scratch #day133 #lora #peft #low_rank_adapter

---

## Day 134 — `QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU 8–12GB VRAM.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 132 (Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt): Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và tránh học ; Day 133 (Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số): Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 135: Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth` (Hiểu cách Unsloth viết tay kernel backward Triton tối ưu cho RoPE, RMSNorm, Cross-Entropy và QLoRA.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `qlora_sft_config.py` thiết lập `BitsAndBytesConfig` + `PEFT` + `trl.SFTTrainer` chuẩn chạy được trên Colab/GPU nhỏ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `qlora_sft_config.py` thiết lập `BitsAndBytesConfig` + `PEFT` + `trl.SFTTrainer` chuẩn chạy được trên Colab/GPU nhỏ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU 8–12GB VRAM.
- Bài 2: Triển khai & kiểm chứng Script `qlora_sft_config.py` thiết lập `BitsAndBytesConfig` + `PEFT` + `trl.SFTTrainer` chuẩn chạy được trên Colab/GPU nhỏ
- Sản phẩm đầu ra kiểm chứng: Script `qlora_sft_config.py` thiết lập `BitsAndBytesConfig` + `PEFT` + `trl.SFTTrainer` chuẩn chạy được trên Colab/GPU nhỏ

**Tags:** #k2_ai_llm_scratch #day134 #qlora #nf4 #bitsandbytes #trl

---

## Day 135 — Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách Unsloth viết tay kernel backward Triton tối ưu cho RoPE, RMSNorm, Cross-Entropy và QLoRA.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 132 (Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt): Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và tránh học ; Day 133 (Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số): Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và ; Day 134 (`QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`): Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU 8–12GB VR
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 136: Tạo Dữ Liệu Tổng Hợp Chất Lượng Cao (Synthetic Data) & Lọc Tiến Hóa (Evol-Instruct / Rejection Sampling) (Dùng mô hình lớn hoặc bộ kiểm chứng code/toán tự động lọc ra hàng chục nghìn mẫu SFT sạch không nhiễu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản `unsloth_vn_finetune.py` fine-tune mô hình mở 1.5B–8B tiếng Việt và xuất thẳng sang định dạng GGUF
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản `unsloth_vn_finetune.py` fine-tune mô hình mở 1.5B–8B tiếng Việt và xuất thẳng sang định dạng GGUF; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách Unsloth viết tay kernel backward Triton tối ưu cho RoPE, RMSNorm, Cross-Entropy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth`
- **Cảnh báo / Lưu ý đặc thù:** cloud_gpu_recommended
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách Unsloth viết tay kernel backward Triton tối ưu cho RoPE, RMSNorm, Cross-Entropy và QLoRA.
- Bài 2: Triển khai & kiểm chứng Kịch bản `unsloth_vn_finetune.py` fine-tune mô hình mở 1.5B–8B tiếng Việt và xuất thẳng sang định dạng GGUF
- Sản phẩm đầu ra kiểm chứng: Kịch bản `unsloth_vn_finetune.py` fine-tune mô hình mở 1.5B–8B tiếng Việt và xuất thẳng sang định dạng GGUF

**Tags:** #k2_ai_llm_scratch #day135 #unsloth #fast_finetuning #gguf_export

---

## Day 136 — Tạo Dữ Liệu Tổng Hợp Chất Lượng Cao (Synthetic Data) & Lọc Tiến Hóa (Evol-Instruct / Rejection Sampling)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng mô hình lớn hoặc bộ kiểm chứng code/toán tự động lọc ra hàng chục nghìn mẫu SFT sạch không nhiễu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 132 (Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt): Vì sao chỉ tính loss trên phần trả lời của Assistant (gán `-100` cho phần User/System) và tránh học ; Day 133 (Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số): Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và ; Day 134 (`QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`): Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU 8–12GB VR; Day 135 (Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth`): Hiểu cách Unsloth viết tay kernel backward Triton tối ưu cho RoPE, RMSNorm, Cross-Entropy và QLoRA.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 137: Chưng Cất Tri Thức (Knowledge Distillation): Logit KD & Sequence Distillation Kiểu DeepSeek-R1-Distill (Truyền năng lực từ Teacher 70B xuống Student 1.5B/7B bằng KL-Divergence trên soft logits có nhiệt độ $T$ hoặc chuỗi suy )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `synthetic_qa_curator.py` tự sinh cặp hỏi–đáp có kiểm chứng tự động (chạy code/regex) và loại mẫu trùng lặp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `synthetic_qa_curator.py` tự sinh cặp hỏi–đáp có kiểm chứng tự động (chạy code/regex) và loại mẫu trùng lặp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng mô hình lớn hoặc bộ kiểm chứng code/toán tự động lọc ra hàng chục nghìn mẫu SFT sạch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tạo Dữ Liệu Tổng Hợp Chất Lượng Cao (Synthetic Data) & Lọc Tiến Hóa (Evol-Instruct / Rejection Sampling)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng mô hình lớn hoặc bộ kiểm chứng code/toán tự động lọc ra hàng chục nghìn mẫu SFT sạch không nhiễu.
- Bài 2: Triển khai & kiểm chứng Pipeline `synthetic_qa_curator.py` tự sinh cặp hỏi–đáp có kiểm chứng tự động (chạy code/regex) và loại mẫu trùng lặp
- Sản phẩm đầu ra kiểm chứng: Pipeline `synthetic_qa_curator.py` tự sinh cặp hỏi–đáp có kiểm chứng tự động (chạy code/regex) và loại mẫu trùng lặp

**Tags:** #k2_ai_llm_scratch #day136 #synthetic_data #rejection_sampling #data_curation

---

## Day 137 — Chưng Cất Tri Thức (Knowledge Distillation): Logit KD & Sequence Distillation Kiểu DeepSeek-R1-Distill
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền năng lực từ Teacher 70B xuống Student 1.5B/7B bằng KL-Divergence trên soft logits có nhiệt độ $T$ hoặc chuỗi suy luận CoT.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 133 (Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số): Hiểu khởi tạo $A \sim \mathcal{N}$, $B = 0$ để bước đầu không làm đổi đầu ra, hệ số $\alpha / r$ và ; Day 134 (`QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`): Vì sao NF4 tối ưu cho phân phối trọng số Gaussian giúp fine-tune mô hình 7B–14B trên 1 GPU 8–12GB VR; Day 135 (Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth`): Hiểu cách Unsloth viết tay kernel backward Triton tối ưu cho RoPE, RMSNorm, Cross-Entropy và QLoRA.; Day 136 (Tạo Dữ Liệu Tổng Hợp Chất Lượng Cao (Synthetic Data) & Lọc Tiến Hóa (Evol-Instruct / Rejection Sampling)): Dùng mô hình lớn hoặc bộ kiểm chứng code/toán tự động lọc ra hàng chục nghìn mẫu SFT sạch không nhiễ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `logit_distillation.py` tự cài hàm mất mát kết hợp $\alpha \cdot D_{KL}(\text{teacher}/T \| \text{student}/T) + (1-\alpha)\cdot CE$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `logit_distillation.py` tự cài hàm mất mát kết hợp $\alpha \cdot D_{KL}(\text{teacher}/T \| \text{student}/T) + (1-\alpha)\cdot CE$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truyền năng lực từ Teacher 70B xuống Student 1.5B/7B bằng KL-Divergence trên soft logits c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chưng Cất Tri Thức (Knowledge Distillation): Logit KD & Sequence Distillation Kiểu DeepSeek-R1-Distill
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền năng lực từ Teacher 70B xuống Student 1.5B/7B bằng KL-Divergence trên soft logits có nhiệt độ $T$ hoặc chuỗi suy luận CoT.
- Bài 2: Triển khai & kiểm chứng Module `logit_distillation.py` tự cài hàm mất mát kết hợp $\alpha \cdot D_{KL}(\text{teacher}/T \| \text{student}/T) + (1-\alpha)\cdot CE$
- Sản phẩm đầu ra kiểm chứng: Module `logit_distillation.py` tự cài hàm mất mát kết hợp $\alpha \cdot D_{KL}(\text{teacher}/T \| \text{student}/T) + (1-\alpha)\cdot CE$

**Tags:** #k2_ai_llm_scratch #day137 #distillation #knowledge_distillation #teacher_student

---

## Day 138 — Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w) - r(x, y_l))$.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 139: RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking (Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng lách luật điểm thưởng)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `reward_model_scratch.py` cài Bradley-Terry loss và huấn luyện bộ chấm điểm trên tập cặp mẫu ưu tiên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `reward_model_scratch.py` cài Bradley-Terry loss và huấn luyện bộ chấm điểm trên tập cặp mẫu ưu tiên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w) - r(x, y_l))$.
- Bài 2: Triển khai & kiểm chứng Module `reward_model_scratch.py` cài Bradley-Terry loss và huấn luyện bộ chấm điểm trên tập cặp mẫu ưu tiên
- Sản phẩm đầu ra kiểm chứng: Module `reward_model_scratch.py` cài Bradley-Terry loss và huấn luyện bộ chấm điểm trên tập cặp mẫu ưu tiên

**Tags:** #k2_ai_llm_scratch #day138 #rlhf #reward_model #bradley_terry

---

## Day 139 — RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng lách luật điểm thưởng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 138 (Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)): Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w) - r(x, y_
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 140: Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO` (Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/Rejected.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `ppo_kl_loss_lab.py` cài đặt công thức PPO clipped objective + KL penalty và mô phỏng tránh reward hacking
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `ppo_kl_loss_lab.py` cài đặt công thức PPO clipped objective + KL penalty và mô phỏng tránh reward hacking; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng lách luật điểm thưởng.
- Bài 2: Triển khai & kiểm chứng Script `ppo_kl_loss_lab.py` cài đặt công thức PPO clipped objective + KL penalty và mô phỏng tránh reward hacking
- Sản phẩm đầu ra kiểm chứng: Script `ppo_kl_loss_lab.py` cài đặt công thức PPO clipped objective + KL penalty và mô phỏng tránh reward hacking

**Tags:** #k2_ai_llm_scratch #day139 #ppo #rlhf #reward_hacking

---

## Day 140 — Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/Rejected.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 138 (Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)): Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w) - r(x, y_; Day 139 (RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking): Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 141: Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic (Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội nhóm và phạt KL ổn đ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `my_dpo_loss.py` tự viết công thức DPO từ số 0 và chạy 1 vòng tinh chỉnh ưu tiên trên mô hình ngôn ngữ mini
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `my_dpo_loss.py` tự viết công thức DPO từ số 0 và chạy 1 vòng tinh chỉnh ưu tiên trên mô hình ngôn ngữ mini; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/Rejected.
- Bài 2: Triển khai & kiểm chứng File `my_dpo_loss.py` tự viết công thức DPO từ số 0 và chạy 1 vòng tinh chỉnh ưu tiên trên mô hình ngôn ngữ mini
- Sản phẩm đầu ra kiểm chứng: File `my_dpo_loss.py` tự viết công thức DPO từ số 0 và chạy 1 vòng tinh chỉnh ưu tiên trên mô hình ngôn ngữ mini

**Tags:** #k2_ai_llm_scratch #day140 #dpo #simpo #preference_alignment

---

## Day 141 — Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội nhóm và phạt KL ổn định.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 138 (Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)): Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w) - r(x, y_; Day 139 (RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking): Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng l; Day 140 (Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`): Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/R
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 142: Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format) (Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...</think>`) chống mod)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_grpo_loss.py` tự cài công thức Group Advantage + GRPO clipped loss và kiểm chứng gradient sạch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_grpo_loss.py` tự cài công thức Group Advantage + GRPO clipped loss và kiểm chứng gradient sạch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tươn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội nhóm và phạt KL ổn định.
- Bài 2: Triển khai & kiểm chứng Module `my_grpo_loss.py` tự cài công thức Group Advantage + GRPO clipped loss và kiểm chứng gradient sạch
- Sản phẩm đầu ra kiểm chứng: Module `my_grpo_loss.py` tự cài công thức Group Advantage + GRPO clipped loss và kiểm chứng gradient sạch

**Tags:** #k2_ai_llm_scratch #day141 #grpo #reasoning_models #deepseek_r1

---

## Day 142 — Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...</think>`) chống model lách thưởng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 138 (Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)): Cách gán điểm vô hướng cho chất lượng câu trả lời bằng hàm mất mát $-\log \sigma(r(x, y_w) - r(x, y_; Day 139 (RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking): Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng l; Day 140 (Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`): Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/R; Day 141 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic): Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 143: Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng (Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt lỗi sai giữa chừng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `rlvr_reward_suite.py` chấm tự động đồng thời 3 tiêu chí (đúng kết quả + đúng cấu trúc + không gian lận) với timeout chặt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `rlvr_reward_suite.py` chấm tự động đồng thời 3 tiêu chí (đúng kết quả + đúng cấu trúc + không gian lận) với timeout chặt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...</think>`) chống model lách thưởng.
- Bài 2: Triển khai & kiểm chứng Hệ thống `rlvr_reward_suite.py` chấm tự động đồng thời 3 tiêu chí (đúng kết quả + đúng cấu trúc + không gian lận) với timeout chặt
- Sản phẩm đầu ra kiểm chứng: Hệ thống `rlvr_reward_suite.py` chấm tự động đồng thời 3 tiêu chí (đúng kết quả + đúng cấu trúc + không gian lận) với timeout chặt

**Tags:** #k2_ai_llm_scratch #day142 #rlvr #verifiable_rewards #think_tags

---

## Day 143 — Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt lỗi sai giữa chừng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 139 (RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking): Hiểu 4 mô hình cùng nằm trong bộ nhớ ở PPO, cơ chế cắt tỉ lệ `clip(r, 1-eps, 1+eps)` và hiện tượng l; Day 140 (Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`): Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/R; Day 141 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic): Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội ; Day 142 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)): Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 144: Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search (Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification) và bỏ phiếu đa số có trọng s)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `step_prm_scorer.py` tách chuỗi suy luận theo bước và chấm điểm xác suất đúng từng bước bằng mô hình phân loại
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `step_prm_scorer.py` tách chuỗi suy luận theo bước và chấm điểm xác suất đúng từng bước bằng mô hình phân loại; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt lỗi sai giữa chừng.
- Bài 2: Triển khai & kiểm chứng Module `step_prm_scorer.py` tách chuỗi suy luận theo bước và chấm điểm xác suất đúng từng bước bằng mô hình phân loại
- Sản phẩm đầu ra kiểm chứng: Module `step_prm_scorer.py` tách chuỗi suy luận theo bước và chấm điểm xác suất đúng từng bước bằng mô hình phân loại

**Tags:** #k2_ai_llm_scratch #day143 #prm #process_reward #step_verification

---

## Day 144 — Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification) và bỏ phiếu đa số có trọng số.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 140 (Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`): Loại bỏ hoàn toàn Reward Model và Critic bằng biến đổi toán học trực tiếp trên log-prob cặp Chosen/R; Day 141 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic): Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội ; Day 142 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)): Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...; Day 143 (Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng): Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 145: Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`) (Kết hợp sức mạnh của 1 mô hình giỏi tiếng Việt và 1 mô hình giỏi lập trình thành 1 mô hình hợp nhất trên không gian trọn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `test_time_verifier.py` sinh $N=8$ lời giải, chạy bộ kiểm thử tự động chọn nghiệm đúng và đo mức tăng pass@1
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `test_time_verifier.py` sinh $N=8$ lời giải, chạy bộ kiểm thử tự động chọn nghiệm đúng và đo mức tăng pass@1; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification) và bỏ phiếu đa số có trọng số.
- Bài 2: Triển khai & kiểm chứng Engine `test_time_verifier.py` sinh $N=8$ lời giải, chạy bộ kiểm thử tự động chọn nghiệm đúng và đo mức tăng pass@1
- Sản phẩm đầu ra kiểm chứng: Engine `test_time_verifier.py` sinh $N=8$ lời giải, chạy bộ kiểm thử tự động chọn nghiệm đúng và đo mức tăng pass@1

**Tags:** #k2_ai_llm_scratch #day144 #test_time_compute #best_of_n #verification

---

## Day 145 — Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp sức mạnh của 1 mô hình giỏi tiếng Việt và 1 mô hình giỏi lập trình thành 1 mô hình hợp nhất trên không gian trọng số.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 141 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic): Bỏ mạng Critic nặng VRAM: sinh nhóm $G$ lời giải cho cùng đề bài, chuẩn hóa advantage tương đối nội ; Day 142 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)): Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...; Day 143 (Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng): Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt; Day 144 (Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search): Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification) và bỏ ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 146: Đánh Giá LLM Khách Quan: `lm-eval-harness`, `pass@k` Cho Code & LLM-as-a-Judge Chống Thiên Lệch (Tính công thức không thiên lệch `pass@k`, phòng lỗi position-bias khi dùng AI chấm AI và kiểm thử hồi quy chất lượng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `weight_merge_lab.py` cài phép trộn Linear, SLERP và TIES-Merging trên 2 checkpoint cùng kiến trúc gốc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `weight_merge_lab.py` cài phép trộn Linear, SLERP và TIES-Merging trên 2 checkpoint cùng kiến trúc gốc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết hợp sức mạnh của 1 mô hình giỏi tiếng Việt và 1 mô hình giỏi lập trình thành 1 mô hình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp sức mạnh của 1 mô hình giỏi tiếng Việt và 1 mô hình giỏi lập trình thành 1 mô hình hợp nhất trên không gian trọng số.
- Bài 2: Triển khai & kiểm chứng Script `weight_merge_lab.py` cài phép trộn Linear, SLERP và TIES-Merging trên 2 checkpoint cùng kiến trúc gốc
- Sản phẩm đầu ra kiểm chứng: Script `weight_merge_lab.py` cài phép trộn Linear, SLERP và TIES-Merging trên 2 checkpoint cùng kiến trúc gốc

**Tags:** #k2_ai_llm_scratch #day145 #model_merging #slerp #ties_merge

---

## Day 146 — Đánh Giá LLM Khách Quan: `lm-eval-harness`, `pass@k` Cho Code & LLM-as-a-Judge Chống Thiên Lệch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính công thức không thiên lệch `pass@k`, phòng lỗi position-bias khi dùng AI chấm AI và kiểm thử hồi quy chất lượng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 142 (Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)): Xây bộ chấm thưởng xác định (chạy unit test trong sandbox, kiểm tra đáp số SymPy, ép thẻ `<think>...; Day 143 (Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng): Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt; Day 144 (Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search): Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification) và bỏ ph; Day 145 (Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`)): Kết hợp sức mạnh của 1 mô hình giỏi tiếng Việt và 1 mô hình giỏi lập trình thành 1 mô hình hợp nhất 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 147: Ôn Tập Tích Lũy Chương 8: Chọn Chiến Lược SFT vs LoRA vs DPO vs GRPO vs Distillation (Hệ thống hóa toàn bộ vòng đời Post-Training 2026 và giải 20 tình huống chọn kỹ thuật theo ngân sách GPU & bài toán.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `code_eval_harness.py` tự chạy đánh giá `pass@1`/`pass@5` trong tiến trình con có timeout cho mô hình sinh code
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `code_eval_harness.py` tự chạy đánh giá `pass@1`/`pass@5` trong tiến trình con có timeout cho mô hình sinh code; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính công thức không thiên lệch `pass@k`, phòng lỗi position-bias khi dùng AI chấm AI và k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đánh Giá LLM Khách Quan: `lm-eval-harness`, `pass@k` Cho Code & LLM-as-a-Judge Chống Thiên Lệch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính công thức không thiên lệch `pass@k`, phòng lỗi position-bias khi dùng AI chấm AI và kiểm thử hồi quy chất lượng.
- Bài 2: Triển khai & kiểm chứng Script `code_eval_harness.py` tự chạy đánh giá `pass@1`/`pass@5` trong tiến trình con có timeout cho mô hình sinh code
- Sản phẩm đầu ra kiểm chứng: Script `code_eval_harness.py` tự chạy đánh giá `pass@1`/`pass@5` trong tiến trình con có timeout cho mô hình sinh code

**Tags:** #k2_ai_llm_scratch #day146 #llm_eval #pass_at_k #benchmarks

---

## Day 147 — Ôn Tập Tích Lũy Chương 8: Chọn Chiến Lược SFT vs LoRA vs DPO vs GRPO vs Distillation
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất | Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa toàn bộ vòng đời Post-Training 2026 và giải 20 tình huống chọn kỹ thuật theo ngân sách GPU & bài toán.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 143 (Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng): Phân biệt Outcome Reward (chỉ chấm đáp số cuối) vs Process Reward (chấm từng bước lập luận) giúp bắt; Day 144 (Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search): Đánh đổi thêm thời gian suy nghĩ để tăng mạnh độ chính xác: tự kiểm tra (self-verification) và bỏ ph; Day 145 (Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`)): Kết hợp sức mạnh của 1 mô hình giỏi tiếng Việt và 1 mô hình giỏi lập trình thành 1 mô hình hợp nhất ; Day 146 (Đánh Giá LLM Khách Quan: `lm-eval-harness`, `pass@k` Cho Code & LLM-as-a-Judge Chống Thiên Lệch): Tính công thức không thiên lệch `pass@k`, phòng lỗi position-bias khi dùng AI chấm AI và kiểm thử hồ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ quyết định Post-Training + kiểm thử tổng hợp `my_lora.py`, `my_dpo_loss.py` và `my_grpo_trainer.py`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ quyết định Post-Training + kiểm thử tổng hợp `my_lora.py`, `my_dpo_loss.py` và `my_grpo_trainer.py`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa toàn bộ vòng đời Post-Training 2026 và giải 20 tình huống chọn kỹ thuật theo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 8: Chọn Chiến Lược SFT vs LoRA vs DPO vs GRPO vs Distillation
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa toàn bộ vòng đời Post-Training 2026 và giải 20 tình huống chọn kỹ thuật theo ngân sách GPU & bài toán.
- Bài 2: Triển khai & kiểm chứng Sơ đồ quyết định Post-Training + kiểm thử tổng hợp `my_lora.py`, `my_dpo_loss.py` và `my_grpo_trainer.py`
- Sản phẩm đầu ra kiểm chứng: Sơ đồ quyết định Post-Training + kiểm thử tổng hợp `my_lora.py`, `my_dpo_loss.py` và `my_grpo_trainer.py`

**Tags:** #k2_ai_llm_scratch #day147 #review #post_training #grpo #lora

---

# Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu

## Day 148 — Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Mechanistic Interpretability & An Toàn AI Thực Chiến | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chiếu trực tiếp trạng thái ẩn ở tầng giữa ra từ vựng để nhìn thấy mô hình hình thành câu trả lời dần qua từng tầng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 149: Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`) (Hoán đổi kích hoạt từng đầu Attention giữa cặp câu sạch/nhiễu để chứng minh đầu nào chịu trách nhiệm sao chép mẫu trong )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `logit_lens_probe.py` vẽ bảng xác suất top-3 token dự đoán qua từng tầng $1..L$ của mô hình tự train
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `logit_lens_probe.py` vẽ bảng xác suất top-3 token dự đoán qua từng tầng $1..L$ của mô hình tự train; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chiếu trực tiếp trạng thái ẩn ở tầng giữa ra từ vựng để nhìn thấy mô hình hình thành câu t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chiếu trực tiếp trạng thái ẩn ở tầng giữa ra từ vựng để nhìn thấy mô hình hình thành câu trả lời dần qua từng tầng.
- Bài 2: Triển khai & kiểm chứng Script `logit_lens_probe.py` vẽ bảng xác suất top-3 token dự đoán qua từng tầng $1..L$ của mô hình tự train
- Sản phẩm đầu ra kiểm chứng: Script `logit_lens_probe.py` vẽ bảng xác suất top-3 token dự đoán qua từng tầng $1..L$ của mô hình tự train

**Tags:** #k2_ai_llm_scratch #day148 #interpretability #logit_lens #transformerlens

---

## Day 149 — Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Mechanistic Interpretability & An Toàn AI Thực Chiến | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoán đổi kích hoạt từng đầu Attention giữa cặp câu sạch/nhiễu để chứng minh đầu nào chịu trách nhiệm sao chép mẫu trong ngữ cảnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 148 (Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`): Chiếu trực tiếp trạng thái ẩn ở tầng giữa ra từ vựng để nhìn thấy mô hình hình thành câu trả lời dần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 150: Mechanistic Interpretability — Phần 3/4: `Sparse Autoencoders (SAE)` & Lái Đặc Trưng (`Feature Steering`) (Tách hiện tượng đa nghĩa (polysemanticity) thành đặc trưng đơn nghĩa bằng SAE và cộng vector đặc trưng để điều chỉnh văn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `induction_head_patch.py` xác định chính xác đầu Attention sao chép chuỗi lặp trên mô hình Transformer nhỏ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `induction_head_patch.py` xác định chính xác đầu Attention sao chép chuỗi lặp trên mô hình Transformer nhỏ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hoán đổi kích hoạt từng đầu Attention giữa cặp câu sạch/nhiễu để chứng minh đầu nào chịu t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoán đổi kích hoạt từng đầu Attention giữa cặp câu sạch/nhiễu để chứng minh đầu nào chịu trách nhiệm sao chép mẫu trong ngữ cảnh.
- Bài 2: Triển khai & kiểm chứng Script `induction_head_patch.py` xác định chính xác đầu Attention sao chép chuỗi lặp trên mô hình Transformer nhỏ
- Sản phẩm đầu ra kiểm chứng: Script `induction_head_patch.py` xác định chính xác đầu Attention sao chép chuỗi lặp trên mô hình Transformer nhỏ

**Tags:** #k2_ai_llm_scratch #day149 #activation_patching #induction_heads #circuits

---

## Day 150 — Mechanistic Interpretability — Phần 3/4: `Sparse Autoencoders (SAE)` & Lái Đặc Trưng (`Feature Steering`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Mechanistic Interpretability & An Toàn AI Thực Chiến | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách hiện tượng đa nghĩa (polysemanticity) thành đặc trưng đơn nghĩa bằng SAE và cộng vector đặc trưng để điều chỉnh văn phong đầu ra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 148 (Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`): Chiếu trực tiếp trạng thái ẩn ở tầng giữa ra từ vựng để nhìn thấy mô hình hình thành câu trả lời dần; Day 149 (Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`)): Hoán đổi kích hoạt từng đầu Attention giữa cặp câu sạch/nhiễu để chứng minh đầu nào chịu trách nhiệm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 151: An Toàn AI & Phòng Thủ — Phần 4/4: Chống Prompt Injection, Kiểm Định Trích Dẫn & Red-Teaming Phòng Thủ (Phân tách ranh giới System/Data, lọc đầu ra có cấu trúc, kiểm tra trích dẫn nguồn và bộ kiểm thử phòng thủ tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mini_sae.py` tự cài Sparse Autoencoder (L1/TopK sparsity) tách đặc trưng từ tầng ẩn và thử nghiệm steering
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mini_sae.py` tự cài Sparse Autoencoder (L1/TopK sparsity) tách đặc trưng từ tầng ẩn và thử nghiệm steering; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách hiện tượng đa nghĩa (polysemanticity) thành đặc trưng đơn nghĩa bằng SAE và cộng vect
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mechanistic Interpretability — Phần 3/4: `Sparse Autoencoders (SAE)` & Lái Đặc Trưng (`Feature Steering`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách hiện tượng đa nghĩa (polysemanticity) thành đặc trưng đơn nghĩa bằng SAE và cộng vector đặc trưng để điều chỉnh văn phong đầu ra.
- Bài 2: Triển khai & kiểm chứng Module `mini_sae.py` tự cài Sparse Autoencoder (L1/TopK sparsity) tách đặc trưng từ tầng ẩn và thử nghiệm steering
- Sản phẩm đầu ra kiểm chứng: Module `mini_sae.py` tự cài Sparse Autoencoder (L1/TopK sparsity) tách đặc trưng từ tầng ẩn và thử nghiệm steering

**Tags:** #k2_ai_llm_scratch #day150 #sae #feature_steering #polysemanticity

---

## Day 151 — An Toàn AI & Phòng Thủ — Phần 4/4: Chống Prompt Injection, Kiểm Định Trích Dẫn & Red-Teaming Phòng Thủ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Mechanistic Interpretability & An Toàn AI Thực Chiến | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tách ranh giới System/Data, lọc đầu ra có cấu trúc, kiểm tra trích dẫn nguồn và bộ kiểm thử phòng thủ tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 148 (Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`): Chiếu trực tiếp trạng thái ẩn ở tầng giữa ra từ vựng để nhìn thấy mô hình hình thành câu trả lời dần; Day 149 (Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`)): Hoán đổi kích hoạt từng đầu Attention giữa cặp câu sạch/nhiễu để chứng minh đầu nào chịu trách nhiệm; Day 150 (Mechanistic Interpretability — Phần 3/4: `Sparse Autoencoders (SAE)` & Lái Đặc Trưng (`Feature Steering`)): Tách hiện tượng đa nghĩa (polysemanticity) thành đặc trưng đơn nghĩa bằng SAE và cộng vector đặc trư
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `llm_guardrail_middleware.py` cài bộ kiểm duyệt đầu vào/ra chặn rò rỉ system prompt và kiểm chứng nguồn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `llm_guardrail_middleware.py` cài bộ kiểm duyệt đầu vào/ra chặn rò rỉ system prompt và kiểm chứng nguồn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tách ranh giới System/Data, lọc đầu ra có cấu trúc, kiểm tra trích dẫn nguồn và bộ ki
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: An Toàn AI & Phòng Thủ — Phần 4/4: Chống Prompt Injection, Kiểm Định Trích Dẫn & Red-Teaming Phòng Thủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tách ranh giới System/Data, lọc đầu ra có cấu trúc, kiểm tra trích dẫn nguồn và bộ kiểm thử phòng thủ tự động.
- Bài 2: Triển khai & kiểm chứng Module `llm_guardrail_middleware.py` cài bộ kiểm duyệt đầu vào/ra chặn rò rỉ system prompt và kiểm chứng nguồn
- Sản phẩm đầu ra kiểm chứng: Module `llm_guardrail_middleware.py` cài bộ kiểm duyệt đầu vào/ra chặn rò rỉ system prompt và kiểm chứng nguồn

**Tags:** #k2_ai_llm_scratch #day151 #ai_safety #guardrails #prompt_injection

---

## Day 152 — Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 153: Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)` (Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng theo prompt bằng CFG.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mini_vae.py` huấn luyện VAE nén ảnh và nội suy mượt giữa 2 điểm trong không gian ẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mini_vae.py` huấn luyện VAE nén ảnh và nội suy mượt giữa 2 điểm trong không gian ẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.
- Bài 2: Triển khai & kiểm chứng Module `mini_vae.py` huấn luyện VAE nén ảnh và nội suy mượt giữa 2 điểm trong không gian ẩn
- Sản phẩm đầu ra kiểm chứng: Module `mini_vae.py` huấn luyện VAE nén ảnh và nội suy mượt giữa 2 điểm trong không gian ẩn

**Tags:** #k2_ai_llm_scratch #day152 #vae #latent_space #reparameterization

---

## Day 153 — Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng theo prompt bằng CFG.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 152 (Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick): Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 154: Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026 (Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ nhanh với kiến trúc DiT `adaL)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `mini_ddpm_cfg.py` huấn luyện khuếch tán có điều kiện nhãn sinh phân phối 2D xoắn ốc chạy < 30 giây trên CPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `mini_ddpm_cfg.py` huấn luyện khuếch tán có điều kiện nhãn sinh phân phối 2D xoắn ốc chạy < 30 giây trên CPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và đi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng theo prompt bằng CFG.
- Bài 2: Triển khai & kiểm chứng Script `mini_ddpm_cfg.py` huấn luyện khuếch tán có điều kiện nhãn sinh phân phối 2D xoắn ốc chạy < 30 giây trên CPU
- Sản phẩm đầu ra kiểm chứng: Script `mini_ddpm_cfg.py` huấn luyện khuếch tán có điều kiện nhãn sinh phân phối 2D xoắn ốc chạy < 30 giây trên CPU

**Tags:** #k2_ai_llm_scratch #day153 #diffusion #ddpm #ddim #cfg

---

## Day 154 — Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ nhanh với kiến trúc DiT `adaLN-Zero`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 152 (Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick): Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.; Day 153 (Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`): Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 155: Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution` (Nối Vision Encoder qua MLP Projector vào LLM và chia ảnh độ phân giải cao thành lưới động (AnyRes) để đọc chữ nhỏ chính )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `flow_matching_dit_scratch.py` cài Rectified Flow + khối DiT nhỏ và so sánh độ mượt quỹ đạo với DDPM
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `flow_matching_dit_scratch.py` cài Rectified Flow + khối DiT nhỏ và so sánh độ mượt quỹ đạo với DDPM; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ nhanh với kiến trúc DiT `adaLN-Zero`.
- Bài 2: Triển khai & kiểm chứng Script `flow_matching_dit_scratch.py` cài Rectified Flow + khối DiT nhỏ và so sánh độ mượt quỹ đạo với DDPM
- Sản phẩm đầu ra kiểm chứng: Script `flow_matching_dit_scratch.py` cài Rectified Flow + khối DiT nhỏ và so sánh độ mượt quỹ đạo với DDPM

**Tags:** #k2_ai_llm_scratch #day154 #flow_matching #rectified_flow #dit

---

## Day 155 — Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nối Vision Encoder qua MLP Projector vào LLM và chia ảnh độ phân giải cao thành lưới động (AnyRes) để đọc chữ nhỏ chính xác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 152 (Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick): Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.; Day 153 (Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`): Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng t; Day 154 (Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026): Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ nhanh với
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 156: Native Multimodal / Omni AI: Token Hóa Âm Thanh (`RVQ`) & Video Chung 1 Transformer (Cơ chế Residual Vector Quantization (RVQ) biến giọng nói thành chuỗi mã rời rạc cho LLM nói chuyện trực tiếp độ trễ thấp)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mini_vlm_bridge.py` cài bộ chiếu `VisionProjector` ghép token ảnh lưới động + token chữ đưa vào `MiniLLaMA`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mini_vlm_bridge.py` cài bộ chiếu `VisionProjector` ghép token ảnh lưới động + token chữ đưa vào `MiniLLaMA`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nối Vision Encoder qua MLP Projector vào LLM và chia ảnh độ phân giải cao thành lưới động
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối Vision Encoder qua MLP Projector vào LLM và chia ảnh độ phân giải cao thành lưới động (AnyRes) để đọc chữ nhỏ chính xác.
- Bài 2: Triển khai & kiểm chứng Module `mini_vlm_bridge.py` cài bộ chiếu `VisionProjector` ghép token ảnh lưới động + token chữ đưa vào `MiniLLaMA`
- Sản phẩm đầu ra kiểm chứng: Module `mini_vlm_bridge.py` cài bộ chiếu `VisionProjector` ghép token ảnh lưới động + token chữ đưa vào `MiniLLaMA`

**Tags:** #k2_ai_llm_scratch #day155 #vlm #siglip #anyres #multimodal_llm

---

## Day 156 — Native Multimodal / Omni AI: Token Hóa Âm Thanh (`RVQ`) & Video Chung 1 Transformer
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế Residual Vector Quantization (RVQ) biến giọng nói thành chuỗi mã rời rạc cho LLM nói chuyện trực tiếp độ trễ thấp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 152 (Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick): Vì sao các mô hình sinh ảnh/video hiện đại chạy trên latent space thay vì từng pixel thô.; Day 153 (Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`): Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng t; Day 154 (Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026): Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ nhanh với; Day 155 (Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution`): Nối Vision Encoder qua MLP Projector vào LLM và chia ảnh độ phân giải cao thành lưới động (AnyRes) đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 157: Tinh Chỉnh Mô Hình Sinh Ảnh Bằng `LoRA` (`Diffusers`) & Đánh Giá Chất Lượng (`FID`/`CLIPScore`) (Học phong cách/nhân vật mới chỉ từ 15 ảnh mẫu bằng LoRA trên tầng Attention và đo độ khớp prompt tự động bằng CLIPScore.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `rvq_quantizer.py` tự cài tầng Residual Vector Quantizer 4 codebook nén và tái tạo tín hiệu liên tục
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `rvq_quantizer.py` tự cài tầng Residual Vector Quantizer 4 codebook nén và tái tạo tín hiệu liên tục; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế Residual Vector Quantization (RVQ) biến giọng nói thành chuỗi mã rời rạc cho LLM nó
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Native Multimodal / Omni AI: Token Hóa Âm Thanh (`RVQ`) & Video Chung 1 Transformer
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế Residual Vector Quantization (RVQ) biến giọng nói thành chuỗi mã rời rạc cho LLM nói chuyện trực tiếp độ trễ thấp.
- Bài 2: Triển khai & kiểm chứng Module `rvq_quantizer.py` tự cài tầng Residual Vector Quantizer 4 codebook nén và tái tạo tín hiệu liên tục
- Sản phẩm đầu ra kiểm chứng: Module `rvq_quantizer.py` tự cài tầng Residual Vector Quantizer 4 codebook nén và tái tạo tín hiệu liên tục

**Tags:** #k2_ai_llm_scratch #day156 #omni_ai #rvq #audio_tokens

---

## Day 157 — Tinh Chỉnh Mô Hình Sinh Ảnh Bằng `LoRA` (`Diffusers`) & Đánh Giá Chất Lượng (`FID`/`CLIPScore`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Học phong cách/nhân vật mới chỉ từ 15 ảnh mẫu bằng LoRA trên tầng Attention và đo độ khớp prompt tự động bằng CLIPScore.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 153 (Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`): Hiểu toán học tiến trình khuếch tán Markov, tăng tốc lấy mẫu bằng DDIM giảm 50× bước và điều hướng t; Day 154 (Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026): Tạo đường đi xác suất thẳng $x_t = (1-t)x_0 + t x_1$ giúp học dự đoán vận tốc $v_t$ hội tụ nhanh với; Day 155 (Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution`): Nối Vision Encoder qua MLP Projector vào LLM và chia ảnh độ phân giải cao thành lưới động (AnyRes) đ; Day 156 (Native Multimodal / Omni AI: Token Hóa Âm Thanh (`RVQ`) & Video Chung 1 Transformer): Cơ chế Residual Vector Quantization (RVQ) biến giọng nói thành chuỗi mã rời rạc cho LLM nói chuyện t
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `image_gen_eval_clip.py` tính CLIPScore đánh giá độ trung thực giữa văn bản mô tả và ảnh sinh ra
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `image_gen_eval_clip.py` tính CLIPScore đánh giá độ trung thực giữa văn bản mô tả và ảnh sinh ra; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Học phong cách/nhân vật mới chỉ từ 15 ảnh mẫu bằng LoRA trên tầng Attention và đo độ khớp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tinh Chỉnh Mô Hình Sinh Ảnh Bằng `LoRA` (`Diffusers`) & Đánh Giá Chất Lượng (`FID`/`CLIPScore`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Học phong cách/nhân vật mới chỉ từ 15 ảnh mẫu bằng LoRA trên tầng Attention và đo độ khớp prompt tự động bằng CLIPScore.
- Bài 2: Triển khai & kiểm chứng Script `image_gen_eval_clip.py` tính CLIPScore đánh giá độ trung thực giữa văn bản mô tả và ảnh sinh ra
- Sản phẩm đầu ra kiểm chứng: Script `image_gen_eval_clip.py` tính CLIPScore đánh giá độ trung thực giữa văn bản mô tả và ảnh sinh ra

**Tags:** #k2_ai_llm_scratch #day157 #diffusers_lora #clipscore #generative_eval

---

## Day 158 — Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số trọng số trước/sau nén.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 159: Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache` (Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng và nén KV-Cache FP8 tăng 2× ngữ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_quantizer.py` tự nén trọng số `nn.Linear` xuống INT8 & INT4 nhóm và đo tỉ lệ giảm dung lượng 3.8×
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_quantizer.py` tự nén trọng số `nn.Linear` xuống INT8 & INT4 nhóm và đo tỉ lệ giảm dung lượng 3.8×; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số trọng số trước/sau nén.
- Bài 2: Triển khai & kiểm chứng Module `my_quantizer.py` tự nén trọng số `nn.Linear` xuống INT8 & INT4 nhóm và đo tỉ lệ giảm dung lượng 3.8×
- Sản phẩm đầu ra kiểm chứng: Module `my_quantizer.py` tự nén trọng số `nn.Linear` xuống INT8 & INT4 nhóm và đo tỉ lệ giảm dung lượng 3.8×

**Tags:** #k2_ai_llm_scratch #day158 #quantization #int8 #int4

---

## Day 159 — Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng và nén KV-Cache FP8 tăng 2× ngữ cảnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 158 (Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0): Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số trọng số t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 160: Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload) (Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào app offline.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `awq_salient_channels.py` xác định 1% kênh kích hoạt lớn nhất và chứng minh bảo vệ chúng giảm mạnh sai số lượng tử hóa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `awq_salient_channels.py` xác định 1% kênh kích hoạt lớn nhất và chứng minh bảo vệ chúng giảm mạnh sai số lượng tử hóa; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM
- Bài 2: cách AWQ bảo vệ kênh quan trọng và nén KV-Cache FP8 tăng 2× ngữ cảnh.
- Sản phẩm đầu ra kiểm chứng: Script `awq_salient_channels.py` xác định 1% kênh kích hoạt lớn nhất và chứng minh bảo vệ chúng giảm mạnh sai số lượng tử hóa

**Tags:** #k2_ai_llm_scratch #day159 #awq #gptq #kv_cache_quant

---

## Day 160 — Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào app offline.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 158 (Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0): Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số trọng số t; Day 159 (Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`): Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng và nén KV-C
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 161: `vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời (Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng bước token.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `local_gguf_runner.py` nạp mô hình GGUF cục bộ với grammar JSON bắt buộc và đo tốc độ tokens/s
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `local_gguf_runner.py` nạp mô hình GGUF cục bộ với grammar JSON bắt buộc và đo tốc độ tokens/s; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-pyth
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào app offline.
- Bài 2: Triển khai & kiểm chứng Script `local_gguf_runner.py` nạp mô hình GGUF cục bộ với grammar JSON bắt buộc và đo tốc độ tokens/s
- Sản phẩm đầu ra kiểm chứng: Script `local_gguf_runner.py` nạp mô hình GGUF cục bộ với grammar JSON bắt buộc và đo tốc độ tokens/s

**Tags:** #k2_ai_llm_scratch #day160 #gguf #llama_cpp #ollama #local_llm

---

## Day 161 — `vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng bước token.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 158 (Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0): Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số trọng số t; Day 159 (Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`): Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng và nén KV-C; Day 160 (Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)): Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào ap
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 162: `SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM) (Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JSON Schema bằng máy trạng thái.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `paged_kv_allocator.py` tự cài trình cấp phát block KV-Cache theo trang và cấu hình server OpenAI-compatible
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `paged_kv_allocator.py` tự cài trình cấp phát block KV-Cache theo trang và cấu hình server OpenAI-compatible; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng bước token.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `paged_kv_allocator.py` tự cài trình cấp phát block KV-Cache theo trang và cấu hình server OpenAI-compatible
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `paged_kv_allocator.py` tự cài trình cấp phát block KV-Cache theo trang và cấu hình server OpenAI-compatible

**Tags:** #k2_ai_llm_scratch #day161 #vllm #paged_attention #continuous_batching

---

## Day 162 — `SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JSON Schema bằng máy trạng thái.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 158 (Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0): Tự viết thuật toán lượng tử hóa/giải lượng tử hóa theo nhóm (group_size=128) và đo sai số trọng số t; Day 159 (Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`): Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng và nén KV-C; Day 160 (Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)): Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào ap; Day 161 (`vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời): Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 163: Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM (Phân tách nút Prefill (nặng tính toán) và nút Decode (nặng băng thông bộ nhớ) để đạt đồng thời TTFT nhanh và thông lượng)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `radix_prefix_cache.py` tự cài cây RadixCache lưu prefix chung giúp giảm thời gian Prefill lặp lại
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `radix_prefix_cache.py` tự cài cây RadixCache lưu prefix chung giúp giảm thời gian Prefill lặp lại; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JS
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JSON Schema bằng máy trạng thái.
- Bài 2: Triển khai & kiểm chứng Module `radix_prefix_cache.py` tự cài cây RadixCache lưu prefix chung giúp giảm thời gian Prefill lặp lại
- Sản phẩm đầu ra kiểm chứng: Module `radix_prefix_cache.py` tự cài cây RadixCache lưu prefix chung giúp giảm thời gian Prefill lặp lại

**Tags:** #k2_ai_llm_scratch #day162 #sglang #radix_attention #constrained_decoding

---

## Day 163 — Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tách nút Prefill (nặng tính toán) và nút Decode (nặng băng thông bộ nhớ) để đạt đồng thời TTFT nhanh và thông lượng cao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 159 (Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`): Tại sao 1% trọng số ngoại lai quyết định chất lượng LLM; cách AWQ bảo vệ kênh quan trọng và nén KV-C; Day 160 (Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)): Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào ap; Day 161 (`vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời): Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng; Day 162 (`SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)): Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JSON Schema 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 164: Xuất Mô Hình Sang `ONNX Runtime` & Tối Ưu Graph Cho Edge / Desktop Offline (Xuất PyTorch → ONNX (`torch.onnx.export`), tối ưu đồ thị tĩnh và lượng tử hóa động chạy không cần cài PyTorch 2GB.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `llm_serving_bench.py` đo đồng thời TTFT, ITL/TPOT và tokens/giây dưới 1/4/16 kết nối đồng thời
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `llm_serving_bench.py` đo đồng thời TTFT, ITL/TPOT và tokens/giây dưới 1/4/16 kết nối đồng thời; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tách nút Prefill (nặng tính toán) và nút Decode (nặng băng thông bộ nhớ) để đạt đồng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tách nút Prefill (nặng tính toán) và nút Decode (nặng băng thông bộ nhớ) để đạt đồng thời TTFT nhanh và thông lượng cao.
- Bài 2: Triển khai & kiểm chứng Công cụ `llm_serving_bench.py` đo đồng thời TTFT, ITL/TPOT và tokens/giây dưới 1/4/16 kết nối đồng thời
- Sản phẩm đầu ra kiểm chứng: Công cụ `llm_serving_bench.py` đo đồng thời TTFT, ITL/TPOT và tokens/giây dưới 1/4/16 kết nối đồng thời

**Tags:** #k2_ai_llm_scratch #day163 #ttft #tpot #disaggregated_serving

---

## Day 164 — Xuất Mô Hình Sang `ONNX Runtime` & Tối Ưu Graph Cho Edge / Desktop Offline
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xuất PyTorch → ONNX (`torch.onnx.export`), tối ưu đồ thị tĩnh và lượng tử hóa động chạy không cần cài PyTorch 2GB.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 160 (Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)): Hiểu cấu trúc tệp GGUF, lượng tử `Q4_K_M`/`Q6_K`, ngữ cảnh cục bộ và nhúng `llama-cpp-python` vào ap; Day 161 (`vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời): Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng; Day 162 (`SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)): Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JSON Schema ; Day 163 (Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM): Phân tách nút Prefill (nặng tính toán) và nút Decode (nặng băng thông bộ nhớ) để đạt đồng thời TTFT 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 165: Ôn Tập Tích Lũy Chương 9: Interpretability, Multimodal & Tối Ưu Serving (Tổng hợp Logit Lens/SAE, Guardrails, Flow Matching, VLM và Quantization/vLLM/SGLang qua 20 câu hỏi thực tế kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `export_and_bench_onnx.py` xuất mô hình sang `.onnx`, kiểm tra sai số $< 10^{-5}$ và so tốc độ CPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `export_and_bench_onnx.py` xuất mô hình sang `.onnx`, kiểm tra sai số $< 10^{-5}$ và so tốc độ CPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xuất PyTorch → ONNX (`torch.onnx.export`), tối ưu đồ thị tĩnh và lượng tử hóa động chạy kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xuất Mô Hình Sang `ONNX Runtime` & Tối Ưu Graph Cho Edge / Desktop Offline
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xuất PyTorch → ONNX (`torch.onnx.export`), tối ưu đồ thị tĩnh và lượng tử hóa động chạy không cần cài PyTorch 2GB.
- Bài 2: Triển khai & kiểm chứng Script `export_and_bench_onnx.py` xuất mô hình sang `.onnx`, kiểm tra sai số $< 10^{-5}$ và so tốc độ CPU
- Sản phẩm đầu ra kiểm chứng: Script `export_and_bench_onnx.py` xuất mô hình sang `.onnx`, kiểm tra sai số $< 10^{-5}$ và so tốc độ CPU

**Tags:** #k2_ai_llm_scratch #day164 #onnx #onnxruntime #edge_inference

---

## Day 165 — Ôn Tập Tích Lũy Chương 9: Interpretability, Multimodal & Tối Ưu Serving
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu | Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp Logit Lens/SAE, Guardrails, Flow Matching, VLM và Quantization/vLLM/SGLang qua 20 câu hỏi thực tế kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 161 (`vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời): Giải quyết phân mảnh bộ nhớ KV-Cache bằng bảng trang giống hệ điều hành và ghép batch động theo từng; Day 162 (`SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)): Tái sử dụng tiền tố KV-Cache bằng cây Radix cho multi-turn/agent và ép đầu ra 100% đúng JSON Schema ; Day 163 (Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM): Phân tách nút Prefill (nặng tính toán) và nút Decode (nặng băng thông bộ nhớ) để đạt đồng thời TTFT ; Day 164 (Xuất Mô Hình Sang `ONNX Runtime` & Tối Ưu Graph Cho Edge / Desktop Offline): Xuất PyTorch → ONNX (`torch.onnx.export`), tối ưu đồ thị tĩnh và lượng tử hóa động chạy không cần cà
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng tính chọn cấu hình phục vụ (GGUF vs vLLM vs SGLang vs ONNX) theo RAM/VRAM và số người dùng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng tính chọn cấu hình phục vụ (GGUF vs vLLM vs SGLang vs ONNX) theo RAM/VRAM và số người dùng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp Logit Lens/SAE, Guardrails, Flow Matching, VLM và Quantization/vLLM/SGLang qua 20
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 9: Interpretability, Multimodal & Tối Ưu Serving
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp Logit Lens/SAE, Guardrails, Flow Matching, VLM và Quantization/vLLM/SGLang qua 20 câu hỏi thực tế kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bảng tính chọn cấu hình phục vụ (GGUF vs vLLM vs SGLang vs ONNX) theo RAM/VRAM và số người dùng
- Sản phẩm đầu ra kiểm chứng: Bảng tính chọn cấu hình phục vụ (GGUF vs vLLM vs SGLang vs ONNX) theo RAM/VRAM và số người dùng

**Tags:** #k2_ai_llm_scratch #day165 #review #serving #multimodal #interpretability

---

# Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt

## Day 166 — Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng; tự cài BM25 + kết hợp RRF đạt độ chính xác truy xuất cao.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 167: RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness (Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ test tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `hybrid_search_engine.py` tự cài BM25 + Cosine + RRF tìm kiếm trên kho 2.000 đoạn tài liệu tiếng Việt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `hybrid_search_engine.py` tự cài BM25 + Cosine + RRF tìm kiếm trên kho 2.000 đoạn tài liệu tiếng Việt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng; tự cài BM25 + kết hợp RRF đạt độ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng
- Bài 2: tự cài BM25 + kết hợp RRF đạt độ chính xác truy xuất cao.
- Sản phẩm đầu ra kiểm chứng: Module `hybrid_search_engine.py` tự cài BM25 + Cosine + RRF tìm kiếm trên kho 2.000 đoạn tài liệu tiếng Việt

**Tags:** #k2_ai_llm_scratch #day166 #bm25 #hybrid_search #rrf #rag

---

## Day 167 — RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ test tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 166 (Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker): Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng; tự cài BM25 + kết hợp RRF đạt độ chính xác 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 168: Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK (Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toàn vào dữ liệu cục bộ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `offline_rag_qa.py` trả lời câu hỏi kèm chính xác đường dẫn file + đoạn trích dẫn gốc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `offline_rag_qa.py` trả lời câu hỏi kèm chính xác đường dẫn file + đoạn trích dẫn gốc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ test tự động.
- Bài 2: Triển khai & kiểm chứng Hệ thống `offline_rag_qa.py` trả lời câu hỏi kèm chính xác đường dẫn file + đoạn trích dẫn gốc
- Sản phẩm đầu ra kiểm chứng: Hệ thống `offline_rag_qa.py` trả lời câu hỏi kèm chính xác đường dẫn file + đoạn trích dẫn gốc

**Tags:** #k2_ai_llm_scratch #day167 #rag #chunking #groundedness

---

## Day 168 — Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toàn vào dữ liệu cục bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 166 (Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker): Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng; tự cài BM25 + kết hợp RRF đạt độ chính xác ; Day 167 (RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness): Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ te
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 169: Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory) (Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nhớ sự kiện và truy hồi theo ngữ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dự án `local_notes_mcp_server.py` cung cấp 4 công cụ tra cứu/ghi chú an toàn kèm test kiểm chứng giao thức MCP
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dự án `local_notes_mcp_server.py` cung cấp 4 công cụ tra cứu/ghi chú an toàn kèm test kiểm chứng giao thức MCP; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toàn vào dữ liệu cục bộ.
- Bài 2: Triển khai & kiểm chứng Dự án `local_notes_mcp_server.py` cung cấp 4 công cụ tra cứu/ghi chú an toàn kèm test kiểm chứng giao thức MCP
- Sản phẩm đầu ra kiểm chứng: Dự án `local_notes_mcp_server.py` cung cấp 4 công cụ tra cứu/ghi chú an toàn kèm test kiểm chứng giao thức MCP

**Tags:** #k2_ai_llm_scratch #day168 #mcp #model_context_protocol #ai_tools

---

## Day 169 — Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nhớ sự kiện và truy hồi theo ngữ cảnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 166 (Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker): Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng; tự cài BM25 + kết hợp RRF đạt độ chính xác ; Day 167 (RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness): Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ te; Day 168 (Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK): Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 170: Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent) (Thiết kế đồ thị trạng thái Agent có vòng tự kiểm tra, phê duyệt người dùng (Human-in-the-loop) và Agent Card giao tiếp A)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `agent_memory_store.py` quản lý bộ nhớ ngắn/dài hạn cho Agent trong SQLite + Vector có nén lịch sử tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `agent_memory_store.py` quản lý bộ nhớ ngắn/dài hạn cho Agent trong SQLite + Vector có nén lịch sử tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nhớ sự kiện và truy hồi theo ngữ cảnh.
- Bài 2: Triển khai & kiểm chứng Module `agent_memory_store.py` quản lý bộ nhớ ngắn/dài hạn cho Agent trong SQLite + Vector có nén lịch sử tự động
- Sản phẩm đầu ra kiểm chứng: Module `agent_memory_store.py` quản lý bộ nhớ ngắn/dài hạn cho Agent trong SQLite + Vector có nén lịch sử tự động

**Tags:** #k2_ai_llm_scratch #day169 #agent_memory #context_engineering #compaction

---

## Day 170 — Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế đồ thị trạng thái Agent có vòng tự kiểm tra, phê duyệt người dùng (Human-in-the-loop) và Agent Card giao tiếp A2A.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 166 (Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker): Vì sao chỉ dùng Vector Search dễ bỏ sót mã số/tên riêng; tự cài BM25 + kết hợp RRF đạt độ chính xác ; Day 167 (RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness): Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ te; Day 168 (Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK): Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toà; Day 169 (Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)): Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nhớ sự kiện 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 171: Sandbox Thực Thi Code An Toàn & Đánh Giá Trajectory Của Agent (Cô lập lệnh sinh bởi AI bằng subprocess giới hạn thời gian/thư mục/Docker và chấm điểm từng bước gọi tool.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `research_multi_agent.py` gồm 3 tác tử (Tra cứu → Phản biện → Tổng hợp) giao tiếp qua JSON schema chặt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `research_multi_agent.py` gồm 3 tác tử (Tra cứu → Phản biện → Tổng hợp) giao tiếp qua JSON schema chặt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế đồ thị trạng thái Agent có vòng tự kiểm tra, phê duyệt người dùng (Human-in-the-l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế đồ thị trạng thái Agent có vòng tự kiểm tra, phê duyệt người dùng (Human-in-the-loop) và Agent Card giao tiếp A2A.
- Bài 2: Triển khai & kiểm chứng Hệ thống `research_multi_agent.py` gồm 3 tác tử (Tra cứu → Phản biện → Tổng hợp) giao tiếp qua JSON schema chặt
- Sản phẩm đầu ra kiểm chứng: Hệ thống `research_multi_agent.py` gồm 3 tác tử (Tra cứu → Phản biện → Tổng hợp) giao tiếp qua JSON schema chặt

**Tags:** #k2_ai_llm_scratch #day170 #a2a #langgraph #pydantic_ai #multi_agent

---

## Day 171 — Sandbox Thực Thi Code An Toàn & Đánh Giá Trajectory Của Agent
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cô lập lệnh sinh bởi AI bằng subprocess giới hạn thời gian/thư mục/Docker và chấm điểm từng bước gọi tool.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 167 (RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness): Chia nhỏ tài liệu giữ nguyên ngữ cảnh bảng/tiêu đề, đánh giá chống bịa đặt (groundedness) bằng bộ te; Day 168 (Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK): Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toà; Day 169 (Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)): Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nhớ sự kiện ; Day 170 (Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent)): Thiết kế đồ thị trạng thái Agent có vòng tự kiểm tra, phê duyệt người dùng (Human-in-the-loop) và Ag
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 172: Giám Sát Ứng Dụng AI Production: Truy Vết Gọi Tool (`OpenTelemetry` GenAI), Đệm Ngữ Nghĩa & Tối Ưu Chi Phí Token (Ghi lại toàn bộ chuỗi Prompt → RAG → Tool → Output, đệm các câu hỏi tương đồng và định tuyến câu dễ sang mô hình nhỏ (Mo)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `safe_python_sandbox.py` chạy code AI sinh ra có giới hạn CPU/RAM/timeout và chấm pass rate tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `safe_python_sandbox.py` chạy code AI sinh ra có giới hạn CPU/RAM/timeout và chấm pass rate tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cô lập lệnh sinh bởi AI bằng subprocess giới hạn thời gian/thư mục/Docker và chấm điểm từn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Sandbox Thực Thi Code An Toàn & Đánh Giá Trajectory Của Agent
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cô lập lệnh sinh bởi AI bằng subprocess giới hạn thời gian/thư mục/Docker và chấm điểm từng bước gọi tool.
- Bài 2: Triển khai & kiểm chứng Module `safe_python_sandbox.py` chạy code AI sinh ra có giới hạn CPU/RAM/timeout và chấm pass rate tự động
- Sản phẩm đầu ra kiểm chứng: Module `safe_python_sandbox.py` chạy code AI sinh ra có giới hạn CPU/RAM/timeout và chấm pass rate tự động

**Tags:** #k2_ai_llm_scratch #day171 #agent_sandbox #agent_eval #security

---

## Day 172 — Giám Sát Ứng Dụng AI Production: Truy Vết Gọi Tool (`OpenTelemetry` GenAI), Đệm Ngữ Nghĩa & Tối Ưu Chi Phí Token
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghi lại toàn bộ chuỗi Prompt → RAG → Tool → Output, đệm các câu hỏi tương đồng và định tuyến câu dễ sang mô hình nhỏ (Model Routing).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 168 (Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK): Khai báo `tools`, `resources`, `prompts` qua `stdio` / Streamable HTTP để mọi AI Host kết nối an toà; Day 169 (Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)): Tránh tràn cửa sổ ngữ cảnh khi Agent chạy dài hàng chục bước bằng tóm tắt luỹ tiến, ghi nhớ sự kiện ; Day 170 (Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent)): Thiết kế đồ thị trạng thái Agent có vòng tự kiểm tra, phê duyệt người dùng (Human-in-the-loop) và Ag; Day 171 (Sandbox Thực Thi Code An Toàn & Đánh Giá Trajectory Của Agent): Cô lập lệnh sinh bởi AI bằng subprocess giới hạn thời gian/thư mục/Docker và chấm điểm từng bước gọi
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `llm_router_telemetry.py` tự định tuyến yêu cầu giữa mô hình 1.5B/7B theo độ khó và ghi log độ trễ/token
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `llm_router_telemetry.py` tự định tuyến yêu cầu giữa mô hình 1.5B/7B theo độ khó và ghi log độ trễ/token; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghi lại toàn bộ chuỗi Prompt → RAG → Tool → Output, đệm các câu hỏi tương đồng và định tuy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giám Sát Ứng Dụng AI Production: Truy Vết Gọi Tool (`OpenTelemetry` GenAI), Đệm Ngữ Nghĩa & Tối Ưu Chi Phí Token
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi lại toàn bộ chuỗi Prompt → RAG → Tool → Output, đệm các câu hỏi tương đồng và định tuyến câu dễ sang mô hình nhỏ (Model Routing).
- Bài 2: Triển khai & kiểm chứng Module `llm_router_telemetry.py` tự định tuyến yêu cầu giữa mô hình 1.5B/7B theo độ khó và ghi log độ trễ/token
- Sản phẩm đầu ra kiểm chứng: Module `llm_router_telemetry.py` tự định tuyến yêu cầu giữa mô hình 1.5B/7B theo độ khó và ghi log độ trễ/token

**Tags:** #k2_ai_llm_scratch #day172 #llm_observability #model_routing #semantic_cache

---

## Day 173 — Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_mini_llm/` và benchmark đích.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 174: Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`) (Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tập đánh giá.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản đặc tả kiến trúc + bảng dự toán FLOPs/VRAM/Token theo Scaling Laws và cấu trúc repo sạch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản đặc tả kiến trúc + bảng dự toán FLOPs/VRAM/Token theo Scaling Laws và cấu trúc repo sạch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_mini_llm/` và benchmark đích.
- Bài 2: Triển khai & kiểm chứng Bản đặc tả kiến trúc + bảng dự toán FLOPs/VRAM/Token theo Scaling Laws và cấu trúc repo sạch
- Sản phẩm đầu ra kiểm chứng: Bản đặc tả kiến trúc + bảng dự toán FLOPs/VRAM/Token theo Scaling Laws và cấu trúc repo sạch

**Tags:** #k2_ai_llm_scratch #day173 #capstone #viet_mini_llm #architecture

---

## Day 174 — Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tập đánh giá.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 173 (Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu): Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_mini_llm/`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 175: Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards (Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.bin` memmap.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `data/prepare_corpus.py` xuất kho văn bản sạch kèm báo cáo thống kê chất lượng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `data/prepare_corpus.py` xuất kho văn bản sạch kèm báo cáo thống kê chất lượng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontaminat
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tập đánh giá.
- Bài 2: Triển khai & kiểm chứng Script `data/prepare_corpus.py` xuất kho văn bản sạch kèm báo cáo thống kê chất lượng
- Sản phẩm đầu ra kiểm chứng: Script `data/prepare_corpus.py` xuất kho văn bản sạch kèm báo cáo thống kê chất lượng

**Tags:** #k2_ai_llm_scratch #day174 #capstone #vietnamese_corpus #minhash

---

## Day 175 — Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.bin` memmap.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 173 (Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu): Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_mini_llm/`; Day 174 (Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)): Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tậ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 176: Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE) (Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs MLA/MoE.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tokenizer `viet_bpe.json` đạt tỉ lệ nén cao cho tiếng Việt + tập shard nhị phân sẵn sàng nạp $O(1)$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tokenizer `viet_bpe.json` đạt tỉ lệ nén cao cho tiếng Việt + tập shard nhị phân sẵn sàng nạp $O(1)$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.bin` memmap.
- Bài 2: Triển khai & kiểm chứng Tokenizer `viet_bpe.json` đạt tỉ lệ nén cao cho tiếng Việt + tập shard nhị phân sẵn sàng nạp $O(1)$
- Sản phẩm đầu ra kiểm chứng: Tokenizer `viet_bpe.json` đạt tỉ lệ nén cao cho tiếng Việt + tập shard nhị phân sẵn sàng nạp $O(1)$

**Tags:** #k2_ai_llm_scratch #day175 #capstone #bpe #memmap

---

## Day 176 — Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs MLA/MoE.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 173 (Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu): Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_mini_llm/`; Day 174 (Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)): Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tậ; Day 175 (Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards): Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 177: Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint) (Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau ngắt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `model/transformer.py` pass 100% unit test causal mask, shape, gradient flow và KV-Cache
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `model/transformer.py` pass 100% unit test causal mask, shape, gradient flow và KV-Cache; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Den
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs MLA/MoE.
- Bài 2: Triển khai & kiểm chứng Module `model/transformer.py` pass 100% unit test causal mask, shape, gradient flow và KV-Cache
- Sản phẩm đầu ra kiểm chứng: Module `model/transformer.py` pass 100% unit test causal mask, shape, gradient flow và KV-Cache

**Tags:** #k2_ai_llm_scratch #day176 #capstone #transformer #rope #gqa

---

## Day 177 — Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau ngắt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 173 (Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu): Chốt cấu hình mô hình (~15M–50M tham số phù hợp CPU/GPU cá nhân), chuẩn hóa thư mục `viet_mini_llm/`; Day 174 (Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)): Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tậ; Day 175 (Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards): Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.b; Day 176 (Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)): Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 178: Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity (Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint Base tốt nhất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `train/pretrain.py` chạy thử nghiệm overfit 1 batch (loss → 0) chứng minh không có bug ẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `train/pretrain.py` chạy thử nghiệm overfit 1 batch (loss → 0) chứng minh không có bug ẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục a
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau ngắt.
- Bài 2: Triển khai & kiểm chứng Script `train/pretrain.py` chạy thử nghiệm overfit 1 batch (loss → 0) chứng minh không có bug ẩn
- Sản phẩm đầu ra kiểm chứng: Script `train/pretrain.py` chạy thử nghiệm overfit 1 batch (loss → 0) chứng minh không có bug ẩn

**Tags:** #k2_ai_llm_scratch #day177 #capstone #pretrain #overfit_test

---

## Day 178 — Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint Base tốt nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 174 (Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)): Xây pipeline lọc văn bản tiếng Việt sạch, khử trùng lặp gần giống và kiểm tra decontamination với tậ; Day 175 (Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards): Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.b; Day 176 (Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)): Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs ; Day 177 (Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)): Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 179: Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng (Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có kiểm duyệt sạch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Base Model checkpoint đầu tiên + báo cáo đường cong hội tụ và mẫu sinh văn bản tự do theo các mốc bước
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Base Model checkpoint đầu tiên + báo cáo đường cong hội tụ và mẫu sinh văn bản tự do theo các mốc bước; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint Base tốt nhất.
- Bài 2: Triển khai & kiểm chứng Base Model checkpoint đầu tiên + báo cáo đường cong hội tụ và mẫu sinh văn bản tự do theo các mốc bước
- Sản phẩm đầu ra kiểm chứng: Base Model checkpoint đầu tiên + báo cáo đường cong hội tụ và mẫu sinh văn bản tự do theo các mốc bước

**Tags:** #k2_ai_llm_scratch #day178 #capstone #pretraining_run #perplexity

---

## Day 179 — Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có kiểm duyệt sạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 175 (Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards): Train tokenizer BPE tối ưu riêng cho dấu tiếng Việt + ChatML special tokens, xuất `train.bin`/`val.b; Day 176 (Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)): Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs ; Day 177 (Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)): Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau; Day 178 (Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity): Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint B
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 180: Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh (Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgetting).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tập dữ liệu `data/sft_vn_clean.jsonl` kèm script kiểm tra phân bố độ dài và tỷ lệ mask prompt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tập dữ liệu `data/sft_vn_clean.jsonl` kèm script kiểm tra phân bố độ dài và tỷ lệ mask prompt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng Ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có kiểm duyệt sạch.
- Bài 2: Triển khai & kiểm chứng Tập dữ liệu `data/sft_vn_clean.jsonl` kèm script kiểm tra phân bố độ dài và tỷ lệ mask prompt
- Sản phẩm đầu ra kiểm chứng: Tập dữ liệu `data/sft_vn_clean.jsonl` kèm script kiểm tra phân bố độ dài và tỷ lệ mask prompt

**Tags:** #k2_ai_llm_scratch #day179 #capstone #sft_dataset #chatml

---

## Day 180 — Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgetting).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 176 (Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)): Lắp ráp đầy đủ mô hình tự viết trong `model/transformer.py` hỗ trợ chuyển đổi cấu hình Dense GQA vs ; Day 177 (Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)): Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau; Day 178 (Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity): Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint B; Day 179 (Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng): Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có ki
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 181: Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng (Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng Python.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Checkpoint `VietMiniLLM-Instruct` trả lời đúng cấu trúc trợ lý và pass 10 kịch bản hội thoại mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Checkpoint `VietMiniLLM-Instruct` trả lời đúng cấu trúc trợ lý và pass 10 kịch bản hội thoại mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastroph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgetting).
- Bài 2: Triển khai & kiểm chứng Checkpoint `VietMiniLLM-Instruct` trả lời đúng cấu trúc trợ lý và pass 10 kịch bản hội thoại mẫu
- Sản phẩm đầu ra kiểm chứng: Checkpoint `VietMiniLLM-Instruct` trả lời đúng cấu trúc trợ lý và pass 10 kịch bản hội thoại mẫu

**Tags:** #k2_ai_llm_scratch #day180 #capstone #sft #lora

---

## Day 181 — Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng Python.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 177 (Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)): Hoàn thiện bộ huấn luyện chống `NaN`, ghi log đường cong loss/gradient norm và khôi phục an toàn sau; Day 178 (Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity): Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint B; Day 179 (Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng): Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có ki; Day 180 (Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh): Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgett
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 182: Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention (Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt injection.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `train/align_dpo_grpo.py` và bảng so sánh tỷ lệ trả lời đúng trước/sau căn chỉnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `train/align_dpo_grpo.py` và bảng so sánh tỷ lệ trả lời đúng trước/sau căn chỉnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng
- **Cảnh báo / Lưu ý đặc thù:** gpu_optional_cpu_runnable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng Python.
- Bài 2: Triển khai & kiểm chứng Script `train/align_dpo_grpo.py` và bảng so sánh tỷ lệ trả lời đúng trước/sau căn chỉnh
- Sản phẩm đầu ra kiểm chứng: Script `train/align_dpo_grpo.py` và bảng so sánh tỷ lệ trả lời đúng trước/sau căn chỉnh

**Tags:** #k2_ai_llm_scratch #day181 #capstone #dpo #grpo

---

## Day 182 — Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt injection.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 178 (Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity): Chạy huấn luyện Base Model trên máy cá nhân/Colab, theo dõi Train/Val Perplexity và lưu checkpoint B; Day 179 (Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng): Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có ki; Day 180 (Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh): Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgett; Day 181 (Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng): Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 183: Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh (Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thuần.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo trực quan hóa Attention + Logit Lens cho chính `VietMiniLLM` bạn vừa huấn luyện
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo trực quan hóa Attention + Logit Lens cho chính `VietMiniLLM` bạn vừa huấn luyện; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt injection.
- Bài 2: Triển khai & kiểm chứng Báo cáo trực quan hóa Attention + Logit Lens cho chính `VietMiniLLM` bạn vừa huấn luyện
- Sản phẩm đầu ra kiểm chứng: Báo cáo trực quan hóa Attention + Logit Lens cho chính `VietMiniLLM` bạn vừa huấn luyện

**Tags:** #k2_ai_llm_scratch #day182 #capstone #interpretability #safety

---

## Day 183 — Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thuần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 179 (Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng): Xây bộ dữ liệu chỉ thị tiếng Việt đa dạng (hỏi đáp, tóm tắt, giải thích code) định dạng ChatML có ki; Day 180 (Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh): Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgett; Day 181 (Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng): Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng; Day 182 (Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention): Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt inj
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 184: Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ (Tích hợp tìm kiếm BM25+Vector cục bộ và giao thức MCP để mô hình tra cứu tài liệu cá nhân hoàn toàn offline.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình xuất `export/quantize_model.py` tạo phiên bản nén chạy mượt trên máy không cần GPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình xuất `export/quantize_model.py` tạo phiên bản nén chạy mượt trên máy không cần GPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thuần.
- Bài 2: Triển khai & kiểm chứng Trình xuất `export/quantize_model.py` tạo phiên bản nén chạy mượt trên máy không cần GPU
- Sản phẩm đầu ra kiểm chứng: Trình xuất `export/quantize_model.py` tạo phiên bản nén chạy mượt trên máy không cần GPU

**Tags:** #k2_ai_llm_scratch #day183 #capstone #quantization #cpu_inference

---

## Day 184 — Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tích hợp tìm kiếm BM25+Vector cục bộ và giao thức MCP để mô hình tra cứu tài liệu cá nhân hoàn toàn offline.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 180 (Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh): Áp dụng SFT (hoặc LoRA trên mô hình lớn hơn), giám sát tránh quên kiến thức cũ (catastrophic forgett; Day 181 (Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng): Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng; Day 182 (Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention): Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt inj; Day 183 (Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh): Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thuần.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 185: Capstone Khóa 2 — Ngày 13/14: Chạy Bộ Đánh Giá Tự Động (Perplexity, Accuracy, Latency) & Server API Cục Bộ (Xây bộ benchmark hồi quy tự động và đóng gói API tương thích chuẩn OpenAI (`/v1/chat/completions`) trên localhost.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Server `serve/rag_mcp_bridge.py` trả lời câu hỏi dựa trên tài liệu nội bộ có trích dẫn nguồn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Server `serve/rag_mcp_bridge.py` trả lời câu hỏi dựa trên tài liệu nội bộ có trích dẫn nguồn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tích hợp tìm kiếm BM25+Vector cục bộ và giao thức MCP để mô hình tra cứu tài liệu cá nhân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp tìm kiếm BM25+Vector cục bộ và giao thức MCP để mô hình tra cứu tài liệu cá nhân hoàn toàn offline.
- Bài 2: Triển khai & kiểm chứng Server `serve/rag_mcp_bridge.py` trả lời câu hỏi dựa trên tài liệu nội bộ có trích dẫn nguồn
- Sản phẩm đầu ra kiểm chứng: Server `serve/rag_mcp_bridge.py` trả lời câu hỏi dựa trên tài liệu nội bộ có trích dẫn nguồn

**Tags:** #k2_ai_llm_scratch #day184 #capstone #rag #mcp

---

## Day 185 — Capstone Khóa 2 — Ngày 13/14: Chạy Bộ Đánh Giá Tự Động (Perplexity, Accuracy, Latency) & Server API Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây bộ benchmark hồi quy tự động và đóng gói API tương thích chuẩn OpenAI (`/v1/chat/completions`) trên localhost.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 181 (Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng): Cải thiện độ chính xác trả lời theo định dạng/toán ngắn bằng DPO hoặc vòng RLVR/GRPO kiểm chứng bằng; Day 182 (Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention): Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt inj; Day 183 (Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh): Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thuần.; Day 184 (Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ): Tích hợp tìm kiếm BM25+Vector cục bộ và giao thức MCP để mô hình tra cứu tài liệu cá nhân hoàn toàn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 186: Capstone Khóa 2 — Ngày 14/14: Đóng Gói Model Card, Tài Liệu Tái Lập (Reproducibility) & Tổng Kết Khóa 2 (Viết Model Card minh bạch (dữ liệu, giới hạn, rủi ro, điểm benchmark) và đóng gói hoàn chỉnh dự án `VietMiniLLM`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo đánh giá đầy đủ + server streaming SSE chạy mượt với giao diện chat cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo đánh giá đầy đủ + server streaming SSE chạy mượt với giao diện chat cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây bộ benchmark hồi quy tự động và đóng gói API tương thích chuẩn OpenAI (`/v1/chat/compl
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 13/14: Chạy Bộ Đánh Giá Tự Động (Perplexity, Accuracy, Latency) & Server API Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây bộ benchmark hồi quy tự động và đóng gói API tương thích chuẩn OpenAI (`/v1/chat/completions`) trên localhost.
- Bài 2: Triển khai & kiểm chứng Báo cáo đánh giá đầy đủ + server streaming SSE chạy mượt với giao diện chat cục bộ
- Sản phẩm đầu ra kiểm chứng: Báo cáo đánh giá đầy đủ + server streaming SSE chạy mượt với giao diện chat cục bộ

**Tags:** #k2_ai_llm_scratch #day185 #capstone #evaluation #openai_compatible_api

---

## Day 186 — Capstone Khóa 2 — Ngày 14/14: Đóng Gói Model Card, Tài Liệu Tái Lập (Reproducibility) & Tổng Kết Khóa 2
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0 | Chương: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt | Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết Model Card minh bạch (dữ liệu, giới hạn, rủi ro, điểm benchmark) và đóng gói hoàn chỉnh dự án `VietMiniLLM`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 182 (Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention): Quan sát thực tế tầng nào học ngữ pháp, tầng nào dự đoán từ tiếp theo và kiểm tra lỗ hổng prompt inj; Day 183 (Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh): Nén trọng số mô hình, đo độ giảm dung lượng tệp và so sánh tốc độ tokens/giây trên CPU thuần.; Day 184 (Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ): Tích hợp tìm kiếm BM25+Vector cục bộ và giao thức MCP để mô hình tra cứu tài liệu cá nhân hoàn toàn ; Day 185 (Capstone Khóa 2 — Ngày 13/14: Chạy Bộ Đánh Giá Tự Động (Perplexity, Accuracy, Latency) & Server API Cục Bộ): Xây bộ benchmark hồi quy tự động và đóng gói API tương thích chuẩn OpenAI (`/v1/chat/completions`) t
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hồ sơ hoàn chỉnh `MODEL_CARD.md` + bộ mã nguồn tái lập 100% từ con số 0 đến AI tự tạo chạy offline
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hồ sơ hoàn chỉnh `MODEL_CARD.md` + bộ mã nguồn tái lập 100% từ con số 0 đến AI tự tạo chạy offline; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết Model Card minh bạch (dữ liệu, giới hạn, rủi ro, điểm benchmark) và đóng gói hoàn chỉ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 2 — Ngày 14/14: Đóng Gói Model Card, Tài Liệu Tái Lập (Reproducibility) & Tổng Kết Khóa 2
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết Model Card minh bạch (dữ liệu, giới hạn, rủi ro, điểm benchmark) và đóng gói hoàn chỉnh dự án `VietMiniLLM`.
- Bài 2: Triển khai & kiểm chứng Hồ sơ hoàn chỉnh `MODEL_CARD.md` + bộ mã nguồn tái lập 100% từ con số 0 đến AI tự tạo chạy offline
- Sản phẩm đầu ra kiểm chứng: Hồ sơ hoàn chỉnh `MODEL_CARD.md` + bộ mã nguồn tái lập 100% từ con số 0 đến AI tự tạo chạy offline

**Tags:** #k2_ai_llm_scratch #day186 #capstone #model_card #reproducibility

---
