"""Gate 2 critic regression tests for reproducible V4 R2/R3/R4 boundary bugs."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from making_movie import flow_browser_launcher
from making_movie.flow_studio_bridge import FlowStudioBridge
from making_movie.models import DialoguePromptMode, SceneSpec, VoiceRole
from making_movie.presets import BUILTIN_PRESETS
from making_movie.prompt_director import (
    resolve_spatial_blocking,
    separate_paired_concepts,
)
from making_movie.shot_director import ShotDirector


class TestV4Gate2CriticRegressions(unittest.TestCase):
    def test_vietnamese_moon_gaze_variants_override_frontal_portrait(self) -> None:
        """'ngước nhìn trăng rằm' and 'ngắm vầng trăng sáng' must trigger 3/4 / OTS moon-gaze blocking."""
        director = ShotDirector()
        preset = BUILTIN_PRESETS["xianxia_3d_cg"]
        for phrase in (
            "Thiếu nữ đứng bên hiên ngước nhìn trăng rằm",
            "Nhân vật lặng lẽ ngắm vầng trăng sáng trên bầu trời",
        ):
            with self.subTest(phrase=phrase):
                blocking = resolve_spatial_blocking(
                    phrase,
                    setting_key="ancestral_hall",
                    subject_name="Tô Linh Nhi",
                    characters_present=["to_linh_nhi"],
                )
                self.assertTrue(
                    blocking.overrides_frontal_speaking,
                    f"Expected spatial moon-gaze override for {phrase!r}, got {blocking!r}",
                )
                self.assertEqual(blocking.camera_blocking, "three_quarter_ots_gaze")
                self.assertIn("moon", blocking.gaze_target.lower())

                sc = SceneSpec(
                    scene_id="scene_moon_var",
                    scene_index=1,
                    setting_key="ancestral_hall",
                    speaker_role=VoiceRole.FEMALE_LEAD.value,
                    speaker_name="Tô Linh Nhi",
                    narration_text=phrase,
                    characters_present=["to_linh_nhi"],
                )
                shots = director.split_scene_into_shots(sc, 4.5, preset=preset)
                prompt = director.build_shot_video_prompt(shots[0], sc, preset=preset)
                self.assertNotIn("Medium eye-level 50mm speaking shot", prompt)
                self.assertIn("Three-quarter side-profile or over-the-shoulder", prompt)

    def test_empty_dialogue_scene_does_not_inject_spoken_lipsync_cue(self) -> None:
        """Empty dialogue/narration must not emit spoken-dialogue lip-sync cue '...' in closeup_only mode."""
        director = ShotDirector()
        sc = SceneSpec(
            scene_id="scene_empty_dlg",
            scene_index=1,
            setting_key="spirit_tree",
            speaker_role=VoiceRole.MALE_LEAD.value,
            speaker_name="Lâm Hạo",
            narration_text="",
            subtitle_text="",
            characters_present=["lam_hao"],
        )
        shots = director.split_scene_into_shots(
            sc,
            8.4,
            dialogue_prompt_mode=DialoguePromptMode.CLOSEUP_ONLY.value,
        )
        self.assertTrue(all(not sh.spoken_in_flow_prompt for sh in shots))
        for sh in shots:
            prompt = director.build_shot_video_prompt(sh, sc)
            self.assertNotIn("speaks concisely in Vietnamese", prompt)
            self.assertIn("no spoken lines in video", prompt)

    def test_bridge_post_switch_empty_tab_url_preserves_active_authuser_index(self) -> None:
        """Post-switch heartbeat with tab_url='' and active_authuser_index=None must not revert to stale /u/0."""
        with tempfile.TemporaryDirectory(prefix="mm_gate2_reg_") as td:
            bridge = FlowStudioBridge(port=0, bridge_token="gate2_tok", data_root=td)
            bridge.record_heartbeat(
                "slot_1",
                active_authuser_index=0,
                tab_url="https://flow.google.com/u/0",
            )
            sw_job_id = bridge.push_job(
                {
                    "job_type": "switch_account",
                    "target_slot_id": "slot_1",
                    "target_authuser_index": 1,
                }
            )
            hb_pop = bridge.record_heartbeat(
                "slot_1",
                active_authuser_index=0,
                tab_url="https://flow.google.com/u/0",
            )
            self.assertIsNotNone(hb_pop["job"])
            self.assertEqual(hb_pop["job"]["job_id"], sw_job_id)

            ok_sw, res_sw = bridge.record_result(
                {
                    "job_id": sw_job_id,
                    "slot_id": "slot_1",
                    "ok": True,
                    "active_authuser_index": 1,
                }
            )
            self.assertTrue(ok_sw)
            self.assertEqual(res_sw.get("active_authuser_index"), 1)

            hb_after = bridge.record_heartbeat(
                "slot_1",
                active_authuser_index=None,
                tab_url="",
            )
            self.assertEqual(hb_after.get("active_authuser_index"), 1)

    def test_find_slot_browser_pids_does_not_prefix_collide_slot_1_with_slot_10(self) -> None:
        """find_slot_browser_pids for slot_1 must not match slot_10 (--user-data-dir boundary)."""
        fake_rows = [
            {
                "ProcessId": 1001,
                "CommandLine": r'"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --user-data-dir="D:\AI\MakingMovieData\FlowBrowserProfiles\slot_1" --remote-debugging-port=9331',
            },
            {
                "ProcessId": 1002,
                "CommandLine": r'"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --type=renderer --user-data-dir="D:\AI\MakingMovieData\FlowBrowserProfiles\slot_1"',
            },
            {
                "ProcessId": 2010,
                "CommandLine": r'"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --user-data-dir="D:\AI\MakingMovieData\FlowBrowserProfiles\slot_10" --remote-debugging-port=9340',
            },
            {
                "ProcessId": 2011,
                "CommandLine": r'"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --type=gpu-process --user-data-dir="D:\AI\MakingMovieData\FlowBrowserProfiles\slot_10"',
            },
        ]
        fake_proc = SimpleNamespace(returncode=0, stdout=json.dumps(fake_rows), stderr="")
        with (
            mock.patch.object(sys, "platform", "win32"),
            mock.patch.object(subprocess, "run", return_value=fake_proc),
        ):
            res = flow_browser_launcher.find_slot_browser_pids(
                "D:/AI/MakingMovieData/FlowBrowserProfiles/slot_1"
            )
        self.assertEqual(res["root_pids"], [1001])
        self.assertEqual(res["all_pids"], [1001, 1002])
        self.assertNotIn(2010, res["all_pids"])
        self.assertNotIn(2011, res["all_pids"])

    def test_prompt_director_gaze_lookout_variants_and_ice_and_fire_separation(self) -> None:
        """Moon-gaze, cliffside lookout, and 'băng và hỏa' concept separation must trigger cleanly."""
        for phrase in (
            "Trưởng lão đứng lặng lẽ nhìn trăng giữa đêm khuya.",
            "Ngước nhìn vầng trăng bạc",
            "Standing at the cliffside lookout looking out into the distance.",
        ):
            with self.subTest(phrase=phrase):
                blocking = resolve_spatial_blocking(phrase)
                self.assertTrue(
                    blocking.overrides_frontal_speaking,
                    f"Expected overrides_frontal_speaking=True for {phrase!r}, got {blocking!r}",
                )

        separated = separate_paired_concepts("sức mạnh băng và hỏa")
        self.assertNotEqual(separated, "sức mạnh băng và hỏa")
        self.assertIn("frost-blue ice", separated.lower())
        self.assertIn("amber-crimson fire", separated.lower())
        self.assertIn("strictly separated", separated.lower())


if __name__ == "__main__":
    unittest.main()
