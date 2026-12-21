"""
PDFPasswordTool.py
==================
Ứng dụng Desktop hợp nhất xử lý mật khẩu PDF (Protect & Unprotect):
- Kế thừa & mở rộng các công cụ trước đó trong Project 1:
  * PDF encrypt (Version1.py, Version2.py): hỗ trợ định dạng .pdf, .ktb, .bkt
  * CreatePassPdf (CreatePassPdf.py, CreatePassPdfver2.py): khóa & mở khóa file đơn hoặc đệ quy toàn bộ thư mục con
  * uncopypdf.py: gỡ hạn chế copy/in khi file chỉ khóa quyền (không có mật khẩu mở)
- Dùng PyMuPDF (pymupdf) hỗ trợ RC4, AES-128, AES-256 và giữ nguyên bookmarks/links/metadata.
- Hỗ trợ chế độ Ghi đè trực tiếp an toàn (In-place) hoặc Xuất sang thư mục mới.
"""

import os
import sys
import site
import json
import queue
import shutil
import threading
import importlib
import importlib.metadata
import subprocess
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime

# Cấu hình UTF-8 an toàn trên Windows console (bỏ qua nếu chạy bằng pythonw)
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
if hasattr(sys.stderr, "reconfigure"):
    try:
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# ─── Auto-Install Dependencies (Skill: python_auto_install) ───────────────────
REQUIRED_PACKAGES = {
    "pymupdf": "pymupdf>=1.24.0",
    "customtkinter": "customtkinter>=5.2.0",
}

PACKAGE_CONFLICTS = {}
FALLBACK_PACKAGES = {}
EXIT_MISSING_LIB_DIALOG = 2


def _pip_base_name(pip_spec):
    for sep in ("==", ">=", "<=", "~=", "!=", ">", "<", "["):
        if sep in pip_spec:
            pip_spec = pip_spec.split(sep, 1)[0]
    return pip_spec.strip()


def _quote_pip_spec(spec):
    """Bọc ngoặc kép để tránh lỗi CMD/PowerShell hiểu nhầm '>' thành chuyển hướng file."""
    if any(ch in spec for ch in '<>=!~ []"'):
        return f'"{spec}"'
    return spec


def _can_import_requirement(module_name):
    try:
        importlib.import_module(module_name)
        return True
    except ImportError:
        fallback = FALLBACK_PACKAGES.get(module_name)
        if fallback:
            try:
                importlib.import_module(fallback[0])
                return True
            except ImportError:
                return False
        return False


def _refresh_import_paths(in_venv):
    if not in_venv:
        try:
            user_site = site.getusersitepackages()
            if user_site and os.path.isdir(user_site) and user_site not in sys.path:
                sys.path.append(user_site)
        except Exception:
            pass
    importlib.invalidate_caches()


def _show_manual_install_dialog(missing_packages, error_detail=""):
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    user_flag = "" if in_venv else "--user "
    quoted_pkgs = " ".join(_quote_pip_spec(p) for p in missing_packages)
    cmd = f"python -m pip install {user_flag}{quoted_pkgs}"
    try:
        root = tk.Tk()
        root.withdraw()
        err_win = tk.Toplevel(root)
        err_win.title("Thiếu thư viện cần thiết")
        err_win.geometry("640x360")

        def close_dialog():
            try:
                root.quit()
            except Exception:
                pass
            try:
                root.destroy()
            except Exception:
                pass

        err_win.protocol("WM_DELETE_WINDOW", close_dialog)

        tk.Label(
            err_win,
            text="Ứng dụng thiếu thư viện cần thiết và không thể tự cài đặt.",
            fg="red",
            font=("Segoe UI", 11, "bold"),
        ).pack(pady=(12, 4))

        if error_detail:
            tk.Label(
                err_win,
                text=f"Chi tiết: {str(error_detail)[:220]}",
                fg="#555555",
                font=("Segoe UI", 9),
                wraplength=600,
                justify="left",
            ).pack(pady=(0, 6))

        tk.Label(
            err_win,
            text="Vui lòng sao chép lệnh dưới đây và chạy trong Terminal/CMD:",
            font=("Segoe UI", 10),
        ).pack(pady=4)

        txt = tk.Text(err_win, height=4, width=72, font=("Consolas", 10))
        txt.pack(pady=8, padx=12)
        txt.insert(tk.END, cmd)
        txt.config(state="disabled")

        btn_frame = tk.Frame(err_win)
        btn_frame.pack(pady=10)
        copy_status = tk.Label(err_win, text="", fg="green", font=("Segoe UI", 9))
        copy_status.pack()

        def copy_cmd():
            err_win.clipboard_clear()
            err_win.clipboard_append(cmd)
            err_win.update()
            copy_status.config(text="Đã sao chép lệnh vào clipboard!")

        tk.Button(btn_frame, text="Sao chép lệnh", command=copy_cmd, width=15).pack(side=tk.LEFT, padx=8)
        tk.Button(btn_frame, text="Thoát", command=close_dialog, width=15).pack(side=tk.LEFT, padx=8)
        root.mainloop()
    except tk.TclError:
        print(f"[!] Thiếu thư viện ({error_detail}). Chạy thủ công: {cmd}", file=sys.stderr)


def check_and_install_packages():
    missing_items = [
        (mod, pip_spec)
        for mod, pip_spec in REQUIRED_PACKAGES.items()
        if not _can_import_requirement(mod)
    ]
    if not missing_items:
        return

    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    pip_base_cmd = [sys.executable, "-m", "pip", "install"]
    if not in_venv:
        pip_base_cmd.append("--user")

    missing_specs = [pip_spec for _, pip_spec in missing_items]
    print(f"[*] Đang tự động cài đặt thư viện còn thiếu: {', '.join(missing_specs)}")
    try:
        subprocess.check_call(pip_base_cmd + missing_specs)
        _refresh_import_paths(in_venv)
        still_missing = [spec for mod, spec in missing_items if not _can_import_requirement(mod)]
        if still_missing:
            raise ImportError(f"Đã chạy pip nhưng chưa import được: {', '.join(still_missing)}")
    except Exception as exc:
        _show_manual_install_dialog(missing_specs, exc)
        sys.exit(EXIT_MISSING_LIB_DIALOG)


check_and_install_packages()

import pymupdf
import customtkinter as ctk

# ─── Hằng số & Bảng màu Catppuccin Mocha ──────────────────────────────────────
APP_DIR = os.path.dirname(os.path.abspath(__file__))
SETTINGS_FILE = os.path.join(APP_DIR, "settings.json")
SUPPORTED_INPUT_EXTS = (".pdf", ".ktb", ".bkt")
PROTECT_OUTPUT_EXTS = (".pdf", ".ktb", ".bkt")

ENCRYPTION_METHODS = {
    "AES-256 (Khuyên dùng)": pymupdf.PDF_ENCRYPT_AES_256,
    "AES-128": pymupdf.PDF_ENCRYPT_AES_128,
}

COLORS = {
    "bg": "#1e1e2e",
    "surface": "#181825",
    "card": "#252538",
    "border": "#383854",
    "text": "#cdd6f4",
    "muted": "#a6adc8",
    "accent": "#89b4fa",
    "green": "#a6e3a1",
    "yellow": "#f9e2af",
    "red": "#f38ba8",
    "peach": "#fab387",
}


# ─── PDF Engine Thuần (Dễ kiểm thử độc lập & Tái sử dụng) ──────────────────────
def is_supported_pdf_file(filename, include_legacy_exts=True):
    """Kiểm tra đuôi file có thuộc danh sách PDF/bkt/ktb được hỗ trợ không."""
    ext = os.path.splitext(filename)[1].lower()
    if include_legacy_exts:
        return ext in SUPPORTED_INPUT_EXTS
    return ext == ".pdf"


