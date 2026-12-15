"""Black-box acceptance tests for MakingMovie Studio V3 (R1, R2, R4 QA).

Tests observable public contracts from ORIGINAL_REQUEST.md and SPEC.md with zero
live external network calls and strict cleanup of temporary directories.
"""

from __future__ import annotations

import base64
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
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import flow_browser_launcher, flow_studio_bridge, visual_vfx
from making_movie.flow_studio_bridge import (
    SLOT_QUOTA_COOLDOWN_SEC,
    TOKEN_HEADER,
    FlowStudioBridge,
    submit_flow_video_job,
)
from making_movie.models import (
    CharacterProfile,
    EpisodePlan,
    SceneSpec,
    ShotType,
    WorldBible,
)
from making_movie.presets import BUILTIN_PRESETS
from making_movie.shot_director import (
    IDEAL_MAX_SHOT_SEC,
    IDEAL_MIN_SHOT_SEC,
    MAX_SHOT_SEC,
    MIN_SHOT_SEC,
    ShotDirector,
)
from making_movie.visual_qa_gate import (
    StaticSlideshowDetectedError,
    VisualQualityError,
    check_non_rigid_video_motion,
)


REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "MakingMovieFlowAddon"


_NO_PROXY_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def _loopback_json(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    payload: dict | None = None,
) -> tuple[int, dict[str, str], dict]:
    body_bytes = None
    req_headers = dict(headers or {})
    if payload is not None:
        body_bytes = json.dumps(payload).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=body_bytes, headers=req_headers, method=method)
    try:
        with _NO_PROXY_OPENER.open(req, timeout=8.0) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, hdrs, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        try:
            raw = exc.read().decode("utf-8", errors="replace")
            hdrs = {k.lower(): v for k, v in exc.headers.items()}
            return exc.code, hdrs, (json.loads(raw) if raw else {})
        finally:
            exc.close()


def _make_textured_frame(width: int = 320, height: int = 180) -> Image.Image:
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    subj = np.exp(-(((xs - 0.5) ** 2) / 0.16 + ((ys - 0.45) ** 2) / 0.18))
    wave = np.sin(xs * 22.0 + ys * 15.0) * 45.0 + np.cos(xs * 53.0 - ys * 37.0) * 35.0
    folds = np.tanh(18.0 * np.sin(xs * 110.0 + ys * 85.0)) * 70.0 * subj
    rng = np.random.default_rng(1337)
    grain = rng.normal(0.0, 14.0, size=(height, width)).astype(np.float32) * (0.4 + subj)
    r = 110.0 + wave + folds + grain
    g = 96.0 + wave * 0.8 + folds * 0.9 + grain
    b = 122.0 + wave * 0.9 + folds * 0.95 + grain
    arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB")


def _encode_rgb_frames_mp4(out_mp4: Path, frames: list[Image.Image], fps: int = 24) -> Path:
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
        "18",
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
        for fr in frames:
            proc.stdin.write(fr.convert("RGB").tobytes())
    finally:
        proc.stdin.close()
    _, err = proc.communicate(timeout=45)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {err.decode('utf-8', errors='replace')}")
    return out_mp4


