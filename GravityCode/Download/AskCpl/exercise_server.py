import html as _html
import json
import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
import re
import secrets
import socket
import tempfile
import threading
import time

from flask import Flask, jsonify, render_template, request, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename

from exercise_builder import save_exercise_to_html
from settings import load_settings

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_PATH = Path(BASE_DIR).resolve()

app = Flask(__name__)

# Strict loopback + extension CORS allowlist (never wildcard '*')
_ALLOWED_CORS_ORIGINS = [
    re.compile(r"^https?://(127\.0\.0\.1|localhost)(:\d+)?$"),
    re.compile(r"^chrome-extension://[a-z]{32}$"),
    re.compile(r"^moz-extension://[a-f0-9-]+$"),
]
CORS(app, resources={r"/*": {"origins": _ALLOWED_CORS_ORIGINS}})

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # Max 50MB

# Dedicated UTF-8 rotating logger (never call logging.basicConfig per request)
_logger = logging.getLogger("askcpl.exercise_server")
_logger.setLevel(logging.INFO)
if not _logger.handlers:
    _log_path = os.path.join(BASE_DIR, "exercise_server.log")
    _handler = RotatingFileHandler(
        _log_path, maxBytes=2 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    _handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
    _logger.addHandler(_handler)
    _logger.propagate = False

_FILE_LOCK = threading.RLock()
_STATE_LOCK = threading.RLock()
_STUDIO_ROOT: str | None = None
_ALLOWED_DIRS: set[Path] = set()
_SERVER_TOKEN: str | None = None

_FORBIDDEN_FILENAMES = {
    "settings.json",
    "gemini_keys.json",
    "config.json",
    ".env",
    ".git",
}


def get_server_token() -> str:
    global _SERVER_TOKEN
    with _STATE_LOCK:
        if not _SERVER_TOKEN:
            try:
                tok = str(load_settings().get("gemini", {}).get("bridge_token") or "").strip()
            except Exception:
                tok = ""
            _SERVER_TOKEN = tok or secrets.token_hex(16)
        return _SERVER_TOKEN


def set_server_token(token: str | None) -> None:
    global _SERVER_TOKEN
    with _STATE_LOCK:
        _SERVER_TOKEN = str(token).strip() if token else secrets.token_hex(16)


def register_allowed_dir(path: str | None) -> None:
    if not path:
        return
    try:
        resolved = Path(path).resolve()
        if resolved == BASE_PATH or BASE_PATH in resolved.parents:
            # Never allow registering the AskCpl root itself or its parent directory
            if resolved == BASE_PATH or resolved in BASE_PATH.parents:
                return
        with _STATE_LOCK:
            _ALLOWED_DIRS.add(resolved)
    except Exception:
        pass


def clear_allowed_dirs() -> None:
    with _STATE_LOCK:
        _ALLOWED_DIRS.clear()


def _get_allowed_roots() -> list[Path]:
    roots: list[Path] = []
    with _STATE_LOCK:
        roots.extend(_ALLOWED_DIRS)
        if _STUDIO_ROOT:
            try:
                roots.append(Path(_STUDIO_ROOT).resolve())
            except Exception:
                pass
    for default_sub in ("downloaded_lessons", "Note"):
        p = (BASE_PATH / default_sub).resolve()
        if p.exists():
            roots.append(p)
    try:
        ed = load_settings().get("editor", {}) or {}
        for k in ("ex_dir", "note_dir"):
            v = str(ed.get(k) or "").strip()
            if v and os.path.isdir(v):
                rp = Path(v).resolve()
                if rp != BASE_PATH and rp not in BASE_PATH.parents:
                    roots.append(rp)
    except Exception:
        pass
    return roots


def _is_authenticated() -> bool:
    expected = get_server_token()
    provided = (
        request.headers.get("X-AskCpl-Token")
        or request.headers.get("X-AskCpl-Bridge")
        or request.args.get("token")
        or request.form.get("token")
    )
    if not provided and request.is_json:
        body = request.get_json(silent=True)
        if isinstance(body, dict):
            provided = body.get("token")
    if not provided or not isinstance(provided, str):
        return False
    return secrets.compare_digest(provided.strip(), expected)


def _is_forbidden_path(resolved: Path) -> bool:
    name_low = resolved.name.lower()
    if name_low in _FORBIDDEN_FILENAMES:
        return True
    if resolved == (BASE_PATH / "settings.json").resolve():
        return True
    if any(part.lower() == ".git" for part in resolved.parts):
        return True
    return False


def _validate_target_dir(target_dir: str) -> Path | None:
    if not target_dir or not isinstance(target_dir, str):
        return None
    try:
        resolved = Path(target_dir).resolve()
    except Exception:
        return None
    if resolved == BASE_PATH or resolved in BASE_PATH.parents:
        return None
    if _is_forbidden_path(resolved):
        return None
    allowed_roots = _get_allowed_roots()
    if not allowed_roots:
        return None
    for root in allowed_roots:
        try:
            if resolved == root or resolved.is_relative_to(root):
                return resolved
        except ValueError:
            continue
    return None


def _resolve_safe_child(root_dir: Path, rel_name: str, *, allow_subdirs: bool = False) -> Path | None:
    if not rel_name or not isinstance(rel_name, str):
        return None
    if "\x00" in rel_name:
        return None
    norm = rel_name.replace("\\", "/").strip()
    if norm.startswith("/") or re.match(r"^[a-zA-Z]:", norm):
        return None
    parts = [p for p in norm.split("/") if p]
    if not parts or any(p in (".", "..") for p in parts):
        return None
    if not allow_subdirs and len(parts) > 1:
        return None
    try:
        candidate = (root_dir / Path(*parts)).resolve()
        if not candidate.is_relative_to(root_dir):
            return None
        if _is_forbidden_path(candidate):
            return None
        return candidate
    except Exception:
        return None


def _atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".exsrv_", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, str(path))
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def extract_inner_html(content):
    start_marker = "<!-- EXERCISE START -->"
    end_marker = "<!-- EXERCISE END -->"
    if start_marker not in content or end_marker not in content:
        return ""

    start_idx = content.find(start_marker) + len(start_marker)
    end_idx = content.find(end_marker)
    ex_html = content[start_idx:end_idx].strip()

    if '<div class="exercise-body ql-editor"' in ex_html:
        body_start = ex_html.find('<div class="exercise-body ql-editor"')
        body_start = ex_html.find(">", body_start) + 1
        body_end = ex_html.rfind("</div>")
        body_end = ex_html.rfind("</div>", 0, body_end)
        return ex_html[body_start:body_end].strip()

    if '<div class="ql-editor">' in ex_html:
        marker = '<div class="ql-editor">'
        body_start = ex_html.find(marker) + len(marker)
        depth = 1
        pos = body_start
        body_end = len(ex_html)
        while pos < len(ex_html):
            next_open = ex_html.find("<div", pos)
            next_close = ex_html.find("</div>", pos)
            if next_close == -1:
                break
            if next_open != -1 and next_open < next_close:
                depth += 1
                pos = next_open + 4
            else:
                depth -= 1
                if depth == 0:
                    body_end = next_close
                    break
                pos = next_close + 6
        return ex_html[body_start:body_end].strip()

    core = re.sub(r'<div class="exercise-container"[^>]*>', "", ex_html, count=1)
    core = re.sub(r"<h2[^>]*>.*?</h2>", "", core, count=1, flags=re.DOTALL)
    core = core.rstrip()
    if core.endswith("</div>"):
        core = core[:-6]
    return core.strip()


