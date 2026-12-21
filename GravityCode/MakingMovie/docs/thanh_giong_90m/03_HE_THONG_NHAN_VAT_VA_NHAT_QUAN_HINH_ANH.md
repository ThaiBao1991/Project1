# 03. Hệ Thống Nhân Vật (34 `char_id`), Chuẩn Giọng Miền Bắc & Nhất Quán Hình Ảnh — Phim *Thánh Gióng (124 Phút — V4.0)*

Tài liệu này quy chuẩn toàn bộ **34 định danh nhân vật/thực thể (`char_id` — loại bỏ 100% người dẫn chuyện off-screen theo `zero_narrator_mode=True`)**, **13 bối cảnh (`setting_key`, bổ sung cánh đồng lúa cổ `rice_paddy_field`)**, chuẩn giọng **miền Bắc (Phù Đổng, Gia Lâm, Hà Nội)** trên chuỗi `VieNeu-TTS` + `Piper/Sherpa-ONNX` + `edge-tts`, và chiến lược khóa nhận diện hình ảnh – giọng nói – tuổi tác – phục trang/thương tích liên tục cho dự án phim cổ trang Việt Nam *Thánh Gióng (124 Phút — Bản V4.0 Không Người Dẫn Chuyện)* (`v4.0_124m_zero_narrator_master`: `7.440s` | `24 tập` | `64 cảnh` | `1.691 shots` | `1080p24` | `project_slug="thanh_giong_90m"` | master xuất bản `ThanhGiong_124m_Master.mp4`) trên nền tảng **MakingMovie Studio V5.3**.

---

## 1. Quy Ước Kỹ Thuật, Chuẩn Giọng Miền Bắc & Hợp Đồng Schema MakingMovie Studio V5.3

1. **Khóa nhận diện bất biến (`IDENTITY_ANCHOR_KEYS` — 5 keys trong `models.py`):** `age_gender`, `face`, `eyes_brows`, `hair_ornament`, `permanent_marks` (kết xuất Passport `WardrobeAssetLibrary <= 50 MB` **100% không chứa chữ nhãn UI**, metadata lưu ở `.json` sidecar).
2. **Khóa ngoại hình đầy đủ (`VISUAL_DNA_KEYS` — 7 keys):** 4 khóa đầu + `costume_layers`, `weapon_artifact`, `aura_color` (chân dung dân thường không cầm sẵn củi hay công cụ lao động cố định để tránh đạo cụ tự lặp lại trong nhà).
3. **Chế độ Không Dẫn Chuyện (`zero_narrator_mode=True`) & Hệ Giọng Miền Bắc (`VoiceRegion.BAC`):**
   - Toàn phim không dùng bất kỳ thực thể dẫn chuyện nào (`34 char_id` đều là thực thể hiện diện trong thế giới truyện phim).
   - Bộ `REGIONAL_VOICE_CATALOG` giữ nguyên chính xác **`22` preset ID chuẩn** để bảo toàn tương thích ngược. Toàn bộ **34 `char_id`** gắn với bộ preset mở rộng **`CHARACTER_NPC_VOICE_CATALOG`** (**5 mốc giọng trưởng thành của Gióng** từ ấu thơ 3–4 tuổi tới thủ lĩnh chiến trường, **4 mốc giọng Mẹ Gióng** biến đổi theo tuổi, giọng Sen dễ thương chân chất `bac_sen_co_gai`, cùng hệ giọng NPC phân hóa lứa tuổi) qua `VieNeu-TTS` + `Piper/Sherpa-ONNX` + pure-NumPy Hann WSOLA và lọc ấm `spectral-tilt` (không `scipy`, không auto-download `> 300 MB`).
   - Trạng thái cảnh (`scene_states`), phục trang thường ngày (`wardrobe_states`), giọng nói (`voice_states`, `voice_history`) và tuổi tác (`age_stages`, `age_snapshots`) được ghi nhận đồng bộ vào `StoryMemory` (`lưu cảnh, lưu phục trang, lưu giọng, lưu tuổi`) tại từng mốc `timeline_tick` (`5 -> 8 -> 10 -> 20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 72 -> 75 -> 80`).
4. **Trạng thái thương tích (`InjuryRecord` & `INJURY_CONDITIONS`):** `"intact"`, `"wounded"`, `"scarred"`, `"severed"`, `"prosthetic"`, `"healed"`. Mọi phân đoạn hồi tưởng (`sc_52`, `sc_58`) dùng `is_flashback=True` + `flashback_target_tick` để khôi phục ngoại hình nguyên vẹn quá khứ mà không ghi đè `StoryMemory`.
5. **Quy ước 4 trụ cột thực thể đặc biệt:**
   - **Thánh Gióng (`giong`)**: 1 `char_id` duy nhất xuyên suốt 5 giai đoạn sống (`giong_toddler` `t=5` ~3–4t → `giong_young_child` `t=8` ~7–8t → `giong_child` `t=10` ~14t → `giong_youth` `t=20–30` ~17t → `giong_commander` `t=40–60` ~19t) và 1 giai đoạn linh thể **`giong_spirit`** (`t=72–80`, `entity_type="spirit"`, `speaking=False`, **`no_physical_interaction=True`**).
   - **Ngựa Chiến (`chien_ma`)**: `entity_type="equine_mount"`, dùng `EQUINE_ANATOMY_GUARD`, `speaking=False`, kết thúc tuyến vật lý khi gục chết hẳn bên Gióng ở **`sc_52` (`t=60`)**, tuyệt đối không xuất hiện vật lý trong Hồi VII (`sc_54`–`sc_64`).
   - **Hải (`peer_07_hai`)**: Xuất hiện từ thuở chạy đồng 7–8 tuổi (`sc_02`), bơi sông Đuống giỏi nhất (`sc_05`), mang 2 vết thương/sẹo cố định `forehead` + `left_shoulder` từ Phá vây #1B (`sc_39`) tới `sc_64`, tách vòng (`detached`) bơi sông gọi viện binh (`sc_39`–`sc_44`), hợp quân (`rejoin`) ở `sc_50`, nhận di ngôn hỏa táng & giấu mẹ (`sc_52`), làm chứng xử tội hai quan tham (`sc_53`), báo tin thắng trận với chuyện `"ngựa lửa về trời"` & đêm lén chôn tro dưới gốc đa (`sc_54`).
   - **Lực lượng dân thường (`toàn bộ đều là dân chúng`):** Toàn thể đội chiến đấu và hỗ trợ hậu phương đều là **bà con dân chúng Phù Đổng và các làng lân cận** (thanh thiếu niên, phụ nữ, người già, các người cha mất vợ con cùng góp sức), không gọi là quân đội tách biệt và tuyệt đối không dùng cụm từ gò bó đơn tuyến nam giới.

