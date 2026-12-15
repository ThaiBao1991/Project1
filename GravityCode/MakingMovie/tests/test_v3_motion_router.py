"""Unit tests for Milestone M3:
- ZeroKeyMediaClient multi-hf_tokens rotation, zerogpu_anon fast-fail (1 -> 0 attempts)
- _DIALOGUE_VIDEO_SPACES vs _ACTION_I2V_SPACES, audio_data & end_image_data Gradio binding, 1.0x pace
- video_motion_router: extract_last_frame, chain_from_prev_last_frame, FlowStudioBridge -> Veo -> HF order
- Strict rejection of static/zoompan clips and zero depth3d fallback (GenerativeMotionUnavailableError)
- quota_bridge V3 strictness & hf_tokens / flow_bridge_token redaction
"""

from __future__ import annotations

import base64
import json
import os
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
from typing import Any
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import (
    ai_media_clients,
    flow_studio_bridge,
    quota_bridge,
    video_motion_router,
    visual_vfx,
)
from making_movie.ai_media_clients import AIClientError, ZeroKeyMediaClient
from making_movie.flow_studio_bridge import TOKEN_HEADER, FlowStudioBridge
from making_movie.models import (
    CharacterProfile,
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    SceneTier,
    ShotSpec,
    ShotType,
    WorldBible,
    project_dir,
    read_json,
)
from making_movie.secrets_store import SecretsConfig
from making_movie.video_motion_router import (
    GenerativeMotionUnavailableError,
    extract_last_frame,
    resolve_shot_video,
)
from making_movie.visual_qa_gate import (
    check_non_rigid_video_motion,
    check_video_segment_quality,
)


def _make_rich_image(width: int = 640, height: int = 360, *, seed: int = 20261206) -> Image.Image:
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    base = 0.5 * np.sin(xs * 8.0 + ys * 5.0) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
    subj = np.exp(-(((xs - 0.50) ** 2) / 0.14 + ((ys - 0.38) ** 2) / 0.16))
    folds = np.tanh(14.0 * np.sin(xs * 65.0 + ys * 45.0)) * (0.25 + 0.75 * subj)
    fine = (
        0.55 * np.sin(xs * 140.0 + ys * 110.0)
        + 0.45 * np.cos(xs * 180.0 - ys * 150.0)
    ) * (0.35 + 1.0 * subj)
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 8.0, size=(height, width)).astype(np.float32) * (0.20 + 1.0 * subj)
    r = 95.0 + 55.0 * base + 85.0 * folds + 28.0 * fine + grain
    g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 74.0 * folds + 26.0 * fine + grain
    b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 80.0 * folds + 28.0 * fine + grain
    arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB")