class TestR1FlowBrowserAndBridgeBlackBox(unittest.TestCase):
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

    def test_slot_registry_discovery_and_anti_throttle_flags(self) -> None:
        # Slot auto-creation & registry schema under <data_root>/FlowBrowserProfiles/
        s1 = flow_browser_launcher.create_slot(data_root=self.data_root)
        s2 = flow_browser_launcher.create_slot(label="Account Two", data_root=self.data_root)
        s3 = flow_browser_launcher.create_slot(data_root=self.data_root)
        self.assertEqual([s1["slot_id"], s2["slot_id"], s3["slot_id"]], ["slot_1", "slot_2", "slot_3"])
        self.assertEqual(s2["label"], "Account Two")
        for slot in (s1, s2, s3):
            self.assertTrue(Path(slot["profile_dir"]).is_dir())
            for key in (
                "slot_id",
                "label",
                "browser_id",
                "profile_dir",
                "created_at",
                "cooldown_until",
                "jobs_ok",
                "last_error",
            ):
                self.assertIn(key, slot)

        reg_file = flow_browser_launcher.registry_path(self.data_root)
        self.assertTrue(reg_file.is_file())
        self.assertFalse(reg_file.read_bytes().startswith(b"\xef\xbb\xbf"))
        listed = flow_browser_launcher.list_slots(data_root=self.data_root)
        self.assertEqual([s["slot_id"] for s in listed], ["slot_1", "slot_2", "slot_3"])

        # Browser discovery priority: Edge -> Brave -> Chrome -> Custom
        edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        brave_exe = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
        chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        custom_exe = r"D:\Browsers\thorium.exe"

        def fake_isfile(p: str | Path) -> bool:
            return os.path.normcase(str(p)) in {
                os.path.normcase(edge_exe),
                os.path.normcase(brave_exe),
                os.path.normcase(chrome_exe),
                os.path.normcase(custom_exe),
            }

        with (
            mock.patch("making_movie.flow_browser_launcher.os.path.isfile", side_effect=fake_isfile),
            mock.patch("making_movie.flow_browser_launcher.shutil.which", return_value=None),
        ):
            browsers = flow_browser_launcher.discover_installed_browsers(custom_exe=custom_exe)

        self.assertEqual([b["id"] for b in browsers], ["msedge", "brave", "chrome", "custom"])
        self.assertTrue(browsers[0]["supports_load_ext"])
        self.assertTrue(browsers[1]["supports_load_ext"])
        self.assertFalse(browsers[2]["supports_load_ext"])
        self.assertTrue(browsers[3]["supports_load_ext"])

        # Anti-throttling flags + --load-extension rules
        url = "https://labs.google/fx/tools/flow?mm_slot=slot_1&mm_port=5695"
        edge_args = flow_browser_launcher.build_anti_throttle_args(
            edge_exe, s1["profile_dir"], addon_dir=ADDON_DIR, target_url=url
        )
        required_flags = (
            f"--user-data-dir={s1['profile_dir']}",
            "--disable-renderer-backgrounding",
            "--disable-backgrounding-occluded-windows",
            "--disable-background-timer-throttling",
            "--disable-ipc-flooding-protection",
            "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling,BackForwardCache,Prerender2",
            "--no-first-run",
            "--no-default-browser-check",
            f"--load-extension={ADDON_DIR}",
        )
        for flag in required_flags:
            self.assertIn(flag, edge_args)
        self.assertEqual(edge_args[-1], url)

        chrome_args = flow_browser_launcher.build_anti_throttle_args(
            chrome_exe, s1["profile_dir"], addon_dir=ADDON_DIR, target_url=url
        )
        self.assertFalse(any(a.startswith("--load-extension=") for a in chrome_args))

        # Launch mocks Popen; verify URL contains mm_slot & mm_port and never a raw token
        fake_proc = mock.MagicMock(pid=98765)
        with (
            mock.patch(
                "making_movie.flow_browser_launcher.discover_installed_browsers",
                return_value=[browsers[0]],
            ),
            mock.patch("making_movie.flow_browser_launcher.subprocess.Popen", return_value=fake_proc),
            mock.patch("making_movie.flow_browser_launcher.disable_ecoqos_and_elevate", return_value={"ok": True}),
        ):
            launched = flow_browser_launcher.launch_flow_slot(
                slot_id="slot_1",
                bridge_port=5695,
                data_root=self.data_root,
                addon_dir=ADDON_DIR,
            )
        self.assertTrue(launched["ok"])
        self.assertEqual(launched["url"], url)
        self.assertNotIn("token", launched["url"].lower())

    def test_bridge_immediate_none_round_robin_ingredient_and_failover(self) -> None:
        # 1. Immediate < 0.2s None when no bridge running
        t0 = time.monotonic()
        self.assertIsNone(
            submit_flow_video_job("no bridge test", timeout_sec=15.0, data_root=self.data_root)
        )
        self.assertLess(time.monotonic() - t0, 0.2)

        # Start real loopback 127.0.0.1 bridge on ephemeral port
        token = "bb_bridge_secret_token_2026"
        self.bridge = FlowStudioBridge(port=0, bridge_token=token, data_root=self.data_root)
        self.assertTrue(self.bridge.start())
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: token}

        # 2. Immediate < 0.2s None when bridge running but zero healthy slots
        t1 = time.monotonic()
        self.assertIsNone(
            submit_flow_video_job(
                "no healthy slots", timeout_sec=15.0, bridge=self.bridge, data_root=self.data_root
            )
        )
        self.assertLess(time.monotonic() - t1, 0.2)

        # Auth check + health endpoint non-leakage
        unauth_code, _, _ = _loopback_json(
            f"{base}/api/flow/heartbeat", method="POST", payload={"slot_id": "slot_1"}
        )
        self.assertEqual(unauth_code, 401)
        h_code, _, health = _loopback_json(f"{base}/api/flow/health")
        self.assertEqual(h_code, 200)
        self.assertNotIn(token, json.dumps(health))

        # 3. Multi-slot round-robin + ingredient_b64 transfer
        for sid in ("slot_1", "slot_2"):
            c, _, r = _loopback_json(
                f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": sid}
            )
            self.assertEqual(c, 200)
            self.assertIsNone(r["job"])

        ing_path = self.data_root / "seed_ref.png"
        ing_raw = b"\x89PNG\r\n\x1a\nINGREDIENT_BYTES"
        ing_path.write_bytes(ing_raw)
        fake_mp4_a = b"\x00\x00\x00\x18ftypmp42CLIP_A"
        fake_mp4_b = b"\x00\x00\x00\x18ftypmp42CLIP_B"

        dispatched_slots: list[str] = []
        seen_ing_b64: list[str] = []
        stop_evt = threading.Event()

        def rr_worker(slot_id: str, payload_bytes: bytes) -> None:
            while not stop_evt.is_set():
                try:
                    code, _, hb = _loopback_json(
                        f"{base}/api/flow/heartbeat",
                        method="POST",
                        headers=hdrs,
                        payload={"slot_id": slot_id},
                    )
                    if code == 200 and hb.get("job"):
                        job = hb["job"]
                        dispatched_slots.append(slot_id)
                        seen_ing_b64.append(str(job.get("ingredient_b64") or ""))
                        _loopback_json(
                            f"{base}/api/flow/result",
                            method="POST",
                            headers=hdrs,
                            payload={
                                "job_id": job["job_id"],
                                "slot_id": slot_id,
                                "ok": True,
                                "video_b64": base64.b64encode(payload_bytes).decode("ascii"),
                            },
                        )
                except (urllib.error.URLError, TimeoutError, OSError):
                    pass
                time.sleep(0.025)

        t_w1 = threading.Thread(target=rr_worker, args=("slot_1", fake_mp4_a), daemon=True)
        t_w2 = threading.Thread(target=rr_worker, args=("slot_2", fake_mp4_b), daemon=True)
        t_w1.start()
        t_w2.start()
        try:
            out1 = submit_flow_video_job(
                "shot one",
                ingredient_image_path=ing_path,
                timeout_sec=10.0,
                bridge=self.bridge,
                data_root=self.data_root,
            )
            out2 = submit_flow_video_job(
                "shot two",
                ingredient_image_path=ing_path,
                timeout_sec=10.0,
                bridge=self.bridge,
                data_root=self.data_root,
            )
        finally:
            stop_evt.set()
            t_w1.join(timeout=2.0)
            t_w2.join(timeout=2.0)

        self.assertIsNotNone(out1)
        self.assertIsNotNone(out2)
        self.assertEqual(set(dispatched_slots), {"slot_1", "slot_2"})
        expected_ing_b64 = base64.b64encode(ing_raw).decode("ascii")
        self.assertEqual(seen_ing_b64, [expected_ing_b64, expected_ing_b64])

        # 4. quota_exhausted slot_1 -> slot_2 failover + 3600s cooldown persistence
        flow_browser_launcher.create_slot("slot_1", data_root=self.data_root)
        flow_browser_launcher.create_slot("slot_2", data_root=self.data_root)
        out_failover = self.data_root / "failover.mp4"
        holder: dict[str, Path | None] = {}

        def submit_failover() -> None:
            holder["out"] = submit_flow_video_job(
                "failover shot",
                timeout_sec=10.0,
                out_path=out_failover,
                bridge=self.bridge,
                data_root=self.data_root,
            )

        sub_t = threading.Thread(target=submit_failover, daemon=True)
        sub_t.start()

        # First force slot_1 to claim (slot_1 and slot_2 both seen; ensure slot_1 picks or handle whichever picks)
        claimed_slot = ""
        claimed_job = None
        for _ in range(50):
            for probe_sid in ("slot_1", "slot_2"):
                _, _, hb = _loopback_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": probe_sid},
                )
                if hb.get("job"):
                    claimed_slot = probe_sid
                    claimed_job = hb["job"]
                    break
            if claimed_job is not None:
                break
            time.sleep(0.02)
        self.assertIsNotNone(claimed_job)
        assert claimed_job is not None
        backup_slot = "slot_2" if claimed_slot == "slot_1" else "slot_1"

        c_q, _, r_q = _loopback_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": claimed_job["job_id"],
                "slot_id": claimed_slot,
                "ok": False,
                "quota_exhausted": True,
                "error": "quota_exhausted",
            },
        )
        self.assertEqual(c_q, 200)
        self.assertTrue(r_q.get("requeued"))

        reg = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertGreater(
            reg["slots"][claimed_slot]["cooldown_until"],
            time.time() + SLOT_QUOTA_COOLDOWN_SEC - 60,
        )
        self.assertNotIn(claimed_slot, self.bridge.healthy_slots())
        self.assertIn(backup_slot, self.bridge.healthy_slots())

        requeued_job = None
        for _ in range(40):
            _, _, hb2 = _loopback_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": backup_slot},
            )
            if hb2.get("job"):
                requeued_job = hb2["job"]
                break
            time.sleep(0.02)
        self.assertIsNotNone(requeued_job)
        assert requeued_job is not None
        self.assertEqual(requeued_job["job_id"], claimed_job["job_id"])

        _loopback_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": requeued_job["job_id"],
                "slot_id": backup_slot,
                "ok": True,
                "video_b64": base64.b64encode(fake_mp4_b).decode("ascii"),
            },
        )
        sub_t.join(timeout=5.0)
        self.assertEqual(holder.get("out"), out_failover)
        self.assertEqual(out_failover.read_bytes(), fake_mp4_b)

    def test_making_movie_flow_addon_manifest_and_js_syntax(self) -> None:
        manifest_path = ADDON_DIR / "manifest.json"
        self.assertTrue(manifest_path.is_file())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("manifest_version"), 3)
        for perm in ("activeTab", "tabs", "scripting", "storage", "unlimitedStorage", "alarms", "power"):
            self.assertIn(perm, manifest.get("permissions", []))
        host_perms = manifest.get("host_permissions", [])
        for host_pat in (
            "https://labs.google/*",
            "https://flow.google/*",
            "http://127.0.0.1/*",
            "http://localhost/*",
        ):
            self.assertIn(host_pat, host_perms)
        self.assertEqual(manifest.get("background", {}).get("service_worker"), "background.js")
        self.assertEqual(manifest.get("action", {}).get("default_popup"), "popup.html")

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

        expected_js = ("raf_awake_main.js", "background.js", "flow_content.js", "popup.js")
        for fname in expected_js:
            fpath = ADDON_DIR / fname
            self.assertTrue(fpath.is_file(), msg=f"Missing addon JS: {fname}")
        self.assertTrue((ADDON_DIR / "popup.html").is_file())

        flow_js = (ADDON_DIR / "flow_content.js").read_text(encoding="utf-8")
        self.assertIn("HTMLTextAreaElement.prototype", flow_js)
        self.assertIn("DataTransfer", flow_js)
        self.assertIn("quota_exhausted", flow_js)
        self.assertIn("8192", flow_js)

        bg_js = (ADDON_DIR / "background.js").read_text(encoding="utf-8")
        self.assertIn("X-MakingMovie-Bridge", bg_js)
        self.assertIn("/api/flow/", bg_js)

        node_bin = shutil.which("node")
        if node_bin:
            for js_file in sorted(ADDON_DIR.glob("*.js")):
                proc = subprocess.run(
                    [node_bin, "--check", str(js_file)],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    check=False,
                )
                self.assertEqual(
                    proc.returncode,
                    0,
                    msg=f"node --check failed for {js_file.name}: {proc.stderr}",
                )


