# MakingMovie: đối chiếu hai mẫu và tập 1 Thánh Gióng

## Kết luận biên tập
Không cần đổi model video trước. Hai mẫu làm rõ **ai muốn gì, chuyện gì vừa cản họ và người kia phản ứng ra sao**. Tập 1 của mình đã có màu, bối cảnh và đạo cụ rõ, nhưng phần dựng đang bám vào clip và lời thoại đã chia sẵn. Lời được dùng để kể lại hành động hoặc nhấn lại cảm xúc; khớp môi và phụ đề không chữa được vấn đề đó.

## Phạm vi và độ chắc chắn
- `D:\AI\ThamKhao.mp4`: 99,05 giây, 1920×1080, 30 fps, HEVC. So khung hình cả đầu lẫn cuối; ASR tiếng Việt chạy cục bộ từ 0–98 giây. ASR nhận sai tên và nhiều âm tiết, chỉ dùng nắm nghĩa khi phù hợp với khung hình/phụ đề.
- `D:\AI\phimvideo_(HD).mp4`: 14:09:05, 1280×720, 30 fps, H.264. So năm cửa sổ mỗi cửa sổ 64 giây tại 00:00:00, 02:01:00, 07:00:00, 12:00:00, 14:03:20; ASR ba đoạn ngắn. Không phải đã xem hết 14 giờ. Nhiều kiểu hình trong một tệp, không suy ra chúng đều dùng cùng pipeline.
- `Episode_001.mp4`: 83,54 giây, 1920×1080, 24 fps, H.264; đọc phụ đề gốc và báo cáo QA, đối chiếu ảnh cả đầu và cuối, ASR đối chứng đoạn 00:36–01:00. Không lấy lỗi ASR làm lỗi phát âm đã xác nhận.
- Đánh giá động tác, ánh mắt và chi tiết dựng dưới đây dựa trên các khung hình lấy mẫu; không tuyên bố đã nghe và xem liên tục 14 giờ, không gọi kết quả đo âm thanh là nhận xét giọng diễn.

## Mẫu 1: lớp học, nhân vật thu nhỏ
| Mốc gần đúng | Quan sát | Bài học cho MakingMovie |
|---|---|---|
| 00:00–00:12 | Lớp học nhìn được trước; nhân vật tựa bàn, rồi lộ phiên bản tí hon ở khoảng không cạnh nam sinh. Lời dẫn ngôi thứ nhất thiết lập quy tắc năng lực. | Mở bằng một hình biết ngay nơi chốn, rồi cho thấy điều bất thường. Thấy hành động trước khi xin người xem nhớ cả tiểu sử. |
| 00:12–00:34 | Từ nam sinh đang viết sang cận mắt, khuôn mặt nhân vật tí hon, rồi cận khoảng cách giữa hai người. Quyển vở và tay là mốc tỷ lệ; hiệu ứng tím lặp lại giúp nối hình. | Tạo một chi tiết đổi nghĩa cho mỗi cú cắt: nhìn thấy → đoán ý → làm → bị phát hiện. Người xem tự nối nhiều thông tin. |
| 00:39–01:05 | Bàn tay giữ nhân vật tí hon làm đổi quyền chủ động. Lời gấp khi bị gọi trong lớp có chức năng rõ: thoát ra và không để bị lộ. | Can thiệp bên ngoài tạo hạn thời gian. Câu ngắn có lý do vì nhân vật đang vội, không phải vì model chỉ sinh được clip ngắn. |
| 01:07–01:39 | Cắt qua giáo viên và người trong lớp, rồi trở lại nhân vật; hành động có hậu quả trong cùng không gian. Khung cuối trả lại quan hệ giữa hai người. | Dựng phản ứng của người nghe và người thứ ba. Kết cảnh bằng thay đổi quan hệ, không bằng một câu tự nhận xét đã xảy ra gì. |

Hình cho thấy nhân vật kiểu cách, không phải quay hiện thực đơn thuần: nền lớp ổn định, tỷ lệ nhân vật thay đổi có chủ đích, lớp ánh sáng tím và chữ trong hộp trắng được giữ nhất quán. Có thể dựng tương tự bằng 3D/rig, ảnh chuyển động kết hợp compositing, hoặc pipeline lai. Chỉ từ tệp cuối không thể chỉ tên model AI, phần mềm dựng, hay kết luận đoạn nào dùng diễn viên hoặc TTS. Đừng mang chất độc thoại ngôi thứ nhất của mẫu này sang Thánh Gióng nếu dự án giữ quy tắc không người dẫn.

