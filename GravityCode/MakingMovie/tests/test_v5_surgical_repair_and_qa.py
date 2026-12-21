"""V5 M4a offline tests: boundary QA, 3-frame contact sheet, shot subtitles ripple, surgical repair_shot, pre-QA credit accounting, and flashback-safe InjuryRecord."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import time
import unittest
import wave
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import (
    audio_engine,
    flow_account_ledger,
    render_pipeline,
    story_engine,
    subtitle_engine,
    video_motion_router,
    visual_qa_gate,
)
from making_movie.models import (
    EpisodePlan,
    InjuryRecord,
    PhysicalStateConflictError,
    ProjectConfig,
    QuotaMode,
    ResolutionProfile,
    SceneSpec,
    ShotSpec,
    StoryMemory,
    WorldBible,
    read_json,
)


def _make_sample_mp4(out_mp4: Path, *, width: int = 640, height: int = 360, fps: int = 12, duration_sec: float = 1.0, phase: float = 0.0, hue: tuple[int, int, int] = (70, 120, 180)) -> Path:
    """Create a rich, non-rigid animated MP4 passing check_video_segment_quality + check_non_rigid_video_motion."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    n_frames = max(6, int(round(duration_sec * fps)))
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    rng = np.random.default_rng(777)
    fine_tex = rng.normal(0.0, 14.0, size=(height, width)).astype(np.float32)

    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{width}x{height}",
        "-r",
        str(fps),
        "-i",
        "pipe:0",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for i in range(n_frames):
            t = phase + (i / float(max(1, n_frames - 1))) * 2.0 * np.pi
            cx = 0.5 + 0.18 * np.sin(t)
            cy = 0.5 + 0.15 * np.cos(t)
            blob = np.exp(-(((xs - cx) ** 2) / 0.08 + ((ys - cy) ** 2) / 0.08))
            folds = np.tanh(16.0 * np.sin(xs * 95.0 + ys * 72.0 + t * 2.2)) * blob
            wave_p = 0.5 + 0.5 * np.sin(xs * 24.0 + ys * 18.0 + t * 1.8)
            r = np.clip(hue[0] + 85.0 * folds + 45.0 * wave_p + fine_tex, 0, 255).astype(np.uint8)
            g = np.clip(hue[1] + 75.0 * folds + 40.0 * (1.0 - wave_p) + fine_tex, 0, 255).astype(np.uint8)
            b = np.clip(hue[2] + 80.0 * folds + 35.0 * wave_p + fine_tex, 0, 255).astype(np.uint8)
            frame = np.stack([r, g, b], axis=-1)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        stderr = proc.stderr.read() if proc.stderr else b""
        rc = proc.wait(timeout=30)
        if rc != 0:
            raise RuntimeError(f"FFmpeg sample generation failed: {stderr.decode('utf-8', 'replace')}")
    finally:
        if proc.stdout is not None:
            proc.stdout.close()
        if proc.stderr is not None:
            proc.stderr.close()
        if proc.poll() is None:
            proc.kill()
    return out_mp4


def _make_voice_wav(out_wav: Path, *, duration_sec: float = 2.0, sample_rate: int = 22050) -> Path:
    n = max(100, int(round(duration_sec * sample_rate)))
    t = np.arange(n, dtype=np.float32) / float(sample_rate)
    tone = (0.35 * np.sin(2.0 * np.pi * 240.0 * t)).astype(np.float32)
    return audio_engine._write_pcm16_stereo_wav(out_wav, tone, tone, sample_rate=sample_rate)


