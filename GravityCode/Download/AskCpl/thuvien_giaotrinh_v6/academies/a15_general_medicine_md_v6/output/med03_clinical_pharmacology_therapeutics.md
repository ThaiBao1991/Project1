# Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`)

> **Mã khóa:** `med03_clinical_pharmacology_therapeutics` · **Tổng số ngày:** 42 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** med01_anatomy_physiology_foundations, med02_pathology_microbiology_immunology
> **Mục tiêu:** Trang bị tư duy dược lý lâm sàng chặt chẽ, nguyên tắc chọn thuốc hợp lý theo Dược Thư Quốc Gia và kiểm soát tương tác – chống chỉ định.

> **Lưu ý môi trường / an toàn:** Đối chiếu theo hướng dẫn chẩn đoán và điều trị của Bộ Y tế Việt Nam, Dược Thư Quốc Gia và Luật Khám bệnh, chữa bệnh số 15/2023/QH15 (đánh giá năng lực hành nghề bác sĩ từ 01/01/2027). | Khuyến cáo đạo đức & an toàn: Đây là giáo trình đào tạo y khoa học thuật phục vụ học tập – ôn thi; không tự ý chẩn đoán hoặc kê đơn thay thế bác sĩ đang hành nghề.

# Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh

## Day 1 — Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải t1/2 & Liều Tải
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`) (Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuốc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tính liều tải (`Loading Dose`) cho kháng sinh có thể tích phân bố lớn trên bệnh nhân nặng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tính liều tải (`Loading Dose`) cho kháng sinh có thể tích phân bố lớn trên bệnh nhân nặng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải t1/2 & Liều Tải
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập tính liều tải (`Loading Dose`) cho kháng sinh có thể tích phân bố lớn trên bệnh nhân nặng
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tính liều tải (`Loading Dose`) cho kháng sinh có thể tích phân bố lớn trên bệnh nhân nặng

**Tags:** #med03_clinical_pharmacology_therapeutics #day1 #duoc_dong_hoc #adme

---

## Day 2 — Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuốc
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải t1/2 & Liều Tải): Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em (Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng an toàn thai kỳ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng 6 nhóm thuốc khoảng trị liệu hẹp dễ ngộ độc tích lũy cần theo dõi sát
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng 6 nhóm thuốc khoảng trị liệu hẹp dễ ngộ độc tích lũy cần theo dõi sát; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuốc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng 6 nhóm thuốc khoảng trị liệu hẹp dễ ngộ độc tích lũy cần theo dõi sát
- Sản phẩm đầu ra tự kiểm chứng: Bảng 6 nhóm thuốc khoảng trị liệu hẹp dễ ngộ độc tích lũy cần theo dõi sát

**Tags:** #med03_clinical_pharmacology_therapeutics #day2 #duoc_luc_hoc #tdm

---

## Day 3 — Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng an toàn thai kỳ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải t1/2 & Liều Tải): Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1; Day 2 (Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)): Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuố
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC` (Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/ngày)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ca chỉnh khoảng cách liều thuốc thải qua thận ở người bệnh `CKD` giai đoạn 4
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ca chỉnh khoảng cách liều thuốc thải qua thận ở người bệnh `CKD` giai đoạn 4; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng an toàn thai kỳ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ca chỉnh khoảng cách liều thuốc thải qua thận ở người bệnh `CKD` giai đoạn 4
- Sản phẩm đầu ra tự kiểm chứng: Ca chỉnh khoảng cách liều thuốc thải qua thận ở người bệnh `CKD` giai đoạn 4

**Tags:** #med03_clinical_pharmacology_therapeutics #day3 #chinh_lieu_than #an_toan_thai_ky

---