---

## 2. Bảng Tổng Hợp 34 Nhân Vật & Thực Thể Chuẩn (`char_id` Master Roster — `0` Người Dẫn Chuyện)

| STT | `char_id` | Tên nhân vật | Tuyến / Mốc `timeline_tick` | `voice_role` | `voice_profile_id` (Miền Bắc chuẩn) | WSOLA (`pitch` / `rate`) | `accent_color_hex` | `seed` |
|---:|---|---|---|---|---|---|---|---|
| 1 | `giong` | Thánh Gióng (`toddler` `t=5` / `young_child` `t=8` / `child` `t=10` / `youth` `t=20-30` / `commander` `t=40-60` / `spirit` `t=72-80`) | Chính (`t=5..80`) | `MaleLead` | **5 mốc sống:** `bac_giong_au_tho` (`t=5`) → `bac_giong_thieu_nhi` (`t=8`) → `bac_giong_thieu_nien` (`t=10`) → `bac_giong_thanh_nien` (`t=20-30`) → `bac_giong_tuong` (`t=40-60`) → `None` (`giong_spirit`) | `+2.8st/0.96x` → `+1.8st/1.03x` → `-0.3st/1.00x` → `0.0st/1.00x` → `-1.2st/0.96x` → silent | `#d97706` | `2001` |
| 2 | `me_giong` | Mẹ Gióng (Bà Đỗ) | Trụ cột (`t=5..80`: điểm sương `t=40,70` → **bạc nửa đầu** `t=72..80`) | `Elder` | **4 mốc tiến triển:** `bac_me_giong_tre` (`0..39`) → `bac_me_giong_chinh_chien` (`40..71`) → `bac_me_giong_bac_dau` (`72..79`) → `bac_me_giong_an_nhien` (`80+`) | `0.0st/0.99x` → `-0.4st/0.95x` → `-0.8st/0.92x` → `-1.2st/0.89x` | `#f59e0b` | `2002` |
| 3 | `co_gai` | Sen | Cô gái Phù Đổng (`t=10..80`, `sc_10`–`sc_64`) | `FemaleLead` | **`bac_sen_co_gai`** *(dễ thương, chân chất, ấm trong)* | `+0.6 st` / `1.04x` | `#fbbf24` | `2003` |
| 4 | `chien_ma` | Ngựa Chiến (`equine_mount`) | Chiến mã (`t=10..60`, gục chết hẳn ở `sc_52`) | `None` (`sfx_only`) | `None` | `N/A` | `#9a3412` | `2004` |
| 5 | `peer_01_hung` | Hùng | Bạn thân / Phó mũi (`t=8, 10, 20-50`, hy sinh `sc_42`) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `-1.5 st` / `0.97x` | `#ef4444` | `3001` |
| 6 | `peer_02_dung` | Dũng | Bạn thân / Nỏ tre (`t=8, 10, 30-50`, hy sinh `sc_38`) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `+1.2 st` / `1.06x` | `#10b981` | `3002` |
| 7 | `peer_03_khanh` | Khánh | Bạn thân / Khiên gỗ (`t=8, 10, 20-50`, hy sinh `sc_38`) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `-0.8 st` / `0.98x` | `#b45309` | `3003` |
| 8 | `peer_04_tuan` | Tuấn | Bạn thân / Đánh đêm (`t=10, 20-50`, hy sinh `sc_42`) | `MaleLead` | `bac_dan_binh_tre` | `+0.6 st` / `1.02x` | `#3b82f6` | `3004` |
| 9 | `peer_05_cuong` | Cường | Bạn thân / Chùy sắt (`t=8, 10, 20-50`, hy sinh `sc_38`) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `-2.2 st` / `0.94x` | `#7c2d12` | `3005` |
| 10 | `peer_06_dat` | Đạt | Bạn thân / Câu liêm (`t=10, 30-50`, hy sinh `sc_39`) | `MaleLead` | `bac_dan_binh_tre` | `-0.4 st` / `1.03x` | `#eab308` | `3006` |
| 11 | `peer_07_hai` | **Hải (Bơi sông & Báo tin)** | Sông nước, tách vòng (`sc_39-44`), báo tin & chôn tro (`t=8..80`, **SỐNG SÓT**) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `+0.4 st` / `0.97x` (`t=60+` khàn `-0.3st/0.93x`) | `#06b6d4` | `3007` |
| 12 | `peer_08_son` | Sơn | Bạn thân / Thợ rèn (`t=8, 10, 20-50`, hy sinh `sc_41`) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `-1.4 st` / `0.95x` | `#f97316` | `3008` |
| 13 | `peer_09_loc` | Lộc | Bạn thân / Trinh sát (`t=8, 10, 30-40`, hy sinh `sc_36`) | `MaleLead` | `bac_dan_binh_tre` (`t=8`: `bac_tre_em_vui`) | `+1.5 st` / `1.07x` | `#84cc16` | `3009` |
| 14 | `peer_10_phuc` | Phúc | Bạn thân / Hậu quân (`t=10, 20-50`, hy sinh `sc_41`) | `MaleLead` | `bac_dan_binh_tre` | `-0.5 st` / `0.95x` | `#64748b` | `3010` |
| 15 | `peer_11_thinh` | Thịnh | Bạn thân / Đại đao (`t=10, 20-50`, hy sinh `sc_41`) | `MaleLead` | `bac_dan_binh_tre` | `-1.8 st` / `0.99x` | `#dc2626` | `3011` |
| 16 | `peer_12_long` | Long | Bạn thân / Cầm cờ (`t=10, 30-50`, hy sinh `sc_41`) | `MaleLead` | `bac_dan_binh_tre` | `+0.2 st` / `1.04x` | `#e11d48` | `3012` |
| 17 | `peer_13_vinh` | Vinh | Bạn thân / Móc sắt (`t=10, 30-50`, hy sinh `sc_39`) | `MaleLead` | `bac_dan_binh_tre` | `-1.1 st` / `1.01x` | `#8b5cf6` | `3013` |
| 18 | `peer_14_thanh` | Thành | Bạn thân / Khản giọng (`t=10, 30-50`, hy sinh `sc_41`) | `MaleLead` | `bac_dan_binh_tre` | `+0.8 st` / `1.02x` *(khàn)* | `#78716c` | `3014` |
| 19 | `peer_15_binh` | Bình | Em út nhóm bạn (`t=8, 10, 20-50`, hy sinh `sc_42`) | `MaleLead` | `bac_giong_thieu_nhi` (`t=8`) → `bac_giong_thieu_nien` (`t=10-50`) | `-1.0 st` / `1.02x` | `#38bdf8` | `3015` |
| 20 | `quan_dia_phuong` | Quan Huyện Phù Đổng | Tham tàn, tuyển thiếp, ném xương (`sc_12`–`13`), trốn nhà & âm mưu trả thù (`sc_19`–`20`, `29`), bị xử tử (`sc_53`) | `Villain` | `bac_quan_tham_huyen` | `+1.4 st` / `1.06x` | `#a16207` | `4001` |
| 21 | `tuong_dich` | Tướng Địch (Thiết Lang Tướng) | Chủ tướng giặc kiêu ngạo (`t=30-60`, tử trận `sc_50`) | `Villain` | `bac_tuong_dich` | `-0.6 st` / `0.96x` | `#991b1b` | `5001` |
| 22 | `tuong_trieu_dinh` | Tướng Quân Triều Đình | Chỉ huy đại quân triều đình (`t=40, 60`) | `Elder` | `bac_tuong_trieu_dinh` | `-0.4 st` / `0.94x` | `#ca8a04` | `4002` |
| 23 | `nguoi_cha_luu_lac` | Người Cha Lưu Lạc | Mất con (`sc_16`), theo dân binh (`t=30-50`), hy sinh Phá vây #2A (`sc_40`) | `Elder` | `bac_lao_nong_ong_tu` | `-1.0 st` / `0.90x` | `#71717a` | `4003` |
| 24 | `dua_tre_luu_lac` | Đứa Trẻ Lưu Lạc | Con người tị nạn tắt thở trên tay cha (`sc_16`) | `FemaleLead` | `bac_tre_em_khoc` | `-0.4 st` / `0.85x` | `#a1a1aa` | `4004` |
| 25 | `nguoi_cha_lang_khac` | Ông Tư (Người Cha Làng Khác) | Mất vợ con (`sc_15`), theo Gióng trả thù (`t=20-50`), hy sinh Phá vây #2A (`sc_40`) | `Elder` | `bac_lao_nong_ong_tu` | `-0.8 st` / `0.93x` | `#78350f` | `4005` |
| 26 | `quan_tham_lieu` | Quan Trấn Quan Liêu | Ăn tiệc đóng cổng nha trấn (`sc_32`), bị xử tử (`sc_53`) | `Villain` | `bac_quan_tham_huyen` | `+0.8 st` / `1.03x` | `#6b21a8` | `5002` |
| 27 | `su_gia_trieu_dinh` | Sứ Giả Triều Đình | Luận tội tại đại điện (`sc_53`), mang quà vua tặng Mẹ Gióng (`sc_55`) | `Elder` | `bac_su_gia_trieu_dinh` | `-0.3 st` / `0.96x` | `#eab308` | `4006` |
| 28 | `ba_hang_xom` | Bà Tám (Hàng Xóm) | Hàng xóm lớn tuổi (~62t) giúp dân (`sc_14`, `30`), thăm Mẹ Gióng (`sc_54`–`57`, `60`–`61`, `63`–`64`) | `Elder` | `bac_hang_xom_ba_tam` | `+0.6 st` / `0.94x` | `#a3e635` | `4007` |
| 29 | `co_tu_hang_xom` | Cô Tư (Hàng Xóm) | Phụ nữ trung niên (~34t) nhanh nhẹn, thương người (`sc_14`, `30`, `54`–`57`, `60`–`61`, `63`–`64`) | `FemaleLead` | `bac_hang_xom_co_tu` | `+0.2 st` / `1.00x` | `#4ade80` | `4008` |
| 30 | `ba_bay_hang_xom` | Bà Bảy (Hàng Xóm) | Phụ nữ lớn tuổi (~56t) hiền hậu, trầm chậm (`sc_14`, `30`, `54`–`56`, `63`–`64`) | `Elder` | `bac_hang_xom_ba_bay` | `-0.6 st` / `0.92x` | `#86efac` | `4009` |
| 31 | `me_ngheo_doi_khat` | Người Mẹ Đói Khát | Người mẹ lưu lạc nhường miếng ăn cuối cho con rồi chết đói (`sc_15`) | `FemaleLead` | `bac_me_doi_khat` | `-0.4 st` / `0.88x` | `#9ca3af` | `4010` |
| 32 | `tre_em_khoc_ba` | Em Bé Khóc Gọi "Ba" | Đứa trẻ kiệt sức khóc gọi `"ba"` khản đặc trên vai mẹ (`sc_15`) | `FemaleLead` | `bac_tre_em_khoc` | `+0.5 st` / `0.90x` | `#d4d4d8` | `4011` |
| 33 | `thieu_nu_phu_dong` | Các Cô Gái Làng | Nhóm thiếu nữ bị `quan_dia_phuong` ép bắt tuyển làm thê thiếp (`sc_13`) | `FemaleLead` | `bac_nu_tre` | `+0.3 st` / `0.96x` | `#f472b6` | `4012` |
| 34 | `tre_em_thanh_binh` | Trẻ Em Thanh Bình | Nhóm trẻ nhỏ Phù Đổng nô đùa cười vang trong hòa bình (`sc_61`, `sc_64`) | `FemaleLead` | `bac_tre_em_vui` | `+0.8 st` / `1.06x` | `#34d399` | `4013` |

