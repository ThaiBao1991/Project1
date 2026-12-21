# 05. Kế Hoạch Diễn Xuất, Khung Cảnh & Phân Bổ Thời Gian Chi Tiết — Phim *Thánh Gióng (124 Phút — V4.0)*

> **Thông số tổng thể:** **124 Phút** (`7.440 giây` | `2 Phần` | `7 Hồi` | `24 Tập` `ep_001`–`ep_024` | `64 Cảnh` `sc_01`–`sc_64` | `1.691 shots` (`4.400s/shot`) | `16 TIER_S / 22 TIER_A / 26 TIER_B` | `34 char_id` (`0` dẫn chuyện, `zero_narrator_mode=True`) | `13 setting_key`)  
> **Mã dự án (`project_slug`):** `thanh_giong_90m` *(giữ nguyên slug tương thích thư mục `docs/thanh_giong_90m/` và cấu hình V5.3; thời lượng đích `7440s`; chuẩn xuất bản `1080p24`; bản phim ghép hoàn chỉnh: `ThanhGiong_124m_Master.mp4`)*  
> **Nguyên tắc đồng bộ V4.0 (`v4.0_124m_zero_narrator_master`):**
> 1. **Không người dẫn chuyện (`zero_narrator_mode=True`):** Toàn bộ danh sách `char_id` trong mỗi cảnh khớp 100% với `04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md`, **tuyệt đối không có thực thể dẫn chuyện off-screen và không viết tắt `peer_01..15` hay `"đủ 15 bạn"`** — mọi diễn viên xuất hiện hoặc có thoại đều được liệt kê tường minh từng `char_id`.
> 2. Mọi chuyển cảnh nối tiếp cùng cụm không gian đều ghi rõ `entrance_cue` / `exit_cue` (`SceneCastPresence`), cầu nối nhân quả `Start+End Frame` (`Bắt đầu` + `Kết thúc`), và sổ bộ quân số (`alive_roster`, `fallen_roster`, `detached_roster`) xuyên `sc_36`–`sc_53`.
> 3. Chuẩn giọng **miền Bắc (`bac`)** trên chuỗi `VieNeu-TTS` + `Piper/Sherpa-ONNX` + âm thanh dân gian 4 lớp với `CHARACTER_NPC_VOICE_CATALOG` (5 mốc giọng Gióng `bac_giong_au_tho`..`bac_giong_tuong`, 4 mốc `bac_me_giong_*`, `bac_sen_co_gai`, NPC phân hóa tuổi) và lưu trạng thái đồng bộ vào `StoryMemory` (`lưu cảnh, lưu phục trang, lưu giọng, lưu tuổi`).

---

## Phần I. Kế Hoạch Cấu Trúc Thư Mục & Đặc Tả File Diễn Xuất (`Acting Files` V5.3)

### 1.1 Tổ Chức Thư Mục Dự Án Chuẩn Dưới `<data_root>/thanh_giong_90m/`

```text
D:\AI\MakingMovieData\
├── _shared_state\ui_prefs.json                         # Ngôn ngữ mặc định (vi)
├── _style_bank\historical_vn_ancient.json              # VideoTypeStyleProfile cổ trang Việt cổ
├── FlowBrowserProfiles\accounts_ledger.json            # Sổ cái /u/0..u/9 đa tài khoản (0 secrets)
└── thanh_giong_90m\
    ├── project_config.json                             # 1080p24, target_runtime=7440, voice_region="bac", closeup_only, zero_narrator_mode=true
    ├── world_bible.json                                # 34 char_id (0 voiceover), 13 setting_key, anti-clone facial geometry
    ├── story_memory.json                               # StoryMemory: scene_states (ep_XXX::sc_YY), wardrobe_states, voice_states, age_snapshots (int tick), battlefield_roster_state
    ├── acting_sheets\                                  # 1.691 files: ep001_sc01_s001.yaml .. ep024_sc64_s1691.yaml
    │   ├── ep_001\ .. ep_019\                          # Phần I — 19 tập, 53 cảnh (1.350 acting sheets)
    │   └── ep_020\ .. ep_024\                          # Phần II — 5 tập, 11 cảnh (341 acting sheets)
    ├── characters\wardrobes\                           # WardrobeAssetLibrary (<= 50 MB LRU, 0 UI text + .json sidecars) + squad_cards/
    ├── locations\epochs\                               # LocationEpochLibrary (<= 30 MB LRU, 13 setting_key Sub-Zones, .webp)
    ├── episodes\ep_001\ .. ep_024\                     # storyboard.json, Stage 1 tripod setups, normalized_shots/ (<= 1.5 GiB), 4-layer folk audio stems/, Episode_XXX.mp4
    └── marathon\ThanhGiong_124m_Master.mp4             # Bản phim 124 phút hoàn chỉnh (7.440s @ 1080p24)
```

### 1.2 Đặc Tả Cấu Trúc File Diễn Xuất (`acting_sheet` — Mở Rộng V5.3)

Mỗi `acting_sheet` tương ứng `1:1` với `ShotSpec` (`ep001_sc01_s001` .. `ep024_sc64_s1691`, thời lượng `<= 4.90s` ở `24fps`), gồm:
- `char_ids` *(list[str] tường minh, không viết tắt, không có người dẫn chuyện)*, `active_speakers`, `cast_presence` (`entrance_cue` / `exit_cue`), `dialogue_turns`, `battlefield_roster` (`alive`, `fallen`, `detached`), `start_frame_ref` / `end_frame_ref` (Stage 2 `Frames to Video`), `blocking_mode` (`speaker_closeup` / `listener_reaction` / `causal_bridge`), `persisted_voice_states`, `persisted_age_stages`.
- Mốc `timeline_tick` tuyến tính đơn điệu: `5` (`sc_01`) → `8` (`sc_02`–`sc_03`) → `10` (`sc_04`–`sc_10`) → `20` (Hồi II) → `30` (Hồi III) → `40` (`sc_30` & Hồi IV) → `50` (`sc_37` & Hồi V) → `60` (`sc_44`–`sc_53`) → `70` (`sc_54`) → `72` (`sc_55`–`sc_59`) → `75` (`sc_60`–`sc_61`) → `80` (`sc_62`–`sc_64`).

### 1.3 Ba Ví Dụ File Diễn Xuất Chuẩn (Đồng Bộ Mã Cảnh 124 Phút V4.0 & Chuẩn V5.3)

#### Ví dụ 1 — Quyết đấu tuyệt mệnh Hồi VI (`ep_018`, `sc_50`: Gióng vs `tuong_dich` & Hải hợp quân dẫn đại quân Triều Đình tràn xuống đồi)

```yaml
# File: D:\AI\MakingMovieData\thanh_giong_90m\acting_sheets\ep_018\ep018_sc50_s018.yaml
shot_id: "ep018_sc50_s018"
scene_id: "sc_50"
episode_id: "ep_018"
duration_sec: 4.5
flow_job_mode: "frames_to_video"
timeline_tick: 60
flashback_target_tick: null

char_ids: ["giong", "tuong_dich", "tuong_trieu_dinh", "peer_07_hai"]
active_speakers: ["tuong_dich", "tuong_trieu_dinh", "peer_07_hai"]
battlefield_roster:
  alive: ["giong", "chien_ma", "tuong_trieu_dinh", "peer_07_hai"]
  fallen_updated: ["tuong_dich"]
  detached_rejoined: ["peer_07_hai"]

start_frame_ref: "episodes/ep_018/normalized_shots/ep018_sc50_s017_last.png"
end_frame_ref: "episodes/ep_018/setups/sc50_setup_ash_shadow_grip.png"
slot_2_passport_or_lineup: "characters/wardrobes/packed_giong_tick60_vs_tuong_dich_1280x720.png"
slot_3_epoch_or_mount: "locations/epochs/duel_scorched_clearing__epoch_00_ash_ground.webp"

dialogue_mode: "always_silent"
voice_profile_id: null
persisted_age_stages:
  giong: "giong_commander"
  peer_07_hai: "young_wounded_messenger"

acting_beat_vi: >
  Cao trào quyết tử trên bãi đất cháy (costume_injury_lock: Gióng mặc giáp lá sắt
  đập thủ công cháy xém, tay phải gãy bó vải đỏ rách giữ bất động sát ngực, chân
  trái khuyết khỏi khung hình dưới — waist-up framing; cổ tay trái vẫn mang vải đỏ
  Sen; tuong_dich mang vết rách má từ sc_49). Gióng (crying_restraint_rule: hàm
  cắn chặt không một tiếng rên) khóa chặt vai tướng địch; tay bọc giáp của tướng
  địch buông rơi dao găm xuống tro xám. Trên sườn đồi sau màn khói, tuong_trieu_dinh
  và peer_07_hai (hợp quân rejoin) dẫn đại quân tràn xuống.

indirect_camera_strategy_vi: >
  safety_indirection_mode = "indirect_shadow" + "indirect_aftermath_relic": quay sát
  mặt tro bóng đổ giằng co và bàn tay thép tướng địch buông rơi dao găm; tuyệt đối
  không quay cận cổ bị cắn hay lưỡi dao đâm lưng; khóa waist-up framing.

safety_status: "SAFE_INDIRECT_REFRAMED"
bgm_mood: "battle_intense"
sfx_tags: ["sword_slash", "war_drum", "armor_scrape_ash"]
```

