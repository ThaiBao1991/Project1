"""Low-level PyMuPDF helpers: safe open, metadata inspection, and atomic save."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

import pymupdf

SUPPORTED_PDF_VERSIONS = ("default", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7")


@dataclass
class PdfFileInfo:
    path: str
    filename: str
    page_count: int = 0
    pdf_version: str = ""
    encrypted: bool = False
    needs_password: bool = False
    password: str = ""
    file_size: int = 0
    title: str = ""
    author: str = ""
    subject: str = ""
    keywords: str = ""
    creator: str = ""
    producer: str = ""
    max_bookmark_depth: int = 0
    attachment_count: int = 0
    error: str = ""


def format_bytes(num_bytes: int) -> str:
    size = float(max(0, num_bytes))
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024.0 or unit == "GB":
            return f"{int(size)} {unit}" if unit == "B" else f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{num_bytes} B"


def _read_header_version(path: str) -> str:
    try:
        with open(path, "rb") as fh:
            head = fh.read(32)
        m = re.search(rb"%PDF-(\d+\.\d+)", head)
        if m:
            return m.group(1).decode("ascii", errors="ignore")
    except Exception:
        pass
    return ""


def open_pdf(path: str, password: str = "") -> pymupdf.Document:
    """Open a PDF file and authenticate with password if needed."""
    p = str(path)
    if not os.path.isfile(p):
        raise FileNotFoundError(f"PDF file not found: {p}")
    doc = pymupdf.open(p)
    if doc.needs_pass:
        if not password or not doc.authenticate(password):
            doc.close()
            raise PermissionError(f"Password required or incorrect for: {os.path.basename(p)}")
    return doc


def inspect_pdf(path: str, password: str = "") -> PdfFileInfo:
    """Extract PDF metadata, version, encryption, bookmark depth, and attachment count."""
    p = str(path)
    name = os.path.basename(p)
    file_size = os.path.getsize(p) if os.path.isfile(p) else 0
    header_ver = _read_header_version(p)

    try:
        doc = pymupdf.open(p)
    except Exception as exc:
        return PdfFileInfo(path=p, filename=name, file_size=file_size, error=str(exc))

    try:
        is_enc = bool(doc.is_encrypted)
        needs_pw = bool(doc.needs_pass)
        if needs_pw:
            if password and doc.authenticate(password):
                needs_pw = False
            else:
                return PdfFileInfo(
                    path=p,
                    filename=name,
                    pdf_version=header_ver,
                    encrypted=True,
                    needs_password=True,
                    password=password,
                    file_size=file_size,
                    error="Encrypted (password required)",
                )

        meta = doc.metadata or {}
        fmt = meta.get("format", "") or header_ver
        ver = fmt.replace("PDF ", "").strip() or header_ver
        toc = doc.get_toc(simple=True)
        max_depth = max((int(item[0]) for item in toc), default=0) if toc else 0
        att_count = doc.embfile_count()

        return PdfFileInfo(
            path=p,
            filename=name,
            page_count=doc.page_count,
            pdf_version=ver,
            encrypted=is_enc,
            needs_password=False,
            password=password,
            file_size=file_size,
            title=meta.get("title", "") or "",
            author=meta.get("author", "") or "",
            subject=meta.get("subject", "") or "",
            keywords=meta.get("keywords", "") or "",
            creator=meta.get("creator", "") or "",
            producer=meta.get("producer", "") or "",
            max_bookmark_depth=max_depth,
            attachment_count=att_count,
        )
    finally:
        doc.close()


def ensure_unique_or_overwrite(path: str, overwrite: bool) -> str:
    if os.path.exists(path) and not overwrite:
        raise FileExistsError(f"Output file already exists (overwrite is disabled): {path}")
    return path


def _patch_pdf_version_header(file_path: str, pdf_version: str) -> None:
    """Safely update 8-byte %PDF-1.x header in-place without shifting xref offsets."""
    if not pdf_version or pdf_version == "default":
        return
    if not re.fullmatch(r"1\.[0-7]", pdf_version):
        return
    target = f"%PDF-{pdf_version}".encode("ascii")
    with open(file_path, "r+b") as fh:
        head = fh.read(8)
        if head.startswith(b"%PDF-1.") and len(head) == len(target):
            fh.seek(0)
            fh.write(target)


def save_pdf(
    doc: pymupdf.Document,
    output_path: str,
    overwrite: bool = False,
    compressed: bool = True,
    pdf_version: str = "default",
    encryption: int | None = None,
    user_pw: str | None = None,
    owner_pw: str | None = None,
    permissions: int | None = None,
    garbage: int = 4,
    clean: bool = False,
    close_before_replace: bool = False,
) -> str:
    """Save a PyMuPDF document safely via sibling temp file and atomic replace."""
    out = os.path.abspath(str(output_path))
    ensure_unique_or_overwrite(out, overwrite=overwrite)
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    ver_norm = (pdf_version or "default").strip().lower()
    use_objstms = bool(compressed) and ver_norm in ("default", "", "1.5", "1.6", "1.7")

    save_kwargs: dict[str, object] = {
        "garbage": garbage,
        "clean": 1 if clean else 0,
        "deflate": 1 if compressed else 0,
        "deflate_images": 1 if compressed else 0,
        "deflate_fonts": 1 if compressed else 0,
        "use_objstms": 1 if use_objstms else 0,
    }
    if encryption is not None:
        save_kwargs["encryption"] = encryption
        if user_pw is not None:
            save_kwargs["user_pw"] = user_pw
        if owner_pw is not None:
            save_kwargs["owner_pw"] = owner_pw
        if permissions is not None:
            save_kwargs["permissions"] = permissions

    tmp_path = f"{out}.pdfsam_tmp"
    if os.path.exists(tmp_path):
        os.remove(tmp_path)

    try:
        doc.save(tmp_path, **save_kwargs)
        _patch_pdf_version_header(tmp_path, ver_norm)
        if close_before_replace and not getattr(doc, "is_closed", False):
            # Release Windows file lock on source PDF before atomic os.replace
            doc.close()
        os.replace(tmp_path, out)
    except Exception:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
        raise

    return out