def update_index_links(index_content, day, status_html, archival_link_html, mode):
    search_str = f'href="{day}"'
    idx = index_content.find(search_str)
    if idx == -1:
        return index_content

    a_end_idx = index_content.find("</a>", idx)
    if a_end_idx == -1:
        return index_content
    a_end_idx += 4

    chunk = index_content[a_end_idx : a_end_idx + 500]
    escaped_day = re.escape(day)
    pattern = (
        r'^(?:\s*<span class="ex-status" data-day="'
        + escaped_day
        + r'".*?</span>)?(?:\s*<a href="exercise/[^"]+" class="ex-archival-link" data-day="'
        + escaped_day
        + r'".*?</a>)?'
    )

    match = re.match(pattern, chunk, flags=re.DOTALL)
    if match:
        replace_len = len(match.group(0))
        new_chunk = status_html if mode == "direct" else status_html + archival_link_html
        return index_content[:a_end_idx] + new_chunk + index_content[a_end_idx + replace_len :]
    return index_content


@app.route("/editor")
def editor():
    if not _is_authenticated():
        return jsonify({"error": "Unauthorized: missing or invalid X-AskCpl-Token"}), 401

    day = request.args.get("day", "")
    target_dir_raw = request.args.get("target_dir", "")
    mode = request.args.get("mode", "direct")
    if mode not in ("direct", "archival", "standalone"):
        mode = "direct"

    html_content = ""
    safe_dir = _validate_target_dir(target_dir_raw) if target_dir_raw else None
    if target_dir_raw and safe_dir is None:
        return jsonify({"error": "Forbidden target_dir"}), 403

    if day and safe_dir is not None:
        html_path = _resolve_safe_child(safe_dir, day)
        if html_path is None:
            return jsonify({"error": "Invalid day filename"}), 403
        day_file_base = os.path.splitext(html_path.name)[0]
        archival_file_name = f"{day_file_base} exercise.html"
        archival_path = _resolve_safe_child(safe_dir, f"exercise/{archival_file_name}", allow_subdirs=True)

        content_to_extract = ""
        EXERCISE_MARKER = "<!-- EXERCISE START -->"

        if mode == "standalone":
            if html_path.is_file():
                tmp = html_path.read_text(encoding="utf-8", errors="replace")
                if EXERCISE_MARKER in tmp:
                    content_to_extract = tmp
        elif mode == "archival" and archival_path and archival_path.is_file():
            content_to_extract = archival_path.read_text(encoding="utf-8", errors="replace")
        elif mode == "direct" and html_path.is_file():
            tmp = html_path.read_text(encoding="utf-8", errors="replace")
            if EXERCISE_MARKER in tmp:
                content_to_extract = tmp

        if not content_to_extract:
            if archival_path and archival_path.is_file():
                content_to_extract = archival_path.read_text(encoding="utf-8", errors="replace")
            elif html_path.is_file():
                tmp = html_path.read_text(encoding="utf-8", errors="replace")
                if EXERCISE_MARKER in tmp:
                    content_to_extract = tmp

        if content_to_extract:
            extracted = extract_inner_html(content_to_extract)
            if extracted:
                html_content = extracted

    return render_template(
        "editor.html",
        day=day,
        target_dir=str(safe_dir) if safe_dir else "",
        mode=mode,
        existing_content=html_content,
        server_token=get_server_token(),
    )


