# 📋 ProjectLog - TikTok Downloader (yt-dlp Edition)

> **Đọc file này TRƯỚC** khi làm việc mỗi phiên.
> **Thư mục project:** `C:\Users\games\Desktop\Project\Python\Python MyWork\Project1\OpenCode\Addon\MyTiktokDownload\`

---

## 🗓️ Lịch sử cập nhật

| Ngày | Nội dung |
|------|----------|
| 2026-10-11 | Khởi tạo project từ myfaveTT extension & myfaveTT_viewer |
| 2026-10-11 | Tạo downloader.py (core: TikTokDownloader, VideoIndex, VideoInfo) |
| 2026-10-11 | Tạo main.py (CLI modes: download/view/export/cookies/settings/stats/full-sync) |
| 2026-10-11 | Tạo sync_and_download.bat/.py (menu tương tác) |
| 2026-10-11 | Tạo README.md, ProjectLog.md, requirements.txt |
| 2026-10-12 | Cập nhật ttt_patch.js: Lưu bền vững queue lỗi (localStorage + failed_videos.json), chế độ Auto-Skip/Stop-on-Error, UI quản lý lỗi |
| 2026-10-12 | Cập nhật ext_sync.py: Khắc phục schema chuẩn myfaveTT (mảng downloaded), ghi media đúng cấu trúc data/Favorites, data/Likes |
| 2026-10-12 | Thêm mode download-failed vào main.py + sync_and_download: tải video lỗi bằng Python, đồng bộ DB Extension và tự động XÓA video đã tải khỏi failed list |
| 2026-10-12 | Rebuild custom extension: custom_extension/unpacked, custom_extension/myfaveTTT-custom, myfaveTTT-custom.zip |
| 2026-10-12 | Sửa lỗi UI loading treo navbar: bỏ hardcode extension ID, chuyển targetOrigin sang '*' trong r.js và index JS bundle, dynamic getURL |
| 2026-10-12 | Phân tách độc lập hoàn toàn với bản Chrome Store: Đổi tên thành "Custom TikTok Downloader", đặt layout sang mép phải (right: 0), đổi logo navbar thành "TikTok CUSTOM", xóa trường key để chạy song song 2 extension không đụng hàng |
| 2026-10-12 | Sửa triệt để lỗi spinner 2 chấm xanh đỏ: Gỡ bỏ kiểm tra Stripe/Firebase (n.stripe), chuyển sang window.addEventListener('message') trong s.js và r.js để không bị bản gốc ghi đè listener trên tab TikTok |
| 2026-10-12 | Sửa triệt để lỗi click nút Favorites/Likes bị biến mất giao diện (đen xì/unmount): Cung cấp đầy đủ cấu trúc initialState Pro cho userDoc (behavior, unlocks, referrals, preferences, stripe) giúp màn hình "Choose folder" và selector XI render an toàn tuyệt đối |
| 2026-10-12 | Bắt trọn video lỗi show link trực tiếp: Tự động gom mọi video unplayable/private vào Python queue (hiển thị clickable URL + nút Copy link), biến Mar695 thành auto-skip tiếp tục tải không ngắt luồng, Floating Badge luôn hiển thị nút Python Queue sẵn sàng cấu hình trước khi tải |
| 2026-10-12 | Thêm bộ lọc nghiêm ngặt chống gom nhầm video đã tải: Kiểm tra O.e.bookmarked.downloaded và O.e.likes.downloaded để tuyệt đối không đưa video đã có trong máy vào list lỗi Python; chỉ ghi nhận video thực sự bị lỗi tải |
| 2026-10-12 | Nâng cấp quản lý video TikTok Shop: Phân loại nhãn [🛍️ TIKTOK SHOP], hỗ trợ xóa từng video bằng nút [✕], thêm nút [🛍️ Xóa video Shop] để 1-click dọn sạch các video gắn giỏ hàng không cần tải, sửa sự kiện click Floating Badge mở modal 100% |
| 2026-10-12 | Tự động nhận diện video TikTok Shop qua metadata (anchors, hasCommerceModel, hashtag/caption): Gắn nhãn màu vàng [🛍️ TIKTOK SHOP - Giỏ hàng] và giải thích rõ video bị hạn chế trên Web (chỉ xem được trên App điện thoại), phân biệt rõ với video lỗi thật sự |
| 2026-10-12 | Sửa lỗi TypeError ratelimit yt-dlp ('>' not supported between float and str): Parse chuỗi rate_limit ("1M", "500K") thành số nguyên bytes/giây qua yt_dlp.utils.parse_bytes, giúp luồng tải fallback Python chạy mượt mà |
| 2026-10-12 | Nâng cấp GUI Desktop toàn diện (gui_manager.py với CustomTkinter): Giao diện Dark mode hiện đại, quản lý video lỗi, tải hàng loạt/thủ công, xuất dữ liệu sang máy khác, nút Dừng an toàn (Stop button) |
| 2026-10-12 | Hỗ trợ Graceful Stop (ngắt an toàn): Nút 'Dừng' trên GUI và bắt sự kiện KeyboardInterrupt (Ctrl+C) trên CLI giúp dừng tiến trình tải mà không làm mất trạng thái hay hỏng dữ liệu DB |
| 2026-10-12 | Cập nhật entry point sync_and_download.py / .bat: Tự động khởi chạy GUI trực quan, tự động fallback về menu CLI nếu chạy môi trường không có màn hình |
| 2026-10-12 | Thêm .gitignore chuẩn hóa: Chặn hoàn toàn file config, token, credentials, data.json và media mp4/zip bị commit lên GitHub |
| 2026-10-12 | Tạo module src/secret_vault.py: Mã hóa hai chiều GitHub Token qua Windows DPAPI / Vault, chống quét chuỗi ghp_ từ GitHub Secret Scanning/Push Protection |
| 2026-10-12 | Tích hợp tính năng Web Viewer PWA (từ myfaveTT_viewer) qua src/viewer_sync.py: Tổng hợp 6,500+ tác giả ra webapp/data.json và deploy lên GitHub Pages bằng in-memory auth (không lưu token vào git config) |
| 2026-10-12 | Nâng cấp gui_manager.py v1.1.0: Thêm Tab "Web Viewer (PWA)" cho phép cấu hình Repo, Token ẩn, 1-Click tạo data & deploy GitHub Pages, mở web trên điện thoại |
| 2026-11-03 | Sửa dứt điểm lỗi kẹt spinner (2 chấm xoay vòng đỏ/xanh) khi click "Download all my Favorites": Chuyển s.js & r.js sang window.addEventListener('message') chống bị TikTok ghi đè, bọc an toàn chống crash destructure e.data, hỗ trợ linh hoạt origin tiktok.com / www.tiktok.com, gán targetOrigin '*' khi relay và log debug [myfaveTTT] chi tiết |
| 2026-11-09 | Triệt để Auto-Skip khi gặp lỗi tải/fetch trên Extension: Vô hiệu hóa `k.se()` trong hàm `h()` để không tăng `k.p++` gây ngắt vòng lặp; thay `break;` bằng `continue;` khi dính `Mar695` trong `Or()`; mở rộng danh sách mã lỗi validation `__DL`; tự động ghi nhận video lỗi vào `failed_videos.json` (hàng đợi Python) và lập tức chuyển sang video tiếp theo mà không dừng hay treo tab |
| 2026-11-16 | Nâng cấp toàn diện Extension lên phiên bản 1.12.84 từ nguồn Chrome chính thức: Chạy song song không xung đột với bản Chrome Store (dock mép phải `right: 0`, cô lập kênh BroadcastChannel); áp dụng Fast Skip cắt giảm timeout mạng từ 15s/100s xuống 3s/5s; làm rõ cơ chế bỏ qua video (chỉ skip khi video đã có trong `db_bookmarked.js` và ổ đĩa); hỗ trợ đường dẫn thư mục tùy biến `D:\dltiktok` linh hoạt |
| 2026-11-16 | Hỗ trợ Cookie xác thực tài khoản tải video 18+ / nhạy cảm yêu cầu đăng nhập: Tự động tìm nạp `cookies.txt` (Netscape format) tại thư mục dự án và `D:\dlvideott`; khắc phục triệt để lỗi `[TikTok] This post may not be comfortable for some audiences. Log in for access`; bổ sung cấu hình Cookie trong `settings.json`, CLI và tab Cài đặt GUI |
| 2026-11-16 | Tích hợp tính năng 1-Click trích xuất & lưu Cookie trực tiếp trên Addon: Thêm quyền `cookies` vào manifest; background service worker `b.js` gọi `chrome.cookies.getAll` lấy trọn vẹn cả `HttpOnly` và `sessionid` ra chuẩn Netscape; `c.js` làm cầu nối relay; `ttt_patch.js` tự động dùng File System Access API ghi thẳng `cookies.txt` vào `D:\dlvideott\cookies.txt` và `data/.appdata/cookies.txt`, bổ sung nút `[🍪 Xuất Cookies.txt]` trên giao diện |
| 2026-12-05 | **Nâng cấp v1.13.0 — Standalone 0 Phụ Thuộc Ngoài + Cứu Hộ 3 Tầng Tự Động (Addon → Python → Xuất Lỗi Cuối)**: (1) Cắt đứt hoàn toàn phụ thuộc `resync.myfavett.com` (xử lý `is_resync_ready` & `please_resync_this_video` trực tiếp trong RAM `0ms`, xóa sổ 100% lỗi kẹt 120s `Shc782` & `Jsy087`/`ll88`), tiêm `ui/offline_guard.js` chặn toàn bộ telemetry Firebase/Stackdriver/Stripe; (2) **Tầng 1 (Độc lập 100% trong Addon, chạy tốt kể cả khi máy không cài Python)**: chỉnh timeout `10s/90s`, nới lỏng `U(e)`/`fr(e)` (loại `bytevc2`), bổ sung MV3 Service Worker `b.js` cứu tải xuyên CORS theo chunk `1.5MB` + `declarativeNetRequest` gắn `Referer`, tự bóc `__UNIVERSAL_DATA_FOR_REHYDRATION__`/`SIGI_STATE` và giả lập TikTok Mobile App API (`tiktokv.com/aweme/v1/multi/aweme/detail`); (3) **Tầng 2 (Tự động gọi ngầm Python khi Tầng 1 bó tay)**: cố định ID riêng `impoldciedfjkbgbcbmcffcjfcdmchlj` (song song an toàn với bản Store), tự đăng ký Chrome Native Messaging (`com.mytiktok.downloader` qua `src/native_host.py`, 0 MB RAM nền, tự bỏ qua êm trong `<100ms` nếu máy không có Python) + dự phòng Local HTTP Bridge `127.0.0.1:5689` (`src/bridge_server.py` Zero-Werkzeug PNA), tự dò thư mục đích qua `bridge_session.json`, đính kèm cookie tươi và cập nhật trực tiếp bộ nhớ sống `T.e` không xung đột `db_*.js`; (4) **Tầng 3**: Chỉ ghi vào `failed_videos.json` khi cả Addon lẫn Python đều thất bại; nâng cấp `src/gui_manager.py` v1.3.0 dùng `SimpleQueue` chống crash Tcl 9 / Python 3.14 |
| 2026-12-05 | **Tái cấu trúc toàn bộ thư mục dự án gọn sạch & tự chủ 100%**: Chia thành 4 phân khu rõ ràng (`addon/`, `src/`, `tools/`, `webapp/`) + 1 file chạy duy nhất `sync_and_download.bat`; đưa 8 file nền `1.12.84` vào `addon/src_patch/vendor_1.12.84/` để không còn phụ thuộc thư mục ngoài; hợp nhất bản build tiện ích về 1 thư mục duy nhất `addon/myfaveTTT-custom/`; đồng bộ đường dẫn `settings.json` giữa GUI và CLI; xóa bỏ 10 file/thư mục cũ dư thừa (`build_custom_extension.py`, `fix_extension_id.py`, `download_and_patch_ui.py`, `run.bat`, `extracted/`, `custom_extension/unpacked/`, DB rỗng trùng lặp) |
| 2026-12-05 | **Bản vá v1.13.1 — Xóa triệt để lỗi `FirebaseError @ a50` & 7 lỗi tiềm ẩn qua kiểm chứng E2E Microsoft Edge thật**: (1) Gỡ bỏ hoàn toàn gọi hàm đám mây `Zy.initUser` (`a50`), Firebase Auth `pD/uD`, Firestore `oV/sy/uy` (`uud12`, `nus45`, `exchange_rates_for_stripe`), Analytics `PB` và Stackdriver `Lw` trong `ui/assets/index-79bI6BnN.js`; chuyển `Ak(e)` + `dp(e)` sang cập nhật Redux local thuần JSON đồng bộ thẳng `user_doc_snapshot`; (2) Đóng gói trình xem offline `app-BoCWV0-O.js` (`323 KB`) vào `ui/assets/` kèm đường dẫn tương đối `./assets/app-BoCWV0-O.js` (triệt tiêu lỗi `Jsf340` khi chọn thư mục); (3) Bỏ `window.onmessage=a` bị trùng trong `r.js` (loại bỏ nhân `4x` bản tin handshake, về đúng `1x` `[0, 7, 4]`); (4) Đặt `Ge:!1,Ue:!1` và vá `Xjo996` (`continue`) trong `s.js`; (5) Giữ nguyên `payload.action` trong `b.js` cho lệnh `ping`; (6) Bổ sung `tools/verify_addon_e2e.py` chạy kiểm chứng tự động 7 bước trên trình duyệt Edge HTTPS `www.tiktok.com` |
| 2026-12-05 | **Nâng cấp v1.13.2 — Tải trọn vẹn Hình + Nhạc cho Video Giỏ Hàng (`isECVideo: 1`), Kiểm Định ISO BMFF `vide` & Khôi Phục `663/663` Video**: (1) Tích hợp bộ phân tích cây box ISO BMFF (`moov → trak → mdia → hdlr == 'vide'`) vào cả `src/downloader.py` (`mp4_has_video_track`, bắt buộc `vcodec!=none`) lẫn `addon/src_patch/ttt_patch.js` (`__tttIsValidMp4Buffer`), chặn tuyệt đối 100% file chỉ có nhạc nền AAC/M4A; (2) Bổ sung luồng giải mã HD cho video TikTok Shop (`isECVideo: 1` bị xóa `playAddr` trên Web) qua `tiktokv.com/aweme/v1/feed` (`aid=1233`) + Mobile-Signed HD Resolver (`hd=1`, cách ly cookie `credentials: 'omit'`) ở cả Service Worker `b.js` lẫn Python; (3) Đặt `allowUpgradeExistingMp4Quality: !1` (`false`) để **Skip cứng `0ms`** mọi ID đã có trong lịch sử `db_bookmarked.js` (`114.336+` mục), không tải lại video cũ đã dời file và cập nhật số thứ tự `nowAt` lên Sidebar khi tự cứu thay vì chữ `skip..`; (4) Tạo `tools/repair_audio_only_videos.py` (Pipelined 6 luồng CDN song song): xóa sạch `663/663` file `.mp4` chỉ có nhạc (`294.1 MB`), tải bù thành công **`663/663` (100%)** bản đủ hình H.264/HEVC + nhạc AAC + cứu nốt mục cũ trong `failed_videos.json` (`0` lỗi tồn đọng; toàn bộ `1.717/1.717` file MP4 trên `D:\dlvideott` đều đạt chuẩn có hình + tiếng) |
| 2026-12-05 | **Bản vá v1.13.4 — Sửa dứt điểm lỗi `<HTML><HEA...` & Mở Khóa Hủy Toàn Bộ Không Giới Hạn (XHR Signed Collect & Digg)**: (1) Khắc phục lỗi tường lửa Akamai CDN trả HTML và lớp chặn `Argus TLB` bằng cách chuyển `__tttApiUnmarkItem` sang **`XMLHttpRequest` (`xhr.send(null)`)** để kích hoạt tự động chữ ký gốc `X-Bogus` / `X-Gnarly` / `x-secsdk-csrf-token` của TikTok, truyền đúng `itemId` + `secUid` + `action=2` cho Favorites (`/api/item/collect/`) và `aweme_id` + `type=0` + `channel_id=3` cho Likes (`/api/commit/item/digg/`) — đã kiểm chứng thực tế `HTTP 200, status_code: 0` trên máy chủ TikTok thật; (2) Bỏ giới hạn mặc định 200 bài → đặt mặc định **`batchLimit: 0` (Tất cả — Không giới hạn số bài)** và mặc định **`Dọn trắng TẤT CẢ 100%`** (mở lên bấm chạy luôn một mạch; vẫn giữ tùy chọn lọc theo DB máy tính); (3) Mở rộng `c.js` hiển thị Sidebar ngay cả trên trang Hồ sơ `/@*` |
| 2026-12-05 | **Nâng cấp v1.13.5 — Chống Quá Tốc Độ Thích Ứng (`Adaptive Anti-Rate-Limit`) & Chạy Ngầm Không Đóng Băng Tab 4 Lớp (`4-Layer Background Keep-Alive`)**: (1) Bổ sung cơ chế chống đóng băng & chống bóp băng thông tab nền cho **cả Trình Tải Video (`s.js`) lẫn Trình Dọn Favorites/Likes (`ttt_patch.js`)**: chuyển bộ ngủ sang MV3 Service Worker `b.js` (`SW_SLEEP` + hủy tức thì `0ms` `SW_SLEEP_CANCEL` thay cho `window.setTimeout` bị Chrome/Edge phạt 60s/nhịp khi ẩn tab), giữ cổng bền vững `myfaveTTT_keepalive` tự bật `chrome.tabs.update(tabId, { autoDiscardable: false })`, giữ khóa `navigator.locks` và cặp `RTCPeerConnection` loopback nội bộ (`0` âm thanh, `0` icon loa, `0` mạng ngoài), tự giải phóng 100% khi kết thúc phiên; (2) Nâng cấp bộ máy hủy hàng loạt với 3 cấu hình nhịp tốc độ (mặc định **Chuẩn Thích Ứng `3.2–5.0s/bài` + nghỉ `35s` mỗi `70` bài**, kèm *Chậm Bền Bỉ Qua Đêm* & *Nhanh*), nhận diện chính xác mã giới hạn tần suất TikTok (`status_code: 2150` `VideoLikeFreq`, `2210` `VideoLikeFreq2`, `HTTP 429`/`503`) để **tự động đếm ngược chờ nguội bậc thang (`90s → 180s → 360s → 600s`), tự giãn nhịp `+25%` (`adaptiveFactor`) và tự thử lại đúng video vừa vướng mà không bỏ sót hay báo lỗi**; đồng thời ghi nhận các bài gốc đã bị xóa trên TikTok (`2054`, `2752`, `10201`) là đã dọn sạch (`GONE`); (3) Nâng cấp `tools/verify_addon_e2e.py` lên **9/9 chốt kiểm chứng thực tế trên Microsoft Edge** (bao gồm mở tab khác che khuất tab TikTok và vượt lỗi `2150` tự động 100%) |
| 2026-12-06 | **Nâng cấp v1.13.6 — Mở Khóa Kép `Kênh Riêng Tư + TikTok Shop` (`Authenticated Signed Mobile Feed`) cho cả Addon Độc Lập lẫn Python**: (1) Giải quyết triệt để dạng khóa kép (`isECVideo: 1` khiến Web xóa trắng `video.playAddr` chỉ còn MP3 + `author.privateAccount: true` khiến các API ẩn danh bị chặn) bằng giao thức ký Mobile đầy đủ (`SM3`, `SIMON-128/256`, `ProtoBuf`, `X-Ladon`, `X-Gorgon 8404/4404`, `X-Argus`, `TTEncrypt` đăng ký thiết bị `log16` + điều phối xoay vòng 5 thiết bị lưu trạng thái chờ nguội xuyên phiên, lọc sạch cookie phiên `AUTH_COOKIE_KEYS` tránh `TLB sys_err=26`); (2) Tích hợp song song 100% vào **MV3 Service Worker `b.js`** (thuần JS + WebCrypto `crypto.subtle` + `CompressionStream` + `declarativeNetRequest` rule `1002`, chạy độc lập không cần Python) và **Python `src/mobile_signer.py` + `src/downloader.py`** (kèm bản sao tạm `_ck.txt` bảo vệ `cookies.txt` gốc không bị `yt-dlp` ghi đè); (3) Bổ sung tiền kiểm tra nhanh trên Web (`0.5s`, tốn `0` hạn ngạch Mobile) để dừng sớm link đã xóa (`10204/10215/10217/10221`) hoặc video Giỏ hàng bị tắt tiếng bản quyền (`isECVideo && itemMute` -> gắn nhãn `[🔇🛍️ TẮT TIẾNG + SHOP]`), nâng cấp nút **`🔁 Thử cứu lại`** hiển thị tiến độ trực tiếp trên Addon; (4) Vượt **10/10 bài kiểm thử E2E Edge thật** (gồm đối chiếu chữ ký JS ↔ Python khớp 100% từng byte) và cứu thực tế **`51/62` video HD** (`119.47 MB`, 100% qua kiểm định ISO BMFF `'vide'` + ảnh bìa + đồng bộ `db_bookmarked.js`/`db_videos.js`; 11 mục còn lại được xác minh máy chủ TikTok ẩn luồng phát do tắt tiếng/bản quyền Giỏ hàng) |
| 2026-12-08 | **Bản vá v1.13.7 — Chặn Tuyệt Đối Báo Cáo Hủy Favorites "Ảo" (`tt-ticket-guard: 1104`) & Kiểm Chứng Xóa Thật Đối Chiếu Điện Thoại (`SW_LIST_COLLECTION`)**: (1) Phát hiện & xử lý tận gốc cơ chế từ chối ngầm `tt-ticket-guard-result: 1104` trên `/api/item/collect/` (máy chủ trả JSON `status_code: 0` giả nhưng không ghi vào DB khi khóa phiên `IndexedDB -> secure-store` bị lệch/cũ): chuyển `__tttApiUnmarkItem` sang chuẩn `window.fetch` (`POST`, `application/x-www-form-urlencoded`, `tt-csrf-token`, `from_page=video`) giống nút gốc TikTok Web và đọc trực tiếp header `tt-ticket-guard-result` trên từng gói tin; (2) Bổ sung action `SW_LIST_COLLECTION` vào Service Worker `b.js` (gọi Signed Mobile `aweme/v1/aweme/listcollection/` chuẩn `8404`) để vừa làm nguồn dự phòng lấy danh sách khi Web trả `HTTP 200` rỗng, vừa **đối chiếu trực tiếp với danh sách Favorites thật trên điện thoại** (`__tttVerifyRemovedOnServer`) ngay sau bài đầu tiên và định kỳ mỗi 16 bài — nếu bài vẫn còn trên server thì dừng ngay lập tức và hướng dẫn đăng xuất/đăng nhập lại 1 lần để cấp khóa `secure-store` mới, tuyệt đối không cộng đếm ảo; (3) Sửa lỗi tự khởi tạo `intl.z.ae()` (`secUid`), dùng chuẩn `count=16`, giữ `cursor='0'` khi xóa trắng trang đầu để không nhảy cóc bỏ sót nửa danh sách 6.000+ bài, và bảo toàn thông báo lỗi ở `finally`; (4) Mở rộng `tools/verify_addon_e2e.py` lên **12/12 bài kiểm thử E2E trên Microsoft Edge thật** (`[E2E 5C]` & `[E2E 5D]` kiểm chứng chặn mã `1104` và chặn mã `0` giả 100%) |
| 2026-12-08 | **Bản vá v1.13.8 — Kết Nối Bộ HTTP Client Gốc `fetch@tiktok/webapp-common` (`SecureSDK tt-ticket-guard` + `Cthulhu` + `SecSDK`) & Khắc Phục Toàn Diện Hủy Favorites / Likes**: (1) Bóc tách nguyên nhân gốc khiến `v1.13.7` gọi `window.fetch` trực tiếp vẫn bị máy chủ bỏ qua ngầm trên video `#11` (`7549011469715639570`): trên TikTok Web 2026, bộ ký `SecureSDK` (`tt-ticket-guard-public-key` + `tt-ticket-guard-client-data` từ `localStorage['security-sdk/s_sdk_crypt_sdk']`) và `CthulhuSDK` chỉ gắn header khi gọi qua singleton nội bộ `fetch@tiktok/webapp-common` (module `345146` `F.h.post`/`F.h.get`), còn gọi `window.fetch` thô bị thiếu toàn bộ `tt-ticket-guard-*` và nhân đôi `msToken` (`2` lần); (2) Bổ sung `__tttGetTikTokNativeHttp()` trong `addon/src_patch/ttt_patch.js` tự động dò runtime `__LOADABLE_LOADED_CHUNKS__` theo chữ ký hàm (không phụ thuộc cứng ID số), tiền kích hoạt đủ 3 SDK (`Qf`, `er`, `ZC` → `sec=true, cthulhu=true, zti=true`) ngay cả từ trang chủ `/`, đồng bộ giờ máy chủ qua `/passport/token/beat/web/` (`aid=1459`), giữ `isPageVisible=true` & `isFocus=true` khi chạy ẩn tab nền, bọc nhẹ `onJsonResponse` đọc `tt-ticket-guard-result` và xử lý trọn vẹn cả `Promise.reject(Response)` khi `HTTP >= 400` (`10201` bài đã xóa → `GONE`, `429/503` → tự chờ nguội) cho **cả Favorites (`/api/item/collect/`) lẫn Likes (`/api/commit/item/digg/`)**; (3) Chuyển cả `__tttFetchTikTokListPage` sang ưu tiên `nativeHttp.get(..., { needSign: true, cache: 'no-store' })`, nâng cấp `__tttVerifyRemovedOnServer` chống trễ đồng bộ read-replica 3 nhịp (`500ms → 1100ms → 2000ms`), và tối ưu con trỏ phân trang khi bật `🔒 Tùy chọn lọc DB` xuyên nhiều trang; (4) Vượt **14/14 bài kiểm thử E2E trên Microsoft Edge thật** (`tools/verify_addon_e2e.py`) + kiểm chứng trực tiếp bản build trên `https://www.tiktok.com/` thật |
| 2026-12-08 | **Bản vá v1.13.9 — Chẩn Đoán Chính Xác Khóa Ghi Ngầm Anti-Spam (`tt-ticket-guard=0`), Nút `🔍 Kiểm tra mở khóa (Thử 1 bài)` & Gia Cố Toàn Diện Luồng Hủy**: (1) Qua kiểm tra CDP trực tiếp trên phiên Chrome thật (`127.0.0.1:9222`, `@bnb.caca`), xác định `v1.13.8` ký chuẩn 100% (`HTTP 200`, `tt-ticket-guard-result: "0"`, `status_code: 0`, Likes ghi DB thật 100%), nhưng máy chủ TikTok đang áp dụng cơ chế tạm đóng băng ghi ngầm trên Web `/api/item/collect/` (kể cả bấm tay nút Bookmark gốc trên Web cũng trả mã `0` mà không ghi DB): bổ sung `__tttBuildUnverifiedDiagnosis` bảo toàn `tgCode` để phân biệt chính xác lỗi lệch khóa phiên (`tgCode !== '0'`, vd `1104` → đăng nhập lại) với trạng thái TikTok tạm đóng băng ghi ngầm (`tgCode === '0'` → hướng dẫn nghỉ `24–72h` không spam `collect` hoặc gỡ trên App điện thoại, trong khi Hủy Likes vẫn dùng bình thường), kèm nút 1-click **`🔍 Kiểm tra mở khóa (Thử 1 bài)`** (`#ttt-cl-probe`, tôn trọng bộ lọc DB, hủy sạch tức thì khi bấm dừng & tự lướt qua tối đa 3 link chết để thử đúng 1 bài sống + đối chiếu server); (2) Mở rộng hiển thị `#ttt-cl-status` đa dòng (`white-space: normal; word-break: break-word`) và tăng khung nhật ký `#ttt-cl-logs` gọn khít màn hình laptop không bao giờ bị cắt cụt thông báo; (3) Triệt tiêu hoàn toàn nguy cơ dương tính giả trong `__tttVerifyRemovedOnServer`, `__tttFetchTikTokListPage` (`__tttParseListJsonPayload`) & `fetchSignedMobileListCollection` (`b.js`) khi API danh sách trả lỗi HTTP `4xx`/`5xx`, JSON thiếu `status_code` (`{}`, `{"message":"error"}`), `rateLimited` (tự chờ nguội & đối chiếu lại kể cả từ mốc `#1` hay trang sâu) hoặc `captcha` (`{"type":"verify","code":10000}` / `bdturing-verify`), đồng thời hỗ trợ danh sách rỗng chuẩn protobuf (`statusCode=0, hasMore=false`) và xoay vòng `__poolCursor` + lưu chờ nguội giữa 5 thiết bị Mobile; (4) Sửa lỗi tự tạm dừng Captcha tại chỗ (`res.captcha` & `vCheck.captcha` giữ nguyên vị trí trang, không tự thoát phiên hay nhảy cóc trang khi bấm `▶️ Tiếp tục chạy`), khóa cô lập `nativeHttp.post` không rơi xuống `window.fetch` thô khi rớt mạng kèm cầu chì dừng bảo vệ sau `5` lỗi liên tiếp, bắt thụ động `tt-ticket-guard-result` & `bdturing-verify` trên mọi loại phản hồi (kể cả đối tượng `URL` và `HTTP 200` body rỗng phi JSON / `SyntaxError`), kiểm tra `j.is_digg === 0` khi `mode === 'likes'` kèm `aid: 1988`, tắt hẳn click mù DOM khi `nativeHttp` hoạt động, cập nhật đầy đủ mã TikTok 2026 (`10217`, `10241`, `10113`, `10114`, `-4`, `10102`, `56009`), sửa phát hiện khung Captcha `position: fixed` (`#zti-idv-modal-container`) khi `15s` timeout, siết nhịp đối chiếu máy chủ tại bài `1`, `5`, mỗi `10` bài, và đồng bộ phiên bản `1.13.9` cho cả `/api/bridge/health` lẫn `ping` trong `src/bridge_server.py`; (5) Vượt **20/20 bài kiểm thử E2E trên trình duyệt Microsoft Edge thật** (`tools/verify_addon_e2e.py`) |
| 2026-12-09 | **Nâng cấp v1.14.0 — Dựng Máy Ảo Sạch `TikTok_Clean_VN` trên LDPlayer 9 & Công Cụ Gỡ Toàn Bộ Favorites Qua App Điện Thoại Không Cần DB (`src/ldplayer_unfavorite.py` + `tools/setup_and_run_ld_unfavorite.py` + `run_emulator_unfavorite.bat`)**: (1) Khởi tạo & cấu hình máy ảo độc lập `TikTok_Clean_VN` (`vm_index=2`, `leidian2.config`) trên `D:\LDPlayer\LDPlayer9` với `root=0` (`basicSettings.rootMode=false`, `adbDebug=1`), dọc `1080x1920` (`420 dpi`), `4 CPU / 4096 MB RAM`, định danh Samsung Việt Nam `SM-S918B` (IMEI/ICCID chuẩn Luhn, SIM Viettel `MCC/MNC=45204`, `IMSI=45204...`, `ICCID=898404...`, `+8498...`, OUI MAC Samsung thật `F409D8...` khác `00:DB`), tọa độ GPS TP.HCM (`ldconsole locate`), nạp runtime `gsm.sim.operator.numeric=45204`, `gsm.sim.operator.iso-country=vn`, `gsm.operator.iso-country=vn`, `persist.sys.timezone=Asia/Ho_Chi_Minh`, tự phân giải cổng ADB động (`emulator-5558` đối chiếu `android_id`) và mở thẳng Google Play `market://details?id=com.ss.android.ugc.trill` — đồng thời khóa bảo vệ cứng đảm bảo `leidian0.config` & `leidian1.config` nguyên vẹn 100% từng byte SHA-256 và không đụng tới `D:\dlvideott`; (2) Xây dựng bộ máy gỡ toàn bộ Favorites không cần DB đọc ảnh chụp trực tiếp trên RAM (`adb exec-out screencap -p`, `0` file tạm trên `C:`), định vị động dải ruy-băng Bookmark khía chữ V trên cả bài Video chuẩn lẫn bài Chế độ Ảnh (`1080x1920`), kiểm định màu **Vàng (`#FACE15`/`#FFB800`)** trước khi chạm jitter tự nhiên và hậu kiểm chuyển sang **Trắng**, bỏ qua an toàn bài đã trắng/video không khả dụng (`0` chạm mù), phát hiện chạm đáy kể cả trên video động nhờ mặt nạ chữ trắng `@username`/caption IoU, tự làm mới lưới (`Back` → kéo làm mới → mở thẻ đầu) đến khi lưới trống `0` bài, tạm dừng bảo vệ khi gặp Captcha/Rate-limit, kèm 3 nhịp tốc độ (`adaptive` `5.5–8.5s/bài` + nghỉ `45s/50 bài`, `overnight` `8.0–12.0s/bài`, `fast` `3.5–5.5s/bài`) và chế độ **`🔍 Gỡ thử 1 bài`**; (3) Bổ sung giao diện Dark-Mode CustomTkinter an toàn Python 3.14 / Tcl 9.0 (`SimpleQueue`), launcher `run_emulator_unfavorite.bat`, nút mở nhanh trên `src/gui_manager.py`, kiểm chứng boot thực tế `TikTok_Clean_VN` (`emulator-5558`) và đạt **20/20 bài kiểm thử tự động (`--self-test`)** |
| 2026-12-10 | **Backup "bản 10.12.2026 ultra"** — tạo snapshot on-demand 62 file / 9,15 MB (trừ `__pycache__/` cache và `backups/` không tự nén chính nó) -> `backups/MyTiktokDownload-ban-10.12.2026-ultra.zip` (8,54 MB, nén 2,08 giây) + `backups/NOTE-ban-10.12.2026-ultra.txt`. Verify **PASS**: 63/63 entry, note chứa đúng chuỗi "bản 10.12.2026 ultra", 0 file `__pycache__`/`backups/` lọt vào, 0 file bắt buộc thiếu, `testzip()` đọc hết không lỗi CRC, dung lượng từng file khớp nguồn. |

