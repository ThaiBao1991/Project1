"""Tests for making_movie.render_pipeline (NVENC/CPU fallback, render_episode, lossless Marathon stitch)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import render_pipeline
from making_movie.ai_media_clients import ZeroKeyMediaClient, estimate_local_depth_map
from making_movie.models import (
    CharacterProfile,
    EpisodePlan,
    ProjectConfig,
    SceneSpec,
    StoryMemory,
    WorldBible,
)


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


_RICH_IMG_CACHE: dict[tuple[int, int], np.ndarray] = {}


def _make_rich_3d_png(out_png: Path, width: int = 1280, height: int = 720, *, shift_x: float = 0.0) -> Path:
    key = (int(width), int(height))
    base_arr = _RICH_IMG_CACHE.get(key)
    if base_arr is None:
        xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
        ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
        base = 0.5 * np.sin(xs * 8.0 + ys * 5.0) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
        subject = np.exp(-(((xs - 0.50) ** 2) / 0.12 + ((ys - 0.38) ** 2) / 0.14))
        folds = np.tanh(20.0 * np.sin(xs * 130.0 + ys * 95.0)) * subject
        fine = (0.55 * np.sin(xs * 520.0 + ys * 390.0) + 0.45 * np.cos(xs * 770.0 - ys * 610.0)) * (
            0.25 + 1.15 * subject
        )
        rng = np.random.default_rng(1991)
        noise = rng.normal(0.0, 16.0, size=(height, width)).astype(np.float32) * (0.20 + 1.45 * subject)
        r = 95.0 + 55.0 * base + 85.0 * folds + 30.0 * fine + noise
        g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 75.0 * folds + 28.0 * fine + noise
        b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 80.0 * folds + 30.0 * fine + noise
        base_arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
        _RICH_IMG_CACHE[key] = base_arr
    shift_px = int(round(float(shift_x) * width))
    arr = np.roll(base_arr, shift_px, axis=1) if shift_px else base_arr
    out_png.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr, mode="RGB").save(out_png, format="PNG", compress_level=1)
    return out_png


def _make_fast_wav(out_audio: Path, dur_sec: float = 0.25, freq_hz: float = 220.0) -> tuple[Path, float, str]:
    wav_p = Path(out_audio).with_suffix(".wav")
    wav_p.parent.mkdir(parents=True, exist_ok=True)
    sr = 44100
    n = max(1, int(round(dur_sec * sr)))
    t = np.arange(n, dtype=np.float64) / float(sr)
    pcm = (0.12 * np.sin(2.0 * np.pi * freq_hz * t) * 32767.0).astype(np.int16)
    inter = np.empty(n * 2, dtype=np.int16)
    inter[0::2] = pcm
    inter[1::2] = pcm
    with wave.open(str(wav_p), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(inter.tobytes())
    return wav_p, float(dur_sec), "mock_wav"


def _make_canonical_clip(
    out_mp4: Path,
    *,
    width: int = 640,
    height: int = 360,
    fps: int = 30,
    duration_sec: float = 2.0,
    color: str = "#1d2d44",
    with_audio: bool = True,
) -> Path:
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-nostdin",
        "-threads",
        "2",
        "-f",
        "lavfi",
        "-i",
        f"color=c={color}:s={width}x{height}:r={fps}:d={duration_sec:.3f}",
    ]
    if with_audio:
        cmd.extend(
            [
                "-f",
                "lavfi",
                "-i",
                f"sine=frequency=220:sample_rate=44100:duration={duration_sec:.3f}",
                "-af",
                "aformat=sample_fmts=fltp:channel_layouts=stereo,volume=0.1",
            ]
        )
    cmd.extend(
        [
            "-c:v",
            "libx264",
            "-preset",
            "superfast",
            "-profile:v",
            "high",
            "-pix_fmt",
            "yuv420p",
            "-r",
            str(fps),
            "-fps_mode",
            "cfr",
            "-video_track_timescale",
            "15360",
        ]
    )
    if with_audio:
        cmd.extend(["-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2", "-shortest"])
    else:
        cmd.append("-an")
    cmd.append(str(out_mp4))

    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        creationflags=_creationflags(),
        timeout=60,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Failed to synthesize clip {out_mp4}: {proc.stderr}")
    return out_mp4


class TestRenderPipeline(unittest.TestCase):
    def test_no_forbidden_imports(self) -> None:
        for forbidden in ("cv2", "scipy", "pytest"):
            self.assertNotIn(forbidden, sys.modules)

    def test_encode_with_nvenc_or_cpu_and_fallback(self) -> None:
        with (
            tempfile.TemporaryDirectory() as td,
            mock.patch("mywork_shared.gpu_mutex.unload_ollama_models", return_value=None),
        ):
            tmp = Path(td)
            out1 = tmp / "enc1.mp4"
            enc1 = render_pipeline.encode_with_nvenc_or_cpu(
                lambda v_args: [
                    "-y",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=#223355:s=320x180:r=15:d=0.4",
                    *v_args,
                    str(out1),
                ],
                prefer_nvenc=True,
                threads=2,
            )
            self.assertIn(enc1, {"h264_nvenc", "libx264"})
            self.assertTrue(out1.is_file())

            # Force NVENC path failure to verify deterministic CPU libx264 fallback
            out2 = tmp / "enc2.mp4"
            with mock.patch.object(
                render_pipeline.GPUMutex,
                "__enter__",
                side_effect=RuntimeError("simulated nvenc failure"),
            ):
                enc2 = render_pipeline.encode_with_nvenc_or_cpu(
                    lambda v_args: [
                        "-y",
                        "-f",
                        "lavfi",
                        "-i",
                        "color=c=#334466:s=320x180:r=15:d=0.4",
                        *v_args,
                        str(out2),
                    ],
                    prefer_nvenc=True,
                    threads=2,
                )
            self.assertEqual(enc2, "libx264")
            self.assertTrue(out2.is_file())

    def test_stitch_marathon_passthrough_and_mismatched_normalization(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            ep1 = _make_canonical_clip(tmp / "ep1.mp4", width=640, height=360, fps=30, duration_sec=1.0, color="#1d2d44", with_audio=True)
            ep2 = _make_canonical_clip(tmp / "ep2.mp4", width=640, height=360, fps=30, duration_sec=1.0, color="#3e5c76", with_audio=True)
            # Non-canonical: 320x240, 24fps, NO audio stream
            ep3 = _make_canonical_clip(tmp / "ep3_raw.mp4", width=320, height=240, fps=24, duration_sec=1.0, color="#f0a500", with_audio=False)

            # Collision guard
            with self.assertRaises(ValueError):
                render_pipeline.stitch_marathon([ep1, ep2], ep1)

            # Empty / missing guards
            with self.assertRaises(ValueError):
                render_pipeline.stitch_marathon([], tmp / "empty.mp4")
            with self.assertRaises(FileNotFoundError):
                render_pipeline.stitch_marathon([tmp / "missing.mp4"], tmp / "m.mp4")

            marathon_out = tmp / "marathon" / "Marathon_Test.mp4"
            res = render_pipeline.stitch_marathon(
                [ep1, ep2, ep3],
                marathon_out,
                target_fps=30,
                threads=2,
                min_free_gib=0.1,
                prefer_nvenc=False,
            )
            self.assertTrue(res.ok)
            self.assertEqual(res.encoder_used, "concat_copy")
            self.assertEqual(res.scene_sources.get("episodes_stitched"), 3)
            self.assertEqual(res.scene_sources.get("passthrough_copy"), 2)
            self.assertEqual(res.scene_sources.get("normalized_once"), 1)
            self.assertTrue(marathon_out.is_file())
            self.assertGreater(res.size_bytes, 1000)
            self.assertAlmostEqual(res.duration_sec, 3.0, delta=0.25)
            self.assertEqual(len(res.qa_frames), 3)
            for qf in res.qa_frames:
                self.assertTrue(Path(qf).is_file())

            info = render_pipeline._probe_stream_info(marathon_out)
            self.assertTrue(
                render_pipeline._is_canonical_episode_stream(info, 640, 360, 30),
                f"Marathon stream not canonical: {info}",
            )
            # Confirm temp .mm_marathon_* directories were cleaned up
            leftover_temps = list(marathon_out.parent.glob(".mm_marathon_*"))
            self.assertEqual(leftover_temps, [])

    def test_render_episode_pipeline_with_mocked_m2_and_cleanup(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="test_m3_ep",
                title="Kiểm Thử M3",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode="zero_quota",
                resolution_profile="720p30",
                subtitle_style="xianxia_bold_outline",
                burn_subtitles=True,
                threads=4,
                min_free_gib=0.1,
            )
            bible = WorldBible(
                project_slug=cfg.project_slug,
                title=cfg.title,
                genre_id=cfg.genre_id,
                characters={
                    "hero": CharacterProfile(
                        char_id="hero",
                        name="Lâm Hạo",
                        voice_role="MaleLead",
                    )
                },
            )
            plan = EpisodePlan(
                episode_num=1,
                title="Tập 1: Khởi Nguyên",
                synopsis="Lâm Hạo bước vào Thanh Vân Sơn.",
                bgm_mood="xianxia_epic",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        scene_tier="TIER_S",
                        speaker_role="MaleLead",
                        speaker_name="Lâm Hạo",
                        narration_text="Lâm Hạo ngẩng đầu nhìn lên đỉnh Thanh Vân Sơn đầy linh khí!",
                        sfx_cues=["bell_chime"],
                        target_duration_sec=2.1,
                    ),
                    SceneSpec(
                        scene_id="scene_002",
                        scene_index=2,
                        scene_tier="TIER_A",
                        speaker_role="Narrator",
                        speaker_name="Narrator",
                        narration_text="Sấm sét rền vang giữa tầng mây tím cuồn cuộn trên đỉnh núi.",
                        sfx_cues=["thunder"],
                        target_duration_sec=2.1,
                    ),
                ],
            )

            def _fake_scan_inbox(_cfg, _ep_num):
                return {}

            def _fake_acquire_visual(scene, _cfg, _bible, _inbox, out_dir, *, waterfall=None):
                p = Path(out_dir) / f"{scene.scene_id}_preview.png"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b"stub")
                return "tier3_procedural", p

            def _fake_render_seg(
                scene,
                visual_asset,
                audio_path=None,
                duration_sec=4.0,
                out_mp4=None,
                *,
                width=1280,
                height=720,
                fps=30,
                preset=None,
                threads=4,
                prefer_nvenc=True,
            ):
                seg = _make_canonical_clip(
                    Path(out_mp4),
                    width=width,
                    height=height,
                    fps=fps,
                    duration_sec=float(duration_sec),
                    color="#1d2d44" if scene.scene_index == 1 else "#3e5c76",
                    with_audio=False,
                )
                return seg, "libx264"

            def _fake_save_storyboard(ep_plan, path):
                p = Path(path)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(ep_plan.to_dict(), ensure_ascii=False), encoding="utf-8")
                return p

            def _fake_update_memory(mem, ep_plan):
                mem.episode_summaries.append(
                    {"episode_num": ep_plan.episode_num, "title": ep_plan.title}
                )
                return mem

            fake_story = SimpleNamespace(
                save_storyboard=_fake_save_storyboard,
                update_story_memory=_fake_update_memory,
            )
            fake_quota = SimpleNamespace(
                scan_inbox_clips=_fake_scan_inbox,
                acquire_scene_visual=_fake_acquire_visual,
            )
            fake_vfx = SimpleNamespace(
                render_scene_video_segment=_fake_render_seg,
                render_godot_scene_optional=lambda *a, **kw: None,
            )

            progress_events: list[tuple[str, float]] = []

            orig_encode_nvenc = render_pipeline.encode_with_nvenc_or_cpu

            def _fast_burn_encode(builder, **kwargs):
                kwargs["prefer_nvenc"] = False
                kwargs["cpu_preset"] = "superfast"
                return orig_encode_nvenc(builder, **kwargs)

            with (
                mock.patch.dict(
                    sys.modules,
                    {
                        "making_movie.story_engine": fake_story,
                        "making_movie.quota_bridge": fake_quota,
                        "making_movie.visual_vfx": fake_vfx,
                    },
                ),
                mock.patch.object(
                    render_pipeline, "encode_with_nvenc_or_cpu", side_effect=_fast_burn_encode
                ),
                mock.patch.object(
                    render_pipeline.audio_engine,
                    "synthesize_scene_voice",
                    side_effect=lambda _txt, _role, out_a, **_kw: _make_fast_wav(out_a, 0.4),
                ),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    progress_cb=lambda msg, frac: progress_events.append((msg, frac)),
                    enforce_qa=False,
                    prefer_nvenc=False,
                )

            self.assertTrue(res.ok)
            self.assertEqual(res.episode_num, 1)
            self.assertTrue(Path(res.output_mp4).is_file())
            self.assertTrue(Path(res.srt_path).is_file())
            self.assertTrue(Path(res.ass_path).is_file())
            self.assertEqual(len(res.qa_frames), 3)
            for qf in res.qa_frames:
                self.assertTrue(Path(qf).is_file())
            self.assertEqual(res.scene_sources.get("tier3_procedural"), 2)
            self.assertGreater(res.duration_sec, 4.0)
            self.assertTrue(progress_events)
            self.assertAlmostEqual(progress_events[-1][1], 1.0)

            info = render_pipeline._probe_stream_info(Path(res.output_mp4))
            self.assertTrue(
                render_pipeline._is_canonical_episode_stream(info, 1280, 720, 30),
                f"Episode output not canonical: {info}",
            )

            proj = data_root / cfg.project_slug
            self.assertTrue((proj / "story_memory.json").is_file())
            self.assertTrue((proj / "logs" / "render_history.jsonl").is_file())
            self.assertFalse(
                (proj / "tmp").exists(),
                "tmp/ scratch directory should be cleaned up after render_episode",
            )

    def test_render_episode_real_m2_no_burn_and_bgm_override(self) -> None:
        from making_movie import audio_engine, quota_bridge, story_engine, visual_vfx  # noqa: F401

        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            custom_bgm = audio_engine.synthesize_procedural_bgm(
                "romantic_soft", 0.5, data_root / "custom_bgm.wav"
            )
            cfg = ProjectConfig(
                project_slug="real_m2_m3_smoke",
                title="Thực Chiến M2+M3",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode="zero_quota",
                resolution_profile="720p30",
                subtitle_style="cinema_classic",
                burn_subtitles=False,
                bgm_override_path=str(custom_bgm),
                threads=4,
                min_free_gib=0.1,
                # Tắt finishing điện ảnh để giữ đường concat_copy (test hồi quy lossless);
                # hành vi letterbox 2.39:1 mặc định được phủ ở tests/test_a3_cinematic_letterbox
                output_aspect_ratio=0.0,
                film_grain_strength=0,
                cinematic_grade=False,
            )
            cfg, bible, _mem = story_engine.init_project(cfg, title="Thực Chiến M2+M3")
            plan = EpisodePlan(
                episode_num=1,
                title="Tập 1: Khởi Đầu",
                synopsis="Lâm Hạo đứng dưới Linh Thụ.",
                bgm_mood="xianxia_epic",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        scene_tier="TIER_S",
                        setting_key="spirit_tree",
                        speaker_role="MaleLead",
                        speaker_name="Lâm Hạo",
                        narration_text="Linh khí cổ thụ chuyển động theo nhịp thở của núi rừng.",
                        vfx_effects=["embers", "spirit_mist"],
                        sfx_cues=["bell_chime"],
                        target_duration_sec=0.5,
                    ),
                    SceneSpec(
                        scene_id="scene_002",
                        scene_index=2,
                        scene_tier="TIER_B",
                        setting_key="ancestral_hall",
                        speaker_role="Narrator",
                        speaker_name="Narrator",
                        narration_text="Ngọn đèn cổ trong tổ đường bỗng bừng sáng rực rỡ.",
                        vfx_effects=["embers"],
                        sfx_cues=[],
                        target_duration_sec=0.5,
                    ),
                ],
            )
            def _mock_0k_gen_img(_self, _prompt, out_path, *, width=1280, height=720, seed=42, **kw):
                p = _make_rich_3d_png(Path(out_path), width=width, height=height, shift_x=(seed % 7) * 0.02)
                return p, "mock_0k_flux"

            depth_cache: dict[tuple[int, int], Path] = {}

            def _mock_0k_est_depth(_self, image_path, out_path, *, width=1280, height=720, **kw):
                import shutil

                key = (int(width), int(height))
                if key not in depth_cache:
                    tpl = data_root / f"_cached_depth_{key[0]}x{key[1]}.png"
                    estimate_local_depth_map(image_path, tpl, width=width, height=height)
                    depth_cache[key] = tpl
                dst = Path(out_path)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(depth_cache[key], dst)
                return dst, "local_depth_smooth"

            with (
                mock.patch.object(ZeroKeyMediaClient, "generate_image", _mock_0k_gen_img),
                mock.patch.object(ZeroKeyMediaClient, "estimate_depth", _mock_0k_est_depth),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "generate_i2v",
                    return_value=(None, "i2v_unavailable_fallback_depth3d"),
                ),
                mock.patch.object(story_engine, "ensure_character_portraits", return_value={}),
                mock.patch("making_movie.quota_bridge.check_image_quality", return_value={}),
                mock.patch.object(
                    audio_engine,
                    "synthesize_scene_voice",
                    side_effect=lambda _txt, _role, out_a, **_kw: _make_fast_wav(out_a, 0.05),
                ),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=False,
                    prefer_nvenc=False,
                )
            self.assertTrue(res.ok)
            self.assertEqual(res.encoder_used, "concat_copy")
            self.assertTrue(Path(res.output_mp4).is_file())
            self.assertTrue(Path(res.srt_path).is_file())
            self.assertTrue(Path(res.ass_path).is_file())
            self.assertEqual(len(res.qa_frames), 3)
            self.assertEqual(res.scene_sources.get("tier0_ai_depth3d"), 2)
            info = render_pipeline._probe_stream_info(Path(res.output_mp4))
            self.assertTrue(
                render_pipeline._is_canonical_episode_stream(info, 1280, 720, 30),
                f"Real M2+M3 episode stream not canonical: {info}",
            )
            self.assertFalse((data_root / cfg.project_slug / "tmp").exists())


if __name__ == "__main__":
    unittest.main()
