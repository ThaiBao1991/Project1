# Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech

> **Mã khóa:** `k9_modern_2026_agents_fintech` · **Tổng số ngày:** 76 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library, k3_web_distributed
> **Mục tiêu:** Làm chủ 4 mảng kỹ thuật Python doanh nghiệp nóng nhất 2026: Tác tử kiểu tĩnh PydanticAI + biên dịch prompt toán học DSPy + giao thức FastMCP đa máy chủ + chuẩn giám sát OpenTelemetry GenAI; hệ thống quy trình bền vững chịu lỗi Temporal.io; kiến trúc Web/AI Dashboard thuần Python thế hệ mới (Streamlit Fragments, Gradio Queue, NiceGUI Telemetry, Reflex, FastHTML+HTMX); và kỹ thuật sổ cái kế toán kép bất biến, VietQR EMVCo, đối soát 3 chiều cùng xuất báo cáo Excel/PDF ký số mật mã pyHanko.

> **Lưu ý phần cứng / môi trường:** 100% bài học chạy mượt trên máy tính cá nhân thông thường (RAM 8–16GB); các bài PydanticAI/DSPy và Temporal.io đều tích hợp sẵn TestModel/WorkflowEnvironment cục bộ không cần GPU hay dịch vụ trả phí. | Các bài Sổ cái kế toán, Hóa đơn điện tử và Chữ ký số sử dụng chuẩn mực tham chiếu hiện hành (TT200, Nghị định 70/2025/NĐ-CP, IFRS 2025–2026) cùng chứng thư X.509 tự ký phục vụ học tập kỹ thuật phần mềm.

# Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026

## Day 1 — `PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền kết nối CSDL/HTTP qua `RunContext` đạt 0 lỗi mypy.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: `PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry` (Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm phản hồi lỗi cụ thể để mô hìn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `support_triage_agent.py` phân loại yêu cầu khách hàng có bơm kho dữ liệu giả lập qua `RunContext`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `support_triage_agent.py` phân loại yêu cầu khách hàng có bơm kho dữ liệu giả lập qua `RunContext`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền kết nối CSDL/HTTP qua `RunContext` đạt 0 lỗi mypy.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `support_triage_agent.py` phân loại yêu cầu khách hàng có bơm kho dữ liệu giả lập qua `RunContext`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `support_triage_agent.py` phân loại yêu cầu khách hàng có bơm kho dữ liệu giả lập qua `RunContext`

**Tags:** #k9_modern_2026_agents_fintech #day1 #pydantic_ai #run_context #typed_agent

---

## Day 2 — `PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm phản hồi lỗi cụ thể để mô hình tự hiệu chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh): Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền kết nối C
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động (Ẩn/hiện công cụ theo quyền hạn phiên làm việc bằng hàm `prepare`, chặn lệnh nhạy cảm chờ xác nhận trước khi thực thi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `live_contract_extractor.py` trích xuất điều khoản hợp đồng dạng streaming kèm vòng tự sửa lỗi định dạng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `live_contract_extractor.py` trích xuất điều khoản hợp đồng dạng streaming kèm vòng tự sửa lỗi định dạng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm phản hồi lỗi cụ thể để mô hình tự hiệu chỉnh.
- Bài 2: Triển khai & kiểm chứng Module `live_contract_extractor.py` trích xuất điều khoản hợp đồng dạng streaming kèm vòng tự sửa lỗi định dạng
- Sản phẩm đầu ra kiểm chứng: Module `live_contract_extractor.py` trích xuất điều khoản hợp đồng dạng streaming kèm vòng tự sửa lỗi định dạng

**Tags:** #k9_modern_2026_agents_fintech #day2 #streaming_validation #model_retry #structured_output

---

## Day 3 — Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ẩn/hiện công cụ theo quyền hạn phiên làm việc bằng hàm `prepare`, chặn lệnh nhạy cảm chờ xác nhận trước khi thực thi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh): Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền kết nối C; Day 2 (`PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`): Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm phản hồi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Đồ Thị Trạng Thái Kiểu Tĩnh Với `pydantic-graph`: `BaseNode`, Liên Kết Cạnh & Lưu Vết Phiên (Biểu diễn quy trình suy luận nhiều bước bằng các lớp `BaseNode` có kiểu trả về định danh bước kế tiếp và chụp ảnh trạng )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tác tử `privileged_ops_agent.py` phân tầng quyền đọc/ghi và yêu cầu chữ ký phê duyệt cho thao tác hoàn tiền
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tác tử `privileged_ops_agent.py` phân tầng quyền đọc/ghi và yêu cầu chữ ký phê duyệt cho thao tác hoàn tiền; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ẩn/hiện công cụ theo quyền hạn phiên làm việc bằng hàm `prepare`, chặn lệnh nhạy cảm chờ x
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ẩn/hiện công cụ theo quyền hạn phiên làm việc bằng hàm `prepare`, chặn lệnh nhạy cảm chờ xác nhận trước khi thực thi.
- Bài 2: Triển khai & kiểm chứng Tác tử `privileged_ops_agent.py` phân tầng quyền đọc/ghi và yêu cầu chữ ký phê duyệt cho thao tác hoàn tiền
- Sản phẩm đầu ra kiểm chứng: Tác tử `privileged_ops_agent.py` phân tầng quyền đọc/ghi và yêu cầu chữ ký phê duyệt cho thao tác hoàn tiền

**Tags:** #k9_modern_2026_agents_fintech #day3 #dynamic_tools #tool_approval #pydantic_ai_hooks

---

## Day 4 — Đồ Thị Trạng Thái Kiểu Tĩnh Với `pydantic-graph`: `BaseNode`, Liên Kết Cạnh & Lưu Vết Phiên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biểu diễn quy trình suy luận nhiều bước bằng các lớp `BaseNode` có kiểu trả về định danh bước kế tiếp và chụp ảnh trạng thái JSON bền vững.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh): Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền kết nối C; Day 2 (`PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`): Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm phản hồi ; Day 3 (Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động): Ẩn/hiện công cụ theo quyền hạn phiên làm việc bằng hàm `prepare`, chặn lệnh nhạy cảm chờ xác nhận tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Kiểm Thử Tác Tử Tất Định Với `TestModel`, `FunctionModel` & Bộ Đánh Giá `pydantic-evals` (Chạy bộ kiểm thử đơn vị siêu nhanh trong CI không tốn chi phí gọi mô hình thật và chấm điểm tập kịch bản chuẩn bằng `Dat)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Quy trình `loan_underwriting_graph.py` thẩm định hồ sơ qua 4 nút trạng thái có lưu/khôi phục phiên giữa chừng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Quy trình `loan_underwriting_graph.py` thẩm định hồ sơ qua 4 nút trạng thái có lưu/khôi phục phiên giữa chừng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biểu diễn quy trình suy luận nhiều bước bằng các lớp `BaseNode` có kiểu trả về định danh b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đồ Thị Trạng Thái Kiểu Tĩnh Với `pydantic-graph`: `BaseNode`, Liên Kết Cạnh & Lưu Vết Phiên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biểu diễn quy trình suy luận nhiều bước bằng các lớp `BaseNode` có kiểu trả về định danh bước kế tiếp và chụp ảnh trạng thái JSON bền vững.
- Bài 2: Triển khai & kiểm chứng Quy trình `loan_underwriting_graph.py` thẩm định hồ sơ qua 4 nút trạng thái có lưu/khôi phục phiên giữa chừng
- Sản phẩm đầu ra kiểm chứng: Quy trình `loan_underwriting_graph.py` thẩm định hồ sơ qua 4 nút trạng thái có lưu/khôi phục phiên giữa chừng

**Tags:** #k9_modern_2026_agents_fintech #day4 #pydantic_graph #typed_fsm #state_persistence

---

## Day 5 — Kiểm Thử Tác Tử Tất Định Với `TestModel`, `FunctionModel` & Bộ Đánh Giá `pydantic-evals`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy bộ kiểm thử đơn vị siêu nhanh trong CI không tốn chi phí gọi mô hình thật và chấm điểm tập kịch bản chuẩn bằng `Dataset`/`Evaluator`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh): Khai báo tác tử gắn kiểu tham số phụ thuộc `DepsT` và đầu ra có cấu trúc `OutputT`, truyền kết nối C; Day 2 (`PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`): Xác thực từng phần đối tượng Pydantic khi luồng token đang chảy về và ném `ModelRetry` kèm phản hồi ; Day 3 (Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động): Ẩn/hiện công cụ theo quyền hạn phiên làm việc bằng hàm `prepare`, chặn lệnh nhạy cảm chờ xác nhận tr; Day 4 (Đồ Thị Trạng Thái Kiểu Tĩnh Với `pydantic-graph`: `BaseNode`, Liên Kết Cạnh & Lưu Vết Phiên): Biểu diễn quy trình suy luận nhiều bước bằng các lớp `BaseNode` có kiểu trả về định danh bước kế tiế
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử `test_triage_agent_evals.py` đạt 100% kiểm tra đường đi công cụ bằng `FunctionModel` và bảng điểm `pydantic-evals`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử `test_triage_agent_evals.py` đạt 100% kiểm tra đường đi công cụ bằng `FunctionModel` và bảng điểm `pydantic-evals`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy bộ kiểm thử đơn vị siêu nhanh trong CI không tốn chi phí gọi mô hình thật và chấm điể
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Tác Tử Tất Định Với `TestModel`, `FunctionModel` & Bộ Đánh Giá `pydantic-evals`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy bộ kiểm thử đơn vị siêu nhanh trong CI không tốn chi phí gọi mô hình thật và chấm điểm tập kịch bản chuẩn bằng `Dataset`/`Evaluator`.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử `test_triage_agent_evals.py` đạt 100% kiểm tra đường đi công cụ bằng `FunctionModel` và bảng điểm `pydantic-evals`
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử `test_triage_agent_evals.py` đạt 100% kiểm tra đường đi công cụ bằng `FunctionModel` và bảng điểm `pydantic-evals`

**Tags:** #k9_modern_2026_agents_fintech #day5 #test_model #function_model #pydantic_evals

---

## Day 6 — Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền mà không phải viết lại chuỗi hướng dẫn tay.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện (Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để mô-đun tự phản hồi và sinh lạ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `dspy_ticket_classifier.py` kết hợp `ChainOfThought` phân tích nguyên nhân sự cố kỹ thuật có cấu trúc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `dspy_ticket_classifier.py` kết hợp `ChainOfThought` phân tích nguyên nhân sự cố kỹ thuật có cấu trúc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền mà không phải viết lại chuỗi hướng dẫn tay.
- Bài 2: Triển khai & kiểm chứng Mô-đun `dspy_ticket_classifier.py` kết hợp `ChainOfThought` phân tích nguyên nhân sự cố kỹ thuật có cấu trúc
- Sản phẩm đầu ra kiểm chứng: Mô-đun `dspy_ticket_classifier.py` kết hợp `ChainOfThought` phân tích nguyên nhân sự cố kỹ thuật có cấu trúc

**Tags:** #k9_modern_2026_agents_fintech #day6 #dspy #dspy_signature #declarative_lm

---

## Day 7 — Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để mô-đun tự phản hồi và sinh lại khi vi phạm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought): Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền mà không 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu (Định nghĩa hàm chấm điểm chuẩn xác trên tập validation và để trình biên dịch tự thu thập chuỗi suy luận mẫu hiệu quả nhấ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình sinh truy vấn `dspy_sql_synthesizer.py` tự kiểm tra lược đồ bảng trên SQLite mẫu trước khi trả kết quả
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình sinh truy vấn `dspy_sql_synthesizer.py` tự kiểm tra lược đồ bảng trên SQLite mẫu trước khi trả kết quả; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để mô-đun tự phản hồi và sinh lại khi vi phạm.
- Bài 2: Triển khai & kiểm chứng Trình sinh truy vấn `dspy_sql_synthesizer.py` tự kiểm tra lược đồ bảng trên SQLite mẫu trước khi trả kết quả
- Sản phẩm đầu ra kiểm chứng: Trình sinh truy vấn `dspy_sql_synthesizer.py` tự kiểm tra lược đồ bảng trên SQLite mẫu trước khi trả kết quả

**Tags:** #k9_modern_2026_agents_fintech #day7 #dspy_assertions #typed_predictor #self_refinement

---

## Day 8 — Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Định nghĩa hàm chấm điểm chuẩn xác trên tập validation và để trình biên dịch tự thu thập chuỗi suy luận mẫu hiệu quả nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought): Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền mà không ; Day 7 (Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện): Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để mô-đun tự
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Tối Ưu Hóa Đa Tầng Với `MIPROv2`: Kết Hợp Đề Xuất Chỉ Thị & Lựa Chọn Ví Dụ Bằng Bayesian Optimization (Đồng tối ưu hóa lời hướng dẫn từng bước và tập few-shot demos cho chương trình đa mô-đun bằng tìm kiếm xác suất TPE.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `dspy_fewshot_compiler.py` biên dịch và lưu gói trọng số prompt JSON giúp tăng độ chính xác trích xuất thực thể
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `dspy_fewshot_compiler.py` biên dịch và lưu gói trọng số prompt JSON giúp tăng độ chính xác trích xuất thực thể; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Định nghĩa hàm chấm điểm chuẩn xác trên tập validation và để trình biên dịch tự thu thập c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Định nghĩa hàm chấm điểm chuẩn xác trên tập validation và để trình biên dịch tự thu thập chuỗi suy luận mẫu hiệu quả nhất.
- Bài 2: Triển khai & kiểm chứng Pipeline `dspy_fewshot_compiler.py` biên dịch và lưu gói trọng số prompt JSON giúp tăng độ chính xác trích xuất thực thể
- Sản phẩm đầu ra kiểm chứng: Pipeline `dspy_fewshot_compiler.py` biên dịch và lưu gói trọng số prompt JSON giúp tăng độ chính xác trích xuất thực thể

**Tags:** #k9_modern_2026_agents_fintech #day8 #bootstrap_fewshot #prompt_compiler #dspy_teleprompter

---

## Day 9 — Tối Ưu Hóa Đa Tầng Với `MIPROv2`: Kết Hợp Đề Xuất Chỉ Thị & Lựa Chọn Ví Dụ Bằng Bayesian Optimization
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đồng tối ưu hóa lời hướng dẫn từng bước và tập few-shot demos cho chương trình đa mô-đun bằng tìm kiếm xác suất TPE.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought): Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền mà không ; Day 7 (Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện): Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để mô-đun tự; Day 8 (Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu): Định nghĩa hàm chấm điểm chuẩn xác trên tập validation và để trình biên dịch tự thu thập chuỗi suy l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Ôn Tập Tích Lũy Giữa Chương: Đối Chiếu `PydanticAI` Type-Safe Agents & Biên Dịch `DSPy` (Hệ thống hóa khi nào dùng `PydanticAI` điều phối tác vụ định kiểu và khi nào dùng `DSPy` tối ưu hóa toán học chất lượng )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản `miprov2_fin_qa_tuning.py` tối ưu hóa hệ hỏi đáp báo cáo tài chính 2 chặng và so sánh điểm trước/sau biên dịch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản `miprov2_fin_qa_tuning.py` tối ưu hóa hệ hỏi đáp báo cáo tài chính 2 chặng và so sánh điểm trước/sau biên dịch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đồng tối ưu hóa lời hướng dẫn từng bước và tập few-shot demos cho chương trình đa mô-đun b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tối Ưu Hóa Đa Tầng Với `MIPROv2`: Kết Hợp Đề Xuất Chỉ Thị & Lựa Chọn Ví Dụ Bằng Bayesian Optimization
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đồng tối ưu hóa lời hướng dẫn từng bước và tập few-shot demos cho chương trình đa mô-đun bằng tìm kiếm xác suất TPE.
- Bài 2: Triển khai & kiểm chứng Kịch bản `miprov2_fin_qa_tuning.py` tối ưu hóa hệ hỏi đáp báo cáo tài chính 2 chặng và so sánh điểm trước/sau biên dịch
- Sản phẩm đầu ra kiểm chứng: Kịch bản `miprov2_fin_qa_tuning.py` tối ưu hóa hệ hỏi đáp báo cáo tài chính 2 chặng và so sánh điểm trước/sau biên dịch

**Tags:** #k9_modern_2026_agents_fintech #day9 #miprov2 #bayesian_prompt_opt #dspy_program

---

## Day 10 — Ôn Tập Tích Lũy Giữa Chương: Đối Chiếu `PydanticAI` Type-Safe Agents & Biên Dịch `DSPy`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa khi nào dùng `PydanticAI` điều phối tác vụ định kiểu và khi nào dùng `DSPy` tối ưu hóa toán học chất lượng suy luận.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought): Tách biệt đặc tả nhiệm vụ (Signature) khỏi chiến lược suy luận (Module) để đổi mô hình nền mà không ; Day 7 (Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện): Áp đặt bất biến nghiệp vụ lên kết quả sinh ra (cú pháp hợp lệ, độ dài, trường bắt buộc) để mô-đun tự; Day 8 (Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu): Định nghĩa hàm chấm điểm chuẩn xác trên tập validation và để trình biên dịch tự thu thập chuỗi suy l; Day 9 (Tối Ưu Hóa Đa Tầng Với `MIPROv2`: Kết Hợp Đề Xuất Chỉ Thị & Lựa Chọn Ví Dụ Bằng Bayesian Optimization): Đồng tối ưu hóa lời hướng dẫn từng bước và tập few-shot demos cho chương trình đa mô-đun bằng tìm ki
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ kết hợp `DSPy` bên trong công cụ `PydanticAI` + bộ 15 câu hỏi tình huống thực tế kèm lời giải chi tiết
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ kết hợp `DSPy` bên trong công cụ `PydanticAI` + bộ 15 câu hỏi tình huống thực tế kèm lời giải chi tiết; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa khi nào dùng `PydanticAI` điều phối tác vụ định kiểu và khi nào dùng `DSPy` t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Giữa Chương: Đối Chiếu `PydanticAI` Type-Safe Agents & Biên Dịch `DSPy`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa khi nào dùng `PydanticAI` điều phối tác vụ định kiểu và khi nào dùng `DSPy` tối ưu hóa toán học chất lượng suy luận.
- Bài 2: Triển khai & kiểm chứng Sơ đồ kết hợp `DSPy` bên trong công cụ `PydanticAI` + bộ 15 câu hỏi tình huống thực tế kèm lời giải chi tiết
- Sản phẩm đầu ra kiểm chứng: Sơ đồ kết hợp `DSPy` bên trong công cụ `PydanticAI` + bộ 15 câu hỏi tình huống thực tế kèm lời giải chi tiết

**Tags:** #k9_modern_2026_agents_fintech #day10 #review #pydantic_ai #dspy

---

## Day 11 — Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log rác làm hỏng khung JSON-RPC 2.0.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1 (Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id` và kiểm tra phạm vi quyền tr)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ `erp_schema_fastmcp_stdio.py` cung cấp Resource lược đồ và Tool truy vấn chỉ đọc kèm ghi nhật ký sang `stderr`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Máy chủ `erp_schema_fastmcp_stdio.py` cung cấp Resource lược đồ và Tool truy vấn chỉ đọc kèm ghi nhật ký sang `stderr`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log r
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log rác làm hỏng khung JSON-RPC 2.0.
- Bài 2: Triển khai & kiểm chứng Máy chủ `erp_schema_fastmcp_stdio.py` cung cấp Resource lược đồ và Tool truy vấn chỉ đọc kèm ghi nhật ký sang `stderr`
- Sản phẩm đầu ra kiểm chứng: Máy chủ `erp_schema_fastmcp_stdio.py` cung cấp Resource lược đồ và Tool truy vấn chỉ đọc kèm ghi nhật ký sang `stderr`

**Tags:** #k9_modern_2026_agents_fintech #day11 #fastmcp #jsonrpc_stdio #mcp_lifespan

---

## Day 12 — Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id` và kiểm tra phạm vi quyền truy cập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác): Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log rác làm hỏn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ (Cho phép máy chủ MCP yêu cầu trình khách thu thập thông tin bổ sung có cấu trúc từ người dùng và giới hạn phạm vi tệp th)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng `remote_mcp_http_gateway.py` chạy trên nền ASGI có xác thực phạm vi token và kiểm thử kết nối lại phiên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cổng `remote_mcp_http_gateway.py` chạy trên nền ASGI có xác thực phạm vi token và kiểm thử kết nối lại phiên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id` và kiểm tra phạm vi quyền truy cập.
- Bài 2: Triển khai & kiểm chứng Cổng `remote_mcp_http_gateway.py` chạy trên nền ASGI có xác thực phạm vi token và kiểm thử kết nối lại phiên
- Sản phẩm đầu ra kiểm chứng: Cổng `remote_mcp_http_gateway.py` chạy trên nền ASGI có xác thực phạm vi token và kiểm thử kết nối lại phiên

**Tags:** #k9_modern_2026_agents_fintech #day12 #streamable_http #mcp_oauth #mcp_session

---

## Day 13 — Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép máy chủ MCP yêu cầu trình khách thu thập thông tin bổ sung có cấu trúc từ người dùng và giới hạn phạm vi tệp theo `Roots`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác): Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log rác làm hỏn; Day 12 (Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1): Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id` và kiểm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Xây Dựng `MCP Host Client` Đa Máy Chủ Với `AsyncExitStack`, Phân Vùng Tên Công Cụ & Chính Sách Quyền (Kết nối đồng thời nhiều máy chủ MCP độc lập, gắn tiền tố chống đụng độ tên công cụ và áp thời gian chờ riêng từng máy ch)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ `interactive_audit_mcp.py` phát thông báo tiến độ từng phần trăm và xác thực ranh giới thư mục `Roots`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Máy chủ `interactive_audit_mcp.py` phát thông báo tiến độ từng phần trăm và xác thực ranh giới thư mục `Roots`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép máy chủ MCP yêu cầu trình khách thu thập thông tin bổ sung có cấu trúc từ người d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép máy chủ MCP yêu cầu trình khách thu thập thông tin bổ sung có cấu trúc từ người dùng và giới hạn phạm vi tệp theo `Roots`.
- Bài 2: Triển khai & kiểm chứng Máy chủ `interactive_audit_mcp.py` phát thông báo tiến độ từng phần trăm và xác thực ranh giới thư mục `Roots`
- Sản phẩm đầu ra kiểm chứng: Máy chủ `interactive_audit_mcp.py` phát thông báo tiến độ từng phần trăm và xác thực ranh giới thư mục `Roots`

**Tags:** #k9_modern_2026_agents_fintech #day13 #mcp_sampling #mcp_elicitation #mcp_roots

---

## Day 14 — Xây Dựng `MCP Host Client` Đa Máy Chủ Với `AsyncExitStack`, Phân Vùng Tên Công Cụ & Chính Sách Quyền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối đồng thời nhiều máy chủ MCP độc lập, gắn tiền tố chống đụng độ tên công cụ và áp thời gian chờ riêng từng máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác): Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log rác làm hỏn; Day 12 (Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1): Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id` và kiểm ; Day 13 (Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ): Cho phép máy chủ MCP yêu cầu trình khách thu thập thông tin bổ sung có cấu trúc từ người dùng và giớ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Phòng Thủ Giao Thức MCP: Chống Giả Mạo Mô Tả Công Cụ (`Tool Poisoning`), Ràng Buộc Schema & Fuzz Test (Kiểm tra chữ ký băm danh mục công cụ tránh thay đổi ngầm, giới hạn kích thước phản hồi và lọc dữ liệu nhạy cảm trả về mô)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ điều phối `federated_mcp_orchestrator.py` quản lý đồng thời 3 máy chủ MCP con an toàn tài nguyên bằng `AsyncExitStack`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ điều phối `federated_mcp_orchestrator.py` quản lý đồng thời 3 máy chủ MCP con an toàn tài nguyên bằng `AsyncExitStack`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối đồng thời nhiều máy chủ MCP độc lập, gắn tiền tố chống đụng độ tên công cụ và áp t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xây Dựng `MCP Host Client` Đa Máy Chủ Với `AsyncExitStack`, Phân Vùng Tên Công Cụ & Chính Sách Quyền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối đồng thời nhiều máy chủ MCP độc lập, gắn tiền tố chống đụng độ tên công cụ và áp thời gian chờ riêng từng máy chủ.
- Bài 2: Triển khai & kiểm chứng Bộ điều phối `federated_mcp_orchestrator.py` quản lý đồng thời 3 máy chủ MCP con an toàn tài nguyên bằng `AsyncExitStack`
- Sản phẩm đầu ra kiểm chứng: Bộ điều phối `federated_mcp_orchestrator.py` quản lý đồng thời 3 máy chủ MCP con an toàn tài nguyên bằng `AsyncExitStack`

**Tags:** #k9_modern_2026_agents_fintech #day14 #mcp_host_client #async_exit_stack #tool_namespacing

---

## Day 15 — Phòng Thủ Giao Thức MCP: Chống Giả Mạo Mô Tả Công Cụ (`Tool Poisoning`), Ràng Buộc Schema & Fuzz Test
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm tra chữ ký băm danh mục công cụ tránh thay đổi ngầm, giới hạn kích thước phản hồi và lọc dữ liệu nhạy cảm trả về mô hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác): Quản lý vòng đời kết nối CSDL trong `lifespan`, bảo vệ tuyệt đối luồng `stdout` khỏi log rác làm hỏn; Day 12 (Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1): Triển khai máy chủ MCP từ xa hỗ trợ luồng phản hồi phân mảnh, gắn mã phiên `Mcp-Session-Id` và kiểm ; Day 13 (Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ): Cho phép máy chủ MCP yêu cầu trình khách thu thập thông tin bổ sung có cấu trúc từ người dùng và giớ; Day 14 (Xây Dựng `MCP Host Client` Đa Máy Chủ Với `AsyncExitStack`, Phân Vùng Tên Công Cụ & Chính Sách Quyền): Kết nối đồng thời nhiều máy chủ MCP độc lập, gắn tiền tố chống đụng độ tên công cụ và áp thời gian c
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm định `test_mcp_security_guard.py` quét mô tả công cụ bất thường và fuzzing gói tin JSON-RPC biên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm định `test_mcp_security_guard.py` quét mô tả công cụ bất thường và fuzzing gói tin JSON-RPC biên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kiểm tra chữ ký băm danh mục công cụ tránh thay đổi ngầm, giới hạn kích thước phản hồi và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phòng Thủ Giao Thức MCP: Chống Giả Mạo Mô Tả Công Cụ (`Tool Poisoning`), Ràng Buộc Schema & Fuzz Test
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra chữ ký băm danh mục công cụ tránh thay đổi ngầm, giới hạn kích thước phản hồi và lọc dữ liệu nhạy cảm trả về mô hình.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm định `test_mcp_security_guard.py` quét mô tả công cụ bất thường và fuzzing gói tin JSON-RPC biên
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm định `test_mcp_security_guard.py` quét mô tả công cụ bất thường và fuzzing gói tin JSON-RPC biên

