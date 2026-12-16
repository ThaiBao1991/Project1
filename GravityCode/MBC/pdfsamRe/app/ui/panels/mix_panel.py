"""Alternate Mix panel — 100% compatible with PDFsam Mix 0.2.0 + Swap & page badges."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox
from typing import Any

import customtkinter as ctk

from app.core.pdf_ops import alternate_mix_pdfs
from app.core.pdf_utils import inspect_pdf
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame


class MixPanel(BasePanel):
    module_key = "mix"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)

        self._pages1 = 0
        self._pages2 = 0

        self.lbl_desc = ctk.CTkLabel(self, text=self.i18n.t("mix.desc"), font=("Segoe UI", 13), anchor="w")
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        # Inputs card
        in_card = ctk.CTkFrame(self, corner_radius=8)
        in_card.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 8))
        in_card.grid_columnconfigure(0, weight=1)

        self.file1_picker = PathPickerFrame(
            in_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_open",
            dir_kind="input",
            label_key="mix.file1",
            on_change=self._on_file1_changed,
        )
        self.file1_picker.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 2))

        pw1_row = ctk.CTkFrame(in_card, fg_color="transparent")
        pw1_row.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 6))
        self.pw1_var = tk.StringVar()
        self.lbl_pw1 = ctk.CTkLabel(pw1_row, text=self.i18n.t("common.password"))
        self.lbl_pw1.pack(side="left", padx=(0, 8))
        e1 = ctk.CTkEntry(pw1_row, textvariable=self.pw1_var, show="*", width=160)
        e1.pack(side="left", padx=(0, 12))
        e1.bind("<FocusOut>", lambda _e: self._refresh_file_badges())
        e1.bind("<Return>", lambda _e: self._refresh_file_badges())
        self.lbl_info1 = ctk.CTkLabel(pw1_row, text="", text_color=("gray35", "gray70"))
        self.lbl_info1.pack(side="left")

        self.btn_swap = ctk.CTkButton(
            in_card,
            text=self.i18n.t("mix.swap"),
            width=150,
            height=26,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            hover_color=("gray70", "gray36"),
            command=self._swap_files,
        )
        self.btn_swap.grid(row=2, column=0, sticky="w", padx=12, pady=2)

        self.file2_picker = PathPickerFrame(
            in_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_open",
            dir_kind="input",
            label_key="mix.file2",
            on_change=lambda _p: self._refresh_file_badges(),
        )
        self.file2_picker.grid(row=3, column=0, sticky="ew", padx=12, pady=(6, 2))

        pw2_row = ctk.CTkFrame(in_card, fg_color="transparent")
        pw2_row.grid(row=4, column=0, sticky="ew", padx=12, pady=(0, 10))
        self.pw2_var = tk.StringVar()
        self.lbl_pw2 = ctk.CTkLabel(pw2_row, text=self.i18n.t("common.password"))
        self.lbl_pw2.pack(side="left", padx=(0, 8))
        e2 = ctk.CTkEntry(pw2_row, textvariable=self.pw2_var, show="*", width=160)
        e2.pack(side="left", padx=(0, 12))
        e2.bind("<FocusOut>", lambda _e: self._refresh_file_badges())
        e2.bind("<Return>", lambda _e: self._refresh_file_badges())
        self.lbl_info2 = ctk.CTkLabel(pw2_row, text="", text_color=("gray35", "gray70"))
        self.lbl_info2.pack(side="left")

        # Mix Options card
        mix_card = ctk.CTkFrame(self, corner_radius=8)
        mix_card.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 8))
        mix_card.grid_columnconfigure(1, weight=1)

        self.rev1_var = tk.BooleanVar(value=False)
        self.rev2_var = tk.BooleanVar(value=False)
        self.step1_var = tk.StringVar(value="1")
        self.step2_var = tk.StringVar(value="1")

        self.chk_rev1 = ctk.CTkCheckBox(
            mix_card, text=self.i18n.t("mix.rev1"), variable=self.rev1_var, command=self._update_seq_preview
        )
        self.chk_rev1.grid(row=0, column=0, sticky="w", padx=12, pady=(10, 4))
        self.chk_rev2 = ctk.CTkCheckBox(
            mix_card, text=self.i18n.t("mix.rev2"), variable=self.rev2_var, command=self._update_seq_preview
        )
        self.chk_rev2.grid(row=0, column=1, sticky="w", padx=12, pady=(10, 4))

        s1_row = ctk.CTkFrame(mix_card, fg_color="transparent")
        s1_row.grid(row=1, column=0, sticky="w", padx=12, pady=4)
        self.lbl_step1 = ctk.CTkLabel(s1_row, text=self.i18n.t("mix.step1"))
        self.lbl_step1.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(s1_row, textvariable=self.step1_var, width=64).pack(side="left")

        s2_row = ctk.CTkFrame(mix_card, fg_color="transparent")
        s2_row.grid(row=1, column=1, sticky="w", padx=12, pady=4)
        self.lbl_step2 = ctk.CTkLabel(s2_row, text=self.i18n.t("mix.step2"))
        self.lbl_step2.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(s2_row, textvariable=self.step2_var, width=64).pack(side="left")

        self.step1_var.trace_add("write", lambda *_: self._update_seq_preview())
        self.step2_var.trace_add("write", lambda *_: self._update_seq_preview())

        self.lbl_seq = ctk.CTkLabel(
            mix_card, text="", font=("Consolas", 12), text_color=("#1f6aa5", "#60a5fa"), anchor="w"
        )
        self.lbl_seq.grid(row=2, column=0, sticky="ew", padx=12, pady=(2, 10))
        self.lbl_total_est = ctk.CTkLabel(
            mix_card, text="", font=("Segoe UI", 12, "bold"), text_color=("#047857", "#34d399"), anchor="e"
        )
        self.lbl_total_est.grid(row=2, column=1, sticky="e", padx=12, pady=(2, 10))

        # Output card
        out_card = ctk.CTkFrame(self, corner_radius=8)
        out_card.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 8))
        out_card.grid_columnconfigure(0, weight=1)

        self.out_picker = PathPickerFrame(
            out_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_save",
            dir_kind="output",
            label_key="common.output_file",
            default_filename="mixed_document.pdf",
        )
        self.out_picker.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))

        self.out_opts = OutputOptionsBar(out_card, self.i18n)
        self.out_opts.grid(row=1, column=0, sticky="w", padx=12, pady=(4, 10))

        action_row = ctk.CTkFrame(self, fg_color="transparent")
        action_row.grid(row=4, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.btn_run = ctk.CTkButton(
            action_row,
            text=self.i18n.t("mix.run"),
            height=34,
            width=180,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right")

        self._update_seq_preview()
        self.load_saved_options()

    def _on_file1_changed(self, path: str) -> None:
        if path:
            self.out_picker.suggest_output_for_source(path)
        self._refresh_file_badges()

    def _refresh_file_badges(self) -> None:
        counts = [0, 0]
        for idx, (picker, pw_var, lbl) in enumerate(
            (
                (self.file1_picker, self.pw1_var, self.lbl_info1),
                (self.file2_picker, self.pw2_var, self.lbl_info2),
            )
        ):
            p = picker.path_var.get().strip()
            if p and os.path.isfile(p):
                info = inspect_pdf(p, pw_var.get())
                if info.error:
                    lbl.configure(text=info.error)
                else:
                    counts[idx] = info.page_count
                    lbl.configure(text=self.i18n.t("mix.pages_badge", pages=info.page_count, ver=info.pdf_version or "-"))
            else:
                lbl.configure(text="")
        self._pages1, self._pages2 = counts
        if self._pages1 > 0 and self._pages2 > 0:
            self.lbl_total_est.configure(text=self.i18n.t("mix.total_est", total=self._pages1 + self._pages2))
        else:
            self.lbl_total_est.configure(text="")

    def _swap_files(self) -> None:
        p1, p2 = self.file1_picker.path_var.get(), self.file2_picker.path_var.get()
        w1, w2 = self.pw1_var.get(), self.pw2_var.get()
        self.file1_picker.set_path(p2)
        self.file2_picker.set_path(p1)
        self.pw1_var.set(w2)
        self.pw2_var.set(w1)
        self._refresh_file_badges()

    def _update_seq_preview(self) -> None:
        try:
            s1 = max(1, int(self.step1_var.get() or 1))
            s2 = max(1, int(self.step2_var.get() or 1))
        except ValueError:
            s1, s2 = 1, 1
        a_lbl = "A(end)" if self.rev1_var.get() else "A1"
        b_lbl = "B(end)" if self.rev2_var.get() else "B1"
        seq = [f"A{i + 1}" if not self.rev1_var.get() else f"A(n-{i})" for i in range(min(s1, 3))]
        seq += [f"B{i + 1}" if not self.rev2_var.get() else f"B(n-{i})" for i in range(min(s2, 3))]
        self.lbl_seq.configure(
            text=self.i18n.t("mix.seq_preview", seq=", ".join(seq), a=a_lbl, b=b_lbl)
        )

    def _execute(self) -> None:
        f1 = self.file1_picker.path_var.get().strip()
        f2 = self.file2_picker.path_var.get().strip()
        out_path = self.out_picker.get_effective_path()
        if not f1 or not os.path.isfile(f1) or not f2 or not os.path.isfile(f2):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_two_pdfs"))
            return
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return
        try:
            s1 = int(self.step1_var.get() or 1)
            s2 = int(self.step2_var.get() or 1)
        except ValueError:
            messagebox.showerror(self.i18n.t("common.error"), self.i18n.t("msg.need_int_step"))
            return

        overwrite = self.out_opts.get_overwrite()
        if not self.confirm_overwrite([out_path], overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, f1, "input")
        self.config_mgr.set_module_dir(self.module_key, out_path, "output")
        self.save_options()

        pw1, pw2 = self.pw1_var.get(), self.pw2_var.get()
        rev1, rev2 = bool(self.rev1_var.get()), bool(self.rev2_var.get())
        compressed = self.out_opts.get_compressed()
        pdf_version = self.out_opts.get_pdf_version()

        def _work(ctx):
            return alternate_mix_pdfs(
                file1=f1,
                file2=f2,
                output_path=out_path,
                password1=pw1,
                password2=pw2,
                reverse_first=rev1,
                reverse_second=rev2,
                step1=s1,
                step2=s2,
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
            "file1": self.file1_picker.path_var.get(),
            "file2": self.file2_picker.path_var.get(),
            "rev1": bool(self.rev1_var.get()),
            "rev2": bool(self.rev2_var.get()),
            "step1": self.step1_var.get(),
            "step2": self.step2_var.get(),
            "output_path": self.out_picker.path_var.get(),
            "output_options": self.out_opts.get_state(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("file1"):
            self.file1_picker.set_path(data["file1"])
        if data.get("file2"):
            self.file2_picker.set_path(data["file2"])
        if "rev1" in data:
            self.rev1_var.set(bool(data["rev1"]))
        if "rev2" in data:
            self.rev2_var.set(bool(data["rev2"]))
        if data.get("step1"):
            self.step1_var.set(str(data["step1"]))
        if data.get("step2"):
            self.step2_var.set(str(data["step2"]))
        if data.get("output_path"):
            self.out_picker.set_path(data["output_path"])
        if isinstance(data.get("output_options"), dict):
            self.out_opts.set_state(data["output_options"])
        self._update_seq_preview()
        self._refresh_file_badges()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("mix.desc"))
        self.lbl_pw1.configure(text=self.i18n.t("common.password"))
        self.lbl_pw2.configure(text=self.i18n.t("common.password"))
        self.btn_swap.configure(text=self.i18n.t("mix.swap"))
        self.chk_rev1.configure(text=self.i18n.t("mix.rev1"))
        self.chk_rev2.configure(text=self.i18n.t("mix.rev2"))
        self.lbl_step1.configure(text=self.i18n.t("mix.step1"))
        self.lbl_step2.configure(text=self.i18n.t("mix.step2"))
        self.btn_run.configure(text=self.i18n.t("mix.run"))
        self.file1_picker.refresh_i18n()
        self.file2_picker.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
        self._update_seq_preview()
        self._refresh_file_badges()
