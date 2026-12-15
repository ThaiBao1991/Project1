# 00. Tổng Quan Kế Hoạch Sản Xuất Phim Cổ Trang *Thánh Gióng (124 Phút — Bản V4.0 Không Người Dẫn Chuyện)* Trên MakingMovie Studio V5.3

> **Phiên bản hồ sơ:** **`v4.0_124m_zero_narrator_master`** — Hoàn tất nâng cấp đồng bộ toàn diện 6 tài liệu sản xuất: **loại bỏ 100% người dẫn chuyện off-screen (`zero_narrator_mode=True`, `34 char_id`)**, mở rộng trọn vẹn mạch tuổi thơ Hồi I thành 3 cảnh nối tiếp giàu cảm xúc (`sc_01`–`sc_03`: ấu thơ 3–4 tuổi đêm mưa nhường cháo & địu con cấy lúa → cánh đồng lúa cổ Phù Đổng 7–8 tuổi `rice_paddy_field` → chiều mẹ đợi đầu hiên, múc gáo nước chum sân rửa tay & bẻ củ khoai nóng), nâng cấp chuẩn điện ảnh 24fps (`1080p24`) với cầu nối nhân quả `Start+End Frame`, `VieNeu-TTS` + `Piper/Sherpa-ONNX` và âm thanh dân gian 4 lớp trên MakingMovie Studio V5.3.  
> **Định hướng cốt lõi:** Kịch bản hoàn chỉnh đi trước (100% kể chuyện bằng hình ảnh + giao tiếp tự nhiên của nhân vật, không thuyết minh hộ máy quay) → Người dùng đọc, duyệt, chỉnh sửa → Khóa kịch bản tổng (`Master Script Lock`) → Lập shot (`Pass 4`) và sinh hình ảnh/video 2 giai đoạn trên Google Flow.  
> **Thông số chuẩn:** **`124 phút` (`7.440 giây` / `2 giờ 04 phút`)** | **2 Phần** | **7 Hồi** | **24 Tập (`ep_001`–`ep_024`)** | **64 Cảnh (`sc_01`–`sc_64`)** | **`1.691 shots`** (`4.400s/shot` trung bình) | **`16 TIER_S / 22 TIER_A / 26 TIER_B`** | **`34 thực thể char_id`** (`0` người dẫn chuyện) | **`13 setting_key`** | `project_slug="thanh_giong_90m"` *(giữ tương thích cấu trúc thư mục)* | Master xuất bản: **`ThanhGiong_124m_Master.mp4`** (`1080p24`).

---

## 1. Mục Lục Điều Hướng Bộ 6 Tài Liệu Dự Án (`docs/thanh_giong_90m/`)