---

## ✅ Trạng thái: HOÀN THÀNH KIẾN TRÚC 4 PHÂN KHU (`addon/`, `src/`, `tools/`, `webapp/`)

| Đường dẫn | Mô tả | Trạng thái |
|------|-------|-----------|
| `sync_and_download.bat` | Launcher 1-click ở gốc mở trình quản lý tải (GUI, hỗ trợ `--cli`) | ✅ Hoạt động |
| `run_emulator_unfavorite.bat` | Launcher 1-click mở công cụ Gỡ Favorites qua Giả lập sạch LDPlayer 9 | ✅ Hoạt động |
| `addon/myfaveTTT-custom/` | Thư mục duy nhất để Load Unpacked trên Chrome / Edge / Brave (v1.13.9 Standalone + Signed Mobile + Native SDK Cleanup) | ✅ Hoạt động |
| `addon/src_patch/` | Mã nguồn gốc `vendor_1.12.84/` (kèm UI + `app-BoCWV0-O.js`) + bản vá `ttt_patch.js` | ✅ Hoạt động |
| `tools/setup_and_run_ld_unfavorite.py` | GUI CustomTkinter (Tcl 9 safe) + CLI tạo/bật VM sạch `TikTok_Clean_VN` & gỡ toàn bộ Favorites không cần DB | ✅ Hoạt động |
| `tools/build_addon.py` | Công cụ build Addon v1.13.9 tự chủ 100% (hỗ trợ `--zip` & đăng ký Native Host) | ✅ Hoạt động |
| `tools/register_native_host.py` | Tự động đăng ký Native Host vào `HKCU` cho Chrome / Edge / Brave | ✅ Hoạt động |
| `tools/repair_audio_only_videos.py` | Quét xóa MP4 thiếu hình & tải bù bản đủ hình + nhạc (Pipelined 6 kênh) | ✅ Hoạt động |
| `tools/verify_addon_e2e.py` | Kiểm chứng E2E 20 bước trên trình duyệt Microsoft Edge thật (`https://www.tiktok.com`) | ✅ Hoạt động |
| `src/ldplayer_unfavorite.py` | Core điều phối LDPlayer 9 (`TikTok_Clean_VN`) & CV gỡ Favorites trên RAM (`screencap -p`, V-notch Bookmark) | ✅ Hoạt động |
| `src/app_launcher.py` | Điểm vào ứng dụng Python (ưu tiên GUI, fallback CLI) | ✅ Hoạt động |
| `src/gui_manager.py` | GUI Desktop (CustomTkinter v1.3.0): Auto-Bridge `:5689`, nút mở công cụ LDPlayer, `SimpleQueue` Tcl9-safe | ✅ Hoạt động |
| `src/native_host.py` | Chrome Native Messaging Host chạy ngầm theo yêu cầu (0 MB RAM nền) | ✅ Hoạt động |
| `src/bridge_server.py` | Local HTTP Bridge `127.0.0.1:5689` (`ThreadingHTTPServer` Zero-Werkzeug, PNA/CORS) | ✅ Hoạt động |
| `src/mobile_signer.py` | Bộ ký `Gorgon 8404/4404 + Argus + Ladon + TTEncrypt` & điều phối 5 thiết bị Signed Mobile Feed | ✅ Hoạt động |
| `src/downloader.py` | Tải video đa chiến lược (`yt-dlp` + Signed Mobile Feed + Shop HD + kiểm định ISO BMFF `vide`) | ✅ Hoạt động |
| `src/ext_sync.py` | Đồng bộ 2 chiều Python ↔ Extension (`db_*.js` Base64 + Gzip) | ✅ Hoạt động |
| `src/main.py` | Giao diện CLI đồng bộ chung `settings.json` ở gốc dự án | ✅ Hoạt động |
| `src/viewer_sync.py` | Tạo `data.json` & deploy Web Viewer lên GitHub Pages | ✅ Hoạt động |
| `src/secret_vault.py` | Bảo mật & mã hóa GitHub Token qua DPAPI / Vault | ✅ Hoạt động |
| `webapp/` | Mã nguồn tĩnh PWA Web App (HTML/CSS/JS) xem trên điện thoại | ✅ Hoạt động |

