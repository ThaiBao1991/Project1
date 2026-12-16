# Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm)

> **Mã khóa:** `acc07_cost_accounting_and_special_sectors` · **Tổng số ngày:** 46 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** acc04_payroll_revenue_and_fs_tt99, acc05_einvoice_nd70_vat48_household_2026
> **Mục tiêu:** Làm chủ mảng kế toán có giá trị cao nhất trong doanh nghiệp thực thể: tính đúng giá thành sản xuất đa công đoạn và xử lý hạch toán 5 ngành đặc thù phức tạp nhất.

> **Lưu ý môi trường / an toàn:** Nội dung cập nhật theo Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026 thay TT 200/2014), Luật Thuế GTGT 48/2024/QH15, Luật Thuế TNDN 67/2025/QH15 và NĐ 70/2025/NĐ-CP. | Tài liệu phục vụ đào tạo nghiệp vụ kế toán – thuế – kiểm toán; không thay thế văn bản tư vấn pháp lý hoặc ý kiến kiểm toán độc lập chính thức.

# Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành

## Day 1 — Phân Biệt 'Chi Phí Sản Xuất' (`621, 622, 627 → 154 → 155 → 632`) Với 'Chi Phí Thời Kỳ' (`641, 642`) Trong Nhà Máy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiết yếu tố ở `TT 133/2016`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`) (Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết chuyển thẳng sang `632)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ chữ T luân chuyển giá trị từ Kho NVL → Phân xưởng → Kho Thành phẩm → Giá vốn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ chữ T luân chuyển giá trị từ Kho NVL → Phân xưởng → Kho Thành phẩm → Giá vốn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Biệt 'Chi Phí Sản Xuất' (`621, 622, 627 → 154 → 155 → 632`) Với 'Chi Phí Thời Kỳ' (`641, 642`) Trong Nhà Máy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiết yếu tố ở `TT 133/2016`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ chữ T luân chuyển giá trị từ Kho NVL → Phân xưởng → Kho Thành phẩm → Giá vốn
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ chữ T luân chuyển giá trị từ Kho NVL → Phân xưởng → Kho Thành phẩm → Giá vốn

**Tags:** #acc07_cost_accounting_and_special_sectors #day1 #gia_thanh_621_622_627 #tt99_vs_tt133_154

---

## Day 2 — Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết chuyển thẳng sang `632`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Phân Biệt 'Chi Phí Sản Xuất' (`621, 622, 627 → 154 → 155 → 632`) Với 'Chi Phí Thời Kỳ' (`641, 642`) Trong Nhà Máy): So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiết yếu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư (Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (`6271`))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản xuất 5 tấn nhựa sản xuất, hoàn kho NVL thừa, bán phế liệu và loại phần hao hụt vượt mức
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản xuất 5 tấn nhựa sản xuất, hoàn kho NVL thừa, bán phế liệu và loại phần hao hụt vượt mức; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết chuyển thẳng sang `632`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản xuất 5 tấn nhựa sản xuất, hoàn kho NVL thừa, bán phế liệu và loại phần hao hụt vượt mức
- Sản phẩm đầu ra tự kiểm chứng: Định khoản xuất 5 tấn nhựa sản xuất, hoàn kho NVL thừa, bán phế liệu và loại phần hao hụt vượt mức

**Tags:** #acc07_cost_accounting_and_special_sectors #day2 #tk_621_nvl #phe_lieu_thu_hoi_154

---

## Day 3 — Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (`6271`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Phân Biệt 'Chi Phí Sản Xuất' (`621, 622, 627 → 154 → 155 → 632`) Với 'Chi Phí Thời Kỳ' (`641, 642`) Trong Nhà Máy): So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiết yếu; Day 2 (Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`)): Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2` (Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa thẳng `Nợ 632 / Có 627)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính lương sản phẩm cho tổ 20 công nhân may/cơ khí và phân bổ vào lệnh sản xuất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính lương sản phẩm cho tổ 20 công nhân may/cơ khí và phân bổ vào lệnh sản xuất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (`6271`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính lương sản phẩm cho tổ 20 công nhân may/cơ khí và phân bổ vào lệnh sản xuất
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính lương sản phẩm cho tổ 20 công nhân may/cơ khí và phân bổ vào lệnh sản xuất

**Tags:** #acc07_cost_accounting_and_special_sectors #day3 #nhan_cong_622 #luong_san_pham

---

## Day 4 — Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa thẳng `Nợ 632 / Có 627` chứ không thổi giá thành đơn vị!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Phân Biệt 'Chi Phí Sản Xuất' (`621, 622, 627 → 154 → 155 → 632`) Với 'Chi Phí Thời Kỳ' (`641, 642`) Trong Nhà Máy): So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiết yếu; Day 2 (Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`)): Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết ch; Day 3 (Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư): Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: 3 Phương Pháp Đánh Giá Sản Phẩm Dở Dang Cuối Kỳ (`154`): Theo Chi Phí NVL Chính, Theo Sản Lượng Hoàn Thành Tương Đương (`EUP`) & Theo Chi Phí Định Mức (Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân công/SXC bỏ dần (ví dụ 60%))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập phân bổ `627` cố định khi sản lượng thực tế đạt 70% công suất thiết kế
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập phân bổ `627` cố định khi sản lượng thực tế đạt 70% công suất thiết kế; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa thẳng `Nợ 632 / Có 627` chứ không thổi giá thành đơn vị!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập phân bổ `627` cố định khi sản lượng thực tế đạt 70% công suất thiết kế
- Sản phẩm đầu ra tự kiểm chứng: Bài tập phân bổ `627` cố định khi sản lượng thực tế đạt 70% công suất thiết kế

**Tags:** #acc07_cost_accounting_and_special_sectors #day4 #chi_phi_sxc_627 #cong_suat_binh_thuong_vas02

---

## Day 5 — 3 Phương Pháp Đánh Giá Sản Phẩm Dở Dang Cuối Kỳ (`154`): Theo Chi Phí NVL Chính, Theo Sản Lượng Hoàn Thành Tương Đương (`EUP`) & Theo Chi Phí Định Mức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân công/SXC bỏ dần (ví dụ 60%)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Phân Biệt 'Chi Phí Sản Xuất' (`621, 622, 627 → 154 → 155 → 632`) Với 'Chi Phí Thời Kỳ' (`641, 642`) Trong Nhà Máy): So sánh sơ đồ hạch toán 3 tài khoản đầu 6 ở `TT 99/2025` với tập hợp thẳng vào `TK 154` chi tiết yếu; Day 2 (Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`)): Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết ch; Day 3 (Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư): Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (; Day 4 (Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2`): Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Xử Lý Sản Phẩm Phụ (`By-Products`) & Thiệt Hại Sản Phẩm Hỏng Trong Định Mức vs Ngoài Định Mức Sửa Chữa Lại (Trừ giá trị thu hồi sản phẩm phụ khỏi tổng chi phí chính; tách riêng chi phí sửa sản phẩm hỏng bắt đền hoặc đưa vào giá )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính giá trị dở dang cuối kỳ `154` theo phương pháp sản lượng tương đương EUP
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính giá trị dở dang cuối kỳ `154` theo phương pháp sản lượng tương đương EUP; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân côn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 3 Phương Pháp Đánh Giá Sản Phẩm Dở Dang Cuối Kỳ (`154`): Theo Chi Phí NVL Chính, Theo Sản Lượng Hoàn Thành Tương Đương (`EUP`) & Theo Chi Phí Định Mức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân công/SXC bỏ dần (ví dụ 60%)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính giá trị dở dang cuối kỳ `154` theo phương pháp sản lượng tương đương EUP
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính giá trị dở dang cuối kỳ `154` theo phương pháp sản lượng tương đương EUP

**Tags:** #acc07_cost_accounting_and_special_sectors #day5 #do_dang_cuoi_ky_154 #san_luong_tuong_duong_eup

---