@app.route("/upload", methods=["POST"])
def upload_file():
    if not _is_authenticated():
        return jsonify({"error": "Unauthorized"}), 401
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    target_dir_raw = request.form.get("target_dir", "")

    if not file or not file.filename:
        return jsonify({"error": "No selected file"}), 400

    safe_dir = _validate_target_dir(target_dir_raw)
    if safe_dir is None:
        return jsonify({"error": "Forbidden or missing target_dir"}), 403

    orig_ext = Path(file.filename).suffix.lower()
    if orig_ext and not re.match(r"^\.[a-z0-9]{1,8}$", orig_ext):
        orig_ext = ""
    filename = secure_filename(file.filename)
    if not filename or filename in (".", ".."):
        filename = f"attachment_{int(time.time() * 1000)}{orig_ext}"

    attachments_dir = (safe_dir / "attachments").resolve()
    if not attachments_dir.is_relative_to(safe_dir):
        return jsonify({"error": "Invalid attachments path"}), 403
    attachments_dir.mkdir(parents=True, exist_ok=True)

    file_path = _resolve_safe_child(attachments_dir, filename)
    if file_path is None:
        return jsonify({"error": "Invalid attachment filename"}), 403
    file.save(str(file_path))

    file_url = f"attachments/{filename}"
    file_ext = filename.rsplit(".", 1)[1].lower() if "." in filename else ""
    file_type = "file"
    if file_ext in ("jpg", "jpeg", "png", "gif", "webp", "svg"):
        file_type = "image"
    elif file_ext in ("mp3", "wav", "ogg"):
        file_type = "audio"
    elif file_ext in ("mp4", "webm"):
        file_type = "video"

    return jsonify({"url": file_url, "filename": filename, "type": file_type})


