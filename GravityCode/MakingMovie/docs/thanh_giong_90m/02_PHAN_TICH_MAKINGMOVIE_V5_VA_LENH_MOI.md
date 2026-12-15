# 02. Phân Tích MakingMovie Studio V5.3, Kiến Trúc `Start+End Frame`, Không Dẫn Chuyện & Âm Thanh Dân Gian Giọng Bắc (`124 Phút`)

> **Phạm vi tài liệu:** Đối chiếu mã nguồn **MakingMovie Studio V5.3** trong workspace và đặc tả kiến trúc kỹ thuật cho dự án phim cổ trang Việt Nam *Thánh Gióng (124 Phút — Bản V4.0 Không Người Dẫn Chuyện)* (`v4.0_124m_zero_narrator_master`: `7.440 giây` | `2 Phần` | `7 Hồi` | `24 Tập` | `64 Cảnh` | `1.691 shots` | `16 TIER_S / 22 TIER_A / 26 TIER_B` | `34 char_id` | `13 setting_key`, `project_slug="thanh_giong_90m"`, xuất bản `ThanhGiong_124m_Master.mp4` ở chuẩn điện ảnh `1080p24`). Trọng tâm gồm: **(1) Chế độ `zero_narrator_mode=True` (100% kể chuyện bằng hình ảnh & giao tiếp nhân vật, 0 giọng thuyết minh)**, **(2) Mặt bằng 180 độ & cầu nối nhân quả `Start+End Frame` 2 giai đoạn trên Google Flow**, **(3) Kiểm định nhất quán C1–C5 & `lưu cảnh, lưu phục trang, lưu giọng, lưu tuổi`**, và **(4) Chuỗi TTS `VieNeu-TTS` + `Piper/Sherpa-ONNX` giọng Bắc (5 mốc giọng Gióng, 4 mốc giọng Mẹ Gióng, giọng Sen) kết hợp âm thanh dân gian 4 lớp**.

---

## Phần I. Đối Chiếu Kiến Trúc MakingMovie Studio V5.3 Trong Workspace

### 1.1 Điểm Vào Ứng Dụng (`cli.py`, `app.py`, `MakingMovieFlowAddon/`)

| Thành phần | Hiện trạng xác thực trong workspace | Vai trò & Ràng buộc tương thích V5.3 |
|---|---|---|
| `cli.py` | Hỗ trợ chính xác **13 subcommands**, pre-parse `--lang {vi,en}` và `--data-root` | Điều phối toàn bộ pipeline; **bắt buộc giữ nguyên đúng 13 subcommands** (`analyze-ref` .. `repair-shot`), bổ sung tính năng qua **additive flags** (`--resolution 1080p24`, `--pause-at-keyframes`, `--offline-4gb`, `--validate-continuity`, `--strict-continuity`, `--list-voices`, `--include-npc`). |
| `app.py` | CustomTkinter (`Catppuccin Mocha`, `APP_GEOMETRY="1280x800"`, an toàn Python 3.14 / Tcl 9.0 qua `UIQueueDispatcher`), nút chuyển ngữ `VI | EN`, **6 tabs** cố định (`TAB_NAMES`), `tkinter._default_root is None` khi import | Tab 1 & Tab 6 hỗ trợ profile gốc `720p24` / `1080p24`; Tab 2 hiển thị `Saved Scene States`, `Saved Voice States`, `Saved Age Snapshots` từ `StoryMemory`; Tab 5 nạp preset từ `CHARACTER_NPC_VOICE_CATALOG` (`include_npc=True`). |
| `MakingMovieFlowAddon/` | Chrome/Edge Manifest V3 (`flow_content.js` + CDP `5695` / `9331`) | Tắt `Tác nhân Flow` (`spark_off`), tự động hóa Stage 1 `Nano Banana 2.1` `Create Image` (`0 credits`) và Stage 2 `Veo 3.1` `Frames to Video` đính kèm cặp khung `Bắt đầu` + `Kết thúc` (`DOM.setFileInputFiles`, `__mmFileAttached === 1`). |

### 1.2 Kiểm Kê Các Module Chức Năng Trong `making_movie/`

