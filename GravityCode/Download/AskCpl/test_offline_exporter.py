"""Tests for AskCpl Phase 4: Offline Knowledge Studio Exporter (0-CDN, lazy day loading, ZIP, Markdown)."""

from __future__ import annotations

import json
import re
import sys
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

from auto_ai_worker import run_unified_course_builder
from curriculum_schema import normalize_curriculum, save_curriculum
from offline_exporter import (
    export_course_markdown,
    export_offline_studio,
    export_portable_zip,
)
from test_visual_and_lesson import FakeHybridTransport

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


class TestOfflineStudioExporter(unittest.TestCase):
    def test_full_offline_bundle_has_zero_cdn_lazy_days_and_portable_zip(self):
        with TemporaryDirectory() as tmp:
            curr_path = Path(tmp) / "curriculum.json"
            out_dir = Path(tmp) / "studio_course"
            curr = normalize_curriculum({
                "course": {"title": "Kinh doanh & Dòng tiền Thực chiến", "domain": "Kinh doanh khởi nghiệp", "minutes_per_day": 45},
                "chapters": [{
                    "chapter_id": "ch1",
                    "title": "Chương 1: Đơn vị Kinh tế (Unit Economics)",
                    "units": [{
                        "unit_id": "u1",
                        "title": "CAC, LTV & Điểm hòa vốn",
                        "days": [
                            {"day": 1, "topic_id": "d1", "title": "Tính biên lợi nhuận gộp", "deliverable": "Bảng tính biên gộp", "definition_of_done": ["Khớp công thức"]},
                            {"day": 2, "topic_id": "d2", "title": "Tính điểm hòa vốn & dòng tiền", "deliverable": "Bảng điểm hòa vốn", "definition_of_done": ["Khớp số"]},
                        ],
                    }],
                }],
            })
            save_curriculum(curr_path, curr)

            transport = FakeHybridTransport(fail_day2=False, provider_override="grok")
            run_res = run_unified_course_builder(
                str(curr_path), str(out_dir), lambda m: None,
                transport_mode="web_addon", enable_wikimedia=False, transport_override=transport,
            )
            self.assertTrue(run_res["ok"])
            self.assertEqual(run_res["processed"], 2)

            exp = export_offline_studio(out_dir)
            self.assertTrue(exp["ok"])
            self.assertEqual(exp["generated_days"], 2)

            # 1. Verify all essential offline shell & dual-mode data files exist
            for rel in (
                "index.html", "app.js", "style.css", "mermaid_lite.js", "sw.js", "manifest.json",
                "data/course_manifest.json", "data/course_manifest.js",
                "data/warnings_report.json", "data/warnings_report.js",
                "data/glossary.json", "data/glossary.js",
                "data/search_index.json", "data/search_index.js",
                "data/days/day_0001.json", "data/days/day_0001.js",
                "data/days/day_0002.json", "data/days/day_0002.js",
            ):
                self.assertTrue((out_dir / rel).is_file(), f"Missing expected offline asset: {rel}")

            # 2. Verify ZERO external CDN references in shell files
            cdn_re = re.compile(r"https?://(?:cdnjs|cdn\.jsdelivr|unpkg|fonts\.googleapis|ajax\.googleapis)", re.IGNORECASE)
            for fname in ("index.html", "app.js", "style.css", "mermaid_lite.js"):
                txt = (out_dir / fname).read_text(encoding="utf-8")
                self.assertIsNone(cdn_re.search(txt), f"External CDN URL leaked into {fname}")

            # 3. Verify course_manifest stays lightweight (NO full HTML embedded!)
            manifest_txt = (out_dir / "data" / "course_manifest.json").read_text(encoding="utf-8")
            self.assertNotIn('<div class="mermaid">', manifest_txt)
            manifest = json.loads(manifest_txt)
            self.assertEqual(manifest["stats"]["generated_days"], 2)
            self.assertGreaterEqual(manifest["stats"]["total_flashcards"], 4)
            self.assertGreaterEqual(manifest["stats"]["total_glossary"], 2)

            # 4. Verify portable ZIP & consolidated Markdown book
            zip_file = export_portable_zip(out_dir)
            self.assertTrue(zip_file.is_file())
            with zipfile.ZipFile(zip_file, "r") as zf:
                names = zf.namelist()
                self.assertTrue(any(n.endswith("/index.html") for n in names))
                self.assertTrue(any(n.endswith("/data/days/day_0001.js") for n in names))
                self.assertTrue(any("/media/d0001/" in n for n in names))

            book_md = export_course_markdown(out_dir)
            self.assertTrue(book_md.is_file())
            book_text = book_md.read_text(encoding="utf-8")
            self.assertIn("## Day 1 —", book_text)
            self.assertIn("## Day 2 —", book_text)

    def test_multi_module_unified_studio_exports_modules_and_filter(self):
        with TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "unified_studio"
            curr = normalize_curriculum({
                "course": {"title": "Python Toàn Diện 1 Thư Mục", "domain": "Python", "minutes_per_day": 60},
                "chapters": [
                    {
                        "chapter_id": "ch1",
                        "module_id": "k1_core",
                        "module_title": "Khóa 1: Python Lõi",
                        "title": "Chương 1: CS0 & Biến",
                        "units": [{"unit_id": "u1", "title": "Biến", "days": [{"day": 1, "topic_id": "d1", "title": "Biến Python"}]}],
                    },
                    {
                        "chapter_id": "ch2",
                        "module_id": "k2_ai",
                        "module_title": "Khóa 2: AI & LLM",
                        "title": "Chương 2: Transformer",
                        "units": [{"unit_id": "u2", "title": "Attention", "days": [{"day": 2, "topic_id": "d2", "title": "Self-Attention"}]}],
                    },
                ],
            })
            exp = export_offline_studio(out_dir, curriculum=curr)
            self.assertTrue(exp["ok"])
            manifest = json.loads((out_dir / "data" / "course_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["stats"]["total_modules"], 2)
            self.assertEqual(len(manifest["modules"]), 2)
            self.assertEqual(manifest["modules"][0]["module_id"], "k1_core")
            self.assertEqual(manifest["modules"][1]["module_id"], "k2_ai")
            self.assertEqual(manifest["chapters"][1]["module_id"], "k2_ai")
            html = (out_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="filterModule"', html)
            self.assertIn('id="toggleAllChaptersBtn"', html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
