"""Visual Page Reorder panel — drag-drop, rotate, delete/undelete, reverse, preview, Same-as-source."""

from __future__ import annotations

import os
from tkinter import filedialog, messagebox, simpledialog
from typing import Any

import customtkinter as ctk

from app.core.pdf_ops import compose_pages
from app.core.pdf_utils import inspect_pdf
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.dnd_helper import enable_file_drop
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.thumbnail_grid import VisualThumbnailGrid


def build_grid_toolbar(
    parent,
    i18n,
    grid: VisualThumbnailGrid,
    allow_duplicate: bool = False,
    two_rows: bool = False,
) -> list[tuple[ctk.CTkButton, str]]:
    """Build a compact shared toolbar for VisualThumbnailGrid actions (zero horizontal overflow)."""
    wrap = ctk.CTkFrame(parent, fg_color="transparent")
    wrap.pack(fill="x", padx=4, pady=(2, 2))
    btns: list[tuple[ctk.CTkButton, str]] = []

    row1 = ctk.CTkFrame(wrap, fg_color="transparent")
    row1.pack(fill="x", pady=(0, 2 if two_rows else 0))
    row2 = ctk.CTkFrame(wrap, fg_color="transparent") if two_rows else row1
    if two_rows:
        row2.pack(fill="x")

    group1 = [
        ("visual.zoom_in", grid.zoom_in, 56),
        ("visual.zoom_out", grid.zoom_out, 54),
        ("visual.preview", grid.preview_selected, 68),
        ("visual.select_all", grid.select_all, 68),
        ("visual.rot_ccw", lambda: grid.rotate_selected(-90), 70),
        ("visual.rot_cw", lambda: grid.rotate_selected(90), 70),
    ]
    group2 = [
        ("visual.top", grid.move_selected_top, 58),
        ("visual.up", grid.move_selected_up, 42),
        ("visual.down", grid.move_selected_down, 50),
        ("visual.bottom", grid.move_selected_bottom, 68),
        ("visual.delete", grid.delete_selected, 64),
        ("visual.undelete", grid.undelete_selected, 64),
        ("visual.undo", grid.undo, 66),
        ("visual.reverse", grid.reverse_all, 68),
    ]
    if allow_duplicate:
        group2.append(("visual.duplicate", grid.duplicate_selected, 68))

    for target_row, specs in ((row1, group1), (row2, group2)):
        for key, cmd, width in specs:
            b = ctk.CTkButton(
                target_row,
                text=i18n.t(key),
                width=width,
                height=25,
                fg_color=("gray82", "gray26"),
                text_color=("gray10", "gray95"),
                hover_color=("gray72", "gray35"),
                command=cmd,
            )
            b.pack(side="left", padx=(0, 4), pady=1)
            btns.append((b, key))
    return btns


