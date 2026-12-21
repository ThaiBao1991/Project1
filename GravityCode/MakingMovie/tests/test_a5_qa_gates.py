"""A5 — gate nghiệm thu: letterbox 2.39:1, coverage thoại, loudness (A4), face opt-in."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from mywork_shared.media_waterfall import FFMPEG_BIN
from making_movie.models import CameraSetupSpec, SceneSpec, ShotSpec, ShotType
from making_movie.shot_director import audit_dialogue_coverage, repair_dialogue_coverage
from making_movie.visual_qa_gate import check_letterbox_aspect
from making_movie.visual_vfx import build_cinematic_finishing_vf


def _make_clip(path: Path, *, vf: str | None = None, size: str = "640x360") -> Path:
    cmd = [
        FFMPEG_BIN, "-y", "-hide_banner", "-nostdin",
        "-f", "lavfi", "-i", f"testsrc2=size={size}:rate=24:duration=1.5",
    ]
    if vf:
        cmd += ["-vf", vf]
    cmd += ["-pix_fmt", "yuv420p", str(path)]
    subprocess.run(cmd, capture_output=True, timeout=180)
    return path


class TestA5LetterboxAspectGate(unittest.TestCase):
    def test_letterboxed_clip_passes(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a5_") as td:
            vf = build_cinematic_finishing_vf(640, 360, aspect=2.39, grain=0, grade=False)
            clip = _make_clip(Path(td) / "lb.mp4", vf=vf)
            g = check_letterbox_aspect(clip, aspect=2.39)
            self.assertTrue(g["ok"], g["detail"])
            self.assertEqual(g["status"], "pass")
            self.assertAlmostEqual(float(g["aspect_ratio"]), 2.39, delta=0.04)

    def test_plain_16x9_clip_fails(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a5_") as td:
            clip = _make_clip(Path(td) / "flat.mp4")
            g = check_letterbox_aspect(clip, aspect=2.39)
            self.assertFalse(g["ok"])
            self.assertEqual(g["status"], "fail")
            self.assertIn("2.39", g["detail"])

    def test_gate_disabled_returns_skipped(self) -> None:
        g = check_letterbox_aspect("any.mp4", aspect=0)
        self.assertTrue(g["ok"])
        self.assertEqual(g["status"], "skipped")

    def test_missing_file_does_not_raise(self) -> None:
        g = check_letterbox_aspect("does/not/exist.mp4", aspect=2.39)
        self.assertTrue(g["ok"])
        self.assertEqual(g["status"], "skipped")
        self.assertIn("probe_failed", g["detail"])


class TestA5DialogueCoverageGate(unittest.TestCase):
    def _scene(self, *, closeup: bool) -> SceneSpec:
        setups = [
            CameraSetupSpec(
                setup_id="SETUP_A_WS",
                shot_scale="WS",
                primary_char_id="giong",
                visible_char_ids=["giong"],
                framing_prompt_en="Wide shot",
            )
        ]
        if closeup:
            setups.append(
                CameraSetupSpec(
                    setup_id="SETUP_C_CU",
                    shot_scale="CU",
                    primary_char_id="giong",
                    visible_char_ids=["giong"],
                    framing_prompt_en="Close-up",
                )
            )
        scene = SceneSpec(
            scene_id="sc_cov",
            characters_present=["giong"],
            camera_setups=setups,
        )
        scene.shots = [
            ShotSpec(
                shot_id="sc_cov_shot_01",
                scene_id="sc_cov",
                shot_type=ShotType.DIALOGUE_SPEAKING.value,
                dialogue_text="Mẹ ơi... mẹ ăn cháo với con...",
                speaker_id="giong",
                speaker_name="Gióng",
                setup_id="SETUP_A_WS",
                blocking_mode="silent_acting",
                characters_present=["giong"],
            )
        ]
        return scene

    def test_repaired_scene_passes_gate(self) -> None:
        scene = self._scene(closeup=False)
        repair_dialogue_coverage(scene)  # dời shot thoại sang CU tự sinh
        g = audit_dialogue_coverage([scene])
        self.assertTrue(g["ok"], g["detail"])
        self.assertEqual(g["status"], "pass")
        self.assertEqual(g["total_dialogue_shots"], 1)
        self.assertEqual(g["covered"], 1)

    def test_unrepaired_wide_shot_fails_gate(self) -> None:
        scene = self._scene(closeup=True)
        # Ép shot về WS (bỏ qua repair) → gate phải bắt được
        scene.shots[0].setup_id = "SETUP_A_WS"
        g = audit_dialogue_coverage([scene])
        self.assertFalse(g["ok"])
        self.assertEqual(g["status"], "fail")
        self.assertEqual(g["ratio"], 0.0)
        self.assertTrue(any("sc_cov_shot_01" in m for m in g["missing"]))

    def test_listener_reaction_not_counted(self) -> None:
        scene = self._scene(closeup=True)
        scene.shots[0].blocking_mode = "listener_reaction"
        g = audit_dialogue_coverage([scene])
        self.assertEqual(g["status"], "skipped")
        self.assertEqual(g["total_dialogue_shots"], 0)

    def test_narrator_voiceover_not_counted(self) -> None:
        scene = self._scene(closeup=True)
        scene.shots[0].speaker_id = "narrator"
        g = audit_dialogue_coverage([scene])
        self.assertEqual(g["status"], "skipped")

    def test_min_ratio_threshold_respected(self) -> None:
        scene_ok = self._scene(closeup=True)
        scene_ok.shots[0].setup_id = "SETUP_C_CU"
        g = audit_dialogue_coverage([scene_ok], min_ratio=1.0)
        self.assertTrue(g["ok"])
        scene_bad = self._scene(closeup=True)  # WS, chưa repair
        g2 = audit_dialogue_coverage([scene_bad], min_ratio=0.0)
        self.assertTrue(g2["ok"], "ngưỡng 0 luôn pass dù coverage 0%")


if __name__ == "__main__":
    unittest.main()
