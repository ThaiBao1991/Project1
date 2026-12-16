"""Rotate panel — batch 90/180/270 rotation with All/Even/Odd/Custom page filter & prefix."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox
from typing import Any

import customtkinter as ctk

from app.core.pdf_ops import rotate_pdfs
from app.core.prefix_parser import preview_prefix
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.pdf_table import PdfSelectionTable


class RotatePanel(BasePanel):
    module_key = "rotate"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.lbl_desc = ctk.CTkLabel(self, text=self.i18n.t("rotate.desc"), font=("Segoe UI", 13), anchor="w")
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        self.table = PdfSelectionTable(
            self,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            show_page_selection=False,
            on_set_output_dir=lambda f: self.out_picker.set_path(f, record_dir=True),
        )
        self.table.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 6))

        opt_card = ctk.CTkFrame(self, corner_radius=8)
        opt_card.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 6))
        opt_card.grid_columnconfigure(0, weight=1)

        row_rot = ctk.CTkFrame(opt_card, fg_color="transparent")
        row_rot.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        self.lbl_deg = ctk.CTkLabel(row_rot, text=self.i18n.t("rotate.degrees"))
        self.lbl_deg.pack(side="left", padx=(0, 6))
        self.deg_var = tk.StringVar(value="90")
        ctk.CTkOptionMenu(row_rot, values=["90", "180", "270"], variable=self.deg_var, width=82).pack(
            side="left", padx=(0, 16)
        )

        self.lbl_pages = ctk.CTkLabel(row_rot, text=self.i18n.t("rotate.pages"))
        self.lbl_pages.pack(side="left", padx=(0, 6))
        self.pages_mode_var = tk.StringVar(value="all")
        self._page_radios: list[tuple[ctk.CTkRadioButton, str]] = []
        for val, k in (("all", "rotate.all"), ("even", "rotate.even"), ("odd", "rotate.odd"), ("custom", "rotate.custom")):
            rb = ctk.CTkRadioButton(
                row_rot,
                text=self.i18n.t(k),
                variable=self.pages_mode_var,
                value=val,
                width=20,
                command=self._toggle_custom,
            )
            rb.pack(side="left", padx=(0, 8))
            self._page_radios.append((rb, k))

        self.custom_pages_var = tk.StringVar(value="1-3")
        self.ent_custom = ctk.CTkEntry(row_rot, textvariable=self.custom_pages_var, width=96, state="disabled")
        self.ent_custom.pack(side="left")

        self.out_picker = PathPickerFrame(
            opt_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="folder",
            dir_kind="output",
            label_key="common.output_dir",
            allow_same_as_source=True,
        )
        self.out_picker.bind_source_getter(lambda: (self.table.get_items()[0]["path"] if self.table.get_items() else ""))
        self.out_picker.grid(row=1, column=0, sticky="ew", padx=12, pady=4)

        pref_row = ctk.CTkFrame(opt_card, fg_color="transparent")
        pref_row.grid(row=2, column=0, sticky="ew", padx=12, pady=4)
        pref_row.grid_columnconfigure(1, weight=1)
        self.lbl_prefix = ctk.CTkLabel(pref_row, text=self.i18n.t("common.prefix"))
        self.lbl_prefix.grid(row=0, column=0, sticky="w", padx=(0, 8))
        self.prefix_var = tk.StringVar(value="pdfsam_")
        self.prefix_var.trace_add("write", lambda *_: self._update_preview())
        self.ent_prefix = ctk.CTkEntry(pref_row, textvariable=self.prefix_var)
        self.ent_prefix.grid(row=0, column=1, sticky="ew", padx=(0, 8))
        self.ent_prefix.bind("<Button-3>", self._show_prefix_menu)
        for col_i, tok in enumerate(("[BASENAME]", "[TIMESTAMP]"), start=2):
            ctk.CTkButton(
                pref_row,
                text=tok,
                width=84,
                height=26,
                font=("Consolas", 11),
                fg_color=("gray82", "gray26"),
                text_color=("gray10", "gray95"),
                command=lambda t=tok: self.prefix_var.set(
                    f"{t}_" if self.prefix_var.get() == "pdfsam_" else f"{self.prefix_var.get()}{t}"
                ),
            ).grid(row=0, column=col_i, padx=2)

        self.lbl_preview = ctk.CTkLabel(
            opt_card, text="", font=("Consolas", 12), text_color=("#1f6aa5", "#60a5fa"), anchor="w"
        )
        self.lbl_preview.grid(row=3, column=0, sticky="ew", padx=12, pady=(2, 4))

        self.out_opts = OutputOptionsBar(opt_card, self.i18n)
        self.out_opts.grid(row=4, column=0, sticky="w", padx=12, pady=(4, 8))

        action_row = ctk.CTkFrame(self, fg_color="transparent")
        action_row.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.btn_run = ctk.CTkButton(
            action_row,
            text=self.i18n.t("rotate.run"),
            height=34,
            width=180,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right")

        self._update_preview()
        self.load_saved_options()

    def _show_prefix_menu(self, event) -> None:
        menu = tk.Menu(self, tearoff=0)
        for tok in ("[BASENAME]", "[TIMESTAMP]"):
            menu.add_command(
                label=tok,
                command=lambda t=tok: self.prefix_var.set(
                    f"{t}_" if self.prefix_var.get() == "pdfsam_" else f"{self.prefix_var.get()}{t}"
                ),
            )
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _toggle_custom(self) -> None:
        self.ent_custom.configure(state="normal" if self.pages_mode_var.get() == "custom" else "disabled")

    def _update_preview(self) -> None:
        sample = preview_prefix(self.prefix_var.get(), sample_base="Document", mode="rotate")
        self.lbl_preview.configure(text=f"{self.i18n.t('common.preview')} {sample}")

    def _execute(self) -> None:
        items = self.table.get_items()
        if not items:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_pdf_list"))
            return
        same_src = self.out_picker.is_same_as_source()
        out_dir = self.out_picker.get_effective_path()
        if not same_src and not out_dir:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_dir"))
            return

        overwrite = self.out_opts.get_overwrite()
        if same_src:
            if not self.confirm_overwrite([it["path"] for it in items], overwrite):
                return
        elif not self.confirm_overwrite_dir(out_dir, overwrite):
            return

        if not same_src:
            self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        self.save_options()

        degrees = int(self.deg_var.get())
        pmode = self.pages_mode_var.get()
        custom = self.custom_pages_var.get()
        prefix = self.prefix_var.get()
        compressed = self.out_opts.get_compressed()
        pdf_version = self.out_opts.get_pdf_version()

        def _work(ctx):
            return rotate_pdfs(
                items=items,
                output_dir=out_dir,
                degrees=degrees,
                pages_mode=pmode,
                custom_pages=custom,
                prefix=prefix,
                overwrite=overwrite,
                compressed=compressed,
                pdf_version=pdf_version,
                same_as_source=same_src,
                ctx=ctx,
            )

        def _done(res):
            first = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first, folder_path=res["output_dir"])

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "degrees": self.deg_var.get(),
            "pages_mode": self.pages_mode_var.get(),
            "custom_pages": self.custom_pages_var.get(),
            "same_as_source": self.out_picker.is_same_as_source(),
            "output_dir": self.out_picker.path_var.get(),
            "prefix": self.prefix_var.get(),
            "output_options": self.out_opts.get_state(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("degrees"):
            self.deg_var.set(str(data["degrees"]))
        if data.get("pages_mode"):
            self.pages_mode_var.set(str(data["pages_mode"]))
        if data.get("custom_pages"):
            self.custom_pages_var.set(str(data["custom_pages"]))
        if "same_as_source" in data:
            self.out_picker.set_same_mode(bool(data["same_as_source"]))
        if data.get("output_dir"):
            self.out_picker.set_path(data["output_dir"])
        if "prefix" in data:
            self.prefix_var.set(str(data["prefix"]))
        if isinstance(data.get("output_options"), dict):
            self.out_opts.set_state(data["output_options"])
        if isinstance(data.get("files"), list):
            self.table.set_items(data["files"])
        self._toggle_custom()
        self._update_preview()

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["files"] = [
            {"path": it["path"], "password": it.get("password", "")}
            for it in self.table.get_items()
        ]
        return data

    def apply_theme(self) -> None:
        self.table.apply_theme_colors()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("rotate.desc"))
        self.lbl_deg.configure(text=self.i18n.t("rotate.degrees"))
        self.lbl_pages.configure(text=self.i18n.t("rotate.pages"))
        self.lbl_prefix.configure(text=self.i18n.t("common.prefix"))
        self.btn_run.configure(text=self.i18n.t("rotate.run"))
        for rb, k in self._page_radios:
            rb.configure(text=self.i18n.t(k))
        self.table.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
        self._update_preview()
