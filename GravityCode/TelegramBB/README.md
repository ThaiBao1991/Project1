# TelegramBB

Công cụ **miễn phí 100%** đăng ký & kiểm tra tài khoản Telegram trên máy tính,
dùng thư viện [Telethon](https://github.com/LonamiWebs/Telethon) với API chính
thức của Telegram. **Không cần Telegram Premium, không cần trả tiền cho skill
hay repo GitHub nào.**

> ⚠️ Chỉ dùng số điện thoại **của bạn** (mỗi số 1 tài khoản). Không dùng công
> cụ này để tạo hàng loạt tài khoản ảo — vi phạm Điều khoản Telegram.

## 1. Lấy API miễn phí (1 lần duy nhất)

1. Đăng nhập Telegram tại <https://my.telegram.org>.
2. Vào **API development tools**.
3. Đặt tên app (tên gì cũng được) → nhận **api_id** (số) và **api_hash** (chuỗi).

## 2. Cài đặt

```bat
cd TelegramBB
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy config.example.json config.json
```

Mở `config.json`, điền `api_id` và `api_hash` vừa lấy. `first_name` /
`last_name` để trống nếu muốn hỏi từng lần khi đăng ký.

## 3. Dùng

**Đăng ký một số:**

```bat
python main.py register --phone +84901234567
```

**Đăng ký nhiều số:** thêm SĐT vào `phones.txt` (mỗi dòng 1 số, dòng `#` là
chú thích), rồi:

```bat
python main.py register
```

Chương trình sẽ gửi mã SMS → bạn nhập mã → tài khoản được tạo và lưu vào
`sessions/<số>.session`.

**Kiểm tra session còn sống không:**

```bat
python main.py check
```

**Liệt kê session:**

```bat
python main.py list
```

Có thể dùng `run.bat` thay cho `python main.py` (tự bật UTF-8, tự dùng `.venv`):

```bat
run.bat register --phone +84901234567
```

## 4. Cấu trúc

```
TelegramBB/
├── main.py               # CLI: register / check / list
├── config.json           # api_id, api_hash, tên (bạn tự tạo, không commit)
├── config.example.json   # mẫu config
├── phones.txt            # danh sách SĐT cần đăng ký
├── requirements.txt      # telethon
├── run.bat               # chạy nhanh (UTF-8 + venv)
├── sessions/             # file .session của từng tài khoản (không commit)
└── README.md
```

## 5. Xử lý sự cố

| Vấn đề | Cách xử lý |
|---|---|
| `Chưa cài telethon` | `.venv\Scripts\python -m pip install -r requirements.txt` |
| Không nhận mã SMS | Kiểm tra số có đúng định dạng `+84...`; thử lại sau vài phút |
| `FloodWait ... seconds` | Telegram chặn tạm thời — chờ đúng số giây rồi chạy lại |
| Tài khoản bật 2FA | Chương trình sẽ tự hỏi mật khẩu 2FA |
| Session hết hạn | Xóa file `.session` tương ứng rồi `register` lại |

## 6. Bảo mật

- `config.json` và `sessions/` nằm trong `.gitignore` — **không commit**.
- File `.session` = quyền truy cập tài khoản. Không gửi/chia sẻ cho ai.
