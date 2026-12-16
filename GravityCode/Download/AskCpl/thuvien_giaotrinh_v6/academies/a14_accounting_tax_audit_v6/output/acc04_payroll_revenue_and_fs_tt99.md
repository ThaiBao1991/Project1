# Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC`

> **Mã khóa:** `acc04_payroll_revenue_and_fs_tt99` · **Tổng số ngày:** 40 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** acc03_fixed_biological_investments_equity
> **Mục tiêu:** Hoàn thiện trụ cột cuối cùng của kế toán tài chính: từ bảng chấm công – tính lương – bảo hiểm đến kỹ thuật lập thành thạo cả 4 Báo cáo tài chính chuẩn Thông tư 99/2025/TT-BTC.

> **Lưu ý môi trường / an toàn:** Nội dung cập nhật theo Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026 thay TT 200/2014), Luật Thuế GTGT 48/2024/QH15, Luật Thuế TNDN 67/2025/QH15 và NĐ 70/2025/NĐ-CP. | Tài liệu phục vụ đào tạo nghiệp vụ kế toán – thuế – kiểm toán; không thay thế văn bản tư vấn pháp lý hoặc ý kiến kiểm toán độc lập chính thức.

# Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ

## Day 1 — Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335) | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, khoản nào miễn thuế TNCN
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN (Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được miễn thuế TNCN theo l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế mẫu Bảng tính lương 10 nhân sự phân tách rõ từng khoản phụ cấp hợp lệ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế mẫu Bảng tính lương 10 nhân sự phân tách rõ từng khoản phụ cấp hợp lệ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, khoản nào miễn thuế TNCN
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế mẫu Bảng tính lương 10 nhân sự phân tách rõ từng khoản phụ cấp hợp lệ
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế mẫu Bảng tính lương 10 nhân sự phân tách rõ từng khoản phụ cấp hợp lệ

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day1 #cau_truc_bang_luong #gross_vs_net

---

## Day 2 — Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được miễn thuế TNCN theo luật
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`): Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, kho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH 41/2024 Hiệu Lực Từ 01/07/2025 (Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `Nợ 334 / Có 3383, 33)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính lương tăng ca và phần miễn thuế TNCN cho 3 nhân sự sản xuất/văn phòng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính lương tăng ca và phần miễn thuế TNCN cho 3 nhân sự sản xuất/văn phòng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được miễn thuế TNCN theo luật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính lương tăng ca và phần miễn thuế TNCN cho 3 nhân sự sản xuất/văn phòng
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính lương tăng ca và phần miễn thuế TNCN cho 3 nhân sự sản xuất/văn phòng

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day2 #luong_tang_ca #mien_thue_tncn_lam_them

---

