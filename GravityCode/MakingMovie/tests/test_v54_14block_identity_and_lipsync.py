"""V5.4 Verification Tests (TC-01 .. TC-06):
- TC-01: 14-Block Brief Compiler + A1-A4 Pre-Gen Audit + MultiShot_15s_Pack Export
- TC-02: Solo-Frame Prompt Isolation (A1) & CU/MCU SEAMLESS_CHAIN Cap
- TC-03: Nano Banana 2x2 Grid Prompt & PIL Seam-Trimmed Panel Slicer
- TC-04: Pure-ONNX InsightFace Identity QA Gate against real defect screenshots & clean stills
- TC-05: A8 Native Speech Energy Gate, Hybrid Lip-Sync Strategy & LatentSync Kaggle Export
- TC-06: Cinema Classic Subtitle Upgrades (1080p MarginV=95, 720p MarginV=64) & Codebase Invariants
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

from cli import build_parser
from making_movie import (
    audio_engine,
    cinema_blueprint_compiler,
    lip_sync_engine,
    shot_director,
    subtitle_engine,
)
from making_movie.identity_qa_gate import audit_frame_identity, get_analyzer
from making_movie.models import (
    ActingBeat,
    CameraSetupSpec,
    CharacterProfile,
    CinemaBlueprint,
    ProjectConfig,
    SceneFloorplan,
    SceneSpec,
    SubtitleStyleName,
    TransitionKind,
    WorldBible,
)
from making_movie.render_pipeline import _should_keep_native_flow_speech
from app import TAB_NAMES
from mywork_shared.media_waterfall import FFMPEG_BIN


class TestV54CinemaAndIdentityQA(unittest.TestCase):
    def test_tc01_brief_to_14block_compiler_audit_and_export(self) -> None:
        brief = (
            "Gióng 8 tuổi: Mẹ đợi bên cửa gỗ lúc hoàng hôn -> "
            "Đặt củi ngoài hiên & gáo dừa chum nước rửa tay -> "
            "Vào bếp nhường cơm bẻ đôi củ khoai nóng"
        )
        cfg = ProjectConfig(project_slug="thanh_giong_90m", title="Thanh Giong V54")
        bp = cinema_blueprint_compiler.compile_brief_to_14block_blueprint(
            brief,
            project_slug="thanh_giong_90m",
            title="Thanh Giong 8yo Benchmark",
            config=cfg,
        )
        self.assertEqual(len(bp.blocks_flow_8s), 3)
        self.assertEqual(len(bp.blocks_happywan_15s), 3)

        rep = cinema_blueprint_compiler.audit_cinema_blueprint_prompts(bp, strict_portraits=False)
        self.assertTrue(rep["passed"], f"Audit failed unexpectedly: {rep}")
        self.assertEqual(rep["checks"], {"A1": True, "A2": True, "A3": True, "A4": True})

        for blk in bp.blocks_happywan_15s:
            txt = blk.rendered_14block_prompt_vi
            self.assertNotIn("\u2014", txt)
            for heading in cinema_blueprint_compiler.CANONICAL_14_SECTIONS:
                self.assertIn(heading, txt)
            self.assertIn(cinema_blueprint_compiler.SENTINEL_KEEP_INVARIANT, txt)
            self.assertIn("KẾT SHOT:", txt)
            self.assertIn("@Image 1", txt)
            self.assertLessEqual(len([s for s in blk.shots_dien_tien if s.dialogue_line]), 2)

        # Round-trip CinemaBlueprint serialization
        bp_rt = CinemaBlueprint.from_dict(bp.to_dict())
        self.assertEqual(len(bp_rt.blocks_happywan_15s), 3)

        # Export pack check
        with tempfile.TemporaryDirectory() as td:
            out_dir = cinema_blueprint_compiler.export_multishot_15s_pack(bp, Path(td) / "MultiShot_15s_Pack", rep)
            for fname in (
                "blueprint.json",
                "audit_report.json",
                "NanoBanana_Image1_Prompts.txt",
                "Flow_Direct_8s_Prompts.txt",
                "HappyWan_15s_Prompts.txt",
                "README_WORKFLOW.md",
            ):
                self.assertTrue((out_dir / fname).is_file(), f"Missing pack artifact: {fname}")

    def test_tc02_solo_frame_isolation_and_cu_chain_cap(self) -> None:
        bible = WorldBible(
            project_slug="tg",
            title="TG",
            characters={
                "me_giong": CharacterProfile(char_id="me_giong", name="Me Do"),
                "giong": CharacterProfile(char_id="giong", name="Giong"),
            },
        )
        setup_solo = CameraSetupSpec(
            setup_id="SETUP_A",
            shot_scale="MS",
            framing_prompt_en="Medium framing near wooden doorway",
            focal_mm=50,
            primary_char_id="me_giong",
            visible_char_ids=["me_giong"],
        )
        setup_cu = CameraSetupSpec(
            setup_id="SETUP_CU",
            shot_scale="CU",
            framing_prompt_en="Close-up on Me Do near doorway",
            focal_mm=85,
            primary_char_id="me_giong",
            visible_char_ids=["me_giong"],
        )
        scene = SceneSpec(
            scene_id="sc_01",
            scene_index=1,
            setting_key="cottage_door",
            characters_present=["me_giong", "giong"],
            speaker_name="Me Do",
            floorplan=SceneFloorplan(
                axis_180_left_char_id="me_giong",
                axis_180_right_char_id="giong",
            ),
            camera_setups=[setup_solo, setup_cu],
            acting_beats=[
                ActingBeat(beat_id="b1", setup_id="SETUP_CU", beat_kind="dialogue", speaker_id="me_giong", speaker_name="Me Do", dialogue_text="Con về rồi đấy à."),
                ActingBeat(beat_id="b2", setup_id="SETUP_CU", beat_kind="dialogue", speaker_id="me_giong", speaker_name="Me Do", dialogue_text="Vào rửa tay đi con.", transition_kind=TransitionKind.SEAMLESS_CHAIN.value),
                ActingBeat(beat_id="b3", setup_id="SETUP_CU", beat_kind="dialogue", speaker_id="me_giong", speaker_name="Me Do", dialogue_text="Mẹ nướng khoai rồi.", transition_kind=TransitionKind.SEAMLESS_CHAIN.value),
                ActingBeat(beat_id="b4", setup_id="SETUP_CU", beat_kind="dialogue", speaker_id="me_giong", speaker_name="Me Do", dialogue_text="Ăn cho nóng.", transition_kind=TransitionKind.SEAMLESS_CHAIN.value),
            ],
        )

        director = shot_director.ShotDirector()
        solo_prompt = director.build_setup_keyframe_prompt(setup_solo, scene, bible=bible)
        self.assertIn("Solo Framing Lock", solo_prompt)
        self.assertIn("ONLY Me Do", solo_prompt)
        self.assertNotIn("Giong strictly on frame-right", solo_prompt)

        shots = director.split_scene_into_shots(scene, total_audio_sec=16.0, bible=bible)
        self.assertGreaterEqual(len(shots), 3)
        # Ensure we never have 2 consecutive SEAMLESS_CHAIN transitions on CU scale
        consec_cu_chains = 0
        max_consec = 0
        for sh in shots:
            if sh.transition_kind == TransitionKind.SEAMLESS_CHAIN.value:
                consec_cu_chains += 1
                max_consec = max(max_consec, consec_cu_chains)
            else:
                consec_cu_chains = 0
        self.assertLessEqual(max_consec, 1, f"CU seamless_chain streak exceeded 1: {[s.transition_kind for s in shots]}")

    def test_tc03_nano_banana_2x2_grid_prompt_and_slicer(self) -> None:
        prompt = shot_director.build_nano_banana_2x2_grid_prompt(
            "Rustic hearth at twilight",
            "@MeDo 34yo & @Giong8Tuoi 8yo",
        )
        self.assertNotIn("\u2014", prompt)
        self.assertTrue(prompt.rstrip().endswith("GENERATE THE STORYBOARD IMAGE NOW."))

        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            grid_src = td_p / "grid.png"
            im = Image.new("RGB", (1280, 720), (10, 20, 30))
            im.paste((200, 10, 10), (0, 0, 640, 360))
            im.paste((10, 200, 10), (640, 0, 1280, 360))
            im.paste((10, 10, 200), (0, 360, 640, 720))
            im.paste((200, 200, 10), (640, 360, 1280, 720))
            im.save(grid_src, format="PNG")

            panels = shot_director.slice_2x2_grid_panels(grid_src, td_p / "out", prefix="blk01")
            self.assertEqual(len(panels), 4)
            expected_colors = [(200, 10, 10), (10, 200, 10), (10, 10, 200), (200, 200, 10)]
            for pp, exp_rgb in zip(panels, expected_colors):
                self.assertTrue(pp.is_file())
                with Image.open(pp) as pim:
                    self.assertGreater(pim.size[0], 500)
                    self.assertGreater(pim.size[1], 300)
                    self.assertEqual(pim.getpixel((pim.size[0] // 2, pim.size[1] // 2)), exp_rgb)

    def test_tc04_insightface_catches_4_real_defect_screenshots_and_passes_clean(self) -> None:
        az = get_analyzer("D:/AI/MakingMovieData")
        if not az.is_ready():
            self.skipTest("InsightFace ONNX models not present on D:/AI/MakingMovieData/models/insightface")

        p_me = Path("D:/AI/MakingMovieData/thanh_giong_90m/characters/me_giong_portrait.png")
        p_tod = Path("D:/AI/MakingMovieData/thanh_giong_90m/characters/giong_giong_toddler_portrait.png")
        p_8yo = Path("D:/AI/MakingMovieData/thanh_giong_90m/characters/giong_giong_young_child_portrait.png")
        if not (p_me.is_file() and p_tod.is_file() and p_8yo.is_file()):
            self.skipTest("Character portrait references missing on D:/")

        art_dir = Path("C:/Users/games/.gemini/antigravity/brain/8b37afa3-c1d9-44d4-a768-12b4c7a91faa/.user_uploaded")
        defects = [
            (art_dir / "media_1796813475145_90634237.jpg", [{"handle": "@MeDo", "age_years": 34, "gender": "female", "portrait_path": str(p_me)}]),
            (art_dir / "media_1796813560400_0b5931b0.jpg", [{"handle": "@MeDo", "age_years": 34, "gender": "female", "portrait_path": str(p_me)}, {"handle": "@Giong3Tuoi", "age_years": 3, "gender": "male", "portrait_path": str(p_tod)}]),
            (art_dir / "media_1796813575655_316d3fcb.jpg", [{"handle": "@Giong8Tuoi", "age_years": 8, "gender": "male", "portrait_path": str(p_8yo)}]),
            (art_dir / "media_1796815155645_0d976959.jpg", [{"handle": "@MeDo", "age_years": 34, "gender": "female", "portrait_path": str(p_me)}, {"handle": "@Giong8Tuoi", "age_years": 8, "gender": "male", "portrait_path": str(p_8yo)}]),
        ]
        for img_p, exp_cast in defects:
            if not img_p.is_file():
                self.skipTest(f"Defect fixture not present: {img_p}")
            rep = audit_frame_identity(img_p, exp_cast, data_root="D:/AI/MakingMovieData")
            self.assertFalse(rep["passed"], f"Expected FAIL on defect screenshot {img_p.name}: {rep}")

        clean_a = Path("D:/AI/MakingMovieData/thanh_giong_90m/episodes/ep_001/keyframes/sc_03_SETUP_A_MOTHER_WAITING_DOORWAY_WS.png")
        clean_e = Path("D:/AI/MakingMovieData/thanh_giong_90m/episodes/ep_001/keyframes/sc_03_SETUP_E_HEARTH_STITCH_TWOSHOT_MS.png")
        if clean_a.is_file():
            rep_a = audit_frame_identity(clean_a, [{"handle": "@MeDo", "age_years": 34, "gender": "female", "portrait_path": str(p_me)}], data_root="D:/AI/MakingMovieData")
            self.assertTrue(rep_a["passed"], f"Expected PASS on {clean_a.name}: {rep_a}")
        if clean_e.is_file():
            rep_e = audit_frame_identity(
                clean_e,
                [
                    {"handle": "@MeDo", "age_years": 34, "gender": "female", "portrait_path": str(p_me)},
                    {"handle": "@Giong8Tuoi", "age_years": 8, "gender": "male", "portrait_path": str(p_8yo)},
                ],
                data_root="D:/AI/MakingMovieData",
            )
            self.assertTrue(rep_e["passed"], f"Expected PASS on {clean_e.name}: {rep_e}")

    def test_tc05_native_speech_energy_gate_config_and_latentsync_export(self) -> None:
        cfg = ProjectConfig(project_slug="tg_v54")
        self.assertEqual(cfg.audio_lipsync_strategy, "hybrid_native_first")
        self.assertTrue(cfg.enable_multi_angle_grid)
        self.assertTrue(cfg.enable_identity_qa_gate)
        self.assertEqual(cfg.target_multi_shot_sec, 8)
        cfg2 = ProjectConfig.from_dict(cfg.to_dict())
        self.assertEqual(cfg2.audio_lipsync_strategy, "hybrid_native_first")
        self.assertEqual(cfg2.target_multi_shot_sec, 8)

        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            silent_wav = td_p / "silent.wav"
            loud_wav = td_p / "speech.wav"
            subprocess.run([FFMPEG_BIN, "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "1.5", str(silent_wav)], capture_output=True, check=True)
            subprocess.run([FFMPEG_BIN, "-y", "-f", "lavfi", "-i", "sine=frequency=220:sample_rate=24000", "-filter:a", "volume=0.35", "-t", "1.5", str(loud_wav)], capture_output=True, check=True)

            e_sil = audio_engine.check_native_speech_energy(silent_wav)
            e_loud = audio_engine.check_native_speech_energy(loud_wav)
            self.assertFalse(e_sil["passed"])
            self.assertTrue(e_loud["passed"])

            from making_movie.models import ShotSpec

            spoken_sh = ShotSpec(shot_id="s1", scene_id="sc_01", spoken_in_flow_prompt=True)
            keep_loud, _ = _should_keep_native_flow_speech(spoken_sh, loud_wav, cfg)
            keep_sil, _ = _should_keep_native_flow_speech(spoken_sh, silent_wav, cfg)
            self.assertTrue(keep_loud)
            self.assertFalse(keep_sil)

            cfg_mt = ProjectConfig(project_slug="tg_v54", audio_lipsync_strategy="tts_plus_musetalk")
            keep_mt, _ = _should_keep_native_flow_speech(spoken_sh, loud_wav, cfg_mt)
            self.assertFalse(keep_mt)

            # Gemini Flash TTS cleanly returns None without API key
            with mock.patch.dict("os.environ", {}, clear=True):
                self.assertIsNone(audio_engine.synthesize_gemini_flash_tts("Xin chào", td_p / "g.wav", api_key=""))

            # LatentSync Kaggle batch export
            man = lip_sync_engine.export_latentsync_kaggle_batch([{"video_path": "a.mp4", "audio_path": "a.wav", "out_path": "o.mp4"}], td_p / "kaggle")
            self.assertTrue(man.is_file())
            self.assertTrue((td_p / "kaggle" / "run_kaggle_latentsync.py").is_file())

    def test_tc06_subtitles_and_repo_invariants(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            cues = [{"start": 0.5, "end": 2.5, "text": "Mẹ ăn cùng con đi mẹ."}]
            ass_1080 = subtitle_engine.write_ass(cues, td_p / "1080.ass", style_name=SubtitleStyleName.CINEMA_CLASSIC.value, width=1920, height=1080)
            ass_720 = subtitle_engine.write_ass(cues, td_p / "720.ass", style_name=SubtitleStyleName.CINEMA_CLASSIC.value, width=1280, height=720)
            t1080 = ass_1080.read_text(encoding="utf-8")
            t720 = ass_720.read_text(encoding="utf-8")
            self.assertIn("&H00FFFFFF,&H0089B4FA,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,4.0,2.0,2,", t1080)
            self.assertIn(",95,1\n", t1080)
            self.assertIn(",64,1\n", t720)

        # Invariants
        self.assertEqual(len(audio_engine.REGIONAL_VOICE_CATALOG), 22)
        self.assertEqual(len(TAB_NAMES), 6)
        parser = build_parser("vi")
        self.assertIsNotNone(parser)
        sub_actions = [a for a in parser._actions if hasattr(a, "choices") and isinstance(a.choices, dict)]
        self.assertTrue(sub_actions)
        self.assertEqual(len(sub_actions[0].choices), 13)
        # Ensure forbidden packages are not imported
        for banned in ("cv2", "scipy", "pytest", "gradio_client"):
            self.assertNotIn(banned, sys.modules)


if __name__ == "__main__":
    unittest.main()
