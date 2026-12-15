# Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi)

> **Mã khóa:** `toy5_robotics_boardgame_design_14_25` · **Tổng số ngày:** 64 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** toy3_automata_physics_optics_6_10, toy4_cad_3dprint_electronics_10_14
> **Mục tiêu:** Đỉnh cao sáng tạo dành cho tuổi 14–25 và người trưởng thành qua 64 ngày: làm chủ toán xác suất & cân bằng kinh tế Boardgame, thiết kế đối thủ đơn Automa, đóng bàn cờ gấp 4 phẳng tắp, bàn cát từ tính Zen, rương giải mã điệp viên 5 khóa, đèn gỗ uốn hơi nước, khí cụ dã ngoại và Đại Đồ Án bộ Phygital Boardgame kết hợp Tháp cơ điện tử NFC.

> **Lưu ý môi trường / an toàn:** Thực hành tại góc xưởng cá nhân với dụng cụ mộc/bìa mỹ thuật, máy in màu cơ bản, ESP32/NFC và đồ bảo hộ PPE tiêu chuẩn.

# Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi)

## Day 1 — Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng; cách tạo thế tam giác khắc chế cân bằng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`) (Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn hẳn quyết định xong m)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản phân tích cấu trúc 3 trò chơi kinh điển và thiết kế lõi xung đột cho game mới
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản phân tích cấu trúc 3 trò chơi kinh điển và thiết kế lõi xung đột cho game mới; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng; cách tạo thế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng
- Bài 2: cách tạo thế tam giác khắc chế cân bằng
- Sản phẩm đầu ra tự kiểm chứng: Bản phân tích cấu trúc 3 trò chơi kinh điển và thiết kế lõi xung đột cho game mới

**Tags:** #toy5_robotics_boardgame_design_14_25 #day1 #mda_game_framework #dominant_strategy_fix

---

## Day 2 — Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn hẳn quyết định xong mới tung hên xui trượt mất lượt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)): Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng; cách tạo thế tam 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi (Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tích lũy trên ô ít ngườ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính phân phối xác suất và cơ chế giảm xui xẻo liên tiếp (`Dice Mitigation`)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính phân phối xác suất và cơ chế giảm xui xẻo liên tiếp (`Dice Mitigation`); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn hẳn quyết định xong mới tung hên xui trượt mất lượt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính phân phối xác suất và cơ chế giảm xui xẻo liên tiếp (`Dice Mitigation`)
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính phân phối xác suất và cơ chế giảm xui xẻo liên tiếp (`Dice Mitigation`)

**Tags:** #toy5_robotics_boardgame_design_14_25 #day2 #input_vs_output_randomness #gaussian_2d6_distribution

---

## Day 3 — Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tích lũy trên ô ít người chọn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)): Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng; cách tạo thế tam ; Day 2 (Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)): Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`) (Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí mua bài chuẩn xác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản mẫu giấy nhanh (`Paper Prototype`) trò chơi quản lý xưởng thợ 4 người chơi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản mẫu giấy nhanh (`Paper Prototype`) trò chơi quản lý xưởng thợ 4 người chơi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tích lũy trên ô ít người chọn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản mẫu giấy nhanh (`Paper Prototype`) trò chơi quản lý xưởng thợ 4 người chơi
- Sản phẩm đầu ra tự kiểm chứng: Bản mẫu giấy nhanh (`Paper Prototype`) trò chơi quản lý xưởng thợ 4 người chơi

**Tags:** #toy5_robotics_boardgame_design_14_25 #day3 #worker_placement_blocking #dutch_blind_auction_design

---

## Day 4 — Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí mua bài chuẩn xác
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)): Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng; cách tạo thế tam ; Day 2 (Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)): Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn h; Day 3 (Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi): Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tíc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng (Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chiến thuật và bao vây )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình cân bằng bộ bài khởi đầu 10 lá và chợ 25 loại thẻ nâng cấp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình cân bằng bộ bài khởi đầu 10 lá và chợ 25 loại thẻ nâng cấp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí mua bài chuẩn xác
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình cân bằng bộ bài khởi đầu 10 lá và chợ 25 loại thẻ nâng cấp
- Sản phẩm đầu ra tự kiểm chứng: Mô hình cân bằng bộ bài khởi đầu 10 lá và chợ 25 loại thẻ nâng cấp

**Tags:** #toy5_robotics_boardgame_design_14_25 #day4 #hypergeometric_deck_math #deck_thinning_tempo

---

## Day 5 — Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chiến thuật và bao vây sườn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)): Nếu một nước đi lúc nào cũng mạnh nhất bất kể đối thủ làm gì thì trò chơi đã hỏng; cách tạo thế tam ; Day 2 (Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)): Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn h; Day 3 (Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi): Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tíc; Day 4 (Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)): Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên (Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đến lượt tính điểm cuối cùn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản đồ địa hình lục giác ghép mô-đun đảo ngẫu nhiên mỗi ván đấu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản đồ địa hình lục giác ghép mô-đun đảo ngẫu nhiên mỗi ván đấu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng các
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chiến thuật và bao vây sườn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản đồ địa hình lục giác ghép mô-đun đảo ngẫu nhiên mỗi ván đấu
- Sản phẩm đầu ra tự kiểm chứng: Bản đồ địa hình lục giác ghép mô-đun đảo ngẫu nhiên mỗi ván đấu

**Tags:** #toy5_robotics_boardgame_design_14_25 #day5 #hex_grid_axial_coords #asymmetric_area_control

---

## Day 6 — Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đến lượt tính điểm cuối cùng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)): Tung xúc xắc TRƯỚC rồi mới phân bổ vào các ô kỹ năng giúp người chơi cảm thấy làm chủ vận mệnh hơn h; Day 3 (Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi): Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tíc; Day 4 (Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)): Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí; Day 5 (Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng): Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Thiết Kế Các Phe Phái Bất Đối Xứng (`Asymmetric Powers`) Mà Tổng Tỷ Lệ Thắng Vẫn Cân Bằng `50/50`: Hệ Thống Quy Đổi Giá Trị Thống Nhất (`Baseline Point Value`) (Lập công thức quy đổi chuẩn (VD: `1 Điểm Chiến Thắng = 3 Vàng = 2 Gỗ = 1.5 Lượt Rút Bài`) làm mỏ neo định giá mọi năng l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính dòng chảy tài nguyên và đồ thị điểm số qua 10 vòng đấu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính dòng chảy tài nguyên và đồ thị điểm số qua 10 vòng đấu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đến lượt tính điểm cuối cùng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính dòng chảy tài nguyên và đồ thị điểm số qua 10 vòng đấu
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính dòng chảy tài nguyên và đồ thị điểm số qua 10 vòng đấu

**Tags:** #toy5_robotics_boardgame_design_14_25 #day6 #runaway_leader_catchup #resource_faucet_sink_math

---

## Day 7 — Thiết Kế Các Phe Phái Bất Đối Xứng (`Asymmetric Powers`) Mà Tổng Tỷ Lệ Thắng Vẫn Cân Bằng `50/50`: Hệ Thống Quy Đổi Giá Trị Thống Nhất (`Baseline Point Value`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lập công thức quy đổi chuẩn (VD: `1 Điểm Chiến Thắng = 3 Vàng = 2 Gỗ = 1.5 Lượt Rút Bài`) làm mỏ neo định giá mọi năng lực đặc biệt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi): Tạo áp lực tương tác gián tiếp thông minh: đi trước chiếm ô tốt hay chờ đi sau hưởng phần thưởng tíc; Day 4 (Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)): Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí; Day 5 (Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng): Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chi; Day 6 (Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên): Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đến lượ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Thiết Kế Đối Thủ Tự Động Không Cần App Cho Chế Độ Chơi Đơn 1 Người (`Automa Solo Mode` Bằng Chồng Thẻ Quyết Định Lưu Đồ Ngắn Gọn) (Giúp trò chơi luôn bày ra bàn chơi được ngay một mình đầy thử thách mà không phải quản lý quá nhiều quy tắc rườm rà cho )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 phe phái có lối chơi khác hẳn nhau cân bằng trên cùng thang giá trị gốc
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 phe phái có lối chơi khác hẳn nhau cân bằng trên cùng thang giá trị gốc; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lập công thức quy đổi chuẩn (VD: `1 Điểm Chiến Thắng = 3 Vàng = 2 Gỗ = 1.5 Lượt Rút Bài`) làm m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Các Phe Phái Bất Đối Xứng (`Asymmetric Powers`) Mà Tổng Tỷ Lệ Thắng Vẫn Cân Bằng `50/50`: Hệ Thống Quy Đổi Giá Trị Thống Nhất (`Baseline Point Value`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập công thức quy đổi chuẩn (VD: `1 Điểm Chiến Thắng = 3 Vàng = 2 Gỗ = 1.5 Lượt Rút Bài`) làm mỏ neo định giá mọi năng lực đặc biệt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 phe phái có lối chơi khác hẳn nhau cân bằng trên cùng thang giá trị gốc
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 phe phái có lối chơi khác hẳn nhau cân bằng trên cùng thang giá trị gốc

**Tags:** #toy5_robotics_boardgame_design_14_25 #day7 #baseline_cost_curve #asymmetric_faction_balance

---

## Day 8 — Thiết Kế Đối Thủ Tự Động Không Cần App Cho Chế Độ Chơi Đơn 1 Người (`Automa Solo Mode` Bằng Chồng Thẻ Quyết Định Lưu Đồ Ngắn Gọn)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp trò chơi luôn bày ra bàn chơi được ngay một mình đầy thử thách mà không phải quản lý quá nhiều quy tắc rườm rà cho máy
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)): Tính xác suất rút trúng tổ hợp combo 2 lá trong 5 lá trên tay từ chồng bài 20 lá để định giá chi phí; Day 5 (Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng): Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chi; Day 6 (Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên): Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đến lượ; Day 7 (Thiết Kế Các Phe Phái Bất Đối Xứng (`Asymmetric Powers`) Mà Tổng Tỷ Lệ Thắng Vẫn Cân Bằng `50/50`: Hệ Thống Quy Đổi Giá Trị Thống Nhất (`Baseline Point Value`)): Lập công thức quy đổi chuẩn (VD: `1 Điểm Chiến Thắng = 3 Vàng = 2 Gỗ = 1.5 Lượt Rút Bài`) làm mỏ neo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Ôn Tập Nửa Đầu Chương 1: Mô Phỏng Tự Động `1.000 Ván Đấu Thử` Bằng Kịch Bản Nhỏ Kiểm Chứng Không Có Lối Chơi Lỗi Bất Bại Trước Khi In Ấn Thủ Công (Kết hợp tư duy toán học và trải nghiệm cảm xúc bàn chơi để chốt thông số ván đấu 45–60 phút gọn gàng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 12 thẻ AI Automa có 3 mức độ khó kèm ma trận ưu tiên mục tiêu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 12 thẻ AI Automa có 3 mức độ khó kèm ma trận ưu tiên mục tiêu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp trò chơi luôn bày ra bàn chơi được ngay một mình đầy thử thách mà không phải quản lý quá n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Đối Thủ Tự Động Không Cần App Cho Chế Độ Chơi Đơn 1 Người (`Automa Solo Mode` Bằng Chồng Thẻ Quyết Định Lưu Đồ Ngắn Gọn)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp trò chơi luôn bày ra bàn chơi được ngay một mình đầy thử thách mà không phải quản lý quá nhiều quy tắc rườm rà cho máy
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 12 thẻ AI Automa có 3 mức độ khó kèm ma trận ưu tiên mục tiêu
- Sản phẩm đầu ra tự kiểm chứng: Bộ 12 thẻ AI Automa có 3 mức độ khó kèm ma trận ưu tiên mục tiêu

**Tags:** #toy5_robotics_boardgame_design_14_25 #day8 #automa_solo_flowchart #low_upkeep_card_ai

---

## Day 9 — Ôn Tập Nửa Đầu Chương 1: Mô Phỏng Tự Động `1.000 Ván Đấu Thử` Bằng Kịch Bản Nhỏ Kiểm Chứng Không Có Lối Chơi Lỗi Bất Bại Trước Khi In Ấn Thủ Công
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp tư duy toán học và trải nghiệm cảm xúc bàn chơi để chốt thông số ván đấu 45–60 phút gọn gàng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng): Tại sao lưới ô vuông bị méo đường chéo `1.414` còn lưới lục giác giải quyết hoàn hảo khoảng cách chi; Day 6 (Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên): Thiết kế chi phí bảo trì tăng theo quy mô đế chế để ván đấu giữ nguyên kịch tính hồi hộp cho đến lượ; Day 7 (Thiết Kế Các Phe Phái Bất Đối Xứng (`Asymmetric Powers`) Mà Tổng Tỷ Lệ Thắng Vẫn Cân Bằng `50/50`: Hệ Thống Quy Đổi Giá Trị Thống Nhất (`Baseline Point Value`)): Lập công thức quy đổi chuẩn (VD: `1 Điểm Chiến Thắng = 3 Vàng = 2 Gỗ = 1.5 Lượt Rút Bài`) làm mỏ neo; Day 8 (Thiết Kế Đối Thủ Tự Động Không Cần App Cho Chế Độ Chơi Đơn 1 Người (`Automa Solo Mode` Bằng Chồng Thẻ Quyết Định Lưu Đồ Ngắn Gọn)): Giúp trò chơi luôn bày ra bàn chơi được ngay một mình đầy thử thách mà không phải quản lý quá nhiều 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo cân bằng toán học kinh tế trò chơi trước giai đoạn chế tác vật lý
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo cân bằng toán học kinh tế trò chơi trước giai đoạn chế tác vật lý; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp tư duy toán học và trải nghiệm cảm xúc bàn chơi để chốt thông số ván đấu 45–60 phút gọn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Mô Phỏng Tự Động `1.000 Ván Đấu Thử` Bằng Kịch Bản Nhỏ Kiểm Chứng Không Có Lối Chơi Lỗi Bất Bại Trước Khi In Ấn Thủ Công
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp tư duy toán học và trải nghiệm cảm xúc bàn chơi để chốt thông số ván đấu 45–60 phút gọn gàng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo cân bằng toán học kinh tế trò chơi trước giai đoạn chế tác vật lý
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo cân bằng toán học kinh tế trò chơi trước giai đoạn chế tác vật lý

**Tags:** #toy5_robotics_boardgame_design_14_25 #day9 #review #monte_carlo_game_balance #boardgame_core_loops

---

## Day 10 — Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Playtest mù (Blind Playtesting), Viết sách luật Rulebook chuẩn, Đồ họa biểu tượng mù màu thân thiện, Gia công thẻ bài lõi cứng, Bàn cờ gập 4 & Hộp khay định hình | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu nào làm họ nhíu mày hiểu nhầm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh) (Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ ngay chi phí và hiệu ứng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cuốn sách luật 8 trang bố cục trực quan vượt qua bài kiểm tra đọc hiểu độc lập
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cuốn sách luật 8 trang bố cục trực quan vượt qua bài kiểm tra đọc hiểu độc lập; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu nào làm họ nhíu mày hiểu nhầm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cuốn sách luật 8 trang bố cục trực quan vượt qua bài kiểm tra đọc hiểu độc lập
- Sản phẩm đầu ra tự kiểm chứng: Cuốn sách luật 8 trang bố cục trực quan vượt qua bài kiểm tra đọc hiểu độc lập

**Tags:** #toy5_robotics_boardgame_design_14_25 #day10 #blind_playtest_protocol #visual_setup_rulebook

---

## Day 11 — Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Playtest mù (Blind Playtesting), Viết sách luật Rulebook chuẩn, Đồ họa biểu tượng mù màu thân thiện, Gia công thẻ bài lõi cứng, Bàn cờ gập 4 & Hộp khay định hình | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ ngay chi phí và hiệu ứng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`): Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu nào là
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Kỹ Thuật Gia Công Bộ Bài Cao Cấp Tại Nhà: Căn Khít Hai Mặt Trước–Sau Tuyệt Đối Qua Dưỡng Ánh Sáng, Ép Lõi Đen/Cứng Đàn Hồi, Cán Vân Vải & Dập Bo Góc `R=3mm` (Lá bài xào êm tay, không nhìn xuyên thấu mặt lưng dưới ánh đèn và không tưa mép sau hàng trăm ván xào bài)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy chuẩn đồ họa thẻ bài (`Card Template`) và hệ 20 biểu tượng rõ nét
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy chuẩn đồ họa thẻ bài (`Card Template`) và hệ 20 biểu tượng rõ nét; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ ngay chi phí và hiệu ứng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy chuẩn đồ họa thẻ bài (`Card Template`) và hệ 20 biểu tượng rõ nét
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy chuẩn đồ họa thẻ bài (`Card Template`) và hệ 20 biểu tượng rõ nét

**Tags:** #toy5_robotics_boardgame_design_14_25 #day11 #colorblind_double_coding #card_fan_ergonomics

---

## Day 12 — Kỹ Thuật Gia Công Bộ Bài Cao Cấp Tại Nhà: Căn Khít Hai Mặt Trước–Sau Tuyệt Đối Qua Dưỡng Ánh Sáng, Ép Lõi Đen/Cứng Đàn Hồi, Cán Vân Vải & Dập Bo Góc `R=3mm`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Playtest mù (Blind Playtesting), Viết sách luật Rulebook chuẩn, Đồ họa biểu tượng mù màu thân thiện, Gia công thẻ bài lõi cứng, Bàn cờ gập 4 & Hộp khay định hình | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lá bài xào êm tay, không nhìn xuyên thấu mặt lưng dưới ánh đèn và không tưa mép sau hàng trăm ván xào bài
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`): Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu nào là; Day 11 (Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh)): Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ ngay
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Kỹ Thuật Bọc Vải Gáy Bản Lề Cho Bàn Cờ Cứng Gấp Tư Phẳng Tắp (`Quad-Fold Mounted Gameboard` Không Phồng Sống Giữa Bàn Khi Mở Ra!) (Bí mật khoảng hở bản lề bù độ dày bìa xám `2mm` (`2×t` ở đường gấp trong và `3×t` ở đường gấp chéo) của nghề đóng sách c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 60 lá bài chiến thuật cứng đàn hồi bo góc đồng nhất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 60 lá bài chiến thuật cứng đàn hồi bo góc đồng nhất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lá bài xào êm tay, không nhìn xuyên thấu mặt lưng dưới ánh đèn và không tưa mép sau hàng trăm v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Gia Công Bộ Bài Cao Cấp Tại Nhà: Căn Khít Hai Mặt Trước–Sau Tuyệt Đối Qua Dưỡng Ánh Sáng, Ép Lõi Đen/Cứng Đàn Hồi, Cán Vân Vải & Dập Bo Góc `R=3mm`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lá bài xào êm tay, không nhìn xuyên thấu mặt lưng dưới ánh đèn và không tưa mép sau hàng trăm ván xào bài
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 60 lá bài chiến thuật cứng đàn hồi bo góc đồng nhất
- Sản phẩm đầu ra tự kiểm chứng: Bộ 60 lá bài chiến thuật cứng đàn hồi bo góc đồng nhất

**Tags:** #toy5_robotics_boardgame_design_14_25 #day12 #duplex_card_registration #3mm_corner_rounder_craft

---

## Day 13 — Kỹ Thuật Bọc Vải Gáy Bản Lề Cho Bàn Cờ Cứng Gấp Tư Phẳng Tắp (`Quad-Fold Mounted Gameboard` Không Phồng Sống Giữa Bàn Khi Mở Ra!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Playtest mù (Blind Playtesting), Viết sách luật Rulebook chuẩn, Đồ họa biểu tượng mù màu thân thiện, Gia công thẻ bài lõi cứng, Bàn cờ gập 4 & Hộp khay định hình | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bí mật khoảng hở bản lề bù độ dày bìa xám `2mm` (`2×t` ở đường gấp trong và `3×t` ở đường gấp chéo) của nghề đóng sách cổ điển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`): Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu nào là; Day 11 (Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh)): Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ ngay; Day 12 (Kỹ Thuật Gia Công Bộ Bài Cao Cấp Tại Nhà: Căn Khít Hai Mặt Trước–Sau Tuyệt Đối Qua Dưỡng Ánh Sáng, Ép Lõi Đen/Cứng Đàn Hồi, Cán Vân Vải & Dập Bo Góc `R=3mm`): Lá bài xào êm tay, không nhìn xuyên thấu mặt lưng dưới ánh đèn và không tưa mép sau hàng trăm ván xà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Chế Tác Quân Cờ Gỗ Đặc Trưng (`Custom Wooden Meeples`), Hộp Đựng Cứng Hai Nắp Lồng Khít Tạo Đệm Khí Hạ Chậm & Khay Chia Ngăn Định Hình Cất Dọn Trong `60 Giây` (Thiết kế khay lót hộp (`Foamcore / Wood Box Insert`) giữ từng chồng bài, tài nguyên không xô lệch dù dựng đứng hộp trên )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tấm bàn cờ cứng khổ 50×50cm gấp tư gọn thành 25×25cm nằm phẳng lỳ trên bàn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tấm bàn cờ cứng khổ 50×50cm gấp tư gọn thành 25×25cm nằm phẳng lỳ trên bàn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bí mật khoảng hở bản lề bù độ dày bìa xám `2mm` (`2×t` ở đường gấp trong và `3×t` ở đường gấp c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Bọc Vải Gáy Bản Lề Cho Bàn Cờ Cứng Gấp Tư Phẳng Tắp (`Quad-Fold Mounted Gameboard` Không Phồng Sống Giữa Bàn Khi Mở Ra!)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bí mật khoảng hở bản lề bù độ dày bìa xám `2mm` (`2×t` ở đường gấp trong và `3×t` ở đường gấp chéo) của nghề đóng sách cổ điển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tấm bàn cờ cứng khổ 50×50cm gấp tư gọn thành 25×25cm nằm phẳng lỳ trên bàn
- Sản phẩm đầu ra tự kiểm chứng: Tấm bàn cờ cứng khổ 50×50cm gấp tư gọn thành 25×25cm nằm phẳng lỳ trên bàn

**Tags:** #toy5_robotics_boardgame_design_14_25 #day13 #quad_fold_hinge_allowance #bookbinding_cloth_spine

---

## Day 14 — Chế Tác Quân Cờ Gỗ Đặc Trưng (`Custom Wooden Meeples`), Hộp Đựng Cứng Hai Nắp Lồng Khít Tạo Đệm Khí Hạ Chậm & Khay Chia Ngăn Định Hình Cất Dọn Trong `60 Giây`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) | Unit: Playtest mù (Blind Playtesting), Viết sách luật Rulebook chuẩn, Đồ họa biểu tượng mù màu thân thiện, Gia công thẻ bài lõi cứng, Bàn cờ gập 4 & Hộp khay định hình | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế khay lót hộp (`Foamcore / Wood Box Insert`) giữ từng chồng bài, tài nguyên không xô lệch dù dựng đứng hộp trên giá sách
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`): Đưa hộp game cho nhóm bạn tự mở đọc luật chơi trong khi bạn ngậm miệng ghi chép chính xác câu nào là; Day 11 (Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh)): Bố trí thông tin quan trọng ở góc trên bên trái lá bài để khi xòe bài trên tay một quạt thấy rõ ngay; Day 12 (Kỹ Thuật Gia Công Bộ Bài Cao Cấp Tại Nhà: Căn Khít Hai Mặt Trước–Sau Tuyệt Đối Qua Dưỡng Ánh Sáng, Ép Lõi Đen/Cứng Đàn Hồi, Cán Vân Vải & Dập Bo Góc `R=3mm`): Lá bài xào êm tay, không nhìn xuyên thấu mặt lưng dưới ánh đèn và không tưa mép sau hàng trăm ván xà; Day 13 (Kỹ Thuật Bọc Vải Gáy Bản Lề Cho Bàn Cờ Cứng Gấp Tư Phẳng Tắp (`Quad-Fold Mounted Gameboard` Không Phồng Sống Giữa Bàn Khi Mở Ra!)): Bí mật khoảng hở bản lề bù độ dày bìa xám `2mm` (`2×t` ở đường gấp trong và `3×t` ở đường gấp chéo) 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trọn bộ hộp cứng đồ họa ngoài, khay định hình trong và 50 quân tài nguyên gỗ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trọn bộ hộp cứng đồ họa ngoài, khay định hình trong và 50 quân tài nguyên gỗ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế khay lót hộp (`Foamcore / Wood Box Insert`) giữ từng chồng bài, tài nguyên không xô lệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chế Tác Quân Cờ Gỗ Đặc Trưng (`Custom Wooden Meeples`), Hộp Đựng Cứng Hai Nắp Lồng Khít Tạo Đệm Khí Hạ Chậm & Khay Chia Ngăn Định Hình Cất Dọn Trong `60 Giây`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế khay lót hộp (`Foamcore / Wood Box Insert`) giữ từng chồng bài, tài nguyên không xô lệch dù dựng đứng hộp trên giá sách
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trọn bộ hộp cứng đồ họa ngoài, khay định hình trong và 50 quân tài nguyên gỗ
- Sản phẩm đầu ra tự kiểm chứng: Trọn bộ hộp cứng đồ họa ngoài, khay định hình trong và 50 quân tài nguyên gỗ

**Tags:** #toy5_robotics_boardgame_design_14_25 #day14 #telescoping_box_air_fit #vertical_storage_insert

---

# Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi)

## Day 15 — Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình học xóa đi vẽ lại thư giãn trên bàn làm việc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn (Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đầu tiên dẫn sang man)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chiếc bàn gỗ mặt kính nhỏ đường kính 28cm tự vẽ hoa văn cát kèm đèn viền dịu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chiếc bàn gỗ mặt kính nhỏ đường kính 28cm tự vẽ hoa văn cát kèm đèn viền dịu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình họ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình học xóa đi vẽ lại thư giãn trên bàn làm việc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chiếc bàn gỗ mặt kính nhỏ đường kính 28cm tự vẽ hoa văn cát kèm đèn viền dịu
- Sản phẩm đầu ra tự kiểm chứng: Chiếc bàn gỗ mặt kính nhỏ đường kính 28cm tự vẽ hoa văn cát kèm đèn viền dịu

**Tags:** #toy5_robotics_boardgame_design_14_25 #day15 #polar_sand_table_kinematics #silent_tmc2209_stepper

---

## Day 16 — Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đầu tiên dẫn sang manh mối kế tiếp!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)): Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình học xóa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản) (Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không khí)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chiếc rương giải đố 5 tầng thử thách trí tuệ nhóm bạn cực kỳ cuốn hút
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chiếc rương giải đố 5 tầng thử thách trí tuệ nhóm bạn cực kỳ cuốn hút; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đầu tiên dẫn sang manh mối kế tiếp!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chiếc rương giải đố 5 tầng thử thách trí tuệ nhóm bạn cực kỳ cuốn hút
- Sản phẩm đầu ra tự kiểm chứng: Chiếc rương giải đố 5 tầng thử thách trí tuệ nhóm bạn cực kỳ cuốn hút

**Tags:** #toy5_robotics_boardgame_design_14_25 #day16 #piezo_secret_knock_lock #multi_stage_escape_chest

---

## Day 17 — Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không khí
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)): Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình học xóa; Day 16 (Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn): Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng (Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹp nguội định hình đư)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chiếc đồng hồ để bàn tối giản vòng rỗng chạy bằng động cơ bước chính xác
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chiếc đồng hồ để bàn tối giản vòng rỗng chạy bằng động cơ bước chính xác; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không khí
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chiếc đồng hồ để bàn tối giản vòng rỗng chạy bằng động cơ bước chính xác
- Sản phẩm đầu ra tự kiểm chứng: Chiếc đồng hồ để bàn tối giản vòng rỗng chạy bằng động cơ bước chính xác

**Tags:** #toy5_robotics_boardgame_design_14_25 #day17 #centerless_hollow_clock #hidden_base_pinion_drive

---

## Day 18 — Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹp nguội định hình đường cong mượt không gãy thớ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)): Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình học xóa; Day 16 (Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn): Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đ; Day 17 (Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)): Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời) (Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và chà nhám nước từ `P)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đèn gỗ uốn vòng cung nghệ thuật điều khiển cảm ứng chạm độ sáng PWM mượt
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đèn gỗ uốn vòng cung nghệ thuật điều khiển cảm ứng chạm độ sáng PWM mượt; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹp nguội định hình đường cong mượt không gãy thớ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đèn gỗ uốn vòng cung nghệ thuật điều khiển cảm ứng chạm độ sáng PWM mượt
- Sản phẩm đầu ra tự kiểm chứng: Đèn gỗ uốn vòng cung nghệ thuật điều khiển cảm ứng chạm độ sáng PWM mượt

**Tags:** #toy5_robotics_boardgame_design_14_25 #day18 #lignin_steam_bending_jig #flicker_free_high_freq_pwm

---

## Day 19 — Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và chà nhám nước từ `P240 → P2000` đánh bóng trong vắt như pha lê
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)): Cơ cấu 2 động cơ bước yên tĩnh kéo nam châm trượt trên nỉ êm vẽ hàng trăm đường xoắn ốc hình học xóa; Day 16 (Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn): Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đ; Day 17 (Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)): Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không ; Day 18 (Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng): Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2` (Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ nhào xoáy tròn (chỉ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đèn đêm cảnh núi gỗ xuyên sáng trên đế gỗ óc chó tích hợp mạch cảm ứng 5V
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đèn đêm cảnh núi gỗ xuyên sáng trên đế gỗ óc chó tích hợp mạch cảm ứng 5V; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và chà nhám nước từ `P240 → P2000` đánh bóng trong vắt như pha lê
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đèn đêm cảnh núi gỗ xuyên sáng trên đế gỗ óc chó tích hợp mạch cảm ứng 5V
- Sản phẩm đầu ra tự kiểm chứng: Đèn đêm cảnh núi gỗ xuyên sáng trên đế gỗ óc chó tích hợp mạch cảm ứng 5V

**Tags:** #toy5_robotics_boardgame_design_14_25 #day19 #organic_vapor_ppe_protocol #wet_sanding_2000grit_polish

---

## Day 20 — Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ nhào xoáy tròn (chỉ thả ở bãi rộng cách xa đường dây điện tối thiểu 500m!)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn): Cảm biến áp điện Piezo bên trong vách gỗ nghe đúng chuỗi nhịp gõ `Ti–Ti–Tè–Ti` mới mở khóa chốt từ đ; Day 17 (Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)): Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không ; Day 18 (Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng): Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹ; Day 19 (Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)): Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng (Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép vải–gỗ chịu tải người ngồ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cánh diều khí động học gấp gọn bỏ túi đi dã ngoại cuối tuần
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cánh diều khí động học gấp gọn bỏ túi đi dã ngoại cuối tuần; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ nhào xoáy tròn (chỉ thả ở bãi rộng cách xa đường dây điện tối thiểu 500m!)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cánh diều khí động học gấp gọn bỏ túi đi dã ngoại cuối tuần
- Sản phẩm đầu ra tự kiểm chứng: Cánh diều khí động học gấp gọn bỏ túi đi dã ngoại cuối tuần

**Tags:** #toy5_robotics_boardgame_design_14_25 #day20 #three_point_bridle_angle #powerline_clearance_rule

---

## Day 21 — Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép vải–gỗ chịu tải người ngồi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)): Kim phút gắn trực tiếp lên vành răng trong rỗng tâm tạo ảo giác kim đồng hồ lơ lửng giữa vòng không ; Day 18 (Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng): Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹ; Day 19 (Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)): Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và; Day 20 (Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`): Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Xu Hướng Đỉnh Cao `Hybrid Phygital Boardgame`: Bàn Cờ Gỗ Chiến Thuật Truyền Thống Kết Hợp Tháp Trung Tâm Điện Tử (`ESP32 + NFC + Âm Thanh/Đèn`) Đóng Vai Quản Trò Bí Ẩn (Người chơi vẫn cầm quân gỗ, xào bài giấy ấm áp mắt không phải dán vào điện thoại, trong khi Tháp trung tâm nhớ trạng thá)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đôi ghế xếp dã ngoại gỗ–canvas và đèn bão LED ấm cổ điển chống mưa nhẹ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đôi ghế xếp dã ngoại gỗ–canvas và đèn bão LED ấm cổ điển chống mưa nhẹ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép vải–gỗ chịu tải người ngồi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đôi ghế xếp dã ngoại gỗ–canvas và đèn bão LED ấm cổ điển chống mưa nhẹ
- Sản phẩm đầu ra tự kiểm chứng: Bộ đôi ghế xếp dã ngoại gỗ–canvas và đèn bão LED ấm cổ điển chống mưa nhẹ

**Tags:** #toy5_robotics_boardgame_design_14_25 #day21 #m8_shear_pin_safety_factor #vintage_bms_camp_lantern

---

## Day 22 — Xu Hướng Đỉnh Cao `Hybrid Phygital Boardgame`: Bàn Cờ Gỗ Chiến Thuật Truyền Thống Kết Hợp Tháp Trung Tâm Điện Tử (`ESP32 + NFC + Âm Thanh/Đèn`) Đóng Vai Quản Trò Bí Ẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Người chơi vẫn cầm quân gỗ, xào bài giấy ấm áp mắt không phải dán vào điện thoại, trong khi Tháp trung tâm nhớ trạng thái thế giới ngầm và tạo sự kiện thời tiết/quái vật bất ngờ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng): Đeo găng chịu nhiệt làm mềm sợi Lignin trong gỗ bằng hơi nước sôi rồi uốn ôm quanh khuôn tròn giữ kẹ; Day 19 (Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)): Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và; Day 20 (Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`): Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ ; Day 21 (Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng): Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép vải–g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Tổ Chức Sản Xuất Lô Nhỏ `5–10 Bộ Quà Tặng Thủ Công Đồng Nhất`: Chế Tạo Bộ Đồ Gá Cữ Khoan/Cắt (`Production Jigs`), Tính Giá Thành Toàn Phần & Chụp Ảnh Sản Phẩm (Khi có đồ gá chuẩn, làm 5 bộ chỉ mất thời gian gấp đôi làm 1 bộ lẻ và mọi chi tiết hoán đổi lắp vừa cho nhau 100%)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình mẫu Tháp Quản Trò thông minh đọc thẻ NFC đặt quân của người chơi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình mẫu Tháp Quản Trò thông minh đọc thẻ NFC đặt quân của người chơi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Người chơi vẫn cầm quân gỗ, xào bài giấy ấm áp mắt không phải dán vào điện thoại, trong khi Thá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xu Hướng Đỉnh Cao `Hybrid Phygital Boardgame`: Bàn Cờ Gỗ Chiến Thuật Truyền Thống Kết Hợp Tháp Trung Tâm Điện Tử (`ESP32 + NFC + Âm Thanh/Đèn`) Đóng Vai Quản Trò Bí Ẩn
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Người chơi vẫn cầm quân gỗ, xào bài giấy ấm áp mắt không phải dán vào điện thoại, trong khi Tháp trung tâm nhớ trạng thái thế giới ngầm và tạo sự kiện thời tiết/quái vật bất ngờ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình mẫu Tháp Quản Trò thông minh đọc thẻ NFC đặt quân của người chơi
- Sản phẩm đầu ra tự kiểm chứng: Mô hình mẫu Tháp Quản Trò thông minh đọc thẻ NFC đặt quân của người chơi

**Tags:** #toy5_robotics_boardgame_design_14_25 #day22 #phygital_smart_game_tower #screenless_digital_gm

---

## Day 23 — Tổ Chức Sản Xuất Lô Nhỏ `5–10 Bộ Quà Tặng Thủ Công Đồng Nhất`: Chế Tạo Bộ Đồ Gá Cữ Khoan/Cắt (`Production Jigs`), Tính Giá Thành Toàn Phần & Chụp Ảnh Sản Phẩm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi có đồ gá chuẩn, làm 5 bộ chỉ mất thời gian gấp đôi làm 1 bộ lẻ và mọi chi tiết hoán đổi lắp vừa cho nhau 100%
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)): Pha đúng tỷ lệ khối lượng chính xác từng 0.1g, khuấy chậm sát đáy chống cuốn bọt khí, khử bọt mặt và; Day 20 (Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`): Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ ; Day 21 (Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng): Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép vải–g; Day 22 (Xu Hướng Đỉnh Cao `Hybrid Phygital Boardgame`: Bàn Cờ Gỗ Chiến Thuật Truyền Thống Kết Hợp Tháp Trung Tâm Điện Tử (`ESP32 + NFC + Âm Thanh/Đèn`) Đóng Vai Quản Trò Bí Ẩn): Người chơi vẫn cầm quân gỗ, xào bài giấy ấm áp mắt không phải dán vào điện thoại, trong khi Tháp tru
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ôn Tập Chương 2 & Toàn Học Viện Đồ Chơi (0–25 Tuổi): Hành Trình Xuyên Suốt Từ Lục Lạc Sơ Sinh Đến Cỗ Máy `Automata`, Robot `ESP32` & `Phygital Boardgame` (Tổng hợp tư duy thiết kế lấy con người làm trung tâm, an toàn cơ–điện–hóa và thẩm mỹ thủ công bền vững)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đồ gá định vị nhanh và bảng tính giá vốn – công lao động chuẩn xưởng Maker
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đồ gá định vị nhanh và bảng tính giá vốn – công lao động chuẩn xưởng Maker; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi có đồ gá chuẩn, làm 5 bộ chỉ mất thời gian gấp đôi làm 1 bộ lẻ và mọi chi tiết hoán đổi lắp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Chức Sản Xuất Lô Nhỏ `5–10 Bộ Quà Tặng Thủ Công Đồng Nhất`: Chế Tạo Bộ Đồ Gá Cữ Khoan/Cắt (`Production Jigs`), Tính Giá Thành Toàn Phần & Chụp Ảnh Sản Phẩm
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi có đồ gá chuẩn, làm 5 bộ chỉ mất thời gian gấp đôi làm 1 bộ lẻ và mọi chi tiết hoán đổi lắp vừa cho nhau 100%
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đồ gá định vị nhanh và bảng tính giá vốn – công lao động chuẩn xưởng Maker
- Sản phẩm đầu ra tự kiểm chứng: Bộ đồ gá định vị nhanh và bảng tính giá vốn – công lao động chuẩn xưởng Maker

**Tags:** #toy5_robotics_boardgame_design_14_25 #day23 #repeatable_workshop_jigs #maker_unit_costing_model

---

## Day 24 — Ôn Tập Chương 2 & Toàn Học Viện Đồ Chơi (0–25 Tuổi): Hành Trình Xuyên Suốt Từ Lục Lạc Sơ Sinh Đến Cỗ Máy `Automata`, Robot `ESP32` & `Phygital Boardgame`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp tư duy thiết kế lấy con người làm trung tâm, an toàn cơ–điện–hóa và thẩm mỹ thủ công bền vững
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`): Tính vị trí dây lèo 3 điểm (`Bridle Point`) tự điều chỉnh góc tới khi gặp gió giật để diều không bổ ; Day 21 (Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng): Gấp phẳng hoàn toàn dày 5cm treo sau xe và tính hệ số an toàn cơ học `>= 2.5` cho mọi mối ghép vải–g; Day 22 (Xu Hướng Đỉnh Cao `Hybrid Phygital Boardgame`: Bàn Cờ Gỗ Chiến Thuật Truyền Thống Kết Hợp Tháp Trung Tâm Điện Tử (`ESP32 + NFC + Âm Thanh/Đèn`) Đóng Vai Quản Trò Bí Ẩn): Người chơi vẫn cầm quân gỗ, xào bài giấy ấm áp mắt không phải dán vào điện thoại, trong khi Tháp tru; Day 23 (Tổ Chức Sản Xuất Lô Nhỏ `5–10 Bộ Quà Tặng Thủ Công Đồng Nhất`: Chế Tạo Bộ Đồ Gá Cữ Khoan/Cắt (`Production Jigs`), Tính Giá Thành Toàn Phần & Chụp Ảnh Sản Phẩm): Khi có đồ gá chuẩn, làm 5 bộ chỉ mất thời gian gấp đôi làm 1 bộ lẻ và mọi chi tiết hoán đổi lắp vừa 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản đồ năng lực toàn diện của Nhà Thiết Kế & Chế Tạo Đồ Chơi Sáng Tạo
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản đồ năng lực toàn diện của Nhà Thiết Kế & Chế Tạo Đồ Chơi Sáng Tạo; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp tư duy thiết kế lấy con người làm trung tâm, an toàn cơ–điện–hóa và thẩm mỹ thủ công b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Chương 2 & Toàn Học Viện Đồ Chơi (0–25 Tuổi): Hành Trình Xuyên Suốt Từ Lục Lạc Sơ Sinh Đến Cỗ Máy `Automata`, Robot `ESP32` & `Phygital Boardgame`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp tư duy thiết kế lấy con người làm trung tâm, an toàn cơ–điện–hóa và thẩm mỹ thủ công bền vững
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản đồ năng lực toàn diện của Nhà Thiết Kế & Chế Tạo Đồ Chơi Sáng Tạo
- Sản phẩm đầu ra tự kiểm chứng: Bản đồ năng lực toàn diện của Nhà Thiết Kế & Chế Tạo Đồ Chơi Sáng Tạo

**Tags:** #toy5_robotics_boardgame_design_14_25 #day24 #review #lifespan_play_engineering #phygital_kinetic_design

---

## Day 25 — Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay cối xay cơ học thật
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ (Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau trong sai số <3%)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tài liệu thiết kế trò chơi gốc (`Game Design Document v1.0`)
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tài liệu thiết kế trò chơi gốc (`Game Design Document v1.0`); Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay cối xay cơ học thật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tài liệu thiết kế trò chơi gốc (`Game Design Document v1.0`)
- Sản phẩm đầu ra tự kiểm chứng: Tài liệu thiết kế trò chơi gốc (`Game Design Document v1.0`)

**Tags:** #toy5_robotics_boardgame_design_14_25 #day25 #aetherpolis_gdd_core #worldbuilding_stem

---

## Day 26 — Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau trong sai số <3%
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)): Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay cối xa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn (Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tính cân bằng kinh tế toàn bộ 3 thời kỳ ván đấu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tính cân bằng kinh tế toàn bộ 3 thời kỳ ván đấu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau trong sai số <3%
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tính cân bằng kinh tế toàn bộ 3 thời kỳ ván đấu
- Sản phẩm đầu ra tự kiểm chứng: Bảng tính cân bằng kinh tế toàn bộ 3 thời kỳ ván đấu

**Tags:** #toy5_robotics_boardgame_design_14_25 #day26 #tri_path_victory_math #economy_spreadsheet

---

## Day 27 — Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)): Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay cối xa; Day 26 (Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ): Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học) (Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý STEM)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ sở dữ liệu thông số 48 lá bài phát minh đã rà soát vòng lặp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ sở dữ liệu thông số 48 lá bài phát minh đã rà soát vòng lặp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ sở dữ liệu thông số 48 lá bài phát minh đã rà soát vòng lặp
- Sản phẩm đầu ra tự kiểm chứng: Cơ sở dữ liệu thông số 48 lá bài phát minh đã rà soát vòng lặp

**Tags:** #toy5_robotics_boardgame_design_14_25 #day27 #card_synergy_matrix #infinite_loop_guard

---

## Day 28 — Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý STEM
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)): Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay cối xa; Day 26 (Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ): Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau t; Day 27 (Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn): Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa` (Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế thông số 4 bảng Phường hội người chơi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế thông số 4 bảng Phường hội người chơi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý STEM
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế thông số 4 bảng Phường hội người chơi
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế thông số 4 bảng Phường hội người chơi

**Tags:** #toy5_robotics_boardgame_design_14_25 #day28 #four_engineer_guilds #faction_tech_trees

---

## Day 29 — Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)): Kết hợp đặt công nhân xây công trình gỗ 3D trên đảo lục giác với quản lý lưới năng lượng quay cối xa; Day 26 (Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ): Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau t; Day 27 (Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn): Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi; Day 28 (Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)): Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý S
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà (Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện')
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ thẻ điều khiển đối thủ Automa và 5 kịch bản chiến dịch
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ thẻ điều khiển đối thủ Automa và 5 kịch bản chiến dịch; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ thẻ điều khiển đối thủ Automa và 5 kịch bản chiến dịch
- Sản phẩm đầu ra tự kiểm chứng: Bộ thẻ điều khiển đối thủ Automa và 5 kịch bản chiến dịch

**Tags:** #toy5_robotics_boardgame_design_14_25 #day29 #five_scenario_solo_campaign #solo_automa_ai

---

## Day 30 — Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ): Đảm bảo cả 3 con đường chiến thắng (Khoa học, Kiến trúc, Sinh thái) đều có điểm kỳ vọng ngang nhau t; Day 27 (Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn): Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi; Day 28 (Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)): Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý S; Day 29 (Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`): Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)' (Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời tiết + Màn OLED ẩn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Nhật ký tinh gọn luật chơi phiên bản v1.2 giảm thời gian chờ lượt
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Nhật ký tinh gọn luật chơi phiên bản v1.2 giảm thời gian chờ lượt; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Nhật ký tinh gọn luật chơi phiên bản v1.2 giảm thời gian chờ lượt
- Sản phẩm đầu ra tự kiểm chứng: Nhật ký tinh gọn luật chơi phiên bản v1.2 giảm thời gian chờ lượt

**Tags:** #toy5_robotics_boardgame_design_14_25 #day30 #rapid_paper_playtest #downtime_reduction

---

## Day 31 — Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời tiết + Màn OLED ẩn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn): Kiểm tra chéo từng cặp lá bài ngăn chặn tổ hợp sinh tài nguyên vô tận làm hỏng ván chơi; Day 28 (Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)): Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý S; Day 29 (Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`): Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào; Day 30 (Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà): Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết (Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạnh ra chính diện)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ khối cơ khí – mạch điện ESP32 cho Tháp trung tâm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ khối cơ khí – mạch điện ESP32 cho Tháp trung tâm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời tiết + Màn OLED ẩn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ khối cơ khí – mạch điện ESP32 cho Tháp trung tâm
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ khối cơ khí – mạch điện ESP32 cho Tháp trung tâm

**Tags:** #toy5_robotics_boardgame_design_14_25 #day31 #chronos_tower_mechatronics #nfc_tower_spec

---

## Day 32 — Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạnh ra chính diện
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)): Mỗi phường hội sở hữu bảng điều khiển cá nhân và kỹ năng mở khóa riêng biệt tôn vinh các nguyên lý S; Day 29 (Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`): Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào; Day 30 (Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà): Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'; Day 31 (Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'): Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang) (Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọn cực nhanh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tệp CAD 3D trọn bộ cơ cấu truyền động bên trong Tháp trung tâm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tệp CAD 3D trọn bộ cơ cấu truyền động bên trong Tháp trung tâm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / G
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạnh ra chính diện
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tệp CAD 3D trọn bộ cơ cấu truyền động bên trong Tháp trung tâm
- Sản phẩm đầu ra tự kiểm chứng: Tệp CAD 3D trọn bộ cơ cấu truyền động bên trong Tháp trung tâm

**Tags:** #toy5_robotics_boardgame_design_14_25 #day32 #tower_geneva_cad_model #bevel_indexer_cad

---

## Day 33 — Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọn cực nhanh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`): Cho phép người làm tự thưởng thức trọn vẹn tác phẩm của mình vào bất kỳ buổi tối nào; Day 30 (Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà): Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'; Day 31 (Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'): Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời t; Day 32 (Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết): Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch (Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bản vẽ và dưỡng gia công 19 ô địa hình lục giác ba chiều
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bản vẽ và dưỡng gia công 19 ô địa hình lục giác ba chiều; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọn cực nhanh
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bản vẽ và dưỡng gia công 19 ô địa hình lục giác ba chiều
- Sản phẩm đầu ra tự kiểm chứng: Bộ bản vẽ và dưỡng gia công 19 ô địa hình lục giác ba chiều

**Tags:** #toy5_robotics_boardgame_design_14_25 #day33 #interlocking_3d_hex_tiles #dovetail_hex_map

---

## Day 34 — Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà): Áp dụng nguyên tắc 'Thất bại nhanh trên giấy rẻ tiền trước khi đụng vào gỗ và mạch điện'; Day 31 (Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'): Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời t; Day 32 (Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết): Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạ; Day 33 (Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)): Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng` (Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 bảng điều khiển hai lớp cao cấp cho 4 Phường hội
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 bảng điều khiển hai lớp cao cấp cho 4 Phường hội; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 bảng điều khiển hai lớp cao cấp cho 4 Phường hội
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 bảng điều khiển hai lớp cao cấp cho 4 Phường hội

**Tags:** #toy5_robotics_boardgame_design_14_25 #day34 #recessed_dual_layer_boards #die_cut_player_mat

---

## Day 35 — Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'): Tháp tích hợp: Trống xoay cơ cấu Geneva báo mùa + Đầu đọc thẻ sự kiện NFC + Vòng đèn NeoPixel thời t; Day 32 (Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết): Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạ; Day 33 (Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)): Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọ; Day 34 (Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch): Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ` (Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trọn bộ 80 quân gỗ kiến trúc và nhân vật phân theo 4 màu
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trọn bộ 80 quân gỗ kiến trúc và nhân vật phân theo 4 màu; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trọn bộ 80 quân gỗ kiến trúc và nhân vật phân theo 4 màu
- Sản phẩm đầu ra tự kiểm chứng: Trọn bộ 80 quân gỗ kiến trúc và nhân vật phân theo 4 màu

**Tags:** #toy5_robotics_boardgame_design_14_25 #day35 #jig_crafted_wooden_meeples #batch_token_sanding

---

## Day 36 — Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết): Mỗi khi kết thúc 1 vòng chơi, bánh xe Geneva tự nhích đúng 60 độ xoay biểu tượng Nắng / Mưa / Gió Mạ; Day 33 (Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)): Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọ; Day 34 (Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch): Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét; Day 35 (Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`): Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm (Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-48`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 19 mảnh ghép bản đồ lục giác 3D hoàn thiện bề mặt chống ẩm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 19 mảnh ghép bản đồ lục giác 3D hoàn thiện bề mặt chống ẩm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 19 mảnh ghép bản đồ lục giác 3D hoàn thiện bề mặt chống ẩm
- Sản phẩm đầu ra tự kiểm chứng: Bộ 19 mảnh ghép bản đồ lục giác 3D hoàn thiện bề mặt chống ẩm

**Tags:** #toy5_robotics_boardgame_design_14_25 #day36 #scenic_hex_board_craft #terrain_contrast_stain

---

## Day 37 — Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-48`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)): Các ô địa hình ăn khớp phẳng chắc chắn không xô lệch khi người chơi đặt công trình nhưng nhấc thu dọ; Day 34 (Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch): Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét; Day 35 (Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`): Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh; Day 36 (Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`): Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`) (Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp huyền ảo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung cơ khí Tháp trung tâm vận hành chuẩn xác góc chia 60 độ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung cơ khí Tháp trung tâm vận hành chuẩn xác góc chia 60 độ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `2
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-48`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung cơ khí Tháp trung tâm vận hành chuẩn xác góc chia 60 độ
- Sản phẩm đầu ra tự kiểm chứng: Khung cơ khí Tháp trung tâm vận hành chuẩn xác góc chia 60 độ

**Tags:** #toy5_robotics_boardgame_design_14_25 #day37 #tower_bearing_assembly #stepper_geneva_fit

---

## Day 38 — Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp huyền ảo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch): Mặt trên khoét các ô vuông nhỏ 9×9mm dán chồng lên tấm nền dưới in thang vạch sắc nét; Day 35 (Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`): Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh; Day 36 (Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`): Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng; Day 37 (Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm): Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện (Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bo mạch điện tử lắp gọn trong đế tháp có công tắc và cổng sạc USB-C
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bo mạch điện tử lắp gọn trong đế tháp có công tắc và cổng sạc USB-C; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp huyền ảo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bo mạch điện tử lắp gọn trong đế tháp có công tắc và cổng sạc USB-C
- Sản phẩm đầu ra tự kiểm chứng: Bo mạch điện tử lắp gọn trong đế tháp có công tắc và cổng sạc USB-C

**Tags:** #toy5_robotics_boardgame_design_14_25 #day38 #tower_pcb_light_baffles #nfc_antenna_slot

---

## Day 39 — Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hành
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`): Dùng cữ chặn cưa và khuôn dán đồng nhất tạo 80 quân cờ gỗ sắc sảo mài nhẵn góc cạnh; Day 36 (Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`): Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng; Day 37 (Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm): Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-; Day 38 (Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)): Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật` (Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Firmware điều khiển Tháp trung tâm kèm chế độ dự phòng thuần cơ học
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Firmware điều khiển Tháp trung tâm kèm chế độ dự phòng thuần cơ học; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học so
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hành
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Firmware điều khiển Tháp trung tâm kèm chế độ dự phòng thuần cơ học
- Sản phẩm đầu ra tự kiểm chứng: Firmware điều khiển Tháp trung tâm kèm chế độ dự phòng thuần cơ học

**Tags:** #toy5_robotics_boardgame_design_14_25 #day39 #graceful_offline_boardgame #hybrid_fallback_mode

---

## Day 40 — Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`): Phối màu địa hình dịu mắt đảm bảo quân cờ của cả 4 người chơi đứng bên trên đều nổi bật rõ ràng; Day 37 (Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm): Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-; Day 38 (Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)): Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp h; Day 39 (Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện): Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc (Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp là kích hoạt ngay hiệ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tệp dàn trang in ấn hai mặt có vạch cắt chuẩn xác cho 76 lá bài
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tệp dàn trang in ấn hai mặt có vạch cắt chuẩn xác cho 76 lá bài; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tệp dàn trang in ấn hai mặt có vạch cắt chuẩn xác cho 76 lá bài
- Sản phẩm đầu ra tự kiểm chứng: Tệp dàn trang in ấn hai mặt có vạch cắt chuẩn xác cho 76 lá bài

**Tags:** #toy5_robotics_boardgame_design_14_25 #day40 #accessible_card_typesetting #bleed_cut_marks

---

## Day 41 — Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp là kích hoạt ngay hiệu ứng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm): Kiểm tra quay thử bằng tay nhẹ như lông hồng không một điểm vướng trước khi gắn động cơ bước `28BYJ-; Day 38 (Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)): Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp h; Day 39 (Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện): Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hà; Day 40 (Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`): Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`) (Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 76 lá bài hoàn thiện bo góc mượt tích hợp tem NFC ẩn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 76 lá bài hoàn thiện bo góc mượt tích hợp tem NFC ẩn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ T
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp là kích hoạt ngay hiệu ứng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 76 lá bài hoàn thiện bo góc mượt tích hợp tem NFC ẩn
- Sản phẩm đầu ra tự kiểm chứng: Bộ 76 lá bài hoàn thiện bo góc mượt tích hợp tem NFC ẩn

**Tags:** #toy5_robotics_boardgame_design_14_25 #day41 #ntag213_laminated_cards #invisible_rfid_core

---

## Day 42 — Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)): Thiết kế lồng che sáng chia khoang cho từng bóng LED để ánh sáng hắt qua các ô cửa sổ tháp đều đẹp h; Day 39 (Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện): Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hà; Day 40 (Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`): Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối; Day 41 (Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc): Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square` (Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tháp đổ xúc xắc gỗ lót dạ gập phẳng nằm gọn vào khay hộp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tháp đổ xúc xắc gỗ lót dạ gập phẳng nằm gọn vào khay hộp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tháp đổ xúc xắc gỗ lót dạ gập phẳng nằm gọn vào khay hộp
- Sản phẩm đầu ra tự kiểm chứng: Tháp đổ xúc xắc gỗ lót dạ gập phẳng nằm gọn vào khay hộp

**Tags:** #toy5_robotics_boardgame_design_14_25 #day42 #baffled_felt_dice_tower #acoustic_damping_felt

---

## Day 43 — Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện): Vẫn chơi trọn vẹn được ngay cả khi người chơi tắt điện hoặc không sạc pin nhờ kim chỉ cơ học song hà; Day 40 (Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`): Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối; Day 41 (Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc): Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp l; Day 42 (Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)): Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số (Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng điểm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 6 xúc xắc biểu tượng khắc sâu tô màu tương phản rõ nét
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 6 xúc xắc biểu tượng khắc sâu tô màu tương phản rõ nét; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 6 xúc xắc biểu tượng khắc sâu tô màu tương phản rõ nét
- Sản phẩm đầu ra tự kiểm chứng: Bộ 6 xúc xắc biểu tượng khắc sâu tô màu tương phản rõ nét

**Tags:** #toy5_robotics_boardgame_design_14_25 #day43 #balanced_custom_wood_dice #dice_fairness_check

---

## Day 44 — Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng điểm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`): Kiểm tra kích thước chữ tối thiểu >= 9pt đọc rõ dưới ánh đèn vàng ấm phòng khách buổi tối; Day 41 (Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc): Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp l; Day 42 (Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)): Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya; Day 43 (Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`): Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào (Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quyền cầm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 bánh xe đếm điểm hàng chục – hàng đơn vị có khấc khóa
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 bánh xe đếm điểm hàng chục – hàng đơn vị có khấc khóa; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng điểm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 bánh xe đếm điểm hàng chục – hàng đơn vị có khấc khóa
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 bánh xe đếm điểm hàng chục – hàng đơn vị có khấc khóa

**Tags:** #toy5_robotics_boardgame_design_14_25 #day44 #detent_dual_wheel_counter #tactile_score_tracker

---

## Day 45 — Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quyền cầm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc): Lá bài có chip NFC mỏng đúng bằng lá bài thường không thể phân biệt bằng tay nhưng đặt vào bệ Tháp l; Day 42 (Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)): Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya; Day 43 (Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`): Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ; Day 44 (Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số): Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh (Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạnh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quân hiệu Thủ lĩnh vòng đấu tích hợp cơ cấu cam chuyển động mini
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quân hiệu Thủ lĩnh vòng đấu tích hợp cơ cấu cam chuyển động mini; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quyền cầm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quân hiệu Thủ lĩnh vòng đấu tích hợp cơ cấu cam chuyển động mini
- Sản phẩm đầu ra tự kiểm chứng: Quân hiệu Thủ lĩnh vòng đấu tích hợp cơ cấu cam chuyển động mini

**Tags:** #toy5_robotics_boardgame_design_14_25 #day45 #capstone #kinetic_first_player_badge

---

## Day 46 — Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạnh
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)): Ba bậc vát đảo chiều bên trong đảm bảo xúc xắc lăn ngẫu nhiên công bằng và êm tai lúc khuya; Day 43 (Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`): Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ; Day 44 (Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số): Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng; Day 45 (Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào): Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi (Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản cập nhật cân bằng cuối cùng `Balance Patch v2.0`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản cập nhật cân bằng cuối cùng `Balance Patch v2.0`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạnh
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản cập nhật cân bằng cuối cùng `Balance Patch v2.0`
- Sản phẩm đầu ra tự kiểm chứng: Bản cập nhật cân bằng cuối cùng `Balance Patch v2.0`

**Tags:** #toy5_robotics_boardgame_design_14_25 #day46 #capstone #physical_balance_tuning

---

## Day 47 — Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`): Kiểm tra phân phối ngẫu nhiên 120 lần gieo thực nghiệm xác nhận không lệch mặt nặng nhẹ; Day 44 (Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số): Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng; Day 45 (Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào): Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quy; Day 46 (Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh): Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi (Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản biên tập hoàn chỉnh Sách luật chơi kèm Tờ tham chiếu nhanh 1 trang cho mỗi người chơi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản biên tập hoàn chỉnh Sách luật chơi kèm Tờ tham chiếu nhanh 1 trang cho mỗi người chơi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản biên tập hoàn chỉnh Sách luật chơi kèm Tờ tham chiếu nhanh 1 trang cho mỗi người chơi
- Sản phẩm đầu ra tự kiểm chứng: Bản biên tập hoàn chỉnh Sách luật chơi kèm Tờ tham chiếu nhanh 1 trang cho mỗi người chơi

**Tags:** #toy5_robotics_boardgame_design_14_25 #day47 #capstone #player_aid_reference_cards

---

## Day 48 — Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số): Cơ cấu lưỡi gà đàn hồi nhỏ khớp vào răng trong đĩa số tạo cảm giác 'tách–tách' thỏa mãn mỗi khi cộng; Day 45 (Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào): Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quy; Day 46 (Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh): Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạ; Day 47 (Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi): Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm) (Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xúc xắc và các khay qu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 thẻ tra cứu nhanh hai mặt chống thấm nước
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 thẻ tra cứu nhanh hai mặt chống thấm nước; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 thẻ tra cứu nhanh hai mặt chống thấm nước
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 thẻ tra cứu nhanh hai mặt chống thấm nước

**Tags:** #toy5_robotics_boardgame_design_14_25 #day48 #capstone #turn_summary_player_aids

---

## Day 49 — Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xúc xắc và các khay quân
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào): Biến vật đánh dấu lượt đi đầu thành một món trang sức cơ khí ai trên bàn chơi cũng háo hức giành quy; Day 46 (Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh): Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạ; Day 47 (Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi): Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật; Day 48 (Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi): Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm (Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản vẽ kỹ thuật Hộp gỗ mộng ngón tay và hệ khay định hình 2 tầng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản vẽ kỹ thuật Hộp gỗ mộng ngón tay và hệ khay định hình 2 tầng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xúc xắc và các khay quân
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản vẽ kỹ thuật Hộp gỗ mộng ngón tay và hệ khay định hình 2 tầng
- Sản phẩm đầu ra tự kiểm chứng: Bản vẽ kỹ thuật Hộp gỗ mộng ngón tay và hệ khay định hình 2 tầng

**Tags:** #toy5_robotics_boardgame_design_14_25 #day49 #capstone #finger_joint_collector_box

---

## Day 50 — Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh): Ghi chép thời lượng trung bình mỗi ván đạt chuẩn 50 phút và điều chỉnh 4 lá bài đang hơi lệch sức mạ; Day 47 (Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi): Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật; Day 48 (Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi): Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu; Day 49 (Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)): Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xú
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!) (Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuông)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thân hộp gỗ cứng cáp vuông vức không sai lệch đường chéo
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thân hộp gỗ cứng cáp vuông vức không sai lệch đường chéo; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thân hộp gỗ cứng cáp vuông vức không sai lệch đường chéo
- Sản phẩm đầu ra tự kiểm chứng: Thân hộp gỗ cứng cáp vuông vức không sai lệch đường chéo

**Tags:** #toy5_robotics_boardgame_design_14_25 #day50 #capstone #square_diagonal_box_build

---

## Day 51 — Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuông
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi): Bổ sung sơ đồ minh họa lượt mẫu đầu tiên có mũi tên từng bước ngay trang đôi mở đầu sách luật; Day 48 (Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi): Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu; Day 49 (Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)): Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xú; Day 50 (Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm): Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa (Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 2 khay ngân hàng tài nguyên lòng cong thông minh rút thời gian bày bàn xuống 90 giây
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 2 khay ngân hàng tài nguyên lòng cong thông minh rút thời gian bày bàn xuống 90 giây; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt gó
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuông
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 2 khay ngân hàng tài nguyên lòng cong thông minh rút thời gian bày bàn xuống 90 giây
- Sản phẩm đầu ra tự kiểm chứng: Bộ 2 khay ngân hàng tài nguyên lòng cong thông minh rút thời gian bày bàn xuống 90 giây

**Tags:** #toy5_robotics_boardgame_design_14_25 #day51 #capstone #curved_scoop_resource_tray

---

## Day 52 — Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 48 (Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi): Giúp người mới không cần chuyền tay hỏi lại sách luật giữa ván đấu; Day 49 (Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)): Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xú; Day 50 (Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm): Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung; Day 51 (Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)): Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng (Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt hộp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ khay định hình nội thất hộp chống xóc hoàn hảo
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ khay định hình nội thất hộp chống xóc hoàn hảo; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ khay định hình nội thất hộp chống xóc hoàn hảo
- Sản phẩm đầu ra tự kiểm chứng: Hệ khay định hình nội thất hộp chống xóc hoàn hảo

**Tags:** #toy5_robotics_boardgame_design_14_25 #day52 #capstone #sleeved_card_well_insert

---

## Day 53 — Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt hộp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 49 (Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)): Tính toán chính xác thể tích khoang chứa cho cả Tháp trung tâm, 19 ô đảo, 4 bảng người chơi, tháp xú; Day 50 (Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm): Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung; Day 51 (Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)): Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuô; Day 52 (Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa): Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn! (Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mặt nắp hộp nghệ thuật khảm gỗ nổi 3D độc bản
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mặt nắp hộp nghệ thuật khảm gỗ nổi 3D độc bản; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt hộp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mặt nắp hộp nghệ thuật khảm gỗ nổi 3D độc bản
- Sản phẩm đầu ra tự kiểm chứng: Mặt nắp hộp nghệ thuật khảm gỗ nổi 3D độc bản

**Tags:** #toy5_robotics_boardgame_design_14_25 #day53 #capstone #layered_wood_relief_lid

---

## Day 54 — Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 50 (Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm): Kiểm tra đường chéo hai góc bằng nhau tuyệt đối đảm bảo nắp hộp trượt ra vào êm như nhung; Day 51 (Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)): Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuô; Day 52 (Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa): Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị; Day 53 (Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng): Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp (Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chế độ Đèn bàn thông minh kiêm Đồng hồ trang trí cho Tháp trung tâm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chế độ Đèn bàn thông minh kiêm Đồng hồ trang trí cho Tháp trung tâm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chế độ Đèn bàn thông minh kiêm Đồng hồ trang trí cho Tháp trung tâm
- Sản phẩm đầu ra tự kiểm chứng: Chế độ Đèn bàn thông minh kiêm Đồng hồ trang trí cho Tháp trung tâm

**Tags:** #toy5_robotics_boardgame_design_14_25 #day54 #capstone #dual_purpose_desk_art_mode

---

## Day 55 — Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)): Vát cong đáy trong của khay gỗ để ngón tay vuốt nhẹ là lấy được quân nhỏ mà không bị mắc kẹt góc vuô; Day 52 (Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa): Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị; Day 53 (Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng): Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt ; Day 54 (Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!): Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`) (Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn chơi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ nạp kịch bản mở rộng chạy offline một tệp HTML duy nhất
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ nạp kịch bản mở rộng chạy offline một tệp HTML duy nhất; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ nạp kịch bản mở rộng chạy offline một tệp HTML duy nhất
- Sản phẩm đầu ra tự kiểm chứng: Công cụ nạp kịch bản mở rộng chạy offline một tệp HTML duy nhất

**Tags:** #toy5_robotics_boardgame_design_14_25 #day55 #capstone #custom_scenario_editor

---

## Day 56 — Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn chơi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 52 (Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa): Lắc nghiêng hộp 90 độ hay dựng đứng trên kệ sách mọi chi tiết bên trong vẫn nằm im đúng ổ định vị; Day 53 (Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng): Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt ; Day 54 (Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!): Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày; Day 55 (Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp): Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp (Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Toàn bộ cấu phần gỗ được phủ bảo vệ và đánh bóng hoàn mỹ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Toàn bộ cấu phần gỗ được phủ bảo vệ và đánh bóng hoàn mỹ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn chơi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Toàn bộ cấu phần gỗ được phủ bảo vệ và đánh bóng hoàn mỹ
- Sản phẩm đầu ra tự kiểm chứng: Toàn bộ cấu phần gỗ được phủ bảo vệ và đánh bóng hoàn mỹ

**Tags:** #toy5_robotics_boardgame_design_14_25 #day56 #capstone #hardwax_oil_tactile_finish

---

## Day 57 — Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 53 (Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng): Phối màu tự nhiên giữa gỗ sáng màu và gỗ sẫm màu tạo bức phù điêu thành phố bánh răng ngay trên mặt ; Day 54 (Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!): Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày; Day 55 (Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp): Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau; Day 56 (Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)): Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC` (Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu tiên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ấn bản Sách luật và Sổ chiến dịch đóng gáy chỉ thủ công sắc nét
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ấn bản Sách luật và Sổ chiến dịch đóng gáy chỉ thủ công sắc nét; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ấn bản Sách luật và Sổ chiến dịch đóng gáy chỉ thủ công sắc nét
- Sản phẩm đầu ra tự kiểm chứng: Ấn bản Sách luật và Sổ chiến dịch đóng gáy chỉ thủ công sắc nét

**Tags:** #toy5_robotics_boardgame_design_14_25 #day57 #capstone #hand_stitched_rulebook

---

## Day 58 — Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu tiên
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 54 (Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!): Một món đồ chơi không nằm phủ bụi trong tủ mà tỏa sáng hữu ích trên bàn làm việc mỗi ngày; Day 55 (Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp): Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau; Day 56 (Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)): Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn; Day 57 (Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp): Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp (Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản kiểm định kỹ thuật điện – cơ – bao bì xuất xưởng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản kiểm định kỹ thuật điện – cơ – bao bì xuất xưởng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu tiên
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản kiểm định kỹ thuật điện – cơ – bao bì xuất xưởng
- Sản phẩm đầu ra tự kiểm chứng: Biên bản kiểm định kỹ thuật điện – cơ – bao bì xuất xưởng

**Tags:** #toy5_robotics_boardgame_design_14_25 #day58 #capstone #transport_and_power_audit

---

## Day 59 — Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 55 (Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp): Kiến trúc mở cho phép người chơi tự sáng tác thêm mùa giải mới không giới hạn về sau; Day 56 (Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)): Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn; Day 57 (Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp): Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn; Day 58 (Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`): Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ (Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 8 thẻ và 4 quân Khinh khí cầu mở rộng gắn khớp liền mạch
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 8 thẻ và 4 quân Khinh khí cầu mở rộng gắn khớp liền mạch; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 8 thẻ và 4 quân Khinh khí cầu mở rộng gắn khớp liền mạch
- Sản phẩm đầu ra tự kiểm chứng: Bộ 8 thẻ và 4 quân Khinh khí cầu mở rộng gắn khớp liền mạch

**Tags:** #toy5_robotics_boardgame_design_14_25 #day59 #capstone #modular_expansion_pack

---

## Day 60 — Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 56 (Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)): Giữ nguyên cảm giác vân gỗ mộc mạc ấm áp dưới đầu ngón tay mà chống bám vết nước trà/cà phê trên bàn; Day 57 (Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp): Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn; Day 58 (Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`): Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu ; Day 59 (Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp): Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang) (Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 năm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ tài chính và định mức sản xuất thủ công chuyên nghiệp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ tài chính và định mức sản xuất thủ công chuyên nghiệp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ tài chính và định mức sản xuất thủ công chuyên nghiệp
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ tài chính và định mức sản xuất thủ công chuyên nghiệp

**Tags:** #toy5_robotics_boardgame_design_14_25 #day60 #capstone #full_craft_bom_accounting

---

## Day 61 — Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 năm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp): Gấp phẳng hoàn toàn trên bàn chơi và dùng giấy định lượng dày mịn không lóa đèn; Day 58 (Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`): Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu ; Day 59 (Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp): Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo; Day 60 (Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ): Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Đại Đồ Án (Ngày 38/40): Dựng Ánh Sáng Tản Nhẹ Chụp Bộ Ảnh Hồ Sơ Thiết Kế & Quay Video 2 Phút Trình Diễn Toàn Cảnh Lượt Chơi Kèm Hiệu Ứng Tháp Khí Hậu (Lưu giữ tư liệu trực quan sắc nét cho Portfolio cá nhân của một Nhà sáng tạo sản phẩm đa ngành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kit bảo trì trọn đời kèm sơ đồ tháo lắp bảo dưỡng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kit bảo trì trọn đời kèm sơ đồ tháo lắp bảo dưỡng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 năm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kit bảo trì trọn đời kèm sơ đồ tháo lắp bảo dưỡng
- Sản phẩm đầu ra tự kiểm chứng: Bộ kit bảo trì trọn đời kèm sơ đồ tháo lắp bảo dưỡng

**Tags:** #toy5_robotics_boardgame_design_14_25 #day61 #capstone #heirloom_serviceability_kit

---

## Day 62 — Đại Đồ Án (Ngày 38/40): Dựng Ánh Sáng Tản Nhẹ Chụp Bộ Ảnh Hồ Sơ Thiết Kế & Quay Video 2 Phút Trình Diễn Toàn Cảnh Lượt Chơi Kèm Hiệu Ứng Tháp Khí Hậu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu giữ tư liệu trực quan sắc nét cho Portfolio cá nhân của một Nhà sáng tạo sản phẩm đa ngành
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 58 (Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`): Đảm bảo cất hộp 3 tháng lấy ra bấm nút Tháp vẫn còn đầy pin và nhận thẻ NFC tức khắc ở lần chạm đầu ; Day 59 (Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp): Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo; Day 60 (Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ): Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao; Day 61 (Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang)): Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 năm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Đại Đồ Án (Ngày 39/40): Tổ Chức Đêm Trải Nghiệm Ván Đấu Nghiệm Thu Thực Tế (Chơi Cả Chế Độ Đầy Đủ Có Tháp Điện Tử Lẫn Chế Độ Thuần Cơ Khí) (Xác nhận cảm giác sờ nắm quân gỗ, nhịp độ chiến thuật cuốn hút và niềm vui kết nối quanh bàn chơi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ ảnh kỹ thuật và kịch bản trình diễn sản phẩm hoàn chỉnh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ ảnh kỹ thuật và kịch bản trình diễn sản phẩm hoàn chỉnh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu giữ tư liệu trực quan sắc nét cho Portfolio cá nhân của một Nhà sáng tạo sản phẩm đa ngành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 38/40): Dựng Ánh Sáng Tản Nhẹ Chụp Bộ Ảnh Hồ Sơ Thiết Kế & Quay Video 2 Phút Trình Diễn Toàn Cảnh Lượt Chơi Kèm Hiệu Ứng Tháp Khí Hậu
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu giữ tư liệu trực quan sắc nét cho Portfolio cá nhân của một Nhà sáng tạo sản phẩm đa ngành
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ ảnh kỹ thuật và kịch bản trình diễn sản phẩm hoàn chỉnh
- Sản phẩm đầu ra tự kiểm chứng: Bộ ảnh kỹ thuật và kịch bản trình diễn sản phẩm hoàn chỉnh

**Tags:** #toy5_robotics_boardgame_design_14_25 #day62 #capstone #maker_portfolio_showcase

---

## Day 63 — Đại Đồ Án (Ngày 39/40): Tổ Chức Đêm Trải Nghiệm Ván Đấu Nghiệm Thu Thực Tế (Chơi Cả Chế Độ Đầy Đủ Có Tháp Điện Tử Lẫn Chế Độ Thuần Cơ Khí)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận cảm giác sờ nắm quân gỗ, nhịp độ chiến thuật cuốn hút và niềm vui kết nối quanh bàn chơi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 59 (Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp): Để dành sẵn 1 ngăn trống tiêu chuẩn trong khay hộp đón nhận bản mở rộng tự làm tiếp theo; Day 60 (Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ): Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao; Day 61 (Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang)): Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 năm; Day 62 (Đại Đồ Án (Ngày 38/40): Dựng Ánh Sáng Tản Nhẹ Chụp Bộ Ảnh Hồ Sơ Thiết Kế & Quay Video 2 Phút Trình Diễn Toàn Cảnh Lượt Chơi Kèm Hiệu Ứng Tháp Khí Hậu): Lưu giữ tư liệu trực quan sắc nét cho Portfolio cá nhân của một Nhà sáng tạo sản phẩm đa ngành
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Đại Đồ Án (Ngày 40/40): Tổng Kết Toàn Bộ Học Viện Thiết Kế & Chế Tạo Đồ Chơi – STEM (0–25 Tuổi) & Đóng Gói Kho Bản Vẽ Cá Nhân (Khép lại hành trình 5 Khóa học liên thông từ đồ chơi sơ sinh an toàn đến cơ khí Automata, robot không dây và kiệt tác Ph)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản đánh giá trải nghiệm người chơi thực tế đạt điểm tối đa
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản đánh giá trải nghiệm người chơi thực tế đạt điểm tối đa; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận cảm giác sờ nắm quân gỗ, nhịp độ chiến thuật cuốn hút và niềm vui kết nối quanh bàn ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 39/40): Tổ Chức Đêm Trải Nghiệm Ván Đấu Nghiệm Thu Thực Tế (Chơi Cả Chế Độ Đầy Đủ Có Tháp Điện Tử Lẫn Chế Độ Thuần Cơ Khí)
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận cảm giác sờ nắm quân gỗ, nhịp độ chiến thuật cuốn hút và niềm vui kết nối quanh bàn chơi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản đánh giá trải nghiệm người chơi thực tế đạt điểm tối đa
- Sản phẩm đầu ra tự kiểm chứng: Biên bản đánh giá trải nghiệm người chơi thực tế đạt điểm tối đa

**Tags:** #toy5_robotics_boardgame_design_14_25 #day63 #capstone #live_tabletop_acceptance

---

## Day 64 — Đại Đồ Án (Ngày 40/40): Tổng Kết Toàn Bộ Học Viện Thiết Kế & Chế Tạo Đồ Chơi – STEM (0–25 Tuổi) & Đóng Gói Kho Bản Vẽ Cá Nhân
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi) | Chương: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) | Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khép lại hành trình 5 Khóa học liên thông từ đồ chơi sơ sinh an toàn đến cơ khí Automata, robot không dây và kiệt tác Phygital Boardgame
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 60 (Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ): Tính toán chi tiết chi phí gỗ, giấy mỹ thuật, linh kiện ESP32/NFC và khấu hao vật tư tiêu hao; Day 61 (Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang)): Phong cách của những sản phẩm thủ công truyền đời: người sở hữu luôn tự bảo dưỡng được sau 10 năm; Day 62 (Đại Đồ Án (Ngày 38/40): Dựng Ánh Sáng Tản Nhẹ Chụp Bộ Ảnh Hồ Sơ Thiết Kế & Quay Video 2 Phút Trình Diễn Toàn Cảnh Lượt Chơi Kèm Hiệu Ứng Tháp Khí Hậu): Lưu giữ tư liệu trực quan sắc nét cho Portfolio cá nhân của một Nhà sáng tạo sản phẩm đa ngành; Day 63 (Đại Đồ Án (Ngày 39/40): Tổ Chức Đêm Trải Nghiệm Ván Đấu Nghiệm Thu Thực Tế (Chơi Cả Chế Độ Đầy Đủ Có Tháp Điện Tử Lẫn Chế Độ Thuần Cơ Khí)): Xác nhận cảm giác sờ nắm quân gỗ, nhịp độ chiến thuật cuốn hút và niềm vui kết nối quanh bàn chơi
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chứng nhận hoàn thành & Kho lưu trữ toàn bộ bản vẽ – mã nguồn Học viện
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chứng nhận hoàn thành & Kho lưu trữ toàn bộ bản vẽ – mã nguồn Học viện; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khép lại hành trình 5 Khóa học liên thông từ đồ chơi sơ sinh an toàn đến cơ khí Automata, robot
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án (Ngày 40/40): Tổng Kết Toàn Bộ Học Viện Thiết Kế & Chế Tạo Đồ Chơi – STEM (0–25 Tuổi) & Đóng Gói Kho Bản Vẽ Cá Nhân
- **Lưu ý an toàn / giới hạn chuyên môn:** Cảnh báo an toàn xưởng chế tác: đeo mặt nạ lọc hơi hữu cơ & găng Nitrile nếu dùng keo hai thành phần, thông gió tốt và luôn dùng nguồn điện DC cách ly an toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khép lại hành trình 5 Khóa học liên thông từ đồ chơi sơ sinh an toàn đến cơ khí Automata, robot không dây và kiệt tác Phygital Boardgame
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chứng nhận hoàn thành & Kho lưu trữ toàn bộ bản vẽ – mã nguồn Học viện
- Sản phẩm đầu ra tự kiểm chứng: Chứng nhận hoàn thành & Kho lưu trữ toàn bộ bản vẽ – mã nguồn Học viện

**Tags:** #toy5_robotics_boardgame_design_14_25 #day64 #capstone #stem_toymaker_mastery

---
