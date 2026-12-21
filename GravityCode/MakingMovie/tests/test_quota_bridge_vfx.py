"""Unit tests for making_movie.quota_bridge and making_movie.visual_vfx."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN

from making_movie import quota_bridge, visual_qa_gate, visual_vfx
from making_movie.ai_media_clients import ZeroKeyMediaClient, estimate_local_depth_map
from making_movie.models import (
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    SceneTier,
    episode_dir,
    project_dir,
)
from making_movie.presets import BUILTIN_PRESETS
from making_movie.story_engine import ensure_character_portraits, init_project, plan_episodes_from_idea


def _probe_json(path: Path) -> dict:
    proc = subprocess.run(
        [FFPROBE_BIN, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(proc.stdout)


def _write_test_wav(path: Path, duration_sec: float = 1.0, sample_rate: int = 44100) -> Path:
    n_samples = int(duration_sec * sample_rate)
    t = np.linspace(0.0, duration_sec, n_samples, endpoint=False)
    samples = (np.sin(2.0 * np.pi * 440.0 * t) * 0.15 * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(samples.tobytes())
    return path


_RICH_IMG_CACHE: dict[tuple[int, int], np.ndarray] = {}


def _make_rich_3d_png(
    out_png: Path, width: int = 1280, height: int = 720, *, shift_x: float = 0.0
) -> Path:
    key = (int(width), int(height))
    base_arr = _RICH_IMG_CACHE.get(key)
    if base_arr is None:
        xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
        ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
        base_wave = 0.5 * np.sin(xs * 8.0 + ys * 5.0) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
        subject = np.exp(-(((xs - 0.50) ** 2) / 0.12 + ((ys - 0.38) ** 2) / 0.14))
        folds = np.tanh(20.0 * np.sin(xs * 130.0 + ys * 95.0)) * subject
        fine = (0.55 * np.sin(xs * 520.0 + ys * 390.0) + 0.45 * np.cos(xs * 770.0 - ys * 610.0)) * (
            0.25 + 1.15 * subject
        )
        rng = np.random.default_rng(1337)
        noise = rng.normal(0.0, 16.0, size=(height, width)).astype(np.float32) * (0.20 + 1.45 * subject)
        r = 95.0 + 55.0 * base_wave + 85.0 * folds + 30.0 * fine + noise
        g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 75.0 * folds + 28.0 * fine + noise
        b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 80.0 * folds + 30.0 * fine + noise
        base_arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
        _RICH_IMG_CACHE[key] = base_arr
    shift_px = int(round(float(shift_x) * width))
    arr = np.roll(base_arr, shift_px, axis=1) if shift_px else base_arr
    out_png.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr, mode="RGB").save(out_png, format="PNG", compress_level=1)
    return out_png


def _write_test_mp4(path: Path, duration_sec: float = 0.4, width: int = 640, height: int = 360) -> Path:
    fps = 16
    n_frames = max(8, int(round(duration_sec * fps)))
    cmd = [
        FFMPEG_BIN,
        "-y",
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
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        str(path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    subject = np.exp(-(((xs - 0.5) ** 2) / 0.14 + ((ys - 0.4) ** 2) / 0.16))
    rng = np.random.default_rng(77)
    noise = rng.normal(0.0, 16.0, size=(height, width)).astype(np.float32) * (0.25 + 1.4 * subject)
    try:
        for i in range(n_frames):
            sx = xs + i * 0.015
            folds = np.tanh(20.0 * np.sin(sx * 120.0 + ys * 90.0)) * subject
            base = 0.5 * np.sin(sx * 8.0 + ys * 5.0)
            r = 95.0 + 55.0 * base + 85.0 * folds + noise
            g = 82.0 + 50.0 * np.cos(sx * 11.0 + ys * 9.0) + 75.0 * folds + noise
            b = 112.0 + 55.0 * np.sin(sx * 7.0 - ys * 15.0) + 80.0 * folds + noise
            arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
            proc.stdin.write(arr.tobytes())
    finally:
        proc.stdin.close()
    _, err = proc.communicate(timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {err.decode('utf-8', errors='replace')}")
    return path


class TestQuotaBridgeAndVfx(unittest.TestCase):
    def test_forbidden_libraries_not_imported(self) -> None:
        for mod in ("cv2", "scipy", "pytest", "gradio_client"):
            self.assertNotIn(mod, sys.modules)

        repo_root = str(Path(__file__).resolve().parent.parent)
        check_code = (
            "import sys; "
            "import making_movie.quota_bridge, making_movie.visual_vfx, "
            "making_movie.ai_media_clients, making_movie.visual_qa_gate, "
            "making_movie.secrets_store, making_movie.flow_browser_bridge; "
            "bad = [m for m in ('cv2', 'scipy', 'pytest', 'gradio_client', 'making_movie.render_pipeline') if m in sys.modules]; "
            "assert not bad, f'Forbidden modules imported: {bad}'"
        )
        proc = subprocess.run(
            [sys.executable, "-c", check_code],
            cwd=repo_root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"Isolated import check failed:\nstdout={proc.stdout}\nstderr={proc.stderr}",
        )

    def test_export_google_flow_pack_and_character_sheet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(project_slug="flow_demo", data_root=tmp, quota_mode=QuotaMode.ZERO_QUOTA.value)
            cfg, bible, mem = init_project(cfg, title="Thanh Vân Flow Test")
            bible, plans, mem = plan_episodes_from_idea(cfg, bible, mem, "Thiên Kiếp Thanh Vân", num_episodes=1, scenes_per_episode=12)
            ep1 = plans[0]

            ensure_character_portraits(
                cfg,
                bible,
                image_generator=lambda prompt, out_png, width=768, height=1024, seed=42, **kw: _make_rich_3d_png(
                    out_png, width=width, height=height, shift_x=(seed % 5) * 0.02
                ),
            )
            pack_dir = quota_bridge.export_google_flow_pack(cfg, bible, ep1, include_all_tiers=False)
            for fname in (
                "README.txt",
                "character_ingredients.json",
                "character_ingredients.md",
                "character_sheet.png",
                "prompts.json",
                "prompts.txt",
            ):
                self.assertTrue((pack_dir / fname).exists(), f"Missing Flow Pack file: {fname}")
            self.assertTrue((pack_dir / "ingredients").is_dir())
            self.assertTrue((pack_dir / "ingredients" / "lam_hao_portrait.png").is_file())

            with Image.open(pack_dir / "character_sheet.png") as sheet:
                self.assertEqual(sheet.size, (1280, 720))

            prompts_data = json.loads((pack_dir / "prompts.json").read_text(encoding="utf-8"))
            # include_all_tiers=False -> only TIER_S (3) + TIER_A (4) = 7
            self.assertEqual(len(prompts_data["prompts"]), 7)
            self.assertTrue(all(p["scene_tier"] in {"TIER_S", "TIER_A"} for p in prompts_data["prompts"]))

            pack_all = quota_bridge.export_google_flow_pack(cfg, bible, ep1, include_all_tiers=True)
            prompts_all = json.loads((pack_all / "prompts.json").read_text(encoding="utf-8"))
            self.assertEqual(len(prompts_all["prompts"]), 12)

    def test_scan_inbox_clips_priority_and_extension_precedence(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(project_slug="inbox_prio", data_root=tmp)
            cfg, _, _ = init_project(cfg, title="Inbox Priority")
            p_inbox = project_dir(cfg) / "inbox_clips"
            ep_inbox = episode_dir(cfg, 2) / "inbox_clips"
            ep_inbox.mkdir(parents=True, exist_ok=True)

            # scene_001: present in all 3 tiers -> ep_inbox beats project ep_002_ and project root
            (p_inbox / "scene_001.mp4").write_bytes(b"proj")
            (p_inbox / "ep_002_scene_001.mp4").write_bytes(b"proj_ep")
            (ep_inbox / "scene_001.png").write_bytes(b"ep_png")

            # scene_002: ep_002_ prefix beats generic project root
            (p_inbox / "scene_002.mp4").write_bytes(b"proj")
            (p_inbox / "ep_002_scene_002.png").write_bytes(b"proj_ep")

            # scene_003: same directory video (.mp4) beats image (.png)
            (ep_inbox / "scene_003.png").write_bytes(b"img")
            (ep_inbox / "scene_003.mp4").write_bytes(b"vid")

            # scene_004: generic project root fallback
            (p_inbox / "scene_004.jpg").write_bytes(b"jpg")

            found = quota_bridge.scan_inbox_clips(cfg, 2)
            self.assertEqual(found["scene_001"], ep_inbox / "scene_001.png")
            self.assertEqual(found["scene_002"], p_inbox / "ep_002_scene_002.png")
            self.assertEqual(found["scene_003"], ep_inbox / "scene_003.mp4")
            self.assertEqual(found["scene_004"], p_inbox / "scene_004.jpg")

    def test_acquire_scene_visual_zero_quota_and_hybrid_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_zero = ProjectConfig(project_slug="zero_q", data_root=tmp, quota_mode=QuotaMode.ZERO_QUOTA.value)
            cfg_zero, bible, _ = init_project(cfg_zero, title="Zero Quota")
            scene_s = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier=SceneTier.TIER_S.value,
                setting_key="spirit_tree",
                characters_present=["lam_hao"],
                visual_prompt="Glowing spirit tree",
            )
            out_dir = Path(tmp) / "assets"

            class _ExplodingWaterfall:
                def generate_cloudflare_flux(self, *a, **kw):
                    raise AssertionError("Must not call Cloudflare in zero_quota")

                def fetch_pexels_photo(self, *a, **kw):
                    raise AssertionError("Must not call Pexels in zero_quota")

            class _Mock0KClient:
                def generate_image(self, prompt, out_path, **kw):
                    _make_rich_3d_png(Path(out_path), 1280, 720)
                    return Path(out_path), "mock_0k_flux"

                def estimate_depth(self, image_path, out_path, **kw):
                    return estimate_local_depth_map(image_path, out_path), "local_depth_smooth"

                def generate_i2v(self, image_path, prompt, out_path, **kw):
                    return None, "i2v_unavailable_fallback_depth3d"

            with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "fake-key"}):
                with mock.patch.object(quota_bridge, "_try_gemini_image", side_effect=AssertionError("No Gemini in zero_quota")):
                    src_tier, asset = quota_bridge.acquire_scene_visual(
                        scene_s,
                        cfg_zero,
                        bible,
                        {},
                        out_dir,
                        waterfall=_ExplodingWaterfall(),  # type: ignore[arg-type]
                        ai_client=_Mock0KClient(),  # type: ignore[arg-type]
                    )
            self.assertEqual(src_tier, "tier0_ai_depth3d")
            self.assertIsInstance(asset, dict)
            self.assertTrue(asset["image"].exists())
            self.assertTrue(asset["depth"].exists())

            # Tier 2 inbox overrides everything even in hybrid_quota
            inbox_clip = Path(tmp) / "override.png"
            _make_rich_3d_png(inbox_clip, 1280, 720)
            src_tier2, asset2 = quota_bridge.acquire_scene_visual(
                scene_s, cfg_zero, bible, {"scene_001": inbox_clip}, out_dir
            )
            self.assertEqual(src_tier2, "tier2_inbox")
            self.assertEqual(asset2, inbox_clip)

            # Hybrid quota: Flow/Gemini/CF failure falls back gracefully to 0-Key AI Waterfall
            cfg_hyb = ProjectConfig(project_slug="hyb_q", data_root=tmp, quota_mode=QuotaMode.HYBRID_QUOTA.value)
            init_project(cfg_hyb, title="Hybrid")

            class _FailingWaterfall:
                credits_file = Path(tmp) / "credits.jsonl"

                def generate_cloudflare_flux(self, *a, **kw):
                    raise RuntimeError("CF 429")

                def fetch_pexels_photo(self, *a, **kw):
                    return False

            with (
                mock.patch("making_movie.flow_browser_bridge.is_chrome_debug_port_open", return_value=False),
                mock.patch.object(quota_bridge, "_try_gemini_video", return_value=None),
                mock.patch.object(quota_bridge, "_try_gemini_image", return_value=None),
            ):
                src_tier3, asset3 = quota_bridge.acquire_scene_visual(
                    scene_s,
                    cfg_hyb,
                    bible,
                    {},
                    out_dir,
                    waterfall=_FailingWaterfall(),  # type: ignore[arg-type]
                    ai_client=_Mock0KClient(),  # type: ignore[arg-type]
                )
            self.assertEqual(src_tier3, "tier0_ai_depth3d")
            self.assertIsInstance(asset3, dict)

            # Hybrid quota success logs attribution
            class _SuccessWaterfall:
                credits_file = Path(tmp) / "wf_credits.jsonl"

                def generate_cloudflare_flux(self, prompt, out_path):
                    _make_rich_3d_png(Path(out_path), 1280, 720)
                    return True

                def fetch_pexels_photo(self, *a, **kw):
                    return False

            with (
                mock.patch("making_movie.flow_browser_bridge.is_chrome_debug_port_open", return_value=False),
                mock.patch.object(quota_bridge, "_try_gemini_video", return_value=None),
                mock.patch.object(quota_bridge, "_try_gemini_image", return_value=None),
                mock.patch.object(
                    quota_bridge,
                    "_estimate_depth_for_asset",
                    side_effect=lambda img, d, **kw: (estimate_local_depth_map(img, d), "local_depth_smooth"),
                ),
            ):
                src_tier4, asset4 = quota_bridge.acquire_scene_visual(
                    scene_s, cfg_hyb, bible, {}, out_dir, waterfall=_SuccessWaterfall()  # type: ignore[arg-type]
                )
            self.assertEqual(src_tier4, "tier1_api")
            self.assertTrue(Path(asset4).exists())
            attr_log = project_dir(cfg_hyb) / "logs" / "attributions.jsonl"
            self.assertTrue(attr_log.exists())
            self.assertIn("cloudflare_workers_ai", attr_log.read_text(encoding="utf-8"))

    def test_depth_3d_motion_trajectories_and_optical_vfx_compositor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            preset = BUILTIN_PRESETS["xianxia_3d_cg"]
            rich_png = _make_rich_3d_png(tdir / "scene_3d.png", 1280, 720)
            depth_png = estimate_local_depth_map(rich_png, tdir / "scene_depth.png", width=1280, height=720)

            comp = visual_vfx.OpticalVfxCompositor(
                640,
                360,
                ["embers", "spirit_mist", "night_rain", "lightning", "sword_aura", "romantic_bokeh"],
                seed=42,
                genre_id=preset.preset_id,
            )
            sample = np.full((360, 640, 3), 36.0, dtype=np.float32)
            out_sample = comp.apply(sample, t_idx=6, n_frames=30)
            self.assertGreater(float(out_sample.mean()), 36.0)

            def _run_traj(item: tuple[int, str]) -> tuple[str, str, dict]:
                idx, traj = item
                sc = SceneSpec(
                    scene_id=f"scene_{idx:03d}",
                    scene_index=idx,
                    camera_motion=traj,
                    vfx_effects=["embers", "spirit_mist", "sword_aura"],
                )
                out_mp4, enc = visual_vfx.render_depth_3d_motion_clip(
                    rich_png,
                    depth_png,
                    sc,
                    tdir / f"traj_{traj}.mp4",
                    duration_sec=0.45,
                    width=320,
                    height=180,
                    fps=16,
                    preset=preset,
                    camera_trajectory=traj,
                    threads=1,
                    prefer_nvenc=False,
                    enforce_qa=False,
                )
                qa = visual_qa_gate.check_video_segment_quality(out_mp4, context=traj)
                return traj, enc, qa

            trajectories = (
                (1, "slow_push_in"),
                (2, "heroic_crane_up"),
                (3, "lateral_orbit"),
                (4, "combat_shake"),
            )
            with ThreadPoolExecutor(max_workers=4) as pool:
                for _traj, enc, qa in pool.map(_run_traj, trajectories):
                    self.assertIn(enc, {"h264_nvenc", "libx264"})
                    self.assertGreater(
                        float(qa["mean_abs_frame_diff"]), visual_qa_gate.MIN_FRAME_DIFF
                    )

    def test_render_scene_video_segment_depth3d_vfx_audio_clip_and_nvenc_fallback(self) -> None:
        with (
            tempfile.TemporaryDirectory() as tmp,
            mock.patch("mywork_shared.gpu_mutex.unload_ollama_models", return_value=None),
        ):
            tdir = Path(tmp)
            preset = BUILTIN_PRESETS["xianxia_3d_cg"]

            sc = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier="TIER_S",
                setting_key="rainy_sword_night",
                characters_present=["lam_hao"],
                camera_motion="camera_shake",
                vfx_effects=[
                    "embers",
                    "spirit_mist",
                    "night_rain",
                    "lightning",
                    "sword_aura",
                    "petals_bokeh",
                    "camera_shake",
                ],
            )
            rich_png = _make_rich_3d_png(tdir / "keyframe.png", 1280, 720)
            depth_png = estimate_local_depth_map(rich_png, tdir / "depth.png", width=1280, height=720)
            visual_asset = {"image": rich_png, "depth": depth_png}

            # 1) Video-only (audio_path=None) via {"image", "depth"} dict + QA Gate PASS
            seg_video_only = tdir / "seg_video_only.mp4"
            out_p, enc = visual_vfx.render_scene_video_segment(
                sc,
                visual_asset,
                audio_path=None,
                duration_sec=0.45,
                out_mp4=seg_video_only,
                width=320,
                height=180,
                fps=16,
                preset=preset,
                threads=2,
                prefer_nvenc=True,
                enforce_qa=True,
            )
            self.assertIn(enc, {"h264_nvenc", "libx264"})
            info = _probe_json(out_p)
            vstreams = [s for s in info["streams"] if s["codec_type"] == "video"]
            astreams = [s for s in info["streams"] if s["codec_type"] == "audio"]
            self.assertEqual(len(vstreams), 1)
            self.assertEqual(len(astreams), 0)
            self.assertEqual(vstreams[0]["codec_name"], "h264")
            self.assertEqual(vstreams[0]["pix_fmt"], "yuv420p")
            self.assertEqual(vstreams[0]["time_base"], "1/15360")
            self.assertAlmostEqual(float(info["format"]["duration"]), 0.45, delta=0.1)

            # 2) Standalone audio muxed + forced NVENC->CPU fallback simulation
            wav = _write_test_wav(tdir / "voice.wav", duration_sec=0.4)
            seg_muxed = tdir / "seg_muxed.mp4"
            orig_popen = subprocess.Popen

            def _nvenc_fail_popen(cmd, *args, **kwargs):
                if "h264_nvenc" in cmd:
                    bad_cmd = [FFMPEG_BIN, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "320x180", "-i", "pipe:0", "-c:v", "nonexistent_nvenc_codec", str(seg_muxed)]
                    return orig_popen(bad_cmd, *args, **kwargs)
                return orig_popen(cmd, *args, **kwargs)

            with mock.patch("making_movie.visual_vfx.subprocess.Popen", side_effect=_nvenc_fail_popen):
                out_mux, enc_fb = visual_vfx.render_scene_video_segment(
                    sc,
                    visual_asset,
                    audio_path=wav,
                    duration_sec=0.45,
                    out_mp4=seg_muxed,
                    width=320,
                    height=180,
                    fps=16,
                    preset=preset,
                    threads=2,
                    prefer_nvenc=True,
                    enforce_qa=True,
                )
            self.assertEqual(enc_fb, "libx264")
            info_mux = _probe_json(out_mux)
            self.assertEqual(len([s for s in info_mux["streams"] if s["codec_type"] == "audio"]), 1)

            # 3) External .mp4 clip looping & scaling (QA-passing animated textured clip)
            ext_clip = _write_test_mp4(tdir / "inbox_clip.mp4", duration_sec=0.4, width=640, height=360)
            seg_ext = tdir / "seg_ext.mp4"
            out_ext, _ = visual_vfx.render_scene_video_segment(
                sc,
                ext_clip,
                audio_path=None,
                duration_sec=0.5,
                out_mp4=seg_ext,
                width=640,
                height=360,
                fps=16,
                preset=preset,
                threads=2,
                prefer_nvenc=False,
                enforce_qa=True,
            )
            info_ext = _probe_json(out_ext)
            v_ext = [s for s in info_ext["streams"] if s["codec_type"] == "video"][0]
            self.assertEqual((v_ext["width"], v_ext["height"]), (640, 360))
            self.assertAlmostEqual(float(info_ext["format"]["duration"]), 0.5, delta=0.15)

            # 4) Godot optional returns None cleanly if project.godot missing
            godot_res = visual_vfx.render_godot_scene_optional(tdir, "res://main.tscn", tdir / "godot.mp4")
            self.assertIsNone(godot_res)


if __name__ == "__main__":
    unittest.main()