| STT | Tệp tài liệu | Yêu cầu đáp ứng | Nội dung trọng tâm |
|---|---|---|---|
| `00` | **`00_TONG_QUAN_KE_HOACH_SAN_XUAT.md`** *(Tài liệu này)* | **V4.0 Điều hành tổng thể** | Mục lục điều hướng, **bài toán tính toán thời lượng `124 phút` (`7.440s`)**, lý do triệt tiêu 100% giọng dẫn chuyện off-screen & mở rộng 3 cảnh tuổi thơ Hồi I (`+240s` / `+55 shots`), bảng phân bổ **7 Hồi / 24 Tập / 64 Cảnh (`1.691 shots`)**, dự toán credit/GPU/ổ đĩa `1080p24` và quy trình 6 bước vận hành. |
| `01` | [`01_NGUYEN_TAC_VA_PIPELINE_KICH_BAN.md`](./01_NGUYEN_TAC_VA_PIPELINE_KICH_BAN.md) | **Pipeline V5.3 & `zero_narrator_mode`** | Bộ 10 nguyên tắc làm phim AI dài tập (**124 phút**, `1.691 shots`), kỷ luật **`zero_narrator_mode=True`** (100% hình ảnh điện ảnh + thoại nhân vật chắt lọc "Show, Don't Tell"), cầu nối nhân quả `Start+End Frame` (`Trigger -> Bridge -> Action`), đồng bộ **Scene-Cast & Lưu Trạng Thái (`lưu cảnh, lưu giọng, lưu tuổi`)**, linh thể `spirit` `no_physical_interaction=True`, khóa phục trang–thương tích (`Rule C5`) & tiết chế khóc. |
| `02` | [`02_PHAN_TICH_MAKINGMOVIE_V5_VA_LENH_MOI.md`](./02_PHAN_TICH_MAKINGMOVIE_V5_VA_LENH_MOI.md) | **Kiến trúc V5.3, Âm thanh 4 lớp & Giọng Bắc** | Kiểm kê các module `making_movie/`, `app.py` (6 tabs) và 13 subcommands CLI; thiết kế `zero_narrator_mode=True`, `SceneFloorplan` 180 độ, pipeline 2 giai đoạn Google Flow (`Nano Banana 2.1 Create Image` → `Veo 3.1 Frames to Video` `Start+End Frame`), kiểm định C1–C5, chuẩn giọng **miền Bắc** (`CHARACTER_NPC_VOICE_CATALOG`, giữ nguyên `len(REGIONAL_VOICE_CATALOG) == 22`), **5 mốc giọng Gióng** (`bac_giong_au_tho` → `bac_giong_thieu_nhi` → `bac_giong_thieu_nien` → `bac_giong_thanh_nien` → `bac_giong_tuong`), **4 mốc giọng Mẹ Gióng**, giọng Sen `bac_sen_co_gai`, chuỗi TTS `VieNeu-TTS` + `Piper/Sherpa-ONNX` và kiến trúc âm thanh dân gian 4 lớp. |
| `03` | [`03_HE_THONG_NHAN_VAT_VA_NHAT_QUAN_HINH_ANH.md`](./03_HE_THONG_NHAN_VAT_VA_NHAT_QUAN_HINH_ANH.md) | **Cast 34 `char_id` & 13 `setting_key`** | Hồ sơ **34 thực thể `char_id`** (loại bỏ hoàn toàn thực thể dẫn chuyện; `giong` gồm 5 giai đoạn sống `giong_toddler`, `giong_young_child`, `giong_child`, `giong_youth`, `giong_commander` + linh thể `giong_spirit` `no_physical_interaction=True`; `me_giong` 4 mốc tuổi/giọng, tóc **bạc nửa đầu** từ `sc_55`; `co_gai` Sen khóa chặt áo cưới `co_gai_bride` duy nhất tại `sc_60`; `chien_ma` kết thúc vật lý ở `sc_52`; **15 bạn đồng trang lứa** từ thiếu nhi 7–8t tới chiến trận; **3 phụ nữ hàng xóm**; tuyến nạn đói & `tre_em_thanh_binh`), **13 `setting_key`** (thêm `rice_paddy_field`) và ma trận khóa phục trang–thương tích. |
| `04` | [`04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md`](./04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md) | **Kịch bản 64 cảnh (`0` dẫn chuyện)** | Kịch bản phân cảnh đầy đủ **7 Hồi / 24 Tập (`ep_001`–`ep_024`) / 64 Cảnh (`sc_01`–`sc_64`)** hoàn toàn không có lời dẫn chuyện off-screen: **Phần I (`5.940s` / `99p00s` / `1.350 shots`, `sc_01`–`sc_53`)** mở đầu bằng 3 cảnh tuổi thơ ấm áp (`sc_01`–`sc_03`), nối mạch 15 bạn thân (`sc_04`–`sc_10`), tội ác Quan Huyện (`sc_13`), nạn đói xé lòng (`sc_15`–`sc_16`), Gióng thương mẹ (`sc_17`), vùng lên phát lúa & âm mưu của Quan Huyện (`sc_19`–`sc_20`, xử án `sc_53`), 3 trận phục kích (`sc_23`–`sc_25`), lò máu toàn dân (`sc_28`), 2 đợt phá vây & quyết đấu (`sc_38`–`sc_52`); **Phần II (`1.500s` / `25p00s` / `341 shots`, `sc_54`–`sc_64`)** khắc họa trọn vẹn 2 năm đợi chờ, đám cưới Sen (`sc_60`), trẻ em thanh bình (`sc_61`), mẹ mất thanh thản (`sc_62`–`sc_63`) và đền thờ `"vì thấy linh"` (`sc_64`). |
| `05` | [`05_KE_HOACH_DIEN_XUAT_KHUNG_CANH_VA_THOI_GIAN.md`](./05_KE_HOACH_DIEN_XUAT_KHUNG_CANH_VA_THOI_GIAN.md) | **Diễn xuất & Khớp toán học 64 cảnh** | Tổ chức `<data_root>/thanh_giong_90m/` (`1.691` acting sheets, `13 LocationEpoch`, `Squad_Card_A_young_child..D_young_child` + `Squad_Card_A_child..D_child` + `Squad_Card_A..D`, `ThanhGiong_124m_Master.mp4`), 3 mẫu `acting_sheet` V5.3 (`sc_50`, `sc_58`, `sc_56`), bảng phân bổ **64 cảnh (`7.440s` / `1.691 shots`)** liệt kê **tường minh 100% `char_id`** (`0` viết tắt, `0` dẫn chuyện), đồng bộ quân số xuyên `sc_36`–`sc_53` và bảng góc máy gián tiếp (`safety_indirection_mode`). |

---

## 2. Tính Toán Thời Lượng V4.0, Triệt Tiêu Dẫn Chuyện & Mở Rộng Ba Cảnh Tuổi Thơ (`124 Phút` / `7.440s`)

### 2.1 Bài Toán Định Lượng Từ Bản `120 Phút` (`62 Cảnh`) Lên Bản V4.0 `124 Phút` (`64 Cảnh`)

1. **Triệt tiêu 100% giọng dẫn chuyện off-screen (`zero_narrator_mode=True`):**
   - Trong bản 62 cảnh trước đây (`7.200s` / `1.636 shots`), kịch bản còn dựa vào `18` đoạn thuyết minh off-screen để chuyển ý và tóm tắt bối cảnh. Trong điện ảnh cổ trang hiện thực, giọng đọc thuyết minh bên ngoài khung hình dễ phá vỡ cảm giác nhập tâm trực tiếp vào hơi thở nhân vật.
   - Bản V4.0 xóa bỏ hoàn toàn vai trò dẫn chuyện khỏi cả 6 tài liệu (`35 -> 34 char_id`), chuyển hóa toàn bộ `18` ý chuyển mạch thành **hành động thị giác cụ thể (`Silent Acting Beats`, cầu nối nhân quả `Start+End Frame`)** và **lời đối đáp ngắn gọn, tự nhiên giữa các nhân vật trong cảnh**.
