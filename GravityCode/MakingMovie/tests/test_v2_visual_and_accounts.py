"""Black-box acceptance & regression tests for MakingMovie Studio V2 (M1 & V2 modules)."""

from __future__ import annotations

import base64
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
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image, ImageDraw
from mywork_shared.media_waterfall import FFMPEG_BIN

import app
import cli
from making_movie import (
    ai_media_clients,
    flow_browser_bridge,
    quota_bridge,
    render_pipeline,
    secrets_store,
    story_engine,
    visual_qa_gate,
    visual_vfx,
)
from making_movie.ai_media_clients import (
    AIClientError,
    ZeroKeyMediaClient,
    estimate_local_depth_map,
)
from making_movie.models import (
    VISUAL_DNA_KEYS,
    CharacterProfile,
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    RenderJobResult,
    SceneSpec,
    SceneTier,
    WorldBible,
    episode_dir,
    project_dir,
    read_json,
)
from making_movie.presets import BUILTIN_PRESETS
from making_movie.visual_qa_gate import (
    MIN_ENTROPY_BITS,
    MIN_FRAME_DIFF,
    MIN_SPATIAL_GRADIENT_STD,
    MIN_UNIQUE_COLORS_720P,
    VisualQualityError,
    check_image_quality,
    check_video_segment_quality,
    compute_image_metrics,
)


_RICH_3D_CACHE: dict[tuple[int, int, bool], np.ndarray] = {}


def _make_rich_3d_textured_image(
    width: int = 1280,
    height: int = 720,
    *,
    shift_x: float = 0.0,
    shift_y: float = 0.0,
    dark_bottom: bool = False,
) -> Image.Image:
    """Synthesize a deterministic multi-octave 3D-shaded textured RGB image."""
    key = (int(width), int(height), bool(dark_bottom))
    base_arr = _RICH_3D_CACHE.get(key)
    if base_arr is None:
        xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
        ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]

        base_wave = 0.5 * np.sin(xs * 8.0 + ys * 5.0) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
        subject_mask = np.exp(-(((xs - 0.50) ** 2) / 0.14 + ((ys - 0.38) ** 2) / 0.16))
        folds = np.tanh(24.0 * np.sin(xs * 145.0 + ys * 105.0)) * subject_mask
        fine_detail = (
            0.55 * np.sin(xs * 520.0 + ys * 390.0)
            + 0.45 * np.cos(xs * 770.0 - ys * 610.0)
        ) * (0.35 + 1.25 * subject_mask)

        rng = np.random.default_rng(20261205)
        fine_grain = rng.normal(0.0, 20.0, size=(height, width)).astype(np.float32) * (0.30 + 1.55 * subject_mask)

        radial = np.exp(-(((xs - 0.52) ** 2) / 0.14 + ((ys - 0.36) ** 2) / 0.16))

        r = 95.0 + 55.0 * base_wave + 105.0 * folds + 36.0 * fine_detail + 65.0 * radial + fine_grain
        g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 92.0 * folds + 34.0 * fine_detail + 55.0 * radial + fine_grain
        b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 98.0 * folds + 36.0 * fine_detail + 45.0 * radial + fine_grain

        rgb = np.stack([r, g, b], axis=-1)
        if dark_bottom:
            fade = np.ones((height, 1, 1), dtype=np.float32)
            y_start = int(height * 0.72)
            ramp = np.linspace(1.0, 0.16, height - y_start, dtype=np.float32)[:, None, None]
            fade[y_start:] = ramp
            rgb = rgb * fade
            y_smooth = int(height * 0.78)
            rgb[y_smooth:] = 0.25 * rgb[y_smooth:] + 0.75 * np.array([22.0, 26.0, 34.0], dtype=np.float32)

        base_arr = np.clip(np.rint(rgb), 0, 255).astype(np.uint8)
        _RICH_3D_CACHE[key] = base_arr

    arr = base_arr
    dx = int(round(float(shift_x) * width))
    dy = int(round(float(shift_y) * height))
    if dx:
        arr = np.roll(arr, dx, axis=1)
    if dy:
        arr = np.roll(arr, dy, axis=0)
    return Image.fromarray(arr, mode="RGB")


def _make_v1_flat_geometric_image(width: int = 1280, height: int = 720) -> Image.Image:
    """Synthesize a V1-style flat gradient sky + geometric tree/silhouette drawing."""
    # Vertical solid gradient sky (very few unique colors & tiny spatial gradient)
    y = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    r = np.broadcast_to(18.0 + 38.0 * y, (height, width)).copy()
    g = np.broadcast_to(26.0 + 54.0 * y, (height, width)).copy()
    b = np.broadcast_to(52.0 + 78.0 * y, (height, width)).copy()
    arr = np.stack([r, g, b], axis=-1).astype(np.uint8)
    img = Image.fromarray(arr, mode="RGB")

    draw = ImageDraw.Draw(img)
    # Flat ground band + geometric mountains
    draw.rectangle((0, int(height * 0.72), width, height), fill=(24, 38, 32))
    draw.polygon(
        [(0, int(height * 0.72)), (int(width * 0.25), int(height * 0.45)), (int(width * 0.55), int(height * 0.72))],
        fill=(32, 46, 68),
    )
    # Geometric spirit tree (rectangle trunk + solid circle canopy)
    tx = int(width * 0.72)
    draw.rectangle((tx - 16, int(height * 0.48), tx + 16, int(height * 0.75)), fill=(68, 44, 28))
    draw.ellipse((tx - 95, int(height * 0.26), tx + 95, int(height * 0.52)), fill=(46, 130, 120))
    # Stick-figure silhouette
    cx, cy = int(width * 0.35), int(height * 0.62)
    draw.ellipse((cx - 14, cy - 52, cx + 14, cy - 24), fill=(20, 20, 24))
    draw.line([(cx, cy - 24), (cx, cy + 28)], fill=(20, 20, 24), width=5)
    draw.line([(cx - 24, cy - 6), (cx + 24, cy - 6)], fill=(20, 20, 24), width=4)
    draw.line([(cx, cy + 28), (cx - 18, cy + 64)], fill=(20, 20, 24), width=4)
    draw.line([(cx, cy + 28), (cx + 18, cy + 64)], fill=(20, 20, 24), width=4)
    return img


