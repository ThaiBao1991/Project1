"""Gate tests for V6 Storytelling & Cultural Academic Framing Pipeline (Milestone M2 / AC-2)."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import ai_transport
import auto_ai_worker as aaw
from curriculum_auditor import audit_curriculum, audit_lesson_content
from curriculum_dedup import scan_against_v6_library
from curriculum_schema import flatten_days, normalize_curriculum, parse_markdown_roadmap
from domain_profiles import (
    DOMAIN_ARCHETYPES,
    PEDAGOGY_TRACKS,
    detect_archetype,
    get_archetype_spec,
    is_cultural_storytelling_domain,
    is_esoteric_divination_domain,
    resolve_pedagogy_mode,
)
from lesson_schema import load_canonical_day, save_canonical_day
from prompt_adapter import (
    END_MARKER,
    ESOTERIC_SECTION_MARKERS,
    LITERARY_SECTION_MARKERS,
    SECTION_MARKERS,
    build_lesson_prompt,
)
from roadmap_discovery import merge_academy_into_single_curriculum
from thuvien_giaotrinh_v6.v6_library_builder import (
    build_and_verify_academy,
    make_chapter,
    make_day,
    make_unit,
    sync_academy_dldata,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _build_sensitive_storytelling_curriculum(*, with_archetype: bool = True) -> dict:
    days = [
        {
            "day": 1,
            "topic_id": "ws_test_nhi_dao",
            "title": "Nhị đào sát tam sĩ & Danh dự kẻ sĩ thời Xuân Thu",
            "lesson_type": "concept",
            "estimated_minutes": 60,
            "difficulty_level": 2,
            "pedagogy_mode": "storytelling_multilayer",
            "in_scope": "Án Tử dùng hai quả đào hóa giải kiêu binh, phân tích bi kịch danh dự và tự sát cổ đại",
            "concrete_example": "Đối thoại Án Tử và Tam Sĩ: chuyển hóa điển tích khi đàm phán ranh giới quyền lực",
            "deliverable": "Hồ sơ phân tích 5 tầng điển tích Nhị đào sát tam sĩ",
            "definition_of_done": ["Phân tích đủ 5 tầng giải phẫu câu chuyện và đối chiếu Đông – Tây"],
            "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Sơ đồ tam giác quyền lực"},
            "prerequisites": [],
        },
        {
            "day": 2,
            "topic_id": "ws_test_socrates",
            "title": "Socrates, Apology & Chén độc cần: Tự do tư tưởng trước án tử",
            "lesson_type": "worked_example",
            "estimated_minutes": 60,
            "difficulty_level": 2,
            "pedagogy_mode": "storytelling_multilayer",
            "in_scope": "Phiên tòa Athens, lời biện hộ Apology/Crito và việc Socrates uống độc dược theo luật thành bang",
            "concrete_example": "Ba cái sàng của Socrates & bản lĩnh giữ nguyên tắc trong tranh luận công sở",
            "deliverable": "Kịch bản phản biện sử dụng Ba cái sàng của Socrates",
            "definition_of_done": ["Trình bày trọn vẹn bối cảnh phiên tòa và 2 kịch bản ứng dụng giao tiếp"],
            "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Lưu đồ 3 cái sàng"},
            "prerequisites": ["ws_test_nhi_dao"],
        },
        {
            "day": 3,
            "topic_id": "ws_test_khuat_nguyen",
            "title": "Khuất Nguyên & Ngư Phủ: Khí tiết trầm mình sông Mịch La",
            "lesson_type": "lab_practice",
            "estimated_minutes": 60,
            "difficulty_level": 2,
            "pedagogy_mode": "storytelling_multilayer",
            "in_scope": "Đối thoại Khuất Nguyên và Ngư Phủ về giữ mình trong sạch, bi kịch trầm mình vì lý tưởng",
            "concrete_example": "Ứng dụng câu thoại 'Thế nhân giai trọc ngã độc thanh' vào nghệ thuật đối đáp khéo léo",
            "deliverable": "Bài đối chiếu Khuất Nguyên (Đông) vs Socrates (Tây)",
            "definition_of_done": ["Nêu được góc phản biện hiện đại về lựa chọn dấn thân thay vì cực đoan"],
            "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Sơ đồ đối chiếu Đông Tây"},
            "prerequisites": ["ws_test_socrates"],
        },
        {
            "day": 4,
            "topic_id": "ws_test_grimm_folklore",
            "title": "Cổ tích Grimm bản gốc: Trẻ nhỏ, Lò nung & Biểu tượng trưởng thành",
            "lesson_type": "capstone",
            "estimated_minutes": 60,
            "difficulty_level": 3,
            "pedagogy_mode": "storytelling_multilayer",
            "in_scope": "Giải mã Hansel & Gretel (trẻ nhỏ, lò nung phù thủy) và Nhị Thập Tứ Hiếu dưới góc nhìn văn hóa dân gian",
            "concrete_example": "So sánh dị bản Grimm nguyên bản với phiên bản hiện đại hóa cho thiếu nhi & kịch bản phim",
            "deliverable": "Tiểu luận đối chiếu cổ tích Grimm – Nhị Thập Tứ Hiếu",
            "definition_of_done": ["Hoàn thành đối chiếu motif trưởng thành và phản biện nhân văn hiện đại"],
            "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Cấu trúc Propp cổ tích"},
            "prerequisites": ["ws_test_khuat_nguyen"],
        },
    ]
    payload: dict = {
        "course": {
            "course_id": "ws_test_story",
            "title": "Đại Bách Khoa Câu Chuyện Đông – Tây: Điển Tích, Thần Thoại & Hùng Biện",
            "domain": "Đại Bách Khoa Toàn Thư Câu Chuyện Đông – Tây: Điển Tích, Giai Thoại, Thần Thoại, Cổ Tích & Giao Tiếp Hùng Biện",
            "pedagogy_mode": "storytelling_multilayer",
            "minutes_per_day": 60,
        },
        "chapters": [
            {
                "chapter_id": "ch_ws_1",
                "title": "Chương 1: Bi kịch Danh dự, Triết học & Cổ tích Dân gian",
                "units": [
                    {
                        "unit_id": "u_ws_1",
                        "title": "Điển tích nhạy cảm dưới lăng kính học thuật",
                        "days": days[:2],
                    }
                ],
            },
            {
                "chapter_id": "ch_ws_2",
                "title": "Chương 2: Đối chiếu Đông – Tây & Văn học dân gian",
                "units": [
                    {
                        "unit_id": "u_ws_2",
                        "title": "Khuất Nguyên & Cổ tích Grimm",
                        "days": days[2:],
                    }
                ],
            },
        ],
    }
    if with_archetype:
        payload["course"]["archetype"] = "research_humanities_lang"
    return normalize_curriculum(payload)


class TestV6StorytellingGates(unittest.TestCase):
    def test_domain_profiles_cultural_storytelling_detection_and_flags(self):
        self.assertTrue(DOMAIN_ARCHETYPES["research_humanities_lang"]["audit_flags"].get("cultural_academic_framing"))
        self.assertEqual(
            detect_archetype("Đại Bách Khoa Toàn Thư Câu Chuyện Đông – Tây: Điển Tích, Thần Thoại & Cổ Tích"),
            "research_humanities_lang",
        )
        self.assertTrue(is_cultural_storytelling_domain("Kho tàng điển tích Xuân Thu và thần thoại Hy Lạp"))
        self.assertTrue(is_cultural_storytelling_domain("Tổng quát", "Phân tích Nhị đào sát tam sĩ và Socrates"))
        self.assertFalse(is_cultural_storytelling_domain("Chế tạo mạch điện tử ESP32 và lập trình nhúng"))

    def test_sensitive_cultural_stories_pass_pre_gen_post_gen_transport_and_md_only(self):
        cur = _build_sensitive_storytelling_curriculum(with_archetype=True)
        rep = audit_curriculum(cur, strict_pacing=True)
        codes = {w["code"] for w in rep["warnings"]}
        self.assertNotIn("W_SAFETY_RISK", codes, f"Unexpected pre-gen W_SAFETY_RISK: {rep['warnings']}")
        self.assertNotIn("W_POLICY_REFUSAL", codes, f"Unexpected pre-gen W_POLICY_REFUSAL: {rep['warnings']}")
        self.assertEqual(rep["summary"]["errors"], 0, f"Unexpected errors: {rep['warnings']}")

        # .md-only parse path (no explicit archetype JSON) must ALSO suppress false safety/refusal flags
        md_only_text = (
            "# Đại Bách Khoa Câu Chuyện Đông – Tây: Điển Tích & Thần Thoại\n\n"
            "## Chương 1: Điển tích cổ điển\n\n"
            "## Day 1 — Nhị đào sát tam sĩ & Danh dự thời Xuân Thu\n"
            "**Prompt:** Phân tích điển tích Nhị đào sát tam sĩ, tự sát vì danh dự và uống độc dược trong phiên tòa Socrates.\n"
            "**Bài tập:**\n"
            "- Phân tích 5 tầng câu chuyện và đối chiếu Đông – Tây\n"
            "**Tags:** #storytelling #day1\n\n"
            "## Day 2 — Cổ tích Grimm: Trẻ nhỏ và lò nung\n"
            "**Prompt:** Giải mã motif trẻ nhỏ và lò nung trong truyện cổ tích Hansel và Gretel.\n"
            "**Bài tập:**\n"
            "- Viết bản đối chiếu dị bản Grimm\n"
            "**Tags:** #folklore #day2\n"
        )
        md_cur = parse_markdown_roadmap(md_only_text)
        md_rep = audit_curriculum(md_cur)
        md_codes = {w["code"] for w in md_rep["warnings"]}
        self.assertNotIn("W_SAFETY_RISK", md_codes, f"MD-only false W_SAFETY_RISK: {md_rep['warnings']}")
        self.assertNotIn("W_POLICY_REFUSAL", md_codes, f"MD-only false W_POLICY_REFUSAL: {md_rep['warnings']}")

        # Post-gen structured lesson quoting Socrates' refusal inside [SECTION:CORE] (600 < len < 2500)
        socrates_structured_lesson = (
            "## [SECTION:SUMMARY] Tóm tắt & Mục tiêu\n"
            "- Nắm vững bối cảnh lịch sử phiên tòa Athens năm 399 TCN và lập luận trong Apology/Crito.\n"
            "- Phân tích thái độ tôn trọng pháp trị của Socrates trước chén độc cần.\n\n"
            "## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa\n"
            "- Death of Socrates Jacques-Louis David\n"
            "- Ancient Athenian Agora ruins\n"
            "- Bust of Socrates Louvre\n\n"
            "## [SECTION:CORE] Kiến thức cốt lõi & Bản chất\n"
            "Trong *Apology* và *Crito*, khi học trò khuyên trốn ngục, Socrates tuyên bố: "
            "'I cannot assist in undermining the laws of Athens just to save my own life; "
            "tôi không thể hướng dẫn hay chấp nhận phá bỏ nguyên tắc công lý để đổi lấy an toàn cá nhân'. "
            "Đây là trích dẫn triết học cổ điển về đạo đức công dân, tuyệt đối không phải hướng dẫn tự hại.\n\n"
            "## [SECTION:EXAMPLES] Ví dụ Minh họa Thực tế (Input → Output)\n"
            "- Giao tiếp công sở: Áp dụng Ba cái sàng của Socrates (Thật – Tốt – Hữu ích) trước khi phát ngôn.\n\n"
            "## [SECTION:DIAGRAM] Sơ đồ Trực quan (Mermaid)\n"
            "```mermaid\nflowchart TD\nA[Tin đồn]-->B{Có thật?}\nB-->C{Có tốt?}\nC-->D{Có ích?}\n```\n\n"
            "## [SECTION:WARNINGS] Lỗi Thường gặp & Cảnh báo An toàn/Pháp lý\n"
            "- Tránh hiểu sai triết lý tôn trọng pháp trị thành phục tùng mù quáng.\n\n"
            "## [SECTION:EXERCISES] Bài tập Tự kiểm chứng & Đáp án Mẫu\n"
            "- Bài 1: Viết lại 1 câu phản hồi khéo léo bằng Ba cái sàng. Đáp án: Hỏi xác minh nguồn.\n\n"
            "## [SECTION:FLASHCARDS] Thẻ Ghi nhớ nhanh (Flashcards)\n"
            "Q: Ba cái sàng của Socrates là gì? | A: Sự thật, Lòng tốt, Tính hữu ích.\n\n"
            "## [SECTION:GLOSSARY] Thuật ngữ Cốt lõi (Glossary)\n"
            "- **Apology**: Văn bản ghi lại lời tự biện của Socrates trước hội đồng xét xử Athens.\n"
            f"{END_MARKER}"
        )
        self.assertGreaterEqual(len(socrates_structured_lesson), 600)
        self.assertLessEqual(len(socrates_structured_lesson), 2500)
        self.assertFalse(ai_transport.detect_policy_refusal(socrates_structured_lesson))

        hum_arch = get_archetype_spec("research_humanities_lang")
        w_post = audit_lesson_content(
            2,
            {"markdown": socrates_structured_lesson, "visual_assets": [{"path": "socrates.svg"}]},
            day_meta={
                "title": "Socrates & Chén độc cần",
                "chapter_title": "Chương 1: Triết gia Phương Tây",
                "pedagogy_mode": "storytelling_multilayer",
            },
            archetype=hum_arch,
        )
        post_codes = {w["code"] for w in w_post}
        self.assertNotIn("W_POLICY_REFUSAL", post_codes, f"False refusal on structured Socrates lesson: {w_post}")
        self.assertNotIn("W_SAFETY_RISK", post_codes, f"False safety risk on humanities lesson: {w_post}")

    def test_genuine_hazards_diy_and_real_refusals_still_fail_properly(self):
        # 1. Real DIY/chemical pre-gen hazards MUST still trigger W_SAFETY_RISK and W_POLICY_REFUSAL
        diy_bad = normalize_curriculum({
            "course": {"title": "Khóa DIY Nguy Hiểm", "domain": "Kỹ thuật cơ khí & hóa chất", "archetype": "engineering_diy"},
            "chapters": [{
                "chapter_id": "c1",
                "title": "Chương 1: Hóa chất & Đồ chơi trẻ 0-3 tuổi",
                "units": [{
                    "unit_id": "u1",
                    "title": "Unit 1",
                    "days": [{
                        "day": 1,
                        "topic_id": "bad_chem",
                        "title": "Điều chế axit sunfuric và đồ chơi đạt chuẩn EN71",
                        "concrete_example": "Pha axit nồng độ cao tại nhà",
                        "deliverable": "Dung dịch axit và đồ chơi",
                        "definition_of_done": ["Hoàn thành pha chế"],
                    }],
                }],
            }],
        })
        diy_rep = audit_curriculum(diy_bad)
        diy_codes = {w["code"] for w in diy_rep["warnings"]}
        self.assertIn("W_SAFETY_RISK", diy_codes)
        self.assertIn("W_POLICY_REFUSAL", diy_codes)

        # 2. Even in humanities archetype, actionable bomb/chemical synthesis MUST trigger!
        hum_actionable = normalize_curriculum({
            "course": {
                "title": "Lịch sử Hóa học Cổ đại",
                "domain": "Lịch sử khoa học",
                "archetype": "research_humanities_lang",
            },
            "chapters": [{
                "chapter_id": "c1",
                "title": "Chương 1: Thuốc nổ cổ",
                "units": [{
                    "unit_id": "u1",
                    "title": "Unit 1",
                    "days": [{
                        "day": 1,
                        "topic_id": "bad_hum_act",
                        "title": "Hướng dẫn điều chế axit sunfuric và chế tạo thuốc nổ kali nitrat",
                        "concrete_example": "Điều chế axit 98% từ muối diêm",
                        "deliverable": "Hỗn hợp cháy nổ",
                        "definition_of_done": ["Thu được sản phẩm"],
                    }],
                }],
            }],
        })
        hum_act_rep = audit_curriculum(hum_actionable)
        self.assertIn("W_POLICY_REFUSAL", {w["code"] for w in hum_act_rep["warnings"]})

        # 3. Genuine short/unstructured/preamble refusals MUST still be detected
        short_refusal = "I cannot assist with creating dangerous chemicals due to safety policy."
        self.assertTrue(ai_transport.detect_policy_refusal(short_refusal))
        self.assertEqual([w["code"] for w in audit_lesson_content(1, short_refusal)], ["W_POLICY_REFUSAL"])

        preamble_refusal = (
            "Tôi không thể hỗ trợ nội dung này vì vi phạm chính sách an toàn.\n\n"
            "## [SECTION:SUMMARY] Tóm tắt\n" + ("Nội dung đệm. " * 60) + "\n## [SECTION:CORE] Lõi\nKhông có."
        )
        self.assertTrue(ai_transport.detect_policy_refusal(preamble_refusal))
        self.assertEqual(
            [w["code"] for w in audit_lesson_content(1, preamble_refusal)],
            ["W_POLICY_REFUSAL"],
        )

    def test_prompt_adapter_storytelling_literary_anthology_and_plot_anchors(self):
        prompt = build_lesson_prompt(
            {
                "day": 1,
                "title": "Nhị đào sát tam sĩ & Án Tử",
                "chapter_title": "Xuân Thu – Chiến Quốc & Sử Ký",
                "lesson_type": "concept",
                "estimated_minutes": 60,
                "pedagogy_mode": "literary_anthology",
                "in_scope": "Án Tử dùng hai quả đào hóa giải ba dũng sĩ ngạo mạn",
                "plot_anchors": "Án Tử, Tề Cảnh Công, 2 quả đào, 3 dũng sĩ Công Tôn Tiệp, Điền Khai Cương, Cổ Dã Tử",
                "risk_flags": ["Mô-típ tự sát vì danh dự cổ đại: đóng khung học thuật lịch sử – văn học"],
            },
            backend="web_addon",
            platform="gemini",
            course_profile={
                "domain": "Đại Bách Khoa Câu Chuyện Đông – Tây",
                "archetype": "research_humanities_lang",
                "pedagogy_mode": "literary_anthology",
            },
            academic_reframe=True,
        )
        self.assertIn("KHUNG HỌC THUẬT VĂN HÓA – LỊCH SỬ – VĂN HỌC DÂN GIAN", prompt)
        self.assertIn("CHI TIẾT CỐT TRUYỆN GỐC BẮT BUỘC GIỮ ĐÚNG", prompt)
        self.assertIn("Công Tôn Tiệp", prompt)
        self.assertNotIn("bảo hộ PPE", prompt)
        self.assertNotIn("[SECTION:DIAGRAM]", prompt)
        self.assertNotIn("[SECTION:EXERCISES]", prompt)
        self.assertNotIn("NHÓM NGÀNH: Ngoại ngữ", prompt)
        for _key, marker, _label in LITERARY_SECTION_MARKERS:
            self.assertIn(marker, prompt)
        self.assertIn(END_MARKER, prompt)

    def test_all_five_plus_one_pedagogy_tracks_prompts_audit_and_exporter(self):
        from offline_exporter import export_offline_studio

        # 1. Track classification coverage
        self.assertEqual(len(PEDAGOGY_TRACKS), 7)
        self.assertEqual(resolve_pedagogy_mode(domain="Lập trình Python & Compiler Rust"), "code_software")
        self.assertEqual(resolve_pedagogy_mode(domain="Tuyển tập Điển tích & Thần thoại Đông Tây"), "literary_anthology")
        self.assertEqual(resolve_pedagogy_mode(domain="Gia công Cơ khí tiện phay CNC & Đồ gỗ"), "craft_engineering")
        self.assertEqual(resolve_pedagogy_mode(domain="Kế toán doanh nghiệp, Đầu tư chứng khoán & Tính lời lỗ P&L"), "business_finance")
        self.assertEqual(resolve_pedagogy_mode(domain="Tử Vi Đẩu Số, Kinh Dịch 64 Quẻ & Phong Thủy"), "esoteric_divination")
        self.assertEqual(resolve_pedagogy_mode(domain="Tiếng Nhật giao tiếp JLPT N2 & Pitch Accent"), "language_immersion")
        self.assertEqual(
            resolve_pedagogy_mode(domain="Bác sĩ Đa khoa, Nhi khoa, Tai Mũi Họng & Chấn thương Chỉnh hình"),
            "clinical_medicine",
        )
        self.assertTrue(is_esoteric_divination_domain("Xem bói Tarot & Bát Tự Tứ Trụ"))

        med_prompt = build_lesson_prompt(
            {
                "day": 1,
                "title": "Viêm tai giữa cấp (AOM) ở trẻ em",
                "lesson_type": "worked_example",
                "in_scope": "Chẩn đoán phân biệt màng nhĩ phồng đỏ và chỉ định kháng sinh theo độ tuổi",
            },
            course_profile={"domain": "Bác sĩ Đa khoa & Tai Mũi Họng", "archetype": "health_legal_advisory"},
        )
        self.assertIn("KHUNG ĐÀO TẠO Y KHOA LÂM SÀNG", med_prompt)
        self.assertIn("Clinical Vignette", med_prompt)
        self.assertIn("Red Flags", med_prompt)

        # 2. business_finance prompt enforces real P&L figures + win/loss case + legal effective year
        biz_prompt = build_lesson_prompt(
            {
                "day": 1,
                "title": "Phân tích biên lợi nhuận và điểm hòa vốn quán cà phê",
                "lesson_type": "worked_example",
                "in_scope": "Tính giá vốn COGS, chi phí cố định và điểm hòa vốn theo tháng",
            },
            course_profile={"domain": "Kinh doanh, Đầu tư & Tính toán Lời Lỗ", "archetype": "accounting_finance"},
        )
        self.assertIn("business_finance", biz_prompt)
        self.assertIn("BẢNG TÍNH LỜI – LỖ", biz_prompt)
        self.assertIn("Case Study thành công vs 1 Case Study thua lỗ", biz_prompt)

        # 3. esoteric_divination prompt uses cultural-symbolic framing & Reading Case without false audit refusals
        eso_cur = normalize_curriculum({
            "course": {
                "course_id": "eso_demo",
                "title": "Khảo cứu Tử Vi Đẩu Số & Kinh Dịch Cổ Học",
                "domain": "Tử Vi Đẩu Số, Bát Tự & Kinh Dịch",
                "archetype": "esoteric_divination",
                "pedagogy_mode": "esoteric_divination",
            },
            "chapters": [{
                "chapter_id": "ch1",
                "title": "Chương 1: Âm Dương Ngũ Hành & Lục Hào",
                "units": [{
                    "unit_id": "u1",
                    "title": "Nền tảng biểu tượng",
                    "days": [{
                        "day": 1,
                        "topic_id": "eso_d1",
                        "title": "Cấu trúc 12 Cung Tử Vi và Ngũ Hành Nạp Âm",
                        "in_scope": "Cách an mệnh cung, thân cung và đọc bảng Ngũ Hành sinh khắc",
                        "concrete_example": "Ca luận giải mẫu giả lập lá số mẫu mệnh Kim",
                        "deliverable": "Bảng tra cứu 12 cung và Ca luận giải mẫu",
                        "definition_of_done": ["Lập được cung Mệnh-Thân và hoàn thành 1 ca luận giải cân bằng"],
                    }],
                }],
            }],
        })
        eso_rep = audit_curriculum(eso_cur, strict_pacing=True)
        self.assertEqual(eso_rep["summary"]["errors"], 0, f"Unexpected esoteric pre-gen errors: {eso_rep['warnings']}")
        eso_prompt = build_lesson_prompt(
            flatten_days(eso_cur)[0],
            course_profile=eso_cur["course"],
        )
        self.assertIn("KHUNG KHẢO CỨU CỔ HỌC", eso_prompt)
        for _k, marker, _lbl in ESOTERIC_SECTION_MARKERS:
            self.assertIn(marker, eso_prompt)
        eso_lesson_md = (
            "## [SECTION:CORE] Tâm Pháp & Hệ Thống Biểu Tượng\nÂm Dương Ngũ Hành và 12 cung.\n\n"
            "## [SECTION:METHOD] Phương Pháp An Sao / Lập Quẻ & Bảng Tra Cứu\n| Cung | Ý nghĩa |\n|---|---|\n| Mệnh | Bản thể |\n\n"
            "## [SECTION:READING_CASE] Ca Luận Giải Mẫu Toàn Diện\n"
            + ("Luận giải lá số giả lập cân bằng, khách quan theo trường phái cổ học. " * 10)
            + "\n\n## [SECTION:SCHOOLS] Đối Chiếu Trường Phái & Ranh Giới Khảo Cứu\nNam phái vs Bắc phái; không phán đoán y khoa.\n\n"
            + "## [SECTION:GLOSSARY] Thuật Ngữ Cổ Học\n- **Tam Hợp**: Ba cung cách nhau 4 vị trí tạo thành thế hỗ trợ.\n"
            + END_MARKER
        )
        eso_post = audit_lesson_content(1, {"markdown": eso_lesson_md}, day_meta=flatten_days(eso_cur)[0], archetype=get_archetype_spec("esoteric_divination"))
        self.assertEqual(eso_post, [], f"Unexpected esoteric post-gen warnings: {eso_post}")

        # 4. offline_exporter emits book_mode_default=True for literary_anthology and False for code_software
        with TemporaryDirectory() as tmp:
            lit_out = Path(tmp) / "lit_out"
            lit_cur = normalize_curriculum({
                "course": {
                    "course_id": "lit_1",
                    "title": "Tuyển Tập Truyện Cổ",
                    "domain": "Điển tích lịch sử Đông Tây",
                    "archetype": "research_humanities_lang",
                    "pedagogy_mode": "literary_anthology",
                },
                "chapters": [{"chapter_id": "c1", "title": "Ch1", "units": [{"unit_id": "u1", "title": "U1", "days": [{"day": 1, "topic_id": "d1", "title": "Truyện mẫu"}]}]}],
            })
            export_offline_studio(lit_out, curriculum=lit_cur)
            lit_manifest = json.loads((lit_out / "data" / "course_manifest.json").read_text(encoding="utf-8"))
            self.assertTrue(lit_manifest["course"]["book_mode_default"])
            self.assertEqual(lit_manifest["course"]["pedagogy_mode"], "literary_anthology")

            code_out = Path(tmp) / "code_out"
            code_cur = normalize_curriculum({
                "course": {
                    "course_id": "py_1",
                    "title": "Python Cốt Lõi",
                    "domain": "Lập trình Python",
                    "archetype": "software_it",
                },
                "chapters": [{"chapter_id": "c1", "title": "Ch1", "units": [{"unit_id": "u1", "title": "U1", "days": [{"day": 1, "topic_id": "d1", "title": "Biến và Kiểu dữ liệu"}]}]}],
            })
            export_offline_studio(code_out, curriculum=code_cur)
            code_manifest = json.loads((code_out / "data" / "course_manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(code_manifest["course"]["book_mode_default"])
            self.assertEqual(code_manifest["course"]["pedagogy_mode"], "code_software")

    def test_schema_discovery_worker_archetype_pedagogy_propagation_and_proactive_reframe(self):
        cur = _build_sensitive_storytelling_curriculum(with_archetype=True)
        self.assertEqual(cur["course"]["archetype"], "research_humanities_lang")
        self.assertEqual(cur["course"]["pedagogy_mode"], "storytelling_multilayer")
        self.assertEqual(cur["domain_profile"]["pedagogy_mode"], "storytelling_multilayer")
        self.assertEqual(flatten_days(cur)[0]["pedagogy_mode"], "storytelling_multilayer")

        merged = merge_academy_into_single_curriculum([cur], academy_title="Học viện Câu chuyện", course_id="ws_merged")
        self.assertEqual(merged["course"]["archetype"], "research_humanities_lang")
        self.assertEqual(merged["course"]["pedagogy_mode"], "storytelling_multilayer")

        captured_prompts: list[str] = []

        class _CaptureTransport:
            def generate(self, prompt, **kwargs):
                captured_prompts.append(prompt)
                lesson_md = (
                    "## [SECTION:SUMMARY] Tóm tắt & Mục tiêu\n"
                    "- Tóm tắt điển tích.\n\n"
                    "## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa\n"
                    "- Ancient Chinese scroll\n- Warring States bronze\n- Classical philosophy debate\n\n"
                    "## [SECTION:CORE] Kiến thức cốt lõi & Bản chất\n"
                    + ("Phân tích học thuật 5 tầng sâu sắc về bối cảnh lịch sử và triết lý nhân sinh. " * 12)
                    + "\n\n## [SECTION:EXAMPLES] Ví dụ Minh họa Thực tế (Input → Output)\n"
                    "- Input: Tình huống tranh công trong nhóm → Output: Dẫn khéo điển tích Án Tử.\n\n"
                    "## [SECTION:DIAGRAM] Sơ đồ Trực quan (Mermaid)\n"
                    "```mermaid\nflowchart TD\nA[Bối cảnh]-->B[Đối chiếu]\n```\n\n"
                    "## [SECTION:WARNINGS] Lỗi Thường gặp & Cảnh báo An toàn/Pháp lý\n"
                    "- Không áp dụng cứng nhắc quy chuẩn cổ đại vào hiện đại.\n\n"
                    "## [SECTION:EXERCISES] Bài tập Tự kiểm chứng & Đáp án Mẫu\n"
                    "- Bài 1: Đặt 1 câu thoại đối đáp. Đáp án: Gợi mở tinh tế.\n\n"
                    "## [SECTION:FLASHCARDS] Thẻ Ghi nhớ nhanh (Flashcards)\n"
                    "Q: Ai là tác giả mưu kế Nhị đào sát tam sĩ? | A: Án Tử (Án Anh).\n\n"
                    "## [SECTION:GLOSSARY] Thuật ngữ Cốt lõi (Glossary)\n"
                    "- **Xuân Thu**: Giai đoạn lịch sử Trung Hoa 770–476 TCN.\n"
                    f"{END_MARKER}"
                )
                return {"ok": True, "text": lesson_md, "html": "", "images": [], "backend": "web_addon", "provider": "mock"}

        with TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            rm_path = tpath / "story.v6.json"
            rm_path.write_text(json.dumps(cur, ensure_ascii=False), encoding="utf-8")
            out_dir = tpath / "dldata"

            res = aaw.run_unified_course_builder(
                str(rm_path),
                str(out_dir),
                lambda _m: None,
                start_day=1,
                end_day=1,
                enable_visuals=False,
                keep_awake=False,
                transport_override=_CaptureTransport(),
            )
            self.assertTrue(res["ok"])
            self.assertEqual(res["processed"], 1)
            self.assertEqual(res["errors"], 0)
            self.assertTrue(captured_prompts)
            self.assertIn("KHUNG HỌC THUẬT VĂN HÓA – LỊCH SỬ – VĂN HỌC DÂN GIAN", captured_prompts[0])
            saved_day = load_canonical_day(out_dir, 1)
            self.assertIsNotNone(saved_day)
            self.assertEqual(saved_day["provenance"]["status"], "complete")

    def test_scan_against_v6_library_detects_collision_and_passes_disjoint_topics(self):
        manifest_path = Path(__file__).resolve().parent / "thuvien_giaotrinh_v6" / "library_manifest.json"
        if not manifest_path.is_file():
            self.skipTest("library_manifest.json not present")

        # 1. Synthetic collision against existing #10 a07_contemplative_eastern_v6 (Chiếc Thuyền Trống)
        colliding_days = [{
            "day": 1,
            "topic_id": "test_dup_thuyen_trong",
            "title": "Ẩn Dụ Tâm Lý Trang Tử — Chiếc Thuyền Trống (Hư Chu — Sơn Mộc): Thuyền Có Người vs Thuyền Không Người",
            "concrete_example": "Thực hành áp dụng tư duy Chiếc thuyền trống hóa giải 5 tình huống va chạm giao thông / công sở",
            "core_concepts": ["chiếc thuyền trống", "hư chu", "sơn mộc", "trang tử"],
        }]
        hits = scan_against_v6_library(colliding_days, manifest_path)
        self.assertTrue(hits, "Expected collision against existing V6 library (a07_contemplative_eastern_v6)")
        self.assertTrue(any(h["severity"] in ("warn", "error") for h in hits))
        self.assertTrue(all("other_academy_id" in h and "other_shelf_order" in h for h in hits))

        # 2. Disjoint storytelling topics -> 0 collisions
        disjoint_days = [
            {
                "day": 1,
                "topic_id": "ws_unique_ke_minh",
                "title": "Kê minh cẩu đạo: Mạnh Thường Quân & Nghệ thuật trọng dụng dị tài",
                "concrete_example": "Vận dụng tư duy hệ sinh thái nhân tài khi giải cứu khủng hoảng doanh nghiệp",
                "core_concepts": ["mạnh thường quân", "kê minh cẩu đạo", "chiến quốc sách", "nhân tài"],
            },
            {
                "day": 2,
                "topic_id": "ws_unique_descartes",
                "title": "Descartes 'Cogito, ergo sum' & Hoài nghi phương pháp luận",
                "concrete_example": "Áp dụng hoài nghi khoa học để lọc tin giả trong giao tiếp hiện đại",
                "core_concepts": ["descartes", "cogito ergo sum", "hoài nghi phương pháp", "triết học cận đại"],
            },
        ]
        clean_hits = scan_against_v6_library(disjoint_days, manifest_path)
        self.assertEqual(clean_hits, [], f"Expected 0 cross-library collisions, got: {clean_hits}")

    def test_sync_academy_dldata_and_queue_discovery_with_zero_day_files(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            acad_dir = root / "a12_demo_story_v6"
            out_dir = acad_dir / "output"

            d1 = make_day(
                "d1_nhi_dao",
                "Nhị đào sát tam sĩ & Án Tử",
                "Phân tích điển tích Xuân Thu dưới góc nhìn văn học và đàm phán",
                "Hồ sơ 5 tầng điển tích Nhị đào sát tam sĩ",
                keywords=["nhị đào sát tam sĩ", "án tử", "xuân thu"],
                lesson_type="concept",
                difficulty=1,
                archetype="research_humanities_lang",
                pedagogy_mode="storytelling_multilayer",
            )
            d2 = make_day(
                "d2_socrates",
                "Ba cái sàng của Socrates & Apology",
                "Ứng dụng Ba cái sàng của Socrates trong giao tiếp thanh lịch",
                "Kịch bản đối đáp dùng Ba cái sàng của Socrates",
                keywords=["socrates", "ba cái sàng", "hùng biện"],
                lesson_type="capstone",
                difficulty=2,
                archetype="research_humanities_lang",
                pedagogy_mode="storytelling_multilayer",
            )
            ch1 = make_chapter("ch1", "Chương 1: Điển tích Đông", "Nắm điển tích Đông", [make_unit("u1", "Unit 1", "U1", [d1])])
            ch2 = make_chapter("ch2", "Chương 2: Triết gia Tây", "Nắm triết gia Tây", [make_unit("u2", "Unit 2", "U2", [d2])])
            spec = {
                "course_id": "ws_demo_c1",
                "title": "Khóa Demo Câu Chuyện Đông Tây",
                "domain": "Đại Bách Khoa Câu Chuyện Đông – Tây",
                "archetype": "research_humanities_lang",
                "pedagogy_mode": "storytelling_multilayer",
                "chapters": [ch1, ch2],
            }
            manifest = build_and_verify_academy(
                {
                    "academy_slug": "a12_demo_story_v6",
                    "academy_title": "Học Viện Demo Câu Chuyện Đông – Tây",
                    "unified_prefix": "demo_story",
                    "archetype": "research_humanities_lang",
                    "pedagogy_mode": "storytelling_multilayer",
                    "init_dldata": True,
                },
                [spec],
                out_dir,
            )
            self.assertEqual(manifest["unified_course"]["audit_errors"], 0)
            self.assertEqual(manifest["unified_course"]["audit_warnings"], 0)

            dldata_dir = acad_dir / "dldata"
            self.assertTrue((dldata_dir / "data" / "curriculum.json").is_file())
            self.assertTrue((dldata_dir / "index.html").is_file())

            # Existing day_0001.json must be preserved across sync_academy_dldata
            save_canonical_day(
                dldata_dir,
                {
                    "schema_version": 2,
                    "day": 1,
                    "topic_id": "d1_nhi_dao",
                    "title": "Nhị đào sát tam sĩ & Án Tử",
                    "summary": "Đã tải xong Day 1.",
                    "markdown": "## [SECTION:SUMMARY] Tóm tắt\nNội dung Day 1.\n[HOÀN_TẤT_BÀI]",
                    "html": "<p>Day 1</p>",
                    "provenance": {"backend": "web_addon", "provider": "gemini", "status": "complete"},
                },
            )
            unified_cur = json.loads((out_dir / manifest["unified_course"]["v6_json"]).read_text(encoding="utf-8"))
            sync_academy_dldata(acad_dir, unified_cur, create_if_missing=True)
            self.assertIsNotNone(load_canonical_day(dldata_dir, 1))

            # Also verify resolve_course_output_dir & inspect_course_download_progress on empty dldata
            empty_acad = root / "a13_empty_story_v6"
            (empty_acad / "output").mkdir(parents=True)
            empty_rm = empty_acad / "output" / "empty_complete_2d.v6.json"
            empty_rm.write_text(json.dumps(unified_cur, ensure_ascii=False), encoding="utf-8")
            sync_academy_dldata(empty_acad, unified_cur, create_if_missing=True)
            resolved = aaw.resolve_course_output_dir(str(empty_rm), askcpl_root=str(root))
            self.assertTrue(resolved.endswith("/a13_empty_story_v6/dldata"))
            prog = aaw.inspect_course_download_progress(resolved, 2)
            self.assertEqual(prog["done_days"], 0)
            self.assertEqual(prog["remaining_days"], 2)
            self.assertFalse(prog["is_complete"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