2. **Mở rộng chiều sâu tuổi thơ Hồi I từ `1` cảnh lẻ (`100s / 23 shots`) thành `3` cảnh nối tiếp theo bậc trưởng thành (`340s / 78 shots`, tăng ròng `+240s` = `+04:00` và `+55 shots`):**
   - **`sc_01` (`115s` / `26 shots`, `tick=5`, `village_home__epoch_00_pristine`):** Khắc họa Gióng thuở ấu thơ (~3–4 tuổi, `giong_toddler`, giọng `bac_giong_au_tho`) trong đêm mưa gió bên bài vị tre mộc mạc của người cha mất sớm; bà Đỗ treo áo tơi che gió, nhường những thìa cháo gạo trắng đặc cuối cùng cho con rồi lặng lẽ húp nước luộc rau loãng đáy nồi, trước khi địu con ngủ say trên lưng lội xuống ruộng sương sớm cấy mạ non.
   - **`sc_02` (`115s` / `26 shots`, `tick=8`, `rice_paddy_field__epoch_00_golden_green`):** Mở ra đại cảnh cánh đồng lúa cổ Phù Đổng xanh mướt ánh vàng chiều quê (bối cảnh thứ 13 `rice_paddy_field`) với cánh cò trắng bay lả; Gióng thiếu nhi (~7–8 tuổi, `giong_young_child`, giọng `bac_giong_thieu_nhi`) cùng 8 bạn nhỏ chơi *đánh khăng*, *rồng rắn lên mây*, thả diều lá chuối, chong chóng sậy, bắt châu chấu và cõng em út Bình qua mương bùn khi thấy khói bếp nhà mẹ bay lên.
   - **`sc_03` (`110s` / `26 shots`, `tick=8`, `village_home__epoch_00_pristine`):** Chuỗi hành động nhân quả liền mạch chuẩn `Start+End Frame` V5.3 — mẹ đứng đợi nơi khung cửa gỗ (`Trigger`), Gióng ôm bó củi cành khô nhỏ chạy vào đặt gọn bên hiên (`Bridge 1`), bước tới **chum nước mưa ngoài sân** múc **gáo dừa** dội rửa sạch đôi bàn tay lấm bùn (`Bridge 2`), bước qua ngưỡng cửa vào bếp ngồi bên mẹ (`Bridge 3`), để mẹ khâu lại đường chỉ sờn trên vai áo rồi cầm **1 củ khoai luộc bốc khói trên mẹt 3 củ** (để lại đúng 2 củ trên mẹt), bẻ đôi đẩy bát cơm trắng nhường mẹ.
   - Từ `sc_04` trở đi (ứng với `sc_02` cũ khi Gióng bước sang tuổi 14 săn bắn cùng 15 bạn thân, `tick=10`), toàn bộ `61` cảnh còn lại (`sc_04`–`sc_64`) giữ nguyên chính xác thời lượng và số shots từng cảnh, dịch đều mã cảnh `+2` và mốc thời gian `+04:00` (`+240 giây`).
3. **Kết quả cân bằng nhịp điệu toàn phim:**
   - Tổng thời lượng mới đạt chính xác **`124 phút 00 giây` (`7.440 giây`)** qua **`24 Tập` (`ep_001`–`ep_024`)**, **`64 Cảnh` (`sc_01`–`sc_64`)**, **`1.691 shots`**, giữ nhịp cắt chuẩn xác **`4,400 giây/shot`** (khớp hoàn hảo giới hạn `FLOW_5S_SAFE_MAX_SEC = 4.90s` ở chuẩn `24fps` không đóng băng khung cuối).

### 2.2 Phân Hạng Độ Phức Tạp Cảnh (Scene Complexity Tiers — `16 TIER_S / 22 TIER_A / 26 TIER_B`)

| Hạng cảnh (`SceneTier`) | Số cảnh | Tỷ lệ | Thời lượng/cảnh | Số shots/cảnh | Đặc trưng dàn dựng & kiểm định MakingMovie V5.3 |
|---|---:|---:|---|---|---|
| **`TIER_S`** *(Đại cảnh Chiến trận / Phá vây / Đột kích / Lửa)* | **16** | **25,0%** *(đạt `>= 15%`)* | `95s – 140s` | `22 – 32 shots` | Pipeline 2 giai đoạn Flow, chuyển động cường độ cao, đồng bộ `battlefield_roster`, khóa `safety_indirection_mode` cho thương tích nặng. |
| **`TIER_A`** *(Đối đầu kịch tính / Nạn đói / Phản kháng / Tòa án)* | **22** | **34,4%** | `95s – 125s` | `22 – 28 shots` | Đối thoại trực diện sắc bén trên trục `SceneFloorplan` 180 độ, xen kẽ `listener_reaction` khóa môi tĩnh cho người nghe. |
| **`TIER_B`** *(Tuổi thơ / Nội tâm / Đời thường / Hậu chiến / Trữ tình)* | **26** | **40,6%** | `90s – 145s` | `20 – 33 shots` | Giàu `Silent Acting Beats`, cầu nối nhân quả `Start+End Frame`, ánh mắt kiềm chế lệ (`me_giong`, `giong`) và linh thể `giong_spirit`. |
| **Tổng cộng** | **64** | **100,0%** | **`7.440s`** | **`1.691 shots`** | **Trung bình `116,25s/cảnh` | `4,400s/shot`** |

---

## 3. Tóm Tắt Kiến Trúc Tổng Thể Dự Án *Thánh Gióng (124 Phút — V4.0)*

