# Giáo trình: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT

- **Lĩnh vực:** React Native Mobile, Zalo/Telegram Mini Apps, Electron & Tauri v2 Desktop, Ink CLI/TUI & WebSerial/BLE/MQTT IoT
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 62 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng và phát hành ứng dụng iOS/Android mượt 120fps, hoạt động ngoại tuyến bền bỉ bằng React Native kiến trúc mới và Expo.
- Triển khai đúng chuẩn bảo mật máy chủ, thanh toán và cầu nối bản địa cho cả Zalo Mini App lẫn Telegram Mini Apps.
- Thiết kế ứng dụng Desktop cô lập quyền hạn nghiêm ngặt trên cả Electron và Tauri v2 cùng công cụ dòng lệnh Terminal UI tương tác.
- Kết nối trình duyệt và Node.js với vi điều khiển 3.3V/5V, cảm biến BLE, thiết bị MIDI/HID và mạng lưới trạm thông minh MQTT (kèm bộ mô phỏng phần mềm).

## Chương 1: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) (Day 1–14 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từ hệ bố cục gốc trên di động tới kiến trúc C++ đồng bộ thế hệ mới giúp ứng dụng React Native mượt ngang ngửa mã bản địa.
### Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules (8 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ
- **Day 2** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng
- **Day 3** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)
- **Day 4** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng `TurboModules` Nạp Trễ Theo Nhu Cầu: Quản Lý Vòng Đời Bộ Nhớ & Phát Sự Kiện Có Kiểu Lên Tầng Giao Diện
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Cầu Nối Bản Địa Gọn Sạch Bằng `Expo Modules API` Cho Cả `Swift` (iOS) Lẫn `Kotlin` (Android)
### Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng (6 ngày · chiến lược `component`)
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập
- **Day 10** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột
- **Day 13** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng Mobile: Nghẽn Luồng JS Do Giải Mã JSON Lớn, Vẽ Thừa Khi Đổi Tab & Rò Rỉ Sự Kiện Hệ Thống
- **Day 14** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Hermes`/`JSI`/`Fabric`, `Expo Modules` & Điều Hướng `Expo Router` Đa Thiết Bị

## Chương 2: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` (Day 15–27 · Độ khó 2/5)
> **Mục tiêu:** Chinh phục màn hình ProMotion 120Hz, két khóa phần cứng, quét mã camera tốc độ cao và vận hành phát hành chuyên nghiệp lên cửa hàng ứng dụng.
### Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList (5 ngày · chiến lược `component`)
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồ Họa 2D Tăng Tốc Phần Cứng Với `React Native Skia`: Vẽ Biểu Đồ Tài Chính Vuốt Ngón Tay & Đổ Bóng Mờ Kính
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Danh Sách Dài & Bộ Nhớ Ảnh: Tái Chế Ô Nhớ Với `FlashList` & Quản Lý Đệm Đĩa Qua `expo-image`
### Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA (8 ngày · chiến lược `component`)
- **Day 20** [concept · 60p · 🖼️ `diagram_mermaid`]: Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay
- **Day 23** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro`
- **Day 26** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Phát Hành Lên Cửa Hàng & Cập Nhật Nóng An Toàn Bằng `EAS Update (OTA)` Khóa Dấu Vân Tay `@expo/fingerprint`
- **Day 27** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cử Chỉ 120fps/`Skia`, `FlashList`, Két Ngoại Tuyến & Đường Ống `EAS OTA`

## Chương 3: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) (Day 28–36 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng ứng dụng mở tức thì bên trong Zalo và Telegram tiếp cận hàng chục triệu người dùng không cần cài đặt.
### Unit: Kiến trúc Zalo Mini App, Giao diện ZaUI, zmp-sdk, Đổi mã quyền phía máy chủ, Zalo Checkout SDK & Thông báo ZNS (3 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Zalo Mini App` (Phần 1): Tối Ưu Gói Nhỏ Mở Tức Thì Trên 4G, Bộ Thành Phần `ZaUI` & Chuẩn Thanh Tiêu Đề Xét Duyệt
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Zalo Mini App` (Phần 2): Xin Quyền Đúng Ngữ Cảnh Qua `zmp-sdk` & Đổi Token Lấy Số Điện Thoại Tại Máy Chủ Bảo Mật
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Zalo Mini App` (Phần 3): Tích Hợp Thanh Toán `Zalo Checkout SDK`, Xác Thực MAC Webhook & Gửi Tin `ZNS`
### Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng (6 ngày · chiến lược `component`)
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động
- **Day 32** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web
- **Day 35** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong `Super-App WebView`: Kẹt Vuốt Cạnh Quay Lui, Mất Phiên Cookie Bên Thứ Ba & Xung Đột Bàn Phím Ảo
- **Day 36** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Bảo Mật Chữ Ký & Trải Nghiệm Bản Địa Trên `Zalo` + `Telegram Mini Apps`

