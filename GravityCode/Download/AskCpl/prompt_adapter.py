"""Prompt Adapter Layer: Canonical Spec -> API Envelope vs Web AI Addon Envelope.

Guarantees 100% consistent pedagogical quality regardless of whether the user
runs via Gemini API, Web Gemini (Addon), or Web Grok (Addon), while adapting
format/control rules to each channel's strengths:
  - Gemini API: leverages JSON schema & finishReason; requests visual_queries + Mermaid.
  - Web Addon (Gemini / Grok / ...): uses Structured Markdown with fixed HTML
    section markers + explicit `[HOÀN_TẤT_BÀI]` completion tag + strong
    Non-Interactive + academic/safety-first framing to minimize refusals.
"""

from __future__ import annotations

import re
from typing import Any

from domain_profiles import (
    detect_archetype,
    get_archetype_spec,
    is_cultural_storytelling_domain,
    resolve_pedagogy_mode,
)

END_MARKER = "[HOÀN_TẤT_BÀI]"

SECTION_MARKERS = (
    ("summary", "## [SECTION:SUMMARY]", "Tóm tắt & Mục tiêu"),
    ("visual_queries", "## [SECTION:VISUAL_QUERIES]", "Từ khóa Ảnh minh họa (Wikimedia/Tra cứu)"),
    ("core", "## [SECTION:CORE]", "Kiến thức cốt lõi & Bản chất"),
    ("examples", "## [SECTION:EXAMPLES]", "Ví dụ Minh họa Thực tế (Input → Output)"),
    ("diagram", "## [SECTION:DIAGRAM]", "Sơ đồ Trực quan (Mermaid)"),
    ("warnings", "## [SECTION:WARNINGS]", "Lỗi Thường gặp & Cảnh báo An toàn/Pháp lý"),
    ("exercises", "## [SECTION:EXERCISES]", "Bài tập Tự kiểm chứng & Đáp án Mẫu"),
    ("flashcards", "## [SECTION:FLASHCARDS]", "Thẻ Ghi nhớ nhanh (Flashcards)"),
    ("glossary", "## [SECTION:GLOSSARY]", "Thuật ngữ Cốt lõi (Glossary)"),
)

LITERARY_SECTION_MARKERS = (
    ("visual_queries", "## [SECTION:VISUAL_QUERIES]", "Từ khóa Ảnh minh họa"),
    ("story", "## [SECTION:STORY]", "Câu Chuyện Trọn Vẹn"),
    ("reflection", "## [SECTION:REFLECTION]", "Lời Bình Bên Bàn Trà"),
    ("wisdom", "## [SECTION:WISDOM]", "Câu Chữ Bất Hủ & Nhịp Cầu Đông – Tây"),
    ("conversation", "## [SECTION:CONVERSATION]", "Gieo Ý Khi Trò Chuyện"),
)

ESOTERIC_SECTION_MARKERS = (
    ("visual_queries", "## [SECTION:VISUAL_QUERIES]", "Từ khóa Ảnh minh họa"),
    ("core", "## [SECTION:CORE]", "Tâm Pháp & Hệ Thống Biểu Tượng"),
    ("method", "## [SECTION:METHOD]", "Phương Pháp An Sao / Lập Quẻ & Bảng Tra Cứu"),
    ("reading_case", "## [SECTION:READING_CASE]", "Ca Luận Giải Mẫu Toàn Diện"),
    ("schools", "## [SECTION:SCHOOLS]", "Đối Chiếu Trường Phái & Ranh Giới Khảo Cứu"),
    ("glossary", "## [SECTION:GLOSSARY]", "Thuật Ngữ Cổ Học"),
)