1. **`models.py`:** Định nghĩa hằng số, Enum (`ResolutionProfile.P720_24`, `P1080_24`, `FlowJobMode`, `TransitionKind`), Dataclass cốt lõi (`CharacterProfile`, `SceneSpec`, `SceneFloorplan`, `SceneSubZone`, `CameraSetupSpec`, `ActingBeat`, `DialogueTurn`, `SceneCastPresence`, `VoiceStateSnapshot`, `SceneStateSnapshot`, `EpisodePlan`, `StoryMemory`, `ProjectConfig`, `InjuryRecord`, `CharacterAgeTimeline`, `LocationEpoch`, `VoiceProfile`) và I/O `atomic_write_json`.
2. **`presets.py`:** Quản lý `BUILTIN_PRESETS` (giữ nguyên đúng `10` thể loại), `resolve_project_preset` đa tầng (`BUILTIN_PRESETS` → `<data_root>/custom_presets` → `<project_dir>/custom_presets`), `GENRE_CHOREOGRAPHY_SPECS` (`10` keys) và `resolve_style_profile`.
3. **`i18n.py`:** Từ điển song ngữ `VI | EN` (`SUPPORTED_LANGUAGES = ("vi", "en")`, `DEFAULT_LANGUAGE = "vi"`), tuyệt đối không import `tkinter`.
4. **`ref_analyzer.py`:** Phân tích video mẫu và nạp kịch bản `.txt`/`.md` vào `_style_bank/`.
5. **`story_engine.py`:** `init_project`, `ensure_character_visual_dna` (chân dung dân thường không cầm sẵn đạo cụ thừa), quy trình 4-Pass, kiểm định `audit_episode_continuity` / `validate_episode_continuity` (C1–C5 + **`zero_narrator_mode=True`**), `resolve_scene_wardrobes`, `resolve_effective_tick`, `update_story_memory` (có Flashback Write-Guard).
6. **`shot_director.py`:** Tách shot chuẩn `24fps` (`FLOW_5S_SAFE_MAX_SEC = 4.90s`, `<= 117 frames`), xen kẽ `Silent Acting Beats` (`2.0s–4.0s`) và `blocking_mode="listener_reaction"` (khóa môi tĩnh cho người nghe), `find_silence_breath_windows` (`-38 dBFS`), `LAYER1_ANATOMY_HAND_GUARD`, `EQUINE_ANATOMY_GUARD`, `sanitize_prompt_for_injuries`.
7. **`prompt_director.py`:** `resolve_spatial_blocking(..., floorplan=...)` khóa vị trí trái/phải theo mặt bằng 180 độ cho 2–3+ người đối thoại (`eye_line_map`, `SETUP_MCU_<CHAR_ID>` `OTS`), thu hồi đạo cụ một chiều (`retired_props_at`), `sanitize_flow_prompt_syntax` (loại bỏ `[seed=...]`/nhãn chữ gây bẩn vách tường).
8. **`quota_bridge.py`:** `WardrobeAssetLibrary` (`<= 50 MB` LRU, **100% không chữ nhãn UI** + `.json` sidecar), `LocationEpochLibrary` (`<= 30 MB` LRU, `<loc>__<epoch>__<sub_zone>.webp` cho **13 `setting_key`**), `resolve_shot_ingredients` (tối đa **3 slots**), `export_google_flow_pack`.
9. **`flow_account_ledger.py`, `flow_studio_bridge.py` & `flow_cdp_driver.py`:** Sổ cái `/u/0..u/9`, `FlowPoolPolicy`, điều khiển trực tiếp Stage 1 `submit_flow_image_job` & Stage 2 `submit_flow_video_job(..., flow_job_mode="frames_to_video")` với `ShotSpec.end_frame_path`.
10. **`video_motion_router.py` & `offline_video_4gb.py`:** Điều phối Google Flow Direct Studio 2 giai đoạn và bộ chuyển đổi offline tùy chọn `--offline-4gb` (`sd-cli.exe -M vid_gen` Wan2.1 Q4_K_M + CausVid / FastWan2.2 + TAEHV + RIFE `16->24fps` `1.0x` dưới `GPUMutex`, `0` auto-download).
11. **`audio_engine.py`:** `REGIONAL_VOICE_CATALOG` (giữ nguyên chính xác **`22` presets**), `CHARACTER_NPC_VOICE_CATALOG` giọng Bắc phân hóa tuổi, chuỗi backend **`vieneu_onnx` (`VieNeu-TTS`) → `piper_onnx` / `sherpa_onnx` (`Piper/Sherpa-ONNX`) → `edge_tts` → `offline_cadence_wav`**, DSP Hann WSOLA + spectral-tilt trên NumPy và hòa âm dân gian **4 lớp** (`voice_only`, `bgm`, `sfx` / `raw_flow_audio`, `mix`).
12. **`subtitle_engine.py`, `visual_qa_gate.py`, `visual_vfx.py` & `render_pipeline.py`:** Phụ đề `.srt`/`.ass`, kiểm định chuyển cảnh 3 nhánh `check_shot_transition_continuity` (`seamless_chain`, `return_to_setup`, `angle_cut`), `check_anatomy_3layer`, cache `normalized_shots/` (`<= 1.5 GiB` LRU), `repair_shot` (Mode A/B), `stitch_marathon`.
13. **`backup_manager.py`, `secrets_store.py`, `ai_media_clients.py`:** Snapshot thủ công fail-closed, quản lý token ẩn danh an toàn ngoài Git.

