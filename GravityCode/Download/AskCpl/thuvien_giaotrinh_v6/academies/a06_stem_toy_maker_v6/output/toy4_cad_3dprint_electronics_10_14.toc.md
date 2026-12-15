# Giáo trình: Khóa 4: Thiết Kế CAD 3D Tham Số, Cơ Khí Đàn Hồi, Vi Điều Khiển Arduino/ESP32 & Robot Thông Minh (10-14 tuổi)

- **Lĩnh vực:** Parametric 3D CAD (FreeCAD/Onshape), 3D Printing & Wood Hybrid Tolerances, Compliant Mechanisms, ESP32/Arduino Non-Blocking Firmware & Smart Robotics (10-14 Years)
- **Nhóm ngành (Archetype):** engineering_diy
- **Tổng thời lượng:** 2 Chương · 68 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Thiết kế mô hình CAD 3D tham số chính xác đến 0.1mm với ngàm Snap-Fit, khớp in liền khối và hộp giảm tốc Cycloidal.
- Xây dựng hệ thống nguồn pin có BMS/cầu chì an toàn, khử sạch lỗi sụt áp Brownout khi động cơ khởi động.
- Lập trình firmware không chặn điều khiển mượt đèn địa chỉ NeoPixel, loa kể chuyện NFC, máy game OLED và Servo Easing.
- Chế tạo hoàn chỉnh Xe Robot có tay gắp + Tay cầm không dây Telemetry ESP-NOW + Trạm bấm giờ phân loại màu tự động.

