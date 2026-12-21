# QUY TRÌNH TẠO FILE KỊCH BẢN — MakingMovie Studio V5.3

> **Mục tiêu:** mỗi cảnh là **một file YAML riêng**, viết tay hoặc export từ storyboard,
> được **validate tự động trước khi render** để chặn lỗi từ sớm (thoại đặt trên shot sai
> scale, chính tả, người nói vắng mặt, giọng dẫn chuyện, cue phụ đề hỏng…).
>
> **Đọc kèm:** `docs/thanh_giong_90m/00–05` (nguyên tắc sản xuất), `docs/BAO_CAO_NGHIEN_CUU_KIEN_TRUC_V4.md`.
> **Công cụ:** `tools/kich_ban/` (`gen_scene_yaml.py`, `validate_script.py`, `report.py`).
> **Mẫu:** `docs/kich_ban/TEMPLATE_sc_XX.yaml` — ví dụ đã qua validate: `docs/kich_ban/sc_01.yaml`.

---

## 8 Bước của quy trình

### Bước 1 — Chuẩn bị dự án (mỗi dự án làm 1 lần)

```powershell
python -X utf8 cli.py init-project --slug <ten_du_an> --voice-region bac `
    --resolution 1080p24 --zero-narrator
```

- Khóa: giọng miền Bắc (`VoiceRegion.BAC`), `zero_narrator_mode=True`, fps 24.
- Đọc `docs/thanh_giong_90m/01_NGUYEN_TAC_VA_PIPELINE_KICH_BAN.md` (10 nguyên tắc)
  và tài liệu này trước khi viết chữ đầu tiên.

### Bước 2 — Đề cương & định lượng thời lượng (Pass 1 Beat Sheet)

- Phân hồi → tập → cảnh; đặt `target_duration_sec` cho từng cảnh, phân bố `scene_tier`
  (`TIER_S` / `TIER_A` / `TIER_B`).
- Chốt `timeline_tick` của từng cảnh (12 mốc: 5 → 8 → 10 → 20 → 30 → 40 → 50 → 60 → 70 → 72 → 75 → 80).
- **Chưa render, chưa sinh ảnh ở bước này.**

### Bước 3 — Viết kịch bản thành file YAML từng cảnh

Mỗi cảnh **một file** `docs/kich_ban/sc_NN.yaml`.

```powershell
# a) Tạo file mới từ template (ép scene_id / scene_index tự động)
python -X utf8 tools/kich_ban/gen_scene_yaml.py --new sc_07 --out docs/kich_ban/

# b) Hoặc export cảnh có sẵn từ storyboard.json
python -X utf8 tools/kich_ban/gen_scene_yaml.py --from-storyboard `
    "D:\AI\MakingMovieData\thanh_giong_90m\episodes\ep_001\storyboard.json" `
    --scene sc_03 --out docs/kich_ban/