*(Ràng buộc cứng toàn bộ module: tuyệt đối **KHÔNG** import `cv2`, `scipy`, `pytest`, `gradio_client`; giữ `making_movie/__init__.py` lazy; không auto-download trọng số model `> 300 MB`.)*

### 1.3 Danh Sách Chính Xác 13 Lệnh CLI Hiện Có (`cli.py`) & Cờ Mở Rộng V5.3

| # | Subcommand (Giữ nguyên 13 lệnh) | Cờ có sẵn tiêu biểu | Cờ mở rộng V5.2–V5.3 đang vận hành |
|---|---|---|---|
| 1 | `analyze-ref` | `--video`, `--script`, `--video-type`, `--aspect-ratio`, `--data-root`, `--json` | Hỗ trợ profile cổ trang Việt cổ `historical_vn_ancient` |
| 2 | `init-project` | `--slug`, `--title`, `--genre`, `--resolution` (`1080p24`), `--voice-region` (**`bac`**), `--dialogue-mode` | `--list-voices`, `--include-npc` *(liệt kê `22` preset vùng + `CHARACTER_NPC_VOICE_CATALOG`)* |
| 3 | `plan-episode` | `--slug`, `--idea`/`--novel`/`--storyboard`, `--episodes` (`24`), `--target-runtime` (`7440`), `--pass {1,23,4,all}` | `--validate-continuity`, `--strict-continuity` *(kiểm định `zero_narrator_mode=True` & C1–C5)* |
| 4 | `export-flow-pack` | `--slug`, `--episode`, `--data-root`, `--all-tiers` | Đính kèm Sub-Zone plates, Tripod Master Setups & `safety_indirection_mode` |
| 5 | `render-episode` | `--slug`, `--episode`, `--offline-tts`, `--dialogue-mode`, `--voice-region`, `--max-shots` | `--resolution 1080p24`, `--pause-at-keyframes`, `--validate-continuity`, `--offline-4gb` |
| 6 | `stitch-marathon` | `--slug`, `--episodes`, `--data-root`, `--out` | Ghép 24 tập thành `ThanhGiong_124m_Master.mp4` (`1080p24`) |
| 7 | `demo-pilot` | `--slug`, `--data-root`, `--scenes`, `--target-sec` | — |
| 8 | `flow-slots` | `--data-root`, `--port`, `--create`, `--browser`, `--json` | — |
| 9 | `launch-flow-slot` | `--slot`, `--browser`, `--port`, `--data-root` | — |
| 10 | `render-sample-30s` | `--out`, `--data-root`, `--genre`, `--resolution`, `--offline-tts` | — |
| 11 | `flow-accounts` | `--list`, `--add`, `--update-credits`, `--plan-batches`, `--policy` | — |
| 12 | `backup` | `--create`, `--label`, `--list`, `--verify`, `--restore` | — |
| 13 | `repair-shot` | `--slug`, `--episode`, `--shot-id`, `--defect-reason`, `--target-sec` | `--corrective-prompt`, `--max-hops`, `--offline-4gb` *(tái neo cặp khung `Bắt đầu` + `Kết thúc`)* |

---

