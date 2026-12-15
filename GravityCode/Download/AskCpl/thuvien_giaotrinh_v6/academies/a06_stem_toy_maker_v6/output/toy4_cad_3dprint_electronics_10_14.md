# Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi)

> **Mã khóa:** `toy4_cad_3dprint_electronics_10_14` · **Tổng số ngày:** 68 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** toy3_automata_physics_optics_6_10
> **Mục tiêu:** Bước nhảy vọt sang kỷ nguyên Maker số hóa qua 68 ngày: vẽ CAD 3D tham số xuất được cả in 3D lẫn bản cắt gỗ thay thế, chuẩn hóa dung sai ngàm Snap-Fit & cơ cấu đàn hồi nguyên khối, lập trình máy trạng thái không chặn trên Arduino/ESP32, tích hợp NeoPixel/OLED/NFC/IMU, điều khiển không dây ESP-NOW và chế tạo Đấu trường Robot Cứu hộ.

> **Lưu ý môi trường / an toàn:** Sử dụng FreeCAD/Onshape miễn phí (gia công bằng máy in 3D PLA hoặc cưa lọng gỗ Balsa/Plywood thay thế theo bản vẽ 1:1), ESP32/Arduino Nano, nguồn 5V có BMS.

# Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi)

## Day 1 — Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi vẽ vỏ bọc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau (Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hình dày bất kỳ làm ph)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bản vẽ 2D ràng buộc kín và khối gá lắp mô-tơ chuẩn kích thước
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bản vẽ 2D ràng buộc kín và khối gá lắp mô-tơ chuẩn kích thước; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi vẽ vỏ bọc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bản vẽ 2D ràng buộc kín và khối gá lắp mô-tơ chuẩn kích thước
- Sản phẩm đầu ra tự kiểm chứng: Bộ bản vẽ 2D ràng buộc kín và khối gá lắp mô-tơ chuẩn kích thước

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day1 #vernier_caliper_01mm #fully_constrained_sketch

---

## Day 2 — Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hình dày bất kỳ làm phương án thay thế phổ thông
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`): Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi vẽ vỏ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt (Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp; kèm cách đóng chốt gỗ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình hộp bánh răng tham số tự co giãn theo độ dày vật liệu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình hộp bánh răng tham số tự co giãn theo độ dày vật liệu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hình dày bất kỳ làm phương án thay thế phổ thông
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình hộp bánh răng tham số tự co giãn theo độ dày vật liệu
- Sản phẩm đầu ra tự kiểm chứng: Mô hình hộp bánh răng tham số tự co giãn theo độ dày vật liệu

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day2 #parametric_variable_table #material_agnostic_cad

---

## Day 3 — Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp; kèm cách đóng chốt gỗ xuyên lòng tăng bền gấp 5 lần
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`): Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi vẽ vỏ; Day 2 (Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau): Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do (Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tại nhà)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mẫu thử kéo gãy so sánh hướng in dọc vs hướng in ngang
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mẫu thử kéo gãy so sánh hướng in dọc vs hướng in ngang; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp
- Bài 2: kèm cách đóng chốt gỗ xuyên lòng tăng bền gấp 5 lần
- Sản phẩm đầu ra tự kiểm chứng: Bộ mẫu thử kéo gãy so sánh hướng in dọc vs hướng in ngang

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day3 #fdm_layer_anisotropy #print_orientation_strength

---

## Day 4 — Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tại nhà
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`): Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi vẽ vỏ; Day 2 (Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau): Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hì; Day 3 (Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt): Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp; kè
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp (Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren nóng vẫn vặn mở trăm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thanh chuẩn kiểm tra 6 cấp độ dung sai lắp ghép trục–lỗ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thanh chuẩn kiểm tra 6 cấp độ dung sai lắp ghép trục–lỗ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia cô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tại nhà
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thanh chuẩn kiểm tra 6 cấp độ dung sai lắp ghép trục–lỗ
- Sản phẩm đầu ra tự kiểm chứng: Thanh chuẩn kiểm tra 6 cấp độ dung sai lắp ghép trục–lỗ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day4 #fit_tolerance_gauge #press_vs_clearance_fit

---

## Day 5 — Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren nóng vẫn vặn mở trăm lần không tuột
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`): Đo thực tế đường kính mô-tơ, ốc M3, vòng bi `608ZZ` để dựng thư viện linh kiện chuẩn trước khi vẽ vỏ; Day 2 (Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau): Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hì; Day 3 (Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt): Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp; kè; Day 4 (Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do): Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà (Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bản đốt gỗ xâu dây đàn hồi )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hộp vỏ điều khiển đóng ngàm Snap-Fit kết hợp hốc đai ốc M3 âm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hộp vỏ điều khiển đóng ngàm Snap-Fit kết hợp hốc đai ốc M3 âm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren nóng vẫn vặn mở trăm lần không tuột
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hộp vỏ điều khiển đóng ngàm Snap-Fit kết hợp hốc đai ốc M3 âm
- Sản phẩm đầu ra tự kiểm chứng: Hộp vỏ điều khiển đóng ngàm Snap-Fit kết hợp hốc đai ốc M3 âm

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day5 #cantilever_snap_fit_math #captive_m3_nut_slot

---

## Day 6 — Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bản đốt gỗ xâu dây đàn hồi thay thế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau): Giải pháp kỳ diệu giúp cùng 1 tệp thiết kế vừa xuất in 3D được vừa trải phẳng cắt gỗ Balsa/bìa mô hì; Day 3 (Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt): Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp; kè; Day 4 (Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do): Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tạ; Day 5 (Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp): Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Cơ Cấu Đàn Hồi Nguyên Khối Không Khớp Bản Lề Không Ma Sát (`Compliant Mechanisms`): Kẹp Gắp Vi Chuyển & Nút Bấm Nảy Lò Xo Liền Thân (Thay thế 5 chi tiết lò xo – chốt – tay đòn rời bằng 1 mảnh dẻo biến dạng trong giới hạn đàn hồi không bao giờ cần tra dầ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình chú cá / thằn lằn 12 đốt khớp động uốn lượn mềm mại
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình chú cá / thằn lằn 12 đốt khớp động uốn lượn mềm mại; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bản đốt gỗ xâu dây đàn hồi thay thế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình chú cá / thằn lằn 12 đốt khớp động uốn lượn mềm mại
- Sản phẩm đầu ra tự kiểm chứng: Mô hình chú cá / thằn lằn 12 đốt khớp động uốn lượn mềm mại

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day6 #print_in_place_cone_joint #support_free_overhang_45

---

## Day 7 — Cơ Cấu Đàn Hồi Nguyên Khối Không Khớp Bản Lề Không Ma Sát (`Compliant Mechanisms`): Kẹp Gắp Vi Chuyển & Nút Bấm Nảy Lò Xo Liền Thân
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế 5 chi tiết lò xo – chốt – tay đòn rời bằng 1 mảnh dẻo biến dạng trong giới hạn đàn hồi không bao giờ cần tra dầu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt): Chốt chịu uốn bắt buộc phải nằm ngang theo thớ sợi nhựa đùn chứ không bao giờ dựng đứng tách lớp; kè; Day 4 (Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do): Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tạ; Day 5 (Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp): Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren ; Day 6 (Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà): Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bản đốt
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Tích Hợp Vòng Bi Thép Phổ Thông Giá Rẻ `608ZZ` (Vòng Bi Ván Trượt `8×22×7mm`) Vào Khung Gỗ / Nhựa Giảm Ma Sát Lên Tốc Độ Quay Hàng Nghìn Vòng (Rửa sạch mỡ đặc nhà máy trong vòng bi để con quay hồi chuyển (`Gyroscope Toy`) giữ thăng bằng đứng thẳng trên đầu bút su)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ cấu kẹp gắp chính xác và lẫy bắn bi đàn hồi nguyên khối
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ cấu kẹp gắp chính xác và lẫy bắn bi đàn hồi nguyên khối; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế 5 chi tiết lò xo – chốt – tay đòn rời bằng 1 mảnh dẻo biến dạng trong giới hạn đàn hồi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Cấu Đàn Hồi Nguyên Khối Không Khớp Bản Lề Không Ma Sát (`Compliant Mechanisms`): Kẹp Gắp Vi Chuyển & Nút Bấm Nảy Lò Xo Liền Thân
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế 5 chi tiết lò xo – chốt – tay đòn rời bằng 1 mảnh dẻo biến dạng trong giới hạn đàn hồi không bao giờ cần tra dầu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ cấu kẹp gắp chính xác và lẫy bắn bi đàn hồi nguyên khối
- Sản phẩm đầu ra tự kiểm chứng: Cơ cấu kẹp gắp chính xác và lẫy bắn bi đàn hồi nguyên khối

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day7 #compliant_flexure_hinge #monolithic_spring_latch

---

## Day 8 — Tích Hợp Vòng Bi Thép Phổ Thông Giá Rẻ `608ZZ` (Vòng Bi Ván Trượt `8×22×7mm`) Vào Khung Gỗ / Nhựa Giảm Ma Sát Lên Tốc Độ Quay Hàng Nghìn Vòng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rửa sạch mỡ đặc nhà máy trong vòng bi để con quay hồi chuyển (`Gyroscope Toy`) giữ thăng bằng đứng thẳng trên đầu bút suốt 3 phút
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do): Không đoán mò khe hở: một mảnh thử 15 phút cho biết chính xác thông số vàng của thiết bị gia công tạ; Day 5 (Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp): Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren ; Day 6 (Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà): Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bản đốt; Day 7 (Cơ Cấu Đàn Hồi Nguyên Khối Không Khớp Bản Lề Không Ma Sát (`Compliant Mechanisms`): Kẹp Gắp Vi Chuyển & Nút Bấm Nảy Lò Xo Liền Thân): Thay thế 5 chi tiết lò xo – chốt – tay đòn rời bằng 1 mảnh dẻo biến dạng trong giới hạn đàn hồi khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Ôn Tập Nửa Đầu Chương 1: Danh Mục Kiểm Tra Thiết Kế `DFM` (Không Cần Giàn Đỡ Thừa, Đúng Chiều Thớ Chịu Lực, Có Vát Chân `Fillet` & Chuẩn Dung Sai) (Rà soát bản vẽ 3D sạch lỗi hình học trước khi xuất gia công cơ khí)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Con quay hồi chuyển Gyroscope khung bảo vệ dùng vòng bi 608ZZ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Con quay hồi chuyển Gyroscope khung bảo vệ dùng vòng bi 608ZZ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rửa sạch mỡ đặc nhà máy trong vòng bi để con quay hồi chuyển (`Gyroscope Toy`) giữ thăng bằng đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Vòng Bi Thép Phổ Thông Giá Rẻ `608ZZ` (Vòng Bi Ván Trượt `8×22×7mm`) Vào Khung Gỗ / Nhựa Giảm Ma Sát Lên Tốc Độ Quay Hàng Nghìn Vòng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rửa sạch mỡ đặc nhà máy trong vòng bi để con quay hồi chuyển (`Gyroscope Toy`) giữ thăng bằng đứng thẳng trên đầu bút suốt 3 phút
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Con quay hồi chuyển Gyroscope khung bảo vệ dùng vòng bi 608ZZ
- Sản phẩm đầu ra tự kiểm chứng: Con quay hồi chuyển Gyroscope khung bảo vệ dùng vòng bi 608ZZ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day8 #608_skate_bearing_fit #gyroscopic_precession_toy