## Day 3 — Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH 41/2024 Hiệu Lực Từ 01/07/2025
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `Nợ 334 / Có 3383, 3384, 3386, 3382`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`): Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, kho; Day 2 (Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN): Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Tính & Khấu Trừ Thuế TNCN Tại Nguồn Hàng Tháng/Quý (`TK 3335`): Biểu Lũy Tiến Từng Phần (Giảm Trừ Gia Cảnh Mới Theo Nghị Quyết UBTVQH 2025–2026) vs Khấu Trừ 10% Vãng Lai (Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản thân/người phụ thuộc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính trích bảo hiểm chuẩn 2025–2026 kèm định khoản trọn vẹn kỳ lương
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính trích bảo hiểm chuẩn 2025–2026 kèm định khoản trọn vẹn kỳ lương; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH 41/2024 Hiệu Lực Từ 01/07/2025
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `Nợ 334 / Có 3383, 3384, 3386, 3382`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính trích bảo hiểm chuẩn 2025–2026 kèm định khoản trọn vẹn kỳ lương
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính trích bảo hiểm chuẩn 2025–2026 kèm định khoản trọn vẹn kỳ lương

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day3 #bhxh_luat_41_2024 #tk_334_338

---

## Day 4 — Tính & Khấu Trừ Thuế TNCN Tại Nguồn Hàng Tháng/Quý (`TK 3335`): Biểu Lũy Tiến Từng Phần (Giảm Trừ Gia Cảnh Mới Theo Nghị Quyết UBTVQH 2025–2026) vs Khấu Trừ 10% Vãng Lai
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản thân/người phụ thuộc
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`): Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, kho; Day 2 (Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN): Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được m; Day 3 (Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH 41/2024 Hiệu Lực Từ 01/07/2025): Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Hạch Toán Nghỉ Phép Năm, Thai Sản/Ốm Đau BHXH Chi Trả (`3383`) & Trích Trước Quỹ Lương Tháng 13 (`335`) (Điều kiện để khoản thưởng tháng 13 được tính chi phí TNDN đúng năm (phải quy định rõ trong HĐLĐ hoặc Quy chế thưởng và c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính thuế TNCN 5 hồ sơ nhân viên chính thức và CTV vãng lai kèm bút toán `Nợ 334 / Có 3335`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính thuế TNCN 5 hồ sơ nhân viên chính thức và CTV vãng lai kèm bút toán `Nợ 334 / Có 3335`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tính & Khấu Trừ Thuế TNCN Tại Nguồn Hàng Tháng/Quý (`TK 3335`): Biểu Lũy Tiến Từng Phần (Giảm Trừ Gia Cảnh Mới Theo Nghị Quyết UBTVQH 2025–2026) vs Khấu Trừ 10% Vãng Lai
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản thân/người phụ thuộc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính thuế TNCN 5 hồ sơ nhân viên chính thức và CTV vãng lai kèm bút toán `Nợ 334 / Có 3335`
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính thuế TNCN 5 hồ sơ nhân viên chính thức và CTV vãng lai kèm bút toán `Nợ 334 / Có 3335`

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day4 #khau_tru_tncn_3335 #giam_tru_gia_canh

---

## Day 5 — Hạch Toán Nghỉ Phép Năm, Thai Sản/Ốm Đau BHXH Chi Trả (`3383`) & Trích Trước Quỹ Lương Tháng 13 (`335`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335) | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Điều kiện để khoản thưởng tháng 13 được tính chi phí TNDN đúng năm (phải quy định rõ trong HĐLĐ hoặc Quy chế thưởng và chi trước hạn quyết toán)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`): Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, kho; Day 2 (Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN): Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được m; Day 3 (Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH 41/2024 Hiệu Lực Từ 01/07/2025): Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `; Day 4 (Tính & Khấu Trừ Thuế TNCN Tại Nguồn Hàng Tháng/Quý (`TK 3335`): Biểu Lũy Tiến Từng Phần (Giảm Trừ Gia Cảnh Mới Theo Nghị Quyết UBTVQH 2025–2026) vs Khấu Trừ 10% Vãng Lai): Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản thân/ng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: 5 Bẫy Quỹ Lương Khiến Doanh Nghiệp Bị Loại Hàng Trăm Triệu Khi Thanh Tra Thuế: Thiếu Bảng Chấm Công, Vượt Quá 200–300 Giờ Tăng Ca & Ký CTV Né BHXH (Kiểm soát hồ sơ lao động sạch giữa chấm công – hợp đồng – quy chế tài chính – chứng từ chi lương không dùng tiền mặt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản trích trước thưởng năm và xử lý trợ cấp thai sản qua doanh nghiệp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản trích trước thưởng năm và xử lý trợ cấp thai sản qua doanh nghiệp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Điều kiện để khoản thưởng tháng 13 được tính chi phí TNDN đúng năm (phải quy định rõ trong HĐLĐ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hạch Toán Nghỉ Phép Năm, Thai Sản/Ốm Đau BHXH Chi Trả (`3383`) & Trích Trước Quỹ Lương Tháng 13 (`335`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều kiện để khoản thưởng tháng 13 được tính chi phí TNDN đúng năm (phải quy định rõ trong HĐLĐ hoặc Quy chế thưởng và chi trước hạn quyết toán)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản trích trước thưởng năm và xử lý trợ cấp thai sản qua doanh nghiệp
- Sản phẩm đầu ra tự kiểm chứng: Định khoản trích trước thưởng năm và xử lý trợ cấp thai sản qua doanh nghiệp

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day5 #luong_thang_13 #che_do_thai_san_3383

---

## Day 6 — 5 Bẫy Quỹ Lương Khiến Doanh Nghiệp Bị Loại Hàng Trăm Triệu Khi Thanh Tra Thuế: Thiếu Bảng Chấm Công, Vượt Quá 200–300 Giờ Tăng Ca & Ký CTV Né BHXH
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm soát hồ sơ lao động sạch giữa chấm công – hợp đồng – quy chế tài chính – chứng từ chi lương không dùng tiền mặt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN): Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được m; Day 3 (Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH 41/2024 Hiệu Lực Từ 01/07/2025): Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `; Day 4 (Tính & Khấu Trừ Thuế TNCN Tại Nguồn Hàng Tháng/Quý (`TK 3335`): Biểu Lũy Tiến Từng Phần (Giảm Trừ Gia Cảnh Mới Theo Nghị Quyết UBTVQH 2025–2026) vs Khấu Trừ 10% Vãng Lai): Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản thân/ng; Day 5 (Hạch Toán Nghỉ Phép Năm, Thai Sản/Ốm Đau BHXH Chi Trả (`3383`) & Trích Trước Quỹ Lương Tháng 13 (`335`)): Điều kiện để khoản thưởng tháng 13 được tính chi phí TNDN đúng năm (phải quy định rõ trong HĐLĐ hoặc
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist 8 chốt chặn bảo vệ 100% chi phí tiền lương trước kiểm tra thuế – BHXH 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist 8 chốt chặn bảo vệ 100% chi phí tiền lương trước kiểm tra thuế – BHXH 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm soát hồ sơ lao động sạch giữa chấm công – hợp đồng – quy chế tài chính – chứng từ chi lươn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 5 Bẫy Quỹ Lương Khiến Doanh Nghiệp Bị Loại Hàng Trăm Triệu Khi Thanh Tra Thuế: Thiếu Bảng Chấm Công, Vượt Quá 200–300 Giờ Tăng Ca & Ký CTV Né BHXH
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm soát hồ sơ lao động sạch giữa chấm công – hợp đồng – quy chế tài chính – chứng từ chi lương không dùng tiền mặt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist 8 chốt chặn bảo vệ 100% chi phí tiền lương trước kiểm tra thuế – BHXH 2026
- Sản phẩm đầu ra tự kiểm chứng: Checklist 8 chốt chặn bảo vệ 100% chi phí tiền lương trước kiểm tra thuế – BHXH 2026

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day6 #bay_chi_phi_luong #luat_bhxh_2026

---

## Day 7 — 5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa đơn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng (Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dần `Nợ 3387 / Có 511`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân tích 8 tình huống giao hàng cuối năm xem tình huống nào được ghi `511` năm nay, tình huống nào chuyển năm sau
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân tích 8 tình huống giao hàng cuối năm xem tình huống nào được ghi `511` năm nay, tình huống nào chuyển năm sau; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa đơn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân tích 8 tình huống giao hàng cuối năm xem tình huống nào được ghi `511` năm nay, tình huống nào chuyển năm sau
- Sản phẩm đầu ra tự kiểm chứng: Phân tích 8 tình huống giao hàng cuối năm xem tình huống nào được ghi `511` năm nay, tình huống nào chuyển năm sau

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day7 #ghi_nhan_doanh_thu_vas14 #5_dieu_kien_511

---

## Day 8 — Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dần `Nợ 3387 / Có 511` từng tháng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)): Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`) (Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá trị hợp lý tương đố)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập hạch toán hợp đồng bảo trì 24 tháng thu 240tr + VAT 8% ngay ngày đầu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập hạch toán hợp đồng bảo trì 24 tháng thu 240tr + VAT 8% ngay ngày đầu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dần `Nợ 3387 / Có 511` từng tháng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập hạch toán hợp đồng bảo trì 24 tháng thu 240tr + VAT 8% ngay ngày đầu
- Sản phẩm đầu ra tự kiểm chứng: Bài tập hạch toán hợp đồng bảo trì 24 tháng thu 240tr + VAT 8% ngay ngày đầu

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day8 #doanh_thu_chua_thuc_hien_3387 #phan_bo_511

