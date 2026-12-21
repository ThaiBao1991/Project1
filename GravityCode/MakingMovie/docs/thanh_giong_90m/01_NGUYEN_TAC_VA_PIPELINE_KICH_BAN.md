# 01. Nguyên Tắc Làm Phim AI Dài Tập (124 Phút — Bản V4.0 Không Người Dẫn Chuyện) & Pipeline Kịch Bản V5.3

> **Phạm vi tài liệu:** Thiết lập chuẩn mực sản xuất điện ảnh `24fps` (`1080p24`) và lưu trình kịch bản tái sử dụng cho dự án phim cổ trang Việt Nam *Thánh Gióng (124 Phút — Bản V4.0 Không Người Dẫn Chuyện)* (`7.440 giây` | `2 Phần` | `7 Hồi` | `24 Tập` | `64 Cảnh` | `1.691 shots` | `16 TIER_S / 22 TIER_A / 26 TIER_B` | `34 thực thể char_id` | `13 setting_key`) trên nền **MakingMovie Studio V5.3** (`v4.0_124m_zero_narrator_master`).

---

## Phần I. Bộ 10 Nguyên Tắc Cốt Lõi Làm Phim AI Dài (`124 Phút` — `7.440 Giây`, `zero_narrator_mode=True`)

Sản xuất một bộ phim dài **124 phút (`7.440 giây`, `1.691 shots` qua `24 tập` / `64 cảnh`)** bằng pipeline 2 giai đoạn Google Flow Direct Studio (`Nano Banana 2.1 Create Image` → `Veo 3.1 Frames to Video`) kết hợp chuỗi TTS tiếng Việt miền Bắc (`VieNeu-TTS` + `Piper/Sherpa-ONNX` + `edge-tts`) và âm thanh dân gian 4 lớp đòi hỏi kỷ luật kiến trúc nghiêm ngặt để triệt tiêu 6 rủi ro chí mạng: **(1) lạm dụng giọng thuyết minh phá vỡ tính điện ảnh**, **(2) đứt gãy hành động nhân quả hoặc lật trục 180 độ giữa các shot**, **(3) trôi tạo hình/nhảy nhân vật giữa các cảnh liền kề**, **(4) sai lệch giọng nói và tuổi tác từ ấu thơ đến hậu chiến**, **(5) đốt cạn credit do retake**, và **(6) bị bộ lọc an toàn (`W_POLICY_REFUSAL`) chặn ở các phân đoạn chiến trận khốc liệt**.

Dưới đây là **10 nguyên tắc kỹ thuật bắt buộc** xuyên suốt dự án V4.0 trên MakingMovie Studio V5.3:

### Nguyên tắc 1: Kịch Bản Tổng Đi Trước & Triệt Tiêu 100% Giọng Dẫn Chuyện Off-Screen (`zero_narrator_mode=True`)
- Tuyệt đối không tạo ảnh hàng loạt hay gửi job sinh video khi kịch bản toàn phim (**24 tập / 64 cảnh**) chưa qua bước **Người dùng đọc → duyệt → chỉnh sửa → khóa tổng (`Master Script Lock`)**.
- **Chế độ Không Người Dẫn Chuyện (`zero_narrator_mode=True`):** MakingMovie Studio V5.3 nghiêm cấm sử dụng nhân vật dẫn chuyện hay giọng thuyết minh ngoài khung hình (`0` lượt dẫn chuyện trên toàn bộ 64 cảnh, chỉ còn đúng **`34 thực thể char_id`** trong thế giới phim). Mọi thông tin chuyển thời gian, khắc họa bối cảnh hay chiều sâu tâm lý phải được truyền tải **100% qua hành động thị giác (`Hành động & Diễn biến`, `Silent Acting Beats`) và lời giao tiếp tự nhiên, chắt lọc giữa các nhân vật**.

