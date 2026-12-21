"""Core PDFsam Basic 2.2.1 operations: Merge, Split (7 modes), Mix, Rotate, Compose."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pymupdf

from app.core.page_ranges import parse_page_selection, parse_split_after_pages
from app.core.pdf_utils import format_bytes, open_pdf, save_pdf
from app.core.prefix_parser import format_output_name, make_timestamp
from app.core.worker import TaskContext


@dataclass
class MergeItem:
    path: str
    password: str = ""
    page_selection: str = "All"


@dataclass
class PageSpec:
    source_path: str
    page_index: int  # 0-based
    password: str = ""
    extra_rotation: int = 0


def _group_contiguous(indices: list[int]) -> list[tuple[int, int]]:
    """Group strictly ascending consecutive indices into (start, end) inclusive runs."""
    if not indices:
        return []
    runs: list[tuple[int, int]] = []
    start = prev = indices[0]
    for idx in indices[1:]:
        if idx == prev + 1:
            prev = idx
        else:
            runs.append((start, prev))
            start = prev = idx
    runs.append((start, prev))
    return runs


def _remap_toc(
    src_toc: list[list[Any]],
    page_map: dict[int, int],
    level_offset: int = 0,
    last_lvl: int = 0,
) -> list[list[Any]]:
    """Remap 1-based source TOC entries via old_1based -> new_1based dict, keeping hierarchy valid."""
    remapped: list[list[Any]] = []
    prev_lvl = last_lvl
    min_lvl = 1 + max(0, level_offset)
    for entry in src_toc:
        if len(entry) < 3:
            continue
        lvl, title, old_page = int(entry[0]) + max(0, level_offset), str(entry[1]), int(entry[2])
        if old_page not in page_map:
            continue
        new_page = page_map[old_page]
        if not remapped and lvl > min_lvl:
            lvl = min_lvl
        elif prev_lvl > 0 and lvl > prev_lvl + 1:
            lvl = prev_lvl + 1
        lvl = max(min_lvl, lvl)
        prev_lvl = lvl
        remapped.append([lvl, title, new_page])
    return remapped


def merge_pdfs(
    items: list[MergeItem],
    output_path: str,
    copy_forms: bool = False,
    bookmark_mode: str = "keep",  # "keep" | "per_file" | "discard"
    overwrite: bool = False,
    compressed: bool = True,
    pdf_version: str = "default",
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Merge multiple PDFs (or selected page ranges) into a single PDF."""
    if not items:
        raise ValueError("No input PDF files provided for merge.")

    bm_mode = (bookmark_mode or "keep").strip().lower()
    if bm_mode not in ("keep", "per_file", "discard"):
        bm_mode = "keep"

    out_doc = pymupdf.open()
    merged_toc: list[list[Any]] = []
    total_items = len(items)
    files_done = 0

    try:
        for idx, item in enumerate(items):
            if ctx:
                ctx.check_cancel()
                ctx.progress((idx / total_items) * 90.0, f"Merging {os.path.basename(item.path)}")
                ctx.info(f"Reading [{idx + 1}/{total_items}]: {item.path} (pages: {item.page_selection or 'All'})")

            src = open_pdf(item.path, item.password)
            try:
                selected = parse_page_selection(item.page_selection, src.page_count)
                if not selected:
                    continue

                out_start_page_1based = out_doc.page_count + 1
                page_map: dict[int, int] = {}
                for offset, src_idx in enumerate(selected):
                    page_map.setdefault(src_idx + 1, out_start_page_1based + offset)

                widget_flag = 1 if copy_forms else 0
                for run_start, run_end in _group_contiguous(selected):
                    if ctx:
                        ctx.check_cancel()
                    out_doc.insert_pdf(
                        src,
                        from_page=run_start,
                        to_page=run_end,
                        links=1,
                        annots=1,
                        widgets=widget_flag,
                        join_duplicates=1,
                    )

                if bm_mode == "per_file":
                    merged_toc.append([1, Path(item.path).stem, out_start_page_1based])
                    src_toc = src.get_toc(simple=True)
                    if src_toc:
                        merged_toc.extend(_remap_toc(src_toc, page_map, level_offset=1, last_lvl=1))
                elif bm_mode == "keep":
                    src_toc = src.get_toc(simple=True)
                    if src_toc:
                        merged_toc.extend(_remap_toc(src_toc, page_map))
                files_done += 1
            finally:
                src.close()

        if out_doc.page_count == 0:
            raise ValueError("No pages were selected across the input documents.")

        if merged_toc and bm_mode != "discard":
            try:
                out_doc.set_toc(merged_toc)
            except Exception as exc:
                if ctx:
                    ctx.warn(f"Could not preserve all bookmarks: {exc}")

        if ctx:
            ctx.progress(95.0, f"Saving {os.path.basename(output_path)}")
        saved_path = save_pdf(
            out_doc,
            output_path,
            overwrite=overwrite,
            compressed=compressed,
            pdf_version=pdf_version,
            garbage=4,
        )
        total_pages = out_doc.page_count
        file_size = os.path.getsize(saved_path)
        if ctx:
            ctx.progress(100.0, "Merge completed")
            ctx.success(f"Merged {files_done} files ({total_pages} pages, {format_bytes(file_size)}) -> {saved_path}")
        return {
            "output_path": saved_path,
            "total_pages": total_pages,
            "files_merged": files_done,
            "file_size": file_size,
        }
    finally:
        out_doc.close()


