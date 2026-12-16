"""Visual Document Composer panel — multi-tab source PDFs with true cross-grid drag-and-drop."""

from __future__ import annotations

import os
from tkinter import filedialog, messagebox, simpledialog, ttk
from typing import Any

import customtkinter as ctk

from app.core.pdf_ops import compose_pages
from app.core.pdf_utils import inspect_pdf
from app.ui.panels.base_panel import BasePanel
from app.ui.panels.visual_reorder_panel import build_grid_toolbar
from app.ui.widgets.dnd_helper import enable_file_drop
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.thumbnail_grid import SOURCE_PALETTE, VisualThumbnailGrid


class VisualComposerPanel(BasePanel):
    module_key = "visual_composer"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._source_tabs: list[dict] = []
        self._color_idx = 0

        self.lbl_desc = ctk.CTkLabel(
            self, text=self.i18n.t("visual.composer_desc"), font=("Segoe UI", 13), anchor="w"
        )
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(6, 3))

        # Resizable Top/Bottom PanedWindow
        self.paned = ttk.PanedWindow(self, orient="vertical")
        self.paned.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 6))

        # --- TOP: Multi-tab Source PDFs ---
        top_pane = ctk.CTkFrame(self.paned, corner_radius=8)
        top_pane.grid_columnconfigure(0, weight=1)
        top_pane.grid_rowconfigure(1, weight=1)

        src_tb = ctk.CTkFrame(top_pane, fg_color="transparent")
        src_tb.grid(row=0, column=0, sticky="ew", padx=8, pady=(6, 2))
        self.btn_open_src = ctk.CTkButton(src_tb, text=self.i18n.t("visual.open"), width=78, height=27, command=self._open_source_pdf)
        self.btn_open_src.pack(side="left", padx=(0, 4))
        self.btn_src_zin = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.zoom_in"), width=56, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=lambda: self._src_grid_action("zoom_in"),
        )
        self.btn_src_zin.pack(side="left", padx=(0, 3))
        self.btn_src_zout = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.zoom_out"), width=54, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=lambda: self._src_grid_action("zoom_out"),
        )
        self.btn_src_zout.pack(side="left", padx=(0, 3))
        self.btn_src_prev = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.preview"), width=68, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=lambda: self._src_grid_action("preview_selected"),
        )
        self.btn_src_prev.pack(side="left", padx=(0, 3))
        self.btn_src_all = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.select_all"), width=68, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=lambda: self._src_grid_action("select_all"),
        )
        self.btn_src_all.pack(side="left", padx=(0, 5))

        self.btn_insert_sel = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.insert_at_sel"), width=102, height=27, command=self._insert_selected_at_output
        )
        self.btn_insert_sel.pack(side="left", padx=(0, 4))
        self.btn_add_sel = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.add_selected"), width=92, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=self._add_selected_to_output,
        )
        self.btn_add_sel.pack(side="left", padx=(0, 4))
        self.btn_add_all = ctk.CTkButton(
            src_tb, text=self.i18n.t("visual.add_all"), width=96, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=self._add_all_to_output,
        )
        self.btn_add_all.pack(side="left", padx=(0, 4))
        self.btn_close_tab = ctk.CTkButton(
            src_tb, text="✕ Tab", width=56, height=27,
            fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=self._close_current_tab,
        )
        self.btn_close_tab.pack(side="right")

        self.src_tabs_view = ctk.CTkTabview(top_pane)
        self.src_tabs_view.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 6))
        enable_file_drop(top_pane, self._on_drop_source_files)
        enable_file_drop(self.src_tabs_view, self._on_drop_source_files)

        # --- BOTTOM: Output Staging Grid ---
        bot_pane = ctk.CTkFrame(self.paned, corner_radius=8)
        bot_pane.grid_columnconfigure(0, weight=1)
        bot_pane.grid_rowconfigure(1, weight=1)

        workers = int(self.config_mgr.get("thumb_workers", 3))
        self.out_grid = VisualThumbnailGrid(
            bot_pane,
            i18n=self.i18n,
            thumb_workers=workers,
            show_source_label=True,
            default_thumb_w=96,
            empty_hint_key="visual.composer_empty_out",
            allow_internal_reorder=True,
            on_change=self._update_stats,
        )
        tb_wrap = ctk.CTkFrame(bot_pane, fg_color="transparent")
        tb_wrap.grid(row=0, column=0, sticky="ew", padx=4, pady=(2, 0))
        self._tb_btns = build_grid_toolbar(tb_wrap, self.i18n, self.out_grid, allow_duplicate=True, two_rows=True)
        self.btn_clear_out = ctk.CTkButton(
            tb_wrap.winfo_children()[0].winfo_children()[0],
            text=self.i18n.t("visual.clear"),
            width=64,
            height=25,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            command=self.out_grid.clear,
        )
        self.btn_clear_out.pack(side="right", padx=2)

        self.out_grid.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 6))
        enable_file_drop(self.out_grid.canvas, self._on_drop_into_output)

        self.paned.add(top_pane, weight=1)
        self.paned.add(bot_pane, weight=1)

        # Compact 2-row Output footer
        out_card = ctk.CTkFrame(self, corner_radius=8)
        out_card.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 8))
        out_card.grid_columnconfigure(0, weight=1)

        self.out_picker = PathPickerFrame(
            out_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_save",
            dir_kind="output",
            label_key="common.output_file",
            default_filename="composed_file.pdf",
        )
        self.out_picker.grid(row=0, column=0, sticky="ew", padx=12, pady=(6, 2))

        bot_row = ctk.CTkFrame(out_card, fg_color="transparent")
        bot_row.grid(row=1, column=0, sticky="ew", padx=12, pady=(2, 6))
        self.out_opts = OutputOptionsBar(bot_row, self.i18n)
        self.out_opts.pack(side="left")

        self.btn_run = ctk.CTkButton(
            bot_row,
            text=self.i18n.t("visual.run"),
            height=32,
            width=144,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right", padx=(8, 0))

        self.lbl_stats = ctk.CTkLabel(bot_row, text="", text_color=("gray35", "gray70"))
        self.lbl_stats.pack(side="right", padx=8)

        self.load_saved_options()

    def _next_color(self) -> str:
        c = SOURCE_PALETTE[self._color_idx % len(SOURCE_PALETTE)]
        self._color_idx += 1
        return c

    def _on_drop_source_files(self, paths: list[str]) -> None:
        for p in paths:
            if os.path.isfile(p) and p.lower().endswith(".pdf"):
                self._add_source_tab(p)

    def _on_drop_into_output(self, paths: list[str]) -> None:
        for p in paths:
            if os.path.isfile(p) and p.lower().endswith(".pdf"):
                try:
                    self.out_grid.append_pdf(p, source_color=self._next_color())
                    self.config_mgr.set_module_dir(self.module_key, p, "input")
                    self.out_picker.suggest_output_for_source(p)
                except Exception as exc:
                    messagebox.showerror(self.i18n.t("common.error"), str(exc))

    def _src_grid_action(self, method_name: str) -> None:
        sgrid = self._current_source_grid()
        if sgrid and hasattr(sgrid, method_name):
            getattr(sgrid, method_name)()

    def _open_source_pdf(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        paths = filedialog.askopenfilenames(initialdir=init_dir, filetypes=[("PDF Files", "*.pdf")])
        for path in paths:
            self._add_source_tab(path)

    def _add_source_tab(self, path: str, password: str = "") -> None:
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

        self.config_mgr.set_module_dir(self.module_key, path, "input")
        self.out_picker.suggest_output_for_source(path)

        base_name = os.path.basename(path)
        tab_name = base_name
        idx = 2
        existing = {t["tab_name"] for t in self._source_tabs}
        while tab_name in existing:
            tab_name = f"{base_name} ({idx})"
            idx += 1

        tab = self.src_tabs_view.add(tab_name)
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(0, weight=1)

        color = self._next_color()
        workers = int(self.config_mgr.get("thumb_workers", 3))
        sgrid = VisualThumbnailGrid(
            tab,
            i18n=self.i18n,
            thumb_workers=workers,
            default_thumb_w=96,
            allow_internal_reorder=False,
            external_drop_target=self.out_grid,
            extra_context_actions=[
                ("visual.insert_at_sel_ctx", self._insert_selected_at_output),
                ("visual.add_to_out_ctx", self._add_selected_to_output),
            ],
        )
        sgrid.grid(row=0, column=0, sticky="nsew")
        sgrid.load_pdf(path, password=password, label=base_name, source_color=color)
        enable_file_drop(sgrid.canvas, self._on_drop_source_files)

        self._source_tabs.append(
            {"tab_name": tab_name, "grid": sgrid, "path": path, "password": password, "color": color}
        )
        self.src_tabs_view.set(tab_name)

    def _current_source_grid(self) -> VisualThumbnailGrid | None:
        if not self._source_tabs:
            return None
        cur = self.src_tabs_view.get()
        for t in self._source_tabs:
            if t["tab_name"] == cur:
                return t["grid"]
        return None

    def _close_current_tab(self) -> None:
        if not self._source_tabs:
            return
        cur = self.src_tabs_view.get()
        for i, t in enumerate(self._source_tabs):
            if t["tab_name"] == cur:
                t["grid"].shutdown()
                self._source_tabs.pop(i)
                self.src_tabs_view.delete(cur)
                break

    def _insert_selected_at_output(self) -> None:
        sgrid = self._current_source_grid()
        if not sgrid:
            return
        sel = sgrid.get_selected_items()
        if not sel:
            messagebox.showinfo(self.i18n.t("common.warning"), self.i18n.t("msg.need_select_source_pages"))
            return
        pos = self.out_grid.get_insert_index_after_selection()
        self.out_grid.insert_page_items(sel, index=pos)

    def _add_selected_to_output(self) -> None:
        sgrid = self._current_source_grid()
        if not sgrid:
            return
        sel = sgrid.get_selected_items()
        if not sel:
            messagebox.showinfo(self.i18n.t("common.warning"), self.i18n.t("msg.need_select_source_pages"))
            return
        self.out_grid.append_page_items(sel)

    def _add_all_to_output(self) -> None:
        sgrid = self._current_source_grid()
        if not sgrid:
            return
        self.out_grid.append_page_items([it for it in sgrid.items if not it.deleted])

    def _update_stats(self) -> None:
        total = len(self.out_grid.items)
        active = sum(1 for it in self.out_grid.items if not it.deleted)
        self.lbl_stats.configure(
            text=self.i18n.t("visual.stats_composer", active=active, total=total) if total else ""
        )

    def _execute(self) -> None:
        specs = self.out_grid.get_active_page_specs()
        if not specs:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.composer_empty_out"))
            return
        out_path = self.out_picker.get_effective_path()
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return

        overwrite = self.out_opts.get_overwrite()
        if not self.confirm_overwrite([out_path], overwrite):
            return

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

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "output_path": self.out_picker.path_var.get(),
            "output_options": self.out_opts.get_state(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("output_path"):
            self.out_picker.set_path(data["output_path"])
        if isinstance(data.get("output_options"), dict):
            self.out_opts.set_state(data["output_options"])

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["sources"] = [{"path": t["path"], "password": t.get("password", "")} for t in self._source_tabs]
        data["composed_pages"] = self.out_grid.export_items_state()
        return data

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)
        for src in data.get("sources") or []:
            p = src.get("path", "")
            if p and os.path.isfile(p):
                self._add_source_tab(p, password=src.get("password", ""))
        if isinstance(data.get("composed_pages"), list):
            self.out_grid.import_items_state(data["composed_pages"])

    def set_thumb_workers(self, workers: int) -> None:
        self.out_grid.set_workers(workers)
        for t in self._source_tabs:
            t["grid"].set_workers(workers)

    def apply_theme(self) -> None:
        self.out_grid.apply_theme_colors()
        for t in self._source_tabs:
            t["grid"].apply_theme_colors()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("visual.composer_desc"))
        self.btn_open_src.configure(text=self.i18n.t("visual.open"))
        self.btn_src_zin.configure(text=self.i18n.t("visual.zoom_in"))
        self.btn_src_zout.configure(text=self.i18n.t("visual.zoom_out"))
        self.btn_src_prev.configure(text=self.i18n.t("visual.preview"))
        self.btn_src_all.configure(text=self.i18n.t("visual.select_all"))
        self.btn_insert_sel.configure(text=self.i18n.t("visual.insert_at_sel"))
        self.btn_add_sel.configure(text=self.i18n.t("visual.add_selected"))
        self.btn_add_all.configure(text=self.i18n.t("visual.add_all"))
        self.btn_clear_out.configure(text=self.i18n.t("visual.clear"))
        self.btn_run.configure(text=self.i18n.t("visual.run"))
        for b, k in self._tb_btns:
            b.configure(text=self.i18n.t(k))
        self.out_grid.refresh_i18n()
        for t in self._source_tabs:
            t["grid"].refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
        self._update_stats()

    def shutdown(self) -> None:
        self.out_grid.shutdown()
        for t in self._source_tabs:
            t["grid"].shutdown()
