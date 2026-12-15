# Hướng Dẫn Sử Dụng AskCpl V6 — Offline Knowledge Studio

**AskCpl V6** giúp bạn tạo giáo trình rõ ràng không trùng lặp cho **mọi ngành nghề** (Lập trình, AI/LLM, Kế toán, Kinh doanh, Sinh tồn, DIY, Ngoại ngữ...), tự động sinh bài học chi tiết **0-API trực tiếp trên Web Gemini / Web Grok** (hoặc dùng Gemini API / chế độ Hybrid), tự gắn **minh họa 4 tầng**, kiểm định chất lượng bằng **11 quy tắc Audit**, và đóng gói thành **ứng dụng học & nghiên cứu 100% Offline** (không cần mạng).

---

## 1. Sơ Đồ Quy Trình 5 Bước

1. **Bật Local Bridge 0-API** trên `AskCpl.py` và kết nối Addon Chrome/Edge ở tab **Gemini** hoặc **Grok**.
2. **Tạo & Kiểm định Giáo trình** ở tab **`🧠 Tạo Roadmap`**: gõ lĩnh vực → bấm **`🧭 Bung nhánh ngành (PASS 0)`** chọn nhánh & độ sâu → chạy Bước 1 → Bước 2 → xem **`🌳 Cây Giáo trình`** và **`⚠️ Cảnh báo Kiểm định (Audit)`**.
3. **Sinh bài học chi tiết + Minh họa 4 tầng** ở tab **`▶️ Tải Roadmap`**: chọn file giáo trình (`.v6.json`, `.skeleton.json`, `.reviewed.json` hoặc `.md`), chọn thư mục xuất (khuyến nghị ổ `D:\AskCplData\TenKhoaHoc`), bấm **`▶ Bắt đầu Sinh Khóa Học`**.
4. **Sửa bù các bài lỗi / thiếu minh họa** (nếu có): bấm **`🔧 Chạy bù Day lỗi/Cảnh báo`** hoặc **`🖼️ Bù ảnh minh họa`**.
5. **Học & Nghiên cứu 100% Offline**: bấm **`📚 Mở Studio Học Offline`** hoặc **`📦 Xuất gói ZIP Offline`** / **`📝 Xuất Sách Markdown`**.

---

## 2. Cài Đặt & Kết Nối Addon 0-API (Web Gemini / Web Grok)

### Bước 2.1: Cài / Nạp lại Extension trên Chrome hoặc Edge
1. Mở trình duyệt Chrome hoặc Edge, gõ vào thanh địa chỉ:
   - Chrome: `chrome://extensions`
   - Edge: `edge://extensions`
2. Bật chế độ **Developer mode (Chế độ nhà phát triển)** ở góc trên.
3. Chọn **Load unpacked (Tải tiện ích đã giải nén)** và trỏ tới thư mục:
   `GravityCode\Download\AskCpl\CopilotWordExportAddon`
4. *(Nếu đã cài từ bản cũ)*: chỉ cần bấm nút **Reload (🔄)** trên thẻ tiện ích để cập nhật lên bản **v2.0.0** hỗ trợ **7 nền tảng** (`Gemini`, `Grok`, `ChatGPT`, `Copilot`, `Claude`, `Perplexity`, `DeepSeek`).

### Bước 2.2: Khởi động AskCpl và ghép nối Local Bridge (Port `5688`)
1. Mở ứng dụng `AskCpl.py` (chạy bằng lệnh `python -X utf8 AskCpl.py`).
2. Vào tab **`🤖 Auto AI`** → bấm nút **`🔗 Bật Bridge & Copy Token`**.
   - Ứng dụng sẽ tự bật máy chủ cục bộ `http://127.0.0.1:5688` và **tự động copy mã Token** vào Clipboard.
3. Trên trình duyệt Chrome/Edge, mở sẵn 1 tab **`https://gemini.google.com`** và/hoặc **`https://grok.com`** đã đăng nhập tài khoản của bạn.
   - *Mẹo:* Mở song song **cả 2 tab Gemini + Grok** để khi Gemini gặp giới hạn lượt hoặc từ chối chủ đề nhạy cảm, AskCpl tự động chuyển sang Grok ngay lập tức!
4. Ở từng tab web AI đó, bấm icon tiện ích **AskCpl Addon** trên thanh công cụ → chuyển sang tab **`🔗 Bridge 0-API`** → **dán Token** vừa copy → bấm **Bật Bridge Worker**.
5. Quay lại cửa sổ `AskCpl.py`: dòng trạng thái đổi thành chấm xanh:
   **`🟢 Bridge (:5688) · Đã kết nối: gemini, grok`** → Đã sẵn sàng chạy **0-API hoàn toàn miễn phí!**