**Tags:** #k9_modern_2026_agents_fintech #day15 #mcp_security #tool_pinning #protocol_fuzzing

---

## Day 16 — Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name` và biểu đồ phân phối độ trễ từng công cụ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP (Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang bộ thu thập tập trung.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `otel_genai_instrumentor.py` tự động tạo cây Span cha-con cho chuỗi Agent → MCP Tool → Mô hình ngôn ngữ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `otel_genai_instrumentor.py` tự động tạo cây Span cha-con cho chuỗi Agent → MCP Tool → Mô hình ngôn ngữ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name` và biểu đồ phân phối độ trễ từng công cụ.
- Bài 2: Triển khai & kiểm chứng Thư viện `otel_genai_instrumentor.py` tự động tạo cây Span cha-con cho chuỗi Agent → MCP Tool → Mô hình ngôn ngữ
- Sản phẩm đầu ra kiểm chứng: Thư viện `otel_genai_instrumentor.py` tự động tạo cây Span cha-con cho chuỗi Agent → MCP Tool → Mô hình ngôn ngữ

**Tags:** #k9_modern_2026_agents_fintech #day16 #otel_genai #semantic_conventions #genai_metrics

---

## Day 17 — Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang bộ thu thập tập trung.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)): Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name` và biểu đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt (Tính chi phí chính xác theo bảng giá từng mô hình (input/cached/output tokens) và chặn vượt trần ngân sách ngày/tháng tứ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ lọc `pii_redacting_span_processor.py` làm sạch thuộc tính sự kiện GenAI và xuất chuẩn OTLP JSON kiểm chứng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ lọc `pii_redacting_span_processor.py` làm sạch thuộc tính sự kiện GenAI và xuất chuẩn OTLP JSON kiểm chứng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang bộ thu thập tập trung.
- Bài 2: Triển khai & kiểm chứng Bộ lọc `pii_redacting_span_processor.py` làm sạch thuộc tính sự kiện GenAI và xuất chuẩn OTLP JSON kiểm chứng
- Sản phẩm đầu ra kiểm chứng: Bộ lọc `pii_redacting_span_processor.py` làm sạch thuộc tính sự kiện GenAI và xuất chuẩn OTLP JSON kiểm chứng

**Tags:** #k9_modern_2026_agents_fintech #day17 #pii_redaction #span_processor #otlp_exporter

---

## Day 18 — Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính chi phí chính xác theo bảng giá từng mô hình (input/cached/output tokens) và chặn vượt trần ngân sách ngày/tháng tức thì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)): Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name` và biểu đ; Day 17 (Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP): Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang bộ thu th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Quản Trị Độ Trễ Chuẩn SLA: Timeout Theo Từng Pha, `Hedged Requests` & Hạ Bậc Mô Hình Tự Động (Giảm mạnh độ trễ đuôi p99 bằng cách chuyển sang mô hình dự phòng khi quá hạn token đầu tiên và bảo toàn định dạng trả về)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `tenant_token_cost_governor.py` kiểm soát hạn ngạch đồng thời bằng thao tác nguyên tử và phát cảnh báo ngưỡng 80%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `tenant_token_cost_governor.py` kiểm soát hạn ngạch đồng thời bằng thao tác nguyên tử và phát cảnh báo ngưỡng 80%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính chi phí chính xác theo bảng giá từng mô hình (input/cached/output tokens) và chặn vượ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính chi phí chính xác theo bảng giá từng mô hình (input/cached/output tokens) và chặn vượt trần ngân sách ngày/tháng tức thì.
- Bài 2: Triển khai & kiểm chứng Mô-đun `tenant_token_cost_governor.py` kiểm soát hạn ngạch đồng thời bằng thao tác nguyên tử và phát cảnh báo ngưỡng 80%
- Sản phẩm đầu ra kiểm chứng: Mô-đun `tenant_token_cost_governor.py` kiểm soát hạn ngạch đồng thời bằng thao tác nguyên tử và phát cảnh báo ngưỡng 80%

**Tags:** #k9_modern_2026_agents_fintech #day18 #token_cost_ledger #ai_finops #quota_governor

---

## Day 19 — Quản Trị Độ Trễ Chuẩn SLA: Timeout Theo Từng Pha, `Hedged Requests` & Hạ Bậc Mô Hình Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giảm mạnh độ trễ đuôi p99 bằng cách chuyển sang mô hình dự phòng khi quá hạn token đầu tiên và bảo toàn định dạng trả về.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)): Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name` và biểu đ; Day 17 (Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP): Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang bộ thu th; Day 18 (Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt): Tính chi phí chính xác theo bảng giá từng mô hình (input/cached/output tokens) và chặn vượt trần ngâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Ôn Tập Tích Lũy Chương 1: Kiến Trúc Tác Tử Doanh Nghiệp (`PydanticAI` + `DSPy` + `FastMCP` + `OTel`) (Tổng hợp toàn bộ chuỗi xây dựng, tối ưu hóa, kết nối công cụ chuẩn hóa và giám sát chi phí hệ thống tác tử AI năm 2026.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng điều phối `sla_hedged_llm_gateway.py` giữ vững cam kết độ trễ p95 dưới tải chập chờn kèm bộ test mô phỏng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cổng điều phối `sla_hedged_llm_gateway.py` giữ vững cam kết độ trễ p95 dưới tải chập chờn kèm bộ test mô phỏng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giảm mạnh độ trễ đuôi p99 bằng cách chuyển sang mô hình dự phòng khi quá hạn token đầu tiê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Trị Độ Trễ Chuẩn SLA: Timeout Theo Từng Pha, `Hedged Requests` & Hạ Bậc Mô Hình Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm mạnh độ trễ đuôi p99 bằng cách chuyển sang mô hình dự phòng khi quá hạn token đầu tiên và bảo toàn định dạng trả về.
- Bài 2: Triển khai & kiểm chứng Cổng điều phối `sla_hedged_llm_gateway.py` giữ vững cam kết độ trễ p95 dưới tải chập chờn kèm bộ test mô phỏng
- Sản phẩm đầu ra kiểm chứng: Cổng điều phối `sla_hedged_llm_gateway.py` giữ vững cam kết độ trễ p95 dưới tải chập chờn kèm bộ test mô phỏng

**Tags:** #k9_modern_2026_agents_fintech #day19 #tail_latency #hedged_requests #tier_fallback

---

