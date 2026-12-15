# MakingMovie Studio — V2 & V3 Historical Archive

> Archived from `ProjectLog.md` on 2026-12-06 to keep active `ProjectLog.md` strictly `< 15 KB` UTF-8 without BOM.

## 2026-12-05 — V2 Initial Build, Reliability Hardening & 0-Quota Pilot Marathon

### Architecture Implemented (V2 M1–M4)
- **M1 (`models.py`, `presets.py`, `ref_analyzer.py`, `__init__.py`)**: 9 dataclasses with UTF-8 atomic JSON I/O (`ensure_ascii=False`), 5 genre presets (`xianxia_3d_cg`, `romance_urban_25d`, `historical_heroic`, `scifi_apocalypse`, `horror_spiritual`), and bounded `O(1)` FFprobe/FFmpeg/PIL/NumPy reference video analyzer.
- **M2 (`story_engine.py`, `quota_bridge.py`, `visual_vfx.py`)**: Locked `WorldBible` + `StoryMemory` continuity engine, `Google_Flow_Pack/` + `inbox_clips/`, optional Tier 1 waterfall, and Tier 3 2.5D parallax + vectorized NumPy VFX piped to FFmpeg (0 per-frame PNGs).
- **M3 (`audio_engine.py`, `subtitle_engine.py`, `render_pipeline.py`)**: Multi-voice Vietnamese `edge-tts` + offline `sherpa_onnx`/cadence `.wav` fallback, procedural BGM/SFX, `sidechaincompress` + `amix=normalize=0` + `alimiter=limit=0.95:level=disabled`, `.srt`/`.ass` (escaping `'` and `:`), `GPUMutex` (`h264_nvenc` -> `libx264`), lossless `concat -c copy` Marathon stitcher, and `tmp/` cleanup.
- **M4 (`cli.py`, `app.py`, `Run_MakingMovieStudio.bat`, docs, tests)**: 7-subcommand CLI, CustomTkinter 6-tab Catppuccin Mocha studio (`sanitize_geometry`, `UIQueueDispatcher`, `bind_clean_exit`, headless-import safe), and SharedAIHub `SKILL.md`.

### Post-Build Fixes & V2 Gate Sign-Off (`orchestrator_r2` / `orchestrator_r3`)
- Fixed `GPUMutex` `h264_nvenc` -> `libx264` fallback, `np.take` + preallocated VFX buffers (~2x render speedup), `edge-tts` Windows `WinError 32` `.try{N}.mp3` staging, `_is_pilot_xianxia` scoping, UTF-8 BOM stripping in `story_engine.py`, `alimiter=limit=0.95:level=disabled` in `audio_engine.py`, Unicode/CJK TTF font fallback in `character_sheet.png`, and `ass='...'` apostrophe escaping.
- **V2 Verification**: `py_compile` (22 `.py` files, exit `0`), `unittest` (`58/58 PASS` in `213.231s`), headless `app.py` import (`exit 0`), `hub_doctor.py --check` (`exit 0`, `88` skills).
- **Reference Analyses (`cli.py analyze-ref`)**: `D:\AI\phimvideo_(HD).mp4` (`1280x720@30fps`, `50945.30s`, `Avg Shot=5.00s` -> `xianxia_3d_cg`); `D:\AI\ThamKhao.mp4` (`1920x1080@30fps`, `99.06s`, `Avg Shot=2.50s` -> `romance_urban_25d`).
- **0-Quota 2-Episode Pilot (`D:\AI\MakingMovieData\pilot_huyenhuyen`)**:
  - `Episode_001.mp4`: `167.03s`, `32,001,649 B`, `1280x720@30fps`, `5011` frames, `h264_nvenc` High / `aac 44100Hz stereo` (`12/12 edge_tts`).
  - `Episode_002.mp4`: `176.57s`, `31,033,852 B`, `1280x720@30fps`, `5297` frames (`10/12 edge_tts` + `2/12 offline_cadence_wav`).
  - `Marathon_Full_Ep01_02.mp4`: `343.62s` (`5.73 min`), `63,036,173 B`, `10308` frames (`concat_copy` passthrough `2/2`, `0` re-encodes, `tmp/` cleaned).

## 2026-12-06 — Studio V3 Upgrade (Milestones M1–M5)

