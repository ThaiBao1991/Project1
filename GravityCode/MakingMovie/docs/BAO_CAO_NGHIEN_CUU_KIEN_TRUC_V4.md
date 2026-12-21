# Báo Cáo Nghiên Cứu & Kiến Trúc Nâng Cấp MakingMovie Studio V4

**Ngày lập báo cáo:** 2026-12-06  
**Phạm vi:** Nghiên cứu cơ chế Google Flow, chiến lược tiết kiệm & điều phối credit đa profile/tài khoản, tách âm thanh gốc & lồng tiếng Việt Bắc–Trung–Nam offline, phân tích lỗi quay lưng & dính chùm khái niệm trên `Harvested_Edge_Clip.mp4`, và đề xuất kiến trúc MakingMovie Studio V4.  
**Môi trường phần cứng mục tiêu:** Windows 11, GPU NVIDIA RTX 3050 Ti Laptop (`4 GB VRAM`), ổ `C:` còn ~`10.1–10.3 GiB`, ổ `D:` còn ~`11.3–11.5 GiB`.

---

## Tóm Tắt Điều Hành (Executive Summary)

| Câu hỏi | Kết luận cốt lõi | Tác động kiến trúc V4 |
|---|---|---|
| **1. Chèn giọng đọc & phụ đề tiếng Việt có tốn credit Flow?** | **KHÔNG (0 credit Google Flow)**. Giọng TTS Việt + BGM/SFX + `.srt`/`.ass` trộn hoàn toàn offline qua FFmpeg. | Tách biệt `raw_flow_audio` (AAC gốc từ Flow) khỏi `voice_only` (TTS Việt), `bgm`, và `mix` cuối. |
| **2. Free (50/ngày, watermark) vs Ultra (25,023/tháng, tắt watermark)** | Free bị ép `"Visible watermarking"` theo vùng & reset theo ngày (`50`/ngày, ~4–5 clip ngắn/ngày); Ultra không watermark & có pool tháng lớn (`10,000–25,000+`). | `FlowAccountLedger` + `BatchShotPlanner`: tối đa 10 tài khoản (`/u/0`..`/u/9`) × nhiều Edge profile (`slot_1..slot_N`), bỏ qua tài khoản còn `<= 3–4` credit, ưu tiên Ultra hoặc xoay vòng Free kèm cảnh báo watermark. |
| **3. Chi phí credit lip-sync tiếng Việt & offline 4GB VRAM** | Google Flow tính phí **theo lượt tạo / model / thời lượng**, không thu thêm phí theo ngôn ngữ; nhưng lời thoại Việt trong prompt dễ gây phát âm sai/hỏng khẩu hình → tốn gấp 2–3× credit do retake. | `DialoguePromptMode` (`closeup_only` mặc định, `always_silent`, `all_visible_speakers`); chỉ bật thoại Việt trong prompt Flow khi cận cảnh người nói. Offline 4GB VRAM chỉ khả thi với `Wav2Lip` / `MuseTalk --use_float16`; `LatentSync` & `Hallo` bị OOM (**không tự động tải weights**). |
| **4. Vì sao `Harvested_Edge_Clip.mp4` quay lưng lại trăng & dính chùm rồng-phượng?** | Template `DIALOGUE_SPEAKING` ép góc chính diện `0°` đè lên mô tả `"nhìn lên vầng trăng đỏ"`; cụm `"dragon-and-phoenix carved pillars"` gây cross-attention bleed thành quái thú rồng có cánh phượng. | Bổ sung `prompt_director.py` với `resolve_spatial_blocking` (khung hình 3/4 nghiêng / qua vai OTS) và `separate_paired_concepts` (tách cột trái rồng không cánh, cột phải phượng có lông vũ). |
| **5. TTS tiếng Việt offline hỗ trợ Bắc–Trung–Nam, độ tuổi & giới tính** | `VieNeu-TTS` (23–25 preset Bắc/Trung/Nam, ONNX/GGUF CPU) & `sherpa-onnx` (`vi_VN-vais1000-medium` ~63 MB đã cài sẵn) + `edge-tts` fallback online. | Bổ sung danh mục `VoiceProfile` theo 3 miền (`bac`, `trung`, `nam`) × giới tính × độ tuổi, không tự động tải model nặng `> 300 MB`. |