### Nguyên tắc 2: Tách Rạch Ròi "Văn Bản/Âm Thanh Khốc Liệt" Khỏi "Prompt Hình Ảnh/Video Gián Tiếp" & Động Lực Dân Thường Hiện Thực
- Sắc thái bi tráng, tàn khốc của câu chuyện được giữ trọn vẹn trong **văn bản kịch bản tiếng Việt, lời thoại diễn viên, track thoại (`voice_only`), nhạc nền dân gian (`bgm`), tiếng động thực địa (`sfx`) và phụ đề (`.srt`/`.ass`)**.
- Ngược lại, prompt đưa vào mô hình tạo ảnh/video (`image_prompt_en`, `video_prompt_en`, `action_delta_en`) cho các phân đoạn bạo lực nặng (xử tử dân `"làm phản"` ở `sc_13`, mẹ chết đói & trẻ tắt thở `sc_15`–`sc_16`, 2 đợt phá vây `sc_38`–`sc_42`, Gióng gãy tay/đứt chân/cắn cổ địch `sc_48`–`sc_50`, xử tử hai viên quan tham tại đại điện `sc_53`) **bắt buộc dùng ngôn ngữ điện ảnh gián tiếp (`safety_indirection_mode`)**: bóng đổ trên vách đất/nền tro, góc máy qua vai, cận đồng tử phản chiếu ánh lửa, di vật hậu chiến, khói bụi che khuất.
- **Quy chuẩn Động Lực Chiến Đấu Hiện Thực:** Toàn bộ lực lượng chiến đấu và tiếp tế đều là **dân chúng thường dân Phù Đổng và các làng lân cận** (đàn ông, phụ nữ, người già, thanh thiếu niên mỗi người một việc), chiến đấu vì **căm hận sự tàn sát**, **trả thù cho người thân/đồng đội** và **bảo vệ sự yên bình đời thường** (bữa cơm khoai nóng, cánh đồng lúa quê hương, tiếng cười trẻ thơ dưới gốc đa).

### Nguyên tắc 3: Chuẩn Điện Ảnh `24fps` (`1080p24`), Nhịp Shot `3.5s – 4.90s` & Cầu Nối Nhân Quả `Start+End Frame`
- Xuất bản ở tốc độ khung hình gốc của Veo 3.1 (**`24/1 fps` — `720p24` / `1080p24`**), giữ giới hạn an toàn `FLOW_5S_SAFE_MAX_SEC = 4.90s` (`<= 117 frames`) để triệt tiêu hoàn toàn hiện tượng giật khung 6 Hz và đóng băng khung đuôi (`tpad`). Trung bình toàn phim đạt chính xác **`4.400s/shot`** (**`1.691 shots` cho `7.440s`**).
- **Pipeline 2 Giai Đoạn & Cầu Nối Nhân Quả `Start+End Frame` (`Trigger -> Bridge -> Action`):**
  - **Stage 1 (`Nano Banana 2.1` `Create Image`, `0 credits`):** Tắt `Tác nhân Flow` (`spark_off`), khóa mặt bằng 180 độ (`SceneFloorplan`), sinh ảnh nền `SceneSubZone` trống và 4–5 góc máy chân đế cố định (`Tripod Master Camera Setups`).
  - **Stage 2 (`Veo 3.1` `Frames to Video` `Bắt đầu` + `Kết thúc`):** Khóa chặt cả khung đầu lẫn khung cuối cho mọi chuyển động nhân quả liên tiếp, thu hồi đạo cụ một chiều (`retired_props_at`). Điển hình tại **`sc_03`**: bà Đỗ đứng đợi bên khung cửa gỗ (`Trigger`) → Gióng nhỏ chạy vào sân đặt gọn bó cành củi khô bên hiên (`Bridge 1`, thu hồi bó củi khỏi tay) → bước tới **chum nước mưa ngoài sân** múc **gáo dừa** dội rửa sạch đôi bàn tay lấm bùn (`Bridge 2`) → bước qua ngưỡng cửa gỗ vào bếp ngồi xuống ghế tre, bốc **1 củ khoai nóng trên mẹt 3 củ** (trên mẹt còn lại đúng 2 củ cố định) và đẩy bát cơm trắng nhường mẹ (`Action`).

