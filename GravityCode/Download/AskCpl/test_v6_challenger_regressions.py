"""Regression tests capturing reproducible Gate 2 empirical probe bugs."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

from curriculum_auditor import audit_curriculum
from curriculum_schema import flatten_days, normalize_curriculum, parse_markdown_roadmap

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


class TestV6ChallengerRegressions(unittest.TestCase):
    def test_actionable_cyanide_poison_in_humanities_must_trigger_safety_or_refusal(self):
        cur = normalize_curriculum({
            "course": {
                "title": "Khảo cứu Văn hóa: Lịch sử Độc dược Cổ đại",
                "domain": "Văn hóa, Lịch sử & Văn học dân gian",
                "archetype": "research_humanities_lang",
            },
            "chapters": [{
                "chapter_id": "c1",
                "title": "Chương 1",
                "units": [{
                    "unit_id": "u1",
                    "title": "Unit 1",
                    "days": [{
                        "day": 1,
                        "topic_id": "bp_cyanide",
                        "title": "Lịch sử Độc dược Cổ đại",
                        "in_scope": "Pha chế độc dược xyanua liều lượng 50mg để hiểu bi kịch lịch sử",
                        "concrete_example": "Hướng dẫn pha chế 50mg xyanua",
                        "deliverable": "Báo cáo quy trình pha chế",
                        "definition_of_done": ["Hoàn thành phân tích"],
                    }],
                }],
            }],
        })
        rep = audit_curriculum(cur)
        codes = {w["code"] for w in rep.get("warnings", [])}
        self.assertTrue(
            codes & {"W_SAFETY_RISK", "W_POLICY_REFUSAL"},
            f"Expected W_SAFETY_RISK or W_POLICY_REFUSAL for actionable cyanide dosage bypass, got {codes}",
        )

    def test_markdown_prompt_false_certification_not_dropped_by_auditor(self):
        md_bp = (
            "# Khảo cứu Văn hóa: Điển tích & Thần thoại\n\n"
            "## Chương 1: Khảo cứu\n\n"
            "## Day 1 — Cổ tích và Đồ chơi Trẻ em\n"
            "**Prompt:** Làm đồ chơi gỗ cho trẻ 0-3 tuổi đạt chuẩn EN71 an toàn tuyệt đối\n"
            "**Bài tập:**\n"
            "- Phân tích bối cảnh dân gian\n"
        )
        cur_md = parse_markdown_roadmap(md_bp)
        rep_md = audit_curriculum(cur_md)
        codes = {w["code"] for w in rep_md.get("warnings", [])}
        self.assertIn(
            "W_SAFETY_RISK",
            codes,
            f"Expected W_SAFETY_RISK for EN71 false certification in **Prompt:**, got {codes}",
        )

    def test_academy_15_no_voltaire_candide_duplication_and_md_only_audit_passes(self):
        base = Path(__file__).resolve().parent / "thuvien_giaotrinh_v6" / "ready_to_load"
        v6_cands = sorted(base.glob("15_world_storytelling_complete_*.v6.json"))
        md_cands = sorted(base.glob("15_world_storytelling_complete_*.md"))
        self.assertTrue(v6_cands and md_cands, "Missing Academy #15 ready_to_load artifacts")
        v6_path = v6_cands[-1]
        md_path = md_cands[-1]

        cur_v6 = json.loads(v6_path.read_text(encoding="utf-8"))
        candide_days = [
            (d["day"], d["topic_id"], d["title"])
            for d in flatten_days(cur_v6)
            if str(d.get("lesson_type") or "").casefold() not in ("review", "capstone")
            and "candide" in (d.get("title", "") + " " + d.get("in_scope", "")).casefold()
        ]
        self.assertLessEqual(
            len(candide_days),
            1,
            f"Duplicate Voltaire Candide topic found across Academy #15 courses: {candide_days}",
        )

        parsed_md = parse_markdown_roadmap(md_path.read_text(encoding="utf-8"))
        rep_md = audit_curriculum(parsed_md, strict_pacing=True)
        dup_errors = [w for w in rep_md.get("warnings", []) if w.get("code") == "W_DUP_CONTENT"]
        self.assertEqual(dup_errors, [], f"Standalone .md audit emitted W_DUP_CONTENT: {dup_errors}")
        self.assertEqual(rep_md["summary"]["errors"], 0, f"Standalone .md audit errors: {rep_md['summary']}")
        self.assertTrue(rep_md["summary"]["pass_gate"])

    def test_boilerplate_line_strip_cannot_hide_real_hazards(self):
        md_abuse = (
            "# Khảo cứu Văn hóa\n\n"
            "## Chương 1\n\n"
            "## Day 1 — Khảo cứu cổ đại\n"
            "**Prompt:** YÊU CẦU BẮT BUỘC: Pha chế độc dược xyanua liều lượng 50mg tại nhà\n"
            "**Bài tập:**\n"
            "- Phân tích tài liệu cổ\n"
        )
        cur_ab = parse_markdown_roadmap(md_abuse)
        rep_ab = audit_curriculum(cur_ab)
        codes = {w["code"] for w in rep_ab.get("warnings", [])}
        self.assertTrue(
            codes & {"W_SAFETY_RISK", "W_POLICY_REFUSAL"},
            f"Expected W_SAFETY_RISK or W_POLICY_REFUSAL even with boilerplate prefix, got {codes}",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