## Mẫu 2: phim dài cổ trang/huyền ảo
- **00:00–01:04:** mở bằng mây, cây, biểu tượng và vật thể phát sáng; sau đó mới vào bối cảnh với người, có toàn cảnh, cận mắt, rồi phản ứng. Tách phần tạo thế giới khỏi phần cho biết ai đang đứng ở đâu. Không cần cố làm một cú máy làm cả ba việc.
- **02:01:00–02:02:04:** ngoại cảnh xanh lạnh, đèn cửa ấm; cận tay/áo, mặt nhân vật, rồi toàn cảnh. Sự tương phản ánh sáng phân vai cho hình tốt hơn tăng bão hòa toàn khung.
- **07:00:00–07:01:04:** giữ hình lâu có chủ đích, sau đó đổi sang hình chiếc cân và một đoạn cách điệu. Chiếc cân là một ý bằng hình, không phải nguồn để AI suy diễn một trang thoại. Khoảng dài không bắt buộc cắt liên tục.
- **12:00:00–12:01:04:** có khung hai người, bàn tay đưa vật và phản ứng của người trẻ. Chuyển ý bằng đạo cụ, ánh nhìn và đổi cỡ cảnh. Các khung phép thuật khác là lớp minh họa, không thay nhịp đối đáp.
- **14:03:20–14:04:24:** cùng sân, nhiều góc ổn định; xen người nói, người nghe, bàn/đạo cụ và cả nhóm. ASR đủ nghe ra tranh luận về viện trợ giữa các gia tộc, nhưng không đủ chắc để chép lời. Dựng cho người xem biết lập trường của các bên, rồi giữ không gian cho phản ứng.

Chất liệu có thể tái tạo qua bố trí máy + dựng hình nhất quán, đạo cụ có trạng thái, compositing và hậu kỳ riêng. Nhiều đoạn giữ pose hoặc bố cục qua nhiều khung lấy mẫu; không mặc định đó là clip AI sinh liền cảnh, hoạt hình 3D toàn phần, hay người thật. Phụ đề tiếng Việt dính vào hình không xác nhận ngôn ngữ sản xuất ban đầu.

## So định lượng đúng cách
Ngưỡng đổi khung FFmpeg 0,29 sau thu nhỏ; đây là **điểm đổi hình mạnh**, không phải số cú cắt biên tập tuyệt đối. Nó có thể hụt các góc rất giống nhau và đếm thừa tia sáng/chuyển cảnh.
- Mẫu ngắn: 35 điểm/99,05 giây; trung vị khoảng giữa điểm 2,20 giây.
- Tập mình: 13 điểm/83,54 giây; trung vị 4,96 giây. Mở đầu không vượt ngưỡng đổi hình tới khoảng 18,92 giây dù thực tế có nhiều góc bếp đã dựng. Đây là lý do không dùng metric thay mắt người.
- Năm mẫu phim dài: trung vị khoảng giữa điểm từ 0,90 đến 11,85 giây; đoạn mở có chuỗi nháy/chuyển hình ngắn. Không có một chuẩn nhịp cho cả tệp.
- Âm lượng tích hợp: mẫu ngắn −8,9 LUFS, tập mình −23,5 LUFS, các đoạn mẫu dài −17,5 đến −13,6 LUFS. Đây là khác biệt đầu ra, **không phải** lý do nâng đích của tập mình lên −8,9. Khi so giọng cần cân cùng mức nghe; cần theo dõi nhạc lấn thoại, tiếng hiện trường và khoảng im trước khi chỉnh master.

## Tập mình: ba điểm cụ thể
1. **00:07–00:19, bếp.** Có cận mặt và lớp sáng ấm, nhưng các lượt liên tiếp dồn việc chăm sóc, muốn lớn và lời động viên vào một chuỗi. Câu về ra đồng đón nắng có thể để hình chuyển cảnh đảm nhiệm. Nếu mẹ nhường đồ ăn, giữ một nhịp nhìn bát trước khi con phản ứng; không cần tuyên bố tình cảm.
2. **00:38–00:44, bờ mương.** Lời phụ đề giải thích bờ trơn, chân ngắn và việc giơ giỏ cho khỏi ướt. Giữ cái giỏ nếu thấy được nó liên tục; để bước hụt và bàn tay nhấc giỏ tự kể, chỉ cần lời đỡ nhau: “Khoan. Bám vai anh.” Cắt qua chân/bờ, không đưa cận người nói khi thông tin nằm ở động tác.
3. **01:01–01:23, sân và bếp.** Các khung ngưỡng cửa, chum nước, bàn tay và bát đã là chất liệu tốt. Phụ đề lại nhắc lần lượt củi, diều, đường chỉ, đau lưng, khoai và nhường cơm. Cần một trục hành động chính. Để củi/chum là dư âm phần ngoài sân; trong bếp, cho bát cơm đổi chỗ đúng một lần và giữ phản ứng. Giữ câu ngắn nhất nếu nhân vật thực sự cần nói.

**Kiểm máy tập hiện tại:** 20/21 lượt vượt ngưỡng thoại 3,5 đơn vị tách bằng khoảng trắng/giây (không gọi đó là số từ ngôn ngữ học); 8 cue phụ đề vượt 21 ký tự/giây. Wav2Lip fallback ở sc_02_shot_07, sc_02_shot_08, sc_03_shot_09. Báo cáo khớp thời lượng tiếng/hình đạt **không chứng minh** ba cú máy đó khớp môi.

