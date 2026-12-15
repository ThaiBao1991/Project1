"""Gate 2 Challenger boundary, edge-case, and bug regression tests for MakingMovie Studio."""

from __future__ import annotations

import base64
import gc
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
import wave
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image, ImageDraw
from mywork_shared import SmartAIRouter, sanitize_geometry
from mywork_shared.media_waterfall import FFMPEG_BIN, MediaWaterfall

import cli
from making_movie import (
    audio_engine,
    flow_browser_bridge,
    flow_browser_launcher,
    flow_studio_bridge,
    quota_bridge,
    story_engine,
    subtitle_engine,
    visual_vfx,
)
from making_movie.ai_media_clients import ZeroKeyMediaClient, estimate_local_depth_map
from making_movie.models import ProjectConfig, QuotaMode, SceneSpec, SceneTier
from making_movie.presets import BUILTIN_PRESETS


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _write_tone_wav(
    path: Path, freq_hz: float, dur_sec: float, amp: float = 0.28, sr: int = 44100
) -> Path:
    n = max(1, int(round(dur_sec * sr)))
    t = np.arange(n, dtype=np.float64) / float(sr)
    sig = amp * np.sin(2.0 * np.pi * freq_hz * t)
    pcm = (np.clip(sig, -0.99, 0.99) * 32767.0).astype(np.int16)
    inter = np.empty(n * 2, dtype=np.int16)
    inter[0::2] = pcm
    inter[1::2] = pcm
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(inter.tobytes())
    return path


def _decode_audio_mono_f32(media_path: Path, sr: int = 44100) -> np.ndarray:
    proc = subprocess.run(
        [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-i",
            str(media_path),
            "-ac",
            "1",
            "-ar",
            str(sr),
            "-f",
            "f32le",
            "pipe:1",
        ],
        capture_output=True,
        check=True,
        creationflags=_creationflags(),
        timeout=30,
    )
    return np.frombuffer(proc.stdout, dtype=np.float32)


_RICH_IMG_CACHE: dict[tuple[int, int], np.ndarray] = {}


def _make_rich_3d_png(out_png: Path, width: int = 1280, height: int = 720) -> Path:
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
        rng = np.random.default_rng(2026)
        noise = rng.normal(0.0, 16.0, size=(height, width)).astype(np.float32) * (0.20 + 1.45 * subject)
        r = 95.0 + 55.0 * base + 85.0 * folds + 30.0 * fine + noise
        g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 75.0 * folds + 28.0 * fine + noise
        b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 80.0 * folds + 30.0 * fine + noise
        base_arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
        _RICH_IMG_CACHE[key] = base_arr
    out_png.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(base_arr, mode="RGB").save(out_png, format="PNG", compress_level=1)
    return out_png


def _tone_energy(samples: np.ndarray, target_hz: float, sr: int = 44100) -> float:
    if samples.size < 512:
        return 0.0
    win = samples * np.hanning(samples.size)
    spec = np.abs(np.fft.rfft(win))
    freqs = np.fft.rfftfreq(samples.size, d=1.0 / sr)
    band = (freqs >= target_hz - 25.0) & (freqs <= target_hz + 25.0)
    return float(spec[band].max()) if np.any(band) else 0.0