## Day 4 — Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/ngày
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải t1/2 & Liều Tải): Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1; Day 2 (Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)): Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuố; Day 3 (Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em): Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`) (Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụng phụ tiêu hóa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ tối ưu hóa cách đưa thuốc cho 3 nhóm kháng sinh theo thông số `PK/PD`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ tối ưu hóa cách đưa thuốc cho 3 nhóm kháng sinh theo thông số `PK/PD`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/ngày
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ tối ưu hóa cách đưa thuốc cho 3 nhóm kháng sinh theo thông số `PK/PD`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ tối ưu hóa cách đưa thuốc cho 3 nhóm kháng sinh theo thông số `PK/PD`

**Tags:** #med03_clinical_pharmacology_therapeutics #day4 #pk_pd_khang_sinh #t_tren_mic

---

## Day 5 — Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụng phụ tiêu hóa
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải t1/2 & Liều Tải): Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1; Day 2 (Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)): Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuố; Day 3 (Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em): Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng; Day 4 (Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`): Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`) (Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceftaroline`) và kháng `)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biện luận chọn `Amoxicillin/Clavulanate` vs `Piperacillin/Tazobactam` theo mức độ nhiễm khuẩn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biện luận chọn `Amoxicillin/Clavulanate` vs `Piperacillin/Tazobactam` theo mức độ nhiễm khuẩn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụng phụ tiêu hóa
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biện luận chọn `Amoxicillin/Clavulanate` vs `Piperacillin/Tazobactam` theo mức độ nhiễm khuẩn
- Sản phẩm đầu ra tự kiểm chứng: Biện luận chọn `Amoxicillin/Clavulanate` vs `Piperacillin/Tazobactam` theo mức độ nhiễm khuẩn

**Tags:** #med03_clinical_pharmacology_therapeutics #day5 #penicillin #beta_lactamase

---

## Day 6 — Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceftaroline`) và kháng `ESBL`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)): Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuố; Day 3 (Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em): Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng; Day 4 (Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`): Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/; Day 5 (Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)): Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`) (Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo dài `QT` và nhuộm r)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu 5 thế hệ Cephalosporin và nguyên tắc giữ `Carbapenem` chống lạm dụng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu 5 thế hệ Cephalosporin và nguyên tắc giữ `Carbapenem` chống lạm dụng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime →
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceftaroline`) và kháng `ESBL`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu 5 thế hệ Cephalosporin và nguyên tắc giữ `Carbapenem` chống lạm dụng
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu 5 thế hệ Cephalosporin và nguyên tắc giữ `Carbapenem` chống lạm dụng

**Tags:** #med03_clinical_pharmacology_therapeutics #day6 #cephalosporin #carbapenem

---

## Day 7 — Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo dài `QT` và nhuộm răng trẻ nhỏ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em): Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng; Day 4 (Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`): Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/; Day 5 (Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)): Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụ; Day 6 (Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)): Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceft
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ (Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng cho nhiễm khuẩn nhẹ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cảnh báo tương tác thuốc chết người giữa `Clarithromycin` và `Statins/Amiodarone`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cảnh báo tương tác thuốc chết người giữa `Clarithromycin` và `Statins/Amiodarone`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo dài `QT` và nhuộm răng trẻ nhỏ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cảnh báo tương tác thuốc chết người giữa `Clarithromycin` và `Statins/Amiodarone`
- Sản phẩm đầu ra tự kiểm chứng: Cảnh báo tương tác thuốc chết người giữa `Clarithromycin` và `Statins/Amiodarone`

**Tags:** #med03_clinical_pharmacology_therapeutics #day7 #macrolide #doxycycline

---

## Day 8 — Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng cho nhiễm khuẩn nhẹ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`): Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/; Day 5 (Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)): Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụ; Day 6 (Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)): Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceft; Day 7 (Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)): Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: `Aminoglycoside` (`Gentamicin/Amikacin`) & Kháng Tụ Cầu Kháng `MRSA` (`Vancomycin/Linezolid/Daptomycin`) (Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh Vancomycin và bất hoạt D)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist chống chỉ định Fluoroquinolone trên trẻ em, phụ nữ mang thai và người cao tuổi dùng corticoid
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist chống chỉ định Fluoroquinolone trên trẻ em, phụ nữ mang thai và người cao tuổi dùng corticoid; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dù
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng cho nhiễm khuẩn nhẹ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist chống chỉ định Fluoroquinolone trên trẻ em, phụ nữ mang thai và người cao tuổi dùng corticoid
- Sản phẩm đầu ra tự kiểm chứng: Checklist chống chỉ định Fluoroquinolone trên trẻ em, phụ nữ mang thai và người cao tuổi dùng corticoid

**Tags:** #med03_clinical_pharmacology_therapeutics #day8 #fluoroquinolone #canh_bao_gan

---

## Day 9 — `Aminoglycoside` (`Gentamicin/Amikacin`) & Kháng Tụ Cầu Kháng `MRSA` (`Vancomycin/Linezolid/Daptomycin`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh Vancomycin và bất hoạt Daptomycin bởi surfactant phổi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)): Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụ; Day 6 (Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)): Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceft; Day 7 (Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)): Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo; Day 8 (Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ): Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: `Metronidazole` (Kỵ Khí/Đơn Bào), `TMP-SMX` & Nhóm Sát Khuẩn Tiết Niệu (`Fosfomycin/Nitrofurantoin`) (Hiệu ứng giống Disulfiram với rượu, nguy cơ `SJS/TEN` với Sulfonamide và chống chỉ định Nitrofurantoin khi `eGFR < 30`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ca lâm sàng theo dõi `TDM` đáy Vancomycin và phòng độc thận khi phối hợp đa thuốc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ca lâm sàng theo dõi `TDM` đáy Vancomycin và phòng độc thận khi phối hợp đa thuốc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: `Aminoglycoside` (`Gentamicin/Amikacin`) & Kháng Tụ Cầu Kháng `MRSA` (`Vancomycin/Linezolid/Daptomycin`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh Vancomycin và bất hoạt Daptomycin bởi surfactant phổi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ca lâm sàng theo dõi `TDM` đáy Vancomycin và phòng độc thận khi phối hợp đa thuốc
- Sản phẩm đầu ra tự kiểm chứng: Ca lâm sàng theo dõi `TDM` đáy Vancomycin và phòng độc thận khi phối hợp đa thuốc

**Tags:** #med03_clinical_pharmacology_therapeutics #day9 #aminoglycoside #vancomycin_mrsa

---

## Day 10 — `Metronidazole` (Kỵ Khí/Đơn Bào), `TMP-SMX` & Nhóm Sát Khuẩn Tiết Niệu (`Fosfomycin/Nitrofurantoin`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiệu ứng giống Disulfiram với rượu, nguy cơ `SJS/TEN` với Sulfonamide và chống chỉ định Nitrofurantoin khi `eGFR < 30`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 6 (Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)): Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceft; Day 7 (Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)): Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo; Day 8 (Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ): Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng ch; Day 9 (`Aminoglycoside` (`Gentamicin/Amikacin`) & Kháng Tụ Cầu Kháng `MRSA` (`Vancomycin/Linezolid/Daptomycin`)): Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh Vanc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Chương Trình Quản Lý Kháng Sinh (`Antibiotic Stewardship`): Xuống Thang & Chống Đề Kháng `AMR` (Nguyên tắc đánh giá lại sau `48–72 giờ`, chuyển từ đường tiêm sang uống (`IV-to-PO`) và rút ngắn liệu trình an toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biện luận chọn kháng sinh kinh nghiệm viêm bàng quang cấp không biến chứng vs viêm bể thận
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biện luận chọn kháng sinh kinh nghiệm viêm bàng quang cấp không biến chứng vs viêm bể thận; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiệu ứng giống Disulfiram với rượu, nguy cơ `SJS/TEN` với Sulfonamide và chống chỉ định Nitrofu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: `Metronidazole` (Kỵ Khí/Đơn Bào), `TMP-SMX` & Nhóm Sát Khuẩn Tiết Niệu (`Fosfomycin/Nitrofurantoin`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiệu ứng giống Disulfiram với rượu, nguy cơ `SJS/TEN` với Sulfonamide và chống chỉ định Nitrofurantoin khi `eGFR < 30`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biện luận chọn kháng sinh kinh nghiệm viêm bàng quang cấp không biến chứng vs viêm bể thận
- Sản phẩm đầu ra tự kiểm chứng: Biện luận chọn kháng sinh kinh nghiệm viêm bàng quang cấp không biến chứng vs viêm bể thận

**Tags:** #med03_clinical_pharmacology_therapeutics #day10 #metronidazole #tmp_smx

---

## Day 11 — Chương Trình Quản Lý Kháng Sinh (`Antibiotic Stewardship`): Xuống Thang & Chống Đề Kháng `AMR`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone` | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nguyên tắc đánh giá lại sau `48–72 giờ`, chuyển từ đường tiêm sang uống (`IV-to-PO`) và rút ngắn liệu trình an toàn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)): Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo; Day 8 (Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ): Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng ch; Day 9 (`Aminoglycoside` (`Gentamicin/Amikacin`) & Kháng Tụ Cầu Kháng `MRSA` (`Vancomycin/Linezolid/Daptomycin`)): Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh Vanc; Day 10 (`Metronidazole` (Kỵ Khí/Đơn Bào), `TMP-SMX` & Nhóm Sát Khuẩn Tiết Niệu (`Fosfomycin/Nitrofurantoin`)): Hiệu ứng giống Disulfiram với rượu, nguy cơ `SJS/TEN` với Sulfonamide và chống chỉ định Nitrofuranto
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình 5 bước ra quyết định xuống thang kháng sinh dựa trên cấy máu và lâm sàng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình 5 bước ra quyết định xuống thang kháng sinh dựa trên cấy máu và lâm sàng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nguyên tắc đánh giá lại sau `48–72 giờ`, chuyển từ đường tiêm sang uống (`IV-to-PO`) và rút ngắ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chương Trình Quản Lý Kháng Sinh (`Antibiotic Stewardship`): Xuống Thang & Chống Đề Kháng `AMR`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nguyên tắc đánh giá lại sau `48–72 giờ`, chuyển từ đường tiêm sang uống (`IV-to-PO`) và rút ngắn liệu trình an toàn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình 5 bước ra quyết định xuống thang kháng sinh dựa trên cấy máu và lâm sàng
- Sản phẩm đầu ra tự kiểm chứng: Quy trình 5 bước ra quyết định xuống thang kháng sinh dựa trên cấy máu và lâm sàng

**Tags:** #med03_clinical_pharmacology_therapeutics #day11 #quan_ly_khang_sinh #amr

---

## Day 12 — Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh thị giác
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`) (Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàng Oseltamivir)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng theo dõi men gan và tiêu chuẩn ngưng tạm thuốc lao khi xuất hiện độc tính gan nặng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng theo dõi men gan và tiêu chuẩn ngưng tạm thuốc lao khi xuất hiện độc tính gan nặng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh thị giác
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng theo dõi men gan và tiêu chuẩn ngưng tạm thuốc lao khi xuất hiện độc tính gan nặng
- Sản phẩm đầu ra tự kiểm chứng: Bảng theo dõi men gan và tiêu chuẩn ngưng tạm thuốc lao khi xuất hiện độc tính gan nặng

**Tags:** #med03_clinical_pharmacology_therapeutics #day12 #thuoc_khang_lao #rhze

---

## Day 13 — Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàng Oseltamivir
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan): Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu (Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn beta trong hen/block)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** So sánh phổ tác dụng và an toàn thận của 3 nhóm thuốc kháng nấm hệ thống
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: So sánh phổ tác dụng và an toàn thận của 3 nhóm thuốc kháng nấm hệ thống; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàng Oseltamivir
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: So sánh phổ tác dụng và an toàn thận của 3 nhóm thuốc kháng nấm hệ thống
- Sản phẩm đầu ra tự kiểm chứng: So sánh phổ tác dụng và an toàn thận của 3 nhóm thuốc kháng nấm hệ thống

**Tags:** #med03_clinical_pharmacology_therapeutics #day13 #khang_nam #khang_virus

---

## Day 14 — Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn beta trong hen/block nhĩ thất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan): Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh ; Day 13 (Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)): Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`) (Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độc (`Protamine/Vitami)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lựa chọn phối hợp thuốc hạ áp cá thể hóa cho bệnh nhân kèm ĐTĐ, suy tim hoặc tiền sử hen
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lựa chọn phối hợp thuốc hạ áp cá thể hóa cho bệnh nhân kèm ĐTĐ, suy tim hoặc tiền sử hen; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn beta trong hen/block nhĩ thất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lựa chọn phối hợp thuốc hạ áp cá thể hóa cho bệnh nhân kèm ĐTĐ, suy tim hoặc tiền sử hen
- Sản phẩm đầu ra tự kiểm chứng: Lựa chọn phối hợp thuốc hạ áp cá thể hóa cho bệnh nhân kèm ĐTĐ, suy tim hoặc tiền sử hen

**Tags:** #med03_clinical_pharmacology_therapeutics #day14 #thuoc_ha_huyet_ap #acei_arb

---

## Day 15 — Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độc (`Protamine/Vitamin K/Idarucizumab`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan): Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh ; Day 13 (Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)): Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàn; Day 14 (Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu): Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp (4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc tính `Amiodarone` (ph)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng xử trí tình huống quá liều chống đông kèm xuất huyết nhẹ vs nặng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng xử trí tình huống quá liều chống đông kèm xuất huyết nhẹ vs nặng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độc (`Protamine/Vitamin K/Idarucizumab`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng xử trí tình huống quá liều chống đông kèm xuất huyết nhẹ vs nặng
- Sản phẩm đầu ra tự kiểm chứng: Bảng xử trí tình huống quá liều chống đông kèm xuất huyết nhẹ vs nặng

**Tags:** #med03_clinical_pharmacology_therapeutics #day15 #khang_tieu_cau #chong_dong

---

## Day 16 — Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc tính `Amiodarone` (phổi–giáp–gan)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan): Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh ; Day 13 (Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)): Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàn; Day 14 (Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu): Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn ; Day 15 (Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)): Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin (Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` và nguy cơ hạ đường )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ca tối ưu hóa 4 nhóm thuốc nền suy tim và theo dõi chức năng thận/Kali sau khởi trị
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ca tối ưu hóa 4 nhóm thuốc nền suy tim và theo dõi chức năng thận/Kali sau khởi trị; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc tính `Amiodarone` (phổi–giáp–gan)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ca tối ưu hóa 4 nhóm thuốc nền suy tim và theo dõi chức năng thận/Kali sau khởi trị
- Sản phẩm đầu ra tự kiểm chứng: Ca tối ưu hóa 4 nhóm thuốc nền suy tim và theo dõi chức năng thận/Kali sau khởi trị

**Tags:** #med03_clinical_pharmacology_therapeutics #day16 #thuoc_suy_tim #statin

---

## Day 17 — Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` và nguy cơ hạ đường huyết của `SU`/Insulin
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)): Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàn; Day 14 (Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu): Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn ; Day 15 (Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)): Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độ; Day 16 (Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp): 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout (Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích phát cơn Gout cấp khi )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** So sánh khởi phát – đỉnh – kéo dài của Insulin nhanh, nền và hỗn hợp trong thực hành
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: So sánh khởi phát – đỉnh – kéo dài của Insulin nhanh, nền và hỗn hợp trong thực hành; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GL
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` và nguy cơ hạ đường huyết của `SU`/Insulin
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: So sánh khởi phát – đỉnh – kéo dài của Insulin nhanh, nền và hỗn hợp trong thực hành
- Sản phẩm đầu ra tự kiểm chứng: So sánh khởi phát – đỉnh – kéo dài của Insulin nhanh, nền và hỗn hợp trong thực hành

**Tags:** #med03_clinical_pharmacology_therapeutics #day17 #thuoc_dai_thao_duong #sglt2i_insulin

---

## Day 18 — Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích phát cơn Gout cấp khi mới khởi trị Allopurinol
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu): Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn ; Day 15 (Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)): Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độ; Day 16 (Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp): 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc t; Day 17 (Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin): Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Thuốc Hô Hấp: `SABA/LABA`, Kháng Cholinergic (`SAMA/LAMA`), Corticoid Hít (`ICS`) & Phối Hợp `MART` (Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng nấm miệng và hạn chế lạm d)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hướng dẫn bệnh nhân cách uống `Alendronate` đúng tư thế tránh loét thực quản
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hướng dẫn bệnh nhân cách uống `Alendronate` đúng tư thế tránh loét thực quản; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kí
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích phát cơn Gout cấp khi mới khởi trị Allopurinol
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hướng dẫn bệnh nhân cách uống `Alendronate` đúng tư thế tránh loét thực quản
- Sản phẩm đầu ra tự kiểm chứng: Hướng dẫn bệnh nhân cách uống `Alendronate` đúng tư thế tránh loét thực quản

**Tags:** #med03_clinical_pharmacology_therapeutics #day18 #thuoc_giap #thuoc_gout

---

## Day 19 — Thuốc Hô Hấp: `SABA/LABA`, Kháng Cholinergic (`SAMA/LAMA`), Corticoid Hít (`ICS`) & Phối Hợp `MART`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng nấm miệng và hạn chế lạm dụng `SABA` đơn trị
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)): Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độ; Day 16 (Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp): 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc t; Day 17 (Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin): Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` ; Day 18 (Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout): Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Thuốc Tiêu Hóa: `PPI`, Antacid, Bảo Vệ Niêm Mạc, Chống Nôn (`Ondansetron/Metoclopramide`) & Nhuận Tràng (Thời điểm uống `PPI` trước ăn 30 phút, tác dụng phụ kéo dài `QT` của Ondansetron, hội chứng ngoại tháp của Metoclopramid)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng kỹ thuật sử dụng bình xịt định liều `MDI` và buồng đệm cho trẻ nhỏ – người già
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng kỹ thuật sử dụng bình xịt định liều `MDI` và buồng đệm cho trẻ nhỏ – người già; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Hô Hấp: `SABA/LABA`, Kháng Cholinergic (`SAMA/LAMA`), Corticoid Hít (`ICS`) & Phối Hợp `MART`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng nấm miệng và hạn chế lạm dụng `SABA` đơn trị
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng kỹ thuật sử dụng bình xịt định liều `MDI` và buồng đệm cho trẻ nhỏ – người già
- Sản phẩm đầu ra tự kiểm chứng: Bảng kỹ thuật sử dụng bình xịt định liều `MDI` và buồng đệm cho trẻ nhỏ – người già