- **Tên dự án (`project_slug`):** `thanh_giong_90m` *(giữ nguyên slug tương thích thư mục `docs/thanh_giong_90m/` và dữ liệu dự án)* — *Thánh Gióng (124 Phút — Bản V4.0 Không Người Dẫn Chuyện)*. Bản phim ghép hoàn chỉnh cuối cùng: **`ThanhGiong_124m_Master.mp4`**.
- **Định dạng, Khung hình & Chuẩn Điện Ảnh 24fps:** Cổ trang sử thi – bi kịch Việt Nam thời Văn Lang / Đông Sơn (`historical_vn_ancient`), tỷ lệ `16:9`, xuất bản chính thức **`1080p24`** (`1920x1080 @ 24/1 fps` khớp 1:1 tốc độ khung gốc Veo 3.1, pilot `720p24`), **100% chuyển động tạo sinh** qua pipeline 2 giai đoạn Google Flow Direct Studio (`spark_off`: Stage 1 `Nano Banana 2.1 Create Image` khóa Sub-Zone & Tripod Master Setups → Stage 2 `Veo 3.1 Frames to Video` khóa cặp khung `Bắt đầu` + `Kết thúc`).
- **Quy mô kịch bản & cấu trúc (100% khớp toán học giữa `00_`–`05_`):**
  - **Tổng toàn phim:** **`124 phút` = `7.440 giây`** (`00:00 – 124:00` | **7 Hồi** | **24 Tập `ep_001`–`ep_024`** | **64 Cảnh `sc_01`–`sc_64`** | **`1.691 shots`**, trung bình **`4.400s/shot`**).
  - **Phần I — Tuổi thơ, Chính truyện & Chiến trận (`00:00 – 99:00`):** `6 Hồi` (`Hồi I`–`Hồi VI`), `19 Tập` (`ep_001`–`ep_019`), `53 Cảnh` (`sc_01`–`sc_53`) = **`5.940 giây` (`99 phút 00 giây`)**, **`1.350 shots`**.
  - **Phần II — Hậu chiến, Đợi chờ & Đoạn kết của Mẹ (`99:00 – 124:00`):** `1 Hồi` (`Hồi VII`), `5 Tập` (`ep_020`–`ep_024`), `11 Cảnh` (`sc_54`–`sc_64`) = **`1.500 giây` (`25 phút 00 giây`)**, **`341 shots`**.
  - **Trục `timeline_tick` đơn điệu toàn phim:** `5` (`sc_01` ấu thơ 3–4t) → `8` (`sc_02`–`sc_03` thiếu nhi 7–8t) → `10` (`sc_04`–`sc_10` thiếu niên 14t, 15 bạn thân & cứu `chien_ma`) → `20` (`sc_11`–`sc_19` Hồi II) → `30` (`sc_20`–`sc_29` Hồi III) → `40` (`sc_30` xuất quân & `sc_31`–`sc_36` Hồi IV) → `50` (`sc_37` dồn giáp & `sc_38`–`sc_43` hai đợt phá vây) → `60` (`sc_44`–`sc_53` bơi sông, quyết đấu, di ngôn & đại điện xử án) → `70` (`sc_54` báo tin `"ngựa lửa về trời"` & chôn tro) → `72` (`sc_55`–`sc_59` sáng hôm sau tóc bạc nửa đầu, 2 chén cơm, cây tán rộng, hồn Gióng câm, Sen thăm thưa dần & bà Đỗ bắt đầu ho khan) → `75` (`sc_60`–`sc_61` 1 năm sau đám cưới Sen `co_gai_bride`; sang năm thứ 2 bà Đỗ ho nhiều yếu dần, nhìn trẻ em thanh bình nô đùa mà vui trong lòng) → `80` (`sc_62`–`sc_64` tròn 2 năm sau sức cạn mặc áo đẹp ra chờ thấy Gióng dắt ngựa về đón, sáng hôm sau mất với nụ cười & cây héo rũ, lập đền thờ `"vì thấy linh"`).
- **Hệ thống thực thể & bối cảnh (`34 char_id` & `13 setting_key`, `0` dẫn chuyện):**
  - **34 `char_id`:** `giong` (5 giai đoạn sống `giong_toddler`, `giong_young_child`, `giong_child`, `giong_youth`, `giong_commander` + linh thể `giong_spirit` `no_physical_interaction=True`), `me_giong` (Bà Đỗ — 4 mốc tuổi/giọng, tóc bạc nửa đầu từ `sc_55`), `co_gai` (Sen — giọng `bac_sen_co_gai`, khóa chặt `co_gai_bride` duy nhất tại `sc_60`), `chien_ma` (gục chết vật lý tại `sc_52`), **15 bạn thân đồng trang lứa (`peer_01_hung`..`peer_15_binh`)**, `quan_dia_phuong`, `tuong_dich`, `tuong_trieu_dinh`, `nguoi_cha_luu_lac`, `dua_tre_luu_lac`, `nguoi_cha_lang_khac` (Ông Tư), `quan_tham_lieu`, `su_gia_trieu_dinh`, **3 phụ nữ hàng xóm** (`ba_hang_xom`, `co_tu_hang_xom`, `ba_bay_hang_xom`), `me_ngheo_doi_khat`, `tre_em_khoc_ba`, `thieu_nu_phu_dong`, và `tre_em_thanh_binh`.
  - **13 `setting_key`:** Bổ sung **`rice_paddy_field`** (`epoch_00_golden_green` — cánh đồng lúa cổ Phù Đổng xanh mướt ánh vàng chiều quê) bên cạnh 12 bối cảnh chuẩn.
  - **Chuẩn giọng miền Bắc, `VieNeu-TTS` + `Piper/Sherpa-ONNX` & Âm thanh dân gian 4 lớp:** Giọng gốc Phù Đổng (`bac`) tổng hợp qua `VieNeu-TTS` / `Piper/Sherpa-ONNX` / `edge-tts` + DSP NumPy, phối cùng nhạc ngũ cung Đông Sơn – Bắc Bộ, tiếng động nhân quả thực địa và lưu đồng bộ vào `StoryMemory` (`lưu cảnh, lưu giọng, lưu tuổi`).

