# MakingMovie — Chọn skill, thiết kế máy quay và tiếng Việt

Tài liệu này đi cùng `MakingMovie-So-sanh-va-quy-trinh.md`. Dùng khung hình quan sát được, ASR cục bộ và tệp QA. **Không thể xác định chắc hãng máy quay, tiêu cự, phần mềm dựng, model AI, giọng lồng của ai hay giọng là người thật chỉ từ các MP4.** Thông số đề xuất dưới đây là thiết kế cho phim mình, không phải EXIF của hai mẫu.

## SharedAIHub: lựa chọn và cách dùng

Nguồn: `SharedAIHub/packs/pack-film-media/`. Đã mở nội dung các skill, không chỉ dựa vào tên.

| Skill | Dùng ở bước nào | Áp dụng thật vào cảnh bếp |
|---|---|---|
| `ai-short-drama-causal-storyboard/SKILL.md:31–66` | Viết và kiểm nhân quả; hành động nhìn thấy rồi phản ứng. | Biến “thương mẹ” thành việc đổi vị trí bát. Giữ đầu/cuối của bát và củ khoai, không biến im lặng thành cảnh trống thông tin. Dùng 4 nhịp làm bài kiểm, không ép mọi cảnh thành công thức hoặc giới hạn im lặng theo tỷ lệ cứng. |
| `cinematic-continuity-and-flow-director/SKILL.md:35–39, 55–74` | Sơ đồ máy, hướng nhìn, đầu/cuối đạo cụ, nhịp nói thật rồi mới sinh hình. | Cùng nửa không gian qua trục mẹ–con; sau khi bát đổi bên, mọi góc tiếp phải dùng trạng thái mới. Không sửa cài đặt Flow hay dùng tự động hóa tài khoản trong pilot. Tên model và mức credit trong skill không phải bằng chứng về video mẫu. |
| `cinematic-sound-and-vietnamese-voice-director/SKILL.md:30–74` | Thiết kế giọng theo tuổi và quan hệ; đối thoại, ambience, Foley, nhạc tách rời; chia phụ đề theo mệnh đề. | Chọn giọng mẹ trẻ nhưng mệt, đứa trẻ còn nhỏ, đúng xưng hô và hơi nói; thử A/B tiếng trước, giữ tiếng bếp nối qua cắt, không để nhạc lấn phụ âm. Mốc −16 LUFS trong skill khác dự án hiện tại; giữ đích hiện hữu cho pilot và cân mức nghe trước khi so A/B. |
| `long_form_hybrid_movie_studio/SKILL.md:30–69` | Tích hợp vào Pass 1–4, giữ bible, tuổi giọng, hồ sơ cảnh và pipeline có sẵn. | Thêm lớp phát triển kịch bản trước chia shot; không thay luồng sản xuất hoặc sinh lại clip khi chưa duyệt. |
| `video-use/SKILL.md:8–12, 324–342`, `ffmpeg-motion-sync/SKILL.md:24–25, 81–85` | Rà theo timestamp, có hình kiểm chéo; kiểm cue và output. | Dùng phân tích cục bộ, không áp khuyến nghị ASR hosted hay xóa tất cả khoảng lặng. Nhịp mẹ nhìn bát là nội dung, không phải khoảng chết. |
| `applied_zero_cost_film_pipeline` | Chỉ mượn hard gate storyboard có timing trước dựng, không dùng template ảnh stock để thay diễn xuất. | Dựng thử bằng ảnh thô và tiếng của chính cảnh, giữ cơ hội nâng chất lượng mà không phát sinh render toàn tập. |

## Máy quay: tái tạo hiệu quả, không đoán thiết bị

**Mẫu lớp học:** quanh 00:12–00:34, cỡ cảnh thu từ đủ bàn/torso về mắt, nhân vật tí hon và bàn tay. Khung rộng đặt trục và tỉ lệ; cận trả lời người kia đã nhận ra gì. Ở 01:07–01:39, khung giáo viên/nhân vật trước bảng làm rõ hậu quả của việc bị gọi. Nền mờ, nét nằm trên mắt hoặc tay; từ tệp cuối không biết là ống kính thật, DOF 3D hay hậu kỳ.

