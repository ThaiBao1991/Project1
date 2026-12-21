"""CustomTkinter Dark-Mode Desktop UI for RarZipTool.

Implements:
- Drag & drop batch queue + C-engine ttk.Treeview (zero-lag with 5,000+ entries).
- Archive Bottleneck Inspector (small-file ratio, Zone.Identifier MOTW, Long Path, Smart Root).
- Selective extraction with 60fps live filter.
- Pause / Resume / Cancel controls, settings persistence, and Fast Compress tab.
"""

from __future__ import annotations

import json
import os
import queue
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Any, Optional

import customtkinter as ctk

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD  # type: ignore
except Exception:
    DND_FILES = None
    TkinterDnD = None

import archive_engine as eng

APP_DIR = os.path.dirname(os.path.abspath(__file__))
SETTINGS_PATH = os.path.join(APP_DIR, "settings.json")

COLORS = {
    "bg": "#0f141c",
    "surface": "#161d28",
    "card": "#1d2634",
    "card_alt": "#222d3d",
    "border": "#2d3b4e",
    "accent": "#3b82f6",
    "accent_hover": "#2563eb",
    "success": "#10b981",
    "warning": "#f59e0b",
    "danger": "#ef4444",
    "text": "#f1f5f9",
    "muted": "#94a3b8",
    "tree_bg": "#141b24",
    "tree_sel": "#2563eb",
}

DEFAULT_SETTINGS = {
    "last_output_dir": "",
    "extract_here": True,
    "root_mode": "smart",
    "engine": eng.ENGINE_AUTO,
    "threads": 8,
    "conflict": "overwrite",
    "skip_mtime": True,
    "open_after_done": True,
    "custom_7z": "",
    "custom_unrar": "",
    "compress_fmt": "zip",
    "compress_level": 6,
    "geometry": "1180x780",
}

ROOT_MODE_MAP = {
    "Thông minh (tránh lồng đôi)": "smart",
    "Tạo thư mục con theo tên file": "subfolder",
    "Giải nén trực tiếp vào đích": "direct",
}
ROOT_MODE_REV = {v: k for k, v in ROOT_MODE_MAP.items()}

CONFLICT_MAP = {
    "Ghi đè (Overwrite)": "overwrite",
    "Bỏ qua file đã có (Skip)": "skip",
    "Đổi tên tự động (_1, _2)": "rename",
}
CONFLICT_REV = {v: k for k, v in CONFLICT_MAP.items()}

ENGINE_CHOICE_MAP = {
    "Tự động tối ưu": eng.ENGINE_AUTO,
    "Parallel ZIP đa luồng": eng.ENGINE_FAST_ZIP,
    "Native C tar.exe (libarchive)": eng.ENGINE_TAR,
    "7-Zip (7z.exe)": eng.ENGINE_7Z,
    "WinRAR (UnRAR.exe)": eng.ENGINE_UNRAR,
    "Python py7zr": eng.ENGINE_PY7ZR,
}
ENGINE_CHOICE_REV = {v: k for k, v in ENGINE_CHOICE_MAP.items()}

COMPRESS_LEVEL_MAP = {
    "0 - Không nén (Lưu siêu nhanh)": 0,
    "1 - Nhanh nhất": 1,
    "6 - Cân bằng (Mặc định)": 6,
    "9 - Nén tối đa": 9,
}
COMPRESS_LEVEL_REV = {v: k for k, v in COMPRESS_LEVEL_MAP.items()}


def load_settings(path: str = SETTINGS_PATH) -> dict[str, Any]:
    """Load persisted settings safely with defaults fallback."""
    data = dict(DEFAULT_SETTINGS)
    try:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as fh:
                loaded = json.load(fh)
            if isinstance(loaded, dict):
                for k in DEFAULT_SETTINGS:
                    if k in loaded:
                        data[k] = loaded[k]
    except Exception:
        pass
    return data


def save_settings(data: dict[str, Any], path: str = SETTINGS_PATH) -> None:
    """Persist settings dictionary to JSON cleanly."""
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
    except Exception:
        pass


def create_root_window() -> ctk.CTk:
    """Create CTk root window with safe optional TkinterDnD support."""
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    if TkinterDnD is not None:
        try:
            class DnDCTk(ctk.CTk, TkinterDnD.DnDWrapper):
                def __init__(self, *args: Any, **kwargs: Any) -> None:
                    super().__init__(*args, **kwargs)
                    self.TkdndVersion = TkinterDnD._require(self)

            return DnDCTk()
        except Exception:
            pass
    return ctk.CTk()


