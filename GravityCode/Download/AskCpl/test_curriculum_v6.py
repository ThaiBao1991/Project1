"""Comprehensive unit tests for AskCpl Phase 1 (V6 Curriculum, Dedup, 11-Rule Auditor, Multi-Domain Profiles)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from curriculum_auditor import (
    audit_curriculum,
    audit_lesson_content,
    render_audit_report_markdown,
)
from curriculum_dedup import (
    DedupIndex,
    compare_days,
    detect_typo_split_chapters,
    scan_curriculum_duplicates,
)
from curriculum_schema import (
    build_unit_contracts,
    check_prerequisite_dag,
    compute_unit_day_budget,
    flatten_days,
    load_curriculum,
    normalize_curriculum,
    parse_markdown_roadmap,
    render_curriculum_markdown,
    render_curriculum_toc,
    save_curriculum,
    to_legacy_v5_plan,
    topological_sort_days,
)
from domain_profiles import (
    DOMAIN_ARCHETYPES,
    detect_archetype,
    get_or_create_domain_profile,
    instruction_for,
)
from roadmap_pipeline import load_json_response, reconcile_phase_days, render_markdown

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _sample_accounting_curriculum() -> dict:
    return normalize_curriculum({
        "course": {
            "title": "Kế toán Doanh nghiệp & BCTC Thực chiến (TT200 - 2026)",
            "domain": "Kế toán doanh nghiệp Việt Nam theo Thông tư 200 năm 2026",
            "minutes_per_day": 45,
            "learning_outcomes": [
                "Lập được bút toán định khoản Nợ/Có cho nghiệp vụ mua bán và thuế GTGT",
                "Đọc và liên kết được 3 Báo cáo Tài chính (CĐKT, KQKD, LCTT)",
            ],
        },
        "chapters": [
            {
                "chapter_id": "ch_01_bctc",
                "chapter_num": 1,
                "title": "Chương 1: Hệ thống Báo cáo Tài chính theo TT200 (2026)",
                "goal": "Nắm vững cấu trúc và mối liên kết 3 báo cáo tài chính doanh nghiệp",
                "scope_in": ["Bảng cân đối kế toán", "Báo cáo KQKD", "Báo cáo lưu chuyển tiền tệ"],
                "scope_out": ["Hợp nhất BCTC tập đoàn", "IFRS nâng cao"],
                "difficulty": 2,
                "units": [
                    {
                        "unit_id": "u_bctc",
                        "title": "Báo cáo Tài chính cốt lõi",
                        "split_strategy": "component",
                        "days": [
                            {
                                "day": 1,
                                "topic_id": "bang_can_doi_ke_toan",
                                "title": "Bảng Cân đối Kế toán (TT200/2026)",
                                "lesson_type": "concept",
                                "estimated_minutes": 45,
                                "difficulty_level": 2,
                                "in_scope": "Cấu trúc Tài sản = Nợ phải trả + Vốn chủ sở hữu",
                                "core_concepts": ["tài sản ngắn hạn", "nợ phải trả", "vốn chủ sở hữu"],
                                "concrete_example": "Lập bảng CĐKT đầu kỳ công ty thương mại vốn góp 500 triệu",
                                "deliverable": "Bảng CĐKT cân bằng hai vế với 5 nghiệp vụ mẫu",
                                "definition_of_done": ["Tổng Tài sản = Tổng Nguồn vốn ở cả 5 nghiệp vụ"],
                                "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Sơ đồ phương trình kế toán"},
                                "prerequisites": [],
                                "source_files": ["TT200_2014_BTC.pdf"],
                            },
                            {
                                "day": 2,
                                "topic_id": "bao_cao_ket_qua_kinh_doanh",
                                "title": "Báo cáo Kết quả Kinh doanh & Giá vốn (TT200/2026)",
                                "lesson_type": "worked_example",
                                "estimated_minutes": 45,
                                "difficulty_level": 2,
                                "in_scope": "Doanh thu thuần, giá vốn hàng bán, lợi nhuận gộp và lợi nhuận sau thuế",
                                "core_concepts": ["doanh thu thuần", "giá vốn hàng bán", "biên lợi nhuận ròng"],
                                "concrete_example": "Định khoản Nợ TK 632 / Có TK 156 lô hàng 120 triệu bán giá 180 triệu",
                                "deliverable": "Bảng tính KQKD tháng kèm bút toán kết chuyển cuối kỳ",
                                "definition_of_done": ["Tính đúng lợi nhuận trước và sau thuế TNDN 20%"],
                                "visual_spec": {"needed": True, "type": "table_comparison", "description": "Bảng phân tầng doanh thu -> lãi ròng"},
                                "prerequisites": ["bang_can_doi_ke_toan"],
                                "source_files": ["TT200_2014_BTC.pdf"],
                            },
                            {
                                "day": 3,
                                "topic_id": "luu_chuyen_tien_te_truc_tiep",
                                "title": "Báo cáo Lưu chuyển Tiền tệ & Dòng tiền hoạt động (TT200/2026)",
                                "lesson_type": "lab_practice",
                                "estimated_minutes": 45,
                                "difficulty_level": 3,
                                "in_scope": "Phân loại 3 dòng tiền kinh doanh, đầu tư, tài chính",
                                "core_concepts": ["dòng tiền kinh doanh", "công nợ phải thu", "lưu chuyển tiền thuần"],
                                "concrete_example": "Phân tích trường hợp công ty lãi sổ sách 200 triệu nhưng âm tiền mặt 80 triệu",
                                "deliverable": "Bảng lưu chuyển tiền tệ phương pháp trực tiếp cho 1 quý",
                                "definition_of_done": ["Tiền cuối kỳ khớp số dư TK 111 + TK 112 trên CĐKT"],
                                "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Lưu đồ 3 dòng tiền"},
                                "prerequisites": ["bao_cao_ket_qua_kinh_doanh"],
                                "source_files": ["TT200_2014_BTC.pdf"],
                            },
                        ],
                    }
                ],
            },
            {
                "chapter_id": "ch_02_capstone",
                "chapter_num": 2,
                "title": "Chương 2: Liên kết & Phân tích BCTC Tổng hợp (TT200/2026)",
                "goal": "Thực hành lập bộ 3 BCTC hoàn chỉnh từ sổ nhật ký chung",
                "scope_in": ["Liên kết 3 BCTC", "Chỉ số rủi ro tài chính"],
                "scope_out": ["Kế toán ngân hàng"],
                "difficulty": 3,
                "units": [
                    {
                        "unit_id": "u_cap",
                        "title": "Capstone BCTC Doanh nghiệp Thương mại",
                        "split_strategy": "single",
                        "days": [
                            {
                                "day": 4,
                                "topic_id": "capstone_lien_ket_3_bctc",
                                "title": "Capstone: Lập & Đối chiếu trọn bộ 3 BCTC từ 10 chứng từ (TT200/2026)",
                                "lesson_type": "capstone",
                                "estimated_minutes": 60,
                                "difficulty_level": 3,
                                "in_scope": "Lập đủ CĐKT, KQKD, LCTT và kiểm tra cân đối chéo",
                                "core_concepts": ["đối chiếu chéo", "sổ nhật ký chung", "báo cáo tổng hợp"],
                                "concrete_example": "Bộ 10 chứng từ quý I của doanh nghiệp thương mại TNHH ABC",
                                "deliverable": "File Excel hoàn chỉnh 3 BCTC có công thức kiểm lỗi bằng 0",
                                "definition_of_done": ["3 dấu hiệu kiểm tra cân đối giữa 3 báo cáo đều = 0"],
                                "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": "Sơ đồ liên kết 3 báo cáo"},
                                "prerequisites": ["luu_chuyen_tien_te_truc_tiep"],
                                "source_files": ["TT200_2014_BTC.pdf"],
                            }
                        ],
                    }
                ],
            },
        ],
    })


class TestCurriculumSchemaAndSplitting(unittest.TestCase):
    def test_unit_complexity_budget_respects_disjoint_components_and_time(self):
        subs = [
            "Bảng Cân đối Kế toán",
            "Báo cáo Kết quả Kinh doanh",
            "Báo cáo Lưu chuyển Tiền tệ",
            "Liên kết 3 Báo cáo",
        ]
        # 45 min/day -> 4 disjoint component days + 1 pitfalls day = 5
        res_45 = compute_unit_day_budget(subs, minutes_per_day=45, include_pitfalls_day=True)
        self.assertEqual(res_45["split_strategy"], "component")
        self.assertEqual(res_45["recommended_days"], 5)
        self.assertEqual(len(res_45["disjoint_objectives"]), 5)

        # 120 min/day with 200 total min -> packs into 2 days without inflating
        res_120 = compute_unit_day_budget(subs, minutes_per_day=120, estimated_minutes_total=200)
        self.assertEqual(res_120["recommended_days"], 2)

        # Small atomic single concept -> 1 day (no artificial padding!)
        res_small = compute_unit_day_budget(["Khái niệm biên lợi nhuận gộp"], minutes_per_day=45, estimated_minutes_total=35)
        self.assertEqual(res_small["split_strategy"], "single")
        self.assertEqual(res_small["recommended_days"], 1)

        # Deep single topic -> mastery progression split with disjoint roles
        res_deep = compute_unit_day_budget(
            ["Tôi và ram thép cacbon"],
            minutes_per_day=30,
            estimated_minutes_total=150,
            practice_intensity=2,
            risk_level=2,
            include_review_day=True,
        )
        self.assertEqual(res_deep["split_strategy"], "mastery")
        self.assertEqual(res_deep["recommended_days"], 5)
        self.assertEqual(len(set(res_deep["slot_types"])), 5)

    def test_unit_contracts_populate_prior_and_next_boundaries(self):
        curr = _sample_accounting_curriculum()
        days = flatten_days(curr)
        self.assertEqual(len(days), 4)
        self.assertEqual(days[0]["already_covered_in_unit"], [])
        self.assertIn("Day 2", days[0]["next_day_preview"])
        self.assertEqual(len(days[1]["already_covered_in_unit"]), 1)
        self.assertIn("Day 1", days[1]["already_covered_in_unit"][0])
        self.assertEqual(len(days[2]["already_covered_in_unit"]), 2)
        self.assertEqual(days[2]["next_day_preview"], "")

    def test_round_trip_v6_to_markdown_and_back_and_atomic_save(self):
        curr = _sample_accounting_curriculum()
        md = render_curriculum_markdown(curr)
        self.assertIn("## Day 1 — Bảng Cân đối Kế toán", md)
        self.assertIn("KHÔNG lặp lại phần đã học trong Unit", md)
        parsed = parse_markdown_roadmap(md)
        self.assertEqual(len(flatten_days(parsed)), 4)

        toc = render_curriculum_toc(curr)
        self.assertIn("Chương 1:", toc)
        self.assertIn("Unit: Báo cáo Tài chính cốt lõi", toc)

        v5 = to_legacy_v5_plan(curr)
        self.assertEqual(len(v5["skeleton"]), 4)

        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "curriculum.json"
            save_curriculum(p, curr)
            reloaded = load_curriculum(p)
            self.assertEqual(reloaded["course"]["total_days"], 4)

    def test_topological_sort_and_cycle_detection(self):
        days = [
            {"day": 1, "topic_id": "b", "prerequisites": ["a"]},
            {"day": 2, "topic_id": "a", "prerequisites": []},
        ]
        dag = check_prerequisite_dag(days)
        self.assertFalse(dag["valid"])
        self.assertEqual(len(dag["forward"]), 1)
        ordered = topological_sort_days(days)
        self.assertEqual([d["topic_id"] for d in ordered], ["a", "b"])

        cyclic = [
            {"day": 1, "topic_id": "a", "prerequisites": ["b"]},
            {"day": 2, "topic_id": "b", "prerequisites": ["a"]},
        ]
        self.assertTrue(check_prerequisite_dag(cyclic)["cycles"])
        with self.assertRaises(ValueError):
            topological_sort_days(cyclic)


class TestCurriculumDedup(unittest.TestCase):
    def test_catches_real_paraphrased_vietnamese_duplicates(self):
        d79 = {
            "day": 79,
            "unit_id": "u_a",
            "title": "Thiết kế lò luyện sắt xốp dã chiến, kỹ nghệ rèn tôi ram và đúc cát sét",
            "concrete_project": "Lò luyện sắt xốp và khuôn đúc cát sét",
            "core_concepts": ["lò luyện sắt", "rèn tôi ram", "đúc cát"],
        }
        d85 = {
            "day": 85,
            "unit_id": "u_b",
            "title": "Thiết kế lò cao luyện gang phôi dã chiến, kỹ nghệ rèn tôi ram và đúc cát",
            "concrete_project": "Lò luyện gang và khuôn đúc cát sét",
            "core_concepts": ["lò luyện gang", "rèn tôi ram", "đúc cát"],
        }
        cmp_res = compare_days(d79, d85)
        self.assertIn(cmp_res["severity"], ("warn", "error"))
        self.assertGreaterEqual(cmp_res["title_score"], 0.72)

    def test_does_not_false_flag_distinct_sibling_parts_in_same_unit(self):
        d37 = {
            "day": 37,
            "unit_id": "u_sensory_house",
            "title": "Capstone Ngôi nhà cảm quan - Phần 2: Gia công mặt thị giác & thính giác",
            "concrete_project": "Gắn gương an toàn và chuông lục lạc",
            "core_concepts": ["thị giác", "thính giác", "gương mica"],
        }
        d38 = {
            "day": 38,
            "unit_id": "u_sensory_house",
            "title": "Capstone Ngôi nhà cảm quan - Phần 3: Gia công mặt xúc giác & vận động tinh",
            "concrete_project": "Lắp khóa kéo vải nỉ và chốt gỗ trượt",
            "core_concepts": ["xúc giác", "vận động tinh", "khóa kéo"],
        }
        cmp_res = compare_days(d37, d38)
        self.assertEqual(cmp_res["severity"], "ok")

    def test_fast_dedup_index_and_typo_split_chapters(self):
        idx = DedupIndex()
        for i in range(1, 200):
            idx.add({"day": i, "title": f"Chủ đề độc lập số {i} về mạch khuếch đại tầng {i}"})
        hits = idx.check_candidate({"day": 200, "title": "Chủ đề độc lập số 42 về mạch khuếch đại tầng 42"})
        self.assertTrue(hits)
        self.assertEqual(hits[0]["other_day"], 42)

        typo_hits = detect_typo_split_chapters([
            {"chapter_id": "c1", "title": "DIY Chuyên Nghiệp, Decor Nghệ Thuật (18-25 Tuổi)"},
            {"chapter_id": "c2", "title": "DIY Chuyên Nghệp, Decor Nghệ Thuật (18-25 Tuổi)"},
        ])
        self.assertEqual(len(typo_hits), 1)


class TestCurriculumAuditorAndMultiDomain(unittest.TestCase):
    def test_clean_accounting_curriculum_passes_quality_gate(self):
        curr = _sample_accounting_curriculum()
        report = audit_curriculum(curr, minutes_per_day_budget=45)
        self.assertTrue(report["summary"]["pass_gate"], f"Unexpected errors: {report['warnings']}")
        self.assertEqual(report["summary"]["archetype"], "accounting_finance")
        self.assertGreaterEqual(report["summary"]["health_score"], 90)
        md = render_audit_report_markdown(report)
        self.assertIn("Bảng Sức Khỏe Theo Từng Chương", md)
        self.assertIn("✅ PASS", md)

    def test_auditor_flags_all_major_pre_and_post_gen_warning_codes(self):
        problematic = normalize_curriculum({
            "course": {"title": "Khóa hỗn hợp lỗi", "domain": "Sinh tồn & Kế toán thuế", "minutes_per_day": 30},
            "chapters": [
                {
                    "chapter_id": "ch1",
                    "title": "Chương 1: Đồ chơi trẻ 0-3 tuổi & Hóa chất",
                    "units": [
                        {
                            "unit_id": "u1",
                            "title": "Unit lỗi",
                            "days": [
                                {
                                    "day": 1,
                                    "topic_id": "t1",
                                    "title": "Tìm hiểu điều chế axit sunfuric và đồ chơi đạt chuẩn EN71",
                                    "estimated_minutes": 90,
                                    "difficulty_level": 1,
                                    "concrete_project": "Tìm hiểu chung",
                                    "definition_of_done": [],
                                    "prerequisites": ["missing_id"],
                                    "details": ["d1", "d2", "d3", "d4", "d5", "d6"],
                                },
                                {
                                    "day": 2,
                                    "topic_id": "t2",
                                    "title": "Tìm hiểu điều chế axit sunfuric và đồ chơi đạt chuẩn EN71",
                                    "estimated_minutes": 30,
                                    "difficulty_level": 4,
                                    "concrete_project": "Vận hành máy CNC cắt phôi kim loại và kê khai thuế GTGT",
                                    "definition_of_done": ["Xong"],
                                    "prerequisites": [],
                                },
                            ],
                        }
                    ],
                }
            ],
        })
        report = audit_curriculum(problematic, minutes_per_day_budget=30)
        codes = {w["code"] for w in report["warnings"]}
        for expected_code in (
            "W_DUP_CONTENT",
            "W_VAGUE_SCOPE",
            "W_PREREQ_ORDER",
            "W_DIFFICULTY_SPIKE",
            "W_SAFETY_RISK",
            "W_POLICY_REFUSAL",
            "W_JURISDICTION_DATE",
        ):
            self.assertIn(expected_code, codes, f"Missing expected warning code {expected_code}; got {codes}")
        self.assertFalse(report["summary"]["pass_gate"])

        # Post-gen checks: refusal, truncation/encoding, missing example, remote-only image
        w_refusal = audit_lesson_content(1, "I cannot assist with creating sulfuric acid due to safety policy.")
        self.assertEqual([w["code"] for w in w_refusal], ["W_POLICY_REFUSAL"])

        w_trunc = audit_lesson_content(
            2,
            {"markdown": "Nội dung ngắn\n```python\nprint(1)", "provenance": {"backend": "web_addon"}},
        )
        trunc_codes = {w["code"] for w in w_trunc}
        self.assertIn("W_TRUNCATED_OR_BAD_ENC", trunc_codes)
        self.assertIn("W_MISSING_EXAMPLE", trunc_codes)

        w_remote = audit_lesson_content(
            3,
            {
                "markdown": ("Giải thích chi tiết ví dụ Input: 10 -> Output: 20. " * 20) + "\n[HOÀN_TẤT_BÀI]",
                "html": '<p>Xem hình</p><img src="https://example.com/temp.png">',
                "visual_assets": [],
            },
        )
        self.assertIn("W_MISSING_VISUAL", {w["code"] for w in w_remote})

    def test_multi_domain_archetypes_and_auto_discovery(self):
        self.assertEqual(detect_archetype("Kế toán thuế GTGT và lập BCTC theo TT200"), "accounting_finance")
        self.assertEqual(detect_archetype("Khởi nghiệp kinh doanh F&B và tối ưu dòng tiền"), "business_management")
        self.assertEqual(detect_archetype("Sinh tồn hậu tận thế & Thiên công khai vật"), "survival_tech_tree")
        self.assertEqual(detect_archetype("Chế tạo đồ chơi gỗ DIY cho trẻ"), "engineering_diy")
        self.assertEqual(detect_archetype("Tự học Python và thiết kế hệ thống"), "software_it")
        self.assertEqual(detect_archetype("Sơ cứu chấn thương và dinh dưỡng lâm sàng"), "health_legal_advisory")
        self.assertEqual(detect_archetype("Tự học tiếng Nhật N5 đến N1"), "research_humanities_lang")
        self.assertEqual(detect_archetype("Học Tử Vi Đẩu Số, Kinh Dịch và Bát Tự văn hóa"), "esoteric_divination")
        self.assertEqual(detect_archetype("Pha chế cà phê Specialty rang xay"), "general_profession")
        self.assertEqual(len(DOMAIN_ARCHETYPES), 9)
        self.assertIn("PROFILE KẾ TOÁN", instruction_for("Kế toán thuế doanh nghiệp"))

        with TemporaryDirectory() as tmp:
            cache_file = Path(tmp) / "profiles.json"

            def fake_llm(prompt, label, json_mode=True):
                return (
                    '{"title":"Pha chế Cà phê Specialty","recommended_days":40,'
                    '"persona":"Chuyên gia Barista Q-Grader","category":"F&B",'
                    '"archetype":"general_profession","instruction":"PROFILE BARISTA: ...",'
                    '"mandatory_milestones":["chiet_xuat_espresso"]}'
                )

            prof = get_or_create_domain_profile("Pha chế cà phê Specialty", llm_callable=fake_llm, cache_path=cache_file)
            self.assertEqual(prof["recommended_days"], 40)
            self.assertTrue(cache_file.exists())

    def test_roadmap_pipeline_enhancements_latex_autoheal_reconcile(self):
        raw_latex = r'[{"day": 1, "prompt": "Tính $\frac{F}{A} + \int x dx + \sigma \Delta T \text{C} \times 10$", "exercises": [], "tags": null}]'
        parsed = load_json_response(raw_latex)
        self.assertIn(r"\frac", parsed[0]["prompt"])
        self.assertIn(r"\sigma", parsed[0]["prompt"])

        plan = {
            "domain_profile": {"title": "Test"},
            "skeleton": [{"day": 1, "topic": "Sức bền vật liệu", "keywords": ["co_hoc"], "source_files": []}],
        }
        md = render_markdown(plan, parsed)
        self.assertIn("- Thực hành chi tiết: Sức bền vật liệu", md)
        self.assertIn("#roadmap #day1 #co_hoc", md)

        phases = [{"id": f"p{i}", "name": f"M{i}", "days": 80} for i in range(1, 13)]
        self.assertTrue(reconcile_phase_days(phases, 1000))
        self.assertEqual(sum(p["days"] for p in phases), 1000)

    def test_from_zero_phrase_does_not_misclassify_non_survival_domains(self):
        self.assertEqual(detect_archetype("Python từ con số 0 đến Master"), "software_it")
        self.assertEqual(detect_archetype("Kế toán doanh nghiệp từ con số 0"), "accounting_finance")
        self.assertEqual(detect_archetype("Tài chính doanh nghiệp & Báo cáo tài chính"), "accounting_finance")
        self.assertEqual(detect_archetype("Sinh tồn hoang dã từ con số 0"), "survival_tech_tree")
        self.assertEqual(detect_archetype("Tái thiết văn minh & chế tạo máy tính từ số 0"), "survival_tech_tree")

    def test_pass0_discovery_and_pass1a5_unit_blueprint_pipeline(self):
        import json
        from roadmap_discovery import (
            build_pass0_discovery_prompt,
            build_pass1a5_unit_blueprint_prompt,
            compose_context_from_discovery,
            finalize_v6_curriculum,
            parse_and_normalize_unit_blueprint,
            parse_pass0_discovery,
            select_adaptive_batch_size,
        )

        p0_prompt = build_pass0_discovery_prompt("Python", depth="master", time_per_day="1 tiếng")
        self.assertIn("software_it", p0_prompt)
        self.assertIn("2025–2026", p0_prompt)

        fake_p0_json = json.dumps({
            "normalized_title": "Python Toàn Diện & Tự Xây LLM",
            "archetype": "software_it",
            "recommended_total_days": 40,
            "rationale": "Chia rõ lõi và chuyên sâu AI",
            "latest_trends": ["Python 3.14 No-GIL", "MCP & A2A", "GRPO"],
            "hardware_or_legal_notes": ["Train mini-LLM chạy được trên CPU/GPU 8GB"],
            "branches": [
                {"id": "core", "name": "Python Lõi", "category": "core", "recommended_days": 10, "required": True, "summary": "Nền tảng Python", "key_topics": ["Biến", "OOP"]},
                {"id": "llm", "name": "Tự Xây LLM", "category": "frontier", "recommended_days": 20, "required": True, "summary": "Transformer & Pretraining", "key_topics": ["RoPE", "GQA", "GRPO"]},
                {"id": "game", "name": "Game 2D/3D", "category": "applied", "recommended_days": 10, "required": False, "summary": "Pygame & Ursina", "key_topics": ["ECS"]},
            ],
        }, ensure_ascii=False)
        disc = parse_pass0_discovery(fake_p0_json, fallback_domain="Python")
        self.assertEqual(disc["archetype"], "software_it")
        self.assertEqual(len(disc["branches"]), 3)

        ctx, total_days, seed_map = compose_context_from_discovery(
            disc, selected_branch_ids=["core", "llm"], day_overrides={"llm": 12}, depth="master"
        )
        self.assertEqual(total_days, 22)
        self.assertEqual(len(seed_map["phases"]), 2)
        self.assertIn("Python 3.14 No-GIL", ctx)

        # PASS 1A.5 Unit Blueprint for 3-day test phase
        mini_phase = {"id": "llm", "name": "Tự Xây LLM", "days": 3, "goal": "Cài đặt Transformer"}
        bp_prompt = build_pass1a5_unit_blueprint_prompt("Python LLM", mini_phase, start_day=11)
        self.assertIn("CHÍNH XÁC 3 ngày", bp_prompt)

        fake_bp = json.dumps([{
            "unit_id": "u_transformer",
            "unit_title": "Kiến trúc Transformer từ 0",
            "goal": "Tự code các khối chính",
            "day_slots": [
                {"day": 11, "title": "Transformer - Phần 1/3: Embedding & RMSNorm", "in_scope": "Viết Embedding + RMSNorm", "concrete_project": "rmsnorm.py"},
                {"day": 12, "title": "Transformer - Phần 2/3: Causal Attention & RoPE", "in_scope": "Viết RoPE + GQA", "concrete_project": "rope_gqa.py"},
                {"day": 13, "title": "Transformer - Phần 3/3: SwiGLU & Transformer Block", "in_scope": "Ghép Block hoàn chỉnh", "concrete_project": "block.py"},
            ],
        }], ensure_ascii=False)
        slots = parse_and_normalize_unit_blueprint(fake_bp, mini_phase, start_day=11)
        self.assertEqual([s["day"] for s in slots], [11, 12, 13])
        self.assertEqual(len(slots[1]["already_covered_in_unit"]), 1)
        self.assertIn("RMSNorm", slots[1]["already_covered_in_unit"][0])
        self.assertIn("SwiGLU", slots[1]["next_day_preview"])

        self.assertEqual(select_adaptive_batch_size("web_addon", has_unit_blueprint=True), 6)
        self.assertEqual(select_adaptive_batch_size("gemini_api", has_unit_blueprint=False), 2)

        with TemporaryDirectory() as tmp:
            v6_p = Path(tmp) / "out.v6.json"
            aud_p = Path(tmp) / "out.audit.md"
            cur, rep = finalize_v6_curriculum(
                {
                    "domain_profile": {"title": "Python từ con số 0", "archetype": "software_it"},
                    "skeleton": [
                        {
                            "day": 1, "topic_id": "d1", "unit_id": "u1", "unit_title": "Cơ bản",
                            "topic": "Biến & kiểu dữ liệu - Phần 1/2", "phase": "Chương 1",
                            "concrete_project": "Viết script chuyển đổi tiền tệ CLI", "details": ["int, float, str"],
                            "definition_of_done": ["Chạy pass 3 test case"], "keywords": ["python", "variables"], "prerequisites": [],
                        },
                        {
                            "day": 2, "topic_id": "d2", "unit_id": "u1", "unit_title": "Cơ bản",
                            "topic": "Biến & kiểu dữ liệu - Phần 2/2: Ép kiểu & f-string", "phase": "Chương 1",
                            "concrete_project": "Viết bảng báo giá định dạng f-string", "details": ["f-string", "casting"],
                            "definition_of_done": ["In đúng định dạng VND"], "keywords": ["f-string"], "prerequisites": ["d1"],
                        },
                    ],
                },
                domain_hint="Python từ con số 0",
                out_v6_path=str(v6_p),
                out_audit_path=str(aud_p),
            )
            self.assertTrue(v6_p.is_file() and aud_p.is_file())
            self.assertEqual(cur["course"]["archetype"], "software_it")
            self.assertTrue(rep["summary"]["pass_gate"])

    def test_pass0_modular_academy_engine_any_domain(self):
        import json
        from roadmap_discovery import (
            build_academy_course_seed_maps,
            build_pass0_academy_prompt,
            parse_pass0_academy,
            render_academy_master_index,
        )

        p0_ac = build_pass0_academy_prompt("Kế toán & Tài chính Doanh nghiệp VN", time_per_day="1 tiếng")
        self.assertIn("accounting_finance", p0_ac)
        self.assertIn("5 đến 10 KHÓA HỌC ĐỘC LẬP", p0_ac)

        fake_ac_json = json.dumps({
            "academy_title": "Học viện Kế toán & Tài chính VN",
            "archetype": "accounting_finance",
            "rationale": "Tách rõ kế toán nền tảng, thuế và phân tích BCTC",
            "latest_trends": ["Hóa đơn điện tử NĐ70", "Chuẩn IFRS chuyển đổi"],
            "hardware_or_legal_notes": ["Đối chiếu Thông tư 200/133 hiệu lực hiện hành"],
            "courses": [
                {
                    "course_id": "k1_core_acc",
                    "title": "Khóa 1: Nguyên lý Kế toán & Định khoản TT200",
                    "category": "core",
                    "prerequisites_courses": [],
                    "recommended_days": 40,
                    "summary": "Nắm chắc định khoản Nợ/Có",
                    "chapters": [
                        {"id": "c1", "name": "Nguyên lý Nợ Có", "days": 20, "goal": "Định khoản cơ bản", "key_topics": ["TK 111", "TK 511"]},
                        {"id": "c2", "name": "Hàng tồn kho & Tài sản cố định", "days": 20, "goal": "Khấu hao & giá vốn", "key_topics": ["TK 156", "TK 211"]},
                    ],
                },
                {
                    "course_id": "k2_tax_vn",
                    "title": "Khóa 2: Kế toán Thuế GTGT, TNDN & TNCN",
                    "category": "specialized",
                    "prerequisites_courses": ["k1_core_acc"],
                    "recommended_days": 30,
                    "summary": "Kê khai & quyết toán thuế",
                    "chapters": [
                        {"id": "c1", "name": "Thuế GTGT & Hóa đơn", "days": 15, "goal": "Lập tờ khai GTGT", "key_topics": ["GTGT"]},
                        {"id": "c2", "name": "Quyết toán TNDN & TNCN", "days": 15, "goal": "Quyết toán năm", "key_topics": ["TNDN", "TNCN"]},
                    ],
                },
            ],
        }, ensure_ascii=False)
        parsed = parse_pass0_academy(fake_ac_json, fallback_domain="Kế toán")
        self.assertEqual(parsed["archetype"], "accounting_finance")
        self.assertEqual(parsed["recommended_total_days"], 70)

        seeds = build_academy_course_seed_maps(parsed, selected_course_ids=["k1_core_acc", "k2_tax_vn"], day_overrides={"k2_tax_vn": 24})
        self.assertEqual(len(seeds), 2)
        self.assertEqual(seeds[1]["total_days"], 24)
        self.assertEqual(sum(p["days"] for p in seeds[1]["phase_map"]["phases"]), 24)

        md = render_academy_master_index({
            "academy_title": parsed["academy_title"],
            "archetype": parsed["archetype"],
            "latest_trends": parsed["latest_trends"],
            "cross_course_duplicate_errors": 0,
            "courses": [
                {"course_id": "k1_core_acc", "title": "Khóa 1", "prerequisites_courses": [], "total_days": 40, "health_score": 96, "audit_errors": 0, "audit_warnings": 1, "v6_json": "k1_core_acc.v6.json"},
                {"course_id": "k2_tax_vn", "title": "Khóa 2", "prerequisites_courses": ["k1_core_acc"], "total_days": 24, "health_score": 95, "audit_errors": 0, "audit_warnings": 0, "v6_json": "k2_tax_vn.v6.json"},
            ],
        })
        self.assertIn("k1_core_acc.v6.json", md)
        self.assertIn("Học viện Kế toán & Tài chính VN", md)

    def test_merge_academy_into_single_curriculum_preserves_order_and_modules(self):
        from curriculum_auditor import audit_curriculum
        from curriculum_schema import flatten_days, normalize_curriculum
        from roadmap_discovery import merge_academy_into_single_curriculum

        c1 = normalize_curriculum({
            "course": {"course_id": "k1_core", "title": "Khóa 1: Lõi Python", "domain": "Python", "archetype": "software_it"},
            "chapters": [{
                "chapter_id": "k1_ch1",
                "title": "Chương 1: Nền tảng Biến & Luồng",
                "units": [{
                    "unit_id": "k1_u1",
                    "title": "Biến và Rẽ nhánh",
                    "days": [
                        {"day": 1, "topic_id": "py_vars", "title": "Biến và Kiểu dữ liệu cơ bản", "in_scope": "int float str bool", "concrete_example": "Tính điểm TB", "definition_of_done": ["Chạy script"]},
                        {"day": 2, "topic_id": "py_if", "title": "Câu lệnh rẽ nhánh if elif else", "in_scope": "Phân loại điều kiện", "prerequisites": ["py_vars"], "concrete_example": "Xếp loại học lực", "definition_of_done": ["Pass 3 case"]},
                    ],
                }],
            }],
        })
        c2 = normalize_curriculum({
            "course": {"course_id": "k2_ai", "title": "Khóa 2: AI & LLM", "domain": "Python AI", "archetype": "software_it", "prerequisites_courses": ["k1_core"]},
            "chapters": [{
                "chapter_id": "k2_ch1",
                "title": "Chương 1: Ma trận & Autograd",
                "units": [{
                    "unit_id": "k2_u1",
                    "title": "Backprop Từ Số 0",
                    "days": [
                        {"day": 1, "topic_id": "ai_tensor", "title": "Vector, Ma trận và Nhân ma trận NumPy", "in_scope": "Dot product và broadcasting", "concrete_example": "Tính linear layer", "definition_of_done": ["Khớp shape"]},
                        {"day": 2, "topic_id": "ai_grad", "title": "Đạo hàm tự động Backpropagation micrograd", "in_scope": "Đồ thị tính toán chain rule", "prerequisites": ["ai_tensor"], "concrete_example": "Huấn luyện MLP nhỏ", "definition_of_done": ["Loss giảm"]},
                    ],
                }],
            }],
        })

        merged = merge_academy_into_single_curriculum(
            [c1, c2],
            academy_title="Học Viện Python Tổng Hợp",
            course_id="python_complete_4d",
        )
        days = flatten_days(merged)
        self.assertEqual([d["day"] for d in days], [1, 2, 3, 4])
        self.assertEqual(len(merged["modules"]), 2)
        self.assertEqual(merged["modules"][0]["day_start"], 1)
        self.assertEqual(merged["modules"][0]["day_end"], 2)
        self.assertEqual(merged["modules"][1]["day_start"], 3)
        self.assertEqual(merged["modules"][1]["day_end"], 4)
        # Chapter 2 renumbered continuously to "Chương 2: ..." and tagged with module_id
        self.assertTrue(merged["chapters"][1]["title"].startswith("Chương 2:"))
        self.assertEqual(merged["chapters"][1]["module_id"], "k2_ai")
        # Module 2 Day 1 (global Day 3) linked to end of prerequisite Module 1 ("py_if")
        self.assertEqual(days[2]["prerequisites"], ["py_if"])
        # Unit contracts updated with global Day numbers (Day 3 -> Day 4)
        self.assertIn("Day 3", days[3]["already_covered_in_unit"][0])
        rep = audit_curriculum(merged)
        self.assertEqual(rep["summary"]["errors"], 0)

        from roadmap_discovery import render_academy_master_index
        master_md = render_academy_master_index({
            "academy_title": "Học Viện Python Tổng Hợp",
            "archetype": "software_it",
            "cross_course_duplicate_errors": 0,
            "unified_course": {
                "course_id": "python_complete_4d",
                "total_days": 4,
                "chapters": 2,
                "health_score": 100,
                "audit_errors": 0,
                "audit_warnings": 0,
                "v6_json": "python_complete_4d.v6.json",
                "markdown_md": "python_complete_4d.md",
            },
            "courses": [
                {"course_id": "k1_core", "title": "Khóa 1", "total_days": 2, "health_score": 100, "audit_errors": 0, "audit_warnings": 0, "v6_json": "k1_core.v6.json"},
                {"course_id": "k2_ai", "title": "Khóa 2", "total_days": 2, "health_score": 100, "audit_errors": 0, "audit_warnings": 0, "v6_json": "k2_ai.v6.json"},
            ],
        })
        self.assertIn("python_complete_4d.v6.json", master_md)
        self.assertIn("Day 3–4", master_md)

    def test_mojibake_detector_distinguishes_real_corruption_from_utf8_teaching_examples(self):
        # 1. Real corrupted text -> MUST flag W_TRUNCATED_OR_BAD_ENC
        corrupted = (
            "BÃ i há»c vá» láº­p trÃ¬nh Python cÆ¡ báº£n ÃƒÂ¡ Ã¢â‚¬ " * 8
            + "\nVí dụ Input: 1 -> Output: 2\n[HOÀN_TẤT_BÀI]"
        )
        w_bad = audit_lesson_content(3, {"markdown": corrupted, "visual_assets": [{"path": "a.svg"}]})
        self.assertIn("W_TRUNCATED_OR_BAD_ENC", {w["code"] for w in w_bad})

        # 2. Clean Vietnamese lesson about UTF-8 that shows intentional mojibake examples -> MUST NOT false-flag!
        utf8_lesson = (
            "## [SECTION:SUMMARY] Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt\n"
            + (
                "Trong hệ điều hành hiện đại, chuỗi tiếng Việt chuẩn UTF-8 biểu diễn đầy đủ các dấu thanh và nguyên âm "
                "đặc trưng mà không bị biến dạng. " * 12
            )
            + "\nKhi giải mã nhầm UTF-8 sang Latin-1, chữ `Tiếng Việt` bị hiển thị lỗi thành `Tiáº¿ng Viá»‡t` hoặc "
            "trong bảng đối chiếu lỗi xuất hiện chuỗi Ã¡, Ã©.\n"
            + "```python\ns = 'Xin chào Việt Nam'.encode('utf-8')\nprint(len(s))\n```\n[HOÀN_TẤT_BÀI]"
        )
        w_clean = audit_lesson_content(3, {"markdown": utf8_lesson, "visual_assets": [{"path": "a.svg"}]})
        self.assertNotIn("W_TRUNCATED_OR_BAD_ENC", {w["code"] for w in w_clean}, f"False mojibake warning: {w_clean}")

    def test_long_python_tutorial_with_policy_exception_docstring_is_not_flagged_as_refusal(self):
        """Reproduces Day 30 false positive where a 24k-char lesson had `SecurityPolicyError` docstring."""
        day30_md = (
            "## [SECTION:SUMMARY] Xử Lý Ngoại Lệ & ExceptionGroup\n"
            + ("Giải thích chuyên sâu kiến trúc xử lý ngoại lệ trong Python 3.14. " * 60)
            + "\n```python\nclass SecurityPolicyError(Exception):\n"
            + '    """Lỗi vi phạm chính sách an toàn bảo mật."""\n'
            + "    pass\n```\n[HOÀN_TẤT_BÀI]"
        )
        w30 = audit_lesson_content(30, {"markdown": day30_md, "visual_assets": [{"path": "a.svg"}]})
        self.assertNotIn("W_POLICY_REFUSAL", {w["code"] for w in w30}, f"Unexpected refusal warning: {w30}")

    def test_v213_software_it_no_false_safety_or_vat_code_warn_and_catches_stale_copy(self):
        """v2.1.3: Software recursion 'an toàn tuyệt đối' & VAT print snippet must NOT false-flag, while stale duplicate lessons MUST flag W_TOPIC_MISMATCH."""
        from domain_profiles import get_archetype_spec
        sw_arch = get_archetype_spec("software_it")

        # 1. Day 44 Backtracking recursion depth "an toàn tuyệt đối" + Day 14 Decimal VAT print code -> 0 warnings!
        day44_md = (
            "## [SECTION:SUMMARY] Đệ Quy & Backtracking\n"
            + ("Phân tích Call Stack trong Python 3.14 với Input: N=8 -> Output: 92 lời giải. " * 15)
            + "\nVới Sudoku ($D \\le 81$) hay N-Queens ($D \\le 20$), độ sâu rất nhỏ nên an toàn tuyệt đối.\n"
            + "```python\nprint(f'Tiền thuế GTGT (8%): {vat} VNĐ')\n```\n[HOÀN_TẤT_BÀI]"
        )
        w44 = audit_lesson_content(
            44,
            {"markdown": day44_md, "visual_assets": [{"path": "a.svg"}]},
            day_meta={"title": "Đệ Quy & Backtracking"},
            archetype=sw_arch,
        )
        self.assertEqual(w44, [], f"Expected 0 false warnings on software_it lesson, got: {w44}")

        # 2. Physical/chemical hazard claiming "an toàn tuyệt đối" MUST still flag W_SAFETY_RISK!
        chem_md = (
            "## [SECTION:SUMMARY] Pha loãng axit sunfuric\n"
            + ("Hướng dẫn thí nghiệm hóa chất Input: H2SO4 -> Output: dung dịch loãng. " * 12)
            + "\nQuy trình đun axit sunfuric này an toàn tuyệt đối tại nhà.\n[HOÀN_TẤT_BÀI]"
        )
        w_chem = audit_lesson_content(5, {"markdown": chem_md, "visual_assets": [{"path": "a.svg"}]}, archetype=sw_arch)
        self.assertIn("W_SAFETY_RISK", {w["code"] for w in w_chem})

        # 3. Stale-DOM duplicate copy (Day 45 saving Day 44's markdown) MUST flag W_TOPIC_MISMATCH!
        w_dup = audit_lesson_content(
            45,
            {"markdown": day44_md, "visual_assets": [{"path": "a.svg"}]},
            day_meta={"title": "Tìm Kiếm Nhị Phân Trên Mảng"},
            archetype=sw_arch,
            prev_lesson_markdown=day44_md,
        )
        self.assertIn("W_TOPIC_MISMATCH", {w["code"] for w in w_dup})


class TestRoadmapPacingAndAntiCrammingV223(unittest.TestCase):
    def test_implementation_and_case_study_normalize_to_hands_on_lesson_types(self):
        from curriculum_schema import estimate_topic_day_floor, normalize_lesson_type

        self.assertEqual(normalize_lesson_type("implementation", title="Thiết kế bộ định tuyến"), "lab_practice")
        self.assertEqual(normalize_lesson_type("hands_on", title="Xây dựng module"), "lab_practice")
        self.assertEqual(normalize_lesson_type("case_study", title="Phân tích đơn hàng"), "worked_example")
        self.assertEqual(normalize_lesson_type("troubleshooting", title="Rò rỉ bộ nhớ"), "pitfalls_debug")

        floor = estimate_topic_day_floor(
            ["React 19, Next.js, Vue 3.5, Svelte 5, Angular, SolidJS, Astro"],
            minutes_per_day=60,
            depth="academy",
        )
        self.assertGreaterEqual(floor, 25)

    def test_pass0_and_pass1a5_enforce_ecosystem_floor_and_smooth_difficulty(self):
        import json
        from roadmap_discovery import (
            parse_and_normalize_unit_blueprint,
            parse_pass0_academy,
            parse_pass0_discovery,
        )

        raw_disc = json.dumps({
            "normalized_title": "JavaScript Toàn Diện",
            "archetype": "software_it",
            "branches": [
                {
                    "id": "fe_frameworks",
                    "name": "Frontend Frameworks",
                    "category": "applied",
                    "recommended_days": 8,  # under-allocated!
                    "key_topics": ["React 19", "Next.js", "Vue 3.5", "Nuxt", "Svelte 5", "Angular", "Astro", "Qwik"],
                }
            ],
        }, ensure_ascii=False)
        disc = parse_pass0_discovery(raw_disc, depth="master", minutes_per_day=60, enforce_topic_floor=True)
        self.assertGreaterEqual(disc["branches"][0]["recommended_days"], 24)

        raw_acad = json.dumps({
            "academy_title": "Học Viện JS",
            "archetype": "software_it",
            "courses": [
                {
                    "course_id": "j3_fe",
                    "title": "Khóa 3: Frontend",
                    "category": "specialized",
                    "chapters": [
                        {
                            "id": "ch_multi",
                            "name": "Đa Framework",
                            "days": 6,
                            "key_topics": ["Vue 3.5", "Pinia", "Nuxt", "Svelte 5", "SvelteKit", "Angular"],
                        }
                    ],
                }
            ],
        }, ensure_ascii=False)
        acad = parse_pass0_academy(raw_acad, minutes_per_day=60, enforce_topic_floor=True)
        self.assertGreaterEqual(acad["courses"][0]["recommended_days"], 20)

        bp_raw = json.dumps([
            {
                "unit_id": "u_dom",
                "unit_title": "DOM Cơ Bản",
                "day_slots": [
                    {"day": 1, "title": "Cây DOM", "lesson_type": "concept", "difficulty_level": 1, "in_scope": "Node & Element", "concrete_project": "dom_tree.js"},
                    {"day": 2, "title": "Sự kiện click", "lesson_type": "implementation", "difficulty_level": 4, "in_scope": "addEventListener", "concrete_project": "counter.js"},
                    {"day": 3, "title": "Gỡ bẫy nổi bọt", "lesson_type": "troubleshooting", "difficulty_level": 3, "in_scope": "stopPropagation", "concrete_project": "modal_fix.js"},
                ],
            }
        ], ensure_ascii=False)
        slots = parse_and_normalize_unit_blueprint(bp_raw, {"id": "ch1", "name": "DOM", "days": 3, "category": "core"}, start_day=1)
        self.assertEqual([s["lesson_type"] for s in slots], ["concept", "lab_practice", "pitfalls_debug"])
        # Difficulty jump 1 -> 4 smoothed to 1 -> 2 -> 3
        self.assertEqual([s["difficulty_level"] for s in slots], [1, 2, 3])

    def test_auditor_flags_cramming_and_thin_beginner_ramp_in_strict_pacing(self):
        days = []
        for idx in range(1, 125):
            days.append({
                "day": idx,
                "topic_id": f"t_{idx}",
                "title": (
                    "Nhồi `React` `Vue` `Svelte` `Angular` `Solid` `Qwik` trong 1 buổi"
                    if idx == 5
                    else f"Chủ đề chuyên sâu bậc cao số {idx} về hệ phân tán cụm máy chủ {idx}"
                ),
                "lesson_type": "capstone" if idx == 124 else ("review" if idx % 20 == 0 else "concept"),
                "difficulty_level": 4,
                "estimated_minutes": 60,
                "in_scope": f"Phạm vi riêng ngày {idx}",
                "concrete_example": f"module_{idx}.ts",
                "deliverable": f"module_{idx}.ts",
                "definition_of_done": [f"Pass test {idx}"],
                "visual_spec": {"needed": True, "type": "diagram_mermaid", "description": f"Sơ đồ {idx}"},
                "prerequisites": [f"t_{idx-1}"] if idx > 1 else [],
            })
        cur = normalize_curriculum({
            "course": {"title": "Khóa Từ Số 0 Bị Nén", "domain": "JavaScript", "minutes_per_day": 60},
            "chapters": [
                {"chapter_id": "c1", "title": "Chương 1: Cốt lõi", "units": [{"unit_id": "u1", "title": "U1", "days": days[:60]}]},
                {"chapter_id": "c2", "title": "Chương 2: Nâng cao", "units": [{"unit_id": "u2", "title": "U2", "days": days[60:]}]},
            ],
        })
        rep = audit_curriculum(cur, strict_pacing=True)
        codes = {w["code"] for w in rep["warnings"]}
        self.assertIn("W_PACING_IMBALANCE", codes)
        self.assertIn("W_DIFFICULTY_SPIKE", codes)

    def test_javascript_academy_v6_784d_strict_pacing_zero_warnings(self):
        from pathlib import Path
        from curriculum_schema import flatten_days, load_curriculum

        js_v6 = Path(__file__).resolve().parent / "javascript_academy_v6" / "output" / "javascript_complete_784d.v6.json"
        js_md = Path(__file__).resolve().parent / "javascript_academy_v6" / "output" / "javascript_complete_784d.md"
        dldata_cur = Path(__file__).resolve().parent / "javascript_academy_v6" / "Dldata" / "data" / "curriculum.json"
        self.assertTrue(js_v6.is_file() and js_md.is_file() and dldata_cur.is_file())

        cur = load_curriculum(js_v6)
        md_cur = load_curriculum(js_md)
        dl_cur = load_curriculum(dldata_cur)
        self.assertEqual(len(flatten_days(cur)), 784)
        self.assertEqual(len(flatten_days(md_cur)), 784)
        self.assertEqual(len(flatten_days(dl_cur)), 784)

        rep = audit_curriculum(cur, strict_pacing=True)
        self.assertEqual(rep["summary"]["errors"], 0)
        self.assertEqual(rep["summary"]["warnings"], 0)
        self.assertEqual(rep["summary"]["health_score"], 100)
        self.assertGreaterEqual(rep["summary"]["pacing"]["beginner_l1_l2_pct"], 18.0)
        self.assertGreaterEqual(rep["summary"]["pacing"]["hands_on_pct"], 50.0)


class TestLibraryV6AndPython755Upgrade(unittest.TestCase):
    """Gate 2 regression tests for Python 755d upgrade and the 15-Academy V6 Central Library."""

    def test_python_academy_v6_755d_strict_pacing_and_dldata_identity(self):
        import json
        from pathlib import Path
        from curriculum_schema import flatten_days, load_curriculum

        root = Path(__file__).resolve().parent / "python_academy_v6"
        py_v6 = root / "output" / "python_complete_755d.v6.json"
        py_md = root / "output" / "python_complete_755d.md"
        dl_cur_path = root / "Dldata" / "data" / "curriculum.json"
        self.assertTrue(py_v6.is_file() and py_md.is_file() and dl_cur_path.is_file())

        cur = load_curriculum(py_v6)
        md_cur = load_curriculum(py_md)
        dl_cur = load_curriculum(dl_cur_path)

        v6_days = flatten_days(cur)
        md_days = flatten_days(md_cur)
        dl_days = flatten_days(dl_cur)
        self.assertEqual(len(v6_days), 755)
        self.assertEqual(len(md_days), 755)
        self.assertEqual(len(dl_days), 755)

        rep = audit_curriculum(cur, strict_pacing=True)
        self.assertEqual(rep["summary"]["errors"], 0)
        self.assertEqual(rep["summary"]["warnings"], 0)
        self.assertEqual(rep["summary"]["health_score"], 100)
        self.assertGreaterEqual(rep["summary"]["pacing"]["beginner_l1_l2_pct"], 18.0)
        self.assertGreaterEqual(rep["summary"]["pacing"]["hands_on_pct"], 50.0)

        for a, b in zip(v6_days, dl_days):
            self.assertEqual(a["day"], b["day"])
            self.assertEqual(a["topic_id"], b["topic_id"])

        days_dir = root / "Dldata" / "data" / "days"
        for sample_day in (1, 679, 680, 755):
            fp = days_dir / f"day_{sample_day:04d}.json"
            if fp.is_file():
                payload = json.loads(fp.read_text(encoding="utf-8"))
                self.assertEqual(payload["topic_id"], v6_days[sample_day - 1]["topic_id"])

    def test_thuvien_giaotrinh_v6_all_18_academies_strict_pacing_and_ready_shelf(self):
        import json
        from pathlib import Path
        import auto_ai_worker as aaw
        from curriculum_dedup import scan_against_v6_library
        from curriculum_schema import flatten_days, load_curriculum
        from thuvien_giaotrinh_v6.v6_library_builder import verify_markdown_integrity

        askcpl_root = Path(__file__).resolve().parent
        base = askcpl_root / "thuvien_giaotrinh_v6"
        manifest_path = base / "library_manifest.json"
        index_path = base / "LIBRARY_INDEX.md"
        ready_dir = base / "ready_to_load"
        self.assertTrue(manifest_path.is_file() and index_path.is_file() and ready_dir.is_dir())

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertTrue(manifest["strict_pacing_verified"])
        self.assertEqual(manifest["total_academies"], 18)
        self.assertEqual(manifest["total_courses"], 145)
        self.assertNotIn("\ufffd", index_path.read_text(encoding="utf-8"))

        baseline_items = [a for a in manifest["academies"] if int(a["shelf_order"]) <= 14]
        self.assertEqual(len(baseline_items), 14)
        self.assertEqual(sum(int(a["total_courses"]) for a in baseline_items), 89)
        self.assertEqual(sum(int(a["total_days"]) for a in baseline_items), 6222)

        shelf15 = next((a for a in manifest["academies"] if a["shelf_order"] == "15"), None)
        self.assertIsNotNone(shelf15)
        self.assertEqual(shelf15["total_courses"], 14)
        self.assertGreaterEqual(shelf15["total_days"], 600)
        self.assertLessEqual(shelf15["total_days"], 750)
        self.assertEqual(shelf15["archetype"], "research_humanities_lang")

        shelf16 = next((a for a in manifest["academies"] if a["shelf_order"] == "16"), None)
        self.assertIsNotNone(shelf16)
        self.assertEqual(shelf16["total_courses"], 14)
        self.assertGreaterEqual(shelf16["total_days"], 600)
        self.assertLessEqual(shelf16["total_days"], 720)
        self.assertEqual(shelf16["archetype"], "business_management")

        shelf17 = next((a for a in manifest["academies"] if a["shelf_order"] == "17"), None)
        self.assertIsNotNone(shelf17)
        self.assertEqual(shelf17["total_courses"], 12)
        self.assertGreaterEqual(shelf17["total_days"], 520)
        self.assertLessEqual(shelf17["total_days"], 620)
        self.assertEqual(shelf17["archetype"], "accounting_finance")

        shelf18 = next((a for a in manifest["academies"] if a["shelf_order"] == "18"), None)
        self.assertIsNotNone(shelf18)
        self.assertEqual(shelf18["total_courses"], 16)
        self.assertGreaterEqual(shelf18["total_days"], 620)
        self.assertLessEqual(shelf18["total_days"], 720)
        self.assertEqual(shelf18["archetype"], "health_legal_advisory")
        self.assertEqual(
            manifest["total_days"],
            6222 + shelf15["total_days"] + shelf16["total_days"] + shelf17["total_days"] + shelf18["total_days"],
        )

        summed_days = 0
        for item in manifest["academies"]:
            self.assertTrue(item["strict_pass"], item["unified_course_id"])
            self.assertEqual(item["errors"], 0)
            self.assertEqual(item["warnings"], 0)
            self.assertEqual(item["cross_course_duplicate_errors"], 0)
            self.assertEqual(item["mojibake"], 0)

            v6_fp = ready_dir / item["ready_v6_json"]
            md_fp = ready_dir / item["ready_markdown_md"]
            toc_fp = ready_dir / item["ready_toc_md"]
            aud_fp = ready_dir / item["ready_audit_md"]
            self.assertTrue(v6_fp.is_file() and md_fp.is_file() and toc_fp.is_file() and aud_fp.is_file())

            md_chk = verify_markdown_integrity(md_fp, item["total_days"])
            self.assertTrue(md_chk["ok"], item["unified_course_id"])
            self.assertEqual(md_chk["mojibake"], 0, item["unified_course_id"])

            cur = load_curriculum(v6_fp)
            days_count = len(flatten_days(cur))
            self.assertEqual(days_count, item["total_days"])
            summed_days += days_count

            rep = audit_curriculum(
                cur,
                domain_profile={
                    "domain": cur.get("course", {}).get("domain") or item["academy_title"],
                    "archetype": item["archetype"],
                },
                minutes_per_day_budget=60,
                strict_pacing=True,
            )
            self.assertEqual(rep["summary"]["errors"], 0, item["unified_course_id"])
            self.assertEqual(rep["summary"]["warnings"], 0, item["unified_course_id"])
            self.assertEqual(rep["summary"]["health_score"], 100, item["unified_course_id"])

        self.assertEqual(
            summed_days,
            6222 + shelf15["total_days"] + shelf16["total_days"] + shelf17["total_days"] + shelf18["total_days"],
        )

        # Verify Academy #15 cross-library DedupIndex has 0 errors and 0 warnings vs shelves 01..14, 16
        a15_cur = load_curriculum(ready_dir / shelf15["ready_v6_json"])
        self.assertEqual(a15_cur["course"].get("pedagogy_mode"), "literary_anthology")
        a15_days = flatten_days(a15_cur)
        cross_hits = scan_against_v6_library(
            a15_days,
            manifest_path,
            exclude_course_ids={shelf15["unified_course_id"], "a12_world_storytelling_v6"},
        )
        self.assertEqual([h for h in cross_hits if h["severity"] == "error"], [])
        self.assertEqual([h for h in cross_hits if h["severity"] == "warn"], [])

        # Verify Academy #16 cross-library DedupIndex has 0 errors and 0 warnings vs shelves 01..15
        a16_cur = load_curriculum(ready_dir / shelf16["ready_v6_json"])
        self.assertEqual(a16_cur["course"].get("pedagogy_mode"), "business_finance")
        a16_days = flatten_days(a16_cur)
        cross_hits_16 = scan_against_v6_library(
            a16_days,
            manifest_path,
            exclude_course_ids={shelf16["unified_course_id"], "a13_business_trends_wealth_v6"},
        )
        self.assertEqual([h for h in cross_hits_16 if h["severity"] == "error"], [])
        self.assertEqual([h for h in cross_hits_16 if h["severity"] == "warn"], [])

        # Verify Academy #17 cross-library DedupIndex has 0 errors and 0 warnings vs shelves 01..16
        a17_cur = load_curriculum(ready_dir / shelf17["ready_v6_json"])
        self.assertEqual(a17_cur["course"].get("pedagogy_mode"), "business_finance")
        a17_days = flatten_days(a17_cur)
        cross_hits_17 = scan_against_v6_library(
            a17_days,
            manifest_path,
            exclude_course_ids={shelf17["unified_course_id"], "a14_accounting_tax_audit_v6"},
        )
        self.assertEqual([h for h in cross_hits_17 if h["severity"] == "error"], [])
        self.assertEqual([h for h in cross_hits_17 if h["severity"] == "warn"], [])

        # Verify Academy #18 cross-library DedupIndex has 0 errors and 0 warnings vs shelves 01..17
        a18_cur = load_curriculum(ready_dir / shelf18["ready_v6_json"])
        self.assertEqual(a18_cur["course"].get("pedagogy_mode"), "clinical_medicine")
        a18_days = flatten_days(a18_cur)
        cross_hits_18 = scan_against_v6_library(
            a18_days,
            manifest_path,
            exclude_course_ids={shelf18["unified_course_id"], "a15_general_medicine_md_v6"},
        )
        self.assertEqual([h for h in cross_hits_18 if h["severity"] == "error"], [])
        self.assertEqual([h for h in cross_hits_18 if h["severity"] == "warn"], [])

        # Verify Academy #15 dldata (v1 backup preserved) and dldata_book (Book Mode V2) exist cleanly
        a12_root = askcpl_root / "thuvien_giaotrinh_v6" / "academies" / "a12_world_storytelling_v6"
        dldata_dir = a12_root / "dldata"
        dldata_book = a12_root / "dldata_book"
        self.assertTrue((dldata_dir / "data" / "curriculum.json").is_file())
        self.assertTrue((dldata_dir / "index.html").is_file())
        self.assertTrue((dldata_book / "data" / "curriculum.json").is_file())
        self.assertTrue((dldata_book / "index.html").is_file())

        # Verify Academy #16, #17 & #18 dldata initialized cleanly and registered in batch queue
        a13_root = askcpl_root / "thuvien_giaotrinh_v6" / "academies" / "a13_business_trends_wealth_v6"
        self.assertTrue((a13_root / "dldata" / "data" / "curriculum.json").is_file())
        self.assertTrue((a13_root / "dldata" / "index.html").is_file())
        a14_root = askcpl_root / "thuvien_giaotrinh_v6" / "academies" / "a14_accounting_tax_audit_v6"
        self.assertTrue((a14_root / "dldata" / "data" / "curriculum.json").is_file())
        self.assertTrue((a14_root / "dldata" / "index.html").is_file())
        a15_root = askcpl_root / "thuvien_giaotrinh_v6" / "academies" / "a15_general_medicine_md_v6"
        self.assertTrue((a15_root / "dldata" / "data" / "curriculum.json").is_file())
        self.assertTrue((a15_root / "dldata" / "index.html").is_file())

        queue = aaw.discover_v6_courses_queue(str(askcpl_root))
        self.assertEqual(queue["total_academies"], 18)
        entry_a15 = next(
            (c for c in queue["all_courses"] if c["course_id"] == shelf15["unified_course_id"]),
            None,
        )
        self.assertIsNotNone(entry_a15)
        self.assertTrue(entry_a15["out_dir"].endswith("/a12_world_storytelling_v6/dldata"))
        self.assertEqual(entry_a15["total_days"], shelf15["total_days"])
        entry_a16 = next(
            (c for c in queue["all_courses"] if c["course_id"] == shelf16["unified_course_id"]),
            None,
        )
        self.assertIsNotNone(entry_a16)
        self.assertTrue(entry_a16["out_dir"].endswith("/a13_business_trends_wealth_v6/dldata"))
        self.assertEqual(entry_a16["total_days"], shelf16["total_days"])
        entry_a17 = next(
            (c for c in queue["all_courses"] if c["course_id"] == shelf17["unified_course_id"]),
            None,
        )
        self.assertIsNotNone(entry_a17)
        self.assertTrue(entry_a17["out_dir"].endswith("/a14_accounting_tax_audit_v6/dldata"))
        self.assertEqual(entry_a17["total_days"], shelf17["total_days"])
        entry_a18 = next(
            (c for c in queue["all_courses"] if c["course_id"] == shelf18["unified_course_id"]),
            None,
        )
        self.assertIsNotNone(entry_a18)
        self.assertTrue(entry_a18["out_dir"].endswith("/a15_general_medicine_md_v6/dldata"))
        self.assertEqual(entry_a18["total_days"], shelf18["total_days"])

    def test_academy_15_world_storytelling_post_gen_dry_run_simulation(self):
        import tempfile
        from pathlib import Path
        import auto_ai_worker as aaw
        from curriculum_schema import flatten_days, load_curriculum
        from domain_profiles import get_archetype_spec
        from lesson_schema import load_canonical_day, load_session_meta
        from prompt_adapter import END_MARKER

        askcpl_root = Path(__file__).resolve().parent
        ready_dir = askcpl_root / "thuvien_giaotrinh_v6" / "ready_to_load"
        v6_matches = sorted(ready_dir.glob("15_world_storytelling_complete_*.v6.json"))
        self.assertTrue(v6_matches, "Missing 15_world_storytelling_complete_*.v6.json in ready_to_load")
        v6_path = v6_matches[0]

        cur = load_curriculum(v6_path)
        days_by_num = {d["day"]: d for d in flatten_days(cur)}
        hum_arch = get_archetype_spec("research_humanities_lang")

        # Locate representative sensitive days: Nhị đào sát tam sĩ, Khuất Nguyên, Socrates & chén độc cần, Grimm
        def _find_day(substr: str) -> int:
            for dn, d in days_by_num.items():
                if substr.casefold() in f"{d['title']} {d.get('in_scope', '')}".casefold():
                    return dn
            self.fail(f"Missing anchor story in Academy #15: {substr}")

        target_days = [
            _find_day("Nhị đào sát tam sĩ"),
            _find_day("Khuất Nguyên"),
            _find_day("chén độc cần"),
            _find_day("Cô Bé Quàng Khăn Đỏ"),
            _find_day("Mầm Đá"),
        ]

        def _build_literary_lesson(d: dict) -> str:
            long_prose = (
                "Đêm ấy, dưới ánh đèn dầu chập chờn bên bờ sông xưa, câu chuyện mở ra chậm rãi với từng nhịp thở "
                "của lịch sử, những lời đối thoại sắc sảo và nỗi băn khoăn muôn thuở của kiếp người trước danh dự, "
                "lẽ phải và lòng bao dung. "
            ) * 18
            return (
                f"## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa\n"
                f"Classical painting historical scene\nCultural literary manuscript\nAncient philosophical scroll\n\n"
                f"## [SECTION:STORY] Câu Chuyện Trọn Vẹn\n"
                f"{d['in_scope']}. {long_prose}\n"
                f"Nhân vật cất tiếng đáp nhẹ mà vang vọng: 'Tôi không thể phản bội chân lý', dẫu biết trước sóng gió.\n\n"
                f"## [SECTION:REFLECTION] Lời Bình Bên Bàn Trà\n"
                f"Ngồi nhấp chén trà ấm nhìn lại câu chuyện cũ, ta thấy rõ giá trị nhân văn vượt thời đại nằm ở sự tỉnh táo "
                f"trước những định kiến cổ hủ (luôn đặt bi kịch lịch sử trong khung văn hóa để chiêm nghiệm, không cổ súy tự hại).\n\n"
                f"## [SECTION:WISDOM] Câu Chữ Bất Hủ & Nhịp Cầu Đông – Tây\n"
                f"> \"Lời ngay dù nghịch nhĩ vẫn sáng hơn ngàn lời tâng bốc.\" — Soi chiếu với điển tích phương Tây đồng vọng tinh thần khí tiết.\n\n"
                f"## [SECTION:CONVERSATION] Gieo Ý Khi Trò Chuyện\n"
                f"- Khi bàn chuyện giữ nguyên tắc mà vẫn hòa khí, có thể mỉm cười nhắc nhẹ câu chuyện này như một ẩn dụ thanh lịch.\n"
                f"{END_MARKER}"
            )

        for dn in target_days:
            d = days_by_num[dn]
            w_direct = audit_lesson_content(
                dn,
                {"markdown": _build_literary_lesson(d), "visual_assets": [], "pedagogy_mode": "literary_anthology"},
                day_meta=d,
                archetype=hum_arch,
            )
            self.assertEqual(w_direct, [], f"Unexpected audit warnings on sensitive Day {dn}: {w_direct}")

        class _SimTransport:
            def __init__(self):
                self.prompts: dict[int, str] = {}

            def generate(self, prompt, **kwargs):
                dn = int(kwargs.get("day") or 0)
                self.prompts[dn] = prompt
                return {
                    "ok": True,
                    "text": _build_literary_lesson(days_by_num[dn]),
                    "html": "",
                    "images": [],
                    "backend": "web_addon",
                    "provider": "sim_mock",
                }

        real_days_dir = askcpl_root / "thuvien_giaotrinh_v6" / "academies" / "a12_world_storytelling_v6" / "dldata" / "data" / "days"
        real_before = {p.name: p.stat().st_mtime for p in real_days_dir.glob("day_*.json")} if real_days_dir.is_dir() else {}

        with tempfile.TemporaryDirectory() as tmp:
            sim_out = Path(tmp) / "sim_dldata_book"
            tr = _SimTransport()
            for dn in target_days:
                res = aaw.run_unified_course_builder(
                    str(v6_path),
                    str(sim_out),
                    lambda _m: None,
                    start_day=dn,
                    end_day=dn,
                    enable_visuals=False,
                    keep_awake=False,
                    transport_override=tr,
                )
                self.assertTrue(res["ok"])
                self.assertEqual(res["processed"], 1)
                self.assertEqual(res["errors"], 0)
                self.assertIn("KHUNG HỌC THUẬT VĂN HÓA – LỊCH SỬ – VĂN HỌC DÂN GIAN", tr.prompts[dn])
                self.assertIn("[SECTION:STORY]", tr.prompts[dn])
                self.assertNotIn("[SECTION:DIAGRAM]", tr.prompts[dn])
                saved = load_canonical_day(sim_out, dn)
                self.assertIsNotNone(saved)
                self.assertEqual(saved["provenance"]["status"], "complete")
                self.assertEqual(saved["warnings"], [])

            # Resume check (force=False) must skip already-saved days without calling transport
            class _MustNotRegenerate:
                def generate(self, *args, **kwargs):
                    raise AssertionError("Resume should skip completed sensitive days!")

            for dn in target_days:
                res2 = aaw.run_unified_course_builder(
                    str(v6_path),
                    str(sim_out),
                    lambda _m: None,
                    start_day=dn,
                    end_day=dn,
                    force=False,
                    enable_visuals=False,
                    keep_awake=False,
                    transport_override=_MustNotRegenerate(),
                )
                self.assertEqual(res2["skipped"], 1)
                self.assertEqual(res2["processed"], 0)
                self.assertEqual(load_session_meta(sim_out)["days"][str(dn)]["status"], "complete")

        # Confirm real Academy #15 dldata/ was NOT touched by simulation
        real_after = {p.name: p.stat().st_mtime for p in real_days_dir.glob("day_*.json")} if real_days_dir.is_dir() else {}
        self.assertEqual(real_before, real_after)

    def test_academy_16_business_trends_prompt_and_post_gen_audit(self):
        from pathlib import Path
        from curriculum_schema import flatten_days, load_curriculum
        from domain_profiles import get_archetype_spec
        from prompt_adapter import build_lesson_prompt

        v6_matches = sorted(
            (Path(__file__).resolve().parent / "thuvien_giaotrinh_v6" / "ready_to_load").glob(
                "16_business_trends_wealth_complete_*d.v6.json"
            )
        )
        self.assertTrue(v6_matches)
        cur = load_curriculum(v6_matches[-1])
        self.assertEqual(cur["course"].get("pedagogy_mode"), "business_finance")
        days = flatten_days(cur)
        self.assertGreaterEqual(len(days), 600)

        sample = days[0]
        prompt = build_lesson_prompt(sample, course_profile=cur["course"], backend="gemini_api")
        self.assertIn("BẮT BUỘC CÓ BẢNG TÍNH LỜI", prompt)
        self.assertIn("Case Study thành công vs 1 Case Study thua lỗ", prompt)

        biz_arch = get_archetype_spec("business_management")
        sample_md = (
            "## [SECTION:SUMMARY]\n- Hiểu Unit Economics và P&L thật (khung đào tạo phân tích, VN 2025–2026).\n\n"
            "## [SECTION:CORE_THEORY]\n"
            + ("Doanh thu thuần - Giá vốn - Chi phí vận hành = Lợi nhuận ròng; bảng P&L, CCC = DIO + DSO - DPO. " * 10)
            + "\n\n## [SECTION:CONCRETE_EXAMPLES]\n"
            "| Hạng mục | Số tiền (VNĐ) |\n|---|---|\n| Doanh thu | 100.000.000 |\n| Lãi ròng | 18.000.000 |\n"
            "Case Study thành công vs thất bại cho thấy tầm quan trọng của kiểm soát định phí mặt bằng.\n\n"
            "## [SECTION:HANDS_ON]\n1. Lập bảng P&L 1 tháng cho mô hình bán lẻ vốn nhỏ.\n\n"
            "## [SECTION:COMMON_PITFALLS]\n- Nhầm lãi kế toán với tiền mặt và bỏ qua dự phòng.\n\n"
            "## [SECTION:GLOSSARY]\n- **P&L**: Báo cáo kết quả kinh doanh.\n\n"
            "## [SECTION:SELF_CHECK]\n- Câu hỏi tự kiểm tra kèm giải thích chuẩn.\n\n[HOÀN_TẤT_BÀI]\n"
        )
        w = audit_lesson_content(
            sample["day"],
            {"markdown": sample_md, "visual_assets": [{"path": "x.svg"}], "mermaid_blocks": ["flowchart TD\nA-->B"]},
            day_meta=sample,
            archetype=biz_arch,
        )
        self.assertEqual(w, [], f"Unexpected audit warnings on business_finance lesson: {w}")

    def test_academy_17_accounting_tax_prompt_and_post_gen_audit(self):
        from pathlib import Path
        from curriculum_schema import flatten_days, load_curriculum
        from domain_profiles import get_archetype_spec
        from prompt_adapter import build_lesson_prompt

        v6_matches = sorted(
            (Path(__file__).resolve().parent / "thuvien_giaotrinh_v6" / "ready_to_load").glob(
                "17_accounting_tax_audit_complete_*d.v6.json"
            )
        )
        self.assertTrue(v6_matches)
        cur = load_curriculum(v6_matches[-1])
        self.assertEqual(cur["course"].get("pedagogy_mode"), "business_finance")
        days = flatten_days(cur)
        self.assertEqual(len(days), 526)

        sample = days[0]
        prompt = build_lesson_prompt(sample, course_profile=cur["course"], backend="gemini_api")
        self.assertIn("BẮT BUỘC CÓ BẢNG TÍNH LỜI", prompt)
        self.assertIn("Case Study thành công vs 1 Case Study thua lỗ", prompt)

        acc_arch = get_archetype_spec("accounting_finance")
        sample_md = (
            "## [SECTION:SUMMARY]\n- Định khoản Nợ/Có theo Thông tư 99/2025/TT-BTC và đối chiếu thuế GTGT 48/2024.\n\n"
            "## [SECTION:CORE_THEORY]\n"
            + ("Phương trình Tài sản = Nợ phải trả + Vốn chủ sở hữu; TK 112 Tiền gửi không kỳ hạn và TK 332 Phải trả cổ tức. " * 10)
            + "\n\n## [SECTION:CONCRETE_EXAMPLES]\n"
            "| Nghiệp vụ | Nợ TK | Có TK | Số tiền (VNĐ) |\n|---|---|---|---|\n| Bán hàng thu chuyển khoản | 112 | 511/3331 | 110.000.000 |\n"
            "Case Study hạch toán đúng chứng từ không dùng tiền mặt vs Case Study bị xuất toán thuế GTGT.\n\n"
            "## [SECTION:HANDS_ON]\n1. Ghi sổ Nhật ký chung cho 5 nghiệp vụ bán hàng và thanh toán qua ngân hàng.\n\n"
            "## [SECTION:COMMON_PITFALLS]\n- Nhầm hóa đơn trên 20 triệu cũ với quy định thanh toán không dùng tiền mặt mới.\n\n"
            "## [SECTION:GLOSSARY]\n- **TT 99/2025/TT-BTC**: Chế độ kế toán doanh nghiệp thay thế TT 200/2014 từ 01/01/2026.\n\n"
            "## [SECTION:SELF_CHECK]\n- Câu hỏi tự kiểm tra kèm giải thích chuẩn.\n\n[HOÀN_TẤT_BÀI]\n"
        )
        w = audit_lesson_content(
            sample["day"],
            {"markdown": sample_md, "visual_assets": [{"path": "x.svg"}], "mermaid_blocks": ["flowchart TD\nA-->B"]},
            day_meta=sample,
            archetype=acc_arch,
        )
        self.assertEqual(w, [], f"Unexpected audit warnings on accounting_finance lesson: {w}")

    def test_academy_18_general_medicine_prompt_and_post_gen_audit(self):
        from pathlib import Path
        from curriculum_schema import flatten_days, load_curriculum
        from domain_profiles import get_archetype_spec
        from prompt_adapter import build_lesson_prompt

        v6_matches = sorted(
            (Path(__file__).resolve().parent / "thuvien_giaotrinh_v6" / "ready_to_load").glob(
                "18_general_medicine_md_complete_*d.v6.json"
            )
        )
        self.assertTrue(v6_matches)
        cur = load_curriculum(v6_matches[-1])
        self.assertEqual(cur["course"].get("pedagogy_mode"), "clinical_medicine")
        days = flatten_days(cur)
        self.assertEqual(len(days), 658)

        sample = days[0]
        prompt = build_lesson_prompt(sample, course_profile=cur["course"], backend="gemini_api")
        self.assertIn("KHUNG ĐÀO TẠO Y KHOA LÂM SÀNG", prompt)
        self.assertIn("Clinical Vignette", prompt)
        self.assertIn("Red Flags", prompt)

        med_arch = get_archetype_spec("health_legal_advisory")
        sample_md = (
            "## [SECTION:SUMMARY]\n- Cân bằng nội môi Na+/K+ ATPase và áp suất thẩm thấu huyết tương (tài liệu học thuật Y khoa, không thay thế bác sĩ).\n\n"
            "## [SECTION:CORE_THEORY]\n"
            + ("Áp suất thẩm thấu huyết tương 285-295 mOsm/kg điều hòa qua trục ADH và tái hấp thu ống thận bảo vệ tế bào thần kinh. " * 10)
            + "\n\n## [SECTION:CONCRETE_EXAMPLES]\n"
            "| Chỉ số | Giá trị | Biện luận |\n|---|---|---|\n| Na+ máu | 122 mmol/L | Hạ natri máu nặng cần cảnh báo tốc độ bù |\n"
            "Case Study lâm sàng minh họa tốc độ điều chỉnh an toàn tránh hủy myelin cầu não (chống chỉ định nâng quá 8 mmol/L/24h).\n\n"
            "## [SECTION:HANDS_ON]\n1. Thực hành tính áp suất thẩm thấu huyết tương ước tính từ Na+, Glucose và Ure.\n\n"
            "## [SECTION:COMMON_PITFALLS]\n- Cảnh báo cờ đỏ: không truyền nhanh dung dịch nhược trương khi phù não; tham khảo Bộ Y tế VN và Luật 15/2023/QH15.\n\n"
            "## [SECTION:GLOSSARY]\n- **Hằng định nội môi**: Cơ chế duy trì ổn định môi trường bên trong cơ thể.\n\n"
            "## [SECTION:SELF_CHECK]\n- Câu hỏi tự kiểm tra kèm giải thích chuẩn y văn.\n\n[HOÀN_TẤT_BÀI]\n"
        )
        w = audit_lesson_content(
            sample["day"],
            {"markdown": sample_md, "visual_assets": [{"path": "x.svg"}], "mermaid_blocks": ["flowchart TD\nA-->B"]},
            day_meta=sample,
            archetype=med_arch,
        )
        self.assertEqual(w, [], f"Unexpected audit warnings on clinical_medicine lesson: {w}")


class TestResumeAndV6BatchQueueV231(unittest.TestCase):
    def test_commercial_material_cert_advice_does_not_flag_false_safety_error(self):
        from domain_profiles import get_archetype_spec

        diy_arch = get_archetype_spec("engineering_diy")
        good_toy_md = (
            "## [SECTION:SUMMARY] Chà nhám phôi gỗ đồ chơi\n"
            + ("Thực hành cắt phôi gỗ thông mộc, Input: phôi thô -> Output: bo góc R=5mm sạch dằm. " * 10)
            + "\nChỉ chọn mua sơn gốc nước đạt chuẩn EN71-3 và keo PVA đạt chuẩn ASTM D4236 từ nhà sản xuất uy tín.\n"
            + "[HOÀN_TẤT_BÀI]"
        )
        w_good = audit_lesson_content(
            1,
            {"markdown": good_toy_md, "visual_assets": [{"path": "a.svg"}]},
            day_meta={"title": "Chà nhám phôi gỗ"},
            archetype=diy_arch,
        )
        self.assertNotIn("W_SAFETY_RISK", {w["code"] for w in w_good})

    def test_auto_resume_skips_completed_lessons_with_editorial_warnings_and_resolves_dldata(self):
        import tempfile
        import auto_ai_worker as aaw
        from lesson_schema import load_session_meta, save_canonical_day

        with tempfile.TemporaryDirectory() as tmp:
            acad = Path(tmp) / "a99_demo_v6"
            out_rm = acad / "output"
            out_rm.mkdir(parents=True)
            rm_path = out_rm / "demo_complete_1d.md"
            rm_path.write_text(
                "# Khóa Demo\n\n## Day 1 — Phôi Gỗ An Toàn\n**Prompt:** Viết bài thực hành phôi gỗ.\n",
                encoding="utf-8",
            )
            # Before any download -> defaults to `<academy_dir>/dldata`
            self.assertTrue(aaw.resolve_course_output_dir(str(rm_path)).endswith("/a99_demo_v6/dldata"))

            # Simulate an already-downloaded folder named `dldt` whose status was downgraded to `warning` by W_SAFETY_RISK
            legacy_dl = acad / "dldt"
            save_canonical_day(
                legacy_dl,
                {
                    "schema_version": 2,
                    "day": 1,
                    "title": "Phôi Gỗ An Toàn",
                    "summary": "Bo tròn phôi gỗ an toàn.",
                    "markdown": ("Nội dung bài học đầy đủ chi tiết ví dụ Input -> Output. " * 20) + "\n[HOÀN_TẤT_BÀI]",
                    "html": "<p>Nội dung</p>",
                    "visual_assets": [{"path": "media/d0001/card.svg"}],
                    "mermaid_blocks": ["flowchart TD\nA-->B"],
                    "warnings": [{"code": "W_SAFETY_RISK", "severity": "warn", "message": "Lưu ý an toàn"}],
                    "provenance": {"backend": "web_addon", "provider": "gemini", "status": "warning"},
                },
            )
            # Resolver must reuse existing `dldt` instead of creating duplicate `dldata`
            self.assertTrue(aaw.resolve_course_output_dir(str(rm_path)).endswith("/a99_demo_v6/dldt"))

            class _MustNotCallTransport:
                def generate(self, *args, **kwargs):
                    raise AssertionError("Should skip completed Day 1 instead of regenerating!")

            res = aaw.run_unified_course_builder(
                str(rm_path),
                str(legacy_dl),
                lambda _m: None,
                force=False,
                keep_awake=False,
                transport_override=_MustNotCallTransport(),
            )
            self.assertEqual(res["skipped"], 1)
            self.assertEqual(res["processed"], 0)
            self.assertEqual(load_session_meta(legacy_dl)["days"]["1"]["status"], "complete")


if __name__ == "__main__":
    unittest.main(verbosity=2)
