# Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động

> **Mã khóa:** `acc08_management_accounting_budgeting` · **Tổng số ngày:** 44 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** acc04_payroll_revenue_and_fs_tt99, acc07_cost_accounting_and_special_sectors
> **Mục tiêu:** Nâng tầm kế toán viên ghi sổ quá khứ thành Kế toán quản trị (`FP&A / Management Accountant`) đồng hành cùng Giám đốc ra quyết định giá, cắt lỗ bộ phận và kiểm soát ngân sách.

> **Lưu ý môi trường / an toàn:** Nội dung cập nhật theo Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026 thay TT 200/2014), Luật Thuế GTGT 48/2024/QH15, Luật Thuế TNDN 67/2025/QH15 và NĐ 70/2025/NĐ-CP. | Tài liệu phục vụ đào tạo nghiệp vụ kế toán – thuế – kiểm toán; không thay thế văn bản tư vấn pháp lý hoặc ý kiến kiểm toán độc lập chính thức.

# Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`)

## Day 1 — Kế Toán Tài Chính (`Cho Thuế & Ngân Hàng`) Khác Kế Toán Quản Trị (`Cho Giám Đốc Ra Quyết Định Hàng Tuần`) Ở Điểm Nào?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt theo phòng ban) và độ chi tiết theo SKU/khách
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy (Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng thiết kế cấu trúc Bộ Báo cáo Quản trị Nội bộ 1 tháng cho Ban Giám Đốc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng thiết kế cấu trúc Bộ Báo cáo Quản trị Nội bộ 1 tháng cho Ban Giám Đốc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Tài Chính (`Cho Thuế & Ngân Hàng`) Khác Kế Toán Quản Trị (`Cho Giám Đốc Ra Quyết Định Hàng Tuần`) Ở Điểm Nào?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt theo phòng ban) và độ chi tiết theo SKU/khách
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng thiết kế cấu trúc Bộ Báo cáo Quản trị Nội bộ 1 tháng cho Ban Giám Đốc
- Sản phẩm đầu ra tự kiểm chứng: Bảng thiết kế cấu trúc Bộ Báo cáo Quản trị Nội bộ 1 tháng cho Ban Giám Đốc

**Tags:** #acc08_management_accounting_budgeting #day1 #ke_toan_quan_tri_vs_tai_chinh #bao_cao_noi_bo

---

## Day 2 — Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kế Toán Tài Chính (`Cho Thuế & Ngân Hàng`) Khác Kế Toán Quản Trị (`Cho Giám Đốc Ra Quyết Định Hàng Tuần`) Ở Điểm Nào?): Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt theo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo? (Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` sang tồn kho `155` làm )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập lập hàm chi phí `Y = a + bX` từ dữ liệu 12 tháng hóa đơn điện và chi phí vận hành kho
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập lập hàm chi phí `Y = a + bX` từ dữ liệu 12 tháng hóa đơn điện và chi phí vận hành kho; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập lập hàm chi phí `Y = a + bX` từ dữ liệu 12 tháng hóa đơn điện và chi phí vận hành kho
- Sản phẩm đầu ra tự kiểm chứng: Bài tập lập hàm chi phí `Y = a + bX` từ dữ liệu 12 tháng hóa đơn điện và chi phí vận hành kho

**Tags:** #acc08_management_accounting_budgeting #day2 #chi_phi_hon_hop #high_low_method

---

## Day 3 — Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` sang tồn kho `155` làm lãi giả tạm tăng lên!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kế Toán Tài Chính (`Cho Thuế & Ngân Hàng`) Khác Kế Toán Quản Trị (`Cho Giám Đốc Ra Quyết Định Hàng Tuần`) Ở Điểm Nào?): Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt theo ; Day 2 (Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy): Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`) (Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp kéo tụt điểm hòa vốn chu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính đối chiếu chênh lệch lợi nhuận giữa Absorption Costing và Variable Costing khi tồn kho thay đổi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính đối chiếu chênh lệch lợi nhuận giữa Absorption Costing và Variable Costing khi tồn kho thay đổi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` sang tồn kho `155` làm lãi giả tạm tăng lên!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính đối chiếu chênh lệch lợi nhuận giữa Absorption Costing và Variable Costing khi tồn kho thay đổi
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính đối chiếu chênh lệch lợi nhuận giữa Absorption Costing và Variable Costing khi tồn kho thay đổi

**Tags:** #acc08_management_accounting_budgeting #day3 #absorption_vs_variable #bay_ton_kho_day_lai

---