---

## Day 9 — Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá trị hợp lý tương đối
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)): Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa; Day 8 (Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng): Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dầ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá (Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi nhuận hoạt động thậ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ví dụ phân bổ doanh thu cho đơn bán máy 50tr kèm 12 tháng bảo trì trị giá 6tr
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ví dụ phân bổ doanh thu cho đơn bán máy 50tr kèm 12 tháng bảo trì trị giá 6tr; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai the
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá trị hợp lý tương đối
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ví dụ phân bổ doanh thu cho đơn bán máy 50tr kèm 12 tháng bảo trì trị giá 6tr
- Sản phẩm đầu ra tự kiểm chứng: Ví dụ phân bổ doanh thu cho đơn bán máy 50tr kèm 12 tháng bảo trì trị giá 6tr

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day9 #diem_thuong_khach_hang #hop_dong_da_thanh_phan

---

## Day 10 — Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi nhuận hoạt động thật
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)): Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa; Day 8 (Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng): Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dầ; Day 9 (Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)): Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (TK 8212) (Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cuối năm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định khoản 6 nghiệp vụ `515/635` cuối quý trên phần mềm kế toán
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định khoản 6 nghiệp vụ `515/635` cuối quý trên phần mềm kế toán; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi nhuận hoạt động thật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định khoản 6 nghiệp vụ `515/635` cuối quý trên phần mềm kế toán
- Sản phẩm đầu ra tự kiểm chứng: Định khoản 6 nghiệp vụ `515/635` cuối quý trên phần mềm kế toán

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day10 #doanh_thu_tai_chinh_515 #chi_phi_tai_chinh_635

---

## Day 11 — Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (TK 8212)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cuối năm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)): Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa; Day 8 (Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng): Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dầ; Day 9 (Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)): Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá; Day 10 (Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá): Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Sự Kiện Phát Sinh Sau Ngày Kết Thúc Kỳ Kế Toán Năm (`VAS 23`): Sự Kiện Cần Điều Chỉnh vs Chỉ Cần Thuyết Minh Trước Ngày Phát Hành BCTC (Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → phải điều chỉnh dự phòng `2)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính và định khoản thuế TNDN tạm tính 4 quý và quyết toán chênh lệch cuối năm trên `3334 / 8211`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính và định khoản thuế TNDN tạm tính 4 quý và quyết toán chênh lệch cuối năm trên `3334 / 8211`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `821
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (TK 8212)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cuối năm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính và định khoản thuế TNDN tạm tính 4 quý và quyết toán chênh lệch cuối năm trên `3334 / 8211`
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính và định khoản thuế TNDN tạm tính 4 quý và quyết toán chênh lệch cuối năm trên `3334 / 8211`

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day11 #chi_phi_thue_8211 #tk82112_pillar2_tt99

---

## Day 12 — Sự Kiện Phát Sinh Sau Ngày Kết Thúc Kỳ Kế Toán Năm (`VAS 23`): Sự Kiện Cần Điều Chỉnh vs Chỉ Cần Thuyết Minh Trước Ngày Phát Hành BCTC
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → phải điều chỉnh dự phòng `2293`) vs hỏa hoạn xảy ra tháng 2 (chỉ thuyết minh)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng): Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dầ; Day 9 (Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)): Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá; Day 10 (Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá): Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi; Day 11 (Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (TK 8212)): Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Bẫy Xuất Hóa Đơn Nhưng Ghi Nợ Doanh Thu Sai Kỳ & Rủi Ro Doanh Nghiệp Treo Hàng Chờ Giao Cuối Tháng 12 (Nhận diện chênh lệch hợp lý vs bất thường giữa Bảng kê hóa đơn bán ra và Doanh thu `511` trên KQKD)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân tích 6 sự kiện phát sinh trong tháng 1–3 trước khi ký BCTC năm 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân tích 6 sự kiện phát sinh trong tháng 1–3 trước khi ký BCTC năm 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sự Kiện Phát Sinh Sau Ngày Kết Thúc Kỳ Kế Toán Năm (`VAS 23`): Sự Kiện Cần Điều Chỉnh vs Chỉ Cần Thuyết Minh Trước Ngày Phát Hành BCTC
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → phải điều chỉnh dự phòng `2293`) vs hỏa hoạn xảy ra tháng 2 (chỉ thuyết minh)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân tích 6 sự kiện phát sinh trong tháng 1–3 trước khi ký BCTC năm 2026
- Sản phẩm đầu ra tự kiểm chứng: Phân tích 6 sự kiện phát sinh trong tháng 1–3 trước khi ký BCTC năm 2026

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day12 #su_kien_sau_ngay_khoa_so #vas23_dieu_chinh

---

