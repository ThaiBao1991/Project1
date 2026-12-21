# MakingMovie Studio — ProjectLog

> Full V2 & V3.0–V3.1 logs archived at `docs/archive/ProjectLog_V2_V3_Archive.md`.

## V2 & V3 Summary (2026-12-05 — 2026-12-06)
- **V2 Foundation**: 9 dataclasses + atomic UTF-8 JSON I/O (`models.py`), `WorldBible`/`StoryMemory` (`story_engine.py`), `Google_Flow_Pack/` + `inbox_clips/` (`quota_bridge.py`), `edge-tts`/`sherpa_onnx`/procedural BGM+SFX (`audio_engine.py`), `.srt`/`.ass` (`subtitle_engine.py`), `GPUMutex` NVENC/CPU + lossless `concat -c copy` Marathon (`render_pipeline.py`), CustomTkinter 6-tab studio (`app.py`), and CLI (`cli.py`).
- **V3 / V3.1 Generative-Motion & AskCpl-Style Edge Bridge**: `ShotDirector` (`3.0s–5.5s` `1.0x` shot splitting + `first_last_chain`), `MakingMovieFlowAddon/` MV3 + `127.0.0.1:5695` `FlowStudioBridge` + `CdpFlowSlotDriver` (`slot_1 -> CDP 9331`, `isTrusted: true`, `omni_flash` default, `--max-shots 1`), `check_non_rigid_video_motion` (`4x4` + `12x16` sub-tiles), multi-`hf_tokens` rotation (`zerogpu_anon` fast-fail), and live Edge E2E verified (`147/147` tests PASS).

## 2026-12-06 → 2026-12-09 — V4/V5.0-V5.3, Live Flow sc_01, V4.0 Zero-Narrator 124m
- Chi tiết đầy đủ (V4 M1-M4, V5.0 M1-M5, V5.1 continuity/northern voices, V5.2 floorplan/720p24 offline adapter, V5.3 causal storytelling + 1080p24 opening trilogy 27/27 shots, live renders 44.60s/74.875s/83.708s) đã lưu tại `docs/archive/ProjectLog_20261206_20261209_Archive.md`.
- Số liệu test tại các mốc đó: 195 → 239 → 251 → 257 unittest PASS.

## 2026-12-10 - Backup "bản 10.12.2026 ultra" (`backups/`)
- Tạo snapshot on-demand đúng `backups/README.md` bằng `python -X utf8 cli.py backup --create --label "ban-10-12-2026-ultra"` -> đích `backups/<stamp>_ban-10-12-2026-ultra/` (`payload.zip` + `manifest.json` SHA-256). **Pre-Backup Gate PASS** (`py_compile` toàn bộ `.py`, `node --check` addon + MV3, `ProjectLog.md` < 15.360 byte không BOM, 0 file secret, ổ >= 0.5 GiB) với **77 file** (allowlist: `making_movie/`, `MakingMovieFlowAddon/`, `tests/`, `docs/`, `app.py`, `cli.py`, `run_online_flow_test.py`, `README.md`, `ProjectLog.md`, `.gitignore`); loại `.git/`, `__pycache__/`, `backups/`, `logs/`, `tmp/`, venv.
- **Verify PASS 77/77** — `payload.zip` 798,3 KiB, SHA-256 `a9e5fca062ccd39b...`, `manifest.json` khớp từng file, 0 lỗi; note `NOTE-ban-10.12.2026-ultra.txt` đặt cạnh snapshot. Phục hồi: `cli.py backup --restore "20261210_160646_ban-10-12-2026-ultra" --target <dir>`.