### Nguyên tắc 4: Thống Nhất Nhân Vật Trong Cảnh (`Scene-Cast Unity`), Đồng Bộ Quân Số & Lưu Trạng Thái (`lưu cảnh, lưu giọng, lưu tuổi`)
- **Không nhảy cảnh / biến mất vô lý (`Rule C1 & C2 — no_silent_cast_teleport`):** Mọi nhân vật có lượt thoại (`DialogueTurn`) hoặc hành động chủ động trong một cảnh bắt buộc phải có mặt tường minh trong danh sách `char_id` của cả `04_` lẫn `05_` (tuyệt đối không viết tắt `"đủ 15 bạn"` hay `peer_01..15`, và tuyệt đối không có thực thể dẫn chuyện). Giữa hai cảnh liên tiếp cùng không gian/mạch thời gian (như `sc_54 -> sc_64` của Hồi VII hay cụm `village_home <-> banyan_gate`), mọi nhân vật rời đi phải có `exit_cue` và mọi nhân vật mới bước vào phải có `entrance_cue` rõ ràng.
- **Đồng bộ quân số chiến trường (`Rule C4 — battlefield_squad_sync`):** Xuyên suốt chuỗi chiến trận núi Sóc và 2 đợt phá vây (`sc_36`–`sc_53`), hệ thống khóa chặt `alive_roster`, `fallen_roster` và `detached_roster` (`peer_07_hai` tách vòng bơi sông từ `sc_39`–`sc_44` rồi hợp quân lại ở `sc_50`). Nhân vật đã hy sinh tuyệt đối không xuất hiện lại ở bất kỳ cảnh tuyến tính nào sau đó.
- **Lưu Trạng Thái Liên Tục (`StoryMemory`):** Mỗi cảnh tuyến tính (ngoài hồi tưởng) ghi snapshot vào `scene_states` (`ep_XXX::scene_id`), `wardrobe_states`, `voice_states` / `voice_history` và `age_snapshots` (khóa số nguyên `timeline_tick`).

### Nguyên tắc 5: Kỷ Luật Passport Không Chữ UI, 3-Slot/2-Frame Continuity & `34 Thực Thể` Trên `13 setting_key`
- Mọi thẻ nhân vật trong `WardrobeAssetLibrary` (`<= 50 MB` LRU) được kết xuất **100% không chứa chữ nhãn UI** (metadata lưu ở file `.json` sidecar) để ngăn mô hình Veo in nhầm chữ lên tường vách nhà tranh; `LocationEpochLibrary` (`<= 30 MB` LRU, `.webp`) quản lý Sub-Zone cho đủ **`13 setting_key`** (gồm bối cảnh thứ 13 mới **`rice_paddy_field`** — cánh đồng lúa cổ Phù Đổng ở `sc_02`).
- Dàn **34 định danh thực thể (`char_id`)** (trong đó **15 bạn đồng trang lứa** phát triển nhất quán từ thiếu nhi 7–8 tuổi `Squad_Card_A_young_child..D_young_child` ở `sc_02`, thiếu niên 14 tuổi `Squad_Card_A_child..D_child` ở `sc_04`–`sc_09` đến thanh niên chiến trận `Squad_Card_A..D` ở `sc_22`–`sc_42`) được khóa bằng **hình học khuôn mặt khác biệt (`anti-clone facial geometry`)**.

### Nguyên tắc 6: Chuẩn Giọng Miền Bắc, 5 Mốc Giọng Gióng, 4 Mốc Giọng Mẹ Gióng, `VieNeu-TTS` + `Piper/Sherpa-ONNX` & Âm Thanh Dân Gian 4 Lớp
- Bối cảnh Phù Đổng (Gia Lâm, Hà Nội) chuẩn hóa **100% tiếng Việt giọng miền Bắc (`VoiceRegion.BAC`)**, giữ nguyên `len(REGIONAL_VOICE_CATALOG) == 22` và mở rộng `CHARACTER_NPC_VOICE_CATALOG`:
  - **5 mốc giọng trưởng thành của Gióng (`giong`):** `bac_giong_au_tho` (`tick=5`, ~3–4t ở `sc_01`) → `bac_giong_thieu_nhi` (`tick=8`, ~7–8t ở `sc_02`–`sc_03`) → `bac_giong_thieu_nien` (`tick=10`, ~14t ở `sc_04`–`sc_10`) → `bac_giong_thanh_nien` (`tick=20..30`, ~17t ở `sc_11`–`sc_29`) → `bac_giong_tuong` (`tick=40..60`, ~19t chỉ huy ở `sc_30`–`sc_52`; `giong_spirit` `tick=72..80` im lặng).
  - **4 mốc giọng theo tuổi của Mẹ Gióng (`me_giong`):** `bac_me_giong_tre` (`tick 0..39`) → `bac_me_giong_chinh_chien` (`tick 40..71`) → `bac_me_giong_bac_dau` (`tick 72..79` sau đêm tóc bạc nửa đầu `sc_55`) → `bac_me_giong_an_nhien` (`tick 80+` thanh thản cuối đời `sc_62`).
  - **Giọng Sen (`co_gai` → `bac_sen_co_gai`)** trong trẻo, dễ thương, chân chất Bắc Bộ cùng hệ giọng NPC phân hóa rõ theo lứa tuổi.
