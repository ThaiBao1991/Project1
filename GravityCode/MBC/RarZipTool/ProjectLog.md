# ProjectLog — RarZipTool

## 2026-12-18 — Khởi tạo dự án & Phân tích nguyên nhân giải nén chậm

### 1. Phân tích nguyên nhân `D:\MFA_IOT_DASHBOARD-main.zip` giải nén rất lâu trên Windows
- **Kích thước & cấu trúc**: 117.76 MB nén (123,479,409 bytes) → 182.57 MB giải nén, gồm **4.986 entries** (**4.518 file** + **468 thư mục**).
- **Nghẽn IOPS file siêu nhỏ**: **3.448 file < 4 KB (76.3%)**, **4.269 file < 64 KB (94.5%)** (riêng `.svg` là 2.884 file). Tốc độ bị nghẽn bởi thao tác tạo/đóng handle & metadata NTFS chứ không phải băng thông đọc/ghi.
- **Nhân bản Mark-of-the-Web (`:Zone.Identifier`)**: File gốc có Alternate Data Stream `Zone.Identifier` (304 bytes). Windows Explorer ("Extract All" / `zipfldr.dll`) tự động nhân bản `:Zone.Identifier` sang từng file trong 4.518 file giải nén ra, tăng gấp đôi thao tác metadata NTFS và kích hoạt **Trend Micro** quét đồng bộ từng file script/web (`.svg`, `.js`, `.py`, `.html`, `.ts`).
- **Đơn luồng & Shell overhead**: `zipfldr.dll` giải nén tuần tự 1 luồng và cập nhật UI Shell liên tục.

### 2. Kiến trúc & File đã tạo
- `archive_engine.py`:
  - `analyze_archive`: Chẩn đoán nhanh header (số file, % < 4 KB, `Zone.Identifier`, độ dài đường dẫn tối đa, Smart Root, gợi ý engine).
  - `FastZipParallelEngine`: Tạo trước toàn bộ cây thư mục 1 lượt, giải nén song song đa luồng (`ThreadPoolExecutor`), ghi thẳng không nhân bản `:Zone.Identifier`, hỗ trợ Long Path `\\?\`, chống Zip-Slip, tùy chọn bỏ ghi `mtime`.
  - Hỗ trợ đa định dạng: `.zip`/`.jar`/`.whl`/`.apk` (kể cả AES-256 qua `pyzipper`), `.rar`/`.iso`/`.cab` qua Windows `bsdtar 3.8.9` (`tar.exe`), `.7z` qua `tar.exe` / `py7zr` / `7z.exe`, `.tar`/`.tar.gz`/`.tgz`/`.tar.bz2`/`.tar.xz`/`.tar.zst` qua Python `tarfile` + `backports.zstd` (tránh lỗi `bsdtar` crash `0xC0000005` / bỏ qua entry khi đường dẫn có dấu tiếng Việt UTF-8), và stream `.gz`/`.bz2`/`.xz`.
  - Hỗ trợ nén nhanh sang `.zip`, `.tar.zst`, `.tar.gz`, `.7z`.
- `app_ui.py`: Giao diện Dark Mode `CustomTkinter`, kéo & thả (`tkinterdnd2`), bảng hàng đợi & xem trước dùng `ttk.Treeview` C-engine + lọc tức thì 60fps, bảng chẩn đoán + nút gỡ `Zone.Identifier`, tạm dừng/hủy, lưu `settings.json`.
- `main.py`: Tự kiểm tra & cài thư viện thiếu (`customtkinter`, optional `pyzipper`, `py7zr`, `tkinterdnd2`), nhận đối số file khi kéo thả vào `.bat`, thoát sạch tiến trình.
- `Run_RarZipTool.bat`: Launcher CRLF (`\r\n`) tự đóng CMD khi thoát sạch (`0` / `2`).

### 3. Kết quả kiểm chứng thực tế (2026-12-18)
- `python -m py_compile main.py archive_engine.py app_ui.py`: **PASS** (exit 0).
- Benchmark trên `D:\MFA_IOT_DASHBOARD-main.zip` (4.518 file, 182.57 MB, Trend Micro đang bật):
  - `FastZipParallelEngine (threads=8)`: **8.534 giây** (**529.4 files/s**), đủ 4.518/4.518 file trên đĩa, 0 lỗi, 0 `:Zone.Identifier` trên các file kiểm tra mẫu.
  - `NativeTarEngine (tar.exe)`: **26.110 giây** (**173.0 files/s**), đủ 4.518/4.518 file trên đĩa, 0 lỗi.
- Multi-format & bảo mật:
  - ZIP tiếng Việt UTF-8 + chế độ `Skip`/`Overwrite`/`Rename` + giải nén chọn lọc: **PASS**.
  - ZIP mã hóa AES-256 (`pyzipper`): **PASS**.
  - `.7z` nén & giải nén (cả `tar.exe` và `py7zr`): **PASS**.
  - `.tar.gz` & `.tar.zst` nén & giải nén với tên file tiếng Việt: **PASS**.
  - `.gz` stream đơn: **PASS**.
  - Chặn Zip-Slip (`../../escaped_evil.txt`): **PASS**.
  - Lưu/đọc `settings.json` & kiểm tra CRLF cho `Run_RarZipTool.bat`: **PASS**.

### 4. Phần chưa tự kiểm chứng (cần user kiểm tra trực tiếp)
- Hiển thị giao diện GUI thực tế, thao tác kéo-thả chuột từ Windows Explorer vào cửa sổ app, và chạy trực tiếp `Run_RarZipTool.bat` (không mở GUI tương tác trong phiên kiểm thử tự động).
- Giải nén file `.rar` thực tế và `.rar` có mật khẩu (trên máy hiện chưa cài `WinRAR`/`UnRAR.exe`/`7z.exe`; nếu gặp `.rar` có mật khẩu cần trỏ tới `UnRAR.exe` hoặc `7z.exe` trong mục **Cài đặt Tool ngoài**).