## Day 6 — Xử Lý Sản Phẩm Phụ (`By-Products`) & Thiệt Hại Sản Phẩm Hỏng Trong Định Mức vs Ngoài Định Mức Sửa Chữa Lại
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trừ giá trị thu hồi sản phẩm phụ khỏi tổng chi phí chính; tách riêng chi phí sửa sản phẩm hỏng bắt đền hoặc đưa vào giá vốn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Kế Toán Chi Phí Nguyên Vật Liệu Trực Tiếp (`TK 621`), NVL Thừa Cuối Kỳ Nhập Lại Kho & Thu Hồi Phế Liệu Giảm Giá Thành (`152 / 154`)): Xử lý phần NVL tiêu hao vượt định mức thông thường (không được tính vào giá thành sản phẩm mà kết ch; Day 3 (Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư): Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (; Day 4 (Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2`): Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa th; Day 5 (3 Phương Pháp Đánh Giá Sản Phẩm Dở Dang Cuối Kỳ (`154`): Theo Chi Phí NVL Chính, Theo Sản Lượng Hoàn Thành Tương Đương (`EUP`) & Theo Chi Phí Định Mức): Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân công/SXC
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Phân Bổ Chi Phí Kết Hợp Cho Đồng Sản Phẩm (`Joint Products`: Chế Biến Lọc Dầu, Xẻ Gỗ, Chế Biến Thủy Sản Ra Nhiều Chính Phẩm) (Áp dụng phương pháp phân bổ theo Giá trị bán tại điểm tách (`Sales Value at Split-off`) hoặc Giá trị thuần có thể thực h)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản lô hàng bị 3% lỗi phải gia công lại và thu hồi bán sản phẩm phụ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản lô hàng bị 3% lỗi phải gia công lại và thu hồi bán sản phẩm phụ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trừ giá trị thu hồi sản phẩm phụ khỏi tổng chi phí chính; tách riêng chi phí sửa sản phẩm hỏng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Sản Phẩm Phụ (`By-Products`) & Thiệt Hại Sản Phẩm Hỏng Trong Định Mức vs Ngoài Định Mức Sửa Chữa Lại
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trừ giá trị thu hồi sản phẩm phụ khỏi tổng chi phí chính
- Bài 2: tách riêng chi phí sửa sản phẩm hỏng bắt đền hoặc đưa vào giá vốn
- Sản phẩm đầu ra tự kiểm chứng: Định khoản lô hàng bị 3% lỗi phải gia công lại và thu hồi bán sản phẩm phụ

**Tags:** #acc07_cost_accounting_and_special_sectors #day6 #san_pham_hong_154 #san_pham_phu

---

## Day 7 — Phân Bổ Chi Phí Kết Hợp Cho Đồng Sản Phẩm (`Joint Products`: Chế Biến Lọc Dầu, Xẻ Gỗ, Chế Biến Thủy Sản Ra Nhiều Chính Phẩm)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng phương pháp phân bổ theo Giá trị bán tại điểm tách (`Sales Value at Split-off`) hoặc Giá trị thuần có thể thực hiện ước tính (`NRV`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Kế Toán Nhân Công Trực Tiếp (`TK 622`): Lương Sản Phẩm, Phụ Cấp Theo Ca, Bảo Hiểm `21.5%` & Phần Ngừng Việc Chờ Vật Tư): Phân tách lương công nhân vận hành trực tiếp (`622`) với lương quản đốc/kỹ sư bảo trì/kiểm tra KCS (; Day 4 (Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2`): Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa th; Day 5 (3 Phương Pháp Đánh Giá Sản Phẩm Dở Dang Cuối Kỳ (`154`): Theo Chi Phí NVL Chính, Theo Sản Lượng Hoàn Thành Tương Đương (`EUP`) & Theo Chi Phí Định Mức): Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân công/SXC; Day 6 (Xử Lý Sản Phẩm Phụ (`By-Products`) & Thiệt Hại Sản Phẩm Hỏng Trong Định Mức vs Ngoài Định Mức Sửa Chữa Lại): Trừ giá trị thu hồi sản phẩm phụ khỏi tổng chi phí chính; tách riêng chi phí sửa sản phẩm hỏng bắt đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Phân Bổ Chi Phí Các Phân Xưởng Phục Vụ Lẫn Nhau (`Phân Xưởng Điện – Nồi Hơi – Cơ Điện` Phục Vụ Cho Xưởng Chính) (Thực hành phương pháp phân bổ trực tiếp, bậc thang (`Step-Down`) và đại số tuyến tính cho các bộ phận phụ trợ nhà máy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập phân bổ 600 triệu chi phí sơ chế chung ra 3 dòng sản phẩm chính tại điểm tách
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập phân bổ 600 triệu chi phí sơ chế chung ra 3 dòng sản phẩm chính tại điểm tách; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng phương pháp phân bổ theo Giá trị bán tại điểm tách (`Sales Value at Split-off`) hoặc Gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Bổ Chi Phí Kết Hợp Cho Đồng Sản Phẩm (`Joint Products`: Chế Biến Lọc Dầu, Xẻ Gỗ, Chế Biến Thủy Sản Ra Nhiều Chính Phẩm)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng phương pháp phân bổ theo Giá trị bán tại điểm tách (`Sales Value at Split-off`) hoặc Giá trị thuần có thể thực hiện ước tính (`NRV`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập phân bổ 600 triệu chi phí sơ chế chung ra 3 dòng sản phẩm chính tại điểm tách
- Sản phẩm đầu ra tự kiểm chứng: Bài tập phân bổ 600 triệu chi phí sơ chế chung ra 3 dòng sản phẩm chính tại điểm tách

**Tags:** #acc07_cost_accounting_and_special_sectors #day7 #dong_san_pham_joint_cost #split_off_costing

---

## Day 8 — Phân Bổ Chi Phí Các Phân Xưởng Phục Vụ Lẫn Nhau (`Phân Xưởng Điện – Nồi Hơi – Cơ Điện` Phục Vụ Cho Xưởng Chính)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: Tập hợp chi phí 621–622–627 (TT 99) vs 154 (TT 133), Phân bổ SXC biến đổi/cố định & 3 Cách đánh giá dở dang cuối kỳ | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hành phương pháp phân bổ trực tiếp, bậc thang (`Step-Down`) và đại số tuyến tính cho các bộ phận phụ trợ nhà máy
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Chi Phí Sản Xuất Chung (`TK 627`): Tách SXC Biến Đổi & SXC Cố Định Theo Công Suất Bình Thường Chuẩn `VAS 02 / IAS 2`): Khi nhà máy chỉ chạy 60% công suất bình thường, 40% khấu hao nhà xưởng không phân bổ hết phải đưa th; Day 5 (3 Phương Pháp Đánh Giá Sản Phẩm Dở Dang Cuối Kỳ (`154`): Theo Chi Phí NVL Chính, Theo Sản Lượng Hoàn Thành Tương Đương (`EUP`) & Theo Chi Phí Định Mức): Thực hành tính `EUP` riêng cho NVL bỏ một lần đầu quy trình (100%) và chi phí chế biến nhân công/SXC; Day 6 (Xử Lý Sản Phẩm Phụ (`By-Products`) & Thiệt Hại Sản Phẩm Hỏng Trong Định Mức vs Ngoài Định Mức Sửa Chữa Lại): Trừ giá trị thu hồi sản phẩm phụ khỏi tổng chi phí chính; tách riêng chi phí sửa sản phẩm hỏng bắt đ; Day 7 (Phân Bổ Chi Phí Kết Hợp Cho Đồng Sản Phẩm (`Joint Products`: Chế Biến Lọc Dầu, Xẻ Gỗ, Chế Biến Thủy Sản Ra Nhiều Chính Phẩm)): Áp dụng phương pháp phân bổ theo Giá trị bán tại điểm tách (`Sales Value at Split-off`) hoặc Giá trị
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính phân bổ chi phí bộ phận điện nước nội bộ vào phân xưởng A và phân xưởng B
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính phân bổ chi phí bộ phận điện nước nội bộ vào phân xưởng A và phân xưởng B; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hành phương pháp phân bổ trực tiếp, bậc thang (`Step-Down`) và đại số tuyến tính cho các b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Bổ Chi Phí Các Phân Xưởng Phục Vụ Lẫn Nhau (`Phân Xưởng Điện – Nồi Hơi – Cơ Điện` Phục Vụ Cho Xưởng Chính)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hành phương pháp phân bổ trực tiếp, bậc thang (`Step-Down`) và đại số tuyến tính cho các bộ phận phụ trợ nhà máy
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính phân bổ chi phí bộ phận điện nước nội bộ vào phân xưởng A và phân xưởng B
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính phân bổ chi phí bộ phận điện nước nội bộ vào phân xưởng A và phân xưởng B

**Tags:** #acc07_cost_accounting_and_special_sectors #day8 #phan_xuong_phu_tro #step_down_allocation

---

## Day 9 — Phương Pháp Tính Giá Thành Giản Đơn (1 Mặt Hàng Liên Tục Như Gạch, Nước Đóng Chai, Bao Bì Đơn) & Lập Thẻ Tính Giá Thành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng nhập kho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu (Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu hoàn tất đơn đó)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính giá thành tháng 12 cho nhà máy sản xuất nước đóng bình
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính giá thành tháng 12 cho nhà máy sản xuất nước đóng bình; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phương Pháp Tính Giá Thành Giản Đơn (1 Mặt Hàng Liên Tục Như Gạch, Nước Đóng Chai, Bao Bì Đơn) & Lập Thẻ Tính Giá Thành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng nhập kho
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính giá thành tháng 12 cho nhà máy sản xuất nước đóng bình
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính giá thành tháng 12 cho nhà máy sản xuất nước đóng bình

**Tags:** #acc07_cost_accounting_and_special_sectors #day9 #gia_thanh_gian_don #the_gia_thanh

---

## Day 10 — Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu hoàn tất đơn đó
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phương Pháp Tính Giá Thành Giản Đơn (1 Mặt Hàng Liên Tục Như Gạch, Nước Đóng Chai, Bao Bì Đơn) & Lập Thẻ Tính Giá Thành): Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng nhập k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ) (Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngược lại)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tập hợp chi phí theo 3 mã Job cơ khí chính xác đang chạy song song trong tháng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tập hợp chi phí theo 3 mã Job cơ khí chính xác đang chạy song song trong tháng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu hoàn tất đơn đó
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tập hợp chi phí theo 3 mã Job cơ khí chính xác đang chạy song song trong tháng
- Sản phẩm đầu ra tự kiểm chứng: Bảng tập hợp chi phí theo 3 mã Job cơ khí chính xác đang chạy song song trong tháng

**Tags:** #acc07_cost_accounting_and_special_sectors #day10 #gia_thanh_don_dat_hang #job_order_costing

---

## Day 11 — Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngược lại
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phương Pháp Tính Giá Thành Giản Đơn (1 Mặt Hàng Liên Tục Như Gạch, Nước Đóng Chai, Bao Bì Đơn) & Lập Thẻ Tính Giá Thành): Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng nhập k; Day 10 (Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu): Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu ho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song (Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang phân xưởng sau)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính giá thành 4 cỡ ống nhựa theo Phương pháp Hệ số và 3 mã bánh theo Tỷ lệ định mức
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính giá thành 4 cỡ ống nhựa theo Phương pháp Hệ số và 3 mã bánh theo Tỷ lệ định mức; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhâ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngược lại
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính giá thành 4 cỡ ống nhựa theo Phương pháp Hệ số và 3 mã bánh theo Tỷ lệ định mức
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính giá thành 4 cỡ ống nhựa theo Phương pháp Hệ số và 3 mã bánh theo Tỷ lệ định mức

**Tags:** #acc07_cost_accounting_and_special_sectors #day11 #gia_thanh_he_so #gia_thanh_ty_le

---