## Day 4 — Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp kéo tụt điểm hòa vốn chung ra sao
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kế Toán Tài Chính (`Cho Thuế & Ngân Hàng`) Khác Kế Toán Quản Trị (`Cho Giám Đốc Ra Quyết Định Hàng Tuần`) Ở Điểm Nào?): Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt theo ; Day 2 (Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy): Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế; Day 3 (Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo?): Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` san
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Phương Pháp Tính Giá Thành Theo Hoạt Động (`Activity-Based Costing — ABC`) Khắc Phục Méo Mó Của Phân Bổ Theo Giờ Công Truyền Thống (Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm tra chất lượng gấp 10 lần )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính điểm hòa vốn và sản lượng mục tiêu lãi 500 triệu cho chuỗi bán 3 dòng sản phẩm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính điểm hòa vốn và sản lượng mục tiêu lãi 500 triệu cho chuỗi bán 3 dòng sản phẩm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm
- Bài 2: thấy ngay việc bán nhiều món biên thấp kéo tụt điểm hòa vốn chung ra sao
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính điểm hòa vốn và sản lượng mục tiêu lãi 500 triệu cho chuỗi bán 3 dòng sản phẩm

**Tags:** #acc08_management_accounting_budgeting #day4 #cvp_da_san_pham #so_du_dam_phi

---

## Day 5 — Phương Pháp Tính Giá Thành Theo Hoạt Động (`Activity-Based Costing — ABC`) Khắc Phục Méo Mó Của Phân Bổ Theo Giờ Công Truyền Thống
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm tra chất lượng gấp 10 lần sản phẩm lô lớn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kế Toán Tài Chính (`Cho Thuế & Ngân Hàng`) Khác Kế Toán Quản Trị (`Cho Giám Đốc Ra Quyết Định Hàng Tuần`) Ở Điểm Nào?): Đối chiếu 7 trục: hướng thời gian (quá khứ vs tương lai), quy chuẩn (`TT 99/2025` vs linh hoạt theo ; Day 2 (Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy): Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế; Day 3 (Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo?): Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` san; Day 4 (Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`)): Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp kéo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Ứng Dụng `ABC` Đo Lợi Nhuận Thực Theo Từng Khách Hàng B2B (`Customer Profitability`): Phát Hiện Khách Mua Nhiều Nhưng Gây Lỗ Vì Đòi Hỏi Giao Gấp & Đổi Trả (Phân bổ chi phí giao hàng lẻ, hỗ trợ kỹ thuật và công nợ vào từng khách hàng để phân loại Khách Hàng Kim Cương vs Khách )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính lại giá thành 2 mã hàng (lô lớn chuẩn vs lô nhỏ phức tạp) theo `ABC Costing` qua 4 Cost Drivers
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính lại giá thành 2 mã hàng (lô lớn chuẩn vs lô nhỏ phức tạp) theo `ABC Costing` qua 4 Cost Drivers; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phương Pháp Tính Giá Thành Theo Hoạt Động (`Activity-Based Costing — ABC`) Khắc Phục Méo Mó Của Phân Bổ Theo Giờ Công Truyền Thống
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm tra chất lượng gấp 10 lần sản phẩm lô lớn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính lại giá thành 2 mã hàng (lô lớn chuẩn vs lô nhỏ phức tạp) theo `ABC Costing` qua 4 Cost Drivers
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính lại giá thành 2 mã hàng (lô lớn chuẩn vs lô nhỏ phức tạp) theo `ABC Costing` qua 4 Cost Drivers

**Tags:** #acc08_management_accounting_budgeting #day5 #abc_costing #cost_driver_phan_bo

---

## Day 6 — Ứng Dụng `ABC` Đo Lợi Nhuận Thực Theo Từng Khách Hàng B2B (`Customer Profitability`): Phát Hiện Khách Mua Nhiều Nhưng Gây Lỗ Vì Đòi Hỏi Giao Gấp & Đổi Trả
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân bổ chi phí giao hàng lẻ, hỗ trợ kỹ thuật và công nợ vào từng khách hàng để phân loại Khách Hàng Kim Cương vs Khách Ăn Mòn Lợi Nhuận
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Tách Chi Phí Hỗn Hợp (Điện Nhà Máy, Bảo Trì, Cước Kho) Thành Định Phí & Biến Phí Bằng Phương Pháp Cực Đại–Cực Tiểu (`High-Low`) & Hồi Quy): Xây hàm dự báo chi phí `Y = a + bX` theo sản lượng chạy máy hoặc số lượng đơn hàng thực tế; Day 3 (Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo?): Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` san; Day 4 (Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`)): Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp kéo ; Day 5 (Phương Pháp Tính Giá Thành Theo Hoạt Động (`Activity-Based Costing — ABC`) Khắc Phục Méo Mó Của Phân Bổ Theo Giờ Công Truyền Thống): Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm tra ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Kế Toán Chi Phí Theo Hoạt Động Dẫn Theo Thời Gian (`Time-Driven ABC`) Cho Doanh Nghiệp Dịch Vụ, Kho Vận & Y Tế (Thay vì phỏng vấn nhân viên chia % mất thời gian, chỉ ước lượng `Chi phí 1 phút công suất thực` nhân `Số phút chuẩn từng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lập Bảng xếp hạng lợi nhuận ròng theo 8 khách hàng lớn và đề xuất điều chỉnh điều khoản phục vụ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lập Bảng xếp hạng lợi nhuận ròng theo 8 khách hàng lớn và đề xuất điều chỉnh điều khoản phục vụ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân bổ chi phí giao hàng lẻ, hỗ trợ kỹ thuật và công nợ vào từng khách hàng để phân loại Khách
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ứng Dụng `ABC` Đo Lợi Nhuận Thực Theo Từng Khách Hàng B2B (`Customer Profitability`): Phát Hiện Khách Mua Nhiều Nhưng Gây Lỗ Vì Đòi Hỏi Giao Gấp & Đổi Trả
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân bổ chi phí giao hàng lẻ, hỗ trợ kỹ thuật và công nợ vào từng khách hàng để phân loại Khách Hàng Kim Cương vs Khách Ăn Mòn Lợi Nhuận
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lập Bảng xếp hạng lợi nhuận ròng theo 8 khách hàng lớn và đề xuất điều chỉnh điều khoản phục vụ
- Sản phẩm đầu ra tự kiểm chứng: Lập Bảng xếp hạng lợi nhuận ròng theo 8 khách hàng lớn và đề xuất điều chỉnh điều khoản phục vụ

**Tags:** #acc08_management_accounting_budgeting #day6 #loi_nhuan_theo_khach_hang #whale_curve

---

## Day 7 — Kế Toán Chi Phí Theo Hoạt Động Dẫn Theo Thời Gian (`Time-Driven ABC`) Cho Doanh Nghiệp Dịch Vụ, Kho Vận & Y Tế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay vì phỏng vấn nhân viên chia % mất thời gian, chỉ ước lượng `Chi phí 1 phút công suất thực` nhân `Số phút chuẩn từng thao tác`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Đối Chiếu Lợi Nhuận Theo `Giá Thành Toàn Bộ (Absorption)` vs `Giá Thành Biến Đổi (Variable/Contribution)`: Vì Sao Sản Xuất Đắp Kho Lại Làm Lãi Kế Toán Tăng Ảo?): Chứng minh trên 2 bảng KQKD: sản xuất thừa 10.000 cái để nằm kho đẩy một phần định phí SXC `627` san; Day 4 (Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`)): Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp kéo ; Day 5 (Phương Pháp Tính Giá Thành Theo Hoạt Động (`Activity-Based Costing — ABC`) Khắc Phục Méo Mó Của Phân Bổ Theo Giờ Công Truyền Thống): Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm tra ch; Day 6 (Ứng Dụng `ABC` Đo Lợi Nhuận Thực Theo Từng Khách Hàng B2B (`Customer Profitability`): Phát Hiện Khách Mua Nhiều Nhưng Gây Lỗ Vì Đòi Hỏi Giao Gấp & Đổi Trả): Phân bổ chi phí giao hàng lẻ, hỗ trợ kỹ thuật và công nợ vào từng khách hàng để phân loại Khách Hàng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Định Chi Phí Mục Tiêu (`Target Costing = Giá Thị Trường - Lãi Kỳ Vọng`) Trong Thiết Kế Sản Phẩm Mới & `Kaizen Costing` Trong Vận Hành (Cách Toyota và các hãng điện tử ép chi phí kỹ thuật ngay từ bản vẽ CAD thay vì sản xuất xong mới tính giá thành rồi kêu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập mô hình hóa kho vận 3PL theo Time-Driven ABC phát hiện quy trình đóng gói tốn chi phí nhất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập mô hình hóa kho vận 3PL theo Time-Driven ABC phát hiện quy trình đóng gói tốn chi phí nhất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay vì phỏng vấn nhân viên chia % mất thời gian, chỉ ước lượng `Chi phí 1 phút công suất thực`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Chi Phí Theo Hoạt Động Dẫn Theo Thời Gian (`Time-Driven ABC`) Cho Doanh Nghiệp Dịch Vụ, Kho Vận & Y Tế
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay vì phỏng vấn nhân viên chia % mất thời gian, chỉ ước lượng `Chi phí 1 phút công suất thực` nhân `Số phút chuẩn từng thao tác`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập mô hình hóa kho vận 3PL theo Time-Driven ABC phát hiện quy trình đóng gói tốn chi phí nhất
- Sản phẩm đầu ra tự kiểm chứng: Bài tập mô hình hóa kho vận 3PL theo Time-Driven ABC phát hiện quy trình đóng gói tốn chi phí nhất

**Tags:** #acc08_management_accounting_budgeting #day7 #time_driven_abc #tdabc_dich_vu

---

## Day 8 — Định Chi Phí Mục Tiêu (`Target Costing = Giá Thị Trường - Lãi Kỳ Vọng`) Trong Thiết Kế Sản Phẩm Mới & `Kaizen Costing` Trong Vận Hành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Phân tách Định phí – Biến phí – Chi phí hỗn hợp (`High-Low`), `Marginal vs Absorption Costing`, `ABC Costing` & `CVP` Đa sản phẩm | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cách Toyota và các hãng điện tử ép chi phí kỹ thuật ngay từ bản vẽ CAD thay vì sản xuất xong mới tính giá thành rồi kêu đắt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Phân Tích Chi Phí – Khối Lượng – Lợi Nhuận (`CVP`) & Điểm Hòa Vốn Cho Công Ty Bán Nhiều Mặt Hàng Có Tỷ Trọng Hỗn Hợp (`Sales Mix`)): Tính Số dư đảm phí bình quân gia quyền theo rổ sản phẩm; thấy ngay việc bán nhiều món biên thấp kéo ; Day 5 (Phương Pháp Tính Giá Thành Theo Hoạt Động (`Activity-Based Costing — ABC`) Khắc Phục Méo Mó Của Phân Bổ Theo Giờ Công Truyền Thống): Nhận ra sản phẩm sản xuất lô nhỏ đặt đổi mẫu liên tục đang ngốn chi phí thiết lập máy và kiểm tra ch; Day 6 (Ứng Dụng `ABC` Đo Lợi Nhuận Thực Theo Từng Khách Hàng B2B (`Customer Profitability`): Phát Hiện Khách Mua Nhiều Nhưng Gây Lỗ Vì Đòi Hỏi Giao Gấp & Đổi Trả): Phân bổ chi phí giao hàng lẻ, hỗ trợ kỹ thuật và công nợ vào từng khách hàng để phân loại Khách Hàng; Day 7 (Kế Toán Chi Phí Theo Hoạt Động Dẫn Theo Thời Gian (`Time-Driven ABC`) Cho Doanh Nghiệp Dịch Vụ, Kho Vận & Y Tế): Thay vì phỏng vấn nhân viên chia % mất thời gian, chỉ ước lượng `Chi phí 1 phút công suất thực` nhân
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập xác định Target Cost và các điểm cắt giảm chi phí không giảm giá trị dùng cho sản phẩm mới
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập xác định Target Cost và các điểm cắt giảm chi phí không giảm giá trị dùng cho sản phẩm mới; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cách Toyota và các hãng điện tử ép chi phí kỹ thuật ngay từ bản vẽ CAD thay vì sản xuất xong mớ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Định Chi Phí Mục Tiêu (`Target Costing = Giá Thị Trường - Lãi Kỳ Vọng`) Trong Thiết Kế Sản Phẩm Mới & `Kaizen Costing` Trong Vận Hành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách Toyota và các hãng điện tử ép chi phí kỹ thuật ngay từ bản vẽ CAD thay vì sản xuất xong mới tính giá thành rồi kêu đắt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập xác định Target Cost và các điểm cắt giảm chi phí không giảm giá trị dùng cho sản phẩm mới
- Sản phẩm đầu ra tự kiểm chứng: Bài tập xác định Target Cost và các điểm cắt giảm chi phí không giảm giá trị dùng cho sản phẩm mới

**Tags:** #acc08_management_accounting_budgeting #day8 #target_costing #kaizen_costing

---

## Day 9 — Phân Biệt 'Chi Phí Thích Hợp (`Relevant`)' Với 'Chi Phí Chìm (`Sunk Cost` Đã Chi Không Lấy Lại)' & 'Chi Phí Cơ Hội' Khi Ra Quyết Định
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG được đưa vào bảng so sánh quyết định
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi (So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn có nếu không bị mất )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập loại bỏ chi phí chìm và tính chi phí cơ hội khi cân nhắc thay máy mới hoặc thanh lý lô hàng cũ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập loại bỏ chi phí chìm và tính chi phí cơ hội khi cân nhắc thay máy mới hoặc thanh lý lô hàng cũ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Biệt 'Chi Phí Thích Hợp (`Relevant`)' Với 'Chi Phí Chìm (`Sunk Cost` Đã Chi Không Lấy Lại)' & 'Chi Phí Cơ Hội' Khi Ra Quyết Định
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG được đưa vào bảng so sánh quyết định
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập loại bỏ chi phí chìm và tính chi phí cơ hội khi cân nhắc thay máy mới hoặc thanh lý lô hàng cũ
- Sản phẩm đầu ra tự kiểm chứng: Bài tập loại bỏ chi phí chìm và tính chi phí cơ hội khi cân nhắc thay máy mới hoặc thanh lý lô hàng cũ

**Tags:** #acc08_management_accounting_budgeting #day9 #relevant_costing #chi_phi_chim_co_hoi

---

## Day 10 — Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn có nếu không bị mất khách cũ)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phân Biệt 'Chi Phí Thích Hợp (`Relevant`)' Với 'Chi Phí Chìm (`Sunk Cost` Đã Chi Không Lấy Lại)' & 'Chi Phí Cơ Hội' Khi Ra Quyết Định): Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG được
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác (Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng trống làm mã hàng l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập quyết định nhận đơn xuất khẩu giá 78% giá bán thường khi máy xưởng đang rảnh 25%
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập quyết định nhận đơn xuất khẩu giá 78% giá bán thường khi máy xưởng đang rảnh 25%; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn có nếu không bị mất khách cũ)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập quyết định nhận đơn xuất khẩu giá 78% giá bán thường khi máy xưởng đang rảnh 25%
- Sản phẩm đầu ra tự kiểm chứng: Bài tập quyết định nhận đơn xuất khẩu giá 78% giá bán thường khi máy xưởng đang rảnh 25%

**Tags:** #acc08_management_accounting_budgeting #day10 #don_hang_dac_biet #cong_suat_nhan_roi

---

## Day 11 — Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng trống làm mã hàng lãi cao hơn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phân Biệt 'Chi Phí Thích Hợp (`Relevant`)' Với 'Chi Phí Chìm (`Sunk Cost` Đã Chi Không Lấy Lại)' & 'Chi Phí Cơ Hội' Khi Ra Quyết Định): Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG được; Day 10 (Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi): So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ' (Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biến mất, tổng lãi toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng so sánh 3 kịch bản Make vs Buy có và không có phương án tận dụng công suất dư
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng so sánh 3 kịch bản Make vs Buy có và không có phương án tận dụng công suất dư; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng trống làm mã hàng lãi cao hơn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng so sánh 3 kịch bản Make vs Buy có và không có phương án tận dụng công suất dư
- Sản phẩm đầu ra tự kiểm chứng: Bảng so sánh 3 kịch bản Make vs Buy có và không có phương án tận dụng công suất dư

**Tags:** #acc08_management_accounting_budgeting #day11 #tu_lam_vs_thue_ngoai #dinh_phi_tranh_duoc

---

## Day 12 — Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biến mất, tổng lãi toàn công ty sẽ GIẢM thêm 70tr!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phân Biệt 'Chi Phí Thích Hợp (`Relevant`)' Với 'Chi Phí Chìm (`Sunk Cost` Đã Chi Không Lấy Lại)' & 'Chi Phí Cơ Hội' Khi Ra Quyết Định): Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG được; Day 10 (Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi): So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn ; Day 11 (Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác): Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`) (Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo `Số Dư Đảm Phí / 1 )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng P&L phân tầng tách Định phí bộ phận kiểm soát được vs Định phí tổng phân bổ trước khi đóng điểm bán
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng P&L phân tầng tách Định phí bộ phận kiểm soát được vs Định phí tổng phân bổ trước khi đóng điểm bán; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ'
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biến mất, tổng lãi toàn công ty sẽ GIẢM thêm 70tr!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng P&L phân tầng tách Định phí bộ phận kiểm soát được vs Định phí tổng phân bổ trước khi đóng điểm bán
- Sản phẩm đầu ra tự kiểm chứng: Bảng P&L phân tầng tách Định phí bộ phận kiểm soát được vs Định phí tổng phân bổ trước khi đóng điểm bán

**Tags:** #acc08_management_accounting_budgeting #day12 #giu_hay_dong_bo_phan #dinh_phi_phan_bo

---

## Day 13 — Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo `Số Dư Đảm Phí / 1 Giờ Nút Thắt`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phân Biệt 'Chi Phí Thích Hợp (`Relevant`)' Với 'Chi Phí Chìm (`Sunk Cost` Đã Chi Không Lấy Lại)' & 'Chi Phí Cơ Hội' Khi Ra Quyết Định): Nguyên tắc sắt: tiền đã mua máy cũ hay tiền thuê nhà cố định không đổi giữa hai phương án KHÔNG được; Day 10 (Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi): So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn ; Day 11 (Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác): Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng; Day 12 (Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ'): Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm (Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế biến tiếp`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập lập lịch sản xuất tối ưu lợi nhuận cho 3 mã hàng dùng chung 1 máy CNC giới hạn 400 giờ/tháng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập lập lịch sản xuất tối ưu lợi nhuận cho 3 mã hàng dùng chung 1 máy CNC giới hạn 400 giờ/tháng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo `Số Dư Đảm Phí / 1 Giờ Nút Thắt`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập lập lịch sản xuất tối ưu lợi nhuận cho 3 mã hàng dùng chung 1 máy CNC giới hạn 400 giờ/tháng
- Sản phẩm đầu ra tự kiểm chứng: Bài tập lập lịch sản xuất tối ưu lợi nhuận cho 3 mã hàng dùng chung 1 máy CNC giới hạn 400 giờ/tháng

**Tags:** #acc08_management_accounting_budgeting #day13 #nut_that_toc #gioi_han_gio_may

---

## Day 14 — Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế biến tiếp`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Quyết Định Nhận Hay Từ Chối 'Đơn Hàng Đặc Biệt Giá Thấp Hơn Giá Thành Toàn Bộ' Khi Xưởng Đang Dư Công Suất Nhàn Rỗi): So sánh giá chào đơn đặc biệt với Biến phí tăng thêm + Chi phí thiết lập riêng (bỏ qua định phí sẵn ; Day 11 (Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác): Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng; Day 12 (Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ'): Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biế; Day 13 (Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`)): Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Định Giá Nội Bộ Trong Quản Trị Chi Phí: Khi Nào Dùng `Full Cost-Plus` (Đủ Định Phí Dài Hạn) vs `Variable Cost-Plus` (Đấu Thầu Cạnh Tranh Ngắn Hạn) (Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến công ty không đủ bù khấu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập quyết định bán cà phê thô/gỗ xẻ thô vs chế biến thành phẩm đóng gói cho 3 sản phẩm phụ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập quyết định bán cà phê thô/gỗ xẻ thô vs chế biến thành phẩm đóng gói cho 3 sản phẩm phụ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chi phí chung trước điểm tách là chi phí chìm
- Bài 2: chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế biến tiếp`
- Sản phẩm đầu ra tự kiểm chứng: Bài tập quyết định bán cà phê thô/gỗ xẻ thô vs chế biến thành phẩm đóng gói cho 3 sản phẩm phụ

**Tags:** #acc08_management_accounting_budgeting #day14 #ban_ngay_hay_che_bien_sau #split_off_point

---

## Day 15 — Định Giá Nội Bộ Trong Quản Trị Chi Phí: Khi Nào Dùng `Full Cost-Plus` (Đủ Định Phí Dài Hạn) vs `Variable Cost-Plus` (Đấu Thầu Cạnh Tranh Ngắn Hạn)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến công ty không đủ bù khấu hao
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Phân Tích 'Tự Sản Xuất Linh Kiện (`Make`) Hay Mua Ngoài Gia Công (`Buy`)' Kèm Yếu Tố Giải Phóng Mặt Bằng Làm Việc Khác): Tính toán cả chi phí định phí tránh được (`Avoidable Fixed Cost`) và lợi nhuận cơ hội nếu dùng xưởng; Day 12 (Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ'): Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biế; Day 13 (Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`)): Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo; Day 14 (Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm): Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế bi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Thẩm Định Dự Án Đầu Tư Tài Sản Cố Định (`Payback – NPV – IRR – Chỉ Số Sinh Lời PI`) Cho Kế Toán Quản Trị (Chiết khấu dòng tiền sau thuế có tính lá chắn thuế từ khấu hao (`Depreciation Tax Shield`) khi quyết định mua dây chuyền)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính giá sàn đấu thầu ngắn hạn vs giá bán chuẩn dài hạn cho 1 xưởng gia công
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính giá sàn đấu thầu ngắn hạn vs giá bán chuẩn dài hạn cho 1 xưởng gia công; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Định Giá Nội Bộ Trong Quản Trị Chi Phí: Khi Nào Dùng `Full Cost-Plus` (Đủ Định Phí Dài Hạn) vs `Variable Cost-Plus` (Đấu Thầu Cạnh Tranh Ngắn Hạn)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến công ty không đủ bù khấu hao
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính giá sàn đấu thầu ngắn hạn vs giá bán chuẩn dài hạn cho 1 xưởng gia công
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính giá sàn đấu thầu ngắn hạn vs giá bán chuẩn dài hạn cho 1 xưởng gia công

