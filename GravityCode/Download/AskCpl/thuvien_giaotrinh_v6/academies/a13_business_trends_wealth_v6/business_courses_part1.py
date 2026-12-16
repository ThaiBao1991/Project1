"""Courses K01-K05 for Academy 16 (`a13_business_trends_wealth_v6`, track: `business_finance`)."""

from __future__ import annotations

from typing import Any

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, make_unit, make_day

ARCH = "business_management"
PMODE = "business_finance"
DEFAULT_MATS = [
    "Bảng tính P&L, Dòng tiền & Điểm hòa vốn (VNĐ/USD)",
    "Bộ chỉ số Unit Economics (`CAC`, `LTV`, `CCC`, Biên gộp/ròng)",
    "Khung phân tích Case Study Thắng–Thua & chuẩn kế toán/luật VN 2025–2026",
]


def _bunit(
    uid: str,
    title: str,
    goal: str,
    rows: list[tuple],
    *,
    diff: str = "intermediate",
) -> dict[str, Any]:
    cycle = ("concept", "worked_example", "lab_practice", "lab_practice", "pitfalls_debug")
    days: list[dict[str, Any]] = []
    for idx, row in enumerate(rows):
        tid, dtitle, scope, proj, kws, lv = row[:6]
        explicit_lt = row[6] if len(row) > 6 and row[6] else None
        lt = cycle[idx % len(cycle)] if explicit_lt in (None, "", "implementation") else explicit_lt
        rf = row[7] if len(row) > 7 else None
        days.append(
            make_day(
                tid,
                dtitle,
                scope,
                proj,
                keywords=kws,
                difficulty=lv,
                lesson_type=lt,
                risk_flags=rf,
                archetype=ARCH,
                pedagogy_mode=PMODE,
                materials=DEFAULT_MATS,
            )
        )
    return make_unit(uid, title, goal, days, difficulty=diff)


def _cspec(
    course_id: str,
    title: str,
    category: str,
    prereqs: list[str],
    domain: str,
    summary: str,
    chapters: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "course_id": course_id,
        "title": title,
        "archetype": ARCH,
        "pedagogy_mode": PMODE,
        "category": category,
        "prerequisites_courses": prereqs,
        "minutes_per_day": 60,
        "domain": domain,
        "summary": summary,
        "learning_outcomes": [
            f"Phân tích bản chất kinh tế, bảng tính Lời–Lỗ (P&L) bằng số tiền thật và cơ chế dòng tiền của {title}.",
            "Đối chiếu ít nhất 1 ca thành công và 1 ca thất bại để nhận diện điểm gãy dòng tiền, định giá và mô hình.",
        ],
        "hardware_notes": [
            "Tài liệu phục vụ đào tạo phân tích kinh doanh & quản trị tài chính thực nghiệm; không thay thế tư vấn đầu tư, thuế hoặc pháp lý chính thức.",
            "Các ví dụ thuế, hộ kinh doanh, doanh nghiệp và cạnh tranh tham chiếu khung quy định Việt Nam hiệu lực 2025–2026.",
        ],
        "chapters": chapters,
    }