class TestR2ShotDirectorBlackBox(unittest.TestCase):
    def _build_bible_and_scene(self, text: str) -> tuple[WorldBible, SceneSpec]:
        bible = WorldBible(
            project_slug="bb_v3",
            title="Kiếm Đạo",
            locations={"rainy_sword_night": "Đỉnh núi mưa bão sấm chớp dữ dội"},
            characters={
                "hero": CharacterProfile(
                    char_id="hero",
                    name="Tần Phong",
                    visual_dna_en={"attire": "dark ink-blue daoist robe"},
                )
            },
        )
        scene = SceneSpec(
            scene_id="scene_01",
            scene_index=1,
            setting_key="rainy_sword_night",
            speaker_name="Tần Phong",
            narration_text=text,
            visual_prompt="Tần Phong vung kiếm giữa cơn mưa đêm",
            characters_present=["hero"],
            vfx_effects=["night_rain", "lightning"],
        )
        return bible, scene

    def test_short_and_long_scene_splitting_audio_alignment_and_alternation(self) -> None:
        director = ShotDirector()
        preset = BUILTIN_PRESETS["xianxia_3d_cg"]

        # <= 5.5s (including < 3.0s) remains 1 shot at exact 1.0x audio duration
        bible, short_sc = self._build_bible_and_scene("Một kiếm chém tan mây mù!")
        short_shots = director.split_scene_into_shots(short_sc, 2.45, bible=bible, preset=preset)
        self.assertEqual(len(short_shots), 1)
        self.assertEqual(short_shots[0].duration_sec, 2.45)
        self.assertEqual(short_shots[0].audio_slice_start, 0.0)
        self.assertEqual(short_shots[0].audio_slice_end, 2.45)
        self.assertFalse(short_shots[0].chain_from_prev_last_frame)

        # > 5.5s (>= 7.0s) splits into 3.5s-5.5s 1.0x shots with alternating types/cameras & no mid-word splits
        long_text = (
            "Gió bão gầm thét trên đỉnh Thanh Sơn khiến từng tán cây rung chuyển dữ dội. "
            "Tần Phong siết chặt thanh trường kiếm, ánh mắt lạnh lẽo xuyên qua màn mưa đêm! "
            "Một luồng kiếm khí rực sáng bùng nổ, xé toạc bầu trời đen kịt trước mặt hắn; "
            "cả ngọn núi như rung chuyển theo từng nhịp bước tiến lên nghênh chiến."
        )
        bible, long_sc = self._build_bible_and_scene(long_text)
        total_sec = 17.85
        shots = director.split_scene_into_shots(long_sc, total_sec, bible=bible, preset=preset)

        self.assertGreaterEqual(len(shots), 4)
        self.assertFalse(shots[0].chain_from_prev_last_frame)
        self.assertEqual(shots[0].audio_slice_start, 0.0)
        self.assertEqual(shots[-1].audio_slice_end, total_sec)
        self.assertAlmostEqual(sum(s.duration_sec for s in shots), total_sec, places=3)

        reconstructed_words: list[str] = []
        for idx, shot in enumerate(shots):
            self.assertGreaterEqual(shot.duration_sec, IDEAL_MIN_SHOT_SEC)
            self.assertLessEqual(shot.duration_sec, IDEAL_MAX_SHOT_SEC)
            self.assertTrue(shot.actor_motion_prompt.strip())
            self.assertTrue(shot.environment_motion_prompt.strip())
            self.assertTrue(shot.camera_prompt.strip())
            reconstructed_words.extend(shot.dialogue_text.split())
            if idx > 0:
                self.assertEqual(shot.audio_slice_start, shots[idx - 1].audio_slice_end)
                self.assertNotEqual(shot.shot_type, shots[idx - 1].shot_type)
                self.assertNotEqual(shot.camera_prompt, shots[idx - 1].camera_prompt)

        self.assertEqual(reconstructed_words, long_text.split())
        self.assertTrue(any(s.shot_type == ShotType.FIRST_LAST_CHAIN.value and s.chain_from_prev_last_frame for s in shots))

        # 5.5 < dur < 7.0 uses [3.0, 5.5] range
        mid_shots = director.split_scene_into_shots(long_sc, 6.20, bible=bible)
        self.assertEqual(len(mid_shots), 2)
        for s in mid_shots:
            self.assertGreaterEqual(s.duration_sec, MIN_SHOT_SEC)
            self.assertLessEqual(s.duration_sec, MAX_SHOT_SEC)

        # EpisodePlan population
        ep = EpisodePlan(episode_num=1, scenes=[short_sc, long_sc])
        long_sc.scene_id = "scene_02"
        long_sc.scene_index = 2
        all_ep_shots = director.direct_episode(ep, {"scene_01": 2.45, "scene_02": 17.85}, bible=bible)
        self.assertEqual(len(all_ep_shots), len(short_sc.shots) + len(long_sc.shots))