## Chương 1: Chương 1: Thiết Kế `CAD 3D` Tham Số (`FreeCAD / Onshape`), Dung Sai Lắp Ghép In `3D FDM` (Kèm Phương Án Bìa/Gỗ Thay Thế) & Kết Cấu Cơ Khí (10-12 tuổi) (Day 1–17 · Độ khó 2/5)
> **Mục tiêu:** Chuyển từ cắt đo thủ công sang thiết kế kỹ thuật số chính xác đến 0.1mm để mọi chi tiết in ra hoặc cắt ra đều sập khít vào nhau.
### Unit: Ràng buộc phác thảo 2D Sketch, Biến tham số, Dung sai khe hở lắp trượt/lắp chặt (`0.15mm–0.3mm`), Ngàm sập Snap-Fit & Bản lề sống Living Hinge (9 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Kỹ Thuật Với Thước Kẹp Điện Tử `0.01mm` & Tư Duy Ràng Buộc Phác Thảo Đầy Đủ (`Fully Constrained 2D Sketch`) Trong `FreeCAD / Onshape`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Tham Số Hóa Bằng Bảng Biến (`Wall_Thickness`, `Clearance`, `Shaft_Dia`): Chỉ Sửa 1 Con Số Độ Dày Ván Là Cả Mô Hình 20 Mảnh Tự Cập Nhật Khít Nhau
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Học Vật Liệu In `3D FDM` Nhựa Bắp Sinh Học `PLA / PETG`: Tính Dị Hướng Giữa Các Lớp (`Layer Adhesion`) & Cách Xoay Hướng Đặt Chi Tiết Không Gãy Chốt
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế & Chế Tạo Thước Đo Chuẩn Dung Sai Khớp Lắp Thực Tế (`0.10mm, 0.15mm, 0.20mm, 0.25mm, 0.35mm`) Cho Khớp Ép Chặt, Trượt Êm & Xoay Tự Do
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Ngàm Bấm Đàn Hồi Tháo Mở Được (`Cantilever Snap-Fit` Vát Chân Chống Tập Trung Ứng Suất) & Hốc Đai Ốc Chìm `M3` Cho Vỏ Đồ Chơi Chuyên Nghiệp
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Khớp Xoay Đúc Liền Khối Không Cần Lắp Ráp (`Print-in-Place Articulated Joints` Khe Côn `45°`): Chế Tạo Rồng / Cá Khớp Động Uốn Lượn Mượt Mà
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cơ Cấu Đàn Hồi Nguyên Khối Không Khớp Bản Lề Không Ma Sát (`Compliant Mechanisms`): Kẹp Gắp Vi Chuyển & Nút Bấm Nảy Lò Xo Liền Thân
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Vòng Bi Thép Phổ Thông Giá Rẻ `608ZZ` (Vòng Bi Ván Trượt `8×22×7mm`) Vào Khung Gỗ / Nhựa Giảm Ma Sát Lên Tốc Độ Quay Hàng Nghìn Vòng
- **Day 9** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Nửa Đầu Chương 1: Danh Mục Kiểm Tra Thiết Kế `DFM` (Không Cần Giàn Đỡ Thừa, Đúng Chiều Thớ Chịu Lực, Có Vát Chân `Fillet` & Chuẩn Dung Sai)
### Unit: Kết cấu giàn không gian, Hộp giảm tốc tỷ số cao, Hộp nhạc trục gai lập trình được & Máy bắn bóng cơ điện chính xác (8 ngày · chiến lược `component`)
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Hệ Thanh Dầm Đục Lỗ Bước Chuẩn `8mm` & Chốt Bấm Ma Sát Tương Thích Hệ Lắp Ráp Kỹ Thuật Để Thử Nghiệm Ý Tưởng Cơ Khí Siêu Nhanh
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hộp Nhạc Cơ Khí Giai Điệu Đổi Bài Được (`Programmable Peg Drum Music Box`): Cắm Chốt Vào Lưới Trống Xoay Gảy Lược Phím Thép Theo Bản Nhạc Bất Kỳ
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hộp Giảm Tốc Bánh Đảo Tâm `Cycloidal Drive (Tỷ Số Truyền 15:1 Trong Không Gian Siêu Mỏng)` Chịu Tải Lớn Không Gãy Răng Cho Khớp Cánh Tay Robot
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bàn Trò Chơi Bắn Bi Nghệ Thuật `Tabletop Mechanical Pinball` (Cần Phóng Lò Xo Nén, Hai Tay Đập `Flippers` Cơ Đòn Bẩy, Cản Nảy Dây Thun & Chuông Điểm)
- **Day 14** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cỗ Máy Đi Bộ Nhờ Sức Gió Không Cần Pin (`Wind-Powered Strandbeest`): Ghép Cánh Quạt Gió Ngang Qua Cặp Bánh Răng Giảm Tốc Dẫn Động 8 Chân Bước Đi
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Màn Hình Hiển Thị Số `7 Thanh Cơ Học (Mechanical 7-Segment Display)` Điều Khiển Bằng Một Trục Cam Duy Nhất Có Rãnh Mã Hóa Nhị Phân Cho Các Số `0–9`
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kết Cấu Gấp Triển Khai Không Gian Lấy Cảm Hứng Từ Vệ Tinh `Miura-Ori Origami` Bằng Tấm Nhựa Mỏng / Vải Ép Giữa Hai Lớp Đóng Mở Trong 1 Giây
- **Day 17** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Chương 1: Hoàn Thiện Kỹ Năng Phối Hợp Vật Liệu Lai (`Gỗ Cứng Vững Cho Khung Lớn + Chi Tiết CAD/In 3D Cho Cam/Bánh Răng Phức Tạp + Vòng Bi Thép`)

