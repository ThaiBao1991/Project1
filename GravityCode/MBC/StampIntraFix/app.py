# -*- coding: utf-8 -*-
"""VDM eSign Form & PDF Standardizer — Desktop GUI (tkinter, Trend Micro safe, zero-overwrite)."""

from __future__ import annotations

import base64
import json
import os
import subprocess
import sys
import tempfile
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any

# Ensure local imports work regardless of current working directory
APP_ROOT = Path(__file__).resolve().parent
if str(APP_ROOT) not in sys.path:
    sys.path.insert(0, str(APP_ROOT))

from core import DEFAULT_E114_LABELS, DEFAULT_MARGINS, OUTPUT_DIR, TEMPLATES_DIR
from core.catalog import (
    add_or_update_item,
    delete_item,
    find_by_doc_code,
    get_template_path,
    guess_doc_code_from_filename,
    load_catalog,
    sync_from_sql,
)
from core.excel_fixer import fix_excel_and_export_pdf
from core.excel_inspector import (
    build_target_spec_from_ref_excel,
    diagnose_against_target,
    extract_box_slots_from_inspection,
    inspect_excel,
)
from core.pdf_engine import (
    export_office_to_pdf,
    render_pdf_preview_png,
    standardize_pdf_direct,
)
from core.stamp_realigner import (
    inspect_signed_pdf,
    realign_signed_pdf,
    render_realign_preview,
)

# Color palette (VDM Navy corporate style)
NAVY = "#1F4E79"
NAVY_DARK = "#163A5A"
BG = "#F4F6F9"
CARD_BG = "#FFFFFF"
PASS_FG = "#1B7F3A"
FAIL_FG = "#C62828"
WARN_FG = "#B45309"


def _orient_vn(o: str) -> str:
    return "Ngang" if (o or "").lower() == "landscape" else "Dọc"


def _open_path(path_str: str) -> None:
    if not path_str:
        return
    p = Path(path_str)
    if not p.exists():
        messagebox.showwarning("Không tìm thấy", f"Đường dẫn không tồn tại:\n{p}")
        return
    try:
        os.startfile(str(p))  # type: ignore[attr-defined]
    except Exception as exc:
        messagebox.showerror("Lỗi mở file", str(exc))


HELP_TEXTS: dict[str, tuple[str, str]] = {
    "overview": (
        "Hướng dẫn tổng quan — VDM eSign Standardizer v1.1",
        "CHỌN NHANH CÔNG CỤ ĐÚNG TÌNH HUỐNG:\n"
        "• Tab 1 — Phương pháp A: Chuẩn hóa file Excel gốc (bảng ≤ ~8 cột) → sửa font Normal=Calibri 11, "
        "khóa Zoom=80%, neo khung ký A1, Print_Area sạch và tự sửa lỗi US Letter→A4.\n"
        "• Tab 1 — Phương pháp B: Dùng cho bảng Excel rất rộng (VD: VDA6.3 11 cột) hoặc file Word/PDF chưa ký. "
        "Giữ nguyên bố cục gốc, TỰ ĐỘNG cắt/che khung ký cũ và vẽ ô ký vector mới khớp 100% tọa độ VDM.\n"
        "• Tab 2 — Batch: Chạy hàng loạt nhiều file/cả thư mục theo cấu hình đang chọn ở Tab 1.\n"
        "• Tab 3 — Danh mục: Thêm/sửa/xóa 28 loại biểu mẫu offline hoặc đồng bộ lại từ SQL imdb_vdm.\n"
        "• Tab 4 — Căn chỉnh dấu PDF đã ký: Dùng cho PDF ĐÃ qua VDM eSign bị đóng dấu lệch / đè tiêu đề. "
        "Dịch trực tiếp dấu tròn đỏ & gạch chéo / bằng vector (lossless), giữ nguyên font gốc, SeqNo và mã QR.\n\n"
        "AN TOÀN DỮ LIỆU:\n"
        "Ứng dụng KHÔNG bao giờ ghi đè file gốc. Luôn xuất sang file mới kèm hậu tố _eSign_<MaForm> hoặc _CanDau.\n\n"
        "MẸO: Rê chuột lên bất kỳ nút '?' nào để xem gợi ý nhanh, hoặc bấm vào để xem chi tiết.",
    ),
    "mode": (
        "Chế độ chọn mẫu chuẩn",
        "• Chế độ 1 (Theo File Gốc chuẩn): Chọn 1 file Excel mẫu đang đóng dấu đúng (VD: ESIGN_E114-005). "
        "App tự đọc khổ giấy, hướng, tỉ lệ Zoom, lề và tọa độ dấu.\n"
        "• Chế độ 2 (Danh mục VDM): Chọn trực tiếp trong 28 loại văn bản đã lưu offline từ SQL imdb_vdm "
        "(lọc theo nhóm hoặc gõ từ khóa như 'A3 ngang', 'E114-008', 'RBA').",
    ),
    "tab1_src": (
        "① File cần chỉnh",
        "Hỗ trợ: .xlsx, .xlsm, .xls, .pdf, .docx, .doc.\n"
        "• Nếu là Excel: chọn đúng Sheet cần trình ký (mặc định ActiveSheet).\n"
        "• Nếu là Word/PDF: App tự chuyển sang Phương pháp B.\n"
        "• App tự đoán mã biểu mẫu nếu tên file có chứa mã dạng E114-005, E114-008...",
    ),
    "tab1_diag": (
        "③ Chẩn đoán nguyên nhân lệch ô dấu",
        "So sánh trực tiếp file Excel nguồn với mẫu chuẩn đích:\n"
        "• PASS (xanh): Đã khớp chuẩn.\n"
        "• WARN (vàng): Nên kiểm tra lại (VD: thiếu Print_Area hoặc lưu kèm máy in mạng).\n"
        "• FAIL (đỏ): Nguyên nhân trực tiếp gây lệch ô dấu (bật Fit to page, font Univers, khung ký neo cột B, sai khổ giấy...).",
    ),
    "tab1_method": (
        "④ Chọn Phương pháp A hay B?",
        "• Phương pháp A (Excel COM): Xuất cả file Excel chuẩn mới lẫn PDF. Phù hợp biểu mẫu thường xuyên cập nhật.\n"
        "  - Tự động sửa lỗi Microsoft Print to PDF xuất nhầm US Letter (612×792) → A4 (595×842 pt).\n"
        "  - Tự động BẢO VỆ bố cục gốc khi phát hiện bảng phức tạp (≥ 10 ô gộp hoặc > 5 hình/icon neo): "
        "không ép co cột hay AutoFit làm vỡ chữ/chồng icon.\n"
        "• Phương pháp B (PDF trực tiếp): KHUYÊN DÙNG khi ép khổ lớn → nhỏ (VD: A3 → A4 Dọc) hoặc bảng có nhiều icon/ô gộp.\n"
        "  - Giữ nguyên 100% tỷ lệ cột/dòng/icon gốc, vẽ ô ký vector mới khớp tọa độ VDM.\n"
        "  - Ô 'Cắt mép trên PDF cũ (pt)': Để 0 để App TỰ ĐỘNG phát hiện & cắt/che sạch khung ký cũ "
        "(không còn nét gạch hình chữ U dưới ô ký; giữ nguyên logo nếu nằm cùng hàng ngang).\n"
        "  - Chỉ nhập tay số pt (VD: 80–90) khi muốn ép cắt cố định từ mép trên.\n"
        "  - 'Đóng khung ký ở': first (trang đầu), last (trang cuối), all (mọi trang).",
    ),
    "tab1_slots": (
        "⑤ Tùy biến 8 ô ký",
        "VDM eSign đóng dấu bằng tọa độ cứng từ PHẢI (#0 Phụ trách) sang TRÁI (#7 Tổng giám đốc).\n"
        "• Bấm 'Đọc từ file nguồn' để tự nhận diện ô đang hiện (VD: VDA6.3 bật 4 ô #0..#3).\n"
        "• Bỏ tick ô không dùng: App ẩn viền & chữ nhưng VẪN GIỮ KHOẢNG TRỐNG để tọa độ các ô còn lại không bị trượt!\n"
        "• Dùng dấu '|' để xuống dòng trong nhãn (VD: 'Phụ trách | Creator').",
    ),
    "tab1_preview": (
        "Xem trước vòng tròn dấu đỏ VDM",
        "Vòng tròn đỏ bán kính r=18 pt mô phỏng chính xác vị trí server VDM eSign sẽ đóng dấu (EDPServlet.vdm_createSeal).\n"
        "• Khung xanh dương nét đứt hiển thị vị trí mã đơn (SeqNo), AutonomyCode và mã QR góc dưới.\n"
        "• Thanh trạng thái màu xanh = tất cả vị trí dấu nằm gọn trong trang.",
    ),
    "tab2_batch": (
        "Tab 2 — Xử lý hàng loạt (Batch)",
        "Tab này tự động dùng chung Chế độ (1/2), Mẫu chuẩn, Phương pháp (A/B), Tùy biến 8 ô ký và "
        "Thư mục lưu kết quả đang thiết lập bên Tab 1.\n\n"
        "1. Thiết lập xong cấu hình ở Tab 1.\n"
        "2. Thêm nhiều file hoặc cả thư mục tại đây.\n"
        "3. Bấm 'Chạy xử lý hàng loạt' và kiểm tra cột Trạng thái / nhật ký phía dưới.",
    ),
    "tab3_catalog": (
        "Tab 3 — Quản lý Danh mục & Đồng bộ SQL",
        "• Toàn bộ 28 loại đóng dấu được lưu offline tại config\\esign_catalog.json.\n"
        "• Lề (L,R,T,B,H,F): nhập đúng 6 số đơn vị inch, cách nhau bởi dấu phẩy.\n"
        "• Tọa độ dấu: JSON list gồm {order_no, x, y, label}, gốc tọa độ (0,0) ở góc DƯỚI-TRÁI trang PDF.\n"
        "• Nút 'Đồng bộ lại từ SQL imdb_vdm': đọc read-only từ máy chủ nội bộ 192.168.48.204 khi cần cập nhật tọa độ mới.",
    ),
    "tab4_table": (
        "Tab 4 — Bảng phát hiện dấu & gạch chéo",
        "Dành cho file PDF ĐÃ QUA VDM eSign bị đóng dấu lệch ô / đè dòng tiêu đề.\n\n"
        "Ý NGHĨA TRẠNG THÁI (cột TT):\n"
        "• OK (xanh): Dấu/gạch đã nằm gọn và cân tâm ô đích.\n"
        "• LỆCH (vàng): Đang bị lệch hoặc chạm viền ô — sẽ được căn về giữa ô khi bấm Xuất.\n"
        "• TRÀN Ô (đỏ): Dù căn tâm vẫn lớn hơn ô đích — hãy bỏ chọn 'Giữ nguyên độ dài gạch chéo /' hoặc chỉnh tay.\n"
        "• CHƯA CÓ Ô (xám): Không tự dò được ô ký đích — chọn dòng và nhập tay Δx, Δy.\n\n"
        "LƯU Ý: Nếu PDF có chữ ký số mã hóa (/Type /Sig), việc chỉnh sửa stream sẽ làm mất hiệu lực chữ ký số.",
    ),
    "tab4_override": (
        "③ Chỉnh tay Δx, Δy (pt)",
        "Hệ tọa độ PDF có gốc (0,0) ở góc DƯỚI-TRÁI (1 inch = 72 pt):\n"
        "• Δx dương (+): dịch sang PHẢI | Δx âm (-): dịch sang TRÁI.\n"
        "• Δy dương (+): dịch LÊN TRÊN | Δy âm (-): dịch XUỐNG DƯỚI.\n"
        "• Bỏ tick 'Áp dụng dịch' nếu muốn giữ nguyên 1 phần tử cụ thể.\n"
        "• Bấm 'Lưu chỉnh tay' sau khi sửa số, hoặc 'Đặt lại tự động' để về giá trị App tính sẵn.",
    ),
    "tab4_slash": (
        "Giữ nguyên độ dài gạch chéo / gốc",
        "• Bật (mặc định): giữ đúng kích thước nét gạch chéo gốc của VDM eSign (thường 40×40 pt).\n"
        "• Bỏ chọn: nếu ô đích hẹp hơn độ dài nét gạch, App tự co gọn lại vừa khít trong ô có chừa lề thoáng.",
    ),
    "tab4_preview": (
        "Xem trước mũi tên căn chỉnh",
        "• Khung xanh dương nét đứt: ô đóng dấu đích do App tự dò.\n"
        "• Chấm đỏ: tâm hiện tại của dấu/gạch chéo.\n"
        "• Đường & chấm xanh lá: hướng và tâm đích sau khi dịch.\n"
        "• Sau khi bấm 'Xuất PDF đã căn dấu', App tự hiển thị bản kết quả sạch (không còn đường dẫn hướng).",
    ),
}