**Tags:** #med03_clinical_pharmacology_therapeutics #day19 #thuoc_ho_hap #ics_laba

---

## Day 20 — Thuốc Tiêu Hóa: `PPI`, Antacid, Bảo Vệ Niêm Mạc, Chống Nôn (`Ondansetron/Metoclopramide`) & Nhuận Tràng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thời điểm uống `PPI` trước ăn 30 phút, tác dụng phụ kéo dài `QT` của Ondansetron, hội chứng ngoại tháp của Metoclopramide
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp): 4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc t; Day 17 (Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin): Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` ; Day 18 (Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout): Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích ph; Day 19 (Thuốc Hô Hấp: `SABA/LABA`, Kháng Cholinergic (`SAMA/LAMA`), Corticoid Hít (`ICS`) & Phối Hợp `MART`): Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng nấm mi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Nguyên Tắc Bù Dịch Tinh Thể – Cao Phân Tử, Truyền Máu & Thuốc Bổ Máu (`Sắt/B12/Folate/EPO`) (Thành phần `NaCl 0.9%` vs `Ringer Lactate`, nguy cơ toan chuyển hóa tăng Clo và quy tắc chẩn đoán loại trừ trước khi kê )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cân nhắc nguy cơ – lợi ích khi dùng `PPI` kéo dài trên 8 tuần (nhiễm *C. difficile*, giảm `Mg2+`)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cân nhắc nguy cơ – lợi ích khi dùng `PPI` kéo dài trên 8 tuần (nhiễm *C. difficile*, giảm `Mg2+`); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thời điểm uống `PPI` trước ăn 30 phút, tác dụng phụ kéo dài `QT` của Ondansetron, hội chứng ngo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Tiêu Hóa: `PPI`, Antacid, Bảo Vệ Niêm Mạc, Chống Nôn (`Ondansetron/Metoclopramide`) & Nhuận Tràng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thời điểm uống `PPI` trước ăn 30 phút, tác dụng phụ kéo dài `QT` của Ondansetron, hội chứng ngoại tháp của Metoclopramide
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cân nhắc nguy cơ – lợi ích khi dùng `PPI` kéo dài trên 8 tuần (nhiễm *C. difficile*, giảm `Mg2+`)
- Sản phẩm đầu ra tự kiểm chứng: Cân nhắc nguy cơ – lợi ích khi dùng `PPI` kéo dài trên 8 tuần (nhiễm *C. difficile*, giảm `Mg2+`)

**Tags:** #med03_clinical_pharmacology_therapeutics #day20 #thuoc_tieu_hoa #ppi

---

## Day 21 — Nguyên Tắc Bù Dịch Tinh Thể – Cao Phân Tử, Truyền Máu & Thuốc Bổ Máu (`Sắt/B12/Folate/EPO`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh | Unit: Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thành phần `NaCl 0.9%` vs `Ringer Lactate`, nguy cơ toan chuyển hóa tăng Clo và quy tắc chẩn đoán loại trừ trước khi kê đơn `B12/Folate`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, SU & Các Loại Insulin): Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` ; Day 18 (Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout): Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích ph; Day 19 (Thuốc Hô Hấp: `SABA/LABA`, Kháng Cholinergic (`SAMA/LAMA`), Corticoid Hít (`ICS`) & Phối Hợp `MART`): Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng nấm mi; Day 20 (Thuốc Tiêu Hóa: `PPI`, Antacid, Bảo Vệ Niêm Mạc, Chống Nôn (`Ondansetron/Metoclopramide`) & Nhuận Tràng): Thời điểm uống `PPI` trước ăn 30 phút, tác dụng phụ kéo dài `QT` của Ondansetron, hội chứng ngoại th
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu thành phần các dung dịch truyền tĩnh mạch thường quy trên lâm sàng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu thành phần các dung dịch truyền tĩnh mạch thường quy trên lâm sàng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thành phần `NaCl 0.9%` vs `Ringer Lactate`, nguy cơ toan chuyển hóa tăng Clo và quy tắc chẩn đo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Tắc Bù Dịch Tinh Thể – Cao Phân Tử, Truyền Máu & Thuốc Bổ Máu (`Sắt/B12/Folate/EPO`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thành phần `NaCl 0.9%` vs `Ringer Lactate`, nguy cơ toan chuyển hóa tăng Clo và quy tắc chẩn đoán loại trừ trước khi kê đơn `B12/Folate`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu thành phần các dung dịch truyền tĩnh mạch thường quy trên lâm sàng
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu thành phần các dung dịch truyền tĩnh mạch thường quy trên lâm sàng

**Tags:** #med03_clinical_pharmacology_therapeutics #day21 #dich_truyen #che_pham_mau

---

# Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn

## Day 22 — Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm nhu cầu Opioid
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: `NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận ('Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & loét dạ dày tiến tri)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tính ngưỡng giới hạn an toàn Paracetamol cộng dồn từ nhiều chế phẩm thuốc cảm kết hợp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tính ngưỡng giới hạn an toàn Paracetamol cộng dồn từ nhiều chế phẩm thuốc cảm kết hợp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm nhu cầu Opioid
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tính ngưỡng giới hạn an toàn Paracetamol cộng dồn từ nhiều chế phẩm thuốc cảm kết hợp
- Sản phẩm đầu ra tự kiểm chứng: Tính ngưỡng giới hạn an toàn Paracetamol cộng dồn từ nhiều chế phẩm thuốc cảm kết hợp

**Tags:** #med03_clinical_pharmacology_therapeutics #day22 #paracetamol #thang_dau_who

---

## Day 23 — `NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & loét dạ dày tiến triển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức): Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc (Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần cứu bằng `Naloxone`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ma trận lựa chọn `NSAID` + bảo vệ dạ dày dựa trên phân tầng nguy cơ tim mạch & tiêu hóa
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ma trận lựa chọn `NSAID` + bảo vệ dạ dày dựa trên phân tầng nguy cơ tim mạch & tiêu hóa; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: `NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & loét dạ dày tiến triển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ma trận lựa chọn `NSAID` + bảo vệ dạ dày dựa trên phân tầng nguy cơ tim mạch & tiêu hóa
- Sản phẩm đầu ra tự kiểm chứng: Ma trận lựa chọn `NSAID` + bảo vệ dạ dày dựa trên phân tầng nguy cơ tim mạch & tiêu hóa

**Tags:** #med03_clinical_pharmacology_therapeutics #day23 #nsaids #cox2

---

## Day 24 — Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần cứu bằng `Naloxone`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức): Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm; Day 23 (`NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận): 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: `Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần (Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và quy tắc giảm liều ()
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình theo dõi nhịp thở và thang an thần ở bệnh nhân đau nặng được dùng Opioid
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình theo dõi nhịp thở và thang an thần ở bệnh nhân đau nặng được dùng Opioid; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần cứu bằng `Naloxone`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình theo dõi nhịp thở và thang an thần ở bệnh nhân đau nặng được dùng Opioid
- Sản phẩm đầu ra tự kiểm chứng: Quy trình theo dõi nhịp thở và thang an thần ở bệnh nhân đau nặng được dùng Opioid

**Tags:** #med03_clinical_pharmacology_therapeutics #day24 #opioid #naloxone

---

## Day 25 — `Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và quy tắc giảm liều (`Tapering`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức): Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm; Day 23 (`NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận): 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & ; Day 24 (Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc): Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ (Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ chế cứu mạng của Ad)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng quy đổi tương đương 5mg Prednisolone và xử lý cảnh báo suy thượng thận cấp khi ngưng thuốc đột ngột
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng quy đổi tương đương 5mg Prednisolone và xử lý cảnh báo suy thượng thận cấp khi ngưng thuốc đột ngột; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: `Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và quy tắc giảm liều (`Tapering`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng quy đổi tương đương 5mg Prednisolone và xử lý cảnh báo suy thượng thận cấp khi ngưng thuốc đột ngột
- Sản phẩm đầu ra tự kiểm chứng: Bảng quy đổi tương đương 5mg Prednisolone và xử lý cảnh báo suy thượng thận cấp khi ngưng thuốc đột ngột

**Tags:** #med03_clinical_pharmacology_therapeutics #day25 #corticoid #suy_thuong_than

---

## Day 26 — Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ chế cứu mạng của Adrenaline
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức): Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm; Day 23 (`NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận): 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & ; Day 24 (Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc): Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần c; Day 25 (`Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần): Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`) (Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ở người Việt Nam)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** So sánh vai trò Epinephrine (hàng 1 trong phản vệ) vs Kháng Histamine/Corticoid (chỉ hỗ trợ)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: So sánh vai trò Epinephrine (hàng 1 trong phản vệ) vs Kháng Histamine/Corticoid (chỉ hỗ trợ); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ chế cứu mạng của Adrenaline
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: So sánh vai trò Epinephrine (hàng 1 trong phản vệ) vs Kháng Histamine/Corticoid (chỉ hỗ trợ)
- Sản phẩm đầu ra tự kiểm chứng: So sánh vai trò Epinephrine (hàng 1 trong phản vệ) vs Kháng Histamine/Corticoid (chỉ hỗ trợ)

**Tags:** #med03_clinical_pharmacology_therapeutics #day26 #khang_histamine #adrenaline

---

## Day 27 — Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ở người Việt Nam
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (`NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận): 'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & ; Day 24 (Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc): Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần c; Day 25 (`Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần): Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và; Day 26 (Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ): Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine` (Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã – lệ thuộc của BZD)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lưu ý kiểm tra tiền sử dị ứng thuốc và yếu tố thai kỳ trước khi kê nhóm chống co giật
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lưu ý kiểm tra tiền sử dị ứng thuốc và yếu tố thai kỳ trước khi kê nhóm chống co giật; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazep
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ở người Việt Nam
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lưu ý kiểm tra tiền sử dị ứng thuốc và yếu tố thai kỳ trước khi kê nhóm chống co giật
- Sản phẩm đầu ra tự kiểm chứng: Lưu ý kiểm tra tiền sử dị ứng thuốc và yếu tố thai kỳ trước khi kê nhóm chống co giật