---

## Day 9 — Ôn Tập Nửa Đầu Chương 1: Danh Mục Kiểm Tra Thiết Kế `DFM` (Không Cần Giàn Đỡ Thừa, Đúng Chiều Thớ Chịu Lực, Có Vát Chân `Fillet` & Chuẩn Dung Sai)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rà soát bản vẽ 3D sạch lỗi hình học trước khi xuất gia công cơ khí
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp): Bố trí khe đặt hạt đai ốc vuông M3 trượt ngang vào hốc (`Captive Nut Slot`) không cần mỏ hàn ép ren ; Day 6 (Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà): Sử dụng mặt nón đôi đối đầu góc 45 độ tự đỡ không cần giàn chống (`Zero Support`) hoặc phiên bản đốt; Day 7 (Cơ Cấu Đàn Hồi Nguyên Khối Không Khớp Bản Lề Không Ma Sát (`Compliant Mechanisms`): Kẹp Gắp Vi Chuyển & Nút Bấm Nảy Lò Xo Liền Thân): Thay thế 5 chi tiết lò xo – chốt – tay đòn rời bằng 1 mảnh dẻo biến dạng trong giới hạn đàn hồi khôn; Day 8 (Tích Hợp Vòng Bi Thép Phổ Thông Giá Rẻ `608ZZ` (Vòng Bi Ván Trượt `8×22×7mm`) Vào Khung Gỗ / Nhựa Giảm Ma Sát Lên Tốc Độ Quay Hàng Nghìn Vòng): Rửa sạch mỡ đặc nhà máy trong vòng bi để con quay hồi chuyển (`Gyroscope Toy`) giữ thăng bằng đứng t
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng quy chuẩn thiết kế chi tiết cơ khí đồ chơi thông minh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng quy chuẩn thiết kế chi tiết cơ khí đồ chơi thông minh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rà soát bản vẽ 3D sạch lỗi hình học trước khi xuất gia công cơ khí
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Danh Mục Kiểm Tra Thiết Kế `DFM` (Không Cần Giàn Đỡ Thừa, Đúng Chiều Thớ Chịu Lực, Có Vát Chân `Fillet` & Chuẩn Dung Sai)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát bản vẽ 3D sạch lỗi hình học trước khi xuất gia công cơ khí
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng quy chuẩn thiết kế chi tiết cơ khí đồ chơi thông minh
- Sản phẩm đầu ra tự kiểm chứng: Bảng quy chuẩn thiết kế chi tiết cơ khí đồ chơi thông minh

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day9 #review #dfm_3d_cad_checklist #snapfit_compliant_design

---

## Day 10 — Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản xuất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ (Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình phần cứng' bản nhạc )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 40 thanh dầm kỹ thuật bước lỗ 8mm và chốt nối nhanh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 40 thanh dầm kỹ thuật bước lỗ 8mm và chốt nối nhanh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản xuất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 40 thanh dầm kỹ thuật bước lỗ 8mm và chốt nối nhanh
- Sản phẩm đầu ra tự kiểm chứng: Bộ 40 thanh dầm kỹ thuật bước lỗ 8mm và chốt nối nhanh

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day10 #8mm_pitch_technic_beams #rapid_kinematic_prototyping

---

## Day 11 — Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình phần cứng' bản nhạc yêu thích
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh): Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản xuất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot (Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hộp nhạc trống chốt tháo cắm đổi bài hát như máy tính cơ khí cổ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hộp nhạc trống chốt tháo cắm đổi bài hát như máy tính cơ khí cổ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình phần cứng' bản nhạc yêu thích
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hộp nhạc trống chốt tháo cắm đổi bài hát như máy tính cơ khí cổ
- Sản phẩm đầu ra tự kiểm chứng: Hộp nhạc trống chốt tháo cắm đổi bài hát như máy tính cơ khí cổ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day11 #programmable_peg_cylinder #mechanical_music_sequencer

---

## Day 12 — Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh): Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản xuất; Day 11 (Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ): Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm) (Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọng bóng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cụm hộp giảm tốc Cycloidal lắp vừa đầu mô-tơ N20 / Stepper nhỏ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cụm hộp giảm tốc Cycloidal lắp vừa đầu mô-tơ N20 / Stepper nhỏ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cụm hộp giảm tốc Cycloidal lắp vừa đầu mô-tơ N20 / Stepper nhỏ
- Sản phẩm đầu ra tự kiểm chứng: Cụm hộp giảm tốc Cycloidal lắp vừa đầu mô-tơ N20 / Stepper nhỏ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day12 #cycloidal_disc_reducer #high_torque_robot_joint

---

## Day 13 — Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọng bóng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh): Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản xuất; Day 11 (Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ): Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình ; Day 12 (Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot): Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi (Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật sống)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bàn Pinball cơ học gỗ–Acrylic hoàn chỉnh có bộ đếm điểm bánh cóc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bàn Pinball cơ học gỗ–Acrylic hoàn chỉnh có bộ đếm điểm bánh cóc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọng bóng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bàn Pinball cơ học gỗ–Acrylic hoàn chỉnh có bộ đếm điểm bánh cóc
- Sản phẩm đầu ra tự kiểm chứng: Bàn Pinball cơ học gỗ–Acrylic hoàn chỉnh có bộ đếm điểm bánh cóc

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day13 #tabletop_pinball_flippers #dead_zone_free_playfield

---

## Day 14 — Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật sống
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh): Dựng thử một cơ cấu tay gắp mới chỉ trong 10 phút từ bộ thanh lỗ và bánh răng tiêu chuẩn tự sản xuất; Day 11 (Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ): Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình ; Day 12 (Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot): Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt; Day 13 (Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)): Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Màn Hình Hiển Thị Số `7 Thanh Cơ Học (Mechanical 7-Segment Display)` Điều Khiển Bằng Một Trục Cam Duy Nhất Có Rãnh Mã Hóa Nhị Phân Cho Các Số `0–9` (Xoay nhẹ núm cam 1 nấc là 7 thanh lật màu Trắng/Đen đồng loạt bật mở hiển thị con số tiếp theo không tốn một giọt điện)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thú cơ khí 8 chân chạy bằng cánh buồm quạt gió
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thú cơ khí 8 chân chạy bằng cánh buồm quạt gió; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật sống
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thú cơ khí 8 chân chạy bằng cánh buồm quạt gió
- Sản phẩm đầu ra tự kiểm chứng: Thú cơ khí 8 chân chạy bằng cánh buồm quạt gió

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day14 #wind_driven_walker #turbine_to_leg_geartrain

---

