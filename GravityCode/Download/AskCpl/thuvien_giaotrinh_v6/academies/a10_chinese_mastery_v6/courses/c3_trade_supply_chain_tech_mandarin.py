"""Course 3: Tiếng Trung Thương Mại, Chuỗi Cung Ứng – Logistics, TMĐT Xuyên Biên Giới & Công Nghệ (75 Days)."""

from __future__ import annotations

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, make_day, make_unit, unit_from_rows

ARCH = "research_humanities_lang"

# ─── CHAPTER 1: NGHI THỨC THƯƠNG VỤ, THƯ TÍN WECHAT/EMAIL & KHẢO SÁT NHÀ MÁY OEM/ODM (16 DAYS) ───
U1_1 = unit_from_rows(
    "zh3_u01_business_etiquette_hierarchy",
    "Nghi Thức Thương Trường Trung Hoa (`商务礼仪`), Chức Danh Tập Đoàn & Văn Hóa Tiệc Thương Vụ",
    "Tạo ấn tượng chuyên nghiệp ngay từ phút đầu làm việc với chủ xưởng, giám đốc mua hàng và đối tác Hoa ngữ.",
    [
        (
            "zh3_d01_corporate_titles_honorifics",
            "Hệ thống Chức danh Doanh nghiệp (`董事长, 总经理, 总监, 厂长, 跟单员`) & Quy tắc xưng hô `Họ + Chức vụ`",
            "Cách gọi lịch sự `王总, 李董, 陈经理, 张工 (kỹ sư Trương)` thay vì gọi trống không; sử dụng kính ngữ thương mại `贵公司, 贵方, 敝司, 久仰大名, 多多关照` đúng mực không khách sáo rườm rà",
            "Sơ đồ cơ cấu tổ chức một tập đoàn sản xuất Trung Quốc + kịch bản đón tiếp đoàn đối tác tại sân bay và phòng họp",
            ["chuc_danh_doanh_nghiep_dongshizhang", "xung_ho_wangzong_zhanggong", "kinh_ngu_guigongsi_jiuyang", "nghi_thuc_don_tiep_doi_tac"],
            2,
        ),
        (
            "zh3_d02_business_card_seating_protocol",
            "Nghi thức Trao danh thiếp hai tay, Sắp xếp chỗ ngồi bàn họp – bàn tiệc tròn (`主宾座次`) & Văn hóa tặng quà",
            "Vị trí ghế chủ tọa hướng ra cửa chính (`主位`), khách quý số 1 ngồi bên phải chủ nhà (`右为上`); những vật phẩm kiêng kỵ tuyệt đối không tặng đối tác người Hoa (`送钟 = 送终, 分梨 = 分离, 绿帽子, 伞`)",
            "Sơ đồ bố trí bàn tiệc tròn 10 người và phòng đàm phán song phương kèm lời phát biểu khai tiệc ngắn gọn lịch thiệp",
            ["nghi_thuc_ban_tiec_zhubin_zuoci", "trao_danh_thiep_mingpian", "kieng_ky_tang_qua_trung_quoc", "van_hoa_thuong_truong_hoa_ngu"],
            2,
        ),
        (
            "zh3_d03_guanxi_mianzi_banquet_diplomacy",
            "Văn hóa `关系 (Guānxi)` – `面子 (Miànzi)` và Nghệ thuật Chúc rượu – Từ chối rượu khéo léo trên bàn tiệc",
            "Hiểu vai trò xây dựng lòng tin dài hạn trước khi chốt hợp đồng lớn; các câu chúc rượu trang nhã (`祝我们合作愉快、互利共赢`) và mẫu câu từ chối uống rượu vì sức khỏe/lái xe (`以茶代酒`) không làm mất mặt chủ nhà",
            "Kịch bản đóng vai bữa tối chiêu đãi chủ nhà máy Quảng Đông xử lý trọn vẹn lời chúc và giữ hòa khí thương vụ",
            ["van_hoa_guanxi_va_mianzi", "chuc_ruou_huli_gongying", "yichadaijiu_lay_tra_thay_ruou", "ngoai_giao_ban_tiec_thuong_mai"],
            2,
        ),
        (
            "zh3_d04_company_pitch_product_presentation",
            "Giới thiệu Năng lực Doanh nghiệp & Thuyết trình Hồ sơ Sản phẩm (`企业简介与产品推介`)",
            "Cấu trúc trình bày sức mạnh thương hiệu: lịch sử thành lập, công suất dây chuyền (`年产能`), thị trường xuất khẩu chính, lợi thế cạnh tranh cốt lõi (`核心竞争力`) và dịch vụ hậu mãi",
            "Bài thuyết trình song ngữ 3 phút giới thiệu doanh nghiệp Việt Nam tìm kiếm đối tác cung ứng chiến lược tại hội chợ",
            ["gioi_thieu_doanh_nghiep_qiye_jianjie", "cong_suat_nian_channeng", "loi_the_hexin_jingzhengli", "thuyet_trinh_hoi_cho_thuong_mai"],
            2,
        ),
        (
            "zh3_d05_meeting_scheduling_minutes_bct",
            "Điều phối Lịch họp, Chủ trì Cuộc họp Thương mại & Viết Biên bản Cuộc họp (`会议纪要`)",
            "Mẫu câu xác nhận chương trình nghị sự (`议程`), chuyển mạch thảo luận, xin ý kiến bổ sung, chốt đầu việc kèm người phụ trách và hạn hoàn thành (`责任人、截止日期 Deadline`)",
            "Một bản chương trình họp (`会议议程`) và biên bản thống nhất hành động (`会议纪要`) chuẩn chuẩn mực BCT (Business Chinese Test)",
            ["bien_ban_cuoc_hop_huiyi_jiyao", "chu_tri_hop_thuong_mai", "chot_dau_viec_jiezhiriqi", "chuan_bct_thuong_mai"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U1_2 = unit_from_rows(
    "zh3_u02_business_correspondence_wechat_email",
    "Thư Tín Thương Mại Chuẩn Mực (Email) & Nghiệp Vụ Giao Dịch Nhanh Trên `微信 WeChat / 钉钉 DingTalk`",
    "Viết email ngoại thương súc tích đúng chuẩn công văn và xử lý tin nhắn chốt đơn hàng ngày với xưởng Trung Quốc.",
    [
        (
            "zh3_d06_formal_business_email_structure",
            "Cấu trúc Email Thương mại chuyên nghiệp: Tiêu đề rõ mục đích, Lời mở đầu `敬启者/您好` & Kết thư `顺颂商祺`",
            "Khung 4 phần của thư ngoại thương: Nêu bối cảnh kết nối (`蒙贵司惠赐名片 / 在广交会上结识`), trình bày yêu cầu rõ ràng bằng danh sách đánh số, đính kèm tài liệu (`随信附上附件，请查收`) và lời chúc thương mại `顺颂商祺 / 此致敬礼`",
            "Bộ 4 mẫu Email chuẩn mực (Thư làm quen sau triển lãm, Thư gửi thông số kỹ thuật, Thư mời thăm xưởng, Thư xác nhận lịch trình)",
            ["cau_truc_email_thuong_mai", "shunsong_shangqi_ket_thu", "suixin_fushang_fujian", "van_phong_cong_van_ngoai_thuong"],
            2,
        ),
        (
            "zh3_d07_inquiry_and_quotation_emails",
            "Viết Thư Hỏi hàng (`询盘 Inquiry`) và Thư Chào giá (`报盘 Offer`) đầy đủ thông số thương mại",
            "Cách hỏi chuyên nghiệp khiến xưởng báo giá thật thay vì báo giá cao dò xét: nêu rõ quy cách (`规格型号`), số lượng dự kiến đặt hàng năm (`年采购量`), yêu cầu đóng gói, cảng đích và thời hạn hiệu lực báo giá (`报价有效期`)",
            "Cặp thư thực chiến: 1 Thư `询盘` hỏi mua linh kiện/hàng gia dụng và 1 Thư `报盘` phản hồi kèm bảng giá bậc thang",
            ["thu_hoi_hang_xunpan", "thu_chao_gia_baopan", "bao_gia_bac_thang_jietijia", "thong_so_guige_xinghao"],
            2,
        ),
        (
            "zh3_d08_wechat_supplier_chat_abbreviations",
            "Giao tiếp nghiệp vụ tức thời trên `微信 WeChat` với bộ phận Bán hàng & Theo dõi đơn hàng (`跟单员`)",
            "Ngôn ngữ chat thực tế của chủ xưởng Trung Quốc: `亲 (trên 1688/Taobao)`, `含税价 vs 不含税出厂价 (giá có/không xuất hóa đơn VAT)`, `现货 (hàng có sẵn)` vs `排单定做 (lên lịch sản xuất)`, `发定位, 拉群对接, 催进度`",
            "Kịch bản chuỗi tin nhắn WeChat 20 lượt đàm phán nhanh kiểm tra tồn kho `现货`, giục tiến độ sản xuất và xác nhận mã vận đơn",
            ["giao_tiep_wechat_gendanyuan", "hanshuijia_buhanshuijia", "xianhuo_va_paidan_dingzuo", "chat_nghiep_vu_1688_xuong"],
            2,
        ),
        (
            "zh3_d09_order_followup_reconciliation_messages",
            "Thư Giục tiến độ giao hàng (`催单`), Thông báo điều chỉnh đơn & Đối chiếu công nợ (`月底对账单`)",
            "Cách giục hàng cứng rắn mà lịch sự (`交期临近，请务必按时出货，以免耽误船期`), xác nhận thay đổi bao bì/nhãn mác và đối soát bảng công nợ cuối tháng (`应收/应付账款核对无误`)",
            "Mẫu Email giục tiến độ kịp lịch tàu biển + Phiếu đối chiếu công nợ tháng song ngữ Trung – Việt",
            ["giuc_tien_do_cuidan_chuanqi", "doi_chieu_cong_no_duizhangdan", "dieu_chinh_don_hang_ngoai_thuong", "quan_ly_tien_do_xuat_hang"],
            2,
        ),
        (
            "zh3_d10_business_apology_crisis_correspondence",
            "Thư Giải trình sự cố, Xin gia hạn giao hàng & Phương án khắc phục giữ uy tín đối tác",
            "Cấu trúc xử lý khủng hoảng không đổ lỗi vòng vo: nhận trách nhiệm rõ ràng, nêu nguyên nhân khách quan (thiếu nguyên liệu/tắc cảng), đưa ngay 2 phương án bù đắp (`分批出货 giao thành từng đợt / 承担空运差价`) và cam kết phòng ngừa tái diễn",
            "Bản thư giải trình và đề xuất phương án giao hàng từng đợt bảo vệ hợp đồng khách hàng lớn",
            ["thu_giai_trinh_cham_giao_hang", "fenpi_chuhuo_giao_tung_dot", "xu_ly_khung_hoang_khach_hang", "giu_uy_tin_thuong_mai"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)

U1_3_DAYS = unit_from_rows(
    "zh3_u03_sourcing_1688_oem_odm_audit",
    "Tìm Nguồn Hàng Tận Gốc (`1688 / 产业带`), Thẩm Định Nhà Máy & Quy Trình Gia Công `OEM / ODM`",
    "Phân biệt nhà máy sản xuất thực sự với công ty thương mại trung gian và kiểm soát chặt khâu làm hàng mẫu.",
    [
        (
            "zh3_d11_china_industrial_clusters_1688",
            "Bản đồ Cụm công nghiệp Trung Quốc (`中国产业带`) & Từ khóa lọc Xưởng gốc trên `1688`",
            "Nắm lòng thủ phủ từng ngành hàng (Điện tử Thâm Quyến `深圳华强北`, Đồ gia dụng nhỏ Ninh Ba/Phật Sơn, Đồ chơi Sán Đầu `澄海`, Dệt may Quảng Châu/Hàng Châu, Ngũ kim Vĩnh Khang); phân biệt nhãn `源头工厂 / 超级工厂` với `经销批发` (đại lý buôn)",
            "Bảng bản đồ 15 cụm công nghiệp trọng điểm Trung Quốc + bộ 30 từ khóa tìm nguồn hàng tận gốc trên 1688",
            ["cum_cong_nghiep_chanyedai", "tim_xuong_goc_yuantou_gongchang", "phan_biet_xuong_va_thuong_mai", "sourcing_1688_chuyen_sau"],
            2,
        ),
        (
            "zh3_d12_factory_verification_due_diligence",
            "Thẩm định Hồ sơ Pháp lý & Năng lực Nhà máy (`营业执照, 注册资本, 经营范围, 实地验厂`)",
            "Cách đọc Giấy phép kinh doanh Trung Quốc (`统一社会信用代码`, kiểm tra mục `经营范围` có chữ `生产/制造` hay chỉ có `销售/贸易` theo quy định doanh nghiệp 2025–2026), kiểm tra quy mô công nhân, số dây chuyền và hệ thống quản lý chất lượng nội bộ",
            "Checklist 15 tiêu chí thẩm định nhà cung cấp (`供应商评估表`) trước khi đặt cọc đơn hàng đầu tiên",
            ["doc_giay_phep_yingye_zhizhao", "kiem_tra_jingying_fanwei", "tham_dinh_nha_may_yanchang", "danh_gia_nha_cung_cap_trung_quoc"],
            2,
        ),
        (
            "zh3_d13_oem_odm_obm_customization",
            "Phân biệt Gia công `OEM (贴牌代工)` — Thiết kế `ODM (研发定制)` — Mở khuôn riêng (`开模 / 私模 vs 公模`)",
            "Thuật ngữ đặt sản xuất nhãn hiệu riêng: in lụa/khắc laser logo (`丝印/激光打标`), đổi hộp màu tiếng Việt (`彩盒定制, 说明书本地化`), khuôn dùng chung không tốn phí (`公模`) vs khuôn độc quyền (`私模, 开模费满量退还` — hoàn phí khuôn khi đủ sản lượng)",
            "Bảng yêu cầu kỹ thuật gia công `OEM/ODM` hoàn chỉnh gửi xưởng sản xuất thiết bị gia dụng mang thương hiệu riêng",
            ["gia_cong_oem_tiepai", "thiet_ke_odm_simo_gongmo", "hoan_phi_khuon_kaimofei", "tuy_bien_bao_bi_caihe"],
            2,
        ),
        (
            "zh3_d14_sampling_confirmation_golden_sample",
            "Quy trình Đặt mẫu thử (`打样`), Duyệt mẫu chuẩn (`产前样 / 封样 Golden Sample`) & Chốt bảng vật tư `BOM`",
            "Các mốc mẫu bắt buộc: mẫu đầu tiên (`初样`), mẫu sửa đổi, mẫu tiền sản xuất hàng loạt (`产前样大货样`); ký niêm phong mẫu đối chứng (`封样签字`), bảng định mức linh kiện (`物料清单 BOM表`) tránh xưởng tự ý đổi linh kiện rẻ hơn ở lô hàng đại trà (`大货`)",
            "Biên bản xác nhận duyệt mẫu chuẩn `产前封样确认书` và quy ước khóa cấu hình linh kiện `BOM`",
            ["quy_trinh_lam_mau_dayang", "mau_niem_phong_fengyang", "bang_dinh_muc_vat_tu_bom", "kiem_soat_chat_luong_dahuo"],
            2,
        ),
        (
            "zh3_d15_factory_visit_production_line_qa",
            "Khảo sát trực tiếp Xưởng sản xuất (`参观车间`): Từ kho nguyên liệu, dây chuyền lắp ráp đến kho thành phẩm",
            "Từ vựng đối thoại trực tiếp với Quản đốc phân xưởng (`车间主任`): tỷ lệ đạt chuẩn (`良率/合格率`), công suất ngày (`日产量`), ca kíp sản xuất (`两班倒`), quy trình chống tĩnh điện và bảo quản chống ẩm tại kho",
            "Kịch bản 18 câu hỏi phỏng vấn trực tiếp Quản đốc phân xưởng trong chuyến đi thẩm định nhà máy tại Quảng Đông",
            ["khao_sat_phan_xuong_chejian", "ty_le_dat_hegelv_lianglv", "phong_van_quan_doc_nha_may", "nang_luc_day_chuyen_san_xuat"],
            2,
        ),
    ],
    diff="beginner",
    archetype=ARCH,
)["days"]
U1_3_DAYS.append(
    make_day(
        "zh3_d16_review_sourcing_etiquette_oem",
        "Ôn tập tích lũy Chương 1: Tổng duyệt Nghi thức Thương vụ, Thư tín Ngoại thương & Thẩm định Xưởng OEM/ODM",
        "Hệ thống hóa chức danh – nghi thức bàn tiệc, mẫu thư `询盘/报盘`, giao tiếp WeChat với `跟单员`, cách đọc `营业执照` và quy trình `打样 -> 封样`",
        "Bài tập mô phỏng toàn bộ Giai đoạn 1 thương vụ: Tìm xưởng trên 1688 -> Kiểm tra giấy phép -> Viết thư hỏi hàng OEM -> Chốt mẫu thử",
        keywords=["on_tap_tim_nguon_hang_oem", "kiem_tra_thu_tin_thuong_mai", "tong_duyet_chuong_1_zh3"],
        lesson_type="review",
        difficulty=2,
        archetype=ARCH,
    )
)
U1_3 = make_unit(
    "zh3_u03_sourcing_1688_oem_odm_audit",
    "Tìm Nguồn Hàng Tận Gốc (`1688 / 产业带`), Thẩm Định Nhà Máy & Quy Trình Gia Công `OEM / ODM`",
    "Phân biệt nhà máy sản xuất thực sự với công ty thương mại trung gian và kiểm soát chặt khâu làm hàng mẫu.",
    U1_3_DAYS,
    difficulty="beginner",
)

# ─── CHAPTER 2: ĐÀM PHÁN GIÁ, MOQ, INCOTERMS 2020 & THANH TOÁN QUỐC TẾ (15 DAYS) ───
U2_1 = unit_from_rows(
    "zh3_u04_price_moq_bargaining_tactics",
    "Bóc Tách Cấu Thành Giá Vốn & Chiến Thuật Đàm Phán Hạ Giá – Giảm `MOQ (起订量)`",
    "Đàm phán dựa trên cấu trúc chi phí thực thay vì ép giá cảm tính khiến nhà máy cắt giảm chất lượng ngầm.",
    [
        (
            "zh3_d17_cost_breakdown_quotation_analysis",
            "Giải phẫu Bảng báo giá `报价单`: Nguyên vật liệu, Nhân công, Hao hụt, Chi phí đóng gói & Biên lợi nhuận xưởng",
            "Từ vựng bóc tách giá thành (`成本构成: 原材料成本、人工费、包装费、内陆运费、税点`); hỏi rõ hiệu lực báo giá khi tỷ giá Nhân dân tệ và giá đồng/nhựa biến động (`汇率波动, 原材料涨价`)",
            "Bảng tính phân tích cấu thành giá xuất xưởng của 1 lô hàng 5.000 sản phẩm kèm câu hỏi chất vấn khoản phí bất hợp lý",
            ["boc_tach_gia_von_chengben", "phan_tich_bang_bao_gia_baojiadan", "bien_dong_ty_gia_huilv", "thue_suat_hoa_don_shuidian"],
            3,
        ),
        (
            "zh3_d18_counter_offer_price_negotiation",
            "Chiến thuật Trả giá (`还盘 Counter-offer`): Đổi sản lượng lấy chiết khấu, So sánh đối thủ & Giữ chất lượng",
            "Các mẫu câu đàm phán sắc sảo trên bàn thương lượng: `您的价格比市场同类产品高出8%，在目标市场上很难有竞争力`, `如果我们把首单数量翻倍，单价能不能降到...？`, `降价但绝不能偷工减料 (hạ giá nhưng cấm rút bớt vật liệu)`",
            "Kịch bản đàm phán 3 vòng giằng co giá đơn vị (`单价`) giúp giảm 7% chi phí mà vẫn khóa chặt thông số kỹ thuật",
            ["chien_thuat_tra_gia_huanpan", "cam_cat_xen_vat_lieu_tougongjianliao", "dam_phan_don_gia_danjia", "thuong_luong_chiet_khau_san_luong"],
            3,
        ),
        (
            "zh3_d19_moq_negotiation_trial_order",
            "Đàm phán Giảm số lượng đặt tối thiểu `MOQ (最小起订量)` cho Đơn hàng thử nghiệm thị trường (`试单`)",
            "Giải pháp tháo gỡ nút thắt MOQ cao: đề xuất đơn thử nghiệm (`试单测款`), dùng bao bì trung tính có sẵn rồi dán tem phụ, gộp màu/kích cỡ (`混批`) hoặc trả phụ phí khởi động máy nhỏ (`开机费`) sẽ khấu trừ vào đơn lớn kế tiếp",
            "Đoạn hội thoại thuyết phục Giám đốc bán hàng hạ `MOQ` từ 3.000 chiếc xuống 500 chiếc cho lô `试单` đầu tiên",
            ["dam_phan_giam_moq_qidingliang", "don_hang_thu_nghiem_shidan", "gop_mau_hunpi_kaijifei", "thao_go_rao_can_so_luong"],
            3,
        ),
        (
            "zh3_d20_packaging_labeling_palletizing",
            "Quy cách Đóng gói Xuất khẩu (`外箱唛头 Shipping Mark`, Quy cách thùng carton 5 lớp, Đóng Pallet & Khử trùng)",
            "Thuật ngữ đóng gói chống va đập đường biển: thùng 5 lớp sóng cứng (`五层瓦楞纸箱`), trọng lượng tịnh/cả bì (`净重 N.W. / 毛重 G.W.`), số khối (`材积 CBM`), ký mã hiệu đầu thùng (`正唛/侧唛`) và hun trùng pallet gỗ (`熏蒸证明`)",
            "Phiếu hướng dẫn đóng gói và in ký mã hiệu `箱唛` song ngữ Trung – Anh – Việt đính kèm đơn đặt hàng `PO`",
            ["quy_cach_dong_goi_waixiang_maitou", "trong_luong_tinh_jingzhong_maozhong", "so_khoi_cbm_xunzheng", "thung_carton_5_lop_xuat_khau"],
            3,
        ),
        (
            "zh3_d21_purchase_order_proforma_invoice",
            "Soạn thảo Đơn đặt hàng `采购订单 (PO)` và Kiểm tra Hóa đơn chiếu lệ `形式发票 (PI — Proforma Invoice)`",
            "Đối chiếu 10 trường dữ liệu sống còn trên `PI` trước khi chuyển tiền đặt cọc: tên tài khoản thụ hưởng tiếng Anh/Trung khớp giấy phép, mã HS, điều kiện giao hàng, ngày giao muộn nhất (`最迟装运期`) và dung sai số lượng (`溢短装条款 ±3%`)",
            "Bộ chứng từ `PO` và `PI` mẫu hoàn chỉnh bằng tiếng Trung kèm bảng rà soát 10 điểm chống lừa đảo đổi số tài khoản",
            ["don_dat_hang_caigou_dingdan", "hoa_don_chieu_le_xingshi_fapiao", "dung_sai_so_luong_yiduanzhuang", "kiem_tra_pi_truoc_dat_coc"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U2_2 = unit_from_rows(
    "zh3_u05_incoterms_2020_risk_transfer",
    "Làm Chủ Điều Kiện Thương Mại Quốc Tế `Incoterms 2020` Bằng Tiếng Trung (`EXW, FOB, CIF, CFR, DAP, DDP`)",
    "Phân định rạch ròi ai trả phí nội địa Trung Quốc, ai mở tờ khai xuất khẩu và thời điểm chuyển giao rủi ro hàng hóa.",
    [
        (
            "zh3_d22_exw_vs_fca_fob_china_ports",
            "So sánh Giá xuất xưởng `工厂交货 (EXW)` và Giá giao lên tàu `离岸价 (FOB 深圳/上海/宁波)`",
            "Các khoản phí nội địa Trung Quốc nằm giữa `EXW` và `FOB` mà người mua mới hay bị tính thiếu: phí kéo container (`拖车费`), phí bến bãi cảng đi (`港杂费 THC`), phí khai hải quan xuất khẩu (`报关费`) và chứng từ",
            "Bảng tính so sánh tổng chi phí thực tế khi mua `EXW Phật Sơn` tự thuê Forwarder so với mua `FOB Thâm Quyến`",
            ["dieu_kien_exw_gongchang_jiaohuo", "gia_fob_lianjia_tham_quyen", "phi_keo_cont_tuochefei_thc", "so_sanh_chi_phi_exw_fob"],
            3,
        ),
        (
            "zh3_d23_cfr_cif_marine_insurance",
            "Điều kiện `成本加运费 (CFR)` và `到岸价 (CIF 海防/胡志明市)`: Cước biển & Bảo hiểm hàng hóa (`海运保险`)",
            "Tại sao mua `CIF` người bán trả cước đến cảng Hải Phòng/Cát Lái nhưng rủi ro hư hỏng dọc đường đã chuyển sang người mua ngay khi hàng qua lan can/đặt lên tàu ở cảng Trung Quốc; phân biệt mức bảo hiểm mọi rủi ro (`一切险 All Risks`) và phụ phí cảng đến (`目的港费用 CIC/EBS`)",
            "Tình huống giải quyết tranh chấp phụ phí cảng đến cao bất thường đối với lô hàng `CIF` giá rẻ ('bẫy cước âm')",
            ["dieu_kien_cif_daoanjia", "bao_hiem_bien_yiqiexian", "bay_phu_phi_cang_den_cic", "chuyen_giao_rui_ro_incoterms"],
            3,
        ),
        (
            "zh3_d24_dap_ddp_door_to_door_compliance",
            "Điều kiện Giao tận kho `目的地交货 (DAP)` vs Đã nộp thuế `完税后交货 (DDP)` và Rủi ro vận chuyển tiểu ngạch",
            "Phân biệt nhập khẩu chính ngạch (`一般贸易正贸进口` có đủ tờ khai hải quan & hóa đơn VAT đầu vào theo quy định thuế xuất nhập khẩu năm 2025–2026) với dịch vụ bao trọn gói hai đầu (`双清包税门到门`) để tránh rủi ro pháp lý chứng từ nguồn gốc hàng hóa",
            "Bảng so sánh ưu – nhược điểm – rủi ro pháp lý năm 2025–2026 giữa Chính ngạch `FOB/CIF` và `DDP` cho doanh nghiệp nhập khẩu",
            ["dieu_kien_dap_va_ddp_wanshui", "nhap_khau_chinh_ngach_zhengmao", "rui_ro_shuangqing_baoshui", "chung_tu_nguon_goc_hop_phap"],
            3,
        ),
        (
            "zh3_d25_lead_time_production_schedule",
            "Đàm phán Tiến độ sản xuất (`生产周期 / 交货期 Lead Time`), Lịch cắt máng tàu (`截关时间`) & Giao hàng từng phần",
            "Móc xích thời gian sát sườn trước Tết Nguyên Đán / mùa cao điểm: ngày chốt đơn, ngày về đủ vật tư, ngày hoàn tất sản xuất, ngày hạ bãi chờ tàu (`截重柜 / 截放行条`) và điều khoản phạt chậm giao hàng (`逾期交货违约金`)",
            "Biểu đồ tiến độ sản xuất – xuất hàng 35 ngày bằng tiếng Trung kèm điều khoản cam kết tiến độ trong hợp đồng",
            ["tien_do_san_xuat_jiaohuoqi", "lich_cat_mang_jieguan_shijian", "phat_cham_giao_weiyuejin", "ke_hoach_xuat_hang_truoc_tet"],
            3,
        ),
        (
            "zh3_d26_exclusivity_warranty_after_sales",
            "Đàm phán Quyền đại lý độc quyền (`独家代理权`), Linh kiện bảo hành đi kèm (`备品备件 1%–2%`) & Hỗ trợ kỹ thuật",
            "Cách thương lượng xin nhà máy cấp miễn phí 1%–2% linh kiện dự phòng theo lô hàng (`免费提供1%易损配件`) để tự bảo hành nhanh tại Việt Nam, cùng điều kiện doanh số giữ quyền phân phối độc quyền",
            "Bản điều khoản Thỏa thuận Bảo hành & Phân phối độc quyền khu vực Việt Nam song ngữ Trung – Việt",
            ["dai_ly_doc_quyen_dujia_daili", "linh_kien_du_phong_beipin_beijian", "chinh_sach_bao_hanh_shouhou", "thoa_thuan_phan_phoi_khu_vuc"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U2_3_DAYS = unit_from_rows(
    "zh3_u06_international_payment_settlement",
    "Phương Thức Thanh Toán Quốc Tế (`T/T, L/C, D/P, O/A`), Tỷ Giá Nhân Dân Tệ & Quản Trị Rủi Ro Thanh Toán",
    "Thương lượng điều khoản thanh toán an toàn cho dòng tiền của người mua lẫn người bán.",
    [
        (
            "zh3_d27_tt_deposit_balance_against_bl",
            "Chuyển tiền điện `电汇 (T/T)`: Đàm phán tỷ lệ Cọc `30% 定金` + Thanh toán `70% 尾款见提单副本`",
            "Sự khác biệt sống còn giữa `发货前付清尾款` (trả nốt 70% trước khi hàng rời xưởng — rủi ro cho người mua) và `见提单复印件付清尾款` (trả 70% khi nhận bản sao Vận đơn tàu biển) kèm quy trình điện báo `水单 (Bank Slip)`",
            "Đoạn hội thoại đàm phán chuyển điều khoản từ `100% Trước giao hàng` sang `30% Cọc + 70% Khi có bản sao B/L`",
            ["thanh_toan_dianhui_tt", "dat_coc_dingjin_weikuan", "ban_sao_van_don_tidan_fuben", "chung_tu_chuyen_tien_shuidan"],
            3,
        ),
        (
            "zh3_d28_letter_of_credit_lc_terms",
            "Thư tín dụng `信用证 (L/C)`: Đọc thuật ngữ `不可撤销即期信用证` và tránh Điểm bất hợp lệ chứng từ (`不符点`)",
            "Quy trình 4 bên Ngân hàng mở (`开证行`) – Ngân hàng thông báo (`通知行`); phân biệt L/C trả ngay (`即期 At Sight`) với trả chậm (`远期 Usance`) và kiểm soát từng chữ trên bộ chứng từ để không bị phạt phí `不符点 (Discrepancy)`",
            "Sơ đồ luồng thanh toán L/C tiếng Trung + bài thực hành rà soát 6 điều kiện chứng từ trong bản nháp L/C",
            ["thu_tin_dung_xinyongzheng_lc", "lc_tra_ngay_jiqi_yuanqi", "bat_hop_le_chung_tu_bufudian", "ngan_hang_kaizhenghang"],
            3,
        ),
        (
            "zh3_d29_credit_terms_oa_cross_border_rmb",
            "Đàm phán Công nợ trả chậm `账期 (O/A 月结 30/60 天)` & Thanh toán Nhân dân tệ xuyên biên giới (`跨境人民币结算`)",
            "Khi đã hợp tác uy tín lâu năm, cách đề xuất hạn mức tín dụng thanh toán theo tháng (`月结30天`); lợi ích giảm rủi ro hai lần quy đổi ngoại tệ USD khi thanh toán trực tiếp bằng `跨境人民币 (CNY/RMB)` qua ngân hàng thương mại năm 2025–2026",
            "Thư đề xuất cấp hạn mức công nợ `月结30天` cho đối tác chiến lược kèm bảng tính tiết kiệm phí chênh lệch tỷ giá RMB/USD",
            ["cong_no_zhangqi_yuejie", "nhan_dan_te_xuyen_bien_gioi", "tiet_kiem_phi_ty_gia_rmb", "dam_phan_tin_dung_nha_cung_cap"],
            3,
        ),
        (
            "zh3_d30_trade_assurance_escrow_disputes",
            "Bảo hiểm tín dụng xuất khẩu `中信保 (Sinosure)`, Thanh toán bảo lãnh nền tảng (`信保订单`) & Phòng chống giả mạo Email",
            "Sử dụng đơn hàng bảo lãnh trên Alibaba/1688 (`贸易保障订单`) cho giao dịch mới và quy tắc xác minh qua cuộc gọi video WeChat mỗi khi đối tác thông báo đổi tài khoản ngân hàng nhận tiền",
            "Quy trình chuẩn 5 bước xác thực thanh toán quốc tế an toàn bằng tiếng Trung cho phòng Mua hàng (Purchasing SOP)",
            ["bao_hiem_tin_dung_zhongxinbao", "don_hang_bao_lanh_xinbao", "chong_gia_mao_tai_khoan_ngoai_thuong", "sop_thanh_toan_mua_hang"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)["days"]
U2_3_DAYS.append(
    make_day(
        "zh3_d31_review_negotiation_incoterms_payment",
        "Ôn tập tích lũy Chương 2: Tổng duyệt Đàm phán Giá/MOQ, `Incoterms 2020` & Thanh toán Quốc tế `T/T – L/C`",
        "Hệ thống hóa từ vựng cấu thành giá, chiến thuật `还盘`, hạ `MOQ`, ranh giới chi phí `EXW/FOB/CIF/DDP` và điều khoản `T/T 30/70` vs `L/C`",
        "Bài tập mô phỏng phiên đàm phán thương mại trọn vẹn 25 lượt lời chốt giá FOB, MOQ, lịch giao hàng và phương thức thanh toán",
        keywords=["on_tap_dam_phan_incoterms", "kiem_tra_thanh_toan_tt_lc", "mo_phong_chot_thuong_vu"],
        lesson_type="review",
        difficulty=3,
        archetype=ARCH,
    )
)
U2_3 = make_unit(
    "zh3_u06_international_payment_settlement",
    "Phương Thức Thanh Toán Quốc Tế (`T/T, L/C, D/P, O/A`), Tỷ Giá Nhân Dân Tệ & Quản Trị Rủi Ro Thanh Toán",
    "Thương lượng điều khoản thanh toán an toàn cho dòng tiền của người mua lẫn người bán.",
    U2_3_DAYS,
    difficulty="intermediate",
)

# ─── CHAPTER 3: KIỂM ĐỊNH CHẤT LƯỢNG QC, LOGISTICS ĐA PHƯƠNG THỨC & HẢI QUAN C/O FORM E (15 DAYS) ───
U3_1 = unit_from_rows(
    "zh3_u07_quality_control_aql_inspection",
    "Kiểm Soát Chất Lượng Nhà Máy (`IQC / IPQC / OQC`), Tiêu Chuẩn Lấy Mẫu `AQL` & Báo Cáo Nghiệm Thu",
    "Nắm trọn thuật ngữ kiểm hàng tại xưởng để khóa chặn hàng lỗi trước khi đóng container xuất cảng.",
    [
        (
            "zh3_d32_qc_stages_iqc_ipqc_oqc_fqc",
            "Bốn chặng Kiểm soát chất lượng: Đầu vào `来料检验 (IQC)`, Trên chuyền `制程巡检 (IPQC)` & Trước xuất hàng `出货检验 (OQC)`",
            "Từ vựng quy trình quản lý chất lượng tại nhà máy theo khung tiêu chuẩn quốc tế: kiểm tra bán thành phẩm (`半成品`), kiểm 100% (`全检`) đối lập kiểm xác suất (`抽检`), cách ly khu vực hàng lỗi (`不良品隔离区`) và truy xuất lô sản xuất (`批次号`)",
            "Sơ đồ quy trình kiểm soát chất lượng 4 chặng tại nhà máy song ngữ Trung – Việt phục vụ làm việc với bộ phận QA/QC",
            ["kiem_soat_chat_luong_iqc_oqc", "kiem_xac_suat_choujian_quanjian", "khu_cach_ly_buliangpin", "truy_xuat_lo_picihao"],
            3,
        ),
        (
            "zh3_d33_aql_sampling_defect_classification",
            "Tiêu chuẩn Lấy mẫu `AQL (允收水准)` và Phân loại 3 cấp Lỗi: Nghiêm trọng (`致命缺陷 CR`) – Nặng (`严重 MAJ`) – Nhẹ (`轻微 MIN`)",
            "Cách áp dụng mức `CR = 0, Major = 2.5, Minor = 4.0` khi nghiệm thu lô hàng (`验货`); từ vựng mô tả lỗi ngoại quan & chức năng (`划痕 trầy xước, 色差 lệch màu, 毛刺 ba-via nhựa/kim loại, 漏装 thiếu phụ kiện, 功能失灵, 掉漆 bong sơn`)",
            "Biên bản kiểm hàng thực tế (`第三方验货报告`) cho lô 10.000 sản phẩm ghi rõ số mẫu rút kiểm, danh mục lỗi và kết luận `合格 Pass / 返工 Rework`",
            ["tieu_chuan_lay_mau_aql", "phan_loai_loi_cr_maj_min", "loi_ngoai_quan_huahen_secha", "bien_ban_nghiem_thu_yanhuo"],
            3,
        ),
        (
            "zh3_d34_rework_corrective_action_8d_report",
            "Yêu cầu Phản công làm lại (`返工`), Phân tích nguyên nhân gốc rễ & Báo cáo Khắc phục `8D 报告 (CAPA)`",
            "Khi lô hàng không qua bước kiểm định (`验货不通过`), cách yêu cầu nhà máy lập báo cáo `纠正与预防措施 (CAPA / 8D报告)`: khoanh vùng hàng lỗi, tìm nguyên nhân gốc (5 Whys), hành động khắc phục tức thời và lịch tái kiểm định (`复检`)",
            "Mẫu Email từ chối nhận lô hàng lỗi vượt ngưỡng AQL và yêu cầu nhà máy gửi `8D 改善报告` trong vòng 48 giờ",
            ["bao_cao_khac_phuc_8d_capa", "phan_cong_sua_hang_fangong", "tai_kiem_dinh_fujian", "xu_ly_lo_hang_khong_dat"],
            3,
        ),
        (
            "zh3_d35_testing_reports_rohs_ce_compliance",
            "Hồ sơ Kiểm nghiệm & Chứng nhận Hợp quy Xuất nhập khẩu (`检测报告, RoHS, MSDS, 能效标识`)",
            "Thuật ngữ làm việc với phòng thí nghiệm độc lập (SGS / TÜV / Intertek): phiếu an toàn hóa chất pin/chất lỏng khi đi tàu biển/hàng không (`MSDS 化学品安全技术说明书`, lưu ý cảnh báo bảo hộ an toàn vận chuyển pin Lithium), kiểm nghiệm giới hạn kim loại nặng `RoHS` và kiểm định hợp quy nhập khẩu",
            "Danh mục hồ sơ kỹ thuật – phiếu `MSDS` bắt buộc yêu cầu nhà cung cấp bàn giao trước khi đặt chỗ tàu cho lô hàng điện tử có pin",
            ["ho_so_kiem_nghiem_jiance_baogao", "phieu_an_toan_pin_msds", "kiem_nghiem_rohs_hop_quy", "tai_lieu_ky_thuat_xuat_nhap_khau"],
            3,
        ),
        (
            "zh3_d36_container_loading_supervision",
            "Giám sát Đóng hàng vào Container (`监装 Container Loading Supervision`): Kiểm tra vỏ cont `20GP / 40HQ` & Kẹp chì `铅封号`",
            "Từ vựng hiện trường đóng cont: kiểm tra vỏ cont không thủng dột/ẩm mùi (`检查柜况`), gia cố chằng buộc chống đổ hàng (`加固绑扎`), chụp ảnh 5 giai đoạn từ cont rỗng đến đóng nửa cont – đầy cont và đối chiếu số cont (`柜号`) + số chì (`封条号 Seal No.`)",
            "Quy trình kiểm tra & chụp ảnh báo cáo giám sát đóng container `40HQ` bằng tiếng Trung gửi thẳng về văn phòng Việt Nam",
            ["giam_sat_dong_cont_jianzhuang", "vo_container_20gp_40hq", "so_cont_guihao_qianfenghao", "chang_buoc_chong_do_jiagu"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U3_2 = unit_from_rows(
    "zh3_u08_multimodal_logistics_shipping_docs",
    "Logistics Đa Phương Thức Trung – Việt (Đường Biển, Đường Sắt Liên Vận, Đường Bộ Cửa Khẩu) & Bộ Chứng Từ",
    "Điều phối mượt mà với Forwarder Trung Quốc qua cả 4 phương thức vận tải biển, bộ, sắt và hàng không.",
    [
        (
            "zh3_d37_ocean_freight_fcl_lcl_booking",
            "Vận tải Đường biển: Nguyên cont `整柜 (FCL)` vs Hàng lẻ ghép cont `拼箱 (LCL)` & Quy trình Đặt chỗ tàu (`订舱 SO`)",
            "Chu trình làm việc với đại lý giao nhận (`货代 Freight Forwarder`): lấy lịch tàu (`船期表`), đặt chỗ nhận lệnh cấp cont `S/O (装货单 / 放舱纸)`, kéo cont đóng hàng, hạ bãi cảng và đối chiếu nháp vận đơn (`提单补料与对单`)",
            "Chuỗi giao dịch thực tế với `货代` đặt tàu tuyến Thượng Hải/Thâm Quyến – Hải Phòng và sửa bản nháp Vận đơn trước hạn `截单`",
            ["van_tai_bien_zhenggui_pinxiang", "dat_cho_tau_dingcang_so", "doi_chieu_nhap_van_don_duidan", "lam_viec_voi_huodai"],
            3,
        ),
        (
            "zh3_d38_bill_of_lading_originals_telex_seaway",
            "Giải mã Vận đơn Đường biển `海运提单 (B/L)`: Vận đơn gốc (`正本`), Điện giao hàng (`电放 Telex Release`) & `Sea Waybill`",
            "Khi nào dùng `电放提单` (tuyến ngắn Trung Quốc – Việt Nam tàu chạy chỉ 2–4 ngày, nếu gửi B/L giấy qua chuyển phát nhanh sẽ trễ lấy hàng gây phí lưu cont `滞箱费 Demurrage / 滞港费 Detention`!); điều kiện xin `电放保函` sau khi thanh toán đủ",
            "Bảng hướng dẫn lựa chọn `正本提单 vs 电放 vs 海运单` cho tuyến biển gần Trung – Việt và cách tránh phí lưu bãi `Demurrage/Detention`",
            ["van_don_dianfang_telex_release", "zhengben_tidan_seawaybill", "phi_luu_cont_zhixiangfei", "toi_uu_thoi_gian_lay_hang_cang"],
            3,
        ),
        (
            "zh3_d39_cross_border_trucking_railway_air",
            "Vận tải Đường bộ Cửa khẩu (`凭祥–友谊关 / 东兴–芒街`), Đường sắt Liên vận (`中越班列`) & Hàng không (`空运`)",
            "Đặc thù logistics biên giới Việt – Trung: sang tải tại bãi cửa khẩu (`口岸换装/接驳`), xe container chạy thẳng, tuyến tàu hỏa liên vận Nam Ninh – Yên Viên (`铁路联运`) và cách tính trọng lượng tính cước hàng không (`体积重 vs 实际重` chia 6000)",
            "Bài toán so sánh Thời gian – Chi phí – Độ ổn định giữa 4 phương án vận chuyển lô linh kiện điện tử từ Tô Châu/Đông Quản về Bắc Ninh",
            ["cua_khau_pingxiang_youyiguan", "duong_sat_lien_van_zhongyue_banlie", "trong_luong_the_tich_tijizhong", "so_sanh_da_phuong_thuc_trung_viet"],
            3,
        ),
        (
            "zh3_d40_shipping_documents_invoice_packing_list",
            "Lập & Kiểm tra chéo Bộ Chứng từ Xuất nhập khẩu: `商业发票 (Commercial Invoice)` & `装箱单 (Packing List)`",
            "Nguyên tắc khớp 100% dữ liệu đơn chứng – chứng chứng (`单单一致`): tên hàng tiếng Trung/Anh, số kiện (`件数`), quy cách, tổng trọng lượng tịnh/cả bì, xuất xứ và điều kiện thương mại không lệch một con số giữa Invoice, Packing List và B/L",
            "Bài thực hành rà lỗi 1 bộ chứng từ ngoại thương bị lệch 5 điểm tinh vi làm tắc thông quan và chỉnh lại chuẩn 100%",
            ["chung_tu_shangye_fapiao", "phieu_dong_goi_zhuangxiangdan", "nguyen_tac_dandan_yizhi", "ra_loi_bo_chung_tu_xnk"],
            3,
        ),
        (
            "zh3_d41_freight_surcharges_demurrage_negotiation",
            "Đọc Bảng báo giá Cước Logistics & Đàm phán Xin miễn giảm Thời gian lưu cont miễn phí (`申请免柜期 Free Time`)",
            "Hiểu rõ các dòng phí bằng tiếng Trung: `海运费, 文件费 DOC, 电放费, 封条费, 报关费, 查验费`; kỹ thuật đàm phán xin hãng tàu cấp `14–21 天目的港免用箱期 (Free Demurrage & Detention)` ngay từ lúc đặt tàu",
            "Mẫu thư làm việc với Forwarder bóc tách bảng phí cước trọn gói và xin `14天免堆免箱期` tại cảng đến",
            ["bang_phi_cuoc_haiyunfei_doc", "xin_mien_luu_cont_mianguiqi", "phi_kiem_hoa_chayanfei", "dam_phan_cuoc_voi_forwarder"],
            3,
        ),
    ],
    diff="intermediate",
    archetype=ARCH,
)

U3_3_DAYS = unit_from_rows(
    "zh3_u09_customs_co_form_e_claims",
    "Thủ Tục Hải Quan (`报关/清关`), Chứng Nhận Xuất Xứ `C/O Form E (ACFTA)` & Giải Quyết Khiếu Nại Bồi Thường",
    "Tối ưu ưu đãi thuế nhập khẩu hợp pháp với C/O Form E và xử lý chuyên nghiệp khi hàng thiếu/hỏng.",
    [
        (
            "zh3_d42_customs_declaration_hs_code_inspection",
            "Quy trình Khai báo Hải quan Xuất – Nhập (`出口报关 / 进口清关`), Tra mã `HS编码` & Yếu tố khai báo `申报要素`",
            "Các bước phân luồng tờ khai hải quan, chuẩn bị `申报要素` (thành phần chất liệu, công dụng, nhãn hiệu, model theo quy định hải quan năm 2025–2026) và xử lý khi lô hàng bị hải quan kiểm hóa thực tế (`海关查验 / 放行`)",
            "Bảng kê `申报要素` chuẩn xác cho 4 nhóm hàng nhập khẩu phổ biến giúp thông quan nhanh (`秒放行`) không phải bổ sung hồ sơ",
            ["khai_hai_quan_baoguan_qingguan", "ma_hs_bianma_shenbao_yaosu", "kiem_hoa_haiguan_chayan", "thong_quan_chinh_ngach_2026"],
            3,
        ),
        (
            "zh3_d43_certificate_of_origin_form_e_acfta",
            "Chứng nhận Xuất xứ `东盟原产地证 (C/O Form E)` theo Hiệp định ACFTA hiệu lực 2025–2026: Quy tắc tránh bác C/O!",
            "Những điểm sống còn khi yêu cầu nhà máy Trung Quốc làm `Form E` hưởng ưu đãi thuế nhập khẩu: tiêu chí xuất xứ (`WO / PE / RVC`), trường hợp hóa đơn bên thứ ba (`第三方发票 Third-Party Invoicing`), vận chuyển trực tiếp và khớp tuyệt đối mã HS – mô tả hàng",
            "Hướng dẫn chi tiết bằng tiếng Trung gửi cho xưởng sản xuất để khai đúng từng ô trên `C/O Form E` tránh bị bác ưu đãi thuế",
            ["chung_nhan_xuat_xu_form_e", "hoa_don_ben_thu_ba_disanfang", "tieu_chi_xuat_xu_acfta_2026", "tranh_loi_bac_co_form_e"],
            4,
        ),
        (
            "zh3_d44_china_export_tax_rebate_mechanism",
            "Hiểu cơ chế Hoàn thuế Xuất khẩu của Trung Quốc (`中国出口退税` hiệu lực 2025–2026) để đàm phán giá `FOB` tốt hơn",
            "Tại sao nhiều nhà máy Trung Quốc có `出口退税率 (9%–13%)` lại có thể chào giá `FOB USD` rẻ hơn hoặc ngang bằng giá nội địa chưa thuế! Phân biệt xưởng tự doanh xuất khẩu với xưởng nhờ công ty đại lý xuất khẩu (`买单 vs 代理出口`)",
            "Bài toán tính toán lợi ích `出口退税` năm 2025–2026 giúp nhà nhập khẩu Việt Nam đàm phán giảm thêm 4%–6% đơn giá FOB",
            ["hoan_thue_xuat_khau_chukou_tuishui", "so_sanh_gia_fob_va_noi_dia", "daili_chukou_uy_thac_xuat", "toi_uu_gia_mua_nho_tuishui"],
            4,
        ),
        (
            "zh3_d45_cargo_damage_shortage_claim_settlement",
            "Xử lý Khiếu nại & Đòi bồi thường (`质量异议与索赔`): Hàng thiếu số lượng, Hư hại do ẩm ướt & Sai quy cách",
            "Quy trình thu thập bằng chứng biên bản giám định tại kho nhận hàng, lập thư khiếu nại (`索赔函`) và đàm phán phương án giải quyết thực tế: bù hàng miễn phí ở đơn kế tiếp (`下批订单免费补货`), khấu trừ công nợ (`抵扣货款`) hoặc yêu cầu bảo hiểm bồi hoàn",
            "Bộ hồ sơ Khiếu nại `质量索赔函` kèm biên bản thỏa thuận bù hàng miễn phí giữ vững quan hệ hợp tác đôi bên",
            ["khieu_nai_boi_thuong_suopeihan", "bu_hang_mien_phi_buhuo", "khau_tru_cong_no_dikou_huokuan", "giai_quyet_tranh_chap_chat_luong"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)["days"]
U3_3_DAYS.append(
    make_day(
        "zh3_d46_review_qc_logistics_customs",
        "Ôn tập tích lũy Chương 3: Tổng duyệt Kiểm hàng `AQL`, Vận đơn `B/L`, Logistics Biên giới & Hải quan `Form E`",
        "Hệ thống hóa quy trình `IQC/IPQC/OQC`, phân loại lỗi `AQL`, vận đơn `电放`, 4 phương thức vận tải Trung – Việt, `申报要素`, `C/O Form E` và `出口退税`",
        "Bài tập xử lý tình huống liên hoàn: Nghiệm thu lô hàng AQL -> Đặt tàu FCL -> Rà bộ chứng từ + Form E -> Xử lý sự cố thiếu hàng",
        keywords=["on_tap_qc_logistics_hai_quan", "kiem_tra_form_e_van_don", "tinh_huong_xuat_nhap_khau_thuc_te"],
        lesson_type="review",
        difficulty=3,
        archetype=ARCH,
    )
)
U3_3 = make_unit(
    "zh3_u09_customs_co_form_e_claims",
    "Thủ Tục Hải Quan (`报关/清关`), Chứng Nhận Xuất Xứ `C/O Form E (ACFTA)` & Giải Quyết Khiếu Nại Bồi Thường",
    "Tối ưu ưu đãi thuế nhập khẩu hợp pháp với C/O Form E và xử lý chuyên nghiệp khi hàng thiếu/hỏng.",
    U3_3_DAYS,
    difficulty="advanced",
)

# ─── CHAPTER 4: THƯƠNG MẠI ĐIỆN TỬ XUYÊN BIÊN GIỚI, LIVESTREAM & VẬN HÀNH CHUỖI CUNG ỨNG SỐ (14 DAYS) ───
U4_1 = unit_from_rows(
    "zh3_u10_cross_border_ecommerce_operations",
    "Vận Hành Thương Mại Điện Tử Xuyên Biên Giới (`跨境电商`), Chọn Sản Phẩm Mũi Nhọn & Kho Ngoại Quan",
    "Làm chủ hệ thuật ngữ vận hành sàn TMĐT hiện đại mà Trung Quốc đang dẫn đầu thế giới.",
    [
        (
            "zh3_d47_product_selection_hit_creation",
            "Chiến lược Chọn sản phẩm (`选品策略`), Xây dựng sản phẩm phễu – chủ lực (`引流款 / 利润款 / 爆款打造`)",
            "Từ vựng phân tích thị trường ngách (`蓝海市场 vs 红海市场`), ma trận sản phẩm kéo khách (`引流款`), sản phẩm tạo lợi nhuận (`利润款`), tối ưu tiêu đề – ảnh chính (`主图点击率 CTR, 详情页转化率 CVR`)",
            "Bản kế hoạch chọn hàng và xây dựng cấu trúc gian hàng 10 SKU bằng tiếng Trung cho thị trường Đông Nam Á",
            ["chien_luoc_chon_hang_xuanpin", "tao_san_pham_hot_baokuan", "yinliukuan_va_lirunkuan", "toi_uu_ctr_cvr_gian_hang"],
            3,
        ),
        (
            "zh3_d48_overseas_warehouse_bonded_dropshipping",
            "Mô hình Kho hải ngoại (`海外仓`), Kho bảo thuế (`保税仓`) & Giao hàng từng đơn (`一件代发 / 虚拟仓`)",
            "So sánh luồng vận hành gửi thẳng từ Trung Quốc (`跨境直邮`) với lưu kho sẵn tại nước sở tại (`本地海外仓备货`), phí lưu kho theo ngày (`仓租`), phí nhặt đóng gói từng đơn (`一件代发操作费`) và xử lý hàng hoàn",
            "Sơ đồ luồng hàng hóa & dòng tiền của mô hình `海外仓一件代发` kèm bảng đàm phán biểu phí dịch vụ kho vận",
            ["kho_hai_ngoai_haiwaicang", "kho_bao_thue_baoshuicang", "yijiandaifa_dropshipping", "so_sanh_zhiyou_va_luu_kho"],
            4,
        ),
        (
            "zh3_d49_sku_inventory_turnover_erp",
            "Quản trị Mã hàng `SKU`, Tồn kho an toàn (`安全库存`), Vòng quay hàng tồn (`库存周转率`) & Hệ thống `ERP`",
            "Thuật ngữ vận hành chuỗi cung ứng bán lẻ số: cảnh báo hết hàng (`断货预警`), hàng tồn đọng chậm luân chuyển (`滞销库存清仓`), chu kỳ bổ sung hàng (`补货周期`) và đồng bộ tồn kho đa sàn qua `跨境ERP`",
            "Báo cáo phân tích tồn kho hàng tháng và kế hoạch nhập bổ sung hàng mùa lễ hội viết bằng tiếng Trung nghiệp vụ",
            ["quan_tri_sku_anquan_kucun", "vong_quay_ton_kho_zhouzhuanlv", "hang_ton_dong_zhixiao_duanhuo", "dong_bo_he_thong_erp"],
            4,
        ),
        (
            "zh3_d50_digital_marketing_kol_koc_roi",
            "Tiếp thị số & Hợp tác Nhà sáng tạo nội dung (`达人营销 KOL / KOC, 种草带货, 投流 ROI, GMV`)",
            "Làm việc với MCN và nhãn hàng Trung Quốc: gửi sản phẩm mẫu hợp tác (`寄样合作`), mô hình trả phí cứng + hoa hồng doanh số (`坑位费 + 纯佣金分成`), đọc bảng chỉ số `GMV (商品交易总额), 投产比 ROI, 复购率`",
            "Bản đề xuất hợp tác tiếp thị `达人带货方案` và kịch bản đàm phán tỷ lệ hoa hồng với đối tác nhãn hàng Trung Quốc",
            ["tiep_thi_daren_kol_koc", "phi_kengweifei_chun_yongjin", "chi_so_gmv_roi_fugoulv", "hop_tac_mcn_thuong_hieu"],
            4,
        ),
        (
            "zh3_d51_intellectual_property_brand_authorization",
            "Ủy quyền Thương hiệu (`品牌授权书`), Đăng ký Nhãn hiệu & Phòng tránh Vi phạm Sở hữu Trí tuệ (`侵权下架`)",
            "Kiểm tra bản quyền kiểu dáng – nhãn hiệu trước khi nhập hàng bán lên sàn (`外观专利, 商标注册证, 品牌链路授权` áp dụng quy định SHTT 2025–2026) để tránh bị khóa gian hàng hoặc giữ hàng tại hải quan",
            "Mẫu Giấy ủy quyền phân phối thương hiệu chính hãng (`品牌经销授权书`) song ngữ Trung – Việt",
            ["uy_quyen_thuong_hieu_pinpai_shouquan", "kieu_dang_waiguan_zhuanli", "phong_tranh_vi_pham_qinquan", "bao_ve_nhan_hieu_xuyen_bien_gioi"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)

U4_2 = unit_from_rows(
    "zh3_u11_livestream_commerce_customer_care",
    "Kịch Bản Livestream Thương Mại (`直播带货话术`), Chăm Sóc Khách Hàng & Quản Trị Lưu Lượng Tư Hữu (`私域流量`)",
    "Hiểu trọn bộ máy bán hàng trực tuyến tốc độ cao từ phòng livestream Hàng Châu đến hệ thống CSKH.",
    [
        (
            "zh3_d52_livestream_room_roles_setup",
            "Cấu trúc Phòng Livestream chuyên nghiệp: `主播 (Host) — 助播 (Co-host) — 场控 — 投流投手` & Kịch bản phiên live",
            "Từ vựng vận hành hậu trường phiên live (`直播间搭建, 排品表 thứ tự lên sản phẩm, 福利品 quà mồi giữ chân, 在线人数, 停留时长, 互动率`)",
            "Bảng kịch bản điều phối phiên Livestream 2 tiếng (`直播排品与节奏表`) bằng tiếng Trung chuyên ngành",
            ["van_hanh_phong_livestream_zhibojian", "zhubo_zhubo_changkong", "bang_len_san_pham_paipinbiao", "chi_so_giu_chan_tingliu"],
            4,
        ),
        (
            "zh3_d53_livestream_selling_scripts_pitches",
            "Ngôn từ Giới thiệu Điểm bán đắt giá (`核心卖点 FAB法则`) & Nhịp chốt đơn hợp chuẩn trong `直播带货`",
            "Công thức `Tính năng (Feature) -> Lợi thế (Advantage) -> Lợi ích sát sườn (Benefit)` bằng tiếng Trung giàu sức thuyết phục; tuân thủ quy định quảng cáo hiện hành (tránh dùng từ cực đoan bị cấm như `国家级/第一/绝对最...` trên sàn Trung Quốc)",
            "Kịch bản giới thiệu 3 mặt hàng tiêu dùng trong 90 giây/sản phẩm tuân thủ quy chuẩn từ ngữ quảng cáo TMĐT",
            ["kich_ban_ban_hang_maidian_fab", "ngon_ngu_chot_don_zhibo", "tu_ngu_cam_quang_cao_tmdt", "thuyet_trinh_san_pham_90_giay"],
            4,
        ),
        (
            "zh3_d54_ecommerce_customer_service_aftersales",
            "Nghiệp vụ Chăm sóc Khách hàng TMĐT (`电商客服话术`): Tư vấn chọn size, Xử lý đánh giá xấu (`差评公关`) & Đổi trả",
            "Bộ mẫu câu phản hồi nhanh dưới 30 giây: tư vấn thông số, xin lỗi khéo khi giao trễ, thương lượng đổi bù sản phẩm mới và nâng cao điểm đánh giá gian hàng (`DSR 评分 / 好评率`)",
            "Cẩm nang 25 kịch bản phản hồi CSKH (`客服标准话术库`) xử lý các tình huống khách hàng khó tính nhất",
            ["cham_soc_khach_hang_dianshang_kefu", "xu_ly_danh_gia_xau_chaping", "diem_gian_hang_haopinglv", "kich_ban_phan_hoi_30_giay"],
            4,
        ),
        (
            "zh3_d55_private_traffic_crm_repurchase",
            "Quản trị Khách hàng thân thiết & Lưu lượng tư hữu (`私域流量运营 / 企微社群`) tăng tỷ lệ mua lặp lại",
            "Chiến lược chuyển đổi khách vãng lai trên sàn (`公域流量`) sang tệp khách hàng trung thành trên WeChat Doanh nghiệp (`企业微信`), phân nhóm chân dung khách hàng (`用户画像标签`) và chăm sóc chu kỳ tái mua",
            "Bản kế hoạch xây dựng hệ thống Chăm sóc khách hàng VIP & tăng `复购率` bằng tiếng Trung thương mại",
            ["luu_luong_tu_huu_siyu_liuliang", "wechat_doanh_nghiep_qiye_weixin", "chan_dung_khach_hang_yonghu_huaxiang", "tang_ty_le_mua_lai_fugou"],
            4,
        ),
        (
            "zh3_d56_vietnam_china_border_ecommerce_trends",
            "Xu hướng Kho ngoại quan cửa khẩu Việt – Trung & Hợp tác Chuỗi cung ứng Thương mại điện tử Đông Nam Á",
            "Từ vựng thảo luận mô hình kết nối trực tiếp nhà máy Quảng Tây/Quảng Đông với nhà bán hàng Việt Nam: rút ngắn thời gian thông quan TMĐT (`跨境电商9610/9710/9810模式`), bản địa hóa hậu mãi và thanh toán xuyên biên giới",
            "Báo cáo phân tích cơ hội hợp tác chuỗi cung ứng TMĐT Trung – Việt dài 350 chữ dùng cho buổi làm việc với đối tác",
            ["mo_hinh_tmdt_9610_9810", "hop_tac_chuoi_cung_ung_dong_nam_a", "kho_cua_khau_viet_trung", "ban_dia_hoa_hau_mai_tmdt"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)

U4_3_DAYS = unit_from_rows(
    "zh3_u12_supply_chain_resilience_procurement",
    "Quản Trị Rủi Ro Chuỗi Cung Ứng, Đa Dạng Hóa Nhà Cung Cấp & Kiểm Toán Mua Hàng Chiến Lược",
    "Nâng tầm từ nhân viên mua hàng đơn lẻ thành Chuyên gia Quản trị Chuỗi cung ứng song ngữ Trung – Việt.",
    [
        (
            "zh3_d57_dual_sourcing_backup_suppliers",
            "Chiến lược Nhà cung cấp dự phòng (`AB角双供应商备份`) và Phòng ngừa đứt gãy nguồn cung mùa cao điểm",
            "Phân bổ tỷ lệ đặt hàng `70% nhà máy chính (主力供应商) + 30% nhà máy phụ (备选供应商)`, lập kế hoạch khóa nguyên liệu sớm trước kỳ nghỉ Quốc khánh Trung Quốc (`十一黄金周`) và Tết Nguyên Đán (`春节停工期`)",
            "Kế hoạch quản trị nguồn cung 4 quý trong năm tránh đứt hàng vào kỳ nghỉ nhà máy Trung Quốc dài 3–4 tuần",
            ["nha_cung_cap_du_phong_shuang_gongyingshang", "ke_hoach_mua_hang_truoc_chunjie", "phong_ngua_dut_gay_nguon_cung", "phan_bo_ty_le_70_30"],
            4,
        ),
        (
            "zh3_d58_supplier_kpi_scorecard_quarterly_review",
            "Đánh giá Hiệu suất Nhà cung cấp định kỳ (`供应商绩效考核 KPI`: Chất lượng – Giao hàng đúng hạn `OTD` – Giá – Dịch vụ)",
            "Xây dựng bảng chấm điểm quý (`季度考核评分表`) theo 4 trụ cột: `品质合格率, 准时交货率 (OTD), 成本配合度, 售后响应速度`; tổ chức họp đánh giá cải tiến với nhà máy hạng B/C",
            "Bảng chấm điểm KPI Nhà cung cấp song ngữ Trung – Việt + kịch bản họp tổng kết quý với Giám đốc xưởng",
            ["danh_gia_kpi_gongyingshang", "giao_hang_dung_han_zhunshi_otd", "hop_tong_ket_quy_nha_may", "quan_tri_mua_hang_chien_luoc"],
            4,
        ),
        (
            "zh3_d59_green_supply_chain_esg_packaging",
            "Chuỗi cung ứng Xanh, Tiết giảm Phát thải Carbon (`绿色供应链与ESG合规`) & Bao bì tái chế xuất khẩu",
            "Từ vựng xu hướng sản xuất bền vững năm 2025–2026 khi nhà máy Trung Quốc/Việt Nam gia công cho thị trường toàn cầu: vật liệu phân hủy sinh học (`可降解材料`), truy xuất dấu chân carbon (`碳足迹`) và trách nhiệm xã hội nhà máy",
            "Phiếu khảo sát tiêu chí Chuỗi cung ứng Xanh & Bao bì thân thiện môi trường gửi hệ thống nhà máy gia công",
            ["chuoi_cung_ung_xanh_lvse_esg", "vat_lieu_phan_huy_kejiangjie", "dau_chan_carbon_tanzuji", "san_xuat_ben_vung_2026"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)["days"]
U4_3_DAYS.append(
    make_day(
        "zh3_d60_review_cross_border_supply_chain",
        "Ôn tập tích lũy Chương 4: Tổng duyệt TMĐT Xuyên biên giới, Livestream Thương mại & Quản trị Chuỗi cung ứng",
        "Hệ thống hóa từ vựng `选品/爆款/海外仓/一件代发`, chỉ số `GMV/ROI/复购率`, kịch bản Livestream – CSKH và quản trị nhà cung cấp `KPI/OTD/ESG`",
        "Bài tập thiết kế Chiến lược Nhập khẩu & Phân phối đa kênh cho 1 thương hiệu mới từ xưởng Thâm Quyến về Việt Nam",
        keywords=["on_tap_tmdt_xuyen_bien_gioi", "kiem_tra_chuoi_cung_ung_so", "chien_luoc_phan_phoi_da_kenh"],
        lesson_type="review",
        difficulty=4,
        archetype=ARCH,
    )
)
U4_3 = make_unit(
    "zh3_u12_supply_chain_resilience_procurement",
    "Quản Trị Rủi Ro Chuỗi Cung Ứng, Đa Dạng Hóa Nhà Cung Cấp & Kiểm Toán Mua Hàng Chiến Lược",
    "Nâng tầm từ nhân viên mua hàng đơn lẻ thành Chuyên gia Quản trị Chuỗi cung ứng song ngữ Trung – Việt.",
    U4_3_DAYS,
    difficulty="advanced",
)

# ─── CHAPTER 5: TIẾNG TRUNG CÔNG NGHỆ CAO (AI, PHẦN MỀM, BÁN DẪN, XE ĐIỆN) & ĐỒ ÁN THƯƠNG MẠI (15 DAYS) ───
U5_1 = unit_from_rows(
    "zh3_u13_tech_mandarin_software_ai_cloud",
    "Tiếng Trung Chuyên Ngành Phần Mềm, Điện Toán Đám Mây & Trí Tuệ Nhân Tạo (`AI 大模型与软件工程`)",
    "Giao tiếp kỹ thuật chuẩn xác với đội ngũ R&D, kỹ sư phần mềm và công ty công nghệ Trung Quốc/Đài Loan.",
    [
        (
            "zh3_d61_software_architecture_api_devops",
            "Thuật ngữ Phát triển Phần mềm & Kiến trúc Hệ thống (`前端/后端, 微服务, 接口联调 API, 数据库, 上线部署`)",
            "Từ vựng làm việc trong dự án IT song ngữ: tài liệu đặc tả yêu cầu (`需求文档 PRD`), ghép nối kiểm thử API (`接口联调`), xử lý tải cao (`高并发`), tối ưu truy vấn cơ sở dữ liệu (`数据库索引优化`), đóng gói container và triển khai sản xuất (`灰度发布 / 正式上线`)",
            "Biên bản họp kỹ thuật Sprint hàng tuần giữa đội dự án Việt Nam và đội Backend Thượng Hải bằng tiếng Trung chuẩn",
            ["thuat_ngu_phan_mem_qianduan_houduan", "ghep_noi_api_jiekou_liandiao", "tai_lieu_yeu_cau_prd", "trien_khai_huidu_shangxian"],
            4,
        ),
        (
            "zh3_d62_qa_bug_triage_cybersecurity_defense",
            "Kiểm thử Phần mềm, Xử lý Sự cố Sản xuất (`测试用例, 复现 Bug, 回滚 Rollback`) & Bảo vệ Dữ liệu An toàn",
            "Giao tiếp giữa Tester và Developer: bước tái hiện lỗi (`复现步骤`), lỗi nghiêm trọng chặn đứng hệ thống (`阻塞性缺陷`), quay lui phiên bản khẩn cấp (`版本回滚`), sao lưu dự phòng và mã hóa phân quyền bảo vệ an toàn dữ liệu người dùng (`数据加密与权限管控`)",
            "Phiếu báo cáo sự cố kỹ thuật (`故障复盘报告`) và quy trình khôi phục dịch vụ viết bằng tiếng Trung chuyên ngành CNTT",
            ["kiem_thu_ceshi_yongli", "tai_hien_loi_fuxian_huigun", "bao_ve_du_lieu_shuju_jiami", "bao_cao_su_co_guzhang_fupan"],
            4,
        ),
        (
            "zh3_d63_llm_generative_ai_rag_agents",
            "Thuật ngữ Trí tuệ Nhân tạo Đương đại (`大语言模型 LLM, 提示词工程, 微调 Fine-tuning, 检索增强生成 RAG, 智能体 Agent`)",
            "Đọc hiểu báo cáo công nghệ AI tiếng Trung năm 2025–2026: huấn luyện tiền kỳ (`预训练`), tinh chỉnh tham số (`微调`), suy luận lượng tử hóa (`量化推理`), cơ sở dữ liệu vector (`向量数据库`), đa phương thức (`多模态`) và kiểm soát ảo giác (`幻觉抑制`)",
            "Bản tóm tắt kỹ thuật song ngữ Trung – Việt đánh giá giải pháp tích hợp `RAG + 智能体` cho hệ thống chăm sóc khách hàng doanh nghiệp",
            ["ai_dayuyan_moxing_llm", "jiansuo_zengqiang_rag_agent", "weitiao_va_lianghua_tuili", "thuat_ngu_ai_trung_quoc_2026"],
            4,
        ),
        (
            "zh3_d64_smart_iot_hardware_app_integration",
            "Thuật ngữ Thiết bị Thông minh `IoT` & Nhà thông minh (`智能家居, 固件升级 OTA, 蓝牙配网, 传感器, 语音交互`)",
            "Làm việc với nhà sản xuất phần cứng thông minh Thâm Quyến (hệ sinh thái Tuya/Xiaomi): tích hợp SDK điều khiển qua ứng dụng, nâng cấp phần sụn từ xa (`固件 OTA 升级`), cảm biến nhiệt ẩm/hồng ngoại (`传感器`), tiêu thụ điện năng thấp (`低功耗`)",
            "Tài liệu yêu cầu tùy biến ứng dụng và giao diện giọng nói tiếng Việt cho lô thiết bị nhà thông minh OEM",
            ["nha_thong_minh_zhineng_jiaju", "nang_cap_ota_gujian", "cam_bien_chuanganqi_digonghao", "lam_viec_oem_iot_tham_quyen"],
            4,
        ),
        (
            "zh3_d65_tech_product_localization_ui_ux",
            "Bản địa hóa Phần mềm, Ứng dụng & Game Trung – Việt (`UI/UX 界面本地化, 词条表 String Table, 字符溢出`)",
            "Xử lý bài toán chữ Hán ngắn gọn (2–4 chữ `立即购买, 确认收货`) khi dịch sang tiếng Việt dài gấp 3 lần gây tràn khung nút bấm (`文本溢出 UI截断`); chuẩn hóa thuật ngữ đồng nhất toàn hệ thống",
            "Bảng bản địa hóa 60 chuỗi giao diện `UI String` của ứng dụng thương mại điện tử tối ưu độ dài ký tự tiếng Việt gọn đẹp",
            ["ban_dia_hoa_ui_ux_bendihua", "xu_ly_tran_chu_wenben_yichu", "chuan_hoa_bang_tu_citiaobiao", "dich_giao_dien_app_game"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)

U5_2_DAYS = unit_from_rows(
    "zh3_u14_semiconductor_smt_ev_green_energy",
    "Tiếng Trung Bán Dẫn, Dây Chuyền Điện Tử `SMT`, Xe Điện (`新能源汽车`) & Năng Lượng Mặt Trời – Pin Lưu Trữ",
    "Đón đầu làn sóng dịch chuyển chuỗi cung ứng công nghệ cao Trung Quốc – Đài Loan vào các khu công nghiệp Việt Nam.",
    [
        (
            "zh3_d66_semiconductor_wafer_packaging_test",
            "Chuỗi giá trị Bán dẫn (`半导体产业链`): Thiết kế `IC 设计`, Đúc tấm bán dẫn `晶圆代工 (Foundry)` & Đóng gói kiểm thử `封测`",
            "Hệ thống thuật ngữ cốt lõi dùng tại các tập đoàn điện tử Đài Loan/Trung Quốc: tấm wafer (`晶圆`), tiến trình nanomet (`制程工艺`), đóng gói và kiểm thử chip (`封装测试 OSAT`), bảng mạch in (`印刷电路板 PCB`) và mô phỏng quy trình phòng sạch sản xuất",
            "Sơ đồ chuỗi cung ứng bán dẫn song ngữ Trung (Giản & Phồn) – Việt kèm 40 thuật ngữ cốt lõi cho kỹ sư/phiên dịch KCN",
            ["chuoi_ban_dan_bandaoti", "tam_wafer_jingyuan_fengzhuang", "bang_mach_in_pcb", "thuat_ngu_dien_tu_dai_loan_trung"],
            4,
        ),
        (
            "zh3_d67_smt_pcba_automated_manufacturing",
            "Dây chuyền Lắp ráp Bảng mạch Điện tử `SMT / PCBA` (`锡膏印刷, 贴片机, 回流焊, AOI 光学检测`)",
            "Từ vựng kỹ thuật ngay tại nhà máy điện tử Bắc Ninh – Bắc Giang – Hải Phòng: quét kem thiếc (`锡膏`), máy gắn linh kiện tốc độ cao (`贴片机`), lò hàn đối lưu (`回流焊` kèm quy định an toàn bảo hộ PPE nhiệt & thông gió), kiểm tra quang học tự động (`AOI`) và chống phóng tĩnh điện (`ESD 防静电手环`)",
            "Quy trình vận hành chuẩn (`作业指导书 SOP`) một trạm kiểm tra `PCBA` và an toàn `ESD` bằng tiếng Trung nhà máy",
            ["day_chuyen_smt_pcba", "may_gan_linh_kien_tiepianji", "kiem_tra_quang_hoc_aoi", "chong_tinh_dien_fangjingdian"],
            4,
        ),
        (
            "zh3_d68_electric_vehicles_battery_bms_charging",
            "Công nghệ Xe điện & Năng lượng mới (`新能源汽车 EV, 三电系统: 动力电池、电机、电控, 充电桩`)",
            "Thuật ngữ ngành công nghiệp mũi nhọn của Trung Quốc: pin sắt-phosphate (`磷酸铁锂电池 LFP`), hệ thống quản lý pin (`电池管理系统 BMS`), quãng đường di chuyển mỗi lần sạc (`续航里程`), trạm sạc siêu nhanh (`超充桩`) và buồng lái thông minh (`智能座舱`)",
            "Bản phân tích thông số kỹ thuật và tài liệu giới thiệu giải pháp trạm sạc xe điện thông minh song ngữ Trung – Việt",
            ["xe_dien_xinnengyuan_qiche", "he_thong_sandian_pin_lfp_bms", "quang_duong_xuhang_licheng", "tram_sac_nhanh_chaochongzhuang"],
            4,
        ),
        (
            "zh3_d69_solar_pv_energy_storage_industrial_automation",
            "Điện mặt trời Quang điện (`光伏组件 PV`), Hệ thống Lưu trữ năng lượng (`储能系统 BESS`) & Tự động hóa Công nghiệp",
            "Thuật ngữ thiết bị năng lượng sạch và nhà máy thông minh: tấm pin quang điện (`光伏组件`), biến tần hòa lưới/lưu trữ (`逆变器 Inverter`), cánh tay robot công nghiệp (`机械臂`), xe tự hành kho vận (`AGV 无人搬运车`)",
            "Hồ sơ chào thầu giải pháp Điện mặt trời áp mái & Lưu trữ năng lượng nhà xưởng công nghiệp bằng tiếng Trung",
            ["quang_dien_guangfu_nibianqi", "luu_tru_nang_luong_chuneng", "tu_dong_hoa_jixiebi_agv", "nang_luong_sach_nha_xuong"],
            4,
        ),
    ],
    diff="advanced",
    archetype=ARCH,
)["days"]
U5_2_DAYS.append(
    make_day(
        "zh3_d70_review_tech_mandarin_ai_ev_semicon",
        "Ôn tập tích lũy Chương 5: Tổng duyệt Thuật ngữ AI/Phần mềm, Bản địa hóa UI, Bán dẫn `SMT` & Xe điện `EV`",
        "Hệ thống hóa 150 thuật ngữ công nghệ cao Trung – Việt bao phủ Phần mềm/LLM/RAG, IoT, Bán dẫn/PCBA, Xe điện và Quang điện lưu trữ",
        "Bài tập dịch & thuyết trình kỹ thuật 2 chiều Trung – Việt cho buổi họp chuyển giao công nghệ dây chuyền điện tử thông minh",
        keywords=["on_tap_tieng_trung_cong_nghe", "kiem_tra_thuat_ngu_ai_ban_dan", "chuyen_giao_cong_nghe_kcn"],
        lesson_type="review",
        difficulty=4,
        archetype=ARCH,
    )
)
U5_2 = make_unit(
    "zh3_u14_semiconductor_smt_ev_green_energy",
    "Tiếng Trung Bán Dẫn, Dây Chuyền Điện Tử `SMT`, Xe Điện (`新能源汽车`) & Năng Lượng Mặt Trời – Pin Lưu Trữ",
    "Đón đầu làn sóng dịch chuyển chuỗi cung ứng công nghệ cao Trung Quốc – Đài Loan vào các khu công nghiệp Việt Nam.",
    U5_2_DAYS,
    difficulty="advanced",
)

U5_3 = make_unit(
    "zh3_u15_capstone_global_trade_project",
    "Đồ Án Tốt Nghiệp Khóa 3: Thương Vụ Toàn Trình OEM Thiết Bị Thông Minh Từ Thâm Quyến Về Việt Nam",
    "Thực hiện trọn vẹn vòng đời một dự án ngoại thương – công nghệ thực tế qua 5 ngày tác nghiệp liên hoàn.",
    [
        make_day(
            "zh3_d71_cap1_supplier_sourcing_oem_rfq",
            "Capstone Ngày 1: Lập Hồ sơ Thẩm định 3 Nhà máy Thâm Quyến & Phát hành Thư Mời chào giá `OEM RFQ`",
            "Ứng dụng kỹ năng đọc `营业执照`, phân tích cụm công nghiệp và viết bộ yêu cầu tùy biến phần cứng – ứng dụng IoT tiếng Việt (`BOM` + `UI本地化`)",
            "Bảng so sánh thẩm định 3 nhà cung cấp + Thư `OEM 询盘与技术定制要求书` hoàn chỉnh bằng tiếng Trung thương mại",
            keywords=["capstone_zh3_tham_dinh_xuong", "ho_so_oem_rfq_iot", "chon_nha_cung_cap_tham_quyen"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh3_d72_cap2_fob_price_moq_payment_negotiation",
            "Capstone Ngày 2: Đàm phán Chốt Giá `FOB 深圳`, Hạ `MOQ`, Tỷ lệ Linh kiện Bảo hành 1.5% & Thanh toán `T/T 30/70`",
            "Kết hợp phân tích cấu thành giá, lợi thế `出口退税`, điều kiện `Incoterms 2020 FOB` và phương thức trả 70% khi có bản sao vận đơn `见提单副本`",
            "Biên bản đàm phán thương mại song ngữ + Hóa đơn chiếu lệ `形式发票 (PI)` và Đơn đặt hàng `采购订单 (PO)` đã khóa điều khoản",
            keywords=["capstone_zh3_dam_phan_fob_pi", "chot_dieu_khoan_tt_30_70", "thuong_luong_beipin_bao_hanh"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh3_d73_cap3_aql_inspection_8d_resolution",
            "Capstone Ngày 3: Thực hiện Nghiệm thu Chất lượng `AQL` trước xuất hàng & Xử lý Tình huống Lỗi ngoại quan bằng `8D`",
            "Lập biên bản kiểm hàng `OQC`, phân loại lỗi `CR/MAJ/MIN`, yêu cầu xưởng `返工` khắc phục ngay trước ngày cắt máng tàu và giám sát đóng cont `40HQ`",
            "Báo cáo nghiệm thu `验货报告` + Yêu cầu khắc phục `8D CAPA` và Báo cáo giám sát kẹp chì container hoàn chỉnh",
            keywords=["capstone_zh3_nghiem_thu_aql", "xu_ly_fangong_8d_capa", "ho_so_giam_sat_dong_cont"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh3_d74_cap4_shipping_docs_form_e_clearance",
            "Capstone Ngày 4: Hoàn thiện Bộ Chứng từ `Invoice – Packing List – Telex B/L` & Kiểm duyệt `C/O Form E` Thông quan",
            "Đảm bảo nguyên tắc `单单一致`, chuẩn bị đầy đủ `申报要素`, phiếu an toàn `MSDS` và kiểm tra từng ô trên `C/O Form E` hưởng ưu đãi thuế ACFTA năm 2025–2026",
            "Trọn bộ hồ sơ thông quan nhập khẩu chính ngạch tuyến Thâm Quyến – Hải Phòng không một điểm sai lệch chứng từ",
            keywords=["capstone_zh3_bo_chung_tu_xnk", "kiem_duyet_co_form_e_2026", "thong_quan_hai_phong_telex"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
        make_day(
            "zh3_d75_cap5_omnichannel_launch_kpi_review",
            "Capstone Ngày 5: Kế hoạch Ra mắt Kênh TMĐT – Livestream & Họp Đánh giá `KPI` Quý với Đối tác Nhà máy",
            "Xây dựng kịch bản điểm bán cốt lõi `核心卖点`, kế hoạch tồn kho an toàn `安全库存` và biên bản họp tổng kết quý mở rộng hợp đồng độc quyền phân phối",
            "Bản kế hoạch thương mại hóa sản phẩm + Kịch bản họp đối tác chiến lược tổng kết vòng đời thương vụ",
            keywords=["capstone_zh3_ra_mat_tmdt", "hop_danh_gia_kpi_doi_tac", "mo_rong_doc_quyen_phan_phoi"],
            lesson_type="capstone",
            difficulty=4,
            archetype=ARCH,
        ),
    ],
    difficulty="advanced",
)

COURSE_SPEC = {
    "course_id": "zh3_trade_supply_chain_tech_mandarin",
    "title": "Khóa 3: Tiếng Trung Thương Mại, Chuỗi Cung Ứng – Logistics, TMĐT Xuyên Biên Giới & Công Nghệ Cao",
    "domain": "Tiếng Trung Thương Mại & Công Nghệ (Business Mandarin, OEM/ODM Supply Chain, Customs & Tech)",
    "archetype": ARCH,
    "category": "specialized",
    "prerequisites_courses": ["zh1_pinyin_radicals_hsk1_3"],
    "minutes_per_day": 60,
    "summary": (
        "Làm chủ toàn diện tiếng Trung thực chiến kiếm tiền ngoài đời thực: từ nghi thức thương trường, thư tín Email/WeChat, "
        "tìm nguồn hàng tận gốc 1688 & thẩm định nhà máy OEM/ODM, đàm phán giá/MOQ/Incoterms 2020/thanh toán T/T – L/C, "
        "kiểm định chất lượng QC AQL, vận tải biển–bộ–sắt & thủ tục hải quan C/O Form E, vận hành TMĐT xuyên biên giới/Livestream "
        "đến thuật ngữ công nghệ mũi nhọn (AI/LLM, Phần mềm, Bán dẫn SMT, Xe điện & Năng lượng mới)."
    ),
    "learning_outcomes": [
        "Độc lập tìm nguồn hàng, thẩm định nhà máy OEM/ODM và viết thư tín thương mại WeChat/Email chuẩn xác",
        "Đàm phán thành thạo báo giá, MOQ, điều kiện Incoterms 2020 (EXW/FOB/CIF/DDP) và thanh toán T/T, L/C, RMB xuyên biên giới",
        "Kiểm soát nghiệm thu chất lượng AQL, điều phối Forwarder đa phương thức và rà soát chứng từ hải quan C/O Form E",
        "Làm chủ thuật ngữ TMĐT xuyên biên giới, Livestream và tiếng Trung chuyên ngành AI, Phần mềm, Bán dẫn, Xe điện",
    ],
    "chapters": [
        make_chapter(
            "zh3_ch01_etiquette_sourcing_oem",
            "Chương 1: Nghi Thức Thương Vụ, Thư Tín WeChat/Email & Thẩm Định Nguồn Hàng Nhà Máy `OEM/ODM`",
            "Xây dựng phong thái giao dịch chuyên nghiệp và quy trình chọn lọc xưởng sản xuất tận gốc.",
            [U1_1, U1_2, U1_3],
        ),
        make_chapter(
            "zh3_ch02_negotiation_incoterms_payment",
            "Chương 2: Đàm Phán Giá Vốn, `MOQ`, Điều Kiện `Incoterms 2020` & Thanh Toán Quốc Tế `T/T – L/C`",
            "Tối ưu biên lợi nhuận và bảo vệ an toàn dòng tiền trong các hợp đồng ngoại thương Trung – Việt.",
            [U2_1, U2_2, U2_3],
        ),
        make_chapter(
            "zh3_ch03_qc_logistics_customs",
            "Chương 3: Kiểm Định Chất Lượng `QC/AQL`, Logistics Đa Phương Thức & Thủ Tục Hải Quan `C/O Form E`",
            "Khóa chặn rủi ro hàng lỗi, phí lưu cont và sai lệch chứng từ xuất nhập khẩu chính ngạch.",
            [U3_1, U3_2, U3_3],
        ),
        make_chapter(
            "zh3_ch04_cross_border_ecom_scm",
            "Chương 4: Thương Mại Điện Tử Xuyên Biên Giới (`跨境电商`), Livestream & Quản Trị Chuỗi Cung Ứng Số",
            "Vận hành mô hình bán lẻ hiện đại, kho ngoại quan và quản trị KPI hệ thống nhà cung cấp.",
            [U4_1, U4_2, U4_3],
        ),
        make_chapter(
            "zh3_ch05_high_tech_mandarin_capstone",
            "Chương 5: Tiếng Trung Công Nghệ Cao (AI, Phần Mềm, Bán Dẫn `SMT`, Xe Điện) & Đồ Án Thương Vụ Toàn Trình",
            "Làm chủ ngôn ngữ kỹ thuật các ngành công nghiệp mũi nhọn và hoàn thành đồ án ngoại thương từ A–Z.",
            [U5_1, U5_2, U5_3],
        ),
    ],
}
