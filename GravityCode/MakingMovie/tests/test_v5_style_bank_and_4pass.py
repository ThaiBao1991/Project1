"""V5 M2 offline tests: 10-genre StyleBank, EMA winsorizing, 4-pass workflow, RMS breath snap, injury sanitization."""

from __future__ import annotations

import tempfile
import unittest
import wave
from pathlib import Path
from unittest import mock

import numpy as np

from making_movie import presets, ref_analyzer, shot_director, story_engine
from making_movie.models import (
    CharacterProfile,
    EpisodePlan,
    InjuryRecord,
    PhysicalStateConflictError,
    ProjectConfig,
    QuotaMode,
    RefAnalysisResult,
    SceneSpec,
    ShotSpec,
    ShotType,
    StoryMemory,
    WorldBible,
)


def _write_test_wav_with_pauses(
    out_wav: Path,
    *,
    sample_rate: int = 16000,
    segments: list[tuple[float, float]],
) -> Path:
    """Write a mono PCM-16 WAV where each segment is (duration_sec, amplitude_0_to_1)."""
    chunks: list[np.ndarray] = []
    t_offset = 0.0
    for dur_sec, amp in segments:
        n = max(1, int(round(dur_sec * sample_rate)))
        t = (np.arange(n, dtype=np.float64) + t_offset) / float(sample_rate)
        t_offset += n
        if amp <= 1e-4:
            sig = np.zeros(n, dtype=np.float64)
        else:
            sig = amp * np.sin(2.0 * np.pi * 220.0 * t)
        chunks.append(sig)
    full = np.concatenate(chunks)
    pcm16 = np.clip(np.rint(full * 32767.0), -32768, 32767).astype("<i2")
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm16.tobytes())
    return out_wav