class VisualReorderPanel(BasePanel):
    module_key = "visual_reorder"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self._source_path = ""
        self._source_pw = ""

        self.lbl_desc = ctk.CTkLabel(
            self, text=self.i18n.t("visual.reorder_desc"), font=("Segoe UI", 13), anchor="w"
        )
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        # Top file opener & grid controls
        top_bar = ctk.CTkFrame(self, corner_radius=8)
        top_bar.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 6))

        open_row = ctk.CTkFrame(top_bar, fg_color="transparent")
        open_row.pack(fill="x", padx=8, pady=(6, 2))
        self.btn_open = ctk.CTkButton(open_row, text=self.i18n.t("visual.open"), width=92, height=28, command=self._open_dialog)
        self.btn_open.pack(side="left", padx=(0, 6))
        self.btn_clear = ctk.CTkButton(
            open_row,
            text=self.i18n.t("visual.clear"),
            width=76,
            height=28,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            command=self._clear_doc,
        )
        self.btn_clear.pack(side="left", padx=(0, 12))
        self.lbl_doc = ctk.CTkLabel(open_row, text="", anchor="w", text_color=("gray30", "gray75"))
        self.lbl_doc.pack(side="left", fill="x", expand=True)

        workers = int(self.config_mgr.get("thumb_workers", 3))
        self.grid_widget = VisualThumbnailGrid(
            self,
            i18n=self.i18n,
            thumb_workers=workers,
            empty_hint_key="visual.empty_hint",
            on_change=self._update_count_label,
        )
        self.grid_widget.grid(row=2, column=0, sticky="nsew", padx=12, pady=(0, 6))
        self._tb_btns = build_grid_toolbar(top_bar, self.i18n, self.grid_widget, allow_duplicate=True, two_rows=True)

        enable_file_drop(self.grid_widget.canvas, lambda paths: paths and self.load_pdf(paths[0]))

        # Output bar
        out_card = ctk.CTkFrame(self, corner_radius=8)
        out_card.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 6))
        out_card.grid_columnconfigure(0, weight=1)

        self.out_picker = PathPickerFrame(
            out_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_save",
            dir_kind="output",
            label_key="common.output_file",
            default_filename="reordered_file.pdf",
            allow_same_as_source=True,
        )
        self.out_picker.bind_source_getter(lambda: self._source_path)
        self.out_picker.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 2))

        bot_row = ctk.CTkFrame(out_card, fg_color="transparent")
        bot_row.grid(row=1, column=0, sticky="ew", padx=12, pady=(2, 8))
        self.out_opts = OutputOptionsBar(bot_row, self.i18n)
        self.out_opts.pack(side="left")

        self.btn_run = ctk.CTkButton(
            bot_row,
            text=self.i18n.t("visual.run"),
            height=32,
            width=150,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right", padx=(8, 0))

        self.lbl_stats = ctk.CTkLabel(bot_row, text="", text_color=("gray35", "gray70"))
        self.lbl_stats.pack(side="right", padx=8)

        self.load_saved_options()

    def _open_dialog(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        path = filedialog.askopenfilename(initialdir=init_dir, filetypes=[("PDF Files", "*.pdf")])
        if path:
            self.load_pdf(path)

    def load_pdf(self, path: str, password: str = "") -> None:
        if not os.path.isfile(path) or not path.lower().endswith(".pdf"):
            return
        info = inspect_pdf(path, password=password)
        if info.needs_password:
            pw = simpledialog.askstring(
                self.i18n.t("common.password"),
                f"{os.path.basename(path)}:",
                show="*",
                parent=self.winfo_toplevel(),
            )
            if pw is None:
                return
            password = pw
            info = inspect_pdf(path, password=password)

        if info.error:
            messagebox.showerror(self.i18n.t("common.error"), info.error)
            return

        self._source_path = os.path.normpath(path)
        self._source_pw = password
        self.config_mgr.set_module_dir(self.module_key, self._source_path, "input")
        self.grid_widget.load_pdf(self._source_path, password=password)
        self.lbl_doc.configure(text=f"{info.filename} ({info.page_count} p · PDF {info.pdf_version or '-'})")
        self.out_picker.suggest_output_for_source(self._source_path)
        self._update_count_label()

    def _clear_doc(self) -> None:
        self._source_path = ""
        self._source_pw = ""
        self.lbl_doc.configure(text="")
        self.grid_widget.clear()

    def _update_count_label(self) -> None:
        total = len(self.grid_widget.items)
        active = sum(1 for it in self.grid_widget.items if not it.deleted)
        self.lbl_stats.configure(
            text=self.i18n.t("visual.stats_reorder", active=active, total=total) if total else ""
        )

    def _execute(self) -> None:
        specs = self.grid_widget.get_active_page_specs()
        if not specs:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_visual_pages"))
            return
        out_path = self.out_picker.get_effective_path()
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return

        overwrite = self.out_opts.get_overwrite()
        if self.out_picker.is_same_as_source() and not overwrite:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.same_source_need_overwrite"))
            return
        if not self.confirm_overwrite([out_path], overwrite):
            return

        if not self.out_picker.is_same_as_source():
            self.config_mgr.set_module_dir(self.module_key, out_path, "output")
        self.save_options()

        compressed = self.out_opts.get_compressed()
        pdf_version = self.out_opts.get_pdf_version()

        def _work(ctx):
            return compose_pages(
                page_specs=specs,
                output_path=out_path,
                overwrite=overwrite,
                compressed=compressed,
                pdf_version=pdf_version,
                ctx=ctx,
            )

        def _done(res):
            self.app.set_last_output(file_path=res["output_path"], folder_path=os.path.dirname(res["output_path"]))
            if os.path.normcase(os.path.abspath(res["output_path"])) == os.path.normcase(os.path.abspath(self._source_path)):
                self.load_pdf(self._source_path, self._source_pw)

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "same_as_source": self.out_picker.is_same_as_source(),
            "output_path": self.out_picker.path_var.get(),
            "output_options": self.out_opts.get_state(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if "same_as_source" in data:
            self.out_picker.set_same_mode(bool(data["same_as_source"]))
        if data.get("output_path"):
            self.out_picker.set_path(data["output_path"])
        if isinstance(data.get("output_options"), dict):
            self.out_opts.set_state(data["output_options"])

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["source_path"] = self._source_path
        data["source_password"] = self._source_pw
        data["pages"] = self.grid_widget.export_items_state()
        return data

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)
        src = data.get("source_path", "")
        if src and os.path.isfile(src):
            self._source_path = src
            self._source_pw = data.get("source_password", "")
            self.lbl_doc.configure(text=os.path.basename(src))
        if isinstance(data.get("pages"), list):
            self.grid_widget.import_items_state(data["pages"])

    def set_thumb_workers(self, workers: int) -> None:
        self.grid_widget.set_workers(workers)

    def apply_theme(self) -> None:
        self.grid_widget.apply_theme_colors()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("visual.reorder_desc"))
        self.btn_open.configure(text=self.i18n.t("visual.open"))
        self.btn_clear.configure(text=self.i18n.t("visual.clear"))
        self.btn_run.configure(text=self.i18n.t("visual.run"))
        for b, k in self._tb_btns:
            b.configure(text=self.i18n.t(k))
        self.grid_widget.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
        self._update_count_label()

    def shutdown(self) -> None:
        self.grid_widget.shutdown()
