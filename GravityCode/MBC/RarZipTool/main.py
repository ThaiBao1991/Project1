"""Entry point for RarZipTool with smart dependency bootstrapping and clean exit."""

import importlib
import importlib.metadata
import os
import shutil
import site
import subprocess
import sys
import tkinter as tk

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

REQUIRED_PACKAGES = {
    "customtkinter": "customtkinter>=5.2.0",
}

OPTIONAL_PACKAGES = {
    "pyzipper": "pyzipper>=0.3.6",
    "py7zr": "py7zr>=0.20.0",
    "tkinterdnd2": "tkinterdnd2>=0.3.0",
}

PACKAGE_CONFLICTS: dict[str, list[str]] = {}
FALLBACK_PACKAGES: dict[str, tuple[str, str]] = {}

EXIT_MISSING_LIB_DIALOG = 2


def _pip_base_name(pip_spec: str) -> str:
    for sep in ("==", ">=", "<=", "~=", "!=", ">", "<", "["):
        if sep in pip_spec:
            pip_spec = pip_spec.split(sep, 1)[0]
    return pip_spec.strip()


def _quote_pip_spec(spec: str) -> str:
    """Wrap pip spec in double quotes so '>' is never treated as shell redirection."""
    if any(ch in spec for ch in '<>=!~ []"'):
        return f'"{spec}"'
    return spec


def _can_import_requirement(module_name: str) -> bool:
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


def _refresh_import_paths(in_venv: bool) -> None:
    if not in_venv:
        try:
            user_site = site.getusersitepackages()
            if user_site and os.path.isdir(user_site) and user_site not in sys.path:
                sys.path.append(user_site)
        except Exception:
            pass
    importlib.invalidate_caches()


def _show_manual_install_dialog(missing_packages: list[str], error_detail: str = "") -> None:
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    user_flag = "" if in_venv else "--user "
    quoted_pkgs = " ".join(_quote_pip_spec(p) for p in missing_packages)
    cmd = f"python -m pip install {user_flag}{quoted_pkgs}"
    try:
        root = tk.Tk()
        root.withdraw()
        err_win = tk.Toplevel(root)
        err_win.title("RarZipTool - Thiếu Thư Viện")
        err_win.geometry("640x360")

        def close_dialog() -> None:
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
            text="Ứng dụng thiếu thư viện bắt buộc và không thể tự cài đặt.",
            fg="red",
            font=("Arial", 11, "bold"),
        ).pack(pady=(12, 4))

        if error_detail:
            tk.Label(
                err_win,
                text=f"Chi tiết: {str(error_detail)[:220]}",
                fg="#555555",
                font=("Arial", 9),
                wraplength=600,
                justify="left",
            ).pack(pady=(0, 6))

        tk.Label(
            err_win,
            text="Vui lòng copy lệnh dưới đây và dán vào Terminal/CMD:",
            font=("Arial", 10),
        ).pack(pady=4)

        txt = tk.Text(err_win, height=4, width=72, font=("Consolas", 10))
        txt.pack(pady=8, padx=12)
        txt.insert(tk.END, cmd)
        txt.config(state="disabled")

        btn_frame = tk.Frame(err_win)
        btn_frame.pack(pady=10)

        copy_status = tk.Label(err_win, text="", fg="green", font=("Arial", 9))
        copy_status.pack()

        def copy_cmd() -> None:
            err_win.clipboard_clear()
            err_win.clipboard_append(cmd)
            err_win.update()
            copy_status.config(text="Đã sao chép lệnh vào clipboard!")

        tk.Button(btn_frame, text="Sao chép lệnh", command=copy_cmd, width=15).pack(side=tk.LEFT, padx=8)
        tk.Button(btn_frame, text="Thoát ứng dụng", command=close_dialog, width=15).pack(side=tk.LEFT, padx=8)

        root.mainloop()
    except tk.TclError:
        print(f"[!] Không thể tự cài thư viện ({error_detail}). Chạy thủ công: {cmd}", file=sys.stderr)


def check_and_install_packages() -> None:
    """Install required packages (strict) and optional packages (best-effort)."""
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    pip_base_cmd = [sys.executable, "-m", "pip", "install"]
    if not in_venv:
        pip_base_cmd.append("--user")

    missing_required = [
        (mod, spec) for mod, spec in REQUIRED_PACKAGES.items() if not _can_import_requirement(mod)
    ]
    if missing_required:
        missing_specs = [spec for _, spec in missing_required]
        print(f"[*] Đang tự động cài thư viện bắt buộc: {', '.join(missing_specs)}")
        try:
            subprocess.check_call(pip_base_cmd + missing_specs)
            _refresh_import_paths(in_venv)
            still_missing = [spec for mod, spec in missing_required if not _can_import_requirement(mod)]
            if still_missing:
                raise ImportError(f"Không thể import sau khi cài: {', '.join(still_missing)}")
        except Exception as exc:
            _show_manual_install_dialog(missing_specs, str(exc))
            sys.exit(EXIT_MISSING_LIB_DIALOG)

    missing_optional = [
        (mod, spec) for mod, spec in OPTIONAL_PACKAGES.items() if not _can_import_requirement(mod)
    ]
    if missing_optional:
        opt_specs = [spec for _, spec in missing_optional]
        print(f"[*] Đang thử cài thư viện mở rộng (tùy chọn): {', '.join(opt_specs)}")
        try:
            subprocess.run(pip_base_cmd + opt_specs, check=False)
            _refresh_import_paths(in_venv)
        except Exception as exc:
            print(f"[!] Bỏ qua thư viện tùy chọn ({exc}); lõi ZIP + tar.exe vẫn hoạt động bình thường.")


check_and_install_packages()

import app_ui  # noqa: E402


def main() -> None:
    initial_files = [os.path.abspath(arg) for arg in sys.argv[1:] if os.path.isfile(arg)]
    root = app_ui.create_root_window()
    app = app_ui.RarZipToolApp(root, initial_files=initial_files)

    try:
        root.mainloop()
    except KeyboardInterrupt:
        app.on_close()
    finally:
        try:
            if root.winfo_exists():
                root.destroy()
        except Exception:
            pass
    sys.exit(0)


if __name__ == "__main__":
    main()