**Tags:** #acc08_management_accounting_budgeting #day15 #dinh_gia_quan_tri #full_vs_variable_cost_plus

---

## Day 16 — Thẩm Định Dự Án Đầu Tư Tài Sản Cố Định (`Payback – NPV – IRR – Chỉ Số Sinh Lời PI`) Cho Kế Toán Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chiết khấu dòng tiền sau thuế có tính lá chắn thuế từ khấu hao (`Depreciation Tax Shield`) khi quyết định mua dây chuyền 3 tỷ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Quyết Định Giữ Hay Đóng Cửa Một Cửa Hàng / Ngành Hàng Đang Báo Lỗ Sổ Sách: Cẩn Trọng 'Định Phí Chung Bị Phân Bổ'): Chứng minh: nếu đóng chi nhánh báo lỗ 50tr nhưng trong đó có 120tr định phí trụ sở phân bổ không biế; Day 13 (Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`)): Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo; Day 14 (Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm): Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế bi; Day 15 (Định Giá Nội Bộ Trong Quản Trị Chi Phí: Khi Nào Dùng `Full Cost-Plus` (Đủ Định Phí Dài Hạn) vs `Variable Cost-Plus` (Đấu Thầu Cạnh Tranh Ngắn Hạn)): Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến công 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: 4 Sai Lầm Quản Trị Từ Đọc Sai Số Kế Toán: Cắt Sản Phẩm Gánh Định Phí Làm Lỗ Nặng Hơn & Quên Chi Phí Cơ Hội Vốn Tồn Kho (Cách bổ sung chi phí vốn (`WACC / Lãi suất vay`) vào báo cáo quản trị tồn kho để trưởng phòng mua hàng không ôm hàng quá)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng dòng tiền dự án đầu tư máy mới 5 năm kèm tính NPV, IRR và hoàn vốn có chiết khấu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng dòng tiền dự án đầu tư máy mới 5 năm kèm tính NPV, IRR và hoàn vốn có chiết khấu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chiết khấu dòng tiền sau thuế có tính lá chắn thuế từ khấu hao (`Depreciation Tax Shield`) khi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thẩm Định Dự Án Đầu Tư Tài Sản Cố Định (`Payback – NPV – IRR – Chỉ Số Sinh Lời PI`) Cho Kế Toán Quản Trị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chiết khấu dòng tiền sau thuế có tính lá chắn thuế từ khấu hao (`Depreciation Tax Shield`) khi quyết định mua dây chuyền 3 tỷ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng dòng tiền dự án đầu tư máy mới 5 năm kèm tính NPV, IRR và hoàn vốn có chiết khấu
- Sản phẩm đầu ra tự kiểm chứng: Bảng dòng tiền dự án đầu tư máy mới 5 năm kèm tính NPV, IRR và hoàn vốn có chiết khấu