## Day 15 — Màn Hình Hiển Thị Số `7 Thanh Cơ Học (Mechanical 7-Segment Display)` Điều Khiển Bằng Một Trục Cam Duy Nhất Có Rãnh Mã Hóa Nhị Phân Cho Các Số `0–9`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xoay nhẹ núm cam 1 nấc là 7 thanh lật màu Trắng/Đen đồng loạt bật mở hiển thị con số tiếp theo không tốn một giọt điện
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ): Mỗi hàng lỗ trên trống tương ứng một phách nhạc, mỗi cột tương ứng một nốt — học sinh tự 'lập trình ; Day 12 (Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot): Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt; Day 13 (Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)): Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọ; Day 14 (Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi): Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật sống
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Kết Cấu Gấp Triển Khai Không Gian Lấy Cảm Hứng Từ Vệ Tinh `Miura-Ori Origami` Bằng Tấm Nhựa Mỏng / Vải Ép Giữa Hai Lớp Đóng Mở Trong 1 Giây (Thu gọn tấm khiên / mái vòm rộng 50cm vào lòng bàn tay chỉ bằng một động tác kéo hai góc chéo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun chữ số 7 thanh lật cơ khí bằng trục cam mã hóa
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun chữ số 7 thanh lật cơ khí bằng trục cam mã hóa; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xoay nhẹ núm cam 1 nấc là 7 thanh lật màu Trắng/Đen đồng loạt bật mở hiển thị con số tiếp theo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Màn Hình Hiển Thị Số `7 Thanh Cơ Học (Mechanical 7-Segment Display)` Điều Khiển Bằng Một Trục Cam Duy Nhất Có Rãnh Mã Hóa Nhị Phân Cho Các Số `0–9`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xoay nhẹ núm cam 1 nấc là 7 thanh lật màu Trắng/Đen đồng loạt bật mở hiển thị con số tiếp theo không tốn một giọt điện
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun chữ số 7 thanh lật cơ khí bằng trục cam mã hóa
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun chữ số 7 thanh lật cơ khí bằng trục cam mã hóa

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day15 #cam_encoded_7segment #mechanical_digital_readout

---

## Day 16 — Kết Cấu Gấp Triển Khai Không Gian Lấy Cảm Hứng Từ Vệ Tinh `Miura-Ori Origami` Bằng Tấm Nhựa Mỏng / Vải Ép Giữa Hai Lớp Đóng Mở Trong 1 Giây
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thu gọn tấm khiên / mái vòm rộng 50cm vào lòng bàn tay chỉ bằng một động tác kéo hai góc chéo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot): Khám phá cơ cấu giảm tốc dùng trong robot công nghiệp thực thụ với các con lăn tròn phân tải êm mượt; Day 13 (Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)): Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọ; Day 14 (Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi): Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật sống; Day 15 (Màn Hình Hiển Thị Số `7 Thanh Cơ Học (Mechanical 7-Segment Display)` Điều Khiển Bằng Một Trục Cam Duy Nhất Có Rãnh Mã Hóa Nhị Phân Cho Các Số `0–9`): Xoay nhẹ núm cam 1 nấc là 7 thanh lật màu Trắng/Đen đồng loạt bật mở hiển thị con số tiếp theo không
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Ôn Tập Chương 1: Hoàn Thiện Kỹ Năng Phối Hợp Vật Liệu Lai (`Gỗ Cứng Vững Cho Khung Lớn + Chi Tiết CAD/In 3D Cho Cam/Bánh Răng Phức Tạp + Vòng Bi Thép`) (Triết lý thiết kế thông minh: không in 3D những tấm phẳng lớn mất 8 tiếng khi cắt tấm gỗ mất 3 phút!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình tấm pin vệ tinh gấp mở đồng bộ kiểu Miura-Ori
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình tấm pin vệ tinh gấp mở đồng bộ kiểu Miura-Ori; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thu gọn tấm khiên / mái vòm rộng 50cm vào lòng bàn tay chỉ bằng một động tác kéo hai góc chéo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Cấu Gấp Triển Khai Không Gian Lấy Cảm Hứng Từ Vệ Tinh `Miura-Ori Origami` Bằng Tấm Nhựa Mỏng / Vải Ép Giữa Hai Lớp Đóng Mở Trong 1 Giây
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thu gọn tấm khiên / mái vòm rộng 50cm vào lòng bàn tay chỉ bằng một động tác kéo hai góc chéo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình tấm pin vệ tinh gấp mở đồng bộ kiểu Miura-Ori
- Sản phẩm đầu ra tự kiểm chứng: Mô hình tấm pin vệ tinh gấp mở đồng bộ kiểu Miura-Ori

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day16 #miura_ori_deployable #rigid_foldable_geometry

---

## Day 17 — Ôn Tập Chương 1: Hoàn Thiện Kỹ Năng Phối Hợp Vật Liệu Lai (`Gỗ Cứng Vững Cho Khung Lớn + Chi Tiết CAD/In 3D Cho Cam/Bánh Răng Phức Tạp + Vòng Bi Thép`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) | Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Triết lý thiết kế thông minh: không in 3D những tấm phẳng lớn mất 8 tiếng khi cắt tấm gỗ mất 3 phút!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)): Tối ưu góc nghiêng mặt bàn `6.5°` và vị trí tay đập để bóng luôn lăn kịch tính không có vùng chết đọ; Day 14 (Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi): Đặt trước quạt bàn gia đình là cỗ máy tự sải bước tiến về phía trước uyển chuyển như sinh vật sống; Day 15 (Màn Hình Hiển Thị Số `7 Thanh Cơ Học (Mechanical 7-Segment Display)` Điều Khiển Bằng Một Trục Cam Duy Nhất Có Rãnh Mã Hóa Nhị Phân Cho Các Số `0–9`): Xoay nhẹ núm cam 1 nấc là 7 thanh lật màu Trắng/Đen đồng loạt bật mở hiển thị con số tiếp theo không; Day 16 (Kết Cấu Gấp Triển Khai Không Gian Lấy Cảm Hứng Từ Vệ Tinh `Miura-Ori Origami` Bằng Tấm Nhựa Mỏng / Vải Ép Giữa Hai Lớp Đóng Mở Trong 1 Giây): Thu gọn tấm khiên / mái vòm rộng 50cm vào lòng bàn tay chỉ bằng một động tác kéo hai góc chéo
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng quy tắc phối hợp đa vật liệu tối ưu thời gian và độ bền
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng quy tắc phối hợp đa vật liệu tối ưu thời gian và độ bền; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Triết lý thiết kế thông minh: không in 3D những tấm phẳng lớn mất 8 tiếng khi cắt tấm gỗ mất 3
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Chương 1: Hoàn Thiện Kỹ Năng Phối Hợp Vật Liệu Lai (`Gỗ Cứng Vững Cho Khung Lớn + Chi Tiết CAD/In 3D Cho Cam/Bánh Răng Phức Tạp + Vòng Bi Thép`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triết lý thiết kế thông minh: không in 3D những tấm phẳng lớn mất 8 tiếng khi cắt tấm gỗ mất 3 phút!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng quy tắc phối hợp đa vật liệu tối ưu thời gian và độ bền
- Sản phẩm đầu ra tự kiểm chứng: Bảng quy tắc phối hợp đa vật liệu tối ưu thời gian và độ bền

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day17 #review #hybrid_wood_3dprint #cycloidal_pinball_cad

---

# Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi)

## Day 18 — Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS; cách đo dòng tiêu thụ thực tế bằng đồng hồ vạn năng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`) (Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây người chơi nhấn nút)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun hộp nguồn chuẩn 5V có công tắc nguồn, cầu chì và mạch bảo vệ pin
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun hộp nguồn chuẩn 5V có công tắc nguồn, cầu chì và mạch bảo vệ pin; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS; cách đo dòng tiêu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS
- Bài 2: cách đo dòng tiêu thụ thực tế bằng đồng hồ vạn năng
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun hộp nguồn chuẩn 5V có công tắc nguồn, cầu chì và mạch bảo vệ pin

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day18 #lithium_bms_protection #multimeter_current_check

---

## Day 19 — Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây người chơi nhấn nút
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`): Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS; cách đo dòng tiêu thụ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên) (Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone Ring Game`))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mã nền máy trạng thái không chặn cho đồ chơi điện tử
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mã nền máy trạng thái không chặn cho đồ chơi điện tử; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây người chơi nhấn nút
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mã nền máy trạng thái không chặn cho đồ chơi điện tử
- Sản phẩm đầu ra tự kiểm chứng: Khung mã nền máy trạng thái không chặn cho đồ chơi điện tử

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day19 #non_blocking_millis_fsm #button_debounce_filter

---

