# Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT

> **Mã khóa:** `j7_mobile_desktop_superapp_iot` · **Tổng số ngày:** 62 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** j1_js_core_v8_internals, j2_typescript_architecture_testing, j3_modern_frontend_motion_pwa
> **Mục tiêu:** Đưa kỹ năng JavaScript/TypeScript phủ kín mọi thiết bị ngoài trình duyệt theo lộ trình dàn trải thực chiến: phát triển ứng dụng iOS/Android chuẩn gốc với `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules`, `Expo Router`, `Reanimated` 120fps, `Skia`, `FlashList`, `MMKV`/`SQLite`, sinh trắc học, `VisionCamera`, `Maestro` & `EAS OTA`); xây dựng `Zalo Mini App` (`ZaUI`, `Zalo Checkout`, `ZNS`) và `Telegram Mini Apps` (`HMAC-SHA256`, `Stars`); đóng gói phần mềm máy tính bảo mật bằng `Electron` (`utilityProcess`, Sandboxed Preload) và siêu nhẹ bằng `Tauri v2` (`Capabilities` ACL); viết công cụ `CLI`/`Ink TUI`; và giao tiếp phần cứng qua `WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI` & `MQTT Device Shadow`.

> **Lưu ý phần cứng / môi trường:** Không bắt buộc mua phần cứng đắt tiền: toàn bộ bài IoT/WebSerial/BLE/MQTT đều có sẵn bộ mô phỏng thiết bị bằng phần mềm tự kiểm thử ngay trên máy cá nhân.

# Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`)

## Day 1 — Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị sắc nét trên mọi màn hình iOS/Android.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng (Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiểu ở mỗi nhịp vẽ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ khung màn hình hồ sơ & danh mục thương mại thích ứng đa kích cỡ điện thoại `rn_adaptive_core_screens.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ khung màn hình hồ sơ & danh mục thương mại thích ứng đa kích cỡ điện thoại `rn_adaptive_core_screens.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị sắc nét trên mọi màn hình iOS/Android.
- Bài 2: Triển khai & kiểm chứng tự động Bộ khung màn hình hồ sơ & danh mục thương mại thích ứng đa kích cỡ điện thoại `rn_adaptive_core_screens.tsx`
- Sản phẩm đầu ra kiểm chứng: Bộ khung màn hình hồ sơ & danh mục thương mại thích ứng đa kích cỡ điện thoại `rn_adaptive_core_screens.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day1 #react_native_views #yoga_layout #density_independent_pixels

---

## Day 2 — Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiểu ở mỗi nhịp vẽ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ): Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị sắc né
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`) (Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu tiên trên điện thoạ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống giao diện đa chủ đề chuẩn thiết kế iOS & Material 3 `rn_theme_design_system.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống giao diện đa chủ đề chuẩn thiết kế iOS & Material 3 `rn_theme_design_system.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiểu ở mỗi nhịp vẽ.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống giao diện đa chủ đề chuẩn thiết kế iOS & Material 3 `rn_theme_design_system.tsx`
- Sản phẩm đầu ra kiểm chứng: Hệ thống giao diện đa chủ đề chuẩn thiết kế iOS & Material 3 `rn_theme_design_system.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day2 #stylesheet_rn #nativewind_unistyles #mobile_accessibility

---

## Day 3 — Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu tiên trên điện thoại tầm trung.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ): Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị sắc né; Day 2 (Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng): Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiể
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ (Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt tốc độ bản địa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ đo mốc thời gian khởi động lạnh và phân tích gói Bytecode `hermes_tti_profiler.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Công cụ đo mốc thời gian khởi động lạnh và phân tích gói Bytecode `hermes_tti_profiler.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hìn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu tiên trên điện thoại tầm trung.
- Bài 2: Triển khai & kiểm chứng tự động Công cụ đo mốc thời gian khởi động lạnh và phân tích gói Bytecode `hermes_tti_profiler.ts`
- Sản phẩm đầu ra kiểm chứng: Công cụ đo mốc thời gian khởi động lạnh và phân tích gói Bytecode `hermes_tti_profiler.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day3 #hermes_engine #bytecode_precompile #time_to_interactive

---

## Day 4 — Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt tốc độ bản địa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ): Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị sắc né; Day 2 (Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng): Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiể; Day 3 (Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)): Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình (Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ duy nhất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn đo kiểm thông lượng truyền dữ liệu nhị phân qua `JSI` `rn_jsi_throughput_lab.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bàn đo kiểm thông lượng truyền dữ liệu nhị phân qua `JSI` `rn_jsi_throughput_lab.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt tốc độ bản địa.
- Bài 2: Triển khai & kiểm chứng tự động Bàn đo kiểm thông lượng truyền dữ liệu nhị phân qua `JSI` `rn_jsi_throughput_lab.ts`
- Sản phẩm đầu ra kiểm chứng: Bàn đo kiểm thông lượng truyền dữ liệu nhị phân qua `JSI` `rn_jsi_throughput_lab.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day4 #jsi_hostobject #zero_bridge_overhead #cpp_interop_rn

---

## Day 5 — Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ duy nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ): Nắm quy tắc chữ bắt buộc nằm trong thẻ văn bản gốc, hướng trục dọc mặc định và tỷ lệ hiển thị sắc né; Day 2 (Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng): Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiể; Day 3 (Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)): Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu; Day 4 (Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ): Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin (Khóa chặt hợp đồng dữ liệu ngay lúc biên dịch để loại bỏ hoàn toàn lỗi truyền sai kiểu tham số xuống tầng hệ điều hành.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng thực nghiệm đo và đồng bộ bố cục trực tiếp trên `Fabric` `rn_fabric_sync_layout.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng thực nghiệm đo và đồng bộ bố cục trực tiếp trên `Fabric` `rn_fabric_sync_layout.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ duy nhất.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng thực nghiệm đo và đồng bộ bố cục trực tiếp trên `Fabric` `rn_fabric_sync_layout.tsx`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng thực nghiệm đo và đồng bộ bố cục trực tiếp trên `Fabric` `rn_fabric_sync_layout.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day5 #fabric_renderer #shadow_tree_cpp #synchronous_layout

---

## Day 6 — Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khóa chặt hợp đồng dữ liệu ngay lúc biên dịch để loại bỏ hoàn toàn lỗi truyền sai kiểu tham số xuống tầng hệ điều hành.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng): Tổ chức bộ hằng khoảng cách, bảng màu ngữ nghĩa theo hệ điều hành mà không gây tạo lại đối tượng kiể; Day 3 (Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)): Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu; Day 4 (Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ): Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt ; Day 5 (Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình): Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ duy nh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Xây Dựng `TurboModules` Nạp Trễ Theo Nhu Cầu: Quản Lý Vòng Đời Bộ Nhớ & Phát Sự Kiện Có Kiểu Lên Tầng Giao Diện (Đảm bảo các mô-đun phần cứng nặng chỉ được khởi tạo đúng giây phút người dùng mở tới tính năng đó thay vì làm chậm lúc m)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói đặc tả kiểu mạnh cho mô-đun phần cứng di động `codegen_native_specs`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói đặc tả kiểu mạnh cho mô-đun phần cứng di động `codegen_native_specs`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Khóa chặt hợp đồng dữ liệu ngay lúc biên dịch để loại bỏ hoàn toàn lỗi truyền sai kiểu tham số
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khóa chặt hợp đồng dữ liệu ngay lúc biên dịch để loại bỏ hoàn toàn lỗi truyền sai kiểu tham số xuống tầng hệ điều hành.
- Bài 2: Triển khai & kiểm chứng tự động Gói đặc tả kiểu mạnh cho mô-đun phần cứng di động `codegen_native_specs`
- Sản phẩm đầu ra kiểm chứng: Gói đặc tả kiểu mạnh cho mô-đun phần cứng di động `codegen_native_specs`

**Tags:** #j7_mobile_desktop_superapp_iot #day6 #rn_codegen #native_type_specs #cross_language_contracts

---

## Day 7 — Xây Dựng `TurboModules` Nạp Trễ Theo Nhu Cầu: Quản Lý Vòng Đời Bộ Nhớ & Phát Sự Kiện Có Kiểu Lên Tầng Giao Diện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo các mô-đun phần cứng nặng chỉ được khởi tạo đúng giây phút người dùng mở tới tính năng đó thay vì làm chậm lúc mở app.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 3 (Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)): Hiểu vì sao bỏ bước phân tích cú pháp JS lúc khởi chạy giúp giảm một nửa thời gian hiện màn hình đầu; Day 4 (Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ): Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt ; Day 5 (Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình): Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ duy nh; Day 6 (Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin): Khóa chặt hợp đồng dữ liệu ngay lúc biên dịch để loại bỏ hoàn toàn lỗi truyền sai kiểu tham số xuống
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Phát Triển Cầu Nối Bản Địa Gọn Sạch Bằng `Expo Modules API` Cho Cả `Swift` (iOS) Lẫn `Kotlin` (Android) (Gọi trực tiếp các năng lực hệ điều hành mới nhất (phản hồi xúc giác tinh vi, bộ chọn tệp gốc) mà không cần đụng mã C++ p)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun đọc cảm biến và trạng thái pin nạp trễ `typed_turbomodule_device`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun đọc cảm biến và trạng thái pin nạp trễ `typed_turbomodule_device`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo các mô-đun phần cứng nặng chỉ được khởi tạo đúng giây phút người dùng mở tới tính năng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng `TurboModules` Nạp Trễ Theo Nhu Cầu: Quản Lý Vòng Đời Bộ Nhớ & Phát Sự Kiện Có Kiểu Lên Tầng Giao Diện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo các mô-đun phần cứng nặng chỉ được khởi tạo đúng giây phút người dùng mở tới tính năng đó thay vì làm chậm lúc mở app.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun đọc cảm biến và trạng thái pin nạp trễ `typed_turbomodule_device`
- Sản phẩm đầu ra kiểm chứng: Mô-đun đọc cảm biến và trạng thái pin nạp trễ `typed_turbomodule_device`

**Tags:** #j7_mobile_desktop_superapp_iot #day7 #turbomodules #lazy_native_modules #native_event_emitters

---

## Day 8 — Phát Triển Cầu Nối Bản Địa Gọn Sạch Bằng `Expo Modules API` Cho Cả `Swift` (iOS) Lẫn `Kotlin` (Android)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gọi trực tiếp các năng lực hệ điều hành mới nhất (phản hồi xúc giác tinh vi, bộ chọn tệp gốc) mà không cần đụng mã C++ phức tạp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 4 (Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ): Hiểu cơ chế con trỏ hàm trực tiếp giúp các thư viện lưu trữ, mật mã và đồ họa trên React Native đạt ; Day 5 (Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình): Đo kích thước thực của hộp văn bản và điều chỉnh vị trí khung nổi ngay trong cùng một nhịp vẽ duy nh; Day 6 (Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin): Khóa chặt hợp đồng dữ liệu ngay lúc biên dịch để loại bỏ hoàn toàn lỗi truyền sai kiểu tham số xuống; Day 7 (Xây Dựng `TurboModules` Nạp Trễ Theo Nhu Cầu: Quản Lý Vòng Đời Bộ Nhớ & Phát Sự Kiện Có Kiểu Lên Tầng Giao Diện): Đảm bảo các mô-đun phần cứng nặng chỉ được khởi tạo đúng giây phút người dùng mở tới tính năng đó th
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói plugin cục bộ điều khiển phản hồi xúc giác và trạng thái hệ thống `expo_native_haptics_module`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói plugin cục bộ điều khiển phản hồi xúc giác và trạng thái hệ thống `expo_native_haptics_module`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Gọi trực tiếp các năng lực hệ điều hành mới nhất (phản hồi xúc giác tinh vi, bộ chọn tệp gốc) m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển Cầu Nối Bản Địa Gọn Sạch Bằng `Expo Modules API` Cho Cả `Swift` (iOS) Lẫn `Kotlin` (Android)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi trực tiếp các năng lực hệ điều hành mới nhất (phản hồi xúc giác tinh vi, bộ chọn tệp gốc) mà không cần đụng mã C++ phức tạp.
- Bài 2: Triển khai & kiểm chứng tự động Gói plugin cục bộ điều khiển phản hồi xúc giác và trạng thái hệ thống `expo_native_haptics_module`
- Sản phẩm đầu ra kiểm chứng: Gói plugin cục bộ điều khiển phản hồi xúc giác và trạng thái hệ thống `expo_native_haptics_module`

**Tags:** #j7_mobile_desktop_superapp_iot #day8 #expo_modules_api #swift_kotlin_bridge #native_capabilities

---

## Day 9 — Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái của iOS không chớp màn hình.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR (Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi tiết đơn hàng sau khi )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung điều hướng đa tầng có bảo vệ tuyến xác thực `expo_router_auth_shell`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung điều hướng đa tầng có bảo vệ tuyến xác thực `expo_router_auth_shell`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái của iOS không chớp màn hình.
- Bài 2: Triển khai & kiểm chứng tự động Khung điều hướng đa tầng có bảo vệ tuyến xác thực `expo_router_auth_shell`
- Sản phẩm đầu ra kiểm chứng: Khung điều hướng đa tầng có bảo vệ tuyến xác thực `expo_router_auth_shell`

**Tags:** #j7_mobile_desktop_superapp_iot #day9 #expo_router #native_stack #protected_routes_mobile

---

## Day 10 — Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi tiết đơn hàng sau khi kiểm tra quyền.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập): Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái của i
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController` (Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục giữa iOS và Android.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống định tuyến liên kết sâu có xác thực tham số `verified_deeplink_router.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống định tuyến liên kết sâu có xác thực tham số `verified_deeplink_router.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi tiết đơn hàng sau khi kiểm tra quyền.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống định tuyến liên kết sâu có xác thực tham số `verified_deeplink_router.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống định tuyến liên kết sâu có xác thực tham số `verified_deeplink_router.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day10 #universal_links #android_app_links #deeplink_routing

---

## Day 11 — Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục giữa iOS và Android.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập): Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái của i; Day 10 (Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR): Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi ti
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột (Tự động chuyển đổi mượt mà từ ngăn xếp một cột sang giao diện danh sách – chi tiết song song ngay khi mở bản lề màn hình)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện trò chuyện bám sát mép bàn phím mượt 120fps `smooth_keyboard_chat_ui.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Giao diện trò chuyện bám sát mép bàn phím mượt 120fps `smooth_keyboard_chat_ui.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục giữa iOS và Android.
- Bài 2: Triển khai & kiểm chứng tự động Giao diện trò chuyện bám sát mép bàn phím mượt 120fps `smooth_keyboard_chat_ui.tsx`
- Sản phẩm đầu ra kiểm chứng: Giao diện trò chuyện bám sát mép bàn phím mượt 120fps `smooth_keyboard_chat_ui.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day11 #safe_area_insets #keyboard_controller #input_accessory_ux

---

## Day 12 — Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động chuyển đổi mượt mà từ ngăn xếp một cột sang giao diện danh sách – chi tiết song song ngay khi mở bản lề màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập): Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái của i; Day 10 (Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR): Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi ti; Day 11 (Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`): Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục giữa 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Gỡ Bẫy Hiệu Năng Mobile: Nghẽn Luồng JS Do Giải Mã JSON Lớn, Vẽ Thừa Khi Đổi Tab & Rò Rỉ Sự Kiện Hệ Thống (Đọc chỉ số khung hình UI Thread so với JS Thread để phát hiện ngay tác vụ làm đơ thao tác cuộn ngón tay.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung ứng dụng làm việc thích ứng đa hình thái thiết bị `foldable_master_detail_ui.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung ứng dụng làm việc thích ứng đa hình thái thiết bị `foldable_master_detail_ui.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động chuyển đổi mượt mà từ ngăn xếp một cột sang giao diện danh sách – chi tiết song song ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động chuyển đổi mượt mà từ ngăn xếp một cột sang giao diện danh sách – chi tiết song song ngay khi mở bản lề màn hình.
- Bài 2: Triển khai & kiểm chứng tự động Khung ứng dụng làm việc thích ứng đa hình thái thiết bị `foldable_master_detail_ui.tsx`
- Sản phẩm đầu ra kiểm chứng: Khung ứng dụng làm việc thích ứng đa hình thái thiết bị `foldable_master_detail_ui.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day12 #foldable_responsive #master_detail_tablet #window_size_classes

---

## Day 13 — Gỡ Bẫy Hiệu Năng Mobile: Nghẽn Luồng JS Do Giải Mã JSON Lớn, Vẽ Thừa Khi Đổi Tab & Rò Rỉ Sự Kiện Hệ Thống
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc chỉ số khung hình UI Thread so với JS Thread để phát hiện ngay tác vụ làm đơ thao tác cuộn ngón tay.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập): Quản lý lịch sử quay lui chuẩn xác trên nút Back vật lý của Android và thao tác vuốt cạnh trái của i; Day 10 (Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR): Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi ti; Day 11 (Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`): Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục giữa ; Day 12 (Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột): Tự động chuyển đổi mượt mà từ ngăn xếp một cột sang giao diện danh sách – chi tiết song song ngay kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Hermes`/`JSI`/`Fabric`, `Expo Modules` & Điều Hướng `Expo Router` Đa Thiết Bị (Tổng hợp vòng đời ứng dụng di động, nạp trễ mô-đun gốc, liên kết sâu và bố cục thích ứng bàn phím.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phòng thực hành bắt bệnh tụt khung hình di động `rn_frame_drop_clinic.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phòng thực hành bắt bệnh tụt khung hình di động `rn_frame_drop_clinic.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đọc chỉ số khung hình UI Thread so với JS Thread để phát hiện ngay tác vụ làm đơ thao tác cuộn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Hiệu Năng Mobile: Nghẽn Luồng JS Do Giải Mã JSON Lớn, Vẽ Thừa Khi Đổi Tab & Rò Rỉ Sự Kiện Hệ Thống
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc chỉ số khung hình UI Thread so với JS Thread để phát hiện ngay tác vụ làm đơ thao tác cuộn ngón tay.
- Bài 2: Triển khai & kiểm chứng tự động Phòng thực hành bắt bệnh tụt khung hình di động `rn_frame_drop_clinic.tsx`
- Sản phẩm đầu ra kiểm chứng: Phòng thực hành bắt bệnh tụt khung hình di động `rn_frame_drop_clinic.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day13 #js_thread_stall #ui_thread_fps #mobile_profiling