@app.route("/save", methods=["POST"])
def save_content():
    if not _is_authenticated():
        return jsonify({"error": "Unauthorized"}), 401
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "No data provided"}), 400

    day = data.get("day")
    target_dir_raw = data.get("target_dir")
    html_content = data.get("html_content")
    is_completed = bool(data.get("is_completed", False))
    mode = data.get("mode", "direct")
    if mode not in ("direct", "archival", "standalone"):
        mode = "direct"

    if not day or not target_dir_raw or html_content is None:
        return jsonify({"error": "Missing parameters"}), 400

    safe_dir = _validate_target_dir(target_dir_raw)
    if safe_dir is None:
        return jsonify({"error": "Forbidden target_dir"}), 403

    html_path = _resolve_safe_child(safe_dir, str(day))
    if html_path is None:
        return jsonify({"error": "Invalid day filename"}), 403

    safe_day = html_path.name
    day_file_base = os.path.splitext(safe_day)[0]
    safe_title = _html.escape(day_file_base)
    archival_file_name = f"{day_file_base} exercise.html"

    html_snippets = ["<!-- EXERCISE START -->"]
    if mode == "standalone":
        html_snippets.extend([
            "<!DOCTYPE html>",
            '<html lang="vi">',
            "<head>",
            '  <meta charset="UTF-8">',
            '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
            f"  <title>{safe_title}</title>",
            "  <style>body { font-family: sans-serif; background-color: #f0f2f5; margin: 0; padding: 20px; }</style>",
            "</head>",
            "<body>",
        ])
    elif mode == "archival":
        html_snippets.extend([
            "<!DOCTYPE html>",
            '<html lang="vi">',
            "<head>",
            '  <meta charset="UTF-8">',
            '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
            f"  <title>Bài tập - {safe_title}</title>",
            "  <style>body { font-family: sans-serif; background-color: #f0f2f5; margin: 0; padding: 20px; }</style>",
            "</head>",
            "<body>",
            '  <a href="../index.html" style="display: inline-block; margin-bottom: 20px; padding: 10px 15px; background: #0078d4; color: white; text-decoration: none; border-radius: 5px; font-weight: bold;">⬅ Quay lại Index</a>',
        ])

    if mode == "standalone":
        html_snippets.append('<div class="note-container" style="margin: 0 auto; max-width: 900px; padding: 20px; background-color: #fff; font-family: sans-serif; box-shadow: 0 4px 12px rgba(0,0,0,0.1); border-radius: 8px;">')
        html_snippets.append(f'  <h1 style="color: #333; border-bottom: 2px solid #0078d4; padding-bottom: 10px; margin-top: 0;">{safe_title}</h1>')
        html_snippets.append(f'  <div class="ql-editor">{html_content}</div>')
        html_snippets.append("</div>")
    else:
        html_snippets.append('<div class="exercise-container" style="margin-top: 20px; padding: 20px; border-top: 2px dashed #0078d4; background-color: #f9f9f9; font-family: sans-serif; box-shadow: 0 4px 8px rgba(0,0,0,0.1); border-radius: 8px;">')
        html_snippets.append('  <h2 style="color: #0078d4;">Bài Tập & Lời Giải</h2>')
        html_snippets.append(f'  <div class="ql-editor">{html_content}</div>')
        html_snippets.append("</div>")

    has_code = 'class="language-' in html_content or '<pre class="ql-syntax' in html_content or "<pre" in html_content
    if has_code:
        html_snippets.insert(
            1 if mode == "direct" else 10,
            "<style>.ql-syntax, pre code, pre { background:#0f172a; color:#e2e8f0; padding:12px; border-radius:6px; display:block; overflow-x:auto; font-family:Consolas,monospace; }</style>",
        )

    if mode in ("archival", "standalone"):
        html_snippets.append("</body>")
        html_snippets.append("</html>")

    html_snippets.append("<!-- EXERCISE END -->")
    new_ex_content = "\n".join(html_snippets)

    try:
        with _FILE_LOCK:
            _logger.info("Saving day %s with mode %s", safe_day, mode)
            if mode == "direct":
                content = html_path.read_text(encoding="utf-8", errors="replace") if html_path.is_file() else ""
                start_marker = "<!-- EXERCISE START -->"
                end_marker = "<!-- EXERCISE END -->"
                if start_marker in content and end_marker in content:
                    start_idx = content.find(start_marker)
                    end_idx = content.find(end_marker) + len(end_marker)
                    content = content[:start_idx] + content[end_idx:]

                if "</body>" in content:
                    content = content.replace("</body>", new_ex_content + "\n</body>")
                else:
                    content += "\n" + new_ex_content
                _atomic_write_text(html_path, content)

            elif mode == "archival":
                exercise_dir = (safe_dir / "exercise").resolve()
                exercise_dir.mkdir(parents=True, exist_ok=True)
                archival_path = _resolve_safe_child(exercise_dir, archival_file_name)
                if archival_path is None:
                    return jsonify({"error": "Invalid archival filename"}), 403
                _atomic_write_text(archival_path, new_ex_content)

            elif mode == "standalone":
                _atomic_write_text(html_path, new_ex_content)
                return jsonify({"status": "success"})

            index_path = safe_dir / "index.html"
            if index_path.is_file():
                index_content = index_path.read_text(encoding="utf-8", errors="replace")
                esc_day = _html.escape(safe_day, quote=True)
                if is_completed:
                    status_html = f' <span class="ex-status" data-day="{esc_day}" style="color: white; background-color: #2ea043; padding: 2px 6px; border-radius: 4px; font-size: 0.8em; font-weight: bold; margin-left: 10px;">Đã hoàn thành</span>'
                else:
                    status_html = f' <span class="ex-status" data-day="{esc_day}" style="color: white; background-color: #d97706; padding: 2px 6px; border-radius: 4px; font-size: 0.8em; font-weight: bold; margin-left: 10px;">Đang thực hiện</span>'
                archival_link_html = f' <a href="exercise/{_html.escape(archival_file_name, quote=True)}" class="ex-archival-link" data-day="{esc_day}" style="margin-left: 5px; color: #0078d4; text-decoration: none; font-weight: bold;">[Mở Bài Tập]</a>'
                new_index_content = update_index_links(index_content, safe_day, status_html, archival_link_html, mode)
                _atomic_write_text(index_path, new_index_content)

            json_path = safe_dir / "exercises_data.json"
            try:
                if json_path.is_file():
                    ex_data = json.loads(json_path.read_text(encoding="utf-8"))
                    if not isinstance(ex_data, dict):
                        ex_data = {}
                else:
                    ex_data = {}
                ex_data[safe_day] = [{"type": "wysiwyg", "html": html_content}]
                _atomic_write_text(json_path, json.dumps(ex_data, ensure_ascii=False, indent=2))
            except Exception as sync_err:
                _logger.warning("Could not sync exercises_data.json: %s", sync_err)

        return jsonify({"status": "success"})
    except Exception as e:
        _logger.exception("Failed saving day %s", safe_day)
        return jsonify({"error": str(e)}), 500