## Day 20 — Ôn Tập Tích Lũy Chương 1: Kiến Trúc Tác Tử Doanh Nghiệp (`PydanticAI` + `DSPy` + `FastMCP` + `OTel`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 | Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp toàn bộ chuỗi xây dựng, tối ưu hóa, kết nối công cụ chuẩn hóa và giám sát chi phí hệ thống tác tử AI năm 2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)): Gắn thuộc tính chuẩn `gen_ai.system`, `gen_ai.usage.input_tokens`, `gen_ai.operation.name` và biểu đ; Day 17 (Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP): Che tự động số thẻ, căn cước, email và khóa bí mật ngay trên luồng Span trước khi đẩy sang bộ thu th; Day 18 (Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt): Tính chi phí chính xác theo bảng giá từng mô hình (input/cached/output tokens) và chặn vượt trần ngâ; Day 19 (Quản Trị Độ Trễ Chuẩn SLA: Timeout Theo Từng Pha, `Hedged Requests` & Hạ Bậc Mô Hình Tự Động): Giảm mạnh độ trễ đuôi p99 bằng cách chuyển sang mô hình dự phòng khi quá hạn token đầu tiên và bảo t
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản thiết kế tham chiếu hệ thống Agent doanh nghiệp + bộ 15 câu hỏi rà soát lỗi vận hành kèm đáp án
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản thiết kế tham chiếu hệ thống Agent doanh nghiệp + bộ 15 câu hỏi rà soát lỗi vận hành kèm đáp án; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp toàn bộ chuỗi xây dựng, tối ưu hóa, kết nối công cụ chuẩn hóa và giám sát chi phí
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiến Trúc Tác Tử Doanh Nghiệp (`PydanticAI` + `DSPy` + `FastMCP` + `OTel`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp toàn bộ chuỗi xây dựng, tối ưu hóa, kết nối công cụ chuẩn hóa và giám sát chi phí hệ thống tác tử AI năm 2026.
- Bài 2: Triển khai & kiểm chứng Bản thiết kế tham chiếu hệ thống Agent doanh nghiệp + bộ 15 câu hỏi rà soát lỗi vận hành kèm đáp án
- Sản phẩm đầu ra kiểm chứng: Bản thiết kế tham chiếu hệ thống Agent doanh nghiệp + bộ 15 câu hỏi rà soát lỗi vận hành kèm đáp án

**Tags:** #k9_modern_2026_agents_fintech #day20 #review #fastmcp #otel_genai #ai_finops

---

# Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK

## Day 21 — Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp vụ không cần mở cổng nhận kết nối vào.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn (Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay và cách cấu hình sandbox chuẩn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `temporal_onboarding_hello.py` khởi chạy Workflow + Activity đầu tiên trên môi trường kiểm thử cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `temporal_onboarding_hello.py` khởi chạy Workflow + Activity đầu tiên trên môi trường kiểm thử cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp vụ không cần mở cổng nhận kết nối vào.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `temporal_onboarding_hello.py` khởi chạy Workflow + Activity đầu tiên trên môi trường kiểm thử cục bộ
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `temporal_onboarding_hello.py` khởi chạy Workflow + Activity đầu tiên trên môi trường kiểm thử cục bộ

**Tags:** #k9_modern_2026_agents_fintech #day21 #temporal_io #durable_execution #event_history

---

## Day 22 — Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay và cách cấu hình sandbox chuẩn mực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling): Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp vụ không 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter (Đặt toàn bộ lời gọi mạng/CSDL vào Activity có gắn mã idempotency dựa trên `workflow_id + activity_id` và tuần tự hóa kiể)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `deterministic_loan_wf.py` tuân thủ tuyệt đối sandbox Temporal và vượt qua bài kiểm tra phát lại lịch sử
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `deterministic_loan_wf.py` tuân thủ tuyệt đối sandbox Temporal và vượt qua bài kiểm tra phát lại lịch sử; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay và cách cấu hình sandbox chuẩn mực.
- Bài 2: Triển khai & kiểm chứng Mô-đun `deterministic_loan_wf.py` tuân thủ tuyệt đối sandbox Temporal và vượt qua bài kiểm tra phát lại lịch sử
- Sản phẩm đầu ra kiểm chứng: Mô-đun `deterministic_loan_wf.py` tuân thủ tuyệt đối sandbox Temporal và vượt qua bài kiểm tra phát lại lịch sử

**Tags:** #k9_modern_2026_agents_fintech #day22 #workflow_determinism #temporal_sandbox #replay_safety

---

## Day 23 — Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đặt toàn bộ lời gọi mạng/CSDL vào Activity có gắn mã idempotency dựa trên `workflow_id + activity_id` và tuần tự hóa kiểu tĩnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling): Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp vụ không ; Day 22 (Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn): Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay và cách cấ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ma Trận 4 Loại Timeout (`StartToClose`, `ScheduleToClose`, `ScheduleToStart`, `Heartbeat`) & RetryPolicy (Cấu hình thời gian chờ và chính sách thử lại lũy tiến chuẩn xác; đánh dấu lỗi nghiệp vụ `non_retryable_error_types` để d)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ Activity `payment_gateway_activities.py` dùng `pydantic_data_converter` đảm bảo an toàn khi thực thi lặp lại
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ Activity `payment_gateway_activities.py` dùng `pydantic_data_converter` đảm bảo an toàn khi thực thi lặp lại; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đặt toàn bộ lời gọi mạng/CSDL vào Activity có gắn mã idempotency dựa trên `workflow_id + a
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt toàn bộ lời gọi mạng/CSDL vào Activity có gắn mã idempotency dựa trên `workflow_id + activity_id` và tuần tự hóa kiểu tĩnh.
- Bài 2: Triển khai & kiểm chứng Bộ Activity `payment_gateway_activities.py` dùng `pydantic_data_converter` đảm bảo an toàn khi thực thi lặp lại
- Sản phẩm đầu ra kiểm chứng: Bộ Activity `payment_gateway_activities.py` dùng `pydantic_data_converter` đảm bảo an toàn khi thực thi lặp lại

**Tags:** #k9_modern_2026_agents_fintech #day23 #temporal_activities #pydantic_converter #idempotent_activity

---

## Day 24 — Ma Trận 4 Loại Timeout (`StartToClose`, `ScheduleToClose`, `ScheduleToStart`, `Heartbeat`) & RetryPolicy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cấu hình thời gian chờ và chính sách thử lại lũy tiến chuẩn xác; đánh dấu lỗi nghiệp vụ `non_retryable_error_types` để dừng ngay.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling): Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp vụ không ; Day 22 (Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn): Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay và cách cấ; Day 23 (Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter): Đặt toàn bộ lời gọi mạng/CSDL vào Activity có gắn mã idempotency dựa trên `workflow_id + activity_id
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Tác Vụ Nặng Dài Hạn Với `activity.heartbeat()` & Tiếp Tục Từ Điểm Dừng (`heartbeat_details`) (Phát nhịp tim định kỳ kèm con trỏ vị trí đang xử lý để nếu Worker bị tắt đột ngột, Worker khác nối tiếp ngay từ dòng dở )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phòng lab `temporal_timeout_matrix.py` kiểm chứng hành vi từng loại timeout và phân loại lỗi tạm thời vs lỗi vĩnh viễn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Phòng lab `temporal_timeout_matrix.py` kiểm chứng hành vi từng loại timeout và phân loại lỗi tạm thời vs lỗi vĩnh viễn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cấu hình thời gian chờ và chính sách thử lại lũy tiến chuẩn xác; đánh dấu lỗi nghiệp vụ `n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ma Trận 4 Loại Timeout (`StartToClose`, `ScheduleToClose`, `ScheduleToStart`, `Heartbeat`) & RetryPolicy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình thời gian chờ và chính sách thử lại lũy tiến chuẩn xác
- Bài 2: đánh dấu lỗi nghiệp vụ `non_retryable_error_types` để dừng ngay.
- Sản phẩm đầu ra kiểm chứng: Phòng lab `temporal_timeout_matrix.py` kiểm chứng hành vi từng loại timeout và phân loại lỗi tạm thời vs lỗi vĩnh viễn

**Tags:** #k9_modern_2026_agents_fintech #day24 #start_to_close #temporal_retry #non_retryable

---

## Day 25 — Tác Vụ Nặng Dài Hạn Với `activity.heartbeat()` & Tiếp Tục Từ Điểm Dừng (`heartbeat_details`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phát nhịp tim định kỳ kèm con trỏ vị trí đang xử lý để nếu Worker bị tắt đột ngột, Worker khác nối tiếp ngay từ dòng dở dang.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling): Phân biệt vai trò Temporal Server ghi nhật ký sự kiện với Python Worker thực thi mã nghiệp vụ không ; Day 22 (Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn): Hiểu vì sao gọi `datetime.now()`, `random` hay I/O trực tiếp trong Workflow gây vỡ Replay và cách cấ; Day 23 (Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter): Đặt toàn bộ lời gọi mạng/CSDL vào Activity có gắn mã idempotency dựa trên `workflow_id + activity_id; Day 24 (Ma Trận 4 Loại Timeout (`StartToClose`, `ScheduleToClose`, `ScheduleToStart`, `Heartbeat`) & RetryPolicy): Cấu hình thời gian chờ và chính sách thử lại lũy tiến chuẩn xác; đánh dấu lỗi nghiệp vụ `non_retryab
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Worker `chunked_settlement_activity.py` xử lý lô 50.000 bản ghi có lưu vết heartbeat và phục hồi tức thì sau sự cố
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Worker `chunked_settlement_activity.py` xử lý lô 50.000 bản ghi có lưu vết heartbeat và phục hồi tức thì sau sự cố; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phát nhịp tim định kỳ kèm con trỏ vị trí đang xử lý để nếu Worker bị tắt đột ngột, Worker
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tác Vụ Nặng Dài Hạn Với `activity.heartbeat()` & Tiếp Tục Từ Điểm Dừng (`heartbeat_details`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát nhịp tim định kỳ kèm con trỏ vị trí đang xử lý để nếu Worker bị tắt đột ngột, Worker khác nối tiếp ngay từ dòng dở dang.
- Bài 2: Triển khai & kiểm chứng Worker `chunked_settlement_activity.py` xử lý lô 50.000 bản ghi có lưu vết heartbeat và phục hồi tức thì sau sự cố
- Sản phẩm đầu ra kiểm chứng: Worker `chunked_settlement_activity.py` xử lý lô 50.000 bản ghi có lưu vết heartbeat và phục hồi tức thì sau sự cố

**Tags:** #k9_modern_2026_agents_fintech #day25 #activity_heartbeat #checkpoint_resume #long_running_task

---

## Day 26 — Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua tranh tín hiệu đến sớm (`Signal-With-Start`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`) (Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu cầu sai trước khi ghi vào lịch )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Quy trình `kyc_verification_signal_wf.py` chờ hồ sơ bổ sung tối đa 72 giờ với nhắc nhở tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Quy trình `kyc_verification_signal_wf.py` chờ hồ sơ bổ sung tối đa 72 giờ với nhắc nhở tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua tranh tín hiệu đến sớm (`Signal-With-Start`).
- Bài 2: Triển khai & kiểm chứng Quy trình `kyc_verification_signal_wf.py` chờ hồ sơ bổ sung tối đa 72 giờ với nhắc nhở tự động
- Sản phẩm đầu ra kiểm chứng: Quy trình `kyc_verification_signal_wf.py` chờ hồ sơ bổ sung tối đa 72 giờ với nhắc nhở tự động

**Tags:** #k9_modern_2026_agents_fintech #day26 #temporal_signal #wait_condition #signal_with_start

---

## Day 27 — Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu cầu sai trước khi ghi vào lịch sử.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 26 (Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`): Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua tranh tín
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi (Ghi nhận hành động bù trừ sau mỗi bước thành công và tự động chạy hoàn tiền/nhả chỗ có thử lại đến khi hoàn tất nếu bước)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Quy trình `credit_limit_update_wf.py` hỗ trợ truy vấn tiến độ tức thì và cập nhật hạn mức có xác thực nguyên tử
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Quy trình `credit_limit_update_wf.py` hỗ trợ truy vấn tiến độ tức thì và cập nhật hạn mức có xác thực nguyên tử; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu cầu sai trước khi ghi vào lịch sử.
- Bài 2: Triển khai & kiểm chứng Quy trình `credit_limit_update_wf.py` hỗ trợ truy vấn tiến độ tức thì và cập nhật hạn mức có xác thực nguyên tử
- Sản phẩm đầu ra kiểm chứng: Quy trình `credit_limit_update_wf.py` hỗ trợ truy vấn tiến độ tức thì và cập nhật hạn mức có xác thực nguyên tử

**Tags:** #k9_modern_2026_agents_fintech #day27 #temporal_query #temporal_update #update_validator

---

## Day 28 — Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghi nhận hành động bù trừ sau mỗi bước thành công và tự động chạy hoàn tiền/nhả chỗ có thử lại đến khi hoàn tất nếu bước cuối thất bại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 26 (Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`): Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua tranh tín; Day 27 (Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)): Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu cầu sai trư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Quy Trình Phê Duyệt Đa Cấp & Leo Thang Tự Động Bằng `Durable Timers` (`workflow.sleep`) (Xây chuỗi duyệt chi phí Trưởng nhóm → Giám đốc tài chính tự động chuyển cấp nếu quá hạn phản hồi mà không cần bảng cron )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Quy trình `cross_bank_transfer_saga.py` điều phối Trừ ví → Khóa hạn mức → Chuyển liên ngân hàng kèm hoàn tác sạch 100%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Quy trình `cross_bank_transfer_saga.py` điều phối Trừ ví → Khóa hạn mức → Chuyển liên ngân hàng kèm hoàn tác sạch 100%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghi nhận hành động bù trừ sau mỗi bước thành công và tự động chạy hoàn tiền/nhả chỗ có thử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhận hành động bù trừ sau mỗi bước thành công và tự động chạy hoàn tiền/nhả chỗ có thử lại đến khi hoàn tất nếu bước cuối thất bại.
- Bài 2: Triển khai & kiểm chứng Quy trình `cross_bank_transfer_saga.py` điều phối Trừ ví → Khóa hạn mức → Chuyển liên ngân hàng kèm hoàn tác sạch 100%
- Sản phẩm đầu ra kiểm chứng: Quy trình `cross_bank_transfer_saga.py` điều phối Trừ ví → Khóa hạn mức → Chuyển liên ngân hàng kèm hoàn tác sạch 100%

**Tags:** #k9_modern_2026_agents_fintech #day28 #temporal_saga #distributed_compensation #rollback_stack

---

## Day 29 — Quy Trình Phê Duyệt Đa Cấp & Leo Thang Tự Động Bằng `Durable Timers` (`workflow.sleep`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây chuỗi duyệt chi phí Trưởng nhóm → Giám đốc tài chính tự động chuyển cấp nếu quá hạn phản hồi mà không cần bảng cron phụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 26 (Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`): Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua tranh tín; Day 27 (Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)): Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu cầu sai trư; Day 28 (Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi): Ghi nhận hành động bù trừ sau mỗi bước thành công và tự động chạy hoàn tiền/nhả chỗ có thử lại đến k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Ôn Tập Tích Lũy Giữa Chương: Luật Tất Định, Timeout 4 Tầng, `Update` & Mẫu Bù Trừ `Saga` (Rà soát các cạm bẫy khiến Workflow kẹt hoặc lệch trạng thái khi phát lại lịch sử sự kiện qua 15 bài tập thực tế.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `treasury_approval_escalation_wf.py` xử lý uỷ quyền phê duyệt và hết hạn tự động chính xác từng giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `treasury_approval_escalation_wf.py` xử lý uỷ quyền phê duyệt và hết hạn tự động chính xác từng giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây chuỗi duyệt chi phí Trưởng nhóm → Giám đốc tài chính tự động chuyển cấp nếu quá hạn ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Trình Phê Duyệt Đa Cấp & Leo Thang Tự Động Bằng `Durable Timers` (`workflow.sleep`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây chuỗi duyệt chi phí Trưởng nhóm → Giám đốc tài chính tự động chuyển cấp nếu quá hạn phản hồi mà không cần bảng cron phụ.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `treasury_approval_escalation_wf.py` xử lý uỷ quyền phê duyệt và hết hạn tự động chính xác từng giây
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `treasury_approval_escalation_wf.py` xử lý uỷ quyền phê duyệt và hết hạn tự động chính xác từng giây

**Tags:** #k9_modern_2026_agents_fintech #day29 #durable_timers #approval_escalation #human_in_the_loop

---

## Day 30 — Ôn Tập Tích Lũy Giữa Chương: Luật Tất Định, Timeout 4 Tầng, `Update` & Mẫu Bù Trừ `Saga`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Rà soát các cạm bẫy khiến Workflow kẹt hoặc lệch trạng thái khi phát lại lịch sử sự kiện qua 15 bài tập thực tế.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 26 (Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`): Tạm dừng quy trình nhiều ngày chờ phê duyệt hoặc webhook mà không giữ luồng CPU, xử lý đua tranh tín; Day 27 (Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)): Đổi thông số đơn hàng đang chạy một cách an toàn nhờ hàm `@update.validator` từ chối yêu cầu sai trư; Day 28 (Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi): Ghi nhận hành động bù trừ sau mỗi bước thành công và tự động chạy hoàn tiền/nhả chỗ có thử lại đến k; Day 29 (Quy Trình Phê Duyệt Đa Cấp & Leo Thang Tự Động Bằng `Durable Timers` (`workflow.sleep`)): Xây chuỗi duyệt chi phí Trưởng nhóm → Giám đốc tài chính tự động chuyển cấp nếu quá hạn phản hồi mà 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng kiểm thiết kế Workflow bền vững + kiểm thử các nhánh hoàn tác của `cross_bank_transfer_saga.py`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng kiểm thiết kế Workflow bền vững + kiểm thử các nhánh hoàn tác của `cross_bank_transfer_saga.py`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Rà soát các cạm bẫy khiến Workflow kẹt hoặc lệch trạng thái khi phát lại lịch sử sự kiện q
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Giữa Chương: Luật Tất Định, Timeout 4 Tầng, `Update` & Mẫu Bù Trừ `Saga`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát các cạm bẫy khiến Workflow kẹt hoặc lệch trạng thái khi phát lại lịch sử sự kiện qua 15 bài tập thực tế.
- Bài 2: Triển khai & kiểm chứng Bảng kiểm thiết kế Workflow bền vững + kiểm thử các nhánh hoàn tác của `cross_bank_transfer_saga.py`
- Sản phẩm đầu ra kiểm chứng: Bảng kiểm thiết kế Workflow bền vững + kiểm thử các nhánh hoàn tác của `cross_bank_transfer_saga.py`

**Tags:** #k9_modern_2026_agents_fintech #day30 #review #temporal_io #temporal_saga

---