---

## Day 14 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Hermes`/`JSI`/`Fabric`, `Expo Modules` & Điều Hướng `Expo Router` Đa Thiết Bị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 1: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) | Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp vòng đời ứng dụng di động, nạp trễ mô-đun gốc, liên kết sâu và bố cục thích ứng bàn phím.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR): Xử lý an toàn trường hợp ứng dụng đang tắt hẳn được gọi dậy từ đường dẫn web chuyển thẳng tới chi ti; Day 11 (Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`): Triệt tiêu hoàn toàn lỗi bàn phím điện thoại trồi lên che khuất nút gửi tin nhắn hoặc giật cục giữa ; Day 12 (Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột): Tự động chuyển đổi mượt mà từ ngăn xếp một cột sang giao diện danh sách – chi tiết song song ngay kh; Day 13 (Gỡ Bẫy Hiệu Năng Mobile: Nghẽn Luồng JS Do Giải Mã JSON Lớn, Vẽ Thừa Khi Đổi Tab & Rò Rỉ Sự Kiện Hệ Thống): Đọc chỉ số khung hình UI Thread so với JS Thread để phát hiện ngay tác vụ làm đơ thao tác cuộn ngón 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản khung khởi tạo ứng dụng di động chuẩn sản xuất `ch01_rn_newarch_chassis`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bản khung khởi tạo ứng dụng di động chuẩn sản xuất `ch01_rn_newarch_chassis`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp vòng đời ứng dụng di động, nạp trễ mô-đun gốc, liên kết sâu và bố cục thích ứng bàn ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Hermes`/`JSI`/`Fabric`, `Expo Modules` & Điều Hướng `Expo Router` Đa Thiết Bị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp vòng đời ứng dụng di động, nạp trễ mô-đun gốc, liên kết sâu và bố cục thích ứng bàn phím.
- Bài 2: Triển khai & kiểm chứng tự động Bản khung khởi tạo ứng dụng di động chuẩn sản xuất `ch01_rn_newarch_chassis`
- Sản phẩm đầu ra kiểm chứng: Bản khung khởi tạo ứng dụng di động chuẩn sản xuất `ch01_rn_newarch_chassis`

**Tags:** #j7_mobile_desktop_superapp_iot #day14 #review #react_native #fabric_jsi #expo_router

---

# Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA`

## Day 15 — Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không tốn lượt đi về qua JS.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt (Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng iOS lẫn Android.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ thành phần thanh tiến độ, nút tương tác và thẻ lật 120fps `reanimated_ui_primitives.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ thành phần thanh tiến độ, nút tương tác và thẻ lật 120fps `reanimated_ui_primitives.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không tốn lượt đi về qua JS.
- Bài 2: Triển khai & kiểm chứng tự động Bộ thành phần thanh tiến độ, nút tương tác và thẻ lật 120fps `reanimated_ui_primitives.tsx`
- Sản phẩm đầu ra kiểm chứng: Bộ thành phần thanh tiến độ, nút tương tác và thẻ lật 120fps `reanimated_ui_primitives.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day15 #reanimated_worklets #shared_values #120fps_animations

---

## Day 16 — Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng iOS lẫn Android.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps): Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không tốn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong (Cho phép người dùng kéo tờ trượt từ nửa màn hình lên toàn màn hình rồi tiếp tục vuốt danh sách con trong cùng một cử chỉ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ sưu tập cử chỉ vuốt thao tác nhanh và xem ảnh đa chạm `gesture_composition_kit.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ sưu tập cử chỉ vuốt thao tác nhanh và xem ảnh đa chạm `gesture_composition_kit.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng iOS lẫn Android.
- Bài 2: Triển khai & kiểm chứng tự động Bộ sưu tập cử chỉ vuốt thao tác nhanh và xem ảnh đa chạm `gesture_composition_kit.tsx`
- Sản phẩm đầu ra kiểm chứng: Bộ sưu tập cử chỉ vuốt thao tác nhanh và xem ảnh đa chạm `gesture_composition_kit.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day16 #gesture_handler #pinch_pan_gestures #simultaneous_gestures

---

