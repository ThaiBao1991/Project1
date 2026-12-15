"""Literary Anthology Curator for Academy #15 (`a12_world_storytelling_v6`).

Transforms the raw curriculum specs (`c01..c14`) into a Pure Literary Book Edition V2:
  1. Strips ~190 dry IT/exam scaffolding days (`Khung Giải Phẫu 5 Tầng`, `Ôn Tập`,
     `Capstone 1/5..5/5`, game/B2B drill labs), leaving ~655+ genuine stories & essays.
  2. Attaches `plot_anchors` to iconic stories so Web AI / API never hallucinates
     famous plot points (e.g. *Trạng Quỳnh Mầm Đá* serving cold rice + fermented soy
     sauce, NOT eating boiled stone).
  3. Cleans technical jargon and backticks from titles so TOC reads like a classic anthology.
  4. Closes each of the 14 volumes with 1 serene *Trà Đàm & Lời Bạt Quyển* (`lesson_type="epilogue"`).
"""

from __future__ import annotations

import copy
import re
from typing import Any

from thuvien_giaotrinh_v6.v6_library_builder import make_day, make_unit

_META_TITLE_KEYWORDS = (
    "khung giải phẫu",
    "ôn tập",
    "capstone",
    "đại đồ án",
    "từ điển sống",
    "hồ sơ worldbuilding",
    "bộ quy trình",
    "bộ thẻ hùng biện",
    "hình thái học propp",
    "hệ thống phân loại atu",
    "ma trận phân loại",
    "kiểm định năng lực",
)

_C14_KEEP_TOPIC_IDS = frozenset({
    "ws14_d01_30s_story_architecture_hook_shift",
    "ws14_d04_bridging_transitions_from_small_talk",
    "ws14_d05_anti_pedantry_zero_name_dropping",
    "ws14_d06_aristotle_ethos_pathos_logos_story",
    "ws14_d07_kairos_the_decisive_moment",
    "ws14_d08_pacing_voice_silence_eye_contact",
    "ws14_d09_self_deprecating_wit_and_disarming",
    "ws14_d10_handling_hostile_questions_and_corrections",
    "ws14_d15_unreliable_narrator_and_rashomon",
    "ws14_d17_cinema_three_act_and_kishotenketsu",
    "ws14_d18_cinema_subtext_and_iceberg_dialogue",
    "ws14_d44_personal_signature_story_craft",
})

