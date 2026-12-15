import os
import re

_DAY_HEADING = re.compile(r"(?m)^##\s+Day\s+(\d+[a-zA-Z]?)\s*[—–-]\s*([^\n]+)$")
_SOURCES_META = re.compile(r"<!--\s*sources:\s*([^>]+)\s*-->", re.IGNORECASE)
_URL_PDF = re.compile(r"(?:https?://[^\s\)]+/([^/\s\)\?#]+\.pdf))(?:\?[^\s\)]*)?", re.IGNORECASE)
_PAGES_META = re.compile(r"<!--\s*pages:\s*(\d+)-(\d+)\s*-->", re.IGNORECASE)
_ORIG_META = re.compile(r"<!--\s*orig_day:\s*[^>]+-->", re.IGNORECASE)
_PROMPT_SPLIT = re.compile(r"\*\*Prompt:\*\*(.*?)(?=\*\*Bài tập:\*\*|\*\*Tags:\*\*|\Z)", re.DOTALL)


def _split_prompt(prompt_text, words_per_day):
    """Chia prompt theo đoạn/dòng bảo toàn xuống dòng & khối code fence (không làm phẳng bằng .split())."""
    text = (prompt_text or "").strip()
    if len(text.split()) <= words_per_day:
        return [text]

    # Tách theo đoạn nhưng giữ nguyên khối ``` ... ``` không cắt giữa chừng
    lines = text.splitlines()
    blocks = []
    cur_block = []
    in_fence = False
    for ln in lines:
        stripped = ln.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            cur_block.append(ln)
            continue
        if not in_fence and stripped == "":
            if cur_block:
                blocks.append("\n".join(cur_block))
                cur_block = []
        else:
            cur_block.append(ln)
    if cur_block:
        blocks.append("\n".join(cur_block))

    chunks = []
    cur_parts = []
    cur_words = 0
    for blk in blocks:
        blk_words = len(blk.split())
        if cur_parts and (cur_words + blk_words) > words_per_day:
            chunks.append("\n\n".join(cur_parts).strip())
            cur_parts = [blk]
            cur_words = blk_words
        elif not cur_parts and blk_words > words_per_day and "```" not in blk:
            # Đoạn văn đơn quá dài không chứa code fence -> chia theo câu/từ
            words = blk.split()
            for i in range(0, len(words), words_per_day):
                chunks.append(" ".join(words[i : i + words_per_day]))
        else:
            cur_parts.append(blk)
            cur_words += blk_words
    if cur_parts:
        chunks.append("\n\n".join(cur_parts).strip())
    return [c for c in chunks if c]


def _extract_sources(day_content):
    sources = []
    for m in _SOURCES_META.finditer(day_content or ""):
        for part in m.group(1).split(","):
            s = part.strip()
            if s and s not in sources:
                sources.append(s)
    return sources


def _pdf_filename(day_content):
    """Tìm tên file PDF trong nội dung Day: ưu tiên URL (kể cả ?query), rồi metadata sources."""
    url_match = _URL_PDF.search(day_content or "")
    if url_match:
        return url_match.group(1)
    for part in _extract_sources(day_content):
        if part.lower().endswith(".pdf"):
            return part
    return None


def _restructure(
    seq_day_num,
    orig_day_id,
    clean_title,
    day_content,
    page_start,
    page_end,
    pdf_name,
    prompt_override,
    part_idx,
    num_parts,
):
    """Dựng lại 1 sub-Day với số Day tuần tự duy nhất, bảo toàn nguồn non-PDF và metadata."""
    existing_sources = _extract_sources(day_content)
    merged_sources = []
    if pdf_name:
        merged_sources.append(pdf_name)
    for src in existing_sources:
        if src not in merged_sources:
            merged_sources.append(src)

    content = _SOURCES_META.sub("", day_content)
    content = _PAGES_META.sub("", content)
    content = _ORIG_META.sub("", content).lstrip("\n")

    suffix = f" (Phần {part_idx}/{num_parts} - Trang {page_start}-{page_end})" if num_parts > 1 else f" (Trang {page_start}-{page_end})"
    sub_title = f"## Day {seq_day_num} — {clean_title}{suffix}"

    lines = []
    for line in content.splitlines():
        if line.startswith("**Prompt:**"):
            lines.append(line)
            if pdf_name and prompt_override:
                lines.append(prompt_override)
            continue
        lines.append(line)
    body = "\n".join(lines).strip()
    meta_lines = [f"<!-- orig_day: {orig_day_id} part: {part_idx}/{num_parts} -->"]
    if merged_sources:
        meta_lines.append(f"<!-- sources: {', '.join(merged_sources)} -->")
    meta_lines.append(f"<!-- pages: {page_start}-{page_end} -->")
    return f"{sub_title}\n" + "\n".join(meta_lines) + f"\n{body}\n"


