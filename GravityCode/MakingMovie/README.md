# MakingMovie Studio V5

**Bilingual `VI | EN` 100%-Generative-Motion AI Cinema Studio, Persistent `VideoTypeStyleBank`, 4-Pass Collaborative Screenwriting, Multi-Account Google Flow 3-Slot Continuity, 22-Preset Regional/Aging Vietnamese Audio & Surgical Single-Shot Repair** (CLI + CustomTkinter Desktop Studio) on Windows.

- **Vietnamese Research & Architecture Report (V4/V5 Baseline)**: [`docs/BAO_CAO_NGHIEN_CUU_KIEN_TRUC_V4.md`](docs/BAO_CAO_NGHIEN_CUU_KIEN_TRUC_V4.md)

## Key Capabilities (V5)

- **Bilingual `VI | EN` UX/UI (`R1` — `making_movie/i18n.py`, `app.py`, `cli.py`)**:
  - Live top-bar `VI | EN` switcher updating all 6 tabs and V5 controls on the main Tk thread (`UIQueueDispatcher`), persisting cleanly to `<data_root>/_shared_state/ui_prefs.json` while preserving canonical internal enums and CLI `--json` keys.
  - CLI `--lang {vi,en}` pre-parse flag works on root and every subcommand (`python -X utf8 cli.py repair-shot --lang en --help`).
- **Persistent `VideoTypeStyleBank` & 4-Pass Screenwriting (`R2` — `ref_analyzer.py`, `presets.py`, `story_engine.py`, `shot_director.py`)**:
  - Persistent `<data_root>/_style_bank/` (`VideoTypeStyleProfile`) supporting both video analysis and `0-quota` `.txt`/`.md` script ingest (`analyze-ref --script ... --video-type ...`), aspect-ratio conflict guard (`--allow-aspect-override` / `--auto-branch`), bounded EMA outlier clamping, and cache-first `resolve_style_profile` across all 10 genres.
  - 4-pass collaborative screenwriting (`Pass 1` Beat Sheet -> `Pass 2` Spatial Staging & `Pass 3` Subtext Dialogue -> `Pass 4` Smooth-Stitch Shot Segmentation) with explicit `draft -> locked` gates in both `zero_quota` and `hybrid_quota`, automatic `scene_cut_reset` on env->cast transitions, `motion_bridge_cue` + `overlap_pad_ms`, and NumPy RMS `-38 dBFS` silence/breath boundary snapping.
- **10-Genre Choreography, Continuity Libraries, 3-Slot Flow & Aging Audio (`R3` — `prompt_director.py`, `visual_vfx.py`, `quota_bridge.py`, `flow_studio_bridge.py`, `audio_engine.py`, `MakingMovieFlowAddon/`)**:
  - `GenreChoreographySpec` (3-layer epic scale framing + genre-specific combat/kinetic motion grammar) and `_GENRE_GRADE_AFFINE` across all 10 `BUILTIN_PRESETS`.
  - `WardrobeAssetLibrary` (`<= 50 MB` LRU composite Identity+Wardrobe+Age+Injury passport PNGs) and `LocationEpochLibrary` (`<= 30 MB` LRU hub keyframes across `pristine`/`damaged`/`ruined`/`rebuilt`), feeding up to **3** Google Flow ingredient slots (`ingredients_b64`, `24 MiB` raw cap, with seamless 1-slot `ingredient_b64` fallback and `__mmFileAttached === 1` extension handshake).
  - Flashback-safe `CharacterAgeTimeline` (`effective_tick = flashback_target_tick ?? timeline_tick`), **22** `REGIONAL_VOICE_CATALOG` presets (`trung_thieu_nhi`, `nam_thieu_nhi`, `trung_nu_cao_tuoi`, `nam_nu_cao_tuoi` added), fixed villain/child lookup, and genuine post-TTS pitch/cadence shifting (FFmpeg `asetrate`/`aresample`/chained `atempo` + pure-NumPy Hann WSOLA).
