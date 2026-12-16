"""High-performance C-engine ttk.Treeview PDF file selection table."""

from __future__ import annotations

import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Callable

import customtkinter as ctk

from app.config import ConfigManager
from app.core.job_io import load_file_list_csv, load_file_list_xml, save_file_list_xml
from app.core.pdf_utils import format_bytes, inspect_pdf
from app.i18n import I18n
from app.ui.widgets.dnd_helper import enable_file_drop


def apply_treeview_theme() -> None:
    """Apply cohesive Dark/Light styling to all ttk.Treeview widgets in the app."""
    mode = ctk.get_appearance_mode().lower()
    style = ttk.Style()
    try:
        if style.theme_use() == "vista":
            style.theme_use("clam")
    except Exception:
        pass

    if mode == "dark":
        bg, fg, sel_bg, hdr_bg, hdr_fg = "#1e2128", "#e8ecf2", "#1f6aa5", "#2a2f3a", "#f0f4fa"
    else:
        bg, fg, sel_bg, hdr_bg, hdr_fg = "#ffffff", "#1d222b", "#3b8ed0", "#e6eaf0", "#111827"

    style.configure(
        "Pdfsam.Treeview",
        background=bg,
        foreground=fg,
        fieldbackground=bg,
        rowheight=26,
        borderwidth=0,
        font=("Segoe UI", 10),
    )
    style.map("Pdfsam.Treeview", background=[("selected", sel_bg)], foreground=[("selected", "#ffffff")])
    style.configure(
        "Pdfsam.Treeview.Heading",
        background=hdr_bg,
        foreground=hdr_fg,
        relief="flat",
        font=("Segoe UI", 10, "bold"),
    )
    style.map("Pdfsam.Treeview.Heading", background=[("active", sel_bg)], foreground=[("active", "#ffffff")])