def _write_mp4_from_frames(out_mp4: Path, frames: list[Image.Image], fps: int = 30) -> Path:
    w, h = frames[0].size
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{w}x{h}",
        "-r",
        str(fps),
        "-i",
        "pipe:0",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-crf",
        "14",
        "-pix_fmt",
        "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    assert proc.stdin is not None
    try:
        for frame in frames:
            proc.stdin.write(frame.convert("RGB").tobytes())
    finally:
        proc.stdin.close()
    _, stderr_bytes = proc.communicate(timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {stderr_bytes.decode('utf-8', errors='replace')}")
    return out_mp4


def _get_unused_localhost_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class TestVisualQaGate(unittest.TestCase):
    def test_rejects_v1_flat_geometric_and_stick_figure_drawings(self) -> None:
        for size in ((1280, 720), (640, 360)):
            flat_img = _make_v1_flat_geometric_image(*size)
            metrics = compute_image_metrics(flat_img)
            self.assertLess(int(metrics["unique_colors"]), MIN_UNIQUE_COLORS_720P)
            self.assertLess(float(metrics["entropy"]), MIN_ENTROPY_BITS)
            if size == (1280, 720):
                self.assertLess(float(metrics["spatial_gradient_std"]), MIN_SPATIAL_GRADIENT_STD)

            with self.assertRaises(VisualQualityError) as ctx:
                check_image_quality(flat_img, context=f"flat_{size[0]}x{size[1]}")
            self.assertIn("unique_colors", ctx.exception.reason)
            self.assertIn("entropy", ctx.exception.reason)
            if size == (1280, 720):
                self.assertIn("spatial_gradient_std", ctx.exception.reason)
            self.assertEqual(ctx.exception.metrics["unique_colors"], metrics["unique_colors"])

    def test_rejects_black_white_low_contrast_and_missing_images(self) -> None:
        black = Image.new("RGB", (640, 360), (0, 0, 0))
        with self.assertRaises(VisualQualityError) as ctx_b:
            check_image_quality(black, context="pure_black")
        self.assertIn("mean_luma", ctx_b.exception.reason)
        self.assertIn("black_fraction", ctx_b.exception.reason)

        white = Image.new("RGB", (640, 360), (255, 255, 255))
        with self.assertRaises(VisualQualityError) as ctx_w:
            check_image_quality(white, context="pure_white")
        self.assertIn("mean_luma", ctx_w.exception.reason)
        self.assertIn("white_fraction", ctx_w.exception.reason)

        low_contrast = Image.new("RGB", (1280, 720), (124, 128, 132))
        with self.assertRaises(VisualQualityError) as ctx_lc:
            check_image_quality(low_contrast, context="low_contrast")
        self.assertIn("std_luma", ctx_lc.exception.reason)

        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "does_not_exist.png"
            with self.assertRaises(VisualQualityError) as ctx_m:
                check_image_quality(missing)
            self.assertEqual(ctx_m.exception.reason, "missing_image_file")

            corrupt = Path(tmp) / "corrupt.png"
            corrupt.write_bytes(b"not-a-valid-png")
            with self.assertRaises(VisualQualityError) as ctx_c:
                check_image_quality(corrupt)
            self.assertEqual(ctx_c.exception.reason, "invalid_image_file")

    def test_rejects_bottom_right_and_bottom_left_corner_watermarks(self) -> None:
        base_img = _make_rich_3d_textured_image(1280, 720, dark_bottom=True)
        # Confirm base image without watermark passes cleanly
        base_metrics = check_image_quality(base_img, context="clean_base")
        self.assertFalse(base_metrics["has_corner_watermark"])

        def _check_corner(corner: str) -> None:
            img = base_img.copy()
            draw = ImageDraw.Draw(img)
            if corner == "bottom_right":
                x0, y0, x1, y1 = 1112, 662, 1270, 712
            else:
                x0, y0, x1, y1 = 10, 662, 168, 712

            # High-contrast opaque dark badge + crisp bright bimodal text/stripes
            draw.rectangle((x0, y0, x1, y1), fill=(10, 10, 12))
            for k in range(5):
                bx = x0 + 14 + k * 28
                draw.rectangle((bx, y0 + 10, bx + 12, y1 - 10), fill=(252, 252, 252))
            draw.line([(x0 + 8, y0 + 25), (x1 - 8, y0 + 25)], fill=(255, 255, 255), width=4)

            with self.assertRaises(VisualQualityError) as ctx:
                check_image_quality(img, context=corner)
            self.assertIn("has_corner_watermark=True", ctx.exception.reason)
            self.assertTrue(ctx.exception.metrics["has_corner_watermark"])

        with ThreadPoolExecutor(max_workers=2) as pool:
            for fut in [pool.submit(_check_corner, c) for c in ("bottom_right", "bottom_left")]:
                fut.result()

    def test_passes_rich_textured_image_and_animated_video_rejects_static_video(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            rich_png = tdir / "rich_3d.png"
            rich_img = _make_rich_3d_textured_image(1280, 720)
            rich_img.save(rich_png, compress_level=1)

            img_metrics = check_image_quality(rich_png, context="rich_3d")
            self.assertGreaterEqual(int(img_metrics["unique_colors"]), MIN_UNIQUE_COLORS_720P)
            self.assertGreaterEqual(float(img_metrics["spatial_gradient_std"]), MIN_SPATIAL_GRADIENT_STD)
            self.assertGreaterEqual(float(img_metrics["entropy"]), MIN_ENTROPY_BITS)
            self.assertFalse(bool(img_metrics["has_corner_watermark"]))

            # Frozen static video (identical frames) & animated video (shifting 3D frames)
            def _check_static() -> dict:
                static_img = _make_rich_3d_textured_image(640, 360)
                static_mp4 = _write_mp4_from_frames(tdir / "static.mp4", [static_img] * 4, fps=12)
                with self.assertRaises(VisualQualityError) as ctx_static:
                    check_video_segment_quality(static_mp4, context="static_clip")
                self.assertIn("frozen_or_static_video", ctx_static.exception.reason)
                self.assertLessEqual(
                    float(ctx_static.exception.metrics["mean_abs_frame_diff"]),
                    MIN_FRAME_DIFF,
                )
                return dict(ctx_static.exception.metrics)

            def _check_anim() -> dict:
                anim_frames = [
                    _make_rich_3d_textured_image(640, 360, shift_x=i * 0.03, shift_y=i * 0.015)
                    for i in range(5)
                ]
                anim_mp4 = _write_mp4_from_frames(tdir / "animated.mp4", anim_frames, fps=12)
                vid_metrics = check_video_segment_quality(anim_mp4, context="animated_clip")
                self.assertGreater(float(vid_metrics["mean_abs_frame_diff"]), MIN_FRAME_DIFF)
                self.assertGreater(float(vid_metrics["min_pair_frame_diff"]), 0.15)
                self.assertGreaterEqual(int(vid_metrics["unique_colors"]), MIN_UNIQUE_COLORS_720P)
                return vid_metrics

            with ThreadPoolExecutor(max_workers=2) as pool:
                f_st = pool.submit(_check_static)
                f_an = pool.submit(_check_anim)
                f_st.result()
                f_an.result()

            # Missing video file raises VisualQualityError
            with self.assertRaises(VisualQualityError):
                check_video_segment_quality(tdir / "missing.mp4")


class TestSecretsStore(unittest.TestCase):
    def test_mask_secret_rules(self) -> None:
        self.assertEqual(secrets_store.mask_secret("AIzaSyD1234567890"), "AIza...****")
        self.assertEqual(secrets_store.mask_secret("hf_1234567890"), "hf_1...****")
        self.assertEqual(secrets_store.mask_secret("abcd"), "****")
        self.assertEqual(secrets_store.mask_secret("a"), "****")
        self.assertEqual(secrets_store.mask_secret(""), "")
        self.assertEqual(secrets_store.mask_secret("   "), "")

    def test_atomic_save_load_roundtrip_masking_and_repr(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            expected_path = secrets_store.secrets_file_path(data_root)
            self.assertEqual(expected_path, data_root / "_secrets.json")

            # Missing file returns defaults and does NOT write to disk
            default_cfg = secrets_store.load_secrets(data_root)
            self.assertEqual(default_cfg.gemini_api_keys, [])
            self.assertEqual(default_cfg.chrome_debug_port, 9222)
            self.assertFalse(expected_path.exists())

            cfg = secrets_store.SecretsConfig(
                gemini_api_keys=["AIzaKeyOne11111", "AIzaKeyTwo22222", "AIzaKeyOne11111"],
                hf_token="hf_secret_token_99999",
                cloudflare_account_id="cf_acct_123456",
                cloudflare_api_token="cf_tok_abcdef123",
                pexels_api_key="px_key_987654",
                chrome_debug_port=9333,
                chrome_user_data_dir=str(data_root / "HồSơChrome"),
            )
            saved = secrets_store.save_secrets(cfg, data_root)
            self.assertEqual(saved, expected_path)
            self.assertTrue(saved.is_file())
            raw_bytes = saved.read_bytes()
            self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"))
            self.assertEqual([p for p in data_root.iterdir() if p.suffix == ".tmp"], [])

            loaded = secrets_store.load_secrets(data_root)
            self.assertEqual(loaded.gemini_api_keys, ["AIzaKeyOne11111", "AIzaKeyTwo22222"])
            self.assertEqual(loaded.hf_token, "hf_secret_token_99999")
            self.assertEqual(loaded.cloudflare_account_id, "cf_acct_123456")
            self.assertEqual(loaded.cloudflare_api_token, "cf_tok_abcdef123")
            self.assertEqual(loaded.pexels_api_key, "px_key_987654")
            self.assertEqual(loaded.chrome_debug_port, 9333)
            self.assertEqual(loaded.chrome_user_data_dir, str(data_root / "HồSơChrome"))

            masked = loaded.masked_dict()
            self.assertEqual(masked["gemini_api_keys"], ["AIza...****", "AIza...****"])
            self.assertEqual(masked["hf_token"], "hf_s...****")
            self.assertEqual(masked["cloudflare_account_id"], "cf_a...****")
            self.assertEqual(masked["cloudflare_api_token"], "cf_t...****")
            self.assertEqual(masked["pexels_api_key"], "px_k...****")
            self.assertEqual(masked["chrome_debug_port"], 9333)

            rendered_repr = repr(loaded)
            for raw_secret in (
                "AIzaKeyOne11111",
                "AIzaKeyTwo22222",
                "hf_secret_token_99999",
                "cf_acct_123456",
                "cf_tok_abcdef123",
                "px_key_987654",
            ):
                self.assertNotIn(raw_secret, rendered_repr)

    def test_resolve_runtime_secrets_merges_env_in_memory_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            secrets_path = secrets_store.secrets_file_path(data_root)

            env_patch = {
                "GEMINI_API_KEYS": "AIzaEnvList111, AIzaEnvList222",
                "GEMINI_API_KEY": "AIzaEnvSingle000",
                "HF_TOKEN": "hf_env_token_abc",
                "CLOUDFLARE_ACCOUNT_ID": "cf_env_acct",
                "CLOUDFLARE_API_TOKEN": "cf_env_token",
                "PEXELS_API_KEY": "px_env_key",
            }
            with mock.patch.dict(os.environ, env_patch, clear=False):
                resolved = secrets_store.resolve_runtime_secrets(data_root)
                self.assertEqual(
                    resolved.gemini_api_keys,
                    ["AIzaEnvSingle000", "AIzaEnvList111", "AIzaEnvList222"],
                )
                self.assertEqual(resolved.hf_token, "hf_env_token_abc")
                self.assertEqual(resolved.cloudflare_account_id, "cf_env_acct")
                self.assertEqual(resolved.cloudflare_api_token, "cf_env_token")
                self.assertEqual(resolved.pexels_api_key, "px_env_key")
                # Must never mutate disk when resolving env vars
                self.assertFalse(secrets_path.exists())

            # Stored secrets override env vars cleanly
            secrets_store.save_secrets(
                secrets_store.SecretsConfig(
                    gemini_api_keys=["AIzaStoredKey999"],
                    hf_token="hf_stored_only",
                ),
                data_root,
            )
            with mock.patch.dict(os.environ, env_patch, clear=False):
                resolved2 = secrets_store.resolve_runtime_secrets(data_root)
                self.assertEqual(resolved2.gemini_api_keys, ["AIzaStoredKey999"])
                self.assertEqual(resolved2.hf_token, "hf_stored_only")
                self.assertEqual(resolved2.pexels_api_key, "px_env_key")

            persisted = secrets_store.load_secrets(data_root)
            self.assertEqual(persisted.pexels_api_key, "")


class TestFlowBrowserBridge(unittest.TestCase):
    def test_closed_debug_port_returns_none_immediately(self) -> None:
        closed_port = _get_unused_localhost_port()
        self.assertFalse(flow_browser_bridge.is_chrome_debug_port_open(closed_port, timeout=0.2))

        orig_port_open = flow_browser_bridge.is_chrome_debug_port_open

        def _fast_real_port_check(port: int = 9222, host: str = "127.0.0.1", timeout: float = 0.1) -> bool:
            return orig_port_open(port=port, host=host, timeout=min(0.1, float(timeout)))

        with (
            tempfile.TemporaryDirectory() as tmp,
            mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", side_effect=_fast_real_port_check),
        ):
            out_vid = Path(tmp) / "flow_clip.mp4"
            out_img = Path(tmp) / "gemini_img.png"

            res_flow = flow_browser_bridge.submit_flow_job(
                "3D xianxia sword strike",
                out_vid,
                port=closed_port,
                timeout_sec=10.0,
            )
            res_gemini = flow_browser_bridge.submit_gemini_web_job(
                "3D portrait",
                out_img,
                port=closed_port,
                timeout_sec=10.0,
            )
            self.assertIsNone(res_flow)
            self.assertIsNone(res_gemini)
            self.assertFalse(out_vid.exists())
            self.assertFalse(out_img.exists())

    def test_mocked_selenium_debugger_address_cdp_login_credit_and_no_quit(self) -> None:
        tiny_png = Image.new("RGB", (16, 16), (120, 180, 220))
        buf = io.BytesIO()
        tiny_png.save(buf, format="PNG")
        tiny_b64 = base64.b64encode(buf.getvalue()).decode("ascii")

        def _build_mock_driver(*, url: str, body_text: str, dom_urls: list[str] | None = None):
            driver = mock.MagicMock()
            driver.current_url = url
            prompt_elem = mock.MagicMock()
            prompt_elem.is_displayed.return_value = True
            gen_btn = mock.MagicMock()
            gen_btn.is_displayed.return_value = True
            gen_btn.is_enabled.return_value = True
            gen_btn.text = "Generate"
            file_input = mock.MagicMock()
            file_input.get_attribute.return_value = "multiple"

            def _find_elements(by, value):
                if value == "input[type='file']":
                    return [file_input]
                if value == "button":
                    return [gen_btn]
                return [prompt_elem]

            driver.find_elements.side_effect = _find_elements

            call_count = {"dom": 0}

            def _exec_script(script, *args):
                if "document.body" in script:
                    return body_text
                if "document.querySelectorAll" in script:
                    call_count["dom"] += 1
                    return [] if call_count["dom"] == 1 else (dom_urls or [])
                return None

            driver.execute_script.side_effect = _exec_script
            return driver

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            ingredient = tdir / "lam_hao_portrait.png"
            tiny_png.save(ingredient)

            # 1) Login gate -> returns None, configures timeouts & CDP, NEVER calls quit()
            login_driver = _build_mock_driver(
                url="https://accounts.google.com/v3/signin/identifier",
                body_text="Sign in to continue",
            )
            fake_options = mock.MagicMock()
            with (
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=True),
                mock.patch.object(flow_browser_bridge.webdriver, "ChromeOptions", return_value=fake_options),
                mock.patch.object(flow_browser_bridge.webdriver, "Chrome", return_value=login_driver),
            ):
                out_login = tdir / "inbox" / "scene_001.mp4"
                res_login = flow_browser_bridge.submit_flow_job(
                    "Spirit tree climax",
                    out_login,
                    ingredient_paths=[ingredient],
                    port=9222,
                    timeout_sec=4.0,
                )
            self.assertIsNone(res_login)
            fake_options.add_experimental_option.assert_called_with("debuggerAddress", "127.0.0.1:9222")
            login_driver.set_page_load_timeout.assert_called_once_with(20.0)
            login_driver.set_script_timeout.assert_called_once_with(20.0)
            login_driver.execute_cdp_cmd.assert_any_call(
                "Browser.setDownloadBehavior",
                {"behavior": "allow", "downloadPath": str(out_login.resolve().parent)},
            )
            login_driver.quit.assert_not_called()

            # 2) Credit exhausted -> returns None, NEVER calls quit()
            credit_driver = _build_mock_driver(
                url="https://labs.google/fx/tools/flow",
                body_text="You are out of credits for today.",
            )
            with (
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=True),
                mock.patch.object(flow_browser_bridge.webdriver, "ChromeOptions", return_value=mock.MagicMock()),
                mock.patch.object(flow_browser_bridge.webdriver, "Chrome", return_value=credit_driver),
            ):
                res_credit = flow_browser_bridge.submit_flow_job(
                    "Spirit tree climax",
                    tdir / "inbox" / "scene_002.mp4",
                    port=9222,
                    timeout_sec=4.0,
                )
            self.assertIsNone(res_credit)
            credit_driver.quit.assert_not_called()

            # 3) Success via Gemini Web data-URI image -> writes file, NEVER calls quit()
            ok_driver = _build_mock_driver(
                url="https://gemini.google.com/app",
                body_text="Ready",
                dom_urls=[f"data:image/png;base64,{tiny_b64}"],
            )
            out_gemini = tdir / "inbox" / "gemini_out.png"
            with (
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=True),
                mock.patch.object(flow_browser_bridge.webdriver, "ChromeOptions", return_value=mock.MagicMock()),
                mock.patch.object(flow_browser_bridge.webdriver, "Chrome", return_value=ok_driver),
            ):
                res_ok = flow_browser_bridge.submit_gemini_web_job(
                    "Generate 3D portrait",
                    out_gemini,
                    reference_image=ingredient,
                    port=9222,
                    timeout_sec=6.0,
                )
            self.assertEqual(res_ok, out_gemini)
            self.assertTrue(out_gemini.is_file())
            ok_driver.set_page_load_timeout.assert_called_once_with(20.0)
            ok_driver.execute_cdp_cmd.assert_any_call(
                "Browser.setDownloadBehavior",
                {"behavior": "allow", "downloadPath": str(out_gemini.resolve().parent)},
            )
            ok_driver.quit.assert_not_called()


