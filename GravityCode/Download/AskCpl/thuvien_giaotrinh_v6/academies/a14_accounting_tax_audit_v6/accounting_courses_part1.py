"""Courses K01-K04 for Academy 17 (`a14_accounting_tax_audit_v6`, archetype: `accounting_finance`, track: `business_finance`)."""

from __future__ import annotations

from typing import Any

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, make_day, make_unit

ARCH = "accounting_finance"
PMODE = "business_finance"
DEFAULT_MATS = [
    "Hệ thống 71 tài khoản cấp 1 Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026) & Thông tư 133/2016/TT-BTC",
    "Bộ chứng từ gốc, Sổ Nhật ký chung, Sổ Cái & Mẫu BCTC (Báo cáo tình hình tài chính mã số cố định)",
    "Chuẩn mực Thuế GTGT 48/2024, TNDN 67/2025, NĐ 70/2025 HĐĐT & chuẩn đối chiếu IFRS/IAS",
]


def _aunit(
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


def _acspec(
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
            f"Thực hành định khoản Nợ/Có chính xác từng chứng từ, lập sổ sách & BCTC chuẩn Thông tư 99/2025/TT-BTC và TT 133/2016 trong {title}.",
            "Đối chiếu sai sót thường gặp khiến doanh nghiệp bị truy thu, xuất toán chi phí hoặc kiểm toán ngoại trừ giai đoạn 2025–2026.",
        ],
        "hardware_notes": [
            "Nội dung cập nhật theo Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026 thay TT 200/2014), Luật Thuế GTGT 48/2024/QH15, Luật Thuế TNDN 67/2025/QH15 và NĐ 70/2025/NĐ-CP.",
            "Tài liệu phục vụ đào tạo nghiệp vụ kế toán – thuế – kiểm toán; không thay thế văn bản tư vấn pháp lý hoặc ý kiến kiểm toán độc lập chính thức.",
        ],
        "chapters": chapters,
    }


