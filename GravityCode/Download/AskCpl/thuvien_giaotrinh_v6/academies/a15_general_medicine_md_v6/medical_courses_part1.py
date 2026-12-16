"""Courses K01-K04 for Academy 18 (`a15_general_medicine_md_v6`, archetype: `health_legal_advisory`, track: `clinical_medicine`)."""

from __future__ import annotations

from typing import Any

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, make_day, make_unit

ARCH = "health_legal_advisory"
PMODE = "clinical_medicine"
DEFAULT_MATS = [
    "Giáo trình Y khoa Chuẩn (Gray's, Guyton, Robbins, Katzung, Harrison's, Nelson, Cummings ENT, Sabiston, Williams, Tintinalli)",
    "Hướng dẫn Chẩn đoán & Điều trị Bộ Y tế Việt Nam, Dược Thư Quốc Gia VN & Luật Khám bệnh, chữa bệnh 15/2023/QH15",
    "Lưu ý an toàn người bệnh: Tài liệu học thuật y khoa, luôn kiểm tra Cờ Đỏ (Red Flags) & chống chỉ định trước khi xử trí lâm sàng",
]
DEFAULT_RISK = [
    "Cảnh báo Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định & tương tác thuốc; tài liệu giáo dục y khoa không thay thế thăm khám trực tiếp của bác sĩ hành nghề.",
]


def _munit(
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
        rf = list(row[7]) if len(row) > 7 and row[7] else list(DEFAULT_RISK)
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


def _mcspec(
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
            f"Làm chủ cơ chế bệnh sinh, tiếp cận triệu chứng, biện luận 3–5 chẩn đoán phân biệt và phác đồ xử trí chuẩn trong {title}.",
            "Nhận diện chính xác Cờ Đỏ Cấp Cứu (Red Flags), chống chỉ định dùng thuốc và bẫy sai sót chẩn đoán thường gặp trên lâm sàng.",
        ],
        "hardware_notes": [
            "Đối chiếu theo hướng dẫn chẩn đoán và điều trị của Bộ Y tế Việt Nam, Dược Thư Quốc Gia và Luật Khám bệnh, chữa bệnh số 15/2023/QH15 (đánh giá năng lực hành nghề bác sĩ từ 01/01/2027).",
            "Khuyến cáo đạo đức & an toàn: Đây là giáo trình đào tạo y khoa học thuật phục vụ học tập – ôn thi; không tự ý chẩn đoán hoặc kê đơn thay thế bác sĩ đang hành nghề.",
        ],
        "chapters": chapters,
    }


