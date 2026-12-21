# Nhật Ký Dự Án Tổng Hợp (Master ProjectLog) — GravityCode

Tài liệu nhật ký trung tâm theo dõi kiến trúc, kho kỹ năng/quy tắc dùng chung và lịch sử nâng cấp hệ thống của toàn bộ thư mục `GravityCode`.

---

## 2026-10-28 — Thiết Lập Kho Trung Tâm `SKILL_RULE` & Cơ Chế Đồng Bộ Kỹ Năng / Quy Chuẩn Toàn Cục

### 1. Bối Cảnh & Mục Tiêu
- Toàn bộ thư mục `GravityCode` bao gồm 18 dự án con (từ desktop GUI, crawler, AI learning pipeline, Chrome extension đến công cụ doanh nghiệp ERP/Intramart).
- Trước đây, nhiều kỹ năng và quy tắc đắt giá bị phân tán rải rác trong từng dự án con (ví dụ: `vocab_ai_media` trong `VocabularyApp`, tính tọa độ PDF trong `StampByAntigravity`, xuất Excel XML trong `QuanLyCongViecNhom`, vượt CSP iframe trong `HangMauIntramart`).
- Thư mục `.agents/skills` tại `GravityCode` từng có lỗi lặp lồng thư mục `skills/skills`.
- **Mục tiêu**: Xây dựng kho lưu trữ tập trung `SKILL_RULE`, chuẩn hóa toàn bộ 18 Kỹ năng (Skills) và 9 Quy tắc (Rules), thiết lập công cụ đồng bộ 2 chiều `sync_skills_rules.py` tự động xuất ra `~/.gemini/config/` (Global) và `.agents/` (Workspace).

---

### 2. Các Thành Phần Đã Triển Khai

#### A. Kho Trung Tâm `SKILL_RULE/`
- **`SKILL_RULE/README.md`**: Bản đồ tra cứu toàn diện, hướng dẫn thao tác và phân loại chi tiết.
- **`SKILL_RULE/sync_skills_rules.py`**: Công cụ CLI hỗ trợ:
  * `--push-all`: Đẩy toàn bộ Skills & Rules tới `~/.gemini/config/` và `GravityCode/.agents/`.
  * `--check`: Báo cáo tình trạng đồng bộ và độ phủ giữa các tầng.
  * `--harvest`: Tự động quét và thu hoạch Skill/Rule mới từ các subproject con.
- **Thư mục Kỹ Năng (`SKILL_RULE/skills/` — 24 Skills)**:
  * 14 skills kế thừa: `.system`, `add_host_checklist`, `ai_firewall_proxy_relay`, `antigravity_ide_ext_dev`, `chrome_ext_offline_decouple`, `copilot_addon_dev`, `customtkinter_perf_ui`, `fb_media_downloader`, `gemini_api_key_handling`, `generate_roadmap`, `openclaw-fb-addon-check`, `pypack_exe_builder`, `python_auto_install`, `qmh_download_pipeline`.
  * 6 skills bộ công cụ hệ thống: `imagegen`, `openai-docs`, `plugin-creator`, `review-agent`, `skill-creator`, `skill-installer`.
  * 1 skill thu hoạch từ `VocabularyApp`: `vocab_ai_media`.
  * 3 skills mới đóng gói từ dự án: `pdf_coordinate_stamping`, `enterprise_intramart_automation`, `web_gantt_excel_exporter`.
- **Thư mục Quy Chuẩn (`SKILL_RULE/rules/` — 10 Rules)**:
  * `workflow_rules.md`: Bổ sung Nguyên tắc 6 về Protocol Đồng Bộ.
  * `encoding_rules.md`: Chuẩn mã hóa 2 chiều Base64 & Unicode UTF-8.
  * `gemini_api_policy.md`: Xoay vòng theo cụm account, 1h cooldown, Anti-ban delay.
  * `python_desktop_standards.md`: CustomTkinter + ttk.Treeview zero-lag UI.
  * `chrome_extension_standards.md`: Manifest V3, tab messaging, React simulated click.
  * `vocab_ai_content_rules.md`: Schema additive-only, 3-layer curriculum, FSI profiling.
  * `pdf_precision_standards.md`: Hệ tọa độ vector PDF points (72 pt/inch) vs Canvas pixels.
  * `enterprise_addon_standards.md`: Vượt bảo mật CSP khắt khe, lồng đa tầng iframe `all_frames`.
  * `skill_rule_sync_protocol.md`: Protocol bắt buộc thu hoạch & sync kỹ năng toàn cục.
  * `AI_RULES.md`: Quy tắc làm việc trung lập cho các công cụ AI coding (Codex, Gemini, Claude).

---

### 3. Cập Nhật Quy Chuẩn Toàn Cục (Rules Update)
Đã cập nhật mục `## 6. Quy Tắc Thu Hoạch & Đồng Bộ Kỹ Năng / Quy Chuẩn` vào:
- `GravityCode\.agents\AGENTS.md`
- `GravityCode\.agents\GEMINI.md`
- `C:\Users\12953 Bao\.gemini\config\AGENTS.md`
- `C:\Users\12953 Bao\.gemini\config\GEMINI.md`