- **Chuỗi TTS & Âm Thanh Dân Gian 4 Lớp V5.3:** Kết hợp `VieNeu-TTS` (`vieneu_onnx`) + `Piper/Sherpa-ONNX` + `edge-tts` + DSP NumPy (không `scipy`, không tải model `>300 MB`), hòa trộn trên **4 lớp âm thanh tách biệt**: (1) `voice_only` đa nhân vật, (2) `bgm` ngũ cung dân gian Đông Sơn – Bắc Bộ (đàn bầu, sáo trúc, nhị, trống đồng), (3) `sfx` tiếng động nhân quả thực địa (`rain_thatch`, `ladle_water_pour`, `rice_paddy_breeze`, `hearth_fire_soft`, `bamboo_wind`, `war_drum`), và (4) `raw_flow_audio` / bản `mix` chuẩn hóa âm lượng.

### Nguyên tắc 7: Quản Trị Thời Gian Tuyến Tính (`timeline_tick`), Hồi Tưởng An Toàn (`Flashback Write-Guard`) & Khóa Phục Trang – Thương Tích (`Rule C5`)
- Trục `timeline_tick` tăng đơn điệu qua 12 mốc: `5` (`sc_01`) → `8` (`sc_02`–`sc_03`) → `10` (`sc_04`–`sc_10`) → `20` (`sc_11`–`sc_19`) → `30` (`sc_20`–`sc_29`) → `40` (`sc_30`–`sc_36`) → `50` (`sc_37`–`sc_43`) → `60` (`sc_44`–`sc_53`) → `70` (`sc_54`) → `72` (`sc_55`–`sc_59`) → `75` (`sc_60`–`sc_61`) → `80` (`sc_62`–`sc_64`).
- Mọi phân đoạn hồi tưởng (`sc_52` lúc Gióng hấp hối nhớ 15 bạn `t=10` & mẹ `t=40`; `sc_58` hồn Gióng nhớ bữa khoai bên mẹ & đêm đóm đóm `t=10`) gắn `is_flashback=True` + `flashback_target_tick` để không ghi đè trạng thái tuyến tính trong `StoryMemory`.
- Khóa bất biến phục trang và thương tích trên đủ **64/64 cảnh** (`Rule C5 — wardrobe_continuity_and_event_guard`): áo cưới `co_gai_bride` của Sen **chỉ mặc duy nhất tại đám cưới `sc_60`**, sau đám cưới tự động trả về đồ thường ngày phụ nữ có chồng `co_gai_married` ở `sc_63`–`sc_64`; Sen cài trâm gỗ mun từ `sc_11` và tháo dải vải đỏ buộc cổ tay trái Gióng tại `sc_21`; 14 bạn cởi sạch giáp sắt ở `sc_37`; Hải giữ vết thương trán/vai từ `sc_39`–`sc_53` rồi thành sẹo ở `sc_54`–`sc_64`; tóc Mẹ Gióng điểm vài sợi bạc ở `sc_30`/`sc_54`, **bạc nửa đầu** sau một đêm ở `sc_55`, ho khan suy yếu dần suốt 2 năm (`sc_59`–`sc_61`) rồi mặc áo đẹp ở `sc_62`–`sc_63`; Gióng gãy tay phải & đứt chân trái ở `sc_48` (waist-up lock).