## Day 20 — Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone Ring Game`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`): Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS; cách đo dòng tiêu thụ ; Day 19 (Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)): Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây ngườ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước) (Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trò chơi vòng tròn ánh sáng phản xạ nhanh đóng hộp gỗ–Acrylic
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trò chơi vòng tròn ánh sáng phản xạ nhanh đóng hộp gỗ–Acrylic; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone Ring Game`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trò chơi vòng tròn ánh sáng phản xạ nhanh đóng hộp gỗ–Acrylic
- Sản phẩm đầu ra tự kiểm chứng: Trò chơi vòng tròn ánh sáng phản xạ nhanh đóng hộp gỗ–Acrylic

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day20 #ws2812b_neopixel_ring #arcade_cyclone_reflex_game

---

## Day 21 — Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`): Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS; cách đo dòng tiêu thụ ; Day 19 (Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)): Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây ngườ; Day 20 (Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)): Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`) (Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung vị khử nhiễu nhảy vọt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hộp trò chơi trí nhớ âm thanh ánh sáng 4 nút bấm lớn chuyên nghiệp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hộp trò chơi trí nhớ âm thanh ánh sáng 4 nút bấm lớn chuyên nghiệp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hộp trò chơi trí nhớ âm thanh ánh sáng 4 nút bấm lớn chuyên nghiệp
- Sản phẩm đầu ra tự kiểm chứng: Hộp trò chơi trí nhớ âm thanh ánh sáng 4 nút bấm lớn chuyên nghiệp

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day21 #simon_memory_sequencer #eeprom_highscore_save

---

## Day 22 — Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung vị khử nhiễu nhảy vọt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`): Cảnh báo tuyệt đối không dùng cell pin Lithium trần không có mạch bảo vệ BMS; cách đo dòng tiêu thụ ; Day 19 (Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)): Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây ngườ; Day 20 (Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)): Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone; Day 21 (Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)): Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini (Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần cứng `attachInterrupt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Nhạc cụ không chạm Optical Theremin hiển thị cột đèn LED theo cao độ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Nhạc cụ không chạm Optical Theremin hiển thị cột đèn LED theo cao độ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung vị khử nhiễu nhảy vọt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Nhạc cụ không chạm Optical Theremin hiển thị cột đèn LED theo cao độ
- Sản phẩm đầu ra tự kiểm chứng: Nhạc cụ không chạm Optical Theremin hiển thị cột đèn LED theo cao độ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day22 #vl53l0x_tof_theremin #median_sensor_filtering

---

## Day 23 — Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần cứng `attachInterrupt`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)): Giúp robot vừa nháy đèn hiệu ứng mượt 60Hz, vừa phát nhạc, vừa phản hồi tức khắc ngay mili-giây ngườ; Day 20 (Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)): Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone; Day 21 (Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)): Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn; Day 22 (Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)): Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung (Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát hiện cú lắc tay vượt ngưỡ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cổng vòm đo tốc độ xe đua đồ chơi và bảng điểm bóng rổ điện tử
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cổng vòm đo tốc độ xe đua đồ chơi và bảng điểm bóng rổ điện tử; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần cứng `attachInterrupt`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cổng vòm đo tốc độ xe đua đồ chơi và bảng điểm bóng rổ điện tử
- Sản phẩm đầu ra tự kiểm chứng: Cổng vòm đo tốc độ xe đua đồ chơi và bảng điểm bóng rổ điện tử

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day23 #dual_beam_speed_trap #hardware_interrupt_counter

---

## Day 24 — Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát hiện cú lắc tay vượt ngưỡng `2g`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)): Lập trình vòng sáng đuổi nhau tăng tốc cho trò chơi phản xạ bấm dừng đúng điểm vàng (`Arcade Cyclone; Day 21 (Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)): Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn; Day 22 (Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)): Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung v; Day 23 (Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini): Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Đầu Đọc Thẻ Từ Không Chạm `RFID RC522 / NFC` Kết Hợp Mô-Đun Phát Nhạc Thẻ Nhớ `DFPlayer Mini`: Chế Tạo Hộp Loa Kể Chuyện Đặt Tượng Gỗ Lên Là Hát (`Toniebox DIY`) (Đặt chú thỏ gỗ có gắn thẻ NFC dưới đáy lên mặt hộp là tự phát đúng truyện cổ tích của chú thỏ đó, nhấc ra tự tạm dừng nh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khối xúc xắc gỗ ma thuật hiện chấm LED khi lắc và gõ nhẹ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khối xúc xắc gỗ ma thuật hiện chấm LED khi lắc và gõ nhẹ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát hiện cú lắc tay vượt ngưỡng `2g`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khối xúc xắc gỗ ma thuật hiện chấm LED khi lắc và gõ nhẹ
- Sản phẩm đầu ra tự kiểm chứng: Khối xúc xắc gỗ ma thuật hiện chấm LED khi lắc và gõ nhẹ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day24 #mpu6050_shake_tilt #complementary_angle_filter

---

## Day 25 — Đầu Đọc Thẻ Từ Không Chạm `RFID RC522 / NFC` Kết Hợp Mô-Đun Phát Nhạc Thẻ Nhớ `DFPlayer Mini`: Chế Tạo Hộp Loa Kể Chuyện Đặt Tượng Gỗ Lên Là Hát (`Toniebox DIY`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt chú thỏ gỗ có gắn thẻ NFC dưới đáy lên mặt hộp là tự phát đúng truyện cổ tích của chú thỏ đó, nhấc ra tự tạm dừng nhớ vị trí!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)): Lưu kỷ lục điểm cao nhất vào bộ nhớ `EEPROM / LittleFS` không mất đi khi tắt công tắc nguồn; Day 22 (Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)): Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung v; Day 23 (Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini): Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần c; Day 24 (Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung): Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát hiện 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Màn Hình Đồ Họa `OLED 0.96" / 1.3" I2C` (`128×64` Khung Đệm Khung Hình): Tự Chế Tạo Máy Chơi Game Cầm Tay Vỏ Gỗ Chơi `Snake, Pong & Space Dodge` (Lập trình vòng lặp trò chơi 60 FPS, vẽ bitmap nhân vật pixel nhỏ và tạo âm thanh 8-bit hoài cổ qua còi thụ động `Piezo`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hộp loa gỗ kể chuyện tương tác bằng tượng gỗ NFC không màn hình
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hộp loa gỗ kể chuyện tương tác bằng tượng gỗ NFC không màn hình; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt chú thỏ gỗ có gắn thẻ NFC dưới đáy lên mặt hộp là tự phát đúng truyện cổ tích của chú thỏ đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đầu Đọc Thẻ Từ Không Chạm `RFID RC522 / NFC` Kết Hợp Mô-Đun Phát Nhạc Thẻ Nhớ `DFPlayer Mini`: Chế Tạo Hộp Loa Kể Chuyện Đặt Tượng Gỗ Lên Là Hát (`Toniebox DIY`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt chú thỏ gỗ có gắn thẻ NFC dưới đáy lên mặt hộp là tự phát đúng truyện cổ tích của chú thỏ đó, nhấc ra tự tạm dừng nhớ vị trí!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hộp loa gỗ kể chuyện tương tác bằng tượng gỗ NFC không màn hình
- Sản phẩm đầu ra tự kiểm chứng: Hộp loa gỗ kể chuyện tương tác bằng tượng gỗ NFC không màn hình

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day25 #nfc_figurine_jukebox #dfplayer_mp3_control

---

## Day 26 — Màn Hình Đồ Họa `OLED 0.96" / 1.3" I2C` (`128×64` Khung Đệm Khung Hình): Tự Chế Tạo Máy Chơi Game Cầm Tay Vỏ Gỗ Chơi `Snake, Pong & Space Dodge`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lập trình vòng lặp trò chơi 60 FPS, vẽ bitmap nhân vật pixel nhỏ và tạo âm thanh 8-bit hoài cổ qua còi thụ động `Piezo`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)): Ánh xạ mượt khoảng cách bàn tay từ 5cm–50cm sang thang âm ngũ cung hoặc toàn cung kèm bộ lọc trung v; Day 23 (Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini): Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần c; Day 24 (Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung): Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát hiện ; Day 25 (Đầu Đọc Thẻ Từ Không Chạm `RFID RC522 / NFC` Kết Hợp Mô-Đun Phát Nhạc Thẻ Nhớ `DFPlayer Mini`: Chế Tạo Hộp Loa Kể Chuyện Đặt Tượng Gỗ Lên Là Hát (`Toniebox DIY`)): Đặt chú thỏ gỗ có gắn thẻ NFC dưới đáy lên mặt hộp là tự phát đúng truyện cổ tích của chú thỏ đó, nh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Cảm Ứng Điện Dung Chạm Tay (`ESP32 Touch Pins / MPR121`): Biến 8 Miếng Gỗ Dán Đồng Lá Hoặc Hoa Quả Đặt Trên Bàn Thành Đàn Piano & Bộ Trống Điện Tử (Tự động hiệu chuẩn ngưỡng điện dung nền lúc khởi động để chạm nhẹ đầu ngón tay là phát hợp âm nhạy bén)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Máy chơi game bỏ túi vỏ gỗ khắc đẹp tự lập trình từ A–Z
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Máy chơi game bỏ túi vỏ gỗ khắc đẹp tự lập trình từ A–Z; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lập trình vòng lặp trò chơi 60 FPS, vẽ bitmap nhân vật pixel nhỏ và tạo âm thanh 8-bit hoài cổ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Màn Hình Đồ Họa `OLED 0.96" / 1.3" I2C` (`128×64` Khung Đệm Khung Hình): Tự Chế Tạo Máy Chơi Game Cầm Tay Vỏ Gỗ Chơi `Snake, Pong & Space Dodge`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập trình vòng lặp trò chơi 60 FPS, vẽ bitmap nhân vật pixel nhỏ và tạo âm thanh 8-bit hoài cổ qua còi thụ động `Piezo`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Máy chơi game bỏ túi vỏ gỗ khắc đẹp tự lập trình từ A–Z
- Sản phẩm đầu ra tự kiểm chứng: Máy chơi game bỏ túi vỏ gỗ khắc đẹp tự lập trình từ A–Z

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day26 #oled_ssd1306_handheld #retro_pixel_game_loop

---

## Day 27 — Cảm Ứng Điện Dung Chạm Tay (`ESP32 Touch Pins / MPR121`): Biến 8 Miếng Gỗ Dán Đồng Lá Hoặc Hoa Quả Đặt Trên Bàn Thành Đàn Piano & Bộ Trống Điện Tử
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động hiệu chuẩn ngưỡng điện dung nền lúc khởi động để chạm nhẹ đầu ngón tay là phát hợp âm nhạy bén
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini): Đo thời gian xe cắt qua 2 tia hồng ngoại cách nhau 50mm với độ chính xác micro-giây bằng ngắt phần c; Day 24 (Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung): Kết hợp bộ lọc bù (`Complementary Filter`) tính góc nghiêng Roll/Pitch mượt không trôi và phát hiện ; Day 25 (Đầu Đọc Thẻ Từ Không Chạm `RFID RC522 / NFC` Kết Hợp Mô-Đun Phát Nhạc Thẻ Nhớ `DFPlayer Mini`: Chế Tạo Hộp Loa Kể Chuyện Đặt Tượng Gỗ Lên Là Hát (`Toniebox DIY`)): Đặt chú thỏ gỗ có gắn thẻ NFC dưới đáy lên mặt hộp là tự phát đúng truyện cổ tích của chú thỏ đó, nh; Day 26 (Màn Hình Đồ Họa `OLED 0.96" / 1.3" I2C` (`128×64` Khung Đệm Khung Hình): Tự Chế Tạo Máy Chơi Game Cầm Tay Vỏ Gỗ Chơi `Snake, Pong & Space Dodge`): Lập trình vòng lặp trò chơi 60 FPS, vẽ bitmap nhân vật pixel nhỏ và tạo âm thanh 8-bit hoài cổ qua c
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đàn cảm ứng chạm trên mặt gỗ mỏng giấu mạch đồng mặt dưới
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đàn cảm ứng chạm trên mặt gỗ mỏng giấu mạch đồng mặt dưới; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động hiệu chuẩn ngưỡng điện dung nền lúc khởi động để chạm nhẹ đầu ngón tay là phát hợp âm n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cảm Ứng Điện Dung Chạm Tay (`ESP32 Touch Pins / MPR121`): Biến 8 Miếng Gỗ Dán Đồng Lá Hoặc Hoa Quả Đặt Trên Bàn Thành Đàn Piano & Bộ Trống Điện Tử
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động hiệu chuẩn ngưỡng điện dung nền lúc khởi động để chạm nhẹ đầu ngón tay là phát hợp âm nhạy bén
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đàn cảm ứng chạm trên mặt gỗ mỏng giấu mạch đồng mặt dưới
- Sản phẩm đầu ra tự kiểm chứng: Bảng đàn cảm ứng chạm trên mặt gỗ mỏng giấu mạch đồng mặt dưới

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day27 #capacitive_touch_piano #baseline_auto_calibration

---

## Day 28 — Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm rồi giảm tốc dừng mềm như cơ tay thật
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi (Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình Hộp Vô Dụng Hài Hước (`Useless Box`) có 5 tính cách thò tay tắt công tắc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình Hộp Vô Dụng Hài Hước (`Useless Box`) có 5 tính cách thò tay tắt công tắc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm rồi giảm tốc dừng mềm như cơ tay thật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình Hộp Vô Dụng Hài Hước (`Useless Box`) có 5 tính cách thò tay tắt công tắc
- Sản phẩm đầu ra tự kiểm chứng: Mô hình Hộp Vô Dụng Hài Hước (`Useless Box`) có 5 tính cách thò tay tắt công tắc

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day28 #cubic_easing_servo #personality_useless_box

---

## Day 29 — Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)): Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm rồi g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối (Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng vận tốc hai bánh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cụm mắt cơ điện tử biểu cảm gắn trong nhân vật cú mèo gỗ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cụm mắt cơ điện tử biểu cảm gắn trong nhân vật cú mèo gỗ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cụm mắt cơ điện tử biểu cảm gắn trong nhân vật cú mèo gỗ
- Sản phẩm đầu ra tự kiểm chứng: Cụm mắt cơ điện tử biểu cảm gắn trong nhân vật cú mèo gỗ

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day29 #animatronic_eyeball_rig #interactive_gaze_tracking

---

## Day 30 — Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng vận tốc hai bánh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)): Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm rồi g; Day 29 (Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi): Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư (So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đen mượt như tay đua )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung gầm xe robot 2 bánh dẫn động vi sai đi thẳng chính xác từng xăng-ti-mét
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung gầm xe robot 2 bánh dẫn động vi sai đi thẳng chính xác từng xăng-ti-mét; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng
- Bài 2: dùng vòng phản hồi đếm xung cân bằng vận tốc hai bánh
- Sản phẩm đầu ra tự kiểm chứng: Khung gầm xe robot 2 bánh dẫn động vi sai đi thẳng chính xác từng xăng-ti-mét

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day30 #tb6612fng_mosfet_driver #quadrature_encoder_sync

---

## Day 31 — Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đen mượt như tay đua thực thụ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)): Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm rồi g; Day 29 (Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi): Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên; Day 30 (Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối): Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng vận t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`) (Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r sin θ)`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Xe robot dò line thuật toán PD hoàn thành sa bàn số 8 phức tạp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Xe robot dò line thuật toán PD hoàn thành sa bàn số 8 phức tạp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đen mượt như tay đua thực thụ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Xe robot dò line thuật toán PD hoàn thành sa bàn số 8 phức tạp
- Sản phẩm đầu ra tự kiểm chứng: Xe robot dò line thuật toán PD hoàn thành sa bàn số 8 phức tạp

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day31 #pd_line_following_robot #weighted_ir_array_error

---

## Day 32 — Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r sin θ)`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)): Thay vì ra lệnh nhảy góc tức thời từ 0° sang 90° làm gãy bánh răng nhựa, cho Servo tăng tốc êm rồi g; Day 29 (Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi): Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên; Day 30 (Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối): Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng vận t; Day 31 (Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư): So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`) (Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi gói tin cấu trúc nh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trạm quét Sonar để bàn hiển thị vật thể quanh phòng theo thời gian thực
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trạm quét Sonar để bàn hiển thị vật thể quanh phòng theo thời gian thực; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r sin θ)`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trạm quét Sonar để bàn hiển thị vật thể quanh phòng theo thời gian thực
- Sản phẩm đầu ra tự kiểm chứng: Trạm quét Sonar để bàn hiển thị vật thể quanh phòng theo thời gian thực

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day32 #polar_to_cartesian_sonar #oled_radar_visualizer

---

## Day 33 — Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi gói tin cấu trúc nhị phân có kiểm tổng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi): Kết hợp cảm biến khoảng cách để đôi mắt liếc nhìn theo bàn tay người đối diện và chớp mắt ngạc nhiên; Day 30 (Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối): Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng vận t; Day 31 (Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư): So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đ; Day 32 (Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)): Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng) (Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất cao hơn 35%)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tay cầm điều khiển từ xa vỏ gỗ Ergonomic dùng chung cho mọi mô hình xe/thuyền
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tay cầm điều khiển từ xa vỏ gỗ Ergonomic dùng chung cho mọi mô hình xe/thuyền; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi gói tin cấu trúc nhị phân có kiểm tổng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tay cầm điều khiển từ xa vỏ gỗ Ergonomic dùng chung cho mọi mô hình xe/thuyền
- Sản phẩm đầu ra tự kiểm chứng: Bộ tay cầm điều khiển từ xa vỏ gỗ Ergonomic dùng chung cho mọi mô hình xe/thuyền

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day33 #esp_now_low_latency_rc #joystick_deadzone_mixing

---

## Day 34 — Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất cao hơn 35%
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối): Hai mô-tơ giống hệt nhau cấp cùng PWM vẫn chạy lệch vòng; dùng vòng phản hồi đếm xung cân bằng vận t; Day 31 (Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư): So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đ; Day 32 (Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)): Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r ; Day 33 (Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)): Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin) (Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp vai–khuỷu để đầu bú)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình bông hoa hướng dương công nghệ tự xoay mặt đón nguồn sáng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình bông hoa hướng dương công nghệ tự xoay mặt đón nguồn sáng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất cao hơn 35%
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình bông hoa hướng dương công nghệ tự xoay mặt đón nguồn sáng
- Sản phẩm đầu ra tự kiểm chứng: Mô hình bông hoa hướng dương công nghệ tự xoay mặt đón nguồn sáng

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day34 #quadrant_ldr_sun_tracker #closed_loop_phototropism

---

## Day 35 — Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp vai–khuỷu để đầu bút vẽ chính xác trên giấy
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư): So sánh kiểu rẽ trái/phải giật cục (`Bang-Bang`) với bộ điều khiển `PD` tính sai số trọng tâm vạch đ; Day 32 (Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)): Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r ; Day 33 (Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)): Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi; Day 34 (Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)): Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!) (Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238` gắn trên huy hiệu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cánh tay vẽ 2 khớp phẳng tự động ký tên và vẽ hình học trên thiệp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cánh tay vẽ 2 khớp phẳng tự động ký tên và vẽ hình học trên thiệp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp vai–khuỷu để đầu bút vẽ chính xác trên giấy
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cánh tay vẽ 2 khớp phẳng tự động ký tên và vẽ hình học trên thiệp
- Sản phẩm đầu ra tự kiểm chứng: Cánh tay vẽ 2 khớp phẳng tự động ký tên và vẽ hình học trên thiệp

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day35 #planar_2link_ik_cosine #brachiograph_pen_plotter

---

## Day 36 — Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238` gắn trên huy hiệu ngực có thanh máu LED
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)): Giúp học sinh hiểu trực quan phép đổi tọa độ cực `(r, θ)` sang tọa độ màn hình `(x = r cos θ, y = r ; Day 33 (Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)): Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi; Day 34 (Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)): Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất; Day 35 (Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)): Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu (Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính xác 60 viên mỗi phú)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cặp gậy phép thuật / thiết bị gắn ngực vận động ngoài trời dùng sóng điều khiển TV an toàn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cặp gậy phép thuật / thiết bị gắn ngực vận động ngoài trời dùng sóng điều khiển TV an toàn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238` gắn trên huy hiệu ngực có thanh máu LED
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cặp gậy phép thuật / thiết bị gắn ngực vận động ngoài trời dùng sóng điều khiển TV an toàn
- Sản phẩm đầu ra tự kiểm chứng: Cặp gậy phép thuật / thiết bị gắn ngực vận động ngoài trời dùng sóng điều khiển TV an toàn

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day36 #38khz_modulated_ir_game #zero_laser_eye_safe_tag

