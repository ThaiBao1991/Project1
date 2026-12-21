"""Black-box acceptance tests for MakingMovie Studio V3 (M1, M2, M3 & M4 contracts).

Covers:
1. ShotDirector & ShotSpec JSON roundtrip
2. secrets_store multi-hf_tokens, sync, masking, and flow_bridge_token persistence
3. flow_browser_launcher & MakingMovieFlowAddon MV3 contract
4. FlowStudioBridge loopback fast-fail, health, round-robin, and quota failover
5. check_non_rigid_video_motion rejection of static/zoompan & acceptance of non-rigid clips
6. cli.py 10 subcommands & require_generative_motion default / --legacy-depth3d opt-out
7. video_motion_router.resolve_shot_video strict GenerativeMotionUnavailableError (no depth3d/zoompan)
8. ZeroKeyMediaClient multi-hf_tokens rotation & zerogpu_anon cooldown isolation
"""

from __future__ import annotations

import argparse
import base64
import contextlib
import io
import json
import os
import subprocess
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

import cli
from making_movie import flow_browser_launcher, flow_studio_bridge, secrets_store, video_motion_router
from making_movie.ai_media_clients import ZeroKeyMediaClient
from making_movie.flow_studio_bridge import (
    SLOT_QUOTA_COOLDOWN_SEC,
    TOKEN_HEADER,
    FlowStudioBridge,
    submit_flow_video_job,
)
from making_movie.models import (
    CharacterProfile,
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    ShotSpec,
    ShotType,
    WorldBible,
    read_json,
)
from making_movie.presets import BUILTIN_PRESETS
from making_movie.secrets_store import (
    SecretsConfig,
    ensure_flow_bridge_token,
    load_secrets,
    save_secrets,
)
from making_movie.shot_director import (
    IDEAL_MAX_SHOT_SEC,
    IDEAL_MIN_SHOT_SEC,
    ShotDirector,
)
from making_movie.video_motion_router import (
    GenerativeMotionUnavailableError,
    resolve_shot_video,
)
from making_movie.visual_qa_gate import (
    StaticSlideshowDetectedError,
    VisualQualityError,
    check_non_rigid_video_motion,
)


REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "MakingMovieFlowAddon"