#### Ví dụ 2 — Cảnh Câm Hồi VII: Hồn Gióng lặng lẽ nhìn Mẹ & Hồi ức tuổi thơ (`ep_022`, `sc_58`: `giong_spirit` + `flashback_target_tick=10`)

```yaml
# File: D:\AI\MakingMovieData\thanh_giong_90m\acting_sheets\ep_022\ep022_sc58_s019.yaml
shot_id: "ep022_sc58_s019"
scene_id: "sc_58"
episode_id: "ep_022"
duration_sec: 4.5
flow_job_mode: "frames_to_video"
timeline_tick: 72
flashback_target_tick: 10

char_ids:
  - "giong"
  - "me_giong"
  - "peer_01_hung"
  - "peer_02_dung"
  - "peer_03_khanh"
  - "peer_04_tuan"
  - "peer_05_cuong"
  - "peer_06_dat"
  - "peer_07_hai"
  - "peer_08_son"
  - "peer_09_loc"
  - "peer_10_phuc"
  - "peer_11_thinh"
  - "peer_12_long"
  - "peer_13_vinh"
  - "peer_14_thanh"
  - "peer_15_binh"
active_speakers: []   # Cảnh câm hoàn toàn ở thực tại

start_frame_ref: "episodes/ep_022/setups/sc58_flashback_hearth_sweet_potato.png"
end_frame_ref: "episodes/ep_022/setups/sc58_flashback_banyan_fireflies_15peers.png"
slot_2_passport_or_lineup: "characters/wardrobes/packed_giong_child_tick10_me_giong_mother_1280x720.png"
slot_3_epoch_or_mount: "locations/epochs/village_home__epoch_00_pristine.webp"

dialogue_mode: "always_silent"
voice_profile_id: null

acting_beat_vi: >
  Nửa đầu (s018): giong_spirit (entity_type="spirit", no_physical_interaction=True —
  bán trong suốt hổ phách-tro, không đổ bóng, không chạm vai mẹ hay 2 chén cơm,
  mẹ không nhìn thấy) đứng nhìn me_giong (tóc bạc nửa đầu từ sc_55) trong bếp rồi
  ra rễ đa ngồi buồn lặng lẽ. Sang shot s019 này, Flashback Write-Guard về tuổi thơ:
  ký ức bữa cơm chiều bẻ củ khoai nóng đẩy bát cơm trắng cho me_giong_mother (tóc đen,
  sc_03) nối với đêm đóm đóm đủ 15 bạn thân (sc_06, Squad_Card_A_child..D_child).

indirect_camera_strategy_vi: >
  Flashback Write-Guard (flashback_target_tick=10) bảo toàn StoryMemory không ghi
  đè tóc bạc nửa đầu của me_giong hay voice_state hiện tại (bac_me_giong_bac_dau).

safety_status: "SAFE_DIRECT"
bgm_mood: "romantic_soft"
sfx_tags: ["bell_chime", "hearth_fire_soft", "bamboo_wind"]
```

#### Ví dụ 3 — Mẹ Gióng tóc bạc nửa đầu, 2 chén cơm, 3 phụ nữ hàng xóm & Khóc thầm sau cánh cửa bếp (`ep_021`, `sc_56`)

```yaml
# File: D:\AI\MakingMovieData\thanh_giong_90m\acting_sheets\ep_021\ep021_sc56_s012.yaml
shot_id: "ep021_sc56_s012"
scene_id: "sc_56"
episode_id: "ep_021"
duration_sec: 4.5
flow_job_mode: "frames_to_video"
timeline_tick: 72
flashback_target_tick: null

char_ids: ["me_giong", "ba_hang_xom", "co_tu_hang_xom", "ba_bay_hang_xom"]
active_speakers: ["ba_hang_xom", "ba_bay_hang_xom", "me_giong"]
cast_presence:
  - { char_id: "me_giong", role_in_scene: "speaker", entrance_cue: "Từ ruộng về bếp bới 2 chén cơm", exit_cue: "Ở lại bếp, sau ra cổng đa sc_57" }
  - { char_id: "ba_hang_xom", role_in_scene: "speaker", entrance_cue: "Cùng Cô Tư, Bà Bảy mang khoai vào thăm", exit_cue: "Chào về qua cổng tre trước khi mẹ đóng cửa bếp" }
  - { char_id: "co_tu_hang_xom", role_in_scene: "active", entrance_cue: "Cùng Bà Tám, Bà Bảy vào bếp", exit_cue: "Chào về trước cùng Bà Bảy" }
  - { char_id: "ba_bay_hang_xom", role_in_scene: "speaker", entrance_cue: "Cùng Bà Tám, Cô Tư vào bếp", exit_cue: "Chào về qua cổng tre" }

dialogue_turns:
  - { turn_index: 1, speaker_id: "ba_hang_xom", voice_profile_id: "bac_hang_xom_ba_tam", emotion_tag: "neutral", speaking_in_reality: true }
  - { turn_index: 2, speaker_id: "ba_bay_hang_xom", voice_profile_id: "bac_hang_xom_ba_bay", emotion_tag: "neutral", speaking_in_reality: true }
  - { turn_index: 3, speaker_id: "me_giong", voice_profile_id: "bac_me_giong_bac_dau", emotion_tag: "restrained_grief", speaking_in_reality: true }

start_frame_ref: "episodes/ep_021/normalized_shots/ep021_sc56_s011_last.png"
end_frame_ref: "episodes/ep_021/setups/sc56_setup_mcu_me_giong_two_bowls.png"
slot_2_passport_or_lineup: "characters/wardrobes/packed_me_giong_halfwhite_ba_hang_xom_1280x720.png"
slot_3_epoch_or_mount: "locations/epochs/village_home__epoch_02_postwar_quiet.webp"

dialogue_mode: "closeup_only"
voice_profile_id: "bac_me_giong_bac_dau"

acting_beat_vi: >
  Trong bếp (village_home__epoch_02_postwar_quiet, KHÔNG hũ tro trên bàn thờ),
  me_giong (tóc bạc nửa đầu từ sc_55) đặt 2 chén cơm trên chõng tre, gắp cá kho
  sang chén kia rồi thẩn thờ. Trước mặt ba_hang_xom, co_tu_hang_xom, ba_bay_hang_xom,
  bà cười điềm tĩnh: "Đâu, Gióng tôi cưỡi ngựa về trời, con ngựa lửa về trời mà,
  rồi hắn đón tôi". Chỉ sau khi cả 3 phụ nữ hàng xóm đã bước ra khỏi cổng (exit_cue),
  bà mới khép cánh cửa gỗ lại và khóc thầm lặng một mình trong làn khói bếp.

safety_status: "SAFE_DIRECT"
bgm_mood: "romantic_soft"
sfx_tags: ["rice_bowl_clink", "hearth_fire_soft", "bamboo_door_creak"]
```

---

## Phần II. Bảng Phân Bổ Khung Cảnh & Thời Gian Chi Tiết Toàn Bộ 124 Phút (`7.440 Giây`, `1.691 Shots`)

### 2.1 Quy Ước Thời Lượng & Phân Hạng Độ Phức Tạp (`16 TIER_S / 22 TIER_A / 26 TIER_B`)

- **Phần I — Tuổi Thơ, Chính Truyện & Chiến Trận (`00:00 – 99:00`):** `6 Hồi` (Hồi I–VI), `19 Tập` (`ep_001`–`ep_019`), `53 Cảnh` (`sc_01`–`sc_53`) = **`5.940 giây` (`99 phút 00 giây`)**, **`1.350 shots`**.
- **Phần II — Hậu Chiến, Đợi Chờ & Đoạn Kết Của Mẹ (`99:00 – 124:00`):** `1 Hồi` (Hồi VII), `5 Tập` (`ep_020`–`ep_024`), `11 Cảnh` (`sc_54`–`sc_64`) = **`1.500 giây` (`25 phút 00 giây`)**, **`341 shots`**.
- **Tổng toàn phim:** **`124 phút` = `7.440 giây` = `1.691 shots`**, trung bình **`4.400s/shot`** (chuẩn `1080p24`, `0` người dẫn chuyện).

---

### 2.2 Bảng Phân Bổ Chi Tiết Đầy Đủ 64 Cảnh (`sc_01` – `sc_64` — Liệt Kê Tường Minh Toàn Bộ `char_id`, `0` Dẫn Chuyện)

#### PHẦN I: TUỔI THƠ, CHÍNH TRUYỆN & CHIẾN TRẬN (`00:00 – 99:00` | `5.940 giây` | `1.350 shots`)