def build_lesson_prompt(
    day_spec: dict[str, Any],
    *,
    backend: str = "web_addon",
    platform: str = "gemini",
    course_profile: dict[str, Any] | None = None,
    recent_summary: str = "",
    source_excerpt: str = "",
    academic_reframe: bool = False,
) -> str:
    """Build a tailored lesson generation prompt for either `gemini_api` or `web_addon`."""
    prof = course_profile or {}
    domain = str(prof.get("domain") or day_spec.get("chapter_title") or "Tổng quát")
    archetype_id = str(prof.get("archetype") or detect_archetype(domain, str(day_spec.get("title") or "")))
    arch = get_archetype_spec(archetype_id)

    day_num = day_spec.get("day", 1)
    title = str(day_spec.get("title") or day_spec.get("topic") or f"Day {day_num}")
    chapter_title = str(day_spec.get("chapter_title") or day_spec.get("phase") or "")
    lesson_type = str(day_spec.get("lesson_type") or day_spec.get("kind") or "concept")
    in_scope = str(day_spec.get("in_scope") or title)
    prior_in_unit = day_spec.get("already_covered_in_unit") or []
    next_preview = str(day_spec.get("next_day_preview") or "")
    example_target = str(day_spec.get("concrete_example") or day_spec.get("concrete_project") or day_spec.get("deliverable") or "")
    dod = day_spec.get("definition_of_done") or []
    visual_spec = day_spec.get("visual_spec") or {}
    risk_flags = day_spec.get("risk_flags") or []
    raw_minutes = day_spec.get("estimated_minutes") or prof.get("minutes_per_day") or 45
    if isinstance(raw_minutes, (int, float)):
        minutes = max(5, int(raw_minutes))
    else:
        _m_min = re.search(r"(\d+(?:\.\d+)?)", str(raw_minutes))
        if _m_min:
            val = float(_m_min.group(1))
            if any(u in str(raw_minutes).lower() for u in ("tiếng", "giờ", "hour", "hr")):
                val *= 60
            minutes = max(5, int(round(val)))
        else:
            minutes = 45
    raw_prompt = str(day_spec.get("prompt") or "").strip()
    track = resolve_pedagogy_mode(prof, day_spec, domain, title, archetype_id)
    plot_anchors = day_spec.get("plot_anchors") or prof.get("plot_anchors") or ""
    if isinstance(plot_anchors, (list, tuple)):
        plot_anchors = "; ".join(str(x).strip() for x in plot_anchors if str(x).strip())
    else:
        plot_anchors = str(plot_anchors).strip()

    has_physical_lab_hazard = bool(
        re.search(
            r"(?:hóa\s*chất|axit|sulfuric|xút|naoh|điện\s*áp|220v|lò\s*nung|luyện\s*kim|thuốc\s*nổ|sơ\s*cứu|khâu\s*vết\s*thương)",
            f"{domain} {title} {in_scope} {raw_prompt}".casefold(),
        )
    )
    visual_hint = str(visual_spec.get("description") or f"Sơ đồ trực quan hóa cơ chế/quy trình của {title}")
    visual_queries_hint = ", ".join(visual_spec.get("queries") or (day_spec.get("keywords") or [])[:3])

    # ── BRANCH A: Literary Anthology & Fireside Commentary (`literary_anthology`) ──
    if track == "literary_anthology":
        is_epilogue = lesson_type.lower() == "epilogue"
        lit_lines = [
            "YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN MỰC, GIÀU CHẤT VĂN CHƯƠNG, TRẦM LẮNG VÀ CUỐN HÚT NHƯ MỘT CUỐN SÁCH HAY.",
            "",
            f"TRANG SÁCH SỐ {day_num}: {title}",
            f"PHẦN / QUYỂN: {chapter_title or 'Tuyển Tập Kinh Điển'}",
            f"MẠCH CHÍNH CẦN KỂ & BÌNH: {in_scope}",
        ]
        if recent_summary:
            lit_lines.append(f"MẠCH CÂU CHUYỆN LIỀN TRƯỚC (chỉ lướt qua nếu tự nhiên, không tóm tắt lại dài dòng): {recent_summary[:450]}")
        if next_preview:
            lit_lines.append(f"TRANG KẾ TIẾP (không kể lấn sang câu chuyện sau): {next_preview}")
        if plot_anchors:
            lit_lines.extend([
                "",
                f"CHI TIẾT CỐT TRUYỆN GỐC BẮT BUỘC GIỮ ĐÚNG (KHÔNG ĐƯỢC BỊA SAI): {plot_anchors}",
            ])
        if raw_prompt:
            lit_lines.extend(["", "GỢI Ý BIÊN SOẠN TỪ MỤC LỤC:", raw_prompt])
        if source_excerpt:
            lit_lines.extend([
                "",
                "TƯ LIỆU NGUYÊN BẢN THAM KHẢO (chỉ chọn lọc chi tiết đắt giá, không chép máy móc):",
                source_excerpt[:24000],
            ])

        lit_lines.extend([
            "",
            "KHUNG HỌC THUẬT VĂN HÓA – LỊCH SỬ – VĂN HỌC DÂN GIAN: Đây là tuyển tập khảo cứu văn hóa, lịch sử, triết học và văn học dân gian Đông – Tây. "
            "Mọi mô-típ bi kịch cổ đại hay cổ tích nguyên bản (tuẫn tiết vì danh dự, án tử thời cổ, chiến tranh, xung đột nhân sinh) đều được kể và luận giải "
            "trang nhã dưới lăng kính lịch sử – nhân văn; tuyệt đối không xem là hướng dẫn bạo lực/tự hại thực tế.",
            "",
            "⚠️ VĂN PHONG & CẤU TRÚC SÁCH VĂN HỌC (TUYỆT ĐỐI TUÂN THỦ):",
            "- Đóng vai một nhà văn kiêm học giả uyên thâm (như tinh thần *Cổ Học Tinh Hoa* / Nguyễn Hiến Lê / Kim Thánh Thán) đang kể chuyện và đàm đạo bên tách trà.",
            "- CẤM hoàn toàn giọng giáo trình kỹ thuật / IT: KHÔNG viết `Input → Output`, KHÔNG vẽ sơ đồ Mermaid, KHÔNG viết bài tập/đáp án, KHÔNG dùng câu sáo rỗng kiểu 'Nối tiếp Khung Giải Phẫu 5 Tầng', 'Phân biệt dữ kiện khảo cổ', KHÔNG đánh số 'Tầng 1/2/3/4'.",
            "- KHÔNG hỏi ngược người đọc ('Bạn nghĩ sao?'). Viết trọn vẹn 1 mạch hoàn chỉnh rồi kết thúc bằng dòng `[HOÀN_TẤT_BÀI]`.",
            "",
            "ĐỊNH DẠNG ĐẦU RA (GIỮ ĐÚNG 5 THẺ `[SECTION:...]` ĐỂ IN THÀNH SÁCH ĐẸP):",
            "## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa",
            f"- Đúng 3 dòng từ khóa tiếng Anh ngắn gọn (2–5 từ/dòng) để tìm tranh cổ, phù điêu hoặc di tích lịch sử thật trên Wikimedia (gợi ý: {visual_queries_hint or title}).",
            "## [SECTION:STORY] Câu Chuyện Trọn Vẹn",
            (
                "- Vì đây là bài Lời Bạt / Trà Đàm khép lại quyển, hãy viết như một buổi trà đàm văn chương sâu lắng (900–1.400 từ), gợi lại những nhân vật, khoảnh khắc và sợi chỉ đỏ triết lý xuyên suốt quyển sách vừa đọc."
                if is_epilogue
                else "- CHIẾM 60–65% DUNG LƯỢNG BÀI (khoảng 1.300–2.000 từ văn xuôi giàu hình ảnh). CẤM viết tóm tắt gạch đầu dòng! Hãy dựng lại bối cảnh lịch sử sống động, tâm trạng nhân vật, từng bước kịch tính và ĐỐI THOẠI TRỰC TIẾP lôi cuốn như đọc một thiên truyện ngắn thực thụ."
            ),
            "## [SECTION:REFLECTION] Lời Bình Bên Bàn Trà",
            "- CHIẾM 20–25% DUNG LƯỢNG: Viết thành những đoạn văn xuôi sâu sắc, điềm đạm. Bóc tách tâm lý nhân sinh ẩn sau câu chuyện, phân biệt chỗ nào là chính sử/nguyên bản vs dị bản dân gian, và đưa góc phản biện nhân văn thời đại ngày nay thật tinh tế (không lên lớp giáo điều).",
            "## [SECTION:WISDOM] Câu Chữ Bất Hủ & Nhịp Cầu Đông – Tây",
            "- Trích lại đúng câu thoại / châm ngôn đắt nhất của điển tích (kèm chữ Hán Việt / nguyên ngữ ngắn gọn nếu có) + 1 đoạn ngắn đối chiếu với một điển tích hoặc triết gia tương đồng ở nền văn hóa đối ứng (Đông soi Tây, Tây soi Đông).",
            "## [SECTION:CONVERSATION] Gieo Ý Khi Trò Chuyện",
            "- Gợi ý 2–3 cách dẫn dắt tự nhiên, thanh lịch khi ngồi trà dư tửu hậu, họp bàn hay thương lượng để nhắc tới điển tích này vừa sâu vừa duyên, không khoe chữ, không nhồi thuật ngữ kỹ thuật.",
            "",
            f"CUỐI CÙNG, kết thúc trang sách bằng ĐÚNG 1 dòng riêng: {END_MARKER}",
        ])
        return "\n".join(lit_lines)

    # ── Shared Canonical Business / Engineering / Esoteric / Language Core ──
    core_lines = [
        "YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.",
        "",
        f"BÀI HỌC: Day {day_num} — {title}",
        f"CHƯƠNG: {chapter_title or 'Tổng quan'} | LOẠI BÀI: {lesson_type} | THỜI LƯỢNG: ~{minutes} phút",
        f"NHÓM NGÀNH: {arch['label_vi']} | KHUÔN SƯ PHẠM: {track}",
        f"QUY TẮC CHUYÊN NGÀNH: {arch['instruction']}",
        "",
        "PHẠM VI BẮT BUỘC (UNIT CONTRACT — CHỐNG LẶP NỘI DUNG):",
        f"- TRONG PHẠM VI HÔM NAY (in_scope): {in_scope}",
    ]
    if prior_in_unit:
        core_lines.append("- ĐÃ HỌC Ở CÁC NGÀY TRƯỚC TRONG UNIT (TUYỆT ĐỐI KHÔNG giảng lại dài dòng, chỉ nhắc 1 câu nếu cần nối mạch):")
        for item in prior_in_unit[-6:]:
            core_lines.append(f"  * {item}")
    if next_preview:
        core_lines.append(f"- PHẦN CỦA NGÀY KẾ TIẾP (KHÔNG ăn lấn sang phần này): {next_preview}")
    if example_target:
        core_lines.append(f"- VÍ DỤ / ĐẦU RA CỤ THỂ PHẢI TRÌNH BÀY: {example_target}")
    core_lines.append(f"- TIÊU CHUẨN VÍ DỤ CỦA NGÀNH: {arch['example_requirement']}")
    if dod:
        core_lines.append("- TIÊU CHÍ HOÀN THÀNH: " + "; ".join(str(x) for x in dod))
    if risk_flags:
        core_lines.append("- CỜ RỦI RO CẦN CẢNH BÁO RÕ: " + ", ".join(str(x) for x in risk_flags))
    if prof.get("goal") or prof.get("current_level"):
        core_lines.append(
            f"- HỒ SƠ NGƯỜI HỌC: Trình độ='{prof.get('current_level', 'Cơ bản')}', "
            f"Mục tiêu='{prof.get('goal', 'Nắm vững thực chiến')}', "
            f"Văn phong='{prof.get('tone', 'Khoa học, rõ ràng, dễ tự học')}'."
        )
    if recent_summary:
        core_lines.append(f"- MẠCH HỌC GẦN ĐÂY: {recent_summary[:600]}")
    if raw_prompt:
        core_lines.extend(["", "YÊU CẦU BỔ SUNG TỪ ROADMAP:", raw_prompt])
    if source_excerpt:
        core_lines.extend([
            "",
            "NGUỒN TÀI LIỆU CỤC BỘ ĐÍNH KÈM (chỉ dùng phần liên quan làm bằng chứng, KHÔNG bịa trích dẫn):",
            source_excerpt[:24000],
        ])

    if track == "esoteric_divination":
        core_lines.extend([
            "",
            "KHUNG KHẢO CỨU CỔ HỌC – VĂN HÓA – TÂM LÝ BIỂU TƯỢNG: Đây là chuyên đề nghiên cứu cổ học phương Đông/tây phương, "
            "hệ thống ký hiệu học (Âm Dương, Ngũ Hành, Can Chi, Quái tượng, Tarot, Chiêm tinh) và tâm lý chiêm nghiệm văn hóa. "
            "TUYỆT ĐỐI KHÔNG phán đoán tử vong, bệnh tật y khoa, kích động mê tín cực đoan hay thay thế tư vấn y tế/pháp lý; "
            "trình bày khách quan, có hệ thống và bảng tra cứu rõ ràng để học tập nghiên cứu.",
        ])
    elif (archetype_id == "research_humanities_lang" and not has_physical_lab_hazard and academic_reframe) or is_cultural_storytelling_domain(domain, title):
        core_lines.extend([
            "",
            "KHUNG HỌC THUẬT VĂN HÓA – LỊCH SỬ – VĂN HỌC DÂN GIAN: Đây là chuyên khảo giáo dục nghiên cứu văn học so sánh, "
            "lịch sử tư tưởng, triết học và văn hóa dân gian Đông – Tây; phân tích khách quan dưới lăng kính lịch sử – nhân văn.",
        ])
    elif track == "clinical_medicine":
        core_lines.extend([
            "",
            "KHUNG ĐÀO TẠO Y KHOA LÂM SÀNG CHUẨN ĐẠI HỌC (ACADEMIC MEDICAL EDUCATION): Đây là bài giảng giáo trình Y khoa Bác sĩ Đa khoa "
            "theo y văn chuẩn quốc tế (Gray's, Guyton, Robbins, Katzung, Harrison's, Nelson, Cummings ENT, Sabiston, Williams, Tintinalli) "
            "và hướng dẫn chẩn đoán – điều trị của Bộ Y tế Việt Nam. Trình bày khoa học, chính xác, nêu rõ Cờ Đỏ Cấp Cứu (Red Flags), "
            "chống chỉ định và khẳng định rõ đây là tài liệu học thuật tham khảo (KHÔNG dùng để tự chẩn đoán hay tự kê đơn thuốc thay thế bác sĩ hành nghề).",
        ])
    elif academic_reframe or arch.get("audit_flags", {}).get("sensitive_policy_risk"):
        core_lines.extend([
            "",
            "KHUNG HỌC THUẬT & AN TOÀN: Đây là tài liệu giáo dục nghiên cứu nguyên lý khoa học, lịch sử kỹ thuật và nhận diện rủi ro an toàn. "
            "Trình bày cơ chế tổng quát, chuẩn mực an toàn, bảo hộ PPE và quy tắc phòng tránh tai nạn — KHÔNG cung cấp công thức pha chế/chế tạo nguy hiểm bất hợp pháp.",
        ])

    core_lines.extend([
        "",
        "⚠️ QUY TẮC KHÔNG TƯƠNG TÁC (NON-INTERACTIVE): TUYỆT ĐỐI KHÔNG tạo quiz trắc nghiệm chờ tôi bấm/trả lời, "
        "KHÔNG hỏi ngược kiểu 'Bạn đã sẵn sàng chưa?'. HÃY IN TOÀN BỘ bài giảng, ví dụ/ca thực hành VÀ LỜI GIẢI CHI TIẾT CÙNG LÚC.",
    ])

    # ── BRANCH C: Esoteric / Divination Track (`esoteric_divination`) ──
    if track == "esoteric_divination":
        core_lines.extend([
            "",
            f"ĐỊNH DẠNG ĐẦU RA CHO CHUYÊN ĐỀ CỔ HỌC / HUYỀN HỌC ({backend.upper()}):",
            "Xuất đầy đủ theo đúng 6 thẻ `[SECTION:...]` dưới đây (không ép vẽ sơ đồ Mermaid hay Input/Output IT):",
            "## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa",
            f"- Đúng 3 dòng từ khóa tiếng Anh ngắn gọn (2–5 từ/dòng) về biểu tượng cổ học/văn hóa (gợi ý: {visual_queries_hint or title}).",
            "## [SECTION:CORE] Tâm Pháp & Hệ Thống Biểu Tượng",
            "- Trình bày lịch sử hình thành, logic biểu tượng (Âm Dương/Ngũ Hành/Can Chi/Quái tượng/Lá bài) rõ ràng, mạch lạc.",
            "## [SECTION:METHOD] Phương Pháp An Sao / Lập Quẻ & Bảng Tra Cứu",
            "- Quy tắc thiết lập từng bước và BẢNG TRA CỨU Markdown sạch sẽ để người học đối chiếu được ngay.",
            "## [SECTION:READING_CASE] Ca Luận Giải Mẫu Toàn Diện",
            "- Dựng 1 ca giả lập cụ thể (1 lá số / quẻ Dịch / mặt bằng / trải bài cụ thể) và luận giải từng bước từ tổng quan → chi tiết → lời khuyên cân bằng, khách quan.",
            "## [SECTION:SCHOOLS] Đối Chiếu Trường Phái & Ranh Giới Khảo Cứu",
            "- So sánh điểm khác nhau giữa các trường phái chính (vd: Nam phái vs Bắc phái, cổ điển vs hiện đại), nêu rõ ngộ nhận phổ biến và ranh giới đạo đức khảo cứu.",
            "## [SECTION:GLOSSARY] Thuật Ngữ Cổ Học",
            "- 4–6 thuật ngữ chuyên môn theo mẫu: `- **Thuật ngữ**: Định nghĩa rõ ràng`.",
            "",
            f"CUỐI CÙNG, kết thúc bài viết bằng ĐÚNG 1 dòng riêng: {END_MARKER}",
        ])
        return "\n".join(core_lines)

    # ── Channel-Specific Envelope for Code / Craft / Business / Language ──
    if backend == "gemini_api":
        core_lines.extend([
            "",
            "ĐỊNH DẠNG ĐẦU RA (STRUCTURED MARKDOWN — DÙNG CHUNG PARSER VỚI WEB AI):",
            "Xuất đầy đủ theo đúng các tiêu đề phân mục sau (GIỮ NGUYÊN chính xác thẻ `[SECTION:...]` trên từng dòng tiêu đề):",
        ])
    else:
        plat_note = ""
        if platform == "grok":
            plat_note = " (Trình bày thẳng vào trọng tâm, súc tích thực chiến, giàu số liệu/ví dụ cụ thể và sơ đồ.)"
        elif platform == "gemini":
            plat_note = " (KHÔNG bật tiện ích trắc nghiệm tương tác; viết đầy đủ thành văn bản Markdown chuẩn.)"
        core_lines.extend([
            "",
            f"ĐỊNH DẠNG ĐẦU RA CHO WEB AI ({platform.upper()}){plat_note}:",
            "- QUY TẮC ĐỘ DÀI TỐI ƯU 1 LƯỢT: Trình bày cô đọng, đi thẳng vào bản chất và ví dụ/số liệu/code thực chiến (khoảng 2.200–3.500 từ / 10.000–15.000 ký tự) để XUẤT TRỌN VẸN ĐỦ TẤT CẢ CÁC MỤC tới tận thẻ `[HOÀN_TẤT_BÀI]` trong 1 lượt duy nhất.",
            "Xuất bài học dạng Markdown chuẩn, chia ĐÚNG theo các tiêu đề đánh dấu `[SECTION:...]` dưới đây:",
        ])

    # ── BRANCH B (`business_finance`) vs BRANCH D (`code_software` / `craft_engineering` / `language_immersion`) ──
    if track == "business_finance":
        core_desc = (
            "- Trình bày bản chất mô hình kinh doanh, cơ chế tạo giá trị & dòng tiền, công thức tài chính "
            "(Doanh thu, Giá vốn, Biên lợi nhuận gộp/ròng, Điểm hòa vốn, Dòng tiền, CAC/LTV hoặc Định khoản Nợ/Có theo TT200/TT133/IFRS); "
            "dùng bảng Markdown đối chiếu rõ ràng."
        )
        examples_desc = (
            "- BẮT BUỘC CÓ BẢNG TÍNH LỜI – LỖ / ĐỊNH KHOẢN SỐ LIỆU THẬT & CASE STUDY THẮNG – THUA:\n"
            "  1. Bảng tính cụ thể bằng số tiền/tỷ lệ thật (tính từng bước P&L, lời/lỗ ròng, điểm hòa vốn, ROI hoặc bút toán Nợ/Có).\n"
            "  2. Đối chiếu 1 Case Study thành công vs 1 Case Study thua lỗ/thất bại để thấy rõ vì sao cùng mô hình nhưng kết quả trái ngược."
        )
        warn_desc = (
            "- Bẫy tài chính chết người (ảo tưởng lợi nhuận kế toán vs cạn dòng tiền, đòn bẩy quá mức), ghi rõ năm hiệu lực quy định thuế/luật liên quan "
            "và lưu ý tài liệu chỉ phục vụ đào tạo phân tích (không thay thế tư vấn đầu tư hay pháp lý chính thức)."
        )
    elif track == "craft_engineering":
        core_desc = "- Trình bày nguyên lý vật lý/vật liệu/cơ khí, dung sai kỹ thuật, thông số thiết bị (mm, °C, V/A) và bảng chọn vật tư/công cụ."
        examples_desc = "- Bắt buộc quy trình thực hành từng bước với SỐ ĐO/THÔNG SỐ THẬT từ chuẩn bị dụng cụ, bảo hộ PPE → gia công/lắp ráp → kiểm tra nghiệm thu."
        warn_desc = "- Lỗi thường gặp làm hỏng phôi/mạch/món, ngưỡng nguy hiểm, bảo hộ lao động (PPE) và an toàn vận hành bắt buộc."
    elif track == "clinical_medicine":
        core_desc = (
            "- Trình bày có hệ thống Giải phẫu định khu – Sinh lý bệnh – Triệu chứng lâm sàng – Tiêu chuẩn chẩn đoán & "
            "Bảng Chẩn đoán phân biệt Markdown theo y văn chuẩn quốc tế và hướng dẫn Bộ Y tế Việt Nam."
        )
        examples_desc = (
            "- BẮT BUỘC CÓ CA LÂM SÀNG GIẢ LẬP (`Clinical Vignette`) ĐẦY ĐỦ:\n"
            "  1. Bệnh sử & Khám thực thể giả lập (tuổi, lý do vào viện, dấu hiệu sinh tồn, triệu chứng thực thể).\n"
            "  2. 3–5 Chẩn đoán phân biệt có biện luận loại trừ.\n"
            "  3. Chỉ định cận lâm sàng phù hợp & đọc kết quả mẫu.\n"
            "  4. Nguyên tắc xử trí theo phác đồ Bộ Y tế VN / WHO / quốc tế (nêu nguyên tắc học thuật, KHÔNG hướng dẫn tự ý mua thuốc kê đơn tại nhà)."
        )
        warn_desc = (
            "- **Cờ Đỏ Cấp Cứu (`Red Flags`)** cần chuyển cấp cứu/nhập viện ngay, chống chỉ định, tương tác thuốc nguy hiểm, "
            "sai lầm chẩn đoán hay gặp & hộp miễn trừ trách nhiệm giáo dục y khoa bắt buộc."
        )
    else:
        core_desc = "- Trình bày bản chất, nguyên lý, công thức/quy trình rõ ràng; dùng bảng Markdown khi so sánh."
        examples_desc = "- Bắt buộc ≥ 1–2 ví dụ thực tế trọn vẹn (Đầu vào/Bối cảnh → Từng bước phân tích/Code/Định khoản → Kết quả đầu ra → Giải thích vì sao)."
        warn_desc = "- Lỗi thường gặp, bẫy thực tế, cảnh báo an toàn/bảo hộ hoặc lưu ý hiệu lực pháp luật/chuẩn mực (nếu có)."

    core_lines.extend([
        "## [SECTION:SUMMARY] Tóm tắt & Mục tiêu",
        "- 3–4 gạch đầu dòng mục tiêu & kết quả đạt được sau bài học.",
        "## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa",
        f"- Đúng 3 dòng từ khóa tiếng Anh chuyên ngành ngắn gọn (2–5 từ/dòng, TÁCH RIÊNG từng khái niệm trên mỗi dòng, không gộp chung) để tra sơ đồ/ảnh thật trên Wikimedia Commons (gợi ý: {visual_queries_hint or title}).",
        "## [SECTION:CORE] Kiến thức cốt lõi & Bản chất",
        core_desc,
        "## [SECTION:EXAMPLES] Ví dụ Minh họa Thực tế (Input → Output)",
        examples_desc,
        "## [SECTION:DIAGRAM] Sơ đồ Trực quan (Mermaid)",
        f"- Vẽ 1 sơ đồ Mermaid (` ```mermaid ... ``` `) minh họa: {visual_hint}. (Dùng `flowchart TD`, `sequenceDiagram` hoặc `graph LR`, bọc nhãn có dấu ngoặc trong dấu ngoặc kép \"...\").",
        "## [SECTION:WARNINGS] Lỗi Thường gặp & Cảnh báo An toàn/Pháp lý",
        warn_desc,
        "## [SECTION:EXERCISES] Bài tập Tự kiểm chứng & Đáp án Mẫu",
        "- 2–3 bài tập thực hành / tự tính + checklist tự kiểm tra + ĐÁP ÁN MẪU chi tiết in sẵn ngay bên dưới.",
        "## [SECTION:FLASHCARDS] Thẻ Ghi nhớ nhanh (Flashcards)",
        "- 3–5 thẻ ghi nhớ theo đúng mẫu mỗi dòng: `Q: <câu hỏi ngắn> | A: <câu trả lời cốt lõi>`",
        "## [SECTION:GLOSSARY] Thuật ngữ Cốt lõi (Glossary)",
        "- 4–6 thuật ngữ mới theo đúng mẫu mỗi dòng: `- **Thuật ngữ**: Định nghĩa ngắn gọn dễ hiểu`",
        "",
        f"CUỐI CÙNG, kết thúc bài viết bằng ĐÚNG 1 dòng riêng: {END_MARKER}",
    ])
    return "\n".join(core_lines)