---

## Day 37 — Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính xác 60 viên mỗi phút
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)): Đọc cần gạt tương tự hai trục (`Dual Analog Joystick`), hiệu chuẩn vùng chết tâm (`Deadzone`) và gửi; Day 34 (Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)): Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất; Day 35 (Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)): Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp; Day 36 (Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)): Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo (Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot gỗ/nhựa co đúng ngón )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Máy phân loại bi 5 màu tự động hiển thị bộ đếm từng màu trên OLED
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Máy phân loại bi 5 màu tự động hiển thị bộ đếm từng màu trên OLED; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính xác 60 viên mỗi phút
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Máy phân loại bi 5 màu tự động hiển thị bộ đếm từng màu trên OLED
- Sản phẩm đầu ra tự kiểm chứng: Máy phân loại bi 5 màu tự động hiển thị bộ đếm từng màu trên OLED

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day37 #tcs34725_rgb_classifier #servo_carousel_feeder

---

## Day 38 — Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot gỗ/nhựa co đúng ngón đó
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)): Hễ bóng vách ngăn đổ lệch về bên nào là Servo nhích nhẹ đưa tấm pin vuông góc tia sáng thu công suất; Day 35 (Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)): Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp; Day 36 (Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)): Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238; Day 37 (Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu): Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi (Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 chu kỳ rồi tự ngủ ti)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình bàn tay cơ sinh học 5 ngón điều khiển từ xa qua găng tay cảm biến
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình bàn tay cơ sinh học 5 ngón điều khiển từ xa qua găng tay cảm biến; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay ro
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot gỗ/nhựa co đúng ngón đó
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình bàn tay cơ sinh học 5 ngón điều khiển từ xa qua găng tay cảm biến
- Sản phẩm đầu ra tự kiểm chứng: Mô hình bàn tay cơ sinh học 5 ngón điều khiển từ xa qua găng tay cảm biến

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day38 #tendon_actuated_fingers #teleoperated_flex_glove

---