---

## 🗄️ Cấu trúc VideoIndex (SQLite)

```sql
CREATE TABLE videos (
    id TEXT PRIMARY KEY,           -- video_id từ TikTok
    url TEXT NOT NULL,             -- URL gốc
    title TEXT,                    -- Caption
    author TEXT,                   -- Display name
    author_id TEXT,                -- @username
    duration INTEGER,              -- Giây
    view_count INTEGER,
    like_count INTEGER,
    comment_count INTEGER,
    create_time INTEGER,           -- Unix timestamp
    thumbnail TEXT,                -- URL ảnh bìa
    download_url TEXT,             -- Direct video URL
    file_path TEXT,                -- Đường dẫn file local
    status TEXT DEFAULT 'pending', -- pending/downloading/completed/failed/skipped
    error TEXT DEFAULT '',
    file_size INTEGER DEFAULT 0,
    downloaded_at TEXT,            -- ISO datetime
    category TEXT DEFAULT 'manual',-- manual / b (favorites) / l (likes)
    UNIQUE(id, category)           -- Anti-duplicate key
);
```

**Indexes:**
- `idx_author` ON (author)
- `idx_category` ON (category)  
- `idx_downloaded_at` ON (downloaded_at)
- `idx_status` ON (status)

---

## 📊 Category Mapping