## Day 31 — Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mở Rộng Quy Mô Lớn: `Child Workflows`, `Continue-As-New`, Lịch Chạy & Mã Hóa Đầu-Cuối | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách quy trình cha điều phối hàng nghìn quy trình con theo lô nhỏ, kiểm soát hành vi đóng/tiếp tục độc lập khi quy trình cha kết thúc.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new` (Theo dõi `workflow.info().is_continue_as_new_suggested()` để cuộn sang phiên mới mượt mà mà không làm rơi tín hiệu đang )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `monthly_billing_parent_wf.py` chia lô xử lý cước phí song song có giới hạn độ đồng thời an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `monthly_billing_parent_wf.py` chia lô xử lý cước phí song song có giới hạn độ đồng thời an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách quy trình cha điều phối hàng nghìn quy trình con theo lô nhỏ, kiểm soát hành vi đóng/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách quy trình cha điều phối hàng nghìn quy trình con theo lô nhỏ, kiểm soát hành vi đóng/tiếp tục độc lập khi quy trình cha kết thúc.
- Bài 2: Triển khai & kiểm chứng Hệ thống `monthly_billing_parent_wf.py` chia lô xử lý cước phí song song có giới hạn độ đồng thời an toàn
- Sản phẩm đầu ra kiểm chứng: Hệ thống `monthly_billing_parent_wf.py` chia lô xử lý cước phí song song có giới hạn độ đồng thời an toàn

**Tags:** #k9_modern_2026_agents_fintech #day31 #child_workflow #parent_close_policy #fanout_fanin

---

## Day 32 — Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mở Rộng Quy Mô Lớn: `Child Workflows`, `Continue-As-New`, Lịch Chạy & Mã Hóa Đầu-Cuối | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Theo dõi `workflow.info().is_continue_as_new_suggested()` để cuộn sang phiên mới mượt mà mà không làm rơi tín hiệu đang chờ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song): Tách quy trình cha điều phối hàng nghìn quy trình con theo lô nhỏ, kiểm soát hành vi đóng/tiếp tục đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Lập Lịch Doanh Nghiệp Với `Temporal Schedules` (Overlap Policy, Backfill) & `Search Attributes` (Thay thế cron truyền thống bằng lịch có chính sách chống chồng lấn, chạy bù khoảng nghỉ và gắn thuộc tính tìm kiếm nghiệ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Quy trình `loyalty_wallet_entity_wf.py` tích điểm liên tục qua hàng chục nghìn sự kiện bằng `continue_as_new` an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Quy trình `loyalty_wallet_entity_wf.py` tích điểm liên tục qua hàng chục nghìn sự kiện bằng `continue_as_new` an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Theo dõi `workflow.info().is_continue_as_new_suggested()` để cuộn sang phiên mới mượt mà m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Theo dõi `workflow.info().is_continue_as_new_suggested()` để cuộn sang phiên mới mượt mà mà không làm rơi tín hiệu đang chờ.
- Bài 2: Triển khai & kiểm chứng Quy trình `loyalty_wallet_entity_wf.py` tích điểm liên tục qua hàng chục nghìn sự kiện bằng `continue_as_new` an toàn
- Sản phẩm đầu ra kiểm chứng: Quy trình `loyalty_wallet_entity_wf.py` tích điểm liên tục qua hàng chục nghìn sự kiện bằng `continue_as_new` an toàn

**Tags:** #k9_modern_2026_agents_fintech #day32 #continue_as_new #entity_workflow #history_compaction

---

