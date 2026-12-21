"""PathPickerFrame (with per-module folder memory, Recent Folders & DnD) and OutputOptionsBar."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import filedialog
from typing import Callable

import customtkinter as ctk

from app.config import ConfigManager
from app.core.pdf_utils import SUPPORTED_PDF_VERSIONS
from app.i18n import I18n
from app.ui.widgets.dnd_helper import enable_file_drop


class PathPickerFrame(ctk.CTkFrame):
    """Unified file/folder selector remembering last directory per module + recent folders menu."""

    def __init__(
        self,
        master,
        config: ConfigManager,
        i18n: I18n,
        module_key: str,
        mode: str = "folder",  # "folder" | "file_save" | "file_open"
        dir_kind: str = "output",  # "input" | "output"
        label_key: str = "common.output_dir",
        default_filename: str = "output.pdf",
        filetypes: list[tuple[str, str]] | None = None,
        allow_same_as_source: bool = False,
        on_change: Callable[[str], None] | None = None,
    ) -> None:
        super().__init__(master, fg_color="transparent")
        self.config_mgr = config
        self.i18n = i18n
        self.module_key = module_key
        self.mode = mode
        self.dir_kind = dir_kind
        self.label_key = label_key
        self.default_filename = default_filename
        self.filetypes = filetypes or [("PDF Files", "*.pdf"), ("All Files", "*.*")]
        self.allow_same_as_source = allow_same_as_source
        self.on_change = on_change

        self.path_var = tk.StringVar()
        self.same_mode_var = tk.StringVar(value="choose")  # "same" | "choose"
        self._source_path_getter: Callable[[], str] | None = None

        self.rb_same = None
        self.rb_choose = None

        if self.allow_same_as_source:
            self.grid_columnconfigure(0, weight=1)
            hdr = ctk.CTkFrame(self, fg_color="transparent")
            hdr.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 3))
            self.lbl = ctk.CTkLabel(hdr, text=self.i18n.t(self.label_key), anchor="w")
            self.lbl.pack(side="left", padx=(0, 14))
            self.rb_same = ctk.CTkRadioButton(
                hdr,
                text=self.i18n.t("common.same_as_source"),
                variable=self.same_mode_var,
                value="same",
                command=self._on_same_mode_changed,
            )
            self.rb_same.pack(side="left", padx=(0, 14))
            choose_key = "common.choose_file" if mode == "file_save" else "common.choose_folder"
            self.rb_choose = ctk.CTkRadioButton(
                hdr,
                text=self.i18n.t(choose_key),
                variable=self.same_mode_var,
                value="choose",
                command=self._on_same_mode_changed,
            )
            self.rb_choose.pack(side="left")

            self.entry = ctk.CTkEntry(self, textvariable=self.path_var)
            self.entry.grid(row=1, column=0, sticky="ew", padx=(0, 6), pady=2)
            col_recent, col_browse, row_btns = 1, 2, 1
        else:
            self.grid_columnconfigure(1, weight=1)
            self.lbl = ctk.CTkLabel(self, text=self.i18n.t(self.label_key), anchor="w")
            self.lbl.grid(row=0, column=0, sticky="w", padx=(0, 8), pady=2)
            self.entry = ctk.CTkEntry(self, textvariable=self.path_var)
            self.entry.grid(row=0, column=1, sticky="ew", padx=(0, 6), pady=2)
            col_recent, col_browse, row_btns = 2, 3, 0

        self.btn_recent = ctk.CTkButton(
            self,
            text="🕒",
            width=36,
            fg_color=("gray78", "gray28"),
            text_color=("gray10", "gray95"),
            hover_color=("gray68", "gray36"),
            command=self._show_recent_menu,
        )
        self.btn_recent.grid(row=row_btns, column=col_recent, padx=(0, 6), pady=2)

        self.btn_browse = ctk.CTkButton(
            self,
            text=self.i18n.t("common.browse"),
            width=92,
            command=self._browse,
        )
        self.btn_browse.grid(row=row_btns, column=col_browse, pady=2)

        if self.mode == "file_open":
            enable_file_drop(self.entry, self._on_drop_paths)
        elif self.mode == "folder":
            enable_file_drop(self.entry, self._on_drop_folder)

        self._tooltip_win: tk.Toplevel | None = None
        self._hover_job: str | None = None

        self.path_var.trace_add("write", self._on_path_var_write)
        self.entry.bind("<Enter>", self._on_entry_enter)
        self.entry.bind("<Leave>", lambda _e: self._hide_path_tooltip())
        self._init_default_path()

    def _on_path_var_write(self, *_args) -> None:
        self._scroll_entry_to_end()
        if self.on_change:
            self.on_change(self.path_var.get())

    def _scroll_entry_to_end(self) -> None:
        def _do() -> None:
            try:
                inner = getattr(self.entry, "_entry", self.entry)
                inner.xview_moveto(1.0)
            except Exception:
                pass
        try:
            self.after_idle(_do)
        except Exception:
            pass

    def _on_entry_enter(self, event) -> None:
        txt = self.path_var.get().strip()
        if not txt:
            return
        xr, yr = event.x_root, event.y_root
        self._hover_job = self.after(350, lambda t=txt, x=xr, y=yr: self._show_path_tooltip(t, x, y))

    def _show_path_tooltip(self, txt: str, x_root: int, y_root: int) -> None:
        self._hover_job = None
        try:
            win = tk.Toplevel(self.winfo_toplevel())
            win.overrideredirect(True)
            win.attributes("-topmost", True)
            tk.Label(
                win,
                text=txt,
                bg="#111827",
                fg="#f8fafc",
                font=("Segoe UI", 9),
                padx=8,
                pady=4,
                relief="solid",
                bd=1,
            ).pack()
            win.geometry(f"+{x_root + 8}+{y_root + 20}")
            self._tooltip_win = win
        except Exception:
            pass

    def _hide_path_tooltip(self) -> None:
        if self._hover_job:
            try:
                self.after_cancel(self._hover_job)
            except Exception:
                pass
            self._hover_job = None
        if self._tooltip_win is not None:
            try:
                self._tooltip_win.destroy()
            except Exception:
                pass
            self._tooltip_win = None

    def _on_drop_paths(self, paths: list[str]) -> None:
        for p in paths:
            if os.path.isfile(p):
                self.set_path(os.path.normpath(p), record_dir=True)
                break

    def _on_drop_folder(self, paths: list[str]) -> None:
        for p in paths:
            if os.path.isdir(p):
                self.set_path(os.path.normpath(p), record_dir=True)
                break
            if os.path.isfile(p):
                self.set_path(os.path.dirname(os.path.abspath(p)), record_dir=True)
                break

    def _init_default_path(self) -> None:
        saved_dir = self.config_mgr.get_module_dir(self.module_key, self.dir_kind)
        if not saved_dir or not os.path.isdir(saved_dir):
            return
        if self.mode == "folder":
            self.path_var.set(saved_dir)
        elif self.mode == "file_save" and not self.path_var.get().strip():
            self.path_var.set(os.path.join(saved_dir, self.default_filename))

    def bind_source_getter(self, getter: Callable[[], str]) -> None:
        self._source_path_getter = getter

    def _on_same_mode_changed(self) -> None:
        is_same = self.same_mode_var.get() == "same"
        state = "disabled" if is_same else "normal"
        self.entry.configure(state=state)
        self.btn_browse.configure(state=state)
        self.btn_recent.configure(state=state)
        if self.on_change:
            self.on_change(self.get_effective_path())

    def set_same_mode(self, same: bool) -> None:
        if not self.allow_same_as_source:
            return
        self.same_mode_var.set("same" if same else "choose")
        self._on_same_mode_changed()

    def is_same_as_source(self) -> bool:
        return self.allow_same_as_source and self.same_mode_var.get() == "same"

    def set_path(self, path: str, record_dir: bool = False) -> None:
        self.path_var.set(path)
        if record_dir and path:
            self.config_mgr.set_module_dir(self.module_key, path, self.dir_kind)

    def suggest_output_for_source(self, src_path: str) -> None:
        if not src_path:
            return
        src_dir = os.path.dirname(os.path.abspath(src_path))
        if self.mode == "folder":
            if not self.path_var.get().strip():
                self.path_var.set(src_dir)
        elif self.mode == "file_save":
            cur = self.path_var.get().strip()
            if not cur or os.path.basename(cur) == self.default_filename:
                target_dir = self.config_mgr.get_module_dir(self.module_key, self.dir_kind)
                if not os.path.isdir(target_dir):
                    target_dir = src_dir
                self.path_var.set(os.path.join(target_dir, self.default_filename))

    def get_effective_path(self) -> str:
        if self.is_same_as_source() and self._source_path_getter:
            src = (self._source_path_getter() or "").strip()
            if src:
                return src if self.mode == "file_save" else os.path.dirname(os.path.abspath(src))
        return self.path_var.get().strip()

    def _browse(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, self.dir_kind)
        cur = self.path_var.get().strip()
        if cur:
            cur_dir = cur if os.path.isdir(cur) else os.path.dirname(cur)
            if cur_dir and os.path.isdir(cur_dir):
                init_dir = cur_dir

        if self.mode == "folder":
            chosen = filedialog.askdirectory(initialdir=init_dir, title=self.i18n.t(self.label_key))
            if chosen:
                norm = os.path.normpath(chosen)
                self.path_var.set(norm)
                self.config_mgr.set_module_dir(self.module_key, norm, self.dir_kind)
        elif self.mode == "file_save":
            init_file = os.path.basename(cur) if cur else self.default_filename
            chosen = filedialog.asksaveasfilename(
                initialdir=init_dir,
                initialfile=init_file,
                defaultextension=".pdf",
                filetypes=self.filetypes,
                title=self.i18n.t(self.label_key),
            )
            if chosen:
                norm = os.path.normpath(chosen)
                self.path_var.set(norm)
                self.config_mgr.set_module_dir(self.module_key, norm, self.dir_kind)
        else:
            chosen = filedialog.askopenfilename(
                initialdir=init_dir,
                filetypes=self.filetypes,
                title=self.i18n.t(self.label_key),
            )
            if chosen:
                norm = os.path.normpath(chosen)
                self.path_var.set(norm)
                self.config_mgr.set_module_dir(self.module_key, norm, self.dir_kind)

    def _show_recent_menu(self) -> None:
        menu = tk.Menu(self, tearoff=0)
        recent = self.config_mgr.get_recent_folders()
        if not recent:
            menu.add_command(label=self.i18n.t("common.no_recent"), state="disabled")
        else:
            for folder in recent:
                menu.add_command(label=folder, command=lambda f=folder: self._apply_recent_folder(f))
        try:
            x = self.btn_recent.winfo_rootx()
            y = self.btn_recent.winfo_rooty() + self.btn_recent.winfo_height()
            menu.tk_popup(x, y)
        finally:
            menu.grab_release()

    def _apply_recent_folder(self, folder: str) -> None:
        if self.mode == "folder":
            self.path_var.set(folder)
            self.config_mgr.set_module_dir(self.module_key, folder, self.dir_kind)
        elif self.mode == "file_save":
            cur_name = os.path.basename(self.path_var.get().strip()) or self.default_filename
            target = os.path.join(folder, cur_name)
            self.path_var.set(target)
            self.config_mgr.set_module_dir(self.module_key, folder, self.dir_kind)
        else:
            chosen = filedialog.askopenfilename(initialdir=folder, filetypes=self.filetypes)
            if chosen:
                self.path_var.set(os.path.normpath(chosen))
                self.config_mgr.set_module_dir(self.module_key, chosen, self.dir_kind)

    def refresh_i18n(self) -> None:
        self.lbl.configure(text=self.i18n.t(self.label_key))
        self.btn_browse.configure(text=self.i18n.t("common.browse"))
        if self.rb_same is not None:
            self.rb_same.configure(text=self.i18n.t("common.same_as_source"))
        if self.rb_choose is not None:
            choose_key = "common.choose_file" if self.mode == "file_save" else "common.choose_folder"
            self.rb_choose.configure(text=self.i18n.t(choose_key))


class OutputOptionsBar(ctk.CTkFrame):
    """Standard PDFsam output options: Overwrite, Compress (>=1.5), and PDF Version."""

    def __init__(
        self,
        master,
        i18n: I18n,
        show_compress: bool = True,
        show_version: bool = True,
    ) -> None:
        super().__init__(master, fg_color="transparent")
        self.i18n = i18n
        self.show_compress = show_compress
        self.show_version = show_version

        self.overwrite_var = tk.BooleanVar(value=False)
        self.compressed_var = tk.BooleanVar(value=True)
        self.version_var = tk.StringVar(value=self._default_label())

        self.chk_overwrite = ctk.CTkCheckBox(
            self,
            text=self.i18n.t("common.overwrite"),
            variable=self.overwrite_var,
        )
        self.chk_overwrite.pack(side="left", padx=(0, 14))

        self.chk_compressed = None
        if self.show_compress:
            self.chk_compressed = ctk.CTkCheckBox(
                self,
                text=self.i18n.t("common.compressed"),
                variable=self.compressed_var,
                command=self._on_compress_toggled,
            )
            self.chk_compressed.pack(side="left", padx=(0, 14))

        self.lbl_ver = None
        self.cmb_ver = None
        if self.show_version:
            self.lbl_ver = ctk.CTkLabel(self, text=self.i18n.t("common.pdf_version"))
            self.lbl_ver.pack(side="left", padx=(0, 6))
            values = [self._default_label()] + [v for v in SUPPORTED_PDF_VERSIONS if v != "default"]
            self.cmb_ver = ctk.CTkOptionMenu(
                self,
                values=values,
                variable=self.version_var,
                width=104,
                command=self._on_version_changed,
            )
            self.cmb_ver.pack(side="left")

    def _default_label(self) -> str:
        return self.i18n.t("common.default")

    def _on_compress_toggled(self) -> None:
        if self.compressed_var.get():
            ver = self.get_pdf_version()
            if ver in ("1.2", "1.3", "1.4"):
                self.version_var.set("1.5")

    def _on_version_changed(self, chosen: str) -> None:
        if chosen in ("1.2", "1.3", "1.4") and self.compressed_var.get():
            self.compressed_var.set(False)

    def get_overwrite(self) -> bool:
        return bool(self.overwrite_var.get())

    def get_compressed(self) -> bool:
        return bool(self.compressed_var.get()) if self.show_compress else True

    def get_pdf_version(self) -> str:
        val = self.version_var.get().strip()
        if val in (self.i18n.t("common.default"), "Mặc định", "Default", ""):
            return "default"
        return val

    def get_state(self) -> dict:
        return {
            "overwrite": self.get_overwrite(),
            "compressed": self.get_compressed(),
            "pdf_version": self.get_pdf_version(),
        }

    def set_state(self, data: dict) -> None:
        if "overwrite" in data:
            self.overwrite_var.set(bool(data["overwrite"]))
        if "compressed" in data:
            self.compressed_var.set(bool(data["compressed"]))
        if "pdf_version" in data:
            ver = str(data["pdf_version"] or "default")
            self.version_var.set(self._default_label() if ver == "default" else ver)

    def refresh_i18n(self) -> None:
        cur_ver = self.get_pdf_version()
        self.chk_overwrite.configure(text=self.i18n.t("common.overwrite"))
        if self.chk_compressed is not None:
            self.chk_compressed.configure(text=self.i18n.t("common.compressed"))
        if self.lbl_ver is not None and self.cmb_ver is not None:
            self.lbl_ver.configure(text=self.i18n.t("common.pdf_version"))
            values = [self._default_label()] + [v for v in SUPPORTED_PDF_VERSIONS if v != "default"]
            self.cmb_ver.configure(values=values)
            self.version_var.set(self._default_label() if cur_ver == "default" else cur_ver)
