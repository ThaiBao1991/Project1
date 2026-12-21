"""Comprehensive automated test suite for PDFsam Py core, config, job I/O, and CLI."""

from __future__ import annotations

import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import pymupdf
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.config import ConfigManager
from app.core.extra_ops import (
    add_attachment,
    compress_pdfs,
    decrypt_pdfs,
    delete_attachment,
    encrypt_pdfs,
    extract_attachments,
    images_to_pdf,
    list_attachments,
    pdf_to_images,
    update_metadata,
)
from app.core.job_io import (
    load_environment,
    load_file_list_csv,
    load_file_list_xml,
    save_environment,
    save_file_list_xml,
)
from app.core.page_ranges import parse_page_selection, parse_split_after_pages
from app.core.pdf_ops import (
    MergeItem,
    PageSpec,
    alternate_mix_pdfs,
    compose_pages,
    estimate_split_count,
    merge_pdfs,
    rotate_pdfs,
    split_pdf,
)
from app.core.pdf_utils import inspect_pdf, open_pdf
from app.core.prefix_parser import format_output_name


def _create_sample_pdf(
    path: str,
    num_pages: int = 4,
    label: str = "Doc",
    with_toc: bool = False,
    with_big_image: bool = False,
    with_widget: bool = False,
    password: str = "",
) -> str:
    doc = pymupdf.open()
    for i in range(num_pages):
        page = doc.new_page(width=400, height=560)
        page.insert_text((40, 60), f"{label} - Page {i + 1}", fontsize=14)
        if with_big_image:
            # Create noisy/textured RGB image so JPEG downsampling yields real size reduction
            im = Image.new("RGB", (1400, 1400))
            px = im.load()
            for y in range(0, 1400, 4):
                for x in range(0, 1400, 4):
                    c = ((x * 7 + y * 13 + i * 31) % 256, (x * 3 + y * 5) % 256, (x + y * 11) % 256)
                    for dy in range(4):
                        for dx in range(4):
                            px[x + dx, y + dy] = c
            buf = io.BytesIO()
            im.save(buf, format="PNG")
            page.insert_image(pymupdf.Rect(30, 90, 360, 420), stream=buf.getvalue())
        if with_widget and i == 0:
            w = pymupdf.Widget()
            w.field_name = "user_note"
            w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
            w.rect = pymupdf.Rect(40, 100, 240, 130)
            w.field_value = "PDFsam Form"
            page.add_widget(w)

    if with_toc and num_pages >= 4:
        doc.set_toc(
            [
                [1, "Phần 1: Mở đầu", 1],
                [2, "Mục 1.1", 2],
                [1, "Phần 2: Nội dung", 3],
                [1, "Phần 3: Kết luận", 4],
            ]
        )

    if password:
        doc.save(
            path,
            encryption=pymupdf.PDF_ENCRYPT_AES_256,
            user_pw=password,
            owner_pw=password,
            permissions=pymupdf.PDF_PERM_PRINT | pymupdf.PDF_PERM_COPY,
        )
    else:
        doc.save(path)
    doc.close()
    return path


