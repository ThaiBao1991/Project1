"""High-resolution PDF page preview dialog (Zoom, Fit, Rotate, Prev/Next, Pan, Save as Image)."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import filedialog, messagebox
from typing import Any

import customtkinter as ctk
import pymupdf
from PIL import Image, ImageTk

from app.core.pdf_utils import open_pdf
from app.i18n import I18n


class PagePreviewDialog(ctk.CTkToplevel):
    """Interactive PDF page previewer with Prev/Next navigation matching PDFsam's JPagePreviewFrame."""

    def __init__(
        self,
        master,
        i18n: I18n,
        source_path: str = "",
        page_index: int = 0,
        password: str = "",
        initial_rotation: int = 0,
        items: list[Any] | None = None,
        current_index: int = 0,
    ) -> None:
        super().__init__(master)
        self.i18n = i18n
        self._items = list(items) if items else []
        self._cur_idx = max(0, min(current_index, len(self._items) - 1)) if self._items else 0

        if self._items:
            cur = self._items[self._cur_idx]
            self.source_path = cur.source_path
            self.page_index = cur.page_index
            self.password = cur.password
            self.extra_rotation = cur.extra_rotation % 360
        else:
            self.source_path = source_path
            self.page_index = page_index
            self.password = password
            self.extra_rotation = initial_rotation % 360

        self.zoom = 1.25
        self._tk_img: ImageTk.PhotoImage | None = None

        self.geometry("880x740")
        self.minsize(580, 460)
        self.transient(master.winfo_toplevel())

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._build_toolbar()
        self._build_canvas()
        self._render_page()

        self.bind("<Escape>", lambda _e: self.destroy())
        self.bind("<Left>", lambda _e: self.prev_page())
        self.bind("<Right>", lambda _e: self.next_page())
        self.protocol("WM_DELETE_WINDOW", self.destroy)

    def _build_toolbar(self) -> None:
        tb = ctk.CTkFrame(self, height=42)
        tb.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 6))

        def _btn(text: str, cmd, width: int = 76):
            b = ctk.CTkButton(tb, text=text, width=width, height=28, command=cmd)
            b.pack(side="left", padx=3, pady=6)
            return b

        self.btn_prev = _btn(self.i18n.t("preview.prev"), self.prev_page, 78)
        self.btn_next = _btn(self.i18n.t("preview.next"), self.next_page, 78)
        self.lbl_pos = ctk.CTkLabel(tb, text="", font=("Segoe UI", 12, "bold"))
        self.lbl_pos.pack(side="left", padx=(4, 10))

        _btn("🔍 +", lambda: self._set_zoom(self.zoom * 1.25), 50)
        _btn("🔍 -", lambda: self._set_zoom(self.zoom / 1.25), 50)
        _btn("100%", lambda: self._set_zoom(1.0), 54)
        _btn(self.i18n.t("preview.fit"), self._fit_to_window, 76)
        _btn("↺ 90°", lambda: self._rotate(-90), 62)
        _btn("↻ 90°", lambda: self._rotate(90), 62)
        _btn(self.i18n.t("preview.save_img"), self._save_image, 96)

        self.lbl_zoom = ctk.CTkLabel(tb, text="125%", font=("Segoe UI", 12, "bold"))
        self.lbl_zoom.pack(side="right", padx=10)

        if len(self._items) <= 1:
            self.btn_prev.configure(state="disabled")
            self.btn_next.configure(state="disabled")

    def _build_canvas(self) -> None:
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(0, weight=1)

        self.canvas = tk.Canvas(frame, bg="#2b2f38", highlightthickness=0)
        vsb = tk.Scrollbar(frame, orient="vertical", command=self.canvas.yview)
        hsb = tk.Scrollbar(frame, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.canvas.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        self.canvas.bind("<ButtonPress-1>", self._on_pan_start)
        self.canvas.bind("<B1-Motion>", self._on_pan_move)
        self.canvas.bind("<Control-MouseWheel>", self._on_ctrl_wheel)
        self.canvas.bind("<MouseWheel>", self._on_wheel)

    def prev_page(self) -> None:
        if not self._items or self._cur_idx <= 0:
            return
        self._load_item_at(self._cur_idx - 1)

    def next_page(self) -> None:
        if not self._items or self._cur_idx >= len(self._items) - 1:
            return
        self._load_item_at(self._cur_idx + 1)

    def _load_item_at(self, idx: int) -> None:
        self._cur_idx = idx
        cur = self._items[idx]
        self.source_path = cur.source_path
        self.page_index = cur.page_index
        self.password = cur.password
        self.extra_rotation = cur.extra_rotation % 360
        self._render_page()

    def _fit_to_window(self) -> None:
        try:
            doc = open_pdf(self.source_path, self.password)
            try:
                rect = doc[self.page_index].rect
            finally:
                doc.close()
            eff_w = rect.height if self.extra_rotation % 180 != 0 else rect.width
            eff_h = rect.width if self.extra_rotation % 180 != 0 else rect.height
            cw = max(self.canvas.winfo_width() - 24, 300)
            ch = max(self.canvas.winfo_height() - 24, 300)
            self._set_zoom(min(cw / max(eff_w, 1.0), ch / max(eff_h, 1.0)))
        except Exception:
            pass

    def _set_zoom(self, new_zoom: float) -> None:
        self.zoom = max(0.25, min(5.0, new_zoom))
        self.lbl_zoom.configure(text=f"{int(self.zoom * 100)}%")
        self._render_page()

    def _rotate(self, delta: int) -> None:
        self.extra_rotation = (self.extra_rotation + delta) % 360
        self._render_page()

    def _render_page(self) -> None:
        base_name = os.path.basename(self.source_path)
        if self._items:
            total = len(self._items)
            self.title(f"{base_name} — p.{self.page_index + 1} ({self._cur_idx + 1}/{total})")
            self.lbl_pos.configure(text=f"{self._cur_idx + 1}/{total}")
            self.btn_prev.configure(state="normal" if self._cur_idx > 0 else "disabled")
            self.btn_next.configure(state="normal" if self._cur_idx < total - 1 else "disabled")
        else:
            self.title(f"{base_name} — Page {self.page_index + 1}")
            self.lbl_pos.configure(text=f"p.{self.page_index + 1}")

        try:
            doc = open_pdf(self.source_path, self.password)
            try:
                page = doc[self.page_index]
                mat = pymupdf.Matrix(self.zoom, self.zoom).prerotate(self.extra_rotation)
                pix = page.get_pixmap(matrix=mat, alpha=False)
                pil = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            finally:
                doc.close()

            self._tk_img = ImageTk.PhotoImage(pil, master=self.canvas)
            self.canvas.delete("all")
            self.canvas.create_image(12, 12, anchor="nw", image=self._tk_img)
            self.canvas.configure(scrollregion=(0, 0, pil.width + 24, pil.height + 24))
        except Exception as exc:
            messagebox.showerror(self.i18n.t("common.error"), str(exc), parent=self)

    def _save_image(self) -> None:
        default_name = f"{os.path.splitext(os.path.basename(self.source_path))[0]}_p{self.page_index + 1}.png"
        out = filedialog.asksaveasfilename(
            parent=self,
            initialfile=default_name,
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg")],
        )
        if not out:
            return
        try:
            doc = open_pdf(self.source_path, self.password)
            try:
                page = doc[self.page_index]
                mat = pymupdf.Matrix(2.0, 2.0).prerotate(self.extra_rotation)
                pix = page.get_pixmap(matrix=mat, alpha=False)
                pil = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                fmt = "JPEG" if out.lower().endswith((".jpg", ".jpeg")) else "PNG"
                pil.save(out, format=fmt)
            finally:
                doc.close()
        except Exception as exc:
            messagebox.showerror(self.i18n.t("common.error"), str(exc), parent=self)

    def _on_pan_start(self, event) -> None:
        self.canvas.scan_mark(event.x, event.y)

    def _on_pan_move(self, event) -> None:
        self.canvas.scan_dragto(event.x, event.y, gain=1)

    def _on_ctrl_wheel(self, event) -> None:
        factor = 1.15 if event.delta > 0 else (1 / 1.15)
        self._set_zoom(self.zoom * factor)

    def _on_wheel(self, event) -> None:
        self.canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")