class _ToolTip:
    """Lightweight hover tooltip for tkinter/ttk widgets (no external packages)."""

    def __init__(self, widget: tk.Widget, text: str) -> None:
        self.widget = widget
        self.text = text
        self._tip: tk.Toplevel | None = None
        widget.bind("<Enter>", self._show, add="+")
        widget.bind("<Leave>", self._hide, add="+")
        widget.bind("<ButtonPress>", self._hide, add="+")

    def _show(self, _event: Any = None) -> None:
        if self._tip is not None or not self.text:
            return
        try:
            x = self.widget.winfo_rootx() + 14
            y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        except Exception:
            return
        tip = tk.Toplevel(self.widget)
        tip.wm_overrideredirect(True)
        tip.wm_geometry(f"+{x}+{y}")
        tip.attributes("-topmost", True)
        lbl = tk.Label(
            tip,
            text=self.text,
            justify="left",
            wraplength=360,
            bg="#1E293B",
            fg="#F8FAFC",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 8),
            padx=8,
            pady=5,
        )
        lbl.pack()
        self._tip = tip

    def _hide(self, _event: Any = None) -> None:
        if self._tip is not None:
            try:
                self._tip.destroy()
            except Exception:
                pass
            self._tip = None


def _show_help_dialog(parent: tk.Misc, help_key: str, open_readme: bool = False) -> None:
    """Show a copyable corporate-styled help dialog for the given key."""
    title, body = HELP_TEXTS.get(help_key, ("Hướng dẫn", "Chưa có nội dung hướng dẫn."))
    dlg = tk.Toplevel(parent)
    dlg.title(title)
    dlg.configure(bg=CARD_BG)
    dlg.geometry("620x420" if open_readme else "520x310")
    dlg.minsize(420, 220)
    dlg.transient(parent.winfo_toplevel())

    hdr = tk.Frame(dlg, bg=NAVY, padx=12, pady=8)
    hdr.pack(fill="x")
    tk.Label(hdr, text=f"?  {title}", bg=NAVY, fg="#FFFFFF", font=("Segoe UI", 10, "bold"), anchor="w").pack(side="left")

    txt_wrap = tk.Frame(dlg, bg=CARD_BG, padx=12, pady=10)
    txt_wrap.pack(fill="both", expand=True)
    txt = tk.Text(
        txt_wrap,
        wrap="word",
        font=("Segoe UI", 9),
        bg="#F8FAFC",
        fg="#0F172A",
        relief="solid",
        borderwidth=1,
        padx=10,
        pady=8,
    )
    sb = ttk.Scrollbar(txt_wrap, orient="vertical", command=txt.yview)
    txt.configure(yscrollcommand=sb.set)
    txt.insert("1.0", body)
    txt.config(state="disabled")
    sb.pack(side="right", fill="y")
    txt.pack(side="left", fill="both", expand=True)

    btns = tk.Frame(dlg, bg="#F1F5F9", padx=12, pady=8)
    btns.pack(fill="x")
    if open_readme:
        readme_path = APP_ROOT / "README_HuongDan.md"
        ttk.Button(
            btns,
            text="📖 Mở README_HuongDan.md đầy đủ",
            command=lambda p=str(readme_path): _open_path(p),
        ).pack(side="left")
    ttk.Button(btns, text="Đóng", command=dlg.destroy).pack(side="right")


def _make_help_btn(parent: tk.Misc, help_key: str, bg: str = CARD_BG, tip_text: str | None = None) -> tk.Button:
    """Create a compact circular-style '?' button with hover tooltip and click popup."""
    title, body = HELP_TEXTS.get(help_key, ("Hướng dẫn", ""))
    short_tip = tip_text or (body.splitlines()[0][:180] + ("..." if len(body.splitlines()[0]) > 180 else ""))
    btn = tk.Button(
        parent,
        text="?",
        width=2,
        font=("Segoe UI", 8, "bold"),
        bg="#E2E8F0",
        fg=NAVY,
        activebackground=NAVY,
        activeforeground="#FFFFFF",
        relief="flat",
        cursor="hand2",
        padx=1,
        pady=0,
        command=lambda: _show_help_dialog(parent, help_key),
    )
    _ToolTip(btn, f"{title}\n{short_tip}\n(Bấm để xem chi tiết)")
    return btn


class ESignStandardizerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("VDM eSign Form & PDF Standardizer — Chuẩn hóa biểu mẫu & Tọa độ đóng dấu")
        self.root.geometry("1420x860")
        self.root.minsize(1160, 720)
        self.root.configure(bg=BG)

        self.catalog_items: list[dict[str, Any]] = load_catalog()
        self.filtered_catalog: list[dict[str, Any]] = list(self.catalog_items)
        self.src_info: dict[str, Any] | None = None
        self.target_spec: dict[str, Any] | None = None
        self.last_xlsx_out: str = ""
        self.last_pdf_out: str = ""
        self.current_preview_pdf: str = ""
        self.preview_page: int = 0
        self.preview_total_pages: int = 0
        self.preview_zoom: float = 0.85
        self._preview_photo: tk.PhotoImage | None = None
        self._temp_preview_files: list[Path] = []
        self.batch_files: list[str] = []
        self._busy: bool = False

        # Tab 4 (Signed PDF stamp realigner) state
        self.realign_info: dict[str, Any] | None = None
        self.realign_last_out: str = ""
        self.realign_overrides: dict[int, dict[str, Any]] = {}
        self.realign_photo: tk.PhotoImage | None = None
        self.ra_src_var = tk.StringVar()
        self.ra_out_var = tk.StringVar()
        self.ra_keep_slash_var = tk.BooleanVar(value=True)
        self.ra_guides_var = tk.BooleanVar(value=True)
        self.ra_crop_hdr_var = tk.BooleanVar(value=True)
        self.ra_dx_var = tk.StringVar(value="0")
        self.ra_dy_var = tk.StringVar(value="0")
        self.ra_enabled_var = tk.BooleanVar(value=True)
        self.ra_sel_idx: int | None = None

        # Tk variables
        self.mode_var = tk.StringVar(value="catalog")  # "ref" or "catalog"
        self.src_path_var = tk.StringVar()
        self.sheet_var = tk.StringVar()
        self.ref_path_var = tk.StringVar()
        self.cat_filter_var = tk.StringVar(value="Tất cả")
        self.cat_search_var = tk.StringVar()
        self.cat_choice_var = tk.StringVar()
        self.method_var = tk.StringVar(value="A")  # "A" or "B"
        self.autofit_cols_var = tk.BooleanVar(value=True)
        self.crop_top_var = tk.StringVar(value="0")
        self.apply_pages_var = tk.StringVar(value="first")
        self.out_dir_var = tk.StringVar(value=str(OUTPUT_DIR))
        self.same_dir_var = tk.BooleanVar(value=False)
        self.show_stamps_var = tk.BooleanVar(value=True)
        self.show_qr_var = tk.BooleanVar(value=True)
        self.status_var = tk.StringVar(value="Sẵn sàng. Chọn file cần chỉnh và mẫu chuẩn để bắt đầu.")

        # 8 signature slot vars
        self.slot_enabled_vars: list[tk.BooleanVar] = []
        self.slot_label_vars: list[tk.StringVar] = []
        for ono in range(8):
            self.slot_enabled_vars.append(tk.BooleanVar(value=True))
            self.slot_label_vars.append(tk.StringVar(value=DEFAULT_E114_LABELS.get(ono, f"Duyệt {ono}").replace("\n", " | ")))

        self._setup_styles()
        self._build_ui()
        self._refresh_catalog_combo(select_code="E114-008")
        self._on_mode_change()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _setup_styles(self) -> None:
        st = ttk.Style()
        try:
            st.theme_use("clam")
        except Exception:
            pass
        st.configure(".", font=("Segoe UI", 9))
        st.configure("TFrame", background=BG)
        st.configure("Card.TFrame", background=CARD_BG)
        st.configure("TLabelframe", background=CARD_BG)
        st.configure("TLabelframe.Label", background=CARD_BG, foreground=NAVY, font=("Segoe UI", 9, "bold"))
        st.configure("TLabel", background=CARD_BG)
        st.configure("Bg.TLabel", background=BG)
        st.configure("TCheckbutton", background=CARD_BG)
        st.configure("TRadiobutton", background=CARD_BG)
        st.configure("Primary.TButton", background=NAVY, foreground="#FFFFFF", font=("Segoe UI", 9, "bold"), padding=(10, 5))
        st.map("Primary.TButton", background=[("active", NAVY_DARK), ("disabled", "#94A3B8")])
        st.configure("Header.TLabel", background=NAVY, foreground="#FFFFFF", font=("Segoe UI", 12, "bold"))
        st.configure("SubHeader.TLabel", background=NAVY, foreground="#DCE6F1", font=("Segoe UI", 9))
        st.configure("Treeview", rowheight=22, font=("Segoe UI", 8))
        st.configure("Treeview.Heading", font=("Segoe UI", 8, "bold"))

    def _build_ui(self) -> None:
        # Header Banner
        hdr = tk.Frame(self.root, bg=NAVY, padx=14, pady=8)
        hdr.pack(fill="x")
        tk.Label(
            hdr,
            text="VDM eSign Form & PDF Standardizer",
            bg=NAVY,
            fg="#FFFFFF",
            font=("Segoe UI", 13, "bold"),
        ).pack(side="left")
        tk.Label(
            hdr,
            text="   |   Chuẩn hóa Excel & PDF khớp tuyệt đối tọa độ đóng dấu điện tử VDM (Không ghi đè file gốc)",
            bg=NAVY,
            fg="#DCE6F1",
            font=("Segoe UI", 9),
        ).pack(side="left")
        btn_hdr_help = tk.Button(
            hdr,
            text=" ?  Hướng dẫn ",
            font=("Segoe UI", 9, "bold"),
            bg="#FFFFFF",
            fg=NAVY,
            activebackground="#E8EEF5",
            activeforeground=NAVY_DARK,
            relief="flat",
            cursor="hand2",
            padx=8,
            pady=2,
            command=lambda: _show_help_dialog(self.root, "overview", open_readme=True),
        )
        btn_hdr_help.pack(side="right")
        _ToolTip(btn_hdr_help, "Mở hướng dẫn sử dụng tổng quan 4 Tab và file README_HuongDan.md")

        # Mode Selector Strip
        mode_bar = tk.Frame(self.root, bg="#E8EEF5", padx=14, pady=6, highlightbackground="#CBD5E1", highlightthickness=1)
        mode_bar.pack(fill="x")
        tk.Label(mode_bar, text="CHẾ ĐỘ CHỌN MẪU:", bg="#E8EEF5", fg=NAVY, font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 12))
        tk.Radiobutton(
            mode_bar,
            text="Chế độ 1: Chỉnh file theo 1 File Gốc chuẩn bất kỳ (VD: ESIGN_E114-005)",
            variable=self.mode_var,
            value="ref",
            command=self._on_mode_change,
            bg="#E8EEF5",
            activebackground="#E8EEF5",
            font=("Segoe UI", 9, "bold"),
        ).pack(side="left", padx=(0, 18))
        tk.Radiobutton(
            mode_bar,
            text=f"Chế độ 2: Chọn Loại đóng dấu từ Danh mục VDM ({len(self.catalog_items)} loại chuẩn)",
            variable=self.mode_var,
            value="catalog",
            command=self._on_mode_change,
            bg="#E8EEF5",
            activebackground="#E8EEF5",
            font=("Segoe UI", 9, "bold"),
        ).pack(side="left")
        _make_help_btn(mode_bar, "mode", bg="#E8EEF5").pack(side="right")

        # Main Notebook
        self.nb = ttk.Notebook(self.root)
        self.nb.pack(fill="both", expand=True, padx=8, pady=(6, 4))

        self.tab_single = ttk.Frame(self.nb)
        self.tab_batch = ttk.Frame(self.nb)
        self.tab_catalog = ttk.Frame(self.nb)
        self.tab_realign = ttk.Frame(self.nb)
        self.nb.add(self.tab_single, text="  1. Chuẩn hóa 1 File & Xem trước dấu đỏ  ")
        self.nb.add(self.tab_batch, text="  2. Xử lý Hàng loạt (Batch)  ")
        self.nb.add(self.tab_catalog, text="  3. Quản lý Danh mục Loại Đóng Dấu VDM  ")
        self.nb.add(self.tab_realign, text="  4. Căn chỉnh dấu PDF đã ký  ")

        self._build_tab_single()
        self._build_tab_batch()
        self._build_tab_catalog()
        self._build_tab_realign()

        # Status Bar
        sbar = tk.Frame(self.root, bg="#E2E8F0", padx=10, pady=4)
        sbar.pack(fill="x", side="bottom")
        tk.Label(sbar, textvariable=self.status_var, bg="#E2E8F0", fg="#1E293B", font=("Segoe UI", 9), anchor="w").pack(side="left", fill="x", expand=True)
        self.progress = ttk.Progressbar(sbar, mode="indeterminate", length=180)
        self.progress.pack(side="right", padx=(8, 0))

    # ------------------------------------------------------------------ TAB 1
    def _build_tab_single(self) -> None:
        pw = ttk.PanedWindow(self.tab_single, orient="horizontal")
        pw.pack(fill="both", expand=True, padx=4, pady=4)

        # Scrollable left pane
        left_wrap = tk.Frame(pw, bg=BG, width=610)
        pw.add(left_wrap, weight=1)

        l_canvas = tk.Canvas(left_wrap, bg=BG, highlightthickness=0)
        l_scroll = ttk.Scrollbar(left_wrap, orient="vertical", command=l_canvas.yview)
        self.left_inner = tk.Frame(l_canvas, bg=BG)
        self.left_inner.bind("<Configure>", lambda e: l_canvas.configure(scrollregion=l_canvas.bbox("all")))
        l_win = l_canvas.create_window((0, 0), window=self.left_inner, anchor="nw")
        l_canvas.bind("<Configure>", lambda e: l_canvas.itemconfig(l_win, width=e.width))
        l_canvas.configure(yscrollcommand=l_scroll.set)
        l_scroll.pack(side="right", fill="y")
        l_canvas.pack(side="left", fill="both", expand=True)

        # 1) Source file card
        f_src = ttk.LabelFrame(self.left_inner, text="① File cần chỉnh (.xlsx, .xlsm, .xls, .pdf, .docx)", padding=8)
        f_src.pack(fill="x", padx=4, pady=4)
        row_s = ttk.Frame(f_src, style="Card.TFrame")
        row_s.pack(fill="x")
        ttk.Entry(row_s, textvariable=self.src_path_var).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(row_s, text="Chọn file...", command=self._browse_source).pack(side="left")

        row_sh = ttk.Frame(f_src, style="Card.TFrame")
        row_sh.pack(fill="x", pady=(6, 0))
        ttk.Label(row_sh, text="Sheet (Excel):").pack(side="left", padx=(0, 6))
        self.cbo_sheet = ttk.Combobox(row_sh, textvariable=self.sheet_var, state="readonly", width=34)
        self.cbo_sheet.pack(side="left", padx=(0, 8))
        self.cbo_sheet.bind("<<ComboboxSelected>>", lambda e: self._inspect_and_diagnose())
        ttk.Button(row_sh, text="Phân tích lại", command=self._inspect_and_diagnose).pack(side="left")
        _make_help_btn(row_sh, "tab1_src").pack(side="right")

        # 2A) Mode 1: Ref Excel card
        self.f_mode_ref = ttk.LabelFrame(self.left_inner, text="② [Chế độ 1] File Gốc chuẩn tham chiếu (.xlsx)", padding=8)
        row_r = ttk.Frame(self.f_mode_ref, style="Card.TFrame")
        row_r.pack(fill="x")
        ttk.Entry(row_r, textvariable=self.ref_path_var).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(row_r, text="Chọn file gốc...", command=self._browse_ref).pack(side="left")
        self.lbl_ref_summary = ttk.Label(self.f_mode_ref, text="Chưa chọn file gốc.", foreground="#475569")
        self.lbl_ref_summary.pack(anchor="w", pady=(5, 0))

        # 2B) Mode 2: Catalog card
        self.f_mode_cat = ttk.LabelFrame(self.left_inner, text="② [Chế độ 2] Chọn Loại đóng dấu từ Danh mục VDM", padding=8)
        row_cf = ttk.Frame(self.f_mode_cat, style="Card.TFrame")
        row_cf.pack(fill="x")
        ttk.Label(row_cf, text="Nhóm:").pack(side="left", padx=(0, 4))
        cbo_grp = ttk.Combobox(
            row_cf,
            textvariable=self.cat_filter_var,
            state="readonly",
            width=20,
            values=["Tất cả", "Excel chuẩn E114", "Word chuẩn E114", "PowerPoint", "Biểu mẫu phòng ban"],
        )
        cbo_grp.pack(side="left", padx=(0, 10))
        cbo_grp.bind("<<ComboboxSelected>>", lambda e: self._refresh_catalog_combo())
        ttk.Label(row_cf, text="Tìm:").pack(side="left", padx=(0, 4))
        ent_s = ttk.Entry(row_cf, textvariable=self.cat_search_var, width=20)
        ent_s.pack(side="left", fill="x", expand=True)
        ent_s.bind("<KeyRelease>", lambda e: self._refresh_catalog_combo())

        row_cc = ttk.Frame(self.f_mode_cat, style="Card.TFrame")
        row_cc.pack(fill="x", pady=(6, 0))
        self.cbo_cat = ttk.Combobox(row_cc, textvariable=self.cat_choice_var, state="readonly")
        self.cbo_cat.pack(fill="x", expand=True)
        self.cbo_cat.bind("<<ComboboxSelected>>", lambda e: self._on_catalog_selected())
        self.lbl_cat_summary = ttk.Label(self.f_mode_cat, text="", foreground=NAVY, wraplength=540)
        self.lbl_cat_summary.pack(anchor="w", pady=(5, 0))

        # 3) Diagnosis Table
        f_diag = ttk.LabelFrame(self.left_inner, text="③ Chẩn đoán nguyên nhân lệch ô dấu (So với mẫu chuẩn)", padding=6)
        f_diag.pack(fill="x", padx=4, pady=4)
        diag_hdr = ttk.Frame(f_diag, style="Card.TFrame")
        diag_hdr.pack(fill="x", pady=(0, 2))
        ttk.Label(diag_hdr, text="So sánh trực tiếp thông số file nguồn với mẫu chuẩn đích:", foreground="#475569", font=("Segoe UI", 8)).pack(side="left")
        _make_help_btn(diag_hdr, "tab1_diag").pack(side="right")
        self.tv_diag = ttk.Treeview(f_diag, columns=("item", "cur", "exp", "st", "dt"), show="headings", height=7)
        for col, hdr_t, w, anc in (
            ("item", "Hạng mục", 140, "w"),
            ("cur", "Hiện tại", 130, "w"),
            ("exp", "Chuẩn đích", 120, "w"),
            ("st", "KQ", 48, "center"),
            ("dt", "Ghi chú", 145, "w"),
        ):
            self.tv_diag.heading(col, text=hdr_t)
            self.tv_diag.column(col, width=w, anchor=anc)
        self.tv_diag.tag_configure("PASS", foreground=PASS_FG)
        self.tv_diag.tag_configure("FAIL", foreground=FAIL_FG)
        self.tv_diag.tag_configure("WARN", foreground=WARN_FG)
        self.tv_diag.pack(fill="x", expand=True)
        self.lbl_diag_hint = tk.Label(
            f_diag,
            text="",
            bg="#FEF3C7",
            fg=WARN_FG,
            font=("Segoe UI", 8, "bold"),
            anchor="w",
            justify="left",
            wraplength=540,
            padx=6,
            pady=4,
        )

        # 4) Method selector
        f_mth = ttk.LabelFrame(self.left_inner, text="④ Phương pháp xử lý", padding=8)
        f_mth.pack(fill="x", padx=4, pady=4)
        ttk.Radiobutton(
            f_mth,
            text="Phương pháp A: Chuẩn hóa file Excel (.xlsx/.xlsm) & xuất PDF (Khóa 80%, Calibri 11, neo A1)",
            variable=self.method_var,
            value="A",
            command=self._on_method_change,
        ).pack(anchor="w")
        self.chk_autofit = ttk.Checkbutton(
            f_mth,
            text="   Tự co tỷ lệ cột + Wrap Text để bảng lọt gọn 1 trang ngang ở tỉ lệ chuẩn",
            variable=self.autofit_cols_var,
        )
        self.chk_autofit.pack(anchor="w", pady=(0, 5))

        ttk.Radiobutton(
            f_mth,
            text="Phương pháp B: Chuẩn hóa trực tiếp trên PDF (Giữ nguyên bảng gốc, vẽ ô ký khớp 100% tọa độ VDM)",
            variable=self.method_var,
            value="B",
            command=self._on_method_change,
        ).pack(anchor="w")
        self.row_b_opts = ttk.Frame(f_mth, style="Card.TFrame")
        self.row_b_opts.pack(fill="x", padx=(18, 0), pady=(2, 0))
        ttk.Label(self.row_b_opts, text="Cắt mép trên PDF cũ (pt):").pack(side="left", padx=(0, 4))
        ttk.Entry(self.row_b_opts, textvariable=self.crop_top_var, width=6).pack(side="left", padx=(0, 12))
        ttk.Label(self.row_b_opts, text="Đóng khung ký ở:").pack(side="left", padx=(0, 4))
        ttk.Combobox(
            self.row_b_opts,
            textvariable=self.apply_pages_var,
            state="readonly",
            width=12,
            values=["first", "last", "all"],
        ).pack(side="left")
        _make_help_btn(self.row_b_opts, "tab1_method").pack(side="right")

        # 5) 8 Signature Boxes Customizer
        f_slots = ttk.LabelFrame(self.left_inner, text="⑤ Tùy biến khung ô ký (Ẩn ô không ký nhưng GIỮ NGUYÊN tọa độ các ô còn lại)", padding=6)
        f_slots.pack(fill="x", padx=4, pady=4)
        s_btns = ttk.Frame(f_slots, style="Card.TFrame")
        s_btns.pack(fill="x", pady=(0, 4))
        ttk.Button(s_btns, text="Đọc từ file nguồn", command=self._load_slots_from_source).pack(side="left", padx=(0, 4))
        ttk.Button(s_btns, text="Chỉ bật 4 ô phải", command=self._preset_4_right_slots).pack(side="left", padx=(0, 4))
        ttk.Button(s_btns, text="Bật tất cả mặc định", command=self._preset_all_slots).pack(side="left")
        _make_help_btn(s_btns, "tab1_slots").pack(side="right")

        grid_s = ttk.Frame(f_slots, style="Card.TFrame")
        grid_s.pack(fill="x")
        for i in range(8):
            r = i // 2
            c = (i % 2) * 2
            ttk.Checkbutton(grid_s, text=f"#{i}", variable=self.slot_enabled_vars[i], width=4).grid(row=r, column=c, sticky="w", padx=(2, 2), pady=1)
            ttk.Entry(grid_s, textvariable=self.slot_label_vars[i], width=28).grid(row=r, column=c + 1, sticky="we", padx=(0, 8), pady=1)
        grid_s.columnconfigure(1, weight=1)
        grid_s.columnconfigure(3, weight=1)

        # 6) Output Folder & Actions
        f_out = ttk.LabelFrame(self.left_inner, text="⑥ Thư mục lưu kết quả & Thực thi (KHÔNG ghi đè file gốc)", padding=8)
        f_out.pack(fill="x", padx=4, pady=4)
        row_o = ttk.Frame(f_out, style="Card.TFrame")
        row_o.pack(fill="x")
        ttk.Entry(row_o, textvariable=self.out_dir_var).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(row_o, text="Chọn...", command=self._browse_out_dir).pack(side="left")
        ttk.Checkbutton(f_out, text="Xuất cùng thư mục với file gốc (vẫn thêm hậu tố _eSign_<MaForm>)", variable=self.same_dir_var).pack(anchor="w", pady=(4, 6))

        act1 = ttk.Frame(f_out, style="Card.TFrame")
        act1.pack(fill="x")
        self.btn_run = ttk.Button(act1, text="🚀 Chuẩn hóa & Xuất PDF", style="Primary.TButton", command=self._run_single)
        self.btn_run.pack(side="left", padx=(0, 6))
        ttk.Button(act1, text="👁 Xem thử dấu đỏ (file gốc)", command=self._preview_source_file).pack(side="left", padx=(0, 6))

        act2 = ttk.Frame(f_out, style="Card.TFrame")
        act2.pack(fill="x", pady=(6, 0))
        ttk.Button(act2, text="📄 Mở PDF kết quả", command=lambda: _open_path(self.last_pdf_out)).pack(side="left", padx=(0, 6))
        ttk.Button(act2, text="📊 Mở Excel mới", command=lambda: _open_path(self.last_xlsx_out)).pack(side="left", padx=(0, 6))
        ttk.Button(act2, text="📂 Mở thư mục kết quả", command=lambda: _open_path(self._get_effective_out_dir())).pack(side="left")

        # Log mini-box
        f_log = ttk.LabelFrame(self.left_inner, text="Nhật ký xử lý", padding=4)
        f_log.pack(fill="x", padx=4, pady=(4, 8))
        self.txt_log = tk.Text(f_log, height=5, font=("Consolas", 8), bg="#F8FAFC", fg="#0F172A", relief="flat")
        self.txt_log.pack(fill="x")

        # ---------------- RIGHT PANE: PDF PREVIEW ----------------
        right_wrap = tk.Frame(pw, bg=CARD_BG, highlightbackground="#CBD5E1", highlightthickness=1)
        pw.add(right_wrap, weight=2)

        ptool = tk.Frame(right_wrap, bg="#EEF2F6", padx=8, pady=5)
        ptool.pack(fill="x")
        ttk.Button(ptool, text="◀", width=3, command=lambda: self._change_preview_page(-1)).pack(side="left")
        self.lbl_page = tk.Label(ptool, text="Trang 0/0", bg="#EEF2F6", width=11, font=("Segoe UI", 9, "bold"))
        self.lbl_page.pack(side="left", padx=2)
        ttk.Button(ptool, text="▶", width=3, command=lambda: self._change_preview_page(1)).pack(side="left", padx=(0, 10))
        ttk.Button(ptool, text="Zoom -", width=7, command=lambda: self._change_zoom(-0.15)).pack(side="left", padx=2)
        ttk.Button(ptool, text="Zoom +", width=7, command=lambda: self._change_zoom(0.15)).pack(side="left", padx=2)
        ttk.Button(ptool, text="Vừa khung", command=self._zoom_fit).pack(side="left", padx=(2, 10))
        tk.Checkbutton(ptool, text="Vòng tròn dấu đỏ VDM (r=18pt)", variable=self.show_stamps_var, bg="#EEF2F6", command=self._render_preview).pack(side="left", padx=4)
        tk.Checkbutton(ptool, text="Mã đơn & QR", variable=self.show_qr_var, bg="#EEF2F6", command=self._render_preview).pack(side="left", padx=4)
        _make_help_btn(ptool, "tab1_preview", bg="#EEF2F6").pack(side="right")

        self.lbl_audit = tk.Label(
            right_wrap,
            text="Chưa có bản xem trước PDF. Hãy chọn file và bấm 'Xem thử dấu đỏ' hoặc 'Chuẩn hóa & Xuất PDF'.",
            bg="#F1F5F9",
            fg="#334155",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=10,
            pady=4,
        )
        self.lbl_audit.pack(fill="x")

        c_frame = tk.Frame(right_wrap, bg="#CBD5E1")
        c_frame.pack(fill="both", expand=True)
        self.preview_canvas = tk.Canvas(c_frame, bg="#64748B", highlightthickness=0)
        xs = ttk.Scrollbar(c_frame, orient="horizontal", command=self.preview_canvas.xview)
        ys = ttk.Scrollbar(c_frame, orient="vertical", command=self.preview_canvas.yview)
        self.preview_canvas.configure(xscrollcommand=xs.set, yscrollcommand=ys.set)
        ys.pack(side="right", fill="y")
        xs.pack(side="bottom", fill="x")
        self.preview_canvas.pack(side="left", fill="both", expand=True)

    # ------------------------------------------------------------------ TAB 2 (BATCH)
    def _build_tab_batch(self) -> None:
        wrap = ttk.Frame(self.tab_batch, padding=10)
        wrap.pack(fill="both", expand=True)

        info = tk.Label(
            wrap,
            text="Chế độ Xử lý Hàng loạt sẽ dùng chung Chế độ (1/2), Mẫu chuẩn, Phương pháp (A/B), Tùy biến 8 ô ký và Thư mục xuất đang chọn ở Tab 1.",
            bg="#E8EEF5",
            fg=NAVY,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=10,
            pady=6,
        )
        info.pack(fill="x", pady=(0, 8))

        btns = ttk.Frame(wrap)
        btns.pack(fill="x", pady=(0, 6))
        ttk.Button(btns, text="➕ Thêm nhiều file...", command=self._batch_add_files).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="📁 Thêm cả thư mục...", command=self._batch_add_folder).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="🗑️ Xóa dòng chọn", command=self._batch_remove_selected).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="Làm trống", command=self._batch_clear).pack(side="left", padx=(0, 14))
        self.btn_batch_run = ttk.Button(btns, text="▶ Chạy xử lý hàng loạt", style="Primary.TButton", command=self._run_batch)
        self.btn_batch_run.pack(side="left")
        _make_help_btn(btns, "tab2_batch", bg=BG).pack(side="right")

        self.tv_batch = ttk.Treeview(wrap, columns=("file", "status", "out"), show="headings", height=14)
        self.tv_batch.heading("file", text="File nguồn")
        self.tv_batch.heading("status", text="Trạng thái")
        self.tv_batch.heading("out", text="File kết quả / Chi tiết")
        self.tv_batch.column("file", width=480)
        self.tv_batch.column("status", width=110, anchor="center")
        self.tv_batch.column("out", width=520)
        self.tv_batch.pack(fill="both", expand=True, pady=(0, 8))

        self.batch_prog = ttk.Progressbar(wrap, mode="determinate")
        self.batch_prog.pack(fill="x", pady=(0, 6))
        self.txt_batch_log = tk.Text(wrap, height=7, font=("Consolas", 8), bg="#FFFFFF")
        self.txt_batch_log.pack(fill="x")

    # ------------------------------------------------------------------ TAB 3 (CATALOG MANAGER)
    def _build_tab_catalog(self) -> None:
        pw = ttk.PanedWindow(self.tab_catalog, orient="horizontal")
        pw.pack(fill="both", expand=True, padx=6, pady=6)

        left = ttk.Frame(pw, padding=6)
        pw.add(left, weight=2)
        top_l = ttk.Frame(left)
        top_l.pack(fill="x", pady=(0, 6))
        ttk.Label(top_l, text="Tìm kiếm:", style="Bg.TLabel").pack(side="left", padx=(0, 6))
        self.mgr_search_var = tk.StringVar()
        ent = ttk.Entry(top_l, textvariable=self.mgr_search_var, width=28)
        ent.pack(side="left", padx=(0, 10))
        ent.bind("<KeyRelease>", lambda e: self._refresh_mgr_table())
        _make_help_btn(top_l, "tab3_catalog", bg=BG).pack(side="right", padx=(6, 0))
        ttk.Button(top_l, text="🔄 Đồng bộ lại từ SQL imdb_vdm", command=self._sync_sql_catalog).pack(side="right")

        self.tv_mgr = ttk.Treeview(
            left,
            columns=("code", "name", "cat", "paper", "scale", "seals", "tpl"),
            show="headings",
            height=22,
        )
        for col, h, w, anc in (
            ("code", "DocCode", 90, "w"),
            ("name", "Tên loại văn bản", 250, "w"),
            ("cat", "Nhóm", 130, "w"),
            ("paper", "Khổ giấy", 95, "center"),
            ("scale", "Scale%", 55, "center"),
            ("seals", "Số dấu", 52, "center"),
            ("tpl", "File mẫu", 170, "w"),
        ):
            self.tv_mgr.heading(col, text=h)
            self.tv_mgr.column(col, width=w, anchor=anc)
        self.tv_mgr.pack(fill="both", expand=True)
        self.tv_mgr.bind("<<TreeviewSelect>>", self._on_mgr_select)

        right = ttk.LabelFrame(pw, text="Chi tiết & Chỉnh sửa mẫu đóng dấu", padding=10)
        pw.add(right, weight=1)

        self.m_code = tk.StringVar()
        self.m_name = tk.StringVar()
        self.m_cat = tk.StringVar(value="Biểu mẫu phòng ban")
        self.m_kind = tk.StringVar(value="excel")
        self.m_paper = tk.StringVar(value="A4")
        self.m_orient = tk.StringVar(value="portrait")
        self.m_scale = tk.StringVar(value="80")
        self.m_margins = tk.StringVar(value="0.4,0.2,0.4,0.4,0.2,0.2")
        self.m_row1h = tk.StringVar(value="90.6")
        self.m_tpl = tk.StringVar()

        fields = [
            ("Mã DocCode (*):", self.m_code, None),
            ("Tên tiếng Việt (*):", self.m_name, None),
            ("Nhóm:", self.m_cat, ["Excel chuẩn E114", "Word chuẩn E114", "PowerPoint", "Biểu mẫu phòng ban"]),
            ("Loại file:", self.m_kind, ["excel", "word", "ppt", "other"]),
            ("Khổ giấy:", self.m_paper, ["A4", "A3"]),
            ("Hướng giấy:", self.m_orient, ["portrait", "landscape"]),
            ("Tỉ lệ in (%):", self.m_scale, None),
            ("Lề (L,R,T,B,H,F):", self.m_margins, None),
            ("Chiều cao hàng 1:", self.m_row1h, None),
            ("File mẫu (templates/):", self.m_tpl, None),
        ]
        form = ttk.Frame(right, style="Card.TFrame")
        form.pack(fill="x")
        for r_idx, (lbl, var, vals) in enumerate(fields):
            ttk.Label(form, text=lbl, width=18).grid(row=r_idx, column=0, sticky="w", pady=2)
            if vals:
                ttk.Combobox(form, textvariable=var, values=vals, state="readonly").grid(row=r_idx, column=1, sticky="we", pady=2)
            else:
                ttk.Entry(form, textvariable=var).grid(row=r_idx, column=1, sticky="we", pady=2)
        form.columnconfigure(1, weight=1)

        ttk.Label(right, text="Bảng tọa độ dấu (JSON list: order_no, x, y, label):", foreground=NAVY).pack(anchor="w", pady=(8, 2))
        self.txt_mgr_coords = tk.Text(right, height=13, font=("Consolas", 8))
        self.txt_mgr_coords.pack(fill="both", expand=True)

        mbtns = ttk.Frame(right, style="Card.TFrame")
        mbtns.pack(fill="x", pady=(8, 0))
        ttk.Button(mbtns, text="➕ Mẫu mới", command=self._mgr_new).pack(side="left", padx=(0, 6))
        ttk.Button(mbtns, text="💾 Lưu mẫu", style="Primary.TButton", command=self._mgr_save).pack(side="left", padx=(0, 6))
        ttk.Button(mbtns, text="🗑️ Xóa mẫu", command=self._mgr_delete).pack(side="left")

        self._refresh_mgr_table()

    # ------------------------------------------------------------------ HELPERS
    def _log(self, msg: str) -> None:
        self.txt_log.insert("end", f"{msg}\n")
        self.txt_log.see("end")
        self.status_var.set(msg)

    def _set_busy(self, busy: bool, status_text: str | None = None) -> None:
        self._busy = busy
        state = "disabled" if busy else "normal"
        self.btn_run.config(state=state)
        self.btn_batch_run.config(state=state)
        if busy:
            self.progress.start(12)
        else:
            self.progress.stop()
        if status_text:
            self.status_var.set(status_text)

    def _on_mode_change(self) -> None:
        if self.mode_var.get() == "ref":
            self.f_mode_cat.pack_forget()
            self.f_mode_ref.pack(fill="x", padx=4, pady=4, after=self.left_inner.winfo_children()[0])
            self._update_target_from_ref()
        else:
            self.f_mode_ref.pack_forget()
            self.f_mode_cat.pack(fill="x", padx=4, pady=4, after=self.left_inner.winfo_children()[0])
            self._on_catalog_selected()

    def _on_method_change(self) -> None:
        is_a = self.method_var.get() == "A"
        self.chk_autofit.config(state="normal" if is_a else "disabled")
        for child in self.row_b_opts.winfo_children():
            try:
                if isinstance(child, tk.Button) and child.cget("text") == "?":
                    continue
                child.config(state="disabled" if is_a else "normal")
            except Exception:
                pass

    def _refresh_catalog_combo(self, select_code: str | None = None) -> None:
        grp = self.cat_filter_var.get()
        kw = self.cat_search_var.get().strip().lower()
        filtered = []
        for it in self.catalog_items:
            if grp != "Tất cả" and it.get("category") != grp:
                continue
            blob = f"{it.get('doc_code','')} {it.get('name_vn','')} {it.get('paper_size','')} {_orient_vn(it.get('orientation',''))}".lower()
            if kw and kw not in blob:
                continue
            filtered.append(it)
        self.filtered_catalog = filtered
        labels = [
            f"{it['doc_code']} — {it['name_vn']} [{it['paper_size']} {_orient_vn(it['orientation'])}, {it['scale_pct']}%, {len(it.get('coords',[]))} dấu]"
            for it in filtered
        ]
        self.cbo_cat["values"] = labels
        if not labels:
            self.cat_choice_var.set("")
            self.lbl_cat_summary.config(text="Không tìm thấy loại văn bản phù hợp.")
            return

        pick = 0
        if select_code:
            for idx, it in enumerate(filtered):
                if str(it.get("doc_code", "")).upper() == select_code.upper():
                    pick = idx
                    break
        self.cbo_cat.current(pick)
        self._on_catalog_selected()

    def _on_catalog_selected(self) -> None:
        idx = self.cbo_cat.current()
        if idx < 0 or idx >= len(self.filtered_catalog):
            return
        it = self.filtered_catalog[idx]
        self.target_spec = dict(it)
        mg = it.get("margins", DEFAULT_MARGINS)
        tpl = get_template_path(it)
        tpl_txt = tpl.name if tpl else "(Không có file mẫu Excel/Word cục bộ — khuyên dùng Phương pháp B)"
        self.lbl_cat_summary.config(
            text=f"Khổ: {it['paper_size']} {_orient_vn(it['orientation'])} | Tỉ lệ: {it['scale_pct']}% | "
            f"Lề: L={mg.get('left')} R={mg.get('right')} T={mg.get('top')} B={mg.get('bottom')} | "
            f"Số dấu: {len(it.get('coords',[]))} | Mẫu: {tpl_txt}"
        )
        self._refresh_diagnosis_table()

    def _browse_source(self) -> None:
        p = filedialog.askopenfilename(
            title="Chọn file cần chuẩn hóa",
            filetypes=[
                ("Tài liệu hỗ trợ", "*.xlsx *.xlsm *.xls *.pdf *.docx *.doc"),
                ("Excel", "*.xlsx *.xlsm *.xls"),
                ("PDF", "*.pdf"),
                ("Word", "*.docx *.doc"),
                ("Tất cả", "*.*"),
            ],
        )
        if not p:
            return
        self.src_path_var.set(p)
        ext = Path(p).suffix.lower()
        if ext in (".pdf", ".docx", ".doc"):
            self.method_var.set("B")
            self._on_method_change()
        else:
            self.method_var.set("A")
            self._on_method_change()
        self._inspect_and_diagnose(auto_load_slots=True)

        # Auto-pick doc_code if present in filename
        guessed = guess_doc_code_from_filename(p)
        if guessed and self.mode_var.get() == "catalog" and find_by_doc_code(guessed, self.catalog_items):
            self._refresh_catalog_combo(select_code=guessed)

    def _browse_ref(self) -> None:
        p = filedialog.askopenfilename(
            title="Chọn File Gốc chuẩn (.xlsx)",
            filetypes=[("Excel chuẩn", "*.xlsx *.xlsm"), ("Tất cả", "*.*")],
        )
        if not p:
            return
        self.ref_path_var.set(p)
        self._update_target_from_ref()

    def _update_target_from_ref(self) -> None:
        rp = self.ref_path_var.get().strip()
        if not rp or not Path(rp).exists():
            self.lbl_ref_summary.config(text="Chưa chọn file gốc chuẩn.")
            return
        try:
            spec = build_target_spec_from_ref_excel(rp, self.catalog_items)
            self.target_spec = spec
            mg = spec["margins"]
            self.lbl_ref_summary.config(
                text=f"Khớp mã: {spec['doc_code']} | {spec['paper_size']} {_orient_vn(spec['orientation'])} | "
                f"Tỉ lệ: {spec['scale_pct']}% | Lề L={mg['left']} R={mg['right']} T={mg['top']} B={mg['bottom']} | "
                f"Tọa độ dấu: {len(spec.get('coords',[]))} điểm"
            )
            self._refresh_diagnosis_table()
        except Exception as exc:
            messagebox.showerror("Lỗi đọc File Gốc", str(exc))

    def _browse_out_dir(self) -> None:
        d = filedialog.askdirectory(title="Chọn thư mục lưu kết quả")
        if d:
            self.out_dir_var.set(d)

    def _get_effective_out_dir(self) -> str:
        sp = self.src_path_var.get().strip()
        if self.same_dir_var.get() and sp and Path(sp).exists():
            return str(Path(sp).parent)
        return self.out_dir_var.get().strip() or str(OUTPUT_DIR)

    def _inspect_and_diagnose(self, auto_load_slots: bool = False) -> None:
        sp = self.src_path_var.get().strip()
        if not sp or not Path(sp).exists():
            return
        ext = Path(sp).suffix.lower()
        if ext in (".xlsx", ".xlsm", ".xls"):
            try:
                cur_sheet = self.sheet_var.get().strip() or None
                # Reset sheet if switching file
                info = inspect_excel(sp, sheet_name=cur_sheet)
                sheets = info.get("sheets", [])
                sh_names = [s["name"] for s in sheets]
                self.cbo_sheet["values"] = sh_names
                if info.get("selected_sheet") in sh_names:
                    self.sheet_var.set(info["selected_sheet"])
                self.src_info = info
                if auto_load_slots:
                    self._load_slots_from_source()
                self._log(
                    f"Đã phân tích '{Path(sp).name}' [Sheet: {info.get('selected_sheet')}] — "
                    f"Khổ {info.get('paper_size')} {_orient_vn(info.get('orientation',''))}, Scale {info.get('scale')}%, FitToPage={info.get('fit_to_page')}"
                )
            except Exception as exc:
                messagebox.showerror("Lỗi đọc Excel", str(exc))
                self.src_info = None
        else:
            self.cbo_sheet["values"] = []
            self.sheet_var.set("")
            self.src_info = None
            self._log(f"Đã chọn '{Path(sp).name}' (khuyên dùng Phương pháp B — Chuẩn hóa trực tiếp trên PDF).")
        self._refresh_diagnosis_table()

    def _refresh_diagnosis_table(self) -> None:
        for item in self.tv_diag.get_children():
            self.tv_diag.delete(item)
        if not self.src_info or not self.target_spec:
            self.lbl_diag_hint.pack_forget()
            return
        rows = diagnose_against_target(self.src_info, self.target_spec)
        for r in rows:
            st = r["status"]
            self.tv_diag.insert("", "end", values=(r["item"], r["current"], r["expected"], st, r["detail"]), tags=(st,))

        # Smart hint when shrinking A3->A4 or editing complex merged/icon forms
        hints: list[str] = []
        src_p = str(self.src_info.get("paper_size", "")).upper()
        dst_p = str(self.target_spec.get("paper_size", "")).upper()
        merge_cnt = int(self.src_info.get("merge_count", 0))
        shape_cnt = int(self.src_info.get("body_shape_count", 0))
        is_complex = (merge_cnt >= 10) or (shape_cnt > 5)
        if src_p == "A3" and dst_p == "A4":
            hints.append(
                "⚠ File gốc khổ A3 nhưng đích đang chọn A4: khuyên dùng Phương pháp B để ép vừa A4 không vỡ ô, "
                "hoặc chọn mẫu đúng khổ A3 (E114-007 / E114-008)."
            )
        if is_complex:
            hints.append(
                f"🛡 Bố cục phức tạp ({merge_cnt} ô gộp, {shape_cnt} hình/icon): Phương pháp A sẽ tự khóa kích thước cột/dòng "
                "để bảo vệ ô & icon (không tự AutoFit)."
            )
        if hints:
            self.lbl_diag_hint.config(text="\n".join(hints))
            self.lbl_diag_hint.pack(fill="x", pady=(4, 0))
        else:
            self.lbl_diag_hint.config(text="")
            self.lbl_diag_hint.pack_forget()

    def _load_slots_from_source(self) -> None:
        if not self.src_info:
            return
        slots = extract_box_slots_from_inspection(self.src_info, num_seals=8)
        for s in slots:
            ono = int(s["order_no"])
            if 0 <= ono < 8:
                self.slot_enabled_vars[ono].set(bool(s["enabled"]))
                self.slot_label_vars[ono].set(str(s["label"]).replace("\n", " | "))
        vis_cnt = sum(1 for s in slots if s["enabled"])
        self._log(f"Đã tự nhận diện {vis_cnt} ô ký đang hiện từ file nguồn.")

    def _preset_4_right_slots(self) -> None:
        defaults = {
            0: "Phụ trách | Creator",
            1: "Xác nhận 1 | Check 1",
            2: "Xác nhận 2 | Check 2",
            3: "Công nhận | Approval",
        }
        for i in range(8):
            self.slot_enabled_vars[i].set(i < 4)
            if i in defaults:
                self.slot_label_vars[i].set(defaults[i])

    def _preset_all_slots(self) -> None:
        for i in range(8):
            self.slot_enabled_vars[i].set(True)
            self.slot_label_vars[i].set(DEFAULT_E114_LABELS.get(i, f"Duyệt {i}").replace("\n", " | "))

    def _collect_box_slots(self) -> list[dict[str, Any]]:
        out = []
        for i in range(8):
            raw_lbl = self.slot_label_vars[i].get().strip()
            lbl = "\n".join(part.strip() for part in raw_lbl.split("|") if part.strip())
            out.append({"order_no": i, "enabled": bool(self.slot_enabled_vars[i].get()), "label": lbl})
        return out

    # ------------------------------------------------------------------ RUN SINGLE
    def _run_single(self) -> None:
        if self._busy:
            return
        sp = self.src_path_var.get().strip()
        if not sp or not Path(sp).exists():
            messagebox.showwarning("Thiếu file", "Vui lòng chọn file cần chỉnh trước.")
            return
        if not self.target_spec:
            messagebox.showwarning("Thiếu mẫu chuẩn", "Vui lòng chọn File Gốc chuẩn (Chế độ 1) hoặc Loại đóng dấu (Chế độ 2).")
            return

        method = self.method_var.get()
        ext = Path(sp).suffix.lower()
        if method == "A" and ext not in (".xlsx", ".xlsm", ".xls"):
            messagebox.showinfo("Tự chuyển phương pháp", "Phương pháp A chỉ áp dụng cho Excel. Hệ thống sẽ chạy Phương pháp B (PDF trực tiếp).")
            method = "B"

        ref_path = self.ref_path_var.get().strip() if (self.mode_var.get() == "ref") else None
        out_dir = self._get_effective_out_dir()
        sheet = self.sheet_var.get().strip() or None
        slots = self._collect_box_slots()
        spec = dict(self.target_spec)
        autofit = bool(self.autofit_cols_var.get())
        try:
            crop_top = float(self.crop_top_var.get().strip() or "0")
        except ValueError:
            crop_top = 0.0
        apply_pages = self.apply_pages_var.get() or "first"

        self._set_busy(True, "Đang xử lý chuẩn hóa...")

        def _worker() -> None:
            try:
                if method == "A":
                    res = fix_excel_and_export_pdf(
                        src_path=sp,
                        sheet_name=sheet,
                        target_spec=spec,
                        ref_xlsx_path=ref_path,
                        box_slots=slots,
                        out_dir=out_dir,
                        auto_fit_cols=autofit,
                    )
                    self.root.after(0, lambda r=res: self._on_single_done(r, "A"))
                else:
                    doc_code = str(spec.get("doc_code", "CUSTOM")).upper()
                    out_pdf = str(Path(out_dir) / f"{Path(sp).stem}_eSign_{doc_code}_PDF.pdf")
                    res = standardize_pdf_direct(
                        src_path=sp,
                        target_spec=spec,
                        box_slots=slots,
                        out_pdf=out_pdf,
                        sheet_name=sheet,
                        crop_top_pt=crop_top,
                        apply_pages=apply_pages,
                    )
                    self.root.after(0, lambda r=res: self._on_single_done(r, "B"))
            except Exception as exc:
                err_msg = str(exc)
                self.root.after(0, lambda m=err_msg: self._on_single_error(m))

        threading.Thread(target=_worker, daemon=True).start()

    def _on_single_done(self, res: dict[str, Any], method: str) -> None:
        self._set_busy(False, "Hoàn tất chuẩn hóa!")
        for ln in res.get("log", []):
            self._log(ln)
        for w in res.get("warnings", []):
            self._log(f"⚠ {w}")
        if method == "A":
            self.last_xlsx_out = res.get("xlsx_path", "")
            self.last_pdf_out = res.get("pdf_path", "")
        else:
            self.last_pdf_out = res.get("pdf_path", "")

        if self.last_pdf_out and Path(self.last_pdf_out).exists():
            self.current_preview_pdf = self.last_pdf_out
            self.preview_page = 0
            self._render_preview()

        warn_txt = ("\n\nLưu ý:\n- " + "\n- ".join(res["warnings"])) if res.get("warnings") else ""
        messagebox.showinfo("Hoàn tất", f"Đã chuẩn hóa thành công!\n\nPDF: {self.last_pdf_out}{warn_txt}")

    def _on_single_error(self, msg: str) -> None:
        self._set_busy(False, f"Lỗi: {msg}")
        self._log(f"✗ LỖI: {msg}")
        messagebox.showerror("Lỗi xử lý", msg)

    # ------------------------------------------------------------------ PREVIEW
    def _preview_source_file(self) -> None:
        sp = self.src_path_var.get().strip()
        if not sp or not Path(sp).exists():
            messagebox.showwarning("Thiếu file", "Vui lòng chọn file nguồn trước.")
            return
        if Path(sp).suffix.lower() == ".pdf":
            self.current_preview_pdf = sp
            self.preview_page = 0
            self._render_preview()
            return

        sheet = self.sheet_var.get().strip() or None
        self._set_busy(True, "Đang xuất PDF tạm để xem thử dấu đỏ...")

        def _worker() -> None:
            try:
                fd, tmp = tempfile.mkstemp(prefix="vdm_prev_", suffix=".pdf")
                os.close(fd)
                tmp_p = Path(tmp)
                export_office_to_pdf(sp, tmp_p, sheet_name=sheet)
                self._temp_preview_files.append(tmp_p)
                self.root.after(0, lambda p=str(tmp_p): self._show_temp_preview(p))
            except Exception as exc:
                self.root.after(0, lambda m=str(exc): self._on_single_error(m))

        threading.Thread(target=_worker, daemon=True).start()

    def _show_temp_preview(self, pdf_path: str) -> None:
        self._set_busy(False, "Đang xem thử file nguồn (chưa chỉnh sửa).")
        self.current_preview_pdf = pdf_path
        self.preview_page = 0
        self._render_preview()

    def _change_preview_page(self, delta: int) -> None:
        if self.preview_total_pages <= 0:
            return
        np = max(0, min(self.preview_page + delta, self.preview_total_pages - 1))
        if np != self.preview_page:
            self.preview_page = np
            self._render_preview()

    def _change_zoom(self, delta: float) -> None:
        self.preview_zoom = max(0.35, min(2.5, round(self.preview_zoom + delta, 2)))
        self._render_preview()

    def _zoom_fit(self) -> None:
        self.preview_zoom = 0.8
        self._render_preview()

    def _render_preview(self) -> None:
        if not self.current_preview_pdf or not Path(self.current_preview_pdf).exists():
            return
        try:
            res = render_pdf_preview_png(
                self.current_preview_pdf,
                page_index=self.preview_page,
                zoom=self.preview_zoom,
                target_spec=self.target_spec,
                box_slots=self._collect_box_slots(),
                show_stamps=bool(self.show_stamps_var.get()),
                show_qr_seq=bool(self.show_qr_var.get()),
            )
            self.preview_total_pages = res["total_pages"]
            self.preview_page = res["page_index"]
            self.lbl_page.config(text=f"Trang {self.preview_page + 1}/{self.preview_total_pages}")

            b64 = base64.b64encode(res["png_bytes"]).decode("ascii")
            photo = tk.PhotoImage(data=b64)
            self._preview_photo = photo
            self.preview_canvas.delete("all")
            self.preview_canvas.create_image(12, 12, image=photo, anchor="nw")
            self.preview_canvas.configure(scrollregion=(0, 0, photo.width() + 24, photo.height() + 24))

            st = res["audit_status"]
            if st == "PASS":
                self.lbl_audit.config(text=f"✅ {res['audit_text']}", bg="#E8F5E9", fg=PASS_FG)
            elif st == "WARN":
                self.lbl_audit.config(text=f"⚠ {res['audit_text']}", bg="#FEF3C7", fg=WARN_FG)
            else:
                self.lbl_audit.config(text=f"ℹ {res['audit_text']}", bg="#E2E8F0", fg="#334155")
        except Exception as exc:
            self.lbl_audit.config(text=f"Lỗi render xem trước: {exc}", bg="#FEE2E2", fg=FAIL_FG)

    # ------------------------------------------------------------------ BATCH
    def _batch_add_files(self) -> None:
        files = filedialog.askopenfilenames(
            title="Chọn nhiều file cần chuẩn hóa",
            filetypes=[("Tài liệu hỗ trợ", "*.xlsx *.xlsm *.xls *.pdf *.docx *.doc"), ("Tất cả", "*.*")],
        )
        for f in files:
            if f not in self.batch_files:
                self.batch_files.append(f)
                self.tv_batch.insert("", "end", values=(f, "Chờ", ""))

    def _batch_add_folder(self) -> None:
        d = filedialog.askdirectory(title="Chọn thư mục chứa file")
        if not d:
            return
        for p in sorted(Path(d).iterdir()):
            if p.is_file() and p.suffix.lower() in (".xlsx", ".xlsm", ".xls", ".pdf", ".docx", ".doc"):
                ps = str(p)
                if ps not in self.batch_files:
                    self.batch_files.append(ps)
                    self.tv_batch.insert("", "end", values=(ps, "Chờ", ""))

    def _batch_remove_selected(self) -> None:
        for iid in self.tv_batch.selection():
            fp = self.tv_batch.item(iid, "values")[0]
            if fp in self.batch_files:
                self.batch_files.remove(fp)
            self.tv_batch.delete(iid)

    def _batch_clear(self) -> None:
        self.batch_files.clear()
        for iid in self.tv_batch.get_children():
            self.tv_batch.delete(iid)

    def _run_batch(self) -> None:
        if self._busy or not self.batch_files:
            return
        if not self.target_spec:
            messagebox.showwarning("Thiếu mẫu chuẩn", "Vui lòng chọn File Gốc chuẩn hoặc Loại đóng dấu ở Tab 1.")
            return
        items_ids = list(self.tv_batch.get_children())
        self.batch_prog["maximum"] = len(items_ids)
        self.batch_prog["value"] = 0
        spec = dict(self.target_spec)
        method = self.method_var.get()
        ref_path = self.ref_path_var.get().strip() if self.mode_var.get() == "ref" else None
        out_base = self.out_dir_var.get().strip() or str(OUTPUT_DIR)
        same_dir = bool(self.same_dir_var.get())
        slots = self._collect_box_slots()
        autofit = bool(self.autofit_cols_var.get())
        try:
            crop_top = float(self.crop_top_var.get().strip() or "0")
        except ValueError:
            crop_top = 0.0
        apply_pages = self.apply_pages_var.get() or "first"

        self._set_busy(True, f"Đang xử lý hàng loạt {len(items_ids)} file...")
        self.txt_batch_log.delete("1.0", "end")

        def _worker() -> None:
            ok_cnt = 0
            for idx, iid in enumerate(items_ids, start=1):
                fp = self.tv_batch.item(iid, "values")[0]
                ext = Path(fp).suffix.lower()
                out_dir = str(Path(fp).parent) if same_dir else out_base
                try:
                    use_m = method if (method == "A" and ext in (".xlsx", ".xlsm", ".xls")) else "B"
                    if use_m == "A":
                        res = fix_excel_and_export_pdf(fp, None, spec, ref_path, slots, out_dir, auto_fit_cols=autofit)
                        out_txt = res["pdf_path"]
                    else:
                        doc_code = str(spec.get("doc_code", "CUSTOM")).upper()
                        out_pdf = str(Path(out_dir) / f"{Path(fp).stem}_eSign_{doc_code}_PDF.pdf")
                        res = standardize_pdf_direct(fp, spec, slots, out_pdf, crop_top_pt=crop_top, apply_pages=apply_pages)
                        out_txt = res["pdf_path"]
                    ok_cnt += 1
                    self.root.after(0, lambda i=iid, v=fp, o=out_txt, n=idx: self._batch_row_update(i, v, "OK", o, n))
                except Exception as exc:
                    err = str(exc)
                    self.root.after(0, lambda i=iid, v=fp, o=err, n=idx: self._batch_row_update(i, v, "LỖI", o, n))
            self.root.after(0, lambda ok=ok_cnt, tot=len(items_ids): self._batch_done(ok, tot))

        threading.Thread(target=_worker, daemon=True).start()

    def _batch_row_update(self, iid: str, fp: str, st: str, detail: str, done_n: int) -> None:
        self.tv_batch.item(iid, values=(fp, st, detail))
        self.batch_prog["value"] = done_n
        self.txt_batch_log.insert("end", f"[{st}] {Path(fp).name} -> {detail}\n")
        self.txt_batch_log.see("end")

    def _batch_done(self, ok_cnt: int, total: int) -> None:
        self._set_busy(False, f"Batch hoàn tất: {ok_cnt}/{total} file thành công.")
        messagebox.showinfo("Hoàn tất Batch", f"Đã xử lý {ok_cnt}/{total} file thành công.")

    # ------------------------------------------------------------------ CATALOG MANAGER
    def _refresh_mgr_table(self) -> None:
        for iid in self.tv_mgr.get_children():
            self.tv_mgr.delete(iid)
        kw = self.mgr_search_var.get().strip().lower()
        for it in self.catalog_items:
            blob = f"{it.get('doc_code','')} {it.get('name_vn','')} {it.get('category','')}".lower()
            if kw and kw not in blob:
                continue
            self.tv_mgr.insert(
                "",
                "end",
                iid=it["doc_code"],
                values=(
                    it["doc_code"],
                    it["name_vn"],
                    it.get("category", ""),
                    f"{it.get('paper_size','')} {_orient_vn(it.get('orientation',''))}",
                    f"{it.get('scale_pct', 80)}%",
                    len(it.get("coords", [])),
                    it.get("template_file", ""),
                ),
            )

    def _on_mgr_select(self, _event: Any = None) -> None:
        sel = self.tv_mgr.selection()
        if not sel:
            return
        it = find_by_doc_code(sel[0], self.catalog_items)
        if not it:
            return
        self.m_code.set(it.get("doc_code", ""))
        self.m_name.set(it.get("name_vn", ""))
        self.m_cat.set(it.get("category", "Biểu mẫu phòng ban"))
        self.m_kind.set(it.get("file_kind", "excel"))
        self.m_paper.set(it.get("paper_size", "A4"))
        self.m_orient.set(it.get("orientation", "portrait"))
        self.m_scale.set(str(it.get("scale_pct", 80)))
        mg = it.get("margins", DEFAULT_MARGINS)
        self.m_margins.set(
            f"{mg.get('left',0.4)},{mg.get('right',0.2)},{mg.get('top',0.4)},{mg.get('bottom',0.4)},{mg.get('header',0.2)},{mg.get('footer',0.2)}"
        )
        self.m_row1h.set(str(it.get("row1_height", 90.6)))
        self.m_tpl.set(it.get("template_file", ""))
        self.txt_mgr_coords.delete("1.0", "end")
        self.txt_mgr_coords.insert("1.0", json.dumps(it.get("coords", []), ensure_ascii=False, indent=2))

    def _mgr_new(self) -> None:
        self.m_code.set("CUSTOM-001")
        self.m_name.set("Mẫu tùy chỉnh mới")
        self.m_cat.set("Biểu mẫu phòng ban")
        self.m_kind.set("excel")
        self.m_paper.set("A4")
        self.m_orient.set("portrait")
        self.m_scale.set("80")
        self.m_margins.set("0.4,0.2,0.4,0.4,0.2,0.2")
        self.m_row1h.set("90.6")
        self.m_tpl.set("EDP_ESIGN_E114-005_Form.xlsx")
        self.txt_mgr_coords.delete("1.0", "end")
        sample = [
            {"order_no": 0, "x": 462, "y": 768, "label": "Phụ trách\nCreator"},
            {"order_no": 1, "x": 405, "y": 768, "label": "Xác nhận\nCheck"},
        ]
        self.txt_mgr_coords.insert("1.0", json.dumps(sample, ensure_ascii=False, indent=2))

    def _mgr_save(self) -> None:
        try:
            code = self.m_code.get().strip().upper()
            name = self.m_name.get().strip()
            if not code or not name:
                raise ValueError("DocCode và Tên tiếng Việt không được để trống.")
            mp = [float(x.strip()) for x in self.m_margins.get().split(",")]
            if len(mp) != 6:
                raise ValueError("Lề phải đủ 6 số: left,right,top,bottom,header,footer")
            coords = json.loads(self.txt_mgr_coords.get("1.0", "end").strip() or "[]")
            if not isinstance(coords, list):
                raise ValueError("Tọa độ phải là JSON list.")

            old = find_by_doc_code(code, self.catalog_items) or {}
            item = dict(old)
            item.update(
                {
                    "doc_code": code,
                    "name_vn": name,
                    "category": self.m_cat.get(),
                    "file_kind": self.m_kind.get(),
                    "paper_size": self.m_paper.get(),
                    "orientation": self.m_orient.get(),
                    "scale_pct": int(self.m_scale.get().strip()),
                    "margins": {
                        "left": mp[0],
                        "right": mp[1],
                        "top": mp[2],
                        "bottom": mp[3],
                        "header": mp[4],
                        "footer": mp[5],
                    },
                    "row1_height": float(self.m_row1h.get().strip()),
                    "template_file": self.m_tpl.get().strip(),
                    "coords": coords,
                    "number_seal": len(coords),
                    "custom": old.get("custom", code.startswith("CUSTOM")),
                }
            )
            item.setdefault("seqno_xy", [35, 5])
            item.setdefault("autonomy_xy", [150, 5])
            item.setdefault("qr_xy", [0, 0])
            item.setdefault("qr_size", [30, 30])
            self.catalog_items = add_or_update_item(item)
            self._refresh_mgr_table()
            self._refresh_catalog_combo(select_code=code)
            messagebox.showinfo("Đã lưu", f"Đã lưu mẫu {code} vào esign_catalog.json.")
        except Exception as exc:
            messagebox.showerror("Lỗi lưu mẫu", str(exc))

    def _mgr_delete(self) -> None:
        code = self.m_code.get().strip().upper()
        if not code:
            return
        if not messagebox.askyesno("Xác nhận xóa", f"Xóa mẫu '{code}' khỏi danh mục cục bộ?"):
            return
        self.catalog_items = delete_item(code)
        self._refresh_mgr_table()
        self._refresh_catalog_combo()

    def _sync_sql_catalog(self) -> None:
        if self._busy:
            return
        self._set_busy(True, "Đang đồng bộ danh mục từ SQL Server imdb_vdm...")

        def _worker() -> None:
            try:
                items, msg = sync_from_sql()
                self.root.after(0, lambda it=items, m=msg: self._on_sync_done(it, m))
            except Exception as exc:
                self.root.after(0, lambda m=str(exc): self._on_single_error(f"Đồng bộ SQL thất bại: {m}"))

        threading.Thread(target=_worker, daemon=True).start()

    def _on_sync_done(self, items: list[dict[str, Any]], msg: str) -> None:
        self.catalog_items = items
        self._refresh_mgr_table()
        self._refresh_catalog_combo()
        self._set_busy(False, msg)
        messagebox.showinfo("Đồng bộ hoàn tất", msg)

    # ------------------------------------------------------------------ TAB 4 (REALIGN SIGNED PDF)
    def _build_tab_realign(self) -> None:
        pw = ttk.PanedWindow(self.tab_realign, orient="horizontal")
        pw.pack(fill="both", expand=True, padx=6, pady=6)

        left = ttk.Frame(pw, padding=6)
        pw.add(left, weight=1)

        info_lbl = tk.Label(
            left,
            text=(
                "Tự động dò ô ký, dấu tròn đỏ (r=18/20pt) & gạch chéo / trong PDF đã qua VDM eSign, "
                "dịch trực tiếp bằng vector (giữ nguyên font gốc, mã đơn & QR). KHÔNG ghi đè file gốc."
            ),
            bg="#E8EEF5",
            fg=NAVY,
            font=("Segoe UI", 8, "bold"),
            anchor="w",
            justify="left",
            wraplength=560,
            padx=8,
            pady=6,
        )
        info_lbl.pack(fill="x", pady=(0, 6))

        f_file = ttk.LabelFrame(left, text="① File PDF đã ký cần kiểm tra / căn dấu", padding=8)
        f_file.pack(fill="x", pady=4)
        rf = ttk.Frame(f_file, style="Card.TFrame")
        rf.pack(fill="x")
        ttk.Entry(rf, textvariable=self.ra_src_var).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(rf, text="Chọn PDF...", command=self._ra_browse_src).pack(side="left", padx=(0, 4))
        ttk.Button(rf, text="Phân tích", command=self._ra_inspect).pack(side="left")
        _make_help_btn(rf, "tab4_table").pack(side="right", padx=(4, 0))

        f_tbl = ttk.LabelFrame(left, text="② Danh sách dấu & gạch chéo phát hiện được", padding=6)
        f_tbl.pack(fill="both", expand=True, pady=4)
        self.tv_ra = ttk.Treeview(
            f_tbl,
            columns=("idx", "kind", "lbl", "cur", "box", "delta", "st"),
            show="headings",
            height=9,
        )
        for col, h, w, anc in (
            ("idx", "#", 32, "center"),
            ("kind", "Loại", 78, "w"),
            ("lbl", "Nội dung", 110, "w"),
            ("cur", "Tâm (x,y)", 88, "center"),
            ("box", "Ô đích", 100, "w"),
            ("delta", "Δx, Δy (pt)", 92, "center"),
            ("st", "TT", 68, "center"),
        ):
            self.tv_ra.heading(col, text=h)
            self.tv_ra.column(col, width=w, anchor=anc)
        self.tv_ra.tag_configure("OK", foreground=PASS_FG)
        self.tv_ra.tag_configure("DRIFT", foreground=WARN_FG)
        self.tv_ra.tag_configure("OVERFLOW", foreground=FAIL_FG)
        self.tv_ra.tag_configure("NO_BOX", foreground="#64748B")
        self.tv_ra.pack(fill="both", expand=True)
        self.tv_ra.bind("<<TreeviewSelect>>", self._ra_on_select)

        f_ov = ttk.LabelFrame(left, text="③ Chỉnh tay dòng đang chọn (tùy chọn)", padding=6)
        f_ov.pack(fill="x", pady=4)
        row_ov = ttk.Frame(f_ov, style="Card.TFrame")
        row_ov.pack(fill="x")
        ttk.Checkbutton(row_ov, text="Áp dụng dịch", variable=self.ra_enabled_var).pack(side="left", padx=(0, 8))
        ttk.Label(row_ov, text="Δx:").pack(side="left")
        ttk.Entry(row_ov, textvariable=self.ra_dx_var, width=8).pack(side="left", padx=(2, 8))
        ttk.Label(row_ov, text="Δy:").pack(side="left")
        ttk.Entry(row_ov, textvariable=self.ra_dy_var, width=8).pack(side="left", padx=(2, 8))
        ttk.Button(row_ov, text="Lưu chỉnh tay", command=self._ra_apply_override).pack(side="left", padx=(0, 4))
        ttk.Button(row_ov, text="Đặt lại tự động", command=self._ra_reset_overrides).pack(side="left")
        _make_help_btn(row_ov, "tab4_override").pack(side="right")

        f_opt = ttk.LabelFrame(left, text="④ Tùy chọn & Thực thi", padding=8)
        f_opt.pack(fill="x", pady=4)
        row_sl = ttk.Frame(f_opt, style="Card.TFrame")
        row_sl.pack(fill="x", pady=(0, 6))
        ttk.Checkbutton(
            row_sl,
            text="Giữ nguyên độ dài gạch chéo / gốc (bỏ chọn nếu muốn tự co gọn khi ô hẹp)",
            variable=self.ra_keep_slash_var,
        ).pack(side="left")
        _make_help_btn(row_sl, "tab4_slash").pack(side="right")
        ro = ttk.Frame(f_opt, style="Card.TFrame")
        ro.pack(fill="x")
        ttk.Label(ro, text="File xuất:").pack(side="left", padx=(0, 4))
        ttk.Entry(ro, textvariable=self.ra_out_var).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(ro, text="Đổi...", command=self._ra_browse_out).pack(side="left")

        ra_btns = ttk.Frame(f_opt, style="Card.TFrame")
        ra_btns.pack(fill="x", pady=(8, 0))
        ttk.Button(ra_btns, text="🚀 Xuất PDF đã căn dấu", style="Primary.TButton", command=self._ra_run).pack(side="left", padx=(0, 6))
        ttk.Button(ra_btns, text="📄 Mở PDF kết quả", command=lambda: _open_path(self.realign_last_out)).pack(side="left", padx=(0, 6))
        ttk.Button(ra_btns, text="📂 Mở thư mục", command=lambda: _open_path(str(Path(self.ra_out_var.get()).parent) if self.ra_out_var.get().strip() else str(OUTPUT_DIR))).pack(side="left")

        self.txt_ra_log = tk.Text(left, height=5, font=("Consolas", 8), bg="#F8FAFC", fg="#0F172A")
        self.txt_ra_log.pack(fill="x", pady=(4, 0))

        # Right pane: Preview
        right = tk.Frame(pw, bg=CARD_BG, highlightbackground="#CBD5E1", highlightthickness=1)
        pw.add(right, weight=2)
        rt = tk.Frame(right, bg="#EEF2F6", padx=8, pady=5)
        rt.pack(fill="x")
        tk.Checkbutton(rt, text="Hiện khung ô đích & mũi tên dịch", variable=self.ra_guides_var, bg="#EEF2F6", command=self._ra_render_preview).pack(side="left", padx=(0, 10))
        tk.Checkbutton(rt, text="Phóng to vùng khung ký", variable=self.ra_crop_hdr_var, bg="#EEF2F6", command=self._ra_render_preview).pack(side="left", padx=(0, 10))
        ttk.Button(rt, text="Xem file gốc", command=lambda: self._ra_render_preview(self.ra_src_var.get().strip())).pack(side="left", padx=(0, 4))
        ttk.Button(rt, text="Xem kết quả", command=lambda: self._ra_render_preview(self.realign_last_out)).pack(side="left")
        _make_help_btn(rt, "tab4_preview", bg="#EEF2F6").pack(side="right")

        self.lbl_ra_summary = tk.Label(
            right,
            text="Chưa chọn file PDF đã ký.",
            bg="#F1F5F9",
            fg="#334155",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=10,
            pady=4,
        )
        self.lbl_ra_summary.pack(fill="x")

        cf = tk.Frame(right, bg="#CBD5E1")
        cf.pack(fill="both", expand=True)
        self.ra_canvas = tk.Canvas(cf, bg="#64748B", highlightthickness=0)
        xs = ttk.Scrollbar(cf, orient="horizontal", command=self.ra_canvas.xview)
        ys = ttk.Scrollbar(cf, orient="vertical", command=self.ra_canvas.yview)
        self.ra_canvas.configure(xscrollcommand=xs.set, yscrollcommand=ys.set)
        ys.pack(side="right", fill="y")
        xs.pack(side="bottom", fill="x")
        self.ra_canvas.pack(side="left", fill="both", expand=True)

    def _ra_log(self, msg: str) -> None:
        self.txt_ra_log.insert("end", f"{msg}\n")
        self.txt_ra_log.see("end")
        self.status_var.set(msg)

    def _ra_browse_src(self) -> None:
        p = filedialog.askopenfilename(title="Chọn file PDF đã ký VDM eSign", filetypes=[("PDF", "*.pdf"), ("Tất cả", "*.*")])
        if not p:
            return
        self.ra_src_var.set(p)
        sp = Path(p)
        self.ra_out_var.set(str(sp.with_name(f"{sp.stem}_CanDau.pdf")))
        self.realign_overrides.clear()
        self.realign_last_out = ""
        self._ra_inspect()

    def _ra_browse_out(self) -> None:
        p = filedialog.asksaveasfilename(title="Lưu file PDF đã căn dấu", defaultextension=".pdf", filetypes=[("PDF", "*.pdf")])
        if p:
            self.ra_out_var.set(p)

    def _ra_inspect(self) -> None:
        sp = self.ra_src_var.get().strip()
        if not sp or not Path(sp).exists():
            messagebox.showwarning("Thiếu file", "Vui lòng chọn file PDF đã ký trước.")
            return
        try:
            info = inspect_signed_pdf(sp, page_index=0)
            self.realign_info = info
            self._ra_refresh_table()
            self._ra_render_preview(sp)
            if info.get("has_digital_sig"):
                self._ra_log("⚠ CẢNH BÁO: File có chữ ký số mã hóa (/Type /Sig). Chỉnh sửa sẽ làm mất hiệu lực chữ ký số.")
            self._ra_log(f"Phát hiện {len(info['boxes'])} ô ký, {len(info['elements'])} dấu/gạch chéo.")
        except Exception as exc:
            messagebox.showerror("Lỗi phân tích PDF", str(exc))

    def _ra_refresh_table(self) -> None:
        for iid in self.tv_ra.get_children():
            self.tv_ra.delete(iid)
        if not self.realign_info:
            return
        for el in self.realign_info["elements"]:
            idx = el["index"]
            ov = self.realign_overrides.get(idx, {})
            enabled = bool(ov.get("enabled", True))
            dx = float(ov.get("dx", el["dx"]))
            dy = float(ov.get("dy", el["dy"]))
            st_tag = el["status"]
            st_txt = el["status_vn"] if enabled else "BỎ QUA"
            self.tv_ra.insert(
                "",
                "end",
                iid=str(idx),
                values=(
                    idx,
                    el["kind_vn"],
                    el["text"][:20],
                    f"{el['cx']:.1f},{el['cy']:.1f}",
                    el["box_label"][:22],
                    f"{dx:+.2f}, {dy:+.2f}",
                    st_txt,
                ),
                tags=(st_tag,),
            )

    def _ra_on_select(self, _event: Any = None) -> None:
        sel = self.tv_ra.selection()
        if not sel or not self.realign_info:
            return
        idx = int(sel[0])
        self.ra_sel_idx = idx
        el = self.realign_info["elements"][idx]
        ov = self.realign_overrides.get(idx, {})
        self.ra_enabled_var.set(bool(ov.get("enabled", True)))
        self.ra_dx_var.set(f"{float(ov.get('dx', el['dx'])):.2f}")
        self.ra_dy_var.set(f"{float(ov.get('dy', el['dy'])):.2f}")

    def _ra_apply_override(self) -> None:
        if self.ra_sel_idx is None:
            return
        try:
            dx = float(self.ra_dx_var.get().strip() or "0")
            dy = float(self.ra_dy_var.get().strip() or "0")
        except ValueError:
            messagebox.showwarning("Sai định dạng", "Δx và Δy phải là số.")
            return
        self.realign_overrides[self.ra_sel_idx] = {
            "enabled": bool(self.ra_enabled_var.get()),
            "dx": dx,
            "dy": dy,
        }
        self._ra_refresh_table()

    def _ra_reset_overrides(self) -> None:
        self.realign_overrides.clear()
        self._ra_refresh_table()

    def _ra_run(self) -> None:
        sp = self.ra_src_var.get().strip()
        op = self.ra_out_var.get().strip()
        if not sp or not Path(sp).exists():
            messagebox.showwarning("Thiếu file", "Vui lòng chọn file PDF nguồn.")
            return
        if not op:
            p = Path(sp)
            op = str(p.with_name(f"{p.stem}_CanDau.pdf"))
            self.ra_out_var.set(op)
        try:
            res = realign_signed_pdf(
                src_pdf=sp,
                out_pdf=op,
                page_index=0,
                overrides=self.realign_overrides,
                keep_slash_length=bool(self.ra_keep_slash_var.get()),
            )
            self.realign_last_out = res["pdf_path"]
            for ln in res.get("log", []):
                self._ra_log(ln)
            for w in res.get("warnings", []):
                self._ra_log(f"⚠ {w}")
            self._ra_render_preview(self.realign_last_out, use_guides=False)
            warn_txt = ("\n\nLưu ý:\n- " + "\n- ".join(res["warnings"])) if res.get("warnings") else ""
            messagebox.showinfo("Hoàn tất", f"Đã căn dấu thành công!\n\nFile: {self.realign_last_out}{warn_txt}")
        except Exception as exc:
            self._ra_log(f"✗ LỖI: {exc}")
            messagebox.showerror("Lỗi căn dấu", str(exc))

    def _ra_render_preview(self, pdf_path: str | None = None, use_guides: bool | None = None) -> None:
        target = pdf_path if pdf_path else self.ra_src_var.get().strip()
        if not target or not Path(target).exists():
            return
        try:
            show_g = bool(self.ra_guides_var.get()) if use_guides is None else use_guides
            crop_h = bool(self.ra_crop_hdr_var.get())
            info = inspect_signed_pdf(target, page_index=0)
            res = render_realign_preview(
                target,
                info=info,
                page_index=0,
                zoom=2.4 if crop_h else 0.9,
                crop_header=crop_h,
                show_guides=show_g,
            )
            b64 = base64.b64encode(res["png_bytes"]).decode("ascii")
            photo = tk.PhotoImage(data=b64)
            self.realign_photo = photo
            self.ra_canvas.delete("all")
            self.ra_canvas.create_image(12, 12, image=photo, anchor="nw")
            self.ra_canvas.configure(scrollregion=(0, 0, photo.width() + 24, photo.height() + 24))
            bg_c = "#E8F5E9" if "Cần căn chỉnh: 0" in res["summary"] else "#FEF3C7"
            fg_c = PASS_FG if "Cần căn chỉnh: 0" in res["summary"] else WARN_FG
            self.lbl_ra_summary.config(text=res["summary"], bg=bg_c, fg=fg_c)
        except Exception as exc:
            self.lbl_ra_summary.config(text=f"Lỗi render: {exc}", bg="#FEE2E2", fg=FAIL_FG)

    def _on_close(self) -> None:
        for tp in self._temp_preview_files:
            try:
                if tp.exists():
                    tp.unlink()
            except Exception:
                pass
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    ESignStandardizerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
