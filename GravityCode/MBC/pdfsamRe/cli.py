"""PDFsam Py — Command-Line Interface (equivalent to PDFsam run-console.bat + extended utilities)."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

from app.bootstrap import configure_utf8_console, ensure_dependencies


def _split_file_password(spec: str) -> tuple[str, str]:
    """Parse 'path/to/file.pdf[:password]' safely on Windows (ignoring C:\\ drive colon)."""
    s = spec.strip()
    # Drive letter like C:\... has colon at index 1
    search_from = 2 if len(s) >= 2 and s[1] == ":" else 0
    idx = s.find(":", search_from)
    if idx != -1:
        return s[:idx], s[idx + 1 :]
    return s, ""


def _parse_size_bytes(val: str) -> int:
    m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*(B|KB|MB|GB)?\s*$", val.strip(), re.IGNORECASE)
    if not m:
        raise ValueError(f"Invalid size specification: '{val}'")
    num = float(m.group(1))
    unit = (m.group(2) or "B").upper()
    mult = {"B": 1, "KB": 1024, "MB": 1024 * 1024, "GB": 1024 * 1024 * 1024}[unit]
    return max(1, int(num * mult))


def _make_ctx():
    from app.core.worker import TaskContext

    return TaskContext(
        on_log=lambda lvl, msg: print(f"[{lvl}] {msg}"),
    )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="pdfsam-py",
        description="PDFsam Py CLI — Merge, Split, Mix, Rotate, Encrypt, Decrypt, Compress, Images, Metadata, Unpack.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    # merge / concat
    m = sub.add_parser("merge", aliases=["concat"], help="Merge PDFs or extract selected page ranges.")
    m.add_argument("-f", "--file", action="append", default=[], help="Input PDF[:password] (repeatable)")
    m.add_argument("-u", "--pages", action="append", default=[], help="Page selection per -f (e.g. '1-3,5')")
    m.add_argument("-l", "--list", dest="list_file", default="", help="CSV or XML file list (list.csv / list.xml)")
    m.add_argument("-o", "--output", required=True, help="Output PDF path")
    m.add_argument("--copyfields", action="store_true", help="Copy AcroForm fields")
    m.add_argument("--overwrite", action="store_true", help="Overwrite output if exists")
    m.add_argument("--compressed", action="store_true", help="Compress output (PDF >= 1.5)")
    m.add_argument("--pdfversion", default="default", help="Target PDF version (default, 1.2..1.7)")

    # split
    s = sub.add_parser("split", help="Split a PDF using one of 7 modes.")
    s.add_argument("-f", "--file", required=True, help="Input PDF[:password]")
    s.add_argument("-o", "--output", required=True, help="Output directory")
    s.add_argument("-s", "--split-type", required=True, choices=["BURST", "NSPLIT", "EVEN", "ODD", "SPLIT", "SIZE", "BLEVEL"])
    s.add_argument("-n", "--pages-per-split", type=str, default="1", help="For NSPLIT (every N pages) or SPLIT (e.g. '2-5-10')")
    s.add_argument("-a", "--after-pages", default="", help="Split after pages for SPLIT mode (e.g. '2-5-10')")
    s.add_argument("-b", "--size", default="1MB", help="Target size for SIZE mode (e.g. 500KB, 1MB)")
    s.add_argument("-bl", "--bookmark-level", type=int, default=1, help="Bookmark depth for BLEVEL mode")
    s.add_argument("-p", "--prefix", default="pdfsam_", help="Output filename prefix / pattern")
    s.add_argument("--overwrite", action="store_true")
    s.add_argument("--compressed", action="store_true")
    s.add_argument("--pdfversion", default="default")

    # mix
    mx = sub.add_parser("mix", help="Alternate mix two PDFs.")
    mx.add_argument("-f1", "--first", required=True, help="First PDF[:password]")
    mx.add_argument("-f2", "--second", required=True, help="Second PDF[:password]")
    mx.add_argument("-o", "--output", required=True, help="Output PDF path")
    mx.add_argument("--reversefirst", action="store_true")
    mx.add_argument("--reversesecond", action="store_true")
    mx.add_argument("--step", type=int, default=1)
    mx.add_argument("--secondstep", type=int, default=1)
    mx.add_argument("--overwrite", action="store_true")
    mx.add_argument("--compressed", action="store_true")
    mx.add_argument("--pdfversion", default="default")

    # rotate
    rt = sub.add_parser("rotate", help="Rotate pages in PDFs.")
    rt.add_argument("-f", "--file", action="append", required=True, help="Input PDF[:password] (repeatable)")
    rt.add_argument("-o", "--output", required=True, help="Output directory")
    rt.add_argument("-r", "--degrees", type=int, required=True, choices=[90, 180, 270])
    rt.add_argument("--pages", default="all", help="all, even, odd, or custom range e.g. '1-3,5'")
    rt.add_argument("-p", "--prefix", default="pdfsam_")
    rt.add_argument("--overwrite", action="store_true")
    rt.add_argument("--compressed", action="store_true")
    rt.add_argument("--pdfversion", default="default")

    # encrypt
    en = sub.add_parser("encrypt", help="Encrypt PDFs with password & permissions.")
    en.add_argument("-f", "--file", action="append", required=True)
    en.add_argument("-o", "--output", required=True, help="Output directory")
    en.add_argument("--user-pw", default="")
    en.add_argument("--owner-pw", default="")
    en.add_argument("--algo", default="AES-256", choices=["AES-256", "AES-128", "RC4-128"])
    en.add_argument("-p", "--prefix", default="protected_")
    en.add_argument("--overwrite", action="store_true")

    # decrypt
    de = sub.add_parser("decrypt", help="Remove password protection from PDFs.")
    de.add_argument("-f", "--file", action="append", required=True)
    de.add_argument("-o", "--output", required=True, help="Output directory")
    de.add_argument("--password", default="")
    de.add_argument("-p", "--prefix", default="unlocked_")
    de.add_argument("--overwrite", action="store_true")

    # compress
    cp = sub.add_parser("compress", help="Compress PDFs.")
    cp.add_argument("-f", "--file", action="append", required=True)
    cp.add_argument("-o", "--output", required=True, help="Output directory")
    cp.add_argument("--preset", default="balanced", choices=["lossless", "balanced", "strong", "custom"])
    cp.add_argument("--dpi", type=int, default=150)
    cp.add_argument("--quality", type=int, default=75)
    cp.add_argument("-p", "--prefix", default="compressed_")
    cp.add_argument("--overwrite", action="store_true")

    # pdf2img
    p2i = sub.add_parser("pdf2img", help="Export PDF pages to images.")
    p2i.add_argument("-f", "--file", required=True)
    p2i.add_argument("-o", "--output", required=True, help="Output directory")
    p2i.add_argument("--pages", default="All")
    p2i.add_argument("--format", default="png", choices=["png", "jpg", "webp"])
    p2i.add_argument("--dpi", type=int, default=150)
    p2i.add_argument("--quality", type=int, default=90)
    p2i.add_argument("-p", "--prefix", default="[BASENAME]_p[CURRENTPAGE###]")
    p2i.add_argument("--overwrite", action="store_true")

    # img2pdf
    i2p = sub.add_parser("img2pdf", help="Combine images into a PDF.")
    i2p.add_argument("-i", "--image", action="append", required=True)
    i2p.add_argument("-o", "--output", required=True, help="Output PDF path")
    i2p.add_argument("--page-size", default="original", choices=["original", "a4_portrait", "a4_landscape", "letter_portrait", "letter_landscape"])
    i2p.add_argument("--margin", type=float, default=0.0)
    i2p.add_argument("--overwrite", action="store_true")

    # metadata
    md = sub.add_parser("metadata", help="Inspect, update, or wipe PDF metadata.")
    md.add_argument("-f", "--file", required=True)
    md.add_argument("-o", "--output", default="", help="Output PDF (omit to just print metadata)")
    md.add_argument("--title")
    md.add_argument("--author")
    md.add_argument("--subject")
    md.add_argument("--keywords")
    md.add_argument("--wipe", action="store_true")
    md.add_argument("--overwrite", action="store_true")

    # unpack
    up = sub.add_parser("unpack", help="Extract embedded attachments from a PDF.")
    up.add_argument("-f", "--file", required=True)
    up.add_argument("-o", "--output", required=True, help="Output directory")
    up.add_argument("--overwrite", action="store_true")

    return p


def main(argv: list[str] | None = None) -> int:
    configure_utf8_console()
    ensure_dependencies(include_optional=False, allow_gui_dialog=False)

    from app.core.extra_ops import (
        compress_pdfs,
        decrypt_pdfs,
        encrypt_pdfs,
        extract_attachments,
        images_to_pdf,
        pdf_to_images,
        update_metadata,
    )
    from app.core.job_io import load_file_list_csv, load_file_list_xml
    from app.core.pdf_ops import MergeItem, alternate_mix_pdfs, merge_pdfs, rotate_pdfs, split_pdf
    from app.core.pdf_utils import inspect_pdf

    parser = build_parser()
    args = parser.parse_args(argv)
    ctx = _make_ctx()

    try:
        cmd = args.command
        if cmd in ("merge", "concat"):
            items: list[MergeItem] = []
            if args.list_file:
                entries = (
                    load_file_list_csv(args.list_file)
                    if args.list_file.lower().endswith(".csv")
                    else load_file_list_xml(args.list_file)
                )
                for e in entries:
                    items.append(MergeItem(path=e["path"], password=e.get("password", ""), page_selection=e.get("pages", "All")))
            for i, fspec in enumerate(args.file):
                path, pw = _split_file_password(fspec)
                pages = args.pages[i] if i < len(args.pages) else "All"
                items.append(MergeItem(path=path, password=pw, page_selection=pages))
            merge_pdfs(
                items=items,
                output_path=args.output,
                copy_forms=args.copyfields,
                overwrite=args.overwrite,
                compressed=args.compressed,
                pdf_version=args.pdfversion,
                ctx=ctx,
            )

        elif cmd == "split":
            path, pw = _split_file_password(args.file)
            split_mode = args.split_type.upper()
            n_pages_val = 1
            after_pages_val = args.after_pages
            if split_mode == "NSPLIT":
                n_pages_val = int(args.pages_per_split)
            elif split_mode == "SPLIT" and not after_pages_val and args.pages_per_split != "1":
                after_pages_val = args.pages_per_split
            split_pdf(
                input_path=path,
                output_dir=args.output,
                split_mode=split_mode,
                password=pw,
                prefix=args.prefix,
                n_pages=n_pages_val,
                split_after=after_pages_val,
                size_bytes=_parse_size_bytes(args.size),
                bookmark_level=args.bookmark_level,
                overwrite=args.overwrite,
                compressed=args.compressed,
                pdf_version=args.pdfversion,
                ctx=ctx,
            )

        elif cmd == "mix":
            p1, pw1 = _split_file_password(args.first)
            p2, pw2 = _split_file_password(args.second)
            alternate_mix_pdfs(
                file1=p1,
                file2=p2,
                output_path=args.output,
                password1=pw1,
                password2=pw2,
                reverse_first=args.reversefirst,
                reverse_second=args.reversesecond,
                step1=args.step,
                step2=args.secondstep,
                overwrite=args.overwrite,
                compressed=args.compressed,
                pdf_version=args.pdfversion,
                ctx=ctx,
            )

        elif cmd == "rotate":
            items = [{"path": _split_file_password(f)[0], "password": _split_file_password(f)[1]} for f in args.file]
            pmode = args.pages.lower() if args.pages.lower() in ("all", "even", "odd") else "custom"
            custom = "" if pmode != "custom" else args.pages
            rotate_pdfs(
                items=items,
                output_dir=args.output,
                degrees=args.degrees,
                pages_mode=pmode,
                custom_pages=custom,
                prefix=args.prefix,
                overwrite=args.overwrite,
                compressed=args.compressed,
                pdf_version=args.pdfversion,
                ctx=ctx,
            )

        elif cmd == "encrypt":
            items = [{"path": _split_file_password(f)[0], "password": _split_file_password(f)[1]} for f in args.file]
            encrypt_pdfs(
                items=items,
                output_dir=args.output,
                user_pw=args.user_pw,
                owner_pw=args.owner_pw,
                algorithm=args.algo,
                prefix=args.prefix,
                overwrite=args.overwrite,
                ctx=ctx,
            )

        elif cmd == "decrypt":
            items = [{"path": _split_file_password(f)[0], "password": _split_file_password(f)[1]} for f in args.file]
            decrypt_pdfs(
                items=items,
                output_dir=args.output,
                default_password=args.password,
                prefix=args.prefix,
                overwrite=args.overwrite,
                ctx=ctx,
            )

        elif cmd == "compress":
            items = [{"path": _split_file_password(f)[0], "password": _split_file_password(f)[1]} for f in args.file]
            compress_pdfs(
                items=items,
                output_dir=args.output,
                preset=args.preset,
                dpi=args.dpi,
                jpeg_quality=args.quality,
                prefix=args.prefix,
                overwrite=args.overwrite,
                ctx=ctx,
            )

        elif cmd == "pdf2img":
            path, pw = _split_file_password(args.file)
            pdf_to_images(
                input_path=path,
                output_dir=args.output,
                password=pw,
                page_selection=args.pages,
                img_format=args.format,
                dpi=args.dpi,
                jpeg_quality=args.quality,
                prefix=args.prefix,
                overwrite=args.overwrite,
                ctx=ctx,
            )

        elif cmd == "img2pdf":
            images_to_pdf(
                image_paths=args.image,
                output_path=args.output,
                page_size=args.page_size,
                margin_mm=args.margin,
                overwrite=args.overwrite,
                ctx=ctx,
            )

        elif cmd == "metadata":
            path, pw = _split_file_password(args.file)
            if not args.output:
                info = inspect_pdf(path, pw)
                print(json.dumps(info.__dict__, ensure_ascii=False, indent=2))
            else:
                meta = {}
                for k in ("title", "author", "subject", "keywords"):
                    val = getattr(args, k)
                    if val is not None:
                        meta[k] = val
                update_metadata(
                    input_path=path,
                    output_path=args.output,
                    metadata=meta,
                    password=pw,
                    clear_all=args.wipe,
                    overwrite=args.overwrite,
                    ctx=ctx,
                )

        elif cmd == "unpack":
            path, pw = _split_file_password(args.file)
            extract_attachments(path, args.output, password=pw, overwrite=args.overwrite, ctx=ctx)

        return 0
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
