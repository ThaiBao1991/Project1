# Phương án kiểm tra & nâng cấp Vocabulary App

## Tiếng Nhật · bản công khai ngày 10/12/2026

Đã phát hành 56 ngày biên tập và đối chiếu từng JSON trên GitHub Pages với bản trên máy. Trong đó có 47 hội thoại có bảng liên kết từng từ với lượt nói. Mỗi hội thoại có mười mục từ và sáu lượt. Chế độ học từ, ngữ pháp và phát âm Nhật–Việt đã được mở thử trên Chrome ở chiều rộng 390 px tại các ngày 36, 65, 90 và 929. [Học ngày 36](https://thaibao1991.github.io/Project1/?lang=ti%E1%BA%BFng_nh%E1%BA%ADt&day=36)

Từ ngày 105 còn 2.390 ngày để quyết định giữ hoặc sửa. Đối chiếu ban đầu bằng UniDic tìm thấy 689 ngày trong nhóm này có ít nhất một từ của bài trong lời thoại, kể cả dạng chia. Các bản dự thảo trên ổ D chưa tính vào số bài phát hành. Kiểm nghĩa theo ngữ cảnh trước khi thu, đặc biệt với các mục từ nhiều cách đọc như 下手.

## Đợt học giao tiếp Anh và Nhật · cập nhật ngày 09/12/2026

Mục tiêu là để người học nghe hiểu và trả lời được trong một tình huống ngắn trên cả Windows và PWA. Phạm vi đầu tiên gồm ngày 1–30 của hai khóa, tổng cộng 60 bài.

### Bản biên tập ngày 09/12/2026

**Đã hoàn thành danh sách 26 ngày tiếng Nhật.** Mỗi ngày có 10 mục từ với kana, romaji, nghĩa và ví dụ, bốn mẫu ngữ pháp và một tình huống gồm sáu lượt. Cả 260 từ đều có lượt nói xác định, kể cả khi động từ xuất hiện ở dạng chia. Toàn bộ 156 lượt có lời Nhật, bản dịch Việt và âm thanh của hai bản. Ngày 929 dùng ケータリング và ケークサレ khi đặt đồ ăn cho cuộc họp. Ngày 1232 dùng セルフレジ khi nhờ giúp ở quầy tự thanh toán. Danh mục nguồn lưu số lượt và dạng từ thực tế. [Hội thoại và từ mới của 26 ngày](../tools/lesson_edits/japanese_scenes.json)

**Tiếng Anh đã biên tập thêm 18 ngày** gồm 88, 89, 104, 110, 131, 137, 160, 169, 178, 189, 199, 201, 207, 212, 223, 226, 234 và 252. Đã sửa 17 đoạn lệch tình huống và giữ mạch kể của ngày 89 với các dạng *drizzling* và *sipping*. Có 108 lượt song ngữ và 129 liên kết từ–lượt nói. Đã hiệu đính nghĩa của 11 mục và câu hỏi ngày 212, tạo âm từ và nghĩa cho đủ 180 thẻ từ. Ngày 110 dùng từ quản lý dự án trong cuộc họp tiến độ. [Hội thoại và từ đích của 18 ngày](../tools/lesson_edits/english_scenes.json)

**Phần tiếng Anh tiếp theo bắt đầu từ ngày 261.** Sau khi đối chiếu 2.520 ngày, còn 2.237 hội thoại gốc sau ngày 252 chưa tìm thấy từ mới ở dạng viết nguyên vẹn. Đây là danh sách cần đọc. Người biên tập kiểm tra cả dạng biến đổi, từ viết tắt và nội dung của ngày rồi mới quyết định giữ hay thay kịch bản. Chẳng hạn, trước khi soạn cảnh cho ngày 269 cần xác định lại nguồn và nghĩa của mục *hong*. Bài chỉ có bảng chữ tiếp tục dùng phần chữ và cách đọc.

Gói thử hiện có 104 bài, gồm 60 bài luyện có hướng dẫn và 44 ngày giáo trình vừa biên tập. Hai khóa đầy đủ trên máy vẫn có 2.520 ngày mỗi khóa. Đã kiểm tra tệp âm của 44 ngày, chờ người nghe duyệt cách đọc, nhịp và độ tự nhiên. Bản công khai vẫn ở lần phát hành trước.

| Phạm vi | Thay đổi trong bản học thử | Kết quả đối chiếu |
|---|---|---|
| Anh 1–12 | Dùng phiên bản đang học trên GitHub Pages làm nguồn cho máy. Bộ thẻ từ hiện có đi theo phiên bản này. Giữ bản nguồn cũ ở ổ D. | Cả 12 ngày khớp từ, mẫu câu, câu thông dụng, ngữ pháp, trắc nghiệm và hội thoại gốc. |
| Nhật 4, 8, 9, 10, 15, 16, 22, 24, 25 | Biên tập 106 mục từ cùng ví dụ và cách đọc, cập nhật mẫu câu, ngữ pháp, câu hỏi và âm nguyên ngữ/tiếng Việt. Nhật 8 phân biệt 雲 (mây) với 霧 (sương mù), Nhật 15 viết マラソン, Nhật 16 dùng từ có âm ngắt trong cảnh chọn ảnh gia đình. | Chín bài trên Windows, JSON ngày và danh sách thẻ từ khớp nhau. Có 319 tệp âm cho từ, nghĩa và lời thoại song ngữ ở chín ngày. |
| Hội thoại chính Anh/Nhật 1–30 | Sửa 21 bài, gồm 17 lượt thoại thay lời. Mỗi bài có danh sách từ đích và lượt nói cụ thể. Giữ nguyên các lượt còn đúng tình huống. | 113 liên kết từ–lượt nói đạt trên cả 60 bài. Cả 60 tranh và 720 tệp MP3 trong bài luyện đều đọc được. |

Để học thử, chọn **Hôm nay** hoặc **Học tiếp**. Chọn **Từ vựng** để tra từ của ngày, hoặc **Hội thoại gốc của ngày** để mở tài liệu gốc. Ngày chỉ học chữ mở bảng chữ và cách đọc. Ngày Nhật 10 dùng スマホ khi hỏi cách dùng Internet tại quán. Ngày Nhật 24 dùng 値段, 現金 và カード ở quầy giày. Lời chào cửa hàng và cách dùng スマホ đã được đối chiếu với học liệu Irodori của Japan Foundation. [Lời chào ở cửa hàng](https://www.irodori.jpf.go.jp/assets/data/starter/pdf/X_L16.pdf#page=11) · [Từ スマホ trong hội thoại](https://www.irodori.jpf.go.jp/assets/data/starter/pdf/X_L02.pdf#page=13)

**Trước khi phát hành** còn 54 bài cần người thạo ngôn ngữ nghe duyệt, kiểm tra trên iPhone và Android thật, và thử luồng học với năm người. Sáu bài Anh/Nhật ngày 1, 7, 30 vẫn khớp bản đã duyệt. Có thể dựng lại gói thử riêng và xem cách ghi nhận kết quả thiết bị trong quy trình kiểm tra. [Quy trình nghiệm thu](AUDIT_WORKFLOW.md)

**Khi dựng lại giáo trình**, bộ bổ sung bỏ qua ngày thuần bảng chữ và giữ nội dung đã biên tập. Khi một bài cần bổ sung hoặc thay hội thoại lỗi, bộ này tìm đoạn có từ của ngày xuất hiện trong lời nói. Lần rà trước trên 20.160 ngày phát hiện 26 ngày tiếng Nhật cần xử lý, gồm 169, 194, 337, 416, 421, 448, 476, 503, 571, 581, 617, 622, 679, 694, 718, 883, 929, 1111, 1114, 1132, 1168, 1172, 1193, 1207, 1222 và 1232. Cả 26 ngày đã qua kiểm tra nguồn, bản web, thẻ từ và bản thu. Những đoạn trôi chảy nhưng lệch chủ đề vẫn cần đọc cùng giáo trình.

**Sau đợt Anh/Nhật**, ưu tiên các cụm kịch bản lặp ở ba khóa sau. Số lần lặp dùng để chọn mẫu. Mỗi ngày trong cụm cần được đọc cùng danh sách từ và chủ đề trước khi sửa.

| Khóa | Mẫu đã kiểm | Công việc biên tập tiếp theo |
|---|---|---|
| Hàn | Đoạn xã luận dùng thành ngữ xuất hiện ở 26 ngày. Ngày 305 có 아전인수 và dùng đúng từ này. Ngày 711 có 페인트 (sơn), ngày 2093 có 수신자 (người nhận). | Giữ đoạn của ngày 305. Chọn cảnh hỏi mua sơn cho 711 và xác nhận người nhận hàng cho 2093. Trước khi thu, sửa 평면 ở ngày 711 đang dịch là “máy bay”. |
| Nga | Một kịch bản lặp ở 52 ngày. Ngày 305 dạy гипотеза và выборка nhưng lời thoại nói về chuyện đùa ở văn phòng. Ngày 669 có послать (gửi), ngày 2142 có пользователю (cho người dùng). | Dùng bản thảo ở dưới cho 305. Ngày 669 nên nói về gửi thư và 2142 về gửi thông báo cho người dùng. Kiểm tra danh sách từ trước khi thu, nhất là поляна ở 2142 đang dịch sai thành “thanh toán bù trừ”. |
| Pháp | Một kịch bản lặp ở 268 ngày. Ngày 303 dạy xử lý việc bất ngờ nhưng lời mở nói về đề tài luận văn. Ngày 714 có métaux (các kim loại). Ngày 2154 trộn danh từ, tên riêng và chữ viết tắt. | Dùng bản thảo ở dưới cho 303. Ngày 714 có thể luyện hỏi về chất liệu. Sửa nghĩa của động từ maîtriser. Biên tập lại danh sách ngày 2154 trước khi chọn cảnh, đặc biệt “monet = tiền bạc” và “miley = dặm”. |

**Hai bản thảo cho vòng đọc tiếp theo** dùng đúng từ mới trong các ngày có danh sách từ phù hợp. Chúng đang ở bước biên tập văn bản, chưa đưa vào bản thu hoặc vào gói Anh/Nhật.

| Lượt | Nga 305 · Lập thí nghiệm so sánh hai cách học | Pháp 303 · Đổi phòng ngay trước buổi gặp |
|---|---|---|
| A | Какую гипотезу мы хотим проверить? — Mình muốn kiểm tra giả thuyết nào? | On a un imprévu. La salle est déjà occupée. — Có việc bất ngờ rồi. Phòng có người dùng mất rồi. |
| B | Что короткие занятия помогают лучше запоминать слова. — Rằng các buổi học ngắn giúp nhớ từ tốt hơn. | Pourtant, j'avais réservé pour dix heures. — Nhưng mình đã đặt phòng lúc mười giờ mà. |
| A | А какая у нас выборка? — Mẫu nghiên cứu của mình gồm những ai? | Il y a eu un malentendu sur la date. — Có sự hiểu lầm về ngày đặt. |
| B | Сорок студентов. Разделим их на две группы случайным образом. — Bốn mươi sinh viên. Mình sẽ chia họ ngẫu nhiên thành hai nhóm. | D'accord. Tu peux gérer l'accueil pendant que je cherche une autre salle ? — Được. Bạn lo đón khách trong lúc mình tìm phòng khác nhé? |
| A | Какие данные будем собирать? — Mình sẽ thu thập dữ liệu gì? | Oui. Je vais leur expliquer la situation et leur proposer un café. — Được. Mình sẽ giải thích tình hình và mời họ uống cà phê. |
| B | Через неделю проверим, сколько слов запомнил каждый студент. — Một tuần sau, mình sẽ kiểm tra xem mỗi sinh viên nhớ được bao nhiêu từ. | Merci, on va s'en sortir. — Cảm ơn bạn, mình sẽ xoay xở được. |

Đối chiếu 20.160 tệp ngày ở `web/data` ngày 08/12 phát hiện 197.714 vị trí từ vựng dùng hình giữ chỗ và 183.797 lượt thoại chưa có đường dẫn phát âm gốc theo lượt. Riêng tiếng Anh có 240 kịch bản khác nhau cho 2.520 ngày. Nguồn tiếng Nhật trên máy có 4.205 lượt tham chiếu âm gốc. Cả 60 bài giao tiếp của đợt này dùng bộ học liệu tại `web/lessons`.

| Tuần dự kiến | Việc thực hiện | Điều kiện chuyển bước |
|---|---|---|
| 1 | Đo ảnh giữ chỗ, kịch bản trùng, độ lệch giữa nguồn và web. Kiểm tra tệp thật trong ZIP. | Đã có công cụ rà theo khóa, ngày và phiên bản gói. Đã thử đóng lại tháng 1–2 tiếng Nhật. |
| 2 | Làm mẫu Anh và Nhật ngày 1, 7, 30 với tranh, hai vai, bản dịch và một câu hỏi nghe trong mỗi bài. | Chủ dự án đã duyệt cả sáu phiên bản ngày 08/12. |
| 3 | Viết và đối chiếu 27 tình huống còn lại của từng khóa với chủ đề ngày. | Đã đưa 54 tình huống mới vào Windows và PWA, mỗi bài có sáu lượt, bốn cụm từ và năm câu hỏi. |
| 4 | Tạo tranh và âm thanh cho 54 bài, rồi nghe duyệt theo lượt. Ghi lại bài cần sửa và tạo lại đúng đoạn. | Cả 60 bài có tranh phù hợp, hai giọng đích, bản dịch, tệp phát được và xác nhận đúng phiên bản. |
| 5 | Thử luồng Học tiếp, đóng vai, làm đủ năm câu, ôn câu sai, mở lại và học ngoại tuyến trên Windows, iPhone và Android. | Nộp trống hoặc đạt 3/5 giữ ngày ở trạng thái đang học. Đạt từ 4/5 mới hoàn thành. Câu sai nghe lại được khi đến hạn. |
| 6 | Cho năm người học thử, ghi nhận điểm vướng, chỉnh và kiểm tra lại trước khi phát hành. | Ít nhất bốn trong năm người tự mở và hoàn tất luồng học. Kiểm tra bản phát hành với đúng ngày, phiên bản ZIP và các tệp đã duyệt. |

Windows và Chrome ở kích thước 360 × 800 đã chạy đủ 60 bài, gồm nộp trống, 3/5, 4/5, làm lại và ôn câu sai. Chrome giải mã 720 đoạn có tín hiệu âm thanh, dài từ 0,60 đến 6,18 giây, và phát tiếp lượt thứ hai sau khi mở lại bài ngoại tuyến. WebKit trên Windows ở kích thước 390 × 844 đã chạy các bài ngày 2, 15, 29 ở cả hai ngôn ngữ.

54 bài mới đang chờ nghe duyệt. Cần kết quả trên iPhone, Android thật và kết quả của năm người học trước khi phát hành toàn bộ. [Quy trình kiểm tra và duyệt bài](AUDIT_WORKFLOW.md)

### Đối chiếu nội dung và luồng học ngày 09/12/2026

Trên Windows, ngày 22 tiếng Nhật có từ `chichi`, `haha` và điểm ngữ pháp về cách xưng hô trong gia đình. Trong bản thu, người con dùng 父 để nói về bố mình, bạn dùng お父さん để nhắc đến bố của người đối diện. Hội thoại gốc của giáo trình cùng ngày lại mở bằng 駅はどこですか。 (Nhà ga ở đâu?). Trước đợt sửa này, hai nút Học tiếp và Hội thoại dẫn đến hai đoạn đó. Trên web cũng gặp hiện tượng này khi đi từ Hôm nay vào tài liệu đầy đủ.

**Luồng học trên bản làm việc.** Học tiếp/Hôm nay và Hội thoại cùng mở bài luyện chính của ngày khi có bản thu. Tất cả, Từ vựng và Ngữ pháp mở tài liệu của cùng khóa, cùng ngày. Từ bài luyện có thể mở riêng hội thoại gốc. Ngày có hội thoại trong giáo trình nhưng chưa có bài luyện riêng dùng hội thoại của giáo trình. Ngày chỉ có bảng chữ cái mở bảng chữ và cách đọc. Nhật 1 và 2 có cả bảng chữ lẫn từ vựng giao tiếp nên vẫn có thể luyện nói.

#### Số liệu trước đợt biên tập ngày 09/12

Đã đọc 2.520 ngày của mỗi khóa trong `data/ai_courses` và đối chiếu với từng JSON ở `web/data`. Cột từ mới so theo danh sách từ và nghĩa tiếng Việt theo thứ tự. Cột hội thoại so chuỗi lượt nói ở ngôn ngữ đích sau khi chuẩn hóa hoa/thường và khoảng trắng. Cột cuối đếm số kịch bản gốc khác nhau trong 2.520 ngày của bản web trên máy.

| Khóa | Ngày khác từ mới | Ngày khác lời thoại gốc | Kịch bản gốc khác nhau trên web |
|---|---:|---:|---:|
| Anh | 12 | 10 | 240 |
| Nhật | 0 | 733 | 972 |
| Hàn | 0 | 0 | 408 |
| Nga | 0 | 0 | 289 |
| Pháp | 0 | 0 | 246 |
| Trung | 0 | 0 | 2.520 |
| Tây Ban Nha | 0 | 0 | 2.520 |
| Đức | 0 | 0 | 2.021 |

Tiếng Anh khác từ mới và ngữ pháp ở đúng ngày 1–12. Tiếng Nhật có 2.417 ngày khác trường nguồn tham khảo trong ngữ pháp. Sau khi bỏ riêng trường `references`, nội dung ngữ pháp khớp cả 2.520 ngày. Cả 60 JSON công khai của ngày 1–30 tiếng Anh và Nhật khớp bản xuất web trên máy về từ và nghĩa, ngữ pháp và lời thoại song ngữ. Danh mục bài luyện mới tại `lessons/pilot.json` trên Pages trả HTTP 404 khi kiểm tra ngày 09/12. [Giáo trình trên Pages](https://thaibao1991.github.io/Project1/) · [Kho media theo tháng](https://github.com/ThaiBao1991/VocabularyData)

#### Các trường hợp dùng để lập thứ tự biên tập ban đầu

| Ưu tiên | Bài đã đối chiếu | Việc cần làm và cách kiểm |
|---|---|---|
| 1 · Sửa từ nguồn trước khi thu | Nhật 4, 10 | Ngày 4 đang ghi `いらっしゃいべす` cho lời chào cửa hàng. Ngày 10 ghi `すぷふん` cho điện thoại thông minh. Xác minh cách viết, cách đọc và nghĩa, rồi đối chiếu lại mẫu câu, tranh và câu hỏi đang dùng mục đó. |
| 2 · Chọn mục tiêu chung của hai bản | Anh 1–12, đặc biệt 1 và 9 | Ngày 1 hai danh sách không có từ viết giống nhau. Bản máy dạy thuật ngữ phát âm, bản web dạy các từ như *cat*, *dog*, *sun*. Ngày 9, *bus* và *name* trong đoạn mua vé khớp bản web. Hai bản cùng có *book*, *pen*, *cat*, *dog*. Chọn một từ chung khi cần dạy cùng một tình huống, hoặc mô tả rõ mục tiêu đánh vần nếu đó là mục tiêu chính. |
| 3 · Sửa lời khi từ đích chưa xuất hiện | Anh 13, Nhật 11, 23 | Đoạn thực đơn Anh 13 dùng *crêpe*, còn danh sách từ mượn của ngày gồm *déjà vu*, *cliché*, *faux pas*. Có thể cho hai người đọc một câu quảng cáo rồi hỏi “Does that sound like a cliché?” để vẫn luyện được mục tiêu từ mượn. Nhật 11 có thể dùng リサイクル khi hỏi bỏ chai vào đâu. Nhật 23 có thể dùng 上司 hoặc 同僚 trong lúc giới thiệu nhân sự. |
| 4 · Nối từ đã học với lượt nói | Anh 25, 28 và Nhật 9, 22, 25 | Giữ những lượt tự nhiên. Anh 25 có *blue circle*, *red square*. Anh 28 có *charger*, *backpack* và câu chỉ vị trí *in the front pocket*. Nhật 9 dùng 教科書 và 先生 cho `kyoukasho` và `sensei`. Nhật 25 dùng ご飯, お茶 và 水 cho `gohan`, `ocha`, `mizu`. Khi duyệt, ghi từ nguồn, dạng xuất hiện và số lượt tương ứng. |
| 5 · Tách bài nhận mặt chữ khỏi bài có thể giao tiếp | Nhật 1–2, Anh 3, 17 | Với ngày chỉ học chữ, cho người học xem chữ và luyện âm. Với ngày có cả chữ và tình huống, giữ bài nói có ích. Anh 3 dùng nhầm *ship/sheep* để người nghe hỏi lại. Anh 17 vận dụng sở hữu cách *Sam’s* dù người nói không cần gọi tên thuật ngữ *apostrophe*. |

Trong 30 bài Anh, 4 đoạn không chứa nguyên dạng từ nào của giáo trình trên máy theo phép so từ/cụm trọn vẹn, không phân biệt hoa thường. Đó là ngày 1, 9, 13 và 17. Bốn trường hợp cần bốn quyết định khác nhau như bảng trên. Với tiếng Nhật, romaji, kana, kanji và dạng chia cần đối chiếu trong câu. Chẳng hạn `chichi` và 父 ở ngày 22 là cùng một mục từ theo đúng nghĩa trong lượt nói.

#### Nghiệm thu mỗi bài sau khi biên tập

1. Chốt nguồn theo khóa, ngày và phiên bản. Ghi các từ hoặc cấu trúc người học cần dùng, lượt nào yêu cầu họ nghe, lượt nào đến vai họ nói. Đối với bài thuần chữ/âm, ghi rõ âm hoặc cặp âm cần phân biệt.
2. Đọc liền mạch hai vai. Câu trả lời phải giải quyết câu hỏi trước đó. Đối chiếu nghĩa, ngôi xưng và cách nói với tình huống. Tranh cần giúp trả lời một câu hỏi nhìn thấy được, chẳng hạn phân biệt hình tròn xanh với hình vuông đỏ ở Anh 25.
3. Khi sửa lời, cập nhật bản dịch và câu hỏi phụ thuộc. Tái dùng tranh còn đúng cảnh và những MP3 có cùng văn bản, cùng giọng. Kiểm tra clip theo lượt, nghe ở 1× và thử dừng ở lượt dành cho người học. Khi đổi tệp đã duyệt, ghi nhận phiên bản mới sau khi nghe lại.
4. Thử trên Windows và PWA từ cả hai lối vào. Đổi qua từ vựng/ngữ pháp rồi quay lại đúng ngày và đúng lượt luyện. Kiểm tra bài thiếu bản thu, bài thuần bảng chữ, thiết bị ngoại tuyến và dữ liệu tiến độ có sẵn.
5. Làm trước các trường hợp lệch nguồn và lệch nội dung ở bảng trên. Mở rộng sang Hàn, Nga, Pháp sau khi lấy mẫu những kịch bản lặp theo các chủ đề khác nhau. Chỉ tải gói media của tháng cần kiểm khi tệp chưa có trên máy. Trước khi xuất bản, đối chiếu JSON ngày, bản đồ media, bản ghi âm và dấu duyệt của bài.

Các mục dưới đây ghi lại phương án ngày 19/11/2026.

## 1. Baseline hiện tại

| Hạng mục | Số đo |
|---|---:|
| Nội dung | 8 khóa × 2.520 ngày |
| Audit nội dung | **0 FAIL** |
| Mẫu câu / câu thông dụng / ngữ pháp / hội thoại | tối thiểu 4 / 5 / 2 / 1 mỗi ngày |
| Quiz | 3 ngữ pháp + 3 câu thông dụng + 8 từ vựng + 2 mẫu câu |
| Template cũ / câu sai hệ chữ | **0 / 0** |
| Tiếng Anh | IPA **97,6%**, 0 chữ Hàn/Trung, 0 từ tục |
| Tiếng Nhật | 46 Hiragana + 46 Katakana |
| Lighthouse | **Accessibility 100 · Best Practices 100 · SEO 100** |
| Đổi ngôn ngữ trong khóa học | **68 ms local**, ~130 ms Pages |
| Render lõi 1 ngày | **6 ms** |
| Render phần còn lại | ~268 ms (idle) |
| Bấm ←/→ sau prefetch | ~20 ms |
| `web/data` | 0,58 GB |
| `data/media` | 2,07 GB (MP3 1,80 GB) |
| `data/ai_courses` | 1,06 GB |
| Repo `VocabularyData` | 2,82 GB |
| Repo `Project1` | 5,48 GB ⚠️ gần ngưỡng 5 GB |
| Media | Nhật/Trung 2.520 ✅; Anh 1.270, Hàn 1.156, Tây 926, Nga/Pháp/Đức 600 |

## 2. Khung quyết định

Mỗi tính năng chấm:

- **Giá trị học tập** 1–5.
- **Công sức** S (≤1 ngày), M (2–4 ngày), L (>1 tuần).
- **Rủi ro** thấp/trung/cao.
- **Chi phí dữ liệu** (thêm bao nhiêu KB/ngày hoặc GB media).

Chỉ làm khi:
- Giá trị ≥ 4, công sức ≤ M, rủi ro thấp/trung; hoặc
- Giá trị 5, công sức L nhưng có thể làm từng phần.

## 3. Bảng ưu tiên

| Tính năng | Giá trị | Công sức | Rủi ro | Quyết định |
|---|---:|---|---|---|
| **Settings**: cỡ chữ, theme sáng/tối, tốc độ audio, giọng đọc, giảm chuyển động | 5 | S | Thấp | **Làm ngay** |
| **Progress dashboard**: streak, lịch tháng, ngày đã học, điểm quiz | 5 | M | Thấp | **Làm ngay** |
| **Chọn ngày nâng cao**: modal tìm theo tiêu đề, ngày đã học, gần đây | 4 | M | Thấp | **Làm ngay** |
| **Lịch sử quiz + câu sai** | 4 | S | Thấp | **Làm ngay** |
| **Cache từ vựng bằng IndexedDB** | 4 | M | Thấp | Nên làm |
| **Tải offline tháng hiện tại** (nút tải + tiến độ) | 5 | M | Trung | Nên làm |
| **Quiz nghe / điền từ / gõ đáp án** | 5 | L | Trung | Nên làm từng phần |
| **Đưa câu quiz sai vào SRS** | 5 | M | Thấp | Nên làm |
| **Ghi chú / bookmark từng từ, từng ngày** | 4 | M | Thấp | Nên làm |
| **Export/Import tiến độ JSON** | 4 | S | Thấp | Nên làm |
| **Luyện phát âm**: ghi âm, nghe lại, so sánh | 4 | M | Trung | Cân nhắc |
| **Grammar/Pattern Index** toàn khóa | 4 | M | Thấp | Nên làm |
| **Bảng chữ cái Hàn / Nga** | 4 | S | Thấp | Nên làm |
| **IPA/phiên âm cho khóa khác** | 4 | M | Trung | Cân nhắc |
| **Nén audio Opus 24k** | 3 | M | Trung (Safari) | Cân nhắc |
| **Nén lại media Trung/Nhật đã upload** | 3 | L | Trung | Cân nhắc |
| **Gzip manifest / bỏ field JSON rỗng** | 2 | S | Thấp | Chỉ khi cần |
| **Squash history `gh-pages`** | 3 | M | Cao | Chỉ khi repo > 5 GB |
| **Tách web data / R2** | 4 | L | Trung | Khi repo > 4,5–5 GB |
| **Cloud sync 2 chiều** | 2 | L | Cao | **Không làm** |
| **AI chat/gia sư trên điện thoại** | 3 | L | Cao (quota) | **Không làm** |
| **Video bài giảng** | 2 | L | Cao (dung lượng) | **Không làm** |
| **Social/leaderboard** | 1 | L | Cao (server) | **Không làm** |
| **Rewrite React/Vue** | 1 | L | Cao | **Không làm** |

## 4. Nhóm P0 — làm trong 1–2 tuần

### 4.1. Settings
- Cỡ chữ: 90 / 100 / 110 / 120%.
- Theme: tối (mặc định), sáng, theo hệ thống.
- Tốc độ audio: 0,75× / 1× / 1,25×.
- Giọng đọc: chọn voice của `speechSynthesis` theo ngôn ngữ.
- Giảm chuyển động.
- Lưu `localStorage` key `vocabapp_settings_v1`.
- Test: reload giữ setting; Lighthouse vẫn 100; audio đổi tốc độ đúng.

### 4.2. Progress dashboard
Dữ liệu đã có:
- `vocabapp_ai_progress_<khóa>`: `completed_days`, `quiz_scores`, `last_day`.
- `vocab_srs_v1_<khóa>`.
Hiển thị:
- Streak ngày học.
- Lịch 30 ngày gần nhất (màu theo số ngày hoàn thành).
- Tổng ngày đã học / 2.520.
- Điểm quiz trung bình, cao nhất.
- Nút “Học tiếp ngày X”.
- Test: inject dữ liệu giả, kiểm tra số liệu; reload giữ nguyên.

### 4.3. Chọn ngày nâng cao
- Modal “Chọn ngày”:
  - Ô tìm theo tiêu đề ngày.
  - Tab: Tất cả / Đã học / Chưa học / Gần đây.
  - 20 ngày gần nhất.
- Dùng `index.json` (2.520 tiêu đề, ~100 KB) tải lazy khi mở modal.
- Vẫn giữ ô nhập nhanh hiện tại.
- Test: tìm “2509”, “kinh doanh”, chọn đúng; đóng/mở không tải lại.

### 4.4. Lịch sử quiz + câu sai
- Lưu `quiz_history` theo ngày: điểm, thời gian, danh sách câu sai.
- Trang “Kết quả học tập” trong progress dashboard.
- Nút “Luyện lại câu sai”.
- Test: làm quiz sai 3 câu → lịch sử ghi 3; luyện lại đúng.

### 4.5. Tối ưu list view
- Cache `vocabularies` đã parse vào **IndexedDB** theo `(slug, version)`.
- Lần đầu vẫn tải 5–7 MB; lần sau đọc IDB < 300 ms.
- Có thể chia file từ vựng thành 4–6 chunk nếu cần first paint < 1 s.
- Mục tiêu: list first render < 1,5 s (4G), lần sau < 300 ms.
- Test: xoá IDB → đo; reload → đo; đổi ngôn ngữ qua lại.

### 4.6. Tải offline tháng hiện tại
- Nút “Tải offline tháng này” trong course header.
- Tải gói `mXX.zip` của tháng hiện tại, giải nén/cache vào CacheStorage.
- Hiện tiến độ, dung lượng; cho xoá.
- Kiểm tra offline thật: DevTools Offline → mở ngày trong tháng đã tải.
- Test: tải tháng 84, tắt mạng, mở ngày 2509.

## 5. Nhóm P1 — 2–4 tuần

### 5.1. Quiz đa dạng
- Nghe audio → chọn nghĩa.
- Điền từ vào chỗ trống.
- Gõ đáp án (so khớp chuẩn hoá).
- Giữ quiz trắc nghiệm cũ.
- Cần kiểm tra dữ liệu: audio/meaning có sẵn; không cần AI.

### 5.2. Câu sai → SRS
- Khi nộp quiz, đưa từ/câu sai vào queue SRS của ngày.
- Ôn tập ưu tiên câu sai.
- Tránh trùng với SRS từ vựng hiện có.

### 5.3. Ghi chú / bookmark
- Lưu theo `slug + day + word`.
- Hiện icon bookmark cạnh từng từ, ghi chú ngắn.
- Trang “Đã lưu” trong dashboard.

### 5.4. Export/Import tiến độ
- Xuất JSON: progress, SRS, settings, bookmarks.
- Nhập: kiểm tra version, merge/overwrite có xác nhận.
- Dùng để chuyển máy, không phải cloud sync.

### 5.5. Grammar/Pattern Index
- Tổng hợp `grammar` + `sentence_patterns` 8 khóa.
- Tìm theo mẫu/cấu trúc, lọc theo cấp N5→N1.
- Link tới ngày chứa mẫu.

### 5.6. Bảng chữ cái Hàn/Nga
- Hangul 40 âm cơ bản + batchim.
- Cyrillic 33 chữ + phiên âm.
- Dùng lại component `alphabet` của Nhật.

## 6. Nhóm P2 — chỉ khi cần

- **Opus 24k**: giảm thêm 25–35% audio; test Safari/iPhone trước.
- **Nén lại media Trung/Nhật đã upload**: tải gói cũ → nén → upload; giảm ~0,4–0,6 GB remote.
- **Gzip manifest**: giảm ~140 MB local; không giảm repo GitHub.
- **Squash `gh-pages`**: giảm mạnh repo `Project1`; force-push, cần backup + xác nhận.
- **R2/tách repo web data**: khi `Project1` > 5 GB hoặc `VocabularyData` > 4,5 GB.

## 7. Kế hoạch kiểm thử

### 7.1. Tự động
```powershell
python -X utf8 tools\test_web_contract.py
python -X utf8 tools\test_content_quality.py
python -X utf8 tools\audit_all.py
python -X utf8 tools\verify_online.py
```

### 7.2. Performance budget
| Chỉ số | Mục tiêu |
|---|---:|
| Đổi ngôn ngữ trong course | ≤ 300 ms |
| Render lõi 1 ngày | ≤ 100 ms |
| Render đầy đủ 1 ngày | ≤ 800 ms |
| List first render (4G) | ≤ 1,5 s |
| List lần sau (IDB) | ≤ 300 ms |
| TTI trang đầu (4G) | ≤ 2,5 s |
| JS heap | ≤ 120 MB |
| 1 file ngày | ≤ 80 KB |
| `web/data` | ≤ 800 MB |
| LCP mobile | ≤ 2,5 s |

### 7.3. Thiết bị
- iPhone Safari 16/17.
- Android Chrome máy yếu (RAM 3–4 GB).
- Desktop Chrome/Edge.
- Chế độ offline.
- Màn hình 360×640, 390×844, 768, 1280.

### 7.4. Accessibility
- Lighthouse ≥ 98 (hiện 100).
- Keyboard-only: tab, enter, escape modal.
- Screen reader: select ngôn ngữ, ngày, quiz.
- Contrast, focus ring, `prefers-reduced-motion`.

### 7.5. Regression checklist
- Đổi ngôn ngữ Anh ↔ Trung ↔ Nhật.
- Nhập ngày, ←/→, reload nhớ ngày.
- Quiz, audio, ảnh, SRS, luyện viết.
- Offline mở ngày đã cache.
- Không lỗi console.
- `sw.js` version mới.

### 7.6. Rollback
- Lỗi UI: revert commit + deploy lại.
- Lỗi cache: tăng `sw.js` version.
- Lỗi dữ liệu: dùng `course.json` gốc/overlay; không xoá media đã upload.

## 8. Thứ tự triển khai đề xuất

1. **Settings + Progress dashboard + Quiz history** (tuần 1).
2. **Chọn ngày nâng cao + IndexedDB list cache** (tuần 1–2).
3. **Tải offline tháng + Quiz nghe/điền từ** (tuần 2–3).
4. **Câu sai → SRS + bookmark/notes + Export/Import** (tuần 3–4).
5. **Grammar index + bảng chữ cái Hàn/Nga** (tuần 4).
6. Chỉ sau đó mới xét Opus/R2/squash history.

## 9. KPI thành công

- Giảm thời gian mở list lần 2 xuống < 300 ms.
- 100% ngày học có thể mở offline sau khi bấm tải tháng.
- Tăng số ngày hoàn thành/quiz làm lại (đo local, không gửi server).
- Giữ Lighthouse 100 và audit 0 FAIL.
- `web/data` < 800 MB; `VocabularyData` < 4,5 GB; `Project1` < 5 GB.

## 10. Kết luận

**Nên làm ngay:** Settings, Progress dashboard, chọn ngày nâng cao, lịch sử quiz, cache từ vựng, offline tháng.

**Nên làm tiếp:** quiz nghe/điền từ, câu sai → SRS, bookmark/notes, export/import, grammar index, bảng chữ cái Hàn/Nga.

**Không nên làm:** cloud sync 2 chiều, AI chat trên điện thoại, video, social, rewrite framework.

**Chỉ làm khi có nhu cầu rõ:** Opus 24k, nén lại media đã upload, squash history, R2.