## Day 13 — Bẫy Xuất Hóa Đơn Nhưng Ghi Nợ Doanh Thu Sai Kỳ & Rủi Ro Doanh Nghiệp Treo Hàng Chờ Giao Cuối Tháng 12
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhận diện chênh lệch hợp lý vs bất thường giữa Bảng kê hóa đơn bán ra và Doanh thu `511` trên KQKD
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)): Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá; Day 10 (Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá): Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi; Day 11 (Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (TK 8212)): Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cu; Day 12 (Sự Kiện Phát Sinh Sau Ngày Kết Thúc Kỳ Kế Toán Năm (`VAS 23`): Sự Kiện Cần Điều Chỉnh vs Chỉ Cần Thuyết Minh Trước Ngày Phát Hành BCTC): Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → phải đi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Ôn Tập Chặng 1 Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Xác Định Thuế TNDN `8211` Chuẩn `TT 99/2025` (Khớp nối toàn bộ số liệu thu–chi, lương–bảo hiểm và doanh thu đa kỳ trước khi lên 4 Báo cáo tài chính)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng giải trình chênh lệch giữa doanh thu khai thuế GTGT và doanh thu kế toán `511` (3 trường hợp chuẩn)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng giải trình chênh lệch giữa doanh thu khai thuế GTGT và doanh thu kế toán `511` (3 trường hợp chuẩn); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhận diện chênh lệch hợp lý vs bất thường giữa Bảng kê hóa đơn bán ra và Doanh thu `511` trên K
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bẫy Xuất Hóa Đơn Nhưng Ghi Nợ Doanh Thu Sai Kỳ & Rủi Ro Doanh Nghiệp Treo Hàng Chờ Giao Cuối Tháng 12
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhận diện chênh lệch hợp lý vs bất thường giữa Bảng kê hóa đơn bán ra và Doanh thu `511` trên KQKD
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng giải trình chênh lệch giữa doanh thu khai thuế GTGT và doanh thu kế toán `511` (3 trường hợp chuẩn)
- Sản phẩm đầu ra tự kiểm chứng: Bảng giải trình chênh lệch giữa doanh thu khai thuế GTGT và doanh thu kế toán `511` (3 trường hợp chuẩn)

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day13 #chenh_lech_doanh_thu_gtgt_511 #giai_trinh_511

---

## Day 14 — Ôn Tập Chặng 1 Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Xác Định Thuế TNDN `8211` Chuẩn `TT 99/2025`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ | Unit: Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khớp nối toàn bộ số liệu thu–chi, lương–bảo hiểm và doanh thu đa kỳ trước khi lên 4 Báo cáo tài chính
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá): Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi; Day 11 (Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (TK 8212)): Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cu; Day 12 (Sự Kiện Phát Sinh Sau Ngày Kết Thúc Kỳ Kế Toán Năm (`VAS 23`): Sự Kiện Cần Điều Chỉnh vs Chỉ Cần Thuyết Minh Trước Ngày Phát Hành BCTC): Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → phải đi; Day 13 (Bẫy Xuất Hóa Đơn Nhưng Ghi Nợ Doanh Thu Sai Kỳ & Rủi Ro Doanh Nghiệp Treo Hàng Chờ Giao Cuối Tháng 12): Nhận diện chênh lệch hợp lý vs bất thường giữa Bảng kê hóa đơn bán ra và Doanh thu `511` trên KQKD
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập chuẩn bị toàn bộ bảng tổng hợp số dư điều chỉnh trước khi lập BCTC năm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập chuẩn bị toàn bộ bảng tổng hợp số dư điều chỉnh trước khi lập BCTC năm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khớp nối toàn bộ số liệu thu–chi, lương–bảo hiểm và doanh thu đa kỳ trước khi lên 4 Báo cáo tài
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Chặng 1 Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Xác Định Thuế TNDN `8211` Chuẩn `TT 99/2025`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khớp nối toàn bộ số liệu thu–chi, lương–bảo hiểm và doanh thu đa kỳ trước khi lên 4 Báo cáo tài chính
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập chuẩn bị toàn bộ bảng tổng hợp số dư điều chỉnh trước khi lập BCTC năm
- Sản phẩm đầu ra tự kiểm chứng: Bài tập chuẩn bị toàn bộ bảng tổng hợp số dư điều chỉnh trước khi lập BCTC năm

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day14 #review #tong_on_luong_doanh_thu

---

# Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone

## Day 15 — Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắn hạn vs Dài hạn theo chu kỳ 12 tháng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332` (Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế `TK 421`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực hành điền mã chỉ tiêu `100 → 270` phần Tài sản từ Bảng Cân đối phát sinh mẫu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực hành điền mã chỉ tiêu `100 → 270` phần Tài sản từ Bảng Cân đối phát sinh mẫu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắn hạn vs Dài hạn theo chu kỳ 12 tháng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thực hành điền mã chỉ tiêu `100 → 270` phần Tài sản từ Bảng Cân đối phát sinh mẫu
- Sản phẩm đầu ra tự kiểm chứng: Thực hành điền mã chỉ tiêu `100 → 270` phần Tài sản từ Bảng Cân đối phát sinh mẫu

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day15 #bao_cao_tinh_hinh_tai_chinh_ts #ma_chi_tieu_tt99

---

## Day 16 — Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế `TK 421`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh): Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`) (Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và Lãi cơ bản/suy giảm )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực hành điền trọn vẹn mã chỉ tiêu `300 → 440` kèm kiểm tra cân bằng tuyệt đối
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực hành điền trọn vẹn mã chỉ tiêu `300 → 440` kèm kiểm tra cân bằng tuyệt đối; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế `TK 421`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thực hành điền trọn vẹn mã chỉ tiêu `300 → 440` kèm kiểm tra cân bằng tuyệt đối
- Sản phẩm đầu ra tự kiểm chứng: Thực hành điền trọn vẹn mã chỉ tiêu `300 → 440` kèm kiểm tra cân bằng tuyệt đối

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day16 #nguon_von_tt99 #tk419_so_am_bctc

---