PLOT_ANCHORS: list[tuple[tuple[str, ...], str]] = [
    (
        ("mầm đá", "mam_da"),
        "Trạng Quỳnh nhận lời dâng món 'mầm đá' chưa từng có, sai người ninh đá xanh từ sáng tới khuya để chúa Trịnh đói lả; "
        "khi dọn ra KHÔNG ăn cục đá mà dọn lọ tương (nói trại là tương 'đại phong') với cơm nguội ăn lót dạ trong lúc chờ, "
        "khiến chúa ăn lấy ăn để khen ngon tuyệt trần; Trạng mới tâu thật: món ngon nhất thiên hạ chính là lúc đói (hoặc nói trại 'đại phong' là gió lớn -> đổ chùa -> tượng lo -> lọ tương).",
    ),
    (
        ("nhị đào sát tam sĩ", "er_tao_sha"),
        "Án Tử (Án Anh) hiến kế cho Tề Cảnh Công ban đúng 2 quả đào cho 3 dũng sĩ kiêu ngạo là Công Tôn Tiệp, Điền Khai Cương và Cổ Dã Tử "
        "theo công lao lớn nhất; hai người đầu kể công bắt hổ/đánh giặc cầm 2 quả đào trước, Cổ Dã Tử kể công chém giải/thủy quái dưới Hoàng Hà đòi đào; "
        "hai người trước thẹn vì tham sống tranh công bèn rút gươm tự vẫn, Cổ Dã Tử thấy bạn chết vì mình cũng tự sát theo.",
    ),
    (
        ("kê minh cẩu đạo", "ke_minh_cau_dao"),
        "Mạnh Thường Quân (Điền Văn) bị Tần Chiêu Vương giữ lại Tần, nhờ thực khách tài trộm vặt (cẩu đạo) lẻn vào kho cung Tần lấy lại chiếc áo hồ bạch cừu quý "
        "tặng ái thiếp của vua Tần để xin thả; khi chạy tới cửa ải Hàm Cốc nửa đêm cửa chưa mở (lệ gà gáy mới mở ải), một thực khách khác giả tiếng gà gáy "
        "kéo theo đàn gà quanh vùng gáy ran khiến lính ải mở cổng kịp thoát thân trước khi quân Tần đuổi tới.",
    ),
    (
        ("khuất nguyên", "ngư phủ"),
        "Khuất Nguyên sau khi bị đày ra bờ sông Mịch La, hình dung tiều tụy gặp ông lão đánh cá (Ngư Phủ từ); "
        "Khuất Nguyên than 'Cử thế giai trọc, ngã độc thanh; chúng nhân giai túy, ngã độc tỉnh' (Đời đục cả một mình ta trong, người say cả một mình ta tỉnh); "
        "ông lão khuyên 'Thương Lương chi thủy thanh hề, khả dĩ trạc ngô anh; Thương Lương chi thủy trọc hề, khả dĩ trạc ngô túc' (nước trong giặt dải mũ, nước đục rửa chân) rồi chèo thuyền hát bỏ đi.",
    ),
    (
        ("ba cái sàng", "three_sieves", "socrates"),
        "Người quen hớt hải chạy tới định kể cho Socrates nghe chuyện xấu của một người bạn; Socrates chặn lại hỏi đã lọc tin qua 'Ba cái sàng' chưa: "
        "(1) Sàng Sự Thật (chắc chắn 100% đúng không?), (2) Sàng Tốt Đẹp (điều sắp nói có tốt đẹp không?), (3) Sàng Hữu Ích (có ích gì cho tôi hoặc người nghe không?); "
        "cả ba đều 'Không' thì chôn chuyện đó luôn, khỏi kể.",
    ),
    (
        ("cô bé quàng khăn đỏ", "red_riding_hood"),
        "Đối chiếu rõ 2 dị bản gốc kinh điển: bản Charles Perrault (1697) kết thúc bi kịch — Sói ăn thịt cả hai bà cháu, KHÔNG có bác thợ săn cứu; "
        "bản Anh em nhà Grimm (1812) thêm bác thợ săn rạch bụng sói cứu hai bà cháu, đổ đầy đá vào bụng sói rồi khâu lại (và còn phần kết Cô bé tự trị con sói thứ hai).",
    ),
    (
        ("tôi tư duy", "descartes", "cogito"),
        "Đêm tháng 11/1619 bên lò sưởi ấm áp giữa mùa đông xứ Đức, René Descartes thực hành 'hoài nghi phương pháp luận' nghi ngờ mọi giác quan và cả thực tại bên ngoài, "
        "chỉ thấy một điều không thể nghi ngờ là chính chủ thể đang nghi ngờ/suy tư ấy -> 'Cogito, ergo sum' (Je pense, donc je suis — Tôi tư duy, nên tôi tồn tại).",
    ),
    (
        ("nhị thập tứ hiếu", "lão lai tử", "quách cự"),
        "Tác phẩm do Quách Cư Nghiệp (đời Nguyên) biên soạn 24 tấm gương hiếu thảo (như Thuấn cày ruộng, Hoàng Hương quạt gối ấm chăn, Lão Lai Tử 70 tuổi mặc áo sặc sỡ múa làm vui cha mẹ, "
        "Mạnh Tông khóc măng mùa đông), đồng thời giữ góc nhìn nhân văn hiện đại phê phán các chi tiết cực đoan thời phong kiến (như Quách Cự định chôn con vì mẹ hay Ngô Mãnh phơi mình cho muỗi đốt).",
    ),
]