def _has_pdf_encryption(doc):
    """Kiểm tra PDF có đang bật mã hóa (kể cả chỉ khóa quyền owner không cần pass mở)."""
    if doc.is_encrypted or doc.needs_pass:
        return True
    try:
        enc_type, _ = doc.xref_get_key(-1, "Encrypt")
        return enc_type != "null"
    except Exception:
        return False


def inspect_pdf_status(file_path):
    """
    Đọc trạng thái khóa của 1 file PDF/.ktb/.bkt mà không chỉnh sửa file.
    Trả về dict: {ok, pages, is_encrypted, needs_pass, status_label, size_kb, error}.
    """
    doc = None
    try:
        size_kb = os.path.getsize(file_path) / 1024.0
        doc = pymupdf.open(file_path, filetype="pdf")
        pages = doc.page_count
        is_enc = _has_pdf_encryption(doc)
        needs_pw = bool(doc.needs_pass)
        if needs_pw:
            label = "Đã khóa (Cần mật khẩu)"
        elif is_enc:
            label = "Khóa quyền Copy/In"
        else:
            label = "Không khóa"
        return {
            "ok": True,
            "pages": pages,
            "is_encrypted": is_enc,
            "needs_pass": needs_pw,
            "status_label": label,
            "size_kb": size_kb,
            "error": "",
        }
    except Exception as exc:
        return {
            "ok": False,
            "pages": 0,
            "is_encrypted": False,
            "needs_pass": False,
            "status_label": "Lỗi đọc file",
            "size_kb": 0.0,
            "error": str(exc),
        }
    finally:
        if doc is not None:
            doc.close()


def _build_temp_path(target_path):
    directory = os.path.dirname(os.path.abspath(target_path))
    base = os.path.basename(target_path)
    return os.path.join(directory, f".{base}.{os.getpid()}.{threading.get_ident()}.tmp")


def _cleanup_file_silent(path):
    try:
        if path and os.path.exists(path):
            os.remove(path)
    except OSError:
        pass


def _write_verified_pdf(doc, output_path, expect_needs_pass, **save_kwargs):
    """
    Lưu PDF ra file tạm cùng thư mục, đóng nguồn trước khi kiểm chứng & thay thế atomic.
    Đảm bảo không làm hỏng file gốc nếu ghi hoặc kiểm tra thất bại.
    """
    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    tmp_path = _build_temp_path(output_path)
    expected_pages = doc.page_count
    try:
        doc.save(tmp_path, **save_kwargs)
        doc.close()
        doc = None

        verify_doc = pymupdf.open(tmp_path, filetype="pdf")
        try:
            if expect_needs_pass and not verify_doc.needs_pass:
                raise RuntimeError("File sau mã hóa không kích hoạt mật khẩu như mong đợi.")
            if not expect_needs_pass:
                if verify_doc.needs_pass:
                    raise RuntimeError("File sau giải mã vẫn yêu cầu mật khẩu.")
                if verify_doc.page_count != expected_pages:
                    raise RuntimeError("Số trang sau giải mã không khớp file gốc.")
        finally:
            verify_doc.close()

        os.replace(tmp_path, output_path)
    except Exception:
        _cleanup_file_silent(tmp_path)
        raise
    finally:
        if doc is not None:
            doc.close()


def protect_pdf_file(
    input_path,
    output_path,
    password,
    encryption_method=pymupdf.PDF_ENCRYPT_AES_256,
    remove_source_on_ext_change=False,
):
    """
    Đặt mật khẩu bảo vệ cho 1 file PDF.
    Trả về (status, message) với status in {'ok', 'skipped', 'error'}.
    """
    if not password:
        return "error", "Mật khẩu không được để trống."

    doc = None
    try:
        doc = pymupdf.open(input_path, filetype="pdf")
        if doc.needs_pass:
            doc.close()
            doc = None
            return "skipped", "File đã có mật khẩu trước đó, bỏ qua."

        _write_verified_pdf(
            doc,
            output_path,
            expect_needs_pass=True,
            encryption=encryption_method,
            user_pw=password,
            owner_pw=password,
            deflate=True,
            garbage=1,
        )
        doc = None

        if remove_source_on_ext_change:
            src_abs = os.path.abspath(input_path)
            dst_abs = os.path.abspath(output_path)
            if os.path.normcase(src_abs) != os.path.normcase(dst_abs) and os.path.exists(src_abs):
                os.remove(src_abs)

        return "ok", "Đã khóa thành công"
    except Exception as exc:
        return "error", str(exc)
    finally:
        if doc is not None:
            doc.close()


def unprotect_pdf_file(input_path, output_path, password="", copy_if_unencrypted=True):
    """
    Gỡ mật khẩu hoặc hạn chế copy/in cho 1 file PDF/.ktb/.bkt.
    Trả về (status, message) với status in {'ok', 'skipped', 'wrong_password', 'error'}.
    """
    doc = None
    try:
        doc = pymupdf.open(input_path, filetype="pdf")

        if not _has_pdf_encryption(doc):
            doc.close()
            doc = None
            src_abs = os.path.abspath(input_path)
            dst_abs = os.path.abspath(output_path)
            if copy_if_unencrypted and os.path.normcase(src_abs) != os.path.normcase(dst_abs):
                out_dir = os.path.dirname(dst_abs)
                if out_dir:
                    os.makedirs(out_dir, exist_ok=True)
                shutil.copy2(src_abs, dst_abs)
            return "skipped", "File chưa từng khóa mật khẩu"

        if doc.needs_pass:
            if not password:
                doc.close()
                doc = None
                return "wrong_password", "File yêu cầu mật khẩu (đang để trống)"
            auth_level = doc.authenticate(password)
            if auth_level == 0:
                doc.close()
                doc = None
                return "wrong_password", "Sai mật khẩu"

        _write_verified_pdf(
            doc,
            output_path,
            expect_needs_pass=False,
            encryption=pymupdf.PDF_ENCRYPT_NONE,
            deflate=True,
        )
        doc = None
        return "ok", "Đã mở khóa thành công"
    except Exception as exc:
        return "error", str(exc)
    finally:
        if doc is not None:
            doc.close()


def validate_folder_pair(source_folder, dest_folder, in_place):
    """Kiểm tra hợp lệ đường dẫn thư mục nguồn và đích để tránh ghi đè vòng lặp."""
    if not source_folder or not os.path.isdir(source_folder):
        return False, "Thư mục nguồn không tồn tại."
    if in_place:
        return True, ""

    if not dest_folder:
        return False, "Vui lòng chọn thư mục đích."

    src_abs = os.path.normcase(os.path.abspath(source_folder))
    dst_abs = os.path.normcase(os.path.abspath(dest_folder))
    if src_abs == dst_abs:
        return False, "Thư mục đích trùng với thư mục nguồn. Hãy chọn chế độ 'Ghi đè tại chỗ' hoặc chọn thư mục khác."

    try:
        if os.path.commonpath([src_abs, dst_abs]) == src_abs:
            return False, "Thư mục đích không được nằm bên trong thư mục nguồn."
    except ValueError:
        pass

    return True, ""


def collect_folder_entries(source_folder, recursive=True, include_legacy_exts=True):
    """
    Thu thập danh sách file trong thư mục nguồn.
    Trả về (pdf_files, other_files) chứa các đường dẫn tương đối so với source_folder.
    """
    pdf_files = []
    other_files = []
    if recursive:
        for root_dir, dirs, files in os.walk(source_folder):
            dirs.sort(key=str.lower)
            files.sort(key=str.lower)
            rel_dir = os.path.relpath(root_dir, source_folder)
            for fname in files:
                rel_path = fname if rel_dir == "." else os.path.join(rel_dir, fname)
                if is_supported_pdf_file(fname, include_legacy_exts=include_legacy_exts):
                    pdf_files.append(rel_path)
                else:
                    other_files.append(rel_path)
    else:
        for fname in sorted(os.listdir(source_folder), key=str.lower):
            full_path = os.path.join(source_folder, fname)
            if not os.path.isfile(full_path):
                continue
            if is_supported_pdf_file(fname, include_legacy_exts=include_legacy_exts):
                pdf_files.append(fname)
            else:
                other_files.append(fname)
    return pdf_files, other_files