## Day 17 — Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và Lãi cơ bản/suy giảm trên cổ phiếu cho CTCP
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh): Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắ; Day 16 (Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`): Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112` (Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và khớp `Tiền cuối kỳ = )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lập hoàn chỉnh Báo cáo KQKD năm và đối chiếu đúng số `4212` trên Báo cáo tình hình tài chính
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lập hoàn chỉnh Báo cáo KQKD năm và đối chiếu đúng số `4212` trên Báo cáo tình hình tài chính; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và Lãi cơ bản/suy giảm trên cổ phiếu cho CTCP
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lập hoàn chỉnh Báo cáo KQKD năm và đối chiếu đúng số `4212` trên Báo cáo tình hình tài chính
- Sản phẩm đầu ra tự kiểm chứng: Lập hoàn chỉnh Báo cáo KQKD năm và đối chiếu đúng số `4212` trên Báo cáo tình hình tài chính

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day17 #bao_cao_kqkd_tt99 #tinh_chi_tieu_eps

---

## Day 18 — Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và khớp `Tiền cuối kỳ = Tiền đầu kỳ + Lưu chuyển thuần`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh): Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắ; Day 16 (Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`): Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế ; Day 17 (Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)): Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng (Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lưu động (Phải thu, Tồ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực hành lập Báo cáo LCTT trực tiếp từ 25 dòng sao kê `TK 111/112`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực hành lập Báo cáo LCTT trực tiếp từ 25 dòng sao kê `TK 111/112`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và khớp `Tiền cuối kỳ = Tiền đầu kỳ + Lưu chuyển thuần`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thực hành lập Báo cáo LCTT trực tiếp từ 25 dòng sao kê `TK 111/112`
- Sản phẩm đầu ra tự kiểm chứng: Thực hành lập Báo cáo LCTT trực tiếp từ 25 dòng sao kê `TK 111/112`

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day18 #lctt_truc_tiep #gan_ma_dong_tien

---

## Day 19 — Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lưu động (Phải thu, Tồn kho, Phải trả)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh): Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắ; Day 16 (Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`): Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế ; Day 17 (Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)): Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và ; Day 18 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`): Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc (Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan và cam kết thuê hoạt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập lập Báo cáo LCTT gián tiếp từ BCTC 2 năm liên tiếp cân đúng đến từng đồng số dư tiền `111+112`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập lập Báo cáo LCTT gián tiếp từ BCTC 2 năm liên tiếp cân đúng đến từng đồng số dư tiền `111+112`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lưu động (Phải thu, Tồn kho, Phải trả)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập lập Báo cáo LCTT gián tiếp từ BCTC 2 năm liên tiếp cân đúng đến từng đồng số dư tiền `111+112`
- Sản phẩm đầu ra tự kiểm chứng: Bài tập lập Báo cáo LCTT gián tiếp từ BCTC 2 năm liên tiếp cân đúng đến từng đồng số dư tiền `111+112`

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day19 #lctt_gian_tiep #can_dong_tien_gian_tiep

---

## Day 20 — Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan và cam kết thuê hoạt động
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`): Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế ; Day 17 (Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)): Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và ; Day 18 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`): Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và k; Day 19 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng): Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ (Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Doanh thu/Chi phí và k)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu khung Bản Thuyết minh BCTC 8 phần trọng yếu cho doanh nghiệp thương mại–sản xuất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu khung Bản Thuyết minh BCTC 8 phần trọng yếu cho doanh nghiệp thương mại–sản xuất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan và cam kết thuê hoạt động
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu khung Bản Thuyết minh BCTC 8 phần trọng yếu cho doanh nghiệp thương mại–sản xuất
- Sản phẩm đầu ra tự kiểm chứng: Mẫu khung Bản Thuyết minh BCTC 8 phần trọng yếu cho doanh nghiệp thương mại–sản xuất

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day20 #thuyet_minh_bctc_tt99 #giao_dich_ben_lien_quan

---

## Day 21 — Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Doanh thu/Chi phí và kiểm khớp `417`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)): Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và ; Day 18 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`): Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và k; Day 19 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng): Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lư; Day 20 (Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc): Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước (Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh doanh / Sở Tài chính))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ví dụ chuyển đổi Báo cáo tình hình tài chính từ USD sang VND của doanh nghiệp FDI 2026
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ví dụ chuyển đổi Báo cáo tình hình tài chính từ USD sang VND của doanh nghiệp FDI 2026; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Doanh thu/Chi phí và kiểm khớp `417`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ví dụ chuyển đổi Báo cáo tình hình tài chính từ USD sang VND của doanh nghiệp FDI 2026
- Sản phẩm đầu ra tự kiểm chứng: Ví dụ chuyển đổi Báo cáo tình hình tài chính từ USD sang VND của doanh nghiệp FDI 2026

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day21 #chuyen_doi_bctc_ngoai_te #tk_417_tt99

---

## Day 22 — Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh doanh / Sở Tài chính) và phạt chậm nộp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`): Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và k; Day 19 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng): Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lư; Day 20 (Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc): Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan ; Day 21 (Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ): Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Do
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số (Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết minh 214, Thuế 3334 vớ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lịch công tác quyết toán và nộp BCTC từ 01/01 đến 31/03 hàng năm không trễ hạn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lịch công tác quyết toán và nộp BCTC từ 01/01 đến 31/03 hàng năm không trễ hạn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh doanh / Sở Tài chính) và phạt chậm nộp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lịch công tác quyết toán và nộp BCTC từ 01/01 đến 31/03 hàng năm không trễ hạn
- Sản phẩm đầu ra tự kiểm chứng: Lịch công tác quyết toán và nộp BCTC từ 01/01 đến 31/03 hàng năm không trễ hạn

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day22 #bctc_giua_nien_do_vas27 #han_nop_bctc

---