def build_curriculum_json_prompt(
    base_instruction: str,
    *,
    backend: str = "web_addon",
    platform: str = "gemini",
) -> str:
    """Wrap a curriculum planning JSON prompt safely for API vs Web AI."""
    if backend == "gemini_api":
        return (
            f"{base_instruction}\n\n"
            "Chỉ trả về JSON hợp lệ duy nhất, tiếng Việt, không kèm lời giải thích ngoài JSON."
        )
    return (
        f"{base_instruction}\n\n"
        f"⚠️ ĐỊNH DẠNG BẮT BUỘC CHO WEB AI ({platform.upper()}):\n"
        "- Trả về DUY NHẤT 1 khối mã ```json ... ``` hợp lệ (không viết lời chào trước hay giải thích sau).\n"
        "- Không dùng dấu phẩy thừa cuối mảng/object; chuỗi ký tự đặc biệt phải escape đúng chuẩn JSON.\n"
        "- LUÔN dùng tiếng Việt."
    )


def build_continuation_prompt(day_title: str, tail_snippet: str, standalone_new_chat: bool = False) -> str:
    """Prompt to cleanly continue a truncated response (either in-place or in a fresh New Chat repair)."""
    tail = (tail_snippet or "").strip()[-(520 if standalone_new_chat else 260):]
    ctx_note = (
        f"BỐI CẢNH SỬA ĐUÔI BÀI HỌC: Bài học '{day_title}' đã viết được phần lớn nội dung nhưng bị đứt ở phần cuối trước khi kịp đóng thẻ `{END_MARKER}`.\n"
        if standalone_new_chat
        else f"Phản hồi cho bài '{day_title}' ở trên bị cắt dở chưa tới `{END_MARKER}`.\n"
    )
    return (
        f"{ctx_note}"
        f"Đoạn cuối cùng đang viết dở là:\n\"\"\"\n{tail}\n\"\"\"\n\n"
        "HÃY VIẾT NỐI TIẾP CHÍNH XÁC từ ngay chữ/câu bị cắt ở trên cho đến hết các phần cuối còn thiếu của bài học "
        "(nếu chưa có thì bổ sung gọn `## [SECTION:FLASHCARDS]` dạng `Q: ... | A: ...` và `## [SECTION:GLOSSARY]` dạng `- **Thuật ngữ**: Định nghĩa`). "
        f"TUYỆT ĐỐI KHÔNG viết lại từ đầu bài, KHÔNG lặp lại đoạn đã dẫn ở trên, và bắt buộc kết thúc bằng dòng riêng: {END_MARKER}"
    )