_NO_PROXY_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def _http_json(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    payload: dict | None = None,
    timeout: float = 15.0,
) -> tuple[int, dict]:
    req_headers = dict(headers or {})
    req_headers.setdefault("Connection", "close")
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with _NO_PROXY_OPENER.open(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        try:
            raw = exc.read().decode("utf-8", errors="replace")
            return exc.code, (json.loads(raw) if raw else {})
        finally:
            exc.close()


def _http_json_retry(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    payload: dict | None = None,
    timeout: float = 15.0,
    attempts: int = 4,
    stop_evt: threading.Event | None = None,
) -> tuple[int, dict]:
    last_exc: Exception | None = None
    for idx in range(max(1, attempts)):
        if stop_evt is not None and stop_evt.is_set():
            break
        try:
            return _http_json(
                url, method=method, headers=headers, payload=payload, timeout=timeout
            )
        except (
            urllib.error.URLError,
            TimeoutError,
            ConnectionResetError,
            ConnectionAbortedError,
            OSError,
        ) as exc:
            last_exc = exc
            if idx + 1 < attempts:
                time.sleep(0.03 * (idx + 1))
    if last_exc is not None:
        raise last_exc
    return 0, {}


def _make_textured_image(width: int = 320, height: int = 180) -> Image.Image:
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    envelope = np.exp(-(((xs - 0.5) ** 2) / 0.16 + ((ys - 0.45) ** 2) / 0.18))
    pattern = np.sin(xs * 24.0 + ys * 16.0) * 44.0 + np.cos(xs * 51.0 - ys * 35.0) * 34.0
    detail = np.tanh(16.0 * np.sin(xs * 105.0 + ys * 80.0)) * 68.0 * envelope
    rng = np.random.default_rng(2026)
    grain = rng.normal(0.0, 13.0, size=(height, width)).astype(np.float32) * (0.4 + envelope)
    r = 112.0 + pattern + detail + grain
    g = 98.0 + pattern * 0.8 + detail * 0.9 + grain
    b = 124.0 + pattern * 0.9 + detail * 0.95 + grain
    arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB")


def _encode_frames_mp4(out_mp4: Path, frames: list[Image.Image], fps: int = 24) -> Path:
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
        "20",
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
    _, err = proc.communicate(timeout=30)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {err.decode('utf-8', errors='replace')}")
    return out_mp4


class TestShotDirectorAndShotSpecAcceptance(unittest.TestCase):
    def test_shotspec_json_roundtrip_and_legacy_defaults(self) -> None:
        shot = ShotSpec(
            shot_id="scene_01_shot_02",
            scene_id="scene_01",
            shot_index=2,
            shot_type=ShotType.CHARACTER_ACTION.value,
            duration_sec=4.25,
            audio_slice_start=4.10,
            audio_slice_end=8.35,
            actor_motion_prompt="Hero draws twin blades rapidly.",
            environment_motion_prompt="Rain streaks diagonally across stone.",
            camera_prompt="Close-up 85mm kinetic tracking shot.",
            chain_from_prev_last_frame=True,
            dialogue_text="Ngươi không thể trốn thoát đâu!",
            speaker_name="Tần Phong",
            setting_key="rainy_sword_night",
            characters_present=["hero"],
        )
        raw_json = json.dumps(shot.to_dict(), ensure_ascii=False)
        restored = ShotSpec.from_dict(json.loads(raw_json))
        self.assertEqual(restored, shot)

        scene = SceneSpec(
            scene_id="scene_01",
            scene_index=1,
            narration_text="Ngươi không thể trốn thoát đâu!",
            shots=[shot],
        )
        restored_scene = SceneSpec.from_dict(json.loads(json.dumps(scene.to_dict(), ensure_ascii=False)))
        self.assertEqual(restored_scene.shots, [shot])
        self.assertEqual(SceneSpec.from_dict({}).shots, [])
        self.assertFalse(ProjectConfig.from_dict({}).require_generative_motion)

    def test_shot_director_short_exact_and_long_split_invariants(self) -> None:
        director = ShotDirector()
        preset = BUILTIN_PRESETS["xianxia_3d_cg"]
        bible = WorldBible(
            project_slug="v3_accept",
            title="Kiếm Vực",
            locations={"rainy_sword_night": "Đỉnh núi đêm mưa bão"},
            characters={
                "hero": CharacterProfile(
                    char_id="hero",
                    name="Tần Phong",
                    visual_dna_en={"attire": "dark ink-blue daoist robe"},
                )
            },
        )

        # < 3.0s stays a single 1.0x shot with exact duration & no chaining
        short_scene = SceneSpec(
            scene_id="sc_short",
            scene_index=1,
            setting_key="rainy_sword_night",
            speaker_name="Tần Phong",
            narration_text="Một kiếm phá không!",
            characters_present=["hero"],
        )
        short_shots = director.split_scene_into_shots(short_scene, 1.85, bible=bible, preset=preset)
        self.assertEqual(len(short_shots), 1)
        self.assertEqual(short_shots[0].shot_index, 1)
        self.assertEqual(short_shots[0].duration_sec, 1.85)
        self.assertEqual(short_shots[0].audio_slice_start, 0.0)
        self.assertEqual(short_shots[0].audio_slice_end, 1.85)
        self.assertFalse(short_shots[0].chain_from_prev_last_frame)

        # > 5.5s splits into 3.5s-5.5s 1.0x shots aligned to dialogue/audio duration
        dialogue = (
            "Sấm sét rạch ngang bầu trời đêm trên đỉnh Thanh Sơn. "
            "Tần Phong siết chặt chuôi kiếm, ánh mắt sắc lạnh nhìn thẳng phía trước! "
            "Luồng kiếm khí xanh biếc cuộn trào xé tan màn mưa dày đặc; "
            "mặt đất dưới chân hắn nứt toác theo từng bước tiến dứt khoát."
        )
        long_scene = SceneSpec(
            scene_id="sc_long",
            scene_index=2,
            setting_key="rainy_sword_night",
            speaker_name="Tần Phong",
            narration_text=dialogue,
            visual_prompt="Tần Phong tụ kiếm khí trong mưa",
            characters_present=["hero"],
            vfx_effects=["night_rain", "sword_aura"],
        )
        total_sec = 17.60
        shots = director.split_scene_into_shots(long_scene, total_sec, bible=bible, preset=preset)
        self.assertGreaterEqual(len(shots), 4)
        self.assertEqual(shots[0].shot_index, 1)
        self.assertFalse(shots[0].chain_from_prev_last_frame)
        self.assertEqual(shots[0].audio_slice_start, 0.0)
        self.assertEqual(shots[-1].audio_slice_end, total_sec)
        self.assertAlmostEqual(sum(s.duration_sec for s in shots), total_sec, places=3)

        words_joined: list[str] = []
        for idx, sh in enumerate(shots):
            self.assertGreaterEqual(sh.duration_sec, IDEAL_MIN_SHOT_SEC)
            self.assertLessEqual(sh.duration_sec, IDEAL_MAX_SHOT_SEC)
            self.assertTrue(sh.actor_motion_prompt.strip())
            self.assertTrue(sh.environment_motion_prompt.strip())
            self.assertTrue(sh.camera_prompt.strip())
            words_joined.extend(sh.dialogue_text.split())
            if idx > 0:
                self.assertEqual(sh.audio_slice_start, shots[idx - 1].audio_slice_end)
                self.assertNotEqual(sh.shot_type, shots[idx - 1].shot_type)
                self.assertNotEqual(sh.camera_prompt, shots[idx - 1].camera_prompt)
                self.assertNotEqual(sh.actor_motion_prompt, shots[idx - 1].actor_motion_prompt)

        self.assertEqual(words_joined, dialogue.split())
        prompt = director.build_shot_video_prompt(shots[0], long_scene, bible=bible, preset=preset)
        self.assertIn("dark ink-blue daoist robe", prompt)
        self.assertIn("Actor Motion:", prompt)
        self.assertIn("Environment Motion:", prompt)
        self.assertIn("Camera:", prompt)


class TestSecretsStoreAcceptance(unittest.TestCase):
    def test_multi_hf_tokens_sync_masking_and_bridge_token_persistence(self) -> None:
        raw_t1 = "hf_AlphaToken11111"
        raw_t2 = "hf_BetaToken22222"
        raw_t3 = "hf_GammaToken33333"
        raw_bridge = "ab12cd34ef56ab12cd34ef56ab12cd34"

        cfg = SecretsConfig(
            hf_tokens=[f"{raw_t1}, {raw_t2}\n{raw_t3}; {raw_t1}"],
            flow_bridge_token=raw_bridge,
        )
        self.assertEqual(cfg.hf_tokens, [raw_t1, raw_t2, raw_t3])
        self.assertEqual(cfg.hf_token, raw_t1)

        # Single legacy hf_token populates hf_tokens
        legacy_cfg = SecretsConfig(hf_token=raw_t2)
        self.assertEqual(legacy_cfg.hf_tokens, [raw_t2])
        self.assertEqual(legacy_cfg.hf_token, raw_t2)

        # Masking in masked_dict() and repr()
        masked = cfg.masked_dict()
        self.assertEqual(masked["hf_token"], "hf_A...****")
        self.assertEqual(masked["hf_tokens"], ["hf_A...****", "hf_B...****", "hf_G...****"])
        self.assertEqual(masked["flow_bridge_token"], "ab12...****")
        repr_text = repr(cfg)
        self.assertIn("hf_A...****", repr_text)
        for secret in (raw_t1, raw_t2, raw_t3, raw_bridge):
            self.assertNotIn(secret, repr_text)
            self.assertNotIn(secret, json.dumps(masked))

        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            save_secrets(cfg, data_root)
            loaded = load_secrets(data_root)
            self.assertEqual(loaded.hf_tokens, [raw_t1, raw_t2, raw_t3])
            self.assertEqual(loaded.hf_token, raw_t1)
            self.assertEqual(loaded.flow_bridge_token, raw_bridge)

            # ensure_flow_bridge_token creates once and persists across calls
            fresh_root = data_root / "fresh"
            tok1 = ensure_flow_bridge_token(fresh_root)
            tok2 = ensure_flow_bridge_token(fresh_root)
            self.assertEqual(len(tok1), 32)
            self.assertEqual(tok1, tok2)
            self.assertEqual(load_secrets(fresh_root).flow_bridge_token, tok1)
            self.assertTrue(secrets_store.secrets_file_path(fresh_root).is_file())


class TestFlowBrowserLauncherAndAddonAcceptance(unittest.TestCase):
    def test_slots_discovery_flags_and_mv3_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            s1 = flow_browser_launcher.create_slot(data_root=data_root)
            s2 = flow_browser_launcher.create_slot(label="Slot Two", data_root=data_root)
            self.assertEqual(s1["slot_id"], "slot_1")
            self.assertEqual(s2["slot_id"], "slot_2")
            self.assertTrue((data_root / "FlowBrowserProfiles" / "slot_1").is_dir())
            self.assertTrue((data_root / "FlowBrowserProfiles" / "slot_2").is_dir())

            reg_path = data_root / "FlowBrowserProfiles" / "slots_registry.json"
            self.assertTrue(reg_path.is_file())
            reg = json.loads(reg_path.read_text(encoding="utf-8"))
            self.assertEqual(set(reg["slots"].keys()), {"slot_1", "slot_2"})
            for sid in ("slot_1", "slot_2"):
                for field in (
                    "slot_id",
                    "label",
                    "browser_id",
                    "profile_dir",
                    "created_at",
                    "cooldown_until",
                    "jobs_ok",
                    "last_error",
                ):
                    self.assertIn(field, reg["slots"][sid])

            # Browser discovery: Edge first -> Brave -> Chrome
            edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
            brave_exe = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
            chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

            def fake_isfile(p: str | Path) -> bool:
                return os.path.normcase(str(p)) in {
                    os.path.normcase(edge_exe),
                    os.path.normcase(brave_exe),
                    os.path.normcase(chrome_exe),
                }

            with (
                mock.patch("making_movie.flow_browser_launcher.os.path.isfile", side_effect=fake_isfile),
                mock.patch("making_movie.flow_browser_launcher.shutil.which", return_value=None),
            ):
                browsers = flow_browser_launcher.discover_installed_browsers()
            self.assertEqual([b["id"] for b in browsers], ["msedge", "brave", "chrome"])
            self.assertTrue(browsers[0]["supports_load_ext"])
            self.assertFalse(browsers[2]["supports_load_ext"])

            # Anti-throttling flags & chrome.exe omitting --load-extension
            target_url = "https://labs.google/fx/tools/flow?mm_slot=slot_1&mm_port=5695"
            edge_args = flow_browser_launcher.build_anti_throttle_args(
                edge_exe, s1["profile_dir"], addon_dir=ADDON_DIR, target_url=target_url
            )
            for flag in (
                f"--user-data-dir={s1['profile_dir']}",
                "--disable-renderer-backgrounding",
                "--disable-backgrounding-occluded-windows",
                "--disable-background-timer-throttling",
                "--disable-ipc-flooding-protection",
                "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling,BackForwardCache,Prerender2",
                "--no-first-run",
                "--no-default-browser-check",
                f"--load-extension={ADDON_DIR}",
            ):
                self.assertIn(flag, edge_args)

            chrome_args = flow_browser_launcher.build_anti_throttle_args(
                chrome_exe, s1["profile_dir"], addon_dir=ADDON_DIR, target_url=target_url
            )
            self.assertFalse(any(arg.startswith("--load-extension") for arg in chrome_args))

            # Launch URL omits bridge token
            with (
                mock.patch(
                    "making_movie.flow_browser_launcher.discover_installed_browsers",
                    return_value=[browsers[0]],
                ),
                mock.patch(
                    "making_movie.flow_browser_launcher.subprocess.Popen",
                    return_value=mock.MagicMock(pid=4242),
                ),
                mock.patch(
                    "making_movie.flow_browser_launcher.disable_ecoqos_and_elevate",
                    return_value={"ok": True},
                ),
            ):
                res = flow_browser_launcher.launch_flow_slot(
                    "slot_1", bridge_port=5695, data_root=data_root, addon_dir=ADDON_DIR
                )
            self.assertTrue(res["ok"])
            self.assertEqual(res["url"], target_url)
            self.assertNotIn("token", res["url"].lower())

        # MakingMovieFlowAddon/manifest.json MV3 validity
        manifest = json.loads((ADDON_DIR / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("manifest_version"), 3)
        for perm in ("activeTab", "tabs", "scripting", "storage", "unlimitedStorage", "alarms", "power"):
            self.assertIn(perm, manifest.get("permissions", []))
        for host in (
            "https://labs.google/*",
            "https://flow.google/*",
            "http://127.0.0.1/*",
            "http://localhost/*",
        ):
            self.assertIn(host, manifest.get("host_permissions", []))
        cs = manifest.get("content_scripts", [])
        self.assertTrue(
            any(
                "raf_awake_main.js" in c.get("js", [])
                and c.get("world") == "MAIN"
                and c.get("run_at") == "document_start"
                for c in cs
            )
        )
        self.assertTrue(any("flow_content.js" in c.get("js", []) for c in cs))


class TestFlowStudioBridgeAcceptance(unittest.TestCase):
    def setUp(self) -> None:
        flow_studio_bridge.stop_flow_bridge()
        self._tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.data_root = Path(self._tmp.name)
        self.bridge: FlowStudioBridge | None = None

    def tearDown(self) -> None:
        if self.bridge is not None:
            self.bridge.stop()
            self.bridge = None
        flow_studio_bridge.stop_flow_bridge()
        self._tmp.cleanup()

    def test_fast_fail_health_round_robin_and_quota_failover(self) -> None:
        # Fast-fail < 0.2s when no bridge exists
        t0 = time.monotonic()
        self.assertIsNone(submit_flow_video_job("no bridge", data_root=self.data_root))
        self.assertLess(time.monotonic() - t0, 0.2)

        token = "accept_bridge_token_32hex_0001"
        self.bridge = FlowStudioBridge(port=0, bridge_token=token, data_root=self.data_root)
        self.assertTrue(self.bridge.start())
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: token}

        # Fast-fail < 0.2s when bridge running with zero active slots
        t1 = time.monotonic()
        self.assertIsNone(
            submit_flow_video_job("no active slot", bridge=self.bridge, data_root=self.data_root)
        )
        self.assertLess(time.monotonic() - t1, 0.2)

        # GET /api/flow/health
        h_code, health = _http_json(f"{base}/api/flow/health")
        self.assertEqual(h_code, 200)
        self.assertEqual(health["port"], self.bridge.port)
        self.assertEqual(health["active_slots"], [])
        self.assertNotIn(token, json.dumps(health))

        # Register slot_1 & slot_2 via heartbeat and verify round-robin dispatch
        for sid in ("slot_1", "slot_2"):
            code, resp = _http_json(
                f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": sid}
            )
            self.assertEqual(code, 200)
            self.assertIsNone(resp["job"])

        _, health2 = _http_json(f"{base}/api/flow/health")
        self.assertEqual(health2["active_slots"], ["slot_1", "slot_2"])

        stop_evt = threading.Event()
        handled_by: list[str] = []
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42MOCK_FLOW_CLIP"

        def worker(sid: str) -> None:
            while not stop_evt.is_set():
                try:
                    code, hb = _http_json(
                        f"{base}/api/flow/heartbeat",
                        method="POST",
                        headers=hdrs,
                        payload={"slot_id": sid},
                    )
                    if code == 200 and hb.get("job"):
                        job = hb["job"]
                        res_code, _ = _http_json_retry(
                            f"{base}/api/flow/result",
                            method="POST",
                            headers=hdrs,
                            payload={
                                "job_id": job["job_id"],
                                "slot_id": sid,
                                "ok": True,
                                "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
                            },
                            attempts=5,
                            stop_evt=stop_evt,
                        )
                        if res_code == 200:
                            handled_by.append(sid)
                except (
                    urllib.error.URLError,
                    TimeoutError,
                    ConnectionResetError,
                    ConnectionAbortedError,
                    OSError,
                ):
                    pass
                time.sleep(0.025)

        t_w1 = threading.Thread(target=worker, args=("slot_1",), daemon=True)
        t_w2 = threading.Thread(target=worker, args=("slot_2",), daemon=True)
        t_w1.start()
        t_w2.start()
        try:
            out_a = submit_flow_video_job(
                "rr job 1", timeout_sec=15.0, bridge=self.bridge, data_root=self.data_root
            )
            out_b = submit_flow_video_job(
                "rr job 2", timeout_sec=15.0, bridge=self.bridge, data_root=self.data_root
            )
        finally:
            stop_evt.set()
            t_w1.join(timeout=5.0)
            t_w2.join(timeout=5.0)

        self.assertIsNotNone(out_a)
        self.assertIsNotNone(out_b)
        self.assertEqual(set(handled_by), {"slot_1", "slot_2"})

        # Quota failover: slot_1 reports quota_exhausted -> cooldown ~ now + 3600 & slot_2 completes
        flow_browser_launcher.create_slot("slot_1", data_root=self.data_root)
        flow_browser_launcher.create_slot("slot_2", data_root=self.data_root)
        failover_out = self.data_root / "failover_clip.mp4"
        result_box: dict[str, Path | None] = {}

        def run_submit() -> None:
            result_box["path"] = submit_flow_video_job(
                "failover test",
                timeout_sec=15.0,
                out_path=failover_out,
                bridge=self.bridge,
                data_root=self.data_root,
            )

        sub_thread = threading.Thread(target=run_submit, daemon=True)
        sub_thread.start()
        try:
            # Poll slot_1 / slot_2 heartbeats with round-robin turn awareness and generous deadline
            poll_order = ("slot_1", "slot_2") if handled_by[-1] == "slot_2" else ("slot_2", "slot_1")
            picked_slot = ""
            picked_job = None
            pick_deadline = time.monotonic() + 5.0
            while time.monotonic() < pick_deadline and picked_job is None:
                for sid in poll_order:
                    try:
                        code, hb = _http_json(
                            f"{base}/api/flow/heartbeat",
                            method="POST",
                            headers=hdrs,
                            payload={"slot_id": sid},
                        )
                    except (
                        urllib.error.URLError,
                        TimeoutError,
                        ConnectionResetError,
                        ConnectionAbortedError,
                        OSError,
                    ):
                        continue
                    if code == 200 and hb.get("job"):
                        picked_slot = sid
                        picked_job = hb["job"]
                        break
                if picked_job is None:
                    time.sleep(0.02)
            self.assertIsNotNone(picked_job)
            assert picked_job is not None
            backup_slot = "slot_2" if picked_slot == "slot_1" else "slot_1"

            now_before = time.time()
            q_code, q_res = _http_json_retry(
                f"{base}/api/flow/result",
                method="POST",
                headers=hdrs,
                payload={
                    "job_id": picked_job["job_id"],
                    "slot_id": picked_slot,
                    "ok": False,
                    "quota_exhausted": True,
                    "error": "quota_exhausted",
                },
            )
            self.assertEqual(q_code, 200)
            self.assertTrue(q_res.get("requeued"))

            reg = flow_browser_launcher.load_slots_registry(self.data_root)
            cooldown_until = reg["slots"][picked_slot]["cooldown_until"]
            self.assertAlmostEqual(cooldown_until, now_before + SLOT_QUOTA_COOLDOWN_SEC, delta=15.0)
            self.assertNotIn(picked_slot, self.bridge.healthy_slots())
            self.assertIn(backup_slot, self.bridge.healthy_slots())

            requeued_job = None
            requeue_deadline = time.monotonic() + 5.0
            while time.monotonic() < requeue_deadline and requeued_job is None:
                try:
                    code2, hb2 = _http_json(
                        f"{base}/api/flow/heartbeat",
                        method="POST",
                        headers=hdrs,
                        payload={"slot_id": backup_slot},
                    )
                except (
                    urllib.error.URLError,
                    TimeoutError,
                    ConnectionResetError,
                    ConnectionAbortedError,
                    OSError,
                ):
                    time.sleep(0.02)
                    continue
                if code2 == 200 and hb2.get("job"):
                    requeued_job = hb2["job"]
                    break
                time.sleep(0.02)
            self.assertIsNotNone(requeued_job)
            assert requeued_job is not None
            self.assertEqual(requeued_job["job_id"], picked_job["job_id"])

            done_code, _ = _http_json_retry(
                f"{base}/api/flow/result",
                method="POST",
                headers=hdrs,
                payload={
                    "job_id": requeued_job["job_id"],
                    "slot_id": backup_slot,
                    "ok": True,
                    "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
                },
            )
            self.assertEqual(done_code, 200)
            sub_thread.join(timeout=5.0)
            self.assertFalse(sub_thread.is_alive())
            self.assertEqual(result_box.get("path"), failover_out)
            self.assertEqual(failover_out.read_bytes(), fake_mp4)
        finally:
            if sub_thread.is_alive():
                self.bridge.cancel_all()
                sub_thread.join(timeout=5.0)


class TestNonRigidMotionQAAcceptance(unittest.TestCase):
    def test_rejects_static_and_zoompan_and_accepts_non_rigid_clip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            base = _make_textured_image(320, 180)
            base_png = tdir / "base.png"
            base.save(base_png)

            # 0.8s (20 frames @ 24fps) static clip -> rejected
            static_mp4 = _encode_frames_mp4(tdir / "static.mp4", [base] * 20, fps=24)
            with self.assertRaises(StaticSlideshowDetectedError) as ctx:
                check_non_rigid_video_motion(static_mp4, context="accept_static")
            self.assertIsInstance(ctx.exception, VisualQualityError)

            # 0.8s uniform zoompan clip -> rejected
            zp_mp4 = tdir / "zoompan.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-nostdin",
                    "-loop",
                    "1",
                    "-i",
                    str(base_png),
                    "-vf",
                    "scale=480:270,zoompan=z='1+0.18*on/20':x='iw*0.06*on/20':y='ih*0.04*on/20':d=20:s=320x180:fps=24",
                    "-t",
                    "0.8",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    str(zp_mp4),
                ],
                capture_output=True,
                check=True,
            )
            with self.assertRaises(StaticSlideshowDetectedError):
                check_non_rigid_video_motion(zp_mp4, context="accept_zoompan")

            # 0.8s non-rigid wave deformation clip -> accepted
            arr0 = np.asarray(base, dtype=np.float32)
            yy, xx = np.meshgrid(
                np.arange(180, dtype=np.float32),
                np.arange(320, dtype=np.float32),
                indexing="ij",
            )
            nr_frames: list[Image.Image] = []
            for i in range(20):
                t = i / 20.0
                dx = 10.0 * np.sin(yy * 0.05 + t * 5.0) * np.cos(xx * 0.035 - t * 3.5)
                dy = 8.0 * np.cos(xx * 0.045 + t * 5.5)
                sx = np.clip(np.rint(xx + dx).astype(np.int32), 0, 319)
                sy = np.clip(np.rint(yy + dy).astype(np.int32), 0, 179)
                nr_frames.append(Image.fromarray(np.clip(arr0[sy, sx], 0, 255).astype(np.uint8)))
            nr_mp4 = _encode_frames_mp4(tdir / "nonrigid.mp4", nr_frames, fps=24)
            metrics = check_non_rigid_video_motion(nr_mp4, context="accept_nonrigid")
            self.assertEqual(metrics["grid"], "4x4")
            self.assertGreaterEqual(int(metrics["frames_sampled"]), 4)


