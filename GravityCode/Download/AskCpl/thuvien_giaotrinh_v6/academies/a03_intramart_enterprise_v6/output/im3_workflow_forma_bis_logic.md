# Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner

> **Mã khóa:** `im3_workflow_forma_bis_logic` · **Tổng số ngày:** 45 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** im1_arch_setup_security_master, im2_script_java_frameworks
> **Mục tiêu:** Làm chủ trọn vẹn hệ sinh thái quy trình phê duyệt điện tử (Ringisho) cốt lõi của NTT Data intra-mart: thiết kế lưu đồ `IM-Workflow` đa cấp, song song, rẽ nhánh hạn mức, kiêm nhiệm và ủy quyền; lập trình `ActionProcess`, `ArriveProcess`, `MatterEndProcess`, `TargetPlugin` và duyệt hàng loạt; dựng nhanh biểu mẫu điện tử với `FormatCreator` / `IM-FormaDesigner` + `IM-BIS`; và thiết kế luồng tích hợp hậu trường `REST`/`SOAP`/`SQL` bằng `IM-LogicDesigner`.

> **Lưu ý môi trường / an toàn:** Thực hành trực tiếp trên môi trường iAP Accel Platform (kèm IM-Workflow, Forma, BIS, LogicDesigner) trên Docker cục bộ.

# Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền

## Day 1 — Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Active Matter`) và hồ sơ đã hoàn tất (`Archived Matter`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận) (Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau khi lãnh đạo ký duyệt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Active Matter`) và hồ sơ đã hoàn tất (`Archived Matter`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`

**Tags:** #im3_workflow_forma_bis_logic #day1 #im_workflow_engine #flow_route_matter #versioned_workflow

---

## Day 2 — Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau khi lãnh đạo ký duyệt cuối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định (Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước khi chuyển lên Tổng g)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau khi lãnh đạo ký duyệt cuối.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`
- Sản phẩm đầu ra tự kiểm chứng: Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`

**Tags:** #im3_workflow_forma_bis_logic #day2 #apply_approve_nodes #confirm_notification_node #multi_step_route

---

## Day 3 — Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước khi chuyển lên Tổng giám đốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ; Day 2 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property` (Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 100 triệu tự động đẩy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước khi chuyển lên Tổng giám đốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`
- Sản phẩm đầu ra tự kiểm chứng: Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`

**Tags:** #im3_workflow_forma_bis_logic #day3 #horizontal_and_split #vertical_expansion_node #committee_approval

---

## Day 4 — Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 100 triệu tự động đẩy lên Ban Tổng giám đốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ; Day 2 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k; Day 3 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm (Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung được cho toàn bộ 20 )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 100 triệu tự động đẩy lên Ban Tổng giám đốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`

**Tags:** #im3_workflow_forma_bis_logic #day4 #branch_rule_condition #matter_property_key #budget_tier_routing

---

## Day 5 — Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung được cho toàn bộ 20 phòng ban.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ; Day 2 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k; Day 3 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k; Day 4 (Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`): Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 1
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`) (Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả ngược hồ sơ về chỉn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung được cho toàn bộ 20 phòng ban.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`

**Tags:** #im3_workflow_forma_bis_logic #day5 #auth_target_master #applicant_dept_post #reusable_org_route

---

## Day 6 — Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả ngược hồ sơ về chỉnh sửa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k; Day 3 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k; Day 4 (Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`): Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 1; Day 5 (Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm): Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`) (Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật màn hình duyệt gọn cho lã)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phé
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả ngược hồ sơ về chỉnh sửa.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`

**Tags:** #im3_workflow_forma_bis_logic #day6 #deputy_act_setting #pullback_sendback #reapply_workflow

---

## Day 7 — Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật màn hình duyệt gọn cho lãnh đạo đi công tác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k; Day 4 (Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`): Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 1; Day 5 (Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm): Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung ; Day 6 (Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)): Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật màn hình duyệt gọn cho lãnh đạo đi công tác.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`

**Tags:** #im3_workflow_forma_bis_logic #day7 #matter_reference_acl #smartphone_approval_ux #mobile_ringisho

---

## Day 8 — Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cần làm luôn phản hồi dưới 50ms.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp (Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua hàng của phòng bị tắc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách vi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cần làm luôn phản hồi dưới 50ms.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`

**Tags:** #im3_workflow_forma_bis_logic #day8 #imw_actv_matter #imw_cpl_matter #pending_task_sql

---

## Day 9 — Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua hàng của phòng bị tắc nghẽn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA` (Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng cho các đơn nằm chờ q)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua hàng của phòng bị tắc nghẽn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`