```

Quy tắc viết tay (bắt buộc):

| Trường | Quy tắc |
|---|---|
| `narration_text` | **luôn rỗng** — V4.0 không người dẫn chuyện |
| `characters_present` | đủ mọi người có thoại hoặc hành động (Rule C1) |
| `dialogue_turns[].speaker_id` | phải nằm trong `characters_present` |
| `shots[].setup_id` | phải trỏ tới `camera_setups` có thật |
| shot thoại | `shot_type: dialogue_speaking` + setup **CU/OTS/MCU thấy người nói** (A1) |
| shot nghe | `blocking_mode: listener_reaction` (chỉ dùng khi turns khác đã có shot cận) |
| `dialogue_text` | tiếng Việt có dấu, không từ lóng (`ko`, `dc`, `vs`…), không xuống dòng |
| `duration_sec` của shot | 3.5–4.9s (chuẩn Flow an toàn ≤ 4.90s) |

### Bước 4 — Validate từng cảnh, sửa đến khi 0 error

```powershell
python -X utf8 tools/kich_ban/validate_script.py docs/kich_ban/*.yaml
python -X utf8 tools/kich_ban/validate_script.py --json docs/kich_ban/sc_01.yaml
```

Kiểm tra tự động (mã lỗi exit: `0` = đạt, `1` = có error, `2` = lỗi cú pháp file):

1. YAML parse được và nạp vào `SceneSpec` (schema).
2. Không có giọng dẫn chuyện (zero-narrator).
3. Speaker có mặt trong `characters_present` (Rule C1), `shot.setup_id` tồn tại, `shot_id` không trùng.
4. **Spellcheck tiếng Việt** (A6): từ lóng, thiếu dấu, khoảng trắng/dấu câu.
5. **Rubric thoại** (A6): tốc độ đọc ≤ 3.5 từ/giây trên thời lượng shot, không trùng nguyên văn.
6. **Coverage khẩu hình** (A1): ≥ 95% shot thoại nằm trên setup CU/OTS/MCU thấy người nói.
7. **Cue phụ đề** (A6): không chồng lấn, không cue < 0.35s, đọc ≤ 21 ký tự/giây (warning).
8. **C2 khớp khẩu hình**: shot `closeup_lipsync`/`spoken_in_flow_prompt` phải có
   `audio_slice` phủ ≥ 85% `duration_sec`; shot spoken phải có `dialogue_text`.
9. **C3 nhân vật**: khi validate kèm WorldBible (`bible=`), mọi `char_id` phải tồn tại
   trong `bible.characters`.
10. **C4 giọng theo độ tuổi**: `voice_profile_id` phải tồn tại trong registry và
    `age_group` khớp độ tuổi nhân vật tại `timeline_tick` của cảnh
    (`--allow-voice-override` hạ xuống warning).
11. **C5 khung cảnh**: `setting_key` bắt buộc và thuộc danh sách chuẩn (13 setting
    dự án + registry generic + `bible.locations`); shot không được lệch bối cảnh cảnh;
    `sub_zone_id` phải thuộc `sub_zones`; shot đầu cảnh `chain_from_prev_last_frame`
    → cảnh báo (kéo frame liên cảnh phải có chủ đích).

### Bước 5 — Báo cáo tổng hợp trước khi duyệt

```powershell
python -X utf8 tools/kich_ban/report.py docs/kich_ban/
python -X utf8 tools/kich_ban/report.py --strict docs/kich_ban/   # exit 1 nếu còn error
```

Bảng output: `scene_id | tier | giây | shot | thoại | coverage | rubric | lỗi`.
Dùng để soát: tổng thời lượng phim, phân bố tier, cảnh nào còn lỗi.

### Bước 6 — Duyệt người viết & Master Script Lock

- Người đọc toàn bộ YAML (hoặc bản render nháp text), sửa tay, chạy lại Bước 4–5.
- **Chỉ khi `report.py --strict` exit 0 mới coi là khóa kịch bản** (`Master Script Lock`).
- Không render ảnh/video khi chưa khóa (nguyên tắc 1).

### Bước 7 — Nhập vào pipeline & render

```powershell
# Nhập YAML → storyboard.json rồi render (hoặc plan-episode --pass 4 tiếp tục từ plan có sẵn)
python -X utf8 cli.py render --project <slug> --episode 1
```

Trong lúc render, các gate tự chạy (không cần bật thêm):
`repair_dialogue_coverage` (A1), khóa identity khi retry (A2), letterbox 2.39:1 + grain + grade (A3),
loudnorm −23 LUFS (A4), gate nghiệm thu loudness/aspect/coverage/face (A5), rubric + cue check (A6),
**gate chống trôi ảnh giữa các scene cùng bối cảnh (C1)**, **QA khớp khẩu hình/audio (C2)**,
**face_identity chặn khi cấu hình ONNX hỏng (C3)**.

### Bước 8 — Nghiệm thu sau render

- Đọc `episodes/ep_XXX/qa_gate_report.json`:

| Khóa | Đích |
|---|---|
| `loudness.integrated_lufs` | −23 ± 1 LUFS |
| `aspect.aspect_ratio` | 2.39 ± 0.04 (có thanh đen trên) |
| `dialogue_coverage.ratio` | ≥ 0.95 |
| `dialogue_rubric.ok` | `true` |
| `visual_continuity.failures` | `[]` — 0 lỗi trôi ảnh giữa các scene cùng bối cảnh |
| `lipsync_alignment.ok` | `true` (audio ↔ video lệch ≤ 0.25s, audio phủ ≥ 85% shot lipsync) |
| `face_identity.face_cosine` | ≥ 0.35 (khi đã cấp model ArcFace) |

- Kiểm tra bằng ffmpeg/ffprobe thật (khung hình 1920×1080 letterbox, audio 44.1kHz stereo).
- **Fail → sửa YAML ở nguồn (Bước 3–4), không sửa tay file render.**

---

## Cấu trúc một file cảnh

```text
sc_NN.yaml
├── metadata cảnh: scene_id, scene_index, scene_tier, setting_key, timeline_tick
├── dialogue_turns[]      ← lời thoại gốc (nguồn sự thật của phụ đề + TTS)
├── camera_setups[]       ← góc máy tripod; shot thoại phải dùng CU/OTS/MCU
├── shots[]               ← mỗi shot: setup_id, duration_sec, dialogue_text, blocking_mode
└── acting_beats[] (tùy chọn) ← Trigger → Bridge → Action cho Stage 2 Start+End Frame
```

## Bảng lỗi thường gặp

| Triệu chứng | Nguyên nhân | Sửa ở |
|---|---|---|
| `coverage: 80%` | shot thoại đặt trên setup WS/MS | thêm setup CU thấy người nói, đổi `shot.setup_id` |
| `speaker ... không có mặt` | viết tắt tên trong `characters_present` | ghi đủ `char_id` (Rule C1) |
| `từ 'ko' → 'không'` | từ lóng mạng xã hội | sửa `dialogue_text` |
| `đọc 6.2 từ/giây` | thoại dài so với `duration_sec` | tách shot hoặc kéo `duration_sec` (≤ 4.9s) |
| `cue chồng lấn` | `audio_slice` hai shot giao nhau | chỉnh `duration_sec`/`audio_slice_*` |
| render fail `aspect_letterbox` | config tắt `output_aspect_ratio` hoặc encode sai | bật lại `output_aspect_ratio: 2.39` |