## Day 33 — Lập Lịch Doanh Nghiệp Với `Temporal Schedules` (Overlap Policy, Backfill) & `Search Attributes`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mở Rộng Quy Mô Lớn: `Child Workflows`, `Continue-As-New`, Lịch Chạy & Mã Hóa Đầu-Cuối | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thay thế cron truyền thống bằng lịch có chính sách chống chồng lấn, chạy bù khoảng nghỉ và gắn thuộc tính tìm kiếm nghiệp vụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song): Tách quy trình cha điều phối hàng nghìn quy trình con theo lô nhỏ, kiểm soát hành vi đóng/tiếp tục đ; Day 32 (Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new`): Theo dõi `workflow.info().is_continue_as_new_suggested()` để cuộn sang phiên mới mượt mà mà không là
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Mã Hóa Đầu-Cuối Dữ Liệu Workflow Với Custom `PayloadCodec` (`AES-256-GCM` & Xoay Khóa) (Mã hóa mọi tham số và kết quả ngay tại Worker phía ứng dụng để cụm máy chủ Temporal chỉ lưu bản mã không thể đọc trộm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình quản lý `settlement_schedule_mgr.py` khai báo lịch chốt sổ hằng đêm và truy vấn lọc Workflow theo mã đối tác
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình quản lý `settlement_schedule_mgr.py` khai báo lịch chốt sổ hằng đêm và truy vấn lọc Workflow theo mã đối tác; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thay thế cron truyền thống bằng lịch có chính sách chống chồng lấn, chạy bù khoảng nghỉ và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Lịch Doanh Nghiệp Với `Temporal Schedules` (Overlap Policy, Backfill) & `Search Attributes`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế cron truyền thống bằng lịch có chính sách chống chồng lấn, chạy bù khoảng nghỉ và gắn thuộc tính tìm kiếm nghiệp vụ.
- Bài 2: Triển khai & kiểm chứng Trình quản lý `settlement_schedule_mgr.py` khai báo lịch chốt sổ hằng đêm và truy vấn lọc Workflow theo mã đối tác
- Sản phẩm đầu ra kiểm chứng: Trình quản lý `settlement_schedule_mgr.py` khai báo lịch chốt sổ hằng đêm và truy vấn lọc Workflow theo mã đối tác

**Tags:** #k9_modern_2026_agents_fintech #day33 #temporal_schedules #search_attributes #overlap_policy

---

## Day 34 — Mã Hóa Đầu-Cuối Dữ Liệu Workflow Với Custom `PayloadCodec` (`AES-256-GCM` & Xoay Khóa)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Mở Rộng Quy Mô Lớn: `Child Workflows`, `Continue-As-New`, Lịch Chạy & Mã Hóa Đầu-Cuối | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mã hóa mọi tham số và kết quả ngay tại Worker phía ứng dụng để cụm máy chủ Temporal chỉ lưu bản mã không thể đọc trộm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song): Tách quy trình cha điều phối hàng nghìn quy trình con theo lô nhỏ, kiểm soát hành vi đóng/tiếp tục đ; Day 32 (Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new`): Theo dõi `workflow.info().is_continue_as_new_suggested()` để cuộn sang phiên mới mượt mà mà không là; Day 33 (Lập Lịch Doanh Nghiệp Với `Temporal Schedules` (Overlap Policy, Backfill) & `Search Attributes`): Thay thế cron truyền thống bằng lịch có chính sách chống chồng lấn, chạy bù khoảng nghỉ và gắn thuộc
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `aead_payload_codec.py` mã hóa trong suốt có gắn phiên bản khóa `key_id` kèm dịch vụ Codec Server cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `aead_payload_codec.py` mã hóa trong suốt có gắn phiên bản khóa `key_id` kèm dịch vụ Codec Server cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mã hóa mọi tham số và kết quả ngay tại Worker phía ứng dụng để cụm máy chủ Temporal chỉ lư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mã Hóa Đầu-Cuối Dữ Liệu Workflow Với Custom `PayloadCodec` (`AES-256-GCM` & Xoay Khóa)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mã hóa mọi tham số và kết quả ngay tại Worker phía ứng dụng để cụm máy chủ Temporal chỉ lưu bản mã không thể đọc trộm.
- Bài 2: Triển khai & kiểm chứng Mô-đun `aead_payload_codec.py` mã hóa trong suốt có gắn phiên bản khóa `key_id` kèm dịch vụ Codec Server cục bộ
- Sản phẩm đầu ra kiểm chứng: Mô-đun `aead_payload_codec.py` mã hóa trong suốt có gắn phiên bản khóa `key_id` kèm dịch vụ Codec Server cục bộ

**Tags:** #k9_modern_2026_agents_fintech #day34 #payload_codec #end_to_end_encryption #key_rotation

---

## Day 35 — Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy trình dọn sạch nhánh cũ an toàn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON (Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương thích ngược bằng cổng CI Repl)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bài thực hành `safe_workflow_evolution.py` nâng cấp quy trình 3 bước lên 4 bước vẫn phát lại xanh 100% lịch sử cũ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bài thực hành `safe_workflow_evolution.py` nâng cấp quy trình 3 bước lên 4 bước vẫn phát lại xanh 100% lịch sử cũ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy trình dọn sạch nhánh cũ an toàn.
- Bài 2: Triển khai & kiểm chứng Bài thực hành `safe_workflow_evolution.py` nâng cấp quy trình 3 bước lên 4 bước vẫn phát lại xanh 100% lịch sử cũ
- Sản phẩm đầu ra kiểm chứng: Bài thực hành `safe_workflow_evolution.py` nâng cấp quy trình 3 bước lên 4 bước vẫn phát lại xanh 100% lịch sử cũ

**Tags:** #k9_modern_2026_agents_fintech #day35 #workflow_patched #worker_versioning #non_deterministic_error

---

## Day 36 — Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương thích ngược bằng cổng CI Replay.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning): Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy trình dọn s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock (Cân bằng số khe Workflow/Activity theo CPU và RAM, phát hiện tác vụ làm nghẽn vòng lặp event loop quá 2 giây.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử `test_temporal_time_and_replay.py` kiểm chứng quy trình gia hạn thuê bao 3 tháng và đối chiếu tệp JSON lịch sử
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử `test_temporal_time_and_replay.py` kiểm chứng quy trình gia hạn thuê bao 3 tháng và đối chiếu tệp JSON lịch sử; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương thích ngược bằng cổng CI Replay.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử `test_temporal_time_and_replay.py` kiểm chứng quy trình gia hạn thuê bao 3 tháng và đối chiếu tệp JSON lịch sử
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử `test_temporal_time_and_replay.py` kiểm chứng quy trình gia hạn thuê bao 3 tháng và đối chiếu tệp JSON lịch sử

**Tags:** #k9_modern_2026_agents_fintech #day36 #time_skipping #temporal_replayer #workflow_testing

---

## Day 37 — Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cân bằng số khe Workflow/Activity theo CPU và RAM, phát hiện tác vụ làm nghẽn vòng lặp event loop quá 2 giây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning): Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy trình dọn s; Day 36 (Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON): Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương thích ngư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Liên Kết Quy Trình Xuyên Ranh Giới Hệ Thống Với `Temporal Nexus` & Hợp Đồng Dịch Vụ Bền Vững (Gọi nghiệp vụ giữa các không gian tên độc lập của nhiều phòng ban với tính đảm bảo bền vững thay vì gọi HTTP thô mong ma)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung vận hành `production_worker_runner.py` tích hợp `TracingInterceptor`, điểm đo sức khỏe và tắt máy êm ái
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khung vận hành `production_worker_runner.py` tích hợp `TracingInterceptor`, điểm đo sức khỏe và tắt máy êm ái; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cân bằng số khe Workflow/Activity theo CPU và RAM, phát hiện tác vụ làm nghẽn vòng lặp eve
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cân bằng số khe Workflow/Activity theo CPU và RAM, phát hiện tác vụ làm nghẽn vòng lặp event loop quá 2 giây.
- Bài 2: Triển khai & kiểm chứng Khung vận hành `production_worker_runner.py` tích hợp `TracingInterceptor`, điểm đo sức khỏe và tắt máy êm ái
- Sản phẩm đầu ra kiểm chứng: Khung vận hành `production_worker_runner.py` tích hợp `TracingInterceptor`, điểm đo sức khỏe và tắt máy êm ái

**Tags:** #k9_modern_2026_agents_fintech #day37 #worker_tuning #sticky_cache #tracing_interceptor

---

## Day 38 — Liên Kết Quy Trình Xuyên Ranh Giới Hệ Thống Với `Temporal Nexus` & Hợp Đồng Dịch Vụ Bền Vững
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gọi nghiệp vụ giữa các không gian tên độc lập của nhiều phòng ban với tính đảm bảo bền vững thay vì gọi HTTP thô mong manh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning): Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy trình dọn s; Day 36 (Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON): Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương thích ngư; Day 37 (Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock): Cân bằng số khe Workflow/Activity theo CPU và RAM, phát hiện tác vụ làm nghẽn vòng lặp event loop qu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Ôn Tập Tích Lũy Chương 2: Kiến Trúc & Vận Hành Hệ Thống `Temporal.io` Chịu Lỗi Toàn Diện (Tổng hợp toàn bộ kỹ thuật thiết kế, bảo mật PayloadCodec, nâng cấp phiên bản và kiểm thử Replay cho hệ thống quy mô lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô hình `nexus_risk_check_service.py` kết nối quy trình Đặt hàng với dịch vụ Thẩm định hạn mức độc lập
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô hình `nexus_risk_check_service.py` kết nối quy trình Đặt hàng với dịch vụ Thẩm định hạn mức độc lập; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gọi nghiệp vụ giữa các không gian tên độc lập của nhiều phòng ban với tính đảm bảo bền vữn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Liên Kết Quy Trình Xuyên Ranh Giới Hệ Thống Với `Temporal Nexus` & Hợp Đồng Dịch Vụ Bền Vững
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi nghiệp vụ giữa các không gian tên độc lập của nhiều phòng ban với tính đảm bảo bền vững thay vì gọi HTTP thô mong manh.
- Bài 2: Triển khai & kiểm chứng Mô hình `nexus_risk_check_service.py` kết nối quy trình Đặt hàng với dịch vụ Thẩm định hạn mức độc lập
- Sản phẩm đầu ra kiểm chứng: Mô hình `nexus_risk_check_service.py` kết nối quy trình Đặt hàng với dịch vụ Thẩm định hạn mức độc lập

**Tags:** #k9_modern_2026_agents_fintech #day38 #temporal_nexus #cross_namespace #durable_rpc

---

## Day 39 — Ôn Tập Tích Lũy Chương 2: Kiến Trúc & Vận Hành Hệ Thống `Temporal.io` Chịu Lỗi Toàn Diện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK | Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp toàn bộ kỹ thuật thiết kế, bảo mật PayloadCodec, nâng cấp phiên bản và kiểm thử Replay cho hệ thống quy mô lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning): Chuyển đổi mượt mà giữa luồng code cũ và mới cho các quy trình kéo dài hàng tháng và quy trình dọn s; Day 36 (Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON): Tua nhanh quy trình chờ 90 ngày chỉ trong chưa đầy 1 giây trong `pytest` và chặn lỗi tương thích ngư; Day 37 (Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock): Cân bằng số khe Workflow/Activity theo CPU và RAM, phát hiện tác vụ làm nghẽn vòng lặp event loop qu; Day 38 (Liên Kết Quy Trình Xuyên Ranh Giới Hệ Thống Với `Temporal Nexus` & Hợp Đồng Dịch Vụ Bền Vững): Gọi nghiệp vụ giữa các không gian tên độc lập của nhiều phòng ban với tính đảm bảo bền vững thay vì 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hồ sơ kiến trúc điều phối bền vững + bộ 15 câu hỏi xử lý sự cố vận hành Temporal kèm lời giải chi tiết
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hồ sơ kiến trúc điều phối bền vững + bộ 15 câu hỏi xử lý sự cố vận hành Temporal kèm lời giải chi tiết; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp toàn bộ kỹ thuật thiết kế, bảo mật PayloadCodec, nâng cấp phiên bản và kiểm thử R
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiến Trúc & Vận Hành Hệ Thống `Temporal.io` Chịu Lỗi Toàn Diện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp toàn bộ kỹ thuật thiết kế, bảo mật PayloadCodec, nâng cấp phiên bản và kiểm thử Replay cho hệ thống quy mô lớn.
- Bài 2: Triển khai & kiểm chứng Hồ sơ kiến trúc điều phối bền vững + bộ 15 câu hỏi xử lý sự cố vận hành Temporal kèm lời giải chi tiết
- Sản phẩm đầu ra kiểm chứng: Hồ sơ kiến trúc điều phối bền vững + bộ 15 câu hỏi xử lý sự cố vận hành Temporal kèm lời giải chi tiết

**Tags:** #k9_modern_2026_agents_fintech #day39 #review #durable_execution #temporal_replayer

---

# Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới

## Day 40 — Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Kiến Trúc `Streamlit` Chuẩn Sản Xuất: Fragment Cô Lập, Đa Trang RBAC & Kiểm Thử `AppTest` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn biểu đồ trực tiếp hoặc bộ lọc con làm tính toán lại toàn bộ trang nặng; đồng bộ trạng thái an toàn qua `on_change` callbacks.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection` (Thiết kế cây điều hướng động ẩn/hiện trang theo quyền người dùng và đóng gói lớp kết nối dữ liệu có bộ đệm an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `st_live_orderbook_fragment.py` cập nhật bảng giá mỗi giây trong fragment riêng mà không làm giật bộ lọc chính
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `st_live_orderbook_fragment.py` cập nhật bảng giá mỗi giây trong fragment riêng mà không làm giật bộ lọc chính; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn biểu đồ trực tiếp hoặc bộ lọc con làm tính toán lại toàn bộ trang nặng; đồng bộ trạng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn biểu đồ trực tiếp hoặc bộ lọc con làm tính toán lại toàn bộ trang nặng
- Bài 2: đồng bộ trạng thái an toàn qua `on_change` callbacks.
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `st_live_orderbook_fragment.py` cập nhật bảng giá mỗi giây trong fragment riêng mà không làm giật bộ lọc chính

**Tags:** #k9_modern_2026_agents_fintech #day40 #streamlit_fragment #partial_rerun #widget_callbacks

---

## Day 41 — Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Kiến Trúc `Streamlit` Chuẩn Sản Xuất: Fragment Cô Lập, Đa Trang RBAC & Kiểm Thử `AppTest` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế cây điều hướng động ẩn/hiện trang theo quyền người dùng và đóng gói lớp kết nối dữ liệu có bộ đệm an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`): Ngăn biểu đồ trực tiếp hoặc bộ lọc con làm tính toán lại toàn bộ trang nặng; đồng bộ trạng thái an t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Bàn Làm Việc Dữ Liệu Với `st.data_editor` (Kiểm Định Thay Đổi), `st.write_stream` & PyArrow (Thu nhận chính xác các dòng thêm/sửa/xóa từ người dùng trên bảng tương tác để ghi giao dịch nguyên tử và phát luồng nhận)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng nội bộ `st_finops_portal/` phân quyền Kế toán/Quản trị viên kèm lớp `DuckDBConnection` tái sử dụng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cổng nội bộ `st_finops_portal/` phân quyền Kế toán/Quản trị viên kèm lớp `DuckDBConnection` tái sử dụng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế cây điều hướng động ẩn/hiện trang theo quyền người dùng và đóng gói lớp kết nối d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế cây điều hướng động ẩn/hiện trang theo quyền người dùng và đóng gói lớp kết nối dữ liệu có bộ đệm an toàn.
- Bài 2: Triển khai & kiểm chứng Cổng nội bộ `st_finops_portal/` phân quyền Kế toán/Quản trị viên kèm lớp `DuckDBConnection` tái sử dụng
- Sản phẩm đầu ra kiểm chứng: Cổng nội bộ `st_finops_portal/` phân quyền Kế toán/Quản trị viên kèm lớp `DuckDBConnection` tái sử dụng

**Tags:** #k9_modern_2026_agents_fintech #day41 #st_navigation #streamlit_rbac #st_connection

---

## Day 42 — Bàn Làm Việc Dữ Liệu Với `st.data_editor` (Kiểm Định Thay Đổi), `st.write_stream` & PyArrow
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Kiến Trúc `Streamlit` Chuẩn Sản Xuất: Fragment Cô Lập, Đa Trang RBAC & Kiểm Thử `AppTest` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thu nhận chính xác các dòng thêm/sửa/xóa từ người dùng trên bảng tương tác để ghi giao dịch nguyên tử và phát luồng nhận xét AI.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`): Ngăn biểu đồ trực tiếp hoặc bộ lọc con làm tính toán lại toàn bộ trang nặng; đồng bộ trạng thái an t; Day 41 (Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection`): Thiết kế cây điều hướng động ẩn/hiện trang theo quyền người dùng và đóng gói lớp kết nối dữ liệu có 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Kiểm Thử Giao Diện Không Cần Trình Duyệt Với `streamlit.testing.v1.AppTest` Trong `pytest` (Giả lập thao tác chọn hộp, nhập liệu, bấm nút và kiểm tra giá trị bảng/thông báo lỗi trong vài chục mili-giây trên CI.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn đối soát `st_reconcile_workbench.py` cho phép duyệt sửa chênh lệch trực tiếp trên bảng có lưu nhật ký thay đổi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bàn đối soát `st_reconcile_workbench.py` cho phép duyệt sửa chênh lệch trực tiếp trên bảng có lưu nhật ký thay đổi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thu nhận chính xác các dòng thêm/sửa/xóa từ người dùng trên bảng tương tác để ghi giao dịc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bàn Làm Việc Dữ Liệu Với `st.data_editor` (Kiểm Định Thay Đổi), `st.write_stream` & PyArrow
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thu nhận chính xác các dòng thêm/sửa/xóa từ người dùng trên bảng tương tác để ghi giao dịch nguyên tử và phát luồng nhận xét AI.
- Bài 2: Triển khai & kiểm chứng Bàn đối soát `st_reconcile_workbench.py` cho phép duyệt sửa chênh lệch trực tiếp trên bảng có lưu nhật ký thay đổi
- Sản phẩm đầu ra kiểm chứng: Bàn đối soát `st_reconcile_workbench.py` cho phép duyệt sửa chênh lệch trực tiếp trên bảng có lưu nhật ký thay đổi

**Tags:** #k9_modern_2026_agents_fintech #day42 #st_data_editor #write_stream #interactive_dataframe

---

## Day 43 — Kiểm Thử Giao Diện Không Cần Trình Duyệt Với `streamlit.testing.v1.AppTest` Trong `pytest`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Kiến Trúc `Streamlit` Chuẩn Sản Xuất: Fragment Cô Lập, Đa Trang RBAC & Kiểm Thử `AppTest` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giả lập thao tác chọn hộp, nhập liệu, bấm nút và kiểm tra giá trị bảng/thông báo lỗi trong vài chục mili-giây trên CI.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`): Ngăn biểu đồ trực tiếp hoặc bộ lọc con làm tính toán lại toàn bộ trang nặng; đồng bộ trạng thái an t; Day 41 (Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection`): Thiết kế cây điều hướng động ẩn/hiện trang theo quyền người dùng và đóng gói lớp kết nối dữ liệu có ; Day 42 (Bàn Làm Việc Dữ Liệu Với `st.data_editor` (Kiểm Định Thay Đổi), `st.write_stream` & PyArrow): Thu nhận chính xác các dòng thêm/sửa/xóa từ người dùng trên bảng tương tác để ghi giao dịch nguyên t
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử `test_st_reconcile_apptest.py` xác minh toàn bộ luồng phân quyền và sửa bảng không cần bật trình duyệt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử `test_st_reconcile_apptest.py` xác minh toàn bộ luồng phân quyền và sửa bảng không cần bật trình duyệt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giả lập thao tác chọn hộp, nhập liệu, bấm nút và kiểm tra giá trị bảng/thông báo lỗi trong
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Giao Diện Không Cần Trình Duyệt Với `streamlit.testing.v1.AppTest` Trong `pytest`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giả lập thao tác chọn hộp, nhập liệu, bấm nút và kiểm tra giá trị bảng/thông báo lỗi trong vài chục mili-giây trên CI.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử `test_st_reconcile_apptest.py` xác minh toàn bộ luồng phân quyền và sửa bảng không cần bật trình duyệt
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử `test_st_reconcile_apptest.py` xác minh toàn bộ luồng phân quyền và sửa bảng không cần bật trình duyệt

**Tags:** #k9_modern_2026_agents_fintech #day43 #streamlit_apptest #headless_ui_test #dashboard_ci

---

## Day 44 — Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Ứng Dụng AI Đa Phương Thức & Điều Tiết Hàng Đợi Chịu Tải Với `Gradio` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh lỗi dùng biến toàn cục làm lộ dữ liệu giữa hai người dùng đồng thời và sinh động các khối giao diện theo kết quả trung gian.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels` (Phát trả lời từng mảnh kết hợp đánh dấu vùng ảnh (`AnnotatedImage`) và giải phóng tài nguyên ngay khi người dùng bấm Dừn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `gr_contract_reviewer_blocks.py` tự sinh danh sách thẻ rà soát điều khoản động theo từng tệp tải lên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `gr_contract_reviewer_blocks.py` tự sinh danh sách thẻ rà soát điều khoản động theo từng tệp tải lên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh lỗi dùng biến toàn cục làm lộ dữ liệu giữa hai người dùng đồng thời và sinh động các
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh lỗi dùng biến toàn cục làm lộ dữ liệu giữa hai người dùng đồng thời và sinh động các khối giao diện theo kết quả trung gian.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `gr_contract_reviewer_blocks.py` tự sinh danh sách thẻ rà soát điều khoản động theo từng tệp tải lên
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `gr_contract_reviewer_blocks.py` tự sinh danh sách thẻ rà soát điều khoản động theo từng tệp tải lên

**Tags:** #k9_modern_2026_agents_fintech #day44 #gradio_blocks #gradio_render #session_isolation

---

## Day 45 — Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Ứng Dụng AI Đa Phương Thức & Điều Tiết Hàng Đợi Chịu Tải Với `Gradio` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phát trả lời từng mảnh kết hợp đánh dấu vùng ảnh (`AnnotatedImage`) và giải phóng tài nguyên ngay khi người dùng bấm Dừng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`): Tránh lỗi dùng biến toàn cục làm lộ dữ liệu giữa hai người dùng đồng thời và sinh động các khối giao
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Điều Tiết Hàng Đợi `app.queue(default_concurrency_limit=...)`, Nhúng `mount_gradio_app` & `gradio_client` (Tách giới hạn đồng thời riêng cho tác vụ nặng GPU vs tác vụ nhẹ CPU, bảo vệ bằng middleware xác thực FastAPI và gọi tự đ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn trợ lý `gr_multimodal_inspector.py` nhận đồng thời ảnh chứng từ + câu hỏi và phát kết quả phân tích trực tiếp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bàn trợ lý `gr_multimodal_inspector.py` nhận đồng thời ảnh chứng từ + câu hỏi và phát kết quả phân tích trực tiếp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phát trả lời từng mảnh kết hợp đánh dấu vùng ảnh (`AnnotatedImage`) và giải phóng tài nguy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát trả lời từng mảnh kết hợp đánh dấu vùng ảnh (`AnnotatedImage`) và giải phóng tài nguyên ngay khi người dùng bấm Dừng.
- Bài 2: Triển khai & kiểm chứng Bàn trợ lý `gr_multimodal_inspector.py` nhận đồng thời ảnh chứng từ + câu hỏi và phát kết quả phân tích trực tiếp
- Sản phẩm đầu ra kiểm chứng: Bàn trợ lý `gr_multimodal_inspector.py` nhận đồng thời ảnh chứng từ + câu hỏi và phát kết quả phân tích trực tiếp

**Tags:** #k9_modern_2026_agents_fintech #day45 #gradio_streaming #multimodal_textbox #annotated_image

---

## Day 46 — Điều Tiết Hàng Đợi `app.queue(default_concurrency_limit=...)`, Nhúng `mount_gradio_app` & `gradio_client`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Ứng Dụng AI Đa Phương Thức & Điều Tiết Hàng Đợi Chịu Tải Với `Gradio` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách giới hạn đồng thời riêng cho tác vụ nặng GPU vs tác vụ nhẹ CPU, bảo vệ bằng middleware xác thực FastAPI và gọi tự động qua SDK.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`): Tránh lỗi dùng biến toàn cục làm lộ dữ liệu giữa hai người dùng đồng thời và sinh động các khối giao; Day 45 (Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels`): Phát trả lời từng mảnh kết hợp đánh dấu vùng ảnh (`AnnotatedImage`) và giải phóng tài nguyên ngay kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Ôn Tập Tích Lũy Giữa Chương: Kiến Trúc `Streamlit` Fragments & Hàng Đợi Đa Luồng `Gradio` (So sánh mô hình thực thi lại kịch bản có chọn lọc của Streamlit với đồ thị sự kiện bất đồng bộ của Gradio qua 12 tình hu)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `gr_enterprise_mounted_hub.py` gắn giao diện Gradio dưới đường dẫn có kiểm tra phiên kèm test `gradio_client`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `gr_enterprise_mounted_hub.py` gắn giao diện Gradio dưới đường dẫn có kiểm tra phiên kèm test `gradio_client`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách giới hạn đồng thời riêng cho tác vụ nặng GPU vs tác vụ nhẹ CPU, bảo vệ bằng middlewar
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Điều Tiết Hàng Đợi `app.queue(default_concurrency_limit=...)`, Nhúng `mount_gradio_app` & `gradio_client`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách giới hạn đồng thời riêng cho tác vụ nặng GPU vs tác vụ nhẹ CPU, bảo vệ bằng middleware xác thực FastAPI và gọi tự động qua SDK.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `gr_enterprise_mounted_hub.py` gắn giao diện Gradio dưới đường dẫn có kiểm tra phiên kèm test `gradio_client`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `gr_enterprise_mounted_hub.py` gắn giao diện Gradio dưới đường dẫn có kiểm tra phiên kèm test `gradio_client`

**Tags:** #k9_modern_2026_agents_fintech #day46 #gradio_queue #mount_gradio_app #gradio_client

---

## Day 47 — Ôn Tập Tích Lũy Giữa Chương: Kiến Trúc `Streamlit` Fragments & Hàng Đợi Đa Luồng `Gradio`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Ứng Dụng AI Đa Phương Thức & Điều Tiết Hàng Đợi Chịu Tải Với `Gradio` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh mô hình thực thi lại kịch bản có chọn lọc của Streamlit với đồ thị sự kiện bất đồng bộ của Gradio qua 12 tình huống.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`): Tránh lỗi dùng biến toàn cục làm lộ dữ liệu giữa hai người dùng đồng thời và sinh động các khối giao; Day 45 (Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels`): Phát trả lời từng mảnh kết hợp đánh dấu vùng ảnh (`AnnotatedImage`) và giải phóng tài nguyên ngay kh; Day 46 (Điều Tiết Hàng Đợi `app.queue(default_concurrency_limit=...)`, Nhúng `mount_gradio_app` & `gradio_client`): Tách giới hạn đồng thời riêng cho tác vụ nặng GPU vs tác vụ nhẹ CPU, bảo vệ bằng middleware xác thực
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng tiêu chuẩn chống rò rỉ trạng thái người dùng + bài kiểm tra tối ưu tốc độ phản hồi dashboard
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng tiêu chuẩn chống rò rỉ trạng thái người dùng + bài kiểm tra tối ưu tốc độ phản hồi dashboard; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh mô hình thực thi lại kịch bản có chọn lọc của Streamlit với đồ thị sự kiện bất đồn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Giữa Chương: Kiến Trúc `Streamlit` Fragments & Hàng Đợi Đa Luồng `Gradio`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh mô hình thực thi lại kịch bản có chọn lọc của Streamlit với đồ thị sự kiện bất đồng bộ của Gradio qua 12 tình huống.
- Bài 2: Triển khai & kiểm chứng Bảng tiêu chuẩn chống rò rỉ trạng thái người dùng + bài kiểm tra tối ưu tốc độ phản hồi dashboard
- Sản phẩm đầu ra kiểm chứng: Bảng tiêu chuẩn chống rò rỉ trạng thái người dùng + bài kiểm tra tối ưu tốc độ phản hồi dashboard

**Tags:** #k9_modern_2026_agents_fintech #day47 #review #streamlit_fragment #gradio_queue

---

## Day 48 — Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Điều Khiển Thời Gian Thực & Telemetry Phần Cứng / IoT Với `NiceGUI` AsyncIO | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt vòng đời dữ liệu theo tab trình duyệt, người dùng và toàn ứng dụng; cập nhật đúng mảnh giao diện không vẽ lại cả trang.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật (Cập nhật từng dòng biến động và đẩy điểm đo mới vào biểu đồ đường/nến ở tần suất cao mà không truyền lại toàn bộ tập dữ )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Buồng lái `nicegui_ops_cockpit.py` đồng bộ trạng thái cảnh báo trực tiếp giữa nhiều màn hình trực ca
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Buồng lái `nicegui_ops_cockpit.py` đồng bộ trạng thái cảnh báo trực tiếp giữa nhiều màn hình trực ca; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt vòng đời dữ liệu theo tab trình duyệt, người dùng và toàn ứng dụng; cập nhật đún
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt vòng đời dữ liệu theo tab trình duyệt, người dùng và toàn ứng dụng
- Bài 2: cập nhật đúng mảnh giao diện không vẽ lại cả trang.
- Sản phẩm đầu ra kiểm chứng: Buồng lái `nicegui_ops_cockpit.py` đồng bộ trạng thái cảnh báo trực tiếp giữa nhiều màn hình trực ca

**Tags:** #k9_modern_2026_agents_fintech #day48 #nicegui_storage #ui_refreshable #client_lifecycle

---

## Day 49 — Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Điều Khiển Thời Gian Thực & Telemetry Phần Cứng / IoT Với `NiceGUI` AsyncIO | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cập nhật từng dòng biến động và đẩy điểm đo mới vào biểu đồ đường/nến ở tần suất cao mà không truyền lại toàn bộ tập dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client): Phân biệt vòng đời dữ liệu theo tab trình duyệt, người dùng và toàn ứng dụng; cập nhật đúng mảnh gia
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Buồng Lái Giám Sát Thiết Bị & IoT Thời Gian Thực Với `NiceGUI` (Mô Phỏng An Toàn Điện Áp Thấp 3.3V) (Đọc luồng thông số cảm biến bất đồng bộ, hiển thị đồng hồ đo trực quan, khóa liên động an toàn và cảnh báo rủi ro vượt n)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Màn hình `nicegui_live_risk_grid.py` cập nhật 200 mã theo dõi mỗi 250ms mượt mà kèm lọc cột tức thì
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Màn hình `nicegui_live_risk_grid.py` cập nhật 200 mã theo dõi mỗi 250ms mượt mà kèm lọc cột tức thì; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cập nhật từng dòng biến động và đẩy điểm đo mới vào biểu đồ đường/nến ở tần suất cao mà kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật từng dòng biến động và đẩy điểm đo mới vào biểu đồ đường/nến ở tần suất cao mà không truyền lại toàn bộ tập dữ liệu.
- Bài 2: Triển khai & kiểm chứng Màn hình `nicegui_live_risk_grid.py` cập nhật 200 mã theo dõi mỗi 250ms mượt mà kèm lọc cột tức thì
- Sản phẩm đầu ra kiểm chứng: Màn hình `nicegui_live_risk_grid.py` cập nhật 200 mã theo dõi mỗi 250ms mượt mà kèm lọc cột tức thì

**Tags:** #k9_modern_2026_agents_fintech #day49 #nicegui_aggrid #nicegui_echart #websocket_push

---

## Day 50 — Buồng Lái Giám Sát Thiết Bị & IoT Thời Gian Thực Với `NiceGUI` (Mô Phỏng An Toàn Điện Áp Thấp 3.3V)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Điều Khiển Thời Gian Thực & Telemetry Phần Cứng / IoT Với `NiceGUI` AsyncIO | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc luồng thông số cảm biến bất đồng bộ, hiển thị đồng hồ đo trực quan, khóa liên động an toàn và cảnh báo rủi ro vượt ngưỡng nhiệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client): Phân biệt vòng đời dữ liệu theo tab trình duyệt, người dùng và toàn ứng dụng; cập nhật đúng mảnh gia; Day 49 (Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật): Cập nhật từng dòng biến động và đẩy điểm đo mới vào biểu đồ đường/nến ở tần suất cao mà không truyền
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Chạy Tác Vụ Nặng Với `run.cpu_bound`/`io_bound`, Chế Độ Cửa Sổ Native & Kiểm Thử `nicegui.testing.User` (Giữ vòng lặp WebSocket luôn phản hồi dưới 5ms khi chạy tính toán nặng và viết kịch bản kiểm thử giao diện siêu nhanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng điều khiển `nicegui_iot_twin_console.py` kết nối bộ phát giả lập cảm biến kèm nút ngắt khẩn cấp và nhật ký cảnh báo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng điều khiển `nicegui_iot_twin_console.py` kết nối bộ phát giả lập cảm biến kèm nút ngắt khẩn cấp và nhật ký cảnh báo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc luồng thông số cảm biến bất đồng bộ, hiển thị đồng hồ đo trực quan, khóa liên động an
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Buồng Lái Giám Sát Thiết Bị & IoT Thời Gian Thực Với `NiceGUI` (Mô Phỏng An Toàn Điện Áp Thấp 3.3V)
- **Cảnh báo / Lưu ý đặc thù:** mô phỏng phần mềm & an toàn mạch 3.3V/5V, có cảnh báo rủi ro và khóa ngắt khẩn cấp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc luồng thông số cảm biến bất đồng bộ, hiển thị đồng hồ đo trực quan, khóa liên động an toàn và cảnh báo rủi ro vượt ngưỡng nhiệt.
- Bài 2: Triển khai & kiểm chứng Bảng điều khiển `nicegui_iot_twin_console.py` kết nối bộ phát giả lập cảm biến kèm nút ngắt khẩn cấp và nhật ký cảnh báo
- Sản phẩm đầu ra kiểm chứng: Bảng điều khiển `nicegui_iot_twin_console.py` kết nối bộ phát giả lập cảm biến kèm nút ngắt khẩn cấp và nhật ký cảnh báo

**Tags:** #k9_modern_2026_agents_fintech #day50 #iot_dashboard #live_telemetry #safety_interlock

---

## Day 51 — Chạy Tác Vụ Nặng Với `run.cpu_bound`/`io_bound`, Chế Độ Cửa Sổ Native & Kiểm Thử `nicegui.testing.User`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Điều Khiển Thời Gian Thực & Telemetry Phần Cứng / IoT Với `NiceGUI` AsyncIO | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ vòng lặp WebSocket luôn phản hồi dưới 5ms khi chạy tính toán nặng và viết kịch bản kiểm thử giao diện siêu nhanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client): Phân biệt vòng đời dữ liệu theo tab trình duyệt, người dùng và toàn ứng dụng; cập nhật đúng mảnh gia; Day 49 (Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật): Cập nhật từng dòng biến động và đẩy điểm đo mới vào biểu đồ đường/nến ở tần suất cao mà không truyền; Day 50 (Buồng Lái Giám Sát Thiết Bị & IoT Thời Gian Thực Với `NiceGUI` (Mô Phỏng An Toàn Điện Áp Thấp 3.3V)): Đọc luồng thông số cảm biến bất đồng bộ, hiển thị đồng hồ đo trực quan, khóa liên động an toàn và cả
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử `test_nicegui_cockpit_sim.py` dùng `User` fixture mô phỏng 2 người vận hành thao tác đồng thời
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử `test_nicegui_cockpit_sim.py` dùng `User` fixture mô phỏng 2 người vận hành thao tác đồng thời; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giữ vòng lặp WebSocket luôn phản hồi dưới 5ms khi chạy tính toán nặng và viết kịch bản kiể
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chạy Tác Vụ Nặng Với `run.cpu_bound`/`io_bound`, Chế Độ Cửa Sổ Native & Kiểm Thử `nicegui.testing.User`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ vòng lặp WebSocket luôn phản hồi dưới 5ms khi chạy tính toán nặng và viết kịch bản kiểm thử giao diện siêu nhanh.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử `test_nicegui_cockpit_sim.py` dùng `User` fixture mô phỏng 2 người vận hành thao tác đồng thời
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử `test_nicegui_cockpit_sim.py` dùng `User` fixture mô phỏng 2 người vận hành thao tác đồng thời

**Tags:** #k9_modern_2026_agents_fintech #day51 #nicegui_testing #run_cpu_bound #native_window

---

## Day 52 — Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và chỉ tính lại biến phụ thuộc khi cần.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend (Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và kiểm tra quyền ở mọi )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `reflex_treasury_console/` tách 3 Substate độc lập có tác vụ đồng bộ nền không chặn thao tác lọc bảng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `reflex_treasury_console/` tách 3 Substate độc lập có tác vụ đồng bộ nền không chặn thao tác lọc bảng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và chỉ tính lại biến phụ thuộc khi cần.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `reflex_treasury_console/` tách 3 Substate độc lập có tác vụ đồng bộ nền không chặn thao tác lọc bảng
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `reflex_treasury_console/` tách 3 Substate độc lập có tác vụ đồng bộ nền không chặn thao tác lọc bảng

**Tags:** #k9_modern_2026_agents_fintech #day52 #reflex_substate #background_events #computed_vars

---

## Day 53 — Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và kiểm tra quyền ở mọi Event Handler.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`): Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và chỉ tính 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE` (Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML mảnh duy nhất không cần kho st)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói mở rộng `reflex_timeline_widget.py` bọc biểu đồ tiến độ tùy chỉnh kèm lớp kiểm tra phiên đăng nhập chặt chẽ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói mở rộng `reflex_timeline_widget.py` bọc biểu đồ tiến độ tùy chỉnh kèm lớp kiểm tra phiên đăng nhập chặt chẽ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và kiểm tra quyền ở mọi Event Handler.
- Bài 2: Triển khai & kiểm chứng Gói mở rộng `reflex_timeline_widget.py` bọc biểu đồ tiến độ tùy chỉnh kèm lớp kiểm tra phiên đăng nhập chặt chẽ
- Sản phẩm đầu ra kiểm chứng: Gói mở rộng `reflex_timeline_widget.py` bọc biểu đồ tiến độ tùy chỉnh kèm lớp kiểm tra phiên đăng nhập chặt chẽ

**Tags:** #k9_modern_2026_agents_fintech #day53 #reflex_component #react_wrapping #handler_auth

---

## Day 54 — Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML mảnh duy nhất không cần kho state phức tạp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`): Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và chỉ tính ; Day 53 (Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend): Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF (Đảm bảo người dùng bấm F5 hoặc chia sẻ đường dẫn vẫn giữ nguyên bộ lọc/phân trang, kèm xác thực trường nhập tức thì và t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn điều phối `fasthtml_incident_desk.py` cập nhật đa vùng tức thì qua `hx-swap-oob` và nhận luồng sự kiện trực tiếp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bàn điều phối `fasthtml_incident_desk.py` cập nhật đa vùng tức thì qua `hx-swap-oob` và nhận luồng sự kiện trực tiếp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML mảnh duy nhất không cần kho state phức tạp.
- Bài 2: Triển khai & kiểm chứng Bàn điều phối `fasthtml_incident_desk.py` cập nhật đa vùng tức thì qua `hx-swap-oob` và nhận luồng sự kiện trực tiếp
- Sản phẩm đầu ra kiểm chứng: Bàn điều phối `fasthtml_incident_desk.py` cập nhật đa vùng tức thì qua `hx-swap-oob` và nhận luồng sự kiện trực tiếp

**Tags:** #k9_modern_2026_agents_fintech #day54 #fasthtml_ft #hx_swap_oob #hypermedia_sse

---

## Day 55 — Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo người dùng bấm F5 hoặc chia sẻ đường dẫn vẫn giữ nguyên bộ lọc/phân trang, kèm xác thực trường nhập tức thì và token chống giả mạo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`): Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và chỉ tính ; Day 53 (Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend): Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và k; Day 54 (Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`): Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML mảnh duy n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Đo Đạc RAM/Độ Trễ & Ma Trận Kiến Trúc 5 Framework Web UI Thuần Python Cho Doanh Nghiệp (Định lượng mức tiêu thụ bộ nhớ trên mỗi kết nối đồng thời, thời gian tải trang đầu và khả năng tùy biến giao diện của từ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng tra cứu `fasthtml_ledger_explorer.py` hỗ trợ lọc đa tiêu chí lưu trên URL, phím tắt và kiểm thử ASGI đầy đủ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cổng tra cứu `fasthtml_ledger_explorer.py` hỗ trợ lọc đa tiêu chí lưu trên URL, phím tắt và kiểm thử ASGI đầy đủ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đảm bảo người dùng bấm F5 hoặc chia sẻ đường dẫn vẫn giữ nguyên bộ lọc/phân trang, kèm xác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo người dùng bấm F5 hoặc chia sẻ đường dẫn vẫn giữ nguyên bộ lọc/phân trang, kèm xác thực trường nhập tức thì và token chống giả mạo.
- Bài 2: Triển khai & kiểm chứng Cổng tra cứu `fasthtml_ledger_explorer.py` hỗ trợ lọc đa tiêu chí lưu trên URL, phím tắt và kiểm thử ASGI đầy đủ
- Sản phẩm đầu ra kiểm chứng: Cổng tra cứu `fasthtml_ledger_explorer.py` hỗ trợ lọc đa tiêu chí lưu trên URL, phím tắt và kiểm thử ASGI đầy đủ

**Tags:** #k9_modern_2026_agents_fintech #day55 #hx_push_url #inline_validation #csrf_protection

---

## Day 56 — Đo Đạc RAM/Độ Trễ & Ma Trận Kiến Trúc 5 Framework Web UI Thuần Python Cho Doanh Nghiệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Định lượng mức tiêu thụ bộ nhớ trên mỗi kết nối đồng thời, thời gian tải trang đầu và khả năng tùy biến giao diện của từng công nghệ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`): Ngăn hiện tượng khóa nghẽn state phiên khi chạy tác vụ dài bằng sự kiện nền bất đồng bộ và chỉ tính ; Day 53 (Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend): Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và k; Day 54 (Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`): Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML mảnh duy n; Day 55 (Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF): Đảm bảo người dùng bấm F5 hoặc chia sẻ đường dẫn vẫn giữ nguyên bộ lọc/phân trang, kèm xác thực trườ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Ôn Tập Tích Lũy Chương 3: Làm Chủ Toàn Diện Giao Diện Dữ Liệu, AI & Quản Trị Thuần Python (Hệ thống hóa mô hình trạng thái của Streamlit, Gradio, NiceGUI, Reflex và FastHTML+HTMX qua 15 bài toán thiết kế thực tế)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `py_webui_benchmark_suite.py` đo thông số thực nghiệm và xuất bảng quyết định chọn công nghệ theo bài toán
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `py_webui_benchmark_suite.py` đo thông số thực nghiệm và xuất bảng quyết định chọn công nghệ theo bài toán; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Định lượng mức tiêu thụ bộ nhớ trên mỗi kết nối đồng thời, thời gian tải trang đầu và khả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đo Đạc RAM/Độ Trễ & Ma Trận Kiến Trúc 5 Framework Web UI Thuần Python Cho Doanh Nghiệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Định lượng mức tiêu thụ bộ nhớ trên mỗi kết nối đồng thời, thời gian tải trang đầu và khả năng tùy biến giao diện của từng công nghệ.
- Bài 2: Triển khai & kiểm chứng Công cụ `py_webui_benchmark_suite.py` đo thông số thực nghiệm và xuất bảng quyết định chọn công nghệ theo bài toán
- Sản phẩm đầu ra kiểm chứng: Công cụ `py_webui_benchmark_suite.py` đo thông số thực nghiệm và xuất bảng quyết định chọn công nghệ theo bài toán

**Tags:** #k9_modern_2026_agents_fintech #day56 #webui_benchmark #architecture_matrix #concurrency_footprint

---

## Day 57 — Ôn Tập Tích Lũy Chương 3: Làm Chủ Toàn Diện Giao Diện Dữ Liệu, AI & Quản Trị Thuần Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới | Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa mô hình trạng thái của Streamlit, Gradio, NiceGUI, Reflex và FastHTML+HTMX qua 15 bài toán thiết kế thực tế.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend): Đóng gói thư viện giao diện JS/React bất kỳ thành lớp Python có kiểu thuộc tính/sự kiện rõ ràng và k; Day 54 (Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`): Cập nhật đồng thời bảng chính, bộ đếm thông báo và hộp trạng thái trong một phản hồi HTML mảnh duy n; Day 55 (Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF): Đảm bảo người dùng bấm F5 hoặc chia sẻ đường dẫn vẫn giữ nguyên bộ lọc/phân trang, kèm xác thực trườ; Day 56 (Đo Đạc RAM/Độ Trễ & Ma Trận Kiến Trúc 5 Framework Web UI Thuần Python Cho Doanh Nghiệp): Định lượng mức tiêu thụ bộ nhớ trên mỗi kết nối đồng thời, thời gian tải trang đầu và khả năng tùy b
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hồ sơ lựa chọn kiến trúc giao diện nội bộ + bộ kiểm thử tự động cho các mẫu ứng dụng chủ lực
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hồ sơ lựa chọn kiến trúc giao diện nội bộ + bộ kiểm thử tự động cho các mẫu ứng dụng chủ lực; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa mô hình trạng thái của Streamlit, Gradio, NiceGUI, Reflex và FastHTML+HTMX qu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Làm Chủ Toàn Diện Giao Diện Dữ Liệu, AI & Quản Trị Thuần Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa mô hình trạng thái của Streamlit, Gradio, NiceGUI, Reflex và FastHTML+HTMX qua 15 bài toán thiết kế thực tế.
- Bài 2: Triển khai & kiểm chứng Hồ sơ lựa chọn kiến trúc giao diện nội bộ + bộ kiểm thử tự động cho các mẫu ứng dụng chủ lực
- Sản phẩm đầu ra kiểm chứng: Hồ sơ lựa chọn kiến trúc giao diện nội bộ + bộ kiểm thử tự động cho các mẫu ứng dụng chủ lực

**Tags:** #k9_modern_2026_agents_fintech #day57 #review #nicegui #reflex_substate #fasthtml_ft

---

# Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn

## Day 58 — Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry Ledger`) Chuẩn TT200 / IFRS 2025–2026 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây kiểu giá trị tiền tệ bất biến bằng `Decimal`, giải bài toán chia 100.000đ cho 3 phần không lệch 1đ và quy đổi tỷ giá theo chuẩn TT200 / IFRS 2025–2026.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal` (Cấm tuyệt đối lệnh UPDATE/DELETE trên dòng bút toán đã ghi; enforce tổng Nợ bằng tổng Có trong cùng giao dịch theo nguyê)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `money_allocation_kit.py` cài đặt thuật toán phân bổ phần dư lớn nhất vượt qua 1.000 ca kiểm thử tổng bảo toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `money_allocation_kit.py` cài đặt thuật toán phân bổ phần dư lớn nhất vượt qua 1.000 ca kiểm thử tổng bảo toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây kiểu giá trị tiền tệ bất biến bằng `Decimal`, giải bài toán chia 100.000đ cho 3 phần k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây kiểu giá trị tiền tệ bất biến bằng `Decimal`, giải bài toán chia 100.000đ cho 3 phần không lệch 1đ và quy đổi tỷ giá theo chuẩn TT200 / IFRS 2025–2026.
- Bài 2: Triển khai & kiểm chứng Thư viện `money_allocation_kit.py` cài đặt thuật toán phân bổ phần dư lớn nhất vượt qua 1.000 ca kiểm thử tổng bảo toàn
- Sản phẩm đầu ra kiểm chứng: Thư viện `money_allocation_kit.py` cài đặt thuật toán phân bổ phần dư lớn nhất vượt qua 1.000 ca kiểm thử tổng bảo toàn

**Tags:** #k9_modern_2026_agents_fintech #day58 #iso4217_money #round_half_even #penny_allocation

---

## Day 59 — Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry Ledger`) Chuẩn TT200 / IFRS 2025–2026 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cấm tuyệt đối lệnh UPDATE/DELETE trên dòng bút toán đã ghi; enforce tổng Nợ bằng tổng Có trong cùng giao dịch theo nguyên tắc TT200 / IFRS 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 58 (Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng): Xây kiểu giá trị tiền tệ bất biến bằng `Decimal`, giải bài toán chia 100.000đ cho 3 phần không lệch 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Quản Lý Tạm Giữ Số Dư (`Pending Hold -> Capture/Void`) & Chống Nghẽn Khóa Tài Khoản Nóng (`Sub-Ledger`) (Tách số dư khả dụng khỏi số dư hạch toán, chia tài khoản tổng thu hộ thành nhiều nhánh con để tăng thông lượng ghi đồng )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ `immutable_double_entry.py` lưu sổ cái SQLite/PostgreSQL có trigger chặn sửa xóa và hàm hạch toán đảo chiều chuẩn xác
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Động cơ `immutable_double_entry.py` lưu sổ cái SQLite/PostgreSQL có trigger chặn sửa xóa và hàm hạch toán đảo chiều chuẩn xác; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cấm tuyệt đối lệnh UPDATE/DELETE trên dòng bút toán đã ghi; enforce tổng Nợ bằng tổng Có t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấm tuyệt đối lệnh UPDATE/DELETE trên dòng bút toán đã ghi
- Bài 2: enforce tổng Nợ bằng tổng Có trong cùng giao dịch theo nguyên tắc TT200 / IFRS 2025–2026.
- Sản phẩm đầu ra kiểm chứng: Động cơ `immutable_double_entry.py` lưu sổ cái SQLite/PostgreSQL có trigger chặn sửa xóa và hàm hạch toán đảo chiều chuẩn xác

**Tags:** #k9_modern_2026_agents_fintech #day59 #double_entry_ledger #append_only #reversal_entry

---

## Day 60 — Quản Lý Tạm Giữ Số Dư (`Pending Hold -> Capture/Void`) & Chống Nghẽn Khóa Tài Khoản Nóng (`Sub-Ledger`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry Ledger`) Chuẩn TT200 / IFRS 2025–2026 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách số dư khả dụng khỏi số dư hạch toán, chia tài khoản tổng thu hộ thành nhiều nhánh con để tăng thông lượng ghi đồng thời (hiệu lực vận hành 2025–2026).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 58 (Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng): Xây kiểu giá trị tiền tệ bất biến bằng `Decimal`, giải bài toán chia 100.000đ cho 3 phần không lệch ; Day 59 (Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal`): Cấm tuyệt đối lệnh UPDATE/DELETE trên dòng bút toán đã ghi; enforce tổng Nợ bằng tổng Có trong cùng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Chuỗi Băm Kiểm Toán Sổ Cái (`Ledger Hash-Chain`), Khóa Sổ Kỳ Kế Toán & Kiểm Thử Bất Biến `Hypothesis` (Nối băm mật mã SHA-256 từng chứng từ liền kề để phát hiện can thiệp trái phép tầng CSDL và xuất Bảng Cân Đối Số Phát Sin)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `hold_capture_subledger.py` xử lý 200 yêu cầu giữ/trừ tiền song song không bao giờ âm số dư khả dụng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `hold_capture_subledger.py` xử lý 200 yêu cầu giữ/trừ tiền song song không bao giờ âm số dư khả dụng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách số dư khả dụng khỏi số dư hạch toán, chia tài khoản tổng thu hộ thành nhiều nhánh con
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Tạm Giữ Số Dư (`Pending Hold -> Capture/Void`) & Chống Nghẽn Khóa Tài Khoản Nóng (`Sub-Ledger`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách số dư khả dụng khỏi số dư hạch toán, chia tài khoản tổng thu hộ thành nhiều nhánh con để tăng thông lượng ghi đồng thời (hiệu lực vận hành 2025–2026).
- Bài 2: Triển khai & kiểm chứng Mô-đun `hold_capture_subledger.py` xử lý 200 yêu cầu giữ/trừ tiền song song không bao giờ âm số dư khả dụng
- Sản phẩm đầu ra kiểm chứng: Mô-đun `hold_capture_subledger.py` xử lý 200 yêu cầu giữ/trừ tiền song song không bao giờ âm số dư khả dụng

**Tags:** #k9_modern_2026_agents_fintech #day60 #authorization_hold #hot_account_sharding #available_balance

---

## Day 61 — Chuỗi Băm Kiểm Toán Sổ Cái (`Ledger Hash-Chain`), Khóa Sổ Kỳ Kế Toán & Kiểm Thử Bất Biến `Hypothesis`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry Ledger`) Chuẩn TT200 / IFRS 2025–2026 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nối băm mật mã SHA-256 từng chứng từ liền kề để phát hiện can thiệp trái phép tầng CSDL và xuất Bảng Cân Đối Số Phát Sinh theo TT200 / IFRS 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 58 (Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng): Xây kiểu giá trị tiền tệ bất biến bằng `Decimal`, giải bài toán chia 100.000đ cho 3 phần không lệch ; Day 59 (Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal`): Cấm tuyệt đối lệnh UPDATE/DELETE trên dòng bút toán đã ghi; enforce tổng Nợ bằng tổng Có trong cùng ; Day 60 (Quản Lý Tạm Giữ Số Dư (`Pending Hold -> Capture/Void`) & Chống Nghẽn Khóa Tài Khoản Nóng (`Sub-Ledger`)): Tách số dư khả dụng khỏi số dư hạch toán, chia tài khoản tổng thu hộ thành nhiều nhánh con để tăng t
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm chứng `verifiable_trial_balance.py` kết hợp kiểm thử thuộc tính Hypothesis chạy 500 chuỗi giao dịch ngẫu nhiên không lệch 1 xu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm chứng `verifiable_trial_balance.py` kết hợp kiểm thử thuộc tính Hypothesis chạy 500 chuỗi giao dịch ngẫu nhiên không lệch 1 xu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nối băm mật mã SHA-256 từng chứng từ liền kề để phát hiện can thiệp trái phép tầng CSDL và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuỗi Băm Kiểm Toán Sổ Cái (`Ledger Hash-Chain`), Khóa Sổ Kỳ Kế Toán & Kiểm Thử Bất Biến `Hypothesis`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối băm mật mã SHA-256 từng chứng từ liền kề để phát hiện can thiệp trái phép tầng CSDL và xuất Bảng Cân Đối Số Phát Sinh theo TT200 / IFRS 2025–2026.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm chứng `verifiable_trial_balance.py` kết hợp kiểm thử thuộc tính Hypothesis chạy 500 chuỗi giao dịch ngẫu nhiên không lệch 1 xu
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm chứng `verifiable_trial_balance.py` kết hợp kiểm thử thuộc tính Hypothesis chạy 500 chuỗi giao dịch ngẫu nhiên không lệch 1 xu

**Tags:** #k9_modern_2026_agents_fintech #day61 #ledger_hash_chain #trial_balance #period_close

---

## Day 62 — Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số tiền động, nội dung đối soát và tính mã kiểm tra CRC16 4 ký tự hex.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự (Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến trước báo Thành công nhờ hộp thư)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `vietqr_emvco_parser.py` tạo và giải mã hai chiều chuỗi VietQR động kèm bộ kiểm thử phát hiện chuỗi sửa đổi sai CRC16
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `vietqr_emvco_parser.py` tạo và giải mã hai chiều chuỗi VietQR động kèm bộ kiểm thử phát hiện chuỗi sửa đổi sai CRC16; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số tiền động, nội dung đối soát và tính mã kiểm tra CRC16 4 ký tự hex.
- Bài 2: Triển khai & kiểm chứng Thư viện `vietqr_emvco_parser.py` tạo và giải mã hai chiều chuỗi VietQR động kèm bộ kiểm thử phát hiện chuỗi sửa đổi sai CRC16
- Sản phẩm đầu ra kiểm chứng: Thư viện `vietqr_emvco_parser.py` tạo và giải mã hai chiều chuỗi VietQR động kèm bộ kiểm thử phát hiện chuỗi sửa đổi sai CRC16

**Tags:** #k9_modern_2026_agents_fintech #day62 #vietqr #emvco_tlv #crc16_ccitt

---

## Day 63 — Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến trước báo Thành công nhờ hộp thư sự kiện bền vững.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`): Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số tiền động,
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1 (Khớp tự động hàng trăm nghìn giao dịch theo mã tham chiếu, dung sai thời gian qua nửa đêm, phí khấu trừ tại nguồn và sin)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `payment_webhook_fsm.py` xác minh chữ ký, khóa chống xử lý trùng và đảm bảo mỗi giao dịch chỉ hạch toán sổ cái đúng 1 lần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `payment_webhook_fsm.py` xác minh chữ ký, khóa chống xử lý trùng và đảm bảo mỗi giao dịch chỉ hạch toán sổ cái đúng 1 lần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến trước báo Thành công nhờ hộp thư sự kiện bền vững.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `payment_webhook_fsm.py` xác minh chữ ký, khóa chống xử lý trùng và đảm bảo mỗi giao dịch chỉ hạch toán sổ cái đúng 1 lần
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `payment_webhook_fsm.py` xác minh chữ ký, khóa chống xử lý trùng và đảm bảo mỗi giao dịch chỉ hạch toán sổ cái đúng 1 lần

**Tags:** #k9_modern_2026_agents_fintech #day63 #webhook_idempotency #payment_state_machine #out_of_order_events

---

## Day 64 — Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khớp tự động hàng trăm nghìn giao dịch theo mã tham chiếu, dung sai thời gian qua nửa đêm, phí khấu trừ tại nguồn và sinh bút toán điều chỉnh chuẩn 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`): Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số tiền động,; Day 63 (Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự): Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến trước báo Th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Động Cơ Tính Biểu Phí Bậc Thang, Thuế GTGT & Sinh Dữ Liệu Hóa Đơn Điện Tử XML (Nghị Định 70/2025/NĐ-CP) (Thiết kế bảng quy tắc phí theo hiệu lực ngày hiệu chỉnh (effective-dated rules) và xuất cấu trúc XML hóa đơn chuẩn quy đ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `three_way_reconciler.py` đối chiếu 3 nguồn dữ liệu mẫu, phân loại 5 nhóm chênh lệch và xuất biên bản đối soát
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `three_way_reconciler.py` đối chiếu 3 nguồn dữ liệu mẫu, phân loại 5 nhóm chênh lệch và xuất biên bản đối soát; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khớp tự động hàng trăm nghìn giao dịch theo mã tham chiếu, dung sai thời gian qua nửa đêm,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khớp tự động hàng trăm nghìn giao dịch theo mã tham chiếu, dung sai thời gian qua nửa đêm, phí khấu trừ tại nguồn và sinh bút toán điều chỉnh chuẩn 2025–2026.
- Bài 2: Triển khai & kiểm chứng Công cụ `three_way_reconciler.py` đối chiếu 3 nguồn dữ liệu mẫu, phân loại 5 nhóm chênh lệch và xuất biên bản đối soát
- Sản phẩm đầu ra kiểm chứng: Công cụ `three_way_reconciler.py` đối chiếu 3 nguồn dữ liệu mẫu, phân loại 5 nhóm chênh lệch và xuất biên bản đối soát

**Tags:** #k9_modern_2026_agents_fintech #day64 #three_way_reconciliation #settlement_matching #exception_queue

---

## Day 65 — Động Cơ Tính Biểu Phí Bậc Thang, Thuế GTGT & Sinh Dữ Liệu Hóa Đơn Điện Tử XML (Nghị Định 70/2025/NĐ-CP)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế bảng quy tắc phí theo hiệu lực ngày hiệu chỉnh (effective-dated rules) và xuất cấu trúc XML hóa đơn chuẩn quy định hiện hành 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`): Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số tiền động,; Day 63 (Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự): Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến trước báo Th; Day 64 (Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1): Khớp tự động hàng trăm nghìn giao dịch theo mã tham chiếu, dung sai thời gian qua nửa đêm, phí khấu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Ôn Tập Tích Lũy Giữa Chương: Sổ Cái Kép TT200/IFRS 2025–2026, `VietQR` EMVCo & Đối Soát 3 Chiều (Rà soát các lỗ hổng làm lệch tiền kinh điển (float, race condition số dư, webhook lặp, lệch ngày chốt sao kê) qua 15 bài)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `fee_einvoice_xml_builder.py` tính phí giao dịch hỗn hợp + thuế GTGT và kiểm tra hợp lệ cấu trúc XML XSD mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `fee_einvoice_xml_builder.py` tính phí giao dịch hỗn hợp + thuế GTGT và kiểm tra hợp lệ cấu trúc XML XSD mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế bảng quy tắc phí theo hiệu lực ngày hiệu chỉnh (effective-dated rules) và xuất cấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Động Cơ Tính Biểu Phí Bậc Thang, Thuế GTGT & Sinh Dữ Liệu Hóa Đơn Điện Tử XML (Nghị Định 70/2025/NĐ-CP)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế bảng quy tắc phí theo hiệu lực ngày hiệu chỉnh (effective-dated rules) và xuất cấu trúc XML hóa đơn chuẩn quy định hiện hành 2025–2026.
- Bài 2: Triển khai & kiểm chứng Mô-đun `fee_einvoice_xml_builder.py` tính phí giao dịch hỗn hợp + thuế GTGT và kiểm tra hợp lệ cấu trúc XML XSD mẫu
- Sản phẩm đầu ra kiểm chứng: Mô-đun `fee_einvoice_xml_builder.py` tính phí giao dịch hỗn hợp + thuế GTGT và kiểm tra hợp lệ cấu trúc XML XSD mẫu

**Tags:** #k9_modern_2026_agents_fintech #day65 #tiered_fee_engine #einvoice_xml #nd70_2025

---

## Day 66 — Ôn Tập Tích Lũy Giữa Chương: Sổ Cái Kép TT200/IFRS 2025–2026, `VietQR` EMVCo & Đối Soát 3 Chiều
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Rà soát các lỗ hổng làm lệch tiền kinh điển (float, race condition số dư, webhook lặp, lệch ngày chốt sao kê) qua 15 bài toán thực chiến.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`): Phân tích cấu trúc Tag-Length-Value lồng nhau (ID `00`..`63`), mã ngân hàng thụ hưởng, số tiền động,; Day 63 (Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự): Xử lý an toàn khi cổng thanh toán gửi lặp 5 lần cùng 1 thông báo hoặc báo Hoàn tiền đến trước báo Th; Day 64 (Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1): Khớp tự động hàng trăm nghìn giao dịch theo mã tham chiếu, dung sai thời gian qua nửa đêm, phí khấu ; Day 65 (Động Cơ Tính Biểu Phí Bậc Thang, Thuế GTGT & Sinh Dữ Liệu Hóa Đơn Điện Tử XML (Nghị Định 70/2025/NĐ-CP)): Thiết kế bảng quy tắc phí theo hiệu lực ngày hiệu chỉnh (effective-dated rules) và xuất cấu trúc XML
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Danh mục kiểm tra an toàn hệ thống thanh toán + kiểm chứng liên hoàn từ sinh mã VietQR đến hạch toán sổ cái
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Danh mục kiểm tra an toàn hệ thống thanh toán + kiểm chứng liên hoàn từ sinh mã VietQR đến hạch toán sổ cái; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Rà soát các lỗ hổng làm lệch tiền kinh điển (float, race condition số dư, webhook lặp, lệc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Giữa Chương: Sổ Cái Kép TT200/IFRS 2025–2026, `VietQR` EMVCo & Đối Soát 3 Chiều
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát các lỗ hổng làm lệch tiền kinh điển (float, race condition số dư, webhook lặp, lệch ngày chốt sao kê) qua 15 bài toán thực chiến.
- Bài 2: Triển khai & kiểm chứng Danh mục kiểm tra an toàn hệ thống thanh toán + kiểm chứng liên hoàn từ sinh mã VietQR đến hạch toán sổ cái
- Sản phẩm đầu ra kiểm chứng: Danh mục kiểm tra an toàn hệ thống thanh toán + kiểm chứng liên hoàn từ sinh mã VietQR đến hạch toán sổ cái

**Tags:** #k9_modern_2026_agents_fintech #day66 #review #double_entry_ledger #vietqr #three_way_reconciliation

---

## Day 67 — Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định dạng kế toán âm đóng ngoặc, cố định tiêu đề in và khóa ô công thức (chuẩn biểu mẫu TT200 2025–2026).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`) (Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè số cứng đè mất công thức trong )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ `corp_ledger_xlsx_exporter.py` xuất bộ 4 sheet Báo cáo tài chính có liên kết công thức chéo và bảo vệ cấu trúc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Động cơ `corp_ledger_xlsx_exporter.py` xuất bộ 4 sheet Báo cáo tài chính có liên kết công thức chéo và bảo vệ cấu trúc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định dạng kế toán âm đóng ngoặc, cố định tiêu đề in và khóa ô công thức (chuẩn biểu mẫu TT200 2025–2026).
- Bài 2: Triển khai & kiểm chứng Động cơ `corp_ledger_xlsx_exporter.py` xuất bộ 4 sheet Báo cáo tài chính có liên kết công thức chéo và bảo vệ cấu trúc
- Sản phẩm đầu ra kiểm chứng: Động cơ `corp_ledger_xlsx_exporter.py` xuất bộ 4 sheet Báo cáo tài chính có liên kết công thức chéo và bảo vệ cấu trúc

**Tags:** #k9_modern_2026_agents_fintech #day67 #xlsxwriter_streaming #accounting_number_format #sheet_protection

---

## Day 68 — Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè số cứng đè mất công thức trong tệp báo cáo gửi về.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô): Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định dạng kế toá
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 69: Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG) (Dùng CSS Paged Media tạo tiêu đề/chân trang lặp lại tự động, đánh số trang, chống cắt đôi khối chữ ký và nhúng trực tiếp)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `excel_formula_auditor.py` quét tệp `.xlsx` phát hiện 100% ô công thức bất thường và xuất báo cáo kiểm toán
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `excel_formula_auditor.py` quét tệp `.xlsx` phát hiện 100% ô công thức bất thường và xuất báo cáo kiểm toán; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè số cứng đè mất công thức trong tệp báo cáo gửi về.
- Bài 2: Triển khai & kiểm chứng Công cụ `excel_formula_auditor.py` quét tệp `.xlsx` phát hiện 100% ô công thức bất thường và xuất báo cáo kiểm toán
- Sản phẩm đầu ra kiểm chứng: Công cụ `excel_formula_auditor.py` quét tệp `.xlsx` phát hiện 100% ô công thức bất thường và xuất báo cáo kiểm toán

**Tags:** #k9_modern_2026_agents_fintech #day68 #excel_formula_audit #cashflow_chart #openpyxl_styles

---

## Day 69 — Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng CSS Paged Media tạo tiêu đề/chân trang lặp lại tự động, đánh số trang, chống cắt đôi khối chữ ký và nhúng trực tiếp biểu đồ/mã VietQR dạng vector sắc nét ở mọi mức phóng đại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô): Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định dạng kế toá; Day 68 (Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)): Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè số cứng đè 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 70: Sinh Hàng Loạt Chứng Từ Tốc Độ Cao Với `ReportLab Platypus` (`Flowables`, Bảng Đa Trang & Lưu Trữ `PDF/A`) (Tạo hàng nghìn phiếu thu/chi và biên bản đối soát mỗi phút bằng bố cục dòng chảy `Platypus`, nhúng font tiếng Việt Unico)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình kết xuất `weasyprint_statement_builder.py` sinh sao kê tài khoản đa trang chuẩn A4 sắc nét từ mẫu HTML/Jinja2
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình kết xuất `weasyprint_statement_builder.py` sinh sao kê tài khoản đa trang chuẩn A4 sắc nét từ mẫu HTML/Jinja2; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng CSS Paged Media tạo tiêu đề/chân trang lặp lại tự động, đánh số trang, chống cắt đôi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng CSS Paged Media tạo tiêu đề/chân trang lặp lại tự động, đánh số trang, chống cắt đôi khối chữ ký và nhúng trực tiếp biểu đồ/mã VietQR dạng vector sắc nét ở mọi mức phóng đại.
- Bài 2: Triển khai & kiểm chứng Trình kết xuất `weasyprint_statement_builder.py` sinh sao kê tài khoản đa trang chuẩn A4 sắc nét từ mẫu HTML/Jinja2
- Sản phẩm đầu ra kiểm chứng: Trình kết xuất `weasyprint_statement_builder.py` sinh sao kê tài khoản đa trang chuẩn A4 sắc nét từ mẫu HTML/Jinja2

**Tags:** #k9_modern_2026_agents_fintech #day69 #weasyprint #css_paged_media #vector_svg_pdf

---

## Day 70 — Sinh Hàng Loạt Chứng Từ Tốc Độ Cao Với `ReportLab Platypus` (`Flowables`, Bảng Đa Trang & Lưu Trữ `PDF/A`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo hàng nghìn phiếu thu/chi và biên bản đối soát mỗi phút bằng bố cục dòng chảy `Platypus`, nhúng font tiếng Việt Unicode đầy đủ phục vụ lưu trữ dài hạn 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô): Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định dạng kế toá; Day 68 (Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)): Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè số cứng đè ; Day 69 (Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG)): Dùng CSS Paged Media tạo tiêu đề/chân trang lặp lại tự động, đánh số trang, chống cắt đôi khối chữ k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 71: Ký Số Mật Mã Tài Liệu PDF Chuẩn `PAdES` Với `pyHanko`: Chứng Thư `X.509`, Dấu Thời Gian & Đa Chữ Ký (Ký số bất biến lên chứng từ PDF kèm khung hiển thị con dấu, hỗ trợ ký nháy kế toán trưởng → ký duyệt giám đốc (`Incremen)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `reportlab_voucher_engine.py` kết xuất lô 500 chứng từ kế toán tiếng Việt có mã kiểm tra và tổng cộng đầu/cuối trang
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `reportlab_voucher_engine.py` kết xuất lô 500 chứng từ kế toán tiếng Việt có mã kiểm tra và tổng cộng đầu/cuối trang; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo hàng nghìn phiếu thu/chi và biên bản đối soát mỗi phút bằng bố cục dòng chảy `Platypus
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Sinh Hàng Loạt Chứng Từ Tốc Độ Cao Với `ReportLab Platypus` (`Flowables`, Bảng Đa Trang & Lưu Trữ `PDF/A`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo hàng nghìn phiếu thu/chi và biên bản đối soát mỗi phút bằng bố cục dòng chảy `Platypus`, nhúng font tiếng Việt Unicode đầy đủ phục vụ lưu trữ dài hạn 2025–2026.
- Bài 2: Triển khai & kiểm chứng Mô-đun `reportlab_voucher_engine.py` kết xuất lô 500 chứng từ kế toán tiếng Việt có mã kiểm tra và tổng cộng đầu/cuối trang
- Sản phẩm đầu ra kiểm chứng: Mô-đun `reportlab_voucher_engine.py` kết xuất lô 500 chứng từ kế toán tiếng Việt có mã kiểm tra và tổng cộng đầu/cuối trang

**Tags:** #k9_modern_2026_agents_fintech #day70 #reportlab_platypus #pdfa_archival #batch_vouchers

---

## Day 71 — Ký Số Mật Mã Tài Liệu PDF Chuẩn `PAdES` Với `pyHanko`: Chứng Thư `X.509`, Dấu Thời Gian & Đa Chữ Ký
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ký số bất biến lên chứng từ PDF kèm khung hiển thị con dấu, hỗ trợ ký nháy kế toán trưởng → ký duyệt giám đốc (`Incremental Save`) và kiểm tra tính toàn vẹn chữ ký chuẩn hiện hành 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô): Ghi trực tiếp 200.000 dòng sổ nhật ký chung ra tệp `.xlsx` với RAM phẳng dưới 50MB, định dạng kế toá; Day 68 (Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)): Tự động dựng biểu đồ biến động doanh thu–chi phí–lợi nhuận và quét phát hiện ô bị ghi đè số cứng đè ; Day 69 (Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG)): Dùng CSS Paged Media tạo tiêu đề/chân trang lặp lại tự động, đánh số trang, chống cắt đôi khối chữ k; Day 70 (Sinh Hàng Loạt Chứng Từ Tốc Độ Cao Với `ReportLab Platypus` (`Flowables`, Bảng Đa Trang & Lưu Trữ `PDF/A`)): Tạo hàng nghìn phiếu thu/chi và biên bản đối soát mỗi phút bằng bố cục dòng chảy `Platypus`, nhúng f
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `pyhanko_pades_signer.py` tạo chuỗi chứng thư thử nghiệm cục bộ, ký 2 cấp liên tiếp và phát hiện tức thì nếu PDF bị sửa 1 ký tự
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `pyhanko_pades_signer.py` tạo chuỗi chứng thư thử nghiệm cục bộ, ký 2 cấp liên tiếp và phát hiện tức thì nếu PDF bị sửa 1 ký tự; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ký số bất biến lên chứng từ PDF kèm khung hiển thị con dấu, hỗ trợ ký nháy kế toán trưởng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ký Số Mật Mã Tài Liệu PDF Chuẩn `PAdES` Với `pyHanko`: Chứng Thư `X.509`, Dấu Thời Gian & Đa Chữ Ký
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ký số bất biến lên chứng từ PDF kèm khung hiển thị con dấu, hỗ trợ ký nháy kế toán trưởng → ký duyệt giám đốc (`Incremental Save`) và kiểm tra tính toàn vẹn chữ ký chuẩn hiện hành 2025–2026.
- Bài 2: Triển khai & kiểm chứng Hệ thống `pyhanko_pades_signer.py` tạo chuỗi chứng thư thử nghiệm cục bộ, ký 2 cấp liên tiếp và phát hiện tức thì nếu PDF bị sửa 1 ký tự
- Sản phẩm đầu ra kiểm chứng: Hệ thống `pyhanko_pades_signer.py` tạo chuỗi chứng thư thử nghiệm cục bộ, ký 2 cấp liên tiếp và phát hiện tức thì nếu PDF bị sửa 1 ký tự

**Tags:** #k9_modern_2026_agents_fintech #day71 #pyhanko #pades_signature #incremental_pdf_sign

---

## Day 72 — Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng hóa đơn và cổng nhận thông báo thanh toán chống trùng lặp (chuẩn TT200/IFRS 2025–2026).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 73: Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io` (Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán duyệt khoản lệch lớn và thực th)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `aegis_finops/ledger_service/` vượt qua bộ kiểm thử đồng thời 100 giao dịch bảo toàn cân đối Nợ/Có tuyệt đối
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `aegis_finops/ledger_service/` vượt qua bộ kiểm thử đồng thời 100 giao dịch bảo toàn cân đối Nợ/Có tuyệt đối; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng hóa đơn và cổng nhận thông báo thanh toán chống trùng lặp (chuẩn TT200/IFRS 2025–2026).
- Bài 2: Triển khai & kiểm chứng Gói `aegis_finops/ledger_service/` vượt qua bộ kiểm thử đồng thời 100 giao dịch bảo toàn cân đối Nợ/Có tuyệt đối
- Sản phẩm đầu ra kiểm chứng: Gói `aegis_finops/ledger_service/` vượt qua bộ kiểm thử đồng thời 100 giao dịch bảo toàn cân đối Nợ/Có tuyệt đối

**Tags:** #k9_modern_2026_agents_fintech #day72 #capstone #aegis_finops #double_entry_core

---

## Day 73 — Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán duyệt khoản lệch lớn và thực thi Saga hoàn tiền an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 72 (Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến): Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng hóa đơn và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 74: Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI` (Xây máy chủ `FastMCP` chỉ đọc truy vấn sổ cái/chênh lệch (đối chiếu chuẩn TT200/IFRS 2025–2026), nối vào tác tử `Pydanti)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `aegis_finops/temporal_workflows/` kèm kiểm thử tua thời gian xác minh quy trình leo thang duyệt và hoàn tác lỗi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `aegis_finops/temporal_workflows/` kèm kiểm thử tua thời gian xác minh quy trình leo thang duyệt và hoàn tác lỗi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán duyệt khoản lệch lớn và thực thi Saga hoàn tiền an toàn.
- Bài 2: Triển khai & kiểm chứng Gói `aegis_finops/temporal_workflows/` kèm kiểm thử tua thời gian xác minh quy trình leo thang duyệt và hoàn tác lỗi
- Sản phẩm đầu ra kiểm chứng: Gói `aegis_finops/temporal_workflows/` kèm kiểm thử tua thời gian xác minh quy trình leo thang duyệt và hoàn tác lỗi

**Tags:** #k9_modern_2026_agents_fintech #day73 #capstone #temporal_reconciliation #durable_saga

---

## Day 74 — Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây máy chủ `FastMCP` chỉ đọc truy vấn sổ cái/chênh lệch (đối chiếu chuẩn TT200/IFRS 2025–2026), nối vào tác tử `PydanticAI` giải thích nguyên nhân lệch sao kê có gắn giám sát chi phí token `OpenTelemetry`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 72 (Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến): Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng hóa đơn và; Day 73 (Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`): Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán duyệt khoản
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 75: Capstone Khóa 9 — Ngày 4/5: Buồng Lái Điều Hành (`NiceGUI` / `FastHTML`) + Xuất Sổ Excel & Sao Kê PDF Ký Số `pyHanko` (Dựng giao diện giám sát dòng tiền trực tiếp, duyệt xử lý giao dịch treo và xuất trọn bộ sổ kế toán Excel kèm biên bản PD)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `aegis_finops/ai_auditor/` trả lời truy vấn kiểm toán có trích dẫn mã bút toán gốc và kiểm soát hạn ngạch chi phí
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `aegis_finops/ai_auditor/` trả lời truy vấn kiểm toán có trích dẫn mã bút toán gốc và kiểm soát hạn ngạch chi phí; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây máy chủ `FastMCP` chỉ đọc truy vấn sổ cái/chênh lệch (đối chiếu chuẩn TT200/IFRS 2025–
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây máy chủ `FastMCP` chỉ đọc truy vấn sổ cái/chênh lệch (đối chiếu chuẩn TT200/IFRS 2025–2026), nối vào tác tử `PydanticAI` giải thích nguyên nhân lệch sao kê có gắn giám sát chi phí token `OpenTelemetry`.
- Bài 2: Triển khai & kiểm chứng Gói `aegis_finops/ai_auditor/` trả lời truy vấn kiểm toán có trích dẫn mã bút toán gốc và kiểm soát hạn ngạch chi phí
- Sản phẩm đầu ra kiểm chứng: Gói `aegis_finops/ai_auditor/` trả lời truy vấn kiểm toán có trích dẫn mã bút toán gốc và kiểm soát hạn ngạch chi phí

**Tags:** #k9_modern_2026_agents_fintech #day74 #capstone #ai_auditor #fastmcp_ledger

---

## Day 75 — Capstone Khóa 9 — Ngày 4/5: Buồng Lái Điều Hành (`NiceGUI` / `FastHTML`) + Xuất Sổ Excel & Sao Kê PDF Ký Số `pyHanko`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng giao diện giám sát dòng tiền trực tiếp, duyệt xử lý giao dịch treo và xuất trọn bộ sổ kế toán Excel kèm biên bản PDF đóng dấu chữ ký số PAdES hai cấp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 72 (Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến): Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng hóa đơn và; Day 73 (Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`): Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán duyệt khoản; Day 74 (Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI`): Xây máy chủ `FastMCP` chỉ đọc truy vấn sổ cái/chênh lệch (đối chiếu chuẩn TT200/IFRS 2025–2026), nối
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 76: Capstone Khóa 9 — Ngày 5/5: Kiểm Thử Fuzzing Bất Biến Tài Chính, Replay Lịch Sử `Temporal` & Đóng Gói `AegisFinOps` (Chạy kiểm thử thuộc tính Hypothesis trên sổ cái, diễn tập sập Worker giữa lúc đối soát, kiểm định chữ ký số PDF và hoàn )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `aegis_finops/cockpit_and_reports/` vận hành mượt từ màn hình điều hành đến xuất chứng từ ký số hợp lệ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `aegis_finops/cockpit_and_reports/` vận hành mượt từ màn hình điều hành đến xuất chứng từ ký số hợp lệ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dựng giao diện giám sát dòng tiền trực tiếp, duyệt xử lý giao dịch treo và xuất trọn bộ sổ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 9 — Ngày 4/5: Buồng Lái Điều Hành (`NiceGUI` / `FastHTML`) + Xuất Sổ Excel & Sao Kê PDF Ký Số `pyHanko`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng giao diện giám sát dòng tiền trực tiếp, duyệt xử lý giao dịch treo và xuất trọn bộ sổ kế toán Excel kèm biên bản PDF đóng dấu chữ ký số PAdES hai cấp.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `aegis_finops/cockpit_and_reports/` vận hành mượt từ màn hình điều hành đến xuất chứng từ ký số hợp lệ
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `aegis_finops/cockpit_and_reports/` vận hành mượt từ màn hình điều hành đến xuất chứng từ ký số hợp lệ

**Tags:** #k9_modern_2026_agents_fintech #day75 #capstone #finops_cockpit #signed_pdf_reports

---

## Day 76 — Capstone Khóa 9 — Ngày 5/5: Kiểm Thử Fuzzing Bất Biến Tài Chính, Replay Lịch Sử `Temporal` & Đóng Gói `AegisFinOps`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech | Chương: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn | Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy kiểm thử thuộc tính Hypothesis trên sổ cái, diễn tập sập Worker giữa lúc đối soát, kiểm định chữ ký số PDF và hoàn thiện hồ sơ kiến trúc sản phẩm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 72 (Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến): Dựng lõi tài khoản đa tiền tệ, giữ/trừ tiền nguyên tử, sinh mã VietQR EMVCo động cho từng hóa đơn và; Day 73 (Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`): Lập trình Workflow bền vững tự chạy đối soát 3 chiều theo lịch, gửi tín hiệu chờ kế toán duyệt khoản; Day 74 (Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI`): Xây máy chủ `FastMCP` chỉ đọc truy vấn sổ cái/chênh lệch (đối chiếu chuẩn TT200/IFRS 2025–2026), nối; Day 75 (Capstone Khóa 9 — Ngày 4/5: Buồng Lái Điều Hành (`NiceGUI` / `FastHTML`) + Xuất Sổ Excel & Sao Kê PDF Ký Số `pyHanko`): Dựng giao diện giám sát dòng tiền trực tiếp, duyệt xử lý giao dịch treo và xuất trọn bộ sổ kế toán E
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử chấp nhận `aegis_finops/tests_acceptance/` đạt 100% PASS cùng tài liệu vận hành `AEGIS_ARCHITECTURE.md`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử chấp nhận `aegis_finops/tests_acceptance/` đạt 100% PASS cùng tài liệu vận hành `AEGIS_ARCHITECTURE.md`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy kiểm thử thuộc tính Hypothesis trên sổ cái, diễn tập sập Worker giữa lúc đối soát, ki
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 9 — Ngày 5/5: Kiểm Thử Fuzzing Bất Biến Tài Chính, Replay Lịch Sử `Temporal` & Đóng Gói `AegisFinOps`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy kiểm thử thuộc tính Hypothesis trên sổ cái, diễn tập sập Worker giữa lúc đối soát, kiểm định chữ ký số PDF và hoàn thiện hồ sơ kiến trúc sản phẩm.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử chấp nhận `aegis_finops/tests_acceptance/` đạt 100% PASS cùng tài liệu vận hành `AEGIS_ARCHITECTURE.md`
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử chấp nhận `aegis_finops/tests_acceptance/` đạt 100% PASS cùng tài liệu vận hành `AEGIS_ARCHITECTURE.md`

**Tags:** #k9_modern_2026_agents_fintech #day76 #capstone #financial_invariants #acceptance_suite

---