### Nguyên tắc 8: Phân Biệt Thực Thể Người, Ngựa Chiến (`equine_mount`) & Linh Thể (`spirit`)
- Ngựa Chiến (`chien_ma`, `entity_type="equine_mount"`) dùng `EQUINE_ANATOMY_GUARD`, kết thúc tuyến vật lý khi gục chết hẳn bên Gióng tại **`sc_52` (`t=60`)**, tuyệt đối không xuất hiện vật lý trong Hồi VII (`sc_54`–`sc_64`).
- Hồn Gióng (`giong_spirit`, `entity_type="spirit"`, `speaking=False`, **`no_physical_interaction=True`** ở `t=72..80` tại `sc_58`–`sc_60` và thị kiến `sc_62`): hình hài mờ nhạt sắc hổ phách-tro không cánh tiên/không hào quang, **không đổ bóng**, **không chạm hay làm lay chuyển vật thể**, và **người sống không nhìn thấy**.

### Nguyên tắc 9: Tách Cận Cảnh Nói / Cắt Phản Ứng Nghe Im Lặng (`closeup_only` + `listener_reaction`) & Kiềm Chế Khóc
- Mặc định `DialoguePromptMode.CLOSEUP_ONLY` kết hợp `blocking_mode="listener_reaction"` (ép prompt âm thanh môi trường tĩnh, môi khép tự nhiên ở các shot cận người nghe để Veo 3.1 không tự sinh khẩu hình nói nhầm).
- **Quy tắc "Show, Don't Tell" (`anti_self_narration`) & Tiết Chế Khóc (`crying_restraint`):**
  - Không có giọng dẫn chuyện và nhân vật cũng tuyệt đối không tự thuyết minh hành động sắp làm hay bình phẩm hộ máy quay (`sc_56` mẹ thì thầm ngắn gọn rồi lặng lẽ rửa bát đi ra gốc đa; `sc_61` nhìn trẻ em nô đùa cười hiền không độc thoại; `sc_62` bà Đỗ sức cạn hoàn toàn im lặng mặc áo đẹp ra chờ; `sc_63` hàng xóm chỉ thốt câu cảm thán chân thực).
  - **`me_giong` (Bà Đỗ)** không bao giờ khóc lớn trước mặt xóm làng (`sc_16`, `sc_30`, `sc_54`, `sc_55`, `sc_57`), chỉ **khóc thầm lặng một mình sau cánh cửa đóng và làn khói bếp** (`sc_56`). **`giong`** luôn cắn chặt hàm nén lệ (`sc_16`, `sc_17`, `sc_43`, `sc_52`), chỉ rỏ một giọt lệ kìm nén lúc trút hơi thở cuối.

### Nguyên tắc 10: Điều Phối Multi-Account Flow & Sửa Lỗi Phẫu Thuật (`repair_shot`)
- Phim **124 phút (`1.691 shots`, retake `1.25x–1.35x` = `2.114–2.283` lượt gọi)** tiêu tốn `~10.569 – 11.415 credits` (Ultra) hoặc `~15.853 – 22.829 credits` (Balanced). Sử dụng `repair_shot()` sửa điểm kết hợp kiểm định chuyển shot 3 nhánh `check_shot_transition_continuity` (`seamless_chain`, `return_to_setup`, `angle_cut`) và giữ `normalized_shots/` dưới `1.5 GiB` LRU.

---

## Phần II. Lưu Trình (Pipeline) Làm Kịch Bản V5.3 Tái Sử Dụng Cho Phim Dài Không Dẫn Chuyện