class TestPdfsamCore(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_page_ranges(self) -> None:
        self.assertEqual(parse_page_selection("All", 5), [0, 1, 2, 3, 4])
        self.assertEqual(parse_page_selection("2,4-5", 6), [1, 3, 4])
        self.assertEqual(parse_page_selection("5-3,1", 6), [4, 3, 2, 0])
        self.assertEqual(parse_page_selection("4-", 6), [3, 4, 5])
        self.assertEqual(parse_page_selection("-2", 6), [0, 1])
        with self.assertRaises(ValueError):
            parse_page_selection("99", 5)

        self.assertEqual(parse_split_after_pages("2-5-2", 8), [2, 5])
        with self.assertRaises(ValueError):
            parse_split_after_pages("8", 8)

    def test_prefix_parser(self) -> None:
        self.assertEqual(
            format_output_name("pre_[BASENAME]_[CURRENTPAGE###]", "MyDoc", current_page=5, total_pages=100, mode="split"),
            "pre_MyDoc_005.pdf",
        )
        self.assertEqual(
            format_output_name("[FILENUMBER###10]_[BOOKMARK_NAME]", "Doc", file_number=3, bookmark_name="Ch:1/A", mode="split"),
            "012_Ch_1_A.pdf",
        )
        # Old-style split fallback
        self.assertEqual(
            format_output_name("pdfsam_", "Book", current_page=3, total_pages=50, mode="split"),
            "03_pdfsam_Book.pdf",
        )
        # Old-style rotate fallback
        self.assertEqual(
            format_output_name("rot_", "Book", mode="rotate"),
            "rot_Book.pdf",
        )

    def test_config_manager_per_module_and_recent(self) -> None:
        cfg_file = self.tmp / "cfg" / "settings.json"
        dir_a = self.tmp / "dir_a"
        dir_b = self.tmp / "dir_b"
        dir_a.mkdir()
        dir_b.mkdir()

        cfg = ConfigManager(cfg_file)
        cfg.set_module_dir("merge", str(dir_a), "input")
        cfg.set_module_dir("split", str(dir_b), "output")
        cfg.set_module_options("split", {"split_mode": "NSPLIT", "n_pages": "3"})
        cfg.save()

        cfg2 = ConfigManager(cfg_file)
        self.assertEqual(cfg2.get_module_dir("merge", "input"), str(dir_a))
        self.assertEqual(cfg2.get_module_dir("split", "output"), str(dir_b))
        self.assertEqual(cfg2.get_recent_folders()[0], str(dir_b))
        self.assertIn(str(dir_a), cfg2.get_recent_folders())
        self.assertEqual(cfg2.get_module_options("split")["n_pages"], "3")

    def test_job_io_csv_xml_env(self) -> None:
        sub = self.tmp / "sub"
        sub.mkdir()
        csv_p = self.tmp / "list.csv"
        csv_p.write_text(f"{sub / 'a.pdf'},{sub / 'b.pdf'}\n", encoding="utf-8")
        csv_items = load_file_list_csv(str(csv_p))
        self.assertEqual(len(csv_items), 2)

        xml_p = self.tmp / "list.xml"
        xml_p.write_text(
            f'''<?xml version="1.0" encoding="UTF-8"?>
<filelist>
  <file value="{sub / 'one.pdf'}" password="pw1" pageselection="1-2"/>
  <fileset usecurrentdir="true">
    <file value="two.pdf"/>
  </fileset>
</filelist>''',
            encoding="utf-8",
        )
        xml_items = load_file_list_xml(str(xml_p))
        self.assertEqual(len(xml_items), 2)
        self.assertEqual(xml_items[0]["password"], "pw1")
        self.assertEqual(xml_items[1]["path"], str(self.tmp / "two.pdf"))

        exp_xml = self.tmp / "exported.xml"
        save_file_list_xml(xml_items, str(exp_xml))
        self.assertEqual(len(load_file_list_xml(str(exp_xml))), 2)

        env_json = self.tmp / "env.json"
        save_environment({"active_module": "split", "modules": {"split": {"n_pages": "2"}}}, str(env_json))
        self.assertEqual(load_environment(str(env_json))["active_module"], "split")

        env_xml = self.tmp / "env.xml"
        save_environment({"active_module": "rotate", "modules": {"rotate": {"degrees": "180"}}}, str(env_xml))
        loaded_xml = load_environment(str(env_xml))
        self.assertEqual(loaded_xml["active_module"], "rotate")
        self.assertEqual(loaded_xml["modules"]["rotate"]["degrees"], "180")

    def test_merge_with_ranges_bookmarks_forms_and_password(self) -> None:
        f1 = _create_sample_pdf(str(self.tmp / "m1.pdf"), num_pages=4, label="M1", with_toc=True, with_widget=True)
        f2 = _create_sample_pdf(str(self.tmp / "m2.pdf"), num_pages=3, label="M2", password="secret")
        out = str(self.tmp / "merged.pdf")

        res = merge_pdfs(
            [MergeItem(f1, page_selection="1-4"), MergeItem(f2, password="secret", page_selection="2-3")],
            output_path=out,
            copy_forms=True,
            overwrite=True,
            compressed=True,
        )
        self.assertEqual(res["total_pages"], 6)
        doc = open_pdf(out)
        try:
            self.assertEqual(doc.page_count, 6)
            self.assertGreaterEqual(len(doc.get_toc()), 3)
            self.assertGreaterEqual(len(list(doc[0].widgets())), 1)
        finally:
            doc.close()

    def test_split_all_7_modes(self) -> None:
        f_toc = _create_sample_pdf(str(self.tmp / "toc.pdf"), num_pages=5, label="SplitDoc", with_toc=True)
        f_img = _create_sample_pdf(str(self.tmp / "img.pdf"), num_pages=3, label="ImgDoc", with_big_image=True)

        # 1. BURST
        r1 = split_pdf(f_toc, str(self.tmp / "s_burst"), "BURST", overwrite=True)
        self.assertEqual(r1["count"], 5)

        # 2. NSPLIT (every 2 pages -> 2, 2, 1)
        r2 = split_pdf(f_toc, str(self.tmp / "s_nsplit"), "NSPLIT", n_pages=2, overwrite=True)
        self.assertEqual(r2["count"], 3)

        # 3. EVEN (after 2, 4 -> (1-2), (3-4), (5))
        r3 = split_pdf(f_toc, str(self.tmp / "s_even"), "EVEN", overwrite=True)
        self.assertEqual(r3["count"], 3)

        # 4. ODD (after 1, 3 -> (1), (2-3), (4-5))
        r4 = split_pdf(f_toc, str(self.tmp / "s_odd"), "ODD", overwrite=True)
        self.assertEqual(r4["count"], 3)

        # 5. SPLIT (after 2-4 -> (1-2), (3-4), (5))
        r5 = split_pdf(f_toc, str(self.tmp / "s_split"), "SPLIT", split_after="2-4", overwrite=True)
        self.assertEqual(r5["count"], 3)

        # 6. SIZE (small budget forces split, including oversized single-page guard)
        r6 = split_pdf(f_img, str(self.tmp / "s_size"), "SIZE", size_bytes=1024, overwrite=True)
        self.assertEqual(r6["count"], 3)

        # 7. BLEVEL (level 1 has pages 1, 3, 4 -> 3 chunks)
        r7 = split_pdf(
            f_toc,
            str(self.tmp / "s_blevel"),
            "BLEVEL",
            bookmark_level=1,
            prefix="[FILENUMBER##]_[BOOKMARK_NAME]",
            overwrite=True,
        )
        self.assertEqual(r7["count"], 3)
        self.assertTrue(any("Phần 2_ Nội dung" in os.path.basename(p) for p in r7["output_files"]))

    def test_alternate_mix_and_rotate(self) -> None:
        f1 = _create_sample_pdf(str(self.tmp / "a.pdf"), num_pages=3, label="A")
        f2 = _create_sample_pdf(str(self.tmp / "b.pdf"), num_pages=2, label="B")
        mix_out = str(self.tmp / "mixed.pdf")

        res = alternate_mix_pdfs(f1, f2, mix_out, reverse_second=True, step1=2, step2=1, overwrite=True)
        self.assertEqual(res["total_pages"], 5)
        doc = open_pdf(mix_out)
        try:
            texts = [doc[i].get_text() for i in range(5)]
            self.assertIn("A - Page 1", texts[0])
            self.assertIn("A - Page 2", texts[1])
            self.assertIn("B - Page 2", texts[2])  # reversed second!
            self.assertIn("A - Page 3", texts[3])
            self.assertIn("B - Page 1", texts[4])
        finally:
            doc.close()

        rot_res = rotate_pdfs(
            [{"path": f1}],
            str(self.tmp / "rot_out"),
            degrees=90,
            pages_mode="odd",
            prefix="r90_",
            overwrite=True,
        )
        rdoc = open_pdf(rot_res["output_files"][0])
        try:
            self.assertEqual(rdoc[0].rotation, 90)
            self.assertEqual(rdoc[1].rotation, 0)
            self.assertEqual(rdoc[2].rotation, 90)
        finally:
            rdoc.close()

    def test_compose_pages_reorder_inplace_and_multi(self) -> None:
        f1 = _create_sample_pdf(str(self.tmp / "inplace.pdf"), num_pages=3, label="Inplace")
        f2 = _create_sample_pdf(str(self.tmp / "extra.pdf"), num_pages=2, label="Extra")

        # In-place reorder (reverse + rotate page 1 + drop page 2)
        compose_pages(
            [PageSpec(f1, 2, extra_rotation=180), PageSpec(f1, 0, extra_rotation=90)],
            output_path=f1,
            overwrite=True,
        )
        doc = open_pdf(f1)
        try:
            self.assertEqual(doc.page_count, 2)
            self.assertIn("Page 3", doc[0].get_text())
            self.assertEqual(doc[0].rotation, 180)
            self.assertEqual(doc[1].rotation, 90)
        finally:
            doc.close()

        # Multi-source compose
        comp_out = str(self.tmp / "composed.pdf")
        compose_pages([PageSpec(f1, 0), PageSpec(f2, 1)], comp_out, overwrite=True)
        self.assertEqual(inspect_pdf(comp_out).page_count, 2)

    def test_extra_utilities(self) -> None:
        f = _create_sample_pdf(str(self.tmp / "util.pdf"), num_pages=2, label="Util", with_big_image=True)

        # Encrypt & Decrypt
        enc_res = encrypt_pdfs(
            [{"path": f}],
            str(self.tmp / "enc"),
            user_pw="open123",
            owner_pw="own456",
            overwrite=True,
        )
        enc_file = enc_res["output_files"][0]
        self.assertTrue(inspect_pdf(enc_file).needs_password)
        dec_res = decrypt_pdfs([{"path": enc_file}], str(self.tmp / "dec"), default_password="open123", overwrite=True)
        self.assertFalse(inspect_pdf(dec_res["output_files"][0]).encrypted)

        # Compress (balanced should shrink image-heavy PDF)
        comp_res = compress_pdfs([{"path": f}], str(self.tmp / "comp"), preset="strong", overwrite=True)
        self.assertLess(comp_res["total_after"], comp_res["total_before"])

        # PDF -> Images -> PDF
        img_res = pdf_to_images(f, str(self.tmp / "imgs"), img_format="png", dpi=100, overwrite=True)
        self.assertEqual(img_res["count"], 2)
        back_pdf = str(self.tmp / "from_imgs.pdf")
        i2p_res = images_to_pdf(img_res["output_files"], back_pdf, page_size="a4_portrait", margin_mm=10, overwrite=True)
        self.assertEqual(i2p_res["total_pages"], 2)

        # Metadata update & wipe
        meta_out = str(self.tmp / "meta.pdf")
        update_metadata(f, meta_out, {"title": "Tài liệu PDFsam", "author": "Thai Bao"}, overwrite=True)
        self.assertEqual(inspect_pdf(meta_out).title, "Tài liệu PDFsam")
        update_metadata(meta_out, meta_out, {}, clear_all=True, overwrite=True)
        self.assertEqual(inspect_pdf(meta_out).title, "")

        # Attachments (Attach + List + Unpack + Delete)
        note = self.tmp / "note.txt"
        note.write_text("Hello PDFsam Attachment UTF-8", encoding="utf-8")
        att_pdf = str(self.tmp / "with_att.pdf")
        add_attachment(f, att_pdf, str(note), overwrite=True)
        atts = list_attachments(att_pdf)
        self.assertEqual(len(atts), 1)
        unpacked = extract_attachments(att_pdf, str(self.tmp / "unpacked"), overwrite=True)
        self.assertEqual(Path(unpacked["output_files"][0]).read_text(encoding="utf-8"), "Hello PDFsam Attachment UTF-8")
        delete_attachment(att_pdf, att_pdf, atts[0]["name"], overwrite=True)
        self.assertEqual(len(list_attachments(att_pdf)), 0)

        # In-place overwrite safety (prefix="" same folder) for encrypt/decrypt/compress
        inplace_dir = self.tmp / "inplace_ops"
        inplace_dir.mkdir()
        inplace_file = _create_sample_pdf(str(inplace_dir / "same.pdf"), num_pages=2, label="Same", with_big_image=True)
        compress_pdfs([{"path": inplace_file}], str(inplace_dir), preset="lossless", prefix="", overwrite=True)
        encrypt_pdfs([{"path": inplace_file}], str(inplace_dir), user_pw="pw1", prefix="", overwrite=True)
        self.assertTrue(inspect_pdf(inplace_file).needs_password)
        decrypt_pdfs([{"path": inplace_file}], str(inplace_dir), default_password="pw1", prefix="", overwrite=True)
        self.assertFalse(inspect_pdf(inplace_file).encrypted)

    def test_cli_end_to_end(self) -> None:
        f1 = _create_sample_pdf(str(self.tmp / "c1.pdf"), num_pages=2, label="C1")
        f2 = _create_sample_pdf(str(self.tmp / "c2.pdf"), num_pages=2, label="C2")
        out_m = str(self.tmp / "cli_merged.pdf")

        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(PROJECT_ROOT / "cli.py"), "merge", "-f", f1, "-f", f2, "-o", out_m, "--overwrite"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        self.assertEqual(inspect_pdf(out_m).page_count, 4)

        out_s = str(self.tmp / "cli_split")
        proc2 = subprocess.run(
            [sys.executable, "-X", "utf8", str(PROJECT_ROOT / "cli.py"), "split", "-f", out_m, "-o", out_s, "-s", "BURST", "--overwrite"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc2.returncode, 0, msg=proc2.stderr)
        self.assertEqual(len(os.listdir(out_s)), 4)

        # Original PDFsam CLI syntax: split -s SPLIT -n 2-3
        out_s2 = str(self.tmp / "cli_split_n")
        proc3 = subprocess.run(
            [sys.executable, "-X", "utf8", str(PROJECT_ROOT / "cli.py"), "split", "-f", out_m, "-o", out_s2, "-s", "SPLIT", "-n", "2", "--overwrite"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc3.returncode, 0, msg=proc3.stderr)
        self.assertEqual(len(os.listdir(out_s2)), 2)

    def test_no_file_size_bloat_on_interleaved_compose_and_merge(self) -> None:
        # Build two 4-page PDFs sharing an embedded TTF font (if available) + shared PNG logo
        font_file = r"C:\Windows\Fonts\arial.ttf"
        use_font = os.path.isfile(font_file)
        im = Image.new("RGB", (300, 150))
        px = im.load()
        for y in range(150):
            for x in range(300):
                px[x, y] = ((x * 3 + y) % 256, (x + y * 5) % 256, (x * 7) % 256)
        buf = io.BytesIO()
        im.save(buf, format="PNG")
        logo = buf.getvalue()

        def _mk_heavy(path: str, tag: str) -> int:
            d = pymupdf.open()
            for i in range(4):
                pg = d.new_page(width=595, height=842)
                pg.insert_image(pymupdf.Rect(30, 30, 230, 130), stream=logo)
                if use_font:
                    pg.insert_text((40, 180), f"{tag} Page {i+1} Tiếng Việt", fontname="f0", fontfile=font_file, fontsize=14)
                else:
                    pg.insert_text((40, 180), f"{tag} Page {i+1}", fontsize=14)
            d.save(path, garbage=4, deflate=True, use_objstms=True)
            d.close()
            return os.path.getsize(path)

        p1 = str(self.tmp / "heavy1.pdf")
        p2 = str(self.tmp / "heavy2.pdf")
        sz1 = _mk_heavy(p1, "H1")
        _mk_heavy(p2, "H2")

        # Interleaved page-by-page compose (worst case for font/image duplication!)
        specs = []
        for i in range(4):
            specs.append(PageSpec(p1, i))
            specs.append(PageSpec(p2, i))
        comp_out = str(self.tmp / "interleaved_composed.pdf")
        res = compose_pages(specs, comp_out, overwrite=True, compressed=True)
        self.assertEqual(res["total_pages"], 8)
        # Must NOT bloat 3x-8x; garbage=4 + join_duplicates deduplicates shared font & logo
        self.assertLess(res["file_size"], int(sz1 * 1.35))

    def test_merge_bookmark_modes_compose_bookmarks_and_rotate_same_dir(self) -> None:
        f1 = _create_sample_pdf(str(self.tmp / "bm1.pdf"), num_pages=4, label="BM1", with_toc=True)
        f2 = _create_sample_pdf(str(self.tmp / "bm2.pdf"), num_pages=2, label="BM2")

        # per_file creates level-1 file bookmarks
        out_pf = str(self.tmp / "merged_per_file.pdf")
        merge_pdfs([MergeItem(f1), MergeItem(f2)], out_pf, bookmark_mode="per_file", overwrite=True)
        d = open_pdf(out_pf)
        try:
            toc = d.get_toc()
            self.assertTrue(any(e[0] == 1 and e[1] == "bm1" for e in toc))
            self.assertTrue(any(e[0] == 1 and e[1] == "bm2" and e[2] == 5 for e in toc))
        finally:
            d.close()

        # discard removes all bookmarks
        out_dc = str(self.tmp / "merged_discard.pdf")
        merge_pdfs([MergeItem(f1), MergeItem(f2)], out_dc, bookmark_mode="discard", overwrite=True)
        d2 = open_pdf(out_dc)
        try:
            self.assertEqual(d2.get_toc(), [])
        finally:
            d2.close()

        # compose_pages preserves bookmarks
        comp_bm = str(self.tmp / "composed_bm.pdf")
        compose_pages([PageSpec(f1, 0), PageSpec(f1, 2)], comp_bm, overwrite=True)
        d3 = open_pdf(comp_bm)
        try:
            self.assertGreaterEqual(len(d3.get_toc()), 1)
        finally:
            d3.close()

        # rotate_pdfs with same_as_source=True across 2 folders
        dir1 = self.tmp / "rdir1"
        dir2 = self.tmp / "rdir2"
        dir1.mkdir(); dir2.mkdir()
        rf1 = _create_sample_pdf(str(dir1 / "x.pdf"), num_pages=2)
        rf2 = _create_sample_pdf(str(dir2 / "y.pdf"), num_pages=2)
        rot_res = rotate_pdfs(
            [{"path": rf1}, {"path": rf2}],
            output_dir="",
            degrees=90,
            prefix="rot_",
            same_as_source=True,
            overwrite=True,
        )
        self.assertTrue((dir1 / "rot_x.pdf").is_file())
        self.assertTrue((dir2 / "rot_y.pdf").is_file())
        self.assertEqual(rot_res["count"], 2)

        # estimate_split_count
        self.assertEqual(estimate_split_count(10, "BURST"), 10)
        self.assertEqual(estimate_split_count(10, "NSPLIT", n_pages=3), 4)
        self.assertEqual(estimate_split_count(10, "SPLIT", split_after="2-5"), 3)
        self.assertIsNone(estimate_split_count(10, "SIZE"))


if __name__ == "__main__":
    unittest.main()