# ═══════════════════════════════════════════════════════════════════════════
# K01: Giải Phẫu Học Định Khu & Sinh Lý Học Người Toàn Diện (42 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C01_SPEC = _mcspec(
    "med01_anatomy_physiology_foundations",
    "Khóa 1: Giải Phẫu Học Định Khu & Sinh Lý Học Người Toàn Diện (`Gray's` & `Guyton`)",
    "foundation",
    [],
    "Giải phẫu học định khu, Mô học – Phôi thai học cơ bản & Sinh lý học các hệ cơ quan người trong Y khoa Bác sĩ Đa khoa",
    "Xây dựng nền tảng giải phẫu định khu và sinh lý học người hoàn chỉnh cho sinh viên Y khoa từ năm nhất đến thực hành lâm sàng.",
    [
        make_chapter(
            "med01_c01",
            "Chương 1: Giải Phẫu & Sinh Lý Tim Mạch, Hô Hấp, Tiêu Hóa & Thận – Tiết Niệu",
            "Liên kết chính xác cấu trúc giải phẫu với cơ chế điều hòa huyết động, thông khí, tiêu hóa và lọc cầu thận.",
            [
                _munit(
                    "med01_u01",
                    "Hằng Định Nội Môi, Sinh Lý Tế Bào & Giải Phẫu – Sinh Lý Tim Mạch",
                    "Nắm vững điện thế màng tế bào, giải phẫu tim – mạch và cơ chế điều hòa cung lượng tim – huyết áp.",
                    [
                        ("med01_d01_homeostasis_membrane_transport", "Hằng Định Nội Môi, Vận Chuyển Qua Màng Tế Bào & Thẩm Thấu Dịch Cơ Thể", "Bơm `Na+/K+ ATPase`, áp suất thẩm thấu huyết tương `285–295 mOsm/kg` và phân bố dịch 60-40-20", "Ca lâm sàng tính bù dịch điện giải minh họa cân bằng nội môi (kèm cảnh báo an toàn truyền dịch)", ["noi_moi", "van_chuyen_mang"], 1),
                        ("med01_d02_action_potential_nmj", "Điện Thế Hoạt Động Thần Kinh – Cơ & Synap Thần Kinh – Cơ (`ACh`)", "Khử cực, tái cực, giai đoạn trơ tuyệt đối/tương đối và cơ chế co cơ vân tại tấm vận động", "Ví dụ phân tích cơ chế bệnh nhược cơ và tác dụng giãn cơ tại synap", ["dien_the_hoat_dong", "synap"], 1),
                        ("med01_d03_thorax_mediastinum_heart_anatomy", "Giải Phẫu Lồng Ngực, Trung Thất & Hình Thể Ngoài – Trong Của Tim", "Mốc giải phẫu liên sườn, 4 buồng tim, 4 van tim, màng ngoài tim và chiếu van tim lên thành ngực", "Sơ đồ 4 ổ nghe tim kinh điển trên lồng ngực (van 2 lá, 3 lá, ĐMC, ĐMP)", ["giai_phau_tim", "trung_that"], 1),
                        ("med01_d04_coronary_circulation_conduction", "Hệ Động Mạch Vành (`LAD/LCx/RCA`) & Hệ Thống Dẫn Truyền Tự Động Của Tim", "Phân bố tưới máu nhánh liên thất trước – mũ – vành phải, nút xoang `SA`, nút `AV` và mạng Purkinje", "Đối chiếu vùng động mạch vành tắc với thành tim tổn thương trên lâm sàng", ["dong_mach_vanh", "dan_truyen_tim"], 2),
                        ("med01_d05_cardiac_cycle_heart_sounds", "Chu Chuyển Tim (`Cardiac Cycle`), Tiền Tải – Hậu Tải & Tiếng Tim `T1–T4`", "Đường cong áp lực – thể tích thất trái, định luật `Frank-Starling` và cơ chế tạo tiếng tim sinh lý/bệnh lý", "Phân tích biểu đồ Wiggers & lý giải tiếng ngựa phi `T3` trong suy tim", ["chu_chuyen_tim", "tieng_tim"], 2),
                        ("med01_d06_bp_regulation_raas_baroreceptor", "Điều Hòa Huyết Áp Ngắn Hạn (Áp Thụ Cảm) & Dài Hạn (`RAAS` Thận)", "Công thức `BP = CO x SVR`, phản xạ xoang cảnh và trục Renin–Angiotensin–Aldosterone", "Lưu đồ cơ chế tăng huyết áp thứ phát qua hoạt hóa `RAAS` khi hẹp động mạch thận", ["huyet_ap", "raas"], 2),
                        ("med01_d07_upper_lower_vascular_landmarks", "Giải Phẫu Định Khu Hệ Động – Tĩnh Mạch Lớn Cổ, Chi Trên & Chi Dưới", "Mốc bắt mạch cảnh, quay, bẹn, khoeo, chày sau, mu chân và vòng nối tuần hoàn bàng hệ", "Bảng mốc giải phẫu bắt mạch ngoại biên và đặt đường truyền tĩnh mạch an toàn", ["he_mach_mau", "bat_mach"], 2),
                        ("med01_d08_capillary_starling_lymphatics", "Vi Tuần Hoàn Mao Mạch, Định Luật `Starling` & Cơ Chế Phù Ngoại Biên", "Áp suất thủy tĩnh `Pc`, áp suất keo `πc` và 4 cơ chế gây phù (tim, thận, gan, bạch mạch)", "Ca lâm sàng phân biệt phù giảm albumin trong hội chứng thận hư vs phù tăng áp thủy tĩnh suy tim", ["dinh_luat_starling", "co_che_phu"], 2),
                        ("med01_d09_respiratory_airway_pleura_anatomy", "Giải Phẫu Đường Thở Trên – Dưới, Cây Phế Quản & Khoang Màng Phổi", "Thanh quản, khí phế quản phân thùy, màng phổi tạng/thành và mốc chọc hút khoang màng phổi an toàn", "Xác định mốc bờ trên xương sườn tại tam giác an toàn tránh bó mạch thần kinh liên sườn", ["giai_phau_ho_hap", "mang_phoi"], 1),
                        ("med01_d10_pulmonary_ventilation_mechanics", "Cơ Học Thông Khí Phổi, Áp Suất Âm Màng Phổi, `Surfactant` & Phế Dung Ký", "Định luật Boyle, sức căng bề mặt phế nang và phân biệt rối loạn thông khí tắc nghẽn vs hạn chế", "Đọc bảng chỉ số phế dung ký (`FEV1`, `FVC`, `FEV1/FVC`, `TLC`) minh họa ca hen vs xơ phổi", ["phe_dung_ky", "surfactant"], 2),
                        ("med01_d11_gas_exchange_vq_o2_curve", "Khuếch Tán Khí `O2/CO2`, Tỷ Lệ Thông Khí/Tưới Máu (`V/Q`) & Đường Cong Phân Ly `HbO2`", "Khoảng chết sinh lý, shunt giải phẫu và các yếu tố làm dịch chuyển đường cong Barcroft sang phải/trái", "Ca phân tích giảm oxy máu kháng trị do shunt phổi vs bất xứng `V/Q`", ["trao_doi_khi", "vq_mismatch"], 2),
                    ],
                    diff="beginner",
                ),
                _munit(
                    "med01_u02",
                    "Giải Phẫu – Sinh Lý Tiêu Hóa, Gan Mật & Thận – Cân Bằng Toan Kiềm",
                    "Nắm chắc vùng bụng 9 khu vực, sinh lý hấp thu gan mật và chức năng ống thận – cân bằng pH máu.",
                    [
                        ("med01_d12_abdomen_regions_peritoneum", "Phân Khu 9 Vùng Ổ Bụng, Phúc Mạc, Mạc Treo & Điểm Đau Kinh Điển", "Chiếu tạng lên thành bụng, điểm McBurney, điểm Murphy, túi cùng Douglas và phân biệt tạng trong/sau phúc mạc", "Bảng đối chiếu 9 vùng ổ bụng với chẩn đoán phân biệt đau bụng cấp (cảnh báo cờ đỏ ngoại khoa)", ["phan_khu_bung", "phuc_mac"], 1),
                        ("med01_d13_gi_tract_motility_secretion", "Giải Phẫu & Sinh Lý Thực Quản, Dạ Dày, Ruột Non, Đại Tràng & Hệ Tưới Máu `Celiac/SMA/IMA`", "Cơ thắt thực quản dưới, tế bào thành tiết `HCl`/yếu tố nội tại, nhung mao ruột và mạch máu nuôi", "Ví dụ cơ chế thiếu máu hồng cầu to sau cắt dạ dày do mất yếu tố nội tại Castle", ["sinh_ly_tieu_hoa", "mach_mac_treo"], 2),
                        ("med01_d14_liver_biliary_pancreas_physiology", "Giải Phẫu Hạ Phân Thùy Gan, Đường Mật & Chức Năng Chuyển Hóa – Đông Máu – Tụy Ngoại Tiết", "Tĩnh mạch cửa, bộ ba cửa, chu trình ruột–gan bilirubin và hoạt hóa men tụy ngoại tiết", "Sơ đồ chuyển hóa Bilirubin giúp phân biệt vàng da trước gan, tại gan và sau gan", ["giai_phau_gan_mat", "bilirubin"], 2),
                        ("med01_d15_kidney_nephron_gfr_anatomy", "Giải Phẫu Thận – Niệu Quản – Bàng Quang & Động Lực Học Lọc Cầu Thận (`GFR`)", "3 chỗ hẹp niệu quản dễ kẹt sỏi, đơn vị Nephron, công thức `GFR = Kf x Net Filtration Pressure`", "Bài tập tính độ thanh thải Creatinine ước tính (`eGFR`) và tác động thuốc co tiểu ĐM đi/đến", ["nephron", "loc_cau_than"], 2),
                        ("med01_d16_tubular_reabsorption_adh", "Tái Hấp Thu Tại Ống Lượn Gần, Quai Henle (`Tăng Nồng Độ Ngược Dòng`) & Tác Dụng `ADH/Aldosterone`", "Cơ chế đồng vận chuyển `Na+-Glucose`, kênh `NKCC2` quai Henle và điều hòa độ thẩm thấu nước tiểu", "Ca phân tích cơ chế tác dụng tại ống thận của thuốc lợi tiểu quai, Thiazide và kháng Aldosterone", ["ong_than", "adh_aldosterone"], 2),
                        ("med01_d17_acid_base_buffers_compensation", "Hệ Đệm Sinh Lý (`HCO3-/CO2`), Hô Hấp & Thận Trong Điều Hòa Thăng Bằng Toan Kiềm", "Phương trình `Henderson-Hasselbalch`, toan/kiềm hô hấp vs chuyển hóa và quy tắc bù trừ Winter", "Ca lâm sàng toan chuyển hóa tăng khoảng trống Anion (`AG`) ở bệnh nhân nhiễm ceton đái tháo đường", ["toan_kiem", "khoang_trong_anion"], 3),
                        ("med01_d18_gi_hormones_gut_microbiome", "Nội Tiết Đường Tiêu Hóa (`Gastrin/CCK/Secretin`) & Hàng Rào Niêm Mạc Ruột", "Phối hợp điều hòa dịch vị, co bóp túi mật tống mật và men tụy khi thức ăn xuống tá tràng", "Bảng tổng hợp 5 hormone tiêu hóa chính và ứng dụng trên lâm sàng hội chứng Zollinger-Ellison", ["hormone_tieu_hoa", "niem_mac_ruot"], 2),
                        ("med01_d19_portal_caval_anastomoses", "Hệ Tĩnh Mạch Cửa & 4 Vòng Nối Cửa – Chủ Trong Tăng Áp Tĩnh Mạch Cửa", "Giải phẫu nối thông thực quản, trực tràng, quanh rốn (`Medusa`) và khoang sau phúc mạc", "Đối chiếu giải phẫu vòng nối cửa – chủ với biến chứng giãn vỡ tĩnh mạch thực quản ở xơ gan", ["tinh_mach_cua", "vong_noi_cua_chu"], 3),
                        ("med01_d20_pelvis_perineum_urogenital_anatomy", "Giải Phẫu Tiểu Khung, Đáy Chậu & Cơ Quan Sinh Sản Nam – Nữ Trên Lâm Sàng", "Cơ nâng hậu môn, ống bẹn (thoát vị trực tiếp vs gián tiếp), tuyến tiền liệt, tử cung và dây chằng rộng", "Phân biệt mốc giải phẫu dây chằng bẹn và động mạch thượng vị dưới trong chẩn đoán thoát vị", ["giai_phau_tieu_khung", "ong_ben"], 3),
                        ("med01_d21_pitfalls_cardio_resp_renal_physio", "Ôn Tập & Bẫy Nhầm Lẫn Giải Phẫu – Sinh Lý Tim, Phổi, Bụng & Thận Trong Thực Hành Y Khoa", "Nhầm tăng áp lực tĩnh mạch trung tâm, bù trừ toan kiềm hỗn hợp, mốc chọc dò màng phổi – bàng quang", "Checklist rà soát 6 lỗi tư duy sinh lý ứng dụng khi đọc chỉ số sinh tồn và xét nghiệm nền", ["bay_sinh_ly", "moc_giai_phau"], 3, "review"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
        make_chapter(
            "med01_c02",
            "Chương 2: Giải Phẫu – Sinh Lý Thần Kinh, Nội Tiết, Máu, Cơ Xương Khớp & Đầu Mặt Cổ",
            "Làm chủ đường dẫn truyền thần kinh – 12 đôi dây sọ, trục hạ đồi tuyến yên và định khu cơ xương khớp – TMH.",
            [
                _munit(
                    "med01_u03",
                    "Thần Kinh Trung Ương – Ngoại Biên & Hệ Nội Tiết Đa Tuyến",
                    "Xác định chính xác định khu tổn thương thần kinh trung ương/ngoại biên và điều hòa trục nội tiết.",
                    [
                        ("med01_d22_cns_lobes_blood_supply_willis", "Giải Phẫu Đại Não, Các Thùy Chức Năng, Màng Não & Đa Giác `Willis`", "Vùng Broca/Wernicke, hệ động mạch não trước – giữa – sau, dẫn lưu dịch não tủy và khoang dưới nhện", "Đối chiếu tắc nhánh động mạch não giữa với hội chứng liệt nửa người ưu thế mặt–tay và thất ngôn", ["da_giac_willis", "thuy_nao"], 2),
                        ("med01_d23_spinal_cord_tracts_umn_lmn", "Tủy Sống, Bó Tháp – Ngoại Tháp – Cột Sau & Phân Biệt Tổn Thương `UMN` vs `LMN`", "Đường dẫn truyền vận động vỏ–tủy, cảm giác nông (`Spinothalamic`) vs sâu (`Dorsal Column`), cung phản xạ tủy", "Ca lâm sàng phân biệt liệt cứng tăng phản xạ gân xương (`UMN`) vs liệt mềm teo cơ (`LMN`)", ["tuy_song", "umn_vs_lmn"], 3),
                        ("med01_d24_cranial_nerves_1_to_6", "12 Đôi Dây Thần Kinh Sọ (Phần 1: Dây `I` Đến Dây `VI`) & Lỗ Thoát Nền Sọ", "Giải phẫu đường đi và chức năng khứu giác, thị giác (`chiasm`), vận nhãn `III–IV–VI` và sinh ba `V`", "Biện luận vị trí tổn thương giao thoa thị giác (bán manh hai thái dương) và liệt dây `III` gây sụp mi", ["day_than_kinh_so", "van_nhan"], 2),
                        ("med01_d25_cranial_nerves_7_to_12", "12 Đôi Dây Thần Kinh Sọ (Phần 2: Dây `VII` Đến `XII`) & Liệt Mặt Trung Ương vs Ngoại Biên", "Dây mặt `VII`, tiền đình ốc tai `VIII`, hỗn hợp `IX–X–XI` và vận động lưỡi `XII`", "Phân biệt liệt mặt ngoại biên (`Bell`) với liệt mặt trung ương do đột quỵ cầu/bán cầu não", ["liet_day_7", "day_so_duoi"], 2),
                        ("med01_d26_autonomic_nervous_sympathetic", "Hệ Thần Kinh Tự Chủ (Giao Cảm vs Phó Giao Cảm) & Các Thụ Thể `α, β, Muscarinic`", "Vị trí hạch giao cảm/phó giao cảm, chất dẫn truyền và đáp ứng từng cơ quan đích", "Bảng ứng dụng chọn thuốc kích thích/chẹn thụ thể adrenergic & cholinergic trên bệnh nhân hen/tăng HA", ["than_kinh_tu_chu", "thu_the_adrenergic"], 2),
                        ("med01_d27_hypothalamus_pituitary_axis", "Trục Hạ Đồi – Tuyến Yên & Cơ Chế Điều Hòa Phản Hồi Âm (`Negative Feedback`)", "Tuyến yên trước (`TSH, ACTH, FSH/LH, GH, Prolactin`) vs yên sau (`ADH, Oxytocin`)", "Sơ đồ trục hạ đồi – tuyến yên – tuyến đích ứng dụng phân biệt suy tuyến nguyên phát vs thứ phát", ["ha_doi_tuyen_yen", "noi_tiet_co_ban"], 2),
                        ("med01_d28_thyroid_parathyroid_calcium", "Giải Phẫu – Sinh Lý Tuyến Giáp, Cận Giáp (`PTH`), `Vitamin D` & Cân Bằng Canxi", "Tổng hợp hormone `T3/T4`, chuyển hóa ngoại vi và phối hợp `PTH – Calcitriol – Calcitonin` giữ Canxi máu", "Biện luận cặp xét nghiệm `TSH` & `FT4` trong cường giáp, suy giáp và suy giáp dưới lâm sàng", ["tuyen_giap", "canxi_pth"], 2),
                        ("med01_d29_adrenal_cortex_medulla_pancreas", "Tuyến Thượng Thận (Vỏ – Tủy) & Tụy Nội Tiết (`Insulin / Glucagon`)", "Nhịp ngày đêm `Cortisol`, Aldosterone, Catecholamine và cơ chế gắn thụ thể `GLUT4` của Insulin", "Ví dụ đáp ứng stress cấp qua trục `HPA` và biến động đường huyết đói – sau ăn", ["thuong_than", "insulin_glucagon"], 2),
                        ("med01_d30_brachial_lumbosacral_plexus", "Đám Rối Thần Kinh Cánh Tay (`C5–T1`) & Thắt Lưng Cùng (`L1–S4`) Trên Lâm Sàng", "Chi phối cảm giác – vận động của thần kinh giữa, trụ, quay, đùi, hông to (`Sciatic`) và mác chung", "Ca đối chiếu tổn thương thần kinh quay gãy thân xương cánh tay ('bàn tay rủ') & thần kinh hông to", ["dam_roi_canh_tay", "than_kinh_ngoai_bien"], 3),
                        ("med01_d31_sensory_vision_audition_vestibular", "Sinh Lý Thính Giác (Tai Ngoài–Giữa–Trong), Tiền Đình Thăng Bằng & Thị Giác Võng Mạc", "Chuỗi xương con, cơ quan Corti, 3 ống bán khuyên – soan nang/cầu nang và phản xạ đồng tử ánh sáng", "Giải thích cơ chế rung giật nhãn cầu (`Nystagmus`) và test Rinne – Weber dựa trên sinh lý truyền âm", ["sinh_ly_thinh_giac", "tien_dinh"], 3),
                        ("med01_d32_blood_hematopoiesis_hemostasis", "Tạo Máu Tủy Xương, Vòng Đời Hồng Cầu, Nhóm Máu `ABO/Rh` & Thác Đông Máu Nội/Ngoại Sinh", "Hemoglobin `HbA/HbF`, sắt – ferritin, giai đoạn cầm máu sơ khởi (tiểu cầu `vWF`) và thứ phát (`PT/aPTT`)", "Sơ đồ thác đông máu và phân biệt rối loạn đông máu đường nội sinh (`aPTT`) vs ngoại sinh (`PT`)", ["tao_mau", "dong_mau"], 2),
                    ],
                    diff="intermediate",
                ),
                _munit(
                    "med01_u04",
                    "Giải Phẫu Cơ Xương Khớp, Đầu Mặt Cổ & Đồ Án Tổng Hợp K01",
                    "Tổng hợp giải phẫu định khu xương khớp – đầu mặt cổ và liên thông sinh lý đa cơ quan.",
                    [
                        ("med01_d33_skull_ear_nose_throat_anatomy", "Giải Phẫu Định Khu Tai – Mũi – Xoang Cạnh Mũi, Vòm Họng & Thanh Quản", "Tam giác nguy hiểm vùng mặt, phức hợp lỗ thông khe (`OMC`), vòng `Waldeyer` và sụn thanh quản – dây thanh", "Sơ đồ đối chiếu 4 cặp xoang cạnh mũi và vị trí lỗ đổ trên hốc mũi", ["giai_phau_tmh", "xoang_thanh_quan"], 2),
                        ("med01_d34_neck_triangles_thyroid_vessels", "Giải Phẫu Định Khu Vùng Cổ (Tam Giác Cổ Trước/Sau), Bó Mạch Cảnh & Thần Kinh Quặt Ngược", "Cơ ức đòn chũm, liên quan tuyến giáp với dây thanh quản quặt ngược và hệ hạch cổ 6 nhóm", "Mốc giải phẫu vùng cổ phục vụ khám hạch cổ, sờ tuyến giáp và mở khí quản cấp cứu", ["giai_phau_co", "hach_co"], 3),
                        ("med01_d35_axial_skeleton_spine_anatomy", "Giải Phẫu Cột Sống (Cổ – Ngực – Thắt Lưng), Đĩa Đệm, Dây Chằng & Khoang Dưới Nhện Tủy", "Đặc điểm đốt sống C1–C2, nhân nhầy đĩa đệm, dây chằng dọc sau và mốc chọc dò dịch não tủy `L3–L4/L4–L5`", "Xác định đường nối hai mào chậu (`Tuffier`) khi thực hiện thủ thuật chọc dò tủy sống an toàn", ["giai_phau_cot_song", "choc_do_tuy_song"], 2),
                        ("med01_d36_upper_limb_bones_joints_anatomy", "Giải Phẫu Xương – Khớp Chi Trên: Đai Vai, Khuỷu, Cổ Tay & Ống Cổ Tay (`Carpal Tunnel`)", "Chóp xoay vai (`SITS`), hố quay khuỷu, hố lào giải phẫu xương thuyền và thành phần đi qua ống cổ tay", "Ứng dụng giải phẫu khớp vai (trật ra trước tổn thương dây nách) & chèn ép dây giữa ống cổ tay", ["giai_phau_chi_tren", "ong_co_tay"], 2),
                        ("med01_d37_lower_limb_bones_joints_anatomy", "Giải Phẫu Xương – Khớp Chi Dưới: Khớp Háng (Cấp Máu Chỏm Đùi), Khớp Gối, Cổ Chân & Khoang Cẳng Chân", "Vòng nối động mạch mũ đùi trong/ngoài nuôi chỏm đùi, dây chằng chéo `ACL/PCL`, sụn chêm và 4 khoang cẳng chân", "Liên hệ giải phẫu cấp máu chỏm xương đùi với nguy cơ hoại tử vô mạch khi gãy cổ xương đùi", ["giai_phau_chi_duoi", "khoang_cang_chan"], 2),
                        ("med01_d38_embryology_fetal_circulation", "Phôi Thai Học Ứng Dụng: Tuần Hoàn Thai Nhi (`Lỗ Bầu Dục / Ống Động Mạch`) & Các Dị Tật Bẩm Sinh Hay Gặp", "Chuyển đổi tuần hoàn lúc trẻ cất tiếng khóc đầu đời và nguồn gốc phôi thai ống động mạch, rò khí–thực quản", "So sánh tuần hoàn thai nhi vs sau sinh giải thích tim bẩm sinh tím và không tím", ["phoi_thai_hoc", "tuan_hoan_thai"], 3),
                        ("med01_d39_lab_histology_tissues_overview", "Mô Học Ứng Dụng 4 Loại Mô Cơ Bản & Tái Tạo Biểu Mô – Xương – Thần Kinh", "Biểu mô trụ giả tầng hô hấp, biểu mô lát tầng thực quản, đơn vị xương `Havers` và tế bào Schwann", "Phân tích tiến trình chuyển sản biểu mô khi tiếp xúc khói thuốc kéo dài", ["mo_hoc", "tai_tao_mo"], 3),
                        ("med01_d40_k01_cap1_cardio_renal_integration", "Capstone K01 (1/3): Liên Thông Sinh Lý Tim – Phổi – Thận Trong 1 Ca Tụt Huyết Áp & Thiểu Niệu Giả Lập", "Vẽ chuỗi bù trừ thần kinh giao cảm, `RAAS`, `ADH` và đường cong oxy mô khi giảm thể tích tuần hoàn", "Sơ đồ tích hợp sinh lý 3 hệ Tim – Phổi – Thận ở ca mất nước nặng (kèm cảnh báo cấp cứu)", ["capstone", "med01_cap1_lien_thong"], 4, "capstone"),
                        ("med01_d41_k01_cap2_neuro_anatomy_localization", "Capstone K01 (2/3): Bản Đồ Định Khu Tổn Thương Thần Kinh Từ 5 Hồ Sơ Triệu Chứng Giả Lập", "Biện luận vị trí tổn thương từ vỏ não, bao trong, thân não đến tủy sống và dây ngoại biên", "Bảng giải mã định khu 5 ca thần kinh chuẩn lâm sàng", ["capstone", "med01_cap2_dinh_khu"], 4, "capstone"),
                        ("med01_d42_k01_cap3_anatomical_landmarks_safety", "Capstone K01 (3/3): Bản Đồ 12 Mốc Giải Phẫu Thủ Thuật Thiết Yếu Cho Bác Sĩ Đa Khoa", "Tổng hợp mốc nghe tim, chọc màng phổi, màng bụng, tủy sống, mở khí quản và khoang mạch chi", "Sổ tay tra cứu 12 mốc giải phẫu và vùng cấm cần tránh tổn thương", ["capstone", "med01_cap3_moc_thu_thuat"], 4, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K02: Sinh Lý Bệnh, Giải Phẫu Bệnh, Vi Sinh – KST & Miễn Dịch (40 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C02_SPEC = _mcspec(
    "med02_pathology_microbiology_immunology",
    "Khóa 2: Sinh Lý Bệnh, Giải Phẫu Bệnh (`Robbins`), Vi Sinh – Ký Sinh Trùng & Miễn Dịch Lâm Sàng",
    "foundation",
    ["med01_anatomy_physiology_foundations"],
    "Sinh lý bệnh đại cương, Giải phẫu bệnh Robbins, Vi sinh vật y học, Ký sinh trùng nhiệt đới VN & Miễn dịch lâm sàng",
    "Kết nối cơ chế tổn thương phân tử – tế bào với triệu chứng thực thể và tác nhân vi sinh gây bệnh phổ biến tại Việt Nam.",
    [
        make_chapter(
            "med02_c01",
            "Chương 1: Sinh Lý Bệnh Tổn Thương Tế Bào, Viêm, Sốc & Giải Phẫu Bệnh Đại Cương",
            "Giải thích được cơ chế sốt, viêm cấp/mạn, rối loạn huyết động – sốc và biến đổi mô bệnh học ung thư.",
            [
                _munit(
                    "med02_u01",
                    "Tổn Thương Tế Bào, Viêm Cấp – Mạn & Sinh Lý Bệnh Sốt – Đau",
                    "Hiểu bản chất hoại tử vs apoptosis, hóa hướng động bạch cầu và cơ chế gây sốt nội sinh.",
                    [
                        ("med02_d01_cell_injury_necrosis_apoptosis", "Thích Nghi Tế Bào (Phì Đại/Chuyển Sản), Tổn Thương Khả Hồi vs Hoại Tử & `Apoptosis`", "Cạn kiệt ATP, stress oxy hóa, 5 hình thái hoại tử (đông, lỏng, bã đậu, mỡ, fibrin) và chết theo chương trình", "Phân biệt mô bệnh học hoại tử bã đậu trong lao với hoại tử lỏng áp xe não", ["hoai_tu", "apoptosis"], 1),
                        ("med02_d02_acute_inflammation_mediators", "Viêm Cấp: Biến Đổi Huyết Quản, Hóa Hướng Động Bạch Cầu & Chất Trung Gian Hóa Học", "Vai trò `Histamine`, `Prostaglandin`, `Leukotriene`, bổ thể `C3a/C5a` và hình thành dịch rỉ viêm vs dịch thấm", "Áp dụng tiêu chuẩn `Light` phân biệt dịch thấm và dịch rỉ màng phổi trên ca lâm sàng", ["viem_cap", "dich_ri_dich_tham"], 2),
                        ("med02_d03_chronic_inflammation_granuloma", "Viêm Mạn Tính, Đại Thực Bào, U Hạt (`Granuloma`) & Sửa Chữa Mô – Xơ Hóa", "Vai trò tế bào khổng lồ Langhans, u hạt trong Lao/Sarcoidosis và các giai đoạn lành vết thương", "Đối chiếu u hạt hoại tử bã đậu và u hạt không hoại tử qua bệnh án hô hấp", ["viem_man", "u_hat"], 2),
                        ("med02_d04_fever_vs_hyperthermia_pathophys", "Sinh Lý Bệnh Sốt (`IL-1/IL-6/TNF-α/PGE2`) & Phân Biệt Sốt vs Tăng Thân Nhiệt Ác Tính", "Điều chỉnh điểm đặt vùng dưới đồi trong nhiễm trùng vs mất khả năng thải nhiệt trong sốc nhiệt", "Bảng phân biệt lâm sàng sốt nhiễm trùng và tăng thân nhiệt cấp cứu không đáp ứng thuốc hạ sốt", ["sinh_ly_benh_sot", "tang_than_nhiet"], 2),
                        ("med02_d05_shock_pathophysiology_hemodynamics", "Sinh Lý Bệnh Sốc: Giảm Thể Tích, Phân Bố (Nhiễm Khuẩn/Phản Vệ), Tim & Tắc Nghẽn", "Hồ sơ huyết động (`CO`, `SVR`, `CVP`, `SvO2`) qua 3 giai đoạn còn bù – mất bù – không hồi phục", "Bảng đối chiếu huyết động 4 nhóm sốc nhận diện nguyên nhân ngay tại phòng cấp cứu", ["sinh_ly_benh_soc", "huyet_dong"], 3),
                        ("med02_d06_thrombosis_virchow_embolism_dic", "Huyết Khối (`Tam Giác Virchow`), Thuyên Tắc Mạch & Đông Máu Nội Mạch Rải Rác (`DIC`)", "Tổn thương nội mô, ứ trệ dòng chảy, tăng đông bẩm sinh/mắc phải và cơ chế tiêu thụ yếu tố đông máu ở `DIC`", "Ca biện luận xét nghiệm (`PT/aPTT` kéo dài, tiểu cầu giảm, `D-Dimer` tăng vọt) trong `DIC`", ["tam_giac_virchow", "dic"], 3),
                        ("med02_d07_water_sodium_potassium_pathophys", "Sinh Lý Bệnh Rối Loạn Natri (`Na+` Tăng/Giảm Theo `ADH`) & Kali (`K+` Nguy Cơ Loạn Nhịp)", "Cơ chế teo/phù tế bào não khi điều chỉnh `Na+` quá nhanh và tác động `K+` lên điện thế nghỉ cơ tim", "Cảnh báo cờ đỏ tốc độ bù Natri tối đa an toàn tránh hủy myelin cầu não (`ODS`)", ["roi_loan_na", "roi_loan_k"], 3),
                        ("med02_d08_atherosclerosis_ischemic_injury", "Cơ Chế Xơ Vữa Động Mạch, Mảng Xơ Vữa Không Ổn Định & Tổn Thương Tái Tưới Máu", "Thâm nhiễm LDL oxy hóa, tế bào bọt, lớp vỏ xơ mỏng dễ nứt vỡ tạo huyết khối bít tắc cấp mạch vành/não", "Lưu đồ tiến triển từ vệt mỡ đến vỡ mảng xơ vữa gây nhồi máu cấp", ["xo_vu_dong_mach", "thieu_mau_cuc_bo"], 2),
                        ("med02_d09_hypoxia_respiratory_failure_mech", "4 Cơ Chế Gây Thiếu Oxy Mô & Sinh Lý Bệnh Suy Hô Hấp Giảm Oxy vs Tăng `CO2`", "Giảm thông khí phế nang, rối loạn khuếch tán, `V/Q mismatch` và shunt phải–trái trong `ARDS`", "Phân tích chênh áp `A-a DO2` giúp tách nguyên nhân giảm thông khí ngoài phổi khỏi tổn thương nhu mô", ["suy_ho_hap", "aa_gradient"], 3),
                        ("med02_d10_pain_nociception_neuropathic", "Sinh Lý Bệnh Đau Cảm Thụ, Đau Thần Kinh (`Neuropathic`) & Nhạy Cảm Hóa Trung Ương", "Sợi `Aδ` và `C`, thuyết cổng kiểm soát (`Gate Control`), đau quy chiếu (`Referred Pain`) và tăng cảm giác đau", "Đối chiếu đường đi đau quy chiếu tạng (nhồi máu thành dưới tim nhầm đau thượng vị, sỏi mật đau vai phải)", ["co_che_dau", "dau_quy_chieu"], 2),
                    ],
                    diff="beginner",
                ),
                _munit(
                    "med02_u02",
                    "Ung Bướu Học Đại Cương & Bệnh Học Hệ Cơ Quan Trọng Điểm",
                    "Nắm vững cơ chế sinh ung thư, phân loại TNM và giải phẫu bệnh điển hình các bệnh lý lớn.",
                    [
                        ("med02_d11_neoplasia_benign_vs_malignant", "U Lành vs U Ác: Đặc Điểm Đại Thể, Vi Thể, Độ Biệt Hóa & Phân Giai Đoạn `TNM`", "Bất thường nhân, phân bào lệch, xâm lấn màng đáy, di căn đường máu/bạch huyết/khoang thanh mạc", "Bảng đối chiếu tiêu chuẩn giải phẫu bệnh phân biệt u lành và ung thư ác tính", ["ung_buou_dai_cuong", "tnm"], 2),
                        ("med02_d12_carcinogenesis_oncogenes_tumor_suppressors", "Sinh Bệnh Học Ung Thư: Gen Tiền Ung Thư (`RAS/MYC`), Gen Ức Chế U (`TP53/RB`) & Môi Trường Vi Mô", "Cơ chế tích lũy đột biến đa bước (`Vogelgram`), bất tử hóa `Telomerase` và lẩn tránh miễn dịch (`PD-L1`)", "Ví dụ vai trò đột biến `EGFR/BRCA` trong ứng dụng điều trị nhắm trúng đích", ["oncogene", "tp53"], 3),
                        ("med02_d13_paraneoplastic_tumor_markers", "Hội Chứng Cận Ung Thư (`SIADH/PTHrP/Lambert-Eaton`) & Giá Trị Đúng Của `Tumor Markers`", "Lý do không dùng `CEA, CA-125, AFP` đơn độc để tầm soát cộng đồng mà chỉ để theo dõi điều trị/tái phát", "Ca lâm sàng ung thư phổi tế bào nhỏ biểu hiện hạ Natri máu do `SIADH`", ["can_ung_thu", "tumor_markers"], 3),
                        ("med02_d14_genetic_inheritance_chromosomal", "Bệnh Học Di Truyền Y Học: Đột Biến Nhiễm Sắc Thể (`Down/Turner/Klinefelter`) & Đơn Gen", "Di truyền trội/lặn NST thường, liên kết giới tính `X` (Hemophilia, Duchenne) và quy tắc phả hệ", "Phân tích 3 cây phả hệ xác định nguy cơ truyền bệnh cho thế hệ con", ["di_truyen_y_hoc", "benh_don_gen"], 2),
                        ("med02_d15_liver_cirrhosis_fibrosis_pathology", "Giải Phẫu Bệnh Viêm Gan Mạn, Thoái Hóa Mỡ (`MASLD`) & Xơ Gan Nốt Tái Tạo", "Hoạt hóa tế bào sao gan (`Stellate Cells`), xơ hóa khoảng cửa và tăng áp cửa trên lát cắt mô học", "Diễn tiến mô bệnh học từ gan nhiễm mỡ đơn thuần → viêm gan thoái hóa mỡ → xơ gan → `HCC`", ["mo_hoc_gan", "xo_gan"], 2),
                        ("med02_d16_glomerulonephritis_vs_nephrotic", "Giải Phẫu Bệnh Cầu Thận: Hội Chứng Viêm Cầu Thận Cấp vs Hội Chứng Thận Hư", "Lắng đọng phức hợp miễn dịch, hình ảnh liềm thể (`Rapidly Progressive GN`) và mất hàng rào điện tích âm", "So sánh cơ chế bệnh sinh 2 hội chứng cầu thận qua xét nghiệm protein niệu và trụ hồng cầu", ["cau_than", "than_hu"], 3),
                        ("med02_d17_copd_asthma_bronchiectasis_path", "Bệnh Học Đường Thở: Tái Cấu Trúc Phế Quản Trong Hen, Khí Phế Thũng & Giãn Phế Quản", "Phì đại tuyến nhầy (`Chỉ Số Reid`), phá hủy vách phế nang mất đàn hồi (`α1-antitrypsin`) và ứ đọng đờm", "Đối chiếu hình thái phổi hồng thổi (`Pink Puffer`) vs xanh phù (`Blue Bloater`) trong `COPD`", ["benh_hoc_ho_hap", "khi_phe_thung"], 3),
                        ("med02_d18_peptic_ulcer_ibd_colorectal_path", "Bệnh Học Ống Tiêu Hóa: Loét Dạ Dày Tá Tràng, `Crohn` vs Viêm Loét Đại Tràng & `Polyp` Đại Tràng", "Tổn thương xuyên thành từng đoạn kèm rò (`Crohn`) vs liên tục niêm mạc đại tràng (`UC`) và chuỗi u tuyến → ung thư", "Bảng phân biệt vi thể/nội soi bệnh viêm ruột mạn `IBD` và nguy cơ ác tính của từng loại polyp", ["benh_hoc_tieu_hoa", "ibd"], 3),
                        ("med02_d19_thyroid_pituitary_pathology_notes", "Giải Phẫu Bệnh Tuyến Giáp: Bướu Cổ Địa Phương, `Hashimoto`, `Basedow` & 4 Thể Ung Thư Giáp", "Thâm nhiễm lympho + tế bào Hürthle trong `Hashimoto`, nhân thủy tinh mờ (`Orphan Annie Eyes`) trong ung thư nhú", "Phân tích tiên lượng tốt của ung thư tuyến giáp thể nhú vs ác tính cao thể không biệt hóa", ["mo_hoc_giap", "ung_thu_giap"], 3),
                        ("med02_d20_pitfalls_pathology_biopsy_reading", "Bẫy Đọc Kết Quả Giải Phẫu Bệnh, Tế Bào Học `FNA` & Sai Số Lấy Mẫu Sinh Thiết", "Âm tính giả khi kim sinh thiết trượt vùng hoại tử trung tâm, sai lầm bảo quản bệnh phẩm không ngâm Formalin đúng tỷ lệ", "Checklist chuẩn bị và đọc phiếu giải phẫu bệnh lâm sàng chính xác cho bác sĩ đa khoa", ["bay_gpb", "sinh_thiet"], 3),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
        make_chapter(
            "med02_c02",
            "Chương 2: Vi Sinh Vật Y Học, Ký Sinh Trùng Nhiệt Đới VN & Miễn Dịch Lâm Sàng",
            "Nhận diện nhóm vi khuẩn – virus – nấm – ký sinh trùng gây bệnh tại VN và nguyên lý tiêm chủng – miễn dịch.",
            [
                _munit(
                    "med02_u03",
                    "Vi Khuẩn Học, Virus Học, Nấm Học & Ký Sinh Trùng Nhiệt Đới Việt Nam",
                    "Phân nhóm vi sinh vật theo nhuộm Gram, cấu trúc và đường lây truyền bệnh cảnh Việt Nam.",
                    [
                        ("med02_d21_gram_positive_cocci_staph_strep", "Cầu Khuẩn `Gram (+)` Trọng Điểm: Tụ Cầu Vàng (`MRSA`), Phế Cầu & Liên Cầu Nhóm A/B", "Độc lực `Protein A`, men `Coagulase`, tan máu α/β/γ, kháng nguyên `ASO` và bệnh cảnh áp xe/viêm phổi/thấp tim", "Phân biệt định hướng tụ cầu vs liên cầu qua bệnh cảnh da – khớp – tim mạch", ["gram_duong", "tu_cau_lien_cau"], 2),
                        ("med02_d22_gram_negative_rods_enterobacteriaceae", "Trực Khuẩn `Gram (-)` Đường Ruột (`E. coli, Klebsiella, Salmonella`) & Trực Khuẩn Mủ Xanh", "Nội độc tố `LPS` gây sốc nhiễm khuẩn, khả năng sinh men `ESBL / Carbapenemase` và sắc tố pyocyanin", "Ca nhiễm khuẩn bệnh viện đa kháng thuốc đường tiết niệu và hô hấp cần phân lập cấy đờm/cấy máu", ["gram_am", "esbl"], 2),
                        ("med02_d23_mycobacteria_anaerobes_atypical", "Trực Khuẩn Lao (`AFB`), Vi Khuẩn Kỵ Khí (`C. difficile, Uốn Ván`) & Vi Khuẩn Không Điển Hình", "Vách giàu acid mycolic kháng cồn – acid của `M. tuberculosis`, `Mycoplasma` không có vách (kháng Beta-lactam)", "Lý giải vì sao viêm phổi do `Mycoplasma/Legionella` không đáp ứng Amoxicillin đơn thuần", ["truc_khuan_lao", "vi_khuan_ky_khi"], 2),
                        ("med02_d24_dengue_flavivirus_rabies_je", "Virus Nhiệt Đới Việt Nam: `Dengue`, Viêm Não Nhật Bản, Dại (`Lyssavirus`) & `Cúm/SARS-CoV-2`", "Chu trình truyền bệnh muỗi *Aedes* / *Culex*, cơ chế tăng tính thấm thành mạch `Dengue` & thể Negri bệnh Dại", "Bảng theo dõi diễn tiến huyết thanh `NS1`, `IgM`, `IgG` theo từng ngày sốt Dengue", ["virus_nhiet_doi", "dengue_ns1"], 2),
                        ("med02_d25_hepatitis_viruses_hiv_herpes", "Virus Viêm Gan (`HAV/HBV/HCV/HEV`), `HIV` & Nhóm `Herpesviridae` (`HSV/VZV/EBV/CMV`)", "Bộ dấu ấn `HBsAg, Anti-HBs, HBeAg, HBc-IgM/IgG`, chu trình phiên mã ngược `HIV` và virus tiềm ẩn hạch thần kinh", "Đọc 6 tổ hợp huyết thanh chẩn đoán viêm gan B cấp, mạn, khỏi bệnh và sau tiêm phòng", ["viem_gan_b", "hiv_herpes"], 3),
                        ("med02_d26_medical_mycology_opportunistic", "Vi Nấm Y Học: Nấm Ngoài Da, `Candida`, `Aspergillus`, `Talaromyces marneffei` & `Cryptococcus`", "Phân biệt nấm men, nấm sợi, nấm lưỡng hình đặc hữu Đông Nam Á trên người suy giảm miễn dịch", "Soi tươi `KOH`, nhuộm mực tàu `India Ink` dịch não tủy định hướng chẩn đoán nhanh nấm cơ hội", ["nam_y_hoc", "talaromyces"], 3),
                        ("med02_d27_protozoa_malaria_amoeba_giardia", "Đơn Bào Ký Sinh: Ký Sinh Trùng Sốt Rét (`P. falciparum / P. vivax`), Amip Lỵ & `Giardia`", "Chu kỳ hồng cầu – thể ngủ tại gan (`Hypnozoite`), biến chứng sốt rét ác tính bít tắc vi mạch não và áp xe gan amip", "Đọc lam máu giọt dày – giọt mỏng định hướng *Plasmodium* và lưu ý thiếu men `G6PD` khi dùng Primaquine", ["sot_ret", "ky_sinh_trung"], 3),
                        ("med02_d28_helminths_flukes_vietnam", "Giun Sán Phổ Biến Việt Nam: Giun Đũa/Móc/Kim, Sán Lá Gan Lớn (`Fasciola`), Ấu Trùng Sán Lợn & Giun Đũa Chó", "Đường lây qua rau thủy sinh sống, thịt tái và hội chứng ấu trùng di chuyển nội tạng – não (`Neurocysticercosis`)", "Biện luận tăng bạch cầu ái toan (`Eosinophil`) kéo dài ở bệnh nhân đau hạ sườn phải tại VN", ["giun_san", "san_la_gan"], 2),
                        ("med02_d29_specimen_collection_blood_culture", "Nguyên Tắc Lấy Bệnh Phẩm Vi Sinh Lâm Sàng (Cấy Máu, Đờm, Nước Tiểu, Dịch Não Tủy) & Kháng Sinh Đồ `MIC`", "Lấy 2 bộ cấy máu trước khi dùng kháng sinh, tiêu chuẩn đờm đạt chuẩn `Bartlett` và đọc mức `S / I / R` theo `CLSI`", "Phân biệt vi khuẩn gây bệnh thật vs tạp nhiễm ngoài da trên kết quả nuôi cấy", ["lay_benh_pham", "khang_sinh_do"], 2),
                        ("med02_d30_sterilization_asepsis_hospital_infections", "Tiệt Khuẩn – Khử Khuẩn, Kiểm Soát Nhiễm Khuẩn Bệnh Viện & Phòng Ngừa Phơi Nhiễm Nghề Nghiệp", "Phân loại dụng cụ `Spaulding`, 5 thời điểm rửa tay WHO và quy trình xử trí phơi nhiễm kim đâm `HIV/HBV/HCV`", "Sơ đồ quy trình xử trí phơi nhiễm máu dịch sinh học tại bệnh viện (kèm cảnh báo khung giờ vàng)", ["kiem_soat_nhiem_khuan", "phoi_nhiem"], 2),
                    ],
                    diff="intermediate",
                ),
                _munit(
                    "med02_u04",
                    "Miễn Dịch Lâm Sàng, Quá Mẫn, Vắc-Xin & Đồ Án Tổng Hợp K02",
                    "Nắm chắc miễn dịch bẩm sinh/thích ứng, 4 type quá mẫn Gell-Coombs và biện luận bệnh học tổng hợp.",
                    [
                        ("med02_d31_innate_vs_adaptive_mhc", "Miễn Dịch Bẩm Sinh vs Thích Ứng, Trình Diện Kháng Nguyên `MHC I/II` & Vai Trò `CD4/CD8/B`", "Thụ thể `TLR`, tế bào diệt tự nhiên `NK`, tương tác tế bào tua – tế bào T và chuyển lớp kháng thể `IgM → IgG`", "Giải thích cơ chế suy giảm đáp ứng miễn dịch khi giảm tế bào `CD4` trong `HIV`", ["mien_dich", "mhc_cd4"], 2),
                        ("med02_d32_hypersensitivity_4_types", "4 Type Quá Mẫn `Gell-Coombs` (`IgE`, Độc Tế Bào, Phức Hợp Miễn Dịch & Tế Bào T Chậm)", "Đối chiếu phản vệ (`Type I`), tan máu truyền nhầm (`Type II`), lupus ban đỏ (`Type III`) và test lao tố (`Type IV`)", "Bảng phân loại 4 type quá mẫn gắn liền với biểu hiện lâm sàng và thời gian khởi phát", ["qua_man_4_type", "phan_ve"], 2),
                        ("med02_d33_autoimmune_immunodeficiency_principles", "Cơ Chế Tự Miễn (`ANA, Anti-dsDNA, RF`) & Sàng Lọc Suy Giảm Miễn Dịch Bẩm Sinh/Mắc Phải", "Phá vỡ dung nạp trung ương/ngoại vi, dấu hiệu 10 cảnh báo suy giảm miễn dịch nguyên phát `JMF`", "Định hướng bất thường miễn dịch dịch thể (nhiễm trùng tái diễn vỏ bọc) vs tế bào (nấm/virus cơ hội)", ["tu_mien", "suy_giam_mien_dich"], 3),
                        ("med02_d34_vaccine_immunology_adjuvants", "Miễn Dịch Học Vắc-Xin: Sống Giảm Độc Lực vs Bất Hoạt, `mRNA`, Tá Dược & Miễn Dịch Cộng Đồng", "Khác biệt đáp ứng miễn dịch và chống chỉ định tiêm vắc-xin sống giảm độc lực ở phụ nữ mang thai/suy giảm MD", "Bảng phân loại 5 công nghệ vắc-xin hiện hành và nguyên tắc bảo quản dây chuyền lạnh", ["vac_xin_hoc", "mien_dich_cong_dong"], 2),
                        ("med02_d35_transplant_hla_rejection", "Miễn Dịch Ghép Tạng (`HLA`), Phản Ứng Thải Ghép Tối Cấp – Cấp – Mạn & `GVHD`", "Vai trò kháng thể có sẵn trong thải ghép tối cấp và nguyên tắc ức chế miễn dịch `Calcineurin / Corticoid`", "Ví dụ cơ chế bệnh ghép chống chủ (`GVHD`) sau ghép tế bào gốc tạo máu", ["ghep_tang_hla", "thai_ghep"], 3),
                        ("med02_d36_pitfalls_micro_immuno_tests", "Ôn Tập & Bẫy Sai Số Xét Nghiệm Huyết Thanh, Cửa Sổ Miễn Dịch & Dùng Sai Kháng Sinh Theo Cấy Tạp", "Dương tính giả phản ứng chéo `IgM`, âm tính giả giai đoạn cửa sổ `HIV/HBV` và điều trị tụ cầu không gây bệnh ở da", "Checklist rà soát 6 bẫy lâm sàng khi đọc kết quả vi sinh và tự kháng thể", ["bay_vi_sinh", "huyet_thanh"], 3, "review"),
                        ("med02_d37_k02_cap1_shock_hemodynamic_map", "Capstone K02 (1/4): Biện Luận Phân Loại 4 Ca Sốc & Rối Loạn Nước – Điện Giải", "Kết hợp sinh lý bệnh mạch, dịch rỉ và điện giải đồ giải mã 4 bệnh cảnh sốc giả lập", "Hồ sơ biện luận huyết động và cân bằng dịch 4 ca sốc", ["capstone", "med02_cap1_soc"], 4, "capstone"),
                        ("med02_d38_k02_cap2_vietnam_tropical_micro_matrix", "Capstone K02 (2/4): Ma Trận Chẩn Đoán Nhanh Vi Sinh – Ký Sinh Trùng Nhiệt Đới VN", "Đối chiếu tác nhân, véc-tơ truyền, bệnh phẩm ưu tiên và dấu ấn huyết thanh học", "Bảng tra cứu vi sinh – ký sinh trùng thực chiến tại Việt Nam", ["capstone", "med02_cap2_nhiet_doi"], 4, "capstone"),
                        ("med02_d39_k02_cap3_pathology_to_symptom_bridge", "Capstone K02 (3/4): Cầu Nối Từ Lát Cắt Giải Phẫu Bệnh Đến Triệu Chứng Lâm Sàng Điển Hình", "Liên kết đặc điểm đại thể – vi thể (tim, phổi, gan, thận, ống tiêu hóa) với dấu hiệu khám thực thể", "Sơ đồ chuỗi bệnh sinh 5 cơ quan trọng yếu chuẩn `Robbins`", ["capstone", "med02_cap3_gpb"], 4, "capstone"),
                        ("med02_d40_k02_cap4_immunology_vaccine_audit", "Capstone K02 (4/4): Thiết Kế Phác Đồ Đánh Giá Miễn Dịch, Quá Mẫn & An Toàn Tiêm Chủng", "Xử lý tình huống tiền sử dị ứng, thai kỳ và suy giảm miễn dịch trước tiêm chủng", "Bảng quyết định sàng lọc an toàn miễn dịch – vắc-xin", ["capstone", "med02_cap4_mien_dich"], 4, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K03: Dược Lý Lâm Sàng, Kháng Sinh Hợp Lý & An Toàn Kê Đơn (42 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C03_SPEC = _mcspec(
    "med03_clinical_pharmacology_therapeutics",
    "Khóa 3: Dược Lý Lâm Sàng, Sử Dụng Kháng Sinh Hợp Lý (`AMR`) & An Toàn Kê Đơn (`Katzung`)",
    "foundation",
    ["med01_anatomy_physiology_foundations", "med02_pathology_microbiology_immunology"],
    "Dược động học, Dược lực học, Dược lý kháng sinh chống kháng thuốc AMR, Thuốc tim mạch – nội tiết – giảm đau & An toàn ADR",
    "Trang bị tư duy dược lý lâm sàng chặt chẽ, nguyên tắc chọn thuốc hợp lý theo Dược Thư Quốc Gia và kiểm soát tương tác – chống chỉ định.",
    [
        make_chapter(
            "med03_c01",
            "Chương 1: Dược Động Học, Chỉnh Liều Cơ Quan Đích & Nhóm Thuốc Kháng Sinh – Kháng Vi Sinh",
            "Tính toán được thông số dược động cơ bản, nguyên tắc chỉnh liều suy gan/thận và chọn kháng sinh theo `PK/PD`.",
            [
                _munit(
                    "med03_u01",
                    "Dược Động Học `ADME`, Chỉnh Liều & Kháng Sinh Nhóm `Beta-Lactam / Macrolide / Quinolone`",
                    "Hiểu sinh khả dụng, thể tích phân bố, độ thanh thải và cơ chế tác dụng – kháng thuốc các kháng sinh đầu tay.",
                    [
                        ("med03_d01_pk_adme_half_life_loading_dose", "Dược Động Học `ADME`: Sinh Khả Dụng (`F`), `Vd`, `CL`, Thời Gian Bán Thải `t1/2` & Liều Tải", "Nguyên tắc đạt nồng độ ổn định sau `4–5 t1/2`, thuốc chuyển hóa qua gan bước 1 và bậc 0 vs bậc 1", "Bài tập tính liều tải (`Loading Dose`) cho kháng sinh có thể tích phân bố lớn trên bệnh nhân nặng", ["duoc_dong_hoc", "adme"], 1),
                        ("med03_d02_pd_receptor_therapeutic_index", "Dược Lực Học: Chất Chủ Vận – Đối Kháng, `EC50` & Khoảng Trị Liệu Hẹp (`Digoxin/Warfarin/Vancomycin`)", "Lý giải chỉ số điều trị hẹp cần theo dõi nồng độ thuốc trong máu (`TDM`) và hiện tượng dung nạp thuốc", "Bảng 6 nhóm thuốc khoảng trị liệu hẹp dễ ngộ độc tích lũy cần theo dõi sát", ["duoc_luc_hoc", "tdm"], 2),
                        ("med03_d03_dosing_renal_hepatic_pregnancy", "Nguyên Tắc Chỉnh Liều Ở Bệnh Nhân Suy Thận (`eGFR`), Suy Gan (`Child-Pugh`), Thai Kỳ (`FDA`) & Trẻ Em", "Thuốc thải trừ qua thận (Vancomycin, Aminoglycoside, Metformin) vs chuyển hóa `CYP450` ở gan và bảng an toàn thai kỳ", "Ca chỉnh khoảng cách liều thuốc thải qua thận ở người bệnh `CKD` giai đoạn 4", ["chinh_lieu_than", "an_toan_thai_ky"], 2),
                        ("med03_d04_antibiotic_pk_pd_time_vs_conc", "Nguyên Lý `PK/PD` Kháng Sinh: Phụ Thuộc Thời Gian (`T > MIC`), Nồng Độ (`Cmax/MIC`) & `AUC/MIC`", "Vì sao Beta-lactam cần truyền kéo dài/chia nhiều lần còn Aminoglycoside hiệu quả hơn khi dùng 1 lần/ngày", "Sơ đồ tối ưu hóa cách đưa thuốc cho 3 nhóm kháng sinh theo thông số `PK/PD`", ["pk_pd_khang_sinh", "t_tren_mic"], 2),
                        ("med03_d05_penicillins_beta_lactamase_inh", "Nhóm `Penicillin` & Chất Ức Chế `Beta-Lactamase` (`Amoxicillin-Clavulanate`, `Piperacillin-Tazobactam`)", "Phổ tác dụng từ Penicillin G đến Penicillin phổ rộng chống trực khuẩn mủ xanh, dị ứng chéo và tác dụng phụ tiêu hóa", "Biện luận chọn `Amoxicillin/Clavulanate` vs `Piperacillin/Tazobactam` theo mức độ nhiễm khuẩn", ["penicillin", "beta_lactamase"], 2),
                        ("med03_d06_cephalosporins_5_generations", "Hệ Thống 5 Thế Hệ `Cephalosporin` & Nhóm `Carbapenem` Dự Phòng Cuối (`Meropenem/Imipenem`)", "Phân biệt phổ Gram (+)/Gram (-) qua 5 thế hệ (`Cefazolin → Ceftriaxone/Ceftazidime → Cefepime → Ceftaroline`) và kháng `ESBL`", "Bảng đối chiếu 5 thế hệ Cephalosporin và nguyên tắc giữ `Carbapenem` chống lạm dụng", ["cephalosporin", "carbapenem"], 2),
                        ("med03_d07_macrolides_tetracyclines_clinda", "Nhóm `Macrolide`, `Tetracycline/Doxycycline` & `Lincosamide` (`Clindamycin`)", "Tác dụng trên vi khuẩn không điển hình, ức chế `CYP3A4` của Erythromycin/Clarithromycin, nguy cơ kéo dài `QT` và nhuộm răng trẻ nhỏ", "Cảnh báo tương tác thuốc chết người giữa `Clarithromycin` và `Statins/Amiodarone`", ["macrolide", "doxycycline"], 2),
                        ("med03_d08_fluoroquinolones_safety_warnings", "Nhóm `Fluoroquinolone` (`Ciprofloxacin`, `Levofloxacin`, `Moxifloxacin`) & Cảnh Báo Đứt Gân – Phình Động Mạch Chủ", "Phổ hô hấp vs tiết niệu, tạo phức chelat với `Ca2+/Fe2+/Antacid` và cảnh báo hộp đen hạn chế dùng cho nhiễm khuẩn nhẹ", "Checklist chống chỉ định Fluoroquinolone trên trẻ em, phụ nữ mang thai và người cao tuổi dùng corticoid", ["fluoroquinolone", "canh_bao_gan"], 2),
                        ("med03_d09_aminoglycosides_glycopeptides", "`Aminoglycoside` (`Gentamicin/Amikacin`) & Kháng Tụ Cầu Kháng `MRSA` (`Vancomycin/Linezolid/Daptomycin`)", "Độc tính thận và ốc tai – tiền đình không hồi phục, hội chứng đỏ người (`Red Man`) truyền nhanh Vancomycin và bất hoạt Daptomycin bởi surfactant phổi", "Ca lâm sàng theo dõi `TDM` đáy Vancomycin và phòng độc thận khi phối hợp đa thuốc", ["aminoglycoside", "vancomycin_mrsa"], 3),
                        ("med03_d10_metronidazole_tmp_smx_nitrofurantoin", "`Metronidazole` (Kỵ Khí/Đơn Bào), `TMP-SMX` & Nhóm Sát Khuẩn Tiết Niệu (`Fosfomycin/Nitrofurantoin`)", "Hiệu ứng giống Disulfiram với rượu, nguy cơ `SJS/TEN` với Sulfonamide và chống chỉ định Nitrofurantoin khi `eGFR < 30`", "Biện luận chọn kháng sinh kinh nghiệm viêm bàng quang cấp không biến chứng vs viêm bể thận", ["metronidazole", "tmp_smx"], 2),
                        ("med03_d11_antibiotic_stewardship_amr", "Chương Trình Quản Lý Kháng Sinh (`Antibiotic Stewardship`): Xuống Thang & Chống Đề Kháng `AMR`", "Nguyên tắc đánh giá lại sau `48–72 giờ`, chuyển từ đường tiêm sang uống (`IV-to-PO`) và rút ngắn liệu trình an toàn", "Quy trình 5 bước ra quyết định xuống thang kháng sinh dựa trên cấy máu và lâm sàng", ["quan_ly_khang_sinh", "amr"], 3),
                    ],
                    diff="beginner",
                ),
                _munit(
                    "med03_u02",
                    "Thuốc Kháng Lao, Kháng Nấm, Kháng Virus & Dược Lý Tim Mạch – Đái Tháo Đường",
                    "Nắm chắc phác đồ thuốc lao/nấm/virus và các nhóm thuốc nền tảng điều trị bệnh mạn tính.",
                    [
                        ("med03_d12_antituberculosis_rize_toxicity", "Thuốc Kháng Lao Hàng 1 (`RHZE`: Rifampicin, Isoniazid, Pyrazinamide, Ethambutol) & Độc Tính Cơ Quan", "Phân biệt viêm gan do thuốc lao, viêm thần kinh ngoại biên (`B6`), tăng acid uric và viêm thần kinh thị giác", "Bảng theo dõi men gan và tiêu chuẩn ngưng tạm thuốc lao khi xuất hiện độc tính gan nặng", ["thuoc_khang_lao", "rhze"], 3),
                        ("med03_d13_antifungals_antivirals_overview", "Thuốc Kháng Nấm (`Azole/Amphotericin B/Echinocandin`) & Kháng Virus (`Acyclovir/Oseltamivir/Entecavir/ARV`)", "Ức chế mạnh `CYP450` của Fluconazole/Voriconazole, độc thận Amphotericin B và chỉ định khung giờ vàng Oseltamivir", "So sánh phổ tác dụng và an toàn thận của 3 nhóm thuốc kháng nấm hệ thống", ["khang_nam", "khang_virus"], 3),
                        ("med03_d14_antihypertensives_acei_arb_ccb_bb", "Thuốc Hạ Huyết Áp: `ACEi/ARB`, Chẹn Kênh Canxi (`DHP/Non-DHP`), Chẹn Beta & Lợi Tiểu", "Cơ chế giãn tiểu động mạch đi của `ACEi/ARB` bảo vệ thận, ho khan (bradykinin), chống chỉ định chẹn beta trong hen/block nhĩ thất", "Lựa chọn phối hợp thuốc hạ áp cá thể hóa cho bệnh nhân kèm ĐTĐ, suy tim hoặc tiền sử hen", ["thuoc_ha_huyet_ap", "acei_arb"], 2),
                        ("med03_d15_antiplatelets_anticoagulants_monitoring", "Kháng Kết Tập Tiểu Cầu (`Aspirin/P2Y12`) & Thuốc Chống Đông (`Heparin/LMWH/Warfarin/DOACs`)", "Cơ chế ức chế `COX-1`, thụ thể `P2Y12`, theo dõi `INR` ở Warfarin vs ưu thế `DOACs` và thuốc giải độc (`Protamine/Vitamin K/Idarucizumab`)", "Bảng xử trí tình huống quá liều chống đông kèm xuất huyết nhẹ vs nặng", ["khang_tieu_cau", "chong_dong"], 3),
                        ("med03_d16_heart_failure_antiarrhythmic_statins", "Thuốc Điều Trị Suy Tim (`ARNI/SGLT2i/MRA`), Rối Loạn Lipid (`Statins`) & `Vaughan-Williams` Loạn Nhịp", "4 trụ cột suy tim phân suất tống máu giảm, phòng ngừa đau cơ/tiêu cơ vân do Statin và cảnh báo độc tính `Amiodarone` (phổi–giáp–gan)", "Ca tối ưu hóa 4 nhóm thuốc nền suy tim và theo dõi chức năng thận/Kali sau khởi trị", ["thuoc_suy_tim", "statin"], 3),
                        ("med03_d17_antidiabetic_drugs_insulin_glp1_sglt2", "Thuốc Hạ Đường Huyết: `Metformin`, `SGLT2i`, `GLP-1 RA`, `DPP-4i`, `SU` & Các Loại `Insulin`", "Nguy cơ nhiễm toan lactic khi giảm oxy/eGFR < 30 (`Metformin`), lợi ích tim–thận của `SGLT2i/GLP-1` và nguy cơ hạ đường huyết của `SU`/Insulin", "So sánh khởi phát – đỉnh – kéo dài của Insulin nhanh, nền và hỗn hợp trong thực hành", ["thuoc_dai_thao_duong", "sglt2i_insulin"], 2),
                        ("med03_d18_thyroid_drugs_osteoporosis_gout", "Thuốc Tuyến Giáp (`Levothyroxine/Methimazole/PTU`), Loãng Xương (`Bisphosphonate`) & Thuốc Gout", "Cách uống Levothyroxine lúc đói, cảnh báo giảm bạch cầu hạt của kháng giáp tổng hợp và tránh kích phát cơn Gout cấp khi mới khởi trị Allopurinol", "Hướng dẫn bệnh nhân cách uống `Alendronate` đúng tư thế tránh loét thực quản", ["thuoc_giap", "thuoc_gout"], 2),
                        ("med03_d19_bronchodilators_inhaled_corticoids", "Thuốc Hô Hấp: `SABA/LABA`, Kháng Cholinergic (`SAMA/LAMA`), Corticoid Hít (`ICS`) & Phối Hợp `MART`", "Phân biệt thuốc cắt cơn nhanh và thuốc kiểm soát nền, hướng dẫn súc miệng sau hít `ICS` phòng nấm miệng và hạn chế lạm dụng `SABA` đơn trị", "Bảng kỹ thuật sử dụng bình xịt định liều `MDI` và buồng đệm cho trẻ nhỏ – người già", ["thuoc_ho_hap", "ics_laba"], 2),
                        ("med03_d20_gi_drugs_ppi_h2_antiemetics", "Thuốc Tiêu Hóa: `PPI`, Antacid, Bảo Vệ Niêm Mạc, Chống Nôn (`Ondansetron/Metoclopramide`) & Nhuận Tràng", "Thời điểm uống `PPI` trước ăn 30 phút, tác dụng phụ kéo dài `QT` của Ondansetron, hội chứng ngoại tháp của Metoclopramide", "Cân nhắc nguy cơ – lợi ích khi dùng `PPI` kéo dài trên 8 tuần (nhiễm *C. difficile*, giảm `Mg2+`)", ["thuoc_tieu_hoa", "ppi"], 2),
                        ("med03_d21_hematinics_electrolytes_iv_fluids", "Nguyên Tắc Bù Dịch Tinh Thể – Cao Phân Tử, Truyền Máu & Thuốc Bổ Máu (`Sắt/B12/Folate/EPO`)", "Thành phần `NaCl 0.9%` vs `Ringer Lactate`, nguy cơ toan chuyển hóa tăng Clo và quy tắc chẩn đoán loại trừ trước khi kê đơn `B12/Folate`", "Bảng đối chiếu thành phần các dung dịch truyền tĩnh mạch thường quy trên lâm sàng", ["dich_truyen", "che_pham_mau"], 3),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
        make_chapter(
            "med03_c02",
            "Chương 2: Giảm Đau – Kháng Viêm, Thuốc Thần Kinh, Tương Tác Thuốc & An Toàn Kê Đơn",
            "Làm chủ thang giảm đau WHO, corticoid hệ thống, tương tác CYP450 và phát hiện sớm ADR nặng.",
            [
                _munit(
                    "med03_u03",
                    "Giảm Đau `WHO`, `NSAIDs`, Corticoid, Thần Kinh – Tâm Thần & Gây Tê",
                    "Áp dụng an toàn thuốc giảm đau – kháng viêm, corticoid và thuốc tác động hệ thần kinh trung ương.",
                    [
                        ("med03_d22_who_analgesic_ladder_paracetamol", "Thang Giảm Đau `WHO`, `Paracetamol` (Ngưỡng An Toàn Gan) & Cơ Chế Giảm Đau Đa Mô Thức", "Ngưỡng tối đa người lớn khỏe mạnh vs suy gan/nghiện rượu, phối hợp giảm đau đa mô thức hậu phẫu giảm nhu cầu Opioid", "Tính ngưỡng giới hạn an toàn Paracetamol cộng dồn từ nhiều chế phẩm thuốc cảm kết hợp", ["paracetamol", "thang_dau_who"], 2),
                        ("med03_d23_nsaids_cox2_gi_cv_renal_risks", "`NSAIDs` Cổ Điển (`Ibuprofen/Diclofenac/Naproxen`) vs Chọn Lọc `COX-2`: Nguy Cơ Dạ Dày – Tim Mạch – Thận", "'Tam giác nguy hại thận' (`ACEi + Lợi tiểu + NSAID`), chống chỉ định trên Sốt xuất huyết `Dengue` & loét dạ dày tiến triển", "Ma trận lựa chọn `NSAID` + bảo vệ dạ dày dựa trên phân tầng nguy cơ tim mạch & tiêu hóa", ["nsaids", "cox2"], 2),
                        ("med03_d24_opioids_naloxone_stewardship", "Thuốc Giảm Đau `Opioid` (`Tramadol/Morphine/Fentanyl`), Đảo Ngược Bằng `Naloxone` & Phòng Ngừa Lệ Thuộc", "Thụ thể `μ`, ức chế hô hấp, táo bón không dung nạp theo thời gian và tam chứng quá liều Opioid cần cứu bằng `Naloxone`", "Quy trình theo dõi nhịp thở và thang an thần ở bệnh nhân đau nặng được dùng Opioid", ["opioid", "naloxone"], 3),
                        ("med03_d25_systemic_corticosteroids_tapering", "`Corticosteroid` Hệ Thống (`Prednisolone/Methylprednisolone/Dexamethasone`): Tương Đương Liều & Giảm Liều Dần", "Khác biệt hoạt tính khoáng corticoid vs chống viêm, ức chế trục `HPA`, hội chứng Cushing do thuốc và quy tắc giảm liều (`Tapering`)", "Bảng quy đổi tương đương 5mg Prednisolone và xử lý cảnh báo suy thượng thận cấp khi ngưng thuốc đột ngột", ["corticoid", "suy_thuong_than"], 3),
                        ("med03_d26_antihistamines_mast_cell_allergy", "Thuốc Kháng `Histamine H1` Thế Hệ 1 vs Thế Hệ 2 (`Cetirizine/Fexofenadine`) & `Epinephrine` Trong Phản Vệ", "Độ thấm hàng rào máu não gây buồn ngủ/kháng cholinergic ở thế hệ 1 (tránh trên người cao tuổi) và cơ chế cứu mạng của Adrenaline", "So sánh vai trò Epinephrine (hàng 1 trong phản vệ) vs Kháng Histamine/Corticoid (chỉ hỗ trợ)", ["khang_histamine", "adrenaline"], 2),
                        ("med03_d27_antiepileptics_neuropathic_pain", "Thuốc Chống Động Kinh (`Valproate/Carbamazepine/Levetiracetam`) & Điều Trị Đau Thần Kinh (`Gabapentin/Pregabalin`)", "Nguy cơ quái thai nặng của `Valproate`, cảnh báo gen `HLA-B*1502` gây `SJS/TEN` với `Carbamazepine` ở người Việt Nam", "Lưu ý kiểm tra tiền sử dị ứng thuốc và yếu tố thai kỳ trước khi kê nhóm chống co giật", ["chong_dong_kinh", "hla_b1502"], 3),
                        ("med03_d28_antidepressants_benzodiazepines_safety", "Thuốc Chống Trầm Cảm (`SSRI/SNRI/TCA`), Hội Chứng `Serotonin` & Cảnh Báo `Benzodiazepine`", "Thời gian khởi phát tác dụng `2–4 tuần`, nguy cơ hội chứng Serotonin khi phối hợp và rủi ro té ngã – lệ thuộc của BZD", "Phân biệt hội chứng Serotonin vs hội chứng an thần kinh ác tính trên ca cấp cứu tâm thần", ["ssri_snri", "hoi_chung_serotonin"], 3),
                        ("med03_d29_local_anesthetics_last_toxicity", "Thuốc Tê Tại Chỗ (`Lidocaine/Bupivacaine`) & Ngộ Độc Thuốc Tê Toàn Thân (`LAST`)", "Cơ chế chặn kênh `Na+` chậm hơn ở mô viêm acid, dấu hiệu sớm tê quanh môi – ù tai và cấp cứu nhũ tương lipid `Intralipid 20%`", "Sơ đồ nhận diện và các bước xử trí khẩn cấp `LAST` khi thực hiện gây tê tiểu phẫu", ["thuoc_te", "last_intralipid"], 3),
                        ("med03_d30_pediatric_geriatric_pharmacology", "Đặc Điểm Dược Lý Ở Trẻ Sơ Sinh/Trẻ Em (`mg/kg`) & Người Cao Tuổi (`Tiêu Chuẩn Beers`)", "Thay đổi tỷ lệ nước/mỡ, men gan chưa trưởng thành ở sơ sinh và nguy cơ đa thuốc (`Polypharmacy`) người già", "Checklist rà soát đơn thuốc giảm thiểu nhóm thuốc kháng cholinergic trên người trên 65 tuổi", ["duoc_ly_nhi", "tieu_chuan_beers"], 2),
                        ("med03_d31_drug_interactions_cyp450_qt", "Tương Tác Thuốc Kinh Điển Qua `CYP450` (Cảm Ứng vs Ức Chế), `P-gp` & Hội Chứng Kéo Dài Khoảng `QT`", "Nhóm cảm ứng mạnh (`Rifampicin/Carbamazepine`) làm mất tác dụng thuốc tránh thai/Warfarin; nhóm ức chế (`Azole/Clarithromycin`)", "Bài tập tra cứu và gỡ bỏ 5 cặp tương tác thuốc nguy hiểm trong 1 đơn thuốc đa chuyên khoa", ["tuong_tac_thuoc", "cyp450"], 3),
                    ],
                    diff="intermediate",
                ),
                _munit(
                    "med03_u04",
                    "Cảnh Giác Dược, Phản Ứng Có Hại (`ADR`) & Đồ Án Tổng Hợp K03",
                    "Hoàn thiện tư duy an toàn dùng thuốc và thẩm định đơn thuốc lâm sàng đa chuyên khoa.",
                    [
                        ("med03_d32_adr_classification_stevens_johnson", "Ôn Tập & Phân Loại Phản Ứng Có Hại Của Thuốc (`ADR` Type A/B), `SJS/TEN` & Báo Cáo Cảnh Giác Dược", "Tổn thương phụ thuộc liều (`Type A`) vs dị ứng miễn dịch không phụ thuộc liều (`Type B`) và dấu hiệu `Nikolsky` trong `SJS/TEN`", "Quy trình xử lý ngay khi nghi ngờ phản ứng dị ứng thuốc nặng niêm mạc – da", ["adr", "canh_giac_duoc"], 3, "review"),
                        ("med03_d33_herbal_otc_supplements_interactions", "Tương Tác Nguy Hiểm Từ Thuốc Không Kê Đơn (`OTC`), Thực Phẩm Chức Năng & Thảo Dược", "Tương tác tăng xuất huyết (`Ginkgo/Tỏi/Nhân sâm + Warfarin`), Corticoid trộn lén trong thuốc xương khớp gia truyền", "Ca lâm sàng suy thượng thận kiểu Cushing do dùng thuốc nam/thuốc gia truyền không rõ nguồn gốc", ["tuong_tac_otc", "corticoid_gia_truyen"], 2),
                        ("med03_d34_prescription_audit_checklist", "Quy Trình 7 Bước Thẩm Định An Toàn Một Đơn Thuốc Ngoại Trú Chuẩn Dược Lâm Sàng", "Kiểm tra đúng người bệnh, đúng chẩn đoán, liều theo `eGFR/cân nặng`, trùng hoạt chất, tương tác và hướng dẫn uống", "Thực hành bắt lỗi 8 sai sót cài sẵn trong 1 đơn thuốc đa bệnh lý (THA + ĐTĐ + Đau khớp)", ["tham_dinh_don_thuoc", "an_toan_ke_don"], 3),
                        ("med03_d35_opioid_antibiotic_stewardship_pitfalls", "Bẫy Kê Đơn Kháng Sinh Phổ Rộng Tràn Lan, Trùng Hoạt Chất `Paracetamol` & Lạm Dụng Corticoid Tiêm", "Hậu quả thực tế từ thói quen kê Corticoid kèm kháng sinh cho mọi ca cảm cúm do virus và tiêm bắp NSAID gây hoại tử cơ", "Checklist 6 thói quen kê đơn rủi ro cao cần loại bỏ ngay từ năm lâm sàng", ["bay_ke_don", "duoc_lam_sang"], 3),
                        ("med03_d36_special_antidotes_essential_list", "Danh Mục 10 Thuốc Giải Độc Đặc Hiệu (`Antidote`) Phải Nhớ Trong Tủ Trực Đa Khoa", "`NAC` (Paracetamol), `Atropine/PAM` (Phospho hữu cơ), `Vitamin K`, `Flumazenil`, `Calcium Gluconate`, `Glucagon`, `Methylene Blue`", "Bảng tra cứu nhanh cơ chế và chỉ định an toàn 10 thuốc giải độc thiết yếu", ["thuoc_giai_doc", "antidote"], 3),
                        ("med03_d37_k03_cap1_antibiotic_selection_4cases", "Capstone K03 (1/6): Biện Luận Chọn Kháng Sinh Theo `PK/PD` Cho 4 Bệnh Cảnh Nhiễm Khuẩn", "Viêm phổi cộng đồng, Viêm bể thận, Nhiễm khuẩn ổ bụng và Nhiễm tụ cầu da trên bệnh nhân có bệnh nền thận", "Hồ sơ biện luận phác đồ kháng sinh kinh nghiệm và kế hoạch xuống thang", ["capstone", "med03_cap1_khang_sinh"], 4, "capstone"),
                        ("med03_d38_k03_cap2_ckd_hepatic_dose_adjust", "Capstone K03 (2/6): Chỉnh Liều 10 Thuốc Thiết Yếu Cho Bệnh Nhân Suy Thận Mạn & Xơ Gan `Child B`", "Tính điều chỉnh liều và loại bỏ thuốc chống chỉ định khỏi đơn bệnh nhân đa bệnh lý", "Bảng điều chỉnh liều an toàn suy gan – suy thận hoàn chỉnh", ["capstone", "med03_cap2_chinh_lieu"], 4, "capstone"),
                        ("med03_d39_k03_cap3_prescription_error_hunt", "Capstone K03 (3/6): Thẩm Định & Sửa 3 Đơn Thuốc Phức Tạp Có Tương Tác `CYP450` / Kéo Dài `QT`", "Phát hiện trùng nhóm, tương tác Macrolide–Statin, tam giác hại thận `NSAID` và đề xuất thay thế an toàn", "Báo cáo hiệu chỉnh đơn thuốc chuẩn dược lâm sàng", ["capstone", "med03_cap3_sua_don"], 4, "capstone"),
                        ("med03_d40_k03_cap4_corticoid_analgesic_plan", "Capstone K03 (4/6): Lập Kế Hoạch Giảm Đau Đa Mô Thức & Lộ Trình Giảm Liều Corticoid", "Xử lý ca đau mạn tính và bệnh nhân dùng Prednisolone kéo dài cần ngưng an toàn không suy thượng thận", "Phác đồ chuyển tiếp giảm liều từng tuần kèm theo dõi dấu hiệu cảnh báo", ["capstone", "med03_cap4_corticoid"], 4, "capstone"),
                        ("med03_d41_k03_cap5_pregnancy_lactation_rx", "Capstone K03 (5/6): Sàng Lọc An Toàn Thuốc Cho Phụ Nữ Mang Thai & Cho Con Bú", "Thay thế thuốc hạ áp, kháng sinh, tuyến giáp và chống động kinh từ nhóm nguy cơ cao sang lựa chọn an toàn thai kỳ", "Bảng chuyển đổi đơn thuốc an toàn thai kỳ đa chuyên khoa", ["capstone", "med03_cap5_thai_ky"], 4, "capstone"),
                        ("med03_d42_k03_cap6_adr_emergency_triage", "Capstone K03 (6/6): Phân Tầng Xử Trí Khi Bệnh Nhân Xuất Hiện Phản Ứng Thuốc Nghi Ngờ `SJS` vs Phản Vệ", "Tách phác đồ ngưng ngay thuốc thủ phạm, đánh giá đường thở và chuyển tuyến hồi sức chuyên sâu", "Lưu đồ xử trí phản ứng thuốc nặng tại tuyến cơ sở", ["capstone", "med03_cap6_adr"], 4, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

# ═══════════════════════════════════════════════════════════════════════════
# K04: Triệu Chứng Học, Xét Nghiệm, ECG & Chẩn Đoán Hình Ảnh Cơ Bản (44 ngày)
# ═══════════════════════════════════════════════════════════════════════════
C04_SPEC = _mcspec(
    "med04_clinical_exam_lab_imaging_diagnostics",
    "Khóa 4: Triệu Chứng Học Lâm Sàng, Xét Nghiệm, Điện Tâm Đồ (`ECG`) & Chẩn Đoán Hình Ảnh Cơ Bản",
    "foundation",
    ["med01_anatomy_physiology_foundations", "med02_pathology_microbiology_immunology"],
    "Triệu chứng học lâm sàng toàn diện, Biện luận xét nghiệm máu – ABG, Điện tâm đồ ECG 12 chuyển đạo, X-quang ngực–bụng–xương & POCUS",
    "Rèn luyện thuần thục 4 kỹ năng khám thực thể, đọc xét nghiệm thường quy, giải mã ECG 12 chuyển đạo và X-quang cơ bản trước khi đi chuyên khoa.",
    [
        make_chapter(
            "med04_c01",
            "Chương 1: Kỹ Năng Hỏi Bệnh, Khám Thực Thể Toàn Diện & Biện Luận Xét Nghiệm – Khí Máu",
            "Khai thác bệnh sử mạch lạc `SOCRATES/OPQRST`, khám đúng 4 bước cơ quan và đọc chuẩn xét nghiệm huyết học – sinh hóa – khí máu.",
            [
                _munit(
                    "med04_u01",
                    "Hỏi Bệnh Sử `SOCRATES`, Khám Sinh Tồn & Khám Thực Thể Tim – Phổi – Bụng – Thần Kinh",
                    "Thành thạo trình tự khám chuẩn mực, phát hiện dấu hiệu sinh tồn nguy kịch và triệu chứng thực thể kinh điển.",
                    [
                        ("med04_d01_history_taking_socrates_opqrst", "Nghệ Thuật Hỏi Bệnh Sử `SOCRATES` / `SAMPLE`, Khai Thác Tiền Sử Dị Ứng – Thuốc & Khám Tổng Trạng", "8 thuộc tính triệu chứng đau, khai thác yếu tố nguy cơ dịch tễ, tri giác (`AVPU/GCS`) và 6 dấu hiệu sinh tồn", "Mẫu phiếu khai thác bệnh sử 1 ca đau ngực/đau bụng không bỏ sót cờ đỏ", ["hoi_benh", "socrates"], 1),
                        ("med04_d02_vital_signs_shock_index_news2", "Diễn Giải Dấu Hiệu Sinh Tồn, `SpO2`, Chỉ Số Sốc (`SI = HR/SBP`) & Thang Cảnh Báo Sớm `NEWS2`", "Nhận biết tụt `SpO2` muộn trong ngộ độc `CO`/thiếu máu nặng, mạch nghịch lý, chênh lệch huyết áp 2 tay", "Thực hành tính điểm `NEWS2` kích hoạt phản ứng nhanh trên 3 bộ sinh tồn giả lập", ["sinh_ton", "news2"], 1),
                        ("med04_d03_cardiovascular_exam_murmurs_jvp", "Khám Tim Mạch Thực Thể: Đo Áp Lực Tĩnh Mạch Cảnh (`JVP`), Rung Miêu & Phân Tích 6 Tiếng Thổi Tim", "Phân biệt thổi tâm thu tống máu (hẹp ĐMC) vs trào ngược (hở 2 lá) và thổi tâm trương kèm nghiệm pháp làm rõ âm thổi", "Bảng tra cứu 6 tiếng thổi van tim theo vị trí, thì, hướng lan và âm sắc", ["kham_tim_mach", "tieng_thoi_tim"], 2),
                        ("med04_d04_respiratory_exam_four_syndromes", "Khám Hô Hấp (`Nhìn – Sờ – Gõ – Nghe`) & Nhận Diện `Hội Chứng 3 Giảm`, Đông Đặc, Tràn Khí", "Phân biệt rung thanh tăng/giảm, gõ đục/vang và ran nổ, ran ẩm, ran rít – ngáy trên phổi", "Bảng đối chiếu 4 hội chứng hô hấp kinh điển tại giường không cần đợi X-quang", ["kham_ho_hap", "hoi_chung_3_giam"], 2),
                        ("med04_d05_abdominal_exam_peritonitis_ascites", "Khám Bụng Thực Thể: Phản Ứng Thành Bụng, Cảm Ứng Phúc Mạc (`Blumberg`), Khám Gan Lách & Gõ Đục Vùng Thấp", "Kỹ thuật khám bụng nhẹ nhàng tránh gồng cơ chủ ý, dấu hiệu `Murphy`, `Rovsing`, `Psoas` và sóng vỗ cổ trướng", "Ca thực hành phân biệt đau thành bụng (`Carnett` dương) với đau nội tạng phúc mạc", ["kham_bung", "cam_ung_phuc_mac"], 2),
                        ("med04_d06_neurological_exam_gcs_nihss_power", "Khám Thần Kinh Chuẩn Mực: `GCS`, Cơ Lực 0–5, Phản Xạ Gân Xương, `Babinski`, Dấu Màng Não & Tiểu Não", "Kỹ thuật khám cổ gượng, `Kernig`, `Brudzinski`, nghiệm pháp `Romberg`, ngón tay chỉ mũi và 12 đôi dây sọ nhanh", "Thực hành chấm điểm `GCS` 3 thành phần (`E-V-M`) và đánh giá cơ lực 5 bậc", ["kham_than_kinh", "gcs_babinski"], 2),
                        ("med04_d07_msk_spine_joint_exam_look_feel_move", "Khám Cơ Xương Khớp & Cột Sống (`Look – Feel – Move`), Nghiệm Pháp `Lasègue` & Khám Khớp Vai/Gối", "Phân biệt đau khớp viêm vs cơ học, đo tầm vận động `ROM`, dấu bập bềnh xương bánh chè, `Lachman` & `Spurling`", "Bảng trình tự khám nhanh 5 khớp lớn (`GALS` screening) trong 3 phút", ["kham_co_xuong_khop", "lasegue"], 2),
                        ("med04_d08_ent_eye_lymph_node_exam", "Khám Khẩn Nhanh Tai – Mũi – Họng, Soi Đáy Mắt – Đồng Tử & Hệ Hạch Ngoại Vi Cho Bác Sĩ Đa Khoa", "Cầm đèn soi tai kéo vành tai người lớn vs trẻ nhỏ, khám họng đánh giá amidan/lệch lưỡi gà, sờ tuyến giáp khi nuốt", "Checklist khám đầu mặt cổ phát hiện sớm chênh lệch đồng tử và hạch thượng đòn cảnh báo", ["kham_tmh", "kham_mat_hach"], 2),
                        ("med04_d09_cbc_anemia_leukocyte_interpretation", "Biện Luận Công Thức Máu (`CBC`): `MCV/RDW/Reticulocyte`, Bạch Cầu Chuyển Trái & Giảm Tiểu Cầu", "Phân biệt thiếu máu hồng cầu nhỏ nhược sắt (Thiếu sắt vs `Thalassemia` qua `Mentzer`), phản ứng dạng bạch cầu và giả giảm tiểu cầu EDTA", "Ca đọc 4 tờ `CBC` đối chiếu hình thái hồng cầu và hướng xét nghiệm kế tiếp", ["cong_thuc_mau", "mcv_rdw"], 2),
                        ("med04_d10_liver_kidney_electrolytes_cardiac_panel", "Xét Nghiệm Sinh Hóa Gan Mật (`AST/ALT/ALP/GGT/Bilirubin`), Thận (`Urea/Cre/eGFR`) & Men Tim (`hs-cTnI`)", "Tỷ lệ `AST/ALT`, phân nhóm hủy tế bào gan vs tắc mật, biến động động học `Troponin` trong nhồi máu cơ tim vs tổn thương cơ tim mạn", "Ca đọc kết quả men gan tăng 10 lần vs tăng ALP/GGT ưu thế kèm định hướng siêu âm mật", ["sinh_hoa_gan_than", "troponin"], 2),
                        ("med04_d11_coagulation_urinalysis_abg_mastery", "Đông Máu (`PT/INR/aPTT/Fibrinogen`), Tổng Phân Tích Nước Tiểu 10 Thông Số & 5 Bước Đọc `ABG`", "Phân tích trụ niệu, nitrit/bạch cầu esterase và quy trình 5 bước giải mã Khí Máu Động Mạch (pH – `PaCO2` – `HCO3-` – Bù trừ – `Anion Gap`)", "Bài tập giải mã trọn vẹn 4 tờ Khí Máu Động Mạch hỗn hợp có tính `Winter` & `Delta Gap`", ["abg_khi_mau", "nuoc_tieu"], 3),
                    ],
                    diff="beginner",
                ),
                _munit(
                    "med04_u02",
                    "Điện Tâm Đồ (`ECG` 12 Chuyển Đạo) & Chẩn Đoán Hình Ảnh Cơ Bản",
                    "Đọc hệ thống được ECG 12 chuyển đạo, X-quang ngực–bụng–xương và nắm chỉ định Siêu âm/CT/MRI.",
                    [
                        ("med04_d12_ecg_physics_leads_normal_axis", "Nguyên Lý `ECG` 12 Chuyển Đạo, Tốc Độ `25 mm/s`, Sóng `P–QRS–T` & Cách Tính Tần Số – Trục Tim", "Vị trí dán chuẩn `V1–V6`, phân vùng chuyển đạo (`Trước/Bên/Dưới`), tính nhịp đều vs không đều và trục điện tim", "Thực hành đo 5 thông số cơ bản trên băng `ECG` bình thường chuẩn", ["ecg_co_ban", "truc_dien_tim"], 2),
                        ("med04_d13_ecg_chamber_enlargement_bbb", "Đọc `ECG` Dày Giãn Buồng Tim (`RVH/LVH Sokolow-Lyon`) & Block Nhánh Phải/Trái (`RBBB/LBBB`)", "Tiêu chuẩn `Sgalbossa` khi nghi nhồi máu cơ tim trên nền `LBBB` có sẵn và dày nhĩ trái/phải (`P phế/P hai lá`)", "Phân biệt `RBBB` vs `LBBB` qua hình thái chữ `M` ở `V1` và `V6`", ["ecg_day_that", "block_nhanh"], 2),
                        ("med04_d14_ecg_ischemia_stemi_territories", "Đọc `ECG` Hội Chứng Vành Cấp: Sóng `T` Tối Cấp, ST Chênh Lên (`STEMI` Theo Vùng), `Wellens` & Soi Gương", "Phân biệt `STEMI` thật với viêm màng ngoài tim lan tỏa, tái cực sớm lành tính và định vị nhánh mạch vành tắc", "Ca phân tích `ECG` ST chênh lên ở `II, III, aVF` kèm chênh xuống soi gương ở `I, aVL`", ["ecg_stemi", "thieu_mau_co_tim"], 3),
                        ("med04_d15_ecg_bradyarrhythmias_av_blocks", "Rối Loạn Nhịp Chậm Trên `ECG`: Suy Nút Xoang, `Block Nhĩ Thất` Độ 1, Độ 2 (`Mobitz I vs II`) & Độ 3", "Cách đo khoảng `PR`, phát hiện sóng `P` bị hụt và phân ly nhĩ thất hoàn toàn cần đặt máy tạo nhịp khẩn", "Bảng phân biệt `Mobitz I` (`Wenckebach`) vs `Mobitz II` nguy cơ tiến triển block độ 3", ["block_nhi_that", "nhip_cham"], 3),
                        ("med04_d16_ecg_tachyarrhythmias_af_svt_vt", "Rối Loạn Nhịp Nhanh: Rung Nhĩ, Cuồng Nhĩ, Nhịp Nhanh Kịch Phát Trên Thất (`SVT`), Nhanh Thất (`VT`) & Rung Thất", "Tiêu chuẩn phân biệt nhịp nhanh phức bộ rộng (`Brugada`), `Wolff-Parkinson-White` (sóng Delta) và `Xoắn Đỉnh`", "Lưu đồ xử trí tiếp cận nhịp nhanh có mạch vs không mạch trên `ECG`", ["rung_nhi", "nhanh_that_vt"], 3),
                        ("med04_d17_ecg_electrolytes_pe_patterns", "Biến Đổi `ECG` Do Rối Loạn Kali – Canxi, Tam Chứng `S1Q3T3` Trong Thuyên Tắc Phổi & Ngộ Độc `Digoxin`", "Sóng `T` cao nhọn → mất `P` → `QRS` dãn rộng trong tăng Kali máu nặng đe dọa ngừng tim, sóng `U` trong hạ Kali", "Nhận diện bộ hình ảnh `ECG` tăng Kali cấp cứu cần tiêm `Calcium Gluconate` bảo vệ cơ tim ngay", ["ecg_tang_kali", "s1q3t3"], 3),
                        ("med04_d18_cxr_systematic_airway_to_lungs", "Đọc X-Quang Ngực Thẳng Có Hệ Thống (`RIPE` & `ABCDE`): Chất Lượng Phim, Phổi, Bóng Tim & Trung Thất", "Kiểm tra cân xứng, hít đủ sâu (`6 cung sườn trước`), xóa bờ tim (`Silhouette Sign`) định vị thùy phổi tổn thương", "Áp dụng dấu hiệu `Silhouette` phân biệt đông đặc thùy giữa phổi phải với thùy dưới", ["xquang_nguc", "silhouette_sign"], 2),
                        ("med04_d19_cxr_pneumonia_pneumothorax_hf", "Hình Ảnh X-Quang Ngực Kinh Điển: Viêm Phổi Thùy, Tràn Khí Màng Phổi, Tràn Dịch, Phù Phổi & Khí Dưới Hoành", "Đường `Damoiseau`, mất vân phổi ngoại vi kèm đẩy lệch khí quản trong tràn khí áp lực, cánh dơi (`Bat-wing`) phù phổi cấp", "So sánh phim X-quang ngực thẳng thủng tạng rỗng (liềm hơi dưới hoành) và tràn khí màng phổi", ["xquang_benh_ly", "liem_hoi_duoi_hoanh"], 3),
                        ("med04_d20_abdominal_xray_obstruction_stones", "X-Quang Bụng Không Chuẩn Bị (`KUB / Đứng`): Mức Nước – Hơi Ruột Non vs Đại Tràng & Sỏi Cản Quang", "Phân biệt quai ruột non xếp chồng giữa bụng vs quai đại tràng có ngấn haustra ngoại vi và hình ảnh `Bồ Câu` xoắn đại tràng", "Ca phân biệt tắc ruột cơ học vs liệt ruột cơ năng trên phim X-quang bụng đứng", ["xquang_bung", "muc_nuoc_hoi"], 3),
                        ("med04_d21_musculoskeletal_xray_basics", "Nguyên Tắc Đọc X-Quang Xương Khớp (`Rule of Twos` — 2 Tư Thế, 2 Khớp, 2 Thời Điểm): Gãy Xương & Trật Khớp", "Đường gãy thấu quang, di lệch chồng ngắn – gập góc – xoay, đường mỡ khuỷu tay (`Sail Sign`) và sụn tiếp hợp trẻ em", "Phân tích phim cổ tay và khớp háng tìm đường gãy kín đáo dễ bị bỏ sót", ["xquang_xuong", "rule_of_twos"], 2),
                        ("med04_d22_pocus_ct_mri_indications_contrast", "Siêu Âm Tại Giường (`eFAST/POCUS`), Chỉ Định `CT` vs `MRI` & An Toàn Thuốc Cản Quang (`eGFR`/Dị Ứng)", "Lựa chọn `CT không cản quang` cấp cứu đột quỵ/chấn thương sọ não vs `MRI` đột quỵ sớm/tủy sống, phòng tổn thương thận do cản quang", "Ma trận chỉ định hình ảnh học tối ưu cho 8 cấp cứu thường gặp tránh lạm dụng tia xạ", ["pocus_efast", "chi_dinh_ct_mri"], 3),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
        make_chapter(
            "med04_c02",
            "Chương 2: Tích Hợp Biện Luận Lâm Sàng, Cận Lâm Sàng & Đồ Án Tổng Hợp K04",
            "Tổng hợp dữ liệu hỏi bệnh, khám thực thể, xét nghiệm, ECG và hình ảnh học để lập chẩn đoán ban đầu chặt chẽ.",
            [
                _munit(
                    "med04_u03",
                    "Biện Luận Đa Dữ Liệu (Khám + Lab + ECG + X-Quang) & Phát Hiện Sai Số",
                    "Thực hành ghép triệu chứng với kết quả cận lâm sàng và tránh bẫy dương/âm giả.",
                    [
                        ("med04_d23_differential_diagnosis_vitals_labs", "Kỹ Thuật Lập Danh Sách 5 Chẩn Đoán Phân Biệt Từ Bộ Tam `Khám – Lab – Hình Ảnh`", "Phân tầng theo 2 trục: nguyên nhân phổ biến nhất vs nguyên nhân đe dọa tính mạng nhanh nhất cần loại trừ trước", "Ma trận phân tầng chẩn đoán cho bệnh nhân vào viện vì khó thở cấp", ["chan_doan_phan_biet", "bien_luan_lab"], 3),
                        ("med04_d24_sensitivity_specificity_roc_bayesian", "Ứng Dụng Độ Nhạy (`SnNOut`), Độ Đặc Hiệu (`SpPIn`), Giá Trị Tiên Đoán (`PPV/NPV`) & Xác Suất Tiền Nghiệm", "Vì sao xét nghiệm `D-Dimer` âm tính giúp loại trừ `PE` khi xác suất tiền nghiệm thấp nhưng dương tính không đủ chẩn đoán xác định", "Tính xác suất hậu nghiệm sau xét nghiệm nhanh khi tỷ lệ lưu hành thay đổi", ["do_nhay_dac_hieu", "bayesian_lam_sang"], 3),
                        ("med04_d25_cardio_chest_pain_diag_integration", "Tích Hợp Khám + `ECG` + `Troponin` + `D-Dimer` + X-Quang Ngực Trong Tiếp Cận Đau Ngực Cấp", "Loại trừ `6` sát thủ đau ngực (NMCT, bóc tách ĐMC, thuyên tắc phổi, tràn khí áp lực, vỡ thực quản, chèn ép tim)", "Ca ghép mạch 3 bệnh án đau ngực cấp dựa vào động học men tim và băng `ECG`", ["tich_hop_dau_nguc", "6_sat_thu"], 3),
                        ("med04_d26_abdominal_pain_lab_imaging_bridge", "Tích Hợp Khám Bụng + `Lipase` + `LFTs` + `β-hCG` + Siêu Âm/X-Quang Trong Đau Bụng Cấp", "Bắt buộc thử thai `β-hCG` ở mọi phụ nữ trong độ tuổi sinh đẻ đau bụng hạ vị và ưu tiên siêu âm bụng trước `CT`", "Lưu đồ biện luận cận lâm sàng đau bụng hố chậu phải vs thượng vị", ["tich_hop_dau_bung", "beta_hcg"], 3),
                        ("med04_d27_fever_sepsis_labs_cultures_crp_pct", "Biện Luận `CRP`, `Procalcitonin`, `Lactate` & Bạch Cầu Khi Đánh Giá Nhiễm Khuẩn – Huyết", "Khác biệt động học `CRP` vs `PCT` trong nhiễm khuẩn vs virus và vai trò `Lactate > 2 mmol/L` đánh dấu giảm tưới máu mô", "Ca theo dõi đáp ứng kháng sinh qua giảm `Procalcitonin` và độ thanh thải `Lactate`", ["crp_pct_lactate", "nhiem_khuan"], 3),
                        ("med04_d28_neuro_stroke_ct_mri_integration", "Tích Hợp `FAST/NIHSS` + Đường Huyết Mao Mạch + `CT Sọ Không Cản Quang` Trong Đột Quỵ Cấp", "Lý do bắt buộc bấm đường huyết mao mạch trước `CT` (tránh nhầm hạ đường huyết giả đột quỵ) và mục đích `CT` loại trừ xuất huyết não", "Quy trình giờ vàng 60 phút cấp cứu nghi đột quỵ từ tiếp nhận đến chụp `CT`", ["ct_dot_quy", "duong_huyet_mao_mach"], 3),
                        ("med04_d29_ent_neck_ct_endoscopy_indications", "Chỉ Định Nội Soi Tai Mũi Họng Ống Mềm, Thính Lực Đồ & `CT Xoang/Xương Đá` Cho Đa Khoa", "Khi nào viêm mũi xoang chỉ cần lâm sàng vs cần chụp `CT` không cản quang cửa sổ xương hoặc nội soi tìm u vòm", "Bảng tiêu chí chuyển gửi nội soi TMH sớm đối với khàn tiếng và nghẹt mũi một bên kéo dài", ["noi_soi_tmh", "ct_xoang"], 2),
                        ("med04_d30_ortho_xray_mri_ct_selection", "Lựa Chọn X-Quang Thẳng–Nghiêng vs `CT 3D` Gãy Nội Khớp vs `MRI` Dây Chằng – Đĩa Đệm Cột Sống", "Hiểu giới hạn X-quang (dễ sót gãy xương thuyền tuần đầu, gãy mệt, thoát vị đĩa đệm) để chỉ định `MRI` đúng lúc", "Ví dụ chọn phương tiện hình ảnh cho 4 chấn thương khớp vai – gối – cổ tay – cột sống", ["hinh_anh_xuong_khop", "mri_cot_song"], 2),
                        ("med04_d31_csf_pleural_ascitic_fluid_analysis", "Biện Luận Kết Quả Dịch Chọc Dò: Dịch Não Tủy (`Meningitis`), Dịch Màng Phổi (`Light`) & Dịch Màng Bụng (`SAAG`)", "Phân biệt viêm màng não vi khuẩn (glucose giảm sâu, đạm cao, đa nhân), lao (lympho, đường giảm vừa) và virus", "Bảng giải mã đồng thời 3 mẫu dịch chọc dò (não tủy, màng phổi, cổ trướng `SAAG >= 1.1`)", ["dich_nao_tuy", "saag"], 3),
                        ("med04_d32_pediatric_lab_imaging_differences", "Đặc Thù Chỉ Số Xét Nghiệm & Hình Ảnh Ở Trẻ Em So Với Người Lớn (Đừng Đọc Nhầm Giá Trị Tham Chiếu!)", "Bạch cầu – hemoglobin sinh lý thay đổi theo lứa tuổi, bóng tuyến ức trên X-quang ngực nhũ nhi dễ nhầm khối u trung thất", "Bảng đối chiếu 6 sai lầm hay gặp khi áp dụng ngưỡng người lớn lên xét nghiệm nhi khoa", ["xet_nghiem_nhi", "tuyen_uc"], 2),
                        ("med04_d33_pitfalls_lab_artifacts_treating_numbers", "Bẫy Tiền Phân Tích (`Hemolysis` Tăng Kali Giả, Lấy Máu Qua Đường Truyền) & Sai Lầm 'Điều Trị Tờ Giấy'", "Nhận biết tăng Kali giả do vỡ hồng cầu khi garo lâu và ưu tiên điều trị bệnh nhân thay vì chỉnh thông số máy đơn thuần", "Checklist 6 bước kiểm chứng kết quả cận lâm sàng bất ngờ trước khi can thiệp khẩn", ["bay_xet_nghiem", "kali_gia"], 3),
                    ],
                    diff="intermediate",
                ),
                _munit(
                    "med04_u04",
                    "Thực Hành Ghi Hồ Sơ Bệnh Án & Đồ Án Tổng Hợp K04",
                    "Tổng hợp kỹ năng khám, đọc xét nghiệm, ECG và hình ảnh thành bệnh án đa khoa hoàn chỉnh.",
                    [
                        ("med04_d34_medical_record_soap_presentation", "Ôn Tập Chuỗi Bệnh Án Y Khoa Chuẩn & Kỹ Thuật Trình Bày Giao Ban Súc Tích `3 Phút`", "Sắp xếp `Tóm tắt bệnh án`, `Đặt vấn đề`, `Biện luận chẩn đoán sơ bộ` và `Kế hoạch theo dõi` chuẩn bệnh viện", "Thực hành tóm tắt 1 ca bệnh nội – ngoại tổng hợp thành báo cáo giao ban 1 trang", ["benh_an_y_khoa", "giao_ban"], 2, "review"),
                        ("med04_d35_k04_cap1_ecg_12_lead_gauntlet", "Capstone K04 (1/10): Đọc & Chẩn Đoán 6 Băng Điện Tâm Đồ `ECG` Kinh Điển Phòng Cấp Cứu", "Giải mã nhịp, trục, `STEMI` thành trước/dưới, rung nhĩ đáp ứng nhanh, block độ 3 và tăng Kali nặng", "Bộ hồ sơ đọc 6 băng `ECG` kèm hướng xử trí ban đầu", ["capstone", "med04_cap1_ecg"], 4, "capstone"),
                        ("med04_d36_k04_cap2_abg_electrolyte_master", "Capstone K04 (2/10): Giải Mã 5 Tờ Khí Máu Động Mạch `ABG` & Điện Giải Đồ Hỗn Hợp", "Tính bù trừ, khoảng trống Anion, `Delta-Delta` và xác định rối loạn kép thực tế", "Bảng phân tích toan kiềm – điện giải 5 ca hồi sức", ["capstone", "med04_cap2_abg"], 4, "capstone"),
                        ("med04_d37_k04_cap3_cxr_abdominal_xray_cases", "Capstone K04 (3/10): Biện Luận 5 Phim X-Quang Ngực & Bụng Đứng Kết Hợp Bệnh Sử", "Đọc có hệ thống phát hiện tràn khí màng phổi, viêm phổi thùy, phù phổi, liềm hơi và tắc ruột", "Phiếu đọc X-quang chuẩn 5 ca kèm cờ đỏ cần báo bác sĩ trực", ["capstone", "med04_cap3_xquang"], 4, "capstone"),
                        ("med04_d38_k04_cap4_cbc_biochem_fluid_panel", "Capstone K04 (4/10): Biện Luận `CBC`, Sinh Hóa Gan–Thận & Dịch Chọc Dò Trên 4 Bệnh Cảnh", "Liên kết các thông số huyết học, men gan, `eGFR` và `DNT/SAAG` thành kết luận định hướng", "Báo cáo phân tích cận lâm sàng 4 ca tổng hợp", ["capstone", "med04_cap4_huyet_hoc"], 4, "capstone"),
                        ("med04_d39_k04_cap5_cardio_chest_exam_vignette", "Capstone K04 (5/10): Thực Hành Khám & Biện Luận Ca Đau Ngực – Khó Thở Từ Triệu Chứng Đến `ECG`", "Kết nối khám tiếng tim/JVP/ran phổi với `Troponin` và X-quang tim phổi", "Bệnh án biện luận tim mạch – hô hấp hoàn chỉnh", ["capstone", "med04_cap5_tim_phoi"], 4, "capstone"),
                        ("med04_d40_k04_cap6_acute_abdomen_diag_workup", "Capstone K04 (6/10): Khám Bụng Cấp & Lập Kế Hoạch Cận Lâm Sàng Không Bỏ Sót Thai Ngoài Tử Cung", "Phối hợp khám ngoại khoa, `β-hCG`, `Lipase` và `POCUS` phân tầng bụng cấp", "Bệnh án chẩn đoán phân biệt bụng cấp hoàn chỉnh", ["capstone", "med04_cap6_bung_cap"], 4, "capstone"),
                        ("med04_d41_k04_cap7_neuro_gcs_nihss_workup", "Capstone K04 (7/10): Đánh Giá Thần Kinh Nhanh, Phân Định `UMN/LMN` & Chỉ Định `CT/DNT` An Toàn", "Phân biệt liệt ngoại biên, liệt tủy và đột quỵ bán cầu kèm kiểm tra chống chỉ định chọc dò tủy", "Phiếu lượng giá thần kinh định khu chuẩn", ["capstone", "med04_cap7_than_kinh"], 4, "capstone"),
                        ("med04_d42_k04_cap8_ortho_xray_rule_of_twos", "Capstone K04 (8/10): Đọc X-Quang Chấn Thương Chi & Phát Hiện 5 Tổn Thương Dễ Bỏ Sót", "Kiểm tra khe khớp, xương thuyền, cổ xương đùi không di lệch và khớp cùng chậu", "Checklist đọc X-quang chấn thương an toàn", ["capstone", "med04_cap8_xuong"], 4, "capstone"),
                        ("med04_d43_k04_cap9_pocus_efast_decision", "Capstone K04 (9/10): Tích Hợp Siêu Âm `eFAST` Tại Giường & Phân Luồng Chẩn Đoán Hình Ảnh Khẩn", "Xác định dịch tự do màng ngoài tim/Morrison/Douglas và khí màng phổi nhanh tại giường", "Quy trình quyết định hình ảnh học cấp cứu tại khoa Khám bệnh", ["capstone", "med04_cap9_pocus"], 4, "capstone"),
                        ("med04_d44_k04_cap10_full_diagnostic_dossier", "Capstone K04 (10/10): Hoàn Thiện Bộ Bệnh Án Tiền Lâm Sàng Tổng Hợp 4 Hệ Cơ Quan", "Tích hợp hỏi bệnh `SOCRATES`, khám thực thể, `CBC`, sinh hóa, `ABG`, `ECG` và X-quang vào 1 hồ sơ chuẩn", "Bộ bệnh án Y3–Y4 mẫu chuẩn bị bước vào lâm sàng nội–ngoại–sản–nhi", ["capstone", "med04_cap10_tong_hop"], 4, "capstone"),
                    ],
                    diff="intermediate",
                ),
            ],
        ),
    ],
)

COURSES_PART1: list[dict[str, Any]] = [C01_SPEC, C02_SPEC, C03_SPEC, C04_SPEC]