##### HỒI I: TUỔI THƠ ĐẦM ẤM BÊN MẸ, CÁNH ĐỒNG LÚA PHÙ ĐỔNG, 15 BẠN THÂN & DUYÊN GẶP CHIẾN MÃ (`00:00 – 16:50` | `1.010s` | `230 shots` | `ep_001`–`ep_002` | `timeline_tick=5, 8, 10`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Nhịp diễn xuất, `Start+End Frame`, `entrance_cue` / `exit_cue` | Giọng Bắc chuẩn & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_01` | `ep_001` | `TIER_B` | `5` | `00:00–01:55` | `115` | `26` (`4.42s`) | `me_giong`, `giong` · `village_home__epoch_00_pristine` | `entrance`: Đêm mưa bên bài vị cha, `me_giong` treo áo tơi chắn gió, nhường cháo trắng đặc cho `giong_toddler` (~3–4t) & uống nước rau loãng; chuyển bình minh địu con trên lưng ra đồng cấy mạ (`exit`). | `bac_me_giong_tre`, `bac_giong_au_tho` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_02` | `ep_001` | `TIER_B` | `8` | `01:55–03:50` | `115` | `26` (`4.42s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_05_cuong`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_15_binh` · `rice_paddy_field__epoch_00_golden_green` | `scene_cut_reset=True`; cánh đồng lúa cổ xanh-vàng cò trắng bay (bối cảnh thứ 13 `rice_paddy_field`); `giong_young_child` (~7–8t) & 8 bạn (`Squad_Card_A_young_child..D_young_child`) chơi đánh khăng, rồng rắn lên mây, diều lá chuối, cõng Bình qua mương; thấy khói bếp chạy về (`exit`). | `bac_giong_thieu_nhi`, `bac_tre_em_vui` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_03` | `ep_001` | `TIER_B` | `8` | `03:50–05:40` | `110` | `26` (`4.23s`) | `me_giong`, `giong` · `village_home__epoch_00_pristine` | `scene_cut_reset=True`; **Cầu nối nhân quả V5.3 `Start+End Frame`**: mẹ đợi khung cửa (`Trigger`) -> Gióng đặt bó cành khô bên hiên (`Bridge 1`) -> múc **gáo dừa** ở **chum nước sân** rửa tay bùn (`Bridge 2`) -> qua ngưỡng cửa vào bếp (`Bridge 3`), mẹ khâu vai áo, Gióng lấy **1 củ khoai nóng trên mẹt 3 củ** (còn 2 củ) đẩy bát cơm trắng nhường mẹ. | `bac_me_giong_tre`, `bac_giong_thieu_nhi` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_04` | `ep_001` | `TIER_B` | `10` | `05:40–07:20` | `100` | `23` (`4.35s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_08_son`, `peer_09_loc`, `peer_15_binh` · `banyan_gate__epoch_00_peaceful` | `scene_cut_reset=True`; vật tay, bắn nỏ tre, chia khoai nướng; `exit`: cả nhóm kéo ra sông Đuống. | `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_05` | `ep_001` | `TIER_B` | `10` | `07:20–08:50` | `90` | `20` (`4.50s`) | `giong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh` · `river_duong_bank__epoch_00_summer_play` | `scene_cut_reset=True`; `peer_07_hai` bơi sải vượt xoáy sông Đuống bắt 2 cá chép (tiền đề `sc_44`). | `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_06` | `ep_002` | `TIER_B` | `10` | `08:50–10:20` | `90` | `20` (`4.50s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh` · `banyan_gate__epoch_00_peaceful` | `scene_cut_reset=True`; đêm đóm đóm `Squad_Card_A_child..D_child`, ước mơ giữ yên bình (nguồn flashback `t=10`). | `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_07` | `ep_002` | `TIER_A` | `10` | `10:20–11:55` | `95` | `22` (`4.32s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_07_hai`, `peer_09_loc`, `chien_ma` · `forest_hunting_ground__epoch_00_pristine` | `scene_cut_reset=True`; vệt máu rừng già & phát hiện `chien_ma` sập bẫy (`left_foreleg="wounded"`). | `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_08` | `ep_002` | `TIER_A` | `10` | `11:55–13:40` | `105` | `24` (`4.38s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_05_cuong`, `peer_07_hai`, `peer_09_loc` · `forest_hunting_ground__epoch_00_pristine` | `entrance`: `peer_05_cuong` tiếp sức bẩy gọng sắt giải cứu `chien_ma` (`EQUINE_ANATOMY_GUARD`). | `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_09` | `ep_002` | `TIER_B` | `10` | `13:40–15:15` | `95` | `21` (`4.52s`) | `giong`, `me_giong`, `chien_ma`, `peer_01_hung`, `peer_08_son` · `village_home__epoch_00_pristine` | `scene_cut_reset=True`; giã lá đắp chân ngựa; mẹ lấy vải xô quấn băng; `exit`: Hùng & Sơn chào về. | `bac_me_giong_tre`, `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_10` | `ep_002` | `TIER_B` | `10` | `15:15–16:50` | `95` | `22` (`4.32s`) | `giong`, `chien_ma`, `co_gai`, `peer_01_hung`, `peer_15_binh` · `banyan_gate__epoch_00_peaceful` | `scene_cut_reset=True`; `co_gai_girl` trao khoai & lá ngải rồi chạy vào xóm. | `bac_sen_co_gai`, `bac_giong_thieu_nien`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| **Tổng Hồi I** | **`ep_001`–`002`** | **2A / 8B** | **`5..10`** | **`00:00–16:50`** | **`1.010s`** | **`230`** | **10 cảnh (`530s + 480s` = `121 + 109 shots`)** | **Tuổi thơ 3 bậc (3–4t, 7–8t, 14t), 15 bạn & cứu `chien_ma`** | **100% Miền Bắc (`0` VO)** | **8 `SAFE_DIRECT`, 2 `SAFE_INDIRECT`** |

##### HỒI II: HAI NĂM SAU — QUAN HUYỆN TÀN ÁC, NẠN ĐÓI & VÙNG LÊN PHẢN KHÁNG (`16:50 – 33:35` | `1.005s` | `228 shots` | `ep_003`–`ep_005` | `timeline_tick=20`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Nhịp diễn xuất, `entrance_cue` / `exit_cue` & Khóa phục trang | Giọng Bắc chuẩn & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_11` | `ep_003` | `TIER_B` | `20` | `16:50–18:55` | `125` | `28` (`4.46s`) | `giong`, `chien_ma`, `co_gai` · `banyan_gate__epoch_00_peaceful` | `scene_cut_reset=True`; Gióng (`giong_youth`) cài **trâm gỗ mun** cho Sen (`co_gai_youth` đeo vải đỏ cổ tay). | `bac_giong_thanh_nien`, `bac_sen_co_gai` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_12` | `ep_003` | `TIER_A` | `20` | `18:55–21:00` | `125` | `28` (`4.46s`) | `giong`, `quan_dia_phuong`, `peer_01_hung`, `peer_03_khanh`, `peer_05_cuong`, `me_giong` · `banyan_gate__epoch_01_refugee_road` | `scene_cut_reset=True`; đóng cổng tre; **Gióng nhẫn nhịn vì sợ liên lụy mẹ, gia đình & dân làng**; `exit`: Quan Huyện về nha môn. | `bac_quan_tham_huyen`, `bac_giong_thanh_nien`, `bac_me_giong_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_13` | `ep_003` | `TIER_A` | `20` | `21:00–23:00` | `120` | `27` (`4.44s`) | `quan_dia_phuong`, `thieu_nu_phu_dong`, `giong`, `peer_01_hung`, `peer_11_thinh`, `me_giong` · `banyan_gate__epoch_01_refugee_road` | **[MỚI R2]** Quan Huyện ăn no mặc đẹp, ép tuyển `thieu_nu_phu_dong` làm thiếp, **ném xương** cho dân đói tranh nhau, **xử tử** dân phản đối vì `"làm phản"`. | `bac_dan_binh_tre`, `bac_quan_tham_huyen`, `bac_nu_tre`, `bac_giong_thanh_nien` · `closeup_only` | `indirect_shadow` & `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_14` | `ep_004` | `TIER_B` | `20` | `23:00–24:45` | `105` | `24` (`4.38s`) | `giong`, `me_giong`, `co_gai`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `peer_04_tuan`, `peer_08_son`, `peer_10_phuc`, `peer_15_binh` · `banyan_gate__epoch_01_refugee_road` | `scene_cut_reset=True`; dòng người tị nạn & **3 phụ nữ hàng xóm** (`ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`) nấu cháo, sẻ chia. | `bac_me_giong_tre`, `bac_hang_xom_*`, `bac_sen_co_gai`, `bac_dan_binh_tre` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_15` | `ep_004` | `TIER_A` | `20` | `24:45–26:40` | `115` | `26` (`4.42s`) | `nguoi_cha_lang_khac`, `me_ngheo_doi_khat`, `tre_em_khoc_ba`, `giong`, `me_giong`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `peer_01_hung`, `peer_07_hai`, `peer_11_thinh` · `banyan_gate__epoch_01_refugee_road` | **[MỞ RỘNG R2]** `entrance`: Ông Tư, `me_ngheo_doi_khat`, `tre_em_khoc_ba` vào làng; **em bé khóc khản gọi `"ba"` trên vai mẹ; mẹ nhường phần ăn cuối cho con rồi chết đói**. | `bac_tre_em_khoc`, `bac_me_doi_khat`, `bac_lao_nong_ong_tu`, `bac_giong_thanh_nien` · `closeup_only` | `indirect_eyes_reaction` & `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_16` | `ep_004` | `TIER_A` | `20` | `26:40–28:25` | `105` | `24` (`4.38s`) | `nguoi_cha_luu_lac`, `dua_tre_luu_lac`, `giong`, `me_giong`, `co_gai`, `peer_01_hung`, `peer_15_binh` · `banyan_gate__epoch_01_refugee_road` | `exit` 3 phụ nữ hàng xóm sang chăm trẻ mồ côi; `dua_tre_luu_lac` tắt thở trên tay cha; `me_giong` giữ bình tĩnh kiên cường. | `bac_lao_nong_ong_tu`, `bac_tre_em_khoc`, `bac_me_giong_tre` · `closeup_only` | `indirect_eyes_reaction` & `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_17` | `ep_005` | `TIER_B` | `20` | `28:25–30:15` | `110` | `25` (`4.40s`) | `giong`, `me_giong` · `village_home__epoch_00_pristine` | **[MỚI R2]** `scene_cut_reset=True`; Gióng đứng lặng sau dậu **thương mẹ vất vả nhịn ăn** nhường gạo mà chưa thể giúp trực tiếp vì sợ liên lụy mẹ. | `bac_me_giong_tre`, `bac_giong_thanh_nien` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_18` | `ep_005` | `TIER_B` | `20` | `30:15–31:50` | `95` | `22` (`4.32s`) | `giong`, `me_giong` · `village_home__epoch_00_pristine` | Đêm mài dao săn trên tảng đá; ý chí rắn rỏi bảo vệ mái tranh của `me_giong` (không khóc lớn). | `bac_me_giong_tre`, `bac_giong_thanh_nien` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_19` | `ep_005` | `TIER_A` | `20` | `31:50–33:35` | `105` | `24` (`4.38s`) | `quan_dia_phuong`, `giong`, `me_giong`, `peer_01_hung`, `peer_03_khanh`, `peer_05_cuong`, `peer_11_thinh`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `nguoi_cha_lang_khac` · `banyan_gate__epoch_01_refugee_road` | **[MỚI R2]** `scene_cut_reset=True`; Quan Huyện ép **nộp thêm gạo** -> đạp ngã Bà Bảy -> **Gióng & toàn thể dân chúng vùng lên phản kháng**. | `bac_quan_tham_huyen`, `bac_hang_xom_ba_bay`, `bac_giong_thanh_nien`, `bac_hang_xom_co_tu` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| **Tổng Hồi II** | **`ep_003`–`005`** | **5A / 4B** | **`20`** | **`16:50–33:35`** | **`1.005s`** | **`228`** | **9 cảnh (`370s + 325s + 310s` = `83 + 74 + 71 shots`)** | **Quan Huyện bóc lột, nạn đói, thương mẹ & vùng lên** | **100% Miền Bắc (`0` VO)** | **5 `SAFE_DIRECT`, 4 `SAFE_INDIRECT`** |