---

## Câu Hỏi 1: Chèn Giọng Đọc & Phụ Đề Tiếng Việt Có Tốn Credit Google Flow Không?

### 1.1 Kết luận trực tiếp: **0 Credit Google Flow**
Google Flow (`labs.google/fx/tools/flow` / `flow.google.com`) chỉ trừ credit khi người dùng **khởi tạo tác vụ sinh video hoặc ảnh trên máy chủ Google** (ví dụ `Omni Flash`, `Veo 3.1 Lite`, `Veo 3.1 Quality`). Toàn bộ công đoạn sau khi tải file `.mp4` từ Flow về máy local gồm:
- Sinh giọng đọc tiếng Việt (`audio_engine.py`: `edge-tts`, `sherpa-onnx`, `VieNeu-TTS` ONNX, hoặc `offline_cadence_wav`),
- Tạo nhạc nền BGM & hiệu ứng SFX (`synthesize_procedural_bgm`, `synthesize_procedural_sfx`),
- Đóng gói phụ đề `.srt` / `.ass` (`subtitle_engine.py`),
- Trộn âm thanh (`sidechaincompress` + `amix` + `alimiter`) và ghép video (`render_pipeline.py` qua FFmpeg / `h264_nvenc`),

đều chạy **100% cục bộ trên máy**, tiêu tốn **0 credit Google Flow**.

### 1.2 Bằng chứng thực nghiệm từ clip đã thu hoạch (`D:\AI\MakingMovieData\thu_nghiem_online_v3\`)
Kết quả kiểm tra `ffprobe` trên 2 clip thật từ phiên chạy online V3.1 cho thấy:
1. `episodes/ep_001/shots/scene_001_shot_01.mp4`:
   - Video: `1280x720 @ 24fps`, thời lượng `5.00s`, codec `H.264 High` (`ISO Media file produced by Google Inc.`).
   - Audio gốc từ Flow: `AAC 48000 Hz stereo`, thời lượng `5.035s`.
2. `Harvested_Edge_Clip.mp4`:
   - Video: `1280x720 @ 24fps`, thời lượng `4.00s`, codec `H.264 High`.
   - Audio gốc từ Flow: `AAC 48000 Hz stereo`, thời lượng `4.032s`.

**Phát hiện quan trọng trong V3:** Trước đây hàm `_normalize_shot_clip_1x` trong `render_pipeline.py` sử dụng cờ `-an`, làm **mất hoàn toàn track âm thanh gốc (tiếng gió, bước chân, khí thế môi trường) do Google Flow tạo ra**. Trong kiến trúc V4, `MakingMovie Studio` tách riêng 4 thành phần âm thanh trong `<ep_dir>/audio/`:
- `<ep_code>_raw_flow_audio.m4a`: track âm thanh gốc tách ra từ các clip Flow (được căn chỉnh khớp từng khung hình theo `shot_dur_exact`).
- `<ep_code>_voice_only.m4a`: track giọng lồng tiếng tiếng Việt thuần túy (tiện để hậu kỳ hoặc đổi giọng vùng miền không cần render lại video).
- `bgm_<ep_code>.wav`: nhạc nền procedural hoặc nhạc tự chọn.
- `<ep_code>_mix.m4a`: bản phối hoàn chỉnh cuối cùng (có thể trộn thêm một phần âm nền `raw_flow_audio` khi người dùng bật `preserve_raw_flow_audio=True`).

---

## Câu Hỏi 2: Cơ Chế Tài Khoản Free (50 Credit/Ngày) vs Google AI Ultra (25,023 Credit/Tháng) & Chiến Lược Tách/Gộp Batch