class RarZipToolApp:
    """Main desktop application controller & view."""

    def __init__(self, root: ctk.CTk, initial_files: Optional[list[str]] = None) -> None:
        self.root = root
        self.settings = load_settings()
        self.ui_queue: queue.Queue[tuple[str, Any]] = queue.Queue()

        self.archive_queue: list[str] = []
        self.analyses: dict[str, eng.ArchiveAnalysis] = {}
        self.selected_archive: str = ""
        self.filtered_entries: list[eng.ArchiveEntry] = []

        self.compress_sources: list[str] = []
        self.last_extracted_dir: str = ""

        self.cancel_event = threading.Event()
        self.pause_event = threading.Event()
        self.is_busy = False
        self._closing = False

        self._configure_window()
        self._configure_ttk_styles()
        self._build_layout()
        self._restore_state()
        self._refresh_tool_badges()
        self._bind_dnd()

        if initial_files:
            self._add_archives(initial_files)

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.after(80, self._poll_queue)

    def _configure_window(self) -> None:
        self.root.title("RarZipTool — Giải Nén & Nén Siêu Tốc (ZIP / RAR / 7Z / TAR / ZST)")
        self.root.configure(fg_color=COLORS["bg"])
        self.root.minsize(980, 680)
        geom = str(self.settings.get("geometry") or "1180x780")
        try:
            self.root.geometry(geom)
        except Exception:
            self.root.geometry("1180x780")

    def _configure_ttk_styles(self) -> None:
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure(
            "Dark.Treeview",
            background=COLORS["tree_bg"],
            foreground=COLORS["text"],
            fieldbackground=COLORS["tree_bg"],
            borderwidth=0,
            rowheight=26,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=COLORS["card_alt"],
            foreground=COLORS["text"],
            borderwidth=0,
            relief="flat",
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", COLORS["tree_sel"])],
            foreground=[("selected", "#ffffff")],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", COLORS["border"])],
        )

    def _build_layout(self) -> None:
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        # Header Bar
        header = ctk.CTkFrame(self.root, fg_color=COLORS["surface"], corner_radius=0, height=58)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_columnconfigure(1, weight=1)

        title_box = ctk.CTkFrame(header, fg_color="transparent")
        title_box.grid(row=0, column=0, padx=16, pady=8, sticky="w")
        ctk.CTkLabel(
            title_box,
            text="RarZipTool",
            font=("Segoe UI", 20, "bold"),
            text_color=COLORS["text"],
        ).pack(side="left")
        ctk.CTkLabel(
            title_box,
            text="  |  Giải nén đa luồng & Native C libarchive",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        ).pack(side="left", pady=(2, 0))

        self.tool_badges_frame = ctk.CTkFrame(header, fg_color="transparent")
        self.tool_badges_frame.grid(row=0, column=1, padx=10, pady=8, sticky="e")

        ctk.CTkButton(
            header,
            text="Cài đặt Tool ngoài",
            width=140,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._open_tools_dialog,
        ).grid(row=0, column=2, padx=(4, 16), pady=8, sticky="e")

        # Tabs
        self.tabs = ctk.CTkTabview(
            self.root,
            fg_color=COLORS["bg"],
            segmented_button_fg_color=COLORS["surface"],
            segmented_button_selected_color=COLORS["accent"],
            segmented_button_unselected_color=COLORS["card"],
        )
        self.tabs.grid(row=1, column=0, padx=12, pady=(6, 12), sticky="nsew")
        self.tab_extract = self.tabs.add("Giải nén nhanh")
        self.tab_compress = self.tabs.add("Nén nhanh")

        self._build_extract_tab()
        self._build_compress_tab()

    def _build_extract_tab(self) -> None:
        tab = self.tab_extract
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(1, weight=1)

        # Top Drop & Queue Toolbar
        top_card = ctk.CTkFrame(tab, fg_color=COLORS["surface"], corner_radius=10)
        top_card.grid(row=0, column=0, sticky="ew", padx=6, pady=(4, 8))
        top_card.grid_columnconfigure(0, weight=1)

        btn_row = ctk.CTkFrame(top_card, fg_color="transparent")
        btn_row.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 6))
        btn_row.grid_columnconfigure(5, weight=1)

        ctk.CTkButton(
            btn_row,
            text="+ Thêm file nén",
            width=130,
            height=32,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            command=self._browse_archives,
        ).grid(row=0, column=0, padx=(0, 6))

        ctk.CTkButton(
            btn_row,
            text="+ Quét thư mục",
            width=125,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._browse_archive_folder,
        ).grid(row=0, column=1, padx=6)

        ctk.CTkButton(
            btn_row,
            text="Xóa mục chọn",
            width=110,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._remove_selected_queue,
        ).grid(row=0, column=2, padx=6)

        ctk.CTkButton(
            btn_row,
            text="Xóa tất cả",
            width=95,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["danger"],
            command=self._clear_queue,
        ).grid(row=0, column=3, padx=6)

        dnd_hint = (
            "Kéo & thả file .zip / .rar / .7z / .tar.gz / .zst vào đây"
            if DND_FILES is not None
            else "Chọn file .zip / .rar / .7z / .tar.gz / .zst bằng nút bên trái"
        )
        self.drop_label = ctk.CTkLabel(
            btn_row,
            text=dnd_hint,
            font=("Segoe UI", 11),
            text_color=COLORS["muted"],
            anchor="e",
        )
        self.drop_label.grid(row=0, column=5, sticky="e", padx=6)

        # Queue Treeview
        queue_frame = ctk.CTkFrame(top_card, fg_color=COLORS["tree_bg"], corner_radius=6, height=130)
        queue_frame.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 10))
        queue_frame.grid_propagate(False)
        queue_frame.grid_columnconfigure(0, weight=1)
        queue_frame.grid_rowconfigure(0, weight=1)

        self.queue_tree = ttk.Treeview(
            queue_frame,
            columns=("name", "fmt", "size", "files", "motw", "status"),
            show="headings",
            style="Dark.Treeview",
            selectmode="extended",
        )
        for col, title, width, anchor in [
            ("name", "File nén", 380, "w"),
            ("fmt", "Định dạng", 90, "center"),
            ("size", "Dung lượng", 105, "e"),
            ("files", "Số file", 95, "e"),
            ("motw", "MOTW / Mã hóa", 130, "center"),
            ("status", "Trạng thái", 210, "w"),
        ]:
            self.queue_tree.heading(col, text=title)
            self.queue_tree.column(col, width=width, anchor=anchor)

        q_sb = ttk.Scrollbar(queue_frame, orient="vertical", command=self.queue_tree.yview)
        self.queue_tree.configure(yscrollcommand=q_sb.set)
        self.queue_tree.grid(row=0, column=0, sticky="nsew")
        q_sb.grid(row=0, column=1, sticky="ns")
        self.queue_tree.bind("<<TreeviewSelect>>", self._on_queue_select)

        # Middle Split: Left = Diagnostic Inspector, Right = Preview & Filter
        mid_frame = ctk.CTkFrame(tab, fg_color="transparent")
        mid_frame.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 8))
        mid_frame.grid_columnconfigure(0, weight=2)
        mid_frame.grid_columnconfigure(1, weight=3)
        mid_frame.grid_rowconfigure(0, weight=1)

        # Left: Diagnostic Inspector
        diag_card = ctk.CTkFrame(mid_frame, fg_color=COLORS["surface"], corner_radius=10)
        diag_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        diag_card.grid_columnconfigure(0, weight=1)
        diag_card.grid_rowconfigure(2, weight=1)

        diag_hdr = ctk.CTkFrame(diag_card, fg_color="transparent")
        diag_hdr.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        diag_hdr.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            diag_hdr,
            text="Chẩn đoán hiệu năng giải nén",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text"],
        ).grid(row=0, column=0, sticky="w")

        self.btn_strip_motw = ctk.CTkButton(
            diag_hdr,
            text="Gỡ Zone.Identifier",
            width=130,
            height=26,
            fg_color=COLORS["warning"],
            text_color="#000000",
            hover_color="#d97706",
            command=self._strip_selected_motw,
            state="disabled",
        )
        self.btn_strip_motw.grid(row=0, column=1, sticky="e")

        self.diag_summary_label = ctk.CTkLabel(
            diag_card,
            text="Thêm file nén để xem phân tích cấu trúc & nguyên nhân chậm trên Windows.",
            font=("Segoe UI", 11),
            text_color=COLORS["muted"],
            justify="left",
            anchor="nw",
        )
        self.diag_summary_label.grid(row=1, column=0, sticky="ew", padx=12, pady=(2, 6))
        diag_card.bind(
            "<Configure>",
            lambda e: self.diag_summary_label.configure(wraplength=max(240, e.width - 28)),
        )

        self.diag_box = ctk.CTkTextbox(
            diag_card,
            fg_color=COLORS["card"],
            text_color=COLORS["text"],
            font=("Consolas", 11),
            wrap="word",
            corner_radius=8,
        )
        self.diag_box.grid(row=2, column=0, sticky="nsew", padx=12, pady=(0, 10))
        self.diag_box.configure(state="disabled")

        # Right: Entry Preview + Live Filter
        prev_card = ctk.CTkFrame(mid_frame, fg_color=COLORS["surface"], corner_radius=10)
        prev_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        prev_card.grid_columnconfigure(0, weight=1)
        prev_card.grid_rowconfigure(1, weight=1)

        prev_hdr = ctk.CTkFrame(prev_card, fg_color="transparent")
        prev_hdr.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 6))
        prev_hdr.grid_columnconfigure(1, weight=1)

        self.preview_count_label = ctk.CTkLabel(
            prev_hdr,
            text="Xem trước nội dung (0 mục)",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text"],
        )
        self.preview_count_label.grid(row=0, column=0, sticky="w", padx=(0, 10))

        self.var_filter = tk.StringVar()
        self.var_filter.trace_add("write", lambda *_: self._refresh_preview_tree())
        self.entry_filter = ctk.CTkEntry(
            prev_hdr,
            textvariable=self.var_filter,
            placeholder_text="Lọc nhanh tên file (60fps)...",
            height=30,
        )
        self.entry_filter.grid(row=0, column=1, sticky="ew", padx=(0, 8))

        self.var_selected_only = tk.BooleanVar(value=False)
        ctk.CTkCheckBox(
            prev_hdr,
            text="Chỉ giải nén mục đang chọn",
            variable=self.var_selected_only,
            font=("Segoe UI", 11),
        ).grid(row=0, column=2, sticky="e")

        prev_tree_wrap = ctk.CTkFrame(prev_card, fg_color=COLORS["tree_bg"], corner_radius=6)
        prev_tree_wrap.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 10))
        prev_tree_wrap.grid_columnconfigure(0, weight=1)
        prev_tree_wrap.grid_rowconfigure(0, weight=1)

        self.preview_tree = ttk.Treeview(
            prev_tree_wrap,
            columns=("path", "size", "modified"),
            show="headings",
            style="Dark.Treeview",
            selectmode="extended",
        )
        self.preview_tree.heading("path", text="Đường dẫn trong file nén")
        self.preview_tree.heading("size", text="Kích thước")
        self.preview_tree.heading("modified", text="Ngày sửa")
        self.preview_tree.column("path", width=370, anchor="w")
        self.preview_tree.column("size", width=95, anchor="e")
        self.preview_tree.column("modified", width=130, anchor="center")

        p_sb_y = ttk.Scrollbar(prev_tree_wrap, orient="vertical", command=self.preview_tree.yview)
        p_sb_x = ttk.Scrollbar(prev_tree_wrap, orient="horizontal", command=self.preview_tree.xview)
        self.preview_tree.configure(yscrollcommand=p_sb_y.set, xscrollcommand=p_sb_x.set)
        self.preview_tree.grid(row=0, column=0, sticky="nsew")
        p_sb_y.grid(row=0, column=1, sticky="ns")
        p_sb_x.grid(row=1, column=0, sticky="ew")

        # Bottom Controls & Progress Card
        ctrl_card = ctk.CTkFrame(tab, fg_color=COLORS["surface"], corner_radius=10)
        ctrl_card.grid(row=2, column=0, sticky="ew", padx=6, pady=(0, 4))
        ctrl_card.grid_columnconfigure(0, weight=1)

        # Row 1: Output path
        out_row = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        out_row.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 6))
        out_row.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(out_row, text="Thư mục đích:", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, padx=(0, 8), sticky="w"
        )
        self.var_output_dir = tk.StringVar()
        self.entry_output_dir = ctk.CTkEntry(out_row, textvariable=self.var_output_dir, height=32)
        self.entry_output_dir.grid(row=0, column=1, sticky="ew", padx=(0, 8))

        ctk.CTkButton(
            out_row,
            text="Chọn thư mục...",
            width=120,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._browse_output_dir,
        ).grid(row=0, column=2, padx=(0, 10))

        self.var_extract_here = tk.BooleanVar(value=True)
        ctk.CTkCheckBox(
            out_row,
            text="Cùng thư mục file gốc",
            variable=self.var_extract_here,
            command=self._toggle_extract_here,
        ).grid(row=0, column=3, sticky="e")

        # Row 2: Extraction options
        opt_row = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        opt_row.grid(row=1, column=0, sticky="ew", padx=12, pady=4)

        ctk.CTkLabel(opt_row, text="Thư mục gốc:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 4))
        self.var_root_mode = tk.StringVar(value="Thông minh (tránh lồng đôi)")
        ctk.CTkOptionMenu(
            opt_row,
            variable=self.var_root_mode,
            values=list(ROOT_MODE_MAP.keys()),
            width=205,
            height=30,
        ).pack(side="left", padx=(0, 12))

        ctk.CTkLabel(opt_row, text="Engine:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 4))
        self.var_engine = tk.StringVar(value="Tự động tối ưu")
        ctk.CTkOptionMenu(
            opt_row,
            variable=self.var_engine,
            values=list(ENGINE_CHOICE_MAP.keys()),
            width=195,
            height=30,
        ).pack(side="left", padx=(0, 12))

        ctk.CTkLabel(opt_row, text="Trùng file:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 4))
        self.var_conflict = tk.StringVar(value="Ghi đè (Overwrite)")
        ctk.CTkOptionMenu(
            opt_row,
            variable=self.var_conflict,
            values=list(CONFLICT_MAP.keys()),
            width=175,
            height=30,
        ).pack(side="left", padx=(0, 12))

        ctk.CTkLabel(opt_row, text="Mật khẩu:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 4))
        self.var_password = tk.StringVar()
        self.entry_password = ctk.CTkEntry(
            opt_row, textvariable=self.var_password, show="*", width=130, height=30, placeholder_text="(nếu có)"
        )
        self.entry_password.pack(side="left", padx=(0, 4))
        self._show_pw = False
        self.btn_toggle_pw = ctk.CTkButton(
            opt_row,
            text="Hiện",
            width=50,
            height=30,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._toggle_password_visibility,
        )
        self.btn_toggle_pw.pack(side="left")

        # Row 3: Threads & Flags
        opt_row2 = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        opt_row2.grid(row=2, column=0, sticky="ew", padx=12, pady=4)

        self.var_threads = tk.IntVar(value=8)
        self.lbl_threads = ctk.CTkLabel(opt_row2, text="Luồng ZIP: 8", font=("Segoe UI", 11))
        self.lbl_threads.pack(side="left", padx=(0, 6))
        self.slider_threads = ctk.CTkSlider(
            opt_row2,
            from_=1,
            to=16,
            number_of_steps=15,
            width=150,
            command=self._on_threads_change,
        )
        self.slider_threads.set(8)
        self.slider_threads.pack(side="left", padx=(0, 18))

        self.var_skip_mtime = tk.BooleanVar(value=True)
        ctk.CTkCheckBox(
            opt_row2,
            text="Bỏ ghi mtime (giảm IOPS NTFS)",
            variable=self.var_skip_mtime,
            font=("Segoe UI", 11),
        ).pack(side="left", padx=(0, 18))

        self.var_open_after = tk.BooleanVar(value=True)
        ctk.CTkCheckBox(
            opt_row2,
            text="Mở thư mục sau khi giải nén",
            variable=self.var_open_after,
            font=("Segoe UI", 11),
        ).pack(side="left")

        # Row 4: Progress + Action Buttons
        prog_row = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        prog_row.grid(row=3, column=0, sticky="ew", padx=12, pady=(6, 12))
        prog_row.grid_columnconfigure(0, weight=1)

        prog_left = ctk.CTkFrame(prog_row, fg_color="transparent")
        prog_left.grid(row=0, column=0, sticky="ew", padx=(0, 12))
        prog_left.grid_columnconfigure(0, weight=1)

        self.lbl_progress = ctk.CTkLabel(
            prog_left,
            text="Sẵn sàng.",
            font=("Segoe UI", 11),
            text_color=COLORS["muted"],
            anchor="w",
        )
        self.lbl_progress.grid(row=0, column=0, sticky="ew")

        self.progress_bar = ctk.CTkProgressBar(prog_left, height=12)
        self.progress_bar.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        self.progress_bar.set(0)

        act_btns = ctk.CTkFrame(prog_row, fg_color="transparent")
        act_btns.grid(row=0, column=1, sticky="e")

        self.btn_extract = ctk.CTkButton(
            act_btns,
            text="Giải nén nhanh",
            width=150,
            height=38,
            font=("Segoe UI", 13, "bold"),
            fg_color=COLORS["success"],
            hover_color="#059669",
            command=self._start_extract,
        )
        self.btn_extract.pack(side="left", padx=4)

        self.btn_pause = ctk.CTkButton(
            act_btns,
            text="Tạm dừng",
            width=95,
            height=38,
            fg_color=COLORS["warning"],
            text_color="#000000",
            hover_color="#d97706",
            command=self._toggle_pause,
            state="disabled",
        )
        self.btn_pause.pack(side="left", padx=4)

        self.btn_cancel = ctk.CTkButton(
            act_btns,
            text="Hủy",
            width=70,
            height=38,
            fg_color=COLORS["danger"],
            hover_color="#dc2626",
            command=self._cancel_active,
            state="disabled",
        )
        self.btn_cancel.pack(side="left", padx=4)

        self.btn_open_dest = ctk.CTkButton(
            act_btns,
            text="Mở đích",
            width=85,
            height=38,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._open_last_destination,
        )
        self.btn_open_dest.pack(side="left", padx=(4, 0))

    def _build_compress_tab(self) -> None:
        tab = self.tab_compress
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(1, weight=1)

        top_bar = ctk.CTkFrame(tab, fg_color=COLORS["surface"], corner_radius=10)
        top_bar.grid(row=0, column=0, sticky="ew", padx=6, pady=(4, 8))

        ctk.CTkButton(
            top_bar,
            text="+ Thêm file",
            width=115,
            height=32,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            command=self._add_compress_files,
        ).pack(side="left", padx=(12, 6), pady=10)

        ctk.CTkButton(
            top_bar,
            text="+ Thêm thư mục",
            width=130,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._add_compress_folder,
        ).pack(side="left", padx=6, pady=10)

        ctk.CTkButton(
            top_bar,
            text="Xóa nguồn",
            width=95,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["danger"],
            command=self._clear_compress_sources,
        ).pack(side="left", padx=6, pady=10)

        list_wrap = ctk.CTkFrame(tab, fg_color=COLORS["tree_bg"], corner_radius=8)
        list_wrap.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 8))
        list_wrap.grid_columnconfigure(0, weight=1)
        list_wrap.grid_rowconfigure(0, weight=1)

        self.comp_tree = ttk.Treeview(
            list_wrap,
            columns=("path", "kind", "size"),
            show="headings",
            style="Dark.Treeview",
        )
        self.comp_tree.heading("path", text="Nguồn cần nén")
        self.comp_tree.heading("kind", text="Loại")
        self.comp_tree.heading("size", text="Dung lượng")
        self.comp_tree.column("path", width=650, anchor="w")
        self.comp_tree.column("kind", width=110, anchor="center")
        self.comp_tree.column("size", width=120, anchor="e")
        c_sb = ttk.Scrollbar(list_wrap, orient="vertical", command=self.comp_tree.yview)
        self.comp_tree.configure(yscrollcommand=c_sb.set)
        self.comp_tree.grid(row=0, column=0, sticky="nsew")
        c_sb.grid(row=0, column=1, sticky="ns")

        comp_ctrl = ctk.CTkFrame(tab, fg_color=COLORS["surface"], corner_radius=10)
        comp_ctrl.grid(row=2, column=0, sticky="ew", padx=6, pady=(0, 4))
        comp_ctrl.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(comp_ctrl, text="File nén đầu ra:", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, padx=(12, 8), pady=(10, 6), sticky="w"
        )
        self.var_comp_out = tk.StringVar()
        ctk.CTkEntry(comp_ctrl, textvariable=self.var_comp_out, height=32).grid(
            row=0, column=1, sticky="ew", padx=(0, 8), pady=(10, 6)
        )
        ctk.CTkButton(
            comp_ctrl,
            text="Lưu thành...",
            width=110,
            height=32,
            fg_color=COLORS["card_alt"],
            hover_color=COLORS["border"],
            command=self._browse_compress_output,
        ).grid(row=0, column=2, padx=(0, 12), pady=(10, 6))

        comp_opts = ctk.CTkFrame(comp_ctrl, fg_color="transparent")
        comp_opts.grid(row=1, column=0, columnspan=3, sticky="ew", padx=12, pady=(4, 12))

        ctk.CTkLabel(comp_opts, text="Định dạng:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 6))
        self.var_comp_fmt = tk.StringVar(value="zip")
        ctk.CTkOptionMenu(
            comp_opts,
            variable=self.var_comp_fmt,
            values=["zip", "tar.zst", "tar.gz", "7z"],
            width=110,
            height=30,
        ).pack(side="left", padx=(0, 14))

        ctk.CTkLabel(comp_opts, text="Mức nén:", font=("Segoe UI", 11)).pack(side="left", padx=(0, 6))
        self.var_comp_level = tk.StringVar(value="6 - Cân bằng (Mặc định)")
        ctk.CTkOptionMenu(
            comp_opts,
            variable=self.var_comp_level,
            values=list(COMPRESS_LEVEL_MAP.keys()),
            width=210,
            height=30,
        ).pack(side="left", padx=(0, 14))

        ctk.CTkLabel(comp_opts, text="Mật khẩu (zip/7z):", font=("Segoe UI", 11)).pack(side="left", padx=(0, 6))
        self.var_comp_pw = tk.StringVar()
        ctk.CTkEntry(comp_opts, textvariable=self.var_comp_pw, show="*", width=130, height=30).pack(
            side="left", padx=(0, 14)
        )

        self.btn_compress = ctk.CTkButton(
            comp_opts,
            text="Nén ngay",
            width=130,
            height=36,
            font=("Segoe UI", 13, "bold"),
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            command=self._start_compress,
        )
        self.btn_compress.pack(side="right")

    def _restore_state(self) -> None:
        self.var_output_dir.set(str(self.settings.get("last_output_dir", "")))
        self.var_extract_here.set(bool(self.settings.get("extract_here", True)))
        self.var_root_mode.set(ROOT_MODE_REV.get(self.settings.get("root_mode", "smart"), "Thông minh (tránh lồng đôi)"))
        self.var_engine.set(ENGINE_CHOICE_REV.get(self.settings.get("engine", eng.ENGINE_AUTO), "Tự động tối ưu"))
        self.var_conflict.set(CONFLICT_REV.get(self.settings.get("conflict", "overwrite"), "Ghi đè (Overwrite)"))

        threads = int(self.settings.get("threads", 8) or 8)
        threads = max(1, min(16, threads))
        self.var_threads.set(threads)
        self.slider_threads.set(threads)
        self.lbl_threads.configure(text=f"Luồng ZIP: {threads}")

        self.var_skip_mtime.set(bool(self.settings.get("skip_mtime", True)))
        self.var_open_after.set(bool(self.settings.get("open_after_done", True)))
        self.var_comp_fmt.set(str(self.settings.get("compress_fmt", "zip")))
        self.var_comp_level.set(COMPRESS_LEVEL_REV.get(int(self.settings.get("compress_level", 6)), "6 - Cân bằng (Mặc định)"))
        self._toggle_extract_here()

    def _collect_settings(self) -> dict[str, Any]:
        return {
            "last_output_dir": self.var_output_dir.get().strip(),
            "extract_here": bool(self.var_extract_here.get()),
            "root_mode": ROOT_MODE_MAP.get(self.var_root_mode.get(), "smart"),
            "engine": ENGINE_CHOICE_MAP.get(self.var_engine.get(), eng.ENGINE_AUTO),
            "threads": int(self.var_threads.get()),
            "conflict": CONFLICT_MAP.get(self.var_conflict.get(), "overwrite"),
            "skip_mtime": bool(self.var_skip_mtime.get()),
            "open_after_done": bool(self.var_open_after.get()),
            "custom_7z": str(self.settings.get("custom_7z", "")),
            "custom_unrar": str(self.settings.get("custom_unrar", "")),
            "compress_fmt": self.var_comp_fmt.get(),
            "compress_level": COMPRESS_LEVEL_MAP.get(self.var_comp_level.get(), 6),
            "geometry": self.root.geometry(),
        }

    def _refresh_tool_badges(self) -> None:
        for child in self.tool_badges_frame.winfo_children():
            child.destroy()
        tools = eng.detect_tools(
            str(self.settings.get("custom_7z", "")),
            str(self.settings.get("custom_unrar", "")),
        )
        badges = [
            ("ZIP Parallel", True),
            ("tar.exe", bool(tools["tar"])),
            ("pyzipper", bool(tools["pyzipper"])),
            ("py7zr", bool(tools["py7zr"])),
            ("7z.exe", bool(tools["7z"])),
            ("UnRAR", bool(tools["unrar"])),
        ]
        for label, ok in badges:
            ctk.CTkLabel(
                self.tool_badges_frame,
                text=f" {label} ",
                font=("Segoe UI", 10, "bold"),
                fg_color="#14532d" if ok else "#334155",
                text_color="#86efac" if ok else "#94a3b8",
                corner_radius=6,
                height=24,
            ).pack(side="left", padx=3)

    def _bind_dnd(self) -> None:
        if DND_FILES is None or not hasattr(self.root, "drop_target_register"):
            return
        try:
            self.root.drop_target_register(DND_FILES)
            self.root.dnd_bind("<<Drop>>", self._on_drop_files)
        except Exception:
            pass

    def _on_drop_files(self, event: Any) -> None:
        raw = getattr(event, "data", "") or ""
        try:
            paths = list(self.root.tk.splitlist(raw))
        except Exception:
            paths = [raw]
        active_tab = self.tabs.get()
        if active_tab == "Nén nhanh":
            self._add_compress_items(paths)
        else:
            expanded: list[str] = []
            for p in paths:
                if os.path.isdir(p):
                    for name in os.listdir(p):
                        full = os.path.join(p, name)
                        if os.path.isfile(full) and eng.is_supported_archive(full):
                            expanded.append(full)
                elif os.path.isfile(p):
                    expanded.append(p)
            self._add_archives(expanded)

    def _browse_archives(self) -> None:
        exts = " ".join(f"*{e}" for e in eng.SUPPORTED_EXTRACT_EXTS)
        paths = filedialog.askopenfilenames(
            title="Chọn file nén cần giải nén",
            filetypes=[
                ("Archive Files", exts),
                ("ZIP / RAR / 7Z", "*.zip *.rar *.7z"),
                ("TAR / GZ / ZST", "*.tar *.tar.gz *.tgz *.tar.zst *.tar.xz *.gz *.bz2 *.xz"),
                ("All Files", "*.*"),
            ],
        )
        if paths:
            self._add_archives(list(paths))

    def _browse_archive_folder(self) -> None:
        folder = filedialog.askdirectory(title="Chọn thư mục chứa file nén")
        if not folder:
            return
        found = [
            os.path.join(folder, f)
            for f in os.listdir(folder)
            if os.path.isfile(os.path.join(folder, f)) and eng.is_supported_archive(f)
        ]
        if not found:
            messagebox.showinfo("RarZipTool", "Không tìm thấy file nén hỗ trợ nào trong thư mục này.")
            return
        self._add_archives(found)

    def _add_archives(self, paths: list[str]) -> None:
        added: list[str] = []
        for p in paths:
            abs_p = os.path.abspath(p)
            if not os.path.isfile(abs_p):
                continue
            if abs_p in self.archive_queue:
                continue
            self.archive_queue.append(abs_p)
            added.append(abs_p)
            size_str = eng.format_size(os.path.getsize(abs_p))
            fmt = eng.get_archive_ext(abs_p).lstrip(".").upper() or "FILE"
            self.queue_tree.insert(
                "",
                "end",
                iid=abs_p,
                values=(os.path.basename(abs_p), fmt, size_str, "...", "...", "Đang phân tích..."),
            )

        if added:
            if not self.selected_archive:
                self.queue_tree.selection_set(added[0])
                self.selected_archive = added[0]
            if self.var_extract_here.get() or not self.var_output_dir.get().strip():
                self.var_output_dir.set(os.path.dirname(added[0]))
            threading.Thread(target=self._analyze_worker, args=(added,), daemon=True).start()

    def _analyze_worker(self, paths: list[str]) -> None:
        c7z = str(self.settings.get("custom_7z", ""))
        curar = str(self.settings.get("custom_unrar", ""))
        for p in paths:
            analysis = eng.analyze_archive(p, c7z, curar)
            self.ui_queue.put(("analyzed", (p, analysis)))

    def _remove_selected_queue(self) -> None:
        if self.is_busy:
            return
        for iid in self.queue_tree.selection():
            self.queue_tree.delete(iid)
            if iid in self.archive_queue:
                self.archive_queue.remove(iid)
            self.analyses.pop(iid, None)
        if self.selected_archive not in self.archive_queue:
            self.selected_archive = self.archive_queue[0] if self.archive_queue else ""
            if self.selected_archive:
                self.queue_tree.selection_set(self.selected_archive)
            self._render_selected_inspector()

    def _clear_queue(self) -> None:
        if self.is_busy:
            return
        for iid in self.queue_tree.get_children():
            self.queue_tree.delete(iid)
        self.archive_queue.clear()
        self.analyses.clear()
        self.selected_archive = ""
        self._render_selected_inspector()

    def _on_queue_select(self, _event: Any = None) -> None:
        sel = self.queue_tree.selection()
        if not sel:
            return
        self.selected_archive = sel[0]
        if self.var_extract_here.get():
            self.var_output_dir.set(os.path.dirname(self.selected_archive))
        self._render_selected_inspector()

    def _render_selected_inspector(self) -> None:
        if not self.selected_archive:
            self.diag_summary_label.configure(
                text="Thêm file nén để xem phân tích cấu trúc & nguyên nhân chậm trên Windows."
            )
            self._set_diag_text("")
            self.btn_strip_motw.configure(state="disabled")
            self._refresh_preview_tree()
            return

        analysis = self.analyses.get(self.selected_archive)
        if analysis is None:
            self.diag_summary_label.configure(text=f"Đang phân tích {os.path.basename(self.selected_archive)}...")
            self._set_diag_text("")
            return

        pct_4k = (analysis.small_under_4k / max(1, analysis.file_count)) * 100.0
        summary = (
            f"File: {os.path.basename(analysis.path)}\n"
            f"Nén: {eng.format_size(analysis.archive_size)}  →  Giải nén: {eng.format_size(analysis.uncompressed_size)}  |  "
            f"{analysis.file_count:,} file, {analysis.dir_count:,} thư mục\n"
            f"File < 4KB: {analysis.small_under_4k:,} ({pct_4k:.1f}%)  |  Max path: {analysis.max_path_len} ký tự"
        )
        self.diag_summary_label.configure(text=summary)
        self.btn_strip_motw.configure(state="normal" if analysis.has_motw else "disabled")

        lines = list(analysis.diagnosis_notes)
        if analysis.top_extensions:
            ext_str = ", ".join(f"{e} ({c:,})" for e, c in analysis.top_extensions)
            lines.append(f"Top định dạng bên trong: {ext_str}")
        self._set_diag_text("\n\n".join(f"• {ln}" for ln in lines))
        self._refresh_preview_tree()

    def _set_diag_text(self, text: str) -> None:
        self.diag_box.configure(state="normal")
        self.diag_box.delete("1.0", "end")
        self.diag_box.insert("1.0", text)
        self.diag_box.configure(state="disabled")

    def _refresh_preview_tree(self) -> None:
        for iid in self.preview_tree.get_children():
            self.preview_tree.delete(iid)

        analysis = self.analyses.get(self.selected_archive) if self.selected_archive else None
        if analysis is None:
            self.preview_count_label.configure(text="Xem trước nội dung (0 mục)")
            return

        query = self.var_filter.get().strip().lower()
        entries = analysis.entries
        matched = [
            e for e in entries
            if (not query or query in e.name.lower())
        ]
        self.filtered_entries = matched

        # Cap initial tree render at 5,000 items to keep Treeview instantaneous
        display_cap = 5000
        shown = matched[:display_cap]
        for idx, entry in enumerate(shown):
            size_txt = "<DIR>" if entry.is_dir else eng.format_size(entry.size)
            self.preview_tree.insert(
                "",
                "end",
                iid=str(idx),
                values=(entry.name, size_txt, entry.modified),
            )
        suffix = f" (hiển thị {len(shown):,}/{len(matched):,})" if len(matched) > display_cap else f" ({len(matched):,} mục)"
        self.preview_count_label.configure(text=f"Xem trước nội dung{suffix}")

    def _strip_selected_motw(self) -> None:
        if not self.selected_archive:
            return
        if eng.remove_zone_identifier(self.selected_archive):
            analysis = self.analyses.get(self.selected_archive)
            if analysis:
                analysis = eng.analyze_archive(
                    self.selected_archive,
                    str(self.settings.get("custom_7z", "")),
                    str(self.settings.get("custom_unrar", "")),
                )
                self.analyses[self.selected_archive] = analysis
                self._update_queue_row(self.selected_archive, analysis, "Sẵn sàng (đã gỡ MOTW)")
                self._render_selected_inspector()

    def _update_queue_row(self, path: str, analysis: eng.ArchiveAnalysis, status: str) -> None:
        if not self.queue_tree.exists(path):
            return
        flags: list[str] = []
        if analysis.has_motw:
            flags.append("MOTW")
        if analysis.is_encrypted:
            flags.append("Mật khẩu")
        flag_str = ", ".join(flags) if flags else "Sạch"
        self.queue_tree.item(
            path,
            values=(
                os.path.basename(path),
                analysis.format_name,
                eng.format_size(analysis.archive_size),
                f"{analysis.file_count:,}",
                flag_str,
                status,
            ),
        )

    def _toggle_extract_here(self) -> None:
        if self.var_extract_here.get():
            self.entry_output_dir.configure(state="disabled")
            if self.selected_archive:
                self.var_output_dir.set(os.path.dirname(self.selected_archive))
        else:
            self.entry_output_dir.configure(state="normal")

    def _browse_output_dir(self) -> None:
        folder = filedialog.askdirectory(title="Chọn thư mục đích giải nén")
        if folder:
            self.var_extract_here.set(False)
            self._toggle_extract_here()
            self.var_output_dir.set(folder)

    def _on_threads_change(self, val: float) -> None:
        n = max(1, min(16, int(round(val))))
        self.var_threads.set(n)
        self.lbl_threads.configure(text=f"Luồng ZIP: {n}")

    def _toggle_password_visibility(self) -> None:
        self._show_pw = not self._show_pw
        self.entry_password.configure(show="" if self._show_pw else "*")
        self.btn_toggle_pw.configure(text="Ẩn" if self._show_pw else "Hiện")

    def _open_tools_dialog(self) -> None:
        win = ctk.CTkToplevel(self.root)
        win.title("Cấu hình công cụ ngoài (tùy chọn)")
        win.geometry("600x260")
        win.transient(self.root)
        win.grab_set()
        win.configure(fg_color=COLORS["surface"])
        win.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            win,
            text="Chỉ cần thiết nếu bạn muốn giải nén file .RAR có mật khẩu (bsdtar không hỗ trợ RAR đặt mật khẩu).",
            font=("Segoe UI", 11),
            text_color=COLORS["muted"],
            wraplength=560,
            justify="left",
        ).grid(row=0, column=0, columnspan=3, padx=16, pady=(14, 10), sticky="w")

        var_7z = tk.StringVar(value=str(self.settings.get("custom_7z", "")))
        var_rar = tk.StringVar(value=str(self.settings.get("custom_unrar", "")))

        ctk.CTkLabel(win, text="Đường dẫn 7z.exe:").grid(row=1, column=0, padx=(16, 8), pady=8, sticky="w")
        ctk.CTkEntry(win, textvariable=var_7z).grid(row=1, column=1, sticky="ew", pady=8)
        ctk.CTkButton(
            win,
            text="Chọn...",
            width=80,
            command=lambda: var_7z.set(filedialog.askopenfilename(filetypes=[("7z.exe", "*.exe")]) or var_7z.get()),
        ).grid(row=1, column=2, padx=(8, 16), pady=8)

        ctk.CTkLabel(win, text="Đường dẫn UnRAR.exe:").grid(row=2, column=0, padx=(16, 8), pady=8, sticky="w")
        ctk.CTkEntry(win, textvariable=var_rar).grid(row=2, column=1, sticky="ew", pady=8)
        ctk.CTkButton(
            win,
            text="Chọn...",
            width=80,
            command=lambda: var_rar.set(filedialog.askopenfilename(filetypes=[("UnRAR.exe", "*.exe")]) or var_rar.get()),
        ).grid(row=2, column=2, padx=(8, 16), pady=8)

        def save_and_close() -> None:
            self.settings["custom_7z"] = var_7z.get().strip()
            self.settings["custom_unrar"] = var_rar.get().strip()
            save_settings(self._collect_settings())
            self._refresh_tool_badges()
            win.destroy()

        ctk.CTkButton(
            win,
            text="Lưu cấu hình",
            width=140,
            fg_color=COLORS["accent"],
            command=save_and_close,
        ).grid(row=3, column=0, columnspan=3, pady=18)

    def _set_busy(self, busy: bool) -> None:
        self.is_busy = busy
        state_idle = "disabled" if busy else "normal"
        state_busy = "normal" if busy else "disabled"
        self.btn_extract.configure(state=state_idle)
        self.btn_compress.configure(state=state_idle)
        self.btn_pause.configure(state=state_busy)
        self.btn_cancel.configure(state=state_busy)

    def _start_extract(self) -> None:
        if self.is_busy:
            return
        if not self.archive_queue:
            messagebox.showwarning("RarZipTool", "Vui lòng thêm ít nhất 1 file nén vào danh sách.")
            return

        selected_members: Optional[list[str]] = None
        if self.var_selected_only.get():
            sel_iids = self.preview_tree.selection()
            if not sel_iids:
                messagebox.showwarning("RarZipTool", "Bạn đã bật 'Chỉ giải nén mục đang chọn' nhưng chưa chọn mục nào ở bảng bên phải.")
                return
            selected_members = []
            for iid in sel_iids:
                idx = int(iid)
                if 0 <= idx < len(self.filtered_entries):
                    selected_members.append(self.filtered_entries[idx].name)

        targets = [self.selected_archive] if (selected_members and self.selected_archive) else list(self.archive_queue)
        if not self.var_extract_here.get() and not self.var_output_dir.get().strip():
            messagebox.showwarning("RarZipTool", "Vui lòng chọn thư mục đích.")
            return

        self.cancel_event.clear()
        self.pause_event.clear()
        self.btn_pause.configure(text="Tạm dừng")
        self._set_busy(True)
        self.progress_bar.set(0)

        opts_template = {
            "extract_here": bool(self.var_extract_here.get()),
            "output_dir": self.var_output_dir.get().strip(),
            "root_mode": ROOT_MODE_MAP.get(self.var_root_mode.get(), "smart"),
            "engine": ENGINE_CHOICE_MAP.get(self.var_engine.get(), eng.ENGINE_AUTO),
            "threads": int(self.var_threads.get()),
            "conflict": CONFLICT_MAP.get(self.var_conflict.get(), "overwrite"),
            "password": self.var_password.get(),
            "selected_members": selected_members,
            "skip_mtime": bool(self.var_skip_mtime.get()),
            "custom_7z": str(self.settings.get("custom_7z", "")),
            "custom_unrar": str(self.settings.get("custom_unrar", "")),
        }

        threading.Thread(
            target=self._extract_worker,
            args=(targets, opts_template),
            daemon=True,
        ).start()

    def _extract_worker(self, targets: list[str], cfg: dict[str, Any]) -> None:
        results: list[eng.ExtractResult] = []
        for idx, path in enumerate(targets, start=1):
            if self.cancel_event.is_set():
                break
            out_dir = os.path.dirname(path) if cfg["extract_here"] else cfg["output_dir"]
            opts = eng.ExtractOptions(
                output_dir=out_dir,
                root_mode=cfg["root_mode"],
                engine=cfg["engine"],
                threads=cfg["threads"],
                conflict=cfg["conflict"],
                password=cfg["password"],
                selected_members=cfg["selected_members"],
                skip_mtime=cfg["skip_mtime"],
                custom_7z=cfg["custom_7z"],
                custom_unrar=cfg["custom_unrar"],
            )
            self.ui_queue.put(("row_status", (path, f"Đang giải nén ({idx}/{len(targets)})...")))

            def on_prog(p: eng.ExtractProgress, cur_path: str = path) -> None:
                self.ui_queue.put(("progress", (cur_path, idx, len(targets), p)))

            res = eng.extract_archive(
                path,
                opts,
                progress_cb=on_prog,
                cancel_event=self.cancel_event,
                pause_event=self.pause_event,
                analysis=self.analyses.get(path),
            )
            results.append(res)
            status_txt = (
                "Đã hủy"
                if res.cancelled
                else f"Xong {res.extracted_files:,} file ({res.elapsed_sec:.2f}s)"
                if res.success
                else f"Lỗi ({res.failed_files})"
            )
            self.ui_queue.put(("row_status", (path, status_txt)))

        self.ui_queue.put(("extract_done", results))

    def _toggle_pause(self) -> None:
        if not self.is_busy:
            return
        if self.pause_event.is_set():
            self.pause_event.clear()
            self.btn_pause.configure(text="Tạm dừng")
            self.lbl_progress.configure(text="Đang tiếp tục giải nén...")
        else:
            self.pause_event.set()
            self.btn_pause.configure(text="Tiếp tục")
            self.lbl_progress.configure(text="Đã tạm dừng.")

    def _cancel_active(self) -> None:
        if not self.is_busy:
            return
        self.cancel_event.set()
        self.pause_event.clear()
        self.lbl_progress.configure(text="Đang hủy tác vụ...")

    def _open_last_destination(self) -> None:
        target = self.last_extracted_dir or self.var_output_dir.get().strip()
        if target and os.path.isdir(target):
            os.startfile(target)  # type: ignore[attr-defined]
        else:
            messagebox.showinfo("RarZipTool", "Chưa có thư mục đích hợp lệ để mở.")

    # --- Compress tab handlers ---
    def _add_compress_files(self) -> None:
        paths = filedialog.askopenfilenames(title="Chọn các file cần nén")
        if paths:
            self._add_compress_items(list(paths))

    def _add_compress_folder(self) -> None:
        folder = filedialog.askdirectory(title="Chọn thư mục cần nén")
        if folder:
            self._add_compress_items([folder])

    def _add_compress_items(self, paths: list[str]) -> None:
        for p in paths:
            abs_p = os.path.abspath(p)
            if not os.path.exists(abs_p) or abs_p in self.compress_sources:
                continue
            self.compress_sources.append(abs_p)
            is_dir = os.path.isdir(abs_p)
            size_txt = "<Thư mục>" if is_dir else eng.format_size(os.path.getsize(abs_p))
            self.comp_tree.insert(
                "",
                "end",
                iid=abs_p,
                values=(abs_p, "Thư mục" if is_dir else "File", size_txt),
            )
        if self.compress_sources and not self.var_comp_out.get().strip():
            first = self.compress_sources[0]
            fmt = self.var_comp_fmt.get()
            self.var_comp_out.set(f"{first}.{fmt}")

    def _clear_compress_sources(self) -> None:
        for iid in self.comp_tree.get_children():
            self.comp_tree.delete(iid)
        self.compress_sources.clear()

    def _browse_compress_output(self) -> None:
        fmt = self.var_comp_fmt.get()
        path = filedialog.asksaveasfilename(
            title="Chọn nơi lưu file nén",
            defaultextension=f".{fmt}",
            filetypes=[("Archive", f"*.{fmt}"), ("All Files", "*.*")],
        )
        if path:
            self.var_comp_out.set(path)

    def _start_compress(self) -> None:
        if self.is_busy:
            return
        if not self.compress_sources:
            messagebox.showwarning("RarZipTool", "Vui lòng thêm file hoặc thư mục cần nén.")
            return
        out_path = self.var_comp_out.get().strip()
        if not out_path:
            messagebox.showwarning("RarZipTool", "Vui lòng chọn đường dẫn file nén đầu ra.")
            return

        self.cancel_event.clear()
        self.pause_event.clear()
        self._set_busy(True)
        self.progress_bar.set(0)

        opts = eng.CompressOptions(
            sources=list(self.compress_sources),
            output_path=out_path,
            fmt=self.var_comp_fmt.get(),
            level=COMPRESS_LEVEL_MAP.get(self.var_comp_level.get(), 6),
            password=self.var_comp_pw.get(),
            custom_7z=str(self.settings.get("custom_7z", "")),
        )
        threading.Thread(target=self._compress_worker, args=(opts,), daemon=True).start()

    def _compress_worker(self, opts: eng.CompressOptions) -> None:
        def on_prog(p: eng.ExtractProgress) -> None:
            self.ui_queue.put(("progress", (opts.output_path, 1, 1, p)))

        res = eng.compress_files(opts, progress_cb=on_prog, cancel_event=self.cancel_event)
        self.ui_queue.put(("compress_done", res))

    # --- Queue Polling ---
    def _poll_queue(self) -> None:
        if self._closing:
            return
        try:
            while True:
                kind, payload = self.ui_queue.get_nowait()
                if kind == "analyzed":
                    path, analysis = payload
                    self.analyses[path] = analysis
                    status = "Cảnh báo lỗi đọc" if analysis.inspect_error else "Sẵn sàng"
                    self._update_queue_row(path, analysis, status)
                    if path == self.selected_archive:
                        self._render_selected_inspector()
                elif kind == "row_status":
                    path, status = payload
                    analysis = self.analyses.get(path)
                    if analysis:
                        self._update_queue_row(path, analysis, status)
                elif kind == "progress":
                    cur_path, idx, total_jobs, p = payload
                    frac = (
                        p.done_files / max(1, p.total_files)
                        if p.total_files > 0
                        else 0.0
                    )
                    self.progress_bar.set(min(1.0, max(0.0, frac)))
                    short_file = p.current_file[-55:] if len(p.current_file) > 55 else p.current_file
                    self.lbl_progress.configure(
                        text=(
                            f"[{idx}/{total_jobs}] {p.engine_used}  |  "
                            f"{p.done_files:,}/{p.total_files:,} file  |  "
                            f"{p.files_per_sec:,.0f} files/s  |  {p.speed_mbps:.1f} MB/s  |  "
                            f"{p.elapsed_sec:.2f}s  |  {short_file}"
                        )
                    )
                elif kind == "extract_done":
                    self._handle_extract_done(payload)
                elif kind == "compress_done":
                    self._handle_compress_done(payload)
        except queue.Empty:
            pass
        if not self._closing:
            self.root.after(80, self._poll_queue)

    def _handle_extract_done(self, results: list[eng.ExtractResult]) -> None:
        self._set_busy(False)
        self.progress_bar.set(1.0 if results and all(r.success for r in results) else 0.0)
        save_settings(self._collect_settings())

        if not results:
            self.lbl_progress.configure(text="Đã hủy.")
            return

        total_files = sum(r.extracted_files for r in results)
        total_sec = sum(r.elapsed_sec for r in results)
        total_errors = [err for r in results for err in r.errors]
        self.last_extracted_dir = results[-1].output_dir

        if any(r.cancelled for r in results):
            self.lbl_progress.configure(text=f"Đã hủy. Đã giải nén {total_files:,} file trong {total_sec:.2f}s.")
            return

        fps = total_files / max(0.001, total_sec)
        self.lbl_progress.configure(
            text=f"Hoàn tất {total_files:,} file trong {total_sec:.2f}s ({fps:,.0f} files/s) → {self.last_extracted_dir}"
        )
        if total_errors:
            preview = "\n".join(total_errors[:8])
            messagebox.showwarning(
                "RarZipTool - Hoàn tất có cảnh báo",
                f"Đã giải nén {total_files:,} file ({total_sec:.2f}s), nhưng gặp {len(total_errors)} lỗi:\n\n{preview}",
            )
        elif self.var_open_after.get() and os.path.isdir(self.last_extracted_dir):
            try:
                os.startfile(self.last_extracted_dir)  # type: ignore[attr-defined]
            except Exception:
                pass

    def _handle_compress_done(self, res: eng.ExtractResult) -> None:
        self._set_busy(False)
        if res.success:
            self.progress_bar.set(1.0)
            self.last_extracted_dir = res.output_dir
            size_txt = eng.format_size(os.path.getsize(res.archive_path)) if os.path.isfile(res.archive_path) else ""
            self.lbl_progress.configure(
                text=f"Nén xong {res.extracted_files:,} file ({size_txt}) trong {res.elapsed_sec:.2f}s → {res.archive_path}"
            )
            messagebox.showinfo("RarZipTool", f"Nén thành công:\n{res.archive_path}\nDung lượng: {size_txt} ({res.elapsed_sec:.2f}s)")
        else:
            self.progress_bar.set(0)
            err = "\n".join(res.errors) or "Lỗi không xác định"
            self.lbl_progress.configure(text=f"Nén thất bại: {err}")
            messagebox.showerror("RarZipTool - Lỗi nén", err)

    def on_close(self) -> None:
        self._closing = True
        self.cancel_event.set()
        self.pause_event.clear()
        save_settings(self._collect_settings())
        try:
            self.root.quit()
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass
