# Quy trình kiểm toàn bộ & tối ưu dung lượng

Cập nhật: 19/11/2026

## 1. Lệnh kiểm tổng

```powershell
cd "C:\Users\games\Desktop\Project\Python\Python MyWork\Project1\GravityCode\VocabularyApp"
python -X utf8 tools\audit_all.py
```

Kết quả:
- `docs/AUDIT_REPORT.md` — báo cáo đọc được.
- `data/logs/audit.json` — dữ liệu thô.
- Màn hình in `FAIL=… WARN=…`.

Kiểm nhanh (bỏ online/test, vẫn kiểm nội dung + dung lượng):

```powershell
python -X utf8 tools\audit_all.py --no-online --no-tests
```

## 2. Tiêu chí PASS

### Bài học giao tiếp

- Chạy `python -B -X utf8 tools/audit_learning_quality.py --alignment`. Mỗi mục trong `tools/lesson_edits/dialogue_targets.json` ghi từ của đúng ngày, số lượt nói tính từ 1 và dạng thực sự được nói nếu có biến âm hoặc chia từ. Công cụ đọc cả nguồn Windows và JSON web, so thứ tự từ, nghĩa và lượt nói. Bài thuần bảng chữ được bỏ qua ngay cả khi còn đoạn thoại cũ. Bài có bảng chữ lẫn từ giao tiếp vẫn kiểm như thường.
- Để kiểm lại các ngày Nhật đã biên tập, chạy `python -B -X utf8 tools/lesson_edits/apply_japanese_days.py`. Công cụ báo số bản thu còn thiếu. Tùy chọn `--write` cập nhật nguồn, chỉ mục, thẻ từ và JSON ngày. Nếu thiếu bản thu tiếng Việt, dùng môi trường Piper của dự án và truyền `--vi-model`. Nội dung gốc có bản sao ở thư mục `editorial_backups` của kho dữ liệu.
- Để dựng gói học thử từ bản hiện tại, chạy `python -B -X utf8 tools/lesson_edits/build_preview.py <đường-dẫn-ZIP>`. Mở ZIP theo hướng dẫn bên trong. Với một ngày đã tải, ngắt mạng, thử nghe qua lượt thứ hai, chuyển sang Từ vựng rồi mở Hội thoại gốc của ngày. Kiểm tra cả cách viết, cách đọc và tệp âm của từ đã sửa.

- Chạy `python -B -X utf8 tools/audit_learning_quality.py` để rà dữ liệu gốc và JSON web của tám khóa. Thêm `--lang tiếng_nhật --details` để xem từng ngày. Thêm `--zip-root <thư mục>` nếu đã có gói ZIP của các tháng cần rà.
- Chạy `python -B -X utf8 tools/audit_learning_quality.py --pilot` để đọc ảnh, thời lượng MP3, đối chiếu kịch bản với từng giọng và kiểm tra quiz. `--require-reviewed` cũng yêu cầu người thạo ngôn ngữ đã duyệt đúng phiên bản.
- Duyệt các bài Nhật và Anh ngày 1, 7, 30 trên màn Học tiếp của Windows hoặc Hôm nay trên web. Nghe hai vai và bản dịch, kiểm tra hình, ngữ điệu, cách xưng hô, bài nghe và đáp án. Khi người duyệt xác nhận, ghi `{"reviewer":"<tên người duyệt>","fingerprint":"<giá trị từ --pilot>"}` vào `web/lessons/reviews/<id>.json`. Thay văn bản, giọng hoặc ảnh yêu cầu duyệt lại. Bản Pages chỉ đóng gói bài có xác nhận khớp.
- Khi kiểm bản công khai đã cập nhật media từng lượt, chạy `python -B -X utf8 tools/verify_online.py --slug tiếng_nhật --day 49 --require-turn-audio`. Bản công khai cũ vẫn có thể đạt 9/9 ở chế độ kiểm tra thông thường.
- Tranh và giọng cho 60 bài nằm tại `web/lessons/media`. Để tái tạo tệp còn thiếu trên Windows dùng `python -B -X utf8 tools/build_pilot_audio.py --piper <piper.exe> --vi-model <vi_VN-vais1000-medium.onnx>`. Nếu môi trường Python có `piper-tts` và `pywin32`, bỏ `--piper` để nạp mô hình một lần cho cả lượt chạy. Hai giọng đích lấy từ Speech OneCore. Bản dịch dùng Piper cục bộ và mọi đoạn dùng FFmpeg để chuẩn hóa âm lượng.

#### Thử bản 60 bài trước khi phát hành

1. Người thạo tiếng Anh hoặc tiếng Nhật mở từng ngày phụ trách, nghe cả đoạn ở 1×, xem lời và bản dịch, nghe lại các câu cần kiểm tra và làm câu hỏi nghe. Với lỗi phát âm, trọng âm, xưng hô, hình hoặc đáp án, ghi mã bài, số lượt/câu và cách sửa. Dấu duyệt gắn với phiên bản sau khi sửa. Sáu bài đã duyệt ngày 08/12 có dấu trong `web/lessons/reviews`.
2. Mở bản thử bằng HTTPS trên iPhone/Safari và Android/Chrome. Chọn một ngày mới, tải bài, bật chế độ máy bay, đóng rồi mở lại. Kiểm tra ảnh, âm hai vai, bản dịch, câu hỏi nghe và tiến độ khi mở lại. Ghi tên thiết bị, phiên bản hệ điều hành và kết quả từng mục.
3. Cho năm người học thử riêng. Giao cùng nhiệm vụ: tự chọn một ngày, nghe đoạn hội thoại, đóng một vai, làm bài và tìm lại câu đã trả lời sai. Ghi kết quả hoàn thành độc lập, bước cần trợ giúp và điểm vướng cho từng mã người thử từ 01 đến 05. Mục tiêu là ít nhất bốn người hoàn thành độc lập. Chỉ ghi kết quả sau khi quan sát.
4. Kiểm tra `python -B -X utf8 tools/audit_learning_quality.py --require-reviewed`, đối chiếu biên bản thiết bị và người học trước khi phát hành đủ 60 bài.

