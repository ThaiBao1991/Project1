"""A1 — coverage thoại: shot thoại phải nằm trên setup CU/OTS/MCU thấy người nói.

Bằng chứng hồi quy cho lỗi thật của ep001 (trước A1: chỉ 3/21 shot thoại bật
`spoken_in_flow_prompt`, phần còn lại đặt lời thoại trên shot WS/MS/ECU).
"""

from __future__ import annotations

import unittest

from making_movie.models import (
    CameraSetupSpec,
    DialogueTurn,
    SceneSpec,
    ShotSpec,
    ShotType,
)
from making_movie.shot_director import (
    DIALOGUE_CLOSE_SCALES,
    ShotDirector,
    _classify_dialogue_blocking,
    repair_dialogue_coverage,
)


def _scale_of(scene: SceneSpec, shot: ShotSpec) -> str:
    for cs in scene.camera_setups:
        if cs.setup_id == shot.setup_id:
            return str(cs.shot_scale or "").upper()
    return ""


def _classify(scene: SceneSpec, shot: ShotSpec, *, listener: bool = False) -> tuple[bool, str]:
    chars = [
        str(c).strip()
        for c in (shot.characters_present or scene.characters_present or [])
        if str(c).strip()
    ]
    vis = [c.lower() for c in chars if c.lower() != "narrator"]
    has_vis = bool(vis) if shot.characters_present else bool(
        [c for c in (scene.characters_present or []) if str(c).strip().lower() != "narrator"]
    )
    sp = str(shot.speaker_id or "").strip().lower()
    is_listener = listener or bool(
        sp and sp != "narrator" and vis and sp not in vis
    )
    return _classify_dialogue_blocking(
        scene,
        shot.shot_type,
        has_vis,
        "closeup_only",
        shot_dialogue_text=shot.dialogue_text,
        shot_speaker_role=shot.speaker_role,
        shot_speaker_name=shot.speaker_name,
        shot_speaker_id=shot.speaker_id,
        beat_kind="dialogue" if str(shot.dialogue_text or "").strip() else "silent_acting",
        listener_reaction=is_listener,
        setup_scale=_scale_of(scene, shot),
        shot_characters_present=chars,
    )