---

## 3. Hồ Sơ Chi Tiết Các Nhân Vật Trụ Cột & Tuyến Đồng Bộ V4.0

### 3.1 `giong` — Thánh Gióng (1 `char_id` Duy Nhất, 5 Giai Đoạn Sống + 1 Giai Đoạn Linh Thể)
- **Tâm lý & Kiềm chế (`crying_restraint`):** Lớn lên từ bát cháo trắng mẹ nhường trong đêm mưa và bờ ruộng Phù Đổng (`sc_01`–`sc_03`), Gióng hiếu thảo từ bé, giàu tình nghĩa với bạn bè và căm hận sự tàn bạo của quan tham lẫn giặc ngoại xâm. Vì thương mẹ nhịn ăn (`sc_17`) và sợ liên lụy mẹ cùng dân làng nên cậu nhẫn nhịn ở `sc_12`–`sc_13`, chỉ vùng lên khi lính huyện đạp ngã người già cướp nốt thóc giống (`sc_19`–`sc_20`). Gióng **không bao giờ khóc lớn** trước mặt mẹ hay đồng đội; chỉ mím chặt hàm nén lệ và rỏ một giọt lệ kìm nén lúc trút hơi thở cuối (`sc_52`).
- **`IDENTITY_ANCHOR_KEYS`:** `age_gender` (3–4yo → 7–8yo → 14yo → 17yo → 19yo → translucent amber-ash spirit `t=72..80`), `face` (warm bronze-tanned face progressing from round-cheeked child to square-jawed hero), `eyes_brows` (bright expressive dark-brown eyes evolving into piercing gaze beneath straight sword-like brows), `hair_ornament` (soft dark tuft → tied jet-black hair with hemp cord), `permanent_marks` (faint pale crescent scar on left collarbone across all living stages).
- **Tiến trình 6 biến thể ngoại hình & giọng nói:**
  1. `giong_toddler` (`t=5`, `sc_01`, ~3–4 tuổi): Giọng **`bac_giong_au_tho`**, áo vải nâu nhỏ vá gấu, ngủ ngoan trong địu vải trên lưng mẹ lúc ra đồng sương sớm.
  2. `giong_young_child` (`t=8`, `sc_02`–`sc_03`, ~7–8 tuổi): Giọng **`bac_giong_thieu_nhi`**, áo vải nâu cộc sờn một đường chỉ ở vai (được mẹ khâu ở `sc_03`), chân đất lấm bùn đồng, nhanh nhẹn hiếu thảo.
  3. `giong_child` (`t=10`, `sc_04`–`sc_10`, ~14 tuổi): Giọng **`bac_giong_thieu_nien`**, áo nâu sờn vai không tay, vạm vỡ săn bắn (cung tre chỉ mang khi đi rừng `sc_07`–`sc_08`).
  4. `giong_youth` (`t=20–30`, `sc_11`–`sc_29`, ~17 tuổi): Giọng **`bac_giong_thanh_nien`**, áo săn nâu sẫm, đai chàm; **từ `sc_21` trở đi mang dải vải đỏ của Sen buộc chặt cổ tay trái**.
  5. `giong_commander` (`t=40–60`, `sc_30`–`sc_52`, ~19 tuổi): Giọng **`bac_giong_tuong`**, giáp nhẹ (`sc_30`–`sc_36`) → giáp sắt nặng 14 bạn dồn bọc + băng trán đỏ của Long buộc ngọn thương (`sc_37`–`sc_52`).
  6. `giong_spirit` (`t=72–80`, `sc_58`–`sc_60`, thị kiến `sc_62`): `entity_type="spirit"`, `speaking=False`, **`no_physical_interaction=True`** (bán trong suốt hổ phách-tro, không cánh tiên/không hào quang, không đổ bóng, không chạm đồ vật hay người sống).
