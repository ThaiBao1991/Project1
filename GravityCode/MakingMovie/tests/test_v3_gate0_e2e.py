"""End-to-end Gate 0 integration & GUI/CLI tests for MakingMovie Studio V3 (Milestone M4)."""

from __future__ import annotations

import gc
import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

import app
import cli
from making_movie import (
    flow_browser_launcher,
    flow_studio_bridge,
    render_pipeline,
    secrets_store,
    story_engine,
    video_motion_router,
    visual_vfx,
)
from making_movie.ai_media_clients import ZeroKeyMediaClient
from making_movie.models import (
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    RenderJobResult,
    SceneSpec,
    SceneTier,
    ShotSpec,
    ShotType,
    VoiceRole,
    episode_dir,
    project_dir,
    read_json,
)
from making_movie.visual_qa_gate import (
    check_non_rigid_video_motion,
    check_video_segment_quality,
)


def _wait_studio_idle(studio: app.MakingMovieStudioApp, timeout_sec: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_sec
    while time.monotonic() < deadline:
        studio.dispatcher._drain()
        studio.root.update_idletasks()
        with studio._busy_lock:
            busy = studio._is_busy
        if not busy:
            studio.dispatcher._drain()
            studio.root.update_idletasks()
            return
        time.sleep(0.005)
    raise AssertionError("Studio background task timed out")


def _get_unused_localhost_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class TestV3Gate0EndToEnd(unittest.TestCase):
    def tearDown(self) -> None:
        flow_studio_bridge.stop_flow_bridge()

    def test_no_forbidden_imports(self) -> None:
        for forbidden in ("cv2", "scipy", "pytest", "gradio_client"):
            self.assertNotIn(forbidden, sys.modules)

    def test_cli_flow_slots_and_launch_flow_slot_mocked(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = cli.main(
                    [
                        "flow-slots",
                        "--data-root",
                        str(data_root),
                        "--create",
                        "--json",
                    ]
                )
            self.assertEqual(rc, 0)
            payload = json.loads(buf.getvalue())
            self.assertEqual([s["slot_id"] for s in payload["slots"]], ["slot_1"])
            self.assertIn("bridge_online", payload)

            fake_browser = {
                "id": "msedge",
                "label": "Microsoft Edge (Auto-load Addon)",
                "exe": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                "exe_name": "msedge.exe",
                "supports_load_ext": True,
            }
            fake_proc = mock.MagicMock(pid=42424)
            out_buf = io.StringIO()
            with (
                mock.patch.object(
                    flow_browser_launcher,
                    "discover_installed_browsers",
                    return_value=[fake_browser],
                ),
                mock.patch.object(
                    flow_browser_launcher.subprocess, "Popen", return_value=fake_proc
                ),
                mock.patch.object(
                    flow_browser_launcher,
                    "disable_ecoqos_and_elevate",
                    return_value={"ok": True, "ecoqos_disabled": True},
                ),
                redirect_stdout(out_buf),
            ):
                rc_launch = cli.main(
                    [
                        "launch-flow-slot",
                        "--slot",
                        "slot_2",
                        "--data-root",
                        str(data_root),
                        "--port",
                        "5695",
                        "--create",
                    ]
                )
            self.assertEqual(rc_launch, 0)
            stdout_txt = out_buf.getvalue()
            self.assertIn("mm_slot=slot_2&mm_port=5695", stdout_txt)
            token = secrets_store.load_secrets(data_root).flow_bridge_token
            self.assertTrue(token)
            self.assertNotIn(token, stdout_txt)

    def test_cli_render_sample_30s_gate0_e2e_mock_worker_and_cleanup(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            out_mp4 = data_root / "gate0_sample_30s.mp4"

            orig_sample_30s = render_pipeline.render_sample_30s
            orig_render_ep = render_pipeline.render_episode
            orig_mock_worker_cls = render_pipeline.LocalMockFlowWorker

            def _fast_sample_30s(*args, **kwargs):
                kwargs["target_total_sec"] = 7.6
                kwargs["prefer_nvenc"] = False
                return orig_sample_30s(*args, **kwargs)

            def _fast_inner_ep(*args, **kwargs):
                kwargs["enforce_qa"] = False
                kwargs["prefer_nvenc"] = False
                return orig_render_ep(*args, **kwargs)

            def _fast_mock_worker(*args, **kwargs):
                kwargs.setdefault("default_duration_sec", 2.6)
                kwargs.setdefault("poll_interval", 0.01)
                return orig_mock_worker_cls(*args, **kwargs)

            with (
                mock.patch.object(
                    visual_vfx,
                    "render_depth_3d_motion_clip",
                    side_effect=AssertionError("V3 Gate 0 must NEVER call depth3d"),
                ),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "generate_image",
                    side_effect=AssertionError("Gate 0 mock-worker test must make zero HTTP image calls"),
                ),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "generate_shot_i2v",
                    side_effect=AssertionError("Gate 0 mock-worker test must make zero HF I2V calls"),
                ),
                mock.patch.object(
                    story_engine, "ensure_character_portraits", return_value={}
                ),
                mock.patch.object(
                    render_pipeline, "get_resolution_dims", return_value=(320, 180, 8)
                ),
                mock.patch.object(
                    video_motion_router, "get_resolution_dims", return_value=(320, 180, 8)
                ),
                mock.patch.object(
                    render_pipeline, "extract_qa_frames", return_value=[]
                ),
                mock.patch.object(
                    render_pipeline, "LocalMockFlowWorker", side_effect=_fast_mock_worker
                ),
                mock.patch.object(
                    render_pipeline, "render_episode", side_effect=_fast_inner_ep
                ),
                mock.patch.object(
                    render_pipeline, "render_sample_30s", side_effect=_fast_sample_30s
                ),
            ):
                rc = cli.main(
                    [
                        "render-sample-30s",
                        "--out",
                        str(out_mp4),
                        "--data-root",
                        str(data_root),
                        "--port",
                        str(_get_unused_localhost_port()),
                        "--mock-worker",
                        "--offline-tts",
                        "--min-free-gib",
                        "0.1",
                    ]
                )
            self.assertEqual(rc, 0)
            self.assertTrue(out_mp4.is_file())

            info = render_pipeline._probe_stream_info(out_mp4)
            self.assertTrue(
                render_pipeline._is_canonical_episode_stream(info, 320, 180, 8),
                f"Sample 30s not canonical: {info}",
            )
            self.assertGreaterEqual(info["duration_sec"], 7.5)
            self.assertLessEqual(info["duration_sec"], 12.0)

            from concurrent.futures import ThreadPoolExecutor

            with ThreadPoolExecutor(max_workers=2) as pool:
                f_seg = pool.submit(check_video_segment_quality, out_mp4, context="gate0_sample_30s")
                f_nr = pool.submit(check_non_rigid_video_motion, out_mp4, context="gate0_sample_30s")
                seg_qa = f_seg.result()
                nr_qa = f_nr.result()
            self.assertGreater(float(seg_qa["mean_abs_frame_diff"]), 1.2)
            self.assertIn(
                nr_qa["motion_regime"],
                {"full_scene_non_rigid", "localized_non_rigid"},
            )

            # Verify temporary sample project folder was cleaned up
            leftover_dirs = [
                p for p in data_root.iterdir() if p.is_dir() and "sample_30s" in p.name
            ]
            self.assertEqual(leftover_dirs, [])

    def test_v3_render_episode_shot_directed_persistence_reuse_and_reroll(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="v3_persist_proj",
                title="V3 Shot Persistence",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                resolution_profile="720p30",
                burn_subtitles=False,
                threads=2,
                min_free_gib=0.1,
                require_generative_motion=True,
            )
            cfg, bible, _mem = story_engine.init_project(cfg, title=cfg.title)
            render_pipeline._seed_sample_portraits(cfg, bible)

            # 16 words -> ~5.0s offline cadence -> ShotDirector splits into 2 shots (~2.5s each)
            narration = (
                "Gió thổi mạnh qua đỉnh núi. "
                "Lâm Hạo rút cổ kiếm phát sáng rực rỡ giữa sương lam."
            )
            plan = EpisodePlan(
                episode_num=1,
                title="Ep 1 V3",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        scene_tier=SceneTier.TIER_S.value,
                        setting_key="spirit_tree",
                        speaker_role=VoiceRole.MALE_LEAD.value,
                        speaker_name="Lâm Hạo",
                        narration_text=narration,
                        characters_present=["lam_hao"],
                        sfx_cues=["sword_slash"],
                    )
                ],
            )

            with (
                render_pipeline.LocalMockFlowWorker(
                    port=0,
                    data_root=data_root,
                    width=256,
                    height=144,
                    fps=6,
                    default_duration_sec=1.0,
                    poll_interval=0.01,
                ) as worker,
                mock.patch.object(
                    story_engine, "ensure_character_portraits", return_value={}
                ),
                mock.patch.object(
                    render_pipeline,
                    "get_resolution_dims",
                    return_value=(256, 144, 6),
                ),
                mock.patch.object(
                    video_motion_router,
                    "get_resolution_dims",
                    return_value=(256, 144, 6),
                ),
                mock.patch.object(
                    render_pipeline, "extract_qa_frames", return_value=[]
                ),
                mock.patch.object(
                    visual_vfx,
                    "render_depth_3d_motion_clip",
                    side_effect=AssertionError("V3 must never call depth3d"),
                ),
            ):
                res1 = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=False,
                    flow_bridge=worker.bridge,
                    bridge_port=worker.bridge.port,
                    prefer_nvenc=False,
                )
                self.assertTrue(res1.ok)
                self.assertGreaterEqual(len(plan.scenes[0].shots), 2)
                n_shots = len(plan.scenes[0].shots)
                self.assertEqual(worker.jobs_completed, n_shots)
                self.assertEqual(res1.scene_sources.get("tier2_flow_studio"), n_shots)

                ep_d = episode_dir(cfg, 1)
                shots_dir = ep_d / "shots"
                for sh in plan.scenes[0].shots:
                    self.assertTrue((shots_dir / f"{sh.shot_id}.mp4").is_file())
                    self.assertTrue((shots_dir / f"{sh.shot_id}_last.png").is_file())

                sb_loaded = story_engine.load_storyboard(ep_d / "storyboard.json")
                self.assertEqual(len(sb_loaded.scenes[0].shots), n_shots)

                from making_movie import audio_engine

                cached_bgm = ep_d / "audio" / "bgm_ep_001.wav"
                cached_mix = ep_d / "audio" / "ep_001_mix.m4a"
                with (
                    mock.patch.object(
                        audio_engine, "synthesize_procedural_bgm", return_value=cached_bgm
                    ),
                    mock.patch.object(
                        audio_engine, "build_episode_audio_mix", return_value=cached_mix
                    ),
                ):
                    # Second render without reroll reuses persistent shots (0 new Flow jobs)
                    res2 = render_pipeline.render_episode(
                        cfg,
                        bible,
                        sb_loaded,
                        allow_network_tts=False,
                        enforce_qa=False,
                        flow_bridge=worker.bridge,
                        bridge_port=worker.bridge.port,
                        prefer_nvenc=False,
                    )
                    self.assertTrue(res2.ok)
                    self.assertEqual(worker.jobs_completed, n_shots)

                    # Third render with reroll on shot_02 regenerates only 1 shot
                    target_shot_id = sb_loaded.scenes[0].shots[1].shot_id
                    res3 = render_pipeline.render_episode(
                        cfg,
                        bible,
                        sb_loaded,
                        allow_network_tts=False,
                        enforce_qa=False,
                        reroll_scenes=[target_shot_id],
                        flow_bridge=worker.bridge,
                        bridge_port=worker.bridge.port,
                        prefer_nvenc=False,
                    )
                self.assertTrue(res3.ok)
                self.assertEqual(worker.jobs_completed, n_shots + 1)
                self.assertFalse((project_dir(cfg) / "tmp").exists())

    def test_v31_max_shots_1_preview_and_zero_credit_reuse_on_full_episode(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="v31_cap_proj",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                resolution_profile="720p30",
                burn_subtitles=False,
                min_free_gib=0.1,
                require_generative_motion=True,
                flow_model_mode="omni_flash",
            )
            cfg, bible, _mem = story_engine.init_project(cfg, title="V3.1 Cap Test")
            render_pipeline._seed_sample_portraits(cfg, bible)
            plan = EpisodePlan(
                episode_num=1,
                title="Ep 1 Cap",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        narration_text="Trưởng Lão Huyền Cơ đứng lặng trước từ đường. Huyết nguyệt chiếu sáng đỉnh núi.",
                        characters_present=["lam_hao"],
                    ),
                    SceneSpec(
                        scene_id="scene_002",
                        scene_index=2,
                        narration_text="Lâm Hạo bước ra giữa sân đá cổ.",
                        characters_present=["lam_hao"],
                    ),
                ],
            )
            with (
                render_pipeline.LocalMockFlowWorker(
                    port=0,
                    data_root=data_root,
                    width=256,
                    height=144,
                    fps=6,
                    default_duration_sec=1.0,
                    poll_interval=0.01,
                ) as worker,
                mock.patch.object(story_engine, "ensure_character_portraits", return_value={}),
                mock.patch.object(render_pipeline, "get_resolution_dims", return_value=(256, 144, 6)),
                mock.patch.object(video_motion_router, "get_resolution_dims", return_value=(256, 144, 6)),
                mock.patch.object(render_pipeline, "extract_qa_frames", return_value=[]),
            ):
                res_prev = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=False,
                    flow_bridge=worker.bridge,
                    bridge_port=worker.bridge.port,
                    prefer_nvenc=False,
                    max_shots=1,
                )
                self.assertTrue(res_prev.ok)
                self.assertEqual(worker.jobs_completed, 1)
                self.assertEqual(Path(res_prev.output_mp4).name, "Episode_001_Preview_1Shot.mp4")
                self.assertTrue(Path(res_prev.output_mp4).is_file())

                ep_d = episode_dir(cfg, 1)
                sb_after_prev = story_engine.load_storyboard(ep_d / "storyboard.json")
                self.assertEqual(len(sb_after_prev.scenes), 2)
                self.assertTrue((ep_d / "shots" / "scene_001_shot_01.mp4").is_file())

                res_full = render_pipeline.render_episode(
                    cfg,
                    bible,
                    sb_after_prev,
                    allow_network_tts=False,
                    enforce_qa=False,
                    flow_bridge=worker.bridge,
                    bridge_port=worker.bridge.port,
                    prefer_nvenc=False,
                )
                self.assertTrue(res_full.ok)
                self.assertEqual(Path(res_full.output_mp4).name, "Episode_001.mp4")
                total_shots = sum(len(sc.shots) for sc in sb_after_prev.scenes)
                self.assertGreaterEqual(total_shots, 2)
                # Shot 1 MUST be reused from the preview run -> total worker jobs == total_shots (not total_shots + 1)
                self.assertEqual(worker.jobs_completed, total_shots)

    def test_app_v3_controls_multi_hf_flow_slots_retake_shot_and_gate0_button(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            tok1 = "hf_TokenAlpha11111"
            tok2 = "hf_TokenBeta222222"
            tok3 = "hf_TokenGamma33333"
            bridge_tok = "ab12cd34ef56ab12cd34ef56ab12cd34"
            secrets_store.save_secrets(
                secrets_store.SecretsConfig(
                    hf_tokens=[tok1, tok2],
                    flow_bridge_token=bridge_tok,
                ),
                data_root,
            )

            cfg = ProjectConfig(
                project_slug="app_v3_proj",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                require_generative_motion=True,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="App V3")
            sc1 = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                narration_text="Lâm Hạo nói câu đầu tiên. Sau đó kiếm quang bùng nổ!",
                shots=[
                    ShotSpec(
                        shot_id="scene_001_shot_01",
                        scene_id="scene_001",
                        shot_index=1,
                        shot_type=ShotType.DIALOGUE_SPEAKING.value,
                        duration_sec=3.8,
                        audio_slice_start=0.0,
                        audio_slice_end=3.8,
                    ),
                    ShotSpec(
                        shot_id="scene_001_shot_02",
                        scene_id="scene_001",
                        shot_index=2,
                        shot_type=ShotType.FIRST_LAST_CHAIN.value,
                        duration_sec=3.8,
                        audio_slice_start=3.8,
                        audio_slice_end=7.6,
                        chain_from_prev_last_frame=True,
                    ),
                ],
            )
            ep_plan = EpisodePlan(episode_num=1, scenes=[sc1])
            story_engine.save_storyboard(ep_plan, episode_dir(cfg, 1) / "storyboard.json")

            studio = app.MakingMovieStudioApp()
            try:
                studio.root.withdraw()
                studio.var_data_root.set(str(data_root))
                studio.var_slug.set("app_v3_proj")

                # V3 default require_generative_motion=True
                self.assertFalse(studio.var_legacy_depth3d.get())
                self.assertTrue(studio._build_current_config().require_generative_motion)

                # Multi-HF token masked load & positional append preservation
                studio._load_secrets_into_ui()
                self.assertEqual(studio.var_secret_hf.get(), "hf_T...****, hf_T...****")
                self.assertNotIn(bridge_tok, studio.var_flow_token_masked.get())
                self.assertNotIn(tok1, studio.var_secrets_status.get())

                studio.var_secret_hf.set(f"{studio.var_secret_hf.get()}, {tok3}")
                studio._on_save_secrets()
                _wait_studio_idle(studio)
                reloaded = secrets_store.load_secrets(data_root)
                self.assertEqual(reloaded.hf_tokens, [tok1, tok2, tok3])
                self.assertEqual(reloaded.flow_bridge_token, bridge_tok)

                # Create Flow slot + copy bridge token + start/stop Flow bridge
                studio._on_create_flow_slot()
                _wait_studio_idle(studio)
                self.assertEqual(
                    [s["slot_id"] for s in flow_browser_launcher.list_slots(data_root)],
                    ["slot_1"],
                )

                studio._on_copy_flow_bridge_token()
                _wait_studio_idle(studio)
                self.assertIn("copied", studio.var_flow_token_masked.get())
                self.assertNotIn(bridge_tok, studio.var_flow_token_masked.get())

                studio.var_flow_bridge_port.set("0")
                studio._on_toggle_flow_bridge()
                _wait_studio_idle(studio)
                self.assertIn("Running", studio.var_flow_bridge_status.get())
                studio._on_toggle_flow_bridge()
                _wait_studio_idle(studio)
                self.assertIn("Stopped", studio.var_flow_bridge_status.get())

                # Retake Shot -> resolves shot_01 with force_reroll=True & chains shot_02 first_frame_path
                retake_calls: list[tuple[str, bool]] = []

                def _fake_resolve_shot(shot, c, b, out_dir, **kw):
                    retake_calls.append((shot.shot_id, bool(kw.get("force_reroll"))))
                    clip_p = Path(out_dir) / f"{shot.shot_id}.mp4"
                    render_pipeline._render_nonrigid_mock_clip(
                        clip_p, width=256, height=144, fps=6, duration_sec=0.5
                    )
                    return "tier2_flow_studio", clip_p

                studio.var_reroll_ep.set("1")
                studio.var_retake_shot.set("scene_001_shot_01")
                with mock.patch.object(
                    video_motion_router, "resolve_shot_video", side_effect=_fake_resolve_shot
                ):
                    studio._on_retake_shot()
                    _wait_studio_idle(studio)

                self.assertEqual(retake_calls, [("scene_001_shot_01", True)])
                saved_sb = story_engine.load_storyboard(episode_dir(cfg, 1) / "storyboard.json")
                self.assertEqual(
                    saved_sb.scenes[0].shots[0].visual_source_tier, "tier2_flow_studio"
                )
                self.assertTrue(
                    Path(saved_sb.scenes[0].shots[1].first_frame_path).is_file()
                )

                # Gate 0 30s sample button wiring
                sample_calls: list[Path] = []

                def _fake_sample_30s(out_mp4, **kw):
                    sample_calls.append(Path(out_mp4))
                    return RenderJobResult(ok=True, output_mp4=str(out_mp4), duration_sec=30.0)

                with mock.patch.object(
                    render_pipeline, "render_sample_30s", side_effect=_fake_sample_30s
                ):
                    studio._on_render_sample_30s()
                    _wait_studio_idle(studio)
                self.assertEqual(len(sample_calls), 1)
                self.assertEqual(sample_calls[0].name, "sample_30s_gate0.mp4")

                # AskCpl-style Edge recognition & in-app Test buttons (Inspect DOM, Harvest, 1-Shot)
                self.assertTrue(hasattr(studio, "header_edge_btn"))
                self.assertTrue(hasattr(studio, "test_inspect_dom_btn"))
                self.assertTrue(hasattr(studio, "test_harvest_btn"))
                self.assertTrue(hasattr(studio, "test_1shot_btn"))

                with (
                    mock.patch.object(
                        flow_browser_launcher,
                        "detect_running_slot_edge",
                        return_value={
                            "slot_id": "slot_1",
                            "window_open": True,
                            "primary_pid": 30048,
                            "root_pids": [30048],
                            "debug_port": 9331,
                            "cdp_open": True,
                            "browser_version": "Edg/132.0",
                            "addon_online": True,
                            "active_tab_title": "Google Flow",
                            "active_tab_url": "https://flow.google.com/project/p1",
                        },
                    ),
                    mock.patch.object(
                        flow_studio_bridge,
                        "inspect_flow_slot_dom",
                        return_value={
                            "url": "https://flow.google.com/project/p1",
                            "composerFound": True,
                            "composerTag": "TEXTAREA",
                            "isGenerating": False,
                            "videoCount": 0,
                            "playableCardCount": 1,
                            "capturedMediaUrls": [],
                            "buttons": [{"text": "Phê duyệt"}],
                        },
                    ),
                ):
                    studio._on_test_flow_inspect_dom()
                    _wait_studio_idle(studio)

                self.assertIn("ĐÃ NHẬN DIỆN EDGE [slot_1]", studio.var_edge_detect_status.get())
                self.assertIn("30048", studio.var_edge_detect_status.get())
                self.assertIn("Thấy ô nhập prompt    : True (TEXTAREA)", studio.flow_table_box.get("1.0", "end"))

                one_shot_max_vals: list[int | None] = []

                def _fake_render_ep(c, b, p, **kw):
                    one_shot_max_vals.append(kw.get("max_shots"))
                    out_f = episode_dir(c, 1) / "Episode_001_Preview_1Shot.mp4"
                    out_f.parent.mkdir(parents=True, exist_ok=True)
                    out_f.write_bytes(b"MP4")
                    return RenderJobResult(
                        ok=True,
                        episode_num=1,
                        output_mp4=str(out_f),
                        duration_sec=5.0,
                        size_bytes=3,
                        scene_sources={"tier2_flow_studio": 1},
                    )

                with (
                    mock.patch.object(render_pipeline, "render_episode", side_effect=_fake_render_ep),
                    mock.patch("app.subprocess.Popen"),
                ):
                    studio._on_test_render_one_shot()
                    _wait_studio_idle(studio)

                self.assertEqual(one_shot_max_vals, [1])
                flow_studio_bridge.stop_flow_bridge()
            finally:
                studio.dispatcher.stop()
                try:
                    studio.root.destroy()
                except Exception:
                    pass
                gc.collect()


if __name__ == "__main__":
    unittest.main()