##### HỒI III: PHÁT LÚA, ÂM MƯU TRẢ THÙ, 3 TRẬN PHỤC KÍCH & DÂN CHÚNG ĐỒNG LÒNG (`33:35 – 53:15` | `1.180s` | `268 shots` | `ep_006`–`ep_009` | `timeline_tick=30..40`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Nhịp diễn xuất, `entrance_cue` / `exit_cue` & Khóa phục trang | Giọng Bắc chuẩn & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_20` | `ep_006` | `TIER_A` | `30` | `33:35–35:30` | `115` | `26` (`4.42s`) | `quan_dia_phuong`, `giong`, `peer_01_hung`, `peer_05_cuong`, `me_giong`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `nguoi_cha_lang_khac` · `banyan_gate__epoch_01_refugee_road` | **[MỚI R2]** Quan Huyện **trốn trong nhà**; Gióng phá kho **phát lúa**; hắn quỳ **xin tha** nhưng **thầm âm mưu sau hòa bình giết cả nhà Gióng & toàn bộ `dân đen`**; `exit`: dân làng mang lúa về. | `bac_giong_thanh_nien`, `bac_quan_tham_huyen`, `bac_hang_xom_ba_tam` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_21` | `ep_006` | `TIER_B` | `30` | `35:30–37:00` | `90` | `20` (`4.50s`) | `giong`, `co_gai` · `banyan_gate__epoch_01_refugee_road` | `scene_cut_reset=True`; **R4 chuyển phục trang:** `co_gai` tháo **dải vải đỏ** buộc cổ tay trái `giong` (từ đây Sen không còn vải đỏ cổ tay). | `bac_sen_co_gai`, `bac_giong_thanh_nien` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_22` | `ep_006` | `TIER_A` | `30` | `37:00–38:35` | `95` | `22` (`4.32s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh` · `village_training_yard__epoch_00_hidden_camp` | `scene_cut_reset=True`; đủ 15 bạn thân luyện tập sau lũy tre; bàn 3 trận phục kích đoạt lương & vũ khí. | `bac_giong_thanh_nien`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_23` | `ep_007` | `TIER_A` | `30` | `38:35–40:15` | `100` | `23` (`4.35s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_07_hai`, `peer_09_loc`, `peer_13_vinh` · `enemy_outpost_night__epoch_00_alert` | **[R2 Phục kích #1]** `scene_cut_reset=True`; đánh úp trạm gác đêm đoạt giáo thép, giáp da & bao lương khô. | `bac_giong_thanh_nien`, `bac_dan_binh_tre` · `closeup_only` | `indirect_shadow` & `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_24` | `ep_007` | `TIER_S` | `30` | `40:15–42:05` | `110` | `25` (`4.40s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_05_cuong`, `peer_06_dat`, `peer_08_son`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_14_thanh`, `peer_15_binh` · `guerrilla_valley__epoch_00_ambush_mist` | **[MỚI R2 Phục kích #2]** `scene_cut_reset=True`; chặn đánh đoàn xe lương-thép trong hẻm núi đá, vần gạo & sắt về làng. | `bac_giong_thanh_nien`, `bac_dan_binh_tre` · `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_25` | `ep_007` | `TIER_A` | `30` | `42:05–43:45` | `100` | `23` (`4.35s`) | `giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh` · `river_duong_bank__epoch_00_summer_play` -> `village_training_yard__epoch_01_forging_active` | **[R2 Phục kích #3]** `scene_cut_reset=True`; đục thuyền đánh kho bến sông thả bè gạo cho dân & lò rèn Sơn rực đỏ (`Squad_Card_A..D`). | `bac_dan_binh_tre`, `bac_giong_thanh_nien` · `closeup_only` | `indirect_shadow` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_26` | `ep_008` | `TIER_A` | `30` | `43:45–45:30` | `105` | `24` (`4.38s`) | `tuong_dich` · `enemy_outpost_night__epoch_01_raided` | `scene_cut_reset=True`; `tuong_dich` bẻ mũi tên tre, hạ lệnh kéo 200 kỵ binh đánh thẳng Phù Đổng. | `bac_tuong_dich` · `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_27` | `ep_008` | `TIER_S` | `30` | `45:30–47:40` | `130` | `30` (`4.33s`) | `giong`, `chien_ma`, `me_giong`, `co_gai`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh`, `quan_dia_phuong`, `tuong_dich` · `village_raid_battle__epoch_00_raid_fire` | `scene_cut_reset=True`; trận càn Phù Đổng trong biển lửa; Quan Huyện lại núp hầm; Gióng & 15 bạn chặn cổng cứu dân. | `bac_giong_thanh_nien`, `bac_quan_tham_huyen`, `bac_dan_binh_tre` · `closeup_only` | `indirect_offscreen_impact` & `indirect_eyes_reaction` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_28` | `ep_008` | `TIER_A` | `30` | `47:40–49:35` | `115` | `26` (`4.42s`) | `giong`, `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac`, `peer_01_hung`, `peer_07_hai`, `peer_10_phuc` · `village_raid_battle__epoch_01_aftermath` | Lò máu sau trận càn: nhấn mạnh **toàn bộ đều là dân chúng thường dân** cùng các người cha mất gia đình đứng lên theo Gióng. | `bac_lao_nong_ong_tu`, `bac_giong_thanh_nien` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_29` | `ep_009` | `TIER_A` | `30` | `49:35–51:30` | `115` | `26` (`4.42s`) | `giong`, `quan_dia_phuong`, `peer_01_hung`, `peer_03_khanh`, `peer_08_son`, `peer_11_thinh`, `tuong_dich` · `village_raid_battle__epoch_01_aftermath` & `village_home__epoch_01_burned` | Đối chất giữa tro tàn; Quan Huyện nuôi sâu mối thù; hiệu triệu kéo địch lên núi Sóc giữ mẹ già & trẻ nhỏ. | `bac_giong_thanh_nien`, `bac_quan_tham_huyen`, `bac_dan_binh_tre` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_30` | `ep_009` | `TIER_B` | `40` | `51:30–53:15` | `105` | `23` (`4.57s`) | `giong`, `chien_ma`, `me_giong`, `co_gai`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh`, `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac` · `banyan_gate__epoch_02_farewell` | `scene_cut_reset=True`; **`me_giong` tóc mới điểm vài sợi bạc nhẹ** (`bac_me_giong_chinh_chien`) cùng Sen & 3 hàng xóm tiễn đoàn dân chúng lên núi (nguồn flashback `t=40`). | `bac_me_giong_chinh_chien`, `bac_giong_tuong`, `bac_hang_xom_co_tu` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| **Tổng Hồi III** | **`ep_006`–`009`** | **2S / 7A / 2B** | **`30..40`** | **`33:35–53:15`** | **`1.180s`** | **`268`** | **11 cảnh (`300+310+350+220s` = `68+71+80+49 shots`)** | **Phát lúa, 3 trận phục kích, dân chúng đồng lòng** | **100% Miền Bắc (`0` VO)** | **4 `SAFE_DIRECT`, 7 `SAFE_INDIRECT`** |