- **Surgical `repair_shot()`, 3-Layer Anatomy QA & Injury Continuity (`R4` — `visual_qa_gate.py`, `subtitle_engine.py`, `render_pipeline.py`)**:
  - Unburned canonical `normalized_shots/<shot_id>.mp4` cache (`<= 1.5 GiB` LRU) and pre-QA `FlowAccountLedger.deduct_credits` (zero ledger drift).
  - `repair_shot()` isolates shot `N`, validates PIL/NumPy boundary continuity (`hist_cosine >= 0.88`, `luma_mad <= 18/255`) with `<= 1` downstream hop cap, supports Mode A (`delta_ms == 0`) and Mode B (`delta_ms != 0` immutable `_voice.*` slicing + `subtitle_engine.ripple_from_shot` without EOF drift), concats via `-c:v copy`, and burns `.ass` once.
  - 3-layer anatomy guardrails (pre-gen 5-finger/limb prompt guard + PIL/NumPy structural QA + `hybrid_quota` `<= 250 KB` 3-frame contact-sheet VLM audit / Tab 4 human review) and flashback-safe `InjuryRecord` (`realistic_strict` vs `fantasy_regrowth` + bimanual/handedness prompt sanitization).
- **V4 Multi-Account Flow Ledger & On-Demand Backup Preserved**: `/u/0..u/9` account rotation, separated audio stems (`raw_flow_audio`, `voice_only`, `bgm`, `mix`), and strictly on-demand fail-closed `backup_manager.py`.

## Storage & Workspace Layout

- Source code, `MakingMovieFlowAddon/`, `tests/`, `docs/`, and on-demand `backups/` (gitignored) live in `GravityCode/MakingMovie/`.
- Heavy media (`episodes/`, `characters/`, `locations/`, `_style_bank/`, `FlowBrowserProfiles/`, `accounts_ledger.json`, `_secrets.json`, `_ai_cache/`, `_shared_state/`, `logs/`, `tmp/`) defaults to `D:\AI\MakingMovieData\` (configurable via `--data-root`).

## Desktop Studio (GUI)

```powershell
python -X utf8 app.py
```

Catppuccin Mocha dark theme (`1280x800`), Python 3.14 / Tcl 9.0 thread-safe `UIQueueDispatcher`, top-bar **`VI | EN`** switcher, and 6 tabs:
1. `1. Project & Ref` — 10+ dynamic genres, `VideoTypeStyleBank` selector, `.txt`/`.md` Script Ingest (`--allow-aspect-override`), reference video analyzer, and confirmation-guarded Backup button.
2. `2. Story & Bible` — Idea / Novel `.txt|.md` / Storyboard `.json`, `Target Runtime (sec)`, 4-Pass draft/lock controls (`Run/Lock Pass 1, 2-3, 4`), 3D portrait strip, and `WorldBible` / Age & Injury viewer.
3. `3. Quota & Flow` — `zero_quota` / `hybrid_quota`, masked Secrets Store, Multi-Slot Google Flow Bridge (`5695` / `CDP 9331`), Pool Policy (`ultra_priority` / `free_pool` / `balanced`), live Free watermark banner, and `/u/0..u/9` Account Switcher & Credit Ledger.
4. `4. Visual & VFX` — `Surgical Repair Shot` (`Defect Reason`, `delta_ms`, 3-frame `start/mid/end` contact-sheet preview), `Re-roll Selected Scene`, V3 `Retake Shot`, and Optical VFX controls.
5. `5. Audio & Subtitles` — 22-preset Regional Vietnamese Voice filter (`Bắc/Trung/Nam` × `Giới tính` × `Độ tuổi`), `preserve_raw_flow_audio`, `DialoguePromptMode`, BGM override, and `.ASS` subtitle styling.
6. `6. Render & Marathon` — Resolution, `Batch & Credit` preview, `Render Episode` (separated audio stems + warnings), `Stitch Marathon`, `Run Demo Pilot (0-Quota)`, and `Xuất Thử Mẫu Phim 30s (Gate 0)`.

## CLI Reference (13 Subcommands)

```powershell
# 1. Analyze a reference video or ingest a .txt/.md script into _style_bank (0-quota)
python -X utf8 cli.py analyze-ref --video "D:\AI\ThamKhao.mp4" --video-type xianxia_ep
python -X utf8 cli.py analyze-ref --script "D:\Scripts\ep01.txt" --video-type my_xianxia --aspect-ratio 16:9 --json