---

## 3. Tạo Giáo Trình Chuẩn V6 Không Trùng Lặp (Tab `🧠 Tạo Roadmap`)

### Cách 1 — Dùng `🧭 Bung nhánh ngành (PASS 0)` (Khuyến nghị — chỉ cần gõ ngắn!)
Bạn **không cần phải tự soạn prompt dài**:
1. Chọn **Nguồn AI**:
   - `🌐 Web Addon 0-API (Gemini/Grok)`: chạy hoàn toàn qua trình duyệt, không cần API key.
   - `⚡ Hybrid (Web ↔ API)`: ưu tiên Web Addon nếu đang kết nối, tự dự phòng sang Gemini API khi cần.
   - `🔑 Gemini API`: chỉ dùng API Key từ tab `🔑 Quản lý API Keys`.
2. Nhập ngắn gọn **Lĩnh vực / Từ khóa** (ví dụ: `Python`, `Kế toán doanh nghiệp VN`, `Sinh tồn dã chiến`, `Kinh doanh F&B`).
3. Chọn **Mức độ sâu**:
   - `Tinh gọn (30–90 ngày)` — nắm lõi nhanh + 1 dự án nhỏ.
   - `Chuẩn thực chiến (120–240 ngày)` — đủ sâu để làm việc/dự án thật.
   - `Chuyên sâu Master (300–600 ngày)` — toàn bộ hệ sinh thái ngành + công nghệ mới nhất 2025–2026 + Capstone.
   - `🏛️ Học viện Mô-đun (5–10 Khóa độc lập, 500–1200 ngày)` — tự động chia sâu theo nhiều Phần chống trùng lặp xuyên suốt (`k1_*.v6.json` .. `kN_*.v6.json`), sau đó **tự động gộp thành 1 giáo trình tổng duy nhất (`*_complete_<N>d.v6.json` + `.md`)** để bạn quản lý chung trong **1 thư mục & 1 `index.html`** có bộ lọc từng Phần!
4. Bấm **`🧭 Bung nhánh ngành (PASS 0)`**.
   - AI tự khảo sát ma trận 4 chiều và mở cửa sổ **Chọn Nhánh / Chọn Khóa trong Học viện**.
   - Bạn chỉ việc **tích chọn/bỏ chọn các nhánh hoặc khóa muốn học**, chỉnh số ngày từng nhánh/khóa nếu muốn, rồi bấm **Áp dụng vào Giáo trình** (hoặc **🏛️ Áp dụng Khung Học viện**).
5. Bấm **`1. Lên Dàn ý Lõi (Core)`**:
   - Hệ thống tự chạy **PASS 1A.5 (Tách Unit Blueprint)** để chia các chủ đề lớn thành nhiều ngày rời rạc không chồng lấn, rồi chạy **PASS 1B** theo batch thông minh (6 ngày/lượt trên Web AI) kèm **bộ lọc trùng lặp tiếng Việt 3 trục (`DedupIndex`)** chặn trùng ngay lập tức.
   - Kết thúc Bước 1, hệ thống tự lưu đồng thời `.skeleton.json`, `.v6.json` (đã khóa Unit Contract) và `.audit.md`, đồng thời hiển thị lên 3 tab xem trước.
6. *(Tùy chọn)* Bấm **`2. Phản biện & Mở rộng Khung`** để AI rà lỗ hổng kiến thức và tối ưu thứ tự tiên quyết, rồi bấm **`3. Sinh Chi Tiết Master`** nếu muốn xuất thêm file `.md`.

### Cách 2 — Kiểm định giáo trình có sẵn
- Bấm **`📂 Nạp Giáo trình`** để mở bất kỳ file `.json` hoặc `.md` nào → bấm **`🔍 Kiểm định (Audit)`**.