## Day 39 — Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 chu kỳ rồi tự ngủ tiết kiệm pin
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)): Nhập tọa độ hình ngôi sao/chữ viết, vi điều khiển giải phương trình lượng giác tìm góc quay hai khớp; Day 36 (Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)): Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238; Day 37 (Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu): Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính; Day 38 (Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo): Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`) (Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại 2 chân đồng trần nha)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tháp lăn bi để bàn tự động ngủ chờ và đánh thức thông minh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tháp lăn bi để bàn tự động ngủ chờ và đánh thức thông minh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 chu kỳ rồi tự ngủ tiết kiệm pin
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tháp lăn bi để bàn tự động ngủ chờ và đánh thức thông minh
- Sản phẩm đầu ra tự kiểm chứng: Tháp lăn bi để bàn tự động ngủ chờ và đánh thức thông minh

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day39 #28byj48_stepper_precision #presence_triggered_wakeup

---

## Day 40 — Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại 2 chân đồng trần nhanh rỉ sét
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)): Phát mã gói tin `NEC IR` qua đèn LED hồng ngoại thấu kính hội tụ nhẹ và thu bằng mắt nhận `TSOP38238; Day 37 (Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu): Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính; Day 38 (Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo): Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot g; Day 39 (Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi): Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`) (Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, lùi và vẫy tay chào)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chú robot chậu cây đồng hành bàn học nhắc uống nước và nghỉ mắt 25 phút
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chú robot chậu cây đồng hành bàn học nhắc uống nước và nghỉ mắt 25 phút; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại 2 chân đồng trần nhanh rỉ sét
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chú robot chậu cây đồng hành bàn học nhắc uống nước và nghỉ mắt 25 phút
- Sản phẩm đầu ra tự kiểm chứng: Chú robot chậu cây đồng hành bàn học nhắc uống nước và nghỉ mắt 25 phút

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day40 #capacitive_moisture_pet #pomodoro_desk_companion

---

## Day 41 — Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, lùi và vẫy tay chào
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu): Đọc giá trị chuẩn hóa `R, G, B, Clear` trong buồng che sáng chống nhiễu đèn phòng và phân loại chính; Day 38 (Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo): Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot g; Day 39 (Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi): Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 ; Day 40 (Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)): Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than (Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất công suất gặp đường đấ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chú robot 4 chân nhỏ gọn điều khiển không dây qua tay cầm ESP-NOW
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chú robot 4 chân nhỏ gọn điều khiển không dây qua tay cầm ESP-NOW; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, lùi và vẫy tay chào
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chú robot 4 chân nhỏ gọn điều khiển không dây qua tay cầm ESP-NOW
- Sản phẩm đầu ra tự kiểm chứng: Chú robot 4 chân nhỏ gọn điều khiển không dây qua tay cầm ESP-NOW

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day41 #quadruped_crawl_gait #four_servo_spider_bot

---

## Day 42 — Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất công suất gặp đường đất tín hiệu tại 1 điểm hình sao
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo): Dùng biến trở trượt / cầu phân áp gắn trên găng tay vải để người chơi co ngón nào là bàn tay robot g; Day 39 (Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi): Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 ; Day 40 (Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)): Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại ; Day 41 (Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)): Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện (Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn hoặc đế bắt vít có đánh n)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thực hành khử sạch lỗi treo/khởi động lại trên mạch cơ điện tử
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thực hành khử sạch lỗi treo/khởi động lại trên mạch cơ điện tử; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất công suất gặp đường đất tín hiệu tại 1 điểm hình sao
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thực hành khử sạch lỗi treo/khởi động lại trên mạch cơ điện tử
- Sản phẩm đầu ra tự kiểm chứng: Phòng thực hành khử sạch lỗi treo/khởi động lại trên mạch cơ điện tử

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day42 #motor_brownout_decoupling #star_grounding_flyback

---

## Day 43 — Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn hoặc đế bắt vít có đánh nhãn từng chân
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi): Chỉ khi người chơi thả viên bi vào phễu đón thì cảm biến quang mới đánh thức động cơ nâng bi chạy 1 ; Day 40 (Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)): Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại ; Day 41 (Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)): Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, ; Day 42 (Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than): Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất cô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch (Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ chơi dễ dàng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tiêu chuẩn hoàn thiện nội thất dây dẫn và vỏ máy cho đồ chơi thông minh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tiêu chuẩn hoàn thiện nội thất dây dẫn và vỏ máy cho đồ chơi thông minh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi
- Bài 2: chuyển sang bo mạch đục lỗ hàn gọn hoặc đế bắt vít có đánh nhãn từng chân
- Sản phẩm đầu ra tự kiểm chứng: Tiêu chuẩn hoàn thiện nội thất dây dẫn và vỏ máy cho đồ chơi thông minh

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day43 #cable_strain_relief_knot #perfboard_modular_headers

---

## Day 44 — Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ chơi dễ dàng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)): Sử dụng cảm biến độ ẩm đất điện dung chống ăn mòn điện phân (`Capacitive Soil Sensor`) thay vì loại ; Day 41 (Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)): Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, ; Day 42 (Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than): Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất cô; Day 43 (Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện): Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn hoặc 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày (Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức dậy ngay trong 50ms)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Giao diện bảng điều chỉnh tham số đồ chơi ngoại tuyến chạy ngay trên trình duyệt
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Giao diện bảng điều chỉnh tham số đồ chơi ngoại tuyến chạy ngay trên trình duyệt; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ chơi dễ dàng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Giao diện bảng điều chỉnh tham số đồ chơi ngoại tuyến chạy ngay trên trình duyệt
- Sản phẩm đầu ra tự kiểm chứng: Giao diện bảng điều chỉnh tham số đồ chơi ngoại tuyến chạy ngay trên trình duyệt

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day44 #webserial_json_config #user_customizable_firmware

---

## Day 45 — Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức dậy ngay trong 50ms
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)): Lập bảng pha sin lệch nhau giữ luôn có ít nhất 3 điểm tựa ổn định trọng tâm để chú robot bước tiến, ; Day 42 (Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than): Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất cô; Day 43 (Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện): Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn hoặc ; Day 44 (Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch): Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`) (Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại toàn bộ mạch)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun quản lý tự động ngủ tiết kiệm 95% dung lượng pin
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun quản lý tự động ngủ tiết kiệm 95% dung lượng pin; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức dậy ngay trong 50ms
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun quản lý tự động ngủ tiết kiệm 95% dung lượng pin
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun quản lý tự động ngủ tiết kiệm 95% dung lượng pin

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day45 #deep_sleep_wakeup_pin #battery_runtime_budget

---

## Day 46 — Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại toàn bộ mạch
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than): Hàn tụ gốm `100nF` sát hai cực mô-tơ triệt nhiễu cao tần, thêm tụ hóa đầu nguồn và tách đường đất cô; Day 43 (Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện): Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn hoặc ; Day 44 (Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch): Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ; Day 45 (Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày): Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau (Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phân loại màu trong 10 )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu hồ sơ kỹ thuật phần cứng – phần mềm chuẩn Maker
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu hồ sơ kỹ thuật phần cứng – phần mềm chuẩn Maker; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại toàn bộ mạch
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu hồ sơ kỹ thuật phần cứng – phần mềm chuẩn Maker
- Sản phẩm đầu ra tự kiểm chứng: Mẫu hồ sơ kỹ thuật phần cứng – phần mềm chuẩn Maker

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day46 #wiring_schematic_documentation #open_hardware_bom_pack

---

## Day 47 — Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phân loại màu trong 10 giây tự nhận diện!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện): Không để búi dây cắm Breadboard lỏng lẻo bên trong đồ chơi; chuyển sang bo mạch đục lỗ hàn gọn hoặc ; Day 44 (Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch): Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ; Day 45 (Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày): Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức; Day 46 (Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)): Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại to
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí (Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám mây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khối điều khiển trung tâm chuẩn hóa giác cắm chống cắm ngược
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khối điều khiển trung tâm chuẩn hóa giác cắm chống cắm ngược; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phân loại màu trong 10 giây tự nhận diện!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khối điều khiển trung tâm chuẩn hóa giác cắm chống cắm ngược
- Sản phẩm đầu ra tự kiểm chứng: Khối điều khiển trung tâm chuẩn hóa giác cắm chống cắm ngược

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day47 #modular_smart_controller #keyed_jst_connector_bus

---

## Day 48 — Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám mây
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch): Giao thức lệnh văn bản JSON đơn giản qua cổng USB giúp bạn bè/người chơi tùy biến cá nhân hóa món đồ; Day 45 (Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày): Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức; Day 46 (Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)): Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại to; Day 47 (Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau): Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động (Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt kịp thời bảo vệ dây d)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cặp Đũa chỉ huy cử chỉ không dây mở chốt Servo hộp kho báu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cặp Đũa chỉ huy cử chỉ không dây mở chốt Servo hộp kho báu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám mây
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cặp Đũa chỉ huy cử chỉ không dây mở chốt Servo hộp kho báu
- Sản phẩm đầu ra tự kiểm chứng: Cặp Đũa chỉ huy cử chỉ không dây mở chốt Servo hộp kho báu

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day48 #imu_gesture_recognition #wireless_treasure_chest

---

## Day 49 — Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt kịp thời bảo vệ dây dẫn hay không
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày): Tự động tắt dải đèn NeoPixel và đưa chip đi ngủ sau 3 phút không có ai chạm nút, bấm nút bất kỳ thức; Day 46 (Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)): Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại to; Day 47 (Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau): Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phâ; Day 48 (Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí): Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW` (Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình kiểm thử chịu lỗi kẹt cơ khí và quá nhiệt điện tử
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình kiểm thử chịu lỗi kẹt cơ khí và quá nhiệt điện tử; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt kịp thời bảo vệ dây dẫn hay không
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình kiểm thử chịu lỗi kẹt cơ khí và quá nhiệt điện tử
- Sản phẩm đầu ra tự kiểm chứng: Quy trình kiểm thử chịu lỗi kẹt cơ khí và quá nhiệt điện tử

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day49 #motor_stall_current_test #thermal_touch_limit_45c

---

## Day 50 — Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)): Giúp lưu trữ kiến thức khoa học để 2 năm sau mở ra sửa chữa hoặc nâng cấp chỉ mất 5 phút hiểu lại to; Day 47 (Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau): Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phâ; Day 48 (Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí): Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám ; Day 49 (Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động): Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)' (Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm điểm và phân loại kiệ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đề chẩn đoán và thiết kế hệ thống cơ điện tử đồ chơi thông minh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đề chẩn đoán và thiết kế hệ thống cơ điện tử đồ chơi thông minh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đề chẩn đoán và thiết kế hệ thống cơ điện tử đồ chơi thông minh
- Sản phẩm đầu ra tự kiểm chứng: Bộ đề chẩn đoán và thiết kế hệ thống cơ điện tử đồ chơi thông minh

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day50 #review #mechatronics_cad_esp32 #non_blocking_robotics

---

## Day 51 — Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm điểm và phân loại kiện hàng màu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau): Không phải mua 5 vi điều khiển cho 5 món đồ chơi: rút viên gạch trung tâm từ Xe đua cắm sang Bàn phâ; Day 48 (Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí): Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám ; Day 49 (Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động): Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt k; Day 50 (Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`): Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh (Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương tiện nào sẵn có)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản đặc tả hệ thống, sơ đồ khối điện tử và phân bổ chân GPIO không xung đột
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản đặc tả hệ thống, sơ đồ khối điện tử và phân bổ chân GPIO không xung đột; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm điểm và phân loại kiện hàng màu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản đặc tả hệ thống, sơ đồ khối điện tử và phân bổ chân GPIO không xung đột
- Sản phẩm đầu ra tự kiểm chứng: Bản đặc tả hệ thống, sơ đồ khối điện tử và phân bổ chân GPIO không xung đột

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day51 #capstone #rescue_bot_arena_spec

