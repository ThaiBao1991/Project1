"""Tests for Milestone M2: FlowAccountLedger, BatchShotPlanner, /u/<index> switching & bridge integration."""

from __future__ import annotations

import base64
import json
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

from making_movie import flow_browser_launcher, flow_studio_bridge
from making_movie.flow_account_ledger import (
    VISIBLE_WATERMARK_WARNING,
    BatchShotPlanner,
    FlowAccountLedger,
    FlowAccountTier,
    FlowPoolPolicy,
    estimated_shot_cost,
    ledger_path,
)
from making_movie.flow_studio_bridge import (
    TOKEN_HEADER,
    FlowStudioBridge,
    submit_flow_video_job,
)
from making_movie.models import ShotSpec, ShotType


REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "MakingMovieFlowAddon"
_NO_PROXY_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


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
        with _NO_PROXY_OPENER.open(req, timeout=5.0) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, resp_headers, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        try:
            raw = exc.read().decode("utf-8", errors="replace")
            resp_headers = {k.lower(): v for k, v in exc.headers.items()}
            return exc.code, resp_headers, (json.loads(raw) if raw else {})
        finally:
            exc.close()


class TestFlowAccountLedgerAndBatchPlanner(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.data_root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_import_isolation_and_atomic_no_bom_and_secret_guard(self) -> None:
        probe = (
            "import sys; "
            "import making_movie; "
            "assert 'making_movie.flow_account_ledger' not in sys.modules; "
            "from making_movie import flow_account_ledger; "
            "forbidden = ('cv2', 'scipy', 'pytest', 'gradio_client', 'making_movie.render_pipeline'); "
            "leaked = [m for m in forbidden if m in sys.modules]; "
            "assert not leaked, f'leaked: {leaked}'; "
            "print('LEDGER_ISOLATION_OK')"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)
        self.assertIn("LEDGER_ISOLATION_OK", proc.stdout)

        ledger = FlowAccountLedger(self.data_root)
        with self.assertRaises(ValueError):
            ledger.register_account("slot_1", 0, password="never_store_password")
        with self.assertRaises(ValueError):
            ledger.register_account("slot_1", 0, cookies="SID=abc")

        rec = ledger.register_account(
            "slot_1",
            0,
            label="Tài khoản Ultra Chính",
            tier=FlowAccountTier.ULTRA.value,
            remaining_credits=25023,
            reset_period="monthly",
            watermark_forced=False,
        )
        self.assertEqual(rec.account_id, "slot_1:u0")
        self.assertFalse(rec.watermark_forced)

        lpath = ledger_path(self.data_root)
        self.assertEqual(lpath, self.data_root / "FlowBrowserProfiles" / "accounts_ledger.json")
        self.assertTrue(lpath.is_file())
        raw_bytes = lpath.read_bytes()
        self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"))
        parsed = json.loads(raw_bytes.decode("utf-8"))
        self.assertIn("slot_1:u0", parsed["accounts"])

        # Reload from disk
        ledger2 = FlowAccountLedger(self.data_root)
        loaded = ledger2.get_account("slot_1:u0")
        self.assertIsNotNone(loaded)
        assert loaded is not None
        self.assertEqual(loaded.remaining_credits, 25023)
        self.assertEqual(loaded.label, "Tài khoản Ultra Chính")

    def test_max_10_accounts_per_slot_and_reset_rescheduling(self) -> None:
        ledger = FlowAccountLedger(self.data_root)
        for idx in range(10):
            ledger.register_account(
                "slot_1",
                idx,
                tier=FlowAccountTier.FREE.value,
                remaining_credits=50,
                reset_at_iso="2026-12-06T00:00:00+00:00",
            )
        self.assertEqual(len(ledger.list_accounts("slot_1")), 10)
        with self.assertRaises(ValueError):
            ledger.register_account("slot_1", 10, tier=FlowAccountTier.FREE.value)

        # Monthly account at Jan 31 clamps cleanly to Feb 28 on non-leap year
        ledger.register_account(
            "slot_2",
            0,
            tier=FlowAccountTier.ULTRA.value,
            remaining_credits=100,
            credit_ceiling=25000,
            reset_period="monthly",
            reset_at_iso="2026-01-31T12:00:00+00:00",
        )
        ledger.mark_account_exhausted("slot_1:u0", "out of credits")
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 0)

        due_now = datetime(2026, 2, 1, 0, 0, 0, tzinfo=timezone.utc)
        # First advance slot_2 from Jan 31 past Feb 1 -> Feb 28
        resets = ledger.refresh_due_resets(due_now)
        reset_ids = {r.account_id for r in resets}
        self.assertIn("slot_2:u0", reset_ids)
        u2 = ledger.get_account("slot_2:u0")
        assert u2 is not None
        self.assertEqual(u2.remaining_credits, 25000)
        self.assertEqual(u2.reset_at_iso, "2026-02-28T12:00:00+00:00")

        # slot_1:u0 reset_at_iso was 2026-12-06 -> check after Dec 6
        resets_dec = ledger.refresh_due_resets(datetime(2026, 12, 6, 1, 0, 0, tzinfo=timezone.utc))
        self.assertTrue(any(r.account_id == "slot_1:u0" for r in resets_dec))
        u0 = ledger.get_account("slot_1:u0")
        assert u0 is not None
        self.assertEqual(u0.remaining_credits, 50)
        self.assertEqual(u0.cooldown_until, 0.0)
        self.assertEqual(u0.reset_at_iso, "2026-12-07T00:00:00+00:00")

    def test_tariffs_insufficient_credit_skip_and_policy_routing(self) -> None:
        self.assertEqual(estimated_shot_cost("omni_flash", 5.0, "free"), 10)
        self.assertEqual(estimated_shot_cost("omni_flash", 5.0, "ultra"), 5)
        self.assertEqual(estimated_shot_cost("veo_fast", 5.0, "free"), 10)
        self.assertEqual(estimated_shot_cost("veo_fast", 5.0, "ultra"), 5)
        self.assertEqual(estimated_shot_cost("veo_quality", 5.0, "free"), 100)
        self.assertEqual(estimated_shot_cost("veo_quality", 5.0, "ultra"), 50)

        ledger = FlowAccountLedger(self.data_root)
        # Register Free accounts: u0 has only 3 credits left (<= min_credit_threshold=4 -> skipped!), u1 has 50
        ledger.register_account("slot_1", 0, tier="free", remaining_credits=3, watermark_forced=True)
        ledger.register_account("slot_1", 1, tier="free", remaining_credits=50, watermark_forced=True)

        # ultra_priority with allow_watermarked_free=False must block Free fallback
        blocked = ledger.select_account(
            FlowPoolPolicy.ULTRA_PRIORITY.value,
            "omni_flash",
            5.0,
            allow_watermarked_free=False,
        )
        self.assertIsNone(blocked.account)
        self.assertIn("insufficient_credits", blocked.skipped_reasons["slot_1:u0"])
        self.assertEqual(blocked.skipped_reasons["slot_1:u1"], "watermarked_free_blocked")

        # ultra_priority with allow_watermarked_free=True falls back to u1 with VISIBLE_WATERMARK_WARNING
        fallback = ledger.select_account(
            FlowPoolPolicy.ULTRA_PRIORITY.value,
            "omni_flash",
            5.0,
            allow_watermarked_free=True,
        )
        self.assertIsNotNone(fallback.account)
        assert fallback.account is not None
        self.assertEqual(fallback.account.account_id, "slot_1:u1")
        self.assertEqual(fallback.warning_message, VISIBLE_WATERMARK_WARNING)

        # free_pool always skips u0 (3 credits) and warns about watermark on u1
        fp = ledger.select_account(FlowPoolPolicy.FREE_POOL.value, "omni_flash", 5.0)
        self.assertIsNotNone(fp.account)
        assert fp.account is not None
        self.assertEqual(fp.account.account_id, "slot_1:u1")
        self.assertEqual(fp.warning_message, VISIBLE_WATERMARK_WARNING)

        # Add Ultra account -> ultra_priority chooses Ultra without watermark warning
        ledger.register_account("slot_2", 0, tier="ultra", remaining_credits=25023, watermark_forced=False)
        ultra_sel = ledger.select_account(
            FlowPoolPolicy.ULTRA_PRIORITY.value,
            "omni_flash",
            5.0,
            allow_watermarked_free=False,
        )
        self.assertIsNotNone(ultra_sel.account)
        assert ultra_sel.account is not None
        self.assertEqual(ultra_sel.account.account_id, "slot_2:u0")
        self.assertEqual(ultra_sel.warning_message, "")

        # Deduct & refund
        after_deduct = ledger.deduct_credits("slot_2:u0", 5)
        self.assertEqual(after_deduct.remaining_credits, 25018)
        after_refund = ledger.refund_credits("slot_2:u0", 5)
        self.assertEqual(after_refund.remaining_credits, 25023)

    def test_batch_shot_planner_splits_across_accounts_preserving_chain(self) -> None:
        ledger = FlowAccountLedger(self.data_root)
        # Each Free 5s omni_flash shot costs 10 credits; min_credit_threshold=4 -> 24 credits yields 2 shots (leaves 4 <= threshold!)
        ledger.register_account("slot_1", 0, tier="free", remaining_credits=24, watermark_forced=True)
        ledger.register_account("slot_1", 1, tier="free", remaining_credits=25, watermark_forced=True)
        ledger.register_account("slot_1", 2, tier="free", remaining_credits=3, watermark_forced=True)

        shots = [
            ShotSpec(shot_id="s1", scene_id="sc1", shot_index=1, duration_sec=5.0, shot_type=ShotType.DIALOGUE_SPEAKING.value),
            ShotSpec(shot_id="s2", scene_id="sc1", shot_index=2, duration_sec=5.0, shot_type=ShotType.FIRST_LAST_CHAIN.value, chain_from_prev_last_frame=True),
            ShotSpec(shot_id="s3", scene_id="sc1", shot_index=3, duration_sec=5.0, shot_type=ShotType.FIRST_LAST_CHAIN.value, chain_from_prev_last_frame=True),
            ShotSpec(shot_id="s4", scene_id="sc1", shot_index=4, duration_sec=5.0, shot_type=ShotType.CHARACTER_ACTION.value),
            ShotSpec(shot_id="s5", scene_id="sc1", shot_index=5, duration_sec=5.0, shot_type=ShotType.ENVIRONMENT_DYNAMIC.value),
        ]
        # Pass out-of-order to verify shot_index ordering is preserved
        shuffled = [shots[3], shots[0], shots[4], shots[2], shots[1]]
        report = BatchShotPlanner.split_shots_into_batches(
            shuffled,
            ledger,
            policy=FlowPoolPolicy.FREE_POOL.value,
            model_mode="omni_flash",
        )
        self.assertEqual(len(report.batches), 2)
        self.assertEqual(report.batches[0].account_id, "slot_1:u0")
        self.assertEqual(report.batches[0].shot_ids, ["s1", "s2"])
        self.assertEqual(report.batches[0].shot_indices, [1, 2])
        self.assertFalse(report.batches[0].chained_from_prev_batch)

        self.assertEqual(report.batches[1].account_id, "slot_1:u1")
        self.assertEqual(report.batches[1].shot_ids, ["s3", "s4"])
        self.assertEqual(report.batches[1].shot_indices, [3, 4])
        self.assertTrue(report.batches[1].chained_from_prev_batch)
        self.assertTrue(report.batches[1].first_last_chain_preserved)

        # s5 has no remaining credits (u2 has 3 <= threshold) -> unassigned
        self.assertEqual(report.unassigned_shots, ["s5"])
        self.assertIn(VISIBLE_WATERMARK_WARNING, report.warnings)
        self.assertEqual(report.total_estimated_credits, 40)
        # Planning must NOT mutate persisted balances
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 24)

    def test_batch_shot_planner_preserves_multi_scene_contiguous_order(self) -> None:
        ledger = FlowAccountLedger(self.data_root)
        ledger.register_account("slot_1", 0, tier="ultra", remaining_credits=500, watermark_forced=False)

        shots = [
            ShotSpec(shot_id="scene_001_shot_01", scene_id="scene_001", shot_index=1, duration_sec=5.0),
            ShotSpec(shot_id="scene_001_shot_02", scene_id="scene_001", shot_index=2, duration_sec=5.0),
            ShotSpec(shot_id="scene_002_shot_01", scene_id="scene_002", shot_index=1, duration_sec=5.0),
            ShotSpec(shot_id="scene_002_shot_02", scene_id="scene_002", shot_index=2, duration_sec=5.0),
        ]
        report = BatchShotPlanner.split_shots_into_batches(
            shots,
            ledger,
            policy=FlowPoolPolicy.ULTRA_PRIORITY.value,
            model_mode="omni_flash",
        )
        self.assertEqual(len(report.batches), 1)
        self.assertEqual(
            report.batches[0].shot_ids,
            ["scene_001_shot_01", "scene_001_shot_02", "scene_002_shot_01", "scene_002_shot_02"],
        )
        self.assertEqual(report.unassigned_shots, [])

        # Even if shots within each scene arrive out of shot_index order, scene order & shot_index order hold
        shuffled_within = [shots[1], shots[0], shots[3], shots[2]]
        report2 = BatchShotPlanner.split_shots_into_batches(
            shuffled_within,
            ledger,
            policy=FlowPoolPolicy.ULTRA_PRIORITY.value,
            model_mode="omni_flash",
        )
        self.assertEqual(
            report2.batches[0].shot_ids,
            ["scene_001_shot_01", "scene_001_shot_02", "scene_002_shot_01", "scene_002_shot_02"],
        )


