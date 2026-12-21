"""Protect / Unlock PDF panel (Encrypt with AES-256/128/RC4 & Batch Decrypt)."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox
from typing import Any

import customtkinter as ctk

from app.core.extra_ops import decrypt_pdfs, encrypt_pdfs
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.pdf_table import PdfSelectionTable


class SecurityPanel(BasePanel):
    module_key = "security"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._active_tab = "encrypt"
        self.seg_tabs = ctk.CTkSegmentedButton(
            self,
            values=[self.i18n.t("sec.tab_encrypt"), self.i18n.t("sec.tab_decrypt")],
            command=self._on_tab_selected,
        )
        self.seg_tabs.grid(row=0, column=0, sticky="w", padx=12, pady=(8, 4))
        self.seg_tabs.set(self.i18n.t("sec.tab_encrypt"))

        self.stack = ctk.CTkFrame(self, fg_color="transparent")
        self.stack.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 8))
        self.stack.grid_columnconfigure(0, weight=1)
        self.stack.grid_rowconfigure(0, weight=1)

        self.frm_enc = ctk.CTkFrame(self.stack, fg_color="transparent")
        self.frm_dec = ctk.CTkFrame(self.stack, fg_color="transparent")
        self.frm_enc.grid(row=0, column=0, sticky="nsew")
        self.frm_dec.grid(row=0, column=0, sticky="nsew")

        self._build_encrypt_tab(self.frm_enc)
        self._build_decrypt_tab(self.frm_dec)
        self._switch_tab("encrypt")
        self.load_saved_options()

    def _on_tab_selected(self, label: str) -> None:
        if label == self.i18n.t("sec.tab_decrypt"):
            self._switch_tab("decrypt")
        else:
            self._switch_tab("encrypt")

    def _switch_tab(self, tab_id: str) -> None:
        self._active_tab = tab_id
        if tab_id == "decrypt":
            self.frm_dec.tkraise()
            self.seg_tabs.set(self.i18n.t("sec.tab_decrypt"))
        else:
            self.frm_enc.tkraise()
            self.seg_tabs.set(self.i18n.t("sec.tab_encrypt"))

    def _build_encrypt_tab(self, parent) -> None:
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_rowconfigure(0, weight=1)

        self.enc_table = PdfSelectionTable(
            parent,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            show_page_selection=False,
            on_set_output_dir=lambda f: self.enc_out.set_path(f, record_dir=True),
        )
        self.enc_table.grid(row=0, column=0, sticky="nsew", padx=4, pady=(4, 6))

        card = ctk.CTkFrame(parent, corner_radius=8)
        card.grid(row=1, column=0, sticky="ew", padx=4, pady=(0, 6))
        card.grid_columnconfigure(1, weight=1)
        card.grid_columnconfigure(3, weight=1)

        self.user_pw_var = tk.StringVar()
        self.owner_pw_var = tk.StringVar()
        self.show_pw_var = tk.BooleanVar(value=False)
        self.algo_var = tk.StringVar(value="AES-256")
        self.perm_print = tk.BooleanVar(value=True)
        self.perm_copy = tk.BooleanVar(value=True)
        self.perm_modify = tk.BooleanVar(value=False)
        self.perm_annot = tk.BooleanVar(value=True)
        self.enc_prefix_var = tk.StringVar(value="protected_")

        self.lbl_user_pw = ctk.CTkLabel(card, text=self.i18n.t("sec.user_pw"))
        self.lbl_user_pw.grid(row=0, column=0, sticky="w", padx=12, pady=(8, 4))
        self.ent_user_pw = ctk.CTkEntry(card, textvariable=self.user_pw_var, show="*")
        self.ent_user_pw.grid(row=0, column=1, sticky="ew", padx=(0, 12), pady=(8, 4))

        self.lbl_owner_pw = ctk.CTkLabel(card, text=self.i18n.t("sec.owner_pw"))
        self.lbl_owner_pw.grid(row=0, column=2, sticky="w", padx=(0, 8), pady=(8, 4))
        self.ent_owner_pw = ctk.CTkEntry(card, textvariable=self.owner_pw_var, show="*")
        self.ent_owner_pw.grid(row=0, column=3, sticky="ew", padx=(0, 12), pady=(8, 4))

        row_algo = ctk.CTkFrame(card, fg_color="transparent")
        row_algo.grid(row=1, column=0, columnspan=4, sticky="ew", padx=12, pady=3)
        self.lbl_algo = ctk.CTkLabel(row_algo, text=self.i18n.t("sec.algo"))
        self.lbl_algo.pack(side="left", padx=(0, 8))
        ctk.CTkOptionMenu(row_algo, values=["AES-256", "AES-128", "RC4-128"], variable=self.algo_var, width=116).pack(
            side="left", padx=(0, 16)
        )
        self.chk_show = ctk.CTkCheckBox(
            row_algo, text=self.i18n.t("sec.show_pw"), variable=self.show_pw_var, command=self._toggle_show_pw
        )
        self.chk_show.pack(side="left")

        perm_row = ctk.CTkFrame(card, fg_color="transparent")
        perm_row.grid(row=2, column=0, columnspan=4, sticky="w", padx=12, pady=3)
        self.chk_p_print = ctk.CTkCheckBox(perm_row, text=self.i18n.t("sec.perm_print"), variable=self.perm_print)
        self.chk_p_print.pack(side="left", padx=(0, 12))
        self.chk_p_copy = ctk.CTkCheckBox(perm_row, text=self.i18n.t("sec.perm_copy"), variable=self.perm_copy)
        self.chk_p_copy.pack(side="left", padx=(0, 12))
        self.chk_p_mod = ctk.CTkCheckBox(perm_row, text=self.i18n.t("sec.perm_modify"), variable=self.perm_modify)
        self.chk_p_mod.pack(side="left", padx=(0, 12))
        self.chk_p_ann = ctk.CTkCheckBox(perm_row, text=self.i18n.t("sec.perm_annot"), variable=self.perm_annot)
        self.chk_p_ann.pack(side="left")

        self.enc_out = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key, mode="folder", dir_kind="output"
        )
        self.enc_out.grid(row=3, column=0, columnspan=4, sticky="ew", padx=12, pady=4)

        pref_row = ctk.CTkFrame(card, fg_color="transparent")
        pref_row.grid(row=4, column=0, columnspan=4, sticky="ew", padx=12, pady=(2, 8))
        self.lbl_enc_pref = ctk.CTkLabel(pref_row, text=self.i18n.t("common.prefix"))
        self.lbl_enc_pref.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(pref_row, textvariable=self.enc_prefix_var, width=180).pack(side="left", padx=(0, 16))
        self.enc_opts = OutputOptionsBar(pref_row, self.i18n, show_compress=False, show_version=False)
        self.enc_opts.pack(side="left")

        self.btn_run_enc = ctk.CTkButton(
            parent,
            text=self.i18n.t("sec.run_encrypt"),
            height=34,
            width=185,
            font=("Segoe UI", 13, "bold"),
            command=self._run_encrypt,
        )
        self.btn_run_enc.grid(row=2, column=0, sticky="e", padx=4, pady=(0, 2))

    def _build_decrypt_tab(self, parent) -> None:
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_rowconfigure(0, weight=1)

        self.dec_table = PdfSelectionTable(
            parent,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            show_page_selection=False,
            on_set_output_dir=lambda f: self.dec_out.set_path(f, record_dir=True),
        )
        self.dec_table.grid(row=0, column=0, sticky="nsew", padx=4, pady=(4, 6))

        card = ctk.CTkFrame(parent, corner_radius=8)
        card.grid(row=1, column=0, sticky="ew", padx=4, pady=(0, 6))
        card.grid_columnconfigure(0, weight=1)

        pw_row = ctk.CTkFrame(card, fg_color="transparent")
        pw_row.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))
        self.dec_pw_var = tk.StringVar()
        self.lbl_dec_pw = ctk.CTkLabel(pw_row, text=self.i18n.t("sec.default_pw"))
        self.lbl_dec_pw.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(pw_row, textvariable=self.dec_pw_var, show="*", width=220).pack(side="left")

        self.dec_out = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key, mode="folder", dir_kind="output"
        )
        self.dec_out.grid(row=1, column=0, sticky="ew", padx=12, pady=4)

        pref_row = ctk.CTkFrame(card, fg_color="transparent")
        pref_row.grid(row=2, column=0, sticky="ew", padx=12, pady=(2, 8))
        self.dec_prefix_var = tk.StringVar(value="unlocked_")
        self.lbl_dec_pref = ctk.CTkLabel(pref_row, text=self.i18n.t("common.prefix"))
        self.lbl_dec_pref.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(pref_row, textvariable=self.dec_prefix_var, width=180).pack(side="left", padx=(0, 16))
        self.dec_opts = OutputOptionsBar(pref_row, self.i18n, show_compress=False, show_version=False)
        self.dec_opts.pack(side="left")

        self.btn_run_dec = ctk.CTkButton(
            parent,
            text=self.i18n.t("sec.run_decrypt"),
            height=34,
            width=185,
            font=("Segoe UI", 13, "bold"),
            command=self._run_decrypt,
        )
        self.btn_run_dec.grid(row=2, column=0, sticky="e", padx=4, pady=(0, 2))

    def _toggle_show_pw(self) -> None:
        ch = "" if self.show_pw_var.get() else "*"
        self.ent_user_pw.configure(show=ch)
        self.ent_owner_pw.configure(show=ch)

    def _run_encrypt(self) -> None:
        items = self.enc_table.get_items()
        if not items:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_pdf_list"))
            return
        out_dir = self.enc_out.get_effective_path()
        if not out_dir:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_dir"))
            return
        upw, opw = self.user_pw_var.get(), self.owner_pw_var.get()
        if not upw and not opw:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_password"))
            return
        overwrite = self.enc_opts.get_overwrite()
        if not self.confirm_overwrite_dir(out_dir, overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        self.save_options()

        algo = self.algo_var.get()
        ap, ac, am, aa = self.perm_print.get(), self.perm_copy.get(), self.perm_modify.get(), self.perm_annot.get()
        prefix = self.enc_prefix_var.get()

        def _work(ctx):
            return encrypt_pdfs(
                items=items,
                output_dir=out_dir,
                user_pw=upw,
                owner_pw=opw,
                algorithm=algo,
                allow_print=ap,
                allow_copy=ac,
                allow_modify=am,
                allow_annotate=aa,
                prefix=prefix,
                overwrite=overwrite,
                ctx=ctx,
            )

        def _done(res):
            first = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first, folder_path=res["output_dir"])

        self.run_task(_work, on_done=_done)

    def _run_decrypt(self) -> None:
        items = self.dec_table.get_items()
        if not items:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_pdf_list"))
            return
        out_dir = self.dec_out.get_effective_path()
        if not out_dir:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_dir"))
            return
        overwrite = self.dec_opts.get_overwrite()
        if not self.confirm_overwrite_dir(out_dir, overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        self.save_options()

        pw = self.dec_pw_var.get()
        prefix = self.dec_prefix_var.get()

        def _work(ctx):
            return decrypt_pdfs(
                items=items,
                output_dir=out_dir,
                default_password=pw,
                prefix=prefix,
                overwrite=overwrite,
                ctx=ctx,
            )

        def _done(res):
            first = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first, folder_path=res["output_dir"])

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "active_tab": self._active_tab,
            "algo": self.algo_var.get(),
            "enc_out": self.enc_out.path_var.get(),
            "enc_prefix": self.enc_prefix_var.get(),
            "dec_out": self.dec_out.path_var.get(),
            "dec_prefix": self.dec_prefix_var.get(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("active_tab") in ("encrypt", "decrypt"):
            self._switch_tab(data["active_tab"])
        if data.get("algo"):
            self.algo_var.set(data["algo"])
        if data.get("enc_out"):
            self.enc_out.set_path(data["enc_out"])
        if "enc_prefix" in data:
            self.enc_prefix_var.set(data["enc_prefix"])
        if data.get("dec_out"):
            self.dec_out.set_path(data["dec_out"])
        if "dec_prefix" in data:
            self.dec_prefix_var.set(data["dec_prefix"])

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["enc_files"] = [{"path": it["path"], "password": it.get("password", "")} for it in self.enc_table.get_items()]
        data["dec_files"] = [{"path": it["path"], "password": it.get("password", "")} for it in self.dec_table.get_items()]
        return data

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)
        if isinstance(data.get("enc_files"), list):
            self.enc_table.set_items(data["enc_files"])
        if isinstance(data.get("dec_files"), list):
            self.dec_table.set_items(data["dec_files"])

    def apply_theme(self) -> None:
        self.enc_table.apply_theme_colors()
        self.dec_table.apply_theme_colors()

    def refresh_i18n(self) -> None:
        vals = [self.i18n.t("sec.tab_encrypt"), self.i18n.t("sec.tab_decrypt")]
        self.seg_tabs.configure(values=vals)
        self.seg_tabs.set(vals[1] if self._active_tab == "decrypt" else vals[0])
        self.lbl_user_pw.configure(text=self.i18n.t("sec.user_pw"))
        self.lbl_owner_pw.configure(text=self.i18n.t("sec.owner_pw"))
        self.lbl_algo.configure(text=self.i18n.t("sec.algo"))
        self.chk_show.configure(text=self.i18n.t("sec.show_pw"))
        self.chk_p_print.configure(text=self.i18n.t("sec.perm_print"))
        self.chk_p_copy.configure(text=self.i18n.t("sec.perm_copy"))
        self.chk_p_mod.configure(text=self.i18n.t("sec.perm_modify"))
        self.chk_p_ann.configure(text=self.i18n.t("sec.perm_annot"))
        self.lbl_enc_pref.configure(text=self.i18n.t("common.prefix"))
        self.btn_run_enc.configure(text=self.i18n.t("sec.run_encrypt"))
        self.lbl_dec_pw.configure(text=self.i18n.t("sec.default_pw"))
        self.lbl_dec_pref.configure(text=self.i18n.t("common.prefix"))
        self.btn_run_dec.configure(text=self.i18n.t("sec.run_decrypt"))
        self.enc_table.refresh_i18n()
        self.dec_table.refresh_i18n()
        self.enc_out.refresh_i18n()
        self.dec_out.refresh_i18n()
        self.enc_opts.refresh_i18n()
        self.dec_opts.refresh_i18n()
