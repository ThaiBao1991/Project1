# ProjectLog — PDF encrypt (PDF Password Tool)

## 2026-12-15 — Hợp nhất & Nâng cấp ứng dụng Khóa/Mở khóa PDF đa thư mục (`PDFPasswordTool.py`)

### Bối cảnh & Rà soát trước khi làm
- Trong Project 1 có sẵn:
  - `Python Project\MyApp\PDF encrypt\Version1.py` & `Version2.py`: dùng `PyPDF2` bản cũ (chưa cài trên Python 3.10.10), mật khẩu hardcode, không đệ quy thư mục con, xuất `.bkt` / `.ktb`.
  - `MyCode\CreatePassPdf\CreatePassPdf.py` & `CreatePassPdfver2.py`: dùng `PyPDF2`, có `os.walk` đệ quy nhưng gọi `root.update()` trong worker thread, mặc định `Output Folder` về `~`, chưa có chế độ In-place, chưa hỗ trợ `.ktb`/`.bkt`.
  - `Python Project\MyApp\StudyVocabulary\uncopypdf.py`: gỡ hạn chế copy/in bằng `pikepdf`.
- Thư mục mục tiêu `C:\Users\12953 Bao\Desktop\Intrm` có 1.675 file trong 18 thư mục con, gồm 166 file `.pdf` đều đang khóa mật khẩu (`needs_pass: 1`).

### Thay đổi đã thực hiện
- **Tạo mới `PDFPasswordTool.py`**:
  - Dùng `PyMuPDF (pymupdf)` hỗ trợ RC4, AES-128, AES-256 và giữ nguyên bookmarks/links/metadata; tích hợp `python_auto_install` ở đầu file.
  - Hợp nhất 4 chức năng: **Mở khóa Folder** (đệ quy thư mục con), **Khóa Folder** (đệ quy), **Mở khóa 1 File**, **Khóa 1 File**.
  - Hỗ trợ cả `.pdf`, `.ktb`, `.bkt` và gỡ khóa quyền copy/in (owner-only password, phát hiện qua `/Encrypt` dict bằng `_has_pdf_encryption`).
  - Hỗ trợ 2 chế độ lưu cho Folder: **Ghi đè trực tiếp tại chỗ (In-place)** (ghi ra `.tmp`, kiểm chứng lại bằng PyMuPDF rồi `os.replace`) và **Xuất sang thư mục mới** (mặc định `<FolderMe>_unlocked` / `<FolderMe>_protected`, chặn trùng/lồng thư mục nguồn).
  - Giao diện CustomTkinter Dark Mode + bảng `ttk.Treeview` quét trước toàn bộ PDF và mở nhanh bằng double-click; giao tiếp luồng nền an toàn qua `queue.Queue` + `after()`; nút Dừng, lưu `settings.json` (không lưu mật khẩu).
- **Tạo mới `Run_PDF_Tool.bat`** (chuẩn CRLF, tự dò Python, tự đóng CMD khi thoát sạch mã 0/2) và **`requirements.txt`**.
- Giữ nguyên `Version1.py`, `Version2.py` và các file bên `MyCode\CreatePassPdf\` không chỉnh sửa.

### Kết quả kiểm thử đã chạy
- `python -m py_compile PDFPasswordTool.py`: **Pass** (Exit 0).
- Chạy test tự động trên thư mục tạm có cây thư mục con tiếng Việt, file `.pdf`, `.ktb`, `.bkt`, file khóa quyền copy/in (`owner_pw` + `PDF_PERM_PRINT`), file phụ `.txt`, bookmarks, mật khẩu sai, thư mục rỗng, chặn thư mục đích lồng nguồn, cả chế độ **In-place** và **Xuất thư mục mới**, khởi tạo và đóng GUI: **Pass** (`ALL_ENGINE_AND_GUI_TESTS_PASSED`).
- Chạy thật `cmd.exe /c Run_PDF_Tool.bat`: cửa sổ `PDF Password Tool — Khóa & Mở khóa PDF Đa Thư Mục` mở lên, gửi `CloseMainWindow` -> Python và CMD thoát sạch với `ExitCode=0`: **Pass**.
- Dọn sạch thư mục test tạm và `settings.json` sinh ra trong lúc test.

### Ghi chú tồn đọng
- Chưa chạy mở khóa trực tiếp trên dữ liệu thật tại `C:\Users\12953 Bao\Desktop\Intrm` (do chưa nhập mật khẩu của người dùng); người dùng chỉ cần mở app, chọn Folder mẹ `C:\Users\12953 Bao\Desktop\Intrm`, nhập mật khẩu và bấm **Mở khóa toàn bộ PDF**.