def _build_day_file_stem(day_raw) -> tuple[int, str]:
    """Preserve sub-day labels (e.g. 'Day 1b', 'Day 1 (Phần 2/5)') so parts never collide."""
    text = str(day_raw or "1").strip()
    m_num = re.search(r"(\d+)([a-zA-Z])?", text)
    day_num = int(m_num.group(1)) if m_num else 1
    letter = (m_num.group(2) or "").lower() if m_num else ""
    m_part = re.search(r"phần\s*(\d+)\s*/\s*(\d+)", text, re.IGNORECASE)
    stem = f"day_{day_num:03d}"
    if letter:
        stem += letter
    if m_part:
        stem += f"_p{int(m_part.group(1))}"
    return day_num, stem


@app.route("/api/save_day_content", methods=["POST"])
def save_day_content():
    """Nhận nội dung trích xuất từng Day từ Chrome Addon và lưu trực tiếp vào đĩa."""
    if not _is_authenticated():
        return jsonify({"error": "Unauthorized"}), 401
    try:
        data = request.get_json(force=True, silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "Dữ liệu JSON rỗng"}), 400

        roadmap_name = secure_filename(str(data.get("roadmap_name") or "default_roadmap")) or "default_roadmap"
        day_raw = data.get("day", 1)
        day_num, day_stem = _build_day_file_stem(day_raw)

        html_content = data.get("html", "")
        md_content = data.get("markdown", "")

        lesson_dir = (BASE_PATH / "downloaded_lessons" / roadmap_name).resolve()
        if not lesson_dir.is_relative_to((BASE_PATH / "downloaded_lessons").resolve()):
            return jsonify({"error": "Invalid roadmap_name"}), 403
        code_dir = lesson_dir / "code"
        code_dir.mkdir(parents=True, exist_ok=True)

        saved_files: list[str] = []
        with _FILE_LOCK:
            if html_content:
                html_file = lesson_dir / f"{day_stem}.html"
                _atomic_write_text(html_file, str(html_content))
                saved_files.append(str(html_file))

            if md_content:
                md_file = lesson_dir / f"{day_stem}.md"
                _atomic_write_text(md_file, str(md_content))
                saved_files.append(str(md_file))

            code_blocks = data.get("code_blocks", [])
            if not code_blocks and md_content:
                found = re.findall(r"```([a-zA-Z0-9_-]*)\n(.*?)```", str(md_content), re.DOTALL)
                for lang, code_str in found:
                    code_blocks.append({"lang": lang.strip().lower() or "txt", "code": code_str.strip()})

            ext_map = {
                "python": "py", "py": "py", "javascript": "js", "js": "js",
                "typescript": "ts", "ts": "ts", "html": "html", "css": "css",
                "cpp": "cpp", "c": "c", "csharp": "cs", "cs": "cs",
                "java": "java", "sql": "sql", "json": "json", "sh": "sh",
                "bash": "sh", "rust": "rs", "go": "go",
            }
            for idx, cb in enumerate(code_blocks or [], start=1):
                if not isinstance(cb, dict):
                    continue
                clang = str(cb.get("lang", "txt")).lower()
                code_body = str(cb.get("code", "")).strip()
                if not code_body:
                    continue
                ext = ext_map.get(clang, "txt")
                code_filepath = code_dir / f"{day_stem}_snippet_{idx}.{ext}"
                _atomic_write_text(code_filepath, code_body)
                saved_files.append(str(code_filepath))

        return jsonify({
            "status": "success",
            "roadmap": roadmap_name,
            "day": day_num,
            "day_stem": day_stem,
            "saved_files_count": len(saved_files),
            "files": [os.path.basename(p) for p in saved_files],
        })
    except Exception as e:
        _logger.exception("Failed in /api/save_day_content")
        return jsonify({"error": str(e)}), 500


