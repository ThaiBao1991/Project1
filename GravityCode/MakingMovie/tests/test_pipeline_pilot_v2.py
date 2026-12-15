"""Regression for the opt-in sc_03 v2 fixture. No provider or production data."""
import json
from pathlib import Path
import unittest

from making_movie.models import EpisodePlan, SceneSpec
from making_movie.script_development import build_preview
from making_movie.shot_director import ShotDirector
from making_movie.subtitle_engine import validate_subtitle_cues

DOC = Path(__file__).resolve().parents[1] / "docs/reference_review_2026-12-12"
EXPECTED = ["Ăn đi con.", "Mẹ ăn miếng đi.", "Mẹ ăn rồi.", "Khoai này ngọt hơn."]

class PipelinePilotV2Test(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((DOC / "pilot-canh-bep-v2.sc03.json").read_text(encoding="utf-8"))
        self.beats = self.data["sc_03"]["beats"]
        setups = dict.fromkeys(b["setup_id"] for b in self.beats)
        source = SceneSpec.from_dict({"scene_id":"sc_03","target_duration_sec":34.2,
            "characters_present":["me_giong","giong"],"narration_text":"Bản gốc",
            "camera_setups":[{"setup_id":key} for key in setups]})
        self.original = EpisodePlan(scenes=[source],workflow_stage="pass4_locked")
        self.original_state = self.original.to_dict()
        self.preview = build_preview(self.original,idea="Gióng nhường cơm",scene_drafts=self.data)

    def test_pass4_keeps_four_complete_lines(self):
        result = ShotDirector().run_pass4_segmentation(self.preview,{"sc_03":44},force=True,lock=False)
        scene = result.scenes[0]
        self.assertEqual(result.workflow_stage,"pass4_draft")
        self.assertEqual(len(scene.acting_beats),11)
        self.assertEqual(len(scene.shots),14)
        self.assertAlmostEqual(sum(s.duration_sec for s in scene.shots),44.0)
        self.assertEqual([s.dialogue_text for s in scene.shots if s.dialogue_text],EXPECTED)
        self.assertEqual(self.original.to_dict(),self.original_state)

    def test_planned_cues_exclude_reaction(self):
        # Authored windows, not an assertion about recorded speech or render cue logic.
        t = 0.0
        cues = []
        for i, beat in enumerate(self.beats):
            if "line" in beat:
                line = beat["line"]
                end = t + line["speech_sec"]
                self.assertLess(end,t + beat["duration_sec"])
                self.assertTrue(self.beats[i+1]["reaction"])
                self.assertNotIn("line",self.beats[i+1])
                cues.append(dict(start=t,end=end,text=line["text"]))
            t += beat["duration_sec"]
        self.assertEqual([(c["start"],c["end"]) for c in cues],
                         [(5,6.35),(10,11.55),(16,17.4),(22,23.55)])
        self.assertEqual(validate_subtitle_cues(cues),[])

if __name__ == "__main__":
    unittest.main()
