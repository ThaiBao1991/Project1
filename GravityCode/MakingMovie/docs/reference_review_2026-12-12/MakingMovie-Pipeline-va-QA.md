# MakingMovie: pipeline và nghiệm thu Thánh Gióng, cảnh bếp

Phạm vi áp dụng: pilot sc_03. Không thay storyboard, giọng, cache Flow hay tập 1 đang dùng. Bản v2 là đầu vào riêng, không phải bản đã khóa.

## Đường chạy và tiêu chí qua bước

| Bước | Đầu vào → đầu ra | Kiểm và quyết định |
|---|---|---|
| 1. Brief và treatment | Ý gốc → sự kiện tác giả chốt / giả định / câu hỏi → mục tiêu, cản trở, lựa chọn, hệ quả, điều người xem hiểu. `script_development.py:28–54`. | Không tự xác nhận giả định. Nếu bỏ cảnh mà chuyện không đổi, cắt hoặc hợp cảnh. Giữ mốc tuổi, bối cảnh, quyết định của tác giả. |
| 2. Viết để diễn | Treatment → beat hành động và thoại có ý định; mốc nói dự kiến tách thời lượng hình. `script_development.py:78–197`, `story_engine.py:3848`. | Đọc nháp trước. Giữ câu nguyên ý, không lời dẫn, không thoại kể lại hình. Ưu tiên để người xem thấy mẹ nhận bát. |
| 3. Lập góc và shot | Beat, sơ đồ, mốc thoại → khóa hướng nhìn, trạng thái đạo cụ, hình vào/ra và shot. `shot_director.py:2145–2176,3048`. | Giữ beat nói ngắn và beat phản ứng riêng. Một câu của pilot xuất đúng một lần. Shot 2,4–4,9s là giới hạn thử của fixture, không phải nhịp điện ảnh bắt buộc. |
| 4. Dựng nháp A/B | Tập cũ đọc-only + bản v2 → hai bản so cảnh, kèm thời gian. | Cân mức nghe khi có hai track. Tắt tiếng hỏi: ai nhường, đưa bằng hành động nào? Đoán sai thì sửa hình trước. Không dùng hình A giả làm hình B. |
| 5. Tạo tiếng | Vai + lượt nói → thoại sạch, ambience, Foley, nhạc. `render_pipeline.py:1363`, `audio_engine.py:3617`. | Hai profile Bắc là mốc, không bảo đảm model local phát đúng tuổi. Duyệt giọng Mẹ và Gióng; đo lời thật; nguồn raw Flow lưu riêng. Bát/thìa/vỏ khoai theo sự kiện; tiếng bếp nối qua cắt. Giữ master −23 LUFS, không chuẩn hóa mỗi stem bằng mục tiêu toàn tập. |
| 6. Sinh video và khớp môi | Shot đã duyệt + anchor + tiếng đọc đã khóa → clip theo phiên bản. `video_motion_router.py:755`, `lip_sync_engine.py:205`. | Không dùng cache chỉ vì trùng shot_id. Cú nói có khẩu hình cần cùng tuổi/mặt, đúng âm, không lỗi khi che khuất; kiểm trực tiếp. Cú phản ứng không cần khẩu hình. Mất model thì ghi lý do và dừng bước đó, không tự công nhận đồng bộ theo chiều dài. |
| 7. Dựng và kiểm | Clip chuẩn hóa + stem + cue → MP4/SRT/ASS riêng, nhật ký tài sản. `subtitle_engine.py:330,593`, `render_pipeline.py:2939,3333`. | Cue cắt theo thoại thật; mục tiêu ≤17, chặn trên 21 ký tự/s, không chồng/tràn. Kiểm giải mã, khung đen/silence, continuity, mắt/đạo cụ, âm và phụ đề. So SHA nguồn trước/sau; chưa duyệt thì không ghép tập. |

## Thay, giữ và kiểm lại

