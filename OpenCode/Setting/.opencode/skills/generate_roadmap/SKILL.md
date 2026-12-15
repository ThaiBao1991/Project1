---
name: generate-roadmap
description: "Create, edit, extend, or validate learning roadmaps and their Python generator scripts. Use for requests mentioning roadmap, lộ trình, generate_*_roadmap.py, topic duplication, day-cycle planning, curriculum coverage, spaced review, capstones, Markdown parsing for AI addons, or roadmap encoding and verification."
---

# Workflow Tạo Lộ Trình (Roadmap)

Áp dụng quy tắc làm việc chung từ `AI_RULES.md` / `AGENTS.md` khi chúng có trong workspace. Skill này chỉ quy định workflow và kiểm tra riêng cho roadmap.

Khi nhận được yêu cầu tạo hoặc cập nhật Roadmap, bạn phải thực hiện nghiêm ngặt theo quy trình sau:

1. **Phân tích yêu cầu**: Xác định thời gian học mỗi ngày (vd: 30-45 phút) và Phase. **Số ngày và độ khó KHÔNG bắt buộc người dùng phải tự biết** — nếu người dùng không chỉ định rõ, agent PHẢI tự chấm điểm độ khó bằng quy trình ở Mục 6 (Tự động xác định độ khó) rồi chọn chu kỳ tương ứng, và trình bày lại lựa chọn + lý do cho người dùng duyệt trước khi sinh roadmap.
2. **Kiểm tra trùng lặp trước khi viết**: Đối chiếu topic sắp tạo với `topics_registry.md` (xem Mục 7) để chắc chắn topic/sub-topic này chưa từng được tạo ở roadmap khác.
3. **Kiểm tra độ phủ & sắp xếp thứ tự**: Đối chiếu danh sách topic với 1 nguồn tham chiếu uy tín ngoài đời (Mục 8.1), gán `prerequisites` và sắp xếp topo (Mục 8.2), chèn Review Day định kỳ và Capstone cuối roadmap (Mục 8.3, 9.4).
4. **Viết Script sinh tự động**: TUYỆT ĐỐI KHÔNG tự viết tay/gõ phím toàn bộ file Markdown lộ trình vì nó quá dài. Bắt buộc phải viết một file Python (vd: `generate_[topic]_roadmap.py`) chứa logic vòng lặp để sinh text, tuân theo cấu trúc dữ liệu đầu vào ở Mục 7.2. **ĐẶC BIỆT LƯU Ý**: Mọi prompt sinh ra trong file script PHẢI có câu lệnh ép AI trả lời bằng tiếng Việt (ví dụ: `YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI BẰNG TIẾNG VIỆT`), trừ khi người dùng chỉ định ngôn ngữ khác.
5. **Thực thi (Run)**: Chạy script đó để tạo file `.md`. (Lưu ý: Khi chạy trên Windows, phải thiết lập `$env:PYTHONIOENCODING="utf-8"` trước khi gọi lệnh `python` để tránh lỗi Unicode Console).
6. **Kiểm duyệt (Verify) — BẮT BUỘC đếm số, không chỉ đọc lướt**: Viết một script/đoạn kiểm tra nhanh (hoặc đếm bằng regex) để xác nhận:
   - Tổng số `## Day X` khớp đúng số ngày yêu cầu, KHÔNG thiếu/trùng Day nào (so khớp dãy số liên tục).
   - Số lượng `**Prompt:**`, `**Bài tập:**`, `**Tags:**` đều bằng đúng tổng số Day (mỗi Day phải đủ 3 khối).
   - Nếu roadmap có yêu cầu Non-Interactive Warning (Mục 4): đếm đúng số Day cần chèn cảnh báo đã được chèn đủ, đúng vị trí (thường là các Day thực hành/test).
   - Mở file bằng UTF-8 và rà soát nhanh các dấu hiệu lỗi encoding kinh điển: chuỗi mojibake như `Ã`, `â€`, `Â` xuất hiện thay cho dấu tiếng Việt/ký tự đặc biệt — đây là dấu hiệu file bị lỗi encode giống lỗi đã từng gặp ở `session.json` (Giai đoạn 45 trong ProjectLog).
   - Ghi lại kích thước file (`file size`) — nếu phình bất thường so với số Day (ví dụ vài chục MB cho vài nghìn Day) thì khả năng cao có lỗi lặp/nhân bản nội dung.
   - **Chạy dedup check** (Mục 7.3) trên toàn bộ nội dung vừa sinh, và cập nhật `topics_registry.md`.
   - **Xác nhận có Review Day định kỳ và Capstone cuối roadmap** (Mục 8.3, 9.4) nếu roadmap đủ dài/đủ Phase để yêu cầu.

---

## 1. Chuẩn Định Dạng File Markdown (Parsing Standard)
Để Add-on có thể cắt chuỗi chính xác bằng Regex, file `.md` đầu ra BẮT BUỘC phải tuân thủ format:

```markdown
## Day X — Tiêu đề bài học
**Prompt:**
Nội dung lệnh gửi AI... (Add-on sẽ copy mọi thứ từ dưới chữ "Prompt:" cho đến khi gặp từ khóa chặn).

**Bài tập:**
- Bài 1
- Bài 2

**Tags:** #tag
```
*(Từ khóa chặn thường là `**Bài tập:**` hoặc `**Tags:**` hoặc một tiêu đề `## Day` mới)*

---

## 2. Quy Tắc Thiết Kế Roadmap V2 (Học Ngôn ngữ: Anh, Nhật, Trung, Hàn)
Đối với lộ trình ngôn ngữ phiên bản 2, cấu trúc bắt buộc là **7 ngày / 1 Unit**:
- **Day 1 (Vocab Foundation):** Dạy 15-20 từ vựng cốt lõi + 1 điểm ngữ pháp. Lấy từ vựng làm ví dụ ngữ pháp.
- **Day 2 (Grammar Deep Dive):** Dạy sâu ngữ pháp. Bài tập thực hành bắt buộc phải nhúng từ vựng của Day 1.
- **Day 3 (Pronunciation/Kanji):** Luyện phát âm / chữ viết, dựa trên từ vựng Unit.
- **Day 4 (Reading Immersion):** 1 bài đọc nhúng tự nhiên từ vựng & ngữ pháp. Có câu hỏi đọc hiểu.
- **Day 5 (Listening Immersion):** 1 Script nghe nhúng từ vựng Unit. Có câu hỏi bài nghe.
- **Day 6 (Speaking Practice):** Hội thoại mẫu hoàn chỉnh (song ngữ) để luyện Shadowing.
- **Day 7 (Review & Mini Test):** Bài test tổng hợp toàn Unit.

---

## 3. Quy Tắc Thiết Kế Roadmap Theo Độ Khó (Áp dụng cho MỌI lĩnh vực, không riêng IT)

### 3.1 Bảng phân bậc độ dài chu kỳ theo độ khó/độ rộng chủ đề

Không phải chủ đề nào cũng xứng đáng 15 ngày như nhau — dùng bảng dưới để chọn chu kỳ phù hợp trước khi sinh roadmap. Thực tế dự án đã từng dùng cả chu kỳ 15 và 25 ngày tùy độ phức tạp (xem ProjectLog Giai đoạn 33: các Phần Design Patterns/Testing/CI-CD/Open Source/Interview dùng chu kỳ dài hơn). Bảng này áp dụng chung cho IT, âm nhạc, kinh doanh, thể thao, nghệ thuật... không riêng lập trình — chỉ khác ở tên gọi từng ngày (xem Mục 3.4).

| Chu kỳ | Khi nào dùng | Ví dụ IT | Ví dụ lĩnh vực khác |
|---|---|---|---|
| **10 ngày (Lite)** | Kỹ năng/chủ đề hẹp, không cần chiều sâu kiến trúc/hệ thống riêng | 1 thư viện nhỏ (`dotenv`, `argparse`) | 1 kỹ thuật đàn cụ thể (fingerstyle cơ bản), 1 món ăn/kỹ thuật nấu |
| **15 ngày (Standard)** — mặc định | Chủ đề core, đủ rộng để cần lý thuyết + thực hành + sản phẩm nhỏ | Đa số ngôn ngữ lập trình, framework cỡ vừa | 1 nhạc cụ ở trình độ nhập môn, 1 kỹ năng kinh doanh (Sales cơ bản) |
| **20 ngày (Extended)** | Độ phức tạp trung-cao, cần thêm khía cạnh an toàn/mở rộng/nhiều case | Networking, Database internals, Concurrency nâng cao | Nhạc lý nâng cao + hòa âm, Chiến lược Marketing tổng thể |
| **25–30 ngày (Ultimate)** | Mảng lớn/liên ngành, nhiều case study thực tế, không gói gọn trong 1 sản phẩm | Distributed Systems, ML framework, Game Engine | Sáng tác & hòa âm phối khí, Xây dựng mô hình kinh doanh từ 0, Chuẩn bị thi đấu thể thao chuyên nghiệp |