class TestModelsV2BackwardCompat(unittest.TestCase):
    def test_v1_json_without_v2_fields_deserializes_cleanly(self) -> None:
        v1_bible_json = {
            "project_slug": "v1_legacy_proj",
            "title": "V1 Tiên Hiệp",
            "genre_id": "xianxia_3d_cg",
            "world_rules": ["Rule 1"],
            "locations": {"spirit_tree": "Ancient tree"},
            "characters": {
                "lam_hao": {
                    "char_id": "lam_hao",
                    "name": "Lâm Hạo",
                    "voice_role": "MaleLead",
                    "appearance_locked": "Sharp phoenix eyes, high ponytail",
                    "outfit_locked": "Jade-blue Taoist robe",
                    "accent_color_hex": "#72efdd",
                    "seed": 101,
                    "notes": "Lead",
                }
            },
            "locked_at": "2026-12-01T00:00:00+00:00",
        }
        bible = WorldBible.from_dict(v1_bible_json)
        prof = bible.characters["lam_hao"]
        self.assertEqual(prof.portrait_path, "")
        self.assertEqual(prof.visual_dna_en, {})
        self.assertEqual(
            prof.visual_dna_prompt(),
            "Sharp phoenix eyes, high ponytail, Jade-blue Taoist robe",
        )

        v1_episode_json = {
            "episode_num": 1,
            "episode_code": "ep_001",
            "title": "Ep 1",
            "scenes": [
                {
                    "scene_id": "scene_001",
                    "scene_index": 1,
                    "scene_tier": "TIER_S",
                    "setting_key": "spirit_tree",
                    "narration_text": "Kiếm khí xung thiên",
                }
            ],
        }
        ep = EpisodePlan.from_dict(v1_episode_json)
        sc = ep.scenes[0]
        self.assertEqual(sc.image_prompt_en, "")
        self.assertEqual(sc.video_prompt_en, "")
        self.assertEqual(sc.depth_map_path, "")
        self.assertEqual(SceneSpec.from_dict(sc.to_dict()), sc)

    def test_character_profile_visual_dna_7_attributes_prompt_and_roundtrip(self) -> None:
        dna = {
            "age_gender": "20-year-old East Asian male cultivator",
            "face": "sharp jawline, calm resolute expression",
            "eyes_brows": "bright phoenix eyes, sword-shaped eyebrows",
            "hair_ornament": "long jet-black hair in high topknot with jade hairpin",
            "costume_layers": "layered jade-cyan silk Taoist robes with gold embroidery",
            "weapon_artifact": "ancient translucent azure spirit sword",
            "aura_color": "ethereal cyan-gold qi aura",
        }
        self.assertEqual(tuple(dna.keys()), VISUAL_DNA_KEYS)
        prof = CharacterProfile(
            char_id="lam_hao",
            name="Lâm Hạo",
            portrait_path=r"D:\AI\MakingMovieData\p\characters\lam_hao_portrait.png",
            visual_dna_en=dna,
        )
        prompt = prof.visual_dna_prompt()
        for val in dna.values():
            self.assertIn(val, prompt)
        self.assertEqual(prompt, ", ".join(dna.values()))
        self.assertEqual(CharacterProfile.from_dict(prof.to_dict()), prof)

        # Stringified visual_dna_en fallback tolerance
        str_prof = CharacterProfile.from_dict(
            {"char_id": "npc", "name": "NPC", "visual_dna_en": "silver-haired elder"}
        )
        self.assertEqual(str_prof.visual_dna_prompt(), "silver-haired elder")


