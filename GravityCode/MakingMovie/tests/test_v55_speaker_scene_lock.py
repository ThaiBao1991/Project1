"""V5.5 verification tests for Single-Shot Single-Speaker Lock & QA Gates A9/A10/A11."""

from __future__ import annotations

import os
import unittest
from pathlib import Path

from making_movie.cinema_blueprint_compiler import (
    audit_cinema_blueprint_prompts,
    compile_brief_to_14block_blueprint,
    compile_single_shot_scene_pack,
)
from making_movie.identity_qa_gate import audit_speaker_mouth_and_eyeline
from making_movie.models import BlueprintCharacterSpec, MultiShotCutSpec, ProjectConfig
from making_movie.visual_qa_gate import (
    check_intraclip_room_and_lighting_continuity,
    detect_raw_burned_text_artifacts,
)


V54_DIR = Path("D:/AI/MakingMovieData/thanh_giong_90m/episodes/ep_001/v54_scene01_fresh")
DATA_ROOT = "D:/AI/MakingMovieData"


class TestV55SpeakerSceneLock(unittest.TestCase):
    def test_models_roundtrip_v55_fields(self) -> None:
        cut = MultiShotCutSpec(
            shot_index=2,
            start_sec=0.0,
            end_sec=4.0,
            scale_label="CẬN MẶT MẸ ĐỖ",
            lens_deg=18,
            camera_motion="máy đứng yên",
            action_description="Mẹ nhìn vết trầy trên tay con",
            dialogue_line="Tay trầy cả rồi kìa.",
            speaker_handle="@MeDo",
            end_shot_state="Mẹ nhìn dịu về phía con",
            hard_cut_after=False,
            location_id="exterior_porch_dusk",
            lighting_lock="dusk_warm_3200k",
            addressee_handle="@Giong8Tuoi",
            actor_handle="@MeDo",
            silent_handles=["@Giong8Tuoi"],
            eyeline_direction="screen_right",
            single_shot_mode=True,
        )
        restored = MultiShotCutSpec.from_dict(cut.to_dict())
        self.assertEqual(restored.location_id, "exterior_porch_dusk")
        self.assertEqual(restored.addressee_handle, "@Giong8Tuoi")
        self.assertEqual(restored.actor_handle, "@MeDo")
        self.assertEqual(restored.silent_handles, ["@Giong8Tuoi"])
        self.assertEqual(restored.eyeline_direction, "screen_right")
        self.assertTrue(restored.single_shot_mode)

        cfg = ProjectConfig(project_slug="test_v55", single_shot_speaker_lock=True, forbid_raw_portrait_in_video=True)
        cfg2 = ProjectConfig.from_dict(cfg.to_dict())
        self.assertTrue(cfg2.single_shot_speaker_lock)
        self.assertTrue(cfg2.forbid_raw_portrait_in_video)

    def test_single_shot_compiler_and_audit_guards(self) -> None:
        cast = [
            BlueprintCharacterSpec("@MeDo", "me_giong", "Mẹ Đỗ", "34 tuổi áo nâu vá", age_years=34, gender="female"),
            BlueprintCharacterSpec("@Giong8Tuoi", "giong", "Gióng", "8 tuổi chỏm dây cói", age_years=8, gender="male"),
        ]
        shots = [
            MultiShotCutSpec(
                shot_index=1,
                start_sec=0.0,
                end_sec=4.0,
                scale_label="TRUNG CẢNH GIAN BẾP",
                lens_deg=47,
                camera_motion="máy đẩy nhẹ",
                action_description="Mẹ đẩy bát cơm trắng sang cho Gióng",
                dialogue_line="",
                speaker_handle="",
                end_shot_state="Bát cơm đặt trước mặt Gióng",
                location_id="interior_kitchen_hearth",
                actor_handle="@MeDo",
                silent_handles=["@MeDo", "@Giong8Tuoi"],
                eyeline_direction="screen_right",
            ),
            MultiShotCutSpec(
                shot_index=2,
                start_sec=0.0,
                end_sec=4.0,
                scale_label="CẬN MẶT MẸ ĐỖ",
                lens_deg=18,
                camera_motion="máy đứng yên",
                action_description="Mẹ nhìn con trìu mến",
                dialogue_line="Con ăn cho mau lớn.",
                speaker_handle="@MeDo",
                addressee_handle="@Giong8Tuoi",
                actor_handle="@MeDo",
                silent_handles=["@Giong8Tuoi"],
                location_id="interior_kitchen_hearth",
                eyeline_direction="screen_right",
            ),
        ]
        pack = compile_single_shot_scene_pack(shots, cast=cast)
        self.assertTrue(pack["passed"], msg=str(pack.get("errors")))
        self.assertEqual(pack["shot_count"], 2)
        self.assertIn("KHÔNG CÓ BẤT KỲ LỜI THOẠI NÀO", pack["shots"][0]["stage2_frames_to_video_prompt_vi"])
        self.assertIn("ZERO daylight", pack["shots"][1]["stage1_keyframe_prompt_en"])
        self.assertNotIn("CẮT CỨNG", pack["shots"][1]["stage2_frames_to_video_prompt_vi"])

        # Missing location_id/actor_handle must trigger audit failure
        bad_pack = compile_single_shot_scene_pack(
            [MultiShotCutSpec(1, 0.0, 4.0, "CU", 18, "static", "Mẹ nói", dialogue_line="Nào con", speaker_handle="@MeDo")]
        )
        self.assertFalse(bad_pack["passed"])
        self.assertGreaterEqual(len(bad_pack["errors"]), 2)

        # Blueprint audit detects missing single-shot metadata & internal cut
        bp = compile_brief_to_14block_blueprint("Gióng 8 tuổi ăn khoai trong bếp")
        bp.blocks_flow_8s[0].shots_dien_tien = [shots[1]]
        bp.blocks_flow_8s[0].rendered_14block_prompt_vi += "\n2.0s CẮT CỨNG\n"
        rep = audit_cinema_blueprint_prompts(bp)
        self.assertFalse(rep["passed"])
        self.assertTrue(any("Single-shot block" in e for e in rep["errors"]))

    @unittest.skipUnless(
        (V54_DIR / "b01_porch_8s.mp4").is_file()
        and (V54_DIR / "b02_kitchen_8s.mp4").is_file()
        and (V54_DIR / "b03_hearth_peace_8s.mp4").is_file(),
        "Real V5.4 clips not staged on D:",
    )
    def test_real_clips_a9_a10_a11_catch_exact_defects(self) -> None:
        b01 = V54_DIR / "b01_porch_8s.mp4"
        b02 = V54_DIR / "b02_kitchen_8s.mp4"
        b03 = V54_DIR / "b03_hearth_peace_8s.mp4"

        # A9: catches b02 jump outdoors at 2.5s and b01 morph/cut; PASSES b03 clean room lock
        r9_b02 = check_intraclip_room_and_lighting_continuity(b02, context="b02_real")
        r9_b01 = check_intraclip_room_and_lighting_continuity(b01, context="b01_real")
        r9_b03 = check_intraclip_room_and_lighting_continuity(b03, context="b03_real")
        self.assertFalse(r9_b02["ok"], msg=f"Expected A9 to catch b02 outdoor jump: {r9_b02}")
        self.assertFalse(r9_b01["ok"], msg=f"Expected A9 to catch b01 morph/cut: {r9_b01}")
        self.assertTrue(r9_b03["ok"], msg=f"Expected A9 PASS on b03 clean clip: {r9_b03}")

        # A11: catches hallucinated white AI text on b01 (t~2.5-3.0s); PASSES clean b02 & b03
        r11_b01 = detect_raw_burned_text_artifacts(b01, context="b01_real")
        r11_b02 = detect_raw_burned_text_artifacts(b02, context="b02_real")
        r11_b03 = detect_raw_burned_text_artifacts(b03, context="b03_real")
        self.assertFalse(r11_b01["ok"], msg=f"Expected A11 to catch b01 raw text: {r11_b01}")
        self.assertTrue(r11_b02["ok"], msg=f"Expected A11 zero false-positive on b02 rice bowl: {r11_b02}")
        self.assertTrue(r11_b03["ok"], msg=f"Expected A11 PASS on b03: {r11_b03}")

        # A10: catches Mẹ Đỗ 180-deg yaw flip on b02 (2.5->3.0s) & PASSES silent ambient b03
        p_me = Path(DATA_ROOT, "thanh_giong_90m/characters/me_giong_portrait.png")
        p_8yo = Path(DATA_ROOT, "thanh_giong_90m/characters/giong_giong_young_child_portrait.png")
        cast_refs = [
            {"handle": "MeDo", "portrait_path": str(p_me)},
            {"handle": "Giong8Tuoi", "portrait_path": str(p_8yo)},
        ]
        r10_b02 = audit_speaker_mouth_and_eyeline(
            b02, cast_refs, speaker_id="MeDo", expected_eyeline="screen_right", data_root=DATA_ROOT
        )
        r10_b03 = audit_speaker_mouth_and_eyeline(
            b03, cast_refs, speaker_id="", data_root=DATA_ROOT
        )
        self.assertFalse(r10_b02["ok"], msg=f"Expected A10 to catch b02 yaw flip: {r10_b02}")
        self.assertTrue(
            any("A10_eyeline_axis_flip" in iss for iss in r10_b02["issues"]),
            msg=f"Missing A10_eyeline_axis_flip in {r10_b02}",
        )
        self.assertTrue(r10_b03["ok"], msg=f"Expected A10 PASS on silent clean b03: {r10_b03}")


if __name__ == "__main__":
    unittest.main()