class TestChallengerBugRegressions(unittest.TestCase):
    """Reproducible bug probes discovered during Gate 2 adversarial review."""

    def test_audio_mix_scene_with_sfx_keeps_voice_and_sfx_inputs_aligned(self) -> None:
        """Bug probe: scene 0 having sfx_cues must NOT shift scene 1's voice into SFX bus."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            v1 = _write_tone_wav(tmp / "v1_350hz.wav", 350.0, 1.0, amp=0.30)
            v2 = _write_tone_wav(tmp / "v2_900hz.wav", 900.0, 1.0, amp=0.30)
            silent_bgm = _write_tone_wav(tmp / "bgm_silent.wav", 100.0, 2.0, amp=0.0)
            sfx_dir = tmp / "sfx"
            _write_tone_wav(sfx_dir / "sfx_bell_chime.wav", 2200.0, 0.4, amp=0.30)

            out_m4a = tmp / "aligned_mix.m4a"
            audio_engine.build_episode_audio_mix(
                [
                    (v1, 1.0, 1.0, ["bell_chime"]),
                    (v2, 1.0, 1.0, []),
                ],
                silent_bgm,
                out_m4a,
                sfx_dir=sfx_dir,
                threads=2,
            )

            samples = _decode_audio_mono_f32(out_m4a, sr=44100)
            # First half (0.2s..0.8s) = Scene 1: must contain 350Hz (v1), NOT 900Hz (v2)
            seg1 = samples[int(0.2 * 44100) : int(0.8 * 44100)]
            # Second half (1.2s..1.8s) = Scene 2: must contain 900Hz (v2), NOT 2200Hz (sfx from scene 1)
            seg2 = samples[int(1.2 * 44100) : int(1.8 * 44100)]

            e1_v1 = _tone_energy(seg1, 350.0)
            e1_v2 = _tone_energy(seg1, 900.0)
            e2_v2 = _tone_energy(seg2, 900.0)
            e2_sfx = _tone_energy(seg2, 2200.0)

            self.assertGreater(e1_v1, 500.0, "Scene 1 voice (350Hz) missing in Scene 1 window")
            self.assertLess(e1_v2, e1_v1 * 0.1, "Scene 2 voice (900Hz) leaked into Scene 1!")
            self.assertGreater(e2_v2, 500.0, "Scene 2 voice (900Hz) missing in Scene 2 window!")
            self.assertLess(e2_sfx, e2_v2 * 0.1, "Scene 1 SFX (2200Hz) misplaced into Scene 2!")

    def test_inbox_clips_case_insensitive_and_video_over_image_priority(self) -> None:
        """Bug probe: uppercase SCENE_001.MP4 must match scene_001 and beat scene_001.png."""
        with tempfile.TemporaryDirectory() as td:
            cfg = ProjectConfig(project_slug="case_inbox", data_root=td)
            cfg, bible, _ = story_engine.init_project(cfg, title="Case Inbox")
            ep_inbox = Path(td) / "case_inbox" / "episodes" / "ep_001" / "inbox_clips"
            ep_inbox.mkdir(parents=True, exist_ok=True)

            vid1 = ep_inbox / "SCENE_001.MP4"
            img1 = ep_inbox / "scene_001.png"
            vid2 = ep_inbox / "SCENE_002.MP4"
            vid1.write_bytes(b"mp4-1")
            img1.write_bytes(b"png-1")
            vid2.write_bytes(b"mp4-2")

            inbox_map = quota_bridge.scan_inbox_clips(cfg, 1)
            t1, a1 = quota_bridge.acquire_scene_visual(
                SceneSpec(scene_id="scene_001", scene_index=1),
                cfg,
                bible,
                inbox_map,
                Path(td) / "assets",
            )
            t2, a2 = quota_bridge.acquire_scene_visual(
                SceneSpec(scene_id="scene_002", scene_index=2),
                cfg,
                bible,
                inbox_map,
                Path(td) / "assets",
            )
            self.assertEqual(t1, "tier2_inbox")
            self.assertEqual(Path(a1).name.lower(), "scene_001.mp4")
            self.assertEqual(t2, "tier2_inbox")
            self.assertEqual(Path(a2).name.lower(), "scene_002.mp4")

    def test_portrait_inbox_image_renders_without_aspect_distortion(self) -> None:
        """Bug probe: 9:16 portrait PNG with 1:1 square must not stretch 3.16x in 16:9 output."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            portrait_png = tmp / "portrait_9_16.png"
            im = Image.new("RGB", (360, 640), (16, 18, 28))
            ImageDraw.Draw(im).rectangle([90, 230, 270, 410], fill=(255, 255, 255))
            im.save(portrait_png)

            sc = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                camera_motion="zoom_in",
                vfx_effects=[],
            )
            seg_mp4 = tmp / "portrait_to_16_9.mp4"
            visual_vfx.render_scene_video_segment(
                sc,
                portrait_png,
                audio_path=None,
                duration_sec=0.4,
                out_mp4=seg_mp4,
                width=640,
                height=360,
                fps=30,
                preset=BUILTIN_PRESETS["xianxia_3d_cg"],
                threads=2,
                prefer_nvenc=False,
                enforce_qa=False,
            )
            frame_png = tmp / "frame_mid.png"
            subprocess.run(
                [FFMPEG_BIN, "-y", "-hide_banner", "-nostdin", "-ss", "0.2", "-i", str(seg_mp4), "-frames:v", "1", str(frame_png)],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
            )
            arr = np.asarray(Image.open(frame_png).convert("RGB"))
            white = (arr[:, :, 0] > 200) & (arr[:, :, 1] > 200) & (arr[:, :, 2] > 200)
            ys, xs = np.where(white)
            self.assertGreater(xs.size, 0, "Centered white square missing from rendered frame")
            box_w = int(xs.max() - xs.min() + 1)
            box_h = int(ys.max() - ys.min() + 1)
            aspect = box_w / max(1, box_h)
            self.assertAlmostEqual(
                aspect,
                1.0,
                delta=0.18,
                msg=f"Portrait image stretched/distorted: 1:1 box became {box_w}x{box_h} (aspect={aspect:.2f})",
            )

    def test_ass_subtitle_renders_literal_braces_without_swallowing_text(self) -> None:
        """Bug probe: literal '{...}' in dialogue must render visibly in ASS instead of being hidden."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            sc = SceneSpec(scene_id="scene_001", scene_index=1, narration_text="{THANH VÂN}")
            cues = subtitle_engine.build_subtitle_cues([sc], [1.0])
            ass_path = subtitle_engine.write_ass(cues, tmp / "braces.ass", width=640, height=360)

            raw_mp4 = tmp / "raw.mp4"
            burned_mp4 = tmp / "burned.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=#000000:s=640x360:r=15:d=0.6",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    str(raw_mp4),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
            )
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-i",
                    str(raw_mp4),
                    "-vf",
                    subtitle_engine.ffmpeg_ass_filter_expr(ass_path),
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    str(burned_mp4),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
            )
            frame_png = tmp / "check.png"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-ss",
                    "0.3",
                    "-i",
                    str(burned_mp4),
                    "-frames:v",
                    "1",
                    str(frame_png),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
            )
            arr = np.asarray(Image.open(frame_png).convert("RGB"))
            self.assertGreater(
                int(arr.max()),
                180,
                "Literal '{THANH VÂN}' was swallowed by libass as an ASS override tag!",
            )

    def test_audio_voice_retry_survives_winerror32_unlink_permission_error(self) -> None:
        """Bug probe: transient Windows WinError 32 PermissionError during unlink must not crash retry/fallback."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            valid_mp3 = tmp / "sample_valid.mp3"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=frequency=440:sample_rate=44100:duration=0.5",
                    "-c:a",
                    "libmp3lame",
                    "-b:a",
                    "128k",
                    str(valid_mp3),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=30,
            )
            valid_bytes = valid_mp3.read_bytes()

            orig_unlink = Path.unlink

            def _winerror32_unlink(self_path: Path, missing_ok: bool = False) -> None:
                if ".try" in self_path.name and self_path.suffix.lower() == ".mp3":
                    err = PermissionError(13, "The process cannot access the file because it is being used by another process")
                    err.winerror = 32
                    raise err
                return orig_unlink(self_path, missing_ok=missing_ok)

            # Case 1: Attempt 1 fails & hits WinError 32 on .try1.mp3 unlink; Attempt 2 succeeds on .try2.mp3
            calls_case1: list[str] = []

            class _FailOnceThenOk:
                def __init__(self, *, text: str, voice: str, rate: str, pitch: str) -> None:
                    calls_case1.append(f"{voice}:{rate}:{pitch}")

                async def save(self, path: str) -> None:
                    if len(calls_case1) == 1:
                        Path(path).write_bytes(b"locked-partial")
                        raise RuntimeError("transient edge-tts error on attempt 1")
                    Path(path).write_bytes(valid_bytes)

            fake_mod1 = mock.MagicMock()
            fake_mod1.Communicate = _FailOnceThenOk
            out_case1 = tmp / "locked_retry.mp3"
            with (
                mock.patch.dict(sys.modules, {"edge_tts": fake_mod1}),
                mock.patch("making_movie.audio_engine.time.sleep"),
                mock.patch.object(Path, "unlink", _winerror32_unlink),
            ):
                actual1, dur1, backend1 = audio_engine.synthesize_scene_voice(
                    "Kiểm tra khóa tệp WinError 32 khi thử lại lần hai.",
                    "MaleLead",
                    out_case1,
                    allow_network_tts=True,
                    tts_timeout_sec=5.0,
                )

            self.assertEqual(len(calls_case1), 2)
            self.assertEqual(backend1, "edge_tts")
            self.assertTrue(actual1.is_file())
            self.assertGreater(dur1, 0.2)

            # Case 2: All 3 attempts fail & every unlink raises WinError 32 -> clean .wav fallback
            calls_case2: list[tuple[str, str, str]] = []

            class _AlwaysFailLocked:
                def __init__(self, *, text: str, voice: str, rate: str, pitch: str) -> None:
                    calls_case2.append((voice, rate, pitch))

                async def save(self, path: str) -> None:
                    Path(path).write_bytes(b"locked-partial")
                    raise TimeoutError("simulated timeout")

            fake_mod2 = mock.MagicMock()
            fake_mod2.Communicate = _AlwaysFailLocked
            out_case2 = tmp / "locked_fallback.mp3"
            with (
                mock.patch.dict(sys.modules, {"edge_tts": fake_mod2}),
                mock.patch("making_movie.audio_engine.time.sleep"),
                mock.patch.object(Path, "unlink", _winerror32_unlink),
            ):
                actual2, dur2, backend2 = audio_engine.synthesize_scene_voice(
                    "Kiểm tra chuyển sang wav khi mọi lần thử đều bị khóa tệp.",
                    "Villain",
                    out_case2,
                    allow_network_tts=True,
                    tts_timeout_sec=5.0,
                )

            self.assertEqual(len(calls_case2), 3)
            self.assertEqual(calls_case2[2][1:], ("+0%", "+0Hz"))
            self.assertEqual(backend2, "offline_cadence_wav")
            self.assertEqual(actual2.suffix.lower(), ".wav")
            self.assertTrue(actual2.is_file())
            self.assertGreaterEqual(dur2, 2.5)

    def test_novel_utf8_bom_preserves_first_chapter(self) -> None:
        """Bug probe: UTF-8 BOM at start of novel must not cause Chương 1 to be dropped."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            cfg = ProjectConfig(
                project_slug="bom_novel",
                data_root=str(tmp),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="BOM Novel")
            novel_p = tmp / "novel_bom.txt"
            novel_p.write_bytes(
                (
                    "\ufeffChương 1: Khởi Đầu Độc Nhất\nLâm Hạo bước vào sương mù.\n\n"
                    "Chương 2: Chiến Đấu Đỉnh Cao\nTô Linh Nhi dựng kết giới.\n\n"
                    "Chương 3: Kết Thúc\nThanh Vân Sơn bình yên trở lại.\n"
                ).encode("utf-8")
            )
            _, plans, _ = story_engine.plan_episodes_from_novel(
                cfg,
                bible,
                mem,
                novel_p,
                max_episodes=3,
                scenes_per_episode=4,
            )
            self.assertEqual(len(plans), 3)
            self.assertIn("Khởi Đầu Độc Nhất", plans[0].title)
            self.assertIn("Chiến Đấu Đỉnh Cao", plans[1].title)
            self.assertIn("Kết Thúc", plans[2].title)

    def test_hybrid_router_non_dict_scenes_falls_back_to_offline(self) -> None:
        """Bug probe: hybrid router returning non-dict items in scenes must fall back instead of 0-scene plan."""
        with tempfile.TemporaryDirectory() as td:
            cfg = ProjectConfig(
                project_slug="bad_router_scenes",
                data_root=td,
                quota_mode=QuotaMode.HYBRID_QUOTA.value,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="Bad Router Scenes")

            class _MalformedScenesRouter:
                def generate(self, *_args, **_kwargs):
                    return {
                        "ok": True,
                        "text": json.dumps(
                            {"episodes": [{"title": "Broken", "scenes": ["not_a_dict"]}]}
                        ),
                    }

            _, plans, _ = story_engine.plan_episodes_from_idea(
                cfg,
                bible,
                mem,
                "Thiên Kiếp Thanh Vân",
                num_episodes=1,
                scenes_per_episode=4,
                router=_MalformedScenesRouter(),  # type: ignore[arg-type]
            )
            self.assertEqual(len(plans), 1)
            self.assertEqual(len(plans[0].scenes), 4)

    def test_audio_mix_limiter_prevents_full_scale_clipping(self) -> None:
        """Bug probe: alimiter=limit=0.95 must cap peaks <= 0.96 instead of auto-leveling to 1.0 clipping."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            v_loud = _write_tone_wav(tmp / "voice_loud.wav", 440.0, 2.0, amp=0.75)
            bgm = audio_engine.synthesize_procedural_bgm(
                "battle_intense", 2.0, tmp / "bgm.wav"
            )
            out_wav = tmp / "mix_no_clip.wav"
            audio_engine.build_episode_audio_mix(
                [(v_loud, 2.0, 2.0, ["thunder", "sword_slash"])],
                bgm,
                out_wav,
                sfx_dir=tmp / "sfx",
                threads=2,
            )
            with wave.open(str(out_wav), "rb") as wf:
                pcm = (
                    np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(
                        np.float64
                    )
                    / 32768.0
                )
            clipped = int(np.sum(np.abs(pcm) >= 0.999))
            self.assertEqual(
                clipped,
                0,
                f"Audio mix clipped {clipped} samples (>=0.999); peak={float(np.max(np.abs(pcm))):.4f}",
            )

    def test_app_save_secrets_preserves_multiple_same_prefix_gemini_keys(self) -> None:
        """Bug probe (BUG-1): appending a 3rd AIza... key after loading masked UI must preserve all 3 keys in order."""
        import time

        import app
        from making_movie import secrets_store

        k1 = "AIzaKeyAlpha1111111"
        k2 = "AIzaKeyBeta2222222"
        k3 = "AIzaKeyGamma3333333"

        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            secrets_store.save_secrets(
                secrets_store.SecretsConfig(gemini_api_keys=[k1, k2]),
                data_root,
            )
            studio = app.MakingMovieStudioApp()
            try:
                studio.root.withdraw()
                studio.var_data_root.set(str(data_root))
                studio._load_secrets_into_ui()

                displayed = studio.var_secret_gemini.get()
                self.assertEqual(displayed, "AIza...****, AIza...****")

                studio.var_secret_gemini.set(f"{displayed}, {k3}")
                studio._on_save_secrets()
                deadline = time.monotonic() + 8.0
                while time.monotonic() < deadline:
                    studio.dispatcher._drain()
                    studio.root.update_idletasks()
                    with studio._busy_lock:
                        busy = studio._is_busy
                    if not busy and k3 not in studio.var_secret_gemini.get():
                        break
                    time.sleep(0.005)
                studio.dispatcher._drain()
                studio.root.update_idletasks()

                reloaded = secrets_store.load_secrets(data_root)
                self.assertEqual(reloaded.gemini_api_keys, [k1, k2, k3])
                self.assertEqual(studio.var_secret_gemini.get(), "AIza...****, AIza...****, AIza...****")
                self.assertNotIn(k1, studio.var_secrets_status.get())
                self.assertNotIn(k2, studio.var_secrets_status.get())
                self.assertNotIn(k3, studio.var_secrets_status.get())
            finally:
                studio.dispatcher.stop()
                try:
                    studio.root.destroy()
                except Exception:
                    pass
                gc.collect()