**Mẫu cổ trang:** 14:03:20–14:04:24 dùng khung chính diện của người lớn tuổi xen người nghe, góc rộng có nhiều người và cận bàn/động tác. Không đổi địa điểm để tăng nhịp. 07:00:00–07:01:04 còn giữ bố cục lâu khi thông tin chưa đổi; chuyển sang hình chiếc cân để biểu đạt quan hệ. Mở đầu và cảnh nội thất không cùng nhịp.

**Tập mình:** bếp khoảng 00:07–00:19 có tương phản ánh lửa ấm với cửa mát, nhưng chữ và câu nói đến dồn dập. Cuối tập 01:06–01:20 đã có cận bàn tay/bát; hãy đổi chức năng của cận này từ “minh họa câu đang nói” thành “thay cho câu nói”. 00:38–00:44, tách cảnh nhận ra bờ trơn, quyết định đỡ, tiếp xúc thật và phản ứng. Cho âm thanh nước/ráo giỏ bắc cầu qua góc máy.

**Sơ đồ đề xuất cho cảnh bếp** (tiêu cự tương đương full-frame để chọn phối cảnh, không gán số này cho video mẫu):
- **A, 35 mm:** góc hai người ngang tầm ngồi. Thấy bếp, bát ở giữa, mẹ và con ở hai phía ổn định. Máy tĩnh; vùng nét vừa đủ giữ cả hai.
- **B, 50–65 mm:** góc qua vai gần con, thấy mẹ đẩy bát. Để bát chạm mẹt trong một khung trước khi cắt. Nếu dùng chuyển động, chỉ tiến nhẹ khi mẹ nhận ra.
- **C, 75–85 mm:** cận Gióng ở phía cùng trục, mắt nhìn bát rồi hướng về mẹ; nói “Mẹ ăn miếng đi.” Không ép người nói nhìn vào máy.
- **D, 85–100 mm hoặc crop từ cận thật:** tay mẹ dừng và chạm thìa, hoặc chân đặt xuống. Nhát cắt có chung động tác và hướng chuyển động. Lặp lại góc A ở trạng thái mới để kết, không quay về frame cũ.
- Giữ một nguồn sáng chính từ bếp và một nguồn lạnh yếu từ cửa. Tránh chuyển sáng/màu giữa góc A–D; thử bằng contact sheet trước render. Chọn nét/DOF, ánh nhìn và đạo cụ trước chọn orbit hoặc shake.

## Chất giọng: tách ý đồ diễn, tiếng thu và master

- **Mẫu ngắn:** ASR đoạn 00:00–00:24 có câu tự kể ngôi thứ nhất về quy tắc và hành động. 00:48–01:12 là lời gấp có mục đích, liên quan việc bị giáo viên gọi; khoảng cuối có đổi lượt giáo viên/nhân vật và hồi đáp. Đây là cấu trúc giọng/chức năng; chưa kết luận âm sắc do diễn viên hay TTS.
- **Mẫu dài:** đoạn 14:03:20 ASR nhận được chuỗi lập luận về gia tộc và viện trợ; khung hình cho thấy lúc đổi người nhìn. Có thể học cách để câu đầu đặt lập trường, câu sau đổi điều kiện và dành chỗ cho phản ứng. Đừng bê nhịp thuyết minh tranh luận về cảnh đời thường Thánh Gióng.
- **Tập mình:** có các profile Bắc `bac_me_giong_tre`, `bac_giong_thieu_nhi` theo storyboard sc_03; đó là cấu hình, không phải xác nhận từng câu render ra đúng chất. Dữ kiện hiện tại là tốc độ thoại/phụ đề, báo cáo fallback và tiếng master. Công cụ xử lý không đưa âm thanh nghe trực tiếp vào phiên này; không giả đã nghe nốt, đo âm điệu từng người hay chấm cảm xúc. ASR sai tên riêng và một số âm tiết.
- **Hướng dẫn diễn Mẹ:** nói với con, không nói cho khán giả. “Ăn đi con” vào thấp, nhỏ vừa đủ; ngừng để nhìn tay con. “Mẹ ăn rồi” nói một mạch như muốn dẹp chuyện, không nhấn cả ba tiếng.
- **Hướng dẫn diễn Gióng:** vai trẻ thật, tốc độ bình thường, bỏ chất đọc văn. “Mẹ ăn miếng đi” nhỏ hơn câu gọi; trong “Khoai này ngọt hơn” hơi vấp nhẹ vì đang bóc khoai, không cố nâng cao độ để mô phỏng trẻ em. Kiểm dấu hỏi/ngã và nguyên âm cuối bằng người nghe tiếng Bắc; không chỉ dựa vào ASR.
- **Bố trí 4 lớp:** bản thoại sạch riêng; tiếng mưa/bếp nối liên tục; tiếng bát/thìa và khoai đúng sự kiện thấy trong hình; nhạc hạ dưới thoại và cho một nhịp không nhạc ở lúc đổi bát. Thử A/B có cùng mức nghe, đó là cách tách “to hơn” khỏi “chân thật hơn”.
- **Đo đúng:** chạy align âm thật từng câu sau đọc thử, so đầu/cuối tiếng với cửa sổ khẩu hình. Giữ khoảng 0,4–0,8 giây suy nghĩ ở đoạn cần thấy phản ứng như điểm bắt đầu thử, không phải mặc định. Chọn phụ đề dễ đọc theo cụm tiếng Việt, không chia từ ghép vì chiều dài dòng.

