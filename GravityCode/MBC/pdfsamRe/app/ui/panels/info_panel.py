"""About / Info panel (bilingual VI / EN)."""

from __future__ import annotations

import customtkinter as ctk
import pymupdf

from app import APP_NAME, APP_VERSION
from app.ui.panels.base_panel import BasePanel


class InfoPanel(BasePanel):
    module_key = "info"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.box = ctk.CTkTextbox(self, wrap="word", font=("Segoe UI", 13), corner_radius=8)
        self.box.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)
        self.refresh_i18n()

    def refresh_i18n(self) -> None:
        text = self.i18n.t(
            "info.body",
            app=APP_NAME,
            ver=APP_VERSION,
            pymupdf_ver=getattr(pymupdf, "__version__", "installed"),
            ctk_ver=ctk.__version__,
        )
        self.box.configure(state="normal")
        self.box.delete("1.0", "end")
        self.box.insert("1.0", text)
        self.box.configure(state="disabled")