class TestCliV3ContractsAcceptance(unittest.TestCase):
    def test_parser_10_subcommands_and_init_project_generative_default(self) -> None:
        parser = cli.build_parser()
        sub_action = next(
            act for act in parser._actions if isinstance(act, argparse._SubParsersAction)
        )
        expected = {
            "analyze-ref",
            "init-project",
            "plan-episode",
            "export-flow-pack",
            "render-episode",
            "stitch-marathon",
            "demo-pilot",
            "flow-slots",
            "launch-flow-slot",
            "render-sample-30s",
            "flow-accounts",
            "backup",
            "repair-shot",
        }
        self.assertEqual(set(sub_action.choices.keys()), expected)

        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            with contextlib.redirect_stdout(io.StringIO()):
                rc1 = cli.main(
                    [
                        "init-project",
                        "--slug",
                        "v3_default",
                        "--title",
                        "V3 Default Project",
                        "--genre",
                        "xianxia_3d_cg",
                        "--data-root",
                        str(data_root),
                    ]
                )
            self.assertEqual(rc1, 0)
            cfg_v3 = read_json(data_root / "v3_default" / "project.json")
            self.assertTrue(cfg_v3["require_generative_motion"])

            with contextlib.redirect_stdout(io.StringIO()):
                rc2 = cli.main(
                    [
                        "init-project",
                        "--slug",
                        "v2_legacy",
                        "--title",
                        "V2 Legacy Project",
                        "--genre",
                        "xianxia_3d_cg",
                        "--data-root",
                        str(data_root),
                        "--legacy-depth3d",
                    ]
                )
            self.assertEqual(rc2, 0)
            cfg_v2 = read_json(data_root / "v2_legacy" / "project.json")
            self.assertFalse(cfg_v2["require_generative_motion"])