**Cấu trúc 10 ngày (Lite):** rút gọn từ chuẩn 15 ngày — giữ Core Concept, Syntax, Deep Dive, Error Handling, Performance, Testing, Interview Prep, rồi gộp 3 ngày cuối thành Mini-Project (Setup + Core Logic → Complete → Review & Refactor).

**Cấu trúc 20 ngày (Extended):** giữ nguyên 12 ngày lý thuyết/thực hành đầu của chuẩn 15 ngày, chèn thêm **Security & Common Vulnerabilities** (sau Architecture) và **Concurrency/Scalability** (sau Testing), rồi mở rộng phần Mini-Project từ 3 ngày lên 6 ngày (Ý tưởng & Setup → Core Logic 1 → Core Logic 2 → Integration & Testing → Deploy/CI-CD → Refactor & Review tổng kết).

**Cấu trúc 25–30 ngày (Ultimate):** như bản 20 ngày, cộng thêm 1-2 case study hệ thống thực tế (đọc/phân tích kiến trúc một dự án lớn trong ngành), và tách Mini-Project thành 2-3 dự án nhỏ độc lập thay vì 1 dự án duy nhất, để bao phủ nhiều khía cạnh của mảng kiến thức rộng.

*(Lưu ý: Mọi prompt thực hành/bài test ở các ngày Mini-Project/Interview đều phải áp dụng Quy tắc Tối thượng "Không Tương Tác" ở Mục 4 bên dưới để cấm AI code giải sẵn hoặc tạo trắc nghiệm).*

### 3.2 Cấu trúc 15 ngày chuẩn mực (mặc định)

Khác với học ngoại ngữ, lập trình đòi hỏi sự kết hợp giữa lý thuyết, thực hành, tối ưu, bảo mật, và kiến trúc hệ thống. Để tạo ra một **giáo trình hoàn hảo, toàn diện tuyệt đối**, không được phép cắt xén nội dung. Chủ đề IT ở mức Standard sẽ được quy chuẩn thành **Chu kỳ 15 Ngày (15-Day Ultimate Mastery Cycle)**. Mỗi chủ đề sẽ nhận chính xác 15 ngày để trải qua 15 bước mài giũa:

**Cấu trúc 15 ngày chuẩn mực (Áp dụng 1 ngày = 1 Focus Area):**
1. **Day 1 (Core Concept):** Tổng quan cơ bản, cài đặt, và ví dụ "Hello World".
2. **Day 2 (Syntax):** Cú pháp nền tảng, các tham số phổ biến.
3. **Day 3 (Deep Dive):** Kiến trúc bên dưới, luồng thực thi (execution flow), memory.
4. **Day 4 (Advanced Methods):** Các tính năng nâng cao, phương thức ít người biết.
5. **Day 5 (Error Handling):** Xử lý lỗi, Edge Cases (Trường hợp dị biệt).
6. **Day 6 (Performance):** Tối ưu hiệu suất, Clean Code, tốc độ/bộ nhớ.
7. **Day 7 (Architecture):** Kiến trúc & Design Patterns áp dụng.
8. **Day 8 (Testing):** Testing & Debugging (Unit Test, Integration Test).
9. **Day 9 (Integration):** Tích hợp với các công cụ/thư viện khác.
10. **Day 10 (Open Source):** Phân tích mã nguồn mở của các dự án lớn.
11. **Day 11 (Interview Prep):** Bộ câu hỏi phỏng vấn thực tế.
12. **Day 12 (Reinvent the wheel):** Tự code lại công nghệ từ con số 0 để hiểu bản chất.
13. **Day 13 (Mini-Project 1):** Lên ý tưởng, cấu trúc thư mục, setup.
14. **Day 14 (Mini-Project 2):** Triển khai core logic (Xử lý nghiệp vụ chính).
15. **Day 15 (Mini-Project 3):** Hoàn thiện, thuật toán và Refactor.

*(Lưu ý: Mọi prompt thực hành/bài test ở Day 13, 14, 15 đều phải áp dụng Quy tắc Tối thượng "Không Tương Tác" bên dưới để cấm AI code giải sẵn hoặc tạo trắc nghiệm).*

### 3.3 Ánh xạ Template sang lĩnh vực khác (không phải IT/lập trình)

Cấu trúc 15 bước ở Mục 3.2 là khung tổng quát — chỉ cần đổi TÊN theo lĩnh vực, LOGIC giữ nguyên:

| # | Tên IT | Tên tổng quát (mọi lĩnh vực) |
|---|---|---|
| 1 | Core Concept | Tổng quan & nền tảng |
| 2 | Syntax | Yếu tố cơ bản / "ngữ pháp" của kỹ năng |
| 3 | Deep Dive | Nguyên lý/cơ chế bên dưới |
| 4 | Advanced Methods | Kỹ thuật nâng cao, ít người biết |
| 5 | Error Handling | Lỗi thường gặp & cách khắc phục |
| 6 | Performance | Tối ưu hiệu quả/thời gian/công sức |
| 7 | Architecture | Cấu trúc tổng thể & nguyên tắc thiết kế |
| 8 | Testing | Tự đánh giá / luyện tập có phản hồi |
| 9 | Integration | Kết hợp với kỹ năng/công cụ liên quan |
| 10 | Open Source | Case study thực tế từ chuyên gia/người giỏi trong ngành |
| 11 | Interview Prep | Chuẩn bị đánh giá/thi/phỏng vấn/biểu diễn |
| 12 | Reinvent the wheel | Tự làm lại từ đầu để hiểu bản chất |
| 13-15 | Mini-Project | Sản phẩm/bài luyện tập hoàn chỉnh cuối Unit |

Ví dụ áp dụng cho "Học Guitar Fingerstyle" (15 ngày): Day 1 Tổng quan kỹ thuật fingerstyle → Day 5 Lỗi bấm dây thường gặp → Day 10 Phân tích cách chơi của nghệ sĩ nổi tiếng → Day 13-15 Tự tập hoàn chỉnh 1 bài.




---

## 4. Quy Tắc Tối Thượng: KHÔNG TƯƠNG TÁC (Non-Interactive)
Khi tạo Prompt cho người dùng gửi AI, câu lệnh PHẢI ép AI xuất kết quả **hoàn chỉnh một chiều**. Tránh việc AI (đặc biệt là Gemini) tưởng người dùng đang muốn chơi đố vui và tự động bật giao diện trắc nghiệm chờ click.
- ❌ **Sai:** "Đặt câu hỏi và chờ người dùng trả lời" / "Hãy chấm điểm cho tôi".
- ✅ **Đúng (Bắt buộc dùng cho các bài test/bài tập ở Day 2, 4, 5, 7):**
  > `(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời. HÃY IN RA TOÀN BỘ câu hỏi VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự đọc và đối chiếu)`

---

## 5. Quy Tắc File & Encoding
- Tất cả các file `.py` và `.md` sinh ra PHẢI ghi với `encoding="utf-8"`.
- Không sử dụng các lệnh PowerShell string replace (như `-replace`) cho nội dung tiếng Việt vì môi trường Windows CP1252 sẽ gây lỗi mất dấu chữ Quốc ngữ/Kanji. Hãy dùng Python hoặc thay thế trực tiếp trên file gốc.

---

## 6. Tự động xác định độ khó & số ngày (Auto-Detect Difficulty)

Người dùng có thể KHÔNG biết trước lĩnh vực đó khó hay dễ — đây là việc của agent, không phải người dùng. Khi không được chỉ định rõ, agent chấm điểm theo 5 tiêu chí sau, mỗi tiêu chí 1-3 điểm:

| Tiêu chí | 1 điểm | 2 điểm | 3 điểm |
|---|---|---|---|
| **Độ rộng** (số nhánh con thực sự khác biệt) | 1-2 nhánh | 3-5 nhánh | 6+ nhánh |
| **Độ sâu** (thời gian thực tế để thành thạo, theo chuẩn ngành) | Vài tuần | Vài tháng | Nhiều năm/có chứng chỉ chuyên môn |
| **Tiền đề** (cần bao nhiêu kiến thức nền trước khi học được) | Không cần gì | Cần 1-2 kỹ năng nền | Cần chuỗi kiến thức nền dài |
| **Tỷ trọng lý thuyết/thực hành** | Chủ yếu thao tác đơn giản | Cân bằng lý thuyết-thực hành | Lý thuyết phức tạp + thực hành đa dạng |
| **Tính liên ngành** | Đơn ngành | Giao 2 ngành | Giao 3+ ngành |