class TestV5VisualQAGateAndSubtitles(unittest.TestCase):
    def test_boundary_continuity_contact_sheet_and_3layer_anatomy(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            # Identical / near-identical frames pass continuity
            xs = np.linspace(0, 255, 160, dtype=np.uint8)[None, :]
            ys = np.linspace(0, 180, 90, dtype=np.uint8)[:, None]
            arr_a = np.stack([xs.repeat(90, axis=0), ys.repeat(160, axis=1), np.full((90, 160), 90, dtype=np.uint8)], axis=-1)
            arr_b_close = np.clip(arr_a.astype(np.int16) + 3, 0, 255).astype(np.uint8)
            arr_c_mismatch = np.full((90, 160, 3), 240, dtype=np.uint8)
            arr_c_mismatch[:, :, 2] = 10

            im_a = Image.fromarray(arr_a, mode="RGB")
            im_b = Image.fromarray(arr_b_close, mode="RGB")
            im_c = Image.fromarray(arr_c_mismatch, mode="RGB")

            ok_res = visual_qa_gate.compute_boundary_continuity(im_a, im_b)
            self.assertTrue(ok_res["passed"])
            self.assertGreaterEqual(ok_res["hist_cosine"], 0.88)
            self.assertLessEqual(ok_res["luma_mad"], 18.0 / 255.0)

            bad_res = visual_qa_gate.compute_boundary_continuity(im_a, im_c)
            self.assertFalse(bad_res["passed"])

            # 3-frame contact sheet <= 250 KB + check_anatomy_3layer
            clip = render_pipeline._render_nonrigid_mock_clip(
                tmp / "shot_01.mp4", width=640, height=360, fps=12, duration_sec=1.0
            )
            sheet = visual_qa_gate.build_3frame_contact_sheet(clip, tmp / "sheet.jpg", max_bytes=250 * 1024)
            self.assertTrue(sheet.is_file())
            self.assertLessEqual(sheet.stat().st_size, 250 * 1024)

            # zero_quota must NOT call VLM router
            mock_router = mock.MagicMock()
            qa_zero = visual_qa_gate.check_anatomy_3layer(
                clip,
                shot_prompt="Lâm Hạo holds sword using remaining left hand, five-fingered natural hands, accurate human limb count",
                quota_mode="zero_quota",
                router=mock_router,
            )
            self.assertTrue(qa_zero["ok"])
            self.assertTrue(qa_zero["layer1_ok"])
            self.assertTrue(qa_zero["layer2_ok"])
            self.assertEqual(qa_zero["layer3_method"], "human_contact_sheet")
            mock_router.generate.assert_not_called()

            # hybrid_quota with VLM returning defect rejects cleanly
            mock_router.generate_vision.return_value = {"ok": False, "defect_reason": "anatomy_hands"}
            qa_hyb = visual_qa_gate.check_anatomy_3layer(
                clip,
                shot_prompt="Lâm Hạo holds sword, five-fingered natural hands",
                quota_mode="hybrid_quota",
                router=mock_router,
            )
            self.assertFalse(qa_hyb["ok"])
            self.assertEqual(qa_hyb["defect_reason"], "anatomy_hands")
            self.assertEqual(qa_hyb["layer3_method"], "cloud_vlm_contact_sheet")

    def test_shot_subtitle_cues_and_ripple_from_shot(self) -> None:
        sc1 = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            speaker_name="Lâm Hạo",
            narration_text="Câu một mở đầu. Câu hai tiếp nối.",
            subtitle_text="Câu một mở đầu. Câu hai tiếp nối.",
            shots=[
                ShotSpec(shot_id="scene_001_shot_01", scene_id="scene_001", shot_index=1, duration_sec=2.0),
                ShotSpec(shot_id="scene_001_shot_02", scene_id="scene_001", shot_index=2, duration_sec=2.0),
            ],
        )
        sc2 = SceneSpec(
            scene_id="scene_002",
            scene_index=2,
            speaker_name="Tô Linh Nhi",
            narration_text="Câu ba ở cảnh hai.",
            subtitle_text="Câu ba ở cảnh hai.",
            shots=[
                ShotSpec(shot_id="scene_002_shot_01", scene_id="scene_002", shot_index=1, duration_sec=2.0),
            ],
        )
        cues = subtitle_engine.build_shot_subtitle_cues([sc1, sc2], [4.0, 2.0])
        self.assertGreaterEqual(len(cues), 3)
        cue_obj = subtitle_engine.ShotSubtitleCue.from_dict(cues[0])
        self.assertEqual(cue_obj.shot_id, "scene_001_shot_01")

        # Ripple +500ms on scene_001_shot_02 -> shot_01 pinned, shot_02 end +0.5s, scene_002_shot_01 shifted +0.5s
        orig_snapshot = [dict(c) for c in cues]
        rippled = subtitle_engine.ripple_from_shot(cues, "scene_001_shot_02", 500)
        self.assertEqual(cues, orig_snapshot)  # inputs not mutated

        before = [c for c in rippled if c["shot_id"] == "scene_001_shot_01"]
        target = [c for c in rippled if c["shot_id"] == "scene_001_shot_02"]
        after = [c for c in rippled if c["shot_id"] == "scene_002_shot_01"]

        orig_before = [c for c in orig_snapshot if c["shot_id"] == "scene_001_shot_01"]
        orig_target = [c for c in orig_snapshot if c["shot_id"] == "scene_001_shot_02"]
        orig_after = [c for c in orig_snapshot if c["shot_id"] == "scene_002_shot_01"]

        self.assertEqual(before[0]["start"], orig_before[0]["start"])
        self.assertEqual(before[-1]["end"], orig_before[-1]["end"])
        self.assertEqual(target[0]["start"], orig_target[0]["start"])
        self.assertAlmostEqual(target[-1]["end"], orig_target[-1]["end"] + 0.5, places=3)
        self.assertAlmostEqual(after[0]["start"], orig_after[0]["start"] + 0.5, places=3)
        self.assertAlmostEqual(after[-1]["end"], orig_after[-1]["end"] + 0.5, places=3)