## Day 23 — Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết minh 214, Thuế 3334 với LCTT
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng): Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lư; Day 20 (Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc): Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan ; Day 21 (Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ): Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Do; Day 22 (Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước): Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: 6 Lỗi Lập Báo Cáo Lưu Chuyển Tiền Tệ Hay Bị Kiểm Toán Chỉnh Sửa: Nhầm Tiền Lãi Gửi Vào Kinh Doanh vs Đầu Tư, Trả Gốc Thuê Tài Chính (Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc vay & cổ tức (HĐ Tài chí)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng Checklist 14 cặp đối chiếu chéo tự kiểm tra BCTC trước khi ký số nộp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng Checklist 14 cặp đối chiếu chéo tự kiểm tra BCTC trước khi ký số nộp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết minh 214, Thuế 3334 với LCTT
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng Checklist 14 cặp đối chiếu chéo tự kiểm tra BCTC trước khi ký số nộp
- Sản phẩm đầu ra tự kiểm chứng: Bảng Checklist 14 cặp đối chiếu chéo tự kiểm tra BCTC trước khi ký số nộp

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day23 #kiem_khop_cheo_bctc #14_diem_kiem_tra

---

## Day 24 — 6 Lỗi Lập Báo Cáo Lưu Chuyển Tiền Tệ Hay Bị Kiểm Toán Chỉnh Sửa: Nhầm Tiền Lãi Gửi Vào Kinh Doanh vs Đầu Tư, Trả Gốc Thuê Tài Chính
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc vay & cổ tức (HĐ Tài chính)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc): Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan ; Day 21 (Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ): Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Do; Day 22 (Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước): Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh d; Day 23 (Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số): Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết mi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Thay Đổi Chính Sách Kế Toán, Thay Đổi Ước Tính Kế Toán & Điều Chỉnh Hồi Tố Sai Sót Trọng Yếu (`VAS 29`) (Phân biệt khi nào phải chỉnh hồi tố cột 'Số đầu năm' (sai sót trọng yếu/đổi chính sách) vs áp dụng phi hồi tố từ năm nay)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập sửa 6 sai sót phân loại dòng tiền phổ biến trên Báo cáo LCTT
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập sửa 6 sai sót phân loại dòng tiền phổ biến trên Báo cáo LCTT; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: 6 Lỗi Lập Báo Cáo Lưu Chuyển Tiền Tệ Hay Bị Kiểm Toán Chỉnh Sửa: Nhầm Tiền Lãi Gửi Vào Kinh Doanh vs Đầu Tư, Trả Gốc Thuê Tài Chính
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc vay & cổ tức (HĐ Tài chính)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập sửa 6 sai sót phân loại dòng tiền phổ biến trên Báo cáo LCTT
- Sản phẩm đầu ra tự kiểm chứng: Bài tập sửa 6 sai sót phân loại dòng tiền phổ biến trên Báo cáo LCTT

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day24 #loi_lctt_pho_bien #phan_loai_3_luong_tien

---