## Day 12 — Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang phân xưởng sau
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phương Pháp Tính Giá Thành Giản Đơn (1 Mặt Hàng Liên Tục Như Gạch, Nước Đóng Chai, Bao Bì Đơn) & Lập Thẻ Tính Giá Thành): Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng nhập k; Day 10 (Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu): Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu ho; Day 11 (Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ)): Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng (Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá đầu vào ở xưởng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính giá thành 2 phân xưởng nối tiếp theo phương pháp kết chuyển tuần tự và song song
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính giá thành 2 phân xưởng nối tiếp theo phương pháp kết chuyển tuần tự và song song; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang phân xưởng sau
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính giá thành 2 phân xưởng nối tiếp theo phương pháp kết chuyển tuần tự và song song
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính giá thành 2 phân xưởng nối tiếp theo phương pháp kết chuyển tuần tự và song song

**Tags:** #acc07_cost_accounting_and_special_sectors #day12 #gia_thanh_phan_buoc #ban_thanh_pham

---

## Day 13 — Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá đầu vào ở xưởng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Phương Pháp Tính Giá Thành Giản Đơn (1 Mặt Hàng Liên Tục Như Gạch, Nước Đóng Chai, Bao Bì Đơn) & Lập Thẻ Tính Giá Thành): Áp dụng công thức `Tổng Z = Dở đầu + Phát sinh - Dở cuối - Phế liệu/Hỏng` chia tổng sản lượng nhập k; Day 10 (Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu): Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu ho; Day 11 (Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ)): Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngư; Day 12 (Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song): Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`) (Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm vận chuyển nội bộ/hó)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân tích chênh lệch BOM thực tế vs kế hoạch cho 1 lô 1.000 sản phẩm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân tích chênh lệch BOM thực tế vs kế hoạch cho 1 lô 1.000 sản phẩm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá đầu vào ở xưởng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân tích chênh lệch BOM thực tế vs kế hoạch cho 1 lô 1.000 sản phẩm
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân tích chênh lệch BOM thực tế vs kế hoạch cho 1 lô 1.000 sản phẩm

**Tags:** #acc07_cost_accounting_and_special_sectors #day13 #gia_thanh_dinh_muc #dinh_muc_bom

---

## Day 14 — Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm vận chuyển nội bộ/hóa đơn phí gia công
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Phương Pháp Tính Giá Thành Theo Đơn Đặt Hàng (`Job Order Costing`): Nội Thất Đo Ni, Máy Công Cụ & Gia Công Khuôn Mẫu): Mở thẻ chi phí `154` riêng cho từng mã Đơn hàng/Hợp đồng và chỉ kết chuyển giá vốn khi nghiệm thu ho; Day 11 (Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ)): Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngư; Day 12 (Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song): Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang p; Day 13 (Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng): Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Xử Lý Chi Phí Ngừng Sản Xuất Theo Thời Vụ (Trích Trước Qua `335` / Phân Bổ `242`) & Chi Phí Bảo Hành Đưa Vào Giá Thành Công Nghiệp (Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt bất thường)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản đủ 2 chiều Bên đặt gia công và Bên nhận gia công xuất hóa đơn GTGT 8%/10%
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản đủ 2 chiều Bên đặt gia công và Bên nhận gia công xuất hóa đơn GTGT 8%/10%; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm vận chuyển nội bộ/hóa đơn phí gia công
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản đủ 2 chiều Bên đặt gia công và Bên nhận gia công xuất hóa đơn GTGT 8%/10%
- Sản phẩm đầu ra tự kiểm chứng: Định khoản đủ 2 chiều Bên đặt gia công và Bên nhận gia công xuất hóa đơn GTGT 8%/10%

**Tags:** #acc07_cost_accounting_and_special_sectors #day14 #ke_toan_gia_cong #nvl_gui_gia_cong

---

## Day 15 — Xử Lý Chi Phí Ngừng Sản Xuất Theo Thời Vụ (Trích Trước Qua `335` / Phân Bổ `242`) & Chi Phí Bảo Hành Đưa Vào Giá Thành Công Nghiệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt bất thường
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Phương Pháp Hệ Số (1 Quy Trình Ra Nhiều Size S–M–L Như Giày Dép/Quần Áo) & Phương Pháp Tỷ Lệ Giá Kế Hoạch (Khi Hàng Trăm Quy Cách Nhỏ)): Quy đổi toàn bộ sản phẩm các cỡ về 'Sản phẩm chuẩn hệ số 1.0' để chia đều chi phí chung rồi nhân ngư; Day 12 (Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song): Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang p; Day 13 (Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng): Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá ; Day 14 (Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`)): Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Đặc Thù Kế Toán Doanh Nghiệp Chế Xuất (`EPE`): Theo Dõi Báo Cáo Quyết Toán Hải Quan (`Nhập – Xuất – Tồn` Nguyên Liệu Miễn Thuế) Khớp Sổ Kế Toán (Giải thích lệch số liệu giữa Sổ cái kế toán (`tính bằng tiền`) và Báo cáo quyết toán hải quan (`tính bằng lượng định mức)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản trích trước chi phí đại tu dây chuyền hàng tháng và quyết toán cuối năm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản trích trước chi phí đại tu dây chuyền hàng tháng và quyết toán cuối năm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Chi Phí Ngừng Sản Xuất Theo Thời Vụ (Trích Trước Qua `335` / Phân Bổ `242`) & Chi Phí Bảo Hành Đưa Vào Giá Thành Công Nghiệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt bất thường
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản trích trước chi phí đại tu dây chuyền hàng tháng và quyết toán cuối năm
- Sản phẩm đầu ra tự kiểm chứng: Định khoản trích trước chi phí đại tu dây chuyền hàng tháng và quyết toán cuối năm

**Tags:** #acc07_cost_accounting_and_special_sectors #day15 #ngung_san_xuat_thoi_vu #bao_duong_dinh_ky_154

---