# ═══════════════════════════════════════════════════════════════════════════
# K01: Từ Khó Khăn & Điểm Đau Đến Ý Tưởng Không Đốt Vốn (42 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C01_SPEC = _cspec(
    "biz01_pain_idea_validation",
    "Khóa 1: Từ Khó Khăn, Điểm Đau Thị Trường Đến Kiểm Chứng Ý Tưởng Không Đốt Vốn",
    "foundation",
    [],
    "Khởi sự từ khó khăn, Phân loại Nỗi đau trả tiền, Định giá giá trị, 7 phương pháp kiểm chứng 0đ–5 triệu VNĐ & Unit Economics sơ bộ",
    "Giải mã hành trình thực tế từ lúc thiếu vốn và bí ý tưởng đến lúc tìm ra nhu cầu có người chịu trả tiền, thử nghiệm chi phí thấp trước khi bỏ tiền lớn.",
    [
        make_chapter(
            "biz01_ch01_pain_scarcity_opportunity",
            "Chương 1: Tư Duy Từ Khó Khăn, Nỗi Đau Thật & Kinh Tế Học Đơn Vị Sơ Bộ (Day 1–21)",
            "Chuyển hóa thiếu vốn thành kỷ luật chọn đúng ngách nhỏ có dòng tiền dương sớm thay vì chạy theo ý tưởng viển vông.",
            [
                _bunit(
                    "biz01_u01_pain_discovery_and_illusions",
                    "Giải phẫu nỗi đau trả tiền, Tách 'Muốn' vs 'Phải mua ngay' & Lọc 6 ý tưởng đốt tiền",
                    "Nhận diện bài toán khách hàng chi tiền ngay trong tuần đầu và loại bỏ các ý tưởng chỉ nhận lời khen xã giao.",
                    [
                        ("biz01_d01_scarcity_to_leverage", "Khởi Sự Từ Lúc Khó Khăn: Biến Hạn Chế Vốn Thành Kỷ Luật Sinh Tồn & Chọn Mô Hình Quay Vòng Nhanh", "Vì sao thiếu vốn ép bạn tránh bẫy định phí cao và bán trước khi nhập kho", "Bảng đối chiếu 3 kịch bản khởi sự vốn 2tr vs 50tr vs 500tr", ["von_nho", "ky_luat_dong_tien"], 1),
                        ("biz01_d02_vitamin_vs_painkiller", "Phân Biệt Ý Tưởng 'Vitamin' Dễ Bị Cắt Giảm Và 'Thuốc Giảm Đau Khẩn Cấp' Khách Buộc Phải Trả Tiền", "Khảo sát 4 dấu hiệu nỗi đau cấp bách: tần suất, thiệt hại nếu chậm xử lý, ngân sách sẵn có, người quyết chi", "Phiếu chấm điểm 10 ý tưởng theo thang Painkiller Score", ["painkiller_vitamin", "nhu_cau_that"], 1),
                        ("biz01_d03_mom_test_interview", "Nghệ Thuật Hỏi Khách Hàng Không Lừa Mình ('The Mom Test'): Bỏ Câu Hỏi Giả Định Để Lấy Sự Thật Lịch Sử Chi Tiêu", "Chỉ hỏi hành vi đã chi tiền trong 90 ngày qua thay vì hỏi 'bạn có mua không'", "Kịch bản 8 câu hỏi phỏng vấn 10 khách hàng mục tiêu", ["mom_test", "khao_sat_khach"], 1),
                        ("biz01_d04_six_cash_burn_illusions", "6 Ảo Tưởng Khiến Người Mới Mất Trắng Vốn Đầu Đời: Thuê Mặt Bằng Đẹp Trước Khi Có Khách & Ôm Hàng Sỉ Giá Rẻ", "Tính toán dòng tiền lỗ thực tế khi ký hợp đồng thuê 6 tháng mà chưa kiểm chứng chuyển đổi", "Bảng giải phẫu P&L ca quán trà sữa đốt 350 triệu sau 4 tháng", ["bay_mat_bang", "ton_kho_chet"], 1, "pitfalls_debug"),
                        ("biz01_d05_niche_pond_vs_red_ocean", "Chiến Lược Ao Cá Nhỏ Giàu Biên Lãi: Vì Sao Vốn Ít Tuyệt Đối Không Đấu Giá Trực Diện Với Ông Lớn", "Tìm ngách địa lý, phân khúc B2B hẹp hoặc bài toán hậu mãi bị ông lớn bỏ rơi", "Bản đồ cắt ngách 3 tầng cho 5 ngành phổ thông tại Việt Nam", ["ngach_thi_truong", "tranh_chien_tranh_gia"], 1),
                        ("biz01_d06_cash_now_vs_asset_later", "Tách Rạch Ròi 'Việc Kiếm Tiền Ngay Nuôi Miệng' Và 'Xây Tài Sản Sinh Lời Dài Hạn' Trong 12 Tháng Đầu", "Cơ cấu 70% nguồn lực cho dòng tiền ngắn hạn và 30% tích lũy khách hàng/quy trình", "Kế hoạch 2 đường ray thu nhập cá nhân 12 tháng", ["dong_tien_ngan_han", "xay_tai_san"], 2),
                        ("biz01_d07_job_to_be_done", "Khung 'Việc Cần Hoàn Thành' (`Jobs To Be Done`): Khách Mua Lỗ Khoan Hay Mua Mũi Khoan?", "Phân tích động lực thực dụng, xã hội và cảm xúc đứng sau quyết định rút ví", "Bảng giải mã JTBD cho 3 sản phẩm tiêu dùng và dịch vụ", ["jtbd", "gia_tri_khach_hang"], 2),
                        ("biz01_d08_market_sizing_bottom_up", "Ước Lượng Quy Mô Ngách Từ Dưới Lên (`Bottom-Up`): Đếm Số Khách Có Khả Năng Chi Trả Trong Bán Kính Thực", "Loại bỏ kiểu ước tính '100 triệu dân chỉ cần 1% là giàu' bằng số liệu đếm thực địa", "Bảng tính SAM/SOM đáy cho 1 cửa hàng hoặc 1 dịch vụ địa phương", ["bottom_up_sizing", "quy_mo_ngach"], 2),
                        ("biz01_d09_competitor_leak_audit", "Đọc Đánh Giá 1–2 Sao Của Đối Thủ Để Nhặt Nỗi Đau Còn Bỏ Ngỏ Với Chi Phí Nghiên Cứu 0 Đồng", "Tổng hợp phàn nàn lặp lại về giao hàng, bảo hành, minh bạch giá để biến thành lợi thế", "Báo cáo phân tích 50 review xấu của 3 đối thủ đầu ngành", ["phan_tich_doi_thu", "lo_hong_dich_vu"], 2),
                        ("biz01_d10_quick_unit_economics", "Kinh Tế Học Đơn Vị Sơ Bộ (`Unit Economics`): Một Đơn Hàng Lãi Bao Nhiêu Trước Khi Nghĩ Chuyện Mở Rộng?", "Tính nhanh Giá bán - Giá vốn - Vận chuyển - Hoàn đơn - Quảng cáo trên đúng 1 đơn vị", "Bảng tính Unit Economics 1 sản phẩm và 1 gói dịch vụ", ["unit_economics", "bien_loi_nhuan"], 2),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz01_u02_zero_to_five_million_validation",
                    "7 Phương pháp kiểm chứng ý tưởng với 0đ – 5 triệu VNĐ (Pre-order, Concierge MVP, Smoke Test & Chốt đơn trước khi nhập)",
                    "Biết chính xác thị trường có rút tiền thật hay không chỉ trong 7–14 ngày với rủi ro tối thiểu.",
                    [
                        ("biz01_d11_pre_order_deposit", "Kiểm Chứng Bằng Đặt Cọc Trước (`Pre-Order`): Chỉ Sản Xuất Hoặc Nhập Hàng Khi Đã Có Tiền Cọc Thật", "Cách cấu trúc ưu đãi đặt sớm, cam kết hoàn tiền 100% và minh bạch tiến độ giao", "Kịch bản mở bán Pre-order 20 suất đầu tiên không cần kho", ["pre_order", "ban_truoc_nhap_sau"], 1),
                        ("biz01_d12_concierge_mvp", "Thử Nghiệm Thủ Công (`Concierge MVP`): Làm Bằng Tay 10 Khách Đầu Để Hiểu Quy Trình Trước Khi Thuê Hay Viết App", "Dùng Zalo, Google Sheet và sức người kiểm chứng giá trị cốt lõi trong 48 giờ", "Quy trình phục vụ thủ công 5 khách đầu tiên và nhật ký điểm nghẽn", ["concierge_mvp", "kiem_chung_nhanh"], 2),
                        ("biz01_d13_smoke_test_landing", "Kiểm Chứng Cầu Thực Với Trang Đích Ngắn (`Smoke Test`): Đo Tỷ Lệ Bấm Mua Và Để Lại Số Điện Thoại Với 500 Nghìn Quảng Cáo", "Phân biệt lượt thích ảo với hành động bấm đặt hàng hoặc chuyển cọc giữ chỗ", "Mẫu landing test 2 phiên bản thông điệp và bảng đo CPA", ["smoke_test", "do_chuyen_doi"], 2),
                        ("biz01_d14_brokering_zero_inventory", "Bán Hàng Qua Đối Tác Có Sẵn Kho (`Zero-Inventory Brokering`): Lấy Đơn Hàng Thật Trước Khi Đàm Phán Sỉ", "Thỏa thuận hoa hồng hoặc giá bán buôn theo từng đơn lẻ trong giai đoạn dò thị trường", "Hợp đồng cộng tác đơn giản và bảng tính lãi/lỗ 10 đơn đầu", ["zero_inventory", "moi_gioi_don_hang"], 2),
                        ("biz01_d15_micro_batch_test", "Nhập Lô Vi Mô 5–20 Sản Phẩm Hoặc Chạy Ca Dịch Vụ Cuối Tuần: Giới Hạn Thua Lỗ Tối Đa Dưới 3 Triệu VNĐ", "Tính điểm thoát hàng thanh lý ngay từ lúc mua vào để không chết chìm cùng lô thử", "Bảng kế hoạch nhập lô nhỏ kèm ngưỡng cắt lỗ trong 14 ngày", ["micro_batch", "gioi_han_rui_ro"], 2),
                        ("biz01_d16_b2b_pilot_loi", "Chốt Hợp Đồng Thử Nghiệm Có Trả Phí (`Paid Pilot`) Với Doanh Nghiệp Nhỏ Thay Vì Làm Miễn Phí Mất Giá Trị", "Thiết kế gói thử 14–30 ngày thu phí tượng trưng nhưng đủ đo lường hiệu quả ROI cho khách", "Đề xuất Paid Pilot 1 trang và tiêu chí nghiệm thu lên hợp đồng năm", ["paid_pilot", "khach_b2b_dau_tien"], 2),
                        ("biz01_d17_signal_vs_noise_metrics", "Đọc Kết Quả Thử Nghiệm: Ngưỡng Tỷ Lệ Chốt, Thời Gian Quay Vòng Tiền & Khi Nào Phải Dừng/Xoay Trục Ngay", "Đặt trước tiêu chí Go / Pivot / Kill bằng con số cụ thể để tránh cố đấm ăn xôi", "Bảng quyết định Go/Pivot/Kill sau 14 ngày test thị trường", ["go_pivot_kill", "tieu_chi_dung"], 2),
                        ("biz01_d18_pivot_anatomy", "Nghệ Thuật Xoay Trục Thông Minh (`Pivot`): Giữ Khách Hàng Hay Giữ Sản Phẩm Khi Dữ Liệu Phản Bác Giả Định Ban Đầu", "Phân tích ca xoay trục thành công từ phần mềm đặt bàn sang giao hàng và ca xoay trục lan man mất vốn", "Ma trận 6 kiểu Pivot và hồ sơ quyết định xoay trục 14 ngày", ["pivot_kinh_doanh", "xoay_truc_dung_luc"], 2),
                        ("biz01_d19_first_ten_referral", "Biến 10 Khách Hàng Trả Tiền Đầu Tiên Thành Cỗ Máy Giới Thiệu Tự Nhiên Với Chi Phí Marketing Gần Bằng 0", "Thiết kế trải nghiệm vượt kỳ vọng ở điểm chạm giao nhận và chính sách tri ân hai chiều", "Quy trình chăm sóc sau bán 3 ngày – 14 ngày kéo đơn giới thiệu", ["ten_khach_dau_tien", "truyen_mieng"], 2),
                        ("biz01_d20_validate_pitfalls", "5 Bẫy Phá Hỏng Giai Đoạn Kiểm Chứng: Đốt Tiền Thiết Kế Logo, Nhập Bao Bì Số Lượng Tối Thiểu MOQ Quá Cao", "Kiểm tra các khoản chi hình thức không tạo ra 1 đồng doanh thu trong 30 ngày đầu", "Danh sách kiểm cắt bỏ 70% chi phí khai trương thừa", ["bay_mo_hinh", "toi_gian_chi_phi"], 2, "pitfalls_debug"),
                        ("biz01_d21_ch01_review", "Ôn Tập Nửa Đầu Khóa 1: Khung Lọc Nỗi Đau, Unit Economics & Bộ Công Cụ Test Thị Trường Dưới 5 Triệu", "Tổng hợp nguyên tắc loại bỏ ý tưởng cảm tính và khóa chỉ số kiểm chứng thực tế", "Bộ checklist thẩm định nhanh 1 ý tưởng kinh doanh trong 30 phút", ["review", "tham_dinh_y_tuong"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz01_ch02_positioning_offer_validation_capstone",
            "Chương 2: Thiết Kế Lời Chào Hàng Không Thể Từ Chối, Chống Ép Giá & Đồ Án Kiểm Chứng Thực Tế (Day 22–42)",
            "Chuyển ý tưởng đã kiểm chứng thành gói chào hàng rõ ràng, định giá đủ lãi và hoàn thiện bộ hồ sơ kiểm chứng 30 ngày.",
            [
                _bunit(
                    "biz01_u03_offer_design_and_early_sales",
                    "Thiết kế gói chào hàng (Offer Design), Kênh bán đầu tiên, Đàm phán thử & Dòng tiền 30 ngày đầu",
                    "Tạo gói sản phẩm/dịch vụ dễ hiểu, có lợi thế rõ ràng so với mặt bằng chung và chốt những đơn hàng thực thụ đầu tiên.",
                    [
                        ("biz01_d22_irresistible_offer_stack", "Cấu Trúc Lời Chào Hàng Khó Từ Chối: Đổi Từ 'Bán Sản Phẩm Rời' Sang 'Giải Pháp Trọn Gói Kèm Bảo Hành Rủi Ro'", "Áp dụng công thức Giá trị = (Kết quả mơ ước x Xác suất đạt) / (Thời gian chờ x Công sức)", "Bảng tái thiết kế 1 lời chào hàng phổ thông thành Offer biên lãi cao hơn 25%", ["offer_design", "de_nghi_hap_dan"], 2),
                        ("biz01_d23_risk_reversal_guarantees", "Đảo Ngược Rủi Ro Cho Người Mua Mới: Cách Dùng Cam Kết Dùng Thử, Đổi Trả Hoặc Bảo Hành Mà Không Bị Trục Lợi", "Tính trước tỷ lệ hoàn trả (ví dụ 3–5%) vào giá bán để tự tin cam kết mạnh hơn đối thủ", "Bảng tính điểm hòa vốn khi áp dụng chính sách dùng thử 7 ngày", ["risk_reversal", "cam_ket_bao_hanh"], 2),
                        ("biz01_d24_zero_ad_customer_channels", "7 Kênh Tiếp Cận 50 Khách Hàng Đầu Tiên Với Ngân Sách 0 Đồng Quảng Cáo Trả Phí", "Tận dụng tiếp cận trực tiếp, cộng đồng chuyên môn, đối tác bổ trợ tệp khách và tìm kiếm tự nhiên", "Kế hoạch 14 ngày chạm 50 khách mục tiêu theo 3 kênh không tốn ads", ["kenh_0_dong", "tim_khach_dau_tien"], 2),
                        ("biz01_d25_price_floor_markup_margin", "Tính Đúng Giá Bán Để Không Lỗ Ngầm: Phân Biệt Đánh Dấu Giá (`Markup`) Và Biên Lợi Nhuận (`Margin`) Bằng Số Thật", "Sửa lỗi kinh điển lấy giá vốn nhân 1.3 mà sau phí sàn/thuế/khuyến mãi thành lỗ vốn", "Bảng công thức Markup vs Margin cho hàng hóa 50k, 500k và 5 triệu", ["markup_vs_margin", "dinh_gia_ban"], 2),
                        ("biz01_d26_handling_first_objections", "Xử Lý 5 Phản Đối Kinh Điển Khi Bán Đơn Đầu ('Đắt Quá', 'Để Suy Nghĩ Đã', 'Chưa Tin Shop Mới')", "Chuyển trọng tâm từ cãi giá sang làm rõ giá trị tổn thất nếu không giải quyết vấn đề", "Bộ 5 kịch bản đối thoại xử lý từ chối có số liệu chứng minh", ["xu_ly_tu_choi", "ban_hang_dau_doi"], 3),
                        ("biz01_d27_cash_cycle_first_30_days", "Sổ Thu – Chi Hàng Ngày Trong 30 Ngày Thử Nghiệm: Quy Tắc Tách Tiền Riêng Ngay Từ Đồng Doanh Thu Đầu Tiên", "Tuyệt đối không trộn tiền hàng với tiền sinh hoạt gia đình; chốt quỹ vốn lưu động tối thiểu", "Mẫu sổ dòng tiền 30 ngày khởi sự và quy tắc rút lương chủ", ["tach_tien_ca_nhan", "so_dong_tien_30_ngay"], 2),
                        ("biz01_d28_supplier_trial_terms", "Đàm Phán Với Nhà Cung Cấp Khi Đơn Còn Nhỏ: Xin Hàng Mẫu, Đổi Size/Mẫu Chậm & Ký Gửi Một Phần", "Trao đổi độ cam kết tăng đơn và thanh toán đúng hẹn thay vì ép giá sập sàn khi chưa có sản lượng", "Mẫu tin nhắn và bảng đề xuất hợp tác thử nghiệm gửi 5 xưởng/nhà phân phối", ["dam_phan_nha_cung_cap", "ky_gui"], 3),
                        ("biz01_d29_fraud_scam_first_orders", "Phòng Chống Lừa Đảo Đơn Hàng Đầu Đời: Giao Dịch Không Cọc Lớn, Chuyển Khoản Giả & Chiếm Dụng Công Nợ", "Thiết lập nguyên tắc xác nhận tiền vào tài khoản và ngưỡng tín dụng tối đa cho khách lạ", "Quy trình kiểm soát thanh toán 4 bước cho shop mới và dịch vụ B2B", ["chong_lua_dao", "kiem_soat_cong_no"], 3, "pitfalls_debug"),
                        ("biz01_d30_decision_scale_or_stop", "Đánh Giá Sau 30 Ngày Kiểm Chứng: Khi Nào Được Phép Rót Thêm Vốn Và Khi Nào Cắt Lỗ Dứt Khoát", "Dựa trên tỷ lệ mua lại, biên đóng góp dương và chi phí tìm khách thực tế thay vì cảm xúc", "Bảng chấm điểm sẵn sàng mở rộng (Readiness Scorecard) 10 tiêu chí", ["readiness_scorecard", "cat_lo_dung_luc"], 3),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz01_u04_early_traction_and_capstone",
                    "Chống sao chép sớm, Chuẩn bị pháp lý hộ/công ty 2025–2026 & Capstone Thẩm Định Ý Tưởng Thực Chiến",
                    "Khép lại Khóa 1 với bộ hồ sơ chứng minh tính khả thi bằng số liệu thực tế trước khi rót vốn hoặc mở rộng.",
                    [
                        ("biz01_d31_surviving_copycats_day_one", "Đối Thủ Lớn Sao Chép Ý Tưởng Ngay Khi Thấy Bạn Bán Chạy: Làm Sao Sống Sót Bằng Tốc Độ Và Chăm Sóc Sâu?", "Nhận diện lợi thế linh hoạt và quan hệ trực tiếp mà bộ máy cồng kềnh không làm nổi", "Kế hoạch 3 lớp phòng thủ cho sản phẩm ngách mới nổi", ["chong_sao_chep", "toc_do_thuc_thi"], 3),
                        ("biz01_d32_legal_footprint_2025_2026", "Dấu Chân Pháp Lý & Thuế Khởi Điểm Tại Việt Nam 2025–2026: Bán Cá Nhân Thử Nghiệm Hay Lập Hộ Kinh Doanh / Công Ty?", "So sánh ngưỡng doanh thu chịu thuế, hóa đơn điện tử và trách nhiệm pháp lý theo quy định hiện hành 2025–2026", "Bảng so sánh chi phí tuân thủ và thuế giữa 3 hình thức pháp lý khởi sự", ["phap_ly_khoi_nghiep", "ho_kinh_doanh_2026"], 3),
                        ("biz01_d33_emotional_resilience_founder", "Kỷ Luật Tâm Lý Khi Bị Từ Chối 50 Lần Liên Tiếp & Cách Tách Lỗi Mô Hình Khỏi Giá Trị Bản Thân", "Biến mỗi cuộc từ chối thành 1 dữ liệu chỉnh sửa thông điệp hoặc tệp khách", "Nhật ký theo dõi 50 lượt chào hàng kèm mã hóa lý do từ chối", ["tam_ly_khoi_su", "phan_hoi_thi_truong"], 2),
                        ("biz01_d34_case_compare_early_start", "Đối Chiếu 2 Ca Khởi Sự Từ Số 0: Đội Bán Đồ Ăn Sáng Pre-Order Lãi Ngay Tuần 1 vs Quán Trà Sữa Vay 400 Triệu Đóng Cửa", "Soi trực diện bảng vốn, định phí hàng ngày và điểm hòa vốn giữa hai hướng đi", "Bảng P&L đối chiếu 6 tháng của hai mô hình F&B cùng khu vực", ["case_study_fnb", "doi_chieu_thang_thua"], 3),
                        ("biz01_d35_feedback_loop_v2", "Vòng Lặp Cải Tiến Phiên Bản 2.0: Giữ 20% Tính Năng Khách Trả Tiền Nhiều Nhất Và Cắt Bỏ 80% Rườm Rà", "Phân tích dữ liệu đơn hàng thực để tinh gọn danh mục sản phẩm ngay tháng thứ 2", "Báo cáo cắt gọn SKU theo quy luật 80/20", ["tinh_gon_sku", "phan_tich_80_20"], 3),
                        ("biz01_d36_k01_full_review", "Ôn Tập Tổng Hợp Khóa 1: Từ Nỗi Đau Thị Trường, Kiểm Chứng `0đ–5tr` Đến Unit Economics Dương", "Rà soát toàn bộ khái niệm và bài học phòng bẫy mất vốn giai đoạn 0 → 1", "Bản đồ quyết định khởi sự 1 trang từ ý tưởng đến đơn hàng thứ 20", ["review", "tong_on_khoa_1"], 3, "review"),
                        ("biz01_d37_k01_cap1_pain_audit", "Capstone Khóa 1 (1/6): Chọn 3 Nỗi Đau Thật Quanh Bạn & Thực Hiện Bảng Chấm Điểm Nhu Cầu Trả Tiền", "Ứng dụng khung Painkiller & JTBD để chọn ra duy nhất 1 cơ hội triển khai", "Hồ sơ chấm điểm 3 ý tưởng và chọn 1 ý tưởng khả thi nhất", ["capstone", "chon_y_tuong_k01"], 3, "capstone"),
                        ("biz01_d38_k01_cap2_mom_test_logs", "Capstone Khóa 1 (2/6): Thiết Kế Bộ Câu Hỏi Thực Địa & Phân Tích Ngân Sách Đang Chi Của 10 Khách Hàng", "Loại bỏ lời khen xã giao, trích xuất ngân sách thực tế khách đang chi mỗi tháng", "Báo cáo tổng hợp hành vi chi tiêu 10 người mua thực tế", ["capstone", "du_lieu_thuc_dia_k01"], 3, "capstone"),
                        ("biz01_d39_k01_cap3_unit_pnl_model", "Capstone Khóa 1 (3/6): Dựng Bảng Unit Economics, Giá Bán, Điểm Hòa Vốn & Giới Hạn Vốn Thử Tối Đa 5 Triệu", "Tính chi tiết giá vốn, phí vận chuyển, tỷ lệ hoàn và lãi ròng trên 1 đơn hàng", "Bảng tính Excel/Sheet Unit Economics & Break-even cho ý tưởng đã chọn", ["capstone", "bang_tinh_unit_k01"], 3, "capstone"),
                        ("biz01_d40_k01_cap4_offer_packaging", "Capstone Khóa 1 (4/6): Đóng Gói Lời Chào Hàng Hoàn Chỉnh Kèm Cam Kết Đảo Ngược Rủi Ro & 3 Kênh Bán Không Ads", "Hoàn thiện kịch bản chào hàng, xử lý 5 phản đối giá và chính sách đổi trả an toàn", "Tài liệu Offer 1 trang và kịch bản bán hàng qua 3 kênh 0 đồng", ["capstone", "dong_goi_offer_k01"], 3, "capstone"),
                        ("biz01_d41_k01_cap5_14day_test_plan", "Capstone Khóa 1 (5/6): Lập Kế Hoạch Chạy Thử 14 Ngày (Pre-Order / Concierge / Micro-Batch) & Sổ Dòng Tiền Ngày", "Xác định sẵn con số Go / Pivot / Kill vào ngày thứ 7 và ngày thứ 14", "Lịch hành động 14 ngày kèm mẫu sổ thu–chi tách bạch tài chính", ["capstone", "ke_hoach_test_14_ngay"], 3, "capstone"),
                        ("biz01_d42_k01_cap6_signoff", "Capstone Khóa 1 (6/6): Bảo Vệ Hồ Sơ Kiểm Chứng Ý Tưởng, Rà Soát Bẫy Đốt Vốn & Nghiệm Thu Khóa 1", "Khẳng định bằng số liệu liệu ý tưởng đã đủ điều kiện tạo dòng tiền dương ở quy mô nhỏ hay cần xoay trục", "Bản thẩm định tốt nghiệp Khóa 1 sẵn sàng bước sang Khóa 2 & Khóa 11", ["capstone", "nghiem_thu_khoa_1"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K02: Kiếm Thêm Tiền & Đa Nguồn Thu Khi Đang Đi Làm (45 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C02_SPEC = _cspec(
    "biz02_side_hustle_income_stacking",
    "Khóa 2: Kiếm Thêm Tiền & Xây Đa Nguồn Thu Khi Đang Đi Làm (Side Hustle Từ 5Tr → 30Tr+/Tháng Không Bỏ Việc Sớm)",
    "foundation",
    ["biz01_pain_idea_validation"],
    "Side Hustle khi đang đi làm, Bán kỹ năng giờ vàng, Lật kèo Arbitrage, Môi giới B2B không tồn kho, Sản phẩm số & Quy tắc chuyển sang làm chủ an toàn",
    "Chiến lược thực dụng tạo thêm 5–30+ triệu/tháng ngoài giờ hành chính với quỹ thời gian 2 giờ/tối và ngày cuối tuần, tránh đánh cược nghỉ việc tay trắng.",
    [
        make_chapter(
            "biz02_ch01_active_side_income_engines",
            "Chương 1: Kiếm Tiền Ngoài Giờ Hành Chính Bằng Kỹ Năng, Lật Kèo Arbitrage & Môi Giới Không Tồn Kho (Day 1–23)",
            "Chuyển đổi ngay thời gian rảnh thành dòng tiền phụ ổn định không xung đột lợi ích với công việc chính.",
            [
                _bunit(
                    "biz02_u01_high_value_skill_and_arbitrage",
                    "Quản trị 2 giờ vàng mỗi tối, Đóng gói kỹ năng kiếm 5–20tr/tháng & Săn hàng lật kèo Arbitrage",
                    "Chọn đúng việc kiếm tiền trên mỗi giờ bỏ ra cao nhất thay vì chạy việc vặt bào mòn sức khỏe.",
                    [
                        ("biz02_d01_two_hour_energy_budget", "Thiết Kế Quỹ 2 Giờ Buổi Tối & Cuối Tuần: So Sánh Kiếm Tiền Theo Giờ Bào Sức Với Mô Hình Đòn Bẩy Cao", "Phân tích vì sao chạy xe công nghệ/nhập liệu khó mở rộng biên thu nhập so với đóng gói chuyên môn", "Bảng tính Giá Trị Giờ Ròng (Effective Hourly Rate) cá nhân", ["side_hustle_time", "thu_nhap_ngoai_gio"], 1),
                        ("biz02_d02_conflict_of_interest_ethics", "Ranh Giới Đạo Đức & Hợp Đồng Lao Động 2025–2026: Làm Thêm Ngoài Giờ Không Cướp Khách Hay Dùng Tài Sản Công Ty", "Kiểm tra điều khoản NDA, không cạnh tranh và tuân thủ giờ làm việc chính để giữ nguồn lương an toàn", "Checklist kiểm tra an toàn pháp lý & đạo đức trước khi nhận việc ngoài", ["dao_duc_side_hustle", "luat_lao_dong_2026"], 1),
                        ("biz02_d03_packaging_existing_skill", "Biến Kỹ Năng Văn Phòng / Kỹ Thuật Đang Làm Thành Gói Dịch Vụ Giá 3–15 Triệu/Dự Án Cho Chủ Shop Nhỏ", "Thay vì bán theo giờ rẻ mạt, bán kết quả trọn gói (làm bảng P&L, dựng landing, sửa điện lạnh, bảo trì)", "3 mẫu gói dịch vụ sản phẩm hóa (Productized Service) 1 trang", ["productized_service", "ban_ky_nang"], 1),
                        ("biz02_d04_local_and_remote_freelance", "So Sánh Hai Sân Chơi Freelance: Thị Trường Địa Phương Ít Cạnh Tranh Giá vs Thị Trường Quốc Tế Nhận USD", "Chiến lược dùng hồ sơ tiếng Việt chinh phục doanh nghiệp SME địa phương trước khi nâng cấp sang ngoại tệ", "Kế hoạch 21 ngày tìm 3 khách hàng trả tiền đầu tiên không qua sàn giảm giá", ["freelance_viet_nam", "thu_nhap_usd"], 1),
                        ("biz02_d05_retainer_monthly_income", "Chuyển Từ 'Bán Lẻ Từng Việc' Sang 'Phí Duy Trì Hàng Tháng' (`Monthly Retainer`) Tạo Thu Nhập Dự Đoán Được", "Cấu trúc gói chăm sóc/bảo trì định kỳ giúp chỉ cần 5 khách x 4tr = 20tr/tháng đều đặn", "Mẫu hợp đồng gói Retainer hàng tháng kèm giới hạn phạm vi công việc", ["monthly_retainer", "thu_nhap_deu"], 2),
                        ("biz02_d06_retail_arbitrage_basics", "Kiếm Tiền Từ Chênh Lệch Giá Hợp Pháp (`Arbitrage`): Săn Hàng Thanh Lý Doanh Nghiệp, Hàng Lệch Mùa & Nguồn Sỉ Địa Phương", "Tính đủ phí sửa chữa, dọn dẹp, vận chuyển và thời gian chôn vốn trước khi ôm hàng lướt", "Bảng P&L thật thương vụ mua lô thiết bị cũ tân trang bán lại lãi 35%", ["arbitrage_lat_keo", "chenh_lech_gia"], 2),
                        ("biz02_d07_flipping_used_assets", "Nghệ Thuật Mua Đi Bán Lại Đồ Gia Dụng, Xe, Thiết Bị Kỹ Thuật Có Giá Trị Thật Trong Dịp Cuối Tuần", "Kỹ năng kiểm định lỗi phần cứng thật, tính chi phí thay linh kiện và tốc độ thanh khoản 7 ngày", "Checklist thẩm định hàng cũ sinh lời nhanh không đọng kho", ["flipping_tai_san", "mua_di_ban_lai"], 2),
                        ("biz02_d08_side_hustle_burnout_trap", "Bẫy Kiệt Sức & Sa Sút Công Việc Chính Khi Ôm Quá Nhiều Việc Lẻ Ít Tiền", "Nhận diện dấu hiệu giảm hiệu suất ở công ty chính và cách cắt bỏ 50% việc biên lợi nhuận thấp", "Bảng lọc 4 góc phần tư Việc Ít Công – Lãi Cao vs Việc Bào Sức", ["chong_kiet_suc", "toi_uu_viec_lam_them"], 2, "pitfalls_debug"),
                        ("biz02_d09_pricing_weekend_work", "Định Giá Thời Gian Cuối Tuần Đắt Hơn Ngày Thường: Nguyên Tắc Không Nhận Việc Dưới Mức Sàn Của Bản Thân", "Cách báo giá tự tin kèm 3 lựa chọn (Cơ bản – Tiêu chuẩn – Trọn gói) để tăng giá trị đơn 40%", "Bảng báo giá 3 tầng cho 1 dịch vụ bán thời gian", ["bao_gia_3_tang", "nang_gia_dich_vu"], 2),
                        ("biz02_d10_personal_tax_freelance_2026", "Quản Lý Thuế Thu Nhập Cá Nhân Cho Người Có Nhiều Nguồn Thu Tại Việt Nam 2025–2026", "Hiểu khấu trừ 10% tại nguồn, quyết toán cuối năm và cách lưu chứng từ hợp lệ tránh phạt chậm nộp", "Bảng ước tính thuế TNCN thực tế khi lương 20tr + thu nhập ngoài 15tr/tháng", ["thue_tncn_2026", "da_nguon_thu"], 2),
                        ("biz02_d11_building_tiny_proof_portfolio", "Xây Hồ Sơ Năng Lực Gọn Trong 48 Giờ Bằng 3 Ca Thực Tế Đo Đếm Được Kết Quả Trước/Sau", "Dù chưa có thương hiệu lớn, dùng con số tiết kiệm chi phí hoặc tăng đơn của khách cũ để thuyết phục", "Mẫu Case Study 1 trang thuyết phục khách mới trả giá cao", ["ho_so_nang_luc", "case_study_ban_hang"], 2),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz02_u02_zero_inventory_brokerage_and_affiliates",
                    "Môi giới B2B hoa hồng không tồn kho, Cộng tác viên chọn lọc & Cho thuê tài sản nhàn rỗi",
                    "Tạo dòng tiền trung gian kết nối nguồn cung tốt với khách có nhu cầu thật mà không bỏ vốn nhập hàng.",
                    [
                        ("biz02_d12_b2b_matchmaker_model", "Mô Hình Môi Giới B2B Hợp Pháp 0 Tồn Kho: Kết Nối Xưởng Gia Công / Nhà Thầu Với Khách Cần Đặt Hàng", "Đóng vai trò đầu mối chuẩn hóa yêu cầu, theo dõi tiến độ và thu hoa hồng 5–15% giá trị hợp đồng", "Bảng P&L thương vụ kết nối đơn hàng bao bì/đồng phục 120 triệu thu 12 triệu", ["moi_gioi_b2b", "khong_ton_kho"], 2),
                        ("biz02_d13_protecting_commission_contract", "Cách Bảo Vệ Hoa Hồng Môi Giới Để Không Bị 'Qua Cầu Rút Ván': Giá Trị Phải Gắn Liền Hậu Mãi Chứ Không Chỉ Cho Số Điện Thoại", "Ký biên bản giới thiệu trước, chia đợt thanh toán và giữ vai trò điều phối kỹ thuật/chất lượng", "Mẫu thỏa thuận hoa hồng CTV/Môi giới 1 trang hợp pháp 2025–2026", ["bao_ve_hoa_hong", "thoa_thuan_ctv"], 2),
                        ("biz02_d14_curated_affiliate_niche", "Làm Affiliate & Review Trung Thực Ngách Hẹp Thay Vì Rải Link Rác Không Chuyển Đổi", "Chọn sản phẩm giá trị cao/tái mua cao và viết hướng dẫn dùng thật giải quyết nỗi đau người xem", "Bảng so sánh hiệu quả Affiliate sàn đại trà vs Affiliate phần mềm/B2B hoa hồng định kỳ", ["affiliate_ngach", "noi_dung_chuyen_doi"], 2),
                        ("biz02_d15_weekend_micro_group_agency", "Mô Hình Nhóm Nhỏ 2–3 Người Cộng Tác Cuối Tuần: Chia Khâu Tìm Khách Và Khâu Thực Thi Để Nhân Đôi Công Suất", "Cách chia tỷ lệ doanh thu rạch ròi 30% tìm khách / 50% thực thi / 20% quỹ dự phòng", "Bảng chia lợi nhuận minh bạch cho nhóm freelance 3 người", ["nhom_freelance", "chia_doanh_thu"], 2),
                        ("biz02_d16_idle_asset_monetization", "Cho Thuê Tài Sản Nhàn Rỗi Hợp Pháp (Thiết Bị Chuyên Dụng, Máy Ảnh, Xe, Mặt Bằng Chia Ca, Góc Kho Nhỏ)", "Tính khấu hao, tiền đặt cọc thế chấp, rủi ro hư hỏng và tỷ suất thu hồi vốn thực tế", "Bảng tính điểm hòa vốn cho thuê thiết bị giá 30 triệu VNĐ", ["cho_thue_tai_san", "chia_ca_mat_bang"], 2),
                        ("biz02_d17_local_service_lead_gen", "Xây Kênh Tạo Khách Hàng Cho Thợ Lành Nghề Địa Phương (Điều Hòa, Sửa Nước, Dọn Nhà) Ăn Chia Theo Đơn", "Giải bài toán 'thợ giỏi không biết marketing' bằng mô hình chia doanh thu 15–25% mỗi đơn thành công", "Kịch bản hợp tác 3 tổ thợ địa phương thu 8–15tr/tháng không đụng tay sửa", ["lead_gen_dia_phuong", "hop_tac_tho"], 2),
                        ("biz02_d18_dropship_curse_vs_curated_sourcing", "Phân Tích Ca Thua Dropship Chạy Ads Lỗ vs Ca Thắng Đặt Hàng Chọn Lọc Có Kiểm Soát Chất Lượng", "Tại sao giao chậm và hàng kém hủy diệt uy tín cá nhân nhanh hơn bạn tưởng", "Bảng đối chiếu P&L Dropship đại trà lỗ ads vs Gom đơn đặt hàng ngách", ["dropship_vs_curated", "kiem_soat_chat_luong"], 2),
                        ("biz02_d19_handling_double_life_stress", "Cân Bằng Sức Khỏe, Gia Đình & Uy Tín Nghề Chính Khi Thu Nhập Phụ Bắt Đầu Tăng Tốc", "Thiết lập giờ giới nghiêm 22h30 và quy trình trả lời khách 2 khung giờ cố định mỗi ngày", "Lịch tuần 2 giờ/tối bền vững tránh sập nguồn sau 3 tháng", ["can_bang_cong_viec", "ky_luat_ca_nhan"], 2),
                        ("biz02_d20_side_income_scams", "Nhận Diện 6 Bẫy 'Việc Nhẹ Lương Cao' & Khóa Học Làm Giàu Đánh Vào Tâm Lý Muốn Kiếm Thêm Tiền Nhanh", "Phân biệt cơ hội kinh doanh thật với mô hình thu tiền tuyển dụng, cọc làm nhiệm vụ ảo", "Bộ tiêu chí kiểm tra tính minh bạch dòng tiền của mọi kèo hợp tác", ["canh_giac_bay_thu_nhap", "kiem_tra_dong_tien"], 2, "pitfalls_debug"),
                        ("biz02_d21_curated_drops_weekend", "Bán Hàng Theo Đợt Mở Bán Cuối Tuần (`Weekend Drop` — Đặc Sản, Đồ Thủ Công, Sách/Linh Kiện Tuyển Chọn)", "Gom đơn từ thứ Hai đến thứ Sáu, giao tập trung thứ Bảy để giữ 0 tồn kho và vẫn còn thời gian đi làm", "Kế hoạch vận hành 1 đợt Weekend Drop doanh thu 30 triệu/tháng", ["weekend_drop", "gom_don_tuan"], 2),
                        ("biz02_d22_second_income_reinvest_rule", "Quy Tắc Khóa 100% Lãi Phụ Vào Tài Khoản Tích Lũy Vốn Kinh Doanh Thay Vì Tiêu Xài Hết (`Lifestyle Inflation`)", "Biến mỗi tháng kiếm thêm 15 triệu thành 180 triệu vốn gốc sạch sau đúng 1 năm", "Kế hoạch tích lũy vốn 12 tháng từ dòng tiền Side Hustle", ["tich_luy_von", "chong_lam_phat_loi_song"], 2),
                        ("biz02_d23_ch01_review_side_hustle", "Ôn Tập Nửa Đầu Khóa 2: Chọn Đúng Kênh Kiếm Thêm Tiền Chủ Động Theo Quỹ Thời Gian & Thế Mạnh Cá Nhân", "Đánh giá tỷ suất VNĐ/giờ của 4 nhóm: Dịch vụ kỹ năng, Arbitrage, Môi giới 0 tồn kho, Weekend Drop", "Ma trận tự chấm chọn 1 kênh Side Hustle triển khai ngay tuần này", ["review", "chon_kenh_kiem_them"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz02_ch02_semi_passive_stacking_and_transition",
            "Chương 2: Đóng Gói Sản Phẩm Số Bán Lặp Lại, Cộng Hưởng Đa Nguồn Thu & Lộ Trình Nghỉ Việc An Toàn (Day 24–45)",
            "Chuyển từ bán sức lao động 1-1 sang tài sản tạo doanh thu lặp lại và xây ngưỡng an toàn tài chính trước khi làm chủ toàn thời gian.",
            [
                _bunit(
                    "biz02_u03_digital_assets_and_income_stacking",
                    "Sản phẩm số bán nhiều lần (Template, Tool nhỏ, Tài liệu chuyên sâu), Cộng hưởng hệ sinh thái & Thu nhập bán tự động",
                    "Làm 1 lần nhưng phân phối hàng trăm bản với chi phí cận biên gần bằng 0 để tách thu nhập khỏi số giờ thức.",
                    [
                        ("biz02_d24_digital_products_marginal_cost_zero", "Kinh Tế Học Sản Phẩm Số: Chi Phí Làm 1 Lần Bằng Cố Định, Bán Cho Người Thứ 1.000 Chi Phí Thêm Gần Bằng 0", "Tại sao File mẫu kế toán, SOP quán, Preset, Script tự động, Bộ câu hỏi ôn thi lại có biên gộp 85–95%", "Bảng P&L bộ mẫu quản trị bán giá 199.000đ đạt 200 đơn/tháng", ["san_pham_so", "chi_phi_can_bien_bang_0"], 2),
                        ("biz02_d25_avoiding_piracy_and_low_value", "Chống Sao Chép Lậu Sản Phẩm Số Bằng Cập Nhật Liên Tục, Cộng Đồng Hỗ Trợ & Tính Tùy Biến Riêng", "Chuyển giá trị từ file tĩnh sang bản cập nhật hàng quý + thư viện ví dụ thực tế", "Chiến lược 3 lớp giữ chân người mua trả tiền bản quyền sản phẩm số", ["chong_sao_chep_so", "gia_tri_cap_nhat"], 3),
                        ("biz02_d26_micro_saas_and_niche_tools", "Xây Công Cụ Phần Mềm / Tiện Ích Ngách Siêu Nhỏ (`Micro-Tool / Addon`) Phục Vụ 1 Việc Đau Đớn Của Dân Nghề", "Cách tạo plugin bảng tính, công cụ xuất báo cáo hoặc bot nhắc lịch thu phí thuê bao 99k–299k/tháng", "Bản mô tả 1 công cụ micro-SaaS giải quyết nỗi đau 30 phút/ngày cho 1 nghề", ["micro_tool", "thue_bao_nho"], 3),
                        ("biz02_d27_income_stacking_three_pillars", "Chiến Lược Cộng Hưởng 3 Chân Thu Nhập (`Income Stacking`): Việc Chính Ổn Định + Dịch Vụ Lãi Cao + Tài Sản Số/Lãi Tích Lũy", "Cách dùng khách từ gói dịch vụ nuôi nội dung sản phẩm số và ngược lại để 1 giờ làm sinh tiền 2 lần", "Sơ đồ luồng khách chuyển đổi giữa 3 nguồn thu nhập cá nhân", ["income_stacking", "da_nguon_thu_nhap"], 3),
                        ("biz02_d28_delegating_first_assistant", "Thuê Trợ Lý / CTV Bán Thời Gian Đầu Tiên Khi Quá Tải: Quy Tắc Chỉ Giao Khâu Lặp Lại Có Biên Lãi Dư", "Tính bài toán giao việc giá 40k/giờ để giải phóng giờ của bạn đi chốt đơn 400k/giờ", "Bảng mô tả công việc (SOP mini) thuê trợ lý online 10 giờ/tuần", ["thue_tro_ly_dau_tien", "giai_phong_thoi_gian"], 3),
                        ("biz02_d29_automating_delivery_and_cs", "Tự Động Hóa Tiếp Nhận Đơn, Gửi Tài Liệu Số & Chăm Sóc Hậu Mãi Để Không Phải Canh Tin Nhắn Nửa Đêm", "Kết nối cổng thanh toán xác nhận tự động – gửi link – thu phản hồi bằng quy trình gọn nhẹ", "Sơ đồ quy trình tự động 0-chạm từ lúc khách chuyển khoản đến lúc nhận sản phẩm", ["tu_dong_hoa_ban_hang", "thanh_toan_tu_dong"], 3),
                        ("biz02_d30_case_win_lose_side_business", "Đối Chiếu Ca Thành Công vs Thất Bại: Kỹ Sư Bán File Dự Toán Xây Dựng 45Tr/Tháng vs Dân Văn Phòng Mở Quán Cà Phê Mất 300Tr", "So sánh vốn chôn cố định, thời gian có mặt bắt buộc và khả năng nhân bản giữa hai mô hình làm thêm", "Bảng phân tích P&L 12 tháng giữa hai hướng Side Hustle", ["case_study_side_hustle", "thang_vs_thua"], 3),
                        ("biz02_d31_cash_buffer_and_health_check", "Kiểm Toán An Toàn Tài Chính Gia Đình Trước Khi Mở Rộng: Quỹ Sinh Tồn 6 Tháng + Bảo Hiểm Rủi Ro Bắt Buộc", "Đảm bảo nếu doanh thu phụ đứt 4 tháng liên tiếp, gia đình vẫn sống bình thường không bán tháo tài sản", "Bảng tính Quỹ Sinh Tồn 6 Tháng theo mức chi tiêu tối thiểu thực tế", ["quy_sinh_ton", "du_phong_rui_ro"], 3),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz02_u04_quitting_job_safely_and_capstone",
                    "Điểm cắt chuyển sang làm chủ toàn thời gian an toàn, Kế hoạch 90 ngày bàn giao & Capstone Kiếm Thêm 20Tr/Tháng",
                    "Quyết định bước ra làm riêng dựa trên ngưỡng dữ liệu dòng tiền đã chứng minh 6 tháng liên tục.",
                    [
                        ("biz02_d32_six_month_crossover_rule", "Quy Tắc Ngưỡng 6 Tháng Khi Bỏ Việc Làm Chủ: Thu Nhập Ròng Phụ ≥ 100% Lương Chính Trong 6 Tháng + Quỹ 9 Tháng", "Loại bỏ hoàn toàn quyết định 'nghỉ việc theo cảm hứng truyền động lực' đầy rủi ro đứt dòng tiền", "Bảng điều kiện 5 chốt chặn trước khi nộp đơn xin nghỉ việc", ["quy_tac_bo_viec", "lam_chu_an_toan"], 3),
                        ("biz02_d33_negotiating_part_time_bridge", "Bước Đệm Chuyển Tiếp Êm Ái: Thương Lượng Chuyển Hợp Đồng Sang Cố Vấn Bán Thời Gian Hoặc Xin Giảm Giờ Làm", "Giữ công ty cũ làm khách hàng B2B đầu tiên một cách sòng phẳng thay vì đốt cầu quan hệ", "Kịch bản đề xuất chuyển vai trò cố vấn chuyên môn khi rời vị trí toàn thời gian", ["chuyen_tiep_em_ai", "co_van_ban_thoi_gian"], 3),
                        ("biz02_d34_tax_upgrade_side_to_entity", "Chuyển Đổi Pháp Lý Khi Doanh Thu Phụ Vượt Ngưỡng Hộ Kinh Doanh VN 2025–2026: Xuất Hóa Đơn & Tách Tài Khoản", "Cách nâng cấp trơn tru từ cá nhân nhận thu nhập vãng lai lên Hộ kinh doanh hoặc Công ty TNHH 1TV", "Lộ trình nâng cấp pháp lý và kê khai thuế 2025–2026 tránh truy thu", ["nang_cap_phap_ly", "ke_khai_thue_2026"], 3),
                        ("biz02_d35_first_90_days_fulltime", "Kế Hoạch 90 Ngày Đầu Toàn Thời Gian: Sửa Lịch Làm Việc Để Không Lãng Phí Tự Do Vô Kỷ Luật", "Khi không còn sếp thúc giục, cách tự chốt KPI cuộc gọi khách hàng và dòng tiền vào trước 11h sáng", "Thời khóa biểu 90 ngày đầu của người mới ra làm chủ", ["ky_luat_tu_doanh", "ke_hoach_90_ngay"], 3),
                        ("biz02_d36_avoiding_lifestyle_creep", "Kỷ Luật Lương Chủ Doanh Nghiệp Mới: Giữ Mức Sống Bằng 80% Lương Cũ Trong Năm Đầu Đưa Lãi Vào Tái Đầu Tư", "Ngăn chặn cơn say dòng tiền khiến tiền mới về đã chảy vào xe cộ và văn phòng sang chảnh", "Quy tắc chia lợi nhuận 4 quỹ cho năm đầu khởi nghiệp toàn thời gian", ["luong_chu_doanh_nghiep", "tai_dau_tu_lai"], 3),
                        ("biz02_d37_passive_myths_exposed", "Giải Ảo Cụm Từ 'Thu Nhập Thụ Động Ngồi Chơi Ra Tiền': Tài Sản Nào Cũng Cần Bảo Trì & Cập Nhật", "Phân tích giờ công bảo trì thực tế hàng tháng của bất động sản cho thuê, sản phẩm số và kênh nội dung", "Bảng kiểm giờ bảo trì thật của 5 loại hình thu nhập bán tự động", ["giai_ao_thu_dong", "chi_phi_bao_tri"], 3, "pitfalls_debug"),
                        ("biz02_d38_k02_full_review", "Ôn Tập Tổng Hợp Khóa 2: Hệ Thống Kiếm Thêm Tiền, Cộng Hưởng Đa Nguồn Thu & Chốt Chặn Chuyển Mình", "Khớp nối bản đồ thu nhập phụ từ kỹ năng chủ động đến tài sản số bán lặp lại", "Bản đồ 3 tầng thu nhập cá nhân từ tháng 1 đến tháng 18", ["review", "tong_on_khoa_2"], 3, "review"),
                        ("biz02_d39_k02_cap1_skill_audit", "Capstone Khóa 2 (1/7): Kiểm Kê Tài Sản Cá Nhân (Kỹ Năng, Quan Hệ Ngành, Thời Gian, Vốn Nhỏ) Để Chọn 2 Nguồn Thu", "Đối chiếu ma trận kỹ năng đang trả lương ở công ty với nhu cầu ngoài thị trường", "Hồ sơ kiểm kê 4 nguồn lực cá nhân và 2 mô hình làm thêm ưu tiên", ["capstone", "kiem_ke_ky_nang_k02"], 3, "capstone"),
                        ("biz02_d40_k02_cap2_active_offer", "Capstone Khóa 2 (2/7): Thiết Kế Gói Dịch Vụ Hoặc Kèo Môi Giới B2B Thu 5–15 Triệu/Tháng Ngoài Giờ Hành Chính", "Viết rõ phạm vi, báo giá 3 tầng, quy trình bàn giao gọn trong 2 giờ/tối và mẫu thỏa thuận", "Hồ sơ sản phẩm hóa dịch vụ ngoài giờ kèm bảng tính giá trị giờ ròng", ["capstone", "dich_vu_ngoai_gio_k02"], 3, "capstone"),
                        ("biz02_d41_k02_cap3_digital_asset", "Capstone Khóa 2 (3/7): Đóng Gói 1 Sản Phẩm Số / Bộ Mẫu Bán Lặp Lại Gắn Liền Với Chuyên Môn Gốc", "Biến quy trình bạn làm lặp đi lặp lại ở chân thu nhập 1 thành file/công cụ bán nhiều lần", "Bản đặc tả 1 sản phẩm số kèm quy trình giao hàng tự động", ["capstone", "san_pham_so_k02"], 3, "capstone"),
                        ("biz02_d42_k02_cap4_pnl_12_months", "Capstone Khóa 2 (4/7): Lập Bảng Dòng Tiền 12 Tháng Kết Hợp Lương Chính + Side Hustle + Quỹ Tích Lũy Vốn", "Mô phỏng tốc độ tích lũy 150–300 triệu vốn sạch sau 12 tháng không vay nợ tiêu dùng", "Bảng tính P&L và tích lũy vốn 12 tháng bằng VNĐ thật", ["capstone", "dong_tien_12_thang_k02"], 3, "capstone"),
                        ("biz02_d43_k02_cap5_time_system", "Capstone Khóa 2 (5/7): Lập Thời Khóa Biểu 2 Giờ Vàng/Tối, Hợp Đồng Cộng Tác & Kiểm Tra An Toàn Pháp Lý 2026", "Rà soát xung đột lợi ích công ty chính, kê khai thuế đa nguồn và quy trình chống kiệt sức", "Lịch vận hành tuần chuẩn kèm checklist tuân thủ lao động & thuế", ["capstone", "lich_van_hanh_k02"], 3, "capstone"),
                        ("biz02_d44_k02_cap6_transition_trigger", "Capstone Khóa 2 (6/7): Thiết Lập Bảng Ngưỡng Kích Hoạt Nghỉ Việc An Toàn (Crossover Dashboard) & Kịch Bản 90 Ngày", "Chốt các con số điều kiện cần và đủ trước khi chính thức bước ra làm chủ toàn thời gian", "Dashboard 5 điều kiện rời công việc chính an toàn", ["capstone", "nguong_bo_viec_k02"], 3, "capstone"),
                        ("biz02_d45_k02_cap7_signoff", "Capstone Khóa 2 (7/7): Tổng Duyệt Kế Hoạch Kiếm Thêm 20Tr+/Tháng & Nghiệm Thu Khóa 2", "Kiểm chứng tính khả thi giữa giờ công bỏ ra, biên lãi ròng và kỷ luật tái tích lũy vốn", "Hồ sơ hoàn chỉnh Đa Nguồn Thu Cá Nhân sẵn sàng bước vào lịch sử & chiến lược", ["capstone", "nghiem_thu_khoa_2"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K03: Lịch Sử Thương Mại Cổ Đại → Cận Đại: Cơ Chế Tiền Tệ, Tín Dụng & Độc Quyền Đầu Tiên (45 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C03_SPEC = _cspec(
    "biz03_ancient_to_industrial_commerce",
    "Khóa 3: Tiến Hóa Thương Mại Cổ Đại → Cận Đại — Cơ Chế Tín Dụng, Kế Toán Kép, Cổ Phần & Cách Mạng Công Nghiệp",
    "core",
    ["biz01_pain_idea_validation"],
    "Lịch sử thể chế thương mại 4.000 năm (Lưỡng Hà, Phoenicia, La Mã, Commenda Venice, Luca Pacioli, Medici, Fugger, VOC 1602, Rothschild, Cách mạng Công nghiệp & Hệ thống Ford/Sears/Mitsui)",
    "Khám phá không lặp truyện giai thoại: nhìn xuyên suốt lịch sử thương mại toàn cầu qua cơ chế tài chính, hợp đồng chia rủi ro, kế toán kép, công ty cổ phần và dây chuyền công nghiệp.",
    [
        make_chapter(
            "biz03_ch01_ancient_to_renaissance_finance",
            "Chương 1: Kho Thóc Lưỡng Hà, Bảo Hiểm Hàng Hải La Mã, Commenda Venice & Kế Toán Kép (Day 1–22)",
            "Hiểu nguồn gốc thật của lãi suất, hợp đồng chia rủi ro, tỷ giá ngoại tệ và sổ sách kế toán giúp thương nhân mở rộng ra ngoài giới hạn gia tộc.",
            [
                _bunit(
                    "biz03_u01_mesopotamia_phoenicia_rome",
                    "Tín dụng kho thóc Lưỡng Hà, Mạng lưới trạm thương mại Phoenicia & Hợp đồng hàng hải La Mã",
                    "Nhận ra các công cụ tài chính ngày nay đều bắt nguồn từ bài toán giải quyết niềm tin và rủi ro vận chuyển thời cổ.",
                    [
                        ("biz03_d01_mesopotamia_clay_credit", "Kho Thóc & Bảng Đất Sét Lưỡng Hà (2000 TCN): Tín Dụng Nông Nghiệp, Lãi Suất & Biên Lai Thanh Toán Trước Khi Có Tiền Xu", "Vì sao ghi nợ và thanh toán bù trừ ra đời sớm hơn đồng tiền kim loại tới hơn 1.000 năm", "Mô phỏng sổ cái đất sét cho vay hạt giống – thu hoạch hoàn vốn có biên lợi nhuận", ["luong_ha", "tin_dung_co_dai"], 1),
                        ("biz03_d02_lydia_standardized_coinage", "Cách Mạng Tiền Xu Đóng Dấu Của Lydia & Giao Thương Giảm Chi Phí Kiểm Định Độ Tinh Khiết", "Chi phí cân đo vàng bạc biến mất khi nhà nước bảo chứng trọng lượng giúp tốc độ giao dịch tăng gấp bội", "Bảng phân tích chi phí giao dịch trước và sau khi chuẩn hóa đồng tiền", ["tien_xu_lydia", "chi_phi_giao_dich"], 1),
                        ("biz03_d03_phoenician_hub_spokes", "Mạng Lưới Thương Cảng Phoenicia: Nghệ Thuật Thuê Ngoài Sản Xuất & Độc Chiếm Chuỗi Phân Phối Địa Trung Hải", "Không có đế chế quân sự khổng lồ nhưng thống trị thương mại nhờ bảng chữ cái kế toán và trạm trung chuyển", "Bản đồ chuỗi giá trị hàng hóa từ nguyên liệu thô đến phẩm nhuộm tím Tyre", ["phoenicia", "chuoi_cung_ung_co"], 1),
                        ("biz03_d04_greek_trapezitai_money_changers", "Bàn Đổi Tiền `Trapezitai` Tại Athens: Dịch Vụ Ký Gửi, Định Giá Ngoại Tệ & Cho Vay Liên Thành Thị", "Cách các chủ bàn đổi tiền biến phòng chứa bạc thành ngân hàng sơ khai hưởng chênh lệch tỷ giá", "Bảng tính P&L một bàn đổi tiền và cho vay thương cảng Piraeus", ["trapezitai_athens", "ngan_hang_so_khai"], 1),
                        ("biz03_d05_roman_foenus_nauticum", "Bảo Hiểm Tàu Biển La Mã (`Foenus Nauticum`): Hợp Đồng Cho Vay Miễn Trả Nợ Nếu Tàu Đắm — Đỉnh Cao Định Giá Rủi Ro", "Lãi suất cao không phải cho vay nặng lãi mà là phí bảo hiểm gộp cho chuyến hàng vượt bão biển", "Bảng tính điểm hòa vốn một chuyến tàu chở ngũ cốc Alexandria – Ostia", ["foenus_nauticum", "bao_hiem_hang_hai"], 2),
                        ("biz03_d06_roman_societas_publicanorum", "Tổ Hợp Thầu Thuế & Công Trình La Mã (`Societas Publicanorum`): Hình Thái Công Ty Có Cổ Phần Chuyển Nhượng Đầu Tiên", "Cách tư nhân gom vốn đấu thầu dự án hạ tầng nhà nước quá lớn đối với một gia tộc đơn lẻ", "Sơ đồ phân chia rủi ro giữa cổ đông góp vốn và nhà thầu thực thi thời La Mã", ["societas_publicanorum", "gop_von_ha_tang"], 2),
                        ("biz03_d07_silk_road_caravanserai_credit", "Hạ Tầng Con Đường Tơ Lụa & Trạm `Caravanserai`: Bảo An Thương Lữ, Trung Chuyển Chặng Ngắn & Bức Tường Giá", "Tại sao ít ai đi xuyên suốt từ Trường An tới Rome mà bán truyền tay qua từng chặng để tối ưu rủi ro", "Bảng cơ cấu chi phí vận tải, thuế qua trạm và biên lãi mỗi chặng Tơ Lụa", ["con_duong_to_lua", "chi_phi_trung_chuyen"], 2),
                        ("biz03_d08_indian_ocean_monsoon_timing", "Thương Mại Ấn Độ Dương Theo Gió Mùa (`Monsoon Trade`): Tối Ưu Vòng Quay Vốn Theo Chu Kỳ Tự Nhiên", "Gió đổi chiều cố định giúp tàu buôn tính chính xác ngày xuất bến, ngày nhập kho và tránh chôn vốn", "Lịch chu kỳ dòng tiền 12 tháng gắn với mùa gió mậu dịch cổ điển", ["gio_mua_thuong_mai", "chu_ky_von"], 2),
                        ("biz03_d09_islamic_suftaja_hawala", "Hối Phiếu Chuyển Tiền Không Mang Vàng (`Suftaja`) & Mạng Lưới Tin Cậy Xuyên Châu Lục Trung Cổ", "Giảm rủi ro cướp bóc trên sa mạc bằng giấy nhận nợ bù trừ giữa hai chi nhánh thương hội", "Sơ đồ bù trừ dòng tiền hai chiều không vận chuyển tiền mặt vật lý", ["suftaja_bu_tru", "chuyen_tien_tin_cay"], 2),
                        ("biz03_d10_tang_song_paper_jiaozi", "Từ Sổ Ký Thác Phi Tiền Đến Tiền Giấy `Giao Tử` Thời Tống: Bài Học Đắng Về Lạm Phát Khi In Quá Dự Trữ", "Thương nhân Tứ Xuyên phát minh giấy nhận bạc cực tiện lợi trước khi triều đình in tràn lan phá vỡ niềm tin", "Đối chiếu ca giữ chuẩn bảo chứng 100% vs ca in giấy vượt dự trữ gây sụp đổ", ["giao_tu_tien_giay", "bai_hoc_lam_phat"], 2),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz03_u02_venice_commenda_medici_fugger",
                    "Hợp đồng góp vốn Commenda, Kế toán kép Luca Pacioli (1494), Ngân hàng Medici & Độc quyền khoáng sản Fugger",
                    "Giải mã bộ công cụ tài chính Phục Hưng biến châu Âu từ tiểu thương thành tập đoàn xuyên quốc gia.",
                    [
                        ("biz03_d11_venice_commenda_contract", "Hợp Đồng Góp Vốn `Commenda` Tại Venice: Người Có Tiền Bỏ Vốn – Người Trẻ Bỏ Sức Đi Biển, Chia Lãi 75/25 Không Liên Đới Phá Sản", "Phát minh pháp lý giúp người trẻ không xu dính túi vẫn gọi được vốn ra khơi buôn chuyến lớn", "Mẫu phân chia P&L một chuyến Commenda Venice lãi 100% và kịch bản chìm tàu", ["commenda_venice", "gop_von_suc"], 2),
                        ("biz03_d12_luca_pacioli_double_entry", "Cuốn Sách Kế Toán Kép Năm 1494 Của Luca Pacioli (`Summa de Arithmetica`): Nền Tảng Kiểm Soát Tài Sản–Nợ–Vốn", "Tại sao phương pháp Nợ/Có của thương nhân Venice trở thành bước ngoặt sống còn tách chủ tiệm khỏi mù số", "Ví dụ bảng cân đối kế toán sơ khai của một xưởng buôn vải Florence", ["luca_pacioli", "ke_toan_kep_1494"], 2),
                        ("biz03_d13_medici_bill_of_exchange", "Ngân Hàng Medici & Hối Phiếu Ngoại Tệ: Kiếm Lãi Tỷ Giá Hợp Pháp Để Lách Luật Cấm Thu Lãi Cho Vay Thời Trung Cổ", "Đổi mới cấu trúc chi nhánh liên doanh độc lập để một chi nhánh thua lỗ không kéo sập cả tập đoàn", "Cấu trúc holding phân cấp của nhà Medici và nguyên nhân suy tàn khi buông lỏng kiểm soát cho vua vay", ["medici_bank", "cau_truc_holding"], 2),
                        ("biz03_d14_hanseatic_league_trade_bloc", "Liên Minh Thương Hội `Hanseatic League`: Quy Chuẩn Đo Lường, Tòa Án Thương Mại & Bảo Vệ Lộ Trình Chung", "Khi các thương nhân vừa hợp tác hạ chi phí bảo vệ hàng hóa vừa giữ bí mật ngách bán hàng riêng", "Phân tích mô hình hiệp hội ngành hàng vừa hợp tác vừa cạnh tranh (Co-opetition)", ["hanseatic_league", "hiep_hoi_nganh"], 2),
                        ("biz03_d15_jacob_fugger_resource_monopoly", "Jacob Fugger 'Người Giàu': Tài Trợ Hoàng Đế Đổi Lấy Độc Quyền Khai Thác Mỏ Bạc & Đồng Toàn Châu Âu", "Đỉnh cao kiểm soát nguồn cung đầu vào khan hiếm và rủi ro tối thượng khi gắn vận mệnh vào chính trị", "Bảng đối chiếu đòn bẩy độc quyền mỏ Fugger vs thảm họa vỡ nợ hoàng gia Tây Ban Nha", ["jacob_fugger", "doc_quyen_nguyen_lieu"], 2),
                        ("biz03_d16_champagne_fairs_clearinghouse", "Hội Chợ Champagne Pháp: Chuẩn Hóa Ngày Thanh Toán Bù Trừ Công Nợ Toàn Châu Âu", "Giảm nhu cầu giữ tiền mặt bằng cách khóa toàn bộ thương nhân chốt sổ bù trừ cùng một tuần lễ", "Mô phỏng mạng bù trừ đa biên giữa 4 thương hội giúp giảm 75% lượng tiền mặt vận chuyển", ["hoi_cho_champagne", "bu_tru_cong_no"], 2),
                        ("biz03_d17_venice_arsenale_assembly", "Công Xưởng Đóng Tàu `Venice Arsenale`: Tiền Thân Của Dây Chuyền Sản Xuất Tiêu Chuẩn Hóa Thế Kỷ 15", "Lưu sẵn linh kiện tiêu chuẩn dọc kênh đào giúp đóng xong 1 chiến thuyền chỉ trong một ngày", "So sánh chi phí đóng tàu thủ công đơn chiếc với lắp ráp linh kiện tiêu chuẩn", ["venice_arsenale", "tieu_chuan_hoa_san_xuat"], 2),
                        ("biz03_d18_early_merchant_pitfalls", "Bài Học Phá Sản Thương Hội Bardi & Peruzzi: Tuyệt Đối Không Để Một Khách Hàng Lớn Nắm Quá 40% Doanh Thu Và Nợ", "Phân tích rủi ro tập trung khách hàng khi Vua Anh xù nợ khiến hai ngân hàng lớn nhất thế kỷ 14 sụp đổ", "Công thức giới hạn tỷ trọng rủi ro khách hàng đơn lẻ cho SME thời nay", ["rui_ro_tap_trung", "bardi_peruzzi"], 2, "pitfalls_debug"),
                        ("biz03_d19_maritime_risk_diversification", "Chia Vốn Thành 10 Phần Lên 10 Con Tàu Khác Nhau: Nguyên Lý Phân Tán Rủi Ro Trước Khi Có Lý Thuyết Danh Mục Hiện Đại", "Toán xác suất sinh tồn cho thấy chỉ cần 1 chuyến đặt toàn bộ vốn gặp bão là mất sạch khả năng chơi tiếp", "Mô phỏng xác suất phá sản sau 20 chuyến giữa All-in vs Chia 10 tàu", ["phan_tan_rui_ro", "song_con_tai_chinh"], 2),
                        ("biz03_d20_guild_quality_standards", "Phường Hội Thủ Công Trung Cổ: Dùng Nhãn Kiểm Định Chất Lượng Bảo Vệ Giá Bán vs Bẫy Bảo Thủ Chặn Đổi Mới", "Khi nào tiêu chuẩn nghề nâng biên lợi nhuận và khi nào nó biến thành rào cản khiến xưởng chết trước công nghệ mới", "Bảng đối chiếu lợi ích thương hiệu chung với nguy cơ trì trệ sáng tạo", ["phuong_hoi_thu_cong", "chuan_chat_luong"], 2),
                        ("biz03_d21_ancient_merchant_credit_rules", "Hệ Thống Tin Dụng Thương Nhân Trên Đảo: Danh Tiếng Là Tài Sản Thế Chấp Thanh Khoản Cao Nhất", "Vì sao một lời thất hứa ở hội chợ khiến thương nhân bị cắt nguồn hàng toàn châu lục nhanh hơn án tòa", "Checklist xây điểm tín dụng B2B không tài sản thế chấp cho chủ nhỏ ngày nay", ["uy_tin_thuong_mai", "tin_dung_b2b"], 2),
                        ("biz03_d22_ch01_review", "Ôn Tập Nửa Đầu Khóa 3: Từ Sổ Đất Sét Lưỡng Hà Đến Commenda, Kế Toán Kép & Kiểm Soát Rủi Ro Tập Trung", "Rút ra 5 công cụ tài chính bất biến giúp doanh nghiệp sống sót từ thời cổ đến hôm nay", "Bảng tổng hợp 5 công cụ giảm rủi ro vốn có tuổi đời trên 500 năm", ["review", "lich_su_tai_chinh"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz03_ch02_joint_stock_industrial_empires",
            "Chương 2: Công Ty Cổ Phần 1602, Mạng Thông Tin, Cách Mạng Công Nghiệp & Các Hệ Thống Khổng Lồ (Day 23–45)",
            "Chứng kiến bước nhảy vọt từ vốn vĩnh viễn của công ty cổ phần đến sản xuất hàng loạt và bán lẻ đại chúng.",
            [
                _bunit(
                    "biz03_u03_voc_rothschild_industrial",
                    "Công ty Đông Ấn Hà Lan VOC (1602), Sàn chứng khoán, Mạng tin Rothschild & Làn sóng Cách mạng Công nghiệp",
                    "Hiểu cách khóa vốn dài hạn không rút ngang và đòn bẩy máy móc–thông tin thay đổi quy mô kinh doanh nhân loại.",
                    [
                        ("biz03_d23_voc_1602_permanent_capital", "Công Ty Cổ Phần Đầu Tiên VOC (1602) & Sàn Amsterdam: Biến Vốn Ngắn Hạn Thành Vốn Vĩnh Viễn Có Thanh Khoản", "Cổ đông muốn rút tiền thì bán cổ phần trên sàn chứ không đòi rút tàu gỗ từ công ty — mở khóa đầu tư dài hạn", "So sánh cấu trúc vốn góp rút theo chuyến với công ty cổ phần vốn vĩnh viễn", ["voc_1602", "von_vinh_vien"], 2),
                        ("biz03_d24_tulip_and_south_sea_bubbles", "Giải Phẫu Bong Bóng Hoa Tulip (1637) & South Sea (1720): Cơ Chế Đòn Bẩy Tín Dụng Thổi Giá Vượt Giá Trị Thật", "Nhận diện khoảnh khắc người mua không còn quan tâm dòng tiền sản phẩm mà chỉ mong bán lại cho người đến sau", "Bảng 5 dấu hiệu bong bóng tài sản lặp lại y hệt qua 400 năm", ["bong_bong_tai_san", "south_sea_1720"], 2),
                        ("biz03_d25_boulton_watt_leasing_model", "Boulton & Watt (1775): Bán Máy Hơi Nước Theo Mô Hình Thu 1/3 Tiền Than Tiết Kiệm Được Thay Vì Thu Một Cục Quá Đắt", "Đỉnh cao định giá theo giá trị tạo ra (`Value-Based Pricing`) giúp khách hàng nghèo vốn vẫn dám ký mua", "Bảng tính P&L khách hàng và hãng máy theo hợp đồng chia sẻ tiết kiệm năng lượng", ["boulton_watt", "value_pricing_co_dien"], 3),
                        ("biz03_d26_rothschild_information_speed", "Mạng Lưới Thông Tin Nhanh Hơn Thị Trường Của Gia Tộc Rothschild: Chênh Lệch Tốc Độ Tin Tức Tạo Ra Giá Trái Phiếu", "Đầu tư vào hạ tầng chuyển phát, kho vận và người tin cậy ở mọi cảng lớn tạo lợi thế quyết định trước đối thủ", "Bài học xây lợi thế dữ liệu sớm hợp pháp cho doanh nghiệp thời hiện đại", ["loi_the_thong_tin", "rothschild_network"], 3),
                        ("biz03_d27_josiah_wedgwood_brand_pricing", "Josiah Wedgwood Thế Kỷ 18: Biến Đồ Gốm Gia Dụng Thành Xa Xỉ Phẩm Hoàng Gia Qua Định Vị Thương Hiệu & Showroom", "Sử dụng chiến lược 'hiệu ứng hào quang từ tầng lớp tinh hoa' để bán gốm phổ thông biên lãi gấp 3 đối thủ", "Phân tích chiến lược phân tầng sản phẩm sang trọng kéo doanh số dòng đại trà", ["wedgwood", "dinh_vi_thuong_hieu"], 3),
                        ("biz03_d28_railway_boom_and_crash", "Cơn Sốt Đường Sắt Anh – Mỹ Thế Kỷ 19: Hạ Tầng Làm Giàu Cho Kinh Tế Thật Nhưng Khiến Đa Số Nhà Đầu Tư Đợt Đầu Thua Lỗ", "Bài học cốt lõi về chu kỳ hạ tầng: người xây thừa công suất phá sản, người dùng hạ tầng giá rẻ về sau thắng lớn", "Đối chiếu tài chính giữa hãng đường sắt phá sản và doanh nghiệp hưởng lợi từ cước vận tải giảm 80%", ["con_sot_duong_sat", "chu_ky_ha_tang"], 3),
                        ("biz03_d29_sears_catalog_distribution", "Sears & Roebuck (1890s): 'Amazon Của Thế Kỷ 19' Dùng Cuốn Catalog Giao Hàng Qua Bưu Điện Phá Thế Độc Quyền Cửa Hàng Làng", "Tận dụng hạ tầng đường sắt và bưu điện giá rẻ vừa mở rộng để bán hàng giá thấp hơn tiệm tạp hóa địa phương 30%", "Bảng so sánh cấu trúc chi phí cửa hàng mặt phố với bán lẻ qua catalog và kho trung tâm", ["sears_catalog", "phan_phoi_tu_xa"], 3),
                        ("biz03_d30_henry_ford_assembly_flywheel", "Dây Chuyền Henry Ford & Nghịch Lý Giảm Giá Để Tăng Tổng Lợi Nhuận: Giảm Thời Gian Lắp Từ 12 Giờ Xuống 93 Phút", "Tăng lương công nhân gấp đôi để ổn định nhân sự và biến chính công nhân thành người mua ô tô", "Bảng tính điểm hòa vốn khi giảm giá bán 40% nhờ sản lượng tăng gấp 10", ["henry_ford", "vong_xoay_san_luong"], 3),
                        ("biz03_d31_alfred_sloan_segmentation", "Alfred Sloan (General Motors) Đánh Bại Ford Model T Bằng Chiến Lược Phân Khúc 'Một Chiếc Xe Cho Mọi Túi Tiền'", "Chứng minh sự nguy hiểm khi giữ mãi một sản phẩm đơn nhất trong khi khách hàng đã giàu lên và đòi cá nhân hóa", "Case đối chiếu Model T đơn sắc thắng giai đoạn 1 vs GM đa phân khúc thắng giai đoạn 2", ["gm_sloan", "phan_khuc_san_pham"], 3),
                        ("biz03_d32_mitsui_genkin_kakene_nashi", "Nhà Buôn Mitsui Thời Edo Với Nguyên Lý 'Tiền Mặt – Một Giá Niêm Yết' Phá Vỡ Lệ Nói Thách & Bán Chịu Tồn Đọng", "Cắt nhỏ mét vải bán theo nhu cầu thực giúp người dân thường mua được và quay vòng tiền mặt hàng ngày", "So sánh dòng tiền tiệm bán chịu giá cao quay vòng chậm vs cửa hàng một giá tiền tươi", ["mitsui_edo", "mot_gia_tien_mat"], 3),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz03_u04_great_depression_and_k03_capstone",
                    "Khủng hoảng 1929, Bài học đòn bẩy quá mức & Capstone Truy Vết Mô Hình Cổ Điển Vào Thời Nay",
                    "Nhìn rõ chu kỳ bùng nổ – vỡ nợ lịch sử và quy đổi các phát minh thương mại cổ đại/cận đại thành công cụ thời nay.",
                    [
                        ("biz03_d33_crash_1929_margin_debt", "Đại Khủng Hoảng 1929 & Bẫy Mua Ký Quỹ (`Margin 10%`): Đòn Bẩy Nhân Đôi Niềm Vui Lúc Tăng Và Xóa Sạch Tài Sản Lúc Giảm", "Khi thị trường giảm chỉ 10%, đòn bẩy 1:10 đốt sạch 100% vốn tự có và kích hoạt bán tháo dây chuyền", "Bảng tính toán tác động đòn bẩy 1:1, 1:3 và 1:10 trong kịch bản sụt giảm 30%", ["khung_hoang_1929", "bay_margin"], 3),
                        ("biz03_d34_retail_chain_birth_a_and_p", "Chuỗi Cửa Hàng Tự Phục Vụ `Piggly Wiggly & A&P`: Xóa Bỏ Quầy Thu Ngân Chờ Đợi Để Tăng Sức Mua Tự Chọn", "Sắp xếp lối đi một chiều và niêm yết giá rõ trên kệ giúp giảm 50% nhân công đứng lấy hàng", "Phân tích năng suất doanh thu trên mỗi m² và mỗi nhân viên trước/sau mô hình tự chọn", ["tu_phuc_vu", "nang_suat_ban_le"], 3),
                        ("biz03_d35_historical_failure_antipatterns", "4 Lỗi Lặp Lại Xuyên 2.000 Năm Khiến Các Đế Chế Thương Mại Sụp Đổ: Vay Ngắn Nuôi Dài, Kiêu Ngạo Công Nghệ Mới, Quá Phụ Thuộc 1 Chủ Nợ", "Nhận diện mô thức chung trước khi doanh nghiệp lớn gãy đổ ở mọi thời đại", "Bảng chẩn đoán 4 triệu chứng phá sản lịch sử áp cho doanh nghiệp SME hiện đại", ["quy_luat_sup_do", "vay_ngan_nuoi_dai"], 3, "pitfalls_debug"),
                        ("biz03_d36_commenda_to_modern_angel", "Di Sản Từ `Commenda` Đến Hợp Đồng Góp Vốn Thử Nghiệm Hiện Đại: Cấu Trúc Chung Vốn Với Người Có Tiền Mà Không Mất Quyền Điều Hành", "Ứng dụng nguyên tắc chia rủi ro hạn chế và phân bổ lãi ưu tiên của Venice vào kèo mở quán/dự án nhỏ", "Mẫu khung phân bổ vốn và lợi nhuận giữa Nhà đầu tư góp tiền và Founder vận hành", ["ung_dung_commenda", "cau_truc_gop_von"], 3),
                        ("biz03_d37_historical_evolution_map", "Bản Đồ Tiến Hóa 6 Bước Của Thể Chế Kinh Doanh: Đổi Chác → Tiền Xu → Tín Dụng → Kế Toán Kép → Cổ Phần → Chuỗi & Nền Tảng", "Nhìn tổng thể mỗi bước nhảy đều giải quyết đúng một nút thắt về niềm tin hoặc chi phí nhân bản", "Bản đồ lịch sử thể chế thương mại 4.000 năm kèm câu hỏi ứng dụng thực tế", ["tien_hoa_thuong_mai", "6_buoc_the_che"], 3),
                        ("biz03_d38_k03_full_review", "Ôn Tập Tổng Hợp Khóa 3: Toàn Bộ Cơ Chế Tài Chính, Hợp Đồng & Dây Chuyền Từ Cổ Đại Đến Thế Kỷ 20", "Kiểm tra khả năng liên kết lịch sử thương mại với bài toán vận hành kinh doanh ngày nay", "Bộ 12 câu hỏi giải mã cơ chế lợi nhuận đằng sau các phát minh thương mại lớn", ["review", "tong_on_khoa_3"], 3, "review"),
                        ("biz03_d39_k03_cap1_commenda_deal", "Capstone Khóa 3 (1/7): Thiết Kế Một Giao Kèo Góp Vốn Kiểu `Commenda` Hiện Đại Cho Dự Án Nhỏ Vốn 200 Triệu", "Quy định rõ người góp vốn chịu giới hạn, người vận hành hưởng công và cơ chế chia lãi minh bạch", "Bản đề xuất hợp tác 2 bên gồm kịch bản lãi 40% và kịch bản lỗ 30%", ["capstone", "thiet_ke_commenda_k03"], 3, "capstone"),
                        ("biz03_d40_k03_cap2_value_pricing", "Capstone Khóa 3 (2/7): Áp Dụng Mô Hình Thu Phí Theo Giá Trị Tiết Kiệm Kiểu Boulton–Watt Cho Sản Phẩm B2B Ngày Nay", "Tính bài toán chia sẻ lợi ích giúp khách hàng không cần chi vốn lớn ban đầu vẫn đồng ý ký", "Bảng tính P&L mô hình trả theo hiệu quả cho 1 dịch vụ tiết kiệm điện/nhân sự", ["capstone", "boulton_watt_k03"], 3, "capstone"),
                        ("biz03_d41_k03_cap3_cash_oneprice", "Capstone Khóa 3 (3/7): Thiết Kế Cuộc Cải Tổ Bán Hàng 'Một Giá – Tiền Tươi – Chia Nhỏ Khẩu Phần' Kiểu Mitsui Cho Cửa Hàng Địa Phương", "Xóa tình trạng bán chịu khó đòi và nâng tốc độ quay vòng vốn hàng tồn lên gấp đôi", "Kế hoạch cải tổ dòng tiền tiệm bán lẻ truyền thống trong 30 ngày", ["capstone", "mitsui_retail_k03"], 3, "capstone"),
                        ("biz03_d42_k03_cap4_bubble_audit", "Capstone Khóa 3 (4/7): Thực Hành Thẩm Định Một Cơn Sốt Tài Sản Hiện Tại Bằng Bộ Tiêu Chí Bong Bóng Tulip & Đường Sắt", "Tách riêng phần giá trị sử dụng thực khỏi phần kỳ vọng bán lại cho người sau", "Báo cáo 1 trang kiểm định rủi ro bong bóng của một thị trường đang nóng", ["capstone", "tham_dinh_bong_bong_k03"], 4, "capstone"),
                        ("biz03_d43_k03_cap5_distribution_lever", "Capstone Khóa 3 (5/7): Thiết Kế Mô Hình Tiếp Cận Vùng Sâu/Ngách Mới Nhờ Hạ Tầng Giao Vận Số Kiểu Sears Thế Kỷ 21", "Thay thế mặt bằng đắt đỏ bằng nội dung chuẩn + đối tác giao nhận sẵn có", "Bản đồ phân phối trực tiếp không mặt bằng cho một sản phẩm địa phương", ["capstone", "sears_hien_dai_k03"], 4, "capstone"),
                        ("biz03_d44_k03_cap6_leverage_stress", "Capstone Khóa 3 (6/7): Kiểm Tra Sức Chịu Đựng Khủng Hoảng 1929 Cho Bảng Cân Đối Tài Chính Cá Nhân & Doanh Nghiệp", "Kiểm thử xem khi doanh thu giảm 40% trong 6 tháng thì định phí và nợ vay có kéo sập hệ thống không", "Bảng stress-test 3 kịch bản sụt giảm doanh thu và mức dự phòng tối thiểu", ["capstone", "stress_test_k03"], 4, "capstone"),
                        ("biz03_d45_k03_cap7_signoff", "Capstone Khóa 3 (7/7): Trình Bày Hồ Sơ Quy Đổi 5 Cơ Chế Thương Mại Lịch Sử Vào Kế Hoạch Kinh Doanh Hiện Đại", "Hoàn thiện tổng kết Khóa 3, sẵn sàng bước vào các làn sóng hiện đại từ 1950 đến Kỷ nguyên AI 2026+", "Báo cáo tổng kết Khóa 3: 5 đòn bẩy lịch sử ứng dụng cho SME Việt Nam", ["capstone", "nghiem_thu_khoa_3"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K04: Các Làn Sóng Kinh Doanh Hiện Đại → Kỷ Nguyên AI (1950–2026+) (50 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C04_SPEC = _cspec(
    "biz04_modern_to_ai_business_waves",
    "Khóa 4: Các Làn Sóng Kinh Doanh Hiện Đại Đến Kỷ Nguyên AI 2026+ (Nhượng Quyền, Float, SaaS, Sàn, D2C & Công Ty Tinh Gọn)",
    "core",
    ["biz03_ancient_to_industrial_commerce"],
    "Lịch sử mô hình hiện đại 1950–2026+: Franchise bất động sản McDonald's, Walmart Cross-Docking, Costco Float, Toyota JIT, SaaS & Nền tảng 2 chiều, D2C Livestream & AI Solo Company",
    "Giải phẫu từng làn sóng kiếm tiền lớn nhất từ nửa sau thế kỷ 20 đến 2026+ bằng công thức tài chính thực tế, kèm ca thắng – ca thua của từng mô hình.",
    [
        make_chapter(
            "biz04_ch01_franchise_retail_lean_waves",
            "Chương 1: Làn Sóng Nhượng Quyền, Bán Lẻ Kho Tối Ưu, Float Hội Viên & Lean JIT (Day 1–24)",
            "Hiểu bí mật tài chính thật phía sau các đế chế vật lý thống trị cuối thế kỷ 20 trước khi internet xuất hiện.",
            [
                _bunit(
                    "biz04_u01_mcdonalds_walmart_costco",
                    "Bất động sản ẩn sau Hamburger (McDonald's), Logistics Walmart, Float hội viên Costco & Vòng quay tiền âm",
                    "Nhìn xuyên qua lớp vỏ sản phẩm để thấy cỗ máy tài chính thật tạo ra lợi nhuận khổng lồ.",
                    [
                        ("biz04_d01_ray_kroc_real_estate_franchise", "McDonald's Không Sống Nhờ Bán Bánh Mì Kẹp Mà Nhờ Kinh Doanh Bất Động Sản Cho Người Nhận Quyền Thuê Lại", "Cấu trúc dòng tiền hai tầng: mua/thuê dài hạn đất vàng bằng vốn nhượng quyền rồi thu tiền thuê tính % doanh thu", "Bảng P&L đối chiếu hãng nhượng quyền ăn chênh lệch nguyên liệu vs sở hữu bất động sản thuê lại", ["mcdonalds_franchise", "nhuong_quyen_bds"], 1),
                        ("biz04_d02_franchise_trap_for_buyers", "Mặt Trái Của Nhượng Quyền Giá Rẻ Tại Việt Nam: Khi Bên Bán Chỉ Kiếm Tiền Từ Set-up Và Ép Mua Nguyên Liệu Đắt", "Phân tích ca chủ quán F&B bỏ 600 triệu mua thương hiệu trà sữa nổi nhanh rồi gánh lỗ định phí", "Checklist 12 câu thẩm định tài chính bắt buộc trước khi ký hợp đồng nhượng quyền", ["bay_nhuong_quyen", "tham_dinh_franchise"], 1, "pitfalls_debug"),
                        ("biz04_d03_walmart_cross_docking", "Walmart & Kỹ Thuật 'Cross-Docking': Hàng Từ Xe Tải Nhà Cung Cấp Sang Thẳng Xe Giao Cửa Hàng Không Nằm Kho", "Cách hạ chi phí lưu kho và cước vận chuyển để bán rẻ hơn đối thủ 15% mà vẫn giữ biên lãi ròng đều đặn", "Sơ đồ tối ưu vòng quay tồn kho bán lẻ và bảng P&L biên mỏng – vòng quay nhanh", ["walmart_cross_docking", "toi_uu_ton_kho"], 1),
                        ("biz04_d04_costco_membership_float", "Costco Bán Hàng Gần Như Hòa Vốn Nhưng Lãi Hàng Tỷ USD Nhờ Phí Hội Viên Trả Trước 100% Biên Lợi Nhuận", "Giới hạn chỉ 4.000 mã hàng tinh tuyển thay vì 100.000 mã để dồn sức mua ép giá sỉ sâu nhất", "Bảng tính P&L cửa hàng hội viên: tách phần doanh thu bán hàng và lợi nhuận từ phí thẻ năm", ["costco_membership", "float_hoi_vien"], 2),
                        ("biz04_d05_sam_club_vs_failing_supermarkets", "Vì Sao Siêu Thị Truyền Thống Biên 30% Thua Câu Lạc Bộ Hội Viên Biên 11% Khi Lạm Phát Tăng?", "Phân tích tâm lý trung thành khi khách đã trả phí thẻ năm nên buộc quay lại mua tối đa hóa giá trị thẻ", "Bảng đối chiếu cấu trúc khách hàng giữ chân giữa siêu thị mở và mô hình hội viên", ["hoi_vien_trung_thanh", "bien_mong_ben_vung"], 2),
                        ("biz04_d06_toyota_lean_jit", "Toyota Lean & `Just-In-Time (JIT)`: Coi Hàng Tồn Kho Là Vốn Chết Và Lãng Phí Bị Che Giấu", "Sản xuất theo tín hiệu kéo `Kanban` của đơn hàng thật và dừng chuyền ngay khi phát hiện lỗi nhỏ", "Bài tập tính lượng vốn lưu động giải phóng khi giảm tồn kho nguyên liệu từ 45 ngày xuống 10 ngày", ["toyota_jit", "san_xuat_tinh_gon"], 2),
                        ("biz04_d07_jit_fragility_supply_shock", "Điểm Yếu Chết Người Của `Just-In-Time` Khi Đứt Gãy Chuỗi Cung Ứng (Covid/Biến Động Chip) & Phương Án Dự Phòng `Just-In-Case`", "Cân bằng giữa tiết kiệm tồn kho cho linh kiện phổ thông và dự trữ đệm cho linh kiện nút cổ chai", "Ma trận phân loại tồn kho an toàn cho linh kiện dễ thay thế vs linh kiện độc quyền", ["jit_vs_jic", "rui_ro_chuoi_cung_ung"], 2),
                        ("biz04_d08_negative_working_capital", "Vũ Khí Vốn Lưu Động Âm (`Negative Working Capital`): Thu Tiền Khách Ngay Hôm Nay, 60 Ngày Sau Mới Trả Nhà Cung Cấp", "Cách Amazon, Dell thời kỳ đầu và siêu thị lớn tăng trưởng không cần vay nhiều ngân hàng", "Bảng mô phỏng dòng tiền khi DSO = 2 ngày, DIO = 15 ngày, DPO = 45 ngày", ["von_luu_dong_am", "don_bay_dpo"], 2),
                        ("biz04_d09_gillette_razor_and_blade", "Mô Hình Dao Cạo & Lưỡi Dao (`Razor & Blade`): Bán Máy Chính Giá Vốn Để Thu Lãi Tái Mua Phụ Kiện Trọn Đời", "Ứng dụng đúng vào máy in – hộp mực, máy lọc nước – lõi lọc, phần mềm cơ bản – gói mở rộng", "Bảng tính vòng đời khách hàng (LTV) mô hình thiết bị + vật tư tiêu hao 36 tháng", ["razor_and_blade", "tai_mua_phu_kien"], 2),
                        ("biz04_d10_subscription_box_trap", "Bẫy 'Hộp Thuê Bao Thử Nghiệm' (`Subscription Box` Vật Lý): Chi Phí Đóng Gói – Vận Chuyển Cao + Khách Hủy Sau Tháng Thứ 2", "Đối chiếu lý do mô hình thuê bao đồ vật lý dễ vỡ CAC/LTV hơn thuê bao phần mềm hoặc dịch vụ thiết yếu", "Bảng P&L ca thua Subscription Box mỹ phẩm vì CAC cao hơn 4 tháng lãi gộp", ["subscription_vat_ly", "churn_rate"], 2),
                        ("biz04_d11_dell_direct_build_to_order", "Dell Direct Build-To-Order Thập Niên 90: Xóa Bỏ Cửa Hàng Trung Gian & Chỉ Lắp Máy Khi Đã Nhận Tiền Đặt Online", "Biến tốc độ mất giá nhanh của linh kiện PC từ nỗi ác mộng tồn kho thành lợi thế rẻ hơn đối thủ 20%", "So sánh chu kỳ tiền mặt giữa nhà sản xuất bán qua đại lý vs bán trực tiếp theo đơn", ["build_to_order", "dell_direct"], 2),
                        ("biz04_d12_southwest_low_cost_discipline", "Kỷ Luật Cắt Bỏ Mọi Định Phí Không Tạo Giá Trị: Southwest Airlines Chỉ Dùng Một Dòng Máy Bay Boeing 737", "Giảm tồn kho phụ tùng, đào tạo chéo phi hành đoàn và xoay vòng máy bay 20 phút tại cửa ra", "Bài học chọn tối đa 1–2 chuẩn thiết bị/quy trình khi mở rộng chuỗi dịch vụ Việt Nam", ["mo_hinh_gia_re", "ky_luat_van_hanh"], 2),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz04_u02_saas_marketplace_d2c_creator",
                    "Phần mềm thuê bao (SaaS), Nền tảng 2 chiều (Marketplace), D2C – Livestream & Kỷ nguyên Công ty 1–5 người dùng AI 2026+",
                    "Nắm chắc động cơ kinh tế số hiện đại từ 2000 đến 2026+ để biết lúc nào nên tham gia nền tảng và lúc nào tự chủ kênh riêng.",
                    [
                        ("biz04_d13_saas_recurring_revenue", "Cách Mạng `SaaS` (Phần Mềm Thuê Bao): Đổi Doanh Thu 1 Cục Khó Dự Đoán Sang Doanh Thu Định Kỳ Hàng Tháng (`MRR / ARR`)", "Giải mã các chỉ số sống còn: `Churn Rate`, `Net Revenue Retention (NRR)`, `Payback Period`", "Bảng tính mô phỏng công ty SaaS 300 khách với churn 2% vs churn 8%/tháng", ["saas_mrr_arr", "churn_nrr"], 2),
                        ("biz04_d14_two_sided_marketplace", "Nền Tảng Hai Chiều (`Two-Sided Marketplace` — Grab, Shopee, Airbnb): Bài Toán 'Con Gà – Quả Trứng' & Tỷ Lệ Thu Phí (`Take Rate`)", "Tại sao nền tảng giai đoạn đầu phải trợ giá một phía ít nhạy cảm giá hơn để kéo phía còn lại", "Bảng tính Take Rate bền vững vs đốt tiền khuyến mãi mất kiểm soát", ["marketplace_hai_chieu", "take_rate"], 2),
                        ("biz04_d15_platform_dependency_squeeze", "Quy Luật 'Hút Phí' Của Mọi Sàn Thương Mại Điện Tử Sau Giai Đoạn Trợ Giá: Phí Cố Định + Phí Quảng Cáo + Phí Thanh Toán", "Tính con số thực tế khi tổng chi phí sàn ăn từ 12% đến 28% doanh thu bán lẻ 2025–2026", "Bảng P&L nhà bán hàng Shopee/TikTok Shop trước và sau khi phí sàn tăng", ["chi_phi_san_tmdt", "le_thuoc_nen_tang"], 3),
                        ("biz04_d16_freemium_vs_free_trial", "Mô Hình `Freemium` vs `Dùng Thử 14 Ngày` (`Free Trial`): Đừng Miễn Phí Nếu Chi Phí Phục Vụ Người Dùng Free Quá Cao", "Tỷ lệ chuyển đổi trả phí chuẩn của Freemium (2–4%) đòi hỏi phễu đầu vào cực lớn", "Bảng tính điểm hòa vốn chi phí máy chủ/hỗ trợ khi chạy gói miễn phí", ["freemium_vs_trial", "chuyen_doi_tra_phi"], 3),
                        ("biz04_d17_d2c_private_label_playbook", "Làn Sóng `D2C` (Bán Thẳng Từ Nhà Máy/Thương Hiệu Tới Tay Người Dùng): Kiểm Soát Dữ Liệu Khách & Tái Mua", "Cách dùng đơn đầu qua sàn để kéo khách về kênh riêng chăm sóc bán lại biên cao", "Kế hoạch 2 bước kéo tỷ lệ mua lại tăng từ 12% lên 35% qua kênh chăm sóc trực tiếp", ["mo_hinh_d2c", "du_lieu_khach_hang"], 3),
                        ("biz04_d18_livestream_shoppertainment", "Kinh Tế Học `Livestream & Shoppertainment` (2022–2026): Đột Biến Doanh Số vs Rủi Ro Đốt Tiền Hoa Hồng KOC & Hoàn Đơn", "Tính bài toán thực tế khi hoa hồng KOC + phí sàn + voucher + chi phí hoàn hàng vượt 45% giá bán", "Bảng đối chiếu 1 phiên live lãi thật nhờ hàng mồi + combo vs phiên live tỷ lệ hoàn 25% lỗ sấp mặt", ["livestream_commerce", "bay_hoan_don"], 3),
                        ("biz04_d19_creator_economy_media_moat", "Thương Hiệu Cá Nhân & `Creator Economy`: Biến Sự Chú Ý Thành Kênh Phân Phối Sở Hữu Riêng Giảm `CAC` Về Thấp Nhất", "Khác biệt giữa nổi tiếng câu view vô thưởng vô phạt với xây tệp người theo dõi đúng nghề mua hàng thật", "Cấu trúc phễu Nội dung giáo dục → Danh sách email/Zalo → Sản phẩm biên cao", ["creator_economy", "ha_chi_phi_cac"], 3),
                        ("biz04_d20_community_led_commerce", "Kinh Doanh Dựa Vào Cộng Đồng (`Community-Led Growth`): Khi Khách Hàng Tin Nhau Và Tự Giải Đáp Cho Nhau", "Giảm chi phí hỗ trợ khách hàng và nâng tỷ lệ giữ chân khi tạo không gian chia sẻ chuyên môn thật", "Thiết kế cộng đồng chuyên môn 500 thành viên nuôi doanh số bền vững", ["community_led", "giu_chan_khach"], 3),
                        ("biz04_d21_micro_team_ai_era_2026", "Kỷ Nguyên Doanh Nghiệp Siêu Tinh Gọn Dùng AI (2025–2026+): Đội 1–5 Người Đạt Công Suất Của Công Ty 30 Người Xưa", "Ứng dụng AI vào viết nội dung chuẩn hóa, phân tích dữ liệu, chăm sóc đơn giản, tự động hóa quy trình nội bộ", "Bản đồ thay thế 5 tác vụ tốn nhân công nhất trong công ty nhỏ bằng AI có kiểm soát con người", ["doanh_nghiep_tinh_gon_ai", "nang_suat_2026"], 3),
                        ("biz04_d22_ai_wrapper_trap_2026", "Cảnh Báo Làn Sóng 'Vỏ Bọc AI' Dễ Chết Yểu: Khi Mô Hình Gốc Nâng Cấp Thì Toàn Bộ Startup Bị Xóa Sổ Trong 1 Đêm", "Cách tránh chết yểu: nắm quy trình nghiệp vụ chuyên ngành, dữ liệu riêng và trách nhiệm đầu ra cuối cùng", "Tiêu chí phân biệt công cụ AI dễ bị nuốt chửng vs giải pháp gắn sâu vào quy trình doanh nghiệp", ["bay_ai_wrapper", "du_lieu_doc_quyen"], 3, "pitfalls_debug"),
                        ("biz04_d23_hybrid_offline_plus_digital", "Mô Hình Lai Chống Sụp Đổ (`OMO — Online Merge Offline`): Quán Nhỏ + Đặt Hàng Số + Giao Nhanh Bán Kính 3km", "Tận dụng mặt bằng hẻm rẻ làm bếp/kho trung tâm kết hợp kênh online để đánh bại mặt tiền đắt đỏ", "Bảng P&L so sánh quán mặt tiền 45tr/tháng vs mô hình OMO trong ngõ 12tr/tháng", ["mo_hinh_omo", "mat_bang_tinh_gon"], 3),
                        ("biz04_d24_ch01_review_modern_waves", "Ôn Tập Nửa Đầu Khóa 4: Giải Mã Cơ Chế Lãi Thật Từ McDonald's, Costco, SaaS Đến AI Tinh Gọn 2026+", "Rà lại 10 mô hình kinh doanh tiêu biểu xem mô hình nào tạo Float, mô hình nào tối ưu kho và mô hình nào dễ lỗ ngầm", "Bảng so sánh cấu trúc doanh thu & rủi ro của 10 làn sóng hiện đại", ["review", "tong_on_lan_song_hien_dai"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
        make_chapter(
            "biz04_ch02_wave_comparison_hybrid_and_capstone",
            "Chương 2: Chu Kỳ Sống Của Làn Sóng Kinh Doanh, Case Thắng–Thua & Thiết Kế Mô Hình Lai Thời 2026+ (Day 25–50)",
            "Biết cách chọn thời điểm nhảy vào một làn sóng, lúc nào nên rút hoặc xoay trục, và ghép 2–3 cơ chế thành mô hình sinh lời riêng.",
            [
                _bunit(
                    "biz04_u03_wave_lifecycle_and_case_studies",
                    "Vòng đời 4 pha của một làn sóng kinh doanh, Thời điểm vàng vào–ra & Giải phẫu ca thắng–thua hiện đại",
                    "Không bao giờ mua thiết bị hay nhập hàng số lượng lớn ở pha cuối khi mọi người ai cũng đổ xô mở.",
                    [
                        ("biz04_d25_four_phases_business_wave", "4 Pha Của Mọi Làn Sóng Kinh Doanh: Khai Phá Đau Đớn → Tăng Tốc Dễ Dàng → Bão Hòa Cắt Giá → Thanh Lọc Sống Còn", "Nhận biết dấu hiệu pha 3 bão hòa (mặt bằng nhan nhản, quảng cáo tăng gấp 3, biên gộp giảm một nửa)", "Bảng nhận diện pha 1–4 áp cho mô hình trà chanh, sân pickleball, AI agency 2025–2026", ["vong_doi_lan_song", "nhan_dien_bao_hoa"], 3),
                        ("biz04_d26_fast_follower_vs_pioneer", "Người Đi Đầu Phá Băng Chết Sớm vs Người Đi Thứ Hai (`Fast Follower`) Hưởng Thành Quả Ít Rủi Ro Hơn", "Để kẻ đi đầu tự đốt tiền giáo dục thị trường rồi bước vào bằng quy trình tối ưu và giá vốn tốt hơn", "Phân tích ca Friendster vs Facebook, Nokia vs iPhone, và bài học cho tiệm nhỏ ở tỉnh", ["fast_follower", "di_sau_ve_truoc"], 3),
                        ("biz04_d27_case_wework_vs_iwg", "Đối Chiếu Ca Thua WeWork vs Ca Sống IWG (Regus): Thuê Dài Hạn – Cho Thuê Ngắn Hạn Và Cú Sốc Khi Định Giá Như Công Nghệ", "Không một mô hình bất động sản thâm dụng vốn nào có thể giả làm SaaS biên 80% khi khủng hoảng ập đến", "Bảng giải phẫu định phí thuê nhà dài hạn khi công suất lấp đầy tụt từ 85% xuống 55%", ["wework_vs_iwg", "dinh_phi_bat_dong_san"], 3),
                        ("biz04_d28_case_shopify_vs_amazon_merchants", "Chiến Lược Độc Lập Của Shopify ('Cung Cấp Vũ Khí Cho Người Bán D2C') Đối Đầu Sàn Tập Trung Amazon", "Tại sao làm công cụ hỗ trợ cho hàng triệu chủ shop vừa giữ được biên phần mềm cao vừa không đối đầu trực tiếp với khách", "So sánh cấu trúc kinh tế giữa bên sở hữu sàn kiểm soát khách vs bên cung cấp hạ tầng bán hàng", ["shopify_vs_amazon", "ha_tang_ban_hang"], 3),
                        ("biz04_d29_shein_ultra_fast_real_time", "Mô Hình Thời Trang Siêu Nhanh Shein: Sản Xuất Lô Siêu Nhỏ 100 Cái Đo Phản Ứng Thị Trường Trước Khi Nhân Bản", "Đảo ngược chuỗi dệt may truyền thống từ dự báo 6 tháng thành phản hồi dữ liệu thực trong 7 ngày", "Ứng dụng nguyên tắc test lô nhỏ 50–100 sản phẩm vào thời trang, phụ kiện và gia dụng tại VN", ["shein_lo_nho", "san_xuat_theo_du_lieu"], 3),
                        ("biz04_d30_combining_models_hybrid", "Ghép Mô Hình Tạo Lợi Thế Kép: Bán Thiết Bị Kèm Vật Tư + Thuê Bao Bảo Trì + Phí Cộng Đồng Học Tập", "Biến doanh thu 1 lần khó nuôi quân thành ba tầng doanh thu cộng hưởng trên cùng một tệp khách hàng", "Bảng tính P&L trước và sau khi ghép mô hình thuê bao bảo trì vào bán thiết bị", ["ghep_mo_hinh", "doanh_thu_da_tang"], 3),
                        ("biz04_d31_choosing_channel_by_margin", "Chọn Kênh Bán Dựa Trên Biên Lợi Nhuận Gộp: Hàng Biên < 25% Tuyệt Đối Không Chạy Quảng Cáo Đại Trà Giá Đắt", "Quy tắc chọn kênh: biên < 25% đi bằng lưu lượng tự nhiên/B2B; biên > 55% mới đủ sức nuôi quảng cáo trả phí", "Ma trận Biên Lợi Nhuận Gộp → Kênh Bán Tương Ứng cho 4 mức biên (15%, 30%, 50%, 75%)", ["bien_gop_kenh_ban", "cac_theo_bien"], 4),
                        ("biz04_d32_reverse_logistics_returns", "Chi Phí Ẩn Giết Chết E-Commerce: Hủy Đơn, Hoàn Hàng, Vỡ Hỏng & Tồn Kho Lẻ Size", "Tính đủ chi phí vận chuyển hai chiều, công đóng gói lại và tỷ lệ hao hụt vào giá bán ngay từ đầu", "Bảng mô phỏng tác động khi tỷ lệ hoàn tăng từ 5% lên 18% lên lãi ròng cuối tháng", ["chi_phi_hoan_don", "reverse_logistics"], 3, "pitfalls_debug"),
                        ("biz04_d33_dark_stores_15min_delivery", "Kho Tối (`Dark Store / Cloud Kitchen`) Giao Nhanh Nội Đô vs Bẫy Đốt Tiền Giao Hàng Miễn Phí", "Điều kiện tối thiểu về mật độ đơn trên mỗi km² để điểm giao nhanh không lỗ tiền shipper", "Tính điểm hòa vốn số đơn/ngày cho 1 bếp trung tâm không chỗ ngồi", ["cloud_kitchen", "dark_store_hoa_von"], 4),
                        ("biz04_d34_vietnam_tmdt_tax_2025_2026", "Tuân Thủ Quy Định Kê Khai & Thuế Trên Sàn TMĐT Việt Nam 2025–2026: Sàn Khấu Trừ/Khai Thay & Giá Bán Mới", "Cập nhật trách nhiệm kê khai thuế hộ/cá nhân kinh doanh online và cách điều chỉnh giá bán để giữ biên lãi", "Bảng tính lại giá bán lẻ online sau khi tính đủ thuế GTGT/TNCN, phí sàn và hoàn đơn 2026", ["thue_tmdt_2026", "giu_bien_loi_nhuan"], 3),
                        ("biz04_d35_ai_service_agency_vietnam", "Mô Hình Agency Tự Động Hóa & Tư Vấn AI Cho Doanh Nghiệp Truyền Thống VN 2026: Bán Kết Quả Tiết Kiệm Chứ Không Bán Prompt", "Cách chào bán gói tự động hóa CSKH, đối soát đơn và báo cáo tồn kho với giá 15–40tr/khách", "Đề xuất giá trị ROI giúp chủ xưởng hiểu bỏ 20 triệu tiết kiệm 8 triệu tiền lương mỗi tháng", ["ai_agency_b2b", "ban_roi_tiet_kiem"], 4),
                        ("biz04_d36_data_feedback_loop_asset", "Biến Lịch Sử Giao Dịch Thành Tài Sản Dữ Liệu Để Cá Nhân Hóa Tái Mua Mà Không Tốn Tiền Mua Lại Khách Cũ", "Gắn thẻ lịch sử mua hàng, chu kỳ hết sản phẩm và lời nhắc đúng ngày giúp khách quay lại tự nhiên", "Quy trình CRM gọn nhẹ trên bảng tính cho shop 1.000 khách hàng cũ", ["du_lieu_tai_mua", "crm_tinh_gon"], 3),
                        ("biz04_d37_dead_wave_exit_strategy", "Chiến Thuật Rút Lui Gọn Đẹp Khỏi Làn Sóng Đang Tàn Trước Khi Cháy Vốn Dự Phòng", "Nhận biết điểm giao cắt giữa chi phí giữ cửa hàng và giá trị thanh lý còn thu hồi được", "Kịch bản thanh lý hàng tồn, chuyển nhượng hợp đồng thuê và bảo toàn vốn danh dự", ["rut_lui_an_toan", "bao_toan_von"], 3),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz04_u04_modern_waves_capstone",
                    "Tổng hợp làn sóng hiện đại & Capstone Thiết Kế Mô Hình Kinh Doanh Lai Thời AI 2026+",
                    "Kết hợp ưu điểm của các làn sóng lớn để tạo mô hình kinh doanh gọn vốn, biên cao và có dòng tiền lặp lại.",
                    [
                        ("biz04_d38_cost_structure_matrix", "So Sánh Toàn Diện 6 Cấu Trúc Chi Phí Hiện Đại: Vật Lý Mặt Tiền vs OMO vs Kho Tối vs Sàn vs Sản Phẩm Số vs SaaS", "Đối chiếu vốn khởi đầu, định phí tháng, biên gộp, thời gian hoàn vốn và trần quy mô của 6 mô hình", "Bảng ma trận quyết định chọn cấu trúc chi phí theo lượng vốn cá nhân hiện có", ["ma_tran_mo_hinh", "so_sanh_6_cau_truc"], 3),
                        ("biz04_d39_subscription_hybrid_fnb_service", "Ứng Dụng Cơ Chế Hội Viên Trả Trước Kiểu Costco Vào Quán Địa Phương & Dịch Vụ Bảo Trì Tại Việt Nam", "Tạo gói thành viên năm hoặc thẻ trả trước ưu đãi để thu tiền mặt đầu kỳ tăng vốn lưu động", "Thiết kế gói thẻ hội viên giúp tiệm dịch vụ thu trước 60 triệu tiền mặt mỗi quý", ["the_hoi_vien_dia_phuong", "float_cho_shop_nho"], 4),
                        ("biz04_d40_lean_inventory_sme_vn", "Đưa Tinh Thần `Cross-Docking` & `Build-To-Order` Vào Cửa Hàng Vật Liệu, Nội Thất, Quà Tặng Để Cắt 60% Tồn Kho", "Chỉ trưng bày hàng mẫu chuẩn, giữ tồn kho tối thiểu cho 20% hàng bán chạy và đặt cắt/giao thẳng từ kho tổng", "Kế hoạch giảm vốn đọng kho từ 400 triệu xuống 150 triệu cho cửa hàng thương mại", ["cat_ton_kho", "trung_bay_mau"], 4),
                        ("biz04_d41_ai_copilots_margin_boost", "Dùng AI Làm Đòn Bẩy Nâng Biên Lợi Nhuận Ròng Từ 12% Lên 22% Cho Đội Ngũ Nhỏ Dưới 5 Người", "Tăng doanh thu/nhân sự thông qua giảm lỗi nhập liệu, rút ngắn thời gian sản xuất nội dung và hỗ trợ kỹ thuật", "Bảng đo lường năng suất trước/sau 30 ngày áp dụng công cụ AI vào 1 phòng ban nhỏ", ["ai_tang_bien_lai", "nang_suat_nhan_su"], 4),
                        ("biz04_d42_k04_full_review", "Ôn Tập Tổng Hợp Khóa 4: Mọi Làn Sóng Kinh Doanh Từ Nhượng Quyền 1955 Đến Doanh Nghiệp Tinh Gọn AI 2026+", "Hệ thống hóa điểm mạnh/yếu tài chính và bẫy ẩn của từng mô hình kinh doanh hiện đại", "Bảng tổng kết 12 làn sóng hiện đại và 12 cạm bẫy đi kèm", ["review", "tong_on_khoa_4"], 3, "review"),
                        ("biz04_d43_k04_cap1_wave_audit", "Capstone Khóa 4 (1/8): Chẩn Đoán Một Mô Hình Đang Hot Quanh Bạn Đang Ở Pha Nào Trong 4 Pha Sóng", "Đếm mật độ đối thủ, kiểm tra giá ads và biên gộp thực tế để kết luận còn ăn được hay đã bão hòa", "Báo cáo chẩn đoán pha thị trường 1 trang cho một ngành đang quan tâm", ["capstone", "chan_doan_pha_k04"], 4, "capstone"),
                        ("biz04_d44_k04_cap2_omo_design", "Capstone Khóa 4 (2/8): Chuyển Đổi Một Cửa Hàng Mặt Tiền Định Phí Cao Sang Mô Hình OMO Giảm 50% Tiền Thuê", "Giữ điểm nhận/giao tối gọn và kéo đơn đặt trước qua cộng đồng bán kính 3–5 km", "Bảng P&L so sánh trước và sau chuyển đổi mô hình OMO", ["capstone", "omo_chuyen_doi_k04"], 4, "capstone"),
                        ("biz04_d45_k04_cap3_recurring_layer", "Capstone Khóa 4 (3/8): Ghép Thêm Tầng Doanh Thu Định Kỳ (`Membership / Bảo Trì / Vật Tư Lặp Lại`) Vào Ý Tưởng Chính", "Biến khách mua một lần thành dòng tiền lặp lại hàng tháng/quý để ổn định doanh thu nền", "Thiết kế gói thuê bao/hội viên bổ trợ kèm dự phóng tăng LTV 2x", ["capstone", "tai_mua_dinh_ky_k04"], 4, "capstone"),
                        ("biz04_d46_k04_cap4_channel_pnl", "Capstone Khóa 4 (4/8): Lập Bảng P&L Đa Kênh (Sàn TMĐT + Livestream + Kênh Sở Hữu Riêng) Với Phí & Thuế Thực 2026", "Tách rõ lỗ/lãi từng kênh để kênh sàn làm phễu thu khách mới và kênh riêng thu lãi ròng", "Bảng tính P&L 3 kênh bán hàng cập nhật đủ phí sàn, hoàn đơn và thuế 2026", ["capstone", "pnl_da_kenh_k04"], 4, "capstone"),
                        ("biz04_d47_k04_cap5_neg_wc_plan", "Capstone Khóa 4 (5/8): Thiết Kế Phương Án Tối Ưu Tồn Kho & Đàm Phán Công Nợ Hướng Tới Vốn Lưu Động Nhẹ Nhất", "Áp dụng đặt hàng theo lô nhỏ + bán trước một phần + giãn kỳ thanh toán nhà cung cấp", "Sơ đồ rút ngắn Chu kỳ tiền mặt (CCC) thêm ít nhất 15 ngày", ["capstone", "toi_uu_ccc_k04"], 4, "capstone"),
                        ("biz04_d48_k04_cap6_ai_team_blueprint", "Capstone Khóa 4 (6/8): Bản Thiết Kế Đội Ngũ Siêu Tinh Gọn 2–3 Người + Bộ Quy Trình AI Giảm 60% Việc Thủ Công", "Phân định rõ phần việc nào máy móc AI nháp/tự động và phần việc nào con người chịu trách nhiệm duyệt cuối", "Sơ đồ vận hành AI + Con người cho doanh nghiệp siêu nhỏ 2026+", ["capstone", "doi_ngu_ai_k04"], 4, "capstone"),
                        ("biz04_d49_k04_cap7_stress_vs_copy", "Capstone Khóa 4 (7/8): Kiểm Thử Rủi Ro Nền Tảng (Bị Khóa Kênh / Tăng Phí Sàn / Hãng AI Gốc Cạnh Tranh)", "Xây phương án dự phòng giữ tệp dữ liệu khách ngoài sàn và giảm phụ thuộc một nguồn traffic duy nhất", "Kế hoạch 3 bước phòng thủ rủi ro phụ thuộc nền tảng bên thứ ba", ["capstone", "du_phong_nen_tang_k04"], 4, "capstone"),
                        ("biz04_d50_k04_cap8_signoff", "Capstone Khóa 4 (8/8): Nghiệm Thu Bản Thiết Kế Mô Hình Kinh Doanh Lai Hoàn Chỉnh Thời 2026+", "Trình bày bản tổng hợp mô hình, bảng P&L 3 kênh, đòn bẩy dòng tiền và kế hoạch phòng thủ nền tảng", "Hồ sơ tốt nghiệp Khóa 4 sẵn sàng đúc kết quy luật bất biến ở Khóa 5", ["capstone", "nghiem_thu_khoa_4"], 3, "capstone"),
                    ],
                    diff="advanced",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K05: 12 Điểm Chung Bất Biến 3.000 Năm & La Bàn Đọc Vị Xu Thế Mới (42 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C05_SPEC = _cspec(
    "biz05_twelve_invariants_trend_radar",
    "Khóa 5: 12 Điểm Chung Bất Biến Qua 3.000 Năm Thương Mại & La Bàn 5 Tín Hiệu Nhìn Nhận Đúng Xu Thế Thời Nay",
    "core",
    ["biz03_ancient_to_industrial_commerce", "biz04_modern_to_ai_business_waves"],
    "12 Quy luật kinh doanh bất biến xuyên thời đại, 5 Tín hiệu phát hiện xu thế mới sớm, Phân biệt Trend bong bóng với Xu thế cấu trúc & La bàn áp dụng thời 2026+",
    "Đúc kết toàn bộ điểm chung xuyên suốt từ Lưỡng Hà–Venice đến thời đại AI để xây dựng bộ lọc đọc vị chính xác đâu là xu thế dài hạn sinh lời và đâu là cơn sốt lùa gà ngắn hạn.",
    [
        make_chapter(
            "biz05_ch01_twelve_eternal_invariants",
            "Chương 1: Giải Phẫu 12 Điểm Chung Bất Biến Của Mọi Thời Đại Thương Mại (Day 1–22)",
            "Dù công cụ đổi từ thuyền buồm sang AI, 12 quy luật kinh tế học nền tảng này chưa bao giờ thay đổi.",
            [
                _bunit(
                    "biz05_u01_first_six_invariants",
                    "Quy luật 1–6: Chênh lệch thông tin, Tách sở hữu khỏi rủi ro, Quyền phân phối, Float, Cận biên về 0 & Nút cổ chai",
                    "Nhận diện 6 điểm chung cốt lõi giải thích vì sao cùng một sản phẩm mà kẻ giàu to người trắng tay.",
                    [
                        ("biz05_d01_inv1_arbitrage_every_era", "Điểm Chung #1 — `Arbitrage`: Mọi Lợi Nhuận Siêu Ngạch Đều Đến Từ Chênh Lệch Không Gian, Thời Gian Hoặc Năng Lực Chuyển Hóa", "Từ con đường tơ lụa, thương nhân đưa hàng xưởng về sàn, đến đưa công nghệ mới vào ngành truyền thống chậm đổi mới", "Phân tích 3 khoảng chênh lệch đang tồn tại quanh ngành bạn sống", ["quy_luat_arbitrage", "diem_chung_1"], 1),
                        ("biz05_d02_inv2_distribution_beats_product", "Điểm Chung #2 — Quyền Kiểm Soát Kênh Phân Phối Thường Thắng Sản Phẩm Tốt Hơn Nhưng Yếu Kênh Bán", "Vì sao Phoenicia, Sears, Walmart, Grab hay kênh Creator thắng thế trước nhiều xưởng làm đồ cực tốt nhưng chờ khách", "Bài toán phân bổ lại ngân sách: đừng dồn 95% vào làm hàng rồi còn 5% cho phân phối", ["phan_phoi_thang_san_pham", "diem_chung_2"], 1),
                        ("biz05_d03_inv3_float_negative_cash", "Điểm Chung #3 — `Float` & Vốn Lưu Động Âm: Cầm Tiền Khách Trước, Trả Nhà Cung Cấp Sau Là Nhiên Liệu Tăng Tốc Miễn Phí", "Liên kết từ ngân hàng đổi tiền cổ điển, vé tàu, thẻ Costco đến đặt cọc SaaS năm", "Mô phỏng sức mạnh tăng trưởng không nợ ngân hàng khi sở hữu dòng tiền trả trước", ["float_dong_tien", "diem_chung_3"], 2),
                        ("biz05_d04_inv4_near_zero_marginal_cost", "Điểm Chung #4 — Đòn Bẩy Chi Phí Cận Biên Gần Bằng 0: Từ Bản In Sách Gutenberg Đến Phần Mềm, Nội Dung & AI", "Khả năng bán lại cùng một tài sản trí tuệ hàng triệu lần mà không cần mở thêm nhà máy", "Cách cấy một phần tài sản nhân bản miễn phí vào cả doanh nghiệp vật lý", ["can_bien_bang_0", "diem_chung_4"], 2),
                        ("biz05_d05_inv5_control_the_bottleneck", "Điểm Chung #5 — Ai Nắm Nút Cổ Chai Thanh Toán, Cảng Biển Hay Tiêu Chuẩn Sẽ Thu Phí Toàn Hệ Sinh Thái", "Từ trạm thu phí Con đường tơ lụa, tiêu chuẩn đường ray tới cổng thanh toán Stripe và chip NVIDIA", "Tìm nút cổ chai nhỏ trong ngành địa phương nơi bạn có thể làm trạm trung chuyển", ["nut_co_chai_gia_tri", "diem_chung_5"], 2),
                        ("biz05_d06_inv6_asymmetric_risk_reward", "Điểm Chung #6 — Bất Đối Xứng Lỗ Giới Hạn – Lãi Mở Rộng: Thua Thì Mất Nhỏ, Thắng Thì Nhân Nhiều Lần", "Bài học tách rủi ro từ `Commenda Venice`, `Micro-Batch` và đặt cược có giới hạn cắt lỗ cứng", "Bảng thiết kế 3 kèo đầu tư/kinh doanh theo nguyên tắc giới hạn thua lỗ tối đa 10%", ["bat_doi_xung_rui_ro", "diem_chung_6"], 2),
                        ("biz05_d07_invariants_1_to_6_case_compare", "Đối Chiếu 6 Quy Luật Đầu Trên Một Ngành Cụ Thể (Thực Phẩm Sạch / Dịch Vụ Kỹ Thuật): Vì Sao Tiệm A Lãi Gấp 5 Tiệm B", "Áp thẳng 6 thước đo lên hai quán gần nhà để thấy khác biệt thực tế nằm ở kênh bán và chu kỳ tiền", "Bảng chấm điểm 6 điểm chung cho 2 đối thủ thực tế trên thị trường", ["doi_chieu_6_quy_luat", "thuc_hanh_phan_tich"], 2),
                        ("biz05_d08_misusing_float_pitfall", "Bẫy Chết Người Của Điểm Chung #3 (`Float`): Đem Tiền Khách Đặt Cọc Trả Trước Đi Chôn Vào Tài Sản Dài Hạn Khó Thanh Khoản", "Giải phẫu hàng loạt vụ vỡ trung tâm thể hình, học ngoại ngữ, bất động sản thu tiền trước rồi tiêu hết", "Quy tắc phong tỏa quỹ dự phòng tối thiểu cho nghĩa vụ đã thu tiền trước", ["bay_tieu_truoc_float", "luat_bao_ve_khach"], 2, "pitfalls_debug"),
                    ],
                    diff="beginner",
                ),
                _bunit(
                    "biz05_u02_last_six_invariants",
                    "Quy luật 7–12: Doanh thu lặp lại, Chi phí chuyển đổi, Niềm tin là tài sản rẻ nhất, Quy mô vs Chuyên sâu, Tập trung lợi nhuận & Thích nghi tiến hóa",
                    "Hoàn thiện bộ 12 lăng kính vĩnh cửu để đánh giá bất kỳ cơ hội kinh doanh nào trong 15 phút.",
                    [
                        ("biz05_d09_inv7_recurring_revenue", "Điểm Chung #7 — Doanh Thu Lặp Lại Luôn Chiến Thắng Doanh Thu Săn Bắn Một Lần Mỗi Sáng Thức Dậy Bắt Đầu Lại Từ Số 0", "So sánh áp lực chi phí bán hàng giữa mô hình giao nước uống định kỳ với bán máy lọc một lần", "Phương pháp chuyển đổi 1 giao dịch lẻ sang chu kỳ lặp lại 30–90 ngày", ["doanh_thu_lap_lai", "diem_chung_7"], 2),
                        ("biz05_d10_inv8_switching_cost_trust", "Điểm Chung #8 — Chi Phí Chuyển Đổi & Thói Quen Khách Hàng Tạo Hàng Rào Tự Nhiên Bền Hơn Giảm Giá", "Khi khách đã quen dữ liệu, lịch sử bảo dưỡng hoặc đội kỹ thuật của bạn, họ ngại đổi sang nơi rẻ hơn 10%", "Thiết kế 4 yếu tố tăng chi phí chuyển đổi tích cực mà khách hàng vẫn thích", ["chi_phi_chuyen_doi", "diem_chung_8"], 2),
                        ("biz05_d11_inv9_trust_compounds_cheapest", "Điểm Chung #9 — Uy Tín & Chữ Tín Là Tài Sản Giảm Chi Phí Bán Hàng Rẻ Nhất Sau 3 Năm Vận Hành", "Từ hối phiếu tin cậy Trung Cổ đến shop bán 5 năm gần như không cần chạy quảng cáo nhờ khách cũ giới thiệu", "Tính giá trị bằng tiền của tỷ lệ khiếu nại < 0.5% và giao đúng hẹn 99%", ["uy_tin_tich_luy", "diem_chung_9"], 2),
                        ("biz05_d12_inv10_aggregates_vs_bundles", "Điểm Chung #10 — Chu Kỳ 'Đóng Gói Gộp (`Bundling`) Và Tách Lẻ (`Unbundling`)' Lặp Đi Lặp Lại Trong Mọi Thời Kỳ", "Truyền hình cáp gộp kênh → Tách lẻ từng app → Giờ lại gộp gói combo ngân hàng/viễn thông/AI", "Tìm cơ hội tách lẻ một dịch vụ cồng kềnh đắt đỏ hoặc gộp 3 thứ rời thành 1 combo tiện lợi", ["bundling_unbundling", "diem_chung_10"], 2),
                        ("biz05_d13_inv11_power_law_winners", "Điểm Chung #11 — Quy Luật Phân Phối Lũy Thừa (`Power Law`): 20% Mặt Hàng Hoặc Khách Hàng Tạo Ra 80% Lãi Ròng Thực", "Trong mọi thời đại, lợi nhuận ròng không dàn đều mà tập trung cực mạnh vào vài sản phẩm/kênh chủ lực", "Phân tích bảng P&L theo từng nhóm SKU để cắt bỏ 50% hàng tồn không sinh lãi", ["quy_luat_80_20", "diem_chung_11"], 3),
                        ("biz05_d14_inv12_adapt_or_fossilize", "Điểm Chung #12 — Định Luật Thích Nghi Tiến Hóa: Kẻ Sống Sót Không Phải Kẻ To Nhất Mà Là Kẻ Thay Đổi Nhanh Khi Hạ Tầng Đổi", "Từ xưởng đóng tàu buồm thua tàu hơi nước đến tiệm băng đĩa thua streaming và nhân viên bảo thủ trước AI", "Lập danh sách 3 thói quen kinh doanh cũ cần bỏ trong 6 tháng tới nếu hạ tầng đã đổi", ["thich_nghi_tien_hoa", "diem_chung_12"], 3),
                        ("biz05_d15_twelve_invariants_scorecard", "Xây Thước Đo '12 Điểm Chung Bất Biến' Chấm Điểm Nhanh Bất Kỳ Mô Hình Kinh Doanh Nào Trong 15 Phút", "Tổng hợp cả 12 quy luật thành thang 120 điểm giúp ra quyết định sáng suốt hơn trước mọi lời rủ góp vốn", "Phiếu thẩm định 12 Quy Luật Vàng áp cho 2 mô hình đối chứng", ["thang_diem_12_quy_luat", "tham_dinh_mo_hinh"], 3),
                        ("biz05_d16_survivorship_bias_warning", "Bẫy 'Thiên Kiến Kẻ Sống Sót' (`Survivorship Bias`) Khi Học Theo Tỷ Phú: Nhìn 1 Người Thắng Quên 999 Người Cùng Cách Đã Phá Sản", "Phân biệt yếu tố kỷ luật nhân bản được với yếu tố may mắn thời thế không lặp lại được", "Checklist kiểm tra phản chứng thất bại trước khi sao chép công thức của một thần tượng", ["thien_kien_song_sot", "phan_bien_case_study"], 3, "pitfalls_debug"),
                        ("biz05_d17_commodity_trap_escape", "Làm Sao Thoát Lời Nguyền 'Hàng Hóa Phổ Thông Bị Đánh Đồng Giá Rẻ'? 5 Cách Nâng Tầng Giá Trị", "Chuyển từ bán cân ký nguyên liệu thô sang bán phân loại chuẩn, tiện ích chế biến sẵn hoặc dịch vụ kèm theo", "Bài tập nâng biên gộp một nông sản/sản phẩm thô từ 12% lên 38%", ["thoat_bay_gia_re", "nang_tang_gia_tri"], 3),
                        ("biz05_d18_network_vs_scale_speed", "Hiểu Đúng Độ Trễ Giữa Quy Mô Sản Lượng Với Hiệu Ứng Mạng Lưới Để Không Vội Vã Đốt Tiền Sai Thời Điểm", "Nhận biết điểm uốn khiến mỗi khách mới kéo thêm người dùng mới tự nhiên", "Phân tích đồ thị chi phí phục vụ trên 1 đơn vị theo quy mô từ 100 lên 10.000 khách", ["diem_uon_quy_mo", "hieu_ung_mang"], 3),
                        ("biz05_d19_cross_era_pattern_matching", "Thực Hành Đối Chiếu Xuyên Thời Đại: Ghép 3 Cơ Chế Cổ Điển Vào 3 Công Cụ Số 2026 Tạo Mô Hình Siêu Nhẹ", "Ví dụ: Gộp `Arbitrage` + `Weekend Drop` + `Sản phẩm số` cho ngành phụ tùng hoặc gia dụng", "Bản đồ ghép cơ chế xuyên thời đại cho 3 lĩnh vực thực hành", ["doi_chieu_xuyen_thoi_dai", "thiet_ke_mo_hinh"], 3),
                        ("biz05_d20_trust_bank_metrics", "Đo Lường Độ Tin Cậy Bằng Chỉ Số Cứng: Tỷ Lệ Tái Mua 90 Ngày, Tỷ Lệ Khiếu Nại & NPS Thật", "Đừng nói suông 'khách rất thích', hãy nhìn vào tỷ lệ người ta quay lại bỏ tiền lần thứ 2", "Bảng theo dõi 3 chỉ số đo niềm tin thật hàng tháng cho cửa hàng/công ty nhỏ", ["chi_so_tin_cay", "ty_le_tai_mua"], 3),
                        ("biz05_d21_local_moat_blueprint", "Xây Hàng Rào Bảo Vệ Quy Mô Nhỏ (`Micro-Moat`) Cho Tiệm Một Điểm Bán Không Cần Tới Hàng Tỷ Đồng", "Kết hợp vị trí thuận tiện ngách, công thức tinh chỉnh địa phương, quan hệ cộng đồng và tốc độ giao 30 phút", "Hồ sơ thiết kế Micro-Moat cho 1 doanh nghiệp quy mô vốn dưới 150 triệu", ["micro_moat", "bao_ve_ngach_nho"], 3),
                        ("biz05_d22_ch01_review", "Ôn Tập Nửa Đầu Khóa 5: Trọn Bộ 12 Quy Luật Bất Biến 3.000 Năm Của Mọi Cuộc Chơi Kinh Doanh", "Kiểm chứng khả năng dùng 12 thước đo vạch trần mô hình rỗng ruột chỉ nhìn thấy doanh thu ảo", "Bài kiểm tra tổng hợp 12 quy luật trên 3 bản kế hoạch kinh doanh mẫu", ["review", "12_quy_luat_bat_bien"], 3, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "biz05_ch02_trend_compass_2026_and_capstone",
            "Chương 2: La Bàn 5 Tín Hiệu Nhìn Nhận Đúng Xu Thế Thời Nay (2025–2035) & Capstone Bộ Lọc Xu Thế (Day 23–42)",
            "Chuyển từ chạy theo tin nóng mạng xã hội sang đọc tín hiệu cấu trúc dài hạn giúp bạn đứng sẵn trước dòng tiền mới.",
            [
                _bunit(
                    "biz05_u03_five_signals_to_spot_real_trends",
                    "5 Tín hiệu nhận diện xu thế cấu trúc dài hạn (Nhân khẩu học, Giảm giá 10x, Luật/Thuế, Chuỗi cung ứng, Nút thắt hạ tầng)",
                    "Biết phân biệt con sóng thật kéo dài 5–15 năm với cơn sốt ảo chỉ sống nổi 3–6 tháng.",
                    [
                        ("biz05_d23_signal1_demographics_vietnam", "Tín Hiệu #1 — Nhân Khẩu Học Không Biết Nói Dối: Già Hóa Dân Số, Gia Đình Nhỏ 1–2 Người & Thú Cưng Thay Con", "Suy ra nhu cầu thật cho suất ăn mini, nhà ở tiện ích nhỏ, chăm sóc người cao tuổi tại nhà, dịch vụ thú cưng 2025–2035", "Danh sách 8 sản phẩm/dịch vụ hưởng lợi trực tiếp từ biến đổi nhân khẩu học Việt Nam", ["tin_hieu_nhan_khau", "gia_hoa_dan_so"], 3),
                        ("biz05_d24_signal2_10x_cost_collapse", "Tín Hiệu #2 — Điểm Gãy Công Nghệ Làm Chi Phí Đầu Vào Giảm 10 Lần (AI, Pin Rẻ, Cảm Biến, Phần Mềm Không Code)", "Khi công cụ từng giá 500 triệu tụt xuống 5 triệu, thị trường SME và cá nhân bỗng mở toang", "Phân tích 4 dịch vụ cao cấp xưa chỉ đại gia mới mua nay có thể phổ cập giá bình dân", ["giam_gia_10x", "diem_gay_cong_nghe"], 3),
                        ("biz05_d25_signal3_policy_and_tax_shifts", "Tín Hiệu #3 — Đổi Luật, Chuẩn Thuế & Quy Định Môi Trường (VN 2025–2026): Đọc Nhu Cầu Tuân Thủ Bắt Buộc", "Mỗi quy định mới về hóa đơn điện tử, PCCC, truy xuất nguồn gốc hay ESG đều sinh ra một thị trường dịch vụ tuân thủ", "Bảng phân tích 4 cơ hội kinh doanh B2B hợp pháp từ thay đổi quy chuẩn 2025–2026", ["tin_hieu_chinh_sach", "dich_vu_tuan_thu_2026"], 3),
                        ("biz05_d26_signal4_supply_chain_shift", "Tín Hiệu #4 — Dịch Chuyển Chuỗi Cung Ứng Khu Vực & Xu Thế 'China+1 / Nearshoring' Tại Đông Nam Á", "Cơ hội cho công nghiệp phụ trợ, logistics nội vùng, phiên dịch kỹ thuật, kiểm định nhà máy và dịch vụ cho chuyên gia FDI", "Bản đồ vệ tinh các dịch vụ ăn theo khu công nghiệp bán dẫn – điện tử mới", ["dich_chuyen_chuoi_cung_ung", "cong_nghiep_phu_tro"], 3),
                        ("biz05_d27_signal5_infrastructure_bottlenecks", "Tín Hiệu #5 — Đi Theo Nút Thắt Hạ Tầng Khi Ngành Lớn Bùng Nổ (Trạm Sạc, Bảo Trì Xe Điện, Đóng Gói Xanh, Lọc Nước/Khí)", "Tìm phần thiếu hụt bắt buộc phải có nhưng các hãng lớn không kịp tự làm ở mọi tỉnh thành", "Phân tích bài toán vốn và điểm hòa vốn 1 dịch vụ bảo trì đi kèm hạ tầng xe/năng lượng mới", ["nut_that_ha_tang", "dich_vu_di_kem"], 3),
                        ("biz05_d28_fad_vs_structural_megatrend", "Phân Biệt 'Cơn Sốt Truyền Thông Ngắn Hạn (Fad)' Với 'Xu Thế Cấu Trúc 10 Năm (Megatrend)' Qua 5 Tiêu Chí Lọc", "Kiểm tra tỷ lệ tái mua tự nhiên, rào cản gia nhập và mức độ thay đổi thói quen cốt lõi", "Bảng đối chiếu Trà chanh giã tay / Bánh đồng xu (Fad) vs Giao đồ ăn / Tự động hóa SME (Megatrend)", ["fad_vs_megatrend", "bo_loc_xu_the"], 3),
                        ("biz05_d29_timing_entry_window_vn", "Học Cách Tính Độ Trễ Phổ Cập Vào Việt Nam: Nhìn Từ Thị Trường Đi Trước 2–5 Năm Để Chuẩn Bị Sẵn Nguồn & Kênh", "Quan sát tín hiệu thực dụng từ Trung Quốc, Hàn Quốc, Nhật, Mỹ nhưng lọc bỏ yếu tố không hợp thu nhập và văn hóa Việt", "Quy trình điều chỉnh mô hình ngoại nhập cho vừa túi tiền thị trường Việt Nam", ["do_tre_thi_truong", "noi_dia_hoa_xu_the"], 4),
                        ("biz05_d30_contrarian_truth_in_hype", "Khi Đám Đông Hô Hào Một Xu Thế Là Lúc Người Đếm Tiền Lại Bắt Đầu Tính Đường Thoát Hoặc Đổi Vai", "Hiểu nghịch lý: báo chí nói đầy trên TV nghĩa là giai đoạn siêu lợi nhuận của người mở tiệm đã qua", "Bảng kiểm lịch sử các làn sóng mở xưởng/mở quán ở VN khi báo chí đồng loạt ca ngợi", ["di_nguoc_dam_dong", "tranh_du_dinh"], 4),
                        ("biz05_d31_avoiding_shiny_trend_trap", "Bẫy 'Nhảy Cóc Theo Trend': Bỏ Dở Mô Hình Đang Sinh Lãi Ổn Định Để Đu Theo Xu Hướng Mới Mất Cả Vốn Lẫn Tập Trung", "Quy tắc ngân sách 85/15: 85% nguồn lực bảo vệ cỗ máy chính, tối đa 15% vốn thử nghiệm xu thế mới", "Bảng phân bổ vốn phòng thủ 85/15 cho chủ doanh nghiệp nhỏ", ["chong_nhay_trend", "phan_bo_85_15"], 3, "pitfalls_debug"),
                        ("biz05_d32_quarterly_trend_radar_ritual", "Xây Nghi Thức Đọc Xu Thế Mỗi Quý (3 Tiếng/Quý): Đọc Báo Cáo Thật, Phỏng Vấn 5 Khách B2B & Soi Dòng Vốn", "Tạo hệ thống cập nhật xu thế thực dụng không bị cuốn vào tin tức ngắn hàng ngày", "Mẫu Báo cáo Radar Xu Thế Hàng Quý 1 trang dành cho người làm kinh doanh", ["radar_xu_the_quy", "doc_bao_cao_that"], 3),
                    ],
                    diff="intermediate",
                ),
                _bunit(
                    "biz05_u04_trend_compass_capstone",
                    "La bàn kết hợp 12 quy luật với 5 tín hiệu & Capstone Thẩm Định 2 Xu Thế Hiện Nay",
                    "Khép lại Khóa 5 bằng việc chạy bộ lọc đầy đủ trên các xu hướng kinh doanh đang nổi 2025–2026+.",
                    [
                        ("biz05_d33_case_silver_economy_vn", "Áp Dụng La Bàn 12+5 Vào Ngành 'Kinh Tế Người Cao Tuổi' Tại Việt Nam 2025–2035: Nhu Cầu Thật vs Rào Cản Chi Trả", "Phân tích khoảng trống giữa nhu cầu chăm sóc lớn nhưng con cái/người già còn ngại chi phí cao", "Bảng P&L gói chăm sóc bán trú / hỗ trợ phục hồi nhẹ tại nhà khu dân cư", ["kinh_te_cao_tuoi", "case_xu_the_2026"], 4),
                        ("biz05_d34_case_sme_automation_2026", "Áp Dụng La Bàn 12+5 Vào Xu Thế Chuyển Đổi Số Tinh Gọn Cho Hộ Kinh Doanh Khi Áp Dụng Hóa Đơn Điện Tử 2025–2026", "Chỉ ra ngách kiếm tiền bền từ hỗ trợ quản lý tồn kho, đối soát COD và sổ sách thuế gọn nhẹ", "Mô hình gói dịch vụ + công cụ giá 300k–800k/tháng phục vụ 100 chủ tiệm địa phương", ["so_hoa_ho_kinh_doanh", "case_luat_moi_2026"], 4),
                        ("biz05_d35_k05_full_review", "Ôn Tập Tổng Hợp Khóa 5: Ghép Khớp 12 Điểm Chung Bất Biến Với 5 Tín Hiệu Đọc Vị Xu Thế Thời Nay", "Tự kiểm tra phản xạ phát hiện cơ hội thật và gạt bỏ cơn sốt ngắn hạn trong 15 phút", "Bản đồ La Bàn Đọc Vị Xu Thế 12+5 dạng bỏ túi", ["review", "tong_on_khoa_5"], 3, "review"),
                        ("biz05_d36_k05_cap1_12_invariants_pass", "Capstone Khóa 5 (1/7): Chọn 2 Xu Thế Đang Nổi Năm 2025–2026 Và Chấm Điểm Theo Đủ 12 Quy Luật Bất Biến", "Lượng hóa xem xu thế có tạo được doanh thu lặp lại, biên gộp khỏe và dòng tiền thu trước không", "Bảng chấm điểm 120 điểm cho 2 mô hình xu thế đang quan tâm", ["capstone", "cham_12_quy_luat_k05"], 4, "capstone"),
                        ("biz05_d37_k05_cap2_5_signals_check", "Capstone Khóa 5 (2/7): Kiểm Chứng 2 Xu Thế Trên Qua 5 Tín Hiệu Cấu Trúc (Nhân Khẩu – Giá Giảm 10x – Luật – Chuỗi – Hạ Tầng)", "Xác nhận xu thế được ít nhất 2 động lực dài hạn đẩy chứ không chỉ nhờ truyền thông mạng", "Phiếu kiểm tra 5 tín hiệu cấu trúc kèm bằng chứng số liệu thực địa", ["capstone", "kiem_5_tin_hieu_k05"], 4, "capstone"),
                        ("biz05_d38_k05_cap3_fad_vs_mega_verdict", "Capstone Khóa 5 (3/7): Kết Luận Rõ Xu Thế Nào Là Cơn Sốt Ngắn Hạn (Fad) Và Xu Thế Nào Là Sóng Dài 5 Năm", "Chỉ rõ điểm bão hòa dự kiến và rào cản giúp người bước vào không bị chôn vốn thiết bị", "Báo cáo phân loại Fad vs Megatrend và thời gian sống còn ước tính", ["capstone", "fad_megatrend_k05"], 4, "capstone"),
                        ("biz05_d39_k05_cap4_role_selection", "Capstone Khóa 5 (4/7): Chọn Vai Trò Khôn Ngoan Nhất Trong Xu Thế (Mở Tiệm Trực Tiếp, Làm Nguồn Sỉ Hay Bán Công Cụ Hỗ Trợ)", "Đánh giá tỷ lệ Lãi/Rủi Ro giữa 3 vai trò khi gia nhập cùng một xu hướng mới", "Bảng P&L so sánh 3 vị thế trong cùng 1 làn sóng kinh doanh", ["capstone", "chon_vai_tro_k05"], 4, "capstone"),
                        ("biz05_d40_k05_cap5_entry_pnl", "Capstone Khóa 5 (5/7): Dựng Phương Án Tham Gia Bằng Quỹ Thử 15% Vốn Với Kịch Bản Thu Hồi Vốn Trong 90 Ngày", "Khóa giới hạn thua lỗ tối đa theo nguyên tắc Bất Đối Xứng Rủi Ro (Quy luật #6)", "Bảng tính P&L gia nhập xu thế theo mô hình ngân sách 85/15", ["capstone", "pnl_85_15_k05"], 4, "capstone"),
                        ("biz05_d41_k05_cap6_local_adaptation", "Capstone Khóa 5 (6/7): Nội Địa Hóa Mô Hình Ngoại Nhập Cho Vừa Túi Tiền & Hạ Tầng Thanh Toán Địa Phương", "Cắt giảm những tính năng đắt đỏ không hợp thói quen tiêu dùng vùng miền mục tiêu", "Bảng điều chỉnh giá bán, quy cách và kênh phân phối địa phương", ["capstone", "noi_dia_hoa_k05"], 4, "capstone"),
                        ("biz05_d42_k05_cap7_signoff", "Capstone Khóa 5 (7/7): Trình Bày Hồ Sơ La Bàn Xu Thế 2026–2030 & Hoàn Tất Nền Tảng Sang Tư Duy Chiến Lược K06", "Chốt 1 cơ hội xu thế dài hạn đủ chuẩn đưa sang xây tầm nhìn 5–20 năm và thống trị ngách", "Hồ sơ tốt nghiệp Khóa 5 kèm lịch Radar theo dõi quý tiếp theo", ["capstone", "nghiem_thu_khoa_5"], 3, "capstone"),
                    ],
                    diff="advanced",
                ),
            ],
        ),
    ],
)

COURSES_PART1: list[dict[str, Any]] = [
    C01_SPEC,
    C02_SPEC,
    C03_SPEC,
    C04_SPEC,
    C05_SPEC,
]