class TestAiMediaClients(unittest.TestCase):
    @staticmethod
    def _png_bytes(img: Image.Image) -> bytes:
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="PNG", compress_level=1)
        return buf.getvalue()

    @staticmethod
    def _mock_resp(
        *,
        status_code: int = 200,
        json_data: object | None = None,
        content: bytes = b"",
        text: str = "",
        headers: dict[str, str] | None = None,
        sse_lines: list[str] | None = None,
    ) -> mock.MagicMock:
        resp = mock.MagicMock()
        resp.status_code = status_code
        resp.content = content
        resp.text = text
        resp.headers = headers or {}
        if json_data is not None:
            resp.json.return_value = json_data
        if sse_lines is not None:
            resp.iter_lines.return_value = iter(sse_lines)
        return resp

    def test_gradio_v5_sse_heartbeats_401_retry_and_zero_log_hf_token(self) -> None:
        rich_png_bytes = self._png_bytes(_make_rich_3d_textured_image(1280, 720))
        secret_tok = "hf_super_secret_token_999"

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            client = ZeroKeyMediaClient(
                data_root=tdir,
                hf_token=secret_tok,
                image_timeout_sec=15.0,
            )
            self.assertNotIn(secret_tok, repr(client))

            seen_auth_headers: list[str] = []

            def _fake_request(method, url, **kwargs):
                hdrs = kwargs.get("headers") or {}
                seen_auth_headers.append(str(hdrs.get("Authorization") or ""))
                if url.endswith("/gradio_api/info"):
                    # First attempt with Bearer token returns 401 -> must auto-retry without auth
                    if hdrs.get("Authorization"):
                        return self._mock_resp(status_code=401, text="Invalid token")
                    return self._mock_resp(
                        status_code=200,
                        json_data={
                            "named_endpoints": {
                                "/infer": {
                                    "parameters": [
                                        {"parameter_name": "prompt", "parameter_has_default": False},
                                        {"parameter_name": "seed", "parameter_has_default": True, "parameter_default": 0},
                                        {"parameter_name": "randomize_seed", "parameter_has_default": True, "parameter_default": True},
                                        {"parameter_name": "width", "parameter_has_default": True, "parameter_default": 1024},
                                        {"parameter_name": "height", "parameter_has_default": True, "parameter_default": 1024},
                                        {"parameter_name": "num_inference_steps", "parameter_has_default": True, "parameter_default": 4},
                                    ]
                                }
                            }
                        },
                    )
                if url.endswith("/gradio_api/call/infer"):
                    return self._mock_resp(status_code=200, json_data={"event_id": "evt_v5_01"})
                if url.endswith("/gradio_api/call/infer/evt_v5_01"):
                    return self._mock_resp(
                        status_code=200,
                        sse_lines=[
                            "event: heartbeat",
                            "data: null",
                            "",
                            "event: heartbeat",
                            "data: null",
                            "",
                            "event: complete",
                            'data: [{"url": "https://black-forest-labs-flux-1-schnell.hf.space/gradio_api/file=gen.png"}]',
                            "",
                        ],
                    )
                if "file=gen.png" in url:
                    return self._mock_resp(status_code=200, content=rich_png_bytes)
                return self._mock_resp(status_code=500, text="unexpected")

            out_img = tdir / "out_gradio.png"
            with (
                mock.patch.object(client, "_pace_host", return_value=None),
                mock.patch.object(client._session, "request", side_effect=_fake_request),
            ):
                saved_path, source_name = client.generate_image(
                    "3D CG xianxia swordmaster", out_img, width=1280, height=720, seed=77
                )

            self.assertEqual(saved_path, out_img)
            self.assertEqual(source_name, "hf:black-forest-labs-flux-1-schnell")
            self.assertTrue(out_img.is_file())
            # Verify 401 triggered retry without Authorization header
            self.assertIn(f"Bearer {secret_tok}", seen_auth_headers)
            self.assertIn("", seen_auth_headers)
            check_image_quality(out_img, context="gradio_v5_sse_out")

            # Verify wall-clock deadline aborts infinite heartbeats & never leaks hf_token
            def _infinite_heartbeats_request(method, url, **kwargs):
                if url.endswith("/gradio_api/info"):
                    return self._mock_resp(status_code=200, json_data={})
                if url.endswith("/gradio_api/call/infer"):
                    return self._mock_resp(status_code=200, json_data={"event_id": "evt_hang"})
                if url.endswith("/gradio_api/call/infer/evt_hang"):
                    def _gen():
                        while True:
                            yield "event: heartbeat"
                            yield "data: null"
                            yield ""
                    r = self._mock_resp(status_code=200)
                    r.iter_lines.return_value = _gen()
                    return r
                return self._mock_resp(status_code=500, text=f"bad {secret_tok}")

            client2 = ZeroKeyMediaClient(
                data_root=tdir / "c2",
                hf_token=secret_tok,
                image_timeout_sec=1.0,
            )
            tick = {"val": 100.0}

            def _fast_monotonic() -> float:
                tick["val"] += 0.35
                return tick["val"]

            with (
                mock.patch.object(client2, "_pace_host", return_value=None),
                mock.patch.object(client2._session, "request", side_effect=_infinite_heartbeats_request),
                mock.patch.object(client2._session, "post", return_value=self._mock_resp(status_code=503, text=f"horde err {secret_tok}")),
                mock.patch.object(client2._session, "get", return_value=self._mock_resp(status_code=503, text=f"poll err {secret_tok}")),
                mock.patch("making_movie.ai_media_clients.time.monotonic", side_effect=_fast_monotonic),
            ):
                with self.assertRaises(AIClientError) as ctx_err:
                    client2.generate_image("hanging prompt", tdir / "c2" / "fail.png")
            self.assertNotIn(secret_tok, str(ctx_err.exception))
            if client2.health_path.is_file():
                self.assertNotIn(secret_tok, client2.health_path.read_text(encoding="utf-8"))

    def test_pollinations_dynamic_overscan_crop_landscape_and_shorts(self) -> None:
        self.assertEqual(
            ai_media_clients._compute_pollinations_overscan_dims(1280, 720),
            (1360, 800),
        )
        self.assertEqual(
            ai_media_clients._compute_pollinations_overscan_dims(720, 1280),
            (768, 1424),
        )

        def _build_land_bytes() -> bytes:
            land_img = _make_rich_3d_textured_image(1360, 800)
            draw_l = ImageDraw.Draw(land_img)
            draw_l.rectangle((1285, 730, 1358, 798), fill=(255, 255, 255))
            draw_l.rectangle((1295, 742, 1348, 786), fill=(0, 0, 0))
            return self._png_bytes(land_img)

        def _build_shorts_bytes() -> bytes:
            shorts_img = _make_rich_3d_textured_image(768, 1424)
            draw_s = ImageDraw.Draw(shorts_img)
            draw_s.rectangle((690, 1295, 766, 1422), fill=(255, 255, 255))
            draw_s.rectangle((702, 1310, 754, 1406), fill=(0, 0, 0))
            return self._png_bytes(shorts_img)

        with ThreadPoolExecutor(max_workers=2) as pool:
            f_lb = pool.submit(_build_land_bytes)
            f_sb = pool.submit(_build_shorts_bytes)
            land_bytes = f_lb.result()
            shorts_bytes = f_sb.result()

        requested_urls: list[str] = []

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)

            def _run_pollinations(sub: str, prompt: str, out_name: str, w: int, h: int, seed: int, *, force_reroll: bool = False):
                c = ZeroKeyMediaClient(data_root=tdir / sub, image_timeout_sec=15.0)
                urls: list[str] = []

                def _fake_get(url, **kwargs):
                    urls.append(url)
                    if "width=1360&height=800" in url:
                        return self._mock_resp(
                            status_code=200,
                            content=land_bytes,
                            headers={"Content-Type": "image/png"},
                        )
                    if "width=768&height=1424" in url:
                        return self._mock_resp(
                            status_code=200,
                            content=shorts_bytes,
                            headers={"Content-Type": "image/png"},
                        )
                    return self._mock_resp(status_code=404)

                with (
                    mock.patch.object(c, "_pace_host", return_value=None),
                    mock.patch.object(c._session, "request", return_value=self._mock_resp(status_code=503, text="busy")),
                    mock.patch.object(c._session, "post", return_value=self._mock_resp(status_code=503, text="horde busy")),
                    mock.patch.object(c._session, "get", side_effect=_fake_get),
                ):
                    out_p, src_p = c.generate_image(
                        prompt,
                        tdir / out_name,
                        width=w,
                        height=h,
                        seed=seed,
                        force_reroll=force_reroll,
                    )
                check_image_quality(out_p, context=f"pollinations_{w}x{h}_clean")
                return out_p, src_p, urls

            with ThreadPoolExecutor(max_workers=2) as pool:
                f_land = pool.submit(_run_pollinations, "land", "Jade palace sunrise", "land.png", 1280, 720, 11)
                f_short = pool.submit(_run_pollinations, "shorts", "Jade palace vertical", "shorts.png", 720, 1280, 12, force_reroll=True)
                out_land, src_land, urls_land = f_land.result()
                out_short, src_short, urls_short = f_short.result()
            requested_urls = urls_land + urls_short

            self.assertEqual(src_land, "pollinations_flux")
            self.assertEqual(src_short, "pollinations_flux")
            self.assertTrue(any("width=1360&height=800" in u for u in requested_urls))
            self.assertTrue(any("width=768&height=1424" in u for u in requested_urls))

            with Image.open(out_land) as im_l:
                self.assertEqual(im_l.size, (1280, 720))
            with Image.open(out_short) as im_s:
                self.assertEqual(im_s.size, (720, 1280))

    def test_ai_horde_64_aligned_async_flow_and_qa_rejection_waterfall(self) -> None:
        self.assertEqual(ai_media_clients._compute_horde_dims(1280, 720), (576, 320))
        self.assertEqual(ai_media_clients._compute_horde_dims(720, 1280), (320, 576))
        self.assertEqual(ai_media_clients._compute_horde_dims(1024, 1024), (512, 512))

        flat_v1_bytes = self._png_bytes(_make_v1_flat_geometric_image(1280, 720))
        horde_rich_b64 = base64.b64encode(
            self._png_bytes(_make_rich_3d_textured_image(576, 320))
        ).decode("ascii")

        horde_post_payloads: list[dict] = []
        horde_post_headers: list[dict] = []
        check_calls = {"n": 0}

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            client = ZeroKeyMediaClient(data_root=tdir, image_timeout_sec=15.0)

            def _fake_request(method, url, **kwargs):
                # First Gradio Space returns a flat V1-style drawing -> QA gate rejects;
                # remaining Spaces return 503 -> clean waterfall to AI Horde!
                if "black-forest-labs-flux-1-schnell" not in url:
                    return self._mock_resp(status_code=503, text="Space busy")
                if url.endswith("/gradio_api/info"):
                    return self._mock_resp(status_code=200, json_data={})
                if "/gradio_api/call/" in url and method == "POST":
                    return self._mock_resp(status_code=200, json_data={"event_id": "evt_flat"})
                if "/gradio_api/call/" in url and method == "GET":
                    return self._mock_resp(
                        status_code=200,
                        sse_lines=[
                            "event: complete",
                            'data: [{"url": "/gradio_api/file=flat.png"}]',
                            "",
                        ],
                    )
                if "file=flat.png" in url:
                    return self._mock_resp(status_code=200, content=flat_v1_bytes)
                return self._mock_resp(status_code=404)

            def _fake_post(url, **kwargs):
                horde_post_headers.append(dict(kwargs.get("headers") or {}))
                horde_post_payloads.append(dict(kwargs.get("json") or {}))
                return self._mock_resp(status_code=202, json_data={"id": "horde_job_42"})

            def _fake_get(url, **kwargs):
                if "/generate/check/horde_job_42" in url:
                    check_calls["n"] += 1
                    return self._mock_resp(
                        status_code=200,
                        json_data={"done": check_calls["n"] >= 2, "faulted": False},
                    )
                if "/generate/status/horde_job_42" in url:
                    return self._mock_resp(
                        status_code=200,
                        json_data={"generations": [{"img": horde_rich_b64}]},
                    )
                return self._mock_resp(status_code=404)

            out_img = tdir / "horde_out.png"
            with (
                mock.patch.object(client, "_pace_host", return_value=None),
                mock.patch("making_movie.ai_media_clients.time.sleep", return_value=None),
                mock.patch.object(client._session, "request", side_effect=_fake_request),
                mock.patch.object(client._session, "post", side_effect=_fake_post),
                mock.patch.object(client._session, "get", side_effect=_fake_get),
            ):
                saved, source = client.generate_image(
                    "Spirit sword mountain", out_img, width=1280, height=720, seed=99
                )

            self.assertEqual(saved, out_img)
            self.assertEqual(source, "ai_horde")
            self.assertEqual(len(horde_post_payloads), 1)
            self.assertEqual(horde_post_headers[0].get("apikey"), "0000000000")
            params = horde_post_payloads[0]["params"]
            self.assertEqual((params["width"], params["height"]), (576, 320))
            self.assertEqual(params["width"] % 64, 0)
            self.assertEqual(params["height"] % 64, 0)
            with Image.open(out_img) as im:
                self.assertEqual(im.size, (1280, 720))
            check_image_quality(out_img, context="ai_horde_out")

    def test_i2v_32_aligned_pingpong_postprocess_and_4_source_fallback(self) -> None:
        self.assertEqual(ai_media_clients._compute_i2v_space_dims(1280, 720), (768, 448))
        self.assertEqual(ai_media_clients._compute_i2v_space_dims(720, 1280), (448, 768))
        self.assertEqual(768 % 32, 0)
        self.assertEqual(448 % 32, 0)

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            src_png = tdir / "keyframe.png"
            _make_rich_3d_textured_image(1280, 720).save(src_png, compress_level=1)

            # Build a short raw 768x448 animated clip to simulate Space I2V output
            raw_frames = [
                _make_rich_3d_textured_image(768, 448, shift_x=i * 0.03, shift_y=i * 0.015)
                for i in range(4)
            ]
            raw_clip = _write_mp4_from_frames(tdir / "raw_space_i2v.mp4", raw_frames, fps=8)
            raw_clip_bytes = raw_clip.read_bytes()

            uploaded_sizes: list[tuple[int, int]] = []
            client = ZeroKeyMediaClient(data_root=tdir, i2v_timeout_sec=30.0)

            def _fake_upload(base_url, file_path, *, use_auth, deadline):
                with Image.open(file_path) as im:
                    uploaded_sizes.append(im.size)
                return {"path": "/tmp/in.png", "orig_name": file_path.name}, use_auth

            def _fake_call_sse(base_url, endpoint, data, *, use_auth, deadline):
                if "lightricks" in base_url:
                    raise AIClientError("ZeroGPU queue busy")
                return [{"video": {"url": f"{base_url}/gradio_api/file=out.mp4"}}], use_auth

            out_mp4 = tdir / "i2v_matched.mp4"
            with (
                mock.patch.object(client, "_gradio_fetch_info", return_value=({}, False)),
                mock.patch.object(client, "_gradio_upload_file", side_effect=_fake_upload),
                mock.patch.object(client, "_gradio_call_sse", side_effect=_fake_call_sse),
                mock.patch.object(client, "_download_candidate_bytes", return_value=raw_clip_bytes),
            ):
                res_path, res_src = client.generate_i2v(
                    src_png,
                    "Slow heroic camera push with swirling spirit mist",
                    out_mp4,
                    target_duration_sec=1.0,
                    width=1280,
                    height=720,
                    seed=55,
                )

            self.assertEqual(res_path, out_mp4)
            self.assertEqual(res_src, "hf:upsampler-ltx-video")
            self.assertTrue(out_mp4.is_file())
            self.assertEqual(uploaded_sizes, [(768, 448), (768, 448)])
            info_i2v = render_pipeline._probe_stream_info(out_mp4)
            self.assertAlmostEqual(float(info_i2v["duration_sec"]), 1.0, delta=0.35)

            # All 4 I2V sources fail -> returns (None, "i2v_unavailable_fallback_depth3d")
            probed_bases: list[str] = []

            def _all_fail_info(base_url, *, use_auth, deadline):
                probed_bases.append(base_url)
                raise AIClientError("503 Space sleeping")

            client_fail = ZeroKeyMediaClient(data_root=tdir / "fail_i2v", i2v_timeout_sec=10.0)
            with mock.patch.object(client_fail, "_gradio_fetch_info", side_effect=_all_fail_info):
                fb_path, fb_src = client_fail.generate_i2v(
                    src_png,
                    "Climax sword clash",
                    tdir / "fail_out.mp4",
                    target_duration_sec=3.0,
                    force_reroll=True,
                )
            self.assertIsNone(fb_path)
            self.assertEqual(fb_src, "i2v_unavailable_fallback_depth3d")
            self.assertEqual(len(probed_bases), 4)

    def test_estimate_local_depth_map_and_estimate_depth_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            src_png = tdir / "scene.png"
            _make_rich_3d_textured_image(1280, 720).save(src_png, compress_level=1)

            local_depth = tdir / "local_depth.png"
            ret = estimate_local_depth_map(src_png, local_depth, width=1280, height=720)
            self.assertEqual(ret, local_depth)
            self.assertTrue(local_depth.is_file())
            with Image.open(local_depth) as dim:
                self.assertEqual(dim.mode, "L")
                self.assertEqual(dim.size, (1280, 720))
                arr = np.asarray(dim, dtype=np.float32)
            self.assertGreater(float(arr.std()), 15.0)
            # Bottom foreground horizon should be closer (brighter) than top sky
            self.assertGreater(float(arr[-80:, :].mean()), float(arr[:80, :].mean()))

            client = ZeroKeyMediaClient(data_root=tdir, image_timeout_sec=10.0)
            fb_depth = tdir / "est_depth.png"
            with mock.patch.object(client, "_gradio_fetch_info", side_effect=AIClientError("Space down")):
                out_d, d_src = client.estimate_depth(src_png, fb_depth, width=1280, height=720)
            self.assertEqual(out_d, fb_depth)
            self.assertEqual(d_src, "local_depth_smooth")
            self.assertTrue(fb_depth.is_file())