**Tags:** #acc08_management_accounting_budgeting #day16 #tham_dinh_du_an_npv_irr #la_chan_thue_khau_hao

---

## Day 17 — 4 Sai Lầm Quản Trị Từ Đọc Sai Số Kế Toán: Cắt Sản Phẩm Gánh Định Phí Làm Lỗ Nặng Hơn & Quên Chi Phí Cơ Hội Vốn Tồn Kho
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cách bổ sung chi phí vốn (`WACC / Lãi suất vay`) vào báo cáo quản trị tồn kho để trưởng phòng mua hàng không ôm hàng quá nhiều
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tối Ưu Sản Xuất Khi Có Yếu Tố Giới Hạn (`Limiting Factor / Bottleneck` Theo Lý Thuyết Ràng Buộc `TOC`)): Khi thiếu giờ máy sơn hoặc thiếu thợ hàn bậc cao, KHÔNG xếp ưu tiên theo lãi đơn vị mà phải xếp theo; Day 14 (Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm): Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế bi; Day 15 (Định Giá Nội Bộ Trong Quản Trị Chi Phí: Khi Nào Dùng `Full Cost-Plus` (Đủ Định Phí Dài Hạn) vs `Variable Cost-Plus` (Đấu Thầu Cạnh Tranh Ngắn Hạn)): Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến công ; Day 16 (Thẩm Định Dự Án Đầu Tư Tài Sản Cố Định (`Payback – NPV – IRR – Chỉ Số Sinh Lời PI`) Cho Kế Toán Quản Trị): Chiết khấu dòng tiền sau thuế có tính lá chắn thuế từ khấu hao (`Depreciation Tax Shield`) khi quyết
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Ôn Tập Chặng 1 Khóa 8: Biến Phí vs Toàn Bộ, `CVP`, `ABC Costing` & 6 Bài Toán Ra Quyết Định Ngắn Hạn (Hệ thống hóa quy tắc ra quyết định bằng Số dư đảm phí và Chi phí thích hợp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều chỉnh số liệu quản trị bổ sung chi phí vốn tồn kho và công nợ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều chỉnh số liệu quản trị bổ sung chi phí vốn tồn kho và công nợ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cách bổ sung chi phí vốn (`WACC / Lãi suất vay`) vào báo cáo quản trị tồn kho để trưởng phòng m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 4 Sai Lầm Quản Trị Từ Đọc Sai Số Kế Toán: Cắt Sản Phẩm Gánh Định Phí Làm Lỗ Nặng Hơn & Quên Chi Phí Cơ Hội Vốn Tồn Kho
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách bổ sung chi phí vốn (`WACC / Lãi suất vay`) vào báo cáo quản trị tồn kho để trưởng phòng mua hàng không ôm hàng quá nhiều
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều chỉnh số liệu quản trị bổ sung chi phí vốn tồn kho và công nợ
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều chỉnh số liệu quản trị bổ sung chi phí vốn tồn kho và công nợ

**Tags:** #acc08_management_accounting_budgeting #day17 #sai_lam_quan_tri_chi_phi #chi_phi_von_ton_kho

---

## Day 18 — Ôn Tập Chặng 1 Khóa 8: Biến Phí vs Toàn Bộ, `CVP`, `ABC Costing` & 6 Bài Toán Ra Quyết Định Ngắn Hạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 1: Chi Phí Thích Hợp Ra Quyết Định, Tính Giá Theo Hoạt Động (`ABC Costing`) & Phân Tích Hòa Vốn Đa Sản Phẩm (`CVP`) | Unit: Chi phí thích hợp (`Relevant Costing`), Chi phí chìm/cơ hội, Nhận đơn đặc biệt, Tự làm vs Thuê ngoài, Đóng cửa bộ phận & Nút thắt TOC | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa quy tắc ra quyết định bằng Số dư đảm phí và Chi phí thích hợp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Quyết Định 'Bán Ngay Tại Điểm Tách (`Split-Off`)' Hay 'Chế Biến Sâu Thêm Để Bán Giá Cao Hơn' Trong Nông Nghiệp & Thực Phẩm): Chi phí chung trước điểm tách là chi phí chìm; chỉ so sánh `Doanh thu tăng thêm` với `Chi phí chế bi; Day 15 (Định Giá Nội Bộ Trong Quản Trị Chi Phí: Khi Nào Dùng `Full Cost-Plus` (Đủ Định Phí Dài Hạn) vs `Variable Cost-Plus` (Đấu Thầu Cạnh Tranh Ngắn Hạn)): Kiểm tra không nhầm định giá ngắn hạn dưới tổng giá thành thành mặt bằng giá bán dài hạn khiến công ; Day 16 (Thẩm Định Dự Án Đầu Tư Tài Sản Cố Định (`Payback – NPV – IRR – Chỉ Số Sinh Lời PI`) Cho Kế Toán Quản Trị): Chiết khấu dòng tiền sau thuế có tính lá chắn thuế từ khấu hao (`Depreciation Tax Shield`) khi quyết; Day 17 (4 Sai Lầm Quản Trị Từ Đọc Sai Số Kế Toán: Cắt Sản Phẩm Gánh Định Phí Làm Lỗ Nặng Hơn & Quên Chi Phí Cơ Hội Vốn Tồn Kho): Cách bổ sung chi phí vốn (`WACC / Lãi suất vay`) vào báo cáo quản trị tồn kho để trưởng phòng mua hà
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 8 tình huống ra quyết định điều hành ngắn hạn có giải chi tiết từng bước
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 8 tình huống ra quyết định điều hành ngắn hạn có giải chi tiết từng bước; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa quy tắc ra quyết định bằng Số dư đảm phí và Chi phí thích hợp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Chặng 1 Khóa 8: Biến Phí vs Toàn Bộ, `CVP`, `ABC Costing` & 6 Bài Toán Ra Quyết Định Ngắn Hạn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa quy tắc ra quyết định bằng Số dư đảm phí và Chi phí thích hợp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 8 tình huống ra quyết định điều hành ngắn hạn có giải chi tiết từng bước
- Sản phẩm đầu ra tự kiểm chứng: Bộ 8 tình huống ra quyết định điều hành ngắn hạn có giải chi tiết từng bước

**Tags:** #acc08_management_accounting_budgeting #day18 #review #tong_on_quyet_dinh_chi_phi

---

# Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ

## Day 19 — Kiến Trúc Hệ Thống Dự Toán Tổng Thể (`Master Budget`): Từ Dự Toán Bán Hàng Làm Gốc Kéo Theo Toàn Bộ Chuỗi Ngân Sách Năm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → OpEx → Ngân sách Tiền mặt → BCTC Dự phóng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL (Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch trả tiền mua NVL cho ngân s)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ liên thông 9 bảng dự toán và quy trình lập ngân sách hàng năm tháng 10–11
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ liên thông 9 bảng dự toán và quy trình lập ngân sách hàng năm tháng 10–11; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → Op
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Hệ Thống Dự Toán Tổng Thể (`Master Budget`): Từ Dự Toán Bán Hàng Làm Gốc Kéo Theo Toàn Bộ Chuỗi Ngân Sách Năm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → OpEx → Ngân sách Tiền mặt → BCTC Dự phóng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ liên thông 9 bảng dự toán và quy trình lập ngân sách hàng năm tháng 10–11
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ liên thông 9 bảng dự toán và quy trình lập ngân sách hàng năm tháng 10–11

**Tags:** #acc08_management_accounting_budgeting #day19 #du_toan_tong_the #master_budget

---

## Day 20 — Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch trả tiền mua NVL cho ngân sách tiền
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kiến Trúc Hệ Thống Dự Toán Tổng Thể (`Master Budget`): Từ Dự Toán Bán Hàng Làm Gốc Kéo Theo Toàn Bộ Chuỗi Ngân Sách Năm): Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → OpEx → 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`) (Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để kịp thu xếp hạn mức)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lập trọn bộ 3 bảng dự toán đầu chuỗi (Bán hàng – Sản xuất – Mua NVL) cho 4 quý
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lập trọn bộ 3 bảng dự toán đầu chuỗi (Bán hàng – Sản xuất – Mua NVL) cho 4 quý; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`
- Bài 2: tính lịch trả tiền mua NVL cho ngân sách tiền
- Sản phẩm đầu ra tự kiểm chứng: Lập trọn bộ 3 bảng dự toán đầu chuỗi (Bán hàng – Sản xuất – Mua NVL) cho 4 quý

**Tags:** #acc08_management_accounting_budgeting #day20 #du_toan_san_xuat_nvl #ton_kho_an_toan

---

