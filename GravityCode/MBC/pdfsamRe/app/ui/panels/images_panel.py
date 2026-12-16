"""PDF <-> Images conversion panel (PDF to PNG/JPG/WebP & Images to PDF)."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Any

import customtkinter as ctk

from app.core.extra_ops import images_to_pdf, pdf_to_images
from app.core.pdf_utils import format_bytes
from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.dnd_helper import enable_file_drop
from app.ui.widgets.path_picker import OutputOptionsBar, PathPickerFrame
from app.ui.widgets.pdf_table import apply_treeview_theme

IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff")


class ImagesPanel(BasePanel):
    module_key = "images"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._img_paths: list[str] = []
        self._active_tab = "pdf2img"

        self.seg_tabs = ctk.CTkSegmentedButton(
            self,
            values=[self.i18n.t("img.tab_pdf2img"), self.i18n.t("img.tab_img2pdf")],
            command=self._on_tab_selected,
        )
        self.seg_tabs.grid(row=0, column=0, sticky="w", padx=12, pady=(8, 4))

        self.stack = ctk.CTkFrame(self, fg_color="transparent")
        self.stack.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 8))
        self.stack.grid_columnconfigure(0, weight=1)
        self.stack.grid_rowconfigure(0, weight=1)

        self.frm_p2i = ctk.CTkFrame(self.stack, fg_color="transparent")
        self.frm_i2p = ctk.CTkFrame(self.stack, fg_color="transparent")
        self.frm_p2i.grid(row=0, column=0, sticky="nsew")
        self.frm_i2p.grid(row=0, column=0, sticky="nsew")

        self._build_pdf2img_tab(self.frm_p2i)
        self._build_img2pdf_tab(self.frm_i2p)
        self._switch_tab("pdf2img")
        self.apply_theme()
        self.load_saved_options()

    def _on_tab_selected(self, label: str) -> None:
        if label == self.i18n.t("img.tab_img2pdf"):
            self._switch_tab("img2pdf")
        else:
            self._switch_tab("pdf2img")

    def _switch_tab(self, tab_id: str) -> None:
        self._active_tab = tab_id
        if tab_id == "img2pdf":
            self.frm_i2p.tkraise()
            self.seg_tabs.set(self.i18n.t("img.tab_img2pdf"))
        else:
            self.frm_p2i.tkraise()
            self.seg_tabs.set(self.i18n.t("img.tab_pdf2img"))

    def _build_pdf2img_tab(self, parent) -> None:
        parent.grid_columnconfigure(0, weight=1)

        card = ctk.CTkFrame(parent, corner_radius=8)
        card.grid(row=0, column=0, sticky="ew", padx=6, pady=6)
        card.grid_columnconfigure(0, weight=1)

        self.p2i_src = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key,
            mode="file_open", dir_kind="input", label_key="common.input_file",
        )
        self.p2i_src.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))

        row1 = ctk.CTkFrame(card, fg_color="transparent")
        row1.grid(row=1, column=0, sticky="ew", padx=12, pady=4)
        self.p2i_pw_var = tk.StringVar()
        self.p2i_pages_var = tk.StringVar(value="All")
        self.lbl_p2i_pw = ctk.CTkLabel(row1, text=self.i18n.t("common.password"))
        self.lbl_p2i_pw.pack(side="left", padx=(0, 6))
        ctk.CTkEntry(row1, textvariable=self.p2i_pw_var, show="*", width=150).pack(side="left", padx=(0, 18))
        self.lbl_p2i_pages = ctk.CTkLabel(row1, text=self.i18n.t("img.pages"))
        self.lbl_p2i_pages.pack(side="left", padx=(0, 6))
        ctk.CTkEntry(row1, textvariable=self.p2i_pages_var, width=160).pack(side="left")

        row2 = ctk.CTkFrame(card, fg_color="transparent")
        row2.grid(row=2, column=0, sticky="ew", padx=12, pady=4)
        self.p2i_fmt_var = tk.StringVar(value="png")
        self.p2i_dpi_var = tk.StringVar(value="150")
        self.p2i_q_var = tk.StringVar(value="90")

        self.lbl_p2i_fmt = ctk.CTkLabel(row2, text=self.i18n.t("img.format"))
        self.lbl_p2i_fmt.pack(side="left", padx=(0, 6))
        ctk.CTkOptionMenu(row2, values=["png", "jpg", "webp"], variable=self.p2i_fmt_var, width=90).pack(
            side="left", padx=(0, 16)
        )
        self.lbl_p2i_dpi = ctk.CTkLabel(row2, text=self.i18n.t("img.dpi"))
        self.lbl_p2i_dpi.pack(side="left", padx=(0, 6))
        ctk.CTkComboBox(row2, values=["72", "150", "200", "300"], variable=self.p2i_dpi_var, width=85).pack(
            side="left", padx=(0, 16)
        )
        self.lbl_p2i_q = ctk.CTkLabel(row2, text=self.i18n.t("img.quality"))
        self.lbl_p2i_q.pack(side="left", padx=(0, 6))
        ctk.CTkEntry(row2, textvariable=self.p2i_q_var, width=60).pack(side="left")

        self.p2i_out = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key,
            mode="folder", dir_kind="output", label_key="common.output_dir",
        )
        self.p2i_out.grid(row=3, column=0, sticky="ew", padx=12, pady=4)

        row3 = ctk.CTkFrame(card, fg_color="transparent")
        row3.grid(row=4, column=0, sticky="ew", padx=12, pady=(4, 10))
        self.p2i_prefix_var = tk.StringVar(value="[BASENAME]_p[CURRENTPAGE###]")
        self.lbl_p2i_pref = ctk.CTkLabel(row3, text=self.i18n.t("common.prefix"))
        self.lbl_p2i_pref.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(row3, textvariable=self.p2i_prefix_var, width=260).pack(side="left", padx=(0, 16))
        self.p2i_opts = OutputOptionsBar(row3, self.i18n, show_compress=False, show_version=False)
        self.p2i_opts.pack(side="left")

        self.btn_run_p2i = ctk.CTkButton(
            parent,
            text=self.i18n.t("img.run_p2i"),
            height=34,
            width=180,
            font=("Segoe UI", 13, "bold"),
            command=self._run_pdf2img,
        )
        self.btn_run_p2i.grid(row=1, column=0, sticky="e", padx=6, pady=6)

    def _build_img2pdf_tab(self, parent) -> None:
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_rowconfigure(1, weight=1)

        tb = ctk.CTkFrame(parent, fg_color="transparent")
        tb.grid(row=0, column=0, sticky="ew", padx=6, pady=(6, 4))
        self.btn_add_img = ctk.CTkButton(tb, text=self.i18n.t("table.add"), width=90, command=self._add_images_dialog)
        self.btn_add_img.pack(side="left", padx=(0, 6))
        self.btn_add_img_dir = ctk.CTkButton(
            tb, text=self.i18n.t("table.add_dir"), width=98, fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=self._add_images_dir_dialog,
        )
        self.btn_add_img_dir.pack(side="left", padx=(0, 6))
        self.btn_img_up = ctk.CTkButton(
            tb, text=self.i18n.t("table.up"), width=54, fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=lambda: self._move_img(-1),
        )
        self.btn_img_up.pack(side="left", padx=(0, 6))
        self.btn_img_dn = ctk.CTkButton(
            tb, text=self.i18n.t("table.down"), width=62, fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=lambda: self._move_img(1),
        )
        self.btn_img_dn.pack(side="left", padx=(0, 6))
        self.btn_img_rm = ctk.CTkButton(
            tb, text=self.i18n.t("table.remove"), width=64, fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=self._remove_img,
        )
        self.btn_img_rm.pack(side="left", padx=(0, 6))
        self.btn_img_clr = ctk.CTkButton(
            tb, text=self.i18n.t("table.clear"), width=70, fg_color=("gray80", "gray27"), text_color=("gray10", "gray95"),
            command=self._clear_imgs,
        )
        self.btn_img_clr.pack(side="left")

        tree_wrap = ctk.CTkFrame(parent, fg_color="transparent")
        tree_wrap.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 6))
        tree_wrap.grid_columnconfigure(0, weight=1)
        tree_wrap.grid_rowconfigure(0, weight=1)

        self.img_tree = ttk.Treeview(
            tree_wrap,
            columns=("idx", "name", "path", "size"),
            show="headings",
            style="Pdfsam.Treeview",
            height=6,
        )
        self.img_tree.heading("idx", text="#")
        self.img_tree.heading("name", text=self.i18n.t("table.col.name"))
        self.img_tree.heading("path", text=self.i18n.t("table.col.path"))
        self.img_tree.heading("size", text=self.i18n.t("table.col.size"))
        self.img_tree.column("idx", width=40, anchor="center")
        self.img_tree.column("name", width=180, anchor="w")
        self.img_tree.column("path", width=360, anchor="w")
        self.img_tree.column("size", width=90, anchor="e")
        vsb = ttk.Scrollbar(tree_wrap, orient="vertical", command=self.img_tree.yview)
        self.img_tree.configure(yscrollcommand=vsb.set)
        self.img_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        enable_file_drop(self.img_tree, self._add_image_paths)

        self._img_drag_idx: int | None = None
        self._img_drag_y: int = 0
        self._img_drag_moved: bool = False
        self.img_tree.bind("<Alt-Up>", lambda _e: self._move_img(-1))
        self.img_tree.bind("<Alt-Down>", lambda _e: self._move_img(1))
        self.img_tree.bind("<Double-1>", self._open_selected_img)
        self.img_tree.bind("<ButtonPress-1>", self._on_img_press)
        self.img_tree.bind("<B1-Motion>", self._on_img_drag)
        self.img_tree.bind("<ButtonRelease-1>", self._on_img_release)

        card = ctk.CTkFrame(parent, corner_radius=8)
        card.grid(row=2, column=0, sticky="ew", padx=6, pady=(0, 6))
        card.grid_columnconfigure(0, weight=1)

        row_sz = ctk.CTkFrame(card, fg_color="transparent")
        row_sz.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))
        self.page_size_var = tk.StringVar(value="original")
        self.margin_var = tk.StringVar(value="0")
        self.lbl_psize = ctk.CTkLabel(row_sz, text=self.i18n.t("img.page_size"))
        self.lbl_psize.pack(side="left", padx=(0, 8))
        ctk.CTkOptionMenu(
            row_sz,
            values=["original", "a4_portrait", "a4_landscape", "letter_portrait", "letter_landscape"],
            variable=self.page_size_var,
            width=160,
        ).pack(side="left", padx=(0, 18))
        self.lbl_margin = ctk.CTkLabel(row_sz, text=self.i18n.t("img.margin"))
        self.lbl_margin.pack(side="left", padx=(0, 8))
        ctk.CTkEntry(row_sz, textvariable=self.margin_var, width=70).pack(side="left")

        self.i2p_out = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key=self.module_key,
            mode="file_save", dir_kind="output", label_key="common.output_file", default_filename="images_merged.pdf",
        )
        self.i2p_out.grid(row=1, column=0, sticky="ew", padx=12, pady=4)

        self.i2p_opts = OutputOptionsBar(card, self.i18n, show_compress=False, show_version=False)
        self.i2p_opts.grid(row=2, column=0, sticky="w", padx=12, pady=(2, 8))

        self.btn_run_i2p = ctk.CTkButton(
            parent,
            text=self.i18n.t("img.run_i2p"),
            height=34,
            width=190,
            font=("Segoe UI", 13, "bold"),
            command=self._run_img2pdf,
        )
        self.btn_run_i2p.grid(row=3, column=0, sticky="e", padx=6, pady=(0, 2))

    def _add_image_paths(self, paths: list[str]) -> None:
        added: list[str] = []
        for p in paths:
            if os.path.isdir(p):
                for fn in sorted(os.listdir(p)):
                    fp = os.path.join(p, fn)
                    if os.path.isfile(fp) and fn.lower().endswith(IMAGE_EXTS):
                        added.append(fp)
            elif os.path.isfile(p) and p.lower().endswith(IMAGE_EXTS):
                added.append(p)
        if added:
            self.config_mgr.set_module_dir(self.module_key, added[0], "input")
            self._img_paths.extend(added)
            self._refresh_img_tree()

    def _add_images_dialog(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        files = filedialog.askopenfilenames(
            initialdir=init_dir,
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp *.bmp *.tif *.tiff")],
        )
        if files:
            self._add_image_paths(list(files))

    def _add_images_dir_dialog(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        folder = filedialog.askdirectory(initialdir=init_dir)
        if folder:
            self._add_image_paths([folder])

    def _open_selected_img(self, _event=None) -> None:
        sel = [int(i) for i in self.img_tree.selection()]
        if sel and 0 <= sel[0] < len(self._img_paths):
            p = self._img_paths[sel[0]]
            if os.path.isfile(p):
                os.startfile(p)

    def _on_img_press(self, event) -> None:
        row_id = self.img_tree.identify_row(event.y)
        self._img_drag_idx = int(row_id) if row_id else None
        self._img_drag_y = event.y
        self._img_drag_moved = False

    def _on_img_drag(self, event) -> None:
        if self._img_drag_idx is not None and not self._img_drag_moved and abs(event.y - self._img_drag_y) >= 8:
            self._img_drag_moved = True

    def _on_img_release(self, event) -> None:
        if self._img_drag_moved and self._img_drag_idx is not None:
            target_id = self.img_tree.identify_row(event.y)
            if target_id:
                dst = int(target_id)
                src = self._img_drag_idx
                if 0 <= src < len(self._img_paths) and 0 <= dst < len(self._img_paths) and src != dst:
                    item = self._img_paths.pop(src)
                    self._img_paths.insert(dst, item)
                    self._refresh_img_tree(select_idx=dst)
        self._img_drag_idx = None
        self._img_drag_moved = False

    def _move_img(self, delta: int) -> None:
        sel = [int(i) for i in self.img_tree.selection()]
        if not sel:
            return
        idx = sel[0]
        new_idx = idx + delta
        if 0 <= new_idx < len(self._img_paths):
            self._img_paths[idx], self._img_paths[new_idx] = self._img_paths[new_idx], self._img_paths[idx]
            self._refresh_img_tree(select_idx=new_idx)

    def _remove_img(self) -> None:
        sel = {int(i) for i in self.img_tree.selection()}
        self._img_paths = [p for i, p in enumerate(self._img_paths) if i not in sel]
        self._refresh_img_tree()

    def _clear_imgs(self) -> None:
        self._img_paths.clear()
        self._refresh_img_tree()

    def _refresh_img_tree(self, select_idx: int | None = None) -> None:
        self.img_tree.delete(*self.img_tree.get_children())
        for i, p in enumerate(self._img_paths):
            sz = os.path.getsize(p) if os.path.isfile(p) else 0
            self.img_tree.insert("", "end", iid=str(i), values=(i + 1, os.path.basename(p), p, format_bytes(sz)))
        if select_idx is not None and 0 <= select_idx < len(self._img_paths):
            self.img_tree.selection_set(str(select_idx))

    def _run_pdf2img(self) -> None:
        src = self.p2i_src.path_var.get().strip()
        out_dir = self.p2i_out.get_effective_path()
        if not src or not os.path.isfile(src):
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_valid_source"))
            return
        if not out_dir:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_dir"))
            return
        try:
            dpi = int(self.p2i_dpi_var.get() or 150)
            q = int(self.p2i_q_var.get() or 90)
        except ValueError:
            messagebox.showerror(self.i18n.t("common.error"), self.i18n.t("msg.need_int_dpi_q"))
            return

        overwrite = self.p2i_opts.get_overwrite()
        if overwrite and self.config_mgr.get("ask_overwrite_confirm", True) and os.path.isdir(out_dir):
            ext = f".{self.p2i_fmt_var.get()}"
            if any(fn.lower().endswith(ext) for fn in os.listdir(out_dir)):
                if not messagebox.askyesno(
                    self.i18n.t("common.confirm_overwrite_title"),
                    self.i18n.t("common.confirm_overwrite_dir_msg", folder=out_dir),
                ):
                    return

        self.config_mgr.set_module_dir(self.module_key, src, "input")
        self.config_mgr.set_module_dir(self.module_key, out_dir, "output")
        self.save_options()

        pw = self.p2i_pw_var.get()
        pages = self.p2i_pages_var.get()
        fmt = self.p2i_fmt_var.get()
        prefix = self.p2i_prefix_var.get()

        def _work(ctx):
            return pdf_to_images(
                input_path=src,
                output_dir=out_dir,
                password=pw,
                page_selection=pages,
                img_format=fmt,
                dpi=dpi,
                jpeg_quality=q,
                prefix=prefix,
                overwrite=overwrite,
                ctx=ctx,
            )

        def _done(res):
            first = res["output_files"][0] if res.get("output_files") else ""
            self.app.set_last_output(file_path=first, folder_path=res["output_dir"])

        self.run_task(_work, on_done=_done)

    def _run_img2pdf(self) -> None:
        if not self._img_paths:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_images"))
            return
        out_path = self.i2p_out.get_effective_path()
        if not out_path:
            messagebox.showwarning(self.i18n.t("common.warning"), self.i18n.t("msg.need_output_file"))
            return
        try:
            margin_mm = float(self.margin_var.get() or 0)
        except ValueError:
            messagebox.showerror(self.i18n.t("common.error"), self.i18n.t("msg.need_num_margin"))
            return

        overwrite = self.i2p_opts.get_overwrite()
        if not self.confirm_overwrite([out_path], overwrite):
            return

        self.config_mgr.set_module_dir(self.module_key, out_path, "output")
        self.save_options()
        imgs = list(self._img_paths)
        psize = self.page_size_var.get()

        def _work(ctx):
            return images_to_pdf(
                image_paths=imgs,
                output_path=out_path,
                page_size=psize,
                margin_mm=margin_mm,
                overwrite=overwrite,
                ctx=ctx,
            )

        def _done(res):
            self.app.set_last_output(file_path=res["output_path"], folder_path=os.path.dirname(res["output_path"]))

        self.run_task(_work, on_done=_done)

    def get_state(self) -> dict[str, Any]:
        return {
            "active_tab": self._active_tab,
            "p2i_fmt": self.p2i_fmt_var.get(),
            "p2i_dpi": self.p2i_dpi_var.get(),
            "p2i_out": self.p2i_out.path_var.get(),
            "i2p_size": self.page_size_var.get(),
            "i2p_out": self.i2p_out.path_var.get(),
        }

    def set_state(self, data: dict[str, Any]) -> None:
        if data.get("active_tab") in ("pdf2img", "img2pdf"):
            self._switch_tab(data["active_tab"])
        if data.get("p2i_fmt"):
            self.p2i_fmt_var.set(data["p2i_fmt"])
        if data.get("p2i_dpi"):
            self.p2i_dpi_var.set(str(data["p2i_dpi"]))
        if data.get("p2i_out"):
            self.p2i_out.set_path(data["p2i_out"])
        if data.get("i2p_size"):
            self.page_size_var.set(data["i2p_size"])
        if data.get("i2p_out"):
            self.i2p_out.set_path(data["i2p_out"])

    def export_job_profile(self) -> dict[str, Any]:
        data = self.get_state()
        data["p2i_src"] = self.p2i_src.path_var.get()
        data["images"] = list(self._img_paths)
        return data

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)
        if data.get("p2i_src"):
            self.p2i_src.set_path(data["p2i_src"])
        if isinstance(data.get("images"), list):
            self._img_paths = [p for p in data["images"] if os.path.isfile(p)]
            self._refresh_img_tree()

    def apply_theme(self) -> None:
        apply_treeview_theme()

    def refresh_i18n(self) -> None:
        vals = [self.i18n.t("img.tab_pdf2img"), self.i18n.t("img.tab_img2pdf")]
        self.seg_tabs.configure(values=vals)
        self.seg_tabs.set(vals[1] if self._active_tab == "img2pdf" else vals[0])
        self.lbl_p2i_pw.configure(text=self.i18n.t("common.password"))
        self.lbl_p2i_pages.configure(text=self.i18n.t("img.pages"))
        self.lbl_p2i_fmt.configure(text=self.i18n.t("img.format"))
        self.lbl_p2i_dpi.configure(text=self.i18n.t("img.dpi"))
        self.lbl_p2i_q.configure(text=self.i18n.t("img.quality"))
        self.lbl_p2i_pref.configure(text=self.i18n.t("common.prefix"))
        self.btn_run_p2i.configure(text=self.i18n.t("img.run_p2i"))
        self.btn_add_img.configure(text=self.i18n.t("table.add"))
        self.btn_add_img_dir.configure(text=self.i18n.t("table.add_dir"))
        self.btn_img_up.configure(text=self.i18n.t("table.up"))
        self.btn_img_dn.configure(text=self.i18n.t("table.down"))
        self.btn_img_rm.configure(text=self.i18n.t("table.remove"))
        self.btn_img_clr.configure(text=self.i18n.t("table.clear"))
        self.lbl_psize.configure(text=self.i18n.t("img.page_size"))
        self.lbl_margin.configure(text=self.i18n.t("img.margin"))
        self.btn_run_i2p.configure(text=self.i18n.t("img.run_i2p"))
        self.img_tree.heading("name", text=self.i18n.t("table.col.name"))
        self.img_tree.heading("path", text=self.i18n.t("table.col.path"))
        self.img_tree.heading("size", text=self.i18n.t("table.col.size"))
        self.p2i_src.refresh_i18n()
        self.p2i_out.refresh_i18n()
        self.p2i_opts.refresh_i18n()
        self.i2p_out.refresh_i18n()
        self.i2p_opts.refresh_i18n()
