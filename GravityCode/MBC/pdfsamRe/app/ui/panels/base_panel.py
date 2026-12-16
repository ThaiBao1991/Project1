"""BasePanel shared by all 12 PDFsam Py screens."""

from __future__ import annotations

import os
from tkinter import messagebox
from typing import Any, Callable

import customtkinter as ctk

from app.core.worker import TaskContext


class BasePanel(ctk.CTkFrame):
    """Common base class providing state persistence, job profiles, overwrite checks, and task launch."""

    module_key: str = "base"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, fg_color="transparent")
        self.app = app_shell
        self.config_mgr = app_shell.config_mgr
        self.i18n = app_shell.i18n

    def confirm_overwrite(self, target_paths: list[str], overwrite: bool) -> bool:
        """Ask confirmation if overwrite is enabled, setting is on, and any target file exists."""
        if not overwrite or not self.config_mgr.get("ask_overwrite_confirm", True):
            return True
        existing = [p for p in target_paths if p and os.path.exists(p)]
        if not existing:
            return True
        preview = "\n".join(existing[:6])
        if len(existing) > 6:
            preview += f"\n... (+{len(existing) - 6})"
        return messagebox.askyesno(
            self.i18n.t("common.confirm_overwrite_title"),
            self.i18n.t("common.confirm_overwrite_msg", files=preview),
        )

    def confirm_overwrite_dir(self, folder: str, overwrite: bool) -> bool:
        """Ask confirmation when batch-exporting to a folder that already contains PDFs."""
        if not overwrite or not self.config_mgr.get("ask_overwrite_confirm", True):
            return True
        if not folder or not os.path.isdir(folder):
            return True
        has_pdf = any(fn.lower().endswith(".pdf") for fn in os.listdir(folder))
        if not has_pdf:
            return True
        return messagebox.askyesno(
            self.i18n.t("common.confirm_overwrite_title"),
            self.i18n.t("common.confirm_overwrite_dir_msg", folder=folder),
        )

    def run_task(
        self,
        task_fn: Callable[[TaskContext], Any],
        on_done: Callable[[Any], None] | None = None,
    ) -> None:
        self.app.run_background_task(task_fn, on_done=on_done)

    def load_saved_options(self) -> None:
        opts = self.config_mgr.get_module_options(self.module_key)
        if opts:
            try:
                self.set_state(opts)
            except Exception:
                pass

    def save_options(self) -> None:
        try:
            self.config_mgr.set_module_options(self.module_key, self.get_state(), auto_save=False)
        except Exception:
            pass

    def get_state(self) -> dict[str, Any]:
        return {}

    def set_state(self, data: dict[str, Any]) -> None:
        pass

    def export_job_profile(self) -> dict[str, Any]:
        return self.get_state()

    def import_job_profile(self, data: dict[str, Any]) -> None:
        self.set_state(data)

    def set_thumb_workers(self, workers: int) -> None:
        pass

    def sync_from_config(self) -> None:
        pass

    def apply_theme(self) -> None:
        pass

    def refresh_i18n(self) -> None:
        pass

    def shutdown(self) -> None:
        pass