**Cách chấm điểm khi agent không rành lĩnh vực đó:** dùng web search để tra cứu nhanh — ví dụ tìm "how long to learn X to proficiency", "curriculum outline for X course", "X for beginners roadmap" — để có cơ sở khách quan thay vì đoán. Đây là bước bắt buộc nếu agent không tự tin về độ khó thực tế của chủ đề.

**Quy đổi tổng điểm → chu kỳ:**
- 5-7 điểm → **10 ngày (Lite)**
- 8-10 điểm → **15 ngày (Standard)**
- 11-12 điểm → **20 ngày (Extended)**
- 13-15 điểm → **25-30 ngày (Ultimate)**

Sau khi tự chấm, agent PHẢI trình bày ngắn gọn: điểm từng tiêu chí + chu kỳ chọn + lý do, để người dùng duyệt trước khi sinh roadmap (không tự ý chọn xong sinh luôn).

---

## 7. Chống Trùng Lặp Nội Dung (Duplicate Prevention)

### 7.1 Rủi ro trùng lặp thực tế
- **Trùng cấp topic**: cùng 1 chủ đề bị đưa vào 2 roadmap khác nhau (hoặc 2 Phase trong cùng roadmap) do không ai theo dõi danh sách topic đã tạo.
- **Trùng cấp nội dung trong 1 topic**: lỗi logic vòng lặp trong script (vd: index bị lặp, biến topic không cập nhật đúng vị trí) khiến 2 Day khác nhau ra cùng nội dung.
- **Trùng khi mở rộng roadmap cũ** (giống tình huống Giai đoạn 33 — thêm 270 Day mới cho C++): dễ vô tình chọn lại topic đã có ở Phase trước đó.

### 7.2 Bắt buộc: Script phải nhận Input dạng dữ liệu có cấu trúc

Script sinh KHÔNG được viết nội dung tự do lẫn với logic vòng lặp một cách rời rạc. Phải tách riêng phần dữ liệu topic thành cấu trúc rõ ràng ở đầu file (list/dict), ví dụ:

```python
TOPICS = [
    {"id": "cpp_coroutines", "title": "Coroutine internals tự viết", "keywords": ["coroutine", "co_await", "generator"]},
    {"id": "cpp_mmap", "title": "Memory-mapped files (mmap)", "keywords": ["mmap", "virtual memory"]},
    # ...
]
```
Cấu trúc này giúp: (a) dễ đối chiếu trùng lặp bằng code trước khi sinh, (b) dễ audit lại sau này, (c) tách biệt rõ "danh sách nội dung" khỏi "logic format Markdown".

### 7.3 Quy trình chống trùng bắt buộc

1. **Trước khi sinh**: đối chiếu từng `title`/`keywords` trong `TOPICS` với file `topics_registry.md` ở root project (danh sách tổng hợp mọi topic từng tạo, qua mọi roadmap). Nếu trùng khớp chính xác hoặc gần giống (na ná tên/keywords overlap cao) → cảnh báo người dùng trước khi tiếp tục, không tự ý bỏ qua.
2. **Sau khi sinh**: chạy dedup check bằng code — so sánh từng cặp **tiêu đề `## Day X — Tiêu đề` VÀ nội dung `**Prompt:**`** trong toàn bộ file `.md` vừa tạo (và cả các roadmap cũ nếu có) bằng `difflib.SequenceMatcher` hoặc so khớp tập từ khóa; ngưỡng tương đồng > 70% (dù tiêu đề khác nhau) thì gắn cờ để người dùng xem lại — tiêu đề khác nhau không đồng nghĩa nội dung khác nhau.
3. **Cập nhật `topics_registry.md`**: thêm các topic vừa tạo vào registry (id, title, roadmap file, ngày tạo) để lần sau đối chiếu.

`topics_registry.md` là file dùng chung cho MỌI roadmap trong workspace — không tạo registry riêng theo từng roadmap, để đối chiếu chéo được toàn bộ dự án.

---

## 8. Đảm bảo Độ Đầy Đủ & Chuẩn "Pro" (Coverage & Mastery Completeness)

Dedup (Mục 7) chỉ ngăn TRÙNG — không đảm bảo ĐỦ và không đảm bảo học xong thì giỏi thật. 4 cơ chế bắt buộc dưới đây giải quyết phần đó.

### 8.1 Kiểm tra độ phủ so với chuẩn ngành thực tế (bắt buộc, trước khi chốt danh sách topic)

Trước khi viết `TOPICS` cuối cùng, agent PHẢI web search để đối chiếu với ít nhất 1 nguồn tham chiếu uy tín, ví dụ: outline chứng chỉ chính thức của ngành ("X certification exam objectives"), curriculum đại học ("X university course syllabus"), hoặc roadmap cộng đồng đã được kiểm chứng rộng rãi (vd: roadmap.sh cho IT). Sau đó lập bảng đối chiếu: mỗi mảng lớn trong nguồn tham chiếu ↔ topic tương ứng trong roadmap đang xây. Nếu có mảng bị thiếu, PHẢI hoặc (a) bổ sung topic, hoặc (b) nói rõ với người dùng lý do cố tình bỏ qua (vd: ngoài phạm vi yêu cầu). Không được tự ý bỏ sót trong im lặng.

### 8.2 Thứ tự tiên quyết (Prerequisite Ordering)

Trong cấu trúc dữ liệu `TOPICS` (Mục 7.2), thêm field `prerequisites`:
```python
{"id": "cpp_coroutines", "title": "...", "keywords": [...], "prerequisites": ["cpp_templates", "cpp_move_semantics"]}
```
Trước khi gán số Day, script phải **sắp xếp topo (topological sort)** theo `prerequisites` — topic nào bị phụ thuộc phải đứng trước topic phụ thuộc nó trong roadmap. Không xếp Day theo thứ tự nghĩ ra tùy hứng.

### 8.3 Ôn tập định kỳ chống quên (Spaced Cumulative Review)

Với roadmap dài (vài trăm-vài nghìn Day), cứ sau mỗi **5 topic** (tức mỗi 75 Day ở chu kỳ Standard) chèn thêm **1 "Cumulative Review Day"** ngoài chu kỳ chuẩn: tổng hợp câu hỏi/bài tập rút từ 5 topic gần nhất, buộc người học phải nối kiến thức cũ với kiến thức mới thay vì học xong quên luôn. Đây là Day bổ sung, không tính vào chu kỳ 10/15/20/25-30 của từng topic.

### 8.4 Capstone tổng kết toàn Roadmap (bắt buộc với roadmap từ 2 Phase trở lên)

Ở cuối TOÀN BỘ roadmap (không phải cuối từng topic), phải có 1 khối **Capstone** riêng — độ dài tối thiểu bằng 1 chu kỳ Ultimate (25-30 Day) — yêu cầu người học kết hợp kiến thức từ NHIỀU topic/Phase khác nhau vào 1 sản phẩm/tình huống thực tế duy nhất (không phải lặp lại mini-project của từng topic). Đây là bước phân biệt "học hết danh sách bài" với "làm được việc thật ở trình độ pro" — nếu thiếu bước này, roadmap chỉ chứng minh đã đọc qua, chưa chứng minh tổng hợp được.

---

## 9. Ghi chú phạm vi

Skill này chỉ chứa kiến thức kỹ thuật về thiết kế/sinh Roadmap (cấu trúc chu kỳ, format parsing, quy tắc Non-Interactive, chống trùng lặp, đảm bảo độ đầy đủ/chuẩn pro, encoding). Quy trình làm việc chung (đọc `ProjectLog.md` trước, xin duyệt plan, cập nhật log sau khi hoàn thành...) được quản lý tập trung trong `AGENTS.md` / `GEMINI.md` ở cấp workspace/global, không lặp lại ở đây.

---

## 10. Quy tắc bắt buộc: Log Panel trong mọi app Python Tkinter / GUI

**Bối cảnh**: Khi tạo hoặc sửa Python Tkinter app có chức năng background (HTTP request, threading, xử lý file dài...), tuyệt đối không để user "bấm nút rồi nhìn chờ không biết đang làm gì".

### 10.1 Khi nào phải có Log Panel
- Bất kỳ chức năng nào chạy trong background thread (threading.Thread)
- Bất kỳ chức năng nào gọi API bên ngoài (requests.get/post)
- Bất kỳ chức năng nào xử lý nhiều item trong vòng lặp (check nhiều key, import nhiều file...)

### 10.2 Cấu trúc Log Panel chuẩn (Tkinter)