- **Chuỗi `InjuryRecord` chuẩn V5.3:**
  1. `torso_shoulders="wounded"` (`sc_38`–`sc_52`);
  2. `torso_ribs="wounded"` (`sc_47`–`sc_52`);
  3. `right_arm="wounded"` (`sc_48`–`sc_52` — gãy rũ bó vải đỏ sát ngực, chỉ dùng tay trái);
  4. `left_leg="severed"` (`sc_48`–`sc_52` — đứt lìa dưới gối, khóa chặt góc quay trung/cận từ thắt lưng trở lên).

### 3.2 `me_giong` — Mẹ Gióng (Bà Đỗ — Tảo Tần Nuôi Con, Suy Kiệt Dần Trong 2 Năm & 4 Mốc Giọng Theo Tuổi)
- **Tâm lý, Mạch Suy Kiệt 2 Năm & Quy chuẩn Khóc Kín (`crying_restraint`):** Từ đêm mưa gió treo áo tơi che lạnh, nhường cháo trắng cho con thơ rồi địu con cấy lúa (`sc_01`) và đứng tựa khung cửa gỗ đợi con chiều hoàng hôn (`sc_03`), bà Đỗ hiện lên là người mẹ Việt Nam tảo tần, kiên cường, không bao giờ khóc ồn ào trước xóm làng (`sc_16`, `sc_30`, `sc_54`, `sc_55`, `sc_57`). Ở `sc_56`, sau khi Bà Tám, Cô Tư, Bà Bảy ra về, bà **khép cửa lại, chỉ khóc thầm lặng một mình trong làn khói bếp** bên **2 chén cơm**. Suốt **2 năm hậu chiến**, sương gió đợi con khiến **sức khỏe bà kém dần, ho khan ngày một nặng (`sc_59`–`sc_61`)**; thấy **trẻ em Phù Đổng nô đùa cười vang trong hòa bình** (`sc_61`), bà chỉ mỉm cười hiền hậu **lặng lẽ vui trong lòng** không độc thoại. Tròn **2 năm sau ngày Gióng mất** (`sc_62`), sức cạn, bà **hoàn toàn im lặng không lẩm bẩm**, mặc bộ áo đẹp ra chờ, thấy Gióng dắt ngựa về cười gọi *"Mẹ, con để mẹ chờ lâu rồi."*, bà khẽ đáp *"Con trai... đi thôi."* rồi mất với **nụ cười thanh thản** đúng đêm cây tán rộng héo rũ (`sc_63`).
- **4 mốc ngoại hình & giọng nói đồng bộ `timeline_tick`:**
  1. `me_giong_mother` (`tick 0..39`, `sc_01`–`sc_29`): Tóc đen búi gọn, áo tứ thân nâu sờn thường ngày → Giọng **`bac_me_giong_tre`**.
  2. `me_giong_farewell` (`tick 40..71`, `sc_30` & `sc_54`): Tóc đen **chỉ mới điểm vài sợi bạc nhẹ**, áo nâu thường ngày → Giọng **`bac_me_giong_chinh_chien`**.
  3. `me_giong_grieving_wait` (`tick 72..79`, `sc_55`–`sc_61`): **Tóc bạc trắng nửa đầu chỉ sau 1 đêm từ `sc_55`**, áo nâu đồng áng thường ngày (`sc_59`–`sc_61` khoác khăn chàm mỏng, ho khan nhiều dần) → Giọng **`bac_me_giong_bac_dau`**.
  4. `me_giong_final_peace` (`tick 80+`, `sc_62`–`sc_63`): Tóc bạc nửa đầu chải gọn, **mặc bộ áo đẹp sạch sẽ nhất** → Giọng **`bac_me_giong_an_nhien`**.