def resolve_output_relpath(rel_path, mode, target_ext=".pdf"):
    """Tính đường dẫn tương đối file đầu ra dựa trên chế độ protect/unprotect."""
    stem, _ = os.path.splitext(rel_path)
    if mode == "protect":
        return f"{stem}{target_ext}"
    return f"{stem}.pdf"


def process_pdf_batch(
    mode,
    source_folder,
    dest_folder,
    password,
    recursive=True,
    in_place=True,
    copy_other_files=False,
    include_legacy_exts=True,
    protect_ext=".pdf",
    encryption_method=pymupdf.PDF_ENCRYPT_AES_256,
    remove_source_on_ext_change=False,
    cancel_event=None,
    progress_callback=None,
):
    """
    Xử lý hàng loạt file PDF trong thư mục (và toàn bộ thư mục con nếu recursive=True).
    Trả về dict thống kê chi tiết.
    """
    valid, err_msg = validate_folder_pair(source_folder, dest_folder, in_place)
    if not valid:
        raise ValueError(err_msg)

    pdf_files, other_files = collect_folder_entries(
        source_folder,
        recursive=recursive,
        include_legacy_exts=include_legacy_exts,
    )

    copy_others = (not in_place) and copy_other_files
    total_tasks = len(pdf_files) + (len(other_files) if copy_others else 0)

    stats = {
        "total_pdfs": len(pdf_files),
        "total_others": len(other_files),
        "ok": 0,
        "skipped": 0,
        "wrong_password": 0,
        "errors": 0,
        "copied_others": 0,
        "cancelled": False,
        "output_dir": source_folder if in_place else dest_folder,
        "details": [],
    }

    if total_tasks == 0:
        return stats

    done_count = 0

    def emit(rel_path, status, message):
        if progress_callback:
            progress_callback(done_count, total_tasks, rel_path, status, message)

    for rel_path in pdf_files:
        if cancel_event is not None and cancel_event.is_set():
            stats["cancelled"] = True
            return stats

        src_path = os.path.join(source_folder, rel_path)
        out_rel = resolve_output_relpath(
            rel_path,
            mode=mode,
            target_ext=protect_ext if mode == "protect" else ".pdf",
        )
        dst_path = os.path.join(source_folder if in_place else dest_folder, out_rel)

        if mode == "protect":
            status, message = protect_pdf_file(
                src_path,
                dst_path,
                password,
                encryption_method=encryption_method,
                remove_source_on_ext_change=in_place and remove_source_on_ext_change,
            )
        else:
            status, message = unprotect_pdf_file(
                src_path,
                dst_path,
                password=password,
                copy_if_unencrypted=not in_place,
            )

        if status == "ok":
            stats["ok"] += 1
        elif status == "skipped":
            stats["skipped"] += 1
        elif status == "wrong_password":
            stats["wrong_password"] += 1
        else:
            stats["errors"] += 1

        stats["details"].append((rel_path, status, message))
        done_count += 1
        emit(rel_path, status, message)

    if copy_others:
        for rel_path in other_files:
            if cancel_event is not None and cancel_event.is_set():
                stats["cancelled"] = True
                return stats

            src_path = os.path.join(source_folder, rel_path)
            dst_path = os.path.join(dest_folder, rel_path)
            try:
                dst_dir = os.path.dirname(dst_path)
                if dst_dir:
                    os.makedirs(dst_dir, exist_ok=True)
                shutil.copy2(src_path, dst_path)
                stats["copied_others"] += 1
                status, message = "copied", "Đã sao chép file phụ"
            except Exception as exc:
                stats["errors"] += 1
                status, message = "error", f"Lỗi sao chép: {exc}"

            done_count += 1
            emit(rel_path, status, message)

    return stats


