"""Opt-in script development preserves the running pipeline."""
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

from making_movie.models import DialogueTurn, EpisodePlan, SceneSpec
from making_movie.script_development import build_preview, capture_brief, draft_prompt
from making_movie.story_engine import run_pass2_3_staging_and_dialogue

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "docs/reference_review_2026-12-12/pilot-canh-bep.sc03.json"
IDEA = "Gióng nhường cơm cho mẹ.\nĐã chốt: không lời dẫn.\nGiả định: bếp tối.\nCâu hỏi: cần giữ cảnh ở đúng tuổi nào?"

class ScriptDevelopmentTest(unittest.TestCase):
    def setUp(self):
        self.drafts = json.loads(FIXTURE.read_text(encoding="utf-8"))
        s = SceneSpec.from_dict({
            "scene_id":"sc_03", "characters_present":["me_giong","giong"],
            "narration_text":"Câu cũ", "visual_asset_path":"stale.mp4",
            "camera_setups":[{"setup_id":key} for key in dict.fromkeys(
                b["setup_id"] for b in self.drafts["sc_03"]["beats"])],
            "dialogue_turns":[DialogueTurn(speaker_id="giong",speaker_name="Gióng",
                speaker_role="MaleLead",voice_profile_id="bac_giong_thieu_nhi").to_dict()]
        })
        self.plan=EpisodePlan(scenes=[s],workflow_stage="pass4_locked")

    def build(self, rows=None):
        return build_preview(self.plan,idea=IDEA,scene_drafts=self.drafts if rows is None else rows)

    def test_brief_preserves_original_and_marks_uncertainty(self):
        brief=capture_brief(IDEA)
        self.assertEqual(brief.original,IDEA)
        self.assertEqual(brief.assumptions,("bếp tối.",))
        self.assertIn("không lời dẫn.",brief.confirmed)
        self.assertIn("viewer_takeaway",draft_prompt(brief))

    def test_empty_brief_rejected(self):
        with self.assertRaises(ValueError): capture_brief("   ")

    def test_fixture_yields_44_sec_and_four_on_camera_turns(self):
        sc=self.build().scenes[0]
        self.assertEqual(sc.target_duration_sec,44)
        self.assertEqual(len(sc.acting_beats),7)
        self.assertEqual(len(sc.dialogue_turns),4)
        self.assertTrue(sc.acting_beats[5].listener_reaction)
        self.assertTrue(all(t.speaking_in_reality for t in sc.dialogue_turns))
        self.assertEqual(sc.dialogue_turns[1].voice_profile_id,"bac_giong_thieu_nhi")

    def test_original_stays_unchanged_and_preview_is_not_locked(self):
        old=self.plan.to_dict()
        result=self.build()
        self.assertEqual(self.plan.to_dict(),old)
        self.assertEqual(result.workflow_stage,"pass2_3_draft")
        self.assertEqual(result.scenes[0].narration_text,"")
        self.assertEqual(result.scenes[0].visual_asset_path,"")
        self.assertEqual(result.scenes[0].shots,[])

    def test_pilot_entry_calls_neither_router_nor_save(self):
        router=Mock()
        with patch("making_movie.story_engine.save_workflow_plan") as save:
            result=run_pass2_3_staging_and_dialogue(Mock(),Mock(),Mock(),self.plan,router=router,
                script_pilot={"idea":IDEA,"scene_drafts":self.drafts})
        self.assertEqual(result.workflow_stage,"pass2_3_draft")
        save.assert_not_called()
        router.generate.assert_not_called()

    def test_legacy_lock_unchanged_when_flag_absent(self):
        with self.assertRaisesRegex(RuntimeError,"already locked"):
            run_pass2_3_staging_and_dialogue(Mock(),Mock(),Mock(),self.plan)

    def test_rapid_dialogue_blocked(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"]["beats"][1]["line"]["speech_sec"]=0.15
        with self.assertRaisesRegex(ValueError,"quá dày"):self.build(data)

    def test_pause_over_budget_blocked(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"]["beats"][1]["line"]["pause_after_ms"]=9900
        with self.assertRaisesRegex(ValueError,"vượt nhịp"):self.build(data)

    def test_unknown_speaker_blocked(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"]["beats"][1]["line"]["speaker_id"]="narrator"
        with self.assertRaisesRegex(ValueError,"người nói chưa"):self.build(data)

    def test_missing_role_is_not_guessed_for_new_cast_turn(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"]["beats"][1]["line"].pop("speaker_role")
        with self.assertRaisesRegex(ValueError,"speaker_role"):self.build(data)

    def test_unknown_setup_blocked(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"]["beats"][1]["setup_id"]="not_in_roster"
        with self.assertRaisesRegex(ValueError,"góc máy"):self.build(data)

    def test_prop_teleport_blocked(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"]["beats"][1]["state_before"]="bát bỗng ở ngoài sân"
        with self.assertRaisesRegex(ValueError,"không nối"):self.build(data)

    def test_literal_repeated_action_blocked(self):
        data=copy.deepcopy(self.drafts)
        beat=data["sc_03"]["beats"][1]
        beat["line"]["text"]=beat["visible_action"]
        with self.assertRaisesRegex(ValueError,"lặp nguyên hành động"):self.build(data)

    def test_missing_consequence_blocked(self):
        data=copy.deepcopy(self.drafts)
        data["sc_03"].pop("consequence")
        with self.assertRaisesRegex(ValueError,"consequence"):self.build(data)

if __name__ == "__main__":
    unittest.main()
