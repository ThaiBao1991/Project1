# Custom TikTok Downloader (v1.13.5 — Standalone, Unstoppable Background & Adaptive Bulk Cleanup)

Bản mở rộng độc lập 100% (không phụ thuộc máy chủ ngoài, chạy song song không xung đột với tiện ích gốc trên Chrome Web Store), tích hợp cơ chế cứu hộ 3 tầng tự động.

---

## 1. Cài đặt Tiện ích trên Chrome / Edge / Brave

1. Mở `chrome://extensions/` (hoặc `edge://extensions/`).
2. Nếu trước đây có cài các bản `unpacked` cũ bị trùng lặp, bấm **Remove (Xóa)** các bản cũ đó.
3. Bật **Developer mode** (Chế độ dành cho nhà phát triển) ở góc trên bên phải.
4. Bấm **Load unpacked** → Chọn đúng thư mục duy nhất:
   `addon/myfaveTTT-custom`
5. Mở hoặc nhấn **F5** trên tab `https://www.tiktok.com/` → Thanh điều khiển sẽ xuất hiện bên mép phải màn hình.

---

## 2. Cơ chế Tải & Cứu hộ Tự động 3 Tầng

- **Tầng 1 — Addon Tự Tải & Tự Cứu Độc Lập (0 phụ thuộc ngoài, không cần cài Python)**:
  - Xử lý đồng bộ MP4 trực tiếp trong RAM (`0ms`, không qua `resync.myfavett.com`).
  - Nếu TikTok ẩn link MP4 hoặc chặn CORS/403, Service Worker tự động lấy lại link qua trang video (`__UNIVERSAL_DATA_FOR_REHYDRATION__`) và TikTok Mobile App API (`tiktokv.com`) để lưu thẳng vào thư mục của bạn.
- **Tầng 2 — Tự Động Gọi Ngầm Python `yt-dlp` (Khi Tầng 1 bó tay)**:
  - Nếu máy đã chạy `python tools/build_addon.py` hoặc mở `sync_and_download.bat` 1 lần, Native Host (`com.mytiktok.downloader`) được đăng ký tự động vào `HKCU`.
  - Khi gặp video khó (18+ khóa Web, giỏ hàng...), Chrome tự bật ngầm Python tải thẳng vào đúng thư mục lưu trữ (`D:\dlvideott` / `D:\dltiktok`) và đồng bộ tức thì lên giao diện Addon mà không cần mở sẵn phần mềm.
  - Nếu mang sang máy khác **không cài Python**, Addon tự bỏ qua êm ái trong `<100ms` và hoạt động thuần độc lập bằng Tầng 1.
- **Tầng 3 — Danh sách Lỗi Cuối (`failed_videos.json`)**:
  - Chỉ những video bất khả kháng (đã bị xóa hoặc khóa riêng tư thật sự trên cả Addon lẫn Python) mới được ghi lại vào danh sách lỗi cuối.
- **🧹 Dọn Favorites / Likes trên Nick TikTok (Adaptive Anti-Rate-Limit & 4-Layer Background Keep-Alive)**:
  - Nút mở nhanh nằm ngay dưới 3 nút tải trên Sidebar phải (hoặc từ hộp thoại Badge góc dưới).
  - Hỗ trợ gỡ lưu / gỡ tim một mạch **không giới hạn số bài** qua `XMLHttpRequest` có ký gốc của TikTok (mặc định dọn trắng 100%, kèm tùy chọn lọc chỉ gỡ bài đã tải trong DB máy tính, giữ nguyên 100% kho dữ liệu trên ổ cứng).
  - **Tự vượt lỗi quá tốc độ (`2150` / `2210` / `HTTP 429`)**: Tự động đếm ngược chờ nguội tăng dần (`90s → 3p → 6p → 10p`), tự giãn nhịp `+25%` và tự thử lại đúng bài vừa vướng mà không bỏ sót bài nào.
  - **Chạy ngầm không đóng băng tab (cho cả Tải Video lẫn Dọn Favorites/Likes)**: Tích hợp bộ ngủ qua MV3 Service Worker (`SW_SLEEP`), khóa `autoDiscardable: false`, `WebLock` và `RTCPeerConnection` nội bộ giúp chuyển sang tab khác hoặc thu nhỏ trình duyệt vẫn chạy liên tục không bị dừng.

---

## 3. Build lại Tiện ích khi chỉnh sửa mã nguồn

```powershell
python -B -X utf8 tools/build_addon.py
# Hoặc tạo thêm gói nén .zip:
python -B -X utf8 tools/build_addon.py --zip
```