### Cách đọc 3 Tab Kết Quả & 11 Mã Cảnh Báo Audit
- **Tab `🌳 Cây Giáo trình`**: Hiển thị cấu trúc `Chương → Unit → Day` kèm màu trạng thái: `✅ OK` (xanh), `🟠 Cảnh báo` (vàng), `🔴 Lỗi cần sửa` (đỏ).
- **Tab `⚠️ Cảnh báo Kiểm định (Audit)`**: Chỉ đích danh **Chương nào, Day nào** đang gặp vấn đề và gợi ý cách sửa (11 mã chuẩn):
  - `W_DUP_CONTENT`: 2 ngày bị trùng tiêu đề/sản phẩm/khái niệm lõi, hoặc tên chương sai chính tả tách đôi / chồng lấn phạm vi.
  - `W_VAGUE_SCOPE`: Mục tiêu mơ hồ hoặc nhồi chủ đề quá lớn vào 1 ngày.
  - `W_PREREQ_ORDER`: Học ngược thứ tự kiến thức nền, thiếu Day hoặc vòng lặp tiên quyết.
  - `W_DIFFICULTY_SPIKE`: Nhảy vọt độ khó, quá tải thời lượng hoặc cần phần cứng/GPU/thiết bị đặc biệt.
  - `W_SAFETY_RISK`: Bài có rủi ro vật lý/điện/hóa chất/y tế cần cảnh báo bảo hộ PPE hoặc tuyên bố an toàn chưa kiểm định.
  - `W_POLICY_REFUSAL`: Chủ đề dễ bị AI kiểm duyệt từ chối (cảnh báo sớm hoặc đã bị từ chối thực tế — sẽ tự failover sang Grok).
  - `W_UNVERIFIED_FACT`: Tuyên bố chuẩn mực/thông số chính xác cao (EN71, ISO, số liệu) chưa có nguồn đính kèm.
  - `W_JURISDICTION_DATE`: Nội dung Kế toán/Thuế/Pháp luật cần ghi rõ quốc gia & năm hiệu lực.
  - `W_MISSING_EXAMPLE` / `W_MISSING_VISUAL`: Bài sinh ra thiếu ví dụ thực tế chạy được hoặc thiếu sơ đồ/hình ảnh.
  - `W_TRUNCATED_OR_BAD_ENC`: Bài bị cắt cụt (thiếu `[HOÀN_TẤT_BÀI]`, chưa đóng khối code) hoặc lỗi font UTF-8.

---

## 4. Tải & Sinh Khóa Học Chi Tiết + Minh Họa 4 Tầng (Tab `▶️ Tải Roadmap`)

1. Chọn **Nguồn sinh bài**: `🌐 Web Addon 0-API` (khuyến nghị, **không cần API key**) hoặc `⚡ Hybrid` hoặc `🔑 Gemini API`.
2. Chọn thứ tự nền tảng ưu tiên: ví dụ `gemini,grok` (chạy Gemini trước, lỗi/từ chối tự nhảy sang Grok) hoặc `grok,gemini`.
3. Chọn **File Giáo trình** (`.v6.json`, `.reviewed.json`, `.skeleton.json`, hoặc `.md`).
4. **Docs PDF (tùy chọn):** Chỉ cần chọn nếu bạn muốn đính kèm sách PDF nội bộ làm bằng chứng; **để trống vẫn chạy bình thường**.
5. Chọn **Thư mục Xuất** (gợi ý lưu sang ổ `D:\AskCplData\<TenKhoaHoc>` để không đầy ổ `C:`).
6. Giữ tích chọn:
   - `🖼️ Minh họa 4 tầng`:
     - **Tầng 1:** Bắt ảnh minh họa trực tiếp từ Web AI (lọc rác 6 lớp, chống trùng aHash, nén WebP).
     - **Tầng 2:** Vẽ sơ đồ Mermaid trong bài thành **SVG chạy 100% offline**.
     - **Tầng 3:** Tự tra ảnh thật từ **Wikimedia Commons (0-API)** có lưu nguồn bản quyền.
     - **Tầng 4:** Tự tạo **Thẻ sơ đồ SVG offline** nếu bài vẫn chưa có hình.
   - `🌐 Ảnh Wikimedia 0-API`: bật để tự tìm ảnh thật minh họa cho các khái niệm/thiết bị/cơ chế.
7. Bấm **`▶ Bắt đầu Sinh Khóa Học`**.

### Chuyển đổi mượt mà giữa Web Addon ↔ Gemini API & Dữ liệu cũ
- Mọi bài học được lưu thống nhất trong `<Thư mục Xuất>/data/days/day_XXXX.json` + chỉ mục nhẹ `data/state/session_meta.json`.
- **Đang chạy dở bằng Addon muốn đổi sang Gemini API (hoặc ngược lại):** Chỉ cần dừng lại (`🛑 Dừng lại`), đổi nút **Nguồn sinh bài**, rồi bấm **`▶ Bắt đầu Sinh Khóa Học`** — hệ thống tự bỏ qua các ngày đã hoàn thành và làm tiếp đúng ngày kế tiếp!
- **Nếu bạn có thư mục khóa học cũ** (file `day_1.html` từ Addon cũ hoặc `001_Day 1.html` từ API cũ): bấm **`📥 Nhập dữ liệu cũ (Addon/API)`** để chuyển 1-click sang chuẩn mới và tiếp tục chạy bổ sung.

