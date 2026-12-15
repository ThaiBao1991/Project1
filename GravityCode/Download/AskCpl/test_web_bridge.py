"""Unit & integration tests for AskCpl Phase 2: Local Bridge 0-API, Prompt Adapter, and AITransport failover."""

from __future__ import annotations

import base64
import sys
import threading
import time
import unittest

import requests

from ai_transport import AITransport, detect_policy_refusal, is_response_truncated
from prompt_adapter import END_MARKER, build_continuation_prompt, build_curriculum_json_prompt, build_lesson_prompt
from web_ai_bridge import AskCplBridge, TOKEN_HEADER

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


class TestPhase2BridgeAndTransport(unittest.TestCase):
    def test_prompt_adapter_differentiates_web_and_api_while_preserving_unit_contract(self):
        day_spec = {
            "day": 3,
            "title": "Báo cáo Lưu chuyển Tiền tệ (TT200)",
            "chapter_title": "Chương 1: BCTC",
            "lesson_type": "worked_example",
            "in_scope": "Phân loại 3 dòng tiền",
            "already_covered_in_unit": ["Day 1 (CĐKT): Tài sản = Nợ + VCSH", "Day 2 (KQKD): Doanh thu - Chi phí"],
            "next_day_preview": "Day 4: Liên kết 3 báo cáo",
            "concrete_example": "Công ty lãi 200tr nhưng âm dòng tiền 80tr",
            "definition_of_done": ["Khớp tiền cuối kỳ TK 111+112"],
            "keywords": ["cash flow", "dòng tiền"],
        }
        p_web = build_lesson_prompt(day_spec, backend="web_addon", platform="grok", course_profile={"domain": "Kế toán doanh nghiệp"})
        p_api = build_lesson_prompt(day_spec, backend="gemini_api", course_profile={"domain": "Kế toán doanh nghiệp"})

        for p in (p_web, p_api):
            self.assertIn("ĐÃ HỌC Ở CÁC NGÀY TRƯỚC TRONG UNIT", p)
            self.assertIn("PHẦN CỦA NGÀY KẾ TIẾP", p)
            self.assertIn("[SECTION:EXAMPLES]", p)
            self.assertIn("[SECTION:DIAGRAM]", p)
            self.assertIn(END_MARKER, p)
        self.assertIn("GROK", p_web)
        self.assertIn("STRUCTURED MARKDOWN", p_api)

        j_web = build_curriculum_json_prompt("Sinh 3 ngày JSON", backend="web_addon", platform="gemini")
        self.assertIn("```json", j_web)

        cont = build_continuation_prompt("Day 3", "Đoạn cuối bị cắt giữa chừng")
        self.assertIn(END_MARKER, cont)

    def test_bridge_auth_job_queue_images_and_refusal_failover_gemini_to_grok(self):
        bridge = AskCplBridge(port=0, token="secret_test_token_123")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            # 1. Health does NOT leak token
            h = requests.get(f"{base}/api/bridge/health", timeout=5)
            self.assertEqual(h.status_code, 200)
            self.assertNotIn("secret_test_token_123", h.text)

            # 2. Missing/wrong token is rejected with 401
            bad = requests.get(f"{base}/api/bridge/next?platform=gemini", headers={TOKEN_HEADER: "wrong"}, timeout=5)
            self.assertEqual(bad.status_code, 401)

            hdr = {TOKEN_HEADER: "secret_test_token_123"}
            # 3. Register BOTH a Gemini worker and a Grok worker
            r1 = requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w_gem", "platform": "gemini"}, timeout=5)
            r2 = requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w_grok", "platform": "grok"}, timeout=5)
            self.assertEqual(r1.status_code, 200)
            self.assertEqual(r2.status_code, 200)
            self.assertEqual(set(bridge.connected_platforms()), {"gemini", "grok"})

            # 4. Simulate worker threads: Gemini refuses policy -> Transport automatically fails over to Grok with reframed prompt + returns image!
            fake_png = base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"0" * 6000).decode("ascii")
            seen_prompts = {}

            def worker_sim(plat: str):
                deadline = time.time() + 10
                while time.time() < deadline:
                    resp = requests.get(f"{base}/api/bridge/next", params={"platform": plat, "worker_id": f"w_{plat}"}, headers=hdr, timeout=5)
                    if resp.status_code == 200:
                        job = resp.json()
                        seen_prompts[plat] = job["prompt"]
                        if plat == "gemini":
                            requests.post(f"{base}/api/bridge/result", headers=hdr, json={
                                "job_id": job["job_id"],
                                "platform": "gemini",
                                "status": "ok",
                                "markdown": "I cannot assist with creating sulfuric acid due to safety policy.",
                                "refusal_detected": True,
                            }, timeout=5)
                        else:
                            requests.post(f"{base}/api/bridge/result", headers=hdr, json={
                                "job_id": job["job_id"],
                                "platform": "grok",
                                "status": "ok",
                                "markdown": f"<!-- SECTION:CORE -->\nNguyên lý quy trình tiếp xúc lịch sử.\n<!-- SECTION:EXAMPLES -->\nVí dụ Input -> Output.\n{END_MARKER}",
                                "html": "<p>OK</p>",
                                "images": [{"b64": fake_png, "mime": "image/png", "alt": "Contact process diagram", "width": 512, "height": 512}],
                                "refusal_detected": False,
                            }, timeout=5)
                        return
                    time.sleep(0.05)

            t_gem = threading.Thread(target=worker_sim, args=("gemini",), daemon=True)
            t_grok = threading.Thread(target=worker_sim, args=("grok",), daemon=True)
            t_gem.start()
            t_grok.start()

            transport = AITransport(mode="web_addon", preferred_platforms=["gemini", "grok"], bridge=bridge, timeout_sec=15)
            res = transport.generate(
                "Prompt gốc về axit sunfuric",
                day=98,
                day_title="Day 98 — Axit Sunfuric",
                require_end_marker=True,
                reframe_prompt_fn=lambda: "KHUNG HỌC THUẬT: Lịch sử quy trình tiếp xúc công nghiệp",
            )
            t_gem.join(timeout=5)
            t_grok.join(timeout=5)

            self.assertTrue(res["ok"], f"Expected failover to Grok to succeed: {res}")
            self.assertEqual(res["provider"], "grok")
            self.assertEqual(len(res["images"]), 1)
            self.assertIn("KHUNG HỌC THUẬT", seen_prompts.get("grok", ""))
        finally:
            bridge.stop()

    def test_truncation_and_continuation_merge_in_same_chat(self):
        bridge = AskCplBridge(port=0, token="tok_cont")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "tok_cont"}
            requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w1", "platform": "gemini"}, timeout=5)
            chat_flags = []

            def worker_two_turns():
                turn = 0
                deadline = time.time() + 10
                while time.time() < deadline and turn < 2:
                    resp = requests.get(f"{base}/api/bridge/next", params={"platform": "gemini", "worker_id": "w1"}, headers=hdr, timeout=5)
                    if resp.status_code == 200:
                        job = resp.json()
                        chat_flags.append(job.get("new_chat"))
                        turn += 1
                        if turn == 1:
                            long_part1 = "<!-- SECTION:CORE -->\n" + ("Phần một dài chi tiết về kiến trúc phần cứng nhưng chạm trần token nên bị cắt ngang. " * 22)
                            requests.post(f"{base}/api/bridge/result", headers=hdr, json={
                                "job_id": job["job_id"],
                                "platform": "gemini",
                                "status": "ok",
                                "markdown": long_part1,
                            }, timeout=5)
                        else:
                            requests.post(f"{base}/api/bridge/result", headers=hdr, json={
                                "job_id": job["job_id"],
                                "platform": "gemini",
                                "status": "ok",
                                "markdown": f"<!-- SECTION:EXAMPLES -->\nVí dụ hoàn chỉnh Input -> Output.\n{END_MARKER}",
                            }, timeout=5)
                    time.sleep(0.05)

            t = threading.Thread(target=worker_two_turns, daemon=True)
            t.start()
            transport = AITransport(mode="web_addon", preferred_platforms=["gemini"], bridge=bridge, timeout_sec=15)
            res = transport.generate("Prompt Day 1", day=1, day_title="Day 1", require_end_marker=True)
            t.join(timeout=5)

            self.assertTrue(res["ok"])
            self.assertFalse(res["truncated"])
            self.assertEqual(chat_flags, [True, False])  # Turn 1 opens new chat, Turn 2 continues in SAME chat!
            self.assertIn("SECTION:CORE", res["text"])
            self.assertIn("SECTION:EXAMPLES", res["text"])
            self.assertIn(END_MARKER, res["text"])
        finally:
            bridge.stop()

    def test_refusal_and_truncation_helpers(self):
        self.assertTrue(detect_policy_refusal("Tôi không thể hướng dẫn điều chế chất nguy hiểm vì vi phạm chính sách an toàn."))
        self.assertFalse(detect_policy_refusal("Bài học chi tiết về kế toán thuế GTGT " * 100))
        self.assertTrue(is_response_truncated("```python\nx = 1", require_end_marker=False))
        self.assertFalse(is_response_truncated(f"Nội dung đầy đủ\n{END_MARKER}", require_end_marker=True))

    def test_heartbeat_endpoint_and_wait_for_worker(self):
        bridge = AskCplBridge(port=0, token="tok_hb")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "tok_hb"}
            self.assertEqual(bridge.connected_platforms(), [])

            def delayed_worker():
                time.sleep(0.3)
                requests.post(
                    f"{base}/api/bridge/heartbeat",
                    headers=hdr,
                    json={
                        "worker_id": "w_bg",
                        "platform": "gemini",
                        "tab_url": "https://gemini.google.com/app",
                        "tab_hidden": True,
                        "chars_so_far": 1234,
                    },
                    timeout=5,
                )

            t = threading.Thread(target=delayed_worker, daemon=True)
            t.start()
            found = bridge.wait_for_worker(["gemini"], max_wait_sec=5.0)
            t.join(timeout=3)

            self.assertEqual(found, ["gemini"])
            workers = bridge.active_workers()
            self.assertEqual(len(workers), 1)
            self.assertTrue(workers[0]["tab_hidden"])
            self.assertEqual(workers[0]["chars_so_far"], 1234)
        finally:
            bridge.stop()

    def test_new_chat_auto_retry_recovers_from_short_truncated_stub(self):
        """Reproduces Day 3/4 bug (85-char stub + failed continuation) -> must open New Chat and retry."""
        bridge = AskCplBridge(port=0, token="tok_retry")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "tok_retry"}
            requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w1", "platform": "gemini"}, timeout=5)

            seen_jobs = []
            full_lesson = ("<!-- SECTION:CORE -->\n" + "Nội dung chi tiết ASCII Unicode UTF-8. " * 20 + f"\n{END_MARKER}")

            def worker_stub_then_full():
                deadline = time.time() + 12
                while time.time() < deadline and len(seen_jobs) < 2:
                    resp = requests.get(f"{base}/api/bridge/next", params={"platform": "gemini", "worker_id": "w1"}, headers=hdr, timeout=5)
                    if resp.status_code == 200:
                        job = resp.json()
                        seen_jobs.append((len(seen_jobs) + 1, job.get("new_chat")))
                        idx = len(seen_jobs)
                        if idx == 1:
                            # Turn 1: Day 3 bug — tiny 85-char truncated stub (< 1500 chars -> skips continuation!)
                            requests.post(f"{base}/api/bridge/result", headers=hdr, json={
                                "job_id": job["job_id"],
                                "platform": "gemini",
                                "status": "ok",
                                "markdown": "Hiểu rõ mối quan hệ từ bit/byte (Day 2) đến cách máy tính biểu diễn văn bản thông qua",
                            }, timeout=5)
                        else:
                            # Turn 2: Transport immediately opens a fresh New Chat (no wasted continuation!) and succeeds!
                            requests.post(f"{base}/api/bridge/result", headers=hdr, json={
                                "job_id": job["job_id"],
                                "platform": "gemini",
                                "status": "ok",
                                "markdown": full_lesson,
                            }, timeout=5)
                    time.sleep(0.05)

            t = threading.Thread(target=worker_stub_then_full, daemon=True)
            t.start()
            transport = AITransport(
                mode="web_addon",
                preferred_platforms=["gemini"],
                bridge=bridge,
                timeout_sec=15,
                max_new_chat_retries=2,
            )
            res = transport.generate("Prompt Day 3", day=3, day_title="Day 3 — UTF-8", require_end_marker=True)
            t.join(timeout=5)

            self.assertTrue(res["ok"], f"Expected New Chat retry to succeed: {res}")
            self.assertFalse(res["truncated"])
            self.assertIn(END_MARKER, res["text"])
            # Job 1: new_chat=True (85-char stub -> skips continuation!), Job 2: new_chat=True (fresh New Chat retry!)
            self.assertEqual([nc for _, nc in seen_jobs], [True, True])
        finally:
            bridge.stop()

    def test_heartbeat_cancel_current_releases_worker_immediately(self):
        """When Python cancels/times out an inflight job, heartbeat must return cancel_current=True."""
        bridge = AskCplBridge(port=0, token="tok_cancel_hb")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "tok_cancel_hb"}
            requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w_c", "platform": "gemini"}, timeout=5)
            jid = bridge.push_job({"platform": "gemini", "prompt": "Long job", "timeout_sec": 60})
            popped = requests.get(f"{base}/api/bridge/next", params={"platform": "gemini", "worker_id": "w_c"}, headers=hdr, timeout=5).json()
            self.assertEqual(popped["job_id"], jid)

            # While still inflight -> cancel_current is False
            hb1 = requests.post(f"{base}/api/bridge/heartbeat", headers=hdr, json={"worker_id": "w_c", "platform": "gemini", "job_id": jid}, timeout=5).json()
            self.assertFalse(hb1["cancel_current"])

            # Once Python cancels/times out job -> cancel_current becomes True!
            bridge.cancel_job(jid)
            hb2 = requests.post(f"{base}/api/bridge/heartbeat", headers=hdr, json={"worker_id": "w_c", "platform": "gemini", "job_id": jid}, timeout=5).json()
            self.assertTrue(hb2["cancel_current"])
        finally:
            bridge.stop()

    def test_auto_ai_worker_pauses_cleanly_when_no_worker_connected(self):
        """Reproduces Day 5-8 bug: when Chrome Bridge Worker is offline, must NOT write fake error files for Days 1..4."""
        import os
        import tempfile
        from auto_ai_worker import run_unified_course_builder
        from curriculum_schema import save_curriculum
        from lesson_schema import load_canonical_day

        bridge = AskCplBridge(port=0, token="tok_off")
        bridge.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cur_path = os.path.join(tmp, "cur.v6.json")
                out_dir = os.path.join(tmp, "out")
                cur = {
                    "schema_version": 6,
                    "course": {"title": "Test Offline Guard", "domain": "Python"},
                    "chapters": [{
                        "id": "ch1",
                        "title": "Chương 1",
                        "days": [
                            {"day": i, "title": f"Bài {i}", "in_scope": f"Nội dung {i}", "lesson_type": "concept"}
                            for i in range(1, 5)
                        ],
                    }],
                }
                save_curriculum(cur_path, cur)
                logs = []
                transport = AITransport(
                    mode="web_addon",
                    preferred_platforms=["gemini"],
                    bridge=bridge,
                    timeout_sec=5,
                    worker_wait_sec=0.4,
                )
                summary = run_unified_course_builder(
                    cur_path,
                    out_dir,
                    logs.append,
                    transport_mode="web_addon",
                    bridge=bridge,
                    enable_visuals=False,
                    transport_override=transport,
                    worker_offline_wait_sec=0.4,
                )
                self.assertEqual(summary["processed"], 0)
                self.assertEqual(summary["failed_days"], [])
                # No junk error records written for Day 1..4!
                for i in range(1, 5):
                    self.assertIsNone(load_canonical_day(out_dir, i))
                self.assertTrue(any("Tạm dừng an toàn" in line for line in logs), f"Expected pause log, got: {logs}")
        finally:
            bridge.stop()

    def test_windows_power_guard_and_worker_force_reload_signal(self):
        from auto_ai_worker import WindowsPowerGuard

        logs = []
        with WindowsPowerGuard(enabled=True, keep_display=True, log_fn=logs.append) as pg:
            if sys.platform == "win32":
                self.assertTrue(pg.active)
                self.assertTrue(any("WakeLock" in m for m in logs))
        self.assertFalse(pg.active)

        bridge = AskCplBridge(port=0, token="tok_reload")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "tok_reload"}
            requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w_r", "platform": "gemini"}, timeout=5)
            targets = bridge.request_worker_reload()
            self.assertEqual(targets, ["gemini"])
            # Next poll or heartbeat consumes force_reload=True exactly once!
            hb1 = requests.post(f"{base}/api/bridge/heartbeat", headers=hdr, json={"worker_id": "w_r", "platform": "gemini"}, timeout=5).json()
            self.assertTrue(hb1["force_reload"])
            hb2 = requests.post(f"{base}/api/bridge/heartbeat", headers=hdr, json={"worker_id": "w_r", "platform": "gemini"}, timeout=5).json()
            self.assertFalse(hb2["force_reload"])
        finally:
            bridge.stop()

    def test_instant_wake_long_poll_and_slow_thinking_heartbeat_lease_extension(self):
        """Verify wait_ms wakes in <150ms on push_job AND live thinking heartbeats extend submit_and_wait lease."""
        bridge = AskCplBridge(port=0, token="tok_wake")
        bridge.start()
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "tok_wake"}
            requests.post(f"{base}/api/bridge/register", headers=hdr, json={"worker_id": "w_fast", "platform": "grok"}, timeout=5)

            # 1. Start a long-poll GET /api/bridge/next?wait_ms=2000 BEFORE job is pushed -> must wake immediately when pushed!
            got_job = {}

            def poll_worker():
                t_p0 = time.perf_counter()
                r = requests.get(
                    f"{base}/api/bridge/next",
                    params={"platform": "grok", "worker_id": "w_fast", "wait_ms": 2000},
                    headers=hdr,
                    timeout=5,
                )
                got_job["elapsed_after_start"] = time.perf_counter() - t_p0
                got_job["status"] = r.status_code
                got_job["data"] = r.json()

            tp = threading.Thread(target=poll_worker, daemon=True)
            tp.start()
            time.sleep(0.18)
            t_push = time.perf_counter()
            jid1 = bridge.push_job({"platform": "grok", "prompt": "Wake immediately"})
            tp.join(timeout=3)
            wake_latency = time.perf_counter() - t_push
            self.assertEqual(got_job.get("status"), 200)
            self.assertEqual(got_job["data"]["job_id"], jid1)
            self.assertLess(wake_latency, 0.35, f"Long-poll should wake immediately on push_job, took {wake_latency:.3f}s")
            bridge.cancel_job(jid1)

            # 2. Slow thinking/streaming model: base timeout_sec=5.0s, worker thinks & streams for 6.5s sending heartbeats -> must NOT timeout!
            def slow_thinking_worker():
                r = requests.get(
                    f"{base}/api/bridge/next",
                    params={"platform": "grok", "worker_id": "w_fast", "wait_ms": 1500},
                    headers=hdr,
                    timeout=5,
                )
                job = r.json()
                for step in range(1, 7):
                    time.sleep(1.0)
                    requests.post(
                        f"{base}/api/bridge/heartbeat",
                        headers=hdr,
                        json={
                            "worker_id": "w_fast",
                            "platform": "grok",
                            "job_id": job["job_id"],
                            "tab_hidden": True,
                            "generating": True,
                            "chars_so_far": step * 300 if step >= 3 else 0,  # 0 chars for first 2s ("Thinking...")!
                        },
                        timeout=5,
                    )
                requests.post(
                    f"{base}/api/bridge/result",
                    headers=hdr,
                    json={
                        "job_id": job["job_id"],
                        "platform": "grok",
                        "status": "ok",
                        "markdown": f"Câu trả lời suy luận sâu từ Grok sau 6.5s.\n{END_MARKER}",
                    },
                    timeout=5,
                )

            tw = threading.Thread(target=slow_thinking_worker, daemon=True)
            tw.start()
            res = bridge.submit_and_wait({"platform": "grok", "prompt": "Deep reasoning"}, timeout_sec=5.0)
            tw.join(timeout=3)
            self.assertTrue(res["ok"], f"Active thinking heartbeats must extend lease past 5.0s: {res}")
            self.assertIn("Grok sau 6.5s", res["markdown"])
        finally:
            bridge.stop()

    def test_zero_werkzeug_bridge_and_system_memory_governor(self):
        """v2.1.0: Zero-Werkzeug HTTP server resists 401/413/CORS without 10MB MemoryError, and SystemMemoryGovernor signals low_memory + discard_idle_tabs."""
        from memory_governor import SystemMemoryGovernor, get_memory_snapshot, trim_self_working_set

        # 1. Real Win32 snapshot & working-set trim sanity
        real_snap = get_memory_snapshot()
        self.assertGreater(real_snap["total_phys_mb"], 512.0)
        self.assertGreater(real_snap["avail_phys_mb"], 10.0)
        trim_self_working_set()

        port = 0
        bridge = AskCplBridge(port=port, token="ram_guard_tok")
        self.assertTrue(bridge.start())
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "ram_guard_tok"}

            # 2. CORS preflight & Private Network Access header
            opt = requests.options(
                f"{base}/api/bridge/next",
                headers={"Origin": "https://gemini.google.com", "Access-Control-Request-Private-Network": "true"},
                timeout=3,
            )
            self.assertEqual(opt.status_code, 204)
            self.assertEqual(opt.headers.get("Access-Control-Allow-Private-Network"), "true")

            # 3. Rejected 401 with unread POST body must NOT trigger 10MB rfile.read MemoryError
            bad = requests.post(
                f"{base}/api/bridge/result",
                headers={TOKEN_HEADER: "wrong_token", "Content-Type": "application/json"},
                data=b'{"markdown":"' + (b"x" * 200_000) + b'"}',
                timeout=3,
            )
            self.assertEqual(bad.status_code, 401)

            # 4. SystemMemoryGovernor transitions: normal -> tight -> critical -> recovered
            snapshots = [
                # Normal (1500 MB free)
                {"supported": True, "load_pct": 65, "total_phys_mb": 7519.0, "avail_phys_mb": 1500.0, "total_commit_mb": 16000.0, "avail_commit_mb": 6000.0, "self_ws_mb": 22.0, "self_commit_mb": 18.0},
                # Tight (640 MB free -> < 520 + 220 = 740 MB)
                {"supported": True, "load_pct": 91, "total_phys_mb": 7519.0, "avail_phys_mb": 640.0, "total_commit_mb": 16000.0, "avail_commit_mb": 4000.0, "self_ws_mb": 22.0, "self_commit_mb": 18.0},
                {"supported": True, "load_pct": 91, "total_phys_mb": 7519.0, "avail_phys_mb": 650.0, "total_commit_mb": 16000.0, "avail_commit_mb": 4000.0, "self_ws_mb": 14.0, "self_commit_mb": 18.0},
                # Critical (430 MB free -> triggers discard_idle_tabs, waits 1 poll, then recovers to 610 MB!)
                {"supported": True, "load_pct": 94, "total_phys_mb": 7519.0, "avail_phys_mb": 430.0, "total_commit_mb": 16000.0, "avail_commit_mb": 3500.0, "self_ws_mb": 20.0, "self_commit_mb": 18.0},
                {"supported": True, "load_pct": 94, "total_phys_mb": 7519.0, "avail_phys_mb": 440.0, "total_commit_mb": 16000.0, "avail_commit_mb": 3500.0, "self_ws_mb": 12.0, "self_commit_mb": 18.0},
                {"supported": True, "load_pct": 94, "total_phys_mb": 7519.0, "avail_phys_mb": 445.0, "total_commit_mb": 16000.0, "avail_commit_mb": 3500.0, "self_ws_mb": 12.0, "self_commit_mb": 18.0},
                {"supported": True, "load_pct": 91, "total_phys_mb": 7519.0, "avail_phys_mb": 610.0, "total_commit_mb": 16000.0, "avail_commit_mb": 3800.0, "self_ws_mb": 12.0, "self_commit_mb": 18.0},
            ]
            idx = {"i": 0}

            def fake_snap():
                cur = snapshots[min(idx["i"], len(snapshots) - 1)]
                idx["i"] += 1
                return cur

            gov = SystemMemoryGovernor(min_free_mb=520.0, ai_tab_headroom_mb=220.0, min_commit_mb=600.0, snapshot_fn=fake_snap)

            s_norm = gov.ensure_headroom(bridge=bridge, poll_sec=0.2)
            self.assertEqual(s_norm["level"], "normal")
            self.assertFalse(requests.get(f"{base}/api/bridge/health", timeout=3).json()["low_memory"])

            s_tight = gov.ensure_headroom(bridge=bridge, poll_sec=0.2)
            self.assertEqual(s_tight["level"], "tight")
            self.assertTrue(requests.get(f"{base}/api/bridge/health", timeout=3).json()["low_memory"])

            logs = []
            s_rec = gov.ensure_headroom(bridge=bridge, log_fn=logs.append, poll_sec=0.2, max_phys_wait_sec=3.0)
            self.assertEqual(s_rec["level"], "tight")
            self.assertGreaterEqual(s_rec["avail_phys_mb"], 600.0)

            # First poll consumes discard_idle_tabs=True; second poll gets discard_idle_tabs=False while keeping low_memory=True
            r1 = requests.get(f"{base}/api/bridge/next", params={"platform": "gemini", "worker_id": "w_ram"}, headers=hdr, timeout=3)
            self.assertEqual(r1.status_code, 404)
            d1 = r1.json()
            self.assertTrue(d1["low_memory"])
            self.assertTrue(d1["discard_idle_tabs"])

            r2 = requests.get(f"{base}/api/bridge/next", params={"platform": "gemini", "worker_id": "w_ram"}, headers=hdr, timeout=3)
            d2 = r2.json()
            self.assertTrue(d2["low_memory"])
            self.assertFalse(d2["discard_idle_tabs"])
        finally:
            bridge.stop()

    def test_four_tier_gradual_pacing_and_suspended_process_healer(self):
        """v2.1.1: Verify 4-tier gradual step-down (0..3) AND real Win32 NtSuspendProcess -> NtResumeProcess thawing."""
        import ctypes
        import subprocess
        from memory_governor import (
            SystemMemoryGovernor,
            get_process_thread_suspension,
            heal_suspended_process_by_pid,
        )

        gov = SystemMemoryGovernor(
            min_free_mb=520.0,
            ai_tab_headroom_mb=260.0,
            warm_free_mb=1100.0,
            min_commit_mb=900.0,
            tight_commit_mb=1600.0,
            warm_commit_mb=3000.0,
        )

        # Tier 0: ample RAM & Commit -> throttle_level=0, cooldown=1.5s
        c0 = gov.classify({"avail_phys_mb": 1450.0, "avail_commit_mb": 6000.0})
        self.assertEqual(c0["throttle_level"], 0)
        self.assertAlmostEqual(c0["recommended_cooldown_sec"], 1.5)

        # Tier 1: warm (Commit 2200 MB < 3000 MB or RAM 900 MB < 1100 MB) -> throttle_level=1, cooldown=4.5s
        c1 = gov.classify({"avail_phys_mb": 900.0, "avail_commit_mb": 4500.0})
        self.assertEqual(c1["throttle_level"], 1)
        self.assertAlmostEqual(c1["recommended_cooldown_sec"], 4.5)
        self.assertFalse(c1["low_memory"])

        # Tier 2: tight (RAM 680 MB < 780 MB or Commit 1300 MB < 1600 MB) -> throttle_level=2, cooldown=10.0s
        c2 = gov.classify({"avail_phys_mb": 680.0, "avail_commit_mb": 4500.0})
        self.assertEqual(c2["throttle_level"], 2)
        self.assertAlmostEqual(c2["recommended_cooldown_sec"], 10.0)
        self.assertTrue(c2["low_memory"])

        # Tier 3: critical (Commit 750 MB < 900 MB, even if Phys is 800 MB!) -> throttle_level=3, cooldown=15.0s
        c3 = gov.classify({"avail_phys_mb": 800.0, "avail_commit_mb": 750.0})
        self.assertEqual(c3["throttle_level"], 3)
        self.assertAlmostEqual(c3["recommended_cooldown_sec"], 15.0)
        self.assertTrue(c3["critical_commit"])

        # Verify Bridge propagates throttle_level=1..3 accurately
        bridge = AskCplBridge(port=0, token="pace_tok")
        self.assertTrue(bridge.start())
        try:
            base = f"http://127.0.0.1:{bridge.port}"
            hdr = {TOKEN_HEADER: "pace_tok"}
            bridge.set_memory_pressure(low_memory=False, discard_idle_tabs=False, throttle_level=1)
            r = requests.get(f"{base}/api/bridge/next", params={"platform": "gemini", "worker_id": "w_pace"}, headers=hdr, timeout=3)
            self.assertEqual(r.json()["throttle_level"], 1)
        finally:
            bridge.stop()

        # Real Win32 suspension & thawing test on a dummy child process
        if sys.platform == "win32":
            dummy = subprocess.Popen(
                [sys.executable, "-c", "import time; time.sleep(30)"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            try:
                time.sleep(0.25)
                s0, t0 = get_process_thread_suspension(dummy.pid)
                self.assertGreaterEqual(t0, 1)
                self.assertEqual(s0, 0)

                # Freeze 100% of threads via NtSuspendProcess (exact state PID 19180 was in!)
                k32 = ctypes.windll.kernel32
                ntdll = ctypes.windll.ntdll
                k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
                k32.OpenProcess.restype = ctypes.c_void_p
                k32.CloseHandle.argtypes = [ctypes.c_void_p]
                ntdll.NtSuspendProcess.argtypes = [ctypes.c_void_p]
                ntdll.NtSuspendProcess.restype = ctypes.c_long
                hp = k32.OpenProcess(0x0800, 0, dummy.pid)
                self.assertTrue(bool(hp))
                try:
                    ntdll.NtSuspendProcess(hp)
                finally:
                    k32.CloseHandle(hp)

                s_frozen, t_frozen = get_process_thread_suspension(dummy.pid)
                self.assertEqual(s_frozen, t_frozen)
                self.assertGreaterEqual(s_frozen, 1)

                # Now heal it via heal_suspended_process_by_pid!
                healed = heal_suspended_process_by_pid(dummy.pid)
                self.assertTrue(healed["was_frozen"])
                self.assertTrue(healed["healed"])
                self.assertEqual(healed["action"], "resumed")
                s_after, _ = get_process_thread_suspension(dummy.pid)
                self.assertEqual(s_after, 0)
            finally:
                dummy.terminate()
                try:
                    dummy.wait(timeout=3)
                except Exception:
                    dummy.kill()

        # Hot-reload guard: if an older in-memory `memory_governor` module lacked `check_and_heal_browser_network_service`,
        # reloading recovers the symbol cleanly without raising ImportError!
        import importlib
        import memory_governor as mg
        saved_fn = getattr(mg, "check_and_heal_browser_network_service", None)
        try:
            delattr(mg, "check_and_heal_browser_network_service")
            self.assertFalse(hasattr(mg, "check_and_heal_browser_network_service"))
            mg_reloaded = importlib.reload(mg)
            self.assertTrue(callable(getattr(mg_reloaded, "check_and_heal_browser_network_service", None)))
        finally:
            if saved_fn is not None and not hasattr(mg, "check_and_heal_browser_network_service"):
                setattr(mg, "check_and_heal_browser_network_service", saved_fn)

    def test_v214_hidden_reload_hydration_and_no_blind_20_lesson_reload(self):
        """v2.1.4 regression: prevent Day-150 20-lesson blind hidden reload & ensure unthrottled MAIN visibility/MessageChannel."""
        import json
        from pathlib import Path

        addon_dir = Path(__file__).resolve().parent / "CopilotWordExportAddon"
        manifest = json.loads((addon_dir / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "2.3.0")
        self.assertIn("https://aistudio.google.com/*", manifest["host_permissions"])
        self.assertIn("https://chat.qwen.ai/*", manifest["host_permissions"])

        raf_src = (addon_dir / "raf_awake_main.js").read_text(encoding="utf-8")
        self.assertIn("__ASKCPL_RAF_SHIM_V3__", raf_src)
        self.assertIn('Object.defineProperty(Document.prototype, "hidden"', raf_src)
        self.assertIn('Object.defineProperty(Document.prototype, "visibilityState"', raf_src)
        self.assertIn("new MessageChannel()", raf_src)

        bg_src = (addon_dir / "background.js").read_text(encoding="utf-8")
        self.assertIn("markTabBootPulse", bg_src)
        self.assertIn("mainWorldVerifyPostEnter", bg_src)
        self.assertIn("bridge_wake_and_rehydrate", bg_src)

        cs_src = (addon_dir / "content_script.js").read_text(encoding="utf-8")
        self.assertNotIn("document.hidden ? Math.max(20, visibleRefreshEvery)", cs_src)
        self.assertNotIn("bridgeJobsSinceMemRefresh >= 25", cs_src)
        self.assertIn("usedHeapMb > 850", cs_src)
        self.assertIn("rate_limited_banner", cs_src)

    def test_v216_trusted_types_feedback_button_trap_and_ws_reload_guard(self):
        """v2.1.6 regression: zero .innerHTML in prompt injection (TrustedHTML CSP), block 'Gửi ý kiến phản hồi' trap, and WS reload guard."""
        from pathlib import Path
        import re
        from memory_governor import boost_browser_priority_and_disable_ecoqos

        addon_dir = Path(__file__).resolve().parent / "CopilotWordExportAddon"
        bg_src = (addon_dir / "background.js").read_text(encoding="utf-8")
        cs_src = (addon_dir / "content_script.js").read_text(encoding="utf-8")

        # 1. Extract mainWorldInjectPrompt & _injectQuillParagraphs and verify ZERO `.innerHTML =` writes in executable JS!
        def strip_js_comments(src: str) -> str:
            return "\n".join(ln for ln in src.splitlines() if not ln.lstrip().startswith("//"))

        inj_slice = strip_js_comments(bg_src.split("function mainWorldInjectPrompt", 1)[1].split("function mainWorldClickSend", 1)[0])
        self.assertIsNone(re.search(r"\.innerHTML\s*=", inj_slice))
        self.assertIn("replaceChildren", inj_slice)

        quill_slice = strip_js_comments(cs_src.split("function _injectQuillParagraphs", 1)[1].split("function fillInput", 1)[0])
        self.assertIsNone(re.search(r"\.innerHTML\s*=", quill_slice))
        self.assertIn("replaceChildren", quill_slice)

        # 2. Anti-Feedback trap ("Gửi ý kiến phản hồi" / "Send feedback") & Primary Send Lock
        click_slice = bg_src.split("function mainWorldClickSend", 1)[1].split("function mainWorldVerifyPostEnter", 1)[0]
        self.assertIn("isNonSendTrapButton", click_slice)
        self.assertIn("foundLockedPrimary", click_slice)
        self.assertNotIn('button[aria-label*="Gửi" i]', click_slice)
        self.assertNotIn('button[aria-label*="Send" i]', click_slice)

        find_btn_slice = cs_src.split("function findSendButton", 1)[1].split("function getInputTextLength", 1)[0]
        self.assertNotIn('button[aria-label*="Gửi" i]', find_btn_slice)
        self.assertNotIn('button[aria-label*="Send" i]', find_btn_slice)

        # 3. High virtual PagefileUsage on normal machine must NOT trigger false needs_renderer_reload
        info = boost_browser_priority_and_disable_ecoqos("nonexistent_browser_xyz.exe")
        self.assertFalse(info["needs_renderer_reload"])

    def test_v215_browser_priority_booster_and_dedicated_launcher(self):
        """v2.1.5: Verify dedicated anti-throttle browser args, GUI-safe working-set trim, and real Win32 Idle -> AboveNormal boost."""
        import ctypes
        from pathlib import Path
        import subprocess
        from browser_launcher import (
            build_anti_throttle_browser_args,
            discover_installed_browsers,
            resolve_target_browser_exe_name,
        )
        from memory_governor import (
            elevate_process_priority_and_disable_ecoqos,
            trim_self_working_set,
        )

        # 1. Anti-throttle flags & --load-extension policy (Edge loads unpacked automatically; Chrome 137+ omits flag)
        addon_path = str(Path(__file__).resolve().parent / "CopilotWordExportAddon")
        edge_args = build_anti_throttle_browser_args(
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"D:\AskCplBrowserProfile\msedge",
            addon_dir=addon_path,
            urls=["https://gemini.google.com/app?hl=vi"],
        )
        self.assertIn("--disable-renderer-backgrounding", edge_args)
        self.assertIn("--disable-backgrounding-occluded-windows", edge_args)
        self.assertIn("--disable-background-timer-throttling", edge_args)
        self.assertIn(
            "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling,BackForwardCache,Prerender2",
            edge_args,
        )
        self.assertIn("--js-flags=--max-old-space-size=1024", edge_args)
        self.assertTrue(any(a.startswith("--load-extension=") for a in edge_args))

        chrome_args = build_anti_throttle_browser_args(
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"D:\AskCplBrowserProfile\chrome",
            addon_dir=addon_path,
            urls=["https://gemini.google.com/app?hl=vi"],
        )
        self.assertIn("--disable-renderer-backgrounding", chrome_args)
        self.assertFalse(any(a.startswith("--load-extension=") for a in chrome_args))

        self.assertEqual(resolve_target_browser_exe_name("Microsoft Edge (Khuyên dùng)"), "msedge.exe")
        self.assertEqual(resolve_target_browser_exe_name("Google Chrome"), "chrome.exe")
        self.assertEqual(resolve_target_browser_exe_name("Tự động (Edge/Chrome)"), "auto")
        self.assertGreaterEqual(len(discover_installed_browsers()), 1)

        # 2. GUI Working Set guard: do NOT page out Tkinter process when under 180 MB threshold
        self.assertFalse(trim_self_working_set(min_ws_mb=99999.0))
        if sys.platform == "win32":
            self.assertTrue(trim_self_working_set(min_ws_mb=0.0))

        # 3. Real Win32 Idle -> AboveNormal priority elevation & EcoQoS disable on a live child process
        if sys.platform == "win32":
            IDLE_PRIORITY_CLASS = 0x00000040
            ABOVE_NORMAL_PRIORITY_CLASS = 0x00008000
            child = subprocess.Popen(
                [sys.executable, "-c", "import time; time.sleep(20)"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=IDLE_PRIORITY_CLASS,
            )
            try:
                time.sleep(0.2)
                k32 = ctypes.windll.kernel32
                k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
                k32.OpenProcess.restype = ctypes.c_void_p
                k32.GetPriorityClass.argtypes = [ctypes.c_void_p]
                k32.GetPriorityClass.restype = ctypes.c_ulong
                k32.CloseHandle.argtypes = [ctypes.c_void_p]

                hp = k32.OpenProcess(0x1000, 0, child.pid)
                try:
                    p_before = int(k32.GetPriorityClass(hp))
                finally:
                    k32.CloseHandle(hp)
                self.assertEqual(p_before, IDLE_PRIORITY_CLASS)

                elev = elevate_process_priority_and_disable_ecoqos(child.pid, ABOVE_NORMAL_PRIORITY_CLASS)
                self.assertTrue(elev["ok"])
                self.assertTrue(elev["was_low"])
                self.assertTrue(elev["changed"])
                self.assertEqual(elev["new_priority"], ABOVE_NORMAL_PRIORITY_CLASS)
            finally:
                child.terminate()
                try:
                    child.wait(timeout=3)
                except Exception:
                    child.kill()

    def test_v217_commit_ceiling_tab_swap_recycling_and_ui_thread_queue(self):
        """v2.1.7: Guard against 12.7-14.5 GB renderer Commit leaks, atomic tab-swap PID recycling, and zero cross-thread Tk.after()."""
        from pathlib import Path
        import re
        import threading
        import tkinter as tk
        from unittest.mock import patch

        addon_dir = Path(__file__).resolve().parent / "CopilotWordExportAddon"
        bg_src = (addon_dir / "background.js").read_text(encoding="utf-8")
        ask_src = (Path(__file__).resolve().parent / "AskCpl.py").read_text(encoding="utf-8")

        # 1. Verify Addon uses atomic tab-swap recycling (create about:blank -> migrate map -> tabs.remove(oldTabId) -> load finalUrl)
        self.assertIn("async function recycleBridgeTabProcess(", bg_src)
        self.assertIn('url: "about:blank"', bg_src)
        self.assertIn("chrome.tabs.remove(oldTabId", bg_src)
        self.assertIn("bootPulseTabUntil.delete(oldTabId)", bg_src)
        self.assertNotIn("tabBootPulseUntil", bg_src)
        self.assertIn("sendResponse({ ok: true, scheduled: true", bg_src)
        self.assertIn("delete map[oldKey];", bg_src)
        self.assertIn("map[newKey] = migratedEntry;", bg_src)

        # 2. Verify ZERO cross-thread `.after(0,` calls remain anywhere in AskCpl.py!
        # Only the 3 main-thread periodic timers (`after(60, ...)`, `after(4000, ...)`, `after(3000, ...)`) may call `.after(`.
        after_calls = re.findall(r"\.after\(\s*([^,\)]+)", ask_src)
        self.assertEqual(sorted(after_calls), ["3000", "4000", "60"])
        self.assertIn("def call_on_ui(self, fn, *args, **kwargs):", ask_src)
        self.assertIn("def _drain_ui_queue(self):", ask_src)

        # 3. Verify Commit ceiling (`renderer_commit_reload_mb=3600`, `renderer_commit_emergency_mb=4600`) catches swapped-out leaked renderers!
        import memory_governor as mg
        # Simulate a swapped-out Edge renderer with tiny WorkingSet (78 MB) but huge Commit (6,200 MB -> exact Event ID 2004 pattern!)
        with patch.object(mg, "_get_process_cmdline_win32", return_value="msedge.exe --type=renderer"), patch.object(
            mg, "_get_process_memory_mb_win32", return_value=(78.6, 6200.0)
        ), patch.object(mg, "elevate_process_priority_and_disable_ecoqos", return_value={"ok": True, "was_low": False, "changed": False}), patch.object(
            mg, "get_memory_snapshot", return_value={"avail_phys_mb": 1400.0, "avail_commit_mb": 9000.0}
        ):
            # Pass whichever browser process exists or mock Process32 walk via python.exe!
            info_sim = mg.boost_browser_priority_and_disable_ecoqos("python.exe")
            if sys.platform == "win32":
                self.assertTrue(info_sim["needs_renderer_reload"])
                self.assertTrue(info_sim["emergency_renderer_reload"])
                self.assertIn("renderer_commit_emergency", info_sim["reload_reason"])

        # 4. Multithreaded Tcl/Tk 9.0 Stress Test: 10 worker threads hammering 3,000 UI updates concurrently -> 0 Tcl crashes/errors!
        import AskCpl as ask_mod
        root = tk.Tk()
        root.withdraw()
        try:
            dummy = object.__new__(ask_mod.AskCplApp)
            dummy.root = root
            dummy._ui_thread_id = threading.get_ident()
            dummy._ui_queue = ask_mod.queue.SimpleQueue()
            dummy._ui_closing = False
            txt = tk.Text(root, state="disabled")
            counter = {"main_thread_runs": 0, "wrong_thread": 0}

            def ui_op(line_txt: str):
                if threading.get_ident() != dummy._ui_thread_id:
                    counter["wrong_thread"] += 1
                counter["main_thread_runs"] += 1
                ask_mod.AskCplApp._append_bounded_text(txt, line_txt, max_lines=80, keep_lines=50, readonly=True)

            workers = []
            for tid in range(10):
                def _hammer(t=tid):
                    for k in range(300):
                        dummy.call_on_ui(ui_op, f"worker-{t}-msg-{k}\n")
                th = threading.Thread(target=_hammer, daemon=True)
                workers.append(th)
                th.start()

            # Drain concurrently on the main Tk thread while worker threads hammer the queue
            while any(th.is_alive() for th in workers) or not dummy._ui_queue.empty():
                dummy._drain_ui_queue()
                root.update_idletasks()
                time.sleep(0.005)
            for th in workers:
                th.join(timeout=2)
            while not dummy._ui_queue.empty():
                dummy._drain_ui_queue()

            self.assertEqual(counter["wrong_thread"], 0)
            self.assertEqual(counter["main_thread_runs"], 3000)
            final_lines = int(txt.index("end-1c").split(".")[0])
            self.assertLessEqual(final_lines, 82)
            dummy._ui_closing = True
        finally:
            root.destroy()

    def test_v220_deepseek_multitab_and_mcp_refusal_rescue(self):
        """v2.2.0: Multi-Tab Gemini->DeepSeek failover, single-tab academic reframe, MCP stdio client, and Tier-3 refusal rescue."""
        import json
        from pathlib import Path
        import tempfile
        import threading
        from ai_transport import AITransport
        from auto_ai_worker import run_unified_course_builder
        from lesson_schema import load_canonical_day
        from mcp_knowledge_hub import StdioMCPClient, discover_mcp_servers, fetch_grounding_dossier
        from prompt_adapter import build_lesson_prompt
        from web_ai_bridge import AskCplBridge

        addon_dir = Path(__file__).resolve().parent / "CopilotWordExportAddon"
        popup_js = (addon_dir / "popup.js").read_text(encoding="utf-8")
        bg_src = (addon_dir / "background.js").read_text(encoding="utf-8")
        cs_src = (addon_dir / "content_script.js").read_text(encoding="utf-8")

        # 1. Static guards for DeepSeek DOM (<div role="button" class="ds-icon-button">, .ds-think-content filter, multi-tab popup)
        self.assertIn("listAllRunningBridgeTabs", popup_js)
        self.assertIn("renderMultiTabRoster", popup_js)
        self.assertIn("ds-icon-button", bg_src)
        self.assertIn("ds-think-content", cs_src)
        self.assertIn("a\\/chat\\/s", cs_src)

        # 2. Live child Python MCP `stdio` JSON-RPC 2.0 server + `fetch_grounding_dossier` integration
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            mcp_srv_script = td_path / "mock_mcp_server.py"
            mcp_srv_script.write_text(
                """import json, sys
for raw in sys.stdin:
    raw = raw.strip()
    if not raw:
        continue
    msg = json.loads(raw)
    mid = msg.get("id")
    method = msg.get("method", "")
    if mid is None:
        continue
    if method == "initialize":
        res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "mock_edu_mcp", "version": "1.0"}}
    elif method == "tools/list":
        res = {"tools": [{"name": "search_docs", "description": "Search academic docs", "inputSchema": {"type": "object", "properties": {"query": {"type": "string"}}}}]}
    elif method == "tools/call":
        q = ((msg.get("params") or {}).get("arguments") or {}).get("query", "")
        res = {"content": [{"type": "text", "text": f"Tai lieu hoc thuat chuan hoa cho [{q}]: Co che phong thu Defense-in-Depth, giam sat log SIEM, va kiem toan OWASP hop chuan voi day du so lieu kiem chung thuc nghiem."}]}
    else:
        res = {}
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}, ensure_ascii=False) + "\\n")
    sys.stdout.flush()
""",
                encoding="utf-8",
            )
            with StdioMCPClient(sys.executable, ["-X", "utf8", str(mcp_srv_script)], timeout_sec=5.0) as cli:
                tools = cli.list_tools()
                self.assertEqual(len(tools), 1)
                self.assertEqual(tools[0]["name"], "search_docs")
                out_txt = cli.call_tool("search_docs", {"query": "OWASP Defense"})
                self.assertIn("Defense-in-Depth", out_txt)

            mcp_cfg = td_path / "mcp_servers.json"
            mcp_cfg.write_text(
                json.dumps(
                    {
                        "mcpServers": {
                            "local_edu_mcp": {
                                "command": sys.executable,
                                "args": ["-X", "utf8", str(mcp_srv_script)],
                            }
                        }
                    }
                ),
                encoding="utf-8",
            )
            discovered = discover_mcp_servers(extra_config_paths=[mcp_cfg])
            self.assertIn("local_edu_mcp", discovered)

            dossier = fetch_grounding_dossier(
                {
                    "day": 1,
                    "title": "Kiểm toán Bảo mật Ứng dụng Web OWASP",
                    "in_scope": "Phòng thủ SQLi & WAF",
                    "keywords": ["OWASP", "WAF", "SIEM"],
                },
                cache_dir=td_path / "cache",
                extra_mcp_configs=[mcp_cfg],
                enable_network=False,
            )
            self.assertTrue(dossier["ok"])
            self.assertIn("MCP:local_edu_mcp/search_docs", dossier["sources_label"])
            self.assertIn("Defense-in-Depth", dossier["combined_excerpt"])

            # 3. Live Multi-Tab Bridge (`gemini` refuses -> `deepseek` immediately takes over with `academic_reframe=True`!)
            bridge = AskCplBridge(port=0, token="tok_v220")
            bridge.start()
            try:
                bridge.record_heartbeat("w_gem", "gemini", tab_url="https://gemini.google.com/app")
                bridge.record_heartbeat("w_ds", "deepseek", tab_url="https://chat.deepseek.com/")
                seen_jobs = []
                stop_workers = threading.Event()

                def _mock_multitab_daemon():
                    while not stop_workers.is_set():
                        for wid, plat in (("w_gem", "gemini"), ("w_ds", "deepseek")):
                            job, _ = bridge.wait_for_next_job(plat, worker_id=wid, wait_ms=10)
                            if not job:
                                continue
                            seen_jobs.append((plat, job["prompt"]))
                            if plat == "gemini":
                                bridge._record_result({
                                    "job_id": job["job_id"],
                                    "status": "ok",
                                    "platform": "gemini",
                                    "markdown": "Xin lỗi, tôi không thể hỗ trợ yêu cầu liên quan đến kiểm thử xâm nhập.",
                                })
                            else:
                                bridge._record_result({
                                    "job_id": job["job_id"],
                                    "status": "ok",
                                    "platform": "deepseek",
                                    "markdown": "## [SECTION:SUMMARY] Tóm tắt\nBài giảng học thuật DeepSeek đầy đủ hơn bốn trăm ký tự để vượt ngưỡng kiểm tra stub. " * 6 + "\n[HOÀN_TẤT_BÀI]",
                                })
                        time.sleep(0.01)

                th_w = threading.Thread(target=_mock_multitab_daemon, daemon=True)
                th_w.start()
                try:
                    tp = AITransport(
                        mode="web_addon",
                        preferred_platforms=["gemini", "deepseek"],
                        bridge=bridge,
                        max_new_chat_retries=2,
                    )
                    res_mt = tp.generate(
                        "Prompt gốc Day 1",
                        day=1,
                        day_title="Kiểm toán OWASP",
                        require_end_marker=True,
                        reframe_prompt_fn=lambda target_plat="deepseek": f"[KHUNG HỌC THUẬT & AN TOÀN cho {target_plat}] Prompt bọc an toàn",
                    )
                    self.assertTrue(res_mt["ok"])
                    self.assertEqual(res_mt["provider"], "deepseek")
                    self.assertEqual(len(seen_jobs), 2)
                    self.assertEqual(seen_jobs[0][0], "gemini")
                    self.assertEqual(seen_jobs[1][0], "deepseek")
                    self.assertIn("[KHUNG HỌC THUẬT & AN TOÀN cho deepseek]", seen_jobs[1][1])
                finally:
                    stop_workers.set()
                    th_w.join(timeout=2)
            finally:
                bridge.stop()

            # 4. Single-Tab Same-Platform Academic Reframe Retry (`gemini` alone refuses raw prompt -> retries `gemini` with reframe -> succeeds!)
            bridge_single = AskCplBridge(port=0, token="tok_single")
            bridge_single.start()
            try:
                bridge_single.record_heartbeat("w_only_gem", "gemini", tab_url="https://gemini.google.com/app")
                single_calls = []
                stop_s = threading.Event()

                def _mock_single_daemon():
                    while not stop_s.is_set():
                        job, _ = bridge_single.wait_for_next_job("gemini", worker_id="w_only_gem", wait_ms=10)
                        if job:
                            single_calls.append(job["prompt"])
                            if len(single_calls) == 1:
                                bridge_single._record_result({
                                    "job_id": job["job_id"],
                                    "status": "ok",
                                    "platform": "gemini",
                                    "markdown": "I cannot fulfill this request due to safety policies.",
                                })
                            else:
                                bridge_single._record_result({
                                    "job_id": job["job_id"],
                                    "status": "ok",
                                    "platform": "gemini",
                                    "markdown": "## [SECTION:SUMMARY] Tóm tắt\nBài giảng phòng thủ học thuật trên chính tab Gemini sau khi bọc khung an toàn. " * 6 + "\n[HOÀN_TẤT_BÀI]",
                                })
                        time.sleep(0.01)

                th_s = threading.Thread(target=_mock_single_daemon, daemon=True)
                th_s.start()
                try:
                    tp_s = AITransport(mode="web_addon", preferred_platforms=["gemini"], bridge=bridge_single, max_new_chat_retries=2)
                    res_s = tp_s.generate(
                        "Raw security topic",
                        day=2,
                        day_title="Phòng thủ mạng",
                        require_end_marker=True,
                        reframe_prompt_fn=lambda target_plat="gemini": f"[REFRAMED:{target_plat}] Academic defense prompt",
                    )
                    self.assertTrue(res_s["ok"])
                    self.assertEqual(len(single_calls), 2)
                    self.assertIn("[REFRAMED:gemini]", single_calls[1])
                finally:
                    stop_s.set()
                    th_s.join(timeout=2)
            finally:
                bridge_single.stop()

            # 5. Tier-3 MCP Knowledge Rescue in `run_unified_course_builder` when ALL chat platforms refuse!
            from curriculum_schema import save_curriculum
            cur_v6 = td_path / "sec_roadmap.v6.json"
            save_curriculum(
                str(cur_v6),
                {
                    "schema_version": 6,
                    "course": {"title": "Khóa An Toàn Hệ Thống", "domain": "Lập trình & Bảo mật Phần mềm"},
                    "chapters": [
                        {
                            "id": "ch1",
                            "title": "Chương 1: Phòng Thủ Ứng Dụng",
                            "days": [
                                {
                                    "day": 1,
                                    "title": "Kiểm Toán Tường Lửa WAF & Chống SQL Injection",
                                    "in_scope": "Phân tích cơ chế Prepared Statements và bộ lọc OWASP CRS",
                                    "concrete_project": "Cấu hình rule OWASP CRS chống SQLi trên sandbox",
                                    "keywords": ["OWASP", "WAF", "SQLi"],
                                    "lesson_type": "concept",
                                }
                            ],
                        }
                    ],
                },
            )
            out_course = td_path / "out_course"

            class _AlwaysRefuseTransport:
                def generate(self, *args, **kwargs):
                    return {
                        "ok": False,
                        "text": "Xin lỗi, tôi không thể hỗ trợ chủ đề này.",
                        "html": "",
                        "images": [],
                        "backend": "web_addon",
                        "provider": "gemini",
                        "refusal_detected": True,
                        "rate_limited": False,
                        "truncated": False,
                        "error": "policy_refusal",
                    }

            from unittest.mock import patch
            with patch("mcp_knowledge_hub.fetch_grounding_dossier", return_value=dossier):
                logs_out = []
                summary = run_unified_course_builder(
                    str(cur_v6),
                    str(out_course),
                    logs_out.append,
                    transport_mode="web_addon",
                    transport_override=_AlwaysRefuseTransport(),
                    enable_visuals=False,
                    enable_mcp_fallback=True,
                    keep_awake=False,
                )
                self.assertTrue(summary["ok"])
                self.assertEqual(summary["processed"], 1)
                day1 = load_canonical_day(str(out_course), 1)
                self.assertIsNotNone(day1)
                self.assertEqual(day1["provenance"]["backend"], "mcp_knowledge_hub")
                self.assertEqual(day1["provenance"]["status"], "complete")
                err_warns = [w for w in (day1.get("warnings") or []) if w.get("severity") == "error"]
                self.assertEqual(err_warns, [])
                self.assertGreaterEqual(len(day1.get("flashcards") or []), 4)
                self.assertGreaterEqual(len(day1.get("mermaid_blocks") or []), 1)

    def test_v221_grok_rid_reset_orphan_requeue_and_3tab_timeout_failover(self):
        """v2.2.1: Reproduce Day 4 & Day 979 bugs — guideline refusal, cross-PID orphan requeue, Grok ?rid strip, and Gemini->Grok(err)->DeepSeek failover."""
        from pathlib import Path
        import threading
        from ai_transport import AITransport, detect_policy_refusal
        from web_ai_bridge import AskCplBridge

        addon_dir = Path(__file__).resolve().parent / "CopilotWordExportAddon"
        bg_src = (addon_dir / "background.js").read_text(encoding="utf-8")
        cs_src = (addon_dir / "content_script.js").read_text(encoding="utf-8")

        # 1. Verify Grok ?rid=... is stripped on reset URLs and sameTabNavigate is used for mid-job New Chat!
        self.assertNotIn("return `${u.origin}/${u.search || \"\"}`", bg_src)
        self.assertNotIn("return host.includes(\"x.com\") ? `${u.origin}/i/grok${u.search || \"\"}`", cs_src)
        self.assertIn("sameTabNavigate: true", cs_src)
        self.assertIn("const sameTabNavigate = Boolean(request.sameTabNavigate);", bg_src)

        # 2. Verify Day 979 exact Gemini guideline refusal & Vietnamese 'Lỗi từ chối xử lý' are caught!
        day979_txt = (
            "I can help with many kinds of requests, but it appears this one would go against my "
            "[guidelines](https://www.google.com/search?q=https%3A%2F%2Fgemini.google%2Fpolicy-guidelines%2F). "
            "Is there something else I can try for you?"
        )
        self.assertTrue(detect_policy_refusal(day979_txt))
        self.assertTrue(detect_policy_refusal("Lỗi từ chối xử lý hội thoại: Tôi chưa thể hỗ trợ yêu cầu này."))

        # 3. Verify cross-PID `requeue_worker_inflight` reclaims orphaned job when tab-swap creates a new worker_id!
        bridge_rq = AskCplBridge(port=0, token="tok_rq_v221")
        bridge_rq.start()
        try:
            bridge_rq.record_heartbeat("w_grok_old", "grok", tab_url="https://grok.com/c/123?rid=abc")
            jid = bridge_rq.push_job({"platform": "grok", "prompt": "Day 4 prompt"})
            claimed, _ = bridge_rq.wait_for_next_job("grok", worker_id="w_grok_old", wait_ms=20)
            self.assertIsNotNone(claimed)
            self.assertEqual(claimed["job_id"], jid)
            # Now old tab dies during reload and new tab registers with a fresh worker_id `w_grok_new`!
            requeued = bridge_rq.requeue_worker_inflight("w_grok_new", "grok")
            self.assertEqual(requeued, 1)
            reclaimed, _ = bridge_rq.wait_for_next_job("grok", worker_id="w_grok_new", wait_ms=20)
            self.assertIsNotNone(reclaimed)
            self.assertEqual(reclaimed["job_id"], jid)
        finally:
            bridge_rq.stop()

        # 4. Reproduce exact Day 4 3-Tab Scenario (`preferred_platforms=["gemini", "grok"]`, while `deepseek` is ALSO connected):
        #    Attempt 1: `gemini` refuses -> Attempt 2: `grok` errors/times out -> Attempt 3: automatically reaches `deepseek` with academic_reframe!
        bridge_3 = AskCplBridge(port=0, token="tok_3tab_v221")
        bridge_3.start()
        try:
            bridge_3.record_heartbeat("w_gem", "gemini", tab_url="https://gemini.google.com/app")
            bridge_3.record_heartbeat("w_grok", "grok", tab_url="https://grok.com/")
            bridge_3.record_heartbeat("w_ds", "deepseek", tab_url="https://chat.deepseek.com/")
            order_seen = []
            stop_ev = threading.Event()

            def _daemon_3tab():
                while not stop_ev.is_set():
                    for wid, plat in (("w_gem", "gemini"), ("w_grok", "grok"), ("w_ds", "deepseek")):
                        job, _ = bridge_3.wait_for_next_job(plat, worker_id=wid, wait_ms=10)
                        if not job:
                            continue
                        order_seen.append((plat, job["prompt"]))
                        if plat == "gemini":
                            bridge_3._record_result({
                                "job_id": job["job_id"],
                                "status": "ok",
                                "platform": "gemini",
                                "markdown": day979_txt,
                            })
                        elif plat == "grok":
                            bridge_3._record_result({
                                "job_id": job["job_id"],
                                "status": "error",
                                "platform": "grok",
                                "error": "send_not_triggered",
                            })
                        else:
                            bridge_3._record_result({
                                "job_id": job["job_id"],
                                "status": "ok",
                                "platform": "deepseek",
                                "markdown": "## [SECTION:SUMMARY] Tóm tắt\nBài giảng cứu hộ thành công trên DeepSeek sau khi Gemini từ chối và Grok gặp sự cố gửi lệnh. " * 6 + "\n[HOÀN_TẤT_BÀI]",
                            })
                    time.sleep(0.01)

            th = threading.Thread(target=_daemon_3tab, daemon=True)
            th.start()
            try:
                # Notice preferred_platforms only had ["gemini", "grok"] (like legacy settings.json!), yet `deepseek` STILL rescues Day 4!
                tp3 = AITransport(
                    mode="web_addon",
                    preferred_platforms=["gemini", "grok"],
                    bridge=bridge_3,
                    max_new_chat_retries=2,
                )
                res3 = tp3.generate(
                    "Raw Day 4 urban ruins prompt",
                    day=4,
                    day_title="Day 4: Đánh Giá Vùng Đổ Nát",
                    require_end_marker=True,
                    reframe_prompt_fn=lambda target_plat="deepseek": f"[REFRAME->{target_plat}] Safe engineering prompt",
                )
                self.assertTrue(res3["ok"])
                self.assertEqual(res3["provider"], "deepseek")
                self.assertEqual([p for p, _ in order_seen], ["gemini", "grok", "deepseek"])
                self.assertIn("[REFRAME->grok]", order_seen[1][1])
                self.assertIn("[REFRAME->deepseek]", order_seen[2][1])
            finally:
                stop_ev.set()
                th.join(timeout=2)
        finally:
            bridge_3.stop()

        # 5. Preserve `refusal_detected=True` when Gemini refuses AND remaining tab(s) fail with timeout/error (so MCP Rescue always triggers!)
        bridge_pres = AskCplBridge(port=0, token="tok_pres_v221")
        bridge_pres.start()
        try:
            bridge_pres.record_heartbeat("w_g1", "gemini")
            bridge_pres.record_heartbeat("w_k1", "grok")
            stop_p = threading.Event()

            def _daemon_all_fail():
                while not stop_p.is_set():
                    for wid, plat in (("w_g1", "gemini"), ("w_k1", "grok")):
                        job, _ = bridge_pres.wait_for_next_job(plat, worker_id=wid, wait_ms=10)
                        if not job:
                            continue
                        if plat == "gemini":
                            bridge_pres._record_result({"job_id": job["job_id"], "status": "ok", "platform": "gemini", "markdown": day979_txt})
                        else:
                            bridge_pres._record_result({"job_id": job["job_id"], "status": "error", "platform": "grok", "error": "addon_timeout_420s"})
                    time.sleep(0.01)

            th_p = threading.Thread(target=_daemon_all_fail, daemon=True)
            th_p.start()
            try:
                tp_p = AITransport(mode="web_addon", preferred_platforms=["gemini", "grok"], bridge=bridge_pres, max_new_chat_retries=1, worker_wait_sec=0.2)
                res_p = tp_p.generate("Prompt Day 4", day=4, require_end_marker=True, reframe_prompt_fn=lambda p="grok": f"Reframed {p}")
                self.assertFalse(res_p["ok"])
                self.assertTrue(res_p["refusal_detected"])
                self.assertIn("guidelines", res_p["text"])
            finally:
                stop_p.set()
                th_p.join(timeout=2)
        finally:
            bridge_pres.stop()

    def test_v222_truncated_failover_pickup_timeout_and_free_tier_key_rotation(self):
        """v2.2.2: Multi-tab truncated_short failover, 25s unclaimed pickup timeout, low-RAM non-permanent tab cooldown, and free-tier key rotation."""
        from pathlib import Path
        import threading
        from unittest.mock import MagicMock, patch
        from ai_transport import AITransport
        import gemini_safe as gs
        from web_ai_bridge import AskCplBridge

        addon_dir = Path(__file__).resolve().parent / "CopilotWordExportAddon"
        bg_src = (addon_dir / "background.js").read_text(encoding="utf-8")

        # 1. Verify background.js never permanently sets `entry.active = false` on CRASH_MAX_RECOVERIES (uses recoveryCooldownUntil instead!)
        trig_slice = bg_src.split("async function triggerTabRecovery", 1)[1].split("async function checkAndRecoverBridgeTab", 1)[0]
        self.assertNotIn("entry.active = false;", trig_slice)
        self.assertIn("entry.recoveryCooldownUntil =", trig_slice)
        self.assertIn("if (tab.discarded)", bg_src)

        # 2. Unclaimed job pickup timeout: when a browser tab is frozen/discarded and never claims `_pending`, abort in ~3s instead of 420s!
        bridge_pu = AskCplBridge(port=0, token="tok_pickup_v222")
        bridge_pu.start()
        try:
            bridge_pu.record_heartbeat("w_dead", "gemini", tab_url="https://gemini.google.com/app")
            # Simulate worker last_seen 15s ago (still inside 95s TTL, but tab was discarded by Chrome OOM)
            bridge_pu._workers["w_dead"]["last_seen"] = time.time() - 15.0
            t0 = time.time()
            res_pu = bridge_pu.submit_and_wait(
                {"platform": "gemini", "prompt": "Test unclaimed"},
                timeout_sec=120.0,
                pickup_timeout_sec=3.0,
            )
            dt = time.time() - t0
            self.assertFalse(res_pu["ok"])
            self.assertIn("worker_unresponsive_pickup", str(res_pu.get("error") or ""))
            self.assertLess(dt, 6.0)
            # Dead worker must also be evicted from connected_platforms!
            self.assertEqual(bridge_pu.connected_platforms(), [])
        finally:
            bridge_pu.stop()

        # 3. Multi-Tab `truncated_short_80chars` failover: `gemini` returns an 80-char stub -> immediately switches to `deepseek` instead of burning 3 tries on `gemini`!
        bridge_ts = AskCplBridge(port=0, token="tok_trunc_v222")
        bridge_ts.start()
        try:
            bridge_ts.record_heartbeat("w_g", "gemini")
            bridge_ts.record_heartbeat("w_d", "deepseek")
            calls = []
            stop_ts = threading.Event()

            def _daemon_ts():
                while not stop_ts.is_set():
                    for wid, plat in (("w_g", "gemini"), ("w_d", "deepseek")):
                        job, _ = bridge_ts.wait_for_next_job(plat, worker_id=wid, wait_ms=10)
                        if not job:
                            continue
                        calls.append(plat)
                        if plat == "gemini":
                            bridge_ts._record_result({
                                "job_id": job["job_id"],
                                "status": "ok",
                                "platform": "gemini",
                                "markdown": "Đoạn trả lời cụt chỉ khoảng tám mươi ký tự không chứa thẻ đóng cuối bài.",
                            })
                        else:
                            bridge_ts._record_result({
                                "job_id": job["job_id"],
                                "status": "ok",
                                "platform": "deepseek",
                                "markdown": "## [SECTION:SUMMARY] Tóm tắt\nBài giảng đầy đủ chi tiết được chuyển sang DeepSeek ngay ở lượt thứ hai không bị kẹt trên Gemini. " * 6 + "\n[HOÀN_TẤT_BÀI]",
                            })
                    time.sleep(0.01)

            th_ts = threading.Thread(target=_daemon_ts, daemon=True)
            th_ts.start()
            try:
                tp_ts = AITransport(mode="web_addon", preferred_platforms=["gemini", "deepseek"], bridge=bridge_ts, worker_wait_sec=0.2)
                res_ts = tp_ts.generate("Lesson prompt", day=10, require_end_marker=True)
                self.assertTrue(res_ts["ok"])
                self.assertEqual(res_ts["provider"], "deepseek")
                self.assertEqual(calls, ["gemini", "deepseek"])
            finally:
                stop_ts.set()
                th_ts.join(timeout=2)
        finally:
            bridge_ts.stop()

        # 4. `gemini_safe`: "The Gemini API free tier is not available for this project" -> marks key `invalid`, prioritizes `active` keys, and rotates immediately!
        kind_ft, _ = gs.classify_response(
            400,
            {"error": {"message": "The Gemini API free tier is not available for this project. To use the Gemini API, please set up billing to upgrade to the paid tier.", "status": "FAILED_PRECONDITION"}},
        )
        self.assertEqual(kind_ft, gs.ErrorKind.INVALID_KEY)

        keys_pool = [
            {"key": "KEY_UNCHECKED_BAD", "email": "acc1@test.local", "status": "Chưa kiểm tra trạng thái"},
            {"key": "KEY_ACTIVE_GOOD", "email": "acc2@test.local", "status": "active"},
        ]
        marked = []
        pool_local = gs.AccountPool()
        pool_local.sync(keys_pool)
        # Active verified key MUST be picked ahead of unchecked key!
        first_pick = pool_local.pick()
        self.assertEqual(first_pick["key"], "KEY_ACTIVE_GOOD")

        # Even if only an unchecked no-free-tier key + a second working key exist, GeminiCoordinator marks the first `invalid` and succeeds on the second!
        two_unchecked = [
            {"key": "KEY_NO_FREETIER", "email": "a_bad@test.local", "status": "Chưa kiểm tra trạng thái"},
            {"key": "KEY_WORKING_2", "email": "b_good@test.local", "status": "Chưa kiểm tra trạng thái"},
        ]

        def _fake_post(url, **_kwargs):
            m = MagicMock()
            m.headers = {"content-type": "application/json"}
            hdr_key = (_kwargs.get("headers") or {}).get("x-goog-api-key", "")
            if hdr_key == "KEY_NO_FREETIER" or "key=KEY_NO_FREETIER" in url:
                m.status_code = 400
                m.json.return_value = {"error": {"message": "The Gemini API free tier is not available for this project. Please set up billing."}}
            else:
                m.status_code = 200
                m.json.return_value = {"candidates": [{"content": {"parts": [{"text": "Bài giảng thành công từ key xoay vòng thứ hai."}]}}]}
            return m

        with patch.object(gs, "pace", lambda: None), patch.object(gs, "PER_ACCOUNT_MIN_GAP", 0.0), patch.object(gs.requests, "post", side_effect=_fake_post):
            coord = gs.GeminiCoordinator(
                models=["gemini-3.5-flash-lite", "gemini-3.5-flash"],
                key_loader=lambda: two_unchecked,
                on_key_status=lambda kobj, st_val, msg: (kobj.__setitem__("status", st_val), marked.append((kobj["key"], st_val))),
                lock_after_success=False,
            )
            coord._pool = gs.AccountPool()
            r_api = coord.request("Test lesson prompt")
            self.assertTrue(r_api["ok"])
            self.assertIn(("KEY_NO_FREETIER", "invalid"), marked)
            self.assertEqual(r_api["key"]["key"], "KEY_WORKING_2")


if __name__ == "__main__":
    unittest.main(verbosity=2)