## Ai làm gì, và công nghệ nào mới đáng chọn

1. **Biên kịch** giữ ý thô, tách điều tác giả chốt khỏi suy đoán. Sau đó viết treatment và cho người khác đọc xem có hiểu lựa chọn và hậu quả không.
2. **Đạo diễn/diễn viên giọng** làm bản thoại nháp, quãng thở, khoảng dừng và cách nói; có thể thu một lượt thật thay TTS để làm mốc. Nếu dùng TTS nội bộ, A/B cùng câu, kiểm tuổi/giọng trước; không dùng giọng của video mẫu làm giọng clone.
3. **Storyboard/DP** quyết định cỡ cảnh, đồ vật và hướng nhìn, continuity; thử shot list bằng hình thô theo nhịp đọc thật. **Chọn máy quay theo thông tin cần lộ**, không chọn lens hoặc camera movement chỉ để trông “cinematic”.
4. **Dựng/hậu kỳ** làm animatic, J/L cut có lý do, mix 4 lớp; sửa màu qua từng góc rồi subtitle. Dùng FFmpeg/ffprobe ở kiểm kỹ thuật, phần mềm dựng nào quen ở review. Tệp mẫu không cho căn cứ chọn duy nhất CapCut, DaVinci, Premiere, Blender, Veo, Seedance hay Kling.
5. **Sinh hình và khớp môi** chỉ khi đã khóa nội dung. Với cú đắt giá, sinh riêng trạng thái đầu/cuối và test miệng/che mặt. Cú nói lỗi: sửa câu/shot hoặc báo chặn, không “pass” vì audio đủ thời lượng. Nếu cần nhân vật nhất quán nhiều tập có thể chọn rig 3D đã kiểm hoặc I2V với thư viện anchor theo cảnh; so bằng pilot, không đổi vì tên model.

## Pilot đã kiểm
- `pilot-y-tho.txt` → brief giữ nguyên điều tác giả nói và phân loại nhãn xác nhận/giả định/câu hỏi; CLI tạo đầu bài. Bản nháp có cấu trúc nằm ở `pilot-canh-bep.sc03.json`, là bản viết có chủ đích, **không phải** module tự sinh thoại.
- Adapter `script_development.py` tạo bản nháp `pass2_3_draft` riêng từ storyboard chỉ đọc; kiểm nhân quả/trạng thái, cast/setup, các khoảng thoại và thời gian đệm. Không gọi dịch vụ, không sửa bản đã khóa, không làm ảnh/audio/video.
- Kiểm API và CLI trên storyboard thật: 7 nhịp/4 lượt thoại, 44 giây, giữ voice profile theo tuổi, SHA-256 storyboard không đổi. 33 test gồm test hồi quy thoại qua. Tiếp theo là đọc A/B trực tiếp, đo câu bằng audio thực và so animatic có hình + tiếng trước khi xem xét đưa vào luồng mặc định.