_EPILOGUE_SPECS: dict[int, tuple[str, str, str, list[str]]] = {
    1: ("Khí Tiết Kẻ Sĩ Thời Xuân Thu", "Nhìn lại mạch mưu lược Án Tử, chí hướng Tô Mã Thiên, danh dự Quản–Bão và bi kịch anh hùng Chiến Quốc.", "Tản văn khép lại trang sử Xuân Thu – Sử Ký", ["xuan_thu_bach_gia", "han_vu_de", "liet_truyen"]),
    2: ("Khoảng Lặng Triết Lý Bách Gia Chư Tử", "Chiêm nghiệm lại tiếng hát Ngư Phủ, giấc mộng hồ điệp Trang Tử và sự ung dung trước được mất.", "Khúc vĩ thanh cho chư tử thời Tiên Tần", ["bach_gia_chu_tu", "ngu_phu_thuong_luong", "ung_dung"]),
    3: ("Nghĩa Tình Gia Đạo Và Phong Thái Ngụy Tấn", "Tổng hòa giá trị hiếu thuận nhân bản cùng nét tài hoa thanh thoát của danh sĩ Lục Triều.", "Lời bạt về tình thân và phong độ kẻ sĩ", ["hieu_thuan_nhan_ban", "luc_trieu_thanh_dam", "phong_thai"]),
    4: ("Thế Cờ Trị Quốc Và Đạo Buôn Xưa", "Gợi nhớ bài học dụng nhân thời Hán Đường Tống Minh cùng cái tâm minh bạch của thương nhân Tấn–Huy.", "Khúc kết về mưu lược kinh bang tế thế", ["tri_quoc_an_dan", "tan_huy_thuong_dao", "duong_thai_tong"]),
    5: ("Hồn Thiêng Sử Việt Qua Từng Giai Thoại", "Lắng nghe âm vang Đông A, chữ tâm Nguyễn Trãi và khí phách trí thức nước Việt ngàn năm.", "Trang kết tri ân tiền nhân đất Việt", ["dong_a_hao_khi", "tri_thuc_viet", "su_ky_nuoc_nam"]),
    6: ("Ánh Sáng Lý Tính Phương Tây", "Lần theo dấu chân tư duy từ tòa án Socrates, thùng gỗ Diogenes đến lò sưởi Descartes.", "Tản văn về hành trình đi tìm chân lý phương Tây", ["ly_tinh_athens", "khac_ky_la_ma", "khai_sang_chau_au"]),
    7: ("Sức Sống Của Những Ẩn Dụ Hy Lạp La Mã", "Điểm lại sợi chỉ đỏ từ gót chân Achilles, nút thắt Gordian đến dòng sông Rubicon không quay đầu.", "Bản tổng hợp biểu tượng ngôn ngữ cổ điển", ["an_du_co_dien", "huyen_su_la_ma", "thanh_ngu_latin"]),
    8: ("Ngọn Lửa Tò Mò Của Các Nhà Bác Học", "Suy ngẫm về những giây phút lóe sáng kỳ diệu từ bồn tắm Archimedes tới bài giảng Feynman.", "Khúc ca tôn vinh tinh thần khám phá khoa học", ["phat_minh_khoa_hoc", "tinh_than_quan_sat", "tu_duy_thuc_nghiem"]),
    9: ("Cội Nguồn Vũ Trụ Trong Thần Thoại Nhân Loại", "Gom lại ký ức thiêng liêng của tổ tiên loài người từ Olympus, Asgard, sông Nile đến đất Việt.", "Vĩ thanh thế giới chư thần và anh hùng", ["sang_the_ky_tich", "bac_au_ai_cap", "anh_hung_than_thoai"]),
    10: ("Chiếc Hộp Ký Ức Cổ Tích Đa Quốc Gia", "Nhìn lại những phép ẩn dụ trưởng thành sâu kín đằng sau trang truyện Grimm, Andersen và cổ tích Việt.", "Tản văn về phép màu và bản chất con người", ["di_ban_truyen_dan_gian", "y_nghia_truong_thanh", "phuc_huu_thien_luong"]),
    11: ("Tiếng Cười Thâm Thúy Làm Dịu Thế Gian", "Nhớ lại nụ cười hóm hỉnh của Trạng Quỳnh, thầy đồ Afandi, Oscar Wilde và Mark Twain trước thói đời.", "Lời bạt về trí tuệ đằng sau tiếng cười thanh lịch", ["tieu_lam_bac_hoc", "cham_biem_thanh_lich", "di_dom_phuong_dong"]),
    12: ("Khu Vườn Ngụ Ngôn Và Truyền Thuyết Cổ", "Ghi nhớ bài học giản dị mà sâu xa từ loài vật nhà Aesop, Kinh Bách Dụ đến những điển tích Kinh Thánh.", "Khúc lắng đọng về ẩn dụ luân lý nhân sinh", ["ngu_ngon_the_gioi", "truyen_thuyet_phuong_tay", "dien_tich_van_hoa"]),
    13: ("Tài Hoa Nghệ Sĩ Và Những Nghịch Lý Kỳ Diệu", "Gặp lại nét ngang tàng của văn nhân nghệ sĩ bên những nghịch lý logic thách thức trực giác.", "Tản văn giao thoa giữa cái đẹp và tư duy sắc bén", ["tai_hoa_nghe_thuat", "kinh_doanh_nhan_van", "nghich_ly_tu_duy"]),
    14: ("Gấp Trang Sách Cuối Để Kể Chuyện Giữa Đời", "Khép lại hành trình 14 quyển bằng lời nhắn giữ sự chân thành, điềm đạm và duyên ngầm trong từng lời nói.", "Lời bạt kết thúc toàn bộ Đại Bách Khoa Truyện", ["gap_trang_sach_cuoi", "van_hoa_doi_thoai", "chieu_sau_tu_duy"]),
}