### 2.1 So sánh thông số thực tế từ ảnh chụp tài khoản người dùng & tài liệu Google Flow
| Tiêu chí | Tài khoản Free (Google Flow) | Tài khoản Google AI Ultra |
|---|---|---|
| **Hạn mức credit ghi nhận** | **50 credit / ngày** (reset theo chu kỳ ngày, không cộng dồn sang ngày hôm sau) | **25,023 credit** hiển thị trên tài khoản chính (chu kỳ tháng `10,000–25,000+` credit/tháng) |
| **Cơ chế reset** | Hàng ngày (`daily`, mất phần dư chưa dùng khi sang ngày mới) | Hàng tháng (`monthly` theo ngày gia hạn gói) |
| **Watermark** | Bắt buộc bật **`"Visible watermarking"`** theo chính sách khu vực (không tắt được ở UI) | Cho phép **TẮT watermark** (`watermark_forced=False`, clip xuất ra sạch hoàn toàn) |
| **Chuyển tài khoản trên trình duyệt** | Menu `"Switch account"` (`/u/0`, `/u/1`, ...) ngay trong 1 Edge profile | Menu `"Chuyển đổi tài khoản"` (`/u/0`, `/u/1`, ...) |
| **Chi phí quy đổi theo model** | ~`10–12` credit/clip ngắn (`Omni Flash` / `Veo 3.1 Lite` 5s) → tối đa **~4 clip/ngày** (dư ~2–10 credit lẻ) | Được ưu đãi giảm 50% ở nhiều tier chuẩn (`Veo Lite` 5 credit vs 10; `Omni Flash` ~5–6/clip) → **hàng nghìn clip/tháng** |

### 2.2 Tại sao không nên đăng xuất / đăng nhập lại liên tục?
1. Đăng xuất/đăng nhập Google liên tục kích hoạt kiểm tra bảo mật (2FA, CAPTCHA, khóa phiên tạm thời).
2. Google hỗ trợ tối đa **~10 phiên Google đồng thời trong 1 profile trình duyệt** thông qua URL `/u/<index>` (`authuser_index = 0..9`) hoặc nút `"Switch account"` / `"Chuyển đổi tài khoản"`.
3. Khi 1 Edge profile (`slot_1`) đạt ngưỡng ~10 tài khoản, ta mở rộng theo **chiều ngang** bằng Edge profile độc lập thứ 2, thứ 3 (`slot_2`, `slot_3`, ... tại `<data_root>/FlowBrowserProfiles/slot_<N>`). Tổng năng lực lý thuyết: `N_profiles × 10 accounts`.

### 2.3 Kiến trúc Điều Phối Đa Profile × Đa Tài Khoản (`FlowAccountLedger` + `BatchShotPlanner`)
1. **Theo dõi trạng thái chi tiết từng cặp `(slot_id, authuser_index)`** (`account_id = "slot_1:u0"`):
   - Lưu `remaining_credits`, `reset_period` (`daily` / `monthly`), `reset_at_iso` (UTC), `watermark_forced`, `min_credit_threshold` (mặc định `4`, tức tài khoản còn `<= 4` credit — ví dụ còn `2–3` credit lẻ — sẽ **tự động bỏ qua** vì không đủ tạo 1 shot).
   - **Bảo mật tuyệt đối:** `accounts_ledger.json` chỉ lưu metadata & số dư credit; **tuyệt đối không lưu** mật khẩu, cookie hay token.
2. **Hai chính sách chọn tài khoản (`FlowPoolPolicy`):**
   - `ultra_priority` *(mặc định sản xuất)*: Luôn dùng tài khoản Ultra/Pro không watermark trước. Chỉ chuyển sang Free nếu người dùng bật rõ `allow_watermarked_free=True`, đồng thời phát cảnh báo `VISIBLE_WATERMARK_WARNING`.
   - `free_pool` *(chạy nháp/tiết kiệm)*: Xoay vòng lần lượt `u/0..u/9` qua các Edge profile (`slot_1..slot_N`), luôn ghi cảnh báo rõ ràng video xuất ra có watermark bắt buộc.