| Category | Nguồn | Mô tả |
|----------|-------|-------|
| `manual` | URL nhập tay | Tải từ URL trực tiếp |
| `b` | Favorites/Bookmarks | TikTok API `type=2` |
| `l` | Likes | TikTok API `type=1` |

---

## 🔑 TikTok API Endpoints (Full Sync)

Giống myfaveTT extension intercept:

```
GET https://www.tiktok.com/api/post/item_list/
Params:
  - type=1 → Likes
  - type=2 → Favorites/Bookmarks
  - count=30, cursor=0 (pagination)
  - aid=1988, app_name=tiktok_web, etc.
Headers: Cookie từ Chrome profile
```

---

## ⚡ Anti-Duplicate Logic

```python
# Trước khi tải:
if skip_existing and index.is_downloaded(video_id, category):
    existing = index.get_existing(video_id, category)
    video.status = "skipped"
    video.file_path = existing.file_path
    video.file_size = existing.file_size
    video.downloaded_at = existing.downloaded_at
    return DownloadResult(True, video, "Already downloaded (skipped)")
```

---

## 📤 Export Formats

### CSV Columns
```
video_id, url, title, author, author_id, duration, view_count,
like_count, comment_count, create_time, downloaded_at, file_path,
file_size, category
```

### JSON (myfaveTT format)
```json
{
  "updated": "2026-10-11T10:30:00Z",
  "stats": { "fav": 1500, "likes": 800, "authors": 50 },
  "authors": [
    { "id": "authorId", "u": "username", "n": "Display Name",
      "b": [["videoId", unixTimestamp], ...],
      "l": [["videoId", unixTimestamp], ...] }
  ]
}
```