Tất cả các AI khi làm việc trên máy tính này trong tương lai đều sẽ tuân thủ nguyên tắc:
**"Khi tạo hoặc sửa Skill/Rule trong bất kỳ dự án nào $\rightarrow$ Cập nhật `SKILL_RULE` $\rightarrow$ Chạy `sync_skills_rules.py --push-all`."**


---

## 2026-10-28 (Bổ sung) — Nâng Cấp Quy Tắc Tự Động Hoá 100% & Giao Diện Quản Trị `SkillRuleApp.py`

### 1. Bối Cảnh & Quyết Định Thiết Kế
- Người dùng chỉ thị:
  1. Cập nhật quy tắc bắt buộc AI phải **TỰ ĐỘNG** lưu skill/rule mới vào `SKILL_RULE` và **TỰ ĐỘNG** chạy `--push-all` trước khi kết thúc task, không để người dùng phải làm thủ công.
  2. Xây dựng giao diện Desktop trực quan (CustomTkinter) để người dùng có thể tra cứu, xem trước Markdown và kích hoạt đồng bộ 1-chạm.

### 2. Các Nâng Cấp Đã Thực Hiện
- **Quy tắc Tự Động Hoá (Autonomous Auto-Sync)**:
  * Đã bổ sung **Mục 8 vào Checklist Gate 2 (Post-Code / Definition of Done)**:
    `8. [ ] Tự Động Lưu & Push-All Skill/Rule: Nếu có kỹ thuật mới, bài học kiến trúc đắt giá, hoặc sửa đổi/tạo mới Skill hay Rule, Agent BẮT BUỘC TỰ ĐỘNG lưu trực tiếp vào GravityCode\SKILL_RULE\ và TỰ ĐỘNG chạy lệnh sync --push-all trước khi kết thúc task.`
  * Đã đồng bộ Điều 6 mới vào:
    - `GravityCode\.agents\AGENTS.md` & `GEMINI.md`
    - `C:\Users\12953 Bao\.gemini\config\AGENTS.md` & `GEMINI.md`
    - `SKILL_RULE\rules\workflow_rules.md` & `skill_rule_sync_protocol.md`
- **Giao Diện Desktop `SkillRuleApp.py`**:
  * Viết bằng CustomTkinter theo chuẩn `customtkinter_perf_ui` và bảng màu Catppuccin Mocha.
  * Tích hợp:
    - Bảng Treeview Dark Mode hiển thị trạng thái đồng bộ 2 tầng (Global vs WS).
    - Bộ lọc danh mục (Tất cả, Skills, Rules) và ô tìm kiếm siêu tốc.
    - Khung xem trước Markdown chuẩn Consolas, có nút Copy và Mở File Ngoài.
    - Các nút 1-chạm: `[🚀 ĐỒNG BỘ TẤT CẢ (Push-All)]`, `[🔍 QUÉT THU HOẠCH (Harvest)]`, `[➕ THÊM MỚI]`, `[📁 MỞ THƯ MỤC]`.
    - Xử lý đa luồng (`threading.Thread` + `queue.Queue`), giao diện luôn mượt 60fps không giật đơ.
  * Tạo file launcher tiện dụng `Run_SkillRuleHub.bat`.


---

## 2026-11-05 — Mở Rộng Đồng Bộ 2 Chiều Project 1 $\Leftrightarrow$ Project 2 (SettingAILocal)

### 1. Bối Cảnh & Quyết Định
- Kết nối kho kỹ năng và quy chuẩn giữa **Project 1** (`.../Project1`) và **Project 2** (`.../Project2/SettingAILocal`).
- Thiết lập cơ chế tự động đồng bộ 2 chiều: Mọi skill/rule mới ở Project 1 sẽ tự động sang Project 2; ngược lại mọi skill/rule mới trong tương lai ở Project 2 sẽ tự động vào lại Project 1 và Global (~/.gemini/config).

### 2. Triển Khai
- Nâng cấp `sync_skills_rules.py` hỗ trợ thuật toán đồng bộ 2 chiều `sync_directory_bidirectional` (mtime resolution).
- Thiết lập đầy đủ 25 Skills, 10 Rules, `README.md`, `ProjectLog.md`, `SkillRuleApp.py` và thư mục runtime `.agents` tại Project 2.
- Cập nhật quy chuẩn toàn cục `skill_rule_sync_protocol.md`, `workflow_rules.md`, `AGENTS.md`.


---

## 2026-11-17 — Thiết Lập Môi Trường Project 2 & Ra Mắt Dự Án `JobDetail`

### 1. Bối Cảnh & Mục Tiêu
- Đồng bộ toàn bộ hệ thống Kỹ Năng và Quy Chuẩn từ `GravityCode` sang `Project 2` (`.../W3schools/Project 2`).
- Chuẩn hóa đường dẫn động trong `sync_skills_rules.py` để tương thích hoàn toàn trên môi trường máy tính người dùng `12953 Bao`.
- Thiết lập quy chuẩn và kỹ năng mới phục vụ phân tích Hồ sơ công việc (Job Description - JD):
  * **Rule mới**: `job_detail_analysis_rules.md` (Mô hình 5 Tầng Kiến Thức).
  * **Skill mới**: `job_detail_analyzer` (Bóc tách JD thành 5 tầng kiến thức thực chiến).