## Day 21 — Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để kịp thu xếp hạn mức tín dụng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kiến Trúc Hệ Thống Dự Toán Tổng Thể (`Master Budget`): Từ Dự Toán Bán Hàng Làm Gốc Kéo Theo Toàn Bộ Chuỗi Ngân Sách Năm): Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → OpEx → ; Day 20 (Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL): Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch trả tiề
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng (Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là hoàn toàn sai công )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực hành ghép Bảng dự toán tiền 4 quý có tính vay ngắn hạn tự động giữ tối thiểu 300tr tiền mặt
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực hành ghép Bảng dự toán tiền 4 quý có tính vay ngắn hạn tự động giữ tối thiểu 300tr tiền mặt; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao đi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để kịp thu xếp hạn mức tín dụng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thực hành ghép Bảng dự toán tiền 4 quý có tính vay ngắn hạn tự động giữ tối thiểu 300tr tiền mặt
- Sản phẩm đầu ra tự kiểm chứng: Thực hành ghép Bảng dự toán tiền 4 quý có tính vay ngắn hạn tự động giữ tối thiểu 300tr tiền mặt

**Tags:** #acc08_management_accounting_budgeting #day21 #ngan_sach_tien_mat #bctc_du_phong

---

## Day 22 — Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là hoàn toàn sai công bằng!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kiến Trúc Hệ Thống Dự Toán Tổng Thể (`Master Budget`): Từ Dự Toán Bán Hàng Làm Gốc Kéo Theo Toàn Bộ Chuỗi Ngân Sách Năm): Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → OpEx → ; Day 20 (Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL): Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch trả tiề; Day 21 (Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`)): Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công (Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính xác thay vì đổ lỗi c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lập Bảng so sánh Ngân sách Tĩnh – Linh hoạt – Thực tế cho phân xưởng sản xuất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lập Bảng so sánh Ngân sách Tĩnh – Linh hoạt – Thực tế cho phân xưởng sản xuất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là hoàn toàn sai công bằng!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lập Bảng so sánh Ngân sách Tĩnh – Linh hoạt – Thực tế cho phân xưởng sản xuất
- Sản phẩm đầu ra tự kiểm chứng: Lập Bảng so sánh Ngân sách Tĩnh – Linh hoạt – Thực tế cho phân xưởng sản xuất

**Tags:** #acc08_management_accounting_budgeting #day22 #ngan_sach_linh_hoat #flexible_budget

---

## Day 23 — Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính xác thay vì đổ lỗi chung
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kiến Trúc Hệ Thống Dự Toán Tổng Thể (`Master Budget`): Từ Dự Toán Bán Hàng Làm Gốc Kéo Theo Toàn Bộ Chuỗi Ngân Sách Năm): Trình tự 9 bản dự toán liên kết: Bán hàng → Sản xuất → Mua NVL → Nhân công → SXC → Giá vốn → OpEx → ; Day 20 (Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL): Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch trả tiề; Day 21 (Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`)): Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để; Day 22 (Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng): Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`) (Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng hàng chủ lực)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập bóc tách 4 biến động NVL và Nhân công cho 1 tháng chạy xưởng vượt ngân sách 90 triệu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập bóc tách 4 biến động NVL và Nhân công cho 1 tháng chạy xưởng vượt ngân sách 90 triệu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính xác thay vì đổ lỗi chung
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập bóc tách 4 biến động NVL và Nhân công cho 1 tháng chạy xưởng vượt ngân sách 90 triệu
- Sản phẩm đầu ra tự kiểm chứng: Bài tập bóc tách 4 biến động NVL và Nhân công cho 1 tháng chạy xưởng vượt ngân sách 90 triệu

**Tags:** #acc08_management_accounting_budgeting #day23 #phan_tich_bien_dong_variance #lech_gia_lech_luong

---