class TestVisualVfxV2(unittest.TestCase):
    def test_deleted_v1_geometric_functions_do_not_exist(self) -> None:
        deleted_v1_symbols = (
            "_draw_stars_and_moon",
            "_draw_mountains",
            "_draw_character_silhouettes",
            "_paint_spirit_tree",
            "_paint_ancestral_hall",
            "_paint_grand_palace",
            "_paint_rainy_sword_night",
            "_paint_sunset_classroom",
            "_paint_generic_scene",
            "generate_procedural_scene_layers",
            "_vertical_gradient_rgb",
        )
        for sym in deleted_v1_symbols:
            self.assertFalse(
                hasattr(visual_vfx, sym),
                f"Deleted V1 geometric symbol still exists in visual_vfx: {sym}",
            )

    def test_optical_vfx_compositor_soft_sprites_genre_grade_and_edge_floor(self) -> None:
        all_effects = [
            "embers",
            "spirit_mist",
            "night_rain",
            "lightning",
            "sword_aura",
            "romantic_bokeh",
            "petals_bokeh",
        ]
        comp = visual_vfx.OpticalVfxCompositor(
            640, 360, all_effects, seed=101, genre_id="xianxia_3d_cg"
        )
        base = np.full((360, 640, 3), 40.0, dtype=np.float32)

        # t_idx=6 triggers lightning dual-pulse bloom + bolt + sword aura + embers + rain + mist + bokeh
        out_f = comp.apply(base.copy(), t_idx=6, n_frames=60)
        self.assertEqual(out_f.shape, (360, 640, 3))
        self.assertGreater(float(out_f.mean()), float(base.mean()))
        self.assertGreater(float(out_f.std()), 5.0)

        # Genre grading works across all 5 built-in presets
        for gid in BUILTIN_PRESETS:
            graded = comp.apply_genre_color_grade(out_f.copy(), gid)
            self.assertEqual(graded.shape, (360, 640, 3))
            self.assertGreaterEqual(float(graded.min()), 0.0)
            self.assertLessEqual(float(graded.max()), 255.0)

        # Edge transition floor strictly >= 0.55 on entry and exit frames
        uniform = np.full((360, 640, 3), 100.0, dtype=np.float32)
        for edge_idx in (0, 1, 58, 59):
            faded = comp.apply_edge_transition(uniform.copy(), edge_idx, n_frames=60, fps=30)
            ratio = float(faded.mean()) / 100.0
            self.assertGreaterEqual(ratio, 0.55)
            self.assertLessEqual(ratio, 1.0001)

    def test_render_depth_3d_motion_clip_all_4_trajectories_pass_qa(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            src_png = tdir / "keyframe_3d.png"
            _make_rich_3d_textured_image(480, 270).save(src_png, compress_level=1)
            depth_png = tdir / "depth.png"
            estimate_local_depth_map(src_png, depth_png, width=480, height=270)

            preset = BUILTIN_PRESETS["xianxia_3d_cg"]
            trajectories = (
                (1, "slow_push_in"),
                (2, "heroic_crane_up"),
                (3, "lateral_orbit"),
                (4, "combat_shake"),
            )

            def _run_traj(item: tuple[int, str]) -> tuple[Path, Path, str, dict]:
                idx, traj = item
                sc = SceneSpec(
                    scene_id=f"scene_{idx:03d}",
                    scene_index=idx,
                    scene_tier=SceneTier.TIER_A.value,
                    camera_motion=traj,
                    vfx_effects=["embers", "spirit_mist", "sword_aura"],
                )
                out_mp4 = tdir / f"traj_{traj}.mp4"
                w, h = (480, 270) if idx == 1 else (320, 180)
                rendered, enc = visual_vfx.render_depth_3d_motion_clip(
                    src_png,
                    depth_png,
                    sc,
                    out_mp4,
                    duration_sec=0.25,
                    width=w,
                    height=h,
                    fps=12,
                    preset=preset,
                    camera_trajectory=traj,
                    threads=2,
                    prefer_nvenc=False,
                    enforce_qa=False,
                )
                qa = check_video_segment_quality(out_mp4, context=f"traj:{traj}")
                return rendered, out_mp4, enc, qa

            for item in trajectories:
                rendered, out_mp4, enc, qa = _run_traj(item)
                self.assertEqual(rendered, out_mp4)
                self.assertEqual(enc, "libx264")
                self.assertGreater(float(qa["mean_abs_frame_diff"]), MIN_FRAME_DIFF)

    def test_render_scene_video_segment_qa_gate_and_dict_asset(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            flat_png = tdir / "v1_flat.png"
            _make_v1_flat_geometric_image(640, 360).save(flat_png, compress_level=1)

            sc_s = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier=SceneTier.TIER_S.value,
                vfx_effects=["lightning", "sword_aura", "night_rain"],
            )
            with self.assertRaises(VisualQualityError):
                visual_vfx.render_scene_video_segment(
                    sc_s,
                    flat_png,
                    duration_sec=0.45,
                    out_mp4=tdir / "rejected.mp4",
                    width=320,
                    height=180,
                    fps=12,
                    prefer_nvenc=False,
                    enforce_qa=True,
                )

            rich_png = tdir / "rich.png"
            _make_rich_3d_textured_image(320, 180).save(rich_png, compress_level=1)
            depth_png = tdir / "depth.png"
            estimate_local_depth_map(rich_png, depth_png, width=320, height=180)

            out_mp4, enc = visual_vfx.render_scene_video_segment(
                sc_s,
                {"image": rich_png, "depth": depth_png},
                duration_sec=0.25,
                out_mp4=tdir / "tier_s_depth3d.mp4",
                width=320,
                height=180,
                fps=12,
                preset=BUILTIN_PRESETS["xianxia_3d_cg"],
                prefer_nvenc=False,
                enforce_qa=True,
            )
            self.assertTrue(out_mp4.is_file())
            self.assertEqual(enc, "libx264")


class TestStoryEngineV2(unittest.TestCase):
    def test_visual_dna_7_attributes_across_all_5_genres_and_backfill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for idx, gid in enumerate(BUILTIN_PRESETS.keys(), start=1):
                cfg = ProjectConfig(
                    project_slug=f"dna_{idx}_{gid}",
                    data_root=tmp,
                    genre_id=gid,
                    quota_mode=QuotaMode.ZERO_QUOTA.value,
                )
                _, bible, _ = story_engine.init_project(cfg, title=f"Title {gid}")
                non_narrators = [
                    p for p in bible.characters.values() if p.char_id != "narrator"
                ]
                self.assertGreaterEqual(len(non_narrators), 4)
                for prof in non_narrators:
                    for key in VISUAL_DNA_KEYS:
                        self.assertTrue(
                            str(prof.visual_dna_en.get(key) or "").strip(),
                            f"Missing {key} on {prof.char_id} for genre {gid}",
                        )
                    self.assertIn(prof.visual_dna_en["age_gender"], prof.visual_dna_prompt())

            # Backfill legacy V1 character without visual_dna_en
            legacy = CharacterProfile(
                char_id="custom_disciple",
                name="Vân Phi",
                voice_role="MaleLead",
                appearance_locked="Sharp brows, jade pendant",
                outfit_locked="Azure martial tunic",
                accent_color_hex="#72efdd",
            )
            backfilled = story_engine.ensure_character_visual_dna(legacy, "xianxia_3d_cg")
            for key in VISUAL_DNA_KEYS:
                self.assertTrue(str(backfilled.visual_dna_en.get(key) or "").strip())

            # Narrator stays clean (no visual_dna_en required)
            narr = CharacterProfile(char_id="narrator", name="Narrator", outfit_locked="None")
            story_engine.ensure_character_visual_dna(narr, "xianxia_3d_cg")
            self.assertEqual(narr.visual_dna_en, {})

    def test_ensure_character_portraits_zero_quota_reuse_and_prompt_enrichment(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="portrait_pilot",
                data_root=tmp,
                genre_id="xianxia_3d_cg",
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="Thanh Vân V2")
            bible, plans, _ = story_engine.plan_episodes_from_idea(
                cfg,
                bible,
                mem,
                "Thiên Kiếp Thanh Vân",
                num_episodes=1,
                scenes_per_episode=4,
            )
            ep1 = plans[0]
            for sc in ep1.scenes:
                self.assertTrue(sc.image_prompt_en.strip())
                self.assertTrue(sc.video_prompt_en.strip())
                self.assertIn("3D CG", sc.image_prompt_en)

            generated_calls: list[str] = []
            portrait_tpl_cache: dict[tuple[int, int, int], Path] = {}

            def _fake_0k_gen(self, prompt, out_path, *, width=1280, height=720, seed=42, **kw):
                import shutil

                generated_calls.append(Path(out_path).name)
                w, h = min(256, int(width)), min(256, int(height))
                key = (w, h, int(seed) % 7)
                if key not in portrait_tpl_cache:
                    tpl = Path(out_path).parent / f"_tpl_{key[0]}x{key[1]}_{key[2]}.png"
                    tpl.parent.mkdir(parents=True, exist_ok=True)
                    _make_rich_3d_textured_image(w, h, shift_x=(seed % 7) * 0.02).save(
                        tpl, format="PNG", compress_level=1
                    )
                    portrait_tpl_cache[key] = tpl
                dst = Path(out_path)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(portrait_tpl_cache[key], dst)
                return dst, "mock_0k"

            env_keys = {
                "GEMINI_API_KEY": "AIzaFakeZeroQuotaKey1234",
                "CLOUDFLARE_ACCOUNT_ID": "cf_fake_acct",
                "CLOUDFLARE_API_TOKEN": "cf_fake_token",
                "PEXELS_API_KEY": "px_fake_key",
            }
            with (
                mock.patch.dict(os.environ, env_keys, clear=False),
                mock.patch.object(
                    quota_bridge,
                    "_try_gemini_image",
                    side_effect=AssertionError("Must never call Gemini in zero_quota"),
                ),
                mock.patch.object(
                    quota_bridge,
                    "_run_cloudflare_flux_with_secrets",
                    side_effect=AssertionError("Must never call Cloudflare in zero_quota"),
                ),
                mock.patch.object(
                    flow_browser_bridge,
                    "submit_flow_job",
                    side_effect=AssertionError("Must never call Selenium Flow bridge in zero_quota"),
                ),
                mock.patch.object(ZeroKeyMediaClient, "generate_image", _fake_0k_gen),
            ):
                portraits = story_engine.ensure_character_portraits(cfg, bible)

            self.assertEqual(
                set(portraits.keys()),
                {"lam_hao", "to_linh_nhi", "huyen_co", "huyet_anh"},
            )
            self.assertEqual(len(generated_calls), 4)
            for cid, p_path in portraits.items():
                self.assertTrue(p_path.is_file())
                self.assertEqual(p_path.name, f"{cid}_portrait.png")
            check_image_quality(portraits["lam_hao"], context="portrait:lam_hao")

            reloaded = WorldBible.from_dict(read_json(project_dir(cfg) / "world_bible.json"))
            for cid in portraits:
                self.assertEqual(reloaded.characters[cid].portrait_path, str(portraits[cid]))
            self.assertEqual(reloaded.characters["narrator"].portrait_path, "")

            # Second call with force=False reuses existing QA-valid portraits without calling generator
            with mock.patch.object(
                ZeroKeyMediaClient,
                "generate_image",
                side_effect=AssertionError("Should reuse existing QA-valid portrait"),
            ):
                reused = story_engine.ensure_character_portraits(cfg, reloaded, force=False)
            self.assertEqual(reused, portraits)

            # Injected image_generator + force=True regenerates cleanly
            injected_calls: list[str] = []
            injected_tpl_cache: dict[tuple[int, int], Path] = {}

            def _injected(prompt: str, out_png: Path, *, width: int, height: int, **kw):
                import shutil

                injected_calls.append(out_png.name)
                w, h = min(256, int(width)), min(256, int(height))
                key = (w, h)
                if key not in injected_tpl_cache:
                    tpl = out_png.parent / f"_inj_tpl_{key[0]}x{key[1]}.png"
                    tpl.parent.mkdir(parents=True, exist_ok=True)
                    _make_rich_3d_textured_image(w, h, shift_x=0.05).save(tpl, compress_level=1)
                    injected_tpl_cache[key] = tpl
                out_png.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(injected_tpl_cache[key], out_png)
                return out_png

            regen = story_engine.ensure_character_portraits(
                cfg, reloaded, force=True, image_generator=_injected
            )
            self.assertEqual(len(injected_calls), 4)
            self.assertEqual(set(regen.keys()), set(portraits.keys()))


class TestQuotaBridgeV2(unittest.TestCase):
    def test_export_google_flow_pack_ingredients_and_portrait_sheet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="flow_pack_v2",
                data_root=tmp,
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="Flow Pack V2")
            bible, plans, _ = story_engine.plan_episodes_from_idea(
                cfg, bible, mem, "Thiên Kiếp", num_episodes=1, scenes_per_episode=6
            )
            ep1 = plans[0]

            # Render sheet BEFORE portraits to compare against portrait-embedded sheet
            pack_no_portraits = quota_bridge.export_google_flow_pack(cfg, bible, ep1)
            with Image.open(pack_no_portraits / "character_sheet.png") as im_before:
                arr_before = np.asarray(im_before.convert("RGB"), dtype=np.int16)

            portrait_tpl = pack_no_portraits / "_tpl_portrait.png"
            _make_rich_3d_textured_image(512, 640).save(portrait_tpl, compress_level=1)

            def _fake_portrait(prompt: str, out_png: Path, *, width: int, height: int, seed: int = 42, **kw):
                import shutil

                Path(out_png).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(portrait_tpl, out_png)
                return out_png

            story_engine.ensure_character_portraits(cfg, bible, image_generator=_fake_portrait)
            pack_dir = quota_bridge.export_google_flow_pack(cfg, bible, ep1, include_all_tiers=False)

            ingredients_dir = pack_dir / "ingredients"
            self.assertTrue(ingredients_dir.is_dir())
            for cid in ("lam_hao", "to_linh_nhi", "huyen_co", "huyet_anh"):
                ing_file = ingredients_dir / f"{cid}_portrait.png"
                self.assertTrue(ing_file.is_file(), f"Missing ingredient portrait: {ing_file}")
            self.assertFalse((ingredients_dir / "narrator_portrait.png").exists())

            ing_json = json.loads((pack_dir / "character_ingredients.json").read_text(encoding="utf-8"))
            self.assertEqual(
                ing_json["characters"]["lam_hao"]["ingredient_file"],
                "ingredients/lam_hao_portrait.png",
            )
            self.assertTrue(ing_json["characters"]["lam_hao"]["visual_dna_prompt"])

            prompts_json = json.loads((pack_dir / "prompts.json").read_text(encoding="utf-8"))
            self.assertGreater(len(prompts_json["prompts"]), 0)
            first_p = prompts_json["prompts"][0]
            self.assertTrue(first_p["image_prompt_en"])
            self.assertTrue(first_p["video_prompt_en"])

            with Image.open(pack_dir / "character_sheet.png") as im_after:
                self.assertEqual(im_after.size, (1280, 720))
                arr_after = np.asarray(im_after.convert("RGB"), dtype=np.int16)
            # Embedding real portrait thumbnails visibly updates character_sheet.png pixels
            self.assertGreater(float(np.abs(arr_after - arr_before).mean()), 1.0)

    def test_acquire_scene_visual_zero_quota_i2v_and_depth3d_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            cfg = ProjectConfig(
                project_slug="zq_v2",
                data_root=tmp,
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, _ = story_engine.init_project(cfg, title="Zero Quota V2")
            sc_s = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier=SceneTier.TIER_S.value,
                setting_key="rainy_sword_night",
                characters_present=["lam_hao"],
                image_prompt_en="3D CG Lam Hao on stormy cliff",
                video_prompt_en="Slow push-in with glowing cyan sword aura",
                target_duration_sec=2.0,
            )
            out_dir = tdir / "assets"

            class _Fake0KWithI2V:
                def generate_image(self, prompt, out_path, **kw):
                    _make_rich_3d_textured_image(640, 360).save(out_path, compress_level=1)
                    return Path(out_path), "mock_flux_schnell"

                def estimate_depth(self, image_path, out_path, **kw):
                    return estimate_local_depth_map(image_path, out_path, width=640, height=360), "local_depth_smooth"

                def generate_i2v(self, image_path, prompt, out_path, **kw):
                    frames = [
                        _make_rich_3d_textured_image(320, 180, shift_x=i * 0.03)
                        for i in range(4)
                    ]
                    _write_mp4_from_frames(Path(out_path), frames, fps=10)
                    return Path(out_path), "hf:upsampler-ltx-video"

            with (
                mock.patch.object(
                    quota_bridge, "_try_gemini_video", side_effect=AssertionError("No Gemini in zero_quota")
                ),
                mock.patch.object(
                    quota_bridge, "_try_gemini_image", side_effect=AssertionError("No Gemini in zero_quota")
                ),
                mock.patch.object(
                    flow_browser_bridge, "is_chrome_debug_port_open", side_effect=AssertionError("No Chrome in zero_quota")
                ),
            ):
                src_tier, asset = quota_bridge.acquire_scene_visual(
                    sc_s,
                    cfg,
                    bible,
                    {},
                    out_dir,
                    ai_client=_Fake0KWithI2V(),  # type: ignore[arg-type]
                )
            self.assertEqual(src_tier, "tier0_ai_i2v")
            self.assertIsInstance(asset, Path)
            self.assertTrue(Path(asset).is_file())
            self.assertTrue(Path(sc_s.depth_map_path).is_file())

            # When I2V returns None -> falls back cleanly to tier0_ai_depth3d dict
            class _Fake0KNoI2V(_Fake0KWithI2V):
                def generate_i2v(self, image_path, prompt, out_path, **kw):
                    return None, "i2v_unavailable_fallback_depth3d"

            sc_s2 = SceneSpec(
                scene_id="scene_002",
                scene_index=2,
                scene_tier=SceneTier.TIER_S.value,
                setting_key="spirit_tree",
                characters_present=["lam_hao"],
            )
            src_tier2, asset2 = quota_bridge.acquire_scene_visual(
                sc_s2,
                cfg,
                bible,
                {},
                out_dir,
                ai_client=_Fake0KNoI2V(),  # type: ignore[arg-type]
            )
            self.assertEqual(src_tier2, "tier0_ai_depth3d")
            self.assertIsInstance(asset2, dict)
            self.assertTrue(asset2["image"].is_file())
            self.assertTrue(asset2["depth"].is_file())

    def test_acquire_scene_visual_hybrid_chain_and_secret_redaction(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            cfg = ProjectConfig(
                project_slug="hybrid_v2",
                data_root=tmp,
                quota_mode=QuotaMode.HYBRID_QUOTA.value,
            )
            cfg, bible, _ = story_engine.init_project(cfg, title="Hybrid V2")
            portrait = tdir / "lam_hao_p.png"
            _make_rich_3d_textured_image(256, 256).save(portrait, compress_level=1)
            bible.characters["lam_hao"].portrait_path = str(portrait)

            secrets = secrets_store.SecretsConfig(
                gemini_api_keys=["AIzaHybridSecretKey1234"],
                hf_token="hf_HybridSecretTok999",
                cloudflare_account_id="cf_acct_Secret777",
                cloudflare_api_token="cf_tok_Secret888",
                chrome_debug_port=9222,
            )
            out_dir = tdir / "assets"
            sc_a = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier=SceneTier.TIER_A.value,
                setting_key="spirit_tree",
                characters_present=["lam_hao"],
            )

            import shutil

            rich_tpl_720 = tdir / "_tpl_720.png"
            _make_rich_3d_textured_image(640, 360).save(rich_tpl_720, compress_level=1)
            rich_tpl_depth = tdir / "_tpl_depth.png"
            estimate_local_depth_map(rich_tpl_720, rich_tpl_depth, width=640, height=360)

            # 1) inbox_clips wins over everything
            inbox_png = tdir / "inbox_hit.png"
            shutil.copy2(rich_tpl_720, inbox_png)
            t1, a1 = quota_bridge.acquire_scene_visual(
                sc_a, cfg, bible, {"scene_001": inbox_png}, out_dir, secrets=secrets
            )
            self.assertEqual((t1, a1), ("tier2_inbox", inbox_png))

            # 2) flow_browser_bridge wins next when Chrome port is open
            def _fake_flow_submit(prompt, out_path, **kw):
                Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(rich_tpl_720, out_path)
                return Path(out_path)

            with (
                mock.patch.object(quota_bridge, "get_resolution_dims", return_value=(640, 360, 12)),
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=True),
                mock.patch.object(flow_browser_bridge, "submit_flow_job", side_effect=_fake_flow_submit),
                mock.patch.object(
                    quota_bridge,
                    "_estimate_depth_for_asset",
                    side_effect=lambda img, d, **kw: (Path(shutil.copy2(rich_tpl_depth, d)), "local_depth_smooth"),
                ),
            ):
                t2, a2 = quota_bridge.acquire_scene_visual(
                    sc_a,
                    cfg,
                    bible,
                    {},
                    out_dir,
                    secrets=secrets,
                    ai_client=ZeroKeyMediaClient(data_root=tdir),
                )
            self.assertEqual(t2, "tier2_flow_bridge")
            self.assertTrue(Path(a2).is_file())

            # 3) Gemini wins when Chrome port is closed
            def _fake_gemini_img(prompt, out_path, **kw):
                Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(rich_tpl_720, out_path)
                return "imagen-3.0-generate-002"

            with (
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=False),
                mock.patch.object(quota_bridge, "_try_gemini_image", side_effect=_fake_gemini_img),
                mock.patch.object(
                    quota_bridge,
                    "_estimate_depth_for_asset",
                    side_effect=lambda img, d, **kw: (shutil.copy2(rich_tpl_depth, d), "local_depth_smooth")[::-1][::-1],
                ),
            ):
                t3, a3 = quota_bridge.acquire_scene_visual(
                    sc_a, cfg, bible, {}, out_dir, secrets=secrets
                )
            self.assertEqual(t3, "tier1_api")
            self.assertTrue(Path(a3).is_file())

            # 4) Cloudflare Flux wins when Gemini returns None (and secrets are redacted in logs)
            class _FakeCFWaterfall:
                credits_file = tdir / "cf_credits.jsonl"

                def generate_cloudflare_flux(self, prompt, out_path):
                    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(rich_tpl_720, out_path)
                    # Simulate a leaky log line in credits_file containing secret token
                    self.credits_file.write_text(
                        json.dumps({"source": "cloudflare_workers_ai", "file": str(out_path), "note": "AIzaHybridSecretKey1234 cf_tok_Secret888"}) + "\n",
                        encoding="utf-8",
                    )
                    return True

            with (
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=False),
                mock.patch.object(quota_bridge, "_try_gemini_image", return_value=None),
                mock.patch.object(
                    quota_bridge,
                    "_estimate_depth_for_asset",
                    side_effect=lambda img, d, **kw: (Path(shutil.copy2(rich_tpl_depth, d)), "local_depth_smooth"),
                ),
            ):
                t4, a4 = quota_bridge.acquire_scene_visual(
                    sc_a,
                    cfg,
                    bible,
                    {},
                    out_dir,
                    waterfall=_FakeCFWaterfall(),  # type: ignore[arg-type]
                    secrets=secrets,
                )
            self.assertEqual(t4, "tier1_api")
            self.assertTrue(Path(a4).is_file())

            # 5) Smooth fallback to ZeroKeyMediaClient when Flow/Gemini/CF all fail
            class _DeadCFWaterfall:
                credits_file = tdir / "dead_cf.jsonl"

                def generate_cloudflare_flux(self, prompt, out_path):
                    return False

            class _Fallback0K:
                def generate_image(self, prompt, out_path, **kw):
                    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(rich_tpl_720, out_path)
                    return Path(out_path), "pollinations_flux"

                def estimate_depth(self, image_path, out_path, **kw):
                    shutil.copy2(rich_tpl_depth, out_path)
                    return Path(out_path), "local_depth_smooth"

            with (
                mock.patch.object(flow_browser_bridge, "is_chrome_debug_port_open", return_value=False),
                mock.patch.object(quota_bridge, "_try_gemini_image", return_value=None),
            ):
                t5, a5 = quota_bridge.acquire_scene_visual(
                    sc_a,
                    cfg,
                    bible,
                    {},
                    out_dir,
                    waterfall=_DeadCFWaterfall(),  # type: ignore[arg-type]
                    ai_client=_Fallback0K(),  # type: ignore[arg-type]
                    secrets=secrets,
                )
            self.assertEqual(t5, "tier0_ai_depth3d")
            self.assertIsInstance(a5, dict)

            attr_text = (project_dir(cfg) / "logs" / "attributions.jsonl").read_text(encoding="utf-8")
            for raw_secret in (
                "AIzaHybridSecretKey1234",
                "hf_HybridSecretTok999",
                "cf_acct_Secret777",
                "cf_tok_Secret888",
            ):
                self.assertNotIn(raw_secret, attr_text)