class TestR4NonRigidMotionQABlackBox(unittest.TestCase):
    def test_rejects_static_zoompan_depth3d_and_passes_nonrigid_motion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            base = _make_textured_frame(320, 180)
            base_png = tdir / "base.png"
            base.save(base_png)

            # 1. Static clip -> StaticSlideshowDetectedError (subclass of VisualQualityError)
            static_mp4 = _encode_rgb_frames_mp4(tdir / "static.mp4", [base] * 18, fps=24)
            with self.assertRaises(StaticSlideshowDetectedError) as ctx:
                check_non_rigid_video_motion(static_mp4, context="bb_static")
            self.assertIsInstance(ctx.exception, VisualQualityError)

            # 2. Uniform zoompan clip -> StaticSlideshowDetectedError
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
                    "scale=480:270,zoompan=z='1+0.20*on/18':x='iw*0.08*on/18':y='ih*0.05*on/18':d=18:s=320x180:fps=24",
                    "-t",
                    "0.75",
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
                check_non_rigid_video_motion(zp_mp4, context="bb_zoompan")

            # 3. depth3d clip (even with VFX overlays) -> StaticSlideshowDetectedError
            depth_mp4 = tdir / "depth3d.mp4"
            sc = SceneSpec(scene_id="bb_depth", vfx_effects=["embers", "sword_aura", "lightning"])
            visual_vfx.render_depth_3d_motion_clip(
                base_png,
                None,
                sc,
                depth_mp4,
                duration_sec=0.75,
                width=320,
                height=180,
                fps=24,
                prefer_nvenc=False,
                enforce_qa=False,
            )
            with self.assertRaises(StaticSlideshowDetectedError):
                check_non_rigid_video_motion(depth_mp4, context="bb_depth3d")

            # 4. Real non-rigid wave deformation -> PASS
            arr0 = np.asarray(base, dtype=np.float32)
            yy, xx = np.meshgrid(
                np.arange(180, dtype=np.float32),
                np.arange(320, dtype=np.float32),
                indexing="ij",
            )
            nr_frames: list[Image.Image] = []
            for i in range(18):
                t = i / 18.0
                dx = 10.0 * np.sin(yy * 0.05 + t * 5.0) * np.cos(xx * 0.035 - t * 3.5)
                dy = 8.0 * np.cos(xx * 0.045 + t * 5.5)
                sx = np.clip(np.rint(xx + dx).astype(np.int32), 0, 319)
                sy = np.clip(np.rint(yy + dy).astype(np.int32), 0, 179)
                fr = np.clip(arr0[sy, sx], 0, 255).astype(np.uint8)
                nr_frames.append(Image.fromarray(fr))
            nr_mp4 = _encode_rgb_frames_mp4(tdir / "nonrigid.mp4", nr_frames, fps=24)
            metrics = check_non_rigid_video_motion(nr_mp4, context="bb_nonrigid")
            self.assertEqual(metrics["grid"], "4x4")
            self.assertGreaterEqual(int(metrics["frames_sampled"]), 4)


if __name__ == "__main__":
    unittest.main()