**Tags:** #im3_workflow_forma_bis_logic #day9 #matter_admin_rescue #reassign_approver #emergency_node_move

---

## Day 10 — Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng cho các đơn nằm chờ quá 48 giờ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ; Day 9 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai? (Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ hệ thống và bước con)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng cho các đơn nằm chờ quá 48 giờ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`

**Tags:** #im3_workflow_forma_bis_logic #day10 #workflow_mail_tpl #direct_approve_url #sla_overdue_alert

---

## Day 11 — Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ hệ thống và bước con người ký duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ; Day 9 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h; Day 10 (Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`): Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy (Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ mới không làm gãy đơn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ hệ thống và bước con người ký duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`

**Tags:** #im3_workflow_forma_bis_logic #day11 #im_bpm_engine #bpmn2_process #human_system_handoff

---

## Day 12 — Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ mới không làm gãy đơn cũ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ; Day 9 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h; Day 10 (Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`): Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng c; Day 11 (Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?): Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*` (Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình mở rộng bằng Java/Script )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ mới không làm gãy đơn cũ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`

**Tags:** #im3_workflow_forma_bis_logic #day12 #empty_node_fallback #flow_version_cutover #route_design_pitfalls

---

## Day 13 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình mở rộng bằng Java/Script Plugin.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h; Day 10 (Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`): Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng c; Day 11 (Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?): Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ ; Day 12 (Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy): Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ m
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình mở rộng bằng Java/Script Plugin.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`
- Sản phẩm đầu ra tự kiểm chứng: Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`

**Tags:** #im3_workflow_forma_bis_logic #day13 #review #im_workflow #dynamic_routing #matter_tables

---

# Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch

## Day 14 — Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNodeId`) và cách gọi cửa sổ ký duyệt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối (Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự động hoàn tác 100%.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `i
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNodeId`) và cách gọi cửa sổ ký duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`

**Tags:** #im3_workflow_forma_bis_logic #day14 #imw_screen_contract #user_data_id_link #modal_approve_dialog

---

## Day 15 — Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự động hoàn tác 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức (Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người duyệt cuối bấm đồng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự động hoàn tác 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`
- Sản phẩm đầu ra tự kiểm chứng: Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`

**Tags:** #im3_workflow_forma_bis_logic #day15 #action_process_plugin #shared_wf_transaction #approve_reject_hook

---

## Day 16 — Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người duyệt cuối bấm đồng ý.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod; Day 15 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban (Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc dự án gắn trên từng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người duyệt cuối bấm đồng ý.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`

**Tags:** #im3_workflow_forma_bis_logic #day16 #arrive_process_hook #matter_end_process #budget_reservation

---

## Day 17 — Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc dự án gắn trên từng mã đề tài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod; Day 15 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ; Day 16 (Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức): Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút (Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạch toán ở bước thẩm )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc dự án gắn trên từng mã đề tài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`
- Sản phẩm đầu ra tự kiểm chứng: Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`

**Tags:** #im3_workflow_forma_bis_logic #day17 #custom_target_plugin #project_based_approver #workflow_plugin_xml

---

## Day 18 — Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạch toán ở bước thẩm định tài chính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod; Day 15 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ; Day 16 (Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức): Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người ; Day 17 (Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban): Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback` (Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê duyệt luôn phản hồi tức th)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạch toán ở bước thẩm định tài chính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`
- Sản phẩm đầu ra tự kiểm chứng: Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`

**Tags:** #im3_workflow_forma_bis_logic #day18 #temporary_save_imw #step_level_field_edit #workflow_attachments

---

## Day 19 — Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê duyệt luôn phản hồi tức thì không giữ khóa DB.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ; Day 16 (Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức): Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người ; Day 17 (Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban): Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc; Day 18 (Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút): Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạ
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê duyệt luôn phản hồi tức thì không giữ khóa DB.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`

**Tags:** #im3_workflow_forma_bis_logic #day19 #wf_tx_mismatch_bug #slow_plugin_timeout #pullback_state_reset

---

## Day 20 — Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp hết hạn cần gia hạn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần (Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích hoạt đầy đủ `ActionPr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp hết hạn cần gia hạn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`

**Tags:** #im3_workflow_forma_bis_logic #day20 #apply_manager_api #programmatic_matter #system_triggered_wf

---

## Day 21 — Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích hoạt đầy đủ `ActionProcess` của từng đơn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến (Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu chuẩn văn hóa giấy t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích hoạt đầy đủ `ActionProcess` của từng đơn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`

**Tags:** #im3_workflow_forma_bis_logic #day21 #bulk_approval_imw #process_manager_api #partial_failure_report

---

