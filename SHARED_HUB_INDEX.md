# Mục Lục Tra Cứu Nhanh Skills, Rules, GitHub & Phần Mềm Hỗ Trợ (`Project1` ⇔ `SharedAIHub V4.0`)

> [!IMPORTANT]
> **Cơ chế Di Động Không Đường Dẫn Cứng & Tương Thích Nạp Trực Tiếp (`SharedAIHub V4.1`):**
> Toàn bộ **`104` AI Skills** (`17` Core + `87` Domain Pack Skills), bộ `Rules V2`, `2` Plugin MCP (`context7`, `parallel`), thư viện `mywork_shared` và sổ đăng ký **30+ kho GitHub** được quản lý tập trung tại thư mục ngang hàng `../SharedAIHub` (`0` byte chép thừa; Antigravity tự động nạp trực tiếp `17` Core Skills qua NTFS Junction `~/.gemini/config/skills` và `7` Domain Packs qua các gói Plugin 0-copy tại `~/.gemini/config/plugins/<pack-name>/skills`, đồng thời `skills.json` dùng đường dẫn thực động `~/...` cho Codex/OpenCode/CLI và giữ cầu nối `~/.shared-ai-hub`).
>
> **Khi copy sang máy tính khác (dù đặt ở ổ `C:\`, `D:\` hay `E:\`):**
> - Chỉ cần nhấp đúp **`Connect_SharedAIHub.bat`** ngay tại gốc `Project1` (hoặc `../SharedAIHub/Setup_Portable_Hub.bat`).
> - Script sẽ tự dò đường dẫn thật trên máy mới, tự tạo lại cầu nối `~/.shared-ai-hub`, tự nối `Antigravity` + `Codex` + `OpenCode` + `Python .pth` và kiểm tra đầy đủ các phần mềm/thư viện hỗ trợ!

---

## 1. Bản Đồ Phân Bổ Skills & Domain Packs Đang Phục Vụ `Project1`

| Phân khu / Dự án trong `Project1` | Nguồn nạp tự động (`.agents/skills.json`) | Nhóm Kỹ năng tiêu biểu |
|---|---|---|
| **Toàn bộ `Project1` (`17` Core Skills)** | `~/.../SharedAIHub/skills` | `systematic-debugging`, `ui-ux-pro-max`, `reverse-engineer-anything`, `customtkinter_perf_ui`, `pypack_exe_builder`, `python_desktop_app_best_practices`, `gemini_api_key_handling`, `generate_roadmap`, `copilot_addon_dev`, `chrome_ext_offline_decouple`, `office_pdf_document_translator`... |
| **`GravityCode/Game` (`26` GameDev + `9` RE Skills)** | `pack-gamedev` + `pack-reverse-security` + `.agents/skills/sbm-*` | `classic-2d-engine-architecture`, `2d-game-image-compression-pipeline`, `data-driven-tactical-rpg-systems`, `living-world-events-and-tactical-ai`, `live-ops-economy-and-server-decoupling`, `tactical-2d-vfx-choreography`, `odin-sango-pck-tlhs-re`, `unity-il2cpp-offline-porting`, `applied_indie_game_studio`, `godot-2d-gameplay`, `godot-3d-gameplay`, `game-feel`, `shader-programming`, `game-balance`, `survival-crafting`, `save-systems`, cùng 7 skill *Sau Bình Minh* (`sbm-*`) |
| **`GravityCode/Download/AskCpl` & `VocabularyApp`** | `pack-learning-roadmaps` + `pack-ai-builder-pro` | `askcpl_v6_academy_architect`, `vocab_media_pipeline`, `vocab_ai_media`, `vocab-media-publish`, `context-engineering-scaffolds`, `llm-wiki-knowledge-graph` |
| **RE Nhị phân & Bảo mật (`Sango7`, `Empire of Angels 3`, `Mafioso-RE`)** | `pack-reverse-security` + `rea` MCP | `odin-sango-pck-tlhs-re`, `tob-static-analysis`, `tob-dwarf-expert`, `tob-entry-point-analyzer`, `android-apk-frida-re`, `cloudflare-security-audit`, `mafioso_game_data` |
| **Làm Phim / Cutscene / Trailer (`cinema_depth_video_v7`)** | `pack-film-media` | `long_form_hybrid_movie_studio`, `hyperframes`, `manim-video`, `ffmpeg-motion-sync`, `video-use` |
| **Web / Extension / Desktop App (`MyTiktokDownload`, `MBC`)** | `pack-web-desktop-ui` + `pack-project-specific` | `frontend-design`, `playwright`, `webapp-testing`, `pdf_coordinate_stamping`, `web_gantt_excel_exporter`, `qmh_download_pipeline`, `fb_media_downloader` |

---

## 2. Sổ Tra Cứu Toàn Bộ 30+ Link GitHub & Phần Mềm Hỗ Trợ

Danh sách đầy đủ kèm giấy phép, mã commit ghim và lệnh cài đặt nằm tại:
- `../SharedAIHub/GITHUB_ECOSYSTEM_REGISTRY.md` (hoặc mở trực tiếp giao diện `../SharedAIHub/Run_SharedAIHub.bat` $\rightarrow$ chọn mục **`Sổ GitHub & Hệ Sinh Thái`** hoặc bấm nút **`🛠️ PHẦN MỀM HỖ TRỢ`**).

## 3. Quy Tắc Bắt Buộc Khi Thêm Skill / Rule / GitHub Mới Trong `Project1`

1. Mọi Skill mới, Rule mới hoặc link GitHub tham khảo kỹ thuật phát sinh trong bất kỳ dự án con nào của `Project1` **bắt buộc phải đồng bộ ngay vào `../SharedAIHub`** (`skills/`, `packs/`, `rules/` hoặc `GITHUB_ECOSYSTEM_REGISTRY.json`).
2. Cuối mỗi phiên làm việc có thay đổi Skill/Rule, luôn chạy kiểm định:
   ```powershell
   python -B -X utf8 "$HOME\.shared-ai-hub\tools\hub_doctor.py" --check
   ```
   *(Nếu `hub_doctor.py` phát hiện có `SKILL.md` mới trong `Project1` chưa đưa vào `SharedAIHub`, cổng kiểm định sẽ báo cảnh báo ngay để chống thất thoát).*