---

## 4. Bảng Phân Bổ 7 Hồi / 24 Tập (`ep_001` – `ep_024`) / 64 Cảnh (`sc_01` – `sc_64`) = 124 Phút (`7.440s` / `1.691 Shots`)

| Phần | Hồi (`tick`) | Tập | Dải Cảnh | Khung giờ (`mm:ss`) | Thời lượng | Số Shots | Trọng tâm diễn biến (100% khớp `04_` & `05_`, `0` dẫn chuyện) |
|---|---|---|---|---|---:|---:|---|
| Phần I | Hồi I (`5–10`) | `ep_001` | `sc_01` – `sc_05` | `00:00 – 08:50` | `530s` | `121` | `sc_01`(115s/26, `t=5`), `sc_02`(115s/26, `t=8`), `sc_03`(110s/26, `t=8`), `sc_04`(100s/23, `t=10`), `sc_05`(90s/20, `t=10`) — Đêm mưa nhường cháo & địu con cấy lúa; cánh đồng lúa cổ & trò chơi thiếu nhi; gáo nước chum sân rửa tay & củ khoai nóng; bãi đa 14 tuổi & Hải bơi sông Đuống |
| Phần I | Hồi I (`10`) | `ep_002` | `sc_06` – `sc_10` | `08:50 – 16:50` | `480s` | `109` | `sc_06`(90s/20), `sc_07`(95s/22), `sc_08`(105s/24), `sc_09`(95s/21), `sc_10`(95s/22) — Đêm đóm đóm đủ 15 bạn; bẫy rừng cứu `chien_ma`, mẹ lấy vải xô băng chân ngựa & gặp Sen trên đê |
| **Cộng Hồi I** | **`t=5..10`** | **2 Tập** | **`sc_01`–`sc_10`** | **`00:00 – 16:50`** | **`1.010s`** | **`230`** | **10 cảnh: tuổi thơ 3 giai đoạn (3–4t, 7–8t, 14t), 15 bạn & duyên chiến mã** |
| Phần I | Hồi II (`20`) | `ep_003` | `sc_11` – `sc_13` | `16:50 – 23:00` | `370s` | `83` | `sc_11`(125s/28), `sc_12`(125s/28), `sc_13`(120s/27) — Gióng & Sen trưởng thành (trâm gỗ mun); đóng cổng tre (Gióng nhịn vì mẹ & dân); **`quan_dia_phuong` xa hoa, tuyển `thieu_nu_phu_dong`, ném xương & xử tử dân `"làm phản"`** |
| Phần I | Hồi II (`20`) | `ep_004` | `sc_14` – `sc_16` | `23:00 – 28:25` | `325s` | `74` | `sc_14`(105s/24), `sc_15`(115s/26), `sc_16`(105s/24) — Dân tị nạn tràn về (Bà Tám, Cô Tư, Bà Bảy sẻ chia); **Ông Tư, `tre_em_khoc_ba` gọi `"ba"`, `me_ngheo_doi_khat` nhường cơm chết đói**; `dua_tre_luu_lac` tắt thở trên tay cha |
| Phần I | Hồi II (`20`) | `ep_005` | `sc_17` – `sc_19` | `28:25 – 33:35` | `310s` | `71` | `sc_17`(110s/25), `sc_18`(95s/22), `sc_19`(105s/24) — **Gióng lặng nhìn thương mẹ nhịn ăn mà chưa giúp được**; đêm mài dao; **cưỡng ép nộp thêm gạo -> Gióng & dân chúng vùng lên phản kháng** |
| **Cộng Hồi II** | **`t=20`** | **3 Tập** | **`sc_11`–`sc_19`** | **`16:50 – 33:35`** | **`1.005s`** | **`228`** | **9 cảnh: tội ác quan huyện, nạn đói xé lòng, thương mẹ & vùng lên** |
| Phần I | Hồi III (`30`) | `ep_006` | `sc_20` – `sc_22` | `33:35 – 38:35` | `300s` | `68` | `sc_20`(115s/26), `sc_21`(90s/20), `sc_22`(95s/22) — **Quan Huyện trốn trong nhà, Gióng phát lúa, hắn xin tha nhưng thầm âm mưu giết cả nhà Gióng & `dân đen`**; Sen buộc vải đỏ cổ tay trái Gióng; lò rèn & 15 bạn tập luyện |
| Phần I | Hồi III (`30`) | `ep_007` | `sc_23` – `sc_25` | `38:35 – 43:45` | `310s` | `71` | `sc_23`(100s/23), `sc_24`(110s/25), `sc_25`(100s/23) — **3 trận phục kích đoạt lương & vũ khí** (trạm gác đêm, đoàn xe hẻm đá, kho bến sông tiếp gạo cho dân & lò rèn rực đỏ) |
| Phần I | Hồi III (`30`) | `ep_008` | `sc_26` – `sc_28` | `43:45 – 49:35` | `350s` | `80` | `sc_26`(105s/24), `sc_27`(130s/30), `sc_28`(115s/26) — `tuong_dich` kéo quân đánh Phù Đổng; trận càn giữ làng; **lò máu sau trận càn: toàn bộ đều là dân chúng thường dân đồng loạt theo Gióng** |
| Phần I | Hồi III (`30–40`) | `ep_009` | `sc_29` – `sc_30` | `49:35 – 53:15` | `220s` | `49` | `sc_29`(115s/26), `sc_30`(105s/23) — Đối chất giữa tro tàn (Quan Huyện nuôi sâu mối thù); `me_giong` (tóc điểm vài sợi bạc) cùng Bà Tám, Cô Tư, Bà Bảy tiễn đoàn dân chúng lên núi |
| **Cộng Hồi III** | **`t=30..40`** | **4 Tập** | **`sc_20`–`sc_30`** | **`33:35 – 53:15`** | **`1.180s`** | **`268`** | **11 cảnh: phát lúa, 3 trận phục kích lương-khí, trận càn & dân chúng lên núi** |
| Phần I | Hồi IV (`40`) | `ep_010` | `sc_31` – `sc_33` | `53:15 – 58:35` | `320s` | `73` | `sc_31`(110s/25), `sc_32`(95s/22), `sc_33`(115s/26) — Hành quân núi Sóc; nha trấn & `quan_tham_lieu` gạt lời cầu viện; phục kích khe núi thắng tiên phong địch |
| Phần I | Hồi IV (`40`) | `ep_011` | `sc_34` – `sc_35` | `58:35 – 62:25` | `230s` | `52` | `sc_34`(115s/26), `sc_35`(115s/26) — `tuong_dich` siết vòng vây (`peer_09_loc` trúng tên độc); đêm vòng vây đuốc đỏ bốn bề |
| Phần I | Hồi IV (`40–50`) | `ep_012` | `sc_36` – `sc_37` | `62:25 – 66:30` | `245s` | `56` | `sc_36`(125s/28), `sc_37`(120s/28) — Biển lửa rừng thông (`peer_09_loc` hy sinh); **hội ý cởi giáp dồn bọc cho Gióng & `chien_ma`, Long buộc băng đỏ vào thương, chia 2 đội hình phá vây** |
| **Cộng Hồi IV** | **`t=40..50`** | **3 Tập** | **`sc_31`–`sc_37`** | **`53:15 – 66:30`** | **`795s`** | **`181`** | **7 cảnh: hành quân, nha trấn quan liêu, vòng vây lửa & dồn giáp** |
| Phần I | Hồi V (`50`) | `ep_013` | `sc_38` – `sc_39` | `66:30 – 70:40` | `250s` | `56` | `sc_38`(125s/28), `sc_39`(125s/28) — **Phá vây #1 (A–B):** Mở đường cho Hải với thương vong nặng (`Khánh, Cường, Dũng, Đạt, Vinh` hy sinh; Hải nhận vết thương trán & vai trái thoát vòng) |
| Phần I | Hồi V (`50`) | `ep_014` | `sc_40` – `sc_41` | `70:40 – 75:00` | `260s` | `60` | `sc_40`(130s/30), `sc_41`(130s/30) — **Phá vây #2 (A–B):** Bị vây đốt trên núi — **đông đảo NPC dân làng phản kháng & hy sinh lớn (`2 người cha`, `Sơn, Phúc, Thịnh, Long, Thành` tử trận)**, số ít sống sót rút lên triền tây |
| Phần I | Hồi V (`50`) | `ep_015` | `sc_42` – `sc_43` | `75:00 – 79:10` | `250s` | `57` | `sc_42`(130s/30), `sc_43`(120s/27) — Hùng, Tuấn, Út Bình cản đao trong lửa giữ bước cuối; rìa rừng cháy Gióng ép Hải chạy về sông Đuống gọi viện binh |
| Phần I | Hồi V (`60`) | `ep_016` | `sc_44` – `sc_46` | `79:10 – 85:40` | `390s` | `88` | `sc_44`(110s/25), `sc_45`(140s/32), `sc_46`(140s/31) — Hải bơi sông Đuống gặp `tuong_trieu_dinh`; Gióng hứng mưa tên & dân binh chứng kiến "ngựa lửa" từ xa; **tàn quân dân binh cảm tử lao lên & cơn thịnh nộ trả thù của Gióng** |
| **Cộng Hồi V** | **`t=50..60`** | **4 Tập** | **`sc_38`–`sc_46`** | **`66:30 – 85:40`** | **`1.150s`** | **`261`** | **9 cảnh: 2 đợt phá vây khốc liệt, Hải bơi sông & cảm tử trả thù** |
| Phần I | Hồi VI (`60`) | `ep_017` | `sc_47` – `sc_49` | `85:40 – 90:35` | `295s` | `68` | `sc_47`(100s/23), `sc_48`(100s/23), `sc_49`(95s/22) — Đâm xuyên kẽ giáp; **gãy tay phải & chặt đứt chân trái** (waist-up lock); phóng dao rách má `tuong_dich` |
| Phần I | Hồi VI (`60`) | `ep_018` | `sc_50` – `sc_51` | `90:35 – 94:35` | `240s` | `55` | `sc_50`(140s/32), `sc_51`(100s/23) — Cắn cổ `tuong_dich` tới chết; đại quân Triều Đình vượt sông Đuống dọn sạch tàn quân |
| Phần I | Hồi VI (`60`) | `ep_019` | `sc_52` – `sc_53` | `94:35 – 99:00` | `265s` | `59` | `sc_52`(145s/33), `sc_53`(120s/26) — Trăng trối chôn tro gốc đa & giấu mẹ, `chien_ma` gục chết hẳn, flashback 15 bạn & mẹ; **đại điện xử án vạch trần âm mưu giết cả nhà Gióng & dân đen của `quan_dia_phuong` + trị tội `quan_tham_lieu`** |
| **Cộng Hồi VI** | **`t=60`** | **3 Tập** | **`sc_47`–`sc_53`** | **`85:40 – 99:00`** | **`800s`** | **`182`** | **7 cảnh: quyết đấu tàn phế, đại thắng, di ngôn & pháp trị** |
| **CỘNG PHẦN I** | **6 Hồi** | **19 Tập** | **`sc_01`–`sc_53`** | **`00:00 – 99:00`** | **`5.940s`** | **`1.350`** | **19 Tập / 53 Cảnh (99 phút 00 giây) — Tuổi thơ, chính truyện & chiến trận** |
| Phần II | Hồi VII (`70–72`) | `ep_020` | `sc_54` – `sc_55` | `99:00 – 103:40` | `280s` | `64` | `sc_54`(145s/33, `t=70`), `sc_55`(135s/31, `t=72`) — Hải (`scarred`) báo tin `"ngựa lửa về trời"` & chôn tro dưới gốc đa; sứ giả tặng quà, **tóc mẹ bạc nửa đầu sau 1 đêm** |
| Phần II | Hồi VII (`72`) | `ep_021` | `sc_56` – `sc_57` | `103:40 – 108:10` | `270s` | `62` | `sc_56`(135s/31), `sc_57`(135s/31) — Làm đồng, **2 chén cơm**, Bà Tám/Cô Tư/Bà Bảy thăm, mẹ khóc thầm sau cánh cửa bếp; chiều đợi dưới cây tán rộng & Sen thăm đều 1–2 tháng đầu |
| Phần II | Hồi VII (`72`) | `ep_022` | `sc_58` – `sc_59` | `108:10 – 112:40` | `270s` | `60` | `sc_58`(135s/30 câm), `sc_59`(135s/30) — **CẢNH CÂM:** Hồn Gióng (`no_physical_interaction=True`) theo mẹ & hồi tưởng tuổi thơ; Sen thăm thưa dần, bà Đỗ bắt đầu ho khan & hồn Gióng ngồi buồn |
| Phần II | Hồi VII (`75`) | `ep_023` | `sc_60` – `sc_61` | `112:40 – 117:10` | `270s` | `61` | `sc_60`(145s/33), `sc_61`(125s/28) — **1 năm sau:** đám cưới Sen linh đình (`co_gai_bride` chỉ mặc đúng cảnh này), mẹ chúc phúc; **sang năm thứ 2 bà Đỗ ho nhiều yếu dần, nhìn trẻ con thanh bình nô đùa mà lặng lẽ vui trong lòng** |
| Phần II | Hồi VII (`80`) | `ep_024` | `sc_62` – `sc_64` | `117:10 – 124:00` | `410s` | `94` | `sc_62`(140s/32), `sc_63`(140s/32), `sc_64`(130s/30) — **Tròn 2 năm sau:** sức cạn, mẹ lặng lẽ không lẩm bẩm mặc áo đẹp ra chờ & thấy Gióng dắt ngựa về đón; sáng hôm sau mẹ mất với nụ cười & cây héo rũ; **dân làng lập đền thờ `"vì thấy linh"`** |
| **CỘNG PHẦN II** | **1 Hồi** | **5 Tập** | **`sc_54`–`sc_64`** | **`99:00 – 124:00`** | **`1.500s`** | **`341`** | **5 Tập / 11 Cảnh (25 phút 00 giây) — Hậu chiến & đoạn kết của Mẹ** |
| **TỔNG TOÀN PHIM** | **7 Hồi** | **24 Tập** | **64 Cảnh** | **`00:00 – 124:00`** | **`7.440s`** | **`1.691`** | **Khớp tuyệt đối 124 Phút = 7.440s = 1.691 shots (`4.400s/shot`)** |

