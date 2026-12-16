"""Courses K11-K14 for Academy 16 (`a13_business_trends_wealth_v6`, track: `business_finance`)."""

from __future__ import annotations

from typing import Any

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter
from thuvien_giaotrinh_v6.academies.a13_business_trends_wealth_v6.business_courses_part1 import (
    _bunit,
    _cspec,
)

# ═══════════════════════════════════════════════════════════════════════════
# K11: Khởi Nghiệp & Tích Lũy Từ Con Số 0 (0đ → 50tr → 500tr → 5 Tỷ+) (45 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C11_SPEC = _cspec(
    "biz11_zero_to_five_billion_roadmap",
    "Khóa 11: Lộ Trình Khởi Nghiệp & Tích Lũy Tài Sản Từ Con Số 0 (`0đ → 50Tr → 500Tr → 5 Tỷ+`)",
    "core",
    ["biz02_side_hustle_income_stacking", "biz07_cashflow_pnl_owner_accounting", "biz10_four_tier_case_studies_crisis"],
    "Chiến lược vốn theo 4 nấc (0đ, 50tr, 500tr, 5 Tỷ+), Đòn bẩy hợp pháp 0-nợ xấu, Quỹ sinh tồn 6 tháng, Thoát bẫy vay nóng & Trật tự tái đầu tư tăng tốc",
    "Bản đồ hành động chi tiết bằng con số VNĐ thực tế cho người bắt đầu gần như tay trắng đi qua từng nấc thang vốn mà không đánh bạc tương lai bằng nợ xấu.",
    [
        make_chapter(
            "biz11_ch01_rungs_zero_to_500m",
            "Chương 1: Nấc 1 (0đ → 50 Triệu) & Nấc 2 (50 Triệu → 500 Triệu): Tích Lũy Nhờ Dịch Vụ, Quay Vòng Nhanh & Đòn Bẩy Không Nợ Lãi Cao (Day 1–23)",
            "Chứng minh bằng P&L cách đi từ túi rỗng lên 500 triệu vốn sạch mà không phải vay tín dụng đen hay thế chấp nhà cửa.",
            [
                _bunit(
                    "biz11_u01_rung1_zero_to_fifty_million",
                    "Nấc 1 (0đ → 50 Triệu): Bốn động cơ không cần vốn (Dịch vụ kỹ năng, Cộng tác hoa hồng, Gom đơn cọc trước, Micro-Digital)",
                    "Tạo dòng tiền mặt dương ngay tháng đầu tiên chỉ bằng sức lao động chất lượng cao, uy tín cá nhân và laptop/điện thoại sẵn có.",
                    [
                        ("biz11_d01_psychology_starting_at_zero", "Thực Tế Khi Bắt Đầu Ở Số 0: Thiếu Vốn Không Đáng Sợ Bằng Thiếu Kỹ Năng Bán Hàng & Thói Quen Nợ Xấu", "Phân tích thứ tự ưu tiên sống còn: (1) Có việc nuôi thân, (2) Cắt chi tiêu rò rỉ, (3) Dùng 0đ bán sức/kết nối để tích 50tr đầu", "Kế hoạch 90 ngày tích lũy 50 triệu đầu tiên bằng bảng thu–chi thực tế", ["khoi_nghiep_so_0", "tich_luy_50_trieu"], 1),
                        ("biz11_d02_four_zero_capital_engines", "Bốn Động Cơ Tạo 50 Triệu Đầu Tiên Với 0đ Vốn Hàng: Dịch Vụ Thực Địa – Môi Giới B2B – Gom Đơn Cọc – Sản Phẩm Số Ngách", "So sánh tốc độ về đích, độ khó tìm khách và yêu cầu tay nghề của từng động cơ ở Nấc 1", "Bảng chọn động cơ Nấc 1 phù hợp hồ sơ cá nhân hiện tại", ["4_dong_co_0_dong", "lua_chon_nac_1"], 1),
                        ("biz11_d03_personal_cash_discipline_rung1", "Kỷ Luật Tài Chính Nấc 1: Giữ Mức Chi Tiêu Tối Thiểu & Cấm Tuyệt Đối Rút 50 Triệu Đầu Đi Đổi Xe Hoặc Trả Góp Tiêu Sản", "Tính toán hiệu ứng lãi kép của vốn kinh doanh: 50 triệu quay vòng 15%/tháng khác xa 50 triệu nằm trong xe cộ", "Bảng so sánh tài sản ròng sau 24 tháng giữa Tái đầu tư vốn hàng vs Tiêu dùng nâng cấp", ["ky_luat_50_trieu", "tranh_tieu_san"], 1),
                        ("biz11_d04_collecting_deposits_ethically", "Nghệ Thuật Xin Tiền Cọc 30–50% Ngay Khi Chốt Đơn Dịch Vụ Hoặc Gia Công Nhỏ Để Không Bỏ Tiền Túi Mua Vật Tư", "Cách trình bày mốc bàn giao rõ ràng, biên nhận minh bạch để khách hàng B2B và cá nhân vui vẻ đặt cọc trước", "Mẫu báo giá 3 đợt thanh toán 40%–40%–20% dùng cho đơn hàng không cần vốn trước", ["thu_coc_30_50", "von_tu_khach_hang"], 1),
                        ("biz11_d05_barter_and_sweat_for_access", "Trao Đổi Kỹ Năng Lấy Mặt Bằng Chia Ca, Máy Móc Hoặc Kệ Trưng Bày (`Sweat & Skill Barter`) Khi Chưa Có Tiền Mặt", "Ví dụ: Chạy quản lý kênh bán cho tiệm có sẵn mặt bằng ban ngày để đổi lấy góc sử dụng thiết bị/quầy buổi chiều", "3 kịch bản đàm phán trao đổi năng lực không dùng tiền mặt ban đầu", ["barter_trao_doi", "muon_ha_tang"], 2),
                        ("biz11_d06_dodging_predatory_loans_and_mlm", "Tuyệt Đối Tránh 4 Cái Bẫy Đẩy Người Nghèo Vốn Xuống Âm Vô Cực: Tín Dụng Đen, Mở Quán All-In Bằng Thẻ Tín Dụng, Đánh Bạc Crypto Đòn Bẩy & Sàn Nhiệm Vụ", "Tính toán toán học lãi suất thực >36%/năm hoặc đòn bẩy 20x hủy diệt hoàn toàn cơ hội làm lại", "Bảng phân biệt Vốn Kinh Doanh Sạch vs Nợ Hủy Diệt Nấc 1", ["bay_vay_nong", "tranh_no_xau"], 2, "pitfalls_debug"),
                        ("biz11_d07_converting_first_customers_to_cases", "Đóng Gói 5 Đơn Hàng Đầu Thành Bằng Chứng Uy Tín Giúp Tăng Giá Bán Thêm 40% Ở Khách Hàng Thứ 6", "Chụp kết quả thực tế (được khách cho phép), xin lời nhận xét cụ thể bằng số liệu để nâng tầm vị thế", "Mẫu kịch bản xin phản hồi chuẩn và trình bày tăng giá hợp lý", ["nang_gia_tu_khach_cu", "xay_uy_tin_som"], 2),
                        ("biz11_d08_rung1_case_win_vs_fail", "Đối Chiếu Hai Người Tay Trắng: Người A Dùng 2 Triệu Dụng Cụ Vệ Sinh Lên 80 Triệu Sau 8 Tháng vs Người B Vay 150 Triệu Mở Shop Thời Trang Đóng Cửa Nợ Nần", "So sánh tỷ lệ rủi ro, chi phí cố định hàng tháng và tốc độ thu hồi từng đồng vốn", "Bảng P&L 8 tháng của hai xuất phát điểm tay trắng khác lựa chọn", ["case_tay_trang", "thang_vs_thua_nac_1"], 2),
                        ("biz11_d09_hitting_first_50m_milestone", "Nghiệm Thu Cột Mốc `50 Triệu Sạch` Đầu Tiên: Chia Tách Quỹ Dự Phòng Cá Nhân & Quỹ Vốn Lưu Động Riêng", "Dù đã có 50 triệu, giữ tối thiểu 20 triệu làm lớp đệm sinh tồn để không bị ép bán tháo lúc gặp tuần ế khách", "Sơ đồ phân chia 50 triệu đầu tiên (20tr Đệm sinh tồn + 30tr Vốn quay vòng)", ["cot_moc_50_trieu", "chia_quy_an_toan"], 2),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz11_u02_rung2_50m_to_500m",
                    "Nấc 2 (50 Triệu → 500 Triệu): Tối ưu tốc độ quay vòng vốn hàng, Gom sỉ ngách biên cao & Tái đầu tư kép",
                    "Chuyển hóa cục vốn 50–100 triệu qua nhiều vòng quay biên gộp cao để chạm ngưỡng 500 triệu vốn hoạt động bền vững.",
                    [
                        ("biz11_d10_velocity_of_capital_math", "Bí Mật Nhân Vốn Ở Nấc 2 — Tốc Độ Quay Vòng Vốn (`Capital Velocity`): Vốn 50Tr Quay 12 Vòng/Năm Lãi 15% Thắng Đứt Vốn 50Tr Quay 2 Vòng Lãi 35%!", "Tính công thức lãi kép trên vốn lưu động: 15% x 12 vòng > 35% x 2 vòng rất nhiều kèm rủi ro tồn kho thấp hơn hẳn", "Bảng mô phỏng tăng trưởng cục vốn 50 triệu sau 12 tháng theo 4 tốc độ quay vòng khác nhau", ["toc_do_quay_von", "lai_kep_von_hang"], 2),
                        ("biz11_d11_building_supplier_credit_trust", "Mở Khóa Đòn Bẩy Đẹp Nhất Nấc 2: Lấy Hàng Công Nợ 15–30 Ngày Từ Nhà Cung Cấp Bằng Lịch Sử Thanh Toán Đúng Giờ", "Biến 50 triệu tiền mặt kết hợp 50 triệu hạn mức hàng gối đầu để vận hành sức mua 100 triệu hoàn toàn không lãi suất", "Chiến thuật 4 bước xây tín dụng với 2 nhà cung cấp chiến lược trong 90 ngày", ["tin_dung_nha_cung_cap", "don_bay_0_lai"], 2),
                        ("biz11_d12_picking_high_turn_high_margin_skus", "Chọn Nhóm Sản Phẩm Nấc 2: Giá Vốn Dưới 300k/Đơn Vị, Không Hỏng Nhanh, Tái Mua Mỗi 30–60 Ngày & Biên Gộp ≥ 40%", "Loại bỏ các mặt hàng cồng kềnh dễ vỡ hoặc chu kỳ 5 năm mua 1 lần ở giai đoạn vốn mỏng 50–300 triệu", "Bộ lọc 6 tiêu chí chọn sản phẩm thương mại lý tưởng cho vốn 50–300 triệu", ["chon_hang_nac_2", "bien_40_quay_nhanh"], 2),
                        ("biz11_d13_reinvesting_via_better_channels", "Dùng Lãi Tháng 1–6 Mua Kênh Phân Phối Bền Vững (Website/Zalo OA/Điểm Giao Nhận Phụ) Thay Vì Đốt Hết Vào Đấu Giá Quảng Cáo Đắt Đỏ", "Chuyển lãi từng quý thành tài sản lưu lượng sở hữu riêng để CAC giảm dần qua từng năm", "Kế hoạch tái đầu tư 30% lợi nhuận ròng vào tài sản khách hàng lặp lại", ["tai_dau_tu_kenh_rieng", "giam_dan_cac"], 2),
                        ("biz11_d14_first_parttime_helper_leverage", "Giải Phóng Đôi Tay Ở Mốc Vốn 150 Triệu: Thuê Cộng Tác Viên Đóng Gói / Giao Việc Theo Đơn Để Chủ Tập Trung Tìm Đầu Ra Sỉ", "Tính ngưỡng lợi nhuận ròng cho phép chi 4–6 triệu thuê hỗ trợ theo giờ mà tổng lãi tăng gấp rưỡi", "Bảng tính điểm giao cắt năng suất khi thuê nhân sự bán thời gian đầu tiên", ["thue_ctv_nac_2", "nhan_cong_suat"], 2),
                        ("biz11_d15_adding_b2b_wholesale_accounts", "Cách Bán Sỉ Cho 10 Cửa Hàng / Văn Phòng Địa Phương Để Ổn Định Đầu Ra Nền Bên Cạnh Bán Lẻ", "Thiết kế bảng giá sỉ bậc thang (5 – 20 – 50 bộ) để vẫn giữ biên gộp >22% mà bán trôi lô hàng lớn", "Chính sách giá sỉ 3 bậc kèm điều kiện thanh toán tiền ngay hoặc gối 1 đơn", ["ban_si_b2b", "gia_si_bac_thang"], 3),
                        ("biz11_d16_traps_at_200m_milestone", "Bẫy Vốn 200 Triệu: Nhập Đủ Thứ Dàn Trải (`Style Drift`), Cho Khách Quen Nợ Dài & Vội Thuê Cửa Hàng Lớn Mặt Phố", "Nhận diện lý do nhiều người lên 200–300 triệu rất nhanh rồi lại mất sạch về mo chỉ sau 1 quyết định mở showroom", "Danh sách 5 quyết định cấm làm ở ngưỡng vốn dưới 500 triệu", ["bay_moc_200_trieu", "style_drift"], 3, "pitfalls_debug"),
                        ("biz11_d17_legal_upgrade_at_rung2", "Chuẩn Hóa Hộ Kinh Doanh Có Hóa Đơn Điện Tử & Sổ Sách Rạch Ròi Khi Doanh Thu Tiến Tới Ngưỡng Luật VN 2025–2026", "Chuyển từ chuyển khoản cá nhân lộn xộn sang tài khoản kinh doanh riêng biệt để đủ điều kiện bán vào công ty và sàn", "Lộ trình nâng cấp tài khoản – hóa đơn – thuế sạch cho cột mốc 200–500 triệu", ["chuan_hoa_hkd_2026", "tai_khoan_rieng"], 3),
                        ("biz11_d18_ai_leverage_solo_scale", "Dùng Hệ Thống AI & Tự Động Hóa Nhẹ Ở Nấc 2 Để Một Người + 1 Trợ Lý Vận Hành Doanh Thu 300–500Tr/Tháng", "Tự động phân loại yêu cầu khách hàng, soạn báo giá chuẩn theo mẫu và theo dõi đơn tồn kho chậm trên bảng quản trị gọn", "Bộ 4 quy trình tự động hóa chi phí thấp cho doanh nghiệp siêu nhỏ", ["ai_don_bay_nac_2", "van_hanh_gon"], 3),
                        ("biz11_d19_compounding_profit_ledger", "Bảng Sổ Cái Tái Đầu Tư Kép Từ 50Tr Lên 500Tr Trong 18–30 Tháng Bằng Giữ Lại 75% Lợi Nhuận Sau Thuế", "Mô phỏng từng quý tăng vốn quay vòng, lợi nhuận ròng, quỹ dự phòng và ngày hoàn tất cột mốc 500 triệu", "Bảng mô phỏng tài chính 8 quý từ 50tr → 500tr (có kịch bản tháng chậm)", ["so_cai_50_len_500", "tai_dau_tu_75"], 3),
                        ("biz11_d20_case_win_lose_rung2", "Đối Chiếu Ca Nấc 2: Đội Bán Vật Tư Tiêu Hao B2B Lên 600Tr Trong 20 Tháng vs Chủ Shop Đổ Toàn Bộ 300Tr Lãi Vào Sửa Cửa Hàng Đẹp Phá Sản", "Tách rạch ròi tài sản sinh dòng tiền với chi phí trang trí không tăng sức mua lặp lại", "Bảng P&L đối chiếu hai quyết định phân bổ 300 triệu lợi nhuận năm đầu", ["case_nac_2", "thang_vs_thua_500tr"], 3),
                        ("biz11_d21_protecting_capital_halfway", "Nguyên Tắc 'Khóa Vốn Gốc' (`Ring-Fencing`) Khi Chạm 500 Triệu: Rút 100–150Tr Sang Tài Sản Thanh Khoản An Toàn Không Cho Kinh Doanh Đụng Tới", "Bảo đảm dù mô hình hiện tại gặp sự cố lớn, bạn không bao giờ bị đẩy lùi về lại con số 0", "Quy tắc khóa két an toàn khi vượt cột mốc 500 triệu vốn lưu động", ["khoa_von_goc", "khong_quay_ve_0"], 3),
                        ("biz11_d22_review_rungs_1_and_2", "Ôn Tập Nấc 1 & Nấc 2 (`0đ → 50Tr → 500Tr`): Động Cơ Không Vốn, Quay Vòng Nhanh & Đòn Bẩy DPO Sạch", "Kiểm chứng lại toàn bộ con đường tích lũy vốn ban đầu không vay lãi cao", "Bản đồ hành trình 0đ → 500 triệu trên 1 trang kèm chốt kiểm từng mốc", ["review", "tong_on_0_den_500tr"], 3, "review"),
                        ("biz11_d23_transition_mindset_to_5b", "Thay Đổi Tư Duy Trước Khi Bước Lên Nấc 3 (`500Tr → 5 Tỷ`): Từ 'Tự Làm Giỏi' Sang 'Xây Hệ Thống Nhân Bản & Đứng Đầu Ngách'", "Vì sao kỹ năng đưa bạn lên 500 triệu (tự chốt từng đơn, tự gói hàng) sẽ trói chân bạn ở ngưỡng 500 triệu nếu không đổi cách làm", "Bảng đối chiếu 6 thói quen cần bỏ khi vượt qua mức vốn 500 triệu", ["chuyen_tu_duy_nac_3", "500tr_len_5_ty"], 3),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz11_ch02_rungs_500m_to_5b_plus_and_capstone",
            "Chương 2: Nấc 3 (500Tr → 5 Tỷ) & Nấc 4 (>5 Tỷ+): Hệ Thống Hóa, Đòn Bẩy Ngân Hàng Chuẩn & Capstone 4 Nấc Vốn (Day 24–45)",
            "Chuyển từ kinh doanh cá nhân lên doanh nghiệp có bộ máy, có hợp đồng B2B lớn, dùng vốn ngân hàng an toàn và tích lũy tài sản triệu đô bền vững.",
            [
                _bunit(
                    "biz11_u03_rungs3_and_4_500m_to_5b_plus",
                    "Nấc 3 (500Tr → 5 Tỷ): Chuyển đổi lên Công ty, Vốn ngân hàng chuẩn, Đặt OEM nhãn riêng & Nấc 4 (>5 Tỷ+): Hệ sinh thái đa trụ & Bảo toàn gia sản",
                    "Xây doanh nghiệp chạy bằng quy trình, nắm thương hiệu riêng và phân tách tài sản kinh doanh khỏi tài sản gia đình.",
                    [
                        ("biz11_d24_rung3_oem_private_label", "Đòn Bẩy Nấc 3 (`500Tr → 2 Tỷ`): Chuyển Từ Bán Hàng Có Sẵn Cạnh Tranh Giá Sang Đặt Xưởng Làm Nhãn Riêng (`OEM / ODM`) Tăng Biên Lãi Lên 55%", "Kiểm soát thiết kế, bao bì, chống bán phá giá trên sàn và xây quyền lực thương hiệu riêng với MOQ hợp lý", "Bảng P&L chuyển đổi từ làm đại lý phân phối biên 22% sang đặt OEM nhãn riêng biên 52%", ["dat_oem_nhan_rieng", "nang_bien_nac_3"], 3),
                        ("biz11_d25_rung3_company_entity_and_team", "Lập Công Ty TNHH Chuẩn Sổ Sách (TT133/TT200 2025–2026) Để Ký Hợp Đồng B2B Giá Trị Lớn & Tuyển Đội 5–12 Người", "Xử lý bài toán tư cách pháp nhân, xuất hóa đơn GTGT đầy đủ và phân chia công việc theo SOP rõ ràng", "Lộ trình chuyển đổi lên Công ty TNHH chuẩn bị đầy đủ kế toán thuế và 3 phòng ban mỏng", ["len_cong_ty_2026", "ky_hop_dong_lon"], 3),
                        ("biz11_d26_rung3_safe_bank_leverage", "Sử Dụng Đòn Bẩy Vốn Lưu Động Ngân Hàng An Toàn Ở Nấc 3: Chỉ Vay Tài Trợ Đơn Hàng Đã Có Hợp Đồng & DSCR ≥ 1.5x", "Khác biệt giữa vay mua tài sản cố định rủi ro cao với vay ngắn hạn xoay vòng đơn hàng có biên gộp lớn hơn 3 lần lãi suất", "Bảng tính mức vay an toàn tối đa theo dòng tiền hàng quý (Debt Ceiling Formula)", ["don_bay_ngan_hang_an_toan", "gioi_han_no"], 3),
                        ("biz11_d27_rung3_second_profit_engine", "Mở Động Cơ Lợi Nhuận Thứ Hai Trên Cùng Tệp Khách Cũ (`Cross-Sell & Recurring`) Khi Vốn Chạm 1–3 Tỷ", "Giảm phụ thuộc 1 mặt hàng duy nhất bằng cách bổ sung vật tư tiêu hao hoặc gói dịch vụ bảo trì hậu mãi", "Kế hoạch nâng giá trị vòng đời khách hàng (LTV) thêm 80% trên tệp khách hiện hữu", ["dong_co_thu_hai", "tang_ltv_nac_3"], 4),
                        ("biz11_d28_rung3_deadly_expansion_traps", "Bẫy Chết Người Ở Ngưỡng 2–3 Tỷ: Đầu Tư Văn Phòng Hào Nhoáng, Mua Xe Công Ty Trả Góp Quá Sớm & Đa Ngành Lộn Xộn", "Cách giữ văn hóa tiết kiệm định phí kiểu công ty nhỏ ngay cả khi doanh thu đã đạt 1–2 tỷ/tháng", "Danh sách 6 khoản chi sĩ diện từng kéo sập nhiều doanh nghiệp vừa chạm mốc 2 tỷ", ["bay_si_dien_2_ty", "chong_da_nganh_som"], 4, "pitfalls_debug"),
                        ("biz11_d29_rung4_five_billion_plus_architecture", "Nấc 4 (`> 5 Tỷ+`): Kiến Trúc Hai Tầng — Doanh Nghiệp Tạo Dòng Tiền + Quỹ Tích Lũy Tài Sản Độc Lập (`Wealth Bucket`)", "Tách biệt 100% rủi ro pháp lý và thương mại của công ty đang chạy khỏi khối tài sản dự phòng & đầu tư của gia đình", "Sơ đồ hai túi tiền tách rời: Quỹ Vận Hành Tối Ưu vs Quỹ Tài Sản Bền Vững", ["kien_truc_5_ty", "tach_rui_ro_gia_san"], 4),
                        ("biz11_d30_rung4_delegated_ceo_gm_incentives", "Tìm & Giữ Quản Lý Điều Hành Cấp Cao (`GM`) Ở Nấc 4: Thưởng Theo Tăng Trưởng `EBITDA` Thuần & Tiền Mặt Thực Về", "Thiết kế hợp đồng đãi ngộ trung hạn 3 năm cho người vận hành thay mặt chủ quản lý hàng ngày", "Cấu trúc KPI và thưởng EBITDA 3 năm cho vị trí Giám đốc vận hành SME", ["thue_gm_dieu_hanh", "thuong_ebitda"], 4),
                        ("biz11_d31_rung4_buying_bolt_on_assets", "Tăng Tốc Ở Nấc 4 Bằng Mua Lại Tiệm/Xưởng Bổ Trợ Hoặc Bản Quyền/Nguồn Cung Độc Chiếm Hợp Pháp", "Thay vì cạnh tranh mệt mỏi, dùng dòng tiền thặng dư mua đứt kênh phân phối hoặc nhà cung cấp đầu nguồn bị kẹt kế thừa", "Quy trình thẩm định thương vụ Bolt-on quy mô 1–3 tỷ VNĐ", ["mua_bo_tro_nac_4", "tang_toc_vo_co"], 4),
                        ("biz11_d32_rung4_diversifying_currency_markets", "Đa Dạng Hóa Nguồn Thu Ở Nấc 4: Bổ Sung Một Luồng Xuất Khẩu Hoặc Doanh Thu Ngoại Tệ Để Cân Bằng Rủi Ro Nội Địa", "Tránh 100% tài sản và doanh thu nằm trong duy nhất một thành phố hay một mùa vụ tiêu dùng", "Mô hình phân bổ 70% nội địa chắc chắn + 30% mở rộng xuất khẩu hoặc kênh số xuyên biên giới", ["da_dang_hoa_ngoai_te", "can_bang_vi_mo"], 4),
                        ("biz11_d33_personal_wealth_preservation", "Nghệ Thuật Không Bao Giờ Phải Làm Lại Từ Số 0: Bảo Hiểm Trách Nhiệm, Pháp Lý Sạch & Không Bảo Lãnh Vay Cá Nhân Cho Kèo Rủi Ro Cao", "Một chữ ký bảo lãnh sai cho đối tác có thể cuốn bay thành quả 10 năm gây dựng", "Bộ 5 nguyên tắc phòng vệ tài sản gia đình khi làm doanh nhân quy mô lớn", ["bao_ve_gia_san", "cam_bao_lanh_au"], 4),
                        ("biz11_d34_case_win_zero_to_five_billion", "Case Thực Chứng Hành Trình 5 Năm Từ 0đ Lên Doanh Nghiệp Vốn Hóa 5+ Tỷ: Làm Thuê Tích Vốn → Dịch Vụ B2B → Xưởng OEM Nhãn Riêng", "Theo dõi P&L 5 năm qua từng cột mốc chuyển tầng vốn, đội ngũ và kênh bán", "Bảng tổng kết P&L 5 năm theo 4 nấc thang từ 0đ đến trên 5 tỷ", ["case_0_len_5_ty", "lo_trinh_5_nam"], 4),
                        ("biz11_d35_k11_full_review", "Ôn Tập Tổng Hợp Khóa 11: Bản Đồ 4 Nấc Vốn (`0đ → 50Tr → 500Tr → 5 Tỷ+`) & Bộ Quy Tắc An Toàn Vốn Mỗi Nấc", "Nắm chắc ở mỗi mức vốn được làm gì, cấm làm gì và khi nào đủ điều kiện lên nấc tiếp theo", "Bảng ma trận 4 Nấc Vốn × (Động Cơ – Định Phí Tối Đa – Đòn Bẩy Cho Phép – Hàng Rào Khóa Vốn)", ["review", "tong_on_khoa_11"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz11_u04_zero_to_wealth_capstone",
                    "Capstone Khóa 11: Xây Bản Đồ Tài Chính Cá Nhân Hóa 36–60 Tháng Từ Số Vốn Hiện Có Của Bạn",
                    "Thiết kế lộ trình từng tháng đi từ nấc hiện tại (dù đang là 0đ hay 50–500tr) lên nấc vốn cao hơn kèm con số cụ thể.",
                    [
                        ("biz11_d36_k11_cap1_starting_baseline", "Capstone Khóa 11 (1/10): Kiểm Toán Trung Thực Xuất Phát Điểm Hiện Tại (Vốn Sạch – Nợ – Chi Tiêu Tháng – Kỹ Năng Kiếm Tiền)", "Xác định chính xác bạn đang đứng ở Nấc 1, Nấc 2 hay Nấc 3 cùng thời gian dự trữ sinh tồn", "Báo cáo Baseline Tài Chính Cá Nhân trung thực 1 trang", ["capstone", "kiem_toan_xuat_phat_k11"], 3, "capstone"),
                        ("biz11_d37_k11_cap2_rung1_cash_engine", "Capstone Khóa 11 (2/10): Chọn & Đóng Gói Động Cơ Không Vốn (`0đ`) Hoặc Side Hustle Tạo 10–25Tr/Tháng Đầu Tiên", "Xác định đối tượng khách mua ngay, kịch bản chốt đơn đặt cọc và chi phí cố định bằng 0", "Kế hoạch hành động 90 ngày vượt ngưỡng 50 triệu vốn sạch đầu tiên", ["capstone", "dong_co_nac_1_k11"], 4, "capstone"),
                        ("biz11_d38_k11_cap3_debt_elimination", "Capstone Khóa 11 (3/10): Phương Án Xử Lý Nợ Tiêu Dùng Lãi Cao (Nếu Có) & Dựng Quỹ Dự Phòng Sinh Tồn 6 Tháng", "Dùng dòng tiền phụ xóa dứt điểm nợ xấu trước khi bỏ vốn mở rộng hàng tồn kho", "Lịch trình sạch nợ và đóng băng Quỹ Sinh Tồn 6 tháng", ["capstone", "sach_no_du_phong_k11"], 4, "capstone"),
                        ("biz11_d39_k11_cap4_capital_velocity", "Capstone Khóa 11 (4/10): Thiết Kế Mô Hình Quay Vòng Vốn Nấc 2 (`50Tr → 500Tr`) Với Chu Kỳ Quay Dưới 30 Ngày", "Chọn SKU/dịch vụ biên gộp ≥35%, vòng quay nhanh và xây uy tín để mở hạn mức công nợ DPO nhà cung cấp", "Bảng tính lãi kép quay vòng vốn 12 tháng lên cột mốc 500 triệu", ["capstone", "quay_vong_nac_2_k11"], 4, "capstone"),
                        ("biz11_d40_k11_cap5_ring_fence_rule", "Capstone Khóa 11 (5/10): Thiết Lập Luật Khóa Vốn Gốc (`Ring-Fencing`) Tại Mốc 100Tr – 500Tr – 2 Tỷ", "Quy định tỷ lệ trích rút tự động sang tài sản thanh khoản an toàn mỗi khi vượt từng ngưỡng", "Quy tắc khóa két tài sản cá nhân 4 tầng chống quay lại vạch xuất phát", ["capstone", "khoa_von_k11"], 4, "capstone"),
                        ("biz11_d41_k11_cap6_oem_or_b2b_leap", "Capstone Khóa 11 (6/10): Thiết Kế Cú Nhảy Lên Nấc 3 (`500Tr → 5 Tỷ`) Bằng Nhãn Riêng OEM Hoặc Hợp Đồng B2B Dài Hạn", "Xác định cách thoát khỏi cạnh tranh giá sản phẩm phổ thông để sở hữu biên gộp bền 45%+", "Phương án nâng cấp pháp nhân công ty (TT133/TT200 2026) và nhãn riêng", ["capstone", "cu_nhay_nac_3_k11"], 4, "capstone"),
                        ("biz11_d42_k11_cap7_safe_leverage_policy", "Capstone Khóa 11 (7/10): Viết Quy Chế Vay Vốn Ngân Hàng An Toàn (Trần Nợ, DSCR ≥ 1.5x, Chỉ Tài Trợ Đơn Hàng Đã Ký)", "Cài sẵn chốt chặn không vay ngắn hạn đầu tư dài hạn hoặc đánh cược đòn bẩy vào tài sản biến động mạnh", "Quy chế sử dụng đòn bẩy nợ sạch cho giai đoạn tăng tốc", ["capstone", "quy_che_vay_k11"], 4, "capstone"),
                        ("biz11_d43_k11_cap8_wealth_bucket_split", "Capstone Khóa 11 (8/10): Thiết Kế Kiến Trúc Hai Túi Tiền Nấc 4 (Doanh Nghiệp Vận Hành vs Quỹ Gia Sản Độc Lập)", "Đảm bảo lợi nhuận kinh doanh được chuyển hóa đều đặn sang tài sản tạo dòng tiền bền vững bên ngoài", "Sơ đồ luồng chảy lợi nhuận sau thuế từ công ty sang Quỹ Tài Sản", ["capstone", "hai_tui_tien_k11"], 4, "capstone"),
                        ("biz11_d44_k11_cap9_monthly_milestone_table", "Capstone Khóa 11 (9/10): Lập Bảng Theo Dõi Cột Mốc Tài Sản Ròng Theo Từng Quý Trong 36 Tháng Tới", "Gắn chỉ tiêu Doanh số – Biên Ròng – Vốn Lưu Động – Quỹ An Toàn cho đủ 12 quý liên tiếp", "Bảng Milestone 36 tháng với ngưỡng kiểm tra xanh/đỏ hàng quý", ["capstone", "bang_36_thang_k11"], 4, "capstone"),
                        ("biz11_d45_k11_cap10_signoff", "Capstone Khóa 11 (10/10): Chốt Kế Hoạch Tích Lũy Vốn 4 Tầng (`0đ → 5 Tỷ+`) & Bộ Khóa Rủi Ro Gia Sản", "Kiểm tra tính nhất quán giữa năng lực cá nhân, vốn xuất phát và tốc độ tích lũy thực tế", "Hồ sơ Lộ trình Vốn 0đ → 5 Tỷ+ Khóa 11 hoàn chỉnh", ["capstone", "ke_hoach_bon_tang_k11"], 3, "capstone"),
                    ],
                    diff="advanced",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K12: Bản Đồ "Kinh Doanh Buôn Bán Gì?" — Phân Tích P&L 14 Nhóm Ngành Thực Chiến (60 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C12_SPEC = _cspec(
    "biz12_fourteen_industries_pnl_atlas",
    "Khóa 12: Bản Đồ 'Kinh Doanh Buôn Bán Gì?' — Phân Tích P&L, Vốn Mở & Điểm Hòa Vốn 14 Nhóm Ngành Thời Nay",
    "core",
    ["biz07_cashflow_pnl_owner_accounting", "biz11_zero_to_five_billion_roadmap"],
    "Phân tích tài chính 14 nhóm ngành kinh doanh thời 2026: F&B tinh gọn, Tạp hóa/FMCG, Buôn sỉ OEM/B2B, Xuất nhập khẩu Trung–Việt, TMĐT Shopee/TikTok, Nông sản, Sửa chữa, Xưởng nhỏ, Giáo dục & Số, Dịch vụ B2B, Lưu trú, Y tế/Thú cưng, Micro-SaaS/AI/Game, Đại lý vùng",
    "Giải đáp thẳng câu hỏi 'Có X triệu nên kinh doanh buôn bán gì?': mổ xẻ từng đồng vốn mở, biên gộp, chi phí ẩn, rủi ro chết yểu và bảng P&L thật của 14 ngành tại Việt Nam 2025–2026.",
    [
        make_chapter(
            "biz12_ch01_food_retail_wholesale_import_ecom",
            "Chương 1: Ngành 1–5 — F&B Tinh Gọn, Bán Lẻ FMCG, Buôn Sỉ B2B, Xuất Nhập Khẩu Trung–Việt & TMĐT Sàn/Livestream (Day 1–14)",
            "Soi thấu từng khoản chi phí thật của 5 nhóm ngành bán hàng vật lý thu hút nhiều người khởi nghiệp nhất tại Việt Nam.",
            [
                _bunit(
                    "biz12_u01_fnb_retail_wholesale",
                    "Ngành 1 (F&B tinh gọn/Cloud Kitchen), Ngành 2 (Tạp hóa/Mini-mart) & Ngành 3 (Buôn sỉ OEM/Thương mại B2B)",
                    "Hiểu rõ biên gộp cao nhưng định phí nặng của F&B đối lập với biên mỏng quay vòng nhanh của FMCG và buôn sỉ B2B.",
                    [
                        ("biz12_d01_ind01_fnb_kiosk_cloud_kitchen", "Ngành #1 — F&B Tinh Gọn & Cloud Kitchen (Vốn 60–250Tr): Cấu Trúc Cost Nguyên Liệu 28–35%, Mặt Bằng ≤ 12% & Món Mồi Kéo Lãi", "Tính toán tại sao quán 10 món tinh gọn chế biến dưới 3 phút lại dễ hòa vốn gấp 3 quán menu 60 món", "Bảng P&L thật tháng của 1 bếp mang đi/giao tận nơi đạt doanh thu 180 triệu/tháng", ["nganh_fnb_tinh_gon", "pnl_cloud_kitchen"], 1),
                        ("biz12_d02_ind01_fnb_death_traps", "Ngành #1 (Cạm Bẫy F&B): Tiền Hủy Hàng Tươi Sống, Hoa Hồng App Giao Đồ Ăn 25–30% & Nhân Sự Giờ Cao Điểm", "Cách định giá kênh App giao đồ ăn cao hơn bán trực tiếp đúng phần hoa hồng app và cắt giờ rảnh nhân sự", "Bài tập tái cân đối giá menu tại quán vs trên App giao đồ ăn 2026", ["bay_app_giao_do_an", "hao_hut_fnb"], 1, "pitfalls_debug"),
                        ("biz12_d03_ind02_minimart_fmcg_economics", "Ngành #2 — Tạp Hóa Hiện Đại & Mini-Mart Khu Dân Cư (Vốn 250–700Tr): Biên Gộp Mỏng 12–18% Nhưng Sống Nhờ Quay Vòng 15 Ngày", "Nghệ thuật phân bổ kệ giữa Hàng Kéo Khách biên 8% (sữa, bia, gạo) và Hàng Hái Ra Tiền biên 25–35% (gia vị, đồ khô, tiện ích)", "Bảng P&L mini-mart 60m² khu chung cư: cân đối hao hụt, hết hạn và tiền điện tủ mát", ["nganh_mini_mart", "co_cau_ke_fmcg"], 1),
                        ("biz12_d04_ind02_fmcg_loyalty_and_shrinkage", "Ngành #2 (Mẹo Thắng Chuỗi): Giao Tận Cửa Chung Cư Trong 15 Phút & Giảm Hao Hụt Mất Cắp/Quá Đát Dưới 0.5%", "Quản lý mã hàng cận đát theo nguyên tắc nhập trước xuất trước và thanh lý giảm giá tự động trước hạn 30 ngày", "Quy trình kiểm đát hàng tuần và chiến dịch giữ 300 hộ chung cư mua lặp lại hàng tuần", ["chong_qua_dat", "tap_hoa_chung_cu"], 2),
                        ("biz12_d05_ind03_b2b_wholesale_oem", "Ngành #3 — Buôn Sỉ Thương Mại B2B & Hàng Đặt Nhà Máy (`OEM`): Ít Khách Nhưng Giá Trị Đơn Lớn & Tái Đặt Đều", "Cung cấp bao bì, đồng phục, vật tư tiêu hao văn phòng/nhà hàng/xưởng thay vì giành giật từng đơn lẻ ngoài phố", "Bảng P&L đại lý phân phối B2B phục vụ 35 nhà hàng/xưởng đạt doanh thu 450 triệu/tháng", ["buon_si_b2b", "vat_tu_tieu_hao"], 2),
                        ("biz12_d06_ind03_b2b_credit_risk_guard", "Ngành #3 (Kiểm Soát Rủi Ro B2B): Phá Độc Quyền Xưởng Gia Công & Không Để Khách Sỉ Nợ Vượt Quá 1 Lô Hàng", "Áp dụng gối đầu tối đa 1 đơn cũ trả xong mới giao đơn mới (hoặc đặt cọc 50% với đơn OEM theo yêu cầu riêng)", "Hợp đồng khung bán sỉ B2B kèm điều khoản cọc hàng đặt riêng", ["rui_ro_ban_si", "goi_dau_cong_no"], 2),
                        ("biz12_d07_compare_fnb_fmcg_b2b", "Đối Chiếu Trực Diện 3 Ngành Đầu: F&B (Nhanh Nổi Nhanh Tàn) vs Mini-Mart (Ổn Định Nặng Vốn) vs Sỉ B2B (Ít Ồn Ào Bền Vững)", "Chọn đúng ngành theo tính cách chịu áp lực dịch vụ khách lẻ hay kiên nhẫn chăm tệp doanh nghiệp", "Bảng đối chiếu 6 chỉ tiêu tài chính giữa Ngành #1, #2 và #3", ["so_sanh_fnb_fmcg_b2b", "chon_nganh_phu_hop"], 2),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz12_u02_import_export_and_ecommerce",
                    "Ngành 4 (Xuất nhập khẩu chính ngạch & nguồn hàng Trung–Việt) & Ngành 5 (TMĐT Shopee/TikTok/Livestream đủ thuế & phí 2026)",
                    "Tính hết mọi chi phí ẩn về kho Việt Nam và chi phí bán hàng trên sàn để không bị doanh thu lớn làm hoa mắt.",
                    [
                        ("biz12_d08_ind04_import_sourcing_china_vn", "Ngành #4 — Nhập Hàng Trung Quốc / Khu Vực (`1688`, Hội Chợ Canton, Xưởng Thâm Quyến – Nghĩa Ô) & Tính Giá Đáp Kho (`Landed Cost`)", "Tính đủ: Giá EXW + Cước nội địa + Vận chuyển biên + Bảo hiểm + Thuế nhập khẩu/GTGT + Tỷ lệ hàng lỗi trước khi định giá bán", "Bảng tính Landed Cost hoàn chỉnh cho 1 lô hàng gia dụng thông minh 150 triệu VNĐ", ["nhap_hang_trung_viet", "landed_cost"], 2),
                        ("biz12_d09_ind04_official_vs_gray_import_2026", "Ngành #4 (Bắt Buộc 2025–2026): Rủi Ro Chết Người Của Hàng Tiểu Ngạch Không Hóa Đơn & Lộ Trình Chuyển Sang Nhập Chính Ngạch Ghép Container (`LCL`)", "Khi thuế tăng cường truy xuất đầu vào hợp lệ, hàng không tờ khai hải quan không thể bán vào B2B hay xuất hóa đơn sàn TMĐT", "So sánh chi phí và rủi ro pháp lý giữa LCL chính ngạch vs hàng tiểu ngạch không chứng từ", ["chinh_ngach_2026", "nhap_khau_lcl"], 2, "pitfalls_debug"),
                        ("biz12_d10_ind04_export_niche_crafts_ag", "Ngành #4 (Chiều Xuất Khẩu): Đưa Hàng Thủ Công, Phụ Kiện Gỗ/Mây Tre Hoặc Nông Sản Chế Biến Ra Thị Trường Ngoại Qua B2B / Amazon / Etsy", "Nắm chuẩn kiểm dịch, đóng gói chống ẩm container và thanh toán quốc tế an toàn (T/T cọc 30% + L/C hoặc nền tảng bảo lãnh)", "Bản đồ quy trình xuất khẩu lô thử LCL đầu tiên trị giá 5.000–10.000 USD", ["xuat_khau_ngach", "thanh_toan_quoc_te"], 3),
                        ("biz12_d11_ind05_ecommerce_full_cost_2026", "Ngành #5 — E-Commerce Shopee / TikTok Shop Năm 2026: Công Thức Định Giá Đủ Phí Sàn + Voucher + Ads + Hoàn Đơn + Thuế", "Quy tắc hệ số nhân thực tế: để lãi ròng 15% trên sàn cạnh tranh, giá bán thường phải bằng 2.2x đến 2.8x giá vốn đáp kho!", "Bảng P&L chuẩn cho 1.000 đơn hàng TMĐT/tháng (giá bán 250k, tính từng đồng phí sàn & thuế)", ["tmdt_shopee_tiktok_2026", "cong_thuc_gia_san"], 2),
                        ("biz12_d12_ind05_livestream_kol_unit_math", "Ngành #5 (Livestream & Booking KOC): Khi Nào Thuê KOC Có Lãi Và Khi Nào Phí Cố Định + Hoa Hồng + Bom Hàng Nuốt Trọn Lợi Nhuận?", "Tính bài toán đòn bẩy: dùng sản phẩm mồi huề vốn kéo lưu lượng rồi bán kèm combo 2–3 món biên 55%", "Bảng tính điểm hòa vốn 1 phiên live tự chạy vs thuê KOC bán hoa hồng 20%", ["livestream_unit_math", "booking_koc"], 3),
                        ("biz12_d13_ind05_ecommerce_cash_lock_trap", "Ngành #5 (Bẫy Tiền Nằm Sàn): Sàn Giữ Tiền 7–15 Ngày + Hoàn Hàng 20 Ngày Khiến Shop Bán 1 Tỷ/Tháng Phải Có Ít Nhất 450Tr Vốn Lưu Động", "Cách kiểm soát dòng tiền TMĐT theo từng nhóm SKU để tránh càng chạy quảng cáo tăng đơn càng thiếu tiền nhập hàng", "Mô phỏng dòng tiền 60 ngày cho shop TMĐT tăng doanh số từ 200tr lên 800tr/tháng", ["dong_tien_tmdt", "tien_nam_san"], 3),
                        ("biz12_d14_ch01_mid_review_five_industries", "Ôn Tập Chặng 1 Khóa 12: Đối Chiếu P&L & Ngưỡng Vốn Tối Thiểu Của 5 Ngành Bán Hàng Đầu Tiên (#1–#5)", "Tổng hợp mặt bằng biên gộp, vòng quay vốn và cạm bẫy thuế/phí của F&B, FMCG, B2B, XNK và TMĐT", "Bảng tổng hợp 5 ngành đầu theo Vốn Mở – Biên Ròng – Độ Khó – Rủi Ro Chính", ["review", "tong_on_5_nganh_dau"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz12_ch02_ag_repair_workshop_edu_b2b",
            "Chương 2: Ngành 6–10 — Nông Sản Đặc Sản, Sửa Chữa Bảo Trì, Xưởng Nhỏ, Giáo Dục Số & Dịch Vụ B2B (Day 15–25)",
            "Khám phá những ngành thực chất ít hào nhoáng nhưng biên lợi nhuận cao và ổn định nhờ tay nghề thật hoặc dịch vụ thiết yếu.",
            [
                _bunit(
                    "biz12_u03_agri_repair_small_workshop",
                    "Ngành 6 (Nông sản/Đặc sản đóng gói), Ngành 7 (Sửa chữa–Bảo trì nhà/xe) & Ngành 8 (Xưởng sản xuất nhỏ & Quà tặng cá nhân hóa)",
                    "Giải bài toán hao hụt nông sản, tối ưu lịch thợ dịch vụ kỹ thuật và chọn máy móc gia công vừa túi tiền không chôn vốn.",
                    [
                        ("biz12_d15_ind06_specialty_agri_packaging", "Ngành #6 — Nông Sản & Đặc Sản Vùng Miền Đóng Gói Sạch (Vốn 50–250Tr): Thoát Bán Xô Giá Rẻ Bằng Sơ Chế, Sấy & Bao Bì Quà Biếu", "Chuyển từ biên 10% dễ thối hỏng sang sản phẩm khô/lạnh hạn dùng 6–12 tháng bán giá trị cao quanh năm", "Bảng P&L xưởng nhỏ đóng gói hạt/trà/đặc sản đạt chứng nhận ATVSTP bán B2B quà Tết & lẻ", ["dac_san_dong_goi", "atvstp_2026"], 2),
                        ("biz12_d16_ind06_agri_season_and_spoilage", "Ngành #6 (Quản Trị Mùa Vụ & Vùng Nguyên Liệu): Đặt Cọc Hợp Tác Xã Theo Tiêu Chuẩn Thu Hoạch Để Không Bị Thương Lái Ép Giá Hay Hỏng Lô", "Kiểm soát độ ẩm, quy cách phân loại loại 1/2/3 và đầu ra xử lý hàng dạt thành nguyên liệu chế biến phụ", "Quy trình thu mua nông sản giảm hao hụt dưới 4% cho cơ sở chế biến vừa", ["thu_mua_nong_san", "xu_ly_hang_dat"], 2),
                        ("biz12_d17_ind07_home_auto_repair_maintenance", "Ngành #7 — Sửa Chữa & Bảo Trì Nhà Cửa / Điều Hòa / Xe Máy – Ô Tô Điện (Vốn 30–300Tr): Biên Dịch Vụ 55–75% Nếu Có Uy Tín Minh Bạch", "Thắng lớn trên thị trường thiếu niềm tin nhờ báo giá niêm yết công khai trước khi làm, bảo hành 6 tháng và nhắc lịch bảo trì định kỳ", "Bảng P&L đội 4 thợ sửa chữa dân dụng/điện lạnh doanh thu 160tr/tháng lãi ròng 48tr", ["sua_chua_bao_tri", "uy_tin_minh_bach"], 2),
                        ("biz12_d18_ind07_technician_retention_split", "Ngành #7 (Giữ Thợ Giỏi Không Tách Quán Sớm): Mô Hình Chia % Công Thực Tế Kèm Phụ Cấp Độc Quyền Dụng Cụ & Nguồn Khách B2B", "Xử lý nỗi đau 'nuôi thợ 1 năm thành nghề xong bỏ ra mở tiệm cạnh tranh' bằng lộ trình cổ phần chi nhánh hoặc chia 40% lợi nhuận ca", "Cơ chế lương chia doanh thu ca và thưởng giữ thợ lành nghề theo năm", ["giu_tho_gioi", "chia_loi_nhuan_tho"], 3),
                        ("biz12_d19_ind08_micro_factory_personalization", "Ngành #8 — Xưởng Sản Xuất Nhỏ & In Ấn Quà Tặng Cá Nhân Hóa (`Laser, In UV, May Túi, Hộp Quà` — Vốn 100–400Tr)", "Chỉ mua 1–2 máy cốt lõi có khách đặt trước; phần gia công phụ trợ đi thuê ngoài ở các xưởng bạn quanh khu vực", "Bảng tính điểm hòa vốn máy khắc Laser / in UV 120 triệu và cơ cấu đơn quà doanh nghiệp", ["xuong_nho_qua_tang", "in_ca_nhan_hoa"], 3),
                        ("biz12_d20_ind08_machinery_idle_cost_trap", "Ngành #8 (Bẫy Đầu Tư Máy Móc Khủng): Máy Nằm Không 15 Ngày/Tháng Gánh Khấu Hao Nuốt Hết Lãi Đơn Hàng", "Nguyên tắc chỉ tự đầu tư thiết bị khi đơn hàng gia công thuê ngoài cho thiết bị đó đã vượt 1.5 lần tiền trả góp/khấu hao máy mỗi tháng", "Bài toán Threshold Tự Mua Máy vs Thuê Gia Công Ngoài cho xưởng nhỏ", ["tu_mua_may_vs_gia_cong", "cong_suat_nhan_roi"], 3, "pitfalls_debug"),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz12_u04_education_digital_and_b2b_services",
                    "Ngành 9 (Giáo dục kỹ năng & Sản phẩm số), Ngành 10 (Dịch vụ B2B: Kế toán/Marketing/Logistics/Phần mềm) & Điểm cắt chọn ngành",
                    "Phân tích hai nhóm ngành vốn thấp nhưng biên gộp cực cao (60–85%), ít rủi ro tồn kho vật lý.",
                    [
                        ("biz12_d21_ind09_skill_education_digital", "Ngành #9 — Đào Tạo Kỹ Năng Thực Hành, Luyện Thi Chuyên Ngành & Học Liệu Số (Vốn 5–80Tr): Biên Cao Nhưng Sống Chết Nhờ Kết Quả Học Viên", "Kết hợp lớp tinh gọn nhóm nhỏ giá trị cao với kho bài giảng ghi sẵn bán tự động mở rộng quy mô", "Bảng P&L trung tâm/nhóm đào tạo nghề ngách 40 học viên/tháng không cần mặt bằng lớn", ["dao_tao_ky_nang", "hoc_lieu_so"], 2),
                        ("biz12_d22_ind09_education_compliance_and_refund", "Ngành #9 (Ranh Giới Pháp Lý & Uy Tín 2026): Tránh Hứa Hẹn Thu Nhập Ảo, Xin Giấy Phép Đào Tạo Đúng Chuẩn & Minh Bạch Hoàn Học Phí", "Xây uy tín bền vững bằng sản phẩm thật của học viên cũ thay vì quảng cáo giật gân gây phản cảm", "Checklist tuân thủ pháp lý và đạo đức quảng cáo giáo dục tại VN 2025–2026", ["phap_ly_dao_tao_2026", "quang_cao_trung_thuc"], 3),
                        ("biz12_d23_ind10_b2b_services_retainer", "Ngành #10 — Dịch Vụ B2B Cho Doanh Nghiệp (`Kế Toán Thuế, Marketing Chuyển Đổi, Logistics, Viết Phần Mềm` — Vốn 10–100Tr)", "Khách trả tiền đều hàng tháng nếu bạn giúp họ kiếm thêm khách hoặc giảm rủi ro phạt thuế/thời gian vận hành", "Bảng P&L công ty dịch vụ B2B 6 người phục vụ 18 khách hàng Retainer 12tr/tháng", ["dich_vu_b2b_retainer", "pnl_agency"], 3),
                        ("biz12_d24_ind10_b2b_scope_creep_trap", "Ngành #10 (Bẫy 'Việc Phát Sinh Vô Tận' & Chậm Thu Tiền): Đóng Khung Hợp Đồng Theo Từng Gói Giao Nộp Cụ Thể", "Cách tính giờ thực tế trên mỗi khách để sa thải hoặc tăng giá cho 20% khách B2B đòi hỏi vô lý gây lỗ ngầm giờ công", "Bảng phân tích Lãi ròng/giờ công của 10 khách B2B để loại bỏ khách hàng âm biên", ["scope_creep_b2b", "hieu_suat_gio_cong"], 3),
                        ("biz12_d25_ch02_review_five_industries", "Ôn Tập Chặng 2 Khóa 12: Đối Chiếu 5 Ngành Tiếp Theo (#6–#10) Từ Nông Sản, Sửa Chữa, Xưởng Đến Giáo Dục & B2B", "So sánh trực tiếp tính ổn định dòng tiền, nhu cầu mặt bằng và phụ thuộc tay nghề con người", "Ma trận P&L & Rủi Ro của 5 nhóm ngành #6–#10", ["review", "tong_on_nganh_6_10"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
        make_chapter(
            "biz12_ch03_rental_care_tech_agency_and_capstone",
            "Chương 3: Ngành 11–14 — Cho Thuê/Lưu Trú, Sức Khỏe–Thú Cưng–Cao Tuổi, Micro-SaaS/AI/Game, Đại Lý Vùng & Capstone Chọn Ngành (Day 26–50)",
            "Hoàn thiện bức tranh cả 14 ngành thời nay và giúp người học đối chiếu vốn – năng lực cá nhân để chốt 1–2 ngành tối ưu nhất.",
            [
                _bunit(
                    "biz12_u05_rental_care_software_distribution",
                    "Ngành 11 (Cho thuê tài sản/Lưu trú), Ngành 12 (Chăm sóc sức khỏe/Thú cưng/Cao tuổi), Ngành 13 (Micro-SaaS/Game Indie/AI Tools) & Ngành 14 (Môi giới & Đại lý vùng)",
                    "Đánh giá chi tiết 4 ngành xu hướng cao từ 2025 đến 2035 bằng số liệu công suất hòa vốn và LTV.",
                    [
                        ("biz12_d26_ind11_rental_sublease_hospitality", "Ngành #11 — Cho Thuê Tài Sản, Lưu Trú Ngắn/Dài Hạn & Cho Thuê Lại (`Sublease` — Vốn 150–800Tr): Công Suất Lấp Đầy Hòa Vốn", "Tính công suất tối thiểu (thường 58–68%), chi phí sửa chữa chuyển nhượng, phòng cháy chữa cháy 2025–2026 và mùa thấp điểm", "Bảng P&L mô hình thuê căn hộ dịch vụ / phòng lưu trú 10 phòng tại đô thị hoặc khu du lịch", ["nganh_cho_thue_luu_tru", "cong_suat_hoa_von"], 3),
                        ("biz12_d27_ind11_arbitrage_equipment_rental", "Ngành #11 (Ngách Ít Đối Thủ): Cho Thuê Thiết Bị Sự Kiện, Máy Công Trình Nhỏ, Máy Ảnh/Âm Thanh Có Đặt Cọc Thế Chấp Chuẩn", "Tối ưu thu hồi vốn thiết bị trong 8–12 tháng bằng phục vụ nhóm đội thợ hoặc ekip quay tự do ngắn ngày", "Bảng tính vòng đời sử dụng, khấu hao và phí bảo trì cho thuê thiết bị kỹ thuật", ["cho_thue_thiet_bi", "khau_hao_thue"], 3),
                        ("biz12_d28_ind12_pet_care_and_elderly_services", "Ngành #12 — Chăm Sóc Thú Cưng (`Grooming, Khách Sạn Thú, Thức Ăn Tươi`) & Dịch Vụ Hỗ Trợ Người Cao Tuổi Tại Nhà (Vốn 50–350Tr)", "Tần suất quay lại mỗi 3–4 tuần cực cao ở thú cưng và nhu cầu hỗ trợ sinh hoạt/phục hồi uy tín ở gia đình bận rộn 2026", "Bảng P&L 1 tiệm Spa & Lưu trú thú cưng quy mô vừa đạt biên ròng 24% nhờ thẻ định kỳ", ["cham_soc_thu_cung", "dich_vu_cao_tuoi"], 3),
                        ("biz12_d29_ind12_healthcare_legal_boundaries", "Ngành #12 (Ranh Giới Y Tế & An Toàn Pháp Lý 2025–2026): Tuyệt Đối Không Vượt Rào Chẩn Đoán/Kê Đơn Y Khoa Nếu Không Có Giấy Phép Hành Nghề", "Tách rạch ròi dịch vụ chăm sóc tiện ích/thực dưỡng hỗ trợ sinh hoạt khỏi hoạt động khám chữa bệnh chuyên khoa", "Checklist tuân thủ pháp lý ngành chăm sóc sức khỏe, spa và thú cưng tại VN 2026", ["ranh_gioi_y_te_2026", "an_toan_cham_soc"], 3, "pitfalls_debug"),
                        ("biz12_d30_ind13_micro_saas_indie_game_ai", "Ngành #13 — `Micro-SaaS`, Game Indie Tinh Gọn & Tiện Ích AI Chuyên Ngành (Vốn 5–100Tr Tiền Máy + Công): Chi Phí Nhân Bản Về 0", "Bán phần mềm thuê bao 10–30 USD/tháng toàn cầu hoặc bán gói tiện ích phục vụ thợ/shop Việt Nam không tốn chi phí kho bãi", "Bảng P&L một sản phẩm Micro-SaaS đạt 400 người dùng trả phí 15 USD/tháng", ["micro_saas_game_indie", "cong_cu_ai_2026"], 3),
                        ("biz12_d31_ind13_indie_game_and_tool_risk", "Ngành #13 (Bẫy Làm Kỹ Thuật Mà Không Bán Được): Dành 6 Tháng Xây App Không Ai Hỏi vs Kiểm Chứng Trước Bằng Bản Nhỏ 14 Ngày", "Kết hợp quy tắc tiếp thị trước khi code và định giá gói trọn đời/thuê bao đúng chi phí AI token", "Kế hoạch ra mắt bản thử nghiệm tính phí đầu tiên cho công cụ phần mềm/game indie", ["ban_truoc_khi_code", "chi_phi_api_saas"], 4),
                        ("biz12_d32_ind14_regional_distributor_agency", "Ngành #14 — Làm Tổng Đại Lý Phân Phối Khu Vực / Tỉnh Lẻ Cho Nhà Sản Xuất Tốt (Vốn 150–600Tr): Chiếm Sân Địa Phương Ít Đụng Sàn Lớn", "Ký độc quyền phân phối tuyến huyện/tỉnh cho nhãn hàng công nghiệp, vật tư nông nghiệp, sơn, nội thất hoặc đồ uống địa phương", "Bảng P&L đại lý phân phối cấp tỉnh gồm doanh số, chiết khấu bậc, chi phí xe tải giao tuyến và công nợ đại lý cấp 2", ["dai_ly_phan_phoi_tinh", "chi_tieu_san_luong"], 4),
                        ("biz12_d33_ind14_distributor_bypass_risk", "Ngành #14 (Rủi Ro Bị Hãng Cắt Cầu Hoặc Đè Chỉ Tiêu Ôm Kho Cuối Năm): Đàm Phán Điều Khoản Bảo Vệ Địa Bàn & Thưởng Doanh Số Thực Bán", "Không bao giờ gom hàng quá 45 ngày tiêu thụ chỉ để chạy lấy thưởng quý của nhà sản xuất", "Checklist 6 điều khoản sống còn khi ký làm đại lý độc quyền khu vực", ["bao_ve_dai_ly", "khong_om_kho_chay_chi_tieu"], 4),
                        ("biz12_d34_full_14_industries_comparison_matrix", "Bảng Tổng Sắp 14 Nhóm Ngành Kinh Doanh Thời Nay: So Sánh 7 Trục (Vốn Mở – Biên Gộp – Biên Ròng – Hoàn Vốn – Vòng Quay – Rủi Ro Tồn – Phụ Thuộc Mặt Bằng)", "Nhìn xuyên suốt toàn bộ 14 con đường buôn bán làm ăn phổ biến nhất hiện nay trên cùng một hệ quy chiếu số liệu", "Bảng Atlas tổng hợp 14 Nhóm Ngành cho 4 mức vốn (0–20tr, 50–150tr, 200–600tr, 1 Tỷ+)", ["bang_14_nhom_nganh", "atlas_kinh_doanh_2026"], 4),
                        ("biz12_d35_capital_to_industry_matching", "Đặt Mức Vốn & Thế Mạnh Cá Nhân Lên Bản Đồ: Có 10Tr, 100Tr, 500Tr Và 2 Tỷ Thì Nên Buôn Bán / Làm Ngành Gì Tối Ưu Nhất?", "Loại trừ ngay các ngành sai tầm vốn (như cầm 100tr mở mini-mart hoặc cầm 50tr tự mở xưởng sản xuất nặng)", "Hướng dẫn ra quyết định chọn ngành theo Hồ sơ Vốn × Quỹ Thời Gian × Kinh Nghiệm Ngành", ["chon_nganh_theo_von", "tranh_lech_tam_von"], 4),
                        ("biz12_d36_multi_case_win_lose_across_atlas", "Soi 3 Cặp Thắng – Thua Tiêu Biểu Giữa 14 Ngành: Bếp Cloud Kitchen Thắng Quán Đắt Tiền – Đại Lý Vật Tư B2B Thắng Shop Lẻ Phí Sàn – Micro-SaaS Ngách Thắng App Đại Trà", "Rút ra mẫu số chung về kiểm soát định phí, biên đóng góp và sở hữu tệp khách lặp lại", "Báo cáo tổng kết 3 cặp đối chiếu điển hình năm 2025–2026", ["cap_thang_thua_nganh", "tong_ket_atlas"], 4),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz12_u06_industry_selection_capstone",
                    "Tổng hợp Bản đồ 14 Ngành & Capstone Chọn 2 Ngành Tiềm Năng Nhất Với P&L So Sánh Thực Chiến",
                    "Chốt dứt điểm câu hỏi 'Kinh doanh buôn bán gì?' bằng hồ sơ P&L chi tiết thay vì đoán mò.",
                    [
                        ("biz12_d37_local_market_validation_walk", "Phương Pháp Khảo Sát Thực Địa 3 Ngày Trước Khi Chốt Ngành: Đếm Khách Thực, Hỏi Giá Thuê Gần Đấy & Thử Bán Trước 5 Đơn", "Kiểm chứng con số giả định trên giấy bằng thực tế tuyến phố/nhóm khách mục tiêu", "Mẫu phiếu khảo sát thực địa 3 ngày kiểm chứng lưu lượng & giá thị trường", ["khao_sat_thuc_dia", "kiem_chung_nganh"], 3),
                        ("biz12_d38_combining_two_complementary_industries", "Chiến Thuật Ghép Ngành Thông Minh: Ví Dụ Sửa Chữa (#7) + Bán Phụ Tùng Nhãn Riêng (#3) Hoặc Đào Tạo (#9) + Công Cụ Số (#13)", "Cách dùng ngành dịch vụ kéo khách miễn phí sang ngành thương mại biên cao mà không tốn thêm quảng cáo", "Bảng P&L mô hình ghép 2 ngành bổ trợ nhau trên cùng tệp khách hàng", ["ghep_2_nganh", "ban_cheo_tu_nhien"], 4),
                        ("biz12_d39_exiting_low_margin_commodities", "Dấu Hiệu Nhận Biết Một Ngành Đã Thành 'Hố Đen Phá Giá' Không Nên Nhảy Vào Dù Thấy Doanh Số Cao", "Khi ai cũng nhập cùng 1 nguồn `1688`, bán cùng 1 sàn và chạy cùng 1 từ khóa quảng cáo thì lãi ròng tiến về 0", "Bộ 5 tiêu chí cảnh báo ngành đã mất biên lợi nhuận năm 2026", ["tranh_ho_den_pha_gia", "chan_doan_bao_hoa"], 3),
                        ("biz12_d40_regulatory_gate_check_14_industries", "Rà Soát Giấy Phép Con Bắt Buộc Cho 14 Ngành Tại VN 2025–2026 (ATVSTP, PCCC, Sở Hữu Trí Tuệ, Hóa Đơn Điện Tử, Quy Chuẩn Môi Trường)", "Không để đến lúc thuê xong mặt bằng sửa quán mới phát hiện không xin được giấy phép PCCC hoặc điều kiện ngành nghề", "Bảng tra cứu điều kiện pháp lý tối thiểu của 14 nhóm ngành VN 2026", ["giay_phep_con_2026", "tuan_thu_14_nganh"], 4),
                        ("biz12_d41_seasonality_across_14_industries", "Lập Bản Đồ Mùa Vụ 12 Tháng Cho 14 Ngành Để Không Chết Khát Vào Tháng Thấp Điểm (Tháng Giêng, Tháng 7 Âm Lịch, Mùa Mưa)", "Bố trí sản phẩm bổ trợ nghịch mùa hoặc dự trữ tiền mặt từ tháng đỉnh Tết/Cuối năm", "Lịch dòng tiền mùa vụ 12 tháng cho ngành bạn dự định tham gia", ["mua_vu_14_nganh", "chong_doi_thang_cham"], 3),
                        ("biz12_d42_k12_full_review", "Ôn Tập Tổng Hợp Khóa 12: Toàn Bộ Bản Đồ 14 Nhóm Ngành, P&L Đặc Thù, Vốn Mở & Điều Kiện Pháp Lý 2026", "Tổng duyệt kiến thức giúp trả lời ngay mọi câu hỏi chọn ngành buôn bán phù hợp từng quy mô vốn", "Tài liệu tra cứu nhanh 14 Nhóm Ngành Kinh Doanh (Quick Atlas 2026)", ["review", "tong_on_khoa_12"], 3, "review"),
                        ("biz12_d43_k12_cap1_filter_to_top_3", "Capstone Khóa 12 (1/8): Lọc Từ 14 Nhóm Ngành Xuống 3 Ngành Phù Hợp Nhất Với Vốn, Địa Bàn & Thế Mạnh Cá Nhân", "Loại bỏ các ngành vượt mức vốn an toàn hoặc đụng rào cản giấy phép con ngoài khả năng hiện tại", "Bảng chấm điểm lọc 14 → 3 ngành theo 6 tiêu chí cá nhân hóa", ["capstone", "loc_3_nganh_k12"], 4, "capstone"),
                        ("biz12_d44_k12_cap2_full_pnl_industry_a", "Capstone Khóa 12 (2/8): Lập Bảng Vốn Mở (CapEx + Vốn Lưu Động) & P&L 12 Tháng Chi Tiết Cho Ngành Ứng Viên #1", "Tính đủ từng đồng tiền thuê/kho, phí sàn/ads, lương, thuế 2026, hao hụt và thời gian hoàn vốn", "Bảng tính tài chính chi tiết Ngành Ứng Viên #1 bằng VNĐ thật", ["capstone", "pnl_nganh_1_k12"], 4, "capstone"),
                        ("biz12_d45_k12_cap3_full_pnl_industry_b", "Capstone Khóa 12 (3/8): Đối Chứng Tỷ Suất `ROIC` & Cường Độ Vận Hành Của Phương Án Ngành Thứ Hai", "So sánh tỷ suất sinh lời trên vốn (`ROIC`), thời gian hòa vốn và cường độ lao động giữa #1 và #2", "Bảng đối chiếu ROIC, ngày công và thời gian hoàn vốn phương án thay thế", ["capstone", "doi_chung_roic_k12"], 4, "capstone"),
                        ("biz12_d46_k12_cap4_hidden_cost_and_tax", "Capstone Khóa 12 (4/8): Liệt Kê Đủ Chi Phí Ẩn (Hoàn Đơn, Hủy Hàng, Bảo Hành, Phí Sàn, Thuế 2026) Và Điều Chỉnh Lại Giá Bán Hòa Vốn", "Đảm bảo biên lợi nhuận sau khi trừ hết chi phí ẩn vẫn đạt tối thiểu mức an toàn ngành", "Báo cáo hiệu chỉnh giá bán sau kiểm toán chi phí ẩn", ["capstone", "chi_phi_an_k12"], 4, "capstone"),
                        ("biz12_d47_k12_cap5_legal_and_license", "Capstone Khóa 12 (5/8): Lập Danh Mục Giấy Phép, Hóa Đơn Đầu Vào & Điều Kiện Tuân Thủ VN 2025–2026 Cho Ngành Đã Chọn", "Kiểm chứng trước nguồn hàng có hóa đơn hợp lệ, ATVSTP/PCCC hoặc bảo hộ IP cần thiết", "Checklist tuân thủ pháp lý ngành trước khi bỏ đồng vốn lớn đầu tiên", ["capstone", "phap_ly_nganh_k12"], 4, "capstone"),
                        ("biz12_d48_k12_cap6_hybrid_pairing", "Capstone Khóa 12 (6/8): Thiết Kế Phương Án Ghép Thêm Nguồn Thu Bổ Trợ Hoặc Sản Phẩm Mồi Vào Ngành Chính", "Tìm cách dùng 1 điểm chạm tạo ra ít nhất 2 tầng doanh thu bù nhau lúc trái mùa", "Sơ đồ kết hợp ngành chính + nguồn thu bổ trợ giảm rủi ro mùa vụ", ["capstone", "ghep_nganh_k12"], 4, "capstone"),
                        ("biz12_d49_k12_cap7_field_test_check", "Capstone Khóa 12 (7/8): Kế Hoạch Khảo Sát Thực Địa 7 Ngày & Chốt 5 Đơn Thử Nghiệm Để Kiểm Chứng Giả Định P&L", "Đối chiếu giá nhập thật, phản ứng khách thật và cước vận chuyển thực tế trước khi mở quy mô", "Lịch kiểm chứng thực địa 7 ngày trước khi xuống tiền", ["capstone", "thuc_dia_nganh_k12"], 4, "capstone"),
                        ("biz12_d50_k12_cap8_signoff", "Capstone Khóa 12 (8/8): Chốt Lựa Chọn Ngành Kinh Doanh Tối Ưu Nhất & Bước Vào Cỗ Máy Tối Đa Hóa Lợi Nhuận (K13)", "Ra quyết định rõ ràng dựa trên số liệu P&L đối chứng giữa các ngành thời 2026", "Hồ sơ Chốt Ngành Kinh Doanh Khóa 12 hoàn chỉnh", ["capstone", "nghiem_thu_khoa_12"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K13: Cỗ Máy Tối Đa Hóa Lợi Nhuận: Định Giá, Bán Hàng & Đàm Phán B2B (40 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C13_SPEC = _cspec(
    "biz13_profit_engine_pricing_b2b_deals",
    "Khóa 13: Cỗ Máy Tối Đa Hóa Lợi Nhuận — Định Giá Đòn Bẩy, Công Thức 5 Biến, Bán Hàng & Đàm Phán Nguồn B2B",
    "core",
    ["biz07_cashflow_pnl_owner_accounting", "biz12_fourteen_industries_pnl_atlas"],
    "Đòn bẩy tăng giá +5% → +35–50% lãi ròng, 8 chiến lược định giá (Neo giá, Decoy, Phân tầng, Combo, Value-Based), Công thức 5 biến nhân lợi nhuận, Tối ưu CAC/LTV, Đàm phán nhà cung cấp & Chốt B2B",
    "Làm sao cùng một lượng khách và tiền quảng cáo nhưng tạo ra lợi nhuận ròng gấp đôi đối thủ thông qua đòn bẩy giá, cơ cấu combo, tối ưu tái mua và đàm phán đầu nguồn.",
    [
        make_chapter(
            "biz13_ch01_pricing_leverage_and_5_ways",
            "Chương 1: Đòn Bẩy Định Giá Số 1, 8 Chiến Thuật Định Giá & Công Thức 5 Biến Nhân Lợi Nhuận (Day 1–20)",
            "Chứng minh bằng toán học P&L rằng tăng 1% giá bán hoặc giữ chân thêm 10% khách cũ mang lại nhiều lãi ròng hơn chạy tăng quảng cáo gấp bội.",
            [
                _bunit(
                    "biz13_u01_pricing_math_and_eight_strategies",
                    "Toán học Đòn bẩy Giá (+5% giá bán = +35–50% lãi ròng) & 8 Chiến lược Định giá tâm lý thông minh",
                    "Thoát khỏi thói quen chỉ biết giảm giá để bán bằng 8 phương pháp giúp khách thấy xứng đáng trả cao hơn.",
                    [
                        ("biz13_d01_one_percent_pricing_lever", "Đòn Bẩy Lợi Nhuận Mạnh Nhất Mọi Thời Đại: Tăng Giá 5% Có Thể Tăng Lãi Ròng 35–50% Khi Biên Ròng Đang Là 10%", "Giải thích toán học: chi phí hàng và thuê nhà giữ nguyên nên toàn bộ phần tăng giá chảy thẳng xuống dòng lãi ròng cuối bảng P&L", "Bảng mô phỏng P&L đối chứng tác động của +5% Giá bán vs +5% Sản lượng vs -5% Chi phí cố định", ["don_bay_dinh_gia", "tang_5_phan_tram_gia"], 1),
                        ("biz13_d02_cost_plus_pricing_illusion", "Bẫy Định Giá 'Cộng % Lãi Vào Giá Vốn' (`Cost-Plus`): Tự Bỏ Quên Giá Trị Tiết Kiệm Cho Khách Và Tặng Tiền Cho Thị Trường", "Khi một dịch vụ tốn bạn 500k làm nhưng giúp khách tiết kiệm 20 triệu, định giá theo giờ công là tự làm nghèo mình", "Bài tập định giá lại 3 gói dịch vụ từ Cost-Plus sang Value-Based", ["cost_plus_vs_value", "dinh_gia_gia_tri"], 1),
                        ("biz13_d03_price_anchoring_decoy", "Nghệ Thuật 'Neo Giá' (`Price Anchoring`) & 'Gói Mồi' (`Decoy Pricing`) Trong Bảng Giá 3 Cột", "Đặt gói Cao cấp Neo bên cạnh gói Tiêu chuẩn giúp nâng tỷ lệ khách chọn gói giữa hoặc cao lên gấp đôi một cách tự nhiên", "Thiết kế bảng giá 3 gói (`Cơ bản – Tối ưu – Toàn diện`) tăng AOV thêm 30%", ["neo_gia_decoy", "bang_gia_3_cot"], 1),
                        ("biz13_d04_good_better_best_tiering", "Phân Tầng Khách Hàng (`Good – Better – Best`): Đừng Bắt Khách Giàu Trả Bằng Khách Tiết Kiệm Mà Mất Phần Thặng Dư", "Tạo phiên bản nâng cấp có thêm tốc độ, bảo hành VIP hoặc tiện ích đóng gói để thu thêm biên cao từ 20% nhóm khách ít nhạy cảm giá", "Thiết kế dòng sản phẩm nâng cấp biên 65% song song dòng tiêu chuẩn biên 30%", ["phan_tang_gia", "good_better_best"], 2),
                        ("biz13_d05_strategic_bundling_and_upsell", "Gói Combo & Bán Kèm Lúc Thanh Toán (`Order Bump / Upsell`): Tăng Giá Trị Trung Bình Đơn (`AOV`) Mà Chi Phí `CAC` Không Tăng Thêm 1 Đồng", "Kết hợp sản phẩm bán chạy biên vừa với phụ kiện biên 70% thành combo tiện lợi rẻ hơn mua lẻ chút ít nhưng lãi tổng tăng mạnh", "Tính P&L trước và sau khi chèn 1 Order Bump + 1 Combo trong quy trình bán hàng", ["combo_upsell", "tang_aov"], 2),
                        ("biz13_d06_loss_leader_and_profit_maximizer", "Chiến Lược 'Sản Phẩm Dẫn Mồi – Sản Phẩm Chốt Lãi': Dùng Món Tần Suất Cao Huề Vốn Kéo Lưu Lượng Nuôi Món Lãi Cao", "Kỷ luật bắt buộc: món dẫn phải thu hút đúng khách có tiền mua món lãi chính chứ không kéo đám đông săn hàng rẻ rồi đi", "Thiết kế cặp Sản phẩm Dẫn + Sản phẩm Lãi Lõi kèm chỉ số đo tỷ lệ chuyển đổi mua kèm", ["san_pham_dan_moi", "chot_lai_noi_bo"], 2),
                        ("biz13_d07_psychological_price_framing", "Định Khung Giá Theo Ngày / Theo Kết Quả ('Chỉ 18.000đ/Ngày Bảo Vệ Máy' vs '6.5 Triệu/Năm') & Minh Bạch Phí Giao Hàng", "Cách trình bày giá gắn vào thói quen chi tiêu nhỏ hàng ngày giảm rào cản tâm lý ban đầu trung thực không lừa dối", "Thử nghiệm A/B 2 cách diễn đạt giá cho gói bảo trì và khóa đào tạo nghề", ["dinh_khung_gia", "tam_ly_gia_minh_bach"], 2),
                        ("biz13_d08_dynamic_peak_vs_offpeak_pricing", "Định Giá Linh Hoạt Giờ Vàng – Giờ Thấp Điểm Để Lấp Đầy Công Suất Dư Thừa Của Cửa Hàng / Sân Bãi / Xưởng", "Giảm giá khéo léo cho khung giờ vắng khách (vốn định phí đã phải trả sẵn) thay vì giảm giá đại trà giờ cao điểm", "Bảng giá 2 khung giờ nâng công suất sử dụng mặt bằng từ 45% lên 72%", ["dinh_gia_gio_thap_diem", "toi_uu_cong_suat"], 2),
                        ("biz13_d09_race_to_bottom_pitfall", "Bẫy Đua Giảm Giá Rẻ Nhất Phố: Thắng Được Khách Săn Rẻ Nhưng Mất Sạch Lãi Để Nâng Cấp Dịch Vụ Rồi Tự Chết Mòn", "Chứng minh trên P&L đối thủ giảm giá 15% đang làm không công để phá thị trường — đừng tự sát theo họ", "Phương án đối phó khi đối thủ mới khai trương tung giá hủy diệt 30 ngày", ["chong_pha_gia", "cuoc_dua_xuong_day"], 2, "pitfalls_debug"),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz13_u02_five_ways_formula_cac_ltv",
                    "Công thức 5 biến nhân lợi nhuận ròng, Tối ưu tỷ lệ chuyển đổi, Tần suất quay lại & Cân bằng CAC / LTV",
                    "Hiểu rằng chỉ cần cải thiện mỗi chỉ số trong 5 biến thêm 10% thì lợi nhuận ròng không tăng 10% mà tăng tới +61%.",
                    [
                        ("biz13_d10_five_ways_compound_engine", "Công Thức 5 Biến Nhân Lợi Nhuận (`Leads × Tỷ Lệ Chốt × AOV × Tần Suất Mua Lại × Biên Lãi`): Sức Mạnh Của Tác Động Kép `+10% × 5`", "Chứng minh từng con số trên bảng tính: `1.1^5 = 1.61` lần doanh thu và thường làm lợi nhuận ròng tăng hơn gấp đôi!", "Bảng mô phỏng công thức 5 biến nhân lợi nhuận cho một cửa hàng hoặc công ty B2B", ["cong_thuc_5_bien", "nhan_doi_loi_nhuan"], 2),
                        ("biz13_d11_conversion_rate_leak_fix", "Nâng Tỷ Lệ Chốt Đơn Từ 12% Lên 20% Nhờ Phản Hồi Trong 5 Phút, Hỏi Đúng Nỗi Đau & Kèm 3 Bằng Chứng Thực Tế", "Không tốn thêm 1 xu tiền quảng cáo mà tăng 66% doanh số chỉ bằng siết chặt quy trình trả lời tin nhắn và theo dõi khách hỏi giá chưa chốt", "Quy trình theo dõi (Follow-up) 4 điểm chạm trong 14 ngày cứu 25% đơn từng bị bỏ quên", ["tang_ty_le_chot", "follow_up_khach"], 2),
                        ("biz13_d12_ltv_to_cac_golden_ratio", "Làm Chủ Tỷ Số Vàng `LTV : CAC ≥ 3 : 1` & Thời Gian Hoàn Vốn Khách Hàng Dưới 90 Ngày Để Tự Tin Mở Rộng", "Biết khi nào có quyền tăng ngân sách marketing gấp đôi một cách an toàn và khi nào phải khóa vòi quảng cáo vì lỗ", "Bảng tính LTV thực theo biên gộp × số lần mua lại trong 24 tháng đối chiếu CAC", ["ty_so_ltv_cac", "payback_marketing"], 3),
                        ("biz13_d13_reactivating_dormant_customers", "Mỏ Vàng Bị Bỏ Quên — Chăm Sóc Lại Tệp Khách Cũ Đã Không Mua Trong 60–180 Ngày (`Win-Back Campaign`)", "Chi phí bán lại cho người từng hài lòng chỉ bằng 1/5 đến 1/7 chi phí tìm người lạ hoàn toàn", "Chiến dịch nhắn tin/gọi thăm hỏi tặng giá trị thực kéo lại 18% khách cũ ngủ quên", ["cham_soc_khach_cu", "win_back_campaign"], 2),
                        ("biz13_d14_referral_system_engineered", "Biến Lời Giới Thiệu Ngẫu Nhiên Thành Hệ Thống: Chọn Đúng 'Thời Điểm Đỉnh Hài Lòng' Để Gợi Ý Khách Giới Thiệu Bạn Bè", "Đưa thẻ ưu đãi 2 chiều đúng lúc khách vừa nhận kết quả hài lòng thay vì chờ đợi thụ động", "Quy trình tạo 20% đơn hàng mới hàng tháng từ hệ thống khách giới thiệu khách", ["he_thong_gioi_thieu", "referral_engine"], 3),
                        ("biz13_d15_raising_prices_without_losing_trust", "Kịch Bản Tăng Giá Cho Khách Hàng Cũ Mà Vẫn Giữ 92% Khách Ở Lại: Báo Trước 45 Ngày + Giữ Giá Cũ Cho Người Gia Hạn Sớm + Thêm Giá Trị Rõ Ràng", "Xử lý minh bạch lý do nâng cấp dịch vụ/chi phí đầu vào để khách cảm thấy được tôn trọng", "Mẫu thư thông báo điều chỉnh bảng giá giúp giữ chân khách trung thành", ["tang_gia_khach_cu", "giu_chan_90_phan_tram"], 3),
                        ("biz13_d16_cutting_unprofitable_products_and_ads", "Nghệ Thuật 'Bỏ Bớt Để Lãi Nhiều Hơn': Cắt Bỏ Nhóm Hàng Doanh Số Ảo & Nhóm Khách Đòi Hỏi Hậu Mãi Gây Âm Biên", "Sử dụng bảng phân tích lãi ròng thật theo từng danh mục SKU và kênh quảng cáo để cắt dứt khoát phần ăn mòn lãi chung", "Báo cáo cắt tỉa danh mục 80/20 nâng biên lãi ròng chung thêm 4 điểm phần trăm", ["cat_lo_sku", "toi_uu_loi_nhuan_rong"], 3),
                        ("biz13_d17_sales_process_b2b_consultative", "Quy Trình Bán Hàng Tư Vấn B2B 5 Bước (Chuẩn Bị Hồ Sơ → Chẩn Đoán Tổn Thất → Trình Bày ROI → Xử Lý Rào Cản → Chốt Lộ Trình Thử)", "Chuyển từ xin mua hàng sang vai trò chuyên gia tính giúp khách bài toán thu hồi chi phí trong 3–6 tháng", "Kịch bản cuộc hẹn bán hàng B2B 30 phút cho hợp đồng 50–300 triệu VNĐ", ["ban_hang_b2b", "trinh_bay_roi"], 3),
                        ("biz13_d18_handling_b2b_price_squeezes", "Khi Khách B2B Đòi Giảm Giá 15% Ngay Ở Vòng Cuối: Không Cắt Giá Xuống Mà Cắt Bớt Hạng Mục Phụ Hoặc Đổi Lấy Điều Khoản Thanh Toán Nhanh", "Giữ nguyên biên giá trị sản phẩm bằng nguyên tắc 'Mọi nhượng bộ về giá đều phải đổi lấy nhượng bộ từ phía khách hàng (Give-Get)'", "Ma trận 6 cặp trao đổi Give-Get bảo vệ biên lợi nhuận trong đàm phán", ["nguyen_tac_give_get", "giu_gia_b2b"], 3),
                        ("biz13_d19_ch01_review_profit_engine", "Ôn Tập Nửa Đầu Khóa 13: Đòn Bẩy Giá +5%, 8 Chiến Thuật Định Giá & Công Thức 5 Biến Nhân Lãi Ròng", "Thực hành tính tổng hợp 5 đòn bẩy đồng thời trên một bảng P&L doanh nghiệp nhỏ", "Bài tập mô phỏng biến đổi P&L khi áp dụng đồng bộ đòn bẩy giá + upsell + chăm sóc lại", ["review", "tong_on_loi_nhuan"], 3, "review"),
                        ("biz13_d20_profit_leak_audit_checklist", "Kiểm Toán 10 Điểm Rò Rỉ Lợi Nhuận Thầm Lặng (Từ Chiết Khấu Nhân Viên Tùy Tiện Đến Miễn Phí Ship Đơn Nhỏ)", "Khóa chặt những lỗ rò nhỏ tưởng vô hại nhưng cộng dồn mất 200 triệu/năm ở quy mô SME", "Checklist 10 chốt chặn bảo vệ biên lãi ròng cuối tháng", ["kiem_toan_ro_ri_lai", "bao_ve_bien_rong"], 3, "pitfalls_debug"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz13_ch02_b2b_negotiation_sourcing_and_capstone",
            "Chương 2: Đàm Phán Nguồn Hàng Sỉ, Giữ Khách Trọn Đời & Capstone Cỗ Máy Nhân Đôi Lợi Nhuận (Day 21–40)",
            "Kiếm tiền cả ở đầu mua vào (giảm giá vốn, giãn công nợ, tặng thưởng sản lượng) lẫn đầu bán ra và chăm sóc trọn đời.",
            [
                _bunit(
                    "biz13_u03_supplier_negotiation_and_retention",
                    "Đàm phán chiết khấu & công nợ với nhà cung cấp, Hợp đồng khung B2B lớn & Hệ thống giữ chân khách hàng suốt đời",
                    "Mỗi 3% giảm được ở đầu mua vào trên giá vốn chiếm 60% doanh thu tương đương tăng gần 2% biên lãi ròng ngay lập tức.",
                    [
                        ("biz13_d21_preparing_batna_before_negotiating", "Nguyên Tắc Chuẩn Bị Phương Án Thay Thế (`BATNA`) Trước Khi Ngồi Đàm Phán Với Xưởng Hoặc Nhà Cung Cấp Lớn", "Luôn khảo sát ít nhất 3 nhà cung cấp đạt chuẩn trước khi thương lượng để không bao giờ bị ép thế độc quyền tâm lý", "Hồ sơ chuẩn bị BATNA 1 trang cho buổi đàm phán nguồn hàng chính", ["batna_dam_phan", "khao_sat_nguon_hang"], 3),
                        ("biz13_d22_buying_cost_levers_beyond_unit_price", "7 Đòn Bẩy Đàm Phán Đầu Vào Ngoài Giảm Đơn Giá: Hỗ Trợ Hàng Trưng Bày, Đổi Trả Hàng Chậm, Miễn Cước Vận Chuyển & Giãn Công Nợ", "Khi nhà cung cấp cứng không hạ đơn giá bảng niêm yết, vẫn lấy được 5–8% giá trị qua thưởng quý, hàng mẫu và vận chuyển", "Bảng quy đổi 7 điều khoản phi-giá thành tổng lợi ích dòng tiền", ["dam_phan_nha_cung_cap_2", "dieu_khoan_phi_gia"], 3),
                        ("biz13_d23_consolidation_purchasing_power", "Gom Mua Chung Hoặc Cam Kết Lộ Trình Sản Lượng Quý Để Hưởng Mức Giá Đại Lý Cấp 1 Khi Quy Mô Còn Vừa", "Trao đổi độ chắc chắn của lịch đặt hàng cố định hàng tháng giúp xưởng dễ lên kế hoạch sản xuất đổi lấy chiết khấu sâu hơn", "Đề xuất lịch cam kết sản lượng 6 tháng đổi lấy giảm giá vốn 6%", ["gom_suc_mua", "chiet_khau_san_luong"], 3),
                        ("biz13_d24_b2b_enterprise_deal_closing", "Nghệ Thuật Chốt Hợp Đồng B2B Lớn Qua Nhiều Người Duyệt (`Người Dùng – Quản Lý Chuyên Môn – Tài Chính/Giám Đốc`)", "Soạn đúng tài liệu thuyết phục cho từng vai trò: hiệu suất cho người dùng, độ tin cậy cho kỹ thuật và thời gian hoàn vốn cho tài chính", "Bản đồ 3 bên ra quyết định B2B và bộ hồ sơ giải trình ROI gửi giám đốc", ["chot_hop_dong_b2b", "ban_do_quyet_dinh"], 4),
                        ("biz13_d25_upsell_cross_sell_post_delivery", "Thiết Kế Chuỗi Bán Thêm & Bán Chéo Sau Khi Giao Hàng Thành Công (Ngày 3 – Ngày 21 – Ngày 60)", "Tận dụng thời điểm khách vừa nhận kết quả tích cực để đề xuất bước tiếp theo giúp tối đa hóa giá trị khách hàng", "Kịch bản chăm sóc tự động sau bán 3 mốc kéo doanh thu lặp lại", ["upsell_sau_ban", "chuoi_cham_soc"], 3),
                        ("biz13_d26_membership_retainer_upgrade", "Chuyển Đổi Khách Hàng Dự Án Một Lần Sang Hợp Đồng Bảo Trì – Cải Tiến Liên Tục Hàng Quý/Năm", "Đề xuất gói 'An Tâm Vận Hành' thu phí cố định thấp mỗi tháng giúp khách không lo gián đoạn và bạn có dòng tiền nền vững", "Mẫu gói chuyển đổi từ bàn giao 1 lần sang thuê bao chăm sóc định kỳ", ["chuyen_sang_retainer", "dong_tien_nen"], 4),
                        ("biz13_d27_case_profit_doubled_same_traffic", "Case Study Thực Tế: Cửa Hàng/Dịch Vụ Giữ Nguyên 300 Khách/Tháng Nhưng Lãi Ròng Tăng Gấp Đôi Sau 6 Tháng Tối Ưu 5 Biến", "Soi P&L Trước (chạy quảng cáo liên tục, giảm giá 10%, không upsell) vs Sau (tăng giá nhẹ 5%, thêm combo, tăng tái mua, siết giá vốn -4%)", "Bảng P&L Trước và Sau chi tiết từng dòng chứng minh lãi ròng tăng gấp đôi", ["case_nhan_doi_loi_nhuan", "toi_uu_same_traffic"], 4),
                        ("biz13_d28_dark_patterns_vs_sustainable_profit", "Ranh Giới Đạo Đức Tối Đa Hóa Lợi Nhuận: Tuyệt Đối Tránh Phí Ẩn, Đánh Tráo Chất Lượng & Cắt Xén Định Lượng Gây Mất Khách Vĩnh Viễn", "Cảnh báo mô hình 'thu hoạch ngắn hạn rồi bỏ thương hiệu' luôn trả giá đắt hơn chi phí xây lại uy tín từ đầu", "Bộ 5 nguyên tắc định giá trung thực để khách hàng tự nguyện trả cao lâu dài", ["dao_duc_dinh_gia", "tranh_bay_loi_nhuan_ngan"], 3, "pitfalls_debug"),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz13_u04_profit_engine_capstone",
                    "Tổng hợp Cỗ máy Lợi nhuận & Capstone Thiết Kế Bộ Tăng Lãi Ròng +50% Cho Doanh Nghiệp/Dự Án Hiện Tại",
                    "Chế tạo bộ đòn bẩy giá – combo – đàm phán đầu vào – giữ chân khách hàng chạy ngay trên bảng P&L thực tế.",
                    [
                        ("biz13_d29_pricing_playbook_for_14_industries", "Khớp Chiến Lược Định Giá Phù Hợp Nhất Cho Từng Nhóm Ngành (Bán Lẻ Tần Suất Cao vs Dịch Vụ Kỹ Thuật vs B2B vs Phần Mềm)", "Biết ngành nào nên dùng gói Neo + Combo và ngành nào nên dùng định giá theo hiệu quả ROI", "Bảng tra nhanh chiến thuật định giá tối ưu theo từng loại hình sản phẩm", ["dinh_gia_theo_nganh", "chon_chien_thuat"], 3),
                        ("biz13_d30_quarterly_pricing_and_cost_review", "Nghi Thức Kiểm Điểm Giá Bán & Giá Vốn Hàng Quý: Phát Hiện SKU Bị Lạm Phát Ăn Mòn & Kèo B2B Lỗ Giờ Công", "Thiết lập lịch rà bảng giá đầu ra – đầu vào 1 quý/lần để biên lãi ròng không bị bào mòn theo năm", "Quy trình họp kiểm điểm Biên Lợi Nhuận hàng quý trong 60 phút", ["kiem_diem_gia_quy", "chong_bao_mon_bien"], 3),
                        ("biz13_d31_k13_full_review", "Ôn Tập Tổng Hợp Khóa 13: Đòn Bẩy Giá +5%, 8 Chiến Thuật Định Giá, 5 Biến Nhân Lợi Nhuận & Đàm Phán Nguồn BATNA", "Tổng duyệt toàn bộ kỹ năng biến cùng một lượng công sức thành lợi nhuận ròng cao vượt trội", "Tài liệu tóm tắt Cỗ Máy Tối Đa Hóa Lợi Nhuận 1 trang", ["review", "tong_on_khoa_13"], 3, "review"),
                        ("biz13_d32_k13_cap1_baseline_5_ways", "Capstone Khóa 13 (1/9): Đo Baseline 5 Biến Hiện Tại (`Leads – Tỷ Lệ Chốt – AOV – Tần Suất – Biên Lãi`) Trên Dự Án Thực", "Xác định biến nào đang là điểm yếu dễ cải thiện nhất để tạo bứt phá lãi ròng trong 90 ngày", "Bảng đo lường hiện trạng 5 biến lợi nhuận và mục tiêu tăng +10% mỗi biến", ["capstone", "do_5_bien_k13"], 4, "capstone"),
                        ("biz13_d33_k13_cap2_three_tier_pricing", "Capstone Khóa 13 (2/9): Thiết Kế Lại Bảng Giá 3 Tầng (`Good – Better – Best` + Neo Giá) Để Nâng AOV Ít Nhất 20%", "Cấu trúc rõ giá trị chênh lệch giữa 3 gói để thu phần thặng dư từ khách sẵn sàng chi cao", "Bảng giá 3 tầng hoàn chỉnh kèm luận cứ giá trị từng cấp", ["capstone", "bang_gia_3_tang_k13"], 4, "capstone"),
                        ("biz13_d34_k13_cap3_combo_and_order_bump", "Capstone Khóa 13 (3/9): Tạo 1 Combo Chủ Lực & 1 Sản Phẩm Bán Kèm (`Order Bump`) Biên Gộp ≥ 60%", "Thay thế khuyến mãi giảm giá trực tiếp bằng combo tặng/bán kèm nâng lãi gộp trên mỗi giỏ hàng", "Bảng tính biên gộp đơn hàng Trước và Sau khi có Combo & Order Bump", ["capstone", "combo_upsell_k13"], 4, "capstone"),
                        ("biz13_d35_k13_cap4_conversion_and_followup", "Capstone Khóa 13 (4/9): Chuẩn Hóa Kịch Bản Phản Hồi Trong 5 Phút, Theo Dõi 4 Điểm Chạm & Xử Lý Ép Giá `Give-Get`", "Thu hồi nhóm khách hỏi giá rồi im lặng và giữ giá trị hợp đồng không bị chém 15–20%", "Bộ kịch bản Sales & B2B Give-Get sử dụng trực tiếp cho đội bán hàng", ["capstone", "kich_ban_chot_don_k13"], 4, "capstone"),
                        ("biz13_d36_k13_cap5_supplier_batna_plan", "Capstone Khóa 13 (5/9): Lập Hồ Sơ `BATNA` 3 Nhà Cung Cấp & Danh Sách 5 Điều Khoản Đàm Phán Đầu Vào (Giảm Giá + Giãn Nợ)", "Mục tiêu giảm 3–6% giá vốn đáp kho hoặc tăng thêm 15 ngày công nợ DPO không lãi suất", "Đề cương đàm phán nhà cung cấp kèm mức quy đổi tiết kiệm tiền mặt", ["capstone", "dam_phan_nguon_k13"], 4, "capstone"),
                        ("biz13_d37_k13_cap6_winback_and_retainer", "Capstone Khóa 13 (6/9): Thiết Kế Chiến Dịch Kéo Lại Khách Cũ (`Win-Back`) & Gói Thuê Bao Bảo Trì/Tái Mua Định Kỳ", "Xây hệ thống thu lại doanh thu từ tệp khách hàng cũ mà không tốn tiền quảng cáo tìm mới", "Lịch chăm sóc 3 – 21 – 60 ngày kèm cấu trúc gói thuê bao hậu mãi", ["capstone", "winback_retainer_k13"], 4, "capstone"),
                        ("biz13_d38_k13_cap7_prune_80_20", "Capstone Khóa 13 (7/9): Thực Hành Cắt Tỉa 20% Mặt Hàng Hoặc Khách Hàng Ăn Mòn Biên Lãi & Kiểm Toán 10 Lỗ Rò Rỉ", "Giải phóng vốn và thời gian nhân sự khỏi những đầu việc nhiều khiếu nại mà lãi ròng âm", "Báo cáo cắt tỉa SKU/khách hàng yếu kèm ước lượng biên ròng tăng thêm", ["capstone", "cat_tia_80_20_k13"], 4, "capstone"),
                        ("biz13_d39_k13_cap8_profit_doubling_pnl", "Capstone Khóa 13 (8/9): Chạy Bảng P&L Mô Phỏng Tác Động Tổng Hợp Sau 6 Tháng Tối Ưu Hóa Đồng Bộ 5 Biến", "Chứng minh từng đồng tăng trưởng lợi nhuận ròng từ cải tiến nội tại không cần đốt tiền ads", "Bảng P&L đối chiếu Trước vs Sau Tối Ưu Hóa Lợi Nhuận", ["capstone", "pnl_nhan_lai_k13"], 4, "capstone"),
                        ("biz13_d40_k13_cap9_signoff", "Capstone Khóa 13 (9/9): Nghiệm Thu Cỗ Máy Tối Đa Hóa Lợi Nhuận Sẵn Sàng Chuyển Lãi Sang Tái Đầu Tư Tài Sản (K14)", "Hoàn thiện bước tạo tiền thặng dư tối đa trước khi bước vào nghệ thuật đầu tư và bảo vệ tài sản lâu dài", "Hồ sơ Tối Đa Hóa Lợi Nhuận Khóa 13 hoàn chỉnh", ["capstone", "nghiem_thu_khoa_13"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K14: Tái Đầu Tư Lợi Nhuận, Phân Tích Đầu Tư & Capstone Toàn Diện (40 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C14_SPEC = _cspec(
    "biz14_reinvestment_assets_master_capstone",
    "Khóa 14: Tái Đầu Tư Lợi Nhuận Kinh Doanh, Phân Tích Cổ Phiếu – BĐS Dòng Tiền & Đại Đồ Án Tổng Hợp Toàn Học Viện",
    "capstone",
    ["biz07_cashflow_pnl_owner_accounting", "biz08_market_dominance_seven_powers", "biz09_management_sop_shareholders_contracts", "biz13_profit_engine_pricing_b2b_deals"],
    "Tái đầu tư thặng dư kinh doanh sang Tiền gửi/Trái phiếu, ETF chỉ số, Phân tích Cổ phiếu giá trị (`P/E, P/B, ROE, FCF`), BĐS dòng tiền vs Đầu cơ, Chu kỳ lãi suất–lạm phát & Master Capstone 12 Tháng",
    "Chuyển hóa lợi nhuận kiếm được từ kinh doanh thành cỗ máy tài sản bền vững không mất vào cơn sốt đầu cơ, khép lại bằng Đại Đồ Án Tổng Hợp trọn bộ Học viện #16.",
    [
        make_chapter(
            "biz14_ch01_capital_allocation_and_asset_classes",
            "Chương 1: Phân Bổ Lợi Nhuận Doanh Nghiệp, Đọc Báo Cáo Cổ Phiếu Giá Trị, ETF & BĐS Dòng Tiền Thực (Day 1–21)",
            "Biết mang tiền lãi sạch từ kinh doanh đi đặt vào đâu để giữ sức mua trước lạm phát và sinh dòng tiền phụ bền vững.",
            [
                _bunit(
                    "biz14_u01_capital_allocation_and_financial_assets",
                    "5 Ngăn phân bổ lợi nhuận sau thuế, Phòng thủ lạm phát (Tiền gửi/Trái phiếu/Vàng/ETF) & Đọc báo cáo cổ phiếu giá trị (`P/E–P/B–ROE–FCF`)",
                    "Không bao giờ để 100% tiền tích lũy cả đời nằm trong duy nhất 1 kênh hoặc bị rút vào cơn sốt phong trào.",
                    [
                        ("biz14_d01_five_buckets_of_business_profit", "Làm Gì Với Lợi Nhuận Ròng Sau Thuế? 5 Ngăn Phân Bổ Vốn Chuẩn Của Chủ Doanh Nghiệp (`Dự Phòng – Tái Đầu Tư Lõi – Quỹ Cơ Hội – Tài Sản Dòng Tiền – Hưởng Thụ Có Kiểm Soát`)", "Thiết lập tỷ lệ chia tự động hàng quý để vừa mở rộng công ty chắc chắn vừa tích lũy gia sản bên ngoài", "Bảng quy tắc chia lợi nhuận 5 ngăn cho mức lãi 300tr, 1 tỷ và 3 tỷ/năm", ["5_ngan_phan_bo_lai", "tai_dau_tu_ben_vung"], 1),
                        ("biz14_d02_reinvest_inside_vs_invest_outside", "Khi Nào Nên Bơm Lãi Vào Chính Công Ty (`ROIC 30–60%`) Và Khi Nào Nên Rút Ra Mua Tài Sản Tài Chính Bên Ngoài?", "Nếu công ty đã bão hòa vùng hoặc tăng biên rủi ro, bơm thêm tiền có thể giảm ROIC; lúc đó rút ra đa dạng hóa là khôn ngoan nhất", "Bài tập so sánh ROIC tái đầu tư mở rộng nội tại vs đầu tư danh mục ngoài doanh nghiệp", ["roic_noi_tai", "khi_nao_rut_lai"], 1),
                        ("biz14_d03_cash_bond_gold_inflation_shield", "Vai Trò Của Tiền Gửi Ngân Hàng, Trái Phiếu Chuẩn & Vàng Trong Quỹ Phòng Thủ Lạm Phát: Đừng Nhầm 'Giữ Giá Trị' Với 'Tạo Lãi Cao'", "Hiểu rõ thanh khoản, rủi ro tổ chức phát hành trái phiếu doanh nghiệp riêng lẻ và giới hạn tỷ trọng phòng thủ", "Cấu trúc Quỹ Dự Phòng & Thanh Khoản 6–12 tháng an toàn thực tế tại Việt Nam 2025–2026", ["quy_phong_thu_lam_phat", "trai_phieu_tien_gui"], 1),
                        ("biz14_d04_index_etf_and_dca_discipline", "Quỹ Chỉ Số (`ETF`) & Chiến Lược Tích Sản Định Kỳ (`DCA`): Phương Án An Nhàn Cho Chủ Doanh Nghiệp Không Có Thời Gian Canh Bảng Giá", "Phí quản lý thấp, tự loại bỏ công ty yếu theo rổ chỉ số và tận dụng sức mạnh lãi kép dài hạn 10–15 năm", "Bảng mô phỏng đầu tư đều 10 triệu/tháng trong 15 năm dưới 3 mức tỷ suất sinh lời thực", ["etf_chi_so", "tich_san_dca"], 2),
                        ("biz14_d05_reading_stock_valuation_pe_pb_roe", "Đọc Nhanh Giá Trị Doanh Nghiệp Niêm Yết (`P/E`, `P/B`, `ROE`, `ROIC`): Mua Phần Sở Hữu Kinh Doanh Thật Chứ Không Mua Mã Chữ Nhảy Số", "Liên kết nguyên lý P&L và con hào ở Khóa 7–8 để chọn doanh nghiệp niêm yết có nợ thấp và ROE bền >15%", "Bài tập sàng lọc 3 doanh nghiệp cùng ngành bằng chỉ số P/E, P/B, ROE và tỷ lệ Nợ/Vốn chủ", ["co_phieu_gia_tri", "pe_pb_roe"], 2),
                        ("biz14_d06_free_cash_flow_dividend_quality", "Kiểm Tra Dòng Tiền Tự Do (`FCF = CFO - CapEx`) & Cổ Tức Tiền Mặt Thật: Bộ Lọc Chống Bẫy 'Giá Rẻ Ảo' (`Value Trap`)", "Công ty P/E rẻ nhưng FCF âm liên tục và không trả cổ tức tiền thật thường đang giấu vấn đề tái đầu tư tốn kém hoặc công nợ xấu", "Bảng đối chiếu 2 doanh nghiệp niêm yết dựa trên lịch sử FCF 5 năm và chi trả cổ tức", ["dong_tien_tu_do_fcf", "value_trap"], 2),
                        ("biz14_d07_speculation_crypto_leverage_traps", "Phân Biệt Rạch Ròi 'Đầu Tư Có Dòng Tiền / Nội Tại' Với 'Đầu Cơ Theo Sóng Tin Đồn, Crypto Đòn Bẩy & Phái Sinh Ngắn Hạn'", "Thừa nhận trung thực tính bất định và rủi ro mất trắng nếu dùng vốn kinh doanh cốt lõi đi giao dịch đòn bẩy ngắn hạn", "Quy tắc giới hạn tuyệt đối không quá 5% tài sản ròng nhàn rỗi cho tài sản rủi ro cực cao (hoặc 0%)", ["dau_tu_vs_dau_co", "quan_tri_tai_san_rui_ro"], 2, "pitfalls_debug"),
                        ("biz14_d08_interest_rate_credit_macro_cycles", "Đọc Chu Kỳ Lãi Suất – Lạm Phát – Tín Dụng Để Điều Chỉnh Tỷ Trọng Tiền Mặt Và Tài Sản Rủi Ro Theo Pha Vĩ Mô", "Nhận biết dấu hiệu thắt chặt tiền tệ (ưu tiên tiền mặt/giảm nợ) vs nới lỏng phục hồi sau đáy suy thoái", "Bảng phân bổ tài sản tham khảo qua 4 pha chu kỳ kinh tế vĩ mô (Đào tạo phân tích 2026)", ["chu_ky_tin_dung_vi_mo", "phan_bo_theo_pha"], 3),
                        ("biz14_d09_portfolio_rebalancing_once_a_year", "Kỷ Luật Tái Cân Bằng Danh Mục Mỗi Năm 1 Lần: Tự Động Bán Bớt Phần Tăng Quá Nóng Chuyển Sang Phần Đang Rẻ Hơn", "Thay vì đoán đỉnh đáy bằng cảm xúc, giữ tỷ trọng mục tiêu cố định (ví dụ 40% Đệm an toàn – 35% Cổ phiếu/ETF – 25% BĐS/Kinh doanh)", "Mô phỏng tái cân bằng danh mục định kỳ 1 năm/lần qua 1 chu kỳ thị trường biến động", ["tai_can_bang_danh_muc", "ky_luat_ty_trong"], 3),
                        ("biz14_d10_personal_investment_tax_vn_2026", "Hiểu Đúng Thuế Chuyển Nhượng Chứng Khoán, Cổ Tức Tiền Mặt & Giao Dịch Bất Động Sản Theo Luật VN 2025–2026", "Tính đúng chi phí giao dịch, thuế thu nhập từ đầu tư vốn vào tỷ suất lợi nhuận ròng thực nhận cuối cùng", "Bảng tính tỷ suất sinh lời ròng sau thuế & phí của 4 kênh tích sản tại VN 2026", ["thue_dau_tu_2026", "ty_suat_rong_sau_phi"], 3),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz14_u02_cashflow_real_estate_vs_speculation",
                    "Bất động sản dòng tiền (cho thuê tạo tiền thật) vs Đầu cơ đất nền ăn theo tin đồn & Đánh giá cơ hội đầu tư góp vốn SME",
                    "Chấm dứt ảo tưởng bất động sản chỉ có tăng chứ không nằm bất động nhiều năm nuốt lãi vay ngân hàng.",
                    [
                        ("biz14_d11_cashflow_re_vs_land_speculation", "Đối Chiếu 'Bất Động Sản Tạo Dòng Tiền Cho Thuê' vs 'Đầu Cơ Đất Nền Chờ Tăng Giá Theo Tin Đồn Quy Hoạch'", "Tính tỷ suất cho thuê ròng (`Cap Rate`), thời gian bỏ trống phòng và chi phí lãi vay ròng âm hàng tháng nếu giá đứng yên 5 năm", "Bảng P&L 5 năm so sánh Căn hộ/Nhà trọ cho thuê dòng tiền dương vs Lô đất vùng ven vay 60% nằm chờ sóng", ["bds_dong_tien", "dau_co_dat_nen"], 2),
                        ("biz14_d12_safe_leverage_rental_real_estate", "Quy Tắc Vàng Khi Mua Tài Sản Cho Thuê Có Vay Ngân Hàng: Tiền Thuê Hàng Tháng Phải ≥ 1.25× Gốc + Lãi Sau Khi Trừ Phòng Trống", "Không bao giờ gánh 'dòng tiền âm' quá 10% thu nhập ổn định hàng tháng để tránh mất trắng khi lãi suất tăng", "Bảng stress-test lãi suất tăng +3% và công suất thuê giảm còn 75% cho một tài sản cho thuê", ["don_bay_bds_an_toan", "stress_test_lai_suat"], 3),
                        ("biz14_d13_evaluating_angel_sme_deals", "Khi Có Tiền Rồi Được Bạn Bè Rủ Góp Vốn Làm Ăn: Bộ 10 Câu Thẩm Định Nhanh Để Không Mất Cả Tiền Lẫn Tình Bạn", "Kiểm tra xem người rủ đã bỏ tiền thật và toàn thời gian chưa, đã bán được đơn thật nào chưa, và bảng P&L có tính lương chủ chưa", "Phiếu thẩm định kèo góp vốn bạn bè 10 tiêu chí bắt buộc trước khi chuyển khoản", ["tham_dinh_gop_von", "tranh_mat_tien_ban_be"], 3),
                        ("biz14_d14_avoiding_high_yield_ponzi_traps", "Vạch Trần Các Dự Án Hứa Lãi Tĩnh '2–4%/Tháng Không Rủi Ro': Toán Học Cho Thấy Không Một Doanh Nghiệp Sạch Nào Trả Nổi 36–48%/Năm Đều Đặn", "Dùng câu hỏi duy nhất: 'Tiền lãi kia sinh ra từ khách hàng thật nào mua sản phẩm gì ở ngoài đời, cho xem dòng tiền vào?'", "Checklist 5 dấu hiệu mô hình lấy tiền người sau trả người trước (Ponzi) núp bóng kinh doanh", ["nhan_dien_ponzi", "giai_ao_lai_cao"], 3, "pitfalls_debug"),
                        ("biz14_d15_commercial_real_estate_owner_shop", "Bài Toán 'Tự Mua Mặt Bằng Mở Tiệm/Kho' vs 'Thuê Mặt Bằng & Đem Vốn Đi Quay Vòng Kinh Doanh Hoặc Đầu Tư Khác'", "So sánh `ROIC` khi chôn 5 tỷ vào mua nhà mở shop (lãi suất thuê tiết kiệm 6%/năm) vs thuê 25tr/tháng và đem 5 tỷ tạo dòng tiền", "Bảng tính Opportunity Cost giữa Mua Đứt Mặt Bằng vs Thuê Linh Hoạt cho SME", ["mua_vs_thue_mat_bang", "chi_phi_co_hoi"], 4),
                        ("biz14_d16_macro_asset_correlation_crisis", "Cạm Bẫy Tương Quan Khi Khủng Hoảng: Công Việc/Kinh Doanh Sụt Giảm Đúng Lúc Chứng Khoán Và Bất Động Sản Cùng Đóng Băng", "Nhấn mạnh vai trò sống còn của phần Tiền Mặt / Trái Phiếu Thanh Khoản Cao đứng độc lập với ngành nghề chính của bạn", "Kiểm tra mức độ tập trung rủi ro toàn bộ thu nhập + tài sản vào cùng một ngành (ví dụ làm xây dựng lại ôm toàn đất)", ["chong_trung_rui_ro_nganh", "da_dang_hoa_doc_lap"], 4),
                        ("biz14_d17_estate_and_tax_clean_legacy", "Chuẩn Hóa Giấy Tờ Tài Sản, Di Chúc Tài Chính & Danh Mục Tài Khoản Minh Bạch Cho Gia Đình", "Đảm bảo tài sản tích lũy cả đời có hồ sơ pháp lý rõ ràng, không đứng tên hộ phức tạp dẫn tới tranh chấp khi có biến cố", "Checklist hồ sơ tài sản gia đình an toàn pháp lý tại Việt Nam 2025–2026", ["minh_bach_tai_san", "phap_ly_gia_san"], 3),
                        ("biz14_d18_case_asset_allocation_10_years", "Case Study 10 Năm Hai Chủ Doanh Nghiệp Có Cùng Mức Lãi 1 Tỷ/Năm: Người A Rút 30% Xây Quỹ ETF + Nhà Cho Thuê vs Người B Đổ Hết Đánh Đất Vay Cao", "Theo dõi biến cố suy giảm chu kỳ năm thứ 7 và tài sản ròng còn lại sau 10 năm", "Bảng diễn biến tài sản ròng 10 năm của hai chiến lược tái đầu tư đối lập", ["case_tai_dau_tu_10_nam", "thang_vs_thua_tai_san"], 4),
                        ("biz14_d19_ten_commandments_business_wealth", "10 Nguyên Tắc Vàng Tổng Hợp Xuyên Suốt Cả 14 Khóa: Từ Kiếm Tiền Thực Tế → Dòng Tiền → Quản Trị → Tầm Nhìn → Bảo Toàn Gia Sản", "Đúc kết hệ tư tưởng kinh doanh tỉnh táo, thực dụng, thượng tôn pháp luật và bền vững qua mọi chu kỳ", "Bản tuyên ngôn 10 Nguyên tắc Kinh Doanh & Tài Chính Bền Vững", ["10_nguyen_tac_vang", "triet_ly_tai_chinh"], 3),
                        ("biz14_d20_full_academy_master_review", "Ôn Tập Tổng Hợp Toàn Học Viện (`K01 → K14`): Khớp Nối Lịch Sử – Xu Thế – Tầm Nhìn – Dòng Tiền – Thống Trị – Quản Trị – 14 Ngành – Đầu Tư", "Kiểm tra bức tranh tổng thể 14 khóa học như một hệ điều hành kinh doanh hoàn chỉnh từ số 0 đến tài sản bền vững", "Sơ đồ Master Mindmap kết nối trọn bộ 14 Khóa Học Viện #16", ["review", "tong_on_toan_hoc_vien"], 3, "review"),
                        ("biz14_d21_prep_master_capstone_brief", "Chuẩn Bị Đại Đồ Án Tốt Nghiệp (`Master Capstone` — 19 Ngày Thực Hành Từng Mảnh Ghép Thành 1 Hồ Sơ Doanh Nghiệp Hoàn Chỉnh)", "Chốt chọn duy nhất 1 dự án kinh doanh thực tế của riêng bạn (ở mức vốn cá nhân) để dựng toàn bộ hồ sơ 3 năm", "Bản đề cương Master Capstone gồm đủ 8 hợp phần tài chính, vận hành và đầu tư", ["de_cuong_master_capstone", "chuan_bi_do_an"], 3),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz14_ch02_master_academy_capstone",
            "Chương 2: Đại Đồ Án Tốt Nghiệp Toàn Học Viện — Kế Hoạch Kinh Doanh, P&L 12 Tháng 3 Kịch Bản, Quản Trị & Tái Đầu Tư (Day 22–40)",
            "Hoàn thiện bộ hồ sơ kinh doanh thực chiến sẵn sàng đem ra chạy thật ngay tuần tới, kiểm chứng đầy đủ bằng số liệu P&L, CCC, SOP, hợp đồng và danh mục tái đầu tư.",
            [
                _bunit(
                    "biz14_u03_master_capstone_build_1_to_10",
                    "Đại Đồ Án (Phần 1): Khảo sát nỗi đau – Chọn ngành từ 14 nhóm – Tầm nhìn Bán xẻng – Chiến lược Thống trị ngách & Kế hoạch 90 ngày vốn thấp",
                    "Xây xong toàn bộ phần chiến lược kinh doanh, định vị, kênh phân phối và kiểm chứng thực địa 14 ngày đầu.",
                    [
                        ("biz14_d22_mcap01_founder_audit_and_goal", "Master Capstone (1/19): Hồ Sơ Xuất Phát Điểm Cá Nhân (Vốn Sạch – Kỹ Năng – Nấc Vốn K11 – Mục Tiêu Dòng Tiền 12–36 Tháng)", "Chốt giới hạn lỗ tối đa chịu được và nguồn tiền sinh hoạt độc lập không rút vào tiền hàng", "Hồ sơ Xuất Phát Điểm & Cam Kết Kỷ Luật Vốn Dự Án", ["capstone", "xuat_phat_diem_mcap"], 3, "capstone"),
                        ("biz14_d23_mcap02_industry_pain_selection", "Master Capstone (2/19): Chốt Ngành Kinh Doanh Từ Bản Đồ 14 Nhóm Ngành (K12) & Xác Minh Nỗi Đau Trả Tiền Thật (K01)", "Ghi rõ đối tượng khách mua ngay, lý do họ không hài lòng với giải pháp cũ và 10 phỏng vấn thực tế", "Báo cáo lựa chọn Ngành & Painkiller Score của Khách Mục Tiêu", ["capstone", "chon_nganh_noi_dau_mcap"], 4, "capstone"),
                        ("biz14_d24_mcap03_trend_and_12_invariants", "Master Capstone (3/19): Kiểm Định Ý Tưởng Qua La Bàn `12 Điểm Chung + 5 Tín Hiệu Xu Thế` (K05) Để Tránh Đu Đỉnh Fad", "Chứng minh mô hình đứng ở pha sớm/tăng trưởng và có ít nhất 2 lực đẩy cấu trúc 5–10 năm", "Báo cáo La Bàn Xu Thế 12+5 kèm điểm số từng quy luật bất biến", ["capstone", "la_ban_xu_the_mcap"], 4, "capstone"),
                        ("biz14_d25_mcap04_vision_pick_shovel_inversion", "Master Capstone (4/19): Thiết Kế Tầm Nhìn 5 Năm Theo `Bezos Bất Biến + Bán Xẻng + Inversion` (K06)", "Liệt kê 3 thứ không đổi trong 10 năm, vị trí thu phí lặp lại và danh sách 10 rủi ro cấm phạm phải", "Bản đồ Tầm Nhìn 5 Năm & Inversion Guardrails của dự án", ["capstone", "tam_nhin_inversion_mcap"], 4, "capstone"),
                        ("biz14_d26_mcap05_dominance_two_powers", "Master Capstone (5/19): Chọn Bãi Đổ Bộ Độc Chiếm Ngách Đầu Tiên (`Bowling Pin`) & 2 Quyền Lực Trong `7 Powers` (K08)", "Thiết kế rào cản chi phí chuyển đổi, nguồn cung độc quyền hoặc phản định vị không cho đối thủ lớn sao chép dễ dàng", "Hồ sơ Chiến lược Bãi Đổ Bộ & 2 Quyền Lực Thống Trị Ngách", ["capstone", "thong_tri_ngach_mcap"], 4, "capstone"),
                        ("biz14_d27_mcap06_offer_3tier_pricing", "Master Capstone (6/19): Thiết Kế Lời Chào Hàng 3 Tầng (`Good–Better–Best`), Combo & Chính Sách Đảo Ngược Rủi Ro (K13)", "Nâng giá trị đơn hàng trung bình và bảo vệ biên lãi gộp không phụ thuộc giảm giá phá thị trường", "Bảng Giá 3 Tầng + Combo + Chính Sách Bảo Hành/Đổi Trả", ["capstone", "offer_bang_gia_mcap"], 4, "capstone"),
                        ("biz14_d28_mcap07_distribution_hybrid_omo", "Master Capstone (7/19): Thiết Kế Kênh Bán Hàng Đa Tầng (`Không Ads Ban Đầu + Kênh Sở Hữu Riêng + Đối Tác B2B`)", "Kết hợp mô hình OMO/không mặt bằng đắt đỏ với quy trình chuyển khách về kênh chăm sóc trực tiếp", "Sơ đồ Phễu Kênh Bán Hàng & Chiến Thuật 50 Khách Đầu Tiên", ["capstone", "kenh_ban_hang_mcap"], 4, "capstone"),
                        ("biz14_d29_mcap08_unit_economics_proof", "Master Capstone (8/19): Chứng Minh Kinh Tế Học Đơn Vị (`Unit Economics`) Bằng Số Tiền VNĐ Thật Đến Từng Đồng Phí", "Tính đủ Giá vốn đáp kho, Phí sàn/Ads/Hoa hồng, Hoàn đơn, Thuế 2026 và Đóng gói/Vận chuyển", "Bảng tính Unit Economics & Điểm Hòa Vốn Đơn Hàng (P&L 1 Đơn)", ["capstone", "unit_economics_mcap"], 4, "capstone"),
                        ("biz14_d30_mcap09_14day_test_validation", "Master Capstone (9/19): Lập Kế Hoạch Kiểm Chứng Thị Trường 14 Ngày Vốn Dưới 5 Triệu & Ngưỡng `Go / Pivot / Kill`", "Xác định cách thu tiền cọc/đơn thử ngay trước khi nhập lô lớn hoặc ký thuê mặt bằng dài hạn", "Kế hoạch Action 14 Ngày Kiểm Chứng Thực Chiến", ["capstone", "kiem_chung_14_ngay_mcap"], 4, "capstone"),
                        ("biz14_d31_mcap10_supplier_batna_plan", "Master Capstone (10/19): Chốt Nguồn Cung 70/30 Dự Phòng, Hồ Sơ `BATNA` & Điều Khoản Công Nợ `DPO` Nhà Cung Cấp (K13)", "Đảm bảo luôn có nhà cung cấp phụ dự phòng 30% và lộ trình mở khóa tín dụng mua hàng sau 90 ngày", "Hồ sơ Chiến lược Nguồn Hàng & Đàm Phán DPO", ["capstone", "nguon_hang_batna_mcap"], 4, "capstone"),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz14_u04_master_capstone_build_11_to_19_signoff",
                    "Đại Đồ Án (Phần 2): P&L 12 Tháng 3 Kịch Bản – Dự Báo 13 Tuần – Bộ SOP & Hợp Đồng Cổ Đông – Danh Mục Tái Đầu Tư & Bảo Vệ Tốt Nghiệp",
                    "Hoàn chỉnh phần xương sống tài chính, pháp lý, nhân sự và bảo toàn gia sản để chính thức tốt nghiệp Học viện #16.",
                    [
                        ("biz14_d32_mcap11_pnl_12_months_base", "Master Capstone (11/19): Dựng Bảng `P&L` & `Lưu Chuyển Tiền Tệ` 12 Tháng Cho Kịch Bản Cơ Sở (Chuẩn TT133/TT200 2026)", "Bao gồm đầy đủ lương điều hành chủ, khấu hao thiết bị, dự phòng bảo hành/hàng lỗi và nghĩa vụ thuế VN 2026", "Bảng tính P&L + Dòng Tiền 12 Tháng Kịch Bản Cơ Sở", ["capstone", "pnl_12_thang_co_so_mcap"], 4, "capstone"),
                        ("biz14_d33_mcap12_three_scenarios_pnl", "Master Capstone (12/19): Mở Rộng Thành 3 Kịch Bản Đầy Đủ (`Tốt +30% / Cơ Sở / Xấu -35% Doanh Thu`) & Điểm Cắt Lỗ", "Chứng minh trong kịch bản xấu nhất, quỹ dự phòng và cắt định phí vẫn giữ công ty không phá sản", "Bảng so sánh P&L & Cashflow 3 Kịch Bản Tốt – Cơ Sở – Xấu", ["capstone", "3_kich_ban_pnl_mcap"], 4, "capstone"),
                        ("biz14_d34_mcap13_ccc_and_13week_radar", "Master Capstone (13/19): Xây Bảng Dự Báo Dòng Tiền `13 Tuần` Đầu & Kế Hoạch Rút Ngắn `CCC` Về Dương Nhẹ Hoặc Âm", "Khóa sẵn quy trình đối soát tiền hàng ngày và xử lý hàng tồn chậm trước ngày 45", "Bảng 13-Week Rolling Cashflow & Checklist Kiểm Soát Kho/Công Nợ", ["capstone", "13_tuan_ccc_mcap"], 4, "capstone"),
                        ("biz14_d35_mcap14_legal_tax_and_contracts", "Master Capstone (14/19): Chốt Dấu Chân Pháp Lý (`Hộ KD vs Công Ty 2026`), Bộ Hợp Đồng Bảo Vệ Mặt Bằng/B2B & Quy Chế Cổ Đông `Vesting`", "Loại bỏ hoàn toàn chia cổ phần 50/50 cảm tính, khóa điều khoản Buy-Sell và nghiệm thu 3 đợt", "Bộ Hồ Sơ Pháp Lý – Thuế 2026 – Hợp Đồng Bảo Vệ & Cổ Đông", ["capstone", "phap_ly_co_dong_mcap"], 4, "capstone"),
                        ("biz14_d36_mcap15_sop_team_ai_dashboard", "Master Capstone (15/19): Đóng Gói Bộ 5 SOP Cốt Lõi, Sơ Đồ Nhân Sự + Trợ Lý AI & `Dashboard 5 Chỉ Số Tuần` (K09)", "Đảm bảo khả năng nhân bản lên 2–3 điểm hoặc mở rộng quy mô mà chủ không kiệt sức làm thuê cho chính mình", "Bộ SOP + KPI Gắn Lãi Thực + Dashboard Quản Trị Tuần", ["capstone", "sop_dashboard_mcap"], 4, "capstone"),
                        ("biz14_d37_mcap16_15_signals_self_audit", "Master Capstone (16/19): Gắn Chốt Chặn '15 Dấu Hiệu Đứt Dòng Tiền' & Quy Trình Cấp Cứu 48 Giờ Vào Điều Lệ Vận Hành", "Xác định rõ các ngưỡng đỏ tài chính buộc cả đội lập tức dừng mở rộng để bảo toàn tiền mặt", "Bảng Điều Lệ Cảnh Báo Đỏ & Giao Thức Ứng Phó Khủng Hoảng", ["capstone", "15_dau_hieu_mcap"], 4, "capstone"),
                        ("biz14_d38_mcap17_five_profit_ways_6m", "Master Capstone (17/19): Lập Kế Hoạch Tối Ưu `5 Biến Nhân Lợi Nhuận` Cho Tháng Thứ 6–12 Sau Khi Vận Hành Ổn Định", "Cài đặt lịch Win-Back khách cũ, tăng giá theo giá trị nâng cấp và đàm phán lại giá vốn lô lớn", "Lộ trình Nhân Đôi Biên Lãi Ròng Giai Đoạn Tháng 6–12", ["capstone", "toi_uu_5_bien_mcap"], 4, "capstone"),
                        ("biz14_d39_mcap18_wealth_reinvestment_plan", "Master Capstone (18/19): Thiết Kế Quỹ Phân Bổ Lãi Sau Thuế `5 Ngăn` & Danh Mục Tái Đầu Tư Tài Sản (`ETF – Cổ Phiếu FCF – BĐS Dòng Tiền`)", "Xây lộ trình rút lãi sạch định kỳ ra túi gia sản an toàn độc lập với rủi ro kinh doanh (lưu ý khung tham khảo đào tạo 2026)", "Kế hoạch Chuyển Hóa Lợi Nhuận Thành Tài Sản Bền Vững 3–5 Năm", ["capstone", "tai_dau_tu_tai_san_mcap"], 4, "capstone"),
                        ("biz14_d40_mcap19_grand_graduation_pitch", "Master Capstone (19/19): Tổng Duyệt Toàn Bộ Hồ Sơ Doanh Nghiệp Hoàn Chỉnh & Lễ Tốt Nghiệp Đại Học Viện Kinh Doanh #16", "Kiểm tra sự ăn khớp giữa cả 14 khóa từ Khởi điểm 0đ, Lịch sử – Xu thế, Tầm nhìn, Dòng tiền P&L, Quản trị – Thống trị đến Tái đầu tư bền vững", "Bản Tổng Kết Chiến Lược & Kế Hoạch Hành Động Ngày 1 Sau Tốt Nghiệp Học Viện #16", ["capstone", "tot_nghiep_hoc_vien_16"], 3, "capstone"),
                    ],
                    diff="advanced",
                ),
            ],
        ),
    ],
)

COURSES_PART3: list[dict[str, Any]] = [
    C11_SPEC,
    C12_SPEC,
    C13_SPEC,
    C14_SPEC,
]