class TestV5RenderPipelineSurgicalRepairAndFlashback(unittest.TestCase):
    def test_lru_lock_gate_and_pre_qa_per_attempt_credit_deduction(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="lru_gate_proj",
                title="LRU & Lock Gate",
                data_root=str(data_root),
                resolution_profile=ResolutionProfile.P720_30.value,
                min_free_gib=0.05,
            )
            _, bible, memory = story_engine.init_project(cfg)
            proj_dir = data_root / "lru_gate_proj"

            # manage_normalized_shots_lru evicts oldest .mp4 outside protected_paths
            norm_dir = proj_dir / "episodes" / "ep_001" / "normalized_shots"
            norm_dir.mkdir(parents=True, exist_ok=True)
            f1 = norm_dir / "s1.mp4"
            f2 = norm_dir / "s2.mp4"
            f3 = norm_dir / "s3.mp4"
            f1.write_bytes(b"A" * 600)
            time.sleep(0.02)
            f2.write_bytes(b"B" * 600)
            time.sleep(0.02)
            f3.write_bytes(b"C" * 600)

            evicted = render_pipeline.manage_normalized_shots_lru(
                proj_dir, max_bytes=1200, protected_paths={f1}
            )
            self.assertTrue(f1.exists())  # protected
            self.assertFalse(f2.exists())  # oldest unprotected evicted
            self.assertTrue(f3.exists())
            self.assertIn(f2, evicted)

            # Draft lock gate blocks render_episode unless force=True
            draft_plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Draft Ep",
                workflow_stage="pass4_draft",
                scenes=[SceneSpec(scene_id="scene_001", scene_index=1, narration_text="Test.")],
            )
            with self.assertRaises(RuntimeError):
                render_pipeline.render_episode(cfg, bible, draft_plan, memory=memory)

            # Per-attempt pre-QA deduct_credits on repair_shot failover:
            # Attempt 1 harvests Flow (deducts acc_1) then fails QA -> Attempt 2 harvests Flow (deducts acc_2) and passes!
            ledger = flow_account_ledger.FlowAccountLedger(data_root)
            ledger.register_account("slot_1", 0, tier="ultra", remaining_credits=100, credit_ceiling=25000)
            ledger.register_account("slot_1", 1, tier="ultra", remaining_credits=100, credit_ceiling=25000)

            ep_dir = story_engine.episode_dir(cfg, 1)
            shots_dir = ep_dir / "shots"
            norm_shots_dir = ep_dir / "normalized_shots"
            audio_dir = ep_dir / "audio"
            sub_dir = ep_dir / "subtitles"
            for d in (shots_dir, norm_shots_dir, audio_dir, sub_dir):
                d.mkdir(parents=True, exist_ok=True)

            sample_mp4 = _make_sample_mp4(shots_dir / "scene_001_shot_01.mp4", duration_sec=0.8)
            shutil.copy2(sample_mp4, norm_shots_dir / "scene_001_shot_01.mp4")
            _make_voice_wav(audio_dir / "scene_001_voice.wav", duration_sec=0.8)

            ep_plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Credit Test Ep",
                workflow_stage="pass4_locked",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        narration_text="Câu thử nghiệm.",
                        subtitle_text="Câu thử nghiệm.",
                        shots=[
                            ShotSpec(
                                shot_id="scene_001_shot_01",
                                scene_id="scene_001",
                                shot_index=1,
                                duration_sec=0.8,
                                audio_slice_start=0.0,
                                audio_slice_end=0.8,
                                chain_from_prev_last_frame=False,
                            )
                        ],
                    )
                ],
            )
            story_engine.save_storyboard(ep_plan, ep_dir / "storyboard.json")

            fake_bridge = mock.MagicMock()
            fake_bridge.is_running = True
            fake_bridge.healthy_slots.return_value = ["slot_1"]
            fake_bridge.slot_authuser.return_value = 0

            attempt_calls: list[str] = []

            def _mock_resolve_failover(shot, cfg_arg, bible_arg, out_dir, **kwargs):
                acc_id = kwargs.get("account_id", "")
                attempt_calls.append(acc_id)
                on_harv = kwargs.get("on_flow_harvested")
                clip = Path(out_dir) / f"{shot.shot_id}_attempt_{len(attempt_calls)}.mp4"
                shutil.copy2(sample_mp4, clip)
                if callable(on_harv):
                    on_harv("tier2_flow_studio", clip)
                if len(attempt_calls) == 1:
                    raise visual_qa_gate.VisualQualityError("qa_reject_attempt_1", reason="watermark_detected")
                return "tier2_flow_studio", clip

            # Seed pre-existing Mode A artifacts so repair_shot stays fast
            audio_engine.synthesize_procedural_bgm("xianxia_epic", 2.0, audio_dir / "bgm_ep_001.wav")
            audio_engine.build_episode_audio_mix(
                [(audio_dir / "scene_001_voice.wav", 0.8, 0.8, [])],
                audio_dir / "bgm_ep_001.wav",
                audio_dir / "ep_001_mix.m4a",
                sfx_dir=audio_dir / "sfx",
            )
            cues = subtitle_engine.build_shot_subtitle_cues(ep_plan.scenes, [0.8])
            subtitle_engine.write_srt(cues, sub_dir / "Episode_001.srt")
            subtitle_engine.write_ass(cues, sub_dir / "Episode_001.ass")

            with (
                mock.patch.object(video_motion_router, "resolve_shot_video", side_effect=_mock_resolve_failover),
                mock.patch("making_movie.flow_browser_launcher.switch_slot_account", return_value=None),
                mock.patch.object(visual_qa_gate, "check_video_segment_quality", return_value={}),
                mock.patch.object(visual_qa_gate, "check_non_rigid_video_motion", return_value={}),
            ):
                render_pipeline.repair_shot(
                    cfg,
                    bible,
                    1,
                    "scene_001_shot_01",
                    memory=memory,
                    flow_bridge=fake_bridge,
                    prefer_nvenc=False,
                    enforce_qa=True,
                )

            self.assertEqual(len(attempt_calls), 2)
            self.assertNotEqual(attempt_calls[0], attempt_calls[1])
            # Reload ledger from disk; both attempt 1 and attempt 2 deducted credits pre-QA on their respective accounts
            ledger.reload()
            a0 = ledger.get_account("slot_1:u0")
            a1 = ledger.get_account("slot_1:u1")
            expected_cost = ledger.estimated_shot_cost(cfg.flow_model_mode, 0.8, "ultra")
            self.assertEqual(a0.remaining_credits, 100 - expected_cost)
            self.assertEqual(a1.remaining_credits, 100 - expected_cost)

    def test_repair_shot_mode_a_mode_b_idempotency_max_hops_and_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="repair_v5_proj",
                title="Surgical Repair V5",
                data_root=str(data_root),
                resolution_profile=ResolutionProfile.P720_30.value,
                burn_subtitles=True,
                preserve_raw_flow_audio=True,
                min_free_gib=0.05,
            )
            _, bible, memory = story_engine.init_project(cfg)
            ep_dir = story_engine.episode_dir(cfg, 1)
            shots_dir = ep_dir / "shots"
            norm_dir = ep_dir / "normalized_shots"
            audio_dir = ep_dir / "audio"
            sub_dir = ep_dir / "subtitles"
            for d in (shots_dir, norm_dir, audio_dir, sub_dir):
                d.mkdir(parents=True, exist_ok=True)

            # Build 4 chained shots across 1 scene (0.6s each = 18 frames @ 30fps, using 320x180 canonical segments)
            # Mock get_resolution_dims to 320x180@12fps inside render_pipeline for ultra-fast real FFmpeg stitching
            fps = 12
            dur = 0.75  # 9 frames @ 12fps
            shot_ids = [f"scene_001_shot_{i:02d}" for i in range(1, 5)]
            hues = [(60, 110, 180), (65, 115, 175), (70, 120, 170), (75, 125, 165)]
            for sid, hue in zip(shot_ids, hues):
                mp4 = _make_sample_mp4(shots_dir / f"{sid}.mp4", width=320, height=180, fps=fps, duration_sec=dur, hue=hue)
                shutil.copy2(mp4, norm_dir / f"{sid}.mp4")

            immutable_voice = _make_voice_wav(audio_dir / "scene_001_voice.wav", duration_sec=3.0)
            shots = [
                ShotSpec(
                    shot_id=sid,
                    scene_id="scene_001",
                    shot_index=i,
                    duration_sec=dur,
                    audio_slice_start=(i - 1) * dur,
                    audio_slice_end=i * dur,
                    chain_from_prev_last_frame=(i > 1),
                    scene_cut_reset=(i == 1),
                    visual_asset_path=str(shots_dir / f"{sid}.mp4"),
                )
                for i, sid in enumerate(shot_ids, start=1)
            ]
            scene = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                speaker_name="Lâm Hạo",
                narration_text="Câu một mở đầu. Câu hai đối diện. Câu ba xuất chiêu. Câu bốn kết thúc.",
                subtitle_text="Câu một mở đầu. Câu hai đối diện. Câu ba xuất chiêu. Câu bốn kết thúc.",
                shots=shots,
                measured_audio_sec=3.0,
            )
            plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Repair V5 Ep",
                workflow_stage="pass4_locked",
                scenes=[scene],
            )
            story_engine.save_storyboard(plan, ep_dir / "storyboard.json")

            audio_engine.synthesize_procedural_bgm("xianxia_epic", 4.0, audio_dir / "bgm_ep_001.wav")
            audio_engine.build_episode_audio_mix(
                [(immutable_voice, 3.0, 3.0, [])],
                audio_dir / "bgm_ep_001.wav",
                audio_dir / "ep_001_mix.m4a",
                sfx_dir=audio_dir / "sfx",
            )
            init_cues = subtitle_engine.build_shot_subtitle_cues([scene], [3.0])
            subtitle_engine.write_srt(init_cues, sub_dir / "Episode_001.srt")
            subtitle_engine.write_ass(init_cues, sub_dir / "Episode_001.ass")
            from making_movie.models import atomic_write_json
            atomic_write_json(sub_dir / "Episode_001_cues.json", init_cues)

            repaired_clip_tpl = _make_sample_mp4(
                Path(td) / "repaired_tpl.mp4",
                width=320,
                height=180,
                fps=fps,
                duration_sec=1.1,
                hue=(200, 70, 50),  # deliberately distinct color to trigger continuity mismatch
            )

            def _mock_resolve_shot(sh_obj, *args, **kwargs):
                out_p = Path(args[2]) / f"{sh_obj.shot_id}_rerolled.mp4"
                shutil.copy2(repaired_clip_tpl, out_p)
                return "tier2_flow_studio", out_p

            with (
                mock.patch.object(render_pipeline, "get_resolution_dims", return_value=(320, 180, fps)),
                mock.patch.object(video_motion_router, "resolve_shot_video", side_effect=_mock_resolve_shot),
                mock.patch.object(visual_qa_gate, "check_video_segment_quality", return_value={}),
                mock.patch.object(visual_qa_gate, "check_non_rigid_video_motion", return_value={}),
            ):
                # 1. Mode A (delta_ms == 0) on N == 0 boundary + max_hops=1 + scene_cut_reset fallback on N+2
                res_a = render_pipeline.repair_shot(
                    cfg,
                    bible,
                    1,
                    "scene_001_shot_01",
                    memory=memory,
                    defect_reason="anatomy_hands",
                    max_hops=1,
                    prefer_nvenc=False,
                    enforce_qa=True,
                )
                self.assertTrue(Path(res_a.output_mp4).is_file())
                sb_after_a = story_engine.load_storyboard(ep_dir / "storyboard.json")
                # Shot 03 (N+2) forced scene_cut_reset=True after hop 1 continuity fail
                self.assertTrue(sb_after_a.scenes[0].shots[2].scene_cut_reset)
                # Mode A preserved cues unchanged
                cues_after_a = read_json(sub_dir / "Episode_001_cues.json")
                self.assertEqual(cues_after_a, init_cues)

                # 2. Mode B (delta_ms == +300ms -> target_duration_sec=1.05s) repeated twice for idempotency
                orig_voice_bytes = immutable_voice.read_bytes()
                res_b1 = render_pipeline.repair_shot(
                    cfg,
                    bible,
                    1,
                    "scene_001_shot_02",
                    memory=memory,
                    target_duration_sec=1.00,  # +250ms (3 frames at 12fps)
                    max_hops=0,
                    prefer_nvenc=False,
                    enforce_qa=True,
                )
                self.assertTrue(Path(res_b1.output_mp4).is_file())
                # Immutable _voice.wav NEVER overwritten; _voice_repaired.wav created instead
                self.assertEqual(immutable_voice.read_bytes(), orig_voice_bytes)
                repaired_wav = audio_dir / "scene_001_voice_repaired.wav"
                self.assertTrue(repaired_wav.is_file())
                sb_after_b1 = story_engine.load_storyboard(ep_dir / "storyboard.json")
                # audio_slice_start/end remain anchored to immutable _voice.wav
                self.assertEqual(sb_after_b1.scenes[0].shots[1].audio_slice_start, dur)
                self.assertEqual(sb_after_b1.scenes[0].shots[1].audio_slice_end, 2.0 * dur)
                cues_b1 = read_json(sub_dir / "Episode_001_cues.json")
                # Downstream shot_04 cue shifted +0.25s without EOF truncation
                orig_s4 = next(c for c in init_cues if c["shot_id"] == "scene_001_shot_04")
                b1_s4 = next(c for c in cues_b1 if c["shot_id"] == "scene_001_shot_04")
                self.assertAlmostEqual(b1_s4["start"], orig_s4["start"] + 0.25, places=2)

                # Repeat Mode B on N == last (scene_001_shot_04)
                res_b2 = render_pipeline.repair_shot(
                    cfg,
                    bible,
                    1,
                    "scene_001_shot_04",
                    memory=memory,
                    target_duration_sec=1.00,
                    max_hops=1,
                    prefer_nvenc=False,
                    enforce_qa=True,
                )
                self.assertTrue(Path(res_b2.output_mp4).is_file())
                with wave.open(str(repaired_wav), "rb") as wf:
                    rep_dur = wf.getnframes() / float(wf.getframerate())
                # 0.75 + 1.00 + 0.75 + 1.00 = 3.50s
                self.assertAlmostEqual(rep_dur, 3.50, delta=0.05)

    def test_flashback_safe_injury_record_and_memory_guard(self) -> None:
        mem_real = StoryMemory(project_slug="real_p")
        story_engine.add_injury_record(
            mem_real,
            InjuryRecord(
                state_id="inj_arm_1",
                character_id="lam_hao",
                limb_or_region="right_arm",
                condition="severed",
                effective_from_tick=30,
                visual_prompt_override_en="empty pinned right sleeve",
            ),
            genre_id="urban_modern",  # realistic_strict
        )
        # realistic_strict blocks healing severed limb
        with self.assertRaises(PhysicalStateConflictError):
            story_engine.add_injury_record(
                mem_real,
                InjuryRecord(
                    state_id="inj_arm_heal",
                    character_id="lam_hao",
                    limb_or_region="right_arm",
                    condition="healed",
                    effective_from_tick=50,
                ),
                genre_id="urban_modern",
            )

        # fantasy_regrowth allows regenerated_at_tick
        mem_fan = StoryMemory(project_slug="fan_p")
        story_engine.add_injury_record(
            mem_fan,
            InjuryRecord(
                state_id="inj_fan_1",
                character_id="lam_hao",
                limb_or_region="right_arm",
                condition="severed",
                effective_from_tick=30,
                regenerated_at_tick=60,
                visual_prompt_override_en="empty pinned right sleeve",
            ),
            genre_id="xianxia_3d_cg",
        )
        # At flashback tick 15 -> intact; tick 40 -> severed; tick 65 -> intact (regenerated)
        st_15 = story_engine.resolve_character_state_at_tick("lam_hao", 15, memory=mem_fan, genre_id="xianxia_3d_cg")
        st_40 = story_engine.resolve_character_state_at_tick("lam_hao", 40, memory=mem_fan, genre_id="xianxia_3d_cg")
        st_65 = story_engine.resolve_character_state_at_tick("lam_hao", 65, memory=mem_fan, genre_id="xianxia_3d_cg")
        self.assertEqual(st_15["physical_state_sig"], "intact")
        self.assertEqual(len(st_40["active_injuries"]), 1)
        self.assertEqual(st_65["physical_state_sig"], "intact")

        # update_story_memory flashback write-guard MUST NOT overwrite forward character_states
        mem_fan.character_states["lam_hao"] = "Present timeline state at tick 50."
        fb_scene = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            setting_key="ancestral_hall",
            characters_present=["lam_hao"],
            timeline_tick=50,
            flashback_target_tick=10,
            is_flashback=True,
        )
        self.assertEqual(story_engine.resolve_effective_tick(fb_scene), 10)
        fb_ep = EpisodePlan(
            episode_num=3,
            episode_code="ep_003",
            title="Hồi Ức",
            is_flashback=True,
            scenes=[fb_scene],
        )
        story_engine.update_story_memory(mem_fan, fb_ep)
        self.assertEqual(mem_fan.character_states["lam_hao"], "Present timeline state at tick 50.")
        self.assertTrue(mem_fan.episode_summaries[-1].get("is_flashback"))


if __name__ == "__main__":
    unittest.main()