---

## 🐛 Bugs đã biết / Đã sửa

| Bug | Nguyên nhân | Fix / Workaround |
|-----|------------|------------------|
| `yt_dlp.utils.DownloadError: Video unavailable` | Video private/bị xóa | Catch exception, mark failed, continue |
| `Sign in to confirm age` | Video 18+, cookie không đủ tuổi | Yêu cầu cookie từ tài khoản 18+ |
| `Rate limited` | TikTok chặn IP/request | Giảm rate_limit, thêm delay, dùng VPN |
| `FFmpeg not found` | yt-dlp cần merge audio/video | yt-dlp tự tải, hoặc cài `winget install ffmpeg` |
| Cookie không tìm thấy | Chrome profile path khác | Hỗ trợ multiple profile paths (Default, Profile 3) |

---

## 🚀 Bước deploy / Chạy production

1. **Cài Python** 3.8+: https://python.org
2. **Chạy** `sync_and_download.bat` (tự cài dependencies lần đầu)
3. **Lần đầu**: Chọn **4** → Auto-detect cookie (cần đăng nhập TikTok trên Chrome)
4. **Sử dụng**: Menu 1/2/3/7 tùy nhu cầu

---

## 📝 Ghi chú kỹ thuật

- **yt-dlp** bypass TikTok API hoàn toàn → không bị lỗi Mar695, rate limit API
- **SQLite index** lưu metadata + trạng thái → tìm kiếm nhanh, anti-duplicate
- **Full sync** dùng TikTok API `item_list` (giống myfaveTT extension) → cần cookie valid
- **Export JSON** format myfaveTT → copy trực tiếp vào `myfaveTT_viewer/webapp/data.json`
- **Category `b`/`l`** mapping từ extension: `type=2` (bookmark/favorites), `type=1` (likes)

---

## 🔮 Tính năng có thể mở rộng

- [ ] GUI (CustomTkinter) thay vì CLI menu
- [ ] Web viewer (PWA) như myfaveTT_viewer
- [ ] Auto-sync scheduler (Windows Task Scheduler)
- [ ] Download playlist/user all videos
- [ ] Telegram/Discord notification khi xong
- [ ] Multi-thread download (cần handle rate limit cẩn thận)

---

## 🔗 Tham khảo

- myfaveTT extension: `gmajiifkcmjkehmngbopoobeplhoegad`
- myfaveTT_viewer: `D:\CompleteCode\Python\tiktok\myfaveTT_viewer\`
- yt-dlp: https://github.com/yt-dlp/yt-dlp
- TikTok API research: https://github.com/tiktok-api