def _restructure_text(
    seq_day_num,
    orig_day_id,
    clean_title,
    day_content,
    prompt_start,
    prompt_end,
    raw_prompt,
    intro,
    part_idx,
    num_parts,
):
    """Text-only: dựng sub-Day tuần tự từ phần Prompt gốc đã chia, giữ nguyên Bài tập/Tags."""
    pre = _ORIG_META.sub("", day_content[:prompt_start]).lstrip("\n")
    post = day_content[prompt_end:]
    body = intro + raw_prompt.strip() + "\n"
    sub_title = f"## Day {seq_day_num} — {clean_title} (Phần {part_idx}/{num_parts})"
    meta = f"<!-- orig_day: {orig_day_id} part: {part_idx}/{num_parts} -->\n"
    return f"{sub_title}\n{meta}{pre}**Prompt:**\n{body}{post.strip()}\n"


def expand_roadmap(
    roadmap_path,
    doc_dir,
    output_path,
    pages_per_day=10,
    words_per_day=400,
    log_callback=None,
):
    """Mở rộng roadmap: chia Day có PDF theo số trang, Day text-only theo từ.

    - Đánh số lại toàn bộ Day tuần tự `1..M` kèm `<!-- orig_day: N part: k/n -->`
      để `auto_ai_worker` (`day_XXXX.json`) và `verify_markdown()` KHÔNG bao giờ bị trùng/ghi đè.
    - Lazy-import `fitz` (PyMuPDF) chỉ khi thực sự gặp tệp PDF trong `doc_dir`.
    - Nếu không có Day nào cần tách hoặc bổ sung metadata PDF, giữ nguyên nội dung gốc byte-identical.
    """
    def log(msg):
        if log_callback:
            log_callback(msg)
        else:
            print(msg)

    log(f"📖 Đang đọc roadmap gốc: {os.path.basename(roadmap_path)} ...")
    with open(roadmap_path, "r", encoding="utf-8") as f:
        raw_content = f.read()

    content = raw_content.replace("\r\n", "\n").replace("\r", "\n")
    matches = list(_DAY_HEADING.finditer(content))
    if not matches:
        log("⚠ Không tìm thấy Day nào đúng định dạng '## Day N — ...'.")
        return False

    header = content[: matches[0].start()].strip()
    header_prefix = (header + "\n\n") if header else ""

    fitz_mod = None
    fitz_warned = False

    def _get_fitz():
        nonlocal fitz_mod, fitz_warned
        if fitz_mod is not None:
            return fitz_mod
        try:
            import fitz as _fitz
            fitz_mod = _fitz
            return fitz_mod
        except ImportError:
            if not fitz_warned:
                fitz_warned = True
                log("⚠ Chưa cài PyMuPDF (fitz) — bỏ qua tách trang PDF, tiếp tục chế độ text-only.")
            return None

    output_blocks = []
    seq_day = 0
    split_count = 0
    pdf_meta_added = 0

    for idx, match in enumerate(matches):
        orig_day_id = match.group(1).strip()
        clean_title = match.group(2).strip()
        body_start = match.end()
        body_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(content)
        day_content = content[body_start:body_end]

        pdf_name = _pdf_filename(day_content)
        pdf_path = None
        total_pages = 0
        if pdf_name and doc_dir and os.path.isdir(doc_dir):
            pdf_path = find_file(doc_dir, pdf_name)
            if pdf_path:
                fitz_ref = _get_fitz()
                if fitz_ref is not None:
                    try:
                        doc = fitz_ref.open(pdf_path)
                        total_pages = len(doc)
                        doc.close()
                    except Exception as e:
                        log(f"⚠ Không đọc được PDF '{pdf_name}': {e}")
            else:
                log(f"⚠ KHÔNG tìm thấy file '{pdf_name}' trong thư mục Docs.")

        if pdf_path and total_pages > pages_per_day:
            num_parts = (total_pages + pages_per_day - 1) // pages_per_day
            for part_idx in range(1, num_parts + 1):
                seq_day += 1
                start_page = (part_idx - 1) * pages_per_day + 1
                end_page = min(part_idx * pages_per_day, total_pages)
                if part_idx == 1:
                    prompt_override = (
                        f"[Nguồn cục bộ: dùng trang {start_page}-{end_page} / {total_pages} "
                        f"của '{pdf_name}'. Chỉ dùng phần này, không tóm tắt toàn bộ tài liệu.]"
                    )
                else:
                    prompt_override = (
                        f"[Tiếp nối Day trước — dùng trang {start_page}-{end_page} / {total_pages} "
                        f"của '{pdf_name}'. TUYỆT ĐỐI không lặp lại nội dung các trang trước.]"
                    )
                block = _restructure(
                    seq_day, orig_day_id, clean_title, day_content,
                    start_page, end_page, pdf_name, prompt_override, part_idx, num_parts,
                )
                output_blocks.append(block)
            split_count += 1
            log(f"✂️  Day {orig_day_id} '{clean_title[:40]}...': {total_pages} trang → {num_parts} sub-Day (mỗi {pages_per_day} trang).")
            continue

        if pdf_name and total_pages > 0:
            seq_day += 1
            block = _restructure(
                seq_day, orig_day_id, clean_title, day_content,
                1, total_pages, pdf_name, None, 1, 1,
            )
            output_blocks.append(block)
            pdf_meta_added += 1
            continue

        prompt_m = _PROMPT_SPLIT.search(day_content)
        prompt_len = len(prompt_m.group(1).split()) if prompt_m else 0
        if prompt_len > words_per_day:
            chunks = _split_prompt(prompt_m.group(1).strip(), words_per_day)
            num_parts = len(chunks)
            if num_parts > 1:
                for part_idx, chunk in enumerate(chunks, start=1):
                    seq_day += 1
                    if part_idx == 1:
                        intro = (
                            f"[Nội dung được chia thành {num_parts} phần. Đây là PHẦN {part_idx}: "
                            f"hãy dạy đúng trọng tâm của đoạn này, không dạy lan sang phần sau.]\n\n"
                        )
                    else:
                        intro = (
                            f"[PHẦN {part_idx}/{num_parts} — TIẾP NỐI: chỉ dạy nội dung đoạn này, "
                            f"KHÔNG lặp lại phần đã dạy trước đó.]\n\n"
                        )
                    block = _restructure_text(
                        seq_day, orig_day_id, clean_title, day_content,
                        prompt_m.start(), prompt_m.end(), chunk, intro, part_idx, num_parts,
                    )
                    output_blocks.append(block)
                split_count += 1
                log(f"✂️  Day {orig_day_id} '{clean_title[:40]}...': prompt {prompt_len} từ → {num_parts} sub-Day (mỗi {words_per_day} từ).")
                continue

        seq_day += 1
        meta_orig = f"<!-- orig_day: {orig_day_id} -->\n" if str(seq_day) != orig_day_id else ""
        output_blocks.append(f"## Day {seq_day} — {clean_title}\n{meta_orig}{day_content.lstrip(chr(10)).rstrip()}\n")

    if split_count == 0 and pdf_meta_added == 0:
        # Không có Day nào cần chia hay gắn trang PDF -> giữ nguyên byte-identical!
        final_content = raw_content
    else:
        final_content = header_prefix + "\n".join(output_blocks)

    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(final_content)

    log(f"\n✅ Đã tạo roadmap mở rộng: {os.path.basename(output_path)}")
    log(f"   Roadmap gốc: {len(matches)} Days")
    log(f"   Roadmap mới: {seq_day} Days tuần tự 1..{seq_day} (chia nhỏ {split_count} Day)")
    return True


def find_file(root_dir, filename):
    if not root_dir or not os.path.isdir(root_dir):
        return None
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            if f.lower() == filename.lower():
                return os.path.join(dirpath, f)
    return None