3. **Tách shot theo lô & ghép mượt (`BatchShotPlanner`):**
   - Một tập phim (ví dụ 24 shots) được chia thành các lô (batch) vừa đúng số credit khả dụng của từng tài khoản (ví dụ `u/0` làm shot 1–4, `u/1` làm shot 5–8...), giữ nguyên chỉ số `shot_index` và metadata `chain_from_prev_last_frame`.
   - **Giao thức chuyển `/u/<index>` an toàn đồng thời:** Chuyển tài khoản chỉ diễn ra khi slot đang rảnh (hoặc qua job `switch_account` có grace window `switching_until <= 25s`), kèm affinity `target_authuser_index` để việc reload trang `/u/<index>` không kích hoạt nhầm bộ thu hồi job mồ côi.
   - Mọi shot hoàn thành được lưu vĩnh viễn tại `<ep_dir>/shots/<shot_id>.mp4`; khi đủ tất cả shot, `render_pipeline.py` chuẩn hóa khung hình `1.0x` và ghép liền mạch thành 1 file `Episode_XXX.mp4`.

---

## Câu Hỏi 3: Chi Phí Credit Lip-Sync Tiếng Việt Trên Google Flow, Cách Tiết Kiệm Credit & Đánh Giá Lip-Sync Offline (4GB VRAM)

### 3.1 Thực tế tính phí của Google Flow với thoại tiếng Việt
- **Google Flow KHÔNG thu phụ phí theo ngôn ngữ.** Một clip `5s` dùng `Omni Flash` hoặc `Veo` có lời thoại tiếng Việt trong prompt tiêu tốn **cùng mức credit niêm yết** với clip im lặng hoặc clip tiếng Anh cùng model và thời lượng.
- **Tuy nhiên, chi phí THỰC TẾ lại tăng gấp 2–3 lần nếu lạm dụng lời thoại tiếng Việt trong prompt** vì 3 lý do:
  1. Model tạo video của Google được tối ưu chủ yếu cho tiếng Anh/phát âm phổ thông; khi chèn câu tiếng Việt dài nhiều dấu thanh vào prompt, nhân vật dễ phát âm méo tiếng, sai khẩu hình hoặc tự động chèn phụ đề rác lên khung hình.
  2. Khẩu hình đóng/mở lệch nhịp so với file TTS tiếng Việt bên ngoài khiến bạn phải bấm tạo lại (`retake`), làm tổng credit đốt thực tế tăng `200%–300%`.
  3. Khi nhân vật quay lưng, đứng xa toàn cảnh, hoặc giọng dẫn chuyện (`Narrator`) đang đọc, việc yêu cầu Flow "nói thành tiếng" vừa vô nghĩa về thị giác vừa làm model rối biểu cảm khuôn mặt.

### 3.2 Chiến lược 3 tầng giúp giảm tối đa credit lip-sync mà vẫn tự nhiên
1. **Chế độ mặc định `DialoguePromptMode.CLOSEUP_ONLY` (tiết kiệm ~65–75% lượt ép thoại):**
   - Với shot `Narrator` (`offscreen_narration`), cảnh rộng (`ENVIRONMENT_DYNAMIC` / `cutaway_action`), hoặc cảnh hành động (`CHARACTER_ACTION` / `silent_acting`): Prompt Flow giữ chế độ **diễn xuất im lặng, khép môi tự nhiên**, lồng giọng TTS tiếng Việt cục bộ ở ngoài với **0 credit phát sinh**.
   - Chỉ khi shot là `DIALOGUE_SPEAKING` **và** nhân vật nói xuất hiện cận cảnh/trung cận trên khung hình (`blocking_mode = "closeup_lipsync"`), `ShotDirector` mới chèn gợi ý khẩu hình tiếng Việt ngắn gọn (`spoken_in_flow_prompt=True`) và **gỡ bỏ** câu `"silent expressive acting"` để tránh xung đột prompt.