---

## 5. Dự Toán Tài Nguyên Thực Tế (Credit, GPU, Ổ Đĩa & Thời Gian Sản Xuất 124 Phút `1080p24`)

### 5.1 Dự Toán Credit Google Flow (`FlowAccountLedger`)
- **Giai đoạn 1 (`Nano Banana 2.1` `Create Image`):** Khóa Sub-Zone plates & Tripod Master Camera Setups — **`0 credits`**.
- **Giai đoạn 2 (`Veo 3.1` `Frames to Video` `Start+End Frame`):** **`1.691 shots`** (`1.350 shots` Phần I + `341 shots` Phần II).
- **Hệ số tạo lại (`retake_factor`):** `1.25x – 1.35x` nhờ `SceneFloorplan` 180 độ, `DialoguePromptMode.closeup_only`, `listener_reaction` khóa môi tĩnh, `validate-continuity` và `repair-shot`.
  - Tổng lượt gọi sinh video dự kiến: `1.691 × 1.25 = 2.114` lượt đến `1.691 × 1.35 = 2.283` lượt.

| Phương án cấu hình tài khoản (`/u/0..u/9`) | Đơn giá mỗi shot (`Frames to Video` / `omni_flash`) | Tổng credit gốc (`1.691 shots`) | Tổng credit thực tế (retake `1.25x–1.35x`) | Ghi chú vận hành |
|---|---:|---:|---:|---|
| **Phương án A — `ultra_priority` thuần** | `5 credits/shot` | `8.455 credits` | **`10.569 – 11.415 credits`** | Không watermark; `1` tài khoản Ultra (`25.000/tháng`) phủ trọn bộ phim **124 phút**. |
| **Phương án B — Kết hợp `balanced`** | `~7.5 – 10 credits/shot` | `12.683 – 16.910 credits` | **`15.853 – 22.829 credits`** | Dùng `BatchShotPlanner` xoay vòng `/u/0..u/9`, giữ ngưỡng `DEFAULT_MIN_CREDIT_THRESHOLD = 4`. |
| **Phương án C — `--offline-4gb` dự phòng** | `0 credits` (GPU cục bộ) | `0 credits` | **`0 credits`** | Chạy `sd-cli.exe` Wan2.1/FastWan2.2 Q4_K_M + RIFE `16->24fps` cho các shot ngoại cảnh/tĩnh tùy chọn. |