def _write_mp4_from_frames(
    out_mp4: Path, frames: list[Image.Image], fps: int = 24, *, crf: int = 14
) -> Path:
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
        str(int(crf)),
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
    _, err = proc.communicate(timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {err.decode('utf-8', errors='replace')}")
    return out_mp4


def _make_nonrigid_mp4(
    out_mp4: Path,
    *,
    width: int = 480,
    height: int = 270,
    n_frames: int = 24,
    fps: int = 24,
    final_frame_tint: tuple[int, int, int] | None = None,
) -> Path:
    base_img = _make_rich_image(width, height)
    arr0 = np.asarray(base_img, dtype=np.float32)
    yy, xx = np.meshgrid(
        np.arange(height, dtype=np.float32),
        np.arange(width, dtype=np.float32),
        indexing="ij",
    )
    frames: list[Image.Image] = []
    for i in range(n_frames):
        t = i / float(max(1, n_frames))
        dx = 12.0 * np.sin(yy * 0.035 + t * 4.5) * np.cos(xx * 0.025 - t * 3.0)
        dy = 10.0 * np.cos(xx * 0.03 + t * 5.0)
        sx = np.clip(np.rint(xx + dx).astype(np.int32), 0, width - 1)
        sy = np.clip(np.rint(yy + dy).astype(np.int32), 0, height - 1)
        frame = arr0[sy, sx].copy()
        frame = np.clip(
            frame + 22.0 * np.sin(xx * 0.05 + yy * 0.05 + t * 10.0)[..., None],
            0,
            255,
        ).astype(np.uint8)
        if final_frame_tint is not None and i >= n_frames - 2:
            frame[:40, :40] = np.array(final_frame_tint, dtype=np.uint8)
        frames.append(Image.fromarray(frame))
    return _write_mp4_from_frames(out_mp4, frames, fps=fps)


def _make_static_mp4(
    out_mp4: Path, *, width: int = 320, height: int = 180, n_frames: int = 16
) -> Path:
    img = _make_rich_image(width, height)
    return _write_mp4_from_frames(out_mp4, [img] * n_frames, fps=16, crf=0)


def _make_zoompan_mp4(out_mp4: Path, tmp_dir: Path) -> Path:
    png = tmp_dir / "zp_src.png"
    _make_rich_image(480, 270).save(png)
    subprocess.run(
        [
            FFMPEG_BIN,
            "-y",
            "-nostdin",
            "-loop",
            "1",
            "-i",
            str(png),
            "-vf",
            "scale=480:270,zoompan=z='min(zoom+0.004,1.18)':d=12:s=480x270:fps=16",
            "-t",
            "0.75",
            "-c:v",
            "libx264",
            "-preset",
            "ultrafast",
            "-pix_fmt",
            "yuv420p",
            str(out_mp4),
        ],
        capture_output=True,
        check=True,
    )
    return out_mp4


def _write_test_wav(path: Path, duration_sec: float = 1.0, sample_rate: int = 16000) -> Path:
    n_samples = int(duration_sec * sample_rate)
    t = np.linspace(0.0, duration_sec, n_samples, endpoint=False)
    samples = (np.sin(2.0 * np.pi * 440.0 * t) * 0.15 * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(samples.tobytes())
    return path


def _mock_resp(
    *,
    status_code: int = 200,
    json_data: object | None = None,
    content: bytes = b"",
    text: str = "",
    sse_lines: list[str] | None = None,
) -> mock.MagicMock:
    resp = mock.MagicMock()
    resp.status_code = status_code
    resp.content = content
    resp.text = text
    resp.headers = {}
    if json_data is not None:
        resp.json.return_value = json_data
    if sse_lines is not None:
        resp.iter_lines.return_value = iter(sse_lines)
    return resp


def _http_json(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    payload: dict | None = None,
) -> tuple[int, dict]:
    data = None
    req_headers = dict(headers or {})
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req_headers.setdefault("Connection", "close")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        try:
            raw = exc.read().decode("utf-8", errors="replace")
            return exc.code, json.loads(raw) if raw else {}
        finally:
            exc.close()


_MOD_TMP: tempfile.TemporaryDirectory[str] | None = None
_MOD_FIXTURES: dict[str, Any] = {}


def setUpModule() -> None:
    global _MOD_TMP, _MOD_FIXTURES
    _MOD_TMP = tempfile.TemporaryDirectory()
    mdir = Path(_MOD_TMP.name)
    nr_mp4 = _make_nonrigid_mp4(
        mdir / "mod_nonrigid.mp4",
        width=320,
        height=180,
        n_frames=12,
        fps=16,
        final_frame_tint=(245, 220, 40),
    )
    st_mp4 = _make_static_mp4(mdir / "mod_static.mp4", width=320, height=180, n_frames=16)
    zp_mp4 = _make_zoompan_mp4(mdir / "mod_zoompan.mp4", mdir)
    seed_png = mdir / "mod_seed.png"
    _make_rich_image(320, 180, seed=11).save(seed_png)
    end_png = mdir / "mod_end.png"
    _make_rich_image(320, 180, seed=22).save(end_png)
    wav_path = _write_test_wav(mdir / "mod_voice.wav", duration_sec=0.75)
    _MOD_FIXTURES = {
        "nonrigid_mp4": nr_mp4,
        "nonrigid_bytes": nr_mp4.read_bytes(),
        "static_mp4": st_mp4,
        "static_b64": base64.b64encode(st_mp4.read_bytes()).decode("ascii"),
        "nonrigid_b64": base64.b64encode(nr_mp4.read_bytes()).decode("ascii"),
        "zoompan_mp4": zp_mp4,
        "seed_png": seed_png,
        "end_png": end_png,
        "wav_path": wav_path,
    }


def tearDownModule() -> None:
    global _MOD_TMP, _MOD_FIXTURES
    _MOD_FIXTURES = {}
    if _MOD_TMP is not None:
        _MOD_TMP.cleanup()
        _MOD_TMP = None


class TestM3ImportIsolation(unittest.TestCase):
    def test_m3_import_isolation_and_no_forbidden_libs(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        probe = (
            "import sys\n"
            "import making_movie\n"
            "eager = [m for m in ('making_movie.ai_media_clients', 'making_movie.video_motion_router', "
            "'making_movie.quota_bridge', 'making_movie.flow_studio_bridge', 'making_movie.render_pipeline') "
            "if m in sys.modules]\n"
            "assert not eager, f'Eagerly imported: {eager}'\n"
            "import making_movie.ai_media_clients, making_movie.video_motion_router, making_movie.quota_bridge\n"
            "bad = [m for m in ('cv2', 'scipy', 'pytest', 'gradio_client', 'making_movie.render_pipeline') "
            "if m in sys.modules]\n"
            "assert not bad, f'Forbidden modules imported: {bad}'\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=f"{proc.stdout}\n{proc.stderr}")


class TestM3HFTokenRotationAndZeroGpu(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not _MOD_FIXTURES:
            setUpModule()
        cls.raw_mp4 = _MOD_FIXTURES["nonrigid_mp4"]
        cls.raw_bytes = _MOD_FIXTURES["nonrigid_bytes"]
        cls.seed_png = _MOD_FIXTURES["seed_png"]
        cls.end_png = _MOD_FIXTURES["end_png"]
        cls.wav_path = _MOD_FIXTURES["wav_path"]

    def test_hf_tokens_rotation_ignores_zerogpu_anon_and_redacts_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            tok_a = "hf_SecretTokenAlpha_1111"
            tok_b = "hf_SecretTokenBeta_2222"
            tok_c = "hf_SecretTokenGamma_3333"

            # Pre-seed an active zerogpu_anon cooldown to verify authenticated clients ignore it
            anon_probe = ZeroKeyMediaClient(data_root=tdir)
            anon_probe._record_zerogpu_anon_cooldown("ZeroGPU quota exceeded earlier")

            raw_bytes = self.raw_bytes
            seed_png = self.seed_png

            client = ZeroKeyMediaClient(
                data_root=tdir,
                hf_tokens=[tok_a, tok_b, tok_c],
                i2v_timeout_sec=20.0,
            )
            self.assertNotIn(tok_a, repr(client))
            self.assertNotIn(tok_b, repr(client))
            self.assertNotIn(tok_c, repr(client))

            seen_auths: list[str] = []

            def _fake_request(method, url, **kwargs):
                auth = str((kwargs.get("headers") or {}).get("Authorization") or "")
                if "/gradio_api/info" in url:
                    return _mock_resp(status_code=200, json_data={})
                if "/gradio_api/upload" in url:
                    return _mock_resp(status_code=200, json_data=[{"path": "/tmp/in.png"}])
                if "/gradio_api/call/" in url and method == "POST":
                    seen_auths.append(auth)
                    if tok_a in auth:
                        return _mock_resp(
                            status_code=429,
                            text=f"ZeroGPU quota exceeded for {tok_a}",
                        )
                    if tok_b in auth:
                        return _mock_resp(
                            status_code=401,
                            text=f"Invalid token {tok_b}",
                        )
                    if tok_c in auth:
                        return _mock_resp(status_code=200, json_data={"event_id": "evt_ok_1"})
                    return _mock_resp(status_code=500, text="unexpected")
                if "/evt_ok_1" in url and method == "GET":
                    return _mock_resp(
                        status_code=200,
                        sse_lines=[
                            "event: complete",
                            'data: [{"video": {"url": "https://zerogpu-aoti-wan2-2-fp8da-aoti-faster.hf.space/gradio_api/file=out.mp4"}}]',
                            "",
                        ],
                    )
                if "file=out.mp4" in url:
                    return _mock_resp(status_code=200, content=raw_bytes)
                return _mock_resp(status_code=404)

            out_mp4 = tdir / "shot_rot.mp4"
            with (
                mock.patch.object(client, "_pace_host", return_value=None),
                mock.patch.object(client._session, "request", side_effect=_fake_request),
            ):
                res_path, res_src = client.generate_shot_i2v(
                    "Lâm Hạo tung kiếm khí",
                    out_mp4,
                    first_frame_path=seed_png,
                    motion_kind="action_motion",
                    target_duration_sec=0.75,
                    width=320,
                    height=180,
                    fps=16,
                    enforce_qa=False,
                )

            self.assertEqual(res_path, out_mp4)
            self.assertEqual(res_src, "hf:zerogpu-aoti-wan2-2-fp8da-aoti-faster")
            self.assertTrue(out_mp4.is_file())
            self.assertEqual(
                seen_auths,
                [f"Bearer {tok_a}", f"Bearer {tok_b}", f"Bearer {tok_c}"],
            )
            # Token A and Token B cooled down by hash; Token C succeeded; no raw token in health JSON
            health_text = client.health_path.read_text(encoding="utf-8")
            for raw_tok in (tok_a, tok_b, tok_c):
                self.assertNotIn(raw_tok, health_text)
            health_data = read_json(client.health_path)
            self.assertIn(client._token_health_key(tok_a), health_data["sources"])
            self.assertIn(client._token_health_key(tok_b), health_data["sources"])
            self.assertTrue(client._is_token_cooled_down(tok_a))
            self.assertTrue(client._is_token_cooled_down(tok_b))
            self.assertFalse(client._is_token_cooled_down(tok_c))

    def test_zerogpu_anon_fast_fail_in_1_attempt_then_0_attempts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            seed_png = self.seed_png

            probed_hosts: list[str] = []

            def _anon_quota_request(method, url, **kwargs):
                if "/gradio_api/info" in url:
                    return _mock_resp(status_code=200, json_data={})
                if "/gradio_api/upload" in url:
                    return _mock_resp(status_code=200, json_data=[{"path": "/tmp/in.png"}])
                if "/gradio_api/call/" in url:
                    probed_hosts.append(url.split("/gradio_api/")[0])
                    return _mock_resp(status_code=429, text="ZeroGPU quota exceeded")
                return _mock_resp(status_code=500, text="unexpected")

            client1 = ZeroKeyMediaClient(data_root=tdir, i2v_timeout_sec=15.0)
            with (
                mock.patch.object(client1, "_pace_host", return_value=None),
                mock.patch.object(client1._session, "request", side_effect=_anon_quota_request),
            ):
                p1, s1 = client1.generate_shot_i2v(
                    "Sword strike",
                    tdir / "anon1.mp4",
                    first_frame_path=seed_png,
                    motion_kind="action_motion",
                    target_duration_sec=1.0,
                )

            self.assertIsNone(p1)
            self.assertEqual(s1, "hf_zerogpu_anon_cooldown")
            self.assertEqual(len(probed_hosts), 1)
            self.assertTrue(client1._is_source_cooled_down("zerogpu_anon"))

            # Second call on a fresh anonymous client must fast-fail in 0 HTTP attempts
            probed_hosts.clear()
            client2 = ZeroKeyMediaClient(data_root=tdir, i2v_timeout_sec=15.0)
            with mock.patch.object(
                client2._session,
                "request",
                side_effect=AssertionError("Must not issue HTTP requests while zerogpu_anon is cooled down"),
            ):
                p2, s2 = client2.generate_shot_i2v(
                    "Second shot",
                    tdir / "anon2.mp4",
                    first_frame_path=seed_png,
                    motion_kind="dialogue_speaking",
                    target_duration_sec=1.0,
                )
            self.assertIsNone(p2)
            self.assertEqual(s2, "hf_zerogpu_anon_cooldown")
            self.assertEqual(probed_hosts, [])

    def test_dialogue_vs_action_spaces_audio_end_image_and_1x_pace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            seed_png = self.seed_png
            end_png = self.end_png
            wav_path = self.wav_path
            raw_bytes = self.raw_bytes

            # 1. dialogue_speaking selects _DIALOGUE_VIDEO_SPACES and binds audio_data
            client_dlg = ZeroKeyMediaClient(
                data_root=tdir / "dlg",
                hf_tokens=["hf_dlg_token_1234"],
                i2v_timeout_sec=20.0,
            )
            dlg_calls: list[tuple[str, list]] = []
            uploaded_files_dlg: list[str] = []

            def _dlg_request(method, url, **kwargs):
                if "/gradio_api/info" in url:
                    return _mock_resp(
                        status_code=200,
                        json_data={
                            "named_endpoints": {
                                "/predict": {
                                    "parameters": [
                                        {"parameter_name": "image", "component": "image"},
                                        {"parameter_name": "audio_path", "component": "audio"},
                                        {"parameter_name": "prompt", "component": "textbox"},
                                    ]
                                }
                            }
                        },
                    )
                if "/gradio_api/upload" in url:
                    fname = kwargs["files"]["files"][0]
                    uploaded_files_dlg.append(fname)
                    return _mock_resp(status_code=200, json_data=[{"path": f"/tmp/{fname}"}])
                if "/gradio_api/call/predict" in url and method == "POST":
                    dlg_calls.append((url, kwargs["json"]["data"]))
                    return _mock_resp(status_code=200, json_data={"event_id": "evt_dlg"})
                if "/evt_dlg" in url:
                    return _mock_resp(
                        status_code=200,
                        sse_lines=[
                            "event: complete",
                            'data: [{"video": {"url": "https://wan-ai-wan2-2-s2v.hf.space/gradio_api/file=dlg.mp4"}}]',
                            "",
                        ],
                    )
                if "file=dlg.mp4" in url:
                    return _mock_resp(status_code=200, content=raw_bytes)
                return _mock_resp(status_code=404)

            with (
                mock.patch.object(client_dlg, "_pace_host", return_value=None),
                mock.patch.object(client_dlg._session, "request", side_effect=_dlg_request),
            ):
                p_dlg, src_dlg = client_dlg.generate_shot_i2v(
                    "Character speaks naturally",
                    tdir / "dlg_out.mp4",
                    first_frame_path=seed_png,
                    audio_path=wav_path,
                    motion_kind="dialogue_speaking",
                    target_duration_sec=0.75,
                    width=320,
                    height=180,
                    fps=16,
                    enforce_qa=False,
                )

            self.assertEqual(src_dlg, "hf:wan-ai-wan2-2-s2v")
            self.assertTrue(p_dlg is not None and p_dlg.is_file())
            self.assertEqual(uploaded_files_dlg, ["input_first_frame.png", "mod_voice.wav"])
            self.assertIn("wan-ai-wan2-2-s2v.hf.space", dlg_calls[0][0])
            sent_data = dlg_calls[0][1]
            self.assertEqual(sent_data[0]["path"], "/tmp/input_first_frame.png")
            self.assertEqual(sent_data[1]["path"], "/tmp/mod_voice.wav")
            self.assertAlmostEqual(
                ai_media_clients._probe_video_duration_sec(p_dlg), 0.75, delta=0.15
            )

            # 2. action_motion with end_image_path prioritizes wan-2-2-first-last-frame & binds end_image_data
            client_act = ZeroKeyMediaClient(
                data_root=tdir / "act",
                hf_tokens=["hf_act_token_5678"],
                i2v_timeout_sec=20.0,
            )
            act_calls: list[tuple[str, list]] = []

            def _act_request(method, url, **kwargs):
                if "/gradio_api/info" in url:
                    return _mock_resp(
                        status_code=200,
                        json_data={
                            "named_endpoints": {
                                "/generate_video": {
                                    "parameters": [
                                        {"parameter_name": "first_frame", "component": "image"},
                                        {"parameter_name": "end_image", "component": "image"},
                                        {"parameter_name": "prompt", "component": "textbox"},
                                    ]
                                }
                            }
                        },
                    )
                if "/gradio_api/upload" in url:
                    fname = kwargs["files"]["files"][0]
                    return _mock_resp(status_code=200, json_data=[{"path": f"/tmp/{fname}"}])
                if "/gradio_api/call/generate_video" in url and method == "POST":
                    act_calls.append((url, kwargs["json"]["data"]))
                    return _mock_resp(status_code=200, json_data={"event_id": "evt_act"})
                if "/evt_act" in url:
                    return _mock_resp(
                        status_code=200,
                        sse_lines=[
                            "event: complete",
                            'data: [{"video": {"url": "https://multimodalart-wan-2-2-first-last-frame.hf.space/gradio_api/file=act.mp4"}}]',
                            "",
                        ],
                    )
                if "file=act.mp4" in url:
                    return _mock_resp(status_code=200, content=raw_bytes)
                return _mock_resp(status_code=404)

            with (
                mock.patch.object(client_act, "_pace_host", return_value=None),
                mock.patch.object(client_act._session, "request", side_effect=_act_request),
            ):
                p_act, src_act = client_act.generate_shot_i2v(
                    "Dynamic sword duel transition",
                    tdir / "act_out.mp4",
                    first_frame_path=seed_png,
                    end_image_path=end_png,
                    motion_kind="action_motion",
                    target_duration_sec=0.75,
                    width=320,
                    height=180,
                    fps=16,
                    enforce_qa=False,
                )

            self.assertEqual(src_act, "hf:multimodalart-wan-2-2-first-last-frame")
            self.assertTrue(p_act is not None and p_act.is_file())
            self.assertEqual(act_calls[0][1][0]["path"], "/tmp/input_first_frame.png")
            self.assertEqual(act_calls[0][1][1]["path"], "/tmp/input_end_frame.png")


class TestM3VideoMotionRouter(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not _MOD_FIXTURES:
            setUpModule()
        cls.nonrigid_mp4 = _MOD_FIXTURES["nonrigid_mp4"]
        cls.nonrigid_b64 = _MOD_FIXTURES["nonrigid_b64"]
        cls.static_mp4 = _MOD_FIXTURES["static_mp4"]
        cls.static_b64 = _MOD_FIXTURES["static_b64"]
        cls.zoompan_mp4 = _MOD_FIXTURES["zoompan_mp4"]
        cls.portrait_png = _MOD_FIXTURES["seed_png"]
        cls.wav_path = _MOD_FIXTURES["wav_path"]

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tdir = Path(self._tmp.name)
        self.bridge: FlowStudioBridge | None = None

    def tearDown(self) -> None:
        if self.bridge is not None:
            self.bridge.stop()
            self.bridge = None
        flow_studio_bridge.stop_flow_bridge()
        self._tmp.cleanup()

    def _sample_config_and_bible(self, *, quota_mode: str = QuotaMode.ZERO_QUOTA.value) -> tuple[ProjectConfig, WorldBible]:
        cfg = ProjectConfig(
            project_slug="m3_router_proj",
            data_root=str(self.tdir),
            quota_mode=quota_mode,
            resolution_profile="720p30",
            require_generative_motion=True,
        )
        portrait = self.portrait_png
        bible = WorldBible(
            project_slug="m3_router_proj",
            title="Thanh Vân M3",
            locations={"spirit_tree": "Linh Thụ phát sáng lam ngọc"},
            characters={
                "lam_hao": CharacterProfile(
                    char_id="lam_hao",
                    name="Lâm Hạo",
                    portrait_path=str(portrait),
                    visual_dna_en={"age_gender": "20-year-old cultivator"},
                )
            },
        )
        return cfg, bible

    def test_extract_last_frame_and_chain_from_prev_last_frame_via_flow_bridge(self) -> None:
        prev_mp4 = self.nonrigid_mp4
        last_png = extract_last_frame(prev_mp4, self.tdir / "extracted_last.png")
        self.assertTrue(last_png.is_file())
        with Image.open(last_png) as im:
            patch = np.asarray(im.convert("RGB"))[:25, :25].mean(axis=(0, 1))
        # Verify extracted last frame preserved the gold corner tint from final frames
        self.assertGreater(float(patch[0]), 200.0)
        self.assertGreater(float(patch[1]), 180.0)
        self.assertLess(float(patch[2]), 90.0)

        # Start loopback FlowStudioBridge with mock worker capturing ingredient_b64
        self.bridge = FlowStudioBridge(port=0, bridge_token="m3_flow_tok", data_root=self.tdir)
        self.bridge.start()
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: "m3_flow_tok"}
        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})

        flow_b64 = self.nonrigid_b64
        captured_ingredients: list[str] = []
        stop_ev = threading.Event()

        def worker() -> None:
            while not stop_ev.is_set():
                code, hb = _http_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": "slot_1"},
                )
                if code == 200 and hb.get("job"):
                    job = hb["job"]
                    captured_ingredients.append(str(job.get("ingredient_b64") or ""))
                    _http_json(
                        f"{base}/api/flow/result",
                        method="POST",
                        headers=hdrs,
                        payload={
                            "job_id": job["job_id"],
                            "slot_id": "slot_1",
                            "ok": True,
                            "video_b64": flow_b64,
                        },
                    )
                    break
                time.sleep(0.02)

        wt = threading.Thread(target=worker, daemon=True)
        wt.start()
        try:
            cfg, bible = self._sample_config_and_bible()
            shot2 = ShotSpec(
                shot_id="scene_001_shot_02",
                scene_id="scene_001",
                shot_index=2,
                shot_type=ShotType.FIRST_LAST_CHAIN.value,
                duration_sec=1.0,
                actor_motion_prompt="Lâm Hạo vung kiếm tiếp nối",
                environment_motion_prompt="Sương mù cuộn xoáy",
                camera_prompt="35mm tracking dolly",
                chain_from_prev_last_frame=True,
                characters_present=["lam_hao"],
            )
            out_dir = self.tdir / "ep_001" / "shots"
            with mock.patch.object(
                visual_vfx,
                "render_depth_3d_motion_clip",
                side_effect=AssertionError("Must never call depth3d"),
            ):
                tier, out_path = resolve_shot_video(
                    shot2,
                    cfg,
                    bible,
                    out_dir,
                    prev_shot_mp4=prev_mp4,
                    flow_bridge=self.bridge,
                )
        finally:
            stop_ev.set()
            wt.join(timeout=2.0)

        self.assertEqual(tier, "tier2_flow_studio")
        self.assertTrue(out_path.is_file())
        self.assertTrue(shot2.first_frame_path)
        self.assertEqual(len(captured_ingredients), 1)
        expected_b64 = base64.b64encode(Path(shot2.first_frame_path).read_bytes()).decode("ascii")
        self.assertEqual(captured_ingredients[0], expected_b64)

    def test_fallback_flow_to_hf_and_rejects_static_zoompan_with_zero_depth3d(self) -> None:
        cfg, bible = self._sample_config_and_bible()
        shot = ShotSpec(
            shot_id="scene_001_shot_01",
            scene_id="scene_001",
            shot_index=1,
            shot_type=ShotType.DIALOGUE_SPEAKING.value,
            duration_sec=1.0,
            actor_motion_prompt="Lâm Hạo lên tiếng",
            environment_motion_prompt="Lá linh thụ lay động",
            camera_prompt="50mm medium shot",
            characters_present=["lam_hao"],
        )
        wav_path = self.wav_path
        out_dir = self.tdir / "ep_001" / "shots"

        # 1. Flow inactive -> falls back to HF generate_shot_i2v passing audio_path
        hf_clip = self.nonrigid_mp4
        hf_calls: list[dict] = []

        class _MockClient:
            _hf_tokens = ["hf_tok_router_1"]

            @staticmethod
            def _is_source_cooled_down(_name: str) -> bool:
                return False

            def generate_shot_i2v(self, prompt, out_path, **kwargs):
                hf_calls.append({"prompt": prompt, **kwargs})
                Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                Path(out_path).write_bytes(hf_clip.read_bytes())
                return Path(out_path), "hf:wan-ai-wan2-2-s2v"

        with mock.patch.object(
            visual_vfx,
            "render_depth_3d_motion_clip",
            side_effect=AssertionError("Must never call depth3d"),
        ):
            tier, res_path = resolve_shot_video(
                shot,
                cfg,
                bible,
                out_dir,
                audio_path=wav_path,
                media_client=_MockClient(),  # type: ignore[arg-type]
                enforce_qa=False,
            )
        self.assertEqual(tier, "tier0_hf_i2v")
        self.assertTrue(res_path.is_file())
        self.assertEqual(hf_calls[0]["motion_kind"], "dialogue_speaking")
        self.assertEqual(hf_calls[0]["audio_path"], wav_path)

        # 2. Static & zoompan clips from Flow/HF are strictly rejected -> raises GenerativeMotionUnavailableError
        zoompan_mp4 = self.zoompan_mp4

        self.bridge = FlowStudioBridge(port=0, bridge_token="tok_bad", data_root=self.tdir)
        self.bridge.start()
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: "tok_bad"}
        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        static_b64 = self.static_b64
        stop_ev = threading.Event()

        def bad_worker() -> None:
            while not stop_ev.is_set():
                code, hb = _http_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": "slot_1"},
                )
                if code == 200 and hb.get("job"):
                    _http_json(
                        f"{base}/api/flow/result",
                        method="POST",
                        headers=hdrs,
                        payload={
                            "job_id": hb["job"]["job_id"],
                            "slot_id": "slot_1",
                            "ok": True,
                            "video_b64": static_b64,
                        },
                    )
                    break
                time.sleep(0.02)

        class _ZoompanHFClient:
            _hf_tokens = ["hf_tok_zp"]

            @staticmethod
            def _is_source_cooled_down(_name: str) -> bool:
                return False

            def generate_shot_i2v(self, prompt, out_path, **kwargs):
                Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                Path(out_path).write_bytes(zoompan_mp4.read_bytes())
                return Path(out_path), "hf:fake-zoompan"

        wt = threading.Thread(target=bad_worker, daemon=True)
        wt.start()
        try:
            with (
                mock.patch.object(
                    visual_vfx,
                    "render_depth_3d_motion_clip",
                    side_effect=AssertionError("Must never fall back to depth3d"),
                ),
                self.assertRaises(GenerativeMotionUnavailableError) as ctx,
            ):
                resolve_shot_video(
                    shot,
                    cfg,
                    bible,
                    out_dir,
                    flow_bridge=self.bridge,
                    media_client=_ZoompanHFClient(),  # type: ignore[arg-type]
                )
        finally:
            stop_ev.set()
            wt.join(timeout=2.0)

        err_msg = str(ctx.exception)
        self.assertIn("slot", err_msg.lower())
        self.assertIn("hf_tokens", err_msg.lower())

    def test_resolve_shot_video_priority_inbox_and_gemini_veo(self) -> None:
        cfg_zero, bible = self._sample_config_and_bible(quota_mode=QuotaMode.ZERO_QUOTA.value)
        ep_inbox = self.tdir / cfg_zero.project_slug / "episodes" / "ep_001" / "inbox_clips"
        ep_inbox.mkdir(parents=True, exist_ok=True)
        inbox_mp4 = ep_inbox / "scene_001_shot_01.mp4"
        inbox_mp4.write_bytes(self.nonrigid_mp4.read_bytes())

        shot = ShotSpec(
            shot_id="scene_001_shot_01",
            scene_id="scene_001",
            shot_index=1,
            shot_type=ShotType.CHARACTER_ACTION.value,
            duration_sec=1.0,
            characters_present=["lam_hao"],
        )
        out_dir = self.tdir / cfg_zero.project_slug / "episodes" / "ep_001" / "shots"
        sec_with_gem = SecretsConfig(gemini_api_keys=["AIzaFakeVeoKey_1234"])

        class _ExplodingHF:
            _hf_tokens = ["hf_tok_prio"]

            @staticmethod
            def _is_source_cooled_down(_name: str) -> bool:
                return False

            def generate_shot_i2v(self, *args, **kwargs):
                raise AssertionError("HF should not be called when inbox or Veo wins")

        # 1. inbox_clips/<shot_id>.mp4 wins ahead of Flow/Veo/HF
        with (
            mock.patch.object(
                video_motion_router,
                "_try_gemini_veo",
                side_effect=AssertionError("Veo should not run when inbox wins"),
            ),
            mock.patch.object(
                visual_vfx,
                "render_depth_3d_motion_clip",
                side_effect=AssertionError("Must never call depth3d"),
            ),
        ):
            tier1, path1 = resolve_shot_video(
                shot,
                cfg_zero,
                bible,
                out_dir,
                secrets=sec_with_gem,
                media_client=_ExplodingHF(),  # type: ignore[arg-type]
                enforce_qa=False,
                episode_num=1,
            )
        self.assertEqual(tier1, "tier2_inbox")
        self.assertEqual(path1, inbox_mp4)

        # 2. force_reroll=True bypasses inbox; zero_quota skips Veo and calls HF
        hf_clip = self.nonrigid_mp4

        class _PassHF:
            _hf_tokens = ["hf_tok_prio"]

            @staticmethod
            def _is_source_cooled_down(_name: str) -> bool:
                return False

            def generate_shot_i2v(self, prompt, out_path, **kwargs):
                Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                Path(out_path).write_bytes(hf_clip.read_bytes())
                return Path(out_path), "hf:zerogpu-aoti-wan2-2-fp8da-aoti-faster"

        with mock.patch.object(
            video_motion_router,
            "_try_gemini_veo",
            side_effect=AssertionError("Must skip Gemini Veo in zero_quota"),
        ):
            tier2, path2 = resolve_shot_video(
                shot,
                cfg_zero,
                bible,
                out_dir,
                secrets=sec_with_gem,
                media_client=_PassHF(),  # type: ignore[arg-type]
                force_reroll=True,
                enforce_qa=False,
                episode_num=1,
            )
        self.assertEqual(tier2, "tier0_hf_i2v")
        self.assertTrue(path2.is_file())

        # 3. hybrid_quota + gemini_api_keys runs Gemini Veo ahead of HF
        cfg_hyb, _ = self._sample_config_and_bible(quota_mode=QuotaMode.HYBRID_QUOTA.value)

        def _fake_veo(prompt, veo_out, **kwargs):
            Path(veo_out).parent.mkdir(parents=True, exist_ok=True)
            Path(veo_out).write_bytes(hf_clip.read_bytes())
            return "veo-3.0-generate-preview"

        with mock.patch.object(video_motion_router, "_try_gemini_veo", side_effect=_fake_veo):
            tier3, path3 = resolve_shot_video(
                shot,
                cfg_hyb,
                bible,
                out_dir,
                secrets=sec_with_gem,
                media_client=_ExplodingHF(),  # type: ignore[arg-type]
                force_reroll=True,
                enforce_qa=False,
                episode_num=1,
            )
        self.assertEqual(tier3, "tier1_veo")
        self.assertTrue(path3.is_file())


