"""Tests for AskCpl Phase 3: Lesson Parser, 4-Tier Visual Pipeline, Legacy Importer, and Seamless Addon<->API Switching."""

from __future__ import annotations

import base64
import io
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from auto_ai_worker import run_unified_course_builder
from curriculum_schema import normalize_curriculum, save_curriculum
from legacy_importer import import_legacy_course
from lesson_schema import (
    load_canonical_day,
    load_session_meta,
    parse_structured_lesson,
    sanitize_mermaid_code,
)
from prompt_adapter import END_MARKER
from visual_pipeline import (
    ahash_similarity,
    compress_to_webp,
    enrich_lesson_visuals,
    is_junk_image_meta,
    load_media_manifest,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _make_test_png_bytes(color=(30, 120, 210), size=(320, 240)) -> bytes:
    """Create a realistic high-entropy PNG (~80KB > 5KB threshold) so it passes real size & dimension filters."""
    import random
    rng = random.Random(color[0] * 1000 + color[1] * 10 + color[2])
    raw_rgb = bytes(rng.getrandbits(8) for _ in range(size[0] * size[1] * 3))
    img = Image.frombytes("RGB", size, raw_rgb)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


class FakeHybridTransport:
    """Simulates Day 1 on Web Gemini (OK + image), Day 2 refused on Gemini, then repaired on Grok/API."""

    def __init__(self, fail_day2: bool = True, provider_override: str | None = None):
        self.fail_day2 = fail_day2
        self.provider_override = provider_override
        self.calls: list[int] = []

    def generate(self, prompt, **kwargs):
        day = int(kwargs.get("day") or 1)
        self.calls.append(day)
        if day == 2 and self.fail_day2:
            return {
                "ok": False,
                "text": "I cannot assist with this topic due to safety policy.",
                "html": "",
                "images": [],
                "backend": "web_addon",
                "provider": "gemini",
                "refusal_detected": True,
                "error": "policy_refusal",
            }
        png_b64 = base64.b64encode(_make_test_png_bytes((20 + day * 40, 100, 180))).decode("ascii")
        if day == 2:
            md = f"""<!-- SECTION:SUMMARY -->
- Trọng tâm Thuế giá trị gia tăng đầu ra TK 3331 khi xuất hóa đơn điện tử bán hàng theo nghị định hiện hành.
<!-- SECTION:CORE -->
Thuế GTGT đầu ra phản ánh nghĩa vụ nộp ngân sách nhà nước khi doanh nghiệp chuyển giao quyền sở hữu hàng hóa dịch vụ chịu thuế suất 8% hoặc 10%. Cần đối chiếu tờ khai quý 01/GTGT và sổ chi tiết công nợ khách hàng.
<!-- SECTION:EXAMPLES -->
Tình huống xuất hóa đơn GTGT cho đơn hàng tư vấn phần mềm:
- Doanh thu chưa thuế: 250.000.000 VNĐ, thuế suất 10% = 25.000.000 VNĐ
- Hạch toán: Nợ TK 131: 275.000.000 / Có TK 511: 250.000.000 / Có TK 3331: 25.000.000 VNĐ.
<!-- SECTION:DIAGRAM -->
```mermaid
flowchart TD
    A[Hóa đơn điện tử] --> B[Kê khai TK 3331]
    B --> C[Khấu trừ TK 133]
```
<!-- SECTION:WARNINGS -->
Cảnh báo pháp lý: kiểm tra hiệu lực Luật Thuế GTGT và quy định giảm thuế 2026 tại Việt Nam.
<!-- SECTION:EXERCISES -->
Bài tập: Xác định số thuế phải nộp khi đầu ra 40 triệu, đầu vào được khấu trừ 15 triệu.
Đáp án: Nộp NSNN = 25 triệu VNĐ (Nợ TK 3331 / Có TK 133: 15tr; Nợ TK 3331 / Có TK 112: 25tr).
<!-- SECTION:FLASHCARDS -->
Q: TK 3331 dùng để phản ánh gì? | A: Thuế GTGT đầu ra phải nộp ngân sách nhà nước.
Q: Khi nào được khấu trừ TK 133? | A: Có hóa đơn hợp pháp và chứng từ thanh toán không dùng tiền mặt đúng hạn mức.
<!-- SECTION:GLOSSARY -->
- **Thuế GTGT đầu ra**: Khoản thuế gián thu tính trên doanh số bán hàng thu hộ nhà nước.
- **Khấu trừ thuế**: Bù trừ số thuế đầu vào hợp lệ với nghĩa vụ thuế đầu ra trong kỳ.
<!-- SECTION:VISUAL_QUERIES -->
- value added tax invoice ledger
- tax reconciliation diagram
{END_MARKER}"""
        elif day == 3:
            md = f"""<!-- SECTION:SUMMARY -->
- Quy trình khóa sổ cuối kỳ và lập Báo cáo kết quả hoạt động kinh doanh qua tài khoản xác định kết quả TK 911.
<!-- SECTION:CORE -->
Cuối kỳ kế toán, toàn bộ doanh thu thuần, thu nhập khác, chi phí bán hàng và chi phí quản lý doanh nghiệp được kết chuyển sang TK 911 để xác định lợi nhuận kế toán trước thuế và thuế TNDN hiện hành TK 8211.
<!-- SECTION:EXAMPLES -->
Ví dụ kết chuyển xác định lợi nhuận quý IV:
- Kết chuyển doanh thu: Nợ TK 511 / Có TK 911: 900.000.000 VNĐ
- Kết chuyển chi phí quản lý: Nợ TK 911 / Có TK 642: 140.000.000 VNĐ
- Lợi nhuận sau thuế chuyển sang TK 4212 để phân phối cổ tức.
<!-- SECTION:DIAGRAM -->
```mermaid
flowchart TD
    A[Khóa sổ TK 511 và 642] --> B[Tổng hợp TK 911]
    B --> C[Lập Báo cáo KQKD]
```
<!-- SECTION:WARNINGS -->
Cảnh báo: kiểm tra chế độ kế toán TT200 và kỳ quyết toán thuế TNDN năm 2026.
<!-- SECTION:EXERCISES -->
Bài tập: Thực hiện bút toán kết chuyển lỗ 30 triệu cuối năm tài chính.
Đáp án: Nợ TK 4212: 30tr / Có TK 911: 30tr.
<!-- SECTION:FLASHCARDS -->
Q: TK 911 có số dư cuối kỳ không? | A: Không, TK 911 luôn kết chuyển hết sang TK 421.
Q: Mục đích Báo cáo KQKD là gì? | A: Phản ánh doanh thu, chi phí và lãi lỗ trong một kỳ kế toán.
<!-- SECTION:GLOSSARY -->
- **Kết chuyển cuối kỳ**: Thao tác đưa số dư tài khoản doanh thu và chi phí về 0 qua TK 911.
- **Lợi nhuận sau thuế**: Phần lãi ròng còn lại sau khi trừ chi phí thuế TNDN hiện hành.
<!-- SECTION:VISUAL_QUERIES -->
- financial closing income statement
- trial balance closing entries
{END_MARKER}"""
        else:
            md = f"""<!-- SECTION:SUMMARY -->
- Mục tiêu cụ thể Day {day}: nắm vững quy trình và kiểm chứng kết quả.
<!-- SECTION:CORE -->
Nội dung cốt lõi chi tiết cho Day {day}. Giải thích bản chất từng bước rõ ràng.
<!-- SECTION:EXAMPLES -->
Ví dụ thực tế Day {day}:
- Input: Doanh thu 180.000.000 VNĐ, Giá vốn 120.000.000 VNĐ
- Định khoản: Nợ TK 632 / Có TK 156: 120.000.000 VNĐ
- Output: Lợi nhuận gộp = 60.000.000 VNĐ.
<!-- SECTION:DIAGRAM -->
```mermaid
flowchart TD
    A[Chứng từ (Hóa đơn)] --> B[Định khoản Nợ/Có]
    B --> C[Báo cáo KQKD]
```
<!-- SECTION:WARNINGS -->
Cảnh báo: kiểm tra hiệu lực Thông tư 200/2014/TT-BTC và luật thuế năm 2026.
<!-- SECTION:EXERCISES -->
Bài tập: Lập định khoản cho lô hàng 50 triệu.
Đáp án: Nợ TK 632: 50tr / Có TK 156: 50tr.
<!-- SECTION:FLASHCARDS -->
Q: TK 632 dùng để phản ánh gì? | A: Giá vốn hàng bán trong kỳ.
Q: Lợi nhuận gộp tính thế nào? | A: Doanh thu thuần trừ Giá vốn hàng bán.
<!-- SECTION:GLOSSARY -->
- **Giá vốn hàng bán**: Tổng chi phí trực tiếp tạo ra hàng hóa đã bán.
- **Định khoản**: Ghi nhận nghiệp vụ đồng thời vào bên Nợ và bên Có tài khoản.
<!-- SECTION:VISUAL_QUERIES -->
- double entry bookkeeping
- income statement
{END_MARKER}"""
        return {
            "ok": True,
            "text": md,
            "html": "",
            "images": [{"b64": png_b64, "mime": "image/png", "alt": f"Minh họa Day {day}", "width": 320, "height": 240}],
            "backend": "gemini_api" if self.provider_override == "gemini-api" else "web_addon",
            "provider": self.provider_override or "gemini",
            "refusal_detected": False,
            "error": None,
        }


class TestPhase3LessonVisualAndSeamlessSwitch(unittest.TestCase):
    def test_lesson_parser_extracts_sections_mermaid_flashcards_glossary(self):
        raw = FakeHybridTransport().generate("p", day=1)["text"]
        rec = parse_structured_lesson(raw, day_meta={"day": 1, "title": "Giá vốn & KQKD"})
        self.assertEqual(len(rec["mermaid_blocks"]), 1)
        self.assertIn('A["Chứng từ (Hóa đơn)"]', rec["mermaid_blocks"][0])  # auto-quoted parens!
        self.assertEqual(len(rec["flashcards"]), 2)
        self.assertEqual(len(rec["glossary"]), 2)
        self.assertEqual(rec["visual_queries"], ["double entry bookkeeping", "income statement"])
        self.assertIn('<div class="mermaid">', rec["html"])
        self.assertNotIn("SECTION:VISUAL_QUERIES", rec["html"])

    def test_visual_pipeline_filters_junk_dedupes_ahash_compresses_webp_and_svg_fallback(self):
        self.assertTrue(is_junk_image_meta(alt="user avatar icon", width=300, height=300))
        self.assertTrue(is_junk_image_meta(alt="good photo", width=80, height=80))
        self.assertFalse(is_junk_image_meta(alt="accounting ledger", width=400, height=300, nbytes=12000, mime="image/png"))

        raw_png = _make_test_png_bytes()
        webp_bytes, ext, w, h, ah = compress_to_webp(raw_png)
        self.assertEqual(ext, "webp")
        self.assertEqual((w, h), (320, 240))
        self.assertEqual(len(ah), 256)
        self.assertAlmostEqual(ahash_similarity(ah, ah), 1.0)

        with TemporaryDirectory() as tmp:
            b64 = base64.b64encode(raw_png).decode("ascii")
            rec = {"day": 1, "title": "Bài test ảnh", "chapter_title": "Chương 1", "mermaid_blocks": [], "visual_queries": []}
            # Pass 2 identical images + 1 junk icon -> must keep ONLY 1 unique WebP!
            assets = enrich_lesson_visuals(
                tmp, rec,
                web_images=[
                    {"b64": b64, "mime": "image/png", "alt": "chart 1", "width": 320, "height": 240},
                    {"b64": b64, "mime": "image/png", "alt": "chart 1 duplicate", "width": 320, "height": 240},
                    {"b64": b64, "mime": "image/png", "alt": "small icon", "width": 64, "height": 64},
                ],
                enable_wikimedia=False,
            )
            self.assertEqual(len(assets), 1)
            self.assertEqual(assets[0]["source"], "web")
            self.assertTrue((Path(tmp) / assets[0]["rel_path"]).is_file())
            manifest = load_media_manifest(tmp)
            self.assertIn(assets[0]["id"], manifest["items"])

            # Day 2 has 0 images & 0 mermaid -> Tier 4 SVG visual card fallback fires!
            rec2 = {"day": 2, "title": "Quy trình lọc nước", "chapter_title": "Chương 1", "summary": "- Bước 1: Lắng\n- Bước 2: Lọc than", "mermaid_blocks": []}
            assets2 = enrich_lesson_visuals(tmp, rec2, web_images=[], enable_wikimedia=False, enable_svg_card_fallback=True)
            self.assertEqual(len(assets2), 1)
            self.assertEqual(assets2[0]["source"], "svg_card")
            self.assertTrue((Path(tmp) / assets2[0]["rel_path"]).read_text(encoding="utf-8").startswith("<svg"))

    def test_seamless_addon_to_api_and_repair_mode_plus_legacy_importer(self):
        with TemporaryDirectory() as tmp:
            curr_path = Path(tmp) / "curriculum.json"
            out_dir = Path(tmp) / "course_out"
            curr = normalize_curriculum({
                "course": {"title": "Kế toán thử nghiệm", "domain": "Kế toán doanh nghiệp TT200", "minutes_per_day": 45},
                "chapters": [{
                    "chapter_id": "ch1",
                    "title": "Chương 1: Hạch toán",
                    "units": [{
                        "unit_id": "u1",
                        "title": "Nghiệp vụ cơ bản",
                        "days": [
                            {"day": 1, "topic_id": "d1", "title": "Giá vốn hàng bán", "deliverable": "Bút toán TK 632", "definition_of_done": ["Khớp số"]},
                            {"day": 2, "topic_id": "d2", "title": "Thuế GTGT đầu ra", "deliverable": "Bút toán TK 3331", "definition_of_done": ["Khớp thuế"]},
                            {"day": 3, "topic_id": "d3", "title": "Lập BCTC cuối kỳ", "deliverable": "Bảng KQKD", "definition_of_done": ["Cân đối"]},
                        ],
                    }],
                }],
            })
            save_curriculum(curr_path, curr)

            # Pass 1: Run Days 1..2 on Web Gemini (Day 1 OK, Day 2 refused; MCP fallback disabled to verify refusal state + Grok repair!)
            t_gem = FakeHybridTransport(fail_day2=True, provider_override="gemini")
            r1 = run_unified_course_builder(
                str(curr_path), str(out_dir), lambda m: None,
                transport_mode="web_addon", end_day=2, enable_wikimedia=False,
                enable_mcp_fallback=False, transport_override=t_gem,
            )
            self.assertEqual(r1["processed"], 1)
            self.assertEqual(r1["failed_days"], [2])
            d2_refused = load_canonical_day(out_dir, 2)
            self.assertEqual(d2_refused["provenance"]["status"], "refused")
            self.assertIn("W_POLICY_REFUSAL", {w["code"] for w in d2_refused["warnings"]})

            # Pass 2: Repair ONLY refused day using Grok (Day 1 MUST NOT be re-run!)
            t_grok = FakeHybridTransport(fail_day2=False, provider_override="grok")
            r2 = run_unified_course_builder(
                str(curr_path), str(out_dir), lambda m: None,
                transport_mode="web_addon", repair_warning_codes=["W_POLICY_REFUSAL"],
                enable_wikimedia=False, transport_override=t_grok,
            )
            self.assertEqual(t_grok.calls, [2])  # ONLY Day 2 re-ran!
            self.assertEqual(load_canonical_day(out_dir, 2)["provenance"]["provider"], "grok")

            # Pass 3: Switch to Gemini API and resume -> skips Day 1 & 2, runs ONLY Day 3!
            t_api = FakeHybridTransport(fail_day2=False, provider_override="gemini-api")
            r3 = run_unified_course_builder(
                str(curr_path), str(out_dir), lambda m: None,
                transport_mode="gemini_api", enable_wikimedia=False, transport_override=t_api,
            )
            self.assertEqual(t_api.calls, [3])
            self.assertEqual(r3["skipped"], 2)
            self.assertEqual(r3["processed"], 1)
            meta = load_session_meta(out_dir)
            self.assertEqual(meta["days"]["1"]["provider"], "gemini")
            self.assertEqual(meta["days"]["2"]["provider"], "grok")
            self.assertEqual(meta["days"]["3"]["provider"], "gemini-api")
            # Session meta is tiny & contains zero HTML
            meta_text = (out_dir / "data" / "state" / "session_meta.json").read_text(encoding="utf-8")
            self.assertNotIn("<div", meta_text)

            # Test Legacy Importer on an old Addon folder
            legacy_dir = Path(tmp) / "old_addon_export"
            legacy_dir.mkdir()
            (legacy_dir / "day_1.html").write_text(
                '<!doctype html><html><body><header><h1>Day 1 — Bài cũ từ Addon</h1></header>'
                '<div class="content"><p>Nội dung bài cũ rất chi tiết.</p></div></body></html>',
                encoding="utf-8",
            )
            imp = import_legacy_course(legacy_dir)
            self.assertTrue(imp["ok"])
            self.assertEqual(imp["imported"], 1)
            self.assertEqual(load_canonical_day(legacy_dir, 1)["provenance"]["backend"], "legacy_import")

    def test_unfenced_mermaid_and_trailing_visual_queries_recovery(self):
        """Reproduces real Gemini Day 1/2 output where innerText stripped ```mermaid fences & HTML comments."""
        from lesson_schema import parse_structured_lesson, recover_lesson_visual_metadata

        raw_gemini_inner_text = (
            "Hiểu rõ kiến trúc phần cứng CPU, Cache, RAM, SSD.\n\n"
            "Đoạn mã\n"
            "flowchart TD\n"
            "    subgraph STORAGE[\"1. Lưu trữ\"]\n"
            "        SSD[\"Ổ cứng SSD<br/>(Non-Volatile)\"]\n"
            "    end\n\n"
            "    subgraph MEMORY[\"2. Bộ nhớ chính\"]\n"
            "        RAM[\"Thanh RAM (DRAM)\"]\n"
            "    end\n"
            "    SSD -->|\"Nạp OS\"| RAM\n\n"
            "Giải thích chi tiết bên dưới về luồng thực thi lệnh.\n\n"
            "Von Neumann architecture diagram\n"
            "Memory hierarchy pyramid CPU cache RAM storage\n\n"
            "[HOÀN_TẤT_BÀI]"
        )
        # 1. Fresh parse via parse_structured_lesson automatically wraps Mermaid & extracts queries
        rec = parse_structured_lesson(raw_gemini_inner_text, day_meta={"day": 1, "title": "CPU RAM SSD"})
        self.assertEqual(len(rec["mermaid_blocks"]), 1)
        self.assertIn("flowchart TD", rec["mermaid_blocks"][0])
        self.assertIn("SSD", rec["mermaid_blocks"][0])
        self.assertIn("RAM", rec["mermaid_blocks"][0])
        self.assertIn('<div class="mermaid">', rec["html"])
        self.assertIn("Von Neumann architecture diagram", rec["visual_queries"])
        self.assertNotIn("Von Neumann architecture diagram", rec["html"])

        # 2. Legacy saved record with empty mermaid_blocks recovers in-place via recover_lesson_visual_metadata
        old_rec = {
            "day": 1,
            "title": "CPU RAM SSD",
            "markdown": raw_gemini_inner_text,
            "html": "<p>plain</p>",
            "mermaid_blocks": [],
            "visual_queries": ["cpu ram os architecture diagram"],
        }
        changed = recover_lesson_visual_metadata(old_rec)
        self.assertTrue(changed)
        self.assertEqual(len(old_rec["mermaid_blocks"]), 1)
        self.assertIn('<div class="mermaid">', old_rec["html"])
        self.assertEqual(old_rec["visual_queries"][0], "Von Neumann architecture diagram")

    def test_wikimedia_commons_search_mock_downloads_and_converts_webp(self):
        from unittest.mock import patch
        from PIL import Image
        import io
        from visual_pipeline import enrich_lesson_visuals

        # Build a valid 320x240 PNG image in memory (>5KB)
        img = Image.new("RGB", (320, 240), (30, 80, 160))
        for x in range(0, 320, 4):
            for y in range(0, 240, 4):
                img.putpixel((x, y), ((x * 7) % 255, (y * 11) % 255, ((x + y) * 5) % 255))
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        png_bytes = buf.getvalue()
        self.assertGreaterEqual(len(png_bytes), 5120)

        class _FakeResp:
            def __init__(self, status_code=200, json_data=None, content=b"", content_type="application/json"):
                self.status_code = status_code
                self._json = json_data
                self.content = content
                self.headers = {"content-type": content_type}

            def json(self):
                return self._json

        def _fake_get(url, params=None, headers=None, timeout=12):
            if "commons.wikimedia.org/w/api.php" in url:
                return _FakeResp(json_data={
                    "query": {
                        "pages": {
                            "1": {
                                "index": 1,
                                "title": "File:Von_Neumann_Architecture.svg",
                                "imageinfo": [{
                                    "mime": "image/svg+xml",
                                    "thumburl": "https://upload.wikimedia.org/thumb/Von_Neumann_Architecture.svg/640px-Von_Neumann_Architecture.svg.png",
                                    "thumbwidth": 640,
                                    "thumbheight": 480,
                                    "descriptionurl": "https://commons.wikimedia.org/wiki/File:Von_Neumann_Architecture.svg",
                                    "extmetadata": {
                                        "LicenseShortName": {"value": "CC BY-SA 4.0"},
                                        "Artist": {"value": "<a href='#'>Kapooht</a>"},
                                    },
                                }],
                            }
                        }
                    }
                })
            if "upload.wikimedia.org" in url:
                return _FakeResp(content=png_bytes, content_type="image/png")
            return _FakeResp(status_code=404)

        with TemporaryDirectory() as tmp:
            day_rec = {
                "day": 1,
                "title": "CPU, RAM & Von Neumann",
                "chapter_title": "Chương 1",
                "visual_queries": ["Von Neumann architecture diagram"],
                "mermaid_blocks": ["flowchart TD\nA[CPU] --> B[RAM]"],
                "visual_assets": [],
            }
            with patch("visual_pipeline.requests.get", side_effect=_fake_get):
                assets = enrich_lesson_visuals(tmp, day_rec, enable_wikimedia=True, enable_svg_card_fallback=True)
            self.assertEqual(len(assets), 1)
            self.assertEqual(assets[0]["source"], "wiki")
            self.assertIn("CC BY-SA 4.0", assets[0]["license"])
            self.assertIn("Wikimedia Commons", assets[0]["credit"])
            self.assertTrue((Path(tmp) / assets[0]["rel_path"]).is_file())

    def test_dom_proof_bracket_sections_katex_cleanup_code_wrap_and_plain_glossary(self):
        from lesson_schema import clean_broken_katex_artifacts, parse_structured_lesson, recover_lesson_visual_metadata
        from visual_pipeline import expand_visual_queries, is_junk_image_meta

        # 1. DOM-proof ## [SECTION:...] markers + early VISUAL_QUERIES
        modern_md = f"""## [SECTION:SUMMARY] Tóm tắt & Mục tiêu
- Nắm vững hệ nhị phân và thập lục phân.
## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa
- binary number system diagram
- hexadecimal conversion table
- byte 8 bits structure
## [SECTION:CORE] Kiến thức cốt lõi & Bản chất
Giải thích chi tiết hệ cơ số 2 và 16.
## [SECTION:EXAMPLES] Ví dụ Minh họa Thực tế
Input: 255 -> Output: 0xFF.
## [SECTION:FLASHCARDS] Thẻ Ghi nhớ nhanh
Q: 1 Byte gồm mấy bit? | A: 8 bit (256 trạng thái).
## [SECTION:GLOSSARY] Thuật ngữ Cốt lõi
- **Nibble**: Cụm 4 bit nhị phân tương ứng chính xác 1 ký tự Hex.
{END_MARKER}"""
        rec = parse_structured_lesson(modern_md, day_meta={"day": 2, "title": "Binary & Hex"})
        self.assertIn("summary", rec["sections"])
        self.assertIn("core", rec["sections"])
        self.assertIn("examples", rec["sections"])
        self.assertEqual(len(rec["visual_queries"]), 3)
        self.assertNotIn("binary number system diagram", rec["html"])
        self.assertNotIn("[SECTION:", rec["html"])
        self.assertEqual(len(rec["glossary"]), 1)
        self.assertEqual(rec["glossary"][0]["term"], "Nibble")

        # 2. Legacy Gemini output: broken KaTeX stack + unfenced Python block + plain Glossary after Q:|A:
        legacy_day2 = (
            "Và xử lý ngay đầu hàm main():\n\n"
            "Python\n"
            "    if args.gb_to_gib is not None:\n"
            "        total_bytes = args.gb_to_gib * (10**9)\n"
            "        return\n\n"
            "Q: Tại sao 1 ký tự Hex ứng với 4 bit? | A: Vì \n16\n=\n2\n4\n16=2\n4\n, nên 4 bit biểu diễn 16 trạng thái.\n"
            "Q: Dải số nguyên có dấu \n𝑁\nN bit là gì? | A: Từ -128 đến +127.\n\n"
            "Bit (Binary Digit): Đơn vị lưu trữ thông tin nhỏ nhất trong máy tính, chỉ nhận giá trị 0 hoặc 1.\n\n"
            "Byte: Đơn vị dữ liệu cơ bản gồm 8 bit gộp lại,\n\n"
            "có khả năng biểu diễn 256 giá trị khác nhau.\n"
        )
        cleaned = clean_broken_katex_artifacts(legacy_day2)
        self.assertIn("16=2^4", cleaned)
        self.assertIn("N bit là gì?", cleaned)
        old_rec = {"day": 2, "title": "Hex", "markdown": legacy_day2, "html": "", "flashcards": [], "glossary": [], "visual_queries": []}
        self.assertTrue(recover_lesson_visual_metadata(old_rec, day_meta={"keywords": ["binary", "hex", "bytes"]}))
        self.assertIn("```python", old_rec["markdown"])
        self.assertIn("16=2^4", old_rec["flashcards"][0]["a"])
        self.assertEqual(len(old_rec["glossary"]), 2)
        self.assertEqual(old_rec["glossary"][0]["term"], "Bit (Binary Digit)")
        self.assertIn("256 giá trị", old_rec["glossary"][1]["definition"])

        # 3. Compound query expansion & junk executable filter
        expanded = expand_visual_queries(["binary hex bytes architecture diagram"], keywords=["binary", "hex", "bytes"])
        self.assertGreaterEqual(len(expanded), 3)
        self.assertTrue(any("binary" in q.lower() for q in expanded))
        self.assertTrue(any("hex" in q.lower() for q in expanded))
        self.assertTrue(is_junk_image_meta(alt="Binary executable file2", width=500, height=400))

    def test_smart_tail_continuation_repair_preserves_long_lesson(self):
        """When Day 2 has >=3,000 chars missing [HOÀN_TẤT_BÀI], repair mode appends ONLY the missing tail!"""
        from lesson_schema import save_canonical_day

        class TailOnlyTransport:
            def __init__(self):
                self.prompts: list[str] = []

            def generate(self, prompt, **kwargs):
                self.prompts.append(prompt)
                return {
                    "ok": True,
                    "text": (
                        "từ 0 đến 255 hoặc từ -128 đến +127).\n\n"
                        "- **Hexadecimal (Hệ thập lục phân)**: Hệ đếm cơ số 16 dùng các ký tự 0-9 và A-F.\n\n"
                        f"{END_MARKER}"
                    ),
                    "html": "",
                    "images": [],
                    "backend": "web_addon",
                    "provider": "gemini",
                }

        with TemporaryDirectory() as tmp:
            curr_path = Path(tmp) / "cur.json"
            out_dir = Path(tmp) / "out"
            curr = normalize_curriculum({
                "course": {"title": "CS0 Test", "domain": "Python"},
                "chapters": [{
                    "chapter_id": "c1",
                    "title": "Chương 1",
                    "units": [{
                        "unit_id": "u1",
                        "title": "Unit 1",
                        "days": [{"day": 2, "topic_id": "d2", "title": "Hệ Nhị Phân & Hex", "deliverable": "CLI converter", "definition_of_done": ["Chạy đúng"]}],
                    }],
                }],
            })
            save_curriculum(curr_path, curr)

            long_body = (
                "## [SECTION:SUMMARY] Tóm tắt\n- Hiểu rõ Binary & Hex.\n"
                "## [SECTION:CORE] Bản chất\n" + ("Phân tích chi tiết bit và byte trong bộ nhớ máy tính. " * 65) + "\n"
                "## [SECTION:EXAMPLES] Ví dụ\nInput: 255 -> Output: 0xFF.\n"
                "## [SECTION:DIAGRAM] Sơ đồ\n```mermaid\nflowchart TD\nA[Bit] --> B[Byte]\n```\n"
                "## [SECTION:FLASHCARDS]\nQ: 1 Byte mấy bit? | A: 8 bit.\n"
                "## [SECTION:GLOSSARY]\n- **Byte**: Đơn vị gồm 8 bit (biểu diễn 256 giá trị "
            )
            self.assertGreaterEqual(len(long_body), 3000)
            save_canonical_day(out_dir, {
                "schema_version": 2,
                "day": 2,
                "chapter_id": "c1",
                "chapter_title": "Chương 1",
                "unit_id": "u1",
                "title": "Hệ Nhị Phân & Hex",
                "markdown": long_body,
                "html": "<p>partial</p>",
                "mermaid_blocks": ["flowchart TD\nA[Bit] --> B[Byte]"],
                "flashcards": [{"q": "1 Byte mấy bit?", "a": "8 bit."}],
                "glossary": [],
                "visual_queries": [],
                "visual_assets": [],
                "warnings": [{"code": "W_TRUNCATED_OR_BAD_ENC", "severity": "error", "message": "Thiếu [HOÀN_TẤT_BÀI]"}],
                "provenance": {"backend": "web_addon", "provider": "gemini", "status": "warning"},
            })

            t_tail = TailOnlyTransport()
            summary = run_unified_course_builder(
                str(curr_path), str(out_dir), lambda m: None,
                transport_mode="web_addon",
                repair_warning_codes=["W_TRUNCATED_OR_BAD_ENC"],
                enable_wikimedia=False,
                transport_override=t_tail,
            )
            self.assertEqual(summary["processed"], 1)
            self.assertEqual(len(t_tail.prompts), 1)
            self.assertIn("BỐI CẢNH SỬA ĐUÔI BÀI HỌC", t_tail.prompts[0])
            repaired = load_canonical_day(out_dir, 2)
            self.assertEqual(repaired["provenance"]["status"], "complete")
            self.assertEqual(repaired["warnings"], [])
            self.assertIn(END_MARKER, repaired["markdown"])
            self.assertIn("Phân tích chi tiết bit và byte", repaired["markdown"])
            self.assertGreaterEqual(len(repaired["glossary"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
