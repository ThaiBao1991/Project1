"""Extended PDF utilities: Protect/Unlock, Compress, PDF <-> Images, Metadata & Attachments."""

from __future__ import annotations

import io
import os
from pathlib import Path
from typing import Any

import pymupdf
from PIL import Image, ImageOps

from app.core.page_ranges import parse_page_selection
from app.core.pdf_utils import ensure_unique_or_overwrite, format_bytes, open_pdf, save_pdf
from app.core.prefix_parser import format_output_name, make_timestamp
from app.core.worker import TaskContext

ENCRYPTION_ALGORITHMS = {
    "AES-256": pymupdf.PDF_ENCRYPT_AES_256,
    "AES-128": pymupdf.PDF_ENCRYPT_AES_128,
    "RC4-128": pymupdf.PDF_ENCRYPT_RC4_128,
}

PAGE_SIZE_MAP_PT: dict[str, tuple[float, float] | None] = {
    "original": None,
    "a4_portrait": (595.28, 841.89),
    "a4_landscape": (841.89, 595.28),
    "letter_portrait": (612.0, 792.0),
    "letter_landscape": (792.0, 612.0),
}


def encrypt_pdfs(
    items: list[dict[str, str]],
    output_dir: str,
    user_pw: str = "",
    owner_pw: str = "",
    algorithm: str = "AES-256",
    allow_print: bool = True,
    allow_copy: bool = True,
    allow_modify: bool = False,
    allow_annotate: bool = True,
    prefix: str = "protected_",
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Encrypt PDFs with User/Owner passwords and permission flags."""
    if not items:
        raise ValueError("No input PDF files provided.")
    if not user_pw and not owner_pw:
        raise ValueError("Please enter at least a User password or an Owner password.")

    enc_method = ENCRYPTION_ALGORITHMS.get(algorithm.upper(), pymupdf.PDF_ENCRYPT_AES_256)
    perms = pymupdf.PDF_PERM_ACCESSIBILITY
    if allow_print:
        perms |= pymupdf.PDF_PERM_PRINT
    if allow_copy:
        perms |= pymupdf.PDF_PERM_COPY
    if allow_modify:
        perms |= pymupdf.PDF_PERM_MODIFY
    if allow_annotate:
        perms |= pymupdf.PDF_PERM_ANNOTATE

    out_dir_path = Path(output_dir)
    out_dir_path.mkdir(parents=True, exist_ok=True)
    ts = make_timestamp()
    out_files: list[str] = []

    for idx, item in enumerate(items):
        if ctx:
            ctx.check_cancel()
            ctx.progress((idx / len(items)) * 100.0, f"Encrypting {os.path.basename(item['path'])}")
        src_path = item["path"]
        src_pw = item.get("password", "")
        out_name = format_output_name(prefix, Path(src_path).stem, timestamp=ts, mode="generic")
        target = str(out_dir_path / out_name)

        doc = open_pdf(src_path, src_pw)
        try:
            saved = save_pdf(
                doc,
                target,
                overwrite=overwrite,
                compressed=True,
                encryption=enc_method,
                user_pw=user_pw or "",
                owner_pw=owner_pw or user_pw or "",
                permissions=perms,
                close_before_replace=True,
            )
            out_files.append(saved)
        finally:
            if not getattr(doc, "is_closed", False):
                doc.close()

    if ctx:
        ctx.progress(100.0, "Encryption completed")
        ctx.success(f"Encrypted {len(out_files)} files -> {output_dir}")
    return {"output_files": out_files, "output_dir": str(out_dir_path), "count": len(out_files)}


def decrypt_pdfs(
    items: list[dict[str, str]],
    output_dir: str,
    default_password: str = "",
    prefix: str = "unlocked_",
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Remove password protection from one or more PDFs."""
    if not items:
        raise ValueError("No input PDF files provided.")

    out_dir_path = Path(output_dir)
    out_dir_path.mkdir(parents=True, exist_ok=True)
    ts = make_timestamp()
    out_files: list[str] = []

    for idx, item in enumerate(items):
        if ctx:
            ctx.check_cancel()
            ctx.progress((idx / len(items)) * 100.0, f"Unlocking {os.path.basename(item['path'])}")
        src_path = item["path"]
        pw = item.get("password") or default_password
        out_name = format_output_name(prefix, Path(src_path).stem, timestamp=ts, mode="generic")
        target = str(out_dir_path / out_name)

        doc = open_pdf(src_path, pw)
        try:
            saved = save_pdf(
                doc,
                target,
                overwrite=overwrite,
                compressed=True,
                encryption=pymupdf.PDF_ENCRYPT_NONE,
                close_before_replace=True,
            )
            out_files.append(saved)
        finally:
            if not getattr(doc, "is_closed", False):
                doc.close()

    if ctx:
        ctx.progress(100.0, "Unlock completed")
        ctx.success(f"Unlocked {len(out_files)} files -> {output_dir}")
    return {"output_files": out_files, "output_dir": str(out_dir_path), "count": len(out_files)}


def _downsample_doc_images(
    doc: pymupdf.Document,
    target_dpi: int,
    jpeg_quality: int,
    ctx: TaskContext | None = None,
) -> int:
    """Re-encode oversized raster images as JPEG when doing so strictly reduces byte size."""
    processed_xrefs: set[int] = set()
    replaced = 0
    max_edge_px = max(256, int(target_dpi * 11.7))  # ~A4 long edge at target DPI

    for page_idx in range(doc.page_count):
        if ctx:
            ctx.check_cancel()
        page = doc[page_idx]
        for img_info in page.get_images(full=True):
            xref = img_info[0]
            smask = img_info[1]
            if xref in processed_xrefs or smask != 0:
                continue
            processed_xrefs.add(xref)

            try:
                extracted = doc.extract_image(xref)
                raw_bytes = extracted.get("image")
                if not raw_bytes or len(raw_bytes) < 8192:
                    continue
                pil_img = Image.open(io.BytesIO(raw_bytes))
                if pil_img.mode in ("RGBA", "LA", "P"):
                    # Keep alpha-backed/indexed graphics intact or convert non-alpha P safely
                    if pil_img.mode == "P" and "transparency" in pil_img.info:
                        continue
                    if pil_img.mode in ("RGBA", "LA"):
                        continue
                    pil_img = pil_img.convert("RGB")
                elif pil_img.mode not in ("RGB", "L"):
                    pil_img = pil_img.convert("RGB")

                w, h = pil_img.size
                scale = min(1.0, max_edge_px / max(w, h))
                if scale < 0.98:
                    new_w = max(1, int(w * scale))
                    new_h = max(1, int(h * scale))
                    pil_img = pil_img.resize((new_w, new_h), Image.Resampling.LANCZOS)

                buf = io.BytesIO()
                pil_img.save(buf, format="JPEG", quality=jpeg_quality, optimize=True)
                new_bytes = buf.getvalue()
                if len(new_bytes) < len(raw_bytes) * 0.92:
                    page.replace_image(xref, stream=new_bytes)
                    replaced += 1
            except Exception:
                continue
    return replaced


def compress_pdfs(
    items: list[dict[str, str]],
    output_dir: str,
    preset: str = "balanced",
    dpi: int = 150,
    jpeg_quality: int = 75,
    prefix: str = "compressed_",
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Compress PDFs using lossless structural cleanup and optional image downsampling."""
    if not items:
        raise ValueError("No input PDF files provided.")

    preset_norm = (preset or "balanced").strip().lower()
    if preset_norm == "lossless":
        eff_dpi, eff_q = 0, 100
    elif preset_norm == "strong":
        eff_dpi, eff_q = 100, 55
    elif preset_norm == "custom":
        eff_dpi, eff_q = max(50, int(dpi)), max(20, min(95, int(jpeg_quality)))
    else:
        eff_dpi, eff_q = 150, 75

    out_dir_path = Path(output_dir)
    out_dir_path.mkdir(parents=True, exist_ok=True)
    ts = make_timestamp()
    stats: list[dict[str, Any]] = []
    total_before = 0
    total_after = 0

    for idx, item in enumerate(items):
        if ctx:
            ctx.check_cancel()
            ctx.progress((idx / len(items)) * 100.0, f"Compressing {os.path.basename(item['path'])}")

        src_path = item["path"]
        pw = item.get("password", "")
        before_bytes = os.path.getsize(src_path)
        out_name = format_output_name(prefix, Path(src_path).stem, timestamp=ts, mode="generic")
        target = str(out_dir_path / out_name)

        doc = open_pdf(src_path, pw)
        try:
            if eff_dpi > 0:
                _downsample_doc_images(doc, eff_dpi, eff_q, ctx=ctx)
            try:
                doc.subset_fonts()
            except Exception:
                pass
            saved = save_pdf(
                doc,
                target,
                overwrite=overwrite,
                compressed=True,
                pdf_version="1.5",
                garbage=4,
                clean=True,
                close_before_replace=True,
            )
        finally:
            if not getattr(doc, "is_closed", False):
                doc.close()

        after_bytes = os.path.getsize(saved)
        total_before += before_bytes
        total_after += after_bytes
        saved_pct = ((before_bytes - after_bytes) / before_bytes * 100.0) if before_bytes > 0 else 0.0
        stats.append(
            {
                "source": src_path,
                "output_path": saved,
                "before_bytes": before_bytes,
                "after_bytes": after_bytes,
                "saved_pct": saved_pct,
            }
        )
        if ctx:
            ctx.info(
                f"{os.path.basename(saved)}: {format_bytes(before_bytes)} -> {format_bytes(after_bytes)} ({saved_pct:.1f}%)"
            )

    overall_pct = ((total_before - total_after) / total_before * 100.0) if total_before > 0 else 0.0
    if ctx:
        ctx.progress(100.0, "Compression completed")
        ctx.success(
            f"Compressed {len(stats)} files: {format_bytes(total_before)} -> {format_bytes(total_after)} ({overall_pct:.1f}% saved)"
        )
    return {
        "files": stats,
        "output_files": [s["output_path"] for s in stats],
        "output_dir": str(out_dir_path),
        "total_before": total_before,
        "total_after": total_after,
        "overall_saved_pct": overall_pct,
    }


def pdf_to_images(
    input_path: str,
    output_dir: str,
    password: str = "",
    page_selection: str = "All",
    img_format: str = "png",
    dpi: int = 150,
    jpeg_quality: int = 90,
    prefix: str = "[BASENAME]_p[CURRENTPAGE###]",
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Render selected PDF pages to PNG, JPG, or WebP images."""
    fmt = (img_format or "png").strip().lower()
    if fmt == "jpeg":
        fmt = "jpg"
    if fmt not in ("png", "jpg", "webp"):
        raise ValueError(f"Unsupported image format: '{img_format}'")

    out_dir_path = Path(output_dir)
    out_dir_path.mkdir(parents=True, exist_ok=True)
    basename = Path(input_path).stem
    ts = make_timestamp()
    ext = f".{fmt}"

    doc = open_pdf(input_path, password)
    try:
        indices = parse_page_selection(page_selection, doc.page_count)
        out_files: list[str] = []
        total_sel = len(indices)

        for seq, p_idx in enumerate(indices):
            if ctx:
                ctx.check_cancel()
                ctx.progress((seq / max(total_sel, 1)) * 100.0, f"Rendering page {p_idx + 1}")

            fname = format_output_name(
                prefix=prefix,
                basename=basename,
                current_page=p_idx + 1,
                file_number=seq + 1,
                total_pages=doc.page_count,
                timestamp=ts,
                mode="split",
                ext=ext,
            )
            target = str(out_dir_path / fname)
            ensure_unique_or_overwrite(target, overwrite)

            pix = doc[p_idx].get_pixmap(dpi=dpi, alpha=False)
            pil_img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            if fmt == "png":
                pil_img.save(target, format="PNG", optimize=True)
            elif fmt == "jpg":
                pil_img.save(target, format="JPEG", quality=jpeg_quality, optimize=True)
            else:
                pil_img.save(target, format="WEBP", quality=jpeg_quality)
            out_files.append(target)

        if ctx:
            ctx.progress(100.0, "Image export completed")
            ctx.success(f"Exported {len(out_files)} images -> {output_dir}")
        return {"output_files": out_files, "output_dir": str(out_dir_path), "count": len(out_files)}
    finally:
        if not getattr(doc, "is_closed", False):
            doc.close()


def images_to_pdf(
    image_paths: list[str],
    output_path: str,
    page_size: str = "original",
    margin_mm: float = 0.0,
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Combine multiple image files into a single PDF document."""
    if not image_paths:
        raise ValueError("No input image files selected.")

    size_key = (page_size or "original").strip().lower()
    if size_key not in PAGE_SIZE_MAP_PT:
        raise ValueError(f"Unsupported page size: '{page_size}'")
    fixed_dims = PAGE_SIZE_MAP_PT[size_key]
    margin_pt = max(0.0, float(margin_mm)) * (72.0 / 25.4)

    out_doc = pymupdf.open()
    try:
        total = len(image_paths)
        for idx, img_path in enumerate(image_paths):
            if ctx:
                ctx.check_cancel()
                ctx.progress((idx / total) * 90.0, f"Adding {os.path.basename(img_path)}")

            with Image.open(img_path) as raw_im:
                im = ImageOps.exif_transpose(raw_im)
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    bg = Image.new("RGB", im.size, (255, 255, 255))
                    rgba = im.convert("RGBA")
                    bg.paste(rgba, mask=rgba.split()[3])
                    im = bg
                elif im.mode != "RGB":
                    im = im.convert("RGB")

                dpi_info = im.info.get("dpi", (96, 96))
                dpi_x = float(dpi_info[0]) if isinstance(dpi_info, tuple) and dpi_info[0] > 0 else 96.0
                dpi_y = float(dpi_info[1]) if isinstance(dpi_info, tuple) and dpi_info[1] > 0 else 96.0
                img_w_pt = im.width * 72.0 / dpi_x
                img_h_pt = im.height * 72.0 / dpi_y

                buf = io.BytesIO()
                im.save(buf, format="PNG")
                img_bytes = buf.getvalue()

            if fixed_dims is None:
                pw = img_w_pt + 2 * margin_pt
                ph = img_h_pt + 2 * margin_pt
                page = out_doc.new_page(width=pw, height=ph)
                rect = pymupdf.Rect(margin_pt, margin_pt, pw - margin_pt, ph - margin_pt)
            else:
                pw, ph = fixed_dims
                page = out_doc.new_page(width=pw, height=ph)
                avail_w = max(10.0, pw - 2 * margin_pt)
                avail_h = max(10.0, ph - 2 * margin_pt)
                scale = min(avail_w / img_w_pt, avail_h / img_h_pt)
                draw_w = img_w_pt * scale
                draw_h = img_h_pt * scale
                x0 = (pw - draw_w) / 2.0
                y0 = (ph - draw_h) / 2.0
                rect = pymupdf.Rect(x0, y0, x0 + draw_w, y0 + draw_h)

            page.insert_image(rect, stream=img_bytes)

        saved = save_pdf(out_doc, output_path, overwrite=overwrite, compressed=True)
        if ctx:
            ctx.progress(100.0, "Images to PDF completed")
            ctx.success(f"Created PDF ({out_doc.page_count} pages) -> {saved}")
        return {"output_path": saved, "total_pages": out_doc.page_count}
    finally:
        out_doc.close()


def update_metadata(
    input_path: str,
    output_path: str,
    metadata: dict[str, str],
    password: str = "",
    clear_all: bool = False,
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Update or completely wipe PDF document metadata."""
    doc = open_pdf(input_path, password)
    try:
        if clear_all:
            new_meta = {
                "title": "",
                "author": "",
                "subject": "",
                "keywords": "",
                "creator": "",
                "producer": "",
            }
            doc.set_metadata(new_meta)
            try:
                doc.del_xml_metadata()
            except Exception:
                pass
        else:
            current = doc.metadata or {}
            new_meta = {
                "title": metadata.get("title", current.get("title", "")),
                "author": metadata.get("author", current.get("author", "")),
                "subject": metadata.get("subject", current.get("subject", "")),
                "keywords": metadata.get("keywords", current.get("keywords", "")),
                "creator": metadata.get("creator", current.get("creator", "")),
                "producer": metadata.get("producer", current.get("producer", "")),
            }
            doc.set_metadata(new_meta)

        saved = save_pdf(doc, output_path, overwrite=overwrite, compressed=True, close_before_replace=True)
        if ctx:
            ctx.progress(100.0, "Metadata updated")
            ctx.success(f"Saved metadata -> {saved}")
        return {"output_path": saved, "metadata": new_meta}
    finally:
        if not getattr(doc, "is_closed", False):
            doc.close()


def list_attachments(input_path: str, password: str = "") -> list[dict[str, Any]]:
    """List embedded attachments inside a PDF."""
    doc = open_pdf(input_path, password)
    try:
        items: list[dict[str, Any]] = []
        for name in doc.embfile_names():
            info = doc.embfile_info(name)
            items.append(
                {
                    "name": name,
                    "filename": info.get("filename", name),
                    "size": int(info.get("size", 0) or 0),
                    "desc": info.get("desc", "") or "",
                }
            )
        return items
    finally:
        if not getattr(doc, "is_closed", False):
            doc.close()


def extract_attachments(
    input_path: str,
    output_dir: str,
    password: str = "",
    names: list[str] | None = None,
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Extract embedded attachments (Unpack) to a destination folder."""
    out_dir_path = Path(output_dir)
    out_dir_path.mkdir(parents=True, exist_ok=True)
    doc = open_pdf(input_path, password)
    try:
        all_names = doc.embfile_names()
        targets = [n for n in all_names if not names or n in names]
        if not targets:
            raise ValueError("No embedded attachments found to extract.")

        out_files: list[str] = []
        for idx, name in enumerate(targets):
            if ctx:
                ctx.check_cancel()
                ctx.progress((idx / len(targets)) * 100.0, f"Extracting {name}")
            info = doc.embfile_info(name)
            raw_fname = os.path.basename(info.get("filename") or name) or f"attachment_{idx + 1}"
            target_path = str(out_dir_path / raw_fname)
            ensure_unique_or_overwrite(target_path, overwrite)
            payload = doc.embfile_get(name)
            Path(target_path).write_bytes(payload)
            out_files.append(target_path)

        if ctx:
            ctx.progress(100.0, "Unpack completed")
            ctx.success(f"Extracted {len(out_files)} attachment(s) -> {output_dir}")
        return {"output_files": out_files, "output_dir": str(out_dir_path), "count": len(out_files)}
    finally:
        if not getattr(doc, "is_closed", False):
            doc.close()


def add_attachment(
    input_path: str,
    output_path: str,
    attach_path: str,
    password: str = "",
    desc: str = "",
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Embed a file attachment into a PDF document."""
    if not os.path.isfile(attach_path):
        raise FileNotFoundError(f"Attachment file not found: {attach_path}")
    payload = Path(attach_path).read_bytes()
    fname = os.path.basename(attach_path)

    doc = open_pdf(input_path, password)
    try:
        doc.embfile_add(fname, payload, filename=fname, ufilename=fname, desc=desc or fname)
        saved = save_pdf(doc, output_path, overwrite=overwrite, compressed=True, close_before_replace=True)
        if ctx:
            ctx.progress(100.0, "Attachment added")
            ctx.success(f"Attached '{fname}' -> {saved}")
        return {"output_path": saved, "attached": fname}
    finally:
        if not getattr(doc, "is_closed", False):
            doc.close()


def delete_attachment(
    input_path: str,
    output_path: str,
    attachment_name: str,
    password: str = "",
    overwrite: bool = False,
    ctx: TaskContext | None = None,
) -> dict[str, Any]:
    """Delete an embedded file attachment from a PDF document."""
    doc = open_pdf(input_path, password)
    try:
        if attachment_name not in doc.embfile_names():
            raise KeyError(f"Attachment '{attachment_name}' not found.")
        doc.embfile_del(attachment_name)
        saved = save_pdf(doc, output_path, overwrite=overwrite, compressed=True, close_before_replace=True)
        if ctx:
            ctx.progress(100.0, "Attachment deleted")
            ctx.success(f"Deleted attachment '{attachment_name}' -> {saved}")
        return {"output_path": saved, "deleted": attachment_name}
    finally:
        if not getattr(doc, "is_closed", False):
            doc.close()