def _clean_literary_title(title: str) -> str:
    t = re.sub(r"`([^`]+)`", r"\1", str(title or "").strip())
    # Strip capstone / review / course-day labels left over in chapter or day titles
    t = re.sub(r",?\s*&?\s*Capstone\s+(?:Quyển|Khóa)\s+\d+(?:\s*\(\d+\s*ngày\))?", "", t, flags=re.IGNORECASE)
    t = re.sub(r"^Ôn Tập Liên Quyển Toàn Bộ 14 Khóa\s*&?\s*", "", t, flags=re.IGNORECASE)
    t = re.sub(r"\s*&?\s*Đại Đồ Án Tổng Hợp[^()]*(\(\d+\s*Ngày\))?", " & Nghệ Thuật Kết Nối Tri Thức", t, flags=re.IGNORECASE)
    replacements = [
        (" & Ứng Dụng Xây Game Lore", ""),
        (" & Ứng Dụng Phim/Game", ""),
        (" & Xây Bi Kịch Game/Phim", ""),
        (" Trong Thiết Kế Game", ""),
        (" Trong Đàm Phán B2B", " Trong Đàm Phán"),
        (" (Anti-Pedantry)", ""),
        (" ('Save the Room')", ""),
        (" (Three-Act) vs 4 Nhịp Á Đông (Kishōtenketsu)", " Tây Phương vs 4 Nhịp Á Đông"),
        (" (Unreliable Narrator)", ""),
        (" (Signature Story)", ""),
        (", & Capstone", ""),
        (" & Capstone", ""),
    ]
    for old, new in replacements:
        t = t.replace(old, new)
    t = re.sub(r"\s{2,}", " ", t).strip(" :-,")
    return t


def _match_plot_anchor(title: str, scope: str, tid: str) -> str:
    hay = f"{title} {scope} {tid}".casefold()
    for keys, anchor in PLOT_ANCHORS:
        if any(k in hay for k in keys):
            return anchor
    return ""


def _should_drop_day(d: dict[str, Any], is_c14: bool) -> bool:
    lt = str(d.get("lesson_type") or "").casefold()
    if lt in ("review", "capstone"):
        return True
    tid = str(d.get("topic_id") or "")
    title_low = str(d.get("title") or "").casefold()
    if any(kw in title_low for kw in _META_TITLE_KEYWORDS):
        return True
    if is_c14 and tid not in _C14_KEEP_TOPIC_IDS:
        return True
    return False


def _make_epilogue_day(vol_idx: int, course_title: str, cid: str, kept_titles: list[str]) -> dict[str, Any]:
    ep_title, ep_scope_base, ep_proj, ep_kws = _EPILOGUE_SPECS.get(
        vol_idx,
        (f"Vĩ Thanh Quyển {vol_idx}", course_title, f"Tổng kết tinh hoa Quyển {vol_idx}", [f"vi_thanh_{vol_idx}", cid]),
    )
    sample_names = "; ".join(kept_titles[:3]) if kept_titles else course_title
    ep = make_day(
        f"{cid}_epilogue_{vol_idx:02d}",
        ep_title,
        f"{ep_scope_base} Qua những hình ảnh tiêu biểu như: {sample_names}.",
        ep_proj,
        keywords=ep_kws,
        difficulty=2,
        lesson_type="epilogue",
        archetype="research_humanities_lang",
        pedagogy_mode="literary_anthology",
    )
    ep["visual_spec"] = {
        "needed": False,
        "type": "photo_wiki",
        "kind": "illustration",
        "description": ep_title,
        "queries": [f"classical literature {ep_kws[0]}", "historical book ink painting"],
    }
    return ep