class TestChallengerBoundaryContracts(unittest.TestCase):
    """Verified boundary & edge-case checks across all 6 challenge areas."""

    def test_subtitle_unicode_and_special_paths(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            sc = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                narration_text="Lâm Hạo bước qua Thanh Vân Sơn\n青云山巅灵气骤然爆发！",
            )
            cues = subtitle_engine.build_subtitle_cues([sc], [2.0])
            raw_mp4 = tmp / "bg.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=#11111b:s=320x180:r=15:d=0.4",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    str(raw_mp4),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
            )

            for folder in ("dir with spaces, and commas", "Thanh Vân 青云", "dir [1]; test"):
                sub_dir = tmp / folder
                sub_dir.mkdir(parents=True, exist_ok=True)
                srt_p = subtitle_engine.write_srt(cues, sub_dir / "sub.srt")
                ass_p = subtitle_engine.write_ass(cues, sub_dir / "sub.ass")
                self.assertIn("Lâm Hạo", srt_p.read_text(encoding="utf-8"))
                self.assertFalse(ass_p.read_bytes().startswith(b"\xef\xbb\xbf"))

                out_p = tmp / f"{folder}.mp4"
                proc = subprocess.run(
                    [
                        FFMPEG_BIN,
                        "-y",
                        "-hide_banner",
                        "-nostdin",
                        "-i",
                        str(raw_mp4),
                        "-vf",
                        subtitle_engine.ffmpeg_ass_filter_expr(ass_p),
                        "-c:v",
                        "libx264",
                        "-preset",
                        "ultrafast",
                        "-pix_fmt",
                        "yuv420p",
                        str(out_p),
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    creationflags=_creationflags(),
                )
                self.assertEqual(proc.returncode, 0, f"Path {folder!r} failed: {proc.stderr}")

    def test_zero_quota_ignores_present_api_keys(self) -> None:
        env_keys = {
            "GEMINI_API_KEY": "fake-gemini-key",
            "GEMINI_API_KEYS": "fake-gemini-1,fake-gemini-2",
            "CLOUDFLARE_ACCOUNT_ID": "fake-cf-account",
            "CLOUDFLARE_API_TOKEN": "fake-cf-token",
            "PEXELS_API_KEY": "fake-pexels-key",
        }
        with tempfile.TemporaryDirectory() as td, mock.patch.dict(os.environ, env_keys):
            tmp = Path(td)
            cfg = ProjectConfig(
                project_slug="zero_trap", data_root=str(tmp), quota_mode=QuotaMode.ZERO_QUOTA.value
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="Zero Trap")

            fake_router = mock.MagicMock(spec=SmartAIRouter)
            fake_router.generate.side_effect = AssertionError("Router called in zero_quota!")

            story_engine.plan_episodes_from_idea(
                cfg, bible, mem, "Thiên Kiếp", num_episodes=1, scenes_per_episode=4, router=fake_router
            )
            novel_p = tmp / "novel.txt"
            novel_p.write_text("Chương 1: Khởi\nLâm Hạo.\n\nChương 2: Chiến\nTô Linh Nhi.", encoding="utf-8")
            story_engine.plan_episodes_from_novel(
                cfg, bible, mem, novel_p, max_episodes=1, scenes_per_episode=4, router=fake_router
            )
            fake_router.generate.assert_not_called()

            img_cache_0k: dict[tuple[int, int], Path] = {}
            depth_cache_0k: dict[tuple[int, int], Path] = {}

            class _Fake0KClient:
                def generate_image(self, prompt, out_path, *, width=1280, height=720, **kw):
                    key = (int(width), int(height))
                    if key not in img_cache_0k:
                        img_cache_0k[key] = _make_rich_3d_png(
                            tmp / f"_cached_0k_{key[0]}x{key[1]}.png", width, height
                        )
                    dst = Path(out_path)
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(img_cache_0k[key], dst)
                    return dst, "mock_0k_flux"

                def estimate_depth(self, image_path, out_path, *, width=1280, height=720, **kw):
                    key = (int(width), int(height))
                    if key not in depth_cache_0k:
                        tpl = tmp / f"_cached_depth_{key[0]}x{key[1]}.png"
                        estimate_local_depth_map(image_path, tpl, width=width, height=height)
                        depth_cache_0k[key] = tpl
                    dst = Path(out_path)
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(depth_cache_0k[key], dst)
                    return dst, "local_depth_smooth"

                def generate_i2v(self, *a, **kw):
                    return None, "i2v_unavailable_fallback_depth3d"

            with (
                mock.patch("making_movie.quota_bridge.check_image_quality", return_value={}),
                mock.patch("making_movie.quota_bridge.get_resolution_dims", return_value=(320, 180, 30)),
            ):
                for tier_val in (SceneTier.TIER_S.value, SceneTier.TIER_A.value, SceneTier.TIER_B.value):
                    sc = SceneSpec(scene_id=f"s_{tier_val}", scene_index=1, scene_tier=tier_val)
                    with (
                        mock.patch.object(quota_bridge, "MediaWaterfall", side_effect=AssertionError("No MediaWaterfall")),
                        mock.patch("google.genai.Client", side_effect=AssertionError("No google.genai")),
                        mock.patch.object(
                            flow_browser_bridge,
                            "is_chrome_debug_port_open",
                            side_effect=AssertionError("No Selenium Chrome bridge in zero_quota"),
                        ),
                    ):
                        src, _ = quota_bridge.acquire_scene_visual(
                            sc,
                            cfg,
                            bible,
                            {},
                            tmp / "assets",
                            ai_client=_Fake0KClient(),  # type: ignore[arg-type]
                        )
                        self.assertEqual(src, "tier0_ai_depth3d")

            rich_320_png = _make_rich_3d_png(tmp / "rich_320.png", 320, 180)
            seg_320_tpl = tmp / "seg_320_tpl.mp4"

            def _fake_render_seg_320(sc, va, audio_path=None, duration_sec=0.2, out_mp4=Path("s.mp4"), **kw):
                if not seg_320_tpl.is_file():
                    subprocess.run(
                        [
                            FFMPEG_BIN,
                            "-y",
                            "-nostdin",
                            "-loop",
                            "1",
                            "-i",
                            str(rich_320_png),
                            "-t",
                            f"{float(duration_sec):.3f}",
                            "-r",
                            "30",
                            "-c:v",
                            "libx264",
                            "-preset",
                            "superfast",
                            "-profile:v",
                            "high",
                            "-pix_fmt",
                            "yuv420p",
                            "-video_track_timescale",
                            "15360",
                            str(seg_320_tpl),
                        ],
                        capture_output=True,
                        check=True,
                        creationflags=_creationflags(),
                    )
                shutil.copy2(seg_320_tpl, out_mp4)
                return Path(out_mp4), "libx264"

            # Verify cli.py demo-pilot makes 0 API calls even with all keys present
            with (
                mock.patch.object(SmartAIRouter, "generate", side_effect=AssertionError("No SmartAIRouter")),
                mock.patch.object(MediaWaterfall, "generate_cloudflare_flux", side_effect=AssertionError("No CF")),
                mock.patch.object(MediaWaterfall, "fetch_pexels_photo", side_effect=AssertionError("No Pexels")),
                mock.patch("google.genai.Client", side_effect=AssertionError("No genai")),
                mock.patch.object(
                    flow_browser_bridge,
                    "is_chrome_debug_port_open",
                    side_effect=AssertionError("No Chrome bridge in zero_quota"),
                ),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "generate_image",
                    side_effect=lambda *a, **kw: _Fake0KClient().generate_image(
                        a[0],
                        a[1],
                        width=min(256, int(kw.get("width", 256))),
                        height=min(256, int(kw.get("height", 256))),
                    ),
                ),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "estimate_depth",
                    side_effect=lambda *a, **kw: _Fake0KClient().estimate_depth(a[0], a[1], width=320, height=180),
                ),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "generate_i2v",
                    return_value=(None, "i2v_unavailable_fallback_depth3d"),
                ),
                mock.patch.object(story_engine, "_scene_duration_floor", return_value=0.3),
                mock.patch("making_movie.quota_bridge.check_image_quality", return_value={}),
                mock.patch("making_movie.quota_bridge.export_google_flow_pack", side_effect=lambda c, b, ep, **kw: tmp / f"pack_{ep.episode_num}"),
                mock.patch("making_movie.visual_qa_gate.check_image_quality", return_value={}),
                mock.patch("making_movie.visual_qa_gate.check_video_segment_quality", return_value={}),
                mock.patch("mywork_shared.gpu_mutex.unload_ollama_models", return_value=None),
                mock.patch.object(
                    audio_engine,
                    "synthesize_scene_voice",
                    side_effect=lambda txt, role, out_p, **kw: (
                        _write_tone_wav(Path(out_p).with_suffix(".wav"), 220.0, 0.1, amp=0.05),
                        0.1,
                        "mock_wav",
                    ),
                ),
                mock.patch("making_movie.render_pipeline.get_resolution_dims", return_value=(320, 180, 30)),
                mock.patch("making_movie.render_pipeline.extract_qa_frames", return_value=[]),
                mock.patch(
                    "making_movie.render_pipeline.encode_with_nvenc_or_cpu",
                    side_effect=lambda builder, prefer_nvenc=True, threads=4: "libx264"
                    if subprocess.run(
                        builder(["-c:v", "libx264", "-preset", "superfast", "-profile:v", "high", "-pix_fmt", "yuv420p"]),
                        capture_output=True,
                    ).returncode
                    == 0
                    else "fail",
                ),
                mock.patch.object(visual_vfx, "render_scene_video_segment", side_effect=_fake_render_seg_320),
            ):
                rc = cli.main(
                    [
                        "demo-pilot",
                        "--slug",
                        "zq_cli_trap",
                        "--data-root",
                        str(tmp / "cli_data"),
                        "--scenes",
                        "2",
                        "--target-sec",
                        "0.5",
                        "--offline-tts",
                        "--min-free-gib",
                        "0.1",
                    ]
                )
                self.assertEqual(rc, 0)

    def test_audio_short_voice_clamp_and_custom_mono_bgm(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            v_tiny = _write_tone_wav(tmp / "tiny.wav", 440.0, 0.03)
            v_short = _write_tone_wav(tmp / "short.wav", 550.0, 0.08)

            # Custom mono 22050Hz BGM shorter than episode
            mono_bgm = tmp / "mono_bgm.wav"
            n = int(0.4 * 22050)
            t = np.arange(n) / 22050.0
            pcm = (0.2 * np.sin(2.0 * np.pi * 180.0 * t) * 32767.0).astype(np.int16)
            with wave.open(str(mono_bgm), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(22050)
                wf.writeframes(pcm.tobytes())

            out_m4a = tmp / "short_bgm_mix.m4a"
            res = audio_engine.build_episode_audio_mix(
                [
                    (v_tiny, 0.03, 0.10, []),
                    (v_short, 0.08, 0.50, ["bell_chime", "sword_slash"]),
                ],
                mono_bgm,
                out_m4a,
                sfx_dir=tmp / "sfx",
                threads=2,
            )
            self.assertTrue(res.is_file())
            self.assertGreater(res.stat().st_size, 1000)

    def test_shorts_9_16_and_1080p_depth3d_and_ass(self) -> None:
        from concurrent.futures import ThreadPoolExecutor

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            preset = BUILTIN_PRESETS["xianxia_3d_cg"]

            def _run_dim(dim: tuple[int, int]) -> tuple[int, int, Path, Path, Path]:
                w, h = dim
                rich_png = _make_rich_3d_png(tmp / f"rich_{w}x{h}.png", width=w, height=h)
                depth_png = estimate_local_depth_map(
                    rich_png, tmp / f"depth_{w}x{h}.png", width=w, height=h
                )
                sc = SceneSpec(
                    scene_id=f"sc_{w}x{h}",
                    scene_index=1,
                    setting_key="rainy_sword_night",
                    characters_present=["lam_hao"],
                    narration_text="Lâm Hạo xuất chiêu Thanh Vân Phá Thiên giữa màn đêm!",
                    vfx_effects=["embers", "sword_aura"],
                )
                out_mp4 = tmp / f"depth3d_{w}x{h}.mp4"
                rendered, _enc = visual_vfx.render_depth_3d_motion_clip(
                    rich_png,
                    depth_png,
                    sc,
                    out_mp4,
                    duration_sec=0.25,
                    width=w,
                    height=h,
                    fps=12,
                    preset=preset,
                    camera_trajectory="slow_push_in",
                    threads=4,
                    prefer_nvenc=False,
                    enforce_qa=True,
                )
                cues = subtitle_engine.build_subtitle_cues([sc], [2.0])
                ass_p = subtitle_engine.write_ass(cues, tmp / f"sub_{w}x{h}.ass", width=w, height=h)
                return w, h, rendered, depth_png, ass_p

            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(_run_dim, ((720, 1280), (1920, 1080))))

            for w, h, rendered, depth_png, ass_p in results:
                self.assertTrue(rendered.is_file())
                with Image.open(depth_png) as dim:
                    self.assertEqual(dim.size, (w, h))
                ass_txt = ass_p.read_text(encoding="utf-8")
                self.assertIn(f"PlayResX: {w}", ass_txt)
                self.assertIn(f"PlayResY: {h}", ass_txt)

    def test_app_headless_import_geometry_and_bat_crlf(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                "-X",
                "utf8",
                "-c",
                "import tkinter, app; assert tkinter._default_root is None",
            ],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(sanitize_geometry(" 1280 x 800 "), "1280x800")
        self.assertEqual(sanitize_geometry("1280 x 800 + 10 + 20"), "1280x800+10+20")

        bat_bytes = (repo_root / "Run_MakingMovieStudio.bat").read_bytes()
        self.assertTrue(bat_bytes.isascii())
        self.assertIn(b"\r\n", bat_bytes)
        self.assertNotIn(b"\n", bat_bytes.replace(b"\r\n", b""))


class TestChallengerV3Regressions(unittest.TestCase):
    """Permanent V3 Gate 2 challenger regression probes (< 2s total)."""

    @staticmethod
    def _post_bridge_json(
        url: str, token: str, payload: dict
    ) -> tuple[int, dict]:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                flow_studio_bridge.TOKEN_HEADER: token,
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=5.0) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            try:
                return exc.code, json.loads(exc.read().decode("utf-8"))
            finally:
                exc.close()

    def test_flow_bridge_unclaimed_empty_slot_and_invalid_b64_guards(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            dr = Path(td)
            flow_browser_launcher.create_slot("slot_1", data_root=dr)
            br = flow_studio_bridge.FlowStudioBridge(
                port=0, bridge_token="v3_guard_tok", data_root=dr
            )
            br.start()
            try:
                base = f"http://127.0.0.1:{br.port}"
                self._post_bridge_json(
                    f"{base}/api/flow/heartbeat",
                    "v3_guard_tok",
                    {"slot_id": "slot_1"},
                )

                # 1) Unclaimed pending job_id -> HTTP 400 job_not_inflight, _pending stays intact
                jid_pending = br.push_job({"prompt": "unclaimed guard"})
                code_u, body_u = self._post_bridge_json(
                    f"{base}/api/flow/result",
                    "v3_guard_tok",
                    {
                        "job_id": jid_pending,
                        "slot_id": "slot_1",
                        "ok": True,
                        "video_b64": base64.b64encode(b"MP4").decode("ascii"),
                    },
                )
                self.assertEqual(code_u, 400)
                self.assertEqual(body_u.get("error"), "job_not_inflight")
                self.assertEqual([j["job_id"] for j in br._pending], [jid_pending])

                # 2) Empty slot_id="" never writes last_error or cooldown_until onto slot_1
                jid_empty = br.push_job({"prompt": "empty slot guard"})
                with br._queue_cond:
                    job_d = br._pending.pop()
                    br._inflight[jid_empty] = {
                        "job_id": jid_empty,
                        "slot_id": "",
                        "started_at": time.time(),
                        "last_heartbeat": time.time(),
                        "_requeue_count": 0,
                        "job": job_d,
                    }
                code_e, _ = self._post_bridge_json(
                    f"{base}/api/flow/result",
                    "v3_guard_tok",
                    {
                        "job_id": jid_empty,
                        "slot_id": "",
                        "ok": False,
                        "quota_exhausted": True,
                        "error": "anonymous_quota_err",
                    },
                )
                self.assertEqual(code_e, 200)
                slot1 = flow_browser_launcher.load_slots_registry(dr)["slots"]["slot_1"]
                self.assertEqual(slot1["last_error"], "")
                self.assertEqual(slot1["cooldown_until"], 0.0)

                # 3) Invalid base64 is strictly rejected without writing .mp4
                self.assertEqual(
                    flow_studio_bridge._decode_video_b64("not_valid_b64a!!"), b""
                )
                bad_mp4 = dr / "rejected_bad_b64.mp4"
                jid_b64 = br.push_job({"prompt": "bad b64 guard"}, out_path=bad_mp4)
                with br._queue_cond:
                    job_b = br._pending.pop()
                    br._inflight[jid_b64] = {
                        "job_id": jid_b64,
                        "slot_id": "slot_1",
                        "started_at": time.time(),
                        "last_heartbeat": time.time(),
                        "_requeue_count": 0,
                        "job": job_b,
                    }
                code_b, body_b = self._post_bridge_json(
                    f"{base}/api/flow/result",
                    "v3_guard_tok",
                    {
                        "job_id": jid_b64,
                        "slot_id": "slot_1",
                        "ok": True,
                        "video_b64": "not_valid_b64a!!",
                    },
                )
                self.assertEqual(code_b, 200)
                self.assertEqual(body_b.get("error"), "empty_video_payload")
                self.assertFalse(bad_mp4.exists())
            finally:
                br.stop()

    def test_depth3d_non_main_thread_after_ctk_teardown_no_deadlock(self) -> None:
        import app

        studio = app.MakingMovieStudioApp()
        try:
            studio.root.withdraw()
            studio.root.update_idletasks()
        finally:
            studio.dispatcher.stop()
            try:
                studio.root.destroy()
            except Exception:
                pass
            gc.collect()

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src_png = _make_rich_3d_png(tmp / "src_480.png", width=480, height=270)
            depth_png = estimate_local_depth_map(
                src_png, tmp / "depth_480.png", width=480, height=270
            )
            out_mp4 = tmp / "worker_depth3d.mp4"
            sc = SceneSpec(
                scene_id="worker_gc_probe",
                scene_index=1,
                vfx_effects=["embers"],
            )
            exc_box: list[BaseException] = []

            def _worker() -> None:
                try:
                    # 10 frames (> 8) & 480x270 (>= 65536 px) exercises non-main-thread guard
                    visual_vfx.render_depth_3d_motion_clip(
                        src_png,
                        depth_png,
                        sc,
                        out_mp4,
                        duration_sec=0.8,
                        width=480,
                        height=270,
                        fps=12,
                        preset=BUILTIN_PRESETS["xianxia_3d_cg"],
                        prefer_nvenc=False,
                        enforce_qa=False,
                    )
                except BaseException as exc:  # pragma: no cover - failure path
                    exc_box.append(exc)

            thr = threading.Thread(target=_worker, daemon=True)
            thr.start()
            thr.join(timeout=15.0)
            self.assertFalse(thr.is_alive(), "Worker render deadlocked after CTk teardown!")
            self.assertEqual(exc_box, [])
            self.assertTrue(out_mp4.is_file())
            self.assertGreater(out_mp4.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