**Tags:** #med03_clinical_pharmacology_therapeutics #day27 #chong_dong_kinh #hla_b1502

---

## Day 28 — Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã – lệ thuộc của BZD
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc): Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần c; Day 25 (`Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần): Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và; Day 26 (Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ): Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ; Day 27 (Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)): Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Thuốc Tê Tại Chỗ (`Lidocaine/Bupivacaine`) & Ngộ Độc Thuốc Tê Toàn Thân (`LAST`) (Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nhũ tương lipid `Intralipid)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân biệt hội chứng Serotonin vs hội chứng an thần kinh ác tính trên ca cấp cứu tâm thần
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân biệt hội chứng Serotonin vs hội chứng an thần kinh ác tính trên ca cấp cứu tâm thần; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã – lệ thuộc của BZD
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân biệt hội chứng Serotonin vs hội chứng an thần kinh ác tính trên ca cấp cứu tâm thần
- Sản phẩm đầu ra tự kiểm chứng: Phân biệt hội chứng Serotonin vs hội chứng an thần kinh ác tính trên ca cấp cứu tâm thần

**Tags:** #med03_clinical_pharmacology_therapeutics #day28 #ssri_snri #hoi_chung_serotonin

---

## Day 29 — Thuốc Tê Tại Chỗ (`Lidocaine/Bupivacaine`) & Ngộ Độc Thuốc Tê Toàn Thân (`LAST`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nhũ tương lipid `Intralipid 20%`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (`Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần): Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và; Day 26 (Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ): Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ; Day 27 (Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)): Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ; Day 28 (Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine`): Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã –
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Đặc Điểm Dược Lý Ở Trẻ Sơ Sinh/Trẻ Em (`mg/kg`) & Người Cao Tuổi (`Tiêu Chuẩn Beers`) (Thay đổi tỷ lệ nước/mỡ, men gan chưa trưởng thành ở sơ sinh và nguy cơ đa thuốc (`Polypharmacy`) người già)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ nhận diện và các bước xử trí khẩn cấp `LAST` khi thực hiện gây tê tiểu phẫu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ nhận diện và các bước xử trí khẩn cấp `LAST` khi thực hiện gây tê tiểu phẫu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuốc Tê Tại Chỗ (`Lidocaine/Bupivacaine`) & Ngộ Độc Thuốc Tê Toàn Thân (`LAST`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nhũ tương lipid `Intralipid 20%`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ nhận diện và các bước xử trí khẩn cấp `LAST` khi thực hiện gây tê tiểu phẫu
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ nhận diện và các bước xử trí khẩn cấp `LAST` khi thực hiện gây tê tiểu phẫu

**Tags:** #med03_clinical_pharmacology_therapeutics #day29 #thuoc_te #last_intralipid

---

## Day 30 — Đặc Điểm Dược Lý Ở Trẻ Sơ Sinh/Trẻ Em (`mg/kg`) & Người Cao Tuổi (`Tiêu Chuẩn Beers`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay đổi tỷ lệ nước/mỡ, men gan chưa trưởng thành ở sơ sinh và nguy cơ đa thuốc (`Polypharmacy`) người già
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ): Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ; Day 27 (Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)): Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ; Day 28 (Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine`): Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã –; Day 29 (Thuốc Tê Tại Chỗ (`Lidocaine/Bupivacaine`) & Ngộ Độc Thuốc Tê Toàn Thân (`LAST`)): Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nhũ tươ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Tương Tác Thuốc Kinh Điển Qua `CYP450` (Cảm Ứng vs Ức Chế), `P-gp` & Hội Chứng Kéo Dài Khoảng `QT` (Nhóm cảm ứng mạnh (`Rifampicin/Carbamazepine`) làm mất tác dụng thuốc tránh thai/Warfarin; nhóm ức chế (`Azole/Clarithro)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist rà soát đơn thuốc giảm thiểu nhóm thuốc kháng cholinergic trên người trên 65 tuổi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist rà soát đơn thuốc giảm thiểu nhóm thuốc kháng cholinergic trên người trên 65 tuổi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay đổi tỷ lệ nước/mỡ, men gan chưa trưởng thành ở sơ sinh và nguy cơ đa thuốc (`Polypharmacy`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đặc Điểm Dược Lý Ở Trẻ Sơ Sinh/Trẻ Em (`mg/kg`) & Người Cao Tuổi (`Tiêu Chuẩn Beers`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay đổi tỷ lệ nước/mỡ, men gan chưa trưởng thành ở sơ sinh và nguy cơ đa thuốc (`Polypharmacy`) người già
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist rà soát đơn thuốc giảm thiểu nhóm thuốc kháng cholinergic trên người trên 65 tuổi
- Sản phẩm đầu ra tự kiểm chứng: Checklist rà soát đơn thuốc giảm thiểu nhóm thuốc kháng cholinergic trên người trên 65 tuổi

**Tags:** #med03_clinical_pharmacology_therapeutics #day30 #duoc_ly_nhi #tieu_chuan_beers

---

## Day 31 — Tương Tác Thuốc Kinh Điển Qua `CYP450` (Cảm Ứng vs Ức Chế), `P-gp` & Hội Chứng Kéo Dài Khoảng `QT`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhóm cảm ứng mạnh (`Rifampicin/Carbamazepine`) làm mất tác dụng thuốc tránh thai/Warfarin; nhóm ức chế (`Azole/Clarithromycin`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)): Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ; Day 28 (Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine`): Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã –; Day 29 (Thuốc Tê Tại Chỗ (`Lidocaine/Bupivacaine`) & Ngộ Độc Thuốc Tê Toàn Thân (`LAST`)): Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nhũ tươ; Day 30 (Đặc Điểm Dược Lý Ở Trẻ Sơ Sinh/Trẻ Em (`mg/kg`) & Người Cao Tuổi (`Tiêu Chuẩn Beers`)): Thay đổi tỷ lệ nước/mỡ, men gan chưa trưởng thành ở sơ sinh và nguy cơ đa thuốc (`Polypharmacy`) ngư
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập tra cứu và gỡ bỏ 5 cặp tương tác thuốc nguy hiểm trong 1 đơn thuốc đa chuyên khoa
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập tra cứu và gỡ bỏ 5 cặp tương tác thuốc nguy hiểm trong 1 đơn thuốc đa chuyên khoa; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhóm cảm ứng mạnh (`Rifampicin/Carbamazepine`) làm mất tác dụng thuốc tránh thai/Warfarin; nhóm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tương Tác Thuốc Kinh Điển Qua `CYP450` (Cảm Ứng vs Ức Chế), `P-gp` & Hội Chứng Kéo Dài Khoảng `QT`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhóm cảm ứng mạnh (`Rifampicin/Carbamazepine`) làm mất tác dụng thuốc tránh thai/Warfarin
- Bài 2: nhóm ức chế (`Azole/Clarithromycin`)
- Sản phẩm đầu ra tự kiểm chứng: Bài tập tra cứu và gỡ bỏ 5 cặp tương tác thuốc nguy hiểm trong 1 đơn thuốc đa chuyên khoa

**Tags:** #med03_clinical_pharmacology_therapeutics #day31 #tuong_tac_thuoc #cyp450

---

## Day 32 — Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu `Nikolsky` trong `SJS/TEN`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược (Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương khớp gia truyền)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình xử lý ngay khi nghi ngờ phản ứng dị ứng thuốc nặng niêm mạc – da
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình xử lý ngay khi nghi ngờ phản ứng dị ứng thuốc nặng niêm mạc – da; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu `Nikolsky` trong `SJS/TEN`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình xử lý ngay khi nghi ngờ phản ứng dị ứng thuốc nặng niêm mạc – da
- Sản phẩm đầu ra tự kiểm chứng: Quy trình xử lý ngay khi nghi ngờ phản ứng dị ứng thuốc nặng niêm mạc – da

**Tags:** #med03_clinical_pharmacology_therapeutics #day32 #adr #canh_giac_duoc

---

## Day 33 — Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương khớp gia truyền
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược): Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng (Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và hướng dẫn uống)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ca lâm sàng suy thượng thận kiểu Cushing do dùng thuốc nam/thuốc gia truyền không rõ nguồn gốc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ca lâm sàng suy thượng thận kiểu Cushing do dùng thuốc nam/thuốc gia truyền không rõ nguồn gốc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương khớp gia truyền
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ca lâm sàng suy thượng thận kiểu Cushing do dùng thuốc nam/thuốc gia truyền không rõ nguồn gốc
- Sản phẩm đầu ra tự kiểm chứng: Ca lâm sàng suy thượng thận kiểu Cushing do dùng thuốc nam/thuốc gia truyền không rõ nguồn gốc

**Tags:** #med03_clinical_pharmacology_therapeutics #day33 #tuong_tac_otc #corticoid_gia_truyen

---

## Day 34 — Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và hướng dẫn uống
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược): Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu; Day 33 (Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược): Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm (Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSAID gây hoại tử cơ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực hành bắt lỗi 8 sai sót cài sẵn trong 1 đơn thuốc đa bệnh lý (THA + ĐTĐ + Đau khớp)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực hành bắt lỗi 8 sai sót cài sẵn trong 1 đơn thuốc đa bệnh lý (THA + ĐTĐ + Đau khớp); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và hướng dẫn uống
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thực hành bắt lỗi 8 sai sót cài sẵn trong 1 đơn thuốc đa bệnh lý (THA + ĐTĐ + Đau khớp)
- Sản phẩm đầu ra tự kiểm chứng: Thực hành bắt lỗi 8 sai sót cài sẵn trong 1 đơn thuốc đa bệnh lý (THA + ĐTĐ + Đau khớp)

**Tags:** #med03_clinical_pharmacology_therapeutics #day34 #tham_dinh_don_thuoc #an_toan_ke_don

---

## Day 35 — Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSAID gây hoại tử cơ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược): Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu; Day 33 (Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược): Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương k; Day 34 (Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng): Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa (`NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`, `Glucagon`, `Methy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Checklist 6 thói quen kê đơn rủi ro cao cần loại bỏ ngay từ năm lâm sàng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Checklist 6 thói quen kê đơn rủi ro cao cần loại bỏ ngay từ năm lâm sàng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSAID gây hoại tử cơ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Checklist 6 thói quen kê đơn rủi ro cao cần loại bỏ ngay từ năm lâm sàng
- Sản phẩm đầu ra tự kiểm chứng: Checklist 6 thói quen kê đơn rủi ro cao cần loại bỏ ngay từ năm lâm sàng

**Tags:** #med03_clinical_pharmacology_therapeutics #day35 #bay_ke_don #duoc_lam_sang

---

## Day 36 — Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`, `Glucagon`, `Methylene Blue`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược): Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu; Day 33 (Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược): Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương k; Day 34 (Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng): Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và h; Day 35 (Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm): Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSA
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn (Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền thận)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tra cứu nhanh cơ chế và chỉ định an toàn 10 thuốc giải độc thiết yếu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tra cứu nhanh cơ chế và chỉ định an toàn 10 thuốc giải độc thiết yếu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluco
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`, `Glucagon`, `Methylene Blue`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tra cứu nhanh cơ chế và chỉ định an toàn 10 thuốc giải độc thiết yếu
- Sản phẩm đầu ra tự kiểm chứng: Bảng tra cứu nhanh cơ chế và chỉ định an toàn 10 thuốc giải độc thiết yếu

**Tags:** #med03_clinical_pharmacology_therapeutics #day36 #thuoc_giai_doc #antidote

---

## Day 37 — Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền thận
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược): Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương k; Day 34 (Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng): Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và h; Day 35 (Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm): Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSA; Day 36 (Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa): `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B` (Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ biện luận phác đồ kháng sinh kinh nghiệm và kế hoạch xuống thang
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ biện luận phác đồ kháng sinh kinh nghiệm và kế hoạch xuống thang; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền thận
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ biện luận phác đồ kháng sinh kinh nghiệm và kế hoạch xuống thang
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ biện luận phác đồ kháng sinh kinh nghiệm và kế hoạch xuống thang

**Tags:** #med03_clinical_pharmacology_therapeutics #day37 #capstone #med03_cap1_khang_sinh

---

## Day 38 — Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng): Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và h; Day 35 (Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm): Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSA; Day 36 (Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa): `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`; Day 37 (Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn): Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT` (Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều chỉnh liều an toàn suy gan – suy thận hoàn chỉnh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều chỉnh liều an toàn suy gan – suy thận hoàn chỉnh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều chỉnh liều an toàn suy gan – suy thận hoàn chỉnh
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều chỉnh liều an toàn suy gan – suy thận hoàn chỉnh

**Tags:** #med03_clinical_pharmacology_therapeutics #day38 #capstone #med03_cap2_chinh_lieu

---

## Day 39 — Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an toàn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm): Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSA; Day 36 (Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa): `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`; Day 37 (Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn): Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền ; Day 38 (Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`): Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Capstone K03 (4/6): Lập Kế Hoạch Giảm Đau Đa Mô Thức & Lộ Trình Giảm Liều Corticoid (Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng thận)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo hiệu chỉnh đơn thuốc chuẩn dược lâm sàng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo hiệu chỉnh đơn thuốc chuẩn dược lâm sàng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an toàn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo hiệu chỉnh đơn thuốc chuẩn dược lâm sàng
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo hiệu chỉnh đơn thuốc chuẩn dược lâm sàng

**Tags:** #med03_clinical_pharmacology_therapeutics #day39 #capstone #med03_cap3_sua_don

---

## Day 40 — Capstone K03 (4/6): Lập Kế Hoạch Giảm Đau Đa Mô Thức & Lộ Trình Giảm Liều Corticoid
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng thận
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa): `NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`; Day 37 (Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn): Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền ; Day 38 (Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`): Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý; Day 39 (Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT`): Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Capstone K03 (5/6): Sàng Lọc An Toàn Thuốc Cho Phụ Nữ Mang Thai & Cho Con Bú (Thay thế thuốc hạ áp, kháng sinh, tuyến giáp và chống động kinh từ nhóm nguy cơ cao sang lựa chọn an toàn thai kỳ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phác đồ chuyển tiếp giảm liều từng tuần kèm theo dõi dấu hiệu cảnh báo
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phác đồ chuyển tiếp giảm liều từng tuần kèm theo dõi dấu hiệu cảnh báo; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K03 (4/6): Lập Kế Hoạch Giảm Đau Đa Mô Thức & Lộ Trình Giảm Liều Corticoid
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng thận
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phác đồ chuyển tiếp giảm liều từng tuần kèm theo dõi dấu hiệu cảnh báo
- Sản phẩm đầu ra tự kiểm chứng: Phác đồ chuyển tiếp giảm liều từng tuần kèm theo dõi dấu hiệu cảnh báo

**Tags:** #med03_clinical_pharmacology_therapeutics #day40 #capstone #med03_cap4_corticoid

---

## Day 41 — Capstone K03 (5/6): Sàng Lọc An Toàn Thuốc Cho Phụ Nữ Mang Thai & Cho Con Bú
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế thuốc hạ áp, kháng sinh, tuyến giáp và chống động kinh từ nhóm nguy cơ cao sang lựa chọn an toàn thai kỳ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn): Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền ; Day 38 (Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`): Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý; Day 39 (Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT`): Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an t; Day 40 (Capstone K03 (4/6): Lập Kế Hoạch Giảm Đau Đa Mô Thức & Lộ Trình Giảm Liều Corticoid): Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng thận
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Capstone K03 (6/6): Phân Tầng Xử Trí Khi Bệnh Nhân Xuất Hiện Phản Ứng Thuốc Nghi Ngờ `SJS` vs Phản Vệ (Tách phác đồ ngưng ngay thuốc thủ phạm, đánh giá đường thở và chuyển tuyến hồi sức chuyên sâu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng chuyển đổi đơn thuốc an toàn thai kỳ đa chuyên khoa
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng chuyển đổi đơn thuốc an toàn thai kỳ đa chuyên khoa; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế thuốc hạ áp, kháng sinh, tuyến giáp và chống động kinh từ nhóm nguy cơ cao sang lựa ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K03 (5/6): Sàng Lọc An Toàn Thuốc Cho Phụ Nữ Mang Thai & Cho Con Bú
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế thuốc hạ áp, kháng sinh, tuyến giáp và chống động kinh từ nhóm nguy cơ cao sang lựa chọn an toàn thai kỳ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng chuyển đổi đơn thuốc an toàn thai kỳ đa chuyên khoa
- Sản phẩm đầu ra tự kiểm chứng: Bảng chuyển đổi đơn thuốc an toàn thai kỳ đa chuyên khoa

**Tags:** #med03_clinical_pharmacology_therapeutics #day41 #capstone #med03_cap5_thai_ky

---

## Day 42 — Capstone K03 (6/6): Phân Tầng Xử Trí Khi Bệnh Nhân Xuất Hiện Phản Ứng Thuốc Nghi Ngờ `SJS` vs Phản Vệ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`) | Chương: Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn | Unit: Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách phác đồ ngưng ngay thuốc thủ phạm, đánh giá đường thở và chuyển tuyến hồi sức chuyên sâu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`): Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý; Day 39 (Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT`): Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an t; Day 40 (Capstone K03 (4/6): Lập Kế Hoạch Giảm Đau Đa Mô Thức & Lộ Trình Giảm Liều Corticoid): Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng thận; Day 41 (Capstone K03 (5/6): Sàng Lọc An Toàn Thuốc Cho Phụ Nữ Mang Thai & Cho Con Bú): Thay thế thuốc hạ áp, kháng sinh, tuyến giáp và chống động kinh từ nhóm nguy cơ cao sang lựa chọn an
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lưu đồ xử trí phản ứng thuốc nặng tại tuyến cơ sở
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lưu đồ xử trí phản ứng thuốc nặng tại tuyến cơ sở; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách phác đồ ngưng ngay thuốc thủ phạm, đánh giá đường thở và chuyển tuyến hồi sức chuyên sâu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone K03 (6/6): Phân Tầng Xử Trí Khi Bệnh Nhân Xuất Hiện Phản Ứng Thuốc Nghi Ngờ `SJS` vs Phản Vệ
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách phác đồ ngưng ngay thuốc thủ phạm, đánh giá đường thở và chuyển tuyến hồi sức chuyên sâu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lưu đồ xử trí phản ứng thuốc nặng tại tuyến cơ sở
- Sản phẩm đầu ra tự kiểm chứng: Lưu đồ xử trí phản ứng thuốc nặng tại tuyến cơ sở

**Tags:** #med03_clinical_pharmacology_therapeutics #day42 #capstone #med03_cap6_adr

---