## Day 25 — Thay Đổi Chính Sách Kế Toán, Thay Đổi Ước Tính Kế Toán & Điều Chỉnh Hồi Tố Sai Sót Trọng Yếu (`VAS 29`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt khi nào phải chỉnh hồi tố cột 'Số đầu năm' (sai sót trọng yếu/đổi chính sách) vs áp dụng phi hồi tố từ năm nay (đổi thời gian khấu hao)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ): Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Do; Day 22 (Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước): Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh d; Day 23 (Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số): Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết mi; Day 24 (6 Lỗi Lập Báo Cáo Lưu Chuyển Tiền Tệ Hay Bị Kiểm Toán Chỉnh Sửa: Nhầm Tiền Lãi Gửi Vào Kinh Doanh vs Đầu Tư, Trả Gốc Thuê Tài Chính): Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc vay 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Ôn Tập Tổng Hợp Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Kỹ Thuật Lập Đủ 4 BCTC `TT 99/2025` (Tổng hợp toàn bộ kỹ năng lên đủ bộ 4 BCTC kèm thuyết minh không sai sót chỉ tiêu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ví dụ điều chỉnh hồi tố sai sót quên trích dự phòng 500tr của năm trước trên BCTC năm nay
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ví dụ điều chỉnh hồi tố sai sót quên trích dự phòng 500tr của năm trước trên BCTC năm nay; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt khi nào phải chỉnh hồi tố cột 'Số đầu năm' (sai sót trọng yếu/đổi chính sách) vs áp d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thay Đổi Chính Sách Kế Toán, Thay Đổi Ước Tính Kế Toán & Điều Chỉnh Hồi Tố Sai Sót Trọng Yếu (`VAS 29`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt khi nào phải chỉnh hồi tố cột 'Số đầu năm' (sai sót trọng yếu/đổi chính sách) vs áp dụng phi hồi tố từ năm nay (đổi thời gian khấu hao)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ví dụ điều chỉnh hồi tố sai sót quên trích dự phòng 500tr của năm trước trên BCTC năm nay
- Sản phẩm đầu ra tự kiểm chứng: Ví dụ điều chỉnh hồi tố sai sót quên trích dự phòng 500tr của năm trước trên BCTC năm nay

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day25 #vas29_hoi_to #uoc_tinh_ke_toan

---

## Day 26 — Ôn Tập Tổng Hợp Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Kỹ Thuật Lập Đủ 4 BCTC `TT 99/2025`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp toàn bộ kỹ năng lên đủ bộ 4 BCTC kèm thuyết minh không sai sót chỉ tiêu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước): Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh d; Day 23 (Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số): Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết mi; Day 24 (6 Lỗi Lập Báo Cáo Lưu Chuyển Tiền Tệ Hay Bị Kiểm Toán Chỉnh Sửa: Nhầm Tiền Lãi Gửi Vào Kinh Doanh vs Đầu Tư, Trả Gốc Thuê Tài Chính): Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc vay ; Day 25 (Thay Đổi Chính Sách Kế Toán, Thay Đổi Ước Tính Kế Toán & Điều Chỉnh Hồi Tố Sai Sót Trọng Yếu (`VAS 29`)): Phân biệt khi nào phải chỉnh hồi tố cột 'Số đầu năm' (sai sót trọng yếu/đổi chính sách) vs áp dụng p
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ tư duy nhặt số liệu từ Bảng Cân đối phát sinh lên 4 Báo cáo `TT 99/2025`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ tư duy nhặt số liệu từ Bảng Cân đối phát sinh lên 4 Báo cáo `TT 99/2025`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp toàn bộ kỹ năng lên đủ bộ 4 BCTC kèm thuyết minh không sai sót chỉ tiêu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tổng Hợp Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Kỹ Thuật Lập Đủ 4 BCTC `TT 99/2025`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp toàn bộ kỹ năng lên đủ bộ 4 BCTC kèm thuyết minh không sai sót chỉ tiêu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ tư duy nhặt số liệu từ Bảng Cân đối phát sinh lên 4 Báo cáo `TT 99/2025`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ tư duy nhặt số liệu từ Bảng Cân đối phát sinh lên 4 Báo cáo `TT 99/2025`

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day26 #review #tong_on_bctc_tt99

---

## Day 27 — Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 338, 3335`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm (Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyển năm sau)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng lương hoàn chỉnh + Bút toán lương & BHXH cuối tháng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng lương hoàn chỉnh + Bút toán lương & BHXH cuối tháng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `33
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 338, 3335`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng lương hoàn chỉnh + Bút toán lương & BHXH cuối tháng
- Sản phẩm đầu ra tự kiểm chứng: Bảng lương hoàn chỉnh + Bút toán lương & BHXH cuối tháng

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day27 #capstone #acc04_cap1_luong_bhxh

---

## Day 28 — Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyển năm sau
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự): Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 33
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`) (Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân bổ `3387` và bút toán điều chỉnh doanh thu cuối năm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân bổ `3387` và bút toán điều chỉnh doanh thu cuối năm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyển năm sau
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân bổ `3387` và bút toán điều chỉnh doanh thu cuối năm
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân bổ `3387` và bút toán điều chỉnh doanh thu cuối năm

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day28 #capstone #acc04_cap2_doanh_thu_3387

---

## Day 29 — Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự): Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 33; Day 28 (Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm): Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyể
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm (Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tập hợp 6 nhóm bút toán điều chỉnh cuối kỳ của Công ty thực hành
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tập hợp 6 nhóm bút toán điều chỉnh cuối kỳ của Công ty thực hành; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tập hợp 6 nhóm bút toán điều chỉnh cuối kỳ của Công ty thực hành
- Sản phẩm đầu ra tự kiểm chứng: Bảng tập hợp 6 nhóm bút toán điều chỉnh cuối kỳ của Công ty thực hành

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day29 #capstone #acc04_cap3_dieu_chinh_cuoi_nam

---

## Day 30 — Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự): Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 33; Day 28 (Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm): Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyể; Day 29 (Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)): Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`) (Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng Cân đối số phát sinh cả năm hoàn chỉnh trước và sau kết chuyển
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng Cân đối số phát sinh cả năm hoàn chỉnh trước và sau kết chuyển; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng Cân đối số phát sinh cả năm hoàn chỉnh trước và sau kết chuyển
- Sản phẩm đầu ra tự kiểm chứng: Bảng Cân đối số phát sinh cả năm hoàn chỉnh trước và sau kết chuyển

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day30 #capstone #acc04_cap4_can_doi_phat_sinh

---

## Day 31 — Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự): Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 33; Day 28 (Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm): Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyể; Day 29 (Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)): Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12; Day 30 (Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm): Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn (Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tổng hợp chỉ tiêu khối Tài sản theo từng mã số cố định Công ty thực hành
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tổng hợp chỉ tiêu khối Tài sản theo từng mã số cố định Công ty thực hành; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tổng hợp chỉ tiêu khối Tài sản theo từng mã số cố định Công ty thực hành
- Sản phẩm đầu ra tự kiểm chứng: Bảng tổng hợp chỉ tiêu khối Tài sản theo từng mã số cố định Công ty thực hành

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day31 #capstone #acc04_cap5_bcthtc_tai_san

---

## Day 32 — Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm): Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyể; Day 29 (Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)): Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12; Day 30 (Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm): Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`; Day 31 (Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)): Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS` (Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo tình hình tài chính hoàn chỉnh cân khớp 100%
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo tình hình tài chính hoàn chỉnh cân khớp 100%; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo tình hình tài chính hoàn chỉnh cân khớp 100%
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo tình hình tài chính hoàn chỉnh cân khớp 100%

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day32 #capstone #acc04_cap6_bcthtc_nguon_von

---

## Day 33 — Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)): Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12; Day 30 (Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm): Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`; Day 31 (Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)): Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ; Day 32 (Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn): Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có)
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp (Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ thanh lý) và biến độ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo KQKD hoàn chỉnh khớp số lãi `TK 4212`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo KQKD hoàn chỉnh khớp số lãi `TK 4212`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo KQKD hoàn chỉnh khớp số lãi `TK 4212`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo KQKD hoàn chỉnh khớp số lãi `TK 4212`

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day33 #capstone #acc04_cap7_bao_cao_kqkd

---

## Day 34 — Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ thanh lý) và biến động vốn lưu động
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm): Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`; Day 31 (Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)): Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ; Day 32 (Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn): Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có); Day 33 (Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`): Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112` (Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng số trên Báo cáo tình)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính chi tiết từng mã `01 → 20` Lưu chuyển tiền từ HĐKD
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính chi tiết từng mã `01 → 20` Lưu chuyển tiền từ HĐKD; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ thanh lý) và biến động vốn lưu động
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính chi tiết từng mã `01 → 20` Lưu chuyển tiền từ HĐKD
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính chi tiết từng mã `01 → 20` Lưu chuyển tiền từ HĐKD

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day34 #capstone #acc04_cap8_lctt_cfo

---

## Day 35 — Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng số trên Báo cáo tình hình tài chính
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)): Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ; Day 32 (Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn): Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có); Day 33 (Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`): Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu; Day 34 (Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp): Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO` (Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động kinh doanh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo Lưu chuyển tiền tệ gián tiếp hoàn chỉnh cân khớp 100%
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo Lưu chuyển tiền tệ gián tiếp hoàn chỉnh cân khớp 100%; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng số trên Báo cáo tình hình tài chính
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo Lưu chuyển tiền tệ gián tiếp hoàn chỉnh cân khớp 100%
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo Lưu chuyển tiền tệ gián tiếp hoàn chỉnh cân khớp 100%

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day35 #capstone #acc04_cap9_lctt_cfi_cff

---

## Day 36 — Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động kinh doanh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn): Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có); Day 33 (Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`): Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu; Day 34 (Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp): Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ ; Day 35 (Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`): Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ) (Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu `CFO Trực Tiếp = CFO Gián Tiếp` từng đồng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu `CFO Trực Tiếp = CFO Gián Tiếp` từng đồng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động kinh doanh
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu `CFO Trực Tiếp = CFO Gián Tiếp` từng đồng
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu `CFO Trực Tiếp = CFO Gián Tiếp` từng đồng

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day36 #capstone #acc04_cap10_lctt_doi_chung

---

## Day 37 — Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`): Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu; Day 34 (Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp): Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ ; Day 35 (Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`): Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng ; Day 36 (Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`): Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Capstone K04 (12/14): Soạn Bản Thuyết Minh BCTC (Phần 2: Nợ Vay, Vốn Chủ, Doanh Thu, Bên Liên Quan & Sự Kiện Sau Khóa Sổ) (Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài) chuẩn kiểm toán)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thuyết minh BCTC phần I–V chuẩn xác và đầy đủ số liệu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thuyết minh BCTC phần I–V chuẩn xác và đầy đủ số liệu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thuyết minh BCTC phần I–V chuẩn xác và đầy đủ số liệu
- Sản phẩm đầu ra tự kiểm chứng: Thuyết minh BCTC phần I–V chuẩn xác và đầy đủ số liệu

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day37 #capstone #acc04_cap11_thuyet_minh_1

