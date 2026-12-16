"""Compress / Optimize PDF panel with 3 presets + custom DPI/Quality + Before/After savings summary."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox
from typing import Any

import customtkinter as ctk

from app.core.extra_ops import compress_pdfs
from app.core.pdf_utils import format_bytes
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.pdf_table import PdfSelectionTable


class CompressPanel(BasePanel):
    module_key = "compress"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._last_stats: dict[str, Any] | None = None

        self.lbl_desc = ctk.CTkLabel(self, text=self.i18n.t("comp.desc"), font=("Segoe UI", 13), anchor="w")
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        self.table = PdfSelectionTable(
            self,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            show_page_selection=False,
            show_size=True,
            on_set_output_dir=lambda f: self.out_picker.set_path(f, record_dir=True),
        )
        self.table.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 6))

        card = ctk.CTkFrame(self, corner_radius=8)
        card.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 6))
        card.grid_columnconfigure(0, weight=1)

        self.preset_var = tk.StringVar(value="balanced")
        self.dpi_var = tk.IntVar(value=150)
        self.quality_var = tk.IntVar(value=75)

        self._radios: list[tuple[ctk.CTkRadioButton, str]] = []
        for idx, (val, key) in enumerate(
            (
                ("lossless", "comp.lossless"),
                ("balanced", "comp.balanced"),
                ("strong", "comp.strong"),
                ("custom", "comp.custom"),
            )
        ):
            rb = ctk.CTkRadioButton(
                card,
                text=self.i18n.t(key),
                variable=self.preset_var,
                value=val,
                command=self._toggle_custom,
            )
            rb.grid(row=idx, column=0, sticky="w", padx=12, pady=(8 if idx == 0 else 2, 2))
            self._radios.append((rb, key))

        cust_row = ctk.CTkFrame(card, fg_color="transparent")
        cust_row.grid(row=4, column=0, sticky="ew", padx=28, pady=(0, 4))
        self.lbl_dpi = ctk.CTkLabel(cust_row, text="DPI: 150")
        self.lbl_dpi.pack(side="left", padx=(0, 8))
        self.sld_dpi = ctk.CTkSlider(
            cust_row, from_=72, to=300, number_of_steps=228, variable=self.dpi_var, width=160,
            command=lambda v: self.lbl_dpi.configure(text=f"DPI: {int(v)}"),
        )
        self.sld_dpi.pack(side="left", padx=(0, 18))

        self.lbl_q = ctk.CTkLabel(cust_row, text="JPEG Quality: 75")
        self.lbl_q.pack(side="left", padx=(0, 8))
        self.sld_q = ctk.CTkSlider(
            cust_row, from_=25, to=95, number_of_steps=70, variable=self.quality_var, width=160,
            command=lambda v: self.lbl_q.configure(text=f"JPEG Quality: {int(v)}"),
        )
        self.sld_q.pack(side="left")

        self.out_picker = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key, mode="folder", dir_kind="output"
        )
        self.out_picker.grid(row=5, column=0, sticky="ew", padx=12, pady=4)

        pref_row = ctk.CTkFrame(card, fg_color="transparent")
        pref_row.grid(row=6, column=0, sticky="ew", padx=12, pady=(2, 8))
        self.prefix_var = tk.StringVar(value="compressed_")
        self.lbl_pref = ctk.CTkLabel(pref_row, text=self.i18n.t("common.prefix"))
        self.lbl_pref.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(pref_row, textvariable=self.prefix_var, width=180).pack(side="left", padx=(0, 16))
        self.out_opts = OutputOptionsBar(pref_row, self.i18n, show_compress=False, show_version=False)
        self.out_opts.pack(side="left")

        action_row = ctk.CTkFrame(self, fg_color="transparent")
        action_row.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.lbl_result = ctk.CTkLabel(action_row, text="", font=("Segoe UI", 12, "bold"), text_color=("#1f6aa5", "#34d399"))
        self.lbl_result.pack(side="left")
        self.btn_run = ctk.CTkButton(
            action_row,
            text=self.i18n.t("comp.run"),
            height=34,
            width=180,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right")

        self._toggle_custom()
        self.load_saved_options()

    def _toggle_custom(self) -> None:
        st = "normal" if self.preset_var.get() == "custom" else "disabled"
        self.sld_dpi.configure(state=st)
        self.sld_q.configure(state=st)

    def _execute(self) -> None:
        items = self.table.get_items()
        if not items:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_pdf_list"))
            return
        out_dir = self.out_picker.get_effective_path()
        if not out_dir:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_dir"))
            return
        overwrite = self.out_opts.get_overwrite()
        if not self.confirm_overwrite_dir(out_dir, overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        self.save_options()

        preset = self.preset_var.get()
        dpi = int(self.dpi_var.get())
        q = int(self.quality_var.get())
        prefix = self.prefix_var.get()

        def _work(ctx):
            return compress_pdfs(
                items=items,
                output_dir=out_dir,
                preset=preset,
                dpi=dpi,
                jpeg_quality=q,
                prefix=prefix,
                overwrite=overwrite,
                ctx=ctx,
            )

        def _done(res):
            self._last_stats = res
            first = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first, folder_path=res["output_dir"])
            self._render_stats_label()

        self.run_task(_work, on_done=_done)

    def _render_stats_label(self) -> None:
        if not self._last_stats:
            return
        self.lbl_result.configure(
            text=self.i18n.t(
                "comp.saved_summary",
                before=format_bytes(self._last_stats["total_before"]),
                after=format_bytes(self._last_stats["total_after"]),
                pct=self._last_stats["overall_saved_pct"],
            )
        )

    def get_state(self) -> dict[str, Any]:
        return {
            "preset": self.preset_var.get(),
            "dpi": int(self.dpi_var.get()),
            "quality": int(self.quality_var.get()),
            "output_dir": self.out_picker.path_var.get(),
            "prefix": self.prefix_var.get(),
            "overwrite": self.out_opts.get_overwrite(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("preset"):
            self.preset_var.set(data["preset"])
        if data.get("dpi"):
            self.dpi_var.set(int(data["dpi"]))
            self.lbl_dpi.configure(text=f"DPI: {int(data['dpi'])}")
        if data.get("quality"):
            self.quality_var.set(int(data["quality"]))
            self.lbl_q.configure(text=f"JPEG Quality: {int(data['quality'])}")
        if data.get("output_dir"):
            self.out_picker.set_path(data["output_dir"])
        if "prefix" in data:
            self.prefix_var.set(data["prefix"])
        if "overwrite" in data:
            self.out_opts.overwrite_var.set(bool(data["overwrite"]))
        self._toggle_custom()

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["files"] = [{"path": it["path"], "password": it.get("password", "")} for it in self.table.get_items()]
        return data

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)
        if isinstance(data.get("files"), list):
            self.table.set_items(data["files"])

    def apply_theme(self) -> None:
        self.table.apply_theme_colors()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("comp.desc"))
        self.lbl_pref.configure(text=self.i18n.t("common.prefix"))
        self.btn_run.configure(text=self.i18n.t("comp.run"))
        for rb, k in self._radios:
            rb.configure(text=self.i18n.t(k))
        self.table.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
        self._render_stats_label()