## Phần II. Kiến Trúc `zero_narrator_mode=True`, Cầu Nối Nhân Quả `Start+End Frame` & Kiểm Định C1–C5

### 2.1 Chế Độ Không Người Dẫn Chuyện (`zero_narrator_mode=True`) & Ngữ Pháp Kể Chuyện Thuần Thị Giác
- **V5.3 thực thi `zero_narrator_mode=True` mặc định cho phim điện ảnh *Thánh Gióng*:**
  - Xóa bỏ hoàn toàn thực thể dẫn chuyện khỏi `WorldBible` (`35 -> 34 char_id`) và cấm mọi lượt thoại thuyết minh ngoài khung hình trên cả **64/64 cảnh**.
  - Mọi nhịp chuyển thời gian, giới thiệu bối cảnh hay cảm xúc sâu kín đều được biên dịch thành **chuỗi hành động thị giác nhân quả (`Trigger -> Bridge -> Action`)**, **`Silent Acting Beats` (`2.0s–4.0s`)** có tiếng động thực địa cụ thể, và **giao tiếp tự nhiên giữa các nhân vật có mặt thật trong khung hình**.

### 2.2 Cầu Nối Nhân Quả `Start+End Frame` Trên Mặt Bằng 180 Độ (`SceneFloorplan`)
- Mỗi cảnh được chia thành các `SceneSubZone` rõ ràng (ví dụ tại `village_home` của `sc_03`: `lane_bamboo_gate` → `courtyard_rain_jar` → `porch_threshold` → `kitchen_clay_hearth`) với 4–5 góc máy chân đế cố định (`Tripod Master Camera Setups`) sinh sẵn ở Stage 1 bằng `Nano Banana 2.1` (`0 credits`).
- Khi chuyển không gian hoặc trạng thái đạo cụ (như Gióng đặt bó cành củi xuống hiên → ra **chum nước sân** múc **gáo dừa** rửa sạch bùn trên tay → bước qua ngưỡng cửa vào bếp → cầm **1 củ khoai nóng trên mẹt 3 củ** để lại đúng 2 củ trên mẹt), Stage 2 `Veo 3.1` `Frames to Video` nhận đồng thời khung **`Bắt đầu`** và khung **`Kết thúc`** (`ShotSpec.end_frame_path`), kết hợp `retired_props_at` để đạo cụ đã đặt xuống không bao giờ tự mọc lại trên tay nhân vật ở các shot sau.
- Các shot cắt cận người nghe (`blocking_mode="listener_reaction"`) tự động khóa chỉ dẫn âm thanh phòng tĩnh không giọng người, ngăn Veo 3.1 sinh nhầm chuyển động môi nói khi nhân vật đang lắng nghe.

### 2.3 Bộ Quy Tắc Kiểm Định C1–C5 & Hợp Đồng `StoryMemory` (`lưu cảnh, lưu phục trang, lưu giọng, lưu tuổi`)

- **`validate_episode_continuity(ep, bible, memory=None, *, strict=False)` thực thi 5 quy tắc cứng + khóa `zero_narrator_mode=True`:**
  1. **Rule C1 — Đầy đủ người nói thật trong cảnh (`zero_narrator_mode=True`):** Mọi `speaker_id` trong `dialogue_turns` bắt buộc là thực thể nhân vật trong thế giới phim nằm trong `scene.characters_present` (`0` lượt dẫn chuyện off-screen); `cast_presence` khớp 100% tập `characters_present`.
  2. **Rule C2 — Chống nhảy cảnh / biến mất vô lý (`no_silent_cast_teleport`):** Trên cặp cảnh liên tiếp cùng mạch không gian/thời gian, nhân vật rời đi phải có `exit_cue` ở cảnh trước và nhân vật mới bước vào phải có `entrance_cue` ở cảnh sau.
  3. **Rule C3 — Ràng buộc Linh thể (`no_physical_interaction=True`):** Từ chối mọi lượt thoại thực tại (`speaking_in_reality=True`) cho thực thể `spirit` (`giong_spirit` ở `sc_58`–`sc_60`, thị kiến `sc_62`) và chặn toàn bộ động từ tương tác vật lý với người sống hay đồ vật.
  4. **Rule C4 — Đồng bộ quân số xuyên tập (`battlefield_squad_sync`):** Nhân vật đã vào `battlefield_fallen_roster` tại `sc_36`–`sc_50` tuyệt đối không xuất hiện lại ở cảnh tuyến tính sau đó; `peer_07_hai` tách vòng (`detached`) đi bơi sông gọi viện binh từ `sc_39`–`sc_44` chỉ quay lại mặt trận chính khi hợp quân (`rejoin`) ở `sc_50`.
  5. **Rule C5 — Khóa phục trang thường ngày & Chống rò rỉ trang phục sự kiện (`wardrobe_continuity_and_event_guard`):** Trang phục thường ngày được giữ cố định qua `StoryMemory.wardrobe_states`, trong khi áo cưới `co_gai_bride` (`event_only_wardrobes`, `min_tick=75`) **chỉ được phép xuất hiện duy nhất tại cảnh đám cưới `sc_60`** rồi tự động trả về đồ thường ngày phụ nữ có chồng `co_gai_married` ở `sc_63`–`sc_64`.
- **`StoryMemory` Serialization:** Lưu `scene_states` theo khóa ghép `ep_XXX::scene_id`, `wardrobe_states` (đồ thường ngày), `voice_states` + `voice_history` (upsert idempotent), `age_snapshots` (ép kiểu `int(tick_key)`) và `battlefield_roster_state`, đồng thời bỏ qua việc ghi đè tiến trình ở các cảnh `is_flashback=True` (`sc_52`, `sc_58`).

---

## Phần III. Hệ Giọng Miền Bắc Mở Rộng, Chuỗi `VieNeu-TTS` + `Piper/Sherpa-ONNX` & Âm Thanh Dân Gian 4 Lớp

### 3.1 Chuẩn Vùng Miền & Bảng `CHARACTER_NPC_VOICE_CATALOG` (Đủ 5 Mốc Giọng Gióng & 4 Mốc Giọng Mẹ)

- **Chuẩn địa lý Phù Đổng (Gia Lâm, Hà Nội):** `ProjectConfig.default_voice_region = VoiceRegion.BAC.value` (`"bac"`).
- **Bảo toàn tương thích ngược:** Giữ nguyên **`len(audio_engine.REGIONAL_VOICE_CATALOG) == 22`**, đồng thời mở rộng **`CHARACTER_NPC_VOICE_CATALOG`** cho đủ 34 thực thể theo từng mốc `timeline_tick`:

| Mã preset (`CHARACTER_NPC_VOICE_CATALOG`) | Nhóm tuổi / Giới tính | Mốc `tick` & Dải cảnh | Nhân vật & Đặc tả âm sắc miền Bắc chuẩn |
|---|---|---|---|
| **`bac_giong_au_tho`** | `toddler` / `male` | `t=5` (`sc_01`) | **Gióng ấu thơ (~3–4t, `giong_toddler`):** Giọng bé trai miền Bắc non nớt, trong mềm, ngây thơ bên bếp mưa đêm. |
| **`bac_giong_thieu_nhi`** | `child` / `male` | `t=8` (`sc_02`–`sc_03`) | **Gióng thiếu nhi (~7–8t, `giong_young_child`):** Giọng trẻ nhỏ miền Bắc sáng giòn, hồn nhiên chạy đồng lúa & lễ phép bên mẹ. |
| **`bac_giong_thieu_nien`** | `youth_early` / `male` | `t=10` (`sc_04`–`sc_10`) | **Gióng thiếu niên (~14t, `giong_child`):** Giọng thiếu niên vỡ tiếng khỏe khoắn, ấm sáng, nhanh nhẹn khi đi săn cùng 15 bạn. |
| **`bac_giong_thanh_nien`** | `young` / `male` | `t=20..30` (`sc_11`–`sc_29`) | **Gióng thanh niên (~17t, `giong_youth`):** Trầm ấm, chắc nịch, giàu nội lực nhẫn nhịn và bùng nổ khi vùng lên phát lúa. |
| **`bac_giong_tuong`** | `adult` / `male` | `t=40..60` (`sc_30`–`sc_52`) | **Gióng thủ lĩnh (~19t, `giong_commander`):** Uy nghiêm, dày trầm, khàn lửa chiến trường (`t=72..80` `giong_spirit` im lặng). |
| **`bac_sen_co_gai`** | `young` / `female` | `t=10..80` (`sc_10`–`sc_64`) | **Sen (`co_gai`):** Giọng nữ trẻ miền Bắc **dễ thương, trong trẻo, chân chất** nông thôn Bắc Bộ, hơi thở mềm tự nhiên. |
| **`bac_me_giong_tre`** | `adult` / `female` | `t=0..39` (`sc_01`–`sc_29`) | **Mẹ Gióng (`me_giong_mother`):** Hồi I–III, ấm áp, tảo tần, dịu dàng mà vững chãi. |
| **`bac_me_giong_chinh_chien`** | `adult` / `female` | `t=40..71` (`sc_30`, `sc_54`) | **Mẹ Gióng (`me_giong_farewell`):** Lúc tiễn con & nghe tin thắng trận, trầm lắng, rắn rỏi, nén cảm xúc. |
| **`bac_me_giong_bac_dau`** | `elder` / `female` | `t=72..79` (`sc_55`–`sc_61`) | **Mẹ Gióng (`me_giong_grieving_wait`):** Sau đêm tóc bạc nửa đầu, hơi khàn mỏng suy yếu dần vì ho khan suốt 2 năm. |
| **`bac_me_giong_an_nhien`** | `elder` / `female` | `t=80+` (`sc_62`) | **Mẹ Gióng (`me_giong_final_peace`):** Mặc áo đẹp đón con cuối đời, nhẹ bẫng, hiền hậu, thanh thản sâu lắng. |
| **`bac_tre_em_khoc`** / **`bac_tre_em_vui`** | `child` / `neutral` | `sc_15`–`16` / `sc_61`, `sc_64` | Trẻ đói khóc khản gọi `"ba"` (`tre_em_khoc_ba`, `dua_tre_luu_lac`) & trẻ nhỏ nô đùa thanh bình (`tre_em_thanh_binh`) + bạn thiếu nhi `t=8`. |
| **`bac_dan_binh_tre`** | `young` / `male` | `t=10..80` (`sc_04`–`sc_64`) | Dàn 15 bạn thân `peer_01..15` — biến thiên pitch `-1.8..+1.5st` theo `seed` để đối đáp liên tiếp không trùng âm sắc. |
| **`bac_hang_xom_ba_tam`** / **`co_tu`** / **`ba_bay`** | `elder` / `adult` / `elder` (`female`) | `t=20..80` (`sc_14`–`sc_64`) | 3 phụ nữ hàng xóm: Bà Tám (`ba_hang_xom`), Cô Tư (`co_tu_hang_xom`), Bà Bảy (`ba_bay_hang_xom`). |
| **`bac_me_doi_khat`** / **`bac_lao_nong_ong_tu`** | `adult` (`F`) / `elder` (`M`) | `t=20..50` (`sc_15`–`sc_40`) | Người mẹ nhường cơm chết đói (`me_ngheo_doi_khat`) & Ông Tư / người cha mất con. |
| **`bac_quan_tham_huyen`** / **`bac_tuong_dich`** / **`bac_tuong_trieu_dinh`** / **`bac_su_gia_trieu_dinh`** | `adult` / `elder` (`male`) | `t=20..72` (`sc_12`–`sc_55`) | Quan Huyện & Quan Trấn, Tướng Địch, Tướng Triều Đình, Sứ Giả Triều Đình. |

### 3.2 Chuỗi Engine `VieNeu-TTS` + `Piper/Sherpa-ONNX` & Kiến Trúc Âm Thanh Dân Gian 4 Lớp V5.3

1. **Chuỗi tổng hợp giọng Bắc tự nhiên cục bộ + hybrid (`0` auto-download `> 300 MB`, `0` `scipy`):**
   - **Ưu tiên 1 — `VieNeu-TTS` (`vieneu_onnx`):** Giữ thanh điệu Bắc Bộ mượt mà, giàu hơi thở đời thường cho thoại tâm lý của Mẹ Gióng, Gióng và Sen.
   - **Ưu tiên 2 — `Piper / Sherpa-ONNX` (`piper_onnx` / `sherpa_onnx` VITS cục bộ nhẹ trên CPU / RTX 3050 Ti 4GB VRAM) + `edge-tts`:** Đảm bảo tốc độ tổng hợp nhanh cho dàn 15 bạn thân và NPC đông người, qua bộ ngắt nhịp dấu câu `_format_vietnamese_prosody_text`, chèn hơi thở room-tone `140–320ms` và lọc ấm theo tuổi `_apply_age_timbre_dsp` + Hann WSOLA trên NumPy.
