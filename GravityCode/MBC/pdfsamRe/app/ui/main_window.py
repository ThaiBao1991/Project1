"""Main Application Window for PDFsam Py."""

from __future__ import annotations

import datetime as _dt
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from typing import Any, Callable

import customtkinter as ctk

from app import APP_NAME, APP_VERSION
from app.config import ConfigManager
from app.core.job_io import load_environment, save_environment
from app.core.worker import BackgroundRunner, TaskContext
from app.i18n import I18n
from app.ui.panels.base_panel import BasePanel
from app.ui.panels.compress_panel import CompressPanel
from app.ui.panels.images_panel import ImagesPanel
from app.ui.panels.info_panel import InfoPanel
from app.ui.panels.merge_panel import MergePanel
from app.ui.panels.metadata_panel import MetadataPanel
from app.ui.panels.mix_panel import MixPanel
from app.ui.panels.rotate_panel import RotatePanel
from app.ui.panels.security_panel import SecurityPanel
from app.ui.panels.settings_panel import SettingsPanel
from app.ui.panels.split_panel import SplitPanel
from app.ui.panels.visual_composer_panel import VisualComposerPanel
from app.ui.panels.visual_reorder_panel import VisualReorderPanel
from app.ui.widgets.dnd_helper import RootWindowBase

try:
    import winsound
except Exception:
    winsound = None

PANEL_REGISTRY: dict[str, type[BasePanel]] = {
    "merge": MergePanel,
    "split": SplitPanel,
    "mix": MixPanel,
    "rotate": RotatePanel,
    "visual_reorder": VisualReorderPanel,
    "visual_composer": VisualComposerPanel,
    "security": SecurityPanel,
    "compress": CompressPanel,
    "images": ImagesPanel,
    "metadata": MetadataPanel,
    "settings": SettingsPanel,
    "info": InfoPanel,
}

NAV_GROUPS: list[tuple[str, list[tuple[str, str]]]] = [
    (
        "nav.core",
        [
            ("merge", "📄 "),
            ("split", "✂️ "),
            ("mix", "🔀 "),
            ("rotate", "↻ "),
            ("visual_reorder", "📑 "),
            ("visual_composer", "🧩 "),
        ],
    ),
    (
        "nav.extras",
        [
            ("security", "🔒 "),
            ("compress", "🗜️ "),
            ("images", "🖼️ "),
            ("metadata", "🏷️ "),
        ],
    ),
    (
        "nav.system",
        [
            ("settings", "⚙️ "),
            ("info", "ℹ️ "),
        ],
    ),
]


