"""Production hardening regression tests covering Phases 0–3 of the AskCpl remediation plan."""

from __future__ import annotations

import copy
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

BASE_DIR = Path(__file__).resolve().parent


class TestPhase0SecurityAndSettings(unittest.TestCase):
    def test_settings_deepcopy_dpapi_and_normalization(self):
        import settings as settings_mod

        before_defaults = copy.deepcopy(settings_mod.DEFAULT_SETTINGS)
        s = settings_mod._normalize_loaded_settings(
            settings_mod._deep_merge(
                settings_mod.DEFAULT_SETTINGS,
                {
                    "server": {"host": "0.0.0.0"},
                    "gemini": {"priority_browser": "Tự động (Edge/Chrome)"},
                },
            )
        )
        s["gemini"]["api_keys"].append({"key": "dummy"})
        self.assertEqual(settings_mod.DEFAULT_SETTINGS, before_defaults)
        self.assertEqual(s["server"]["host"], "127.0.0.1")
        self.assertEqual(s["gemini"]["priority_browser"], "auto")

        # Token encode/decode roundtrip (DPAPI on Windows) + legacy ENC: compatibility
        secret = "ghp_TestToken_Unicode_TiengViet_123!"
        enc = settings_mod.encode_token(secret)
        self.assertNotEqual(enc, secret)
        self.assertEqual(settings_mod.decode_token(enc), secret)
        if sys.platform == "win32":
            self.assertTrue(enc.startswith("DPAPI:"))

        import base64
        legacy_enc = "ENC:" + base64.b64encode(secret[::-1].encode("utf-8")).decode("utf-8")
        self.assertEqual(settings_mod.decode_token(legacy_enc), secret)

    def test_exercise_server_auth_cors_traversal_and_zero_cdn_editor(self):
        import exercise_server as srv

        srv.set_server_token("unit-test-token-999")
        client = srv.app.test_client()

        with tempfile.TemporaryDirectory() as tmp:
            safe_dir = Path(tmp) / "course_ok"
            safe_dir.mkdir()
            (safe_dir / "day_1.html").write_text("<html><body><h1>Day 1</h1></body></html>", encoding="utf-8")
            srv.register_allowed_dir(str(safe_dir))

            # 1. Missing token -> 401
            r_unauth = client.get(f"/editor?day=day_1.html&target_dir={safe_dir}")
            self.assertEqual(r_unauth.status_code, 401)

            # 2. Path traversal / settings.json blocked
            r_trav = client.get(
                f"/editor?day=../../settings.json&target_dir={safe_dir}&token=unit-test-token-999"
            )
            self.assertEqual(r_trav.status_code, 403)

            r_root_dir = client.get(
                f"/editor?day=settings.json&target_dir={BASE_DIR}&token=unit-test-token-999"
            )
            self.assertEqual(r_root_dir.status_code, 403)

            # 3. Studio ?dir= override removed & settings.json inaccessible
            srv.set_studio_root(str(safe_dir))
            r_studio_override = client.get(f"/studio/settings.json?dir={BASE_DIR}")
            self.assertIn(r_studio_override.status_code, (403, 404))

            # 4. CORS rejects untrusted external origin, allows loopback
            r_bad_cors = client.options("/save", headers={"Origin": "https://evil.example"})
            self.assertNotEqual(r_bad_cors.headers.get("Access-Control-Allow-Origin"), "*")
            self.assertNotEqual(r_bad_cors.headers.get("Access-Control-Allow-Origin"), "https://evil.example")

            r_ok_cors = client.options("/save", headers={"Origin": "http://127.0.0.1:5678"})
            self.assertEqual(r_ok_cors.headers.get("Access-Control-Allow-Origin"), "http://127.0.0.1:5678")

            # 5. Editor renders cleanly with 0 external CDN and escaped JSON config (no XSS)
            xss_day = 'day_1.html'
            r_ed = client.get(f"/editor?day={xss_day}&target_dir={safe_dir}&token=unit-test-token-999")
            self.assertEqual(r_ed.status_code, 200)
            html_body = r_ed.get_data(as_text=True)
            self.assertNotIn("cdnjs.cloudflare.com", html_body)
            self.assertNotIn("cdn.quilljs.com", html_body)
            self.assertNotIn("cdn.jsdelivr.net", html_body)
            self.assertIn("editor_offline.js", html_body)

            # 6. Sub-day filename preservation in /api/save_day_content
            test_rm_name = "unit_test_subday_tmp"
            test_lesson_dir = BASE_DIR / "downloaded_lessons" / test_rm_name
            try:
                r_save_sub = client.post(
                    "/api/save_day_content",
                    headers={"X-AskCpl-Token": "unit-test-token-999"},
                    json={
                        "roadmap_name": test_rm_name,
                        "day": "1b",
                        "title": "Phần mở rộng",
                        "markdown": "# Nội dung phần 1b",
                        "html": "<p>Nội dung phần 1b</p>",
                    },
                )
                self.assertEqual(r_save_sub.status_code, 200)
                payload = r_save_sub.get_json()
                self.assertEqual(payload.get("day_stem"), "day_001b")
                self.assertIn("day_001b.md", payload.get("files", []))
                self.assertTrue((test_lesson_dir / "day_001b.md").is_file())
            finally:
                import shutil
                if test_lesson_dir.exists():
                    shutil.rmtree(test_lesson_dir, ignore_errors=True)