## Day 22 — Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu chuẩn văn hóa giấy tờ Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h; Day 21 (Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần): Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối (Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng thái bảng nghiệp vụ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu chuẩn văn hóa giấy tờ Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`
- Sản phẩm đầu ra tự kiểm chứng: Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`

**Tags:** #im3_workflow_forma_bis_logic #day22 #japanese_hanko_box #matter_history_api #approval_audit_view

---

## Day 23 — Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng thái bảng nghiệp vụ đều khớp 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h; Day 21 (Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần): Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích h; Day 22 (Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến): Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ (Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa đơn duyệt và bảng dữ liệu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng thái bảng nghiệp vụ đều khớp 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`

**Tags:** #im3_workflow_forma_bis_logic #day23 #multi_actor_wf_test #state_machine_verify #sendback_regression

---

## Day 24 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa đơn duyệt và bảng dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h; Day 21 (Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần): Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích h; Day 22 (Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến): Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu ; Day 23 (Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối): Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa đơn duyệt và bảng dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`

**Tags:** #im3_workflow_forma_bis_logic #day24 #review #action_process #bulk_approval #workflow_api

---

# Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`)

## Day 25 — Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSDL mà không cần viết lệnh DDL tay.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động (Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng thuế GTGT (quy định)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý tron
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSDL mà không cần viết lệnh DDL tay.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`

**Tags:** #im3_workflow_forma_bis_logic #day25 #format_creator_v72 #im_formadesigner #auto_generated_tables

---

## Day 26 — Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng thuế GTGT (quy định 2025–2026).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner` (Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ sơ đã chuyển sang bướ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng thuế GTGT (quy định 2025–2026).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`

**Tags:** #im3_workflow_forma_bis_logic #day26 #forma_grid_table #auto_sum_formula #master_select_item

---

## Day 27 — Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ sơ đã chuyển sang bước Kế toán kiểm tra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD; Day 26 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì (Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách phòng ban theo thời gi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ sơ đã chuyển sang bước Kế toán kiểm tra.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`

**Tags:** #im3_workflow_forma_bis_logic #day27 #forma_item_rules #conditional_required #node_readonly_mode

---

## Day 28 — Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách phòng ban theo thời gian thực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD; Day 26 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng; Day 27 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java (Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trình khép kín chạy ngay)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách phòng ban theo thời gian thực.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`
- Sản phẩm đầu ra tự kiểm chứng: Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`

**Tags:** #im3_workflow_forma_bis_logic #day28 #forma_client_script #forma_server_event #realtime_budget_check

---

## Day 29 — Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trình khép kín chạy ngay.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD; Day 26 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng; Day 27 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s; Day 28 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner` (Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng dòng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trình khép kín chạy ngay.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`
- Sản phẩm đầu ra tự kiểm chứng: Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`

**Tags:** #im3_workflow_forma_bis_logic #day29 #im_bis_integrator #external_datasource_bis #lowcode_wf_binding

---

## Day 30 — Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng dòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng; Day 27 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s; Day 28 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph; Day 29 (Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java): Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trìn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện (Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang với bảng chi tiết l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng dòng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`

**Tags:** #im3_workflow_forma_bis_logic #day30 #forma_attachment_box #grid_csv_import_export #forma_print_layout

---

## Day 31 — Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang với bảng chi tiết lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s; Day 28 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph; Day 29 (Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java): Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trìn; Day 30 (Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`): Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS` (Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công cụ trực quan kết hợp mã t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang với bảng chi tiết lớn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`
- Sản phẩm đầu ra tự kiểm chứng: Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`

**Tags:** #im3_workflow_forma_bis_logic #day31 #forma_schema_evolution #large_grid_tuning #script_event_order

---

## Day 32 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công cụ trực quan kết hợp mã tùy chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph; Day 29 (Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java): Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trìn; Day 30 (Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`): Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng d; Day 31 (Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện): Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công cụ trực quan kết hợp mã tùy chỉnh.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`

**Tags:** #im3_workflow_forma_bis_logic #day32 #review #im_formadesigner #im_bis #format_creator

---

# Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3

## Day 33 — Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ luồng trực quan có thể kiểm thử ngay.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API (Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao thức JSON/HTTPS có xác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ luồng trực quan có thể kiểm thử ngay.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`
- Sản phẩm đầu ra tự kiểm chứng: Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`

**Tags:** #im3_workflow_forma_bis_logic #day33 #im_logicdesigner #visual_data_mapping #loop_branch_tasks

---

## Day 34 — Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao thức JSON/HTTPS có xác thực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng (Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn tác sạch khi gặp lỗi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao thức JSON/HTTPS có xác thực.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`
- Sản phẩm đầu ra tự kiểm chứng: Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`

**Tags:** #im3_workflow_forma_bis_logic #day34 #logicdesigner_rest_api #sql_task_logicflow #external_webhook_call

---

## Day 35 — Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn tác sạch khi gặp lỗi giữa luồng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l; Day 34 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng (Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có sẵn trong bảng công c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn tác sạch khi gặp lỗi giữa luồng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`

**Tags:** #im3_workflow_forma_bis_logic #day35 #logicflow_job_trigger #logic_tx_boundary #codeless_batch_flow

---

## Day 36 — Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có sẵn trong bảng công cụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l; Day 34 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th; Day 35 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo (Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà không đứt gãy ngữ c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có sẵn trong bảng công cụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`
- Sản phẩm đầu ra tự kiểm chứng: Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`

**Tags:** #im3_workflow_forma_bis_logic #day36 #user_defined_task_im #reusable_logic_block #java_logic_extension

---

## Day 37 — Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà không đứt gãy ngữ cảnh lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l; Day 34 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th; Day 35 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn ; Day 36 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật (Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi công thức tính toán.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigne
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà không đứt gãy ngữ cảnh lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`

**Tags:** #im3_workflow_forma_bis_logic #day37 #bis_action_logicflow #logic_error_boundary #end_to_end_lowcode

---

## Day 38 — Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi công thức tính toán.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th; Day 35 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn ; Day 36 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s; Day 37 (Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo): Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng (Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn cho mọi khối gọi HT)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi công thức tính toán.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`
- Sản phẩm đầu ra tự kiểm chứng: Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`

**Tags:** #im3_workflow_forma_bis_logic #day38 #logicflow_test_cases #mock_rest_response #lowcode_qa_verify

---

## Day 39 — Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn cho mọi khối gọi HTTP bên ngoài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn ; Day 36 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s; Day 37 (Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo): Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà; Day 38 (Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật): Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi cô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner` (Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết Plugin Java tùy chỉnh sâ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn cho mọi khối gọi HTTP bên ngoài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`

**Tags:** #im3_workflow_forma_bis_logic #day39 #logicflow_n_plus_1 #http_task_timeout #flow_version_governance

---

## Day 40 — Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết Plugin Java tùy chỉnh sâu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s; Day 37 (Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo): Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà; Day 38 (Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật): Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi cô; Day 39 (Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng): Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết Plugin Java tùy chỉnh sâu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`
- Sản phẩm đầu ra tự kiểm chứng: Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`

**Tags:** #im3_workflow_forma_bis_logic #day40 #review #im_logicdesigner #forma_bis_workflow #architecture_matrix

---

## Day 41 — Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh và đính kèm ảnh chụp hóa đơn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay (Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi đơn nội địa đi tuyến)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh và đính kèm ảnh chụp hóa đơn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`
- Sản phẩm đầu ra tự kiểm chứng: Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`

**Tags:** #im3_workflow_forma_bis_logic #day41 #travel_request_forma #expense_settlement_grid #allowance_policy_2026

---

## Day 42 — Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi đơn nội địa đi tuyến rút gọn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán (Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ số tiền đã tạm ứng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi đơn nội địa đi tuyến rút gọn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`
- Sản phẩm đầu ra tự kiểm chứng: Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`

**Tags:** #im3_workflow_forma_bis_logic #day42 #overseas_trip_branch #dynamic_org_approvers #hr_confirm_step

---

## Day 43 — Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ số tiền đã tạm ứng trước đó.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh; Day 42 (Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay): Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API` (Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư thông báo ngày chuyển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ số tiền đã tạm ứng trước đó.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`

**Tags:** #im3_workflow_forma_bis_logic #day43 #advance_balance_offset #quarterly_budget_lock #reapply_unlock_hook

---

## Day 44 — Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư thông báo ngày chuyển khoản cho nhân viên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh; Day 42 (Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay): Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi ; Day 43 (Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán): Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói (Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của lưu đồ trước khi xuất gói)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư thông báo ngày chuyển khoản cho nhân viên.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`
- Sản phẩm đầu ra tự kiểm chứng: Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`

**Tags:** #im3_workflow_forma_bis_logic #day44 #journal_entry_gen #rest_erp_connector #payout_notify_flow

---

## Day 45 — Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner | Chương: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của lưu đồ trước khi xuất gói triển khai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh; Day 42 (Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay): Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi ; Day 43 (Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán): Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ; Day 44 (Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`): Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư t
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của lưu đồ trước khi xuất gói triển khai.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`
- Sản phẩm đầu ra tự kiểm chứng: Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`

**Tags:** #im3_workflow_forma_bis_logic #day45 #six_scenario_matrix #zero_balance_drift #bis_export_bundle

---