### 3.3 `co_gai` — Sen (Giọng Bắc Dễ Thương, Chân Chất & Khóa Chặt Trang Phục Thường Ngày vs Đồ Cưới Sự Kiện `Rule C5`)
- **Giọng nói (`bac_sen_co_gai`):** Giọng nữ trẻ miền Bắc **dễ thương, trong trẻo, chân chất** nông thôn Phù Đổng.
- **Logic khóa phục trang nghiêm ngặt (`Rule C5 — Event-Outfit Guard`):**
  - `co_gai_girl` (`sc_10`, đồ thường thiếu nữ) → `co_gai_youth` (`sc_11`–`sc_20`: đồ thường thôn nữ áo tứ thân nâu đất, cài **trâm gỗ mun**, đeo dải vải đỏ cổ tay; **tháo vải đỏ buộc sang cổ tay trái Gióng tại `sc_21`** nên `sc_27`–`sc_30` mặc đồ thường không còn vải đỏ) → `co_gai_postwar` (`sc_54`–`sc_59`: đồ thường thôn nữ áo nâu giản dị khi thăm mẹ Gióng 1–2 tháng đầu rồi thưa dần).
  - **`co_gai_bride` (`event_only_wardrobes=["co_gai_bride"]`, `wardrobe_min_ticks={"co_gai_bride": 75}`)**: **CHỈ MẶC ĐỒ CƯỚI ĐỎ DUY NHẤT Ở CẢNH ĐÁM CƯỚI `sc_60` (1 năm sau khi Gióng mất)**.
  - **`co_gai_married` (`sc_63`–`sc_64`, `t=80` — 2 năm sau khi Gióng mất)**: Tự động trả về **đồ thường ngày giản dị áo vải nâu chàm của phụ nữ đã có gia đình** (vẫn cài trâm gỗ mun, tuyệt đối không mặc đồ cưới đỏ ở các cảnh sau đám cưới).