def set_studio_root(path):
    global _STUDIO_ROOT
    with _STATE_LOCK:
        _STUDIO_ROOT = os.path.abspath(path) if path else None
    if path:
        register_allowed_dir(path)


@app.route("/studio/")
@app.route("/studio/<path:subpath>")
def serve_offline_studio(subpath="index.html"):
    # Security: NEVER accept ?dir= override from query string; only serve explicitly configured _STUDIO_ROOT
    with _STATE_LOCK:
        root_raw = _STUDIO_ROOT
    if not root_raw or not os.path.isdir(root_raw):
        return jsonify({"error": "Chưa cấu hình thư mục khóa học Offline Studio"}), 404
    root_path = Path(root_raw).resolve()
    if root_path == BASE_PATH or root_path in BASE_PATH.parents:
        return jsonify({"error": "Thư mục Studio không hợp lệ"}), 403
    safe_file = _resolve_safe_child(root_path, subpath, allow_subdirs=True)
    if safe_file is None or not safe_file.is_file():
        return jsonify({"error": "Không tìm thấy tệp hoặc đường dẫn bị từ chối"}), 404
    rel_posix = safe_file.relative_to(root_path).as_posix()
    return send_from_directory(str(root_path), rel_posix)


def run_server(port=None):
    logging.getLogger("werkzeug").setLevel(logging.ERROR)

    config = load_settings().get("server", {})
    allow_lan = os.environ.get("ASKCPL_ALLOW_LAN", "").strip() == "1"
    host = str(config.get("host", "127.0.0.1")).strip() if allow_lan else "127.0.0.1"
    if port is None:
        port = int(config.get("port", 5678))

    if host not in ("127.0.0.1", "localhost", "0.0.0.0"):
        try:
            probe = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            try:
                probe.bind((host, 0))
            finally:
                probe.close()
        except OSError:
            host = "127.0.0.1"

    _logger.info("Starting Exercise Server on http://%s:%s", host, port)
    print(f"[*] Starting Exercise Server on http://{host}:{port}")
    try:
        app.run(host=host, port=port, debug=False, use_reloader=False)
    except OSError as exc:
        _logger.error("Exercise Server failed to bind %s:%s: %s", host, port, exc)
        print(f"[!] Exercise Server không thể mở cổng {host}:{port}: {exc}")
        if host != "127.0.0.1":
            try:
                app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False)
            except OSError as exc2:
                _logger.error("Exercise Server loopback fallback failed on 127.0.0.1:%s: %s", port, exc2)
                print(f"[!] Exercise Server fallback 127.0.0.1:{port} thất bại: {exc2}")


if __name__ == "__main__":
    run_server()
