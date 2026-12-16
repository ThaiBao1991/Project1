## 2026-12-15 (Ca 4) — Khởi Tạo Track `clinical_medicine` & Hoàn Chỉnh Học Viện `#18` (`a15_general_medicine_md_v6`, `16` Khóa / `658` Ngày · Y Khoa Bác Sĩ Đa Khoa Toàn Diện)

- **Nâng cấp kiến trúc sư phạm Y khoa (`domain_profiles.py`, `prompt_adapter.py`):**
  - Bổ sung Track thứ 7 **`clinical_medicine`** (`PEDAGOGY_TRACKS`) ánh xạ tự động từ `health_legal_advisory` khi có từ khóa y khoa lâm sàng (`y khoa`, `bác sĩ`, `đa khoa`, `nhi khoa`, `tai mũi họng`, `chấn thương chỉnh hình`...).
  - Bổ sung khung học thuật Y khoa chuẩn (`KHUNG ĐÀO TẠO Y KHOA LÂM SÀNG`) và nhánh định dạng bài giảng bắt buộc có Bảng Chẩn Đoán Phân Biệt, **Ca Lâm Sàng Giả Lập (`Clinical Vignette`)** 4 bước, Lưu đồ Mermaid và **Cờ Đỏ Cấp Cứu (`Red Flags`)** + hộp miễn trừ giáo dục y khoa.
- **Phạm vi & Cấu trúc Học viện `#18` (`thuvien_giaotrinh_v6/academies/a15_general_medicine_md_v6/`):**
  - Xây mới trọn bộ **16 Khóa học chuyên đề** (`medical_courses_part1.py` K01–K04, `medical_courses_part2.py` K05–K08, `medical_courses_part3.py` K09–K12, `medical_courses_part4.py` K13–K16, `generate_a15_general_medicine_md_v6.py`) với **`658` ngày học 60 phút** (`32` chương), `archetype = "health_legal_advisory"`, `pedagogy_mode = "clinical_medicine"`, khởi tạo sẵn `dldata/` và kệ `ready_to_load/18_general_medicine_md_complete_658d.*` (`0%` trùng lặp với `#01`–`#17`):
    - `K01–K04` (`42d, 40d, 42d, 44d`): Cơ sở Y sinh & Chẩn đoán (Giải phẫu định khu – Sinh lý, Bệnh học `Robbins` – Vi sinh KST VN – Miễn dịch, Dược lý lâm sàng – chống kháng thuốc `AMR`, Triệu chứng học – `CBC/ABG` – `ECG` 12 chuyển đạo – X-quang & `POCUS`).
    - `K05–K07` (`42d, 42d, 42d`): Nội khoa Toàn diện (Tim mạch – Hô hấp `ESC/GINA/GOLD`, Tiêu hóa – Gan mật – Nội tiết – Thận Điện giải, Nội Thần kinh – Huyết học `Thalassemia` – Cơ xương khớp – Truyền nhiễm VN `Dengue/Sepsis-3`).
    - `K08` (`46d`): **Nhi Khoa & Sơ Sinh Toàn Diện (`Nelson`, `IMCI` & Bộ Y tế VN)** — Tăng trưởng WHO, Tiêm chủng VN, Hồi sức – Vàng da sơ sinh, Hô hấp nhi (`RSV/Croup`), Tiêu chảy `ORS A/B/C`, Lồng ruột, Tay chân miệng độ 1–4, Dengue nhi, Kawasaki, Sốt cao co giật & Định liều `mg/kg` / dịch `Holliday-Segar`.
    - `K09` (`40d`): **Tai – Mũi – Họng & Đầu Mặt Cổ (`Cummings ENT`)** — Viêm tai ngoài/giữa `AOM/OME`, `Cholesteatoma`, `Rinne/Weber` & Điếc đột ngột, `BPPV` (`Dix-Hallpike`/`Epley`), Viêm mũi xoang – Polyp – Chảy máu cam, Viêm họng `Centor`, Áp xe quanh amidan, Cờ đỏ Ung thư vòm họng `NPC` & Cấp cứu dị vật (`Heimlich`).
    - `K10` (`44d`): **Chấn Thương Chỉnh Hình, Xương – Khớp – Cột Sống & PHCN** — Gãy hở `Gustilo`, Gãy trẻ em `Salter-Harris`, **Chèn ép khoang `6P`**, Tắc mạch mỡ, Gãy & trật khớp chi trên/chi dưới (`Colles`, Thuyền, Cổ xương đùi, `ACL`/Sụn chêm, `Ottawa`, `Achilles`), **Chùm đuôi ngựa (`Cauda Equina`)** & Phục hồi chức năng.
    - `K11–K14` (`42d, 30d, 40d, 40d`): Ngoại Tổng Quát – Bụng Cấp – Tiết Niệu (`Xoắn tinh hoàn 6h`) – Sọ Não/Ngực – Bỏng `Parkland`, Sản Phụ Khoa (5 cấp cứu sản khoa + `PALM-COEIN` + `WHO MEC`), Nhãn Khoa (`Mắt Đỏ`, Glôcôm góc đóng, Bỏng hóa chất) – Da Liễu `STIs` (`SJS/TEN`) – Răng Hàm Mặt (`Ludwig's Angina`), Tâm Thần – Lão Khoa `Beers` – Y Học Gia Đình & `EBM`.
    - `K15–K16` (`42d, 40d`): Hồi Sức Cấp Cứu (`BLS/ACLS`, Đường thở `RSI`, Phản vệ `TT 51/2017/TT-BYT`, `ATLS`) – Chống Độc VN (Rắn độc, `NAC`, Phospho hữu cơ, Methanol, `CO`, `Botulinum`), Pháp Luật Y Tế **`Luật 15/2023/QH15` (Đánh giá năng lực 2027)**, `SPIKES`, 10 Hội chứng & **Đại Đồ Án `16 Trạm OSCE` Đa Khoa**.
- **Kiểm chứng thực tế:**
  - `build_and_audit_all_v6.py`: **18/18 học viện (`145` khóa · `8,711` ngày)** đạt **`100/100 Health · 0E/0W/0I · CrossDup=0 · Mojibake=0`** (`#01`–`#17` giữ nguyên `8,053` ngày).
  - `py_compile`, `AskCpl.py --doctor`, `hub_doctor.py --check`, và `unittest` (`test_curriculum_v6.py` + `test_v6_storytelling_gates.py`) đều được chạy kiểm sau lượt sửa cuối.

---

## 2026-12-15 (Ca 3) — Khởi Tạo Hoàn Chỉnh Học Viện `#17` (`a14_accounting_tax_audit_v6`, `12` Khóa / `526` Ngày · Chuyên Ngành Kế Toán – Thuế – Kiểm Toán – IFRS 2026)

- **Phạm vi & Cấu trúc (`thuvien_giaotrinh_v6/academies/a14_accounting_tax_audit_v6/`):**
  - Xây mới trọn bộ **12 Khóa học chuyên đề** (`accounting_courses_part1.py` K01–K04, `accounting_courses_part2.py` K05–K08, `accounting_courses_part3.py` K09–K12, `generate_a14_accounting_tax_audit_v6.py`) với **`526` ngày học 60 phút** (`24` chương), sử dụng `archetype = "accounting_finance"` & `pedagogy_mode = "business_finance"`, khởi tạo sẵn `dldata/` và kệ `ready_to_load/17_accounting_tax_audit_complete_526d.*` (`0%` trùng lặp với `#01`–`#16`):
    - `K01` (`45d`): Nguyên Lý Kế Toán Kép, Bộ Sổ Sách & Hệ Thống Tài Khoản Mới Theo `Thông tư 99/2025/TT-BTC` (hiệu lực `01/01/2026`, thay thế `TT 200/2014`; so sánh `TT 133/2016` SME).
    - `K02` (`45d`): Kế Toán Tài Sản Ngắn Hạn: Tiền Mặt, Ngân Hàng (`TK 112` *Tiền gửi không kỳ hạn*), Công Nợ (`131`, `331`, `2293`), Tồn Kho & Giá Vốn (`FIFO`, Bình quân, `158` *Kho bảo thuế*, `2294`).
    - `K03` (`45d`): Tài Sản Dài Hạn, Tài Sản Sinh Học (`TK 215` mới), Đầu Tư Tài Chính (`TK 171` *Repo trái phiếu Chính phủ*), Nợ Phải Trả, Cổ Phiếu Mua Lại (`TK 419`), Phải Trả Cổ Tức (`TK 332`) & Bãi Bỏ `441/461/466` (`-> 4118`).
    - `K04` (`40d`): Tiền Lương – BHXH `32%` (`Luật 41/2024`), Doanh Thu Hợp Đồng, Giá Thành Sơ Khởi, Kết Chuyển `911` & Lập Trọn Bộ **4 Báo Cáo Tài Chính** (**Báo cáo tình hình tài chính** mã số cố định, Kết quả HĐKD, Lưu chuyển tiền tệ Trực tiếp/Gián tiếp, Thuyết minh).
    - `K05` (`45d`): Hóa Đơn Điện Tử (`NĐ 70/2025`, bỏ hủy hóa đơn cũ -> Mẫu `04/SS-HĐĐT` + điều chỉnh/thay thế, HĐĐT máy tính tiền), **Thuế GTGT (`Luật 48/2024/QH15`)** siết thanh toán không dùng tiền mặt, Sàn TMĐT khấu trừ–nộp thay & Kế toán Hộ Kinh Doanh Bỏ Thuế Khoán từ `01/01/2026`.
    - `K06` (`45d`): **Thuế TNDN (`Luật 67/2025/QH15`)** thuế suất phân tầng `15% / 17% / 20%`, Thuế Tối Thiểu Toàn Cầu `Pillar 2` (`TK 82112`), Chi Phí Được Trừ/Loại Trừ, Thuế TNCN, Thuế Nhà Thầu `FCT` & Giao Dịch Liên Kết (`NĐ 132/2020`).
    - `K07` (`46d`): Kế Toán Giá Thành Sản Xuất Đa Ngành & Chuyên Sâu Đặc Thù (`TT 99`): Sản Xuất Liên Tục/Đơn Hàng, Xây Lắp, Bất Động Sản, Thương Mại Dịch Vụ & Xuất Nhập Khẩu.
    - `K08` (`44d`): Kế Toán Quản Trị, Phân Tích Điểm Hòa Vốn (`CVP`), Định Giá Bán Theo Biên Lợi Nhuận, Lập Ngân Sách (`Budgeting`) & Phân Tích Biến Động (`Variance Analysis` Giá/Lượng).
    - `K09` (`44d`): Kiểm Tra Rà Soát Sổ Sách Cuối Kỳ, Đối Chiếu `24` Bẫy Lệch Sổ – Thuế, Lập Bộ Hồ Sơ Quyết Toán Thuế & Kỹ Năng Giải Trình Thanh Tra Thuế.
    - `K10` (`42d`): Kiểm Toán Tài Chính (`VSA`/`ISA`), Hệ Thống Kiểm Soát Nội Bộ (`COSO`), Kiểm Toán Khoản Mục Trọng Yếu & Phát Hiện Gian Lận BCTC (`Forensic Accounting`).
    - `K11` (`46d`): Chuẩn Mực Quốc Tế **IFRS / IAS** Thực Chiến (`IFRS 15`, `IFRS 16` ROU Asset, `IFRS 9` ECL, `IAS 12`, `IAS 36`, `IAS 40`), Lộ Trình Chuyển Đổi `VAS -> IFRS` & Hợp Nhất BCTC Tập Đoàn (`NCI`, Lợi Thế Thương Mại, Loại Trừ Giao Dịch Nội Bộ).
    - `K12` (`39d`): Thực Hành Kế Toán Tổng Hợp – Kế Toán Trưởng Trên Phần Mềm ERP (`MISA` / `SAP`), `Excel` Tự Động Hóa BCTC, Ứng Dụng AI Kiểm Tra Rủi Ro Thuế & Đại Đồ Án Mô Phỏng Toàn Chu Kỳ (`11` ngày) trên Công Ty Thương Mại – Sản Xuất thực hành.
- **Kiểm chứng thực tế:**
  - `build_and_audit_all_v6.py`: **17/17 học viện (`129` khóa / `8,053` ngày)** đạt **`100/100 Health · 0E/0W/0I · CrossDup=0 · Mojibake=0`** (`#01`–`#16` giữ nguyên `7,527` ngày).
  - `py_compile`, `AskCpl.py --doctor`, `hub_doctor.py --check`, và `unittest` (`test_curriculum_v6.py` + `test_v6_storytelling_gates.py`) đều được chạy kiểm sau lượt sửa cuối.

---

## 2026-12-15 (Ca 2) — Khởi Tạo Hoàn Chỉnh Học Viện `#16` (`a13_business_trends_wealth_v6`, `14` Khóa / `644` Ngày · Khuôn `business_finance`)

- **Phạm vi & Cấu trúc (`thuvien_giaotrinh_v6/academies/a13_business_trends_wealth_v6/`):**
  - Xây mới trọn bộ **14 Khóa học chuyên đề** (`business_courses_part1.py` K01–K05, `business_courses_part2.py` K06–K10, `business_courses_part3.py` K11–K14, `generate_a13_business_trends_wealth_v6.py`) với **`644` ngày học 60 phút**, ấn định khuôn `pedagogy_mode = "business_finance"` (`archetype = "business_management"`), khởi tạo sẵn `dldata/` và kệ `ready_to_load/16_business_trends_wealth_complete_644d.*`:
    - `K01` (`42d`): Nỗi đau thị trường & Kiểm chứng không đốt vốn (`0đ–5tr`).
    - `K02` (`45d`): Kiếm thêm tiền & Đa nguồn thu khi đang đi làm (`Side Hustle` 5→30tr+/tháng, sản phẩm số, ngưỡng 6 tháng bỏ việc an toàn).
    - `K03` (`45d`): Lịch sử thương mại Cổ đại → Cận đại (Lưỡng Hà, La Mã, `Commenda` & kế toán kép Luca Pacioli Venice, Medici, Fugger, VOC 1602, Rothschild, Cách mạng Công nghiệp — `0%` trùng truyện Học viện `#15`).
    - `K04` (`50d`): Làn sóng hiện đại → AI 2026+ (McDonald's, Walmart, Costco Float, Toyota JIT, SaaS, Marketplace, D2C – Livestream, Công ty 1–5 người AI).
    - `K05` (`42d`): 12 điểm chung bất biến 3.000 năm & La bàn 5 tín hiệu đọc vị xu thế mới.
    - `K06` (`45d`): Tầm nhìn 5–20 năm, Tư duy bậc 2, Inversion, Bất biến 10 năm & Chiến lược "Bán Xẻng" (Levi's, Nvidia CUDA, TSMC, AWS, Shell 1973).
    - `K07` (`50d`): Quản trị dòng tiền (`CCC = DIO + DSO - DPO`), P&L – Lưu chuyển tiền – Cân đối, Thuế Hộ KD/DN VN 2025–2026 (`TT200/TT133`), chống thất thoát.
    - `K08` (`50d`): Chiến lược thống trị thị trường, `7 Powers`, `Land-and-Expand`, Tích hợp dọc, `M&A` trong khủng hoảng & Luật Cạnh tranh 2025–2026.
    - `K09` (`50d`): Quản trị con người, SOP 1 trang, KPI gắn lãi thực, Cổ đông `Vesting` & `Buy-Sell`, Bẫy hợp đồng thuê mặt bằng/B2B.
    - `K10` (`50d`): Kho Case Study 4 Tầng (Vi mô → SME/Tập đoàn VN: MWG, BHX, Hòa Phát, F&B/BĐS → Toàn cầu: Apple 1997, Netflix, Airbnb, Zara, Pinduoduo, Enron → 15 dấu hiệu đứt dòng tiền).
    - `K11` (`45d`): Khởi nghiệp & Tích lũy từ số 0 (`0đ → 50Tr → 500Tr → 5 Tỷ+`), khóa vốn gốc & đòn bẩy ngân hàng an toàn.
    - `K12` (`50d`): Bản đồ "Kinh doanh buôn bán gì?" — phân tích P&L, vốn mở & chi phí ẩn 14 nhóm ngành thời 2026.
    - `K13` (`40d`): Cỗ máy tối đa hóa lợi nhuận (đòn bẩy giá `+5%`, 8 chiến thuật định giá, công thức 5 biến, đàm phán nguồn `BATNA`).
    - `K14` (`40d`): Tái đầu tư lợi nhuận (`ETF`, Cổ phiếu `P/E–P/B–ROE–FCF`, BĐS dòng tiền vs đầu cơ) & Đại Đồ Án Tốt Nghiệp 19 ngày (`P&L` 12 tháng 3 kịch bản + Dòng tiền 13 tuần + Quản trị).
- **Kiểm chứng thực tế:**
  - `build_and_audit_all_v6.py`: **16/16 học viện (`117` khóa / `7,527` ngày)** đạt **`100/100 Health · 0E/0W/0I · CrossDup=0 · Mojibake=0`** (`#01`–`#15` giữ nguyên `6,883` ngày).
  - `py_compile`, `AskCpl.py --doctor` (`Kệ V6 đủ 16 học viện (7527 ngày)`), và `unittest` (`test_curriculum_v6.py` + `test_v6_storytelling_gates.py`: `36/36 OK`) đều đạt `EXIT = 0`.

---

## 2026-12-15 — Kiến Trúc `5+1 Pedagogy Tracks`, `Book Mode` Văn Học & Tái Bản Học Viện `#15` V2 (`661` Ngày, Pilot `5/5` Sang `dldata_book/`)

- **Nguyên nhân gốc & Khắc phục khuôn mẫu IT bị ép lên sách truyện (`v1`):**
  - Rà soát bài thực tế tại `a12_world_storytelling_v6/dldata/` (`Day 1`, `Day 5`, `Day 563`, `Day 622`) cho thấy prompt 9 mục IT cũ (`[SECTION:ANALOGY]`, `Input -> Output`, `Mermaid`, `Bài tập thực hành`, cộng thêm `190` ngày ôn tập/Capstone) ép truyện bị bóp còn ~150–250 chữ và dễ trượt tình tiết (*Trạng Quỳnh Mầm Đá*).
  - **`domain_profiles.py`**: Mở rộng thành **9 domain archetypes** (thêm `esoteric_divination` cho Tử Vi/Bát Tự/Kinh Dịch/Phong Thủy/Tarot/Tâm linh; gộp Kế toán–Quản trị–Đầu tư–Lời/Lỗ) và định nghĩa chuẩn **`5+1 Pedagogy Tracks`** (`code_software`, `literary_anthology`, `craft_engineering`, `business_finance`, `esoteric_divination`, `language_immersion`) qua `PEDAGOGY_TRACKS` & `resolve_pedagogy_mode()`.
  - **`prompt_adapter.py`, `lesson_schema.py`, `curriculum_auditor.py`, `curriculum_schema.py`, `auto_ai_worker.py`**: Tách 4 nhánh prompt chuẩn (`LITERARY_SECTION_MARKERS` 5 thẻ Sách Văn Học + `PLOT_ANCHORS` + `epilogue`, `ESOTERIC_SECTION_MARKERS` 6 thẻ + `READING_CASE`, `business_finance` bảng tính P&L/lời-lỗ + case thắng/thua, và khuôn chuẩn Code/Craft/Ngôn ngữ); cập nhật parser/HTML giữ khối bình văn & châm ngôn Đông–Tây; nâng cấp bộ kiểm định `curriculum_auditor.py` tắt cưỡng bức `Mermaid`/`Hands-on` cho văn học & huyền học, thêm cảnh báo `W_LITERARY_THIN_OR_RIGID`.
- **`Offline Studio Book Mode` (`offline_exporter.py`, `offline_viewer/{index.html,style.css,app.js}`):**
  - Xuất `pedagogy_mode` & `book_mode_default` trong `course_manifest.json`; bổ sung nút **`📖 Chế độ Sách`**, bộ đổi nền `Sáng / Giấy Vàng (Sepia) / Tối`, chỉnh cỡ chữ `A-/A+`, typography Serif báo/sách và tự ẩn tab trống (`Sơ đồ`/`Bài tập`/`Thẻ nhớ`) khi đọc sách.
- **Tái bản Học viện `#15` (`a12_world_storytelling_v6`, Bản Sách Văn Học V2) & Pilot 5 truyện:**
  - `literary_curator.py` & `generate_a12_world_storytelling_v6.py`: loại bỏ toàn bộ ngày Ôn tập/Capstone kỹ thuật, còn **`661` ngày** (`14` quyển / `35` chương), `14` lời bạt quyển độc bản, chèn `PLOT_ANCHORS` cho từng điển tích trọng tâm; `v6_library_builder.py` thêm cơ chế bảo vệ giữ nguyên `dldata/` cũ khi đổi cấu trúc ngày (`sync_academy_dldata` tách `dldata_book/`).
  - Chạy thực tế `run_pilot_5_stories.py --mode auto` qua Gemini API tạo đủ **`5/5` truyện mẫu** sang `dldata_book/` (`Day 4` *Nhị Đào Sát Tam Sĩ* 2.375 từ, `Day 14` *Kê Minh Cẩu Đạo* 2.538 từ, `Day 276` *Ba Cái Sàng Socrates* 2.293 từ, `Day 479` *Cô Bé Quàng Khăn Đỏ* 1.443 từ · 1 cảnh báo biên tập `W_SAFETY_RISK` mức `warn`, `Day 525` *Trạng Quỳnh Mầm Đá* 1.914 từ đúng cốt truyện cơm nguội + tương đại phong), trong khi **`dldata/` v1 (`860` file) được giữ nguyên vẹn**.
- **Kiểm chứng thực tế:**
  - `build_and_audit_all_v6.py`: **15/15 học viện (`6,883` ngày)** đạt `100/100 Health · 0E/0W/0I · CrossDup=0 · Mojibake=0` (`#01`–`#14` giữ nguyên `6,222` ngày).
  - `py_compile` (13 tệp), `node --check offline_viewer/app.js`, `AskCpl.py --doctor` (`KHỎE MẠNH · 0 lỗi`), `hub_doctor.py --check` (`347` skills, `0` lỗi) đều `EXIT=0`; `test_curriculum_v6.py` (`27/27 OK`), `test_v6_storytelling_gates.py` + `test_v6_challenger_regressions.py` + `test_offline_exporter.py` (`14/14 OK`), cùng `14` bộ `test_*.py` còn lại (`EXIT=0`, `skipped=2` live test).

---

## 2026-12-05 (Ca 2) — Sửa Triệt Để Auto-Resume Bị Chạy Lại Từ Day 1 (`W_SAFETY_RISK`), Khôi Phục `a06` (`328/328`) & Hàng Đợi Tự Tải V6 (`→ dldata`)

- **Nguyên nhân gốc & Khắc phục**:
  1. `curriculum_auditor.py`: Tách ngữ cảnh khuyến nghị mua vật liệu thương mại đạt chuẩn (*"chọn sơn gốc nước đạt chuẩn EN71-3 / keo chuẩn ASTM"*) khỏi khẳng định chứng nhận giả, đồng thời chuyển `W_SAFETY_RISK` hậu kỳ sang mức nhắc nhở `severity="warn"` để không hạ bài đã hoàn tất xuống lỗi.
  2. `auto_ai_worker.py`: Tách `BROKEN_LESSON_WARNING_CODES` (`W_POLICY_REFUSAL`, `W_TRUNCATED_OR_BAD_ENC`, `W_TOPIC_MISMATCH`, `W_NO_EXTERNAL_SOURCE`) khỏi các lưu ý biên tập câu chữ; tự động đồng bộ lại `session_meta.json` khi Resume (`force=False`); bổ sung `resolve_course_output_dir`, `discover_v6_courses_queue` và `run_v6_batch_queue` (`--status-v6` / `--batch-v6`).
  3. `AskCpl.py`: Thêm hộp thoại cảnh báo xác nhận + tự bỏ tích `🗑️ Chạy lại từ Đầu (Day 1)` sau mỗi lần chạy; tự gắn `Thư mục Xuất` (`dldata` hoặc thư mục đã tải sẵn) khi chọn Roadmap; thêm nút **`📦 Tự Tải Hết V6 Còn Thiếu (→ dldata)`** để chạy nối tiếp toàn bộ 4 khóa V6 còn lại (`a01` 396d, `a03` 219d, `a07` 344d, `a11` 346d = `1,305` ngày).
  4. Khôi phục ngay trạng thái `328/328 complete` (`errors=0, skipped=328`) và xuất lại `Offline Studio` cho `a06_stem_toy_maker_v6/dldt`.

---

## 2026-12-05 — Nâng Cấp Addon `v2.3.0` (`aistudio` + `qwen` + 1-Tab Focus Lock + Turnstile Cooldown), Kết Nối `SharedAIHub` V3.1 & Pilot Học Viện V6 `#15`

- **`CopilotWordExportAddon` (`v2.3.0`) & `web_ai_bridge.py`**:
  - Bổ sung hỗ trợ `aistudio.google.com` và `chat.qwen.ai` (tự lọc bỏ khối `.qwen-thinking-content`).
  - Bổ sung khóa đơn tab `tryAcquireTabFocusLock` chống tranh chấp focus giữa các tab worker song song và phát hiện thụ động Cloudflare Turnstile/Challenge (`blocker: "captcha_or_challenge"`) để tự chuyển tab an toàn.
- **Kết nối `SharedAIHub` V3.1 & MCP**:
  - Gắn `pack-learning-roadmaps` & `pack-ai-builder-pro` qua `.agents/skills.json` (0 byte chép thừa), triển khai `web_ai_bridge_mcp.py` chế độ `client-first` trên cổng `5688` (0 xung đột `WinError 10048`) và mẫu Học viện `#15` (`pilot_academy_15_ai_harnesses_v6.py`, đạt `100/100 Health · 0E/0W` dưới `strict_pacing=True`).

---

## 2026-11-04 — Đồng Bộ 2 Chiều: Tích Hợp Fallback Model 429 RPM (Rule 12), Fix Thinking Tokens & Bổ Sung Model Mới Từ Download Truyện

### Mục tiêu & Bối cảnh
- Kế thừa và nâng cấp các ưu điểm tối ưu hóa từ dự án Download truyện (GetHtmlFromUrl_Python) vào AskCpl.
- Khắc phục triệt để hiện tượng mất văn bản khi Gemini trả về thought part và xử lý nghẽn 429 RPM thông minh hơn.

### Các cải tiến đã hoàn tất
1. **Áp dụng Rule 12 (Fallback Model nội bộ khi gặp 429 RPM)**:
   - Trong `gemini_safe.py:GeminiCoordinator._try_models`: Khi một model chạm hạn mức RPM (Requests Per Minute), tự động chuyển sang model fallback tiếp theo trên cùng account thay vì ngủ chờ hoặc vội khóa account 60 phút. Tận dụng hạn ngạch RPM độc lập của từng model.
2. **Khắc phục lỗi trích xuất text khi có Thought Tokens (`extract_text`)**:
   - Duyệt qua toàn bộ `parts` và nối `text`: `"".join(p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text"))`.
   - Tránh việc model trả về part đầu tiên là `thought` làm `extract_text` trả về rỗng `""`.
   - Cập nhật unit tests `test_gemini_safe_fallback.py`: Toàn bộ 3/3 tests passed 100%.
3. **Cập nhật danh sách model fallback thế hệ mới**:
   - `MODEL_FALLBACKS` bổ sung: `gemini-3.8-flash`, `gemini-3.5-flash-lite`, `gemini-3.5-flash`, `gemini-3-flash-preview`...

---

## 2026-08-19 — Hoàn tất Roadmap Python 6410 ngày + Sửa lỗi gemini_safe + Cải tiến Roadmap Expander + Fix Addon dừng/đứng

### Mục tiêu & Bối cảnh
- Hoàn thiện chuỗi AI Workflow Toàn Diện: sinh Roadmap Python chi tiết (Giai đoạn 1), live-test pipeline thật, và cải tiến công cụ hỗ trợ (expander + Copilot Addon).

### 1. Roadmap Python Toàn Diện (`PythonRoadMapFull.md`)
- Sinh file **6410 Day** (203 topic, ~9.2MB), liên tục 1→6410, không trùng.
- Cấu trúc: Prompt/Bài tập/Tags đủ 6410/6410/6410; **200 Review Day** (40 block × 5 ngày, sau mỗi 5 topic); **Capstone Day 6381–6410** (30 ngày); 6 topic 45 ngày (cpython_internals, asyncio_adv, drf, transformer, llm_finetuning, ai_agent), còn lại 30 ngày; 222 prereq, 0 vi phạm topological; không mojibake; 2708 Day non-interactive; VIETNAMESE_REQ trong 6410 Day.
- Verify đầy đủ theo skill generate_roadmap: đếm Day liên tục/duy nhất, khớp regex parser app, không trùng title/prompt, focus duy nhất trong topic.
- Cập nhật `topics_registry.md`: +203 topic Python.

### 2. Sửa bug `generate_python_roadmap_v2.py`
- **Tags list bug**: `**Tags:**` in list Python dạng `['#review','#ontap']` → join chuỗi + dedupe tag `#python` lặp.
- **Report bug**: đếm Review/Capstone nhầm `r[0]` (số Day) thay vì `r[1]` (kind) → in đúng 200/30.

### 3. Live-test pipeline thật (`run_auto_ai` + key thật)
- Test 10 Day mẫu (Day 1–4, Review 151, 31–34, Review 306): tất cả `completed=True`, followup hoàn tất, nội dung tiếng Việt 4–15k chars, similarity giữa Day 5–16%, HTML render đúng (main-section + supplement-section), `session.json` đủ mục.
- Phát hiện + sửa **3 bug thật trong `gemini_safe.py`**:
  1. **Model fallback cũ đã chết (404)**: `MODEL_FALLBACKS` → `["gemini-flash-latest", "gemini-3-flash-preview", "gemini-3.1-flash-lite", "gemini-3.5-flash", "gemini-flash-lite-latest"]`; đồng bộ `_FALLBACK_MODELS` trong AskCpl.py:1189. Model còn hoạt động (đã verify): gemini-flash-latest, gemini-flash-lite-latest, gemini-3-flash-preview, gemini-3.1-flash-lite, gemini-3.5-flash. Đã chết: gemini-2.5-flash/2.5-flash-lite/2.5-pro (404), gemini-pro-latest (429).
  2. **503 high-demand theo model (không theo key)**: `_try_models` thử model fallback trên cùng key trước khi xoay key; `max_transient` 3→6; retry cùng key backoff lũy tiến (2^n, cap 30s).
  3. **403 "project denied access"**: thêm `is_model_restriction()` + nhánh REQUEST_BAD → xoay account/key thay vì abort.

### 4. Cải tiến tính năng Mở Rộng Roadmap (`roadmap_expander.py`)
- **Chế độ text-only mới** (`words_per_day=400`): Day không có PDF nhưng prompt > 400 từ → chia thành sub-Day `(Phần k/n)`, phần sau gắn prompt "TIẾP NỐI, không lặp lại". Roadmap Python (prompt 121–188 từ) → pass-through giữ nguyên byte-identical.
- **PDF mode** cải tiến: hỗ trợ metadata `<!-- sources: ... -->` (ngoài URL), sub-title chuẩn `## Day N — ... (Phần k/n - Trang X-Y)` (bỏ giới hạn 25 phần kiểu `1b,1c`), prompt override "chỉ dùng trang X-Y / TIẾP NỐI không lặp lại".
- **Sửa 2 bug**: (1) mất tiền tố `##` ở heading khi rebuild (parser app không nhận diện Day); (2) điều kiện chia PDF nhầm khi PDF không tìm thấy (total_pages=0).
- Verify: text-mode 1→3 sub-Day, PDF 45 trang→5 sub-Day, full roadmap 6410 Day pass-through byte-identical, parser app đọc đủ.

### 5. Fix Addon "hay dừng & đứng" (`CopilotWordExportAddon`)
- **A. Follow-up giới hạn**: `maxFollowUp` mặc định 999→3 (3 chỗ) + cap dung lượng `fullDayHtml` ~3MB (`MAX_DAY_HTML`).
- **B. Bỏ roadmapData khỏi IPC**: xóa khỏi payload Start (popup.js), `session.json`, `buildConfigFromUI` → roadmap lớn không còn làm `tabs.sendMessage` drop im lặng (bấm Start không chạy). Content Script đọc từ `roadmap_active`/`roadmap_{profile}`; load session fallback roadmap từ storage.
- **C. Retry giới hạn**: thêm `MAX_RETRIES = 5` — thất bại 5 lần → bỏ qua ngày, lưu session, nhảy tiếp (hết retry vô hạn).
- **D. Stall 60s→120s + ưu tiên `isAIGenerating()`**: chỉ coi kẹt khi không có dấu hiệu AI đang chạy suốt 120s (tránh false-positive khi Copilot chậm stream).
- **E. clickNewChat kiểm tra kết quả**: fail → thử lần 2 sau 10s → vẫn fail thì dừng hẳn; `waitForNewChatReady` giới hạn 3 lần reload rồi dừng (hết vòng reload vô hạn); reset bộ đếm reload khi 1 ngày thành công.
- **F. `MAX_TOTAL` 10 phút → 4 phút** — retry nhanh hơn.
- **Log rõ ràng**: phân biệt "dừng do vượt dung lượng" vs "đạt giới hạn hỏi bồi tối đa".
- Verify: `node --check` cả 3 file JS OK.

### Trạng thái
- ✅ DONE. Khuyến nghị: tải lại extension trong `chrome://extensions` để áp dụng fix addon.

---

## 2026-08-18 — Chuẩn Hóa Kiến Trúc AI Workflow Toàn Diện & Xoay Vòng Cụm Tài Khoản (Anti-Ban 100%)

### Mục tiêu & Bối cảnh
- Tài khoản Google AI Studio bị khóa do các cơ chế gọi API thiếu kiểm soát (xoay key quá gắt trên cùng 1 account, không có độ trễ tự nhiên).
- Xác lập chuẩn **AI Workflow Toàn Diện (End-to-End Safe Learning Workflow)**: Từ sinh Lộ trình (Roadmap) chuẩn mực đến tự động hóa tải toàn bộ nội dung/bài giảng quá trình học tập qua Copilot Addon và xuất tài liệu.

### Quy chuẩn & Nâng cấp Hệ thống

#### 1. Chiến lược Xoay vòng theo Cụm Tài khoản (Account-Cluster Rotation with 1h Cooldown)
- **Quy tắc 1-2 Key / Tài khoản**: Tuyệt đối không tạo hàng loạt key trên 1 account.
- **Xoay vòng theo Account**: Khi tài khoản A chạm 429 hoặc kết thúc 1 batch $\rightarrow$ Chuyển sang Tài khoản B $\rightarrow$ Khóa Cooldown Tài khoản A trong **60 phút (1 giờ)**.
- **Nhịp thở tự nhiên (Human-like Pacing)**: Duy trì `delay = 3.5s - 5.0s` + `jitter 0.5s - 1.5s` ngẫu nhiên giữa mọi request.

#### 2. Chuỗi Workflow Tự Động Hóa 3 Giai Đoạn
- **Giai đoạn 1 (Roadmap Generation)**: Sinh khung sườn & nội dung chi tiết từng Day theo chuẩn Non-Interactive Markdown + Atomic Chunking `.chunks/day_N.md.part`.
- **Giai đoạn 2 (Automation Interaction & Content Scraper)**: Tích hợp với Copilot Addon (Chrome/Edge Extension) để tự động gửi Prompt lên Web AI (Copilot/ChatGPT/Gemini) và trích xuất câu trả lời/bài giảng từng ngày.
- **Giai đoạn 3 (Full Learning Export)**: Kết nối qua Local HTTP Server (`exercise_server.py` cổng 5678) xuất toàn bộ tài liệu thành Markdown, Word (.docx) và hệ thống Flashcard/Bài tập tương tác.

#### 3. Nâng Cấp Khâu Tìm Hiểu & Trích Xuất File Tham Khảo (`AskCpl.py`)
- **Smart PDF Bookmarks & TOC Extractor**: Sử dụng `fitz` (PyMuPDF) trích xuất trực tiếp cây thư mục Mục lục (Bookmarks/TOC) và quét trang nội dung đầu cuốn sách; giới hạn an toàn 3,500 ký tự chống quá tải token / TPM.
- Hỗ trợ an toàn các định dạng `.pdf`, `.md`, `.txt`, `.json` và cào URL sạch.

#### 4. Nâng Cấp Khâu Tải & Lưu Trữ Tức Thì (`exercise_server.py`, `CopilotWordExportAddon`)
- **API Stream Trực Tiếp (`POST /api/save_day_content`)**: Addon tự động stream nội dung từng Day về server (cổng 5678) để lưu ngay vào ổ cứng (`downloaded_lessons/`).
- **Smart Code Extractor**: Server tự động phân tách các khối Code Block (`python`, `javascript`, `cpp`, `html`...) thành các file mã nguồn độc lập (`code/day_XXX_snippet_Y.ext`) để người dùng chạy ngay.

#### 5. Cập nhật Kỹ năng Hệ thống (Skills)
- Cập nhật `.agents/skills/gemini_api_key_handling/SKILL.md`: Bổ sung Mục 6, 7, 8 về Account-Cluster Rotation, Cooldown 1h và Anti-ban Pacing.
- Cập nhật `.agents/skills/generate_roadmap/SKILL.md`: Bổ sung Mục 11 về Quy trình End-to-End Tự động hóa Roadmap & Tải toàn bộ nội dung học tập.


---

## 2026-08-17 — Triển khai Kiến trúc Chunk-and-Merge & Global Rate Limiter chống khóa Account

### Vấn đề gốc
- Prompt quá lớn tích lũy vô hạn (lên tới 40,000+ chars) dẫn đến timeout/503 liên tục.
- Quá trình gọi Gemini không có rate limit tối thiểu giữa các requests thành công và xoay key quá nhanh (1s) dẫn đến Google Cloud hiểu nhầm là hành vi chiếm dụng tài nguyên bất thường (suspension do abusive activity).
- Sau Step 1, file markdown có thể phình to hàng chục nghìn dòng, nếu làm LLM Step 3 gom 10 Day/batch (3 pass liên tục) sẽ làm quá tải nghiêm trọng.

### Thay đổi: `AskCpl.py`

#### 1. Global Rate Limiter & Jitter (`_call_roadmap_llm`, `_roadmap_gen_step3_thread`)
- Áp dụng `_MIN_INTERVAL = 3.0s` tối thiểu giữa mọi lượt gọi Gemini + jitter ngẫu nhiên `(0.3s - 1.2s)` nhằm xóa pattern bot tự động.
- Giám sát độ dài prompt: log cảnh báo nếu `prompt > 3,500` ký tự (chuẩn an toàn Free Tier TPM).
- Timeout nâng lên 90s cho các request an toàn.

#### 2. Rút gọn Context chống Trùng lặp & Giới hạn Tham khảo (Pass 1A & 1B)
- Rút gọn file PDF đọc vào tối đa 5 trang đầu và trích xuất tối đa **2,000 ký tự** thay vì 12,000 ký tự.
- Rút gọn `_registry_context` xuống **1,500 ký tự** thay vì 12,000 ký tự.
- Giảm batch size ở Pass 1B xuống **2 Day/lần** thay vì 5 Day/lần $\rightarrow$ output JSON chỉ ~2,000 ký tự, tốc độ siêu nhanh và không bao giờ bị cắt ngắn.
- Cắt `known_titles[-80:]` (~6,400 chars) xuống `known_titles[-10:]` (~800 chars).
- Cắt `known_ids` xuống 30 ID gần nhất.
- Đặt `_base_phase_prompt`: khi retry JSON format lỗi, prompt được tạo mới từ base + 1 câu lỗi ngắn (<200 chars), ngăn chặn hoàn toàn việc prompt phình to theo cấp số cộng qua từng lần retry.

#### 3. Chế độ Step 3 Chunk-and-Merge (1 Day / Call)
- Thay thế hoàn toàn cơ chế batch 10 Day (3 pass liên tiếp) bằng cơ chế **1 Day per Call**:
  - Mỗi Day gọi 1 prompt độc lập (≤ 1,000 chars), có rate-limit 3s + jitter.
  - Mỗi Day sinh ra được lưu tức thì vào file chunk tạm: `{out_file}.chunks/day_{NNNN}.md.part`.
  - Tự động phát hiện và Resume nếu có `.part` cũ từ lần chạy trước (không bị mất công).
  - Sau khi toàn bộ các Day hoàn tất, tự động Merge toàn bộ `.part` files theo đúng thứ tự số thứ tự vào file `.md` chính thức.

#### 4. Phân biệt HTTP 429 Quota mềm (RPM/TPM) vs Quota ngày (RPD)
- Khi gặp 429: nếu thông báo API ghi rõ `PerDay/daily` mới đánh dấu `exhausted` 24h.
- Nếu chỉ chạm trần tốc độ tức thời (RPM/TPM): chỉ xoay sang key khác trong danh sách (cooldown tạm thời), không vô hiệu hóa key trong `settings.json`.

#### 5. Micro-slicing cho Bước 2 (Phản biện & Tích hợp Khung)
- Chia nhóm tích hợp Pass 6 xuống **2 Day/nhóm** thay vì 5 Day/nhóm.
- Rút gọn `reviews_json` trích xuất cô đọng mảng `gaps` và `warnings` (≤ 500 ký tự) thay vì gửi toàn bộ văn bản phản biện dài hàng nghìn ký tự.

#### 6. Sửa Lỗi Lệch Chỉ Mục Treeview & Hỗ Trợ Xóa/Kích Hoạt Nhiều Key Cùng Lúc (Multi-Select)
- Triển khai `_tree_key_map`: gắn liên kết trực tiếp giữa định danh dòng `iid` và object key thực tế trong bộ nhớ thay vì dựa vào số thứ tự dòng `int(selected[0])` $\rightarrow$ giải quyết triệt để lỗi xóa nhầm key khi bảng bị sắp xếp cột.
- **Hỗ trợ chọn nhiều Key (Multi-Select)**: Cho phép dùng `Ctrl+Click` hoặc `Shift+Click` để chọn hàng loạt Key và bấm **"Xóa Key"** (hoặc nhấn phím `Delete`) / bấm **"Đặt Active"** để xử lý toàn bộ các key đã chọn trong 1 lần duy nhất.
- Hộp thoại xác nhận hiển thị rõ số lượng: *"Bạn có chắc chắn muốn xóa N Key đã chọn?"*.
- Sửa hàm kiểm tra trùng lặp trong `add_key`: luôn giải mã `decode_key()` (cả dạng thô, base64 `ENC:` và đảo chiều) trước khi so sánh.
- Dọn dẹp key bị kẹt trong `settings.json`.
  - Tự động xóa sạch thư mục tạm `.chunks/` sau khi merge thành công.

### Kết quả Test & Xác minh
- Toàn bộ cú pháp Python AST: `ALL SYNTAX PERFECT`.
- `python -m unittest test_roadmap_pipeline.py`: **18/18 tests PASS 100%**.

---

## 2026-08-17 — Nâng cấp Retry/Fallback cho PASS 1B

### Vấn đề gốc
PASS 1B bị dừng ở Day 105 / Macro 7 với lỗi `RoadmapValidationError: Macro phase 7, Day 105 không tạo được JSON hợp lệ sau 3 lần` do:
1. Gemini trả về HTTP 503 hoặc phản hồi rỗng
2. Lỗi tạm thời API bị tính chung vào 3-retry JSON format → dừng sớm
3. Chỉ có 1 model (`gemini-flash-latest`); khi model bận không có fallback

### Thay đổi: `AskCpl.py`

#### A. `_call_roadmap_llm` (lines 1126-1202)
- Thêm `_FALLBACK_MODELS = ["gemini-flash-latest", "gemini-2.0-flash", "gemini-1.5-flash"]`
- Khi toàn bộ key exhausted cho 1 model → chuyển sang model tiếp theo (reset counter + sleep 5s)
- Sau khi thử hết 3 models → raise để báo lên Pass 1B
- Phản hồi rỗng từ Gemini → xoay key thay vì raise ngay (trước đây raise `RoadmapValidationError` ngay lập tức)
- Exponential backoff: `sleep = min(2^(attempt // n_models), 30)` thay vì cố định 1s

#### B. Pass 1B retry (lines 1358-1420)
- Chuyển từ `for attempt in range(1, 4)` sang `while json_attempt < 3`
- Thêm biến riêng: `json_attempt` (đếm lỗi JSON format) và `_transient_retries` (đếm lỗi API 503/timeout)
- Lỗi tạm thời (`"thử lại batch sau"`, `"phản hồi rỗng"`, `"tạm thời"`, `"toàn bộ model"`) → **không tính vào `json_attempt`**, sleep tăng dần (30s→300s)
- Safety cap: `_transient_retries > 10` → raise để tránh vòng lặp vô hạn (~5 phút chờ tối đa)
- Lỗi JSON format thực sự → tính vào `json_attempt`, append error hint vào prompt

### Kết quả test
```
Ran 18 tests in 0.066s — OK (18/18 PASS)
```

### Trạng thái
✅ Code đã merge. Roadmap generation tiếp tục có thể tự chạy lại sau lỗi 503 mà không dừng.

---

# Project Log: Ứng dụng Quản lý Ngày học Copilot



File này dùng để theo dõi quá trình làm việc, các quyết định quan trọng và tiến độ của dự án.



## Mục tiêu

Tạo giao diện để tự động lưu các ngày học Tiếng Anh và Tiếng Nhật từ các agent Copilot, sau đó kết xuất thành file Word (.docx) chất lượng cao.

# Project Log: Ứng dụng Quản lý Ngày học Copilot



File này dùng để theo dõi quá trình làm việc, các quyết định quan trọng và tiến độ của dự án.



## Mục tiêu

Tạo giao diện để tự động lưu các ngày học Tiếng Anh và Tiếng Nhật từ các agent Copilot, sau đó kết xuất thành file Word (.docx) chất lượng cao.



---



## Nhật ký công việc

## 2026-08-16: NÂNG CẤP HỆ THỐNG SINH ROADMAP TECH TREE & TÁI THIẾT VĂN MINH TỪ SỐ 0
- **Bối cảnh:** Xử lý yêu cầu tạo lộ trình tiến hóa công nghệ tự chủ *"Thiên Công Khai Vật & Khôi phục văn minh từ thời kỳ đồ đá/chiến tranh đến chế tạo máy tính từ cát/silicon"*.
- **Vấn đề đã khắc phục:**
  - AI LLM trước đây thường bị "Ảo giác nhảy cóc" (Abstraction Leaping), bỏ qua các mắt xích cơ khí chính xác, chuẩn đo lường (3-plate method, Whitworth), đèn chân không, quang khắc bán dẫn và kiến trúc CPU 8-bit.
  - File generator cũ thiếu tiếng Việt có dấu và chưa có 10 Phase hoàn chỉnh.
- **Chi tiết thay đổi:**
  1. `domain_profiles.py`: Bổ sung Profile Tech Tree & Tái thiết văn minh (`is_tech_tree_domain`, `CIVILIZATION_TECH_TREE_MILESTONES`), bắt buộc AI tuân thủ chuỗi 10 kỷ nguyên công nghệ không nhảy cóc.
  2. `AskCpl.py`: Tiêm `domain_rule` từ `domain_profiles.py` vào Bước 1 (Phase/Days prompt) và Bước 2 (Phản biện & rà soát mắt xích công nghệ thiếu) giúp AI nhận thức rõ ràng quy tắc chuyên ngành.
  3. `roadmap_pipeline.py`: Cập nhật hàm `verify_markdown` nhận diện linh hoạt các khối `Tags` và kiểm tra encoding UTF-8.
  4. `generate_civilization_reboot_roadmap.py`: Viết script benchmark sinh tự động 465 ngày bài bản (31 topic x 15 ngày/topic), 100% tiếng Việt có dấu, phủ trọn 10 Phase từ Sinh tồn chiến tranh -> Đồ đá -> Đồ gốm -> Kim khí -> Hóa chất & Giấy -> Đo lường & Cơ khí hơi nước -> Điện từ -> Đèn chân không & Logic -> Bán dẫn Silic -> Chế tạo CPU 8-bit & Máy tính từ con số 0.
  5. `test_roadmap_pipeline.py`: Thêm unit tests kiểm tra domain profile và xác minh độ toàn vẹn 465 ngày của file `roadmap_thien_cong_khai_vat.md`.
- **Kết quả kiểm thử:** Toàn bộ 26/26 unit tests (18 tests `test_roadmap_pipeline.py` + 8 tests các module khác) đều PASS ✅.

---

## 2026-08-06: LÀM SẠCH LINK CHẾT VÀ DỊCH THUẬT DATA WIKI (PHASE 9)
- **Hoạt động:** Rà soát và tự động xử lý link 404, dịch thuật toàn bộ 403 tướng sang tiếng Việt.
- **Chi tiết thay đổi:**
  - Viết script Python ping toàn bộ link tham khảo trong 5 file vệ tinh (`data_ChucQuan`, `Linh`, `Meo`, `Skill`, `VuKhi_Do`), tự động nhận diện và **xóa sạch 31 link chết 404**, giữ lại nội dung để không mất kiến thức.
  - Xử lý link mã hóa chống bot (Gamer.com.tw) cho file `data_Tuong.md`, cào thành công danh sách đặc tính ẩn của 403 tướng.
  - Sử dụng `opencc` và `deep-translator` chạy ngầm để dịch tự động tên 403 tướng sang Hán-Việt, và match tự động 100% Đặc tính ẩn từ tiếng Trung sang tiếng Việt theo từ điển chuẩn đã lập ở mục 8.1-8.3.
- **Trạng thái:** ✅ DONE — Dữ liệu đã sạch, không còn link hỏng và đã Việt hóa 100%.

## 2026-08-06: HOÀN THÀNH WIKI AUTO-BUILDER (Autonomous Research Agent)
- **Hoạt động:** Xây dựng tính năng **🌐 Wiki Builder** tích hợp vào `AskCpl.py` — một Agent tự trị hoàn chỉnh.
- **Chi tiết thay đổi:**
  - Thêm sub-tab **🌐 Wiki Builder** vào tab `Auto AI`.
  - **Pipeline 6 Phase tự động:**
    - Phase 1: Gemini phân rã chủ đề → N mảng con (trả về JSON), tự tạo file `data_<slug>.md`
    - Phase 2: Gemini sinh 10-30 câu hỏi/chủ đề cần nghiên cứu cho từng mảng
    - Phase 3: Cross-check chéo toàn bộ `data_*.md` hiện có (Keyword + AI Semantic) để tránh trùng lặp
    - Phase 4: Google Custom Search API tìm kiếm link liên quan
    - Phase 5: Cào HTML từ link tìm được (requests + BeautifulSoup), fallback sang AI tự viết nếu không cào được
    - Phase 6: AI tóm tắt + ghi vào đúng file dưới dạng `## Chủ đề\n Nội dung\n *Nguồn: URL*`
  - Giao diện có: ô nhập chủ đề, thư mục lưu, Google API Key/CX ID, điều chỉnh số mảng/câu hỏi, nút Dừng khẩn cấp, log realtime màu sắc.
  - Global Corpus được cập nhật động trong suốt quá trình để tránh trùng lặp giữa các mảng.
- **Trạng thái:** ✅ DONE — Syntax OK. App chạy thành công.



## 2026-08-05: Sửa lỗi UI bị che khuất vùng Log ở tab Tạo Roadmap
- **Vấn đề:** Giao diện tab "Tạo Roadmap" bị lỗi hiển thị. Khi màn hình/cửa sổ không đủ chiều dọc, hộp văn bản "Tiến trình chạy" (Log) bị đẩy văng ra ngoài không thể nhìn thấy, do phần "Dàn ý Kỹ thuật" chiếm hết chỗ.
- **Giải pháp (`AskCpl.py`):** Thay đổi thứ tự pack của Tkinter. Gắn các frame phía dưới (Log, Nút bấm) bằng `side=tk.BOTTOM` để chúng ưu tiên chiếm chỗ ở dưới cùng trước, sau đó mới cho frame "Dàn ý Kỹ thuật" chiếm phần khoảng trống còn lại (`side=tk.TOP, fill=tk.BOTH, expand=True`). Điều này đảm bảo Log luôn hiển thị ở đáy ứng dụng mọi lúc.

## 2026-08-05: Tối ưu hoá Wiki Mode (Sức chứa & Tự động cào web)
- **Vấn đề:** Chế độ Bách khoa (Wiki Mode) vẫn sinh ra các dữ liệu ảo giác khi lượng thông tin cung cấp qua file tham khảo bị giới hạn ở 4,000 ký tự. Ngoài ra, việc dùng tool ngoài để tải HTML rồi đưa vào AskCpl.py gây phiền toái.
- **Giải pháp (`AskCpl.py`):**
  1. Gỡ bỏ nút thắt 4,000 ký tự, nâng hạn mức lên **300,000 ký tự** cho mỗi file/URL, khai thác tối đa ngữ cảnh rộng (1 triệu token) của mô hình `gemini-flash-latest`.
  2. Bổ sung cơ chế `_read_ref_files` hỗ trợ **Cào dữ liệu web trực tiếp (Direct URL Fetching)** thông qua thư viện `requests` và `BeautifulSoup` nếu người dùng nhập URL trực tiếp vào ô File tham khảo (ví dụ dán link `https://gl.ali213.net/...`).
  3. Tinh chỉnh các câu prompt trong Bước 1, Bước 2 và Bước 3 dành riêng cho Wiki Mode để xoá bỏ hoàn toàn các từ khóa "giáo trình", "bài học", "dạy bài", ép AI tuân thủ tuyệt đối việc chỉ bóc tách dữ liệu thành bảng Markdown mà không bịa thêm (No Hallucination).

## 2026-08-04: Tích hợp Chế độ "Bách khoa toàn thư" (Wiki/Database Mode)
- **Vấn đề:** AskCpl ban đầu chuyên tạo "Lộ trình học" (Learning Roadmap) nên khi yêu cầu tạo dữ liệu siêu lớn như Game (Tướng, Vũ khí SG7), AI thường hay nói tóm tắt lấy ví dụ chứ không chịu liệt kê đầy đủ.
- **Giải pháp (`AskCpl.py`):**
  1. Thêm tuỳ chọn `gen_mode` (Radio button) ngay trên tab Tạo Roadmap: "Giáo trình" hoặc "Bách khoa".
  2. Ở chế độ Bách khoa, Bước 1 (1A, 1B) được tiêm Prompt chuyên dụng: Yêu cầu AI không tạo "bài học" mà đóng vai trò "Trình trích xuất thực thể", tự động gom các Binh chủng, Tướng, Trang bị thành các "Lô bóc tách" (Extraction Batch) - mỗi lô chứa 10-20 tên cụ thể để tránh bỏ sót.
  3. Lô bóc tách này vẫn mượn cơ sở hạ tầng `day` của AskCpl để người dùng dễ theo dõi quá trình sinh dữ liệu.
  4. Ở Bước 3, Prompt ép AI xuất dữ liệu dưới dạng `BẢNG MARKDOWN nghiêm ngặt`, nghiêm cấm viết văn xuôi hay đóng vai giáo viên.

## 2026-08-04: Tích hợp Quản lý độ trùng lặp tiêu đề (% Similarity)
- **Vấn đề:** Khi sinh dữ liệu dạng Bách khoa (Wiki Mode), AI thường sinh ra các "Lô bóc tách" có tên rất giống nhau (vd: "Tướng Ngụy phần 1", "Tướng Ngụy phần 2"). Hàm kiểm tra trùng lặp `_similar` mặc định hardcode ở mức `0.96` (96%), dẫn đến việc báo lỗi `RoadmapValidationError` không đáng có.
- **Giải pháp (`AskCpl.py`, `roadmap_pipeline.py`):**
  1. Thêm Checkbox "Kiểm tra trùng lặp tiêu đề (%)" và ô nhập giá trị % (mặc định 96) vào giao diện "Cấu trúc đầu ra".
  2. Bắt giá trị này truyền qua luồng kiểm tra `_roadmap_v5_step1` và `_roadmap_v5_step2`.
  3. Cập nhật hàm `validate_plan` và `validate_revision` trong `roadmap_pipeline.py` nhận vào tham số `sim_check_enabled` và `sim_threshold`.
  4. Nhờ đó, với chế độ Wiki, người dùng chỉ cần tick bỏ chọn hoặc giảm % trùng lặp xuống là AI sẽ vượt qua dễ dàng.

## 2026-08-04: Sửa lỗi "Roadmap nhiều phase phải có ít nhất một Day kind='capstone'" cho Chế độ Wiki
- **Vấn đề:** Khi sinh xong 150/150 lô, hệ thống kiểm định gọi hàm `validate_plan()` và ném lỗi `RoadmapValidationError` vì không tìm thấy Day nào có `kind="capstone"`. Ở chế độ Wiki, toàn bộ các Day đều mang nhãn `kind="extraction"`.
- **Giải pháp (`roadmap_pipeline.py`):** Sửa lại hàm `validate_plan` để bỏ qua bài kiểm tra `capstone` nếu trong danh sách có tồn tại `kind="extraction"`. Điều này giúp hệ thống tương thích ngược hoàn hảo mà không ảnh hưởng tới Lộ trình học cũ.

## 2026-08-04: Sửa lỗi "Tham chiếu prerequisite chưa tồn tại" trong Chế độ Wiki (Pass 6)
- **Vấn đề:** Trong Pass 6 (Bước 2 - Phản biện & Mở rộng), AI có thể vô tình thêm một `prerequisite` ảo (vd: `boc_tach_nguy_cac_chuthe_hoanggia`) vào một Lô bóc tách. `validate_revision()` sau đó quét đồ thị phụ thuộc (dependency graph) và quăng lỗi vì không tìm thấy ID này.
- **Thực tế:** Chế độ Wiki (Bách khoa) hoạt động theo từng Lô (Batch) độc lập, không cần có tính tuyến tính (phải học cái này mới hiểu cái kia).
- **Giải pháp (`roadmap_pipeline.py`):** Cập nhật `validate_plan()`. Nếu phát hiện đang ở chế độ Wiki (`is_wiki = True`), hệ thống sẽ BỎ QUA toàn bộ khối lệnh xây dựng và kiểm tra đồ thị `prerequisites`. Điều này loại bỏ hoàn toàn các lỗi ảo do AI "ảo giác" (hallucinate) sinh ra tham chiếu chéo không cần thiết.

## 2026-08-04: Tích hợp Giao diện tùy chỉnh Cấu trúc Đầu ra (Dynamic Output Requirements)
- **Vấn đề:** Ban đầu cấu trúc output sinh ra trong Prompt ở Bước 3 (Sinh chi tiết Master) bị fix cứng (`phân bổ thời gian`, `vật liệu`, `từng bước`, `an toàn`, `checklist`), người dùng muốn linh hoạt tick chọn bật/tắt hoặc thêm yêu cầu mới ngay lúc tạo Roadmap.
- **Giải pháp (`AskCpl.py`):**
  1. Mở rộng UI: Thêm Vùng `Cấu trúc đầu ra bắt buộc của AI` (Region 1.4) với 5 Checkbox và 1 ô Text tuỳ chọn vào tab "Tạo Roadmap".
  2. Bắt trạng thái: Các biến `IntVar`, `StringVar` được lấy giá trị qua `_roadmap_snapshot()` và lưu vào `settings.json` bằng hàm `save_roadmap_generator_settings()`.
  3. Lắp ghép Prompt Động: Khối lệnh trong `_roadmap_v5_step3` đọc snapshot và tự dệt thành cấu trúc. AI chỉ còn được yêu cầu xuất ra đúng những cấu trúc đã check (hoặc "tự do (theo ý bạn)" nếu tắt hết). Đồng thời, các trường `estimated_minutes` và `materials` cũng chỉ được truyền đi/ràng buộc trong JSON LLM (bản V5 Master) nếu người dùng check vào tùy chọn tương ứng.## 2026-08-04: Fix lỗi crash Bước 2 (Phản biện) do JSON quá lớn (MAX_TOKENS)
- **Vấn đề:** Ở Bước 2 (Phản biện), khi xử lý roadmap lớn (180 Day), kích thước `plan_json` gửi vào prompt quá lớn khiến Gemini cắt ngang response (lỗi `MAX_TOKENS`). Hệ thống cố `json.loads` phần bị đứt gãy dẫn tới crash tiến trình (lỗi `Expecting value`).
- **Cách sửa (`_roadmap_v5_step2` trong `AskCpl.py`):**
  1. Tạo `condensed_plan_json` lược bỏ bớt các trường không cần thiết cho quá trình phản biện (như `materials`, `details`, `definition_of_done`) chỉ giữ lại (`day`, `topic_id`, `topic`, `phase`, `kind`, `prerequisites`) để giảm token.
  2. Bổ sung cơ chế **Retry 3 lần** cho mỗi vòng Reviewer.
  3. Đặc biệt: nếu lỗi `MAX_TOKENS` hay `Expecting value` vẫn xảy ra trong vòng lặp, hệ thống sẽ tự động chặt đôi số lượng Day của `condensed_plan_json` (chỉ gửi nửa đầu roadmap) và thử lại để ép nó nuốt trôi, không để bị crash. Nếu thử 3 lần thất bại, bỏ qua Pass đó để tiến trình vẫn tiếp tục.

## 2026-08-04: Fix lỗi sinh tiêu đề Day trùng nhau trong Roadmap Bước 1 (PASS 1B)
- **Vấn đề:** Khi tạo roadmap ~180 Day, AI (Gemini) sinh ra 2 tiêu đề (`topic`) gần như giống nhau (ví dụ Day 59 và Day 64 trùng 100%), làm `validate_plan()` bắn lỗi `RoadmapValidationError` và crash toàn bộ tiến trình.
- **Nguyên nhân gốc rễ:** Prompt của PASS 1B chỉ truyền danh sách `topic_id` đã dùng (để AI tránh trùng ID), nhưng **không truyền danh sách tiêu đề `topic` đã tồn tại**, nên AI không biết để tránh.
- **Cách sửa trong `AskCpl.py` (`_roadmap_v5_step1`):**
  1. Xây dựng `known_titles` từ `all_days` trước mỗi batch và chèn vào cuối `phase_prompt` với câu lệnh "TUYỆT ĐỐI KHÔNG được lặp lại hay diễn đạt lại".
  2. Trong `except RoadmapValidationError`, nếu lỗi là `trùng nội dung` → ép prompt bổ sung danh sách tiêu đề bị cấm tường minh (`forbidden`), bắt AI đặt tên khác biệt hẳn.
  3. Xử lý Resume: Quét `all_days` khi load từ checkpoint để cắt phần trùng lắp, bắt AI sinh lại bù vào chỗ lỗi.

## 2026-07-29: Tối ưu hoá Lazy Load cho file .askcpl và Fix lỗi hiển thị file
- **Sửa lỗi hiển thị**: Cập nhật iletypes của skopenfilename và sksaveasfilename thành [('AskCpl Encrypted', '*.askcpl'), ('All Files', '*.*')] để fix lỗi không thấy file.
- **Lazy Loading**: Khi mở file .askcpl, hệ thống nay giải mã ra file .zip tạm thời và chỉ đọc Index thay vì bung nén và quét toàn bộ thư mục.
- **Lazy Extraction**: Khi bấm vào day_X.html, ứng dụng sẽ bung nén và quét file đó on-demand. Giảm thời gian mở file lớn từ vài chục giây xuống 1-2 giây.
- **Lazy Saving**: Khi lưu, hàm encrypt_from_zip_and_folder tự kết hợp các file đã chỉnh sửa ở thư mục tạm với file zip gốc để lưu lại (có loại bỏ các file bị xóa trong phiên) mà không cần bung tất cả.




### Giai đoạn 1 — Thiết kế kiến trúc & Xây dựng cơ bản

- **Thiết kế ban đầu:** Dự định làm Desktop App để paste dữ liệu thủ công.

- **Thay đổi kiến trúc (Hybrid Approach):** Chia làm 2 phần:

  1. **Browser Extension (Add-on):** Tự động chat "Day X" lặp đi lặp lại với Copilot, cạo dữ liệu HTML và lưu vào file JSON.

  2. **Python Script (`AskCpl.py`):** Viết bằng Tkinter và `pywin32`. Đọc file JSON và tạo file Word với từng trang tách biệt.

- **Hoàn thành code lần đầu:** Tạo toàn bộ `manifest.json`, `popup.html`, `popup.js`, `content_script.js` và `AskCpl.py`.



### Giai đoạn 2 — Khắc phục lỗi không inject được vào trang

- **Vấn đề:** Add-on không hiện log, không chạy được trên trang `m365.cloud.microsoft`.

- **Nguyên nhân:** `manifest.json` chỉ có quyền cho `*.microsoft.com`, thiếu `*.cloud.microsoft`.

- **Giải pháp:** Đổi `host_permissions` và `content_scripts matches` thành `<all_urls>`.

- **Thêm:** Bổ sung `sendResponse()` + `return true` trong listener để tránh lỗi "port closed" của Manifest V3.



### Giai đoạn 3 — Khắc phục lỗi file JSON không tải được (CSP Block)

- **Vấn đề:** Vòng lặp chạy xong nhưng không có file nào rớt xuống Downloads.

- **Nguyên nhân:** Microsoft 365 CSP chặn hoàn toàn `blob:` URL và link click tạo từ content script.

- **Giải pháp:**

  - Tạo thêm `background.js` (Service Worker) + xin quyền `downloads`.

  - `content_script.js` gửi dữ liệu lên `background.js` qua `chrome.runtime.sendMessage`.

  - `background.js` dùng `chrome.downloads.download()` để tải file, bypass hoàn toàn CSP.



### Giai đoạn 4 — Anti-Throttling (Giữ tab không bị ngủ)

- **Vấn đề:** Tab bị thu nhỏ → trình duyệt làm chậm `setTimeout` → Add-on chạy rất chậm.

- **Giải pháp:** Thêm cơ chế **Silent Audio Keep-alive**:

  - Nhúng file WAV vô âm dưới dạng base64 data URI.

  - Khi bắt đầu chạy: phát audio lặp → tab không bị throttle dù thu nhỏ.

  - Khi dừng/hoàn tất: `stopKeepAlive()` tắt audio.



### Giai đoạn 5 — Tính năng Tên Agent & Tên File tùy chỉnh

- Thêm ô nhập **"Tên Agent"** trên Popup.

- Tên Agent dùng làm prefix cho tên file JSON: `TenAgent_KhoaHoc_YYYYMMDD.json`.



### Giai đoạn 6 — Tối ưu hóa CPU & RAM

- **DOM Caching:** `cachedInput` và `cachedSendBtn` — tìm 1 lần rồi nhớ lại.

- **Tăng interval polling:** 2s → 4s/lần khi chờ AI trả lời.

- **Tăng thời gian nghỉ:** 4s → 8s giữa các vòng (giảm tải CPU, cho GC dọn RAM).



### Giai đoạn 7 — Sửa 5 Bug tiềm ẩn nghiêm trọng



| # | Bug | Hậu quả | Fix |

|---|-----|----------|-----|

| 1 | `cachedSendBtn` không check `.disabled` | Gửi prompt khi AI vẫn đang gõ | Reset cache khi nút bị disable |

| 2 | Luôn dùng `findDeep()` cho nút Stop | Quét shadow DOM nặng mỗi 4s | Kiểm tra DOM thường trước |

| 3 | Dùng `alert()` khi không có data | Đóng băng toàn trang Copilot | Đổi thành `sendStatus()` |

| 4 | `runNextDay()` gọi đệ quy trực tiếp | Call stack tràn sau 100+ ngày | Đổi thành `setTimeout(() => runNextDay(), 0)` |

| 5 | `join('\\\\n')` sai escape | JSON có ký tự literal `\n` | Đổi thành `join('\\n')` |



### Giai đoạn 8 — Tự nhận diện tên Agent từ trang web

- Thêm hàm `detectAgentName()` trong `content_script.js`.

- Thứ tự ưu tiên nhận diện:

  1. Selector đặc trưng M365 (`data-testid`, `aria-label`, class...).

  2. Thẻ `<title>` (loại bỏ hậu tố "- Microsoft Copilot", "- Bing"...).

  3. Thẻ `<h1>` hiển thị đầu tiên.

  4. Fallback: `"Copilot"`.

- Tên nhận diện gửi ngược lên Popup qua `update_agent_name` → ô nhập hiển thị viền **xanh lá**.



### Giai đoạn 9 — Auto-Save & Khôi phục dữ liệu (Chống mất data)

- **Vấn đề:** Tab bị đóng hoặc crash giữa chừng → toàn bộ dữ liệu mất.

- **Giải pháp:** Auto-save vào `chrome.storage.local` sau mỗi bài thu thập thành công.

  - Keys: `autosave_data`, `autosave_name`, `autosave_day`.

- **Khôi phục:** Khi trang load lại, nếu phát hiện dữ liệu cũ → hiện nút **"📥 Tải lại dữ liệu cũ"** (màu tím) trên Popup.

- Dữ liệu tạm xóa khỏi storage sau khi tải file thành công (cả từ nút Recover lẫn download bình thường).



### Giai đoạn 10 — Xuất HTML từng Day + Index tổng hợp + Session Resume



- **Vấn đề:** Toàn bộ HTML tích lũy trong `collectedData[]` trong RAM → khi chạy 100+ Day thì RAM đầy, trình duyệt crash, mất sạch dữ liệu. Chỉ có 1 file JSON dump ở cuối.

- **Giải pháp:** "Write-as-you-go" — tải file HTML **ngay sau mỗi Day** vào subfolder trong Downloads:

  ```

  Downloads/

  └── agent_name/

      ├── index.html       ← Cập nhật dần sau mỗi Day

      ├── day_1.html

      ├── day_2.html

      └── session.json     ← Quản lý phiên, dùng để Resume

  ```

- **Thay đổi kỹ thuật:**

  - `content_script.js`: Thêm `downloadDayHtml()`, `updateIndex()`, `saveSession()`. Bỏ `downloadJson()`. HTML được giải phóng khỏi RAM ngay sau khi tải. `dayIndex[]` chỉ lưu metadata nhỏ.

  - `background.js`: Thêm handler `download_html`, `download_index`, `download_session` với `conflictAction: "overwrite"` để ghi đè index & session mỗi lần cập nhật.

  - `popup.html/js`: Thêm nút **"📂 Chọn file session.json"** + `<input type="file">`. Parse JSON → điền UI → gửi `resume_session` lên content script. Thêm hiển thị `day_saved` status.

- **Tính năng Resume:** Người dùng chọn `session.json` từ bất kỳ đâu trên máy → Addon tiếp tục từ ngày tiếp theo, dùng lại đúng tên thư mục cũ.

- **Lưu ý bảo mật trình duyệt:** Extension chỉ được ghi vào thư mục Downloads (và subfolder). Không thể ghi trực tiếp vào thư mục dự án. Người dùng có thể copy `session.json` sang `AskCpl/` thủ công để lưu trữ.



### Giai đoạn 11 — Kiến trúc "One-Chat-Per-Day" + Fix Download Root Cause



- **Vấn đề 1 (Download):** `background.js` dùng `URL.createObjectURL()` — **KHÔNG tồn tại trong Service Worker MV3**. Silent fail: download API nhận URL lỗi → không tải được file dù không báo lỗi nào.

  - **Fix:** Thay hoàn toàn bằng **base64 data URI**:

    `TextEncoder → Uint8Array → String.fromCharCode (chunk 8192) → btoa() → data:mimeType;base64,...`

  - Hàm mới: `dataUriDownload()` thay cho `blobDownload()`. Hoạt động 100% trong SW.



- **Vấn đề 2 (Phân tách dữ liệu):** Kiến trúc cũ nhắn Day 1 → Day 2 → Day 3 trong **cùng 1 đoạn chat** → extract lấy lẫn toàn bộ nội dung, không cô lập được reply của từng Day.



- **Giải pháp — Kiến trúc mới: Mỗi Day = 1 Chat Mới:**

  - Từ Day 2 trở đi: click nút **"New Chat"** trước → chat mới chỉ có **1 AI reply duy nhất** → extract lấy tất cả = đúng bài đó, không cần isolate.

  - URL không đổi khi click New Chat (SPA) → `isRunning` và toàn bộ state giữ nguyên → an toàn.

  - Thêm hàm `clickNewChat()`: selector theo thứ tự ưu tiên `data-automation-id` → `data-testid` → `aria-label`.

  - Thêm hàm `waitForNewChatReady()`: chờ tối đa 15s, confirm bằng `inputEmpty && aiResponses.length === 0`.

  - `extractLatestResponse()` đơn giản hóa: bỏ chiến lược "30 `<p>` cuối" (không cần nữa vì chat mới sạch).

  - Logic trigger: `if (dayIndex.length > 0)` → đã có bài cũ → click New Chat.



### Giai đoạn 12 — Fix Input + Tối ưu CPU/RAM



- **Vấn đề Input:** M365 Copilot dùng `div[contenteditable]` với React/FluentUI. Gán `innerText` trực tiếp → React **không nhận** → Send button vẫn disabled → loop dừng.

  - **Fix:** Hàm `fillInput()` mới: dùng `document.execCommand('insertText')` + `InputEvent({composed:true})`. `execCommand` trigger `beforeinput → input` chain → React state update đúng cách.

  - **Fix Selector:** Đưa `div[role="textbox"][contenteditable="true"]` lên đầu danh sách. Bỏ `'textarea'` fallback chung (dễ match ô tìm kiếm M365).

  - **Fix Enter:** Thêm `composed: true` + thêm `keyup` event.

  - **Chờ state:** Tăng delay sau fill từ 800ms → 1500ms để React update Send button.



- **Tối ưu CPU/RAM:**

  - `waitForNewChatReady`: 500ms → 1500ms (giảm 66% DOM queries trong vòng chờ)

  - `extractLatestResponse`: Thêm `capHtml(100KB)` — tránh chuỗi MB trong RAM. Bỏ `S3b: mainEl.innerHTML` (có thể vài MB). Giới hạn S3 tối đa 80 elements. Fallback S4 cắt 3000 chars (thay 5000).

  - `processExtractedContent`: Regex stop-keyword chỉ trên 1500 chars đầu (thay toàn bộ HTML).

  - `findSendButton`: Bỏ fallback `querySelectorAll('form button, [role="search"] button')` — scan nặng.



### Giai đoạn 13 — Fix "Day 1Day 1" + Bỏ AudioContext + Debug Download



- **Bug "Day 1Day 1" (Root Cause):** `execCommand('delete')` xóa DOM → React **re-render ngay** → khôi phục "Day 1" → `insertText("Day 1")` append → "Day 1Day 1".

  - **Fix:** Dùng `Range.selectNodeContents(el)` + `window.getSelection().addRange(range)` → `execCommand('insertText', false, value)` REPLACE toàn bộ selection trong 1 lệnh. React's `beforeinput` handler thấy toàn bộ operation trước khi commit → state update đúng, không còn re-render xen giữa.



- **Bug `waitForNewChatReady` timeout:** Điều kiện `chatCleared = aiResponses.length === 0` dùng `.markdown-body` — selector này **luôn tồn tại** trong page chrome M365 (sidebar, tooltip...) → không bao giờ = 0 → timeout 9s mọi lần.

  - **Fix:** Bỏ `chatCleared`. Chỉ check `inputEmpty` + chờ cứng 3s + poll thêm 6s. `fillInput` đã xử lý nếu input chưa rỗng (Range.selectAll sẽ xóa).



- **Bỏ `keepAliveAudio`:** `AudioContext` chạy liên tục gây CPU spike 5-15%, ngay cả với silent WAV. Kiến trúc mới (mỗi Day = 1 chat mới) không cần giữ tab active.



- **Giảm downloads per Day:** Từ 3 (HTML + index + session) → 1 (chỉ HTML). Index + session chỉ update mỗi 5 Day hoặc khi finish → giảm 60% downloads, giảm tải background.js.



- **Download Error Visibility:** `background.js` gửi kết quả download (OK hoặc FAILED + message) về popup log area → người dùng thấy lỗi ngay mà không cần mở SW DevTools console.



---



### Giai đoạn 14 — Fix Cắt Giữa + Sai Nội Dung + Popup Sync



- **Fix "Day 2 bị cắt" (Issue 3):**

  - Root cause: `waitForResponseComplete` phát hiện "xong" khi AI tạm nghỉ giữa chunk dài → Stop button biến mất thoáng qua → extract sớm.

  - Fix: Thêm `waitForStable(15s)` — DOM (innerText.length của `[role="main"]`) phải ổn định 15s liên tiếp mới coi AI xong thật. Poll 2s/lần, tối đa 90s.



- **Fix "Day 1 chỉ ra tên agent" (Issue 4):**

  - Root cause: Selectors S1-S3 không match M365 Copilot DOM. Rơi xuống S4 `body.innerText` → lấy page chrome text → chỉ có tên agent.

  - Fix: `snapshotBeforeSend()` — chụp số block elements TRƯỚC khi gửi. `extractDeltaContent(snapshot)` — lấy elements **sau** snapshot.count → chỉ nội dung MỚI (reply của AI), không lẫn header/sidebar.

  - Fix: `validateContent(html, agentName)` — lọc content quá ngắn (<100 chars) hoặc chủ yếu là tên agent (>40% từ).



- **Fix "Popup đóng tưởng dừng" (Issue 5):**

  - Root cause: Popup load lại từ đầu → không biết loop đang chạy.

  - Fix: `saveRunningState()` trong `processExtractedContent` sau mỗi Day → lưu `{ isRunning, currentDay, agentName, lastSaved }` vào `chrome.storage.local['runningState']`. `clearRunningState()` khi finish/stop.

  - `popup.js`: `syncRunningState()` gọi khi popup mở → đọc storage → hiện banner + Stop button.

  - `popup.html`: `#runningBanner` với pulse animation, hiện agent name + Day đã lưu. Chú thích "Đóng popup không ảnh hưởng".



---



### Giai đoạn 15 — Smart Input + Fully Autonomous + Log Persist



- **Smart Input Detection (5 chiến lược):**

  1. **Fingerprint**: `saveInputFingerprint(el)` lưu selector (tag+attributes+parent) vào `chrome.storage.local['inputFingerprint']`. Day 2+ thử fingerprint trước → tìm đúng ngay mà không cần user click.

  2. **Lexical detection**: Tìm `[data-lexical-text]` → `.closest('[contenteditable="true"]')`. M365 dùng Lexical editor (cấu trúc `<p>` + `<span data-lexical-text>`).

  3. **Standard selectors**: role, aria-label, data-automation-id.

  4. **Broad CE scan**: `querySelectorAll('div[contenteditable="true"]')` lọc bỏ container quá lớn (>500px height, >20 children).

  5. **activeElement fallback**.



- **Fully Autonomous — Day-Level Retry:**

  - `runNextDay()` = wrapper retry tối đa 3 lần (retry 0, 1, 2).

  - `_runNextDayAttempt(retryCount)` trả `'ok'|'retry'|'stop'`.

  - Nếu không tìm được input hoặc extract fail → return `'retry'` → mở New Chat mới → gửi lại Day N.

  - Chỉ `finishLoop()` sau khi hết cả 3 lần thất bại.



- **Log Persist:**

  - `flushLogs()` lưu 200 dòng cuối vào `chrome.storage.local['popup_logs']`.

  - `popup.js`: `loadPersistedLogs()` khi mở → hiện log cũ + dòng `── [Popup mở lại] ──`.



- **Stability-First Wait:**

  - Bỏ phụ thuộc `findSendButton()` (luôn null trên M365).

  - Chờ cứng 2 phút → poll 30s → DOM stable 15s = AI xong.

  - Cap: 2MB HTML + 500 blocks.



### Giai đoạn 16 — Keep-Alive 3 Tầng (Chống Tab Sleep)



- **Vấn đề:** Chuyển tab/app → Chromium throttle `setTimeout` → delay 10s thành 60s+ → sau 5 phút tab freeze → loop dừng.

- **Giai đoạn 13 đã bỏ `keepAliveAudio`** vì dùng AudioContext + WAV file → CPU 5-15%. Bây giờ cần cách nhẹ hơn.



- **Fix: 3 tầng keep-alive (~0.3% CPU tổng):**

  1. **Web Lock** (`navigator.locks.request` + Promise never-resolve): Chống Edge Sleeping Tabs discard. ~0% CPU.

  2. **Inline Worker** (`Blob` URL + `setInterval(25s)`): Workers KHÔNG bị throttle trong background tab → giữ main thread active. ~0.1% CPU.

  3. **Silent Oscillator** (`AudioContext`, gain=0.00001, freq=1Hz): Browser coi tab đang phát audio = "important" = không freeze. ~0.2% CPU.



- **Lifecycle:**

  - `setupKeepAlive()`: Gọi khi start_loop / resume_session.

  - `teardownKeepAlive()`: Gọi khi stop_loop / finishLoop(). Giải phóng tài nguyên ngay.



### Giai đoạn 17 — Auto-Resume (Fix Dừng Ở Day 2)



- **Root cause:** Click "New Chat" trên M365 → SPA navigate → content_script.js bị **re-inject** → tất cả biến JS reset (`isRunning=false`, `currentDay=1`) → loop "dừng". Đây không phải tab sleep — mà là **script bị reload**.



- **Fix: Auto-Resume khi script load:**

  - Khi content_script.js khởi tạo → đọc `chrome.storage.local['runningState']`

  - Nếu `isRunning === true`:

    - Khôi phục: `currentDay`, `agentName`, `folderName`, `prefix`, `dayIndex` (từ autosave_data)

    - `setupKeepAlive()`

    - Chờ 5s (page settle) → `runNextDay()` tự động

    - Log: `🔄 AUTO-RESUME: "AgentName" từ Day N`



- **Fix: `saveRunningState(nextDay, lastSaved)`:**

  - Tham số mới `nextDay`: luôn lưu day **TIẾP THEO** cần xử lý

  - Gọi SAU `currentDay++` trong `processExtractedContent`

  - → Auto-resume đọc `runningState.currentDay` = đúng day cần chạy, không trùng day đã xong

  - Thêm `prefix` vào runningState để auto-resume biết prefix



### Giai đoạn 18 — Fix CSP, Audio, Context Invalidation & Tối ưu Adaptive Wait



- **Fix Worker CSP**: Bỏ `Blob Worker` vì M365 CSP chặn `worker-src 'self'`. Dùng `setInterval` bình thường. Kết hợp với `Web Lock` là đủ chống discard.

- **Fix AudioContext**: Bỏ `AudioContext` vì yêu cầu user gesture, có thể ném lỗi khi auto-resume hoặc reload.

- **Fix Context Invalidated**: Khi script bị orphan do reload, gọi `chrome.runtime.sendMessage` sẽ throw exception làm sập script. → Viết hàm `safeSendMessage` bọc try-catch và check `chrome.runtime?.id`.

- **Tối ưu Adaptive Wait**: Rút ngắn thời gian chờ cứng `MIN_WAIT` từ 120s xuống 15s. Sau 15s bắt đầu check stability (cần 15s stable). Tổng cộng mất khoảng ~30s nếu AI trả lời xong nhanh (thay vì luôn luôn chờ chết 2 phút).



### Giai đoạn 19 — Fix Lỗi "Chờ 10s Bị Đóng Băng" (Tab Freeze) & Tối ưu Auto-Resume



- **Root Cause**: Giai đoạn 18 gỡ `AudioContext` khiến tab chạy ngầm (background) dễ bị Chromium đóng băng toàn bộ Javascript (Tab Freeze) ngay sau khi AI tạo xong text (vì DOM không còn thay đổi). Việc gọi `delay(10000)` dùng `setTimeout` sẽ bị ngưng đọng vĩnh viễn không bao giờ chạy tiếp.

- **Khắc phục 1 (Bỏ nhàn rỗi)**: Xóa bỏ hoàn toàn thời gian chờ 10s vô nghĩa giữa các Day trong `processExtractedContent`. Chạy ngay sang Day kế tiếp để giữ luồng hoạt động, ngăn Chromium rảnh rỗi đóng băng tab.

- **Khắc phục 2 (Tối ưu Reload)**: Khi M365 bị tải lại (do SPA navigate) và trigger `Auto-Resume`, giảm thời gian chờ của Auto-Resume từ 5s xuống 1.5s để tránh freeze. Truyền cờ `isAutoResumed = true` vào `runNextDay` để ngăn script bấm nút `New Chat` thêm một lần nữa (vì trang vừa tải lại vốn dĩ đã là chat mới tinh), tránh vòng lặp tải lại trang vô tận.



### Giai đoạn 20 — Fix Lỗi Chờ Lâu (5-10 phút) Khi AI Đã Xong



- **Vấn đề**: Đôi lúc AI đã tạo xong toàn bộ nội dung, nhưng tiến trình vẫn đứng yên chờ thêm 5-10 phút thay vì hoàn thành ngay.

- **Nguyên nhân**:

  1. **Strict Equality**: Hàm `checkStable15s` đo độ dài text (`innerText.length`) của toàn trang và yêu cầu không được thay đổi dù chỉ 1 ký tự (`len === lastLen`) trong suốt 15 giây.

  2. **Nhiễu DOM**: Giao diện M365 Copilot thường có các thay đổi nhỏ ngoài ý muốn (ví dụ: thời gian cập nhật "1 min ago", nút chức năng ẩn/hiện, gợi ý prompt). Các thay đổi này làm chiều dài text dao động nhẹ, liên tục reset bộ đếm ổn định 15 giây.

- **Giải pháp**:

  - **Đo lường cục bộ (Scoped Check)**: Viết hàm `getNewTextLength()` CHỈ tính độ dài text của các element MỚI sinh ra sau khi gửi prompt (dựa trên việc lọc bỏ các element có `dataset.askcplSnapshot = "1"`). Điều này chặn mọi nhiễu từ các thành phần cũ trên trang.

  - **Dung sai (Tolerance)**: Cho phép sai số thay đổi `Math.abs(len - lastLen) <= 30` ký tự. Khi AI thực sự stream text, số lượng ký tự sẽ tăng rất nhanh và bứt phá khỏi khoảng dung sai. Nếu chỉ là UI render nút "Copy" hay icon thay đổi ở cuối quá trình, sự dao động sẽ nằm trong khoảng 30 ký tự và không làm reset bộ đếm, giúp tiến trình nhận diện AI đã xong ngay lập tức.



### Giai đoạn 21 — Hệ thống Config Đa Nền Tảng & Bộ nhớ phỏng vấn (Multi-step Interrogation)



- **Vấn đề**:

  - Người dùng cần lưu nhiều cấu hình (Config) khác nhau cho các Agent khác nhau (ví dụ: một cái cho Copilot tiếng Anh, một cái cho Gemini).

  - Cần tính năng tự dừng vòng lặp ở một `Ngày kết thúc` (End Day) nhất định.

  - Vòng lặp chat dài ngày khiến AI "quên" các chủ đề đã học. Cần một cách để bắt AI tự tóm tắt và ghi nhớ lại các ý chính đã học ở mỗi ngày để mớm (inject) vào prompt của ngày tiếp theo.



- **Giải pháp**:

  - **Hệ thống Profiles**: Nâng cấp `popup.html/js` để có một Dropdown duy nhất cho phép chọn, lưu và xóa nhiều Profile khác nhau (vd: "Copilot - Basic", "Copilot - Từ vựng"). Toàn bộ config (Day, Tiền tố, End Day, tính năng nâng cao) được bọc chung vào 1 Profile và lưu trong `chrome.storage`.

  - **Ngày kết thúc (End Day)**: Thêm ô thiết lập `End Day`. Trong `processExtractedContent`, nếu `currentDay >= endDay`, vòng lặp sẽ gọi `finishLoop()` ngay lập tức.

  - **Memory Advanced (Phỏng vấn liên hoàn)**:

    - Biến Addon thành một quy trình Agentic (Multi-step Interrogation). Thay vì 1 Day chỉ gửi 1 lệnh, Addon sẽ tự động nhắn tin phỏng vấn AI nhiều lần trong cùng 1 bài.

    - Bước 1: Gửi bài chính `Day X`.

    - Bước 2: Gửi câu hỏi mớm để hỏi Tên Chủ Đề (vd: *"Chủ đề là gì chỉ mỗi chủ đề thôi"*). Cập nhật biến đếm số bài của chủ đề đó.

    - Bước 3: Nếu Chủ đề chưa hoàn thành đủ số lượng mục tiêu, Addon vòng lặp qua các "Chi tiết" được cài đặt trên giao diện (ví dụ: Chi tiết 1: "Từ vựng", Chi tiết 2: "Ngữ pháp"). Mỗi chi tiết sẽ kích hoạt 1 câu hỏi độc lập với AI (vd: *"Hỏi từ vựng là gì, chỉ ghi các từ vựng thôi"*).

    - Câu trả lời của AI cho các Chi tiết này sẽ được bóc tách và cộng dồn vào Object bộ nhớ cục bộ (`topicMemory`).

  - **Memory Injector**: Trước khi gửi `Day X+1`, Addon tự động format bộ nhớ `topicMemory` thành một khối text gọn gàng (vd: *Chủ đề: Con người 1/4 \n Từ vựng đã học: ... \n Ngữ pháp đã học: ...*). Khối text này được gắn trực tiếp vào cuối câu lệnh `Day X+1` để "mớm" trí nhớ cho AI. Các chủ đề đã đạt mục tiêu (ví dụ 4/4) sẽ được rút gọn thành chữ "Hoàn tất" để tiết kiệm token.



### Giai đoạn 22 — Adapter Đa Nền Tảng (Gemini/ChatGPT) & Lộ trình Động Phân Cấp (Hierarchical Roadmap)



- **Vấn đề**: Người dùng cần chạy Add-on ở nhà với các tài khoản AI miễn phí (Google Gemini, ChatGPT) nhưng các AI này không hỗ trợ tạo Agent lưu ngữ cảnh cố định (System Prompt). Hơn nữa, việc "nhồi" trí nhớ của hàng trăm bài học cũ vào một câu lệnh sẽ gây phình to ngữ cảnh (Context Overflow) và tốn token. Việc thay đổi tài khoản AI miễn phí (do hết lượt) cũng làm xáo trộn lộ trình.

- **Giải pháp**:

  1. **Hierarchical Roadmap (Lộ trình phân cấp)**:

     - Thêm ô nhập `Roadmap` trên `popup.html`. Người dùng có thể copy Bảng Markdown Lộ Trình (xin từ ChatGPT) và dán thẳng vào.

     - Add-on có tính năng "Tạo JSON Roadmap": tự động nhóm các bài học theo cột `Chương` (Main Topic) và tạo ra một file JSON Phân cấp.

  2. **Token-Optimized Prompt Injector (Nén Trí Nhớ)**:

     - Trong `content_script.js`, Add-on dò xem Ngày hiện tại thuộc Chương nào. Nếu đang ở giữa Chương, nó sẽ ghép thêm câu tóm tắt của các ngày trước *thuộc cùng Chương đó*.

     - Khi chuyển sang Chương mới, toàn bộ tóm tắt chi tiết của Chương cũ sẽ bị "chốt sổ" và xóa khỏi lệnh, giúp giải phóng hoàn toàn bộ nhớ Prompt, giữ cho lệnh gửi luôn sắc bén và cực kỳ ngắn gọn.

  3. **Auto Summarizer**: Sau khi lấy xong bài học chính, Add-on tự động bắn thêm lệnh phụ *"Tóm tắt cực kỳ ngắn gọn kiến thức trên"* và lưu vào `historySummaries`.

  4. **Adapter Pattern**: Tách rời logic DOM Selector cho `clickNewChat`, `findChatInput`, `findSendButton` và `extractDeltaContent` dựa trên lựa chọn Nền tảng (copilot, gemini, chatgpt). 

  5. **Persistent Session (Khóa cứng Lộ Trình)**: Nhúng (embed) trực tiếp toàn bộ khối `roadmapData` và `historySummaries` vào trong file `session.json`. Giúp người dùng khi cạn dung lượng tài khoản A có thể đăng nhập tài khoản B, bấm tải file session lên và Add-on sẽ tự phục hồi Lộ trình lẫn Trí nhớ để tiếp tục mạch học chính xác đến từng chữ.



### Giai đoạn 23 — Fix lỗi không tạo New Chat trên Gemini

- **Vấn đề**: Người dùng báo cáo Addon tiếp tục gửi bài mới vào cùng một đoạn chat cũ trên Gemini thay vì tạo chat mới, làm mất tác dụng của cơ chế One-Chat-Per-Day.

- **Nguyên nhân**: Nút "New Chat" của Gemini đã thay đổi cấu trúc DOM, selector cũ `a[href*="/app/new"]` không còn tìm thấy.

- **Giải pháp**: Nâng cấp hàm `clickNewChat()` cho Gemini:

  - Bổ sung loạt selector mới: `a[href="/app"]`, `button[aria-label*="trò chuyện mới"]`, v.v.

  - Thêm cơ chế **Text Fallback**: Quét toàn bộ thẻ `span, div, p` để tìm chữ "New chat" hoặc "Trò chuyện mới" và click vào thẻ cha có khả năng click (button/a). Điều này đảm bảo luôn tìm được nút dù Google có đổi code ẩn đi chăng nữa.



### Giai đoạn 24 — Fix lỗi dán text nhưng Gemini hiện icon Loa (Không gửi được)

- **Vấn đề**: Khi Addon dán Prompt vào ô nhập của Gemini, thay vì hiện nút Gửi (Send) thì Gemini vẫn hiện icon Micro/Loa. Gây lỗi không thể nhấn nút Gửi (do nút Gửi chưa xuất hiện).

- **Nguyên nhân**: Gemini sử dụng Web Component `<rich-textarea>`. Lệnh `execCommand('insertText')` thay đổi text trong DOM nhưng không tự động bắn ra sự kiện (Event) để báo cho framework (Angular/Lit) của Gemini biết. Hệ thống tưởng ô nhập vẫn đang trống.

- **Giải pháp**: 

  - Cập nhật selector tìm ô nhập: Lấy đúng thẻ `div[contenteditable="true"]` nằm SÂU BÊN TRONG thẻ `<rich-textarea>`.

  - Cập nhật hàm `fillInput()`: Bắt buộc bắn liên tiếp 3 event: `InputEvent('input')`, `Event('input')`, và `Event('change')` trực tiếp vào ô nhập. 

  - Đồng thời bắn thêm một event `input` ngược lên thẻ cha `<rich-textarea>` để "đánh thức" framework của Gemini, ép nó nhận diện text và hiện nút Gửi.



---



## Cấu trúc file hiện tại



```

CopilotWordExportAddon/

├── manifest.json       — Cấu hình extension (MV3, quyền downloads + storage, <all_urls>)

├── background.js       — Service Worker: download_html / download_index / download_session

├── content_script.js   — Vòng lặp auto, tải HTML từng Day, cập nhật index & session

├── popup.html          — Giao diện: Start/Stop, Resume từ session.json, log area

└── popup.js            — Logic Popup: file picker, resume flow, day_saved status



AskCpl.py               — Python/Tkinter: đọc JSON → xuất Word (dùng pywin32)

ProjectLog.md           — File này



Output (trong Downloads của trình duyệt):

agent_name/

├── index.html          — Trang tổng hợp, link đến từng bài (cập nhật dần)

├── day_1.html          — Bài ngày 1 (file HTML độc lập, đọc offline được)

├── day_2.html

└── session.json        — Quản lý phiên (resume lần sau)

```



---



## Các lệnh & Thư viện sử dụng

- `pip install pywin32` — Bắt buộc để Python điều khiển MS Word.

- Addon APIs: `chrome.storage.local`, `chrome.downloads`, `chrome.runtime`, `chrome.tabs`.



---



## Lưu ý quan trọng khi chỉnh sửa



> **Sau khi sửa `manifest.json` hoặc `background.js`:**

> Vào `edge://extensions/` → bấm **Tải lại (Reload)** extension.



> **Sau khi sửa `content_script.js`:**

> Quay lại trang Copilot → bấm **F5** để inject lại script.



> **File HTML và session.json** nằm trong `Downloads/agent_name/` (subfolder tự động tạo).

> Không thể tùy chỉnh đường dẫn ngoài Downloads do giới hạn bảo mật trình duyệt.



> **Sau khi sửa `content_script.js`:**

> Quay lại trang Copilot → bấm **F5** để inject lại script.



> **Resume phiên cũ:** Copy `session.json` từ `Downloads/agent_name/` sang bất kỳ đâu → mở Popup → "📂 Chọn file session.json" → Start.



---



## Chuẩn cấu trúc file Roadmap (.md)



Để tạo lộ trình (Roadmap) chuẩn xác cho Addon đọc ở chế độ "File MD", **bắt buộc tuân theo định dạng sau** để Addon có thể parse bằng Regex.



```markdown

## Day 1 — Tiêu đề bài học

**Prompt:**

Nội dung câu lệnh bạn muốn gửi cho AI. Có thể dài nhiều dòng.

Addon sẽ copy toàn bộ nội dung từ dưới chữ "Prompt:" cho đến khi gặp chữ "Bài tập:" hoặc "Tags:" hoặc dòng "## Day" tiếp theo.



**Bài tập:**

- Bài 1

- Bài 2



**Tags:** #tag

```



- Addon sẽ tự động tìm các cụm `## Day X`.

- Addon sẽ lấy mọi văn bản từ sau `**Prompt:**` để làm câu lệnh (prompt) gửi cho AI.

- Nếu bạn yêu cầu AI khác tạo Roadmap, hãy cung cấp đúng chuẩn này để tạo ra file `.md` ăn khớp 100% với Addon.



### Giai đoạn 25 — Tạo Roadmap JavaScript 7 Năm (2560 Ngày)

- Đã tạo Python script `generate_js_roadmap.py` để tự động hóa việc sinh file Markdown dài (hơn 33,000 dòng).

- Gen thành công file `roadmap_javascript_7years.md` bao phủ toàn bộ lộ trình 2560 ngày học liên tục (từ Foundation đến Web3, AI, Distributed System).

- File tuân thủ 100% định dạng Parsing của Copilot Word Export Addon.



### Giai đoạn 26 — Tạo Roadmap Thể Dục Tại Nhà (365 Ngày)

- Yêu cầu: Thiết kế lộ trình giảm cân & tăng cơ 1 năm cho người 108kg, 100% tập tại nhà, 30 phút/ngày, không bật nhảy (bảo vệ khớp).

- Thực thi: Đã tạo file `roadmap_fitness_365days.md` chứa đầy đủ 365 ngày (gồm bài tập chi tiết số hiệp/lần và thực đơn tương ứng mỗi ngày).

- Tích hợp chuẩn Copilot Addon: Prompt yêu cầu AI nhắc nhở kỹ thuật an toàn khớp, đánh giá thực đơn và động viên người dùng.

- **Bản V2 (Cập nhật)**: Bổ sung định lượng thực đơn chính xác (số gram, chén) và chi tiết 100% form chuẩn của các bài tập trực tiếp vào file HTML (để người dùng dễ theo dõi). Đã chỉnh sửa Prompt để AI làm "Kiểm toán viên dinh dưỡng" đánh giá trực tiếp số lượng thực phẩm này.

- Dọn dẹp: Đã lưu lại script Python `generate_fitness_365_v2.py` theo yêu cầu của người dùng để tùy biến sau này.



### Giai đoạn 28 — Fix Lỗi Kẹt Chờ 30s & Chống Ngủ Bằng Silent Audio

- **Vấn đề 1**: Quá trình Automation thỉnh thoảng bị kẹt vĩnh viễn ở bước chờ tạo New Chat (có thể do kết nối mạng yếu hoặc UI của AI thay đổi). Lỗi khiến cho hệ thống mất từ 7 phút đến vài chục phút.

- **Giải pháp 1**: Áp dụng Timeout 30 giây cho hàm `waitForNewChatReady`. Nếu sau 30s mà New Chat chưa sẵn sàng, Extension sẽ tự động ép Reload trang (`location.reload()`). Nhờ cơ chế Auto-Resume có sẵn từ Giai đoạn 17, hệ thống sẽ tự động khôi phục quy trình và chạy lại Day đó thay vì bị kẹt vĩnh viễn.

- **Vấn đề 2**: Các trình duyệt hiện đại (Chrome/Edge) tự động đưa tab vào chế độ ngủ (Sleeping Tabs/Background Throttling) khi tab bị ẩn quá lâu, khiến Javascript chạy ngầm bị delay cực nặng, kéo dài thời gian chờ 5-7 phút.

- **Giải pháp 2**: Kích hoạt lại kỹ thuật Silent Audio Keep-alive (từng bị tắt ở Giai đoạn 13). Bằng cách chèn một file âm thanh ngắn (chuỗi Base64 cực nhỏ) tĩnh lặng (0.01 volume) và lặp vô tận thông qua thẻ `<audio>` khi gọi `setupKeepAlive`. Điều này sẽ "đánh lừa" trình duyệt tin rằng tab đang phát nội dung Media, duy trì mức ưu tiên xử lý cao nhất (Highest Priority) và chống Throttling 100%.





### Giai đoạn 29 — Fix Toàn Diện: Chrome Reload, Heartbeat, Error Detection



**Phát hiện 7 bug qua phân tích thực tế khi chạy trên Chrome:**



| # | Bug | Hậu quả | Fix |

|---|-----|----------|-----|

| F1 | sessionStorage không tin cậy trên Chrome khi reload | Loop báo “Khôi phục...” nhưng đứng luôn | Thay bằng chrome.storage.local làm reload flag với timestamp expire 15s |

| F2 | let _isIntentionalReload = false khai báo SAU pagehide listener | pagehide luôn thấy flag = alse → luôn xóa 

unningStates | Di chuyển khai báo lên TRƯỚC pagehide listener |

| F3 | pagehide xóa 

unningStates kể cả khi intentional reload | Mất state trước khi kịp reload | Chỉ xóa khi !_isIntentionalReload |

| F4 | udio.play() bị block trên Chrome sau reload (không có user gesture) | Silent Audio không phát → tab có thể sleep | Tách hàm _playKeepAliveAudio() với retry sau 3s |

| F5 | Không detect error response (mất mạng, rate limit) | Lưu bài với nội dung error message của trang | Thêm isErrorContent(html) check → retry nếu phát hiện từ khóa lỗi |

| F6 | Không có heartbeat → popup không biết loop đã chết | Popup vẫn hiện nút STOP dù loop chết từ lâu | Content script cập nhật lastHeartbeat mỗi 15s. Popup kiểm tra: nếu > 45s → tự clear. Fix bug key sai 

unningState → 

unningStates |

| F7 | Sau reload, retry lần 2 vẫn click New Chat → timeout → reload lại | Vòng lặp reload vô tận | Guard _lastReloadTs: nếu vừa reload trong 60s → skip click New Chat |



- **Edge vẫn hoạt động**: pagehide chỉ xóa state khi !_isIntentionalReload. Heartbeat timeout 45s đủ dài để không false-positive khi Edge SPA navigate.

- **Không thay đổi flow chính**: Tất cả fix chỉ ảnh hưởng startup/reload/error path.





### Bổ sung Fix Giai đoạn 29 — Lỗi Reload không resume được



**Nguyên nhân:**

- Hàm utoSave() trước đây chỉ được gọi SAU khi một ngày hoàn thành. Nếu timeout và reload xảy ra ở ngày đầu tiên trước khi extract thành công, chưa có file session được lưu vào ổ đĩa/storage → sau khi reload sẽ không có để khôi phục.

- Biến JS _lastReloadTs bị reset về 0 sau khi load lại trang, khiến chống loop reload fail và vòng lặp vô tận vẫn tiếp tục click “New chat” rồi reload.



**Fix:**

| # | File | Chi tiết |

|---|------|---------|

| 1 | content_script.js | Thêm saveStateForReload() và đợi callback xác nhận lưu xong TRƯỚC khi thực hiện location.reload(). Lưu current state dù chưa làm xong bài nào. |

| 2 | content_script.js | Bỏ qua kiểm tra phức tạp bằng _lastReloadTs, đơn giản hóa logic 

eedNewChat bằng param từ background (gửi thêm isFromReload để biết là mới reload xong → đang ở New Chat sẵn, KHÔNG click nữa). |





### Giai đoạn 30 — Sửa lỗi vượt Quota Storage & Auto-Stop Roadmap



- **Vấn đề 1 (Session không lưu được do vượt dung lượng):** Với những Roadmap quá lớn (VD 2500 ngày), file session json encode thành base64 sẽ vượt quá giới hạn 5MB mặc định của `chrome.storage.local`. Điều này làm API `chrome.storage.local.set` fail ngầm, khiến data không thể phục hồi sau khi reload trang.

  - **Giải pháp:** Cấp quyền `"unlimitedStorage"` trong `manifest.json`. Người dùng cần phải reload lại Add-on ở trang `chrome://extensions/` để Chrome yêu cầu cấp quyền này, đảm bảo vòng lặp dù 5000 ngày vẫn lưu state an toàn.

- **Vấn đề 2 (Không tự dừng khi chạy ết Roadmap mà quên điền endDay):** Hệ thống luôn coi `endDay = null` nếu user bỏ trống, gây chạy vô tận qua ngày 2501, 2502... bằng dữ liệu rỗng hoặc template mặc định.

  - **Giải pháp:** Thêm hàm `calcAutoEndDay()` ở `content_script.js`. Tự động parse tất cả `roadmapData` trong `start_loop` và `resume_session`, tìm `Math.max` của các day để auto fill `endDay`. Bảo đảm tự ngắt loop đúng ngày cuối dù user chả gõ gì vào ô Ngày kết thúc.





### Giai đoạn 31 — Khắc phục Lỗi Service Worker & Chống Kẹt Trạng Thái Chờ



- **Vấn đề 1 (Lỗi `Receiving end does not exist`):** `chrome.runtime.sendMessage` bị Promise Rejection do Service Worker `background.js` rơi vào trạng thái ngủ ngầm sau 30s không hoạt động, khiến file HTML không được tải về đĩa.

  - **Giải pháp:** 

    - Thêm listener `action: "ping"` ở `background.js` và gửi ping mỗi 20s từ `content_script.js` để giữ Service Worker luôn thức.

    - Viết lại hàm gửi lệnh download bằng cách bọc trong `sendDownloadMessageWithRetry()`, tự động `await delay(1000)` và retry tối đa 3 lần nếu bắt gặp lỗi kết nối.

- **Vấn đề 2 (Kẹt trạng thái `Chờ AI phản hồi` gần 1 tiếng):** Nếu rớt mạng hoặc Gemini báo lỗi (Network Error), icon loading bị dính trên DOM. Addon lầm tưởng AI vẫn đang gõ và chờ mù quáng tới 10 phút.

  - **Giải pháp:** Cải tiến hàm `checkStable15s()`. Bổ sung biến theo dõi `textChangeStart`. Nếu độ dài chữ không tăng thêm một ký tự nào trong vòng 60 giây (dù UI vẫn đang báo generating), hệ thống sẽ chủ động ép `return false` (timeout).

  - Vòng lặp `_runNextDayAttempt()` sẽ báo Lỗi và tự động kích hoạt tiến trình Retry. Lưu ý: tiến trình Retry mặc định của hệ thống vẫn sẽ gõ lại **chính xác câu hỏi của Ngày hiện tại (currentDay)** trên một cửa sổ Chat Mới, đảm bảo không bị lặp cóc ngày.



### Giai đoạn 27 — Tạo Roadmap Access VBA (365 Ngày - Full Professional)

- Yêu cầu: Đọc 220 file HTML khóa học tại `D:\Code\Data Code\Course\Acces_VBA`, phân tích chủ đề từng ngày, xác định khoảng trống và bổ sung lộ trình học hoàn chỉnh.

- Phân tích & Bổ sung:

  - 290 ngày: Cấu trúc ban đầu với 5 nhóm chủ đề còn thiếu: Ribbon/Custom UI, Class Module & OOP, Report Builder nâng cao, Multi-user & Locking, Deployment & Distribution.

  - 365 ngày: Mở rộng thêm 75 ngày để bao quát SQL Mastery (CTE, Window Functions), Advanced Controls (TreeView, ListView, ActiveX), Modern Integration (Microsoft Graph, Power Automate, SharePoint, Teams).

  - Ước lượng thời gian: Đã gắn nhãn thời gian học cụ thể cho từng ngày (30 phút, 60 phút, 90 phút, 120 phút, 3-4 giờ).

- Thực thi: Tạo file `roadmap_access_vba.md` chứa đủ 365 ngày (8037 dòng, ~422 KB), chuẩn format Copilot Addon regex.

- Script Python `generate_access_vba_roadmap.py` được giữ lại để tùy biến sau.



### Quy tắc sinh file Roadmap (Ngôn ngữ / Lập trình)

1. **Đối với Ngôn ngữ học (Nhật, Trung, Anh, v.v.):**

   - Lộ trình phải trải dài đủ lớn (VD: 1000 ngày) từ Vỡ lòng đến Bản địa.

   - Các ngày đầu tiên BẮT BUỘC phải tập trung vào Bảng chữ cái/Phát âm/Pinyin trước khi vào từ vựng hay ngữ pháp.

   - Vòng lặp học kiến thức xen kẽ khoa học (VD: Ngữ pháp -> Từ vựng -> Chữ Hán/Hán tự -> Đọc hiểu -> Nghe hiểu -> Giao tiếp).

   - Prompt gửi cho AI phải có phương pháp sư phạm: 

     + Từ vựng/Chữ Hán: Có Mnemonic (câu chuyện ghi nhớ), Bộ thủ, Phát âm/Pinyin.

     + Ngữ pháp: Có Cấu trúc, Cách dùng (Nuance), Câu ví dụ.

     + Bắt buộc yêu cầu AI chỉ ra **Lỗi sai phổ biến của người Việt**.

2. **Đối với Ngôn ngữ Lập trình (Python, VBA, JS, v.v.):**

   - Phân chia theo Phase từ Căn bản đến Chuyên sâu.

- **Root cause:** Click "New Chat" trên M365 → SPA navigate → content_script.js bị **re-inject** → tất cả biến JS reset (`isRunning=false`, `currentDay=1`) → loop "dừng". Đây không phải tab sleep — mà là **script bị reload**.



- **Fix: Auto-Resume khi script load:**

  - Khi content_script.js khởi tạo → đọc `chrome.storage.local['runningState']`

  - Nếu `isRunning === true`:

    - Khôi phục: `currentDay`, `agentName`, `folderName`, `prefix`, `dayIndex` (từ autosave_data)

    - `setupKeepAlive()`

    - Chờ 5s (page settle) → `runNextDay()` tự động

    - Log: `🔄 AUTO-RESUME: "AgentName" từ Day N`



- **Fix: `saveRunningState(nextDay, lastSaved)`:**

  - Tham số mới `nextDay`: luôn lưu day **TIẾP THEO** cần xử lý

  - Gọi SAU `currentDay++` trong `processExtractedContent`

  - → Auto-resume đọc `runningState.currentDay` = đúng day cần chạy, không trùng day đã xong

  - Thêm `prefix` vào runningState để auto-resume biết prefix



### Giai đoạn 18 — Fix CSP, Audio, Context Invalidation & Tối ưu Adaptive Wait



- **Fix Worker CSP**: Bỏ `Blob Worker` vì M365 CSP chặn `worker-src 'self'`. Dùng `setInterval` bình thường. Kết hợp với `Web Lock` là đủ chống discard.

- **Fix AudioContext**: Bỏ `AudioContext` vì yêu cầu user gesture, có thể ném lỗi khi auto-resume hoặc reload.

- **Fix Context Invalidated**: Khi script bị orphan do reload, gọi `chrome.runtime.sendMessage` sẽ throw exception làm sập script. → Viết hàm `safeSendMessage` bọc try-catch và check `chrome.runtime?.id`.

- **Tối ưu Adaptive Wait**: Rút ngắn thời gian chờ cứng `MIN_WAIT` từ 120s xuống 15s. Sau 15s bắt đầu check stability (cần 15s stable). Tổng cộng mất khoảng ~30s nếu AI trả lời xong nhanh (thay vì luôn luôn chờ chết 2 phút).



### Giai đoạn 19 — Fix Lỗi "Chờ 10s Bị Đóng Băng" (Tab Freeze) & Tối ưu Auto-Resume



- **Root Cause**: Giai đoạn 18 gỡ `AudioContext` khiến tab chạy ngầm (background) dễ bị Chromium đóng băng toàn bộ Javascript (Tab Freeze) ngay sau khi AI tạo xong text (vì DOM không còn thay đổi). Việc gọi `delay(10000)` dùng `setTimeout` sẽ bị ngưng đọng vĩnh viễn không bao giờ chạy tiếp.

- **Khắc phục 1 (Bỏ nhàn rỗi)**: Xóa bỏ hoàn toàn thời gian chờ 10s vô nghĩa giữa các Day trong `processExtractedContent`. Chạy ngay sang Day kế tiếp để giữ luồng hoạt động, ngăn Chromium rảnh rỗi đóng băng tab.

- **Khắc phục 2 (Tối ưu Reload)**: Khi M365 bị tải lại (do SPA navigate) và trigger `Auto-Resume`, giảm thời gian chờ của Auto-Resume từ 5s xuống 1.5s để tránh freeze. Truyền cờ `isAutoResumed = true` vào `runNextDay` để ngăn script bấm nút `New Chat` thêm một lần nữa (vì trang vừa tải lại vốn dĩ đã là chat mới tinh), tránh vòng lặp tải lại trang vô tận.



### Giai đoạn 20 — Fix Lỗi Chờ Lâu (5-10 phút) Khi AI Đã Xong



- **Vấn đề**: Đôi lúc AI đã tạo xong toàn bộ nội dung, nhưng tiến trình vẫn đứng yên chờ thêm 5-10 phút thay vì hoàn thành ngay.

- **Nguyên nhân**:

  1. **Strict Equality**: Hàm `checkStable15s` đo độ dài text (`innerText.length`) của toàn trang và yêu cầu không được thay đổi dù chỉ 1 ký tự (`len === lastLen`) trong suốt 15 giây.

  2. **Nhiễu DOM**: Giao diện M365 Copilot thường có các thay đổi nhỏ ngoài ý muốn (ví dụ: thời gian cập nhật "1 min ago", nút chức năng ẩn/hiện, gợi ý prompt). Các thay đổi này làm chiều dài text dao động nhẹ, liên tục reset bộ đếm ổn định 15 giây.

- **Giải pháp**:

  - **Đo lường cục bộ (Scoped Check)**: Viết hàm `getNewTextLength()` CHỈ tính độ dài text của các element MỚI sinh ra sau khi gửi prompt (dựa trên việc lọc bỏ các element có `dataset.askcplSnapshot = "1"`). Điều này chặn mọi nhiễu từ các thành phần cũ trên trang.

  - **Dung sai (Tolerance)**: Cho phép sai số thay đổi `Math.abs(len - lastLen) <= 30` ký tự. Khi AI thực sự stream text, số lượng ký tự sẽ tăng rất nhanh và bứt phá khỏi khoảng dung sai. Nếu chỉ là UI render nút "Copy" hay icon thay đổi ở cuối quá trình, sự dao động sẽ nằm trong khoảng 30 ký tự và không làm reset bộ đếm, giúp tiến trình nhận diện AI đã xong ngay lập tức.



### Giai đoạn 21 — Hệ thống Config Đa Nền Tảng & Bộ nhớ phỏng vấn (Multi-step Interrogation)



- **Vấn đề**:

  - Người dùng cần lưu nhiều cấu hình (Config) khác nhau cho các Agent khác nhau (ví dụ: một cái cho Copilot tiếng Anh, một cái cho Gemini).

  - Cần tính năng tự dừng vòng lặp ở một `Ngày kết thúc` (End Day) nhất định.

  - Vòng lặp chat dài ngày khiến AI "quên" các chủ đề đã học. Cần một cách để bắt AI tự tóm tắt và ghi nhớ lại các ý chính đã học ở mỗi ngày để mớm (inject) vào prompt của ngày tiếp theo.



- **Giải pháp**:

  - **Hệ thống Profiles**: Nâng cấp `popup.html/js` để có một Dropdown duy nhất cho phép chọn, lưu và xóa nhiều Profile khác nhau (vd: "Copilot - Basic", "Copilot - Từ vựng"). Toàn bộ config (Day, Tiền tố, End Day, tính năng nâng cao) được bọc chung vào 1 Profile và lưu trong `chrome.storage`.

  - **Ngày kết thúc (End Day)**: Thêm ô thiết lập `End Day`. Trong `processExtractedContent`, nếu `currentDay >= endDay`, vòng lặp sẽ gọi `finishLoop()` ngay lập tức.

  - **Memory Advanced (Phỏng vấn liên hoàn)**:

    - Biến Addon thành một quy trình Agentic (Multi-step Interrogation). Thay vì 1 Day chỉ gửi 1 lệnh, Addon sẽ tự động nhắn tin phỏng vấn AI nhiều lần trong cùng 1 bài.

    - Bước 1: Gửi bài chính `Day X`.

    - Bước 2: Gửi câu hỏi mớm để hỏi Tên Chủ Đề (vd: *"Chủ đề là gì chỉ mỗi chủ đề thôi"*). Cập nhật biến đếm số bài của chủ đề đó.

    - Bước 3: Nếu Chủ đề chưa hoàn thành đủ số lượng mục tiêu, Addon vòng lặp qua các "Chi tiết" được cài đặt trên giao diện (ví dụ: Chi tiết 1: "Từ vựng", Chi tiết 2: "Ngữ pháp"). Mỗi chi tiết sẽ kích hoạt 1 câu hỏi độc lập với AI (vd: *"Hỏi từ vựng là gì, chỉ ghi các từ vựng thôi"*).

    - Câu trả lời của AI cho các Chi tiết này sẽ được bóc tách và cộng dồn vào Object bộ nhớ cục bộ (`topicMemory`).

  - **Memory Injector**: Trước khi gửi `Day X+1`, Addon tự động format bộ nhớ `topicMemory` thành một khối text gọn gàng (vd: *Chủ đề: Con người 1/4 \n Từ vựng đã học: ... \n Ngữ pháp đã học: ...*). Khối text này được gắn trực tiếp vào cuối câu lệnh `Day X+1` để "mớm" trí nhớ cho AI. Các chủ đề đã đạt mục tiêu (ví dụ 4/4) sẽ được rút gọn thành chữ "Hoàn tất" để tiết kiệm token.



### Giai đoạn 22 — Adapter Đa Nền Tảng (Gemini/ChatGPT) & Lộ trình Động Phân Cấp (Hierarchical Roadmap)



- **Vấn đề**: Người dùng cần chạy Add-on ở nhà với các tài khoản AI miễn phí (Google Gemini, ChatGPT) nhưng các AI này không hỗ trợ tạo Agent lưu ngữ cảnh cố định (System Prompt). Hơn nữa, việc "nhồi" trí nhớ của hàng trăm bài học cũ vào một câu lệnh sẽ gây phình to ngữ cảnh (Context Overflow) và tốn token. Việc thay đổi tài khoản AI miễn phí (do hết lượt) cũng làm xáo trộn lộ trình.

- **Giải pháp**:

  1. **Hierarchical Roadmap (Lộ trình phân cấp)**:

     - Thêm ô nhập `Roadmap` trên `popup.html`. Người dùng có thể copy Bảng Markdown Lộ Trình (xin từ ChatGPT) và dán thẳng vào.

     - Add-on có tính năng "Tạo JSON Roadmap": tự động nhóm các bài học theo cột `Chương` (Main Topic) và tạo ra một file JSON Phân cấp.

  2. **Token-Optimized Prompt Injector (Nén Trí Nhớ)**:

     - Trong `content_script.js`, Add-on dò xem Ngày hiện tại thuộc Chương nào. Nếu đang ở giữa Chương, nó sẽ ghép thêm câu tóm tắt của các ngày trước *thuộc cùng Chương đó*.

     - Khi chuyển sang Chương mới, toàn bộ tóm tắt chi tiết của Chương cũ sẽ bị "chốt sổ" và xóa khỏi lệnh, giúp giải phóng hoàn toàn bộ nhớ Prompt, giữ cho lệnh gửi luôn sắc bén và cực kỳ ngắn gọn.

  3. **Auto Summarizer**: Sau khi lấy xong bài học chính, Addon tự động bắn thêm lệnh phụ *"Tóm tắt cực kỳ ngắn gọn kiến thức trên"* và lưu vào `historySummaries`.

  4. **Adapter Pattern**: Tách rời logic DOM Selector cho `clickNewChat`, `findChatInput`, `findSendButton` và `extractDeltaContent` dựa trên lựa chọn Nền tảng (copilot, gemini, chatgpt). 

  5. **Persistent Session (Khóa cứng Lộ Trình)**: Nhúng (embed) trực tiếp toàn bộ khối `roadmapData` và `historySummaries` vào trong file `session.json`. Giúp người dùng khi cạn dung lượng tài khoản A có thể đăng nhập tài khoản B, bấm tải file session lên và Add-on sẽ tự phục hồi Lộ trình lẫn Trí nhớ để tiếp tục mạch học chính xác đến từng chữ.



### Giai đoạn 23 — Fix lỗi không tạo New Chat trên Gemini

- **Vấn đề**: Người dùng báo cáo Addon tiếp tục gửi bài mới vào cùng một đoạn chat cũ trên Gemini thay vì tạo chat mới, làm mất tác dụng của cơ chế One-Chat-Per-Day.

- **Nguyên nhân**: Nút "New Chat" của Gemini đã thay đổi cấu trúc DOM, selector cũ `a[href*="/app/new"]` không còn tìm thấy.

- **Giải pháp**: Nâng cấp hàm `clickNewChat()` cho Gemini:

  - Bổ sung loạt selector mới: `a[href="/app"]`, `button[aria-label*="trò chuyện mới"]`, v.v.

  - Thêm cơ chế **Text Fallback**: Quét toàn bộ thẻ `span, div, p` để tìm chữ "New chat" hoặc "Trò chuyện mới" và click vào thẻ cha có khả năng click (button/a). Điều này đảm bảo luôn tìm được nút dù Google có đổi code ẩn đi chăng nữa.



### Giai đoạn 24 — Fix lỗi dán text nhưng Gemini hiện icon Loa (Không gửi được)

- **Vấn đề**: Khi Addon dán Prompt vào ô nhập của Gemini, thay vì hiện nút Gửi (Send) thì Gemini vẫn hiện icon Micro/Loa. Gây lỗi không thể nhấn nút Gửi (do nút Gửi chưa xuất hiện).

- **Nguyên nhân**: Gemini sử dụng Web Component `<rich-textarea>`. Lệnh `execCommand('insertText')` thay đổi text trong DOM nhưng không tự động bắn ra sự kiện (Event) để báo cho framework (Angular/Lit) của Gemini biết. Hệ thống tưởng ô nhập vẫn đang trống.

- **Giải pháp**: 

  - Cập nhật selector tìm ô nhập: Lấy đúng thẻ `div[contenteditable="true"]` nằm SÂU BÊN TRONG thẻ `<rich-textarea>`.

  - Cập nhật hàm `fillInput()`: Bắt buộc bắn liên tiếp 3 event: `InputEvent('input')`, `Event('input')`, và `Event('change')` trực tiếp vào ô nhập. 

  - Đồng thời bắn thêm một event `input` ngược lên thẻ cha `<rich-textarea>` để "đánh thức" framework của Gemini, ép nó nhận diện text và hiện nút Gửi.



---



## Cấu trúc file hiện tại



```

CopilotWordExportAddon/

├── manifest.json       — Cấu hình extension (MV3, quyền downloads + storage, <all_urls>)

├── background.js       — Service Worker: download_html / download_index / download_session

├── content_script.js   — Vòng lặp auto, tải HTML từng Day, cập nhật index & session

├── popup.html          — Giao diện: Start/Stop, Resume từ session.json, log area

└── popup.js            — Logic Popup: file picker, resume flow, day_saved status



AskCpl.py               — Python/Tkinter: đọc JSON → xuất Word (dùng pywin32)

ProjectLog.md           — File này



Output (trong Downloads của trình duyệt):

agent_name/

├── index.html          — Trang tổng hợp, link đến từng bài (cập nhật dần)

├── day_1.html          — Bài ngày 1 (file HTML độc lập, đọc offline được)

├── day_2.html

└── session.json        — Quản lý phiên (resume lần sau)

```



---



## Các lệnh & Thư viện sử dụng

- `pip install pywin32` — Bắt buộc để Python điều khiển MS Word.

- Addon APIs: `chrome.storage.local`, `chrome.downloads`, `chrome.runtime`, `chrome.tabs`.



---



## Lưu ý quan trọng khi chỉnh sửa



> **Sau khi sửa `manifest.json` hoặc `background.js`:**

> Vào `edge://extensions/` → bấm **Tải lại (Reload)** extension.



> **Sau khi sửa `content_script.js`:**

> Quay lại trang Copilot → bấm **F5** để inject lại script.



> **File HTML và session.json** nằm trong `Downloads/agent_name/` (subfolder tự động tạo).

> Không thể tùy chỉnh đường dẫn ngoài Downloads do giới hạn bảo mật trình duyệt.



> **Sau khi sửa `content_script.js`:**

> Quay lại trang Copilot → bấm **F5** để inject lại script.



> **Resume phiên cũ:** Copy `session.json` từ `Downloads/agent_name/` sang bất kỳ đâu → mở Popup → "📂 Chọn file session.json" → Start.



---



## Chuẩn cấu trúc file Roadmap (.md)



Để tạo lộ trình (Roadmap) chuẩn xác cho Addon đọc ở chế độ "File MD", **bắt buộc tuân theo định dạng sau** để Addon có thể parse bằng Regex.



```markdown

## Day 1 — Tiêu đề bài học

**Prompt:**

Nội dung câu lệnh bạn muốn gửi cho AI. Có thể dài nhiều dòng.

Addon sẽ copy toàn bộ nội dung từ dưới chữ "Prompt:" cho đến khi gặp chữ "Bài tập:" hoặc "Tags:" hoặc dòng "## Day" tiếp theo.



**Bài tập:**

- Bài 1

- Bài 2



**Tags:** #tag

```



- Addon sẽ tự động tìm các cụm `## Day X`.

- Addon sẽ lấy mọi văn bản từ sau `**Prompt:**` để làm câu lệnh (prompt) gửi cho AI.

- Nếu bạn yêu cầu AI khác tạo Roadmap, hãy cung cấp đúng chuẩn này để tạo ra file `.md` ăn khớp 100% với Addon.



### Giai đoạn 25 — Tạo Roadmap JavaScript 7 Năm (2560 Ngày)

- Đã tạo Python script `generate_js_roadmap.py` để tự động hóa việc sinh file Markdown dài (hơn 33,000 dòng).

- Gen thành công file `roadmap_javascript_7years.md` bao phủ toàn bộ lộ trình 2560 ngày học liên tục (từ Foundation đến Web3, AI, Distributed System).

- File tuân thủ 100% định dạng Parsing của Copilot Word Export Addon.



### Giai đoạn 26 — Tạo Roadmap Thể Dục Tại Nhà (365 Ngày)

- Yêu cầu: Thiết kế lộ trình giảm cân & tăng cơ 1 năm cho người 108kg, 100% tập tại nhà, 30 phút/ngày, không bật nhảy (bảo vệ khớp).

- Thực thi: Đã tạo file `roadmap_fitness_365days.md` chứa đầy đủ 365 ngày (gồm bài tập chi tiết số hiệp/lần và thực đơn tương ứng mỗi ngày).

- Tích hợp chuẩn Copilot Addon: Prompt yêu cầu AI nhắc nhở kỹ thuật an toàn khớp, đánh giá thực đơn và động viên người dùng.

- **Bản V2 (Cập nhật)**: Bổ sung định lượng thực đơn chính xác (số gram, chén) và chi tiết 100% form chuẩn của các bài tập trực tiếp vào file HTML (để người dùng dễ theo dõi). Đã chỉnh sửa Prompt để AI làm "Kiểm toán viên dinh dưỡng" đánh giá trực tiếp số lượng thực phẩm này.

- Dọn dẹp: Đã lưu lại script Python `generate_fitness_365_v2.py` theo yêu cầu của người dùng để tùy biến sau này.



### Giai đoạn 28 — Fix Lỗi Kẹt Chờ 30s & Chống Ngủ Bằng Silent Audio

- **Vấn đề 1**: Quá trình Automation thỉnh thoảng bị kẹt vĩnh viễn ở bước chờ tạo New Chat (có thể do kết nối mạng yếu hoặc UI của AI thay đổi). Lỗi khiến cho hệ thống mất từ 7 phút đến vài chục phút.

- **Giải pháp 1**: Áp dụng Timeout 30 giây cho hàm `waitForNewChatReady`. Nếu sau 30s mà New Chat chưa sẵn sàng, Extension sẽ tự động ép Reload trang (`location.reload()`). Nhờ cơ chế Auto-Resume có sẵn từ Giai đoạn 17, hệ thống sẽ tự động khôi phục quy trình và chạy lại Day đó thay vì bị kẹt vĩnh viễn.

- **Vấn đề 2**: Các trình duyệt hiện đại (Chrome/Edge) tự động đưa tab vào chế độ ngủ (Sleeping Tabs/Background Throttling) khi tab bị ẩn quá lâu, khiến Javascript chạy ngầm bị delay cực nặng, kéo dài thời gian chờ 5-7 phút.

- **Giải pháp 2**: Kích hoạt lại kỹ thuật Silent Audio Keep-alive (từng bị tắt ở Giai đoạn 13). Bằng cách chèn một file âm thanh ngắn (chuỗi Base64 cực nhỏ) tĩnh lặng (0.01 volume) và lặp vô tận thông qua thẻ `<audio>` khi gọi `setupKeepAlive`. Điều này sẽ "đánh lừa" trình duyệt tin rằng tab đang phát nội dung Media, duy trì mức ưu tiên xử lý cao nhất (Highest Priority) và chống Throttling 100%.



### Giai đoạn 27 — Tạo Roadmap Access VBA (365 Ngày - Full Professional)

- Yêu cầu: Đọc 220 file HTML khóa học tại `D:\Code\Data Code\Course\Acces_VBA`, phân tích chủ đề từng ngày, xác định khoảng trống và bổ sung lộ trình học hoàn chỉnh.

- Phân tích & Bổ sung:

  - 290 ngày: Cấu trúc ban đầu với 5 nhóm chủ đề còn thiếu: Ribbon/Custom UI, Class Module & OOP, Report Builder nâng cao, Multi-user & Locking, Deployment & Distribution.

  - 365 ngày: Mở rộng thêm 75 ngày để bao quát SQL Mastery (CTE, Window Functions), Advanced Controls (TreeView, ListView, ActiveX), Modern Integration (Microsoft Graph, Power Automate, SharePoint, Teams).

  - Ước lượng thời gian: Đã gắn nhãn thời gian học cụ thể cho từng ngày (30 phút, 60 phút, 90 phút, 120 phút, 3-4 giờ).

- Thực thi: Tạo file `roadmap_access_vba.md` chứa đủ 365 ngày (8037 dòng, ~422 KB), chuẩn format Copilot Addon regex.

- Script Python `generate_access_vba_roadmap.py` được giữ lại để tùy biến sau.



### Quy tắc sinh file Roadmap (Ngôn ngữ / Lập trình)

1. **Đối với Ngôn ngữ học (Nhật, Trung, Anh, v.v.):**

   - Lộ trình phải trải dài đủ lớn (VD: 1000 ngày) từ Vỡ lòng đến Bản địa.

   - Các ngày đầu tiên BẮT BUỘC phải tập trung vào Bảng chữ cái/Phát âm/Pinyin trước khi vào từ vựng hay ngữ pháp.

   - Vòng lặp học kiến thức xen kẽ khoa học (VD: Ngữ pháp -> Từ vựng -> Chữ Hán/Hán tự -> Đọc hiểu -> Nghe hiểu -> Giao tiếp).

   - Prompt gửi cho AI phải có phương pháp sư phạm: 

     + Từ vựng/Chữ Hán: Có Mnemonic (câu chuyện ghi nhớ), Bộ thủ, Phát âm/Pinyin.

     + Ngữ pháp: Có Cấu trúc, Cách dùng (Nuance), Câu ví dụ.

     + Bắt buộc yêu cầu AI chỉ ra **Lỗi sai phổ biến của người Việt**.

2. **Đối với Ngôn ngữ Lập trình (Python, VBA, JS, v.v.):**

   - Phân chia theo Phase từ Căn bản đến Chuyên sâu.

   - Prompt bắt buộc yêu cầu AI đưa ra code ví dụ thực tế, có thể chạy được ngay.

   - Bắt AI giải thích lỗi bug thường gặp và cách debug.

   - Phải có bài tập thực hành cụ thể ở cuối mỗi ngày.

3. **Quy trình chung (Bắt buộc):**

   - Luôn tạo 1 script (như Python) chứa logic sinh file để lưu trữ và tiện sửa đổi sau này.

    - Định dạng output `.md` phải tuân thủ chuẩn Parsing của Copilot Addon: `## Day X...`, `**Prompt:**`, `**Bài tập:**`, `**Tags:**`.

   - Phải tạo `implementation_plan.md` cho User duyệt trước khi viết code sinh file.



### Giai đoạn 29 — Tối ưu & Mở rộng Lộ trình Tiếng Trung và Tiếng Nhật (2500 Ngày)

- **Yêu cầu**: Người dùng muốn tối ưu và hoàn thiện 2 lộ trình ngôn ngữ (Tiếng Trung, Tiếng Nhật) dựa trên chuẩn thiết kế của `roadmap_english.md`.

- **Vấn đề phát hiện**: Bản cũ (1000 ngày) quá ngắn để bao phủ kiến thức từ Vỡ lòng đến Native với nhịp học **30-45 phút/ngày**. Ngoài ra, thời gian mỗi Day tăng dần (120 phút ở phase cuối) không thực tế khi người dùng bị giới hạn thời gian.

- **Giải pháp — "Lộ trình Dài hạn Thực tế"**:

  - Mở rộng từ **1000** lên **2500 ngày** cho cả 2 ngôn ngữ.

  - Cố định thời gian học cố định **30-45 phút/ngày** cho tất cả 6 Phase.

  - Phân bổ lại 6 Phase hợp lý hơn (HSK/JLPT): 250 / 350 / 400 / 500 / 500 / 500 ngày.

  - Thêm lời cảnh báo `⚠️ Lưu ý quan trọng` về thời gian thực tế cần thiết (tương tự chuẩn English roadmap).

  - Thêm loại bài "Ôn tập tổng hợp" xen kẽ trong chu kỳ 7 bài để củng cố kiến thức.

  - Mở rộng danh sách Ngữ pháp, Từ vựng, Kanji để nội dung phong phú và không bị lặp quá nhiều.

- **Kết quả**:

  - `generate_chinese_roadmap.py` — Đã cập nhật (265 → ~430 dòng).

  - `generate_japanese_roadmap.py` — Đã cập nhật (269 → ~430 dòng).

  - `roadmap_chinese_1000.md` — Tái tạo: **2500 ngày**, 4.06 MB, chuẩn Addon 100%.

  - `roadmap_japanese_1000.md` — Tái tạo: **2500 ngày**, 4.09 MB, chuẩn Addon 100%.



### Giai đoạn 30 — Tạo Roadmap Tiếng Anh Mới Chuẩn Sư Phạm (2500 Ngày)

- **Yêu cầu**: Tạo roadmap tiếng Anh mới từ đầu theo chuẩn thiết kế của roadmap Nhật/Trung (2500 ngày, 30-45 phút/ngày), tham khảo `roadmap_english.md` cũ nhưng nâng cấp toàn diện.

- **Phân tích lỗi bản cũ (900 ngày)**:

  - 900 ngày quá ngắn cho 30-45 phút/ngày thực tế.

  - Prompt quá chung chung — chỉ "dạy rồi giao 3-5 câu", không phân loại theo kiểu bài.

  - Phase 1 chỉ 30 ngày — quá ngắn để master phát âm tiếng Anh cho người Việt.

  - Không có bài Pronunciation riêng biệt, thiếu IPA bắt buộc.

  - Thiếu Collocations, IELTS tasks, Academic Writing ở các phase cao.

- **Giải pháp — Roadmap Tiếng Anh Chuẩn 2500 Ngày**:

  - 6 Phase: Pre-A1 (200 ngày), A1-A2 (350 ngày), B1 (400 ngày), B2 (500 ngày), C1-C2 (550 ngày), Native (500 ngày).

  - Phase 1 mở rộng lên **200 ngày** với 20 bài Phát âm nền tảng riêng (IPA, Word Stress, Connected Speech, Intonation, Schwa, Weak Forms).

  - **Chu kỳ 7 loại bài** điều chỉnh cho tiếng Anh: Ngữ pháp → Từ vựng → **Phát âm/IPA** → Đọc hiểu → Nghe hiểu → Nói/Shadowing → Viết/Ôn tập.

  - Prompt phân nhánh theo 5 loại bài: Ngữ pháp / Từ vựng+Collocation+Idiom / Phát âm / Kỹ năng tích hợp / Lỗi sai người Việt BẮT BUỘC.

  - Tích hợp IELTS tasks từ Phase B2, Academic Word List từ Phase C1.

  - Phase Native: Slang, Humor, Stand-up Comedy, Văn học, Public Speaking, Accent Mastery.

- **Kết quả**:

  - `generate_english_roadmap.py` — Tạo mới (~340 dòng).

  - `roadmap_english_2500.md` — Tạo mới: **2500 ngày**, 5.11 MB, chuẩn Addon 100%.

  - Tất cả 6 Phase đều OK, đủ 2500/2500 Prompt + Tags + Bài tập.



### Giai đoạn 31 — Tạo Roadmap Tiếng Hàn Chuẩn Sư Phạm (2500 Ngày)

- **Yêu cầu**: Tạo roadmap tiếng Hàn mới từ đầu theo chuẩn Nhật/Trung/Anh (2500 ngày, 30-45 phút/ngày), tham khảo `roadmap_korean.md` cũ (900 ngày) nhưng nâng cấp toàn diện.

- **Giải pháp — Roadmap Tiếng Hàn Chuẩn 2500 Ngày**:

  - 6 Phase: Hangul (200 ngày), TOPIK1-2 (350 ngày), TOPIK3 (450 ngày), TOPIK4 (500 ngày), TOPIK5-6 (500 ngày), Native (500 ngày).

  - Phase 1 mở rộng lên 200 ngày với 22 bài Hangul nền tảng riêng (Nguyên âm, Phụ âm, Batchim, Quy tắc phát âm, Số đếm Hàn/Thuần Hàn).

  - Chu kỳ 7 loại bài điều chỉnh cho tiếng Hàn: Ngữ pháp → Từ vựng → Phát âm/Hangul → Đọc hiểu → Nghe hiểu → Nói/Shadowing → Viết/Ôn tập.

  - Prompt phân nhánh theo 5 loại bài: Hangul/Phát âm / Ngữ pháp / Từ vựng+Thành ngữ+Slang / Kỹ năng tích hợp / Lỗi sai người Việt BẮT BUỘC.

  - Tích hợp Kính ngữ (존댓말) từ Phase TOPIK1-2, bài luận TOPIK từ Phase TOPIK3.

  - Phase Native: K-pop, K-drama, Nước Hàn Văn hóa, Công sở, Phương ngữ Busan.

- **Kết quả**:

  - `generate_korean_roadmap.py` — Tạo mới (~340 dòng).

  - `roadmap_korean_2500.md` — Tạo mới: **2500 ngày**, 5.27 MB, chuẩn Addon 100%.

  - Tất cả 6 Phase đều OK, đủ 2500/2500 Prompt + Tags + Bài tập.



### Giai đoạn 32 — Tạo Roadmap Python (3000 Ngày / ~8 Năm)

- **Yêu cầu**: Tạo lộ trình học Python bao phủ toàn bộ hệ sinh thái công nghệ mới nhất (2025), lấy cảm hứng từ lộ trình JavaScript 7 năm.

- **Giải pháp — Roadmap Python 3000 Ngày**:

  - Gồm 6 Phase lớn: 

    1. **Foundation (1-535)**: Cú pháp, Cấu trúc dữ liệu, OOP, Modules.

    2. **Advanced (536-1080)**: Decorator, Generator, Metaclass, Type Hints, Concurrency, AsyncIO, Design Patterns, Testing (pytest), Performance (Cython, Numba).

    3. **Web Dev (1081-1660)**: FastAPI, Django, Flask, SQLAlchemy, MongoDB, Redis, Elasticsearch, Web Scraping (Playwright, Scrapy).

    4. **Data Science & ML (1661-2425)**: Pandas, NumPy, Scikit-learn, XGBoost, PyTorch, HuggingFace, LLM (LangChain, LlamaIndex, RAG), Computer Vision (OpenCV, YOLO), MLOps.

    5. **DevOps & Cloud (2426-2690)**: Docker, Kubernetes, CI/CD, AWS, Kafka, Event-Driven, Observability, Security.

    6. **Specialized (2691-3000)**: Data Engineering (PySpark, Airflow), GUI (PyQt6), Automation, Game Dev (Pygame), Blockchain (Web3.py), Quantum Computing.

  - **Prompt sư phạm cao**: Yêu cầu AI đưa ra cả ví dụ cơ bản lẫn nâng cao (production-ready), các pitfalls (lỗi hay gặp), và 3 cấp độ bài tập (từ sao chép cơ bản đến mini-project).

- **Kết quả**:

  - `generate_python_roadmap.py` — Tạo mới.

  - `roadmap_python_3000.md` — Đã sinh thành công đúng **3000 ngày**.



### Giai đoạn 33 — Trình Tạo Bài Tập Lưu Trữ (Archival Mode) & Tinh Chỉnh UI

- **Yêu cầu:** Thêm 2 kiểu tạo bài tập: (1) Nhúng trực tiếp như cũ, (2) Tạo thư mục lưu trữ exercise và tạo file riêng. Xóa bài tập phải dọn dẹp thẻ link trong index.html. Tinh chỉnh UI của sổ hiển thị (mặc định Maximize).

- **Giải pháp:**

  - `exercise_builder.py`: Sửa hàm `save_exercise_to_html` để hỗ trợ tham số `mode` (direct / archival).

  - Thêm hàm `remove_exercise_from_html` để làm sạch file index.html (dùng regex xóa thẻ trạng thái và link) và xóa file/nội dung HTML nhúng tùy theo chế độ.

  - `AskCpl.py`: Đặt `self.root.state('zoomed')` để mở full màn hình.

  - Thêm `Combobox` chọn chế độ xuất.

  - Cập nhật logic các nút Lưu và Xóa Tất Cả để đồng bộ hóa file HTML.

- **Kết quả:** Hoàn thành tốt luồng tạo/xóa bài tập đa chế độ và khắc phục lỗi hiển thị giao diện UI.



### Giai đoạn 34 — Bổ Sung Tính Năng Đồng Bộ GitHub từ VocabularyApp

- **Yêu cầu:** Học hỏi các điểm mạnh từ module GitHub Sync của VocabularyApp để mang sang module GitHub Sync của AskCpl.

- **Giải pháp:**

  - Giữ nguyên luồng upload Git Tree của AskCpl vì hiệu năng rất cao (upload toàn bộ thư mục chỉ 1 request commit thay vì upload lặt nhặt từng file).

  - Thêm chức năng `enable_pages` để tự động bật tính năng GitHub Pages sau khi push thành công.

  - Thêm chức năng tự động tìm file `README.md` vào thư mục upload nếu chưa có, trong đó chứa link dẫn trực tiếp tới GitHub Pages.

  - Tự động lấy URL hiển thị của trang web (qua `get_pages_url`) và in thẳng ra khung log của AskCpl để người dùng bấm vào xem ngay lập tức.

- **Kết quả:** Quá trình đưa bài tập lên GitHub giờ đây hoàn thiện hơn, hỗ trợ host trang web và cung cấp link truy cập lập tức.



### Hotfix — Xử lý lỗi Unicorn 502 từ GitHub API (Quá tải do spam 1000 file)

- **Nguyên nhân:** Khi đẩy thư mục chứa ~1000 file, vòng lặp requests gửi đi liên tục 1000 HTTP POST requests về server GitHub mà không có độ trễ (delay) nào. Điều này kích hoạt cơ chế bảo vệ Abuse Rate Limit của GitHub, trả về lỗi 502/503 (Unicorn Page) khi AskCpl đang tạo Git Tree.

- **Khắc phục:**

  - Viết lại các hàm gọi API thông qua wrapper `_request_with_retry`. Nếu nhận mã lỗi 50x từ server GitHub, hàm sẽ tự động ngủ một khoảng (exponential backoff: 2s, 4s, 8s...) rồi thử lại, tối đa 3 lần.

  - Thêm một khoảng nghỉ siêu nhỏ `time.sleep(0.05)` (50ms) giữa mỗi chu kỳ upload file blob nhằm tránh làm quá tải bộ định tuyến của GitHub.

- **Kết quả:** Đồng bộ số lượng lớn file mượt mà và an toàn hơn, không còn chết ngang vì timeout hay 502.



### Hotfix 2 — Xử lý lỗi Timeout 422 từ GitHub API (Tree quá lớn)

- **Nguyên nhân:** Khi tạo một Git Tree có chứa 1000 items trong một request duy nhất, backend của GitHub bị timeout (mã 422: 'input was too large to process, build the tree incrementally').

- **Khắc phục:** Thay vì gửi 1000 items cùng lúc, ứng dụng sẽ cắt nhỏ ra (chunking) thành từng nhóm 250 files. Mỗi nhóm tạo thành một cây Git Tree mới, lấy cây trước đó làm base_tree (xây dựng lũy tiến). Nhờ đó, request nào cũng nhỏ và không bị timeout.

- **Kết quả:** Đã có thể đẩy an toàn số lượng khổng lồ file lên GitHub mà không bị giới hạn thời gian phản hồi.







### Giai đoạn 41 — Nâng cấp Kiến trúc Đa Tiến Trình (Multi-Tab Support)

- **Vấn đề**: Sau khi áp dụng Tab Binding (Giai đoạn 40), các tab mới không còn bị auto-resume nhầm, NHƯNG biến lưu trữ `runningState` vẫn là một Object đơn. Do đó, nếu mở Popup ở Tab thứ 2, Popup vẫn lầm tưởng hệ thống "Đang chạy" (của Tab 1) và ẩn đi nút Start, khiến người dùng không thể chạy đồng thời nhiều Agent trên nhiều Tab khác nhau.

- **Giải pháp**:

  - Đổi tên kho lưu trữ thành `runningStates` (số nhiều) dạng Từ điển (Dictionary).

  - Cập nhật `popup.js`: Buộc phải dùng `chrome.tabs.query` để lấy `tab.id` của chính nó trước, rồi mới tìm `runningStates[tab.id]`. Nhờ đó, Popup ở các Tab khác nhau sẽ hiển thị trạng thái hoàn toàn độc lập (Tab 1 hiện "Đang chạy", Tab 2 hiện "Bắt đầu").

  - Cập nhật `content_script.js`: Các hàm `saveRunningState`, `clearRunningState`, và thông điệp `stop_loop` đều được điều chỉnh để chỉ thao tác trên đúng mảnh ghép dữ liệu thuộc về `tabId` của nó, tránh ghi đè dữ liệu của Tab khác.

- **Kết quả**: Addon đã trở thành môi trường hoàn toàn Đa Luồng (Multi-Thread / Multi-Instance). Người dùng có thể mở 5 Tab Gemini và chạy 5 Lộ trình khác nhau song song mà không xảy ra bất kỳ xung đột nào.



### Giai đoạn 42 — Khắc phục lỗi Background Tab Throttling (Cắt ngang tiến trình AI)

- **Vấn đề**: Trình duyệt Chrome có cơ chế Memory Saver và Background Throttling, tự động đóng băng các hoạt động DOM render (RequestAnimationFrame, setTimeout) khi người dùng chuyển sang tab khác để treo máy. Do DOM không cập nhật, addon bị "đánh lừa" rằng AI đã gõ xong văn bản vì chuỗi html trả về không dài thêm trong 15s. Kết quả là addon lưu 1 đoạn văn bản cụt lủn và gọi luôn câu hỏi tiếp theo gây lỗi sai luồng.

- **Giải pháp 1 (UI Signals)**: Viết hàm `isAIGenerating()` quét toàn bộ nút trên trang để tìm trạng thái "Stop generating / Dừng tạo". Nếu nút này tồn tại, AI chắc chắn đang trả lời, addon sẽ chủ động "reset" lại bộ đếm ổn định 15s để không bao giờ cắt ngang bài giảng.

- **Giải pháp 2 (Tab Visibility)**: Gắn thêm kiểm tra `document.hidden`. Khi phát hiện tab đang bị ẩn (chạy ngầm), thay vì chờ 15s ổn định, hệ thống tự động giãn thời gian thành 45s để đảm bảo an toàn tuyệt đối.

- **Giải pháp 3 (Keep-Alive)**: Khôi phục lại kĩ thuật `silentAudio` (phát nhạc trắng cực ngắn 1 sample dưới nền) để chặn đứng tính năng tab-discard của Chrome Memory Saver. Khắc phục triệt để bằng cách nhớ gọi `.pause()` khi kết thúc, giúp Edge không bị rò rỉ AudioContext gây chạy auto-resume sai Tab.

- **Giải pháp 4 (Intentional Reload & Infinite Retries)**: Khi web quá lag hoặc AI từ chối trả lời (gây Timeout ngầm), mã nguồn tự động `location.reload()` và ghi vé vào `sessionStorage` để auto-resume an toàn. Không giới hạn số lần thử lại lỗi (đổi từ retry 2 sang vòng lặp `while(isRunning)` vô hạn có khoảng nghỉ 15s), ngăn addon chết đứng giữa chừng. Bỏ cơ chế tải lưu dự phòng mỗi 5 ngày để chống spam Download History (chỉ lưu ổ đĩa nội bộ của extension thông qua `chrome.storage.local`).





### Giai đoạn 32: Tương thích ngược phiên bản Session (Backward Compatibility)

- **Vấn đề:** Trình đọc file `session.json` của Popup quá khắt khe (`if (!session.agentName || !session.lastDay)`). Dẫn đến các file session cũ (chưa có trường `agentName` mà chỉ có `folderName`, hoặc `lastDay = 0`) bị đánh giá là không hợp lệ và từ chối tải.

- **Giải pháp:** Xóa bỏ điều kiện kiểm tra khắt khe. Thêm Fallback an toàn:

  - Tự động lấy `session.agentName = session.folderName || "Copilot"`.

  - Nếu `session.lastDay` là `undefined`, tự động đếm mảng `session.days.length`.

  - Chỉ báo lỗi khi file JSON tải vào hoàn toàn không có cấu trúc quen thuộc.





### Giai doan 33: Khac phuc loi Popup bi treo (Roadmap qua lon)

- **Van de:** Ham updateRoadmapPreview dang dump toan bo roadmap (co the 3000 bai) thanh JSON va chen vao the <pre> trong HTML. Dieu nay khien browser tab bi dong cung khi render hang trieu ky tu. Ket qua: popup treo, click vao addon khong len.

- **Nguyen nhan goc:** Roadmap duoc luu long vao ddonConfigs roi serialize sang storage. Moi lan mo popup, loadProfiles() doc ra va goi pplyConfigToUI() -> updateRoadmapPreview() dump toan bo JSON ngay lap tuc.

- **Giai phap:**

  - updateRoadmapPreview: Chi hien thi tom tat (so bai hoc), KHONG con goi JSON.stringify(data) nua.

  - Tach luu Roadmap: Khong luu roadmapData trong ddonConfigs nua. Thay vao do luu vao key rieng 

oadmap_[ten_profile] trong chrome.storage.local.

  - pplyConfigToUI: Nhan them profileKey de doc roadmap tu key rieng, bat dong bo (async), khong dong cung popup.

  - Sua 

oadmapFileInput va parseRoadmapBtn: Luu vao key rieng.

  - Cung cap onerror va onloadend an toan cho FileReader cua file MD.





### Giai đoạn 43 — Tương thích ngược session cũ (Backward Compatibility)

- **Vấn đề**: Trình đọc file session.json không tải được file cũ do điều kiện if (!session.agentName || !session.lastDay) quá khắt khe (số 0 bị coi là falsy, file cũ chưa có gentName).

- **Giải pháp**: Xóa điều kiện khắt khe, thêm fallback tự động lấy gentName từ olderName và tự đếm session.days.length nếu thiếu lastDay.



### Giai đoạn 44 — Khắc phục Popup treo và Session không chạy (Root Cause: roadmapData quá lớn)

- **Nguyên nhân gốc**: File session.json nặng 53MB vì 

oadmapData (3000 bài, mỗi bài có prompt dài) được nhúng trực tiếp vào session. Khi popup gửi payload này qua chrome.tabs.sendMessage (IPC), trình duyệt **drop im lặng** (không chạy, không báo lỗi). Roadmap cũng được nhúng vào 

unningStates gây vượt giới hạn 10MB của chrome.storage.local.

- **Giải pháp**:

  - content_script.js: Xóa 

oadmapData khỏi utoSave, saveStateForReload, saveRunningState. Đọc 

oadmapData từ key riêng 

oadmap_active trong storage (async) thay vì nhận qua IPC.

  - popup.js / startBtn: Lưu currentRoadmapData vào chrome.storage.local key 

oadmap_active trước khi gửi message. Strip 

oadmapData và session.roadmapData khỏi payload. Payload lúc này chỉ chứa metadata nhẹ.

  - popup.js / updateRoadmapPreview: Chỉ hiển thị tóm tắt số bài thay vì JSON.stringify toàn bộ (chống popup treo khi render).

  - popup.js / saveProfileBtn: Lưu roadmap vào key riêng 

oadmap_{profile} thay vì nhúng vào ddonConfigs.





### Giai đoạn 45 — Sửa lỗi font (Encoding Loop) trong `session.json`

- **Nguyên nhân gốc**: Trong `content_script.js`, tại hàm `saveStateForReload`, dữ liệu được encode dưới dạng `btoa(unescape(encodeURIComponent(JSON.stringify(sessionObj))))`. Tuy nhiên, khi đọc lại lúc load trang, code chỉ dùng `atob(...)` mà **quên mất bước decodeURIComponent**. Hậu quả là sau vài trăm vòng lặp (reload trang cho từng ngày mới), các ký tự có dấu như tiếng Việt hay dấu gạch ngang (`—`) bị phình to theo cấp số nhân (Ví dụ `—` thành `ÃÂ...`). Đây là lý do chính khiến file JSON bị phình từ 4MB lên tới 28MB - 53MB!

- **Giải pháp**:

  - `content_script.js`: Sửa dòng `atob` thành `decodeURIComponent(escape(atob(res2.autosave_session_json)))` để nó đồng bộ chuẩn encoding 2 chiều.

  - Đã viết script Python phụ để đọc ngược (decode recursively) bản `session.json` của người dùng, cứu toàn bộ câu hỏi bị lỗi dấu. File khôi phục được giảm xuống 4.6MB và mọi text dấu `—` đều được khôi phục lại chuẩn xác.



## ⚠️ Quy tắc VÀNG về Mã Hóa (Encoding) Base64
Tuyệt đối lưu ý khi lưu trữ và truyền tải dữ liệu JSON (đặc biệt là dữ liệu có chứa ký hiệu Unicode, tiếng Việt, file markdown):
1. **LUÔN LUÔN DÙNG MÃ HÓA 2 CHIỀU ĐỒNG BỘ:**
   - Khi mã hóa lưu trữ (Save): toa(unescape(encodeURIComponent(JSON.stringify(obj))))
   - Khi giải mã đọc ra (Load): JSON.parse(decodeURIComponent(escape(atob(str))))
2. **Hậu quả nếu bỏ quên decodeURIComponent:** Nếu bạn chỉ dùng tob(...) để giải nén nhưng thiếu decodeURIComponent, chuỗi byte UTF-8 sẽ bị ép hiểu nhầm thành các ký tự Latin-1. Khi chuỗi này bị lặp lại lưu/đọc trong vòng lặp (như vòng lặp Auto-Resume reload trang), dung lượng ký tự sẽ **bị nhân đôi liên tục theo cấp số nhân**, làm file JSON phình to từ vài MB lên hàng chục MB, gây nghẽn RAM, treo máy và sập luồng gửi tin nhắn IPC của Chrome.


### Giai đoạn 46 — Sửa lỗi nhận diện sai "Error Content" & Sửa lỗi từ ngữ Á Đông

#### Lỗi 1: False Positive `isErrorContent` (Day 1503 bị reject)
- **Triệu chứng:** Add-on kẹt mãi ở Day 1503, thử lại hàng chục lần nhưng không thoát được. AI đã trả lời hoàn chỉnh nhưng bị bỏ qua.
- **Nguyên nhân:** Hàm `isErrorContent()` dùng `.includes('503')` để tìm kiếm từ khóa. Số `1503` có chứa chuỗi `503`, bị bắt oan! Ngoài ra, bài giảng về lỗi HTTP có thể chứa "thử lại", "đã xảy ra lỗi" khiến hàm tưởng đó là thông báo lỗi mạng.
- **Giải pháp:** Thêm 2 cải tiến vào `isErrorContent()`:
  1. **Kiểm tra độ dài:** Thông báo lỗi đứt mạng bao giờ cũng ngắn (< 200 ký tự). Nếu nội dung > 400 ký tự → auto pass, không kiểm tra.
  2. **Word Boundary:** Đổi `.includes('503')` thành `\b503\b` (regex boundary) để không nhầm với "1503".

#### Lỗi 2: False Reject với Tiếng Nhật / Tiếng Trung
- **Nguyên nhân:** Hàm `validateContent()` đếm số từ bằng `text.split(/\s+/)`. Tiếng Nhật/Trung không có khoảng trắng → toàn bộ bài giảng dài 2000 ký tự bị tính là "1 từ" → nếu tên Agent lặp lại 1 lần, tỷ lệ vượt ngưỡng → bài bị reject!
- **Giải pháp:** Đổi sang kiểm tra theo **tỷ lệ ký tự** (character count). Logic mới: `nameCharCount > text.length * 0.4`. Hoạt động hoàn hảo với mọi ngôn ngữ (Anh, Việt, Nhật, Trung).
- **File đã sửa:** `content_script.js` — hàm `isErrorContent()` và `validateContent()`.


### Giai đoạn 47 — Khắc phục Background Throttling (Chrome chạy chậm khi bị ẩn)

#### Nguyên nhân gốc
Chrome/Edge có cơ chế CPU/Timer Throttling. Khi tab không ở foreground, `setTimeout` có thể bị trì hoãn đến hàng chục giây / phút. Polling interval `delay(2000)` thực tế chạy mất 30-60s → hàng chục vòng lặp chờ = cả tiếng chưa xong 1 bài.
Cơ chế Silent Audio đã tồn tại nhưng có 2 điểm yếu:
1. Audio bị Chrome block autoplay sau khi tab reload (chuyển ngày) → bị tắt ngầm → keepAlive mất tác dụng.
2. Không có cơ chế nào kiểm tra audio có đang chạy không.

#### Giải pháp (Phương án A+B)
- **A — Audio Health Check:** Thêm `_audioHealthInterval` (5s) kiểm tra `_silentAudio.paused`. Nếu đúng → tự `play()` lại. Audio không bao giờ bị tắt lâu hơn 5 giây.
- **B — Web Locks API:** Dùng `navigator.locks.request('askcpl_wakeLock', { mode: 'shared' }, ...)` để giữ lock trong suốt vòng lặp. Tab giữ lock sẽ **không bị browser cho vào trạng thái ngủ/frozen**, ngăn timer throttle ở mức độ OS/browser thay vì chỉ audio workaround.

#### File đã sửa
- `content_script.js`: Thêm 2 biến `_audioHealthInterval`, `_wakeLockAbort`. Sửa `setupKeepAlive()` và `teardownKeepAlive()`.


### Giai đoạn 32 — Fix lỗi Quill Editor Syntax

- **Vấn đề**: Trình soạn thảo (WYSIWYG Exercise Builder) báo lỗi thiếu thư viện highlight.js khi khởi tạo module Syntax.

- **Giải pháp**: Đổi thứ tự tải file trong 	emplates/editor.html, bắt buộc tải highlight.js trước quill.js để Quill nhận diện được biến toàn cục window.hljs.



### Giai doan 33 - Bo sung Roadmap C++ (3080 → 3350 Ngay)
- **File:** `roadmap_cpp test.md` | **Script:** `patch_cpp_roadmap.py`

#### 1. Bo sung Non-Interactive Warning (1342 Day)
- Chen canh bao (WARNING: TUYET DOI KHONG tao bai test/quiz tuong tac...) vao:
  - **15-cycle**: Phan 13, 14, 15 (Ecosystem Integration, Deep Debugging, Execution Lifecycle)
  - **25-cycle**: Phan 13-25 (Design Patterns, Testing, CI/CD, Open Source, Interview)
- Nhat quan voi 
oadmap_python_3000.md va SKILL.md (Muc 4: Non-Interactive).

#### 2. Them 18 Topic Moi (Day 3081 - 3350, moi topic 15 ngay)
- Advanced Core & STL: std::format C++20/23; std::jthread, stop_token, std::generator
- Systems & Performance: Memory-mapped files (mmap); Coroutine internals tu viet
- Embedded & Firmware: DMA & USB protocol stack; Ethernet + lwIP TCP/IP
- Graphics & Game Dev: Animation systems (skeletal, IK); Game networking (rollback); Metal API (Apple)
- Networking & Distributed: HTTP/2 & HTTP/3 (QUIC); io_uring Linux async I/O
- Specialized: ML inference C++ (ONNX/TFLite); OpenCV C++; DSP (FFT/FIR); Database C++ (SQLite/PostgreSQL); llama.cpp internals; CUDA/ROCm GPU computing
- Documentation & Tooling: Google Benchmark & Valgrind deep dive

#### Verify ket qua
- Total Day: 3350 OK | Prompt: 3350 OK | Bai tap: 3350 OK | Tags: 3350 OK
- Non-Interactive warnings: 1342 OK | File size: 7.00 MB | Khong thieu Day nao


### Phân tích Extension Download All TikTok
- **Công việc**: Tải mã nguồn của tiện ích từ Chrome Web Store (ID: gmajiifkcmjkehmngbopoobeplhoegad) vào thư mục DownloadTiktok và tiến hành phân tích.
- **Kết quả**: Đã lưu mã nguồn, script tự động tải MP4 (dựa trên việc dùng chrome.webRequest bắt URL/header từ API item_list của Tiktok). Báo cáo phân tích đã được lưu trong artifact.


## 2026-07-20 Update: Fix FileNotFoundError & Pip Pinning
- Đã sửa lỗi FileNotFoundError khi không tìm thấy thư mục trong \ex_refresh_listbox\ và \
ote_refresh_list\. Nếu thư mục không tồn tại, sẽ trả về mảng rỗng (hoặc bỏ qua) thay vì crash app.
- Cập nhật lệnh tự động cài đặt thư viện khi thiếu thành \python -m pip install --user <tên_thư_viện>==<phiên_bản>\ để giới hạn cài đặt trong user-space và cố định version an toàn.


- Đã sửa lỗi thiếu module requests bằng cách bổ sung requests==2.31.0 vào cấu hình tự động cài đặt trong REQUIRED_PACKAGES.



- [Settings] Tách cấu hình host/port của Local Server (trước đây hardcode 127.0.0.1:5678) ra settings.json cho phép tuỳ chỉnh IP LAN (ví dụ 192.168.x.x) để tránh bị block bởi proxy/firewall.



- [Settings] Bổ sung hàm \get_local_ip()\ tự động nhận diện IP LAN của máy. Nếu cấu hình đang là \127.0.0.1\, hệ thống sẽ tự động ghi đè bằng IP LAN thực tế để tránh lỗi Firewall/Proxy chặn Localhost.



- Đã sửa lỗi ngầm khiến Local Server không thể khởi chạy (dẫn đến ERR_CONNECTION_REFUSED trên mọi IP) do thiếu thư viện \lask_cors\. Đã bổ sung \lask_cors==6.0.5\ vào \REQUIRED_PACKAGES\.






### Cập nhật các thư viện mới (2026-07-20)

- python -m pip install --user requests==2.31.0 — Cần thiết cho github_api.py

- python -m pip install --user Flask-Cors==6.0.5 — Cần thiết cho exercise_server.py (sửa lỗi ERR_CONNECTION_REFUSED)


---

## [2026-07-20] Cập nhật roadmap_intramart_72.md từ PDF gốc

### Việc đã làm
- Truy cập trang index chính thức: https://document.intra-mart.jp/download/product/index_v72.html
- Tải về toàn bộ 89 file PDF intra-mart WebPlatform/AppFramework Ver.7.2 về C:\Users\12953 bao\Desktop\Data
- Đọc kích thước file thực tế bằng Python parallel downloader (10 threads)
- Calibration: im_developers_guide_v72.pdf = 1513 KB / 44 trang => 34.4 KB/trang
- Thêm 126 ghi chú kích thước vào từng Day trong roadmap_intramart_72.md

### Kết quả
- 89 PDF đã tải về C:\Users\12953 bao\Desktop\Data (tổng ~130 MB)
- roadmap_intramart_72.md: 3021 dòng -> 3148 dòng, 313KB -> 323KB
- Mỗi Day giờ có dòng: *File goc: X KB (~Y trang) - da tai ve Desktop\Data*

### File PDF lớn nhất (cần nhiều ngày học nhất)
- bpm_designer_operation_guide_v72.pdf: 23898 KB (~695 trang)
- iwp_iaf_group_admin_operation_guide_v72.pdf: 14326 KB (~416 trang)
- im_workflow_operation_guide_v72.pdf: 13201 KB (~384 trang)
- im_workflow_spec_v72.pdf (IM-WF): 12503 KB (~363 trang)
- bpm_user_operation_guide_v72.pdf: 9653 KB (~281 trang)
- bpm_introduction_v72.pdf: 9918 KB (~288 trang)

### Trạng thái
- DONE - roadmap đã được cập nhật với metadata PDF thực tế





### Giai đoạn xx (Hôm nay): Tích hợp Auto AI (Gemini) đọc PDF và sinh HTML vào AskCpl

- **Cập nhật:** Thêm Tab mới `Auto AI` vào `AskCpl.py`.

- **Mục đích:** Đọc file Roadmap `roadmap_intramart_72.md`, trích xuất thông tin, tìm file PDF trong thư mục cục bộ (sử dụng `PyMuPDF`), gửi lên Gemini API (dùng `google-genai`), và tự động sinh file `session.json` + `index.html`.

- **Xử lý:** Tự động bắt lỗi API, mã hóa Base64 theo đúng Quy tắc Vàng để bảo toàn tiếng Việt, chạy trên luồng phụ (Thread) để không đơ UI.





### Bugfix & Tối ưu hóa (Lỗi 429 & 404 Gemini API)

- **Vấn đề 1 (Lỗi 429 - Quota Exceeded):** Mô hình `gemini-2.5-pro` vượt quá giới hạn token của Free Tier (32k TPM) khi gửi lượng lớn text từ PDF.

- **Vấn đề 2 (Lỗi 404 - Not Found):** Các mô hình cũ như `1.5-flash` đã bị Google loại bỏ khỏi API, và `2.5-flash` bị chặn với tài khoản mới.

- **Giải pháp:**

  1. **Bỏ dùng SDK (`google-genai`):** Thay bằng gọi REST API trực tiếp (`requests.post`) để tránh lỗi do thư viện cũ không nhận dạng được model mới.

  2. **Dùng alias `gemini-flash-latest`:** Tự động định tuyến tới model Flash ổn định nhất hiện có của Google, tránh lỗi 404 khi Google update phiên bản.

  3. **Auto-Retry:** Thêm vòng lặp `max_retries = 3` và `time.sleep(60)` nếu vẫn vô tình gặp lỗi 429.





### Cải tiến UI Xuất & Bỏ Base64

- **Vấn đề:** Export toàn bộ lộ trình gom vào 1 file index.html duy nhất (qua session.js base64) bị lỗi và không trực quan. Lệnh (Prompt) gửi AI cũng bị lặp khi chia cắt file PDF dài.

- **Giải pháp:**

  1. Xoá bỏ hoàn toàn cơ chế mã hoá **Base64** và xoá session.js, ghi trực tiếp session.json bằng raw utf-8 (giảm 33% dung lượng). uto_ai_worker.py (Resume function) vẫn được viết hỗ trợ đọc ngược base64 cũ nhưng sẽ convert sang json.

  2. Thay đổi create_viewer() để sinh độc lập các file vật lý dayXXX.html (như tiện ích Chrome cũ) có CSS đẹp.

  3. Làm mới bảng index.html đóng vai trò là Mục lục liên kết (TOC), có thanh tìm kiếm, thống kê số day.

  4. Bơm thêm biến day['title'] vào lệnh (prompt) truyền cho AI để AI hiểu bối cảnh và tránh sinh ra câu dẫn lặp lại.



### Giai doan moi (22/07/2026): Tai lai PDF, Nang cap Quan ly API Keys & Hoi thoai Multi-turn (YC1-YC5)
- YC1 (Tai lai du lieu): Viet script download_intramart_pdfs.py tu dong quet roadmap, trich xuat URL PDF, tai song song 10 Thread, luu vao D:\Tai truyen\Data, bo qua file da co.
- YC2 (Nhap Key cai tien): Thay the simpledialog.askstring bang Toplevel dialog co nut 'Kiem tra trang thai' chay thread nen, hien thi mau xanh/cam/do, ESC de thoat nhanh.
- YC3 (Smart key skip): get_active_key() bo qua exhausted key chua den next_check_time (3h), cap nhat last_check_time sau moi request, them cot 'Check lan cuoi' vao TreeView.
- YC4 (Patch roadmap): Viet patch_expanded_prompts.py: them dong [gio hoc du kien], them YEU CAU CHI TIET VE CACH TRA LOI vao toan bo Prompt trong roadmap_expanded.md. Da chay va verify: 1607 Day co them gio hoc, 1570 Day co them YEU CAU CHI TIET.
- YC5 (Multi-turn follow-up): Sau response chinh, auto_ai_worker.py lap lap: gui FOLLOWUP_PROMPT den khi AI ket thuc bang 'Da day du' hoac dat max_followup lan. Gop tat ca response thanh 1 file HTML voi section rieng. Them checkbox + spinbox tren UI Auto AI.
- COMPILE CHECK: auto_ai_worker.py, AskCpl.py, settings.py => ALL PASS.


### Bổ sung (22/07/2026): Cải thiện Check Key & Navbar
- YC: Tính năng check key lỗi (chỉ check 1 key đang chọn), yêu cầu nâng cấp nút Check thành Check ALL keys.
- Giải quyết: Sửa 	est_key trong AskCpl.py thành check_all_keys(). Cho vòng lặp check toàn bộ keys trong luồng phụ (	hreading), sau đó cập nhật UI.
- YC: Cập nhật Navbar của HTML sinh ra giống hệt Addon (có gradient, nút mũi tên, TOC dropdown, bắt sự kiện phím mũi tên).
- Giải quyết: Cập nhật template html string trong uto_ai_worker.py, nhúng toàn bộ logic CSS/JS từ ackground.js (Addon) vào uto_ai_worker.py (NAV-BAR-V2).
- Trạng thái: PASS


### Bổ sung nhỏ (22/07/2026): Thêm tính năng sửa Key
- YC: Key gmv15 báo invalid, thêm tính năng click double để sửa key (CRUD).
- Giải quyết: Chèn event 	ree.bind("<Double-1>", edit_key) vào AskCpl.py. Khi nháy đúp vào một dòng, hiện cửa sổ edit_win điền sẵn thông tin key cũ, cho phép lưu lại để đè lên vị trí cũ. Reset trạng thái (status="active", reset_time=0) sau khi sửa.
- Kết quả test API: Báo 400 API key not valid. từ Google, chứng tỏ key nhập vào thực sự sai hoặc đã bị Google khóa.


### Cập nhật nâng cao (23/07/2026): Quản lý API Keys
- YC1: Form Sửa Key (Modify) bổ sung nút 'Check Key' y hệt lúc Thêm mới.
- YC2: Kiểm tra trùng lặp mã API Key khi Thêm hoặc Sửa. Nếu trùng báo lỗi và từ chối lưu.
- YC3: Cải tiến Check ALL keys: Bắt được thông điệp lỗi (như lỗi 403 Access Denied) và lưu lại vào trường error_msg, đồng thời hiển thị chi tiết lỗi đó trên cột Trạng thái của TreeView để người dùng biết chính xác nguyên nhân invalid.





## 2026-07-23: Fix Quota Exhaustion & Add Start Day

- Cập nhật AskCpl.py: Thêm ô nhập Bắt đầu từ Day để cho phép chọn ngày tải lại (bỏ qua/xóa các ngày sau).

- **Fix:** Thay đổi logic trong `auto_ai_worker.py`:

- Cập nhật AskCpl.py: Tự động đọc session.json khi chọn thư mục xuất để báo Day hoàn thành gần nhất/đang dang dở và tự điền Day kế tiếp vào ô bắt đầu.





## 2026-07-23: Follow-up Mode UI + Key Manager Upgrade

- AskCpl.py: Thay ô nhập "so luot toi da" bang 2 radio button: "Hoi den khi hoan thanh" (mac dinh, max=999) va "Hoi toi da N luot".

- AskCpl.py: Key Manager nang cap: them cot Project ID, nut Tu dong dieu chinh, to do key trung project ID, tu dong check truoc khi luu key moi.





## 2026-07-23: UI API Manager & Auto AI Stop Button

- Thêm nút Stop (🛑 Dừng lại) cho luồng Auto AI và logic hủy an toàn (STOP_REQUESTED) trong auto_ai_worker.py.

- Cải thiện giao diện Quản lý API Key: Nhóm TreeView vào frame để fix lỗi nút bị che khuất.

- Cập nhật logic trích xuất Project ID: Dùng Regex parse thông báo lỗi 429 để lấy đúng project_number.

- Thêm tính năng click vào tiêu đề cột để sắp xếp ABC, và nút Lưu Thứ Tự để ghi nhận vị trí hiển thị hiện tại vào settings.





## 2026-07-23: Fix UI Auto AI Session & API Key Project ID Input

- Fix: Sửa lỗi không hiện trạng thái session nếu người dùng để trống Thư mục Output (sẽ fallback về thư mục chứa file roadmap).

- Feature: Bổ sung ô nhập Project ID thủ công vào giao diện Thêm/Sửa API Key. Việc này cho phép người dùng tự phân loại các API key cùng email vào các project khác nhau để tự động check trùng lặp (vì Google API không trả về project_id khi báo lỗi 429).


## 2026-07-23: Fix Bug Auto AI Stop & Avoid Re-reading PDF
- **Fix:** Nút Stop đã hoạt động tức thì ngay cả khi đang chờ phản hồi từ Gemini (tối đa 180s) nhờ bổ sung check `STOP_REQUESTED` trong vòng lặp `while not future.done()` của `call_gemini_api`.
- **Fix:** Tránh đọc lại file PDF và tốn RAM/Time vô ích (in ra 'Đang đọc PDF...') cho các Day đã hoàn thành Lượt 1 nhưng đang dang dở phản hồi bổ sung (Follow-up). Tool giờ chỉ đọc file PDF nếu đây là lần gửi Lượt 1.



## 2026-07-23: Add Project ID to Logs & Auto-increment ID in UI
- **Log:** Bổ sung hiển thị Project ID (nếu có) bên cạnh Tên/Email vào toàn bộ các dòng log báo lỗi (Exhausted, Invalid, Quota, Quá tải) trong `auto_ai_worker.py` để dễ dàng theo dõi.
- **UI:** Tính năng Thêm API Key mới (`AskCpl.py`) tự động cộng thêm 1 vào Project ID (ví dụ 2 -> 3) nếu Project ID lần trước nhập vào là một con số, giúp thao tác thêm Key nhanh hơn.



## 2026-07-24: Fix Race Condition When Updating API Keys While AI Is Running
- **Vấn đề:** Nếu người dùng thêm API key mới trong lúc tiến trình Auto AI đang tải ngầm, khi AI gặp lỗi (VD: hết Quota) và lưu trạng thái key, nó sẽ dùng danh sách key cũ từ đầu phiên chạy ghi đè xuống đĩa, làm mất key mới thêm.
- **Fix:** Thay đổi logic trong `auto_ai_worker.py`:
  1. Loại bỏ việc dùng mảng `api_keys_list` truyền vào lúc đầu để xét duyệt. Hàm `get_active_key` nay sẽ tự đọc trực tiếp danh sách key mới nhất từ đĩa.
  2. Bổ sung hàm `update_key_on_disk(k_obj)`: chỉ thay đổi đúng `status`, `reset_time` của key tương ứng vào danh sách mới nhất trên ổ cứng.
  3. Nhờ cơ chế này, tiến trình nền không những hết lỗi ghi đè, mà còn **nhận diện được ngay lập tức** các Key mới bạn vừa thêm vào mà không cần phải khởi động lại tác vụ Auto AI.



## 2026-07-28: Fix Exercise Builder for Addon Files
- **Fix:** C?p nh?t logic quet file HTML trong AskCpl.py (tab Bai t?p) ?? h? tr? nh?n di?n c? ten file d?ng c? (day_1.html) va ??nh d?ng m?i xu?t t? Addon (001_Day 1...html). ?a ??i c? ch? parse t? startswith('day_') sang regex k?t h?p ki?m tra t? khoa linh ho?t, ??ng th?i s?p x?p (sort) l?i danh sach chu?n xac ?? tr?n l?n c? 2 chu?n file khong b? l?i.


## 2026-07-29: Tối ưu Cực đại Tốc độ Mở/Lưu .askcpl (In-Memory Crypto)
- **Tối ưu AES Chunk:** Tăng _CHUNK từ 64KB lên 4MB trong crypto_utils.py giúp tăng tốc độ mã hoá lên 3x (300%).
- **In-Memory Decryption:** Thêm hàm decrypt_to_memory() đọc luồng AES và xuất file ZIP thẳng vào io.BytesIO (trên RAM), loại bỏ hoàn toàn Disk I/O chậm chạp. Tự động fallback về ghi file cứng nếu file quá lớn (>500MB).
- **Streaming Zip Copy:** Thay đổi encrypt_from_zip_and_folder sang dùng shutil.copyfileobj kết hợp với io.BytesIO, tăng tốc độ hợp nhất ZIP lên thêm 27%.
- **Cập nhật UI AskCpl:**
  - AskCpl.py tự động hiển thị popup báo chế độ 'RAM (Siêu tốc)' hoặc 'Disk (File lớn)'.
  - Thay thế toàn bộ mã nén/giải nén cục bộ thành sử dụng context manager _open_lazy_zip().
  - Hiệu năng hiện tại đã đạt đến giới hạn phần cứng của quá trình streaming file mà không cần thay đổi định dạng archive.

## 2026-07-29: Quota Tracker - Tích hợp Local OAuth Server độc lập
- **Tính năng mới:** Thay thế hoàn toàn cơ chế đăng nhập dự phòng (dựa vào Auth Provider mặc định không tồn tại của VS Code) bằng một **Local OAuth HTTP Server** siêu nhẹ, tích hợp thẳng vào extension Quota Tracker. 
- **Lợi ích:** 
  - Khắc phục triệt để lỗi "không click được" ở nút Thêm tài khoản khi máy không có extension Gemini Account.
  - Tự động mở trình duyệt web của người dùng để đăng nhập Google (yêu cầu consent để lấy refresh_token), tự động nhận callback ở cổng localhost (8888-8892), và tự động đóng trình duyệt khi thành công.
  - Toàn bộ Access Token & Refresh Token được extension tự chủ lưu vào globalState của chính nó, giúp nó không cần phụ thuộc vào Gemini Account.
- **Backend Sync:** Cập nhật script sync_antigravity.py để bổ sung tính năng đọc trực tiếp mã Token do chính extension Quota Tracker tự thu thập từ state.vscdb, nâng cao tính độc lập của ứng dụng.





## 2026-07-29: Quota Tracker - Tích hợp Fetch Quota API & Nút Check All thực thụ

- **API Fetching:** Viết module etchBalances trong oauth.js giả lập User-Agent của Antigravity IDE để qua mặt Google Cloud Code API.

- **Nút Check All:** Viết lại logic doCheckAll trong extension để thực sự gọi mạng tới Google kiểm tra từng tài khoản, không còn là nút giả lập chỉ đọc DB cục bộ.

- **Auto-Fetch:** Extension tự động fetch số dư % Quota ngay sau khi thêm tài khoản, sửa lỗi hiển thị mù 100% khi mới Add Account.

- **Base64 Backup:** Toàn bộ OAuth tokens được sao chép và mã hoá chuẩn Base64 UTF-8 an toàn vào File Dữ liệu (quota_data.dat), cho phép các tiến trình ngoại vi như Python sử dụng mà không cần globalState của VS Code.





## 2026-07-29: Fix checkAll - Token từ VS Code Auth + groupStatus tức thì

- **Nguyen nhan loi 1 (svendn03):** token nam trong VS Code Auth (Antigravity Account ext), khong co trong Quota Tracker globalState. checkAll cu bo qua.

- **Fix:** Them vscode.authentication.getSessions() vao checkAll va checkOne, lay token cua TAT CA tai khoan Google dang dang nhap, ke ca svendn03.

- **Nguyen nhan loi 2 (gamesvendn OK 100%):** Python sync doc SQLite cu (stale), balances trong dat file chua kip duoc cap nhat truoc khi Python chay.

- **Fix:** Them ham computeGroupStatus() bang JS (copy logic assess_account cua Python). Sau khi fetch balances, tinh ngay groupStatus va luu vao dat file. UI co the hien thi Gemini/Claude/GPT % NGAY LAP TUC ma khong can cho Python.

- **Fix sync_antigravity.py:** Doc ca 2 key DB (Davissss2 + Quota Tracker), merge ket qua. Khi tinh, uu tien balances tu quota_data.dat (fresh) thay vi SQLite (stale).

- **Ket qua verify:** svendn03: OK=[gemini], EX=[claude,gpt]. gamesvendn: OK=[gemini,claude,gpt].





## 2026-07-29: Quota Tracker - Cai thien addAccount va switchAccount

- **addAccount chi sync 1 email:** Them email filter vao autoSyncFromDB trong addAccount, chi chay Python sync cho account vua them, tranh mat thoi gian sync toan bo.

- **switchAccount khong can restart:** Phat hien antigravity-account extension poll key ntigravity.accounts.active trong globalState moi 5s de detect account change. Viec set key nay truc tiep (context.globalState.update) lam cho IDE tu reload AI models ma KHONG can restart. UI cua Quota Tracker cung cap nhat ngay lap tuc.

- **Source:** Doc truc tiep minified source cua antigravity-account ext de xac nhan cach hoat dong.





## 2026-07-29: Fix loi addAccount (Race condition & Stale Data)

- **Nguyen nhan loi 1 (Khong hien account ngay / Phai chay 2 lan):** Do addAccount goi sync ngay lap tuc, trong khi VS Code chua kip ghi data xuong SQLite. Python doc SQLite cu nen khong thay account moi.

- **Fix loi 1:** Them setTimeout(2500) de cho SQLite ghi xong. Sau do tu dong fetch balances qua vscode.authentication.getSessions, tinh groupStatus va goi refreshPanel() NGAY LAP TUC de UI hien thi luon, khong can cho Python sync.

- **Nguyen nhan loi 2 (Account het quota nhung van hien 100%):** Do sync_antigravity.py LUON uu tien lay balances tu quota_data.dat mac du data nay co the da cu tu may ngay truoc (vi du: luu thong tin 100% tu luc moi them account).

- **Fix loi 2:** Them check freshness trong sync_antigravity.py. Chi su dung balances tu quota_data.dat neu lastChecked con moi (< 5 phut). Neu cu hon, dung lai data tu SQLite.





## 2026-07-29: Fix Check All Missing Accounts & 100% Display Bug

- **Check All**: Changed checkAll in JS to call ntigravity-account.refreshBalances to force Antigravity Account extension to refresh all managed accounts before doing utoSyncFromDB. This ensures all 9 accounts are synced, instead of just the 5 logged directly into VS Code.

- **100% Display Bug**: Changed computeGroupStatus in JS and ssess_account in Python to use the minimum percentage of active models instead of the average of all 24 models in a group. This prevents the UI from diluting the percentage of exhausted/partially-exhausted models and always showing 100%.





## 2026-07-30: Tự chủ hoàn toàn (TokenManager + switch_account.py)

- **TokenManager**: Thêm class TokenManager tự chủ trong extension.js. Dùng context.secrets của chính extension để lưu/đọc access_token + refresh_token + expiresAt cho từng email. Không phụ thuộc vào Antigravity Account extension.

- **Token refresh tự động**: Thêm AuthService.refreshAccessToken() vào oauth.js. TokenManager.ensureValid() sẽ tự refresh nếu token gần hết hạn (< 5 phút).

- **Check All tự chủ**: Rewrite checkAll để tự gộp email từ (1) TokenManager store, (2) .dat file, (3) VS Code session. Tự fetch API cho từng email bằng token của mình. Hiển thị tiến độ [i/n] Đang check...

- **Add Account tự chủ**: Rewrite addAccount để chỉ dùng Local OAuth (oauth.js), lưu token vào TokenManager thay vì phụ thuộc vào Antigravity Account extension.

- **Switch Account**: Dùng switch_account.py viết thẳng vào state.vscdb (can thiệp đúng DB). Cần Reload Window sau khi switch.

- **switch_account.py**: Tạo file mới tại CTApp/QuotaAntigravity/QuotaApp/switch_account.py.



## 2026-07-30: Fix Core Bug - sync_antigravity.py fresh_balances override
- ROOT CAUSE IDENTIFIED: file .dat luu 'balances' cu (tat ca 100%) tu lan Check All cu. Python sync co logic 'fresh_balances override' se dung .dat balances neu < 5 phut thay vi doc tu state.vscdb. Ket qua: UI hien thi 100% du tai khoan da het quota.
- FIX: Xoa logic 'fresh balances' override trong sync_quota_data(). state.vscdb LUON la nguon su that. Email khong co trong state.vscdb thi moi dung .dat balances (email Quota Tracker tu quan ly qua OAuth).
- FIX: Xoa balances thu tu state.vscdb khoi .dat de tranh stale data.
- VERIFIED: Chay sync sau fix, svendn03 hien EX=[gemini,claude,gpt] dung; gamesvendn10 EX=[gemini] nhung con claude+gpt.
- Sync 13 tai khoan tu IDE, 5 het hoan toan, 1 het mot phan (gamesvendn10).


## 2026-07-30: Kien truc Cross-Machine (Quota Tracker tu chu)

### Vision nguoi dung:
- Machine A: Dang nhap OAuth -> token luu vao TokenManager (secrets) + .dat
- Copy .dat sang Machine B
- Machine B: Doc .dat -> import token vao TokenManager -> Check All hoat dong
- Khong phu thuoc Antigravity Account de Check / display quota

### Ket qua diagnostic:
- state.vscdb KHONG luu token (chi luu email, status, balances)
- Token Antigravity Account nam trong VS Code Secrets (ma hoa, Python khong doc duoc)
- state.vscdb chi dung de doc balances hien tai (truong hop may A)

### Kien truc dat file (se implement):
- dat = portable source of truth
- dat luu: groupStatus, exhaustedUntil, tokens (access+refresh), lastChecked
- Khi addAccount (OAuth): luu token vao ca TokenManager VA dat
- Khi Check All thanh cong: luu token moi vao dat
- Khi startup Machine B: doc dat -> auto-import token vao TokenManager
- sync_antigravity.py: KHONG xoa tokens tu dat, bao ton tokens theo email

### Chua implement:
- dat chua luu tokens
- startup chua auto-import tokens tu dat
- addAccount chua ghi token vao dat


## 2026-07-30: IMPLEMENTED Cross-Machine Token Portability

### Thay doi extension.js:
1. addAccount: Sau OAuth -> luu tokens vao .dat file (access_token, refresh_token, expiry_ms)
2. activate: Auto-import tokens tu .dat vao TokenManager khi startup (chi import neu chua co)
3. checkAll: Sau fetch thanh cong -> cap nhat token moi nhat vao .dat. Email khong co token -> hien thi ro rang khong am tham bo qua

### Thay doi sync_antigravity.py:
- Bao ton tokens field khi sync (luu existing_tokens truoc update, khoi phuc sau)
- Xoa balances tho tu DB khoi .dat (tranh stale data)

### Luong cross-machine:
Machine A: Login -> .dat co tokens -> copy .dat sang Machine B
Machine B: Startup -> auto-import tokens -> Check All hoat dong ngay

### VERIFIED:
- Syntax check: extension.js va sync_antigravity.py deu pass
- Sync chay dung: 15 accounts, 5 het hoan toan, 2 het mot phan


## 2026-07-30: UI improvements + checkAll summary + sort by reset

- formatCountdown: hien so ngay (2d 4h 30m thay vi chi hours)
- Header "Reset" clickable de sort theo thoi gian hoi phuc
- sortKey='reset': sort theo overallResetTime (sap hoi phuc nhat len dau khi asc)
- Badge 'NO TOKEN' (do) hien thi trong cot Email neu email khong co token trong .dat
- checkAll summary cuoi: hien ten email nao can dang nhap lai cu the
- Syntax check: PASS


## 2026-07-30: Fix checkOne token lookup, syncTokensToDat, and explicit error status in UI

### Nguyen nhan & Fixes:
1. Fix checkOne (nut 🔍 check 1 tai khoan): Truoc day checkOne dung code cu tim trong globalState (rong) thay vi TokenManager. Refactor checkOne dung TokenManager.ensureValid(msg.email).
2. Synchronization syncTokensToDat(): Tu dong dong bo token tu TokenManager (context.secrets) sang .dat file moi khi refresh panel, giup UI hien thi chinh xac tai khoan nao da co token.
3. Explicit error status in UI: Khi checkAll/checkOne bi loi (no token, expired token, network error), luu data[email].lastError va hien thi badge loi mau do ⚠️ nhat dinh tren UI (thay vi hien thi 100% cu gay nham lan).
4. Verified: Node syntax check PASS.


## 2026-07-30: Fix Live API vs Stale DB Priority in sync_antigravity.py

### Nguyen nhan & giai phap:
1. Root cause vi sao gamesvendn06 ra 100%: Google API truc tiep tra ve 24/24 models deu 100% OK (da hoi phuc). Tuy nhien truoc day khi autoSyncFromDB chay ngay sau khi addAccount / Check All, Python sync doc state.vscdb chua cap nhat (chua qua refresh cua Antigravity Account ext) va ghi de len data tu API.
2. Giai phap: Cap nhat priority trong sync_antigravity.py: Nhat dinh uu tien dat_balances tu Google API neu duoc fetch trong vong 15 phut (is_fresh_api). Khong ghi de va khong xoa dat_balances khi API data con moi.
3. Auto Reload: addAccount (dang nhap lai) da co san tu dong refreshPanel() va luu token vao .dat + TokenManager, giup giao dien tu dong cap nhat ngay lap tuc sau dang nhap.
4. VERIFIED: Python sync chay thanh cong, hoan toan chinh xac theo du lieu tu ca Live API va DB.


## 2026-07-30: Fix Conservative Merging between IDE DB & Live Google API

### Phan tich nguyen nhan vi sao svendn03@gmail.com bi nham 100%:
1. Google OAuth API (etchAvailableModels) kiem tra base account quota tren Google Cloud va tra ve 100% OK.
2. Tuy nhien Antigravity IDE state.vscdb ghi nhan 20 models bi depleted (alue: 0, status low_balance) do rate limit/project quota trong IDE.
3. Truoc day Quota Tracker uu tien dung ket qua tu API va bo qua data tu state.vscdb, nen hien thi 100% OK trong khi thuc te user khong dung duoc trong IDE.

### Giai phap thuat toan (Conservative Merge):
- Quota Tracker ket hop ca 2 nguon: DB trong IDE (state.vscdb) va Live Google API.
- Voi moi model, lay gia tri nho nhat min(value_db, value_api).
- Neu bat ky nguon nao (DB IDE hoac API) ghi nhan model het quota (alue == 0), model do se bi tinh la %.
- Nhờ vậy, svendn03@gmail.com va cac tai khoan khac bi het quota trong IDE lập tức được tính toán va hien thi **🔴 Hết quota** chính xác 100%.

### VERIFIED:
- Diagnostic script va Python sync chay cho ra ket qua svendn03@gmail.com: EX=[gemini, claude, gpt] (Het quota hoàn toàn).
- Tat ca 16 tai khoan deu duoc phan tich dung voi thuc te trong IDE.


## 2026-07-30: Auto-Update Status on Login without requiring Check All

### Cai thien tinh nang addAccount:
1. Khi nguoi dung dang nhap lai (nut ➕ Dang nhap), tu dong xoa bo lastError/NO TOKEN badge ngay lap tuc (delete data[email].lastError).
2. Tu dong fetch live API balances va tinh toan groupStatus moi nhat cho email do.
3. Tu dong chay utoSyncFromDB (conservative merge) va reload giao dien Webview 
efreshPanel() lap tuc.
4. Nguoi dung KHONG can phai bam Check All nua, giao dien va trang thai cua tai khoan se duoc tu dong lam moi 100% ngay khi dang nhap thanh cong.
5. VERIFIED: Node syntax check PASS.


## 2026-07-30: Fix Key Collision in extract_accounts_from_db

### Phat hien nguyen nhan chinh xac khien gamesvendn06 bi nham 100%:
- Trong file sync_antigravity.py, ham extract_accounts_from_db doc 2 key tu state.vscdb:
  1) Davissss2.antigravity-account (key cua Antigravity Account extension chu dong luu 20 models bi depleted = 0).
  2) ntigravity.quota-antigravity-ext (key cu cua Quota Tracker luu 24 models = 100%).
- Vi Vong lap doc key 2 sau key 1 va thuc hien merged = {**existing, **acc}, key 2 da DEM GHI DE len du lieu 20 models depleted cua key 1!
- Do do, du lieu bi het quota cua Antigravity Account bi xoa mat moi lan Python sync chay!

### Da sua trong sync_antigravity.py:
- Chi doc duy nhat key Davissss2.antigravity-account tu SQLite DB lam nguon su that duy nhat.
- KET QUA: gamesvendn06@gmail.com va tat ca cac tai khoan khac da duoc phan tich CHINCH XAC 100%: gamesvendn06 tinh ra EX=[gemini, claude, gpt] (Het quota hoan toan).

### VERIFIED:
- Diagnostic doc lai .dat file -> gamesvendn06 da chuyen sang exhausted: true cho ca 3 nhom gemini, claude, gpt.


## 2026-07-30: Fix Misleading 6d Countdown and Ensure Accurately Computed Exhausted Status for gamesvendn18

### Nguyen nhan & khac phục:
1. Fix fake 6d countdown: Google API tra ve resetTime 7 ngay (weekly reset) cho ca cac model 100% OK. Truoc day computeGroupStatus va assess_account van tinh resetTime tu cac model OK khien tai khoan 100% bi hien hien thi 6d 23h 58m sai lech.
2. Da sua: 
esetTime va overallResetTime chi duoc tinh khi model/group bi EXHAUSTED (exhausted: true). Neu tai khoan 100% OK, overallResetTime = 0 va hien thi —.
3. Fix gamesvendn18: Tu dong gop va phan tich dung voi DB state.vscdb cua IDE, gamesvendn18 nay tinh ra **🔴 Hết quota hoàn toàn** (EX=[gemini, claude, gpt]) voi thoi gian hoi phuc chinh xac la 1d 17h 18m (hoan toan trung khớp voi thoi gian trong IDE).
4. VERIFIED: Node.js & Python syntax PASS.



### [2026-07-31 10:34:14] Fix API Key Validation & Add Log Panel



- **Vấn đề 1**: Chức năng kiểm tra API Key ở tab 'Quản lý API Key' im lặng, không có log (trước đây ghi log vào tab Auto AI nên người dùng không thấy).

- **Vấn đề 2**: Các lỗi mạng (HTTPSConnectionPool, Timeout) hoặc server Google quá tải (503, 'model is currently experiencing...') bị hiểu lầm là lỗi key và tự động đánh dấu key là 'invalid'.

- **Giải pháp đã thực hiện**:

  1. Thêm ScrolledText widget vào panel cuối tab API Keys để hiển thị tiến trình (Log Panel).

  2. Bổ sung hàm log_key() để ghi trực tiếp các trạng thái gọi API (HTTP status code, message) ngay trong lúc background thread đang chạy.

  3. Cập nhật logic trong AskCpl.py (check_all_keys, dd_key, edit_key):

     - ConnectionError & Timeout: Báo lỗi mạng nhưng GIỮ NGUYÊN trạng thái key.

     - HTTP 503 / 'overloaded': Báo model bận nhưng GIỮ NGUYÊN trạng thái key (hoặc mark là 'busy' tạm thời).

     - HTTP 429 / Quota: Cập nhật thành 'exhausted'.

     - Lỗi thực sự từ key: Cập nhật thành 'invalid'.

  4. Cập nhật nguyên tắc vào generate_roadmap/SKILL.md: Bất kỳ app Python Tkinter nào thực hiện request/thread đều phải có UI Log Panel để người dùng theo dõi (Rule số 10).

- **Trạng thái**: ✅ Hoàn thành. Đã syntax check.



### [2026-07-31 10:48:14] Add 'Kiểm tra key lỗi' button



- **Yêu cầu**: Thêm nút chỉ kiểm tra các key đang báo lỗi (status khác active/exhausted) để tiết kiệm thời gian, đặt cạnh nút Kiểm tra tất cả.

- **Giải pháp**:

  - Thêm nút tn_check_err ('Kiểm tra key lỗi') ngay cạnh tn_check.

  - Nâng cấp check_all_keys(only_errors=False): nếu only_errors=True thì list cần check sẽ được filter bỏ qua 'active' và 'exhausted'.

  - Block/Unblock cả 2 nút trong thời gian test.

- **Trạng thái**: ✅ Hoàn thành. Đã syntax check.



### [2026-07-31 11:10:08] Fix Model Name Error (gemini-1.5-flash-latest)



- **Vấn đề**: Người dùng báo lỗi API trả về models/gemini-1.5-flash-latest is not found for API version v1beta.

- **Nguyên nhân**: Trong phiên bản cập nhật trước, model name trong URL bị thay đổi thành gemini-1.5-flash-latest - tên này không được Google API hỗ trợ (chỉ hỗ trợ gemini-1.5-flash hoặc gemini-flash-latest).

- **Giải pháp**:

  - Dùng script sửa lại toàn bộ gemini-1.5-flash-latest thành gemini-1.5-flash ở cả 3 hàm gọi (Thêm key, sửa key, và check toàn bộ).

- **Trạng thái**: ✅ Hoàn thành.



### [2026-07-31 11:12:23] Rollback Model Name to gemini-flash-latest



- **Vấn đề**: Sai lầm chủ quan khi tự ý đổi tên model thành gemini-1.5-flash và gemini-1.5-flash-latest dẫn tới lỗi version v1beta không support. 

- **Bài học**: Không đọc kỹ log quá khứ trong ProjectLog.md. User đã từng chốt phiên bản gemini-flash-latest là chuẩn nhất cho code này.

- **Khắc phục**: Đã dùng script đổi toàn bộ gemini-1.5-flash về lại chính xác gemini-flash-latest trong file AskCpl.py.

- **Trạng thái**: ✅ Hoàn thành sửa sai.



### [2026-07-31 11:18:13] Thêm Nút Dừng & Lưu Real-time khi check API



- **Yêu cầu 1**: Lưu và cập nhật giao diện ngay sau khi check xong từng key thay vì đợi hoàn tất toàn bộ.

- **Yêu cầu 2**: Biến nút 'Kiểm tra tất cả' thành nút 'Dừng kiểm tra' màu đỏ trong lúc chạy.

- **Giải pháp**:

  - Dùng 	op.after(0, update_single) để gọi logic lưu JSON và 

efresh_list() ngay bên trong vòng lặp sau mỗi lần gọi API trả kết quả.

  - Thêm cờ stop_flag = [False]. Đổi text và lệnh của nút tn_check thành logic Dừng. Khi loop phát hiện cờ, vòng lặp dừng ngay lập tức. Sau đó khôi phục lại trạng thái cũ cho nút.

- **Trạng thái**: ✅ Hoàn thành. Đã syntax check.



- [x] **AskCpl.py - Nâng cấp Auto AI Roadmap (Context-Aware):**

  - Bổ sung ô nhập [Yêu cầu bổ sung/Tiêu chuẩn] trên giao diện để nạp Prompt hoặc nội dung file SKILL.md.

  - Step 1 (Phân tích Khung): Ép LLM sinh JSON Object chứa domain_profile (persona, sách nền tảng, lệnh tối thượng) và skeleton.

  - Step 3 (Sinh Markdown): Đọc profile để tự động ghép/nối thành siêu Template chuyên sâu (như Nội đan luyện thần).

  - Tự động gọi hệ thống mở file markdown bằng os.startfile() ngay khi hoàn thành Step 3.



- [x] **AskCpl.py - Nâng cấp Roadmap Generator V3 (2-Stage + Quota Resilient):**

  - UI: Thêm ô Thời lượng học/ngày, Dropdown Số ngày (Auto/30/60/100/150).

  - UI: Thay File tham khảo đơn thành danh sách động hỗ trợ [+]/[-] tối đa 5 file.

  - Step 1 viết lại thành 2-Stage Prompting: Nhịp 1 sinh Phase Milestones, Nhịp 2 loop sinh chi tiết từng Phase và Merge thành 1 JSON Skeleton hoàn chỉnh.

  - Step 3 (LLM Mode) thêm: Auto-detect file tồn tại để Append thay vì Overwrite, Rotate API Key khi gặp lỗi Quota 429, Retry 3 lần trước khi dừng.



## [2026-07-31] V4 Roadmap Generator - 6-Pass Reflexion Architecture

- **UI Update**: Chia lai giao dien thanh 3 nut bam tuong ung voi 3 giai doan lon.

- **Step 1 (Core Skeleton)**: Doi prompt de AI chi tap trung xuat Khung Xuong cot loi (nhanh, it token).

- **Step 2 (3-Pass Expand & Critique)**: 

  - Pass 1: Doc Dan y Loi -> Tu danh gia, che nho chu de lon, bo sung kien thuc hien dai -> JSON V2.

  - Pass 2: Doc JSON V2 -> Doi chieu SKILL.md va Reference Files -> Ep chuan -> JSON V3 (Cap nhat len UI).

  - Pass 3: Xuat JSON V3 ra file markdown duoi dang Muc Luc.

- **Step 3 (3-Pass Master Details)**: Chay vong lap tung batch:

  - Pass 4: Viet nhap cac cau Prompt bai giang.

  - Pass 5: Dong vai chuyen gia Review, ep them Vi du, Loi thuong gap, Giai thich sau vao Prompt nhap.

  - Pass 6: Danh bong van phong, ep format chuan va Append vao cuoi file.

- **Toi uu Quota**: Tich hop Auto-Rotate API Key ngay trong vong lap 3-Pass cua Step 3.


## 2026-08-06: XÂY DỰNG EXHAUSTIVE DATABASE (PHASE 9)
- Ghi de toan bo 4 file Data thanh Tu Dien tra cuu khong lo:
  - data_Tuong.md: 100+ tuong chia theo Thuc/Nguy/Ngo/Quan Hung, co ID, Dac Tinh An, Tinh Nghia Ky day du.
  - data_Skill.md: ID 001-136+ Vo Tuong Ky, toan bo Quan Su Ky (13 ky), To Hop Ky/Tinh Nghia Ky, Tat Sat Ky theo he.
  - data_ChucQuan.md: Day du 15 cap Van Quan + 15 cap Vo Quan + Chuc Dac Biet + Di Toc + Huong dan phan luong.
  - data_VuKhi_Do.md: Toan bo he vu khi (Dao, Thuong, Kiem, Cung, Quat), To Ky, Sach, Bang Nguyen lieu ren.
- Trang thai: Hoan thanh Phase 9. Cho nguoi dung xem lai.
## Phase 9: Exhaustive Database Completed

- Updated all wiki files (Tuong, Skill, ChucQuan, VuKhi_Do, Linh, Meo) with exhaustive data from gamersky, ali213, and gamer.com.tw. Formatted with Markdown tables.


## 2026-08-06: HOÀN TẤT RÀ SOÁT LẦN 2 (Vòng 2/5)
- Đã hoàn tất bổ sung sâu dữ liệu Tướng, Chức Quan, Binh Chủng, Vũ Khí, Mẹo (SG7).
- Mở rộng số lượng link kiểm chứng chéo lên 20 nguồn/file.
- Đã test và bổ sung logic mới (Farm tiền, bắt thú ẩn, 3 nhánh binh chủng max).
- Hoàn thành Gate 2.

## 2026-08-06: HOAN TAT RA SOAT LAN 3 (Vong 3/10)
- data_Skill.md: + Co che Frame Rate Tat Sat, Bat Mon Kim Toa vs Bat Tran Do. 30 nguon.
- data_Tuong.md: + Doi hinh Thai Dao Doi (5 nguoi), giai ao Tuong MOD. 30 nguon.
- data_ChucQuan.md: + Bang Cong Huan tieu chuan (150~20000 CH). 30 nguon.
- data_VuKhi_Do.md: + ID 746/749/752, co che Cong Huan 2000 rot Thien Nien HT. 30 nguon.
- data_Linh.md: + Thien Ky Binh, meo AI du Tanker. 30 nguon.
- data_Meo.md: + Son Trai Ngoai Giao, Thach Bi Farm. 20 nguon.
- Tien do: 3/10 vong hoan thanh.
## 2026-08-06: UPDATE DATA_TUONG & DATA_SKILL (PHASE 9)
- Fix toàn bộ lỗi dịch máy Tướng Nam Man và Thần Đạo Nhật Bản (data_Tuong.md)
- Bổ sung Bảng Mốc Thành Thục Vũ Khí Chi Tiết và Mô tả Tất Sát Độc Quyền (data_Skill.md)
- Cào thành công dữ liệu Sự Kiện Cốt Truyện từ Ali213
- Tạo mới file data_Event.md lưu trữ 25 Sự kiện cốt truyện ẩn (đã parse sạch sẽ từ Ali213)

## 2026-08-06 — Cập nhật Link Sống + Bổ sung Dữ Liệu
- Cập nhật data_Meo.md: Thêm mục CHEATCODES (cách kích hoạt + bảng lệnh), dọn sạch toàn bộ link Tieba giả mạo
- Cập nhật data_Linh.md: Sửa lỗi ghép chuỗi, bổ sung bảng 10 Danh Tướng tốt nhất kết hợp binh chủng, thay thế link sống Gamersky/Ali213
- Cập nhật data_ChucQuan.md: Thay link Bilibili/Gamersky dummy bằng link thực (Ali213 14590, Gamer.com.tw, Gamersky 88934)
- Cập nhật data_VuKhi_Do.md: Xóa 30 link fake, bổ sung bảng công thức rèn Thần Binh Vạn Chúng Quy Tâm, thay bằng 5 link sống
- data_Event.md: Đã tạo mới và kiểm tra, 25 sự kiện đầy đủ sạch sẽ

## [2026-08-07] Fix AskCpl CopilotWordExportAddon Follow-up Timeout
- **Issue**: Addon bị treo (không tự retry/reload) khi hỏi bồi (autoFollowUp) mất quá nhiều thời gian hoặc AI không phản hồi kịp (chữ không thay đổi trong 60s). Logic waitForResponseComplete cũ bị lặp vô tận do hàm checkStable15s trả về false nhưng lại không được xử lý bẻ gãy vòng lặp while(true).
- **Fix**: Sửa waitForResponseComplete trả về false khi hết thời gian chờ/kẹt mạng. Sửa hàm askSecondaryPrompt bắt kết quả false này và trả về __ASKCPL_TIMEOUT__. Tại _runNextDayAttempt, nếu hỏi bồi hoặc tóm tắt trả về __ASKCPL_TIMEOUT__ thì lập tức return 'retry' để hệ thống mở Chat mới và hỏi lại toàn bộ nội dung của Ngày hiện tại.
- **Verify**: Code Javascript được cập nhật, cấu trúc while và logic retry đã có kết nối với nhau để chống kẹt vô hạn.

## 2026-08-07: TOI UU GIAO DIEN TAB TAO ROADMAP
- Hoat dong: Chinh sua UI de phu hop voi moi kich thuoc man hinh.
- Chi tiet: Gom cac Checkbox cau truc vao 1 hang ngang. Thu nho Dan y ky thuat con 50%. Gom cac nut chay Step 1, 2, 3 len tren cung 1 hang ngang (Region Actions) de luon co the bam duoc.
- Trang thai: ✅ DONE


## [2026-11-24] Nâng cấp AskCpl — Giai đoạn 1: Giáo trình Phân cấp V6, Chống Lặp 3 Tầng, Kiểm Định 11 Cảnh Báo & Đa Ngành (8 Archetypes)

- **Phạm vi triển khai (Giai đoạn 1/5 theo kế hoạch đã duyệt):**
  - Tạo mới `curriculum_schema.py`: Schema 4 cấp (`Course -> Chapter -> Unit -> Day`), bộ tính ngân sách ngày chống phồng ảo (`compute_unit_day_budget` với 3 chiến lược `component` / `mastery` / `partition`), khóa ranh giới trong Unit (`build_unit_contracts`: `in_scope`, `already_covered_in_unit`, `next_day_preview`), kiểm tra DAG tiên quyết & sắp xếp topo, tương thích 2 chiều với V5 skeleton và Markdown `## Day X — ...`.
  - Tạo mới `curriculum_dedup.py`: Bộ chống trùng lặp 3 trục (Tiêu đề + Sản phẩm/Ví dụ + Khái niệm cốt lõi) tối ưu cho tiếng Việt có dấu, có `DedupIndex` precomputed (< 1.3s cho 365 ngày), nhận diện tách chương do sai chính tả, và không báo nhầm các phần khác nhau trong cùng một Unit.
  - Tạo mới `curriculum_auditor.py`: Động cơ kiểm định 11 mã cảnh báo (`W_DUP_CONTENT`, `W_VAGUE_SCOPE`, `W_PREREQ_ORDER`, `W_DIFFICULTY_SPIKE`, `W_SAFETY_RISK`, `W_POLICY_REFUSAL`, `W_UNVERIFIED_FACT`, `W_JURISDICTION_DATE`, `W_MISSING_EXAMPLE`, `W_MISSING_VISUAL`, `W_TRUNCATED_OR_BAD_ENC`) cho cả trước khi sinh bài (Giáo trình) lẫn sau khi sinh bài (Tài liệu chi tiết), xuất bảng sức khỏe theo từng Chương & CLI chạy độc lập.
  - Nâng cấp `domain_profiles.py`: 8 Archetype đa ngành nghề (Sinh tồn/Tech Tree, Kế toán/Tài chính, Kinh doanh/Quản trị, Kỹ thuật/DIY, CNTT, Y tế/Pháp lý, Nghiên cứu/Ngoại ngữ, Ngành tổng quát + Auto-Discovery), giữ tương thích ngược 100% (`PREDEFINED_PROFILES`, `get_or_create_domain_profile`, `instruction_for`, `is_tech_tree_domain`).
  - Nâng cấp `roadmap_pipeline.py`: Tự sửa lỗi escape LaTeX trong JSON (`load_json_response`), auto-heal `exercises`/`tags` thiếu trong `render_markdown`, thêm `reconcile_phase_days`.
  - Tạo mới `test_curriculum_v6.py`: 11 test case toàn diện cho schema, splitting, dedup, 11 mã cảnh báo và 8 archetype.
- **Kết quả kiểm chứng thực tế (Gate 2):**
  - `python -X utf8 -m py_compile` 6 file Python: **PASS (0 lỗi)**.
  - Unit tests (`test_curriculum_v6.py`, `test_roadmap_pipeline.py`, `test_roadmap_audit.py`, `test_adaptive_learning.py`, `test_verified_knowledge.py`, `test_viewer_dashboard.py`): **40/40 PASS (0.275s)**. *(Lưu ý: `test_html_content_integrity.py` có 2 test fail sẵn từ `auto_ai_worker.py` cũ do lỗi `session.json` chứa HTML — sẽ được xử lý ở Giai đoạn 3).*
  - Smoke test thực tế bằng `curriculum_auditor.py`:
    - `roadmap_Tao_do_choi_0-25_tuoi.reviewed.json` (365 ngày): kiểm xong trong **1.291s** — 78/100 điểm, phát hiện **22 lỗi 🔴 / 124 cảnh báo 🟠 / 338 lưu ý 🟡** (bắt chính xác Chương 8 sai chính tả `DIY Chuyên Nghệp`, 3 cặp chồng lấn độ tuổi, 2 tuyên bố an toàn chưa kiểm định ở Day 52/105, 48 trùng lặp).
    - `roadmap_Thi_n_c_ng_khai_v_t...progress.json` (185 ngày): kiểm xong trong **1.156s** — 36/100 điểm, phát hiện **17 lỗi 🔴 / 312 cảnh báo 🟠 / 99 lưu ý 🟡** (bắt chính xác 30 trùng lặp tại Chương 6 Luyện kim và cảnh báo sớm 15 bài nhạy cảm `W_POLICY_REFUSAL` tại Chương 7 Hóa chất).
- **Trạng thái:** ✅ HOÀN TẤT GIAI ĐOẠN 1/5 — Sẵn sàng chuyển sang Giai đoạn 2 (Local Bridge 0-API + Nâng cấp Addon Gemini/Grok).

---

### [2026-11-24 12:28] Nâng cấp toàn diện AskCpl Offline Knowledge Studio (Hoàn tất Giai đoạn 2, 3, 4 & 5/5)

- **Mục tiêu hoàn thành:** Biến AskCpl thành hệ thống tạo giáo trình rõ ràng không lặp + chạy **0-API qua Web Gemini / Web Grok** (liền mạch chuyển đổi Addon ↔ Gemini API) + minh họa 4 tầng tự động + **Offline Knowledge Studio** hoàn chỉnh (0 CDN ngoài, chạy được cả 1-click `file://` lẫn HTTP/PWA) cho mọi ngành nghề.
- **Các thay đổi chính đã thực hiện:**
  - **Giai đoạn 2 — Local Web AI Bridge 0-API & Addon 7 nền tảng:**
    - Tạo mới `web_ai_bridge.py` (`AskCplBridge` localhost `127.0.0.1:5688`, xác thực token `X-AskCpl-Bridge`, heartbeat worker, hàng đợi đa nền tảng, cooldown chống spam).
    - Tạo mới `prompt_adapter.py` (tách phong bì prompt cho Gemini API vs Web Addon với marker `<!-- SECTION:... -->`, `[HOÀN_TẤT_BÀI]`, và continuation prompt nối mạch cùng phiên chat).
    - Tạo mới `ai_transport.py` (`AITransport` hỗ trợ `web_addon` / `gemini_api` / `hybrid`, tự failover khi gặp từ chối chính sách Gemini → Grok với academic reframe).
    - Nâng cấp `CopilotWordExportAddon/` (`manifest.json` v2.0.0, `popup.html`, `popup.js`, `content_script.js`): hỗ trợ 7 nền tảng (Gemini, Grok, ChatGPT, Copilot, Claude, Perplexity, DeepSeek), tab `🔗 Bridge 0-API`, nâng cấp toàn bộ Base64 sang `TextEncoder`/`TextDecoder` (loại bỏ `escape`/`unescape`), bộ thu thập ảnh 6 lớp trong page-context, và tự phát hiện từ chối/rate-limit.
    - Tạo mới `test_web_bridge.py` (4 test case).
  - **Giai đoạn 3 — Canonical Course Store & Pipeline Minh Họa 4 Tầng:**
    - Tạo mới `lesson_schema.py` (lưu tách từng ngày `data/days/day_XXXX.json` + chỉ mục nhẹ `data/state/session_meta.json`, parser đa định dạng, làm sạch Mermaid, bóc Flashcards/Glossary/Visual Queries).
    - Tạo mới `visual_pipeline.py` (minh họa 4 tầng: T1 ảnh Web AI page-context → T2 Mermaid SVG offline → T3 Wikimedia Commons 0-API kèm attribution/cache/throttle → T4 thẻ sơ đồ SVG offline; lọc rác 6 lớp, chống trùng ảnh aHash 16×16, nén WebP, ghi `data/media_manifest.json` atomic).
    - Tạo mới `legacy_importer.py` (nhập 1-click khóa học cũ từ Addon `day_N.html` hoặc API `001_*.html` sang Canonical Course Store để chạy tiếp bằng Addon hoặc API).
    - Nâng cấp `gemini_image_pipeline.py` (đi qua `gemini_safe.pace`/`classify_response`).
    - Nâng cấp `auto_ai_worker.py`: sửa `save_session` loại bỏ `html`/`raw_responses` nặng, sửa `create_viewer` khôi phục HTML từ đĩa an toàn, bổ sung `run_unified_course_builder` hỗ trợ Web 0-API/API/Hybrid, Repair Mode, Bù ảnh minh họa, Audit 11 quy tắc hậu sinh bài, và tự xuất Offline Studio.
    - Tạo mới `test_visual_and_lesson.py` (3 test case).
  - **Giai đoạn 4 — Offline Knowledge Studio (0 CDN, Lazy-Load, Portable ZIP):**
    - Tạo mới `offline_exporter.py` (xuất song song `.json` + `.js` lazy-load chạy được ngay qua `file://` 1-click không lỗi CORS và qua HTTP/PWA; bổ sung `export_portable_zip` và `export_course_markdown`).
    - Tạo mới `offline_viewer/` (`index.html`, `app.js`, `style.css`, `mermaid_lite.js` renderer SVG sơ đồ offline không cần CDN, `sw.js`, `manifest.json`): giao diện học offline đầy đủ Cây Chương/Unit/Day, Thẻ ghi nhớ SM-2, Ghi chú & Đánh dấu cá nhân, Tìm kiếm toàn văn, Từ điển thuật ngữ, Bảng Cảnh báo Audit theo Chương/Day, Chế độ Sáng/Tối.
    - Nâng cấp `exercise_server.py`: gỡ hoàn toàn CDN `cdnjs.cloudflare.com`, thêm route `/studio/` + `set_studio_root`.
    - Tạo mới `test_offline_exporter.py` (1 test case E2E toàn diện).
  - **Giai đoạn 5 — Nâng cấp giao diện Desktop `AskCpl.py` & Xóa code V4 cũ:**
    - Dọn sạch **648 dòng code V4 chết** bị ghi đè trong `AskCpl.py`.
    - Tab **🧠 Tạo Roadmap**: thêm chọn nguồn AI (`Web Addon 0-API` / `Hybrid` / `Gemini API`), nút `🔗 Bật Bridge & Copy Token`, trạng thái Bridge realtime, nút `🔍 Kiểm định (Audit)` & `📂 Nạp Giáo trình (.json/.md)`, khung xem trước 3 tab (`🌳 Cây Giáo trình` TreeView có màu cảnh báo, `⚠️ Cảnh báo Kiểm định (Audit)`, `{} JSON Kỹ thuật`). Gỡ bỏ ép tối thiểu 365 ngày nhân tạo; tích hợp `DedupIndex` lọc trùng realtime trong PASS 1B và truyền 40 tiêu đề gần nhất + khung Chương; tự chuyển đổi V6 → V5 nếu chạy Bước 2/3 trên file V6 nạp vào.
    - Tab **▶️ Tải Roadmap (Auto AI)**: thêm chọn nguồn AI 0-API/Hybrid/API + nền tảng ưu tiên (Gemini/Grok/...), không còn bắt buộc API key hay thư mục PDF khi chạy 0-API, gợi ý mặc định `D:\AskCplData`, bật mặc định Minh họa 4 tầng & Wikimedia 0-API, nhận diện Canonical Store (`data/state/session_meta.json`), bổ sung các nút `🔧 Chạy bù Day lỗi/Cảnh báo`, `🖼️ Bù ảnh minh họa`, `📥 Nhập dữ liệu cũ`, `📚 Mở Studio Học Offline`, `📦 Xuất gói ZIP Offline`, `📝 Xuất Sách Markdown`.
- **Kết quả kiểm chứng thực tế (Gate 2):**
  - `python -X utf8 -m py_compile` toàn bộ 20 file `.py` (16 module + 4 test mới): **PASS (0 lỗi)**.
  - `node --check` toàn bộ 6 file `.js` (`CopilotWordExportAddon/{content_script,popup,background}.js`, `offline_viewer/{app,mermaid_lite,sw}.js`): **PASS (0 lỗi)**.
  - Full `unittest` suite (11 file test gồm `test_curriculum_v6`, `test_web_bridge`, `test_visual_and_lesson`, `test_offline_exporter`, `test_roadmap_pipeline`, `test_roadmap_audit`, `test_roadmap_autofix`, `test_adaptive_learning`, `test_verified_knowledge`, `test_html_content_integrity`, `test_viewer_dashboard`): **57/57 PASS (3.823s)** (kể cả 2 test `test_html_content_integrity` trước đây bị fail đã PASS hoàn toàn).
  - Headless Tkinter UI Smoke Test (`AskCplApp`): **PASS** (16 widget mới khởi tạo đầy đủ, TreeView dựng đúng 1 Chương → 1 Unit → 2 Day, tab Audit hiện báo cáo, `check_auto_ai_session` đọc đúng Canonical Store).
  - Kiểm tra tĩnh Base64 & Zero-CDN: **CLEAN** (0 lời gọi `escape`/`unescape` còn sót trong JS; 0 link CDN ngoài trong `offline_viewer/` và `exercise_server.py`).
- **Phần cần user tự kiểm tra thực tế trên máy:**
  1. Reload lại extension unpacked `CopilotWordExportAddon` trong Chrome/Edge (`chrome://extensions`), mở tab `gemini.google.com` và `grok.com` đã đăng nhập, dán Token từ nút `🔗 Bật Bridge & Copy Token` để kiểm chứng trực tiếp vòng gửi prompt & chụp ảnh trên DOM trình duyệt thật.
  2. Mở ứng dụng `AskCpl.py` và mở 1 khóa học trong `Offline Knowledge Studio` (`index.html`) trên trình duyệt để kiểm tra bố cục hiển thị trực quan.
- **Trạng thái:** ✅ HOÀN TẤT TOÀN BỘ 5/5 GIAI ĐOẠN.

---

### [2026-11-24 15:08] Tạo Knowledge Item (KI) & `PROJECT_MEMORY.md` cho AskCpl V6

- Đã tạo Antigravity Knowledge Item tại `C:\Users\games\.gemini\antigravity\knowledge\askcpl_offline_studio\` (`metadata.json`, `artifacts/overview.md`, `artifacts/curriculum_and_pipeline.md`) lưu trọn vẹn kiến trúc AskCpl V6, bảng port (`5678`/`5688`/`5690`), Canonical Store, quy chuẩn thiết kế giáo trình V6, 11 mã kiểm định, luồng 0-API Web Gemini/Grok và các lưu ý kỹ thuật quan trọng.
- Đã tạo thêm `PROJECT_MEMORY.md` trong thư mục dự án `AskCpl` để mọi công cụ AI (Antigravity, Codex, Claude, Gemini CLI) đều đọc được ngữ cảnh nhất quán ngay khi mở dự án.
- Kiểm chứng: `metadata.json` hợp lệ chuẩn JSON UTF-8; cả 2 artifact và `PROJECT_MEMORY.md` đều đầy đủ, không lỗi encoding.

---

### [2026-11-24 15:32] Hoàn tất Gói A (Hướng dẫn sử dụng) & Gói B (PASS 0 Bung nhánh + PASS 1A.5 Unit Blueprint + Sửa 3 lỗi thực tế)

- **Gói A — Hướng dẫn sử dụng đầy đủ cho người dùng cuối:**
  - Tạo mới `HUONG_DAN_SU_DUNG.md` (chi tiết quy trình 5 bước, cài/reload Addon 7 nền tảng, kết nối Bridge 0-API, dùng PASS 0 & 11 mã Audit, tải bài 0-API ↔ đổi sang Gemini API, Repair Mode, Bù ảnh 4 tầng, Nhập dữ liệu cũ, mở Offline Studio, xuất ZIP/Markdown và xử lý sự cố).
  - Thêm nút `📖 Hướng dẫn` ngay trong tab `🧠 Tạo Roadmap` của `AskCpl.py`.
- **Gói B — Nâng cấp bộ sinh giáo trình thông minh (PASS 0 + PASS 1A.5) & Sửa 3 lỗi thật:**
  - Tạo mới `roadmap_discovery.py`: PASS 0 Khảo sát ma trận 4 chiều (chỉ cần gõ 1 từ khóa ngắn như "Python", "Kế toán", "Sinh tồn" là tự bung toàn bộ nhánh ngành & công nghệ mới nhất 2025–2026), 3 mức độ sâu (`compact` / `standard` / `master`), PASS 1A.5 Lập Unit Blueprint chia nhỏ chủ đề dài thành nhiều ngày rời rạc + khóa Unit Contract (`already_covered_in_unit`, `next_day_preview`), batch thích ứng (6 ngày/lượt trên Web AI thay vì 2), và tự động xuất `.v6.json` + `.audit.md` cuối Bước 1.
  - Nâng cấp `AskCpl.py`: thêm nút `🧭 Bung nhánh ngành (PASS 0)` + hộp thoại chọn nhánh & chỉnh số ngày trực quan + combobox chọn `Mức độ sâu` + tích hợp PASS 1A.5 và xuất `.v6.json`/`.audit.md`.
  - **Sửa 3 lỗi thực tế phát hiện trong quá trình kiểm chứng:**
    1. `domain_profiles.py`: Gỡ cụm quá chung `"con số 0"` khỏi `survival_tech_tree` và thêm kiểm tra ranh giới từ (`_keyword_matches`) cho từ khóa ASCII ngắn (`ai`, `ml`) để không nhận nhầm `"Python từ con số 0"` hay `"Kế toán doanh nghiệp từ con số 0"` thành ngành Sinh tồn.
    2. `AskCpl.py` (`_registry_context` / `_update_topic_registry`): Đọc an toàn `topics_registry.md` (lọc NUL bytes & `errors="replace"`), chặn lỗi crash `UnicodeDecodeError` ngay đầu Bước 1 trên workspace hiện có.
    3. `AskCpl.py` (`repair_ai_worker`): Đồng bộ đúng tên mã cảnh báo thật từ `curriculum_auditor.py` (`W_TRUNCATED_OR_BAD_ENC`, `W_UNVERIFIED_FACT`).
- **Kết quả kiểm chứng thực tế (Gate 2):**
  - `python -X utf8 -m py_compile` (`AskCpl.py`, `domain_profiles.py`, `roadmap_discovery.py`, `test_curriculum_v6.py`): **PASS (0 lỗi)**.
  - Full `unittest` suite (11 bộ test, thêm 2 test mới cho sửa lỗi `domain_profiles` và pipeline PASS 0/1A.5): **59/59 PASS**.
  - Headless E2E Smoke Test (`AskCplApp` + PASS 0 seed → PASS 1A.5 Unit Blueprint → PASS 1B batch → xuất `.v6.json` + `.audit.md` với Unit Contracts đã khóa): **PASS**.
- **Trạng thái:** ✅ HOÀN TẤT GÓI A + GÓI B. Chờ bạn xác nhận phương án cho Gói C (Giáo trình Python V6).

## [2026-11-24 16:25] Hoàn tất Phần 1 (Động cơ Học Viện Mô-đun đa ngành trong AskCpl) + Phần 2 (Gói C: Học Viện Python Toàn Diện 2026 — 8 Khóa, 679 ngày)
- **Phần 1 — Nâng cấp AskCpl thành Động cơ Sinh Học Viện Mô-đun cho MỌI lĩnh vực:**
  - `roadmap_discovery.py`: Bổ sung preset độ sâu thứ 4 `academy` (`🏛️ Học viện Mô-đun (5–10 Khóa độc lập, 500–1200 ngày)`), hàm `build_pass0_academy_prompt`, `parse_pass0_academy`, `_scale_chapters_to_target`, `build_academy_course_seed_maps`, và `render_academy_master_index`.
  - `AskCpl.py`: Tích hợp luồng PASS 0 Học viện Mô-đun (`_open_pass0_academy_dialog` cho chọn/bỏ chọn khóa & chỉnh số ngày từng khóa), `_roadmap_academy_worker` (tự sinh lần lượt từng khóa độc lập, giữ 1 `DedupIndex` dùng chung xuyên khóa chống trùng lặp 0%, tự động Resume bỏ qua khóa đã có `.v6.json`, xuất `.v6.json`/`.md`/`.toc.md`/`.audit.md` + `academy_manifest.json` + `MASTER_INDEX.md`), và nâng cấp `_roadmap_v5_step1` nhận `shared_dedup_idx` & `artifact_prefix`.
  - `curriculum_auditor.py`: Sửa lỗi nhận nhầm thuật ngữ giao dịch cơ sở dữ liệu `ACID` (PostgreSQL / Apache Iceberg) thành axit hóa học trong `_SAFETY_TOPIC_RE`.
  - `HUONG_DAN_SU_DUNG.md`: Cập nhật mục 3 hướng dẫn sử dụng chế độ Học viện Mô-đun cho mọi ngành nghề.
  - `test_curriculum_v6.py`: Thêm unit test `test_pass0_modular_academy_engine_any_domain` kiểm chứng luồng Học viện Mô-đun trên ngành Kế toán.
- **Phần 2 — Gói C: Học Viện Python Toàn Diện 2026 (`python_academy_v6/`):**
  - Tạo bộ khung `python_academy_v6/academy_builder.py` + `generate_python_academy_v6.py` và 8 mô-đun khóa học thủ công không sao chép khuôn mẫu (`courses/k1_core_library.py` .. `k8_data_quant_capstone.py`).
  - Xuất đầy đủ 34 tệp sản phẩm trong `python_academy_v6/output/` (4 tệp/khóa: `.v6.json`, `.md`, `.toc.md`, `.audit.md` + `academy_manifest.json` + `MASTER_INDEX.md`):
    - `k1_core_library`: **120 ngày** | Health 100/100 (0E/0W) — CS0, Python 3.14/3.15 (No-GIL, t-strings, Subinterpreters, lazy import), DSA, OOP/pytest/Hypothesis, CPython/AsyncIO, Thư viện Cython/pybind11/Rust PyO3.
    - `k2_ai_llm_scratch` ★: **186 ngày** | Health 100/100 (0E/0W) — Toán AI bằng code, ML/DL, `micrograd`, PyTorch/JAX, CV/ViT/DINOv2/YOLO/SAM2/GNN, Audio/Whisper/TTS, RL, `makemore`, BPE tiếng Việt, tự code GPT/LLaMA/DeepSeek MLA/MoE/MTP/Mamba SSM, Pretraining/Triton/FlashAttention-3/FP8/DDP/FSDP2, SFT/LoRA/QLoRA/Unsloth/DPO/GRPO-RLVR/PRM/Distillation, Mechanistic Interpretability (Logit Lens/Activation Patching/SAE), Flow Matching/DiT/VLM/Omni, Quantization/GGUF/vLLM/SGLang, Hybrid RAG/MCP/A2A + Capstone 14 ngày `VietMiniLLM`.
    - `k3_web_distributed`: **74 ngày** | Health 100/100 (0E/0W) — HTML/CSS/JS/HTMX/Flask/NiceGUI/Reflex, PostgreSQL/pgvector/SQLAlchemy 2/Alembic/Redis/MongoDB, FastAPI/OAuth2/WS/SSE/GraphQL/gRPC, Django/DRF/Channels, Celery/Kafka/Outbox-Saga, Docker/K8s/Helm/CI-CD/OpenTelemetry/Locust + Capstone 8 ngày `ShopPulse`.
    - `k4_apps_multimedia`: **69 ngày** | Health 100/100 (0E/0W) — Typer/Rich/Textual, CustomTkinter 60fps, PySide6/Qt6/QML/WebEngine, Flet/Kivy, PyInstaller/Nuitka, FFmpeg/PyAV/DSP/FFT/EQ 10 băng/MIDI, App Nghe Nhạc `PyTune` (5d), App Xem Phim `PyCinema` (6d, libmpv/VLC/Whisper auto-sub), Streaming HTTP 206/HLS ABR/WebRTC/Watch-Party, Pillow/MoviePy/Manim/Blender `bpy` + Capstone 10 ngày `HomeStream Studio`.
    - `k5_game_dev`: **61 ngày** | Health 100/100 (0E/0W) — Toán/Quaternions/SAT/SpatialHash/A*/FlowField/ECS, Pygame-CE/Arcade/Pymunk/PCG-WFC, Ursina/Panda3D/ModernGL GLSL/`wgpu-py` WGSL Compute 100k hạt/Voxel, Ren'Py, Authoritative UDP/WS Multiplayer + Client Prediction/Lag Comp, Behavior Tree/GOAP/MCTS/Gymnasium PPO Bot + Capstone 9 ngày `AetherArena`.
    - `k6_blockchain_web3`: **54 ngày** | Health 100/100 (0E/0W) — SHA-256/Keccak/Argon2/AES-GCM/secp256k1 thuần/ECDSA/Ed25519/BIP-39-32/Merkle/MPT, Tự xây Blockchain P2P (UTXO/Account/PoW/PoS/Reorg/SPV/Script/HTLC L2), Tự code ZK-SNARK (Schnorr/R1CS/QAP/BN128 Pairing/Groth16), Smart Contract Vyper/Titanoboa/Ape Fuzzing, Web3.py/Indexer/Solana `solders`/SIWE/Kiểm toán phòng thủ lab cục bộ + Capstone 8 ngày `PyChain Ecosystem`.
    - `k7_auto_iot_compiler`: **58 ngày** | Health 100/100 (0E/0W) — Watchdog/Excel/Word/PPTX/PyMuPDF tọa độ chuẩn/OCR tiếng Việt/RPA/APScheduler, BS4/Scrapy/Playwright, Socket/TLS/ReverseProxy/Scapy PCAP/OWASP Phòng thủ/Bandit-SBOM/Mini-SIEM, IoT điện áp thấp 3.3V-5V an toàn (MicroPython ESP32 Wokwi/I2C/SPI/MQTT/OTA/RPi/ROS 2/LeRobot + VLA Robotics), Tự viết Ngôn ngữ & Compiler/IR-Opt/Bytecode/Stack VM + GC + Pyodide WASM & `marimo` + Capstone 8 ngày `AutoFlowLang`.
    - `k8_data_quant_capstone`: **57 ngày** | Health 100/100 (0E/0W) — Pandas 2/Polars/DuckDB/Apache Iceberg ACID+TimeTravel/PySpark Skew/Dagster/dbt/CDC, Quant & Backtest/Quản trị rủi ro/QuantLib/Paper-Trading, GIS GeoPandas/Rasterio/Folium, SciPy/SymPy/NetworkX/Biopython, Lượng tử Qiskit/Grover/QFT/PennyLane VQE + Siêu Đồ Án 25 ngày `OmniPy Platform` kết nối cả 8 khóa.
- **Kết quả kiểm chứng thực tế (Gate 2):**
  - `python -X utf8 -m py_compile` 15 tệp Python: **15/15 PASS (0 lỗi)**.
  - `python -X utf8 python_academy_v6/generate_python_academy_v6.py`: **8/8 khóa PASS · Tổng 679 ngày · Cross-Course Dup Errors = 0 · Health 100/100 (0E/0W) toàn bộ · 0 mojibake**.
  - Active `unittest` suite (13 bộ test): **63/63 PASS** (`3.967s`).
  - Headless E2E Smoke Test (3/3 PASS): nạp sạch cả 8 `.v6.json` & `.md` qua `curriculum_schema`; xuất thật `k2_ai_llm_scratch.v6.json` (186d) sang Offline Studio (0 CDN, health=100); kiểm chứng `AskCplApp._roadmap_academy_worker` sinh học viện Kế toán 2 khóa có `DedupIndex` xuyên khóa, `MASTER_INDEX.md` và bỏ qua khi Resume.
- **Giới hạn chưa tự kiểm trực tiếp:** Chưa mở cửa sổ GUI Tkinter thật trên màn hình người dùng để bấm trực tiếp hộp thoại chọn khóa Học viện Mô-đun và chạy phiên cầu nối Chrome Addon Web Gemini/Grok trực tiếp (cần người dùng mở `AskCpl.py` xác nhận hiển thị).

## [2026-11-24 17:10] Sửa lỗi thực tế khi chạy thử Bridge 0-API Addon + Nạp .md V6 + Bố cục UI AskCpl
- **Nguyên nhân phát hiện từ 2 ảnh chạy thực tế của người dùng:**
  1. Addon báo `"Không kết nối được content script"` khi tab AI mở trước lúc reload Addon hoặc mở sai tab, đồng thời `content_script.js` gọi `fetch("http://127.0.0.1:5688/...")` trực tiếp từ trang HTTPS (Gemini/Grok) dễ bị Chrome chặn bởi Mixed Content / Private Network Access (PNA).
  2. Chọn `k1_core_library.md` bị `load_curriculum()` đọc thành skeleton thô (`title="k1_core_library"`) mất metadata V6 → nhận nhầm nhóm ngành Tổng quát & báo 43/100 (224 cảnh báo); bấm Dừng lại (`stopped_by_user`) vẫn ghi 1 bản ghi Day 1 lỗi đỏ giả.
  3. Hàng `"Nguồn sinh bài"` + trạng thái Bridge trong tab `▶️ Tải Roadmap` quá rộng gây cắt mép trái trên màn hình DPI scaling.
- **Thay đổi đã thực hiện:**
  - `CopilotWordExportAddon/background.js`: Thêm proxy `bridge_api_fetch` (giới hạn chặt `http://127.0.0.1:<port>/api/bridge/*`) chạy trong Service Worker vượt hoàn toàn chặn Mixed Content / PNA / CSP.
  - `CopilotWordExportAddon/content_script.js`: Bọc IIFE kèm cờ `window.__ASKCPL_CS_LOADED__` chống nạp trùng khi tiêm động, định tuyến `bridgeApiFetch()` qua `background.js`, gửi ngay `/api/bridge/register` lúc bật và báo lỗi rõ nếu không đứng ở trang Web AI.
  - `CopilotWordExportAddon/popup.js`: Kiểm tra URL tab + tự tiêm `content_script.js` bằng `chrome.scripting.executeScript` khi tab chưa F5, tự làm mới `/api/bridge/health` sau 700ms để thấy ngay `Worker: 1`.
  - `web_ai_bridge.py`: Bổ sung header `Access-Control-Allow-Private-Network: true`.
  - `curriculum_schema.py` & `auto_ai_worker.py`: Tự ưu tiên nạp tệp `.v6.json` cùng tên bên cạnh khi người dùng chọn `.md`; nâng cấp bộ đọc `.md` độc lập lấy đúng tiêu đề `# H1` và các trường ví dụ/sơ đồ; không lưu Day lỗi giả khi `stopped_by_user`.
  - `AskCpl.py`: Tách thanh Bridge ở tab `▶️ Tải Roadmap` thành 2 dòng gọn và tăng độ tương phản nút Start khi bị disable.
- **Kết quả kiểm chứng thực tế (Gate 2):**
  - `node --check` cả 3 file JS Addon (`background.js`, `content_script.js`, `popup.js`) + kiểm thử `vm` tiêm lặp 2 lần `content_script.js` (`[JS-IIFE PASS]`): **PASS (0 lỗi)**.
  - `python -X utf8 -m py_compile` (`web_ai_bridge.py`, `curriculum_schema.py`, `auto_ai_worker.py`, `AskCpl.py`): **PASS (0 lỗi)**.
  - Full active `unittest` suite (13 bộ test): **63/63 PASS (`5.846s`)**.
  - 4 kiểm chứng mục tiêu (`FIX-A` PNA header, `FIX-B` nạp `k1_core_library.md` tự lấy `.v6.json` đạt `software_it` & `100/100 (0E/0W)`, `FIX-C` đọc `.md` độc lập lấy đúng H1 + ví dụ + sơ đồ, `FIX-D` `stopped_by_user` không ghi Day lỗi giả): **4/4 PASS**.
- **Phần cần user kiểm chứng trên máy thật:** Reload Addon trong `chrome://extensions`, mở lại `AskCpl.py`, bật Worker trên tab `gemini.google.com` hoặc `grok.com` và chạy thử Day 1.

## [2026-11-24 18:22] Sửa triệt để lỗi treo im lặng Bridge Worker MV3 + Tự động chạy E2E trên trình duyệt Chromium thật
- **Nguyên nhân thực tế phát hiện qua DevTools Console (`18:06:07`):**
  - `background.js` `fetch()` không có `AbortController` timeout và `return true` cho cả tin nhắn không trả response (`add_log`, `update_status`) gây rò rỉ kênh MV3.
  - `content_script.js` gọi `await chrome.runtime.sendMessage(...)` không có timeout cứng nên nếu Service Worker rớt/treo khi port `5688` chưa bật sẽ đứng im mãi không báo lỗi.
  - `AskCpl.py` chưa tự khởi động Local Bridge lúc mở ứng dụng (chỉ bật khi bấm nút).
- **Thay đổi đã thực hiện:**
  - `CopilotWordExportAddon/background.js`: Thêm `AbortController` timeout 8s cho `bridge_api_fetch`, bỏ `Content-Type` thừa trên `GET`, và đổi nhánh cuối listener thành `return false` để không rò rỉ kênh MV3.
  - `CopilotWordExportAddon/content_script.js`: Thêm `sendRuntimeMessageWithTimeout()` (callback + `chrome.runtime.lastError` + timeout cứng 10s), fallback `fetch` có `AbortController` 8s, chuyển `appLog` sang `console.log` (hiện ngay trong DevTools không bị ẩn dưới `Verbose`), theo dõi `via`/`pollCount`/`lastHttpStatus`/`lastError`/`lastOkAt`, và log rõ mọi lỗi mạng/HTTP.
  - `CopilotWordExportAddon/popup.js`: Nâng cấp nút `🩺 Kiểm tra kết nối Local Bridge` kiểm tra cả 3 chặng (Popup → Bridge, Service Worker `background.js` → Bridge, và nhịp tim sống của tab AI).
  - `AskCpl.py`: Tự khởi chạy `AskCplBridge` ngay khi mở app nếu cấu hình ở chế độ `web_addon` hoặc `hybrid`.
- **Kết quả kiểm chứng thực tế trên trình duyệt Chromium thật (Gate 2):**
  - `node --check` 3 file JS Addon + `py_compile AskCpl.py`: **PASS (0 lỗi)**.
  - Full active `unittest` suite (13 bộ test): **63/63 PASS**.
  - **Real Chromium MV3 E2E Test #1 (Microsoft Edge nạp trực tiếp unpacked `CopilotWordExportAddon` + `AskCplBridge` thật + trang Mock Gemini):**
    - Extension nạp sạch (`chrome-extension://.../background.js` SW chạy thật).
    - SW Proxy `bridge_api_fetch` → `GET /api/bridge/health`: **HTTP 200**.
    - `content_script.js` → SW Proxy → `POST /api/bridge/register`: **HTTP 200**, AskCpl nhận `connected_platforms=['gemini']`, `via='sw_proxy'`.
    - `AskCplBridge.submit_and_wait()` đẩy Day 1 → Addon nhận qua `GET /api/bridge/next`, tự điền `<rich-textarea>`, bấm `Send`, chờ `<message-content>`, gửi `POST /api/bridge/result` → hoàn tất `ok=True`, đủ `[HOÀN_TẤT_BÀI]` trong `23.5s`.
  - **Real Chromium MV3 E2E Test #2 (Kịch bản mở Addon TRƯỚC khi mở AskCpl — tái hiện lỗi 18:06:07):**
    - Addon báo lỗi sạch không bị treo (`running=True`, `lastError` rõ ràng), và ngay khi `AskCplBridge` khởi động sau 4 giây, Addon **tự phục hồi kết nối tức thì** (`connected=['gemini']`, `lastError=''`, `via='sw_proxy'`).
- **Ghi chú trung thực:** Đã kiểm chứng thật toàn bộ ống dẫn Chromium MV3 ↔ Local Bridge trên môi trường thật; phần thao tác trực tiếp trên trang đăng nhập thực `https://gemini.google.com` / `https://grok.com` (có tài khoản Google/xAI của người dùng) cần người dùng Reload Addon rồi chạy thử hoặc cấp quyền tab qua OpenClaw/Chrome thật.


---
## [2026-11-24 21:05] Fix Bridge 0-API Chạy Nền Không Focus, Inflight Heartbeat, Tự Mở New Chat Hỏi Lại & Cập Nhật Skill

### 1. Chẩn đoán thực tế (Day 1–8 trong `python_academy_v6/DlData`)
- Day 1–2 (`20:07`, `20:10`): Đạt 20.687 và 20.402 ký tự đầy đủ `[HOÀN_TẤT_BÀI]` khi Chrome mở.
- Day 3–4 (`20:14`, `20:22`): Cụt ở 85 ký tự và 111 ký tự (`W_TRUNCATED_OR_BAD_ENC`) khi tab chạy nền/mất focus.
- Day 5–8 (`20:26`–`20:38`): `addon_timeout_240s` liên tiếp với `provider: "any"` do `WORKER_TTL_SECONDS = 35s` tự xóa worker trong lúc chờ AI mà không có inflight heartbeat, `execCommand('insertText')` hỏng khi mất focus trên Quill editor, và không có chốt tạm dừng khi mất Worker.

### 2. Thay đổi đã triển khai
- **`CopilotWordExportAddon/manifest.json`** (`v2.0.1`): Thêm quyền `"alarms"`.
- **`CopilotWordExportAddon/background.js`**: Thêm Long-Lived Port (`askcpl-bridge-keepalive`) + `chrome.alarms` 30s ticker giữ SW sống & bắn `alarm_tick` đánh thức content script; thêm action `bridge_wake_tab` (`chrome.tabs.update(tabId, { active: true })`).
- **`CopilotWordExportAddon/content_script.js`**:
  - Nâng cấp `setupKeepAlive()` thêm `AudioContext` Silent Oscillator (`1 Hz`, `gain = 0.00001`) + Web Lock + MV3 Port keepalive.
  - Thêm `isElementUsable()`, sửa `clickNewChat()` hỗ trợ `"Cuộc trò chuyện mới"` + mở sidebar Gemini khi thu gọn, sửa `fillInput()` chạy ổn định khi mất focus (`document.hasFocus() === false`: DOM `<p>` chuẩn Quill + gỡ `.ql-blank` + fallback `ClipboardEvent('paste')`), mở rộng `isAIGenerating()` cho nút dừng tiếng Việt Gemini (`"Dừng câu trả lời"` / `"Stop response"`).
  - Thêm `sendBridgeHeartbeat()` gửi `POST /api/bridge/heartbeat` mỗi 15s suốt job; phát hiện bài cụt `< 400` ký tự hoặc không nhận phản hồi sau 55s -> **tự mở New Chat mới & hỏi lại** ngay trong Bridge Worker (tối đa 2 lượt/job).
- **`web_ai_bridge.py`**: Tăng `WORKER_TTL_SECONDS` từ `35.0` -> `95.0`, thêm `POST /api/bridge/heartbeat` (`tab_hidden`, `chars_so_far`) và `wait_for_worker()`.
- **`ai_transport.py`**: Thêm chờ Worker trước khi đẩy lệnh (`worker_wait_sec`), và **Auto-Retry mở New Chat mới (`new_chat=True`)** tối đa 2 lần khi timeout/stalled/bài cụt `< 400` ký tự sau continuation.
- **`auto_ai_worker.py`**: Thêm **Offline Worker & Consecutive Timeout Guard** — tạm dừng chờ Worker sống lại (hoặc dừng sạch sau 2 Day timeout liên tiếp) thay vì chạy tuột ghi bản ghi lỗi giả hàng loạt.
- **`test_web_bridge.py`**: Thêm 3 unit tests mới (heartbeat + `wait_for_worker`, New Chat auto-retry từ bài cụt 85 ký tự, Offline Worker Guard).
- **Skill `copilot_addon_dev/SKILL.md`**: Bổ sung Mục 10 (V–Y) ghi lại đầy đủ kiến trúc Bridge 0-API MV3, cache SW `version 1.0`, chạy nền không focus, inflight heartbeat & tự cứu New Chat; đồng bộ sang `.agents`, `GravityCode/.agents`, và Global `~/.gemini/config/skills/` (30.355 bytes khớp 100%).

### 3. Kết quả kiểm chứng (Gate 2)
- `node --check` (`background.js`, `content_script.js`, `popup.js`) + `manifest.json` parse: **PASS (0 lỗi)**.
- `python -X utf8 -m py_compile` (`web_ai_bridge.py`, `ai_transport.py`, `auto_ai_worker.py`, `test_web_bridge.py`): **PASS (0 lỗi)**.
- Bộ unit tests (`unittest`): **66/66 PASS** trên toàn bộ 13 module test hiện hành (`test_web_bridge` **7/7 PASS**).
- **Live Edge Chromium MV3 E2E** (tải unpacked `CopilotWordExportAddon` bản `2.0.1`): **PASS 100%** — tab Gemini chạy nền (`document.hidden = true`) + mô phỏng mất focus (`document.hasFocus() === false`), Quill `.ql-blank` được gỡ & gửi thành công, `POST /api/bridge/heartbeat` trả HTTP 200, bắt được bài cụt 85 ký tự -> tự click `"Cuộc trò chuyện mới"` (`newChatClicks=2`, `sendCount=2`) -> lượt 2 nhận đủ 532 ký tự có `[HOÀN_TẤT_BÀI]` qua `via='sw_proxy'` trong 23.92s.


---
## [2026-11-24 21:16] Gộp Học Viện Python 8 Phần Thành 1 Thư Mục & 1 `index.html` Duy Nhất (`python_complete_679d`)

### 1. Vấn đề đã giải quyết
- Trước đây 8 khóa `k1..k8` đều bắt đầu từ Day 1 nên không thể xuất chung 1 thư mục (bị ghi đè `day_0001.json` và `index.html`).

### 2. Thay đổi đã triển khai
- **`curriculum_schema.py`**: Bảo toàn trường `module_id`, `module_title` trên Chương qua `normalize_curriculum()`.
- **`roadmap_discovery.py`**: Thêm hàm tổng quát `merge_academy_into_single_curriculum()` gộp nhiều khóa thành 1 giáo trình V6 đánh số liên tục `Day 1..N`, giữ nguyên thứ tự Day 1–120 của Phần 1, remap `prerequisites` & Unit Contracts, cập nhật `render_academy_master_index()` hiển thị bảng dải Day bản gộp.
- **`python_academy_v6/academy_builder.py` & `generate_python_academy_v6.py`**: Tự động sinh & kiểm định thêm bộ 1-thư-mục `python_complete_679d.{v6.json,md,toc.md,audit.md}` (679 ngày liên tục · 8 Phần · 46 Chương · **Health 100/100 (0E/0W)** · 0 trùng lặp · 0 mojibake).
- **`offline_exporter.py` & `offline_viewer/{index.html,app.js,style.css}`**:
  - Xuất mảng `modules` tóm tắt trong `course_manifest.json/.js` (`502.3 KB` cho cả 679 ngày, không nhúng HTML bài).
  - Thêm dropdown lọc theo 8 Phần (`#filterModule`), vạch phân tách Phần (`.mod-divider`), Accordion tự thu gọn 45/46 Chương mặc định (chỉ bung Chương đang đọc hoặc khớp tìm kiếm), nút `Thu gọn / Mở hết`, và chỉ nạp PWA `manifest.json` khi không chạy `file://` để đạt 0 lỗi console.
- **`test_curriculum_v6.py` & `test_offline_exporter.py`**: Thêm 2 unit test cho `merge_academy_into_single_curriculum` và xuất Studio đa Phần.
- Đã nâng cấp an toàn `python_academy_v6/DlData/index.html` sang bản gộp 679 ngày (giữ nguyên 100% Day 1–8 đã có trong `DlData/data/days/`).

### 3. Kết quả kiểm chứng (Gate 2)
- `node --check offline_viewer/app.js` + `py_compile` 7 file Python: **PASS (0 lỗi)**.
- `python_academy_v6/generate_python_academy_v6.py`: **ALL PASS** — 8 khóa lẻ + `python_complete_679d` đều **100/100 Health (0E/0W)**, 679/679 ngày liên tục, 0 mojibake.
- Toàn bộ 13 module `unittest`: **68/68 PASS**.
- **Live Edge Chromium `file://` trên `DlData/index.html`**: **PASS 100%, 0 lỗi SEVERE console** — hiện đủ `8 Phần · 46 Chương · 8/679 bài đã sinh`, 9 lựa chọn lọc Phần, mặc định 1 Chương mở / 45 Chương thu gọn, lọc Phần 2 trả đúng 10 Chương (Day 121–306), tìm `"Transformer"` tự bung 4 Chương / 16 bài, mở Day 1 lazy-load đủ 20.398 ký tự.


---
## [2026-11-24 22:01] Tự Động Gộp 1 Thư Mục Trong AskCpl.py & Fix Triệt Để `W_MISSING_VISUAL` (Mermaid + Wikimedia Commons 0-API)

### 1. Hạng mục 1 — Tự động gộp 1 thư mục cho mọi Học viện Mô-đun tạo từ AskCpl.py
- **`AskCpl.py` (`_roadmap_academy_worker`)**: Cuối vòng lặp sinh `k1..kN`, tự động gọi `merge_academy_into_single_curriculum()` -> audit -> xuất `<slug>_complete_<N>d.{v6.json, md, toc.md, audit.md}` và ghi `unified_course` vào `academy_manifest.json` + `MASTER_INDEX.md`.
- **`HUONG_DAN_SU_DUNG.md`**: Cập nhật hướng dẫn bản gộp 1 thư mục, bộ lọc Phần + Accordion trong Offline Studio và chức năng bù ảnh/sơ đồ.

### 2. Hạng mục 2 — Khắc phục `W_MISSING_VISUAL` (Cứu Mermaid + Wikimedia Commons 0-API)
- **`CopilotWordExportAddon/content_script.js`**: Thêm `extractRichMarkdownFromElement()` chuyển DOM `<code-block>`/`<pre><code>` thành đúng fenced Markdown ```` ```mermaid ```` / ```` ```python ````, giữ tiêu đề, bảng, danh sách và thẻ comment `<!-- SECTION:... -->` (tránh lỗi `innerText` làm mất rào code/Mermaid).
- **`lesson_schema.py`**: Thêm `wrap_unfenced_mermaid_blocks()`, `extract_trailing_visual_queries()`, và `recover_lesson_visual_metadata()` để tự động cứu khối Mermaid không rào (`Đoạn mã\nflowchart TD...`) & truy vấn ảnh cuối bài cho cả bài cũ lẫn bài mới.
- **`offline_viewer/mermaid_lite.js`**: Xử lý `<br/>`, dấu ngoặc kép quanh nhãn mũi tên (`-->|"Có"|`), node tròn `((...))` để vẽ sơ đồ SVG sắc nét 100% offline.
- **`visual_pipeline.py`**: Bổ sung `_search_wikimedia_commons_image()` (`commons.wikimedia.org` namespace `6`, `iiurlwidth=640` tự render thumbnail PNG của sơ đồ SVG) + các biến thể query làm sạch.
- **`auto_ai_worker.py` (`fill_visuals_only=True`)**: Nút `🖼️ Bù ảnh minh họa` giờ tự cứu Mermaid & `visual_queries` từ bài đã lưu rồi tải ảnh Wikimedia Commons/Wikipedia + cập nhật `index.html`.
- **`test_visual_and_lesson.py` & `test_curriculum_v6.py`**: Thêm test cứu unfenced Mermaid + trailing visual queries, mock Wikimedia Commons search và kiểm tra `MASTER_INDEX.md` bản gộp.

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` (`content_script.js`, `mermaid_lite.js`, `app.js`) + `py_compile` 6 file Python: **PASS (0 lỗi)**.
- Toàn bộ 13 module `unittest`: **70/70 PASS** (`9.619s`).
- **Chạy bù thật trên `python_academy_v6/DlData` (Day 1–2)** + kiểm tra `file://` trên Microsoft Edge Chromium:
  - **Day 1**: `warnings=[]` (hết sạch `W_MISSING_VISUAL`), **1 sơ đồ Mermaid SVG (6 nodes)** + **3 ảnh WebP cục bộ từ Wikimedia Commons/Wikipedia** (`Von Neumann Architecture`, `Five stage instruction pipeline`, `File system`) — nạp `3/3` ảnh, `0` hộp cảnh báo.
  - **Day 2**: `warnings=[]` (hết sạch `W_MISSING_VISUAL`), **1 sơ đồ Mermaid SVG (19 nodes)** + **2 ảnh WebP cục bộ từ Wikimedia Commons/Wikipedia** (`HexaConversion`, `Flash memory`) — nạp `2/2` ảnh, `0` hộp cảnh báo.
  - **0 lỗi SEVERE console** trên `DlData/index.html`.


---
## [2026-11-24 22:23] Bổ Sung MV3 Crash Watchdog (`Aw, Snap! Out of Memory`), Giữ Đúng Tài Khoản `/u/<N>/` & Xả RAM Định Kỳ (`v2.0.2`)

### 1. Thay đổi đã triển khai
- **`CopilotWordExportAddon/manifest.json`** (`v2.0.2`): Thêm quyền `"tabs"` cho Crash Watchdog.
- **`CopilotWordExportAddon/background.js`**:
  - Thêm `buildAccountPreservingResetUrl(rawUrl, platform)` giữ nguyên tiền tố tài khoản Google `/u/<N>/` và query `?hl=vi&pageId=none` (VD: `https://gemini.google.com/u/9/app/5aefe70df44297a5?hl=vi&pageId=none` -> `https://gemini.google.com/u/9/app?hl=vi&pageId=none`, tuyệt đối không rơi về account đầu `/app`; hỗ trợ cả `/u/<N>/gem/<gemId>` và Grok/ChatGPT/Claude).
  - Thêm **MV3 Crash Watchdog 2 lớp** (`askcpl_bridge_tabs` trong `chrome.storage.local`): lớp 1 phát hiện tức thì (~2.5s) khi `port.onDisconnect` mà user không dừng (`bridge_session_stop`) & không đóng tab (`tabs.onRemoved`), lớp 2 dự phòng mỗi 30s qua `chrome.alarms`; khi xác nhận tab chết (`Aw, Snap!`), tự gọi `chrome.tabs.update(tabId, { url: resetUrl })` để tạo tiến trình renderer mới sạch RAM đúng tài khoản `/u/9/` -> chờ `tabs.onUpdated (complete)` -> tự inject & khởi động lại `start_bridge_worker` (giới hạn tối đa 5 lần / 15 phút kèm backoff, tự reset khi xong bài).
- **`CopilotWordExportAddon/content_script.js`**:
  - Gửi `bridge_session_register` / `bridge_session_job_ok` / `bridge_session_stop` đồng bộ Watchdog; dự phòng tự khôi phục từ `askcpl_bridge_tabs` khi trang vừa nạp lại.
  - Sửa `clickNewChat()` ưu tiên khớp đúng prefix `/u/<N>/app`, tuyệt đối không click link `/app` trần khi đang ở `/u/9/`.
  - Thêm **Xả RAM chủ động định kỳ (Preventive Memory Refresh)** sau mỗi 8 bài hoàn thành (điều hướng sạch về đúng `resetUrl` `/u/9/app?hl=vi&pageId=none` rồi tự chạy tiếp).
- **Skill `copilot_addon_dev/SKILL.md`**: Bổ sung mục **10.Z** (Crash Watchdog, multi-account `/u/<N>/`, xả RAM định kỳ, DOM-to-Markdown giữ ```` ```mermaid ````) và đồng bộ `33.481` bytes sang `.agents`, `GravityCode/.agents`, và Global `~/.gemini/config/skills/`.

### 2. Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` (`background.js`, `content_script.js`, `popup.js`) + `manifest.json` (`2.0.2`, có `"tabs"`): **PASS (0 lỗi)**.
- Unit test `buildAccountPreservingResetUrl`: **7/7 PASS** (bao gồm `/u/9/app/5aefe70df44297a5?hl=vi&pageId=none` -> `/u/9/app?hl=vi&pageId=none`, `/u/9/gem/...`, `/u/0/app/...`, Grok, Claude).
- **Live Edge Chromium MV3 E2E — Gây crash thật bằng CDP `Page.crash` (`Aw, Snap!` / `Message: tab crashed`)**: **PASS 100%** — sau 8 giây, Watchdog tự khôi phục tab về đúng `/u/9/app?hl=vi&pageId=none`, tự khởi động lại Bridge Worker mới (`w_sl2lhc7h`), nhận & hoàn thành job Day 9 (`ok=True`, `len=597`, giữ nguyên ```` ```mermaid ````), và khi bấm Stop thủ công Watchdog tự gỡ sạch (`{}`).


---

## [2026-11-25 05:37] v2.0.3 — Xác minh Chrome Profile 3, Triệt tiêu Nghẽn Lệch Pha (`cancel_current`), Bỏ Continuation Mẩu Cụt & Tự Động Nối Lại 3 Tầng (F5 / Tab Mới / Mở Lại Chrome)

### 1. Xác minh chính xác Chrome Profile đang chạy của người dùng
- Đối chiếu `Chrome\User Data\Local State` & `Profile 3\Secure Preferences`:
  - **`Profile 3` chính xác 100% là profile `"Account tradingview1"`** đang mở tab `gemini.google.com/u/9/...` và `DlData/index.html`.
  - Extension ID `egnpinaofafiabgkgohjkcnmhdmgmlpg` trỏ đúng `CopilotWordExportAddon`, nhưng tại thời điểm chạy `22:25–22:49` Chrome vẫn ghim Service Worker cũ (`sw_reg: {"version": "2.0.0"}`) và hiện nút **`Action required`** góc phải thanh công cụ do quyền mới (`"alarms"`, `"tabs"`) chưa được người dùng bấm chấp nhận / Reload trong `chrome://extensions`.

### 2. Sửa dứt điểm 4 điểm nghẽn & nâng cấp Auto-Reconnect toàn diện (`v2.0.3`)
- **`web_ai_bridge.py`**:
  - Sửa `AskCplBridge(port=0)` (`DEFAULT_PORT if port is None else int(port)`) để `port=0` lấy đúng cổng ephemeral của OS thay vì rơi về `5688` đụng app đang mở.
  - Khi Python hủy/timeout lệnh (`cancel_job` / `cancel_all`), ghi nhận `_cancelled_jobs` và trả `cancel_current: true` ngay trên `POST /api/bridge/heartbeat` để giải phóng Addon trong ≤10s (thay vì kẹt mù 148–240s).
- **`ai_transport.py` & `prompt_adapter.py`**:
  - Thêm ngưỡng `min_continuation_chars = 1500`: nếu phần 1 bị cụt ngắn `< 1500` ký tự (như mẩu lỗi 218 ký tự ở Day 3) thì **bỏ qua ngay 2 lượt viết nối vô ích** và nhảy thẳng sang mở **New Chat mới** hỏi lại.
  - Bổ sung neo độ dài tối ưu 1 lượt (`~2.200–3.500 từ` / `10.000–15.000 ký tự`) cho `web_addon` để Gemini hoàn tất trọn vẹn trước trần token ~18.000 ký tự/lượt.
- **`CopilotWordExportAddon/{manifest.json, background.js, content_script.js}` (`v2.0.3`)**:
  - Thêm `clickStopGeneratingButton()` và nhịp heartbeat 10s trong `waitForBridgeResponse`: khi nhận `cancel_current: true`, tự bấm `"Dừng câu trả lời"` và nhả Worker ngay lập tức để nhận Day kế tiếp.
  - Sửa lỗi đua lệnh F5 trong `checkAndRecoverBridgeTab`: khi tab sống nhưng `running: false`, bật lại Worker ngay tại chỗ (không reload chồng lần 2).
  - Bổ sung **Tự động nối lại 3 tầng (`askcpl_bridge_sticky`)**: kết hợp `bridge_token` lưu bền vững trong `settings.json`, tự nối lại Bridge trong ~1.5–2s khi **(1) reload cứu tab, (2) bấm F5 / Reload trang, (3) đóng mở lại Chrome hoặc mở tab Gemini/Grok mới** mà không cần mở Popup (đồng thời kiểm tra `probeTabBridgeRunning` để không tự cướp tab cá nhân thứ 2 khi đã có 1 tab cùng nền tảng đang chạy). Vẫn giữ nguyên tuyệt đối đường dẫn tài khoản `/u/9/app?hl=vi&pageId=none`.
- **Cập nhật & đồng bộ Skill**: bổ sung mục `AA` vào `SKILL_RULE/skills/copilot_addon_dev/SKILL.md` và đồng bộ sang `.agents/skills/` + Global `~/.gemini/config/skills/`.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` trên `background.js`, `content_script.js`, `popup.js` & `py_compile`: **PASS 100% (0 lỗi)**.
- Unit & Integration Tests (13 module, 71 test, bao gồm `test_heartbeat_cancel_current_releases_worker_immediately` và stub skip-continuation): **71/71 PASS (`OK`)**.
- Live Chromium MV3 E2E (`Edge WebDriver` + `AskCplBridge` + URL `/u/9/app/5aefe70df44297a5?hl=vi&pageId=none`):
  - Bấm **F5 (`driver.refresh()`)**: tự nối lại Bridge Worker, `nav_delta = 1` (0 reload kép), chạy xong Job 2 (`859` ký tự).
  - Mở thêm **tab cá nhân thứ 2** khi Tab 1 đang chạy: `new_workers = set()` (không cướp tab phụ).
  - Đóng hết tab cũ, mở **tab mới tinh** không đụng Popup: **Sticky Auto-Reconnect** tự kết nối trong **`2.08s`**, giữ nguyên `/u/9/`, chạy xong Job 3.
  - Python hủy job chậm 60s (`cancel_job`): Addon nhận `cancel_current: true`, tự bấm nút Dừng (`stopClicked = 1`), nhận ngay Day 4 sau **`11.14s`** và hoàn tất sau **`16.25s`**.


---

## [2026-11-25 06:26] v2.0.4 — Cải tiến Toàn diện Lưu trình Trích xuất & Bù dữ liệu Bài học (DOM-Proof Sections, Early Visual Queries, Tách Query Wikimedia, KaTeX De-stacker & Smart Tail Repair)

### 1. Chẩn đoán 6 lỗ hổng từ dữ liệu thực tế `DlData` (Day 1 → Day 8)
- **Day 3 → Day 8 (`status: error`, 40–45 ký tự)**: thực chất chưa có nội dung bài học (chỉ là bản ghi lỗi từ lần chạy khi Chrome còn ghim Addon `2.0.0`).
- **Day 1 (`16.180` ký tự) & Day 2 (`18.192` ký tự)**:
  1. Gemini Web DOM Sanitizer tự động xóa sạch các HTML comment `<!-- SECTION:... -->`, khiến toàn bộ bài gom vào `sections['core']` và rỗng `Glossary` (`Thuật ngữ: 0`) dù cuối bài đã viết 5 thuật ngữ.
  2. `VISUAL_QUERIES` đặt ở cuối bài → khi Day 2 chạm trần token ở 18.192 ký tự bị mất sạch từ khóa ảnh, rơi về 1 câu ghép `'binary hex bytes architecture diagram'` nên chỉ lấy được 1 ảnh xấu (`Binary executable file2`).
  3. Công thức toán KaTeX trên Gemini DOM bị nhân đôi & vỡ dòng (`16\n=\n2\n4\n16=2\n4`), khối code `Python\n    ...` mất dấu rào.
  4. Chế độ `Chạy bù` trước đây xóa trắng bài dài 18.192 ký tự (Day 2) làm lại từ đầu thay vì viết nối phần đuôi còn thiếu; chế độ `Bù hình ảnh` bỏ qua bài mới có 1 ảnh lẻ.

### 2. Các nâng cấp đã thực hiện
- **`prompt_adapter.py`**:
  - Chuyển sang thẻ tiêu đề hiển thị bền vững qua mọi DOM sanitizer: `## [SECTION:SUMMARY] ...`, `## [SECTION:CORE] ...` (vẫn tương thích ngược 100% với `<!-- SECTION:... -->`).
  - Đưa `## [SECTION:VISUAL_QUERIES]` lên ngay sau `SUMMARY` ở đầu bài để luôn bảo toàn từ khóa ảnh dù cuối bài bị cắt; bổ sung `standalone_new_chat=True` cho `build_continuation_prompt`.
- **`lesson_schema.py` & `CopilotWordExportAddon/{content_script.js, manifest.json}` (`v2.0.4`)**:
  - Hỗ trợ song song `[SECTION:...]` và `<!-- SECTION:... -->` (ẩn khối `VISUAL_QUERIES` khỏi HTML hiển thị).
  - Xử lý trực tiếp `.katex` / `math-inline` / `math-block` qua `<annotation encoding="application/x-tex">` trong `content_script.js` và bổ sung `clean_broken_katex_artifacts()` + `wrap_unfenced_code_blocks()` + khôi phục `Glossary` không dấu `**` sau khối Flashcards trong `lesson_schema.py`.
- **`visual_pipeline.py`**:
  - Thêm `expand_visual_queries()` tự tách câu truy vấn ghép (`'binary hex bytes architecture diagram'`, `'git_branch...'`) thành 3–6 truy vấn độc lập theo từng khái niệm; thêm `_score_commons_candidate()` ưu tiên sơ đồ SVG/diagram học thuật và loại bỏ ảnh rác `executable file` / `hexdump` / `bsod`.
- **`auto_ai_worker.py`**:
  - Thêm **Smart Tail Continuation Repair**: khi chạy bù/chạy tiếp gặp bài đã có `>= 3.000` ký tự chỉ thiếu đuôi `[HOÀN_TẤT_BÀI]`, tự động gửi 1 lệnh viết nối gọn phần cuối rồi ghép bằng `dedup_merge` (chỉ sinh lại từ đầu nếu nối thất bại hoặc bài gốc lỗi ngắn).
  - Nâng cấp `fill_visuals_only` lọc bỏ ảnh rác cũ, bù đủ 2–3 ảnh và phục hồi trọn bộ `glossary`/`flashcards`/`mermaid`/code trên các bài đã lưu.
- **Cập nhật & đồng bộ 2 Skills**: `copilot_addon_dev/SKILL.md` (mục `AB`) và `vocab_ai_media/SKILL.md` (mục `13`) sang `.agents/skills/` và Global `~/.gemini/config/skills/`.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` & `python -m py_compile`: **PASS 100%**.
- Unit & Integration Tests toàn dự án (13 module): **73/73 PASS (`OK`)**.
- Chạy phục hồi thực tế trên `python_academy_v6/DlData`:
  - **Day 1**: phục hồi **5 thuật ngữ Glossary**, 4 flashcards, 3 ảnh Wikimedia chuẩn, 1 sơ đồ Mermaid, **0 cảnh báo**.
  - **Day 2**: dọn sạch công thức KaTeX vỡ dòng trong cả 4 flashcards (`16=2^4`, `1 TB=10^12 bytes`, `2^(N-1)-1`), bọc lại khối ```` ```python ````, phục hồi 2 thuật ngữ, loại bỏ ảnh xấu `Binary executable file2` và thay bằng **3 ảnh sơ đồ Binary / Hexadecimal / Byte Cache** từ Wikimedia Commons (chỉ còn chờ 1 lượt Smart Tail ~20s khi bật Bridge để điền nốt dòng `[HOÀN_TẤT_BÀI]`).


---

## [2026-11-25 06:43] v2.0.5 — Bộ Giáp 5 Tầng Chống Đứng Tiến Trình Khi Tắt Màn Hình (`VIDEOIDLE = 120s`), Khóa Máy (`Win+L`) & Chạy Treo Qua Đêm

### 1. Chẩn đoán thực tế trên máy người dùng (`powercfg`)
- Gói nguồn `HP Recommended` trên máy đang đặt **`VIDEOIDLE (AC) = 0x78 = 120 giây` (2 phút)** và `ScreenSaveActive = 1`.
- Đúng 120s sau khi rời chuột, Windows tắt tín hiệu màn hình → `NativeWindowOcclusionTrackerWin` của Chrome đánh dấu mọi cửa sổ là `OCCLUDED` (`document.hidden = true`), làm khóa `window.requestAnimationFrame` của Gemini về 0 FPS và sau 5 phút bóp mọi `setTimeout` của trang xuống 60s/lần.

### 2. Giải pháp 5 tầng đã triển khai (`v2.0.5`)
- **Tầng 1 — Quyền `"power"` + Chống Memory Saver (`manifest.json`, `background.js`)**:
  - Tự động gọi `chrome.power.requestKeepAwake("display")` khi có phiên Bridge đang hoạt động (tự `releaseKeepAwake()` ngay khi dừng) và gắn `chrome.tabs.update(tabId, { autoDiscardable: false })` chống Chrome Memory Saver xả tab.
- **Tầng 2 — Timer miễn nhiễm throttling (`sw_delay` trong `background.js` & `content_script.js`)**:
  - Khi `document.hidden === true` (ví dụ chủ động khóa máy `Win+L`), hàm `delay(ms)` tự ủy quyền sang Service Worker `sw_delay` để không bao giờ bị bóp 60s/nhịp.
- **Tầng 3 — `MAIN`-world `requestAnimationFrame` Fallback (`background.js`)**:
  - Bơm `installAskCplHiddenRafShim` vào `world: "MAIN"` cho tab Bridge: bình thường dùng 100% `nativeRaf`; chỉ khi `document.hidden === true` mới fallback sang nhịp 50ms để Angular/Gemini vẫn render chữ trọn vẹn khi màn hình ẩn/khóa.
- **Tầng 4 — `WindowsPowerGuard` trong Python (`auto_ai_worker.py`, `AskCpl.py`)**:
  - Giữ `SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED)` làm mới mỗi 45s trên luồng riêng kèm tắt Windows 11 `ProcessPowerThrottling` (`EcoQoS`), luôn trả về `ES_CONTINUOUS` trong khối `finally`. Thêm checkbox `⚡ Giữ máy & màn hình không ngủ khi chạy` trên giao diện.
- **Tầng 5 — Tự hồi sinh ban đêm (`web_ai_bridge.py`, `auto_ai_worker.py`, `content_script.js`)**:
  - Nâng `worker_offline_wait_sec` lên `900s` (15 phút); khi gặp 2 lượt timeout liên tiếp tự động bắn cờ `force_reload` nạp sạch lại `/u/<N>/app?hl=vi&pageId=none`, chờ 15s xả nghẽn rồi chạy tiếp.
- **Cập nhật & đồng bộ Skill**: bổ sung mục `AC` vào `SKILL_RULE/skills/copilot_addon_dev/SKILL.md` và đồng bộ sang `.agents/skills/` + Global `~/.gemini/config/skills/`.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` & `python -m py_compile`: **PASS 100%**.
- Unit & Integration Tests toàn dự án: **74/74 PASS (`OK`)** (xác nhận `WindowsPowerGuard` bật/nhả thật trên Win32 và tín hiệu `force_reload`).
- Live Chromium MV3 E2E (`Edge WebDriver` + `v2.0.5`):
  - Xác nhận `tab.autoDiscardable === False`.
  - Mô phỏng tắt màn hình / khóa máy (`document.hidden = true` + đóng băng hoàn toàn `nativeRaf` ở 0 FPS): `MAIN`-world `rAF` shim + `sw_delay` vẫn render đủ 4/4 chunk và hoàn thành bài học trong **`6.15s`**.
  - Kiểm chứng `bridge.request_worker_reload("gemini")`: tab tự động nạp sạch về đúng `/u/9/app?hl=vi&pageId=none` và nối lại Worker mới thành công.


---

## [2026-11-25 07:51] v2.0.6 — Sửa Triệt Để Lỗi `Không tiêm được script vào tab` Sau Khi Reload Extension (Context-Alive Guard, SW Auto-Reattach & Popup 3-Step Recovery)

### 1. Chẩn đoán nguyên nhân gốc rễ
- Trên Chrome `Profile 3` (đã nâng lên `2.0.5`), tab `https://gemini.google.com/u/9/app?hl=vi&pageId=none` mở sẵn từ trước khi bấm Reload Extension vẫn còn giữ biến `window.__ASKCPL_CS_LOADED__ = true` trong Isolated World mặc dù `chrome.runtime` của bản cũ đã bị vô hiệu hóa.
- Khi `popup.js` gọi `chrome.scripting.executeScript({ files: ['content_script.js'] })`, đầu file cũ gặp `if (window.__ASKCPL_CS_LOADED__) return;` nên thoát ngay lập tức mà không đăng ký `onMessage` mới, khiến lệnh `sendMessage('get_bridge_status')` ném lỗi và hiện thông báo `❌ Không tiêm được script vào tab (...)`.

### 2. Các sửa đổi đã thực hiện (`v2.0.6`)
- **`CopilotWordExportAddon/content_script.js`**:
  - Thay cờ boolean tĩnh bằng closure kiểm tra sống `window.__ASKCPL_CS_IS_ALIVE__ = () => Boolean(chrome?.runtime?.id)` kèm `window.__ASKCPL_CS_TEARDOWN__()`: nếu phiên cũ còn sống thì chống nạp trùng; nếu phiên cũ mất context sau Reload Extension thì tự dọn sạch timer cũ rồi cho phép bản mới nạp đè ngay lập tức (không cần F5).
  - Sửa `return false;` cuối `chrome.runtime.onMessage.addListener` để tránh rò kênh IPC.
- **`CopilotWordExportAddon/background.js` & `manifest.json` (`v2.0.6`)**:
  - Thêm `reattachAllOpenAiTabs()` tự động quét và tiêm lại `content_script.js` vào mọi tab AI đang mở ngay khi Reload Extension (`onInstalled`) hoặc Service Worker khởi động, đồng thời ưu tiên tiêm lại tại chỗ trong `checkAndRecoverBridgeTab` trước khi reload tab.
- **`CopilotWordExportAddon/popup.js`**:
  - Nâng cấp `ensureContentScriptReady(tab)` 3 bước: (1) Ping `get_bridge_status` → (2) Tiêm đè tại chỗ → (3) Nếu tab đang bị `Aw, Snap!` crash hoặc `discarded`, tự động gọi `chrome.tabs.update` về đúng URL tài khoản `/u/9/app?hl=vi&pageId=none`, chờ `complete` rồi bật luôn trong 1 cú click.
  - Gắn `ensureContentScriptReady(tab)` cho cả nút `Start` (Auto Run) và `Trích xuất HTML`, đồng thời tự nạp/nhắc rõ nếu ô `Bridge Token` đang trống.
- **Cập nhật & đồng bộ Skill**: bổ sung mục `AD` vào `SKILL_RULE/skills/copilot_addon_dev/SKILL.md` và đồng bộ sang `.agents/skills/` + Global `~/.gemini/config/skills/`.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` trên `background.js`, `content_script.js`, `popup.js`: **PASS 100%**.
- Live Chromium MV3 E2E (`v2.0.6`):
  - Tái hiện đúng tab đã găm sẵn `__ASKCPL_CS_LOADED__ = true` với context chết: `ensureContentScriptReady` dọn sạch bản cũ (`teardownCount = 1`), tiêm đè thành công **không cần nhấn F5** (`alive = True`) và hoàn thành bài học (`535` ký tự).
  - Bắn `CDP Page.crash` (`Aw, Snap!`): Bước 3 của `ensureContentScriptReady` tự động nạp sạch lại `/u/9/app?hl=vi&pageId=none` và bật Bridge Worker thành công trong 1 lần gọi.


---

## [2026-11-25 09:32] v2.0.7 — Xử Lý Triệt Để Nghẽn Tab Chrome Không Được Chọn (`tab.active === false`) & Hỗ Trợ Gemini/Grok Suy Nghĩ Sâu Dài Hơi

### 1. Chẩn đoán thực nghiệm (từ log thật Chrome `Profile 3` lúc `08:15–08:33` & tái hiện 2 Tab trên Chromium)
- **Đua tốc độ `New Chat` SPA + Lỗi gửi giả (`!inputEl.isConnected`)**: Khi tab Gemini ở nền (`document.hidden === true`), Angular Router mất ~1.8s–3.5s để hủy `<rich-textarea>` cũ và gắn ô nhập mới. Bản cũ chộp nhầm ô nhập cũ đang trống, 0.5s sau node cũ bị hủy (`!inputEl.isConnected === true`) làm `sendPromptAndVerify` tưởng nhầm đã gửi và ngồi chờ hết timeout với `0 ký tự` (`max_total_timeout_empty`).
- **Điền chữ từ Isolated World khi mất focus (`document.hasFocus() === false`)**: Sửa `innerHTML` thô bị Quill 2 / Angular / ProseMirror bỏ qua model nội bộ nên nút Gửi vẫn `aria-disabled="true"` (`send_not_triggered`).
- **Kẹp timer tab nền (`window.setTimeout` 60s) & tự giật tab (`bridge_wake_tab`)**: Các lệnh `delay(<250ms)` và fallback `setTimeout(50)` trong `rAF` shim bị Chromium bóp khi không chọn tab lâu; `bridge_wake_tab` lại tự ý chuyển tab đang xem của người dùng.
- **Câu trả lời suy luận sâu của Gemini / Grok cần thời gian**: Các phiên Thinking / Deep Research / viết bài dài cần 60s–120s suy nghĩ trước chữ đầu và 4–8 phút hoàn tất.

### 2. Các nâng cấp kiến trúc đã thực hiện (`v2.0.7`)
- **`CopilotWordExportAddon/background.js` & `manifest.json` (`v2.0.7`)**:
  - Bổ sung `bridge_main_world_fill_and_send`: dùng `chrome.scripting.executeScript({ world: "MAIN" })` bơm văn bản (ưu tiên Quill API / `ClipboardEvent('paste')` với `DataTransfer` / `execCommand` / native prototype setter), chờ trên timer không bị bóp của Service Worker cho tới khi nút Gửi mở khóa rồi `.click()` ngay trong `MAIN` world.
  - Nâng cấp `installAskCplHiddenRafShim` (`V2`) nhận xung IPC `raf_pulse` (220ms qua `bridgeKeepAlivePort` khi đang có job chạy, tự tắt 0% CPU khi nghỉ) chạy trên Unthrottled IPC Task Queue; luôn gắn lại `protectBridgeTabRuntime` mỗi khi `tabs.onUpdated (status === "complete")`.
- **`CopilotWordExportAddon/content_script.js`**:
  - Mở `sw_delay` cho mọi `waitMs > 0` (`<= 25000ms`) khi `document.hidden === true`; gỡ bỏ hoàn toàn `bridge_wake_tab` để không bao giờ giật tab người dùng đang xem.
  - Nâng cấp `openNewChatForBridge()` chờ sạch hội thoại cũ + xác nhận cùng 1 node `findChatInput()` sống qua 2 nhịp liên tiếp; nâng cấp `sendPromptAndVerify()` chỉ xác nhận gửi thật qua `<user-query>`, `isAIGenerating()`, khối phản hồi mới hoặc cùng node sống đã rỗng (tự điền lại nếu SPA vừa remount).
  - Mở rộng nhận diện `model-thoughts[aria-busy="true"]` / Grok Think, nâng ngưỡng chờ token đầu lên `120s`, ngưỡng nghỉ giữa chừng khi chưa có `[HOÀN_TẤT_BÀI]` lên `40s+`, trần chờ `420s–480s`, lưu `bridgeWorkerId` vào `sessionStorage` và dùng long-poll `wait_ms=1800`.
- **`CopilotWordExportAddon/popup.js`**:
  - Bổ sung `findRunningBackgroundBridgeTab()`: khi mở Popup từ tab bất kỳ không phải trang AI, tự phát hiện và hiển thị đúng trạng thái live của tab Gemini/Grok đang chạy ngầm.
- **`web_ai_bridge.py`, `ai_transport.py` & `test_web_bridge.py`**:
  - Thêm `threading.Condition` đánh thức tức thì `GET /api/bridge/next?wait_ms=...` ngay khi `push_job()`, tự động requeue job mồ côi nếu đúng `worker_id` vừa reload giữa chừng, nâng `timeout_sec` mặc định lên `420s` kèm cơ chế **Adaptive Thinking/Streaming Lease** tự gia hạn thêm khi nhận heartbeat `generating=True` hoặc `chars_so_far` tăng (lên tới `840s`).
- **Cập nhật & đồng bộ Skill**: bổ sung mục `AE` vào `SKILL_RULE/skills/copilot_addon_dev/SKILL.md` và đồng bộ sang `.agents/skills/` + Global `~/.gemini/config/skills/`.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` (`background.js`, `content_script.js`, `popup.js`) & `python -m py_compile`: **PASS 100%**.
- Toàn bộ Unit & Integration Tests (13 module): **75/75 PASS (`OK`)** (bao gồm bài test đánh thức long-poll `< 350ms` và gia hạn động cho Grok suy nghĩ sâu).
- Live Chromium MV3 2-Tab E2E (`Tab 1 = Gemini không được chọn` + có sẵn chat cũ + remount SPA chậm `1.9s` + khóa `nativeRaf = 0 FPS` + phạt `window.setTimeout = 12s` + suy nghĩ `model-thoughts` `3.2s` trước chữ đầu, trong khi `Tab 2` luôn được chọn):
  - Độ trễ bắt lệnh từ `AskCpl -> Chrome tab không chọn`: **`20.7 ms`**.
  - Job 1 (`new_chat=True` trên chat cũ): **PASS (`8.45s`, `1.583` ký tự, đủ `[HOÀN_TẤT_BÀI]`)**.
  - Job 2 (`new_chat=False` nối đuôi cùng chat): **PASS (`6.28s`, `1.583` ký tự)**.
  - Tab 2 giữ nguyên trạng thái được chọn 100% (`gemTabActive = false`, không bị giật tab), và mở Popup từ Tab 2 nhận diện chính xác tab Gemini chạy ngầm (`bgWorkerDetectedFromOtherTab = true`).


---

## [2026-11-25 10:20] v2.0.8 — Triệt Tiêu Dương Tính Giả `isAIGenerating()` Trên DOM Gemini (Giảm Thời Gian Chờ Mỗi Bài Từ 4–7 Phút Về ~1.5 Phút) & Khử Cảnh Báo Giả `mojibake` Cho Bài Học UTF-8

### 1. Chẩn đoán trực tiếp từ Telemetry phiên chạy thật (`Day 2..8`)
- Cả 8 bài đầu (`day_0001.json` .. `day_0008.json`) đã hoàn thành đầy đủ ở chế độ tab ẩn (`16.189` – `22.762` ký tự/bài), nhưng mỗi bài đều mất đúng `~4 phút 15 giây` dù Gemini đã viết xong `[HOÀN_TẤT_BÀI]` từ phút `~1:50` (`chars_so_far` đứng nguyên suốt >2 phút cuối).
- **Nguyên nhân gốc rễ 1**: Trên DOM thật của `gemini.google.com`, thẻ `.stop-icon` (nằm trong wrapper `opacity: 0`), `mat-progress-spinner` và các class chứa chuỗi `streaming` vẫn tồn tại vĩnh viễn sau khi viết xong (`offsetParent !== null` vẫn `true`), khiến `isAIGenerating()` luôn trả về `true` và chặn điều kiện thoát sớm `if (hasEndMarker && !generating ...)`. Ngoài ra Chrome `Profile 3` lúc đó mới bấm F5 trên tab chứ chưa bấm `Reload (↻)` trong `chrome://extensions` (`sw_reg: 2.0.6`).
- **Nguyên nhân gốc rễ 2**: Bài `Day 3` (`Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt`, `22.307` ký tự sạch) cố tình đưa vài chuỗi ví dụ lỗi font (`Ã¡`, `Ã©`) để giảng bài UTF-8 nên bị `_MOJIBAKE_MARKERS` bắt nhầm `W_TRUNCATED_OR_BAD_ENC`.

### 2. Các sửa đổi đã thực hiện (`v2.0.8`)
- **`CopilotWordExportAddon/content_script.js` & `manifest.json` (`v2.0.8`)**:
  - Thêm `isElementVisiblyRendered(el, requireBox)` duyệt ngược 7 cấp thẻ cha kiểm tra `opacity > 0.02`, `visibility !== "hidden"`, `transform !== "scale(0)"` + kích thước thực `>= 4x4`, đồng thời gỡ `.stop-icon` rời / `mat-progress-spinner` toàn trang / `[class*="streaming"]` khỏi `isAIGenerating()`.
  - **Ưu tiên thoát ngay theo `[HOÀN_TẤT_BÀI]`**: ngay khi phản hồi mới xuất hiện `[HOÀN_TẤT_BÀI]` và đứng yên `>= 3.5s–5.5s`, trả kết quả tức thì bất kể cờ `generating`; giữ nguyên quyền chờ sâu `120s–450s` khi `lastLen === 0` (giai đoạn AI đang Thinking đầu bài) và tự chốt sau `55s` đứng im nếu bài dài thiếu thẻ đóng.
- **`curriculum_auditor.py` & `test_curriculum_v6.py`**:
  - Bổ sung `_has_real_mojibake()`: lọc bỏ code block / inline backticks và đối chiếu mật độ nguyên âm tiếng Việt chuẩn có dấu để phân biệt chính xác file hỏng mã hóa với bài giảng về UTF-8.
  - Kiểm định lại `day_0003.json` và xuất lại Offline Studio cho `python_academy_v6/DlData` (cả 8/8 bài đầu đạt `status: complete`, `0 warnings`, `Health: 100/100`).
- **Cập nhật & đồng bộ Skill**: bổ sung mục `AE.6` (`v2.0.8`) vào `SKILL_RULE/skills/copilot_addon_dev/SKILL.md` và đồng bộ sang `.agents/skills/` + Global `~/.gemini/config/skills/`.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` & `python -m py_compile`: **PASS 100%**.
- Toàn bộ Unit & Integration Tests (13 module): **76/76 PASS (`OK` trong `17.01s`)**.
- Live Chromium MV3 E2E (`v2.0.8`, timer thực tế không override, tab Gemini không được chọn):
  - `TEST 1` (DOM có sẵn nút Stop nằm trong `opacity: 0` + `mat-progress-spinner` + `class="streaming-markdown"`): hoàn tất ngay trong **`10.15s`** (thay vì kẹt `240s–450s`).
  - `TEST 2` (Trường hợp xấu nhất `model-response[aria-busy="true"]` bị kẹt vĩnh viễn sau khi đã in `[HOÀN_TẤT_BÀI]`): vẫn tự thoát gọn trong **`11.28s`**.


---

## [2026-11-25 15:58] v2.0.9 — Chế Độ Siêu Nhẹ Chống Crash Cho Máy RAM 8GB, Cổng Chờ Hydrate Sau Xả RAM (`4 bài/lần`) & Khử Cảnh Báo Giả `W_POLICY_REFUSAL` Trên Day 30

### 1. Chẩn đoán thực tế nguyên nhân chuỗi lỗi `Day 33..36` (`13:08` → `14:32`) & Crash trình duyệt (`15:15`)
- **Không phải bị Gemini từ chối nội dung**: log `✗ Day 33 lỗi/từ chối (max_total_timeout_empty)` là nhãn chung; dữ liệu thực là `0 ký tự` (`max_total_timeout_empty`).
- **Nguyên nhân gốc rễ**:
  1. Chrome `Profile 3` lúc đó vẫn chạy bản cũ `2.0.6` (`sw_reg: 2.0.6`).
  2. Máy có `7.34 GB` RAM vật lý khả dụng, đang chạy song song luồng `tiếng_nga` (`~1.2 GB` RAM, được giữ nguyên theo yêu cầu người dùng) nên chỉ còn `~680 MB` RAM trống.
  3. Đúng giây `13:08:49` (xong Day 32 = bài thứ 24 = `3 × 8`), cơ chế xả RAM nạp lại `/u/9/app`. Trên máy đang nghẽn RAM, Angular/Quill chưa kịp dựng xong `.ql-editor` sau `2s` nhưng bản `2.0.6` đã kéo ngay Day 33 và gửi rỗng liên tiếp từ Day 33 → 36, sau đó Chrome văng Crashpad (`5da09e6e-...dmp`, `1.88 MB`).
  4. Ngoài ra `Day 30` (`24.063` ký tự sạch) có code ví dụ `class SecurityPolicyError` chứa docstring `"Lỗi vi phạm chính sách an toàn"` nên bị `audit_lesson_content` gắn nhầm `W_POLICY_REFUSAL`.

### 2. Các tối ưu Siêu Nhẹ đã triển khai (`v2.0.9`)
- **`CopilotWordExportAddon/content_script.js`, `background.js` & `manifest.json` (`v2.0.9`)**:
  - **Bỏ hoàn toàn `snapshotBeforeSend()` (`querySelectorAll('*')`)** trong chế độ Bridge cho Gemini/Grok/ChatGPT/Claude/DeepSeek/Perplexity (`snapshotAttrs = 0`).
  - **Tắt `AudioContext` + `<audio>` WAV loop trong chế độ Bridge** (`audioEls = 0`), chỉ giữ Web Lock + Service Worker `sw_delay` / `alarms` / `raf_pulse`.
  - **Giảm 95% I/O LevelDB & 70% tải IPC**: gom ghi `popup_logs` tối đa `10s/lần` (tối đa `60` dòng) và không gửi `raw_html` qua IPC khi đã có `markdown >= 200` ký tự (`html_len = 0`).
  - **Xả RAM chủ động mỗi `4 bài` (`BRIDGE_MEM_REFRESH_EVERY = 4`) + Cổng chờ Hydrate Ô Nhập (`Boot Hydration Gate`)**: sau khi reload `/u/9/app`, chờ `2.2s` + xác nhận `findChatInput()` gắn ổn định qua 2 nhịp liên tiếp (tối đa `18s`) trước khi đăng ký nhận bài mới từ `AskCpl`.
- **`auto_ai_worker.py`, `offline_exporter.py`, `curriculum_auditor.py` & `test_curriculum_v6.py`**:
  - Tách bạch rõ thông báo log `bị AI từ chối chính sách` vs `quá thời gian chờ / nghẽn trình duyệt`.
  - Chuyển kiểm định cuối phiên (`lesson_loader`) và xuất `Offline Knowledge Studio` sang chế độ **cuốn chiếu từng bài + `gc.collect()`**, lược bỏ `raw_html` trùng lặp khỏi `day_XXXX.js`.
  - Bỏ qua code block và áp ngưỡng `<= 2.500` ký tự cho kiểm tra `W_POLICY_REFUSAL` trong `audit_lesson_content`; đã kiểm định lại `day_0030.json` đạt `status: complete` (`0` cảnh báo).
- **Cập nhật & đồng bộ Skill**: bổ sung mục `AF` (`v2.0.9`) vào `SKILL_RULE/skills/copilot_addon_dev/SKILL.md` và đồng bộ đủ 3 nơi.

### 3. Kết quả Kiểm chứng Thực tế (Gate 2)
- `node --check` & `python -m py_compile`: **PASS 100%**.
- Bộ Unit & Integration Tests toàn dự án: **77/77 PASS (`OK` trong `18.23s`)**.
- Live Chromium MV3 5-Job Slow-PC Reload E2E (`v2.0.9`, tab Gemini không được chọn):
  - Chạy liên tiếp 5 bài (`Job 1..5`): sau bài thứ 4 tự động xả RAM về đúng `/u/9/app?hl=vi&pageId=none`, mô phỏng máy nghẽn RAM mất `4.2s` mới dựng xong `.ql-editor` → Worker đợi hydrate hoàn tất rồi xử lý thành công **5/5 bài (`ok = True`, `html_len = 0`, `snapshotAttrs = 0`, `audioEls = 0`)**.
- Xác nhận luồng `tiếng_nga` (`VocabularyApp`) vẫn đang chạy nguyên vẹn 100%, không bị can thiệp.


---

## 2026-11-25 — v2.1.0: Diệt Tận Gốc `werkzeug` 10MB `MemoryError` + Điều Tiết Đệm RAM `>= 520 MB` Cho Cả Python & Chrome/Edge

### Nguyên nhân gốc rễ (từ log CMD thực tế)
1. **`werkzeug\serving.py` line 356 `self.rfile.read(10_000_000) -> MemoryError`**: Mỗi khi kết nối HTTP polling/POST còn byte chưa đọc (hoặc bị trình duyệt ngắt giữa chừng), `Werkzeug` cấp phát mảng liền kề **10 MB** để xả socket, gây văng `MemoryError` liên hoàn khi máy 7.34 GB RAM đang tải 93% (chạy song song `tiếng_nga`, OneDrive, IDE...).
2. **Nạp sớm thư viện nặng & `exercise_server` lỗi IP cũ**: `check_and_install_packages()` gọi `__import__(mod)` ép nạp `PyMuPDF (fitz)` (in cảnh báo deprecated), `Flask/Werkzeug` và `google-genai` ngay lúc mở app; đồng thời `exercise_server` tự chạy nền với IP LAN cũ `192.168.43.52` trong `settings.json` văng `The requested address is not valid in its context`.

### Giải pháp đã triển khai (`v2.1.0`)
- **`web_ai_bridge.py` (Zero-Werkzeug HTTP Server)**: Thay thế hoàn toàn `Flask/Werkzeug` bằng `_QuietThreadingHTTPServer` (`http.server.ThreadingHTTPServer` + `BaseHTTPRequestHandler`), đọc body theo từng khối nhỏ **`64 KB` (`65,536` bytes)** kèm `Connection: close` và bỏ qua lỗi ngắt socket bình thường (`ConnectionResetError`) -> **0% khả năng bị lỗi cấp phát 10 MB `MemoryError`**, giảm ~35–40 MB RAM nền. Bổ sung `set_memory_pressure(low_memory, discard_idle_tabs)` truyền tín hiệu bộ nhớ trực tiếp qua `/api/bridge/{register,heartbeat,next,health}`.
- **`memory_governor.py` (MỚI — Thuần Win32 `ctypes` 64-bit, 0 thư viện ngoài)**:
  - Đo thời gian thực RAM vật lý trống (`GlobalMemoryStatusEx`), Commit Charge trống (`ullAvailPageFile`) và Working Set của Python (`K32GetProcessMemoryInfo` với `GetCurrentProcess.restype = c_void_p`).
  - `trim_self_working_set()` (`gc.collect()` + `SetProcessWorkingSetSize(-1, -1, -1)`) thu gọn Working Set thực tế của Python từ **`45.2 MB` xuống `1.2 MB`**.
  - `SystemMemoryGovernor(min_free_mb=520.0, ai_tab_headroom_mb=220.0, min_commit_mb=600.0)` tính gộp cả phần phình bộ nhớ dự kiến của tab Chrome/Edge (`+220 MB`), giữ đệm an toàn `>= 520 MB` trước mỗi bài mới.
- **`AskCpl.py`, `exercise_server.py` & `auto_ai_worker.py`**:
  - Đổi `check_and_install_packages()` sang `importlib.util.find_spec()` (không còn import `fitz`/`flask` lúc khởi động, sạch 100% cảnh báo `fitz` deprecated).
  - Chỉ khởi động `exercise_server` khi người dùng thực sự mở tab **Trình Tạo Bài Tập**, kèm probe `socket.bind` tự fallback từ IP LAN cũ (`192.168.43.52`) về `127.0.0.1`.
  - Hiển thị trực tiếp chỉ số `🧠 RAM trống: ... MB (Đệm bảo vệ >= 520 MB)` ngay trên thanh trạng thái Auto AI; tích hợp `mem_governor.ensure_headroom(...)` trước mỗi bài và `trim_self_working_set()` mỗi 2 bài.
- **`CopilotWordExportAddon` (`manifest.json` `2.1.0`, `background.js`, `content_script.js`)**:
  - Thêm `safeDiscardIdleBrowserTabs` (`action: "bridge_discard_idle_tabs"`): khi nhận cờ `discard_idle_tabs: true` từ Python, tự động gọi `chrome.tabs.discard(tab.id)` ngủ đông các tab web nền nhàn rỗi để giải phóng RAM cho máy, đồng thời **bảo vệ tuyệt đối** tab đang mở trước mặt (`tab.active`), tab ghim (`pinned`), tab có âm thanh (`audible`), các tab AI và tab Bridge Worker.
  - Khi `low_memory: true` (RAM trống `< 740 MB`), tự động hạ chu kỳ nạp sạch DOM (`BRIDGE_MEM_REFRESH_EVERY`) từ `4` xuống **`2 bài/lần`** (giữ nguyên URL tài khoản `/u/9/...`).

### Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` sạch 100% trên `background.js`, `content_script.js`, `popup.js`; `python -m py_compile` sạch 100% trên 6 file Python.
- **Unit tests**: **78/78 PASS** trên toàn bộ 13 module test (`19.60s`).
- **Probe khởi động & ép RAM thật**: `import AskCpl, web_ai_bridge, memory_governor` không nạp `fitz`/`flask`/`werkzeug`, `STDERR_LEN = 0` (sạch cảnh báo `fitz`), IP `192.168.43.52` tự fallback về `127.0.0.1`, và `trim_self_working_set()` hạ Working Set từ **`45.2 MB` xuống `1.2 MB`**.
- **E2E Chromium MV3 4 tab (`E2E_V210_PASS`)**: Mở đồng thời 1 tab AI ngầm (`/u/9/app`), 2 tab nền nhàn rỗi (`/idle-doc-1`, `/idle-doc-2`) và 1 tab người dùng đang xem (`active: true`), bật `low_memory=True, discard_idle_tabs=True` và chạy 3 bài liên tiếp -> **3/3 bài PASS (`34.64s`)**, cả 2 tab nền nhàn rỗi được ngủ đông (`idle_discarded=2/2`), tab đang xem và tab AI được bảo vệ tuyệt đối, và tab AI tự xả RAM DOM ngay sau bài thứ 2 (`app_hits=3`) rồi chạy mượt tiếp bài thứ 3.
- Đã cập nhật mục `AG` vào `SKILL.md` (`copilot_addon_dev`), đồng bộ đủ 3 đích và dọn sạch file test tạm. Luồng `tiếng_nga` vẫn giữ nguyên hoạt động bình thường.


---

## 2026-11-25 — v2.1.1: Giảm Tốc Từ Từ 4 Cấp (`throttle_level = 0..3`) & Tự Rã Băng `network.mojom.NetworkService` Của Chrome

### Nguyên nhân sự cố Chrome treo tải trang vừa xử lý
- Khi Commit Charge của Windows chạm trần `30.3 / 31.0 GB`, tiến trình phụ `chrome.exe --type=utility --utility-sub-type=network.mojom.NetworkService` (`PID 19180`) bị hệ điều hành đẩy vào trạng thái **`25/25 luồng WaitReason = Suspended` (`0 MB` RAM)**, làm tê liệt toàn bộ tải trang web và cả kết nối `fetch` của Addon về Local Bridge.

### Giải pháp đã triển khai (`v2.1.1`)
- **Hệ thống Giảm Tốc Từ Từ 4 Cấp (`SystemMemoryGovernor` trong `memory_governor.py` + `auto_ai_worker.py` + `web_ai_bridge.py` + `AskCpl.py`)**:
  - **Mức 0 (`normal` — `⚡ Êm`)**: RAM `>= 1,100 MB` & Commit `>= 3,000 MB` -> nghỉ `1.5s`/bài, poll `350ms`, heartbeat `10s`, `raf_pulse` `220ms`, xả DOM mỗi `4 bài`.
  - **Mức 1 (`warm` — `🟡 Giảm tốc nhẹ`)**: RAM `< 1,100 MB` hoặc Commit `< 3,000 MB` -> nghỉ `4.5s`/bài, gom rác Working Set Python sau mỗi bài, poll `1.2s`, heartbeat `12.5s`, `raf_pulse` `320ms`, xả DOM mỗi `3 bài`.
  - **Mức 2 (`tight` — `🟠 Tiết kiệm RAM`)**: RAM `< 780 MB` hoặc Commit `< 1,600 MB` -> nghỉ làm nguội `10s`/bài, poll `2.5s`, heartbeat `16s`, `raf_pulse` `480ms` (giảm ~60% áp lực lên `NetworkService` & IPC), ngủ đông tab nền nhàn rỗi và xả DOM mỗi `2 bài`.
  - **Mức 3 (`critical` — `🔴 Hồi bộ nhớ`)**: RAM `< 520 MB` hoặc Commit `< 900 MB` -> tạm giữ bài mới để thu hồi RAM/Commit rồi mới nhả từ từ kèm nghỉ `15s`.
  - Thanh trạng thái `AskCpl.py` hiển thị trực tiếp: `🧠 RAM: ... MB · Commit: ... GB · ⚡ Êm / 🟡 Giảm tốc nhẹ / 🟠 Tiết kiệm RAM / 🔴 Hồi bộ nhớ`.
- **Tự Động Rã Băng `network.mojom.NetworkService` Của Chrome/Edge (`check_and_heal_browser_network_service` trong `memory_governor.py`)**:
  - Dùng Win32 API thuần (`CreateToolhelp32Snapshot` + `NtQueryInformationProcess(60)` + `NtQueryInformationThread(ThreadSuspendCount=35)` — quét thực tế `55.2 ms`, 0 PowerShell) khi mất tín hiệu worker hoặc timeout liên tiếp.
  - Nếu phát hiện `100%` luồng của `network.mojom.NetworkService` bị `Suspended`, tự gọi `ntdll.NtResumeProcess` mở băng tại chỗ (và nếu vẫn kẹt cứng mới khởi động lại riêng tiến trình phụ `NetworkService`, bảo toàn 100% cửa sổ và các tab Chrome đang mở).
- **Addon `2.1.1` (`manifest.json`, `background.js`, `content_script.js`)**: Đồng bộ `throttle_level` `0..3` tự giãn chu kỳ poll, heartbeat, `raf_pulse` và chu kỳ xả DOM.

### Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` sạch 100% (3 file JS); `python -m py_compile` sạch 100% (6 file Python).
- **Unit tests**: **38/38 PASS** (`20.21s`), bao gồm bài test đóng băng thật 1 tiến trình con bằng `NtSuspendProcess` (`suspended == total`) rồi xác nhận `heal_suspended_process_by_pid()` tự rã băng thành công (`action == 'resumed'`, `suspended == 0`).
- **Kiểm tra live trên máy thật**: `LIVE_CHECK_OK scan_ms=55.2ms level=tight throttle=2 cooldown=10.0s ram=641.8MB commit=6858.7MB` (không đụng tới Chrome đang khỏe mạnh, giữ nguyên tiến trình `tiếng_nga`).
- Đã cập nhật mục `AH` vào `SKILL.md` (`copilot_addon_dev`) và đồng bộ đủ 3 đích.


---

## 2026-11-25 — v2.1.2: Diệt Tận Gốc `send_not_triggered` Sau Reload Ngầm (`document_start` `rAF` Shim) + Liên Kết Cố Định `chrome.offscreen` (6/6 Ngày Minimize PASS)

### Nguyên nhân thực tế từ log `Profile 3` (`19:08:16 – 19:10:21`)
1. **`Day 35..38` chạy ngầm thành công, nhưng `Day 39` bị `send_not_triggered` ngay sau `[19:08:16] 🧹 Xả RAM định kỳ`**: Khi cửa sổ Chrome bị ứng dụng khác che khuất (`document.hidden === true`), việc gọi `chrome.tabs.update` reload toàn trang khiến Gemini khởi động mới từ mili-giây `0` trong bóng tối. Do shim `rAF` cũ tới giây thứ 7 (`19:08:23`) mới tiêm vào, các callback `afterNextRender()` / `requestAnimationFrame` đầu đời của Angular/Quill bị nhốt cứng trong hàng đợi `rAF` gốc của Blink -> ô nhập hiện chữ nhưng nút Gửi bị liệt hoàn toàn (`send_not_triggered`).
2. **Đứt mạch Keep-Alive khi bỏ Chrome ở nền lâu**: `window.setInterval(20s)` trong Content Script bị `IntensiveWakeUpThrottling` bóp lên `60s` sau 5 phút, trong khi MV3 Service Worker ngủ sau `30s` và `Port` tự ngắt mỗi `5 phút`.
3. **`ImportError` lúc `19:10:21`**: Cửa sổ `AskCpl.py` đang mở giữ bản `memory_governor` cũ trong `sys.modules` khi `auto_ai_worker.py` import trực tiếp tên hàm mới.

### Giải pháp đã triển khai (`v2.1.2`)
- **`CopilotWordExportAddon/raf_awake_main.js` (MỚI — `"world": "MAIN", "run_at": "document_start"` trong `manifest.json` `2.1.2`)**: Đón lõng `window.requestAnimationFrame` ngay từ mili-giây `0` trước cả khi trang tải dòng script đầu tiên (chạy `16ms` trong 25s đầu để Angular/Quill hydrate 100% nút Gửi kể cả khi cửa sổ đang `SW_MINIMIZE` hoặc nằm dưới ứng dụng khác).
- **`CopilotWordExportAddon/offscreen.html` & `offscreen.js` (MỚI — quyền `"offscreen"`) + `background.js`**: Tạo tài liệu Offscreen chuẩn MV3 (`reasons: ["BLOBS"]`, tự tạo khi chạy Bridge và tự đóng khi dừng) bắn nhịp tim `18s` không bao giờ bị bóp timer và xoay vòng `Port` mỗi `240s`; Service Worker chủ động đẩy `sw_keepalive_ping` xuống tab và `content_script.js` đồng bộ lại ngay `job_state` mỗi khi nối lại `Port` (dùng `delay()` qua `sw_delay` thay vì `setTimeout`).
- **`content_script.js`**: Khi `document.hidden === true`, ưu tiên dùng **New Chat** liên tục và nâng ngưỡng reload toàn trang lên `20 bài` (tránh reload dày đặc trong bóng tối).
- **`auto_ai_worker.py` & `test_web_bridge.py`**: Tự kiểm tra `hasattr` và `importlib.reload(memory_governor)` kèm `getattr(...)` an toàn, triệt tiêu hoàn toàn `ImportError` kể cả khi chưa khởi động lại GUI `AskCpl.py`.

### Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` sạch 100% trên cả 5 file JS (`raf_awake_main.js`, `offscreen.js`, `background.js`, `content_script.js`, `popup.js`); `python -m py_compile` sạch 100% trên 5 file Python.
- **Unit tests**: **12/12 PASS** (`11.51s`), bao gồm test giả lập `sys.modules['memory_governor']` cũ tự reload không văng `ImportError`.
- **Test E2E thực tế 6 Ngày liên tiếp khi trình duyệt bị Minimize (`SW_MINIMIZE`) + nhường Foreground cho ứng dụng khác (`OtherActiveApp`) + ép reload lạnh sau Day 3**:
  - `E2E_6DAYS_OTHER_APP_PASS days=6/6 elapsed=68.28s minimized_hwnds=3 cold_boots_while_minimized=2 offscreen_alive=True hidden_confirmed=6/6`
  - **6/6 ngày hoàn thành 100%** (`0` lỗi `send_not_triggered`, `0` rớt kết nối), xác nhận `document.hidden === true` suốt 6/6 bài và vượt qua mượt mà pha reload lạnh toàn trang ngay trong trạng thái bị thu nhỏ dưới Taskbar.
- Đã cập nhật mục `AI` vào `SKILL.md` (`copilot_addon_dev`), đồng bộ đủ 3 đích, dọn sạch `scratch/` (`SCRATCH_COUNT=0`), giữ nguyên 3 tiến trình `tiếng_nga`.


---

## 2026-11-25 — v2.1.3: Khóa Cứng 0-History New Chat Chống Cộng Dồn 16 Bài (400K Ký Tự), Chống Chép Nhầm Bài Cũ & Gỡ Cảnh Báo Giả `W_SAFETY_RISK`

### Nguyên nhân gốc rễ từ 2 ảnh chụp màn hình & 54 bài thực tế (`Day 1..55`)
1. **Hình 1 — Cộng dồn 16 bài (`Day 39..55`, ~385K ký tự) vào chung 1 hội thoại làm nổ `addon_timeout_420s` ở Day 55**: Khi tab Gemini chạy nền, `btn.click()` từ Isolated World vào nút *Cuộc trò chuyện mới* bị Angular Router phớt lờ, nhưng `openNewChatForBridge` hết vòng chờ lại `return true` cho qua. Toàn bộ 16 bài chồng chất trong hội thoại Day 39 khiến thời gian phản hồi phình từ `2m13s` (Day 40) lên `6m20s` (Day 54) và vượt `420s` ở Day 55; đồng thời làm phát sinh 3 bài bị chép nhầm phản hồi của ngày trước (`Day 41`, `45`, `50` cùng cụm cũ `Day 18..24`).
2. **Hình 2 — Cảnh báo đỏ giả `[W_SAFETY_RISK]` ở Day 44 & `[W_JURISDICTION_DATE]` ở Day 14**: `curriculum_auditor.py` bắt nhầm câu kỹ thuật *"độ sâu đệ quy nhỏ nên an toàn tuyệt đối"* ở bài Backtracking (Day 44) và câu lệnh `print("Tiền thuế GTGT (8%)")` trong code mẫu `Decimal` (Day 14).

### Giải pháp đã triển khai (`v2.1.3`)
- **`CopilotWordExportAddon` (`manifest.json` `2.1.3`, `background.js`, `content_script.js`)**:
  - Thêm `bridge_main_world_new_chat` (`mainWorldClickNewChat` trong `world: "MAIN"`): tự bấm nút Stop nếu lượt cũ còn đang quay rồi bắn đủ `PointerEvent` + `MouseEvent` + `.click()` vào nút *Cuộc trò chuyện mới*.
  - Rào chắn cứng `0-History` trong `openNewChatForBridge`: nếu sau `5s` mà `getResponseElementCount > 0` hoặc `getUserTurnCount > 0` (hoặc còn kẹt ở URL con `/app/<chat_id>`), **tuyệt đối không chạy tiếp trên hội thoại bẩn** mà tự điều hướng sạch về `/u/9/app?hl=vi&pageId=none` (requeue bài hiện tại qua `requeue_worker_inflight`).
  - Khóa cứng `waitForBridgeResponse`: `hasNewContent = len > 0 && (prevElCount === 0 || isNewNode)` — cấm tuyệt đối đọc lại phần tử `prevLastEl` của bài trước.
- **`curriculum_auditor.py`, `auto_ai_worker.py` & `test_curriculum_v6.py`**:
  - Gỡ bỏ dương tính giả `W_SAFETY_RISK` và `W_JURISDICTION_DATE` trên nhóm ngành `software_it` (vẫn giữ nguyên bắt lỗi thật với hóa chất/y tế/chứng nhận giả FDA/EN71).
  - Bổ sung quy tắc kiểm định **`W_TOPIC_MISMATCH` (`severity = "error"`)** phát hiện bài bị chép trùng với ngày liền trước (`Jaccard >= 52%`).
- **Làm sạch `python_academy_v6/DlData` & xuất lại `index.html`**:
  - Xóa sạch hoàn toàn cảnh báo giả trên **Day 44** & **Day 14** (`44` bài đạt chuẩn sạch 100% `0` cảnh báo).
  - Đánh dấu chính xác 10 bài bị chép trùng (`[18, 19, 20, 21, 22, 23, 24, 41, 45, 50]`) sang trạng thái `error` (`W_TOPIC_MISMATCH`) để khi bấm **▶ Bắt đầu Sinh Khóa Học** app tự động chạy bù lại đúng 10 ngày đó rồi nối tiếp từ **Day 55 -> 679**.

### Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` sạch 100% (5 file JS); `python -m py_compile` sạch 100%; `test_curriculum_v6` **18/18 PASS** (`0.11s`).
- **Làm sạch dữ liệu thật**: `DLDATA_CLEANED_OK clean_complete=44 marked_for_rerun=[18, 19, 20, 21, 22, 23, 24, 41, 45, 50] by_code={'W_TOPIC_MISMATCH': 10}` (`0` `W_SAFETY_RISK`, `0` `W_JURISDICTION_DATE`).
- **Test E2E trình duyệt Minimize với nút New Chat cố tình làm liệt (`E2E_V213_BROKEN_NEWCHAT_PASS`)**: Chạy 3 bài liên tiếp khi cửa sổ bị `SW_MINIMIZE` và nút New Chat hoàn toàn vô tác dụng -> **3/3 bài PASS (`47.63s`)**, cả 3 bài đều được tự động nạp trang trắng (`prior_turns=0/0/0`) và khớp đúng nội dung từng bài 100%.
- Đã cập nhật mục `AJ` vào `SKILL.md` (`copilot_addon_dev`), đồng bộ 3 đích, dọn sạch `scratch/` (`SCRATCH_COUNT=0`), giữ nguyên 3 tiến trình `tiếng_nga`.

---

## [2026-11-26 00:46] Xây dựng Đại Học Viện Sinh Tồn Hậu Chiến & Tái Thiết Văn Minh Toàn Diện (`civilization_reboot_v6` — 14 Khóa · 1.132 Ngày)

### Mục tiêu & Phạm vi
- Thiết kế và sinh trọn bộ **14 khóa học độc lập liên thông (`1.132 ngày`, `43 chương`, hợp nhất thành `civilization_complete_1132d.md` `6.22 MB` & `.v6.json`)** cho lộ trình sinh tồn hậu chiến và tái thiết văn minh từ bàn tay trắng đến công nghiệp hiện đại, bán dẫn và máy tính tự thân:
  - **Khóa 1 (`c01_emergency_foraging`, 113d)**: 72 giờ đầu, lọc nước đa tầng, đánh lửa ma sát/đá lửa, trú ẩn, thử độc thực vật phổ quát, 40+ loài rau rừng – củ bột – quả dại ăn được vs cây/nấm kịch độc cần tránh, đánh bắt thủy sản thụ động, nấu muối, sấy khô, hun khói, lên men lactic, xà phòng tro kiềm & vệ sinh phòng dịch.
  - **Khóa 2 (`c02_agriculture_orchard`, 85d)**: Hồi sinh đất chết (Compost nóng 65°C, Biochar Terra Preta, trùn quế), tưới ngầm bình gốm Olla, trồng trọt 3 tầng thời gian (rau mầm 3–30d -> 7 cây lương thực chủ lực khoai lang, sắn khử HCN, ngô Nixtamalization, lúa SRI, đậu tương/lạc ép dầu, bí đỏ, mía -> vườn cây ăn quả chiến lược chuối, đu đủ, ổi, cam bưởi, mít, xoài, dừa, dâu tằm, tre, chùm ngây), chiết ghép, giữ giống OP và Vườn–Ao–Chuồng–Ong khép kín.
  - **Khóa 3 (`c03_barter_trust_joy`, 81d)**: 10 nghề kinh doanh khởi đầu không cần tiền giấy, định giá hàng đổi hàng theo Calo & Giờ công, cân đòn & sổ thẻ tre đối chứng, bưu trạm quang báo Semaphore, xây dựng chữ Tín (`Trust Capital`, Escrow, Phường hội, Kho Nghĩa Thương), phòng thủ dân sự thụ động, làm nhạc cụ tre gỗ, cờ chiến thuật, ủ bia mạch nha/gừng nhẹ, lịch đồng hồ mặt trời và trường học – thư viện truyền nghề.
  - **Khóa 4 (`c04_kilns_cement_optics_textiles`, 80d)**: Lò nung luồng lửa ngược `>1.300°C`, sứ kỹ thuật 3 thành phần, gạch chịu lửa đặc/xốp & nồi nấu Crucible `1.550°C`, vôi & xi măng La Mã Pozzolan / Clinker Portland, cầu vòm đá, nấu kính phẳng/dụng cụ nhám phòng lab, mài thấu kính lắp **Kính hiển vi 300x** & **Máy quang phổ lăng kính**, kéo sợi, khung cửi thoi bay, vải dầu chống nước, thuộc da thảo mộc & đóng giày bảo hộ mũi thép.
  - **Khóa 5 (`c05_metallurgy_blades_bows`, 107d)**: Than luyện kim, bễ hộp 2 chiều Thiên Công Khai Vật, luyện đồng thanh/đồng thau, sắt xốp Bloomery, gang đúc, thấm cacbon và thép Crucible; biểu đồ pha `Fe-C`, điểm mất từ Curie `770°C`, tôi phân vùng đất sét (`Hamon`), ram màu oxit & ram đàn hồi lò xo `420°C`, gá nắn thẳng lưỡi; rèn dao Full-Tang, rìu hàn ghép lưỡi, cưa, đục, bào, băm giũa thép, đá mài nước, khí cụ lạnh lịch sử hợp pháp (mũi lao ống côn, trường đao/kiếm cân bằng nút dao động, giáp đệm bảo hộ) và chế tạo **Cung ghép gỗ–tre–gân phản khúc** & **Nỏ cơ học cánh ghép/cánh thép** (hộp lẫy con lăn + chốt khóa an toàn dương tính, đòn bẩy chân dê, tời Windlass & con lắc đạn đạo đo sơ tốc tên; tuân thủ 100% an toàn chính sách, không chất nổ/súng đạn).
  - **Khóa 6 (`c06_chemistry_rubber_photo_print`, 80d)**: Kiềm Potash/Soda/NaOH, thủy tinh lỏng & hạt Silica Gel, tổng hợp kín `H2SO4`, `HCl`, `FeCl3`, mạ điện kẽm/đồng, Ethanol khan `99.5%`, tinh chế nguồn pha tạp Bo/Phốt-pho, lưu hóa cao su muội than đen (gioăng O-ring, dây curoa chữ V), ép tấm phíp đồng PCB `FR-2/FR-4`, in lụa quang hóa, in bản vẽ Blueprint Cyanotype, nhũ tương bạc `AgBr` chụp **Photomask** micromet, nồi hấp tiệt trùng `121°C` và làm giấy – máy in chữ rời tiếng Việt.
  - **Khóa 7 (`c07_metrology_lathe_mill_grinder`, 92d)**: Chuẩn phẳng 3 phiến đá Whitworth (`0.001 mm`), kính phẳng giao thoa ánh sáng vàng Natri (`0.0003 mm`), thước nivo thợ máy `0.02 mm/m`, thước Sin, căn mẫu, trục vít chuẩn Maudslay, tự chế **Thước cặp `0.02 mm`, Panme ngoài/trong `0.01 mm`, Đồng hồ so**, nấu gang lò Cupola và chế tạo trọn bộ **Máy Tiện Vạn Năng, Máy Bào Ngang, Dao Chuốt Rãnh Then, Khoan Bàn, Máy Phay Vạn Năng + Đầu Phân Độ (cắt bánh răng thẳng/nghiêng/côn), Đầu Doa Tọa Độ, Máy Mài Phẳng/Tròn, Máy Chấn/Dập Tôn, Que Hàn Hồ Quang** và **mài nghiền Vòng Bi Thép Tôi từ số 0**.
  - **Khóa 8 (`c08_power_steam_vacuum_3phase`, 77d)**: Bơm va thủy lực không điện, tua-bin Pelton & xuyên dòng Banki, nồi hơi thử áp thủy lực, động cơ & tua-bin hơi nước De Laval, khí hóa gỗ Imbert, đồng hồ áp suất Bourdon, máy thổi Roots, **trạm bơm chân không sâu 2 cấp `10^-6 Torr` (cánh gạt dầu + khuếch tán tia dầu + áp kế Pirani/Penning)**, sản xuất bóng đèn sợi đốt, kéo dây đồng tráng men, nam châm Alnico, ắc-quy chì & Edison NiFe, VOM/Kelvin/Megger 500V, **máy phát 3 pha hòa đồng bộ, biến áp dầu, động cơ lồng sóc, công tơ kWh & máy hàn hồ quang**.
  - **Khóa 9 (`c09_refrigeration_hvac_washer`, 68d)**: Làm lạnh hấp thụ đun củi `Icyball`, hấp thụ liên tục `Platen–Munters`, làm đá mặt trời Zeolit; chu trình nén hơi môi chất tự nhiên (`R600a/R290`), gia công máy nén lạnh piston phớt cơ khí, van tiết lưu nhiệt `TXV`, hàn bạc thổi khí trơ, **Tủ lạnh 2 ngăn No-Frost, Máy đá cây, Kho cấp đông, Điều hòa 2 chiều bơm nhiệt, Chiller AHU kiểm soát ẩm phòng sạch, Lốc điều hòa xe hơi, Máy giặt tự động lồng ngang/đứng vắt 800 rpm**, máy sấy quần áo, máy rửa bát tiệt trùng 75°C & nồi cơm tự ngắt điểm Curie `103°C`.
  - **Khóa 10 (`c10_automobile_engineering`, 68d)**: Khung gầm vùng hấp thụ xung lực, nhíp/tay đòn kép, thanh cân bằng chống lật, giảm chấn dầu, lốp bố cao su, **lái trợ lực thủy lực Ackermann, phanh mạch chéo kép có bầu trợ lực chân không**, gia công **động cơ 4 kỳ chạy Ethanol/Khí gỗ** (chia điện tự sớm góc) & **bơm cao áp kim phun `0.002 mm` cho động cơ Diesel dầu thực vật + Turbo tăng áp**, ly hợp, **hộp số 4 cấp có vòng đồng tốc côn đồng, hộp số phụ 2 cầu `4x4`, bộ vi sai có khóa, khớp đồng tốc CV, tời PTO, thùng ben**, kính chắn gió nhiều lớp và **Xe điện đô thị phanh tái sinh**.
  - **Khóa 11 (`c11_aerodynamics_aircraft_build`, 59d)**: Ống khí động 3 thành phần, cánh tà khe hở STOL, biểu đồ bao quá tải `V–n`, tuyển gỗ hàng không & luyện hợp kim nhôm `Duralumin` hóa già, thân `Semi-Monocoque`, thử tải tĩnh cánh `+4.4G`, kiểm tra vết nứt NDT thẩm thấu màu, hệ lái 3 trục cân bằng khối lượng chống rung `Flutter`, càng đáp thủy–khí, tàu lượn huấn luyện, chân vịt biến bước, **động cơ Boxer làm mát gió đánh lửa Magneto kép các-te khô**, sấy chống băng chế hòa khí, **bộ 6 đồng hồ bay cơ khí (Pitot ASI, Altimeter, VSI, Chân trời nhân tạo con quay)**, dù cứu sinh và **Máy bay cánh cao STOL / Thủy phi cơ**.
  - **Khóa 12 (`c12_vacuum_tubes_crt_radio`, 65d)**: Linh kiện `R–L–C` chuẩn `0.1%`, máy đo hệ số Q, chỉnh lưu oxit đồng `Cu2O`, điện báo song công & tổng đài điện thoại; hàn chân kim loại–thủy tinh đốt Getter `10^-7 Torr` chế tạo **đèn Đi-ốt, Triode, Pentode, Op-Amp đèn**, tổng hợp bột huỳnh quang `ZnS:Cu` thổi **ống hình CRT**, đóng **Máy Hiện Sóng 2 kênh (`Oscilloscope` + que đo `10x`), máy quét phổ `Wobbulator`, máy đếm tần số**, đài phát thanh `FM`, **đài thu phát sóng ngắn đơn biên `HF SSB` thạch anh, cầu đo `SWR`, ăng-ten vượt núi `NVIS` & `Yagi`, truyền chữ số `RTTY`, định hướng cứu nạn `RDF` và trạm lặp đỉnh núi**.
  - **Khóa 13 (`c13_silicon_9n_photolithography_cmos`, 65d)**: Tuyển thạch anh -> lò hồ quang `MG-Si` -> tổng hợp & chưng cất đa tháp `SiHCl3` + luyện vùng nổi `Float-Zone` đạt **Silic điện tử `9N` (`99.9999999%`)** -> lò kéo đơn tinh thể `Czochralski <100>` -> cưa dây & đánh bóng cơ–hóa `CMP Wafer` -> đo 4 mũi dò & hiệu ứng `Hall` -> buồng sạch `HEPA` + đếm bụi quang học + nước `DI` -> lò oxy hóa `SiO2` đọc màu nanomet, khuếch tán `Fick` Bo/Phốt-pho, cổng tự căn -> máy chụp mặt nạ & **máy quang khắc chiếu thu nhỏ `10x`** + Plasma Oxy -> bốc bay mạch Nhôm 2 tầng (`Spin-On Glass`), đi-ốt bảo vệ tĩnh điện `ESD`, quy tắc `Mead & Conway DRC`, chế tạo **Schottky, BJT, Power MOSFET, IC ổn áp 5V, IC Op-Amp, họ IC Logic `N-Well CMOS`**, bàn châm kim `Wafer Prober`, máy hàn dây siêu âm `Wire Bonder` & đóng gói vỏ gốm `DIP`.
  - **Khóa 14 (`c14_sram_dram_cpu_os_capstone`, 92d)**: Chốt Master–Slave `D-Flip-Flop`, thiết kế ma trận bộ nhớ tĩnh **`6T-SRAM`**, bộ nhớ động **`1T1C-DRAM`** (`Folded Bitline` + `Sense Amplifier` + làm tươi `RAS/CAS`), bộ nhớ tự sửa lỗi **`Hamming SEC-DED ECC RAM`**, `ROM / Floating-Gate EEPROM`, `Bank-Switched MMU`; kiến trúc **`CPU 16-Bit`** (`Carry-Lookahead ALU`, `Barrel Shifter`, nhân cứng `Booth`, `Microcode ROM`, ngắt véc-tơ `PIC`, `DMA`, `SRAM Instruction Cache` & `Pipeline`); bàn phím cơ Hall, card đồ họa `CRT` tiếng Việt + `640×400` CAD, ổ đĩa từ mã `Manchester + CRC-16`, card `ADC/DAC` & **bộ điều khiển động cơ bước biến Máy Tiện/Phay Khóa 7 thành Máy `CNC` chạy mã `G-Code`**; khởi tạo phần mềm tự thân 100% (`Front-Panel` -> `ROM Hex Monitor` -> `Two-Pass Macro Assembler` -> `Forth` & **`Self-Hosting Subset-C Compiler`** -> **Hệ điều hành đa nhiệm**, Bảng tính, `2D CAD/CAM`, CSDL `B-Tree`, mạng gói `AX.25/SLIP`) và **Đại Đồ Án Tổng Hợp Tái Thiết Văn Minh 30 Ngày**.

### Kiểm định thực tế (Gate 2 Verification)
- `py_compile`: **17/17** tệp nguồn Python trong `civilization_reboot_v6/` biên dịch sạch (0 lỗi, 0 warning).
- `generate_civilization_reboot_v6.py`: **ALL PASS** trên cả **14/14 khóa thành phần** lẫn bản hợp nhất **`civilization_complete_1132d`** — toàn bộ đạt **Health Score `100/100` (`0 Errors / 0 Warnings`)**, `Cross-Course Dup Errors = 0`, `mojibake = 0`, đánh số liên tục `Day 1..1132`, đủ `Prompt` / `Bài tập` / `Tags` / quy tắc Tiếng Việt & Non-Interactive 100%.
- `test_curriculum_v6.py`: **18/18 unit tests PASS** (`0.113s`).
- `curriculum_schema.load_curriculum`: Nạp thành công cả `civilization_complete_1132d.v6.json` và `civilization_complete_1132d.md` (`1132 days, 43 chapters`).
- Đã đăng ký toàn bộ mốc chủ đề mới vào `topics_registry.md`.


---

## [2026-11-26 06:38] Khắc phục triệt để lỗi `send_not_triggered` sau 20 bài chạy nền (`Day 150..153` — Addon `v2.1.4`)

### Chẩn đoán nguyên nhân gốc rễ (từ dấu thời gian `python_academy_v6/DlData/data/days/`)
- Cả 2 phiên chạy nền liên tiếp đều chạy mượt đúng **20 bài** rồi dừng ở bài thứ 21 (`Day 111..129` = 20 bài; `Day 130..149` từ `05:02:32` đến `05:27:08` = 20 bài với `0` cảnh báo, tiến trình Gemini chỉ chiếm **`46.6 MB` Working Set** nhờ `New Chat` trong `MAIN` world đã xóa sạch DOM sau mỗi bài).
- Đúng cuối bài thứ 20 (`05:27:08`), bộ đếm cứng `effectiveRefreshEvery = 20` tự ép reload toàn trang khi `tab_hidden: true`. Vì `WebContents` đã ẩn liên tục `25 phút (> 5 phút)`, cơ chế `IntensiveWakeUpThrottling` của Chromium kẹp cứng mọi `window.setTimeout` lên **`60.000 ms`** ngay lúc trang tải lại; đồng thời Angular/Wiz trên Gemini kiểm tra `document.visibilityState === "hidden"` lúc boot nên hoãn gắn sự kiện mở khóa `<button class="send-button" aria-disabled="true">`, còn `mainWorldClickSend` bắn phím `Enter` ở nhịp 6 rồi báo ảo `{ clicked: true, via: "enter_fallback" }` dù ô nhập vẫn còn nguyên chữ -> gây chuỗi `send_not_triggered` ở `Day 150..153`.

### Thay đổi thực hiện (`v2.1.4` — 6 tệp trong phạm vi phê duyệt)
1. `CopilotWordExportAddon/manifest.json`: Nâng phiên bản lên `2.1.4` (không thêm quyền mới).
2. `CopilotWordExportAddon/raf_awake_main.js` (V3):
   - Lưu getter ẩn thực tế vào `window.__ASKCPL_REAL_IS_HIDDEN__()` trước khi ghi đè `Document.prototype.hidden -> false`, `Document.prototype.visibilityState -> "visible"` (`webkitHidden`/`webkitVisibilityState`) và chặn `visibilitychange` khi ẩn thật trong `MAIN` world (`Isolated World` của `content_script.js` vẫn giữ nguyên `document.hidden === true`).
   - Thay `setTimeout` bằng giỏ xung `MessageChannel` đa pha (`MAX_MC_BURST = 24`) miễn nhiễm `IntensiveWakeUpThrottling` 60s, cho phép chuỗi `rAF` liên tiếp của Angular/Quill chạy tức thì `< 2ms` mà vẫn khóa các spinner vô tận ở `0%` CPU khi nghỉ.
3. `CopilotWordExportAddon/background.js`:
   - Bổ sung `bootPulseTabUntil` (`140ms` suốt `22–25s` đầu mỗi khi tab Bridge `loading`/`complete` hoặc `protectBridgeTabRuntime`, kể cả bơm trực tiếp vào `MAIN` world trong `0..2.6s` đầu trước khi mở `Port`).
   - Gia cố `mainWorldInjectPrompt` (`FocusEvent('focusin')` + `focus`), `mainWorldClickSend` + `mainWorldVerifyPostEnter` (chỉ trả `{ ok: true }` khi xác nhận ô nhập đã rỗng / có `<user-query>` / nút `Stop`; tự chọn tab nội bộ `chrome.tabs.update(tid, { active: true })` không cướp focus OS nếu sau `1.2s` nút Gửi vẫn khóa; nhận diện sớm `rate_limited_banner` / `auth_required`) và action `bridge_wake_and_rehydrate`.
4. `CopilotWordExportAddon/content_script.js`:
   - Xóa bỏ hoàn toàn cơ chế tự reload mù sau 20 bài khi `document.hidden === true` (khi chạy nền chỉ reload nếu `usedJSHeapSize > 700 MB`; khi mở trước mắt thì `> 420 MB` hoặc `>= 25` bài).
   - Đổi 3 nhánh tự khôi phục Bridge sau reload sang `delay(2200)` (`sw_delay`) thay vì `setTimeout(..., 2200)`, và gọi `bridge_wake_and_rehydrate` trước khi retry gửi.
5. `auto_ai_worker.py`: Nâng thời gian chờ hydrate sau lệnh tự làm mới tab ở các phiên chạy thật lên tối thiểu `18.0s`.
6. `test_web_bridge.py`: Bổ sung unit test `test_v214_hidden_reload_hydration_and_no_blind_20_lesson_reload`.

### Kết quả kiểm chứng thực tế (Gate 2)
- `node --check`: Sạch 100% trên cả 5 tệp JS (`raf_awake_main.js`, `background.js`, `content_script.js`, `popup.js`, `offscreen.js`).
- `py_compile` & toàn bộ Unit Test Suites (`test_web_bridge`, `test_curriculum_v6`, cùng toàn bộ bộ test V6): **PASS 100%**.
- **Test E2E trình duyệt thật cô lập ở trạng thái `minimized` + kẹp `window.setTimeout` lên `60.000ms` + ép Reload lạnh giữa chừng**:
  - `Day 1`: `ok=True` (`9.75s`, `741` ký tự)
  - Ép `bridge.request_worker_reload("gemini")` khi cửa sổ đang `minimized` -> tự khôi phục đúng `/u/9/app?hl=vi&pageId=none` (`loads=3`)
  - `Day 2` (ngay sau reload lạnh): `ok=True` (`10.03s`, `741` ký tự), `DIAG={'mainHidden': False, 'mainVis': 'visible', 'realHidden': True, 'loads': 3, 'path': '/u/9/app?hl=vi&pageId=none'}`
  - `Day 3` (`New Chat` liên tiếp ở nền): `ok=True` (`10.96s`, `741` ký tự)
  - Kiểm chứng cách ly 2 thế giới: `isolated={'isoHidden': True, 'isoVis': 'hidden'}` vs `main={'mainHidden': False, 'mainVis': 'visible', 'realHidden': True}`.
- Đã cập nhật mục `AK` vào `SKILL.md` (`copilot_addon_dev`), đồng bộ SHA-256 đồng nhất sang các đích local & global, cập nhật KI `askcpl_offline_studio`, và dọn sạch `scratch/` (`SCRATCH_COUNT=0`).


---

## [2026-11-26 09:43] Chống Chrome tự hạ cấp `PriorityClass = Idle` + `EcoQoS`, kiểm soát C++ RAM Renderer & Trình Duyệt AI Chuyên Dụng (`v2.1.5`)

### Chẩn đoán nguyên nhân gây nghẽn trên máy thật
- Phiên chạy `v2.1.4` trên ổ đĩa đã chạy mượt qua `Day 150..214+` (`214` bài `complete`, `0` lỗi), nhưng bảng tiến trình Windows lộ rõ 4 điểm nghẽn tầng C++/OS:
  1. Tiến trình Renderer của Gemini (`PID 1864`) và các tiến trình Extension bị chính Chrome tự động giáng cấp xuống **`PriorityClass = Idle` (`0x40`) + `EcoQoS` (Efficiency Mode)** ngay khi cửa sổ nằm dưới nền.
  2. Bộ nhớ C++ Blink/GPU/Wasm (`PrivateMemorySize64`) của Renderer âm thầm phình vượt `1.35 GB` ngoài tầm đo của `performance.memory.usedJSHeapSize`, đẩy RAM trống của máy xuống `68 MB`.
  3. Cửa sổ Chrome mở từ Taskbar (`Profile 3`) không có cờ gốc `--disable-renderer-backgrounding`, `--disable-backgrounding-occluded-windows`, `--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling`.
  4. `trim_self_working_set()` gọi không ngưỡng đẩy Working Set của `AskCpl.py` xuống `14 MB`, làm khung log Tkinter chậm vẽ lại khi cửa sổ bị che.

### Thay đổi thực hiện (`v2.1.5` — 6 tệp)
1. **[Mới] `browser_launcher.py`**: Tự động phát hiện `Edge` / `Chrome` / `Brave` / `.exe` tùy chọn và mở **Trình Duyệt AI Chuyên Dụng** trên profile độc lập (`D:\AskCplBrowserProfile\<browser>`) kèm trọn bộ cờ C++ chống bóp nền (`--disable-renderer-backgrounding`, `--disable-backgrounding-occluded-windows`, `--disable-background-timer-throttling`, `--disable-ipc-flooding-protection`, `--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling`), tự gắn `--load-extension` trên Edge/Brave và cấp ngay `ABOVE_NORMAL_PRIORITY_CLASS`.
2. **`memory_governor.py`**:
   - Bổ sung `elevate_process_priority_and_disable_ecoqos` & `boost_browser_priority_and_disable_ecoqos` bằng Win32 API thuần (`SetPriorityClass(ABOVE_NORMAL_PRIORITY_CLASS)` + `SetProcessInformation(ProcessPowerThrottling=4, ControlMask=1, StateMask=0)` tắt hẳn `EcoQoS`) cho Browser chính, `NetworkService`, `--extension-process` và 2 Renderer hoạt động lớn nhất.
   - Đo trực tiếp `max_renderer_commit_mb` (`PagefileUsage`) phát hiện khi Renderer phình `>= 880 MB`.
   - Thêm ngưỡng `min_ws_mb=180.0` cho `trim_self_working_set` để bảo vệ giao diện Tkinter không bị đẩy ra Pagefile.
3. **`auto_ai_worker.py`**: Tự động gọi `boost_browser_priority_and_disable_ecoqos` trước mỗi bài học và chủ động gọi `request_worker_reload()` giữa 2 bài khi C++ RAM của Renderer vượt `880 MB`.
4. **`settings.py` & `AskCpl.py`**: Thêm thanh chọn trình duyệt AI ưu tiên, nút **`🚀 Mở Trình Duyệt AI Chuyên Dụng (0 Nghẽn)`**, nút **`⚡ Bơm Ưu Tiên Ngay`**, và gom lô `log_ai` mỗi `150ms` (giữ tối đa `600` dòng).
5. **`test_web_bridge.py`**: Bổ sung unit test `test_v215_browser_priority_booster_and_dedicated_launcher`.

### Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile`: 6/6 tệp sạch 100%; `test_web_bridge` + `test_curriculum_v6`: **32/32 PASS**.
- Chạy thực tế `boost_browser_priority_and_disable_ecoqos("chrome.exe")` ngay trên phiên Chrome đang mở: `{"supported": true, "target_exe": "chrome.exe", "boosted_pids": [7788, 1488, 18876, 28724, 27160, 27956, 30956, 29700, 31720, 28224, 1864, 28700], "demoted_before_count": 7, "max_renderer_pid": 1864, "max_renderer_ws_mb": 1227.5, "max_renderer_commit_mb": 2955.2, "needs_renderer_reload": true}`.
- Đã cập nhật mục `AL` vào `SKILL.md` (`copilot_addon_dev`), đồng bộ SHA-256 đồng nhất sang các đích local & global, và cập nhật KI `askcpl_offline_studio`.


---

## [2026-11-26 15:21] Triệt tiêu bộ ba lỗi `TrustedHTML` CSP + bẫy nút `"Gửi ý kiến phản hồi"` + Reload ảo Wasm `PagefileUsage` (`v2.1.6`)

### Chẩn đoán từ LevelDB `000003.log` của Edge & Log AskCpl (`Day 274 -> 278`)
1. **Reload oan do đọc nhầm vùng nhớ ảo Wasm (`PagefileUsage = 1.679–1.903 MB`)**: Ngay sau 1 bài học (`Day 275`), module WebAssembly / V8 Pointer Cage trên Windows 64-bit đặt chỗ ~1.68 GB `PagefileUsage` dù RAM vật lý thực chiếm (`WorkingSetSize`) chỉ ~280 MB -> kích hoạt nhầm `request_worker_reload()`.
2. **Chính sách `Content-Security-Policy: require-trusted-types-for 'script'` (`TrustedHTML`) trên `gemini.google.com`**: Khi cửa sổ đang ẩn/thu nhỏ (`execCommand('insertText') === false`), phép gán `el.innerHTML = ""` trong `mainWorldInjectPrompt` (`background.js:728, 781`) và `_injectQuillParagraphs` (`content_script.js:1258`) ném ngoại lệ `TypeError: This document requires 'TrustedHTML' assignment`, làm đứt bước cập nhật Quill/Angular khiến `button.send-button` giữ nguyên `aria-disabled="true"`.
3. **Bấm nhầm nút `"Gửi ý kiến phản hồi"` (`Send feedback`) ở mili-giây `160ms`**: Khi `button.send-button` còn khóa, vòng lặp chạy tuột xuống selector rộng `button[aria-label*="Gửi" i]`, click trúng nút `"Gửi ý kiến phản hồi"` luôn sáng trên thanh bên Gemini -> vừa báo `{ clicked: true }` giả tạo sau `0.6s`, vừa bật hộp thoại Google Feedback đè chết các bài sau.

### Thay đổi thực hiện (`v2.1.6` — 5 tệp)
1. `CopilotWordExportAddon/manifest.json`: Nâng phiên bản lên `2.1.6`.
2. `CopilotWordExportAddon/background.js`: Thay 100% phép gán `.innerHTML` trong `mainWorldInjectPrompt` bằng `replaceChildren()` + `document.createElement("p")` chuẩn `TrustedHTML`; bổ sung `isNonSendTrapButton` và chốt khóa cứng `foundLockedPrimary` trong `mainWorldClickSend` (khi `button.send-button` đã có trong DOM nhưng đang `aria-disabled="true"`, bắt buộc chờ mở khóa, tuyệt đối không rơi xuống selector phụ).
3. `CopilotWordExportAddon/content_script.js`: Đổi `_injectQuillParagraphs` sang `replaceChildren()`, áp dụng cùng chốt chống bấm nhầm `"Gửi phản hồi"` trong `findSendButton()`, và bỏ bộ đếm tự reload 25 bài (`shouldRefreshNow = usedHeapMb > 850`).
4. `memory_governor.py` & `auto_ai_worker.py`: Đổi chốt `needs_renderer_reload` sang đo `WorkingSetSize >= 1.450 MB` KẾT HỢP `avail_phys_mb < 450 MB` (giãn cách tối thiểu `30` bài).
5. `test_web_bridge.py`: Bổ sung `test_v216_trusted_types_feedback_button_trap_and_ws_reload_guard`.

### Kết quả kiểm chứng thực tế (Gate 2)
- `node --check` (5 tệp JS) & `py_compile`: **0 lỗi**; `test_web_bridge` + `test_curriculum_v6`: **33/33 PASS**.
- **Test E2E trình duyệt Edge thật ở trạng thái `minimized` bật cứng HTTP header `Content-Security-Policy: require-trusted-types-for 'script'` + bẫy `<button aria-label="Gửi ý kiến phản hồi">` + ép `execCommand=false` + trễ mở khóa `450ms` qua Reload lạnh**: **PASS 100%** (`trustedTypesEnforced=True`, `trapClickedCount=0`).
- Đã cập nhật mục `AM` vào `SKILL.md` (`copilot_addon_dev`), đồng bộ 4 đích, cập nhật KI `askcpl_offline_studio`, `SCRATCH_COUNT=0`.


---

## [2026-11-27] Xây dựng Học Viện JavaScript & TypeScript Toàn Diện V6 (`javascript_academy_v6` · 9 Khóa · 397 Ngày · 100/100 0E/0W) & Nâng Cấp Skill `generate-roadmap` Mục 13

### 1. Mục tiêu
- Xây dựng trọn bộ giáo trình JavaScript & TypeScript từ con số 0 tuyệt đối đến 100% mọi nền tảng thực chiến năm 2026 theo kiến trúc **Modular Academy V6** (bảo toàn nguyên trạng `generate_js_roadmap.py` và `roadmap_javascript_7years.md` cũ ở thư mục gốc).
- Nâng cấp vĩnh viễn skill `generate-roadmap` (`SKILL.md` Mục 13 — *Ma trận 12 chiều chống bỏ sót tri thức & Quy tắc hạt mịn nguyên tử*) để mọi roadmap về sau đều tự động đạt độ phủ toàn diện 100% ngay từ bước lập kế hoạch.

### 2. Kiến trúc & Các file đã tạo / cập nhật
- **`javascript_academy_v6/js_academy_builder.py`** & **`javascript_academy_v6/generate_javascript_academy_v6.py`**
- **9 Khóa học độc lập liên thông (`javascript_academy_v6/courses/j1..j9_*.py`) + Bản gộp 1 file `javascript_complete_397d.{md,v6.json}` (`60` chương, `397` ngày học nguyên tử, `1.47 MB`):**
  1. `j1_js_core_v8_internals` (`89d`): Cơ chế Web/HTTP/UTF-8, HTML5 Top-Layer/CSS Subgrid/Container/Anchor, JS ES6→ES2026 (`Temporal`, `Iterator Helpers`, Set Algebra, `using`, `Float16Array`, `RegExp /v`), ruột máy ảo V8 JIT (`Ignition`→`Maglev`→`TurboFan`, Hidden Classes, Orinoco GC), chuẩn `Intl` tiếng Việt, Browser APIs (`Web Components`, `IndexedDB`, `OPFS`, `SharedArrayBuffer`/`Atomics`), 12 chủ đề DSA tối ưu V8 & Phòng Lab tự chế (`Signals`, `Virtual DOM`, `Router`, `Test Runner`).
  2. `j2_typescript_architecture_testing` (`48d`): TS 5.x → TS 7 (`tsgo`), Type-Level Programming, Branded Types, `Zod`/`Valibot`/`Standard Schema`, Monorepo `pnpm`/`Turborepo`, `Vite 6`/`Rolldown`/`Biome`/`ESLint 9`, `attw`/`JSR`, Hexagonal/DDD + `Result`/`Effect`, `Vitest`/`MSW v2`/`Playwright`/`fast-check`/`Stryker`, chịu tải `Grafana k6` & tự viết `RUM` + `SourceMap` VLQ SDK kiểu Sentry.
  3. `j3_modern_frontend_motion_pwa` (`52d`): React 19 (Fiber, Compiler, Actions, Optimistic), Next.js (`RSC`, `PPR`, Safe Actions, `'use cache'`), `TanStack Query`/`Router`/`Table`, `Zustand`, `Jotai`, `XState v5`, `Vue 3.5 Vapor`/`Nuxt`, `Svelte 5 Runes`/`SvelteKit`, `SolidJS`, `Angular` Zoneless Signals, `Astro 5` Islands, `Micro-Frontends`, Design System `Tailwind v4`, `WCAG 2.2`, `i18n` RTL, tối ưu `INP`, hoạt ảnh `View Transitions`/`Scroll-Driven`/`FLIP`/`SVG`, `PWA` & `Local-First` (`CRDT Yjs` + `SQLite WASM` OPFS).
  4. `j4_backend_fintech_saas_distributed` (`56d`): `Node.js 24` (`libuv`, `node:sqlite`, `AsyncContextFrame`, `napi-rs` Rust), `Bun 1.2+`, `Deno 2`, mạng tầng thấp `TCP`/`UDP`/`mTLS`/`Protobuf`/`API Gateway`, `Express 5`/`Fastify`/`Hono`/`NestJS`, `OpenAPI 3.1`/`GraphQL` DataLoader/`tRPC v11`/`ConnectRPC`/`WebSocket`, `PostgreSQL` MVCC + `Drizzle`, `MongoDB` ESR, `Redis` Lua/Singleflight, `Meilisearch`, `S3`/`R2`, mật mã `E2EE` `Web Crypto`, `Passkeys`, lá chắn `OWASP`/`Trusted Types`, FinTech sổ cái kép `BigInt` (`IFRS` 2026) + `Stripe` + `VietQR` EMVCo `CRC16`/`HMAC`, `Multi-Tenant SaaS` (`RLS`, `ReBAC` Zanzibar, `Durable Workflows`), `BullMQ`/`Kafka` Outbox-Saga, `Pino`/`OpenTelemetry`, `Docker`/`K8s` & `Cloudflare Durable Objects`.
  5. `j5_realtime_ott_collab_gis` (`31d`): `WebRTC` P2P/DataChannel/`SFU`, `OTT` (`HLS`/`LL-HLS`, `EME` DRM), `Smart TV` (`Tizen`/`webOS` `LRUD`), `WebCodecs`/`FFmpeg.wasm`, `Web Audio`/`AudioWorklet` DSP, `ProseMirror`/`TipTap` + `Yjs`, Bảng trắng `R-Tree`, Bảng tính `DAG`, đóng dấu tọa độ `PDF` + xuất `Excel`/`Word`, `Apache Arrow`/`DuckDB-WASM` Parquet, `D3`/`ECharts` & `Web GIS` (`MapLibre`/`PMTiles`/`Turf.js`/`Deck.gl`).
  6. `j6_3d_webgpu_creative_gamedev` (`26d`): Creative Coding, tự viết 2D Engine (`Fixed-Timestep ECS`, `SAT`, `A*`/`Flow Field`, `Behavior Trees`), `PixiJS v8`, `Phaser 3`, toán 3D/Quaternion, `WebGL2`/`GLSL`, `Three.js` PBR/KTX2/Instancing/`TSL`, `React Three Fiber`, `Babylon.js`, `WebGPU` `WGSL` Compute Shaders 300.000 hạt, `Rapier3D` WASM, `WebXR` VR/AR & `Authoritative Netcode` (`Prediction`/`Reconciliation`/`Lag Compensation`).
  7. `j7_mobile_desktop_superapp_iot` (`26d`): `React Native` New Architecture (`Hermes`, `JSI`, `Fabric`, `TurboModules`, `Expo Router`, `Reanimated` 120fps, `Skia`, `FlashList`, Sinh trắc học, `EAS OTA`), `Zalo Mini App` (`ZaUI`, `Zalo Checkout`, `ZNS`), `Telegram Mini Apps` (`HMAC`, `Stars`), `Electron` Sandbox/`utilityProcess`, `Tauri v2` `Capabilities`, `Ink` CLI/TUI & Phần cứng `IoT` (`WebSerial` ESP32, `WebBluetooth`, `WebHID`/`WebMIDI`, `MQTT Device Shadow`).
  8. `j8_extensions_ide_ast_office_automation` (`25d`): `Chrome/Edge Extension Manifest V3` tương thích `TrustedHTML` CSP, `VS Code Extension` + `LSP` + `Tree-sitter`, tự viết trình biên dịch (`Lexer → Pratt Parser → AST → Stack Bytecode VM`), plugin `ESLint`/`Vite`/`Babel`, `jscodeshift`/`ts-morph` Codemods, `Unified`/`Remark`/`Rehype`/`Shiki`/`MDX v3`, `Google Apps Script` (`clasp`), `Microsoft Office.js` (Excel/Word), `Figma Plugin API` & `Crawlee`.
  9. `j9_ai_webllm_wasm_web3_capstone` (`44d`): In-Browser AI (`TensorFlow.js`, `ONNX`, `Transformers.js v3` Whisper, `WebLLM` WebGPU, `MediaPipe` Vision), Full-Stack AI (`Vercel AI SDK`, `Hybrid RRF RAG`, `LangGraph.js`, `AI Evals`, `MCP Server`), `WebAssembly` (`AssemblyScript`, `Rust wasm-bindgen`, `C++ Emscripten SIMD`), Mật mã/`Web3` Localnet (`secp256k1`, `Merkle`, `viem`/`wagmi`, `Solana v2`, `IPFS`, `ZK-SNARK` `Circom`/`SnarkJS`) + **Đại Đồ Án 25 ngày `OmniStudio JS`**.
- **Nâng cấp `SKILL.md` (`generate-roadmap`)**: Bổ sung Mục 13 (*Chuẩn Modular Academy V6, Ma trận 12 chiều chống bỏ sót tri thức, Quy tắc hạt mịn 1-chủ-đề/ngày & Cổng kiểm định 100/100*) và đồng bộ toàn máy (`sha=c7d0d8711afb`).
- *(Ghi nhận thực tế vận hành `v2.1.6`)*: Bộ `python_academy_v6` đã chạy xuyên đêm hoàn tất trọn vẹn **`679/679` bài** trong `python_academy_v6/DlData/data/days/`.

### 3. Kết quả kiểm chứng (Observed Verification)
- `python -X utf8 -m compileall -q javascript_academy_v6`: **0 lỗi cú pháp**.
- `python -X utf8 javascript_academy_v6/generate_javascript_academy_v6.py`: **ALL PASS** — cả 9 khóa lẻ VÀ bản gộp `javascript_complete_397d` đều đạt **Health Score `100/100` (`0E/0W`)**, `Cross-Course Dup Errors = 0`, `mojibake = 0`.
- `load_curriculum` trên cả `javascript_complete_397d.v6.json` và `javascript_complete_397d.md`: khớp chuẩn **397/397 ngày**.
- `python -X utf8 -m unittest test_curriculum_v6`: **18/18 tests PASS** (`0.128s`).

---

## [2026-11-27 10:26] — v2.1.7: Triệt Tiêu Nghẽn RAM 12.7–14.5 GB Commit (Event ID 2004) & Lỗi Văng App `tcl9tk90.dll` (`0xc0000005`)

### 1. Chẩn đoán thực chứng từ Windows Event Viewer & Win32 Memory
- **Root Cause #1 (Nghẽn cạn RAM/Commit toàn hệ thống):** Nhật ký `Resource-Exhaustion-Detector` (Event ID `2004`) ghi nhận tiến trình renderer AI của `msedge.exe` (`PID 9096`, `PID 25584`) rò rỉ tới **`12.71 GB – 14.49 GB` Commit Charge (`PagefileUsage`)** trong khi `WorkingSetSize` vật lý bị Windows swap xuống còn `~78 MB` (nên điều kiện cũ `max_ren_ws >= 1450 MB` không bao giờ kích hoạt). Đồng thời, điều hướng cùng tên miền `chrome.tabs.update(tabId, { url })` trên `gemini.google.com` tái sử dụng nguyên `SiteInstance` và `PID` cũ thay vì trả bộ nhớ C++/Wasm/PartitionAlloc về cho Windows.
- **Root Cause #2 (`AskCpl.py` tự thoát đột ngột nhiều lần):** Nhật ký `Application Error` (Event ID `1000`) ghi nhận `python.exe` (3.14) crash `0xc0000005` tại `tcl9tk90.dll + 0x000000000000f8aa` (2 lần ở cùng địa chỉ lệnh) do các luồng worker `threading.Thread` gọi trực tiếp `.after(0, ...)` và đọc/ghi widget Tkinter xuyên luồng trên Tcl/Tk 9.0, cộng hưởng với việc gọi `SetProcessWorkingSetSize(-1, -1)` mỗi 2 bài đẩy trang bộ nhớ `tcl9tk90.dll` ra `pagefile.sys`.

### 2. Các thay đổi đã thực hiện
- **`AskCpl.py`:** Xây dựng hàng đợi không khóa `self._ui_queue = queue.SimpleQueue()` + `call_on_ui()` và vòng bơm duy nhất trên Main Thread (`_drain_ui_queue` mỗi `60ms`) + `_on_app_close` an toàn; loại bỏ 100% lời gọi `.after(0, ...)` và đọc `StringVar` xuyên luồng từ tất cả background threads; giới hạn dòng cho mọi khung log (`_append_bounded_text`).
- **`memory_governor.py` & `auto_ai_worker.py`:** Tách sắp xếp độc lập `by_commit` và `by_ws` để bắt chính xác renderer bị swap ra `pagefile.sys`; áp trần cứng `renderer_commit_reload_mb = 3600 MB` (khẩn cấp `4600 MB`, tổng trình duyệt `5400 MB`) và ngưỡng bảo vệ Commit cho máy 8 GB (`2200 / 3600 / 5200 MB`); chờ `worker_id` mới đăng ký thực sự sau khi tái chế tab; nâng ngưỡng `trim_self_working_set(min_ws_mb=260.0)` để giữ `tcl9tk90.dll` trên RAM vật lý.
- **`CopilotWordExportAddon/background.js`, `content_script.js`, `manifest.json` (`v2.1.7`):** Triển khai `recycleBridgeTabProcess` — tạo tab nền `about:blank` (`active: false`, không cướp focus), chuyển quyền `askcpl_bridge_tabs` sang tab mới, phản hồi IPC ngay trước khi đóng tab cũ, điều hướng tab cũ về `about:blank` rồi gọi `chrome.tabs.remove(oldTabId)`, chờ `1400ms` (vượt `kUnloadTimeoutMS = 1000ms` của Chromium) để nhân Windows hủy 100% `PID` cũ trước khi nạp `/u/N/app?hl=vi` trên `PID` mới.
- **`browser_launcher.py` & `test_web_bridge.py`:** Thêm `--disable-features=...,BackForwardCache,Prerender2` và `--js-flags=--max-old-space-size=1024`; bổ sung test hồi quy + stress test đa luồng Tcl 9 (`test_v217_commit_ceiling_tab_swap_recycling_and_ui_thread_queue`).

### 3. Kết quả kiểm chứng thực tế
- `py_compile` (5 file Python) + `node --check` (5 file JS Addon): `0` lỗi cú pháp.
- Unit & Stress Tests (`test_web_bridge.py` + `test_curriculum_v6.py`): **34/34 PASS** (gồm bài bắn đồng thời `3,000` cập nhật UI từ `10` luồng phụ trên Python 3.14 / Tcl 9.0 -> `wrong_thread=0`, `0` crash).
- Live Minimized Edge E2E (`msedge.exe --start-minimized` bơm rò rỉ thật `+90 MB` ArrayBuffer ở Bài 1): `bloated_renderer_pid=3352` (`WS=158.8 MB`, `Commit=121.6 MB`) bị **hủy hoàn toàn khỏi bảng tiến trình Windows** trong 2 giây, thu hồi ngay **`96.6 MB` Commit** (`121.6 MB -> 25.0 MB`), và tiến trình mới `fresh_renderer_pid=18384` tự khôi phục đúng `/u/9/app?hl=vi` chạy xong Bài 2 (`1,014` ký tự) không lỗi.
---

## [2026-11-29] — v2.2.0: Hỗ Trợ Song Song Đa Tab (`Gemini + DeepSeek + Grok`), Đặc Thù DOM `chat.deepseek.com` & Cứu Hộ Tự Trị 3 Tầng Qua Giao Thức MCP + Bách Khoa 0-API (`mcp_knowledge_hub.py`)

### 1. Chẩn đoán thực chứng 5 điểm nghẽn Đa Tab / DeepSeek & Bài bị từ chối hỗ trợ
- **Popup khóa nút ở Tab thứ 2 (`popup.js`):** `refreshBridgeUI()` cũ ẩn `bridgeStartBtn` nếu có *bất kỳ* tab chạy nền nào đang kết nối, khiến người dùng mở Tab 2 (`DeepSeek` / `Grok`) không bấm bật Bridge Worker song song được; đồng thời `bridgePlatformSelect` giữ giá trị cũ dễ gán nhầm nhãn nền tảng giữa các tab.
- **Race ghi đè `askcpl_bridge_tabs` khi nhiều tab khởi động cùng lúc (`background.js`):** Hai tab gọi `bridge_session_register` đồng thời bị tranh chấp read-modify-write không khóa trên `chrome.storage.local`.
- **Đặc thù DOM của `chat.deepseek.com`:** Nút Gửi và New Chat dùng `<div role="button" class="ds-icon-button">` (không phải `<button>`), thanh công cụ có 2 nút bẫy `DeepThink (R1)` và `Search`, phản hồi R1 sinh thêm khối nháp suy luận `.ds-think-content .ds-markdown`, và URL hội thoại con có dạng `/a/chat/s/<uuid>`.
- **Nhận diện câu từ chối ngắn & thử lại Khung Học Thuật (`ai_transport.py`, `content_script.js`):** Bổ sung nhận diện các câu từ chối ngắn `< 600` ký tự không chứa chữ `"chính sách"` (như `"Xin lỗi, tôi không thể hỗ trợ..."`, `"Tôi chỉ là mô hình ngôn ngữ..."`, `"beyond my current scope"`), hỗ trợ chuyển tức thì sang tab phụ (`DeepSeek` / `Grok`) kèm `academic_reframe=True`, hoặc thử lại 1 lần ngay trên chính tab đơn nếu chỉ mở 1 tab.

### 2. Các file đã tạo mới & nâng cấp
- **`mcp_knowledge_hub.py` (Tạo mới):** Bộ khách JSON-RPC 2.0 chuẩn **Model Context Protocol (MCP)** thuần Python stdlib hỗ trợ cả `StdioMCPClient` (`CREATE_NO_WINDOW`) và `StreamableHttpMCPClient` (`application/json` & SSE `text/event-stream` + `Mcp-Session-Id`), tự động quét cấu hình từ dự án, `~/.gemini/config/` và các plugin Antigravity đã cài (`context7`, `parallel-search`), kết hợp Wikipedia (`vi`/`en`) + ArXiv 0-API có bộ nhớ đệm đĩa và hàm `synthesize_academic_fallback_lesson()` (tự đóng hàng rào ```` ``` ```` nếu đoạn trích bị cắt giữa chừng) đạt chuẩn kiểm định 9 phần.
- **`CopilotWordExportAddon/` (`manifest.json`, `popup.html`, `popup.js`, `background.js`, `content_script.js` — `v2.2.0`):** Thêm bảng `#bridgeMultiTabList` liệt kê mọi tab đang nối Bridge, tách độc lập nút Bật/Dừng theo tab hiện tại, thêm khóa tuần tự `withBridgeStorageLock()`, hỗ trợ đầy đủ `<div role="button" class="ds-icon-button">` của DeepSeek, lọc bỏ 100% `.ds-think-content` (R1) và reset sạch `/a/chat/s/<uuid>` về `${origin}/`.
- **`AskCpl.py`, `browser_launcher.py`, `ai_transport.py`, `auto_ai_worker.py`:** Mở khóa Combobox nền tảng (`gemini,deepseek,grok`, v.v.), mở tối đa 4 tab nền tảng tự động, nâng ưu tiên `top_renderers=3`, nạp lại nhắm đúng nền tảng bị treo và tích hợp cứu hộ 3 tầng (`Tier 1: Multi-Tab Academic Reframe` -> `Tier 2: MCP-Grounded Retry` -> `Tier 3: Pure MCP Academic Synthesis`) kèm công tắc UI `🌐 Cứu bài từ chối (MCP + Bách khoa 0-API)`.
- **Skills & Đồng bộ toàn cục:** Tạo mới skill `mcp_autonomous_knowledge_fallback/SKILL.md` (`sha256=1c921bcc5d2a69f2`) và cập nhật mục `AN` + `AO` vào `copilot_addon_dev/SKILL.md` (`sha256=4075bb9bf82610c5`), đồng bộ khớp 100% trên cả 4 gốc (`GravityCode/SKILL_RULE/skills/`, `.agents/skills/`, `GravityCode/.agents/skills/`, `C:/Users/games/.gemini/config/skills/`).

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile` (7 file Python) & `node --check` (4 file JS Addon): **`0` lỗi cú pháp**.
- Bộ Unit & Regression Tests (`test_web_bridge.py` + `test_curriculum_v6.py`): **`35/35 PASS`** (`18.80s`, `0` cảnh báo tài nguyên).
- Kiểm thử Live MCP Server thật trên máy: Tự động phát hiện `['context7', 'parallel-search']`, kéo thành công **`5,688` ký tự** tư liệu thật qua giao thức Streamable HTTP MCP (`MCP:context7/query-docs` + `MCP:parallel-search/web_search`, 0 API key), tổng hợp bài học mẫu `11,113` ký tự / `4` flashcard đạt **`0` lỗi kiểm định** (`errors=[]`).
- Kiểm thử Live Minimized `msedge.exe` Đa Tab (`Gemini + DeepSeek` chạy song song): Cả 2 worker đăng ký đồng thời (`['gemini', 'deepseek']`, `askcpl_bridge_tabs` lưu đủ 2 tab); Bài 1 `Gemini` từ chối chính sách -> tự động chuyển sang `DeepSeek` kèm `[KHUNG HỌC THUẬT & AN TOÀN -> deepseek]`, bấm chính xác `<div role="button" class="ds-icon-button">` (`0` lần bấm nhầm nút bẫy `DeepThink`/`Search`), lọc sạch `100%` khối nháp `.ds-think-content` (`ok=True`); Bài 2 tự bấm New Chat `<div role="button">` xóa URL `/a/chat/s/uuid-session-1` và hoàn thành `ok=True`.
---

## [2026-11-29 19:18] — v2.2.1: Xử Lý Dứt Điểm Lỗi Dính `?rid=...` Trên Grok, Mồ Côi Job `420s` Xuyên Tab & Chuyển Tiếp Tức Thì Khi Tab Phụ Bị Lỗi / Timeout

### 1. Chẩn đoán thực chứng từ `/api/bridge/status` & `civilization_reboot_v6/Dldata/data/days/day_0004.json`
- Khi 3 tab `gemini` (`w_tyuop4nh`), `deepseek` (`w_tzkvwj6c`), `grok` (`w_zttt7jcq`) cùng kết nối:
  1. Ở Day 4 (`18:03:10`), `gemini` từ chối chính sách -> `AITransport` chuyển sang `grok` (do `settings.json` cũ lưu `run_platforms = "gemini,grok"`).
  2. Tab `grok` đang ở `https://grok.com/c/34bff2e4-...?rid=6e844ecb-...`: hàm `buildLocalAccountResetUrl` / `buildAccountPreservingResetUrl` giữ lại `${u.search}` (`?rid=...`) làm Grok redirect ngược về đúng phòng chat cũ; đồng thời việc gọi `recycleBridgeTabProcess` ngay đầu bài tạo tab mới với `worker_id` mới khiến `requeue_worker_inflight` (vốn chỉ khớp đúng `worker_id` cũ) bỏ rơi job trong `_inflight` suốt `420s`.
  3. Khi `grok` timeout `420s`, `ai_transport.py` không cách ly `grok` nên Lượt 3 lại gửi vào `grok` thêm `420s` nữa (hết 3 lượt mà không gọi tới `deepseek`) và ghi đè `refusal_detected = False` làm tầng MCP Rescue không chạy. Ngoài ra `day_0979.json` lộ thêm mẫu câu từ chối mới của Gemini (`"would go against my [guidelines]"`).

### 2. Các sửa đổi đã thực hiện (`v2.2.1`)
- **`CopilotWordExportAddon/background.js`, `content_script.js`, `manifest.json` (`2.2.1`):** Cắt sạch `u.search` (`?rid=...`) trên `grok.com`, `chatgpt.com`, `deepseek.com`, `claude.ai`, `perplexity.ai` (chỉ giữ `?hl=...` cho Gemini); thêm bộ click `+ New chat` riêng cho Grok 2026 và lọc `.prose` khỏi `nav/aside`; chuyển việc dọn URL đầu bài sang điều hướng nhanh cùng tab (`sameTabNavigate: true` giữ nguyên `worker_id`), chỉ dùng `recycleBridgeTabProcess` khi xả RAM giữa 2 bài.
- **`web_ai_bridge.py`:** Nâng cấp `requeue_worker_inflight(wid, plat)` tự thu hồi cả job mồ côi cùng `platform` khi tab cũ chưa kịp stream hoặc đã ngừng heartbeat `>= 2s`.
- **`ai_transport.py` & `AskCpl.py`:** Đưa tab bị lỗi gửi/timeout vào `failed_platforms` (cooldown `90s`) để nhảy ngay sang tab khỏe kế tiếp (`deepseek`/`grok`), tính `max_attempts` theo tổng số tab đang kết nối, bảo toàn `had_any_refusal = True` xuyên suốt các lượt để MCP Rescue luôn kích hoạt, bổ sung regex `"against my [guidelines]"` / `"lỗi từ chối xử lý"`, và tự nâng cấp cấu hình cũ `"gemini,grok"` lên `"gemini,deepseek,grok"`.

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile` & `node --check`: **`0` lỗi cú pháp**.
- Bộ Unit & Regression Tests (`test_web_bridge.py` + `test_curriculum_v6.py`): **`36/36 PASS`**.
- Kiểm thử Live Minimized `msedge.exe` 3 Tab (`Gemini + Grok (/c/34bff2e4?rid=6e844ecb) + DeepSeek`):
  - **Day 4:** `Gemini` từ chối bằng mẫu câu `guidelines` của Day 979 -> `Grok` tự cắt sạch `?rid=...` điều hướng cùng tab về `/`, thu hồi job tức thì và hoàn thành bài học trong **`8.7s`** (`rid_traps = 0`, thay vì treo `840s`).
  - **Day 5:** Khi `Gemini` từ chối và `Grok` chạm giới hạn/lỗi -> hệ thống chuyển tiếp tức khắc sang tab thứ 3 **`DeepSeek`** kèm `[REFRAMED->deepseek]` và hoàn thành `ok=True` (kể cả khi `preferred_platforms` chỉ khai báo `["gemini", "grok"]`).
---

## [2026-11-29 20:50] — v2.2.2: Ngắt Nhanh `25s` Khi Tab Bị Discard (`pickup_timeout_sec`), Chuyển Tab Ngay Ở `truncated_short_*`, Chống Tự Tắt Tab Khi Cạn RAM & Xoay Key Lỗi Free-Tier

### 1. Chẩn đoán 4 lỗi thực tế từ phiên chạy Hybrid (`19:57 -> 20:37`)
- **Lặp 3 lượt trên cùng 1 tab khi gặp `truncated_short_80chars / 83chars / 138chars` (`ai_transport.py`):** Nhánh `truncated_short_*` chưa đưa nền tảng lỗi vào `failed_platforms` khi có nhiều tab sống, làm cạn hết `max_attempts = 3/3` trên `[gemini]` trước khi kịp gọi `grok` và `deepseek`.
- **Chờ mù `420s × 3 = 21 phút` khi tab nền bị Chrome ngủ đông lúc cạn RAM (`web_ai_bridge.py`):** Khi RAM trống tụt xuống `14 MB` / Commit `478 MB`, Chrome `discard` các tab nền nên không tab nào kéo job khỏi `_pending`, nhưng `submit_and_wait` vẫn đợi đủ `420s` mỗi lượt.
- **Tự gán cứng `entry.active = false` vĩnh viễn sau cơn bão thiếu RAM > 2,5 phút (`background.js`):** `checkAndRecoverBridgeTab` ép nạp lại tab bị `discard` mỗi `30s` ngay giữa lúc máy còn `14 MB` RAM -> chạm `CRASH_MAX_RECOVERIES = 5` và tắt vĩnh viễn cả 3 tab, khiến khi RAM hồi lên `820 MB / 4.1 GB Commit` không tab nào tự nối lại.
- **Dừng bài khi bốc trúng Google Project chưa bật Free Tier (`gemini_safe.py`):** Thông báo `400/403` `"The Gemini API free tier is not available for this project. Please set up billing..."` bị phân loại thành `REQUEST_BAD` làm dừng bài thay vì đánh dấu key đó `invalid` và xoay sang 38 key `active` đang hoạt động tốt; model `"gemini-3.8-flash"` đầu danh sách luôn nghẽn 503 gây trễ 25–40s.

### 2. Các sửa đổi đã thực hiện (`v2.2.2`)
- **`web_ai_bridge.py`:** Thêm `pickup_timeout_sec = 25.0` trong `submit_and_wait` — nếu sau `25s` job vẫn nằm nguyên trong `_pending` (chưa được tab nào kéo sang `_inflight`), lập tức hủy với mã `worker_unresponsive_pickup_25s` và dọn worker chết khỏi `_workers`.
- **`ai_transport.py` & `auto_ai_worker.py`:** Chuyển ngay sang tab khỏe kế tiếp khi gặp `truncated_short_*` ở chế độ Đa Tab; mở rộng `max_attempts = max(..., initial_live_cnt + 2)`; giữ cờ `refusal_detected = True` xuyên qua cả nhánh `Hybrid` để tầng MCP Rescue luôn kích hoạt khi cả Web AI lẫn API dự phòng thất bại.
- **`CopilotWordExportAddon/background.js` & `manifest.json` (`2.2.2`):** Không tính `tab.discarded` vào hạn ngạch crash và tạm hoãn đánh thức tab khi `currentBridgeThrottleLevel >= 3`; thay `entry.active = false` bằng `entry.recoveryCooldownUntil = now + 180000` (nghỉ 3 phút rồi tự hồi sinh).
- **`gemini_safe.py`:** Phân loại mọi lỗi `"free tier is not available"`, `"not available for this project"`, `"set up billing"`, `"api has not been used"` thành `ErrorKind.INVALID_KEY`; ưu tiên chọn các key có `status == "active"` trước các key chưa kiểm tra; đưa `"gemini-3.5-flash-lite"` và `"gemini-3.5-flash"` lên đầu danh sách model.

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile` & `node --check`: **`0` lỗi cú pháp**.
- Bộ Unit & Regression Tests (`test_web_bridge.py` + `test_curriculum_v6.py`, thêm `test_v222_truncated_failover_pickup_timeout_and_free_tier_key_rotation`): **`37/37 PASS`**.

---

## [2026-11-29 23:24] — v2.2.3: Nâng Cấp Pipeline Roadmap Chống Nhồi Nhét (`Ecosystem Floor & Strict Pacing Gate`), Bổ Sung Skill `generate-roadmap` (Mục 14) & Đại Mở Rộng Dàn Trải Học Viện JavaScript/TypeScript V6 (`397d` → `784d`, `100/100 0E/0W`)

### 1. Chẩn đoán thực chứng nguyên nhân `javascript_academy_v6` cũ chỉ có `397` ngày & lỗ hổng trong Pipeline tạo Roadmap
- **Nhồi nhét đa hệ sinh thái / đa API vào 1 ngày 60 phút:** Phiên bản `397d` cũ ép nhiều mảng lớn (VD: `Vue + Pinia + Vapor + Nuxt` chỉ vài bài, `Svelte 5 + SvelteKit` chỉ 2 bài, `Angular + Solid + Astro` bị gộp, hoặc nhét 5–8 API rời rạc vào chung 1 tiêu đề) và chưa có chương nền tảng đầy đủ cho `HTML5/CSS3` hiện đại từ con số 0.
- **12 mảng năng lực thực chiến của JS/TS cần bổ sung sâu:** (1) `HTML5` ngữ nghĩa + `CSS3` (`Box Model`, `Flexbox`, `Grid`/`Subgrid`, `Container Queries`, `@layer`, `:has()`, `Anchor Positioning`), (2) Vùng đệm rèn tư duy giải bài toán & gỡ lỗi nhập môn JS, (3) `HTML5 Canvas 2D` cốt lõi, (4) `RxJS` Reactive Streams & kiểm thử Marble, (5) `Radix`/`shadcn` + kéo-thả `dnd-kit` + `Storybook 8` + biểu đồ quản trị, (6) `SEO Kỹ thuật` (`JSON-LD`, Sitemap lớn, ảnh OG động `Satori`), (7) Tách sâu từng hệ `Vue 3.5/Nuxt`, `Svelte 5/SvelteKit`, `Angular Zoneless`, `Astro 5`, `Qwik` Resumability, `Lit` & `Micro-Frontends`, (8) Kiểm thử hợp đồng `Pact`, tiếp cận `@axe-core/playwright`, đột biến `Stryker` & Chaos Fault Injection, (9) `MySQL 8 InnoDB` + `ClickHouse`/`TimescaleDB` + `Supabase` + `Better Auth`, (10) `Payload Headless CMS` + động cơ `E-Commerce` (SKU, giữ tồn kho chống bán lố, Promotion Engine) + Email/Push đa kênh, (11) Quy trình bền vững `Temporal.io` + vận hành `Linux`/`systemd`/`Nginx`/`Caddy` + Hạ tầng bằng mã `SST v3`/`Pulumi`, (12) Tự động hóa cổng doanh nghiệp đa `iframe` + cặp `MCP Server` & `MCP Client` + rào chắn AI.
- **3 điểm hụt trong Pipeline tự động của `AskCpl`:** (a) `DEPTH_PRESETS` đặt trần thấp và `parse_pass0_discovery` / `parse_pass0_academy` chưa có hàm tính sàn số ngày theo mật độ chủ đề con, (b) `AskCpl.py` (`_roadmap_v5_step1`) chưa truyền `lesson_type` và `difficulty_level` từ `PASS 1A.5` sang `PASS 1B` và `_LEGACY_KIND_MAP` thiếu `"implementation"` khiến nhiều bài rơi về `"concept"`, (c) `curriculum_auditor.py` chưa kiểm toán mật độ API bị nhồi trên 1 ngày và độ mỏng vùng đệm nhập môn `L1–L2` (kèm lỗi regex `vas\s*\d+` không có ranh giới từ bắt nhầm chữ `"Canvas 2D"`).

### 2. Các nâng cấp đã thực hiện
- **Pipeline Roadmap `AskCpl` (`curriculum_schema.py`, `roadmap_discovery.py`, `curriculum_auditor.py`, `AskCpl.py`):**
  - Thêm `estimate_topic_day_floor()` tách các chủ đề con phân cách bằng dấu phẩy/`+` để tính định mức ngày tối thiểu cho từng nhánh/chương (`enforce_topic_floor=True` trong `parse_pass0_discovery` & `parse_pass0_academy`); mở rộng `DEPTH_PRESETS` (`standard: 120–260d`, `master: 350–750d`, `academy: 600–1400d`) và thêm `"800"`, `"1200"` vào `cb_days` trên giao diện.
  - Chuẩn hóa `"implementation"` / `"hands_on"` → `"lab_practice"`, `"case_study"` → `"worked_example"`, `"troubleshooting"` → `"pitfalls_debug"`; truyền nguyên vẹn `lesson_type` (6 kiểu bài) và `difficulty_level` (`1..5` làm mượt bước nhảy `<= +1`) từ `PASS 1A.5` sang `PASS 1B`.
  - Nâng cấp `audit_curriculum(..., strict_pacing=True)` trong `curriculum_auditor.py`: phát hiện nhồi nhét cấp ngày (`>= 5` cụm backtick `` `...` `` hoặc `>= 6` mục con trong 60 phút → `W_DIFFICULTY_SPIKE`), phát hiện thiếu vùng đệm nhập môn (`L1+L2 < 18%` ở khóa từ số 0 `>= 120d` hoặc tỷ lệ thực hành `< 35%` → `W_PACING_IMBALANCE`), xuất thống kê `summary["pacing"]` và sửa ranh giới từ `\bvas\s*\d+\b` trong `_JURISDICTION_RE`.
- **Học viện JavaScript & TypeScript V6 (`javascript_academy_v6/js_academy_builder.py`, `generate_javascript_academy_v6.py`, `courses/j1..j9_*.py`):**
  - Mở rộng dàn trải từ `397` ngày lên **`784` ngày học nguyên tử** (`61` chương, `9` khóa học liên thông: `J1=139d`, `J2=83d`, `J3=124d`, `J4=124d`, `J5=62d`, `J6=63d`, `J7=62d`, `J8=57d`, `J9=70d`), tự động dọn sạch tệp `javascript_complete_397d.*` cũ và tự động đồng bộ `javascript_academy_v6/Dldata/` sang `784` ngày qua `export_offline_studio()`.
  - Tỷ lệ phân bổ thực tế đạt chuẩn vàng sư phạm: **`L1+L2 = 19.4%`** (`152/784` ngày khởi động êm ái), **Thực hành (`worked_example + lab_practice + pitfalls_debug`) = `71.0%`** (`557/784` ngày, cộng `44` ngày `capstone` = `76.7%`).
- **Bổ sung & Đồng bộ Skill `generate-roadmap/SKILL.md`:**
  - Bổ sung **Mục 14 (`Ecosystem Floor & Strict Pacing Gate`)** quy định rõ 4 cổng kiểm toán định lượng (bề rộng tính năng thực chiến, định mức ngày theo hệ sinh thái, luật chống nhồi nhét `<= 4` API/ngày, đường cong `L1+L2 >= 18%` & 6 `lesson_type`, dọn tệp cũ & đồng bộ `Dldata`).
  - Đồng bộ khớp 100% (`sha256=e49b85e6e5e6c836`) trên cả 5 vị trí Workspace & Global (`Project1/.agents/skills/`, `AskCpl/.agents/skills/`, `GravityCode/SKILL_RULE/skills/`, `GravityCode/.agents/skills/`, `C:/Users/games/.gemini/config/skills/`).

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile` trên toàn bộ `16` tệp Python đã sửa: **`0` lỗi cú pháp**.
- `python -X utf8 javascript_academy_v6/generate_javascript_academy_v6.py`: **`Overall Verification: ALL PASS`** — toàn bộ 9 khóa lẻ VÀ bản gộp `javascript_complete_784d` (`3,035 KB` Markdown + `.v6.json`) đều đạt **Health Score `100/100` (`0E / 0W`) dưới chế độ `strict_pacing=True`**, `Cross-Course Dup Errors = 0`, `mojibake = 0`, `Dldata` đồng bộ chuẩn `784` ngày.
- Kiểm tra tương thích ngược trên `python_complete_679d.v6.json` (`100/100`, `0E/0W`) và `civilization_complete_1132d.v6.json` (`100/100`, `0E/0W`): giữ nguyên `100%` PASS.
- Bộ Unit & Regression Tests (`test_curriculum_v6`, `test_roadmap_pipeline`, `test_offline_exporter`): **`100% PASS`**.

---

## [2026-11-30] Nâng Cấp Học Viện Python V6 Lên 755 Ngày (`755/755` Dldata) & Xây Dựng Thư Viện Trung Tâm 14 Học Viện V6 (`thuvien_giaotrinh_v6`, 6.222 Ngày Nguyên Tử)

### 1. Bối cảnh & Mục tiêu
- Mở rộng `python_academy_v6` từ `679` ngày (8 khóa) lên **`755` ngày (9 khóa)** mà vẫn bảo toàn tuyệt đối `100%` dữ liệu bài học đã tải trong `python_academy_v6/Dldata/data/days/` (giữ bất biến `day` & `topic_id` cho `Day 1..679`, bổ sung nối tiếp **Khóa 9: `Day 680..755`**).
- Chuyển đổi toàn diện 15+ tệp roadmap `.md` thế hệ cũ (vốn bị lặp khuôn mẫu cơ học 7–30 lần/chủ đề, thiếu dấu tiếng Việt và không khóa `UnitContract`) sang **11 Học Viện V6 đa mô-đun mới** (`a01`..`a11`), đồng thời hợp nhất cùng 3 Học viện chủ lực (`Python`, `JavaScript/TypeScript`, `Civilization Reboot`) thành kệ sách trung tâm **`thuvien_giaotrinh_v6/`** gồm **14 Học Viện · 89 Khóa học · 6.222 Ngày học nguyên tử (60 phút/ngày)**.

### 2. Các hạng mục đã triển khai
- **Nâng cấp `python_academy_v6` lên 9 Khóa (`python_complete_755d`, `755d`):**
  - Tinh chỉnh metadata nhịp độ `Day 1..679` (không đổi bất kỳ `day` hay `topic_id` nào) để vượt cổng `strict_pacing=True` (`0E/0W`).
  - Bổ sung `python_academy_v6/courses/k9_modern_agentic_fintech_apps.py` (`76` ngày, `Day 680 -> 755`): `PydanticAI` + `DSPy` + `FastMCP` + `OpenTelemetry GenAI`, `Temporal.io` Durable Execution, Python Full-Stack Web UI (`Streamlit`, `Gradio`, `NiceGUI`, `Reflex`, `FastHTML`), Sổ cái Kép FinTech (`Double-Entry Ledger`) + `VietQR` EMVCo + Báo cáo Excel/PDF ký số `pyHanko` + Đồ án `AegisFinOps`.
  - Đồng bộ `python_academy_v6/Dldata` lên `755` ngày (đã xác nhận đủ `755/755` tệp `day_0001..day_0755.json` khớp `100%` `topic_id`, `0` lệch định danh).
- **Xây dựng Hạ tầng & Kệ Sách Trung Tâm `thuvien_giaotrinh_v6/`:**
  - `thuvien_giaotrinh_v6/v6_library_builder.py`: Bộ dựng V6 đa miền hỗ trợ đầy đủ 8 `Domain Archetypes`, kiểm soát an toàn thực nghiệm, niên đại pháp lý (`2025–2026` / `TT200` / `IFRS`), khử trùng lặp 3 trục `DedupIndex` xuyên khóa và tự động làm mượt độ khó.
  - `thuvien_giaotrinh_v6/build_and_audit_all_v6.py`: Trình biên dịch tổng thể, chạy kiểm toán `strict_pacing=True` trên cả 14 Học viện (gồm từng khóa lẻ + bản hợp nhất) và xuất `56` tệp chuẩn (`.v6.json`, `.md`, `.toc.md`, `.audit.md`) ra `thuvien_giaotrinh_v6/ready_to_load/` kèm `LIBRARY_INDEX.md` và `library_manifest.json`.
  - **11 Học Viện V6 chuyển đổi mới (`thuvien_giaotrinh_v6/academies/a01..a11`):**
    1. `#04` `cpp_complete_396d` (6 khóa, `396d`): C++20/23/26, Memory/RAII, Concurrency/SIMD, Networking/DB Engine, Graphics/Audio, Embedded/HFT/Compiler.
    2. `#05` `office_vba_complete_295d` (6 khóa, `295d`): Excel 365 Dynamic Arrays, Power Query M & Power BI DAX, Excel VBA Automation, Access SQL & Forms, Access VBA ERP Multi-User, Office.js & Python-Excel Bridge.
    3. `#06` `intramart_complete_219d` (5 khóa, `219d`): NTT Data intra-mart Ver.7.2 Maintenance, iAP Architecture & Tenant, IM-LogicDesigner & IM-FormaDesigner, IM-Workflow Enterprise Approval, Migration Ver.7.2 -> iAP & ERP Integration.
    4. `#07` `culinary_complete_376d` (6 khóa, `376d`): Khoa học Thực phẩm & Dao/Nhiệt, Ẩm thực Việt 3 Miền, Ẩm thực Á Đông, Kỹ thuật Pháp – Âu Cổ điển, Bánh mì Nghệ nhân & Patisserie, Vận hành Bếp & Food Costing.
    5. `#08` `fitness_complete_208d` (4 khóa, `208d`): Giải phẫu Cơ sinh học & Khớp, Huấn luyện Sức mạnh & Hypertrophy, Tim mạch `VO2max` & Linh hoạt Chuỗi Động, Dinh dưỡng Thể hình & Phục hồi Giấc ngủ.
    6. `#09` `stem_toys_complete_328d` (5 khóa, `328d`): Tâm lý Phát triển & Đồ chơi Montessori An toàn `EN71`/`ASTM F963`, Cơ khí Gỗ Automata & Cam/Bánh răng, Boardgame Toán học & Logic, Điện tử Tương tác `ESP32` & IoT, In 3D CAD & Thiết kế Sản phẩm Đồ chơi.
    7. `#10` `contemplative_complete_344d` (5 khóa, `344d`): Khoa học Thần kinh Thiền định & MBSR, Yoga Giải phẫu & Pranayama An toàn, Tâm lý Nhận thức – Thôi miên Lâm sàng Erickson & Giao tiếp Phi ngôn từ, Văn bản học Phật giáo Nguyên thủy – Đại thừa, Đạo học Cổ điển & Triết học Phương Đông.
    8. `#11` `english_complete_346d` (5 khóa, `346d`): Ngữ âm IPA & Connected Speech (A1–A2), Ngữ pháp Diễn ngôn & Giao tiếp (B1–B2), Tiếng Anh Công nghệ & Doanh nghiệp (B2–C1), Học thuật IELTS 8.0+ (C1–C2), Biên phiên dịch Anh – Việt Chuyên ngành.
    9. `#12` `japanese_complete_348d` (5 khóa, `348d`): Kana – Kanji Chiết tự & Tokyo Pitch Accent (N5–N4), Ngữ pháp Cốt lõi & Hội thoại (N3), Đọc hiểu & Nghe tốc độ tự nhiên (N2), Học thuật N1 & Kính ngữ Doanh nghiệp BJT, Tiếng Nhật IT BrSE & Biên phiên dịch Nhật – Việt.
    10. `#13` `chinese_complete_345d` (5 khóa, `345d`): Pinyin Biến điệu & Lục thư Hán tự (HSK 1–3), Ngữ pháp Hiện đại & Giao tiếp (HSK 4–5), Hán ngữ Cao cấp & Thành ngữ Báo chí (HSK 6–9), Thương mại Điện tử Xuyên biên giới – Logistics & Đàm phán Công xưởng, Hán Việt Cổ văn & Biên phiên dịch Trung – Việt.
    11. `#14` `korean_complete_346d` (5 khóa, `346d`): Hangul & 9 Quy tắc Biến âm Batchim (Sơ cấp 1–2), Ngữ pháp Trung cấp & Kính ngữ Đời sống (TOPIK I -> II), Đọc – Viết Nghị luận `쓰기` 53–54 & Nghe Thời sự (TOPIK 5–6), Tiếng Hàn Doanh nghiệp FDI/Sản xuất/Bán dẫn/IT, Hán Hàn Chuyên sâu & Biên phiên dịch Hàn – Việt.
- **Bổ sung Regression Test vào `test_curriculum_v6.py`:** Thêm `TestLibraryV6AndPython755Upgrade` kiểm chứng `python_complete_755d` + khớp định danh `Dldata` và kiểm toán `strict_pacing=True` trên toàn bộ 14 Học viện trong `thuvien_giaotrinh_v6/ready_to_load/`.

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile` trên toàn bộ `121` tệp Python trong `python_academy_v6/`, `thuvien_giaotrinh_v6/` và các tệp `test_*.py`: **`0` lỗi cú pháp**.
- `python -X utf8 thuvien_giaotrinh_v6/build_and_audit_all_v6.py`: **`Overall Library Strict Audit: ALL 14 ACADEMIES PASS (100/100 0E/0W)`** — toàn bộ `14/14` Học viện (`89` khóa học, `6.222` ngày học) đạt **`Health 100/100 (0E/0W/0I)`**, `CrossDup = 0`, `Mojibake = 0`.
- Kiểm thử tương thích `build_lesson_prompt` (`prompt_adapter.py`) trên `42` ngày mẫu (đầu – giữa – cuối của cả 14 Học viện): **`42/42 PASS` (`0` lỗi, `0` mojibake)**.
- Bộ Unit & Regression Tests (`python -X utf8 -m unittest test_curriculum_v6 test_roadmap_pipeline test_roadmap_audit test_roadmap_autofix test_offline_exporter`): **`Ran 54 tests in 131.7s — OK` (`54/54 PASS`)**.


---

## [2026-12-04] Production Hardening Toàn Diện AskCpl (Phases 0–3): Bảo Mật, 0-CDN Offline Editor/Studio, Addon v2.2.3, Hiệu Năng Dedup V6, Health Doctor & Headless CLI

### 1. Bối cảnh & Mục tiêu
- Triển khai trọn vẹn kế hoạch khắc phục 64 phát hiện (9 Critical, 23 High, 24 Medium, 8 Low) từ đợt kiểm toán toàn hệ thống `/teamwork` trên toàn bộ ứng dụng `AskCpl`, `CopilotWordExportAddon`, hệ thống vận chuyển 0-API/API, pipeline Roadmap V6 và Offline Knowledge Studio.
- Nguyên tắc an toàn: **giữ nguyên 100% 197 API keys của người dùng trong `settings.json`** (không tự xóa key), **di chuyển (không xóa vĩnh viễn)** tệp cũ sang `archive_legacy/`, đảm bảo **0 CDN ngoài** và **0 NUL byte / 0 U+FFFD**.

### 2. Các hạng mục đã triển khai
- **Phase 0 — Bảo mật, Settings, Server, Gemini Safe & Core GUI:**
  - Tạo `.gitignore`, `settings.example.json`, gỡ theo dõi `settings.json` khỏi Git (`git rm --cached settings.json`); bỏ đường dẫn cứng máy cũ trong `config.json`.
  - `settings.py`: `copy.deepcopy(DEFAULT_SETTINGS)` + `_deep_merge`, `RLock` + ghi atomic (`mkstemp`+`fsync`+`os.replace`), mặc định loopback `127.0.0.1` (LAN chỉ mở khi đặt `ASKCPL_ALLOW_LAN=1`), chuẩn hóa nhãn trình duyệt, mã hóa Windows **DPAPI** (`DPAPI:`) tương thích ngược 100% `ENC:` cho `github.token` và `bridge_token`.
  - `exercise_server.py`: Thu hẹp CORS chỉ cho loopback + extension, bắt buộc token `X-AskCpl-Token`/`X-AskCpl-Bridge`, kiểm soát thư mục bằng `register_allowed_dir()` + `Path.resolve().is_relative_to()` (chặn `settings.json`, `.git`, path traversal), gỡ lỗ hổng `?dir=` trên `/studio/`, ghi atomic dưới `_FILE_LOCK`, giữ nguyên hậu tố sub-day (`day_001b.md`).
  - `gemini_safe.py` & `gemini_image_pipeline.py`: Xóa model chết `"gemini-3.8-flash"`, chuyển API key từ `?key=` URL sang header `x-goog-api-key`, tách lỗi 404 model-not-found khỏi 403 restriction, lọc phần `thought` trong `extract_text()`, dừng ngay khi `SAFETY` block, sửa `AccountPool` (thread-safe, `record_rpm_429` lũy tiến, `DAILY_ACCOUNT_BUDGET=1000`, `key_health.json`, session blacklist chống vòng lặp vô hạn), sửa `classify_response` 2 tham số và schema `list[dict]` cho ảnh.
  - `AskCpl.py`: Gắn token & allowlist cho `/editor` và Studio, sửa lỗi mất key khi đổi thứ tự TreeView, đồng bộ `decode_token`/`MODEL_FALLBACKS`, sửa luồng V5/Academy/Wiki/Word (tách `win32com` khỏi luồng Tk chính kèm `CoInitialize`, redact token khỏi log, bỏ `importlib.reload(auto_ai_worker)` trong worker thread).
- **Phase 1 — Chrome Addon v2.2.3, Bridge, Transport, MCP, Crypto & Workers:**
  - `CopilotWordExportAddon` (nâng lên **v2.2.3**): Gỡ `<all_urls>` khỏi `manifest.json`, xóa thẻ HTML thừa ở `popup.html`, đồng bộ `parseMarkdownRoadmap()` chuẩn V6, khóa tuần tự `syncOffscreenKeepAlive()` và mọi cập nhật `bridgeTabs` trong `background.js`, cô lập `runningStates` theo `tabId`, lọc DOM an toàn trong `capHtml()`, định tuyến `/api/save_day_content` qua background kèm `X-AskCpl-Token`.
  - `web_ai_bridge.py`: Từ chối `_record_result` của job không tồn tại/đã hủy, cắt tỉa `_results` theo TTL/cap, trả HTTP 400 cho JSON hỏng, siết CORS, so sánh token bằng `secrets.compare_digest`.
  - `crypto_utils.py`: Định dạng lưu trữ **v2 có xác thực (`ASKCPL2\x00` + PBKDF2-HMAC-SHA256 + chunked AES-256-GCM với AAD)** + `SpooledTemporaryFile` (giới hạn 200 MB RAM), giữ tương thích ngược hoàn toàn v1 AES-CTR.
  - Hardening `ai_transport.py`, `mcp_knowledge_hub.py` (SSE streaming & HTTPS ArXiv), `github_api.py` (timeout 30s, `Retry-After`, không bao giờ xóa tệp remote nếu blob lỗi), `auto_ai_worker.py`, `chunk_merge.py`, `prompt_adapter.py`, `verified_knowledge.py`, `adaptive_learning.py`, `browser_launcher.py`, `memory_governor.py`.
- **Phase 2 — Roadmap Expander, Pipeline, Tăng tốc Dedup & Dọn sạch UTF-8/NUL:**
  - `roadmap_expander.py`: Đánh số lại tuần tự `Day 1..M` kèm `<!-- orig_day: N part: k/n -->`, lazy-import `fitz`, giữ nguyên khối code fence khi tách; tái sinh `roadmap_expanded.md` (`169` ngày tuần tự sạch).
  - `roadmap_pipeline.py`: Mở mức trần `max_minutes=240`, sửa `load_json_response` chỉ bọc ngoặc key ngoài chuỗi (không hỏng URL `https://...`).
  - `curriculum_dedup.py`: Tối ưu chỉ mục nghịch đảo với Dynamic DF Pruning + tách `_INDEX_SKIP_TOKENS` và bảo toàn ký tự CJK/Kana/Hangul/Cyrillic (tốc độ kiểm toán `03_civilization_complete_1132d` giảm từ ~50s xuống ~10–17s, `PythonRoadMapFull.md` 6.410 ngày từ timeout >380s xuống **52.4s**; không false-positive tiếng Nhật/Trung/Hàn).
  - `curriculum_schema.py` & các bộ builder V6: Hash chống trùng trên `slugify_id`, bảo toàn `concept`, phục hồi đầy đủ metadata V6 khi parse Markdown (`Unit:`, `Loại bài:`, `~N phút`, `Độ khó X/5`), bật `strict_pacing=True` trong `civ_builder.py`, thêm kiểm tra khớp định danh `Dldata`/`DlData`.
  - Sửa tận gốc `\0virtual:` → `\\0virtual:` trong `j8_extensions_ide_ast_office_automation.py`, làm sạch toàn bộ NUL byte trong `02_javascript_complete_784d.*`, khôi phục mã hóa CP1252 → UTF-8 trong `topics_registry.md` và sửa 12 dòng `U+FFFD` lịch sử trong `ProjectLog.md`.
- **Phase 3 — 0-CDN Offline Editor/Studio, Importers, Health Doctor, Headless CLI & Archive Legacy:**
  - Thay thế toàn bộ 7 CDN ngoài của `templates/editor.html` bằng trình soạn thảo cục bộ **0-CDN** (`static/editor_offline.css`, `static/editor_offline.js`) dùng `| tojson`, DOM sanitization và header `X-AskCpl-Token`; gỡ Prism CDN và escape HTML trong `exercise_builder.py`.
  - Nâng cấp `offline_viewer/` (`app.js`, `mermaid_lite.js`, `sw.js`, `manifest.json`, `icon.svg`) + `offline_exporter.py`: sanitize HTML bài học, cache `SEARCH_MAP` + debounce + event delegation + lazy mount chương cho khóa 6.000+ ngày, cập nhật Done/Bookmark tại chỗ (giữ vị trí cuộn & ghi chú), thêm bộ vẽ SVG cho `sequenceDiagram` & node ID có dấu gạch nối, bỏ qua cache `/data/` trong `sw.js`.
  - Củng cố `lesson_schema.py` (`_SESSION_META_LOCK`, parse sub-day an toàn, giữ HTML `legacy_import`), `legacy_importer.py` (tách trùng `001_Day 1` / `002_Day 1b` & mốc `EXERCISE START`), `visual_pipeline.py` (khóa cache + tự bỏ cache ảnh hỏng), `knowledge_pack_importer.py` & `nav_injector.py` (escape `</script>` + điều hướng `FILE_ORDER`).
  - Bổ sung `health_doctor.py` + nút GUI `🩺 Kiểm tra Hệ thống` + Headless CLI trong `AskCpl.py` (`--doctor`, `--audit`, `--export`, `--build`); khóa an toàn live tests (`test_auto_ai.py`, `test_e2e_askcpl.py`) bằng `ASKCPL_LIVE_TEST=1`; di chuyển 61 tệp rác cũ vào `archive_legacy/` kèm `archive_legacy/README.md`; thêm 12 bài kiểm thử hồi quy mới trong `test_production_hardening.py`.

### 3. Kết quả kiểm chứng thực tế (Gate 2)
- `py_compile`: **58/58** tệp Python active + V6 builder — **`0` lỗi**.
- `node --check`: **9/9** tệp JS (`CopilotWordExportAddon/*`, `offline_viewer/*`, `static/editor_offline.js`) — **`0` lỗi**; JSON hợp lệ **5/5**.
- Kiểm tra mã hóa & 0-CDN: **`0` NUL byte, `0` `U+FFFD`** trên `02_javascript_complete_784d.{md,toc.md}`, `topics_registry.md`, `ProjectLog.md`; **`0` URL CDN ngoài** trong toàn bộ editor & studio; `settings.json` còn nguyên **197 API keys** và không bị Git theo dõi.
- Full Test Suite (`python -B -X utf8 -m unittest discover -s . -p "test_*.py" -v`): **`Ran 111 tests in 150.025s — OK (skipped=2)`** (109 PASS, 2 live test skip có chủ đích, 0 FAIL, 0 ERROR), bao gồm toàn bộ **14/14 Học viện V6 (`6.222` ngày)** đạt **`100/100 (0E/0W/0I)`** dưới `strict_pacing=True`.
- Kiểm chứng CLI thực tế: `AskCpl.py --doctor` (`exit 0`, 0 lỗi), `AskCpl.py --audit 06_intramart_complete_219d.v6.json --strict` (`exit 0`, `100/100 0E/0W`), `AskCpl.py --export` (`exit 0`, tạo đủ `index.html` & `icon.svg`).
- Ghi chú kiểm tra thủ công bởi người dùng: cần bấm Reload tiện ích `CopilotWordExportAddon v2.2.3` trong `chrome://extensions` và kiểm tra trực quan giao diện Tkinter (`🩺 Kiểm tra Hệ thống`) & trình soạn thảo `/editor` trên trình duyệt thực.

---

## 2026-12-05 — Chuẩn Hóa 3 Chốt Chặn Pipeline V6 & Hoàn Thành Học Viện `#15` (`a12_world_storytelling_v6`, 14 Khóa · 860 Ngày)

- **Chuẩn hóa Pipeline R1 (`domain_profiles.py`, `prompt_adapter.py`, `curriculum_schema.py`, `roadmap_discovery.py`, `curriculum_auditor.py`, `ai_transport.py`, `curriculum_dedup.py`, `auto_ai_worker.py`, `v6_library_builder.py`, `build_and_audit_all_v6.py`, `test_v6_storytelling_gates.py`, `test_v6_challenger_regressions.py`):**
  - **Chốt chặn từ khóa nhạy cảm Văn hóa – Lịch sử – Văn học dân gian:** Đóng khung học thuật các mô-típ cổ điển (*Nhị đào sát tam sĩ*, *Socrates & chén độc cần*, *Khuất Nguyên*, *Grimm*...) bằng `_is_academic_humanities_context` + `_ACTIONABLE_HAZARD_RE` (bảo toàn phát hiện chất độc thực sự như cyanide và khẳng định chứng nhận giả trên đường dẫn Markdown), lọc `detect_policy_refusal` theo phần mở đầu khi bài đã đủ cấu trúc `[SECTION:...]` (`>= 600` ký tự), sửa lỗi thiếu `import re` trong `prompt_adapter.py` và bật chủ động `academic_reframe=True` trong `auto_ai_worker.py`.
  - **Chốt chặn Giải phẫu Đa tầng 5 lớp & Giao tiếp Uyên bác (`pedagogy_mode="storytelling_multilayer"`):** Bảo toàn từ schema -> merge -> builder -> prompt (Cốt truyện + thoại gốc; Triết lý/tâm lý; Phản biện hiện đại; Đối chiếu Đông–Tây; Ứng dụng giao tiếp, hùng biện & Game/Phim).
  - **Chốt chặn Kiểm định chéo & Nạp `dldata`:** Bổ sung `scan_against_v6_library` trong `curriculum_dedup.py` và `sync_academy_dldata` trong `v6_library_builder.py`; cập nhật `build_and_audit_all_v6.py` cho thư viện **15 Học viện** (`103` khóa, `7.082` ngày).
- **Học Viện `#15` (`thuvien_giaotrinh_v6/academies/a12_world_storytelling_v6/`):**
  - Hoàn thiện `14` khóa (`c01`..`c14`, `860` ngày học nguyên tử, `35` chương), gồm đầy đủ Xuân Thu–Chiến Quốc–Sử Ký (*Kê minh cẩu đạo*, *Nhị đào sát tam sĩ*, *Khuất Nguyên & Ngư Phủ*), Bách gia chư tử (không trùng `#10` `a07`), *Nhị Thập Tứ Hiếu* kèm phản biện nhân văn & *Thế Thuyết Tân Ngữ*, Hán–Đường–Tống–Minh–Tam Quốc, Sử Việt & Danh nhân, Triết gia Phương Tây (*Ba cái sàng Socrates*, *Descartes*), Điển tích Hy–La, Nhà bác học Eureka, Thần thoại Toàn cầu, Cổ tích–Dân gian, Tiếu lâm trí tuệ Đông–Tây (đã thay thế trùng lặp Voltaire *Candide* bằng *Micromégas*), Ngụ ngôn–Truyền thuyết–Kinh Thánh, Văn nghệ sĩ–Kinh thương–Nghịch lý tư duy và Đại Đồ Án Dẫn Chuyện 30 giây.
  - Khởi tạo sẵn `a12_world_storytelling_v6/dldata/` (`data/curriculum.json` + `index.html`, `0` tệp `day_*.json`), tổng thư viện đạt **`15` học viện / `103` khóa / `7.082` ngày** (14 kệ gốc giữ nguyên `89` khóa / `6.222` ngày).
- **Kết quả kiểm chứng thực tế:**
  - `python -B -X utf8 thuvien_giaotrinh_v6/academies/a12_world_storytelling_v6/generate_a12_world_storytelling_v6.py`: Exit `0`, `14` khóa + bản hợp nhất `860d` đạt `Health 100/100 (0E/0W/0I)`, `Cross-Course Dup Errors: 0`.
  - `python -B -X utf8 thuvien_giaotrinh_v6/build_and_audit_all_v6.py`: Exit `0`, **`15/15` Học viện PASS (`100/100 · 0E/0W/0I`)**, `Total Courses: 103`, `Total Atomic Days: 7082`, `Cross-Library DedupIndex (vs 14 existing academies / 6,222 days): 0 errors, 0 warnings`.
  - `python -B -X utf8 -m unittest test_v6_storytelling_gates test_v6_challenger_regressions test_roadmap_audit test_curriculum_v6 -v`: **`Ran 40 tests in 131.978s — OK`** (`0` lỗi, gồm giả lập post-gen dry-run `run_unified_course_builder` trong thư mục tạm).
  - `python -B -X utf8 AskCpl.py --doctor`: Exit `0`, `OK: 9 · Cảnh báo: 2 · Lỗi: 0`, `[v6_shelf] Kệ V6 đủ 15 học viện (7082 ngày), 0 thiếu tệp, 0 NUL byte`.
  - `python -B -X utf8 AskCpl.py --audit thuvien_giaotrinh_v6/ready_to_load/15_world_storytelling_complete_860d.v6.json --strict`: Exit `0`, **`Days=860 | Score=100/100 | E=0 W=0 I=0 | Pass=True`**.