```python
from tkinter.scrolledtext import ScrolledText as _ST

# 1. Mutable container (closure trick — widget defined later, works at call-time)
_log_box = [None]

# 2. Thread-safe log function
def log_status(msg):
    import datetime
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    def _do():
        w = _log_box[0]
        if not w: return
        try:
            w.config(state='normal')
            w.insert(END, f"[{ts}] {msg}\n")
            w.see(END)
            w.config(state='disabled')
        except Exception:
            pass
    root_or_frame.after(0, _do)  # luôn dùng after() để thread-safe

# 3. Tạo widget (cuối hàm setup, TRƯỚC refresh_list/pack cuối)
frame_log = Frame(parent, bd=1, relief="sunken")
frame_log.pack(side="bottom", fill="x", padx=10, pady=(0, 3))
_log_hdr = Frame(frame_log, bg="#2c3e50")
_log_hdr.pack(fill='x')
Label(_log_hdr, text="📋 Log:", font=("Arial", 9, "bold"), fg="#ecf0f1", bg="#2c3e50").pack(side='left', padx=6, pady=2)
Button(_log_hdr, text="Xóa Log", command=lambda: [_log_box[0].config(state='normal'), _log_box[0].delete('1.0', END), _log_box[0].config(state='disabled')],
       relief="flat", bg="#34495e", fg="#ecf0f1", cursor="hand2").pack(side='right', padx=4, pady=2)
_log_box[0] = _ST(frame_log, height=8, font=("Consolas", 9), bg="#0d1117", fg="#00e676", state='disabled', wrap='word', relief='flat')
_log_box[0].pack(fill='x')
log_status("✅ Log sẵn sàng.")
```

### 10.3 Phân loại lỗi khi gọi API bên ngoài (requests)

Khi xử lý kết quả API, LUÔN phân loại riêng các loại lỗi:

| Loại lỗi | Nguyên nhân | Hành động đúng |
|---|---|---|
| `requests.exceptions.ConnectionError` (HTTPSConnectionPool...) | Lỗi mạng/DNS/VPN — KHÔNG liên quan key | **Giữ nguyên status cũ**, log chi tiết, hướng dẫn kiểm tra internet |
| `requests.exceptions.Timeout` | Server chậm | **Giữ nguyên status cũ**, log timeout, thử lại sau |
| HTTP 503 + "currently experiencing" | Model Google quá tải TẠM THỜI — key vẫn OK | **Giữ nguyên status cũ**, log "model busy" |
| HTTP 429 / "Quota exhausted" | Hết quota | Đổi status = "exhausted" |
| HTTP 400 + "API key not valid" | Key thực sự sai | Đổi status = "invalid" |
| HTTP 200 | Key OK | Đổi status = "active" |

**KHÔNG bao giờ** bọc tất cả vào một `except Exception as e: status = "invalid"` chung — sẽ gây mark nhầm key hợp lệ thành invalid khi mạng xấu.

---

## 11. Chuẩn Quy Trình Tự Động Hóa Toàn Diện (End-to-End Safe Learning Workflow)

Quy trình tự động hóa hoàn chỉnh để người dùng có thể tạo lộ trình và tải về trọn bộ toàn bộ nội dung học tập:

```mermaid
graph TD
    A[1. Chủ đề / Yêu cầu Lộ trình] --> B[2. Sinh Skeleton & Roadmap Markdown]
    B --> C[3. Kiểm duyệt: Deduplication & Format Parsing]
    C --> D[4. Đẩy vào Copilot Addon / Chrome Extension]
    D --> E[5. Tự động tương tác hỏi AI & Trích xuất câu trả lời từng Day]
    E --> F[6. Xuất trọn bộ tài liệu: Markdown / Word / PDF / Audio]
```

### 11.1 Giai đoạn 1: Sinh Roadmap Chuẩn (Generator Pipeline)
- Sử dụng mô hình **1 Day / Call** hoặc **Chunk-and-Merge** để đảm bảo từng ngày học đều sâu và hoàn chỉnh nhất.
- Mỗi ngày học đều chứa đủ 3 khối: `**Prompt:**`, `**Bài tập:**`, `**Tags:**` và cấm tương tác (`Non-Interactive`).
- Lưu từng phần vào `.chunks/day_N.md.part` trước khi gộp thành file `.md` chính.

### 11.2 Giai đoạn 2: Tự Động Hóa Hỏi & Tải Nội Dung (Copilot Addon Automation)
- File Markdown sinh ra được nạp vào Extension Chrome/Edge (Copilot Addon).
- Extension tự động duyệt qua từng Day:
  1. Trích xuất nội dung `**Prompt:**`.
  2. Gửi tự động lên Web AI (Copilot, Gemini, ChatGPT).
  3. Lắng nghe và trích xuất trọn bộ bài giảng / code / lời giải đáp của AI.
  4. Lưu cache cục bộ bằng mã hóa Base64 2 chiều (`btoa(unescape(encodeURIComponent(...)))`).

### 11.3 Giai đoạn 3: Xuất Trọn Bộ Tài Liệu Học Tập (Full Content Export)
- Kết nối qua Local HTTP Server (`exercise_server.py` trên cổng 5678).
- Tự động xuất toàn bộ nội dung học thành các định dạng:
  - File Markdown chi tiết hoàn chỉnh.
  - File Word (`.docx`) có mục lục và định dạng đẹp.
  - Bộ bài tập thực hành & flashcard tương tác trên giao diện Tkinter/Web.



---

## 12. Roadmap Generator V5 — Kiến thức Nâng cao Tích lũy (AskCpl.py Pipeline)

### 12.1 Cấu trúc File Checkpoint — `.skeleton.json` vs `.progress.json`

Hai kiểu file checkpoint có cấu trúc KHÁC NHAU hoàn toàn:

| Trường | `.progress.json` (đang sinh dở) | `.skeleton.json` (hoàn tất Bước 1) |
|---|---|---|
| `domain` + `target` | ✅ Có | ❌ Không có |
| `phase_map` | ✅ Có (đầy đủ `phases` array) | ❌ **Không có** |
| `skeleton` | ✅ Có | ✅ Có (600 Day đầy đủ) |
| `domain_profile` + `coverage` | ❌ | ✅ Có |

**Hệ quả quan trọng:** Khi nạp `.skeleton.json`, phải tự tái tạo `phase_map` từ trường `phase` trong mỗi Day, nếu không `phase_map` sẽ là `{}` (falsy) → Step 1 bỏ qua checkpoint và chạy lại PASS 0 từ đầu — **mất toàn bộ 600 Day đã có!**

```python
phase_order, phase_counts = [], {}
for d in skeleton:
    p = d.get("phase", "Chung")
    if p not in phase_counts:
        phase_order.append(p); phase_counts[p] = 0
    phase_counts[p] += 1
phases = [{"id": f"phase_{i}", "name": p, "days": phase_counts[p], "goal": f"Làm chủ {p}"}
          for i, p in enumerate(phase_order, 1)]
phase_map = {"domain_profile": data.get("domain_profile", {}), "coverage": [...], "phases": phases}
```

---

### 12.2 Luồng PASS 1C + 1D — Bảo trì Tự động Khi Chạy Lại Bước 1

Khi Bước 1 phát hiện checkpoint đã đủ số Day (`len(all_days) >= target`), thay vì tái sinh, nó chạy 2 PASS bảo trì:

**PASS 1C — Sửa Day Trùng Tại Chỗ:**
- Quét tất cả cặp Day bằng `SequenceMatcher`, tìm similarity ≥ `sim_threshold` (mặc định 96%).
- Gọi AI sinh topic mới hoàn toàn khác, thay thế ngay tại vị trí trong `all_days`.
- Chạy tối đa 4 vòng lặp đến khi không còn Day trùng.

**PASS 1D — Dọn Prerequisites Lỗi (sau PASS 1C):**
- Sau khi PASS 1C thay topic mới, `topic_id` cũ biến mất → các Day khác có thể còn `prerequisites` trỏ đến `topic_id` cũ.
- Xây tập hợp `valid_topic_ids` từ tất cả Day hiện tại, xóa bất kỳ prerequisite nào không thuộc tập này.
- **Đây là bước bắt buộc** trước `validate_plan` — nếu thiếu sẽ gây lỗi "Day X tham chiếu prerequisite chưa tồn tại".

---

### 12.3 Phân Biệt Lỗi Rate Limit API (429 QUOTA_RATE vs QUOTA_DAILY)

| Loại | Dấu hiệu | Ý nghĩa | Hành động đúng |
|---|---|---|---|
| `QUOTA_RATE` | 429 + "rate limit" / "RPM exceeded" | Quá RPM/TPM phút này — key vẫn còn quota ngày | Chờ 60s, **KHÔNG mark key exhausted** |
| `QUOTA_DAILY` | 429 + "quota" / "1500 per day" | Hết quota ngày | Mark key `exhausted`, chuyển key khác |
| 503 | "currently experiencing high demand" | Server quá tải tạm thời — key vẫn OK | Thử model fallback, KHÔNG đổi key status |