## 2026-12-11 — Nhóm A (A1–A6) + Nhóm B (quy trình kịch bản): **337/337 test PASS**
- **A1 khẩu hình thoại**: `repair_dialogue_coverage` + `audit_dialogue_coverage` (`shot_director.py`) — tự tạo `SETUP_LIPSYNC_*` cho shot thoại thiếu cận, ép setup CU/OTS/MCU thấy người nói; verify thật ep001: spoken **3/21 → 20/21**, prompt 20/20 chứa nguyên văn thoại.
- **A2 mặt nhân vật**: `_identity_lock_clause` trong retry (`video_motion_router.py`) + `check_face_identity`/`compute_face_embedding` (`visual_qa_gate.py`, opt-in ArcFace ONNX — user cấp `config.face_identity_onnx_path` hoặc `<data>/models/face/arcface.onnx`).
- **A3 letterbox 2.39:1**: config `output_aspect_ratio=2.39`, `film_grain_strength=6`, `cinematic_grade=True` (`models.py`); `letterbox_dims` + `build_cinematic_finishing_vf` (`visual_vfx.py`) — picture lấp chiều rộng, bar 139/139px @1080p (1920×802 ≈ 2.391), grain+grade chạy **trước** thanh đen; QA frame lấy từ `concat_v_mp4` để entropy không bị thanh đen kéo giảm.
- **A4 loudness**: `measure_loudness`/`normalize_loudness`/`check_audio_loudness` (`audio_engine.py`), 2-pass `I=-23:TP=-2:LRA=7` — phim cũ −16,5 LUFS → mix mới tự về **−23**; gate skip clip <3s.
- **A5 QA gate cuối render** (`render_pipeline.py` sau `final_info`): `check_letterbox_aspect` (thanh trên làm chuẩn), `check_audio_loudness`, `audit_dialogue_coverage` (≥95%), `check_face_identity` — ghi `qa_gate_report.json`; `enforce_qa=True` → raise.
- **A6 chất lượng kịch bản**: `spellcheck_vietnamese` + `rubric_dialogue_lines` (`story_engine.py`) và `validate_subtitle_cues` (`subtitle_engine.py`) — từ lóng (`ko`,`dc`,`vs`…), thiếu dấu, trắng/dấu câu, đọc >3.5 từ/giây, cue <0.35s/chồng lấn; wire vào gate dạng **warning**.
- **Nhóm B — quy trình 8 bước**: `docs/KICH_BAN_QUY_TRINH.md`; tool `tools/kich_ban/` (`gen_scene_yaml.py`, `validate_script.py` exit 0/1/2, `report.py --strict` cho Master Script Lock); mẫu `docs/kich_ban/TEMPLATE_sc_XX.yaml` + `sc_01.yaml` (0 lỗi, coverage 100%, rubric 100/100).
- **Test**: **337/337 PASS** (294 → 337) — gồm encode ffmpeg thật đo pixel letterbox và loudnorm thật −23±1; log mục 12-06→12-09 nén sang `docs/archive/ProjectLog_20261206_20261209_Archive.md`.
- **Chưa làm**: lip sync thật (MuseTalk/Wav2Lip — chờ weight user cấp), F5-TTS trẻ em, render lại ep001 lấy số liệu trước/sau; chưa commit.

## 2026-12-12 — Nâng cấp C1–C5 (trôi ảnh, khẩu hình, nhân vật, giọng tuổi, bối cảnh): **372/372 test PASS**
- **C1 chống trôi ảnh**: `check_episode_visual_continuity` (`visual_qa_gate.py`) — so frame cuối scene i vs frame đầu scene i+1 bằng histogram 16-bin + luma MAD; cùng `setting_key` mà lệch → **blocker** (`enforce_qa`), khác bối cảnh = cut chỉ đo (cảnh báo khi luma_mad > 0.60); segment thiếu/rỗng → failure, không trích được frame (thử 3 timestamp) → warning trung thực. Nối vào gate cuối render qua `seg_meta` (scene_id + setting_key theo từng seg).
- **C2 khớp khẩu hình theo ngôn ngữ**: module mới `lip_sync_engine.py` — 8 profile ngôn ngữ (`vi/en/ja/ko/zh/fr/es/de`, mono 16 kHz cho model), `resolve_lipsync_backend` (MuseTalk → Wav2Lip fallback, **cấm auto-download**, thiếu weight → `LipSyncWeightsMissing` + hướng dẫn), `standardize_audio_for_model` (ffmpeg mono 16k), `build_lipsync_command` (venv `mm_ai`, có `--no-download`), `check_lipsync_alignment` (audio↔video ≤ 0.25s, audio phủ ≥ 85% shot lipsync) — wire vào gate render (warning) + check script-time trong `validate_script` (error).
- **C3 nhân vật**: validate kèm `bible=` → mọi `char_id` phải có trong `bible.characters`; render gate: `face_identity_onnx_path` cấu hình mà file thiếu → **blocker**, chưa cấu hình → warning hướng dẫn.
- **C4 giọng theo độ tuổi**: `validate_script` đối chiếu `voice_profile_id` với `resolve_character_voice_at_tick(speaker, timeline_tick)` — sai tuổi → error (`--allow-voice-override` hạ warning), profile không tồn tại → error, thiếu → warning.
- **C5 khung cảnh**: `setting_key` bắt buộc + thuộc registry chuẩn (13 setting Thánh Gióng từ doc 03 + `_DEFAULT_LOCATIONS(_EN)` + `_SETTING_DESC_EN` + `bible.locations`), shot lệch bối cảnh → error, `sub_zone_id` phải thuộc `sub_zones`, shot đầu cảnh `chain_from_prev_last_frame` → warning.
- **Tooling**: `validate_script.py` exit 0/1/2, glob dùng `glob.glob` (pathlib 3.14 cấm pattern tuyệt đối); runbook `docs/KICH_BAN_QUY_TRINH.md` cập nhật checklist 11 mục + bảng nghiệm thu có `visual_continuity`/`lipsync_alignment`.
- **Test**: `tests/test_c1_c5_gates.py` (35 test, có encode ffmpeg thật: red/blue clip đo trôi ảnh, wav stereo 44.1k → mono 16k); suite **372/372 PASS** (337 → 372).
- **Validate dữ liệu thật ep001** (export 3 cảnh từ storyboard): C2/C4/C5 = 0 lỗi; bắt lỗi thật: `narration_text` còn chứa lời dẫn (legacy), coverage 75%/0%/0% (shot chưa có setup cận — A1 repair chạy lúc render), 19 dòng thoại đọc > 3.5 từ/giây, `'thi' thiếu dấu` ở sc_02 → cần sửa ở nguồn trước lần render sau.
## 2026-12-12 (sau) - Render lại ep001 thật: nghiệm thu trước/sau + sửa bug C3
- Chạy thật `cli.py render-episode --slug thanh_giong_90m --episode 1` (2 lần; 27 shot tái dùng cache Flow, không tốn credit sinh mới): **83,79s / 95,12 MB / h264_nvenc 1920x1080 24fps**, subtitle SRT+ASS, 4 stem audio.
- **QA gate (`qa_gate_report.json`) - 5/5 pass**: loudness **I=-23,59 LUFS** (TP -7,87 dBTP), aspect **2,391** (picture 1920x803, bar top=138/bottom=140px), dialogue coverage **20/20 = 100%** (trước A1: 3/21), `visual_continuity` pass (0 failure), `lipsync_alignment` pass. Đo pixel độc lập: thanh trên/duoi RGB(0,0,0) tuyệt đối.
- **Warnings còn lại (11)**: 3 fallback TTS (sherpa+foley), 1 anatomy guard, 4 transition continuity (hist_cosine 0,789-0,890, luma_mad 0,23-0,26 - khác bối cảnh nên chỉ đo), 3 ẩn (rubric score, 8 cue đọc >21 ký tự/giây, face_identity chưa bật) - CLI in `warnings[:8]`.
- **Sửa bug C3** (`render_pipeline.py`): nhánh `elif/else` face_identity nằm lồng trong `if face_onnx.is_file()` → khi chưa có ONNX thì im lặng; tách ra ngoài để cảnh báo "gate chưa bật - đặt ArcFace ONNX vào ..." hiển thị đúng. `py_compile` OK.
- **Test**: suite **372/372 PASS** (317s, exit=0) sau khi sửa.
- **Chưa làm**: lip sync thật + ArcFace + F5-TTS trẻ em (chờ user cấp weight vào `D:\AI\...`); sửa lỗi script nguồn ep001 (narration_text legacy, 19 dòng đọc >3.5 từ/giây, coverage sc_02/sc_03, `'thi' thiếu dấu`); chưa commit.