2. **Kiến trúc Âm Thanh Dân Gian 4 Lớp (4-Layer Folk Audio Architecture):**
   - **Lớp 1 (`voice_only`):** Đa lượt thoại nhân vật ghép crossfade `15ms`, căn chuẩn với shot cận `closeup_only`.
   - **Lớp 2 (`bgm` — Nhạc dân gian ngũ cung Đông Sơn / Bắc Bộ):** Đàn bầu độc tấu, sáo trúc đồng quê (`sc_02`), đàn nhị trầm buồn nén lệ (`sc_01`, `sc_55`–`sc_63`) và trống đồng Văn Lang dồn dập (`sc_27`, `sc_38`–`sc_51`), tự động sidechain-ducking khi có thoại.
   - **Lớp 3 (`sfx` — Tiếng động nhân quả & thực địa):** Khớp chính xác từng hành động trên hình (`rain_thatch` mưa đêm mái tranh `sc_01`, `rice_paddy_breeze` gió đồng lúa & tiếng sáo diều `sc_02`, `ladle_water_pour` tiếng gáo dừa múc nước chum dội rửa tay `sc_03`, `hearth_fire_soft`, `bamboo_wind`, `sword_slash`, `armor_scrape_ash`).
   - **Lớp 4 (`raw_flow_audio` & `mix`):** Bảo toàn âm môi trường gốc đã lọc sạch giọng nhầm ở shot `listener_reaction`, xuất thành bản master stereo `AAC 44.1 kHz` đạt chuẩn độ lớn điện ảnh.

---

## Phần IV. Dự Toán Tài Nguyên & Chuỗi Lệnh Thực Thi `124 Phút` (`7.440s`, `1080p24`)

- **Ngân sách Flow Credit (`1.691 shots` Stage 2, Stage 1 `0 credits`; retake `1.25x–1.35x` = `2.114–2.283` lượt gọi):**
  - `ultra_priority` (`5 credits/shot`): Gốc `8.455` → thực tế **`10.569 – 11.415 credits`** (`1` tài khoản Ultra phủ trọn 124 phút).
  - `balanced` (`7.5–10 credits/shot`): Gốc `12.683–16.910` → thực tế **`15.853 – 22.829 credits`**.
- **Dung lượng đĩa (`1080p24`, 24 tập):** `~23 – 36 GiB` (`normalized_shots <= 1.5 GiB` LRU, `WardrobeAssetLibrary <= 50 MB`, `LocationEpochLibrary <= 30 MB`, `ThanhGiong_124m_Master.mp4` `~4.6–6.0 GiB`).

```powershell
# Bước 1: Khởi tạo dự án Thánh Gióng V4.0 124 phút (1080p24, giọng miền Bắc, closeup_only, không người dẫn chuyện)
python -X utf8 cli.py init-project --lang vi --slug thanh_giong_90m --title "Thánh Gióng (124 Phút — Bản V4.0 Không Người Dẫn Chuyện)" --genre historical_heroic --quota-mode hybrid_quota --resolution 1080p24 --flow-model omni_flash --voice-region bac --dialogue-mode closeup_only --flow-pool-policy ultra_priority --list-voices --include-npc

# Bước 2: Lập kế hoạch 24 tập / 64 cảnh (7.440s) & kiểm định nghiêm ngặt C1-C5 + zero_narrator_mode
python -X utf8 cli.py plan-episode --slug thanh_giong_90m --episodes 24 --novel "docs\thanh_giong_90m\04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md" --video-type historical_vn_ancient --target-runtime 7440 --pass all --validate-continuity --strict-continuity

# Bước 3: Kiểm thử pilot Stage 1+2 ở chuẩn 24fps & ghép Master 124 phút
python -X utf8 cli.py render-episode --slug thanh_giong_90m --episode 1 --resolution 1080p24 --pause-at-keyframes --offline-tts --validate-continuity
python -X utf8 cli.py stitch-marathon --slug thanh_giong_90m --episodes 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 --out "D:\AI\MakingMovieData\thanh_giong_90m\marathon\ThanhGiong_124m_Master.mp4"
```