### 3.4 `chien_ma` — Ngựa Chiến (`equine_mount`)
- Bẫy hố rừng `left_foreleg="wounded"` (`sc_07`–`sc_10`) → lành `healed` (`sc_11`–`sc_36`) → bọc giáp sắt nặng `heavy_iron_barding` (`sc_37`–`sc_46`) → thương tích ngực sườn `chest_and_flanks="wounded"` (`sc_47`–`sc_52`) → **gục chết vật lý hẳn bên Gióng tại `sc_52` (`t=60`)**. Không xuất hiện vật lý trong `sc_54`–`sc_64`.

### 3.5 Dàn 15 Bạn Thân Đồng Trang Lứa (`peer_01_hung` .. `peer_15_binh` — Anti-Clone Từ Thiếu Nhi Đến Chiến Trận)
- Ở `sc_02` (`t=8`), 8 bạn thiếu nhi (`Hùng, Dũng, Khánh, Cường, Hải, Sơn, Lộc, Bình`) dùng `Squad_Card_A_young_child..D_young_child` (~7–8 tuổi); ở `sc_04`–`sc_09` (`t=10`), đủ 15 bạn dùng `Squad_Card_A_child..D_child` (~14 tuổi); ở `sc_22`–`sc_42` (`t=30..50`) dùng `Squad_Card_A..D`.
- **Sổ bộ hy sinh & sống sót đồng bộ tuyệt đối (`sc_36`–`sc_53`):**
  - `peer_09_loc` (Lộc): trúng tên độc `left_shoulder="wounded"` ở `sc_34`, hy sinh ở **`sc_36`**.
  - `peer_02_dung` (Dũng), `peer_03_khanh` (Khánh), `peer_05_cuong` (Cường): cởi giáp ở `sc_37`, hy sinh trong **Phá vây #1A (`sc_38`)**.
  - `peer_06_dat` (Đạt), `peer_13_vinh` (Vinh): hy sinh ghì khe đá trong **Phá vây #1B (`sc_39`)**.
  - **`peer_07_hai` (Hải):** Bơi sông Đuống (`sc_05`), nhận **`forehead="wounded"` + `left_shoulder="wounded"`** khi đỡ rìu cho Gióng ở **`sc_39`** (`detached`), bơi sông báo `tuong_trieu_dinh` (`sc_44`), `rejoin` ở `sc_50`, nhận di ngôn & tháo vải đỏ Sen bọc tro (`sc_52`), làm chứng xử tội quan (`sc_53`), chuyển thành **`scarred`** từ `sc_54`–`sc_64`, chôn tro dưới gốc đa (`sc_54`).
  - `peer_08_son` (Sơn), `peer_10_phuc` (Phúc), `peer_11_thinh` (Thịnh), `peer_12_long` (Long — tháo băng trán đỏ buộc thương Gióng ở `sc_37`), `peer_14_thanh` (Thành): hy sinh trong **Phá vây #2 (`sc_40`–`sc_41`)** cùng hai người cha.
  - `peer_01_hung` (Hùng), `peer_04_tuan` (Tuấn), `peer_15_binh` (Bình — `left_cheek="wounded"` từ `sc_37`): lấy thân cản đao giữ bước cuối trong biển lửa ở **`sc_42`**.

### 3.6 Tuyến Quan Tham, Nạn Đói, Hàng Xóm & Trẻ Em Thanh Bình
1. **`quan_dia_phuong` (Quan Huyện Phù Đổng):** Ăn no mặc đẹp giữa nạn đói, ép tuyển **`thieu_nu_phu_dong`** làm thiếp, **ném xương** cho dân đói tranh nhau, xử tử người phản đối vì tội `"làm phản"` (`sc_13`); khi dân và Gióng vùng lên chống nộp thêm gạo (`sc_19`–`sc_20`), hắn **trốn trong nhà** rồi quỳ xin tha nhưng **thầm âm mưu chờ hòa bình sẽ giết sạch cả nhà Gióng và toàn bộ `"dân đen"` Phù Đổng** (`sc_20`, `sc_29`), cuối cùng bị vạch trần và xử tử tại đại điện (`sc_53`) cùng `quan_tham_lieu` (`sc_32`, `sc_53`).
2. **`me_ngheo_doi_khat`, `tre_em_khoc_ba` (`sc_15`) & `nguoi_cha_lang_khac` (Ông Tư), `nguoi_cha_luu_lac`, `dua_tre_luu_lac` (`sc_15`–`sc_16`):** Khắc họa thảm cảnh nạn đói và giặc càn; hai người cha theo đoàn dân chúng (`sc_28`, `sc_31`) và hy sinh anh dũng trong **Phá vây #2A (`sc_40`)**.
3. **Bộ 3 Phụ Nữ Hàng Xóm (`ba_hang_xom` Bà Tám, `co_tu_hang_xom` Cô Tư, `ba_bay_hang_xom` Bà Bảy) & `tre_em_thanh_binh` (`sc_61`, `sc_64`):** Khóa chặt `entrance_cue` / `exit_cue` từng cảnh, mang lại hơi ấm tình làng nghĩa xóm và niềm vui thanh bình thầm lặng cho Mẹ Gióng trước lúc bà ra đi.

---