### Sửa bù sau khi chạy xong
- **`🔧 Chạy bù Day lỗi/Cảnh báo`**: Chỉ chạy lại đúng các ngày bị lỗi, bị AI từ chối (`W_POLICY_REFUSAL`), bị cắt cụt (`W_TRUNCATED_OR_GARBLED`) hoặc thiếu ví dụ/hình ảnh — **không chạm vào các ngày đã đạt**.
- **`🖼️ Bù ảnh minh họa`**: Quét các bài đã lưu để tự động **khôi phục sơ đồ Mermaid** bị mất dấu rào ```` ``` ````, tải ảnh sơ đồ thật từ **Wikimedia Commons / Wikipedia (0-API)** hoặc tạo thẻ SVG offline — không tốn lượt sinh lại nội dung chữ.

---

## 5. Học & Nghiên Cứu 100% Offline (Offline Knowledge Studio)

Sau khi sinh bài xong (hoặc bất kỳ lúc nào giữa chừng):
- Bấm **`📚 Mở Studio Học Offline`** để mở giao diện học ngay trên trình duyệt (`http://127.0.0.1:5678/studio/index.html`) — hoặc mở trực tiếp file `<Thư mục Xuất>\index.html` bằng 1 cú nhấp đúp (**chạy được cả khi ngắt mạng hoàn toàn, 0 CDN ngoài**).
- **Tính năng trong Offline Studio:**
  - **Cây Phần (Module) → Chương (Thu gọn/Mở rộng) → Unit → Day** bên trái, có **ô lọc nhanh từng Phần** cho giáo trình lớn (500–1200 ngày) và nạp bài Lazy-Load mượt 60fps.
  - **Thẻ ghi nhớ (Flashcards SM-2):** Tự tạo từ mỗi bài, lật thẻ và đánh giá mức nhớ để ôn tập cách quãng.
  - **Ghi chú cá nhân & Đánh dấu (Bookmarks):** Lưu cục bộ trên trình duyệt của bạn.
  - **Tìm kiếm toàn văn (Full-Text Search)** & **Từ điển Thuật ngữ (Glossary)** toàn khóa.
  - **Bảng Cảnh báo Audit:** Lọc nhanh các chương/ngày cần lưu ý an toàn, pháp lý, phần cứng hoặc cần chạy bù.
  - **Chế độ Sáng / Tối** để đọc lâu không mỏi mắt.
- **Chia sẻ / Sao lưu di động:**
  - Bấm **`📦 Xuất gói ZIP Offline`** → tạo file `.zip` chứa trọn bộ web + dữ liệu + hình ảnh, giải nén trên bất kỳ máy tính nào không có internet vẫn học đầy đủ.
  - Bấm **`📝 Xuất Sách Markdown`** → gộp toàn bộ khóa học thành 1 file `.md` dễ đọc hoặc chuyển sang Word/PDF.

---

## 6. Xử Lý Sự Cố Thường Gặp

| Tình huống | Nguyên nhân & Cách xử lý nhanh |
|---|---|
| Dòng Bridge báo vàng `🟡 Đang chờ tab Addon...` | Kiểm tra đã mở tab `gemini.google.com` hoặc `grok.com`, đã dán đúng Token vào tab `🔗 Bridge 0-API` của Addon và đã bấm **Bật Bridge Worker** chưa. Nếu vừa cập nhật code Addon, hãy vào `chrome://extensions` bấm **Reload** rồi F5 lại tab Gemini/Grok. |
| Tab Gemini/Grok bị chậm khi thu nhỏ trình duyệt | Trình duyệt giảm ưu tiên tab nền. Hãy để cửa sổ chứa tab AI mở riêng (không minimize) hoặc kéo sang góc màn hình. |
| Gemini từ chối bài nhạy cảm (hóa chất, sinh tồn, bảo mật) | Mở thêm tab **Grok** đã bật Bridge Worker và chọn ưu tiên `gemini,grok` — hệ thống tự phát hiện từ chối và chuyển sang Grok kèm khung học thuật an toàn. |
| Hết Quota Gemini API (429) | Chuyển nút nguồn sang **`🌐 Web Addon 0-API`** và bấm chạy tiếp — không mất bất kỳ bài nào đã lưu. |
| Ổ `C:` báo sắp đầy | Đổi **Thư mục Xuất** sang ổ `D:\AskCplData\<TenKhoaHoc>` (đây cũng là đường dẫn gợi ý mặc định khi ổ `D:` tồn tại). |
| Muốn sửa lại bài bị AI viết ngắn hoặc cắt cụt | Bấm **`🔧 Chạy bù Day lỗi/Cảnh báo`** trên tab `▶️ Tải Roadmap`, hoặc chuyển sang model web mạnh hơn (Gemini Pro / Grok 3) rồi chạy bù. |