## Day 16 — Đặc Thù Kế Toán Doanh Nghiệp Chế Xuất (`EPE`): Theo Dõi Báo Cáo Quyết Toán Hải Quan (`Nhập – Xuất – Tồn` Nguyên Liệu Miễn Thuế) Khớp Sổ Kế Toán
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải thích lệch số liệu giữa Sổ cái kế toán (`tính bằng tiền`) và Báo cáo quyết toán hải quan (`tính bằng lượng định mức thực tế`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Phương Pháp Phân Bước (Nhiều Phân Xưởng Nối Tiếp: Sợi → Dệt → Nhuộm → May): Kết Chuyển Tuần Tự Có Bán Thành Phẩm vs Song Song): Tính giá thành từng công đoạn trung gian khi công ty vừa bán sợi/vải ra ngoài vừa chuyển tiếp sang p; Day 13 (Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng): Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá ; Day 14 (Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`)): Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm ; Day 15 (Xử Lý Chi Phí Ngừng Sản Xuất Theo Thời Vụ (Trích Trước Qua `335` / Phân Bổ `242`) & Chi Phí Bảo Hành Đưa Vào Giá Thành Công Nghiệp): Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt bất th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: 5 Lỗi Giá Thành Bị Thuế Loại & Kiểm Toán Bác Bỏ: Không Có Bảng Định Mức NVL, Phân Bổ 627 Mù Quáng & Đưa Tiền Hàng Tặng Mẫu Vào Giá Thành (Phải giữ hồ sơ định mức kỹ thuật đầu năm và tách chi phí sản phẩm mẫu tiếp thị sang `TK 641`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist đối khớp số dư tồn kho cuối năm giữa Kế toán và Phòng Xuất nhập khẩu EPE
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist đối khớp số dư tồn kho cuối năm giữa Kế toán và Phòng Xuất nhập khẩu EPE; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải thích lệch số liệu giữa Sổ cái kế toán (`tính bằng tiền`) và Báo cáo quyết toán hải quan (
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đặc Thù Kế Toán Doanh Nghiệp Chế Xuất (`EPE`): Theo Dõi Báo Cáo Quyết Toán Hải Quan (`Nhập – Xuất – Tồn` Nguyên Liệu Miễn Thuế) Khớp Sổ Kế Toán
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải thích lệch số liệu giữa Sổ cái kế toán (`tính bằng tiền`) và Báo cáo quyết toán hải quan (`tính bằng lượng định mức thực tế`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist đối khớp số dư tồn kho cuối năm giữa Kế toán và Phòng Xuất nhập khẩu EPE
- Sản phẩm đầu ra tự kiểm chứng: Checklist đối khớp số dư tồn kho cuối năm giữa Kế toán và Phòng Xuất nhập khẩu EPE

**Tags:** #acc07_cost_accounting_and_special_sectors #day16 #doanh_nghiep_che_xuat_epe #bao_cao_quyet_toan_hq

---

## Day 17 — 5 Lỗi Giá Thành Bị Thuế Loại & Kiểm Toán Bác Bỏ: Không Có Bảng Định Mức NVL, Phân Bổ 627 Mù Quáng & Đưa Tiền Hàng Tặng Mẫu Vào Giá Thành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phải giữ hồ sơ định mức kỹ thuật đầu năm và tách chi phí sản phẩm mẫu tiếp thị sang `TK 641`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tính Giá Thành Theo Định Mức (`Standard Costing / BOM`) & Kết Chuyển Chênh Lệch Giá / Lượng NVL Vào Cuối Tháng): Kiểm tra sai lệch thực tế so với Định mức BOM kỹ thuật để báo động sớm nạn thất thoát hoặc tăng giá ; Day 14 (Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`)): Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm ; Day 15 (Xử Lý Chi Phí Ngừng Sản Xuất Theo Thời Vụ (Trích Trước Qua `335` / Phân Bổ `242`) & Chi Phí Bảo Hành Đưa Vào Giá Thành Công Nghiệp): Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt bất th; Day 16 (Đặc Thù Kế Toán Doanh Nghiệp Chế Xuất (`EPE`): Theo Dõi Báo Cáo Quyết Toán Hải Quan (`Nhập – Xuất – Tồn` Nguyên Liệu Miễn Thuế) Khớp Sổ Kế Toán): Giải thích lệch số liệu giữa Sổ cái kế toán (`tính bằng tiền`) và Báo cáo quyết toán hải quan (`tính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Ôn Tập Chặng 1 Khóa 7: Tập Hợp `621–622–627 → 154`, Công Suất Chuẩn, Dở Dang `EUP` & 5 Phương Pháp Tính Giá Thành (Chọn đúng phương pháp giá thành theo đặc trưng công nghệ của từng nhà máy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist kiểm soát quy trình tính giá thành nhà máy hàng tháng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist kiểm soát quy trình tính giá thành nhà máy hàng tháng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phải giữ hồ sơ định mức kỹ thuật đầu năm và tách chi phí sản phẩm mẫu tiếp thị sang `TK 641`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 5 Lỗi Giá Thành Bị Thuế Loại & Kiểm Toán Bác Bỏ: Không Có Bảng Định Mức NVL, Phân Bổ 627 Mù Quáng & Đưa Tiền Hàng Tặng Mẫu Vào Giá Thành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phải giữ hồ sơ định mức kỹ thuật đầu năm và tách chi phí sản phẩm mẫu tiếp thị sang `TK 641`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist kiểm soát quy trình tính giá thành nhà máy hàng tháng
- Sản phẩm đầu ra tự kiểm chứng: Checklist kiểm soát quy trình tính giá thành nhà máy hàng tháng

**Tags:** #acc07_cost_accounting_and_special_sectors #day17 #loi_tinh_gia_thanh #kiem_soat_154

---

## Day 18 — Ôn Tập Chặng 1 Khóa 7: Tập Hợp `621–622–627 → 154`, Công Suất Chuẩn, Dở Dang `EUP` & 5 Phương Pháp Tính Giá Thành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 1: Kế Toán Tập Hợp Chi Phí (`621–622–627 → 154`), Dở Dang Cuối Kỳ & 5 Phương Pháp Tính Giá Thành | Unit: 5 Phương pháp tính giá thành thực chiến (Giản đơn, Đơn đặt hàng Job Order, Hệ số, Tỷ lệ, Phân bước kết chuyển tuần tự vs song song) | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chọn đúng phương pháp giá thành theo đặc trưng công nghệ của từng nhà máy
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kế Toán Gia Công Thuê Ngoài (`Đưa NVL Cho Xưởng Khác Gia Công → Nhận Lại Thành Phẩm` `TK 154`) & Nhận Gia Công Cho Khách (`Chỉ Thu Phí Gia Công`)): Lưu ý theo dõi riêng lượng NVL gửi đi gia công (`chi tiết 154/152`) và chứng từ phiếu xuất kho kiêm ; Day 15 (Xử Lý Chi Phí Ngừng Sản Xuất Theo Thời Vụ (Trích Trước Qua `335` / Phân Bổ `242`) & Chi Phí Bảo Hành Đưa Vào Giá Thành Công Nghiệp): Giữ đơn giá thành phẩm giữa tháng cao điểm và tháng bảo trì máy móc định kỳ không bị nhảy vọt bất th; Day 16 (Đặc Thù Kế Toán Doanh Nghiệp Chế Xuất (`EPE`): Theo Dõi Báo Cáo Quyết Toán Hải Quan (`Nhập – Xuất – Tồn` Nguyên Liệu Miễn Thuế) Khớp Sổ Kế Toán): Giải thích lệch số liệu giữa Sổ cái kế toán (`tính bằng tiền`) và Báo cáo quyết toán hải quan (`tính; Day 17 (5 Lỗi Giá Thành Bị Thuế Loại & Kiểm Toán Bác Bỏ: Không Có Bảng Định Mức NVL, Phân Bổ 627 Mù Quáng & Đưa Tiền Hàng Tặng Mẫu Vào Giá Thành): Phải giữ hồ sơ định mức kỹ thuật đầu năm và tách chi phí sản phẩm mẫu tiếp thị sang `TK 641`
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập đối chiếu cùng một xưởng dùng Hệ số vs Đơn đặt hàng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập đối chiếu cùng một xưởng dùng Hệ số vs Đơn đặt hàng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chọn đúng phương pháp giá thành theo đặc trưng công nghệ của từng nhà máy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Chặng 1 Khóa 7: Tập Hợp `621–622–627 → 154`, Công Suất Chuẩn, Dở Dang `EUP` & 5 Phương Pháp Tính Giá Thành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn đúng phương pháp giá thành theo đặc trưng công nghệ của từng nhà máy
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập đối chiếu cùng một xưởng dùng Hệ số vs Đơn đặt hàng
- Sản phẩm đầu ra tự kiểm chứng: Bài tập đối chiếu cùng một xưởng dùng Hệ số vs Đơn đặt hàng

**Tags:** #acc07_cost_accounting_and_special_sectors #day18 #review #tong_on_gia_thanh_sx

---

# Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone

## Day 19 — Kế Toán Xây Lắp (`VAS 15`): Hợp Đồng Giá Cố Định vs Chi Phí Cộng Phí, Thanh Toán Theo Tiến Độ Kế Hoạch (`TK 337`) & Nghiệm Thu Khối Lượng Thực Hiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực tế / tổng dự toán`), tách riêng `337` khỏi `131`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu (Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quyết toán công trình m)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản trọn chu trình 1 công trình xây dựng 9 tháng qua `154 → 632` và `337 ↔ 511`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản trọn chu trình 1 công trình xây dựng 9 tháng qua `154 → 632` và `337 ↔ 511`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Xây Lắp (`VAS 15`): Hợp Đồng Giá Cố Định vs Chi Phí Cộng Phí, Thanh Toán Theo Tiến Độ Kế Hoạch (`TK 337`) & Nghiệm Thu Khối Lượng Thực Hiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực tế / tổng dự toán`), tách riêng `337` khỏi `131`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản trọn chu trình 1 công trình xây dựng 9 tháng qua `154 → 632` và `337 ↔ 511`
- Sản phẩm đầu ra tự kiểm chứng: Định khoản trọn chu trình 1 công trình xây dựng 9 tháng qua `154 → 632` và `337 ↔ 511`

**Tags:** #acc07_cost_accounting_and_special_sectors #day19 #ke_toan_xay_lap_vas15 #tk_337_tien_do

---

## Day 20 — Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quyết toán công trình mới xuất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kế Toán Xây Lắp (`VAS 15`): Hợp Đồng Giá Cố Định vs Chi Phí Cộng Phí, Thanh Toán Theo Tiến Độ Kế Hoạch (`TK 337`) & Nghiệm Thu Khối Lượng Thực Hiện): Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực tế / 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`) (Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `Nợ 133 / Có 33312` K)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập hạch toán giao thầu phụ, giữ lại 5% bảo hành công trình 12 tháng và trích `352`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập hạch toán giao thầu phụ, giữ lại 5% bảo hành công trình 12 tháng và trích `352`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quyết toán công trình mới xuất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập hạch toán giao thầu phụ, giữ lại 5% bảo hành công trình 12 tháng và trích `352`
- Sản phẩm đầu ra tự kiểm chứng: Bài tập hạch toán giao thầu phụ, giữ lại 5% bảo hành công trình 12 tháng và trích `352`

**Tags:** #acc07_cost_accounting_and_special_sectors #day20 #thau_phu_xay_lap #bao_hanh_352_xay_dung

---

## Day 21 — Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `Nợ 133 / Có 33312` KHI ĐÃ CÓ CHỨNG TỪ NỘP TIỀN VÀO NGÂN SÁCH
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kế Toán Xây Lắp (`VAS 15`): Hợp Đồng Giá Cố Định vs Chi Phí Cộng Phí, Thanh Toán Theo Tiến Độ Kế Hoạch (`TK 337`) & Nghiệm Thu Khối Lượng Thực Hiện): Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực tế / ; Day 20 (Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu): Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`) (Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 99/2025` & xuất HĐĐT )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản trọn lô hàng nhập khẩu 40.000 USD điều kiện FOB kèm phí bảo hiểm, cước biển, 10% thuế NK và 8% VAT
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản trọn lô hàng nhập khẩu 40.000 USD điều kiện FOB kèm phí bảo hiểm, cước biển, 10% thuế NK và 8% VAT; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `Nợ 133 / Có 33312` KHI ĐÃ CÓ CHỨNG TỪ NỘP TIỀN VÀO NGÂN SÁCH
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản trọn lô hàng nhập khẩu 40.000 USD điều kiện FOB kèm phí bảo hiểm, cước biển, 10% thuế NK và 8% VAT
- Sản phẩm đầu ra tự kiểm chứng: Định khoản trọn lô hàng nhập khẩu 40.000 USD điều kiện FOB kèm phí bảo hiểm, cước biển, 10% thuế NK và 8% VAT

**Tags:** #acc07_cost_accounting_and_special_sectors #day21 #ke_toan_nhap_khau #thue_nhap_khau_33312

---