class TestVideoMotionRouterAcceptance(unittest.TestCase):
    def test_resolve_shot_video_raises_actionable_error_without_depth3d_fallback(self) -> None:
        flow_studio_bridge.stop_flow_bridge()
        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            seed_png = data_root / "seed.png"
            _make_textured_image(160, 90).save(seed_png)

            cfg = ProjectConfig(
                project_slug="router_fail_accept",
                title="Router Fail",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode=QuotaMode.ZERO_QUOTA.value,
                require_generative_motion=True,
            )
            bible = WorldBible(project_slug="router_fail_accept", title="Router Fail")
            shot = ShotSpec(
                shot_id="sc01_sh01",
                scene_id="sc01",
                shot_index=1,
                shot_type=ShotType.CHARACTER_ACTION.value,
                duration_sec=4.0,
                actor_motion_prompt="Hero leaps across the ridge.",
                environment_motion_prompt="Mist swirls around cliffs.",
                camera_prompt="35mm tracking shot.",
                first_frame_path=str(seed_png),
            )
            client = ZeroKeyMediaClient(data_root=data_root, hf_tokens=[])
            with (
                mock.patch.object(
                    client,
                    "generate_shot_i2v",
                    return_value=(None, "hf_zerogpu_anon_cooldown"),
                ),
                mock.patch(
                    "making_movie.visual_vfx.render_depth_3d_motion_clip",
                    side_effect=AssertionError("depth3d fallback is forbidden in V3"),
                ),
            ):
                with self.assertRaises(GenerativeMotionUnavailableError) as ctx:
                    resolve_shot_video(
                        shot,
                        cfg,
                        bible,
                        data_root / "out_shots",
                        media_client=client,
                        secrets=SecretsConfig(),
                    )
            msg = str(ctx.exception)
            self.assertIn("Google Flow", msg)
            self.assertIn("HF_TOKENS", msg)
            self.assertIn("depth3d", msg.lower())