class TestM3PipelineCliAppV2(unittest.TestCase):
    @staticmethod
    def _wait_studio_idle(studio: app.MakingMovieStudioApp, timeout_sec: float = 8.0) -> None:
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

    def test_render_pipeline_v2_hooks_reroll_and_qa_enforcement(self) -> None:
        from making_movie import audio_engine

        def _fast_wav(_txt, _role, out_audio, **_kw):
            wav_p = Path(out_audio).with_suffix(".wav")
            wav_p.parent.mkdir(parents=True, exist_ok=True)
            sr = 44100
            dur = 0.10
            n = int(round(dur * sr))
            t = np.arange(n, dtype=np.float64) / float(sr)
            pcm = (0.1 * np.sin(2.0 * np.pi * 240.0 * t) * 32767.0).astype(np.int16)
            inter = np.empty(n * 2, dtype=np.int16)
            inter[0::2] = pcm
            inter[1::2] = pcm
            with wave.open(str(wav_p), "wb") as wf:
                wf.setnchannels(2)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(inter.tobytes())
            return wav_p, dur, "mock_wav"

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            cfg = ProjectConfig(
                project_slug="m3_hooks",
                data_root=tmp,
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                burn_subtitles=False,
                threads=4,
                min_free_gib=0.1,
            )
            cfg, bible, _ = story_engine.init_project(cfg, title="M3 Hooks")
            plan = EpisodePlan(
                episode_num=1,
                title="Ep 1",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        scene_tier=SceneTier.TIER_A.value,
                        narration_text="Cảnh một thử nghiệm pipeline V2.",
                        target_duration_sec=0.38,
                    ),
                    SceneSpec(
                        scene_id="scene_002",
                        scene_index=2,
                        scene_tier=SceneTier.TIER_B.value,
                        narration_text="Cảnh hai thử nghiệm reroll V2.",
                        target_duration_sec=0.38,
                    ),
                ],
            )

            portrait_calls: list[str] = []
            reroll_flags: dict[str, bool] = {}

            def _fake_portraits(c, b, **kw):
                portrait_calls.append(c.project_slug)
                return {}

            hook_img_cache: dict[tuple[int, int, int], Path] = {}
            hook_depth_cache: dict[tuple[int, int], Path] = {}

            def _fake_0k_img(_self, _prompt, out_path, *, width=1280, height=720, seed=42, **kw):
                import shutil

                key = (int(width), int(height), int(seed) % 7)
                if key not in hook_img_cache:
                    tpl = tdir / f"_hk_img_{key[0]}x{key[1]}_{key[2]}.png"
                    _make_rich_3d_textured_image(width, height, shift_x=(seed % 7) * 0.02).save(tpl, compress_level=1)
                    hook_img_cache[key] = tpl
                dst = Path(out_path)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(hook_img_cache[key], dst)
                return dst, "mock_0k"

            def _fake_0k_depth(_self, image_path, out_path, *, width=1280, height=720, **kw):
                import shutil

                key = (int(width), int(height))
                if key not in hook_depth_cache:
                    tpl = tdir / f"_hk_depth_{key[0]}x{key[1]}.png"
                    estimate_local_depth_map(image_path, tpl, width=width, height=height)
                    hook_depth_cache[key] = tpl
                dst = Path(out_path)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(hook_depth_cache[key], dst)
                return dst, "local_depth"

            orig_acquire = quota_bridge.acquire_scene_visual

            def _spy_acquire(scene, *args, **kwargs):
                reroll_flags[scene.scene_id] = bool(kwargs.get("force_reroll", False))
                self.assertIn("ai_client", kwargs)
                self.assertIn("secrets", kwargs)
                return orig_acquire(scene, *args, **kwargs)

            with (
                mock.patch.object(story_engine, "ensure_character_portraits", side_effect=_fake_portraits),
                mock.patch.object(quota_bridge, "acquire_scene_visual", side_effect=_spy_acquire),
                mock.patch.object(ZeroKeyMediaClient, "generate_image", _fake_0k_img),
                mock.patch.object(ZeroKeyMediaClient, "estimate_depth", _fake_0k_depth),
                mock.patch.object(ZeroKeyMediaClient, "generate_i2v", return_value=(None, "i2v_unavailable_fallback_depth3d")),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_fast_wav),
                mock.patch.object(quota_bridge, "get_resolution_dims", return_value=(320, 180, 8)),
                mock.patch("making_movie.quota_bridge.check_image_quality", return_value={}),
                mock.patch.object(render_pipeline, "get_resolution_dims", return_value=(320, 180, 8)),
                mock.patch.object(render_pipeline, "extract_qa_frames", return_value=[]),
                mock.patch("mywork_shared.gpu_mutex.unload_ollama_models", return_value=None),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=True,
                    reroll_scenes={"scene_002"},
                    prefer_nvenc=False,
                )

            self.assertTrue(res.ok)
            self.assertEqual(portrait_calls, ["m3_hooks"])
            self.assertEqual(reroll_flags, {"scene_001": False, "scene_002": True})
            sb_saved = read_json(episode_dir(cfg, 1) / "storyboard.json")
            self.assertTrue(sb_saved["scenes"][0]["depth_map_path"])
            self.assertTrue(sb_saved["scenes"][1]["depth_map_path"])

            # Verify enforce_qa=True rejects solid/flat QA frames at end of render_episode
            solid_png = tdir / "solid_qa.png"
            Image.new("RGB", (640, 360), (20, 20, 20)).save(solid_png)
            ep1_seg = Path(res.output_mp4)
            with (
                mock.patch.object(story_engine, "ensure_character_portraits", return_value={}),
                mock.patch.object(
                    quota_bridge, "acquire_scene_visual", return_value=("tier0_ai_depth3d", solid_png)
                ),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_fast_wav),
                mock.patch.object(
                    audio_engine,
                    "synthesize_procedural_bgm",
                    return_value=(tdir / "m3_hooks" / "audio" / "bgm_ep_001.wav"),
                ),
                mock.patch.object(
                    audio_engine,
                    "build_episode_audio_mix",
                    return_value=(tdir / "m3_hooks" / "audio" / "ep_001_mix.m4a"),
                ),
                mock.patch.object(render_pipeline, "get_resolution_dims", return_value=(320, 180, 12)),
                mock.patch.object(visual_vfx, "render_scene_video_segment", return_value=(ep1_seg, "libx264")),
                mock.patch.object(render_pipeline, "extract_qa_frames", return_value=[solid_png]),
                mock.patch("mywork_shared.gpu_mutex.unload_ollama_models", return_value=None),
            ):
                with self.assertRaises(VisualQualityError):
                    render_pipeline.render_episode(
                        cfg,
                        bible,
                        EpisodePlan(episode_num=1, title="Ep 1", scenes=plan.scenes[:1]),
                        allow_network_tts=False,
                        enforce_qa=True,
                        prefer_nvenc=False,
                    )

    def test_cli_reroll_scene_and_demo_pilot_wiring(self) -> None:
        parser = cli.build_parser()
        parsed = parser.parse_args(
            [
                "render-episode",
                "--slug",
                "s",
                "--episode",
                "1",
                "--reroll-scene",
                "scene_001",
                "--reroll-scene",
                "scene_003",
            ]
        )
        self.assertEqual(parsed.reroll_scene, ["scene_001", "scene_003"])

        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(project_slug="cli_v2", data_root=tmp)
            cfg, bible, mem = story_engine.init_project(cfg, title="CLI V2")
            story_engine.plan_episodes_from_idea(
                cfg, bible, mem, "Thiên Kiếp", num_episodes=1, scenes_per_episode=2
            )

            captured_kwargs: dict[str, object] = {}

            def _fake_render_ep(c, b, p, **kw):
                captured_kwargs.update(kw)
                out_mp4 = episode_dir(c, p.episode_num) / f"Episode_{p.episode_num:03d}.mp4"
                out_mp4.parent.mkdir(parents=True, exist_ok=True)
                _write_mp4_from_frames(out_mp4, [_make_rich_3d_textured_image(320, 180)] * 4, fps=12)
                return RenderJobResult(ok=True, episode_num=p.episode_num, output_mp4=str(out_mp4))

            with mock.patch.object(render_pipeline, "render_episode", side_effect=_fake_render_ep):
                rc = cli.main(
                    [
                        "render-episode",
                        "--slug",
                        "cli_v2",
                        "--episode",
                        "1",
                        "--data-root",
                        tmp,
                        "--offline-tts",
                        "--reroll-scene",
                        "scene_002",
                    ]
                )
            self.assertEqual(rc, 0)
            self.assertEqual(captured_kwargs.get("reroll_scenes"), ["scene_002"])

            # Verify demo-pilot calls ensure_character_portraits before export_google_flow_pack & render_episode
            call_order: list[str] = []

            def _spy_portraits(c, b, **kw):
                call_order.append("portraits")
                return {}

            def _spy_pack(c, b, ep, **kw):
                call_order.append(f"pack_{ep.episode_num}")
                return episode_dir(c, ep.episode_num) / "Google_Flow_Pack"

            def _spy_render(c, b, ep, **kw):
                call_order.append(f"render_{ep.episode_num}")
                out_mp4 = episode_dir(c, ep.episode_num) / f"Episode_{ep.episode_num:03d}.mp4"
                out_mp4.parent.mkdir(parents=True, exist_ok=True)
                out_mp4.write_bytes(b"mp4")
                return RenderJobResult(ok=True, episode_num=ep.episode_num, output_mp4=str(out_mp4))

            def _spy_stitch(ep_mp4s, out_p, **kw):
                call_order.append("stitch")
                Path(out_p).parent.mkdir(parents=True, exist_ok=True)
                Path(out_p).write_bytes(b"marathon")
                return RenderJobResult(ok=True, output_mp4=str(out_p))

            with (
                mock.patch.object(story_engine, "ensure_character_portraits", side_effect=_spy_portraits),
                mock.patch.object(quota_bridge, "export_google_flow_pack", side_effect=_spy_pack),
                mock.patch.object(render_pipeline, "render_episode", side_effect=_spy_render),
                mock.patch.object(render_pipeline, "stitch_marathon", side_effect=_spy_stitch),
            ):
                rc_demo = cli.main(
                    [
                        "demo-pilot",
                        "--slug",
                        "pilot_order",
                        "--data-root",
                        tmp,
                        "--scenes",
                        "4",
                        "--offline-tts",
                        "--min-free-gib",
                        "0.1",
                    ]
                )
            self.assertEqual(rc_demo, 0)
            self.assertEqual(
                call_order,
                ["portraits", "pack_1", "render_1", "pack_2", "render_2", "stitch"],
            )

    def test_app_v2_secrets_portraits_port_check_and_reroll(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            raw_gem = "AIzaAppSecretKey987654"
            raw_hf = "hf_AppSecretToken12345"
            secrets_store.save_secrets(
                secrets_store.SecretsConfig(
                    gemini_api_keys=[raw_gem],
                    hf_token=raw_hf,
                    chrome_debug_port=_get_unused_localhost_port(),
                ),
                data_root,
            )

            cfg = ProjectConfig(
                project_slug="app_v2_proj",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="App V2")
            # Seed 1 portrait on disk
            p_png = project_dir(cfg) / "characters" / "lam_hao_portrait.png"
            p_png.parent.mkdir(parents=True, exist_ok=True)
            _make_rich_3d_textured_image(256, 256).save(p_png, compress_level=1)
            bible.characters["lam_hao"].portrait_path = str(p_png)
            story_engine.plan_episodes_from_idea(
                cfg, bible, mem, "Thiên Kiếp", num_episodes=1, scenes_per_episode=4
            )

            studio = app.MakingMovieStudioApp()
            try:
                studio.root.withdraw()
                studio.var_data_root.set(str(data_root))
                studio.var_slug.set("app_v2_proj")
                studio._load_secrets_into_ui()

                # Masked display only — raw keys must never appear in Tk vars
                self.assertEqual(studio.var_secret_gemini.get(), "AIza...****")
                self.assertEqual(studio.var_secret_hf.get(), "hf_A...****")
                self.assertNotIn(raw_gem, studio.var_secrets_status.get())
                self.assertNotIn(raw_hf, studio.var_secrets_status.get())

                # Updating only HF token preserves existing raw Gemini key
                studio.var_secret_hf.set("hf_NewUpdatedToken777")
                studio._on_save_secrets()
                self._wait_studio_idle(studio)
                reloaded_sec = secrets_store.load_secrets(data_root)
                self.assertEqual(reloaded_sec.gemini_api_keys, [raw_gem])
                self.assertEqual(reloaded_sec.hf_token, "hf_NewUpdatedToken777")

                # Non-blocking port check reports Closed on unused localhost port
                orig_port_open = flow_browser_bridge.is_chrome_debug_port_open
                with mock.patch.object(
                    flow_browser_bridge,
                    "is_chrome_debug_port_open",
                    side_effect=lambda port=9222, host="127.0.0.1", timeout=0.1: orig_port_open(
                        port=port, host=host, timeout=min(0.1, float(timeout))
                    ),
                ):
                    studio._on_check_chrome_port()
                    self._wait_studio_idle(studio)
                self.assertIn("Closed", studio.var_port_status.get())

                # Portrait preview updates safely via dispatcher
                studio._refresh_portrait_previews(cfg, bible)
                self._wait_studio_idle(studio)
                self.assertIn("1/4", studio.portrait_info_label.cget("text"))

                # Re-roll Scene triggers force_reroll=True and saves storyboard.json
                reroll_called: list[tuple[str, bool]] = []

                def _fake_reroll_acq(scene, c, b, inbox, out_dir, **kw):
                    reroll_called.append((scene.scene_id, bool(kw.get("force_reroll"))))
                    img_p = Path(out_dir) / f"{scene.scene_id}_reroll.png"
                    d_p = Path(out_dir) / f"{scene.scene_id}_reroll_depth.png"
                    _make_rich_3d_textured_image(320, 180).save(img_p, compress_level=1)
                    estimate_local_depth_map(img_p, d_p, width=320, height=180)
                    return "tier0_ai_depth3d", {"image": img_p, "depth": d_p}

                studio.var_reroll_ep.set("1")
                studio.var_reroll_scene.set("scene_002")
                with mock.patch.object(quota_bridge, "acquire_scene_visual", side_effect=_fake_reroll_acq):
                    studio._on_reroll_scene()
                    self._wait_studio_idle(studio)

                self.assertEqual(reroll_called, [("scene_002", True)])
                sb = story_engine.load_storyboard(episode_dir(cfg, 1) / "storyboard.json")
                self.assertIn("scene_002_reroll.png", sb.scenes[1].visual_asset_path)
                self.assertIn("scene_002_reroll_depth.png", sb.scenes[1].depth_map_path)
            finally:
                studio.dispatcher.stop()
                try:
                    studio.root.destroy()
                except Exception:
                    pass
                gc.collect()


class TestForbiddenImportsIsolation(unittest.TestCase):
    def test_v2_modules_do_not_import_forbidden_libraries_or_render_pipeline(self) -> None:
        repo_root = str(Path(__file__).resolve().parent.parent)
        probe_code = (
            "import sys\n"
            "import making_movie\n"
            "eager = [m for m in ('making_movie.visual_qa_gate', 'making_movie.secrets_store', "
            "'making_movie.flow_browser_bridge', 'making_movie.ai_media_clients', "
            "'making_movie.story_engine', 'making_movie.quota_bridge', "
            "'making_movie.visual_vfx') if m in sys.modules]\n"
            "assert not eager, f'Eagerly imported V2 modules: {eager}'\n"
            "import making_movie.visual_qa_gate, making_movie.secrets_store, "
            "making_movie.flow_browser_bridge, making_movie.models, "
            "making_movie.ai_media_clients, making_movie.story_engine, "
            "making_movie.quota_bridge, making_movie.visual_vfx\n"
            "bad = [m for m in ('cv2', 'scipy', 'pytest', 'gradio_client', 'making_movie.render_pipeline') if m in sys.modules]\n"
            "assert not bad, f'Forbidden modules imported: {bad}'\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe_code],
            cwd=repo_root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            msg=f"Isolated import probe failed:\nstdout={proc.stdout}\nstderr={proc.stderr}",
        )


if __name__ == "__main__":
    unittest.main()