class TestV5StyleBank(unittest.TestCase):
    def test_suggest_style_routes_across_all_10_builtin_presets(self) -> None:
        routed: set[str] = set()
        for genre_id, (_sub, c_shot, c_bri, c_sat, _c_warm) in ref_analyzer._GENRE_STYLE_CENTROIDS.items():
            suggested_genre, suggested_sub = ref_analyzer._suggest_style(
                c_bri,
                c_sat,
                c_shot,
                palette_hex=None,
            )
            self.assertEqual(suggested_genre, genre_id)
            self.assertTrue(suggested_sub)
            routed.add(suggested_genre)
        expected_10 = {p.preset_id for p in presets.BUILTIN_PRESETS.values()}
        self.assertEqual(routed, expected_10)
        self.assertEqual(len(routed), 10)

    def test_script_only_ingest_aspect_guard_ema_winsorizing_and_cache_hit(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            script_txt = data_root / "xianxia_script.txt"
            script_txt.write_text(
                "Linh Khí Thanh Vân Sơn: Lâm Hạo ngước nhìn trăng, vung kiếm khí!\n"
                "Lâm Hạo: Đạo hữu cẩn thận pháp bảo huyết ma!\n"
                "Tô Linh Nhi thì thầm nhẹ nhàng: Đêm nay bình minh sẽ lặng lẽ trở lại.",
                encoding="utf-8",
            )

            # 0-quota script-only ingest (no video needed)
            prof1 = ref_analyzer.ingest_script_to_style_bank(
                script_txt,
                "xianxia_custom_style",
                data_root=data_root,
                aspect_ratio="16:9",
            )
            self.assertEqual(prof1.sample_count, 1)
            self.assertEqual(prof1.aspect_ratio, "16:9")
            self.assertEqual(prof1.genre_preset_id, "xianxia_3d_cg")
            self.assertGreater(len(prof1.camera_grammar_tokens), 0)

            # Cache-first resolve_style_profile MUST skip analyze_reference_video on cache hit
            with mock.patch.object(
                ref_analyzer,
                "analyze_reference_video",
                side_effect=AssertionError("analyze_reference_video should not be called on cache hit"),
            ):
                cached = presets.resolve_style_profile(
                    "xianxia_custom_style",
                    ref_video=data_root / "missing.mp4",
                    data_root=data_root,
                )
            self.assertEqual(cached.video_type, "xianxia_custom_style")
            self.assertEqual(cached.sample_count, 1)

            # Aspect-ratio conflict guard (9:16 video onto 16:9 profile)
            portrait_ref = RefAnalysisResult(
                source_path=str(data_root / "shorts.mp4"),
                width=720,
                height=1280,
                avg_shot_sec=4.0,
                avg_brightness=0.36,
                avg_saturation=0.50,
                dominant_palette_hex=["#1d2d44", "#f0a500"],
            )
            with self.assertRaises(ValueError):
                ref_analyzer.ingest_reference_to_style_bank(
                    portrait_ref,
                    video_type="xianxia_custom_style",
                    data_root=data_root,
                )

            # auto_branch=True branches cleanly to <type>__9x16 without disturbing original 16:9
            branched = ref_analyzer.ingest_reference_to_style_bank(
                portrait_ref,
                video_type="xianxia_custom_style",
                data_root=data_root,
                auto_branch=True,
            )
            self.assertEqual(branched.video_type, "xianxia_custom_style__9x16")
            self.assertEqual(branched.aspect_ratio, "9:16")

            # allow_aspect_override=True overrides in place
            overridden = ref_analyzer.ingest_reference_to_style_bank(
                portrait_ref,
                video_type="xianxia_custom_style",
                data_root=data_root,
                allow_aspect_override=True,
            )
            self.assertEqual(overridden.aspect_ratio, "9:16")

            # Bounded EMA outlier winsorizing when sample_count >= 3
            # Ingest 2 more normal 16:9 samples at 4.0s -> sample_count reaches 3
            landscape_ref = RefAnalysisResult(
                source_path=str(data_root / "norm.mp4"),
                width=1280,
                height=720,
                avg_shot_sec=4.0,
                avg_brightness=0.35,
                avg_saturation=0.50,
                dominant_palette_hex=["#1d2d44"],
            )
            ref_analyzer.ingest_reference_to_style_bank(
                landscape_ref,
                video_type="ema_test_type",
                data_root=data_root,
            )
            ref_analyzer.ingest_reference_to_style_bank(
                landscape_ref,
                video_type="ema_test_type",
                data_root=data_root,
            )
            p3 = ref_analyzer.ingest_reference_to_style_bank(
                landscape_ref,
                video_type="ema_test_type",
                data_root=data_root,
            )
            self.assertEqual(p3.sample_count, 3)
            old_avg = p3.avg_cut_interval_sec
            # Outlier 15.0s -> winsorized to <= 2.5 * old_avg (= 10.0s) and EMA alpha <= 0.25
            outlier_ref = RefAnalysisResult(
                source_path=str(data_root / "outlier.mp4"),
                width=1280,
                height=720,
                avg_shot_sec=15.0,
                avg_brightness=0.35,
                avg_saturation=0.50,
                dominant_palette_hex=["#1d2d44"],
            )
            p4 = ref_analyzer.ingest_reference_to_style_bank(
                outlier_ref,
                video_type="ema_test_type",
                data_root=data_root,
            )
            self.assertEqual(p4.sample_count, 4)
            alpha = min(0.30, 1.0 / 4.0)
            expected_winsorized = min(15.0, 2.5 * old_avg)
            expected_avg = (1.0 - alpha) * old_avg + alpha * expected_winsorized
            self.assertAlmostEqual(p4.avg_cut_interval_sec, round(expected_avg, 3), places=2)
            self.assertLess(p4.avg_cut_interval_sec, 6.0)


class TestV5FourPassAndShotDirector(unittest.TestCase):
    def test_four_pass_workflow_zero_quota_and_mocked_hybrid_with_lock_gates(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg_zero = ProjectConfig(
                project_slug="pass4_zero",
                title="Thanh Vân Chí",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            _, bible, memory = story_engine.init_project(cfg_zero)
            ep_dir = story_engine.episode_dir(cfg_zero, 1)

            # zero_quota MUST NEVER call SmartAIRouter.generate
            fake_router = mock.MagicMock()
            fake_router.generate.side_effect = AssertionError("SmartAIRouter.generate called in zero_quota!")

            plan = story_engine.run_pass1_beat_sheet(
                cfg_zero,
                bible,
                memory,
                "Lâm Hạo bước vào Thanh Vân Sơn tầm đạo.",
                episode_num=1,
                target_runtime_sec=40.0,
                router=fake_router,
            )
            self.assertEqual(plan.workflow_stage, "pass1_draft")
            self.assertTrue((ep_dir / "draft_pass1_beats.json").is_file())
            self.assertTrue((ep_dir / "storyboard.json").is_file())
            fake_router.generate.assert_not_called()

            # Pass 2-3 must fail while Pass 1 is still draft
            with self.assertRaises(RuntimeError):
                story_engine.run_pass2_3_staging_and_dialogue(cfg_zero, bible, memory, plan, router=fake_router)

            # Lock Pass 1 -> run Pass 2-3
            story_engine.lock_workflow_stage(plan, "pass1_locked", ep_dir_path=ep_dir)
            self.assertEqual(plan.workflow_stage, "pass1_locked")

            # Locked Pass 1 refuses overwrite unless force=True
            with self.assertRaises(RuntimeError):
                story_engine.run_pass1_beat_sheet(cfg_zero, bible, memory, "Overwrite", episode_num=1)

            plan = story_engine.run_pass2_3_staging_and_dialogue(
                cfg_zero, bible, memory, plan, router=fake_router
            )
            self.assertEqual(plan.workflow_stage, "pass2_3_draft")
            self.assertTrue((ep_dir / "draft_pass23_scenes.json").is_file())
            fake_router.generate.assert_not_called()

            # Pass 4 must fail while Pass 2-3 is still draft
            director = shot_director.ShotDirector()
            with self.assertRaises(RuntimeError):
                director.run_pass4_segmentation(plan, bible=bible, memory=memory)

            story_engine.lock_workflow_stage(plan, "pass2_3_locked", ep_dir_path=ep_dir)
            plan = director.run_pass4_segmentation(plan, bible=bible, memory=memory, lock=True)
            self.assertEqual(plan.workflow_stage, "pass4_locked")
            self.assertTrue(all(len(sc.shots) >= 1 for sc in plan.scenes))

            # force=True allows overwriting locked Pass 1
            forced = story_engine.run_pass1_beat_sheet(
                cfg_zero, bible, memory, "Kịch bản mới ghi đè", episode_num=1, target_runtime_sec=24.0, force=True
            )
            self.assertEqual(forced.workflow_stage, "pass1_draft")

            # Mocked hybrid_quota exercises router.generate in Pass 1 and Pass 2-3
            cfg_hyb = ProjectConfig(
                project_slug="pass4_hybrid",
                title="Hybrid Series",
                genre_id="urban_modern",
                data_root=str(data_root),
                quota_mode=QuotaMode.HYBRID_QUOTA.value,
            )
            _, hbible, hmem = story_engine.init_project(cfg_hyb)
            h_router = mock.MagicMock()
            h_router.generate.side_effect = [
                {
                    "ok": True,
                    "text": (
                        '{"title": "Tập 1: Đêm Đô Thị", "synopsis": "Mở màn bí ẩn", "beats": ['
                        '{"beat_type": "hook", "setting_key": "skyline_rooftop", "summary_vi": "Đêm mưa trên sân thượng.", "scene_tier": "TIER_B"},'
                        '{"beat_type": "climax", "setting_key": "corporate_boardroom", "summary_vi": "Đối chất tại phòng họp.", "scene_tier": "TIER_S"}'
                        "]}"
                    ),
                },
                {
                    "ok": True,
                    "text": (
                        '{"lines": ['
                        '{"scene_id": "scene_001", "narration_text": "Mưa lạnh rơi trên kính cao ốc, ánh đèn neon hắt xuống sân thượng."},'
                        '{"scene_id": "scene_002", "narration_text": "Hồ sơ mật được đặt lên bàn họp giữa sự im lặng nghẹt thở."}'
                        "]}"
                    ),
                },
            ]
            hplan = story_engine.run_pass1_beat_sheet(
                cfg_hyb, hbible, hmem, "Truy tìm dữ liệu mật.", episode_num=1, target_runtime_sec=20.0, router=h_router
            )
            story_engine.lock_workflow_stage(hplan, "pass1_locked")
            hplan = story_engine.run_pass2_3_staging_and_dialogue(
                cfg_hyb, hbible, hmem, hplan, router=h_router
            )
            self.assertEqual(h_router.generate.call_count, 2)
            self.assertIn("Mưa lạnh", hplan.scenes[0].narration_text)

    def test_smooth_stitch_env_to_cast_reset_rms_breath_snap_and_injury_sanitization(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            wav_path = _write_test_wav_with_pauses(
                tmp / "speech.wav",
                sample_rate=16000,
                segments=[
                    (3.60, 0.35),
                    (0.40, 0.0),   # silence window around 3600..4000ms (midpoint 3800ms)
                    (3.50, 0.35),
                    (0.40, 0.0),   # silence window around 7500..7900ms (midpoint 7700ms)
                    (3.50, 0.35),
                    (0.40, 0.0),
                    (3.20, 0.35),
                ],
            )
            windows = shot_director.find_silence_breath_windows(wav_path, silence_floor_dbfs=-38.0, min_pause_ms=180)
            self.assertGreaterEqual(len(windows), 2)
            self.assertTrue(any(3500 <= s <= 3700 and 3900 <= e <= 4100 for s, e in windows))

            # Env -> Foreground Cast scene transition sets scene_cut_reset=True & chain_from_prev_last_frame=False
            prev_env_shot = ShotSpec(
                shot_id="scene_001_shot_02",
                scene_id="scene_001",
                shot_index=2,
                shot_type=ShotType.ENVIRONMENT_DYNAMIC.value,
                characters_present=[],
                speaker_name="Narrator",
            )
            cast_scene = SceneSpec(
                scene_id="scene_002",
                scene_index=2,
                setting_key="ancestral_hall",
                speaker_role="MaleLead",
                speaker_name="Lâm Hạo",
                characters_present=["lam_hao"],
                narration_text="Lâm Hạo bước vào đại điện. Chàng dừng bước quan sát xung quanh. Ánh mắt sắc bén quét qua từng trụ đá.",
                subtitle_text="Lâm Hạo bước vào đại điện. Chàng dừng bước quan sát xung quanh. Ánh mắt sắc bén quét qua từng trụ đá.",
            )
            director = shot_director.ShotDirector()
            shots = director.split_scene_into_shots(
                cast_scene,
                15.0,
                audio_path=wav_path,
                prev_scene_last_shot=prev_env_shot,
                prefer_chain=True,
            )
            self.assertGreaterEqual(len(shots), 3)
            self.assertTrue(shots[0].scene_cut_reset)
            self.assertFalse(shots[0].chain_from_prev_last_frame)
            self.assertEqual(shots[0].overlap_pad_ms, 0)
            # Chained FIRST_LAST_CHAIN shot carries motion_bridge_cue and overlap_pad_ms > 0
            chained_shots = [sh for sh in shots if sh.chain_from_prev_last_frame]
            self.assertGreaterEqual(len(chained_shots), 1)
            self.assertFalse(chained_shots[0].scene_cut_reset)
            self.assertTrue(chained_shots[0].motion_bridge_cue)
            self.assertGreater(chained_shots[0].overlap_pad_ms, 0)
            # First cut snaps near the 3.80s breath silence midpoint (within [3.4s, 4.2s])
            self.assertGreaterEqual(shots[0].duration_sec, 3.4)
            self.assertLessEqual(shots[0].duration_sec, 4.2)

            # Injury sanitization: severed right_arm
            severed_right = InjuryRecord(
                state_id="inj_right_arm",
                character_id="lam_hao",
                limb_or_region="right_arm",
                condition="severed",
                effective_from_tick=10,
                visual_prompt_override_en="empty pinned right sleeve, single left arm",
                forbidden_contradictions=["right hand holds sword"],
            )
            sanitized = shot_director.sanitize_prompt_for_injuries(
                "glowing cyan spirit aura around right hand, gripping weapon and picks up fallen sword, claps hands, chắp tay",
                [severed_right],
                strict=False,
            )
            self.assertNotIn("around right hand", sanitized.lower())
            self.assertIn("subtle spirit aura around torso", sanitized.lower())
            self.assertIn("remaining left hand", sanitized.lower())
            self.assertIn("bàn tay trái còn lại", sanitized.lower())
            self.assertNotIn("claps hands", sanitized.lower())

            # Strict mode raises PhysicalStateConflictError on bimanual verbs
            with self.assertRaises(PhysicalStateConflictError):
                shot_director.sanitize_prompt_for_injuries(
                    "wields twin daggers in combat",
                    [severed_right],
                    strict=True,
                )

    def test_forced_pass1_restart_clears_stale_pass23_and_multichar_injury_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="gate2_shard1_reg",
                title="Gate 2 Shard 1 Regression",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            _, bible, memory = story_engine.init_project(cfg)
            ep_dir = story_engine.episode_dir(cfg, 1)

            # 1. Forced Pass 1 restart after Pass 2-3 must not be shadowed by stale draft_pass23_scenes.json
            p1 = story_engine.run_pass1_beat_sheet(
                cfg, bible, memory, "Khởi đầu tập 1.", episode_num=1, target_runtime_sec=24.0
            )
            story_engine.lock_workflow_stage(p1, "pass1_locked", ep_dir_path=ep_dir)
            p23 = story_engine.run_pass2_3_staging_and_dialogue(cfg, bible, memory, p1)
            self.assertEqual(p23.workflow_stage, "pass2_3_draft")
            self.assertTrue((ep_dir / "draft_pass23_scenes.json").is_file())

            restarted = story_engine.run_pass1_beat_sheet(
                cfg, bible, memory, "Viết lại từ đầu Pass 1.", episode_num=1, target_runtime_sec=24.0, force=True
            )
            self.assertEqual(restarted.workflow_stage, "pass1_draft")
            loaded = story_engine.load_workflow_plan(ep_dir)
            self.assertEqual(loaded.workflow_stage, "pass1_draft")
            story_engine.lock_workflow_stage(loaded, "pass1_locked", ep_dir_path=ep_dir)
            self.assertEqual(story_engine.load_workflow_plan(ep_dir).workflow_stage, "pass1_locked")

            # 2. Multi-character build_shot_video_prompt must NOT leak lam_hao's severed right_arm onto healthy co-star to_linh_nhi
            bible.characters["lam_hao"] = CharacterProfile(
                char_id="lam_hao",
                name="Lâm Hạo",
                appearance_locked="young male swordsman",
            )
            bible.characters["to_linh_nhi"] = CharacterProfile(
                char_id="to_linh_nhi",
                name="Tô Linh Nhi",
                appearance_locked="agile female cultivator",
                visual_dna_en={"weapon_artifact": "twin translucent spirit-jade daggers"},
            )
            memory.physical_states["lam_hao"] = [
                InjuryRecord(
                    state_id="inj_lam_right",
                    character_id="lam_hao",
                    limb_or_region="right_arm",
                    condition="severed",
                    effective_from_tick=5,
                    visual_prompt_override_en="empty pinned right sleeve",
                )
            ]
            scene = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                speaker_name="Tô Linh Nhi",
                characters_present=["lam_hao", "to_linh_nhi"],
                timeline_tick=20,
                visual_prompt="Tô Linh Nhi wields twin daggers beside Lâm Hạo",
            )
            shot = ShotSpec(
                shot_id="scene_001_shot_01",
                scene_id="scene_001",
                shot_index=1,
                shot_type=ShotType.CHARACTER_ACTION.value,
                speaker_name="Tô Linh Nhi",
                characters_present=["lam_hao", "to_linh_nhi"],
                actor_motion_prompt="Tô Linh Nhi wields twin daggers in a sharp defensive arc",
            )
            director = shot_director.ShotDirector()
            prompt_out = director.build_shot_video_prompt(
                shot,
                scene,
                bible=bible,
                memory=memory,
                effective_tick=20,
                strict_physical_state=True,
            )
            self.assertIn("twin", prompt_out.lower())
            self.assertIn("empty pinned right sleeve", prompt_out.lower())

            # 3. sanitize_prompt_for_injuries rewrites "right hand holds" cleanly in non-strict mode
            rewritten = shot_director.sanitize_prompt_for_injuries(
                "Her right hand holds the jade sword.",
                memory.physical_states["lam_hao"],
                strict=False,
            )
            self.assertNotIn("right hand holds", rewritten.lower())
            self.assertIn("remaining left hand", rewritten.lower())


if __name__ == "__main__":
    unittest.main()
