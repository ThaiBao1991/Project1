"""Split panel — all 7 PDFsam Split modes + Live Prefix Preview + Bookmark depth scan."""

from __future__ import annotations

import os
import re
import tkinter as tk
from tkinter import messagebox
from typing import Any

import customtkinter as ctk

from app.core.pdf_ops import estimate_split_count, split_pdf
from app.core.pdf_utils import inspect_pdf
from app.core.prefix_parser import preview_prefix
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame

SIZE_PRESETS = ["500 KB", "1 MB", "3 MB", "5 MB", "10 MB"]


def parse_size_to_bytes(text: str) -> int:
    m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*(KB|MB|GB|B)?\s*$", text or "", re.IGNORECASE)
    if not m:
        raise ValueError(f"Invalid split size: '{text}'. Example: 1 MB or 500 KB")
    val = float(m.group(1))
    unit = (m.group(2) or "KB").upper()
    mult = {"B": 1, "KB": 1024, "MB": 1024 * 1024, "GB": 1024 * 1024 * 1024}[unit]
    return max(1024, int(val * mult))


class SplitPanel(BasePanel):
    module_key = "split"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.lbl_desc = ctk.CTkLabel(self, text=self.i18n.t("split.desc"), font=("Segoe UI", 13), anchor="w")
        self.lbl_desc.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 6))
        scroll.grid_columnconfigure(0, weight=1)

        # Source PDF card
        src_card = ctk.CTkFrame(scroll, corner_radius=8)
        src_card.grid(row=0, column=0, sticky="ew", padx=6, pady=(0, 8))
        src_card.grid_columnconfigure(0, weight=1)

        self.src_picker = PathPickerFrame(
            src_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="file_open",
            dir_kind="input",
            label_key="common.input_file",
            on_change=self._on_source_changed,
        )
        self.src_picker.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))

        pw_row = ctk.CTkFrame(src_card, fg_color="transparent")
        pw_row.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.pw_var = tk.StringVar()
        self.lbl_pw = ctk.CTkLabel(pw_row, text=self.i18n.t("common.password"))
        self.lbl_pw.pack(side="left", padx=(0, 8))
        self.ent_pw = ctk.CTkEntry(pw_row, textvariable=self.pw_var, show="*", width=180)
        self.ent_pw.pack(side="left", padx=(0, 6))
        self.ent_pw.bind("<Return>", lambda _e: self._refresh_source_info())
        self.ent_pw.bind("<FocusOut>", lambda _e: self._refresh_source_info())

        self.btn_refresh_src = ctk.CTkButton(
            pw_row,
            text="↻",
            width=32,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            command=self._refresh_source_info,
        )
        self.btn_refresh_src.pack(side="left", padx=(0, 12))

        self.lbl_src_info = ctk.CTkLabel(pw_row, text="", text_color=("gray35", "gray70"))
        self.lbl_src_info.pack(side="left")

        # 7 Split Modes card
        mode_card = ctk.CTkFrame(scroll, corner_radius=8)
        mode_card.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 8))
        mode_card.grid_columnconfigure(1, weight=1)

        self.split_mode_var = tk.StringVar(value="BURST")
        self.n_pages_var = tk.StringVar(value="1")
        self.split_after_var = tk.StringVar(value="2-5")
        self.size_var = tk.StringVar(value="1 MB")
        self.bm_level_var = tk.StringVar(value="1")

        self._mode_radios: list[tuple[ctk.CTkRadioButton, str]] = []

        def _mk_radio(row: int, val: str):
            rb = ctk.CTkRadioButton(
                mode_card,
                text=self.i18n.t(f"split.mode.{val}"),
                variable=self.split_mode_var,
                value=val,
                command=self._update_mode_inputs,
            )
            rb.grid(row=row, column=0, sticky="w", padx=12, pady=4)
            self._mode_radios.append((rb, f"split.mode.{val}"))
            return rb

        _mk_radio(0, "BURST")

        _mk_radio(1, "NSPLIT")
        self.ent_npages = ctk.CTkEntry(mode_card, textvariable=self.n_pages_var, width=100)
        self.ent_npages.grid(row=1, column=1, sticky="w", padx=8, pady=3)

        _mk_radio(2, "EVEN")
        _mk_radio(3, "ODD")

        _mk_radio(4, "SPLIT")
        self.ent_split_after = ctk.CTkEntry(mode_card, textvariable=self.split_after_var, width=220)
        self.ent_split_after.grid(row=4, column=1, sticky="w", padx=8, pady=3)

        _mk_radio(5, "SIZE")
        self.cmb_size = ctk.CTkComboBox(mode_card, values=SIZE_PRESETS, variable=self.size_var, width=140)
        self.cmb_size.grid(row=5, column=1, sticky="w", padx=8, pady=3)

        _mk_radio(6, "BLEVEL")
        bm_box = ctk.CTkFrame(mode_card, fg_color="transparent")
        bm_box.grid(row=6, column=1, sticky="w", padx=8, pady=(3, 8))
        self.cmb_bm_level = ctk.CTkComboBox(bm_box, values=["1", "2", "3", "4"], variable=self.bm_level_var, width=80)
        self.cmb_bm_level.pack(side="left", padx=(0, 8))
        self.btn_scan_bm = ctk.CTkButton(bm_box, text=self.i18n.t("split.scan_bm"), width=110, command=self._scan_bookmarks)
        self.btn_scan_bm.pack(side="left")

        # Destination & Prefix card
        out_card = ctk.CTkFrame(scroll, corner_radius=8)
        out_card.grid(row=2, column=0, sticky="ew", padx=6, pady=(0, 8))
        out_card.grid_columnconfigure(0, weight=1)

        self.out_picker = PathPickerFrame(
            out_card,
            config=self.config_mgr,
            i18n=self.i18n,
            module_key=self.module_key,
            mode="folder",
            dir_kind="output",
            label_key="common.output_dir",
            allow_same_as_source=True,
        )
        self.out_picker.bind_source_getter(lambda: self.src_picker.path_var.get())
        self.out_picker.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 6))

        pref_row = ctk.CTkFrame(out_card, fg_color="transparent")
        pref_row.grid(row=1, column=0, sticky="ew", padx=12, pady=4)
        pref_row.grid_columnconfigure(1, weight=1)
        self.lbl_prefix = ctk.CTkLabel(pref_row, text=self.i18n.t("common.prefix"))
        self.lbl_prefix.grid(row=0, column=0, sticky="w", padx=(0, 8))
        self.prefix_var = tk.StringVar(value="pdfsam_")
        self.prefix_var.trace_add("write", lambda *_: self._update_prefix_preview())
        self.ent_prefix = ctk.CTkEntry(pref_row, textvariable=self.prefix_var)
        self.ent_prefix.grid(row=0, column=1, sticky="ew")
        self.ent_prefix.bind("<Button-3>", self._show_prefix_menu)

        chips = ctk.CTkFrame(out_card, fg_color="transparent")
        chips.grid(row=2, column=0, sticky="w", padx=12, pady=2)
        for token in ("[BASENAME]", "[CURRENTPAGE###]", "[FILENUMBER###]", "[TIMESTAMP]", "[BOOKMARK_NAME]"):
            ctk.CTkButton(
                chips,
                text=token,
                height=24,
                width=20,
                font=("Consolas", 11),
                fg_color=("gray82", "gray26"),
                text_color=("gray10", "gray95"),
                hover_color=("gray72", "gray35"),
                command=lambda tok=token: self._insert_token(tok),
            ).pack(side="left", padx=(0, 5))

        prev_row = ctk.CTkFrame(out_card, fg_color="transparent")
        prev_row.grid(row=3, column=0, sticky="ew", padx=12, pady=(2, 4))
        self.lbl_preview = ctk.CTkLabel(
            prev_row, text="", font=("Consolas", 12), text_color=("#1f6aa5", "#60a5fa"), anchor="w"
        )
        self.lbl_preview.pack(side="left")
        self.lbl_est_count = ctk.CTkLabel(
            prev_row, text="", font=("Segoe UI", 12, "bold"), text_color=("#047857", "#34d399"), anchor="e"
        )
        self.lbl_est_count.pack(side="right")

        self.out_opts = OutputOptionsBar(out_card, self.i18n)
        self.out_opts.grid(row=4, column=0, sticky="w", padx=12, pady=(2, 10))

        action_row = ctk.CTkFrame(self, fg_color="transparent")
        action_row.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.btn_run = ctk.CTkButton(
            action_row,
            text=self.i18n.t("split.run"),
            height=34,
            width=180,
            font=("Segoe UI", 13, "bold"),
            command=self._execute,
        )
        self.btn_run.pack(side="right")

        self._src_total_pages = 0
        self.n_pages_var.trace_add("write", lambda *_: self._update_est_count())
        self.split_after_var.trace_add("write", lambda *_: self._update_est_count())
        self.bm_level_var.trace_add("write", lambda *_: self._update_est_count())

        self._update_mode_inputs()
        self._update_prefix_preview()
        self.load_saved_options()

    def _show_prefix_menu(self, event) -> None:
        menu = tk.Menu(self, tearoff=0)
        for tok in ("[BASENAME]", "[CURRENTPAGE###]", "[FILENUMBER###]", "[TIMESTAMP]", "[BOOKMARK_NAME]"):
            menu.add_command(label=tok, command=lambda t=tok: self._insert_token(t))
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _on_source_changed(self, _path: str) -> None:
        self._update_prefix_preview()
        self._refresh_source_info()

    def _refresh_source_info(self) -> None:
        path = self.src_picker.path_var.get().strip()
        self._src_total_pages = 0
        if path and os.path.isfile(path):
            info = inspect_pdf(path, self.pw_var.get())
            if info.error:
                self.lbl_src_info.configure(text=info.error)
            else:
                self._src_total_pages = info.page_count
                self.lbl_src_info.configure(
                    text=self.i18n.t(
                        "split.src_info",
                        pages=info.page_count,
                        ver=info.pdf_version or "-",
                        depth=info.max_bookmark_depth,
                    )
                )
        else:
            self.lbl_src_info.configure(text="")
        self._update_est_count()

    def _update_est_count(self) -> None:
        if self._src_total_pages <= 0:
            self.lbl_est_count.configure(text="")
            return
        try:
            n_val = int(self.n_pages_var.get() or 1)
        except ValueError:
            n_val = 1
        est = estimate_split_count(
            self._src_total_pages,
            self.split_mode_var.get(),
            n_pages=n_val,
            split_after=self.split_after_var.get(),
        )
        self.lbl_est_count.configure(
            text=self.i18n.t("split.est_files", n=est) if est is not None else ""
        )

    def _insert_token(self, token: str) -> None:
        cur = self.prefix_var.get()
        if cur == "pdfsam_":
            self.prefix_var.set(f"{token}_")
        else:
            self.prefix_var.set(f"{cur}{token}")

    def _update_prefix_preview(self) -> None:
        src = self.src_picker.path_var.get().strip()
        base = os.path.splitext(os.path.basename(src))[0] if src else "Document"
        sample = preview_prefix(self.prefix_var.get(), sample_base=base, mode="split")
        self.lbl_preview.configure(text=f"{self.i18n.t('common.preview')} {sample}")

    def _update_mode_inputs(self) -> None:
        m = self.split_mode_var.get()
        self.ent_npages.configure(state="normal" if m == "NSPLIT" else "disabled")
        self.ent_split_after.configure(state="normal" if m == "SPLIT" else "disabled")
        self.cmb_size.configure(state="normal" if m == "SIZE" else "disabled")
        self.cmb_bm_level.configure(state="normal" if m == "BLEVEL" else "disabled")
        self.btn_scan_bm.configure(state="normal" if m == "BLEVEL" else "disabled")
        if hasattr(self, "lbl_est_count"):
            self._update_est_count()

    def _scan_bookmarks(self) -> None:
        src = self.src_picker.path_var.get().strip()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        info = inspect_pdf(src, self.pw_var.get())
        if info.error:
            messagebox.showerror(self.i18n.t("common.error"), info.error)
            return
        depth = info.max_bookmark_depth
        if depth <= 0:
            messagebox.showinfo(self.i18n.t("common.warning"), self.i18n.t("msg.no_bookmarks"))
            return
        vals = [str(i) for i in range(1, depth + 1)]
        self.cmb_bm_level.configure(values=vals)
        self.bm_level_var.set("1")
        self._refresh_source_info()

    def _execute(self) -> None:
        src = self.src_picker.path_var.get().strip()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        out_dir = self.out_picker.get_effective_path()
        if not out_dir:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_dir"))
            return

        mode = self.split_mode_var.get()
        try:
            n_pages = int(self.n_pages_var.get() or 1)
            size_bytes = parse_size_to_bytes(self.size_var.get()) if mode == "SIZE" else 1048576
            bm_level = int(self.bm_level_var.get() or 1)
        except Exception as exc:
            messagebox.showerror(self.i18n.t("common.error"), str(exc))
            return

        overwrite = self.out_opts.get_overwrite()
        if not self.confirm_overwrite_dir(out_dir, overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, src, "input")
        if not self.out_picker.is_same_as_source():
            self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        self.save_options()

        pw = self.pw_var.get()
        prefix = self.prefix_var.get()
        split_after = self.split_after_var.get()
        compressed = self.out_opts.get_compressed()
        pdf_version = self.out_opts.get_pdf_version()

        def _work(ctx):
            return split_pdf(
                input_path=src,
                output_dir=out_dir,
                split_mode=mode,
                password=pw,
                prefix=prefix,
                n_pages=n_pages,
                split_after=split_after,
                size_bytes=size_bytes,
                bookmark_level=bm_level,
                overwrite=overwrite,
                compressed=compressed,
                pdf_version=pdf_version,
                ctx=ctx,
            )

        def _done(res):
            first_file = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first_file, folder_path=res["output_dir"])

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "source_path": self.src_picker.path_var.get(),
            "split_mode": self.split_mode_var.get(),
            "n_pages": self.n_pages_var.get(),
            "split_after": self.split_after_var.get(),
            "size": self.size_var.get(),
            "bm_level": self.bm_level_var.get(),
            "same_as_source": self.out_picker.is_same_as_source(),
            "output_dir": self.out_picker.path_var.get(),
            "prefix": self.prefix_var.get(),
            "output_options": self.out_opts.get_state(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("source_path"):
            self.src_picker.set_path(data["source_path"])
        if data.get("split_mode"):
            self.split_mode_var.set(data["split_mode"])
        if data.get("n_pages"):
            self.n_pages_var.set(str(data["n_pages"]))
        if data.get("split_after"):
            self.split_after_var.set(str(data["split_after"]))
        if data.get("size"):
            self.size_var.set(str(data["size"]))
        if data.get("bm_level"):
            self.bm_level_var.set(str(data["bm_level"]))
        if "same_as_source" in data:
            self.out_picker.set_same_mode(bool(data["same_as_source"]))
        if data.get("output_dir"):
            self.out_picker.set_path(data["output_dir"])
        if "prefix" in data:
            self.prefix_var.set(str(data["prefix"]))
        if isinstance(data.get("output_options"), dict):
            self.out_opts.set_state(data["output_options"])
        self._update_mode_inputs()
        self._update_prefix_preview()
        self._refresh_source_info()

    def refresh_i18n(self) -> None:
        self.lbl_desc.configure(text=self.i18n.t("split.desc"))
        self.lbl_pw.configure(text=self.i18n.t("common.password"))
        self.lbl_prefix.configure(text=self.i18n.t("common.prefix"))
        self.btn_scan_bm.configure(text=self.i18n.t("split.scan_bm"))
        self.btn_run.configure(text=self.i18n.t("split.run"))
        for rb, key in self._mode_radios:
            rb.configure(text=self.i18n.t(key))
        self.src_picker.refresh_i18n()
        self.out_picker.refresh_i18n()
        self.out_opts.refresh_i18n()
        self._update_prefix_preview()
        self._refresh_source_info()