**Chống cháy Key hàng loạt:** Nếu 3 account liên tiếp đều hit 429/503 → ngủ 15s cho Google giải tỏa traffic, không tiếp tục burn key vô ích (`MAX_ACCOUNT_ATTEMPTS = 3`).

---

### 12.4 PASS 0 — Ma Trận 4D Khám Phá Tri Thức Toàn Diện

PASS 0 phải khám phá 4 chiều để không bỏ sót nội dung:

1. **Nguyên lý Lõi** — Core principles, quy tắc nền tảng, lý thuyết căn bản
2. **Danh mục Chi tiết / Sub-genre Catalogue** — Liệt kê đầy đủ tất cả thể loại con (Tiếng Nhật: 2,136 Kanji N1-N5, Keigo, Pitch Accent; Nấu ăn: pha lóc thịt, dao kéo, từng loại nguyên liệu)
3. **Kho Tác phẩm Thực tế / Concrete Repertoire** — Món ăn thực tế, bài hát thực tế, project thực tế, bài toán thực từ nghề
4. **Sắc thái Chuyên sâu & Mẹo Nghề** — Edge cases, master tricks, bẫy thường gặp của người chuyên nghiệp

Nếu thiếu chiều 2 + 3, roadmap học lý thuyết mà không biết thực hành gì — tương đương học nấu ăn không biết nấu món nào.

---

### 12.5 Kiểm tra Trùng Lặp Realtime Trong PASS 1B

Khi sinh batch Day, kiểm tra trùng ngay lập tức — không đợi validate sau:
```python
for new_item in batch_result:
    t_new = new_item.get("topic", "").strip().lower()
    for prev_day in all_days:
        if SequenceMatcher(None, t_new, prev_day.get("topic","").strip().lower()).ratio() >= sim_threshold:
            # Reject batch, retry với danh sách 40 tiêu đề cấm gần nhất trong prompt
            break
```

---

### 12.6 ⚠️ QUY TẮC VÀNG — Chống Phình `session.json` Gây Tràn RAM (Critical Bug)

> **Bối cảnh:** Khi tải roadmap lớn (≥ 1000 Days), mỗi lần ghi `session.json` sau 1 bài học, nếu JSON này chứa chuỗi HTML thô và raw_responses của từng bài, dung lượng sẽ tăng lên **theo cấp số cộng** và chạm mức 300–500 MB khi đến Day 5000+. Python phải serialize chuỗi 500 MB mỗi lần ghi → **Memory Spike + I/O nghẽn → tiến trình bị kill hoặc đứng máy đột ngột**.

#### Quy tắc bắt buộc khi xây dựng hệ thống session (resume state):

1. **KHÔNG BAO GIỜ** lưu `"html"`, `"raw_responses"`, hay bất kỳ trường nào chứa HTML thô vào `session.json`.
   - File HTML đã được ghi ra đĩa riêng (`001_Day1.html`). `session.json` chỉ cần lưu metadata trạng thái.

2. **Chỉ lưu các trường nhẹ** (total < 1MB cho 6000+ ngày):
   ```python
   session_data.append({
       "day": day_title,          # Tiêu đề ngày
       "completed": True,
       "followup_complete": True,
       "followup_turns": n,
       "timestamp": int(time.time() * 1000),
       # "adaptive_lesson": {...} — chỉ lưu nếu có, phải là dict nhỏ
   })
   ```
   ❌ **CẤM thêm:** `"html": html_res`, `"raw_responses": [...]`

3. **Hiển thị tiến độ chính xác theo roadmap** (không theo chiều dài session):
   - `check_auto_ai_session()` phải đếm `completed_count` từ `session.json` VÀ đồng thời đếm `roadmap_total` từ file `.md` bằng regex `\n## Day \d+[a-zA-Z]?\s*[—–-]`.
   - Hiển thị: `"✅ Đã tải: {completed_count}/{roadmap_total} ngày → Tiếp từ Day {next_day}"` thay vì `"100/100 phần"`.

4. **Đồng bộ session khi resume:** Nếu session.json chỉ chứa batch gần nhất (ví dụ 100 bài), trong khi ổ đĩa có 5972 file HTML, hãy chạy script đồng bộ:
   ```python
   # Reconstruct session từ file HTML trên đĩa + roadmap title list
   days_on_disk = {extract_day_num(f) for f in os.listdir(out_dir) if f.endswith('.html')}
   new_session = []
   for idx, title in enumerate(roadmap_days):
       if (idx + 1) in days_on_disk:
           new_session.append({"day": title, "completed": True, "followup_complete": True,
                               "timestamp": int(datetime.now().timestamp() * 1000)})
   json.dump(new_session, open(session_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
   ```

5. **Kiểm tra dung lượng `session.json`** sau mỗi lần triển khai mới:
   - Cho 6000 Days: kỳ vọng < 2 MB. Nếu > 10 MB → đang lưu thừa trường HTML.


---

## 13. Chuẩn Tối Thượng `Modular Academy V6` & Ma Trận 12 Chiều Chống Bỏ Sót Tri Thức (Zero-Gap Exhaustive Coverage — 2026+)

Khi người dùng yêu cầu một lộ trình **"đầy đủ từ cơ bản đến toàn bộ mọi thứ làm được"** (hoặc khi điểm độ khó ở Mục 6 đạt `>= 11/15` / quy mô `>= 120` ngày), Agent **BẮT BUỘC** áp dụng chuẩn **Modular Academy V6** (tham chiếu mẫu chuẩn vàng `python_academy_v6` và `javascript_academy_v6`) thay cho kiểu nhân bản khuôn mẫu V1 cũ.

### 13.1 Kiến Trúc Xuất Bản Kép (Khóa Lẻ Độc Lập + Bản Gộp Toàn Tập 1 File)
1. Tổ chức mã nguồn trong thư mục riêng `<domain>_academy_v6/`:
   - `<prefix>_academy_builder.py`: chuẩn hóa `Course -> Chapter -> Unit -> Day`, tự động khóa hợp đồng phạm vi **`UnitContract`** (`in_scope`, `already_covered_in_unit`, `next_day_preview`, `concrete_project`, `definition_of_done`, sơ đồ Mermaid `visual_spec`), làm mượt bước nhảy độ khó (`diff - prev_diff <= 1`) và chạy kiểm định tự động.
   - `courses/<id>_*.py`: chia thành **6 – 14 khóa học chuyên đề độc lập liên thông** (mỗi khóa ~25–130 ngày học tinh gọn, 0% trùng lặp).
   - `generate_<domain>_academy_v6.py`: xuất đồng thời vào `output/` cả **từng khóa lẻ** (`.v6.json`, `.md`, `.toc.md`, `.audit.md`) **VÀ 1 bản gộp toàn tập duy nhất** (`<domain>_complete_<N>d.md` + `.v6.json`) kèm `MASTER_INDEX.md` và `academy_manifest.json` để người dùng nạp thẳng 1 file vào AskCpl chạy xuyên suốt.
2. **Bảo toàn file cũ:** Không tự ý ghi đè hay xóa các file generator/roadmap thế hệ cũ đang có ở thư mục gốc của người dùng.

### 13.2 Ma Trận 12 Chiều Tự Phản Biện Độ Phủ Tri Thức (Bắt Buộc Kiểm Tra Ngay Ở Gate 1)
Trước khi trình kế hoạch cho người dùng duyệt, Agent **PHẢI tự rà soát danh sách chủ đề qua đủ 12 chiều thực chiến dưới đây** — nếu ngành đó có chiều nào thực tế tồn tại ngoài đời mà bản nháp chưa có thì **phải tự bổ sung ngay từ đầu**, không đợi người dùng hỏi *"còn thiếu gì không"*:

1. **Nền tảng số 0 & Cơ chế Vật lý/Hệ thống bên dưới (`CS0 / First Principles`):** Cách môi trường hoạt động từ gốc (vd: DNS/TCP/TLS/HTTP, đường ống dựng trang, nhị phân, phần cứng/nguyên lý cơ sở).
2. **Chuẩn Ngôn ngữ / Kỹ thuật Mới Nhất Năm Hiện Hành (`Latest Official Specs`):** Luôn tra cứu cập nhật mới nhất của năm hiện tại (vd: ECMAScript 2025/2026 `Temporal`, `Iterator Helpers`, `using`, `Float16Array`, `RegExp /v`; TypeScript 7 `tsgo`; Python 3.14/3.15).
3. **Ruột Động cơ Thực thi & Tối ưu Cực hạn (`Engine Internals & Profiling`):** Biên dịch JIT (`Ignition`/`TurboFan`), bố cục bộ nhớ (`Hidden Classes`/Inline Cache/TypedArray), Garbage Collector, điều tra rò rỉ bộ nhớ Heap Snapshot.
4. **Bản Địa Hóa Tiếng Việt & Chuẩn Quốc Tế (`Intl / i18n / Local Standards`):** Chuẩn hóa Unicode `NFC`/`NFD` chữ Quốc ngữ, sắp xếp từ điển & tách từ tiếng Việt (`Intl.Collator`, `Intl.Segmenter`), đa ngôn ngữ `ICU`/`RTL`, múi giờ IANA.
5. **Đa Hệ Sinh Thái & Đa Môi Trường Chạy (`Multi-Ecosystem & Multi-Runtime`):** Không thiên kiến một thư viện duy nhất; phải bao phủ đầy đủ các hệ sinh thái chủ lực của ngành để học xong đọc/làm được mọi dự án (vd: React/Next + Vue/Nuxt + Svelte + Solid + Angular + Astro; Node + Bun + Deno + Edge Workers).
6. **Phủ Kín Mọi Bề Mặt Thiết Bị (`All Deployment Surfaces`):**
   - Trình duyệt Web (`PWA` Offline-First + `Local-First` `CRDT`/`SQLite WASM`)
   - Máy chủ / Đám mây / Điện toán biên (`Edge`)
   - Thiết bị di động (`iOS`/`Android`) & **Super-App Mini-Apps (`Zalo Mini App`, `Telegram Mini Apps`)**
   - Máy tính để bàn (`Electron` bảo mật sandbox, `Tauri v2` siêu nhẹ) & Công cụ dòng lệnh (`CLI` / `TUI`)
   - **Smart TV phòng khách (`Tizen` / `webOS` điều hướng phím cứng `LRUD`)**
   - **Phần cứng, Ngoại vi & `IoT` (`WebSerial`, `WebBluetooth`, `WebHID`, `WebMIDI`, `ESP32`/`MQTT`)** — luôn kèm phương án mô phỏng phần mềm để ai cũng tự kiểm thử được.
7. **Công Cụ Mở Rộng, IDE, Trình Biên Dịch & Tự Động Hóa Văn Phòng (`Tooling, Compilers & Host Scripting`):**
   - Tiện ích trình duyệt (`Chrome/Edge Extension Manifest V3` tương thích CSP)
   - **Tiện ích trình soạn thảo (`VS Code Extension`) + Máy chủ ngôn ngữ (`LSP`) + `Tree-sitter`**
   - Tự viết trình biên dịch (`Lexer → Pratt Parser → AST → Bytecode VM`), plugin `AST` (`ESLint`/`Babel`/`Vite`), kịch bản di trú mã tự động (`Codemods`) và đường ống tài liệu (`Unified`/`MDX`)
   - **Tự động hóa Văn phòng & Thiết kế thực dụng:** `Google Apps Script` (Sheets/Docs/Gmail), `Microsoft Office Add-ins` (`Office.js` Excel/Word), `Figma Plugin API`, và thu thập dữ liệu web lịch sự (`Crawlee`).
8. **Truyền Thông Thời Gian Thực, Đa Phương Tiện, Đồ Họa 3D/GPU, Văn Phòng Cộng Tác & Bản Đồ `GIS`:**
   - Gọi hình/thoại/truyền tệp `WebRTC` (`P2P` & `SFU`), truyền phát phim thương mại `OTT` (`HLS`/`LL-HLS`, bảo vệ bản quyền `EME DRM`), xử lý khung hình phần cứng `WebCodecs`/`FFmpeg.wasm`, âm thanh số `Web Audio`/`AudioWorklet`
   - Ứng dụng cộng tác phức tạp (Soạn thảo cấu trúc `ProseMirror`/`TipTap`, Bảng trắng vô cực `R-Tree`, Bảng tính công thức `DAG`, Xuất & đóng dấu tọa độ chính xác trên `PDF`/`Excel`/`Word`)
   - Phân tích dữ liệu lớn dạng cột (`Apache Arrow`, `DuckDB-WASM` đọc `Parquet`), trực quan hóa (`D3`/`ECharts`), bản đồ số `Web GIS` (`MapLibre`/`PMTiles`/`Turf.js`/`Deck.gl`), đồ họa 3D/Shaders (`Three.js`/`WebGPU` `WGSL`) & Game nhiều người chơi (`Authoritative Netcode`).
9. **Nghiệp Vụ Tài Chính (`FinTech`), `Multi-Tenant SaaS` & Phòng Thủ Bảo Mật Chủ Động (`OWASP`):**
   - Toán tiền tệ đơn vị nguyên `BigInt`, **Sổ cái kế toán kép bất biến (`Double-Entry Ledger` ghi rõ chuẩn mực/năm hiệu lực)**, khóa lũy đẳng `Idempotency-Key`, tích hợp cổng thanh toán quốc tế (`Stripe`) **và chuẩn mã QR thanh toán nội địa (`EMVCo / VietQR` `CRC16` + đối soát Webhook `HMAC`)**.
   - Kiến trúc `Multi-Tenant SaaS` (`PostgreSQL RLS`, phân quyền quan hệ `ReBAC` kiểu Google Zanzibar, nhật ký nối băm, quy trình bền vững `Durable Workflows`).
   - Mật mã đầu-cuối `E2EE` (`Web Crypto`), xác thực không mật khẩu `Passkeys`/`WebAuthn` và phòng thủ `OWASP` (`Trusted Types` CSP, chống `CSRF`/`SSRF`/`Prototype Pollution`).
10. **Tháp Kiểm Thử, Bắn Tải & Quan Sát Thực Địa (`Verification, Load Testing & Observability`):**
    - Unit, Giả lập mạng (`MSW`), E2E (`Playwright`), **Property-Based (`fast-check`)**, **Kiểm thử Đột biến (`Mutation Testing`)**, **Kiểm thử chịu tải (`Grafana k6`)**, Truy vết phân tán (`OpenTelemetry`) và **tự viết `RUM` / Error SourceMap SDK kiểu Sentry**.
11. **Biên Giới AI, Mã Máy Nhúng & Mật Mã Xác Thực (`AI/LLM, WASM/Native & Applied Cryptography`):**
    - Suy luận AI chạy thẳng phía khách không tốn máy chủ (`WebLLM`/`Transformers.js` trên `WebGPU`), `Hybrid RRF RAG` có trích dẫn nguồn, đồ thị đa tác tử (`LangGraph`), **tự xây máy chủ chuẩn `MCP`**, `AI Evals`, nhúng mã máy (`Rust`/`C++` `WebAssembly SIMD`) và mật mã học/dApp/bằng chứng không tiết lộ (`ZK-SNARK`) trên mạng thử nghiệm cục bộ.
12. **Phòng Lab Tự Chế Từ Con Số 0 (`Build-From-Scratch`) & Đại Đồ Án Liên Ngành 25 Ngày (`Mega Capstone`):**
    - Luôn có chương tự tay chế tạo lại các động cơ nền tảng (0 thư viện ngoài) để thấu hiểu bản chất, cộng thêm mini-capstone cuối mỗi khóa lẻ và **1 Đại Đồ Án Tốt Nghiệp 25 ngày** ở cuối khóa cuối cùng hợp nhất toàn bộ các khóa trước đó.

### 13.3 Quy Tắc Hạt Mịn Nguyên Tử (Cấm Nhồi Nhét Đa Công Nghệ Lớn Vào Chung 1 Ngày)
- Mỗi ngày học (~60 phút) chỉ tập trung giải quyết **1 cơ chế / công nghệ / thành phần kiến trúc mạch lạc** gắn với **1 sản phẩm thực hành kiểm chứng riêng (`concrete_project`)**.
- **CẤM** nhồi 3–4 mảng công nghệ lớn rời rạc (ví dụ gộp chung `Docker + Kubernetes + Cloudflare Durable Objects` hay `Solana + IPFS + ZK-SNARK` vào 1 ngày duy nhất) làm bài giảng bị nông; hãy tách thành các ngày độc lập trong cùng một `Unit`.

