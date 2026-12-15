"""Course 1: Ngữ Âm Pinyin Bắc Kinh, Chiết Tự 214 Bộ Thủ & Giao Tiếp Cốt Lõi HSK 1–3 (81 Days)."""

from __future__ import annotations

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, make_day, make_unit, unit_from_rows

ARCH = "research_humanities_lang"

# ─── CHAPTER 1: NGỮ ÂM PINYIN BẮC KINH CHUẨN & KHẮC PHỤC ĐIỂM MÙ NGƯỜI VIỆT (16 DAYS) ───
U1_1 = unit_from_rows(
    "zh1_u01_finals_labials",
    "Hệ Thống Vận Mẫu Đơn – Kép & Thanh Mẫu Hai Môi – Đầu Lưỡi Bật Hơi",
    "Phát âm chuẩn xác vận mẫu đơn/kép, phân biệt dứt điểm vận mẫu mũi trước `-n` với mũi sau `-ng` và cặp thanh mẫu bật hơi – không bật hơi.",
    [
        (
            "zh1_d01_six_simple_finals",
            "Khẩu hình 6 Vận mẫu đơn `a, o, e, i, u, ü` và cách giữ tròn môi âm `ü (鱼 yú)`",
            "Định vị độ mở hàm và vị trí lưỡi của `a, o, e (ưa Bắc Kinh), i, u, ü`; quy tắc lược dấu hai chấm khi `ü` đi sau `j, q, x, y` (`ju, qu, xu, yu` trong `去 qù`, `雨 yǔ`)",
            "Bảng đối chiếu khẩu hình 6 vận mẫu đơn kèm bản thu âm 30 âm tiết chuẩn (`妈 mā, 鹅 é, 鱼 yú, 女 nǚ, 绿 lǜ`) tự kiểm tra qua gương",
            ["pinyin_van_mau_don", "khau_hinh_tron_moi_yu", "quy_tac_bo_dau_hai_cham", "am_ua_bac_kinh"],
            1,
        ),
        (
            "zh1_d02_aspirated_stops_bpmf_dtnl",
            "Đối lập Bật hơi và Không bật hơi: Nhóm môi `b/p/m/f` & Đầu lưỡi `d/t/n/l`",
            "Cơ chế luồng hơi bật mạnh qua tờ giấy của `p (怕 pà), t (他 tā)` so với âm không bật hơi vô thanh `b (爸 bà), d (大 dà)` mà người Việt hay nhầm thành âm hữu thanh tiếng Việt",
            "Bài kiểm tra tờ giấy A4 với 24 cặp tối thiểu (`八 bā vs 怕 pà`, `饱 bǎo vs 跑 pǎo`, `肚 dù vs 兔 tù`, `男 nán vs 蓝 lán`) kèm câu hội thoại chào hỏi ngắn",
            ["thanh_mau_bat_hoi", "cap_toi_thieu_bp_dt", "thi_nghiem_to_giay_pinyin", "phan_biet_nan_lan"],
            1,
        ),
        (
            "zh1_d03_compound_diphthongs",
            "Vận mẫu kép chuyển khẩu hình mượt `ai, ei, ao, ou` và nhóm đệm `ia, ie, ua, uo, üe`",
            "Nguyên tắc lướt nguyên âm chính sang âm cuối trong `买 mǎi, 给 gěi, 好 hǎo, 走 zǒu, 家 jiā, 写 xiě, 国 guó, 月 yuè`; quy tắc viết tắt `iou -> iu (六 liù)`, `uei -> ui (对 duì)`",
            "Bản luyện đọc 20 từ vựng đời sống chứa vận mẫu kép và giải mã âm ẩn trong `流 liú (lióu)`, `贵 guì (guèi)` không nuốt nguyên âm giữa",
            ["van_mau_kep_pinyin", "quy_tac_viet_tat_iu_ui", "chuyen_khau_hinh_nguyen_am", "doc_chuan_liu_gui"],
            1,
        ),
        (
            "zh1_d04_nasal_finals_n_vs_ng",
            "Phân biệt Vận mẫu mũi trước `-n` và Mũi sau `-ng`: `an/ang, en/eng, in/ing, ian/iang`",
            "Vị trí đầu lưỡi chạm lợi trên của `-n` (`安 ān, 门 mén, 新 xīn`) đối lập gốc lưỡi hạ thấp mở khoang mũi của `-ng` (`忙 máng, 冷 lěng, 听 tīng, 亮 liàng`) và `un (uen) vs ong/iong`",
            "Bộ thẻ luyện nghe chép chính tả phân biệt 20 cặp từ dễ nhầm (`半 bàn vs 棒 bàng`, `真 zhēn vs 争 zhēng`, `人民 rénmín vs 人名 rénmíng`)",
            ["van_mau_mui_truoc_sau", "phan_biet_an_ang", "phan_biet_in_ing", "nghe_chep_pinyin_mui"],
            1,
        ),
        (
            "zh1_d05_velar_gkh_spelling_rules",
            "Thanh mẫu gốc lưỡi `g, k, h` và Quy tắc chính tả chữ cái đầu `y, w` kèm dấu cách âm `'`",
            "Phát âm gốc lưỡi `哥 gē, 喝 hē (ma sát sâu hơn h tiếng Việt), 渴 kě`; quy tắc chuyển `i -> y, u -> w, ü -> yu` đầu âm tiết và dấu cách âm `'` phân ranh giới `西安 Xī'ān vs 先 xiān`",
            "Bài tập chuẩn hóa chính tả Pinyin cho 35 tên địa danh và từ ghép (`北京 Běijīng, 上海 Shànghǎi, 女儿 nǚ'ér, 天安门 Tiān'ānmén`)",
            ["thanh_mau_goc_luoi_gkh", "quy_tac_chinh_ta_yw", "dau_cach_am_xian", "chuan_hoa_pinyin_dia_danh"],
            1,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U1_2 = unit_from_rows(
    "zh1_u02_palatals_retroflex",
    "Tam Giác Âm Khó Nhất Cho Người Việt: Mặt Lưỡi `j/q/x`, Đầu Lưỡi Thẳng `z/c/s` & Quặt Lưỡi `zh/ch/sh/r`",
    "Làm chủ vị trí đặt lưỡi của 3 nhóm âm xát – tắc xát gây sai nhiều nhất đối với người Việt học tiếng Trung.",
    [
        (
            "zh1_d06_palatals_jqx",
            "Nhóm âm mặt lưỡi `j, q, x`: Đầu lưỡi tì chân răng dưới trong `鸡 jī, 七 qī, 西 xī`",
            "Kỹ thuật ép đầu lưỡi xuống sau răng cửa dưới và nâng mặt lưỡi sát ngạc cứng cho `j (không bật hơi), q (bật hơi mạnh), x (xát êm)` kết hợp nhóm vận mẫu `i/ü` (`家 jiā, 请 qǐng, 学 xué, 休息 xiūxi`)",
            "Bản thu âm 15 câu ngắn chứa mật độ cao `j, q, x` (`星期七 xīngqī, 请进 qǐng jìn, 学习汉语 xuéxí Hànyǔ`) sửa triệt để lỗi đọc `q` thành `ch` tiếng Việt",
            ["am_mat_luoi_jqx", "dau_luoi_chan_rang_duoi", "bat_hoi_am_qi", "sua_loi_jqx_nguoi_viet"],
            1,
        ),
        (
            "zh1_d07_dental_sibilants_zcs",
            "Nhóm âm đầu lưỡi thẳng `z, c, s` và Vận mẫu đặc biệt `-i` (ư đầu lưỡi) trong `字 zì, 次 cì, 四 sì`",
            "Đặt đầu lưỡi chạm mặt sau răng cửa trên cho `早 zǎo, 菜 cài, 三 sān`; cơ chế kéo dài độ rung dây thanh không tròn môi của `-i` đi sau `z, c, s` (`资 zī, 词 cí, 思 sī` khác hẳn `i` trong `bi/ni`)",
            "Sơ đồ cắt dọc khoang miệng + bài luyện đọc đối chiếu `字 zì vs 记 jì`, `擦 cā vs 掐 qiā`, `散 sàn vs 线 xiàn`",
            ["am_dau_luoi_thang_zcs", "van_mau_dac_biet_zi_ci_si", "tắc_xat_bat_hoi_ci", "doi_chieu_zcs_jqx"],
            1,
        ),
        (
            "zh1_d08_retroflex_zh_ch_sh_r",
            "Nhóm âm quặt lưỡi Bắc Kinh `zh, ch, sh, r`: Uốn đầu lưỡi lên ngạc cứng (`知 zhī, 吃 chī, 师 shī, 日 rì`)",
            "Góc cong đầu lưỡi chạm tiền ngạc cứng không rung môi của `zh, ch (bật hơi), sh` và âm xát hữu thanh quặt lưỡi `r` (`热 rè, 人 rén, 软 ruǎn` không rung lưỡi như r tiếng Ý/Việt miền Bắc)",
            "Bài đọc líu lưỡi kinh điển Bắc Kinh `四是四，十是十，十四是十四，四十是四十` tốc độ chuẩn 90 âm tiết/phút",
            ["am_quat_luoi_zh_ch_sh_r", "khau_hinh_am_ri", "liu_luoi_si_shi_shi", "phat_am_chuan_pho_thong"],
            1,
        ),
        (
            "zh1_d09_minimal_pairs_sibilant_matrix",
            "Phân biệt chéo Ma trận `z/zh, c/ch, s/sh` và `j/z/zh, q/c/ch, x/s/sh` trong giao tiếp thực",
            "Đối chiếu âm học 18 cặp từ dễ gây hiểu nhầm nghiêm trọng (`主力 zhǔlì vs 阻力 zǔlì`, `找到 zhǎodào vs 早到 zǎodào`, `诗人 shīrén vs 私人 sīrén`, `睡觉 shuìjiào vs 水饺 shuǐjiǎo`)",
            "Bài kiểm tra nghe mù phân loại 30 cặp âm tiết na ná nhau và hội thoại đặt món `水饺 shuǐjiǎo` – hỏi giá không bị người bản xứ nghe nhầm",
            ["ma_tran_cap_am_sibilant", "phan_biet_zh_z_ch_c", "shuijiao_banh_sui_cao", "nghe_phan_am_chuan"],
            2,
        ),
        (
            "zh1_d10_syllable_table_error_clinic",
            "Bắt lỗi 12 thói quen Việt hóa âm Pinyin (`e` đọc thành e, `ui` thiếu âm ê, `üan` đọc thành uan)",
            "Chẩn đoán và sửa 12 lỗi hệ thống người Việt thường mắc: `喝水 hēshuǐ` đọc nhầm thành 'he suẩy', `学院 xuéyuàn` mất tròn môi, `朋友 péngyou` đọc nhầm 'pấng dâu', `问题 wèntí` bật hơi sai",
            "Bảng chẩn đoán cá nhân hóa 25 từ hay phát âm sai nhất ở HSK 1–2 kèm bản ghi âm trước – sau khi chỉnh khẩu hình",
            ["sua_loi_viet_hoa_pinyin", "khau_hinh_heshui_xueyuan", "chan_doan_ngu_am_ca_nhan", "bang_400_am_tiet_han_ngu"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U1_3_DAYS = unit_from_rows(
    "zh1_u03_tones_sandhi_erhua",
    "Bốn Thanh Điệu, Biến Điệu Thanh 3 – `一` – `不`, Thanh Nhẹ & Âm Cuốn Lưỡi `儿化`",
    "Nắm vững cao độ 5 bậc của 4 thanh điệu và tự động áp dụng mọi quy tắc biến điệu trong chuỗi lời nói tự nhiên.",
    [
        (
            "zh1_d11_four_tones_pitch_contour",
            "Thang cao độ 5 bậc (`55, 35, 214, 51`) và kỹ thuật Thanh 3 nửa (`半三声` - `21` khi đứng trước thanh 1/2/4)",
            "Biểu đồ cao độ Chao Yuen Ren: Thanh 1 ngang cao (`妈 mā 55`), Thanh 2 vút lên (`麻 má 35`), Thanh 3 trầm gãy (`马 mǎ 214` -> đọc gọn `21` trong `老师 lǎoshī, 好吃 hǎochī, 好看 hǎokàn`), Thanh 4 dứt khoát từ đỉnh (`骂 mà 51`)",
            "Sơ đồ đường nét cao độ 5 bậc + chuỗi bài luyện 16 tổ hợp ghép đôi 2 âm tiết (`1+1..4+4`) giữ nguyên độ cao Thanh 1 không bị tụt giọng",
            ["bon_thanh_dieu_55_35_214_51", "ban_tam_thanh_21", "bieu_do_cao_do_pinyin", "to_hop_hai_am_tiet"],
            1,
        ),
        (
            "zh1_d12_third_tone_sandhi_chains",
            "Quy tắc Biến điệu Thanh 3 liên tiếp (`3+3 -> 2+3`) và phân nhóm ngữ nghĩa chuỗi 3–4 Thanh 3",
            "Biến điệu bắt buộc `你好 nǐhǎo -> níhǎo`, `可以 kěyǐ -> kéyǐ`; cách ngắt nhịp theo cấu trúc `2+1` (`展览馆 zhǎnlǎnguǎn -> zhánlánguǎn`) đối lập `1+2` (`我很好 wǒ hěn hǎo -> wǒ hén hǎo`)",
            "Bản đánh dấu nhịp ngắt và biến điệu thực tế cho 15 câu chứa 3–5 thanh 3 liên tiếp (`我也想买五把好雨伞`) kèm bản đọc trôi chảy",
            ["bien_dieu_thanh_ba", "nhom_nhip_2_1_va_1_2", "chuoi_thanh_ba_lien_tiep", "ngu_dieu_tu_nhien_hsk"],
            1,
        ),
        (
            "zh1_d13_yi_and_bu_tone_sandhi",
            "Quy tắc Biến điệu toàn diện của Chữ Nhất (`一` - `yī/yí/yì`) và Chữ Bất (`不` - `bù/bú`)",
            "`一` giữ thanh 1 khi đếm số/số thứ tự (`第一 dì-yī`), đổi thành thanh 2 `yí` trước thanh 4 (`一个 yí gè, 一样 yíyàng`), đổi thành thanh 4 `yì` trước thanh 1/2/3 (`一天 yì tiān, 一起 yìqǐ`); `不` đổi thành `bú` trước thanh 4 (`不是 bú shì, 不错 búcuò`) và đọc nhẹ khi kẹp giữa `去不去 qù bu qù`",
            "Đoạn hội thoại giao dịch ngắn nhúng đủ 12 trường hợp biến điệu của `一` và `不` kèm bảng quy tắc bỏ túi tự kiểm chứng",
            ["bien_dieu_chu_yi", "bien_dieu_chu_bu", "cau_hoi_chinh_phan_bu", "phan_xa_yi_ge_bu_shi"],
            2,
        ),
        (
            "zh1_d14_neutral_tone_meaning_contrast",
            "Thanh nhẹ (`轻声` - Qīngshēng): Cao độ phụ thuộc âm trước và các cặp từ đổi nghĩa theo thanh nhẹ",
            "Độ ngắn và cao độ của thanh nhẹ sau thanh 1/2/3/4 (`妈妈 māma, 爷爷 yéye, 姐姐 jiějie, 爸爸 bàba`); phân biệt cặp từ có thanh gốc vs thanh nhẹ đổi hẳn nghĩa (`东西 dōngxi đồ vật vs dōngxī đông tây`, `地道 dìdao chính gốc vs dìdào địa đạo`)",
            "Bảng phân tích 15 cặp từ phân biệt nghĩa nhờ thanh nhẹ và bài luyện đọc 10 câu trợ từ cuối câu (`吗, 呢, 吧, 了, 的`) nhẹ tự nhiên",
            ["thanh_nhe_qingsheng", "dongxi_phan_biet_nghia", "tro_tu_ngu_khi_nhe", "cao_do_phu_thuoc_thanh_nhe"],
            2,
        ),
        (
            "zh1_d15_erhua_beijing_rhotic",
            "Âm cuốn lưỡi Bắc Kinh (`儿化音` - Érhuà): Quy tắc biến âm và sắc thái khẩu ngữ thân mật",
            "Cơ chế uốn lưỡi đồng thời ở cuối vận mẫu (`哪儿 nǎr, 这儿 zhèr, 一点儿 yìdiǎnr, 聊天儿 liáotiānr, 小孩儿 xiǎoháir, 玩儿 wánr` mất đuôi `-n/-i` khi cuốn lưỡi) và phân biệt `儿` độc lập (`儿子 érzi`) với hậu tố `-r`",
            "Hội thoại hỏi đường và hẹn gặp tại Bắc Kinh sử dụng tự nhiên 12 từ `儿化音` đối chiếu với cách nói phương Nam (`哪里/这里`)",
            ["am_cuon_luoi_erhua", "khau_ngu_bac_kinh_nar_zher", "bien_am_wanr_yidianr", "doi_chieu_bac_nam_trung_quoc"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)["days"]
U1_3_DAYS.append(
    make_day(
        "zh1_d16_review_pinyin_sandhi",
        "Ôn tập tích lũy Chương 1: Tổng duyệt Ngữ âm Pinyin, Tam giác âm xát & Biến điệu tự động",
        "Hệ thống hóa bảng 400 âm tiết Pinyin, đối chiếu `j/q/x - z/c/s - zh/ch/sh/r`, kiểm tra phản xạ biến điệu Thanh 3, `一`, `不`, thanh nhẹ và `儿化`",
        "Bài tự sát hạch đọc to 50 từ dễ sai + nghe chép 10 câu hội thoại HSK 1 đạt độ chính xác thanh điệu >= 90%",
        keywords=["on_tap_pinyin_toan_dien", "kiem_tra_bien_dieu", "phan_xa_am_tiet_hsk1"],
        lesson_type="review",
        difficulty=2,
        archetype=ARCH,
    )
)
U1_3 = make_unit(
    "zh1_u03_tones_sandhi_erhua",
    "Bốn Thanh Điệu, Biến Điệu Thanh 3 – `一` – `不`, Thanh Nhẹ & Âm Cuốn Lưỡi `儿化`",
    "Nắm vững cao độ 5 bậc của 4 thanh điệu và tự động áp dụng mọi quy tắc biến điệu trong chuỗi lời nói tự nhiên.",
    U1_3_DAYS,
    difficulty="beginner",
)

# ─── CHAPTER 2: BÚT THUẬN, 214 BỘ THỦ CHIẾT TỰ & ĐỐI CHIẾU GIẢN – PHỒN THỂ (16 DAYS) ───
U2_1 = unit_from_rows(
    "zh1_u04_strokes_liushu_structure",
    "Tám Nét Cơ Bản, 7 Quy Tắc Bút Thuận Chuẩn & Nguyên Lý Cấu Tạo Lục Thư (`六书`)",
    "Viết chữ Hán cân đối trong ô Điền tự cách và hiểu bản chất cấu tạo chữ để nhớ sâu không cần chép phạt máy móc.",
    [
        (
            "zh1_d17_eight_strokes_yongzi_bafa",
            "Tám nét cơ bản Vĩnh tự bát pháp (`永字八法`) và các nét gập phức hợp dễ viết sai",
            "Nhận diện và viết đúng hướng bút của Chấm (`点`), Ngang (`横`), Sổ (`竖`), Phẩy (`撇`), Mác (`捺`), Hất (`提`), Móc (`钩`), Gập (`折`); phân biệt nét gập 1 nét liền `横折 / 竖弯钩` không nhấc bút giữa chừng (`九, 水, 女, 乃`)",
            "Trang luyện viết chuẩn ô Điền tự cách (`田字格`) cho chữ `永` và 24 chữ Hán đơn thể nền tảng ghi rõ tổng số nét (`笔画数`)",
            ["vinh_tu_bat_phap", "tam_net_co_ban_han_tu", "net_gap_phuc_hop", "luyen_viet_dien_tu_cach"],
            1,
        ),
        (
            "zh1_d18_seven_stroke_order_rules",
            "Bảy Quy tắc Bút thuận bất biến (`笔顺规则`) và xử lý ngoại lệ chữ có khung bao vây",
            "Ngang trước sổ sau (`十`), phẩy trước mác sau (`八`), trên trước dưới sau (`三`), trái trước phải sau (`你`), ngoài trước trong sau (`月`), vào nhà trước đóng cửa sau (`回, 国`), giữa trước hai bên sau (`小, 水`); ngoại lệ khung bao dưới `辶/廴` viết sau cùng (`远, 建`)",
            "Bảng giải phẫu thứ tự từng nét của 20 chữ hay viết ngược bút thuận nhất (`火, 方, 万, 车, 母, 必, 国, 远`)",
            ["bay_quy_tac_but_thuan", "ngoai_le_bo_quay_chuo", "vao_nha_dong_cua_guo", "dem_net_chinh_xac"],
            1,
        ),
        (
            "zh1_d19_spatial_character_layouts",
            "Cấu trúc không gian 7 kiểu bố cục chữ Hán & kỹ thuật gõ Pinyin chọn đúng chữ đồng âm",
            "Tỷ lệ vàng giữa các bộ phận trong kết cấu độc thể, trái–phải (`好`), trái–giữa–phải (`谢`), trên–dưới (`字`), trên–giữa–dưới (`茶`), bán bao vây (`病, 同, 医`), toàn bao vây (`园`); cấu hình bộ gõ Pinyin trên máy tính/điện thoại tránh chọn nhầm chữ đồng âm (`在 vs 再`, `她 vs 他 vs 它`)",
            "Sơ đồ 7 khung bố cục hình học chữ Hán + bài thực hành gõ 15 câu tiếng Trung tốc độ 35 chữ/phút không sai chữ đồng âm",
            ["bo_cuc_khong_gian_han_tu", "ty_le_trai_phai_tren_duoi", "ky_thuat_go_pinyin_ime", "phan_biet_dong_am_zai_ta"],
            1,
        ),
        (
            "zh1_d20_pictographs_ideographs_compounds",
            "Lục thư Phần 1: Tượng hình (`象形`), Chỉ sự (`指事`) và Hội ý (`会意`) ghép nghĩa trực quan",
            "Sự tiến hóa từ Giáp cốt văn sang Khải thư của chữ Tượng hình (`日, 月, 山, 水, 木, 人, 口, 目`), Chỉ sự đánh dấu vị trí (`上, 下, 本, 末, 刃`) và Hội ý ghép hình sinh nghĩa mới (`休 = 亻+木` người tựa cây nghỉ ngơi, `明 = 日+月`, `看 = 手+目`, `森 = 3 木`)",
            "Bộ sơ đồ cây chiết tự 30 chữ Tượng hình – Chỉ sự – Hội ý giúp nhìn mặt chữ suy ra ngay nghĩa gốc trong 5 giây",
            ["luc_thu_tuong_hinh", "chu_chi_su_shang_xia", "chu_hoi_y_xiu_ming_kan", "nguon_goc_giap_cot_van"],
            1,
        ),
        (
            "zh1_d21_phono_semantic_xingsheng",
            "Lục thư Phần 2: Chữ Hình thanh (`形声字` — chiếm >80% Hán tự) tách Hình phù chỉ nghĩa & Thanh phù gợi âm",
            "Quy luật 1 gốc âm sinh chuỗi chữ cùng họ: gốc `青 qīng` + `氵` (nước trong `清 qīng`) + `讠` (lời mời `请 qǐng`) + `忄` (tình cảm `情 qíng`) + `日` (trời nắng `晴 qíng`) + `目` (con ngươi `睛 jīng`); tương tự các họ `包 bāo, 巴 bā, 马 mǎ, 方 fāng, 交 jiāo`",
            "Bản đồ tư duy 6 chùm chữ Hình thanh (36 Hán tự thông dụng) phân tách rõ cột Bộ nghĩa – Gốc âm – Âm Hán-Việt – Nghĩa hiện đại",
            ["chu_hinh_thanh_xingsheng", "hinh_phu_va_thanh_phu", "chum_chu_goc_qing_bao", "nhan_toc_do_nho_han_tu"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U2_2 = unit_from_rows(
    "zh1_u05_radicals_human_actions",
    "Hệ Thống Bộ Thủ Nhóm Con Người, Cơ Thể, Tâm Lý, Ngôn Ngữ & Hành Động Cốt Lõi",
    "Giải mã ý nghĩa cốt lõi và biến thể vị trí của nhóm bộ thủ tần suất cao nhất xoay quanh con người và giao tiếp.",
    [
        (
            "zh1_d22_radicals_person_family_gender",
            "Nhóm Bộ thủ Con người & Gia đình: Nhân đứng `亻(人)`, Nhân đi `儿`, Nữ `女`, Tử `子`, Miên `宀`",
            "Hình thái biến đổi khi đứng bên trái của `人 -> 亻` (`你, 他, 住, 作, 休, 体`), bộ `女` (`妈, 姐, 妹, 姓, 她, 娶`), bộ `子` (`学, 孩`), mái nhà `宀` vs khăn trùm `冖` (`家, 室, 安, 宿 vs 写`)",
            "Bảng chiết tự 30 từ vựng gia đình – nhân xưng – nơi ở kèm đoạn văn tự giới thiệu gia đình viết tay không nhìn phiên âm",
            ["bo_nhan_dung_ren", "bo_nu_bo_tu_bo_mien", "phan_biet_mai_nha_mien_mich", "chiet_tu_gia_dinh"],
            1,
        ),
        (
            "zh1_d23_radicals_hand_foot_movement",
            "Nhóm Bộ thủ Tay – Chân – Di chuyển: Tài gảy `扌(手)`, Túc `⻊(足)`, Quai xước `辶`, Nhân kép `彳`",
            "Phân biệt động tác tay `扌` (`打, 找, 拿, 把, 接, 换, 推, 拉`), động tác chân `⻊` (`跑, 跳, 踢, 路, 跟`), đi xa bằng đường lớn `辶` (`远, 近, 送, 进, 退, 选`) và bước đi trên phố `彳` (`行, 往, 律, 待, 很`)",
            "Bộ flashcard 32 động từ vận động – thao tác đời thường kèm câu mệnh lệnh lịch sự `请把门打开 / 往前走`",
            ["bo_tai_gay_shou", "bo_tuc_va_quai_xuoc", "bo_nhan_kep_chi", "dong_tu_thao_tac_di_chuyen"],
            2,
        ),
        (
            "zh1_d24_radicals_mouth_speech_sensory",
            "Nhóm Bộ thủ Miệng – Ngôn ngữ – Giác quan: Khẩu `口`, Ngôn `讠(言)`, Mục `目`, Nhĩ `耳`, Kiến `见`",
            "Ba chức năng của bộ `口` (ăn uống `吃, 喝, 尝`, phát âm `叫, 唱, 问`, trợ từ `吗, 呢, 吧, 呀`), bộ Ngôn giản thể `讠` (`说, 话, 读, 课, 谁, 认, 识, 请, 谢, 谈`), mắt `目` (`眼, 睛, 睡`) vs chữ Nhật `日` (1 gạch ngang vs 2 gạch ngang)",
            "Đoạn hội thoại lớp học và nhà hàng sử dụng 28 chữ thuộc bộ `口` và `讠`, kèm bảng phân biệt những chữ dễ nhầm nét `目/日/田/口`",
            ["bo_khau_va_bo_ngon", "bo_muc_bo_nhi_bo_kien", "phan_biet_net_mu_ri", "tu_vung_ngon_ngu_giac_quan"],
            2,
        ),
        (
            "zh1_d25_radicals_heart_mind_body",
            "Nhóm Bộ thủ Tâm lý – Tư duy – Cơ thể: Tâm đứng `忄`, Tâm nằm `心`, Nguyệt (Nhục) `月(肉)`, Đầu `页`",
            "Sắc thái cảm xúc của `忄/心` (`忙, 快, 慢, 怕, 懂, 忘, 想, 念, 急, 感, 情`), bí mật bộ `月` bên trái thực chất là bộ Nhục `肉` chỉ bộ phận cơ thể (`脑, 脸, 腿, 脚, 胖, 肚, 背`), và bộ Hiệt `页` chỉ đầu mặt (`顶, 题, 颜, 领, 须`)",
            "Sơ đồ giải phẫu cơ thể & trạng thái cảm xúc bằng 30 Hán tự chiết tự từ `心/忄, 月(肉), 页` kèm nhật ký cảm xúc 10 câu",
            ["bo_tam_dung_tam_nam", "bi_mat_bo_nguyet_nhuc", "bo_hiet_dau_mat", "tu_vung_cam_xuc_co_the"],
            2,
        ),
        (
            "zh1_d26_radicals_sickness_clothing_roof",
            "Nhóm Bộ thủ Bệnh tật – Trang phục – Không gian: Nạch `疒`, Y `衤` vs Thị `礻`, Quảng `广` vs Hộ `户`",
            "Khắc phục lỗi kinh điển nhầm 2 chấm và 1 chấm giữa bộ Y `衤` (áo quần: `衬衫, 裤, 裙, 被, 袜` — 2 chấm phụ) và bộ Thị `礻` (tín ngưỡng/lễ phúc: `祝, 福, 神, 礼, 社` — 1 chấm phụ); bộ Nạch `疒` (`病, 疼, 痛, 瘦, 疗`) và `广` (`店, 床, 座, 库`) vs `户` (`房, 扇, 所`)",
            "Bảng cảnh báo chữ Hán sinh đôi dễ viết nhầm nét chấm (`衤 vs 礻`, `冫 vs 氵`, `厂 vs 广`) + hội thoại đi mua quần áo và khám sức khỏe",
            ["phan_biet_bo_y_bo_thi", "bo_nach_benh_tat", "phan_biet_quang_ho_han", "tranh_nham_net_cham_han_tu"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U2_3_DAYS = unit_from_rows(
    "zh1_u06_radicals_nature_trad_simp",
    "Bộ Thủ Tự Nhiên – Kinh Tế – Công Cụ & Quy Luật Chuyển Đổi Giản Thể – Phồn Thể (`简繁转换`)",
    "Hoàn chỉnh hệ thống bộ thủ thiên nhiên/vật chất và đọc nhận diện được chữ Phồn thể cốt lõi tại Đài Loan – Hồng Kông.",
    [
        (
            "zh1_d27_radicals_water_ice_fire_weather",
            "Nhóm Bộ thủ Nước – Băng – Lửa – Thời tiết: Chấm thủy `氵`, Băng `冫`, Hỏa `火/灬`, Vũ `雨`, Nhật `日`",
            "Đối chiếu 3 chấm thủy `氵` (chất lỏng: `河, 海, 洗, 汽, 汤, 渴, 满`) với 2 chấm băng `冫` (lạnh giá: `冰, 冷, 凉, 冻, 准, 次`), 4 chấm hỏa `灬` dưới đáy chữ nấu nướng (`热, 煮, 煎, 熟, 点, 照`) và bộ Vũ `雨` (`雪, 零, 雷, 雾, 需`)",
            "Bản tin dự báo thời tiết 4 mùa và thực đơn chế biến món ăn Trung Hoa phân tích theo bộ `氵, 冫, 火/灬, 雨, 日`",
            ["bo_cham_thuy_va_bang", "bon_cham_hoa_nau_nuong", "bo_vu_thoi_tiet", "chiet_tu_thien_nhien"],
            2,
        ),
        (
            "zh1_d28_radicals_plants_earth_bamboo",
            "Nhóm Bộ thủ Thực vật – Đất đá – Tre trúc: Thảo đầu `艹`, Mộc `木`, Hòa `禾`, Thổ `土`, Trúc `⺮`, Thạch `石`",
            "Cỏ hoa trà thuốc mang bộ `艹` (`草, 花, 茶, 药, 菜, 蓝`), cây gỗ nội thất mang bộ `木` (`树, 林, 桌, 椅, 桥, 楼`), lúa mùa vụ mang bộ `禾` (`秋, 种, 租, 税, 程`), tre sách vở `⺮` (`笔, 笑, 答, 第, 箱, 算`), đất thành trì `土` (`地, 城, 场, 块`) và đá `石` (`破, 碗, 硬, 研`)",
            "Sơ đồ phân loại 36 chữ vật liệu tự nhiên – đồ gia dụng – nông nghiệp kèm bài luyện ghép từ đôi tạo từ vựng mới",
            ["bo_thao_dau_bo_moc", "bo_hoa_lua_bo_truc", "bo_tho_va_bo_thach", "ghep_tu_doi_han_ngu"],
            2,
        ),
        (
            "zh1_d29_radicals_metal_money_food_silk",
            "Nhóm Bộ thủ Kinh tế – Kim loại – Ẩm thực – Dệt may: Kim `钅(金)`, Bối `贝`, Thực `饣(食)`, Mịch `纟(糸)`",
            "Kim loại/tiền xu `钅` (`钱, 银, 铁, 钟, 错, 镜, 钥匙`), vỏ sò tiền tệ thương mại `贝` (`买, 卖, 贵, 便宜, 货, 贷, 赚, 赔, 账`), thức ăn `饣` (`饭, 饿, 饱, 馆, 饼, 饺`) và sợi tơ kết nối `纟` (`红, 绿, 纸, 线, 练, 经, 结, 给, 统, 续`)",
            "Bảng từ vựng giao dịch mua bán – ăn uống – màu sắc phân rã từ 4 bộ `钅, 贝, 饣, 纟` kèm 12 câu giao tiếp chợ và siêu thị",
            ["bo_kim_va_bo_boi_tien_te", "bo_thuc_am_thuc", "bo_mich_soi_to_ket_noi", "chiet_tu_thuong_mai_co_ban"],
            2,
        ),
        (
            "zh1_d30_radicals_animals_tools_weapons",
            "Nhóm Bộ thủ Động vật & Công cụ: Khuyển `犭`, Mã `马`, Ngưu `牜`, Điểu `鸟`, Đao đứng `刂`, Xa `车`, Lực `力`",
            "Nhận diện bộ Khuyển `犭` (`狗, 猫, 猪, 猴, 猜, 独`), bộ Mã `马` (`骑, 驶, 骄, 验`), Đao đứng `刂(刀)` sắc bén (`切, 刻, 到, 别, 利, 刷, 判, 剩`), bộ Xa `车` (`辆, 轻, 较, 转, 输`) và bộ Lực `力` (`办, 动, 助, 努, 劳`)",
            "Bộ câu đố chiết tự 28 Hán tự phương tiện – công cụ – động vật giúp ghi nhớ chính xác vị trí bộ thủ trái/phải",
            ["bo_khuyen_bo_ma_bo_dieu", "bo_dao_dung_li_dao", "bo_xa_va_bo_luc", "ghi_nho_vi_tri_bo_thu"],
            2,
        ),
        (
            "zh1_d31_simplified_vs_traditional_rules",
            "Quy luật đối chiếu Chữ Giản thể (`简体`) và Phồn thể (`繁體`) cốt lõi kèm bẫy chữ '1 Giản ứng nhiều Phồn'",
            "6 nguyên tắc giản hóa năm 1956 (`言->讠, 金->钅, 食->饣, 門->门, 車->车, 馬->马`, lược bớt ruột `愛->爱, 聽->听, 學->学, 國->国`); cảnh báo các chữ gộp dễ lỗi khi chuyển sang Phồn thể Đài Loan (`发 -> 發 phát triển vs 髮 tóc`, `后 -> 後 sau vs 后 hoàng hậu`, `面 -> 面 mặt vs 麵 mì`)",
            "Bảng đối chiếu 50 cặp chữ Giản – Phồn tần suất cao nhất trên biển hiệu Đài Bắc/Hồng Kông và bài tập chuyển đổi văn bản không dính bẫy `發/髮`",
            ["doi_chieu_gian_the_phon_the", "quy_luat_gian_hoa_han_tu", "bay_chuyen_doi_fa_hou_mian", "doc_bien_hieu_dai_loan"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)["days"]
U2_3_DAYS.append(
    make_day(
        "zh1_d32_review_radicals_orthography",
        "Ôn tập tích lũy Chương 2: Tổng duyệt Bút thuận, Chiết tự Bộ thủ cốt lõi & Giản thể – Phồn thể",
        "Hệ thống hóa 7 quy tắc bút thuận, Lục thư (`象形, 指事, 会意, 形声`), 50 bộ thủ tần suất cao nhất và cặp chữ dễ nhầm `衤/礻, 氵/冫, 目/日, 發/髮`",
        "Bài sát hạch chiết tự nhanh 60 chữ Hán cốt lõi HSK 1–2 và viết tay đoạn văn 120 chữ chuẩn nét không lỗi chính tả",
        keywords=["on_tap_214_bo_thu", "kiem_tra_but_thuan", "sat_hach_chiet_tu_hsk2"],
        lesson_type="review",
        difficulty=2,
        archetype=ARCH,
    )
)
U2_3 = make_unit(
    "zh1_u06_radicals_nature_trad_simp",
    "Bộ Thủ Tự Nhiên – Kinh Tế – Công Cụ & Quy Luật Chuyển Đổi Giản Thể – Phồn Thể (`简繁转换`)",
    "Hoàn chỉnh hệ thống bộ thủ thiên nhiên/vật chất và đọc nhận diện được chữ Phồn thể cốt lõi tại Đài Loan – Hồng Kông.",
    U2_3_DAYS,
    difficulty="beginner",
)

# ─── CHAPTER 3: TRẬT TỰ CÂU TIẾNG TRUNG, LƯỢNG TỪ, THỜI GIAN & GIAO TIẾP HSK 1–2 (16 DAYS) ───
U3_1 = unit_from_rows(
    "zh1_u07_word_order_questions_adjectives",
    "Trật Tự Câu Vàng Ngược Tiếng Việt, Câu Vị Ngữ Tính Từ & Hệ Thống Câu Hỏi Chuẩn",
    "Xóa bỏ thói quen dịch từng chữ theo trật tự tiếng Việt sang tiếng Trung, làm chủ vị trí trạng ngữ thời gian – địa điểm.",
    [
        (
            "zh1_d33_golden_sentence_order_stpv",
            "Trật tự vàng: `Chủ ngữ + Thời gian + Địa điểm (在...) + Phương thức + Động từ + Tân ngữ`",
            "Quy tắc sắt: Trạng ngữ thời gian và nơi chốn (`在学校, 在家, 跟朋友, 坐地铁`) BẮT BUỘC đứng TRƯỚC động từ chính (`我明天八点在公司跟经理开会`, tuyệt đối không nói kiểu Việt 'Tôi họp ở công ty lúc 8 giờ ngày mai')",
            "Bài luyện tái cấu trúc 20 câu tiếng Việt dài sang đúng khung `S + Time + 在 Place + 跟 Who + 怎么 + V + O` không lệch vị trí",
            ["trat_tu_cau_tieng_trung", "trang_ngu_truoc_dong_tu", "cau_truc_zai_dia_diem", "sua_loi_dich_tung_chu"],
            2,
        ),
        (
            "zh1_d34_adjective_predicate_vs_shi",
            "Câu vị ngữ tính từ dùng `很/非常/太...了/真` và quy tắc CẤM lạm dụng `是` trước tính từ",
            "Tại sao `今天很冷` dùng `很` làm đệm ngữ pháp chứ không dùng `今天是冷`; khi nào cấu trúc nhấn mạnh `是 + Adj + 的` (`这件衣服是新的`) mới hợp lệ; phủ định bằng `不` (`不贵, 不太好`)",
            "Bảng đối chiếu 15 lỗi người Việt ghép nhầm `是 + Tính từ` kèm đoạn hội thoại nhận xét thời tiết, món ăn và giá cả",
            ["cau_vi_ngu_tinh_tu", "cam_dung_shi_truoc_adj", "pho_tu_muc_do_hen_tai", "cau_truc_shi_adj_de"],
            2,
        ),
        (
            "zh1_d35_question_types_wh_in_situ",
            "Ba kiểu đặt câu hỏi: Trợ từ `吗`, Chính–phản `V不V / Adj不Adj` và Đại từ nghi vấn giữ nguyên vị trí",
            "Quy tắc đại từ nghi vấn đặt đúng vào vị trí của câu trả lời (`谁, 什么, 哪/哪儿, 怎么, 怎么样, 为什么`), cấm ghép chồng `吗` vào câu đã có đại từ nghi vấn hoặc chính–phản (`你去不去？`, không nói `你去不去吗？`); câu hỏi nối tiếp bằng `呢` và chọn lựa `还是` (hỏi) vs `或者` (trần thuật)",
            "Kịch bản phỏng vấn làm quen 16 câu hỏi – đáp luân phiên đủ 4 mẫu nghi vấn và phân biệt chính xác `还是 vs 或者`",
            ["dai_tu_nghi_van_tieng_trung", "cau_hoi_chinh_phan_v_bu_v", "phan_biet_haishi_huozhe", "cam_dung_thua_tro_tu_ma"],
            2,
        ),
        (
            "zh1_d36_negation_bu_vs_mei_you",
            "Phân biệt rạch ròi hai phó từ phủ định `不 (bù)` và `没 / 没有 (méiyǒu)` theo ý chí và sự việc",
            "`不` phủ định thói quen hiện tại, ý chí tương lai và tính chất (`我不喝酒, 明天不去, 不高兴`); `没/没有` phủ định hành động chưa xảy ra trong quá khứ/hiện tại hoàn thành và sở hữu (`昨天没去, 我还没吃饭, 没有钱`; tuyệt đối không nói `没是` hay `昨天不去`)",
            "Bộ bài tập 25 tình huống thực tế lựa chọn `不 vs 没` và biến đổi câu khẳng định có `了` sang câu phủ định dùng `没` (bắt buộc bỏ `了`)",
            ["phan_biet_bu_va_mei", "phu_dinh_qua_khu_mei_bo_le", "phu_dinh_y_chi_thoi_quen", "sua_loi_dung_nham_bu_mei"],
            2,
        ),
        (
            "zh1_d37_modifier_head_de_noun_phrases",
            "Quy tắc Định ngữ đứng trước Trung tâm ngữ (`Định ngữ + 的 + Danh từ`) và khi nào lược bỏ `的`",
            "Cấu trúc ngược tiếng Việt `我妈妈做的菜 (món ăn mà mẹ tôi nấu)`, thứ tự sắp xếp nhiều định ngữ (`Sở hữu + Chỉ định + Số lượng + Tính chất + Danh từ`: `我朋友的那两件漂亮的新衣服`); quy tắc lược `的` với quan hệ ruột thịt/đơn vị (`我爸爸, 我们公司, 中国人`)",
            "Bài tập dịch xuôi – ngược 20 cụm danh từ phức hợp có mệnh đề quan hệ làm định ngữ trong tiếng Trung",
            ["dinh_ngu_trung_tam_ngu_de", "trat_tu_da_dinh_ngu", "luoc_bo_de_quan_he_than_thuoc", "menh_de_quan_he_tieng_trung"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U3_2 = unit_from_rows(
    "zh1_u08_numbers_time_classifiers",
    "Hệ Đếm Vạn – Ức (`万/亿`), Điểm Thời Gian vs Khoảng Thời Gian & 25 Lượng Từ Cốt Lõi",
    "Chuyển đổi tiền tệ/số liệu chính xác không lệch hàng chục nghìn và dùng đúng lượng từ đi kèm danh từ.",
    [
        (
            "zh1_d38_large_numbers_wan_yi_liang_er",
            "Hệ đếm 4 chữ số `万 (vạn = 10.000) – 亿 (ức = 100 triệu)`, quy tắc đọc số `零` và phân biệt `二 vs 两`",
            "Cách ngắt phẩy mỗi 4 chữ số (`100.000 = 十万`, `1.000.000 = 一百万`, `25.000.000 = 两千五百万`), đọc số điện thoại `1 -> yāo`; khi nào bắt buộc dùng `两` (trước lượng từ `两个人`, trước `千/万/亿`) và khi nào bắt buộc dùng `二` (`十二, 第二, 二十, 零点二`)",
            "Bảng quy đổi tức thời VNĐ – Nhân dân tệ (`块/元 - 毛/角 - 分`) và bài thực hành đọc 20 con số doanh thu, dân số, giá nhà không ngập ngừng",
            ["he_dem_van_uc_wan_yi", "phan_biet_er_va_liang", "don_vi_tien_te_kuai_mao", "doc_so_dien_thoai_yao"],
            2,
        ),
        (
            "zh1_d39_dates_clock_and_time_order",
            "Nguyên tắc Từ lớn đến nhỏ cho Ngày tháng – Địa chỉ và Cách đọc Giờ giấc (`点, 刻, 半, 差`)",
            "Trật tự vĩ mô -> vi mô (`2026年11月30日星期一上午九点一刻` và địa chỉ `中国北京市海淀区...`); phân biệt thời điểm `点钟 (8点)` với số giờ `个小时 (8个小时)` và cấu trúc `差五分十点 (10 giờ kém 5)`",
            "Lịch trình công tác 3 ngày và danh thiếp địa chỉ viết chuẩn quy ước bưu chính Trung Quốc kèm đoạn hội thoại đặt lịch hẹn",
            ["trat_tu_thoi_gian_dia_chi", "cach_noi_gio_dian_ke_cha", "phan_biet_dian_va_xiaoshi", "lich_trinh_cong_tac_han_ngu"],
            2,
        ),
        (
            "zh1_d40_time_point_vs_duration_placement",
            "Vị trí đối lập giữa Điểm thời gian (`时间点` trước V) và Thời lượng (`时间段` sau V)",
            "Đối chiếu `我早上七点起床` (điểm thời gian đứng trước V) với `我睡了八个小时` / `我学汉语学了两年了` (khoảng thời gian đứng sau V hoặc lặp lại V khi có tân ngữ); cách diễn đạt khoảng thời gian sau phủ định `三天没下雨了`",
            "Bài tập sửa 18 câu đặt sai vị trí thời lượng kiểu Việt và viết bản báo cáo thói quen sinh hoạt – học tập hàng tuần",
            ["thoi_diem_vs_thoi_luong", "lap_lai_dong_tu_voi_thoi_luong", "cau_truc_hoc_bao_lau_roi", "sua_loi_vi_tri_thoi_gian"],
            2,
        ),
        (
            "zh1_d41_classifiers_shape_objects",
            "Hệ thống Lượng từ Phần 1: Hình dáng & Vật dụng (`个, 位, 本, 张, 件, 条, 把, 支, 块, 杯`)",
            "Logic tri nhận đằng sau lượng từ: vật phẳng trải rộng `张` (`纸, 桌子, 床, 票, 照片`), vật thon dài uốn lượn `条` (`鱼, 河, 路, 裤子, 新闻`), vật có tay cầm `把` (`椅子, 雨伞, 刀`), quần áo thân trên & sự việc `件` (`衣服, 事`), người kính trọng `位`",
            "Sơ đồ phân nhóm theo hình học cho 15 lượng từ đồ vật + bài thực hành kiểm kê giỏ hàng siêu thị không lạm dụng chữ `个`",
            ["luong_tu_hinh_dang_zhang_tiao", "luong_tu_ba_jian_ben_wei", "logic_tri_nhan_luong_tu", "tranh_lam_dung_luong_tu_ge"],
            2,
        ),
        (
            "zh1_d42_classifiers_vehicles_pairs_verbal",
            "Hệ thống Lượng từ Phần 2: Máy móc – Cặp bộ (`辆, 台, 架, 双, 套, 家, 所`) & Động lượng từ (`次, 遍, 趟, 下`)",
            "Xe có bánh `辆`, máy móc điện tử `台` (`电脑, 空调`), máy bay `架`, đôi tách rời `双` (`鞋, 筷子`), bộ đồng bộ `套` (`房子, 西装`); phân biệt động lượng từ `次` (số lần chung), `遍` (từ đầu đến cuối trọn vẹn: `看了一遍书`), `趟` (chuyến đi về: `去一趟北京`), `一下` (làm thử/nhanh nhẹ nhàng)",
            "Hội thoại mua sắm thiết bị điện tử – đặt vé và bài tập phân biệt tinh tế `看一次 vs 看一遍 vs 去一趟`",
            ["luong_tu_may_moc_liang_tai", "phan_biet_shuang_va_tao", "dong_luong_tu_ci_bian_tang", "cach_dung_dong_tu_yixia"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U3_3_DAYS = unit_from_rows(
    "zh1_u09_modals_separable_existential",
    "Động Từ Năng Nguyện, Động Từ Ly Hợp (`离合词`), Câu Tồn Hiện & Giao Tiếp Thực Địa HSK 2",
    "Phân biệt sắc thái năng lực/cho phép, tránh lỗi kinh điển nhét tân ngữ sau động từ ly hợp và giao tiếp linh hoạt ngoài đời.",
    [
        (
            "zh1_d43_modal_verbs_hui_neng_keyi",
            "Tam giác Động từ năng nguyện chỉ khả năng: `会 (huì) — 能 (néng) — 可以 (kěyǐ)`",
            "`会` = kỹ năng qua học tập (`会说汉语, 会开车`) + dự đoán tương lai (`明天会下雨`); `能` = năng lực thực tế/điều kiện cho phép (`一分钟能打八十个字, 今天太忙不能去`); `可以` = xin phép/đề xuất (`这儿可以抽烟吗？` trả lời phủ định bắt buộc dùng `不能/不可以`, KHÔNG dùng `不keyi` suông thiếu lịch sự)",
            "Ma trận tình huống phân biệt `会/能/可以` qua 20 câu giao tiếp công sở – đời thường kèm cách từ chối khéo léo",
            ["dong_tu_nang_nguyen_hui_neng_keyi", "phan_biet_ky_nang_va_cho_phep", "du_doan_tuong_lai_hui", "cach_tu_choi_bu_neng"],
            2,
        ),
        (
            "zh1_d44_modal_verbs_xiang_yao_yinggai_dei",
            "Nhóm Động từ ý muốn & nghĩa vụ: `想 vs 要`, `应该 vs 得 (děi)` và phủ định `不用 / 不必 / 别`",
            "Độ mềm mỏng của `我想喝咖啡` so với ý chí quyết đoán `我要去留学`; lưu ý phủ định của `想` và `要` khi chỉ mong muốn đều dùng `不想` (vì `不要` mang nghĩa cấm đoán 'Đừng!'); chữ đa âm `得 děi` (phải làm) phủ định bằng `不用/不必` chứ không phải `不得`",
            "Kịch bản hội thoại bàn bạc kế hoạch cuối tuần và quy định nội quy lớp học sử dụng chuẩn `想, 要, 得 děi, 不用, 别`",
            ["phan_biet_xiang_va_yao", "chu_da_am_dei_phai_lam", "phu_dinh_buyong_va_bie", "sac_thai_lich_su_mong_muon"],
            2,
        ),
        (
            "zh1_d45_separable_verbs_liheci",
            "Động từ ly hợp (`离合词`: `见面, 帮忙, 结婚, 洗澡, 睡觉, 聊天, 请假`) — Khắc phục lỗi ghép tân ngữ trực tiếp",
            "Bản chất `V + O` nội tại của động từ ly hợp: TUYỆT ĐỐI CẤM nói `见面朋友, 帮忙我, 结婚她`; cách tách đúng để nhét trợ từ/thời lượng/đại từ vào giữa (`跟朋友见面 / 见了一次面, 帮我的忙, 请三天假, 聊会儿天`)",
            "Bảng phẫu thuật 20 động từ ly hợp người Việt sai 90% kèm bài luyện biến đổi sang dạng có thời lượng và lặp lại `AAB` (`见见面, 聊聊天`)",
            ["dong_tu_ly_hop_liheci", "cam_dat_tan_ngu_sau_jianmian", "tach_ly_hop_bang_wo_de_mang", "lap_lai_dong_tu_aab"],
            2,
        ),
        (
            "zh1_d46_existential_sentences_you_zai_shi",
            "Câu tồn hiện & định vị không gian: Phân biệt `A 在 B`, `B 有 A` và `B 是 A` kèm phương vị từ",
            "Hệ thống phương vị từ (`上/下/里/外/前/后/左/右/旁边/中间/对面`); sự khác biệt cốt tử giữa `桌子上有一本书` (có 1 cuốn sách chưa xác định), `书在桌子上` (cuốn sách xác định ở đâu) và `学校对面是银行` (đối diện trường là duy nhất ngân hàng đó)",
            "Sơ đồ mặt bằng căn hộ và khu phố bằng tiếng Trung kèm bài thuyết minh chỉ đường chi tiết từ ga tàu điện ngầm về nhà",
            ["phuong_vi_tu_tieng_trung", "phan_biet_zai_you_shi", "cau_ton_hien_khong_gian", "mo_ta_vi_tri_chi_duong"],
            2,
        ),
        (
            "zh1_d47_daily_scenarios_shopping_transit_clinic",
            "Giao tiếp thực địa HSK 2: Mặc cả mua sắm, Đi tàu điện ngầm – Taxi & Mô tả triệu chứng tại phòng khám",
            "Mẫu câu mặc cả tinh tế (`能便宜一点儿吗？打八折`), chuyển tuyến tàu điện (`换乘二号线, 坐三站就到了`) và mô tả triệu chứng sức khỏe (`发烧, 咳嗽, 嗓子疼, 过敏, 一天吃三次药`)",
            "Bộ 3 kịch bản đóng vai thực địa (Siêu thị – Ga tàu điện – Phòng khám bệnh viện) kèm bảng từ vựng khẩn cấp khi đi Trung Quốc",
            ["giao_tiep_mac_ca_da_zhe", "di_tau_dien_ngam_huancheng", "kham_benh_trieu_chung_hsk2", "hoi_thoai_thuc_dia_hsk2"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)["days"]
U3_3_DAYS.append(
    make_day(
        "zh1_d48_review_grammar_hsk1_2",
        "Ôn tập tích lũy Chương 3: Tổng duyệt Trật tự câu, Hệ đếm `万/亿`, Lượng từ & Động từ ly hợp HSK 1–2",
        "Rà soát toàn bộ khung câu cơ bản, phân biệt `不/没`, `二/两`, `会/能/可以`, vị trí thời lượng, 25 lượng từ và quy tắc tách động từ ly hợp",
        "Đề kiểm tra tổng hợp sửa lỗi sai ngữ pháp 30 câu thực tế + viết đoạn văn 180 chữ kể lại một ngày làm việc và mua sắm",
        keywords=["on_tap_ngu_phap_hsk2", "sua_loi_ly_hop_trat_tu_cau", "kiem_tra_tong_hop_chuong_3"],
        lesson_type="review",
        difficulty=2,
        archetype=ARCH,
    )
)
U3_3 = make_unit(
    "zh1_u09_modals_separable_existential",
    "Động Từ Năng Nguyện, Động Từ Ly Hợp (`离合词`), Câu Tồn Hiện & Giao Tiếp Thực Địa HSK 2",
    "Phân biệt sắc thái năng lực/cho phép, tránh lỗi kinh điển nhét tân ngữ sau động từ ly hợp và giao tiếp linh hoạt ngoài đời.",
    U3_3_DAYS,
    difficulty="beginner",
)

# ─── CHAPTER 4: HỆ THỐNG 5 BỔ NGỮ, TRỢ TỪ `的/地/得` & TRỢ TỪ ĐỘNG THÁI `了/着/过` (18 DAYS) ───
U4_1 = unit_from_rows(
    "zh1_u10_three_de_result_degree_complements",
    "Ba Trợ Từ Kết Cấu `的 – 地 – 得`, Bổ Ngữ Kết Quả (`结果补语`) & Bổ Ngữ Mức Độ (`程度补语`)",
    "Nắm chắc xương sống ngữ pháp tiếng Trung: dùng bổ ngữ đứng sau động từ để diễn tả kết quả và trạng thái hoàn thành.",
    [
        (
            "zh1_d49_structural_particles_three_de",
            "Phân định rạch ròi 3 chữ `de` đồng âm: Định ngữ `白勺的`, Trạng ngữ `土也地` & Bổ ngữ `双人得`",
            "Công thức nhận diện tức thì: `Adj/Cụm + 的 + Noun` (`认真的学生`), `Adj + 地 + Verb` mô tả cách thức thực hiện (`认真地学习`), `Verb + 得 + Adj` đánh giá kết quả/mức độ hành động (`学得很好`)",
            "Bài tập điền và giải thích cấu trúc 30 câu chứa cả 3 chữ `的/地/得` trong cùng một đoạn văn mô tả công việc",
            ["ba_tro_tu_ket_cau_de", "dinh_ngu_trang_ngu_bo_ngu", "phan_biet_de_di_de", "khung_cu_phap_hsk3"],
            2,
        ),
        (
            "zh1_d50_result_complements_wan_hao_dong_jian",
            "Bổ ngữ kết quả Phần 1: `V + 完 / 好 / 懂 / 见 / 对 / 错 / 清楚 / 干净`",
            "Sự khác nhau giữa `做完了` (xong về lượng) và `做好了` (xong hoàn chỉnh sẵn sàng); `看 vs 看见`, `听 vs 听懂`, `洗干净, 记清楚, 写错`; vị trí tân ngữ đứng sau toàn cụm bổ ngữ (`听懂老师的话了`) và phủ định dùng `没`",
            "Bộ 20 cặp câu đối chiếu 'hành động' vs 'kết quả đạt được' kèm hội thoại bàn giao công việc văn phòng",
            ["bo_ngu_ket_qua_phan_1", "phan_biet_zuowan_zuohao", "tingdong_kanjian_xiganjing", "phu_dinh_bo_ngu_ket_qua"],
            2,
        ),
        (
            "zh1_d51_result_complements_dao_zai_gei_cheng",
            "Bổ ngữ kết quả Phần 2: `V + 到 / 在 / 给 / 成 / 住 / 着 (zháo)` với sự dịch chuyển vị trí & biến đổi",
            "`找到, 买到, 学到第五课`; giới từ hóa bổ ngữ `放在桌子上, 住在上海, 写在黑板上` (khác hẳn `在桌子上写`); biến đổi trạng thái `翻译成越南语, 换成人民币` và ghi nhớ chắc `记住`, ngủ được `睡着 (shuìzháo)`",
            "Bài thực hành dịch 18 câu hướng dẫn thao tác (đặt đồ, chuyển khoản, dịch tài liệu) dùng chuẩn `V+在 / V+成 / V+给`",
            ["bo_ngu_ket_qua_dao_zai_cheng", "phan_biet_zai_truoc_sau_dong_tu", "chu_da_am_shuizhao", "dich_chuyen_vi_tri_tan_ngu"],
            2,
        ),
        (
            "zh1_d52_degree_complements_with_objects",
            "Bổ ngữ mức độ (`程度补语`): Quy tắc lặp lại động từ khi có tân ngữ (`他说汉语说得很流利`)",
            "Khung khẳng định `V + O + V + 得 + 很 + Adj` (hoặc đưa tân ngữ lên trước `他汉语说得很流利`), phủ định đặt `不` SAU chữ `得` (`他起得不早`, khác hẳn phủ định bổ ngữ khả năng!), và câu nghi vấn `他跑得快不快？`",
            "Bản đánh giá kỹ năng thực tế của 5 nhân vật (nấu ăn, lái xe, gõ máy, nói tiếng Trung) áp dụng linh hoạt cả 2 cách xử lý tân ngữ",
            ["bo_ngu_muc_do_chengdu", "lap_lai_dong_tu_khi_co_tan_ngu", "vi_tri_phu_dinh_sau_de", "danh_gia_nang_luc_hanh_dong"],
            2,
        ),
        (
            "zh1_d53_extreme_degree_complements",
            "Bổ ngữ mức độ cực đại không dùng `得`: `Adj + 极了 / 死了 / 坏了 / 得很 / 多了`",
            "Cách biểu đạt cảm thán tự nhiên của người bản xứ: `好吃极了, 累死了, 忙坏了, 高兴得很, 今天凉快多了, 好得不得了` và sắc thái khẩu ngữ từng đuôi tránh lạm dụng `死了` cho nghĩa tích cực trang trọng",
            "Đoạn vlog trải nghiệm ẩm thực và du lịch viết bằng tiếng Trung tự nhiên nhúng 12 cấu trúc bổ ngữ mức độ cực đại",
            ["bo_ngu_muc_do_cuc_dai", "cau_truc_jile_sile_duole", "hao_de_budeliao", "cam_than_tu_nhien_ban_xu"],
            2,
        ),
        (
            "zh1_d54_quantity_comparison_complements",
            "Bổ ngữ số lượng (`数量补语`) chỉ chênh lệch và số lần sau tính từ – động từ",
            "Đặt con số chênh lệch cụ thể sau tính từ so sánh (`大三岁, 贵五十块钱, 早到十分钟, 高一点儿 vs 高得多`); tuyệt đối cấm dùng `很/非常` trước tính từ trong câu so sánh hơn (`比他高很多`, KHÔNG nói `比他很高`)",
            "Bảng phân tích so sánh thông số và giá bán 3 mẫu điện thoại/căn hộ kèm đoạn tư vấn khách hàng chuẩn xác",
            ["bo_ngu_so_luong_chenh_lech", "cam_dung_hen_trong_so_sanh", "phan_biet_yidianr_deduo", "so_sanh_thong_so_gia_ca"],
            2,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U4_2 = unit_from_rows(
    "zh1_u11_directional_potential_complements",
    "Bổ Ngữ Xu Hướng Đơn – Kép (Nghĩa Đen & Nghĩa Bóng) và Bổ Ngữ Khả Năng (`可能补语`)",
    "Làm chủ vị trí tân ngữ địa điểm trong bổ ngữ xu hướng và nắm trọn các nghĩa bóng trừu tượng cực kỳ phổ biến.",
    [
        (
            "zh1_d55_simple_compound_directional_literal",
            "Bổ ngữ xu hướng đơn (`来/去`) và kép (`上来/下去/进来/出去/回来/过去/起来`) theo hướng người nói",
            "Lấy vị trí người nói làm tâm: tiến lại gần dùng `来`, rời xa dùng `去`; QUY TẮC VÀNG đặt tân ngữ chỉ nơi chốn VÀO GIỮA `上/进/回... + Địa điểm + 来/去` (`走进教室来, 回家去`, tuyệt đối không nói `进去教室`)",
            "Sơ đồ không gian 3D hướng di chuyển + 20 câu mô tả luồng di chuyển thực tế trong tòa nhà văn phòng và sân bay",
            ["bo_ngu_xu_huong_don_kep", "vi_tri_tan_ngu_dia_diem_giua", "tam_chieu_nguoi_noi_lai_qu", "sua_loi_jinqu_jiaoshi"],
            2,
        ),
        (
            "zh1_d56_directional_figurative_qilai_xiaqu",
            "Nghĩa bóng của Bổ ngữ xu hướng Phần 1: `V/Adj + 起来` (bắt đầu/nhớ ra/nhìn có vẻ) & `V + 下去` (tiếp tục)",
            "Mở rộng trừu tượng: `天气热起来了` (bắt đầu nóng lên), `笑起来`, `想起来了` (chợt nhớ ra tên/việc cũ), `看起来/听起来` (trông/nghe có vẻ); đối chiếu `开始/起来` (bắt đầu) với `坚持学下去 / 说下去` (tiếp tục duy trì hành động đang làm)",
            "Đoạn truyện ngắn 200 chữ và hội thoại phỏng vấn sử dụng nhuần nhuyễn nghĩa bóng của `起来` và `下去`",
            ["nghia_bong_bo_ngu_qilai", "nghia_bong_tiep_tuc_xiaqu", "xiangqilai_kanqilai", "xu_huong_truu_tuong_hsk3"],
            2,
        ),
        (
            "zh1_d57_directional_figurative_chulai_guolai_shang",
            "Nghĩa bóng của Bổ ngữ xu hướng Phần 2: `V + 出来` (nhận ra/tạo ra), `过来` (tỉnh lại/xoay xở kịp) & `上`",
            "`听出来是你的声音` (nghe mà nhận ra), `想出一个办法` (nghĩ ra cách), `画出来`; `忙不过来` (bận không xuể), `醒过来`; `爱上, 考上大学, 关上门` (đạt tới đích hoặc khép dính vào nhau)",
            "Bộ tình huống giao tiếp xử lý khối lượng việc quá tải (`忙不过来`) và nhận diện thông tin dùng `看出来/听出来/考上`",
            ["nghia_bong_chulai_nhan_ra", "mang_bu_guolai_ban_khong_xue", "bo_ngu_shang_dat_muc_tieu", "phan_xa_xu_huong_nang_cao"],
            2,
        ),
        (
            "zh1_d58_potential_complements_core",
            "Bổ ngữ khả năng (`可能补语`): Cấu trúc `V + 得 + Bổ ngữ` vs `V + 不 + Bổ ngữ` khác gì `能 + V`?",
            "Biến đổi từ bổ ngữ kết quả/xu hướng sang khả năng đạt được do điều kiện khách quan: `看得懂/看不懂, 买得到/买不到, 吃得完/吃不完, 上得去/上不去`; tại sao dạng phủ định `看不清楚` dùng nhiều gấp 5 lần dạng khẳng định và khác với `不能看` (cấm xem)",
            "Bảng đối chiếu 18 cặp `Bổ ngữ khả năng vs 能/不能` kèm hội thoại đặt vé mùa cao điểm và kiểm tra tầm nhìn/âm thanh phòng họp",
            ["bo_ngu_kha_nang_keneng", "kanbudong_maibudao", "phan_biet_khong_the_va_cam_doan", "phu_dinh_bo_ngu_kha_nang"],
            2,
        ),
        (
            "zh1_d59_idiomatic_potential_complements",
            "Các Bổ ngữ khả năng cố định tần suất cao: `来得及/来不及, 受得了/受不了, 买得起/买不起, 记不住`",
            "Nhóm quán dụng bổ ngữ khả năng cực đắt giá trong đời sống: kịp giờ `来得及/来不及`, chịu đựng nổi `受得了/受不了`, đủ khả năng tài chính `买得起/吃得起 vs 买不起`, coi trọng `看不起`, chứa đủ chỗ `坐得下/放不下`, nói chuyện hợp gu `谈得来`",
            "Kịch bản thảo luận ngân sách thuê nhà, kịp chuyến tàu và hòa nhập đồng nghiệp sử dụng trọn 10 cụm bổ ngữ khả năng cố định",
            ["laideji_laibuji_kip_gio", "shoubulyiao_maibuqi", "zuodexia_tandelai", "bo_ngu_kha_nang_co_dinh"],
            3,
        ),
        (
            "zh1_d60_complement_error_debugging",
            "Bắt bệnh & Gỡ lỗi Hệ thống Bổ ngữ: Vị trí tân ngữ, nhầm `不/没` và chồng chéo `了`",
            "Sửa 5 lỗi kinh điển: nhét tân ngữ sai chỗ (`我听不懂他说的话`, cấm nói `我听他不懂`), dùng nhầm `没` cho bổ ngữ khả năng (`没看懂` đã thử mà không hiểu vs `看不懂` nhìn chung không thể hiểu), và quên lặp động từ ở bổ ngữ mức độ",
            "Phiếu chẩn đoán và sửa chi tiết 25 câu lỗi bổ ngữ thực tế rút từ bài viết của học viên Việt Nam",
            ["go_loi_he_thong_bo_ngu", "phan_biet_meikandong_kanbudong", "vi_tri_tan_ngu_bo_ngu", "sua_loi_ngu_phap_hsk3"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U4_3_DAYS = unit_from_rows(
    "zh1_u12_aspect_le_zhe_guo_comparison",
    "Bộ Ba Trợ Từ Động Thái `了 – 着 – 过`, Cấu Trúc Nhấn Mạnh `是...的` & So Sánh Đa Dạng",
    "Phân biệt bản chất động thái hoàn thành – tiếp diễn tĩnh – trải nghiệm (không đồng nhất máy móc với thì tiếng Anh/Việt!).",
    [
        (
            "zh1_d61_aspect_le1_vs_modal_le2",
            "Giải mã chữ `了`: Phân biệt `了1` sau động từ (hoàn thành hành động) và `了2` cuối câu (thay đổi tình huống)",
            "`我买了三本书` (`了1` đòi hỏi tân ngữ có định lượng hoặc vế sau nối tiếp `我下了班就回家` — kể cả ở tương lai!); `下雨了 / 我不去了` (`了2` báo hiệu trạng thái mới xuất hiện); `他学了三年汉语了` (kép `了1...了2` = đã học và hiện VẪN ĐANG học tiếp)",
            "Sơ đồ trục động thái của `了1, 了2, 了1...了2` + bài tập phân tích 20 câu có và không được phép dùng `了` (trạng thái tâm lý, thói quen lặp lại)",
            ["phan_biet_le1_va_le2", "cau_truc_kep_le_van_tiep_dien", "khi_nao_cam_dung_tro_tu_le", "dong_thai_hoan_thanh_tieng_trung"],
            3,
        ),
        (
            "zh1_d62_aspect_zhe_continuous_state",
            "Trợ từ động thái `着 (zhe)` duy trì trạng thái tĩnh đối chiếu với `在 / 正在...呢` đang diễn ra",
            "`门开着呢, 墙上挂着一幅画, 他穿着一件白衬衫` (`着` nhấn trạng thái tĩnh kéo dài sau khi động tác xảy ra) vs `他正在穿衣服呢` (đang thực hiện động tác mặc); mẫu câu đi kèm phương thức `笑着说, 坐着看书, 走着去`",
            "Bài miêu tả chi tiết bối cảnh một bức ảnh phòng họp và trang phục nhân vật kết hợp chuẩn `正在...呢` và `V+着`",
            ["tro_tu_trang_thai_zhe", "phan_biet_zhe_va_zhengzai", "cau_truc_v1_zhe_v2", "mieu_ta_trang_thai_tinh"],
            3,
        ),
        (
            "zh1_d63_experiential_guo_vs_le",
            "Trợ từ trải nghiệm `过 (guo)`: Khác biệt cốt lõi giữa `我去过北京` và `我去了北京`",
            "`V + 过` nhấn mạnh từng có kinh nghiệm trong đời và hiện trạng thái đó đã kết thúc (`他来过这儿` = từng đến nhưng giờ không còn ở đây; `他来了` = đã đến và đang ở đây); phủ định `没 + V + 过` (`我没吃过北京烤鸭`) và nghi vấn `V + 过...没有？`",
            "Hội thoại phỏng vấn kinh nghiệm làm việc – du lịch sử dụng chuẩn xác `V+过`, `没V过` và phân biệt với kết quả `V+完`",
            ["tro_tu_trai_nghiem_guo", "phan_biet_quguo_va_qule", "phu_dinh_mei_v_guo", "phong_van_kinh_nghiem_hsk3"],
            3,
        ),
        (
            "zh1_d64_emphatic_shi_de_past_details",
            "Cấu trúc nhấn mạnh `是...的` truy hỏi Thời gian – Địa điểm – Phương thức – Tác nhân của việc ĐÃ xảy ra",
            "Khi sự việc đã biết là hoàn tất và muốn hỏi/nhấn mạnh CHI TIẾT (`你是怎么来的？我是坐高铁来的`), bắt buộc dùng `是...的` thay vì `了`; quy tắc đẩy tân ngữ danh từ ra sau `的` (`我是昨天买的票 = 我是昨天买票的`, nhưng đại từ `他` phải đứng trước `的`)",
            "Kịch bản hỏi thăm chuyến công tác vừa kết thúc (đi lúc nào, đi với ai, mua vé ở đâu) dùng đúng 100% vị trí tân ngữ trong `是...的`",
            ["cau_truc_nhan_manh_shi_de", "vi_tri_tan_ngu_truoc_sau_de", "phan_biet_shi_de_va_le", "hoi_chi_tiet_viec_da_qua"],
            3,
        ),
        (
            "zh1_d65_comparative_structures_bi_meiyou_yiyang",
            "Toàn cảnh Câu so sánh: `A 比 B + Adj + Mức độ`, `A 没有 B (那么) Adj`, `跟...一样` & `越来越`",
            "Hệ thống hóa 4 cấp so sánh: hơn (`A 比 B 大得多 / 更...`), kém (`A 没有 B 那么冷`, khác với `A 不比 B 冷` = ngang ngửa không hề kém!), ngang bằng (`A 跟 B 一样贵 / 差不多`) và biến đổi lũy tiến (`越来越好, 越学越有意思`)",
            "Bản báo cáo so sánh chi phí sinh hoạt và khí hậu giữa Hà Nội – Bắc Kinh – Thượng Hải vận dụng đủ 5 cấu trúc so sánh",
            ["he_thong_cau_so_sanh_bi", "phan_biet_meiyou_va_bubi", "so_sanh_ngang_bang_gen_yiyang", "cau_truc_yuelaiyue_yue_yue"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)["days"]
U4_3_DAYS.append(
    make_day(
        "zh1_d66_review_complements_aspect_hsk3",
        "Ôn tập tích lũy Chương 4: Tổng duyệt 5 Nhánh Bổ ngữ, `的/地/得`, `了/着/过`, `是...的` & So sánh",
        "Hệ thống hóa sơ đồ tổng thể 5 loại bổ ngữ, điều kiện dùng `了1/了2/着/过`, phân biệt `是...的` với `了` và bẫy câu so sánh `比/没有/不比`",
        "Bài kiểm tra tự luận chuyển đổi cấu trúc câu 35 mục + viết bài chia sẻ trải nghiệm đáng nhớ 250 chữ không lỗi trợ từ động thái",
        keywords=["on_tap_bo_ngu_tro_tu_hsk3", "so_do_5_nhanh_bo_ngu", "kiem_tra_le_zhe_guo"],
        lesson_type="review",
        difficulty=3,
        archetype=ARCH,
    )
)
U4_3 = make_unit(
    "zh1_u12_aspect_le_zhe_guo_comparison",
    "Bộ Ba Trợ Từ Động Thái `了 – 着 – 过`, Cấu Trúc Nhấn Mạnh `是...的` & So Sánh Đa Dạng",
    "Phân biệt bản chất động thái hoàn thành – tiếp diễn tĩnh – trải nghiệm (không đồng nhất máy móc với thì tiếng Anh/Việt!).",
    U4_3_DAYS,
    difficulty="intermediate",
)

# ─── CHAPTER 5: CÂU CHỮ `把`, CÂU BỊ ĐỘNG `被`, LIÊN CÂU & ĐỒ ÁN TỐT NGHIỆP HSK 3 (15 DAYS) ───
U5_1 = unit_from_rows(
    "zh1_u13_ba_bei_pivotal_constructions",
    "Câu Xử Lý Tân Ngữ Chữ Bả (`把字句`), Câu Bị Động Chữ Bị (`被字句`) & Câu Kiêm Ngữ",
    "Sử dụng tự nhiên hai cấu trúc đặc trưng bậc nhất của tiếng Trung mà người học nước ngoài thường né tránh hoặc đặt sai từ.",
    [
        (
            "zh1_d67_ba_sentence_core_rules",
            "Câu chữ Bả (`把字句`) Phần 1: Ba điều kiện bắt buộc và vị trí của Phủ định – Năng nguyện",
            "Bản chất `S + 把 + Tân ngữ xác định + Động từ tác động + Thành phần xử lý (了/着/Lặp V/Bổ ngữ)`: tại sao CẤM nói `我把书看` (thiếu thành phần sau V) hay `把一个朋友看见` (động từ tri giác không tác động xử lý); `没/不/别/想/要/已经` bắt buộc đặt TRƯỚC `把` (`别把手机忘在车上`)",
            "Bài luyện chuyển đổi 20 câu thường sang câu chữ `把` tự nhiên khi dọn dẹp phòng, gửi tài liệu và sắp xếp hành lý",
            ["cau_chu_ba_co_ban", "dieu_kien_tan_ngu_xac_dinh_ba", "vi_tri_phu_dinh_truoc_ba", "thanh_phan_xu_ly_sau_dong_tu"],
            3,
        ),
        (
            "zh1_d68_ba_sentence_mandatory_patterns",
            "Câu chữ Bả (`把字句`) Phần 2: Bốn mẫu câu BẮT BUỘC phải dùng `把` (`把 A + V + 在/到/给/成/作 + B`)",
            "Trường hợp không thể dùng câu SVO thường: đặt/gửi vật A tới vị trí/người B (`把护照放在包里, 把报告发给经理, 把车开到门口, 把美元换成人民币, 把他当作亲人`)",
            "Quy trình hướng dẫn 15 bước thao tác văn phòng & ngân hàng viết hoàn toàn bằng mẫu bắt buộc `把...V+在/到/给/成`",
            ["mau_bat_buoc_cau_chu_ba", "ba_v_zai_dao_gei_cheng", "ba_dangzuo_chuyen_doi", "thao_tac_van_phong_cau_ba"],
            3,
        ),
        (
            "zh1_d69_passive_bei_jiao_rang_gei",
            "Câu bị động chữ Bị (`被字句`) và các biến thể khẩu ngữ `叫 / 让 / 给` tránh lạm dụng bị động kiểu dịch máy",
            "Cấu trúc `Chủ ngữ chịu tác động + (没/别) + 被 + (Tác nhân) + V + Thành phần kết quả` (`我的自行车被小偷偷走了`); quy tắc `叫/让` bắt buộc phải nêu rõ tác nhân (`被雨淋湿 = 让雨淋湿`, không bỏ tác nhân sau `叫/让`); phân biệt câu bị động tự nhiên không cần chữ `被` (`饭做好了, 票卖完了`)",
            "Bài tập phân loại và dịch chuẩn 20 câu bị động tiếng Việt sang tiếng Trung (nhận biết câu nào dùng `被` và câu nào dùng câu chủ động ý bị động)",
            ["cau_bi_dong_chu_bei", "bien_the_khau_ngu_jiao_rang", "cau_y_bi_dong_khong_dung_bei", "tranh_dich_may_duoc_bi"],
            3,
        ),
        (
            "zh1_d70_pivotal_and_serial_verb_sentences",
            "Câu kiêm ngữ (`兼语句`: `请/让/叫/派/劝 + Ai + Làm gì`) và Câu liên động (`连动句`) chỉ mục đích – phương tiện",
            "Phân biệt sắc thái sai khiến – nhờ vả của `请 (mời lịch sự), 让 (để/bảo), 叫 (gọi/bảo khẩu ngữ), 派 (cử đi)` (`经理派我下周去深圳出差`); câu liên động thứ tự thời gian & phương tiện (`拿筷子吃饭, 骑车去上班, 开门进去`)",
            "Đoạn hội thoại phân công công việc trong nhóm và thư mời đối tác áp dụng chính xác câu kiêm ngữ & liên động",
            ["cau_kiem_ngu_jianyu", "phan_biet_qing_rang_jiao_pai", "cau_lien_dong_phuong_tien_muc_dich", "phan_cong_cong_viec_hsk3"],
            3,
        ),
        (
            "zh1_d71_reduplication_verbs_adjectives",
            "Hình thức lặp lại Động từ (`AA / A一A / ABAB`) và Tính từ (`AABB`) tạo sắc thái nhẹ nhàng – sinh động",
            "Lặp động từ đơn âm tiết `看看/看一看/看了看` và song âm tiết `休息休息, 讨论讨论` (TUYỆT ĐỐI không nói `休息一休息` hay `讨论了讨论`); lặp tính từ `高高兴兴, 干干净净, 清清楚楚, 舒舒服服` (không đi kèm phó từ `很` phía trước!)",
            "Đoạn hội thoại tư vấn khách hàng và miêu tả không gian sống ấm cúng sử dụng đúng quy tắc lặp động từ `ABAB` và tính từ `AABB`",
            ["lap_lai_dong_tu_aa_abab", "lap_lai_tinh_tu_aabb", "cam_dung_hen_truoc_aabb", "sac_thai_mem_mai_khau_ngu"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U5_2_DAYS = unit_from_rows(
    "zh1_u14_conjunctions_practical_life_hsk3",
    "Cấu Trúc Liên Kết Mệnh Đề Cốt Lõi & Giải Quyết Tình Huống Sinh Hoạt Thực Tế HSK 3",
    "Kết nối các câu đơn thành đoạn văn mượt mà và tự tin xử lý các thủ tục đời sống tại Trung Quốc.",
    [
        (
            "zh1_d72_clause_connectors_sequence_simultaneous",
            "Liên kết trình tự & đồng thời: `先...再/又/然后..., 一...就..., 一边...一边..., 又...又...`",
            "Phân biệt tinh tế `先洗手再吃饭` (chưa xảy ra) vs `先去了银行，又去了邮局` (đã xảy ra); phản xạ tức thì `一到家就给你打电话` và song hành hai động tác chủ ý `一边听音乐一边做饭` vs hai tính chất cùng tồn tại `又便宜又好吃`",
            "Bản hướng dẫn quy trình nấu một món ăn và lịch trình du lịch tự túc viết liền mạch bằng hệ thống liên từ trình tự",
            ["lien_tu_xian_zai_ranhou", "cau_truc_yi_jiu_tuc_thi", "phan_biet_yibian_va_you_you", "viet_doan_van_trinh_tu"],
            3,
        ),
        (
            "zh1_d73_clause_connectors_chuliao_zhiyao_budan",
            "Cấu trúc loại trừ – bổ sung `除了...以外，都/还/也` và điều kiện cơ bản `只要...就 / 只有...才`",
            "Hai nghĩa trái ngược hoàn toàn của `除了 A 以外`: đi với `都` là LOẠI TRỪ A (`除了小王以外，大家都来了` = Tiểu Vương không đến), đi với `还/也` là CỘNG THÊM A (`除了英语以外，他还会说汉语`); khởi động cặp điều kiện đủ `只要` vs điều kiện cần `只有`",
            "Bài khảo sát kỹ năng ngoại ngữ và kế hoạch chi tiêu cá nhân vận dụng chuẩn xác hai nhánh nghĩa của `除了...以外`",
            ["hai_nghia_chuliao_yiwai", "loai_tru_dou_bo_sung_hai", "khoi_dong_zhiyao_zhiyou", "mach_noi_cau_hsk3"],
            3,
        ),
        (
            "zh1_d74_interrogative_pronouns_indefinite_any",
            "Cách dùng mở rộng Đại từ nghi vấn mang nghĩa phiếm chỉ toàn bộ (`谁都..., 什么也..., 哪儿都...`)",
            "Biến đại từ nghi vấn thành từ khẳng định/phủ định tuyệt đối với `都/也` (`这个问题谁都知道, 我哪儿也不想去, 什么时候都可以`); cấu trúc đối xứng hô ứng `谁想去谁就去, 想吃什么就点什么`",
            "Bộ 18 câu hội thoại đời sống linh hoạt dùng đại từ nghi vấn phiếm chỉ & đối xứng thay cho lối diễn đạt dài dòng",
            ["dai_tu_nghi_van_phiem_chi", "shui_dou_shenme_ye", "cau_truc_doi_xung_nghi_van", "dien_dat_gon_tu_nhien"],
            3,
        ),
        (
            "zh1_d75_real_life_housing_hsr_parcel_bank",
            "Tình huống thực chiến HSK 3: Thuê căn hộ (`租房押一付三`), Đặt tàu cao tốc & Mở tài khoản – Nhận bưu kiện",
            "Từ vựng & hội thoại ký hợp đồng thuê nhà (`房东, 中介费, 押一付三 cọc 1 đóng 3, 水电物业费`), đổi vé tàu cao tốc (`高铁改签/退票, 检票口`) và lấy hàng tại tủ thông minh (`丰巢快递柜, 取件码`)",
            "Kịch bản đóng vai trọn vẹn đàm phán thuê phòng gần trường/công ty và xử lý đổi vé tàu trễ giờ tại nhà ga Trung Quốc",
            ["thue_nha_yayi_fusan", "tau_cao_toc_gaiqian_tuipiao", "nhan_buu_kien_qujianma", "sinh_hoat_thuc_te_trung_quoc"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)["days"]
U5_2_DAYS.append(
    make_day(
        "zh1_d76_review_full_hsk1_3_mastery",
        "Ôn tập tích lũy Chương 5: Tổng duyệt toàn khóa `把/被`, Liên câu & Sẵn sàng trước Đồ án HSK 3",
        "Tổng rà soát 600 từ vựng cốt lõi HSK 1–3, kiểm tra chéo câu chữ `把`, câu bị động `被`, câu kiêm ngữ, bổ ngữ xu hướng/khả năng và cấu trúc `除了...以外`",
        "Bài thi thử chẩn đoán toàn diện 40 câu ngữ pháp – sắp xếp từ thành câu chuẩn cấu trúc Đề đọc – viết HSK 3 Phần 1 & 2",
        keywords=["on_tap_toan_khoa_hsk3", "kiem_tra_sap_xep_cau_hsk3", "tong_duyet_600_tu_cot_loi"],
        lesson_type="review",
        difficulty=3,
        archetype=ARCH,
    )
)
U5_2 = make_unit(
    "zh1_u14_conjunctions_practical_life_hsk3",
    "Cấu Trúc Liên Kết Mệnh Đề Cốt Lõi & Giải Quyết Tình Huống Sinh Hoạt Thực Tế HSK 3",
    "Kết nối các câu đơn thành đoạn văn mượt mà và tự tin xử lý các thủ tục đời sống tại Trung Quốc.",
    U5_2_DAYS,
    difficulty="intermediate",
)

U5_3 = make_unit(
    "zh1_u15_capstone_hsk3_foundation",
    "Đồ Án Tốt Nghiệp Khóa 1: Hồ Sơ Năng Lực Ngữ Âm, Chiết Tự Hán Tự & Giao Tiếp HSK 3 Toàn Diện",
    "Tích hợp trọn vẹn ngữ âm Pinyin Bắc Kinh, chiết tự bộ thủ, toàn bộ ngữ pháp cốt lõi vào 5 sản phẩm kiểm chứng thực tế.",
    [
        make_day(
            "zh1_d77_cap1_phonetics_recording_portfolio",
            "Capstone Ngày 1: Hoàn thiện Bản thu âm Chuẩn hóa Pinyin, Biến điệu & Đọc diễn cảm 300 chữ không phiên âm",
            "Ứng dụng toàn bộ quy tắc phát âm `j/q/x - z/c/s - zh/ch/sh/r`, biến điệu Thanh 3, `一`, `不`, thanh nhẹ và `儿化` để đọc trôi chảy văn bản thuần chữ Hán",
            "Bản thu âm 3 phút tự giới thiệu và kể chuyện đời sống bằng chữ Hán không chú âm Pinyin + bảng tự chấm điểm 10 tiêu chí phát âm",
            keywords=["capstone_zh1_thu_am_pinyin", "doc_van_ban_khong_pinyin", "chuan_hoa_ngu_dieu_bac_kinh"],
            lesson_type="capstone",
            difficulty=3,
            archetype=ARCH,
        ),
        make_day(
            "zh1_d78_cap2_etymology_300_hanzi_handbook",
            "Capstone Ngày 2: Xây dựng Sổ tay Chiết tự 300 Hán tự trọng tâm theo Mạng lưới Bộ thủ & Gốc âm Hình thanh",
            "Tổng hợp 50 bộ thủ cốt lõi, phân nhóm 300 Hán tự dễ nhầm nét và kèm bảng đối chiếu 40 chữ Phồn thể hay gặp khi đi Đài Loan/Hồng Kông",
            "Sổ tay tra cứu chiết tự 300 Hán tự (kèm sơ đồ Mermaid mạng lưới họ chữ Hình thanh và mẹo phân biệt cặp chữ sinh đôi)",
            keywords=["capstone_zh1_so_tay_chiet_tu", "mang_luoi_300_han_tu", "doi_chieu_gian_phon_ ung_dung"],
            lesson_type="capstone",
            difficulty=3,
            archetype=ARCH,
        ),
        make_day(
            "zh1_d79_cap3_survival_dialogue_pack",
            "Capstone Ngày 3: Thiết kế Bộ 6 Kịch bản Hội thoại Sinh tồn Du học & Công tác (Sân bay – Khách sạn – Thuê nhà – Bệnh viện)",
            "Vận dụng đồng bộ bổ ngữ kết quả, xu hướng, khả năng, động từ ly hợp và câu chữ `把/被` vào các tình huống giao tiếp thực địa dài 12–16 lượt lời",
            "Bộ 6 kịch bản song ngữ Trung – Việt có chú thích ngữ cảnh văn hóa và biến thể lịch sự để luyện phản xạ nói tức thời",
            keywords=["capstone_zh1_kich_ban_giao_tiep", "hoi_thoai_du_hoc_cong_tac", "ung_dung_ba_bei_bo_ngu"],
            lesson_type="capstone",
            difficulty=3,
            archetype=ARCH,
        ),
        make_day(
            "zh1_d80_cap4_hsk3_writing_email_diary",
            "Capstone Ngày 4: Thực chiến Viết tay Thư điện tử, Tin nhắn WeChat & Bài viết 300 chữ chuẩn cú pháp HSK 3",
            "Kiểm soát trật tự câu `S + Time + Place + V + O`, 3 chữ `的/地/得`, trợ từ `了/着/过`, cấu trúc `是...的` và hệ thống liên từ nối đoạn",
            "3 văn bản viết hoàn chỉnh bằng Hán tự (Tin nhắn xin nghỉ phép & bàn giao việc, Email đặt phòng/vé, Bài kể chuyến đi thực tế 300 chữ)",
            keywords=["capstone_zh1_viet_han_tu_300_chu", "thu_tin_wechat_co_ban", "kiem_soat_cu_phap_hsk3"],
            lesson_type="capstone",
            difficulty=3,
            archetype=ARCH,
        ),
        make_day(
            "zh1_d81_cap5_mock_exam_hsk3_hskk_elementary",
            "Capstone Ngày 5: Thi sát hạch mô phỏng trọn vẹn HSK 3 & HSKK Sơ cấp kèm Bản phân tích lỗ hổng cá nhân",
            "Tổng kiểm tra 3 kỹ năng Nghe – Đọc – Viết HSK 3 kết hợp phần Nói nhắc lại câu & trả lời câu hỏi chuẩn HSKK Sơ cấp (`HSKK 初级`)",
            "Bài làm hoàn chỉnh đề sát hạch mô phỏng HSK 3 + HSKK Sơ cấp kèm bảng phân tích điểm mạnh/yếu trước khi bước lên HSK 4–5",
            keywords=["capstone_zh1_thi_mo_phong_hsk3", "hskk_so_cap_luyen_noi", "danh_gia_nang_luc_nen_tang"],
            lesson_type="capstone",
            difficulty=3,
            archetype=ARCH,
        ),
    ],
    difficulty="intermediate",
)

COURSE_SPEC = {
    "course_id": "zh1_pinyin_radicals_hsk1_3",
    "title": "Khóa 1: Ngữ Âm Pinyin Bắc Kinh, Chiết Tự 214 Bộ Thủ & Giao Tiếp Cốt Lõi HSK 1–3",
    "domain": "Tiếng Trung Quốc (Mandarin Chinese — Pinyin, Hanzi Etymology & HSK 1-3)",
    "archetype": ARCH,
    "category": "core",
    "prerequisites_courses": [],
    "minutes_per_day": 60,
    "summary": (
        "Xây nền móng tiếng Trung vững chắc từ con số 0 tuyệt đối: khắc phục triệt để lỗi phát âm Pinyin của người Việt "
        "(`j/q/x, z/c/s, zh/ch/sh/r`), nắm trọn quy tắc biến điệu Thanh 3/`一`/`不`/thanh nhẹ/`儿化`, giải mã 214 bộ thủ chiết tự chữ Hán "
        "(kèm đối chiếu Giản thể – Phồn thể cốt lõi), làm chủ trật tự câu, 5 nhánh bổ ngữ, câu chữ `把/被`, trợ từ `了/着/过` và giao tiếp tự tin trình độ HSK 3 + HSKK Sơ cấp."
    ),
    "learning_outcomes": [
        "Phát âm chuẩn Pinyin phổ thông Bắc Kinh và tự động biến điệu mượt mà không vấp ngắc",
        "Chiết tự nhanh cấu trúc chữ Hán qua hệ thống Bộ thủ & Lục thư, nhận diện được chữ Phồn thể cốt lõi",
        "Nắm chắc trật tự câu tiếng Trung, 5 loại bổ ngữ, câu chữ 把, câu chữ 被 và trợ từ 了/着/过",
        "Đạt chuẩn năng lực giao tiếp đời sống, đọc viết chữ Hán tương đương HSK 3 & HSKK Sơ cấp",
    ],
    "chapters": [
        make_chapter(
            "zh1_ch01_pinyin_sandhi",
            "Chương 1: Ngữ Âm Pinyin Bắc Kinh Chuẩn & Khắc Phục Điểm Mù Phát Âm Người Việt",
            "Làm chủ khẩu hình thanh mẫu – vận mẫu – thanh điệu và mọi quy tắc biến điệu tự nhiên.",
            [U1_1, U1_2, U1_3],
        ),
        make_chapter(
            "zh1_ch02_radicals_etymology",
            "Chương 2: Quy Tắc Bút Thuận, Chiết Tự Bộ Thủ Cốt Lõi & Đối Chiếu Giản Thể – Phồn Thể",
            "Giải mã hệ thống ký tự chữ Hán bằng tư duy Lục thư, bộ thủ và quy luật chuyển đổi Giản – Phồn.",
            [U2_1, U2_2, U2_3],
        ),
        make_chapter(
            "zh1_ch03_sentence_order_hsk1_2",
            "Chương 3: Trật Tự Câu Tiếng Trung, Hệ Đếm Vạn – Ức, Lượng Từ & Giao Tiếp Đời Sống HSK 1–2",
            "Thiết lập tư duy đặt câu đúng trật tự tiếng Trung và xử lý các tình huống giao tiếp thiết yếu.",
            [U3_1, U3_2, U3_3],
        ),
        make_chapter(
            "zh1_ch04_complements_aspect_hsk3",
            "Chương 4: Hệ Thống 5 Nhánh Bổ Ngữ, Ba Chữ `的/地/得` & Trợ Từ Động Thái `了/着/过`",
            "Chinh phục hệ thống bổ ngữ và trợ từ động thái tạo nên sự trôi chảy tự nhiên của người bản xứ.",
            [U4_1, U4_2, U4_3],
        ),
        make_chapter(
            "zh1_ch05_ba_bei_capstone_hsk3",
            "Chương 5: Câu Xử Lý `把`, Câu Bị Động `被`, Liên Kết Mệnh Đề & Đồ Án Tốt Nghiệp HSK 3",
            "Làm chủ cấu trúc xử lý tân ngữ đặc thù và tích hợp toàn bộ nền tảng qua đồ án thực chiến 5 ngày.",
            [U5_1, U5_2, U5_3],
        ),
    ],
}