class TestM3QuotaBridgeStrictnessAndRedaction(unittest.TestCase):
    def test_collect_secret_tokens_and_strict_no_depth3d_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            sec = SecretsConfig(
                hf_tokens=["hf_multi_one_secret", "hf_multi_two_secret"],
                flow_bridge_token="flow_bridge_secret_xyz",
            )
            collected = quota_bridge._collect_secret_tokens(sec)
            self.assertIn("hf_multi_one_secret", collected)
            self.assertIn("hf_multi_two_secret", collected)
            self.assertIn("flow_bridge_secret_xyz", collected)

            cfg_v3 = ProjectConfig(
                project_slug="qb_v3",
                data_root=str(tdir),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                require_generative_motion=True,
            )
            project_dir(cfg_v3).mkdir(parents=True, exist_ok=True)
            bible = WorldBible(project_slug="qb_v3", title="QB V3")
            sc = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier=SceneTier.TIER_A.value,
                target_duration_sec=1.0,
            )

            class _Dead0KClient:
                def generate_image(self, prompt, out_path, **kwargs):
                    _make_rich_image(480, 270).save(out_path)
                    return Path(out_path), "mock_img"

                def generate_shot_i2v(self, *args, **kwargs):
                    return None, "hf_zerogpu_anon_cooldown"

                def generate_i2v(self, *args, **kwargs):
                    return None, "i2v_unavailable_fallback_depth3d"

            with self.assertRaises(GenerativeMotionUnavailableError):
                quota_bridge.acquire_scene_visual(
                    sc,
                    cfg_v3,
                    bible,
                    {},
                    tdir / "assets",
                    ai_client=_Dead0KClient(),  # type: ignore[arg-type]
                    secrets=sec,
                )

            # Even on V2 config (require_generative_motion=False), allow_depth3d_fallback=False blocks depth3d
            cfg_v2 = ProjectConfig(
                project_slug="qb_v2",
                data_root=str(tdir),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                require_generative_motion=False,
            )
            with self.assertRaises(GenerativeMotionUnavailableError):
                quota_bridge.acquire_scene_visual(
                    sc,
                    cfg_v2,
                    bible,
                    {},
                    tdir / "assets",
                    ai_client=_Dead0KClient(),  # type: ignore[arg-type]
                    secrets=sec,
                    allow_depth3d_fallback=False,
                )


if __name__ == "__main__":
    unittest.main()
