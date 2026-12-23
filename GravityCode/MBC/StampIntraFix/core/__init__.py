# -*- coding: utf-8 -*-
"""VDM eSign Form & PDF Standardizer - Core package."""

from pathlib import Path

APP_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = APP_ROOT / "config"
TEMPLATES_DIR = APP_ROOT / "templates"
OUTPUT_DIR = APP_ROOT / "Output"
REFERENCE_DIR = APP_ROOT / "reference"
CATALOG_PATH = CONFIG_DIR / "esign_catalog.json"

# PDF page sizes in points (1 inch = 72 pt)
PAPER_SIZES_PT = {
    "A4": (595.28, 841.89),
    "A3": (841.89, 1190.55),
}

# Paper sizes in inches
PAPER_SIZES_IN = {
    "A4": (8.2677, 11.6929),
    "A3": (11.6929, 16.5354),
}

# Excel xlPaperSize constants
XL_PAPER_SIZE = {
    "A4": 9,
    "A3": 8,
}

# Excel xlPageOrientation constants
XL_ORIENTATION = {
    "portrait": 1,
    "landscape": 2,
}

# Default 8 signature box labels (OrderNo 0 = rightmost Creator -> 7 = leftmost President)
DEFAULT_E114_LABELS = {
    0: "Phụ trách\nCreator",
    1: "Tổ trưởng\nG.Leader",
    2: "Trưởng phòng\nManager",
    3: "Giám đốc\nG.Manager",
    4: "TLGĐ Nhà máy\nAssist.Fact.Mgr",
    5: "GĐNM\nFact.Manager",
    6: "Phó TGĐ\nVice President",
    7: "Tổng giám đốc\nPresident",
}

DEFAULT_MARGINS = {
    "left": 0.4,
    "right": 0.2,
    "top": 0.4,
    "bottom": 0.4,
    "header": 0.2,
    "footer": 0.2,
}

STAMP_RADIUS_PT = 18.0
FONT_ARIAL_BOLD = r"C:\Windows\Fonts\arialbd.ttf"
FONT_ARIAL_REG = r"C:\Windows\Fonts\arial.ttf"


def get_page_size_pt(paper_size: str, orientation: str) -> tuple[float, float]:
    """Return (width_pt, height_pt) for given paper size and orientation."""
    ps = (paper_size or "A4").upper()
    if ps not in PAPER_SIZES_PT:
        ps = "A4"
    w, h = PAPER_SIZES_PT[ps]
    if (orientation or "portrait").lower() == "landscape":
        return (max(w, h), min(w, h))
    return (min(w, h), max(w, h))


def get_page_size_in(paper_size: str, orientation: str) -> tuple[float, float]:
    """Return (width_in, height_in) for given paper size and orientation."""
    ps = (paper_size or "A4").upper()
    if ps not in PAPER_SIZES_IN:
        ps = "A4"
    w, h = PAPER_SIZES_IN[ps]
    if (orientation or "portrait").lower() == "landscape":
        return (max(w, h), min(w, h))
    return (min(w, h), max(w, h))


def col_index_to_letter(col_idx: int) -> str:
    """Convert 1-based column index to Excel column letter (1 -> A, 27 -> AA)."""
    res = ""
    n = int(col_idx)
    while n > 0:
        n, rem = divmod(n - 1, 26)
        res = chr(65 + rem) + res
    return res or "A"
