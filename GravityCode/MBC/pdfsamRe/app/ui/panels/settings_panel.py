"""Settings panel."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk

from app.ui.panels.base_panel import BasePanel
from app.ui.widgets.path_picker import PathPickerFrame


class SettingsPanel(BasePanel):
    module_key = "settings"

    def __init__(self, master, app_shell) -> None:
        super().__init__(master, app_shell)
        self.grid_columnconfigure(0, weight=1)

        card = ctk.CTkFrame(self, corner_radius=8)
        card.grid(row=0, column=0, sticky="ew", padx=12, pady=12)
        card.grid_columnconfigure(1, weight=1)

        self.lang_var = tk.StringVar(value=self.config_mgr.get("language", "vi"))
        self.theme_var = tk.StringVar(value=self.config_mgr.get("theme", "dark"))
        self.workers_var = tk.StringVar(value=str(self.config_mgr.get("thumb_workers", 3)))
        self.log_level_var = tk.StringVar(value=self.config_mgr.get("log_level", "INFO"))
        self.sound_var = tk.BooleanVar(value=bool(self.config_mgr.get("play_sound", True)))
        self.overwrite_confirm_var = tk.BooleanVar(value=bool(self.config_mgr.get("ask_overwrite_confirm", True)))

        self.lbl_lang = ctk.CTkLabel(card, text=self.i18n.t("set.language"))
        self.lbl_lang.grid(row=0, column=0, sticky="w", padx=14, pady=(14, 6))
        ctk.CTkOptionMenu(card, values=["vi", "en"], variable=self.lang_var, width=140).grid(
            row=0, column=1, sticky="w", padx=8, pady=(14, 6)
        )

        self.lbl_theme = ctk.CTkLabel(card, text=self.i18n.t("set.theme"))
        self.lbl_theme.grid(row=1, column=0, sticky="w", padx=14, pady=6)
        ctk.CTkOptionMenu(card, values=["dark", "light", "system"], variable=self.theme_var, width=140).grid(
            row=1, column=1, sticky="w", padx=8, pady=6
        )

        self.lbl_workers = ctk.CTkLabel(card, text=self.i18n.t("set.thumb_workers"))
        self.lbl_workers.grid(row=2, column=0, sticky="w", padx=14, pady=6)
        ctk.CTkOptionMenu(card, values=["1", "2", "3", "4", "6", "8"], variable=self.workers_var, width=140).grid(
            row=2, column=1, sticky="w", padx=8, pady=6
        )

        self.lbl_log = ctk.CTkLabel(card, text=self.i18n.t("set.log_level"))
        self.lbl_log.grid(row=3, column=0, sticky="w", padx=14, pady=6)
        ctk.CTkOptionMenu(card, values=["DEBUG", "INFO", "WARN", "ERROR"], variable=self.log_level_var, width=140).grid(
            row=3, column=1, sticky="w", padx=8, pady=6
        )

        self.dir_picker = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key="global",
            mode="folder", dir_kind="output", label_key="set.default_dir",
        )
        self.dir_picker.set_path(self.config_mgr.get("global_last_dir", ""))
        self.dir_picker.grid(row=4, column=0, columnspan=2, sticky="ew", padx=14, pady=6)

        self.env_picker = PathPickerFrame(
            card, config=self.config_mgr, i18n=self.i18n, module_key="global",
            mode="file_open", dir_kind="input", label_key="set.default_env",
            filetypes=[("Profile (JSON / XML)", "*.json *.xml"), ("All Files", "*.*")],
        )
        self.env_picker.set_path(self.config_mgr.get("default_environment", ""))
        self.env_picker.grid(row=5, column=0, columnspan=2, sticky="ew", padx=14, pady=6)

        self.chk_sound = ctk.CTkCheckBox(card, text=self.i18n.t("set.play_sound"), variable=self.sound_var)
        self.chk_sound.grid(row=6, column=0, columnspan=2, sticky="w", padx=14, pady=6)

        self.chk_ow = ctk.CTkCheckBox(card, text=self.i18n.t("set.ask_overwrite"), variable=self.overwrite_confirm_var)
        self.chk_ow.grid(row=7, column=0, columnspan=2, sticky="w", padx=14, pady=6)

        btn_row = ctk.CTkFrame(card, fg_color="transparent")
        btn_row.grid(row=8, column=0, columnspan=2, sticky="ew", padx=14, pady=(12, 14))
        self.btn_clear_recent = ctk.CTkButton(
            btn_row,
            text=self.i18n.t("set.clear_recent"),
            width=190,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            command=self._clear_recent,
        )
        self.btn_clear_recent.pack(side="left", padx=(0, 8))
        self.btn_open_cfg = ctk.CTkButton(
            btn_row,
            text=self.i18n.t("set.open_config"),
            width=180,
            fg_color=("gray80", "gray27"),
            text_color=("gray10", "gray95"),
            command=self._open_config_dir,
        )
        self.btn_open_cfg.pack(side="left")
        self.btn_save = ctk.CTkButton(
            btn_row, text=self.i18n.t("set.save"), width=140, height=34, font=("Segoe UI", 13, "bold"), command=self._save
        )
        self.btn_save.pack(side="right")

    def _open_config_dir(self) -> None:
        cfg_dir = self.config_mgr.path.parent
        cfg_dir.mkdir(parents=True, exist_ok=True)
        os.startfile(str(cfg_dir))

    def _clear_recent(self) -> None:
        self.config_mgr.clear_recent_folders()
        self.app.log("INFO", "Recent folders history cleared.")

    def _save(self) -> None:
        lang = self.lang_var.get()
        theme = self.theme_var.get()
        workers = int(self.workers_var.get() or 3)
        self.config_mgr.set("language", lang, auto_save=False)
        self.config_mgr.set("theme", theme, auto_save=False)
        self.config_mgr.set("thumb_workers", workers, auto_save=False)
        self.config_mgr.set("log_level", self.log_level_var.get(), auto_save=False)
        self.config_mgr.set("global_last_dir", self.dir_picker.path_var.get().strip(), auto_save=False)
        self.config_mgr.set("default_environment", self.env_picker.path_var.get().strip(), auto_save=False)
        self.config_mgr.set("play_sound", bool(self.sound_var.get()), auto_save=False)
        self.config_mgr.set("ask_overwrite_confirm", bool(self.overwrite_confirm_var.get()), auto_save=True)

        self.app.apply_theme(theme)
        self.app.update_thumb_workers(workers)
        self.i18n.set_language(lang)
        messagebox.showinfo(self.i18n.t("common.success"), self.i18n.t("set.saved"))

    def sync_from_config(self) -> None:
        self.lang_var.set(self.config_mgr.get("language", "vi"))
        self.theme_var.set(self.config_mgr.get("theme", "dark"))

    def refresh_i18n(self) -> None:
        self.lbl_lang.configure(text=self.i18n.t("set.language"))
        self.lbl_theme.configure(text=self.i18n.t("set.theme"))
        self.lbl_workers.configure(text=self.i18n.t("set.thumb_workers"))
        self.lbl_log.configure(text=self.i18n.t("set.log_level"))
        self.chk_sound.configure(text=self.i18n.t("set.play_sound"))
        self.chk_ow.configure(text=self.i18n.t("set.ask_overwrite"))
        self.btn_clear_recent.configure(text=self.i18n.t("set.clear_recent"))
        self.btn_open_cfg.configure(text=self.i18n.t("set.open_config"))
        self.btn_save.configure(text=self.i18n.t("set.save"))
        self.dir_picker.refresh_i18n()
        self.env_picker.refresh_i18n()
        self.lang_var.set(self.i18n.lang)
