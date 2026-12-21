"""Bilingual (VI | EN) localization catalog and atomic UI preference persistence."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from making_movie.models import DEFAULT_DATA_ROOT, atomic_write_json, read_json, utc_now_iso

SUPPORTED_LANGUAGES: tuple[str, ...] = ("vi", "en")
DEFAULT_LANGUAGE: str = "vi"
UI_PREFS_RELPATH: str = "_shared_state/ui_prefs.json"

STRINGS: dict[str, dict[str, str]] = {
    "app.title": {
        "vi": "MakingMovie Studio — Đường Ống Phim Bộ Hybrid Quota & 0-Quota",
        "en": "MakingMovie Studio — Hybrid Quota & 0-Quota Series Pipeline",
    },
    "header.title": {
        "vi": "MakingMovie Studio",
        "en": "MakingMovie Studio",
    },
    "header.subtitle": {
        "vi": "Đường Ống Phim Bộ Dài Tập Hybrid Quota & 0-Quota AI",
        "en": "Long-Form Hybrid Quota & 0-Quota AI Series Pipeline",
    },
    "header.open_edge": {
        "vi": "🚀 Mở Edge Flow & Chế Độ Test (AskCpl)",
        "en": "🚀 Open Edge Flow & Test Mode (AskCpl)",
    },
    "header.lang_label": {
        "vi": "Ngôn ngữ:",
        "en": "Language:",
    },
    "header.status_ready": {
        "vi": "Sẵn sàng — Studio Điện Ảnh Đa Tài Khoản & Giọng Vùng Miền",
        "en": "Ready — V4 Multi-Account & Regional Cinema Studio",
    },
    "header.status_running": {
        "vi": "Đang chạy: {task}...",
        "en": "Running: {task}...",
    },
    "header.status_completed": {
        "vi": "Hoàn tất: {task}",
        "en": "Completed: {task}",
    },
    "header.status_error": {
        "vi": "Lỗi: {task}",
        "en": "Error: {task}",
    },
    "tab.0": {
        "vi": "1. Dự Án & Tham Chiếu",
        "en": "1. Project & Ref",
    },
    "tab.1": {
        "vi": "2. Kịch Bản & Bible",
        "en": "2. Story & Bible",
    },
    "tab.2": {
        "vi": "3. Quota & Flow",
        "en": "3. Quota & Flow",
    },
    "tab.3": {
        "vi": "4. Hình Ảnh & VFX",
        "en": "4. Visual & VFX",
    },
    "tab.4": {
        "vi": "5. Âm Thanh & Phụ Đề",
        "en": "5. Audio & Subtitles",
    },
    "tab.5": {
        "vi": "6. Dựng Phim & Marathon",
        "en": "6. Render & Marathon",
    },
    # Tab 1: Project & Ref
    "tab1.proj_card": {
        "vi": "Cấu Hình Dự Án",
        "en": "Project Configuration",
    },
    "tab1.slug": {
        "vi": "Mã dự án:",
        "en": "Slug:",
    },
    "tab1.title": {
        "vi": "Tiêu đề:",
        "en": "Title:",
    },
    "tab1.data_root": {
        "vi": "Thư mục gốc:",
        "en": "Data Root:",
    },
    "tab1.browse": {
        "vi": "Chọn",
        "en": "Browse",
    },
    "tab1.genre": {
        "vi": "Thể loại:",
        "en": "Genre Preset:",
    },
    "tab1.init_project": {
        "vi": "Khởi Tạo / Lưu Dự Án",
        "en": "Initialize / Save Project",
    },
    "tab1.load_project": {
        "vi": "Tải Dự Án Hiện Có",
        "en": "Load Existing Project",
    },
    "tab1.backup_snapshot": {
        "vi": "📦 Tạo Backup Snapshot",
        "en": "📦 Create Backup Snapshot",
    },
    "tab1.ref_card": {
        "vi": "Phân Tích Video Tham Chiếu (.mp4 / .mov / .mkv)",
        "en": "Reference Video Analyzer (.mp4 / .mov / .mkv)",
    },
    "tab1.ref_video": {
        "vi": "Video mẫu:",
        "en": "Ref Video:",
    },
    "tab1.pick_video": {
        "vi": "Chọn Video",
        "en": "Pick Video",
    },
    "tab1.analyze_ref": {
        "vi": "Phân Tích Tham Chiếu",
        "en": "Analyze Reference",
    },
    "tab1.preset_id": {
        "vi": "Mã Preset:",
        "en": "Preset ID:",
    },
    "tab1.save_ref_preset": {
        "vi": "Lưu Tham Chiếu Thành Preset Riêng",
        "en": "Save Ref as Custom Preset",
    },
    "tab1.ref_placeholder": {
        "vi": "Chọn video tham chiếu .mp4 (vd: D:\\AI\\ThamKhao.mp4) và bấm 'Phân Tích Tham Chiếu'.",
        "en": "Select a reference .mp4 (e.g. D:\\AI\\ThamKhao.mp4) and click 'Analyze Reference'.",
    },
    "tab1.video_type": {
        "vi": "Loại Video (Style Bank):",
        "en": "Video Type (Style Bank):",
    },
    "tab1.refresh_styles": {
        "vi": "Làm Mới Style",
        "en": "Refresh Styles",
    },
    "tab1.script_file": {
        "vi": "Kịch Bản (.txt/.md):",
        "en": "Script (.txt/.md):",
    },
    "tab1.pick_script": {
        "vi": "Chọn Kịch Bản",
        "en": "Pick Script",
    },
    "tab1.ingest_script": {
        "vi": "Nạp Style Kịch Bản (0-Quota)",
        "en": "Analyze & Ingest Script (0-Quota)",
    },
    "tab1.allow_aspect_override": {
        "vi": "Cho phép ghi đè tỷ lệ khung hình",
        "en": "Allow aspect-ratio override",
    },
    # Tab 2: Story & Bible
    "tab2.story_card": {
        "vi": "Đầu Vào Kịch Bản (3 Chế Độ: Ý Tưởng / Tiểu Thuyết .txt|.md / Storyboard .json)",
        "en": "Story Input (3 Modes: Idea / Novel .txt|.md / Storyboard .json)",
    },
    "tab2.mode.idea": {
        "vi": "Ý tưởng",
        "en": "Idea",
    },
    "tab2.mode.novel": {
        "vi": "Tiểu thuyết (.txt/.md)",
        "en": "Novel (.txt/.md)",
    },
    "tab2.mode.storyboard": {
        "vi": "Storyboard (.json)",
        "en": "Storyboard (.json)",
    },
    "tab2.episodes": {
        "vi": "Số tập:",
        "en": "Episodes:",
    },
    "tab2.scenes_ep": {
        "vi": "Cảnh/Tập:",
        "en": "Scenes/Ep:",
    },
    "tab2.plan_episodes": {
        "vi": "Lập Kịch Bản Tập",
        "en": "Plan Episodes",
    },
    "tab2.source_file": {
        "vi": "Tệp nguồn:",
        "en": "Source File:",
    },
    "tab2.browse_file": {
        "vi": "Chọn Tệp",
        "en": "Browse File",
    },
    "tab2.portrait_card": {
        "vi": "Xem Trước Chân Dung Nhân Vật 3D CG (characters/*_portrait.png)",
        "en": "3D CG Character Portrait Preview (characters/*_portrait.png)",
    },
    "tab2.gen_portraits": {
        "vi": "Tạo / Làm Mới Chân Dung 3D",
        "en": "Generate / Refresh 3D Portraits",
    },
    "tab2.portrait_info_idle": {
        "vi": "Chưa tải chân dung. Bấm 'Tạo / Làm Mới Chân Dung 3D' hoặc tải/lập dự án.",
        "en": "No portraits loaded yet. Click 'Generate / Refresh 3D Portraits' or load/plan a project.",
    },
    "tab2.portrait_strip_idle": {
        "vi": "Ảnh thu nhỏ chân dung 3D CG sẽ hiển thị tại đây.",
        "en": "3D CG character portrait thumbnails will appear here.",
    },
    "tab2.portrait_empty": {
        "vi": "Không tìm thấy nhân vật xuất hiện trong WorldBible.",
        "en": "No on-screen characters found in WorldBible.",
    },
    "tab2.portrait_zero": {
        "vi": "0 chân dung nhân vật.",
        "en": "0 character portraits.",
    },
    "tab2.portrait_loaded": {
        "vi": "Đã tải {ready}/{total} chân dung nhân vật 3D CG.",
        "en": "Loaded {ready}/{total} 3D CG character portrait(s).",
    },
    "tab2.bible_card": {
        "vi": "Trình Xem WorldBible & StoryMemory Đã Khóa",
        "en": "Locked WorldBible & StoryMemory Viewer",
    },
    "tab2.bible_idle": {
        "vi": "Khởi tạo hoặc lập kịch bản dự án để kiểm tra nhân vật, bối cảnh và trí nhớ tập.",
        "en": "Initialize or plan a project to inspect locked characters, locations, and episode memory.",
    },
    "tab2.target_runtime": {
        "vi": "Thời lượng (s):",
        "en": "Target Runtime (s):",
    },
    "tab2.workflow_stage": {
        "vi": "Trạng thái Pass:",
        "en": "Workflow Stage:",
    },
    "tab2.run_pass1": {
        "vi": "Chạy Pass 1",
        "en": "Run Pass 1",
    },
    "tab2.lock_pass1": {
        "vi": "Khóa Pass 1",
        "en": "Lock Pass 1",
    },
    "tab2.run_pass23": {
        "vi": "Chạy Pass 2-3",
        "en": "Run Pass 2-3",
    },
    "tab2.lock_pass23": {
        "vi": "Khóa Pass 2-3",
        "en": "Lock Pass 2-3",
    },
    "tab2.run_pass4": {
        "vi": "Chạy Pass 4",
        "en": "Run Pass 4",
    },
    "tab2.lock_pass4": {
        "vi": "Khóa Pass 4",
        "en": "Lock Pass 4",
    },
    # Tab 3: Quota & Flow
    "tab3.secrets_card": {
        "vi": "Kho Khóa Bí Mật (<data_root>/_secrets.json — Ẩn Giao Diện / Không Ghi Log)",
        "en": "Secrets Store (<data_root>/_secrets.json — Masked UI / Zero-Log)",
    },
    "tab3.secrets_checking": {
        "vi": "Secrets: đang kiểm tra...",
        "en": "Secrets: checking...",
    },
    "tab3.reload_masked": {
        "vi": "Nạp Lại (Ẩn)",
        "en": "Reload Masked",
    },
    "tab3.save_secrets": {
        "vi": "Lưu Khóa",
        "en": "Save Secrets",
    },
    "tab3.gemini_keys": {
        "vi": "Khóa Gemini:",
        "en": "Gemini Keys:",
    },
    "tab3.hf_tokens": {
        "vi": "Token HF:",
        "en": "HF Tokens:",
    },
    "tab3.cf_account": {
        "vi": "CF Account ID:",
        "en": "CF Account ID:",
    },
    "tab3.cf_token": {
        "vi": "CF Token:",
        "en": "CF Token:",
    },
    "tab3.pexels_key": {
        "vi": "Khóa Pexels:",
        "en": "Pexels Key:",
    },
    "tab3.chrome_port": {
        "vi": "Cổng Chrome:",
        "en": "Chrome Port:",
    },
    "tab3.chrome_profile": {
        "vi": "Thư mục Profile:",
        "en": "Chrome Profile Dir:",
    },
    "tab3.quota_card": {
        "vi": "Cầu Nối Hybrid Quota, Chrome Google Flow (9222) & Flow Pack",
        "en": "Hybrid Quota Bridge, Chrome Google Flow (9222) & Flow Pack",
    },
    "tab3.quota_mode": {
        "vi": "Chế độ Quota:",
        "en": "Quota Mode:",
    },
    "tab3.quota.zero_quota": {
        "vi": "0-Quota (Miễn phí)",
        "en": "zero_quota",
    },
    "tab3.quota.hybrid_quota": {
        "vi": "Hybrid Quota (Kết hợp)",
        "en": "hybrid_quota",
    },
    "tab3.episode_num": {
        "vi": "Tập #:",
        "en": "Episode #:",
    },
    "tab3.include_tier_b": {
        "vi": "Gồm TIER_B",
        "en": "Include TIER_B",
    },
    "tab3.export_flow_pack": {
        "vi": "Xuất Google_Flow_Pack",
        "en": "Export Google_Flow_Pack",
    },
    "tab3.scan_inbox": {
        "vi": "Quét inbox_clips/",
        "en": "Scan inbox_clips/",
    },
    "tab3.auto_push_flow": {
        "vi": "Tự Đẩy Batch Flow",
        "en": "Auto-Push Flow Batch",
    },
    "tab3.launch_chrome_flow": {
        "vi": "Mở Chrome (Flow)",
        "en": "Launch Chrome (Flow)",
    },
    "tab3.launch_chrome_gemini": {
        "vi": "Mở Chrome (Gemini)",
        "en": "Launch Chrome (Gemini)",
    },
    "tab3.check_port": {
        "vi": "Kiểm Tra Cổng 9222",
        "en": "Check Port 9222",
    },
    "tab3.port_unknown": {
        "vi": "Cổng 9222: Chưa rõ",
        "en": "Port 9222: Unknown",
    },
    "tab3.flow_v3_card": {
        "vi": "Cầu Nối Google Flow Đa Slot (127.0.0.1:5695 — Addon Kiểu AskCpl)",
        "en": "Multi-Slot Google Flow Bridge (127.0.0.1:5695 — AskCpl-Style Addon)",
    },
    "tab3.slot": {
        "vi": "Slot:",
        "en": "Slot:",
    },
    "tab3.new_slot": {
        "vi": "+ Tạo Slot Mới",
        "en": "+ New Slot",
    },
    "tab3.browser": {
        "vi": "Trình duyệt:",
        "en": "Browser:",
    },
    "tab3.launch_edge": {
        "vi": "🚀 Mở Edge Chuyên Dụng (Giống AskCpl)",
        "en": "🚀 Launch Dedicated Edge (AskCpl)",
    },
    "tab3.boost_edge": {
        "vi": "⚡ Bơm Ưu Tiên Edge",
        "en": "⚡ Boost Edge Priority",
    },
    "tab3.bridge_port": {
        "vi": "Cổng Bridge:",
        "en": "Bridge Port:",
    },
    "tab3.start_bridge": {
        "vi": "Khởi Động Bridge {port}",
        "en": "Start Bridge {port}",
    },
    "tab3.stop_bridge": {
        "vi": "Dừng Bridge {port}",
        "en": "Stop Bridge {port}",
    },
    "tab3.refresh_bridge": {
        "vi": "Làm Mới Bridge",
        "en": "Refresh Bridge",
    },
    "tab3.copy_token": {
        "vi": "Chép Token Bridge",
        "en": "Copy Bridge Token",
    },
    "tab3.flow_model": {
        "vi": "Model Flow:",
        "en": "Flow Model:",
    },
    "tab3.bridge_stopped": {
        "vi": "Bridge {port}: Stopped | Active: 0",
        "en": "Bridge {port}: Stopped | Active: 0",
    },
    "tab3.bridge_running": {
        "vi": "Bridge {port}: Running | Active: {active}, Healthy: {healthy}, Queue: {queue}",
        "en": "Bridge {port}: Running | Active: {active}, Healthy: {healthy}, Queue: {queue}",
    },
    "tab3.token_auto": {
        "vi": "Token: (tự động khi bật bridge/copy)",
        "en": "Token: (auto on bridge/copy)",
    },
    "tab3.edge_idle": {
        "vi": "⚪ Chưa mở Edge Chuyên Dụng — Bấm '🚀 Mở Edge Chuyên Dụng (Giống AskCpl)' để kết nối tự động",
        "en": "⚪ Dedicated Edge not open — Click '🚀 Launch Dedicated Edge (AskCpl)' to auto-connect",
    },
    "tab3.safe_test_label": {
        "vi": "Chế Độ Test An Toàn:",
        "en": "Safe Test Mode:",
    },
    "tab3.test_inspect_dom": {
        "vi": "🔍 [0] Kiểm Tra Nhận Diện Edge & DOM (0 Tín Dụng)",
        "en": "🔍 [0] Inspect Edge & DOM (0 Credits)",
    },
    "tab3.test_harvest": {
        "vi": "📥 [0] Gặt Thử Video Trên Edge (0 Tín Dụng)",
        "en": "📥 [0] Harvest Edge Video (0 Credits)",
    },
    "tab3.test_1shot": {
        "vi": "🎬 [1] Test Tạo 1 Cú Máy (~12 Tín Dụng)",
        "en": "🎬 [1] Test 1-Shot Render (~12 Credits)",
    },
    "tab3.ledger_card": {
        "vi": "Sổ Cái Tín Dụng Đa Tài Khoản & Chính Sách Pool (/u/0../u/9)",
        "en": "Multi-Account Credit Ledger & Pool Policy (/u/0../u/9)",
    },
    "tab3.pool_policy": {
        "vi": "Chính sách:",
        "en": "Pool Policy:",
    },
    "tab3.allow_wm_free": {
        "vi": "Cho phép Free (có watermark)",
        "en": "Allow Free (watermarked)",
    },
    "tab3.watermark_clean": {
        "vi": "✅ Ưu tiên tài khoản Ultra/Pro (không watermark).",
        "en": "✅ Prioritizing Ultra/Pro accounts (no watermark).",
    },
    "tab3.tier": {
        "vi": "Hạng:",
        "en": "Tier:",
    },
    "tab3.credits": {
        "vi": "Tín dụng:",
        "en": "Credits:",
    },
    "tab3.label": {
        "vi": "Nhãn:",
        "en": "Label:",
    },
    "tab3.switch_u": {
        "vi": "Chuyển /u/<index>",
        "en": "Switch /u/<index>",
    },
    "tab3.save_account": {
        "vi": "Lưu / Cập Nhật Tài Khoản",
        "en": "Save / Update Account",
    },
    "tab3.reset_credits": {
        "vi": "Làm Mới Tín Dụng Đến Hạn",
        "en": "Reset Due Credits",
    },
    "tab3.refresh_ledger": {
        "vi": "Tải Lại Sổ Cái",
        "en": "Refresh Ledger",
    },
    "tab3.ledger_idle": {
        "vi": "Ledger: 0 tài khoản đã đăng ký",
        "en": "Ledger: 0 account(s) registered",
    },
    "tab3.ledger_no_file": {
        "vi": "Ledger: 0 tài khoản (chưa tạo accounts_ledger.json)",
        "en": "Ledger: 0 account(s) (accounts_ledger.json not created)",
    },
    "tab3.ledger_summary": {
        "vi": "Ledger: {count} tài khoản (Ultra={ultra}) | Tổng credit={credits}",
        "en": "Ledger: {count} account(s) (Ultra={ultra}) | Total credits={credits}",
    },
    "tab3.table_card": {
        "vi": "Phân Bổ Tier S / A / B & Nguồn Tài Nguyên Inbox / AI",
        "en": "Tier S / A / B Distribution & Inbox / AI Asset Resolution",
    },
    "tab3.table_idle": {
        "vi": "Chạy 'Lập Kịch Bản Tập' hoặc 'Quét inbox_clips/' để xem phân bổ Tier S/A/B.",
        "en": "Run 'Plan Episodes' or 'Scan inbox_clips/' to inspect Tier S/A/B scene mapping.",
    },
    # Tab 4: Visual & VFX
    "tab4.cam_card": {
        "vi": "Cài Đặt Camera & Chiều Sâu 3D Parallax Depth-Anything-V2",
        "en": "Depth-Anything-V2 3D Parallax & Camera Settings",
    },
    "tab4.cam_style": {
        "vi": "Kiểu Camera:",
        "en": "Camera Style:",
    },
    "tab4.enable_godot": {
        "vi": "Bật Godot 4.5.1 3D Capture ({status})",
        "en": "Enable Godot 4.5.1 3D Capture ({status})",
    },
    "tab4.reroll_card": {
        "vi": "Tạo Lại Cảnh / Cú Máy (Thác AI 0-Key / Đổi Seed + Cổng QA)",
        "en": "Scene Visual Re-roll (0-Key AI Waterfall / Force New Seed + QA Gate)",
    },
    "tab4.ep_num": {
        "vi": "Tập #:",
        "en": "Ep #:",
    },
    "tab4.reroll_scene": {
        "vi": "Cảnh cần tạo lại:",
        "en": "Re-roll Scene:",
    },
    "tab4.reroll_scene_btn": {
        "vi": "Tạo Lại Cảnh Đã Chọn",
        "en": "Re-roll Selected Scene",
    },
    "tab4.retake_shot": {
        "vi": "Quay Lại Cú Máy V3:",
        "en": "V3 Retake Shot:",
    },
    "tab4.retake_shot_btn": {
        "vi": "Quay Lại Cú Máy",
        "en": "Retake Shot",
    },
    "tab4.repair_card": {
        "vi": "Sửa Cú Máy Phẫu Thuật (Surgical Repair) & Contact Sheet 3 Khung",
        "en": "Surgical Shot Repair & 3-Frame Contact Sheet",
    },
    "tab4.defect_reason": {
        "vi": "Lý do lỗi:",
        "en": "Defect Reason:",
    },
    "tab4.delta_mode": {
        "vi": "Chế độ thời lượng:",
        "en": "Duration Mode:",
    },
    "tab4.delta_0": {
        "vi": "0ms (Khóa khung)",
        "en": "0ms (Frame-Locked)",
    },
    "tab4.delta_custom": {
        "vi": "Tùy chỉnh (ms)",
        "en": "Custom (ms)",
    },
    "tab4.delta_ms": {
        "vi": "delta_ms:",
        "en": "delta_ms:",
    },
    "tab4.corrective_prompt": {
        "vi": "Ghi chú sửa:",
        "en": "Corrective Prompt:",
    },
    "tab4.repair_shot_btn": {
        "vi": "🔧 Sửa Cú Máy Phẫu Thuật",
        "en": "🔧 Surgical Repair Shot",
    },
    "tab4.inspect_sheet_btn": {
        "vi": "🖼 Xem Contact Sheet 3 Khung",
        "en": "🖼 Preview 3-Frame Sheet",
    },
    "tab4.contact_sheet_idle": {
        "vi": "Bấm 'Xem Contact Sheet 3 Khung' hoặc 'Sửa Cú Máy Phẫu Thuật' để kiểm tra khung đầu/giữa/cuối.",
        "en": "Click 'Preview 3-Frame Sheet' or 'Surgical Repair Shot' to inspect start/mid/end frames.",
    },
    "tab4.vfx_card": {
        "vi": "Hiệu Ứng Quang Học Gaussian Mềm & Cổng Kiểm Soát QA (0-PNG Pipe FFmpeg)",
        "en": "Soft Gaussian Optical VFX & Visual QA Gate (0-PNG Direct FFmpeg Pipe)",
    },
    "tab4.info_text": {
        "vi": (
            "Đường ống Hình ảnh Điện ảnh MakingMovie (Không hình que V1):\n"
            "  - Dịch chuyển 3D từng pixel Depth-Anything-V2 (overscan 1.08x, song tuyến tính NumPy,\n"
            "    quỹ đạo ease_in_out_cubic + nhịp thở tiền cảnh)\n"
            "  - Trình ghép VFX quang học Gaussian mềm (Screen / Additive Glow: embers, spirit_mist,\n"
            "    night_rain, lightning, sword_aura, romantic_bokeh)\n"
            "  - Cổng QA cứng: unique_colors >= 8000, gradient_std >= 12.0, entropy >= 5.8, motion > 1.2\n\n"
            "Ưu tiên bộ mã hóa: h264_nvenc (dưới GPUMutex đơn tiến trình) -> libx264 dự phòng.\n"
            "Godot Binary: {godot_bin} (tồn tại={godot_ok})"
        ),
        "en": (
            "MakingMovie V2 Cinema Visual Pipeline (Zero V1 Stick Figures):\n"
            "  - Depth-Anything-V2 3D Per-Pixel Displacement (1.08x overscan, NumPy bilinear parallax,\n"
            "    ease_in_out_cubic trajectories + foreground micro-breathing)\n"
            "  - Soft Gaussian Optical VFX Compositor (Screen / Additive Glow: embers, spirit_mist,\n"
            "    night_rain, lightning, sword_aura, romantic_bokeh)\n"
            "  - Hard visual_qa_gate: unique_colors >= 8000, gradient_std >= 12.0, entropy >= 5.8, motion > 1.2\n\n"
            "Encoder Priority: h264_nvenc (under single-subprocess GPUMutex) -> libx264 fallback.\n"
            "Godot Binary: {godot_bin} (exists={godot_ok})"
        ),
    },
    # Tab 5: Audio & Subtitles
    "tab5.voice_card": {
        "vi": "Dàn Lồng Tiếng Việt Đa Giọng (edge-tts + Dự Phòng Offline)",
        "en": "Vietnamese Multi-Voice Role Cast (edge-tts + Offline Fallback)",
    },
    "tab5.preview_role": {
        "vi": "Vai thử giọng:",
        "en": "Preview Role:",
    },
    "tab5.test_voice": {
        "vi": "Nghe Thử Giọng Nói",
        "en": "Test Voice Synthesis",
    },
    "tab5.region": {
        "vi": "Vùng:",
        "en": "Region:",
    },
    "tab5.gender": {
        "vi": "Giới tính:",
        "en": "Gender:",
    },
    "tab5.age": {
        "vi": "Độ tuổi:",
        "en": "Age:",
    },
    "tab5.voice_preset": {
        "vi": "Mẫu Giọng:",
        "en": "Voice Preset:",
    },
    "tab5.dialogue_prompt": {
        "vi": "Lời Thoại Flow:",
        "en": "Dialogue Flow Prompt:",
    },
    "tab5.preserve_raw_audio": {
        "vi": "Giữ âm thanh gốc Flow riêng (raw_flow_audio)",
        "en": "Preserve separate raw Flow audio (raw_flow_audio)",
    },
    "tab5.mix_card": {
        "vi": "Nhạc Nền BGM, Âm Thanh Tùy Chỉnh & Kiểu Phụ Đề .ASS",
        "en": "BGM Mood, Custom Audio & .ASS Subtitle Styling",
    },
    "tab5.bgm_mood": {
        "vi": "Tâm trạng BGM:",
        "en": "BGM Mood:",
    },
    "tab5.sub_style": {
        "vi": "Kiểu Phụ Đề:",
        "en": "Subtitle Style:",
    },
    "tab5.burn_ass": {
        "vi": "Ghi Cứng .ASS",
        "en": "Burn-in .ASS",
    },
    "tab5.custom_bgm": {
        "vi": "Nhạc Nền Riêng:",
        "en": "Custom BGM:",
    },
    "tab5.pick_audio": {
        "vi": "Chọn .mp3/.wav",
        "en": "Pick .mp3/.wav",
    },
    # Tab 6: Render & Marathon
    "tab6.ctrl_card": {
        "vi": "Dựng Tập Phim, Nối Marathon Lossless & Demo Pilot 1-Click",
        "en": "Render Episode, Lossless Marathon Stitch & 1-Click Demo Pilot",
    },
    "tab6.resolution": {
        "vi": "Độ phân giải:",
        "en": "Resolution:",
    },
    "tab1.resolution": {
        "vi": "Chuẩn khung:",
        "en": "Resolution:",
    },
    "tab6.pause_at_keyframes": {
        "vi": "Dừng ở Keyframe (Stage 1)",
        "en": "Pause at Keyframes (Stage 1)",
    },
    "tab6.offline_4gb": {
        "vi": "Dự phòng Offline 4GB VRAM",
        "en": "Offline 4GB VRAM Fallback",
    },
    "tab6.offline_tts": {
        "vi": "TTS Offline (bỏ edge-tts)",
        "en": "Offline TTS (skip edge-tts)",
    },
    "tab6.legacy_depth3d": {
        "vi": "V2 Depth3D Cổ Điển",
        "en": "V2 Legacy Depth3D",
    },
    "tab6.pilot_scenes": {
        "vi": "Cảnh Pilot/Tập:",
        "en": "Pilot Scenes/Ep:",
    },
    "tab6.ep_num": {
        "vi": "Tập #:",
        "en": "Ep #:",
    },
    "tab6.render_ep": {
        "vi": "Dựng Tập Phim",
        "en": "Render Episode",
    },
    "tab6.marathon_eps": {
        "vi": "Các Tập Marathon:",
        "en": "Marathon Eps:",
    },
    "tab6.stitch_marathon": {
        "vi": "Nối Marathon",
        "en": "Stitch Marathon",
    },
    "tab6.run_demo_pilot": {
        "vi": "Chạy Demo Pilot (0-Quota)",
        "en": "Run Demo Pilot (0-Quota)",
    },
    "tab6.sample_30s": {
        "vi": "Xuất Thử Mẫu Phim 30s (Gate 0)",
        "en": "Export 30s Sample Movie (Gate 0)",
    },
    "tab6.render_1shot": {
        "vi": "🎬 Test Tạo 1 Cú Máy Đầu Tập (~12 Tín Dụng)",
        "en": "🎬 Test Render 1st Shot (~12 Credits)",
    },
    "tab6.batch_plan": {
        "vi": "📋 Xem Kế Hoạch Batch & Credit",
        "en": "📋 Preview Batch & Credit Plan",
    },
    "tab6.batch_plan_idle": {
        "vi": "Batch Plan: bấm '📋 Xem Kế Hoạch Batch & Credit' để ước lượng số lượt Flow.",
        "en": "Batch Plan: click '📋 Preview Batch & Credit Plan' to estimate Flow batches.",
    },
    "tab6.prog_card": {
        "vi": "Tiến Độ Trực Tiếp & Nhật Ký Dựng Phim",
        "en": "Live Progress & Render Console",
    },
    "tab6.console_idle": {
        "vi": "[Studio] Sẵn sàng. Mọi tệp nặng được ghi vào D:\\AI\\MakingMovieData (hoặc Data Root đã chọn).\n",
        "en": "[Studio] Ready. All heavy outputs write to D:\\AI\\MakingMovieData (or selected Data Root).\n",
    },
    # Dialogs
    "dialog.backup_title": {
        "vi": "Xác Nhận Tạo Backup Snapshot",
        "en": "Confirm Backup Snapshot",
    },
    "dialog.backup_body": {
        "vi": (
            "Tạo bản snapshot nhẹ (payload.zip + manifest.json) vào backups/?\n\n"
            "• Tự động kiểm tra fail-closed (py_compile, node --check, MV3 manifest, ProjectLog.md < 15 KB không BOM, không bí mật).\n"
            "• Loại trừ .git, __pycache__, FlowBrowserProfiles, D:\\AI\\MakingMovieData và toàn bộ secrets.\n\n"
            "Bạn có chắc chắn muốn tạo snapshot ngay bây giờ?"
        ),
        "en": (
            "Create a lightweight snapshot (payload.zip + manifest.json) under backups/?\n\n"
            "• Runs fail-closed checks (py_compile, node --check, MV3 manifest, ProjectLog.md < 15 KB no-BOM, zero secrets).\n"
            "• Excludes .git, __pycache__, FlowBrowserProfiles, D:\\AI\\MakingMovieData, and all secrets.\n\n"
            "Are you sure you want to create the snapshot now?"
        ),
    },
    # CLI strings
    "cli.root_desc": {
        "vi": "MakingMovie Studio — Đường Ống Dựng Phim Bộ Dài Tập Hybrid Quota & 0-Quota",
        "en": "MakingMovie Studio — Hybrid Quota & 0-Quota Long-Form Series Video Pipeline",
    },
    "cli.arg_lang": {
        "vi": "Ngôn ngữ giao diện CLI (vi hoặc en)",
        "en": "CLI interface language (vi or en)",
    },
    "cli.sub.analyze_ref": {
        "vi": "Phân tích nhịp cắt, bảng màu và phong cách từ video tham chiếu .mp4",
        "en": "Analyze reference .mp4 pacing, palette & style",
    },
    "cli.sub.init_project": {
        "vi": "Khởi tạo thư mục dự án, WorldBible & StoryMemory",
        "en": "Initialize project folder, WorldBible & StoryMemory",
    },
    "cli.sub.plan_episode": {
        "vi": "Lập kịch bản tập phim từ Ý tưởng, Tiểu thuyết (.txt/.md), hoặc Storyboard JSON",
        "en": "Plan episodes from Idea, Novel (.txt/.md), or Storyboard JSON",
    },
    "cli.sub.export_flow_pack": {
        "vi": "Xuất Google_Flow_Pack (prompt + bảng nhân vật)",
        "en": "Export Google_Flow_Pack (prompts + character sheet)",
    },
    "cli.sub.render_episode": {
        "vi": "Dựng tập phim MP4 đầy đủ giọng nói, BGM/SFX, VFX & phụ đề",
        "en": "Render an episode MP4 with voice, BGM/SFX, VFX & subtitles",
    },
    "cli.sub.stitch_marathon": {
        "vi": "Nối không mất dữ liệu các tập đã dựng thành Marathon MP4",
        "en": "Losslessly concatenate rendered episodes into a Marathon MP4",
    },
    "cli.sub.demo_pilot": {
        "vi": "Chạy Pilot Huyền Huyễn 2 tập 100%% 0-Quota + nối Marathon",
        "en": "Run 100%% 0-Quota 2-episode Fantasy pilot + Marathon stitch",
    },
    "cli.sub.flow_slots": {
        "vi": "Liệt kê/tạo hồ sơ trình duyệt Google Flow đa slot & kiểm tra sức khỏe bridge",
        "en": "List/create multi-slot Google Flow browser profiles & check bridge health",
    },
    "cli.sub.launch_flow_slot": {
        "vi": "Mở trình duyệt chống điều tiết cho một slot Google Flow",
        "en": "Launch an anti-throttle browser instance for a Google Flow slot",
    },
    "cli.sub.render_sample_30s": {
        "vi": "Dựng phim mẫu Gate 0 ~30 giây 100%% chuyển động sinh AI",
        "en": "Render Gate 0 ~30s 100%% generative-motion sample movie",
    },
    "cli.sub.flow_accounts": {
        "vi": "Quản lý tài khoản Google Flow đa slot, tín dụng & kế hoạch batch",
        "en": "Manage multi-slot Google Flow accounts, credits & batch plans",
    },
    "cli.sub.backup": {
        "vi": "Tạo snapshot dự án nhẹ theo yêu cầu & khôi phục có kiểm chứng (không bao giờ tự động)",
        "en": "On-demand lightweight project snapshot & verified restore (never automatic)",
    },
    "cli.sub.repair_shot": {
        "vi": "Sửa chữa phẫu thuật một cú máy lỗi (giữ liên tục & đồng bộ âm thanh/phụ đề)",
        "en": "Surgically regenerate and restitch a single defective shot",
    },
    "cli.arg.script": {
        "vi": "Đường dẫn kịch bản UTF-8 .txt/.md để nạp Style Bank (0-Quota)",
        "en": "Path to UTF-8 .txt/.md script for 0-Quota Style Bank ingestion",
    },
    "cli.arg.video_type": {
        "vi": "Mã loại video trong Style Bank (vd: xianxia_3d_cg, custom_doc)",
        "en": "Style Bank video_type identifier",
    },
    "cli.arg.aspect_ratio": {
        "vi": "Tỷ lệ khung hình cho Style Bank (16:9 hoặc 9:16)",
        "en": "Aspect ratio for Style Bank profile (16:9 or 9:16)",
    },
    "cli.arg.allow_aspect_override": {
        "vi": "Cho phép ghi đè profile Style Bank khi khác tỷ lệ khung hình",
        "en": "Allow overwriting existing Style Bank aspect ratio",
    },
    "cli.arg.auto_branch": {
        "vi": "Tự tạo nhánh video_type__9x16 khi xung đột tỷ lệ khung hình",
        "en": "Auto-branch video_type when aspect ratio conflicts",
    },
    "cli.arg.target_runtime": {
        "vi": "Thời lượng mục tiêu tập phim (giây) cho Pass 1",
        "en": "Target episode runtime (seconds) for Pass 1 pacing",
    },
    "cli.arg.pass_stage": {
        "vi": "Chạy bước kịch bản 4-Pass (1, 23, 4, hoặc all)",
        "en": "Run 4-pass screenwriting stage (1, 23, 4, or all)",
    },
    "cli.arg.lock_pass": {
        "vi": "Khóa checkpoint giai đoạn workflow (1, 23, hoặc 4)",
        "en": "Lock workflow stage checkpoint (1, 23, or 4)",
    },
    "cli.arg.force": {
        "vi": "Bắt buộc ghi đè giai đoạn đã khóa hoặc bỏ qua cổng draft",
        "en": "Force overwrite of locked stage or bypass draft gate",
    },
    "cli.arg.shot_id": {
        "vi": "Mã cú máy cần sửa (vd: scene_001_shot_01)",
        "en": "Shot ID to repair (e.g. scene_001_shot_01)",
    },
    "cli.arg.defect_reason": {
        "vi": "Nhãn lỗi (anatomy_hands, anatomy_limbs, face_drift, prop_merge, motion_freeze)",
        "en": "Defect reason tag (anatomy_hands, anatomy_limbs, face_drift, prop_merge, motion_freeze)",
    },
    "cli.arg.corrective_prompt": {
        "vi": "Hướng dẫn sửa bổ sung chèn vào prompt cú máy",
        "en": "Additional corrective prompt guidance for the shot",
    },
    "cli.arg.max_hops": {
        "vi": "Số cú máy kế tiếp tối đa được phép đồng bộ lại (mặc định: 1)",
        "en": "Maximum downstream continuity repair hops (default: 1)",
    },
    # CLI common/command arguments
    "cli.arg.data_root": {
        "vi": "Thư mục gốc lưu dữ liệu dự án",
        "en": "Project data root directory",
    },
    "cli.arg.slug": {
        "vi": "Mã định danh dự án (tên thư mục)",
        "en": "Project slug (directory name)",
    },
    "cli.arg.episode": {
        "vi": "Số thứ tự tập phim",
        "en": "Episode number",
    },
    "cli.arg.json": {
        "vi": "In kết quả dạng JSON chuẩn máy đọc",
        "en": "Print machine-readable JSON output",
    },
    "cli.arg.video": {
        "vi": "Đường dẫn video tham chiếu .mp4/.mov/.mkv",
        "en": "Path to reference .mp4/.mov/.mkv",
    },
    "cli.arg.out_json": {
        "vi": "Đường dẫn tệp JSON đầu ra tùy chọn",
        "en": "Optional output JSON path",
    },
    "cli.arg.save_preset_id": {
        "vi": "Lưu GenrePreset suy xuất dưới mã ID này",
        "en": "Save derived GenrePreset under this ID",
    },
    "cli.arg.display_name": {
        "vi": "Tên hiển thị cho preset tùy chỉnh",
        "en": "Display name for saved custom preset",
    },
    "cli.arg.base_genre": {
        "vi": "Mã thể loại gốc",
        "en": "Base genre preset ID",
    },
    "cli.arg.custom_presets_dir": {
        "vi": "Thư mục chứa các preset tùy chỉnh",
        "en": "Custom presets folder",
    },
    "cli.arg.sample_sec": {
        "vi": "Tổng số giây lấy mẫu giới hạn",
        "en": "Total bounded sample seconds",
    },
    "cli.arg.threshold": {
        "vi": "Ngưỡng cắt cảnh FFmpeg",
        "en": "FFmpeg scene cut threshold",
    },
    "cli.arg.title": {
        "vi": "Tiêu đề bộ phim",
        "en": "Series title",
    },
    "cli.arg.genre": {
        "vi": "Mã thể loại preset (vd: xianxia_3d_cg, urban_modern, action_martial, ...)",
        "en": "Genre preset ID (e.g. xianxia_3d_cg, urban_modern, action_martial, western_magic, mystery_detective, slice_of_life_healing)",
    },
    "cli.arg.subtitle_style": {
        "vi": "Ghi đè kiểu phụ đề tùy chọn",
        "en": "Optional subtitle style override",
    },
    "cli.arg.idea": {
        "vi": "Gợi ý ý tưởng kịch bản ngắn",
        "en": "Short story idea prompt",
    },
    "cli.arg.legacy_depth3d": {
        "vi": "Dùng chế độ V2 depth3d/zoompan cổ điển thay vì chuyển động sinh AI V3",
        "en": "Use legacy V2 depth3d/zoompan fallback instead of V3 generative motion",
    },
    "cli.arg.flow_model": {
        "vi": "Model Google Flow mặc định (omni_flash ~12 tín dụng/video)",
        "en": "Default Google Flow model mode (default: omni_flash ~12 credits/video)",
    },
    "cli.arg.voice_region": {
        "vi": "Giọng vùng miền tiếng Việt mặc định (bac, trung, nam)",
        "en": "Default Vietnamese regional voice accent (bac, trung, nam)",
    },
    "cli.arg.dialogue_mode": {
        "vi": "Chế độ prompt thoại tiết kiệm tín dụng (closeup_only, always_silent, all_visible_speakers)",
        "en": "Credit-saving Flow dialogue prompt mode (closeup_only, always_silent, all_visible_speakers)",
    },
    "cli.arg.flow_pool_policy": {
        "vi": "Chính sách điều phối pool tài khoản Flow (ultra_priority, free_pool, balanced)",
        "en": "Multi-account Flow pool routing policy (ultra_priority, free_pool, balanced)",
    },
    "cli.arg.allow_wm_free": {
        "vi": "Cho phép rơi về tài khoản Free (phát cảnh báo watermark)",
        "en": "Allow fallback to Free accounts (emits visible watermark warning)",
    },
    "cli.arg.no_preserve_raw_audio": {
        "vi": "Tắt tách track âm thanh gốc riêng từ clip Google Flow",
        "en": "Disable extracting separate raw_flow_audio track from Google Flow clips",
    },
    "cli.arg.novel": {
        "vi": "Đường dẫn tệp tiểu thuyết UTF-8 .txt/.md",
        "en": "Path to UTF-8 novel .txt/.md file",
    },
    "cli.arg.storyboard": {
        "vi": "Đường dẫn tệp storyboard .json trực tiếp",
        "en": "Path to direct storyboard .json file",
    },
    "cli.arg.episode_override": {
        "vi": "Ghi đè số tập (cho Storyboard JSON)",
        "en": "Episode number override (storyboard JSON)",
    },
    "cli.arg.episodes_count": {
        "vi": "Số tập cần lập kịch bản",
        "en": "Number of episodes to plan",
    },
    "cli.arg.scenes_count": {
        "vi": "Số cảnh mỗi tập",
        "en": "Scenes per episode",
    },
    "cli.arg.target_sec": {
        "vi": "Thời lượng mục tiêu mỗi tập (giây)",
        "en": "Target duration per episode (sec)",
    },
    "cli.arg.v3_shots": {
        "vi": "Chạy ShotDirector tách cú máy 3.5-5.5 giây",
        "en": "Run ShotDirector 3.5-5.5s shot splitting",
    },
    "cli.arg.no_v3_shots": {
        "vi": "Bỏ qua tách cú máy ShotDirector",
        "en": "Skip ShotDirector shot splitting",
    },
    "cli.arg.all_tiers": {
        "vi": "Bao gồm cả cảnh TIER_B ngoài TIER_S/A",
        "en": "Include TIER_B scenes in addition to TIER_S/A",
    },
    "cli.arg.no_burn_subs": {
        "vi": "Chỉ xuất .srt/.ass, không ghi cứng vào video",
        "en": "Output .srt/.ass only without burning into video",
    },
    "cli.arg.offline_tts": {
        "vi": "Ép dùng TTS offline (bỏ qua edge-tts mạng)",
        "en": "Force offline TTS fallback (skip edge-tts network)",
    },
    "cli.arg.bgm": {
        "vi": "Đường dẫn nhạc nền BGM .mp3/.wav tùy chọn",
        "en": "Optional custom BGM .mp3/.wav path",
    },
    "cli.arg.use_godot": {
        "vi": "Bật chụp cảnh Godot 4.5.1 tùy chọn",
        "en": "Enable optional Godot 4.5.1 scene capture",
    },
    "cli.arg.reroll_scene": {
        "vi": "Mã cảnh cần tạo lại với force_reroll=True (có thể lặp nhiều lần)",
        "en": "Optional scene ID to regenerate with force_reroll=True (can be repeated)",
    },
    "cli.arg.require_gen": {
        "vi": "Bắt buộc chế độ chuyển động sinh AI 100%% theo cú máy V3",
        "en": "Enforce V3 shot-directed 100%% generative motion",
    },
    "cli.arg.flow_port": {
        "vi": "Cổng HTTP FlowStudioBridge cục bộ (mặc định: 5695)",
        "en": "Local FlowStudioBridge HTTP port (default: 5695)",
    },
    "cli.arg.max_shots": {
        "vi": "Giới hạn xem trước tiết kiệm tín dụng: chỉ dựng N cú máy đầu",
        "en": "Credit-safe preview cap: render only the first N generative shots (e.g. --max-shots 1)",
    },
    "cli.arg.episodes_list": {
        "vi": "Danh sách số tập theo thứ tự (vd: 1 2)",
        "en": "Ordered episode numbers (e.g. 1 2)",
    },
    "cli.arg.out_mp4": {
        "vi": "Đường dẫn tệp MP4 đầu ra",
        "en": "Output .mp4 path",
    },
    "cli.arg.min_free_gib": {
        "vi": "Dung lượng trống tối thiểu yêu cầu (GiB)",
        "en": "Minimum free disk space required (GiB)",
    },
    "cli.arg.create_slot": {
        "vi": "Tạo hồ sơ slot_<N> tiếp theo",
        "en": "Create the next slot_<N> profile",
    },
    "cli.arg.browser": {
        "vi": "Trình duyệt ưu tiên (auto, msedge, brave, chrome)",
        "en": "Preferred browser ID (auto, msedge, brave, chrome)",
    },
    "cli.arg.custom_exe": {
        "vi": "Đường dẫn tệp thực thi Chromium tùy chọn",
        "en": "Optional custom Chromium executable path",
    },
    "cli.arg.inspect_dom": {
        "vi": "Kiểm tra DOM 0-tín dụng trên tab Flow đang mở",
        "en": "Zero-credit DOM inspection on active Flow tab",
    },
    "cli.arg.harvest_out": {
        "vi": "Gặt video sẵn có 0-tín dụng trên tab Flow về đường dẫn .mp4",
        "en": "Zero-credit harvest of existing video on active Flow tab to .mp4 path",
    },
    "cli.arg.slot_id": {
        "vi": "Mã slot trình duyệt (mặc định: slot_1)",
        "en": "Slot ID (default: slot_1)",
    },
    "cli.arg.copy_token": {
        "vi": "Sao chép flow_bridge_token vào clipboard",
        "en": "Copy flow_bridge_token to clipboard",
    },
    "cli.arg.mock_worker": {
        "vi": "Gắn LocalMockFlowWorker để kiểm chứng Gate 0 offline",
        "en": "Attach LocalMockFlowWorker for offline Gate 0 verification",
    },
    "cli.arg.resolution": {
        "vi": "Cấu hình độ phân giải đầu ra",
        "en": "Output resolution profile",
    },
    "cli.arg.accts_list": {
        "vi": "Liệt kê tài khoản Flow đã đăng ký và số dư",
        "en": "List registered Flow accounts and balances",
    },
    "cli.arg.accts_add": {
        "vi": "Thêm hoặc cập nhật tài khoản Flow vào sổ cái tín dụng",
        "en": "Add or update a Flow account in the credit ledger",
    },
    "cli.arg.accts_update_credits": {
        "vi": "Cập nhật tín dụng còn lại cho một tài khoản",
        "en": "Update remaining credits for an account",
    },
    "cli.arg.accts_reset": {
        "vi": "Đặt lại tín dụng tài khoản (hoặc làm mới các tài khoản đến hạn)",
        "en": "Reset account credits (or refresh all due resets)",
    },
    "cli.arg.accts_plan_batches": {
        "vi": "Xem trước các batch cú máy phân bổ theo tín dụng đa tài khoản",
        "en": "Preview credit-aware multi-account shot batches",
    },
    "cli.arg.accts_u": {
        "vi": "Chỉ số Google authuser 0..9 (/u/<index>)",
        "en": "Google authuser index 0..9 (/u/<index>)",
    },
    "cli.arg.accts_account": {
        "vi": "Mã tài khoản (vd: slot_1:u0)",
        "en": "Account ID (e.g. slot_1:u0)",
    },
    "cli.arg.accts_tier": {
        "vi": "Hạng tài khoản (free, plus, pro, ultra)",
        "en": "Account tier (free, plus, pro, ultra)",
    },
    "cli.arg.accts_credits": {
        "vi": "Giá trị tín dụng còn lại",
        "en": "Remaining credits value",
    },
    "cli.arg.accts_reset_period": {
        "vi": "Chu kỳ làm mới tín dụng (daily, monthly)",
        "en": "Credit reset cadence",
    },
    "cli.arg.accts_label": {
        "vi": "Nhãn hiển thị cho tài khoản",
        "en": "Display label for account",
    },
    "cli.arg.bak_create": {
        "vi": "Tạo bản snapshot có kiểm chứng vào backups/ theo yêu cầu",
        "en": "Explicitly create a verified snapshot under backups/",
    },
    "cli.arg.bak_label": {
        "vi": "Thẻ nhãn snapshot (mặc định: manual)",
        "en": "Snapshot label tag (default: manual)",
    },
    "cli.arg.bak_run_tests": {
        "vi": "Chạy toàn bộ unittest khi kiểm tra trước backup",
        "en": "Run full unittest suite during pre-backup checks",
    },
    "cli.arg.bak_list": {
        "vi": "Liệt kê các snapshot trong backups/",
        "en": "List snapshots under backups/",
    },
    "cli.arg.bak_verify": {
        "vi": "Kiểm chứng thư mục hoặc nhãn snapshot",
        "en": "Verify snapshot directory or label",
    },
    "cli.arg.bak_restore": {
        "vi": "Khôi phục snapshot đã kiểm chứng theo thư mục hoặc nhãn",
        "en": "Restore verified snapshot directory or label",
    },
    "cli.arg.bak_target": {
        "vi": "Thư mục đích cho --restore",
        "en": "Target directory for --restore",
    },
    "cli.arg.bak_overwrite": {
        "vi": "Cho phép khôi phục vào thư mục đích không rỗng",
        "en": "Allow restoring into non-empty target directory",
    },
    "cli.arg.bak_repo_root": {
        "vi": "Ghi đè thư mục gốc repo (mặc định: gốc MakingMovie)",
        "en": "Repository root override (default: MakingMovie root)",
    },
    "cli.arg.validate_continuity": {
        "vi": "Kiểm tra nhất quán cảnh-diễn viên (C1–C4) và lưu trạng thái cảnh/giọng/tuổi",
        "en": "Validate scene-cast continuity (C1–C4) and report persisted scene/voice/age state",
    },
    "cli.arg.strict_continuity": {
        "vi": "Báo lỗi và dừng nếu phát hiện vi phạm nhất quán cảnh-diễn viên (C1–C4)",
        "en": "Fail closed on C1–C4 scene-cast continuity violations",
    },
    "cli.arg.list_voices": {
        "vi": "Liệt kê danh sách mẫu giọng tiếng Việt hiện có",
        "en": "List available Vietnamese voice presets",
    },
    "cli.arg.include_npc": {
        "vi": "Bao gồm cả bộ giọng nhân vật & NPC phân hóa theo độ tuổi (miền Bắc)",
        "en": "Include Northern character & age-differentiated NPC voice presets",
    },
    "tab2.saved_scene_states": {
        "vi": "Trạng Thái Cảnh Đã Lưu (Saved Scene States)",
        "en": "Saved Scene States",
    },
    "tab2.saved_voice_states": {
        "vi": "Trạng Thái Giọng Đã Lưu (Saved Voice States)",
        "en": "Saved Voice States",
    },
    "tab2.saved_age_snapshots": {
        "vi": "Ảnh Chụp Tuổi Đã Lưu (Saved Age Snapshots)",
        "en": "Saved Age Snapshots",
    },
    "tab5.include_npc": {
        "vi": "Hiện giọng Nhân Vật & NPC theo tuổi (miền Bắc)",
        "en": "Show Character & Age-Differentiated NPC Voices (Bac)",
    },
    "cli.arg.pause_at_keyframes": {
        "vi": "Dừng sau Bước 1 (sinh 5 ảnh góc máy cố định & bảng storyboard_contact_sheet.png để duyệt trục 180 độ)",
        "en": "Pause after Stage 1 (generate tripod setup keyframes & storyboard_contact_sheet.png for 180-degree QA)",
    },
    "cli.arg.offline_4gb": {
        "vi": "Bật tầng dự phòng tạo video offline 4GB VRAM (Wan2.1 / FastWan2.2 qua sd-cli.exe, 0 tự tải model)",
        "en": "Enable opt-in 4GB VRAM offline video fallback (Wan2.1 / FastWan2.2 via sd-cli.exe, 0 auto-download)",
    },
    "cli.arg.zero_narrator": {
        "vi": "Bật chế độ điện ảnh 0 lời dẫn truyện (truyền tải hoàn toàn qua hành động thị giác và thoại giao tiếp nhân vật)",
        "en": "Enable strict zero-narrator cinema mode (pure visual storytelling and natural character dialogue)",
    },
    "cli.arg.brief_to_14block": {
        "vi": "Biên dịch tóm tắt ý chính thành kịch bản chuẩn 14 mục (Google Flow 8-10s và HappyWan/Seedance 15s) kèm kiểm tra cơ học A1-A4",
        "en": "Compile concise core brief into 14-section cinema blocks (Flow 8-10s and HappyWan/Seedance 15s) with A1-A4 audit",
    },
    "cli.arg.draft_review": {
        "vi": "Xuất bản nháp MultiShot_15s_Pack để người dùng duyệt trước khi tốn credit tạo video",
        "en": "Export MultiShot_15s_Pack draft for user approval before spending video credits",
    },
    "cli.arg.export_format": {
        "vi": "Định dạng pack xuất ra (standard hoặc happywan15s cho 14-block đa góc)",
        "en": "Export pack format (standard or happywan15s for 14-section multi-shot blocks)",
    },
    "cli.arg.audio_lipsync_strategy": {
        "vi": "Chiến lược thoại và khớp khẩu hình (hybrid_native_first, tts_plus_musetalk, tts_only)",
        "en": "Speech and lip-sync strategy (hybrid_native_first, tts_plus_musetalk, tts_only)",
    },
    "cli.arg.identity_qa": {
        "vi": "Bật/tắt cổng kiểm tra khuôn mặt và độ tuổi InsightFace ONNX (A5-A7)",
        "en": "Enable or disable InsightFace ONNX identity and age-band QA gate (A5-A7)",
    },
    "cli.arg.multi_angle_grid": {
        "vi": "Bật/tắt sinh lưới 2x2 đa góc từ @Image 1 ở Giai đoạn 1",
        "en": "Enable or disable Stage 1 2x2 multi-angle anchor grid from @Image 1",
    },
}


def normalize_language(lang: str | None) -> str:
    """Normalize a language code to 'vi' or 'en' with DEFAULT_LANGUAGE fallback."""
    if lang is None:
        return DEFAULT_LANGUAGE
    cleaned = str(lang).strip().lower()
    if cleaned in SUPPORTED_LANGUAGES:
        return cleaned
    if cleaned.startswith("en"):
        return "en"
    if cleaned.startswith("vi"):
        return "vi"
    return DEFAULT_LANGUAGE


def t(key: str, lang: str = DEFAULT_LANGUAGE, **kwargs: Any) -> str:
    """Resolve a localized string key with safe fallback and formatting."""
    norm = normalize_language(lang)
    entry = STRINGS.get(key)
    if entry is None:
        template = key
    else:
        template = (
            entry.get(norm)
            or entry.get(DEFAULT_LANGUAGE)
            or entry.get("en")
            or key
        )
    if not kwargs:
        return template
    try:
        return template.format(**kwargs)
    except (KeyError, ValueError, IndexError):
        return template


def ui_prefs_path(data_root: str | Path | None = None) -> Path:
    """Return path to <data_root>/_shared_state/ui_prefs.json."""
    root = Path(str(data_root).strip() if data_root is not None and str(data_root).strip() else DEFAULT_DATA_ROOT)
    return root / UI_PREFS_RELPATH


def load_ui_language(data_root: str | Path | None = None) -> str:
    """Safely load persisted UI language preference, defaulting to DEFAULT_LANGUAGE."""
    prefs_file = ui_prefs_path(data_root)
    if not prefs_file.is_file():
        return DEFAULT_LANGUAGE
    try:
        payload = read_json(prefs_file)
    except Exception:
        return DEFAULT_LANGUAGE
    if not isinstance(payload, dict):
        return DEFAULT_LANGUAGE
    return normalize_language(payload.get("ui_language"))


def save_ui_language(data_root: str | Path | None, lang: str) -> Path:
    """Atomically persist UI language preference to <data_root>/_shared_state/ui_prefs.json."""
    norm = normalize_language(lang)
    prefs_file = ui_prefs_path(data_root)
    payload = {
        "version": 1,
        "ui_language": norm,
        "updated_at": utc_now_iso(),
    }
    return atomic_write_json(prefs_file, payload)


__all__ = [
    "SUPPORTED_LANGUAGES",
    "DEFAULT_LANGUAGE",
    "UI_PREFS_RELPATH",
    "STRINGS",
    "normalize_language",
    "t",
    "ui_prefs_path",
    "load_ui_language",
    "save_ui_language",
]