## Day 17 — Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép người dùng kéo tờ trượt từ nửa màn hình lên toàn màn hình rồi tiếp tục vuốt danh sách con trong cùng một cử chỉ liền mạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps): Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không tốn ; Day 16 (Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt): Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng iOS l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Đồ Họa 2D Tăng Tốc Phần Cứng Với `React Native Skia`: Vẽ Biểu Đồ Tài Chính Vuốt Ngón Tay & Đổ Bóng Mờ Kính (Kết hợp trực tiếp `SharedValue` vào nhân vẽ C++ `Skia` để con trỏ dò giá chạy mượt theo ngón tay ở 120Hz.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thành phần tờ trượt đa mức chuẩn thương mại `physics_bottomsheet_modal.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Thành phần tờ trượt đa mức chuẩn thương mại `physics_bottomsheet_modal.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép người dùng kéo tờ trượt từ nửa màn hình lên toàn màn hình rồi tiếp tục vuốt danh sách
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người dùng kéo tờ trượt từ nửa màn hình lên toàn màn hình rồi tiếp tục vuốt danh sách con trong cùng một cử chỉ liền mạch.
- Bài 2: Triển khai & kiểm chứng tự động Thành phần tờ trượt đa mức chuẩn thương mại `physics_bottomsheet_modal.tsx`
- Sản phẩm đầu ra kiểm chứng: Thành phần tờ trượt đa mức chuẩn thương mại `physics_bottomsheet_modal.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day17 #bottom_sheet_snap #nested_scroll_handoff #spring_sheet_ui

---

## Day 18 — Đồ Họa 2D Tăng Tốc Phần Cứng Với `React Native Skia`: Vẽ Biểu Đồ Tài Chính Vuốt Ngón Tay & Đổ Bóng Mờ Kính
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp trực tiếp `SharedValue` vào nhân vẽ C++ `Skia` để con trỏ dò giá chạy mượt theo ngón tay ở 120Hz.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps): Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không tốn ; Day 16 (Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt): Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng iOS l; Day 17 (Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong): Cho phép người dùng kéo tờ trượt từ nửa màn hình lên toàn màn hình rồi tiếp tục vuốt danh sách con t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Tối Ưu Danh Sách Dài & Bộ Nhớ Ảnh: Tái Chế Ô Nhớ Với `FlashList` & Quản Lý Đệm Đĩa Qua `expo-image` (Triệt tiêu hoàn toàn hiện tượng xuất hiện khoảng trắng khi cuộn cực nhanh danh sách 50.000 mặt hàng có ảnh độ nét cao.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Màn hình biểu đồ tài sản tương tác xúc giác viết bằng `Skia` `rn_skia_interactive_chart.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Màn hình biểu đồ tài sản tương tác xúc giác viết bằng `Skia` `rn_skia_interactive_chart.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp trực tiếp `SharedValue` vào nhân vẽ C++ `Skia` để con trỏ dò giá chạy mượt theo ngón ta
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đồ Họa 2D Tăng Tốc Phần Cứng Với `React Native Skia`: Vẽ Biểu Đồ Tài Chính Vuốt Ngón Tay & Đổ Bóng Mờ Kính
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp trực tiếp `SharedValue` vào nhân vẽ C++ `Skia` để con trỏ dò giá chạy mượt theo ngón tay ở 120Hz.
- Bài 2: Triển khai & kiểm chứng tự động Màn hình biểu đồ tài sản tương tác xúc giác viết bằng `Skia` `rn_skia_interactive_chart.tsx`
- Sản phẩm đầu ra kiểm chứng: Màn hình biểu đồ tài sản tương tác xúc giác viết bằng `Skia` `rn_skia_interactive_chart.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day18 #react_native_skia #skia_shaders #interactive_mobile_charts

---

## Day 19 — Tối Ưu Danh Sách Dài & Bộ Nhớ Ảnh: Tái Chế Ô Nhớ Với `FlashList` & Quản Lý Đệm Đĩa Qua `expo-image`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Triệt tiêu hoàn toàn hiện tượng xuất hiện khoảng trắng khi cuộn cực nhanh danh sách 50.000 mặt hàng có ảnh độ nét cao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps): Cập nhật vị trí, góc xoay và độ mờ trực tiếp ở tần số quét 120Hz trên luồng giao diện gốc không tốn ; Day 16 (Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt): Xử lý dứt điểm xung đột giữa vuốt ngang xóa mục và cuộn dọc danh sách trên cả màn hình cảm ứng iOS l; Day 17 (Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong): Cho phép người dùng kéo tờ trượt từ nửa màn hình lên toàn màn hình rồi tiếp tục vuốt danh sách con t; Day 18 (Đồ Họa 2D Tăng Tốc Phần Cứng Với `React Native Skia`: Vẽ Biểu Đồ Tài Chính Vuốt Ngón Tay & Đổ Bóng Mờ Kính): Kết hợp trực tiếp `SharedValue` vào nhân vẽ C++ `Skia` để con trỏ dò giá chạy mượt theo ngón tay ở 1
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng tin thương mại hình ảnh dày đặc cuộn 120fps không tràn RAM `flashlist_media_feed.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bảng tin thương mại hình ảnh dày đặc cuộn 120fps không tràn RAM `flashlist_media_feed.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Triệt tiêu hoàn toàn hiện tượng xuất hiện khoảng trắng khi cuộn cực nhanh danh sách 50.000 mặt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tối Ưu Danh Sách Dài & Bộ Nhớ Ảnh: Tái Chế Ô Nhớ Với `FlashList` & Quản Lý Đệm Đĩa Qua `expo-image`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triệt tiêu hoàn toàn hiện tượng xuất hiện khoảng trắng khi cuộn cực nhanh danh sách 50.000 mặt hàng có ảnh độ nét cao.
- Bài 2: Triển khai & kiểm chứng tự động Bảng tin thương mại hình ảnh dày đặc cuộn 120fps không tràn RAM `flashlist_media_feed.tsx`
- Sản phẩm đầu ra kiểm chứng: Bảng tin thương mại hình ảnh dày đặc cuộn 120fps không tràn RAM `flashlist_media_feed.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day19 #flashlist_recycling #expo_image_cache #list_virtualization

---

## Day 20 — Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng ngay khung hình đầu tiên.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày (Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù lên máy chủ có khử t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tầng lưu trữ cấu hình mã hóa đồng bộ tốc độ cao `mmkv_encrypted_prefs.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tầng lưu trữ cấu hình mã hóa đồng bộ tốc độ cao `mmkv_encrypted_prefs.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng ngay khung hình đầu tiên.
- Bài 2: Triển khai & kiểm chứng tự động Tầng lưu trữ cấu hình mã hóa đồng bộ tốc độ cao `mmkv_encrypted_prefs.ts`
- Sản phẩm đầu ra kiểm chứng: Tầng lưu trữ cấu hình mã hóa đồng bộ tốc độ cao `mmkv_encrypted_prefs.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day20 #mmkv_storage #synchronous_kv_mobile #encrypted_local_state

---

## Day 21 — Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù lên máy chủ có khử trùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái): Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng ngay k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay (Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình đa nhiệm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ lưu trữ quan hệ & đồng bộ ngoại tuyến trên di động `mobile_offline_outbox_sync.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ lưu trữ quan hệ & đồng bộ ngoại tuyến trên di động `mobile_offline_outbox_sync.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù lên máy chủ có khử trùng.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ lưu trữ quan hệ & đồng bộ ngoại tuyến trên di động `mobile_offline_outbox_sync.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ lưu trữ quan hệ & đồng bộ ngoại tuyến trên di động `mobile_offline_outbox_sync.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day21 #expo_sqlite #offline_mobile_sync #conflict_resolution_mobile

---

## Day 22 — Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình đa nhiệm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái): Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng ngay k; Day 21 (Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày): Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền (Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùng rời màn hình quét.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun két sắt xác thực sinh trắc học & bảo vệ màn hình nhạy cảm `biometric_secure_vault.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun két sắt xác thực sinh trắc học & bảo vệ màn hình nhạy cảm `biometric_secure_vault.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình đa nhiệm.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun két sắt xác thực sinh trắc học & bảo vệ màn hình nhạy cảm `biometric_secure_vault.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun két sắt xác thực sinh trắc học & bảo vệ màn hình nhạy cảm `biometric_secure_vault.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day22 #secure_keystore #biometric_faceid #privacy_screen_shield

---

## Day 23 — Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùng rời màn hình quét.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái): Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng ngay k; Day 21 (Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày): Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù ; Day 22 (Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay): Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích (Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay từ màn hình khóa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun quét mã kho vận tốc độ cao và chụp chứng từ sắc nét `visioncamera_doc_scanner.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun quét mã kho vận tốc độ cao và chụp chứng từ sắc nét `visioncamera_doc_scanner.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi ngườ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùng rời màn hình quét.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun quét mã kho vận tốc độ cao và chụp chứng từ sắc nét `visioncamera_doc_scanner.tsx`
- Sản phẩm đầu ra kiểm chứng: Mô-đun quét mã kho vận tốc độ cao và chụp chứng từ sắc nét `visioncamera_doc_scanner.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day23 #vision_camera #barcode_frame_processor #camera_lifecycle

---

## Day 24 — Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay từ màn hình khóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái): Thay thế hoàn toàn lưu trữ bất đồng bộ chậm chạp cũ để nạp cờ tính năng và cài đặt người dùng ngay k; Day 21 (Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày): Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù ; Day 22 (Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay): Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình ; Day 23 (Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền): Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro` (Tự động bấm kiểm tra luồng đăng nhập, quét mã và thanh toán trên giao diện di động thật ổn định không phụ thuộc mã nội b)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình quản lý thông báo đẩy có điều hướng sâu an toàn `mobile_push_notification_kit.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình quản lý thông báo đẩy có điều hướng sâu an toàn `mobile_push_notification_kit.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay từ màn hình khóa.
- Bài 2: Triển khai & kiểm chứng tự động Trình quản lý thông báo đẩy có điều hướng sâu an toàn `mobile_push_notification_kit.ts`
- Sản phẩm đầu ra kiểm chứng: Trình quản lý thông báo đẩy có điều hướng sâu an toàn `mobile_push_notification_kit.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day24 #push_fcm_apns #notification_channels #badge_management

---

## Day 25 — Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động bấm kiểm tra luồng đăng nhập, quét mã và thanh toán trên giao diện di động thật ổn định không phụ thuộc mã nội bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày): Cho nhân viên hiện trường lập biên bản, đính kèm ảnh ngay trong tầng hầm mất sóng và tự động đẩy bù ; Day 22 (Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay): Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình ; Day 23 (Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền): Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùn; Day 24 (Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích): Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay từ m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Vận Hành Phát Hành Lên Cửa Hàng & Cập Nhật Nóng An Toàn Bằng `EAS Update (OTA)` Khóa Dấu Vân Tay `@expo/fingerprint` (Ngăn chặn tuyệt đối việc bắn nhầm bản vá JS mới xuống bản cài nhị phân cũ thiếu mô-đun gốc gây sập ứng dụng khách hàng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kịch bản kiểm thử giao diện di động tự động `maestro_smoke_suite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ kịch bản kiểm thử giao diện di động tự động `maestro_smoke_suite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động bấm kiểm tra luồng đăng nhập, quét mã và thanh toán trên giao diện di động thật ổn định
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động bấm kiểm tra luồng đăng nhập, quét mã và thanh toán trên giao diện di động thật ổn định không phụ thuộc mã nội bộ.
- Bài 2: Triển khai & kiểm chứng tự động Bộ kịch bản kiểm thử giao diện di động tự động `maestro_smoke_suite`
- Sản phẩm đầu ra kiểm chứng: Bộ kịch bản kiểm thử giao diện di động tự động `maestro_smoke_suite`

**Tags:** #j7_mobile_desktop_superapp_iot #day25 #maestro_e2e #mobile_ui_automation #simulator_testing

---

## Day 26 — Vận Hành Phát Hành Lên Cửa Hàng & Cập Nhật Nóng An Toàn Bằng `EAS Update (OTA)` Khóa Dấu Vân Tay `@expo/fingerprint`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn chặn tuyệt đối việc bắn nhầm bản vá JS mới xuống bản cài nhị phân cũ thiếu mô-đun gốc gây sập ứng dụng khách hàng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay): Tuyệt đối không lưu mã phiên dạng rõ và tự động phủ màn che bảo mật khi chuyển ứng dụng ra màn hình ; Day 23 (Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền): Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùn; Day 24 (Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích): Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay từ m; Day 25 (Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro`): Tự động bấm kiểm tra luồng đăng nhập, quét mã và thanh toán trên giao diện di động thật ổn định khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cử Chỉ 120fps/`Skia`, `FlashList`, Két Ngoại Tuyến & Đường Ống `EAS OTA` (Đo đạc thực tế tốc độ khung hình, mức tiêu thụ pin/RAM và quy trình nâng cấp phiên bản không gián đoạn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đường ống phát hành phân kênh và kiểm tra tương thích mã gốc `mobile_ci_ota_pipeline`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Đường ống phát hành phân kênh và kiểm tra tương thích mã gốc `mobile_ci_ota_pipeline`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ngăn chặn tuyệt đối việc bắn nhầm bản vá JS mới xuống bản cài nhị phân cũ thiếu mô-đun gốc gây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Vận Hành Phát Hành Lên Cửa Hàng & Cập Nhật Nóng An Toàn Bằng `EAS Update (OTA)` Khóa Dấu Vân Tay `@expo/fingerprint`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn tuyệt đối việc bắn nhầm bản vá JS mới xuống bản cài nhị phân cũ thiếu mô-đun gốc gây sập ứng dụng khách hàng.
- Bài 2: Triển khai & kiểm chứng tự động Đường ống phát hành phân kênh và kiểm tra tương thích mã gốc `mobile_ci_ota_pipeline`
- Sản phẩm đầu ra kiểm chứng: Đường ống phát hành phân kênh và kiểm tra tương thích mã gốc `mobile_ci_ota_pipeline`

**Tags:** #j7_mobile_desktop_superapp_iot #day26 #eas_update_ota #expo_fingerprint #staged_mobile_rollout

---

## Day 27 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cử Chỉ 120fps/`Skia`, `FlashList`, Két Ngoại Tuyến & Đường Ống `EAS OTA`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 2: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` | Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo đạc thực tế tốc độ khung hình, mức tiêu thụ pin/RAM và quy trình nâng cấp phiên bản không gián đoạn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền): Quản lý xin quyền máy ảnh đúng ngữ cảnh lịch sự và giải phóng tài nguyên ống kính ngay khi người dùn; Day 24 (Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích): Đồng bộ hóa con số thông báo chưa đọc trên biểu tượng ứng dụng và xử lý nút phản hồi nhanh ngay từ m; Day 25 (Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro`): Tự động bấm kiểm tra luồng đăng nhập, quét mã và thanh toán trên giao diện di động thật ổn định khôn; Day 26 (Vận Hành Phát Hành Lên Cửa Hàng & Cập Nhật Nóng An Toàn Bằng `EAS Update (OTA)` Khóa Dấu Vân Tay `@expo/fingerprint`): Ngăn chặn tuyệt đối việc bắn nhầm bản vá JS mới xuống bản cài nhị phân cũ thiếu mô-đun gốc gây sập ứ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng di động tham chiếu đạt chuẩn hiệu năng 120fps `ch02_flagship_mobile_app`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng di động tham chiếu đạt chuẩn hiệu năng 120fps `ch02_flagship_mobile_app`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đo đạc thực tế tốc độ khung hình, mức tiêu thụ pin/RAM và quy trình nâng cấp phiên bản không gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cử Chỉ 120fps/`Skia`, `FlashList`, Két Ngoại Tuyến & Đường Ống `EAS OTA`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo đạc thực tế tốc độ khung hình, mức tiêu thụ pin/RAM và quy trình nâng cấp phiên bản không gián đoạn.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng di động tham chiếu đạt chuẩn hiệu năng 120fps `ch02_flagship_mobile_app`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng di động tham chiếu đạt chuẩn hiệu năng 120fps `ch02_flagship_mobile_app`

**Tags:** #j7_mobile_desktop_superapp_iot #day27 #review #reanimated_skia #mobile_offline #ota_release

---

# Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`)

## Day 28 — Phát Triển `Zalo Mini App` (Phần 1): Tối Ưu Gói Nhỏ Mở Tức Thì Trên 4G, Bộ Thành Phần `ZaUI` & Chuẩn Thanh Tiêu Đề Xét Duyệt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Kiến trúc Zalo Mini App, Giao diện ZaUI, zmp-sdk, Đổi mã quyền phía máy chủ, Zalo Checkout SDK & Thông báo ZNS | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế bố cục tôn trọng nút đóng/thu nhỏ mặc định của Zalo và chia mảnh mã nguồn dưới ngân sách 2MB.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Phát Triển `Zalo Mini App` (Phần 2): Xin Quyền Đúng Ngữ Cảnh Qua `zmp-sdk` & Đổi Token Lấy Số Điện Thoại Tại Máy Chủ Bảo Mật (Giữ kín khóa bí mật ứng dụng hoàn toàn ở Backend khi gọi Zalo Open API, tuyệt đối không giải mã thông tin nhạy cảm phía )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung giao diện cửa hàng & đặt lịch chuẩn `ZaUI` `zalo_zaui_storefront`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung giao diện cửa hàng & đặt lịch chuẩn `ZaUI` `zalo_zaui_storefront`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết kế bố cục tôn trọng nút đóng/thu nhỏ mặc định của Zalo và chia mảnh mã nguồn dưới ngân sá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển `Zalo Mini App` (Phần 1): Tối Ưu Gói Nhỏ Mở Tức Thì Trên 4G, Bộ Thành Phần `ZaUI` & Chuẩn Thanh Tiêu Đề Xét Duyệt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế bố cục tôn trọng nút đóng/thu nhỏ mặc định của Zalo và chia mảnh mã nguồn dưới ngân sách 2MB.
- Bài 2: Triển khai & kiểm chứng tự động Khung giao diện cửa hàng & đặt lịch chuẩn `ZaUI` `zalo_zaui_storefront`
- Sản phẩm đầu ra kiểm chứng: Khung giao diện cửa hàng & đặt lịch chuẩn `ZaUI` `zalo_zaui_storefront`

**Tags:** #j7_mobile_desktop_superapp_iot #day28 #zalo_mini_app #zaui_components #miniapp_bundle_budget

---

## Day 29 — Phát Triển `Zalo Mini App` (Phần 2): Xin Quyền Đúng Ngữ Cảnh Qua `zmp-sdk` & Đổi Token Lấy Số Điện Thoại Tại Máy Chủ Bảo Mật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Kiến trúc Zalo Mini App, Giao diện ZaUI, zmp-sdk, Đổi mã quyền phía máy chủ, Zalo Checkout SDK & Thông báo ZNS | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ kín khóa bí mật ứng dụng hoàn toàn ở Backend khi gọi Zalo Open API, tuyệt đối không giải mã thông tin nhạy cảm phía khách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Phát Triển `Zalo Mini App` (Phần 1): Tối Ưu Gói Nhỏ Mở Tức Thì Trên 4G, Bộ Thành Phần `ZaUI` & Chuẩn Thanh Tiêu Đề Xét Duyệt): Thiết kế bố cục tôn trọng nút đóng/thu nhỏ mặc định của Zalo và chia mảnh mã nguồn dưới ngân sách 2M
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Phát Triển `Zalo Mini App` (Phần 3): Tích Hợp Thanh Toán `Zalo Checkout SDK`, Xác Thực MAC Webhook & Gửi Tin `ZNS` (Đối soát trạng thái đơn hàng tự động qua chữ ký mật mã và bắn bản tin xác nhận lịch hẹn chuẩn mẫu tới người dùng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cặp mô-đun xin quyền trên Mini App và dịch vụ xác thực máy chủ `zalo_token_exchange_server.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Cặp mô-đun xin quyền trên Mini App và dịch vụ xác thực máy chủ `zalo_token_exchange_server.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ kín khóa bí mật ứng dụng hoàn toàn ở Backend khi gọi Zalo Open API, tuyệt đối không giải mã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển `Zalo Mini App` (Phần 2): Xin Quyền Đúng Ngữ Cảnh Qua `zmp-sdk` & Đổi Token Lấy Số Điện Thoại Tại Máy Chủ Bảo Mật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ kín khóa bí mật ứng dụng hoàn toàn ở Backend khi gọi Zalo Open API, tuyệt đối không giải mã thông tin nhạy cảm phía khách.
- Bài 2: Triển khai & kiểm chứng tự động Cặp mô-đun xin quyền trên Mini App và dịch vụ xác thực máy chủ `zalo_token_exchange_server.ts`
- Sản phẩm đầu ra kiểm chứng: Cặp mô-đun xin quyền trên Mini App và dịch vụ xác thực máy chủ `zalo_token_exchange_server.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day29 #zmp_sdk #zalo_open_api #server_token_exchange

---

## Day 30 — Phát Triển `Zalo Mini App` (Phần 3): Tích Hợp Thanh Toán `Zalo Checkout SDK`, Xác Thực MAC Webhook & Gửi Tin `ZNS`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Kiến trúc Zalo Mini App, Giao diện ZaUI, zmp-sdk, Đổi mã quyền phía máy chủ, Zalo Checkout SDK & Thông báo ZNS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đối soát trạng thái đơn hàng tự động qua chữ ký mật mã và bắn bản tin xác nhận lịch hẹn chuẩn mẫu tới người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Phát Triển `Zalo Mini App` (Phần 1): Tối Ưu Gói Nhỏ Mở Tức Thì Trên 4G, Bộ Thành Phần `ZaUI` & Chuẩn Thanh Tiêu Đề Xét Duyệt): Thiết kế bố cục tôn trọng nút đóng/thu nhỏ mặc định của Zalo và chia mảnh mã nguồn dưới ngân sách 2M; Day 29 (Phát Triển `Zalo Mini App` (Phần 2): Xin Quyền Đúng Ngữ Cảnh Qua `zmp-sdk` & Đổi Token Lấy Số Điện Thoại Tại Máy Chủ Bảo Mật): Giữ kín khóa bí mật ứng dụng hoàn toàn ở Backend khi gọi Zalo Open API, tuyệt đối không giải mã thôn
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ thanh toán `Zalo Checkout` & gửi thông báo `ZNS` tự động `zalo_checkout_zns_flow.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ thanh toán `Zalo Checkout` & gửi thông báo `ZNS` tự động `zalo_checkout_zns_flow.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đối soát trạng thái đơn hàng tự động qua chữ ký mật mã và bắn bản tin xác nhận lịch hẹn chuẩn m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển `Zalo Mini App` (Phần 3): Tích Hợp Thanh Toán `Zalo Checkout SDK`, Xác Thực MAC Webhook & Gửi Tin `ZNS`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đối soát trạng thái đơn hàng tự động qua chữ ký mật mã và bắn bản tin xác nhận lịch hẹn chuẩn mẫu tới người dùng.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ thanh toán `Zalo Checkout` & gửi thông báo `ZNS` tự động `zalo_checkout_zns_flow.ts`
- Sản phẩm đầu ra kiểm chứng: Phân hệ thanh toán `Zalo Checkout` & gửi thông báo `ZNS` tự động `zalo_checkout_zns_flow.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day30 #zalo_checkout_sdk #zns_notifications #mac_webhook_verify

---

## Day 31 — Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặt vào `CloudStorage`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ (Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối không tin dữ liệu thô p)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện làm việc nhóm tương tác xúc giác mượt trong Telegram `tma_native_feel_shell.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Giao diện làm việc nhóm tương tác xúc giác mượt trong Telegram `tma_native_feel_shell.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặt vào `CloudStorage`.
- Bài 2: Triển khai & kiểm chứng tự động Giao diện làm việc nhóm tương tác xúc giác mượt trong Telegram `tma_native_feel_shell.tsx`
- Sản phẩm đầu ra kiểm chứng: Giao diện làm việc nhóm tương tác xúc giác mượt trong Telegram `tma_native_feel_shell.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day31 #telegram_mini_apps #tma_bridge_ui #tma_cloud_storage

---

## Day 32 — Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối không tin dữ liệu thô phía khách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động): Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặt vào
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng (Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùng vật phẩm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ xác thực mật mã danh tính người dùng Telegram `tma_hmac_auth_guard.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Dịch vụ xác thực mật mã danh tính người dùng Telegram `tma_hmac_auth_guard.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối không tin dữ liệu thô phía khách.
- Bài 2: Triển khai & kiểm chứng tự động Dịch vụ xác thực mật mã danh tính người dùng Telegram `tma_hmac_auth_guard.ts`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ xác thực mật mã danh tính người dùng Telegram `tma_hmac_auth_guard.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day32 #initdata_hmac_sha256 #miniapp_auth_security #replay_attack_guard

---

## Day 33 — Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùng vật phẩm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động): Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặt vào; Day 32 (Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ): Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối khô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web (Cô lập đăng nhập, thanh toán, chia sẻ và lưu trữ sau một hợp đồng giao diện duy nhất dễ kiểm thử giả lập trên trình duyệ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ thanh toán hóa đơn `Telegram Stars` hoàn chỉnh `tma_stars_billing_flow.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ thanh toán hóa đơn `Telegram Stars` hoàn chỉnh `tma_stars_billing_flow.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùng vật phẩm.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ thanh toán hóa đơn `Telegram Stars` hoàn chỉnh `tma_stars_billing_flow.ts`
- Sản phẩm đầu ra kiểm chứng: Phân hệ thanh toán hóa đơn `Telegram Stars` hoàn chỉnh `tma_stars_billing_flow.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day33 #telegram_stars #in_app_digital_billing #bot_payment_webhooks

---

## Day 34 — Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cô lập đăng nhập, thanh toán, chia sẻ và lưu trữ sau một hợp đồng giao diện duy nhất dễ kiểm thử giả lập trên trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động): Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặt vào; Day 32 (Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ): Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối khô; Day 33 (Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng): Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùng vật
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Gỡ Bẫy Thực Tế Trong `Super-App WebView`: Kẹt Vuốt Cạnh Quay Lui, Mất Phiên Cookie Bên Thứ Ba & Xung Đột Bàn Phím Ảo (Dùng mã phiên truyền qua tiêu đề ủy quyền thay cho cookie dễ bị chặn và kiểm soát lịch sử điều hướng nội bộ mượt mà.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung chuyển đổi đa siêu ứng dụng sạch gọn `cross_superapp_bridge_adapter.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung chuyển đổi đa siêu ứng dụng sạch gọn `cross_superapp_bridge_adapter.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cô lập đăng nhập, thanh toán, chia sẻ và lưu trữ sau một hợp đồng giao diện duy nhất dễ kiểm th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cô lập đăng nhập, thanh toán, chia sẻ và lưu trữ sau một hợp đồng giao diện duy nhất dễ kiểm thử giả lập trên trình duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Khung chuyển đổi đa siêu ứng dụng sạch gọn `cross_superapp_bridge_adapter.ts`
- Sản phẩm đầu ra kiểm chứng: Khung chuyển đổi đa siêu ứng dụng sạch gọn `cross_superapp_bridge_adapter.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day34 #host_bridge_adapter #cross_miniapp_arch #portability_layer

---

## Day 35 — Gỡ Bẫy Thực Tế Trong `Super-App WebView`: Kẹt Vuốt Cạnh Quay Lui, Mất Phiên Cookie Bên Thứ Ba & Xung Đột Bàn Phím Ảo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng mã phiên truyền qua tiêu đề ủy quyền thay cho cookie dễ bị chặn và kiểm soát lịch sử điều hướng nội bộ mượt mà.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động): Đồng bộ tự động biến màu giao diện theo chủ đề người dùng đang cài trong Telegram và lưu cài đặt vào; Day 32 (Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ): Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối khô; Day 33 (Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng): Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùng vật; Day 34 (Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web): Cô lập đăng nhập, thanh toán, chia sẻ và lưu trữ sau một hợp đồng giao diện duy nhất dễ kiểm thử giả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Bảo Mật Chữ Ký & Trải Nghiệm Bản Địa Trên `Zalo` + `Telegram Mini Apps` (Đóng gói ứng dụng thương mại đa kênh khởi động dưới 800ms và vượt qua trọn bộ kiểm tra an toàn máy chủ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ ca bắt bệnh và sửa lỗi tương thích WebView di động `superapp_webview_clinic.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ ca bắt bệnh và sửa lỗi tương thích WebView di động `superapp_webview_clinic.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Dùng mã phiên truyền qua tiêu đề ủy quyền thay cho cookie dễ bị chặn và kiểm soát lịch sử điều
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Thực Tế Trong `Super-App WebView`: Kẹt Vuốt Cạnh Quay Lui, Mất Phiên Cookie Bên Thứ Ba & Xung Đột Bàn Phím Ảo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng mã phiên truyền qua tiêu đề ủy quyền thay cho cookie dễ bị chặn và kiểm soát lịch sử điều hướng nội bộ mượt mà.
- Bài 2: Triển khai & kiểm chứng tự động Bộ ca bắt bệnh và sửa lỗi tương thích WebView di động `superapp_webview_clinic.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ ca bắt bệnh và sửa lỗi tương thích WebView di động `superapp_webview_clinic.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day35 #webview_quirks #ios_wkwebview_fixes #miniapp_debugging

---

## Day 36 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Bảo Mật Chữ Ký & Trải Nghiệm Bản Địa Trên `Zalo` + `Telegram Mini Apps`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 3: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) | Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói ứng dụng thương mại đa kênh khởi động dưới 800ms và vượt qua trọn bộ kiểm tra an toàn máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ): Kiểm tra nghiêm ngặt chuỗi khóa sắp xếp bảng chữ cái trên Backend trước khi cấp phiên, tuyệt đối khô; Day 33 (Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng): Hoàn tất vòng đời mua gói nâng cấp trong 2 cú chạm kèm đối soát biên lai tự động chống cấp trùng vật; Day 34 (Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web): Cô lập đăng nhập, thanh toán, chia sẻ và lưu trữ sau một hợp đồng giao diện duy nhất dễ kiểm thử giả; Day 35 (Gỡ Bẫy Thực Tế Trong `Super-App WebView`: Kẹt Vuốt Cạnh Quay Lui, Mất Phiên Cookie Bên Thứ Ba & Xung Đột Bàn Phím Ảo): Dùng mã phiên truyền qua tiêu đề ủy quyền thay cho cookie dễ bị chặn và kiểm soát lịch sử điều hướng
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng đặt dịch vụ & thanh toán chạy song song Zalo + Telegram `ch03_cross_superapp_kit`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng đặt dịch vụ & thanh toán chạy song song Zalo + Telegram `ch03_cross_superapp_kit`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đóng gói ứng dụng thương mại đa kênh khởi động dưới 800ms và vượt qua trọn bộ kiểm tra an toàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Bảo Mật Chữ Ký & Trải Nghiệm Bản Địa Trên `Zalo` + `Telegram Mini Apps`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói ứng dụng thương mại đa kênh khởi động dưới 800ms và vượt qua trọn bộ kiểm tra an toàn máy chủ.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng đặt dịch vụ & thanh toán chạy song song Zalo + Telegram `ch03_cross_superapp_kit`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng đặt dịch vụ & thanh toán chạy song song Zalo + Telegram `ch03_cross_superapp_kit`

**Tags:** #j7_mobile_desktop_superapp_iot #day36 #review #zalo_mini_app #telegram_mini_apps #bridge_adapter

---

# Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật

## Day 37 — Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện không bao giờ leo thang thành lệnh hệ điều hành.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ (Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi tham số đầu vào.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung vỏ ứng dụng Desktop bảo mật tự kiểm tra cờ an toàn lúc khởi chạy `electron_fortified_shell`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung vỏ ứng dụng Desktop bảo mật tự kiểm tra cờ an toàn lúc khởi chạy `electron_fortified_shell`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện khô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện không bao giờ leo thang thành lệnh hệ điều hành.
- Bài 2: Triển khai & kiểm chứng tự động Khung vỏ ứng dụng Desktop bảo mật tự kiểm tra cờ an toàn lúc khởi chạy `electron_fortified_shell`
- Sản phẩm đầu ra kiểm chứng: Khung vỏ ứng dụng Desktop bảo mật tự kiểm tra cờ an toàn lúc khởi chạy `electron_fortified_shell`

**Tags:** #j7_mobile_desktop_superapp_iot #day37 #electron_security #context_isolation #preload_sandbox

---

## Day 38 — Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi tham số đầu vào.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 37 (Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ): Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện không ba
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian (Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và phím tức thì.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống kênh giao tiếp `IPC` kiểu an toàn chống gọi trái phép `electron_typed_ipc_router.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống kênh giao tiếp `IPC` kiểu an toàn chống gọi trái phép `electron_typed_ipc_router.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi tham số đầu vào.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống kênh giao tiếp `IPC` kiểu an toàn chống gọi trái phép `electron_typed_ipc_router.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống kênh giao tiếp `IPC` kiểu an toàn chống gọi trái phép `electron_typed_ipc_router.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day38 #typed_electron_ipc #ipc_sender_validation #desktop_rpc

---

## Day 39 — Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và phím tức thì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 37 (Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ): Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện không ba; Day 38 (Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ): Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục (Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc trên màn hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ lập chỉ mục tệp nền kết nối thẳng qua `MessagePort` `electron_utility_worker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Dịch vụ lập chỉ mục tệp nền kết nối thẳng qua `MessagePort` `electron_utility_worker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và phím tức thì.
- Bài 2: Triển khai & kiểm chứng tự động Dịch vụ lập chỉ mục tệp nền kết nối thẳng qua `MessagePort` `electron_utility_worker.ts`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ lập chỉ mục tệp nền kết nối thẳng qua `MessagePort` `electron_utility_worker.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day39 #utility_process #message_port_main #non_blocking_desktop

---

## Day 40 — Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc trên màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 37 (Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ): Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện không ba; Day 38 (Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ): Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi; Day 39 (Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian): Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững (Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính của người dùng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng trợ lý khay hệ thống và phím tắt toàn cục `electron_tray_launcher`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng trợ lý khay hệ thống và phím tắt toàn cục `electron_tray_launcher`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm vi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc trên màn hình.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng trợ lý khay hệ thống và phím tắt toàn cục `electron_tray_launcher`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng trợ lý khay hệ thống và phím tắt toàn cục `electron_tray_launcher`

**Tags:** #j7_mobile_desktop_superapp_iot #day40 #system_tray #global_shortcuts #custom_url_protocol

---

## Day 41 — Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính của người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 37 (Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ): Hiểu vì sao tuyệt đối không bật `nodeIntegration` trên cửa sổ hiển thị để một lỗi giao diện không ba; Day 38 (Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ): Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi; Day 39 (Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian): Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và ph; Day 40 (Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục): Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt (Thiết lập quy trình đóng gói tự động tạo bộ cài đặt chuyên nghiệp trên cả ba hệ điều hành Windows, macOS và Linux.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phần mềm két sắt tri thức cục bộ mã hóa an toàn `electron_workstation_vault`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phần mềm két sắt tri thức cục bộ mã hóa an toàn `electron_workstation_vault`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính củ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính của người dùng.
- Bài 2: Triển khai & kiểm chứng tự động Phần mềm két sắt tri thức cục bộ mã hóa an toàn `electron_workstation_vault`
- Sản phẩm đầu ra kiểm chứng: Phần mềm két sắt tri thức cục bộ mã hóa an toàn `electron_workstation_vault`

**Tags:** #j7_mobile_desktop_superapp_iot #day41 #electron_safestorage #desktop_local_db #os_credential_vault

---

## Day 42 — Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập quy trình đóng gói tự động tạo bộ cài đặt chuyên nghiệp trên cả ba hệ điều hành Windows, macOS và Linux.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 38 (Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ): Tạo lớp gọi thủ tục có gợi ý kiểu tự động giữa cửa sổ giao diện và tiến trình chính kèm xác thực mọi; Day 39 (Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian): Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và ph; Day 40 (Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục): Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc tr; Day 41 (Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững): Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính của ngư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Tự Cập Nhật Bản Vá Chênh Lệch (`Auto-Updater`) & Gỡ Bẫy Phình RAM Khi Mở Nhiều Cửa Sổ Phụ Trong `Electron` (Xác minh chữ ký gói cập nhật trước khi cài và áp dụng bể cửa sổ tái sử dụng để giữ mức tiêu thụ bộ nhớ luôn gọn nhẹ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình đóng gói và ký số đa nền tảng `electron_signed_installers`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Cấu hình đóng gói và ký số đa nền tảng `electron_signed_installers`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết lập quy trình đóng gói tự động tạo bộ cài đặt chuyên nghiệp trên cả ba hệ điều hành Windo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy trình đóng gói tự động tạo bộ cài đặt chuyên nghiệp trên cả ba hệ điều hành Windows, macOS và Linux.
- Bài 2: Triển khai & kiểm chứng tự động Cấu hình đóng gói và ký số đa nền tảng `electron_signed_installers`
- Sản phẩm đầu ra kiểm chứng: Cấu hình đóng gói và ký số đa nền tảng `electron_signed_installers`

**Tags:** #j7_mobile_desktop_superapp_iot #day42 #electron_builder #code_signing_desktop #macos_notarization

---

## Day 43 — Tự Cập Nhật Bản Vá Chênh Lệch (`Auto-Updater`) & Gỡ Bẫy Phình RAM Khi Mở Nhiều Cửa Sổ Phụ Trong `Electron`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác minh chữ ký gói cập nhật trước khi cài và áp dụng bể cửa sổ tái sử dụng để giữ mức tiêu thụ bộ nhớ luôn gọn nhẹ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian): Đẩy tác vụ lập chỉ mục hàng vạn tệp sang tiến trình phụ để cửa sổ ứng dụng luôn phản hồi chuột và ph; Day 40 (Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục): Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc tr; Day 41 (Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững): Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính của ngư; Day 42 (Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt): Thiết lập quy trình đóng gói tự động tạo bộ cài đặt chuyên nghiệp trên cả ba hệ điều hành Windows, m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Danh Mục An Toàn, Truyền Tin `utilityProcess` & Đóng Gói `Electron` (Chạy kiểm toán tự động mọi cờ bảo mật cửa sổ và đo tốc độ mở giao diện đầu tiên dưới 600ms.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đường ống cập nhật an toàn và kiểm soát bộ nhớ đa cửa sổ `electron_updater_memory_diet.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Đường ống cập nhật an toàn và kiểm soát bộ nhớ đa cửa sổ `electron_updater_memory_diet.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xác minh chữ ký gói cập nhật trước khi cài và áp dụng bể cửa sổ tái sử dụng để giữ mức tiêu thụ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Cập Nhật Bản Vá Chênh Lệch (`Auto-Updater`) & Gỡ Bẫy Phình RAM Khi Mở Nhiều Cửa Sổ Phụ Trong `Electron`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh chữ ký gói cập nhật trước khi cài và áp dụng bể cửa sổ tái sử dụng để giữ mức tiêu thụ bộ nhớ luôn gọn nhẹ.
- Bài 2: Triển khai & kiểm chứng tự động Đường ống cập nhật an toàn và kiểm soát bộ nhớ đa cửa sổ `electron_updater_memory_diet.ts`
- Sản phẩm đầu ra kiểm chứng: Đường ống cập nhật an toàn và kiểm soát bộ nhớ đa cửa sổ `electron_updater_memory_diet.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day43 #auto_updater_signing #electron_memory_diet #differential_updates

---

## Day 44 — Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Danh Mục An Toàn, Truyền Tin `utilityProcess` & Đóng Gói `Electron`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 4: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật | Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy kiểm toán tự động mọi cờ bảo mật cửa sổ và đo tốc độ mở giao diện đầu tiên dưới 600ms.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục): Cho phép người dùng bấm tổ hợp phím gọi nhanh cửa sổ công cụ từ bất kỳ phần mềm nào đang làm việc tr; Day 41 (Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững): Bảo vệ khóa API và dữ liệu nhạy cảm bằng cơ chế mã hóa gắn chặt tài khoản đăng nhập máy tính của ngư; Day 42 (Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt): Thiết lập quy trình đóng gói tự động tạo bộ cài đặt chuyên nghiệp trên cả ba hệ điều hành Windows, m; Day 43 (Tự Cập Nhật Bản Vá Chênh Lệch (`Auto-Updater`) & Gỡ Bẫy Phình RAM Khi Mở Nhiều Cửa Sổ Phụ Trong `Electron`): Xác minh chữ ký gói cập nhật trước khi cài và áp dụng bể cửa sổ tái sử dụng để giữ mức tiêu thụ bộ n
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ khung chuẩn phát triển ứng dụng Electron hiện đại `ch04_electron_pro_blueprint`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ khung chuẩn phát triển ứng dụng Electron hiện đại `ch04_electron_pro_blueprint`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chạy kiểm toán tự động mọi cờ bảo mật cửa sổ và đo tốc độ mở giao diện đầu tiên dưới 600ms.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Danh Mục An Toàn, Truyền Tin `utilityProcess` & Đóng Gói `Electron`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy kiểm toán tự động mọi cờ bảo mật cửa sổ và đo tốc độ mở giao diện đầu tiên dưới 600ms.
- Bài 2: Triển khai & kiểm chứng tự động Bộ khung chuẩn phát triển ứng dụng Electron hiện đại `ch04_electron_pro_blueprint`
- Sản phẩm đầu ra kiểm chứng: Bộ khung chuẩn phát triển ứng dụng Electron hiện đại `ch04_electron_pro_blueprint`

**Tags:** #j7_mobile_desktop_superapp_iot #day44 #review #electron #desktop_security #utility_process

---

# Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`)

## Day 45 — Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa giao diện TypeScript với nhân hệ thống.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes` (Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh hệ tệp hay mạng ngo)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng theo dõi tài nguyên máy trạm dung lượng dưới 8MB `tauri2_system_monitor`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng theo dõi tài nguyên máy trạm dung lượng dưới 8MB `tauri2_system_monitor`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa giao diện TypeScript với nhân hệ thống.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng theo dõi tài nguyên máy trạm dung lượng dưới 8MB `tauri2_system_monitor`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng theo dõi tài nguyên máy trạm dung lượng dưới 8MB `tauri2_system_monitor`

**Tags:** #j7_mobile_desktop_superapp_iot #day45 #tauri_v2 #system_webview #tauri_commands

---

## Day 46 — Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh hệ tệp hay mạng ngoài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 45 (Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều): So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa giao
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar` (Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ đóng gói sẵn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình quyền hạn đa cửa sổ chặt chẽ trên `Tauri v2` `tauri2_capabilities_sandbox`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Cấu hình quyền hạn đa cửa sổ chặt chẽ trên `Tauri v2` `tauri2_capabilities_sandbox`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh hệ tệp hay mạng ngoài.
- Bài 2: Triển khai & kiểm chứng tự động Cấu hình quyền hạn đa cửa sổ chặt chẽ trên `Tauri v2` `tauri2_capabilities_sandbox`
- Sản phẩm đầu ra kiểm chứng: Cấu hình quyền hạn đa cửa sổ chặt chẽ trên `Tauri v2` `tauri2_capabilities_sandbox`

**Tags:** #j7_mobile_desktop_superapp_iot #day46 #tauri_capabilities #least_privilege_desktop #filesystem_scopes

---

## Day 47 — Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ đóng gói sẵn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 45 (Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều): So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa giao; Day 46 (Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`): Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json` (Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch bản CI/CD tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ kiểm tra toàn vẹn, nén & mã hóa tệp dùng `Tauri v2` `tauri2_ultralight_utility`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Công cụ kiểm tra toàn vẹn, nén & mã hóa tệp dùng `Tauri v2` `tauri2_ultralight_utility`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ đóng gói sẵn.
- Bài 2: Triển khai & kiểm chứng tự động Công cụ kiểm tra toàn vẹn, nén & mã hóa tệp dùng `Tauri v2` `tauri2_ultralight_utility`
- Sản phẩm đầu ra kiểm chứng: Công cụ kiểm tra toàn vẹn, nén & mã hóa tệp dùng `Tauri v2` `tauri2_ultralight_utility`

**Tags:** #j7_mobile_desktop_superapp_iot #day47 #tauri_channels #sidecar_binaries #rust_frontend_stream

---

## Day 48 — Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch bản CI/CD tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 45 (Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều): So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa giao; Day 46 (Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`): Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh; Day 47 (Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`): Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink` (Dựng bố cục chia cột, thanh tìm kiếm lọc nhanh và biểu đồ tiến độ cập nhật mượt mà không làm nháy dòng chữ Terminal.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ dòng lệnh kiểm tra và khởi tạo dự án đa chế độ `ergonomic_dev_cli.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Công cụ dòng lệnh kiểm tra và khởi tạo dự án đa chế độ `ergonomic_dev_cli.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch bản CI/CD tự động.
- Bài 2: Triển khai & kiểm chứng tự động Công cụ dòng lệnh kiểm tra và khởi tạo dự án đa chế độ `ergonomic_dev_cli.ts`
- Sản phẩm đầu ra kiểm chứng: Công cụ dòng lệnh kiểm tra và khởi tạo dự án đa chế độ `ergonomic_dev_cli.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day48 #cli_ergonomics #unix_pipes_tty #exit_codes

---

## Day 49 — Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng bố cục chia cột, thanh tìm kiếm lọc nhanh và biểu đồ tiến độ cập nhật mượt mà không làm nháy dòng chữ Terminal.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 45 (Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều): So sánh kiến trúc bộ nhớ siêu nhẹ của Tauri v2 với Electron và thiết lập giao tiếp an toàn giữa giao; Day 46 (Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`): Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh; Day 47 (Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`): Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ ; Day 48 (Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`): Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch bản 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Gỡ Bẫy Công Cụ Dòng Lệnh Đa Hệ Điều Hành (`Windows` ↔ `POSIX`): Dấu Phân Cách Đường Dẫn, Bảng Mã `UTF-8` & Diệt Cây Tiến Trình Con (Đảm bảo khi người dùng nhấn `Ctrl+C` thì toàn bộ cây tiến trình con được thu hồi sạch sẽ không để lại cổng mạng bị chiếm)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện quản trị tác vụ tương tác trên dòng lệnh `ink_interactive_dashboard.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Giao diện quản trị tác vụ tương tác trên dòng lệnh `ink_interactive_dashboard.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Dựng bố cục chia cột, thanh tìm kiếm lọc nhanh và biểu đồ tiến độ cập nhật mượt mà không làm nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng bố cục chia cột, thanh tìm kiếm lọc nhanh và biểu đồ tiến độ cập nhật mượt mà không làm nháy dòng chữ Terminal.
- Bài 2: Triển khai & kiểm chứng tự động Giao diện quản trị tác vụ tương tác trên dòng lệnh `ink_interactive_dashboard.tsx`
- Sản phẩm đầu ra kiểm chứng: Giao diện quản trị tác vụ tương tác trên dòng lệnh `ink_interactive_dashboard.tsx`

**Tags:** #j7_mobile_desktop_superapp_iot #day49 #ink_terminal_ui #tui_components #terminal_focus_nav

---

## Day 50 — Gỡ Bẫy Công Cụ Dòng Lệnh Đa Hệ Điều Hành (`Windows` ↔ `POSIX`): Dấu Phân Cách Đường Dẫn, Bảng Mã `UTF-8` & Diệt Cây Tiến Trình Con
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo khi người dùng nhấn `Ctrl+C` thì toàn bộ cây tiến trình con được thu hồi sạch sẽ không để lại cổng mạng bị chiếm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`): Áp dụng nguyên lý đặc quyền tối thiểu để cửa sổ xem trước tài liệu hoàn toàn không có quyền gọi lệnh; Day 47 (Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`): Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ ; Day 48 (Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`): Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch bản ; Day 49 (Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink`): Dựng bố cục chia cột, thanh tìm kiếm lọc nhanh và biểu đồ tiến độ cập nhật mượt mà không làm nháy dò
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Phân Quyền `Tauri v2` & Trải Nghiệm Công Cụ Dòng Lệnh `CLI`/`Ink TUI` (Kết hợp ứng dụng cửa sổ nhẹ Tauri dùng chung lõi thư viện với công cụ dòng lệnh tự động hóa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình quản lý tiến trình con đa nền tảng sạch tài nguyên `crossplatform_process_supervisor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình quản lý tiến trình con đa nền tảng sạch tài nguyên `crossplatform_process_supervisor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo khi người dùng nhấn `Ctrl+C` thì toàn bộ cây tiến trình con được thu hồi sạch sẽ không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Công Cụ Dòng Lệnh Đa Hệ Điều Hành (`Windows` ↔ `POSIX`): Dấu Phân Cách Đường Dẫn, Bảng Mã `UTF-8` & Diệt Cây Tiến Trình Con
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi người dùng nhấn `Ctrl+C` thì toàn bộ cây tiến trình con được thu hồi sạch sẽ không để lại cổng mạng bị chiếm.
- Bài 2: Triển khai & kiểm chứng tự động Trình quản lý tiến trình con đa nền tảng sạch tài nguyên `crossplatform_process_supervisor.ts`
- Sản phẩm đầu ra kiểm chứng: Trình quản lý tiến trình con đa nền tảng sạch tài nguyên `crossplatform_process_supervisor.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day50 #cross_platform_spawn #graceful_sigint #windows_posix_paths

---

## Day 51 — Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Phân Quyền `Tauri v2` & Trải Nghiệm Công Cụ Dòng Lệnh `CLI`/`Ink TUI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 5: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) | Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp ứng dụng cửa sổ nhẹ Tauri dùng chung lõi thư viện với công cụ dòng lệnh tự động hóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`): Truyền tiến độ xử lý tệp nhiều GB mượt 60 lần/giây lên giao diện và quản lý vòng đời tiến trình phụ ; Day 48 (Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`): Tự động chuyển sang chế độ xuất dữ liệu máy đọc sạch không mã màu khi phát hiện chạy trong kịch bản ; Day 49 (Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink`): Dựng bố cục chia cột, thanh tìm kiếm lọc nhanh và biểu đồ tiến độ cập nhật mượt mà không làm nháy dò; Day 50 (Gỡ Bẫy Công Cụ Dòng Lệnh Đa Hệ Điều Hành (`Windows` ↔ `POSIX`): Dấu Phân Cách Đường Dẫn, Bảng Mã `UTF-8` & Diệt Cây Tiến Trình Con): Đảm bảo khi người dùng nhấn `Ctrl+C` thì toàn bộ cây tiến trình con được thu hồi sạch sẽ không để lạ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ tiện ích máy trạm kép Desktop + CLI đồng bộ `ch05_workstation_toolkit`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ tiện ích máy trạm kép Desktop + CLI đồng bộ `ch05_workstation_toolkit`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp ứng dụng cửa sổ nhẹ Tauri dùng chung lõi thư viện với công cụ dòng lệnh tự động hóa.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Phân Quyền `Tauri v2` & Trải Nghiệm Công Cụ Dòng Lệnh `CLI`/`Ink TUI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp ứng dụng cửa sổ nhẹ Tauri dùng chung lõi thư viện với công cụ dòng lệnh tự động hóa.
- Bài 2: Triển khai & kiểm chứng tự động Bộ tiện ích máy trạm kép Desktop + CLI đồng bộ `ch05_workstation_toolkit`
- Sản phẩm đầu ra kiểm chứng: Bộ tiện ích máy trạm kép Desktop + CLI đồng bộ `ch05_workstation_toolkit`

**Tags:** #j7_mobile_desktop_superapp_iot #day51 #review #tauri_v2 #ink_tui #cli_engineering

---

# Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7

## Day 52 — Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cáp đột ngột êm ái.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng) (Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết bị vào vùng phủ sóng)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trạm cấu hình & dao động ký số trên trình duyệt kèm bộ phát mô phỏng `webserial_oscilloscope_hub.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trạm cấu hình & dao động ký số trên trình duyệt kèm bộ phát mô phỏng `webserial_oscilloscope_hub.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)
- **Cảnh báo / Lưu ý đặc thù:** Chỉ thực hành trên mạch vi điều khiển điện một chiều 3.3V/5V cấp qua USB có cầu chì bảo hộ và giám sát; không đấu nối mạch thử nghiệm vào nguồn điện lưới
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cáp đột ngột êm ái.
- Bài 2: Triển khai & kiểm chứng tự động Trạm cấu hình & dao động ký số trên trình duyệt kèm bộ phát mô phỏng `webserial_oscilloscope_hub.ts`
- Sản phẩm đầu ra kiểm chứng: Trạm cấu hình & dao động ký số trên trình duyệt kèm bộ phát mô phỏng `webserial_oscilloscope_hub.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day52 #webserial_api #esp32_protocol #serial_transform_stream

---

## Day 53 — Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết bị vào vùng phủ sóng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)): Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cáp đột
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển (Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài trình điều khiển nặn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng theo dõi thông số cảm biến không dây `BLE` kèm bộ phát mô phỏng `webbluetooth_sensor_monitor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bảng theo dõi thông số cảm biến không dây `BLE` kèm bộ phát mô phỏng `webbluetooth_sensor_monitor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết bị vào vùng phủ sóng.
- Bài 2: Triển khai & kiểm chứng tự động Bảng theo dõi thông số cảm biến không dây `BLE` kèm bộ phát mô phỏng `webbluetooth_sensor_monitor.ts`
- Sản phẩm đầu ra kiểm chứng: Bảng theo dõi thông số cảm biến không dây `BLE` kèm bộ phát mô phỏng `webbluetooth_sensor_monitor.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day53 #webbluetooth_ble #gatt_characteristics #ble_simulator

---

## Day 54 — Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài trình điều khiển nặng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)): Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cáp đột; Day 53 (Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)): Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp) (Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu diễn trực tiếp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng cấu hình phím macro phần cứng kèm thiết bị mô phỏng `webhid_macro_configurator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng cấu hình phím macro phần cứng kèm thiết bị mô phỏng `webhid_macro_configurator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài trình điều khiển nặng.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng cấu hình phím macro phần cứng kèm thiết bị mô phỏng `webhid_macro_configurator.ts`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng cấu hình phím macro phần cứng kèm thiết bị mô phỏng `webhid_macro_configurator.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day54 #webhid_api #hid_report_descriptors #hardware_configurator

---

## Day 55 — Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu diễn trực tiếp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)): Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cáp đột; Day 53 (Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)): Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết ; Day 54 (Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển): Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`) (Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho bảng điều khiển vừa )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn điều khiển nhạc cụ và ánh xạ cần gạt `WebMIDI` `webmidi_synth_controller.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bàn điều khiển nhạc cụ và ánh xạ cần gạt `WebMIDI` `webmidi_synth_controller.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu diễn trực tiếp.
- Bài 2: Triển khai & kiểm chứng tự động Bàn điều khiển nhạc cụ và ánh xạ cần gạt `WebMIDI` `webmidi_synth_controller.ts`
- Sản phẩm đầu ra kiểm chứng: Bàn điều khiển nhạc cụ và ánh xạ cần gạt `WebMIDI` `webmidi_synth_controller.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day55 #webmidi_instruments #midi_cc_mapping #live_performance_js

---

## Day 56 — Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho bảng điều khiển vừa mở.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)): Dùng luồng biến đổi ghép mảnh byte từ cổng nối tiếp thành gói đo đạc hoàn chỉnh và xử lý rút cáp đột; Day 53 (Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)): Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết ; Day 54 (Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển): Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài ; Day 55 (Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)): Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng (Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác ngay giây phút có mạng lại.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cụm thu thập và giám sát trạng thái sống còn thiết bị qua `MQTT` `mqtt_telemetry_broker_lab.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Cụm thu thập và giám sát trạng thái sống còn thiết bị qua `MQTT` `mqtt_telemetry_broker_lab.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho bảng điều khiển vừa mở.
- Bài 2: Triển khai & kiểm chứng tự động Cụm thu thập và giám sát trạng thái sống còn thiết bị qua `MQTT` `mqtt_telemetry_broker_lab.ts`
- Sản phẩm đầu ra kiểm chứng: Cụm thu thập và giám sát trạng thái sống còn thiết bị qua `MQTT` `mqtt_telemetry_broker_lab.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day56 #mqtt_protocol #mqtt_qos_lwt #iot_messaging

---

## Day 57 — Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác ngay giây phút có mạng lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)): Đọc thông số nhiệt ẩm dạng mảng nhị phân `DataView` và tự động đăng ký nhận lại thông báo khi thiết ; Day 54 (Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển): Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài ; Day 55 (Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)): Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu; Day 56 (Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)): Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C` (Viết trình đọc cảm biến số và điều khiển độ rộng xung tiết kiệm năng lượng chạy vừa trên vi điều khiển vừa trên bộ mô ph)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ quản lý bản sao trạng thái đội thiết bị qua `MQTT` `mqtt_device_shadow_core.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Dịch vụ quản lý bản sao trạng thái đội thiết bị qua `MQTT` `mqtt_device_shadow_core.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác nga
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác ngay giây phút có mạng lại.
- Bài 2: Triển khai & kiểm chứng tự động Dịch vụ quản lý bản sao trạng thái đội thiết bị qua `MQTT` `mqtt_device_shadow_core.ts`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ quản lý bản sao trạng thái đội thiết bị qua `MQTT` `mqtt_device_shadow_core.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day57 #device_shadow #offline_device_sync #fleet_state_sync

---

## Day 58 — Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết trình đọc cảm biến số và điều khiển độ rộng xung tiết kiệm năng lượng chạy vừa trên vi điều khiển vừa trên bộ mô phỏng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển): Xây dựng trình cấu hình phím tắt phần cứng chạy thẳng trên trình duyệt không yêu cầu người dùng cài ; Day 55 (Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)): Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu; Day 56 (Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)): Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho ; Day 57 (Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng): Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác ngay giâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Gỡ Bẫy Lập Trình Phần Cứng & `IoT`: Khử Nhiễu Cảm Biến, Lệch Thứ Tự Byte `Endianness` & Chống Bão Kết Nối Lại Sau Cúp Điện (Áp dụng bộ lọc trung vị khử gai nhiễu và giãn cách ngẫu nhiên khi hàng nghìn thiết bị cùng kết nối lại máy chủ một lúc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản điều khiển trạm ngoại vi thông minh kèm bộ mô phỏng `espruino_virtual_mcu_node.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Kịch bản điều khiển trạm ngoại vi thông minh kèm bộ mô phỏng `espruino_virtual_mcu_node.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Viết trình đọc cảm biến số và điều khiển độ rộng xung tiết kiệm năng lượng chạy vừa trên vi điề
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C`
- **Cảnh báo / Lưu ý đặc thù:** Luôn tuân thủ giới hạn dòng điện chân GPIO 3.3V, dùng cách ly quang học bảo hộ và giám sát an toàn khi thử nghiệm ngoại vi điện áp thấp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết trình đọc cảm biến số và điều khiển độ rộng xung tiết kiệm năng lượng chạy vừa trên vi điều khiển vừa trên bộ mô phỏng.
- Bài 2: Triển khai & kiểm chứng tự động Kịch bản điều khiển trạm ngoại vi thông minh kèm bộ mô phỏng `espruino_virtual_mcu_node.ts`
- Sản phẩm đầu ra kiểm chứng: Kịch bản điều khiển trạm ngoại vi thông minh kèm bộ mô phỏng `espruino_virtual_mcu_node.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day58 #espruino_iot #pwm_i2c_sensors #low_voltage_mcu

---

## Day 59 — Gỡ Bẫy Lập Trình Phần Cứng & `IoT`: Khử Nhiễu Cảm Biến, Lệch Thứ Tự Byte `Endianness` & Chống Bão Kết Nối Lại Sau Cúp Điện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng bộ lọc trung vị khử gai nhiễu và giãn cách ngẫu nhiên khi hàng nghìn thiết bị cùng kết nối lại máy chủ một lúc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 55 (Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)): Kết nối bàn phím đàn MIDI vật lý hoặc ảo trực tiếp vào bộ tổng hợp âm thanh trên trình duyệt để biểu; Day 56 (Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)): Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho ; Day 57 (Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng): Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác ngay giâ; Day 58 (Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C`): Viết trình đọc cảm biến số và điều khiển độ rộng xung tiết kiệm năng lượng chạy vừa trên vi điều khi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI` & Nền Tảng `MQTT Device Shadow` (Kết nối hoàn chỉnh từ cảm biến/bộ mô phỏng qua cổng cục bộ lên bảng điều khiển đám mây có bộ đệm ngoại tuyến.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ mô phỏng nhiễu đường truyền & kiểm định độ bền trạm IoT `iot_resilience_testbed.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ mô phỏng nhiễu đường truyền & kiểm định độ bền trạm IoT `iot_resilience_testbed.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Áp dụng bộ lọc trung vị khử gai nhiễu và giãn cách ngẫu nhiên khi hàng nghìn thiết bị cùng kết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Lập Trình Phần Cứng & `IoT`: Khử Nhiễu Cảm Biến, Lệch Thứ Tự Byte `Endianness` & Chống Bão Kết Nối Lại Sau Cúp Điện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng bộ lọc trung vị khử gai nhiễu và giãn cách ngẫu nhiên khi hàng nghìn thiết bị cùng kết nối lại máy chủ một lúc.
- Bài 2: Triển khai & kiểm chứng tự động Bộ mô phỏng nhiễu đường truyền & kiểm định độ bền trạm IoT `iot_resilience_testbed.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ mô phỏng nhiễu đường truyền & kiểm định độ bền trạm IoT `iot_resilience_testbed.ts`

**Tags:** #j7_mobile_desktop_superapp_iot #day59 #sensor_filtering #mqtt_reconnect_jitter #binary_endianness

---

## Day 60 — Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI` & Nền Tảng `MQTT Device Shadow`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối hoàn chỉnh từ cảm biến/bộ mô phỏng qua cổng cục bộ lên bảng điều khiển đám mây có bộ đệm ngoại tuyến.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)): Phát hiện tức thì trạm cảm biến bị rớt nguồn ngoài hiện trường và khôi phục trạng thái mới nhất cho ; Day 57 (Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng): Đảm bảo lệnh đổi cấu hình gửi lúc trạm ngoại vi đang mất điện vẫn tự động áp dụng chính xác ngay giâ; Day 58 (Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C`): Viết trình đọc cảm biến số và điều khiển độ rộng xung tiết kiệm năng lượng chạy vừa trên vi điều khi; Day 59 (Gỡ Bẫy Lập Trình Phần Cứng & `IoT`: Khử Nhiễu Cảm Biến, Lệch Thứ Tự Byte `Endianness` & Chống Bão Kết Nối Lại Sau Cúp Điện): Áp dụng bộ lọc trung vị khử gai nhiễu và giãn cách ngẫu nhiên khi hàng nghìn thiết bị cùng kết nối l
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ khung thu thập và điều khiển thiết bị thông minh `ch06_iot_hardware_bridge`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ khung thu thập và điều khiển thiết bị thông minh `ch06_iot_hardware_bridge`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết nối hoàn chỉnh từ cảm biến/bộ mô phỏng qua cổng cục bộ lên bảng điều khiển đám mây có bộ đệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI` & Nền Tảng `MQTT Device Shadow`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối hoàn chỉnh từ cảm biến/bộ mô phỏng qua cổng cục bộ lên bảng điều khiển đám mây có bộ đệm ngoại tuyến.
- Bài 2: Triển khai & kiểm chứng tự động Bộ khung thu thập và điều khiển thiết bị thông minh `ch06_iot_hardware_bridge`
- Sản phẩm đầu ra kiểm chứng: Bộ khung thu thập và điều khiển thiết bị thông minh `ch06_iot_hardware_bridge`

**Tags:** #j7_mobile_desktop_superapp_iot #day60 #review #webserial_ble #webhid_midi #mqtt_iot

---

## Day 61 — Capstone Khóa 7 (Phần 1): Trạm Biên Desktop (`Tauri v2`) + Bảng Lệnh `Ink TUI` Thu Nhận `WebSerial`/Mô Phỏng, Đệm `SQLite` & Đồng Bộ `MQTT Device Shadow`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: Đồ án Tổng kết Khóa 7: Xây dựng Hệ Sinh Thái Giám Sát & Điều Khiển Trạm Thông Minh Đa Thiết Bị (`OmniSense Edge`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vận hành trạm thu thập tại chỗ vẽ đồ thị trực tiếp, lưu bền không mất một mẫu đo nào khi đứt mạng Internet và tự đồng bộ bù.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 7 (Phần 2): Ứng Dụng Di Động `React Native` (Biểu Đồ `Skia` 120fps, Khóa Sinh Trắc Học) & Cổng Cảnh Báo Nhanh Trên `Zalo` / `Telegram Mini App` (Nhận thông báo đẩy khi vượt ngưỡng, xem nhanh trạng thái trong Zalo/Telegram hoặc xác thực vân tay trên app di động để g)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ Trạm biên Desktop + CLI TUI + Mô phỏng cảm biến của `OmniSense Edge`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ Trạm biên Desktop + CLI TUI + Mô phỏng cảm biến của `OmniSense Edge`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Vận hành trạm thu thập tại chỗ vẽ đồ thị trực tiếp, lưu bền không mất một mẫu đo nào khi đứt mạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Capstone Khóa 7 (Phần 1): Trạm Biên Desktop (`Tauri v2`) + Bảng Lệnh `Ink TUI` Thu Nhận `WebSerial`/Mô Phỏng, Đệm `SQLite` & Đồng Bộ `MQTT Device Shadow`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vận hành trạm thu thập tại chỗ vẽ đồ thị trực tiếp, lưu bền không mất một mẫu đo nào khi đứt mạng Internet và tự đồng bộ bù.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ Trạm biên Desktop + CLI TUI + Mô phỏng cảm biến của `OmniSense Edge`
- Sản phẩm đầu ra kiểm chứng: Phân hệ Trạm biên Desktop + CLI TUI + Mô phỏng cảm biến của `OmniSense Edge`

**Tags:** #j7_mobile_desktop_superapp_iot #day61 #capstone #omnisense_gateway #tauri_iot #device_shadow_sync

---

## Day 62 — Capstone Khóa 7 (Phần 2): Ứng Dụng Di Động `React Native` (Biểu Đồ `Skia` 120fps, Khóa Sinh Trắc Học) & Cổng Cảnh Báo Nhanh Trên `Zalo` / `Telegram Mini App`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Mobile (React Native Fabric/JSI + Expo), Super-App (Zalo & Telegram Mini Apps), Desktop (Electron & Tauri v2), CLI/Ink TUI & Phần Cứng IoT | Chương: Chương 6: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 | Unit: Đồ án Tổng kết Khóa 7: Xây dựng Hệ Sinh Thái Giám Sát & Điều Khiển Trạm Thông Minh Đa Thiết Bị (`OmniSense Edge`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhận thông báo đẩy khi vượt ngưỡng, xem nhanh trạng thái trong Zalo/Telegram hoặc xác thực vân tay trên app di động để gửi lệnh điều chỉnh an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Capstone Khóa 7 (Phần 1): Trạm Biên Desktop (`Tauri v2`) + Bảng Lệnh `Ink TUI` Thu Nhận `WebSerial`/Mô Phỏng, Đệm `SQLite` & Đồng Bộ `MQTT Device Shadow`): Vận hành trạm thu thập tại chỗ vẽ đồ thị trực tiếp, lưu bền không mất một mẫu đo nào khi đứt mạng In
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ sinh thái đa nền tảng hoàn chỉnh `OmniSense Edge v1.0` chạy liền mạch trên 4 loại thiết bị
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ sinh thái đa nền tảng hoàn chỉnh `OmniSense Edge v1.0` chạy liền mạch trên 4 loại thiết bị; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nhận thông báo đẩy khi vượt ngưỡng, xem nhanh trạng thái trong Zalo/Telegram hoặc xác thực vân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Capstone Khóa 7 (Phần 2): Ứng Dụng Di Động `React Native` (Biểu Đồ `Skia` 120fps, Khóa Sinh Trắc Học) & Cổng Cảnh Báo Nhanh Trên `Zalo` / `Telegram Mini App`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhận thông báo đẩy khi vượt ngưỡng, xem nhanh trạng thái trong Zalo/Telegram hoặc xác thực vân tay trên app di động để gửi lệnh điều chỉnh an toàn.
- Bài 2: Triển khai & kiểm chứng tự động Hệ sinh thái đa nền tảng hoàn chỉnh `OmniSense Edge v1.0` chạy liền mạch trên 4 loại thiết bị
- Sản phẩm đầu ra kiểm chứng: Hệ sinh thái đa nền tảng hoàn chỉnh `OmniSense Edge v1.0` chạy liền mạch trên 4 loại thiết bị

**Tags:** #j7_mobile_desktop_superapp_iot #day62 #capstone #omnisense_mobile #skia_charts #superapp_alerts

---