# 2. Initialize a project (supports --lang vi|en on any subcommand)
python -X utf8 cli.py init-project --lang en --slug my_urban --title "Pho Dem" --genre urban_modern --voice-region nam --dialogue-mode closeup_only --flow-pool-policy ultra_priority

# 3. Plan episodes (4-pass workflow with stage locks or legacy auto-plan)
python -X utf8 cli.py plan-episode --slug my_urban --episode 1 --idea "Anh trang tren dinh toa thap" --video-type my_xianxia --target-runtime 150 --pass 1
python -X utf8 cli.py plan-episode --slug my_urban --episode 1 --lock-pass 1
python -X utf8 cli.py plan-episode --slug my_urban --episode 1 --pass all

# 4. Export Google_Flow_Pack (up to 3 continuity ingredients + bleed-free prompts)
python -X utf8 cli.py export-flow-pack --slug my_urban --episode 1

# 5. Render an episode MP4 (normalized_shots LRU, separated audio stems, pre-QA credit deduction)
python -X utf8 cli.py render-episode --slug my_urban --episode 1 --flow-port 5695 --flow-pool-policy ultra_priority --voice-region bac --dialogue-mode closeup_only

# 6. Stitch rendered episodes losslessly into a Marathon MP4
python -X utf8 cli.py stitch-marathon --slug my_urban --episodes 1 2

# 7. Run legacy 0-Quota 2-Episode Pilot + Marathon Stitch
python -X utf8 cli.py demo-pilot

# 8. List/create Multi-Slot Google Flow browser profiles & check bridge health
python -X utf8 cli.py flow-slots --data-root "D:\AI\MakingMovieData"

# 9. Launch an anti-throttle Flow browser slot (Edge auto-loads MakingMovieFlowAddon)
python -X utf8 cli.py launch-flow-slot --slot slot_1 --port 5695 --copy-token --data-root "D:\AI\MakingMovieData"

# 10. Render Gate 0 ~30s 100% generative-motion sample movie
python -X utf8 cli.py render-sample-30s --out "D:\AI\MakingMovieData\gate0_sample_30s.mp4" --mock-worker --offline-tts

# 11. Manage Multi-Account Flow Credit Ledger & Batch Planning
python -X utf8 cli.py flow-accounts --add --slot slot_1 --u 0 --tier ultra --credits 25023 --label "Main Ultra"
python -X utf8 cli.py flow-accounts --list --data-root "D:\AI\MakingMovieData"
python -X utf8 cli.py flow-accounts --plan-batches --slug my_urban --episode 1 --policy ultra_priority

# 12. On-Demand Fail-Closed Project Backup & Verified Restore
python -X utf8 cli.py backup --create --label v5_release
python -X utf8 cli.py backup --verify v5_release

# 13. Surgical Single-Shot Repair (Mode A frame-locked or Mode B --target-sec ripple)
python -X utf8 cli.py repair-shot --slug my_urban --episode 1 --shot-id sc02_shot_01 --defect-reason anatomy_hands --corrective-prompt "five natural fingers gripping hilt" --max-hops 1 --offline-tts --json
```

## Verification

```powershell
$pyFiles = Get-ChildItem -Path . -Recurse -Filter *.py | Where-Object { $_.FullName -notmatch '\\(backups|\.git|__pycache__|venv|\.venv|FlowBrowserProfiles)\\' } | Select-Object -ExpandProperty FullName
python -B -X utf8 -m py_compile $pyFiles
python -B -X utf8 -c "import json; m=json.load(open('MakingMovieFlowAddon/manifest.json', encoding='utf-8')); assert m['manifest_version']==3; print('MANIFEST_V3_OK')"
Get-ChildItem MakingMovieFlowAddon\*.js | ForEach-Object { node --check $_.FullName; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE } }
python -B -X utf8 -c "import sys, tkinter, making_movie; assert 'making_movie.i18n' not in sys.modules; import app; assert tkinter._default_root is None; print('APP_IMPORT_OK')"
python -B -X utf8 -m unittest discover -s tests -p "test_*.py" -v
python -B -X utf8 -c "from pathlib import Path; b=Path('ProjectLog.md').read_bytes(); assert not b.startswith(b'\xef\xbb\xbf'); assert len(b)<15360; print('LOG_OK', len(b))"
python -B -X utf8 "$HOME\.shared-ai-hub\tools\hub_doctor.py" --check
```
