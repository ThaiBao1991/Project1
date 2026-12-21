#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TikTok Download Manager — Unified Application Launcher
- Mặc định mở giao diện Desktop GUI (CustomTkinter)
- Truyền `--cli` (hoặc chạy trên môi trường không có màn hình) sẽ chuyển sang Menu CLI
"""
import os
import sys
from pathlib import Path

_SRC_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SRC_DIR.parent
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))
if str(_PROJECT_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT / "tools"))


def main():
    if "--cli" in sys.argv:
        sys.argv = [a for a in sys.argv if a != "--cli"]
        from main import main as cli_main
        cli_main()
        return

    # Nếu truyền đối số CLI trực tiếp (vd: --mode download-failed), chạy thẳng CLI
    if len(sys.argv) > 1:
        from main import main as cli_main
        cli_main()
        return

    try:
        import tkinter as tk
        root = tk.Tk()
        root.destroy()
        from gui_manager import launch_gui
        launch_gui()
    except Exception:
        from main import main as cli_main
        sys.argv = [sys.argv[0]]
        cli_main()


if __name__ == "__main__":
    main()