---

## Day 52 — Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương tiện nào sẵn có
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 48 (Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí): Thuật toán so khớp mẫu chuyển động đơn giản chạy ngay trên vi điều khiển 8-bit/32-bit không cần đám ; Day 49 (Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động): Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt k; Day 50 (Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`): Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày; Day 51 (Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'): Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo` (Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuột)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trọn bộ bản vẽ CAD 3D và bản trải phẳng khung gầm robot
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trọn bộ bản vẽ CAD 3D và bản trải phẳng khung gầm robot; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương tiện nào sẵn có
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trọn bộ bản vẽ CAD 3D và bản trải phẳng khung gầm robot
- Sản phẩm đầu ra tự kiểm chứng: Trọn bộ bản vẽ CAD 3D và bản trải phẳng khung gầm robot

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day52 #capstone #parametric_chassis_cad

---

## Day 53 — Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuột
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 49 (Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động): Kiểm tra thực tế trường hợp kẹt cứng trục động cơ (`Stall Current`) xem cầu chì tự phục hồi có cắt k; Day 50 (Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`): Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày; Day 51 (Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'): Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm đ; Day 52 (Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh): Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu) (Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển vững vàng 100%)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cụm cánh tay gắp 2 bậc tự do lắp khớp đầu xe robot
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cụm cánh tay gắp 2 bậc tự do lắp khớp đầu xe robot; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuột
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cụm cánh tay gắp 2 bậc tự do lắp khớp đầu xe robot
- Sản phẩm đầu ra tự kiểm chứng: Cụm cánh tay gắp 2 bậc tự do lắp khớp đầu xe robot

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day53 #capstone #parallel_jaw_servo_gripper

---

## Day 54 — Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển vững vàng 100%
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 50 (Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`): Tổng rà soát tay nghề cơ – điện – lập trình tích hợp trước khi bước vào Đại Dự Án Cuối Khóa 18 ngày; Day 51 (Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'): Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm đ; Day 52 (Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh): Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương t; Day 53 (Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`): Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuộ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái) (Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên màn hình khi giữ nú)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bo mạch phân phối nguồn và điều khiển động cơ gọn sạch trên khung xe
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bo mạch phân phối nguồn và điều khiển động cơ gọn sạch trên khung xe; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển vững vàng 100%
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bo mạch phân phối nguồn và điều khiển động cơ gọn sạch trên khung xe
- Sản phẩm đầu ra tự kiểm chứng: Bo mạch phân phối nguồn và điều khiển động cơ gọn sạch trên khung xe

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day54 #capstone #clean_power_distribution

---

## Day 55 — Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên màn hình khi giữ nút lúc bật máy
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'): Gồm: 1 Xe Robot có tay gắp 2 bậc tự do + Tay cầm từ xa ESP-NOW có màn OLED + Trạm đích tự động đếm đ; Day 52 (Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh): Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương t; Day 53 (Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`): Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuộ; Day 54 (Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)): Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`) (Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về theo thời gian thực)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống cảm biến hiệu chuẩn xong kèm chế độ chẩn đoán phần cứng tự động
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống cảm biến hiệu chuẩn xong kèm chế độ chẩn đoán phần cứng tự động; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên màn hình khi giữ nút lúc bật máy
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống cảm biến hiệu chuẩn xong kèm chế độ chẩn đoán phần cứng tự động
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống cảm biến hiệu chuẩn xong kèm chế độ chẩn đoán phần cứng tự động

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day55 #capstone #built_in_self_test_mode

---

## Day 56 — Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về theo thời gian thực!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 52 (Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh): Xuất đồng thời tệp in 3D STL và bản vẽ phẳng 1:1 cắt gỗ Plywood 3mm để thi công bằng bất kỳ phương t; Day 53 (Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`): Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuộ; Day 54 (Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)): Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển v; Day 55 (Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)): Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên) (Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tay cầm điều khiển từ xa hai chiều Telemetry hoàn chỉnh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tay cầm điều khiển từ xa hai chiều Telemetry hoàn chỉnh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về theo thời gian thực!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tay cầm điều khiển từ xa hai chiều Telemetry hoàn chỉnh
- Sản phẩm đầu ra tự kiểm chứng: Tay cầm điều khiển từ xa hai chiều Telemetry hoàn chỉnh

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day56 #capstone #bidirectional_telemetry_rc

---

## Day 57 — Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 53 (Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`): Cơ cấu bình hành 4 khâu giữ hai má kẹp đệm cao su luôn song song nhau ôm chắc khối hàng mà không tuộ; Day 54 (Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)): Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển v; Day 55 (Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)): Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên; Day 56 (Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)): Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`) (Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun truyền thông không dây chịu lỗi có cơ chế phanh khẩn cấp Failsafe
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun truyền thông không dây chịu lỗi có cơ chế phanh khẩn cấp Failsafe; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun truyền thông không dây chịu lỗi có cơ chế phanh khẩn cấp Failsafe
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun truyền thông không dây chịu lỗi có cơ chế phanh khẩn cấp Failsafe

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day57 #capstone #wireless_failsafe_watchdog

---

## Day 58 — Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 54 (Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)): Đo kiểm thông mạch và sụt áp khi ép tải cả 2 mô-tơ và 2 Servo hoạt động đồng thời mà vi điều khiển v; Day 55 (Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)): Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên; Day 56 (Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)): Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về; Day 57 (Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)): Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho (Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ ở pha nào)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phần mềm điều khiển chế độ lái thủ công chính xác cao
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phần mềm điều khiển chế độ lái thủ công chính xác cao; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phần mềm điều khiển chế độ lái thủ công chính xác cao
- Sản phẩm đầu ra tự kiểm chứng: Phần mềm điều khiển chế độ lái thủ công chính xác cao

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day58 #capstone #smooth_arcade_teleop

---

## Day 59 — Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ ở pha nào
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 55 (Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)): Viết trình tự kiểm tra phần cứng (`Self-Test Mode`) hiển thị toàn bộ thông số cảm biến trực tiếp lên; Day 56 (Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)): Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về; Day 57 (Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)): Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường; Day 58 (Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)): Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây` (Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên hiện kỷ lục mới)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thuật toán tự hành tìm – gắp – vận chuyển kiện hàng khép kín
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thuật toán tự hành tìm – gắp – vận chuyển kiện hàng khép kín; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ ở pha nào
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thuật toán tự hành tìm – gắp – vận chuyển kiện hàng khép kín
- Sản phẩm đầu ra tự kiểm chứng: Thuật toán tự hành tìm – gắp – vận chuyển kiện hàng khép kín

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day59 #capstone #autonomous_fetch_fsm

---

## Day 60 — Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên hiện kỷ lục mới
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 56 (Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)): Tay cầm nhận ngược dữ liệu điện áp pin xe, khoảng cách vật cản và đồng hồ bấm giờ từ chiếc xe gửi về; Day 57 (Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)): Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường; Day 58 (Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)): Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích; Day 59 (Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho): Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng (Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cổng bấm giờ đua tự động hồng ngoại độ chính xác phần trăm giây
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cổng bấm giờ đua tự động hồng ngoại độ chính xác phần trăm giây; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng van
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên hiện kỷ lục mới
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cổng bấm giờ đua tự động hồng ngoại độ chính xác phần trăm giây
- Sản phẩm đầu ra tự kiểm chứng: Cổng bấm giờ đua tự động hồng ngoại độ chính xác phần trăm giây

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day60 #capstone #f1_start_light_chronograph

---

## Day 61 — Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)): Ngăn chặn tuyệt đối tình trạng hết pin tay cầm mà xe vẫn giữ lệnh ga cuối lao đi đâm vào tường; Day 58 (Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)): Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích; Day 59 (Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho): Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ ; Day 60 (Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`): Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe) (Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tính)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trạm kho phân loại màu tự động đồng bộ điểm số không dây
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trạm kho phân loại màu tự động đồng bộ điểm số không dây; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trạm kho phân loại màu tự động đồng bộ điểm số không dây
- Sản phẩm đầu ra tự kiểm chứng: Trạm kho phân loại màu tự động đồng bộ điểm số không dây

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day61 #capstone #smart_color_scoring_depot

---

## Day 62 — Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tính
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 58 (Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)): Người chơi 10 tuổi cầm tay điều khiển lần đầu tiên cũng gắp được khối gỗ nhẹ nhàng đặt trúng ô đích; Day 59 (Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho): Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ ; Day 60 (Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`): Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên; Day 61 (Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng): Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm) (Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung quanh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chướng ngại vật cơ học tương tác trên sa bàn 1.2m×1.2m
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chướng ngại vật cơ học tương tác trên sa bàn 1.2m×1.2m; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kị
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tính
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chướng ngại vật cơ học tương tác trên sa bàn 1.2m×1.2m
- Sản phẩm đầu ra tự kiểm chứng: Bộ chướng ngại vật cơ học tương tác trên sa bàn 1.2m×1.2m

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day62 #capstone #interactive_terrain_modules

---

## Day 63 — Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung quanh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 59 (Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho): Máy trạng thái hữu hạn 6 pha chuyển tiếp rõ ràng kèm hiệu ứng màu đèn NeoPixel báo xe đang suy nghĩ ; Day 60 (Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`): Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên; Day 61 (Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng): Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi; Day 62 (Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)): Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tí
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`) (Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện âm thanh sự kiện không chặn tích hợp cảnh báo điện áp pin thấp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện âm thanh sự kiện không chặn tích hợp cảnh báo điện áp pin thấp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung quanh
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện âm thanh sự kiện không chặn tích hợp cảnh báo điện áp pin thấp
- Sản phẩm đầu ra tự kiểm chứng: Thư viện âm thanh sự kiện không chặn tích hợp cảnh báo điện áp pin thấp

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day63 #capstone #non_blocking_audio_bms_warn

---

## Day 64 — Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 60 (Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`): Xe vừa cán vạch xuất phát đồng hồ tự chạy, vừa đưa kiện hàng cuối về kho là còi chiến thắng vang lên; Day 61 (Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng): Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi; Day 62 (Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)): Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tí; Day 63 (Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)): Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét (Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an toàn tóc/ngón tay)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sách luật chơi 3 chế độ và bảng xếp hạng giải đấu tại nhà
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sách luật chơi 3 chế độ và bảng xếp hạng giải đấu tại nhà; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sách luật chơi 3 chế độ và bảng xếp hạng giải đấu tại nhà
- Sản phẩm đầu ra tự kiểm chứng: Sách luật chơi 3 chế độ và bảng xếp hạng giải đấu tại nhà

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day64 #capstone #cooperative_telemetry_mode