class TestA1DialogueCoverage(unittest.TestCase):
    def _ws_scene(self) -> SceneSpec:
        return SceneSpec(
            scene_id="sc_test",
            characters_present=["me_giong", "giong"],
            camera_setups=[
                CameraSetupSpec(
                    setup_id="SETUP_A_WS",
                    shot_scale="WS",
                    primary_char_id="giong",
                    visible_char_ids=["me_giong", "giong"],
                    framing_prompt_en="Wide establishing shot",
                )
            ],
        )

    def _shot(self, **kw) -> ShotSpec:
        base = dict(
            shot_id="sc_test_shot_01",
            scene_id="sc_test",
            shot_type=ShotType.DIALOGUE_SPEAKING.value,
            dialogue_text="Mẹ ơi... mẹ ăn cháo với con...",
            speaker_id="giong",
            speaker_name="Gióng",
            speaker_role="MaleLead",
            characters_present=["me_giong", "giong"],
            setup_id="SETUP_A_WS",
            blocking_mode="silent_acting",
            spoken_in_flow_prompt=False,
        )
        base.update(kw)
        return ShotSpec(**base)

    def test_dialogue_on_ws_moves_to_closeup_and_becomes_spoken(self) -> None:
        scene = self._ws_scene()
        shot = self._shot()
        scene.shots = [shot]
        notes = repair_dialogue_coverage(scene)
        self.assertTrue(notes)
        self.assertNotEqual(shot.setup_id, "SETUP_A_WS")
        setup = next(cs for cs in scene.camera_setups if cs.setup_id == shot.setup_id)
        self.assertIn(str(setup.shot_scale).upper(), DIALOGUE_CLOSE_SCALES)
        self.assertIn("giong", [c.lower() for c in setup.visible_char_ids])
        sp_flag, blk = _classify(scene, shot)
        self.assertTrue(sp_flag, "shot thoại trên WS phải được dời sang cận và bật spoken")
        self.assertEqual(blk, "closeup_lipsync")
        # setup CU sinh tự phải nằm trong scene.camera_setups để stage 1 sinh keyframe
        self.assertTrue(
            any(str(cs.setup_id).startswith("SETUP_LIPSYNC") for cs in scene.camera_setups)
        )

    def test_existing_closeup_setup_reused_without_new_setup(self) -> None:
        scene = self._ws_scene()
        scene.camera_setups.append(
            CameraSetupSpec(
                setup_id="SETUP_C_CU",
                shot_scale="CU",
                primary_char_id="giong",
                visible_char_ids=["giong"],
                framing_prompt_en="Close-up of Gióng",
            )
        )
        shot = self._shot(setup_id="SETUP_A_WS")
        scene.shots = [shot]
        repair_dialogue_coverage(scene)
        self.assertEqual(shot.setup_id, "SETUP_C_CU")
        self.assertFalse(
            any(str(cs.setup_id).startswith("SETUP_LIPSYNC") for cs in scene.camera_setups)
        )
        sp_flag, _ = _classify(scene, shot)
        self.assertTrue(sp_flag)

    def test_listener_shot_converted_when_turn_has_no_covered_shot(self) -> None:
        scene = self._ws_scene()
        scene.camera_setups.append(
            CameraSetupSpec(
                setup_id="SETUP_G_CU",
                shot_scale="CU",
                primary_char_id="giong",
                visible_char_ids=["giong"],
                framing_prompt_en="Close-up of Gióng",
            )
        )
        txt = "Mới từng này tuổi đầu mà đã khéo nhường mẹ rồi..."
        scene.dialogue_turns = [
            DialogueTurn(turn_index=0, speaker_id="me_giong", speaker_name="Bà Đỗ", text=txt)
        ]
        shot = self._shot(
            setup_id="SETUP_G_CU",
            blocking_mode="listener_reaction",
            characters_present=["giong"],
            dialogue_text=txt,
            speaker_id="me_giong",
            speaker_name="Bà Đỗ",
        )
        scene.shots = [shot]
        repair_dialogue_coverage(scene)
        self.assertNotEqual(shot.setup_id, "SETUP_G_CU")
        self.assertNotEqual(shot.blocking_mode, "listener_reaction")
        sp_flag, _ = _classify(scene, shot)
        self.assertTrue(sp_flag, "turn chưa có shot thấy người nói phải được chuyển")

    def test_narrator_voiceover_not_forced_to_closeup(self) -> None:
        scene = self._ws_scene()
        shot = self._shot(speaker_id="narrator", speaker_name="Narrator")
        scene.shots = [shot]
        notes = repair_dialogue_coverage(scene)
        self.assertEqual(shot.setup_id, "SETUP_A_WS")
        self.assertFalse([n for n in notes if "dời" in n])
        sp_flag, _ = _classify(scene, shot)
        self.assertFalse(sp_flag, "voiceover narrator không được ép khẩu hình")

    def test_spoken_prompt_contains_verbatim_line_and_no_silent_cue(self) -> None:
        scene = self._ws_scene()
        shot = self._shot()
        scene.shots = [shot]
        repair_dialogue_coverage(scene)
        sp_flag, blk = _classify(scene, shot)
        shot.spoken_in_flow_prompt = bool(sp_flag)
        shot.blocking_mode = blk
        prompt = ShotDirector().build_shot_video_prompt(shot, scene)
        low = prompt.lower()
        self.assertIn(shot.dialogue_text[:40].lower(), low, "prompt phải chứa nguyên văn câu thoại")
        self.assertNotIn("silent expressive acting", low)
        self.assertNotIn("closed lips and no spoken lines", low)


if __name__ == "__main__":
    unittest.main()