## Day 24 — Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng hàng chủ lực
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Thực Hành Lập Dự Toán Bán Hàng, Dự Toán Sản Lượng (Có Tồn Kho An Toàn Đầu/Cuối Quý) & Dự Toán Mua NVL): Công thức `Nhu cầu sản xuất = Lượng bán dự kiến + Tồn TP cuối kỳ - Tồn TP đầu kỳ`; tính lịch trả tiề; Day 21 (Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`)): Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để; Day 22 (Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng): Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là; Day 23 (Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công): Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To' (Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường biến động 2026)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân rã chênh lệch lãi gộp thực tế vs ngân sách thành Giá – Lượng – Cơ cấu Mix
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân rã chênh lệch lãi gộp thực tế vs ngân sách thành Giá – Lượng – Cơ cấu Mix; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng hàng chủ lực
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân rã chênh lệch lãi gộp thực tế vs ngân sách thành Giá – Lượng – Cơ cấu Mix
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân rã chênh lệch lãi gộp thực tế vs ngân sách thành Giá – Lượng – Cơ cấu Mix

**Tags:** #acc08_management_accounting_budgeting #day24 #bien_dong_doanh_thu_mix #overhead_variance

---

## Day 25 — Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường biến động 2026
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Lập Dự Toán Tiền Mặt (`Cash Budget` Theo Tiến Độ Thu Công Nợ & Hạn Mức Vay Đệm) + Bộ BCTC Dự Phóng (`Pro-Forma P&L & Balance Sheet`)): Phát hiện từ trên giấy trước 6 tháng những quý bị âm tiền mặt do dồn mua nguyên liệu mùa cao điểm để; Day 22 (Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng): Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là; Day 23 (Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công): Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính ; Day 24 (Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`)): Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA` (Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (trên WACC 11%) vì sợ k)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế khung Rolling Forecast 5 quý kèm ngưỡng kích hoạt rà soát ZBB
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế khung Rolling Forecast 5 quý kèm ngưỡng kích hoạt rà soát ZBB; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To'
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường biến động 2026
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế khung Rolling Forecast 5 quý kèm ngưỡng kích hoạt rà soát ZBB
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế khung Rolling Forecast 5 quý kèm ngưỡng kích hoạt rà soát ZBB

**Tags:** #acc08_management_accounting_budgeting #day25 #rolling_forecast #du_toan_cuon_chieu

---

## Day 26 — Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (trên WACC 11%) vì sợ kéo tụt ROI của mình — `RI / EVA` giải quyết dứt điểm!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Ngân Sách Tĩnh (`Static Budget`) vs Ngân Sách Linh Hoạt (`Flexible Budget` Điều Chỉnh Theo Sản Lượng Thực Tế) Khi Đánh Giá Hiệu Suất Xưởng): Chứng minh nếu sản lượng tăng 20% mà lại dùng ngân sách tĩnh để chửi quản đốc vượt chi phí vật tư là; Day 23 (Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công): Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính ; Day 24 (Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`)): Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng; Day 25 (Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To'): Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`) (Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thành phẩm từ Bộ phận A)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập so sánh đánh giá trưởng đơn vị bằng ROI vs RI trên cùng cơ hội đầu tư 2 tỷ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập so sánh đánh giá trưởng đơn vị bằng ROI vs RI trên cùng cơ hội đầu tư 2 tỷ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (trên WACC 11%) vì sợ kéo tụt ROI của mình — `RI / EVA` giải quyết dứt điểm!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập so sánh đánh giá trưởng đơn vị bằng ROI vs RI trên cùng cơ hội đầu tư 2 tỷ
- Sản phẩm đầu ra tự kiểm chứng: Bài tập so sánh đánh giá trưởng đơn vị bằng ROI vs RI trên cùng cơ hội đầu tư 2 tỷ

**Tags:** #acc08_management_accounting_budgeting #day26 #trung_tam_trach_nhiem #roi_vs_ri_eva

---

## Day 27 — Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thành phẩm từ Bộ phận A
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Phân Tích Biến Động Chi Phí (`Variance Analysis`): Tách Lệch Giá NVL (`MPV` — Lỗi Bộ Phận Mua Hàng) Khỏi Lệch Lượng Tiêu Hao (`MUV` — Lỗi Phân Xưởng) & Biến Động Nhân Công): Áp dụng bộ công thức hình khối chênh lệch `(AP - SP)*AQ` và `(AQ - SQ)*SP` để quy trách nhiệm chính ; Day 24 (Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`)): Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng; Day 25 (Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To'): Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường; Day 26 (Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA`): Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập (Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàng, vòng quay kho`))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập định khung Giá chuyển giao tối thiểu–tối đa khi Bộ phận A đang đầy 100% vs dư 30% công suất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập định khung Giá chuyển giao tối thiểu–tối đa khi Bộ phận A đang đầy 100% vs dư 30% công suất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thành phẩm từ Bộ phận A
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập định khung Giá chuyển giao tối thiểu–tối đa khi Bộ phận A đang đầy 100% vs dư 30% công suất
- Sản phẩm đầu ra tự kiểm chứng: Bài tập định khung Giá chuyển giao tối thiểu–tối đa khi Bộ phận A đang đầy 100% vs dư 30% công suất

**Tags:** #acc08_management_accounting_budgeting #day27 #gia_chuyen_giao_noi_bo #transfer_pricing_mgmt

---

## Day 28 — Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàng, vòng quay kho`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Phân Tích Biến Động SXC Biến Đổi – Cố Định (`Volume Variance`) & Biến Động Doanh Thu (`Lệch Giá Bán – Lệch Sản Lượng – Lệch Cơ Cấu Mix`)): Giải thích cho Giám đốc kinh doanh biết doanh số giảm là do giảm giá nhiều hay do mất sản lượng dòng; Day 25 (Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To'): Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường; Day 26 (Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA`): Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (tr; Day 27 (Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`)): Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Mô Hình Số Lượng Đặt Hàng Kinh Tế (`EOQ`) & Điểm Đặt Hàng Lại (`ROP`) Trong Quản Trị Chi Phí Lưu Kho vs Hết Hàng (Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`Carrying Cost`))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế 1 bảng Balanced Scorecard 12 KPI xuyên suốt 4 khía cạnh cho doanh nghiệp sản xuất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế 1 bảng Balanced Scorecard 12 KPI xuyên suốt 4 khía cạnh cho doanh nghiệp sản xuất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian gia
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàng, vòng quay kho`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế 1 bảng Balanced Scorecard 12 KPI xuyên suốt 4 khía cạnh cho doanh nghiệp sản xuất
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế 1 bảng Balanced Scorecard 12 KPI xuyên suốt 4 khía cạnh cho doanh nghiệp sản xuất

**Tags:** #acc08_management_accounting_budgeting #day28 #balanced_scorecard_acc #kpi_ke_toan_quan_tri

---

## Day 29 — Mô Hình Số Lượng Đặt Hàng Kinh Tế (`EOQ`) & Điểm Đặt Hàng Lại (`ROP`) Trong Quản Trị Chi Phí Lưu Kho vs Hết Hàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`Carrying Cost`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Ngân Sách Cuốn Chiếu (`Rolling Forecast` Cập Nhật Mỗi Quý Thêm 4 Quý Tới) & Ngân Sách Từ Gốc 0 (`ZBB`) Chống Bệnh 'Xin Kinh Phí Phình To'): Thay mô hình ngân sách cứng đóng băng 1 năm bằng cập nhật trượt 12 tháng liên tục phù hợp thị trường; Day 26 (Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA`): Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (tr; Day 27 (Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`)): Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thàn; Day 28 (Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập): Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Báo Cáo Chi Phí Chất Lượng (`Cost of Quality`: Phòng Ngừa – Kiểm Định – Hư Hỏng Nội Bộ – Hư Hỏng Bên Ngoài Bảo Hành) (Chứng minh bỏ 1 đồng cho chi phí phòng ngừa/kiểm soát đầu vào tiết kiệm được 5–10 đồng đền bù bảo hành và mất khách về s)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tính EOQ và ROP tối ưu cho mặt hàng nguyên liệu chủ lực tiêu thụ 12.000 đơn vị/năm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tính EOQ và ROP tối ưu cho mặt hàng nguyên liệu chủ lực tiêu thụ 12.000 đơn vị/năm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mô Hình Số Lượng Đặt Hàng Kinh Tế (`EOQ`) & Điểm Đặt Hàng Lại (`ROP`) Trong Quản Trị Chi Phí Lưu Kho vs Hết Hàng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`Carrying Cost`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tính EOQ và ROP tối ưu cho mặt hàng nguyên liệu chủ lực tiêu thụ 12.000 đơn vị/năm
- Sản phẩm đầu ra tự kiểm chứng: Tính EOQ và ROP tối ưu cho mặt hàng nguyên liệu chủ lực tiêu thụ 12.000 đơn vị/năm

**Tags:** #acc08_management_accounting_budgeting #day29 #mo_hinh_eoq_rop #chi_phi_luu_kho

---

## Day 30 — Báo Cáo Chi Phí Chất Lượng (`Cost of Quality`: Phòng Ngừa – Kiểm Định – Hư Hỏng Nội Bộ – Hư Hỏng Bên Ngoài Bảo Hành)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh bỏ 1 đồng cho chi phí phòng ngừa/kiểm soát đầu vào tiết kiệm được 5–10 đồng đền bù bảo hành và mất khách về sau
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Trung Tâm Trách Nhiệm (`Cost – Revenue – Profit – Investment Center`) & Đo Hiệu Suất Bằng `ROI`, Lợi Nhuận Thặng Dư (`RI`) Với `EVA`): Chứng minh bẫy của `ROI`: trưởng chi nhánh đang đạt ROI 25% sẽ từ chối dự án mới cực tốt lãi 18% (tr; Day 27 (Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`)): Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thàn; Day 28 (Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập): Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàn; Day 29 (Mô Hình Số Lượng Đặt Hàng Kinh Tế (`EOQ`) & Điểm Đặt Hàng Lại (`ROP`) Trong Quản Trị Chi Phí Lưu Kho vs Hết Hàng): Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`Carry
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Bệnh 'Giấu Năng Lực & Thổi Phồng Ngân Sách' (`Budget Sandbagging / Use-It-Or-Lose-It`) & Cơ Chế Thưởng Chặn Trò Chơi Nội Bộ (Thưởng cho cả độ chính xác dự báo chứ không chỉ vượt kế hoạch đặt thấp dễ dàng; bỏ thói quen tiêu xả tiền thừa vào tháng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lập Bảng phân loại Chi phí chất lượng 4 nhóm cho 1 quý vận hành nhà máy
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lập Bảng phân loại Chi phí chất lượng 4 nhóm cho 1 quý vận hành nhà máy; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh bỏ 1 đồng cho chi phí phòng ngừa/kiểm soát đầu vào tiết kiệm được 5–10 đồng đền bù b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Báo Cáo Chi Phí Chất Lượng (`Cost of Quality`: Phòng Ngừa – Kiểm Định – Hư Hỏng Nội Bộ – Hư Hỏng Bên Ngoài Bảo Hành)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh bỏ 1 đồng cho chi phí phòng ngừa/kiểm soát đầu vào tiết kiệm được 5–10 đồng đền bù bảo hành và mất khách về sau
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lập Bảng phân loại Chi phí chất lượng 4 nhóm cho 1 quý vận hành nhà máy
- Sản phẩm đầu ra tự kiểm chứng: Lập Bảng phân loại Chi phí chất lượng 4 nhóm cho 1 quý vận hành nhà máy

**Tags:** #acc08_management_accounting_budgeting #day30 #chi_phi_chat_luong_coq #kiem_soat_loi_nha_may

---

## Day 31 — Bệnh 'Giấu Năng Lực & Thổi Phồng Ngân Sách' (`Budget Sandbagging / Use-It-Or-Lose-It`) & Cơ Chế Thưởng Chặn Trò Chơi Nội Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thưởng cho cả độ chính xác dự báo chứ không chỉ vượt kế hoạch đặt thấp dễ dàng; bỏ thói quen tiêu xả tiền thừa vào tháng 12
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Giá Chuyển Giao Nội Bộ Giữa Các Xưởng/Bộ Phận Trong Tập Đoàn (`Theo Giá Thị Trường`, `Theo Chi Phí + Biên` & `Công Thức Tối Ưu Khi Xưởng Đầy Công Suất`)): Đảm bảo lợi ích chung toàn công ty không bị tổn hại khi Bộ phận B đòi mua ngoài thay vì lấy bán thàn; Day 28 (Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập): Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàn; Day 29 (Mô Hình Số Lượng Đặt Hàng Kinh Tế (`EOQ`) & Điểm Đặt Hàng Lại (`ROP`) Trong Quản Trị Chi Phí Lưu Kho vs Hết Hàng): Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`Carry; Day 30 (Báo Cáo Chi Phí Chất Lượng (`Cost of Quality`: Phòng Ngừa – Kiểm Định – Hư Hỏng Nội Bộ – Hư Hỏng Bên Ngoài Bảo Hành)): Chứng minh bỏ 1 đồng cho chi phí phòng ngừa/kiểm soát đầu vào tiết kiệm được 5–10 đồng đền bù bảo hà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Ôn Tập Tổng Hợp Khóa 8: Kế Toán Quản Trị Chi Phí, `ABC`, `Master Budget`, `Variance` & `ROI / RI / Giá Chuyển Giao` (Khớp nối toàn bộ công cụ hỗ trợ ra quyết định và kiểm soát thực thi ngân sách phòng ban)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy chế khuyến khích lập dự báo trung thực và chia sẻ tiết kiệm chi phí bền vững
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy chế khuyến khích lập dự báo trung thực và chia sẻ tiết kiệm chi phí bền vững; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thưởng cho cả độ chính xác dự báo chứ không chỉ vượt kế hoạch đặt thấp dễ dàng; bỏ thói quen ti
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bệnh 'Giấu Năng Lực & Thổi Phồng Ngân Sách' (`Budget Sandbagging / Use-It-Or-Lose-It`) & Cơ Chế Thưởng Chặn Trò Chơi Nội Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thưởng cho cả độ chính xác dự báo chứ không chỉ vượt kế hoạch đặt thấp dễ dàng
- Bài 2: bỏ thói quen tiêu xả tiền thừa vào tháng 12
- Sản phẩm đầu ra tự kiểm chứng: Quy chế khuyến khích lập dự báo trung thực và chia sẻ tiết kiệm chi phí bền vững

**Tags:** #acc08_management_accounting_budgeting #day31 #budget_gaming #sandbagging

---

## Day 32 — Ôn Tập Tổng Hợp Khóa 8: Kế Toán Quản Trị Chi Phí, `ABC`, `Master Budget`, `Variance` & `ROI / RI / Giá Chuyển Giao`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Master Budget 9 bảng liên thông, Flexible Budget, Phân tích biến động (Price/Quantity/Rate/Efficiency) & Trung tâm trách nhiệm (ROI/RI/EVA + Giá chuyển giao) | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khớp nối toàn bộ công cụ hỗ trợ ra quyết định và kiểm soát thực thi ngân sách phòng ban
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Thẻ Điểm Cân Bằng (`Balanced Scorecard`) Trong Kế Toán Quản Trị Hiện Đại: Gắn Chỉ Số Tài Chính Với Khách Hàng, Quy Trình & Học Tập): Kết nối báo cáo chi phí tháng với các chỉ số vận hành dẫn trước (`tỷ lệ hàng lỗi, thời gian giao hàn; Day 29 (Mô Hình Số Lượng Đặt Hàng Kinh Tế (`EOQ`) & Điểm Đặt Hàng Lại (`ROP`) Trong Quản Trị Chi Phí Lưu Kho vs Hết Hàng): Cân bằng toán học giữa chi phí đặt hàng mỗi lô (`Ordering Cost`) với chi phí lưu giữ vốn/kho (`Carry; Day 30 (Báo Cáo Chi Phí Chất Lượng (`Cost of Quality`: Phòng Ngừa – Kiểm Định – Hư Hỏng Nội Bộ – Hư Hỏng Bên Ngoài Bảo Hành)): Chứng minh bỏ 1 đồng cho chi phí phòng ngừa/kiểm soát đầu vào tiết kiệm được 5–10 đồng đền bù bảo hà; Day 31 (Bệnh 'Giấu Năng Lực & Thổi Phồng Ngân Sách' (`Budget Sandbagging / Use-It-Or-Lose-It`) & Cơ Chế Thưởng Chặn Trò Chơi Nội Bộ): Thưởng cho cả độ chính xác dự báo chứ không chỉ vượt kế hoạch đặt thấp dễ dàng; bỏ thói quen tiêu xả
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đề tổng ôn 15 câu hỏi bài tập FP&A thực chiến
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đề tổng ôn 15 câu hỏi bài tập FP&A thực chiến; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khớp nối toàn bộ công cụ hỗ trợ ra quyết định và kiểm soát thực thi ngân sách phòng ban
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tổng Hợp Khóa 8: Kế Toán Quản Trị Chi Phí, `ABC`, `Master Budget`, `Variance` & `ROI / RI / Giá Chuyển Giao`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khớp nối toàn bộ công cụ hỗ trợ ra quyết định và kiểm soát thực thi ngân sách phòng ban
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đề tổng ôn 15 câu hỏi bài tập FP&A thực chiến
- Sản phẩm đầu ra tự kiểm chứng: Đề tổng ôn 15 câu hỏi bài tập FP&A thực chiến

**Tags:** #acc08_management_accounting_budgeting #day32 #review #tong_on_ke_toan_quan_tri

---

## Day 33 — Capstone K08 (1/12): Tái Tính Giá Thành 3 Dòng Hàng Theo `ABC Costing` & Lập Báo Cáo Lợi Nhuận Theo Nhóm Khách Hàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối thiểu MOQ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC` (Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo ABC Costing & Ma trận lợi nhuận khách hàng gửi Giám đốc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo ABC Costing & Ma trận lợi nhuận khách hàng gửi Giám đốc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (1/12): Tái Tính Giá Thành 3 Dòng Hàng Theo `ABC Costing` & Lập Báo Cáo Lợi Nhuận Theo Nhóm Khách Hàng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối thiểu MOQ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo ABC Costing & Ma trận lợi nhuận khách hàng gửi Giám đốc
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo ABC Costing & Ma trận lợi nhuận khách hàng gửi Giám đốc

**Tags:** #acc08_management_accounting_budgeting #day33 #capstone #acc08_cap1_abc_khach_hang

---

## Day 34 — Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Capstone K08 (1/12): Tái Tính Giá Thành 3 Dòng Hàng Theo `ABC Costing` & Lập Báo Cáo Lợi Nhuận Theo Nhóm Khách Hàng): Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối thiể
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`) (Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân tích CVP đa sản phẩm và lịch chạy máy TOC
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân tích CVP đa sản phẩm và lịch chạy máy TOC; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân tích CVP đa sản phẩm và lịch chạy máy TOC
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân tích CVP đa sản phẩm và lịch chạy máy TOC

**Tags:** #acc08_management_accounting_budgeting #day34 #capstone #acc08_cap2_cvp_nut_that

---

## Day 35 — Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Capstone K08 (1/12): Tái Tính Giá Thành 3 Dòng Hàng Theo `ABC Costing` & Lập Báo Cáo Lợi Nhuận Theo Nhóm Khách Hàng): Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối thiể; Day 34 (Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC`): Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026 (Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** 2 Tờ trình Relevant Costing hoàn chỉnh sẵn sàng ký duyệt
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: 2 Tờ trình Relevant Costing hoàn chỉnh sẵn sàng ký duyệt; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: 2 Tờ trình Relevant Costing hoàn chỉnh sẵn sàng ký duyệt
- Sản phẩm đầu ra tự kiểm chứng: 2 Tờ trình Relevant Costing hoàn chỉnh sẵn sàng ký duyệt

**Tags:** #acc08_management_accounting_budgeting #day35 #capstone #acc08_cap3_make_buy_quyet_dinh

---

## Day 36 — Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Capstone K08 (1/12): Tái Tính Giá Thành 3 Dòng Hàng Theo `ABC Costing` & Lập Báo Cáo Lợi Nhuận Theo Nhóm Khách Hàng): Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối thiể; Day 34 (Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC`): Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất; Day 35 (Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`)): Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642` (Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** 3 Bảng dự toán đầu chuỗi liên kết công thức chặt chẽ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: 3 Bảng dự toán đầu chuỗi liên kết công thức chặt chẽ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: 3 Bảng dự toán đầu chuỗi liên kết công thức chặt chẽ
- Sản phẩm đầu ra tự kiểm chứng: 3 Bảng dự toán đầu chuỗi liên kết công thức chặt chẽ

**Tags:** #acc08_management_accounting_budgeting #day36 #capstone #acc08_cap4_du_toan_ban_sx

---

## Day 37 — Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Capstone K08 (1/12): Tái Tính Giá Thành 3 Dòng Hàng Theo `ABC Costing` & Lập Báo Cáo Lợi Nhuận Theo Nhóm Khách Hàng): Chỉ rõ sản phẩm lô nhỏ nào đang bị định giá dưới chi phí thực và đề xuất điều chỉnh mức đặt tối thiể; Day 34 (Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC`): Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất; Day 35 (Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`)): Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng; Day 36 (Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026): Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026 (Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính dự phóng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** 3 Bảng dự toán nhân công – SXC – OpEx năm 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: 3 Bảng dự toán nhân công – SXC – OpEx năm 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: 3 Bảng dự toán nhân công – SXC – OpEx năm 2026
- Sản phẩm đầu ra tự kiểm chứng: 3 Bảng dự toán nhân công – SXC – OpEx năm 2026

**Tags:** #acc08_management_accounting_budgeting #day37 #capstone #acc08_cap5_du_toan_622_642

---

## Day 38 — Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính dự phóng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Capstone K08 (2/12): Tính Điểm Hòa Vốn Đa Sản Phẩm `CVP` & Lập Lịch Sản Xuất Tối Ưu Trên Máy Nút Thắt `TOC`): Xác định thứ tự ưu tiên chạy máy theo Số dư đảm phí/giờ máy giới hạn để đạt lãi gộp cao nhất; Day 35 (Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`)): Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng; Day 36 (Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026): Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo; Day 37 (Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642`): Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch (Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phân xưởng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng Ngân sách tiền mặt 4 quý + BCTC Dự phóng 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng Ngân sách tiền mặt 4 quý + BCTC Dự phóng 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính dự phóng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng Ngân sách tiền mặt 4 quý + BCTC Dự phóng 2026
- Sản phẩm đầu ra tự kiểm chứng: Bảng Ngân sách tiền mặt 4 quý + BCTC Dự phóng 2026

**Tags:** #acc08_management_accounting_budgeting #day38 #capstone #acc08_cap6_ngan_sach_tien

---

## Day 39 — Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phân xưởng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Capstone K08 (3/12): Lập Tờ Trình Phân Tích Chi Phí Thích Hợp Cho 2 Quyết Định (`Nhận Đơn Giá Thấp 82%` & `Tự Gia Công vs Thuê Ngoài`)): Loại trừ chi phí chìm, tính đủ chi phí cơ hội không gian xưởng và đưa ra kết luận định lượng rõ ràng; Day 36 (Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026): Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo; Day 37 (Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642`): Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới; Day 38 (Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026): Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`) (Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh doanh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu Static vs Flexible vs Thực tế Quý 1
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu Static vs Flexible vs Thực tế Quý 1; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phân xưởng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu Static vs Flexible vs Thực tế Quý 1
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu Static vs Flexible vs Thực tế Quý 1

**Tags:** #acc08_management_accounting_budgeting #day39 #capstone #acc08_cap7_flexible_q1

---

## Day 40 — Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh doanh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Capstone K08 (4/12): Lập Dự Toán Bán Hàng, Dự Toán Sản Xuất & Dự Toán Mua NVL Cho Cả 4 Quý Năm 2026): Thiết lập tỷ lệ tồn kho đệm cuối mỗi quý bằng 15% nhu cầu quý tiếp theo; Day 37 (Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642`): Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới; Day 38 (Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026): Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính; Day 39 (Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch): Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Capstone K08 (9/12): Thiết Kế Bảng Đánh Giá Trung Tâm Đầu Tư Chi Nhánh Bằng Chỉ Số `RI / EVA` Thay Thế `ROI` Đơn Thuần (Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo Variance Analysis đa chiều kèm hành động khắc phục từng bộ phận
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo Variance Analysis đa chiều kèm hành động khắc phục từng bộ phận; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh doanh
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo Variance Analysis đa chiều kèm hành động khắc phục từng bộ phận
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo Variance Analysis đa chiều kèm hành động khắc phục từng bộ phận

**Tags:** #acc08_management_accounting_budgeting #day40 #capstone #acc08_cap8_phan_tich_variance

---

## Day 41 — Capstone K08 (9/12): Thiết Kế Bảng Đánh Giá Trung Tâm Đầu Tư Chi Nhánh Bằng Chỉ Số `RI / EVA` Thay Thế `ROI` Đơn Thuần
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Capstone K08 (5/12): Lập Dự Toán Nhân Công `622`, Sản Xuất Chung `627` (Tách Biến/Định Phí) & Chi Phí Bán Hàng – Quản Lý `641/642`): Tính toán đầy đủ chi phí BHXH 2026 và khấu hao tài sản cố định hiện hữu/mua mới; Day 38 (Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026): Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính; Day 39 (Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch): Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phâ; Day 40 (Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`)): Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Capstone K08 (10/12): Thiết Lập Quy Chế Giá Chuyển Giao Nội Bộ Giữa Nhà Máy Sản Xuất & Công Ty Phân Phối Trực Thuộc (Cân bằng động lực phấn đấu của cả hai giám đốc bộ phận ở cả hai trạng thái dư và hết công suất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng KPI đánh giá hiệu quả sử dụng vốn 3 chi nhánh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng KPI đánh giá hiệu quả sử dụng vốn 3 chi nhánh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (9/12): Thiết Kế Bảng Đánh Giá Trung Tâm Đầu Tư Chi Nhánh Bằng Chỉ Số `RI / EVA` Thay Thế `ROI` Đơn Thuần
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng KPI đánh giá hiệu quả sử dụng vốn 3 chi nhánh
- Sản phẩm đầu ra tự kiểm chứng: Bảng KPI đánh giá hiệu quả sử dụng vốn 3 chi nhánh

**Tags:** #acc08_management_accounting_budgeting #day41 #capstone #acc08_cap9_danh_gia_ri_eva

---

## Day 42 — Capstone K08 (10/12): Thiết Lập Quy Chế Giá Chuyển Giao Nội Bộ Giữa Nhà Máy Sản Xuất & Công Ty Phân Phối Trực Thuộc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cân bằng động lực phấn đấu của cả hai giám đốc bộ phận ở cả hai trạng thái dư và hết công suất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Capstone K08 (6/12): Lập Ngân Sách Tiền Mặt (`Cash Budget` Có Kế Hoạch Vay/Trả Nợ Đệm) & Bộ BCTC Dự Phóng Năm 2026): Đảm bảo số dư tiền cuối mỗi quý luôn giữ trên 400 triệu và khớp 100% lên Báo cáo tình hình tài chính; Day 39 (Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch): Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phâ; Day 40 (Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`)): Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh; Day 41 (Capstone K08 (9/12): Thiết Kế Bảng Đánh Giá Trung Tâm Đầu Tư Chi Nhánh Bằng Chỉ Số `RI / EVA` Thay Thế `ROI` Đơn Thuần): Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Capstone K08 (11/12): Chuyển Đổi Sang Mô Hình `Rolling Forecast` Trượt 4 Quý Kèm Quy Tắc Cắt Giảm `ZBB` Cho Khoản Chi Vượt Trần (Thiết lập nhịp họp rà soát biến động ngân sách ngày 10 hàng tháng với Ban Giám đốc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy chế Giá chuyển giao nội bộ 1 trang áp dụng trong tập đoàn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy chế Giá chuyển giao nội bộ 1 trang áp dụng trong tập đoàn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cân bằng động lực phấn đấu của cả hai giám đốc bộ phận ở cả hai trạng thái dư và hết công suất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (10/12): Thiết Lập Quy Chế Giá Chuyển Giao Nội Bộ Giữa Nhà Máy Sản Xuất & Công Ty Phân Phối Trực Thuộc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cân bằng động lực phấn đấu của cả hai giám đốc bộ phận ở cả hai trạng thái dư và hết công suất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy chế Giá chuyển giao nội bộ 1 trang áp dụng trong tập đoàn
- Sản phẩm đầu ra tự kiểm chứng: Quy chế Giá chuyển giao nội bộ 1 trang áp dụng trong tập đoàn

**Tags:** #acc08_management_accounting_budgeting #day42 #capstone #acc08_cap10_gia_chuyen_giao

---

## Day 43 — Capstone K08 (11/12): Chuyển Đổi Sang Mô Hình `Rolling Forecast` Trượt 4 Quý Kèm Quy Tắc Cắt Giảm `ZBB` Cho Khoản Chi Vượt Trần
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập nhịp họp rà soát biến động ngân sách ngày 10 hàng tháng với Ban Giám đốc
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Capstone K08 (7/12): Chạy Lại Ngân Sách Linh Hoạt (`Flexible Budget`) Khi Sản Lượng Thực Tế Quý 1 Đạt `88%` Kế Hoạch): Phân tách rõ phần chênh lệch do sụt giảm quy mô sản lượng khỏi phần lãng phí chi phí thật sự tại phâ; Day 40 (Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`)): Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh; Day 41 (Capstone K08 (9/12): Thiết Kế Bảng Đánh Giá Trung Tâm Đầu Tư Chi Nhánh Bằng Chỉ Số `RI / EVA` Thay Thế `ROI` Đơn Thuần): Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%; Day 42 (Capstone K08 (10/12): Thiết Lập Quy Chế Giá Chuyển Giao Nội Bộ Giữa Nhà Máy Sản Xuất & Công Ty Phân Phối Trực Thuộc): Cân bằng động lực phấn đấu của cả hai giám đốc bộ phận ở cả hai trạng thái dư và hết công suất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Capstone K08 (12/12): Nghiệm Thu Trọn Bộ Hệ Thống Kế Toán Quản Trị & Ngân Sách Sẵn Sàng Sang Soát Xét Thanh Tra Thuế (K09) (Chốt hoàn chỉnh trụ cột FP&A – Kế toán Quản trị trước khi sang chuyên đề soát xét sổ sách, kiểm toán và IFRS)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung Rolling Forecast và lịch điều hành FP&A hàng tháng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung Rolling Forecast và lịch điều hành FP&A hàng tháng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập nhịp họp rà soát biến động ngân sách ngày 10 hàng tháng với Ban Giám đốc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (11/12): Chuyển Đổi Sang Mô Hình `Rolling Forecast` Trượt 4 Quý Kèm Quy Tắc Cắt Giảm `ZBB` Cho Khoản Chi Vượt Trần
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập nhịp họp rà soát biến động ngân sách ngày 10 hàng tháng với Ban Giám đốc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung Rolling Forecast và lịch điều hành FP&A hàng tháng
- Sản phẩm đầu ra tự kiểm chứng: Khung Rolling Forecast và lịch điều hành FP&A hàng tháng

**Tags:** #acc08_management_accounting_budgeting #day43 #capstone #acc08_cap11_rolling_zbb

---

## Day 44 — Capstone K08 (12/12): Nghiệm Thu Trọn Bộ Hệ Thống Kế Toán Quản Trị & Ngân Sách Sẵn Sàng Sang Soát Xét Thanh Tra Thuế (K09)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 8: Kế Toán Quản Trị Chi Phí, Phương Pháp `ABC Costing`, Dự Toán Ngân Sách Tổng Thể (`Master Budget`) & Phân Tích Biến Động | Chương: Chương 2: Lập Dự Toán Ngân Sách Tổng Thể (`Master Budget`), Phân Tích Biến Động (`Variance`) & Giá Chuyển Giao Nội Bộ | Unit: Capstone Khóa 8: Xây trọn bộ `Master Budget 4 Quý`, Hệ thống báo cáo `ABC / CVP` & Phân tích biến động `Variance` cho Ban Giám đốc | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chốt hoàn chỉnh trụ cột FP&A – Kế toán Quản trị trước khi sang chuyên đề soát xét sổ sách, kiểm toán và IFRS
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Capstone K08 (8/12): Phân Tích Đủ 6 Biến Động (`Giá/Lượng NVL – Giá/Hiệu Suất Công Nhân – SXC & Cơ Cấu Mix Bán Hàng`)): Chỉ đích danh nguyên nhân từng đồng lệch ngân sách giữa phòng Mua hàng, Quản đốc xưởng và Phòng Kinh; Day 41 (Capstone K08 (9/12): Thiết Kế Bảng Đánh Giá Trung Tâm Đầu Tư Chi Nhánh Bằng Chỉ Số `RI / EVA` Thay Thế `ROI` Đơn Thuần): Khuyến khích trưởng đơn vị mạnh dạn đầu tư dự án sinh lời cao hơn chi phí vốn WACC 11%; Day 42 (Capstone K08 (10/12): Thiết Lập Quy Chế Giá Chuyển Giao Nội Bộ Giữa Nhà Máy Sản Xuất & Công Ty Phân Phối Trực Thuộc): Cân bằng động lực phấn đấu của cả hai giám đốc bộ phận ở cả hai trạng thái dư và hết công suất; Day 43 (Capstone K08 (11/12): Chuyển Đổi Sang Mô Hình `Rolling Forecast` Trượt 4 Quý Kèm Quy Tắc Cắt Giảm `ZBB` Cho Khoản Chi Vượt Trần): Thiết lập nhịp họp rà soát biến động ngân sách ngày 10 hàng tháng với Ban Giám đốc
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ nghiệm thu Kế toán Quản trị & Ngân sách Khóa 8
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ nghiệm thu Kế toán Quản trị & Ngân sách Khóa 8; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chốt hoàn chỉnh trụ cột FP&A – Kế toán Quản trị trước khi sang chuyên đề soát xét sổ sách, kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K08 (12/12): Nghiệm Thu Trọn Bộ Hệ Thống Kế Toán Quản Trị & Ngân Sách Sẵn Sàng Sang Soát Xét Thanh Tra Thuế (K09)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chốt hoàn chỉnh trụ cột FP&A – Kế toán Quản trị trước khi sang chuyên đề soát xét sổ sách, kiểm toán và IFRS
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ nghiệm thu Kế toán Quản trị & Ngân sách Khóa 8
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ nghiệm thu Kế toán Quản trị & Ngân sách Khóa 8

**Tags:** #acc08_management_accounting_budgeting #day44 #capstone #acc08_cap12_nghiem_thu_quan_tri

---
