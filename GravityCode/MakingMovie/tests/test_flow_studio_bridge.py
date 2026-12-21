"""Tests for Milestone M2: FlowBrowserLauncher, FlowStudioBridge (127.0.0.1), and MakingMovieFlowAddon."""

from __future__ import annotations

import base64
import http.client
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
from pathlib import Path
from unittest import mock

from making_movie import flow_browser_launcher, flow_studio_bridge
from making_movie.flow_studio_bridge import (
    SLOT_QUOTA_COOLDOWN_SEC,
    TOKEN_HEADER,
    FlowStudioBridge,
    submit_flow_video_job,
)


def _http_json(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    payload: dict | None = None,
) -> tuple[int, dict[str, str], dict]:
    data = None
    req_headers = dict(headers or {})
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, resp_headers, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        try:
            raw = exc.read().decode("utf-8", errors="replace")
            resp_headers = {k.lower(): v for k, v in exc.headers.items()}
            parsed = json.loads(raw) if raw else {}
            return exc.code, resp_headers, parsed
        finally:
            exc.close()


class TestFlowStudioBridge(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.data_root = Path(self._tmp.name)
        self.bridge: FlowStudioBridge | None = None

    def tearDown(self) -> None:
        if self.bridge is not None:
            self.bridge.stop()
            self.bridge = None
        flow_studio_bridge.stop_flow_bridge()
        self._tmp.cleanup()

    def _start_bridge(
        self,
        *,
        token: str = "test_bridge_tok_1234",
        heartbeat_ttl_sec: float = 90.0,
    ) -> FlowStudioBridge:
        self.bridge = FlowStudioBridge(
            port=0,
            bridge_token=token,
            data_root=self.data_root,
            heartbeat_ttl_sec=heartbeat_ttl_sec,
        )
        self.bridge.start()
        return self.bridge

    def test_import_isolation_and_secret_redaction(self) -> None:
        repo_root = str(Path(__file__).resolve().parent.parent)
        probe_code = (
            "import sys; "
            "import making_movie; "
            "assert 'making_movie.flow_browser_launcher' not in sys.modules; "
            "assert 'making_movie.flow_studio_bridge' not in sys.modules; "
            "assert 'making_movie.render_pipeline' not in sys.modules; "
            "from making_movie import flow_browser_launcher, flow_studio_bridge; "
            "forbidden = ('cv2', 'scipy', 'pytest', 'gradio_client', 'making_movie.render_pipeline'); "
            "leaked = [m for m in forbidden if m in sys.modules]; "
            "assert not leaked, f'leaked: {leaked}'; "
            "print('ISOLATION_OK')"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe_code],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)
        self.assertIn("ISOLATION_OK", proc.stdout)

        br = self._start_bridge(token="super_secret_bridge_token_999")
        self.assertNotIn("super_secret_bridge_token_999", repr(br))
        status, _, health = _http_json(f"http://127.0.0.1:{br.port}/api/flow/health")
        self.assertEqual(status, 200)
        self.assertNotIn("super_secret_bridge_token_999", json.dumps(health))

    def test_fast_fail_under_200ms_when_no_bridge_or_no_healthy_slots(self) -> None:
        t0 = time.monotonic()
        res_none = submit_flow_video_job(
            "xianxia sword flight",
            timeout_sec=30.0,
            data_root=self.data_root,
        )
        elapsed_no_bridge = time.monotonic() - t0
        self.assertIsNone(res_none)
        self.assertLess(elapsed_no_bridge, 0.2)

        br = self._start_bridge()
        t1 = time.monotonic()
        res_zero = submit_flow_video_job(
            "xianxia sword flight",
            timeout_sec=30.0,
            bridge=br,
            data_root=self.data_root,
        )
        elapsed_zero_slots = time.monotonic() - t1
        self.assertIsNone(res_zero)
        self.assertLess(elapsed_zero_slots, 0.2)

    def test_auth_rejection_and_cors_pna_headers(self) -> None:
        br = self._start_bridge(token="tok_abc")
        base = f"http://127.0.0.1:{br.port}"

        code, _, body = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            payload={"slot_id": "slot_1"},
        )
        self.assertEqual(code, 401)
        self.assertEqual(body.get("error"), "bad_token")

        code_bad, _, _ = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers={TOKEN_HEADER: "wrong_token"},
            payload={"job_id": "j1"},
        )
        self.assertEqual(code_bad, 401)

        code_next, _, _ = _http_json(f"{base}/api/flow/next?slot_id=slot_1", method="GET")
        self.assertEqual(code_next, 401)

        for origin in (
            "chrome-extension://abcdefghijklmnop",
            "https://labs.google",
            "https://flow.google",
            "https://grok.com",
        ):
            opt_code, opt_hdrs, _ = _http_json(
                f"{base}/api/flow/heartbeat",
                method="OPTIONS",
                headers={"Origin": origin},
            )
            self.assertEqual(opt_code, 204)
            self.assertEqual(opt_hdrs.get("access-control-allow-origin"), origin)
            self.assertEqual(opt_hdrs.get("access-control-allow-private-network"), "true")
            self.assertIn("Origin", opt_hdrs.get("vary", ""))
            self.assertIn(TOKEN_HEADER, opt_hdrs.get("access-control-allow-headers", ""))

        untrusted_code, untrusted_hdrs, _ = _http_json(
            f"{base}/api/flow/heartbeat",
            method="OPTIONS",
            headers={"Origin": "https://evil.example"},
        )
        self.assertEqual(untrusted_code, 204)
        self.assertNotIn("access-control-allow-origin", untrusted_hdrs)

    def test_round_robin_dispatch_and_ingredient_b64_and_default_tmp_out(self) -> None:
        br = self._start_bridge(token="tok_rr")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_rr"}

        for sid in ("slot_1", "slot_2"):
            c, _, r = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": sid},
            )
            self.assertEqual(c, 200)
            self.assertIsNone(r["job"])

        ing_path = self.data_root / "hero_seed.png"
        ing_bytes = b"\x89PNG\r\n\x1a\nFAKEPNG1234"
        ing_path.write_bytes(ing_bytes)

        seen_slots: list[str] = []
        received_ingredients: list[dict] = []
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42FAKE_VIDEO_PAYLOAD"
        stop_flag = threading.Event()

        def worker(slot_id: str) -> None:
            while not stop_flag.is_set():
                code, _, hb = _http_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": slot_id},
                )
                if code == 200 and hb.get("job"):
                    job = hb["job"]
                    seen_slots.append(slot_id)
                    received_ingredients.append(
                        {
                            "b64": job.get("ingredient_b64"),
                            "mime": job.get("ingredient_mime"),
                            "name": job.get("ingredient_name"),
                        }
                    )
                    _http_json(
                        f"{base}/api/flow/result",
                        method="POST",
                        headers=hdrs,
                        payload={
                            "job_id": job["job_id"],
                            "slot_id": slot_id,
                            "ok": True,
                            "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
                        },
                    )
                time.sleep(0.03)

        threads = [
            threading.Thread(target=worker, args=("slot_1",), daemon=True),
            threading.Thread(target=worker, args=("slot_2",), daemon=True),
        ]
        for t in threads:
            t.start()

        try:
            out1 = submit_flow_video_job(
                "hero speaks calmly",
                ingredient_image_path=ing_path,
                timeout_sec=10.0,
                bridge=br,
                data_root=self.data_root,
            )
            out2 = submit_flow_video_job(
                "wind blows bamboo forest",
                ingredient_image_path=ing_path,
                timeout_sec=10.0,
                bridge=br,
                data_root=self.data_root,
            )
        finally:
            stop_flag.set()
            for t in threads:
                t.join(timeout=2.0)

        self.assertIsNotNone(out1)
        self.assertIsNotNone(out2)
        assert out1 is not None and out2 is not None
        self.assertTrue(out1.is_file())
        self.assertEqual(out1.read_bytes(), fake_mp4)
        self.assertEqual(out1.parent, self.data_root / "tmp")
        self.assertEqual(set(seen_slots), {"slot_1", "slot_2"})
        expected_b64 = base64.b64encode(ing_bytes).decode("ascii")
        self.assertTrue(all(item["b64"] == expected_b64 for item in received_ingredients))
        self.assertTrue(all(item["mime"] == "image/png" for item in received_ingredients))
        self.assertTrue(all(item["name"] == "hero_seed.png" for item in received_ingredients))

    def test_quota_exhausted_failover_and_cooldown_persistence(self) -> None:
        flow_browser_launcher.create_slot("slot_1", data_root=self.data_root)
        flow_browser_launcher.create_slot("slot_2", data_root=self.data_root)

        br = self._start_bridge(token="tok_failover")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_failover"}

        for sid in ("slot_1", "slot_2"):
            _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": sid})

        out_mp4 = self.data_root / "out_failover.mp4"
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42SLOT2_SUCCESS"
        result_holder: dict[str, Path | None] = {}

        def submitter() -> None:
            result_holder["path"] = submit_flow_video_job(
                "sword clash sparks",
                timeout_sec=10.0,
                out_path=out_mp4,
                bridge=br,
                data_root=self.data_root,
            )

        t = threading.Thread(target=submitter, daemon=True)
        t.start()

        assigned_job = None
        for _ in range(40):
            _, _, hb = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_1"},
            )
            if hb.get("job"):
                assigned_job = hb["job"]
                break
            time.sleep(0.02)
        self.assertIsNotNone(assigned_job)
        assert assigned_job is not None

        code_res1, _, body_res1 = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": assigned_job["job_id"],
                "slot_id": "slot_1",
                "ok": False,
                "quota_exhausted": True,
                "status_code": 429,
                "error": "out of credits",
            },
        )
        self.assertEqual(code_res1, 200)
        self.assertTrue(body_res1.get("requeued"))

        reg = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertGreater(reg["slots"]["slot_1"]["cooldown_until"], time.time() + SLOT_QUOTA_COOLDOWN_SEC - 60)
        self.assertIn("slot_2", br.healthy_slots())
        self.assertNotIn("slot_1", br.healthy_slots())

        requeued_job = None
        for _ in range(40):
            _, _, hb2 = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_2"},
            )
            if hb2.get("job"):
                requeued_job = hb2["job"]
                break
            time.sleep(0.02)
        self.assertIsNotNone(requeued_job)
        assert requeued_job is not None
        self.assertEqual(requeued_job["job_id"], assigned_job["job_id"])

        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": requeued_job["job_id"],
                "slot_id": "slot_2",
                "ok": True,
                "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
            },
        )
        t.join(timeout=5.0)
        self.assertEqual(result_holder.get("path"), out_mp4)
        self.assertEqual(out_mp4.read_bytes(), fake_mp4)

    def test_stale_worker_reclaim_and_all_disconnected_fast_fail(self) -> None:
        br = self._start_bridge(token="tok_stale", heartbeat_ttl_sec=0.30)
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_stale"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})

        t0 = time.monotonic()
        result_holder: dict[str, Path | None] = {}

        def submitter() -> None:
            result_holder["path"] = submit_flow_video_job(
                "disconnect mid-job",
                timeout_sec=30.0,
                bridge=br,
                data_root=self.data_root,
            )

        t = threading.Thread(target=submitter, daemon=True)
        t.start()

        # slot_1 claims the job, then stops sending heartbeats
        claimed = None
        for _ in range(30):
            _, _, hb = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_1"},
            )
            if hb.get("job"):
                claimed = hb["job"]
                break
            time.sleep(0.01)
        self.assertIsNotNone(claimed)

        t.join(timeout=3.0)
        elapsed = time.monotonic() - t0
        self.assertFalse(t.is_alive())
        self.assertIsNone(result_holder.get("path"))
        self.assertLess(elapsed, 2.0)

    def test_stale_worker_requeue_to_healthy_slot2(self) -> None:
        br = self._start_bridge(token="tok_requeue", heartbeat_ttl_sec=0.35)
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_requeue"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_2"})

        out_mp4 = self.data_root / "reclaimed.mp4"
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42RECLAIMED"
        result_holder: dict[str, Path | None] = {}

        def submitter() -> None:
            result_holder["path"] = submit_flow_video_job(
                "reclaim test",
                timeout_sec=10.0,
                out_path=out_mp4,
                bridge=br,
                data_root=self.data_root,
            )

        t = threading.Thread(target=submitter, daemon=True)
        t.start()

        # slot_1 claims the job and goes silent
        claimed = None
        for _ in range(40):
            _, _, hb = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_1"},
            )
            if hb.get("job"):
                claimed = hb["job"]
                break
            time.sleep(0.01)
        self.assertIsNotNone(claimed)

        # Keep slot_2 alive until TTL expires and slot_2 receives reclaimed job
        reclaimed = None
        for _ in range(40):
            time.sleep(0.05)
            _, _, hb2 = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_2"},
            )
            if hb2.get("job"):
                reclaimed = hb2["job"]
                break

        self.assertIsNotNone(reclaimed)
        assert reclaimed is not None and claimed is not None
        self.assertEqual(reclaimed["job_id"], claimed["job_id"])

        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": reclaimed["job_id"],
                "slot_id": "slot_2",
                "ok": True,
                "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
            },
        )
        t.join(timeout=5.0)
        self.assertEqual(result_holder.get("path"), out_mp4)
        self.assertEqual(out_mp4.read_bytes(), fake_mp4)

    def test_next_cancel_and_413_guard(self) -> None:
        br = self._start_bridge(token="tok_misc")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_misc"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        c404, _, r404 = _http_json(f"{base}/api/flow/next?slot_id=slot_1", method="GET", headers=hdrs)
        self.assertEqual(c404, 404)
        self.assertEqual(r404.get("reason"), "no_pending_job")

        jid = br.push_job({"prompt": "test next endpoint"})
        c200, _, r200 = _http_json(f"{base}/api/flow/next?slot_id=slot_1", method="GET", headers=hdrs)
        self.assertEqual(c200, 200)
        self.assertEqual(r200["job"]["job_id"], jid)

        cc, _, rc = _http_json(
            f"{base}/api/flow/cancel",
            method="POST",
            headers=hdrs,
            payload={"job_id": jid},
        )
        self.assertEqual(cc, 200)
        self.assertEqual(rc.get("cancelled"), 1)

        # Heartbeat with cancelled job_id gets cancel_current=True
        chb, _, rhb = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "job_id": jid},
        )
        self.assertEqual(chb, 200)
        self.assertTrue(rhb.get("cancel_current"))

        # 413 payload_too_large guard when Content-Length > MAX_CONTENT_LENGTH
        conn = http.client.HTTPConnection("127.0.0.1", br.port, timeout=3.0)
        try:
            conn.putrequest("POST", "/api/flow/result")
            conn.putheader(TOKEN_HEADER, "tok_misc")
            conn.putheader("Content-Type", "application/json")
            conn.putheader("Content-Length", str(flow_studio_bridge.MAX_CONTENT_LENGTH + 1024))
            conn.endheaders()
            resp = conn.getresponse()
            body413 = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(resp.status, 413)
            self.assertEqual(body413.get("error"), "payload_too_large")
        finally:
            conn.close()

    def test_orphan_inflight_reclamation_on_tab_reload(self) -> None:
        br = self._start_bridge(token="tok_orphan")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_orphan"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        jid = br.push_job({"prompt": "orphan test"})

        c1, _, hb1 = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1"},
        )
        self.assertEqual(c1, 200)
        self.assertEqual(hb1["job"]["job_id"], jid)

        # Tab reloads and sends heartbeat with job_id=None -> orphan reclaimed & re-dispatched
        c2, _, hb2 = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "job_id": None},
        )
        self.assertEqual(c2, 200)
        self.assertIsNotNone(hb2.get("job"))
        self.assertEqual(hb2["job"]["job_id"], jid)

    def test_pickup_timeout_prunes_silent_slots_and_returns_none(self) -> None:
        br = self._start_bridge(token="tok_pickup")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_pickup"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        time.sleep(0.02)

        t0 = time.monotonic()
        res = submit_flow_video_job(
            "unclaimed job",
            timeout_sec=30.0,
            pickup_timeout_sec=0.18,
            bridge=br,
            data_root=self.data_root,
        )
        elapsed = time.monotonic() - t0
        self.assertIsNone(res)
        self.assertLess(elapsed, 1.0)
        self.assertEqual(br.healthy_slots(), [])

    def test_round_robin_turn_hold_and_all_quota_exhausted(self) -> None:
        br = self._start_bridge(token="tok_rr_turn")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_rr_turn"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_2"})

        # Job 1 -> slot_1 completes it, so slot_1 has newer last_dispatched_at than slot_2 (0.0)
        j1 = br.push_job({"prompt": "job one"})
        _, _, h1 = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1"},
        )
        self.assertEqual(h1["job"]["job_id"], j1)
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42OK"
        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": j1,
                "slot_id": "slot_1",
                "ok": True,
                "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
            },
        )

        # Job 2 -> slot_1 polls first, but holds for slot_2 whose last_dispatched_at is older
        j2 = br.push_job({"prompt": "job two"})
        _, _, h_hold = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1"},
        )
        self.assertIsNone(h_hold.get("job"))

        _, _, h2 = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_2"},
        )
        self.assertEqual(h2["job"]["job_id"], j2)

        # slot_2 hits 429 -> requeues to slot_1; slot_1 hits quota -> all_flow_slots_quota_exhausted
        _, _, r2 = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={"job_id": j2, "slot_id": "slot_2", "ok": False, "status_code": 429},
        )
        self.assertTrue(r2.get("requeued"))

        _, _, h3 = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1"},
        )
        self.assertEqual(h3["job"]["job_id"], j2)

        _, _, r3 = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={"job_id": j2, "slot_id": "slot_1", "ok": False, "quota_exhausted": True},
        )
        self.assertFalse(r3.get("requeued"))
        self.assertEqual(r3.get("error"), "all_flow_slots_quota_exhausted")

        _, _, health = _http_json(f"{base}/api/flow/health")
        self.assertEqual(health["healthy_slots"], [])
        self.assertEqual(sorted(health["active_slots"]), ["slot_1", "slot_2"])
        self.assertEqual(health["queue_depth"], 0)
        self.assertEqual(health["inflight_count"], 0)

    def test_persistent_bridge_token_reused_across_restarts(self) -> None:
        br1 = FlowStudioBridge(port=0, data_root=self.data_root)
        tok1 = br1.token
        br2 = FlowStudioBridge(port=0, data_root=self.data_root)
        self.assertEqual(tok1, br2.token)
        self.assertGreaterEqual(len(tok1), 24)

    def test_record_result_rejects_unclaimed_pending_job_without_corrupting_queue(self) -> None:
        br = self._start_bridge(token="tok_unclaimed")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_unclaimed"}

        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})
        jid = br.push_job({"prompt": "unclaimed pending job"})

        for extra_payload in (
            {"ok": False, "quota_exhausted": True, "error": "quota_exhausted"},
            {"ok": False, "error": "some_error"},
            {"ok": True, "video_b64": base64.b64encode(b"FAKE").decode("ascii")},
        ):
            code, _, body = _http_json(
                f"{base}/api/flow/result",
                method="POST",
                headers=hdrs,
                payload={"job_id": jid, "slot_id": "slot_1", **extra_payload},
            )
            self.assertEqual(code, 400)
            self.assertEqual(body.get("error"), "job_not_inflight")

        # Queue must still contain only the valid job dict (never {}) and dispatch cleanly
        self.assertEqual([j.get("job_id") for j in br._pending], [jid])
        c_hb, _, hb = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1"},
        )
        self.assertEqual(c_hb, 200)
        self.assertIsNotNone(hb.get("job"))
        self.assertEqual(hb["job"]["job_id"], jid)

    def test_empty_slot_id_never_pollutes_slot1_registry(self) -> None:
        flow_browser_launcher.create_slot("slot_1", data_root=self.data_root)
        br = self._start_bridge(token="tok_empty_slot")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_empty_slot"}

        br._persist_slot_registry("", last_error="should_not_appear", cooldown_until=9999999.0)
        reg = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg["slots"]["slot_1"]["last_error"], "")
        self.assertEqual(reg["slots"]["slot_1"]["cooldown_until"], 0.0)

        for quota_flag in (False, True):
            jid = br.push_job({"prompt": "empty slot error"})
            with br._queue_cond:
                job_dict = br._pending.popleft()
                br._inflight[jid] = {
                    "job_id": jid,
                    "slot_id": "",
                    "started_at": time.time(),
                    "last_heartbeat": time.time(),
                    "_requeue_count": 0,
                    "job": job_dict,
                }
            code, _, _ = _http_json(
                f"{base}/api/flow/result",
                method="POST",
                headers=hdrs,
                payload={
                    "job_id": jid,
                    "slot_id": "",
                    "ok": False,
                    "quota_exhausted": quota_flag,
                    "error": "anonymous_failure",
                },
            )
            self.assertEqual(code, 200)

        reg_after = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg_after["slots"]["slot_1"]["last_error"], "")
        self.assertEqual(reg_after["slots"]["slot_1"]["cooldown_until"], 0.0)

    def test_invalid_base64_rejected_without_writing_mp4(self) -> None:
        self.assertEqual(flow_studio_bridge._decode_video_b64("not_valid_b64a!!"), b"")
        self.assertEqual(
            flow_studio_bridge._decode_video_b64("data:video/mp4;base64,not_valid_b64a!!"),
            b"",
        )
        self.assertEqual(
            flow_studio_bridge._decode_video_b64("data:video/mp4;base64,  SGVs \n bG8= "),
            b"Hello",
        )

        br = self._start_bridge(token="tok_bad_b64")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_bad_b64"}
        _http_json(f"{base}/api/flow/heartbeat", method="POST", headers=hdrs, payload={"slot_id": "slot_1"})

        out_mp4 = self.data_root / "should_not_exist.mp4"
        holder: dict[str, Path | None] = {}

        def submitter() -> None:
            holder["path"] = submit_flow_video_job(
                "bad b64 test",
                timeout_sec=10.0,
                out_path=out_mp4,
                bridge=br,
                data_root=self.data_root,
            )

        t = threading.Thread(target=submitter, daemon=True)
        t.start()

        claimed = None
        for _ in range(40):
            _, _, hb = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_1"},
            )
            if hb.get("job"):
                claimed = hb["job"]
                break
            time.sleep(0.02)
        self.assertIsNotNone(claimed)
        assert claimed is not None

        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": claimed["job_id"],
                "slot_id": "slot_1",
                "ok": True,
                "video_b64": "not_valid_b64a!!",
            },
        )
        t.join(timeout=5.0)
        self.assertIsNone(holder.get("path"))
        self.assertFalse(out_mp4.exists())

    def test_v31_inspect_dom_harvest_latest_and_flow_google_com_origin(self) -> None:
        br = self._start_bridge(token="tok_v31")
        base = f"http://127.0.0.1:{br.port}"
        hdrs = {TOKEN_HEADER: "tok_v31"}

        # CORS must explicitly allow https://flow.google.com
        code_opt, resp_hdrs, _ = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers={**hdrs, "Origin": "https://flow.google.com"},
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/project/p1"},
        )
        self.assertEqual(code_opt, 200)
        self.assertEqual(resp_hdrs.get("access-control-allow-origin"), "https://flow.google.com")

        # /api/flow/submit must block browser Origin headers
        code_forbid, _, body_forbid = _http_json(
            f"{base}/api/flow/submit",
            method="POST",
            headers={**hdrs, "Origin": "https://flow.google.com"},
            payload={"job_type": "inspect_dom"},
        )
        self.assertEqual(code_forbid, 403)
        self.assertEqual(body_forbid.get("error"), "browser_origin_forbidden")

        # inspect_dom round-trip
        dom_holder: dict[str, dict | None] = {}

        def _run_inspect() -> None:
            dom_holder["meta"] = flow_studio_bridge.inspect_flow_slot_dom(
                timeout_sec=5.0,
                bridge=br,
                data_root=self.data_root,
            )

        t_ins = threading.Thread(target=_run_inspect, daemon=True)
        t_ins.start()

        claimed_ins = None
        for _ in range(40):
            _, _, hb = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_1"},
            )
            if hb.get("job"):
                claimed_ins = hb["job"]
                break
            time.sleep(0.02)
        self.assertIsNotNone(claimed_ins)
        assert claimed_ins is not None
        self.assertEqual(claimed_ins.get("job_type"), "inspect_dom")

        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": claimed_ins["job_id"],
                "slot_id": "slot_1",
                "ok": True,
                "status": "ok",
                "meta": {"composerFound": True, "playableCardCount": 1},
            },
        )
        t_ins.join(timeout=5.0)
        self.assertEqual(dom_holder.get("meta"), {"composerFound": True, "playableCardCount": 1})

        # harvest_latest round-trip
        harvest_out = self.data_root / "harvested_test.mp4"
        harv_holder: dict[str, Path | None] = {}

        def _run_harvest() -> None:
            harv_holder["path"] = flow_studio_bridge.harvest_latest_flow_video(
                harvest_out,
                timeout_sec=5.0,
                bridge=br,
                data_root=self.data_root,
            )

        t_harv = threading.Thread(target=_run_harvest, daemon=True)
        t_harv.start()

        claimed_harv = None
        for _ in range(40):
            _, _, hb = _http_json(
                f"{base}/api/flow/heartbeat",
                method="POST",
                headers=hdrs,
                payload={"slot_id": "slot_1"},
            )
            if hb.get("job"):
                claimed_harv = hb["job"]
                break
            time.sleep(0.02)
        self.assertIsNotNone(claimed_harv)
        assert claimed_harv is not None
        self.assertEqual(claimed_harv.get("job_type"), "harvest_latest")

        fake_mp4 = b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42isom" + (b"\x01" * 2048)
        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": claimed_harv["job_id"],
                "slot_id": "slot_1",
                "ok": True,
                "status": "ok",
                "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
            },
        )
        t_harv.join(timeout=5.0)
        self.assertEqual(harv_holder.get("path"), harvest_out)
        self.assertEqual(harvest_out.read_bytes(), fake_mp4)

        addon_root = Path(__file__).resolve().parent.parent / "MakingMovieFlowAddon"
        fc_src = (addon_root / "flow_content.js").read_text(encoding="utf-8")
        raf_src = (addon_root / "raf_awake_main.js").read_text(encoding="utf-8")
        self.assertIn("luôn phê duyệt trong dự án", fc_src)
        self.assertIn("inspect_dom", fc_src)
        self.assertIn("harvest_latest", fc_src)
        self.assertIn("__mmMediaDetected", raf_src)