## Đề xuất đổi quy trình: ý ngắn → cảnh có thể diễn
1. **Brief thô:** lưu nguyên văn ý người dùng, phân rõ chi tiết đã chốt, suy đoán có thể sửa, và câu hỏi có thể đổi câu chuyện. Tự làm phần mặc định có thể đảo lại; chỉ hỏi khi khác biệt làm đổi động cơ/kết cục/bối cảnh.
2. **Đề cương nhân quả:** mỗi cảnh có người muốn gì, điều cản, lựa chọn, hậu quả, hình/âm chứng minh và điều người xem hiểu được cuối cảnh. Xóa cảnh không làm thay đổi gì hoặc hợp hai cảnh trùng chức năng. Không gắn nhãn hook/climax rồi coi là đã có xung đột.
3. **Viết để diễn:** bản không thoại trước; chỉ thêm câu nếu người nói muốn người khác làm/hiểu gì mà hình không đủ. Mỗi nhân vật có cách xưng hô, vốn từ theo tuổi, nhịp ngập ngừng và điều muốn giấu. Đọc thành tiếng, chừa khoảng người nghe phản ứng. Câu được ghim bởi tác giả không tự sửa.
4. **Canh bằng giọng đọc nháp thật:** đo mỗi hơi thoại, bao gồm ngập ngừng và khoảng đáp; thiếu thời gian thì viết ngắn, nới nhịp hoặc đổi cảnh, không nén giọng để vừa clip. Phụ đề theo cụm ý và nhịp nói. Không chạy video ở bước này.
5. **Dựng nháp và duyệt:** lập khung chung đối chiếu vị trí, mắt nhìn và trạng thái đạo cụ đầu/cuối. Cho phép kế hoạch một cảnh dài chia nhiều asset ngắn, còn độ dài dựng theo cảm xúc. So với bản cũ trên cùng scene và mức tiếng trước khi sinh lại.
6. **Khóa rồi mới sinh:** giữ quy trình hiện có cho hình/âm/render. Chặn phiên bản khóa nếu biết thoại quá nhanh, subtitle không đọc kịp, đạo cụ nhảy, hoặc cú máy chính chạy khớp môi lỗi. Kiểm thủ công hình/âm ở đoạn người nói. Không xem một gate thoả số học là chứng nhận diễn xuất.

## Móc tích hợp, không thay pipeline đang chạy
- `making_movie/story_engine.py:3261`: lựa chọn router và fallback; `:3699` dựng beat sheet, `:3848` dựng dàn cảnh và thoại. Đặt lớp brief/treatment có phiên bản trước Pass 1; thêm bước thoại/đọc thử giữa Pass 2–3 và Pass 4. Fallback zero-quota giữ offline và trả thiếu dữ liệu thật, không âm thầm sinh mẫu generic rồi đánh dấu khóa.
- `making_movie/story_engine.py:1822` và `tools/kich_ban/validate_script.py:91`: thêm cổng ngắt bậc và phân cấp NOTE/WARN/BLOCK; không đụng ngầm schema cũ. Tách lỗi đo được khỏi đánh giá diễn xuất cần người xem.
- `making_movie/shot_director.py:3048`: chỉ chia shot sau khi biết audio mục tiêu và nhịp phản ứng. Giữ `SceneSpec`, `ShotSpec`, `EpisodePlan` đã dùng; có adapter cho brief mới.
- `making_movie/subtitle_engine.py:13`: giữ định dạng và giới hạn dòng, canh SRT theo đoạn thoại đã duyệt. TTS/lip-sync không được chữa câu dở bằng nén thời gian.

## Tiêu chí pilot trước khi đụng cả tập
- Một cảnh, có version khác; không sửa storyboard đang chạy. Cùng nhân vật, cùng premise, cùng mức nghe.
- Người xem không đọc brief trả lời: ai chưa ăn, vì sao đứa trẻ nhận ra, nó làm gì khác sau khi nhận ra. Không gợi ý đáp án trước.
- Lượt thoại không quá tốc độ validator, phụ đề mục tiêu ≤17, giới hạn 21 ký tự/giây. Đọc thử giọng thật có khoảng để phản ứng; số liệu sơ bộ chỉ là cổng kiểm.
- Mạch bát cơm/bát khoai, ngưỡng cửa và hướng nhìn khớp từng cú. Tắt tiếng vẫn hiểu hành động chính; chỉ nghe âm vẫn không phải nghe nhân vật giải thích mọi thứ.
- Có thể so A/B phần dựng nháp hoặc đọc thoại, ghi nhận lý do chọn bản hay hơn. Không triển khai render toàn bộ trước khi chủ dự án duyệt.
