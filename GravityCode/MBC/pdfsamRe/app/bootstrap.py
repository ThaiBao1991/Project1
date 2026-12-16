"""Dependency auto-installer, UTF-8 console setup, and clean startup checks."""

from __future__ import annotations

import importlib
import importlib.util
import os
import site
import subprocess
import sys

EXIT_MISSING_LIB_DIALOG = 2

REQUIRED_PACKAGES: dict[str, str] = {
    "pymupdf": "PyMuPDF>=1.24.0",
    "customtkinter": "customtkinter>=5.2.0",
    "PIL": "Pillow>=10.0.0",
}

OPTIONAL_PACKAGES: dict[str, str] = {
    "tkinterdnd2": "tkinterdnd2>=0.3.0",
}


def configure_utf8_console() -> None:
    """Ensure stdout/stderr handle UTF-8 cleanly on Windows consoles."""
    for stream in (sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _is_venv() -> bool:
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix)


def _refresh_sys_path() -> None:
    try:
        user_site = site.getusersitepackages()
        if user_site and os.path.isdir(user_site) and user_site not in sys.path:
            sys.path.append(user_site)
    except Exception:
        pass
    importlib.invalidate_caches()


def _is_importable(module_name: str) -> bool:
    try:
        return importlib.util.find_spec(module_name) is not None
    except Exception:
        return False


def _pip_install(specs: list[str]) -> tuple[bool, str]:
    cmd = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check"]
    if not _is_venv():
        cmd.append("--user")
    cmd.extend(specs)
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=180,
        )
        if proc.returncode == 0:
            _refresh_sys_path()
            return True, ""
        return False, (proc.stderr or proc.stdout or f"pip exited with {proc.returncode}").strip()
    except Exception as exc:
        return False, str(exc)


def _show_missing_lib_dialog(missing_specs: list[str], error_detail: str) -> None:
    """Display a copyable error dialog when automatic pip install fails."""
    quoted_pkgs = " ".join(f'"{s}"' for s in missing_specs)
    pip_cmd = f'"{sys.executable}" -m pip install {quoted_pkgs}'
    try:
        import tkinter as tk

        root = tk.Tk()
        root.title("PDFsam Py — Missing Dependencies")
        root.geometry("680x340")
        root.minsize(520, 280)

        def _clean_exit() -> None:
            try:
                root.quit()
                root.destroy()
            except Exception:
                pass

        root.protocol("WM_DELETE_WINDOW", _clean_exit)

        tk.Label(
            root,
            text="Không thể tự động cài đặt một số thư viện Python bắt buộc.\n"
                 "Vui lòng sao chép lệnh bên dưới và chạy trong Command Prompt / PowerShell:",
            justify="left",
            padx=14,
            pady=10,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")

        cmd_box = tk.Text(root, height=3, font=("Consolas", 10), wrap="word")
        cmd_box.insert("1.0", pip_cmd)
        cmd_box.pack(fill="x", padx=14, pady=(0, 8))

        def _copy_cmd() -> None:
            root.clipboard_clear()
            root.clipboard_append(pip_cmd)

        btn_frame = tk.Frame(root)
        btn_frame.pack(fill="x", padx=14, pady=(0, 8))
        tk.Button(btn_frame, text="Sao chép lệnh (Copy)", command=_copy_cmd).pack(side="left")
        tk.Button(btn_frame, text="Đóng (Close)", command=_clean_exit).pack(side="right")

        err_box = tk.Text(root, height=8, font=("Consolas", 9), wrap="word", fg="#b00020")
        err_box.insert("1.0", error_detail or "Unknown installation error.")
        err_box.configure(state="disabled")
        err_box.pack(fill="both", expand=True, padx=14, pady=(0, 12))

        root.mainloop()
    except Exception:
        print(f"[ERROR] Missing required packages: {pip_cmd}", file=sys.stderr)
        if error_detail:
            print(error_detail, file=sys.stderr)


def ensure_dependencies(include_optional: bool = True, allow_gui_dialog: bool = True) -> None:
    """Verify required packages are installed, auto-installing missing ones cleanly."""
    missing_req = [
        (mod, spec) for mod, spec in REQUIRED_PACKAGES.items() if not _is_importable(mod)
    ]
    if missing_req:
        specs = [spec for _, spec in missing_req]
        ok, err = _pip_install(specs)
        still_missing = [spec for mod, spec in missing_req if not _is_importable(mod)]
        if not ok or still_missing:
            if allow_gui_dialog:
                _show_missing_lib_dialog(still_missing or specs, err)
                sys.exit(EXIT_MISSING_LIB_DIALOG)
            raise RuntimeError(f"Missing required packages: {still_missing or specs}\n{err}")

    if include_optional:
        missing_opt = [
            spec for mod, spec in OPTIONAL_PACKAGES.items() if not _is_importable(mod)
        ]
        if missing_opt:
            _pip_install(missing_opt)