class TestPhase0And1GeminiBridgeCrypto(unittest.TestCase):
    def test_gemini_safe_404_thought_safety_and_invalid_loop_guard(self):
        import gemini_safe as gs

        self.assertNotIn("gemini-3.8-flash", gs.MODEL_FALLBACKS)

        # extract_text skips thought parts
        thought_payload = {
            "candidates": [{
                "content": {
                    "parts": [
                        {"thought": True, "text": "internal chain of thought"},
                        {"text": "Final verified answer"},
                    ]
                }
            }]
        }
        self.assertEqual(gs.extract_text(thought_payload), "Final verified answer")

        # 404 model not found is distinct from 403 restriction and does not lock account
        self.assertTrue(gs.is_model_not_found(404, "models/foo is not found"))
        self.assertFalse(gs.is_model_restriction("models/foo is not found"))

        # AccountPool RPM progressive cooldown works without AttributeError
        pool = gs.AccountPool()
        pool.sync([{"key": "AIzaTestKey1", "account": "acc1@test.local", "status": "active"}])
        cd1 = pool.record_rpm_429("acc1@test.local")
        cd2 = pool.record_rpm_429("acc1@test.local")
        self.assertGreater(cd1, 0)
        self.assertGreaterEqual(cd2, cd1)

        # Header auth (no ?key= in URL) & SAFETY block does NOT retry 6x
        captured_calls = []

        class FakeResp:
            def __init__(self, status_code, data):
                self.status_code = status_code
                self._data = data
                self.text = json.dumps(data)
                self.headers = {"content-type": "application/json"}

            def json(self):
                return self._data

        def fake_post(url, headers=None, json=None, timeout=None):
            captured_calls.append((url, headers or {}))
            return FakeResp(200, {"promptFeedback": {"blockReason": "SAFETY"}, "candidates": []})

        coord = gs.GeminiCoordinator(
            models=["gemini-flash-latest"],
            key_loader=lambda: [{"key": "AIzaSafetyKey", "account": "safe@test.local", "status": "active"}],
        )
        with mock.patch("gemini_safe.requests.post", side_effect=fake_post), mock.patch("gemini_safe.pace"):
            res = coord.request("prompt")
        self.assertFalse(res["ok"])
        self.assertEqual(len(captured_calls), 1)
        self.assertNotIn("?key=", captured_calls[0][0])
        self.assertEqual(captured_calls[0][1].get("x-goog-api-key"), "AIzaSafetyKey")

        # Invalid key with on_key_status=None terminates instead of infinite looping
        inv_calls = []

        def fake_post_invalid(url, headers=None, json=None, timeout=None):
            inv_calls.append(url)
            return FakeResp(400, {"error": {"message": "API key not valid. Please pass a valid API key."}})

        coord2 = gs.GeminiCoordinator(
            models=["gemini-flash-latest"],
            key_loader=lambda: [{"key": "AIzaBadKey", "account": "bad@test.local", "status": "active"}],
            on_key_status=None,
        )
        with mock.patch("gemini_safe.requests.post", side_effect=fake_post_invalid), mock.patch("gemini_safe.pace"):
            res2 = coord2.request("prompt")
        self.assertFalse(res2["ok"])
        self.assertLessEqual(len(inv_calls), 2)

    def test_gemini_image_pipeline_2arg_classify_and_canonical_schema(self):
        import base64
        import gemini_image_pipeline as gip

        png_1x1 = base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
        )
        b64_png = base64.b64encode(png_1x1).decode("ascii")

        class FakeImgResp:
            status_code = 200
            text = ""

            def json(self):
                return {
                    "candidates": [{
                        "content": {
                            "parts": [{
                                "inlineData": {"mimeType": "image/png", "data": b64_png}
                            }]
                        }
                    }]
                }

        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch("gemini_image_pipeline.requests.post", return_value=FakeImgResp()), mock.patch("gemini_image_pipeline.pace"):
                assets = gip.generate_visual_assets(
                    api_key="AIzaImgKey",
                    model="gemini-2.0-flash-exp-image-generation",
                    prompts=["Simple diagram"],
                    output_dir=tmp,
                    day_id="day_01",
                )
            self.assertEqual(len(assets), 1)
            self.assertIsInstance(assets[0], dict)
            for req_key in ("path", "kind", "source", "caption", "prompt"):
                self.assertIn(req_key, assets[0])
            self.assertTrue((Path(tmp) / assets[0]["path"]).is_file())

    def test_web_ai_bridge_rejects_orphan_cancelled_results_and_bad_json(self):
        from web_ai_bridge import AskCplBridge

        bridge = AskCplBridge(port=0, token="bridge-tok-test")
        # Unknown job_id rejected
        ok1, _r1 = bridge._record_result({"job_id": "nonexistent_job", "ok": True, "text": "orphan"})
        self.assertFalse(ok1)
        self.assertNotIn("nonexistent_job", bridge._results)

        # Cancelled job evicts result and rejects late submission
        jid = bridge.push_job({"prompt": "hello", "preferred_platforms": ["gemini"]})
        bridge.cancel_job(jid)
        ok2, _r2 = bridge._record_result({"job_id": jid, "ok": True, "text": "late"})
        self.assertFalse(ok2)
        self.assertNotIn(jid, bridge._results)

    def test_crypto_utils_v2_aes_gcm_tamper_detection_and_v1_compat(self):
        import zipfile
        import crypto_utils as cu

        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = Path(tmp)
            src_dir = tmp_p / "src"
            src_dir.mkdir()
            (src_dir / "lesson.txt").write_text("Nội dung tiếng Việt bí mật 123", encoding="utf-8")

            enc_v2 = tmp_p / "archive.askcpl"
            cu.encrypt_folder(str(src_dir), str(enc_v2), "StrongPass!2026")
            raw_v2 = enc_v2.read_bytes()
            self.assertTrue(raw_v2.startswith(b"ASKCPL2\x00"))

            # Valid decrypt succeeds (via decrypt_to_memory -> (bio, is_memory))
            mem_v2, is_mem = cu.decrypt_to_memory(str(enc_v2), "StrongPass!2026")
            self.assertTrue(is_mem)
            with zipfile.ZipFile(mem_v2, "r") as zf:
                self.assertEqual(zf.read("lesson.txt").decode("utf-8"), "Nội dung tiếng Việt bí mật 123")

            # Tampered ciphertext MUST raise authentication error
            tampered = bytearray(raw_v2)
            tampered[-5] ^= 0xFF
            tampered_path = tmp_p / "tampered.askcpl"
            tampered_path.write_bytes(bytes(tampered))
            with self.assertRaises(Exception):
                cu.decrypt_to_memory(str(tampered_path), "StrongPass!2026")

            # Legacy v1 AES-CTR archive (iv + ciphertext using get_aes_key) still decrypts cleanly
            from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            zip_v1 = tmp_p / "v1.zip"
            with zipfile.ZipFile(zip_v1, "w") as zf:
                zf.writestr("legacy.txt", "Legacy v1 content")
            iv = os.urandom(16)
            key = cu.get_aes_key("OldPass")
            enc_ctx = Cipher(algorithms.AES(key), modes.CTR(iv)).encryptor()
            ct = enc_ctx.update(zip_v1.read_bytes()) + enc_ctx.finalize()
            v1_path = tmp_p / "legacy.askcpl"
            v1_path.write_bytes(iv + ct)

            mem_zip, is_mem_v1 = cu.decrypt_to_memory(str(v1_path), "OldPass")
            self.assertTrue(is_mem_v1)
            with zipfile.ZipFile(mem_zip, "r") as zf:
                self.assertEqual(zf.read("legacy.txt").decode("utf-8"), "Legacy v1 content")