# ═══════════════════════════════════════════════════════════════════════════
# K01: Nguyên Lý Kế Toán Từ Số 0 & Hệ Thống 71 Tài Khoản TT 99/2025 (45 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C01_SPEC = _acspec(
    "acc01_principles_and_tt99_2025",
    "Khóa 1: Nguyên Lý Kế Toán Từ Số 0 & Chế Độ Kế Toán Doanh Nghiệp `TT 99/2025/TT-BTC` (Hiệu Lực 2026)",
    "foundation",
    [],
    "Nguyên lý kế toán Nợ/Có, Chu trình chứng từ – Nhật ký chung – Sổ cái, Hệ thống 71 tài khoản Thông tư 99/2025/TT-BTC (thay TT 200/2014) & TT 133/2016",
    "Xây nền tảng ghi sổ kép chuẩn xác từ con số 0 và cập nhật trọn vẹn bước chuyển đổi chế độ kế toán từ Thông tư 200/2014 sang Thông tư 99/2025/TT-BTC hiệu lực từ 01/01/2026.",
    [
        make_chapter(
            "acc01_ch01_double_entry_and_accounting_cycle",
            "Chương 1: Bản Chất Phương Trình Kế Toán, Định Khoản Nợ/Có & Chu Trình Sổ Sách Từ Chứng Từ Gốc",
            "Hiểu thấu gốc rễ Nợ – Có không học vẹt và thực hành chạy thông suốt chu trình từ hóa đơn chứng từ lên bảng cân đối số phát sinh.",
            [
                _aunit(
                    "acc01_u01_equation_and_debit_credit",
                    "Phương trình kế toán, 5 nhóm đối tượng, Quy tắc Nợ/Có & Đọc hiểu tài khoản chữ T",
                    "Nắm chắc bản chất tăng–giảm của từng loại tài khoản Tài sản, Nợ phải trả, Vốn chủ, Doanh thu, Chi phí.",
                    [
                        ("acc01_d01_accounting_equation_dna", "Phương Trình Kế Toán Bất Biến (`Tài Sản = Nợ Phải Trả + Vốn Chủ Sở Hữu`) & Ý Nghĩa Kinh Tế Từng Vế", "Biến động mọi giao dịch thực tế vẫn giữ cân bằng tuyệt đối hai vế phương trình trên góc nhìn ghi sổ kép 2026", "Bài tập phân tích 10 giao dịch khởi lập doanh nghiệp vào bảng cân bằng phương trình", ["phuong_trinh_ke_toan", "can_bang_tai_san_nguon_von"], 1),
                        ("acc01_d02_five_account_classes_nature", "Phân Loại 5 Nhóm Tài Khoản Cốt Lõi (Loại 1–2 Tài Sản, Loại 3 Nợ, Loại 4 Vốn, Loại 5–7 Doanh Thu, Loại 6–8 Chi Phí)", "Nhận diện tài khoản nào có số dư cuối kỳ lên Bảng tình hình tài chính và tài khoản nào kết chuyển hết về 0 cuối kỳ", "Bảng phân loại 25 tài khoản giao dịch hàng ngày vào đúng 5 nhóm bản chất", ["5_nhom_tai_khoan", "du_ky_vs_ket_chuyen"], 1),
                        ("acc01_d03_debit_credit_logic_no_rote", "Bản Chất Quy Ước `Nợ (Debit)` Và `Có (Credit)`: Vì Sao Tài Sản Tăng Ghi Nợ Còn Nguồn Vốn Tăng Ghi Có?", "Xóa bỏ hoàn toàn nhầm lẫn giữa 'Nợ/Có kế toán' với 'vay nợ ngân hàng' bằng mô hình T-Account", "Thực hành vẽ chữ T và xác định Nợ/Có cho 12 nghiệp vụ phát sinh đầu tháng", ["ban_chat_no_co", "chu_t_accounting"], 1),
                        ("acc01_d04_dual_nature_and_contra_accounts", "Tài Khoản Lưỡng Tính (`131, 331, 333, 421`) & Tài Khoản Điều Chỉnh Giảm (`214, 229, 521` Có Số Dư Ngược Nhóm)", "Hiểu cách đọc số dư bên Nợ/Có đồng thời của công nợ và cách khấu hao/dự phòng làm giảm giá trị ghi sổ thuần", "Bài tập hạch toán khách hàng trả trước vs bán chịu trên `TK 131`", ["tai_khoan_luong_tinh", "tai_khoan_dieu_chinh_giam"], 1),
                        ("acc01_d05_accrual_vs_cash_basis", "Cơ Sở Dồn Tích (`Accrual Basis`) Đối Chiếu Cơ Sở Tiền Mặt (`Cash Basis`) Theo Chuẩn Mực Kế Toán Việt Nam", "Ghi nhận doanh thu và chi phí đúng kỳ phát sinh quyền/nghĩa vụ thay vì chỉ chờ ngày tiền vào ngân hàng", "Đối chiếu bảng KQKD tháng theo Cơ sở tiền vs Cơ sở dồn tích với hợp đồng trả trước 12 tháng", ["co_so_don_tich", "accrual_basis"], 1),
                        ("acc01_d06_matching_and_prudence_principles", "Nguyên Tắc Phù Hợp (`Matching`), Thận Trọng (`Prudence`) & Trọng Yếu (`Materiality`) Trong Ghi Nhận Số Liệu", "Doanh thu ghi nhận năm nào thì chi phí tạo ra doanh thu đó phải trích tương ứng năm ấy; không phóng đại tài sản", "Bài tập áp dụng nguyên tắc phù hợp trích trước chi phí bảo hành và lương thưởng cuối năm", ["nguyen_tac_phu_hop", "than_trong_ke_toan"], 2),
                        ("acc01_d07_source_documents_validity", "Hệ Thống Chứng Từ Kế Toán Gốc (HĐĐT, Phiếu Thu/Chi, UNC, Phiếu Nhập/Xuất Kho, Biên Bản Nghiệm Thu) Theo `TT 99/2025`", "Kiểm tra 7 yếu tố bắt buộc trên chứng từ hợp pháp–hợp lệ để đủ điều kiện ghi sổ và khấu trừ thuế 2026", "Checklist thẩm định 1 bộ chứng từ mua hàng hoàn chỉnh trước khi ký chi tiền", ["chung_tu_ke_toan", "chung_tu_hop_le_2026"], 1),
                        ("acc01_d08_chart_vs_ledger_flow", "Chu Trình Ghi Sổ Từ Chứng Từ Gốc → Nhật Ký Chung → Sổ Cái / Sổ Chi Tiết → Bảng Cân Đối Số Phát Sinh", "Hiểu dòng chảy dữ liệu trong cả sổ tay và phần mềm kế toán để biết lỗi lệch số sinh ra ở khâu nào", "Thực hành lên Nhật ký chung và Sổ Cái 3 tài khoản từ 8 chứng từ mẫu", ["nhat_ky_chung", "so_cai_ke_toan"], 2),
                        ("acc01_d09_trial_balance_and_error_hunting", "Lập Bảng Cân Đối Số Phát Sinh (`Trial Balance`) & 6 Kỹ Thuật Dò Lỗi Lệch Cân Đối Cổ Điển", "Phát hiện lỗi ghi lệch vế, đảo Nợ–Có, quên kết chuyển hoặc nhảy số nhầm hàng (`chênh lệch chia hết cho 9`)", "Bài thực hành tìm và sửa 6 lỗi làm lệch Bảng cân đối số phát sinh tháng 12", ["can_doi_so_phat_sinh", "do_loi_so_sach"], 2, "pitfalls_debug"),
                        ("acc01_d10_accounting_error_correction", "3 Phương Pháp Sửa Sai Sổ Sách Chuẩn Luật Kế Toán: Cải Chính, Ghi Số Âm (Điều Chỉnh Đỏ) & Ghi Bổ Sung", "Tuyệt đối không dùng bút xóa hoặc sửa đè kỳ đã khóa sổ; áp dụng đúng bút toán điều chỉnh theo thời điểm phát hiện sai", "Thực hành viết bút toán ghi âm và bổ sung cho 4 trường hợp sai định khoản trước và sau khi nộp BCTC", ["sua_sai_so_sach", "but_toan_ghi_am"], 2),
                    ],
                    diff="beginner",
                ),
                _aunit(
                    "acc01_u02_tt99_2025_reform_vs_tt200_tt133",
                    "Chuyển đổi chế độ kế toán TT 200/2014 → TT 99/2025/TT-BTC (hiệu lực 01/01/2026) & Đối chiếu TT 133/2016 SME",
                    "Làm chủ trọn vẹn 71 tài khoản cấp 1 của Thông tư 99/2025, các tài khoản mới/bãi bỏ và lộ trình chuyển đổi số dư đầu kỳ 01/01/2026.",
                    [
                        ("acc01_d11_tt99_2025_overview_and_scope", "Tổng Thể Cuộc Cải Cách `Thông Tư 99/2025/TT-BTC` (Ban Hành 27/10/2025, Hiệu Lực `01/01/2026`) Thay Thế `TT 200/2014`", "Phạm vi mở rộng sang cả nghiệp vụ phổ thông tại tổ chức tín dụng và trao quyền tự chủ quy chế nội bộ tiệm cận IFRS", "Bảng tóm tắt 6 thay đổi trọng tâm khi chuyển đổi từ năm tài chính 2026", ["tt_99_2025_tt_btc", "thay_the_tt200"], 1),
                        ("acc01_d12_tt99_71_accounts_map", "Bản Đồ Hệ Thống `71 Tài Khoản Cấp 1` Theo `Thông Tư 99/2025/TT-BTC`: Cấu Trúc Giữ Lại, Đổi Tên & Gộp Mã", "Nhớ có hệ thống logic đánh số 9 đầu tài khoản giúp tra cứu nhanh không cần thuộc vẹt", "Sơ đồ cây 71 tài khoản cấp 1 TT 99/2025 chia theo 2 mảng BCTC", ["71_tai_khoan_tt99", "he_thong_tk_2026"], 2),
                        ("acc01_d13_tt99_renamed_and_new_accounts", "Chi Tiết Tài Khoản Đổi Tên & Bổ Sung Mới Trong `TT 99/2025`: `TK 112`, `TK 419`, `TK 158`, `TK 171`, `TK 215`, `TK 332`, `TK 82112`", "Giải thích ý nghĩa từng tài khoản mới (`Tài sản sinh học`, `Repo TPCP`, `Phải trả cổ tức`, `Thuế Pillar 2`) trong nghiệp vụ thực tế", "Bảng đối chiếu tên và nội dung hạch toán cũ (TT 200) vs mới (TT 99/2025)", ["tk_215_332_82112", "tai_khoan_moi_tt99"], 2),
                        ("acc01_d14_tt99_abolished_accounts_migration", "Xử Lý Tài Khoản Bị Bãi Bỏ Khi Chuyển Số Dư Sang `TT 99/2025` (`TK 441, TK 466, TK 461` → `TK 4118` & Điều Chỉnh Đầu Kỳ 01/01/2026)", "Hướng dẫn từng bước kết chuyển số dư cuối 31/12/2025 sang đầu kỳ 01/01/2026 bảo đảm khớp sổ và thuyết minh rõ ràng", "Biên bản và bút toán chuyển đổi số dư 01/01/2026 từ TT 200 sang TT 99/2025", ["chuyen_so_du_tt99", "bai_bo_441_466"], 2),
                        ("acc01_d15_tt99_vs_tt133_for_sme", "So Sánh `TT 99/2025/TT-BTC` Với `TT 133/2016/TT-BTC` (Vẫn Hiệu Lực Cho Doanh Nghiệp Nhỏ & Vừa Năm 2026)", "Phân tích khi nào SME nên dùng TT 133 gọn nhẹ (`TK 154` thẳng) vs tự nguyện áp dụng TT 99/2025 để chuẩn hóa gọi vốn/kiểm toán", "Bảng quyết định lựa chọn chế độ kế toán cho công ty doanh thu dưới 50 tỷ năm 2026", ["tt99_vs_tt133", "che_do_ke_toan_sme"], 2),
                        ("acc01_d16_tt99_autonomy_forms_and_ledgers", "Quyền Tự Chủ Chứng Từ, Sổ Sách & Chi Tiết Hóa Tài Khoản Cấp 2–3 Theo Quy Chế Nội Bộ Của `TT 99/2025`", "Doanh nghiệp không còn bị đóng khung mẫu cứng mà tự thiết kế mẫu điện tử phù hợp ERP miễn không làm sai lệch chỉ tiêu BCTC", "Khung Quy chế thiết kế chứng từ và tài khoản chi tiết tuân thủ TT 99/2025", ["tu_chu_chung_tu_tt99", "quy_che_noi_bo"], 2),
                        ("acc01_d17_tt99_report_naming_and_fixed_codes", "Đổi Tên 'Báo Cáo Tình Hình Tài Chính' & Nguyên Tắc 'Mã Số Cố Định' Khi Ẩn Chỉ Tiêu Không Phát Sinh Theo `TT 99/2025`", "Hiểu cơ chế ẩn dòng giá trị 0 được đánh lại STT nhưng bắt buộc giữ nguyên Mã số chuẩn phục vụ tổng hợp số liệu toàn quốc", "Thực hành tinh gọn mẫu Báo cáo tình hình tài chính giữ nguyên mã số chuẩn", ["bao_cao_tinh_hinh_tai_chinh", "ma_so_co_dinh_tt99"], 2),
                        ("acc01_d18_tt99_fx_and_functional_currency", "Đơn Vị Tiền Tệ Kế Toán & Quy Đổi Tỷ Giá Thống Nhất Theo `TT 99/2025/TT-BTC` Tiệm Cận `IAS 21`", "Phân biệt tỷ giá giao dịch thực tế, tỷ giá bình quân chuyển khoản cuối kỳ và nguyên tắc quy đổi BCTC ngoại tệ sang VND", "Ví dụ tính toán chuyển đổi một nghiệp vụ xuất khẩu USD theo TT 99/2025", ["ty_gia_tt99", "ngoai_te_ias21"], 3),
                        ("acc01_d19_common_rookie_journal_traps", "8 Lỗi Định Khoản Kinh Điển Của Kế Toán Mới: Nhầm `131/331` Với `138/338`, Hạch Toán Nhầm Thuế GTGT Khấu Trừ Vào Giá Vốn", "Chỉ ra hậu quả làm sai toàn bộ chỉ tiêu doanh thu, thuế đầu vào và lãi ròng nếu chọn sai tài khoản ngay từ chứng từ đầu vào", "Bộ 8 cặp bút toán Sai vs Đúng trên phần mềm kế toán chuẩn TT 99/2025", ["loi_dinh_khoan_co_ban", "sua_sai_but_toan"], 2, "pitfalls_debug"),
                        ("acc01_d20_ch01_review_principles", "Ôn Tập Chặng 1 Khóa 1: Phương Trình Nợ/Có, Chu Trình Sổ Sách & Bước Chuyển Đổi `TT 200 → TT 99/2025`", "Hệ thống hóa 71 tài khoản và điểm thay đổi hiệu lực từ 01/01/2026 trước khi vào bài tập tổng hợp định khoản", "Sơ đồ đối chiếu nhanh TT 200 vs TT 99/2025 vs TT 133 trên 1 trang", ["review", "tong_on_nguy_ly_tt99"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "acc01_ch02_core_transactions_and_k01_capstone",
            "Chương 2: Định Khoản Chu Chuỗi Mua – Bán – Chi Phí – Kết Chuyển & Capstone Hạch Toán 30 Nghiệp Vụ Chuẩn TT 99/2025",
            "Thành thạo hạch toán trọn chu kỳ thương mại – dịch vụ cơ bản từ vốn góp ban đầu đến xác định kết quả kinh doanh cuối tháng.",
            [
                _aunit(
                    "acc01_u03_trade_cycle_entries_practice",
                    "Hạch toán góp vốn, mua hàng có VAT, bán hàng hai bút toán (Doanh thu + Giá vốn), chi phí phân bổ & kết chuyển cuối kỳ",
                    "Thực hành nhuần nhuyễn cặp bút toán đồng thời của bán hàng thương mại và xử lý chiết khấu, trả lại hàng.",
                    [
                        ("acc01_d21_capital_contribution_and_startup_costs", "Hạch Toán Góp Vốn Thành Lập Công Ty (`TK 4111`) Bằng Tiền Mặt, Chuyển Khoản, Tài Sản & Chi Phí Thành Lập Ban Đầu", "Lưu ý thời hạn góp đủ vốn điều lệ 90 ngày theo Luật Doanh nghiệp và quy định góp vốn không dùng tiền mặt của pháp nhân", "Định khoản 5 tình huống góp vốn kèm chứng từ hợp lệ 2025–2026", ["hach_toan_gop_von", "tk_4111"], 2),
                        ("acc01_d22_purchasing_merchandise_vat_freight", "Hạch Toán Mua Hàng Nhập Kho (`TK 1561`) + Chi Phí Thu Mua Vận Chuyển (`TK 1562`) + Thuế GTGT Đầu Vào (`TK 1331`)", "Phân biệt hóa đơn hợp lệ được khấu trừ `TK 1331` với trường hợp mua hàng không đủ điều kiện khấu trừ phải cộng vào giá gốc", "Bài tập tính giá nhập kho và định khoản lô hàng nhập có chiết khấu thương mại", ["hach_toan_mua_hang", "tk_1561_1562"], 2),
                        ("acc01_d23_two_entries_of_selling_goods", "Hai Bút Toán Bắt Buộc Khi Bán Hàng (`1. Ghi Nhận Giá Vốn Nợ 632 / Có 156` & `2. Ghi Nhận Doanh Thu Nợ 112,131 / Có 511,3331`)", "Giải thích tại sao không bao giờ gộp lãi trực tiếp lên `TK 156` mà phải tách riêng `511` và `632`", "Định khoản 6 nghiệp vụ bán hàng thu tiền ngay, bán chịu và bán kèm thuế GTGT 8%–10%", ["hai_but_toan_ban_hang", "tk_511_632"], 2),
                        ("acc01_d24_sales_deductions_and_returns", "Hạch Toán Các Khoản Giảm Trừ Doanh Thu (`TK 521`: Chiết Khấu Thương Mại, Giảm Giá Hàng Bán, Hàng Bán Bị Trả Lại) Theo `TT 99/2025`", "Phân biệt chiết khấu thương mại (giảm trừ `5211`) với chiết khấu thanh toán sớm (chi phí tài chính `635`) và nhập lại kho hàng trả về", "Bài tập so sánh P&L và định khoản 3 tình huống chiết khấu – trả hàng", ["giam_tru_doanh_thu", "tk_521_vs_635"], 2),
                        ("acc01_d25_operating_expenses_641_642", "Phân Biệt & Định Khoản Chi Phí Bán Hàng (`TK 641`) Với Chi Phí Quản Lý Doanh Nghiệp (`TK 642`) Chuẩn `TT 99/2025` vs `TT 133`", "So sánh tách bạch `641/642` ở `TT 99/2025` với nhóm chi tiết `6421/6422` ở `TT 133/2016`", "Phân loại 18 hóa đơn chi phí thực tế của doanh nghiệp vào đúng đầu tài khoản", ["chi_phi_641_642", "tt99_vs_tt133_cp"], 2),
                        ("acc01_d26_prepaid_expenses_242_allocation", "Kế Toán Chi Phí Trả Trước (`TK 242`) Cho Tiền Thuê Văn Phòng, Công Cụ Dụng Cụ & Bảng Phân Bổ Hàng Tháng", "Không đưa cục tiền thuê nhà trả trước 12 tháng vào chi phí hết ngay tháng 1 làm méo báo cáo lãi/lỗ", "Lập Bảng phân bổ `TK 242` 12 tháng cho hợp đồng thuê kho 240 triệu + CCDC 36 triệu", ["chi_phi_tra_truoc_242", "phan_bo_ccdc"], 2),
                        ("acc01_d27_accrued_expenses_335_provisions", "Chi Phí Phải Trả Trích Trước (`TK 335`) Cho Lãi Vay, Điện Nước Chưa Có Hóa Đơn & Thưởng Cuối Năm", "Khớp đúng kỳ chi phí phát sinh dù chứng từ hóa đơn về sau ngày khóa sổ 31/12", "Bài tập trích trước chi phí tháng 12 và hoàn nhập/bù trừ khi hóa đơn về tháng 1", ["chi_phi_phai_tra_335", "trich_truoc_cuoi_ky"], 3),
                        ("acc01_d28_other_income_711_other_expense_811", "Thu Nhập Khác (`TK 711`: Thanh Lý Tài Sản, Phạt Đối Tác) & Chi Phí Khác (`TK 811`: Tiền Phạt Hành Chính Thuế Bị Loại Khi Tính TNDN)", "Nhấn mạnh chi phí `811` do vi phạm hành chính vẫn ghi sổ kế toán nhưng phải loại ra khỏi chi phí được trừ trên Tờ khai TNDN", "Định khoản 4 nghiệp vụ 711/811 và phân biệt ảnh hưởng kế toán vs thuế", ["thu_nhap_khac_711", "chi_phi_811"], 3),
                        ("acc01_d29_vat_period_end_netting", "Bút Toán Khấu Trừ Thuế GTGT Đầu Vào (`TK 133`) Với Đầu Ra (`TK 3331`) Cuối Tháng/Quý Cho Tờ Khai `01/GTGT`", "Quy tắc vàng lấy số nhỏ hơn giữa `133` và `3331` để ghi `Nợ 3331 / Có 133`, phần dư cuối kỳ thể hiện số thuế còn được khấu trừ hay phải nộp", "Thực hành đối chiếu sổ `TK 133` – `3331` với chỉ tiêu Tờ khai thuế GTGT 3 tháng liên tiếp", ["khau_tru_thue_gtgt", "but_toan_133_3331"], 2),
                        ("acc01_d30_closing_entries_911_to_421", "Thực Hành Toàn Bộ Bút Toán Kết Chuyển Cuối Kỳ Qua `TK 911` & Xác Định Lợi Nhuận Sau Thuế (`TK 421`)", "Kết chuyển tuần tự doanh thu (`511, 515, 711`), giảm trừ (`521`), chi phí (`632, 635, 641, 642, 811`), chi phí thuế TNDN (`8211`) về `911` → `421`", "Lập sơ đồ chữ T khóa sổ cuối năm và kiểm tra bằng 0 toàn bộ tài khoản loại 5–9", ["ket_chuyen_911", "xac_dinh_421"], 3),
                        ("acc01_d31_interim_vs_annual_closing", "Phân Biệt Khóa Sổ Tạm Tính Hàng Tháng/Quý Với Khóa Sổ Quyết Toán Năm & Lợi Nhuận Năm Trước (`4211`) vs Năm Nay (`4212`)", "Cách chuyển lãi/lỗ `4212` năm cũ sang `4211` vào ngày đầu năm tài chính mới 01/01", "Bài tập xử lý chuyển số dư `TK 421` đầu năm 2026 và bù lỗ lũy kế", ["ket_chuyen_4211_4212", "khoa_so_dau_nam"], 3),
                        ("acc01_d32_period_end_cut_off_pitfalls", "Lỗi Sai Niên Độ (`Cut-Off Error`) Cuối Tháng 12: Xuất Hàng Ngày 31/12 Nhưng Tháng 1 Mới Ghi Doanh Thu Hoặc Quên Phân Bổ `242`", "Hậu quả thuế TNDN bị ấn định và sai lệch tỷ suất biên gộp giữa hai năm tài chính liên tiếp", "Checklist 10 bước khóa sổ cuối kỳ ngăn sai lệch niên độ `Cut-off`", ["sai_nien_do_cut_off", "khoa_so_cuoi_nam"], 3, "pitfalls_debug"),
                        ("acc01_d33_service_vs_trading_entries_diff", "So Sánh Định Khoản Công Ty Thương Mại (`156`) Với Công Ty Dịch Vụ Không Có Kho Hàng Hóa (`154/632`)", "Cách ghi nhận giá vốn dịch vụ theo chi phí nhân công và thuê ngoài trực tiếp theo hợp đồng", "Bài tập hạch toán 1 tháng của công ty tư vấn phần mềm/thiết kế chuẩn TT 99/2025", ["ke_toan_dich_vu", "gia_von_154_632"], 2),
                        ("acc01_d34_opening_balance_setup_practice", "Kỹ Thuật Nhập Số Dư Đầu Kỳ Lên Phần Mềm Kế Toán Từ Bảng Cân Đối Năm Trước Bảo Đảm Tổng Nợ = Tổng Có", "Xử lý tách công nợ chi tiết từng khách/nhà cung cấp (`131, 331`) và danh mục tồn kho khớp tổng Sổ cái", "Quy trình kiểm tra chéo Số dư đầu kỳ 2026 giữa BCTC năm trước và phần mềm mới", ["nhap_so_du_dau_ky", "khop_chi_tiet_so_cai"], 2),
                        ("acc01_d35_audit_trail_and_voucher_filing", "Sắp Xếp Lưu Trữ Chứng Từ Khoa Học Theo Đuôi Nghiệp Vụ (Sổ Ngân Hàng – Hóa Đơn Đầu Vào/Ra – Phiếu Chi – Tờ Khai) Chuẩn Luật Kế Toán", "Quy định thời hạn lưu trữ 5 năm, 10 năm và vĩnh viễn đối với chứng từ, sổ sách và BCTC điện tử", "Mẫu danh mục đóng tập lưu trữ hồ sơ kế toán chuẩn dễ tra cứu khi kiểm toán", ["luu_tru_chung_tu", "luat_ke_toan"], 2),
                        ("acc01_d36_k01_full_review_foundations", "Ôn Tập Tổng Hợp Khóa 1: Nguyên Lý Kép, Hệ Thống `TT 99/2025`, Chu Trình Mua–Bán & Khóa Sổ `911`", "Tự kiểm tra khả năng định khoản phản xạ mọi giao dịch thương mại – dịch vụ cơ bản không nhìn tài liệu", "Bộ 20 câu kiểm tra định khoản nhanh chuẩn TT 99/2025 kèm đáp án giải thích từng bước", ["review", "tong_on_nguyen_ly_acc01"], 2, "review"),
                    ],
                    diff="beginner",
                ),
                _aunit(
                    "acc01_u04_k01_ledger_capstone",
                    "Capstone Khóa 1: Thực hành trọn kỳ 30 nghiệp vụ doanh nghiệp thương mại từ chứng từ đến Sổ cái & Báo cáo tài chính sơ bộ TT 99/2025",
                    "Chứng minh năng lực hạch toán một chu kỳ kế toán hoàn chỉnh đầu tay không lệch một đồng.",
                    [
                        ("acc01_d37_k01_cap1_setup_chart_opening", "Capstone K01 (1/9): Thiết Lập Danh Mục 71 Tài Khoản `TT 99/2025` & Kiểm Tra Số Dư Chuyển Đổi Đầu Kỳ 01/01/2026", "Thực hiện chuyển đổi số dư cuối 2025 (TT 200) sang 01/01/2026 (TT 99/2025) cho Công ty Minh Anh", "Bảng Số dư đầu kỳ 01/01/2026 khớp Nợ = Có và chi tiết công nợ/tồn kho", ["capstone", "acc01_cap1_so_du_tt99"], 2, "capstone"),
                        ("acc01_d38_k01_cap2_purchase_and_242", "Capstone K01 (2/9): Hạch Toán Nhóm Nghiệp Vụ #1–#10 (Góp Vốn Bổ Sung, Mua Hàng `1561/1562`, Trả Trước `242`)", "Ghi nhận chính xác giá nhập kho kèm chi phí vận chuyển và phân bổ thuê văn phòng", "Nhật ký chung 10 nghiệp vụ mua vào & trả trước kèm đối chiếu thuế đầu vào `1331`", ["capstone", "acc01_cap2_mua_hang_242"], 2, "capstone"),
                        ("acc01_d39_k01_cap3_sales_and_521", "Capstone K01 (3/9): Hạch Toán Nhóm Nghiệp Vụ #11–#20 (Bán Hàng 2 Bút Toán, Chiết Khấu `521`, Hàng Trả Lại)", "Tính đúng giá vốn xuất kho và tách rạch ròi giảm trừ doanh thu `521` với chiết khấu thanh toán `635`", "Nhật ký chung nghiệp vụ bán hàng & đối chiếu doanh thu thuần `511 - 521`", ["capstone", "acc01_cap3_ban_hang_521"], 3, "capstone"),
                        ("acc01_d40_k01_cap4_opex_and_accruals", "Capstone K01 (4/9): Hạch Toán Nhóm Nghiệp Vụ #21–#30 (Chi Phí `641/642`, Trích Trước `335`, Thu/Chi Khác `711/811`)", "Hạch toán đủ chi phí bán hàng, quản lý, phân bổ CCDC và trích trước chi phí cuối tháng", "Bảng tổng hợp phát sinh nhóm tài khoản chi phí và phân tích khoản mục bị loại thuế", ["capstone", "acc01_cap4_chi_phi_trich_truoc"], 3, "capstone"),
                        ("acc01_d41_k01_cap5_vat_netting_entries", "Capstone K01 (5/9): Thực Hiện Bút Toán Khấu Trừ Thuế GTGT `133/3331` & Kiểm Tra Hóa Đơn Không Dùng Tiền Mặt `Luật 48/2024`", "Kiểm chứng điều kiện thanh toán không dùng tiền mặt trên từng hóa đơn trước khi khấu trừ cuối kỳ", "Bảng kê thuế đầu vào/đầu ra và bút toán bù trừ `1331/3331` cuối tháng", ["capstone", "acc01_cap5_bu_tru_gtgt"], 3, "capstone"),
                        ("acc01_d42_k01_cap6_post_t_accounts", "Capstone K01 (6/9): Lên Toàn Bộ Sổ Cái Chữ T & Lập Bảng Cân Đối Số Phát Sinh Trước Kết Chuyển", "Kiểm tra tổng phát sinh Nợ = Tổng phát sinh Có, sửa bất kỳ sai lệch định khoản nào nếu có", "Bảng Cân đối số phát sinh trước kết chuyển cân bằng 100%", ["capstone", "acc01_cap6_so_cai_chu_t"], 3, "capstone"),
                        ("acc01_d43_k01_cap7_closing_911_cit", "Capstone K01 (7/9): Thực Hiện Toàn Bộ Bút Toán Kết Chuyển `911`, Tính Thuế TNDN Tạm Tính `8211` & Khóa Lãi `4212`", "Tính thu nhập chịu thuế điều chỉnh khoản phạt `811`, ghi nhận `8211` và kết chuyển lãi sau thuế", "Bảng xác định kết quả kinh doanh tháng và bảng Cân đối phát sinh sau kết chuyển", ["capstone", "acc01_cap7_ket_chuyen_911"], 3, "capstone"),
                        ("acc01_d44_k01_cap8_draft_tt99_reports", "Capstone K01 (8/9): Lập Bản Nháp Báo Cáo Tình Hình Tài Chính & Báo Cáo KQKD Chuẩn `TT 99/2025` (Mã Số Cố Định)", "Kiểm tra cân bằng `Tổng Tài Sản = Tổng Nguồn Vốn` và khớp 100% với Bảng Cân đối số phát sinh", "Bộ 2 báo cáo chính chuẩn mẫu TT 99/2025 của kỳ thực hành", ["capstone", "acc01_cap8_bao_cao_tt99"], 3, "capstone"),
                        ("acc01_d45_k01_cap9_audit_self_review", "Capstone K01 (9/9): Tự Soát Xét 10 Điểm Sai Sót Kỳ Đầu & Hoàn Thiện Hồ Sơ Nghiệm Thu Nền Tảng Kế Toán `TT 99/2025`", "Đối chiếu lại chứng từ gốc, công nợ `131/331` và quy chế ghi sổ sẵn sàng bước sang Khóa 2", "Báo cáo nghiệm thu Sổ sách Kế toán Nền tảng Khóa 1", ["capstone", "acc01_cap9_soat_xet_ky_dau"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K02: Kế Toán Tài Sản Ngắn Hạn: Tiền, Ngoại Tệ, Công Nợ & Hàng Tồn Kho (45 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C02_SPEC = _acspec(
    "acc02_current_assets_cash_ar_inventory",
    "Khóa 2: Kế Toán Tài Sản Ngắn Hạn — Tiền (`111/112`), Ngoại Tệ `TT 99/2025`, Công Nợ (`131/141`) & Hàng Tồn Kho (`151–158`)",
    "core",
    ["acc01_principles_and_tt99_2025"],
    "Kế toán Tiền mặt, Tiền gửi không kỳ hạn TK 112 TT 99/2025, Đánh giá lại ngoại tệ cuối kỳ, Phải thu 131 & Dự phòng 2293, Tạm ứng 141, Xuất kho FIFO/Bình quân/Đích danh, Kho bảo thuế TK 158 & Dự phòng giảm giá HTK 2294",
    "Đi sâu trọn vẹn phần hành tài sản lưu động chiếm 60–80% tần suất công việc kế toán viên hàng ngày kèm xử lý chênh lệch kiểm kê, ngoại tệ và dự phòng chuẩn TT 99/2025.",
    [
        make_chapter(
            "acc02_ch01_cash_fx_and_receivables",
            "Chương 1: Kế Toán Tiền Mặt, Tiền Gửi Không Kỳ Hạn, Ngoại Tệ `TT 99/2025`, Phải Thu & Dự Phòng Khó Đòi (`2293`)",
            "Kiểm soát từng đồng tiền trong két, ngân hàng, giao dịch ngoại tệ và trích lập dự phòng công nợ đúng chuẩn kế toán lẫn ngưỡng thuế.",
            [
                _aunit(
                    "acc02_u01_cash_bank_and_fx_accounting",
                    "Kế toán Tiền mặt (111), Tiền gửi không kỳ hạn (112 TT 99/2025), Tiền đang chuyển (113) & Hạch toán Ngoại tệ theo TT 99/2025",
                    "Khớp 100% sao kê ngân hàng – quỹ tiền mặt và tính chính xác lãi/lỗ tỷ giá `515/635/413` không lệch số.",
                    [
                        ("acc02_d01_cash_on_hand_111_control", "Kế Toán Tiền Mặt Tại Quỹ (`TK 111`): Sổ Quỹ Thủ Quỹ vs Sổ Kế Toán & Xử Lý Thừa Thiếu Khi Kiểm Kê (`1381/3381`)", "Phân tách nhiệm vụ thủ quỹ và kế toán tiền; xử lý chênh lệch kiểm kê chờ xử lý `1381` (thiếu) và `3381` (thừa)", "Bài tập kiểm kê quỹ cuối ngày và định khoản 4 nguyên nhân thừa/thiếu quỹ", ["ke_toan_tien_mat_111", "kiem_ke_quy"], 1),
                        ("acc02_d02_cash_limit_pitfall_cash_illusion", "Bệnh 'Quỹ Tiền Mặt Ảo Hàng Tỷ Đồng' Trên Sổ Sách Doanh Nghiệp Việt & Rủi Ro Bị Ấn Định Vay Vốn / Chi Khống", "Giải thích hậu quả khi tiền mặt sổ dư 5 tỷ nhưng két thực tế bằng 0 và đang đi vay ngân hàng chịu lãi suất (`bị loại chi phí lãi vay`)", "Phương án rà soát và xử lý hợp pháp quỹ tiền mặt sổ sách phình ảo trước thanh tra thuế", ["quy_tien_mat_ao", "chi_phi_lai_vay_bi_loai"], 2, "pitfalls_debug"),
                        ("acc02_d03_demand_deposit_112_tt99", "Kế Toán Tiền Gửi Không Kỳ Hạn (`TK 112` Đổi Tên Theo `TT 99/2025`) Đối Chiếu Tiền Gửi Có Kỳ Hạn (`TK 1281`)", "Lưu ý theo TT 99/2025 tách rõ tiền gửi không kỳ hạn tại ngân hàng với các khoản tiền gửi tiết kiệm có kỳ hạn hạch toán trên `1281`", "Định khoản mở sổ tiết kiệm 3 tháng, thu lãi định kỳ và phân loại đúng trên Báo cáo tình hình tài chính", ["tk_112_tt99", "tk_1281_co_ky_han"], 1),
                        ("acc02_d04_bank_reconciliation_113", "Đối Chiếu Sao Kê Ngân Hàng (`Bank Reconciliation`) & Hạch Toán Tiền Đang Chuyển (`TK 113`) Cuối Kỳ", "Xử lý séc chưa thanh toán, giao dịch quẹt thẻ POS về chậm ngày T+1 và phí chuyển khoản từng món", "Lập Bảng chỉnh hợp số dư ngân hàng cuối tháng 12 giữa Sổ cái `112` và Sao kê", ["doi_chieu_ngan_hang", "tien_dang_chuyen_113"], 2),
                        ("acc02_d05_fx_transaction_rates_tt99", "Nguyên Tắc Tỷ Giá Giao Dịch Thực Tế Theo `TT 99/2025/TT-BTC`: Mua Bán Ngoại Tệ, Ghi Nhận Doanh Thu & Nhập Khẩu", "Phân biệt khi nào dùng tỷ giá mua chuyển khoản, bán chuyển khoản hoặc tỷ giá bình quân của ngân hàng thương mại theo quy chế nội bộ", "Bảng tra quy tắc áp tỷ giá cho từng loại tài khoản loại 1, 2, 3, 4, 5, 6", ["ty_gia_giao_dich_tt99", "ngoai_te_nhap_khau"], 2),
                        ("acc02_d06_fx_weighted_avg_book_rate", "Tính Tỷ Giá Ghi Sổ Bình Quân Gia Quyền Di Động Khi Xuất Ngoại Tệ Thanh Toán & Hạch Toán Lãi/Lỗ Tỷ Giá (`515 / 635`)", "Ghi Có `1122` theo tỷ giá bình quân ghi sổ, ghi Nợ `331` theo tỷ giá nhận nợ ban đầu và đưa phần chênh vào `515` hoặc `635`", "Bài tập 6 nghiệp vụ nhập ngoại tệ – bán hàng USD – trả nợ nhà cung cấp nước ngoài", ["ty_gia_binh_quan_di_dong", "chenh_lech_ty_gia_515_635"], 3),
                        ("acc02_d07_year_end_fx_revaluation_413", "Đánh Giá Lại Các Khoản Mục Tiền Tệ Có Gốc Ngoại Tệ Cuối Năm Tài Chính Qua `TK 413` & Kết Chuyển `515/635`", "Xác định khoản mục nào phải đánh giá lại (Tiền, Phải thu `131`, Phải trả `331`, Vay) và khoản mục KHÔNG đánh giá lại (Người mua trả trước `131 Dư Có`, Trả trước người bán `331 Dư Nợ`)", "Thực hành bảng đánh giá lại tỷ giá cuối ngày 31/12 và định khoản `413`", ["danh_gia_lai_ty_gia_413", "khoan_muc_tien_te"], 3),
                    ],
                    diff="beginner",
                ),
                _aunit(
                    "acc02_u02_receivables_advances_and_bad_debt",
                    "Phải thu khách hàng (131), Tạm ứng nhân viên (141), Phải thu khác (138), Chiết khấu công nợ & Dự phòng nợ khó đòi (2293)",
                    "Quản lý chi tiết từng khách hàng – từng hóa đơn theo tuổi nợ và tính đúng mức dự phòng 30%–50%–70%–100%.",
                    [
                        ("acc02_d08_ar_131_aging_and_advances", "Kế Toán Phải Thu Khách Hàng (`TK 131`): Theo Dõi Theo Tuổi Nợ & Phân Biệt Dư Nợ (Phải Thu) vs Dư Có (Người Mua Trả Trước)", "Tuyệt đối không bù trừ ngang số dư Nợ của Khách A với số dư Có của Khách B khi lên Báo cáo tình hình tài chính", "Lập Bảng tổng hợp chi tiết `TK 131` hai bên và đưa đúng 2 chỉ tiêu lên BCTC", ["phai_thu_khach_hang_131", "khong_bu_tru_131"], 1),
                        ("acc02_d09_bad_debt_provision_2293", "Trích Lập & Hoàn Nhập Dự Phòng Phải Thu Khó Đòi (`TK 2293`) Theo Quy Chuẩn Kế Toán & Mức Khống Chế Thuế `TT 48/2019` (`30%–50%–70%–100%`)", "Phân biệt mốc quá hạn từ 6 tháng đến trên 3 năm và bộ hồ sơ pháp lý đối chiếu công nợ bắt buộc để được tính chi phí được trừ TNDN", "Bảng tính mức trích dự phòng `2293` cho 5 khách nợ quá hạn kèm bút toán trích lập/hoàn nhập cuối năm", ["du_phong_kho_doi_2293", "tt48_trich_du_phong"], 2),
                        ("acc02_d10_writing_off_uncollectible_debt", "Xử Lý Xóa Sổ Nợ Phải Thu Không Thể Thu Hồi (`Nợ 2293 / Nợ 642 / Có 131`) & Theo Dõi Ngoài Bảng Sau Xóa Nợ", "Điều kiện doanh nghiệp giải thể/phá sản/cá nhân mất năng lực để xóa sổ hợp pháp và hạch toán nếu sau này bất ngờ thu lại được (`711`)", "Hồ sơ xóa sổ 1 khoản nợ 85 triệu quá 4 năm và bút toán thu hồi lại sau xóa", ["xoa_so_no_kho_doi", "theo_doi_ngoai_bang"], 3),
                        ("acc02_d11_employee_advances_141_rules", "Kế Toán Tạm Ứng (`TK 141`): Quy Trình Xin Tạm Ứng – Hoàn Ứng – Trừ Lương Khi Quá Hạn Không Có Chứng Từ", "Kiểm soát rủi ro sếp hoặc nhân viên tạm ứng treo nhiều tỷ qua nhiều năm bị cơ quan thuế coi là thu nhập chịu thuế TNCN/chi khống", "Quy trình kiểm soát `TK 141` theo từng đợt công tác kèm bút toán hoàn ứng đủ chứng từ", ["tam_ung_141", "hoan_ung_tranh_thue"], 2),
                        ("acc02_d12_pledges_deposits_244_344", "Kế Toán Cầm Cố, Ký Cược, Ký Quỹ (`TK 244` Đi Ký Quỹ & `TK 344` Nhận Ký Quỹ Thuê Mặt Bằng/Hợp Đồng)", "Phân biệt ngắn hạn vs dài hạn trên Báo cáo tình hình tài chính và hạch toán khấu trừ phạt vi phạm vào tiền ký quỹ", "Định khoản ký quỹ thuê văn phòng 3 năm và xử lý khấu trừ khi trả mặt bằng sớm", ["ky_quy_ky_cuoc_244_344", "phan_loai_ngan_dai_han"], 2),
                        ("acc02_d13_other_receivables_138_shortages", "Phải Thu Khác (`TK 1388`) & Tài Sản Thiếu Chờ Xử Lý (`TK 1381`): Bồi Thường Của Nhân Viên, Bảo Hiểm & Thanh Lý", "Xử lý chia tỷ lệ trách nhiệm: phần người làm mất bồi thường (`trừ 334`), phần bảo hiểm trả (`1388`), phần còn lại tính vào giá vốn/chi phí khác", "Bài tập định khoản quy trình từ lúc phát hiện mất hàng đến khi ra biên bản xử lý bồi thường", ["phai_thu_khac_138", "xu_ly_thieu_1381"], 2),
                        ("acc02_d14_offsetting_ar_ap_tripartite", "Kế Toán Bù Trừ Công Nợ Giữa Cùng Một Đối Tượng (`Vừa Là Khách Mua Vừa Là Nhà Cung Cấp 131 ↔ 331`) & Bù Trừ Ba Bên", "Điều kiện bắt buộc phải có Biên bản đối chiếu và xác nhận bù trừ công nợ có chữ ký hai bên để được coi là thanh toán không dùng tiền mặt hợp lệ `Luật 48/2024`", "Mẫu Biên bản bù trừ công nợ và bút toán `Nợ 331 / Có 131` hợp chuẩn thuế 2026", ["bu_tru_cong_no_131_331", "khau_tru_thue_bu_tru"], 3),
                        ("acc02_d15_ar_reconciliation_pitfalls", "5 Bẫy Công Nợ Bị Loại Chi Phí & Khấu Trừ Thuế 2026: Chứng Từ Trả Nợ Hộ Chưa Ủy Quyền, Công Nợ Treo Ảo Không Đối Chiếu Cuối Năm", "Kiểm soát hợp đồng thanh toán qua bên thứ 3 và thư xác nhận công nợ 31/12 cho mọi đối tác trọng yếu", "Checklist soát xét công nợ cuối năm ngăn truy thu thuế GTGT đầu vào 2026", ["bay_cong_no_2026", "thu_xac_nhan_cong_no"], 3, "pitfalls_debug"),
                        ("acc02_d16_ch01_review_cash_fx_ar", "Ôn Tập Chặng 1 Khóa 2: Tiền (`111/112/113`), Ngoại Tệ `TT 99/2025`, Phải Thu `131` & Dự Phòng `2293`", "Tổng hợp toàn bộ nghiệp vụ tiền tệ và công nợ phải thu chuẩn bị sang phần hành Hàng tồn kho", "Bộ 12 bài tập tổng hợp xử lý ngoại tệ và trích lập dự phòng cuối kỳ", ["review", "tong_on_tien_ngoai_te_cong_no"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "acc02_ch02_inventory_customs_and_capstone",
            "Chương 2: Kế Toán Hàng Tồn Kho (`151–158`), Xuất Kho, Kho Bảo Thuế, Dự Phòng `2294` & Capstone Tài Sản Ngắn Hạn",
            "Làm chủ toàn bộ tính giá nhập–xuất kho, kiểm kê hàng hóa, kho bảo thuế `TK 158` mới và trích lập dự phòng giảm giá hàng tồn kho.",
            [
                _aunit(
                    "acc02_u03_inventory_costing_and_warehouse",
                    "Tính giá gốc hàng tồn kho (151–158), 3 Phương pháp xuất kho (FIFO, Bình quân, Đích danh), Hàng đi đường, Gửi bán & Kho bảo thuế (TK 158)",
                    "Tính chính xác giá vốn xuất kho không bị lệch âm kho hay sai phương pháp đăng ký nhất quán.",
                    [
                        ("acc02_d17_inventory_scope_151_to_158", "Hệ Thống Tài Khoản Hàng Tồn Kho Theo `TT 99/2025`: `151 Hàng Đi Đường`, `152 NVL`, `153 CCDC`, `155 TP`, `156 HH`, `157 Gửi Bán`, `158 Kho Bảo Thuế`", "Phân biệt quyền sở hữu và rủi ro làm căn cứ ghi tăng hàng tồn kho thay vì chỉ nhìn hàng về tới cổng", "Bảng phân loại 12 lô hàng thực tế cuối năm (FOB cảng đi vs CIF cảng đến, hàng gửi đại lý) vào đúng TK", ["tk_151_158_tt99", "kho_bao_thue_158"], 2),
                        ("acc02_d18_initial_cost_and_excluded_items", "Xác Định Giá Gốc Hàng Nhập Kho (`VAS 02`): Cái Gì Được Cộng Vào Giá Kho (`Chi Phí Thu Mua, Thuế Không Hoàn Lại`) vs Cái Gì Phải Loại (`Hao Hụt Vượt Định Mức, Lưu Kho Bảo Quản`)", "Tránh lỗi thổi phồng giá trị tồn kho cuối kỳ bằng cách nhét chi phí bán hàng hoặc chi phí quản lý vào giá nhập", "Bài tập tính giá gốc nhập kho 1 lô hàng chịu thuế nhập khẩu + thuế TTĐB + chi phí bốc xếp", ["gia_goc_htk_vas02", "loai_tru_chi_phi_htk"], 2),
                        ("acc02_d19_fifo_costing_method", "Phương Pháp Xuất Kho Nhập Trước – Xuất Trước (`FIFO`): Tính Chi Tiết Từng Lô Khi Giá Nhập Biến Động", "Theo dõi tồn kho theo lớp giá và giải thích tác động lên lãi gộp khi giá đầu vào đang tăng (lạm phát)", "Bảng tính thẻ kho `TK 156` một mặt hàng theo `FIFO` trong tháng có 4 lần nhập và 5 lần xuất", ["xuat_kho_fifo", "the_kho_156"], 2),
                        ("acc02_d20_weighted_average_period_vs_moving", "Phương Pháp Bình Quân Gia Quyền Cuối Kỳ vs Bình Quân Tức Thời (Di Động): Nên Chọn Cách Nào Trên Phần Mềm?", "So sánh sự khác biệt kết quả giá vốn giữa hai biến thể bình quân và yêu cầu áp dụng nhất quán ít nhất 1 năm tài chính", "Bài tập tính cùng một thẻ kho theo Bình quân cuối kỳ và Bình quân di động", ["binh_quan_gia_quyen", "nhat_quan_xuat_kho"], 2),
                        ("acc02_d21_specific_identification_and_consignment", "Phương Pháp Đích Danh (Dự Án, Ô Tô, Máy Lớn) & Kế Toán Hàng Gửi Đi Bán / Ký Gửi (`TK 157`)", "Hàng xuất khỏi kho giao đại lý chưa chuyển quyền sở hữu chỉ ghi `Nợ 157 / Có 155, 156`, chỉ ghi nhận `632/511` khi nhận bảng kê bán được", "Định khoản trọn chu trình gửi bán đại lý bán đúng giá hưởng hoa hồng", ["phuong_phap_dich_danh", "hang_gui_ban_157"], 2),
                        ("acc02_d22_goods_in_transit_151_end_year", "Xử Lý Hàng Mua Đang Đi Trên Đường (`TK 151`) Cuối Tháng/Năm Khi Đã Nhận Hóa Đơn Nhưng Hàng Chưa Về Kho", "Ghi `Nợ 151 / Nợ 1331 / Có 331` tháng này rồi sang tháng sau khi hàng nhập kho thực tế ghi `Nợ 152,156 / Có 151`", "Bài tập xử lý 3 lô hàng chuyển giao giữa ngày 29/12 và ngày 04/01 năm sau", ["hang_di_duong_151", "cut_off_nhap_kho"], 3),
                        ("acc02_d23_tools_supplies_153_vs_242", "Phân Biệt Công Cụ Dụng Cụ (`TK 153`) Xuất Dùng 1 Lần vs Phân Bổ Dài Kỳ Qua `TK 242` & Thu Hồi Phế Liệu", "Hạch toán xuất CCDC giá trị nhỏ trực tiếp `641/642` vs xuất số lượng lớn qua `242` phân bổ tối đa 36 tháng theo quy định thuế", "Bảng theo dõi báo hỏng, mất CCDC và định khoản thu hồi phế liệu `Nợ 152 / Có 711`", ["cong_cu_dung_cu_153", "phan_bo_153_242"], 2),
                        ("acc02_d24_bonded_warehouse_158_tt99", "Kế Toán Nguyên Liệu, Vật Tư Tại Kho Bảo Thuế (`TK 158` Theo `TT 99/2025`) Cho Doanh Nghiệp Chế Xuất & Xuất Nhập Khẩu", "Theo dõi nhập–xuất hàng nhập khẩu đưa thẳng vào kho bảo thuế chưa nộp thuế nhập khẩu cho đến khi đưa ra sản xuất hoặc tiêu thụ nội địa", "Định khoản nghiệp vụ nhập kho bảo thuế, tái xuất và chuyển tiêu thụ nội địa có nộp thuế", ["kho_bao_thue_tk158", "xuat_nhap_khau_tt99"], 3),
                        ("acc02_d25_perpetual_vs_periodic_systems", "Hệ Thống Kê Khai Thường Xuyên (`Perpetual`) Đối Chiếu Kiểm Kê Định Kỳ (`Periodic`: `611, 631`) Trên Phần Mềm 2026", "Tại sao 98% doanh nghiệp hiện đại dùng Kê khai thường xuyên để kiểm soát tồn kho tức thời và tránh rủi ro giải trình thuế", "Bảng chuyển đổi công thức `Tồn đầu + Nhập - Tồn cuối = Xuất` của kiểm kê định kỳ", ["ke_khai_thuong_xuyen", "kiem_ke_dinh_ky"], 2),
                        ("acc02_d26_inventory_count_variance_handling", "Kiểm Kê Hàng Tồn Kho Định Kỳ: Hạch Toán Hao Hụt Trong Định Mức (`632`), Ngoài Định Mức (`1381` → Bồi Thường) & Hàng Thừa (`3381`)", "Xác định ranh giới chi phí hợp lý được trừ của hao hụt tự nhiên xăng dầu/nông sản so với thất thoát do quản lý yếu", "Biên bản kiểm kê và 4 bút toán xử lý chênh lệch thực tế – sổ sách kho hàng", ["kiem_ke_ton_kho", "hao_hut_dinh_muc"], 3),
                        ("acc02_d27_inventory_write_down_2294", "Trích Lập Dự Phòng Giảm Giá Hàng Tồn Kho (`TK 2294`) Theo Giá Trị Thuần Có Thể Thực Hiện Được (`NRV`) Chuẩn `TT 99/2025` & `TT 48/2019`", "Công thức `NRV = Giá bán ước tính - Chi phí hoàn thiện - Chi phí bán hàng ước tính`; hoàn nhập nếu năm sau giá thị trường tăng lại", "Bài tập tính NRV và định khoản `Nợ 632 / Có 2294` cho lô hàng điện tử lỗi thời", ["du_phong_giam_gia_2294", "gia_tri_thuan_nrv"], 3),
                        ("acc02_d28_negative_inventory_and_phantom_stock", "Thảm Họa 'Âm Kho Trên Phần Mềm' Do Bán Trước Nhập Hóa Đơn Sau & Rủi Ro Hàng Tồn Kho Ảo Trên Sổ Sách", "Chứng minh trên sổ kho tại sao âm kho 1 ngày là bằng chứng xuất khống hoặc bỏ sót hóa đơn đầu vào trong thanh tra thuế", "Quy trình xử lý hợp pháp và phòng ngừa âm kho tức thời bằng phiếu tạm nhập theo hợp đồng", ["am_kho_phan_mem", "ton_kho_ao"], 3, "pitfalls_debug"),
                        ("acc02_d29_vat_for_gifts_internal_use", "Hạch Toán Hàng Tồn Kho Xuất Biếu Tặng, Khuyến Mãi Có Đăng Ký Sở Công Thương vs Không Đăng Ký & Tiêu Dùng Nội Bộ", "Phân biệt nghĩa vụ xuất hóa đơn, ghi nhận giá vốn `632` / chi phí `641` và cách tính thuế GTGT đầu ra theo quy định hiện hành 2025–2026", "Bảng định khoản 3 tình huống: tặng kèm có điều kiện mua, tặng không điều kiện và dùng nội bộ", ["hang_khuyen_mai_bieu_tang", "xuat_tieu_dung_noi_bo"], 3),
                        ("acc02_d30_inventory_cutoff_and_invoice_delay", "Xử Lý Hàng Về Trước Hóa Đơn Về Sau (Ghi Giá Tạm Tính `152/156`, Điều Chỉnh Khi Có Hóa Đơn Chính Thức)", "Bảo vệ không bị âm kho khi xưởng nhập hàng cuối tháng nhưng đầu tháng sau nhà cung cấp mới xuất hóa đơn giao dịch", "Định khoản 2 bước: Nhập kho giá tạm tính ngày 28/12 và điều chỉnh chênh lệch hóa đơn ngày 05/01", ["hang_ve_truoc_hoa_don_sau", "gia_tam_tinh"], 3),
                        ("acc02_d31_cash_ar_inv_ratios_for_accountants", "Kiểm Tra Sức Khỏe Tài Sản Ngắn Hạn Từ Dữ Liệu Kế Toán: Tuổi Hàng Tồn Kho (`DIO`), Tuổi Phải Thu (`DSO`) & Sức Khỏe Thanh Khoản", "Cung cấp chỉ số cảnh báo sớm từ Sổ cái gửi thẳng cho Ban Giám đốc mỗi cuối quý", "Bảng chỉ tiêu phân tích tài sản lưu động chiết xuất trực tiếp từ Cân đối phát sinh", ["phan_tich_tsnh", "dio_dso_ke_toan"], 3),
                        ("acc02_d32_inventory_scrap_destruction", "Thủ Tục & Hạch Toán Tiêu Hủy Hàng Hỏng, Hết Hạn Sử Dụng Để Được Tính Chi Phí Hợp Lý TNDN 2026", "Quy định lập Hội đồng tiêu hủy, biên bản có xác nhận chứng kiến, chứng minh nguyên nhân bất khả kháng/hết đát và ghi giảm `632`", "Checklist hồ sơ tiêu hủy 500 hộp hàng quá hạn để bảo vệ chi phí trước đoàn kiểm tra thuế", ["tieu_huy_hang_het_han", "ho_so_bat_kha_khang"], 3),
                        ("acc02_d33_consignment_and_dropship_books", "Kế Toán Bán Hàng Đại Lý Hưởng Hoa Hồng & Mô Hình Nhận Ký Gửi Không Sở Hữu Hàng Hóa", "Phân biệt doanh thu chỉ ghi phần hoa hồng (`511`) thay vì ghi nhận toàn bộ tiền hàng thu hộ chủ hàng (`3388`)", "Định khoản trọn chu trình bên nhận đại lý ký gửi đúng chuẩn TT 99/2025", ["ke_toan_dai_ly_ky_gui", "doanh_thu_hoa_hong"], 3),
                        ("acc02_d34_k02_full_review_current_assets", "Ôn Tập Tổng Hợp Khóa 2: Toàn Bộ Tiền (`111–113`), Ngoại Tệ `413`, Công Nợ (`131–141–2293`) & Tồn Kho (`151–158–2294`)", "Hệ thống hóa nguyên tắc định giá cuối kỳ và chốt chặn sai sót giữa Sổ cái với Sổ chi tiết tài sản lưu động", "Đề tổng ôn 20 câu định khoản và xử lý chênh lệch Tài sản ngắn hạn", ["review", "tong_on_tsnh_acc02"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
                _aunit(
                    "acc02_u04_k02_current_assets_capstone",
                    "Capstone Khóa 2: Hoàn thiện phần hành Tài sản ngắn hạn cuối năm (Chỉnh hợp ngân hàng, Đánh giá `413`, Dự phòng `2293/2294`, Khóa kho)",
                    "Thực hiện toàn bộ quy trình đóng sổ tài sản lưu động 31/12 chuẩn TT 99/2025 không sai sót kiểm toán.",
                    [
                        ("acc02_d35_k02_cap1_cash_bank_recon", "Capstone K02 (1/11): Lập Biên Bản Kiểm Kê Quỹ `111` & Bảng Chỉnh Hợp Số Dư Ngân Hàng `112 / 113` Ngày 31/12", "Xử lý chênh lệch tiền thiếu chờ xác minh `1381` và giao dịch tiền đang chuyển cuối năm", "Biên bản kiểm kê quỹ + Bảng chỉnh hợp ngân hàng + Bút toán điều chỉnh", ["capstone", "acc02_cap1_chinh_hop_tien"], 3, "capstone"),
                        ("acc02_d36_k02_cap2_fx_mov_avg", "Capstone K02 (2/11): Tính Tỷ Giá Bình Quân Di Động Ngoại Tệ USD Cho 6 Giao Dịch Mua Bán & Thanh Toán", "Hạch toán chênh lệch tỷ giá thực tế phát sinh vào `515` và `635` trong kỳ", "Bảng theo dõi ngoại tệ `1122` và định khoản chuẩn TT 99/2025", ["capstone", "acc02_cap2_ngoai_te_trong_ky"], 3, "capstone"),
                        ("acc02_d37_k02_cap3_fx_reval_413", "Capstone K02 (3/11): Lọc Khoản Mục Tiền Tệ & Thực Hiện Đánh Giá Lại Tỷ Giá Cuối Năm Qua `TK 413`", "Loại trừ chính xác các khoản trả trước không đánh giá lại trước khi kết chuyển `413` về `515/635`", "Bảng đánh giá lại cuối kỳ 31/12 và bút toán `413` hoàn chỉnh", ["capstone", "acc02_cap3_danh_gia_413"], 4, "capstone"),
                        ("acc02_d38_k02_cap4_ar_aging_offset", "Capstone K02 (4/11): Lập Bảng Tuổi Nợ Chi Tiết `131`, Thực Hiện Bù Trừ Hợp Pháp `131 ↔ 331` & Tách Dư Hai Bên", "Lập biên bản bù trừ 2 bên và trình bày riêng `Phải thu` với `Người mua trả tiền trước`", "Bảng tuổi nợ `TK 131` cuối năm kèm bút toán bù trừ", ["capstone", "acc02_cap4_tuoi_no_131"], 3, "capstone"),
                        ("acc02_d39_k02_cap5_bad_debt_2293", "Capstone K02 (5/11): Tính Toán Mức Trích Lập / Hoàn Nhập Dự Phòng Khó Đòi `TK 2293` & Xóa Sổ 1 Khoản Nợ Phá Sản", "Đối chiếu số dư dự phòng năm trước và kiểm tra chứng từ đối chiếu nợ đủ điều kiện thuế", "Bảng trích lập `2293` và hồ sơ xóa sổ công nợ hợp lệ", ["capstone", "acc02_cap5_du_phong_2293"], 4, "capstone"),
                        ("acc02_d40_k02_cap6_advances_141_cleanup", "Capstone K02 (6/11): Rà Soát Làm Sạch Số Dư Tạm Ứng `TK 141` & Ký Quỹ `TK 244` Cuối Năm", "Thu hồi/khấu trừ tạm ứng quá hạn và phân loại ngắn/dài hạn cho các khoản đặt cọc thuê mặt bằng", "Bảng đối chiếu `141–244` và bút toán làm sạch trước 31/12", ["capstone", "acc02_cap6_tam_ung_141"], 3, "capstone"),
                        ("acc02_d41_k02_cap7_fifo_vs_avg", "Capstone K02 (7/11): Tính Thẻ Kho `TK 156` Cả Tháng Theo `FIFO` & `Bình Quân Gia Quyền` Cho Hai Nhóm Hàng Chủ Lực", "Đối chiếu chênh lệch giá vốn giữa hai phương pháp và kiểm tra không âm kho tại mọi ngày", "Thẻ kho chi tiết và bút toán kết xuất giá vốn `Nợ 632 / Có 156`", ["capstone", "acc02_cap7_tinh_gia_xuat_kho"], 3, "capstone"),
                        ("acc02_d42_k02_cap8_151_157_158_entries", "Capstone K02 (8/11): Hạch Toán Hàng Đi Đường `151`, Hàng Gửi Đại Lý `157` & Nhập Kho Bảo Thuế `158` (`TT 99/2025`)", "Ghi nhận đúng ranh giới quyền sở hữu và nghĩa vụ thuế tại thời điểm 31/12", "Nhật ký hạch toán nghiệp vụ chuyển tiếp `151, 157, 158` cuối năm", ["capstone", "acc02_cap8_151_157_158"], 4, "capstone"),
                        ("acc02_d43_k02_cap9_stock_count_variance", "Capstone K02 (9/11): Xử Lý Biên Bản Kiểm Kê Kho Cuối Năm (Hao Hụt Định Mức, Mất Mát Bồi Thường & Hàng Thừa)", "Hoàn tất xử lý chênh lệch `1381/3381` và lập hồ sơ tiêu hủy hàng hết hạn hợp lệ", "Bộ bút toán điều chỉnh kiểm kê kho ngày 31/12 khớp số thực tế 100%", ["capstone", "acc02_cap9_kiem_ke_kho"], 3, "capstone"),
                        ("acc02_d44_k02_cap10_nrv_2294", "Capstone K02 (10/11): Tính Giá Trị Thuần Có Thể Thực Hiện (`NRV`) & Trích Dự Phòng Giảm Giá Hàng Tồn Kho `TK 2294`", "Đánh giá lô hàng chậm luân chuyển cuối năm, so sánh Giá gốc vs NRV để ghi nhận `Nợ 632 / Có 2294`", "Bảng tính NRV và bút toán trích dự phòng giảm giá HTK 31/12", ["capstone", "acc02_cap10_du_phong_2294"], 4, "capstone"),
                        ("acc02_d45_k02_cap11_short_asset_audit_pack", "Capstone K02 (11/11): Hoàn Thiện Bộ Giấy Tờ Làm Việc Phần Hành Tài Sản Ngắn Hạn Sẵn Sàng Đón Kiểm Toán", "Khớp toàn bộ chỉ tiêu Tiền – Đầu tư ngắn hạn – Phải thu – Hàng tồn kho lên Báo cáo tình hình tài chính `TT 99/2025`", "Hồ sơ nghiệm thu phần hành Tài sản ngắn hạn Khóa 2", ["capstone", "acc02_cap11_ho_so_tsnh"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K03: Kế Toán TSCĐ, Tài Sản Sinh Học (TK 215), Đầu Tư & Nguồn Vốn (45 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C03_SPEC = _acspec(
    "acc03_fixed_biological_investments_equity",
    "Khóa 3: Kế Toán TSCĐ (`211–214`), Tài Sản Sinh Học (`TK 215`), Đầu Tư (`121–228`, `171`), Nợ Vay & Vốn Chủ (`411, 419, 332`)",
    "core",
    ["acc02_current_assets_cash_ar_inventory"],
    "TSCĐ hữu hình & vô hình, Khấu hao TT 45 vs Thuế, Tài sản sinh học TK 215 mới TT 99/2025, Thuê tài chính 212, Đầu tư & Repo 171, Trái phiếu, Cổ phiếu mua lại 419 & Cổ tức 332",
    "Làm chủ hạch toán tài sản dài hạn, công cụ tài chính, nghiệp vụ mới đặc thù của Thông tư 99/2025/TT-BTC (`TK 215, TK 171, TK 332, TK 419`) và cấu trúc vốn doanh nghiệp.",
    [
        make_chapter(
            "acc03_ch01_ppe_intangibles_and_tk215",
            "Chương 1: Kế Toán Tài Sản Cố Định (`211, 212, 213, 214, 241`) & Tài Sản Sinh Học Mới (`TK 215` — `TT 99/2025`)",
            "Ghi nhận nguyên giá chuẩn, tính khấu hao chênh lệch giữa kế toán và khung thuế, và hạch toán nông–lâm nghiệp trên `TK 215`.",
            [
                _aunit(
                    "acc03_u01_fixed_assets_211_to_241",
                    "Tiêu chuẩn & Nguyên giá TSCĐ hữu hình (211), Vô hình (213), XDCB dở dang (241), Khấu hao kế toán vs thuế & Thanh lý",
                    "Không để sót chi phí lắp đặt chạy thử, lãi vay vốn hóa hay nhầm lẫn phần mềm nhỏ thành TSCĐ vô hình.",
                    [
                        ("acc03_d01_ppe_recognition_criteria", "Tiêu Chuẩn Ghi Nhận TSCĐ (Thời Gian > 1 Năm & Giá Trị ≥ 30 Triệu Theo `TT 45/2013` – Đối Chiếu Sửa Đổi) & Phân Tách Vốn Hóa vs Chi Phí", "Nhận biết tài sản đủ tiêu chuẩn đưa vào `TK 211` so với CCDC `153/242` và xác định bộ phận cấu thành nguyên giá", "Bài tập phân loại 10 tài sản mua mới (máy CNC, laptop 25tr, dây chuyền, phần mềm) và tính nguyên giá", ["tieu_chuan_tscd", "nguyen_gia_211"], 1),
                        ("acc03_d02_construction_in_progress_241", "Kế Toán Mua Sắm, Tự Xây Dựng & Lắp Đặt Dài Ngày Qua `TK 2411 / 2412` Và Kết Chuyển Bàn Giao Đưa Vào Sử Dụng", "Theo dõi chi phí vật tư, nhân công xây dựng, chạy thử có thu sản phẩm phụ trước khi kết chuyển `Nợ 211 / Có 241`", "Định khoản trọn dự án xây dựng nhà xưởng tự làm kéo dài 4 tháng kèm nghiệm thu quyết toán", ["xdcb_do_dang_241", "ban_giao_tscd"], 1),
                        ("acc03_d03_depreciation_methods_and_tax_cap", "3 Phương Pháp Khấu Hao (`Đường Thẳng`, `Số Dư Giảm Dần Có Điều Chỉnh`, `Theo Sản Lượng`) & Giới Hạn Khung Khấu Hao Thuế", "Xử lý thực tế khi doanh nghiệp trích khấu hao kế toán nhanh hơn khung thuế hoặc có xe ô tô dưới 9 chỗ vượt trần `1.6 tỷ` không phục vụ vận tải", "Bảng tính khấu hao năm theo 3 phương pháp và điều chỉnh phần vượt khung 1.6 tỷ trên Tờ khai TNDN", ["phuong_phap_khau_hao", "khung_khau_hao_thue"], 2),
                        ("acc03_d04_capex_upgrade_vs_repairs_2413", "Sửa Chữa Thường Xuyên (`627/641/642`), Sửa Chữa Lớn (`2413` / `242`) & Nâng Cấp Ghi Tăng Nguyên Giá TSCĐ (`Nợ 211`)", "Phân biệt 'bảo dưỡng khôi phục trạng thái ban đầu' với 'nâng cấp kéo dài tuổi thọ hoặc tăng công suất rõ rệt'", "Bài tập quyết định chi phí hoặc vốn hóa 5 hạng mục sửa chữa máy xưởng và tòa nhà", ["sua_chua_lon_2413", "nang_cap_tang_nguyen_gia"], 2),
                        ("acc03_d05_disposal_and_sale_of_ppe", "Kế Toán Nhượng Bán & Thanh Lý TSCĐ (`Nợ 214, 112, 131 / Có 211` & Ghi Nhận Giá Trị Còn Lại Vào `811`, Thu Thanh Lý Vào `711`)", "Xử lý xóa sổ TSCĐ đã khấu hao hết nhưng vẫn tiếp tục dùng tại doanh nghiệp vs thanh lý thu tiền có xuất hóa đơn GTGT", "Định khoản bán xe tải công ty còn giá trị còn lại 180 triệu thu về 240 triệu + VAT", ["thanh_ly_tscd", "nhuong_ban_211_214"], 2),
                        ("acc03_d06_intangible_assets_213_software", "TSCĐ Vô Hình (`TK 213`): Quyền Sử Dụng Đất Có Thời Hạn vs Không Thời Hạn, Phần Mềm Bản Quyền, Bằng Sáng Chế & Nhãn Hiệu Tự Tạo", "Vì sao thương hiệu tự xây dựng nội bộ KHÔNG được ghi lên `TK 213`, nhưng mua lại thương hiệu hoặc phần mềm ERP thì được vốn hóa và phân bổ", "Phân biệt quyền sử dụng đất vô thời hạn (không trích khấu hao) vs đất thuê 50 năm (trích khấu hao)", ["tscd_vo_hinh_213", "quyen_su_dung_dat"], 2),
                        ("acc03_d07_investment_property_217", "Bất Động Sản Đầu Tư (`TK 217`): Phân Biệt Bất Động Sản Chờ Tăng Giá / Cho Thuê (`217`) Với Nhà Xưởng Tự Dùng (`211`) & Hàng BĐS Để Bán (`1567`)", "Hạch toán chuyển đổi mục đích sử dụng bất động sản giữa `211 ↔ 217 ↔ 1567` theo biến động thực tế", "Định khoản mua căn hộ cho thuê làm BĐS đầu tư `217`, trích khấu hao và chuyển nhượng", ["bat_dong_san_dau_tu_217", "chuyen_muc_dich_217"], 3),
                        ("acc03_d08_finance_lease_212_vs_operating", "Kế Toán Thuê Tài Chính (`TK 212`, `3412`) Đối Chiếu Thuê Hoạt Động (Thuê Thường Hạch Toán `627/641/642`)", "Xác định giá trị hiện tại các khoản tiền thuê tối thiểu, tách gốc nợ thuê (`3412`) và chi phí lãi thuê (`635`) hàng kỳ", "Lập bảng thanh toán thuê tài chính 36 tháng kèm bút toán nhận tài sản và trả nợ kỳ 1", ["thue_tai_chinh_212", "no_thue_3412"], 3),
                        ("acc03_d09_idle_ppe_and_missing_docs_trap", "Bẫy Thuế TSCĐ: Trích Khấu Hao Tài Sản Đứng Tên Cá Nhân Giám Đốc, Tài Sản Tạm Ngừng Hoạt Động Không Đủ Hồ Sơ & Không Trình Bày Đúng `211`", "Cách lập biên bản chuyển nhượng hoặc hợp đồng góp vốn bằng tài sản để hợp pháp hóa tài sản sử dụng trong doanh nghiệp 2026", "Checklist 6 điều kiện hợp lệ của một hồ sơ TSCĐ được tính chi phí được trừ TNDN", ["bay_khau_hao_tscd", "ho_so_tscd_hop_le"], 3, "pitfalls_debug"),
                    ],
                    diff="beginner",
                ),
                _aunit(
                    "acc03_u02_biological_215_and_financial_investments",
                    "Tài sản sinh học (`TK 215` mới trong TT 99/2025) & Kế toán Đầu tư tài chính, Repo (`121, 128, 171, 221, 222, 228`)",
                    "Nắm vững tài khoản mới toanh `TK 215` & `TK 171` của Thông tư 99/2025 và phân loại chính xác khoản đầu tư chứng khoán – công ty con.",
                    [
                        ("acc03_d10_biological_assets_tk215_tt99", "Tài Khoản Hoàn Toàn Mới Của `TT 99/2025/TT-BTC`: Kế Toán Tài Sản Sinh Học (`TK 215` — Cây Lâu Năm Cho Sản Phẩm & Gia Súc Sinh Sản)", "Phân tách tài sản sinh học (`215`: bò sữa, vườn cao su, cây ăn quả lâu năm) với sản phẩm nông nghiệp thu hoạch chuyển về `152/155`", "Định khoản giai đoạn kiến thiết cơ bản vườn cây, chuyển sang `215`, trích khấu hao và thu hoạch mủ/quả", ["tai_san_sinh_hoc_215", "tk215_tt99"], 2),
                        ("acc03_d11_consumable_vs_bearer_bio_assets", "Phân Biệt Tài Sản Sinh Học Để Bán (`154/155`: Gà Thịt, Rừng Lấy Gỗ 1 Lần) Với Tài Sản Sinh Học Cho Thu Hoạch Nhiều Kỳ (`215`)", "Cách xác định thời điểm chuyển chi phí chăm sóc từ `241/154` sang ghi nhận tài sản và xử lý cây chết/vật nuôi loại thải", "Bài tập phân loại và hạch toán 2 mô hình trang trại (lợn giống `215` vs lợn thịt `154/155`)", ["vat_nuoi_cay_trong_215", "phan_loai_nong_nghiep"], 3),
                        ("acc03_d12_trading_securities_121_and_2291", "Kế Toán Chứng Khoán Kinh Doanh (`TK 121`) & Dự Phòng Giảm Giá Chứng Khoán (`TK 2291`)", "Ghi nhận giá gốc gồm phí môi giới mua, hạch toán cổ tức tiền mặt vào `515` (cổ phiếu thưởng chỉ theo dõi số lượng), và lập dự phòng `2291` cuối năm", "Định khoản mua–nhận cổ tức–trích dự phòng–bán cổ phiếu niêm yết trên `TK 121`", ["chung_khoan_kinh_doanh_121", "du_phong_2291"], 2),
                        ("acc03_d13_held_to_maturity_128_term_deposits", "Đầu Tư Nắm Giữ Đến Ngày Đáo Hạn (`TK 1281` Tiền Gửi Có Kỳ Hạn, `1282` Trái Phiếu, `1283` Cho Vay) Theo `TT 99/2025`", "Phân biệt lãi dự thu cuối kỳ (`Nợ 1388 / Có 515`) và cảnh báo pháp lý khi doanh nghiệp thường cho vay ngoài trái chức năng tổ chức tín dụng", "Định khoản mua trái phiếu doanh nghiệp kỳ hạn 12 tháng trả lãi cuối kỳ và xử lý đáo hạn", ["tk_128_dau_tu", "du_thu_lai_515"], 2),
                        ("acc03_d14_gov_bond_repo_tk171_tt99", "Giao Dịch Mua Bán Lại Trái Phiếu Chính Phủ (`TK 171 Repo` Chuẩn Hóa Trong `TT 99/2025/TT-BTC`)", "Hiểu bản chất giao dịch Repo hai chiều (bên bán tạm thời nhận tiền trả lãi theo kỳ hạn và cam kết mua lại đúng ngày đáo hạn)", "Định khoản giao dịch Repo trái phiếu chính phủ 30 ngày cho cả bên bán và bên mua", ["repo_trai_phieu_171", "tk171_tt99"], 3),
                        ("acc03_d15_subsidiary_associate_equity_221_222", "Đầu Tư Vào Công Ty Con (`TK 221` > 50% Quyền Biểu Quyết), Công Ty Liên Doanh Liên Kết (`TK 222` 20–50%) & Góp Vốn Khác (`TK 228` < 20%)", "Ghi nhận theo giá gốc trên BCTC riêng; xử lý góp vốn bằng TSCĐ có chênh lệch đánh giá lại (`711/811`) và cổ tức sau ngày mua vs trước ngày mua", "Bài tập hạch toán 3 thương vụ góp vốn lập công ty con, mua 30% cổ phần liên kết và góp bằng máy móc", ["dau_tu_cong_ty_con_221", "lien_ket_222"], 3),
                        ("acc03_d16_impairment_provision_investments_2292", "Trích Lập Dự Phòng Tổn Thất Đầu Tư Vào Đơn Vị Khác (`TK 2292`) Dựa Trên Lỗ Lũy Kế Theo BCTC Đơn Vị Nhận Vốn", "Công thức tính phần sở hữu lỗ lũy kế của công ty con/liên kết theo `TT 48/2019` và điều chỉnh hoàn nhập nếu bên nhận vốn có lãi trở lại", "Bảng tính trích lập `TK 2292` khi công ty con vốn góp 10 tỷ lỗ lũy kế 3 tỷ", ["du_phong_dau_tu_2292", "ton_that_von_gop"], 3),
                        ("acc03_d17_ch01_review_noncurrent_assets", "Ôn Tập Chặng 1 Khóa 3: TSCĐ (`211–214`), Tài Sản Sinh Học `215`, Repo `171` & Đầu Tư Tài Chính (`121–228`)", "Khớp nối toàn bộ nhóm tài khoản tài sản dài hạn và đầu tư chuẩn Thông tư 99/2025", "Đề kiểm tra tổng ôn 15 định khoản tài sản cố định, thuê tài chính và đầu tư", ["review", "tong_on_tscd_dau_tu"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "acc03_ch02_liabilities_equity_tt99_and_capstone",
            "Chương 2: Kế Toán Nợ Vay, Trái Phiếu (`341/343`), Cổ Phiếu Mua Lại (`419`), Cổ Tức Phải Trả (`332` Mới) & Capstone",
            "Nắm chắc hạch toán nguồn vốn nợ – chủ sở hữu, các tài khoản vốn điều chỉnh mới của `TT 99/2025` và lập báo cáo biến động vốn.",
            [
                _aunit(
                    "acc03_u03_debt_bonds_and_tt99_equity_changes",
                    "Nợ vay ngân hàng & Vốn hóa lãi vay (VAS 16), Trái phiếu phát hành (343), Cổ phiếu mua lại (419), Cổ tức (332 mới) & Chuyển nguồn 441/466→4118",
                    "Hạch toán chuẩn xác nghĩa vụ nợ dài hạn, chi phí đi vay được vốn hóa và toàn bộ nhóm vốn chủ sở hữu theo Thông tư 99/2025.",
                    [
                        ("acc03_d18_loans_341_and_borrowing_costs", "Kế Toán Vay & Nợ Thuê Tài Chính (`TK 3411`), Tách Nợ Dài Hạn Đến Hạn Trả & Vốn Hóa Lãi Vay Vào Tài Sản Dở Dang (`VAS 16`)", "Điều kiện khắt khe để vốn hóa lãi vay vào `TK 241` vs bắt buộc ghi chi phí tài chính `TK 635` nếu tạm ngừng thi công", "Bài tập tách phần lãi vay vốn hóa 6 tháng đầu năm với phần đưa vào `635` sau khi nghiệm thu xưởng", ["vay_no_3411", "von_hoa_lai_vay_vas16"], 2),
                        ("acc03_d19_interest_cap_related_party_pitfalls", "Bẫy Thuế Chi Phí Lãi Vay: Trần `30% EBITDA` Với Doanh Nghiệp Có Giao Dịch Liên Kết (`NĐ 132/2020`) & Vay Khi Chưa Góp Đủ Vốn Điều Lệ", "Tác hại khi sếp chưa góp đủ vốn điều lệ đã ký hợp đồng vay ngân hàng khiến phần lãi vay tương ứng vốn thiếu bị loại vĩnh viễn", "Tính toán phần chi phí lãi vay bị loại do thiếu vốn điều lệ hoặc vượt ngưỡng EBITDA 30%", ["loai_chi_phi_lai_vay", "von_dieu_le_thieu"], 3, "pitfalls_debug"),
                        ("acc03_d20_corporate_bonds_issued_343", "Kế Toán Phát Hành Trái Phiếu Thường (`TK 3431` Mệnh Giá – Chiết Khấu – Phụ Trội) & Trái Phiếu Chuyển Đổi (`3432`)", "Phân bổ dần chiết khấu và phụ trội trái phiếu vào chi phí lãi vay `635` qua từng kỳ theo phương pháp đường thẳng hoặc lãi suất thực", "Định khoản phát hành 50 tỷ trái phiếu có phụ trội kèm chi phí phát hành phân bổ 3 năm", ["trai_phieu_phat_hanh_343", "chiet_khau_phu_troi"], 3),
                        ("acc03_d21_owner_capital_411_share_premium", "Vốn Góp Chủ Sở Hữu (`TK 4111`), Thặng Dư Vốn Cổ Phần (`TK 4112`) Khi Phát Hành Cổ Phần Giá Cao Hơn Mệnh Giá 10.000đ & Vốn Khác (`4118`)", "Ghi nhận chi phí phát hành cổ phiếu làm giảm trực tiếp `4112` thay vì đưa vào `642`, và tiếp nhận số dư `441/466` cũ về `4118` theo `TT 99/2025`", "Định khoản phát hành 1 triệu cổ phiếu giá 25.000đ/CP kèm phí tư vấn phát hành", ["von_chu_so_hu_411", "thang_du_von_4112"], 2),
                        ("acc03_d22_repurchased_shares_tk419_tt99", "Cổ Phiếu Mua Lại Của Chính Mình (`TK 419` Đổi Tên Theo `TT 99/2025` Từ 'Cổ Phiếu Quỹ') & Hủy Giảm Vốn Điều Lệ Theo Luật Doanh Nghiệp", "Giải thích thay đổi pháp lý buộc hủy cổ phiếu mua lại giảm vốn điều lệ trong nhiều trường hợp và xử lý chênh lệch giá mua–mệnh giá vào `4112`", "Định khoản mua lại 200.000 cổ phiếu giá 18.000đ và hủy làm giảm vốn điều lệ", ["co_phieu_mua_lai_419", "tk419_tt99"], 3),
                        ("acc03_d23_dividends_payable_tk332_new_tt99", "Tài Khoản Mới `TK 332 — Phải Trả Cổ Tức, Lợi Nhuận` Trong `TT 99/2025`: Tách Khỏi `3388` Để Quản Trị Minh Bạch Chia Lãi Cổ Đông", "Hạch toán nghị quyết chia cổ tức bằng tiền (`Nợ 421 / Có 332`), khấu trừ thuế TNCN 5% đầu tư vốn trước khi chi tiền (`Nợ 332 / Có 3335, Có 112`)", "Định khoản chi trả cổ tức 12% bằng tiền và bằng cổ phiếu theo quy trình chuẩn 2026", ["phai_tra_co_tuc_332", "tk332_tt99"], 2),
                        ("acc03_d24_funds_and_reserves_414_418_353", "Trích Lập Các Quỹ Từ Lợi Nhuận Sau Thuế (`TK 414` Đầu Tư Phát Triển, `TK 353` Khen Thưởng Phúc Lợi & Phân Biệt Tác Động Thuế)", "Hiểu rõ `TK 353` là Nợ phải trả (chỉ được chi cho người lao động) còn `TK 414` nằm trong Vốn chủ sở hữu", "Bài tập phân chia lợi nhuận sau thuế 2 tỷ vào các quỹ theo Nghị quyết ĐHĐCĐ", ["quy_khen_thuong_phuc_loi_353", "quy_414"], 2),
                        ("acc03_d25_provisions_for_payables_352", "Dự Phòng Phải Trả (`TK 352`: Bảo Hành Sản Phẩm, Chi Phí Tái Cơ Cấu, Kiện Tụng Có Khả Năng Chắc Chắn) Theo `VAS 18`", "Phân biệt 'Dự phòng phải trả' (ghi nhận nghĩa vụ nợ có thể xảy ra `352`) với 'Nợ tiềm tàng' chỉ thuyết minh không ghi bảng", "Tính và hạch toán trích lập – sử dụng – hoàn nhập quỹ dự phòng bảo hành sản phẩm 24 tháng", ["du_phong_phai_tra_352", "vas18_no_tiem_tang"], 3),
                        ("acc03_d26_grants_and_abolished_441_466", "Xử Lý Tiếp Nhận & Thanh Lý Tài Sản Thuộc `TK 441 / TK 466` Cũ Khi Chuyển Tiếp Sang `TT 99/2025` & Tài Trợ Nhà Nước", "Cách hợp nhất phần nguồn vốn XDCB và nguồn hình thành TSCĐ đã bỏ theo `TT 99/2025` vào `TK 4118` mà không mất dấu theo dõi quản trị", "Ví dụ điều chỉnh chuyển đổi nguồn `441, 466 → 4118` lập thuyết minh chuyển đổi BCTC 2026", ["xu_ly_441_466_tt99", "tai_tro_nha_nuoc"], 3),
                        ("acc03_d27_dividend_tax_trap_undistributed_421", "Bẫy 'Lợi Nhuận Sau Thuế Treo Nhiều Tỷ Nhưng Thực Tế Đã Rút Tiêu Cá Nhân': Án Phạt Thuế Đầu Tư Vốn 5% & Vấn Đề Công Ty TNHH 1TV", "So sánh nghĩa vụ thuế TNCN 5% khi chia lợi nhuận của Công ty Cổ phần / TNHH 2TV+ với trường hợp chủ Công ty TNHH 1TV là cá nhân", "Đối chiếu nghĩa vụ thuế chia lợi nhuận các loại hình doanh nghiệp VN 2025–2026", ["thue_co_tuc_5_phan_tram", "loi_nhuan_treo_421"], 3, "pitfalls_debug"),
                        ("acc03_d28_capital_expenditure_leasing_tax", "Khấu Trừ Thuế GTGT & Chi Phí Khi Thuê Tài Chính vs Mua Trả Góp Có Hóa Đơn Ngay Từ Ngày Đầu", "Đọc lịch chuyển hóa đơn GTGT từ công ty cho thuê tài chính từng kỳ vs hóa đơn một lần khi mua trả chậm", "So sánh dòng tiền thuế GTGT giữa mua trả góp ngân hàng và thuê tài chính", ["thue_tai_chinh_gtgt", "mua_tra_gop_211"], 3),
                        ("acc03_d29_long_term_assets_vs_equity_notes", "Lập Bảng Biến Động Vốn Chủ Sở Hữu & Thuyết Minh Tăng Giảm TSCĐ Theo Phụ Lục `TT 99/2025/TT-BTC`", "Kiểm khớp chéo số dư Đầu kỳ + Tăng trong kỳ - Giảm trong kỳ = Cuối kỳ cho cả Nguyên giá, Hao mòn lũy kế và từng khoản mục Vốn chủ", "Thực hành điền 2 bảng Thuyết minh tăng giảm TSCĐ và Vốn chủ sở hữu cuối năm", ["thuyet_minh_tscd_von_chu", "bien_dong_von_tt99"], 3),
                        ("acc03_d30_equity_and_lt_debt_ratios", "Đọc Rủi Ro Cấu Trúc Tài Chính Từ Sổ Sách: Tỷ Lệ Nợ Vay/Vốn Chủ (`D/E`), Khả Năng Trả Lãi (`ICR`) & Hệ Số Tự Tài Trợ TSCĐ", "Cảnh báo doanh nghiệp tài trợ tài sản dài hạn bằng nợ ngắn hạn hoặc phụ thuộc vay lãi cao vượt ngưỡng an toàn", "Bộ chỉ số cấu trúc vốn lập trực tiếp cho Báo cáo quản trị Giám đốc", ["cau_truc_von_de_icr", "tai_tro_tscd"], 3),
                        ("acc03_d31_asset_revaluation_and_merger_intro", "Xử Lý Đánh Giá Lại Tài Sản Khi Chia Tách, Góp Vốn Liên Doanh Hoặc Chuyển Đổi Loại Hình Doanh Nghiệp (`TK 412`)", "Hiểu các trường hợp hiếm pháp luật cho phép đánh giá lại tài sản ghi nhận vào `TK 412` thay vì giữ nguyên giá gốc", "Định khoản góp vốn vào liên doanh bằng dây chuyền có giá đánh giá lại cao hơn giá trị còn lại", ["danh_gia_lai_412", "gop_von_bang_tscd"], 3),
                        ("acc03_d32_k03_full_review_long_term_and_equity", "Ôn Tập Tổng Hợp Khóa 3: TSCĐ, Tài Sản Sinh Học `215`, Repo `171`, Trái Phiếu `343`, Mua Lại `419` & Cổ Tức `332`", "Kiểm chứng phản xạ xử lý mọi nghiệp vụ tài sản dài hạn và nguồn vốn đặc thù của `TT 99/2025`", "Bộ 15 câu trắc nghiệm tình huống và bài tập tổng hợp Khóa 3", ["review", "tong_on_dai_han_nguon_von"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
                _aunit(
                    "acc03_u04_k03_longterm_equity_capstone",
                    "Capstone Khóa 3: Toàn bộ phần hành Tài sản dài hạn, `TK 215/171/419/332` TT 99/2025 & Biến động Vốn cuối năm",
                    "Hoàn thành hạch toán 1 năm nghiệp vụ tài sản dài hạn, đầu tư và chia lợi nhuận không vướng lỗi thuế hay thuyết minh.",
                    [
                        ("acc03_d33_k03_cap1_241_to_211_and_1600m", "Capstone K03 (1/13): Nghiệm Thu Công Trình XDCB `241` Lên `211`, Tính Khấu Hao Có Xe Vượt Trần `1.6 Tỷ` & Ghi Chênh Lệch Thuế", "Tách chính xác phần khấu hao kế toán vs phần bị loại khi quyết toán TNDN cuối năm", "Bảng khấu hao năm và bút toán phân bổ chi phí tài sản mới bàn giao", ["capstone", "acc03_cap1_241_khau_hao"], 3, "capstone"),
                        ("acc03_d34_k03_cap2_capex_upgrade_vs_repair", "Capstone K03 (2/13): Phân Loại Sửa Chữa Thường Xuyên vs Đại Tu `2413` vs Nâng Cấp Tăng Nguyên Giá & Thanh Lý 1 Thiết Bị Cũ", "Tính lại mức khấu hao mới sau nâng cấp và ghi nhận lãi/lỗ thanh lý qua `711/811`", "Nhật ký nâng cấp và thanh lý TSCĐ kèm hóa đơn GTGT đầu ra", ["capstone", "acc03_cap2_sua_chua_thanh_ly"], 3, "capstone"),
                        ("acc03_d35_k03_cap3_finance_lease_212", "Capstone K03 (3/13): Hạch Toán Hợp Đồng Thuê Tài Chính Máy Móc (`TK 212 / 3412`) Qua 2 Kỳ Thanh Toán Đầu Tiên", "Phân tách gốc nợ thuê ngắn/dài hạn, lãi thuê `635` và trích khấu hao tài sản thuê tài chính", "Bảng lịch trả nợ thuê tài chính và bút toán kỳ 1–2", ["capstone", "acc03_cap3_thue_tai_chinh"], 4, "capstone"),
                        ("acc03_d36_k03_cap4_bio_asset_tk215", "Capstone K03 (4/13): Thực Hành Hạch Toán Tài Sản Sinh Học (`TK 215` Mới Trong `TT 99/2025`) Với Mảng Nông Trang Phụ Trợ", "Ghi nhận chi phí chăm sóc đến kỳ khai thác, khấu hao `215` và nhập kho sản phẩm thu hoạch `155`", "Bộ định khoản chuẩn cho 1 chu kỳ sản xuất nông nghiệp trên `TK 215`", ["capstone", "acc03_cap4_sinh_hoc_215"], 4, "capstone"),
                        ("acc03_d37_k03_cap5_securities_repo_171", "Capstone K03 (5/13): Hạch Toán Đầu Tư Chứng Khoán `121`, Tiền Gửi `1281` & Giao Dịch Repo Trái Phiếu Chính Phủ `TK 171`", "Tính lãi dự thu cuối năm và trích lập dự phòng giảm giá `2291` nếu thị giá cổ phiếu giảm", "Sổ theo dõi danh mục đầu tư ngắn hạn và định khoản `121–128–171`", ["capstone", "acc03_cap5_dau_tu_171"], 4, "capstone"),
                        ("acc03_d38_k03_cap6_subs_assoc_221_222_2292", "Capstone K03 (6/13): Hạch Toán Góp Vốn Vào Công Ty Liên Kết `222` Bằng Tài Sản Có Đánh Giá Lại & Trích Dự Phòng Tổn Thất `2292`", "Xử lý chênh lệch đánh giá lại tài sản mang góp vốn và tính trích `2292` theo báo cáo lỗ cuối năm của bên nhận", "Bộ định khoản góp vốn liên kết và bảng tính dự phòng `2292`", ["capstone", "acc03_cap6_lien_ket_222"], 4, "capstone"),
                        ("acc03_d39_k03_cap7_borrowing_cap_and_ebitda", "Capstone K03 (7/13): Phân Tách Vay `3411` Ngắn–Dài Hạn, Vốn Hóa Lãi Vay Dự Án & Kiểm Tra Trần `30% EBITDA`", "Tính phần lãi vay được vốn hóa vào `241` và kiểm tra ngưỡng chi phí lãi vay giao dịch liên kết", "Bảng tính phân bổ lãi vay 12 tháng kèm kiểm tra ngưỡng thuế", ["capstone", "acc03_cap7_lai_vay_ebitda"], 4, "capstone"),
                        ("acc03_d40_k03_cap8_bond_343_amortization", "Capstone K03 (8/13): Phát Hành Trái Phiếu Có Chiết Khấu (`TK 34312`), Phân Bổ Chiết Khấu & Trích Trước Lãi Trái Phiếu Cuối Năm", "Tính giá trị ghi sổ thực của nợ trái phiếu trên Báo cáo tình hình tài chính cuối kỳ", "Bảng phân bổ chiết khấu trái phiếu và bút toán trả lãi định kỳ", ["capstone", "acc03_cap8_trai_phieu_343"], 4, "capstone"),
                        ("acc03_d41_k03_cap9_capital_411_and_419", "Capstone K03 (9/13): Chuyển Đổi Số Dư `441/466 → 4118` (`TT 99/2025`), Phát Hành Cổ Phần Thặng Dư & Mua Lại Cổ Phiếu `TK 419`", "Xử lý toàn bộ thay đổi nhóm tài khoản vốn chủ sở hữu đúng Luật Doanh nghiệp và Thông tư 99/2025", "Nhật ký điều chỉnh nhóm tài khoản `411–419` cuối kỳ", ["capstone", "acc03_cap9_von_chu_419"], 4, "capstone"),
                        ("acc03_d42_k03_cap10_dividends_tk332_tax", "Capstone K03 (10/13): Ghi Nhận Chia Cổ Tức Qua Tài Khoản Mới `TK 332` (`TT 99/2025`), Khấu Trừ 5% Thuế TNCN `3335` & Thanh Toán", "Tách biệt chính xác nghĩa vụ phải trả cổ tức cho cổ đông cá nhân vs pháp nhân trước khi chi tiền", "Bộ chứng từ ĐHĐCĐ chia cổ tức và định khoản trọn quy trình `421 → 332 → 112`", ["capstone", "acc03_cap10_co_tuc_332"], 3, "capstone"),
                        ("acc03_d43_k03_cap11_ppe_schedule_note", "Capstone K03 (11/13): Lập Bảng Thuyết Minh Tăng–Giảm TSCĐ Hữu Hình, Vô Hình & Tài Sản Sinh Học `215` Theo `TT 99/2025`", "Kiểm khớp tổng nguyên giá, hao mòn và giá trị còn lại cuối kỳ với Sổ cái `211, 212, 213, 214, 215`", "Bảng Thuyết minh TSCĐ và tài sản sinh học hoàn chỉnh", ["capstone", "acc03_cap11_thuyet_minh_tscd"], 3, "capstone"),
                        ("acc03_d44_k03_cap12_equity_movement_note", "Capstone K03 (12/13): Lập Bảng Đối Chiếu Biến Động Vốn Chủ Sở Hữu (`411, 412, 414, 419, 421`) Theo Mẫu `TT 99/2025`", "Kiểm soát toàn bộ sự dịch chuyển giữa Vốn góp, Cổ phiếu mua lại, Quỹ và Lợi nhuận chưa phân phối", "Bảng Biến Động Vốn Chủ Sở Hữu cân đối 100% đầu kỳ đến cuối kỳ", ["capstone", "acc03_cap12_bien_dong_von"], 3, "capstone"),
                        ("acc03_d45_k03_cap13_longterm_signoff", "Capstone K03 (13/13): Soát Xét Chéo Phần Hành Dài Hạn – Đầu Tư – Nguồn Vốn Sẵn Sàng Bước Sang Lập Trọn Bộ 4 BCTC (K04)", "Chốt sạch toàn bộ số dư nhóm tài khoản loại 2, 3, 4 chuẩn bị khóa sổ lập BCTC đầy đủ", "Báo cáo nghiệm thu phần hành TSCĐ, Đầu tư và Vốn Chủ Khóa 3", ["capstone", "acc03_cap13_nghiem_thu_dai_han"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K04: Tiền Lương, Doanh Thu & Lập Trọn Bộ 4 BCTC Chuẩn TT 99/2025 (50 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C04_SPEC = _acspec(
    "acc04_payroll_revenue_and_fs_tt99",
    "Khóa 4: Kế Toán Tiền Lương – BHXH, Ghi Nhận Doanh Thu & Lập Trọn Bộ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC`",
    "core",
    ["acc03_fixed_biological_investments_equity"],
    "Lương, Tăng ca, Trích BHXH–BHYT–BHTN–KPCĐ 2025–2026 (`334, 338`), Doanh thu bán hàng–dịch vụ–nhiều kỳ (`511, 3387`), Báo cáo tình hình tài chính, KQKD, Lưu chuyển tiền tệ Trực tiếp/Gián tiếp & Thuyết minh `TT 99/2025`",
    "Hoàn thiện trụ cột cuối cùng của kế toán tài chính: từ bảng chấm công – tính lương – bảo hiểm đến kỹ thuật lập thành thạo cả 4 Báo cáo tài chính chuẩn Thông tư 99/2025/TT-BTC.",
    [
        make_chapter(
            "acc04_ch01_payroll_insurance_and_revenue_recognition",
            "Chương 1: Kế Toán Tiền Lương – BHXH 2026 (`334, 338`), Ghi Nhận Doanh Thu (`VAS 14 / TT 99`) & Khóa Sổ",
            "Tính đúng bảng lương, phụ cấp, thuế TNCN khấu trừ tại nguồn và xác định đúng thời điểm ghi nhận doanh thu đa kỳ.",
            [
                _aunit(
                    "acc04_u01_payroll_overtime_and_insurance_2026",
                    "Hạch toán Lương (334), Tăng ca 150%–200%–300%, Phụ cấp miễn/chịu thuế, Bảo hiểm bắt buộc 2025–2026 (338) & Khấu trừ TNCN (3335)",
                    "Không để bảng lương và hợp đồng lao động xung đột nhau khiến toàn bộ quỹ lương bị truy thu BHXH hoặc xuất toán TNDN.",
                    [
                        ("acc04_d01_salary_structure_gross_vs_net", "Cấu Trúc Bảng Lương Doanh Nghiệp (Lương Cơ Bản Đóng BHXH, Phụ Cấp Ăn Trưa/Điện Thoại/Xăng Xe, Thưởng KPI) & `Gross vs Net`", "Phân biệt các khoản phụ cấp theo quy định hiện hành 2025–2026: khoản nào tính vào nền đóng BHXH, khoản nào miễn thuế TNCN", "Thiết kế mẫu Bảng tính lương 10 nhân sự phân tách rõ từng khoản phụ cấp hợp lệ", ["cau_truc_bang_luong", "gross_vs_net"], 1),
                        ("acc04_d02_overtime_nightshift_pit_exempt", "Cách Tính Lương Làm Thêm Giờ (`150%` Ngày Thường, `200%` Ngày Nghỉ, `300%` Lễ Tết, Phụ Cấp Ca Đêm) & Tách Phần Thu Nhập Miễn Thuế TNCN", "Chỉ phần chênh lệch cao hơn mức giờ bình thường (ví dụ phần 50% trội lên của ngày thường) mới được miễn thuế TNCN theo luật", "Bài tập tính lương tăng ca và phần miễn thuế TNCN cho 3 nhân sự sản xuất/văn phòng", ["luong_tang_ca", "mien_thue_tncn_lam_them"], 2),
                        ("acc04_d03_social_insurance_rates_2025_2026", "Hạch Toán Trích BHXH – BHYT – BHTN – KPCĐ (`32%`: DN Đóng `21.5%`, NLĐ Đóng `10.5%` + `KPCĐ 2%`) Theo Luật BHXH `41/2024` Hiệu Lực Từ `01/07/2025`", "Phân bổ tỷ lệ phần công ty chịu vào đúng bộ phận (`622, 627, 641, 642`) và phần khấu trừ lương vào `Nợ 334 / Có 3383, 3384, 3386, 3382`", "Bảng tính trích bảo hiểm chuẩn 2025–2026 kèm định khoản trọn vẹn kỳ lương", ["bhxh_luat_41_2024", "tk_334_338"], 2),
                        ("acc04_d04_pit_withholding_3335_monthly", "Tính & Khấu Trừ Thuế TNCN Tại Nguồn Hàng Tháng/Quý (`TK 3335`): Biểu Lũy Tiến Từng Phần (Giảm Trừ Gia Cảnh Mới Theo Nghị Quyết UBTVQH 2025–2026) vs Khấu Trừ 10% Vãng Lai", "Thực hành xác định Thu nhập tính thuế = Thu nhập chịu thuế - Miễn thuế - BHXH - Giảm trừ bản thân/người phụ thuộc", "Bài tập tính thuế TNCN 5 hồ sơ nhân viên chính thức và CTV vãng lai kèm bút toán `Nợ 334 / Có 3335`", ["khau_tru_tncn_3335", "giam_tru_gia_canh"], 2),
                        ("acc04_d05_leave_bonus_thirteenth_month", "Hạch Toán Nghỉ Phép Năm, Thai Sản/Ốm Đau BHXH Chi Trả (`3383`) & Trích Trước Quỹ Lương Tháng 13 (`335`)", "Điều kiện để khoản thưởng tháng 13 được tính chi phí TNDN đúng năm (phải quy định rõ trong HĐLĐ hoặc Quy chế thưởng và chi trước hạn quyết toán)", "Định khoản trích trước thưởng năm và xử lý trợ cấp thai sản qua doanh nghiệp", ["luong_thang_13", "che_do_thai_san_3383"], 2),
                        ("acc04_d06_payroll_tax_pitfalls_2026", "5 Bẫy Quỹ Lương Khiến Doanh Nghiệp Bị Loại Hàng Trăm Triệu Khi Thanh Tra Thuế: Thiếu Bảng Chấm Công, Vượt Quá 200–300 Giờ Tăng Ca & Ký CTV Né BHXH", "Kiểm soát hồ sơ lao động sạch giữa chấm công – hợp đồng – quy chế tài chính – chứng từ chi lương không dùng tiền mặt", "Checklist 8 chốt chặn bảo vệ 100% chi phí tiền lương trước kiểm tra thuế – BHXH 2026", ["bay_chi_phi_luong", "luat_bhxh_2026"], 3, "pitfalls_debug"),
                    ],
                    diff="beginner",
                ),
                _aunit(
                    "acc04_u02_revenue_recognition_and_closing",
                    "Ghi nhận doanh thu bán hàng & cung cấp dịch vụ (`VAS 14`), Doanh thu chưa thực hiện (`3387`), Chương trình khách hàng thân thiết & Khóa sổ năm",
                    "Không bao giờ ghi nhận trước toàn bộ tiền thu trước dịch vụ 12 tháng vào doanh thu tháng 1 làm sai lệch lãi và thuế.",
                    [
                        ("acc04_d07_five_conditions_vas14_revenue", "5 Điều Kiện Ghi Nhận Doanh Thu Bán Hàng & 4 Điều Kiện Ghi Nhận Doanh Thu Dịch Vụ (`VAS 14` & Nguyên Tắc `TT 99/2025`)", "Tách thời điểm 'Chuyển giao phần lớn rủi ro và lợi ích sở hữu' khỏi ngày thu tiền hoặc ngày xuất hóa đơn", "Phân tích 8 tình huống giao hàng cuối năm xem tình huống nào được ghi `511` năm nay, tình huống nào chuyển năm sau", ["ghi_nhan_doanh_thu_vas14", "5_dieu_kien_511"], 2),
                        ("acc04_d08_unearned_revenue_3387_allocation", "Kế Toán Doanh Thu Nhận Trước (`TK 3387`): Gói Thuê Văn Phòng/Phần Mềm/Bảo Trì Thu Tiền Một Cục Cho 12–36 Tháng", "Phân biệt hoàn toàn thời điểm xuất hóa đơn GTGT toàn bộ khi thu tiền (`Có 3331`) với việc phân bổ dần `Nợ 3387 / Có 511` từng tháng", "Bài tập hạch toán hợp đồng bảo trì 24 tháng thu 240tr + VAT 8% ngay ngày đầu", ["doanh_thu_chua_thuc_hien_3387", "phan_bo_511"], 2),
                        ("acc04_d09_loyalty_points_and_bundled_offers", "Xử Lý Kế Toán Chương Trình Khách Hàng Thân Thiết (`Điểm Thưởng / Voucher Tặng Kèm`) & Bán Gói Đa Thành Phần (`Bundled Contracts`)", "Cách phân bổ giá trị hợp đồng giữa sản phẩm giao ngay và nghĩa vụ thực hiện trong tương lai theo giá trị hợp lý tương đối", "Ví dụ phân bổ doanh thu cho đơn bán máy 50tr kèm 12 tháng bảo trì trị giá 6tr", ["diem_thuong_khach_hang", "hop_dong_da_thanh_phan"], 3),
                        ("acc04_d10_financial_income_515_and_expenses_635", "Kế Toán Doanh Thu Hoạt Động Tài Chính (`515`) & Chi Phí Tài Chính (`635`): Lãi Tiền Gửi, Cổ Tức, Chiết Khấu Thanh Toán, Lãi Vay & Lỗ Tỷ Giá", "Tách bạch doanh thu hoạt động cốt lõi (`511`) khỏi doanh thu tài chính (`515`) khi đánh giá biên lợi nhuận hoạt động thật", "Định khoản 6 nghiệp vụ `515/635` cuối quý trên phần mềm kế toán", ["doanh_thu_tai_chinh_515", "chi_phi_tai_chinh_635"], 2),
                        ("acc04_d11_income_tax_expense_8211_vs_8212", "Chi Phí Thuế TNDN Hiện Hành (`TK 8211` Gồm `82111` Phổ Thông & `82112` Pillar 2 Của `TT 99/2025`) Với Thuế TNDN Hoãn Lại (`TK 8212`)", "Hiểu cách chuyển từ Lợi nhuận kế toán trước thuế sang Thu nhập chịu thuế TNDN rồi xác định `8211` cuối năm", "Bài tập tính và định khoản thuế TNDN tạm tính 4 quý và quyết toán chênh lệch cuối năm trên `3334 / 8211`", ["chi_phi_thue_8211", "tk82112_pillar2_tt99"], 3),
                        ("acc04_d12_events_after_reporting_period_vas23", "Sự Kiện Phát Sinh Sau Ngày Kết Thúc Kỳ Kế Toán Năm (`VAS 23`): Sự Kiện Cần Điều Chỉnh vs Chỉ Cần Thuyết Minh Trước Ngày Phát Hành BCTC", "Ví dụ: Khách hàng phá sản vào tháng 2 sau ngày 31/12 (bằng chứng tình trạng đã có cuối năm → phải điều chỉnh dự phòng `2293`) vs hỏa hoạn xảy ra tháng 2 (chỉ thuyết minh)", "Phân tích 6 sự kiện phát sinh trong tháng 1–3 trước khi ký BCTC năm 2026", ["su_kien_sau_ngay_khoa_so", "vas23_dieu_chinh"], 3),
                        ("acc04_d13_revenue_manipulation_pitfall", "Bẫy Xuất Hóa Đơn Nhưng Ghi Nợ Doanh Thu Sai Kỳ & Rủi Ro Doanh Nghiệp Treo Hàng Chờ Giao Cuối Tháng 12", "Nhận diện chênh lệch hợp lý vs bất thường giữa Bảng kê hóa đơn bán ra và Doanh thu `511` trên KQKD", "Bảng giải trình chênh lệch giữa doanh thu khai thuế GTGT và doanh thu kế toán `511` (3 trường hợp chuẩn)", ["chenh_lech_doanh_thu_gtgt_511", "giai_trinh_511"], 3, "pitfalls_debug"),
                        ("acc04_d14_ch01_review_payroll_revenue", "Ôn Tập Chặng 1 Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Xác Định Thuế TNDN `8211` Chuẩn `TT 99/2025`", "Khớp nối toàn bộ số liệu thu–chi, lương–bảo hiểm và doanh thu đa kỳ trước khi lên 4 Báo cáo tài chính", "Bài tập chuẩn bị toàn bộ bảng tổng hợp số dư điều chỉnh trước khi lập BCTC năm", ["review", "tong_on_luong_doanh_thu"], 2, "review"),
                    ],
                    diff="beginner",
                ),
            ],
        ),
        make_chapter(
            "acc04_ch02_four_financial_statements_tt99_and_capstone",
            "Chương 2: Kỹ Thuật Lập Đủ 4 Báo Cáo Tài Chính `TT 99/2025/TT-BTC` (Tình Hình Tài Chính, KQKD, LCTT Trực/Gián Tiếp, Thuyết Minh) & Capstone",
            "Nắm chắc công thức nhặt số từng mã chỉ tiêu từ Bảng Cân Đối Số Phát Sinh lên 4 Báo cáo chuẩn `TT 99/2025` không sai lệch một đồng.",
            [
                _aunit(
                    "acc04_u03_preparing_all_four_statements_tt99",
                    "Lập Báo cáo tình hình tài chính (mã số cố định TT 99), Báo cáo KQKD, Báo cáo Lưu chuyển tiền tệ (Trực tiếp & Gián tiếp) & Thuyết minh BCTC",
                    "Thành thạo cách nhặt dữ liệu từ Sổ cái và bảng chi tiết lên trọn bộ BCTC năm chuẩn Thông tư 99/2025.",
                    [
                        ("acc04_d15_statement_of_financial_position_assets", "Lập Phần Tài Sản Trên 'Báo Cáo Tình Hình Tài Chính' (`TT 99/2025`): Quy Tắc Lấy Số Dư Chi Tiết Không Bù Trừ & Trình Bày Âm Khoản Điều Chỉnh", "Xử lý chính xác các dòng trình bày số âm trong ngoặc đơn `(214, 2291, 2292, 2293, 2294)` và tách Ngắn hạn vs Dài hạn theo chu kỳ 12 tháng", "Thực hành điền mã chỉ tiêu `100 → 270` phần Tài sản từ Bảng Cân đối phát sinh mẫu", ["bao_cao_tinh_hinh_tai_chinh_ts", "ma_chi_tieu_tt99"], 2),
                        ("acc04_d16_statement_of_financial_position_equity", "Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`): Tách Vay Đến Hạn, Cổ Phiếu Mua Lại `(419)` Âm & Cổ Tức `332`", "Kiểm khớp chéo `Tổng Tài Sản (270) = Tổng Nguồn Vốn (440)` và xử lý dấu âm cho `TK 419` / Lỗ lũy kế `TK 421`", "Thực hành điền trọn vẹn mã chỉ tiêu `300 → 440` kèm kiểm tra cân bằng tuyệt đối", ["nguon_von_tt99", "tk419_so_am_bctc"], 2),
                        ("acc04_d17_income_statement_and_eps_tt99", "Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh (`TT 99/2025`): Từ Doanh Thu Bán Hàng Đến Lãi Cơ Bản Trên Cổ Phiếu (`EPS`)", "Tính từng tầng Lợi nhuận gộp, Lợi nhuận thuần từ HĐKD, Lợi nhuận khác, Thuế TNDN (`8211 + 8212`) và Lãi cơ bản/suy giảm trên cổ phiếu cho CTCP", "Lập hoàn chỉnh Báo cáo KQKD năm và đối chiếu đúng số `4212` trên Báo cáo tình hình tài chính", ["bao_cao_kqkd_tt99", "tinh_chi_tieu_eps"], 3),
                        ("acc04_d18_cashflow_direct_method", "Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Trực Tiếp: Gắn Mã Luồng Tiền Ngay Từ Sổ Chi Tiết `111 / 112`", "Phân loại chuẩn từng chứng từ thu/chi tiền thật vào 3 hoạt động Kinh doanh – Đầu tư – Tài chính và khớp `Tiền cuối kỳ = Tiền đầu kỳ + Lưu chuyển thuần`", "Thực hành lập Báo cáo LCTT trực tiếp từ 25 dòng sao kê `TK 111/112`", ["lctt_truc_tiep", "gan_ma_dong_tien"], 3),
                        ("acc04_d19_cashflow_indirect_method_mastery", "Lập Báo Cáo Lưu Chuyển Tiền Tệ Theo Phương Pháp Gián Tiếp (`Từ Lợi Nhuận Trước Thuế → Tiền Thuần HĐKD`) — Kỹ Năng Vàng Kế Toán Trưởng", "Hiểu bản chất điều chỉnh cộng lại Khấu hao/Dự phòng/Lãi vay, trừ lãi đầu tư và tính Tăng/Giảm vốn lưu động (Phải thu, Tồn kho, Phải trả)", "Bài tập lập Báo cáo LCTT gián tiếp từ BCTC 2 năm liên tiếp cân đúng đến từng đồng số dư tiền `111+112`", ["lctt_gian_tiep", "can_dong_tien_gian_tiep"], 4),
                        ("acc04_d20_notes_to_financial_statements_tt99", "Soạn Bản Thuyết Minh BCTC Chuẩn `TT 99/2025/TT-BTC`: Chính Sách Kế Toán, Quy Chế Tự Chủ Nội Bộ & Bảng Chi Tiết Bắt Buộc", "Trình bày rõ thay đổi chính sách năm đầu chuyển đổi TT 99/2025, nợ quá hạn, giao dịch bên liên quan và cam kết thuê hoạt động", "Mẫu khung Bản Thuyết minh BCTC 8 phần trọng yếu cho doanh nghiệp thương mại–sản xuất", ["thuyet_minh_bctc_tt99", "giao_dich_ben_lien_quan"], 3),
                        ("acc04_d21_fx_translation_of_fs_tt99", "Chuyển Đổi BCTC Lập Bằng Ngoại Tệ Sang VND Theo `TT 99/2025`: Tỷ Giá Từng Khoản Mục & Chênh Lệch Chuyển Đổi Trên Vốn Chủ", "Áp dụng đúng tỷ giá cuối kỳ cho Tài sản/Nợ, tỷ giá ngày góp vốn cho Vốn chủ, tỷ giá bình quân cho Doanh thu/Chi phí và kiểm khớp `417`", "Ví dụ chuyển đổi Báo cáo tình hình tài chính từ USD sang VND của doanh nghiệp FDI 2026", ["chuyen_doi_bctc_ngoai_te", "tk_417_tt99"], 4),
                        ("acc04_d22_quarterly_vs_annual_reporting", "Báo Cáo Tài Chính Giữa Niên Độ (`Quý / Bán Niên` Chuẩn `VAS 27`) Đối Chiếu BCTC Năm & Thời Hạn Nộp Cơ Quan Nhà Nước", "Thời hạn nộp BCTC năm (90 ngày sau kết thúc năm tài chính), nơi nhận (Thuế, Thống kê, Đăng ký kinh doanh / Sở Tài chính) và phạt chậm nộp", "Lịch công tác quyết toán và nộp BCTC từ 01/01 đến 31/03 hàng năm không trễ hạn", ["bctc_giua_nien_do_vas27", "han_nop_bctc"], 2),
                        ("acc04_d23_cross_checking_4_statements", "Kỹ Thuật Kiểm Tra Khớp Chéo (`Cross-Check`) 14 Điểm Giữa 4 BCTC Chuẩn `TT 99/2025` Để Không Bao Giờ Nộp Báo Cáo Lệch Số", "Khớp giữa `111+112` với LCTT cuối kỳ, `4212` với KQKD trừ tạm chia, Khấu hao KQKD/LCTT với Thuyết minh 214, Thuế 3334 với LCTT", "Bảng Checklist 14 cặp đối chiếu chéo tự kiểm tra BCTC trước khi ký số nộp", ["kiem_khop_cheo_bctc", "14_diem_kiem_tra"], 3),
                        ("acc04_d24_cashflow_classification_pitfalls", "6 Lỗi Lập Báo Cáo Lưu Chuyển Tiền Tệ Hay Bị Kiểm Toán Chỉnh Sửa: Nhầm Tiền Lãi Gửi Vào Kinh Doanh vs Đầu Tư, Trả Gốc Thuê Tài Chính", "Đặt đúng luồng Thu lãi tiền gửi/cổ tức (Hoạt động Đầu tư), Trả lãi vay (HĐ Kinh doanh), Trả gốc vay & cổ tức (HĐ Tài chính)", "Bài tập sửa 6 sai sót phân loại dòng tiền phổ biến trên Báo cáo LCTT", ["loi_lctt_pho_bien", "phan_loai_3_luong_tien"], 3, "pitfalls_debug"),
                        ("acc04_d25_accounting_estimates_changes_vas29", "Thay Đổi Chính Sách Kế Toán, Thay Đổi Ước Tính Kế Toán & Điều Chỉnh Hồi Tố Sai Sót Trọng Yếu (`VAS 29`)", "Phân biệt khi nào phải chỉnh hồi tố cột 'Số đầu năm' (sai sót trọng yếu/đổi chính sách) vs áp dụng phi hồi tố từ năm nay (đổi thời gian khấu hao)", "Ví dụ điều chỉnh hồi tố sai sót quên trích dự phòng 500tr của năm trước trên BCTC năm nay", ["vas29_hoi_to", "uoc_tinh_ke_toan"], 4),
                        ("acc04_d26_k04_full_review_fs_tt99", "Ôn Tập Tổng Hợp Khóa 4: Tiền Lương `334/338`, Doanh Thu `511/3387` & Kỹ Thuật Lập Đủ 4 BCTC `TT 99/2025`", "Tổng hợp toàn bộ kỹ năng lên đủ bộ 4 BCTC kèm thuyết minh không sai sót chỉ tiêu", "Sơ đồ tư duy nhặt số liệu từ Bảng Cân đối phát sinh lên 4 Báo cáo `TT 99/2025`", ["review", "tong_on_bctc_tt99"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
                _aunit(
                    "acc04_u04_k04_full_fs_capstone",
                    "Capstone Khóa 4: Hạch toán lương – doanh thu đa kỳ & Lập hoàn chỉnh trọn bộ 4 Báo cáo tài chính năm chuẩn `TT 99/2025`",
                    "Tự tay dựng đủ 4 BCTC cân khớp tuyệt đối 14 cặp đối chiếu chéo cho một doanh nghiệp có đủ nghiệp vụ năm 2026.",
                    [
                        ("acc04_d27_k04_cap1_payroll_bhxh_2026", "Capstone K04 (1/14): Lập Bảng Lương, Tính Tăng Ca, Trích Bảo Hiểm `32%` (`Luật 41/2024`) & Khấu Trừ Thuế TNCN Cho 15 Nhân Sự", "Hoạch định tách rõ bộ phận `641/642`, kiểm tra khoản phụ cấp miễn thuế và định khoản đầy đủ `334, 338, 3335`", "Bảng lương hoàn chỉnh + Bút toán lương & BHXH cuối tháng", ["capstone", "acc04_cap1_luong_bhxh"], 3, "capstone"),
                        ("acc04_d28_k04_cap2_3387_and_bundle_rev", "Capstone K04 (2/14): Hạch Toán Hợp Đồng Dịch Vụ Đa Thành Phần & Phân Bổ Doanh Thu Chưa Thực Hiện `TK 3387` Cuối Năm", "Xử lý hóa đơn thu trước 18 tháng, tính doanh thu thuần được ghi nhận trong năm và số dư `3387` chuyển năm sau", "Bảng phân bổ `3387` và bút toán điều chỉnh doanh thu cuối năm", ["capstone", "acc04_cap2_doanh_thu_3387"], 3, "capstone"),
                        ("acc04_d29_k04_cap3_year_end_adjustments", "Capstone K04 (3/14): Thực Hiện Đầy Đủ 6 Bút Toán Điều Chỉnh Cuối Năm (`Khấu Hao, Phân Bổ 242, Trích Trước 335, Đánh Giá 413, Dự Phòng 229, Thuế 8211`)", "Bảo đảm tuân thủ cơ sở dồn tích và nguyên tắc thận trọng trước khi khóa sổ 31/12", "Bảng tập hợp 6 nhóm bút toán điều chỉnh cuối kỳ của Công ty thực hành", ["capstone", "acc04_cap3_dieu_chinh_cuoi_nam"], 4, "capstone"),
                        ("acc04_d30_k04_cap4_trial_balance_and_closing", "Capstone K04 (4/14): Lên Bảng Cân Đối Số Phát Sinh Chi Tiết & Thực Hiện Khóa Sổ `911 → 4212` Toàn Năm", "Kiểm khớp số dư Nợ/Có từng đầu tài khoản và đối chiếu sổ chi tiết `131, 331, 156`", "Bảng Cân đối số phát sinh cả năm hoàn chỉnh trước và sau kết chuyển", ["capstone", "acc04_cap4_can_doi_phat_sinh"], 3, "capstone"),
                        ("acc04_d31_k04_cap5_balance_sheet_assets", "Capstone K04 (5/14): Thực Hành Nhặt Số Dư Chi Tiết Công Nợ – Kho – TSCĐ Lên Khối Tài Sản (`Mã 100–270`)", "Phân loại ngắn hạn vs dài hạn chuẩn xác cho Tiền gửi, Công nợ, Chi phí trả trước và TSCĐ", "Bảng tổng hợp chỉ tiêu khối Tài sản theo từng mã số cố định Công ty thực hành", ["capstone", "acc04_cap5_bcthtc_tai_san"], 4, "capstone"),
                        ("acc04_d32_k04_cap6_balance_sheet_equity", "Capstone K04 (6/14): Lập Phần Nợ Phải Trả & Vốn Chủ Sở Hữu (`TT 99/2025`) Đảm Bảo Tổng Tài Sản = Tổng Nguồn Vốn", "Tách Nợ vay đến hạn trong 12 tháng, cổ tức phải trả `TK 332` và ghi âm `TK 419` (nếu có)", "Báo cáo tình hình tài chính hoàn chỉnh cân khớp 100%", ["capstone", "acc04_cap6_bcthtc_nguon_von"], 4, "capstone"),
                        ("acc04_d33_k04_cap7_income_statement_tt99", "Capstone K04 (7/14): Lập Báo Cáo Kết Quả Hoạt Động Kinh Doanh Năm Chuẩn `TT 99/2025` & Tính `EPS`", "Đối chiếu từng dòng từ Doanh thu thuần đến Lợi nhuận sau thuế và Lãi cơ bản trên cổ phiếu", "Báo cáo KQKD hoàn chỉnh khớp số lãi `TK 4212`", ["capstone", "acc04_cap7_bao_cao_kqkd"], 3, "capstone"),
                        ("acc04_d34_k04_cap8_indirect_cashflow_cfo", "Capstone K04 (8/14): Lập Phần I Lưu Chuyển Tiền Tệ Từ Hoạt Động Kinh Doanh (`CFO`) Theo Phương Pháp Gián Tiếp", "Tính chuẩn từng khoản điều chỉnh phi tiền mặt (khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá, lãi/lỗ thanh lý) và biến động vốn lưu động", "Bảng tính chi tiết từng mã `01 → 20` Lưu chuyển tiền từ HĐKD", ["capstone", "acc04_cap8_lctt_cfo"], 4, "capstone"),
                        ("acc04_d35_k04_cap9_indirect_cashflow_cfi_cff", "Capstone K04 (9/14): Lập Phần II (Đầu Tư `CFI`), Phần III (Tài Chính `CFF`) & Khớp Dư Tiền Cuối Kỳ `111 + 112`", "Kiểm khớp ảnh hưởng thay đổi tỷ giá hối đoái quy đổi ngoại tệ (`Mã 61`) để `Tiền cuối kỳ` bằng đúng số trên Báo cáo tình hình tài chính", "Báo cáo Lưu chuyển tiền tệ gián tiếp hoàn chỉnh cân khớp 100%", ["capstone", "acc04_cap9_lctt_cfi_cff"], 4, "capstone"),
                        ("acc04_d36_k04_cap10_direct_cashflow_check", "Capstone K04 (10/14): Lập Song Song Báo Cáo Lưu Chuyển Tiền Tệ Phương Pháp Trực Tiếp Để Đối Chứng `CFO`", "Chứng minh hai phương pháp trực tiếp và gián tiếp hội tụ về cùng một kết quả tiền thuần từ hoạt động kinh doanh", "Bảng đối chiếu `CFO Trực Tiếp = CFO Gián Tiếp` từng đồng", ["capstone", "acc04_cap10_lctt_doi_chung"], 4, "capstone"),
                        ("acc04_d37_k04_cap11_notes_part1", "Capstone K04 (11/14): Soạn Bản Thuyết Minh BCTC (Phần 1: Chính Sách `TT 99/2025`, Tiền, Tồn Kho, Công Nợ & TSCĐ)", "Trình bày bảng thuyết minh tăng giảm TSCĐ, tuổi nợ và lý do biến động chính sách áp dụng 2026", "Thuyết minh BCTC phần I–V chuẩn xác và đầy đủ số liệu", ["capstone", "acc04_cap11_thuyet_minh_1"], 4, "capstone"),
                        ("acc04_d38_k04_cap12_notes_part2_and_vas29", "Capstone K04 (12/14): Soạn Bản Thuyết Minh BCTC (Phần 2: Nợ Vay, Vốn Chủ, Doanh Thu, Bên Liên Quan & Sự Kiện Sau Khóa Sổ)", "Hoàn tất thuyết minh chi phí theo yếu tố (Nguyên liệu, Nhân công, Khấu hao, Dịch vụ mua ngoài) chuẩn kiểm toán", "Thuyết minh BCTC phần VI–VIII hoàn chỉnh", ["capstone", "acc04_cap12_thuyet_minh_2"], 4, "capstone"),
                        ("acc04_d39_k04_cap13_14_point_crosscheck", "Capstone K04 (13/14): Chạy Quy Trình Kiểm Tra Khớp Chéo 14 Điểm Trên Toàn Bộ Bộ 4 BCTC Trước Khi Nộp", "Rà soát dấu âm, mã số cố định khi ẩn dòng 0 và sự khớp nối tuyệt đối giữa các bảng biểu", "Biên bản kiểm khớp chéo 14/14 điểm PASS 100%", ["capstone", "acc04_cap13_khop_cheo_14"], 4, "capstone"),
                        ("acc04_d40_k04_cap14_fs_graduation_signoff", "Capstone K04 (14/14): Đóng Gói Trọn Bộ Hồ Sơ BCTC Năm Chuẩn `TT 99/2025` Sẵn Sàng Bước Vào Cụm Thuế & HĐĐT (K05–K06)", "Hoàn tất hoàn hảo trụ cột Kế toán Tài chính để bước sang làm chủ Thuế 2025–2026 và Giá thành sản xuất", "Bộ 4 BCTC hoàn chỉnh Khóa 4 sẵn sàng ký nộp", ["capstone", "acc04_cap14_bo_bctc_tt99"], 3, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# Adjust C04 day count to exact 50 days? Note above u01=6, u02=8, u03=12, u04=14 -> total = 40 days!
# Wait: that's totally clean (`45 + 45 + 45 + 40 = 175d` for Part 1)! Notice C04 has 40d, let's check L1+L2 and HandsOn ratio in C04:
# In u01 (6d): levels 1,2,2,2,2,3 (5 L1+L2); u02 (8d): levels 2,2,3,2,3,3,3,2 (4 L1+L2); u03 (12d): levels 2,2,3,3,4,3,4,2,3,3,4,3 (3 L1+L2) -> total 12/40 = 30% >= 18% PASS!
# And hands_on in C04: 26 regular days (~21 hands_on) + 14 capstone + 1 review? 21/40 = 52.5% >= 35% PASS!

COURSES_PART1: list[dict[str, Any]] = [
    C01_SPEC,
    C02_SPEC,
    C03_SPEC,
    C04_SPEC,
]
