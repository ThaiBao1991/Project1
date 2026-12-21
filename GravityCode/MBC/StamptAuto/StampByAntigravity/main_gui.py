"""
main_gui.py — Giao diện Tkinter cho StampByAntigravity
=======================================================
=======================================================================
AI ASSISTANT — ĐỌC TRƯỚC KHI CHỈNH SỬA BẤT KỲ ĐIỀU GÌ:
  1. Đọc ProjectLog.md trong cùng thư mục này
  2. self.stamp_bbox_pdf  = PDF points    (chuẩn dùng cho engine & preview)
     self.exact_center    = PDF points    (chuẩn dùng cho engine & preview)
     self.stamp_bbox      = canvas pixels (tương thích ngược JSON cũ)
  3. all_configs = {"[Ảnh] Tên": "/full/path.json"} — init trong __init__
  4. Config lưu vào stamp_configs/Image/ hoặc stamp_configs/Text/
  5. Giữ nguyên tên config khi lưu để không ảnh hưởng MS Access VBA
=======================================================================
"""
import sys
import os
import json
import io
import traceback
from datetime import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
from PIL import Image, ImageTk
import fitz

import config_generator
import StampByAntigravity


class StampApp:
    def __init__(self, root):
        self.root = root
        self.root.title("StampByAntigravity — Công cụ Đóng Dấu PDF Chuyên Nghiệp")
        self.root.geometry("1420x900")
        self.root.minsize(1100, 720)
        try:
            self.root.state("zoomed")
        except Exception:
            pass

        self.script_dir = os.path.dirname(os.path.abspath(__file__))

        # --- Shared Variables ---
        self.folder_path = tk.StringVar()
        self.pdf_sample_path = tk.StringVar()
        self.stamp_image_path = tk.StringVar()
        self.scale_percent = tk.DoubleVar(value=100.0)
        self.scale_text_var = tk.StringVar(value="100.0")
        self.file_format = tk.StringVar(value="pdf")
        self.config_name = None

        # --- Image Match Variables ---
        self.use_template_matching = tk.BooleanVar(value=True)
        self.match_threshold = tk.DoubleVar(value=80.0)
        self.match_threshold_str = tk.StringVar(value="80.0")

        # --- Text Anchor Variables ---
        self.use_text_anchor = tk.BooleanVar(value=False)
        self.anchor_text = tk.StringVar()
        self.text_match_mode = tk.StringVar(value="first")
        self.text_match_count = tk.IntVar(value=1)
        self.text_match_count_str = tk.StringVar(value="1")
        self.text_offset_x = tk.DoubleVar(value=0.0)
        self.text_offset_y = tk.DoubleVar(value=0.0)
        self.text_offset_x_str = tk.StringVar(value="0.0")
        self.text_offset_y_str = tk.StringVar(value="0.0")
        self.text_sort_reading_order = tk.BooleanVar(value=True)
        self.text_case_sensitive = tk.BooleanVar(value=False)
        self.text_exact_match = tk.BooleanVar(value=False)

        # --- Advanced Options ---
        self.use_annotation = tk.BooleanVar(value=False)
        self.remove_mode = tk.BooleanVar(value=False)

        # --- PDF & Preview State ---
        self.current_page_num = 0
        self.total_pages = 0
        self.current_pdf_doc = None
        self.current_page = None
        self.zoom_factor = 1.0
        self._page_2x_cache = {}
        self.display_image = None
        self.display_width = 1
        self.display_height = 1
        self.display_scale_x = 1.0
        self.display_scale_y = 1.0
        self.template_image_original = None
        self._stamp_pil_cache = None
        self._stamp_pil_cache_path = ""
        self._overlay_photos = []

        # --- Drawing & Stamp Positioning State ---
        self.start_x = None
        self.start_y = None
        self.drag_rect_id = None
        self.stamp_bbox = None        # canvas coords (legacy compatibility)
        self.stamp_bbox_pdf = None    # PDF points [x0, y0, x1, y1]
        self.stamp_center = None      # canvas coords (legacy compatibility)
        self.exact_center = None      # PDF points (cx, cy)

        # --- Live Text Preview State ---
        self._preview_after_id = None
        self._syncing_vars = False
        self._last_all_matches = []
        self._last_selected_matches = []
        self.active_text_match_global_idx = None

        # --- Config Registry & Status ---
        self.all_configs = {}
        self.status_config_var = tk.StringVar(value="Chưa chọn cấu hình")
        self.status_view_var = tk.StringVar(value="Zoom: 100% | Trang: 0/0")
        self.status_msg_var = tk.StringVar(value="Sẵn sàng")

        self._scroll_containers = []
        self._configure_styles()
        self.setup_ui()
        self._bind_live_traces()
        self.refresh_category_list()
        self._update_text_mode_controls()
        self._update_context_hint()
        self.log("Khởi động thành công. Hỗ trợ nhận diện ảnh đa tỉ lệ và tìm kiếm văn bản trực quan.")

    # ------------------------------------------------------------------
    # Styling & Scrollable Helper
    # ------------------------------------------------------------------
    def _configure_styles(self):
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except Exception:
            pass

        bg = "#f4f6f9"
        card_bg = "#ffffff"
        border_col = "#d8dee9"
        text_dark = "#1e293b"
        text_muted = "#64748b"
        accent = "#2563eb"
        accent_hover = "#1d4ed8"
        success = "#059669"
        success_hover = "#047857"

        self.root.configure(bg=bg)
        style.configure(".", font=("Segoe UI", 9), background=bg, foreground=text_dark)
        style.configure("TFrame", background=bg)
        style.configure("Card.TFrame", background=card_bg)
        style.configure("TLabel", background=bg, foreground=text_dark)
        style.configure("Card.TLabel", background=card_bg, foreground=text_dark)
        style.configure("Muted.TLabel", background=card_bg, foreground=text_muted, font=("Segoe UI", 8))
        style.configure("TLabelframe", background=card_bg, bordercolor=border_col, relief="solid", borderwidth=1)
        style.configure("TLabelframe.Label", background=card_bg, foreground="#0f172a", font=("Segoe UI", 9, "bold"))
        style.configure("TCheckbutton", background=card_bg, foreground=text_dark)
        style.configure("TEntry", fieldbackground="#ffffff", padding=(4, 3))
        style.configure("TCombobox", fieldbackground="#ffffff", padding=(4, 3))
        style.configure("TSpinbox", fieldbackground="#ffffff", padding=(3, 2))
        style.configure("TNotebook", background=bg, tabmargins=[2, 4, 2, 0])
        style.configure("TNotebook.Tab", padding=[12, 6], font=("Segoe UI", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#ffffff")], foreground=[("selected", accent)])

        style.configure("Primary.TButton", background=accent, foreground="#ffffff", font=("Segoe UI", 9, "bold"), padding=(12, 6))
        style.map("Primary.TButton", background=[("active", accent_hover), ("pressed", accent_hover)])

        style.configure("Success.TButton", background=success, foreground="#ffffff", font=("Segoe UI", 9, "bold"), padding=(10, 6))
        style.map("Success.TButton", background=[("active", success_hover), ("pressed", success_hover)])

        style.configure("Toolbar.TButton", padding=(6, 3))
        style.configure("Small.TButton", padding=(6, 2))

        style.configure("Treeview", background="#ffffff", fieldbackground="#ffffff", rowheight=22, font=("Segoe UI", 8))
        style.configure("Treeview.Heading", font=("Segoe UI", 8, "bold"), background="#e2e8f0", foreground="#0f172a")

    def _create_scrollable_container(self, parent):
        outer = ttk.Frame(parent)
        outer.pack(fill=tk.BOTH, expand=True)

        canvas = tk.Canvas(outer, bg="#f4f6f9", highlightthickness=0, borderwidth=0)
        vbar = ttk.Scrollbar(outer, orient=tk.VERTICAL, command=canvas.yview)
        canvas.configure(yscrollcommand=vbar.set)

        vbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        inner = ttk.Frame(canvas, padding=(6, 6, 8, 8))
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _on_inner_configure(_event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def _on_canvas_configure(event):
            canvas.itemconfigure(win_id, width=event.width)

        inner.bind("<Configure>", _on_inner_configure)
        canvas.bind("<Configure>", _on_canvas_configure)
        self._scroll_containers.append((canvas, inner))
        return inner

    # ------------------------------------------------------------------
    # Main UI Construction
    # ------------------------------------------------------------------
    def setup_ui(self):
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=6, pady=(6, 2))

        left_frame = ttk.Frame(main_paned, width=490)
        main_paned.add(left_frame, weight=0)

        right_frame = ttk.Frame(main_paned)
        main_paned.add(right_frame, weight=1)

        # ----- CỘT TRÁI: NOTEBOOK -----
        self.notebook = ttk.Notebook(left_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self.tab_image = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_image, text="Đóng Dấu Hình Ảnh")

        self.tab_text = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_text, text="Đóng Dấu Theo Chữ")

        self.tab_log = ttk.Frame(self.notebook, padding=8)
        self.notebook.add(self.tab_log, text="Nhật Ký")

        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

        self.build_image_tab()
        self.build_text_tab()
        self.build_log_tab()

        # ----- CỘT PHẢI: TOOLBAR + HINT + PREVIEW CANVAS -----
        toolbar = ttk.Frame(right_frame, padding=(4, 2))
        toolbar.pack(fill=tk.X)

        ttk.Button(toolbar, text="⏮", command=self.first_page, width=3, style="Toolbar.TButton").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="◀ Trước", command=self.prev_page, width=8, style="Toolbar.TButton").pack(side=tk.LEFT, padx=2)
        self.page_label = ttk.Label(toolbar, text="Trang 0/0", font=("Segoe UI", 9, "bold"), width=11, anchor="center")
        self.page_label.pack(side=tk.LEFT, padx=6)
        ttk.Button(toolbar, text="Sau ▶", command=self.next_page, width=8, style="Toolbar.TButton").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="⏭", command=self.last_page, width=3, style="Toolbar.TButton").pack(side=tk.LEFT, padx=2)

        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=2)

        ttk.Label(toolbar, text="Zoom:").pack(side=tk.LEFT, padx=(0, 4))
        ttk.Button(toolbar, text="−", command=lambda: self.adjust_zoom(-0.15), width=3, style="Toolbar.TButton").pack(side=tk.LEFT, padx=1)
        self.zoom_label = ttk.Label(toolbar, text="100%", font=("Segoe UI", 9, "bold"), width=6, anchor="center")
        self.zoom_label.pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="+", command=lambda: self.adjust_zoom(0.15), width=3, style="Toolbar.TButton").pack(side=tk.LEFT, padx=1)
        ttk.Button(toolbar, text="100%", command=lambda: self.set_zoom(1.0), width=5, style="Toolbar.TButton").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Vừa khung", command=self.fit_zoom_to_width, width=9, style="Toolbar.TButton").pack(side=tk.LEFT, padx=2)

        hint_bar = tk.Frame(right_frame, bg="#e0ecff", padx=8, pady=4)
        hint_bar.pack(fill=tk.X, padx=2, pady=(2, 4))
        self.hint_label = tk.Label(
            hint_bar, text="", bg="#e0ecff", fg="#1e3a8a",
            font=("Segoe UI", 8, "italic"), anchor="w", justify=tk.LEFT
        )
        self.hint_label.pack(fill=tk.X)

        self.canvas_frame = ttk.Frame(right_frame)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.h_scroll = ttk.Scrollbar(self.canvas_frame, orient=tk.HORIZONTAL)
        self.v_scroll = ttk.Scrollbar(self.canvas_frame, orient=tk.VERTICAL)

        self.canvas = tk.Canvas(
            self.canvas_frame,
            bg="#475569",
            cursor="cross",
            highlightthickness=1,
            highlightbackground="#cbd5e1",
            xscrollcommand=self.h_scroll.set,
            yscrollcommand=self.v_scroll.set,
        )
        self.h_scroll.config(command=self.canvas.xview)
        self.v_scroll.config(command=self.canvas.yview)

        self.h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas.bind("<ButtonPress-1>", self.on_mouse_down)
        self.canvas.bind("<B1-Motion>", self.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.on_mouse_up)
        self.canvas.bind("<Double-Button-1>", self.on_double_click_center)

        # Điều hướng cuộn & zoom thống nhất theo vị trí chuột
        self.root.bind_all("<MouseWheel>", self._route_mousewheel)
        self.root.bind_all("<Shift-MouseWheel>", self._route_shift_mousewheel)
        self.root.bind_all("<Control-MouseWheel>", self._route_ctrl_mousewheel)

        # ----- STATUS BAR -----
        status_bar = tk.Frame(self.root, bg="#e2e8f0", height=24)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        tk.Label(status_bar, textvariable=self.status_config_var, bg="#e2e8f0", fg="#0f172a", font=("Segoe UI", 8, "bold"), padx=8).pack(side=tk.LEFT)
        tk.Label(status_bar, text="|", bg="#e2e8f0", fg="#94a3b8").pack(side=tk.LEFT)
        tk.Label(status_bar, textvariable=self.status_view_var, bg="#e2e8f0", fg="#334155", font=("Segoe UI", 8), padx=8).pack(side=tk.LEFT)
        tk.Label(status_bar, textvariable=self.status_msg_var, bg="#e2e8f0", fg="#1e40af", font=("Segoe UI", 8), padx=8, anchor="e").pack(side=tk.RIGHT, fill=tk.X, expand=True)

    @staticmethod
    def _is_descendant(widget, ancestor):
        cur = widget
        while cur is not None:
            if cur is ancestor:
                return True
            cur = getattr(cur, "master", None)
        return False

    def _route_mousewheel(self, event):
        w = event.widget
        if w is self.canvas:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            return
        if hasattr(self, "match_tree") and self._is_descendant(w, self.match_tree):
            return
        if hasattr(self, "log_text") and self._is_descendant(w, self.log_text):
            return
        for sc_canvas, inner in self._scroll_containers:
            if self._is_descendant(w, sc_canvas) or self._is_descendant(w, inner):
                if sc_canvas.winfo_height() < inner.winfo_reqheight():
                    sc_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
                break

    def _route_shift_mousewheel(self, event):
        if event.widget is self.canvas:
            self.canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")

    def _route_ctrl_mousewheel(self, event):
        if event.widget is self.canvas:
            delta = 0.12 if event.delta > 0 else -0.12
            self.adjust_zoom(delta)

    # ------------------------------------------------------------------
    # Shared Sections & Tab Builders
    # ------------------------------------------------------------------
    def _build_file_and_stamp_sections(self, container, tab_type):
        # Section 1: Cấu hình & Đường dẫn
        sec_cfg = ttk.LabelFrame(container, text="1. Cấu hình & Đường dẫn tệp", padding=8)
        sec_cfg.pack(fill=tk.X, pady=(0, 6))
        sec_cfg.columnconfigure(1, weight=1)

        ttk.Label(sec_cfg, text="Cấu hình:", style="Card.TLabel").grid(row=0, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        combo = ttk.Combobox(sec_cfg, values=[], state="readonly")
        if tab_type == "image":
            self.combo_image = combo
        else:
            self.combo_text = combo
        combo.grid(row=0, column=1, sticky=tk.EW, pady=3)
        combo.bind("<<ComboboxSelected>>", lambda _e, t=tab_type: self.load_selected_config(t))

        btn_cfg_box = ttk.Frame(sec_cfg, style="Card.TFrame")
        btn_cfg_box.grid(row=0, column=2, sticky=tk.E, padx=(6, 0))
        ttk.Button(btn_cfg_box, text="Tải", command=lambda t=tab_type: self.load_selected_config(t), width=5, style="Small.TButton").pack(side=tk.LEFT, padx=(0, 3))
        ttk.Button(btn_cfg_box, text="Xóa", command=lambda t=tab_type: self.delete_config(t), width=5, style="Small.TButton").pack(side=tk.LEFT)

        ttk.Label(sec_cfg, text="Thư mục:", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        ttk.Entry(sec_cfg, textvariable=self.folder_path).grid(row=1, column=1, sticky=tk.EW, pady=3)
        ttk.Button(sec_cfg, text="Chọn", command=self.select_folder, width=7, style="Small.TButton").grid(row=1, column=2, sticky=tk.E, padx=(6, 0), pady=3)

        ttk.Label(sec_cfg, text="PDF mẫu:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        ttk.Entry(sec_cfg, textvariable=self.pdf_sample_path).grid(row=2, column=1, sticky=tk.EW, pady=3)
        ttk.Button(sec_cfg, text="Chọn", command=self.select_pdf_sample, width=7, style="Small.TButton").grid(row=2, column=2, sticky=tk.E, padx=(6, 0), pady=3)

        ttk.Label(sec_cfg, text="Ảnh dấu:", style="Card.TLabel").grid(row=3, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        ttk.Entry(sec_cfg, textvariable=self.stamp_image_path).grid(row=3, column=1, sticky=tk.EW, pady=3)
        ttk.Button(sec_cfg, text="Chọn", command=self.select_stamp_image, width=7, style="Small.TButton").grid(row=3, column=2, sticky=tk.E, padx=(6, 0), pady=3)

        # Section 2: Tỉ lệ & Loại đóng dấu (không còn bị Separator đè chữ)
        sec_stamp = ttk.LabelFrame(container, text="2. Con dấu & Tỉ lệ", padding=8)
        sec_stamp.pack(fill=tk.X, pady=(0, 6))
        sec_stamp.columnconfigure(1, weight=1)

        ttk.Label(sec_stamp, text="Tỉ lệ ảnh (%):", style="Card.TLabel").grid(row=0, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        slider = ttk.Scale(sec_stamp, from_=5, to=300, variable=self.scale_percent, orient=tk.HORIZONTAL)
        slider.grid(row=0, column=1, sticky=tk.EW, pady=3, padx=(0, 8))

        spin_wrap = ttk.Frame(sec_stamp, style="Card.TFrame")
        spin_wrap.grid(row=0, column=2, sticky=tk.E, pady=3)
        scale_spin = ttk.Spinbox(
            spin_wrap, from_=1.0, to=500.0, increment=1.0,
            textvariable=self.scale_text_var, width=7
        )
        scale_spin.pack(side=tk.LEFT)
        scale_spin.bind("<Return>", lambda _e: self._apply_scale_text())
        ttk.Label(spin_wrap, text="%", style="Card.TLabel").pack(side=tk.LEFT, padx=(3, 0))

        ttk.Label(sec_stamp, text="Loại đóng dấu:", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, pady=(4, 2), padx=(0, 6))
        ttk.Checkbutton(
            sec_stamp,
            text="Đóng dấu Nổi (Có thể xoá)",
            variable=self.use_annotation
        ).grid(row=1, column=1, columnspan=2, sticky=tk.W, pady=(4, 2))

    def _build_action_section(self, container):
        sec_act = ttk.LabelFrame(container, text="4. Hành động", padding=8)
        sec_act.pack(fill=tk.X, pady=(0, 4))

        top_row = ttk.Frame(sec_act, style="Card.TFrame")
        top_row.pack(fill=tk.X, pady=(0, 6))
        ttk.Checkbutton(top_row, text="Chế độ Gỡ Dấu (Unstamp)", variable=self.remove_mode).pack(side=tk.LEFT)

        btn_row = ttk.Frame(sec_act, style="Card.TFrame")
        btn_row.pack(fill=tk.X)
        btn_row.columnconfigure(0, weight=1)
        btn_row.columnconfigure(1, weight=1)
        btn_row.columnconfigure(2, weight=1)

        ttk.Button(btn_row, text="Lưu Cấu Hình", command=self.save_config, style="Success.TButton").grid(row=0, column=0, sticky=tk.EW, padx=(0, 4))
        ttk.Button(btn_row, text="Test Dấu", command=self.test_stamp).grid(row=0, column=1, sticky=tk.EW, padx=2)
        ttk.Button(btn_row, text="START", command=self.start_stamp_all, style="Primary.TButton").grid(row=0, column=2, sticky=tk.EW, padx=(4, 0))

    def build_image_tab(self):
        container = self._create_scrollable_container(self.tab_image)
        self._build_file_and_stamp_sections(container, "image")

        sec_img = ttk.LabelFrame(container, text="3. Nhận diện Hình Ảnh (Template Matching)", padding=8)
        sec_img.pack(fill=tk.X, pady=(0, 6))
        sec_img.columnconfigure(1, weight=1)

        ttk.Checkbutton(
            sec_img,
            text="Sử dụng nhận diện vị trí ảnh (Multi-scale)",
            variable=self.use_template_matching
        ).grid(row=0, column=0, columnspan=3, sticky=tk.W, pady=3)

        ttk.Label(sec_img, text="Độ tương đồng (%):", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        thresh_spin = ttk.Spinbox(
            sec_img, from_=30.0, to=100.0, increment=1.0,
            textvariable=self.match_threshold_str, width=8
        )
        thresh_spin.grid(row=1, column=1, sticky=tk.W, pady=3)

        ttk.Label(sec_img, text="Khoanh vùng mẫu:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        self.bbox_label = ttk.Label(sec_img, text="Chưa chọn vùng", foreground="#dc2626", background="#ffffff")
        self.bbox_label.grid(row=2, column=1, sticky=tk.W, pady=3)
        ttk.Button(sec_img, text="Xóa vùng", command=self.clear_clip_bbox, width=9, style="Small.TButton").grid(row=2, column=2, sticky=tk.E, pady=3)

        ttk.Label(sec_img, text="Tâm con dấu:", style="Card.TLabel").grid(row=3, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        self.center_label = ttk.Label(sec_img, text="Chưa xác định", foreground="#2563eb", background="#ffffff")
        self.center_label.grid(row=3, column=1, sticky=tk.W, pady=3)
        ttk.Button(sec_img, text="Xóa tâm", command=self.clear_stamp_center, width=9, style="Small.TButton").grid(row=3, column=2, sticky=tk.E, pady=3)

        self._build_action_section(container)

    def build_text_tab(self):
        container = self._create_scrollable_container(self.tab_text)
        self._build_file_and_stamp_sections(container, "text")

        sec_txt = ttk.LabelFrame(container, text="3. Tìm Kiếm Chữ (Text Anchor) & Live Preview", padding=8)
        sec_txt.pack(fill=tk.X, pady=(0, 6))
        sec_txt.columnconfigure(1, weight=1)
        sec_txt.columnconfigure(3, weight=1)

        ttk.Label(sec_txt, text="Chữ cần tìm:", style="Card.TLabel").grid(row=0, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        ttk.Entry(sec_txt, textvariable=self.anchor_text).grid(row=0, column=1, columnspan=3, sticky=tk.EW, pady=3)

        # Bộ lọc chính xác
        filter_box = ttk.Frame(sec_txt, style="Card.TFrame")
        filter_box.grid(row=1, column=0, columnspan=4, sticky=tk.EW, pady=(2, 4))
        ttk.Checkbutton(
            filter_box,
            text="Sắp xếp trên → dưới, trái → phải (Khuyên dùng)",
            variable=self.text_sort_reading_order
        ).pack(anchor=tk.W, pady=1)
        sub_filter = ttk.Frame(filter_box, style="Card.TFrame")
        sub_filter.pack(fill=tk.X, pady=1)
        ttk.Checkbutton(sub_filter, text="Phân biệt Hoa / Thường", variable=self.text_case_sensitive).pack(side=tk.LEFT, padx=(0, 14))
        ttk.Checkbutton(sub_filter, text="Khớp nguyên ô / từ độc lập", variable=self.text_exact_match).pack(side=tk.LEFT)

        # Chế độ chọn vị trí
        ttk.Label(sec_txt, text="Chế độ đóng:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        mode_combo = ttk.Combobox(
            sec_txt,
            textvariable=self.text_match_mode,
            values=["first", "last", "nth", "custom", "all"],
            state="readonly",
            width=10
        )
        mode_combo.grid(row=2, column=1, sticky=tk.W, pady=3)

        self.text_count_label = ttk.Label(sec_txt, text="Số lượng:", style="Card.TLabel")
        self.text_count_label.grid(row=2, column=2, sticky=tk.E, pady=3, padx=(6, 4))
        self.text_count_spin = ttk.Spinbox(
            sec_txt, from_=1, to=999, increment=1,
            textvariable=self.text_match_count_str, width=7
        )
        self.text_count_spin.grid(row=2, column=3, sticky=tk.W, pady=3)

        # Offset X / Y
        ttk.Label(sec_txt, text="Lệch X (pt):", style="Card.TLabel").grid(row=3, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        ttk.Spinbox(
            sec_txt, from_=-1000.0, to=1000.0, increment=1.0,
            textvariable=self.text_offset_x_str, width=10
        ).grid(row=3, column=1, sticky=tk.W, pady=3)

        ttk.Label(sec_txt, text="Lệch Y (pt):", style="Card.TLabel").grid(row=3, column=2, sticky=tk.E, pady=3, padx=(6, 4))
        ttk.Spinbox(
            sec_txt, from_=-1000.0, to=1000.0, increment=1.0,
            textvariable=self.text_offset_y_str, width=10
        ).grid(row=3, column=3, sticky=tk.W, pady=3)

        # Vùng giới hạn tìm kiếm (Clip)
        ttk.Label(sec_txt, text="Vùng tìm:", style="Card.TLabel").grid(row=4, column=0, sticky=tk.W, pady=3, padx=(0, 6))
        self.text_clip_label = ttk.Label(sec_txt, text="Toàn trang", foreground="#059669", background="#ffffff")
        self.text_clip_label.grid(row=4, column=1, columnspan=2, sticky=tk.W, pady=3)
        self.btn_clear_text_clip = ttk.Button(
            sec_txt, text="Xóa vùng giới hạn", command=self.clear_clip_bbox, style="Small.TButton"
        )
        self.btn_clear_text_clip.grid(row=4, column=3, sticky=tk.E, pady=3)

        # Bảng tóm tắt kết quả tìm thấy
        ttk.Separator(sec_txt, orient=tk.HORIZONTAL).grid(row=5, column=0, columnspan=4, sticky=tk.EW, pady=6)
        self.match_summary_label = ttk.Label(
            sec_txt, text="Kết quả tìm thấy: Chưa có dữ liệu PDF",
            foreground="#0f172a", background="#ffffff", font=("Segoe UI", 8, "bold")
        )
        self.match_summary_label.grid(row=6, column=0, columnspan=4, sticky=tk.W, pady=(0, 4))

        tree_wrap = ttk.Frame(sec_txt, style="Card.TFrame")
        tree_wrap.grid(row=7, column=0, columnspan=4, sticky=tk.NSEW)
        tree_wrap.columnconfigure(0, weight=1)

        cols = ("idx", "page", "pos", "text", "status")
        self.match_tree = ttk.Treeview(tree_wrap, columns=cols, show="headings", height=5, selectmode="browse")
        self.match_tree.heading("idx", text="#")
        self.match_tree.heading("page", text="Tr")
        self.match_tree.heading("pos", text="X, Y (pt)")
        self.match_tree.heading("text", text="Nội dung")
        self.match_tree.heading("status", text="Trạng thái")

        self.match_tree.column("idx", width=32, anchor="center", stretch=False)
        self.match_tree.column("page", width=32, anchor="center", stretch=False)
        self.match_tree.column("pos", width=80, anchor="center", stretch=False)
        self.match_tree.column("text", width=185, anchor="w", stretch=True)
        self.match_tree.column("status", width=80, anchor="center", stretch=False)

        self.match_tree.tag_configure("selected_match", background="#dcfce7", foreground="#166534")
        self.match_tree.tag_configure("skipped_match", background="#fef3c7", foreground="#92400e")

        tree_scroll = ttk.Scrollbar(tree_wrap, orient=tk.VERTICAL, command=self.match_tree.yview)
        self.match_tree.configure(yscrollcommand=tree_scroll.set)
        self.match_tree.grid(row=0, column=0, sticky=tk.NSEW)
        tree_scroll.grid(row=0, column=1, sticky=tk.NS)
        self.match_tree.bind("<<TreeviewSelect>>", self.on_match_tree_select)

        self._build_action_section(container)

    def build_log_tab(self):
        self.log_text = tk.Text(self.tab_log, wrap=tk.WORD, font=("Consolas", 9), bg="#ffffff", fg="#1e293b")
        scrollbar = ttk.Scrollbar(self.tab_log, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # ------------------------------------------------------------------
    # Variable Traces & Synchronization
    # ------------------------------------------------------------------
    def _bind_live_traces(self):
        self.scale_percent.trace_add("write", lambda *_: self._on_scale_double_changed())
        self.scale_text_var.trace_add("write", lambda *_: self._apply_scale_text())
        self.match_threshold_str.trace_add("write", lambda *_: self._apply_threshold_text())
        self.text_match_count_str.trace_add("write", lambda *_: self._apply_count_text())
        self.text_offset_x_str.trace_add("write", lambda *_: self._apply_offset_text())
        self.text_offset_y_str.trace_add("write", lambda *_: self._apply_offset_text())

        for var in (
            self.anchor_text,
            self.text_sort_reading_order,
            self.text_case_sensitive,
            self.text_exact_match,
            self.stamp_image_path,
        ):
            var.trace_add("write", lambda *_: self.schedule_live_preview())

        self.text_match_mode.trace_add("write", lambda *_: self._on_text_mode_changed())

    def _on_scale_double_changed(self):
        if self._syncing_vars:
            return
        try:
            val = float(self.scale_percent.get())
        except (tk.TclError, ValueError):
            return
        self._syncing_vars = True
        try:
            self.scale_text_var.set(f"{val:.1f}")
        finally:
            self._syncing_vars = False
        self.schedule_live_preview(delay_ms=40)

    def _apply_scale_text(self):
        if self._syncing_vars:
            return
        txt = self.scale_text_var.get().replace("%", "").strip()
        if not txt:
            return
        try:
            val = float(txt)
        except ValueError:
            return
        if val <= 0:
            return
        self._syncing_vars = True
        try:
            self.scale_percent.set(val)
        finally:
            self._syncing_vars = False
        self.schedule_live_preview(delay_ms=120)

    def _apply_threshold_text(self):
        if self._syncing_vars:
            return
        try:
            val = float(self.match_threshold_str.get().strip())
            self.match_threshold.set(val)
        except ValueError:
            pass

    def _apply_count_text(self):
        if self._syncing_vars:
            return
        try:
            val = max(1, int(float(self.text_match_count_str.get().strip())))
            self.text_match_count.set(val)
            self.schedule_live_preview(delay_ms=120)
        except ValueError:
            pass

    def _apply_offset_text(self):
        if self._syncing_vars:
            return
        changed = False
        try:
            x_val = float(self.text_offset_x_str.get().strip())
            self.text_offset_x.set(x_val)
            changed = True
        except ValueError:
            pass
        try:
            y_val = float(self.text_offset_y_str.get().strip())
            self.text_offset_y.set(y_val)
            changed = True
        except ValueError:
            pass
        if changed:
            self.schedule_live_preview(delay_ms=100)

    def _on_text_mode_changed(self):
        self._update_text_mode_controls()
        self.schedule_live_preview(delay_ms=60)

    def _update_text_mode_controls(self):
        mode = self.text_match_mode.get()
        if mode == "nth":
            self.text_count_label.config(text="Vị trí thứ N:")
            self.text_count_spin.config(state="normal")
        elif mode == "custom":
            self.text_count_label.config(text="Số lượng:")
            self.text_count_spin.config(state="normal")
        else:
            self.text_count_label.config(text="Số lượng:")
            self.text_count_spin.config(state="disabled")

    def schedule_live_preview(self, delay_ms=120):
        if self._preview_after_id is not None:
            try:
                self.root.after_cancel(self._preview_after_id)
            except Exception:
                pass
        self._preview_after_id = self.root.after(delay_ms, self._run_scheduled_preview)

    def _run_scheduled_preview(self):
        self._preview_after_id = None
        self.redraw_overlays()

    # ------------------------------------------------------------------
    # Logging & Status
    # ------------------------------------------------------------------
    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        if hasattr(self, "log_text"):
            self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
            self.log_text.see(tk.END)
        self.status_msg_var.set(message)
        self.root.update_idletasks()

    def _update_status_bar(self):
        cfg_txt = f"Config: {self.config_name}" if self.config_name else "Chưa lưu config"
        self.status_config_var.set(cfg_txt)
        zoom_pct = int(round(self.zoom_factor * 100))
        page_txt = f"{self.current_page_num + 1}/{self.total_pages}" if self.total_pages else "0/0"
        self.status_view_var.set(f"Zoom: {zoom_pct}% | Trang: {page_txt}")
        self.zoom_label.config(text=f"{zoom_pct}%")

    def _update_context_hint(self):
        if self.use_text_anchor.get():
            self.hint_label.config(
                text="Tab Chữ: Xanh lá = vị trí đóng dấu • Cam = vị trí bỏ qua • Click ĐÚP vào chỗ muốn đóng để tự tính Lệch X/Y • Kéo chuột để giới hạn vùng (tùy chọn)"
            )
        else:
            self.hint_label.config(
                text="Tab Ảnh: Kéo chuột trái để KHOANH VÙNG nhận diện (đỏ) • Click ĐÚP để chọn TÂM con dấu (xanh dương) • Ctrl + Cuộn chuột để Zoom"
            )

    def on_tab_changed(self, _event=None):
        tab_id = self.notebook.index("current")
        if tab_id == 0:
            self.use_text_anchor.set(False)
            self._update_context_hint()
            self.redraw_overlays()
            self.log("Chuyển sang chế độ Hình Ảnh")
        elif tab_id == 1:
            self.use_text_anchor.set(True)
            self._update_context_hint()
            self.redraw_overlays()
            self.log("Chuyển sang chế độ Văn Bản")

    # ------------------------------------------------------------------
    # File Selection
    # ------------------------------------------------------------------
    def select_folder(self):
        path = filedialog.askdirectory(parent=self.root)
        if path:
            self.folder_path.set(path)

    def select_pdf_sample(self):
        path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")], parent=self.root)
        if path:
            self.pdf_sample_path.set(path)
            self.load_pdf_preview(path)

    def select_stamp_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")], parent=self.root)
        if path:
            self.stamp_image_path.set(path)
            self.redraw_overlays()

    # ------------------------------------------------------------------
    # PDF Rendering, Zoom & Coordinate Helpers
    # ------------------------------------------------------------------
    def load_pdf_preview(self, path, target_page=0):
        try:
            if self.current_pdf_doc and not self.current_pdf_doc.is_closed:
                self.current_pdf_doc.close()

            self.current_pdf_doc = fitz.open(path)
            self.total_pages = len(self.current_pdf_doc)
            self._page_2x_cache.clear()
            self.active_text_match_global_idx = None

            page_to_show = max(0, min(int(target_page), max(0, self.total_pages - 1)))
            self.show_page(page_to_show)
            self.log(f"Đã tải PDF: {os.path.basename(path)} ({self.total_pages} trang)")
        except Exception as e:
            self.log(f"Lỗi tải PDF: {e}")

    def _get_page_2x_pil(self, page_num):
        if page_num in self._page_2x_cache:
            return self._page_2x_cache[page_num]
        page = self.current_pdf_doc[page_num]
        pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0))
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        self._page_2x_cache[page_num] = img
        return img

    def show_page(self, page_num):
        if self.current_pdf_doc is None:
            return
        try:
            if self.current_pdf_doc.is_closed:
                return
        except Exception:
            return

        if not (0 <= page_num < self.total_pages):
            return

        self.current_page_num = page_num
        self.current_page = self.current_pdf_doc[page_num]

        # Render trực tiếp theo zoom_factor (base = 2.0 giống hệ quy chiếu cũ)
        render_scale = 2.0 * self.zoom_factor
        pix = self.current_page.get_pixmap(matrix=fitz.Matrix(render_scale, render_scale))
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        self.display_width, self.display_height = img.size
        self.display_image = ImageTk.PhotoImage(img)

        orig_2x = self._get_page_2x_pil(page_num)
        self.display_scale_x = orig_2x.width / max(1, self.display_width)
        self.display_scale_y = orig_2x.height / max(1, self.display_height)

        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0, 0, self.display_width, self.display_height))
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.display_image, tags=("pdf_bg",))
        self.canvas.img = self.display_image
        self.page_label.config(text=f"Trang {page_num + 1}/{self.total_pages}")

        # Nếu mở config cũ chỉ có stamp_bbox (pixel) mà chưa có stamp_bbox_pdf → quy đổi 1 lần
        if self.stamp_bbox and not self.stamp_bbox_pdf:
            self._migrate_legacy_bbox_to_pdf()

        self._update_position_labels()
        self._update_status_bar()
        self.redraw_overlays()

    def _migrate_legacy_bbox_to_pdf(self):
        if not self.current_page or not self.stamp_bbox:
            return
        orig_2x = self._get_page_2x_pil(self.current_page_num)
        legacy_disp = orig_2x.copy()
        legacy_disp.thumbnail((1200, 1600))
        sx = self.current_page.rect.width / max(1, legacy_disp.width)
        sy = self.current_page.rect.height / max(1, legacy_disp.height)
        self.stamp_bbox_pdf = [
            round(self.stamp_bbox[0] * sx, 2),
            round(self.stamp_bbox[1] * sy, 2),
            round(self.stamp_bbox[2] * sx, 2),
            round(self.stamp_bbox[3] * sy, 2),
        ]

    def set_zoom(self, new_zoom):
        new_zoom = max(0.35, min(3.0, round(float(new_zoom), 2)))
        if abs(new_zoom - self.zoom_factor) < 1e-3:
            return
        self.zoom_factor = new_zoom
        if self.current_pdf_doc and not self.current_pdf_doc.is_closed:
            self.show_page(self.current_page_num)
        else:
            self._update_status_bar()

    def adjust_zoom(self, delta):
        self.set_zoom(self.zoom_factor + delta)

    def fit_zoom_to_width(self):
        if not self.current_page:
            return
        canvas_w = max(200, self.canvas.winfo_width() - 24)
        base_2x_w = self.current_page.rect.width * 2.0
        if base_2x_w > 0:
            self.set_zoom(canvas_w / base_2x_w)

    def pdf_to_canvas(self, x_pdf, y_pdf):
        if not self.current_page:
            return x_pdf, y_pdf
        sx = self.display_width / max(1e-6, self.current_page.rect.width)
        sy = self.display_height / max(1e-6, self.current_page.rect.height)
        return x_pdf * sx, y_pdf * sy

    def canvas_to_pdf(self, x_cv, y_cv):
        if not self.current_page:
            return x_cv, y_cv
        sx = self.current_page.rect.width / max(1, self.display_width)
        sy = self.current_page.rect.height / max(1, self.display_height)
        return x_cv * sx, y_cv * sy

    def first_page(self): self.show_page(0)
    def prev_page(self): self.show_page(self.current_page_num - 1)
    def next_page(self): self.show_page(self.current_page_num + 1)
    def last_page(self): self.show_page(self.total_pages - 1)

    # ------------------------------------------------------------------
    # Live Overlays & Match Summary Treeview
    # ------------------------------------------------------------------
    def _get_stamp_pil(self):
        path = self.stamp_image_path.get().strip()
        if not path or not os.path.exists(path):
            return None
        if self._stamp_pil_cache is not None and self._stamp_pil_cache_path == path:
            return self._stamp_pil_cache
        try:
            img = Image.open(path).convert("RGBA")
            self._stamp_pil_cache = img
            self._stamp_pil_cache_path = path
            return img
        except Exception:
            return None

    def _draw_stamp_preview_at_pdf(self, cx_pdf, cy_pdf):
        stamp_pil = self._get_stamp_pil()
        if not stamp_pil or not self.current_page:
            return

        scale = max(1.0, float(self.scale_percent.get())) / 100.0
        new_w_pdf = max(1, int(stamp_pil.width * scale))
        new_h_pdf = max(1, int(stamp_pil.height * scale))

        x0_cv, y0_cv = self.pdf_to_canvas(cx_pdf - new_w_pdf / 2.0, cy_pdf - new_h_pdf / 2.0)
        x1_cv, y1_cv = self.pdf_to_canvas(cx_pdf + new_w_pdf / 2.0, cy_pdf + new_h_pdf / 2.0)
        disp_w = max(4, int(round(x1_cv - x0_cv)))
        disp_h = max(4, int(round(y1_cv - y0_cv)))

        try:
            preview_img = stamp_pil.resize((disp_w, disp_h), Image.Resampling.LANCZOS)
            # Làm mờ nhẹ 72% để vẫn nhìn thấy chữ bảng bên dưới
            alpha = preview_img.getchannel("A")
            alpha = alpha.point(lambda p: int(p * 0.72))
            preview_img.putalpha(alpha)
            tk_img = ImageTk.PhotoImage(preview_img)
            self._overlay_photos.append(tk_img)
            self.canvas.create_image(
                (x0_cv + x1_cv) / 2.0,
                (y0_cv + y1_cv) / 2.0,
                image=tk_img,
                anchor=tk.CENTER,
                tags=("overlay",),
            )
        except Exception:
            pass

        self.canvas.create_rectangle(
            x0_cv, y0_cv, x1_cv, y1_cv,
            outline="#2563eb", dash=(5, 3), width=2, tags=("overlay",)
        )
        cx_cv, cy_cv = self.pdf_to_canvas(cx_pdf, cy_pdf)
        self.canvas.create_oval(
            cx_cv - 3, cy_cv - 3, cx_cv + 3, cy_cv + 3,
            fill="#2563eb", outline="#ffffff", width=1, tags=("overlay",)
        )

    def _draw_badge(self, x_cv, y_cv, text, bg_color):
        tid = self.canvas.create_text(
            x_cv + 4, max(10, y_cv - 9),
            text=text, fill="#ffffff", font=("Segoe UI", 8, "bold"),
            anchor=tk.W, tags=("overlay",)
        )
        tb = self.canvas.bbox(tid)
        if tb:
            pad_x, pad_y = 4, 1
            bg_id = self.canvas.create_rectangle(
                tb[0] - pad_x, tb[1] - pad_y, tb[2] + pad_x, tb[3] + pad_y,
                fill=bg_color, outline=bg_color, tags=("overlay",)
            )
            self.canvas.tag_lower(bg_id, tid)

    def _update_match_tree(self, all_matches, selected_matches):
        if not hasattr(self, "match_tree"):
            return
        for item in self.match_tree.get_children():
            self.match_tree.delete(item)

        if not self.current_pdf_doc or self.current_pdf_doc.is_closed:
            self.match_summary_label.config(text="Kết quả tìm thấy: Chưa mở file PDF", foreground="#64748b")
            return

        anchor = self.anchor_text.get().strip()
        if not anchor:
            self.match_summary_label.config(text="Kết quả tìm thấy: Hãy nhập 'Chữ cần tìm'", foreground="#64748b")
            return

        if not all_matches:
            self.match_summary_label.config(
                text=f"Không tìm thấy '{anchor}' với bộ lọc hiện tại!",
                foreground="#dc2626"
            )
            return

        self.match_summary_label.config(
            text=f"Tìm thấy {len(all_matches)} vị trí • Chọn đóng {len(selected_matches)} vị trí",
            foreground="#059669" if selected_matches else "#d97706"
        )

        for m in all_matches:
            r = m["rect"]
            ctx = m["line_text"] or m["cell_text"] or m["matched_text"]
            if len(ctx) > 48:
                ctx = ctx[:45] + "..."
            status_txt = "Đóng dấu" if m["selected"] else "Bỏ qua"
            tag = "selected_match" if m["selected"] else "skipped_match"
            self.match_tree.insert(
                "", tk.END,
                iid=str(m["global_index"]),
                values=(
                    f"#{m['global_index']}",
                    f"{m['page_num'] + 1}",
                    f"{r.x0:.0f}, {r.y0:.0f}",
                    ctx,
                    status_txt,
                ),
                tags=(tag,)
            )

    def on_match_tree_select(self, _event=None):
        sel = self.match_tree.selection()
        if not sel:
            return
        try:
            gidx = int(sel[0])
        except ValueError:
            return

        target = next((m for m in self._last_all_matches if m["global_index"] == gidx), None)
        if not target:
            return

        self.active_text_match_global_idx = gidx
        if target["page_num"] != self.current_page_num:
            self.show_page(target["page_num"])
        else:
            self.redraw_overlays()

        # Cuộn canvas tới vị trí chữ vừa chọn
        if self.display_width > 0 and self.display_height > 0:
            x_cv, y_cv = self.pdf_to_canvas(target["rect"].x0, target["rect"].y0)
            cw = max(1, self.canvas.winfo_width())
            ch = max(1, self.canvas.winfo_height())
            fx = max(0.0, min(1.0, (x_cv - cw * 0.35) / self.display_width))
            fy = max(0.0, min(1.0, (y_cv - ch * 0.35) / self.display_height))
            self.canvas.xview_moveto(fx)
            self.canvas.yview_moveto(fy)

    def redraw_overlays(self):
        if not hasattr(self, "canvas"):
            return
        self.canvas.delete("overlay")
        self._overlay_photos.clear()

        if not self.current_pdf_doc or self.current_pdf_doc.is_closed or not self.current_page:
            self._update_match_tree([], [])
            return

        if self.use_text_anchor.get():
            # Vẽ vùng giới hạn tìm kiếm (nếu user có khoanh vùng)
            if self.stamp_bbox_pdf and len(self.stamp_bbox_pdf) == 4:
                x0, y0 = self.pdf_to_canvas(self.stamp_bbox_pdf[0], self.stamp_bbox_pdf[1])
                x1, y1 = self.pdf_to_canvas(self.stamp_bbox_pdf[2], self.stamp_bbox_pdf[3])
                self.canvas.create_rectangle(
                    x0, y0, x1, y1,
                    outline="#7c3aed", dash=(6, 4), width=2, tags=("overlay",)
                )
                self._draw_badge(x0, y0, "Vùng giới hạn", "#7c3aed")

            cfg = self.get_current_ui_config()
            all_matches, selected_matches = StampByAntigravity.select_document_text_matches(
                self.current_pdf_doc, list(range(self.total_pages)), cfg
            )
            self._last_all_matches = all_matches
            self._last_selected_matches = selected_matches
            self._update_match_tree(all_matches, selected_matches)

            dx = float(cfg.get("text_offset_x", 0.0))
            dy = float(cfg.get("text_offset_y", 0.0))

            for m in all_matches:
                if m["page_num"] != self.current_page_num:
                    continue
                r = m["rect"]
                x0, y0 = self.pdf_to_canvas(r.x0, r.y0)
                x1, y1 = self.pdf_to_canvas(r.x1, r.y1)

                if m["selected"]:
                    self.canvas.create_rectangle(
                        x0 - 2, y0 - 2, x1 + 2, y1 + 2,
                        outline="#16a34a", width=2, tags=("overlay",)
                    )
                    self._draw_badge(x0 - 2, y0 - 2, f"#{m['global_index']} Đóng", "#16a34a")
                    self._draw_stamp_preview_at_pdf(r.x1 + dx, r.y1 + dy)
                else:
                    self.canvas.create_rectangle(
                        x0 - 2, y0 - 2, x1 + 2, y1 + 2,
                        outline="#d97706", dash=(4, 3), width=2, tags=("overlay",)
                    )
                    self._draw_badge(x0 - 2, y0 - 2, f"#{m['global_index']}", "#d97706")

                if self.active_text_match_global_idx == m["global_index"]:
                    self.canvas.create_rectangle(
                        x0 - 5, y0 - 5, x1 + 5, y1 + 5,
                        outline="#0284c7", width=2, tags=("overlay",)
                    )
        else:
            # Tab Hình Ảnh
            if self.stamp_bbox_pdf and len(self.stamp_bbox_pdf) == 4:
                x0, y0 = self.pdf_to_canvas(self.stamp_bbox_pdf[0], self.stamp_bbox_pdf[1])
                x1, y1 = self.pdf_to_canvas(self.stamp_bbox_pdf[2], self.stamp_bbox_pdf[3])
                self.canvas.create_rectangle(
                    x0, y0, x1, y1,
                    outline="#ef4444", width=2, tags=("overlay",)
                )
                self._draw_badge(x0, y0, "Vùng mẫu", "#ef4444")

            if self.exact_center:
                cx_pdf, cy_pdf = self.exact_center
                cx_cv, cy_cv = self.pdf_to_canvas(cx_pdf, cy_pdf)
                size = 14
                self.canvas.create_line(cx_cv - size, cy_cv, cx_cv + size, cy_cv, fill="#2563eb", width=2, tags=("overlay",))
                self.canvas.create_line(cx_cv, cy_cv - size, cx_cv, cy_cv + size, fill="#2563eb", width=2, tags=("overlay",))
                self._draw_stamp_preview_at_pdf(cx_pdf, cy_pdf)

    # ------------------------------------------------------------------
    # Canvas Mouse Interactions
    # ------------------------------------------------------------------
    def on_mouse_down(self, event):
        if not self.current_page:
            return
        self.start_x = self.canvas.canvasx(event.x)
        self.start_y = self.canvas.canvasy(event.y)
        if self.drag_rect_id:
            self.canvas.delete(self.drag_rect_id)
            self.drag_rect_id = None

    def on_mouse_move(self, event):
        if self.start_x is None or self.start_y is None:
            return
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        if self.drag_rect_id:
            self.canvas.delete(self.drag_rect_id)
        color = "#7c3aed" if self.use_text_anchor.get() else "#ef4444"
        self.drag_rect_id = self.canvas.create_rectangle(
            self.start_x, self.start_y, x, y,
            outline=color, width=2, dash=(4, 4), tags=("drag_preview",)
        )

    def on_mouse_up(self, event):
        if self.start_x is None or self.start_y is None:
            return
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        if self.drag_rect_id:
            self.canvas.delete(self.drag_rect_id)
            self.drag_rect_id = None

        x1, x2 = sorted((self.start_x, x))
        y1, y2 = sorted((self.start_y, y))
        self.start_x = None
        self.start_y = None

        if (x2 - x1) <= 10 or (y2 - y1) <= 10:
            return

        p1 = self.canvas_to_pdf(x1, y1)
        p2 = self.canvas_to_pdf(x2, y2)
        self.stamp_bbox_pdf = [
            round(min(p1[0], p2[0]), 2),
            round(min(p1[1], p2[1]), 2),
            round(max(p1[0], p2[0]), 2),
            round(max(p1[1], p2[1]), 2),
        ]
        self.stamp_bbox = (x1, y1, x2, y2)

        if not self.use_text_anchor.get():
            self.create_template_from_bbox()

        self._update_position_labels()
        self.redraw_overlays()
        self.log(f"Đã khoanh vùng trang {self.current_page_num + 1}: PDF {self.stamp_bbox_pdf}")

    def on_double_click_center(self, event):
        if not self.current_page:
            return
        x_cv = self.canvas.canvasx(event.x)
        y_cv = self.canvas.canvasy(event.y)
        x_pdf, y_pdf = self.canvas_to_pdf(x_cv, y_cv)

        if self.use_text_anchor.get():
            page_matches = [m for m in self._last_all_matches if m["page_num"] == self.current_page_num]
            if not page_matches:
                self.log("⚠ Chưa có từ khóa khớp trên trang này để tính Lệch X/Y.")
                return
            target = None
            if self.active_text_match_global_idx is not None:
                target = next((m for m in page_matches if m["global_index"] == self.active_text_match_global_idx), None)
            if target is None:
                target = next((m for m in page_matches if m["selected"]), page_matches[0])

            dx = round(x_pdf - target["rect"].x1, 1)
            dy = round(y_pdf - target["rect"].y1, 1)
            self._syncing_vars = True
            try:
                self.text_offset_x.set(dx)
                self.text_offset_y.set(dy)
                self.text_offset_x_str.set(f"{dx:.1f}")
                self.text_offset_y_str.set(f"{dy:.1f}")
            finally:
                self._syncing_vars = False
            self.redraw_overlays()
            self.log(f"Đã căn Lệch theo click đúp (so với #{target['global_index']}): X={dx:.1f} pt, Y={dy:.1f} pt")
        else:
            self.stamp_center = (x_cv, y_cv)
            self.exact_center = (round(x_pdf, 2), round(y_pdf, 2))
            self._update_position_labels()
            self.redraw_overlays()
            self.log(f"Đã chọn TÂM con dấu tại PDF ({x_pdf:.2f}, {y_pdf:.2f})")

    def clear_clip_bbox(self):
        self.stamp_bbox = None
        self.stamp_bbox_pdf = None
        self.template_image_original = None
        self._update_position_labels()
        self.redraw_overlays()
        self.log("Đã xóa vùng khoanh / vùng giới hạn tìm kiếm.")

    def clear_stamp_center(self):
        self.stamp_center = None
        self.exact_center = None
        self._update_position_labels()
        self.redraw_overlays()
        self.log("Đã xóa tâm con dấu.")

    def _update_position_labels(self):
        if self.stamp_bbox_pdf:
            b = self.stamp_bbox_pdf
            txt = f"({b[0]:.0f}, {b[1]:.0f}) → ({b[2]:.0f}, {b[3]:.0f}) pt"
            self.bbox_label.config(text=txt, foreground="#059669")
            self.text_clip_label.config(text=txt, foreground="#7c3aed")
            self.btn_clear_text_clip.config(state="normal")
        else:
            self.bbox_label.config(text="Chưa chọn vùng", foreground="#dc2626")
            self.text_clip_label.config(text="Toàn trang", foreground="#059669")
            self.btn_clear_text_clip.config(state="disabled")

        if self.exact_center:
            self.center_label.config(
                text=f"({self.exact_center[0]:.1f}, {self.exact_center[1]:.1f}) pt",
                foreground="#059669",
            )
        else:
            self.center_label.config(text="Chưa xác định", foreground="#2563eb")

    def calculate_exact_position(self):
        if not self.current_page:
            return False
        if self.stamp_center:
            cx_pdf, cy_pdf = self.canvas_to_pdf(self.stamp_center[0], self.stamp_center[1])
            self.exact_center = (cx_pdf, cy_pdf)
            self.log(f"Tọa độ thực tế PDF: ({cx_pdf:.2f}, {cy_pdf:.2f})")
        return True

    def create_template_from_bbox(self):
        if not self.stamp_bbox_pdf or not self.current_page:
            return False
        try:
            orig_2x = self._get_page_2x_pil(self.current_page_num)
            sx = orig_2x.width / max(1e-6, self.current_page.rect.width)
            sy = orig_2x.height / max(1e-6, self.current_page.rect.height)
            x1 = max(0, min(int(round(self.stamp_bbox_pdf[0] * sx)), orig_2x.width))
            y1 = max(0, min(int(round(self.stamp_bbox_pdf[1] * sy)), orig_2x.height))
            x2 = max(0, min(int(round(self.stamp_bbox_pdf[2] * sx)), orig_2x.width))
            y2 = max(0, min(int(round(self.stamp_bbox_pdf[3] * sy)), orig_2x.height))

            if x1 >= x2 or y1 >= y2:
                return False
            self.template_image_original = orig_2x.crop((x1, y1, x2, y2))
            return True
        except Exception as e:
            self.log(f"Lỗi tạo ảnh mẫu: {e}")
            return False

    # ------------------------------------------------------------------
    # Config Management
    # ------------------------------------------------------------------
    def _sync_numeric_entries_before_save(self):
        self._apply_scale_text()
        self._apply_threshold_text()
        self._apply_count_text()
        self._apply_offset_text()

    def save_config(self):
        self._sync_numeric_entries_before_save()

        if self.use_text_anchor.get():
            if not self.anchor_text.get().strip():
                messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập 'Chữ cần tìm'!", parent=self.root)
                return
        else:
            if not self.stamp_bbox_pdf and self.use_template_matching.get():
                messagebox.showwarning("Thiếu dữ liệu", "Vui lòng khoanh vùng hình ảnh làm mẫu nhận diện!", parent=self.root)
                return

        initial_name = self.config_name if self.config_name else ""
        name = simpledialog.askstring(
            "Lưu Cấu Hình",
            "Nhập tên cấu hình (giữ nguyên tên cũ nếu đang dùng trong Access):",
            initialvalue=initial_name,
            parent=self.root,
        )
        if not name:
            return
        name = name.strip()
        if not name:
            return
        self.config_name = name

        use_text = self.use_text_anchor.get()
        sub_dir = "Text" if use_text else "Image"
        config_dir = os.path.join(self.script_dir, "stamp_configs", sub_dir)
        os.makedirs(config_dir, exist_ok=True)
        config_path = os.path.join(config_dir, f"{name}.json")

        template_image_path = ""
        if not use_text and self.use_template_matching.get() and self.template_image_original:
            template_path = os.path.join(config_dir, f"{name}_template.png")
            try:
                self.template_image_original.save(template_path, "PNG")
                template_image_path = template_path
                self.log(f"Đã lưu ảnh khoanh vùng mẫu: {template_path}")
            except Exception as e:
                self.log(f"Lỗi khi lưu ảnh khoanh vùng mẫu: {e}")

        config = self.get_current_ui_config(for_save=True, template_image_path=template_image_path)
        config.pop("apply_to_all_pages", None)  # giữ schema JSON quen thuộc (engine mặc định True)

        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4, ensure_ascii=False)

        try:
            py_path = config_generator.generate_py_config(name, config_path)
            self.log(f"Đã xuất cấu hình ra file Python: {py_path}")
            messagebox.showinfo(
                "Lưu thành công",
                f"Cấu hình '{name}.py' đã sẵn sàng cho Access VBA!",
                parent=self.root,
            )
        except Exception as e:
            self.log(f"Lỗi khi sinh file .py: {e}")

        self.refresh_category_list()
        prefix = "[Chữ] " if use_text else "[Ảnh] "
        combo = self.combo_text if use_text else self.combo_image
        combo.set(f"{prefix}{name}")
        self._update_status_bar()

    def load_config(self, name=None, full_path=None):
        if not full_path and name:
            for sub in ["Text", "Image"]:
                p = os.path.join(self.script_dir, "stamp_configs", sub, f"{name}.json")
                if os.path.exists(p):
                    full_path = p
                    break

        if full_path and full_path.endswith(".py"):
            json_name = os.path.splitext(os.path.basename(full_path))[0]
            p_img = os.path.join(self.script_dir, "stamp_configs", "Image", f"{json_name}.json")
            p_txt = os.path.join(self.script_dir, "stamp_configs", "Text", f"{json_name}.json")
            if os.path.exists(p_img):
                full_path = p_img
            elif os.path.exists(p_txt):
                full_path = p_txt
            else:
                self.log(f"Lỗi: GUI chỉ có thể hiển thị file .json. Không tìm thấy {json_name}.json")
                return

        if not full_path or not os.path.exists(full_path):
            return

        self.config_name = os.path.splitext(os.path.basename(full_path))[0]
        with open(full_path, "r", encoding="utf-8") as f:
            c = json.load(f)

        self._syncing_vars = True
        try:
            self.folder_path.set(c.get("folder_path", ""))
            self.pdf_sample_path.set(c.get("pdf_sample_path", ""))
            self.stamp_image_path.set(c.get("stamp_image_path", ""))

            scale_val = float(c.get("scale_percent", 100.0))
            self.scale_percent.set(scale_val)
            self.scale_text_var.set(f"{scale_val:.1f}")

            thresh_val = float(c.get("match_threshold", 80.0))
            self.match_threshold.set(thresh_val)
            self.match_threshold_str.set(f"{thresh_val:.1f}")

            self.use_template_matching.set(bool(c.get("use_template_matching", True)))
            self.stamp_bbox = tuple(c["stamp_bbox"]) if c.get("stamp_bbox") else None
            self.stamp_bbox_pdf = list(c["stamp_bbox_pdf"]) if c.get("stamp_bbox_pdf") else None
            self.stamp_center = tuple(c["stamp_center"]) if c.get("stamp_center") else None
            self.exact_center = tuple(c["exact_center"]) if c.get("exact_center") else None

            self.use_text_anchor.set(bool(c.get("use_text_anchor", False)))
            self.anchor_text.set(c.get("anchor_text", ""))
            self.text_match_mode.set(c.get("text_match_mode", "first"))

            cnt_val = int(c.get("text_match_count", 1))
            self.text_match_count.set(cnt_val)
            self.text_match_count_str.set(str(cnt_val))

            dx_val = float(c.get("text_offset_x", 0.0))
            dy_val = float(c.get("text_offset_y", 0.0))
            self.text_offset_x.set(dx_val)
            self.text_offset_y.set(dy_val)
            self.text_offset_x_str.set(f"{dx_val:.1f}")
            self.text_offset_y_str.set(f"{dy_val:.1f}")

            self.text_sort_reading_order.set(bool(c.get("text_sort_reading_order", True)))
            self.text_case_sensitive.set(bool(c.get("text_case_sensitive", False)))
            self.text_exact_match.set(bool(c.get("text_exact_match", False)))
            self.use_annotation.set(bool(c.get("use_annotation", False)))
        finally:
            self._syncing_vars = False

        template_img_path = c.get("template_image_path", "")
        if template_img_path and os.path.exists(template_img_path):
            try:
                self.template_image_original = Image.open(template_img_path)
            except Exception as e:
                self.log(f"Lỗi tải ảnh mẫu (template): {e}")
                self.template_image_original = None
        else:
            self.template_image_original = None

        self._update_text_mode_controls()
        self._update_position_labels()

        # Đồng bộ combobox và chuyển tab đúng loại
        prefix = "[Chữ] " if self.use_text_anchor.get() else "[Ảnh] "
        key_str = f"{prefix}{self.config_name}"
        if self.use_text_anchor.get():
            if hasattr(self, "combo_text") and key_str in self.all_configs:
                self.combo_text.set(key_str)
            self.notebook.select(1)
        else:
            if hasattr(self, "combo_image") and key_str in self.all_configs:
                self.combo_image.set(key_str)
            self.notebook.select(0)

        self._update_context_hint()
        self._update_status_bar()
        self.log(f"Đã tải cấu hình: {os.path.basename(full_path)}")

        pdf_path = self.pdf_sample_path.get()
        if pdf_path:
            if os.path.exists(pdf_path):
                self.load_pdf_preview(pdf_path, target_page=c.get("page_number", 0))
            else:
                self.log(f"⚠ PDF mẫu trong config không tồn tại: {pdf_path}")
                self.log("➡ Hãy chọn lại file PDF bằng nút 'Chọn'.")

    def refresh_category_list(self):
        base_dir = os.path.join(self.script_dir, "stamp_configs")
        files = {}
        for sub in ["Text", "Image", ""]:
            d = os.path.join(base_dir, sub) if sub else base_dir
            if os.path.exists(d):
                for f in os.listdir(d):
                    if f.startswith("_") or not f.endswith(".json"):
                        continue
                    name = os.path.splitext(f)[0]
                    if not sub:
                        if os.path.exists(os.path.join(base_dir, "Text", f)) or os.path.exists(os.path.join(base_dir, "Image", f)):
                            continue
                        prefix = "[Ảnh] "
                    else:
                        prefix = "[Chữ] " if sub == "Text" else "[Ảnh] "
                    files[f"{prefix}{name}"] = os.path.join(d, f)

        self.all_configs = files
        sorted_keys = sorted(list(files.keys()))
        if hasattr(self, "combo_image"):
            self.combo_image["values"] = sorted_keys
        if hasattr(self, "combo_text"):
            self.combo_text["values"] = sorted_keys

    def load_selected_config(self, tab_type=None):
        combo = self.combo_image if tab_type == "image" else self.combo_text
        val = combo.get()
        if val in self.all_configs:
            self.load_config(full_path=self.all_configs[val])

    def delete_config(self, tab_type=None):
        combo = self.combo_image if tab_type == "image" else self.combo_text
        val = combo.get()
        if not val or val not in self.all_configs:
            return

        clean_name = val.split("] ", 1)[1]
        if messagebox.askyesno("Xác nhận", f"Xóa cấu hình '{val}'?", parent=self.root):
            p1 = self.all_configs[val]
            if os.path.exists(p1):
                os.remove(p1)
            p_py = os.path.join(self.script_dir, "stamp_configs", f"{clean_name}.py")
            if os.path.exists(p_py):
                os.remove(p_py)
            p_img = p1.replace(".json", "_template.png")
            if os.path.exists(p_img):
                os.remove(p_img)

            if self.config_name == clean_name:
                self.config_name = None

            self.refresh_category_list()
            self.combo_image.set("")
            self.combo_text.set("")
            self._update_status_bar()
            self.log(f"Đã xóa cấu hình: {val} và file .py đi kèm")

    # ------------------------------------------------------------------
    # Engine Actions
    # ------------------------------------------------------------------
    def validate_inputs(self):
        pdf_path = self.pdf_sample_path.get().strip()
        if not pdf_path:
            self.log("Lỗi: Cần chọn PDF mẫu!")
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng chọn file PDF mẫu!", parent=self.root)
            return False
        if not os.path.exists(pdf_path):
            self.log(f"Lỗi: File PDF mẫu không tồn tại: {pdf_path}")
            messagebox.showwarning("Thiếu dữ liệu", f"File PDF mẫu không tồn tại:\n{pdf_path}", parent=self.root)
            return False

        stamp_path = self.stamp_image_path.get().strip()
        if not stamp_path:
            self.log("Lỗi: Cần chọn Ảnh đóng dấu!")
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng chọn Ảnh con dấu!", parent=self.root)
            return False
        if not os.path.exists(stamp_path):
            self.log(f"Lỗi: File ảnh dấu không tồn tại: {stamp_path}")
            messagebox.showwarning("Thiếu dữ liệu", f"File ảnh dấu không tồn tại:\n{stamp_path}", parent=self.root)
            return False

        if self.use_text_anchor.get() and not self.anchor_text.get().strip():
            self.log("Lỗi: Cần nhập 'Chữ cần tìm'!")
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập 'Chữ cần tìm'!", parent=self.root)
            return False
        return True

    def get_current_ui_config(self, for_save=False, template_image_path=None):
        exact_center_tuple = [self.exact_center[0], self.exact_center[1]] if self.exact_center else None

        if template_image_path is None:
            template_image_path = ""
            if not for_save and not self.use_text_anchor.get() and self.template_image_original:
                try:
                    temp_dir = os.path.join(self.script_dir, "temp")
                    os.makedirs(temp_dir, exist_ok=True)
                    temp_path = os.path.join(temp_dir, "temp_gui_template.png")
                    self.template_image_original.save(temp_path, "PNG")
                    template_image_path = temp_path
                except Exception:
                    pass

        cfg = {
            "folder_path":             self.folder_path.get(),
            "pdf_sample_path":         self.pdf_sample_path.get(),
            "stamp_image_path":        self.stamp_image_path.get(),
            "template_image_path":     template_image_path,
            "scale_percent":           float(self.scale_percent.get()),

            "use_template_matching":   bool(self.use_template_matching.get()),
            "match_threshold":         float(self.match_threshold.get()),
            "page_number":             int(self.current_page_num),
            "apply_to_all_pages":      True,
            "stamp_bbox":              list(self.stamp_bbox) if self.stamp_bbox else None,
            "stamp_bbox_pdf":          list(self.stamp_bbox_pdf) if self.stamp_bbox_pdf else None,
            "stamp_center":            list(self.stamp_center) if self.stamp_center else None,
            "exact_center":            exact_center_tuple,

            "use_text_anchor":         bool(self.use_text_anchor.get()),
            "anchor_text":             self.anchor_text.get(),
            "text_match_mode":         self.text_match_mode.get(),
            "text_match_count":        int(self.text_match_count.get()),
            "text_offset_x":           float(self.text_offset_x.get()),
            "text_offset_y":           float(self.text_offset_y.get()),
            "text_sort_reading_order": bool(self.text_sort_reading_order.get()),
            "text_case_sensitive":     bool(self.text_case_sensitive.get()),
            "text_exact_match":        bool(self.text_exact_match.get()),

            "use_annotation":          bool(self.use_annotation.get()),
            "file_format":             self.file_format.get(),
        }
        return cfg

    def test_stamp(self):
        self._sync_numeric_entries_before_save()
        if not self.validate_inputs():
            return
        output_path = filedialog.asksaveasfilename(
            defaultextension=".pdf", initialfile="TEST_STAMP.pdf", parent=self.root
        )
        if not output_path:
            return

        try:
            cfg = self.get_current_ui_config()
            self.log("Đang Test bằng thiết lập hiện tại trên màn hình...")

            if self.remove_mode.get():
                success = StampByAntigravity.remove_stamp_pdf(
                    self.pdf_sample_path.get(), cfg, custom_output=output_path
                )
            else:
                success = StampByAntigravity.stamp_pdf(
                    self.pdf_sample_path.get(), cfg, custom_output=output_path
                )

            if success:
                action_name = "Gỡ dấu" if self.remove_mode.get() else "Đóng dấu"
                self.log(f"Test {action_name.lower()} thành công! File: {output_path}")
                if sys.platform == "win32":
                    os.startfile(output_path)
            else:
                self.log("Test không thành công (không tìm thấy vị trí / đối tượng).")
                messagebox.showwarning("Kết quả Test", "Không tìm thấy vị trí hoặc đối tượng phù hợp trên PDF mẫu.", parent=self.root)
        except Exception as e:
            self.log(f"LỖI Test: {e}")
            self.log(traceback.format_exc())

    def start_stamp_all(self):
        self._sync_numeric_entries_before_save()
        if not self.validate_inputs():
            return
        folder = self.folder_path.get().strip()
        if not os.path.isdir(folder):
            self.log("Lỗi: Chọn thư mục PDF hợp lệ để quét.")
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng chọn thư mục PDF hợp lệ!", parent=self.root)
            return

        try:
            cfg = self.get_current_ui_config()
            pdf_files = [f for f in os.listdir(folder) if f.lower().endswith(".pdf")]
            if not pdf_files:
                self.log("Không có file PDF nào trong thư mục!")
                messagebox.showinfo("Thông báo", "Không có file PDF nào trong thư mục đã chọn.", parent=self.root)
                return

            action_name = "GỠ DẤU khỏi" if self.remove_mode.get() else "ĐÓNG DẤU lên"
            if not messagebox.askyesno(
                "Xác nhận",
                f"Thực hiện {action_name} {len(pdf_files)} file PDF trong thư mục?\n{folder}",
                parent=self.root,
            ):
                return

            success_count = 0
            for fname in pdf_files:
                p = os.path.join(folder, fname)
                try:
                    if self.remove_mode.get():
                        ok = StampByAntigravity.remove_stamp_pdf(p, cfg)
                    else:
                        ok = StampByAntigravity.stamp_pdf(p, cfg)
                    if ok:
                        success_count += 1
                        self.log(f"✓ Hoàn tất: {fname}")
                    else:
                        self.log(f"✗ Bỏ qua (không tìm thấy vị trí): {fname}")
                except Exception as ex:
                    self.log(f"✗ Lỗi khi xử lý {fname}: {ex}")

            messagebox.showinfo(
                "Hoàn tất",
                f"Đã xử lý thành công {success_count}/{len(pdf_files)} file.",
                parent=self.root,
            )
        except Exception as e:
            self.log(f"LỖI trong Start: {e}")
            self.log(traceback.format_exc())


if __name__ == "__main__":
    root = tk.Tk()
    app = StampApp(root)
    root.mainloop()