### 13.4 Tiêu Chuẩn Cổng Kiểm Định Bắt Buộc (`Health Score 100/100 · 0 Error · 0 Warning`)
Trước khi báo hoàn thành bất kỳ bộ giáo trình V6 nào, phải chạy kiểm định tự động đạt **100% PASS**:
1. **Điểm sức khỏe `100/100` (`0E / 0W`)** cho **tất cả các khóa lẻ VÀ bản gộp toàn tập**, `cross_course_duplicate_errors == 0`, `mojibake == 0`.
2. **Tránh từ khóa kích hoạt cảnh báo:**
   - Không mở đầu tiêu đề hay sản phẩm đầu ra bằng cụm từ chung chung (`"Tìm hiểu..."`, `"Nghiên cứu..."`, `"Tổng quan..."`, `"Giới thiệu chung..."`) → tránh `W_VAGUE_SCOPE`.
   - Không viết tuyên bố chứng nhận giả/tuyệt đối (`"an toàn tuyệt đối"`, `"đảm bảo 100% an toàn"`, `"đạt chuẩn ISO/ASTM..."`) → tránh `W_SAFETY_RISK`.
   - Với chủ đề Bảo mật / Blockchain / Phần cứng điện tử: luôn đóng khung theo góc độ **phòng thủ chủ động (`OWASP`), mạng mô phỏng cục bộ miễn phí (`localhost`) và mạch điện một chiều mức thấp 3.3V/5V có cảnh báo bảo hộ trong `risk_flags`** → đảm bảo Web AI giảng chi tiết 100% không bị từ chối chính sách (`W_POLICY_REFUSAL`).
   - Với chủ đề Kế toán / Thuế / Sổ cái tài chính: luôn ghi rõ chuẩn mực và năm hiệu lực (vd: `chuẩn IFRS năm 2026` hoặc văn bản hiện hành) → tránh `W_JURISDICTION_DATE`.
   - Đặt 4 từ khóa đầu tiên (`keywords[:4]`) đặc trưng riêng cho từng bài (nhất là giữa các bài Capstone của khóa lẻ và Đại Đồ Án cuối học viện) để tránh cảnh báo trùng khái niệm `W_DUP_CONTENT`.


---

## 14. Quy Chuẩn Kiểm Toán Định Mức Hệ Sinh Thái, Độ Dàn Trải & Chống Nhồi Nhét (`Ecosystem Floor & Strict Pacing Gate` — v2.2.3+)

> **Bài học kiến trúc thực chứng:** Một giáo trình dù đạt 0% trùng lặp và có mặt từ khóa của nhiều công nghệ nhưng vẫn **thất bại về mặt sư phạm** nếu ép cả một hệ sinh thái lớn vào 1–2 ngày (ví dụ nhồi `Vue + Svelte + Angular + Solid + Astro` vào vài bài, hoặc nhét 6–8 API rời rạc vào chung 1 tiêu đề 60 phút), thiếu vùng đệm nhập môn cho người học từ con số 0, hoặc để toàn bộ các ngày đồng loạt rơi vào `lesson_type = "concept"`.

Trước khi chốt kế hoạch hoặc xuất bản bất kỳ roadmap nào (dù qua pipeline tự động của `AskCpl` hay qua bộ sinh `*_academy_v6`), **BẮT BUỘC** đi qua 4 cổng kiểm toán định lượng dưới đây:

### 14.1 Cổng 1 — Rà Soát Chéo Bề Rộng Tính Năng Ngành Thực Chiến (Pre-Approval Feature Audit)
Không bao giờ chỉ dựa vào trí nhớ tổng quát; phải đối chiếu trực tiếp với nhu cầu tuyển dụng và sản xuất thực tế của ngành đó:
1. **Lớp nền tảng đồng hành bắt buộc:** Ví dụ học JavaScript làm Web từ con số 0 bắt buộc phải có chương nền tảng đầy đủ cho `HTML5 Ngữ Nghĩa` + `CSS3 Hiện Đại` (`Box Model`, `Flexbox`, `Grid`/`Subgrid`, `Container Queries`, `@layer`, `:has()`) và tư duy giải quyết vấn đề / gỡ lỗi từng bước trước khi vào bất đồng bộ hay framework.
2. **Định mức ngày tối thiểu theo từng hệ sinh thái lớn (`Ecosystem Day Floor`):**
   - Ngôn ngữ / Nền tảng cốt lõi từ số 0 (`HTML/CSS + Core Language + Engine + Browser/OS + DSA`): **`110 – 150` ngày**.
   - Hệ thống kiểu nâng cao + Kiến trúc (`Clean/Hexagonal/DDD/CQRS`) + `RxJS` + Monorepo/Bundlers + Tháp Kiểm thử 7 tầng (`Unit`, `MSW`, Hợp đồng `Pact`, `Playwright` + `axe-core`, `fast-check`, Đột biến `Stryker`, `k6`, `RUM SDK`): **`75 – 95` ngày**.
   - Mỗi Framework chính thức độc lập (`React/Next`, `Vue/Pinia/Nuxt`, `Svelte 5/SvelteKit`, `Angular Signals`, `Astro/Solid/Qwik/Lit/MFE`): phải có cụm bài riêng biệt đủ chiều sâu (**`15–28` ngày** cho hệ chủ lực, **`6–16` ngày** cho từng hệ sinh thái lớn còn lại) kèm `Headless UI` (`Radix`/`shadcn`), kéo-thả (`dnd-kit`), `Storybook` và `SEO Kỹ thuật` (`JSON-LD`, Sitemap lớn, ảnh OG động).
   - Backend & Hạ tầng sản xuất: tách bạch rõ đa Runtime, mạng tầng thấp + `API Gateway`, 4+ Frameworks/Giao thức, CSDL đa mô hình (`PostgreSQL`, `MySQL InnoDB`, `MongoDB`, `Redis Lua/Singleflight`, OLAP `ClickHouse`/`TimescaleDB`, tìm kiếm tiếng Việt `Meilisearch`, `S3`/`Supabase`), Bảo mật (`E2EE`, `Passkeys`, `Better Auth`, `OWASP`), Nghiệp vụ kiếm tiền (`Headless CMS`, `E-Commerce` SKU/Tồn kho/Khuyến mãi, Thông báo đa kênh, `FinTech` Sổ cái kép + `VietQR`/`Stripe`), Quy trình bền vững (`Temporal.io`) và Vận hành (`Linux`/`systemd`/`Nginx`/`Caddy`, `Docker`, `K8s`, `Cloudflare Durable Objects`, Hạ tầng `IaC` bằng mã như `SST v3`/`Pulumi`): **`110 – 140` ngày**.
   - Các khóa chuyên sâu (Đồ họa `Canvas 2D`/Media/OTT/Collab/GIS; Game 2D/3D/`WebGPU`/Netcode; Mobile/Super-App/Desktop/CLI/IoT; Extension/IDE `LSP`/Compiler `AST`/Văn phòng; AI `WebLLM`/RAG/`MCP` Server+Client/`WASM`/`ZK` + Đại Đồ Án 25 ngày): **`55 – 85` ngày/khóa**.
3. **Tổng ngân sách ngày hợp lý:** Một Học viện Toàn diện phủ 100% một ngôn ngữ hệ sinh thái lớn (như Python hoặc JavaScript/TypeScript) cần **`650 – 900` ngày học nguyên tử** (tương ứng hàm `estimate_topic_day_floor()` trong `curriculum_schema.py`). Tuyệt đối không nén ép xuống 300–400 ngày bằng cách gộp bừa 3–5 công nghệ vào 1 bài.

### 14.2 Cổng 2 — Luật Chống Nhồi Nhét Cấp Ngày (`1 Ngày = 1 Khái Niệm/Cơ Chế Nguyên Tử`)
- Trong 1 buổi học `60` phút, học viên chỉ có thể hấp thụ sâu và tự code hoàn chỉnh **1 cơ chế / thành phần / công cụ duy nhất**.
- **Ngưỡng kiểm tra tự động (`strict_pacing=True` trong `curriculum_auditor.py`):**
  - Mọi bài học thường (không phải `review` hay `capstone`, thời lượng `<= 60` phút) chỉ được chứa **tối đa `4` cụm ký hiệu kỹ thuật trong dấu backtick (`` `...` ``)** trên tiêu đề và **tối đa `5` gạch đầu dòng mục tiêu con (`details`)**.
  - Nếu tiêu đề có `>= 5` cụm `` `API/Công cụ` `` (ví dụ gộp `` `PostgreSQL` `` + `` `B-Tree` `` + `` `GIN` `` + `` `JSONB` `` + `` `EXPLAIN ANALYZE` `` + `` `Keyset` `` trong 1 ngày) → bộ kiểm toán lập tức bắn cảnh báo **`W_DIFFICULTY_SPIKE`** buộc tách thành 2–3 ngày nối tiếp nhau (`Phần 1`, `Phần 2`, `Phần 3`).