## Day 22 — Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 99/2025` & xuất HĐĐT thương mại chuẩn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kế Toán Xây Lắp (`VAS 15`): Hợp Đồng Giá Cố Định vs Chi Phí Cộng Phí, Thanh Toán Theo Tiến Độ Kế Hoạch (`TK 337`) & Nghiệm Thu Khối Lượng Thực Hiện): Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực tế / ; Day 20 (Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu): Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quy; Day 21 (Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`)): Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn (Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher của shop tự tạo thì trừ do)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập định khoản lô xuất khẩu CIF kèm cước biển phải trả hộ và hoa hồng môi giới nước ngoài
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập định khoản lô xuất khẩu CIF kèm cước biển phải trả hộ và hoa hồng môi giới nước ngoài; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 99/2025` & xuất HĐĐT thương mại chuẩn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập định khoản lô xuất khẩu CIF kèm cước biển phải trả hộ và hoa hồng môi giới nước ngoài
- Sản phẩm đầu ra tự kiểm chứng: Bài tập định khoản lô xuất khẩu CIF kèm cước biển phải trả hộ và hoa hồng môi giới nước ngoài

**Tags:** #acc07_cost_accounting_and_special_sectors #day22 #ke_toan_xuat_khau #doanh_thu_fob_cif

---

## Day 23 — Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher của shop tự tạo thì trừ doanh thu (`ghi nhận giá thuần`); phí sàn hạch toán `641` có hóa đơn sàn xuất về
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Kế Toán Xây Lắp (`VAS 15`): Hợp Đồng Giá Cố Định vs Chi Phí Cộng Phí, Thanh Toán Theo Tiến Độ Kế Hoạch (`TK 337`) & Nghiệm Thu Khối Lượng Thực Hiện): Ghi nhận doanh thu theo khối lượng đã xác nhận hay tỷ lệ hoàn thành công việc (`% chi phí thực tế / ; Day 20 (Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu): Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quy; Day 21 (Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`)): Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `; Day 22 (Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`)): Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 9
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn (Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt chế biến và ghi nhận )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản chi tiết bảng sao kê đối soát 1 tuần từ sàn TMĐT có 300 đơn thành công + 25 đơn hoàn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản chi tiết bảng sao kê đối soát 1 tuần từ sàn TMĐT có 300 đơn thành công + 25 đơn hoàn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`)
- Bài 2: Voucher của shop tự tạo thì trừ doanh thu (`ghi nhận giá thuần`)
- Bài 3: phí sàn hạch toán `641` có hóa đơn sàn xuất về
- Sản phẩm đầu ra tự kiểm chứng: Định khoản chi tiết bảng sao kê đối soát 1 tuần từ sàn TMĐT có 300 đơn thành công + 25 đơn hoàn

**Tags:** #acc07_cost_accounting_and_special_sectors #day23 #ke_toan_tmdt #voucher_hoan_don

---

## Day 24 — Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt chế biến và ghi nhận đúng hoa hồng 25% Grab/ShopeeFood vào `641`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Xử Lý Thầu Phụ, Bảo Hành Công Trình (`5% Giữ Lại`), Bảo Lãnh Ngân Hàng & Công Trình Dở Dang Kéo Dài Nhiều Năm Bị Sai Kỳ Doanh Thu): Lưu ý thời điểm xuất hóa đơn xây lắp theo từng lần nghiệm thu hoàn thành hạng mục không được chờ quy; Day 21 (Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`)): Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `; Day 22 (Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`)): Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 9; Day 23 (Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn): Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher của sh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm (Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho ứng dụng và hạch toá)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập hạch toán 1 tuần vận hành bếp nhà hàng từ nhập thịt rau đến doanh thu POS và App giao đồ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập hạch toán 1 tuần vận hành bếp nhà hàng từ nhập thịt rau đến doanh thu POS và App giao đồ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt chế biến và ghi nhận đúng hoa hồng 25% Grab/ShopeeFood vào `641`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập hạch toán 1 tuần vận hành bếp nhà hàng từ nhập thịt rau đến doanh thu POS và App giao đồ
- Sản phẩm đầu ra tự kiểm chứng: Bài tập hạch toán 1 tuần vận hành bếp nhà hàng từ nhập thịt rau đến doanh thu POS và App giao đồ

**Tags:** #acc07_cost_accounting_and_special_sectors #day24 #ke_toan_fnb #recipe_bom_bep

---

## Day 25 — Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho ứng dụng và hạch toán dự án sản xuất phần mềm hưởng ưu đãi TNDN
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kế Toán Nhập Khẩu Hàng Hóa (`EXW, FOB, CIF`), Hải Quan, Thuế Nhập Khẩu (`3333`), Thuế TTĐB (`3332`) & Thuế GTGT Hàng Nhập (`33312`)): Hiểu cách cộng Thuế NK & TTĐB vào giá vốn `152/156/211`, còn GTGT hàng nhập khẩu chỉ được khấu trừ `; Day 22 (Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`)): Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 9; Day 23 (Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn): Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher của sh; Day 24 (Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn): Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản (Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất hóa đơn GTGT trên p)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ định khoản chuẩn cho 1 studio phần mềm/game vừa bán SaaS năm vừa nhận gia công outsourcing
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ định khoản chuẩn cho 1 studio phần mềm/game vừa bán SaaS năm vừa nhận gia công outsourcing; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho ứng dụng và hạch toán dự án sản xuất phần mềm hưởng ưu đãi TNDN
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ định khoản chuẩn cho 1 studio phần mềm/game vừa bán SaaS năm vừa nhận gia công outsourcing
- Sản phẩm đầu ra tự kiểm chứng: Bộ định khoản chuẩn cho 1 studio phần mềm/game vừa bán SaaS năm vừa nhận gia công outsourcing

**Tags:** #acc07_cost_accounting_and_special_sectors #day25 #ke_toan_phan_mem_saas #von_hoa_phan_mem_213

---

## Day 26 — Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất hóa đơn GTGT trên phần thu trừ giá đất) với thời điểm bàn giao thực tế ghi `511/632`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Kế Toán Xuất Khẩu Hàng Hóa, Chiết Khấu Bộ Chứng Từ, Hoa Hồng Môi Giới Ngoại & Xác Định Thời Điểm Ghi Nhận Doanh Thu Xuất Khẩu (`Thông Quan` vs `Giao Lên Tàu`)): Điều chỉnh tỷ giá ngày ghi nhận doanh thu xuất khẩu vs ngày mở tờ khai hải quan theo hướng dẫn `TT 9; Day 23 (Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn): Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher của sh; Day 24 (Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn): Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt c; Day 25 (Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm): Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa (Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi TNDN xã hội hóa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản 3 giai đoạn một căn hộ hình thành trong tương lai (Thu tiền đợt 1 → Xây thô → Bàn giao sổ)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản 3 giai đoạn một căn hộ hình thành trong tương lai (Thu tiền đợt 1 → Xây thô → Bàn giao sổ); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` +
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất hóa đơn GTGT trên phần thu trừ giá đất) với thời điểm bàn giao thực tế ghi `511/632`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản 3 giai đoạn một căn hộ hình thành trong tương lai (Thu tiền đợt 1 → Xây thô → Bàn giao sổ)
- Sản phẩm đầu ra tự kiểm chứng: Định khoản 3 giai đoạn một căn hộ hình thành trong tương lai (Thu tiền đợt 1 → Xây thô → Bàn giao sổ)

**Tags:** #acc07_cost_accounting_and_special_sectors #day26 #ke_toan_chu_dau_tu_bds #ban_giao_bds_511

---