### Architecture Implemented (R1–R5)
- **M1 (`models.py`, `secrets_store.py`, `shot_director.py`, `visual_qa_gate.py`)**: Added `ShotType` & `ShotSpec`, `SceneSpec.shots`, `ProjectConfig.require_generative_motion`, rotating `hf_tokens` + persistent `flow_bridge_token` (`ensure_flow_bridge_token`), `ShotDirector` (`3.5s–5.5s` `1.0x` natural-pace shot splitting with `first_last_chain`), and `check_non_rigid_video_motion` (`4x4` grid + `12x16` sub-tile affine/gradient structure check raising `StaticSlideshowDetectedError` on static/zoompan/depth3d clips).
- **M2 (`flow_browser_launcher.py`, `flow_studio_bridge.py`, `MakingMovieFlowAddon/`)**: Implemented AskCpl-style multi-slot profile registry (`FlowBrowserProfiles/slots_registry.json`, Edge `--load-extension` + anti-throttling launch), `127.0.0.1:5695` `FlowStudioBridge` (`/api/flow/health`, `/heartbeat`, `/next`, `/result`, `/cancel`, round-robin + `3600s` quota failover + orphan reclaim), and Manifest V3 extension (`manifest.json`, `raf_awake_main.js`, `background.js`, `flow_content.js`, `popup.html`, `popup.js` with clipboard/manual token bootstrap).
- **M3 (`ai_media_clients.py`, `video_motion_router.py`, `quota_bridge.py`)**: Added multi-`hf_tokens` rotation + `zerogpu_anon` fast-fail isolation, `_DIALOGUE_VIDEO_SPACES` / `_ACTION_I2V_SPACES` Gradio `audio_data`/`end_image` binding, `resolve_shot_video` (`inbox_clips` -> `FlowStudioBridge` -> Gemini Veo -> HF Spaces, strictly forbidding `depth3d`/`zoompan` fallback in V3), and `extract_last_frame`.
- **M4 (`render_pipeline.py`, `cli.py`, `app.py`, `tests/`)**: Added per-shot audio slicing, exact integer-frame `1.0x` shot alignment, persistent `<ep_dir>/shots/` storage, `LocalMockFlowWorker`, `render_sample_30s` (Gate 0), 10-subcommand CLI (`flow-slots`, `launch-flow-slot`, `render-sample-30s`), GUI V3 controls (Tab 3 Multi-Slot Flow + `HF Tokens`, Tab 4 `Retake Shot`, Tab 6 `Xuất Thử Mẫu Phim 30s (Gate 0)`), and V3 unit/E2E tests.
- **M5 (`README.md`, `ProjectLog.md`, `SharedAIHub/.../SKILL.md`)**: Synced V3 documentation, compacted `ProjectLog.md`, and updated SharedAIHub skill specification.

### Post-Code Hardening & Pre-Final Gate (`orchestrator_v3_final`)
- **`visual_qa_gate.py`**: Upgraded `check_video_segment_quality` with `_probe_video_meta` + single-pass FFmpeg `rgb24` frame selection (`select='eq(n,i0)+eq(n,i1)+eq(n,i2)'`) and hybrid two-stage seeking with `-nostdin`.
- **`flow_studio_bridge.py` & `app.py`**: Raised `_QuietThreadingHTTPServer.request_queue_size = 64`, synchronized `FlowStudioBridge.start()` (`started_evt.wait(2.0)`), bounded `stop()` + `server_close()`, and bound `<Destroy>` on `MakingMovieStudioApp.root` to stop any active bridge cleanly.
- **`visual_vfx.py`, `ai_media_clients.py`, `video_motion_router.py`**: Added `-nostdin` to all non-stdin FFmpeg subprocess calls so Tcl/Tk Windows console readers cannot stall FFmpeg.
- **`making_movie/visual_vfx.py` + GUI tests (`gc.collect()`)**: Prevented Tcl `tkinter.font.Font.__del__` GC deadlock from worker threads inside `render_depth_3d_motion_clip`.
- **`making_movie/visual_qa_gate.py`**: Removed duplicate `StaticSlideshowDetectedError` class definition.
- **`making_movie/flow_studio_bridge.py`**: Rejected unclaimed `record_result` (`job_not_inflight`), guarded empty `slot_id` against polluting `slot_1` in `slots_registry.json`, and enforced strict `validate=True` base64 video decoding.
- **`making_movie/shot_director.py`**: Added proportional character-index slicing fallback for unspaced CJK dialogue.
- **V3 Gate Sign-Off**: `143/143 OK` in `~96.7s`; `py_compile` (`37/37`); `node --check` (`4/4`); `render-sample-30s --mock-worker` (`28.90s`, `33.69 MiB`, `motion_regime=full_scene_non_rigid`, `affine_flow_residual=1.7509`); `hub_doctor.py --check` (`89` skills).

## 2026-12-06 — Offline `sherpa-onnx`, `flow.google.com` Redirect, V3.1 Angular Automation & Live Edge E2E
- **`story_engine.py` & `shot_director.py`**: Preserved 100% faithful Vietnamese `.txt` prose in `_adapt_chunk_to_scenes`, filtered `"narrator"` out of `_pick_subject_label`, added clause-comma snapping and pure environmental scene detection.
- **`audio_engine.py` & `render_pipeline.py`**: Installed `vits-piper-vi_VN-vais1000-medium` (`64.04 MB`) at `D:\AI\MakingMovieData\models\tts_vi`; rendered offline Episode 1 (`38.00s`, `16.85 MiB`, `4/4 sherpa_onnx`).
- **V3.1 Angular `flow.google.com` Automation (`MakingMovieFlowAddon/`, `flow_browser_launcher.py`, `flow_studio_bridge.py`, `flow_cdp_driver.py`)**: Added `flow.google.com` manifest/origin whitelist, `_local_bridge_config.json` auto-token bootstrap, `CdpFlowSlotDriver` (`isTrusted: true` CDP dispatch, `DOM.setFileInputFiles`, radio option approval, `flow-content.google/video/` harvest), `detect_running_slot_edge` (`slot_1 -> CDP 9331`), `boost_slot_browser_priority`, `max_shots` credit-safe preview (`Episode_001_Preview_1Shot.mp4`), and `omni_flash` default (~12 credits/video).
- **Live Online Google Flow E2E (`Edge slot_1`, `PID 36004`, `CDP 9331`)**: Stage A harvested `Harvested_Edge_Clip.mp4` (`4.03s`, `3.45 MiB`, `0` credits, `motion_regime=full_scene_non_rigid`, `mean_pair_diff=22.15`); Stage B generated & assembled `Episode_001_Preview_1Shot.mp4` (`3.27s`, `2.12 MiB`, `1280x720@30fps` `h264_nvenc`, raw Flow shot `5.03s`, `4.85 MiB`, `unique_colors=80,352`, `gradient_std=62.58`, `mean_pair_diff=26.60`, `0` watermarks); `unittest` `147/147 PASS` (`111.64s`).