class MainWindow(RootWindowBase):
    """Main PDFsam Py GUI shell (single Tk root, thread-safe runner pump, compact default log dock)."""

    MODULE_KEYS: list[str] = list(PANEL_REGISTRY.keys())

    def __init__(self, config: ConfigManager | None = None) -> None:
        super().__init__()
        self.config_mgr = config or ConfigManager()
        self.i18n = I18n(self.config_mgr.get("language", "vi"))
        self.i18n.subscribe(self._on_language_changed)

        ctk.set_default_color_theme("blue")
        self.apply_theme(self.config_mgr.get("theme", "dark"), save_cfg=False)

        self.title(self.i18n.t("app.title"))
        geom = self.config_mgr.get("window_geometry", "1260x820")
        self.geometry(geom)
        self.minsize(980, 660)

        self.runner = BackgroundRunner(use_queue=True)
        self._runner_poll_job: str | None = None
        self.panels: dict[str, BasePanel] = {}
        self._active_module: str | None = None
        self._nav_buttons: dict[str, tuple[ctk.CTkButton, str, str]] = {}
        self._nav_group_labels: list[tuple[ctk.CTkLabel, str]] = []
        self._last_output_file: str = ""
        self._last_output_dir: str = ""
        self._on_task_done_cb: Callable[[Any], None] | None = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._build_topbar()
        self._build_sidebar()
        self._build_workspace()
        self._build_bottom_dock()

        self.protocol("WM_DELETE_WINDOW", self._on_close)

        start_mod = self.config_mgr.get("last_module", "merge")
        if start_mod not in PANEL_REGISTRY:
            start_mod = "merge"
        self.show_module(start_mod)
        self._auto_load_default_env()
        self.log("INFO", f"{APP_NAME} v{APP_VERSION} started.")

    def _build_topbar(self) -> None:
        bar = ctk.CTkFrame(self, height=44, corner_radius=0)
        bar.grid(row=0, column=0, columnspan=2, sticky="ew")
        bar.grid_columnconfigure(1, weight=1)

        brand = ctk.CTkLabel(
            bar,
            text=f"  {APP_NAME}  v{APP_VERSION}",
            font=("Segoe UI", 15, "bold"),
            text_color=("#1f6aa5", "#60a5fa"),
        )
        brand.grid(row=0, column=0, padx=12, pady=6, sticky="w")

        self.lbl_active_mod = ctk.CTkLabel(bar, text="", font=("Segoe UI", 14, "bold"))
        self.lbl_active_mod.grid(row=0, column=1, padx=12, sticky="w")

        right = ctk.CTkFrame(bar, fg_color="transparent")
        right.grid(row=0, column=2, padx=12, pady=6, sticky="e")

        self.btn_load_env = ctk.CTkButton(
            right,
            text=self.i18n.t("top.load_env"),
            width=102,
            height=28,
            fg_color=("gray82", "gray26"),
            text_color=("gray10", "gray95"),
            command=self._load_env_dialog,
        )
        self.btn_load_env.pack(side="left", padx=(0, 6))

        self.btn_save_env = ctk.CTkButton(
            right,
            text=self.i18n.t("top.save_env"),
            width=102,
            height=28,
            fg_color=("gray82", "gray26"),
            text_color=("gray10", "gray95"),
            command=self._save_env_dialog,
        )
        self.btn_save_env.pack(side="left", padx=(0, 10))

        self.btn_theme = ctk.CTkButton(
            right,
            text="🌓",
            width=36,
            height=28,
            fg_color=("gray82", "gray26"),
            text_color=("gray10", "gray95"),
            command=self._toggle_theme_quick,
        )
        self.btn_theme.pack(side="left", padx=(0, 6))

        self.btn_lang = ctk.CTkButton(
            right,
            text=self.i18n.lang.upper(),
            width=44,
            height=28,
            command=self._toggle_lang_quick,
        )
        self.btn_lang.pack(side="left")

    def _build_sidebar(self) -> None:
        sb = ctk.CTkScrollableFrame(self, width=224, corner_radius=0)
        sb.grid(row=1, column=0, rowspan=2, sticky="nsw")

        for grp_key, entries in NAV_GROUPS:
            lbl = ctk.CTkLabel(
                sb,
                text=self.i18n.t(grp_key).upper(),
                font=("Segoe UI", 11, "bold"),
                text_color=("gray42", "gray62"),
                anchor="w",
            )
            lbl.pack(fill="x", padx=12, pady=(10, 3))
            self._nav_group_labels.append((lbl, grp_key))

            for mod_key, icon in entries:
                btn = ctk.CTkButton(
                    sb,
                    text=f"{icon}{self.i18n.t(f'mod.{mod_key}')}",
                    anchor="w",
                    height=33,
                    corner_radius=6,
                    fg_color="transparent",
                    text_color=("gray15", "gray90"),
                    hover_color=("gray82", "gray28"),
                    command=lambda k=mod_key: self.show_module(k),
                )
                btn.pack(fill="x", padx=8, pady=2)
                self._nav_buttons[mod_key] = (btn, mod_key, icon)

    def _build_workspace(self) -> None:
        self.workspace = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.workspace.grid(row=1, column=1, sticky="nsew")
        self.workspace.grid_columnconfigure(0, weight=1)
        self.workspace.grid_rowconfigure(0, weight=1)

    def _build_bottom_dock(self) -> None:
        dock = ctk.CTkFrame(self, corner_radius=0)
        dock.grid(row=2, column=1, sticky="ew")
        dock.grid_columnconfigure(0, weight=1)

        status_row = ctk.CTkFrame(dock, fg_color="transparent")
        status_row.grid(row=0, column=0, sticky="ew", padx=12, pady=(5, 5))
        status_row.grid_columnconfigure(1, weight=1)

        self.lbl_status = ctk.CTkLabel(status_row, text=self.i18n.t("dock.ready"), width=180, anchor="w")
        self.lbl_status.grid(row=0, column=0, padx=(0, 8), sticky="w")

        self.progress_bar = ctk.CTkProgressBar(status_row, height=12)
        self.progress_bar.set(0)
        self.progress_bar.grid(row=0, column=1, sticky="ew", padx=(0, 10))

        self.btn_cancel = ctk.CTkButton(
            status_row,
            text=self.i18n.t("dock.cancel"),
            width=72,
            height=26,
            state="disabled",
            fg_color=("#c94040", "#9b2c2c"),
            command=self._cancel_task,
        )
        self.btn_cancel.grid(row=0, column=2, padx=(0, 6))

        self.btn_open_folder = ctk.CTkButton(
            status_row,
            text=self.i18n.t("dock.open_folder"),
            width=102,
            height=26,
            state="disabled",
            fg_color=("gray78", "gray28"),
            text_color=("gray10", "gray95"),
            command=self._open_last_folder,
        )
        self.btn_open_folder.grid(row=0, column=3, padx=(0, 6))

        self.btn_open_file = ctk.CTkButton(
            status_row,
            text=self.i18n.t("dock.open_file"),
            width=114,
            height=26,
            state="disabled",
            fg_color=("gray78", "gray28"),
            text_color=("gray10", "gray95"),
            command=self._open_last_file,
        )
        self.btn_open_file.grid(row=0, column=4, padx=(0, 6))

        self.btn_toggle_log = ctk.CTkButton(
            status_row,
            text="▼ Log",
            width=64,
            height=26,
            fg_color=("gray78", "gray28"),
            text_color=("gray10", "gray95"),
            command=self._toggle_log_box,
        )
        self.btn_toggle_log.grid(row=0, column=5)

        self.log_container = ctk.CTkFrame(dock, fg_color="transparent")
        self.log_container.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 6))
        self.log_container.grid_columnconfigure(0, weight=1)

        self.log_text = tk.Text(
            self.log_container,
            height=5,
            wrap="word",
            font=("Consolas", 10),
            borderwidth=0,
            highlightthickness=0,
            state="disabled",
        )
        self.log_text.grid(row=0, column=0, sticky="ew")
        self.log_text.tag_configure("INFO", foreground="#8ab4f8")
        self.log_text.tag_configure("SUCCESS", foreground="#34d399")
        self.log_text.tag_configure("WARN", foreground="#fbbf24")
        self.log_text.tag_configure("ERROR", foreground="#f87171")
        self.log_text.tag_configure("DEBUG", foreground="#9ca3af")
        self.log_text.bind("<Button-3>", self._on_log_right_click)

        log_btns = ctk.CTkFrame(self.log_container, fg_color="transparent")
        log_btns.grid(row=0, column=1, sticky="ns", padx=(6, 0))
        self.btn_save_log = ctk.CTkButton(
            log_btns,
            text=self.i18n.t("dock.save_log"),
            width=82,
            height=24,
            fg_color=("gray80", "gray28"),
            text_color=("gray10", "gray95"),
            command=self._save_log_dialog,
        )
        self.btn_save_log.pack(pady=(0, 4))
        self.btn_clear_log = ctk.CTkButton(
            log_btns,
            text=self.i18n.t("dock.clear_log"),
            width=82,
            height=24,
            fg_color=("gray80", "gray28"),
            text_color=("gray10", "gray95"),
            command=self._clear_log,
        )
        self.btn_clear_log.pack()

        # Collapse log pane by default to maximize workspace height (auto-expands on ERROR)
        self._log_visible = False
        self.log_container.grid_remove()
        self._apply_log_colors()

    def _apply_log_colors(self) -> None:
        dark = ctk.get_appearance_mode().lower() == "dark"
        if dark:
            self.log_text.configure(bg="#14171c", fg="#e2e8f0")
            self.log_text.tag_configure("INFO", foreground="#7dd3fc")
            self.log_text.tag_configure("SUCCESS", foreground="#34d399")
            self.log_text.tag_configure("WARN", foreground="#fbbf24")
            self.log_text.tag_configure("ERROR", foreground="#f87171")
        else:
            self.log_text.configure(bg="#f8fafc", fg="#1e293b")
            self.log_text.tag_configure("INFO", foreground="#0369a1")
            self.log_text.tag_configure("SUCCESS", foreground="#047857")
            self.log_text.tag_configure("WARN", foreground="#b45309")
            self.log_text.tag_configure("ERROR", foreground="#b91c1c")

    def show_module(self, module_key: str) -> BasePanel:
        if module_key not in PANEL_REGISTRY:
            module_key = "merge"
        if module_key not in self.panels:
            panel_cls = PANEL_REGISTRY[module_key]
            panel = panel_cls(self.workspace, self)
            panel.grid(row=0, column=0, sticky="nsew")
            self.panels[module_key] = panel

        for key, panel in self.panels.items():
            if key == module_key:
                panel.tkraise()
            else:
                panel.grid_remove()

        self.panels[module_key].grid(row=0, column=0, sticky="nsew")
        self._active_module = module_key
        self.config_mgr.set("last_module", module_key, auto_save=False)
        self.lbl_active_mod.configure(text=self.i18n.t(f"mod.{module_key}"))

        for key, (btn, _, _) in self._nav_buttons.items():
            if key == module_key:
                btn.configure(fg_color=("#3b8ed0", "#1f6aa5"), text_color="#ffffff")
            else:
                btn.configure(fg_color="transparent", text_color=("gray15", "gray90"))
        return self.panels[module_key]

    def run_background_task(
        self,
        task_fn: Callable[[TaskContext], Any],
        on_done: Callable[[Any], None] | None = None,
    ) -> None:
        if self.runner.is_running:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("dock.running"))
            return

        self.progress_bar.set(0)
        self.lbl_status.configure(text=self.i18n.t("dock.running"))
        self.btn_cancel.configure(state="normal")
        self._on_task_done_cb = on_done

        def _on_progress(pct: float, msg: str) -> None:
            self.progress_bar.set(pct / 100.0)
            if msg:
                self.lbl_status.configure(text=msg)

        def _on_complete(res: Any) -> None:
            self.progress_bar.set(1.0)
            self.lbl_status.configure(text=self.i18n.t("dock.done"))
            self.btn_cancel.configure(state="disabled")
            self._play_sound(ok=True)
            if self._on_task_done_cb:
                self._on_task_done_cb(res)

        def _on_error(exc: Exception) -> None:
            self.lbl_status.configure(text=self.i18n.t("dock.error"))
            self.btn_cancel.configure(state="disabled")
            self.log("ERROR", str(exc))
            self._play_sound(ok=False)
            messagebox.showerror(self.i18n.t("common.error"), str(exc))

        def _on_cancelled() -> None:
            self.progress_bar.set(0)
            self.lbl_status.configure(text=self.i18n.t("dock.cancelled"))
            self.btn_cancel.configure(state="disabled")
            self.log("WARN", self.i18n.t("dock.cancelled"))

        started = self.runner.start(
            task_fn,
            on_progress=_on_progress,
            on_log=self.log,
            on_complete=_on_complete,
            on_error=_on_error,
            on_cancelled=_on_cancelled,
        )
        if started and self._runner_poll_job is None:
            self._runner_poll_job = self.after(30, self._poll_runner)

    def _poll_runner(self) -> None:
        self._runner_poll_job = None
        still_active = self.runner.poll_events()
        if still_active:
            self._runner_poll_job = self.after(30, self._poll_runner)

    def _cancel_task(self) -> None:
        self.runner.cancel()

    def set_last_output(self, file_path: str = "", folder_path: str = "") -> None:
        self._last_output_file = file_path or ""
        self._last_output_dir = folder_path or (os.path.dirname(file_path) if file_path else "")
        self.btn_open_folder.configure(
            state="normal" if self._last_output_dir and os.path.isdir(self._last_output_dir) else "disabled"
        )
        self.btn_open_file.configure(
            state="normal" if self._last_output_file and os.path.isfile(self._last_output_file) else "disabled"
        )

    def _open_last_folder(self) -> None:
        if self._last_output_dir and os.path.isdir(self._last_output_dir):
            os.startfile(self._last_output_dir)

    def _open_last_file(self) -> None:
        if self._last_output_file and os.path.isfile(self._last_output_file):
            os.startfile(self._last_output_file)

    def _play_sound(self, ok: bool) -> None:
        if not self.config_mgr.get("play_sound", True) or winsound is None:
            return
        try:
            winsound.MessageBeep(winsound.MB_OK if ok else winsound.MB_ICONHAND)
        except Exception:
            pass

    def log(self, level: str, message: str) -> None:
        levels = {"DEBUG": 10, "INFO": 20, "WARN": 30, "SUCCESS": 25, "ERROR": 40}
        min_lvl = levels.get(str(self.config_mgr.get("log_level", "INFO")).upper(), 20)
        lvl_up = level.upper()
        if levels.get(lvl_up, 20) < min_lvl:
            return

        if lvl_up == "ERROR" and not self._log_visible:
            self._set_log_visible(True)

        ts = _dt.datetime.now().strftime("%H:%M:%S")
        line = f"[{ts}] [{lvl_up}] {message}\n"
        self.log_text.configure(state="normal")
        self.log_text.insert("end", line, lvl_up if lvl_up in levels else "INFO")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _set_log_visible(self, visible: bool) -> None:
        self._log_visible = visible
        if visible:
            self.log_container.grid()
            self.btn_toggle_log.configure(text="▲ Log")
        else:
            self.log_container.grid_remove()
            self.btn_toggle_log.configure(text="▼ Log")

    def _toggle_log_box(self) -> None:
        self._set_log_visible(not self._log_visible)

    def _on_log_right_click(self, event) -> None:
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label=self.i18n.t("log.copy"), command=self._copy_log_selection)
        menu.add_command(label=self.i18n.t("log.select_all"), command=self._select_all_log)
        menu.add_separator()
        menu.add_command(label=self.i18n.t("dock.clear_log"), command=self._clear_log)
        menu.add_command(label=self.i18n.t("dock.save_log"), command=self._save_log_dialog)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _copy_log_selection(self) -> None:
        try:
            txt = self.log_text.get("sel.first", "sel.last")
        except tk.TclError:
            txt = self.log_text.get("1.0", "end")
        if txt:
            self.clipboard_clear()
            self.clipboard_append(txt)

    def _select_all_log(self) -> None:
        self.log_text.configure(state="normal")
        self.log_text.tag_add("sel", "1.0", "end")
        self.log_text.configure(state="disabled")

    def _clear_log(self) -> None:
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")

    def _save_log_dialog(self) -> None:
        path = filedialog.asksaveasfilename(
            initialdir=self.config_mgr.get_module_dir("global", "output"),
            initialfile="pdfsam_log.txt",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
        )
        if not path:
            return
        content = self.log_text.get("1.0", "end")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
        self.log("INFO", f"Log saved -> {path}")

    def update_thumb_workers(self, workers: int) -> None:
        for panel in self.panels.values():
            try:
                panel.set_thumb_workers(workers)
            except Exception:
                pass

    def _toggle_theme_quick(self) -> None:
        cur = ctk.get_appearance_mode().lower()
        nxt = "light" if cur == "dark" else "dark"
        self.apply_theme(nxt, save_cfg=True)

    def apply_theme(self, theme: str, save_cfg: bool = True) -> None:
        mode = theme if theme in ("dark", "light", "system") else "dark"
        ctk.set_appearance_mode(mode)
        if save_cfg:
            self.config_mgr.set("theme", mode)
        if hasattr(self, "log_text"):
            self._apply_log_colors()
        for panel in getattr(self, "panels", {}).values():
            try:
                panel.apply_theme()
                panel.sync_from_config()
            except Exception:
                pass

    def _toggle_lang_quick(self) -> None:
        nxt = "en" if self.i18n.lang == "vi" else "vi"
        self.config_mgr.set("language", nxt)
        self.i18n.set_language(nxt)

    def _on_language_changed(self, _lang: str) -> None:
        self.title(self.i18n.t("app.title"))
        self.btn_lang.configure(text=self.i18n.lang.upper())
        self.btn_load_env.configure(text=self.i18n.t("top.load_env"))
        self.btn_save_env.configure(text=self.i18n.t("top.save_env"))
        self.btn_cancel.configure(text=self.i18n.t("dock.cancel"))
        self.btn_open_folder.configure(text=self.i18n.t("dock.open_folder"))
        self.btn_open_file.configure(text=self.i18n.t("dock.open_file"))
        self.btn_save_log.configure(text=self.i18n.t("dock.save_log"))
        self.btn_clear_log.configure(text=self.i18n.t("dock.clear_log"))
        if not self.runner.is_running:
            self.lbl_status.configure(text=self.i18n.t("dock.ready"))

        for lbl, grp_key in self._nav_group_labels:
            lbl.configure(text=self.i18n.t(grp_key).upper())
        for btn, mod_key, icon in self._nav_buttons.values():
            btn.configure(text=f"{icon}{self.i18n.t(f'mod.{mod_key}')}")
        if self._active_module:
            self.lbl_active_mod.configure(text=self.i18n.t(f"mod.{self._active_module}"))

        for panel in self.panels.values():
            try:
                panel.refresh_i18n()
                panel.sync_from_config()
            except Exception:
                pass

    def _save_env_dialog(self) -> None:
        path = filedialog.asksaveasfilename(
            initialdir=self.config_mgr.get_module_dir("global", "output"),
            initialfile="pdfsam_profile.json",
            defaultextension=".json",
            filetypes=[("JSON Profile", "*.json"), ("PDFsam XML Profile", "*.xml")],
        )
        if not path:
            return
        state = {
            "active_module": self._active_module or "merge",
            "modules": {k: p.export_job_profile() for k, p in self.panels.items()},
        }
        try:
            save_environment(state, path)
            self.log("INFO", f"Environment profile saved -> {path}")
        except Exception as exc:
            messagebox.showerror(self.i18n.t("common.error"), str(exc))

    def _load_env_dialog(self) -> None:
        path = filedialog.askopenfilename(
            initialdir=self.config_mgr.get_module_dir("global", "input"),
            filetypes=[("Profile (JSON / XML)", "*.json *.xml"), ("All Files", "*.*")],
        )
        if path:
            self._apply_environment_file(path)

    def _auto_load_default_env(self) -> None:
        env_path = (self.config_mgr.get("default_environment", "") or "").strip()
        if env_path and os.path.isfile(env_path):
            self._apply_environment_file(env_path)

    def _apply_environment_file(self, path: str) -> None:
        try:
            env = load_environment(path)
            for mod_key, mod_data in (env.get("modules") or {}).items():
                if mod_key in PANEL_REGISTRY and isinstance(mod_data, dict):
                    panel = self.show_module(mod_key)
                    panel.import_job_profile(mod_data)
            active = env.get("active_module")
            if active in PANEL_REGISTRY:
                self.show_module(active)
            self.log("INFO", f"Loaded environment profile: {path}")
        except Exception as exc:
            self.log("ERROR", f"Failed to load environment: {exc}")

    def _on_close(self) -> None:
        if self._runner_poll_job:
            try:
                self.after_cancel(self._runner_poll_job)
            except Exception:
                pass
            self._runner_poll_job = None
        try:
            if self.winfo_state() == "normal":
                self.config_mgr.set("window_geometry", self.geometry(), auto_save=False)
            for panel in self.panels.values():
                panel.save_options()
                panel.shutdown()
            self.config_mgr.save()
        except Exception:
            pass
        try:
            self.quit()
            self.destroy()
        except Exception:
            pass