def curate_literary_courses(course_specs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return curated pure-literary V2 copies of all 14 courses (`c01..c14`)."""
    curated_list: list[dict[str, Any]] = []

    for idx, raw_spec in enumerate(course_specs, start=1):
        spec = copy.deepcopy(raw_spec)
        cid = str(spec["course_id"])
        is_c14 = cid == "ws14_eloquent_storytelling_capstone" or idx == 14
        spec["pedagogy_mode"] = "literary_anthology"
        spec["archetype"] = "research_humanities_lang"
        spec["prerequisites_courses"] = []

        if is_c14:
            spec["title"] = "Quyển 14: Nghệ Thuật Kể Chuyện Giao Tiếp, Điển Tích Hùng Biện & Lời Bạt Toàn Bộ"
            spec["summary"] = (
                "Khép lại Đại Bách Khoa bằng những trang tản văn tinh tế về nhịp điệu kể chuyện 30 giây, "
                "cách bắc cầu tự nhiên không khoe chữ, hài hước tự trào, nghệ thuật đối đáp thanh lịch và lời bạt toàn thư."
            )

        new_chapters: list[dict[str, Any]] = []
        kept_titles: list[str] = []

        for ch in spec.get("chapters") or []:
            ch_title = _clean_literary_title(str(ch.get("title") or ""))
            ch_title = ch_title.replace("Capstone Toàn Khóa", "Hùng Biện & Lời Kết")
            new_units: list[dict[str, Any]] = []

            for u in ch.get("units") or []:
                kept_days: list[dict[str, Any]] = []
                for d in u.get("days") or []:
                    if _should_drop_day(d, is_c14):
                        continue
                    nd = copy.deepcopy(d)
                    nd["title"] = _clean_literary_title(nd.get("title", ""))
                    nd["in_scope"] = re.sub(
                        r"(?:5 tầng giải phẫu|khung giải phẫu 5 tầng|ứng dụng xây game/phim|bài học thiết kế game lore)",
                        "chiêm nghiệm nhân sinh và nghệ thuật kể chuyện giao tiếp",
                        str(nd.get("in_scope") or ""),
                        flags=re.IGNORECASE,
                    ).strip()
                    nd["pedagogy_mode"] = "literary_anthology"
                    nd["lesson_type"] = "concept" if str(nd.get("lesson_type") or "") in ("review", "capstone") else str(nd.get("lesson_type") or "concept")
                    nd["kind"] = "lesson"
                    nd["visual_spec"] = {
                        "needed": False,
                        "type": "photo_wiki",
                        "kind": "illustration",
                        "description": f"Tranh lịch sử / minh họa nghệ thuật cho: {nd['title']}",
                        "queries": list((nd.get("visual_spec") or {}).get("queries") or [nd["title"][:45]]),
                    }
                    anchor = _match_plot_anchor(nd["title"], nd["in_scope"], str(nd.get("topic_id") or ""))
                    if anchor:
                        nd["plot_anchors"] = anchor
                    kept_titles.append(nd["title"])
                    kept_days.append(nd)

                if kept_days:
                    nu = copy.deepcopy(u)
                    nu["title"] = _clean_literary_title(nu.get("title", ""))
                    nu["days"] = kept_days
                    nu["split_strategy"] = "component" if len(kept_days) > 1 else "single"
                    new_units.append(nu)

            if new_units:
                nch = copy.deepcopy(ch)
                nch["title"] = ch_title
                nch["units"] = new_units
                new_chapters.append(nch)

        # In Quyển 14, append 2 classic historical eloquence anecdotes verified 0-dup against Vol 1-13
        if is_c14 and new_chapters:
            eloquence_extra = [
                make_day(
                    "ws14_eloq_su_khoang_candle",
                    "Sư Khoáng & Tấn Bình Công: Ánh Đuốc Tuổi Bảy Mươi Đừng Ngại Khởi Đầu Muộn",
                    "Cốt truyện Tấn Bình Công than mình đã bảy mươi tuổi sợ học không kịp, nhạc sư mù Sư Khoáng ví đời người như đi trong đêm: sao không thắp nến mà đi?; tâm lý phá rào cản tuổi tác và nghệ thuật khuyên khéo bậc bề trên.",
                    "Câu chuyện Sư Khoáng thắp đuốc khuyên Tấn Bình Công kèm nghệ thuật gieo lời động viên tinh tế.",
                    keywords=["su_khoang", "tan_binh_cong", "khoi_dau_muon"],
                    difficulty=1,
                    lesson_type="concept",
                    archetype="research_humanities_lang",
                    pedagogy_mode="literary_anthology",
                    plot_anchors="Tấn Bình Công nói: 'Ta năm nay bảy mươi tuổi, muốn học sợ đã muộn.' Nhạc sư mù Sư Khoáng đáp: 'Sao không thắp đuốc lên?' Vua giận tưởng bị châm chọc, Sư Khoáng thưa: 'Kẻ làm tôi sao dám đùa với vua! Thiếu nhi ham học như mặt trời ban mai, tráng niên ham học như mặt trời giữa trưa, tuổi già ham học như thắp đuốc đi đêm — thắp đuốc tuy sáng không bằng ban ngày, nhưng còn hơn đi trong bóng tối.'",
                ),
                make_day(
                    "ws14_eloq_fu_bi_khitan",
                    "Phú Bật Đi Sứ Khiết Đan: Ba Tấc Lưỡi Đẩy Lui Cuộc Chiến Không Tốn Một Mũi Tên",
                    "Giai thoại danh thần nhà Bắc Tống Phú Bật một mình đi sứ nước Liêu (Khiết Đan) đối đáp điềm tĩnh, phân tích rành mạch lợi hại giữa hòa bình và binh đao khiến vua Liêu tâm phục; nghệ thuật giữ khí tiết điềm đạm trên bàn đàm phán khó.",
                    "Thiên truyện Phú Bật đi sứ Khiết Đan và bài học giữ thế điềm tĩnh khi đối phương gây sức ép.",
                    keywords=["phu_bat", "khiet_dan", "ngoai_giao_hoa_binh"],
                    difficulty=2,
                    lesson_type="worked_example",
                    archetype="research_humanities_lang",
                    pedagogy_mode="literary_anthology",
                    plot_anchors="Phú Bật hai lần đi sứ Khiết Đan giữa lúc triều Liêu đòi cắt đất Quan Nam; ông bình tĩnh chỉ ra rằng nếu thắng Tống thì triều thần Liêu hưởng lợi lộc đất đai, còn vua Liêu chịu tiếng gây binh lửa, nếu thua thì quốc lực suy kiệt — thuyết phục vua Liêu bỏ ý định cắt đất mà chọn hòa ước.",
                ),
            ]
            for extra_d in eloquence_extra:
                extra_d["visual_spec"] = {
                    "needed": False,
                    "type": "photo_wiki",
                    "kind": "illustration",
                    "description": extra_d["title"],
                    "queries": list(extra_d["keywords"][:3]),
                }
                kept_titles.append(extra_d["title"])
            new_chapters[-1]["units"].append(
                make_unit(
                    "ws14_u_classic_eloquence",
                    "Giai thoại Hùng biện Kinh điển Phương Đông",
                    "Hai câu chuyện bất hủ về nghệ thuật thưa gửi, thuyết phục bậc quân vương và giữ hòa khí trên bàn đàm phán.",
                    eloquence_extra,
                    difficulty="intermediate",
                )
            )

        # Close every volume with 1 serene literary epilogue (short readable closing chapter unit)
        if new_chapters:
            ep = _make_epilogue_day(idx, spec["title"], cid, kept_titles)
            new_chapters[-1]["units"].append(
                make_unit(
                    f"{cid}_epilogue_unit",
                    f"Lời Kết Quyển {idx}",
                    "Nhìn lại dư âm những câu chuyện hay nhất trong quyển.",
                    [ep],
                    difficulty="beginner",
                )
            )

        spec["chapters"] = new_chapters
        curated_list.append(spec)

    return curated_list