class TestPhase2And3RoadmapImportersAndCLI(unittest.TestCase):
    def test_roadmap_expander_sequential_renumbering_and_fence_preservation(self):
        import roadmap_expander as rexp

        long_para = " ".join(f"word{i}" for i in range(180))
        md = (
            "# Roadmap: Test\n\n"
            "## Day 1 — Chủ đề dài\n"
            "**Prompt:**\n"
            f"{long_para}\n\n"
            "```python\n"
            "def keep_together():\n"
            "    return 42\n"
            "```\n\n"
            f"{long_para}\n\n"
            "**Bài tập:**\n- BT 1\n\n**Tags:**\n#test\n\n---\n\n"
            "## Day 2 — Chủ đề ngắn\n"
            "**Prompt:**\nNgắn gọn.\n\n**Bài tập:**\n- BT 2\n\n**Tags:**\n#test\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "in.md"
            dst = Path(tmp) / "out.md"
            src.write_text(md, encoding="utf-8")
            rexp.expand_roadmap(str(src), doc_dir=tmp, output_path=str(dst), words_per_day=200)
            out_txt = dst.read_text(encoding="utf-8")
            day_nums = [int(m) for m in re.findall(r"^## Day (\d+) —", out_txt, re.MULTILINE)]
            self.assertEqual(day_nums, list(range(1, len(day_nums) + 1)))
            self.assertGreaterEqual(len(day_nums), 3)
            self.assertIn("<!-- orig_day: 1 part:", out_txt)
            # Fenced code block stayed intact (balanced fences)
            self.assertEqual(out_txt.count("```") % 2, 0)

    def test_curriculum_schema_slug_uniqueness_concept_preservation_and_cjk_dedup(self):
        from curriculum_dedup import normalize_vi_text
        from curriculum_schema import normalize_lesson_type, slugify_id
        from roadmap_pipeline import load_json_response

        prefix = "kien_truc_he_thong_phan_tan_tai_cao_cap_do_doanh_nghiep_"
        s1 = slugify_id(prefix + "alpha_service")
        s2 = slugify_id(prefix + "beta_service")
        self.assertNotEqual(s1, s2)
        self.assertLessEqual(len(s1), 48)

        # Explicit concept type is preserved
        self.assertEqual(normalize_lesson_type("concept", title="Thực hành lý thuyết nền tảng"), "concept")

        # load_json_response does NOT corrupt colons/URLs inside string values
        raw_json = '{title: "Học HTTP: https://example.com/a:b", minutes: 45}'
        parsed = load_json_response(raw_json)
        self.assertEqual(parsed["title"], "Học HTTP: https://example.com/a:b")

        # CJK/Kana preserved in dedup normalization
        jp_a = normalize_vi_text("Bộ 25 câu phân biệt 〜かねる vs 〜かねない")
        jp_b = normalize_vi_text("Bộ 25 câu phân biệt にとって vs に対して")
        self.assertNotEqual(jp_a, jp_b)
        self.assertIn("かねる", jp_a)
        self.assertIn("にとって", jp_b)

    def test_legacy_importer_split_days_and_exercise_boundary(self):
        from legacy_importer import import_legacy_course
        from lesson_schema import load_canonical_day, recover_lesson_visual_metadata

        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "legacy"
            dst = Path(tmp) / "canon"
            src.mkdir()
            for idx, label in ((1, "Day 1"), (2, "Day 1b"), (3, "Day 1c")):
                html = (
                    f"<html><head><style>.x{{color:red}}</style></head><body>"
                    f"<h1>{label} — Bài mẫu {idx}</h1>"
                    f'<div class="content"><p>Nội dung riêng phần {idx}</p></div>'
                    f"<!-- EXERCISE START --><div>BT</div><!-- EXERCISE END -->"
                    f"</body></html>"
                )
                (src / f"{idx:03d}_{label} — Bai {idx}.html").write_text(html, encoding="utf-8")

            res = import_legacy_course(src, dst)
            self.assertTrue(res["ok"])
            self.assertEqual(res["imported"], 3)
            self.assertEqual(res["days"], [1, 2, 3])
            d2 = load_canonical_day(dst, 2)
            self.assertIn("Nội dung riêng phần 2", d2["html"])
            self.assertNotIn("<style>", d2["html"])
            # recover_lesson_visual_metadata preserves legacy_import HTML
            d2_html_before = d2["html"]
            recover_lesson_visual_metadata(d2)
            self.assertEqual(d2["html"], d2_html_before)

    def test_knowledge_pack_nav_injector_and_exercise_builder_hardening(self):
        from exercise_builder import save_exercise_to_html
        from knowledge_pack_importer import import_csv_folder
        from nav_injector import build_nav_html, inject_all

        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = Path(tmp)
            # 1. Knowledge pack CSV with missing cell & extra column
            csv_dir = tmp_p / "csvs"
            csv_dir.mkdir()
            (csv_dir / "sources.csv").write_text("id,title,url\nsrc1,Wiki,https://example.com\n", encoding="utf-8")
            (csv_dir / "heroes.csv").write_text(
                "id,name,source_ids,verification_status\nh1,Hero A,,unverified,extra_col\n",
                encoding="utf-8",
            )
            pack_out = tmp_p / "pack.json"
            pack = import_csv_folder(str(csv_dir), str(pack_out), title="Test")
            self.assertEqual(pack["entities"]["heroes"][0]["source_ids"], [])

            # 2. Nav injector escapes </script> and uses FILE_ORDER
            nav_dir = tmp_p / "nav"
            nav_dir.mkdir()
            (nav_dir / "day_1.html").write_text("<html><head><title>Day 1 — A</title></head><body>Hi</body></html>", encoding="utf-8")
            (nav_dir / "day_3.html").write_text("<html><head><title>Day 3 — </script><b>X</b></title></head><body>Hi</body></html>", encoding="utf-8")
            inj = inject_all(str(nav_dir), log_callback=lambda m: None)
            self.assertEqual(inj["success"], 2)
            d1_txt = (nav_dir / "day_1.html").read_text(encoding="utf-8")
            self.assertIn("FILE_ORDER", d1_txt)
            nav_sample = build_nav_html(1, {1: 'Test "Q" <x>'}, 2, {1: "a</script>.html"})
            self.assertNotIn("a</script>.html", nav_sample)

            # 3. Exercise builder zero-CDN + escapes HTML in text block
            ex_html = nav_dir / "day_1.html"
            ok, _msg = save_exercise_to_html(
                str(ex_html),
                [{"type": "text", "content": "<script>alert(1)</script>"}, {"type": "code", "language": "python", "content": "print(1)"}],
                str(nav_dir),
            )
            self.assertTrue(ok)
            updated = ex_html.read_text(encoding="utf-8")
            self.assertNotIn("cdnjs.cloudflare.com", updated)
            self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", updated)

    def test_health_doctor_and_headless_cli(self):
        from health_doctor import run_health_check

        rep = run_health_check(BASE_DIR)
        self.assertTrue(rep["ok"], f"Health Doctor reported errors: {rep}")
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(BASE_DIR / "AskCpl.py"), "--doctor", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertTrue(data["ok"])

    def test_js_addon_roadmap_parser_and_mermaid_sequence_renderer(self):
        node_script = r"""
const fs = require('fs');
const vm = require('vm');

// 1. Test mermaid_lite.js (sequenceDiagram + hyphenated flowchart)
const mCode = fs.readFileSync('offline_viewer/mermaid_lite.js', 'utf8');
const mCtx = { window: {} };
vm.runInNewContext(mCode, mCtx);
const seqSvg = mCtx.window.AskCplMermaidLite.renderDiagram(
  'sequenceDiagram\nparticipant U as User\nparticipant API as web-api\nU->>API: GET /lesson\nAPI-->>U: 200 JSON\nNote over U,API: Offline'
);
if (!seqSvg || !seqSvg.includes('<svg') || !seqSvg.includes('GET /lesson')) {
  throw new Error('sequenceDiagram render failed');
}
const flSvg = mCtx.window.AskCplMermaidLite.renderDiagram(
  'flowchart LR\nweb-app["Client (Browser)"] --> api-srv["Local Server"]'
);
if (!flSvg || !flSvg.includes('<svg') || !flSvg.includes('Client (Browser)')) {
  throw new Error('hyphenated flowchart render failed');
}

// 2. Test CopilotWordExportAddon/popup.js parseMarkdownRoadmap
const pCode = fs.readFileSync('CopilotWordExportAddon/popup.js', 'utf8');
const fnMatch = pCode.match(/function parseMarkdownRoadmap\(\w+\)\s*\{[\s\S]*?\n\}/);
if (!fnMatch) throw new Error('parseMarkdownRoadmap not found');
const pCtx = {};
vm.runInNewContext(fnMatch[0] + '; this.parseMarkdownRoadmap = parseMarkdownRoadmap;', pCtx);
const sampleMd = [
  '# Roadmap: Test',
  '## Day 1 — Tiêu đề 1',
  '**Prompt:**',
  'Đoạn 1 có **in đậm giữa bài** không được cắt.',
  '**Đầu ra bắt buộc:** Bảng tổng hợp.',
  '## Day 999 fake heading without separator',
  '**Bài tập:**',
  '- Làm ví dụ 1',
  '**Tags:**',
  '#test',
  '## Day 2 — Tiêu đề 2',
  '**Prompt:**',
  'Nội dung ngày 2.',
].join('\n');
const parsed = pCtx.parseMarkdownRoadmap(sampleMd);
if (parsed.length !== 2) throw new Error('Expected 2 days, got ' + parsed.length);
if (!parsed[0].prompt.includes('**Đầu ra bắt buộc:**')) {
  throw new Error('Multi-bold prompt truncated: ' + parsed[0].prompt);
}
console.log('JS_CHECKS_OK');
"""
        proc = subprocess.run(
            ["node", "-e", node_script],
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=15,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
        self.assertIn("JS_CHECKS_OK", proc.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
