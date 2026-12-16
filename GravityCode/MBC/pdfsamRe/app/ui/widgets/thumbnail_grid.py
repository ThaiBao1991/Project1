"""Virtualized high-performance tk.Canvas thumbnail grid with cross-grid DnD, Undo stack & smart labels."""

from __future__ import annotations

from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
import os
import queue
import tkinter as tk
from typing import Any, Callable
import uuid

import customtkinter as ctk
import pymupdf
from PIL import Image, ImageTk

from app.core.pdf_ops import PageSpec
from app.core.pdf_utils import open_pdf
from app.i18n import I18n
from app.ui.widgets.preview_dialog import PagePreviewDialog

SOURCE_PALETTE: tuple[str, ...] = (
    "#3b8ed0",  # Blue
    "#10b981",  # Emerald
    "#f59e0b",  # Amber
    "#a855f7",  # Purple
    "#f43f5e",  # Rose
    "#06b6d4",  # Cyan
)


def smart_middle_truncate(text: str, max_len: int = 18) -> str:
    """Truncate in the middle so distinguishing suffixes like '(PL).pdf' vs '.pdf' remain visible."""
    if not text or len(text) <= max_len:
        return text
    if max_len < 7:
        return text[:max_len]
    left = max(3, (max_len - 1) // 2)
    right = max(3, max_len - left - 1)
    return f"{text[:left]}…{text[-right:]}"


@dataclass
class VisualPageItem:
    source_path: str
    page_index: int  # 0-based
    password: str = ""
    base_rotation: int = 0
    extra_rotation: int = 0
    deleted: bool = False
    source_label: str = ""
    source_color: str = ""
    page_size_label: str = ""
    uid: str = field(default_factory=lambda: uuid.uuid4().hex[:10])

    def clone(self, keep_deleted: bool = True) -> VisualPageItem:
        return VisualPageItem(
            source_path=self.source_path,
            page_index=self.page_index,
            password=self.password,
            base_rotation=self.base_rotation,
            extra_rotation=self.extra_rotation,
            deleted=self.deleted if keep_deleted else False,
            source_label=self.source_label,
            source_color=self.source_color,
            page_size_label=self.page_size_label,
        )


class VisualThumbnailGrid(ctk.CTkFrame):
    """Canvas-backed thumbnail grid with async queue rendering, cross-grid DnD, Undo stack, and tooltips."""

    def __init__(
        self,
        master,
        i18n: I18n,
        thumb_workers: int = 3,
        show_source_label: bool = False,
        default_thumb_w: int = 124,
        empty_hint_key: str = "visual.empty_hint",
        allow_internal_reorder: bool = True,
        external_drop_target: VisualThumbnailGrid | None = None,
        extra_context_actions: list[tuple[str, Callable[[], None]]] | None = None,
        on_change: Callable[[], None] | None = None,
    ) -> None:
        super().__init__(master, corner_radius=8)
        self.i18n = i18n
        self.show_source_label = show_source_label
        self.empty_hint_key = empty_hint_key
        self.allow_internal_reorder = allow_internal_reorder
        self.external_drop_target = external_drop_target
        self.extra_context_actions = extra_context_actions or []
        self.on_change = on_change

        self.items: list[VisualPageItem] = []
        self.selected_indices: set[int] = set()
        self._anchor_idx: int | None = None
        self._undo_stack: list[list[VisualPageItem]] = []
        self._max_undo = 30

        self.thumb_w: int = default_thumb_w
        self._cell_pad_x = 12
        self._cell_pad_y = 12
        self._cols = 4
        self._cell_w = self.thumb_w + 22
        self._cell_h = int(self.thumb_w * 1.38) + 42

        self._pil_cache: OrderedDict[tuple, Image.Image] = OrderedDict()
        self._tk_cache: OrderedDict[tuple, ImageTk.PhotoImage] = OrderedDict()
        self._err_cache: dict[tuple, str] = {}
        self._max_cache = 240
        self._pending_keys: set[tuple] = set()
        self._result_queue: queue.Queue[tuple[str, tuple, Any]] = queue.Queue()
        self._executor = ThreadPoolExecutor(max_workers=max(1, min(8, thumb_workers)))
        self._closed = False

        # Drag state (internal or cross-grid)
        self._drag_start_idx: int | None = None
        self._press_screen_xy: tuple[int, int] = (0, 0)
        self._drag_moved = False
        self._drop_slot_idx: int | None = None
        self._ext_drop_slot_idx: int | None = None
        self._drag_ghost: tk.Toplevel | None = None
        self._drag_ghost_lbl: tk.Label | None = None

        # Hover tooltip state
        self._hover_idx: int | None = None
        self._hover_job: str | None = None
        self._tooltip_win: tk.Toplevel | None = None

        self._redraw_job: str | None = None
        self._poll_job: str | None = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.canvas = tk.Canvas(self, height=160, highlightthickness=0, takefocus=1)
        self.vsb = tk.Scrollbar(self, orient="vertical", command=self._on_vsb)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.canvas.grid(row=0, column=0, sticky="nsew", padx=(4, 0), pady=4)
        self.vsb.grid(row=0, column=1, sticky="ns", padx=(0, 4), pady=4)

        self.apply_theme_colors()

        self.canvas.bind("<Configure>", lambda _e: self._schedule_redraw())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<ButtonPress-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Double-Button-1>", self._on_double_click)
        self.canvas.bind("<Button-3>", self._on_right_click)
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda _e: self._hide_tooltip())
        self.canvas.bind("<Escape>", lambda _e: self._cancel_drag())

        # Keyboard shortcuts matching PDFsam + Undo + Shift+Delete
        self.canvas.bind("<Alt-Up>", lambda _e: self.move_selected_up())
        self.canvas.bind("<Alt-Down>", lambda _e: self.move_selected_down())
        self.canvas.bind("<Alt-Right>", lambda _e: self.rotate_selected(90))
        self.canvas.bind("<Alt-Left>", lambda _e: self.rotate_selected(-90))
        self.canvas.bind("<Delete>", lambda _e: self.delete_selected())
        self.canvas.bind("<Shift-Delete>", lambda _e: self.purge_selected())
        self.canvas.bind("<Control-z>", lambda _e: self.undo())
        self.canvas.bind("<Control-Z>", lambda _e: self.undo())
        self.canvas.bind("<Control-a>", lambda _e: self.select_all())
        self.canvas.bind("<Control-A>", lambda _e: self.select_all())

    def apply_theme_colors(self) -> None:
        dark = ctk.get_appearance_mode().lower() == "dark"
        self._bg = "#1b1e24" if dark else "#f2f4f8"
        self._card_bg = "#262b35" if dark else "#ffffff"
        self._card_border = "#3a4150" if dark else "#cfd6e0"
        self._sel_border = "#3b8ed0"
        self._sel_bg = "#20364c" if dark else "#e3f0fb"
        self._del_bg = "#472529" if dark else "#fde8ea"
        self._text_fg = "#e8ecf2" if dark else "#1c222b"
        self._sub_fg = "#9aa5b5" if dark else "#5e6878"
        self.canvas.configure(bg=self._bg)
        self._schedule_redraw()

    def set_workers(self, workers: int) -> None:
        old = self._executor
        self._executor = ThreadPoolExecutor(max_workers=max(1, min(8, workers)))
        old.shutdown(wait=False)

    def shutdown(self) -> None:
        self._closed = True
        self._destroy_drag_ghost()
        self._hide_tooltip()
        for job_attr in ("_redraw_job", "_poll_job", "_hover_job"):
            job = getattr(self, job_attr, None)
            if job:
                try:
                    self.after_cancel(job)
                except Exception:
                    pass
                setattr(self, job_attr, None)
        try:
            self._executor.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass

    def _push_undo(self) -> None:
        snap = [it.clone(keep_deleted=True) for it in self.items]
        self._undo_stack.append(snap)
        if len(self._undo_stack) > self._max_undo:
            self._undo_stack.pop(0)

    def undo(self) -> str:
        if not self._undo_stack:
            return "break"
        self.items = self._undo_stack.pop()
        self.selected_indices = {i for i in self.selected_indices if 0 <= i < len(self.items)}
        self._redraw_now()
        self._notify_change()
        return "break"

    def load_pdf(self, path: str, password: str = "", label: str = "", source_color: str = "") -> int:
        """Load all pages of a PDF into the grid, replacing current items."""
        self.items.clear()
        self.selected_indices.clear()
        self._undo_stack.clear()
        self._anchor_idx = None
        return self.append_pdf(path, password=password, label=label, source_color=source_color)

    def append_pdf(self, path: str, password: str = "", label: str = "", source_color: str = "") -> int:
        doc = open_pdf(path, password)
        try:
            count = doc.page_count
            lbl = label or os.path.basename(path)
            if count > 0 and self.items:
                self._push_undo()
            for i in range(count):
                page = doc[i]
                rot = page.rotation
                r = page.rect
                sz_lbl = f"{int(round(r.width))}×{int(round(r.height))} pt"
                self.items.append(
                    VisualPageItem(
                        source_path=os.path.abspath(path),
                        page_index=i,
                        password=password,
                        base_rotation=rot,
                        source_label=lbl,
                        source_color=source_color,
                        page_size_label=sz_lbl,
                    )
                )
        finally:
            doc.close()
        self._redraw_now()
        self._notify_change()
        return len(self.items)

    def insert_page_items(self, new_items: list[VisualPageItem], index: int | None = None) -> None:
        if not new_items:
            return
        self._push_undo()
        clones = [it.clone(keep_deleted=False) for it in new_items]
        pos = len(self.items) if index is None else max(0, min(len(self.items), index))
        self.items = self.items[:pos] + clones + self.items[pos:]
        self.selected_indices = set(range(pos, pos + len(clones)))
        self._anchor_idx = pos
        self._redraw_now()
        self._ensure_visible(pos)
        self._notify_change()

    def append_page_items(self, new_items: list[VisualPageItem]) -> None:
        self.insert_page_items(new_items, index=None)

    def get_insert_index_after_selection(self) -> int:
        if self.selected_indices:
            return max(self.selected_indices) + 1
        return len(self.items)

    def clear(self) -> None:
        if self.items:
            self._push_undo()
        self.items.clear()
        self.selected_indices.clear()
        self._anchor_idx = None
        self._pending_keys.clear()
        self._err_cache.clear()
        self._redraw_now()
        self._notify_change()

    def zoom_in(self) -> None:
        self.thumb_w = min(240, self.thumb_w + 22)
        self._redraw_now()

    def zoom_out(self) -> None:
        self.thumb_w = max(78, self.thumb_w - 22)
        self._redraw_now()

    def select_all(self) -> str:
        self.selected_indices = set(range(len(self.items)))
        self._redraw_now()
        return "break"

    def move_selected_up(self) -> None:
        if not self.allow_internal_reorder:
            return
        idxs = sorted(self.selected_indices)
        if not idxs or idxs[0] == 0:
            return
        self._push_undo()
        new_sel: set[int] = set()
        for i in idxs:
            self.items[i - 1], self.items[i] = self.items[i], self.items[i - 1]
            new_sel.add(i - 1)
        self.selected_indices = new_sel
        self._redraw_now()
        self._notify_change()

    def move_selected_down(self) -> None:
        if not self.allow_internal_reorder:
            return
        idxs = sorted(self.selected_indices)
        if not idxs or idxs[-1] >= len(self.items) - 1:
            return
        self._push_undo()
        new_sel: set[int] = set()
        for i in reversed(idxs):
            self.items[i + 1], self.items[i] = self.items[i], self.items[i + 1]
            new_sel.add(i + 1)
        self.selected_indices = new_sel
        self._redraw_now()
        self._notify_change()

    def move_selected_top(self) -> None:
        if not self.allow_internal_reorder or not self.selected_indices:
            return
        self._push_undo()
        idxs = sorted(self.selected_indices)
        moved = [self.items[i] for i in idxs]
        rest = [it for j, it in enumerate(self.items) if j not in self.selected_indices]
        self.items = moved + rest
        self.selected_indices = set(range(len(moved)))
        self._redraw_now()
        self._notify_change()

    def move_selected_bottom(self) -> None:
        if not self.allow_internal_reorder or not self.selected_indices:
            return
        self._push_undo()
        idxs = sorted(self.selected_indices)
        moved = [self.items[i] for i in idxs]
        rest = [it for j, it in enumerate(self.items) if j not in self.selected_indices]
        start = len(rest)
        self.items = rest + moved
        self.selected_indices = set(range(start, start + len(moved)))
        self._redraw_now()
        self._notify_change()

    def rotate_selected(self, delta_deg: int) -> None:
        if not self.selected_indices:
            return
        self._push_undo()
        for i in self.selected_indices:
            self.items[i].extra_rotation = (self.items[i].extra_rotation + delta_deg) % 360
        self._redraw_now()
        self._notify_change()

    def delete_selected(self) -> None:
        if not self.selected_indices:
            return
        self._push_undo()
        for i in self.selected_indices:
            self.items[i].deleted = True
        self._redraw_now()
        self._notify_change()

    def undelete_selected(self) -> None:
        if not self.items:
            return
        self._push_undo()
        if not self.selected_indices:
            for it in self.items:
                it.deleted = False
        else:
            for i in self.selected_indices:
                self.items[i].deleted = False
        self._redraw_now()
        self._notify_change()

    def purge_selected(self) -> str:
        """Permanently remove selected items from the list (still undoable via Ctrl+Z)."""
        if not self.allow_internal_reorder or not self.selected_indices:
            return "break"
        self._push_undo()
        self.items = [it for j, it in enumerate(self.items) if j not in self.selected_indices]
        self.selected_indices.clear()
        self._anchor_idx = None
        self._redraw_now()
        self._notify_change()
        return "break"

    def reverse_all(self) -> None:
        if not self.allow_internal_reorder or not self.items:
            return
        self._push_undo()
        n = len(self.items)
        self.items.reverse()
        self.selected_indices = {n - 1 - i for i in self.selected_indices}
        self._redraw_now()
        self._notify_change()

    def duplicate_selected(self) -> None:
        if not self.allow_internal_reorder or not self.selected_indices:
            return
        self._push_undo()
        idxs = sorted(self.selected_indices)
        offset = 0
        new_sel: set[int] = set()
        for i in idxs:
            src = self.items[i + offset]
            dup = src.clone(keep_deleted=False)
            self.items.insert(i + offset + 1, dup)
            new_sel.add(i + offset + 1)
            offset += 1
        self.selected_indices = new_sel
        self._redraw_now()
        self._notify_change()

    def get_selected_items(self) -> list[VisualPageItem]:
        return [self.items[i] for i in sorted(self.selected_indices) if not self.items[i].deleted]

    def get_active_page_specs(self) -> list[PageSpec]:
        return [
            PageSpec(
                source_path=it.source_path,
                page_index=it.page_index,
                password=it.password,
                extra_rotation=it.extra_rotation,
            )
            for it in self.items
            if not it.deleted
        ]

    def export_items_state(self) -> list[dict]:
        return [
            {
                "source_path": it.source_path,
                "page_index": it.page_index,
                "password": it.password,
                "base_rotation": it.base_rotation,
                "extra_rotation": it.extra_rotation,
                "deleted": it.deleted,
                "source_label": it.source_label,
                "source_color": it.source_color,
                "page_size_label": it.page_size_label,
            }
            for it in self.items
        ]

    def import_items_state(self, entries: list[dict]) -> None:
        self.items.clear()
        self.selected_indices.clear()
        self._undo_stack.clear()
        for ent in entries:
            sp = ent.get("source_path", "")
            if not sp or not os.path.isfile(sp):
                continue
            self.items.append(
                VisualPageItem(
                    source_path=sp,
                    page_index=int(ent.get("page_index", 0)),
                    password=ent.get("password", ""),
                    base_rotation=int(ent.get("base_rotation", 0)),
                    extra_rotation=int(ent.get("extra_rotation", 0)),
                    deleted=bool(ent.get("deleted", False)),
                    source_label=ent.get("source_label") or os.path.basename(sp),
                    source_color=ent.get("source_color", ""),
                    page_size_label=ent.get("page_size_label", ""),
                )
            )
        self._redraw_now()
        self._notify_change()

    def _notify_change(self) -> None:
        if self.on_change:
            self.on_change()

    def _compute_layout(self) -> None:
        w = max(self.canvas.winfo_width(), 320)
        self._cell_w = self.thumb_w + 22
        thumb_h = int(self.thumb_w * 1.38)
        self._cell_h = thumb_h + (52 if self.show_source_label else 34)
        self._cols = max(1, (w - self._cell_pad_x) // (self._cell_w + self._cell_pad_x))

    def _ensure_visible(self, idx: int) -> None:
        if not self.items or idx < 0 or idx >= len(self.items):
            return
        rows = (len(self.items) + self._cols - 1) // self._cols
        if rows <= 1:
            return
        row_h = self._cell_h + self._cell_pad_y
        total_h = self._cell_pad_y + rows * row_h
        r = idx // self._cols
        y_top = self._cell_pad_y + r * row_h
        if total_h > 0:
            frac = max(0.0, min(1.0, (y_top - 10) / total_h))
            self.canvas.yview_moveto(frac)
            self._schedule_redraw()

    def _schedule_redraw(self) -> None:
        if self._closed:
            return
        if self._redraw_job:
            try:
                self.after_cancel(self._redraw_job)
            except Exception:
                pass
        self._redraw_job = self.after(25, self._redraw_now)

    def _on_vsb(self, *args) -> None:
        self.canvas.yview(*args)
        self._schedule_redraw()

    def _on_mousewheel(self, event) -> None:
        self._hide_tooltip()
        self.canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")
        self._schedule_redraw()

    def _cache_key(self, it: VisualPageItem) -> tuple:
        return (it.source_path, it.page_index, it.extra_rotation % 360, self.thumb_w)

    def _draw_insertion_bar(self, slot_raw: int) -> None:
        n = len(self.items)
        row_h = self._cell_h + self._cell_pad_y
        if n == 0:
            ix = self._cell_pad_x // 2
            iy = self._cell_pad_y
            self.canvas.create_line(ix, iy, ix, iy + self._cell_h, fill="#2fa572", width=5)
            return
        slot = max(0, min(n, slot_raw))
        if slot == n:
            r = (n - 1) // self._cols
            c = ((n - 1) % self._cols) + 1
        else:
            r = slot // self._cols
            c = slot % self._cols
        ix = self._cell_pad_x // 2 + c * (self._cell_w + self._cell_pad_x)
        iy = self._cell_pad_y + r * row_h
        self.canvas.create_line(ix, iy, ix, iy + self._cell_h, fill="#2fa572", width=5)

    def _redraw_now(self) -> None:
        self._redraw_job = None
        if self._closed:
            return
        self._compute_layout()
        self.canvas.delete("all")

        n = len(self.items)
        if n == 0:
            cw = max(self.canvas.winfo_width(), 260)
            ch = max(self.canvas.winfo_height(), 120)
            self.canvas.configure(scrollregion=(0, 0, cw, ch))
            self.canvas.create_text(
                cw // 2,
                ch // 2,
                text=self.i18n.t(self.empty_hint_key),
                fill=self._sub_fg,
                font=("Segoe UI", 12),
                justify="center",
                width=max(200, cw - 40),
            )
            if self._ext_drop_slot_idx is not None:
                self._draw_insertion_bar(0)
            return

        rows = (n + self._cols - 1) // self._cols
        total_h = self._cell_pad_y + rows * (self._cell_h + self._cell_pad_y)
        total_w = self._cell_pad_x + self._cols * (self._cell_w + self._cell_pad_x)
        self.canvas.configure(scrollregion=(0, 0, total_w, total_h))

        y0_vis = self.canvas.canvasy(0)
        y1_vis = self.canvas.canvasy(max(self.canvas.winfo_height(), 400))
        row_h = self._cell_h + self._cell_pad_y
        first_row = max(0, int((y0_vis - self._cell_pad_y) // row_h) - 1)
        last_row = min(rows - 1, int((y1_vis - self._cell_pad_y) // row_h) + 1)

        thumb_h = int(self.thumb_w * 1.38)
        for r in range(first_row, last_row + 1):
            for c in range(self._cols):
                idx = r * self._cols + c
                if idx >= n:
                    break
                it = self.items[idx]
                x = self._cell_pad_x + c * (self._cell_w + self._cell_pad_x)
                y = self._cell_pad_y + r * row_h

                is_sel = idx in self.selected_indices
                fill = self._del_bg if it.deleted else (self._sel_bg if is_sel else self._card_bg)
                outline = self._sel_border if is_sel else self._card_border
                bw = 2 if is_sel else 1

                self.canvas.create_rectangle(
                    x, y, x + self._cell_w, y + self._cell_h,
                    fill=fill, outline=outline, width=bw, tags=("card", f"idx_{idx}"),
                )

                # Colored source accent bar at top of composed cards
                if self.show_source_label and it.source_color:
                    self.canvas.create_rectangle(
                        x + 1, y + 1, x + self._cell_w - 1, y + 5,
                        fill=it.source_color, outline="",
                    )

                img_x = x + (self._cell_w - self.thumb_w) // 2
                img_y = y + 8
                key = self._cache_key(it)
                tk_img = self._tk_cache.get(key)
                if tk_img is not None:
                    self._tk_cache.move_to_end(key)
                    iw, ih = tk_img.width(), tk_img.height()
                    cx_img = x + self._cell_w // 2
                    cy_img = img_y + thumb_h // 2
                    self.canvas.create_rectangle(
                        cx_img - iw // 2 - 1,
                        cy_img - ih // 2 - 1,
                        cx_img + iw // 2 + 1,
                        cy_img + ih // 2 + 1,
                        fill="#ffffff",
                        outline="#94a3b8",
                    )
                    self.canvas.create_image(cx_img, cy_img, image=tk_img, anchor="center")
                elif key in self._err_cache:
                    self.canvas.create_rectangle(
                        img_x, img_y, img_x + self.thumb_w, img_y + thumb_h,
                        fill="#3b2024", outline="#e05260",
                    )
                    self.canvas.create_text(
                        x + self._cell_w // 2,
                        img_y + thumb_h // 2,
                        text="Error",
                        fill="#fca5a5",
                        font=("Segoe UI", 10, "bold"),
                    )
                else:
                    self.canvas.create_rectangle(
                        img_x, img_y, img_x + self.thumb_w, img_y + thumb_h,
                        fill="#323844" if self._bg.startswith("#1") else "#e5e8ef",
                        outline="",
                    )
                    self.canvas.create_text(
                        x + self._cell_w // 2, img_y + thumb_h // 2,
                        text="...", fill=self._sub_fg, font=("Segoe UI", 11),
                    )
                    self._queue_render(it, key)

                if it.extra_rotation % 360 != 0:
                    self.canvas.create_rectangle(
                        x + self._cell_w - 42, y + 8, x + self._cell_w - 6, y + 26,
                        fill="#1f6aa5", outline="",
                    )
                    self.canvas.create_text(
                        x + self._cell_w - 24, y + 17,
                        text=f"↻{it.extra_rotation}°", fill="#ffffff", font=("Segoe UI", 9, "bold"),
                    )

                if it.deleted:
                    self.canvas.create_line(
                        img_x + 6, img_y + 6, img_x + self.thumb_w - 6, img_y + thumb_h - 6,
                        fill="#e05260", width=3,
                    )
                    self.canvas.create_line(
                        img_x + self.thumb_w - 6, img_y + 6, img_x + 6, img_y + thumb_h - 6,
                        fill="#e05260", width=3,
                    )

                cap_y = img_y + thumb_h + 13
                rot_tag = "" if it.extra_rotation == 0 else f" ({it.extra_rotation}°)"
                self.canvas.create_text(
                    x + self._cell_w // 2,
                    cap_y,
                    text=f"#{idx + 1} · p.{it.page_index + 1}{rot_tag}",
                    fill=self._text_fg,
                    font=("Segoe UI", 10, "bold" if is_sel else "normal"),
                )
                if self.show_source_label and it.source_label:
                    short_lbl = smart_middle_truncate(it.source_label, 18)
                    self.canvas.create_text(
                        x + self._cell_w // 2,
                        cap_y + 15,
                        text=short_lbl,
                        fill=it.source_color or self._sub_fg,
                        font=("Segoe UI", 9, "bold" if it.source_color else "normal"),
                    )

        # Draw active insertion bar (internal OR external cross-grid drop)
        if self._drag_moved and self._drop_slot_idx is not None:
            self._draw_insertion_bar(self._drop_slot_idx)
        elif self._ext_drop_slot_idx is not None:
            self._draw_insertion_bar(self._ext_drop_slot_idx)

    def _queue_render(self, it: VisualPageItem, key: tuple) -> None:
        if key in self._pending_keys or self._closed:
            return
        self._pending_keys.add(key)
        thumb_w = key[3]
        thumb_h = int(thumb_w * 1.38)
        extra_rot = key[2]

        def _job() -> None:
            try:
                doc = open_pdf(it.source_path, it.password)
                try:
                    page = doc[it.page_index]
                    rect = page.rect
                    if extra_rot % 180 != 0:
                        eff_w, eff_h = rect.height, rect.width
                    else:
                        eff_w, eff_h = rect.width, rect.height
                    scale = min(thumb_w / max(eff_w, 1.0), thumb_h / max(eff_h, 1.0))
                    mat = pymupdf.Matrix(scale, scale).prerotate(extra_rot)
                    pix = page.get_pixmap(matrix=mat, alpha=False)
                    pil = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                finally:
                    doc.close()
                self._result_queue.put(("ok", key, pil))
            except Exception as exc:
                self._result_queue.put(("err", key, str(exc)))

        self._executor.submit(_job)
        if self._poll_job is None:
            self._poll_job = self.after(25, self._poll_results)

    def _poll_results(self) -> None:
        self._poll_job = None
        if self._closed:
            return
        updated = False
        while True:
            try:
                kind, key, payload = self._result_queue.get_nowait()
            except queue.Empty:
                break
            self._pending_keys.discard(key)
            if kind == "ok":
                pil: Image.Image = payload
                self._pil_cache[key] = pil
                self._tk_cache[key] = ImageTk.PhotoImage(pil, master=self.canvas)
                while len(self._tk_cache) > self._max_cache:
                    self._tk_cache.popitem(last=False)
                    self._pil_cache.popitem(last=False)
                updated = True
            else:
                self._err_cache[key] = str(payload)
                updated = True

        if updated:
            self._redraw_now()

        if self._pending_keys and not self._closed:
            self._poll_job = self.after(25, self._poll_results)

    def _hit_test(self, cx: float, cy: float) -> int | None:
        row_h = self._cell_h + self._cell_pad_y
        col_w = self._cell_w + self._cell_pad_x
        c = int((cx - self._cell_pad_x) // col_w)
        r = int((cy - self._cell_pad_y) // row_h)
        if c < 0 or c >= self._cols or r < 0:
            return None
        lx = cx - (self._cell_pad_x + c * col_w)
        ly = cy - (self._cell_pad_y + r * row_h)
        if lx < 0 or lx > self._cell_w or ly < 0 or ly > self._cell_h:
            return None
        idx = r * self._cols + c
        return idx if 0 <= idx < len(self.items) else None

    def _slot_at(self, cx: float, cy: float) -> int:
        if not self.items:
            return 0
        row_h = self._cell_h + self._cell_pad_y
        col_w = self._cell_w + self._cell_pad_x
        r = max(0, int((cy - self._cell_pad_y / 2) // row_h))
        c = max(0, min(self._cols, int(round((cx - self._cell_pad_x / 2) / col_w))))
        return max(0, min(len(self.items), r * self._cols + c))

    def _auto_scroll_if_edge(self, local_y: int) -> None:
        ch = self.canvas.winfo_height()
        if ch <= 40:
            return
        if local_y < 28:
            self.canvas.yview_scroll(-1, "units")
        elif local_y > ch - 28:
            self.canvas.yview_scroll(1, "units")

    def show_external_drop_indicator(self, local_x: int, local_y: int) -> int:
        """Compute and render green drop bar when another grid drags pages over this canvas."""
        self._auto_scroll_if_edge(local_y)
        cx = self.canvas.canvasx(local_x)
        cy = self.canvas.canvasy(local_y)
        slot = self._slot_at(cx, cy)
        if slot != self._ext_drop_slot_idx:
            self._ext_drop_slot_idx = slot
            self._redraw_now()
        return slot

    def clear_external_drop_indicator(self) -> int | None:
        slot = self._ext_drop_slot_idx
        if slot is not None:
            self._ext_drop_slot_idx = None
            self._redraw_now()
        return slot

    def _is_point_in_target(self, target: VisualThumbnailGrid, x_root: int, y_root: int) -> tuple[bool, int, int]:
        try:
            tc = target.canvas
            if not tc.winfo_ismapped():
                return False, 0, 0
            tx0 = tc.winfo_rootx()
            ty0 = tc.winfo_rooty()
            tw = tc.winfo_width()
            th = tc.winfo_height()
            if tx0 <= x_root <= tx0 + tw and ty0 <= y_root <= ty0 + th:
                return True, x_root - tx0, y_root - ty0
        except Exception:
            pass
        return False, 0, 0

    def _show_drag_ghost(self, x_root: int, y_root: int) -> None:
        sel = self.get_selected_items()
        if not sel:
            return
        if self._drag_ghost is None:
            win = tk.Toplevel(self.winfo_toplevel())
            win.overrideredirect(True)
            win.attributes("-topmost", True)
            try:
                win.attributes("-alpha", 0.90)
            except Exception:
                pass
            lbl = tk.Label(
                win,
                bg="#1f6aa5",
                fg="#ffffff",
                font=("Segoe UI", 10, "bold"),
                padx=10,
                pady=5,
                relief="solid",
                bd=1,
            )
            lbl.pack()
            self._drag_ghost = win
            self._drag_ghost_lbl = lbl

        first_name = smart_middle_truncate(sel[0].source_label or os.path.basename(sel[0].source_path), 22)
        if len(sel) == 1:
            txt = self.i18n.t("visual.drag_badge_one", name=first_name)
        else:
            txt = self.i18n.t("visual.drag_badge_many", count=len(sel), name=first_name)
        if self._drag_ghost_lbl is not None:
            self._drag_ghost_lbl.configure(text=txt)
        self._drag_ghost.geometry(f"+{x_root + 16}+{y_root + 16}")

    def _destroy_drag_ghost(self) -> None:
        if self._drag_ghost is not None:
            try:
                self._drag_ghost.destroy()
            except Exception:
                pass
            self._drag_ghost = None
            self._drag_ghost_lbl = None

    def _cancel_drag(self) -> None:
        self._drag_start_idx = None
        self._drag_moved = False
        self._drop_slot_idx = None
        self._destroy_drag_ghost()
        if self.external_drop_target is not None:
            self.external_drop_target.clear_external_drop_indicator()
        self._redraw_now()

    def _on_press(self, event) -> None:
        self.canvas.focus_set()
        self._hide_tooltip()
        cx = self.canvas.canvasx(event.x)
        cy = self.canvas.canvasy(event.y)
        idx = self._hit_test(cx, cy)
        self._drag_start_idx = idx
        self._press_screen_xy = (event.x_root, event.y_root)
        self._drag_moved = False
        self._drop_slot_idx = None

        if idx is None:
            self.selected_indices.clear()
            self._redraw_now()
            return

        ctrl = bool(event.state & 0x0004)
        shift = bool(event.state & 0x0001)
        if shift and self._anchor_idx is not None:
            lo, hi = sorted((self._anchor_idx, idx))
            if not ctrl:
                self.selected_indices.clear()
            self.selected_indices.update(range(lo, hi + 1))
        elif ctrl:
            if idx in self.selected_indices:
                self.selected_indices.remove(idx)
            else:
                self.selected_indices.add(idx)
            self._anchor_idx = idx
        else:
            if idx not in self.selected_indices:
                self.selected_indices = {idx}
            self._anchor_idx = idx
        self._redraw_now()

    def _on_drag(self, event) -> None:
        if self._drag_start_idx is None or not self.selected_indices:
            return
        if not self._drag_moved:
            dx = abs(event.x_root - self._press_screen_xy[0])
            dy = abs(event.y_root - self._press_screen_xy[1])
            if dx < 6 and dy < 6:
                return
            self._drag_moved = True

        # Cross-grid drag (e.g. Source Tab -> Output Grid)
        if self.external_drop_target is not None:
            self._show_drag_ghost(event.x_root, event.y_root)
            over, lx, ly = self._is_point_in_target(self.external_drop_target, event.x_root, event.y_root)
            if over:
                self.external_drop_target.show_external_drop_indicator(lx, ly)
            else:
                self.external_drop_target.clear_external_drop_indicator()
            return

        # Internal reorder drag
        if not self.allow_internal_reorder:
            return
        self._auto_scroll_if_edge(event.y)
        cx = self.canvas.canvasx(event.x)
        cy = self.canvas.canvasy(event.y)
        self._drop_slot_idx = self._slot_at(cx, cy)
        self._redraw_now()

    def _on_release(self, event) -> None:
        if self._drag_moved and self.external_drop_target is not None:
            target = self.external_drop_target
            self._destroy_drag_ghost()
            over, lx, ly = self._is_point_in_target(target, event.x_root, event.y_root)
            slot = target.clear_external_drop_indicator()
            if over:
                if slot is None:
                    slot = target._slot_at(target.canvas.canvasx(lx), target.canvas.canvasy(ly))
                sel = self.get_selected_items()
                if sel:
                    target.insert_page_items(sel, index=slot)
            self._drag_start_idx = None
            self._drag_moved = False
            self._drop_slot_idx = None
            return

        if (
            self._drag_moved
            and self.allow_internal_reorder
            and self._drop_slot_idx is not None
            and self.selected_indices
        ):
            idxs = sorted(self.selected_indices)
            slot = self._drop_slot_idx
            moved = [self.items[i] for i in idxs]
            before_count = sum(1 for i in idxs if i < slot)
            remaining = [it for j, it in enumerate(self.items) if j not in self.selected_indices]
            insert_pos = max(0, min(len(remaining), slot - before_count))
            # Only push undo if order actually changed
            new_order = remaining[:insert_pos] + moved + remaining[insert_pos:]
            if [it.uid for it in new_order] != [it.uid for it in self.items]:
                self._push_undo()
                self.items = new_order
                self.selected_indices = set(range(insert_pos, insert_pos + len(moved)))
                self._notify_change()

        self._drag_start_idx = None
        self._drag_moved = False
        self._drop_slot_idx = None
        self._redraw_now()

    def _on_motion(self, event) -> None:
        if self._drag_moved:
            self._hide_tooltip()
            return
        cx = self.canvas.canvasx(event.x)
        cy = self.canvas.canvasy(event.y)
        idx = self._hit_test(cx, cy)
        if idx != self._hover_idx:
            self._hide_tooltip()
            self._hover_idx = idx
            if idx is not None and not self._closed:
                xr, yr = event.x_root, event.y_root
                self._hover_job = self.after(360, lambda i=idx, x=xr, y=yr: self._show_tooltip(i, x, y))

    def _show_tooltip(self, idx: int, x_root: int, y_root: int) -> None:
        self._hover_job = None
        if self._closed or self._drag_moved or idx < 0 or idx >= len(self.items):
            return
        it = self.items[idx]
        fname = it.source_label or os.path.basename(it.source_path)
        rot_str = f" | ↻ {it.extra_rotation}°" if it.extra_rotation else ""
        sz_str = f" | {it.page_size_label}" if it.page_size_label else ""
        text = f"{fname}\n#{idx + 1} · p.{it.page_index + 1}{rot_str}{sz_str}"

        win = tk.Toplevel(self.winfo_toplevel())
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        tk.Label(
            win,
            text=text,
            justify="left",
            bg="#111827",
            fg="#f8fafc",
            font=("Segoe UI", 9),
            padx=8,
            pady=4,
            relief="solid",
            bd=1,
        ).pack()
        win.geometry(f"+{x_root + 14}+{y_root + 18}")
        self._tooltip_win = win

    def _hide_tooltip(self) -> None:
        self._hover_idx = None
        if self._hover_job:
            try:
                self.after_cancel(self._hover_job)
            except Exception:
                pass
            self._hover_job = None
        if self._tooltip_win is not None:
            try:
                self._tooltip_win.destroy()
            except Exception:
                pass
            self._tooltip_win = None

    def _on_double_click(self, event) -> None:
        cx = self.canvas.canvasx(event.x)
        cy = self.canvas.canvasy(event.y)
        idx = self._hit_test(cx, cy)
        if idx is not None:
            self.preview_page(idx)

    def preview_selected(self) -> None:
        if not self.selected_indices:
            return
        self.preview_page(min(self.selected_indices))

    def preview_page(self, idx: int) -> None:
        if idx < 0 or idx >= len(self.items):
            return
        PagePreviewDialog(
            self,
            self.i18n,
            items=self.items,
            current_index=idx,
        )

    def _on_right_click(self, event) -> None:
        self._hide_tooltip()
        cx = self.canvas.canvasx(event.x)
        cy = self.canvas.canvasy(event.y)
        idx = self._hit_test(cx, cy)
        if idx is not None and idx not in self.selected_indices:
            self.selected_indices = {idx}
            self._redraw_now()
        if not self.selected_indices:
            return
        menu = tk.Menu(self, tearoff=0)
        for label_key, action_fn in self.extra_context_actions:
            menu.add_command(label=self.i18n.t(label_key), command=action_fn)
        if self.extra_context_actions:
            menu.add_separator()
        menu.add_command(label=self.i18n.t("visual.preview"), command=self.preview_selected)
        menu.add_separator()
        menu.add_command(label=self.i18n.t("visual.rot_cw"), command=lambda: self.rotate_selected(90))
        menu.add_command(label=self.i18n.t("visual.rot_ccw"), command=lambda: self.rotate_selected(-90))
        if self.allow_internal_reorder:
            menu.add_command(label=self.i18n.t("visual.top"), command=self.move_selected_top)
            menu.add_command(label=self.i18n.t("visual.bottom"), command=self.move_selected_bottom)
            menu.add_command(label=self.i18n.t("visual.duplicate"), command=self.duplicate_selected)
        menu.add_separator()
        menu.add_command(label=self.i18n.t("visual.delete"), command=self.delete_selected)
        menu.add_command(label=self.i18n.t("visual.undelete"), command=self.undelete_selected)
        if self.allow_internal_reorder:
            menu.add_command(label=self.i18n.t("visual.purge_deleted"), command=self.purge_selected)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def refresh_i18n(self) -> None:
        if not self.items:
            self._redraw_now()