## Chương 4: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật (Day 37–44 · Độ khó 2/5)
> **Mục tiêu:** Học cách xây dựng phần mềm máy tính chuyên nghiệp đẳng cấp VS Code: mạnh mẽ, tích hợp sâu hệ điều hành nhưng khóa chặt hoàn toàn bề mặt tấn công.
### Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật (8 ngày · chiến lược `component`)
- **Day 37** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt
- **Day 43** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Cập Nhật Bản Vá Chênh Lệch (`Auto-Updater`) & Gỡ Bẫy Phình RAM Khi Mở Nhiều Cửa Sổ Phụ Trong `Electron`
- **Day 44** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Danh Mục An Toàn, Truyền Tin `utilityProcess` & Đóng Gói `Electron`

## Chương 5: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) (Day 45–51 · Độ khó 2/5)
> **Mục tiêu:** Chế tạo phần mềm máy trạm dung lượng dưới 10MB và các công cụ dòng lệnh trực quan chuẩn kỹ sư hệ thống.
### Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI (7 ngày · chiến lược `component`)
- **Day 45** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều
- **Day 46** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`
- **Day 48** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`
- **Day 49** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink`
- **Day 50** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Công Cụ Dòng Lệnh Đa Hệ Điều Hành (`Windows` ↔ `POSIX`): Dấu Phân Cách Đường Dẫn, Bảng Mã `UTF-8` & Diệt Cây Tiến Trình Con
- **Day 51** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Phân Quyền `Tauri v2` & Trải Nghiệm Công Cụ Dòng Lệnh `CLI`/`Ink TUI`

## Chương 6: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 (Day 52–62 · Độ khó 2/5)
> **Mục tiêu:** Kết nối trực tiếp phần mềm JavaScript với thế giới vật lý: cảm biến, vi điều khiển điện áp thấp an toàn, nhạc cụ và mạng lưới trạm thông minh.
### Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow (9 ngày · chiến lược `component`)
- **Day 52** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)
- **Day 53** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)
- **Day 54** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển
- **Day 55** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)
- **Day 56** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)
- **Day 57** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng
- **Day 58** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C`
- **Day 59** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Lập Trình Phần Cứng & `IoT`: Khử Nhiễu Cảm Biến, Lệch Thứ Tự Byte `Endianness` & Chống Bão Kết Nối Lại Sau Cúp Điện
- **Day 60** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI` & Nền Tảng `MQTT Device Shadow`
### Unit: Đồ án Tổng kết Khóa 7: Xây dựng Hệ Sinh Thái Giám Sát & Điều Khiển Trạm Thông Minh Đa Thiết Bị (`OmniSense Edge`) (2 ngày · chiến lược `component`)
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 7 (Phần 1): Trạm Biên Desktop (`Tauri v2`) + Bảng Lệnh `Ink TUI` Thu Nhận `WebSerial`/Mô Phỏng, Đệm `SQLite` & Đồng Bộ `MQTT Device Shadow`
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 7 (Phần 2): Ứng Dụng Di Động `React Native` (Biểu Đồ `Skia` 120fps, Khóa Sinh Trắc Học) & Cổng Cảnh Báo Nhanh Trên `Zalo` / `Telegram Mini App`