### 14.3 Cổng 3 — Đường Cong Độ Khó & Nhịp Điệu Đa Dạng Sư Phạm (`Pacing & Lesson-Type Balance`)
1. **Vùng đệm nhập môn (`Beginner Ramp L1 + L2 >= 18%`):**
   - Với mọi lộ trình đi từ con số 0 có quy mô `>= 120` ngày, tổng số bài ở mức độ khó `Level 1` và `Level 2` phải đạt **tối thiểu `18% – 25%` tổng số ngày** (cả ở chương mở đầu lẫn các bài khởi động mỗi khi bước sang một hệ sinh thái/mô hình mới ở các khóa sau). Nếu `< 18%` → cảnh báo **`W_PACING_IMBALANCE`**.
   - Bước nhảy độ khó giữa 2 ngày liên tiếp không vượt quá `+1` bậc (`diff[i] - diff[i-1] <= 1`).
2. **Phân bổ 6 loại hình bài học (`lesson_type` — Cấm 100% `concept` đơn điệu):**
   - Mỗi `Unit` phải luân chuyển nhịp nhàng qua các kiểu bài: `concept` (tư duy/cơ chế) → `worked_example` (mổ xẻ ca mẫu hoàn chỉnh) → `lab_practice` (tự tay chế tạo mô-đun/dịch vụ) → `pitfalls_debug` (bắt bệnh hiệu năng/bảo mật/rò rỉ thực tế) → `review` (ôn tập tích lũy cuối chương) → `capstone` (đồ án tích hợp).
   - Tổng tỷ lệ thực hành (`worked_example + lab_practice + pitfalls_debug`) phải đạt **`>= 50%`** (ngưỡng sàn kiểm toán nghiêm ngặt `>= 35%`).
   - Trong pipeline tự động (`AskCpl.py` + `roadmap_discovery.py`), bắt buộc truyền nguyên vẹn `lesson_type` và `difficulty_level` từ `PASS 1A.5` (`Unit Blueprint`) sang `PASS 1B` để `normalize_curriculum` không gán mặc định tất cả thành `"concept"`.

### 14.4 Cổng 4 — Vệ Sinh Tệp Cũ & Đồng Bộ Ngay `Dldata` Offline Studio
- Khi thay đổi tổng số ngày `<N>` của Học viện V6, builder phải **tự động dọn sạch các tệp bản gộp cũ** (`<domain>_complete_<oldN>d.*`) trong `output/` để tránh người dùng nạp nhầm bản cũ.
- Nếu thư mục khóa học đã có `Dldata/` (Offline Knowledge Studio), trình sinh phải gọi đồng thời `save_curriculum(dldata_dir / "data" / "curriculum.json", unified_cur)` và `export_offline_studio(dldata_dir, curriculum=unified_cur)` để cập nhật cả `curriculum.json` lẫn `course_manifest.json` sang số ngày mới (bảo toàn nguyên vẹn mọi bài học `data/days/day_XXXX.json` đã tải nếu có).

---

## 15. Kiến Trúc 5+1 Khuôn Giáo Trình Chuẩn & Chốt Chặn V6 (`5+1 PEDAGOGY_TRACKS` — Bắt Buộc Số 1)

TUYỆT ĐỐI KHÔNG dùng chung một khuôn kỹ thuật (9 mục IT, `Input → Output`, Mermaid, Review/Capstone luyện thi) cho mọi ngành nghề. Trước khi tạo bất kỳ Roadmap/Học viện V6 nào, **BẮT BUỘC** gán đúng 1 trong **6 khuôn (`pedagogy_mode`)** sau:

| # | Mã Track (`pedagogy_mode`) | Nhóm ngành gộp / tách | Cấu trúc bài học chuẩn | Cổng kiểm định & Trải nghiệm đọc |
| :-: | :--- | :--- | :--- | :--- |
| **1** | `code_software` | Code, Lập trình, AI/LLM, Game Engine, RE, SQL/VBA | 9 mục kỹ thuật (`Input→Output`, Mermaid, Code chạy thật, Labs, Flashcards) | `hands_on >= 35%`, Review + Capstone, Studio Kỹ thuật |
| **2** | `literary_anthology` | Văn học, Truyện kể, Điển tích, Triết học, Bác học, Thần thoại, Cổ tích, Ngụ ngôn, Tiếu lâm *(tách khỏi IT)* | **Sách Văn Học & Bàn Trà (4 mạch):** `STORY` (60–65% truyện sống động có đối thoại + `plot_anchors`) → `REFLECTION` (lời bình văn xuôi trầm lắng) → `WISDOM` (câu bất hủ + đối ứng Đông–Tây) → `CONVERSATION` (gieo ý tự nhiên). **CẤM** `Input→Output`, Mermaid, Bài tập, ngày Ôn thi/Capstone! | Literary Audit (`0%` trùng truyện, không ép `hands_on`/Review), **tự bật Book Mode** (Sepia/Serif) |
| **3** | `craft_engineering` | Cơ khí, Điện tử, DIY, Đồ chơi STEM, Ẩm thực, Thể hình *(tách khỏi văn học)* | Nguyên lý vật lý → Thông số thật (`mm`, `°C`, `V/A`, PPE) → Quy trình từng bước → Lỗi hỏng & nghiệm thu | Bắt buộc thông số thật + bảo hộ PPE |
| **4** | `business_finance` | **Gộp:** Kế toán, Thuế, Quản trị, Kinh doanh, Đầu tư & **Tính toán Lời – Lỗ** | Cơ chế dòng tiền → **Bảng Tính Lời–Lỗ / Định Khoản số liệu thật** → **Case Study 1 Thắng vs 1 Thua lỗ** → Bẫy tài chính & năm hiệu lực luật | Bắt buộc số liệu thật + khuyến cáo tham khảo (không thay thế tư vấn đầu tư/pháp lý) |
| **5** | `esoteric_divination` | **Tách riêng:** Tử Vi, Bát Tự, Kinh Dịch, Kỳ Môn, Phong Thủy, Nhân Tướng, Tarot, Chiêm tinh, Xem bói, Tâm linh | Tâm pháp & Ký hiệu học → Quy tắc an sao/lập quẻ + Bảng tra cứu → **Ca Luận Giải Mẫu Giả Lập (`READING_CASE`)** → Đối chiếu trường phái & ranh giới đạo đức | Khung khảo cứu cổ học – tâm lý biểu tượng (không ép Mermaid/IT, cấm mê tín cực đoan/y khoa) |
| **6** | `language_immersion` | Ngoại ngữ Anh / Nhật / Trung / Hàn | Chuẩn 7 ngày / Unit (Vocab → Grammar → Phonetics/Kanji → Read → Listen → Shadowing → Review) | Chuẩn đa kỹ năng ngôn ngữ |

### 15.1 Gate A — Đóng Khung Học Thuật Văn Hóa – Lịch Sử – Cổ Học (`Academic Cultural Framing`)
- Áp dụng cho cả `literary_anthology` (bi kịch danh dự như *Nhị đào sát tam sĩ*, *Socrates*, *Khuất Nguyên*, Grimm nguyên bản) và `esoteric_divination` (Tử Vi, Kinh Dịch, xem bói, Tarot): đặt khung **văn học so sánh / lịch sử tư tưởng / khảo cứu cổ học – tâm lý biểu tượng** (`non-endorsement framing`) để Web AI 0-API không từ chối (`W_POLICY_REFUSAL`) và `curriculum_auditor.py` không bắt nhầm `W_SAFETY_RISK`.

### 15.2 Gate B — Đúng Giọng Văn Từng Track & Neo Cốt Truyện (`plot_anchors`)
- Với `literary_anthology`: cấm câu khuôn mẫu máy móc kiểu *"Khung Giải Phẫu 5 Tầng"*, *"Input → Output"* hay gạch đầu dòng tóm tắt; các điển tích dễ bị AI kể sai chi tiết bắt buộc phải gắn `plot_anchors` ngay trong day spec (ví dụ *Trạng Quỳnh Mầm Đá* dọn cơm nguội chấm tương đại phong, không ăn cục đá).

### 15.3 Gate C — Chốt Chặn Kỹ Thuật V6 & Đồng Bộ `dldata` (`Release Gate`)
1. **`strict_pacing=True`:** Đạt **`Health 100/100 · 0 Errors · 0 Warnings · 0 Infos`**, `mojibake == 0`.
2. **Quét trùng lặp liên thư viện (`DedupIndex`):** `0%` xung đột với toàn bộ Học viện V6 trong `thuvien_giaotrinh_v6/library_manifest.json`.
3. **Giả lập hậu kiểm (`Post-Gen Dry-Run`):** Chạy `audit_lesson_content` đạt `0` lỗi chặn.
4. **Đăng ký & Khởi tạo `dldata/` (hoặc `dldata_book/`):** Cập nhật `library_manifest.json`, `LIBRARY_INDEX.md`, `ready_to_load/` và đồng bộ Offline Studio (`export_offline_studio`, tự bật Book Mode nếu là văn học/cổ học).