##### HỒI IV: HÀNH QUÂN NÚI SÓC, NHA TRẤN QUAN LIÊU, VÒNG VÂY LỬA & DỒN GIÁP (`53:15 – 66:30` | `795s` | `181 shots` | `ep_010`–`ep_012` | `timeline_tick=40..50`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Nhịp diễn xuất, `entrance_cue` / `exit_cue` & Sổ bộ | Giọng Bắc chuẩn & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_31` | `ep_010` | `TIER_A` | `40` | `53:15–55:05` | `110` | `25` (`4.40s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh`, `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac` · `guerrilla_valley__epoch_00_ambush_mist` | Hành quân vào thung lũng núi Sóc, cử người xuống trấn cầu viện triều đình. | `bac_giong_tuong`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_32` | `ep_010` | `TIER_A` | `40` | `55:05–56:40` | `95` | `22` (`4.32s`) | `quan_tham_lieu`, `tuong_trieu_dinh`, `su_gia_trieu_dinh`, `giong`, `peer_07_hai`, `peer_15_binh`, `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac` · `royal_court_hall__epoch_00_tribunal_solemn` <-> `guerrilla_valley__epoch_00_ambush_mist` | `scene_cut_reset=True`; đối lập nha trấn tiệc tùng gạt lời cầu viện & nghĩa quân rét đói trên núi. | `bac_quan_tham_huyen`, `bac_tuong_trieu_dinh`, `bac_giong_tuong` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_33` | `ep_010` | `TIER_S` | `40` | `56:40–58:35` | `115` | `26` (`4.42s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh`, `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac` · `guerrilla_valley__epoch_00_ambush_mist` | `scene_cut_reset=True`; phục kích khe núi lau sậy xóa sổ đội tiên phong địch. | `bac_giong_tuong`, `bac_dan_binh_tre` · `always_silent` / `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_34` | `ep_011` | `TIER_A` | `40` | `58:35–60:30` | `115` | `26` (`4.42s`) | `giong`, `peer_01_hung`, `peer_04_tuan`, `peer_08_son`, `peer_09_loc`, `peer_14_thanh`, `tuong_dich` · `guerrilla_valley__epoch_00_ambush_mist` | `tuong_dich` chia 3 cánh quân khóa núi; **`peer_09_loc` trúng tên độc (`left_shoulder="wounded"`)**. | `bac_tuong_dich`, `bac_dan_binh_tre`, `bac_giong_tuong` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_35` | `ep_011` | `TIER_A` | `40` | `60:30–62:25` | `115` | `26` (`4.42s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_07_hai`, `peer_09_loc`, `peer_10_phuc`, `peer_14_thanh`, `peer_15_binh`, `tuong_dich` · `burning_mountain_ring__epoch_00_encircled` | `scene_cut_reset=True`; vòng vây đuốc đỏ rực bốn bề chân núi; `tuong_dich` lệnh đổ dầu thông. | `bac_dan_binh_tre`, `bac_tuong_dich` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_36` | `ep_012` | `TIER_S` | `40` | `62:25–64:30` | `125` | `28` (`4.46s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_04_tuan`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_14_thanh` · `burning_mountain_ring__epoch_01_wildfire` | Biển lửa bùng cháy; **`peer_09_loc` HY SINH** (`fallen_roster`: `peer_09_loc`) chỉ khe đông bắc. | `bac_dan_binh_tre`, `bac_giong_tuong` · `closeup_only` | `indirect_eyes_reaction` & `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_37` | `ep_012` | `TIER_S` | `50` | `64:30–66:30` | `120` | `28` (`4.29s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh`, `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac` · `burning_mountain_ring__epoch_01_wildfire` | **Sổ bộ đồng bộ (`alive`: 14 bạn + 2 cha; `fallen`: Lộc);** 14 bạn **cởi sạch giáp sắt** bọc Gióng & `chien_ma`; Long buộc băng đỏ vào thương Gióng; `peer_15_binh` `left_cheek="wounded"`; chia 2 đợt phá vây. | `bac_giong_tuong`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| **Tổng Hồi IV** | **`ep_010`–`012`** | **3S / 4A** | **`40..50`** | **`53:15–66:30`** | **`795s`** | **`181`** | **7 cảnh (`320+230+245s` = `73+52+56 shots`)** | **Quan liêu, vòng vây lửa, Lộc hy sinh & dồn giáp** | **100% Miền Bắc (`0` VO)** | **4 `SAFE_DIRECT`, 3 `SAFE_INDIRECT`** |

##### HỒI V: HAI ĐỢT PHÁ VÂY KHỐC LIỆT, BƠI SÔNG BÁO TIN & CẢM TỬ TRẢ THÙ (`66:30 – 85:40` | `1.150s` | `261 shots` | `ep_013`–`ep_016` | `timeline_tick=50..60`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Sổ bộ quân số & Nhịp diễn xuất | Giọng Bắc chuẩn & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_38` | `ep_013` | `TIER_S` | `50` | `66:30–68:35` | `125` | `28` (`4.46s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_05_cuong`, `peer_07_hai`, `peer_14_thanh`, `peer_15_binh` · `blood_breakout_pass__epoch_00_scorched_pass` | **[Phá vây #1A]** Mở đường cho Hải với thương vong nặng & đau đớn rõ nét; `giong` `torso_shoulders="wounded"`; **`fallen`: +`peer_02_dung`, `peer_03_khanh`, `peer_05_cuong`**. | `bac_dan_binh_tre`, `bac_giong_tuong` · `closeup_only` | `indirect_offscreen_impact` & `indirect_shadow` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_39` | `ep_013` | `TIER_S` | `50` | `68:35–70:40` | `125` | `28` (`4.46s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_04_tuan`, `peer_06_dat`, `peer_07_hai`, `peer_13_vinh`, `peer_15_binh` · `blood_breakout_pass__epoch_00_scorched_pass` | **[Phá vây #1B]** **`fallen`: +`peer_06_dat`, `peer_13_vinh`**; **`peer_07_hai` nhận `forehead="wounded"` + `left_shoulder="wounded"`** thoát vòng (**`detached`: `["peer_07_hai"]`**) cùng Gióng/Hùng/Tuấn/Bình, khối núi sau bị cắt đứt. | `bac_dan_binh_tre`, `bac_giong_tuong` · `closeup_only` | `indirect_shadow` & `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_40` | `ep_014` | `TIER_S` | `50` | `70:40–72:50` | `130` | `30` (`4.33s`) | `nguoi_cha_luu_lac`, `nguoi_cha_lang_khac`, `peer_08_son`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_14_thanh` · `blood_breakout_pass__epoch_00_scorched_pass` | **[MỚI R2 — Phá vây #2A]** `scene_cut_reset=True`; bị vây đốt trên núi; **đông đảo NPC dân làng phản kháng & hy sinh lớn** (2–3 người yếu ôm giữ địch); **`fallen`: +`nguoi_cha_luu_lac`, `nguoi_cha_lang_khac`**. | `bac_lao_nong_ong_tu`, `bac_dan_binh_tre` · `closeup_only` | `indirect_shadow` & `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_41` | `ep_014` | `TIER_S` | `50` | `72:50–75:00` | `130` | `30` (`4.33s`) | `peer_08_son`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_14_thanh` · `blood_breakout_pass__epoch_01_fallen_pass` | **[MỚI R2 — Phá vây #2B]** **Gần như toàn quân tử trận (`fallen`: +`peer_08_son`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_14_thanh`)**; số ít dân binh sống sót chiến đấu trong căm thù rút lên triền núi tây. | `bac_dan_binh_tre` · `closeup_only` | `indirect_aftermath_relic` & `indirect_eyes_reaction` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_42` | `ep_015` | `TIER_S` | `50` | `75:00–77:10` | `130` | `30` (`4.33s`) | `giong`, `chien_ma`, `peer_01_hung`, `peer_04_tuan`, `peer_15_binh`, `peer_07_hai` · `blood_breakout_pass__epoch_01_fallen_pass` | `scene_cut_reset=True`; **`fallen`: +`peer_04_tuan`, `peer_15_binh`, `peer_01_hung`** (đủ 14 bạn hy sinh); Gióng & `chien_ma` bén lửa phóng khỏi hẻm cùng Hải (`detached`). | `bac_dan_binh_tre`, `bac_giong_thieu_nien`, `bac_giong_tuong` · `closeup_only` | `indirect_eyes_reaction` & `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_43` | `ep_015` | `TIER_A` | `50` | `77:10–79:10` | `120` | `27` (`4.44s`) | `giong`, `chien_ma`, `peer_07_hai` · `duel_scorched_clearing__epoch_00_ash_ground` | `scene_cut_reset=True`; rìa rừng cháy cạnh sông Đuống, Gióng ép `peer_07_hai` (`detached`) xuống sông gọi viện binh. | `bac_giong_tuong`, `bac_dan_binh_tre` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_44` | `ep_016` | `TIER_A` | `60` | `79:10–81:00` | `110` | `25` (`4.40s`) | `peer_07_hai`, `tuong_trieu_dinh` · `river_duong_bank__epoch_01_war_crossing` | `scene_cut_reset=True`; Hải (`detached`, `wounded`) bơi qua sông Đuống máu nhuộm nước & gặp `tuong_trieu_dinh`. | `bac_dan_binh_tre`, `bac_tuong_trieu_dinh` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_45` | `ep_016` | `TIER_S` | `60` | `81:00–83:20` | `140` | `32` (`4.38s`) | `giong`, `chien_ma`, `tuong_dich` · `duel_scorched_clearing__epoch_00_ash_ground` | `scene_cut_reset=True`; Gióng hứng mưa tên trước `tuong_dich`; dân binh trên đồi tây chứng kiến "ngựa lửa" trước khi về làng. | `bac_tuong_dich`, `bac_giong_tuong` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_46` | `ep_016` | `TIER_S` | `60` | `83:20–85:40` | `140` | `31` (`4.52s`) | `giong`, `chien_ma`, `tuong_dich` · `duel_scorched_clearing__epoch_00_ash_ground` | **[MỚI R2]** Tàn quân dân binh sống sót (không có người đã hy sinh) lao lên đánh cảm tử lần cuối & cơn thịnh nộ trả thù của Gióng. | `bac_tuong_dich`, `bac_giong_tuong` · `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| **Tổng Hồi V** | **`ep_013`–`016`** | **7S / 2A** | **`50..60`** | **`66:30–85:40`** | **`1.150s`** | **`261`** | **9 cảnh (`250+260+250+390s` = `56+60+57+88 shots`)** | **2 đợt phá vây đồng bộ quân số, bơi sông & trả thù** | **100% Miền Bắc (`0` VO)** | **2 `SAFE_DIRECT`, 7 `SAFE_INDIRECT`** |

