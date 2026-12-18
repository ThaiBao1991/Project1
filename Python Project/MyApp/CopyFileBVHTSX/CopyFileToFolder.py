from __future__ import annotations

import importlib
import importlib.metadata
import os
import queue
import shutil
import site
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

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
PACKAGE_CONFLICTS: dict[str, list[str]] = {}
FALLBACK_PACKAGES: dict[str, tuple[str, str]] = {}
EXIT_MISSING_LIB_DIALOG = 2


def _pip_base_name(pip_spec: str) -> str:
    for sep in ("==", ">=", "<=", "~=", "!=", ">", "<", "["):
        if sep in pip_spec:
            pip_spec = pip_spec.split(sep, 1)[0]
    return pip_spec.strip()


def _quote_pip_spec(spec: str) -> str:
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
            if user_site and os.path.isdir(user_site):
                if user_site not in sys.path:
                    sys.path.append(user_site)
                site.addsitedir(user_site)
        except Exception:
            pass
    importlib.invalidate_caches()


def _collect_site_dirs() -> list[str]:
    dirs: list[str] = []
    try:
        user_site = site.getusersitepackages()
        if user_site:
            dirs.append(user_site)
    except Exception:
        pass
    try:
        dirs.extend(site.getsitepackages())
    except Exception:
        pass
    for p in sys.path:
        if p and os.path.basename(p).lower() == "site-packages":
            dirs.append(p)
    seen: set[str] = set()
    result: list[str] = []
    for d in dirs:
        norm = os.path.normcase(os.path.abspath(d))
        if norm not in seen and os.path.isdir(d):
            seen.add(norm)
            result.append(d)
    return result


def _heal_windows_package_conflict(module_name: str, pip_spec: str) -> bool:
    if sys.platform != "win32":
        return False
    top_pkg = module_name.split(".")[0]
    conflict_pkgs = list(PACKAGE_CONFLICTS.get(top_pkg, []))
    target_base = _pip_base_name(pip_spec)

    found_conflicts: list[str] = []
    for pkg in conflict_pkgs:
        try:
            importlib.metadata.distribution(pkg)
            found_conflicts.append(pkg)
        except importlib.metadata.PackageNotFoundError:
            pass

    wrong_case_dirs: list[str] = []
    for sp in _collect_site_dirs():
        try:
            for entry in os.listdir(sp):
                full_path = os.path.join(sp, entry)
                if os.path.isdir(full_path) and entry.lower() == top_pkg.lower() and entry != top_pkg:
                    wrong_case_dirs.append(full_path)
        except OSError:
            pass

    if not found_conflicts and not wrong_case_dirs:
        return False

    to_uninstall: list[str] = []
    for pkg in found_conflicts + [target_base]:
        if pkg not in to_uninstall:
            try:
                importlib.metadata.distribution(pkg)
                to_uninstall.append(pkg)
            except importlib.metadata.PackageNotFoundError:
                pass

    if to_uninstall:
        subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", *to_uninstall], check=False)

    for bad_dir in wrong_case_dirs:
        if os.path.exists(bad_dir):
            shutil.rmtree(bad_dir, ignore_errors=True)

    importlib.invalidate_caches()
    return True


def _show_manual_install_dialog(missing_packages: list[str], error_detail: Exception | str = "") -> None:
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    user_flag = "" if in_venv else "--user "
    quoted_pkgs = " ".join(_quote_pip_spec(p) for p in missing_packages)
    cmd = f"python -m pip install {user_flag}{quoted_pkgs}"
    try:
        root = tk.Tk()
        root.withdraw()
        err_win = tk.Toplevel(root)
        err_win.title("Lỗi Thiếu Thư Viện")
        err_win.geometry("640x360")

        def close_dialog() -> None:
            for fn in (root.quit, root.destroy):
                try:
                    fn()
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
            text="Vui lòng copy lệnh dưới đây (đã bọc ngoặc kép) và dán vào Terminal/CMD:",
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

        def copy_cmd() -> None:
            err_win.clipboard_clear()
            err_win.clipboard_append(cmd)
            err_win.update()
            copy_status.config(text="Đã sao chép lệnh vào clipboard!")

        tk.Button(btn_frame, text="Sao chép lệnh", command=copy_cmd, width=16).pack(side=tk.LEFT, padx=8)
        tk.Button(btn_frame, text="Thoát ứng dụng", command=close_dialog, width=16).pack(side=tk.LEFT, padx=8)
        root.mainloop()
    except tk.TclError:
        print(f"[!] Khong the tu cai dat thu vien ({error_detail}). Chay thu cong: {cmd}", file=sys.stderr)


def check_and_install_packages() -> None:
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
    print(f"[*] Dang tu dong cai dat thu vien con thieu: {', '.join(missing_specs)}")
    try:
        for mod, pip_spec in missing_items:
            _heal_windows_package_conflict(mod, pip_spec)

        subprocess.check_call(pip_base_cmd + missing_specs)
        _refresh_import_paths(in_venv)

        still_missing: list[str] = []
        for mod, pip_spec in missing_items:
            if _can_import_requirement(mod):
                continue
            fallback = FALLBACK_PACKAGES.get(mod)
            if fallback:
                fb_mod, fb_pip = fallback
                try:
                    subprocess.check_call(pip_base_cmd + [fb_pip])
                    _refresh_import_paths(in_venv)
                    importlib.import_module(fb_mod)
                    continue
                except Exception:
                    pass
            still_missing.append(pip_spec)

        if still_missing:
            raise ImportError(f"Đã chạy pip nhưng vẫn không thể import: {', '.join(still_missing)}")
        print("[*] Cai dat thu vien thanh cong!")
    except Exception as exc:
        _show_manual_install_dialog(missing_specs, exc)
        sys.exit(EXIT_MISSING_LIB_DIALOG)


check_and_install_packages()

import customtkinter as ctk  # noqa: E402

from copy_engine import (  # noqa: E402
    LOG_FILE_NAME,
    PRESETS_FILE_NAME,
    Copier,
    CopyMode,
    PresetManager,
    format_bytes,
    format_eta,
    parse_exclude_patterns,
    win_long_path,
)

APP_TITLE = "Copy Thư Mục Pro — Gia Tăng & Đa Luồng"
MAX_UI_LOG_LINES = 1500
MAX_LOG_BATCH_PER_TICK = 200
NO_PRESET_LABEL = "-- Chọn Preset đã lưu --"