## Day 27 — Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi TNDN xã hội hóa
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Kế Toán Thương Mại Điện Tử (Shopee, TikTok, Lazada): Tách Doanh Thu Sau Trợ Giá Sàn vs Trợ Giá Shop, Phí Sàn, Rút Tiền Ví & Hoàn Đơn): Quy tắc vàng: Voucher của sàn trợ giá thì sàn trả bù (`tính vào giá bán thanh toán`); Voucher của sh; Day 24 (Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn): Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt c; Day 25 (Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm): Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho ; Day 26 (Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản): Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm (Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kết thúc tour kết chuy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản 1 kỳ thu học phí năm học mới 9 tháng và ghi nhận giá vốn phòng khám
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản 1 kỳ thu học phí năm học mới 9 tháng và ghi nhận giá vốn phòng khám; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi TNDN xã hội hóa
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản 1 kỳ thu học phí năm học mới 9 tháng và ghi nhận giá vốn phòng khám
- Sản phẩm đầu ra tự kiểm chứng: Định khoản 1 kỳ thu học phí năm học mới 9 tháng và ghi nhận giá vốn phòng khám

**Tags:** #acc07_cost_accounting_and_special_sectors #day27 #ke_toan_giao_duc_y_te #uu_dai_xa_hoi_hoa

---

## Day 28 — Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kết thúc tour kết chuyển `632`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Kế Toán Chuỗi Nhà Hàng – F&B: Sơ Chế Thực Phẩm Tươi Sống, Định Lượng Món (`Recipe BOM`), Hao Hụt Bếp & Thanh Toán Qua App Giao Đồ Ăn): Thiết lập giá thành từng món ăn từ kho nguyên liệu tươi sang bếp trung tâm `154`, theo dõi hao hụt c; Day 25 (Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm): Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho ; Day 26 (Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản): Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất; Day 27 (Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa): Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025` (Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` để tính giá thành từn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản một tour du lịch inbound kèm hóa đơn chi hộ và doanh thu dịch vụ lữ hành
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản một tour du lịch inbound kèm hóa đơn chi hộ và doanh thu dịch vụ lữ hành; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kết thúc tour kết chuyển `632`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản một tour du lịch inbound kèm hóa đơn chi hộ và doanh thu dịch vụ lữ hành
- Sản phẩm đầu ra tự kiểm chứng: Định khoản một tour du lịch inbound kèm hóa đơn chi hộ và doanh thu dịch vụ lữ hành

**Tags:** #acc07_cost_accounting_and_special_sectors #day28 #ke_toan_du_lich_khach_san #tap_hop_tour_154

---

## Day 29 — Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` để tính giá thành từng tấn sản phẩm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Kế Toán Công Ty Phần Mềm, Game & `SaaS`: Phân Biệt Lương Dev Bảo Trì (`632`) vs Phát Triển Phần Mềm Nội Bộ Đủ Điều Kiện Vốn Hóa `213` & Ưu Đãi Thuế Phần Mềm): Xử lý ghi nhận doanh thu thuê bao năm `3387`, chi phí API/Cloud `632`, bản quyền chia doanh thu kho ; Day 26 (Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản): Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất; Day 27 (Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa): Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi; Day 28 (Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm): Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Kế Toán Ngành Logistics & Giao Nhận Vận Tải Quốc Tế: Phân Biệt Khoản Thu Hộ – Chi Hộ Hãng Tàu (`3388`) Với Doanh Thu Cước Thực Hưởng (`511`) (Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật, tránh thổi phồng doanh t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập hạch toán 1 vụ thu hoạch cà phê/tôm nuôi gắn khấu hao `TK 215` theo TT 99/2025
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập hạch toán 1 vụ thu hoạch cà phê/tôm nuôi gắn khấu hao `TK 215` theo TT 99/2025; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 1
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` để tính giá thành từng tấn sản phẩm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập hạch toán 1 vụ thu hoạch cà phê/tôm nuôi gắn khấu hao `TK 215` theo TT 99/2025
- Sản phẩm đầu ra tự kiểm chứng: Bài tập hạch toán 1 vụ thu hoạch cà phê/tôm nuôi gắn khấu hao `TK 215` theo TT 99/2025

**Tags:** #acc07_cost_accounting_and_special_sectors #day29 #ke_toan_nong_nghiep_tt99 #gia_thanh_vu_mua_215

---

## Day 30 — Kế Toán Ngành Logistics & Giao Nhận Vận Tải Quốc Tế: Phân Biệt Khoản Thu Hộ – Chi Hộ Hãng Tàu (`3388`) Với Doanh Thu Cước Thực Hưởng (`511`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật, tránh thổi phồng doanh thu ảo từ chi hộ cảng biển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Phân tích & Thực hành Kế Toán Chủ Đầu Tư Bất Động Sản: Tập Hợp Chi Phí Dự Án `154`, Tiền Thu Cọc Theo Tiến Độ & Chỉ Được Ghi `511` Khi Bàn Giao Bất Động Sản): Phân biệt tuyệt đối tiền thu theo tiến độ dự án hình thành trong tương lai (`Nợ 112 / Có 131` + xuất; Day 27 (Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa): Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi; Day 28 (Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm): Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kế; Day 29 (Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025`): Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Hạch Toán Giữa Trụ Sở Chính & Chi Nhánh Hạch Toán Phụ Thuộc vs Hạch Toán Độc Lập (`TK 136` Phải Thu Nội Bộ & `TK 336` Phải Trả Nội Bộ Theo `TT 99/2025`) (Ghi nhận điều chuyển vốn kinh doanh (`1361/3361`), luân chuyển hàng nội bộ (chọn xuất hóa đơn GTGT hay phiếu điều chuyển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản lô hàng giao nhận đường biển có cả phí thu hộ hãng tàu lẫn phí dịch vụ hải quan riêng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản lô hàng giao nhận đường biển có cả phí thu hộ hãng tàu lẫn phí dịch vụ hải quan riêng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Ngành Logistics & Giao Nhận Vận Tải Quốc Tế: Phân Biệt Khoản Thu Hộ – Chi Hộ Hãng Tàu (`3388`) Với Doanh Thu Cước Thực Hưởng (`511`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật, tránh thổi phồng doanh thu ảo từ chi hộ cảng biển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản lô hàng giao nhận đường biển có cả phí thu hộ hãng tàu lẫn phí dịch vụ hải quan riêng
- Sản phẩm đầu ra tự kiểm chứng: Định khoản lô hàng giao nhận đường biển có cả phí thu hộ hãng tàu lẫn phí dịch vụ hải quan riêng

**Tags:** #acc07_cost_accounting_and_special_sectors #day30 #ke_toan_logistics #thu_ho_chi_ho_3388

---

## Day 31 — Hạch Toán Giữa Trụ Sở Chính & Chi Nhánh Hạch Toán Phụ Thuộc vs Hạch Toán Độc Lập (`TK 136` Phải Thu Nội Bộ & `TK 336` Phải Trả Nội Bộ Theo `TT 99/2025`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi nhận điều chuyển vốn kinh doanh (`1361/3361`), luân chuyển hàng nội bộ (chọn xuất hóa đơn GTGT hay phiếu điều chuyển kiêm vận chuyển) và loại trừ công nợ nội bộ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Đặc Thù Kế Toán Ngành Giáo Dục Tư Thục & Phòng Khám/Bệnh Viện: Doanh Thu Học Phí Thu Trước (`3387`), Vật Tư Tiêu Hao Y Tế & Thuế TNDN Xã Hội Hóa): Phân tách rõ vật tư tính thẳng vào gói khám (`632/152`), miễn/giảm thuế GTGT y tế giáo dục và ưu đãi; Day 28 (Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm): Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kế; Day 29 (Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025`): Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` đ; Day 30 (Kế Toán Ngành Logistics & Giao Nhận Vận Tải Quốc Tế: Phân Biệt Khoản Thu Hộ – Chi Hộ Hãng Tàu (`3388`) Với Doanh Thu Cước Thực Hưởng (`511`)): Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật, trán
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: 6 Bẫy Ngành Đặc Thù Hay Bị Truy Thu Nhất: Xây Lắp Xuất Hóa Đơn Chậm Sau Nghiệm Thu, Shop TMĐT Khai Thiếu Doanh Thu Gốc Trước Trừ Phí Sàn (Nhắc lại nguyên tắc doanh thu tính thuế TMĐT phải theo giá trị hàng hóa trước khi sàn cấn trừ phí dịch vụ và hoa hồng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản giao dịch cấp vốn và điều chuyển hàng hóa giữa Tổng công ty và 2 chi nhánh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản giao dịch cấp vốn và điều chuyển hàng hóa giữa Tổng công ty và 2 chi nhánh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi nhận điều chuyển vốn kinh doanh (`1361/3361`), luân chuyển hàng nội bộ (chọn xuất hóa đơn G
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hạch Toán Giữa Trụ Sở Chính & Chi Nhánh Hạch Toán Phụ Thuộc vs Hạch Toán Độc Lập (`TK 136` Phải Thu Nội Bộ & `TK 336` Phải Trả Nội Bộ Theo `TT 99/2025`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhận điều chuyển vốn kinh doanh (`1361/3361`), luân chuyển hàng nội bộ (chọn xuất hóa đơn GTGT hay phiếu điều chuyển kiêm vận chuyển) và loại trừ công nợ nội bộ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản giao dịch cấp vốn và điều chuyển hàng hóa giữa Tổng công ty và 2 chi nhánh
- Sản phẩm đầu ra tự kiểm chứng: Định khoản giao dịch cấp vốn và điều chuyển hàng hóa giữa Tổng công ty và 2 chi nhánh

**Tags:** #acc07_cost_accounting_and_special_sectors #day31 #hach_toan_phu_thuoc_136_336 #chi_nhanh_noi_bo

---

## Day 32 — 6 Bẫy Ngành Đặc Thù Hay Bị Truy Thu Nhất: Xây Lắp Xuất Hóa Đơn Chậm Sau Nghiệm Thu, Shop TMĐT Khai Thiếu Doanh Thu Gốc Trước Trừ Phí Sàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhắc lại nguyên tắc doanh thu tính thuế TMĐT phải theo giá trị hàng hóa trước khi sàn cấn trừ phí dịch vụ và hoa hồng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Kế Toán Ngành Du Lịch Lữ Hành (`Tour Trọn Gói`) & Khách Sạn: Tách Doanh Thu Tour Nội Địa/Quốc Tế & Thuê Phòng Theo Đêm): Tập hợp chi phí vé máy bay, khách sạn, hướng dẫn viên theo từng Mã Đoàn Tour trên `154` trước khi kế; Day 29 (Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025`): Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` đ; Day 30 (Kế Toán Ngành Logistics & Giao Nhận Vận Tải Quốc Tế: Phân Biệt Khoản Thu Hộ – Chi Hộ Hãng Tàu (`3388`) Với Doanh Thu Cước Thực Hưởng (`511`)): Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật, trán; Day 31 (Hạch Toán Giữa Trụ Sở Chính & Chi Nhánh Hạch Toán Phụ Thuộc vs Hạch Toán Độc Lập (`TK 136` Phải Thu Nội Bộ & `TK 336` Phải Trả Nội Bộ Theo `TT 99/2025`)): Ghi nhận điều chuyển vốn kinh doanh (`1361/3361`), luân chuyển hàng nội bộ (chọn xuất hóa đơn GTGT h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Ôn Tập Tổng Hợp Khóa 7: Giá Thành Sản Xuất `621–622–627 → 154` & Kế Toán 5 Ngành Đặc Thù (Liên kết kỹ thuật tính giá thành công nghiệp với hạch toán thực chiến xây lắp, XNK, TMĐT, F&B và phần mềm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist kiểm toán chéo ngành xây lắp, XNK và TMĐT trước mùa quyết toán 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist kiểm toán chéo ngành xây lắp, XNK và TMĐT trước mùa quyết toán 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhắc lại nguyên tắc doanh thu tính thuế TMĐT phải theo giá trị hàng hóa trước khi sàn cấn trừ p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 6 Bẫy Ngành Đặc Thù Hay Bị Truy Thu Nhất: Xây Lắp Xuất Hóa Đơn Chậm Sau Nghiệm Thu, Shop TMĐT Khai Thiếu Doanh Thu Gốc Trước Trừ Phí Sàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhắc lại nguyên tắc doanh thu tính thuế TMĐT phải theo giá trị hàng hóa trước khi sàn cấn trừ phí dịch vụ và hoa hồng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist kiểm toán chéo ngành xây lắp, XNK và TMĐT trước mùa quyết toán 2026
- Sản phẩm đầu ra tự kiểm chứng: Checklist kiểm toán chéo ngành xây lắp, XNK và TMĐT trước mùa quyết toán 2026

**Tags:** #acc07_cost_accounting_and_special_sectors #day32 #bay_ke_toan_nganh_dac_thu #xuat_hoa_don_xay_lap

---

## Day 33 — Ôn Tập Tổng Hợp Khóa 7: Giá Thành Sản Xuất `621–622–627 → 154` & Kế Toán 5 Ngành Đặc Thù
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Kế toán Xây lắp (VAS 15 / 337), Xuất nhập khẩu (Incoterms, Hải quan, TTĐB), TMĐT (Sàn/Voucher/Hoàn), F&B (BOM bếp) & Phần mềm/SaaS | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Liên kết kỹ thuật tính giá thành công nghiệp với hạch toán thực chiến xây lắp, XNK, TMĐT, F&B và phần mềm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Kế Toán Doanh Nghiệp Nông Lâm Thủy Sản Kết Hợp `TK 215` (Vườn Cây/Đàn Giống) & `TK 154` (Vụ Mùa Thu Hoạch Ngắn Ngày) Theo `TT 99/2025`): Tách bạch chi phí chăm sóc vườn cây thời kỳ kinh doanh thu hoạch hàng năm sang `621/622/627 → 154` đ; Day 30 (Kế Toán Ngành Logistics & Giao Nhận Vận Tải Quốc Tế: Phân Biệt Khoản Thu Hộ – Chi Hộ Hãng Tàu (`3388`) Với Doanh Thu Cước Thực Hưởng (`511`)): Chỉ ghi doanh thu trên phần dịch vụ công ty cung cấp hoặc chênh lệch cước giao nhận hưởng thật, trán; Day 31 (Hạch Toán Giữa Trụ Sở Chính & Chi Nhánh Hạch Toán Phụ Thuộc vs Hạch Toán Độc Lập (`TK 136` Phải Thu Nội Bộ & `TK 336` Phải Trả Nội Bộ Theo `TT 99/2025`)): Ghi nhận điều chuyển vốn kinh doanh (`1361/3361`), luân chuyển hàng nội bộ (chọn xuất hóa đơn GTGT h; Day 32 (6 Bẫy Ngành Đặc Thù Hay Bị Truy Thu Nhất: Xây Lắp Xuất Hóa Đơn Chậm Sau Nghiệm Thu, Shop TMĐT Khai Thiếu Doanh Thu Gốc Trước Trừ Phí Sàn): Nhắc lại nguyên tắc doanh thu tính thuế TMĐT phải theo giá trị hàng hóa trước khi sàn cấn trừ phí dị
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 12 câu hỏi tình huống chọn phương pháp giá thành và xử lý chứng từ đặc thù
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 12 câu hỏi tình huống chọn phương pháp giá thành và xử lý chứng từ đặc thù; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Liên kết kỹ thuật tính giá thành công nghiệp với hạch toán thực chiến xây lắp, XNK, TMĐT, F&B v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tổng Hợp Khóa 7: Giá Thành Sản Xuất `621–622–627 → 154` & Kế Toán 5 Ngành Đặc Thù
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Liên kết kỹ thuật tính giá thành công nghiệp với hạch toán thực chiến xây lắp, XNK, TMĐT, F&B và phần mềm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 12 câu hỏi tình huống chọn phương pháp giá thành và xử lý chứng từ đặc thù
- Sản phẩm đầu ra tự kiểm chứng: Bộ 12 câu hỏi tình huống chọn phương pháp giá thành và xử lý chứng từ đặc thù

**Tags:** #acc07_cost_accounting_and_special_sectors #day33 #review #tong_on_gia_thanh_chuyen_nganh

---

## Day 34 — Capstone K07 (1/13): Tập Hợp Toàn Bộ Chi Phí `621, 622, 627` Trong Tháng & Tách Định Phí SXC Không Hết Công Suất Chuẩn `VAS 02`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa sang `632`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`) (Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tập hợp chi phí sản xuất tháng và bút toán tách `627` vượt công suất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tập hợp chi phí sản xuất tháng và bút toán tách `627` vượt công suất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (1/13): Tập Hợp Toàn Bộ Chi Phí `621, 622, 627` Trong Tháng & Tách Định Phí SXC Không Hết Công Suất Chuẩn `VAS 02`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa sang `632`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tập hợp chi phí sản xuất tháng và bút toán tách `627` vượt công suất
- Sản phẩm đầu ra tự kiểm chứng: Bảng tập hợp chi phí sản xuất tháng và bút toán tách `627` vượt công suất

**Tags:** #acc07_cost_accounting_and_special_sectors #day34 #capstone #acc07_cap1_tap_hop_621_627

---

## Day 35 — Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Capstone K07 (1/13): Tập Hợp Toàn Bộ Chi Phí `621, 622, 627` Trong Tháng & Tách Định Phí SXC Không Hết Công Suất Chuẩn `VAS 02`): Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa sang `
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`) (Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính dở dang `154` theo EUP kèm chi tiết từng khoản mục chi phí
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính dở dang `154` theo EUP kèm chi tiết từng khoản mục chi phí; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính dở dang `154` theo EUP kèm chi tiết từng khoản mục chi phí
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính dở dang `154` theo EUP kèm chi tiết từng khoản mục chi phí

**Tags:** #acc07_cost_accounting_and_special_sectors #day35 #capstone #acc07_cap2_eup_do_dang

---

## Day 36 — Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Capstone K07 (1/13): Tập Hợp Toàn Bộ Chi Phí `621, 622, 627` Trong Tháng & Tách Định Phí SXC Không Hết Công Suất Chuẩn `VAS 02`): Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa sang `; Day 35 (Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`)): Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự (Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** 2 Thẻ tính giá thành hoàn chỉnh kèm bút toán nhập kho thành phẩm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: 2 Thẻ tính giá thành hoàn chỉnh kèm bút toán nhập kho thành phẩm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: 2 Thẻ tính giá thành hoàn chỉnh kèm bút toán nhập kho thành phẩm
- Sản phẩm đầu ra tự kiểm chứng: 2 Thẻ tính giá thành hoàn chỉnh kèm bút toán nhập kho thành phẩm

**Tags:** #acc07_cost_accounting_and_special_sectors #day36 #capstone #acc07_cap3_the_gia_thanh

---

## Day 37 — Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Capstone K07 (1/13): Tập Hợp Toàn Bộ Chi Phí `621, 622, 627` Trong Tháng & Tách Định Phí SXC Không Hết Công Suất Chuẩn `VAS 02`): Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa sang `; Day 35 (Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`)): Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang; Day 36 (Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`)): Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM (Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đốc xưởng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính giá thành 2 công đoạn nối tiếp chuẩn xác từng đồng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính giá thành 2 công đoạn nối tiếp chuẩn xác từng đồng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính giá thành 2 công đoạn nối tiếp chuẩn xác từng đồng
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính giá thành 2 công đoạn nối tiếp chuẩn xác từng đồng

**Tags:** #acc07_cost_accounting_and_special_sectors #day37 #capstone #acc07_cap4_phan_buoc_2_px

---

## Day 38 — Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đốc xưởng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Capstone K07 (1/13): Tập Hợp Toàn Bộ Chi Phí `621, 622, 627` Trong Tháng & Tách Định Phí SXC Không Hết Công Suất Chuẩn `VAS 02`): Xử lý phiếu xuất NVL thừa nhập lại, lương sản phẩm tổ may/cơ khí và phần công suất dư 20% đưa sang `; Day 35 (Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`)): Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang; Day 36 (Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`)): Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`; Day 37 (Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự): Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ (Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bút toán gia công ngoài và báo cáo sai lệch BOM kỹ thuật
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bút toán gia công ngoài và báo cáo sai lệch BOM kỹ thuật; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho G
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đốc xưởng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bút toán gia công ngoài và báo cáo sai lệch BOM kỹ thuật
- Sản phẩm đầu ra tự kiểm chứng: Bộ bút toán gia công ngoài và báo cáo sai lệch BOM kỹ thuật

**Tags:** #acc07_cost_accounting_and_special_sectors #day38 #capstone #acc07_cap5_gia_cong_bom

---

## Day 39 — Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Capstone K07 (2/13): Tính Giá Trị Sản Phẩm Dở Dang Cuối Kỳ `154` Theo Phương Pháp Sản Lượng Tương Đương (`EUP`)): Quy đổi riêng mức độ hoàn thành NVL (100%) và chi phí chế biến (55%) cho 400 sản phẩm dở dang; Day 36 (Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`)): Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`; Day 37 (Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự): Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng; Day 38 (Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM): Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312` (Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế kho bạc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Nhật ký hạch toán công trình xây dựng dân dụng 2 quý kèm trích bảo hành `352`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Nhật ký hạch toán công trình xây dựng dân dụng 2 quý kèm trích bảo hành `352`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Nhật ký hạch toán công trình xây dựng dân dụng 2 quý kèm trích bảo hành `352`
- Sản phẩm đầu ra tự kiểm chứng: Nhật ký hạch toán công trình xây dựng dân dụng 2 quý kèm trích bảo hành `352`

**Tags:** #acc07_cost_accounting_and_special_sectors #day39 #capstone #acc07_cap6_xay_lap_337

---

## Day 40 — Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế kho bạc
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Capstone K07 (3/13): Lập Thẻ Tính Giá Thành Theo Hệ Số Cho Dòng Sản Phẩm Đa Cỡ (`A, B, C`) & Theo Đơn Đặt Hàng Riêng (`Job #09`)): Xử lý sản phẩm phụ/phế liệu thu hồi giảm giá thành và nhập kho thành phẩm `Nợ 155 / Có 154`; Day 37 (Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự): Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng; Day 38 (Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM): Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đ; Day 39 (Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ): Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá (Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính giá nhập khẩu và bộ bút toán hải quan – kho – ngân hàng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính giá nhập khẩu và bộ bút toán hải quan – kho – ngân hàng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế kho bạc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính giá nhập khẩu và bộ bút toán hải quan – kho – ngân hàng
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính giá nhập khẩu và bộ bút toán hải quan – kho – ngân hàng

**Tags:** #acc07_cost_accounting_and_special_sectors #day40 #capstone #acc07_cap7_nhap_khau_33312

---

## Day 41 — Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Capstone K07 (4/13): Tính Giá Thành Phân Bước 2 Phân Xưởng Nối Tiếp (Phân Xưởng Sơ Chế → Phân Xưởng Hoàn Thiện) Theo Cách Kết Chuyển Tuần Tự): Tính giá bán thành phẩm chuyển bước 1 sang bước 2 và giá thành thành phẩm cuối cùng; Day 38 (Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM): Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đ; Day 39 (Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ): Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`; Day 40 (Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312`): Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn (Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận về ngân hàng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chứng từ và định khoản lô xuất khẩu `CIF` hoàn chỉnh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chứng từ và định khoản lô xuất khẩu `CIF` hoàn chỉnh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chứng từ và định khoản lô xuất khẩu `CIF` hoàn chỉnh
- Sản phẩm đầu ra tự kiểm chứng: Bộ chứng từ và định khoản lô xuất khẩu `CIF` hoàn chỉnh

**Tags:** #acc07_cost_accounting_and_special_sectors #day41 #capstone #acc07_cap8_xuat_khau_cif

---

## Day 42 — Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận về ngân hàng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Capstone K07 (5/13): Hạch Toán Lô Hàng Đem Gia Công Ngoài & Phân Tích Chênh Lệch Thực Tế vs Định Mức BOM): Theo dõi xuất vật tư gửi gia công, nhận hóa đơn phí gia công và lập báo cáo vượt định mức cho Giám đ; Day 39 (Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ): Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`; Day 40 (Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312`): Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế ; Day 41 (Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá): Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Capstone K07 (10/13): Dựng Định Mức Nguyên Liệu (`Recipe BOM`) & Giá Thành Bếp Nhà Hàng Cho 5 Món Chủ Lực + Hạch Toán Doanh Thu App Giao Đồ (Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `641`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng chuyển đổi sao kê sàn TMĐT thành chứng từ hạch toán chuẩn thuế 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng chuyển đổi sao kê sàn TMĐT thành chứng từ hạch toán chuẩn thuế 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận về ngân hàng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng chuyển đổi sao kê sàn TMĐT thành chứng từ hạch toán chuẩn thuế 2026
- Sản phẩm đầu ra tự kiểm chứng: Bảng chuyển đổi sao kê sàn TMĐT thành chứng từ hạch toán chuẩn thuế 2026

**Tags:** #acc07_cost_accounting_and_special_sectors #day42 #capstone #acc07_cap9_hach_toan_tmdt

---

## Day 43 — Capstone K07 (10/13): Dựng Định Mức Nguyên Liệu (`Recipe BOM`) & Giá Thành Bếp Nhà Hàng Cho 5 Món Chủ Lực + Hạch Toán Doanh Thu App Giao Đồ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `641`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Capstone K07 (6/13): Hạch Toán Công Trình Xây Lắp Giai Đoạn 1–2 Qua `TK 337` (`VAS 15`), Giữ Lại 5% Bảo Hành & Xuất Hóa Đơn Tiến Độ): Phân biệt phần doanh thu đã nghiệm thu trên `511` với tiền ứng trước của chủ đầu tư trên `337`; Day 40 (Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312`): Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế ; Day 41 (Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá): Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641; Day 42 (Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn): Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Capstone K07 (11/13): Hạch Toán Công Ty Phần Mềm Có Doanh Thu Gói Thuê Bao 12 Tháng (`3387`), Chi Phí Cloud API & Vốn Hóa Sản Phẩm Lõi (`213`) (Xác định giai đoạn nghiên cứu (`chi phí 642`) vs giai đoạn phát triển đủ chuẩn vốn hóa (`213`) và tách lãi ưu đãi thuế p)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính cost % từng món F&B và định khoản kỳ vận hành tháng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính cost % từng món F&B và định khoản kỳ vận hành tháng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `64
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (10/13): Dựng Định Mức Nguyên Liệu (`Recipe BOM`) & Giá Thành Bếp Nhà Hàng Cho 5 Món Chủ Lực + Hạch Toán Doanh Thu App Giao Đồ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `641`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính cost % từng món F&B và định khoản kỳ vận hành tháng
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính cost % từng món F&B và định khoản kỳ vận hành tháng

**Tags:** #acc07_cost_accounting_and_special_sectors #day43 #capstone #acc07_cap10_fnb_bom

---

## Day 44 — Capstone K07 (11/13): Hạch Toán Công Ty Phần Mềm Có Doanh Thu Gói Thuê Bao 12 Tháng (`3387`), Chi Phí Cloud API & Vốn Hóa Sản Phẩm Lõi (`213`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định giai đoạn nghiên cứu (`chi phí 642`) vs giai đoạn phát triển đủ chuẩn vốn hóa (`213`) và tách lãi ưu đãi thuế phần mềm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Capstone K07 (7/13): Hạch Toán Trọn Lô Hàng Nhập Khẩu Nguyên Liệu Trị Giá 30.000 USD Có Thuế Nhập Khẩu `8%`, Thuế TTĐB & GTGT Hàng Nhập `33312`): Tính giá nhập kho chính xác gồm thuế không hoàn lại, định khoản thanh toán L/C ngoại tệ và nộp thuế ; Day 41 (Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá): Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641; Day 42 (Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn): Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận ; Day 43 (Capstone K07 (10/13): Dựng Định Mức Nguyên Liệu (`Recipe BOM`) & Giá Thành Bếp Nhà Hàng Cho 5 Món Chủ Lực + Hạch Toán Doanh Thu App Giao Đồ): Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `641`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Capstone K07 (12/13): Xử Lý Kế Toán Thu Hộ – Chi Hộ Cảng Biển (`3388`) Cho Đơn Vị Logistics & Phân Tách Hóa Đơn Cho Chủ Hàng (Ngăn chặn việc ghi nhầm tiền cước hãng tàu thu hộ thành doanh thu của chính doanh nghiệp làm phình thuế môn/chỉ tiêu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ định khoản phần mềm SaaS và bảng phân bổ doanh thu `3387`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ định khoản phần mềm SaaS và bảng phân bổ doanh thu `3387`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định giai đoạn nghiên cứu (`chi phí 642`) vs giai đoạn phát triển đủ chuẩn vốn hóa (`213`)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (11/13): Hạch Toán Công Ty Phần Mềm Có Doanh Thu Gói Thuê Bao 12 Tháng (`3387`), Chi Phí Cloud API & Vốn Hóa Sản Phẩm Lõi (`213`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định giai đoạn nghiên cứu (`chi phí 642`) vs giai đoạn phát triển đủ chuẩn vốn hóa (`213`) và tách lãi ưu đãi thuế phần mềm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ định khoản phần mềm SaaS và bảng phân bổ doanh thu `3387`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ định khoản phần mềm SaaS và bảng phân bổ doanh thu `3387`

**Tags:** #acc07_cost_accounting_and_special_sectors #day44 #capstone #acc07_cap11_phan_mem_saas

---

## Day 45 — Capstone K07 (12/13): Xử Lý Kế Toán Thu Hộ – Chi Hộ Cảng Biển (`3388`) Cho Đơn Vị Logistics & Phân Tách Hóa Đơn Cho Chủ Hàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn chặn việc ghi nhầm tiền cước hãng tàu thu hộ thành doanh thu của chính doanh nghiệp làm phình thuế môn/chỉ tiêu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone K07 (8/13): Hạch Toán Lô Xuất Khẩu Thành Phẩm `CIF` Trị Giá 45.000 USD Kèm Phí Bảo Hiểm – Vận Tải Quốc Tế & Đánh Giá Tỷ Giá): Ghi nhận doanh thu `511` theo tỷ giá giao dịch thực tế `TT 99/2025` và chi phí bán hàng quốc tế `641; Day 42 (Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn): Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận ; Day 43 (Capstone K07 (10/13): Dựng Định Mức Nguyên Liệu (`Recipe BOM`) & Giá Thành Bếp Nhà Hàng Cho 5 Món Chủ Lực + Hạch Toán Doanh Thu App Giao Đồ): Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `641`; Day 44 (Capstone K07 (11/13): Hạch Toán Công Ty Phần Mềm Có Doanh Thu Gói Thuê Bao 12 Tháng (`3387`), Chi Phí Cloud API & Vốn Hóa Sản Phẩm Lõi (`213`)): Xác định giai đoạn nghiên cứu (`chi phí 642`) vs giai đoạn phát triển đủ chuẩn vốn hóa (`213`) và tá
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Capstone K07 (13/13): Nghiệm Thu Hồ Sơ Giá Thành Sản Xuất & 5 Ngành Đặc Thù Sẵn Sàng Sang Kế Toán Quản Trị (K08) (Tổng kiểm tra tính nhất quán giữa kho `152–154–155` với giá vốn `632` các ngành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ định khoản thu hộ/chi hộ vs doanh thu dịch vụ giao nhận
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ định khoản thu hộ/chi hộ vs doanh thu dịch vụ giao nhận; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn chặn việc ghi nhầm tiền cước hãng tàu thu hộ thành doanh thu của chính doanh nghiệp làm ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (12/13): Xử Lý Kế Toán Thu Hộ – Chi Hộ Cảng Biển (`3388`) Cho Đơn Vị Logistics & Phân Tách Hóa Đơn Cho Chủ Hàng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn việc ghi nhầm tiền cước hãng tàu thu hộ thành doanh thu của chính doanh nghiệp làm phình thuế môn/chỉ tiêu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ định khoản thu hộ/chi hộ vs doanh thu dịch vụ giao nhận
- Sản phẩm đầu ra tự kiểm chứng: Bộ định khoản thu hộ/chi hộ vs doanh thu dịch vụ giao nhận

**Tags:** #acc07_cost_accounting_and_special_sectors #day45 #capstone #acc07_cap12_logistics_3388

---

## Day 46 — Capstone K07 (13/13): Nghiệm Thu Hồ Sơ Giá Thành Sản Xuất & 5 Ngành Đặc Thù Sẵn Sàng Sang Kế Toán Quản Trị (K08)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 7: Kế Toán Giá Thành Sản Xuất (`621–622–627 → 154`) & Kế Toán Chuyên Ngành (Xây Lắp, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm) | Chương: Chương 2: Kế Toán Chuyên Ngành Đặc Thù (Xây Lắp `VAS 15`, Xuất Nhập Khẩu, TMĐT, F&B, Phần Mềm/SaaS) & Capstone | Unit: Capstone Khóa 7: Tính trọn giá thành nhà máy đa phân xưởng & Hạch toán hồ sơ Xây lắp, XNK, TMĐT | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng kiểm tra tính nhất quán giữa kho `152–154–155` với giá vốn `632` các ngành
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone K07 (9/13): Định Khoản Bảng Sao Kê Đối Soát Sàn TMĐT Có Voucher Sàn, Voucher Shop, Phí Hoa Hồng & Hàng Hoàn): Khớp 100% giữa doanh thu ghi nhận `511`, phí dịch vụ sàn `641`, `521` hàng trả và số tiền thực nhận ; Day 43 (Capstone K07 (10/13): Dựng Định Mức Nguyên Liệu (`Recipe BOM`) & Giá Thành Bếp Nhà Hàng Cho 5 Món Chủ Lực + Hạch Toán Doanh Thu App Giao Đồ): Kiểm soát hao hụt sơ chế thịt/hải sản và ghi nhận tách bạch phí hoa hồng app giao đồ ăn vào `641`; Day 44 (Capstone K07 (11/13): Hạch Toán Công Ty Phần Mềm Có Doanh Thu Gói Thuê Bao 12 Tháng (`3387`), Chi Phí Cloud API & Vốn Hóa Sản Phẩm Lõi (`213`)): Xác định giai đoạn nghiên cứu (`chi phí 642`) vs giai đoạn phát triển đủ chuẩn vốn hóa (`213`) và tá; Day 45 (Capstone K07 (12/13): Xử Lý Kế Toán Thu Hộ – Chi Hộ Cảng Biển (`3388`) Cho Đơn Vị Logistics & Phân Tách Hóa Đơn Cho Chủ Hàng): Ngăn chặn việc ghi nhầm tiền cước hãng tàu thu hộ thành doanh thu của chính doanh nghiệp làm phình t
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo nghiệm thu Giá thành & Chuyên ngành Đặc thù Khóa 7
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo nghiệm thu Giá thành & Chuyên ngành Đặc thù Khóa 7; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng kiểm tra tính nhất quán giữa kho `152–154–155` với giá vốn `632` các ngành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K07 (13/13): Nghiệm Thu Hồ Sơ Giá Thành Sản Xuất & 5 Ngành Đặc Thù Sẵn Sàng Sang Kế Toán Quản Trị (K08)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng kiểm tra tính nhất quán giữa kho `152–154–155` với giá vốn `632` các ngành
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo nghiệm thu Giá thành & Chuyên ngành Đặc thù Khóa 7
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo nghiệm thu Giá thành & Chuyên ngành Đặc thù Khóa 7

**Tags:** #acc07_cost_accounting_and_special_sectors #day46 #capstone #acc07_cap13_nghiem_thu_cost

---