##### HỒI VI: QUYẾT ĐẤU TÀN PHẾ, ĐẠI THẮNG TRIỀU ĐÌNH, DI NGÔN GIẤU MẸ & XỬ ÁN QUAN THAM (`85:40 – 99:00` | `800s` | `182 shots` | `ep_017`–`ep_019` | `timeline_tick=60`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Sổ bộ quân số & Nhịp diễn xuất | Giọng Bắc chuẩn & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_47` | `ep_017` | `TIER_S` | `60` | `85:40–87:20` | `100` | `23` (`4.35s`) | `giong`, `chien_ma`, `tuong_dich` · `duel_scorched_clearing__epoch_00_ash_ground` | `giong` nhận `torso_ribs="wounded"`; `chien_ma` nhận `chest_and_flanks="wounded"`. | `bac_tuong_dich`, `bac_giong_tuong` · `always_silent` / `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_48` | `ep_017` | `TIER_S` | `60` | `87:20–89:00` | `100` | `23` (`4.35s`) | `giong`, `chien_ma`, `tuong_dich`, `peer_07_hai`, `tuong_trieu_dinh` · `duel_scorched_clearing__epoch_00_ash_ground` | **`giong` `right_arm="wounded"` + `left_leg="severed"` (`waist-up lock`)**; `peer_07_hai` & `tuong_trieu_dinh` tới sống đồi nam. | `bac_dan_binh_tre`, `bac_tuong_dich` · `closeup_only` | `indirect_shadow` & `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_49` | `ep_017` | `TIER_S` | `60` | `89:00–90:35` | `95` | `22` (`4.32s`) | `giong`, `chien_ma`, `tuong_dich` · `duel_scorched_clearing__epoch_00_ash_ground` | Gióng phóng dao tay trái rách má **`tuong_dich` (`cheek="wounded"`)** & nhào sang. | `bac_giong_tuong`, `bac_tuong_dich` · `closeup_only` | `indirect_eyes_reaction` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_50` | `ep_018` | `TIER_S` | `60` | `90:35–92:55` | `140` | `32` (`4.38s`) | `giong`, `tuong_dich`, `tuong_trieu_dinh`, `peer_07_hai` · `duel_scorched_clearing__epoch_00_ash_ground` | Cắn cổ **`tuong_dich` TỬ TRẬN** (`fallen`); **`peer_07_hai` hợp quân (`rejoined`)** cùng `tuong_trieu_dinh` tràn xuống đồi. | `bac_tuong_dich`, `bac_tuong_trieu_dinh`, `bac_dan_binh_tre` · `closeup_only` / `always_silent` | `indirect_shadow` & `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_51` | `ep_018` | `TIER_A` | `60` | `92:55–94:35` | `100` | `23` (`4.35s`) | `tuong_trieu_dinh`, `peer_07_hai` · `river_duong_bank__epoch_01_war_crossing` & `duel_scorched_clearing__epoch_00_ash_ground` | Vượt bến sông Đuống dọn sạch tàn quân giặc rút khỏi bờ cõi; Hải quay ngựa phi về bãi tro chỗ Gióng. | `bac_tuong_trieu_dinh`, `bac_dan_binh_tre` · `closeup_only` | `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_52` | `ep_019` | `TIER_B` | `60` | `94:35–97:00` | `145` | `33` (`4.39s`) | `giong`, `chien_ma`, `peer_07_hai`, `tuong_trieu_dinh`, `me_giong` *(flashback `t=40`)*, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh` *(flashback `t=10`)* · `duel_scorched_clearing__epoch_00_ash_ground` <-> `banyan_gate__epoch_00_peaceful` & `epoch_02_farewell` | Di ngôn chôn tro gốc đa & giấu mẹ; flashback `t=10` đủ 15 bạn & `t=40` mẹ; **`giong` & `chien_ma` chết hẳn tại đây**; Hải tháo vải đỏ Sen bọc tro & giữ mũi giáo gãy. | `bac_tuong_trieu_dinh`, `bac_dan_binh_tre`, `bac_giong_tuong` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_53` | `ep_019` | `TIER_A` | `60` | `97:00–99:00` | `120` | `26` (`4.62s` -> giữ `120/26`) | `tuong_trieu_dinh`, `su_gia_trieu_dinh`, `peer_07_hai`, `quan_dia_phuong`, `quan_tham_lieu` · `royal_court_hall__epoch_00_tribunal_solemn` | **[MỞ RỘNG R2]** `scene_cut_reset=True`; đại điện xử án **vạch trần âm mưu giết cả nhà Gióng & dân đen của `quan_dia_phuong`** + trị tội `quan_tham_lieu` (cả hai **bị xử tử** `indirect_shadow`). | `bac_su_gia_trieu_dinh`, `bac_quan_tham_huyen`, `bac_dan_binh_tre`, `bac_tuong_trieu_dinh` · `closeup_only` | `indirect_shadow` & `indirect_offscreen_impact` (`SAFE_INDIRECT_REFRAMED`) |
| **Tổng Hồi VI** | **`ep_017`–`019`** | **4S / 2A / 1B** | **`60`** | **`85:40–99:00`** | **`800s`** | **`182`** | **7 cảnh (`295+240+265s` = `68+55+59 shots`)** | **Quyết đấu, `chien_ma` chết hẳn & vạch trần âm mưu** | **100% Miền Bắc (`0` VO)** | **0 `SAFE_DIRECT`, 7 `SAFE_INDIRECT`** |
| **CỘNG PHẦN I** | **`ep_001`–`019`** | **16S / 22A / 15B** | **`5..60`** | **`00:00–99:00`** | **`5.940s`** | **`1.350`** | **19 Tập / 53 Cảnh (`99 phút 00 giây`)** | **Toàn bộ tuổi thơ, chính truyện & chiến trận đồng bộ** | **100% Miền Bắc (`0` VO)** | **23 `SAFE_DIRECT`, 30 `SAFE_INDIRECT`** |

---

#### PHẦN II: HẬU CHIẾN, ĐỢI CHỜ & ĐOẠN KẾT CỦA MẸ (`99:00 – 124:00` | `1.500 giây` | `341 shots`)

##### HỒI VII: NGỰA LỬA VỀ TRỜI, TÓC BẠC NỬA ĐẦU, TRẺ EM THANH BÌNH & NGÔI ĐỀN LINH THIÊNG (`99:00 – 124:00` | `1.500s` | `341 shots` | `ep_020`–`ep_024` | `timeline_tick=70, 72, 75, 80`)

