"""Metadata Editor & Embedded Attachments (Unpack / Attach / Delete) panel."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Any

import customtkinter as ctk

from app.core.extra_ops import (
    add_attachment,
    delete_attachment,
    extract_attachments,
    list_attachments,
    update_metadata,
)
from app.core.pdf_utils import format_bytes, inspect_pdf
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.pdf_table import apply_treeview_theme


class MetadataPanel(BasePanel):
    module_key = "metadata"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.lbl_desc = ctk.CTkLabel(self, text=self.i18n.t("meta.desc"), font=("Segoe UI", 13), anchor="w")
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        # Source + Metadata fields card
        top_card = ctk.CTkFrame(self, corner_radius=8)
        top_card.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 6))
        top_card.grid_columnconfigure(1, weight=1)
        top_card.grid_columnconfigure(3, weight=1)

        self.src_picker = PathPickerFrame(
            top_card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key,
            mode="file_open", dir_kind="input", label_key="common.input_file",
            on_change=lambda p: p and os.path.isfile(p) and self._load_info(quiet=True),
        )
        self.src_picker.grid(row=0, column=0, columnspan=4, sticky="ew", padx=12, pady=(8, 4))

        pw_row = ctk.CTkFrame(top_card, fg_color="transparent")
        pw_row.grid(row=1, column=0, columnspan=4, sticky="ew", padx=12, pady=2)
        self.pw_var = tk.StringVar()
        self.lbl_pw = ctk.CTkLabel(pw_row, text=self.i18n.t("common.password"))
        self.lbl_pw.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(pw_row, textvariable=self.pw_var, show="*", width=180).pack(side="left", padx=(0, 12))
        self.btn_load = ctk.CTkButton(pw_row, text=self.i18n.t("meta.load"), width=106, command=self._load_info)
        self.btn_load.pack(side="left", padx=(0, 8))
        self.btn_wipe = ctk.CTkButton(
            pw_row, text=self.i18n.t("meta.wipe"), width=138, fg_color=("#c94040", "#9b2c2c"), command=self._wipe_fields
        )
        self.btn_wipe.pack(side="left")

        self.meta_vars: dict[str, tk.StringVar] = {
            k: tk.StringVar() for k in ("title", "author", "subject", "keywords", "creator", "producer")
        }
        fields = [
            ("Title:", "title", 2, 0),
            ("Author:", "author", 2, 2),
            ("Subject:", "subject", 3, 0),
            ("Keywords:", "keywords", 3, 2),
            ("Creator:", "creator", 4, 0),
            ("Producer:", "producer", 4, 2),
        ]
        for label, key, r, c in fields:
            ctk.CTkLabel(top_card, text=label).grid(row=r, column=c, sticky="w", padx=(12, 6), pady=3)
            ctk.CTkEntry(top_card, textvariable=self.meta_vars[key]).grid(row=r, column=c + 1, sticky="ew", padx=(0, 12), pady=3)

        self.out_picker = PathPickerFrame(
            top_card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key,
            mode="file_save", dir_kind="output", label_key="common.output_file",
            default_filename="metadata_updated.pdf", allow_same_as_source=True,
        )
        self.out_picker.bind_source_getter(lambda: self.src_picker.path_var.get())
        self.out_picker.grid(row=5, column=0, columnspan=4, sticky="ew", padx=12, pady=(4, 2))

        bot_meta = ctk.CTkFrame(top_card, fg_color="transparent")
        bot_meta.grid(row=6, column=0, columnspan=4, sticky="ew", padx=12, pady=(2, 8))
        self.out_opts = OutputOptionsBar(bot_meta, self.i18n, show_compress=False, show_version=False)
        self.out_opts.pack(side="left")
        self.btn_save = ctk.CTkButton(bot_meta, text=self.i18n.t("meta.save"), width=140, command=self._save_metadata)
        self.btn_save.pack(side="right")

        # Embedded Attachments card (Unpack / Attach / Delete)
        att_card = ctk.CTkFrame(self, corner_radius=8)
        att_card.grid(row=2, column=0, sticky="nsew", padx=12, pady=(0, 8))
        att_card.grid_columnconfigure(0, weight=1)
        att_card.grid_rowconfigure(1, weight=1)

        att_hdr = ctk.CTkFrame(att_card, fg_color="transparent")
        att_hdr.grid(row=0, column=0, sticky="ew", padx=10, pady=(8, 4))
        self.lbl_att = ctk.CTkLabel(att_hdr, text=self.i18n.t("meta.attachments"), font=("Segoe UI", 13, "bold"))
        self.lbl_att.pack(side="left")
        self.btn_del_att = ctk.CTkButton(
            att_hdr, text=self.i18n.t("meta.delete_att"), width=108, fg_color=("#c94040", "#9b2c2c"), command=self._delete_selected_att
        )
        self.btn_del_att.pack(side="right", padx=(6, 0))
        self.btn_attach = ctk.CTkButton(att_hdr, text=self.i18n.t("meta.attach_file"), width=116, command=self._attach_file)
        self.btn_attach.pack(side="right", padx=(6, 0))
        self.btn_extract_sel = ctk.CTkButton(
            att_hdr,
            text=self.i18n.t("meta.extract_selected"),
            width=116,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            command=self._extract_selected,
        )
        self.btn_extract_sel.pack(side="right", padx=(6, 0))
        self.btn_extract = ctk.CTkButton(att_hdr, text=self.i18n.t("meta.extract_all"), width=112, command=self._extract_all)
        self.btn_extract.pack(side="right")

        self.att_tree = ttk.Treeview(
            att_card,
            columns=("name", "filename", "size", "desc"),
            show="headings",
            style="Pdfsam.Treeview",
            height=4,
        )
        self.att_tree.heading("name", text=self.i18n.t("meta.col_id"))
        self.att_tree.heading("filename", text=self.i18n.t("table.col.name"))
        self.att_tree.heading("size", text=self.i18n.t("table.col.size"))
        self.att_tree.heading("desc", text=self.i18n.t("meta.col_desc"))
        self.att_tree.column("name", width=150, anchor="w")
        self.att_tree.column("filename", width=190, anchor="w")
        self.att_tree.column("size", width=86, anchor="e")
        self.att_tree.column("desc", width=210, anchor="w")
        self.att_tree.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 8))

        self.apply_theme()
        self.load_saved_options()

    def _load_info(self, quiet: bool = False) -> None:
        src = self.src_picker.path_var.get().strip()
        if not src or not os.path.isfile(src):
            if not quiet:
                messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        info = inspect_pdf(src, self.pw_var.get())
        if info.error:
            if not quiet:
                messagebox.showerror(self.i18n.t("common.error"), info.error)
            return

        self.meta_vars["title"].set(info.title)
        self.meta_vars["author"].set(info.author)
        self.meta_vars["subject"].set(info.subject)
        self.meta_vars["keywords"].set(info.keywords)
        self.meta_vars["creator"].set(info.creator)
        self.meta_vars["producer"].set(info.producer)

        self.att_tree.delete(*self.att_tree.get_children())
        try:
            atts = list_attachments(src, self.pw_var.get())
            for i, a in enumerate(atts):
                self.att_tree.insert("", "end", iid=str(i), values=(a["name"], a["filename"], format_bytes(a["size"]), a["desc"]))
        except Exception:
            pass

    def _wipe_fields(self) -> None:
        for var in self.meta_vars.values():
            var.set("")
        self._save_metadata(clear_all=True)

    def _check_same_source_overwrite(self, out_path: str, overwrite: bool) -> bool:
        if self.out_picker.is_same_as_source() and not overwrite:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.same_source_need_overwrite"))
            return False
        return self.confirm_overwrite([out_path], overwrite)

    def _save_metadata(self, clear_all: bool = False) -> None:
        src = self.src_picker.path_var.get().strip()
        out_path = self.out_picker.get_effective_path()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return
        overwrite = self.out_opts.get_overwrite()
        if not self._check_same_source_overwrite(out_path, overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, src, "input")
        if not self.out_picker.is_same_as_source():
            self.config_mgr.set_module_dir(self.module_key, out_path, "output")

        pw = self.pw_var.get()
        meta = {k: v.get() for k, v in self.meta_vars.items()}

        def _work(ctx):
            return update_metadata(
                input_path=src,
                output_path=out_path,
                metadata=meta,
                password=pw,
                clear_all=clear_all,
                overwrite=overwrite,
                ctx=ctx,
            )

        def _done(res):
            self.app.set_last_output(file_path=res["output_path"], folder_path=os.path.dirname(res["output_path"]))
            self._load_info(quiet=True)

        self.run_task(_work, on_done=_done)

    def _selected_attachment_names(self) -> list[str]:
        names: list[str] = []
        for iid in self.att_tree.selection():
            vals = self.att_tree.item(iid, "values")
            if vals:
                names.append(str(vals[0]))
        return names

    def _extract_selected(self) -> None:
        names = self._selected_attachment_names()
        if not names:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_select_attachment"))
            return
        self._run_extract(names=names)

    def _extract_all(self) -> None:
        self._run_extract(names=None)

    def _run_extract(self, names: list[str] | None) -> None:
        src = self.src_picker.path_var.get().strip()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        init_dir = self.config_mgr.get_module_dir(self.module_key, "output")
        out_dir = filedialog.askdirectory(initialdir=init_dir)
        if not out_dir:
            return
        self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        pw = self.pw_var.get()
        overwrite = self.out_opts.get_overwrite()

        def _work(ctx):
            return extract_attachments(src, out_dir, password=pw, names=names, overwrite=overwrite, ctx=ctx)

        def _done(res):
            first = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first, folder_path=res["output_dir"])

        self.run_task(_work, on_done=_done)

    def _attach_file(self) -> None:
        src = self.src_picker.path_var.get().strip()
        out_path = self.out_picker.get_effective_path()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return
        attach = filedialog.askopenfilename(initialdir=self.config_mgr.get_module_dir(self.module_key, "input"))
        if not attach:
            return
        overwrite = self.out_opts.get_overwrite()
        if not self._check_same_source_overwrite(out_path, overwrite):
            return
        pw = self.pw_var.get()

        def _work(ctx):
            return add_attachment(src, out_path, attach, password=pw, overwrite=overwrite, ctx=ctx)

        def _done(res):
            self.app.set_last_output(file_path=res["output_path"], folder_path=os.path.dirname(res["output_path"]))
            self._load_info(quiet=True)

        self.run_task(_work, on_done=_done)

    def _delete_selected_att(self) -> None:
        names = self._selected_attachment_names()
        if not names:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_select_attachment"))
            return
        src = self.src_picker.path_var.get().strip()
        out_path = self.out_picker.get_effective_path()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return
        att_name = names[0]
        if not messagebox.askyesno(
            self.i18n.t("common.warning"), self.i18n.t("msg.confirm_delete_attachment", name=att_name)
        ):
            return
        overwrite = self.out_opts.get_overwrite()
        if not self._check_same_source_overwrite(out_path, overwrite):
            return
        pw = self.pw_var.get()

        def _work(ctx):
            return delete_attachment(src, out_path, att_name, password=pw, overwrite=overwrite, ctx=ctx)

        def _done(res):
            self.app.set_last_output(file_path=res["output_path"], folder_path=os.path.dirname(res["output_path"]))
            self._load_info(quiet=True)

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "same_as_source": self.out_picker.is_same_as_source(),
            "output_path": self.out_picker.path_var.get(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if "same_as_source" in data:
            self.out_picker.set_same_mode(bool(data["same_as_source"]))
        if data.get("output_path"):
            self.out_picker.set_path(data["output_path"])

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["source_path"] = self.src_picker.path_var.get()
        return data

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)
        if data.get("source_path"):
            self.src_picker.set_path(data["source_path"])

    def apply_theme(self) -> None:
        apply_treeview_theme()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("meta.desc"))
        self.lbl_pw.configure(text=self.i18n.t("common.password"))
        self.btn_load.configure(text=self.i18n.t("meta.load"))
        self.btn_wipe.configure(text=self.i18n.t("meta.wipe"))
        self.btn_save.configure(text=self.i18n.t("meta.save"))
        self.lbl_att.configure(text=self.i18n.t("meta.attachments"))
        self.btn_extract_sel.configure(text=self.i18n.t("meta.extract_selected"))
        self.btn_extract.configure(text=self.i18n.t("meta.extract_all"))
        self.btn_attach.configure(text=self.i18n.t("meta.attach_file"))
        self.btn_del_att.configure(text=self.i18n.t("meta.delete_att"))
        self.att_tree.heading("name", text=self.i18n.t("meta.col_id"))
        self.att_tree.heading("filename", text=self.i18n.t("table.col.name"))
        self.att_tree.heading("size", text=self.i18n.t("table.col.size"))
        self.att_tree.heading("desc", text=self.i18n.t("meta.col_desc"))
        self.src_picker.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