class TestBrowserLauncherLifecycleAndBridgeProtocol(unittest.TestCase):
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

    def test_build_url_live_pid_preservation_close_slot_and_idle_switch(self) -> None:
        u_default = flow_browser_launcher.build_flow_account_url("slot_1", 5695)
        self.assertEqual(u_default, "https://labs.google/fx/tools/flow?mm_slot=slot_1&mm_port=5695")
        u_sub = flow_browser_launcher.build_flow_account_url("slot_1", 5695, authuser_index=3)
        self.assertEqual(u_sub, "https://flow.google.com/u/3?mm_slot=slot_1&mm_port=5695")
        self.assertNotIn("token", u_sub.lower())

        # Live PID preservation: already-running slot window must NOT be relaunched or overwritten
        flow_browser_launcher.create_slot("slot_1", browser_id="msedge", data_root=self.data_root)
        flow_browser_launcher.update_slot_metadata("slot_1", data_root=self.data_root, last_pid=44444)

        with (
            mock.patch(
                "making_movie.flow_browser_launcher.discover_installed_browsers",
                return_value=[
                    {
                        "id": "msedge",
                        "label": "Edge",
                        "exe": r"C:\Edge\msedge.exe",
                        "exe_name": "msedge.exe",
                        "supports_load_ext": True,
                    }
                ],
            ),
            mock.patch(
                "making_movie.flow_browser_launcher.detect_running_slot_edge",
                return_value={
                    "window_open": True,
                    "primary_pid": 44444,
                    "root_pids": [44444],
                    "cdp_open": True,
                    "active_tab_url": "https://flow.google.com/u/0?mm_slot=slot_1",
                },
            ),
            mock.patch("making_movie.flow_browser_launcher.subprocess.Popen") as popen_mock,
            mock.patch("making_movie.flow_browser_launcher.disable_ecoqos_and_elevate", return_value={"ok": True}),
        ):
            res = flow_browser_launcher.launch_flow_slot("slot_1", data_root=self.data_root, authuser_index=0)

        self.assertTrue(res["ok"])
        self.assertTrue(res["reused_existing"])
        self.assertEqual(res["pid"], 44444)
        popen_mock.assert_not_called()
        reg = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg["slots"]["slot_1"]["last_pid"], 44444)
        # Per-slot download preference created
        prefs_file = Path(res["profile_dir"]) / "Default" / "Preferences"
        self.assertTrue(prefs_file.is_file())
        prefs = json.loads(prefs_file.read_text(encoding="utf-8"))
        self.assertEqual(prefs["download"]["default_directory"], res["download_dir"])

        # close_flow_slot: CDP close first, then PID-scoped terminate ONLY for slot PIDs
        with (
            mock.patch(
                "making_movie.flow_browser_launcher.probe_slot_cdp_tabs",
                return_value={"cdp_open": True, "debug_port": 9331},
            ),
            mock.patch("making_movie.flow_cdp_driver.close_browser_via_cdp", return_value=True) as cdp_close_mock,
            mock.patch(
                "making_movie.flow_browser_launcher.find_slot_browser_pids",
                return_value={"root_pids": [], "all_pids": []},
            ),
        ):
            closed = flow_browser_launcher.close_flow_slot("slot_1", data_root=self.data_root)
        self.assertTrue(closed["ok"])
        self.assertTrue(closed["cdp_closed"])
        cdp_close_mock.assert_called_once()
        reg_after = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg_after["slots"]["slot_1"]["last_pid"], 0)

        # switch_slot_account: refuses when slot is busy, succeeds when idle
        busy_bridge = mock.MagicMock()
        busy_bridge.port = 5695
        busy_bridge.get_health_snapshot.return_value = {
            "slots": {"slot_1": {"generating": True, "job_id": "job_busy"}}
        }
        sw_busy = flow_browser_launcher.switch_slot_account(
            "slot_1", 2, data_root=self.data_root, bridge=busy_bridge
        )
        self.assertFalse(sw_busy["ok"])
        self.assertEqual(sw_busy["error"], "slot_busy_cannot_switch")

        idle_bridge = mock.MagicMock()
        idle_bridge.port = 5695
        idle_bridge.get_health_snapshot.return_value = {
            "slots": {"slot_1": {"generating": False, "job_id": None}}
        }
        with mock.patch(
            "making_movie.flow_cdp_driver.switch_account_via_cdp",
            return_value={"ok": True, "active_authuser_index": 2, "url": "https://flow.google.com/u/2"},
        ) as sw_cdp:
            sw_ok = flow_browser_launcher.switch_slot_account(
                "slot_1", 2, data_root=self.data_root, bridge=idle_bridge
            )
        self.assertTrue(sw_ok["ok"])
        sw_cdp.assert_called_once()

    def test_bridge_switch_account_grace_window_affinity_and_ledger_failover(self) -> None:
        ledger = FlowAccountLedger(self.data_root)
        ledger.register_account("slot_1", 0, tier="free", remaining_credits=50, watermark_forced=True)
        ledger.register_account("slot_1", 2, tier="ultra", remaining_credits=25023, watermark_forced=False)
        ledger.register_account("slot_2", 0, tier="ultra", remaining_credits=1000, watermark_forced=False)

        self.bridge = FlowStudioBridge(
            port=0,
            bridge_token="tok_m2_switch",
            data_root=self.data_root,
            account_ledger=ledger,
        )
        self.bridge.start()
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: "tok_m2_switch"}

        # Slot_1 initially on /u/0, Slot_2 on /u/0
        _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={
                "slot_id": "slot_1",
                "tab_url": "https://flow.google.com/u/0/project/p1",
                "credits_remaining": 48,
                "account_tier": "free",
                "watermark_forced": True,
            },
        )
        _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={
                "slot_id": "slot_2",
                "tab_url": "https://flow.google.com/u/0/project/p2",
                "credits_remaining": 1000,
                "account_tier": "ultra",
                "watermark_forced": False,
            },
        )

        # Heartbeat telemetry updates ledger account slot_1:u0
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 48)

        # 1. Push a generate job targeting slot_1 + u/2 -> neither slot_1 (u/0) nor slot_2 (u/0) may pop it yet!
        gen_jid = self.bridge.push_job(
            {
                "job_type": "generate",
                "prompt": "elder gazing at crimson moon",
                "target_slot_id": "slot_1",
                "target_authuser_index": 2,
                "account_id": "slot_1:u2",
            },
            out_path=self.data_root / "affinity.mp4",
            fail_on_zero_healthy=False,
        )
        _, _, hb_wrong_slot = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_2", "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertIsNone(hb_wrong_slot.get("job"))

        _, _, hb_wrong_u = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertIsNone(hb_wrong_u.get("job"))

        # 2. Push switch_account job targeting slot_1 -> u/2
        sw_jid = self.bridge.push_job(
            {
                "job_type": "switch_account",
                "target_slot_id": "slot_1",
                "target_authuser_index": 2,
                "timeout_sec": 15.0,
            }
        )
        _, _, hb_pop_sw = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertIsNotNone(hb_pop_sw.get("job"))
        self.assertEqual(hb_pop_sw["job"]["job_id"], sw_jid)
        self.assertEqual(hb_pop_sw["job"]["job_type"], "switch_account")

        # Simulate page reload sending heartbeat(job_id=None) while switching_until grace is active!
        # Bridge MUST NOT reclaim sw_jid as an orphan and MUST NOT dispatch gen_jid yet!
        _, _, hb_reload = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "job_id": None, "tab_url": "https://flow.google.com/u/2"},
        )
        self.assertIsNone(hb_reload.get("job"))
        self.assertIn(sw_jid, self.bridge._inflight)

        # Complete switch_account result -> clears switching_until, updates active_authuser_index=2
        c_sw_res, _, sw_res_body = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": sw_jid,
                "slot_id": "slot_1",
                "ok": True,
                "status": "ok",
                "active_authuser_index": 2,
            },
        )
        self.assertEqual(c_sw_res, 200)
        self.assertEqual(sw_res_body["active_authuser_index"], 2)

        # Now slot_1 on /u/2 pops gen_jid!
        _, _, hb_pop_gen = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/2"},
        )
        self.assertIsNotNone(hb_pop_gen.get("job"))
        self.assertEqual(hb_pop_gen["job"]["job_id"], gen_jid)

        # Simulate quota_exhausted on slot_1:u2 -> marks slot_1:u2 exhausted in ledger & fails over to slot_2!
        c_q, _, body_q = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": gen_jid,
                "slot_id": "slot_1",
                "account_id": "slot_1:u2",
                "ok": False,
                "quota_exhausted": True,
                "error": "insufficient credits",
            },
        )
        self.assertEqual(c_q, 200)
        self.assertTrue(body_q["requeued"])
        self.assertEqual(ledger.get_account("slot_1:u2").remaining_credits, 0)
        self.assertGreater(ledger.get_account("slot_1:u2").cooldown_until, time.time())

        # slot_2 picks up the failed-over job and succeeds
        _, _, hb_s2 = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_2", "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertIsNotNone(hb_s2.get("job"))
        self.assertEqual(hb_s2["job"]["job_id"], gen_jid)

        fake_mp4 = b"\x00\x00\x00\x18ftypmp42FAILOVER_OK"
        _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": gen_jid,
                "slot_id": "slot_2",
                "ok": True,
                "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
            },
        )
        self.assertEqual((self.data_root / "affinity.mp4").read_bytes(), fake_mp4)

        # Verify expired switching_until allows orphan reclaim
        sw_expired_jid = self.bridge.push_job(
            {
                "job_type": "switch_account",
                "target_slot_id": "slot_2",
                "target_authuser_index": 1,
                "timeout_sec": 5.0,
            }
        )
        _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_2", "tab_url": "https://flow.google.com/u/0"},
        )
        with self.bridge._lock:
            self.bridge._slots["slot_2"]["switching_until"] = time.time() - 1.0
        _, _, hb_reclaimed = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_2", "job_id": None, "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertIsNotNone(hb_reclaimed.get("job"))
        self.assertEqual(hb_reclaimed["job"]["job_id"], sw_expired_jid)

        # Failed switch_account must resolve as failure on that slot and NOT requeue to another slot
        c_sw_fail, _, sw_fail_body = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": sw_expired_jid,
                "slot_id": "slot_2",
                "ok": False,
                "error": "switch_account_timeout_u1",
            },
        )
        self.assertEqual(c_sw_fail, 200)
        self.assertFalse(sw_fail_body["requeued"])
        self.assertEqual(sw_fail_body["error"], "switch_account_timeout_u1")

    def test_heartbeat_no_stale_credit_resurrection_no_free_to_ultra_flip_and_failover_clears_account_id(self) -> None:
        ledger = FlowAccountLedger(self.data_root)
        ledger.register_account("slot_1", 0, tier="free", remaining_credits=50, watermark_forced=True)
        ledger.register_account("slot_2", 0, tier="ultra", remaining_credits=500, watermark_forced=False)

        self.bridge = FlowStudioBridge(
            port=0,
            bridge_token="tok_r2_reg",
            data_root=self.data_root,
            account_ledger=ledger,
        )
        self.bridge.start()

        # 1. Initial heartbeat sets credits to 40, but MUST NOT flip Free -> Ultra or clear watermark_forced=True
        self.bridge.record_heartbeat(
            "slot_1",
            tab_url="https://flow.google.com/u/0",
            credits_remaining=40,
            account_tier="ultra",
            watermark_forced=False,
        )
        acc1 = ledger.get_account("slot_1:u0")
        assert acc1 is not None
        self.assertEqual(acc1.remaining_credits, 40)
        self.assertEqual(acc1.tier, "free")
        self.assertTrue(acc1.watermark_forced)

        # Repeated identical heartbeat must skip ledger.update_account (no redundant disk fsync)
        with mock.patch.object(ledger, "update_account", wraps=ledger.update_account) as upd_spy:
            self.bridge.record_heartbeat(
                "slot_1",
                tab_url="https://flow.google.com/u/0",
                credits_remaining=40,
                account_tier="ultra",
                watermark_forced=False,
            )
            upd_spy.assert_not_called()

        # 2. deduct_credits to 0 + heartbeat with credits_remaining=None must NOT resurrect credits from prev
        ledger.deduct_credits("slot_1:u0", 40)
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 0)
        self.bridge.record_heartbeat("slot_1", tab_url="https://flow.google.com/u/0", credits_remaining=None)
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 0)

        # mark_account_exhausted + heartbeat with credits_remaining=None (or stale 40 during cooldown) must NOT resurrect
        ledger.mark_account_exhausted("slot_1:u0", "out_of_credits", cooldown_sec=600.0)
        self.bridge.record_heartbeat("slot_1", tab_url="https://flow.google.com/u/0", credits_remaining=None)
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 0)
        self.bridge.record_heartbeat("slot_1", tab_url="https://flow.google.com/u/0", credits_remaining=40)
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 0)

        # 3. Failover requeue clears account_id, target_slot_id, and target_authuser_index (quota & non-quota)
        self.bridge.record_heartbeat("slot_2", tab_url="https://flow.google.com/u/0", credits_remaining=500)
        ledger.update_account("slot_1:u0", remaining_credits=30, cooldown_until=0.0)
        self.bridge._slots["slot_1"]["cooldown_until"] = 0.0

        jid_q = self.bridge.push_job(
            {
                "job_type": "generate",
                "prompt": "quota failover clears account_id",
                "target_slot_id": "slot_1",
                "target_authuser_index": 0,
                "account_id": "slot_1:u0",
            }
        )
        hb1 = self.bridge.record_heartbeat("slot_1", tab_url="https://flow.google.com/u/0")
        self.assertEqual(hb1["job"]["job_id"], jid_q)
        ok_q, res_q = self.bridge.record_result(
            {"job_id": jid_q, "slot_id": "slot_1", "ok": False, "quota_exhausted": True, "error": "429"}
        )
        self.assertTrue(ok_q and res_q["requeued"])
        requeued_q = next(j for j in self.bridge._pending if j["job_id"] == jid_q)
        self.assertEqual(requeued_q["target_slot_id"], "")
        self.assertIsNone(requeued_q["target_authuser_index"])
        self.assertEqual(requeued_q["account_id"], "")

        # Non-quota error failover on slot_2 -> must also clear account_id
        self.bridge._slots["slot_1"]["cooldown_until"] = 0.0
        hb2 = self.bridge.record_heartbeat("slot_2", tab_url="https://flow.google.com/u/0")
        self.assertEqual(hb2["job"]["job_id"], jid_q)
        # Re-seed affinity before non-quota error test
        jid_err = self.bridge.push_job(
            {
                "job_type": "generate",
                "prompt": "error failover clears account_id",
                "target_slot_id": "slot_2",
                "target_authuser_index": 0,
                "account_id": "slot_2:u0",
            }
        )
        self.bridge.record_result({"job_id": jid_q, "slot_id": "slot_2", "ok": False, "error": "abort"})
        hb2_err = self.bridge.record_heartbeat("slot_2", tab_url="https://flow.google.com/u/0")
        self.assertEqual(hb2_err["job"]["job_id"], jid_err)
        ok_e, res_e = self.bridge.record_result(
            {"job_id": jid_err, "slot_id": "slot_2", "ok": False, "error": "transient_dom_error"}
        )
        self.assertTrue(ok_e and res_e["requeued"])
        requeued_err = next(j for j in self.bridge._pending if j["job_id"] == jid_err)
        self.assertEqual(requeued_err["target_slot_id"], "")
        self.assertIsNone(requeued_err["target_authuser_index"])
        self.assertEqual(requeued_err["account_id"], "")

    def test_submit_flow_video_job_accepts_account_affinity_kwargs(self) -> None:
        ledger = FlowAccountLedger(self.data_root)
        ledger.register_account("slot_1", 1, tier="ultra", remaining_credits=20000, watermark_forced=False)
        self.bridge = FlowStudioBridge(port=0, bridge_token="tok_sub_kw", data_root=self.data_root)
        self.bridge.start()
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: "tok_sub_kw"}

        _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/1"},
        )

        out_mp4 = self.data_root / "sub_affinity.mp4"
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42AFFINITY_CLIP"
        stop_evt = threading.Event()

        def worker() -> None:
            while not stop_evt.is_set():
                _, _, hb = _http_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/1"},
                )
                if hb.get("job"):
                    j = hb["job"]
                    _http_json(
                        f"{base}/api/flow/result",
                        method="POST",
                        headers=hdrs,
                        payload={
                            "job_id": j["job_id"],
                            "slot_id": "slot_1",
                            "ok": True,
                            "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
                        },
                    )
                    break
                time.sleep(0.02)

        t = threading.Thread(target=worker, daemon=True)
        t.start()
        try:
            res = submit_flow_video_job(
                "dragon pillar left, phoenix pillar right",
                timeout_sec=8.0,
                out_path=out_mp4,
                bridge=self.bridge,
                data_root=self.data_root,
                account_id="slot_1:u1",
                authuser_index=1,
                target_slot_id="slot_1",
                ledger=ledger,
            )
        finally:
            stop_evt.set()
            t.join(timeout=2.0)

        self.assertEqual(res, out_mp4)
        self.assertEqual(out_mp4.read_bytes(), fake_mp4)

    def test_single_slot_intra_slot_quota_failover_switch_clears_cooldown_and_succeeds(self) -> None:
        flow_browser_launcher.create_slot("slot_1", data_root=self.data_root)
        ledger = FlowAccountLedger(self.data_root)
        ledger.register_account("slot_1", 0, tier="free", remaining_credits=50, watermark_forced=True)
        ledger.register_account("slot_1", 1, tier="ultra", remaining_credits=1000, watermark_forced=False)

        self.bridge = FlowStudioBridge(
            port=0,
            bridge_token="tok_intra_slot",
            data_root=self.data_root,
            account_ledger=ledger,
        )
        self.bridge.start()
        base = f"http://127.0.0.1:{self.bridge.port}"
        hdrs = {TOKEN_HEADER: "tok_intra_slot"}

        # 1. slot_1 active on /u/0
        _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertEqual(self.bridge.healthy_slots(), ["slot_1"])

        # 2. Submit generate job on slot_1:u0 -> quota_exhausted
        out_u0 = self.data_root / "u0_fail.mp4"
        stop_u0 = threading.Event()

        def worker_u0_exhaust() -> None:
            while not stop_u0.is_set():
                _, _, hb = _http_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/0"},
                )
                if hb.get("job"):
                    j = hb["job"]
                    _http_json(
                        f"{base}/api/flow/result",
                        method="POST",
                        headers=hdrs,
                        payload={
                            "job_id": j["job_id"],
                            "slot_id": "slot_1",
                            "account_id": "slot_1:u0",
                            "active_authuser_index": 0,
                            "ok": False,
                            "quota_exhausted": True,
                            "error": "insufficient credits",
                        },
                    )
                    break
                time.sleep(0.02)

        t0 = threading.Thread(target=worker_u0_exhaust, daemon=True)
        t0.start()
        try:
            res_u0 = submit_flow_video_job(
                "hero on cliff",
                timeout_sec=8.0,
                out_path=out_u0,
                bridge=self.bridge,
                data_root=self.data_root,
                account_id="slot_1:u0",
                authuser_index=0,
                target_slot_id="slot_1",
                ledger=ledger,
            )
        finally:
            stop_u0.set()
            t0.join(timeout=2.0)

        self.assertIsNone(res_u0)
        self.assertEqual(ledger.get_account("slot_1:u0").remaining_credits, 0)
        # Because slot_1:u1 is still eligible in ledger, slot_1 must NOT be slapped with a 3600s cooldown!
        self.assertIn("slot_1", self.bridge.healthy_slots())
        reg_mid = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg_mid["slots"]["slot_1"]["cooldown_until"], 0.0)

        # 3. Also test explicit cooldown clearing on switch_account job (e.g. if cooldown WAS set on slot_1)
        future_cd = time.time() + 3600.0
        with self.bridge._lock:
            self.bridge._slots["slot_1"]["cooldown_until"] = future_cd
            self.bridge._slots["slot_1"]["last_error"] = "insufficient credits"
        flow_browser_launcher.update_slot_metadata(
            "slot_1",
            data_root=self.data_root,
            cooldown_until=future_cd,
            last_error="insufficient credits",
        )
        self.assertNotIn("slot_1", self.bridge.healthy_slots())

        # switch_account via record_result(ok=True) -> clears cooldown_until and quota last_error
        sw_jid = self.bridge.push_job(
            {
                "job_type": "switch_account",
                "target_slot_id": "slot_1",
                "target_authuser_index": 1,
                "timeout_sec": 15.0,
            }
        )
        with self.bridge._lock:
            # Simulate slot popping switch_account (cooldown cleared or popped via bridge)
            self.bridge._slots["slot_1"]["cooldown_until"] = 0.0
        _, _, hb_sw = _http_json(
            f"{base}/api/flow/heartbeat",
            method="POST",
            headers=hdrs,
            payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/0"},
        )
        self.assertIsNotNone(hb_sw.get("job"))
        self.assertEqual(hb_sw["job"]["job_id"], sw_jid)
        with self.bridge._lock:
            self.bridge._slots["slot_1"]["cooldown_until"] = future_cd
        c_sw, _, sw_body = _http_json(
            f"{base}/api/flow/result",
            method="POST",
            headers=hdrs,
            payload={
                "job_id": sw_jid,
                "slot_id": "slot_1",
                "ok": True,
                "status": "ok",
                "active_authuser_index": 1,
            },
        )
        self.assertEqual(c_sw, 200)
        self.assertEqual(sw_body["active_authuser_index"], 1)
        self.assertIn("slot_1", self.bridge.healthy_slots())
        self.assertEqual(self.bridge._slots["slot_1"]["cooldown_until"], 0.0)
        reg_after_sw = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg_after_sw["slots"]["slot_1"]["cooldown_until"], 0.0)
        self.assertEqual(reg_after_sw["slots"]["slot_1"]["last_error"], "")

        # 4. Subsequent generate job succeeds on slot_1:u1
        out_u1 = self.data_root / "u1_success.mp4"
        fake_mp4 = b"\x00\x00\x00\x18ftypmp42INTRA_SLOT_U1_OK"
        stop_u1 = threading.Event()

        def worker_u1_ok() -> None:
            while not stop_u1.is_set():
                _, _, hb = _http_json(
                    f"{base}/api/flow/heartbeat",
                    method="POST",
                    headers=hdrs,
                    payload={"slot_id": "slot_1", "tab_url": "https://flow.google.com/u/1"},
                )
                if hb.get("job"):
                    j = hb["job"]
                    _http_json(
                        f"{base}/api/flow/result",
                        method="POST",
                        headers=hdrs,
                        payload={
                            "job_id": j["job_id"],
                            "slot_id": "slot_1",
                            "account_id": "slot_1:u1",
                            "active_authuser_index": 1,
                            "ok": True,
                            "video_b64": base64.b64encode(fake_mp4).decode("ascii"),
                        },
                    )
                    break
                time.sleep(0.02)

        t1 = threading.Thread(target=worker_u1_ok, daemon=True)
        t1.start()
        try:
            res_u1 = submit_flow_video_job(
                "hero draws sword",
                timeout_sec=8.0,
                out_path=out_u1,
                bridge=self.bridge,
                data_root=self.data_root,
                account_id="slot_1:u1",
                authuser_index=1,
                target_slot_id="slot_1",
                ledger=ledger,
            )
        finally:
            stop_u1.set()
            t1.join(timeout=2.0)

        self.assertEqual(res_u1, out_u1)
        self.assertEqual(out_u1.read_bytes(), fake_mp4)

        # 5. record_heartbeat clears cooldown ONLY when switching to a non-exhausted index
        ledger.register_account("slot_1", 2, tier="free", remaining_credits=0, watermark_forced=True)
        ledger.mark_account_exhausted("slot_1:u2", "out of credits", cooldown_sec=3600.0)
        with self.bridge._lock:
            self.bridge._slots["slot_1"]["cooldown_until"] = future_cd
            self.bridge._slots["slot_1"]["last_error"] = "out of credits"
            self.bridge._slots["slot_1"]["active_authuser_index"] = 0
        flow_browser_launcher.update_slot_metadata(
            "slot_1",
            data_root=self.data_root,
            cooldown_until=future_cd,
            last_error="out of credits",
            active_authuser_index=0,
        )
        # Moving to exhausted u2 must NOT clear cooldown
        self.bridge.record_heartbeat("slot_1", tab_url="https://flow.google.com/u/2")
        self.assertNotIn("slot_1", self.bridge.healthy_slots())
        # Moving to eligible u1 MUST clear cooldown and quota last_error
        self.bridge.record_heartbeat("slot_1", tab_url="https://flow.google.com/u/1")
        self.assertIn("slot_1", self.bridge.healthy_slots())
        self.assertEqual(self.bridge._slots["slot_1"]["cooldown_until"], 0.0)
        self.assertEqual(self.bridge._slots["slot_1"]["last_error"], "")
        reg_hb = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg_hb["slots"]["slot_1"]["cooldown_until"], 0.0)
        self.assertEqual(reg_hb["slots"]["slot_1"]["last_error"], "")

        # 6. switch_slot_account clears cooldown_until & quota last_error in bridge and slots_registry.json
        with self.bridge._lock:
            self.bridge._slots["slot_1"]["cooldown_until"] = future_cd
            self.bridge._slots["slot_1"]["last_error"] = "quota_exhausted"
            self.bridge._slots["slot_1"]["active_authuser_index"] = 0
        flow_browser_launcher.update_slot_metadata(
            "slot_1",
            data_root=self.data_root,
            cooldown_until=future_cd,
            last_error="quota_exhausted",
            active_authuser_index=0,
        )
        with mock.patch(
            "making_movie.flow_cdp_driver.switch_account_via_cdp",
            return_value={"ok": True, "active_authuser_index": 1, "url": "https://flow.google.com/u/1"},
        ):
            sw_cdp_res = flow_browser_launcher.switch_slot_account(
                "slot_1",
                1,
                data_root=self.data_root,
                bridge=self.bridge,
            )
        self.assertTrue(sw_cdp_res["ok"])
        self.assertIn("slot_1", self.bridge.healthy_slots())
        self.assertEqual(self.bridge._slots["slot_1"]["cooldown_until"], 0.0)
        self.assertEqual(self.bridge._slots["slot_1"]["last_error"], "")
        reg_cdp = flow_browser_launcher.load_slots_registry(self.data_root)
        self.assertEqual(reg_cdp["slots"]["slot_1"]["cooldown_until"], 0.0)
        self.assertEqual(reg_cdp["slots"]["slot_1"]["last_error"], "")
        self.assertEqual(reg_cdp["slots"]["slot_1"]["active_authuser_index"], 1)

    def test_addon_js_account_switching_and_telemetry_syntax(self) -> None:
        fc_src = (ADDON_DIR / "flow_content.js").read_text(encoding="utf-8")
        bg_src = (ADDON_DIR / "background.js").read_text(encoding="utf-8")
        self.assertIn("switch_account", fc_src)
        self.assertIn("Visible watermarking", fc_src.replace("visible watermarking", "Visible watermarking"))
        self.assertIn("active_authuser_index", fc_src)
        self.assertIn("credits_remaining", fc_src)
        self.assertNotIn(r"|\bultra\b", fc_src)
        self.assertNotIn(r"/\bfree\b/", fc_src)
        self.assertIn("zeroRedirectResolved", fc_src)
        self.assertIn("mm_pending_switch", bg_src)
        self.assertIn("mm_navigate_tab", bg_src)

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
                self.assertEqual(proc.returncode, 0, msg=proc.stderr)


if __name__ == "__main__":
    unittest.main()
