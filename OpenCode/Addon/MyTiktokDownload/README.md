# 🎵 TikTok Download Manager & Standalone Addon (v1.13.5)

Hệ thống tải & lưu trữ kho video TikTok (Favorites, Likes, Following) **độc lập 100% không phụ thuộc máy chủ bên ngoài**, kết hợp **3 tầng tự cứu video tự động** (Addon Standalone → Python `yt-dlp` chạy ngầm → Quản lý lỗi cuối) và **Web Viewer PWA** xem trên điện thoại.

---

## 📂 Cấu trúc Thư mục

```text
MyTiktokDownload/
├── sync_and_download.bat          # 🚀 Click chạy duy nhất (Mở GUI Desktop; thêm --cli để mở menu dòng lệnh)
├── README.md                      # 📖 Tài liệu hướng dẫn tổng quan
├── ProjectLog.md                  # 📋 Nhật ký kỹ thuật dự án
├── requirements.txt               # 📦 Các thư viện Python cần thiết
│
├── addon/                         # 🧩 TIỆN ÍCH TRÌNH DUYỆT (CHROME / EDGE / BRAVE)
│   ├── myfaveTTT-custom/          # 👉 THƯ MỤC DUY NHẤT ĐỂ "LOAD UNPACKED" TRÊN TRÌNH DUYỆT
│   ├── src_patch/                 # Nguồn nền 1.12.84 nội bộ + bản vá cứu hộ `ttt_patch.js`
│   └── INSTALL.md                 # Hướng dẫn cài đặt tiện ích chi tiết
│
├── src/                           # 🐍 LÕI PYTHON & CẦU NỐI TỰ ĐỘNG
│   ├── app_launcher.py            # Điểm vào thống nhất (ưu tiên mở GUI, fallback CLI)
│   ├── gui_manager.py             # Giao diện Desktop CustomTkinter + Auto-Bridge :5689
│   ├── main.py                    # Công cụ dòng lệnh (CLI)
│   ├── downloader.py              # Bộ tải đa chiến lược (Web + Mobile App API + kiểm định MP4)
│   ├── ext_sync.py                # Đồng bộ 2 chiều cơ sở dữ liệu Extension (`db_*.js`)
│   ├── bridge_server.py           # Local HTTP Bridge `127.0.0.1:5689` (Zero-Werkzeug, PNA)
│   ├── native_host.py             # Chrome Native Messaging Host chạy ngầm (0 MB RAM khi nghỉ)
│   ├── viewer_sync.py             # Tổng hợp `data.json` & deploy Web Viewer lên GitHub Pages
│   └── secret_vault.py            # Mã hóa DPAPI bảo vệ GitHub Token cục bộ
│
├── tools/                         # 🔧 CÔNG CỤ BUILD, PHỤC HỒI & KIỂM CHỨNG E2E
│   ├── build_addon.py             # Build lại `addon/myfaveTTT-custom` & tự đăng ký Native Host
│   ├── register_native_host.py    # Đăng ký Chrome/Edge/Brave Native Messaging vào HKCU
│   ├── repair_audio_only_videos.py# Quét xóa MP4 thiếu hình & tải bù lại bản đủ hình + nhạc HD
│   └── verify_addon_e2e.py        # Kiểm chứng E2E trình duyệt Edge thật (`https://www.tiktok.com`)
│
└── webapp/                        # 🌐 WEB VIEWER TĨNH (PWA tra cứu kho video trên điện thoại)
```

---

## 🚀 Hướng dẫn Sử dụng Nhanh

### 1. Cài đặt Addon trên Trình duyệt (Chạy độc lập hoặc kèm Python)
1. Mở `chrome://extensions/` → Bật **Developer mode**.
2. Chọn **Load unpacked** → Trỏ vào thư mục `addon/myfaveTTT-custom`.
3. Mở `https://www.tiktok.com/`, chọn thư mục lưu trữ (vd: `D:\dlvideott`) và bấm tải Favorites / Likes.
   - **Tầng 1 (Độc lập 100%)**: Addon tự tải trực tiếp và tự cứu video thiếu link qua Webpage Rehydration + Mobile App API ngay trong trình duyệt (kể cả trên máy không cài Python).
   - **Tầng 2 (Python chạy ngầm)**: Nếu gặp video bị khóa gắt trên Web, Chrome tự gọi ngầm `src/native_host.py` tải bằng `yt-dlp` vào đúng thư mục và cập nhật tức thì lên Sidebar.
   - **Tầng 3**: Chỉ xuất vào `failed_videos.json` khi cả Addon lẫn Python đều không thể tải (video đã bị xóa / riêng tư thật sự).
   - **🧹 Dọn Favorites / Likes & Chạy Ngầm Không Đóng Băng Tab (`v1.13.5`)**: Bấm nút **`🧹 Dọn Favorites / Likes trên TikTok`** ngay dưới 3 nút tải trên Sidebar để gỡ lưu/gỡ tim hàng loạt một mạch **không giới hạn số bài** qua `XMLHttpRequest` có ký gốc của TikTok. Tích hợp **Adaptive Anti-Rate-Limit** (tự đếm ngược chờ nguội & tự thử lại khi gặp mã `2150`/`2210`/`429`, không bỏ sót bài) và **4-Layer Background Keep-Alive** (`SW_SLEEP` + `autoDiscardable: false` + `WebLock` + `WebRTC Loopback`) giúp chuyển sang tab khác hoặc thu nhỏ trình duyệt vẫn tự chạy xuyên suốt cho cả Tải Video lẫn Dọn Favorites/Likes.

### 2. Chạy Trình Quản Lý Desktop (GUI) / Dòng Lệnh (CLI)
```powershell
# Mở giao diện đồ họa Desktop (CustomTkinter):
.\sync_and_download.bat

# Mở chế độ dòng lệnh (CLI menu):
.\sync_and_download.bat --cli

# Build lại Addon & cập nhật đăng ký Native Host:
python -B -X utf8 tools/build_addon.py
```