---

## Day 38 — Capstone K04 (12/14): Soạn Bản Thuyết Minh BCTC (Phần 2: Nợ Vay, Vốn Chủ, Doanh Thu, Bên Liên Quan & Sự Kiện Sau Khóa Sổ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài) chuẩn kiểm toán
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp): Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ ; Day 35 (Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`): Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng ; Day 36 (Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`): Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động; Day 37 (Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ)): Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Capstone K04 (13/14): Chạy Quy Trình Kiểm Tra Khớp Chéo 14 Điểm Trên Toàn Bộ Bộ 4 BCTC Trước Khi Nộp (Rà soát dấu âm, mã số cố định khi ẩn dòng 0 và sự khớp nối tuyệt đối giữa các bảng biểu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thuyết minh BCTC phần VI–VIII hoàn chỉnh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thuyết minh BCTC phần VI–VIII hoàn chỉnh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (12/14): Soạn Bản Thuyết Minh BCTC (Phần 2: Nợ Vay, Vốn Chủ, Doanh Thu, Bên Liên Quan & Sự Kiện Sau Khóa Sổ)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài) chuẩn kiểm toán
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thuyết minh BCTC phần VI–VIII hoàn chỉnh
- Sản phẩm đầu ra tự kiểm chứng: Thuyết minh BCTC phần VI–VIII hoàn chỉnh

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day38 #capstone #acc04_cap12_thuyet_minh_2

---

## Day 39 — Capstone K04 (13/14): Chạy Quy Trình Kiểm Tra Khớp Chéo 14 Điểm Trên Toàn Bộ Bộ 4 BCTC Trước Khi Nộp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rà soát dấu âm, mã số cố định khi ẩn dòng 0 và sự khớp nối tuyệt đối giữa các bảng biểu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`): Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng ; Day 36 (Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`): Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động; Day 37 (Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ)): Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026; Day 38 (Capstone K04 (12/14): Soạn Bản Thuyết Minh BCTC (Phần 2: Nợ Vay, Vốn Chủ, Doanh Thu, Bên Liên Quan & Sự Kiện Sau Khóa Sổ)): Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài) chuẩn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Capstone K04 (14/14): Đóng Gói Trọn Bộ Hồ Sơ BCTC Năm Chuẩn `TT 99/2025` Sẵn Sàng Bước Vào Cụm Thuế & HĐĐT (K05–K06) (Hoàn tất hoàn hảo trụ cột Kế toán Tài chính để bước sang làm chủ Thuế 2025–2026 và Giá thành sản xuất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản kiểm khớp chéo 14/14 điểm PASS 100%
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản kiểm khớp chéo 14/14 điểm PASS 100%; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rà soát dấu âm, mã số cố định khi ẩn dòng 0 và sự khớp nối tuyệt đối giữa các bảng biểu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (13/14): Chạy Quy Trình Kiểm Tra Khớp Chéo 14 Điểm Trên Toàn Bộ Bộ 4 BCTC Trước Khi Nộp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát dấu âm, mã số cố định khi ẩn dòng 0 và sự khớp nối tuyệt đối giữa các bảng biểu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản kiểm khớp chéo 14/14 điểm PASS 100%
- Sản phẩm đầu ra tự kiểm chứng: Biên bản kiểm khớp chéo 14/14 điểm PASS 100%

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day39 #capstone #acc04_cap13_khop_cheo_14

---

## Day 40 — Capstone K04 (14/14): Đóng Gói Trọn Bộ Hồ Sơ BCTC Năm Chuẩn `TT 99/2025` Sẵn Sàng Bước Vào Cụm Thuế & HĐĐT (K05–K06)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` | Chương: Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone | Unit: Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025` | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn tất hoàn hảo trụ cột Kế toán Tài chính để bước sang làm chủ Thuế 2025–2026 và Giá thành sản xuất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`): Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động; Day 37 (Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ)): Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026; Day 38 (Capstone K04 (12/14): Soạn Bản Thuyết Minh BCTC (Phần 2: Nợ Vay, Vốn Chủ, Doanh Thu, Bên Liên Quan & Sự Kiện Sau Khóa Sổ)): Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài) chuẩn; Day 39 (Capstone K04 (13/14): Chạy Quy Trình Kiểm Tra Khớp Chéo 14 Điểm Trên Toàn Bộ Bộ 4 BCTC Trước Khi Nộp): Rà soát dấu âm, mã số cố định khi ẩn dòng 0 và sự khớp nối tuyệt đối giữa các bảng biểu
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 BCTC hoàn chỉnh Khóa 4 sẵn sàng ký nộp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 BCTC hoàn chỉnh Khóa 4 sẵn sàng ký nộp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn tất hoàn hảo trụ cột Kế toán Tài chính để bước sang làm chủ Thuế 2025–2026 và Giá thành sả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K04 (14/14): Đóng Gói Trọn Bộ Hồ Sơ BCTC Năm Chuẩn `TT 99/2025` Sẵn Sàng Bước Vào Cụm Thuế & HĐĐT (K05–K06)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất hoàn hảo trụ cột Kế toán Tài chính để bước sang làm chủ Thuế 2025–2026 và Giá thành sản xuất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 BCTC hoàn chỉnh Khóa 4 sẵn sàng ký nộp
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 BCTC hoàn chỉnh Khóa 4 sẵn sàng ký nộp

**Tags:** #acc04_payroll_revenue_and_fs_tt99 #day40 #capstone #acc04_cap14_bo_bctc_tt99

---