class TestZeroKeyTokenRotationAcceptance(unittest.TestCase):
    def test_hf_tokens_rotation_and_ignores_zerogpu_anon_cooldown(self) -> None:
        tok1 = "hf_AcceptRotateAlpha1111"
        tok2 = "hf_AcceptRotateBeta2222"
        with tempfile.TemporaryDirectory() as tmp:
            data_root = Path(tmp)
            shared = data_root / "_shared_state"
            shared.mkdir(parents=True, exist_ok=True)
            health_file = shared / "ai_clients_health.json"
            health_file.write_text(
                json.dumps(
                    {
                        "sources": {
                            "zerogpu_anon": {
                                "cooldown_until": time.time() + 3600.0,
                                "cooldown_sec": 3600.0,
                                "last_status": "zerogpu_anon_cooldown",
                                "last_error": "ZeroGPU quota exceeded",
                            }
                        },
                        "hosts": {},
                    }
                ),
                encoding="utf-8",
            )

            seed_png = data_root / "first.png"
            base = _make_textured_image(480, 270)
            base.save(seed_png)
            base_arr = np.asarray(base, dtype=np.int16)
            yy_g = np.linspace(0, 80, 270, dtype=np.int16)[:, None]
            xx_b = np.linspace(0, 90, 480, dtype=np.int16)[None, :]
            base_arr[..., 1] = np.clip(base_arr[..., 1] + yy_g - 40, 0, 255)
            base_arr[..., 2] = np.clip(base_arr[..., 2] + xx_b - 45, 0, 255)
            rich_u8 = base_arr.astype(np.uint8)
            moving_frames = [
                Image.fromarray(np.roll(rich_u8, shift=(i * 12, i * 18), axis=(0, 1)))
                for i in range(10)
            ]
            tiny_mp4 = _encode_frames_mp4(data_root / "tiny_sample.mp4", moving_frames, fps=24)
            mp4_bytes = tiny_mp4.read_bytes()

            client = ZeroKeyMediaClient(data_root=data_root, hf_tokens=[tok1, tok2])
            seen_auths: list[str] = []

            def fake_request(method: str, url: str, **kwargs):
                hdrs = kwargs.get("headers") or {}
                auth = str(hdrs.get("Authorization") or "")
                if "/upload" in url:
                    seen_auths.append(auth)
                    if tok1 in auth:
                        resp = mock.MagicMock(
                            status_code=429,
                            text="ZeroGPU quota exceeded for token 1",
                            content=b"",
                            headers={},
                        )
                        return resp
                    resp = mock.MagicMock(
                        status_code=200,
                        text="",
                        content=b"",
                        headers={},
                    )
                    resp.json.return_value = ["/tmp/gradio/first.png"]
                    return resp
                if "/info" in url:
                    resp = mock.MagicMock(status_code=404, text="not found", content=b"", headers={})
                    return resp
                if "/call/" in url and method.upper() == "POST":
                    resp = mock.MagicMock(status_code=200, text="", content=b"", headers={})
                    resp.json.return_value = {"data": [{"video": {"url": "https://mock.hf.space/out.mp4"}}]}
                    return resp
                if "out.mp4" in url:
                    resp = mock.MagicMock(status_code=200, text="", content=mp4_bytes, headers={})
                    resp.iter_content.return_value = [mp4_bytes]
                    return resp
                return mock.MagicMock(status_code=404, text="unexpected", content=b"", headers={})

            out_clip = data_root / "rotated_out.mp4"
            with mock.patch.object(client._session, "request", side_effect=fake_request):
                res_path, src = client.generate_shot_i2v(
                    "Hero strikes cleanly in rain",
                    out_clip,
                    first_frame_path=seed_png,
                    target_duration_sec=0.4,
                    width=480,
                    height=270,
                    fps=24,
                    enforce_qa=False,
                )

            self.assertEqual(res_path, out_clip)
            self.assertTrue(out_clip.is_file() and out_clip.stat().st_size > 0)
            self.assertTrue(src.startswith("hf:"))
            self.assertIn(f"Bearer {tok1}", seen_auths)
            self.assertIn(f"Bearer {tok2}", seen_auths)
            self.assertTrue(client._is_token_cooled_down(tok1))
            self.assertFalse(client._is_token_cooled_down(tok2))
            health_text = health_file.read_text(encoding="utf-8")
            self.assertNotIn(tok1, health_text)
            self.assertNotIn(tok2, health_text)


if __name__ == "__main__":
    unittest.main()
