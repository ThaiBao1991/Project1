# Giáo trình: Khóa 5: Lý Thuyết Trò Chơi, Thiết Kế Boardgame Chiến Thuật, Điêu Khắc Động Học & Đại Đồ Án (14-25 tuổi)

- **Lĩnh vực:** Game Theory & Resource Economy Math, Strategic Boardgame Craft, Kinetic Desk Sculptures, Electronic Escape Boxes, Outdoor DIY & Phygital Capstone (14-25 Years)
- **Nhóm ngành (Archetype):** engineering_diy
- **Tổng thời lượng:** 2 Chương · 64 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Thiết kế và cân bằng toán học hoàn chỉnh các cơ chế Worker Placement, Deck-Building, Hex Area Control và AI chơi đơn Automa.
- Gia công thương phẩm bàn cờ cứng gấp 4 không phồng gáy, bộ bài cán vân bo góc, sách luật Blind-Playtest và khay hộp định hình.
- Chế tác bàn cát từ tính vẽ hoa văn, rương giải đố Escape-Room đa cảm biến, đèn gỗ uốn hơi nước và ghế xếp dã ngoại chịu lực.
- Hoàn thành kiệt tác tốt nghiệp kết hợp Bàn cờ lục giác 3D, Quân gỗ thủ công và Tháp Khí hậu cơ khí Geneva + ESP32 NFC.

## Chương 1: Chương 1: Lý Thuyết Trò Chơi (`Game Theory`), Toán Cân Bằng Kinh Tế Tài Nguyên & Chế Tác Thương Phẩm `Boardgame` Chiến Thuật (14-18 tuổi) (Day 1–14 · Độ khó 2/5)
> **Mục tiêu:** Nắm trọn phương pháp luận của các nhà thiết kế Boardgame quốc tế: từ toán xác suất xúc xắc/rút bài, vòng lặp kinh tế đến in ấn – đúc quân – đóng hộp hoàn chỉnh.
### Unit: Lý thuyết trò chơi & MDA Framework, Xác suất tổ hợp xúc xắc/Deck-building, Vòng lặp kinh tế dương/âm (Catch-up Mechanism) & 6 cơ chế Euro/Ameritrash cốt lõi (9 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Khung Phân Tích Thiết Kế Trò Chơi `MDA (Mechanics → Dynamics → Aesthetics)` & Định Nghĩa 'Lựa Chọn Có Ý Nghĩa' (Loại Bỏ Chiến Thuật Thống Trị Duy Nhất `Dominant Strategy`)
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Toán Xác Suất Trong Trò Chơi: Phân Phối Đều `1d6` vs Hình Chuông `2d6 / 3d6` & Sự Khác Biệt Tinh Tế Giữa Ngẫu Nhiên Đầu Vào (`Input RNG` Chiến Thuật Cao) Với Đầu Ra (`Output RNG`)
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cơ Chế Đặt Công Nhân Tranh Giành Ô Hành Động Hữu Hạn (`Worker Placement`) & Đấu Giá Kín / Mở Định Giá Động Theo Người Chơi
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Học Cơ Chế Xây Dựng Bộ Bài (`Deck-Building` Phân Phối Siêu Bội `Hypergeometric`): Cân Bằng Tốc Độ Mua Bài Mạnh Với Năng Lực Lọc Rác (`Deck Thinning`)
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Lưới Lục Giác (`Hexagonal Grid` Mọi Hướng Láng Giềng Cách Đều Tâm!), Tầm Nhìn Khuất Đồi Núi (`Line of Sight`) & Kiểm Soát Vùng Chiến Thuật Bất Đối Xứng
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Cân Bằng Nền Kinh Tế Trong Game (`Sources, Converters, Sinks`): Khử Hiệu Ứng Quả Cầu Tuyết Người Giàu Càng Giàu (`Runaway Leader`) Bằng Cơ Chế Đuổi Kịp Tự Nhiên
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Các Phe Phái Bất Đối Xứng (`Asymmetric Powers`) Mà Tổng Tỷ Lệ Thắng Vẫn Cân Bằng `50/50`: Hệ Thống Quy Đổi Giá Trị Thống Nhất (`Baseline Point Value`)
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Đối Thủ Tự Động Không Cần App Cho Chế Độ Chơi Đơn 1 Người (`Automa Solo Mode` Bằng Chồng Thẻ Quyết Định Lưu Đồ Ngắn Gọn)
- **Day 9** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Nửa Đầu Chương 1: Mô Phỏng Tự Động `1.000 Ván Đấu Thử` Bằng Kịch Bản Nhỏ Kiểm Chứng Không Có Lối Chơi Lỗi Bất Bại Trước Khi In Ấn Thủ Công
### Unit: Playtest mù (Blind Playtesting), Viết sách luật Rulebook chuẩn, Đồ họa biểu tượng mù màu thân thiện, Gia công thẻ bài lõi cứng, Bàn cờ gập 4 & Hộp khay định hình (5 ngày · chiến lược `component`)
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: Nghệ Thuật Viết Sách Luật Chơi Không Cần Tác Giả Ngồi Cạnh Giải Thích (`Setup Có Ảnh Đánh Số → Mục Tiêu Thắng → Lượt Chơi → Ví Dụ Hình Ảnh → FAQ`) & `Blind Playtest`
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống Biểu Tượng Thay Chữ Dài & Bảng Màu Mã Hóa Kép (`Màu Sắc + Hình Dạng Ký Hiệu` Thân Thiện 100% Với Người Mù Màu Đỏ–Xanh)
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Gia Công Bộ Bài Cao Cấp Tại Nhà: Căn Khít Hai Mặt Trước–Sau Tuyệt Đối Qua Dưỡng Ánh Sáng, Ép Lõi Đen/Cứng Đàn Hồi, Cán Vân Vải & Dập Bo Góc `R=3mm`
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Bọc Vải Gáy Bản Lề Cho Bàn Cờ Cứng Gấp Tư Phẳng Tắp (`Quad-Fold Mounted Gameboard` Không Phồng Sống Giữa Bàn Khi Mở Ra!)
- **Day 14** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chế Tác Quân Cờ Gỗ Đặc Trưng (`Custom Wooden Meeples`), Hộp Đựng Cứng Hai Nắp Lồng Khít Tạo Đệm Khí Hạ Chậm & Khay Chia Ngăn Định Hình Cất Dọn Trong `60 Giây`

