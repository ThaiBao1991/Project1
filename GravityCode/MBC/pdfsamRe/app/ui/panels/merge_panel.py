"""Merge / Extract panel — 100% compatible with PDFsam Merge 0.7.4."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox
from typing import Any

import customtkinter as ctk

from app.core.pdf_ops import MergeItem, merge_pdfs
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.pdf_table import PdfSelectionTable


class MergePanel(BasePanel):
    module_key = "merge"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.lbl_desc = ctk.CTkLabel(
            self, text=self.i18n.t("merge.desc"), font=("Segoe UI", 13), anchor="w"
        )
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        self.table = PdfSelectionTable(
            self,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            show_page_selection=True,
            show_csv_xml=True,
            on_set_output_dir=self._set_output_dir_from_table,
            on_items_changed=self._on_items_changed,
        )
        self.table.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 6))

        opt_card = ctk.CTkFrame(self, corner_radius=8)
        opt_card.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 6))
        opt_card.grid_columnconfigure(0, weight=1)

        row0 = ctk.CTkFrame(opt_card, fg_color="transparent")
        row0.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        self.copy_forms_var = tk.BooleanVar(value=False)
        self.chk_forms = ctk.CTkCheckBox(
            row0, text=self.i18n.t("merge.copy_forms"), variable=self.copy_forms_var
        )
        self.chk_forms.pack(side="left", padx=(0, 20))

        self.lbl_bm = ctk.CTkLabel(row0, text=self.i18n.t("merge.bookmarks"))
        self.lbl_bm.pack(side="left", padx=(0, 6))
        self.bm_mode_var = tk.StringVar(value=self.i18n.t("merge.bm_keep"))
        self._bm_key_map = {
            self.i18n.t("merge.bm_keep"): "keep",
            self.i18n.t("merge.bm_per_file"): "per_file",
            self.i18n.t("merge.bm_discard"): "discard",
        }
        self.cmb_bm = ctk.CTkOptionMenu(
            row0,
            values=list(self._bm_key_map.keys()),
            variable=self.bm_mode_var,
            width=164,
        )
        self.cmb_bm.pack(side="left")

        self.out_picker = PathPickerFrame(
            opt_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_save",
            dir_kind="output",
            label_key="common.output_file",
            default_filename="merged_file.pdf",
        )
        self.out_picker.grid(row=1, column=0, sticky="ew", padx=12, pady=4)

        self.out_opts = OutputOptionsBar(opt_card, self.i18n)
        self.out_opts.grid(row=2, column=0, sticky="w", padx=12, pady=(4, 8))

        action_row = ctk.CTkFrame(self, fg_color="transparent")
        action_row.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.btn_run = ctk.CTkButton(
            action_row,
            text=self.i18n.t("merge.run"),
            height=34,
            width=180,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right")

        self.load_saved_options()

    def _set_output_dir_from_table(self, folder: str) -> None:
        cur_name = os.path.basename(self.out_picker.get_effective_path()) or "merged_file.pdf"
        self.out_picker.set_path(os.path.join(folder, cur_name), record_dir=True)

    def _on_items_changed(self, items: list[dict]) -> None:
        if items:
            self.out_picker.suggest_output_for_source(items[0]["path"])

    def _execute(self) -> None:
        items_raw = self.table.get_items()
        if not items_raw:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_pdf_list"))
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

        merge_items = [
            MergeItem(path=it["path"], password=it.get("password", ""), page_selection=it.get("pages", "All"))
            for it in items_raw
        ]
        copy_forms = bool(self.copy_forms_var.get())
        bm_mode = self._get_bookmark_mode()
        compressed = self.out_opts.get_compressed()
        pdf_version = self.out_opts.get_pdf_version()

        def _work(ctx):
            return merge_pdfs(
                items=merge_items,
                output_path=out_path,
                copy_forms=copy_forms,
                bookmark_mode=bm_mode,
                overwrite=overwrite,
                compressed=compressed,
                pdf_version=pdf_version,
                ctx=ctx,
            )

        def _done(res):
            self.app.set_last_output(file_path=res["output_path"], folder_path=os.path.dirname(res["output_path"]))

        self.run_task(_work, on_done=_done)

    def _get_bookmark_mode(self) -> str:
        return self._bm_key_map.get(self.bm_mode_var.get(), "keep")

    def get_state(self) -> dict[str, Any]:
        return {
            "copy_forms": bool(self.copy_forms_var.get()),
            "bookmark_mode": self._get_bookmark_mode(),
            "output_path": self.out_picker.path_var.get(),
            "output_options": self.out_opts.get_state(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if "copy_forms" in data:
            self.copy_forms_var.set(bool(data["copy_forms"]))
        if data.get("bookmark_mode"):
            rev_map = {v: k for k, v in self._bm_key_map.items()}
            if data["bookmark_mode"] in rev_map:
                self.bm_mode_var.set(rev_map[data["bookmark_mode"]])
        if data.get("output_path"):
            self.out_picker.set_path(data["output_path"])
        if isinstance(data.get("output_options"), dict):
            self.out_opts.set_state(data["output_options"])
        if isinstance(data.get("files"), list):
            self.table.set_items(data["files"])

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["files"] = [
            {"path": it["path"], "password": it.get("password", ""), "pages": it.get("pages", "All")}
            for it in self.table.get_items()
        ]
        return data

    def apply_theme(self) -> None:
        self.table.apply_theme_colors()

    def refresh_i18n(self) -> None:
        cur_bm = self._get_bookmark_mode()
        self._bm_key_map = {
            self.i18n.t("merge.bm_keep"): "keep",
            self.i18n.t("merge.bm_per_file"): "per_file",
            self.i18n.t("merge.bm_discard"): "discard",
        }
        rev_map = {v: k for k, v in self._bm_key_map.items()}
        self.cmb_bm.configure(values=list(self._bm_key_map.keys()))
        self.bm_mode_var.set(rev_map.get(cur_bm, self.i18n.t("merge.bm_keep")))
        self.lbl_bm.configure(text=self.i18n.t("merge.bookmarks"))
        self.lbl_desc.configure(text=self.i18n.t("merge.desc"))
        self.chk_forms.configure(text=self.i18n.t("merge.copy_forms"))
        self.btn_run.configure(text=self.i18n.t("merge.run"))
        self.table.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