| Mục | Đạt khi |
|---|---|
| Nội dung | 8 khóa × 2.520 ngày. Bài có nội dung giao tiếp cần tối thiểu 4 mẫu câu, 5 câu thông dụng, 2 điểm ngữ pháp, 1 hội thoại và 3 câu hỏi mỗi nhóm ngữ pháp, câu thông dụng. Bài thuần bảng chữ dùng bảng chữ và cách đọc. |
| Hệ chữ | 0 câu sai hệ chữ / 0 template `を 使います`, `は 何ですか` |
| Tiếng Anh | 0 chữ Hàn/Trung; IPA ≥ 97%; 0 từ tục; ngày 1 từ đơn giản |
| Tiếng Nhật | Ngày 1 đủ 46 Hiragana; ngày 2 đủ 46 Katakana |
| Media | `media_map` khớp manifest/overlay (sai lệch ≤ 10 ref mới đang fill) |
| Online | `verify_online.py` 9/9; `sw.js` đúng version |
| Test | `test_web_contract.py` PASS; `test_content_quality.py` PASS |
| Git | Không có file VocabularyApp chưa commit |

WARN chấp nhận được:
- Khóa còn thiếu media (đang fill).
- Audio còn > 32 kbps (đang nén).
- File tạm/rác > 0 (dọn trước khi pack).

## 3. Quy trình trước/sau deploy

1. `python -X utf8 tools\test_web_contract.py`
2. `python -X utf8 tools\test_content_quality.py`
3. `python -X utf8 tools\audit_all.py --no-tests` (audit đầy đủ)
4. Nếu FAIL nội dung: `python -X utf8 tools\enrich_course_content.py --lang <khóa>` → export → test lại.
5. Nếu FAIL media_map: `python -X utf8 tools\reconcile_manifest.py` → audit lại.
6. Deploy: `python -X utf8 tools\deploy_pages.py`.
7. Sau deploy: `python -X utf8 tools\verify_online.py` và audit lại.

## 4. Quy trình sau mỗi khóa đủ 2.520 ngày

`finalize_lite.py` tự:
1. `shrink_audio.py` — nén MP3 32 kbps mono (giữ nguyên tên/ref).
2. `publish_online.py --pack` — tạo 85 gói.
3. `upload_media_api.py` — upload `VocabularyData`.
4. `publish_online.py --pages` — cập nhật `web/data`.
5. `deploy_pages.py` — deploy Pages, tự dọn temp.
6. `cleanup_done_media.py` — xoá media local khóa đã upload.

## 5. Tối ưu dung lượng

### Đã làm
- **Chuyển dữ liệu lớn sang D:**: `data/media`, `data/audio`,
  `data/ai_courses` → `D:\VocabularyAppData`, tạo junction tại chỗ cũ.
  App/tool vẫn dùng đường dẫn cũ; C: được giải phóng ~3 GB, media tương lai
  không còn làm đầy C:.
- **MP3 48/64 → 32 kbps mono**: giảm ~31–50%; giữ nguyên filename/ref.
- **Dọn temp**: `deploy_pages.py` xoá `vocab_pages_*` cũ/read-only; đã giải phóng 2,05 GB.
- **Xoá temp manifest**: `data/media/index.json.tmp.*` (~395 MB).
- **Cleanup media local** sau finalize.
- **Overlay manifest**: `data/media/webmap_overlay.json` bù 76.767 ref web bị thiếu/sai ngày.
- **Gzip course.json** của Trung/Nhật (đã upload xong) để tiết kiệm ~140 MB.

### Có thể làm tiếp
| Cách | Tiết kiệm | Ghi chú |
|---|---:|---|
| Opus 24 kbps thay MP3 32 kbps | thêm ~25–35% audio | Safari cũ có thể không phát; cần test iPhone |
| Nén lại media Trung/Nhật đã upload | ~0,4–0,6 GB remote | phải tải gói cũ, giải nén, nén, upload lại |
| Gzip `data/media/index.json` | ~140 MB local | chỉ local; cần sửa tool đọc `.gz` |
| Bỏ field rỗng/trùng trong web JSON | ~20–35 MB | rủi ro thấp nhưng lợi ích nhỏ |
| Squash history `gh-pages` | có thể vài GB | force-push; cần xác nhận |
| Tách web data sang repo riêng/R2 | giảm Project1 | khi Project1 gần 5 GB |
| `git gc --prune=now` | tùy lịch sử | an toàn, không đổi nội dung |

### Ngưỡng cảnh báo
- `VocabularyData` > **4,5 GB** ⇒ chuẩn bị R2/tách repo.
- `Project1` > **5 GB** ⇒ xem xét squash `gh-pages` hoặc tách web data.
- Đĩa trống < **4 GB** ⇒ dừng fill, dọn temp/audio cache.

## 6. Kiểm tra định kỳ

- Sau mỗi khóa: audit nhanh + `verify_online`.
- Mỗi ngày: xem `data/logs/fill_lite.log`, `finalize_stdout.log`, `cleanup_done_media.log`.
- Mỗi tuần: `audit_all.py` đầy đủ + kiểm repo size API.