## 4. Chiến Lược 13 Bối Cảnh (`LocationEpochLibrary <= 30 MB`) & Sub-Zone Tripod Setups

Toàn bộ **13 `setting_key`** được quản lý theo cấu trúc `<setting_key>__<epoch_id>__<sub_zone>.webp`:
1. **`village_home`** (`epoch_00_pristine` với các Sub-Zone: `kitchen_clay_hearth`, `courtyard_rain_jar` có chum nước mưa & gáo dừa ở `sc_03`, `porch_threshold`; `epoch_01_burned`; `epoch_02_postwar_quiet` **2 chén cơm**, không hũ tro trên bàn thờ).
2. **`rice_paddy_field` *(BỐI CẢNH MỚI THỨ 13 — V4.0)*** (`epoch_00_golden_green`: cánh đồng lúa cổ Phù Đổng xanh rờn điểm sắc vàng nắng chiều, cánh cò trắng bay lả, bờ đê cỏ và mương nước quê hương ở `sc_02`).
3. **`banyan_gate`** (`epoch_00_peaceful`; `epoch_01_refugee_road`; `epoch_02_farewell`; `epoch_03_ash_burial`; `epoch_04_wide_canopy` cây tán rộng mọc trên mô tro; `epoch_05_withered_dawn` cây héo rũ sáng mẹ mất; `epoch_06_temple_shrine` đền thờ Đông Sơn lập `"vì thấy linh"`).
4. **`forest_hunting_ground`**, 5. **`river_duong_bank`**, 6. **`village_training_yard`**, 7. **`enemy_outpost_night`**, 8. **`village_raid_battle`**, 9. **`guerrilla_valley`**, 10. **`burning_mountain_ring`**, 11. **`blood_breakout_pass`**, 12. **`duel_scorched_clearing`**, 13. **`royal_court_hall`**.

---

## 5. Ma Trận Khóa Phục Trang & Thương Tích Liên Tục (64 Cảnh `sc_01` – `sc_64`)