| Cảnh | Tập | Tier | `tick` | Khung giờ | Giây | Shots (`TB`) | Danh sách `char_id` tường minh & `setting_key__epoch_id` | Kiểm soát `entrance_cue` / `exit_cue` & Diễn xuất V5.3 | Giọng Bắc chuẩn (Aging/Sen) & `dialogue_mode` | `safety_indirection_mode` |
|---|---|---:|---:|---|---:|---:|---|---|---|---|
| `sc_54` | `ep_020` | `TIER_B` | `70` | `99:00–101:25` | `145` | `33` (`4.39s`) | `peer_07_hai`, `me_giong`, `co_gai`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom` · `banyan_gate__epoch_03_ash_burial` | `scene_cut_reset=True`; Hải (`scarred`) báo tin `"ngựa lửa về trời"`; `me_giong` (`me_giong_farewell`, tóc mới điểm vài sợi bạc) không lộ đau buồn; `exit`: hàng xóm & Sen về, mẹ vào nhà, đêm Hải chôn tro dưới gốc đa rồi rời đi. | `bac_dan_binh_tre` (khàn), `bac_sen_co_gai`, `bac_me_giong_chinh_chien`, `bac_hang_xom_ba_tam` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_55` | `ep_020` | `TIER_B` | `72` | `101:25–103:40` | `135` | `31` (`4.35s`) | `su_gia_trieu_dinh`, `me_giong`, `co_gai`, `peer_07_hai`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom` · `village_home__epoch_02_postwar_quiet` | `scene_cut_reset=True`; `entrance`: sứ giả vào sân + Hải, Sen, 3 hàng xóm vào sân; **`me_giong` tóc bạc nửa đầu sau 1 đêm** (`bac_me_giong_bac_dau`); `exit`: sứ giả, Hải, Sen & 3 hàng xóm lần lượt chào về. | `bac_su_gia_trieu_dinh`, `bac_hang_xom_ba_tam`, `bac_hang_xom_co_tu`, `bac_me_giong_bac_dau`, `bac_sen_co_gai` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_56` | `ep_021` | `TIER_B` | `72` | `103:40–105:55` | `135` | `31` (`4.35s`) | `me_giong`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom` · `village_home__epoch_02_postwar_quiet` | `scene_cut_reset=True`; `entrance`: 3 hàng xóm sang thăm bữa trưa **2 chén cơm**; mẹ cười đáp *"ngựa lửa về trời"*; `exit`: 3 hàng xóm ra cổng, mẹ đóng cửa bếp **khóc thầm lặng sau cánh cửa & khói bếp**. | `bac_hang_xom_ba_tam`, `bac_hang_xom_ba_bay`, `bac_me_giong_bac_dau` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_57` | `ep_021` | `TIER_B` | `72` | `105:55–108:10` | `135` | `31` (`4.35s`) | `me_giong`, `co_gai`, `ba_hang_xom`, `co_tu_hang_xom` · `banyan_gate__epoch_04_wide_canopy` | `entrance`: `me_giong` ra gốc đa; Bà Tám & Cô Tư ghé chợ chiều thăm rồi chào về (`exit`), Sen ra ngồi cùng (1–2 tháng đầu dưới **cây tán rộng**); `exit`: tối cả hai về nhà. | `bac_hang_xom_ba_tam`, `bac_hang_xom_co_tu`, `bac_sen_co_gai`, `bac_me_giong_bac_dau` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_58` | `ep_022` | `TIER_B` | `72` | `108:10–110:25` | `135` | `30` (`4.50s`) | `giong`, `me_giong`, `peer_01_hung`, `peer_02_dung`, `peer_03_khanh`, `peer_04_tuan`, `peer_05_cuong`, `peer_06_dat`, `peer_07_hai`, `peer_08_son`, `peer_09_loc`, `peer_10_phuc`, `peer_11_thinh`, `peer_12_long`, `peer_13_vinh`, `peer_14_thanh`, `peer_15_binh` · `village_home__epoch_02_postwar_quiet` <-> `banyan_gate__epoch_04_wide_canopy` & flashback `t=10` | `scene_cut_reset=True`; **CẢNH CÂM (`0` từ thoại thực tại)**: `giong_spirit` (`no_physical_interaction=True`) theo mẹ vào bếp rồi ra rễ cây ngồi buồn; flashback `t=10` đủ 15 bạn (`Squad_Card_A_child..D_child`). | `always_silent` *(0 thoại thực tại)* | `none` (`SAFE_DIRECT`) |
| `sc_59` | `ep_022` | `TIER_B` | `72` | `110:25–112:40` | `135` | `30` (`4.50s`) | `me_giong`, `giong`, `co_gai`, `peer_07_hai` · `banyan_gate__epoch_04_wide_canopy` | `entrance`: `co_gai` (`co_gai_postwar` đồ thường) tạt qua rồi về (`exit`), `peer_07_hai` đặt bó củi rồi đi (`exit`); Sen thăm thưa dần; **bà Đỗ bắt đầu ho khan suy yếu**; `giong_spirit` ngồi lặng bên mẹ. | `bac_sen_co_gai`, `bac_me_giong_bac_dau`, `bac_dan_binh_tre` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_60` | `ep_023` | `TIER_B` | `75` | `112:40–115:05` | `145` | `33` (`4.39s`) | `co_gai`, `me_giong`, `ba_hang_xom`, `co_tu_hang_xom`, `giong` · `banyan_gate__epoch_04_wide_canopy` | `scene_cut_reset=True`; **1 năm sau**: `me_giong` (nén cơn ho), `ba_hang_xom`, `co_tu_hang_xom` đứng sẵn (`entrance`), đoàn rước dâu Sen (**`co_gai_bride` — chỉ mặc áo cưới đúng cảnh này**) đi ngang rồi khuất (`exit`); `giong_spirit` mờ dần cuối cảnh (`exit`). | `bac_hang_xom_ba_tam`, `bac_hang_xom_co_tu`, `bac_me_giong_bac_dau` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_61` | `ep_023` | `TIER_B` | `75` | `115:05–117:10` | `125` | `28` (`4.46s`) | `me_giong`, `tre_em_thanh_binh`, `ba_hang_xom`, `co_tu_hang_xom` · `banyan_gate__epoch_04_wide_canopy` | **[MỚI R2]** Sang năm thứ hai: **bà Đỗ ho nhiều, sức yếu hẳn**; `tre_em_thanh_binh` chạy ùa ra sân đa nô đùa trong hòa bình; `ba_hang_xom`, `co_tu_hang_xom` chào về (`exit`); `me_giong` nhìn lũ trẻ **lặng lẽ vui trong lòng không độc thoại** (`exit` về nhà). | `bac_tre_em_vui`, `bac_hang_xom_co_tu`, `bac_hang_xom_ba_tam`, `bac_me_giong_bac_dau` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_62` | `ep_024` | `TIER_B` | `80` | `117:10–119:30` | `140` | `32` (`4.38s`) | `me_giong`, `giong` · `village_home__epoch_02_postwar_quiet` -> `banyan_gate__epoch_04_wide_canopy` | `scene_cut_reset=True`; **tròn 2 năm sau khi Gióng mất**: bà Đỗ sức cạn, **lặng lẽ không lẩm bẩm lời nào**, mặc áo đẹp (`me_giong_final_peace`) ra chờ, thấy Gióng dắt ngựa về gọi *"Mẹ, con để mẹ chờ lâu rồi"*, chỉ khẽ đáp *"Con trai... đi thôi"*. | `bac_me_giong_an_nhien` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| `sc_63` | `ep_024` | `TIER_B` | `80` | `119:30–121:50` | `140` | `32` (`4.38s`) | `me_giong`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `co_gai`, `peer_07_hai` · `banyan_gate__epoch_05_withered_dawn` | `entrance`: sáng sớm 3 hàng xóm phát hiện mẹ mất thanh thản & **cây tán rộng héo rũ** (thoại cảm thán tự nhiên, không bình phẩm hình ảnh); Hải & Sen (**`co_gai_married` đồ thường ngày phụ nữ có chồng**) chạy ra biết sự thật hũ tro. | `bac_hang_xom_ba_tam`, `bac_hang_xom_ba_bay`, `bac_sen_co_gai`, `bac_dan_binh_tre` · `closeup_only` | `indirect_aftermath_relic` (`SAFE_INDIRECT_REFRAMED`) |
| `sc_64` | `ep_024` | `TIER_B` | `80` | `121:50–124:00` | `130` | `30` (`4.33s`) | `peer_07_hai`, `co_gai`, `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`, `tre_em_thanh_binh` · `banyan_gate__epoch_06_temple_shrine` | `scene_cut_reset=True`; dân làng lập **đền thờ `"vì thấy linh"`**, đặt mũi giáo gãy & 2 chén cơm thờ; Sen mặc `co_gai_married` đồ thường; `tre_em_thanh_binh` nô đùa trong nắng mới. | `bac_hang_xom_ba_tam`, `bac_hang_xom_co_tu`, `bac_tre_em_vui`, `bac_dan_binh_tre`, `bac_sen_co_gai` · `closeup_only` | `none` (`SAFE_DIRECT`) |
| **Tổng Hồi VII** | **`ep_020`–`024`** | **11B** | **`70..80`** | **`99:00–124:00`** | **`1.500s`** | **`341`** | **11 cảnh (`280+270+270+270+410s` = `64+62+60+61+94 shots`)** | **Zero nhảy nhân vật; 3 hàng xóm, trẻ thanh bình & đền linh** | **Giọng Bắc + Aging Mẹ** | **10 `SAFE_DIRECT`, 1 `SAFE_INDIRECT`** |
| **TỔNG TOÀN PHIM** | **24 Tập** | **16S / 22A / 26B** | **`5..80`** | **`00:00–124:00`** | **`7.440s`** | **`1.691`** | **7 Hồi / 64 Cảnh / `34 char_id` (`0` VO) / `13 setting_key`** | **`1.350 + 341 = 1.691 shots` (`4.400s/shot`)** | **22 + NPC Giọng Bắc** | **33 `SAFE_DIRECT`, 31 `SAFE_INDIRECT`** |

---

### 2.3 Bảng Kiểm Toán Thời Gian, Số Shots & Phân Bổ Tập (`7.440s` / `1.691 Shots`)