- Xây dựng hoàn chỉnh dự án mới `JobDetail` trong `Project 2\JobDetail` đáp ứng mục tiêu: nhập JD, phân tích từ đơn giản đến chi tiết, cung cấp tài liệu cần nắm và tra cứu.

### 2. Triển Khai & Kết Quả
- Chạy đồng bộ `sync_skills_rules.py --push-all`: Nâng tổng số kỹ năng lên **27 Skills** và **11 Rules**, đồng bộ 100% nhất quán giữa GravityCode Hub, Project 2 Hub (SettingAILocal), Global (`~/.gemini/config`) và các thư mục runtime `.agents`.
- Hoàn thành ứng dụng Desktop `JobDetailApp.py` (CustomTkinter + SQLite):
  * Dual-Engine: Offline Smart NLP + Gemini AI.
  * 6 Tab chi tiết: Tổng quan, Ma trận kỹ năng, Lộ trình Onboarding, Kho tài liệu & từ khóa vàng, Câu hỏi phỏng vấn, Ghi chú & JD gốc.
  * Tìm kiếm tức thì, lọc đa chiều, xuất báo cáo Markdown.
- Kiểm thử: 100% Unit Tests passed (`test_job_storage.py`, `test_job_analyzer.py`), `py_compile` không lỗi.


---

## 2026-12-05 — Nâng Cấp Lên `SharedAIHub` V3.1 (Dùng Chung Toàn Máy, Rules V2 `<1.5k` Token, 7 Domain Packs & `mywork_shared`)

- Thiết lập kho nguồn duy nhất tại `..\SharedAIHub` dùng chung cho `Project1`, `Project2`, `Antigravity` (`skills.json` đường dẫn `~/...`) và `Codex` (`~/.codex/skills` NTFS Junction).
- Tổng hợp **17 Core Active Skills** + **7 Domain Packs (70 skills)** kèm 6 Skill Vận Dụng mới (`applied-indie-game-studio`, `applied-zero-cost-film-pipeline`, `unity-il2cpp-offline-porting`, `applied-enterprise-doc-and-erp`, `applied-sovereign-ai-and-rag`, `askcpl-v6-academy-architect`) và `THIRD_PARTY_NOTICES.md`.
- Thay thế `sync_skills_rules.py` và `SkillRuleApp.py` bằng trình chuyển tiếp sang `SharedAIHub/tools/hub_doctor.py` & `SharedAIHub/SkillRuleApp.py` (sửa lỗi geometry `"1240 x 780"` trên Python 3.14 Tcl 9.0).
- Triển khai gói `mywork_shared` (`SmartAIRouter`, `MediaWaterfall`, `GPUMutex`, `ctk_kit`) qua `user-site .pth` (Python 3.14 & 3.11), `hooks.json` (`safety_gate.py`) và `web_ai_bridge_mcp.py` (client-first trên cổng `5688`).

---

## 2026-12-06 — Ra Mắt `LocalAI` (`4gbVramStrata` `v0.1.68` · `Qwen4-35B-A3B Abliterated UD-Q3_K_XL`)

- Gỡ bỏ hoàn toàn Ollama cũ & `D:\LocalAI` (+14.04 GB NVMe), biên dịch native `engine-qwen4/strata.exe` (`q4_lite`, `sm_86`, CUDA `13.3.73` portable user-space + `MSVC 19.51`) cho `RandoTeam/4gbVramStrata` tại `D:\4gbVramStrata`.
- Tải & đóng gói bản đầy đủ `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` (`UD-Q3_K_XL`) phân bổ 100% trên 2 ổ NVMe (`trunk40` + `pack` tại `D:\4gbVramStrata`, bảng `PLE` `10.73 GB` tại `C:\Users\games\AppData\Local\Strata_Qwen4\ple`, 0 byte trên `F:`; còn trống `27.9 GB` trên `C:` và `13.7 GB` trên `D:`).
- Xây dựng trọn bộ điều khiển & SDK tại `GravityCode/LocalAI` (`strata_hub.py`, `qwen4_client.py`, `LocalAI_Strata_Studio.py`, `Start_Strata_AI.bat`), kiểm chứng chạy thật trên RTX 3050 Ti 4GB + 32GB RAM (OpenAI & Anthropic API cổng `8080`).
- Dời bộ công cụ `OCCT 17.2.4.0` về `GravityCode/LocalAI/OCCT/`, xây dựng `ram_manager.py` (`EmptyWorkingSet` Smart RAM Boost + cảm biến RAM/Commit/GPU kiểu OCCT) kết hợp cờ `--resident-experts` (`VirtualLock` `14.91 GiB` experts trên RAM, 0 đọc SSD), nâng tốc độ sinh văn bản của `Qwen4-35B-A3B Abliterated` từ `2.11` lên **`15.39 tok/s` (tăng 7.3×)**.