2. **Chế độ `ALWAYS_SILENT` (tiết kiệm tuyệt đối):** 100% cảnh giữ diễn xuất biểu cảm khép môi, phù hợp phim tiên hiệp thiên về dẫn chuyện sử thi hoặc khi muốn hậu kỳ lip-sync offline riêng cho vài shot cận.
3. **Cache từng shot (`<ep_dir>/shots/<shot_id>.mp4`) & Preview 1-shot (`--max-shots 1`):** Cho phép kiểm tra chất lượng trước khi chạy cả tập, tuyệt đối không render lại những shot đã đạt chuẩn.

### 3.3 Đánh giá các repo GitHub Lip-Sync Offline trên GPU 4GB VRAM (RTX 3050 Ti) & ~10–11 GiB trống
> **Nguyên tắc an toàn hệ thống:** MakingMovie Studio V4 **KHÔNG tự động tải** bộ trọng số lip-sync nhiều GB (`LatentSync`, `Hallo`, `MuseTalk`) nhằm bảo vệ ổ `C:` (~10.1 GiB) và `D:` (~11.3 GiB). Bảng dưới đây phục vụ đánh giá kỹ thuật khi người dùng muốn cài thủ công cho riêng các cảnh cận mặt:

| Repo GitHub | Kiến trúc | VRAM yêu cầu | Khả thi trên 4GB VRAM (3050 Ti) | Dung lượng weights & Nhận xét |
|---|---|---|---|---|
| **[Rudrabha/Wav2Lip](https://github.com/Rudrabha/Wav2Lip)** | CNN Encoder–Decoder + Lip-Sync Discriminator | `~1.5 – 3.0 GB` | **Khả thi tốt** | Nhẹ (~`150–400 MB` checkpoint), chạy nhanh, nhưng vùng miệng hơi mờ ở độ phân giải HD nếu không ghép face-restoration (`GFPGAN`/`CodeFormer`). |
| **[TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk)** | Latent-space inpainting (SD v1.5 VAE + UNet + Whisper) | `~3.5 – 4.0 GB` (FP16) | **Khả thi có điều kiện** | Repo ghi nhận chạy được trên RTX 3050 Ti 4GB khi bật `--use_float16` (~5 phút cho clip 8s), nhưng cần tải tổng cộng **~2–4 GB** weights (`sd-vae`, `whisper`, `dwpose`, `musetalk`) — chật chội với ổ đĩa còn ~11 GiB. |
| **[KwaiVGI/LivePortrait](https://github.com/KwaiVGI/LivePortrait)** | Implicit keypoint warping & stitching | `~4.0 – 6.0 GB` (FP16) | **Cận biên** | Mượt cho biểu cảm đầu/mắt/môi nếu giảm batch & dùng FP16, nhưng bản gốc cần video/motion driving (phải ghép thêm audio-to-motion bridge như JoyVASA). |
| **[bytedance/LatentSync](https://github.com/bytedance/LatentSync)** | Audio-conditioned Latent Diffusion (Whisper + UNet) | `8 – 20+ GB VRAM` (tùy phiên bản 1.5/1.6) | **KHÔNG khả thi (OOM)** | Vượt xa 4GB VRAM; tổng trọng số > 5 GB. |
| **[fudan-generative-vision/hallo](https://github.com/fudan-generative-vision/hallo)** | ReferenceNet + Audio Cross-Attention Diffusion | `8 – 12+ GB VRAM` | **KHÔNG khả thi (OOM)** | Chậm và tràn VRAM trên 4GB Laptop GPU; weights > 6 GB. |

---

## Câu Hỏi 4: Phân Tích Nguyên Nhân `Harvested_Edge_Clip.mp4` Quay Lưng Lại Trăng Đỏ & Dính Chùm Rồng-Phượng — Giải Pháp GitHub

### 4.1 Điều tra chứng cứ gốc (`prompts.json` & khung hình `Harvested_Edge_Clip.mp4`)
Kiểm tra trực tiếp `D:\AI\MakingMovieData\thu_nghiem_online_v3\episodes\ep_001\Google_Flow_Pack\prompts.json` (`scene_002`) và 3 khung hình trích xuất tại `0.5s`, `2.0s`, `3.5s` cho thấy **2 lỗi gốc rễ trong tầng dựng prompt V3**:

1. **Lỗi 1 — Nhân vật quay mặt vào camera, quay lưng lại vầng trăng đỏ:**
   - Văn bản truyện (`scene_002`) viết rõ: *"Đại trưởng lão Huyền Cơ đứng trước thềm Tổ Đường, ánh mắt trầm mặc nhìn lên vầng trăng đỏ rực trên bầu trời báo hiệu đại kiếp."*
   - Thế nhưng trong `shot_director.py`, `_CAMERA_TEMPLATES["dialogue_speaking"]` lại **ép cứng** mô tả: `"Medium eye-level 50mm speaking shot... framing speaker head and upper torso"` (mặc định hướng mặt trực diện `0°` về ống kính), trong khi bối cảnh (`Setting`) lại đặt `"crimson blood moon"` ở phía sau lưng.
   - Hệ quả: Model sinh video đặt Trưởng Lão đứng quay mặt thẳng ra camera còn trăng đỏ nằm ngay sau gáy ông; tới giây `3.5s`, ông mở miệng nhìn thẳng ống kính thay vì ngước nhìn trăng.
2. **Lỗi 2 — Hai cây cột gỗ bị biến thành quái thú lai "rồng có cánh phượng":**
   - Trong `story_engine.py` (`_DEFAULT_LOCATIONS_EN["ancestral_hall"]`) và `prompts.json`, bối cảnh dùng cụm từ ghép: **`"dragon-and-phoenix carved pillars"`**.
   - Trong mô hình Diffusion / DiT, khi 2 danh từ động vật có đặc điểm giải phẫu khác nhau (`dragon` và `phoenix`) đứng sát nhau trong cùng 1 cụm bổ nghĩa cho 1 danh từ chung (`pillars`), cơ chế Cross-Attention trộn lẫn bản đồ đặc trưng (feature bleeding / concept entanglement), tạo ra cả 2 cây cột trái/phải đều khắc hình **thân rồng nhưng mọc đôi cánh lông vũ phượng hoàng**.

### 4.2 Tham chiếu các dự án GitHub giải quyết Blocking Camera & Tách Khái Niệm (Concept Separation)
| Repo GitHub | Cơ chế kỹ thuật | Ứng dụng vào MakingMovie V4 |
|---|---|---|
| **[guoyww/MotionCtrl](https://github.com/guoyww/MotionCtrl)** | Tách ma trận quỹ đạo camera (`RT`) khỏi chuyển động đối tượng | Nguyên lý tách lớp `Camera` vs `Actor Motion` vs `Gaze Target` trong `ShotDirector`. |
| **[hehao13/CameraCtrl](https://github.com/hehao13/CameraCtrl)** | Điều kiện hóa Plücker embeddings góc máy 3D chính xác | Diễn đạt góc máy tường minh (`three-quarter side profile`, `over-the-shoulder`, `foreground-left -> distant-right`). |
| **[HVision-NKU/StoryDiffusion](https://github.com/HVision-NKU/StoryDiffusion)** | Consistent Self-Attention giữ đồng nhất nhân vật qua chuỗi cảnh | Kết hợp với 7-key `visual_dna_en` trong `WorldBible` để giữ nhất quán ngoại hình qua nhiều shot. |
| **[hako-mikan/sd-webui-regional-prompter](https://github.com/hako-mikan/sd-webui-regional-prompter)** | Chia vùng không gian trái/phải/trung tâm bằng attention mask | Mô phỏng bằng ngôn ngữ phân vùng không gian tường minh (`left pillar` vs `right pillar`) trong prompt văn bản gửi Google Flow. |
| **[helblazer811/ConceptAttention](https://github.com/helblazer811/ConceptAttention)** | Cô lập cross-attention theo từng khái niệm trong DiT | Áp dụng quy tắc **phủ định chéo (mutual-exclusion guards)**: rồng phương Đông không cánh (`NO wings, NO feathers`), phượng hoàng có lông vũ (`NO dragon scales`) để triệt tiêu chimera. |

### 4.3 Giải pháp Clean-Room trong MakingMovie V4 (`prompt_director.py`)
1. **`resolve_spatial_blocking(...)`**:
   - Phân tích ngữ nghĩa Việt + Anh (`"nhìn lên"`, `"ngước nhìn"`, `"trăng"`, `"huyết nguyệt"`, `"vầng trăng đỏ"`, `"nhìn ra"`, `"cửa sổ"`, `"vực sâu"`, `"gaze up"`, `"looking at the moon"`, ...).
   - Khi phát hiện hướng nhìn tới thiên thể/cảnh xa, tự động **ghi đè góc máy chính diện** thành bố cục `3/4 side-profile` hoặc `over-the-shoulder (OTS)`: đặt nhân vật ở tiền cảnh trái, xoay 3/4 về khoảng không gian mở bên phải, ngẩng đầu nhìn thẳng về vầng trăng đỏ ở hậu cảnh phải — giữ **cả góc nghiêng biểu cảm nhân vật lẫn vầng trăng trong cùng một khung hình**, kèm ràng buộc `"NEVER face the camera directly with the moon behind the character's head"`.
2. **`separate_paired_concepts(...)`**:
   - Chuyển đổi các cụm ghép dễ bleed (`dragon-and-phoenix`, `rồng phượng`, `tiger-and-dragon` / `hổ rồng`, `sun-and-moon` / `nhật nguyệt`, `ice-and-fire` / `băng hỏa`, `sword-and-shield`, và mẫu ghép chạm khắc `"A-and-B"`) thành mô tả **tách đôi vị trí trái/phải + thuộc tính loại trừ lẫn nhau**.
   - Tích hợp đồng bộ ở cả `story_engine._enrich_scene_prompts` (làm sạch `Google_Flow_Pack/prompts.json`) và `ShotDirector` (làm sạch mọi job live gửi qua Flow Bridge).

---

## Câu Hỏi 5: Kho GitHub TTS Tiếng Việt Hỗ Trợ Offline, Giọng Bắc–Trung–Nam, Độ Tuổi & Giới Tính

### 5.1 Đánh giá các kho mã nguồn mở phù hợp giới hạn ổ `C:` (~10.1 GiB) / `D:` (~11.3 GiB)
| Repo GitHub | Offline? | Vùng miền Bắc–Trung–Nam | Độ tuổi & Giới tính | Dung lượng & Tích hợp MakingMovie V4 |
|---|---|---|---|---|
| **[pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)** | **Có** (ONNX / GGUF / CPU & GPU nhẹ) | **Hỗ trợ tốt Bắc – Trung – Nam** (bộ 23–25 giọng mẫu đa vùng miền + zero-shot voice cloning 3–5s) | **Đủ Nam/Nữ, Trẻ/Trung niên/Cao tuổi** | Trọng số nhẹ (~`150–400 MB` bản quantized/ONNX), tối ưu riêng cho tiếng Việt có dấu. V4 hỗ trợ nhận diện local checkpoint tại `<data_root>/models/vieneu_tts` khi người dùng cài đặt thủ công. |
| **[k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)** | **Có (100% C++/ONNX CPU)** | Hỗ trợ qua các model VITS/Piper nạp rời (mặc định `vi_VN-vais1000-medium` là giọng nữ chuẩn Bắc) | Biến điệu theo độ tuổi/giới tính qua tốc độ (`offline_speed`) + dịch cao độ (`offline_pitch_semitones`) | **Đã cài sẵn & chạy thật ổn định** (`~63–64 MB` tại `D:\AI\MakingMovieData\models\tts_vi`). Tốn ~0 VRAM. |
| **[rhasspy/piper](https://github.com/rhasspy/piper)** | **Có (ONNX VITS)** | Phụ thuộc dataset huấn luyện từng giọng (`vi_VN-vais1000-medium`, `vi_VN-25hours_single-low`) | Tương tự sherpa-onnx | Nền tảng nhẹ (`< 70 MB`/model), dùng chung hệ sinh thái ONNX với `sherpa-onnx`. |
| **[rany2/edge-tts](https://github.com/rany2/edge-tts)** | Không (cần Internet, không cần API key) | Hiện Microsoft chỉ cung cấp 2 giọng Việt chuẩn Bắc (`vi-VN-NamMinhNeural`, `vi-VN-HoaiMyNeural`) | Điều chỉnh giới tính (2 giọng) + độ tuổi qua `rate` & `pitch` | Dùng làm **online fallback**; khi chọn giọng Trung/Nam mà chưa cài model offline vùng miền tương ứng, hệ thống V4 tự động ghi cảnh báo trung thực vào `RenderJobResult.warnings`. |

### 5.2 Thiết kế bảng `REGIONAL_VOICE_CATALOG` trong V4
`VoiceProfile` cho phép chọn chi tiết theo 3 trục độc lập:
- **Vùng miền (`VoiceRegion`):** `bac` (Bắc), `trung` (Trung), `nam` (Nam).
- **Giới tính (`VoiceGender`):** `male` (Nam), `female` (Nữ), `neutral`.
- **Độ tuổi (`VoiceAgeGroup`):** `child` (Thiếu nhi), `young` (Trẻ), `adult` (Trung niên), `elder` (Cao tuổi).

Khi chạy offline: ưu tiên `vieneu_onnx` (nếu có model cài sẵn trong `<data_root>/models/vieneu_tts`) → `sherpa_onnx` (áp dụng định hình tốc độ & cao độ nhẹ bằng DSP/FFmpeg theo profile vùng miền/độ tuổi mà không cài thư viện nặng như `scipy`) → `offline_cadence_wav` (biến điệu tần số nền theo vùng/tuổi/giới tính).

---

## Tổng Hợp Đề Xuất Kiến Trúc MakingMovie Studio V4 (4 Trụ Cột)

1. **Quản trị Pool Tài Khoản Flow Đa Profile (`flow_account_ledger.py` + `flow_browser_launcher.py` + `flow_studio_bridge.py` + Addon MV3):**
   - Tối đa 10 tài khoản Google (`/u/0`..`/u/9`) trên mỗi Edge profile (`slot_1..slot_N`), bỏ qua tài khoản cạn credit (`<= min_credit_threshold`), tự động tách lô shot & ghép video, phân tách rõ chính sách `ultra_priority` vs `free_pool` kèm cảnh báo watermark bắt buộc.
2. **Tách Âm Thanh Gốc Flow & Lồng Tiếng Việt Đa Vùng Miền (`audio_engine.py` + `render_pipeline.py`):**
   - Trích xuất riêng `raw_flow_audio` trước khi chuẩn hóa video, tách `voice_only`, `bgm`, `mix`, và cô lập file preview (`_preview_{N}shot_`) để không ghi đè bản chính.
3. **Đạo Diễn Khung Hình Không Gian & Tách Khái Niệm + 10 Thể Loại Phim (`prompt_director.py` + `shot_director.py` + `story_engine.py` + `presets.py`):**
   - `resolve_spatial_blocking` + `separate_paired_concepts` sửa triệt để lỗi quay lưng lại trăng & cột rồng-phượng lai; bổ sung 5 preset mới (`urban_modern`, `action_martial`, `western_magic`, `mystery_detective`, `slice_of_life_healing`) nâng tổng số lên 10 thể loại sẵn dùng.
4. **Hệ Thống Sao Lưu Theo Yêu Cầu & Đồng Bộ `SharedAIHub` (`backup_manager.py` + `cli.py backup` + `app.py`):**
   - Chỉ tạo snapshot khi người dùng yêu cầu rõ ràng (`explicit_user_request=True`), tự động fail-closed nếu kiểm tra cú pháp/BOM/`ProjectLog.md < 15 KB`/bí mật không đạt, lưu dưới `backups/` kèm `manifest.json` SHA-256 và loại trừ toàn bộ `.git`, `__pycache__`, `FlowBrowserProfiles`, `D:\AI\MakingMovieData`.