---

## Day 65 — Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an toàn tóc/ngón tay
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 61 (Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng): Giao tiếp không dây ESP-NOW giữa Trạm kho với Tay cầm để cộng điểm trực tiếp lên màn hình người chơi; Day 62 (Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)): Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tí; Day 63 (Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)): Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung; Day 64 (Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)): Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Capstone Khóa 4 (Ngày 16/18): Tích Hợp Cổng Tinh Chỉnh Hệ Số `Kp, Kd` & Tốc Độ Tối Đa Cho Người Mới Tập Qua Cáp `USB WebSerial` Không Cần Sửa Mã C++ (Giúp người chơi nhỏ tuổi hơn vẫn dùng xe ở chế độ tốc độ chậm 40% êm ái, còn người lớn mở khóa 100% tốc độ đua)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ngoại thất hoàn chỉnh cho Xe Robot, Tay cầm và Trạm Kho
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ngoại thất hoàn chỉnh cho Xe Robot, Tay cầm và Trạm Kho; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an to
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an toàn tóc/ngón tay
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ngoại thất hoàn chỉnh cho Xe Robot, Tay cầm và Trạm Kho
- Sản phẩm đầu ra tự kiểm chứng: Ngoại thất hoàn chỉnh cho Xe Robot, Tay cầm và Trạm Kho

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day65 #capstone #industrial_shell_shrouding

---

## Day 66 — Capstone Khóa 4 (Ngày 16/18): Tích Hợp Cổng Tinh Chỉnh Hệ Số `Kp, Kd` & Tốc Độ Tối Đa Cho Người Mới Tập Qua Cáp `USB WebSerial` Không Cần Sửa Mã C++
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp người chơi nhỏ tuổi hơn vẫn dùng xe ở chế độ tốc độ chậm 40% êm ái, còn người lớn mở khóa 100% tốc độ đua
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 62 (Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)): Cảm biến quang trên xe tự bật hai đèn pha LED trắng khi xe đi vào hầm tối tăng tính nhập vai kịch tí; Day 63 (Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)): Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung; Day 64 (Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)): Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật; Day 65 (Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét): Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an toàn tó
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 67: Capstone Khóa 4 (Ngày 17/18): Kiểm Thử Bền Bỉ `30 Ván Đấu Liên Tiếp`, Thử Ngắt Nguồn Tay Cầm Đột Ngột, Kẹt Tay Gắp & Đo Nhiệt Độ Mạch Nguồn (Xác nhận hệ thống vận hành lì lợm không treo phần mềm, không lỏng giắc cắm sau va chạm thực tế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng cấu hình tốc độ trẻ em / chuyên gia qua trình duyệt offline
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng cấu hình tốc độ trẻ em / chuyên gia qua trình duyệt offline; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp người chơi nhỏ tuổi hơn vẫn dùng xe ở chế độ tốc độ chậm 40% êm ái, còn người lớn mở khóa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 16/18): Tích Hợp Cổng Tinh Chỉnh Hệ Số `Kp, Kd` & Tốc Độ Tối Đa Cho Người Mới Tập Qua Cáp `USB WebSerial` Không Cần Sửa Mã C++
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp người chơi nhỏ tuổi hơn vẫn dùng xe ở chế độ tốc độ chậm 40% êm ái, còn người lớn mở khóa 100% tốc độ đua
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng cấu hình tốc độ trẻ em / chuyên gia qua trình duyệt offline
- Sản phẩm đầu ra tự kiểm chứng: Bảng cấu hình tốc độ trẻ em / chuyên gia qua trình duyệt offline

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day66 #capstone #kid_vs_pro_speed_profile

---

## Day 67 — Capstone Khóa 4 (Ngày 17/18): Kiểm Thử Bền Bỉ `30 Ván Đấu Liên Tiếp`, Thử Ngắt Nguồn Tay Cầm Đột Ngột, Kẹt Tay Gắp & Đo Nhiệt Độ Mạch Nguồn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận hệ thống vận hành lì lợm không treo phần mềm, không lỏng giắc cắm sau va chạm thực tế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 63 (Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)): Luôn có công tắc vật lý/phím tắt âm lượng để chơi buổi tối trong gia đình không làm phiền người xung; Day 64 (Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)): Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật; Day 65 (Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét): Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an toàn tó; Day 66 (Capstone Khóa 4 (Ngày 16/18): Tích Hợp Cổng Tinh Chỉnh Hệ Số `Kp, Kd` & Tốc Độ Tối Đa Cho Người Mới Tập Qua Cáp `USB WebSerial` Không Cần Sửa Mã C++): Giúp người chơi nhỏ tuổi hơn vẫn dùng xe ở chế độ tốc độ chậm 40% êm ái, còn người lớn mở khóa 100% 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Capstone Khóa 4 (Ngày 18/18): Đóng Gói Hồ Sơ Mã Nguồn Mở, Bản Vẽ `CAD`, Sơ Đồ Mạch Điện & Tổ Chức Giải Đua Nghiệm Thu Khóa 4 (Hoàn thành cột mốc làm chủ trọn vẹn chuỗi thiết kế đồ chơi công nghệ cao từ bản vẽ 3D đến vi điều khiển không dây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản kiểm thử chịu tải điện – cơ – phần mềm toàn diện
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản kiểm thử chịu tải điện – cơ – phần mềm toàn diện; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận hệ thống vận hành lì lợm không treo phần mềm, không lỏng giắc cắm sau va chạm thực tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 17/18): Kiểm Thử Bền Bỉ `30 Ván Đấu Liên Tiếp`, Thử Ngắt Nguồn Tay Cầm Đột Ngột, Kẹt Tay Gắp & Đo Nhiệt Độ Mạch Nguồn
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận hệ thống vận hành lì lợm không treo phần mềm, không lỏng giắc cắm sau va chạm thực tế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản kiểm thử chịu tải điện – cơ – phần mềm toàn diện
- Sản phẩm đầu ra tự kiểm chứng: Biên bản kiểm thử chịu tải điện – cơ – phần mềm toàn diện

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day67 #capstone #thirty_match_burn_in_test

---

## Day 68 — Capstone Khóa 4 (Ngày 18/18): Đóng Gói Hồ Sơ Mã Nguồn Mở, Bản Vẽ `CAD`, Sơ Đồ Mạch Điện & Tổ Chức Giải Đua Nghiệm Thu Khóa 4
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi) | Chương: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) | Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thành cột mốc làm chủ trọn vẹn chuỗi thiết kế đồ chơi công nghệ cao từ bản vẽ 3D đến vi điều khiển không dây
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 64 (Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)): Biến bộ đồ chơi thành cầu nối gắn kết bạn bè và anh chị em cùng giải bài toán kỹ thuật; Day 65 (Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét): Che chắn toàn bộ phần dây dẫn và bánh răng quay tốc độ cao đảm bảo thẩm mỹ công nghiệp và an toàn tó; Day 66 (Capstone Khóa 4 (Ngày 16/18): Tích Hợp Cổng Tinh Chỉnh Hệ Số `Kp, Kd` & Tốc Độ Tối Đa Cho Người Mới Tập Qua Cáp `USB WebSerial` Không Cần Sửa Mã C++): Giúp người chơi nhỏ tuổi hơn vẫn dùng xe ở chế độ tốc độ chậm 40% êm ái, còn người lớn mở khóa 100% ; Day 67 (Capstone Khóa 4 (Ngày 17/18): Kiểm Thử Bền Bỉ `30 Ván Đấu Liên Tiếp`, Thử Ngắt Nguồn Tay Cầm Đột Ngột, Kẹt Tay Gắp & Đo Nhiệt Độ Mạch Nguồn): Xác nhận hệ thống vận hành lì lợm không treo phần mềm, không lỏng giắc cắm sau va chạm thực tế
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trọn bộ sản phẩm & Hồ sơ kỹ thuật Tổ hợp Đấu trường Robot Cứu hộ (10–14 tuổi)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trọn bộ sản phẩm & Hồ sơ kỹ thuật Tổ hợp Đấu trường Robot Cứu hộ (10–14 tuổi); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thành cột mốc làm chủ trọn vẹn chuỗi thiết kế đồ chơi công nghệ cao từ bản vẽ 3D đến vi đi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 18/18): Đóng Gói Hồ Sơ Mã Nguồn Mở, Bản Vẽ `CAD`, Sơ Đồ Mạch Điện & Tổ Chức Giải Đua Nghiệm Thu Khóa 4
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn điện tử & gia công: thông gió tốt khi in nhựa PLA hoặc hàn thiếc không chì, chỉ dùng nguồn áp thấp 3.3V–5V có mạch bảo vệ BMS cho pin sạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thành cột mốc làm chủ trọn vẹn chuỗi thiết kế đồ chơi công nghệ cao từ bản vẽ 3D đến vi điều khiển không dây
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trọn bộ sản phẩm & Hồ sơ kỹ thuật Tổ hợp Đấu trường Robot Cứu hộ (10–14 tuổi)
- Sản phẩm đầu ra tự kiểm chứng: Trọn bộ sản phẩm & Hồ sơ kỹ thuật Tổ hợp Đấu trường Robot Cứu hộ (10–14 tuổi)

**Tags:** #toy4_cad_3dprint_electronics_10_14 #day68 #capstone #smart_robotics_graduation

---