# Catppuccin Mocha Dark Palette
C = {
    "bg": "#1e1e2e",
    "surface": "#181825",
    "card": "#262637",
    "card2": "#313244",
    "border": "#45475a",
    "text": "#cdd6f4",
    "subtext": "#a6adc8",
    "accent": "#89b4fa",
    "accent_hover": "#74c7ec",
    "green": "#a6e3a1",
    "green_dark": "#264033",
    "yellow": "#f9e2af",
    "red": "#f38ba8",
    "red_dark": "#452431",
    "peach": "#fab387",
    "teal": "#94e2d5",
}


class PresetNameDialog(ctk.CTkToplevel):
    """Hộp thoại nhập tên Preset theo giao diện Dark Mode."""

    def __init__(self, master: ctk.CTk, default_name: str = ""):
        super().__init__(master)
        self.title("Lưu Preset đồng bộ")
        self.geometry("420x175")
        self.resizable(False, False)
        self.configure(fg_color=C["bg"])
        self.transient(master)
        self.grab_set()

        self.result: str | None = None
        self.name_var = tk.StringVar(value=default_name)

        frame = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=12, border_width=1, border_color=C["border"])
        frame.pack(fill="both", expand=True, padx=14, pady=14)

        ctk.CTkLabel(
            frame,
            text="Nhập tên Preset (VD: BVHTSX, TaiLieu_VDM):",
            font=("Segoe UI", 13, "bold"),
            text_color=C["text"],
        ).pack(anchor="w", padx=14, pady=(14, 6))

        self.entry = ctk.CTkEntry(
            frame,
            textvariable=self.name_var,
            height=34,
            fg_color=C["surface"],
            border_color=C["border"],
            text_color=C["text"],
            font=("Segoe UI", 12),
        )
        self.entry.pack(fill="x", padx=14, pady=(0, 12))
        self.entry.focus_set()
        self.entry.icursor("end")

        btns = ctk.CTkFrame(frame, fg_color="transparent")
        btns.pack(fill="x", padx=14, pady=(0, 12))

        ctk.CTkButton(
            btns,
            text="Lưu Preset",
            width=110,
            height=32,
            fg_color=C["accent"],
            hover_color=C["accent_hover"],
            text_color="#11111b",
            font=("Segoe UI", 12, "bold"),
            command=self._confirm,
        ).pack(side="right", padx=(8, 0))

        ctk.CTkButton(
            btns,
            text="Hủy",
            width=90,
            height=32,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["text"],
            command=self._cancel,
        ).pack(side="right")

        self.bind("<Return>", lambda _e: self._confirm())
        self.bind("<Escape>", lambda _e: self._cancel())
        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self.wait_window(self)

    def _confirm(self) -> None:
        val = self.name_var.get().strip()
        if not val:
            messagebox.showwarning("Thiếu tên", "Vui lòng nhập tên Preset.", parent=self)
            return
        self.result = val
        self.destroy()

    def _cancel(self) -> None:
        self.result = None
        self.destroy()


class CopyApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1060x740")
        self.minsize(900, 620)
        self.configure(fg_color=C["bg"])

        self.app_dir = Path(__file__).resolve().parent
        self.preset_mgr = PresetManager(self.app_dir / PRESETS_FILE_NAME)

        self.preset_var = tk.StringVar(value=NO_PRESET_LABEL)
        self.last_run_var = tk.StringVar(value="Lần chạy cuối: chưa có")
        self.src_var = tk.StringVar()
        self.dst_var = tk.StringVar()
        self.mode_var = tk.StringVar(value=CopyMode.NEW_OR_CHANGED_BY_STAT)
        default_workers = min(8, max(4, os.cpu_count() or 4))
        self.workers_var = tk.StringVar(value=str(default_workers))
        self.exclude_junk_var = tk.BooleanVar(value=True)
        self.exclude_custom_var = tk.StringVar()
        self.errors_only_log_var = tk.BooleanVar(value=False)

        self.kpi_copied_var = tk.StringVar(value="0")
        self.kpi_copied_sub_var = tk.StringVar(value="0 B")
        self.kpi_skipped_var = tk.StringVar(value="0")
        self.kpi_skipped_sub_var = tk.StringVar(value="Lọc rác: 0")
        self.kpi_errors_var = tk.StringVar(value="0")
        self.kpi_speed_var = tk.StringVar(value="-- MB/s")
        self.kpi_eta_var = tk.StringVar(value="ETA: --")
        self.status_var = tk.StringVar(value="Sẵn sàng. Chọn nguồn & đích hoặc chọn Preset để bắt đầu.")

        self.event_queue: queue.Queue[tuple[str, object]] = queue.Queue()
        self.stop_event = threading.Event()
        self.worker: threading.Thread | None = None
        self.copier: Copier | None = None
        self.is_running = False
        self.is_closing = False
        self.failed_items: list[tuple[str, str]] = []
        self._active_run_preset = ""
        self._poll_after_id: str | None = None

        self._build_ui()
        self._load_initial_state()
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self._poll_after_id = self.after(80, self._poll_events)

    def _build_ui(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)

        # ── 1. Header & Preset Bar ───────────────────────────────────────────
        preset_card = ctk.CTkFrame(
            self, fg_color=C["card"], corner_radius=12, border_width=1, border_color=C["border"]
        )
        preset_card.grid(row=0, column=0, sticky="ew", padx=14, pady=(12, 8))
        preset_card.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            preset_card,
            text="⚡ Preset Job:",
            font=("Segoe UI", 13, "bold"),
            text_color=C["yellow"],
        ).grid(row=0, column=0, padx=(14, 8), pady=10, sticky="w")

        self.cmb_preset = ctk.CTkComboBox(
            preset_card,
            variable=self.preset_var,
            values=[NO_PRESET_LABEL],
            state="readonly",
            height=32,
            fg_color=C["surface"],
            border_color=C["border"],
            button_color=C["card2"],
            button_hover_color=C["border"],
            dropdown_fg_color=C["card"],
            dropdown_hover_color=C["card2"],
            dropdown_text_color=C["text"],
            text_color=C["text"],
            font=("Segoe UI", 12),
            command=self._on_preset_selected,
        )
        self.cmb_preset.grid(row=0, column=1, padx=(0, 8), pady=10, sticky="ew")

        ctk.CTkButton(
            preset_card,
            text="💾 Lưu Preset",
            width=110,
            height=32,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["text"],
            font=("Segoe UI", 12),
            command=self._save_preset,
        ).grid(row=0, column=2, padx=(0, 6), pady=10)

        ctk.CTkButton(
            preset_card,
            text="🗑 Xóa Preset",
            width=105,
            height=32,
            fg_color=C["red_dark"],
            hover_color="#5e2d40",
            text_color=C["red"],
            font=("Segoe UI", 12),
            command=self._delete_preset,
        ).grid(row=0, column=3, padx=(0, 12), pady=10)

        self.lbl_last_run = ctk.CTkLabel(
            preset_card,
            textvariable=self.last_run_var,
            font=("Segoe UI", 11),
            text_color=C["subtext"],
        )
        self.lbl_last_run.grid(row=0, column=4, padx=(0, 14), pady=10, sticky="e")

        # ── 2. Paths & Options Card ──────────────────────────────────────────
        cfg_card = ctk.CTkFrame(
            self, fg_color=C["card"], corner_radius=12, border_width=1, border_color=C["border"]
        )
        cfg_card.grid(row=1, column=0, sticky="ew", padx=14, pady=(0, 8))
        cfg_card.grid_columnconfigure(1, weight=1)

        # Row 0: Source
        ctk.CTkLabel(
            cfg_card, text="Thư mục nguồn:", font=("Segoe UI", 12, "bold"), text_color=C["text"]
        ).grid(row=0, column=0, padx=(14, 8), pady=(12, 6), sticky="w")
        self.ent_src = ctk.CTkEntry(
            cfg_card,
            textvariable=self.src_var,
            height=34,
            fg_color=C["surface"],
            border_color=C["border"],
            text_color=C["text"],
            placeholder_text=r"VD: \\server\share\BAN VE HO TRO SX",
            font=("Segoe UI", 12),
        )
        self.ent_src.grid(row=0, column=1, columnspan=2, padx=(0, 8), pady=(12, 6), sticky="ew")
        ctk.CTkButton(
            cfg_card,
            text="📁 Chọn...",
            width=100,
            height=34,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["text"],
            command=self._pick_src,
        ).grid(row=0, column=3, padx=(0, 14), pady=(12, 6), sticky="ew")

        # Row 1: Destination
        ctk.CTkLabel(
            cfg_card, text="Thư mục đích:", font=("Segoe UI", 12, "bold"), text_color=C["text"]
        ).grid(row=1, column=0, padx=(14, 8), pady=6, sticky="w")
        self.ent_dst = ctk.CTkEntry(
            cfg_card,
            textvariable=self.dst_var,
            height=34,
            fg_color=C["surface"],
            border_color=C["border"],
            text_color=C["text"],
            placeholder_text=r"VD: D:\BVHTSX",
            font=("Segoe UI", 12),
        )
        self.ent_dst.grid(row=1, column=1, padx=(0, 8), pady=6, sticky="ew")
        ctk.CTkButton(
            cfg_card,
            text="📁 Chọn...",
            width=100,
            height=34,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["text"],
            command=self._pick_dst,
        ).grid(row=1, column=2, padx=(0, 6), pady=6)
        ctk.CTkButton(
            cfg_card,
            text="↗ Mở đích",
            width=100,
            height=34,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["teal"],
            command=self._open_dst,
        ).grid(row=1, column=3, padx=(0, 14), pady=6)

        # Row 2: Mode + Workers + Filter options
        opt_row = ctk.CTkFrame(cfg_card, fg_color="transparent")
        opt_row.grid(row=2, column=0, columnspan=4, sticky="ew", padx=14, pady=(6, 4))
        opt_row.grid_columnconfigure(1, weight=1)
        opt_row.grid_columnconfigure(5, weight=1)

        ctk.CTkLabel(opt_row, text="Chế độ:", font=("Segoe UI", 12, "bold"), text_color=C["text"]).grid(
            row=0, column=0, padx=(0, 8), sticky="w"
        )
        self.cmb_mode = ctk.CTkComboBox(
            opt_row,
            variable=self.mode_var,
            values=CopyMode.ALL,
            state="readonly",
            width=265,
            height=32,
            fg_color=C["surface"],
            border_color=C["border"],
            button_color=C["card2"],
            dropdown_fg_color=C["card"],
            dropdown_hover_color=C["card2"],
            dropdown_text_color=C["text"],
            text_color=C["text"],
            font=("Segoe UI", 12),
        )
        self.cmb_mode.grid(row=0, column=1, padx=(0, 14), sticky="w")

        ctk.CTkLabel(opt_row, text="Số luồng:", font=("Segoe UI", 12, "bold"), text_color=C["text"]).grid(
            row=0, column=2, padx=(0, 6), sticky="w"
        )
        worker_box = ctk.CTkFrame(opt_row, fg_color="transparent")
        worker_box.grid(row=0, column=3, padx=(0, 16), sticky="w")
        ctk.CTkButton(
            worker_box,
            text="-",
            width=28,
            height=30,
            fg_color=C["card2"],
            hover_color=C["border"],
            command=lambda: self._adjust_workers(-1),
        ).pack(side="left")
        self.ent_workers = ctk.CTkEntry(
            worker_box,
            textvariable=self.workers_var,
            width=48,
            height=30,
            justify="center",
            fg_color=C["surface"],
            border_color=C["border"],
            text_color=C["text"],
        )
        self.ent_workers.pack(side="left", padx=4)
        ctk.CTkButton(
            worker_box,
            text="+",
            width=28,
            height=30,
            fg_color=C["card2"],
            hover_color=C["border"],
            command=lambda: self._adjust_workers(1),
        ).pack(side="left")

        ctk.CTkLabel(opt_row, text="Loại trừ thêm:", font=("Segoe UI", 12), text_color=C["subtext"]).grid(
            row=0, column=4, padx=(0, 6), sticky="w"
        )
        self.ent_exclude_custom = ctk.CTkEntry(
            opt_row,
            textvariable=self.exclude_custom_var,
            height=30,
            fg_color=C["surface"],
            border_color=C["border"],
            text_color=C["text"],
            placeholder_text="VD: *.bak, *.lnk, temp_*",
            font=("Segoe UI", 11),
        )
        self.ent_exclude_custom.grid(row=0, column=5, sticky="ew")

        # Row 3: Checkboxes
        chk_row = ctk.CTkFrame(cfg_card, fg_color="transparent")
        chk_row.grid(row=3, column=0, columnspan=4, sticky="ew", padx=14, pady=(4, 10))

        self.chk_junk = ctk.CTkCheckBox(
            chk_row,
            text="Bỏ qua file rác (~$*, *.tmp, Thumbs.db, desktop.ini)",
            variable=self.exclude_junk_var,
            font=("Segoe UI", 12),
            text_color=C["text"],
            fg_color=C["accent"],
            hover_color=C["accent_hover"],
            border_color=C["border"],
        )
        self.chk_junk.pack(side="left", padx=(0, 24))

        self.chk_err_only = ctk.CTkCheckBox(
            chk_row,
            text="Chỉ log lỗi/tóm tắt lên màn hình (tối đa tốc độ khi chạy hàng chục nghìn file)",
            variable=self.errors_only_log_var,
            font=("Segoe UI", 12),
            text_color=C["text"],
            fg_color=C["accent"],
            hover_color=C["accent_hover"],
            border_color=C["border"],
        )
        self.chk_err_only.pack(side="left")

        # ── 3. Action Buttons & KPI Cards ────────────────────────────────────
        action_bar = ctk.CTkFrame(self, fg_color="transparent")
        action_bar.grid(row=2, column=0, sticky="ew", padx=14, pady=(0, 8))

        self.btn_dry_run = ctk.CTkButton(
            action_bar,
            text="🔍 Quét thử (Dry-run)",
            width=165,
            height=36,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["yellow"],
            font=("Segoe UI", 12, "bold"),
            command=self._on_dry_run,
        )
        self.btn_dry_run.pack(side="left", padx=(0, 8))

        self.btn_start = ctk.CTkButton(
            action_bar,
            text="🚀 Bắt đầu Copy",
            width=155,
            height=36,
            fg_color=C["accent"],
            hover_color=C["accent_hover"],
            text_color="#11111b",
            font=("Segoe UI", 12, "bold"),
            command=self._on_start,
        )
        self.btn_start.pack(side="left", padx=(0, 8))

        self.btn_stop = ctk.CTkButton(
            action_bar,
            text="⏹ Dừng an toàn",
            width=145,
            height=36,
            fg_color=C["red_dark"],
            hover_color="#612c3f",
            text_color=C["red"],
            font=("Segoe UI", 12, "bold"),
            state="disabled",
            command=self._on_stop,
        )
        self.btn_stop.pack(side="left", padx=(0, 8))

        self.btn_retry_errors = ctk.CTkButton(
            action_bar,
            text="🔁 Thử lại file lỗi (0)",
            width=170,
            height=36,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["peach"],
            font=("Segoe UI", 12, "bold"),
            state="disabled",
            command=self._on_retry_errors,
        )
        self.btn_retry_errors.pack(side="left", padx=(0, 8))

        self.btn_open_log = ctk.CTkButton(
            action_bar,
            text="📄 Mở copy_log.txt",
            width=150,
            height=36,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["text"],
            font=("Segoe UI", 12),
            command=self._open_log_file,
        )
        self.btn_open_log.pack(side="right")

        # KPI Cards + Progress
        kpi_wrap = ctk.CTkFrame(self, fg_color="transparent")
        kpi_wrap.grid(row=3, column=0, sticky="ew", padx=14, pady=(0, 8))
        for i in range(4):
            kpi_wrap.grid_columnconfigure(i, weight=1)

        self._make_kpi_card(kpi_wrap, 0, "Đã copy", self.kpi_copied_var, C["green"], self.kpi_copied_sub_var)
        self._make_kpi_card(kpi_wrap, 1, "Bỏ qua (không đổi)", self.kpi_skipped_var, C["accent"], self.kpi_skipped_sub_var)
        self._make_kpi_card(kpi_wrap, 2, "Lỗi", self.kpi_errors_var, C["red"])
        self._make_kpi_card(kpi_wrap, 3, "Tốc độ & ETA", self.kpi_speed_var, C["teal"], self.kpi_eta_var)

        prog_frame = ctk.CTkFrame(kpi_wrap, fg_color=C["card"], corner_radius=10, border_width=1, border_color=C["border"])
        prog_frame.grid(row=1, column=0, columnspan=4, sticky="ew", pady=(8, 0))
        prog_frame.grid_columnconfigure(0, weight=1)

        self.pb = ctk.CTkProgressBar(
            prog_frame,
            height=12,
            corner_radius=6,
            fg_color=C["surface"],
            progress_color=C["accent"],
        )
        self.pb.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        self.pb.set(0)

        self.lbl_status = ctk.CTkLabel(
            prog_frame,
            textvariable=self.status_var,
            font=("Segoe UI", 11),
            text_color=C["subtext"],
            anchor="w",
        )
        self.lbl_status.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 8))

        # ── 4. Tabview (Log + Error Table, C-Engine Widgets) ─────────────────
        self.tabview = ctk.CTkTabview(
            self,
            fg_color=C["card"],
            segmented_button_fg_color=C["surface"],
            segmented_button_selected_color=C["accent"],
            segmented_button_selected_hover_color=C["accent_hover"],
            segmented_button_unselected_color=C["surface"],
            segmented_button_unselected_hover_color=C["card2"],
            text_color=C["text"],
            corner_radius=12,
            border_width=1,
            border_color=C["border"],
        )
        self.tabview.grid(row=4, column=0, sticky="nsew", padx=14, pady=(0, 12))

        tab_log = self.tabview.add("📋 Nhật ký hoạt động")
        tab_err = self.tabview.add("⚠️ Danh sách lỗi (0)")

        self._build_log_tab(tab_log)
        self._build_error_tab(tab_err)

    def _make_kpi_card(
        self,
        parent: ctk.CTkFrame,
        col: int,
        title: str,
        value_var: tk.StringVar,
        color: str,
        sub_var: tk.StringVar | None = None,
    ) -> None:
        padx = (0, 6) if col < 3 else (0, 0)
        card = ctk.CTkFrame(
            parent, fg_color=C["card"], corner_radius=10, border_width=1, border_color=C["border"]
        )
        card.grid(row=0, column=col, sticky="nsew", padx=padx)

        ctk.CTkLabel(card, text=title, font=("Segoe UI", 11), text_color=C["subtext"]).pack(
            anchor="w", padx=12, pady=(8, 0)
        )
        ctk.CTkLabel(card, textvariable=value_var, font=("Segoe UI", 20, "bold"), text_color=color).pack(
            anchor="w", padx=12, pady=(0, 2 if sub_var else 8)
        )
        if sub_var is not None:
            ctk.CTkLabel(card, textvariable=sub_var, font=("Segoe UI", 11), text_color=C["subtext"]).pack(
                anchor="w", padx=12, pady=(0, 8)
            )

    def _build_log_tab(self, parent: ctk.CTkFrame) -> None:
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_rowconfigure(1, weight=1)

        top = ctk.CTkFrame(parent, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", padx=6, pady=(2, 6))
        ctk.CTkLabel(
            top,
            text=f"Hiển thị tối đa {MAX_UI_LOG_LINES:,} dòng gần nhất (toàn bộ chi tiết lưu trong copy_log.txt)",
            font=("Segoe UI", 11),
            text_color=C["subtext"],
        ).pack(side="left")
        ctk.CTkButton(
            top,
            text="Xóa màn hình log",
            width=125,
            height=26,
            fg_color=C["card2"],
            hover_color=C["border"],
            text_color=C["text"],
            font=("Segoe UI", 11),
            command=self._clear_log_ui,
        ).pack(side="right")

        box = tk.Frame(parent, bg=C["surface"], highlightthickness=1, highlightbackground=C["border"])
        box.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 6))
        box.grid_columnconfigure(0, weight=1)
        box.grid_rowconfigure(0, weight=1)

        sb = ttk.Scrollbar(box, orient="vertical")
        sb.grid(row=0, column=1, sticky="ns")

        self.txt_log = tk.Text(
            box,
            bg=C["surface"],
            fg=C["text"],
            insertbackground=C["text"],
            selectbackground=C["card2"],
            font=("Consolas", 10),
            wrap="word",
            borderwidth=0,
            highlightthickness=0,
            yscrollcommand=sb.set,
            state="disabled",
        )
        self.txt_log.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)
        sb.config(command=self.txt_log.yview)

    def _build_error_tab(self, parent: ctk.CTkFrame) -> None:
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_rowconfigure(1, weight=1)

        top = ctk.CTkFrame(parent, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", padx=6, pady=(2, 6))
        ctk.CTkLabel(
            top,
            text="Double-click vào một dòng để mở thư mục chứa file nguồn (nếu tồn tại).",
            font=("Segoe UI", 11),
            text_color=C["subtext"],
        ).pack(side="left")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(
            "Dark.Treeview",
            background=C["surface"],
            foreground=C["text"],
            fieldbackground=C["surface"],
            rowheight=26,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=C["card2"],
            foreground=C["text"],
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map("Dark.Treeview", background=[("selected", "#3b4261")], foreground=[("selected", C["yellow"])])

        box = tk.Frame(parent, bg=C["surface"], highlightthickness=1, highlightbackground=C["border"])
        box.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 6))
        box.grid_columnconfigure(0, weight=1)
        box.grid_rowconfigure(0, weight=1)

        ysb = ttk.Scrollbar(box, orient="vertical")
        xsb = ttk.Scrollbar(box, orient="horizontal")
        self.err_tree = ttk.Treeview(
            box,
            style="Dark.Treeview",
            columns=("stt", "rel", "err"),
            show="headings",
            yscrollcommand=ysb.set,
            xscrollcommand=xsb.set,
        )
        ysb.config(command=self.err_tree.yview)
        xsb.config(command=self.err_tree.xview)

        self.err_tree.heading("stt", text="STT")
        self.err_tree.heading("rel", text="Đường dẫn tương đối")
        self.err_tree.heading("err", text="Lý do lỗi")

        self.err_tree.column("stt", width=60, minwidth=50, stretch=False, anchor="center")
        self.err_tree.column("rel", width=420, minwidth=220, stretch=True)
        self.err_tree.column("err", width=460, minwidth=240, stretch=True)

        self.err_tree.grid(row=0, column=0, sticky="nsew")
        ysb.grid(row=0, column=1, sticky="ns")
        xsb.grid(row=1, column=0, sticky="ew")
        self.err_tree.bind("<Double-1>", self._on_error_row_double_click)

    def _refresh_preset_dropdown(self, select_name: str | None = None) -> None:
        names = [NO_PRESET_LABEL] + self.preset_mgr.get_names()
        self.cmb_preset.configure(values=names)
        if select_name and select_name in names:
            self.preset_var.set(select_name)
        elif self.preset_var.get() not in names:
            self.preset_var.set(NO_PRESET_LABEL)

    def _load_initial_state(self) -> None:
        self._refresh_preset_dropdown()
        last = self.preset_mgr.data.get("last_used") or {}
        p_name = last.get("preset_name", "")
        if p_name and self.preset_mgr.get_preset(p_name):
            self.preset_var.set(p_name)
            self._apply_config_dict(self.preset_mgr.get_preset(p_name) or {})
        elif last:
            self._apply_config_dict(last)

    def _apply_config_dict(self, cfg: dict) -> None:
        self.src_var.set(cfg.get("src", ""))
        self.dst_var.set(cfg.get("dst", ""))
        mode = cfg.get("mode", CopyMode.NEW_OR_CHANGED_BY_STAT)
        self.mode_var.set(mode if mode in CopyMode.ALL else CopyMode.NEW_OR_CHANGED_BY_STAT)
        workers = cfg.get("workers", min(8, max(4, os.cpu_count() or 4)))
        self.workers_var.set(str(max(1, min(64, int(workers)))))
        self.exclude_junk_var.set(bool(cfg.get("exclude_junk", True)))
        self.exclude_custom_var.set(cfg.get("exclude_patterns", ""))
        self.errors_only_log_var.set(bool(cfg.get("errors_only_log", False)))

        last_run = cfg.get("last_run", "")
        last_summary = cfg.get("last_summary", "")
        if last_run:
            txt = f"Lần chạy cuối: {last_run}" + (f" ({last_summary})" if last_summary else "")
            self.last_run_var.set(txt)
        else:
            self.last_run_var.set("Lần chạy cuối: chưa có")

    def _collect_current_config(self) -> dict:
        preset_name = self.preset_var.get()
        if preset_name == NO_PRESET_LABEL:
            preset_name = ""
        return {
            "preset_name": preset_name,
            "src": self.src_var.get().strip(),
            "dst": self.dst_var.get().strip(),
            "mode": self.mode_var.get(),
            "workers": self._get_workers(),
            "exclude_junk": bool(self.exclude_junk_var.get()),
            "exclude_patterns": self.exclude_custom_var.get().strip(),
            "errors_only_log": bool(self.errors_only_log_var.get()),
        }

    def _get_workers(self) -> int:
        try:
            val = int(self.workers_var.get().strip())
        except Exception:
            val = min(8, max(4, os.cpu_count() or 4))
        val = max(1, min(64, val))
        self.workers_var.set(str(val))
        return val

    def _adjust_workers(self, delta: int) -> None:
        if self.is_running:
            return
        cur = self._get_workers()
        self.workers_var.set(str(max(1, min(32, cur + delta))))

    def _on_preset_selected(self, selected: str) -> None:
        if self.is_running:
            return
        if selected == NO_PRESET_LABEL:
            self.last_run_var.set("Lần chạy cuối: chưa có")
            return
        cfg = self.preset_mgr.get_preset(selected)
        if cfg:
            self._apply_config_dict(cfg)

    def _save_preset(self) -> None:
        cur = self.preset_var.get()
        default_name = cur if cur != NO_PRESET_LABEL else (Path(self.dst_var.get().strip()).name if self.dst_var.get().strip() else "")
        dlg = PresetNameDialog(self, default_name=default_name)
        if not dlg.result:
            return
        name = dlg.result
        cfg = self._collect_current_config()
        old = self.preset_mgr.get_preset(name) or {}
        cfg["last_run"] = old.get("last_run", "")
        cfg["last_summary"] = old.get("last_summary", "")
        self.preset_mgr.upsert_preset(name, cfg)
        self._refresh_preset_dropdown(select_name=name)
        self.status_var.set(f"Đã lưu Preset '{name}'.")

    def _delete_preset(self) -> None:
        name = self.preset_var.get()
        if name == NO_PRESET_LABEL:
            messagebox.showinfo("Thông báo", "Chưa chọn Preset để xóa.")
            return
        if not messagebox.askyesno("Xác nhận", f"Xóa Preset '{name}'?"):
            return
        if self.preset_mgr.delete_preset(name):
            self._refresh_preset_dropdown(select_name=NO_PRESET_LABEL)
            self.last_run_var.set("Lần chạy cuối: chưa có")
            self.status_var.set(f"Đã xóa Preset '{name}'.")

    def _pick_src(self) -> None:
        d = filedialog.askdirectory(title="Chọn thư mục nguồn")
        if d:
            self.src_var.set(d)

    def _pick_dst(self) -> None:
        d = filedialog.askdirectory(title="Chọn thư mục đích")
        if d:
            self.dst_var.set(d)

    def _open_dst(self) -> None:
        dst = self.dst_var.get().strip()
        if not dst or not os.path.isdir(win_long_path(dst)):
            messagebox.showwarning("Chưa có thư mục", "Thư mục đích chưa tồn tại hoặc chưa được chọn.")
            return
        try:
            os.startfile(dst)
        except Exception as exc:
            messagebox.showerror("Lỗi", f"Không thể mở thư mục:\n{exc}")

    def _open_log_file(self) -> None:
        dst = self.dst_var.get().strip()
        if not dst:
            messagebox.showwarning("Chưa chọn đích", "Vui lòng chọn thư mục đích để mở copy_log.txt.")
            return
        log_path = Path(dst) / LOG_FILE_NAME
        if not os.path.exists(win_long_path(log_path)):
            messagebox.showinfo("Chưa có log", f"Chưa tìm thấy file:\n{log_path}")
            return
        try:
            os.startfile(str(log_path))
        except Exception as exc:
            messagebox.showerror("Lỗi", f"Không thể mở file log:\n{exc}")

    def _on_error_row_double_click(self, _event: tk.Event) -> None:
        sel = self.err_tree.selection()
        if not sel:
            return
        vals = self.err_tree.item(sel[0], "values")
        if len(vals) < 2:
            return
        rel = vals[1]
        src = self.src_var.get().strip()
        if not src:
            return
        target = Path(src) / rel
        folder = target.parent if target.parent.exists() else Path(src)
        if os.path.isdir(win_long_path(folder)):
            try:
                os.startfile(str(folder))
            except Exception:
                pass

    def _clear_log_ui(self) -> None:
        self.txt_log.configure(state="normal")
        self.txt_log.delete("1.0", "end")
        self.txt_log.configure(state="disabled")

    def _append_log_batch(self, lines: list[str]) -> None:
        if not lines:
            return
        self.txt_log.configure(state="normal")
        self.txt_log.insert("end", "\n".join(lines) + "\n")
        total_lines = int(self.txt_log.index("end-1c").split(".")[0])
        if total_lines > MAX_UI_LOG_LINES:
            self.txt_log.delete("1.0", f"{total_lines - MAX_UI_LOG_LINES + 1}.0")
        self.txt_log.see("end")
        self.txt_log.configure(state="disabled")

    def _reset_error_view(self) -> None:
        self.failed_items.clear()
        for item in self.err_tree.get_children():
            self.err_tree.delete(item)
        self._update_error_badge()

    def _update_error_badge(self) -> None:
        cnt = len(self.failed_items)
        self.btn_retry_errors.configure(
            text=f"🔁 Thử lại file lỗi ({cnt})",
            state=("normal" if (cnt > 0 and not self.is_running) else "disabled"),
        )
        # Cập nhật tên tab thứ 2 nếu tìm thấy trên Tabview
        try:
            for btn_key, btn in self.tabview._segmented_button._buttons_dict.items():
                if btn_key.startswith("⚠️"):
                    btn.configure(text=f"⚠️ Danh sách lỗi ({cnt})")
                    break
        except Exception:
            pass

    def _validate_paths(self, require_dst: bool = True) -> tuple[Path, Path] | None:
        src_str = self.src_var.get().strip()
        dst_str = self.dst_var.get().strip()
        if not src_str:
            messagebox.showerror("Lỗi", "Vui lòng chọn thư mục nguồn.")
            return None
        src = Path(src_str)
        if not os.path.isdir(win_long_path(src)):
            messagebox.showerror("Lỗi", "Thư mục nguồn không tồn tại hoặc không hợp lệ.")
            return None

        if not dst_str:
            if require_dst:
                messagebox.showerror("Lỗi", "Vui lòng chọn thư mục đích.")
                return None
            dst = src.parent / "__dry_run_tmp__"
            return src, dst

        dst = Path(dst_str)
        try:
            src_resolved = os.path.normcase(os.path.abspath(str(src)))
            dst_resolved = os.path.normcase(os.path.abspath(str(dst)))
            if dst_resolved == src_resolved or dst_resolved.startswith(src_resolved + os.sep):
                messagebox.showerror("Lỗi", "Thư mục đích không được trùng hoặc nằm bên trong thư mục nguồn.")
                return None
        except Exception:
            pass
        return src, dst

    def _set_running_ui(self, running: bool) -> None:
        self.is_running = running
        state = "disabled" if running else "normal"
        self.btn_dry_run.configure(state=state)
        self.btn_start.configure(state=state)
        self.btn_stop.configure(state=("normal" if running else "disabled"))
        self.cmb_preset.configure(state=("disabled" if running else "readonly"))
        self.cmb_mode.configure(state=("disabled" if running else "readonly"))
        self._update_error_badge()

    def _launch_job(self, dry_run: bool = False, retry_only: bool = False) -> None:
        if self.is_running:
            return
        paths = self._validate_paths(require_dst=not dry_run)
        if paths is None:
            return
        src, dst = paths

        only_rels: set[str] | None = None
        if retry_only:
            only_rels = {rel for rel, _ in self.failed_items if rel and rel != "."}
            if not only_rels:
                messagebox.showinfo("Không có file lỗi", "Không có đường dẫn file cụ thể nào để thử lại.")
                return

        cfg = self._collect_current_config()
        self.preset_mgr.update_last_used(cfg)
        self._active_run_preset = cfg["preset_name"]

        # Drain stale events if any
        while not self.event_queue.empty():
            try:
                self.event_queue.get_nowait()
            except queue.Empty:
                break

        self.stop_event.clear()
        self._clear_log_ui()
        self._reset_error_view()
        self.kpi_copied_var.set("0")
        self.kpi_copied_sub_var.set("0 B")
        self.kpi_skipped_var.set("0")
        self.kpi_skipped_sub_var.set("Lọc rác: 0")
        self.kpi_errors_var.set("0")
        self.kpi_speed_var.set("-- MB/s")
        self.kpi_eta_var.set("ETA: --")
        self.pb.configure(mode="indeterminate")
        self.pb.start()
        self.status_var.set("Đang khởi tạo quét thư mục nguồn...")
        self._set_running_ui(True)

        exclude_patterns = parse_exclude_patterns(cfg["exclude_junk"], cfg["exclude_patterns"])
        self.copier = Copier(
            src=src,
            dst=dst,
            mode=cfg["mode"],
            workers=cfg["workers"],
            event_cb=lambda k, p: self.event_queue.put((k, p)),
            stop_event=self.stop_event,
            exclude_patterns=exclude_patterns,
            errors_only_log=cfg["errors_only_log"],
        )

        def target() -> None:
            if dry_run:
                self.copier.dry_run(only_rel_paths=only_rels)
            else:
                self.copier.run(only_rel_paths=only_rels)

        self.worker = threading.Thread(target=target, daemon=True)
        self.worker.start()

    def _on_dry_run(self) -> None:
        self._launch_job(dry_run=True)

    def _on_start(self) -> None:
        self._launch_job(dry_run=False)

    def _on_retry_errors(self) -> None:
        self._launch_job(dry_run=False, retry_only=True)

    def _on_stop(self) -> None:
        if not self.is_running:
            return
        if messagebox.askyesno("Xác nhận", "Dừng an toàn phiên hiện tại và lưu tiến độ?"):
            self.stop_event.set()
            self.status_var.set("Đang dừng an toàn và lưu copy_state.json...")
            self.btn_stop.configure(state="disabled")

    def _poll_events(self) -> None:
        if self.is_closing:
            return

        log_batch: list[str] = []
        processed = 0
        try:
            while processed < MAX_LOG_BATCH_PER_TICK * 2:
                kind, payload = self.event_queue.get_nowait()
                processed += 1
                if kind == "log":
                    log_batch.append(str(payload))
                    if len(log_batch) >= MAX_LOG_BATCH_PER_TICK:
                        self._append_log_batch(log_batch)
                        log_batch.clear()
                elif kind == "phase":
                    self._handle_phase(payload)
                elif kind == "scan_progress":
                    self._handle_scan_progress(payload)
                elif kind == "progress":
                    self._handle_progress(payload)
                elif kind == "error":
                    self._handle_error(payload)
                elif kind == "done":
                    self._handle_done(payload)
        except queue.Empty:
            pass

        if log_batch:
            self._append_log_batch(log_batch)

        if not self.is_closing:
            self._poll_after_id = self.after(90, self._poll_events)

    def _handle_phase(self, data: dict) -> None:
        phase = data.get("phase")
        if phase == "scanning":
            self.pb.configure(mode="indeterminate")
            self.pb.start()
            self.status_var.set("Đang quét thư mục nguồn...")
        elif phase == "dirs":
            total_dirs = data.get("total_dirs", 0)
            self.status_var.set(f"Đang chuẩn bị {total_dirs:,} thư mục đích...")
        elif phase == "copying":
            self.pb.stop()
            self.pb.configure(mode="determinate")
            self.pb.set(0)

    def _handle_scan_progress(self, data: dict) -> None:
        dirs = data.get("dirs", 0)
        files = data.get("files", 0)
        to_copy = data.get("to_copy", 0)
        skipped = data.get("skipped", 0)
        excluded = data.get("excluded", 0)
        bytes_total = data.get("bytes_total", 0)
        self.kpi_skipped_var.set(f"{skipped:,}")
        self.kpi_skipped_sub_var.set(f"Lọc rác: {excluded:,}")
        self.status_var.set(
            f"Đang quét: {dirs:,} thư mục, {files:,} file | Cần copy: {to_copy:,} ({format_bytes(bytes_total)})"
        )

    def _handle_progress(self, data: dict) -> None:
        done = data.get("done", 0)
        total = max(1, data.get("total", 1))
        copied = data.get("copied", 0)
        skipped = data.get("skipped", 0)
        excluded = data.get("excluded", 0)
        errors = data.get("errors", 0)
        bytes_done = data.get("bytes_done", 0)
        bytes_total = data.get("bytes_total", 0)
        speed_bps = data.get("speed_bps", 0.0)
        eta_sec = data.get("eta_sec")
        cur_file = data.get("current_file", "")

        ratio = min(1.0, max(0.0, (bytes_done / bytes_total) if bytes_total > 0 else (done / total)))
        self.pb.set(ratio)

        self.kpi_copied_var.set(f"{copied:,}")
        self.kpi_copied_sub_var.set(f"{format_bytes(bytes_done)} / {format_bytes(bytes_total)}")
        self.kpi_skipped_var.set(f"{skipped:,}")
        self.kpi_skipped_sub_var.set(f"Lọc rác: {excluded:,}")
        self.kpi_errors_var.set(f"{errors:,}")
        self.kpi_speed_var.set(f"{format_bytes(speed_bps)}/s" if speed_bps > 0 else "-- MB/s")
        self.kpi_eta_var.set(f"ETA: {format_eta(eta_sec)}")

        pct = ratio * 100.0
        short_file = cur_file if len(cur_file) <= 65 else ("..." + cur_file[-62:])
        self.status_var.set(
            f"{done:,} / {total:,} file ({pct:.1f}%) • {format_bytes(bytes_done)} / {format_bytes(bytes_total)} • {short_file}"
        )

    def _handle_error(self, data: dict) -> None:
        rel = str(data.get("rel", ""))
        err = str(data.get("error", ""))
        self.failed_items.append((rel, err))
        idx = len(self.failed_items)
        self.err_tree.insert("", "end", values=(idx, rel, err))
        self.kpi_errors_var.set(f"{idx:,}")
        self._update_error_badge()

    def _handle_done(self, summary: dict) -> None:
        self.pb.stop()
        self.pb.configure(mode="determinate")
        aborted = bool(summary.get("aborted", False))
        dry_run = bool(summary.get("dry_run", False))
        copied = summary.get("copied", 0)
        skipped = summary.get("skipped", 0)
        excluded = summary.get("excluded", 0)
        errors = summary.get("errors", 0)
        bytes_done = summary.get("bytes_done", 0)
        bytes_total = summary.get("bytes_total", 0)
        elapsed = summary.get("elapsed_sec", 0.0)

        self.kpi_copied_var.set(f"{copied:,}")
        self.kpi_copied_sub_var.set(
            f"Cần copy: {summary.get('to_copy', 0):,} ({format_bytes(bytes_total)})"
            if dry_run
            else f"{format_bytes(bytes_done)} / {format_bytes(bytes_total)}"
        )
        self.kpi_skipped_var.set(f"{skipped:,}")
        self.kpi_skipped_sub_var.set(f"Lọc rác: {excluded:,}")
        self.kpi_errors_var.set(f"{errors:,}")
        self.kpi_speed_var.set("-- MB/s")
        self.kpi_eta_var.set(f"Thời gian: {elapsed:.2f}s")

        if dry_run:
            self.pb.set(1.0 if not aborted else 0.0)
            to_copy = summary.get("to_copy", 0)
            self.status_var.set(
                f"Quét thử xong ({elapsed:.2f}s): Cần copy {to_copy:,} file ({format_bytes(bytes_total)}) • Bỏ qua {skipped:,} • Lọc rác {excluded:,}"
            )
        else:
            self.pb.set(1.0 if not aborted else self.pb.get())
            prefix = "Đã dừng an toàn" if aborted else "Hoàn tất"
            self.status_var.set(
                f"{prefix} ({elapsed:.2f}s) • Copied: {copied:,} ({format_bytes(bytes_done)}) • Bỏ qua: {skipped:,} • Lỗi: {errors:,}"
            )
            if self._active_run_preset:
                short_sum = f"Copied {copied:,}, Skip {skipped:,}, Lỗi {errors:,}"
                self.preset_mgr.record_preset_run(self._active_run_preset, short_sum)
                p_cfg = self.preset_mgr.get_preset(self._active_run_preset) or {}
                if p_cfg.get("last_run"):
                    self.last_run_var.set(f"Lần chạy cuối: {p_cfg['last_run']} ({short_sum})")

        self._set_running_ui(False)

    def _cancel_all_after_callbacks(self) -> None:
        if self._poll_after_id is not None:
            try:
                self.after_cancel(self._poll_after_id)
            except Exception:
                pass
            self._poll_after_id = None
        try:
            ids = self.tk.call("after", "info")
            if isinstance(ids, str):
                ids = ids.split()
            for after_id in ids:
                try:
                    self.after_cancel(after_id)
                except Exception:
                    pass
        except Exception:
            pass

    def on_close(self) -> None:
        if self.is_closing:
            return
        if self.worker and self.worker.is_alive():
            if not messagebox.askyesno(
                "Đang chạy",
                "Đang trong quá trình copy. Dừng an toàn và lưu tiến độ trước khi thoát?",
            ):
                return
            self.stop_event.set()
            self.status_var.set("Đang dừng an toàn và lưu tiến độ...")
            self.update_idletasks()
            self.worker.join(timeout=5.0)

        self.is_closing = True
        try:
            self.preset_mgr.update_last_used(self._collect_current_config())
        except Exception:
            pass

        self._cancel_all_after_callbacks()
        try:
            self.quit()
        except Exception:
            pass
        try:
            self.destroy()
        except Exception:
            pass


def main() -> None:
    app: CopyApp | None = None
    try:
        app = CopyApp()
        app.mainloop()
    except KeyboardInterrupt:
        if app is not None:
            app.on_close()
    except tk.TclError:
        pass
    finally:
        if app is not None:
            try:
                if app.winfo_exists():
                    app.destroy()
            except Exception:
                pass
    sys.exit(0)


if __name__ == "__main__":
    main()