# ─── Giao Diện CustomTkinter + Treeview (Thread-Safe Queue) ───────────────────
class PDFPasswordToolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Password Tool — Khóa & Mở khóa PDF Đa Thư Mục")
        self.root.geometry("1020x760")
        self.root.minsize(860, 640)
        self.root.configure(fg_color=COLORS["bg"])

        self.ui_queue = queue.Queue()
        self.cancel_event = threading.Event()
        self.is_busy = False
        self.scanned_rows = []
        self.last_output_dir = ""

        self.settings = self._load_settings()
        self._configure_treeview_style()
        self._build_ui()
        self._restore_settings()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self._poll_queue()

    def _load_settings(self):
        try:
            if os.path.isfile(SETTINGS_FILE):
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        return data
        except Exception:
            pass
        return {}

    def _save_settings(self):
        # Không bao giờ lưu mật khẩu ra file cấu hình
        payload = {
            "active_tab": self.tabview.get(),
            "uf_source": self.uf_source_var.get(),
            "uf_dest": self.uf_dest_var.get(),
            "uf_mode": self.uf_mode_var.get(),
            "uf_recursive": self.uf_recursive_var.get(),
            "uf_copy_other": self.uf_copy_other_var.get(),
            "uf_include_legacy": self.uf_legacy_var.get(),
            "pf_source": self.pf_source_var.get(),
            "pf_dest": self.pf_dest_var.get(),
            "pf_mode": self.pf_mode_var.get(),
            "pf_recursive": self.pf_recursive_var.get(),
            "pf_copy_other": self.pf_copy_other_var.get(),
            "pf_ext": self.pf_ext_var.get(),
            "pf_enc": self.pf_enc_var.get(),
            "pf_remove_orig": self.pf_remove_orig_var.get(),
            "us_file": self.us_file_var.get(),
            "us_dest": self.us_dest_var.get(),
            "ps_file": self.ps_file_var.get(),
            "ps_dest": self.ps_dest_var.get(),
            "ps_ext": self.ps_ext_var.get(),
            "ps_enc": self.ps_enc_var.get(),
        }
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def _restore_settings(self):
        s = self.settings
        self.uf_source_var.set(s.get("uf_source", ""))
        self.uf_dest_var.set(s.get("uf_dest", ""))
        self.uf_mode_var.set(s.get("uf_mode", "in_place"))
        self.uf_recursive_var.set(s.get("uf_recursive", True))
        self.uf_copy_other_var.set(s.get("uf_copy_other", False))
        self.uf_legacy_var.set(s.get("uf_include_legacy", True))

        self.pf_source_var.set(s.get("pf_source", ""))
        self.pf_dest_var.set(s.get("pf_dest", ""))
        self.pf_mode_var.set(s.get("pf_mode", "new_folder"))
        self.pf_recursive_var.set(s.get("pf_recursive", True))
        self.pf_copy_other_var.set(s.get("pf_copy_other", True))
        self.pf_ext_var.set(s.get("pf_ext", ".pdf"))
        self.pf_enc_var.set(s.get("pf_enc", "AES-256 (Khuyên dùng)"))
        self.pf_remove_orig_var.set(s.get("pf_remove_orig", False))

        self.us_file_var.set(s.get("us_file", ""))
        self.us_dest_var.set(s.get("us_dest", ""))
        self.ps_file_var.set(s.get("ps_file", ""))
        self.ps_dest_var.set(s.get("ps_dest", ""))
        self.ps_ext_var.set(s.get("ps_ext", ".pdf"))
        self.ps_enc_var.set(s.get("ps_enc", "AES-256 (Khuyên dùng)"))

        tab = s.get("active_tab")
        if tab:
            try:
                self.tabview.set(tab)
            except Exception:
                pass

        self._sync_uf_mode_ui()
        self._sync_pf_mode_ui()

    def _configure_treeview_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Dark.Treeview",
            background=COLORS["surface"],
            foreground=COLORS["text"],
            fieldbackground=COLORS["surface"],
            borderwidth=0,
            rowheight=26,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=COLORS["card"],
            foreground=COLORS["accent"],
            relief="flat",
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", COLORS["accent"])],
            foreground=[("selected", "#11111b")],
        )

    def _build_ui(self):
        main = ctk.CTkFrame(self.root, fg_color=COLORS["bg"])
        main.pack(fill="both", expand=True, padx=14, pady=12)
        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(1, weight=3)
        main.grid_rowconfigure(3, weight=2)

        # Header
        header = ctk.CTkFrame(main, fg_color=COLORS["card"], corner_radius=10)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ctk.CTkLabel(
            header,
            text="PDF Password Tool",
            font=("Segoe UI", 18, "bold"),
            text_color=COLORS["accent"],
        ).pack(side="left", padx=14, pady=8)
        ctk.CTkLabel(
            header,
            text="Mở khóa & Bảo vệ PDF đệ quy thư mục con (.pdf / .ktb / .bkt)",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        ).pack(side="left", padx=4, pady=8)

        # Tabview
        self.tabview = ctk.CTkTabview(
            main,
            fg_color=COLORS["card"],
            segmented_button_fg_color=COLORS["surface"],
            segmented_button_selected_color=COLORS["accent"],
            segmented_button_selected_hover_color="#74a8f7",
            segmented_button_unselected_color=COLORS["surface"],
            text_color=COLORS["text"],
            corner_radius=10,
        )
        self.tabview.grid(row=1, column=0, sticky="nsew", pady=(0, 8))

        self.tab_unprotect_folder = self.tabview.add("🔓 Mở khóa Folder")
        self.tab_protect_folder = self.tabview.add("🔒 Khóa Folder")
        self.tab_unprotect_single = self.tabview.add("🔓 Mở khóa 1 File")
        self.tab_protect_single = self.tabview.add("🔒 Khóa 1 File")

        self._build_unprotect_folder_tab()
        self._build_protect_folder_tab()
        self._build_unprotect_single_tab()
        self._build_protect_single_tab()

        # Progress & Global Controls Bar
        status_bar = ctk.CTkFrame(main, fg_color=COLORS["card"], corner_radius=10)
        status_bar.grid(row=2, column=0, sticky="ew", pady=(0, 8))
        status_bar.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            status_bar,
            text="Sẵn sàng.",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORS["text"],
            anchor="w",
        )
        self.status_label.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        self.btn_open_output = ctk.CTkButton(
            status_bar,
            text="📂 Mở thư mục kết quả",
            width=165,
            height=28,
            fg_color=COLORS["surface"],
            hover_color=COLORS["border"],
            command=self._open_last_output,
        )
        self.btn_open_output.grid(row=0, column=1, padx=(4, 6), pady=(8, 4))

        self.btn_cancel = ctk.CTkButton(
            status_bar,
            text="⏹ Dừng",
            width=90,
            height=28,
            fg_color=COLORS["red"],
            text_color="#11111b",
            hover_color="#e07090",
            state="disabled",
            command=self._request_cancel,
        )
        self.btn_cancel.grid(row=0, column=2, padx=(4, 12), pady=(8, 4))

        self.progress_bar = ctk.CTkProgressBar(status_bar, height=10, progress_color=COLORS["accent"])
        self.progress_bar.set(0)
        self.progress_bar.grid(row=1, column=0, columnspan=3, sticky="ew", padx=12, pady=(0, 10))

        # Log Panel
        log_card = ctk.CTkFrame(main, fg_color=COLORS["card"], corner_radius=10)
        log_card.grid(row=3, column=0, sticky="nsew")
        log_card.grid_columnconfigure(0, weight=1)
        log_card.grid_rowconfigure(1, weight=1)

        log_head = ctk.CTkFrame(log_card, fg_color="transparent")
        log_head.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 2))
        ctk.CTkLabel(
            log_head,
            text="Nhật ký xử lý",
            font=("Segoe UI", 12, "bold"),
            text_color=COLORS["muted"],
        ).pack(side="left")
        ctk.CTkButton(
            log_head,
            text="Xóa log",
            width=80,
            height=24,
            fg_color=COLORS["surface"],
            hover_color=COLORS["border"],
            command=self._clear_log,
        ).pack(side="right")

        self.log_box = ctk.CTkTextbox(
            log_card,
            fg_color=COLORS["surface"],
            text_color=COLORS["text"],
            font=("Consolas", 12),
            wrap="word",
            corner_radius=8,
        )
        self.log_box.grid(row=1, column=0, sticky="nsew", padx=12, pady=(2, 10))
        self.log_box.configure(state="disabled")

    # ─── Helper tạo dòng input gọn sạch ───────────────────────────────────────
    def _add_path_row(self, parent, row, label_text, var, browse_cmd):
        ctk.CTkLabel(parent, text=label_text, font=("Segoe UI", 12), text_color=COLORS["text"]).grid(
            row=row, column=0, sticky="w", padx=(10, 8), pady=5
        )
        entry = ctk.CTkEntry(parent, textvariable=var, fg_color=COLORS["surface"], border_color=COLORS["border"])
        entry.grid(row=row, column=1, sticky="ew", padx=4, pady=5)
        btn = ctk.CTkButton(
            parent,
            text="Chọn...",
            width=90,
            fg_color=COLORS["surface"],
            hover_color=COLORS["border"],
            command=browse_cmd,
        )
        btn.grid(row=row, column=2, padx=(4, 10), pady=5)
        return entry, btn

    def _add_password_row(self, parent, row, label_text, pw_var, show_var):
        ctk.CTkLabel(parent, text=label_text, font=("Segoe UI", 12), text_color=COLORS["text"]).grid(
            row=row, column=0, sticky="w", padx=(10, 8), pady=5
        )
        entry = ctk.CTkEntry(
            parent,
            textvariable=pw_var,
            show="*",
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
        )
        entry.grid(row=row, column=1, sticky="ew", padx=4, pady=5)
        chk = ctk.CTkCheckBox(
            parent,
            text="Hiện",
            width=80,
            variable=show_var,
            command=lambda: entry.configure(show="" if show_var.get() else "*"),
        )
        chk.grid(row=row, column=2, sticky="w", padx=(6, 10), pady=5)
        return entry

    # ─── Tab 1: Mở khóa Folder (Đệ quy toàn bộ thư mục con) ──────────────────
    def _build_unprotect_folder_tab(self):
        tab = self.tab_unprotect_folder
        tab.grid_columnconfigure(1, weight=1)
        tab.grid_rowconfigure(6, weight=1)

        self.uf_source_var = tk.StringVar()
        self.uf_dest_var = tk.StringVar()
        self.uf_pw_var = tk.StringVar()
        self.uf_show_pw_var = tk.BooleanVar(value=False)
        self.uf_mode_var = tk.StringVar(value="in_place")
        self.uf_recursive_var = tk.BooleanVar(value=True)
        self.uf_copy_other_var = tk.BooleanVar(value=False)
        self.uf_legacy_var = tk.BooleanVar(value=True)
        self.uf_filter_var = tk.StringVar()

        self._add_path_row(tab, 0, "Folder mẹ:", self.uf_source_var, self._browse_uf_source)

        # Output mode radios
        mode_frame = ctk.CTkFrame(tab, fg_color="transparent")
        mode_frame.grid(row=1, column=0, columnspan=3, sticky="ew", padx=10, pady=4)
        ctk.CTkLabel(mode_frame, text="Chế độ lưu:", font=("Segoe UI", 12), text_color=COLORS["text"]).pack(
            side="left", padx=(0, 12)
        )
        ctk.CTkRadioButton(
            mode_frame,
            text="Ghi đè trực tiếp tại chỗ (Khuyên dùng — giữ nguyên file khác)",
            variable=self.uf_mode_var,
            value="in_place",
            command=self._sync_uf_mode_ui,
        ).pack(side="left", padx=(0, 16))
        ctk.CTkRadioButton(
            mode_frame,
            text="Xuất sang thư mục mới",
            variable=self.uf_mode_var,
            value="new_folder",
            command=self._sync_uf_mode_ui,
        ).pack(side="left")

        self.uf_dest_entry, self.uf_dest_btn = self._add_path_row(
            tab, 2, "Thư mục xuất:", self.uf_dest_var, self._browse_uf_dest
        )

        self._add_password_row(tab, 3, "Mật khẩu PDF:", self.uf_pw_var, self.uf_show_pw_var)

        # Checkboxes
        opts = ctk.CTkFrame(tab, fg_color="transparent")
        opts.grid(row=4, column=0, columnspan=3, sticky="ew", padx=10, pady=4)
        ctk.CTkCheckBox(opts, text="Quét cả thư mục con (đệ quy)", variable=self.uf_recursive_var).pack(
            side="left", padx=(0, 14)
        )
        self.uf_copy_other_chk = ctk.CTkCheckBox(
            opts, text="Sao chép file khác không phải PDF", variable=self.uf_copy_other_var
        )
        self.uf_copy_other_chk.pack(side="left", padx=(0, 14))
        ctk.CTkCheckBox(opts, text="Bao gồm file .ktb / .bkt", variable=self.uf_legacy_var).pack(side="left")

        # Action buttons + live filter
        actions = ctk.CTkFrame(tab, fg_color="transparent")
        actions.grid(row=5, column=0, columnspan=3, sticky="ew", padx=10, pady=6)
        actions.grid_columnconfigure(3, weight=1)

        self.uf_scan_btn = ctk.CTkButton(
            actions,
            text="🔍 Quét danh sách PDF",
            width=160,
            fg_color=COLORS["surface"],
            hover_color=COLORS["border"],
            command=self._start_scan_folder,
        )
        self.uf_scan_btn.grid(row=0, column=0, padx=(0, 8))

        self.uf_run_btn = ctk.CTkButton(
            actions,
            text="🔓 Mở khóa toàn bộ PDF",
            width=190,
            fg_color=COLORS["green"],
            text_color="#11111b",
            hover_color="#94d88e",
            font=("Segoe UI", 12, "bold"),
            command=self._start_unprotect_folder,
        )
        self.uf_run_btn.grid(row=0, column=1, padx=(0, 12))

        self.uf_scan_summary = ctk.CTkLabel(
            actions, text="Chưa quét", font=("Segoe UI", 11), text_color=COLORS["muted"]
        )
        self.uf_scan_summary.grid(row=0, column=2, sticky="w", padx=4)

        filter_entry = ctk.CTkEntry(
            actions,
            textvariable=self.uf_filter_var,
            placeholder_text="Lọc nhanh tên file...",
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
        )
        filter_entry.grid(row=0, column=3, sticky="ew", padx=(12, 0))
        self.uf_filter_var.trace_add("write", lambda *_: self._refresh_tree_filter())

        # Treeview C-Engine Preview (Zero-Lag)
        tree_frame = ctk.CTkFrame(tab, fg_color=COLORS["surface"], corner_radius=8)
        tree_frame.grid(row=6, column=0, columnspan=3, sticky="nsew", padx=10, pady=(2, 8))
        tree_frame.grid_columnconfigure(0, weight=1)
        tree_frame.grid_rowconfigure(0, weight=1)

        columns = ("rel_path", "status", "pages", "size")
        self.uf_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", style="Dark.Treeview")
        self.uf_tree.heading("rel_path", text="Đường dẫn file (Double-click để mở)")
        self.uf_tree.heading("status", text="Trạng thái")
        self.uf_tree.heading("pages", text="Trang")
        self.uf_tree.heading("size", text="Dung lượng")
        self.uf_tree.column("rel_path", width=480, anchor="w")
        self.uf_tree.column("status", width=180, anchor="center")
        self.uf_tree.column("pages", width=70, anchor="center")
        self.uf_tree.column("size", width=95, anchor="e")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.uf_tree.yview)
        self.uf_tree.configure(yscrollcommand=vsb.set)
        self.uf_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        self.uf_tree.bind("<Double-1>", self._on_tree_double_click)

    # ─── Tab 2: Khóa Folder ───────────────────────────────────────────────────
    def _build_protect_folder_tab(self):
        tab = self.tab_protect_folder
        tab.grid_columnconfigure(1, weight=1)

        self.pf_source_var = tk.StringVar()
        self.pf_dest_var = tk.StringVar()
        self.pf_pw_var = tk.StringVar()
        self.pf_show_pw_var = tk.BooleanVar(value=False)
        self.pf_mode_var = tk.StringVar(value="new_folder")
        self.pf_recursive_var = tk.BooleanVar(value=True)
        self.pf_copy_other_var = tk.BooleanVar(value=True)
        self.pf_ext_var = tk.StringVar(value=".pdf")
        self.pf_enc_var = tk.StringVar(value="AES-256 (Khuyên dùng)")
        self.pf_remove_orig_var = tk.BooleanVar(value=False)

        self._add_path_row(tab, 0, "Folder mẹ:", self.pf_source_var, self._browse_pf_source)

        mode_frame = ctk.CTkFrame(tab, fg_color="transparent")
        mode_frame.grid(row=1, column=0, columnspan=3, sticky="ew", padx=10, pady=4)
        ctk.CTkLabel(mode_frame, text="Chế độ lưu:", font=("Segoe UI", 12), text_color=COLORS["text"]).pack(
            side="left", padx=(0, 12)
        )
        ctk.CTkRadioButton(
            mode_frame,
            text="Xuất sang thư mục mới (An toàn)",
            variable=self.pf_mode_var,
            value="new_folder",
            command=self._sync_pf_mode_ui,
        ).pack(side="left", padx=(0, 16))
        ctk.CTkRadioButton(
            mode_frame,
            text="Ghi đè trực tiếp tại chỗ",
            variable=self.pf_mode_var,
            value="in_place",
            command=self._sync_pf_mode_ui,
        ).pack(side="left")

        self.pf_dest_entry, self.pf_dest_btn = self._add_path_row(
            tab, 2, "Thư mục xuất:", self.pf_dest_var, self._browse_pf_dest
        )
        self._add_password_row(tab, 3, "Mật khẩu cần đặt:", self.pf_pw_var, self.pf_show_pw_var)

        # Settings row
        cfg_row = ctk.CTkFrame(tab, fg_color="transparent")
        cfg_row.grid(row=4, column=0, columnspan=3, sticky="ew", padx=10, pady=6)
        ctk.CTkLabel(cfg_row, text="Đuôi xuất:", font=("Segoe UI", 12)).pack(side="left", padx=(0, 6))
        ctk.CTkOptionMenu(
            cfg_row,
            variable=self.pf_ext_var,
            values=list(PROTECT_OUTPUT_EXTS),
            width=95,
            fg_color=COLORS["surface"],
            button_color=COLORS["border"],
        ).pack(side="left", padx=(0, 18))

        ctk.CTkLabel(cfg_row, text="Chuẩn mã hóa:", font=("Segoe UI", 12)).pack(side="left", padx=(0, 6))
        ctk.CTkOptionMenu(
            cfg_row,
            variable=self.pf_enc_var,
            values=list(ENCRYPTION_METHODS.keys()),
            width=190,
            fg_color=COLORS["surface"],
            button_color=COLORS["border"],
        ).pack(side="left")

        opts = ctk.CTkFrame(tab, fg_color="transparent")
        opts.grid(row=5, column=0, columnspan=3, sticky="ew", padx=10, pady=4)
        ctk.CTkCheckBox(opts, text="Quét cả thư mục con", variable=self.pf_recursive_var).pack(
            side="left", padx=(0, 14)
        )
        self.pf_copy_other_chk = ctk.CTkCheckBox(
            opts, text="Sao chép file khác không phải PDF", variable=self.pf_copy_other_var
        )
        self.pf_copy_other_chk.pack(side="left", padx=(0, 14))
        self.pf_remove_orig_chk = ctk.CTkCheckBox(
            opts, text="Xóa file gốc nếu đổi sang .ktb/.bkt", variable=self.pf_remove_orig_var
        )
        self.pf_remove_orig_chk.pack(side="left")

        self.pf_run_btn = ctk.CTkButton(
            tab,
            text="🔒 Bắt đầu khóa toàn bộ Folder",
            width=220,
            height=36,
            fg_color=COLORS["accent"],
            text_color="#11111b",
            hover_color="#74a8f7",
            font=("Segoe UI", 12, "bold"),
            command=self._start_protect_folder,
        )
        self.pf_run_btn.grid(row=6, column=1, pady=18)

    # ─── Tab 3: Mở khóa 1 File ────────────────────────────────────────────────
    def _build_unprotect_single_tab(self):
        tab = self.tab_unprotect_single
        tab.grid_columnconfigure(1, weight=1)

        self.us_file_var = tk.StringVar()
        self.us_dest_var = tk.StringVar()
        self.us_name_var = tk.StringVar()
        self.us_pw_var = tk.StringVar()
        self.us_show_pw_var = tk.BooleanVar(value=False)

        self._add_path_row(tab, 0, "File PDF / KTB / BKT:", self.us_file_var, self._browse_us_file)
        self._add_path_row(tab, 1, "Thư mục xuất:", self.us_dest_var, self._browse_us_dest)
        self._add_password_row(tab, 2, "Mật khẩu PDF:", self.us_pw_var, self.us_show_pw_var)

        ctk.CTkLabel(tab, text="Tên file mới (.pdf):", font=("Segoe UI", 12)).grid(
            row=3, column=0, sticky="w", padx=(10, 8), pady=5
        )
        ctk.CTkEntry(
            tab, textvariable=self.us_name_var, fg_color=COLORS["surface"], border_color=COLORS["border"]
        ).grid(row=3, column=1, sticky="ew", padx=4, pady=5)
        ctk.CTkLabel(tab, text="(Để trống = giữ tên cũ)", font=("Segoe UI", 11), text_color=COLORS["muted"]).grid(
            row=3, column=2, sticky="w", padx=(6, 10)
        )

        self.us_run_btn = ctk.CTkButton(
            tab,
            text="🔓 Mở khóa File",
            width=190,
            height=36,
            fg_color=COLORS["green"],
            text_color="#11111b",
            hover_color="#94d88e",
            font=("Segoe UI", 12, "bold"),
            command=self._start_unprotect_single,
        )
        self.us_run_btn.grid(row=4, column=1, pady=18)

    # ─── Tab 4: Khóa 1 File ───────────────────────────────────────────────────
    def _build_protect_single_tab(self):
        tab = self.tab_protect_single
        tab.grid_columnconfigure(1, weight=1)

        self.ps_file_var = tk.StringVar()
        self.ps_dest_var = tk.StringVar()
        self.ps_name_var = tk.StringVar()
        self.ps_pw_var = tk.StringVar()
        self.ps_show_pw_var = tk.BooleanVar(value=False)
        self.ps_ext_var = tk.StringVar(value=".pdf")
        self.ps_enc_var = tk.StringVar(value="AES-256 (Khuyên dùng)")

        self._add_path_row(tab, 0, "File PDF nguồn:", self.ps_file_var, self._browse_ps_file)
        self._add_path_row(tab, 1, "Thư mục xuất:", self.ps_dest_var, self._browse_ps_dest)
        self._add_password_row(tab, 2, "Mật khẩu cần đặt:", self.ps_pw_var, self.ps_show_pw_var)

        ctk.CTkLabel(tab, text="Tên file mới:", font=("Segoe UI", 12)).grid(
            row=3, column=0, sticky="w", padx=(10, 8), pady=5
        )
        ctk.CTkEntry(
            tab, textvariable=self.ps_name_var, fg_color=COLORS["surface"], border_color=COLORS["border"]
        ).grid(row=3, column=1, sticky="ew", padx=4, pady=5)
        ctk.CTkOptionMenu(
            tab,
            variable=self.ps_ext_var,
            values=list(PROTECT_OUTPUT_EXTS),
            width=90,
            fg_color=COLORS["surface"],
            button_color=COLORS["border"],
        ).grid(row=3, column=2, sticky="w", padx=(4, 10), pady=5)

        cfg_row = ctk.CTkFrame(tab, fg_color="transparent")
        cfg_row.grid(row=4, column=1, sticky="w", padx=4, pady=5)
        ctk.CTkLabel(cfg_row, text="Chuẩn mã hóa:", font=("Segoe UI", 12)).pack(side="left", padx=(0, 8))
        ctk.CTkOptionMenu(
            cfg_row,
            variable=self.ps_enc_var,
            values=list(ENCRYPTION_METHODS.keys()),
            width=190,
            fg_color=COLORS["surface"],
            button_color=COLORS["border"],
        ).pack(side="left")

        self.ps_run_btn = ctk.CTkButton(
            tab,
            text="🔒 Khóa File",
            width=190,
            height=36,
            fg_color=COLORS["accent"],
            text_color="#11111b",
            hover_color="#74a8f7",
            font=("Segoe UI", 12, "bold"),
            command=self._start_protect_single,
        )
        self.ps_run_btn.grid(row=5, column=1, pady=18)

    # ─── Mode Toggle & Browse Callbacks ───────────────────────────────────────
    def _sync_uf_mode_ui(self):
        in_place = self.uf_mode_var.get() == "in_place"
        state = "disabled" if in_place else "normal"
        self.uf_dest_entry.configure(state=state)
        self.uf_dest_btn.configure(state=state)
        self.uf_copy_other_chk.configure(state=state)

    def _sync_pf_mode_ui(self):
        in_place = self.pf_mode_var.get() == "in_place"
        state = "disabled" if in_place else "normal"
        self.pf_dest_entry.configure(state=state)
        self.pf_dest_btn.configure(state=state)
        self.pf_copy_other_chk.configure(state=state)
        self.pf_remove_orig_chk.configure(state="normal" if in_place else "disabled")

    def _browse_uf_source(self):
        folder = filedialog.askdirectory(title="Chọn thư mục mẹ chứa PDF cần mở khóa")
        if folder:
            self.uf_source_var.set(folder)
            if not self.uf_dest_var.get():
                self.uf_dest_var.set(f"{os.path.normpath(folder)}_unlocked")

    def _browse_uf_dest(self):
        folder = filedialog.askdirectory(title="Chọn thư mục xuất kết quả")
        if folder:
            self.uf_dest_var.set(folder)

    def _browse_pf_source(self):
        folder = filedialog.askdirectory(title="Chọn thư mục mẹ chứa PDF cần khóa")
        if folder:
            self.pf_source_var.set(folder)
            if not self.pf_dest_var.get():
                self.pf_dest_var.set(f"{os.path.normpath(folder)}_protected")

    def _browse_pf_dest(self):
        folder = filedialog.askdirectory(title="Chọn thư mục xuất kết quả")
        if folder:
            self.pf_dest_var.set(folder)

    def _browse_us_file(self):
        path = filedialog.askopenfilename(
            title="Chọn file PDF / KTB / BKT",
            filetypes=[("PDF & Encrypted PDF", "*.pdf *.ktb *.bkt"), ("Tất cả file", "*.*")],
        )
        if path:
            self.us_file_var.set(path)
            if not self.us_dest_var.get():
                self.us_dest_var.set(os.path.dirname(path))
            stem = os.path.splitext(os.path.basename(path))[0]
            self.us_name_var.set(f"{stem}_unlocked.pdf")

    def _browse_us_dest(self):
        folder = filedialog.askdirectory(title="Chọn thư mục xuất")
        if folder:
            self.us_dest_var.set(folder)

    def _browse_ps_file(self):
        path = filedialog.askopenfilename(title="Chọn file PDF", filetypes=[("PDF Files", "*.pdf")])
        if path:
            self.ps_file_var.set(path)
            if not self.ps_dest_var.get():
                self.ps_dest_var.set(os.path.dirname(path))
            stem = os.path.splitext(os.path.basename(path))[0]
            self.ps_name_var.set(f"{stem}_protected")

    def _browse_ps_dest(self):
        folder = filedialog.askdirectory(title="Chọn thư mục xuất")
        if folder:
            self.ps_dest_var.set(folder)

    # ─── Logging, Queue & Busy State ──────────────────────────────────────────
    def _append_log(self, msg):
        ts = datetime.now().strftime("%H:%M:%S")
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"[{ts}] {msg}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def _clear_log(self):
        self.log_box.configure(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.configure(state="disabled")

    def _set_busy(self, busy):
        self.is_busy = busy
        state = "disabled" if busy else "normal"
        for btn in (self.uf_scan_btn, self.uf_run_btn, self.pf_run_btn, self.us_run_btn, self.ps_run_btn):
            btn.configure(state=state)
        self.btn_cancel.configure(state="normal" if busy else "disabled")

    def _request_cancel(self):
        if self.is_busy:
            self.cancel_event.set()
            self.status_label.configure(text="Đang dừng theo yêu cầu...")

    def _open_last_output(self):
        target = self.last_output_dir or self.uf_source_var.get().strip()
        if target and os.path.isdir(target):
            os.startfile(target)
        else:
            messagebox.showinfo("Thông báo", "Chưa có thư mục kết quả hợp lệ để mở.")

    def _on_tree_double_click(self, _event):
        selected = self.uf_tree.selection()
        if not selected:
            return
        values = self.uf_tree.item(selected[0], "values")
        if not values:
            return
        rel_path = values[0]
        base = self.uf_source_var.get().strip()
        full_path = os.path.join(base, rel_path)
        if os.path.isfile(full_path):
            try:
                os.startfile(full_path)
            except Exception as exc:
                messagebox.showerror("Lỗi mở file", str(exc))

    def _refresh_tree_filter(self):
        query = self.uf_filter_var.get().strip().lower()
        for item in self.uf_tree.get_children():
            self.uf_tree.delete(item)
        for rel_path, status_label, pages_str, size_str in self.scanned_rows:
            if query and query not in rel_path.lower() and query not in status_label.lower():
                continue
            self.uf_tree.insert("", "end", values=(rel_path, status_label, pages_str, size_str))

    def _poll_queue(self):
        try:
            while True:
                kind, payload = self.ui_queue.get_nowait()
                if kind == "log":
                    self._append_log(payload)
                elif kind == "progress":
                    ratio, text = payload
                    self.progress_bar.set(max(0.0, min(1.0, ratio)))
                    self.status_label.configure(text=text)
                elif kind == "scan_done":
                    rows, summary_text = payload
                    self.scanned_rows = rows
                    self.uf_scan_summary.configure(text=summary_text)
                    self._refresh_tree_filter()
                    self.progress_bar.set(1.0)
                    self.status_label.configure(text=summary_text)
                    self._set_busy(False)
                elif kind == "batch_done":
                    stats, title, msg = payload
                    self.last_output_dir = stats["output_dir"]
                    self.progress_bar.set(1.0 if not stats["cancelled"] else 0.0)
                    self.status_label.configure(text=title)
                    self._set_busy(False)
                    if stats["errors"] > 0 or stats["wrong_password"] > 0:
                        messagebox.showwarning(title, msg)
                    else:
                        messagebox.showinfo(title, msg)
                elif kind == "single_done":
                    ok, out_dir, title, msg = payload
                    if out_dir:
                        self.last_output_dir = out_dir
                    self.progress_bar.set(1.0 if ok else 0.0)
                    self.status_label.configure(text=title)
                    self._set_busy(False)
                    if ok:
                        messagebox.showinfo(title, msg)
                    else:
                        messagebox.showerror(title, msg)
                elif kind == "error_done":
                    title, msg = payload
                    self.progress_bar.set(0.0)
                    self.status_label.configure(text=f"Lỗi: {title}")
                    self._set_busy(False)
                    messagebox.showerror(title, msg)
        except queue.Empty:
            pass

        self.root.after(50, self._poll_queue)

    # ─── Workers ──────────────────────────────────────────────────────────────
    def _start_scan_folder(self):
        if self.is_busy:
            return
        source = self.uf_source_var.get().strip()
        if not source or not os.path.isdir(source):
            messagebox.showerror("Lỗi", "Vui lòng chọn Folder mẹ hợp lệ.")
            return

        recursive = self.uf_recursive_var.get()
        include_legacy = self.uf_legacy_var.get()
        self.cancel_event.clear()
        self._set_busy(True)
        self.progress_bar.set(0)
        self.status_label.configure(text="Đang quét danh sách file PDF...")
        self._append_log(f"🔍 Đang quét thư mục: {source} (đệ quy={recursive})")

        def worker():
            try:
                pdf_files, other_files = collect_folder_entries(
                    source, recursive=recursive, include_legacy_exts=include_legacy
                )
                total = len(pdf_files)
                rows = []
                locked_cnt = 0
                perm_cnt = 0
                unlocked_cnt = 0
                err_cnt = 0

                for idx, rel in enumerate(pdf_files, 1):
                    if self.cancel_event.is_set():
                        self.ui_queue.put(("log", "⏹ Đã dừng quét theo yêu cầu."))
                        break
                    info = inspect_pdf_status(os.path.join(source, rel))
                    if not info["ok"]:
                        err_cnt += 1
                    elif info["needs_pass"]:
                        locked_cnt += 1
                    elif info["is_encrypted"]:
                        perm_cnt += 1
                    else:
                        unlocked_cnt += 1

                    rows.append(
                        (
                            rel,
                            info["status_label"],
                            str(info["pages"]) if info["ok"] else "-",
                            f"{info['size_kb']:.1f} KB" if info["ok"] else "-",
                        )
                    )
                    if idx % 20 == 0 or idx == total:
                        self.ui_queue.put(("progress", (idx / total, f"Đang quét {idx}/{total}: {rel}")))

                summary = (
                    f"Tìm thấy {len(rows)} PDF (Khóa mở: {locked_cnt}, "
                    f"Khóa quyền: {perm_cnt}, Chưa khóa: {unlocked_cnt}, Lỗi: {err_cnt}) | File khác: {len(other_files)}"
                )
                self.ui_queue.put(("log", f"📊 {summary}"))
                self.ui_queue.put(("scan_done", (rows, summary)))
            except Exception as exc:
                self.ui_queue.put(("error_done", ("Lỗi quét thư mục", str(exc))))

        threading.Thread(target=worker, daemon=True).start()

    def _start_unprotect_folder(self):
        if self.is_busy:
            return
        source = self.uf_source_var.get().strip()
        in_place = self.uf_mode_var.get() == "in_place"
        dest = self.uf_dest_var.get().strip()
        password = self.uf_pw_var.get()

        valid, err_msg = validate_folder_pair(source, dest, in_place)
        if not valid:
            messagebox.showerror("Lỗi đường dẫn", err_msg)
            return

        if not password:
            proceed = messagebox.askyesno(
                "Chưa nhập mật khẩu",
                "Bạn đang để trống mật khẩu.\n"
                "Chỉ những file bị khóa quyền copy/in (không cần mật khẩu mở) mới gỡ được, các file có mật khẩu mở sẽ báo sai mật khẩu.\n\n"
                "Bạn vẫn muốn tiếp tục?",
            )
            if not proceed:
                return

        self._run_folder_worker(
            mode="unprotect",
            source=source,
            dest=dest,
            password=password,
            recursive=self.uf_recursive_var.get(),
            in_place=in_place,
            copy_other_files=self.uf_copy_other_var.get(),
            include_legacy_exts=self.uf_legacy_var.get(),
            protect_ext=".pdf",
            encryption_method=pymupdf.PDF_ENCRYPT_NONE,
            remove_source_on_ext_change=False,
        )

    def _start_protect_folder(self):
        if self.is_busy:
            return
        source = self.pf_source_var.get().strip()
        in_place = self.pf_mode_var.get() == "in_place"
        dest = self.pf_dest_var.get().strip()
        password = self.pf_pw_var.get()

        valid, err_msg = validate_folder_pair(source, dest, in_place)
        if not valid:
            messagebox.showerror("Lỗi đường dẫn", err_msg)
            return
        if not password:
            messagebox.showerror("Thiếu mật khẩu", "Vui lòng nhập mật khẩu để khóa các file PDF.")
            return

        self._run_folder_worker(
            mode="protect",
            source=source,
            dest=dest,
            password=password,
            recursive=self.pf_recursive_var.get(),
            in_place=in_place,
            copy_other_files=self.pf_copy_other_var.get(),
            include_legacy_exts=False,
            protect_ext=self.pf_ext_var.get(),
            encryption_method=ENCRYPTION_METHODS.get(self.pf_enc_var.get(), pymupdf.PDF_ENCRYPT_AES_256),
            remove_source_on_ext_change=self.pf_remove_orig_var.get(),
        )

    def _run_folder_worker(
        self,
        mode,
        source,
        dest,
        password,
        recursive,
        in_place,
        copy_other_files,
        include_legacy_exts,
        protect_ext,
        encryption_method,
        remove_source_on_ext_change,
    ):
        self.cancel_event.clear()
        self._set_busy(True)
        self.progress_bar.set(0)
        action_label = "mở khóa" if mode == "unprotect" else "khóa"
        self.status_label.configure(text=f"Đang {action_label} thư mục...")
        self._append_log(
            f"{'🔓' if mode == 'unprotect' else '🔒'} Bắt đầu {action_label} folder: {source} | "
            f"Chế độ: {'Ghi đè tại chỗ' if in_place else f'Xuất sang {dest}'}"
        )

        def on_progress(done, total, rel_path, status, message):
            ratio = done / total if total else 1.0
            self.ui_queue.put(("progress", (ratio, f"[{done}/{total}] {rel_path}")))
            icon_map = {"ok": "✅", "skipped": "⏭", "wrong_password": "🔑", "copied": "📋", "error": "❌"}
            icon = icon_map.get(status, "•")
            if status != "copied" or done == total:
                self.ui_queue.put(("log", f"  {icon} {rel_path} — {message}"))

        def worker():
            try:
                stats = process_pdf_batch(
                    mode=mode,
                    source_folder=source,
                    dest_folder=dest,
                    password=password,
                    recursive=recursive,
                    in_place=in_place,
                    copy_other_files=copy_other_files,
                    include_legacy_exts=include_legacy_exts,
                    protect_ext=protect_ext,
                    encryption_method=encryption_method,
                    remove_source_on_ext_change=remove_source_on_ext_change,
                    cancel_event=self.cancel_event,
                    progress_callback=on_progress,
                )

                if stats["total_pdfs"] == 0 and stats["copied_others"] == 0:
                    msg = "Không tìm thấy file PDF phù hợp nào trong thư mục đã chọn."
                    self.ui_queue.put(("log", f"⚠ {msg}"))
                    self.ui_queue.put(("batch_done", (stats, "Không có file PDF", msg)))
                    return

                title = "Đã dừng giữa chừng" if stats["cancelled"] else f"Hoàn tất {action_label} thư mục"
                summary = (
                    f"Tổng PDF: {stats['total_pdfs']}\n"
                    f"- Thành công: {stats['ok']}\n"
                    f"- Bỏ qua (không khóa/đã khóa): {stats['skipped']}\n"
                    f"- Sai mật khẩu: {stats['wrong_password']}\n"
                    f"- Lỗi khác: {stats['errors']}\n"
                    f"- File phụ đã chép: {stats['copied_others']}\n"
                    f"- Thư mục kết quả: {stats['output_dir']}"
                )
                self.ui_queue.put(("log", "=" * 56))
                self.ui_queue.put(("log", summary.replace("\n", " | ")))
                self.ui_queue.put(("batch_done", (stats, title, summary)))
            except Exception as exc:
                self.ui_queue.put(("error_done", ("Lỗi xử lý thư mục", str(exc))))

        threading.Thread(target=worker, daemon=True).start()

    def _start_unprotect_single(self):
        if self.is_busy:
            return
        src = self.us_file_var.get().strip()
        out_dir = self.us_dest_var.get().strip()
        new_name = self.us_name_var.get().strip()
        password = self.us_pw_var.get()

        if not src or not os.path.isfile(src):
            messagebox.showerror("Lỗi", "Vui lòng chọn file PDF / KTB / BKT hợp lệ.")
            return
        if not out_dir:
            out_dir = os.path.dirname(src)
            self.us_dest_var.set(out_dir)

        filename = new_name if new_name else f"{os.path.splitext(os.path.basename(src))[0]}.pdf"
        if not filename.lower().endswith(".pdf"):
            filename += ".pdf"
        dst = os.path.join(out_dir, filename)

        self._set_busy(True)
        self.progress_bar.set(0.3)
        self.status_label.configure(text=f"Đang mở khóa {os.path.basename(src)}...")

        def worker():
            status, msg = unprotect_pdf_file(src, dst, password=password, copy_if_unencrypted=True)
            ok = status in ("ok", "skipped")
            self.ui_queue.put(("log", f"{'✅' if ok else '❌'} {os.path.basename(src)} -> {dst}: {msg}"))
            self.ui_queue.put(
                ("single_done", (ok, out_dir, "Thành công" if ok else "Không thành công", f"{msg}\nĐường dẫn: {dst}"))
            )

        threading.Thread(target=worker, daemon=True).start()

    def _start_protect_single(self):
        if self.is_busy:
            return
        src = self.ps_file_var.get().strip()
        out_dir = self.ps_dest_var.get().strip()
        new_name = self.ps_name_var.get().strip()
        password = self.ps_pw_var.get()
        ext = self.ps_ext_var.get()
        enc_method = ENCRYPTION_METHODS.get(self.ps_enc_var.get(), pymupdf.PDF_ENCRYPT_AES_256)

        if not src or not os.path.isfile(src):
            messagebox.showerror("Lỗi", "Vui lòng chọn file PDF hợp lệ.")
            return
        if not password:
            messagebox.showerror("Thiếu mật khẩu", "Vui lòng nhập mật khẩu để khóa file.")
            return
        if not out_dir:
            out_dir = os.path.dirname(src)
            self.ps_dest_var.set(out_dir)

        stem = os.path.splitext(new_name)[0] if new_name else os.path.splitext(os.path.basename(src))[0]
        dst = os.path.join(out_dir, f"{stem}{ext}")

        self._set_busy(True)
        self.progress_bar.set(0.3)
        self.status_label.configure(text=f"Đang khóa {os.path.basename(src)}...")

        def worker():
            status, msg = protect_pdf_file(src, dst, password=password, encryption_method=enc_method)
            ok = status == "ok"
            self.ui_queue.put(("log", f"{'✅' if ok else '❌'} {os.path.basename(src)} -> {dst}: {msg}"))
            self.ui_queue.put(
                ("single_done", (ok, out_dir, "Thành công" if ok else "Không thành công", f"{msg}\nĐường dẫn: {dst}"))
            )

        threading.Thread(target=worker, daemon=True).start()

    def _on_close(self):
        self.cancel_event.set()
        self._save_settings()
        try:
            self.root.quit()
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    root = ctk.CTk()
    PDFPasswordToolApp(root)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        try:
            if root.winfo_exists():
                root.destroy()
        except Exception:
            pass
    sys.exit(0)


if __name__ == "__main__":
    main()