### 2026-12-12 ? ??i chi?u m?u v? pilot k?ch b?n c?nh b?p
- B?o c?o, skill v? b?n ??c th?: docs/reference_review_2026-12-12/. Pilot opt-in ki?m cast, nh?p, xung ??t, c?u l?p/tr?ng th?i; 33 test h?i quy v? pilot, sc_03 44s/7 beat/4 l??t. Kh?ng g?i model/render; SHA-256 storyboard th?t kh?ng ??i.


## 2026-12-12 — Pilot v2 Thánh Gióng: tách thoại và phản ứng
- Lưu bản v2 độc lập: 11 beat, 14 shot dự kiến, 44 giây, 4 câu nguyên. Chạy 63/63 test đạt.
- Đo bốn câu đọc nháp Sherpa cục bộ: 0,67 / 1,01 / 0,81 / 0,96 giây. 4 cue không lỗi, tối đa 19,77 ký tự/s. Hai file thoại A/B cùng −23,0 LUFS; FFmpeg giải mã đạt.
- Giữ nguyên engine, JSON v1, storyboard, MP4 và SRT gốc; xác minh SHA-256. Chưa dựng hình B, chưa duyệt diễn xuất hay khớp môi, không tốn credit Flow.

## 2026-12-17 — Nâng cấp V5.4: 14-Block Director, Pure-ONNX InsightFace QA (`A5–A7`) & Hybrid Native Speech (`A8`) — **394/394 test PASS**
- **Backup & Runtime D:\**: Tạo + verify SHA-256 `backups/20261217_153210_pre_v54` (`101/101`); cài `onnxruntime 1.32.0` + 3 model InsightFace (`det_10g.onnx`, `w600k_mbf.onnx`, `genderage.onnx`, `30.39 MiB`) tại `D:\AI\MakingMovieData\models\insightface\` qua `tools/setup_identity_qa_d_drive.py` (0 `cv2`).
- **Compiler 14-Block & Audit `A1–A4`** (`models.py`, `cinema_blueprint_compiler.py`, `quota_bridge.py`, `cli.py`, `i18n.py`): `BlueprintCharacterSpec`, `MultiShotCutSpec`, `MultiShotBlockSpec`, `CinemaBlueprint` + `--brief-to-14block`, `--draft-review`, `--format happywan15s` xuất song song `Flow_Direct_8s` và `HappyWan_15s` 14 đề mục (0 em-dash, `@PascalCase`, `KẾT SHOT:`, `<= 2` thoại).
- **InsightFace QA (`identity_qa_gate.py`) & Chống Trôi Ảnh/Mặt** (`shot_director.py`, `video_motion_router.py`, `flow_cdp_driver.py`): Bắt **4/4** ảnh lỗi thật (`A5` người lạ, `A6` sai band tuổi trẻ->thiếu niên/thu nhỏ, `A7` trôi mặt mẹ cosine `0.241 < 0.32`) và PASS **2/2** keyframe sạch `sc_03`; thêm Solo-Frame Isolation, cap `CU/MCU` `SEAMLESS_CHAIN <= 1`, `build_nano_banana_2x2_grid_prompt` + `slice_2x2_grid_panels`, hỗ trợ `Omni 1.2 Flash` `10s`.
- **Thoại Gốc `A8`, Lip-Sync & Phụ Đề** (`audio_engine.py`, `lip_sync_engine.py`, `render_pipeline.py`, `subtitle_engine.py`): Giữ thoại gốc `hybrid_native_first` (`mean_db > -32 dB`, `-16 LUFS`), adapter `Gemini 2.5 Flash TTS` / `MuseTalk 1.5` (`models/musetalk/`) / `LatentSync 1.6` Kaggle batch; `cinema_classic` `Bold=-1`, `&H00FFFFFF`, `Outline=4.0`, `MarginV=95 @ 1080p` / `64 @ 720p`.
- **Kiểm chứng & Draft 8yo**: `py_compile` + `node --check` + lazy check OK; `hub_doctor.py --check` (`348` skills, exit 0); **394/394 test PASS** (`test_v54_14block_identity_and_lipsync.py` 6/6); xuất nháp 14-block Gióng 8 tuổi (`Audit=PASS` A1–A4) tại `episodes/ep_001/MultiShot_15s_Pack/`; đã chạy Stage 1 `0 credit` trên Edge `slot_1` (`pid=31604, cdp=9331`), sinh thành công `@Image 1` (`@MeDo cos=0.510`, `@Giong8Tuoi cos=0.454`) và lưới `2x2` (`Panel 2 cos=0.944`, `Panel 3 OTS cos=0.659`), dừng chờ user duyệt trước Stage 2 video.

## 2026-12-18 — V5.4 Render Cảnh 1 (`v54_scene01_fresh`, `1080p24`) & V5.5 Pha A (`A9–A11` + Stage 1)
- **V5.4 Render & `flow_cdp_driver.py`**: Vá `_harvest_tile_mp4` (`flow-content.google` CDN) + chống gửi đúp; harvest `b01`/`b02` + render mới `b03` (`5` cr, `85s`). Ghép `ThanhGiong_V54_Canh01_Fresh_1080p24.mp4` (`34.47 MB`, `23.708s`, `1080p24` NVENC, `aac 48kHz`, `mean=-22.1dB`, `cinema_classic` ASS); `b01` còn 1 text AI nhỏ ở `3.2s`.
- **V5.5 Pha A (1-Shot-1-Speaker Lock)**: Mở rộng `MultiShotCutSpec`/`ProjectConfig` (`models.py`), thêm `compile_single_shot_scene_pack` (`cinema_blueprint_compiler.py`), ép `frames_to_video` 0 trộn portrait nền sáng (`video_motion_router.py`), vá `Hình ảnh` mode switch (`flow_cdp_driver.py`). Thêm **`A9`** (`check_intraclip_room_and_lighting_continuity`), **`A11`** (`detect_raw_burned_text_artifacts`) ở `visual_qa_gate.py`, **`A10`** (`audit_speaker_mouth_and_eyeline`) ở `identity_qa_gate.py`, nối vào `render_pipeline.py`.
- **Verify & Stage 1 (`0 credit`, `v55_scene01_locked/`)**: `py_compile` OK; `test_v55_speaker_scene_lock.py` **3/3 PASS** (bắt thật lỗi `b01`/`b02`, PASS `b03`); `test_v54` **6/6 PASS**; `hub_doctor.py --check` (`349` skills, exit `0`). Sinh & duyệt `s2_porch_me_cu.png` (`cos=0.711`), `s5_kitchen_me_cu.png` (`cos=0.702`, `luma=0.098`, `yaw=+0.79`), `s6_kitchen_giong_ots.png` (`kitchen_cos=0.904`, `Giong cos=0.546`, chỏm gọn) — chờ user duyệt trước khi chạy Stage 2 (`25` cr).