class PdfSelectionTable(ctk.CTkFrame):
    """PDF list table matching PDFsam's JPdfSelectionPanel with C-engine Treeview speed."""

    def __init__(
        self,
        master,
        config: ConfigManager,
        i18n: I18n,
        module_key: str,
        show_page_selection: bool = True,
        show_size: bool = False,
        show_csv_xml: bool = False,
        on_set_output_dir: Callable[[str], None] | None = None,
        on_items_changed: Callable[[list[dict]], None] | None = None,
    ) -> None:
        super().__init__(master, corner_radius=8)
        self.config_mgr = config
        self.i18n = i18n
        self.module_key = module_key
        self.show_page_selection = show_page_selection
        self.show_size = show_size
        self.show_csv_xml = show_csv_xml
        self.on_set_output_dir = on_set_output_dir
        self.on_items_changed = on_items_changed

        self.items: list[dict] = []
        self._sort_reverse: dict[str, bool] = {}
        self._drag_row_idx: int | None = None
        self._drag_press_y: int = 0
        self._row_drag_moved: bool = False

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._build_toolbar()
        self._build_tree()
        self.apply_theme_colors()

    def _build_toolbar(self) -> None:
        tb_wrap = ctk.CTkFrame(self, fg_color="transparent")
        tb_wrap.grid(row=0, column=0, sticky="ew", padx=8, pady=(6, 4))

        row1 = ctk.CTkFrame(tb_wrap, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 3 if self.show_csv_xml else 0))

        self._btns: list[tuple[ctk.CTkButton, str]] = []

        def _add_btn(parent, key: str, cmd: Callable[[], None], width: int = 74, accent: bool = False):
            kwargs = {"width": width, "height": 27, "command": cmd}
            if not accent:
                kwargs.update(
                    {
                        "fg_color": ("gray82", "gray25"),
                        "text_color": ("gray10", "gray95"),
                        "hover_color": ("gray72", "gray34"),
                    }
                )
            b = ctk.CTkButton(parent, text=self.i18n.t(key), **kwargs)
            b.pack(side="left", padx=(0, 4))
            self._btns.append((b, key))
            return b

        _add_btn(row1, "table.add", self.add_files_dialog, width=82, accent=True)
        _add_btn(row1, "table.add_dir", self.add_folder_dialog, width=90)
        _add_btn(row1, "table.remove", self.remove_selected, width=54)
        _add_btn(row1, "table.up", self.move_up, width=48)
        _add_btn(row1, "table.down", self.move_down, width=56)
        _add_btn(row1, "table.clear", self.clear_all, width=64)
        _add_btn(row1, "table.reload", self.reload_selected, width=62)
        _add_btn(row1, "table.props", self.show_properties, width=76)

        if self.on_set_output_dir is not None and not self.show_csv_xml:
            _add_btn(row1, "table.set_out", self.set_output_from_selected, width=84)

        if self.show_csv_xml:
            row2 = ctk.CTkFrame(tb_wrap, fg_color="transparent")
            row2.pack(fill="x")
            if self.on_set_output_dir is not None:
                _add_btn(row2, "table.set_out", self.set_output_from_selected, width=96)
            _add_btn(row2, "table.import_list", self.import_list_dialog, width=106)
            _add_btn(row2, "table.export_xml", self.export_xml_dialog, width=90)

    def _build_tree(self) -> None:
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 8))
        container.grid_columnconfigure(0, weight=1)
        container.grid_rowconfigure(0, weight=1)

        cols = ["idx", "filename", "path", "pages", "password", "version"]
        if self.show_size:
            cols.append("size")
        if self.show_page_selection:
            cols.append("pageselection")

        self.tree = ttk.Treeview(
            container,
            columns=cols,
            show="headings",
            selectmode="extended",
            height=7,
            style="Pdfsam.Treeview",
        )
        vsb = ttk.Scrollbar(container, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(container, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        col_specs = {
            "idx": ("table.col.idx", 36, "center"),
            "filename": ("table.col.name", 170, "w"),
            "path": ("table.col.path", 250, "w"),
            "pages": ("table.col.pages", 56, "center"),
            "password": ("table.col.password", 74, "center"),
            "version": ("table.col.version", 56, "center"),
            "size": ("table.col.size", 82, "e"),
            "pageselection": ("table.col.selection", 120, "w"),
        }
        self._col_keys = {c: col_specs[c][0] for c in cols}
        for c in cols:
            key, w, anchor = col_specs[c]
            self.tree.heading(c, text=self.i18n.t(key), command=lambda col=c: self._sort_by(col))
            self.tree.column(c, width=w, minwidth=34, anchor=anchor, stretch=(c in ("path", "filename")))

        self.tree.bind("<Double-1>", self._on_double_click)
        self.tree.bind("<Delete>", lambda _e: self.remove_selected())
        self.tree.bind("<Alt-Up>", lambda _e: self.move_up())
        self.tree.bind("<Alt-Down>", lambda _e: self.move_down())
        self.tree.bind("<Control-a>", lambda _e: self._select_all_rows())
        self.tree.bind("<Control-A>", lambda _e: self._select_all_rows())
        self.tree.bind("<ButtonPress-1>", self._on_row_press)
        self.tree.bind("<B1-Motion>", self._on_row_drag)
        self.tree.bind("<ButtonRelease-1>", self._on_row_release)
        self.tree.bind("<Button-3>", self._on_right_click)
        enable_file_drop(self.tree, self.add_paths)

    def apply_theme_colors(self) -> None:
        apply_treeview_theme()

    def _inspect_and_make_item(self, path: str, password: str = "", pages: str = "All") -> dict:
        norm = os.path.normpath(path)
        info = inspect_pdf(norm, password=password)
        return {
            "path": norm,
            "filename": info.filename,
            "page_count": info.page_count,
            "password": password,
            "version": info.pdf_version or "-",
            "size": info.file_size,
            "pages": pages or "All",
            "encrypted": info.encrypted,
            "needs_password": info.needs_password,
            "error": info.error,
        }

    def add_paths(self, paths: list[str]) -> None:
        pdf_paths: list[str] = []
        for p in paths:
            if os.path.isdir(p):
                for root_dir, _, files in os.walk(p):
                    for fn in sorted(files):
                        if fn.lower().endswith(".pdf"):
                            pdf_paths.append(os.path.join(root_dir, fn))
            elif os.path.isfile(p) and p.lower().endswith(".pdf"):
                pdf_paths.append(p)

        if not pdf_paths:
            return
        self.config_mgr.set_module_dir(self.module_key, pdf_paths[0], "input")
        for p in pdf_paths:
            self.items.append(self._inspect_and_make_item(p))
        self._refresh_tree()

    def add_entries(self, entries: list[dict[str, str]]) -> None:
        added = False
        for ent in entries:
            p = ent.get("path", "").strip()
            if not p or not os.path.isfile(p):
                continue
            self.items.append(
                self._inspect_and_make_item(
                    p,
                    password=ent.get("password", ""),
                    pages=ent.get("pages", "All"),
                )
            )
            added = True
        if added:
            self.config_mgr.set_module_dir(self.module_key, self.items[-1]["path"], "input")
            self._refresh_tree()

    def add_files_dialog(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        files = filedialog.askopenfilenames(
            initialdir=init_dir,
            filetypes=[("PDF Files", "*.pdf"), ("All Files", "*.*")],
        )
        if files:
            self.add_paths(list(files))

    def add_folder_dialog(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        folder = filedialog.askdirectory(initialdir=init_dir)
        if folder:
            self.config_mgr.set_module_dir(self.module_key, folder, "input")
            pdfs = [
                os.path.join(folder, fn)
                for fn in sorted(os.listdir(folder))
                if fn.lower().endswith(".pdf") and os.path.isfile(os.path.join(folder, fn))
            ]
            if pdfs:
                self.add_paths(pdfs)

    def _selected_indices(self) -> list[int]:
        sel = self.tree.selection()
        idxs: list[int] = []
        for iid in sel:
            try:
                idxs.append(int(iid))
            except ValueError:
                pass
        return sorted(idxs)

    def remove_selected(self) -> None:
        idxs = set(self._selected_indices())
        if not idxs:
            return
        self.items = [it for i, it in enumerate(self.items) if i not in idxs]
        self._refresh_tree()

    def move_up(self) -> None:
        idxs = self._selected_indices()
        if not idxs or idxs[0] == 0:
            return
        for i in idxs:
            self.items[i - 1], self.items[i] = self.items[i], self.items[i - 1]
        self._refresh_tree(select_indices=[i - 1 for i in idxs])

    def move_down(self) -> None:
        idxs = self._selected_indices()
        if not idxs or idxs[-1] >= len(self.items) - 1:
            return
        for i in reversed(idxs):
            self.items[i + 1], self.items[i] = self.items[i], self.items[i + 1]
        self._refresh_tree(select_indices=[i + 1 for i in idxs])

    def clear_all(self) -> None:
        self.items.clear()
        self._refresh_tree()

    def reload_selected(self) -> None:
        idxs = self._selected_indices() or list(range(len(self.items)))
        for i in idxs:
            it = self.items[i]
            self.items[i] = self._inspect_and_make_item(it["path"], it.get("password", ""), it.get("pages", "All"))
        self._refresh_tree(select_indices=self._selected_indices())

    def set_output_from_selected(self) -> None:
        if not self.on_set_output_dir:
            return
        idxs = self._selected_indices()
        idx = idxs[0] if idxs else (0 if self.items else -1)
        if idx >= 0:
            self.on_set_output_dir(os.path.dirname(self.items[idx]["path"]))

    def show_properties(self) -> None:
        idxs = self._selected_indices()
        if not idxs:
            return
        it = self.items[idxs[0]]
        info = inspect_pdf(it["path"], password=it.get("password", ""))
        lines = [
            f"File: {info.filename}",
            f"Path: {info.path}",
            f"Pages: {info.page_count}",
            f"PDF Version: {info.pdf_version or '-'}",
            f"Size: {format_bytes(info.file_size)}",
            f"Encrypted: {'Yes' if info.encrypted else 'No'}",
            f"Bookmark Depth: {info.max_bookmark_depth}",
            f"Attachments: {info.attachment_count}",
            f"Title: {info.title}",
            f"Author: {info.author}",
            f"Creator: {info.creator}",
            f"Producer: {info.producer}",
        ]
        if info.error:
            lines.append(f"Status: {info.error}")
        messagebox.showinfo(self.i18n.t("table.props"), "\n".join(lines))

    def import_list_dialog(self) -> None:
        init_dir = self.config_mgr.get_module_dir(self.module_key, "input")
        path = filedialog.askopenfilename(
            initialdir=init_dir,
            filetypes=[("PDFsam List (XML / CSV)", "*.xml *.csv"), ("XML", "*.xml"), ("CSV", "*.csv")],
        )
        if not path:
            return
        try:
            entries = load_file_list_csv(path) if path.lower().endswith(".csv") else load_file_list_xml(path)
            self.add_entries(entries)
        except Exception as exc:
            messagebox.showerror(self.i18n.t("common.error"), str(exc))

    def export_xml_dialog(self) -> None:
        if not self.items:
            return
        init_dir = self.config_mgr.get_module_dir(self.module_key, "output")
        path = filedialog.asksaveasfilename(
            initialdir=init_dir,
            initialfile="filelist.xml",
            defaultextension=".xml",
            filetypes=[("XML Files", "*.xml")],
        )
        if not path:
            return
        try:
            save_file_list_xml(self.items, path)
        except Exception as exc:
            messagebox.showerror(self.i18n.t("common.error"), str(exc))

    def _on_double_click(self, _event) -> None:
        idxs = self._selected_indices()
        if not idxs:
            return
        self._open_edit_dialog(idxs[0])

    def _open_edit_dialog(self, row_idx: int) -> None:
        item = self.items[row_idx]
        dlg = ctk.CTkToplevel(self)
        dlg.title(self.i18n.t("table.edit_title"))
        dlg.geometry("460x240")
        dlg.transient(self.winfo_toplevel())
        dlg.grab_set()

        ctk.CTkLabel(dlg, text=item["filename"], font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=16, pady=(12, 8))

        pw_var = tk.StringVar(value=item.get("password", ""))
        pages_var = tk.StringVar(value=item.get("pages", "All"))

        ctk.CTkLabel(dlg, text=self.i18n.t("common.password")).pack(anchor="w", padx=16)
        ctk.CTkEntry(dlg, textvariable=pw_var, show="*").pack(fill="x", padx=16, pady=(2, 8))

        if self.show_page_selection:
            ctk.CTkLabel(dlg, text=self.i18n.t("table.col.selection")).pack(anchor="w", padx=16)
            ctk.CTkEntry(dlg, textvariable=pages_var).pack(fill="x", padx=16, pady=(2, 2))
            ctk.CTkLabel(
                dlg,
                text=self.i18n.t("table.edit_pages_hint"),
                font=("Segoe UI", 11),
                text_color=("gray40", "gray65"),
            ).pack(anchor="w", padx=16)

        def _save_row() -> None:
            new_pw = pw_var.get()
            new_pages = pages_var.get().strip() or "All"
            self.items[row_idx] = self._inspect_and_make_item(item["path"], password=new_pw, pages=new_pages)
            self._refresh_tree(select_indices=[row_idx])
            dlg.destroy()

        btn_row = ctk.CTkFrame(dlg, fg_color="transparent")
        btn_row.pack(fill="x", padx=16, pady=14)
        ctk.CTkButton(btn_row, text=self.i18n.t("common.ok"), width=90, command=_save_row).pack(side="right", padx=(6, 0))
        ctk.CTkButton(
            btn_row,
            text=self.i18n.t("common.cancel"),
            width=90,
            fg_color=("gray75", "gray30"),
            text_color=("gray10", "gray95"),
            command=dlg.destroy,
        ).pack(side="right")

    def _select_all_rows(self) -> str:
        children = self.tree.get_children()
        if children:
            self.tree.selection_set(children)
        return "break"

    def _on_row_press(self, event) -> None:
        if self.tree.identify_region(event.x, event.y) != "cell":
            self._drag_row_idx = None
            return
        row_id = self.tree.identify_row(event.y)
        self._drag_row_idx = int(row_id) if row_id else None
        self._drag_press_y = event.y
        self._row_drag_moved = False

    def _on_row_drag(self, event) -> None:
        if self._drag_row_idx is None:
            return
        if not self._row_drag_moved and abs(event.y - self._drag_press_y) >= 8:
            self._row_drag_moved = True

    def _on_row_release(self, event) -> None:
        if self._row_drag_moved and self._drag_row_idx is not None:
            target_id = self.tree.identify_row(event.y)
            if target_id:
                target_idx = int(target_id)
                src_idx = self._drag_row_idx
                if 0 <= src_idx < len(self.items) and 0 <= target_idx < len(self.items) and src_idx != target_idx:
                    item = self.items.pop(src_idx)
                    self.items.insert(target_idx, item)
                    self._refresh_tree(select_indices=[target_idx])
        self._drag_row_idx = None
        self._row_drag_moved = False

    def _open_selected_file(self) -> None:
        idxs = self._selected_indices()
        if idxs:
            p = self.items[idxs[0]]["path"]
            if os.path.isfile(p):
                os.startfile(p)

    def _open_selected_folder(self) -> None:
        idxs = self._selected_indices()
        if idxs:
            p = os.path.normpath(self.items[idxs[0]]["path"])
            if os.path.exists(p):
                subprocess.Popen(["explorer", f"/select,{p}"])

    def _on_right_click(self, event) -> None:
        row_id = self.tree.identify_row(event.y)
        if row_id and row_id not in self.tree.selection():
            self.tree.selection_set(row_id)
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label=self.i18n.t("table.add"), command=self.add_files_dialog)
        if self._selected_indices():
            menu.add_command(label=self.i18n.t("table.edit_title"), command=lambda: self._open_edit_dialog(self._selected_indices()[0]))
            menu.add_command(label=self.i18n.t("table.open_file"), command=self._open_selected_file)
            menu.add_command(label=self.i18n.t("table.open_folder"), command=self._open_selected_folder)
            menu.add_separator()
            menu.add_command(label=self.i18n.t("table.up"), command=self.move_up)
            menu.add_command(label=self.i18n.t("table.down"), command=self.move_down)
            menu.add_command(label=self.i18n.t("table.remove"), command=self.remove_selected)
            menu.add_command(label=self.i18n.t("table.reload"), command=self.reload_selected)
            menu.add_command(label=self.i18n.t("table.props"), command=self.show_properties)
            if self.on_set_output_dir:
                menu.add_command(label=self.i18n.t("table.set_out"), command=self.set_output_from_selected)
        menu.add_separator()
        menu.add_command(label=self.i18n.t("table.clear"), command=self.clear_all)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _sort_by(self, col: str) -> None:
        if col == "idx" or not self.items:
            return
        rev = not self._sort_reverse.get(col, False)
        self._sort_reverse[col] = rev
        key_map = {
            "filename": lambda x: x["filename"].lower(),
            "path": lambda x: x["path"].lower(),
            "pages": lambda x: int(x["page_count"]),
            "password": lambda x: x.get("password", ""),
            "version": lambda x: x.get("version", ""),
            "size": lambda x: int(x.get("size", 0)),
            "pageselection": lambda x: x.get("pages", ""),
        }
        self.items.sort(key=key_map.get(col, lambda x: x["filename"]), reverse=rev)
        self._refresh_tree()

    def _refresh_tree(self, select_indices: list[int] | None = None) -> None:
        self.tree.delete(*self.tree.get_children())
        cols = list(self.tree["columns"])
        for idx, it in enumerate(self.items):
            pages_disp = "🔒" if it.get("needs_password") else str(it.get("page_count", 0))
            pw_disp = "••••" if it.get("password") else ""
            row_map = {
                "idx": idx + 1,
                "filename": it["filename"],
                "path": it["path"],
                "pages": pages_disp,
                "password": pw_disp,
                "version": it.get("version", "-"),
                "size": format_bytes(int(it.get("size", 0))),
                "pageselection": it.get("pages", "All"),
            }
            vals = [row_map[c] for c in cols]
            self.tree.insert("", "end", iid=str(idx), values=vals)

        if select_indices:
            valid = [str(i) for i in select_indices if 0 <= i < len(self.items)]
            if valid:
                self.tree.selection_set(valid)
                self.tree.see(valid[0])

        if self.on_items_changed:
            self.on_items_changed(self.items)

    def get_items(self) -> list[dict]:
        return [dict(it) for it in self.items]

    def set_items(self, entries: list[dict]) -> None:
        self.items.clear()
        self.add_entries(entries)

    def refresh_i18n(self) -> None:
        for btn, key in self._btns:
            btn.configure(text=self.i18n.t(key))
        for col, key in self._col_keys.items():
            self.tree.heading(col, text=self.i18n.t(key))
