"""Course 2: Ngữ Pháp HSK 4–5, Bẫy Hán-Việt, Thành Ngữ 4 Chữ (成语) & Đời Sống Số Hiện Đại (75 Days)."""

from __future__ import annotations

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, make_day, make_unit, unit_from_rows

ARCH = "research_humanities_lang"

# ─── CHAPTER 1: LIÊN TỪ PHỨC HỢP NHƯỢNG BỘ – ĐIỀU KIỆN – TĂNG TIẾN HSK 4–5 (16 DAYS) ───
U1_1 = unit_from_rows(
    "zh2_u01_concessive_adversative_conjunctions",
    "Liên Từ Chuyển Ý & Nhượng Bộ Đa Tầng (`虽然...但是/却`, `尽管`, `即使/哪怕`, `固然`, `反而`)",
    "Kiểm soát vị trí chủ ngữ trước/sau liên từ và phân biệt nhượng bộ sự thật đã xảy ra với giả định cực đoan.",
    [
        (
            "zh2_d01_suiran_danshi_que_placement",
            "Cặp chuyển ý `虽然...但是/可是` và Phó từ chuyển hướng `却 (què)` luôn đứng SAU chủ ngữ",
            "Quy tắc sắt: `但是/可是` đứng đầu mệnh đề (trước hoặc sau chủ ngữ), nhưng `却` là phó từ BẮT BUỘC đứng SAU chủ ngữ và TRƯỚC động từ (`他很年轻，经验却很丰富`, tuyệt đối không viết `却他...`); vị trí chủ ngữ đứng trước `虽然` khi 2 vế cùng chủ ngữ",
            "Bài luyện tái cấu trúc 20 câu văn viết HSK 4 kết hợp `虽然...但是...` và `却` không đặt sai vị trí chủ ngữ",
            ["suiran_danshi_que", "vi_tri_pho_tu_que_sau_chu_ngu", "quy_tac_chu_ngu_lien_tu", "chuyen_y_hsk4"],
            2,
        ),
        (
            "zh2_d02_jinguan_vs_jishi_napa",
            "Phân biệt Nhượng bộ sự thật `尽管...还是` và Nhượng bộ giả định `即使 / 哪怕...也`",
            "`尽管` đi với sự thật khách quan đã/đang diễn ra (`尽管下着大雨，他还是准时到了`); `即使` và `哪怕` (khẩu ngữ mạnh hơn) đi với giả định chưa xảy ra hoặc tình huống cực đoan (`即使失败一百次，我也不放弃`)",
            "Bảng đối chiếu 18 tình huống thực tế vs giả định kèm đoạn phát biểu cam kết vượt khó trong công việc",
            ["phan_biet_jinguan_va_jishi", "nhuong_bo_su_that_gia_dinh", "lien_tu_napa_ye", "logic_cau_ghep_hsk4"],
            2,
        ),
        (
            "zh2_d03_guran_buguo_raner_formal",
            "Nhượng bộ thừa nhận một phần `固然...但是/不过` và Chuyển ý trang trọng `然而 / 可见`",
            "Dùng `固然` công nhận điểm hợp lý của đối phương trước khi đưa luận điểm chính (`钱固然重要，但健康更重要`); dùng `然而` thay `但是` trong báo chí – bài luận trang trọng HSK 5",
            "Đoạn văn tranh biện 220 chữ về cân bằng thu nhập và sức khỏe áp dụng `固然...不过` và `然而`",
            ["nhuong_bo_thua_nhan_guran", "lien_tu_trang_trong_raner", "lap_luan_phan_bien_hsk5", "van_viet_chinh_luan"],
            2,
        ),
        (
            "zh2_d04_faner_contrary_expectation",
            "Phó từ ngược kỳ vọng `反而 (fǎn'ér)` đối chiếu với `相反 (xiāngfǎn)` đầu mệnh đề",
            "`反而` đứng sau chủ ngữ chỉ kết quả trái ngược hoàn toàn với dự tính thông thường (`吃药以后病没好，反而更严重了`); `相反` là liên từ/tính từ đứng đầu câu có dấu phẩy (`结果正好相反 / 相反，他很冷静`)",
            "Bộ 20 câu xử lý lỗi nhầm `反而 vs 相反` và viết phân tích 3 tình huống phản tác dụng trong quản lý thời gian",
            ["phan_biet_faner_va_xiangfan", "ket_qua_nguoc_ky_vong", "pho_tu_lien_ket_hsk4", "sua_loi_dung_tu_noi"],
            2,
        ),
        (
            "zh2_d05_budan_faner_negative_escalation",
            "Cấu trúc phủ định leo thang `不但不 / 不但没...反而...` trong phản biện và đánh giá",
            "Kết hợp phủ định vế đầu với kết quả ngược chiều ở vế sau (`他不但没道歉，反而怪我太敏感`); lưu ý dùng `不` cho ý chí/tính chất và `没` cho hành động quá khứ",
            "Kịch bản phản hồi dịch vụ khách hàng và đánh giá dự án sử dụng chuẩn cấu trúc `不但没...反而...`",
            ["budan_mei_faner", "phu_dinh_leo_thang", "phan_hoi_dich_vu_tieng_trung", "cau_ghep_chuyen_huong"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U1_2 = unit_from_rows(
    "zh2_u02_conditional_hypothetical_conjunctions",
    "Liên Từ Điều Kiện Cần – Đủ – Bất Luận – Giả Định (`只要/只有`, `无论/不管`, `一旦`, `要不是`)",
    "Diễn đạt chặt chẽ mọi mối quan hệ điều kiện, ngoại lệ và giả định trái ngược quá khứ trong HSK 4–5.",
    [
        (
            "zh2_d06_zhiyao_jiu_vs_zhiyou_cai",
            "Phẫu thuật Điều kiện đủ `只要...就` và Điều kiện cần duy nhất `只有...才`",
            "`只要努力就能成功` (nỗ lực là đủ, có thể còn cách khác) vs `只有输入密码才能打开` (con đường duy nhất bắt buộc); vị trí của `才` luôn đứng ngay trước động từ không mang `了` ở cuối câu",
            "20 bài tập biến đổi sắc thái điều kiện trong quy định công ty, hướng dẫn kỹ thuật và lời khuyên học tập",
            ["dieu_kien_du_zhiyao_jiu", "dieu_kien_can_zhiyou_cai", "cam_dung_le_voi_cai", "logic_dieu_kien_hsk4"],
            2,
        ),
        (
            "zh2_d07_wulun_buguan_universal_condition",
            "Điều kiện bất biến `无论 / 不管...都 / 也`: Bắt buộc đi kèm yếu tố nghi vấn hoặc chọn lựa",
            "Quy tắc sống còn: Sau `无论` (văn viết) và `不管` (khẩu ngữ) PHẢI có đại từ nghi vấn (`谁, 什么, 多么`), cấu trúc `A 还是 B` hoặc chính–phản `V不V` (`无论遇到多大的困难，我们都要坚持`; CẤM viết `无论困难很大`!)",
            "Bảng sửa 15 câu lỗi thiếu yếu tố nghi vấn sau `无论/不管` + viết bản tuyên ngôn nguyên tắc làm việc chuyên nghiệp",
            ["wulun_buguan_dou", "bat_buoc_yeu_to_nghi_van", "phan_biet_wulun_va_jinguan", "van_phong_cam_ket_hsk4"],
            2,
        ),
        (
            "zh2_d08_yidan_jiu_chufei_fouze",
            "Điều kiện bước ngoặt `一旦...就`, Ngoại lệ duy nhất `除非...否则 / 才` và Cảnh báo `不然 / 要不然`",
            "`一旦错过机会就很难再找回来` (một khi sự việc xảy ra sẽ kéo theo hệ quả tất yếu); hai khung chuẩn của `除非`: `除非你亲自去，否则他不会同意` và `除非减价，我才买`",
            "Đoạn phân tích rủi ro hợp đồng và quy tắc an toàn thông tin cá nhân vận dụng `一旦...就` và `除非...否则`",
            ["dieu_kien_buoc_ngoat_yidan", "cau_truc_chufei_fouze", "canh_bao_buran_yaoburan", "phan_tich_he_qua_hsk5"],
            2,
        ),
        (
            "zh2_d09_counterfactual_yaobushi_zaojiu",
            "Giả định trái ngược quá khứ `要不是 / 若非...早就...了` và Giả định văn viết `假如 / 倘若 / 万一`",
            "Diễn đạt sự may mắn/biết ơn: `要不是你及时提醒，我早就忘得一干二净了`; phân biệt `万一` (phòng hờ rủi ro tỷ lệ nhỏ nhưng bất lợi: `万一下雨怎么办？`) với `假如/倘若`",
            "Thư cảm ơn đồng nghiệp hỗ trợ xử lý sự cố và kế hoạch dự phòng rủi ro chuyến đi dùng `要不是...早就` & `万一`",
            ["gia_dinh_trai_qua_khu_yaobushi", "phong_ngua_rui_ro_wanyi", "jiaru_tangruo_van_viet", "thu_cam_on_tieng_trung"],
            2,
        ),
        (
            "zh2_d10_shangqie_hekuang_bielun",
            "Cấu trúc suy luận bậc thang `尚且...何况` (huống hồ) và `别说 / 且不说...连...也`",
            "`大人尚且觉得累，何况一个五岁的孩子呢？` (lấy cái khó/cao hơn làm bàn đạp suy ra cái hiển nhiên hơn); khẩu ngữ tương đương `别说跑五公里了，我现在连走路都没力气`",
            "Bài luyện viết 15 câu lập luận sắc bén thuyết phục khách hàng và tranh luận nhóm dùng `尚且...何况` và `别说...连...都`",
            ["suy_luan_shangqie_hekuang", "cau_truc_bieshuo_lian_dou", "lap_luan_bac_thang_hsk5", "thuyet_phuc_doi_tac"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U1_3_DAYS = unit_from_rows(
    "zh2_u03_progressive_preference_causal_links",
    "Liên Từ Tăng Tiến, Đánh Đổi Chọn Lựa (`与其...不如`, `宁可...也不`) & Nhân Quả Văn Viết",
    "Làm chủ mạch văn nghị luận trung–cao cấp khi cân nhắc lợi hại và giải thích nguyên nhân sâu xa.",
    [
        (
            "zh2_d11_yuqi_buru_vs_ningke_yebu",
            "Cân nhắc thiệt hơn `与其 A 不如 B` (thà B còn hơn A) vs Quyết tâm đánh đổi `宁可 A 也不 B`",
            "Tránh nhầm thứ tự hai vế: trong `与其在家等，不如主动去找他`, vế SAU `不如` là lựa chọn được chọn; ngược lại trong `我宁可自己吃亏，也不占别人的便宜`, vế SAU `宁可` là điều chấp nhận chịu đựng để tránh vế sau `也不`",
            "Bảng đối chiếu đảo vế 16 tình huống ra quyết định nghề nghiệp – tài chính dùng `与其...不如` và `宁可...也不/也要`",
            ["yuqi_buru_chon_ve_sau", "ningke_yebu_chon_ve_dau", "so_sanh_danh_doi_hsk5", "tranh_nham_thu_tu_ve_cau"],
            2,
        ),
        (
            "zh2_d12_causal_yinwei_jiran_zhisuoyi",
            "Tam giác Nhân quả: `因为...所以` (nguyên nhân mới) — `既然...就` (tiền đề đã biết) — `之所以...是因为`",
            "`既然你已经决定了，我就支持你` (`既然` nêu sự thật hai bên đều đã rõ để đưa ra đề nghị/suy luận ở vế sau); `他之所以成功，是因为他比别人更专注` (đảo kết quả lên đầu câu để nhấn mạnh nguyên nhân cốt lõi)",
            "Đoạn phân tích nguyên nhân thành công của một thương hiệu 250 chữ phối hợp cả `既然...就`, `之所以...是因为` và `由于/因此`",
            ["phan_biet_yinwei_va_jiran", "nhan_manh_nguyen_nhan_zhisuoyi", "youyu_yinci_van_viet", "phan_tich_nhan_qua_hsk5"],
            2,
        ),
        (
            "zh2_d13_progressive_bujin_shenzhi_bingqie",
            "Mạch tăng tiến đa tầng `不仅 / 不光...而且...甚至` và Liên từ nối động từ/tính từ `并且 / 而`",
            "Xây dựng câu văn dồn lớp ý từ nhẹ đến đỉnh điểm với `甚至` (`他不仅会说汉语，而且说得像北京人一样地道，甚至能写古诗`); khi nào dùng `并且` nối hai cụm động từ thay vì `和` (chỉ nối danh từ!)",
            "Bài sửa lỗi dùng sai `和` để nối hai mệnh đề kiểu tiếng Việt và viết đoạn giới thiệu hồ sơ năng lực ứng viên ấn tượng",
            ["tang_tien_bujin_shenzhi", "phan_biet_he_va_bingqie", "cam_dung_he_noi_hai_cau", "viet_ho_so_ung_vien_han_ngu"],
            2,
        ),
        (
            "zh2_d14_preposition_frames_duiyu_guanyu_zhiyu",
            "Phân biệt 3 giới từ mở đầu chủ đề hay nhầm nhất: `对于 — 关于 — 至于`",
            "`对于` chỉ đối tượng của thái độ/nhận thức (đứng đầu câu hoặc sau chủ ngữ: `我们对这个问题很重视`); `关于` chỉ phạm vi chủ đề rộng (CHỈ đứng đầu câu và làm định ngữ `关于中国文化的书`); `至于` chuyển sang chủ đề phụ tiếp theo (`至于价格，我们可以再商量`)",
            "Bộ 24 câu trắc nghiệm giải thích sâu `对于/关于/至于` + biên bản tóm tắt cuộc họp 3 nội dung chuyển ý mượt mà",
            ["phan_biet_duiyu_guanyu_zhiyu", "gioi_tu_mo_dau_chu_de", "chuyen_de_tai_zhiyu", "ngu_phap_trung_cap_hsk4"],
            2,
        ),
        (
            "zh2_d15_preposition_frames_zai_kanlai_suizhe",
            "Khung trạng ngữ học thuật: `在...看来`, `随着...的发展`, `根据 / 按照` & `通过...的方式`",
            "`在我看来 / 在专家看来` (dưới góc nhìn của...), `随着科技的快速发展` (`随着` bắt buộc đi kèm danh từ hóa có sự biến đổi, không đi với tính từ đơn!), `根据规定` (dựa trên căn cứ) vs `按照要求` (làm đúng theo quy trình)",
            "Mở bài chuẩn học thuật cho 5 chủ đề nghị luận xã hội HSK 5 dùng `随着..., 在...看来, 根据...`",
            ["khung_cau_suizhe_zai_kanlai", "phan_biet_genju_va_anzhao", "mo_bai_nghi_luan_hsk5", "cau_truc_danh_hoa_su_phat_trien"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)["days"]
U1_3_DAYS.append(
    make_day(
        "zh2_d16_review_complex_conjunctions_hsk4_5",
        "Ôn tập tích lũy Chương 1: Sơ đồ hóa Hệ thống Liên từ & Giới từ Phức hợp HSK 4–5",
        "Tổng đối chiếu `虽然/尽管/即使`, `只要/只有/无论/一旦/除非`, `与其...不如 vs 宁可...也不`, `既然/之所以` và `对于/关于/至于`",
        "Bài kiểm tra nối mệnh đề 35 câu và viết bài bình luận ngắn 300 chữ liên kết chặt chẽ bằng tối thiểu 10 cặp liên từ",
        keywords=["on_tap_lien_tu_phuc_hop", "kiem_tra_logic_cau_ghep", "tong_hop_gioi_tu_hsk5"],
        lesson_type="review",
        difficulty=2,
        archetype=ARCH,
    )
)
U1_3 = make_unit(
    "zh2_u03_progressive_preference_causal_links",
    "Liên Từ Tăng Tiến, Đánh Đổi Chọn Lựa (`与其...不如`, `宁可...也不`) & Nhân Quả Văn Viết",
    "Làm chủ mạch văn nghị luận trung–cao cấp khi cân nhắc lợi hại và giải thích nguyên nhân sâu xa.",
    U1_3_DAYS,
    difficulty="beginner",
)

# ─── CHAPTER 2: BẪY TỪ HÁN-VIỆT LỆCH NGHĨA & PHẪU THUẬT CẶP TỪ CẬN NGHĨA HSK 4–5 (15 DAYS) ───
U2_1 = unit_from_rows(
    "zh2_u04_sino_vietnamese_false_friends",
    "Phá Bẫy Từ Đồng Hình Hán-Việt Khác Nghĩa Hoàn Toàn (False Friends Trung – Việt)",
    "Biến vốn từ Hán-Việt thành vũ khí sắc bén thay vì rơi vào bẫy ghép chữ ngô nghê gây hiểu lầm tai hại.",
    [
        (
            "zh2_d17_false_friends_daily_life_1",
            "Bẫy Hán-Việt Đời sống: `意思, 东西, 小心, 走, 汤, 方便, 老婆, 先生, 小姐`",
            "Tại sao `走` hiện đại là 'đi bộ' (chạy là `跑`), `汤` là 'canh/súp' (nước nóng là `热水`), `东西` là 'đồ vật' (không phải đông tây), `去方便一下` là 'đi vệ sinh', và cẩn trọng sắc thái vùng miền của `小姐` (thay bằng `女士 / 美女 / 服务员`)",
            " Sổ tay 25 từ 'bạn giả Hán-Việt' đời sống thường nhật kèm câu hội thoại tình huống dở khóc dở cười khi dịch nhầm",
            ["bay_han_viet_doi_song", "zou_di_bo_tang_canh", "cach_xung_ho_nushi_xiansheng", "false_friends_trung_viet_1"],
            3,
        ),
        (
            "zh2_d18_false_friends_workplace_attitude",
            "Bẫy Hán-Việt Công sở: `检讨, 困难, 态度, 表现, 批评, 骄傲, 辛苦, 厉害, 随便`",
            "`写检讨` trong tiếng Trung nặng nề là 'viết bản kiểm điểm nhận lỗi' (khác tiếng Nhật/Hán-Việt 'xem xét'); `骄傲` vừa xấu (kiêu ngạo) vừa tốt (tự hào `为你感到骄傲`); `厉害` vừa là giỏi xuất sắc vừa là dữ dội/nghiêm trọng",
            "Bảng phân tích sắc thái khen – chê của 20 từ Hán-Việt nơi công sở và bài luyện viết đánh giá nhân sự chuẩn mực",
            ["bay_han_viet_cong_so", "jiantao_kiem_diem_jiaao_tu_hao", "da_nghia_lihai_suibian", "sac_thai_tu_vung_cong_viec"],
            3,
        ),
        (
            "zh2_d19_false_friends_academic_legal_social",
            "Bẫy Hán-Việt Xã hội & Văn viết: `风流, 牺牲, 处分, 宣传, 热闹, 紧张, 感动 vs 感冒, 合同`",
            "`处分` là 'xử phạt kỷ luật' (không phải định đoạt tài sản); `宣传` mang sắc thái trung tính/tích cực 'truyền thông quảng bá' trong tiếng Trung; `紧张` vừa là hồi hộp căng thẳng vừa là khan hiếm (`时间很紧张, 资金紧张`)",
            "Bài dịch đối chiếu 18 câu thông báo nội bộ và tin tức xã hội tránh dịch máy móc âm Hán-Việt sang tiếng Việt sượng",
            ["bay_han_viet_van_viet", "chufen_ky_luat_jinzhang_khan_hiem", "xuanchuan_truyen_thong", "dich_thoat_am_han_viet"],
            3,
        ),
        (
            "zh2_d20_productive_sino_vietnamese_sound_laws",
            "Quy luật chuyển âm Hệ thống Hán – Việt giúp nhân 3 tốc độ đoán từ học thuật HSK 5–6",
            "Đối ứng thanh mẫu – vận mẫu có quy luật: `j/q/x <-> g/k/h/t/x` (`经济 jīngjì kinh tế, 科学 kēxué khoa học`), `zh/ch/sh <-> tr/s/th` (`政治 zhèngzhì chính trị, 市场 shìchǎng thị trường`), `-ng <-> -nh/-ng`, `-n <-> -n/-m` (vì tiếng Phổ thông mất âm cuối `-m`: `心 xīn tâm, 三 sān tam`)",
            "Bản đồ quy luật âm vận Hán – Phổ thông + thực hành đoán chính xác nghĩa và Pinyin của 50 từ vựng kinh tế – khoa học HSK 5",
            ["quy_luat_chuyen_am_han_viet", "mat_am_cuoi_m_trong_mandarin", "doan_tu_hoc_thuat_hsk5", "doi_ung_thanh_mau_van_mau"],
            3,
        ),
        (
            "zh2_d21_morpheme_inversion_pairs",
            "Các cặp từ Đảo trật tự Hình vị Trung – Việt (`AB <-> BA`: `热闹/náo nhiệt, 痛快/khoái trá, 缓和, 介绍`)",
            "Phân biệt nhóm từ Trung Quốc dùng ngược chiều từ Hán-Việt hoặc cùng tồn tại cả hai chiều khác nghĩa (`缓和 vs 和缓`, `演讲 vs 讲演`, `互相 vs 相互`, `整齐`, `爱好 vs 好爱`, `斗争`, `动静`)",
            "Danh mục 30 cặp từ đảo vị trí hình vị kèm bài tập sửa lỗi viết ngược chữ do ảnh hưởng tiếng mẹ đẻ của người Việt",
            ["dao_trat_tu_hinh_vi_ab_ba", "renao_nao_nhiet_huanhe", "phan_biet_huxiang_xianghu", "sua_loi_viet_nguoc_tu_han"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U2_2 = unit_from_rows(
    "zh2_u05_near_synonyms_verbs_adverbs",
    "Phẫu Thuật Cặp Động Từ & Phó Từ Cận Nghĩa Hay Mất Điểm Nhất Đề Thi HSK 4–5",
    "Phân biệt theo từ loại (danh/động/tính/phó), tân ngữ đi kèm (collocation) và sắc thái chủ quan – khách quan.",
    [
        (
            "zh2_d22_synonyms_jingyan_jingli_shihe_heshi",
            "Khác biệt Từ loại & Tân ngữ: `经验 vs 经历`, `适合 vs 合适`, `满意 vs 满足`, `帮忙 vs 帮助`",
            "`经验` (danh từ: kinh nghiệm đúc kết) vs `经历` (danh từ & động từ mang tân ngữ: `经历了很多困难`); `适合` (động từ + tân ngữ: `适合年轻人`) vs `合适` (tính từ không mang tân ngữ: `这双鞋很合适`); `对...满意` vs `满足...的需求`",
            "Bảng ma trận từ loại – cấu trúc đi kèm cho 12 cặp từ kinh điển + 24 câu điền từ chuẩn đề Đọc Phần 1 HSK 5",
            ["phan_biet_jingyan_jingli", "phan_biet_shihe_heshi", "manyi_va_manzu_collocation", "ma_tran_tu_loai_hsk5"],
            3,
        ),
        (
            "zh2_d23_time_adverbs_gangcai_ganggang_wangwang",
            "Phó từ thời gian & tần suất: `刚才 vs 刚刚`, `再 vs 又`, `往往 vs 常常`",
            "`刚才` là danh từ thời gian (đứng trước hoặc sau chủ ngữ, đi được với phủ định `刚才没听见`) vs `刚刚` là phó từ (chỉ đứng sau chủ ngữ, không đi trước `不/没`); `往往` tổng kết quy luật có điều kiện đi kèm (`周末他往往去图书馆`) vs `常常` chỉ tần suất đơn thuần",
            "Bài tập phân tích ngữ cảnh 20 câu thời gian – quy luật và viết đoạn mô tả thói quen tiêu dùng hiện đại",
            ["phan_biet_gangcai_ganggang", "phan_biet_wangwang_changchang", " ôn_sau_zai_va_you_hsk4", "pho_tu_thoi_gian_tan_suat"],
            3,
        ),
        (
            "zh2_d24_modal_adverbs_zhongyu_daodi_bijing_jiujing",
            "Phó từ ngữ khí sắc thái cao: `终于 vs 到底 vs 究竟 vs 毕竟` và `简直 vs 几乎`",
            "`终于` (cuối cùng cũng đạt được mong đợi, câu trần thuật), `到底/究竟` (rốt cuộc — dùng trong câu hỏi truy vấn; `究竟` trang trọng hơn), `毕竟` (suy cho cùng, nêu lý do bao dung `他毕竟还是个孩子`); `简直` (quả thật như thể — cường điệu) vs `几乎` (hầu như suýt nữa)",
            "Kịch bản đối thoại giải quyết hiểu lầm trong nhóm sử dụng chính xác 6 phó từ ngữ khí truyền tải đúng thái độ",
            ["zhongyu_daodi_jiujing_bijing", "phan_biet_jianzhi_va_jihu", "pho_tu_ngu_khi_hsk5", "truyen_tai_thai_do_nguoi_noi"],
            3,
        ),
        (
            "zh2_d25_surprise_adverbs_juran_jingran_guoran",
            "Nhóm Phó từ bất ngờ vs đúng dự đoán: `居然 / 竟然` đối lập `果然` và `幸亏 / 多亏 / 好在`",
            "`居然/竟然` chỉ kết quả hoàn toàn nằm ngoài dự liệu (`这么简单的题他居然做错了`); `果然` chỉ sự thật xảy ra ĐÚNG Y NHƯ dự đoán/lời đồn trước đó (`天气预报说有雨，下午果然下了`); `多亏你帮忙` (nhờ có ai) vs `幸亏带了伞` (may mà có điều kiện)",
            "Bài luyện viết 3 câu chuyện ngắn có nút thắt bất ngờ (`居然/竟然`), kiểm chứng dự báo (`果然`) và thoát hiểm may mắn (`幸亏/多亏`)",
            ["phan_biet_juran_jingran_guoran", "xingkui_duokui_haozai", "bat_ngo_va_dung_du_doan", "ke_chuyen_co_nut_that_hsk5"],
            3,
        ),
        (
            "zh2_d26_verbs_gaijin_gaishan_gaizheng_fanying",
            "Nhóm Động từ cải thiện & phản hồi: `改进 vs 改善 vs 改正`, `反映 vs 反应`, `制定 vs 制订`",
            "Collocation chuẩn xác: `改进工作/方法/技术` (nâng tiến cái đã có), `改善生活/关系/环境` (làm tốt hơn điều kiện xấu), `改正错误/缺点` (sửa lỗi sai về đúng); `反映情况/问题` (báo cáo phản ánh) vs `化学反应/反应很快` (phản ứng lại)",
            "Bản báo cáo cải tiến chất lượng dịch vụ 250 chữ dùng chuẩn 100% các cặp collocation động – tân HSK 5",
            ["gaijin_gaishan_gaizheng", "phan_biet_fanying_hai_chu", "zhiding_hai_chu_dong_am", "collocation_dong_tan_hsk5"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U2_3_DAYS = unit_from_rows(
    "zh2_u06_near_synonyms_nouns_register",
    "Phân Biệt Danh Từ – Tính Từ Trừu Tượng, Sắc Thái Khen Chê (`褒贬`) & Khẩu Ngữ – Văn Viết",
    "Nâng tầm độ chuẩn xác dùng từ từ 'người bản xứ hiểu ý' lên 'dùng từ đắt, đúng văn phong và đúng sắc thái'.",
    [
        (
            "zh2_d27_outcomes_jieguo_chengguo_houguo_xiaoguo",
            "Bốn chữ 'Quả' khác nhau một trời một vực: `结果 — 成果 — 后果 — 效果`",
            "`结果` (kết quả trung tính + liên từ 'rốt cuộc'), `成果` (thành quả lao động/nghiên cứu tích cực `科研成果`), `后果` (hậu quả xấu phải gánh chịu `承担严重后果`), `效果` (hiệu quả tác dụng của thuốc/phương pháp/quảng cáo `治疗效果`)",
            "Bài phân tích 4 đoạn tin tức (khoa học, y tế, pháp luật, thể thao) lựa chọn và dịch chuẩn 4 từ nhóm `-果`",
            ["jieguo_chengguo_houguo_xiaoguo", "sac_thai_tich_cuc_tieu_cuc", "bon_chu_qua_hsk5", "chon_tu_chinh_xac_ngu_canh"],
            3,
        ),
        (
            "zh2_d28_scale_range_guimo_fanwei_lingyu_cengmian",
            "Nhóm Danh từ phạm vi & quy mô: `规模 vs 范围 vs 领域`, `方面 vs 层面 vs 角度`",
            "`扩大生产规模` (quy mô lớn nhỏ), `在法律范围内` (ranh giới phạm vi), `人工智能领域` (lĩnh vực chuyên môn); cách triển khai luận điểm đa chiều `从个人层面和国家层面来看 / 从不同角度分析`",
            "Dàn ý và đoạn văn nghị luận phân tích tác động của làm việc từ xa trên 3 `层面/角度` với collocation chuẩn",
            ["guimo_fanwei_lingyu", "fangmian_cengmian_jiaodu", "collocation_danh_tu_truu_tuong", "trien_khai_luan_diem_da_chieu"],
            3,
        ),
        (
            "zh2_d29_spoken_vs_written_register_pairs",
            "Chuyển đổi Thanh điệu Văn phong: Cặp từ Khẩu ngữ (`口语`) sang Văn viết trang trọng (`书面语`)",
            "Hệ thống song hành: `聊天 -> 交谈`, `帮忙 -> 协助`, `马上 -> 立即`, `一直 -> 始终`, `常去 -> 光顾`, `买 -> 购买`, `看法 -> 观点/见解`, `如果 -> 倘若/一旦`; tránh viết email công việc bằng từ quá xuề xòa",
            "Bài thực hành biên tập nâng cấp 1 bức thư xin việc viết kiểu khẩu ngữ sang văn phong `书面语` trang trọng HSK 5",
            ["chuyen_doi_khau_ngu_van_viet", "shumianyu_trang_trong", "goumai_xiezhu_shizhong", "nang_cap_van_phong_email"],
            3,
        ),
        (
            "zh2_d30_pejorative_ameliorative_traps",
            "Bẫy sắc thái Khen (`褒义`) – Chê (`贬义`): `后果, 勾结, 煽动, 所谓` đối lập `团结, 鼓舞, 堪称`",
            "Tránh khen nhầm bằng từ mang nghĩa xấu (`勾结` cấu kết vs `合作` hợp tác; `煽动` kích động xấu vs `鼓励/鼓舞` khích lệ; `想方设法` trung tính/tích cực vs `不择手段` bất chấp thủ đoạn)",
            "Phiếu biên tập phát hiện và thay thế 15 từ dùng lệch sắc thái tình cảm trong bài phát biểu và bài luận",
            ["sac_thai_baoyi_bianyi", "tranh_khen_nham_tu_xau", "guwu_vs_shandong", "kiem_soat_sac_thai_tu_hsk5"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)["days"]
U2_3_DAYS.append(
    make_day(
        "zh2_d31_review_synonyms_sino_vietnamese",
        "Ôn tập tích lũy Chương 2: Sát hạch Bẫy Hán-Việt lệch nghĩa & 60 Cặp từ cận nghĩa HSK 4–5",
        "Tổng rà soát danh mục False Friends Trung – Việt, quy luật âm vận Hán-Việt, phân biệt từ loại `经验/经历, 适合/合适` và sắc thái `褒贬`",
        "Đề kiểm tra thực chiến 40 câu chọn từ điền chỗ trống (`选词填空`) mô phỏng phần khó nhất của Đọc hiểu HSK 5",
        keywords=["on_tap_tu_can_nghia_hsk5", "sat_hach_bay_han_viet", "xuanci_tiankong_hsk5"],
        lesson_type="review",
        difficulty=3,
        archetype=ARCH,
    )
)
U2_3 = make_unit(
    "zh2_u06_near_synonyms_nouns_register",
    "Phân Biệt Danh Từ – Tính Từ Trừu Tượng, Sắc Thái Khen Chê (`褒贬`) & Khẩu Ngữ – Văn Viết",
    "Nâng tầm độ chuẩn xác dùng từ từ 'người bản xứ hiểu ý' lên 'dùng từ đắt, đúng văn phong và đúng sắc thái'.",
    U2_3_DAYS,
    difficulty="intermediate",
)

# ─── CHAPTER 3: KHO THÀNH NGỮ 4 CHỮ (`成语`) THÔNG DỤNG, ĐIỂN TÍCH & CÚ PHÁP TRONG CÂU (15 DAYS) ───
U3_1 = unit_from_rows(
    "zh2_u07_chengyu_fables_wisdom",
    "Cấu Trúc Nội Tại Của `成语` & Nhóm Thành Ngữ Ngụ Ngôn Triết Lý Kinh Điển",
    "Hiểu điển tích lịch sử và vị trí ngữ pháp (làm vị ngữ, định ngữ hay trạng ngữ) của các thành ngữ 4 chữ nổi tiếng nhất.",
    [
        (
            "zh2_d32_chengyu_internal_grammar_roles",
            "Giải phẫu 5 kiểu cấu trúc nội tại của `成语` (Liên hợp, Chủ–vị, Động–tân, Thiên–chính, Liên động)",
            "Nhận biết chức năng trong câu: tại sao thành ngữ động–tân (`画蛇添足, 刻舟求剑`) không mang thêm tân ngữ phía sau, còn thành ngữ đối xứng `ABCD (千方百计, 七嘴八舌)` thường làm trạng ngữ trước động từ",
            "Sơ đồ phân loại cú pháp 25 thành ngữ nền tảng HSK 4–5 kèm quy tắc đặt dấu câu và trợ từ `地/的` đi kèm",
            ["cau_truc_ngu_phap_chengyu", "vi_tri_chengyu_trong_cau", "thanh_ngu_doi_xung_abcd", "nen_tang_thanh_ngu_4_chu"],
            3,
        ),
        (
            "zh2_d33_chengyu_fables_part1_mistakes",
            "Thành ngữ Ngụ ngôn Phần 1 (Cảnh tỉnh sai lầm): `画蛇添足, 守株待兔, 掩耳盗铃, 拔苗助长, 刻舟求剑`",
            "Điển tích Chiến Quốc – Hàn Phi Tử và bài học thực tiễn hiện đại: vẽ rắn thêm chân (làm thừa hỏng việc), ôm cây đợi thỏ (thụ động), bịt tai trộm chuông (tự dối mình), nhổ mạ giúp lớn (nóng vội đốt cháy giai đoạn), khắc thuyền tìm kiếm (máy móc giáo điều)",
            "5 đoạn bình luận ngắn liên hệ 5 thành ngữ ngụ ngôn vào các sai lầm quản lý dự án và học tập hiện đại",
            ["huashetianzu_shouzhudaitu", "yanerdaoling_bamiaozhuzhang", "kezhouqiujian_giao_dieu", "dien_tich_thanh_ngu_ngu_ngon"],
            3,
        ),
        (
            "zh2_d34_chengyu_fables_part2_remedy_vision",
            "Thành ngữ Ngụ ngôn Phần 2 (Tầm nhìn & Sửa sai): `亡羊补牢, 井底之蛙, 盲人摸象, 塞翁失马, 对牛弹琴`",
            "Mất dê mới lo làm chuồng (`亡羊补牢，为时未晚` — sửa sai chưa muộn), ếch ngồi đáy giếng (`井底之蛙`), thầy bói xem voi (`盲人摸象` — nhìn phiến diện), tái ông thất mã (`塞翁失马`), đàn gảy tai trâu (`对牛弹琴` — nói không đúng đối tượng)",
            "Kịch bản thảo luận chiến lược truyền thông sản phẩm sử dụng tự nhiên 5 thành ngữ tầm nhìn và khắc phục khủng hoảng",
            ["wangyangbulao_jingdizhiwa", "mangrenmoxiang_duiniutanqin", "saiwengshima_bien_chung", "ung_dung_thanh_ngu_giao_tiep"],
            3,
        ),
        (
            "zh2_d35_chengyu_numbers_yi_qian_wan_bai",
            "Nhóm Thành ngữ chứa con số tương phản (`一...二..., 千...万..., 百...百...`) cực kỳ giàu nhịp điệu",
            "Hệ thống hóa 16 thành ngữ số đếm tần suất cao: `一举两得` (một công đôi việc), `一模一样`, `一目了然`, `三心二意`, `四面八方`, `五颜六色`, `七上八下` (thấp thỏm), `十全十美`, `百发百中`, `千方百计`, `万无一失`",
            "Bộ thẻ ghi nhớ theo cặp số tương phản + bài luyện nói 2 phút mô tả sự kiện lễ hội và kế hoạch chuẩn bị `万无一失`",
            ["thanh_ngu_chua_con_so", "yijuliangde_yimuliaoran", "qishangbaxia_wanwuyishi", "nhip_dieu_chengyu_so_dem"],
            3,
        ),
        (
            "zh2_d36_chengyu_contradiction_zixiangmaodun",
            "Điển tích Mâu – Thuẫn (`自相矛盾`), Lá Công thích rồng (`叶公好龙`), Mua hộp trả châu (`买椟还珠`)",
            "Phân tích thói nói một đằng làm một nẻo (`叶公好龙`), chạy theo hình thức hào nhoáng bỏ quên giá trị cốt lõi (`买椟还珠`), tự mâu thuẫn lời nói (`自相矛盾`) và mượn oai hùm (`狐假虎威`)",
            "Bài luận phê bình hiện tượng tiêu dùng phô trương và quảng cáo quá sự thật 300 chữ ứng dụng chuẩn 4 thành ngữ",
            ["zixiangmaodun_yegonghaolong", "maiduhuanzhu_hujiahuwei", "phe_binh_hinh_thuc_chu_nghia", "viet_luan_dung_chengyu"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U3_2 = unit_from_rows(
    "zh2_u08_chengyu_work_effort_teamwork",
    "Thành Ngữ Nỗ Lực, Phương Pháp Làm Việc Thông Minh & Tinh Thần Hợp Tác Chuyên Nghiệp",
    "Đưa các thành ngữ đắt giá vào phỏng vấn xin việc, báo cáo tổng kết năm và bài viết HSK 5 để ăn điểm tuyệt đối.",
    [
        (
            "zh2_d37_chengyu_perseverance_diligence",
            "Nhóm Thành ngữ Kiên trì & Nỗ lực: `坚持不懈, 半途而废, 全力以赴, 废寝忘食, 精益求精`",
            "Cách lồng ghép vào câu: `对产品质量精益求精` (đã tốt còn hoàn thiện tỉ mỉ hơn), `全力以赴完成目标` (dốc toàn lực), đối lập `半途而废` (bỏ cuộc giữa chừng) và `三天打鱼，两天晒网`",
            "Bản tự giới thiệu phỏng vấn ứng tuyển tập đoàn đa quốc gia bằng tiếng Trung nhúng tinh tế 6 thành ngữ thái độ làm việc",
            ["jianchibuxie_bantuerfei", "quanliyifu_jingyiqujing", "phong_van_xin_viec_chengyu", "thai_do_chuyen_nghiep_han_ngu"],
            3,
        ),
        (
            "zh2_d38_chengyu_efficiency_learning_method",
            "Nhóm Thành ngữ Tư duy & Hiệu suất: `事半功倍 vs 事倍功半`, `举一反三`, `熟能生巧`, `循序渐进`",
            "Cặp đối xứng kinh điển `方法对就会事半功倍，方法错只会事倍功半` (nửa công gấp đôi việc vs gấp đôi công nửa việc); học 1 suy ra 3 (`举一反三`), trăm hay không bằng tay quen (`熟能生巧`) và tiến từng bước vững chắc (`循序渐进`)",
            "Bài chia sẻ phương pháp tự học ngoại ngữ hiệu quả 280 chữ kết hợp trọn bộ 5 thành ngữ hiệu suất học tập",
            ["shibangongbei_shibeigongban", "juyifansan_shunengshengqiao", "xunxujianjin_phuong_phap", "hieu_suat_hoc_tap_chengyu"],
            3,
        ),
        (
            "zh2_d39_chengyu_teamwork_communication",
            "Nhóm Thành ngữ Hợp tác & Giao tiếp: `同舟共济, 取长补短, 集思广益, 各抒己见, 不约而同`",
            "Cùng hội cùng thuyền vượt bão (`同舟共济`), lấy điểm mạnh bù điểm yếu (`取长补短`), góp trí tuệ tập thể (`集思广益`), mỗi người bày tỏ chính kiến (`各抒己见`) và không hẹn mà cùng chung ý tưởng (`不约而同`)",
            "Biên bản phát biểu tổng kết dự án nhóm và thư khích lệ đội ngũ cuối quý sử dụng chuẩn 5 thành ngữ đồng đội",
            ["tongzhougongji_quchangbuduan", "jisiguangyi_geshujijian", "buyueertong_hop_tac", "van_hoa_doi_ngu_tieng_trung"],
            3,
        ),
        (
            "zh2_d40_chengyu_calmness_adaptability",
            "Nhóm Thành ngữ Bản lĩnh ứng biến: `因地制宜, 入乡随俗, 随机应变, 不慌不忙, 胸有成竹`",
            "Tùy điều kiện địa phương mà định sách lược (`因地制宜` — cực hay dùng trong kinh doanh quốc tế), nhập gia tùy tục (`入乡随俗`), tùy cơ ứng biến (`随机应变`), và tự tin nắm chắc phần thắng trong lòng (`胸有成竹`)",
            "Phân tích tình huống thương hiệu quốc tế bản địa hóa thành công tại Việt Nam sử dụng `因地制宜` và `入乡随俗`",
            ["yindizhiyi_ruxiangsuisu", "suijiyingbian_xiongyouchengzhu", "ban_dia_hoa_kinh_doanh", "ban_linh_ung_bien_hsk5"],
            3,
        ),
        (
            "zh2_d41_chengyu_emotions_interpersonal",
            "Nhóm Thành ngữ Cảm xúc & Quan hệ con người: `哭笑不得, 无可奈何, 爱不释手, 微不足道, 津津有味`",
            "Dở khóc dở cười (`哭笑不得`), đành chịu bất lực (`无可奈何`), yêu thích không rời tay (`爱不释手`), nhỏ bé không đáng kể (`微不足道` — dùng khi khiêm tốn về đóng góp của mình), ăn/đọc say sưa ngon lành (`津津有味`)",
            "Bài viết kể chuyện nhìn tranh (chuẩn Câu 100 HSK 5) miêu tả tâm lý nhân vật sống động bằng 5 thành ngữ cảm xúc",
            ["kuxiaobude_wukenaihe", "aibushishou_jinjinyouwei", "weibuzudao_khiem_ton", "viet_tranh_hsk5_cau_100"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U3_3_DAYS = unit_from_rows(
    "zh2_u09_chengyu_social_change_traps",
    "Thành Ngữ Biến Động Xã Hội Hiện Đại & Phòng Khám Bắt Lỗi Dùng Sai `成语` Kinh Điển",
    "Tránh các bẫy 'nhìn mặt chữ đoán bừa nghĩa' hoặc dùng thành ngữ sai đối tượng/sắc thái.",
    [
        (
            "zh2_d42_chengyu_modern_trends_society",
            "Thành ngữ miêu tả Thời đại số & Biến đổi ngầm: `日新月异, 潜移默化, 顺其自然, 理所当然, 不可思议`",
            "`科技发展日新月异` (đổi mới từng ngày từng tháng), `环境对人的影响是潜移默化的` (mưa dầm thấm lâu một cách vô thức), coi sự hy sinh của cha mẹ là điều hiển nhiên (`当作理所当然`)",
            "Bài nghị luận xã hội 300 chữ về ảnh hưởng của môi trường gia đình và công nghệ sử dụng `日新月异` & `潜移默化`",
            ["rixinyueyi_qianyimohua", "shunqiziran_lisuodangran", "bukesiyi_thoi_dai_so", "thanh_ngu_xa_hoi_hien_dai"],
            3,
        ),
        (
            "zh2_d43_chengyu_literal_meaning_traps",
            "Bẫy Thành ngữ 'Nhìn chữ đoán sai nghĩa': `差强人意, 不刊之论, 万人空巷, 首当其冲, 不足为训`",
            "5 cái bẫy chết người ngay cả người Trung Quốc cũng hay nhầm: `差强人意` nghĩa thật là 'tạm làm hài lòng người ta' (KHÔNG phải kém cỏi gây thất vọng!), `首当其冲` là 'chịu mũi nhọn xung kích/thiệt hại đầu tiên' (KHÔNG phải đi đầu tiên phong!), `万人空巷` là 'người đổ ra đường đón mừng chật kín'",
            "Bảng cảnh báo đỏ 12 thành ngữ dễ hiểu ngược nghĩa nhất kèm câu ví dụ chuẩn từ báo Nhân Dân Nhật Báo",
            ["bay_hieu_nguoc_chaqiangrenyi", "shoudangqichong_wanrenkongxiang", "bukanzhilun_bat_di_bat_dich", "canh_bao_sai_nghia_chengyu"],
            4,
        ),
        (
            "zh2_d44_chengyu_polarity_pairs_contrast",
            "Đối chiếu Cặp Thành ngữ đồng nghĩa khác sắc thái Khen – Chê (`呕心沥血 vs 处心积虑`, `侃侃而谈 vs 夸夸其谈`)",
            "`呕心沥血` (dốc cạn tâm huyết — ca ngợi nhà giáo/nhà khoa học) vs `处心积虑` (mưu tính rắp tâm lâu ngày — chê bai); `侃侃而谈` (nói năng đĩnh đạc tự tin) vs `夸夸其谈` (nói khoác sáo rỗng); `拭目以待` vs `虎视眈眈`",
            "Bài tập biên tập sửa lỗi dùng nhầm thành ngữ chê cho câu khen trong 20 câu diễn văn và báo chí",
            ["ouxinlixue_vs_chuxinjilv", "kankanertan_vs_kuakuaqitan", "doi_chieu_khen_che_chengyu", "bien_tap_sac_thai_thanh_ngu"],
            4,
        ),
        (
            "zh2_d45_chengyu_redundancy_grammar_errors",
            "Tránh lỗi Lặp nghĩa thừa từ khi ghép `成语` vào câu (`忍俊不禁地笑`, `目前的当务之急`, `津津乐道地说`)",
            "Tại sao `忍俊不禁` đã chứa sẵn nghĩa 'bật cười' nên viết `忍俊不禁地笑起来` là lỗi lặp thừa từ (`成分赘余`); `当务之急` đã có nghĩa 'cấp bách hiện tại', `接踵而至` không đi với tân ngữ phía sau",
            "Phiếu bắt bệnh 20 câu ghép `成语` sai ngữ pháp hoặc thừa từ chuẩn dạng bài Sửa câu sai HSK 5–6",
            ["loi_lap_thua_nghia_chengyu", "renjunbujin_dangwuzhiji", "ngu_phap_ket_hop_thanh_ngu", "tranh_loi_chengfen_zhuiyu"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)["days"]
U3_3_DAYS.append(
    make_day(
        "zh2_d46_review_chengyu_100_mastery",
        "Ôn tập tích lũy Chương 3: Hệ thống hóa 100 Thành ngữ `成语` trọng tâm theo Chủ đề & Sắc thái",
        "Tổng rà soát nhóm thành ngữ ngụ ngôn, số đếm, nỗ lực – hiệu suất, hợp tác, biến động xã hội và các bẫy `差强人意 / 首当其冲`",
        "Bộ đề sát hạch 30 câu ứng dụng `成语` trong ngữ cảnh thực + viết bài phát biểu 300 chữ dùng chính xác 8 thành ngữ",
        keywords=["on_tap_100_chengyu_cot_loi", "kiem_tra_dien_tich_sac_thai", "ung_dung_thanh_ngu_hsk5"],
        lesson_type="review",
        difficulty=3,
        archetype=ARCH,
    )
)
U3_3 = make_unit(
    "zh2_u09_chengyu_social_change_traps",
    "Thành Ngữ Biến Động Xã Hội Hiện Đại & Phòng Khám Bắt Lỗi Dùng Sai `成语` Kinh Điển",
    "Tránh các bẫy 'nhìn mặt chữ đoán bừa nghĩa' hoặc dùng thành ngữ sai đối tượng/sắc thái.",
    U3_3_DAYS,
    difficulty="advanced",
)

# ─── CHAPTER 4: ĐỜI SỐNG SỐ HIỆN ĐẠI, NGÔN NGỮ MẠNG & ĐỐI CHIẾU ĐẠI LỤC – ĐÀI LOAN (14 DAYS) ───
U4_1 = unit_from_rows(
    "zh2_u10_china_superapp_digital_life",
    "Tiếng Trung Trong Hệ Sinh Thái Siêu Ứng Dụng, Thanh Toán Không Tiền Mặt & Tiêu Dùng Hiện Đại",
    "Giao tiếp tự nhiên như người trẻ sống tại Bắc Kinh – Thượng Hải – Thâm Quyến trong xã hội số hóa 100%.",
    [
        (
            "zh2_d47_mobile_payment_wechat_alipay",
            "Thanh toán di động & Tài chính cá nhân đời thường (`扫码支付, 收款码, AA制, 发红包, 余额, 绑卡`)",
            "Hội thoại quét mã QR (`我扫你还是你扫我？`), chia hóa đơn sòng phẳng (`AA制`), lì xì nhóm WeChat (`抢红包`), liên kết thẻ ngân hàng (`绑定银行卡`), xác thực tên thật (`实名认证`) và hóa đơn điện tử giá trị gia tăng năm 2025–2026 (`开电子发票, 抬头, 税号`)",
            "Kịch bản xử lý trọn gói thanh toán nhà hàng, chia tiền nhóm và yêu cầu xuất `电子发票` công tác phí",
            ["thanh_toan_saoma_zhifu", "wechat_hongbao_aazhi", "shiming_renzheng_fapiao", "doi_song_khong_tien_mat"],
            3,
        ),
        (
            "zh2_d48_food_delivery_express_stations",
            "Giao đồ ăn `外卖`, Săn mã giảm giá `满减 / 团购` & Giao nhận tủ bưu kiện `快递驿站`",
            "Từ vựng đặt đồ ăn trên Meituan/Ele.me (`点外卖, 配送费, 备注少辣不要香菜, 骑手小哥`), săn ưu đãi (`满100减30, 拼团, 优惠券, 秒杀`) và đổi trả hàng miễn phí vận chuyển (`七天无理由退货, 包邮, 运费险`)",
            "Hội thoại gọi điện điều phối với shipper (`外卖骑手 / 快递员`) và xử lý hoàn hàng lỗi trên ứng dụng mua sắm",
            ["giao_do_an_waimai_qishou", "khuyen_mai_manjian_tuangou", "doi_tra_qitian_baoyou", "tieu_dung_thuong_mai_dien_tu"],
            3,
        ),
        (
            "zh2_d49_smart_mobility_ride_hailing_hsr",
            "Di chuyển thông minh: Gọi xe công nghệ `网约车`, Xe đạp chia sẻ `共享单车` & Tàu cao tốc không vé giấy",
            "Giao tiếp xác nhận điểm đón với tài xế Didi (`定位准吗？我在十字路口东北角, 尾号后四位`), mở khóa `扫码开锁 / 充电宝` (sạc dự phòng thuê theo giờ) và quẹt hộ chiếu/căn cước qua cổng tàu cao tốc (`刷证进站, 候车室`)",
            "Bộ kịch bản xử lý 4 tình huống di chuyển đô thị tại Thượng Hải bằng tiếng Trung thực chiến",
            ["goi_xe_wangyueche_dingwei", "gongxiang_danche_chongdianbao", "shuazheng_jinzhan_gaotie", "di_chuyen_do_thi_thong_minh"],
            3,
        ),
        (
            "zh2_d50_modern_workplace_culture_slang",
            "Từ vựng Đời sống Công sở hiện đại: `打卡, 加班, 复盘, 痛点, 闭环, 跳槽, 副业, 性价比`",
            "Ngôn ngữ dân văn phòng thành thị Trung Quốc dùng hàng ngày: chấm công (`上下班打卡`), tổng kết rút kinh nghiệm dự án (`项目复盘`), điểm đau của khách hàng (`用户痛点`), nhảy việc (`跳槽`), nghề tay trái (`搞副业`), tỷ lệ hiệu năng trên giá thành (`性价比高`)",
            "Đoạn podcast trò chuyện giữa 2 nhân viên trẻ tại Thâm Quyến bàn về lộ trình nghề nghiệp và đánh giá sản phẩm `性价比`",
            ["ngon_ngu_cong_so_fupan", "tongdian_tiaocao_fuye", "xingjiabi_hieu_nang_gia", "van_hoa_lam_viec_do_thi"],
            3,
        ),
        (
            "zh2_d51_health_lifestyle_social_trends",
            "Xu hướng Lối sống Đương đại: Chăm sóc sức khỏe người trẻ (`保温杯里泡枸杞, 养生`), Du lịch `特种兵` & Thú cưng",
            "Từ vựng thảo luận xã hội hiện đại: dưỡng sinh sớm (`脆皮年轻人, 熬夜党, 养生`), du lịch trải nghiệm chậm `Citywalk`, kinh tế độc thân (`单身经济`), phân loại rác đô thị (`垃圾分类: 可回收/厨余/有害/其他`)",
            "Bài viết 280 chữ phân tích thay đổi lối sống của thế hệ trẻ đô thị Trung Quốc chuẩn chủ đề Đọc – Nói HSK 5",
            ["xu_huong_yangsheng_citywalk", "phan_loai_rac_laji_fenlei", "danshen_jingji_loi_song", "chu_de_xa_hoi_duong_dai"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U4_2 = unit_from_rows(
    "zh2_u11_social_media_mainland_taiwan_variants",
    "Ngôn Ngữ Mạng Xã Hội (`小红书 / 抖音`) & Đối Chiếu Từ Vựng Đại Lục – Đài Loan (`两岸三地用语`)",
    "Đọc hiểu bình luận mạng xã hội không bỡ ngỡ và chuyển mã linh hoạt khi làm việc với đối tác Đài Loan.",
    [
        (
            "zh2_d52_xiaohongshu_douyin_buzzwords",
            "Giải mã Từ khóa Mạng xã hội lành mạnh phổ biến: `种草 / 拔草, 干货, 避坑, 破防, 内卷, 躺平, 松弛感`",
            "Hiểu đúng nghĩa văn hóa: truyền cảm hứng muốn mua (`种草`) vs làm hết hứng mua (`拔草`), kiến thức thực chất không sáo rỗng (`纯干货分享`), hướng dẫn né bẫy (`避坑指南`), chạm tới cảm xúc (`破防`), cạnh tranh kiệt sức (`内卷`) vs sống thư thái (`松弛感`)",
            "Viết 2 bài đăng chia sẻ kinh nghiệm thực chất (`干货 / 避坑指南`) theo phong cách `小红书` chuẩn tự nhiên",
            ["zhongcao_bacao_ganhuo", "bikeng_neijuan_songchigan", "ngon_ngu_xiaohongshu_douyin", "doc_hieu_mang_xa_hoi_trung"],
            3,
        ),
        (
            "zh2_d53_mainland_vs_taiwan_tech_daily_vocab",
            "Đối chiếu Từ vựng Đại Lục và Đài Loan Phần 1: Công nghệ, Giao thông & Đời sống thường nhật",
            "Bảng song ánh thiết yếu khi giao dịch với người Đài Loan: `软件 <-> 软体 (phần mềm)`, `硬件 <-> 硬体`, `视频 <-> 影片`, `网络 <-> 网路`, `信息 <-> 资讯`, `打印 <-> 列印`, `地铁 <-> 捷运`, `出租车 <-> 计程车`, `盒饭 <-> 便当`, `菠萝 <-> 凤梨`, `土豆 <-> 马铃薯`",
            "Bảng chuyển đổi thuật ngữ hai bờ eo biển 40 mục + thực hành viết lại email gửi khách hàng Đài Bắc bằng từ vựng chuẩn Đài Loan",
            ["tu_vung_dai_luc_dai_loan", "ruanjian_ruanti_jieyun", "yingpian_zixun_lieyin", "giao_tiep_doi_tac_dai_bac"],
            3,
        ),
        (
            "zh2_d54_mainland_vs_taiwan_pronunciation_tone",
            "Đối chiếu Khác biệt Thanh điệu & Ngữ khí giữa Tiếng phổ thông (`普通话`) và Quốc ngữ Đài Loan (`国语`)",
            "Nhận biết những từ khác thanh điệu chuẩn giữa hai bờ (`垃圾 lājī Đại Lục vs lèsè Đài Loan`, `星期 xīngqī vs xīngqí`, `研究 yánjiū vs yánjiù`, `企业 qǐyè vs qìyè`, `和 hé vs hàn`) và cách dùng trợ từ mềm mại `喔, 耶, 啦, 蛮...的, 有 + Động từ` trong khẩu ngữ Đài Loan",
            "Bài luyện nghe nhận diện giọng Bắc Kinh vs giọng Đài Bắc và ghi chú 20 điểm khác biệt âm đọc cần biết",
            ["khac_biet_thanh_dieu_guoyu", "laji_vs_lese_dai_loan", "ngu_khi_mem_mai_dai_loan", "nghe_hieu_da_vung_mien"],
            4,
        ),
        (
            "zh2_d55_polite_euphemisms_refusal_art",
            "Nghệ thuật Nói giảm – Từ chối khéo (`委婉语`) & Giữ thể diện (`给面子`) trong giao tiếp người Hoa",
            "Giải mã ẩn ý đằng sau câu chữ lịch sự: khi người Trung Quốc nói `我考虑一下 / 研究研究 / 以后再说 / 不太方便` thực chất là lời từ chối khéo; cách góp ý xây dựng bằng khung `您的想法很好，不过如果能...就更完美了`",
            "Bộ 15 tình huống giải mã hàm ý ngầm trong giao tiếp xã giao và kịch bản từ chối yêu cầu vô lý mà vẫn giữ hòa khí",
            ["nghe_thuat_noi_giam_weiwanyu", "giai_ma_ham_y_kaolv_yixia", "giu_the_dien_gei_mianzi", "ung_xu_tinh_te_nguoi_hoa"],
            4,
        ),
        (
            "zh2_d56_podcast_interview_listening_note_taking",
            "Chiến lược Nghe hiểu Hội thoại dài & Độc thoại 4–6 câu chuẩn HSK 5: Bắt từ chuyển ý & Suy luận ẩn ý",
            "Kỹ thuật đọc lướt 4 đáp án A/B/C/D trước trong 5 giây để đoán câu hỏi; quy luật đáp án đúng thường nằm ngay sau `但是/其实/不过/反而/没想到` và kỹ thuật paraphrase đồng nghĩa (`打折 -> 便宜`, `推迟 -> 改到下周`)",
            "Thực hành giải phẫu chi tiết 15 đoạn script Nghe hiểu Phần 2 HSK 5 kèm bảng ánh xạ từ khóa gốc -> từ đồng nghĩa đáp án",
            ["chien_luoc_nghe_hieu_hsk5", "bat_tu_chuyen_y_danshi_qishi", "ky_thuat_paraphrase_dap_an", "doc_luot_phuong_an_abcd"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)

U4_3_DAYS = unit_from_rows(
    "zh2_u12_listening_speaking_hskk_inter",
    "Luyện Phản Xạ Khẩu Ngữ Chuyên Sâu HSKK Trung Cấp (`HSKK 中级`) & Thuyết Trình Ngắn",
    "Nói thành đoạn mạch lạc 2 phút có mở–thân–kết thay vì chỉ trả lời câu đơn rời rạc.",
    [
        (
            "zh2_d57_hskk_inter_sentence_shadowing",
            "Kỹ thuật Nhắc lại câu dài 18–25 chữ (`HSKK 中级 听后重复`) bằng phương pháp Gom cụm ý nghĩa (`意群切分`)",
            "Rèn trí nhớ âm thanh theo cụm `Chủ ngữ / Trạng ngữ / Động–Bổ / Định ngữ + Tân ngữ` thay vì nhớ từng chữ rời; luyện nối âm và trọng âm logic của câu",
            "Bài luyện nghe 1 lần – nhắc lại nguyên vẹn 25 câu dài chuẩn độ khó HSKK Trung cấp không rơi trợ từ",
            ["hskk_trung_cap_nhac_lai_cau", "gom_cum_y_nghia_yiqun", "ren_tri_nho_am_thanh", "trong_am_logic_cau_dai"],
            4,
        ),
        (
            "zh2_d58_hskk_picture_monologue_structure",
            "Khung nói 2 phút Nhìn tranh kể chuyện (`看图说话`) chuẩn HSKK Trung cấp: Bối cảnh – Diễn biến – Cảm nhận",
            "Công thức 4 bước 90 giây không bí ý: (1) Xác định nhân vật & quan hệ, (2) Dựng nguyên nhân trước bức ảnh, (3) Miêu tả chi tiết hành động/biểu cảm + 1 câu thoại giả định, (4) Đúc kết thông điệp bằng 1 `成语`",
            "Bản thu âm 4 bài nói độc thoại 2 phút cho 4 bức tranh chủ đề Gia đình, Công sở, Dịch vụ và Môi trường",
            ["hskk_nhin_tranh_ke_chuyen", "cong_thuc_4_buoc_doc_thoai", "long_ghep_chengyu_khi_noi", "phan_xa_noi_2_phut"],
            4,
        ),
        (
            "zh2_d59_opinion_speech_pros_cons_framework",
            "Khung trả lời Câu hỏi Quan điểm xã hội (`回答问题`): Công thức `Quan điểm -> Lý do 1, 2 -> Ví dụ thực tế -> Kết luận`",
            "Sử dụng từ nối mạch lạc khi nói: `首先...其次...再说...拿我自己的经历来说...总而言之` để triển khai trôi chảy mọi câu hỏi mở trong 120 giây",
            "6 bài nói hoàn chỉnh trả lời 6 chủ đề nóng (Mua hàng online, Áp lực người trẻ, Học suốt đời, AI trong công việc, Du lịch tự túc, Đọc sách giấy)",
            ["khung_tra_loi_quan_diem_hskk", "shouxian_qici_zongeryanzhi", "thuyet_trinh_ngan_120_giay", "lap_luan_khau_ngu_mach_lac"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)["days"]
U4_3_DAYS.append(
    make_day(
        "zh2_d60_review_modern_life_listening_speaking",
        "Ôn tập tích lũy Chương 4: Tổng duyệt Đời sống số, Từ vựng Đại Lục – Đài Loan & Phản xạ Nghe – Nói HSK 5",
        "Hệ thống hóa từ vựng thanh toán/TMĐT/công sở, bảng đối chiếu Đại Lục – Đài Loan, hàm ý từ chối khéo và khung nói 2 phút HSKK Trung cấp",
        "Bài thi thử HSKK Trung cấp trọn vẹn (10 câu lặp lại + 2 tranh + 2 câu hỏi nghị luận) tự ghi âm và chấm theo rubric",
        keywords=["on_tap_doi_song_so_hskk", "kiem_tra_dai_luc_dai_loan", "mo_phong_hskk_trung_cap"],
        lesson_type="review",
        difficulty=4,
        archetype=ARCH,
    )
)
U4_3 = make_unit(
    "zh2_u12_listening_speaking_hskk_inter",
    "Luyện Phản Xạ Khẩu Ngữ Chuyên Sâu HSKK Trung Cấp (`HSKK 中级`) & Thuyết Trình Ngắn",
    "Nói thành đoạn mạch lạc 2 phút có mở–thân–kết thay vì chỉ trả lời câu đơn rời rạc.",
    U4_3_DAYS,
    difficulty="advanced",
)

# ─── CHAPTER 5: KỸ THUẬT ĐỌC NHANH BÁO CHÍ, VIẾT LUẬN 500 CHỮ & ĐỒ ÁN HSK 5 (15 DAYS) ───
U5_1 = unit_from_rows(
    "zh2_u13_speed_reading_journalism_cloze",
    "Kỹ Thuật Giải Phẫu Câu Phức Báo Chí (`主谓宾骨干法`) & Chiến Lược Đọc Hiểu Tốc Độ Cao HSK 5",
    "Tăng tốc độ đọc chữ Hán lên 220–260 chữ/phút và xử lý gọn các câu dài 3–4 dòng nhiều tầng định ngữ.",
    [
        (
            "zh2_d61_sentence_skeleton_extraction",
            "Phương pháp Bóc tách Khung xương `Chủ – Vị – Tân (主谓宾骨干法)` cho câu báo chí dài 60–90 chữ",
            "Kỹ thuật khoanh tròn giới từ (`在...中, 对...来说, 通过...`) và gạch dưới chữ `的` cuối cùng trước danh từ trung tâm để nhìn xuyên thấu cốt lõi câu chỉ trong 4 giây",
            "Bài thực hành giải phẫu cấu trúc 20 câu báo chí kinh tế – văn hóa phức tạp nhất rút từ Tân Hoa Xã & HSK 5",
            ["boc_tach_zhu_wei_bin", "giai_phau_cau_dai_bao_chi", "tim_trung_tam_ngu_sau_de", "tang_toc_doc_chu_han"],
            4,
        ),
        (
            "zh2_d62_sentence_reordering_logic_hsk5",
            "Chiến thuật Sắp xếp Câu & Đoạn văn (`排列顺序`): Bắt cặp Liên từ, Đại từ chỉ thị `这/其` & Trật tự Thời gian",
            "Mẹo khóa cứng vị trí câu mở đầu (nêu khái niệm chung, không bắt đầu bằng `因此/但是/这`) và nối mắt xích bằng đại từ quy chiếu (`这种现象, 对此, 其中`)",
            "Giải chi tiết và phân tích dấu hiệu logic cho 25 bài sắp xếp đoạn văn nâng cao đạt tốc độ < 40 giây/câu",
            ["chien_thuat_sap_xep_doan_van", "dai_tu_quy_chieu_zhe_duici", "khoa_cung_cau_mo_dau", "doc_hieu_logic_hsk4_5"],
            4,
        ),
        (
            "zh2_d63_cloze_test_discourse_cohesion",
            "Chiến thuật chinh phục Bài Điền từ Đoạn văn (`HSK 5 完形填空`): Collocation + Ngữ cảnh toàn cục",
            "4 dạng chỗ trống điển hình của Đọc Phần 1 HSK 5: cặp động–tân cố định, liên từ chuyển mạch giữa 2 câu, thành ngữ tóm tắt ý cả đoạn, và câu kết đoạn khớp với câu mở đầu",
            "Thực hành phân tích 6 bài `完形填空` hoàn chỉnh kèm sổ tay 40 cụm cố định (`固定搭配`) tần suất ra đề cao nhất",
            ["wanxing_tiankong_hsk5", "guding_dapei_collocation", "lien_ket_mach_van_doan", "meo_giai_de_doc_phan_1"],
            4,
        ),
        (
            "zh2_d64_long_passage_scanning_inference",
            "Kỹ thuật Đọc định vị Từ khóa (`寻读 Scanning`) & Bẫy Đáp án Đánh tráo Khái niệm trong Đọc dài HSK 5",
            "Nhận diện 4 kiểu bẫy của người ra đề: tuyệt đối hóa (`总是/所有/一定` thay cho `往往/大部分`), đánh tráo chủ thể A sang B, đảo ngược nhân–quả, và thông tin không đề cập trong bài (`无中生有`)",
            "Giải và mổ xẻ từng bẫy nhiễu trong 8 bài đọc dài 400–500 chữ thuộc chủ đề Khoa học, Tâm lý học và Văn hóa",
            ["ky_thuat_scanning_xundu", "bon_bay_nhieu_doc_hieu_hsk5", "tranh_bay_tuyet_doi_hoa", "doc_nhanh_250_chu_phut"],
            4,
        ),
        (
            "zh2_d65_reading_taiwan_hk_news_media",
            "Thực hành Đọc hiểu Bản tin Kinh tế – Đời sống song song Chữ Giản thể (Đại Lục) & Chữ Phồn thể (Đài Loan)",
            "Luyện mắt đọc trực tiếp văn bản báo chí Phồn thể không cần công cụ chuyển đổi tự động, đối chiếu cách đặt tiêu đề báo chí cô đọng (lược hư từ)",
            "Bộ 4 bài báo thực tế (2 bài Bắc Kinh chữ Giản thể, 2 bài Đài Bắc chữ Phồn thể) kèm bản tóm tắt song ngữ",
            ["doc_bao_gian_the_phon_the", "ngon_ngu_tieu_de_bao_chi", "luyen_mat_doc_phon_the", "bao_chi_kinh_te_doi_song"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)

U5_2_DAYS = unit_from_rows(
    "zh2_u14_essay_writing_500_chars",
    "Chiến Lược Viết Đoạn Kết Hợp 5 Từ, Viết Truyện Nhìn Tranh & Bài Luận 500 Chữ Chuẩn Mực",
    "Làm chủ bố cục văn viết chữ Hán (ô vuông `稿纸`), quy tắc chấm câu tiếng Trung và kỹ thuật nâng cấp từ vựng.",
    [
        (
            "zh2_d66_chinese_punctuation_manuscript_rules",
            "Quy tắc Dấu câu đặc thù tiếng Trung (`顿号 、`, `书名号 《》`, `引号 “”`) & Thể thức giấy ô vuông `稿纸`",
            "Khắc phục lỗi dùng dấu phẩy `,` thay cho dấu liệt kê `、` (`北京、上海和广州`), dùng `《》` cho tên sách/phim/bài báo (không dùng ngoặc kép!), lùi đầu đoạn đúng 2 ô vuông (`空两格`) và cấm đặt dấu câu ở ô đầu dòng",
            "Bài tập chuẩn hóa thể thức `稿纸` và sửa 20 lỗi dấu câu trong văn bản tiếng Trung của người Việt",
            ["quy_tac_dau_cau_dunhao", "shuminghao_ten_sach_bao", "the_thuc_giay_o_vuong_gaozhi", "lui_dau_dong_hai_o"],
            4,
        ),
        (
            "zh2_d67_hsk5_q99_five_words_composition",
            "Chiến thuật Viết đoạn văn 80–100 chữ kết hợp 5 từ cho sẵn (`HSK 5 第99题`) không gượng ép",
            "Kỹ thuật nhóm 5 từ rời rạc (danh từ + động từ + tính từ + phó từ/liên từ) vào 1 trục tình huống thống nhất (Công sở, Học tập hoặc Gia đình) trong 8 phút, đảm bảo dùng đúng từ loại của từng từ",
            "Thực hành viết 6 đoạn văn mẫu hoàn chỉnh cho 6 bộ 5 từ khó khác nhau đạt trọn vẹn tiêu chí mạch lạc & ngữ pháp",
            ["viet_doan_5_tu_hsk5_q99", "gom_truc_tinh_huong_5_tu", "dung_chuan_tu_loai_hsk5", "ky_thuat_viet_nhanh_8_phut"],
            4,
        ),
        (
            "zh2_d68_hsk5_q100_picture_essay_writing",
            "Chiến thuật Viết bài văn 100 chữ từ Hình ảnh (`HSK 5 第100题`): Kể chuyện sinh động vs Bình luận hiện tượng",
            "Phân biệt tranh tình huống cụ thể (viết theo mạch tự sự + miêu tả chi tiết) và tranh châm biếm/biểu tượng xã hội (viết theo mạch `Mô tả tranh -> Nêu ý nghĩa ẩn dụ -> Đề xuất giải pháp`)",
            "Viết hoàn chỉnh 5 bài văn nhìn tranh (3 bài tự sự, 2 bài nghị luận hiện tượng xã hội) có nâng cấp từ vựng bậc cao",
            ["viet_van_nhin_tranh_q100", "phan_biet_tu_su_nghi_luan", "mieu_ta_tranh_cham_biem", "nang_cap_tu_vung_bai_viet"],
            4,
        ),
        (
            "zh2_d69_argumentative_essay_500_chars",
            "Kiến trúc Bài nghị luận 500 chữ chuẩn 4 đoạn (`起 – 承 – 转 – 合`): Mở bài dẫn đề, Luận cứ hai mặt & Kết bài đắt giá",
            "Vận dụng cấu trúc câu đắt (`不可否认的是..., 正所谓..., 归根结底, 唯有如此...才...`) để xây dựng bài luận 500 chữ chặt chẽ phục vụ du học học bổng chính phủ CSC/Đài Loan và công việc",
            "2 bài luận 500 chữ hoàn chỉnh (Chủ đề 1: Trí tuệ nhân tạo và Tương lai nghề nghiệp; Chủ đề 2: Kế hoạch học tập – nghiên cứu xin học bổng)",
            ["bo_cuc_qi_cheng_zhuan_he", "viet_luan_500_chu_hoc_bong", "ke_hoach_hoc_tap_csc", "cau_truc_nghi_luan_bac_cao"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)["days"]
U5_2_DAYS.append(
    make_day(
        "zh2_d70_review_reading_writing_hsk5",
        "Ôn tập tích lũy Chương 5: Tổng duyệt Kỹ thuật Đọc nhanh báo chí, Quy tắc dấu câu & Viết luận HSK 5",
        "Hệ thống hóa phương pháp `主谓宾骨干法`, mẹo giải `完形填空`, 4 bẫy đọc hiểu, thể thức `稿纸` và công thức viết Câu 99, Câu 100 & bài luận 500 chữ",
        "Đề luyện tập tích hợp Đọc – Viết HSK 5 trong khung giờ bấm đồng hồ thực tế kèm bài chữa chi tiết",
        keywords=["on_tap_doc_viet_hsk5", "kiem_tra_toc_do_doc_bao", "tong_duyet_ky_nang_viet"],
        lesson_type="review",
        difficulty=4,
        archetype=ARCH,
    )
)
U5_2 = make_unit(
    "zh2_u14_essay_writing_500_chars",
    "Chiến Lược Viết Đoạn Kết Hợp 5 Từ, Viết Truyện Nhìn Tranh & Bài Luận 500 Chữ Chuẩn Mực",
    "Làm chủ bố cục văn viết chữ Hán (ô vuông `稿纸`), quy tắc chấm câu tiếng Trung và kỹ thuật nâng cấp từ vựng.",
    U5_2_DAYS,
    difficulty="advanced",
)

U5_3 = make_unit(
    "zh2_u15_capstone_hsk5_modern_chinese",
    "Đồ Án Tốt Nghiệp Khóa 2: Chuyên San Đời Sống Số Trung Hoa, Thuyết Trình `成语` & Sát Hạch HSK 5",
    "Tổng hợp ngữ pháp phức hợp, từ cận nghĩa, kho thành ngữ 4 chữ và ngôn ngữ hiện đại thành hồ sơ năng lực Trung – Cao cấp.",
    [
        make_day(
            "zh2_d71_cap1_synonym_false_friend_guide",
            "Capstone Ngày 1: Biên soạn Cẩm nang Đối chiếu 80 Cặp Từ Cận Nghĩa & Bẫy Hán-Việt cho Người Việt",
            "Tổng hợp có hệ thống các cặp từ dễ nhầm nhất từ Chương 1–2 kèm câu ví dụ đúng/sai thực tế và bảng từ vựng đối chiếu Đại Lục – Đài Loan",
            "Tài liệu cẩm nang song ngữ 80 mục phân biệt từ vựng HSK 4–5 kèm sơ đồ quyết định chọn từ nhanh",
            keywords=["capstone_zh2_cam_nang_can_nghia", "tong_hop_bay_han_viet", "so_do_chon_tu_hsk5"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh2_d72_cap2_digital_china_magazine_feature",
            "Capstone Ngày 2: Viết Chuyên đề Báo chí 600 chữ về Đời sống Số & Xu hướng Xã hội Trung Quốc – Đài Loan",
            "Ứng dụng liên từ phức hợp, cấu trúc câu văn viết `书面语`, dấu câu chuẩn `稿纸` và tối thiểu 6 `成语` tự nhiên đúng sắc thái",
            "Bài chuyên đề báo chí 600 chữ hoàn chỉnh (kèm bản đối chiếu song song chữ Giản thể và chữ Phồn thể)",
            keywords=["capstone_zh2_chuyen_de_600_chu", "song_ban_gian_phon_the", "viet_bao_chi_hien_dai"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh2_d73_cap3_chengyu_keynote_speech",
            "Capstone Ngày 3: Thuyết trình Khẩu ngữ 5 phút ứng dụng Thành ngữ `成语` & Phản biện Quan điểm Xã hội",
            "Lồng ghép mượt mà điển tích thành ngữ, cấu trúc `与其...不如 / 之所以...是因为 / 不仅...甚至` vào bài nói chuẩn HSKK Trung – Cao cấp",
            "Kịch bản diễn thuyết + bản thu âm 5 phút thuyết trình không phụ thuộc giấy kèm câu trả lời phản biện giả định",
            keywords=["capstone_zh2_thuyet_trinh_5_phut", "dien_thuyet_ung_dung_chengyu", "phan_bien_khau_ngu_hsk5"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh2_d74_cap4_scholarship_career_dossier",
            "Capstone Ngày 4: Hoàn thiện Bộ Hồ sơ Cá nhân Tiếng Trung (CV Chuyên nghiệp + Kế hoạch Nghiên cứu/Làm việc 500 chữ)",
            "Chuyển hóa toàn bộ kinh nghiệm học tập và công việc sang tiếng Trung trang trọng (`书面语`), tránh sạch lỗi dịch máy và bẫy Hán-Việt",
            "Bộ hồ sơ `中文简历` + `学习/工作计划书` 500 chữ chuẩn mực sẵn sàng nộp doanh nghiệp Trung Quốc/Đài Loan hoặc học bổng",
            keywords=["capstone_zh2_ho_so_jianli", "ke_hoach_lam_viec_500_chu", "van_phong_chuyen_nghiep"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh2_d75_cap5_full_hsk5_simulation_audit",
            "Capstone Ngày 5: Thi thực chiến mô phỏng toàn phần HSK 5 (Nghe – Đọc – Viết) & Kiểm toán Lỗi Cá nhân",
            "Làm trọn đề mô phỏng HSK 5 dưới áp lực thời gian chuẩn (125 phút), tự chấm chi tiết phần Viết câu 99–100 và lập lộ trình tiến lên HSK 6",
            "Hồ sơ kết quả thi mô phỏng HSK 5 kèm bản phân tích lỗi sai theo 4 nhóm kỹ năng và kế hoạch khắc phục",
            keywords=["capstone_zh2_mo_phong_hsk5", "kiem_toan_nang_luc_hsk5", "chuan_bi_tien_len_hsk6"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
    ],
    difficulty="advanced",
)

COURSE_SPEC = {
    "course_id": "zh2_hsk4_5_chengyu_modern_life",
    "title": "Khóa 2: Ngữ Pháp Trung – Cao Cấp HSK 4–5, Bẫy Hán-Việt, Thành Ngữ (成语) & Đời Sống Số Hiện Đại",
    "domain": "Tiếng Trung Quốc (HSK 4-5 Grammar, Sino-Vietnamese Contrast, Chengyu & Modern Digital China)",
    "archetype": ARCH,
    "category": "flagship",
    "prerequisites_courses": ["zh1_pinyin_radicals_hsk1_3"],
    "minutes_per_day": 60,
    "summary": (
        "Bứt phá lên trình độ sử dụng tiếng Trung thành thạo HSK 4–5 & HSKK Trung cấp: làm chủ hệ thống liên từ phức hợp, "
        "hóa giải triệt để bẫy từ đồng hình Hán-Việt lệch nghĩa và 60+ cặp từ cận nghĩa dễ nhầm, nắm vững 100 thành ngữ 4 chữ (`成语`) "
        "kèm điển tích và sắc thái khen–chê, hòa nhập ngôn ngữ đời sống số/mạng xã hội Trung Quốc – Đài Loan, đọc nhanh báo chí và viết luận 500 chữ sắc bén."
    ),
    "learning_outcomes": [
        "Vận dụng chính xác toàn bộ liên từ nhượng bộ, điều kiện, đánh đổi và giới từ học thuật HSK 4–5",
        "Phân biệt rạch ròi các cặp từ cận nghĩa và loại bỏ 100% lỗi dùng nhầm từ Hán-Việt khác nghĩa",
        "Sử dụng đúng ngữ cảnh và sắc thái 100 thành ngữ 4 chữ (成语) thông dụng nhất kèm từ vựng đời sống số Đại Lục – Đài Loan",
        "Đọc lướt báo chí tốc độ 250 chữ/phút và viết hoàn chỉnh bài nghị luận 500 chữ đạt chuẩn HSK 5 & HSKK Trung cấp",
    ],
    "chapters": [
        make_chapter(
            "zh2_ch01_complex_conjunctions",
            "Chương 1: Liên Từ Phức Hợp Nhượng Bộ – Điều Kiện – Tăng Tiến & Khung Giới Từ HSK 4–5",
            "Xây dựng mạch câu ghép logic chặt chẽ và đặt đúng vị trí chủ ngữ – phó từ liên kết.",
            [U1_1, U1_2, U1_3],
        ),
        make_chapter(
            "zh2_ch02_synonyms_sino_vietnamese",
            "Chương 2: Phẫu Thuật Từ Cận Nghĩa & Phá Bẫy Từ Đồng Hình Hán-Việt Lệch Nghĩa",
            "Tận dụng quy luật âm Hán-Việt để nhớ từ nhanh mà không sập bẫy dịch ghép chữ cơ học.",
            [U2_1, U2_2, U2_3],
        ),
        make_chapter(
            "zh2_ch03_chengyu_idioms",
            "Chương 3: Kho Thành Ngữ 4 Chữ (`成语`) Cốt Lõi, Điển Tích & Phòng Khám Bắt Lỗi Sắc Thái",
            "Nắm vững cấu trúc ngữ pháp, điển tích và ranh giới khen–chê của 100 thành ngữ đắt giá nhất.",
            [U3_1, U3_2, U3_3],
        ),
        make_chapter(
            "zh2_ch04_digital_china_taiwan",
            "Chương 4: Đời Sống Số Hiện Đại, Ngôn Ngữ Mạng & Đối Chiếu Đại Lục – Đài Loan (`HSKK 中级`)",
            "Giao tiếp thời thượng trong hệ sinh thái siêu ứng dụng và linh hoạt giữa Phổ thông – Quốc ngữ Đài Loan.",
            [U4_1, U4_2, U4_3],
        ),
        make_chapter(
            "zh2_ch05_journalism_essay_hsk5",
            "Chương 5: Kỹ Thuật Đọc Nhanh Báo Chí, Viết Luận 500 Chữ & Đồ Án Tốt Nghiệp HSK 5",
            "Giải phẫu câu dài báo chí, chuẩn hóa văn viết ô vuông và hoàn thành đồ án tổng hợp HSK 5.",
            [U5_1, U5_2, U5_3],
        ),
    ],
}