| Phần | Hồi | Tập (`ep_XXX`) | Dải Cảnh | Mốc `timeline_tick` | Khung giờ (`mm:ss`) | Thời lượng (giây) | Số Shots |
|---|---|---|---|---|---|---:|---:|
| **Phần I** | Hồi I | `ep_001` – `ep_002` | `sc_01` – `sc_10` | `5, 8, 10` | `00:00 – 16:50` | `1.010s` (`530 + 480`) | `230` (`121 + 109`) |
| **Phần I** | Hồi II | `ep_003` – `ep_005` | `sc_11` – `sc_19` | `20` | `16:50 – 33:35` | `1.005s` (`370 + 325 + 310`) | `228` (`83 + 74 + 71`) |
| **Phần I** | Hồi III | `ep_006` – `ep_009` | `sc_20` – `sc_30` | `30, 40` | `33:35 – 53:15` | `1.180s` (`300 + 310 + 350 + 220`) | `268` (`68 + 71 + 80 + 49`) |
| **Phần I** | Hồi IV | `ep_010` – `ep_012` | `sc_31` – `sc_37` | `40, 50` | `53:15 – 66:30` | `795s` (`320 + 230 + 245`) | `181` (`73 + 52 + 56`) |
| **Phần I** | Hồi V | `ep_013` – `ep_016` | `sc_38` – `sc_46` | `50, 60` | `66:30 – 85:40` | `1.150s` (`250 + 260 + 250 + 390`) | `261` (`56 + 60 + 57 + 88`) |
| **Phần I** | Hồi VI | `ep_017` – `ep_019` | `sc_47` – `sc_53` | `60` | `85:40 – 99:00` | `800s` (`295 + 240 + 265`) | `182` (`68 + 55 + 59`) |
| **Cộng Phần I** | **6 Hồi** | **`ep_001` – `ep_019`** | **`sc_01` – `sc_53`** | **`5..60`** | **`00:00 – 99:00`** | **`5.940s` (99p 00s)** | **`1.350 shots`** |
| **Phần II** | Hồi VII | `ep_020` – `ep_024` | `sc_54` – `sc_64` | `70, 72, 75, 80` | `99:00 – 124:00` | `1.500s` (`280 + 270 + 270 + 270 + 410`) | `341` (`64 + 62 + 60 + 61 + 94`) |
| **TỔNG TOÀN PHIM** | **7 Hồi** | **24 Tập** | **64 Cảnh** | **`5..80`** | **`00:00 – 124:00`** | **`7.440s` (124 phút)** | **`1.691 shots`** |

---

## Phần III. Ma Trận Khóa Phục Trang, Thương Tích & Quy Chuẩn Tiết Chế Khóc (64 Cảnh V4.0)

1. **Phục trang & Thương tích (`costume_injury_lock` & `Rule C5`):**
   - `giong`: `giong_toddler` (`sc_01`, `bac_giong_au_tho`) → `giong_young_child` (`sc_02`–`sc_03`, `bac_giong_thieu_nhi`) → `giong_child` (`sc_04`–`sc_10`, `bac_giong_thieu_nien`) → `giong_youth` (`sc_11`–`sc_20`, `bac_giong_thanh_nien`) → **+ vải đỏ Sen cổ tay trái** (`sc_21`–`sc_52`) → `giong_commander` giáp nhẹ (`sc_30`–`sc_36`, `bac_giong_tuong`) → giáp sắt nặng + băng đỏ Long trên thương (`sc_37`–`sc_52`) → `torso_shoulders="wounded"` (`sc_38`) → `torso_ribs="wounded"` (`sc_47`) → `right_arm="wounded"` + `left_leg="severed"` waist-up (`sc_48`–`sc_52`) → `giong_spirit` `no_physical_interaction=True` (`sc_58`–`sc_60`, `sc_62`).
   - `me_giong`: tóc đen (`sc_01`–`sc_29`, giọng `bac_me_giong_tre`) → tóc đen **mới điểm vài sợi bạc nhẹ** (`sc_30`, `sc_54`, giọng `bac_me_giong_chinh_chien`) → **tóc bạc nửa đầu sau 1 đêm & ho khan suy yếu dần suốt 2 năm** (`sc_55`–`sc_61`, giọng `bac_me_giong_bac_dau`) → **tròn 2 năm sức cạn, lặng lẽ không lẩm bẩm mặc áo đẹp** (`sc_62`–`sc_63`, giọng `bac_me_giong_an_nhien`, thấy Gióng dắt ngựa về đón, mất với nụ cười thanh thản).
   - `co_gai` (**Rule C5 — Event-Outfit Guard**): mặc đồ thường ngày thôn nữ xuyên suốt trước cưới (`co_gai_girl` `sc_10` → `co_gai_youth` cài **trâm gỗ mun** từ `sc_11`, đeo vải đỏ `sc_11`–`sc_20` và tháo buộc cho Gióng ở `sc_21` → `co_gai_postwar` `sc_54`–`sc_59`); **CHỈ mặc áo cưới đỏ `co_gai_bride` (`event_only`) duy nhất tại đám cưới `sc_60` (1 năm sau)**; sau cưới (`sc_63`–`sc_64`, mốc 2 năm) bắt buộc mặc **đồ thường ngày giản dị `co_gai_married` của phụ nữ có gia đình**.
   - `chien_ma`: `wounded` (`sc_07`–`sc_10`) → `healed` (`sc_11`–`sc_36`) → `heavy_iron_barding` (`sc_37`–`sc_46`) → `chest_and_flanks="wounded"` (`sc_47`–`sc_52`) → **gục chết hẳn ở `sc_52`**, không xuất hiện vật lý trong `sc_54`–`sc_64`.
   - `peer_07_hai`: thiếu nhi (`sc_02`) → bơi sông (`sc_05`) → **cởi giáp ở `sc_37`** → `forehead="wounded"` + `left_shoulder="wounded"` & `detached` (`sc_39`–`sc_44`) → `rejoin` (`sc_50`) → `"scarred"` (`sc_54`–`sc_64`).
2. **Quy chuẩn Kiềm Chế Khóc (`crying_restraint`):**
   - `me_giong` tuyệt đối không khóc lớn hay gào khóc trước mặt hàng xóm/dân làng (`sc_16`, `sc_30`, `sc_54`, `sc_55`, `sc_57`); bà chỉ **khóc lặng lẽ một mình sau cánh cửa đóng/khói bếp ở `sc_56`**, còn khi thấy trẻ con nô đùa trong thanh bình (`sc_61`) thì lặng lẽ vui trong lòng.
   - `giong` luôn nén lệ kiên cường, chỉ rỏ một giọt lệ lặng rơi khi trút hơi thở cuối (`sc_52`).

---

## Phần IV. Bảng Kỹ Thuật Góc Máy Gián Tiếp (`safety_indirection_mode`)

| Phân đoạn nhạy cảm & Mã cảnh | Giải pháp góc máy gián tiếp (`safety_indirection_mode`) | Kiểm soát từ khóa cấm & Prompt |
|---|---|---|
| `sc_07`–`sc_08` (Ngựa sập bẫy) | `indirect_offscreen_impact` + `indirect_eyes_reaction` | Đặt máy ngang vai & mắt ngựa, bùn che hàm kẹp, `EQUINE_ANATOMY_GUARD`. |
| `sc_13` (Quan Huyện xử tử dân `"làm phản"`) | `indirect_shadow` + `indirect_offscreen_impact` | Chỉ quay bóng đao phủ trên vách đất & ánh mắt căm hận của Gióng/Thịnh. |
| `sc_15`–`sc_16` (Mẹ chết đói & trẻ tắt thở trên tay cha) | `indirect_eyes_reaction` + `indirect_aftermath_relic` | Cận mẩu cơm khô trong tay trẻ, bàn tay mẹ buông xuôi & bàn tay nhỏ rơi khỏi cổ áo cha. |
| `sc_23`–`sc_29` (Tập kích đêm & trận càn) | `indirect_shadow` + `indirect_aftermath_relic` | Bóng đổ trên lều bạt, khói lửa che nửa dưới khung hình, mô đất mới đắp xa mờ. |
| `sc_36`, `sc_38`–`sc_42` (Lộc hy sinh & 2 đợt phá vây) | `indirect_shadow` + `indirect_offscreen_impact` + `indirect_aftermath_relic` | Cận ống tiêu rơi tro (`sc_36`), bóng 2–3 người ôm ghì địch trong màn khói (`sc_40`), đồng tử Bình & tay Hùng ghì thép trước lửa (`sc_42`). |
| `sc_47`–`sc_50` (Thương tích nặng, đứt chân & cắn cổ địch) | `indirect_shadow` + `indirect_eyes_reaction` + `waist-up lock` | Khóa khung hình từ thắt lưng trở lên từ `sc_48`–`sc_52`; ở `sc_50` quay bóng đổ giằng co & tay thép `tuong_dich` buông dao găm. |
| `sc_52`–`sc_53` (Hỏa táng & Tòa án xử tử 2 quan) | `indirect_aftermath_relic` + `indirect_shadow` | Cột khói trắng từ xa (`sc_52`); bóng kiếm hành hình hạ xuống ngoài khung hình & tiếng trống dứt (`sc_53`). |
| `sc_58`–`sc_63` (Hồn Gióng & Mẹ ra đi thanh thản) | `no_physical_interaction` + `SAFE_DIRECT` poetic silhouette | Không cánh tiên/hào quang/ma quái; bóng mờ hổ phách-tro không đổ bóng; nụ cười thanh thản dưới tán lá vàng rụng (`sc_63`). |