- **Lời/diễn:** giữ hai vai, phòng bếp và quyết định nhường cơm. Bỏ lời kể về củi, diều, khâu áo khỏi biến thể này; không xóa khỏi tập đang dùng. Thay lời khen con biết nhường bằng tay mẹ dừng rồi cầm thìa.
- **Hình:** không thay Flow, thư viện anchor, renderer hay QA mặc định. Chỉ làm lại đoạn có nội dung và layout mới. Cận Mẹ/Gióng cho câu nói; góc chung cho khoảng đáp. Giữ trục; kiểm bát từ Mẹ → Gióng → Mẹ và khoai từ Mẹ → Gióng qua từng cú.
- **Tiếng:** bốn câu mới cần đọc lại; không chắp câu bản cũ hay lấy raw Flow làm thoại. Chỉ dùng ambience/BGM cũ khi có stem sạch, phù hợp và có thể căn lại. Foley khớp động tác mới. Không chạy Flow hoặc upload.
- **Mốc thay:** 34,2s → 44s ở storyboard của cảnh. Nếu đưa vào tập cần dựng lại phần ảnh hưởng, ripple cue và audio, không dùng nguyên offset cũ.
- **Quản lý:** ghi version cảnh, hash nguồn, ID cú, profile/model và preset có thật, mã thời gian đọc, quyết định giữ/thay và lý do. Quay lại bằng việc loại nhánh pilot, không khôi phục đè dữ liệu.

## A/B trên dữ liệu thật (đã chạy khâu lập kế hoạch)

| | A: bản phát hành | B1: nháp v1 | B2: nháp v2 |
|---|---|---|---|
| Nội dung | 5 lượt, 10 cue, 4 cue quá 21 ký tự/s | 4 lượt ngắn, 7 beat, Pass 4 bẻ 4 câu thành 8 đoạn | 4 lượt nguyên câu, 11 beat, 14 shot, 4 góc có cận thấy người nói |
| Thời lượng | 34,2s mục tiêu cảnh, 83,54s MP4 cả tập | 44s dự kiến | 44s dự kiến |
| Kiểm cue | Tối đa khoảng 24 ký tự/s | Số CPS thấp không chứng minh nhịp vì câu bị cắt | 12,3 ký tự/s trên 4 cue dự kiến; còn chờ đo giọng thật |
| Trạng thái | MP4/SRT/storyboard nguồn giữ nguyên | Không ghi đè | Bản thử cô lập, chưa duyệt diễn xuất |

Bốn lời mới: **Ăn đi con. / Mẹ ăn miếng đi. / Mẹ ăn rồi. / Khoai này ngọt hơn.** Cửa sổ dự kiến: **05.000–06.350 / 10.000–11.550 / 16.000–17.400 / 22.000–23.550**. Các hold sau lời không phải cue. Pass 4 hiện dùng chiều dài shot khi không có audio thật; không dùng cue đó làm kết quả duyệt phát hành.



## Kết quả chạy bản v2 và file nghe thử
- Bộ test: 63/63 đạt. Bản v2 dùng Pass 4 hiện có; giữ 4/4 câu nguyên, 14 shot dự kiến, 44 giây.
- A: trích khoảng 00:49,34–01:23,54 từ bản đã xuất. B: đọc nháp cục bộ bằng Sherpa ONNX, audio thoại riêng, không phải bản mix hay giọng đã duyệt.
- Thời lượng file từng câu (chưa forced alignment âm vị): 0,67 / 1,01 / 0,81 / 0,96s. Đối chiếu 4 cue, không lỗi ở ngưỡng 21 ký tự/s; cao nhất 19,77, vượt mức mục tiêu 17 nên ưu tiên cho “Khoai này ngọt hơn” thêm khoảng hiển thị tối thiểu 1,12s hoặc đọc chậm lại.
- Hai bản thoại chuẩn hóa về −23,0 LUFS và giải mã đạt. Chưa duyệt giọng Bắc/tuổi, chưa thu Foley, chưa tạo video B hoặc lip-sync.
- Tệp A/B nằm tại `D:\AI\MakingMovieData\thanh_giong_90m\tmp\sc03-pilot-v2-20261212`. Mở A-thoai-AB.wav và B-thoai-AB.wav để nghe; xem bao-cao.json để đọc số đo. Tệp nguồn giữ nguyên.