def estimate_split_count(
    total_pages: int,
    split_mode: str,
    n_pages: int = 1,
    split_after: str = "",
    bookmark_pages_at_level: int = 0,
) -> int | None:
    """Predict output file count for split modes (returns None for SIZE mode)."""
    if total_pages <= 0:
        return 0
    mode = (split_mode or "").strip().upper()
    if mode == "BURST":
        return total_pages
    if mode == "NSPLIT":
        n = max(1, int(n_pages))
        return (total_pages + n - 1) // n
    if mode == "EVEN":
        return (total_pages + 1) // 2
    if mode == "ODD":
        return 1 + (total_pages // 2)
    if mode == "SPLIT":
        try:
            pts = parse_split_after_pages(split_after, total_pages)
            return len(pts) + 1
        except Exception:
            return None
    if mode == "BLEVEL":
        return bookmark_pages_at_level if bookmark_pages_at_level > 0 else None
    return None


def _build_split_chunks_by_size(
    src: pymupdf.Document,
    size_bytes: int,
    compressed: bool,
    pdf_version: str,
    ctx: TaskContext | None,
) -> list[tuple[int, int, str]]:
    if size_bytes <= 0:
        raise ValueError("Target split size must be greater than 0 bytes.")

    ver_norm = (pdf_version or "default").strip().lower()
    use_objstms = bool(compressed) and ver_norm in ("default", "", "1.5", "1.6", "1.7")
    total = src.page_count
    chunks: list[tuple[int, int, str]] = []
    start = 0

    while start < total:
        if ctx:
            ctx.check_cancel()
            ctx.progress((start / total) * 50.0, f"Calculating size split from page {start + 1}/{total}")
        cur_doc = pymupdf.open()
        end = start
        try:
            for p in range(start, total):
                if ctx:
                    ctx.check_cancel()
                cur_doc.insert_pdf(
                    src, from_page=p, to_page=p, links=1, annots=1, widgets=1, join_duplicates=1
                )
                raw = cur_doc.tobytes(
                    garbage=4,
                    deflate=1 if compressed else 0,
                    deflate_images=1 if compressed else 0,
                    deflate_fonts=1 if compressed else 0,
                    use_objstms=1 if use_objstms else 0,
                )
                if len(raw) > size_bytes and p > start:
                    end = p - 1
                    break
                end = p
        finally:
            cur_doc.close()
        chunks.append((start, end, ""))
        start = end + 1

    return chunks


def _build_split_chunks_by_bookmarks(src: pymupdf.Document, level: int) -> list[tuple[int, int, str]]:
    if level < 1:
        raise ValueError("Bookmark level must be >= 1.")
    total = src.page_count
    toc = src.get_toc(simple=True)
    targets: list[tuple[int, str]] = []
    seen_pages: set[int] = set()
    for entry in toc:
        lvl, title, page_1b = int(entry[0]), str(entry[1]), int(entry[2])
        if lvl == level and 1 <= page_1b <= total:
            p0 = page_1b - 1
            if p0 not in seen_pages:
                seen_pages.add(p0)
                targets.append((p0, title))

    if not targets:
        raise ValueError(f"No bookmarks found at level {level}.")

    targets.sort(key=lambda x: x[0])
    chunks: list[tuple[int, int, str]] = []
    if targets[0][0] > 0:
        chunks.append((0, targets[0][0] - 1, "FrontMatter"))

    for i, (start_p, title) in enumerate(targets):
        end_p = (targets[i + 1][0] - 1) if (i + 1 < len(targets)) else (total - 1)
        if end_p >= start_p:
            chunks.append((start_p, end_p, title))
    return chunks


def split_pdf(
    input_path: str,
    output_dir: str,
    split_mode: str,
    password: str = "",
    prefix: str = "pdfsam_",
    n_pages: int = 1,
    split_after: str = "",
    size_bytes: int = 1048576,
    bookmark_level: int = 1,
    overwrite: bool = False,
    compressed: bool = True,
    pdf_version: str = "default",
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Split a PDF using one of PDFsam's 7 modes: BURST, NSPLIT, EVEN, ODD, SPLIT, SIZE, BLEVEL."""
    mode = (split_mode or "").strip().upper()
    valid_modes = {"BURST", "NSPLIT", "EVEN", "ODD", "SPLIT", "SIZE", "BLEVEL"}
    if mode not in valid_modes:
        raise ValueError(f"Unsupported split mode: '{split_mode}'. Expected one of {sorted(valid_modes)}")

    out_dir_path = Path(output_dir)
    out_dir_path.mkdir(parents=True, exist_ok=True)
    basename = Path(input_path).stem
    ts = make_timestamp()

    src = open_pdf(input_path, password)
    try:
        total = src.page_count
        if total == 0:
            raise ValueError("Source PDF has 0 pages.")

        chunks: list[tuple[int, int, str]] = []
        if mode == "BURST":
            chunks = [(i, i, "") for i in range(total)]
        elif mode == "NSPLIT":
            if n_pages < 1:
                raise ValueError("Number of pages (N) must be >= 1.")
            chunks = [(i, min(i + n_pages - 1, total - 1), "") for i in range(0, total, n_pages)]
        elif mode == "EVEN":
            chunks = [(i, min(i + 1, total - 1), "") for i in range(0, total, 2)]
        elif mode == "ODD":
            chunks.append((0, 0, ""))
            for i in range(1, total, 2):
                chunks.append((i, min(i + 1, total - 1), ""))
        elif mode == "SPLIT":
            pts = parse_split_after_pages(split_after, total)
            start = 0
            for pt in pts:
                end = pt - 1
                if end >= start:
                    chunks.append((start, end, ""))
                start = pt
            if start < total:
                chunks.append((start, total - 1, ""))
        elif mode == "SIZE":
            chunks = _build_split_chunks_by_size(src, size_bytes, compressed, pdf_version, ctx)
        elif mode == "BLEVEL":
            chunks = _build_split_chunks_by_bookmarks(src, bookmark_level)

        src_toc = src.get_toc(simple=True)
        out_files: list[str] = []
        used_names: set[str] = set()
        total_chunks = len(chunks)

        for idx, (start_p, end_p, bm_name) in enumerate(chunks):
            if ctx:
                ctx.check_cancel()
                pct = (50.0 + (idx / total_chunks) * 50.0) if mode == "SIZE" else ((idx / total_chunks) * 100.0)
                ctx.progress(pct, f"Writing part {idx + 1}/{total_chunks} (pages {start_p + 1}-{end_p + 1})")

            fname = format_output_name(
                prefix=prefix,
                basename=basename,
                current_page=start_p + 1,
                file_number=idx + 1,
                total_pages=total,
                bookmark_name=bm_name,
                timestamp=ts,
                mode="split",
            )
            if fname.lower() in used_names:
                stem, ext = os.path.splitext(fname)
                counter = 2
                while f"{stem}_{counter}{ext}".lower() in used_names:
                    counter += 1
                fname = f"{stem}_{counter}{ext}"
            used_names.add(fname.lower())

            target_path = str(out_dir_path / fname)
            part_doc = pymupdf.open()
            try:
                part_doc.insert_pdf(
                    src, from_page=start_p, to_page=end_p, links=1, annots=1, widgets=1, join_duplicates=1
                )
                if src_toc:
                    page_map = {p + 1: (p - start_p + 1) for p in range(start_p, end_p + 1)}
                    part_toc = _remap_toc(src_toc, page_map)
                    if part_toc:
                        try:
                            part_doc.set_toc(part_toc)
                        except Exception:
                            pass
                saved = save_pdf(
                    part_doc,
                    target_path,
                    overwrite=overwrite,
                    compressed=compressed,
                    pdf_version=pdf_version,
                    garbage=4,
                )
                out_files.append(saved)
            finally:
                part_doc.close()

        if ctx:
            ctx.progress(100.0, "Split completed")
            ctx.success(f"Split into {len(out_files)} files in {output_dir}")
        return {
            "output_files": out_files,
            "output_dir": str(out_dir_path),
            "count": len(out_files),
        }
    finally:
        src.close()


def alternate_mix_pdfs(
    file1: str,
    file2: str,
    output_path: str,
    password1: str = "",
    password2: str = "",
    reverse_first: bool = False,
    reverse_second: bool = False,
    step1: int = 1,
    step2: int = 1,
    overwrite: bool = False,
    compressed: bool = True,
    pdf_version: str = "default",
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Alternate-mix pages from two PDFs with optional reversal and step sizes."""
    if step1 < 1 or step2 < 1:
        raise ValueError("Step counts must be >= 1.")

    doc1 = open_pdf(file1, password1)
    doc2 = open_pdf(file2, password2)
    out_doc = pymupdf.open()
    try:
        seq1 = list(range(doc1.page_count))
        seq2 = list(range(doc2.page_count))
        if reverse_first:
            seq1.reverse()
        if reverse_second:
            seq2.reverse()

        total_pages = len(seq1) + len(seq2)
        i1 = 0
        i2 = 0
        done = 0

        while i1 < len(seq1) or i2 < len(seq2):
            if ctx:
                ctx.check_cancel()
            for _ in range(step1):
                if i1 < len(seq1):
                    p = seq1[i1]
                    out_doc.insert_pdf(
                        doc1, from_page=p, to_page=p, links=1, annots=1, widgets=1, join_duplicates=1
                    )
                    i1 += 1
                    done += 1
            for _ in range(step2):
                if i2 < len(seq2):
                    p = seq2[i2]
                    out_doc.insert_pdf(
                        doc2, from_page=p, to_page=p, links=1, annots=1, widgets=1, join_duplicates=1
                    )
                    i2 += 1
                    done += 1
            if ctx and total_pages > 0:
                ctx.progress((done / total_pages) * 90.0, f"Mixing pages ({done}/{total_pages})")

        if out_doc.page_count == 0:
            raise ValueError("Both input documents have 0 pages.")

        if ctx:
            ctx.progress(95.0, f"Saving {os.path.basename(output_path)}")
        saved = save_pdf(
            out_doc,
            output_path,
            overwrite=overwrite,
            compressed=compressed,
            pdf_version=pdf_version,
            garbage=4,
        )
        file_size = os.path.getsize(saved)
        if ctx:
            ctx.progress(100.0, "Alternate mix completed")
            ctx.success(f"Mixed {out_doc.page_count} pages ({format_bytes(file_size)}) -> {saved}")
        return {"output_path": saved, "total_pages": out_doc.page_count, "file_size": file_size}
    finally:
        out_doc.close()
        doc1.close()
        doc2.close()


def rotate_pdfs(
    items: list[dict[str, str]],
    output_dir: str,
    degrees: int,
    pages_mode: str = "all",
    custom_pages: str = "",
    prefix: str = "pdfsam_",
    overwrite: bool = False,
    compressed: bool = True,
    pdf_version: str = "default",
    same_as_source: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Batch rotate pages (90/180/270 CW) across multiple PDF files."""
    if degrees not in (90, 180, 270):
        raise ValueError("Rotation degrees must be 90, 180, or 270.")
    if not items:
        raise ValueError("No input PDF files selected for rotation.")

    out_dir_path = Path(output_dir) if output_dir else Path(items[0]["path"]).parent
    if not same_as_source:
        out_dir_path.mkdir(parents=True, exist_ok=True)
    pmode = (pages_mode or "all").strip().lower()
    ts = make_timestamp()
    out_files: list[str] = []

    for idx, item in enumerate(items):
        if ctx:
            ctx.check_cancel()
            ctx.progress((idx / len(items)) * 100.0, f"Rotating {os.path.basename(item['path'])}")

        src_path = item["path"]
        pw = item.get("password", "")
        basename = Path(src_path).stem
        out_name = format_output_name(
            prefix=prefix,
            basename=basename,
            timestamp=ts,
            mode="rotate",
        )
        item_dir = Path(src_path).parent if same_as_source else out_dir_path
        item_dir.mkdir(parents=True, exist_ok=True)
        target_path = str(item_dir / out_name)

        doc = open_pdf(src_path, pw)
        try:
            total = doc.page_count
            if pmode == "all":
                target_indices = set(range(total))
            elif pmode == "even":
                target_indices = {i for i in range(total) if (i + 1) % 2 == 0}
            elif pmode == "odd":
                target_indices = {i for i in range(total) if (i + 1) % 2 == 1}
            elif pmode == "custom":
                target_indices = set(parse_page_selection(custom_pages, total))
            else:
                raise ValueError(f"Invalid pages filter: '{pages_mode}'")

            for p_idx in target_indices:
                page = doc[p_idx]
                page.set_rotation((page.rotation + degrees) % 360)

            saved = save_pdf(
                doc,
                target_path,
                overwrite=overwrite,
                compressed=compressed,
                pdf_version=pdf_version,
                garbage=4,
                close_before_replace=True,
            )
            out_files.append(saved)
        finally:
            if not getattr(doc, "is_closed", False):
                doc.close()

    final_dir = str(Path(out_files[0]).parent) if out_files else str(out_dir_path)
    if ctx:
        ctx.progress(100.0, "Rotate completed")
        ctx.success(f"Rotated {len(out_files)} files -> {final_dir}")
    return {"output_files": out_files, "output_dir": final_dir, "count": len(out_files)}


def compose_pages(
    page_specs: list[PageSpec],
    output_path: str,
    overwrite: bool = False,
    compressed: bool = True,
    pdf_version: str = "default",
    preserve_bookmarks: bool = True,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Build a PDF from an ordered list of PageSpec (Visual Reorder & Visual Composer).

    Deduplicates shared binary streams via garbage=4 + join_duplicates=1, groups contiguous
    unrotated runs, and preserves source bookmarks mapped to output pages.
    """
    if not page_specs:
        raise ValueError("No pages selected to export.")

    open_docs: dict[tuple[str, str], pymupdf.Document] = {}
    out_doc = pymupdf.open()
    total = len(page_specs)

    try:
        # Group consecutive specs from the same source with consecutive page_index & extra_rotation==0
        runs: list[list[PageSpec]] = []
        for spec in page_specs:
            abs_src = os.path.abspath(spec.source_path)
            if (
                runs
                and runs[-1][0].extra_rotation % 360 == 0
                and spec.extra_rotation % 360 == 0
                and os.path.abspath(runs[-1][-1].source_path) == abs_src
                and (runs[-1][-1].password or "") == (spec.password or "")
                and spec.page_index == runs[-1][-1].page_index + 1
            ):
                runs[-1].append(spec)
            else:
                runs.append([spec])

        # Map (abs_src, orig_1based) -> first out_1based for bookmark remapping
        page_maps: dict[tuple[str, str], dict[int, int]] = {}
        done = 0

        for run in runs:
            if ctx:
                ctx.check_cancel()
                ctx.progress((done / total) * 90.0, f"Composing pages ({done + 1}/{total})")

            first = run[0]
            key = (os.path.abspath(first.source_path), first.password or "")
            if key not in open_docs:
                open_docs[key] = open_pdf(first.source_path, first.password)
            src = open_docs[key]

            for sp in run:
                if sp.page_index < 0 or sp.page_index >= src.page_count:
                    raise IndexError(
                        f"Page index {sp.page_index + 1} out of range for {os.path.basename(sp.source_path)}"
                    )

            out_start_1b = out_doc.page_count + 1
            pmap = page_maps.setdefault(key, {})
            for offset, sp in enumerate(run):
                pmap.setdefault(sp.page_index + 1, out_start_1b + offset)

            out_doc.insert_pdf(
                src,
                from_page=run[0].page_index,
                to_page=run[-1].page_index,
                links=1,
                annots=1,
                widgets=1,
                join_duplicates=1,
            )
            if len(run) == 1 and first.extra_rotation % 360 != 0:
                out_page = out_doc[-1]
                out_page.set_rotation((out_page.rotation + first.extra_rotation) % 360)

            done += len(run)

        merged_toc: list[list[Any]] = []
        if preserve_bookmarks:
            for key, src_doc in open_docs.items():
                src_toc = src_doc.get_toc(simple=True)
                if src_toc and key in page_maps:
                    merged_toc.extend(_remap_toc(src_toc, page_maps[key]))

        # Close all source handles BEFORE saving (crucial on Windows when overwriting Same as source!)
        for d in open_docs.values():
            d.close()
        open_docs.clear()

        if merged_toc:
            try:
                out_doc.set_toc(merged_toc)
            except Exception:
                pass

        if ctx:
            ctx.progress(95.0, f"Saving {os.path.basename(output_path)}")
        saved = save_pdf(
            out_doc,
            output_path,
            overwrite=overwrite,
            compressed=compressed,
            pdf_version=pdf_version,
            garbage=4,
        )
        total_out = out_doc.page_count
        file_size = os.path.getsize(saved)
        if ctx:
            ctx.progress(100.0, "Export completed")
            ctx.success(f"Exported {total_out} pages ({format_bytes(file_size)}) -> {saved}")
        return {"output_path": saved, "total_pages": total_out, "file_size": file_size}
    finally:
        for d in open_docs.values():
            try:
                d.close()
            except Exception:
                pass
        out_doc.close()