### 5.2 Cấu Hình Phần Cứng `RTX 3050 Ti 4GB VRAM` & Dung Lượng Ổ Đĩa
- **GPU cục bộ (`RTX 3050 Ti 4GB VRAM`):** Xử lý `h264_nvenc` `24/1 fps` qua `GPUMutex`, TTS cục bộ (`VieNeu-TTS` / `Piper/Sherpa-ONNX` / `edge_tts` + NumPy Hann WSOLA — **cấm auto-download model > 300 MB**, cấm `cv2`/`scipy`), hòa âm dân gian 4 lớp, `OpticalVfxCompositor` và `check_anatomy_3layer` (`<= 50 MB`).
- **Dung lượng đĩa (`1080p24`, 24 tập, `7.440s`):**
  - Toàn bộ 24 tập + raw clips + `normalized_shots/` (`<= 1.5 GiB` LRU) + 4 stems âm thanh + `ThanhGiong_124m_Master.mp4` (`~4.6 – 6.0 GiB` ở `24fps`) ước tính **`~23 – 36 GiB`** trên `--data-root "D:\AI\MakingMovieData"`.

### 5.3 Thời Gian Sản Xuất Theo Giai Đoạn (`~5 – 7 Ngày Làm Việc`)
1. **Giai đoạn 1 (`1–2 ngày`):** Soạn Pass 1–3 cho **24 tập (`7.440s`, `64 cảnh`, `zero_narrator_mode=True`)**, kiểm định tính nhất quán C1–C5 (`--validate-continuity --strict-continuity`), safety lint và `--lock-pass`.
2. **Giai đoạn 2 (`4–6 giờ`):** Sinh **34 chân dung/Passport không chữ UI** + `Squad_Card_A_young_child..D_young_child` + `Squad_Card_A_child..D_child` + `Squad_Card_A..D` + **13 `LocationEpoch`** Sub-Zones, tổng hợp thoại miền Bắc đa nhân vật (`VieNeu-TTS` + `Piper/Sherpa-ONNX`, 5 mốc giọng Gióng, 4 mốc giọng Mẹ Gióng, giọng Sen `bac_sen_co_gai`) và lưu trạng thái (`lưu cảnh, lưu giọng, lưu tuổi`).
3. **Giai đoạn 3 (`1–2 giờ`):** Pilot `ep_001` (`sc_01`–`sc_03`), `sc_50`, `sc_58` ở `720p24`/`1080p24` kiểm tra cầu nối nhân quả `Start+End Frame`, `0` khung đóng băng đuôi, `no_physical_interaction=True` và `EQUINE_ANATOMY_GUARD`.
4. **Giai đoạn 4–5 (`~32 – 46 giờ` chạy máy chia phiên):** Render 19 tập Phần I (`1.350 shots`) và 5 tập Phần II (`341 shots`) qua `--validate-continuity --resolution 1080p24`.
5. **Giai đoạn 6 (`2.5 – 4 giờ`):** `repair-shot` phẫu thuật điểm lỗi nhỏ và `stitch-marathon` xuất **`ThanhGiong_124m_Master.mp4`**.