| Nhân vật (`char_id`) | Dải cảnh (`sc_XX`) | Mốc `tick` | Phục trang & Phụ kiện khóa cố định | Thương tích khóa cố định (`InjuryRecord`) | Sự kiện chuyển trạng thái |
|---|---|---|---|---|---|
| `giong` | `sc_01` | `5` | `giong_toddler` (~3–4t): áo vải nâu nhỏ vá gấu, nằm trong địu vải trên lưng mẹ lúc ra đồng | `"intact"` (sẹo mờ xương đòn trái) | Lớn lên tuổi thiếu nhi (`sc_02`) |
| `giong` | `sc_02`–`sc_03` | `8` | `giong_young_child` (~7–8t): áo nâu cộc chân đất lấm bùn đồng (`sc_03` mẹ khâu đường chỉ vai áo) | `"intact"` | Lớn lên tuổi thiếu niên 14t (`sc_04`) |
| `giong` | `sc_04`–`sc_10` | `10` | `giong_child` (~14t): áo nâu không tay, cung tre khi đi săn | `"intact"` | Trưởng thành 17t (`sc_11`) |
| `giong` | `sc_11`–`sc_20` | `20–30` | `giong_youth`: áo săn nâu sẫm, đai chàm | `"intact"` | Sen buộc dải vải đỏ cổ tay trái (`sc_21`) |
| `giong` | `sc_21`–`sc_29` | `30` | `giong_youth` **+ dải vải đỏ Sen buộc cổ tay trái** | `"intact"` | Xuất quân nhận giáp nhẹ (`sc_30`) |
| `giong` | `sc_30`–`sc_36` | `40` | `giong_commander` giáp nhẹ da+sắt, vải đỏ Sen cổ tay trái | `"intact"` | 14 bạn cởi giáp bọc cho Gióng & ngựa (`sc_37`) |
| `giong` | `sc_37`–`sc_46` | `50–60` | `giong_commander` giáp sắt nặng, băng đỏ Long buộc thương, vải đỏ Sen cổ tay trái | `torso_shoulders="wounded"` (`sc_38`–`46`) | Quyết đấu Tướng Địch (`sc_47`) |
| `giong` | `sc_47` | `60` | Giáp nặng rách/móp | `torso_shoulders="wounded"`, `torso_ribs="wounded"` | Đòn gãy tay phải & đứt chân trái (`sc_48`) |
| `giong` | `sc_48`–`sc_52` | `60` | Tay phải bó vải đỏ rách bất động sát ngực, **waist-up framing** che chân trái; Hải tháo vải đỏ Sen bọc tro cuối `sc_52` | `right_arm="wounded"`, `left_leg="severed"`, `torso_ribs="wounded"` | Hy sinh & hỏa táng (`sc_52`) |
| `giong` (`giong_spirit`) | `sc_58`–`sc_60`, `sc_62` | `72–80` | `giong_spirit_ethereal`: mờ hổ phách-tro (`no_physical_interaction=True`) | `"intact"`, không đổ bóng | Mẹ mất an nhiên (`sc_62`–`sc_63`) |
| `me_giong` | `sc_01`–`sc_29` | `5–30` | `me_giong_mother`: tóc đen, áo tứ thân nâu sờn (`sc_01` có áo tơi lá cọ & địu vải) | `"intact"` | Tiễn con lên núi (`sc_30`) |
| `me_giong` | `sc_30`, `sc_54` | `40`, `70` | `me_giong_farewell`: tóc đen **chỉ điểm vài sợi bạc nhẹ** | `"intact"`, giữ bình tĩnh trước dân làng | Sốc tin qua một đêm (`sc_55`) |
| `me_giong` | `sc_55`–`sc_61` | `72–75` | `me_giong_grieving_wait`: **tóc bạc nửa đầu cố định**, áo nâu đồng áng thường ngày (`sc_59`–`61` khoác khăn chàm mỏng) | `"intact"`, chỉ khóc lặng sau cánh cửa bếp (`sc_56`); **suy kiệt & ho khan nặng dần (`sc_59`–`61`)** | Tròn 2 năm sức cạn (`sc_62`) |
| `me_giong` | `sc_62`–`sc_63` | `80` | `me_giong_final_peace`: **tóc bạc nửa đầu chải gọn + mặc áo đẹp** (chiều cuối đời `sc_62` sang sáng `sc_63`) | Sức cạn sau 2 năm, không lẩm bẩm, thấy Gióng dắt ngựa về đón, mất với nụ cười thanh thản (`sc_63`) | Kết thúc cuộc đời |
| `co_gai` (Sen) | `sc_10` → `sc_11–20` → `sc_21–59` → **`sc_60` (event)** → `sc_63–64` | `10`–`80` | Đồ thường ngày xuyên suốt (`co_gai_girl` / `co_gai_youth` / `co_gai_postwar` / `co_gai_married`), cài trâm gỗ mun từ `sc_11`, không còn vải đỏ từ `sc_21`; **CHỈ mặc đồ cưới đỏ `co_gai_bride` (`event_only`) duy nhất tại `sc_60`**, sang `sc_63`–`sc_64` mặc đồ thường phụ nữ có chồng | `"intact"` | Tháo vải đỏ (`sc_21`), cưới 1 năm sau (`sc_60`), đồ thường sau cưới (`sc_63`–`64`) |
| `chien_ma` | `sc_07–10` → `sc_11–36` → `sc_37–46` → `sc_47–52` | `10`–`60` | Trapped → Cured → `heavy_iron_barding` (`sc_37`) | `left_foreleg`: `wounded`→`healed`; `chest_and_flanks="wounded"` (`sc_47–52`) → **gục chết hẳn `sc_52`** | Vắng mặt vật lý `sc_54`–`sc_64` |
| `peer_07_hai` | `sc_02` → `sc_05–36` → `sc_37–38` → `sc_39–53` → `sc_54–64` | `8`–`80` | Thiếu nhi (`sc_02`) → thiếu niên/thanh niên → cởi sạch giáp sắt từ `sc_37`; `detached` (`sc_39–44`), `rejoin` (`sc_50`) | `forehead="wounded", left_shoulder="wounded"` (`sc_39–53`) → `"scarred"` (`sc_54–64`) | Đỡ đòn cho Gióng (`sc_39`), về làng (`sc_54`) |
| `peer_09_loc` | `sc_02`, `sc_04–33` → `sc_34–36` | `8`–`40` | Áo vải thô thiếu nhi/thiếu niên → giáp nhẹ | `left_shoulder="wounded"` (`sc_34`) → **hy sinh `sc_36`** | Trúng tên độc (`sc_34`) |
| `peer_15_binh` | `sc_02`, `sc_04–36` → `sc_37–42` | `8`–`50` | Áo nâu nhỏ (`sc_02`) → áo nâu quá khổ, cởi giáp từ `sc_37` | `left_cheek="wounded"` (`sc_37–42`) → **hy sinh `sc_42`** | Tàn lửa sượt má (`sc_37`) |
| `peer_12_long` & 11 bạn khác | `sc_02`, `sc_04–36` → `sc_37–42` | `8`–`50` | **Cởi sạch giáp sắt ở `sc_37`**; Long tháo băng trán đỏ buộc thương Gióng ở `sc_37` | Hy sinh theo sổ bộ: `Dung, Khanh, Cuong` (`sc_38`); `Dat, Vinh` (`sc_39`); `Son, Phuc, Thinh, Long, Thanh` (`sc_40–41`); `Hung, Tuan` (`sc_42`) | Mở đường máu 2 đợt (`sc_38`–`42`) |
| `quan_dia_phuong` & `quan_tham_lieu` | `sc_12–32` → `sc_53` | `20`–`60` | Áo quan gấm → tước mũ áo, trói dây xử tử `sc_53` | `"intact"` → xử tử `indirect_shadow` (`sc_53`) | Tòa án triều đình (`sc_53`) |

---

## 6. Chuẩn Mực Biểu Cảm & Tiết Chế Khóc (`crying_restraint`)

- **`me_giong` & `giong`:** Tuyệt đối **không bao giờ khóc quá lớn hay gào khóc trước mặt mọi người**. Mẹ Gióng chỉ khóc thầm một mình sau cánh cửa đóng và khói bếp (`sc_56`), còn trước xóm làng luôn giữ nụ cười điềm tĩnh. Gióng chỉ cắn chặt hàm nén lệ (`sc_16`, `sc_43`) và rỏ một giọt lệ kìm nén lúc trút hơi thở cuối (`sc_52`).
- **Các tuyến khác:** `nguoi_cha_luu_lac` gào khóc đứt ruột khi con tắt thở (`sc_16`); `tre_em_khoc_ba` khóc gọi `"ba"` khản đặc (`sc_15`); `co_gai` (Sen) khóc thầm lặng lẽ; `peer_07_hai` nuốt ngược nước mắt vào trong; `ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom` chấm nhẹ khóe mắt đầy thương cảm; `tre_em_thanh_binh` cười vang hồn nhiên trong hòa bình (`sc_61`, `sc_64`).