class TestFlowBrowserLauncher(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.data_root = Path(self._tmp.name)
        self.addon_dir = self.data_root / "MakingMovieFlowAddon"
        self.addon_dir.mkdir(parents=True, exist_ok=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_discover_browsers_prefers_edge_and_flags_chrome_no_load_ext(self) -> None:
        edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        custom_exe = r"C:\Custom\thorium.exe"

        def fake_isfile(path: str | Path) -> bool:
            norm = os.path.normcase(str(path))
            return norm in {
                os.path.normcase(edge_exe),
                os.path.normcase(chrome_exe),
                os.path.normcase(custom_exe),
            }

        with (
            mock.patch("making_movie.flow_browser_launcher.os.path.isfile", side_effect=fake_isfile),
            mock.patch("making_movie.flow_browser_launcher.shutil.which", return_value=None),
        ):
            found = flow_browser_launcher.discover_installed_browsers(custom_exe=custom_exe)

        self.assertEqual([b["id"] for b in found], ["msedge", "chrome", "custom"])
        self.assertTrue(found[0]["supports_load_ext"])
        self.assertFalse(found[1]["supports_load_ext"])
        self.assertTrue(found[2]["supports_load_ext"])

    def test_build_anti_throttle_args_edge_vs_chrome(self) -> None:
        prof = self.data_root / "FlowBrowserProfiles" / "slot_1"
        url = "https://labs.google/fx/tools/flow?mm_slot=slot_1&mm_port=5695"

        edge_args = flow_browser_launcher.build_anti_throttle_args(
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            prof,
            addon_dir=self.addon_dir,
            target_url=url,
        )
        self.assertIn("--disable-renderer-backgrounding", edge_args)
        self.assertIn("--disable-backgrounding-occluded-windows", edge_args)
        self.assertIn("--disable-background-timer-throttling", edge_args)
        self.assertIn("--disable-ipc-flooding-protection", edge_args)
        self.assertIn(
            "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling,BackForwardCache,Prerender2",
            edge_args,
        )
        self.assertIn("--js-flags=--max-old-space-size=1024", edge_args)
        self.assertIn(f"--load-extension={self.addon_dir}", edge_args)
        self.assertEqual(edge_args[-1], url)

        chrome_args = flow_browser_launcher.build_anti_throttle_args(
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            prof,
            addon_dir=self.addon_dir,
            target_url=url,
        )
        self.assertFalse(any(a.startswith("--load-extension=") for a in chrome_args))

    def test_launch_flow_slot_and_registry_persistence(self) -> None:
        edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        mock_proc = mock.MagicMock()
        mock_proc.pid = 42424

        with (
            mock.patch(
                "making_movie.flow_browser_launcher.discover_installed_browsers",
                return_value=[
                    {
                        "id": "msedge",
                        "label": "Microsoft Edge",
                        "exe": edge_exe,
                        "exe_name": "msedge.exe",
                        "supports_load_ext": True,
                    }
                ],
            ),
            mock.patch("making_movie.flow_browser_launcher.subprocess.Popen", return_value=mock_proc) as popen_mock,
            mock.patch("making_movie.flow_browser_launcher.disable_ecoqos_and_elevate", return_value={"ok": True}),
        ):
            res = flow_browser_launcher.launch_flow_slot(
                slot_id="slot_1",
                bridge_port=5695,
                data_root=self.data_root,
                addon_dir=self.addon_dir,
            )

        self.assertTrue(res["ok"])
        self.assertEqual(res["pid"], 42424)
        self.assertTrue(res["auto_loaded_addon"])
        self.assertEqual(res["url"], "https://labs.google/fx/tools/flow?mm_slot=slot_1&mm_port=5695")
        self.assertTrue(Path(res["profile_dir"]).is_dir())
        popen_mock.assert_called_once()
        if sys.platform == "win32":
            self.assertEqual(
                popen_mock.call_args.kwargs.get("creationflags"),
                flow_browser_launcher.ABOVE_NORMAL_PRIORITY_CLASS,
            )

        slot2 = flow_browser_launcher.create_slot(data_root=self.data_root)
        self.assertEqual(slot2["slot_id"], "slot_2")
        slots = flow_browser_launcher.list_slots(data_root=self.data_root)
        self.assertEqual([s["slot_id"] for s in slots], ["slot_1", "slot_2"])
        self.assertEqual(res["debug_port"], 9331)
        self.assertIn("--remote-debugging-port=9331", res["args"])
        self.assertEqual(res["args"][-1], res["url"])

    def test_slot_debug_port_and_detect_running_slot_edge_persists_no_secrets(self) -> None:
        self.assertEqual(flow_browser_launcher.slot_debug_port("slot_1"), 9331)
        self.assertEqual(flow_browser_launcher.slot_debug_port("slot_2"), 9332)

        flow_browser_launcher.create_slot("slot_1", browser_id="msedge", data_root=self.data_root)
        fake_health = {
            "ok": True,
            "port": 5695,
            "active_slots": ["slot_1"],
            "healthy_slots": ["slot_1"],
            "slots": {
                "slot_1": {
                    "slot_id": "slot_1",
                    "browser_id": "msedge",
                    "debug_port": 9331,
                    "healthy": True,
                    "tab_url": "https://flow.google.com/project/p1",
                    "tab_title": "Google Flow — Bộ sưu tập",
                }
            },
        }
        with (
            mock.patch(
                "making_movie.flow_browser_launcher.probe_slot_cdp_tabs",
                return_value={
                    "cdp_open": True,
                    "debug_port": 9331,
                    "browser_version": "Edg/132.0",
                    "tabs": [{"id": "t1", "title": "Google Flow — Bộ sưu tập", "url": "https://flow.google.com/project/p1"}],
                    "flow_tabs": [{"id": "t1", "title": "Google Flow — Bộ sưu tập", "url": "https://flow.google.com/project/p1"}],
                },
            ),
            mock.patch(
                "making_movie.flow_browser_launcher.find_slot_browser_pids",
                return_value={"root_pids": [30048], "all_pids": [30048, 30112]},
            ),
        ):
            status = flow_browser_launcher.detect_running_slot_edge(
                "slot_1",
                data_root=self.data_root,
                bridge_health=fake_health,
            )

        self.assertTrue(status["window_open"])
        self.assertEqual(status["primary_pid"], 30048)
        self.assertEqual(status["debug_port"], 9331)
        self.assertTrue(status["cdp_open"])
        self.assertTrue(status["addon_online"])
        self.assertEqual(status["active_tab_title"], "Google Flow — Bộ sưu tập")
        status_file = flow_browser_launcher.active_edge_status_path(self.data_root)
        self.assertTrue(status_file.is_file())
        self.assertNotIn("mm_token", status_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