## Chương 2: Chương 2: Điêu Khắc Động Học Để Bàn (`Kinetic Art`), Trò Chơi Cơ Điện Tử Giải Mã `Escape Box`, Dụng Cụ Dã Ngoại & Đại Đồ Án (18-25 tuổi) (Day 15–64 · Độ khó 2/5)
> **Mục tiêu:** Chinh phục những tác phẩm DIY và công nghệ giải trí đẳng cấp dành cho thanh thiếu niên lớn và người trưởng thành.
### Unit: Bàn cát từ tính Sisyphus Zen, Đồng hồ cơ điện nghệ thuật, Hộp giải đố Escape-Room đa cảm biến, Đèn gỗ–nhựa xuyên sáng an toàn PPE & Khí cụ dã ngoại (10 ngày · chiến lược `component`)
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Bàn Cát Nghệ Thuật Thiền Định Điều Khiển Viên Bi Thép Chạy Ngầm Dưới Đáy Vẽ Hoa Văn Lên Cát Mịn (`Polar R–Theta / CoreXY Magnetic Sand Table`)
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Chiếc Rương Giải Mã Điệp Viên Tại Gia (`Electronic Escape-Room Puzzle Box 5 Chốt Khóa`): Phải Giải Đúng Mật Mã Ánh Sáng, Gõ Nhịp Bí Mật, Cắm Cầu Dây & Xoay La Bàn
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đồng Hồ Vòng Tròn Rỗng Giữa Treo Lơ Lửng Không Trục Tâm (`Hollow Ring Clock` Bánh Răng Ẩn Trong Chân Đế Gỗ Tối Giản)
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Uốn Cong Thanh Gỗ Mỏng Bằng Hơi Nước Nóng Trong Khuôn Dưỡng (`Steam Bending Wood`) Làm Đèn Bàn Nghệ Thuật Ánh Sáng Khuếch Tán Điều Chỉnh Nhiệt Màu Ấm–Trắng
- **Day 19** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chế Tác Khối Đèn Ngủ Cảnh Quan Gỗ – Nhựa Trong Suốt (`Wood & Clear Casting` Bắt Buộc Đeo Mặt Nạ Lọc Hơi Hữu Cơ + Găng `Nitrile` Ở Nơi Thoáng Gió Ngoài Trời)
- **Day 20** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Khí Động Học Cánh Mềm Không Khung & Cánh Tam Giác `Delta` Thanh Sợi Carbon: May Vải Dù `Ripstop` Đường Chỉ Kép Bay Vững Trong Gió Nhẹ Từ `Cấp 2`
- **Day 21** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Ghế Xếp Dã Ngoại Gỗ Cứng – Vải `Canvas` Dày Chịu Tải `100kg` (Tính Lực Cắt Chốt Trục Thép Không Gỉ `M8`) & Đèn Bão Cổ Điển Chạy Pin `18650 BMS` Kiêm Sạc Dự Phòng
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xu Hướng Đỉnh Cao `Hybrid Phygital Boardgame`: Bàn Cờ Gỗ Chiến Thuật Truyền Thống Kết Hợp Tháp Trung Tâm Điện Tử (`ESP32 + NFC + Âm Thanh/Đèn`) Đóng Vai Quản Trò Bí Ẩn
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Sản Xuất Lô Nhỏ `5–10 Bộ Quà Tặng Thủ Công Đồng Nhất`: Chế Tạo Bộ Đồ Gá Cữ Khoan/Cắt (`Production Jigs`), Tính Giá Thành Toàn Phần & Chụp Ảnh Sản Phẩm
- **Day 24** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Chương 2 & Toàn Học Viện Đồ Chơi (0–25 Tuổi): Hành Trình Xuyên Suốt Từ Lục Lạc Sơ Sinh Đến Cỗ Máy `Automata`, Robot `ESP32` & `Phygital Boardgame`
### Unit: Đại Đồ Án Tốt Nghiệp Học Viện Đồ Chơi & STEM (40 ngày mở rộng thành 40 mốc chế tác chi tiết không trùng lặp -> tinh gọn chuẩn 40 ngày thực chiến) (40 ngày · chiến lược `component`)
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 1): Xây Dựng Thế Giới Quan & Lõi Cơ Chế Thành Phố Năng Lượng (1–4 Người Chơi)
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 2): Mô Hình Toán Học Cân Bằng 4 Nguồn Tài Nguyên & Đường Cong Chi Phí 3 Thời Kỳ
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 3): Thiết Kế `48 Lá Bài Phát Minh Kỹ Thuật` Có Chuỗi Kết Hợp (`Synergy`) & Chống Lặp Vô Hạn
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 4): Thiết Kế `4 Phường Hội Kỹ Sư Bất Đối Xứng` (Thủy Lực, Quang Học, Automata & Khí Động Học)
- **Day 29** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 5): Thiết Kế Chế Độ Chiến Dịch Chơi Đơn `5 Màn Kịch Bản` Cùng Đối Thủ Máy `Automa`
- **Day 30** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 6): Cắt Nháp Bản Mẫu Giấy Đen Trắng (`Paper Prototype`) & Chạy Thử Cắt Gọn Luật Rườm Rà
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 7): Kiến Trúc Cơ–Điện Cho 'Tháp Đồng Hồ Khí Hậu Trung Tâm (`Chronos Weather Tower`)'
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 8): Bản Vẽ `CAD 3D Tham Số` Cho Thân Tháp Lục Giác & Đĩa Nhảy Bước `Geneva` Xoay Tượng Thời Tiết
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 9): Hệ Ô Đảo Lục Giác Ghép Khớp Đuôi Cá Từ Tính (`19 Ô Địa Hình 3D` Có Cao Độ Bậc Thang)
- **Day 34** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 10): `Bảng Người Chơi 2 Lớp Khoét Hốc (Dual-Layer Recessed Player Boards)` Giữ Quân Không Xô Lệch
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 11): Gia Công Bằng Đồ Gá Bộ `80 Quân Công Trình & Công Nhân Gỗ Đặc Trưng`
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 12): Tạo Vân Địa Hình Nổi Sông Núi & Nhuộm Màu Tự Nhiên Cho `19 Ô Lục Giác Bản Đồ`
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 13): Lắp Ráp Khung Gỗ – Vòng Bi `608ZZ` – Cơ Cấu `Geneva` Cho Tháp Khí Hậu Trung Tâm
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 14): Hàn Mạch Tháp Trung Tâm (`ESP32 + Pin 18650 BMS + Ăng-Ten NFC + Vòng 16 LED NeoPixel + Loa`)
- **Day 39** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 15): Lập Trình Firmware Tháp Trung Tâm Quét `NFC` Kèm 'Chế Độ Thuần Cơ Khí 100%' Dự Phòng Khi Tắt Điện
- **Day 40** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 16): Hệ Biểu Tượng Mù Màu Thân Thiện & Dàn Trang Cho `76 Lá Bài Chiến Thuật`
- **Day 41** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 17): Gia Công Bộ Bài Cán Lõi Đàn Hồi, Nhúng Tem Từ `NFC Siêu Mỏng NTAG213` Vào 16 Lá Sự Kiện & Bo Góc
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 18): Tháp Đổ Xúc Xắc Gấp Gọn Lót Nỉ Giảm Âm (`Collapsible Felt-Lined Dice Tower`)
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 19): Bộ `6 Viên Xúc Xắc Gỗ Cứng 18mm` Khắc Chìm Biểu Tượng Thời Tiết & Kiểm Thử Ngẫu Nhiên `Chi-Square`
- **Day 44** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuyên Đề Phygital `AetherPolis` (Phần 20): Chế Tạo `4 Đồng Hồ Đếm Điểm Hai Bánh Số Cơ Khí (00–99)` Có Lẫy Khấc Định Vị Không Trôi Số
- **Day 45** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 21/40): Chế Tác Biểu Tượng Người Đi Đầu Vòng Đấu Bằng Một Mô Hình `Mini Automata` Cầm Tay Quay Bánh Răng Nhỏ Đầy Tự Hào
- **Day 46** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 22/40): Chạy Thử Nghiệm `5 Ván Đấu Toàn Phần` Với Đầy Đủ Bản Mẫu Vật Lý + Tháp Điện Tử Để Tinh Chỉnh Lần Cuối Chi Phí Các Lá Bài Mạnh
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 23/40): Tổ Chức Phiên `Blind Playtest` Độc Lập & Sửa Toàn Bộ Những Điểm Ngập Ngừng Trong Bản Thảo Sách Luật Chơi
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 24/40): Thiết Kế & Cán Bền `4 Tấm Tóm Tắt Lượt Đi & Bảng Giải Nghĩa Ký Hiệu (Player Aid Cards)` Đặt Ngay Trước Mặt Mỗi Người Chơi
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 25/40): Thiết Kế Hộp Gỗ Phiên Bản Sưu Tập (`Collector's Wooden Box 30×30×10cm` Ghép Mộng Ngón Tay `Finger Joint` & Nắp Trượt Khóa Từ Chìm)
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 26/40): Cắt Phôi, Gia Công Mộng Góc Chắc Chắn, Chà Nhám Bo Cạnh & Lắp Ráp Thân Hộp Gỗ Sưu Tập Bền Đẹp Trăm Năm
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 27/40): Chế Tác Bộ `Khay Đựng Tài Nguyên Nhấc Thẳng Từ Hộp Đặt Ra Bàn Là Chơi Ngay` (`Lift-Out Play Trays` Lòng Vát Cong Dễ Bốc Quân!)
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 28/40): Gia Công Tầng Khay Giữ Chặt Tháp Trung Tâm Điện Tử, Các Chồng Bài Đã Bọc Túi Bảo Vệ (`Sleeved Cards`) & Bảng Người Chơi Khi Mang Đi Xa
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 29/40): Chế Tác Nghệ Thuật Mặt Nắp Hộp Bằng Kỹ Thuật Ghép Khảm Gỗ Khác Màu (`Wood Marquetry / Layered Relief`) Tạo Logo Nổi 3 Chiều Sang Trọng
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 30/40): Tích Hợp Chế Độ Biến Tháp Trung Tâm Khi Không Chơi Game Thành Chiếc Đèn Ngủ Để Bàn Hiển Thị Giờ & Nhịp Thở Ánh Sáng Thư Giãn!
- **Day 55** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 31/40): Xây Dựng Trình Soạn Kịch Bản Mở Rộng Ngoại Tuyến (`Offline Scenario Editor HTML` Qua `WebSerial`) Để Tự Nạp Thêm Sự Kiện Mới Vào Tháp
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 32/40): Hoàn Thiện Phủ Bảo Vệ Chống Mồ Hôi Tay – Chống Ẩm Cho Toàn Bộ Hộp Gỗ, Quân Cờ & Bảng Điều Khiển Bằng Dầu Cứng Thực Vật (`Hardwax Oil`)
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 33/40): In Ấn & Đóng Quyển Khâu Chỉ Giữa Thủ Công (`Saddle-Stitched Booklet`) Cho Sách Luật Chơi Và Sổ Chiến Dịch Chơi Đơn Vừa Khít Lòng Hộp
- **Day 58** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 34/40): Kiểm Định Bền Vững Toàn Bộ Sản Phẩm: Rung Lắc Vận Chuyển, Đo Dòng Ngủ Của Tháp `< 50uA`, Kiểm Tra Nhiệt Sạc `BMS` & Độ Nhạy Đọc `NFC`
- **Day 59** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 35/40): Thiết Kế Gói Mở Rộng Tương Lai (`Mini-Expansion: Khinh Khí Cầu & Đảo Bay`) Chứng Minh Kiến Trúc Mô-Đun Dễ Dàng Nâng Cấp
- **Day 60** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 36/40): Lập Bảng Quyết Toán Toàn Phần Nguyên Vật Liệu (`BOM`), Giờ Công Chế Tác & Phương Án Tối Ưu Nếu Làm Lô Quà Tặng 5 Bộ
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 37/40): Đóng Gói Túi Linh Kiện Dự Phòng Nhỏ Dưới Đáy Khay (2 Quân Dự Phòng, 2 Tem NFC Trắng, Khóa Lục Giác & Sơ Đồ Bảo Trì 1 Trang)
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 38/40): Dựng Ánh Sáng Tản Nhẹ Chụp Bộ Ảnh Hồ Sơ Thiết Kế & Quay Video 2 Phút Trình Diễn Toàn Cảnh Lượt Chơi Kèm Hiệu Ứng Tháp Khí Hậu
- **Day 63** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 39/40): Tổ Chức Đêm Trải Nghiệm Ván Đấu Nghiệm Thu Thực Tế (Chơi Cả Chế Độ Đầy Đủ Có Tháp Điện Tử Lẫn Chế Độ Thuần Cơ Khí)
- **Day 64** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án (Ngày 40/40): Tổng Kết Toàn Bộ Học Viện Thiết Kế & Chế Tạo Đồ Chơi – STEM (0–25 Tuổi) & Đóng Gói Kho Bản Vẽ Cá Nhân