---

## 6. Quy Trình 6 Bước Vận Hành Thực Tế Từ Kịch Bản Đến Bản Phim 124 Phút (`1080p24`)

```text
Bước 1: Nạp Style Bank & Khởi Tạo Dự Án (124 Phút / 7.440s / 1080p24 / Giọng Miền Bắc / Không Dẫn Chuyện)
  └─> analyze-ref --video-type historical_vn_ancient
  └─> init-project --slug thanh_giong_90m --resolution 1080p24 --voice-region bac --dialogue-mode closeup_only

Bước 2: Soạn Kịch Bản Pass 1–3 (24 Tập / 64 Cảnh / zero_narrator_mode=True) & Kiểm Tra Nhất Quán C1–C5
  └─> plan-episode --slug thanh_giong_90m --episodes 24 --target-runtime 7440 --pass 1 --validate-continuity
  └─> plan-episode --slug thanh_giong_90m --episodes 24 --pass 23 --validate-continuity --strict-continuity

Bước 3: Cổng Duyệt Kịch Bản Của Người Dùng -> Khóa Tổng
  └─> Kiểm tra 04_ & 05_ đạt 100% khớp 64 cảnh, 0 dẫn chuyện, không nhảy cảnh, khóa Master Script Lock

Bước 4: Lập Shot (Pass 4), Khóa Tripod Setups (Stage 1) & Tổng Hợp Âm Thanh Dân Gian 4 Lớp
  └─> plan-episode --slug thanh_giong_90m --episodes 24 --pass 4 --validate-continuity
  └─> Kiểm tra 5 mốc giọng Gióng, giọng Sen (bac_sen_co_gai), 4 mốc giọng Mẹ Gióng & StoryMemory

Bước 5: Render Stage 2 (Frames to Video Start+End Frame) Từng Tập Ở Chuẩn 1080p24
  └─> render-episode --slug thanh_giong_90m --episode 1 --resolution 1080p24 --pause-at-keyframes --validate-continuity
  └─> render-episode --slug thanh_giong_90m --episode 1..24 --resolution 1080p24 --validate-continuity

Bước 6: Sửa Điểm (repair-shot) & Ghép Master 124 Phút
  └─> stitch-marathon --slug thanh_giong_90m --episodes 1..24 --out ThanhGiong_124m_Master.mp4
```
