# Project Log — Google_AI_Ultra_3steps (Plan A Pro Max)

## [2026-12-09] — Chuẩn hóa chạy trên LDPlayer 9 & kiểm tra `svendn03@gmail.com`

### 1. Sửa mã nguồn tương thích LDPlayer 9 (tham chiếu `UpdateUltra/Google_AI_Ultra` & `Update AI`):
- [plan_a_device.py](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/plan_a_device.py):
  - Bổ sung `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`, `D:\LDPlayer\LDPlayer9\adb.exe`, `C:\LDPlayer\LDPlayer9\adb.exe` vào `ADB_CANDIDATES` và cổng `5555` vào `pick_device()`.
  - Thêm `is_adbd_root()` và `shell_root()` (`su -c`) cho `kill_frida_processes()` và `ensure_frida_server()`.
  - Cập nhật kiểm tra cổng nghe `frida-server` dùng `(ss -ltnp 2>/dev/null || netstat -ltn 2>/dev/null) | grep :27042`.
- [plan_a_envcheck.py](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/plan_a_envcheck.py):
  - Thêm `D:\LDPlayer\LDPlayer9\adb.exe` vào `ADB_CANDIDATES`.
- [_common.bat](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/_common.bat):
  - Thêm đường dẫn `Python314` và `D:\LDPlayer\LDPlayer9\adb.exe` / `C:\LDPlayer\LDPlayer9\adb.exe`.
- [multiline_ultra.py](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/multiline_ultra.py):
  - Cập nhật `query_library_purchases()` ưu tiên `device.shell_root(...)` khi copy `library.db`, `library.db-wal`, `library.db-shm`.
  - Sửa lỗi cú pháp `` `n `` thành `\n` trong `print_offers()`.
- [tests/test_multiline_ultra.py](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/tests/test_multiline_ultra.py):
  - Cập nhật 2 unit test Bước 3 (`test_strip_base_and_auto_leave_only_ultra` và `test_purchase_must_be_new_and_exact_shape`) theo logic `keep: True` mới của `Fix_Step3`.
- Tạo [requirements.txt](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/requirements.txt) (`frida>=16,<17`) và sinh [_env.local.bat](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/_env.local.bat) qua `plan_a_envcheck.py`.

### 2. Kiểm tra offline & môi trường LDPlayer 9:
- `C:\Python314\python.exe -X utf8 -m py_compile multiline_ultra.py plan_a_device.py plan_a_envcheck.py plan_a_launcher.py plan_a_menu.py Fix_Step3.py`: PASS.
- `C:\Python314\python.exe -X utf8 -m unittest discover -s tests -v`: 10/10 PASS.
- `C:\Python314\python.exe -X utf8 -m zipfile -t modules/module_910.apk`: PASS.
- `C:\Python314\python.exe -X utf8 plan_a_envcheck.py --fix --prefetch-frida-server`: Toàn bộ `[OK]` (`Python 3.14.7`, `frida 16.5.9`, `D:\LDPlayer\LDPlayer9\adb.exe`, `emulator-5554`, `uid=0(root)`, `frida-server-16.5.9` sẵn trên thiết bị).

### 3. Chuyển tài khoản & kiểm tra `svendn03@gmail.com`:
- Đã gỡ tài khoản cũ `kuraidat4@gmail.com` khỏi `emulator-5554` (`dumpsys account` sạch).
- Đã đăng nhập `svendn03@gmail.com` vào `emulator-5554` (sau khi người dùng xác nhận 2FA trên điện thoại).
- Kiểm tra Google Play Payment Methods: hiện có **Thẻ 2 (`Visa-0841`)** và 2 mục nhà mạng `Mobifone`; chưa thấy thẻ ngân hàng nào khác (`Visa-2646` không có). Lưu ý: trang web `payments.google.com` đang yêu cầu xác thực lại (`reauthprompt`) nếu muốn kiểm tra/xóa thêm trên web.
- `C:\Python314\python.exe -X utf8 multiline_ultra.py --stage inspect`:
  - `g1.30gb | null | 0,89 US$/P1M`
  - `g1.workspace_addon | null | 20,00 US$/P1Y`
  - `g1.workspace_addon | null | 2,00 US$/P1M`
  - `g1.ai.pro | null | 199,99 US$/P1M`
  - `Purchases`: Không có gói đăng ký đang hoạt động; Google One hiển thị `9,61 GB/15 GB` (`Nâng cấp`).
- **Kết quả chạy `--stage auto` trên `svendn03@gmail.com` ([svendn03.json](file:///c:/Users/games/Desktop/Project/Python/Python%20MyWork/Project1/GravityCode/Google_AI_Ultra_3steps/multiline-ultra-report/svendn03.json))**:
  - **Bước 1 (`initial`)**: ✅ Thành công trên Thẻ 2 (`Visa-0841`), `OrderId: SOP.3370-2570-6047-68884`, `30 GB + Gmail Professional Add On`, `Kỳ thanh toán tiếp theo: 2,89 US$ vào ngày 9 thg 1, 2027`, trạng thái `Đang hoạt động`.
  - **Bước 2 (`add-ultra`)**: ❌ Google Play trả về popup `Lỗi: Người dùng không đủ điều kiện cho giao dịch mua này.` (khả năng cao do `svendn03@gmail.com` đã từng chạy gói Ultra theo luồng này vào 2026-12-03). Đã dừng ở `add-ultra` (chưa phát sinh giao dịch Bước 2).
  - **Hủy gói & Hoàn tiền**: Gói `30 GB + Gmail Professional Add On` đã chuyển trạng thái **`Đã hủy`** (hết hạn `9 thg 1, 2027`); trên `support.google.com/googleplay/workflow/9813244?hl=vi` (tài khoản `svendn03@gmail.com`) hiển thị **`100% — Yêu cầu hoàn tiền của bạn đã được gửi đi xem xét`** (chờ email phản hồi từ Google).
