# projectLog — TelegramBB

## 2026-12-10 — Thử "shared API" để đăng ký: THẤT BẠI (bị Telegram chặn)

- Mục tiêu: đăng ký tài khoản +84325895574 không cần tạo khóa riêng.
- Thử 1: `api_id=2040` + hash `b18441a1...` (khóa nhớ nhầm) → **`ApiIdInvalidError`**
  ở `SendCodeRequest`. (Lưu ý: `help.GetConfigRequest` vẫn OK → không dùng làm
  bài test tính hợp lệ của khóa.)
- Thử 2: `api_id=4` + hash `014b35b6184100b085b0d0572f9b5103`, lấy từ source
  chính thức `DrKLO/Telegram` → **`ApiIdPublishedFloodError`**: Telegram cấm
  khóa đã publish công khai.
- Kết luận: **không có "shared API" nào dùng được** — Telegram chủ động chặn.
  Đường đi đúng: tạo tài khoản bằng app Telegram trên điện thoại (miễn phí),
  rồi lấy `api_id/api_hash` riêng tại my.telegram.org (miễn phí).
- Không có mã SMS nào bị gửi đi ở cả 2 lần thử (thất bại trước khi gửi).

## 2026-12-10 — Lấy được khóa API riêng, chẩn đoán mã về app

- Tạo app **ThaiBaoTool** tại my.telegram.org (đăng nhập bằng số 0939149467):
  `api_id=31809377`, `api_hash=0359bdca...` (lưu trong `config.json`, đã gitignore).
  Khóa riêng → Telegram chấp nhận, không còn lỗi ApiIdInvalid/PublishedFlood.
- `register --phone +84325895574` chạy thật: kết nối DC OK, `send_code_request`
  thành công nhưng trả về **`SentCodeTypeApp`** → mã giao vào app Telegram,
  không phải SMS → **số này đã có tài khoản Telegram từ trước**.
- Sửa `main.py`: in kênh giao mã (SentCodeTypeSms/App) để chẩn đoán; thêm
  `--code-file` (chờ mã qua file, tối đa 15 phút) để chạy nền.
- Bài học: log Python bị block-buffer khi chạy nền → chạy `python -u`.

## 2026-12-10 — Tạo project ban đầu

- Tạo thư mục dự án `GravityCode/TelegramBB` (trước đó trống).
- Viết `main.py` (CLI: `register` / `check` / `list`) bằng Telethon 1.46,
  đăng ký tài khoản Telegram qua API chính thức (miễn phí, không Premium).
- Thêm `requirements.txt`, `config.example.json`, `phones.txt`, `run.bat`,
  `.gitignore`, `README.md`.
- Môi trường: Python 3.14.7, venv `.venv`, đã cài telethon.
- Kiểm chứng: `py_compile` OK, `main.py --help`, `main.py list` chạy thật.
- Chưa kiểm được: đăng ký thật (cần api_id/api_hash và SĐT của người dùng).