## Chương 2: Chương 2: Mạch Điện Tử Số, Vi Điều Khiển `Arduino / ESP32`, Cảm Biến Đa Phương Thức & Đồ Chơi Tương Tác Thông Minh (12-14 tuổi) (Day 18–68 · Độ khó 2/5)
> **Mục tiêu:** Thổi linh hồn lập trình không chặn (`Non-Blocking State Machine`), ánh sáng NeoPixel và âm thanh vào các cỗ máy cơ khí.
### Unit: Điện tử 3.3V/5V an toàn, Lập trình trạng thái millis() không dùng delay(), Đèn địa chỉ WS2812B NeoPixel, Âm thanh DFPlayer/I2S & Bộ 6 cảm biến tương tác (10 ngày · chiến lược `component`)
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng Nguồn Điện Đồ Chơi Thông Minh An Toàn: Mạch Sạc & Bảo Vệ Quá Dòng/Ngắn Mạch `TP4056 + BMS` Cho Pin `Li-Ion 18650` Hoặc Hộp `3×AA` / `USB 5V`
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tư Duy Cốt Lõi Của Lập Trình Đồ Chơi Tương Tác: Tại Sao Cấm Dùng `delay()` Làm Đơ Nút Bấm — Thiết Kế Máy Trạng Thái Bằng `millis()` Đọc Nút Chống Dội (`Debounce`)
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Dải Đèn `LED Địa Chỉ WS2812B (NeoPixel)` Qua Đúng 1 Dây Tín Hiệu (Có Tụ Lọc Nguồn `470uF` & Điện Trở `330Ω` Bảo Vệ LED Đầu Tiên)
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Máy Chơi Luyện Trí Nhớ Âm Nhạc – Ánh Sáng Kinh Điển `Simon Says` (4 Nút Bấm Lớn Phát Sáng 4 Nốt Nhạc Tăng Dần Độ Dài Chuỗi Tới 30 Bước)
- **Day 22** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cảm Biến Khoảng Cách Siêu Âm `HC-SR04` / Laser An Toàn `VL53L0X ToF`: Chế Tạo Nhạc Cụ Điện Tử Vẫy Tay Trong Không Khí Đổi Cao Độ Nốt Nhạc (`Optical Theremin`)
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Cảm Biến Khe Quang Học Hồng Ngoại (`Optical Slot Sensor`): Chế Tạo Cổng Đo Vận Tốc Thực `m/s` Của Xe Đồ Chơi & Đếm Điểm Tự Động Cho Bàn Bóng Rổ Mini
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cảm Biến Gia Tốc & Con Quay Hồi Chuyển 6 Trục `MPU6050`: Chế Tạo Xúc Xắc Ma Thuật Lắc Tay Tự Đổ Số & Tay Cầm Nghiêng Điều Khiển Mê Cung
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đầu Đọc Thẻ Từ Không Chạm `RFID RC522 / NFC` Kết Hợp Mô-Đun Phát Nhạc Thẻ Nhớ `DFPlayer Mini`: Chế Tạo Hộp Loa Kể Chuyện Đặt Tượng Gỗ Lên Là Hát (`Toniebox DIY`)
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Màn Hình Đồ Họa `OLED 0.96" / 1.3" I2C` (`128×64` Khung Đệm Khung Hình): Tự Chế Tạo Máy Chơi Game Cầm Tay Vỏ Gỗ Chơi `Snake, Pong & Space Dodge`
- **Day 27** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cảm Ứng Điện Dung Chạm Tay (`ESP32 Touch Pins / MPR121`): Biến 8 Miếng Gỗ Dán Đồng Lá Hoặc Hoa Quả Đặt Trên Bàn Thành Đàn Piano & Bộ Trống Điện Tử
### Unit: Điều khiển Servo SG90/MG90S mượt không giật, Cầu H TB6612FNG + Encoder, Robot theo dõi ánh sáng/dò đường PID, Điều khiển không dây ESP-NOW & Capstone (68 ngày) (41 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Động Cơ `Servo` Không Rung Giật Hại Nhông: Cấp Nguồn `5V` Riêng Tách Khỏi Chân Logic & Nội Suy Đường Cong Gia Tốc Êm (`Cosine / Cubic Easing`)
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cơ Khí Đôi Mắt Biểu Cảm Sống Động (`2-Axis Animatronic Eyes + Mi Mắt Chớp` Dùng 4 Servo Nhỏ & Thanh Truyền Cầu) Giao Tiếp Cảm Xúc Với Người Chơi
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cầu H Hiệu Suất Cao `TB6612FNG / DRV8833` (Mát Hơn Nhiều So Với `L298N` Cũ Sụt Áp 2V) & Đọc Đĩa Xung `Encoder` Giúp Hai Bánh Xe Chạy Thẳng Tắp Tuyệt Đối
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Robot Đua Dò Đường Đen Tốc Độ Cao Dùng Mảng `5 Cảm Biến Phản Xạ Hồng Ngoại` & Thuật Toán Điều Khiển Tỷ Lệ–Đạo Hàm `PD` Ôm Cua Mượt Không Lắc Lư
- **Day 32** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Trạm Quét Bản Đồ Vật Cản Kiểu `Sonar Radar` (`Servo Quét 180° + Cảm Biến Khoảng Cách` Vẽ Trực Tiếp Đồ Thị Tọa Độ Cực Lên Màn Hình `OLED`)
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Tay Cầm Điều Khiển Từ Xa Không Độ Trễ Bằng Giao Thức `ESP-NOW` Giữa 2 Mạch `ESP32-C3` (Không Cần Router Wi-Fi, Tầm Xa `50m`, Phản Hồi `< 5ms`)
- **Day 34** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giàn Pin Mặt Trời Tự Động Hướng Theo Mặt Trời 2 Trục (`Dual-Axis Solar Tracker` Dùng 4 Quang Trở `LDR` Ngăn Vách Chữ Thập So Sánh Cường Độ Sáng)
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Máy Vẽ Thiệp Tự Động `Mini 2D Pen Plotter / BrachioGraph` Dùng 2 Cánh Tay `Servo` Động Học Ngược (`Inverse Kinematics` Định Lý Hàm Số Cosin)
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Trò Chơi Đấu Chiến Thuật Vận Động Ngoài Sân Dùng Hồng Ngoại Điều Chế `38kHz` Như Điều Khiển Tivi (`100% Không Dùng Tia Laser`, Tuyệt Đối An Toàn Cho Mắt!)
- **Day 37** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Máy Phân Loại Kẹo / Viên Bi Theo Màu Sắc Tự Động Dùng Cảm Biến Quang Phổ `TCS34725 RGB` + Đĩa Hốc `Servo` Xoay Chia Về 5 Ống Màu
- **Day 38** [concept · 60p · 🖼️ `diagram_mermaid`]: Bàn Tay Cơ Sinh Học 5 Ngón Kéo Bằng Dây Cước Gân Nhân Tạo (`Tendon-Driven Bionic Hand`) Điều Khiển Đồng Bộ Theo Găng Tay Uốn Ngón Của Người Đeo
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Bước Giá Rẻ Độ Chính Xác Góc Tuyệt Đối `28BYJ-48 + ULN2003` (`2.048 Bước/Vòng`): Chế Tạo Vòng Đua Bi Vô Tận Tự Động Bật Ngắt Nhờ Cảm Biến Đón Bi
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chậu Cây Thú Cưng Để Bàn Học Biết Biểu Cảm Khuôn Mặt Trên `OLED` (`Vui Khi Đủ Sáng/Ẩm, Thè Lưỡi Khát Nước Khi Đất Khô, Ngáp Ngủ Khi Phòng Tối`)
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chú Robot Nhện / Rùa 4 Chân Đi Bộ Xoay Tròn – Nhảy Múa Chỉ Với `4 Động Cơ Servo` (`8-Servo / 4-Servo Quadruped Gait` Phối Hợp Pha Chân Chéo `Trot Gait`)
- **Day 42** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kinh Điển Nhất Của Đồ Chơi Vi Điều Khiển: Mô-Tơ Vừa Đề-Pa Là Mạch `Arduino / ESP32` Bị Sụt Áp Khởi Động Lại Liên Tục (`Brownout Reset`) & Nhiễu Tia Lửa Chổi Than
- **Day 43** [concept · 60p · 🖼️ `diagram_mermaid`]: Nghệ Thuật Đóng Hộp Sản Phẩm Cơ Điện Tử Bền Đẹp Như Hàng Thương Mại: Kẹp Chống Đứt Ngầm Dây Điện (`Strain Relief`), Cửa Sổ Nạp Lại Code `USB` & Nắp Pin Thuận Tiện
- **Day 44** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Thông Số Đồ Chơi (Đổi Màu Đèn, Đổi Bản Nhạc, Chỉnh Độ Nhạy `PID`) Trực Tiếp Từ Trình Duyệt Máy Tính Qua `WebSerial` Không Cần Cài Lại Trình Biên Dịch
- **Day 45** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tính Toán Ngân Sách Năng Lượng (`mAh`) & Đưa `ESP32 / ATmega328P` Vào Chế Độ Ngủ Sâu (`Deep Sleep` Tiêu Thụ Micro-Ampe) Để Đồ Chơi Không Cần Sạc Mỗi Ngày
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cách Lập Hồ Sơ Dự Án Phần Cứng Mở Chuyên Nghiệp (`Sơ Đồ Đấu Dây Rõ Màu, Tệp CAD/Bản Cắt Tỉ Lệ 1:1, Mã Nguồn Chia Thư Mục & Bảng Linh Kiện Thay Thế`)
- **Day 47** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế 'Viên Gạch Não Bộ Dùng Chung (`Universal Smart Brick`)' Gồm `ESP32 + Pin BMS + Màn OLED + Cầu H + 4 Cổng Cắm Chuẩn JST` Chuyển Đổi Giữa 5 Mô Hình Khác Nhau
- **Day 48** [concept · 60p · 🖼️ `diagram_mermaid`]: Đũa Thần / Gậy Chỉ Huy Nhận Diện Cử Chỉ Vẽ Hình Chữ `V, O, Z` Trong Không Trung Từ Dữ Liệu Gia Tốc `MPU6050` Để Mở Khóa Hộp Kho Báu Cơ Khí
- **Day 49** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Danh Mục Kiểm Định An Toàn Điện – Nhiệt Trước Khi Bàn Giao Đồ Chơi Điện Tử: Không Linh Kiện Nào Nóng Quá `45°C`, Không Cạnh Bo Mạch Sắc, Ngắt Sạc Tự Động
- **Day 50** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Toàn Khóa 4: Kết Nối Thiết Kế `CAD Tham Số` + Cơ Cấu Đàn Hồi + Lập Trình `FSM Không Chặn` + Điều Khiển Động Cơ Có Phản Hồi & Không Dây `ESP-NOW`
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 1/18): Thiết Kế Kiến Trúc 'Tổ Hợp Đấu Trường Robot Cứu Hộ Điều Khiển Không Dây & Tự Hành Kép (`Dual-Mode Rescue Bot & Smart Arena`)'
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 2/18): Dựng Mô Hình `CAD 3D Tham Số` Cho Khung Gầm Xe 2 Tầng, Gá Mô-Tơ Giảm Tốc, Hốc Pin `BMS` & Ngàm Bấm `Snap-Fit` Tháo Nhanh
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 3/18): Thiết Kế & Gia Công Cụm Tay Gắp Bánh Răng Song Song (`Parallel-Jaw Gripper` Kẹp Vuông Góc Vật Thể) Kết Hợp Cần Nâng `Servo`
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 4/18): Hàn Lắp Bo Mạch Phân Phối Nguồn Sạch (Đường `5V` Công Suất Riêng Cho `Servo/Mô-Tơ` + Tụ Chống Sụt Áp + Cầu Chì Tự Phục Hồi + Lọc Nhiễu)
- **Day 55** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 5/18): Lắp Đặt Cụm Cảm Biến Đa Phương Thức (Mảng 5 Dò Line Gầm Xe, Cảm Biến Khoảng Cách Trước Mũi & Đèn Vòng `NeoPixel` Báo Trạng Thái)
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 6/18): Chế Tạo Tay Cầm Điều Khiển Từ Xa Công Thái Học (`ESP32 + Cần Gạt Đôi + Nút Chuyển Chế Độ + Màn OLED Telemetry + Rung Phản Hồi Nhẹ`)
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 7/18): Lập Trình Giao Thức Truyền Tin Hai Chiều `ESP-NOW` Có Mã Kiểm Tra `CRC` & Chế Độ An Toàn `Failsafe` (Mất Sóng `> 300ms` Xe Tự Phanh Đứng Yên)
- **Day 58** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 8/18): Lập Trình Chế Độ Lái Tay Mượt Mà (`Arcade Drive Mixing` Từ 1 Cần Gạt + Làm Mượt Gia Tốc Bánh Xe & Chuyển Động Tay Gắp `Easing`)
- **Day 59** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 9/18): Lập Trình Chế Độ Tự Hành Hoàn Toàn: Bám Vạch `PD` Tốc Độ Cao → Phát Hiện Khối Hàng → Tự Hạ Tay Gắp Nhấc Hàng Đưa Về Kho
- **Day 60** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 10/18): Chế Tạo Cổng Xuất Phát – Về Đích Tự Động Của Đấu Trường Có Đèn Đếm Ngược Đua Xe `Đỏ–Đỏ–Đỏ–Xanh` & Cổng Quang Học Bấm Giờ `0.01 Giây`
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 11/18): Chế Tạo Trạm Kho Nhận Hàng Thông Minh Dùng Cảm Biến Màu `RGB` Cộng Điểm Khác Nhau Cho Kiện Hàng Đỏ, Vàng, Xanh & Mở Cổng Thưởng
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 12/18): Dựng Địa Hình Thử Thách Cơ Khí Trên Đấu Trường (Cầu Bập Bênh Thăng Bằng, Cổng Chắn Xoay Cơ Cấu Cam & Đường Hầm Tối Tự Bật Đèn Pha Xe)
- **Day 63** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 13/18): Thiết Kế Hệ Thống Âm Thanh Trò Chơi Sống Động (Tiếng Đề Máy, Tiếng Kẹp Hàng, Cảnh Báo Pin Yếu `3.5V` & Nhạc Chiến Thắng Có Nút Tắt Tiếng Đêm)
- **Day 64** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 14/18): Thiết Kế 3 Chế Độ Chơi Hấp Dẫn (`Đua Tính Giờ Cá Nhân`, `Hợp Tác 2 Người: 1 Người Hoa Tiêu + 1 Người Lái Mù Qua Telemetry`, `Thử Thách Code Tự Hành`)
- **Day 65** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 15/18): Hoàn Thiện Vỏ Thân Xe Tháo Lắp Nhanh Bằng Chốt Từ/Ngàm Bấm, Lưới Bảo Vệ Cánh Quạt/Bánh Răng & Sơn Nhãn Kỹ Thuật Sắc Nét
- **Day 66** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 16/18): Tích Hợp Cổng Tinh Chỉnh Hệ Số `Kp, Kd` & Tốc Độ Tối Đa Cho Người Mới Tập Qua Cáp `USB WebSerial` Không Cần Sửa Mã C++
- **Day 67** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 17/18): Kiểm Thử Bền Bỉ `30 Ván Đấu Liên Tiếp`, Thử Ngắt Nguồn Tay Cầm Đột Ngột, Kẹt Tay Gắp & Đo Nhiệt Độ Mạch Nguồn
- **Day 68** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 18/18): Đóng Gói Hồ Sơ Mã Nguồn Mở, Bản Vẽ `CAD`, Sơ Đồ Mạch Điện & Tổ Chức Giải Đua Nghiệm Thu Khóa 4
