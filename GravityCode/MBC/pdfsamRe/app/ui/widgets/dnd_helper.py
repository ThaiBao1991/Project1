"""Optional Drag-and-Drop (tkinterdnd2) wrapper with safe fallback and single Tk root."""

from __future__ import annotations

from typing import Callable

import customtkinter as ctk

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD  # type: ignore

    _HAS_DND = True
except Exception:
    DND_FILES = None
    TkinterDnD = None
    _HAS_DND = False


class RootWindowBase(ctk.CTk):
    """CTk root window base class that initializes TkinterDnD safely without spawning a ghost root."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.dnd_ready = False
        if _HAS_DND and TkinterDnD is not None:
            try:
                self.TkdndVersion = TkinterDnD._require(self)
                self.dnd_ready = True
            except Exception:
                self.dnd_ready = False


def create_root_window() -> ctk.CTk:
    """Create a main CTk root window instance with optional drag-and-drop support."""
    return RootWindowBase()


def enable_file_drop(widget, callback: Callable[[list[str]], None]) -> bool:
    """Register file drop handler on a widget if TkinterDnD is active."""
    if not _HAS_DND or DND_FILES is None:
        return False
    try:
        top = widget.winfo_toplevel()
        if not getattr(top, "dnd_ready", False):
            return False
        if not hasattr(widget, "drop_target_register"):
            from tkinterdnd2 import DnDWrapper  # type: ignore

            for meth in ("drop_target_register", "dnd_bind"):
                if not hasattr(widget, meth) and hasattr(DnDWrapper, meth):
                    setattr(widget, meth, getattr(DnDWrapper, meth).__get__(widget, type(widget)))

        widget.drop_target_register(DND_FILES)

        def _on_drop(event):
            raw = getattr(event, "data", "")
            if not raw:
                return
            try:
                paths = [str(p) for p in widget.tk.splitlist(raw) if str(p).strip()]
            except Exception:
                paths = [raw]
            if paths:
                callback(paths)

        widget.dnd_bind("<<Drop>>", _on_drop)
        return True
    except Exception:
        return False
