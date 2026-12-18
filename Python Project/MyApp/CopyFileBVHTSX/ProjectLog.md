# ProjectLog — Copy File to Folder

## 2026-12-17 — Nâng Cấp Toàn Diện Tốc Độ, An Toàn Dữ Liệu & Giao Diện CustomTkinter Dark Mode

### 1. Mục Tiêu & Phạm Vi
- Nâng cấp công cụ đồng bộ/copy thư mục gia tăng đa luồng ([CopyFileToFolder.py](CopyFileToFolder.py)) — công cụ đã tạo kho `D:\BVHTSX` (`copy_log.txt` & `copy_state.json`).
- Tuyệt đối không chỉnh sửa hay làm ảnh hưởng dữ liệu thật trong `D:\BVHTSX`; bảo đảm tương thích ngược 100% với định dạng `copy_state.json` và `copy_log.txt` hiện có.

### 2. Các File Tạo Mới / Chỉnh Sửa
- **`copy_engine.py`** *(mới)*: Tách lõi quét & copy hiệu năng cao độc lập khỏi giao diện:
  - Quét 1 lượt duy nhất bằng `os.scandir()` đệ quy (tận dụng `entry.stat(follow_symlinks=False)` từ WinAPI) thay cho 3 lượt `os.walk()`.
  - Hỗ trợ **Windows Long Path** (`\\?\` và `\\?\UNC\`) cho đường dẫn sâu hoặc ổ mạng SMB >260 ký tự.
  - **Atomic Copy**: copy theo chunk 1 MB vào file tạm `.copytmp_<pid>_<tid>.part` cùng thư mục đích, giữ nguyên `atime_ns`/`mtime_ns`, rồi `os.replace()`; tự động **retry 2 lần** (`0.3s`, `0.8s`) khi gặp lỗi mạng tạm thời và tự dọn file `.part` nếu dừng/lỗi.
  - **Checkpoint định kỳ `copy_state.json`**: ghi nguyên tử mỗi 200 file hoặc mỗi 5 giây và luôn lưu trong khối `finally` khi dừng/kết thúc; sửa lỗi chế độ `FORCE_ALL` làm mất state cũ khi dừng giữa chừng.
  - **Buffered Log (`copy_log.txt`)**: giữ 1 file handle mở suốt phiên (flush mỗi 100 dòng hoặc 2 giây), không mở/đóng hàng chục nghìn lần; ở chế độ `NEW_OR_CHANGED_BY_STAT` chỉ nạp các dòng thư mục (`D\t...`) thay vì toàn bộ file log.
  - **Bounded `ThreadPoolExecutor`**: giới hạn số futures đang chạy song song (`max(workers * 4, 32)`) để phản hồi `Stop` tức thì.
  - **Bộ lọc file rác mặc định**: bỏ qua `~$*`, `*.tmp`, `Thumbs.db`, `desktop.ini`, `.copytmp_*` (có tùy chọn tắt/bật và thêm mẫu loại trừ tùy chỉnh).
  - Hỗ trợ `dry_run()`, `only_rel_paths` (thử lại file lỗi) và `PresetManager` (`presets.json`).
- **`CopyFileToFolder.py`** *(nâng cấp)*:
  - Tích hợp auto-install `customtkinter>=5.2.0` theo chuẩn `python_auto_install` (hỗ trợ `--user`/venv, `site.addsitedir`, hộp thoại hướng dẫn cài thủ công thoát mã `2`).
  - Giao diện **CustomTkinter Dark Mode (Catppuccin Mocha)** cho phép resize (`1060x740`, `minsize 900x620`).
  - Bổ sung thanh **Preset Job** (Lưu/Chọn/Xóa + hiển thị thời điểm chạy cuối), nút **Quét thử (Dry-run)**, **Thử lại file lỗi**, **Mở đích**, **Mở copy_log.txt**.
  - 4 thẻ KPI realtime (`Đã copy`, `Bỏ qua`, `Lỗi`, `Tốc độ & ETA`), thanh tiến trình cho cả pha quét (`indeterminate`) và pha copy (`determinate`).
  - 2 tab hiệu năng cao: Tab **Nhật ký hoạt động** (`tk.Text` cập nhật batch mỗi ~90ms, giới hạn 1.500 dòng trên UI) và Tab **Danh sách lỗi** (`ttk.Treeview`, double-click mở thư mục nguồn).
  - Mọi cập nhật UI chạy trên main thread qua `queue.Queue`; thoát sạch 3 tầng (`WM_DELETE_WINDOW` → dừng worker an toàn + lưu state → hủy toàn bộ `after` → `quit`/`destroy`/`sys.exit(0)`).
- **`Run_CopyFileToFolder.bat`** *(mới)*: Launcher thuần ASCII, 0 BOM, CRLF (`\r\n`), dò Python an toàn và tự động đóng cửa sổ CMD khi mã thoát là `0` hoặc `2`.

### 3. Kết Quả Kiểm Thử Thực Tế (Gate 2)
- `python -X utf8 -m py_compile copy_engine.py CopyFileToFolder.py`: **PASS** (0 lỗi).
- Kiểm tra byte `Run_CopyFileToFolder.bat`: `0 BOM`, thuần ASCII, `27 CRLF`, `0 LF-only`: **PASS**.
- Bộ 8 kiểm thử tự động trong thư mục sandbox tạm (đã dọn sạch sandbox sau test): **PASS 8/8**:
  1. Dry-run & bộ lọc file rác (`~$*`, `*.tmp`, `Thumbs.db`).
  2. Tương thích ngược `copy_state.json` & `copy_log.txt` định dạng cũ.
  3. Copy file Unicode tiếng Việt & kiểm thử tắt bộ lọc rác.
  4. Windows Long Path dài **482 ký tự** (`\\?\...`).
  5. Dừng giữa chừng (`stop_event.set()`): 0 file `.copytmp_*` sót lại, checkpoint state lưu chính xác số file đã hoàn thành.
  6. Chế độ `FORCE_ALL` bị dừng giữa chừng bảo toàn nguyên vẹn state của các file cũ chưa copy tới.
  7. Chạy lại riêng danh sách lỗi (`only_rel_paths`).
  8. Đọc thử **read-only** `D:\BVHTSX\copy_state.json`: nạp thành công **19,889 entries**.
- Kiểm thử chạy thật `cmd.exe /c Run_CopyFileToFolder.bat` từ `C:\Windows\Temp` và đóng cửa sổ bằng `WM_CLOSE`: mở GUI thành công, thoát sạch trong `1.89s` với `EXIT_CODE=0`, `STDERR=''`.