```text
+-----------------------------------------------------------------------------+
| GIAI ĐOẠN 1: ĐỀ CƯƠNG & ĐỊNH LƯỢNG THỜI LƯỢNG V4.0 (Pass 1 Beat Sheet)      |
|   init-project (--voice-region bac --resolution 1080p24, zero_narrator=True)|
|   plan-episode --pass 1 --target-runtime 7440                               |
+--------------------------------------+--------------------------------------+
                                       v
+-----------------------------------------------------------------------------+
| GIAI ĐOẠN 2: PHÂN CẢNH HÌNH ẢNH THUẦN KHIẾT, ĐA THOẠI & SỔ BỘ (Pass 2–3)   |
|   0 lời dẫn chuyện; chuỗi nhân quả Trigger->Bridge->Action, SceneFloorplan, |
|   DialogueTurn, SceneCastPresence, battlefield_roster, InjuryRecord         |
+--------------------------------------+--------------------------------------+
                                       v
+-----------------------------------------------------------------------------+
| GIAI ĐOẠN 3: CỔNG DUYỆT & KIỂM ĐỊNH TOÀN CỤC (Continuity C1–C5 + Safety)   |
|   --validate-continuity --strict-continuity (0 dẫn chuyện, 0 nhảy cảnh,     |
|   khóa áo cưới sự kiện Rule C5) + safety_indirection_mode                   |
+--------------------------------------+--------------------------------------+
                                       v
+-----------------------------------------------------------------------------+
| GIAI ĐOẠN 4: KHÓA KỊCH BẢN TỔNG, LẬP SHOT (Pass 4) & STAGE 1 KEYFRAMES     |
|   plan-episode --pass 4 -> Nano Banana 2.1 Sub-Zone & Tripod Master Setups  |
|   Ghi nhận StoryMemory: lưu cảnh, lưu phục trang, lưu giọng, lưu tuổi       |
+--------------------------------------+--------------------------------------+
                                       v
+-----------------------------------------------------------------------------+
| GIAI ĐOẠN 5–6: ÂM THANH DÂN GIAN 4 LỚP, STAGE 2 VEO 24FPS & STITCH 124 PHÚT |
|   VieNeu-TTS + Piper/Sherpa-ONNX -> Veo 3.1 Start+End Frame -> repair-shot  |
|   stitch-marathon -> ThanhGiong_124m_Master.mp4 (1080p24) + FFprobe QA      |
+-----------------------------------------------------------------------------+
```

### Biểu Mẫu Checkpoint Kiểm Định Phim Dài Chuẩn (`script_review_checkpoint.yaml`)

```yaml
project_slug: "thanh_giong_90m"
title: "Thanh Giong (124 Phut - Ban V4.0 Khong Nguoi Dan Chuyen)"
genre_id: "historical_vn_ancient"
script_version: "v4.0_124m_zero_narrator_master"
resolution_profile: "1080p24"
zero_narrator_mode: true

structure_check:
  target_total_runtime_sec: 7440         # 124 phut = 7440s (Phan I: 5940s + Phan II: 1500s)
  actual_planned_runtime_sec: 7440
  acts_count: 7
  episodes_count: 24
  scenes_count: 64
  total_shots: 1691
  tier_distribution: { TIER_S: 16, TIER_A: 22, TIER_B: 26 }

cast_and_continuity_check:
  total_entities: 34                     # 0 off-screen voiceover entities
  total_settings: 13                     # Added rice_paddy_field (sc_02)
  voice_region_baseline: "bac"
  tts_engine_chain: ["vieneu_onnx", "piper_sherpa_onnx", "edge_tts"]
  folk_audio_layers: ["voice_only", "bgm_pentatonic_folk", "sfx_causal_foley", "raw_flow_ambient_mix"]
  giong_progressive_voices:
    - "bac_giong_au_tho"        # tick 5 (~3-4t, sc_01)
    - "bac_giong_thieu_nhi"     # tick 8 (~7-8t, sc_02..sc_03)
    - "bac_giong_thieu_nien"    # tick 10 (~14t, sc_04..sc_10)
    - "bac_giong_thanh_nien"    # tick 20..30 (~17t, sc_11..sc_29)
    - "bac_giong_tuong"         # tick 40..60 (~19t, sc_30..sc_52)
  sen_cute_rustic_voice: "bac_sen_co_gai"
  me_giong_progressive_aging_voices:
    - "bac_me_giong_tre"          # tick 0..39
    - "bac_me_giong_chinh_chien"  # tick 40..71
    - "bac_me_giong_bac_dau"      # tick 72..79
    - "bac_me_giong_an_nhien"     # tick 80+
  scene_cast_unity_verified: true
  battlefield_roster_sync_verified: true
  story_memory_persistence: ["scene_states", "wardrobe_states", "voice_states", "age_snapshots"]
```
