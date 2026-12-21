"""MakingMovie Studio — CustomTkinter Desktop Studio (Catppuccin Mocha, Python 3.14 / Tcl 9.0 safe)."""

from __future__ import annotations

import os
import queue
import subprocess
import sys
import threading
import time
from collections import defaultdict, deque
from pathlib import Path
from typing import Any, Callable

if sys.platform == "win32":
    for _stream_name in ("stdout", "stderr"):
        _stream = getattr(sys, _stream_name, None)
        if _stream is not None and hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
from mywork_shared import (
    SmartAIRouter,
    UIQueueDispatcher,
    bind_clean_exit,
    sanitize_geometry,
)
from mywork_shared.media_waterfall import GODOT_BIN

from making_movie import (
    DEFAULT_DATA_ROOT,
    audio_engine,
    backup_manager,
    flow_account_ledger,
    flow_browser_bridge,
    flow_browser_launcher,
    flow_studio_bridge,
    i18n,
    presets,
    quota_bridge,
    ref_analyzer,
    render_pipeline,
    secrets_store,
    story_engine,
    subtitle_engine,
    video_motion_router,
    visual_qa_gate,
)
from making_movie.ai_media_clients import ZeroKeyMediaClient
from making_movie.flow_account_ledger import (
    BatchShotPlanner,
    FlowAccountLedger,
    FlowAccountTier,
    FlowPoolPolicy,
)
from making_movie.models import (
    BgmMood,
    DialoguePromptMode,
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    RefAnalysisResult,
    ResolutionProfile,
    ShotSpec,
    StoryMemory,
    SubtitleStyleName,
    VoiceAgeGroup,
    VoiceGender,
    VoiceRegion,
    WorldBible,
    episode_dir,
    project_dir,
    read_json,
)
from making_movie.shot_director import ShotDirector

# Catppuccin Mocha palette
THEME: dict[str, str] = {
    "base": "#1e1e2e",
    "mantle": "#181825",
    "crust": "#11111b",
    "surface": "#313244",
    "surface1": "#45475a",
    "text": "#cdd6f4",
    "subtext": "#a6adc8",
    "accent": "#89b4fa",
    "green": "#a6e3a1",
    "red": "#f38ba8",
    "yellow": "#f9e2af",
}

TAB_NAMES: tuple[str, ...] = (
    "1. Project & Ref",
    "2. Story & Bible",
    "3. Quota & Flow",
    "4. Visual & VFX",
    "5. Audio & Subtitles",
    "6. Render & Marathon",
)

APP_TITLE: str = "MakingMovie Studio — Hybrid Quota & 0-Quota Series Pipeline"
APP_GEOMETRY: str = sanitize_geometry("1280x800")

_VFX_OPTIONS: tuple[str, ...] = (
    "embers",
    "spirit_mist",
    "night_rain",
    "lightning",
    "sword_aura",
    "petals_bokeh",
    "camera_shake",
)


def _parse_positive_int(raw: str, default: int, minimum: int = 1) -> int:
    text = str(raw or "").strip()
    if not text:
        return max(minimum, int(default))
    try:
        val = int(text)
    except ValueError:
        return max(minimum, int(default))
    return max(minimum, val)


class MakingMovieStudioApp:
    """CustomTkinter desktop interface for MakingMovie Studio.

    Instantiating this class creates the Tk/CTk window; importing the module does not.
    """

    def __init__(
        self,
        root: ctk.CTk | None = None,
        *,
        initial_lang: str | None = None,
        data_root: str | Path | None = None,
    ) -> None:
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        resolved_data_root = (
            str(data_root).strip()
            if data_root is not None and str(data_root).strip()
            else DEFAULT_DATA_ROOT
        )
        self.current_lang: str = (
            i18n.normalize_language(initial_lang)
            if initial_lang is not None
            else i18n.load_ui_language(resolved_data_root)
        )
        self._i18n_bindings: list[tuple[Any, str, str, dict[str, Any]]] = []
        self._segmented_i18n: list[tuple[Any, dict[str, str]]] = []
        self._option_canonical_maps: dict[str, dict[str, str]] = {}
        self._portrait_counts: tuple[int, int] | None = None
        self._godot_ok: bool = Path(GODOT_BIN).exists()

        self.root = root if root is not None else ctk.CTk()
        self.root.title(i18n.t("app.title", self.current_lang))
        self.geometry_str = sanitize_geometry(APP_GEOMETRY)
        self.root.geometry(self.geometry_str)
        self.root.minsize(1040, 680)
        self.root.configure(fg_color=THEME["base"])

        self.dispatcher = UIQueueDispatcher(self.root, poll_ms=80, max_per_tick=40)
        self.log_queue: queue.SimpleQueue[str] = queue.SimpleQueue()
        self.dispatcher.start()
        bind_clean_exit(self.root, dispatcher=self.dispatcher, exit_process=False)
        self.root.bind(
            "<Destroy>",
            lambda e: self._stop_bridge_and_cdp() if e.widget is self.root else None,
            add="+",
        )

        self._busy_lock = threading.Lock()
        self._is_busy = False
        self._cdp_slot_driver: Any | None = None

        # Active state
        self.active_config: ProjectConfig | None = None
        self.active_bible: WorldBible | None = None
        self.active_memory: StoryMemory | None = None
        self.active_plans: list[EpisodePlan] = []
        self.last_ref_analysis: RefAnalysisResult | None = None
        self._portrait_ctk_images: list[ctk.CTkImage] = []
        self._contact_sheet_ctk_image: ctk.CTkImage | None = None
        self._contact_sheet_loaded: bool = False
        self._loaded_masked_secrets: dict[str, Any] = {}

        # Shared Tk variables (created after root exists)
        self.var_ui_lang = ctk.StringVar(value=self.current_lang.upper())
        self.var_slug = ctk.StringVar(value="pilot_huyenhuyen")
        self.var_title = ctk.StringVar(value="Thanh Vân Thiên Kiếp")
        self.var_data_root = ctk.StringVar(value=resolved_data_root)
        self.var_genre = ctk.StringVar(value="xianxia_3d_cg")
        self.var_ref_path = ctk.StringVar(value="")
        self.var_custom_preset_id = ctk.StringVar(value="custom_ref_style")
        self.var_video_type = ctk.StringVar(value="xianxia_3d_cg")
        self.var_script_style_path = ctk.StringVar(value="")
        self.var_allow_aspect_override = ctk.BooleanVar(value=False)

        self.var_story_mode = ctk.StringVar(value="Idea")
        self.var_story_file = ctk.StringVar(value="")
        self.var_episodes_count = ctk.StringVar(value="2")
        self.var_scenes_count = ctk.StringVar(value="12")
        self.var_target_runtime = ctk.StringVar(value="150")
        self.var_workflow_stage = ctk.StringVar(value="pass4_locked")

        self.var_quota_mode = ctk.StringVar(value=QuotaMode.ZERO_QUOTA.value)
        self.var_flow_episode = ctk.StringVar(value="1")
        self.var_flow_all_tiers = ctk.BooleanVar(value=False)

        self.var_secret_gemini = ctk.StringVar(value="")
        self.var_secret_hf = ctk.StringVar(value="")
        self.var_secret_cf_account = ctk.StringVar(value="")
        self.var_secret_cf_token = ctk.StringVar(value="")
        self.var_secret_pexels = ctk.StringVar(value="")
        self.var_chrome_port = ctk.StringVar(value=str(secrets_store.DEFAULT_CHROME_DEBUG_PORT))
        self.var_chrome_profile = ctk.StringVar(value="")
        self.var_secrets_status = ctk.StringVar(
            value=i18n.t("tab3.secrets_checking", self.current_lang)
        )
        self.var_port_status = ctk.StringVar(
            value=i18n.t("tab3.port_unknown", self.current_lang)
        )
        self.var_flow_slot = ctk.StringVar(value="slot_1")
        self.var_flow_bridge_port = ctk.StringVar(value=str(flow_studio_bridge.DEFAULT_FLOW_PORT))
        self.var_flow_browser = ctk.StringVar(value="msedge")
        self.var_flow_model = ctk.StringVar(value="omni_flash")
        self.var_flow_pool_policy = ctk.StringVar(value=FlowPoolPolicy.ULTRA_PRIORITY.value)
        self.var_allow_watermarked_free = ctk.BooleanVar(value=False)
        self.var_watermark_warning = ctk.StringVar(
            value=i18n.t("tab3.watermark_clean", self.current_lang)
        )
        self.var_acct_authuser = ctk.StringVar(value="0")
        self.var_acct_tier = ctk.StringVar(value=FlowAccountTier.ULTRA.value)
        self.var_acct_credits = ctk.StringVar(value="25023")
        self.var_acct_label = ctk.StringVar(value="Main Ultra")
        self.var_ledger_summary = ctk.StringVar(
            value=i18n.t("tab3.ledger_idle", self.current_lang)
        )
        self.var_flow_bridge_status = ctk.StringVar(
            value=i18n.t(
                "tab3.bridge_stopped",
                self.current_lang,
                port=flow_studio_bridge.DEFAULT_FLOW_PORT,
            )
        )
        self.var_flow_token_masked = ctk.StringVar(
            value=i18n.t("tab3.token_auto", self.current_lang)
        )
        self.var_edge_detect_status = ctk.StringVar(
            value=i18n.t("tab3.edge_idle", self.current_lang)
        )

        self.var_camera_style = ctk.StringVar(value="dynamic_parallax")
        self.var_use_godot = ctk.BooleanVar(value=False)
        self.var_reroll_ep = ctk.StringVar(value="1")
        self.var_reroll_scene = ctk.StringVar(value="scene_001")
        self.var_retake_shot = ctk.StringVar(value="scene_001_shot_01")
        self.var_defect_reason = ctk.StringVar(value="anatomy_hands")
        self.var_delta_mode = ctk.StringVar(value="0")
        self.var_delta_ms = ctk.StringVar(value="0")
        self.var_corrective_prompt = ctk.StringVar(value="")
        self.vfx_vars: dict[str, ctk.BooleanVar] = {
            name: ctk.BooleanVar(value=name in {"embers", "spirit_mist", "sword_aura"})
            for name in _VFX_OPTIONS
        }

        self.var_bgm_mood = ctk.StringVar(value=BgmMood.XIANXIA_EPIC.value)
        self.var_bgm_override = ctk.StringVar(value="")
        self.var_sub_style = ctk.StringVar(value=SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value)
        self.var_burn_subs = ctk.BooleanVar(value=True)
        self.var_preview_role = ctk.StringVar(value="Narrator")
        self.var_voice_region = ctk.StringVar(value=VoiceRegion.BAC.value)
        self.var_voice_gender = ctk.StringVar(value=VoiceGender.MALE.value)
        self.var_voice_age = ctk.StringVar(value=VoiceAgeGroup.ADULT.value)
        self.var_voice_preset = ctk.StringVar(value="bac_nam_trung_nien")
        self.var_include_npc_voices = ctk.BooleanVar(value=True)
        self.var_preserve_raw_flow_audio = ctk.BooleanVar(value=True)
        self.var_dialogue_prompt_mode = ctk.StringVar(value=DialoguePromptMode.CLOSEUP_ONLY.value)

        self.var_resolution = ctk.StringVar(value=ResolutionProfile.P720_30.value)
        self.var_pause_at_keyframes = ctk.BooleanVar(value=False)
        self.var_offline_4gb = ctk.BooleanVar(value=False)
        self.var_offline_tts = ctk.BooleanVar(value=False)
        self.var_legacy_depth3d = ctk.BooleanVar(value=False)
        self.var_render_ep = ctk.StringVar(value="1")
        self.var_marathon_eps = ctk.StringVar(value="1 2")
        self.var_pilot_scenes = ctk.StringVar(value="12")
        self.var_batch_plan_summary = ctk.StringVar(
            value=i18n.t("tab6.batch_plan_idle", self.current_lang)
        )
        self.var_status = ctk.StringVar(
            value=i18n.t("header.status_ready", self.current_lang)
        )

        self._build_layout()
        self._load_secrets_into_ui()
        self._update_watermark_warning_banner()
        self._refresh_voice_preset_menu()

    def _bind_i18n(
        self,
        widget: Any,
        prop_name: str,
        i18n_key: str,
        **fmt_kwargs: Any,
    ) -> Any:
        self._i18n_bindings.append((widget, prop_name, i18n_key, dict(fmt_kwargs)))
        return widget

    def _bind_segmented_i18n(
        self,
        seg_btn: Any,
        key_map: dict[str, str],
    ) -> Any:
        mapping = dict(key_map)
        self._segmented_i18n.append((seg_btn, mapping))
        self._apply_segmented_labels(seg_btn, mapping, self.current_lang)
        return seg_btn

    @staticmethod
    def _apply_segmented_labels(
        seg_btn: Any,
        key_map: dict[str, str],
        lang: str,
    ) -> None:
        buttons = getattr(seg_btn, "_buttons_dict", None)
        if not isinstance(buttons, dict):
            return
        for canonical_key, i18n_key in key_map.items():
            btn = buttons.get(canonical_key)
            if btn is not None:
                try:
                    btn.configure(text=i18n.t(i18n_key, lang))
                except Exception:
                    pass

    def _decode_option_value(self, raw: str, mapping_name: str = "") -> str:
        val = str(raw or "").strip()
        if mapping_name and mapping_name in self._option_canonical_maps:
            return self._option_canonical_maps[mapping_name].get(val, val)
        for cmap in self._option_canonical_maps.values():
            if val in cmap:
                return cmap[val]
        return val

    def _on_language_selected(self, choice: str) -> None:
        self._apply_language(i18n.normalize_language(choice))

    def _apply_language(self, lang: str) -> None:
        if threading.current_thread() is not threading.main_thread():
            self.dispatcher.post(lambda l=lang: self._apply_language(l))
            return

        prev_lang = self.current_lang
        norm = i18n.normalize_language(lang)
        self.current_lang = norm
        if self.var_ui_lang.get() != norm.upper():
            self.var_ui_lang.set(norm.upper())

        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        i18n.save_ui_language(data_root, norm)

        self.root.title(i18n.t("app.title", norm))
        self.geometry_str = sanitize_geometry(self.geometry_str)

        seg_btn = getattr(self.tabview, "_segmented_button", None)
        buttons = getattr(seg_btn, "_buttons_dict", None) if seg_btn is not None else None
        if isinstance(buttons, dict):
            for idx, canonical_name in enumerate(TAB_NAMES):
                btn = buttons.get(canonical_name)
                if btn is not None:
                    try:
                        btn.configure(text=i18n.t(f"tab.{idx}", norm))
                    except Exception:
                        pass

        for widget, prop_name, i18n_key, fmt_kw in self._i18n_bindings:
            try:
                if hasattr(widget, "winfo_exists") and not widget.winfo_exists():
                    continue
                widget.configure(**{prop_name: i18n.t(i18n_key, norm, **fmt_kw)})
            except Exception:
                pass

        for seg_widget, key_map in self._segmented_i18n:
            try:
                if hasattr(seg_widget, "winfo_exists") and not seg_widget.winfo_exists():
                    continue
                self._apply_segmented_labels(seg_widget, key_map, norm)
            except Exception:
                pass

        # Refresh dynamic labels / idle placeholders without clobbering user data
        if self.var_status.get() == i18n.t("header.status_ready", prev_lang):
            self.var_status.set(i18n.t("header.status_ready", norm))
        if self.var_batch_plan_summary.get() == i18n.t("tab6.batch_plan_idle", prev_lang):
            self.var_batch_plan_summary.set(i18n.t("tab6.batch_plan_idle", norm))
        if self.var_edge_detect_status.get() == i18n.t("tab3.edge_idle", prev_lang):
            self.var_edge_detect_status.set(i18n.t("tab3.edge_idle", norm))
        if self.var_flow_token_masked.get() == i18n.t("tab3.token_auto", prev_lang):
            self.var_flow_token_masked.set(i18n.t("tab3.token_auto", norm))
        if self.var_port_status.get() == i18n.t("tab3.port_unknown", prev_lang):
            self.var_port_status.set(i18n.t("tab3.port_unknown", norm))

        port_val = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )
        active_bridge = flow_studio_bridge.get_active_flow_bridge()
        if active_bridge is not None and active_bridge.is_running:
            if hasattr(self, "flow_bridge_toggle_btn"):
                self.flow_bridge_toggle_btn.configure(
                    text=i18n.t("tab3.stop_bridge", norm, port=active_bridge.port)
                )
        else:
            if hasattr(self, "flow_bridge_toggle_btn"):
                self.flow_bridge_toggle_btn.configure(
                    text=i18n.t("tab3.start_bridge", norm, port=port_val)
                )
            if self.var_flow_bridge_status.get() == i18n.t(
                "tab3.bridge_stopped", prev_lang, port=port_val
            ):
                self.var_flow_bridge_status.set(
                    i18n.t("tab3.bridge_stopped", norm, port=port_val)
                )

        for box_attr, key in (
            ("ref_report_box", "tab1.ref_placeholder"),
            ("bible_viewer", "tab2.bible_idle"),
            ("flow_table_box", "tab3.table_idle"),
        ):
            box = getattr(self, box_attr, None)
            if box is not None:
                try:
                    cur = box.get("1.0", "end").strip()
                    if cur == i18n.t(key, prev_lang).strip():
                        box.delete("1.0", "end")
                        box.insert("1.0", i18n.t(key, norm))
                except Exception:
                    pass

        if hasattr(self, "portrait_info_label"):
            try:
                if self._portrait_counts is None:
                    self.portrait_info_label.configure(
                        text=i18n.t("tab2.portrait_info_idle", norm)
                    )
                elif self._portrait_counts == (0, 0):
                    self.portrait_info_label.configure(
                        text=i18n.t("tab2.portrait_zero", norm)
                    )
                else:
                    r_cnt, t_cnt = self._portrait_counts
                    self.portrait_info_label.configure(
                        text=i18n.t(
                            "tab2.portrait_loaded",
                            norm,
                            ready=r_cnt,
                            total=t_cnt,
                        )
                    )
            except Exception:
                pass

        if hasattr(self, "contact_sheet_label") and not self._contact_sheet_loaded:
            try:
                self.contact_sheet_label.configure(
                    text=i18n.t("tab4.contact_sheet_idle", norm)
                )
            except Exception:
                pass

        if hasattr(self, "vfx_info_box"):
            try:
                self.vfx_info_box.configure(state="normal")
                self.vfx_info_box.delete("1.0", "end")
                self.vfx_info_box.insert(
                    "1.0",
                    i18n.t(
                        "tab4.info_text",
                        norm,
                        godot_bin=GODOT_BIN,
                        godot_ok=self._godot_ok,
                    ),
                )
                self.vfx_info_box.configure(state="disabled")
            except Exception:
                pass

        self._update_watermark_warning_banner()
        self._refresh_ledger_summary_ui()

    def _build_layout(self) -> None:
        lang = self.current_lang
        # Top Header Bar
        header = ctk.CTkFrame(
            self.root,
            fg_color=THEME["mantle"],
            corner_radius=10,
            height=58,
        )
        header.pack(fill="x", padx=14, pady=(12, 8))
        header.pack_propagate(False)

        title_lbl = ctk.CTkLabel(
            header,
            text=i18n.t("header.title", lang),
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=THEME["accent"],
        )
        title_lbl.pack(side="left", padx=(16, 10))
        self._bind_i18n(title_lbl, "text", "header.title")

        sub_lbl = ctk.CTkLabel(
            header,
            text=i18n.t("header.subtitle", lang),
            font=ctk.CTkFont(size=13),
            text_color=THEME["subtext"],
        )
        sub_lbl.pack(side="left")
        self._bind_i18n(sub_lbl, "text", "header.subtitle")

        self.status_badge = ctk.CTkLabel(
            header,
            textvariable=self.var_status,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=THEME["green"],
        )
        self.status_badge.pack(side="right", padx=16)

        self.lang_switcher = ctk.CTkSegmentedButton(
            header,
            values=["VI", "EN"],
            variable=self.var_ui_lang,
            width=92,
            height=30,
            fg_color=THEME["crust"],
            selected_color=THEME["accent"],
            selected_hover_color=THEME["accent"],
            unselected_color=THEME["surface"],
            unselected_hover_color=THEME["surface1"],
            text_color=THEME["text"],
            command=self._on_language_selected,
        )
        self.lang_switcher.pack(side="right", padx=(6, 6))

        self.header_edge_btn = ctk.CTkButton(
            header,
            text=i18n.t("header.open_edge", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(size=12, weight="bold"),
            height=34,
            command=self._on_header_open_edge_and_test_tab,
        )
        self.header_edge_btn.pack(side="right", padx=(6, 6))
        self._bind_i18n(self.header_edge_btn, "text", "header.open_edge")

        # 6-Tab Workspace
        self.tabview = ctk.CTkTabview(
            self.root,
            fg_color=THEME["mantle"],
            segmented_button_fg_color=THEME["crust"],
            segmented_button_selected_color=THEME["accent"],
            segmented_button_selected_hover_color=THEME["accent"],
            segmented_button_unselected_color=THEME["surface"],
            segmented_button_unselected_hover_color=THEME["surface1"],
            text_color=THEME["text"],
            corner_radius=10,
        )
        self.tabview.pack(fill="both", expand=True, padx=14, pady=(0, 12))

        for name in TAB_NAMES:
            self.tabview.add(name)

        seg_btn = getattr(self.tabview, "_segmented_button", None)
        buttons = getattr(seg_btn, "_buttons_dict", None) if seg_btn is not None else None
        if isinstance(buttons, dict):
            for idx, canonical_name in enumerate(TAB_NAMES):
                btn = buttons.get(canonical_name)
                if btn is not None:
                    try:
                        btn.configure(text=i18n.t(f"tab.{idx}", lang))
                    except Exception:
                        pass

        self._build_tab_project_ref(self.tabview.tab(TAB_NAMES[0]))
        self._build_tab_story_bible(self.tabview.tab(TAB_NAMES[1]))
        self._build_tab_quota_flow(self.tabview.tab(TAB_NAMES[2]))
        self._build_tab_visual_vfx(self.tabview.tab(TAB_NAMES[3]))
        self._build_tab_audio_subtitles(self.tabview.tab(TAB_NAMES[4]))
        self._build_tab_render_marathon(self.tabview.tab(TAB_NAMES[5]))

    def _card(self, parent: Any, title: str, *, i18n_key: str | None = None) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(parent, fg_color=THEME["base"], corner_radius=10)
        frame.pack(fill="x", padx=10, pady=8)
        resolved = i18n.t(i18n_key, self.current_lang) if i18n_key else title
        lbl = ctk.CTkLabel(
            frame,
            text=resolved,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=THEME["accent"],
        )
        lbl.pack(anchor="w", padx=14, pady=(10, 6))
        if i18n_key:
            self._bind_i18n(lbl, "text", i18n_key)
        return frame

    def _build_tab_project_ref(self, tab: Any) -> None:
        lang = self.current_lang
        proj_card = self._card(tab, "Project Configuration", i18n_key="tab1.proj_card")

        row1 = ctk.CTkFrame(proj_card, fg_color="transparent")
        row1.pack(fill="x", padx=14, pady=4)
        lbl_slug = ctk.CTkLabel(row1, text=i18n.t("tab1.slug", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_slug.pack(side="left")
        self._bind_i18n(lbl_slug, "text", "tab1.slug")
        ctk.CTkEntry(row1, textvariable=self.var_slug, width=210, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", padx=(0, 14))
        lbl_title = ctk.CTkLabel(row1, text=i18n.t("tab1.title", lang), width=60, anchor="w", text_color=THEME["text"])
        lbl_title.pack(side="left")
        self._bind_i18n(lbl_title, "text", "tab1.title")
        ctk.CTkEntry(row1, textvariable=self.var_title, width=340, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", fill="x", expand=True)

        row2 = ctk.CTkFrame(proj_card, fg_color="transparent")
        row2.pack(fill="x", padx=14, pady=4)
        lbl_dr = ctk.CTkLabel(row2, text=i18n.t("tab1.data_root", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_dr.pack(side="left")
        self._bind_i18n(lbl_dr, "text", "tab1.data_root")
        ctk.CTkEntry(row2, textvariable=self.var_data_root, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", fill="x", expand=True, padx=(0, 8))
        btn_browse_dr = ctk.CTkButton(row2, text=i18n.t("tab1.browse", lang), width=90, fg_color=THEME["surface1"], command=self._browse_data_root)
        btn_browse_dr.pack(side="left")
        self._bind_i18n(btn_browse_dr, "text", "tab1.browse")

        row3 = ctk.CTkFrame(proj_card, fg_color="transparent")
        row3.pack(fill="x", padx=14, pady=(4, 12))
        lbl_genre = ctk.CTkLabel(row3, text=i18n.t("tab1.genre", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_genre.pack(side="left")
        self._bind_i18n(lbl_genre, "text", "tab1.genre")
        init_dr = Path(self.var_data_root.get().strip() or DEFAULT_DATA_ROOT)
        init_slug = self.var_slug.get().strip()
        init_cdirs = [init_dr / "custom_presets"] + ([init_dr / init_slug / "custom_presets"] if init_slug else [])
        preset_ids = [p.preset_id for p in presets.list_presets(custom_dir=init_cdirs)]
        self.genre_menu = ctk.CTkOptionMenu(
            row3,
            variable=self.var_genre,
            values=preset_ids,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
            command=self._on_genre_selected,
        )
        self.genre_menu.pack(side="left", padx=(0, 10))
        lbl_res_t1 = ctk.CTkLabel(row3, text=i18n.t("tab1.resolution", lang), anchor="w", text_color=THEME["text"])
        lbl_res_t1.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_res_t1, "text", "tab1.resolution")
        self.tab1_resolution_menu = ctk.CTkOptionMenu(
            row3,
            variable=self.var_resolution,
            values=[r.value for r in ResolutionProfile],
            width=105,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.tab1_resolution_menu.pack(side="left", padx=(0, 10))
        btn_init = ctk.CTkButton(row3, text=i18n.t("tab1.init_project", lang), fg_color=THEME["accent"], text_color=THEME["crust"], command=self._on_init_project)
        btn_init.pack(side="left", padx=4)
        self._bind_i18n(btn_init, "text", "tab1.init_project")
        btn_load = ctk.CTkButton(row3, text=i18n.t("tab1.load_project", lang), fg_color=THEME["surface1"], command=self._on_load_project)
        btn_load.pack(side="left", padx=4)
        self._bind_i18n(btn_load, "text", "tab1.load_project")
        self.backup_snapshot_btn = ctk.CTkButton(
            row3,
            text=i18n.t("tab1.backup_snapshot", lang),
            fg_color=THEME["surface1"],
            text_color=THEME["yellow"],
            command=self._on_create_backup_snapshot,
        )
        self.backup_snapshot_btn.pack(side="right", padx=4)
        self._bind_i18n(self.backup_snapshot_btn, "text", "tab1.backup_snapshot")

        ref_card = self._card(tab, "Reference Video Analyzer (.mp4 / .mov / .mkv)", i18n_key="tab1.ref_card")
        r_row = ctk.CTkFrame(ref_card, fg_color="transparent")
        r_row.pack(fill="x", padx=14, pady=4)
        lbl_ref = ctk.CTkLabel(r_row, text=i18n.t("tab1.ref_video", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_ref.pack(side="left")
        self._bind_i18n(lbl_ref, "text", "tab1.ref_video")
        ctk.CTkEntry(r_row, textvariable=self.var_ref_path, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", fill="x", expand=True, padx=(0, 8))
        btn_pick_vid = ctk.CTkButton(r_row, text=i18n.t("tab1.pick_video", lang), width=95, fg_color=THEME["surface1"], command=self._browse_ref_video)
        btn_pick_vid.pack(side="left", padx=(0, 6))
        self._bind_i18n(btn_pick_vid, "text", "tab1.pick_video")
        btn_analyze_ref = ctk.CTkButton(r_row, text=i18n.t("tab1.analyze_ref", lang), fg_color=THEME["green"], text_color=THEME["crust"], command=self._on_analyze_ref)
        btn_analyze_ref.pack(side="left")
        self._bind_i18n(btn_analyze_ref, "text", "tab1.analyze_ref")

        r_row2 = ctk.CTkFrame(ref_card, fg_color="transparent")
        r_row2.pack(fill="x", padx=14, pady=4)
        lbl_pid = ctk.CTkLabel(r_row2, text=i18n.t("tab1.preset_id", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_pid.pack(side="left")
        self._bind_i18n(lbl_pid, "text", "tab1.preset_id")
        ctk.CTkEntry(r_row2, textvariable=self.var_custom_preset_id, width=220, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", padx=(0, 8))
        btn_save_preset = ctk.CTkButton(r_row2, text=i18n.t("tab1.save_ref_preset", lang), fg_color=THEME["surface1"], command=self._on_save_ref_preset)
        btn_save_preset.pack(side="left")
        self._bind_i18n(btn_save_preset, "text", "tab1.save_ref_preset")

        sb_row = ctk.CTkFrame(ref_card, fg_color="transparent")
        sb_row.pack(fill="x", padx=14, pady=4)
        lbl_vtype = ctk.CTkLabel(sb_row, text=i18n.t("tab1.video_type", lang), width=155, anchor="w", text_color=THEME["text"])
        lbl_vtype.pack(side="left")
        self._bind_i18n(lbl_vtype, "text", "tab1.video_type")
        self.style_bank_menu = ctk.CTkOptionMenu(
            sb_row,
            variable=self.var_video_type,
            values=self._collect_style_bank_values(),
            width=200,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.style_bank_menu.pack(side="left", padx=(0, 8))
        btn_ref_styles = ctk.CTkButton(
            sb_row,
            text=i18n.t("tab1.refresh_styles", lang),
            width=120,
            fg_color=THEME["surface1"],
            command=self._refresh_style_bank_menu,
        )
        btn_ref_styles.pack(side="left", padx=(0, 12))
        self._bind_i18n(btn_ref_styles, "text", "tab1.refresh_styles")
        self.allow_aspect_override_chk = ctk.CTkCheckBox(
            sb_row,
            text=i18n.t("tab1.allow_aspect_override", lang),
            variable=self.var_allow_aspect_override,
            text_color=THEME["text"],
        )
        self.allow_aspect_override_chk.pack(side="left")
        self._bind_i18n(self.allow_aspect_override_chk, "text", "tab1.allow_aspect_override")

        sc_row = ctk.CTkFrame(ref_card, fg_color="transparent")
        sc_row.pack(fill="x", padx=14, pady=4)
        lbl_script = ctk.CTkLabel(sc_row, text=i18n.t("tab1.script_file", lang), width=130, anchor="w", text_color=THEME["text"])
        lbl_script.pack(side="left")
        self._bind_i18n(lbl_script, "text", "tab1.script_file")
        ctk.CTkEntry(sc_row, textvariable=self.var_script_style_path, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", fill="x", expand=True, padx=(0, 8))
        btn_pick_script = ctk.CTkButton(
            sc_row,
            text=i18n.t("tab1.pick_script", lang),
            width=105,
            fg_color=THEME["surface1"],
            command=self._browse_script_style_file,
        )
        btn_pick_script.pack(side="left", padx=(0, 6))
        self._bind_i18n(btn_pick_script, "text", "tab1.pick_script")
        btn_ingest_script = ctk.CTkButton(
            sc_row,
            text=i18n.t("tab1.ingest_script", lang),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            command=self._on_ingest_script_style,
        )
        btn_ingest_script.pack(side="left")
        self._bind_i18n(btn_ingest_script, "text", "tab1.ingest_script")

        self.ref_report_box = ctk.CTkTextbox(ref_card, height=185, fg_color=THEME["crust"], text_color=THEME["text"])
        self.ref_report_box.pack(fill="both", expand=True, padx=14, pady=(6, 12))
        self.ref_report_box.insert("1.0", i18n.t("tab1.ref_placeholder", lang))

    def _build_tab_story_bible(self, tab: Any) -> None:
        lang = self.current_lang
        scroll = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        scroll.pack(fill="both", expand=True)

        top_card = self._card(scroll, "Story Input (3 Modes: Idea / Novel .txt|.md / Storyboard .json)", i18n_key="tab2.story_card")

        mode_row = ctk.CTkFrame(top_card, fg_color="transparent")
        mode_row.pack(fill="x", padx=14, pady=4)
        self.story_mode_seg = ctk.CTkSegmentedButton(
            mode_row,
            values=["Idea", "Novel (.txt/.md)", "Storyboard (.json)"],
            variable=self.var_story_mode,
            selected_color=THEME["accent"],
            unselected_color=THEME["surface"],
        )
        self.story_mode_seg.pack(side="left", padx=(0, 14))
        self._bind_segmented_i18n(
            self.story_mode_seg,
            {
                "Idea": "tab2.mode.idea",
                "Novel (.txt/.md)": "tab2.mode.novel",
                "Storyboard (.json)": "tab2.mode.storyboard",
            },
        )

        lbl_eps = ctk.CTkLabel(mode_row, text=i18n.t("tab2.episodes", lang), text_color=THEME["text"])
        lbl_eps.pack(side="left", padx=(4, 4))
        self._bind_i18n(lbl_eps, "text", "tab2.episodes")
        ctk.CTkEntry(mode_row, textvariable=self.var_episodes_count, width=50, fg_color=THEME["surface"]).pack(side="left", padx=(0, 10))
        lbl_sc_ep = ctk.CTkLabel(mode_row, text=i18n.t("tab2.scenes_ep", lang), text_color=THEME["text"])
        lbl_sc_ep.pack(side="left", padx=(4, 4))
        self._bind_i18n(lbl_sc_ep, "text", "tab2.scenes_ep")
        ctk.CTkEntry(mode_row, textvariable=self.var_scenes_count, width=55, fg_color=THEME["surface"]).pack(side="left", padx=(0, 10))
        btn_plan = ctk.CTkButton(mode_row, text=i18n.t("tab2.plan_episodes", lang), fg_color=THEME["green"], text_color=THEME["crust"], command=self._on_plan_episodes)
        btn_plan.pack(side="right")
        self._bind_i18n(btn_plan, "text", "tab2.plan_episodes")

        file_row = ctk.CTkFrame(top_card, fg_color="transparent")
        file_row.pack(fill="x", padx=14, pady=4)
        lbl_src = ctk.CTkLabel(file_row, text=i18n.t("tab2.source_file", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_src.pack(side="left")
        self._bind_i18n(lbl_src, "text", "tab2.source_file")
        ctk.CTkEntry(file_row, textvariable=self.var_story_file, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", fill="x", expand=True, padx=(0, 8))
        lbl_rt_sec = ctk.CTkLabel(file_row, text=i18n.t("tab2.target_runtime", lang), text_color=THEME["text"])
        lbl_rt_sec.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_rt_sec, "text", "tab2.target_runtime")
        ctk.CTkEntry(file_row, textvariable=self.var_target_runtime, width=58, fg_color=THEME["surface"]).pack(side="left", padx=(0, 8))
        btn_browse_story = ctk.CTkButton(file_row, text=i18n.t("tab2.browse_file", lang), width=100, fg_color=THEME["surface1"], command=self._browse_story_file)
        btn_browse_story.pack(side="left")
        self._bind_i18n(btn_browse_story, "text", "tab2.browse_file")

        pass_row = ctk.CTkFrame(top_card, fg_color="transparent")
        pass_row.pack(fill="x", padx=14, pady=(2, 4))
        lbl_wf = ctk.CTkLabel(pass_row, text=i18n.t("tab2.workflow_stage", lang), text_color=THEME["text"])
        lbl_wf.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_wf, "text", "tab2.workflow_stage")
        self.workflow_stage_badge = ctk.CTkLabel(
            pass_row,
            textvariable=self.var_workflow_stage,
            font=ctk.CTkFont(weight="bold"),
            text_color=THEME["yellow"],
        )
        self.workflow_stage_badge.pack(side="left", padx=(0, 12))
        for p_key, p_cmd, p_color in (
            ("tab2.run_pass1", self._on_run_pass1, THEME["accent"]),
            ("tab2.lock_pass1", lambda: self._on_lock_pass("pass1_locked"), THEME["surface1"]),
            ("tab2.run_pass23", self._on_run_pass23, THEME["accent"]),
            ("tab2.lock_pass23", lambda: self._on_lock_pass("pass2_3_locked"), THEME["surface1"]),
            ("tab2.run_pass4", self._on_run_pass4, THEME["green"]),
            ("tab2.lock_pass4", lambda: self._on_lock_pass("pass4_locked"), THEME["surface1"]),
        ):
            fg_t = THEME["crust"] if p_color != THEME["surface1"] else THEME["text"]
            b = ctk.CTkButton(
                pass_row,
                text=i18n.t(p_key, lang),
                width=96,
                fg_color=p_color,
                text_color=fg_t,
                command=p_cmd,
            )
            b.pack(side="left", padx=3)
            self._bind_i18n(b, "text", p_key)

        self.idea_textbox = ctk.CTkTextbox(top_card, height=76, fg_color=THEME["crust"], text_color=THEME["text"])
        self.idea_textbox.pack(fill="x", padx=14, pady=(4, 10))
        self.idea_textbox.insert(
            "1.0",
            "Thiên Kiếp Thanh Vân Sơn — Lâm Hạo và Tô Linh Nhi bảo vệ Linh Thụ trước Ma Tôn Huyết Ảnh.",
        )

        portrait_card = self._card(scroll, "3D CG Character Portrait Preview (characters/*_portrait.png)", i18n_key="tab2.portrait_card")
        p_top = ctk.CTkFrame(portrait_card, fg_color="transparent")
        p_top.pack(fill="x", padx=14, pady=(2, 6))
        btn_gen_port = ctk.CTkButton(
            p_top,
            text=i18n.t("tab2.gen_portraits", lang),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            command=self._on_generate_portraits,
        )
        btn_gen_port.pack(side="left", padx=(0, 12))
        self._bind_i18n(btn_gen_port, "text", "tab2.gen_portraits")
        self.portrait_info_label = ctk.CTkLabel(
            p_top,
            text=i18n.t("tab2.portrait_info_idle", lang),
            text_color=THEME["subtext"],
            anchor="w",
        )
        self.portrait_info_label.pack(side="left", fill="x", expand=True)

        self.portrait_strip = ctk.CTkFrame(portrait_card, fg_color=THEME["crust"], corner_radius=8)
        self.portrait_strip.pack(fill="x", padx=14, pady=(0, 10))
        idle_strip_lbl = ctk.CTkLabel(
            self.portrait_strip,
            text=i18n.t("tab2.portrait_strip_idle", lang),
            text_color=THEME["subtext"],
        )
        idle_strip_lbl.pack(padx=12, pady=18)
        self._bind_i18n(idle_strip_lbl, "text", "tab2.portrait_strip_idle")

        bible_card = self._card(scroll, "Locked WorldBible & StoryMemory Viewer", i18n_key="tab2.bible_card")
        self.bible_viewer = ctk.CTkTextbox(bible_card, height=180, fg_color=THEME["crust"], text_color=THEME["text"])
        self.bible_viewer.pack(fill="both", expand=True, padx=14, pady=(4, 12))
        self.bible_viewer.insert("1.0", i18n.t("tab2.bible_idle", lang))

    def _build_tab_quota_flow(self, tab: Any) -> None:
        lang = self.current_lang
        scroll = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        scroll.pack(fill="both", expand=True)

        sec_card = self._card(scroll, "Secrets Store (<data_root>/_secrets.json — Masked UI / Zero-Log)", i18n_key="tab3.secrets_card")
        sec_head = ctk.CTkFrame(sec_card, fg_color="transparent")
        sec_head.pack(fill="x", padx=14, pady=(2, 6))
        ctk.CTkLabel(
            sec_head,
            textvariable=self.var_secrets_status,
            text_color=THEME["yellow"],
            anchor="w",
        ).pack(side="left", fill="x", expand=True)
        btn_reload_sec = ctk.CTkButton(
            sec_head,
            text=i18n.t("tab3.reload_masked", lang),
            width=115,
            fg_color=THEME["surface1"],
            command=self._load_secrets_into_ui,
        )
        btn_reload_sec.pack(side="right", padx=(6, 0))
        self._bind_i18n(btn_reload_sec, "text", "tab3.reload_masked")
        btn_save_sec = ctk.CTkButton(
            sec_head,
            text=i18n.t("tab3.save_secrets", lang),
            width=115,
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            command=self._on_save_secrets,
        )
        btn_save_sec.pack(side="right")
        self._bind_i18n(btn_save_sec, "text", "tab3.save_secrets")

        sr1 = ctk.CTkFrame(sec_card, fg_color="transparent")
        sr1.pack(fill="x", padx=14, pady=3)
        lbl_gem = ctk.CTkLabel(sr1, text=i18n.t("tab3.gemini_keys", lang), width=115, anchor="w", text_color=THEME["text"])
        lbl_gem.pack(side="left")
        self._bind_i18n(lbl_gem, "text", "tab3.gemini_keys")
        ctk.CTkEntry(
            sr1,
            textvariable=self.var_secret_gemini,
            placeholder_text="comma/newline separated AIza... keys",
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", fill="x", expand=True, padx=(0, 12))
        lbl_hf = ctk.CTkLabel(sr1, text=i18n.t("tab3.hf_tokens", lang), width=80, anchor="w", text_color=THEME["text"])
        lbl_hf.pack(side="left")
        self._bind_i18n(lbl_hf, "text", "tab3.hf_tokens")
        ctk.CTkEntry(
            sr1,
            textvariable=self.var_secret_hf,
            width=220,
            placeholder_text="comma/newline separated hf_... tokens",
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left")

        sr2 = ctk.CTkFrame(sec_card, fg_color="transparent")
        sr2.pack(fill="x", padx=14, pady=3)
        lbl_cf_acc = ctk.CTkLabel(sr2, text=i18n.t("tab3.cf_account", lang), width=115, anchor="w", text_color=THEME["text"])
        lbl_cf_acc.pack(side="left")
        self._bind_i18n(lbl_cf_acc, "text", "tab3.cf_account")
        ctk.CTkEntry(
            sr2,
            textvariable=self.var_secret_cf_account,
            width=190,
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", padx=(0, 10))
        lbl_cf_tok = ctk.CTkLabel(sr2, text=i18n.t("tab3.cf_token", lang), width=75, anchor="w", text_color=THEME["text"])
        lbl_cf_tok.pack(side="left")
        self._bind_i18n(lbl_cf_tok, "text", "tab3.cf_token")
        ctk.CTkEntry(
            sr2,
            textvariable=self.var_secret_cf_token,
            width=190,
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", padx=(0, 10))
        lbl_px = ctk.CTkLabel(sr2, text=i18n.t("tab3.pexels_key", lang), width=80, anchor="w", text_color=THEME["text"])
        lbl_px.pack(side="left")
        self._bind_i18n(lbl_px, "text", "tab3.pexels_key")
        ctk.CTkEntry(
            sr2,
            textvariable=self.var_secret_pexels,
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", fill="x", expand=True)

        sr3 = ctk.CTkFrame(sec_card, fg_color="transparent")
        sr3.pack(fill="x", padx=14, pady=(3, 10))
        lbl_cport = ctk.CTkLabel(sr3, text=i18n.t("tab3.chrome_port", lang), width=115, anchor="w", text_color=THEME["text"])
        lbl_cport.pack(side="left")
        self._bind_i18n(lbl_cport, "text", "tab3.chrome_port")
        ctk.CTkEntry(
            sr3,
            textvariable=self.var_chrome_port,
            width=75,
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", padx=(0, 12))
        lbl_cprof = ctk.CTkLabel(sr3, text=i18n.t("tab3.chrome_profile", lang), width=125, anchor="w", text_color=THEME["text"])
        lbl_cprof.pack(side="left")
        self._bind_i18n(lbl_cprof, "text", "tab3.chrome_profile")
        ctk.CTkEntry(
            sr3,
            textvariable=self.var_chrome_profile,
            placeholder_text="Default: <data_root>/_chrome_flow_profile",
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", fill="x", expand=True)

        q_card = self._card(scroll, "Hybrid Quota Bridge, Chrome Google Flow (9222) & Flow Pack", i18n_key="tab3.quota_card")

        row = ctk.CTkFrame(q_card, fg_color="transparent")
        row.pack(fill="x", padx=14, pady=4)
        lbl_qm = ctk.CTkLabel(row, text=i18n.t("tab3.quota_mode", lang), text_color=THEME["text"])
        lbl_qm.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_qm, "text", "tab3.quota_mode")
        self.quota_mode_seg = ctk.CTkSegmentedButton(
            row,
            values=[QuotaMode.ZERO_QUOTA.value, QuotaMode.HYBRID_QUOTA.value],
            variable=self.var_quota_mode,
            selected_color=THEME["accent"],
            unselected_color=THEME["surface"],
        )
        self.quota_mode_seg.pack(side="left", padx=(0, 16))
        self._bind_segmented_i18n(
            self.quota_mode_seg,
            {
                QuotaMode.ZERO_QUOTA.value: "tab3.quota.zero_quota",
                QuotaMode.HYBRID_QUOTA.value: "tab3.quota.hybrid_quota",
            },
        )

        lbl_fep = ctk.CTkLabel(row, text=i18n.t("tab3.episode_num", lang), text_color=THEME["text"])
        lbl_fep.pack(side="left", padx=(4, 4))
        self._bind_i18n(lbl_fep, "text", "tab3.episode_num")
        ctk.CTkEntry(row, textvariable=self.var_flow_episode, width=55, fg_color=THEME["surface"]).pack(side="left", padx=(0, 8))
        chk_tier_b = ctk.CTkCheckBox(row, text=i18n.t("tab3.include_tier_b", lang), variable=self.var_flow_all_tiers, text_color=THEME["text"])
        chk_tier_b.pack(side="left", padx=(4, 12))
        self._bind_i18n(chk_tier_b, "text", "tab3.include_tier_b")

        btn_row = ctk.CTkFrame(q_card, fg_color="transparent")
        btn_row.pack(fill="x", padx=14, pady=(4, 4))
        btn_exp = ctk.CTkButton(btn_row, text=i18n.t("tab3.export_flow_pack", lang), fg_color=THEME["accent"], text_color=THEME["crust"], command=self._on_export_flow_pack)
        btn_exp.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_exp, "text", "tab3.export_flow_pack")
        btn_scan = ctk.CTkButton(btn_row, text=i18n.t("tab3.scan_inbox", lang), fg_color=THEME["surface1"], command=self._on_scan_inbox)
        btn_scan.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_scan, "text", "tab3.scan_inbox")
        btn_push = ctk.CTkButton(btn_row, text=i18n.t("tab3.auto_push_flow", lang), fg_color=THEME["green"], text_color=THEME["crust"], command=self._on_auto_push_flow_batch)
        btn_push.pack(side="left")
        self._bind_i18n(btn_push, "text", "tab3.auto_push_flow")

        chrome_row = ctk.CTkFrame(q_card, fg_color="transparent")
        chrome_row.pack(fill="x", padx=14, pady=(4, 10))
        btn_cf = ctk.CTkButton(
            chrome_row,
            text=i18n.t("tab3.launch_chrome_flow", lang),
            fg_color=THEME["surface1"],
            command=lambda: self._on_launch_chrome(flow_browser_bridge.GOOGLE_FLOW_URL, "Flow"),
        )
        btn_cf.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_cf, "text", "tab3.launch_chrome_flow")
        btn_cg = ctk.CTkButton(
            chrome_row,
            text=i18n.t("tab3.launch_chrome_gemini", lang),
            fg_color=THEME["surface1"],
            command=lambda: self._on_launch_chrome(flow_browser_bridge.GEMINI_WEB_URL, "Gemini"),
        )
        btn_cg.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_cg, "text", "tab3.launch_chrome_gemini")
        btn_cp = ctk.CTkButton(
            chrome_row,
            text=i18n.t("tab3.check_port", lang),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            command=self._on_check_chrome_port,
        )
        btn_cp.pack(side="left", padx=(0, 12))
        self._bind_i18n(btn_cp, "text", "tab3.check_port")
        self.port_status_label = ctk.CTkLabel(
            chrome_row,
            textvariable=self.var_port_status,
            font=ctk.CTkFont(weight="bold"),
            text_color=THEME["yellow"],
        )
        self.port_status_label.pack(side="left")

        flow_v3_card = self._card(scroll, "Multi-Slot Google Flow Bridge (127.0.0.1:5695 — AskCpl-Style Addon)", i18n_key="tab3.flow_v3_card")
        fv1 = ctk.CTkFrame(flow_v3_card, fg_color="transparent")
        fv1.pack(fill="x", padx=14, pady=4)
        lbl_slot = ctk.CTkLabel(fv1, text=i18n.t("tab3.slot", lang), width=40, anchor="w", text_color=THEME["text"])
        lbl_slot.pack(side="left")
        self._bind_i18n(lbl_slot, "text", "tab3.slot")
        self.flow_slot_menu = ctk.CTkOptionMenu(
            fv1,
            variable=self.var_flow_slot,
            values=["slot_1"],
            width=120,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.flow_slot_menu.pack(side="left", padx=(0, 8))
        btn_new_slot = ctk.CTkButton(
            fv1,
            text=i18n.t("tab3.new_slot", lang),
            width=115,
            fg_color=THEME["surface1"],
            command=self._on_create_flow_slot,
        )
        btn_new_slot.pack(side="left", padx=(0, 10))
        self._bind_i18n(btn_new_slot, "text", "tab3.new_slot")
        lbl_browser = ctk.CTkLabel(fv1, text=i18n.t("tab3.browser", lang), text_color=THEME["text"])
        lbl_browser.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_browser, "text", "tab3.browser")
        ctk.CTkOptionMenu(
            fv1,
            variable=self.var_flow_browser,
            values=["auto", "msedge", "brave", "chrome"],
            width=105,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        ).pack(side="left", padx=(0, 10))
        btn_launch_edge = ctk.CTkButton(
            fv1,
            text=i18n.t("tab3.launch_edge", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_launch_flow_slot,
        )
        btn_launch_edge.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_launch_edge, "text", "tab3.launch_edge")
        btn_boost = ctk.CTkButton(
            fv1,
            text=i18n.t("tab3.boost_edge", lang),
            width=145,
            fg_color=THEME["yellow"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_boost_flow_browser,
        )
        btn_boost.pack(side="left")
        self._bind_i18n(btn_boost, "text", "tab3.boost_edge")

        fv2 = ctk.CTkFrame(flow_v3_card, fg_color="transparent")
        fv2.pack(fill="x", padx=14, pady=4)
        lbl_bp = ctk.CTkLabel(fv2, text=i18n.t("tab3.bridge_port", lang), width=85, anchor="w", text_color=THEME["text"])
        lbl_bp.pack(side="left")
        self._bind_i18n(lbl_bp, "text", "tab3.bridge_port")
        ctk.CTkEntry(
            fv2,
            textvariable=self.var_flow_bridge_port,
            width=70,
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", padx=(0, 8))
        self.flow_bridge_toggle_btn = ctk.CTkButton(
            fv2,
            text=i18n.t("tab3.start_bridge", lang, port=flow_studio_bridge.DEFAULT_FLOW_PORT),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            command=self._on_toggle_flow_bridge,
        )
        self.flow_bridge_toggle_btn.pack(side="left", padx=(0, 8))
        btn_ref_br = ctk.CTkButton(
            fv2,
            text=i18n.t("tab3.refresh_bridge", lang),
            width=110,
            fg_color=THEME["surface1"],
            command=self._on_refresh_flow_bridge_status,
        )
        btn_ref_br.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_ref_br, "text", "tab3.refresh_bridge")
        btn_copy_tok = ctk.CTkButton(
            fv2,
            text=i18n.t("tab3.copy_token", lang),
            fg_color=THEME["surface1"],
            command=self._on_copy_flow_bridge_token,
        )
        btn_copy_tok.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_copy_tok, "text", "tab3.copy_token")
        lbl_fmod = ctk.CTkLabel(fv2, text=i18n.t("tab3.flow_model", lang), text_color=THEME["text"])
        lbl_fmod.pack(side="left", padx=(4, 4))
        self._bind_i18n(lbl_fmod, "text", "tab3.flow_model")
        ctk.CTkOptionMenu(
            fv2,
            variable=self.var_flow_model,
            values=["omni_flash", "veo_fast", "veo_quality"],
            width=125,
            fg_color=THEME["surface"],
            button_color=THEME["surface1"],
            text_color=THEME["text"],
        ).pack(side="left")

        fv3 = ctk.CTkFrame(flow_v3_card, fg_color="transparent")
        fv3.pack(fill="x", padx=14, pady=(2, 4))
        self.flow_bridge_status_label = ctk.CTkLabel(
            fv3,
            textvariable=self.var_flow_bridge_status,
            font=ctk.CTkFont(weight="bold"),
            text_color=THEME["yellow"],
            anchor="w",
        )
        self.flow_bridge_status_label.pack(side="left", padx=(0, 16))
        self.flow_token_label = ctk.CTkLabel(
            fv3,
            textvariable=self.var_flow_token_masked,
            text_color=THEME["subtext"],
            anchor="w",
        )
        self.flow_token_label.pack(side="left")

        fv_edge_id = ctk.CTkFrame(flow_v3_card, fg_color=THEME["crust"], corner_radius=8)
        fv_edge_id.pack(fill="x", padx=14, pady=(2, 6))
        self.edge_detect_label = ctk.CTkLabel(
            fv_edge_id,
            textvariable=self.var_edge_detect_status,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=THEME["subtext"],
            anchor="w",
        )
        self.edge_detect_label.pack(fill="x", padx=10, pady=6)

        fv_test = ctk.CTkFrame(flow_v3_card, fg_color="transparent")
        fv_test.pack(fill="x", padx=14, pady=(2, 10))
        lbl_safe_test = ctk.CTkLabel(
            fv_test,
            text=i18n.t("tab3.safe_test_label", lang),
            font=ctk.CTkFont(weight="bold"),
            text_color=THEME["accent"],
        )
        lbl_safe_test.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_safe_test, "text", "tab3.safe_test_label")
        self.test_inspect_dom_btn = ctk.CTkButton(
            fv_test,
            text=i18n.t("tab3.test_inspect_dom", lang),
            fg_color=THEME["surface1"],
            text_color=THEME["text"],
            command=self._on_test_flow_inspect_dom,
        )
        self.test_inspect_dom_btn.pack(side="left", padx=(0, 8))
        self._bind_i18n(self.test_inspect_dom_btn, "text", "tab3.test_inspect_dom")
        self.test_harvest_btn = ctk.CTkButton(
            fv_test,
            text=i18n.t("tab3.test_harvest", lang),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_test_flow_harvest_video,
        )
        self.test_harvest_btn.pack(side="left", padx=(0, 8))
        self._bind_i18n(self.test_harvest_btn, "text", "tab3.test_harvest")
        self.test_1shot_btn = ctk.CTkButton(
            fv_test,
            text=i18n.t("tab3.test_1shot", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_test_render_one_shot,
        )
        self.test_1shot_btn.pack(side="left")
        self._bind_i18n(self.test_1shot_btn, "text", "tab3.test_1shot")

        ledger_card = self._card(scroll, "Multi-Account Credit Ledger & Pool Policy (/u/0../u/9)", i18n_key="tab3.ledger_card")
        pol_row = ctk.CTkFrame(ledger_card, fg_color="transparent")
        pol_row.pack(fill="x", padx=14, pady=4)
        lbl_pp = ctk.CTkLabel(pol_row, text=i18n.t("tab3.pool_policy", lang), width=90, anchor="w", text_color=THEME["text"])
        lbl_pp.pack(side="left")
        self._bind_i18n(lbl_pp, "text", "tab3.pool_policy")
        self.flow_policy_menu = ctk.CTkOptionMenu(
            pol_row,
            variable=self.var_flow_pool_policy,
            values=[p.value for p in FlowPoolPolicy],
            width=145,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
            command=lambda _v: self._update_watermark_warning_banner(),
        )
        self.flow_policy_menu.pack(side="left", padx=(0, 12))
        self.allow_wm_free_chk = ctk.CTkCheckBox(
            pol_row,
            text=i18n.t("tab3.allow_wm_free", lang),
            variable=self.var_allow_watermarked_free,
            text_color=THEME["text"],
            command=self._update_watermark_warning_banner,
        )
        self.allow_wm_free_chk.pack(side="left", padx=(0, 12))
        self._bind_i18n(self.allow_wm_free_chk, "text", "tab3.allow_wm_free")
        self.watermark_warning_label = ctk.CTkLabel(
            pol_row,
            textvariable=self.var_watermark_warning,
            text_color=THEME["green"],
            anchor="w",
        )
        self.watermark_warning_label.pack(side="left", fill="x", expand=True)

        acct_row = ctk.CTkFrame(ledger_card, fg_color="transparent")
        acct_row.pack(fill="x", padx=14, pady=4)
        ctk.CTkLabel(acct_row, text="/u/<idx>:", width=65, anchor="w", text_color=THEME["text"]).pack(side="left")
        self.acct_authuser_menu = ctk.CTkOptionMenu(
            acct_row,
            variable=self.var_acct_authuser,
            values=[str(i) for i in range(10)],
            width=68,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.acct_authuser_menu.pack(side="left", padx=(0, 8))
        lbl_tier = ctk.CTkLabel(acct_row, text=i18n.t("tab3.tier", lang), text_color=THEME["text"])
        lbl_tier.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_tier, "text", "tab3.tier")
        ctk.CTkOptionMenu(
            acct_row,
            variable=self.var_acct_tier,
            values=[t.value for t in FlowAccountTier],
            width=88,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        ).pack(side="left", padx=(0, 8))
        lbl_cr = ctk.CTkLabel(acct_row, text=i18n.t("tab3.credits", lang), text_color=THEME["text"])
        lbl_cr.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_cr, "text", "tab3.credits")
        ctk.CTkEntry(acct_row, textvariable=self.var_acct_credits, width=78, fg_color=THEME["surface"]).pack(side="left", padx=(0, 8))
        lbl_albl = ctk.CTkLabel(acct_row, text=i18n.t("tab3.label", lang), text_color=THEME["text"])
        lbl_albl.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_albl, "text", "tab3.label")
        ctk.CTkEntry(acct_row, textvariable=self.var_acct_label, width=150, fg_color=THEME["surface"]).pack(side="left", fill="x", expand=True)

        acct_btns = ctk.CTkFrame(ledger_card, fg_color="transparent")
        acct_btns.pack(fill="x", padx=14, pady=(2, 10))
        btn_sw = ctk.CTkButton(
            acct_btns,
            text=i18n.t("tab3.switch_u", lang),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            command=self._on_switch_flow_account,
        )
        btn_sw.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_sw, "text", "tab3.switch_u")
        btn_save_acct = ctk.CTkButton(
            acct_btns,
            text=i18n.t("tab3.save_account", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            command=self._on_add_flow_account,
        )
        btn_save_acct.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_save_acct, "text", "tab3.save_account")
        btn_rst_cr = ctk.CTkButton(
            acct_btns,
            text=i18n.t("tab3.reset_credits", lang),
            fg_color=THEME["surface1"],
            command=self._on_reset_flow_accounts,
        )
        btn_rst_cr.pack(side="left", padx=(0, 8))
        self._bind_i18n(btn_rst_cr, "text", "tab3.reset_credits")
        btn_ref_led = ctk.CTkButton(
            acct_btns,
            text=i18n.t("tab3.refresh_ledger", lang),
            fg_color=THEME["surface1"],
            command=self._on_refresh_flow_accounts,
        )
        btn_ref_led.pack(side="left", padx=(0, 12))
        self._bind_i18n(btn_ref_led, "text", "tab3.refresh_ledger")
        ctk.CTkLabel(
            acct_btns,
            textvariable=self.var_ledger_summary,
            text_color=THEME["subtext"],
            anchor="w",
        ).pack(side="left", fill="x", expand=True)

        table_card = self._card(scroll, "Tier S / A / B Distribution & Inbox / AI Asset Resolution", i18n_key="tab3.table_card")
        self.flow_table_box = ctk.CTkTextbox(table_card, height=220, fg_color=THEME["crust"], text_color=THEME["text"])
        self.flow_table_box.pack(fill="both", expand=True, padx=14, pady=(4, 12))
        self.flow_table_box.insert("1.0", i18n.t("tab3.table_idle", lang))

    def _build_tab_visual_vfx(self, tab: Any) -> None:
        lang = self.current_lang
        scroll = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        scroll.pack(fill="both", expand=True)

        cam_card = self._card(scroll, "Depth-Anything-V2 3D Parallax & Camera Settings", i18n_key="tab4.cam_card")
        row = ctk.CTkFrame(cam_card, fg_color="transparent")
        row.pack(fill="x", padx=14, pady=(4, 10))
        lbl_cam = ctk.CTkLabel(row, text=i18n.t("tab4.cam_style", lang), text_color=THEME["text"])
        lbl_cam.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_cam, "text", "tab4.cam_style")
        ctk.CTkOptionMenu(
            row,
            variable=self.var_camera_style,
            values=["dynamic_parallax", "gentle_drift", "dramatic_push"],
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        ).pack(side="left", padx=(0, 18))

        godot_ok = self._godot_ok
        godot_status_str = "Detected" if godot_ok else "Missing"
        chk_godot = ctk.CTkCheckBox(
            row,
            text=i18n.t("tab4.enable_godot", lang, status=godot_status_str),
            variable=self.var_use_godot,
            text_color=THEME["text"],
        )
        chk_godot.pack(side="left")
        self._bind_i18n(chk_godot, "text", "tab4.enable_godot", status=godot_status_str)

        reroll_card = self._card(scroll, "Scene Visual Re-roll & Surgical Shot Repair", i18n_key="tab4.repair_card")
        rr_row = ctk.CTkFrame(reroll_card, fg_color="transparent")
        rr_row.pack(fill="x", padx=14, pady=(4, 8))
        lbl_rep = ctk.CTkLabel(rr_row, text=i18n.t("tab4.ep_num", lang), text_color=THEME["text"])
        lbl_rep.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_rep, "text", "tab4.ep_num")
        ctk.CTkEntry(rr_row, textvariable=self.var_reroll_ep, width=50, fg_color=THEME["surface"]).pack(side="left", padx=(0, 12))
        lbl_rsc = ctk.CTkLabel(rr_row, text=i18n.t("tab4.reroll_scene", lang), text_color=THEME["text"])
        lbl_rsc.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_rsc, "text", "tab4.reroll_scene")
        self.reroll_scene_menu = ctk.CTkOptionMenu(
            rr_row,
            variable=self.var_reroll_scene,
            values=[f"scene_{i:03d}" for i in range(1, 13)],
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.reroll_scene_menu.pack(side="left", padx=(0, 12))
        btn_reroll = ctk.CTkButton(
            rr_row,
            text=i18n.t("tab4.reroll_scene_btn", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            command=self._on_reroll_scene,
        )
        btn_reroll.pack(side="left")
        self._bind_i18n(btn_reroll, "text", "tab4.reroll_scene_btn")

        rt_row = ctk.CTkFrame(reroll_card, fg_color="transparent")
        rt_row.pack(fill="x", padx=14, pady=(0, 8))
        lbl_rt = ctk.CTkLabel(rt_row, text=i18n.t("tab4.retake_shot", lang), text_color=THEME["text"])
        lbl_rt.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_rt, "text", "tab4.retake_shot")
        self.retake_shot_menu = ctk.CTkOptionMenu(
            rt_row,
            variable=self.var_retake_shot,
            values=["scene_001_shot_01"],
            width=190,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.retake_shot_menu.pack(side="left", padx=(0, 12))
        btn_retake = ctk.CTkButton(
            rt_row,
            text=i18n.t("tab4.retake_shot_btn", lang),
            fg_color=THEME["accent"],
            text_color=THEME["crust"],
            command=self._on_retake_shot,
        )
        btn_retake.pack(side="left")
        self._bind_i18n(btn_retake, "text", "tab4.retake_shot_btn")

        rep_row1 = ctk.CTkFrame(reroll_card, fg_color="transparent")
        rep_row1.pack(fill="x", padx=14, pady=(0, 6))
        lbl_def = ctk.CTkLabel(rep_row1, text=i18n.t("tab4.defect_reason", lang), text_color=THEME["text"])
        lbl_def.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_def, "text", "tab4.defect_reason")
        self.defect_reason_menu = ctk.CTkOptionMenu(
            rep_row1,
            variable=self.var_defect_reason,
            values=["anatomy_hands", "anatomy_limbs", "face_drift", "prop_merge", "motion_freeze"],
            width=155,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            text_color=THEME["text"],
        )
        self.defect_reason_menu.pack(side="left", padx=(0, 12))
        lbl_dmode = ctk.CTkLabel(rep_row1, text=i18n.t("tab4.delta_mode", lang), text_color=THEME["text"])
        lbl_dmode.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_dmode, "text", "tab4.delta_mode")
        self.delta_mode_seg = ctk.CTkSegmentedButton(
            rep_row1,
            values=["0", "custom"],
            variable=self.var_delta_mode,
            selected_color=THEME["accent"],
            unselected_color=THEME["surface"],
        )
        self.delta_mode_seg.pack(side="left", padx=(0, 10))
        self._bind_segmented_i18n(
            self.delta_mode_seg,
            {"0": "tab4.delta_0", "custom": "tab4.delta_custom"},
        )
        lbl_dms = ctk.CTkLabel(rep_row1, text=i18n.t("tab4.delta_ms", lang), text_color=THEME["text"])
        lbl_dms.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_dms, "text", "tab4.delta_ms")
        ctk.CTkEntry(rep_row1, textvariable=self.var_delta_ms, width=68, fg_color=THEME["surface"]).pack(side="left")

        rep_row2 = ctk.CTkFrame(reroll_card, fg_color="transparent")
        rep_row2.pack(fill="x", padx=14, pady=(0, 8))
        lbl_cp = ctk.CTkLabel(rep_row2, text=i18n.t("tab4.corrective_prompt", lang), text_color=THEME["text"])
        lbl_cp.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_cp, "text", "tab4.corrective_prompt")
        ctk.CTkEntry(
            rep_row2,
            textvariable=self.var_corrective_prompt,
            fg_color=THEME["surface"],
            text_color=THEME["text"],
        ).pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.preview_sheet_btn = ctk.CTkButton(
            rep_row2,
            text=i18n.t("tab4.inspect_sheet_btn", lang),
            fg_color=THEME["surface1"],
            command=self._on_preview_shot_contact_sheet,
        )
        self.preview_sheet_btn.pack(side="left", padx=(0, 8))
        self._bind_i18n(self.preview_sheet_btn, "text", "tab4.inspect_sheet_btn")
        self.repair_shot_btn = ctk.CTkButton(
            rep_row2,
            text=i18n.t("tab4.repair_shot_btn", lang),
            fg_color=THEME["yellow"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_repair_shot,
        )
        self.repair_shot_btn.pack(side="left")
        self._bind_i18n(self.repair_shot_btn, "text", "tab4.repair_shot_btn")

        self.contact_sheet_frame = ctk.CTkFrame(reroll_card, fg_color=THEME["crust"], corner_radius=8)
        self.contact_sheet_frame.pack(fill="x", padx=14, pady=(0, 10))
        self.contact_sheet_label = ctk.CTkLabel(
            self.contact_sheet_frame,
            text=i18n.t("tab4.contact_sheet_idle", lang),
            text_color=THEME["subtext"],
        )
        self.contact_sheet_label.pack(padx=10, pady=10)

        vfx_card = self._card(scroll, "Soft Gaussian Optical VFX & Visual QA Gate (0-PNG Direct FFmpeg Pipe)", i18n_key="tab4.vfx_card")
        grid = ctk.CTkFrame(vfx_card, fg_color="transparent")
        grid.pack(fill="x", padx=14, pady=8)
        for idx, name in enumerate(_VFX_OPTIONS):
            cb = ctk.CTkCheckBox(grid, text=name, variable=self.vfx_vars[name], text_color=THEME["text"])
            cb.grid(row=idx // 3, column=idx % 3, sticky="w", padx=12, pady=6)

        self.vfx_info_box = ctk.CTkTextbox(vfx_card, height=160, fg_color=THEME["crust"], text_color=THEME["subtext"])
        self.vfx_info_box.pack(fill="both", expand=True, padx=14, pady=(6, 12))
        self.vfx_info_box.insert(
            "1.0",
            i18n.t("tab4.info_text", lang, godot_bin=GODOT_BIN, godot_ok=godot_ok),
        )
        self.vfx_info_box.configure(state="disabled")

    def _build_tab_audio_subtitles(self, tab: Any) -> None:
        lang = self.current_lang
        voice_card = self._card(tab, "Vietnamese Multi-Voice Role Cast (edge-tts + Offline Fallback)", i18n_key="tab5.voice_card")
        voice_box = ctk.CTkTextbox(voice_card, height=130, fg_color=THEME["crust"], text_color=THEME["text"])
        voice_box.pack(fill="x", padx=14, pady=4)
        for role, cfg in audio_engine.ROLE_VOICE_CONFIG.items():
            voice_box.insert("end", f"{role:12s} -> voice={cfg['voice']:22s} rate={cfg['rate']:>4s} pitch={cfg['pitch']}\n")
        voice_box.configure(state="disabled")

        prev_row = ctk.CTkFrame(voice_card, fg_color="transparent")
        prev_row.pack(fill="x", padx=14, pady=(4, 6))
        lbl_pr = ctk.CTkLabel(prev_row, text=i18n.t("tab5.preview_role", lang), text_color=THEME["text"])
        lbl_pr.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_pr, "text", "tab5.preview_role")
        ctk.CTkOptionMenu(
            prev_row,
            variable=self.var_preview_role,
            values=list(audio_engine.ROLE_VOICE_CONFIG.keys()),
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        ).pack(side="left", padx=(0, 10))
        btn_tv = ctk.CTkButton(prev_row, text=i18n.t("tab5.test_voice", lang), fg_color=THEME["accent"], text_color=THEME["crust"], command=self._on_preview_voice)
        btn_tv.pack(side="left")
        self._bind_i18n(btn_tv, "text", "tab5.test_voice")

        reg_row = ctk.CTkFrame(voice_card, fg_color="transparent")
        reg_row.pack(fill="x", padx=14, pady=(2, 4))
        lbl_reg = ctk.CTkLabel(reg_row, text=i18n.t("tab5.region", lang), text_color=THEME["text"])
        lbl_reg.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_reg, "text", "tab5.region")
        ctk.CTkOptionMenu(
            reg_row,
            variable=self.var_voice_region,
            values=[r.value for r in VoiceRegion],
            width=82,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            command=lambda _v: self._refresh_voice_preset_menu(),
        ).pack(side="left", padx=(0, 8))
        lbl_gen = ctk.CTkLabel(reg_row, text=i18n.t("tab5.gender", lang), text_color=THEME["text"])
        lbl_gen.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_gen, "text", "tab5.gender")
        ctk.CTkOptionMenu(
            reg_row,
            variable=self.var_voice_gender,
            values=[g.value for g in VoiceGender],
            width=92,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            command=lambda _v: self._refresh_voice_preset_menu(),
        ).pack(side="left", padx=(0, 8))
        lbl_age = ctk.CTkLabel(reg_row, text=i18n.t("tab5.age", lang), text_color=THEME["text"])
        lbl_age.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_age, "text", "tab5.age")
        ctk.CTkOptionMenu(
            reg_row,
            variable=self.var_voice_age,
            values=[a.value for a in VoiceAgeGroup],
            width=92,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
            command=lambda _v: self._refresh_voice_preset_menu(),
        ).pack(side="left", padx=(0, 8))
        lbl_vp = ctk.CTkLabel(reg_row, text=i18n.t("tab5.voice_preset", lang), text_color=THEME["text"])
        lbl_vp.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_vp, "text", "tab5.voice_preset")
        initial_presets = [
            p.profile_id
            for p in audio_engine.list_voice_profiles(
                region=VoiceRegion.BAC.value,
                include_npc=True,
            )
        ]
        self.voice_preset_menu = ctk.CTkOptionMenu(
            reg_row,
            variable=self.var_voice_preset,
            values=initial_presets or ["bac_nam_trung_nien"],
            width=185,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        )
        self.voice_preset_menu.pack(side="left", fill="x", expand=True)

        npc_row = ctk.CTkFrame(voice_card, fg_color="transparent")
        npc_row.pack(fill="x", padx=14, pady=(0, 2))
        self.include_npc_voices_chk = ctk.CTkCheckBox(
            npc_row,
            text=i18n.t("tab5.include_npc", lang),
            variable=self.var_include_npc_voices,
            text_color=THEME["text"],
            command=self._refresh_voice_preset_menu,
        )
        self.include_npc_voices_chk.pack(side="left")
        self._bind_i18n(self.include_npc_voices_chk, "text", "tab5.include_npc")

        dlg_row = ctk.CTkFrame(voice_card, fg_color="transparent")
        dlg_row.pack(fill="x", padx=14, pady=(2, 10))
        lbl_dp = ctk.CTkLabel(dlg_row, text=i18n.t("tab5.dialogue_prompt", lang), text_color=THEME["text"])
        lbl_dp.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_dp, "text", "tab5.dialogue_prompt")
        self.dialogue_mode_menu = ctk.CTkOptionMenu(
            dlg_row,
            variable=self.var_dialogue_prompt_mode,
            values=[m.value for m in DialoguePromptMode],
            width=180,
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        )
        self.dialogue_mode_menu.pack(side="left", padx=(0, 16))
        self.preserve_raw_audio_chk = ctk.CTkCheckBox(
            dlg_row,
            text=i18n.t("tab5.preserve_raw_audio", lang),
            variable=self.var_preserve_raw_flow_audio,
            text_color=THEME["text"],
        )
        self.preserve_raw_audio_chk.pack(side="left")
        self._bind_i18n(self.preserve_raw_audio_chk, "text", "tab5.preserve_raw_audio")

        mix_card = self._card(tab, "BGM Mood, Custom Audio & .ASS Subtitle Styling", i18n_key="tab5.mix_card")
        r1 = ctk.CTkFrame(mix_card, fg_color="transparent")
        r1.pack(fill="x", padx=14, pady=4)
        lbl_bgm = ctk.CTkLabel(r1, text=i18n.t("tab5.bgm_mood", lang), width=110, anchor="w", text_color=THEME["text"])
        lbl_bgm.pack(side="left")
        self._bind_i18n(lbl_bgm, "text", "tab5.bgm_mood")
        ctk.CTkOptionMenu(
            r1,
            variable=self.var_bgm_mood,
            values=[m.value for m in BgmMood],
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        ).pack(side="left", padx=(0, 16))
        lbl_subs = ctk.CTkLabel(r1, text=i18n.t("tab5.sub_style", lang), text_color=THEME["text"])
        lbl_subs.pack(side="left", padx=(0, 8))
        self._bind_i18n(lbl_subs, "text", "tab5.sub_style")
        ctk.CTkOptionMenu(
            r1,
            variable=self.var_sub_style,
            values=list(subtitle_engine.SUBTITLE_STYLES.keys()),
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        ).pack(side="left", padx=(0, 12))
        chk_burn = ctk.CTkCheckBox(r1, text=i18n.t("tab5.burn_ass", lang), variable=self.var_burn_subs, text_color=THEME["text"])
        chk_burn.pack(side="left")
        self._bind_i18n(chk_burn, "text", "tab5.burn_ass")

        r2 = ctk.CTkFrame(mix_card, fg_color="transparent")
        r2.pack(fill="x", padx=14, pady=(4, 12))
        lbl_cbgm = ctk.CTkLabel(r2, text=i18n.t("tab5.custom_bgm", lang), width=110, anchor="w", text_color=THEME["text"])
        lbl_cbgm.pack(side="left")
        self._bind_i18n(lbl_cbgm, "text", "tab5.custom_bgm")
        ctk.CTkEntry(r2, textvariable=self.var_bgm_override, fg_color=THEME["surface"], text_color=THEME["text"]).pack(side="left", fill="x", expand=True, padx=(0, 8))
        btn_pick_bgm = ctk.CTkButton(r2, text=i18n.t("tab5.pick_audio", lang), width=110, fg_color=THEME["surface1"], command=self._browse_bgm_file)
        btn_pick_bgm.pack(side="left")
        self._bind_i18n(btn_pick_bgm, "text", "tab5.pick_audio")

    def _build_tab_render_marathon(self, tab: Any) -> None:
        lang = self.current_lang
        ctrl_card = self._card(tab, "Render Episode, Lossless Marathon Stitch & 1-Click Demo Pilot", i18n_key="tab6.ctrl_card")

        r1 = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        r1.pack(fill="x", padx=14, pady=4)
        lbl_res = ctk.CTkLabel(r1, text=i18n.t("tab6.resolution", lang), text_color=THEME["text"])
        lbl_res.pack(side="left", padx=(0, 6))
        self._bind_i18n(lbl_res, "text", "tab6.resolution")
        ctk.CTkOptionMenu(
            r1,
            variable=self.var_resolution,
            values=[r.value for r in ResolutionProfile],
            fg_color=THEME["surface"],
            button_color=THEME["accent"],
        ).pack(side="left", padx=(0, 14))
        chk_off = ctk.CTkCheckBox(r1, text=i18n.t("tab6.offline_tts", lang), variable=self.var_offline_tts, text_color=THEME["text"])
        chk_off.pack(side="left", padx=(0, 14))
        self._bind_i18n(chk_off, "text", "tab6.offline_tts")
        chk_leg = ctk.CTkCheckBox(r1, text=i18n.t("tab6.legacy_depth3d", lang), variable=self.var_legacy_depth3d, text_color=THEME["text"])
        chk_leg.pack(side="left", padx=(0, 14))
        self._bind_i18n(chk_leg, "text", "tab6.legacy_depth3d")
        self.pause_at_keyframes_chk = ctk.CTkCheckBox(
            r1,
            text=i18n.t("tab6.pause_at_keyframes", lang),
            variable=self.var_pause_at_keyframes,
            text_color=THEME["text"],
        )
        self.pause_at_keyframes_chk.pack(side="left", padx=(0, 14))
        self._bind_i18n(self.pause_at_keyframes_chk, "text", "tab6.pause_at_keyframes")
        self.offline_4gb_chk = ctk.CTkCheckBox(
            r1,
            text=i18n.t("tab6.offline_4gb", lang),
            variable=self.var_offline_4gb,
            text_color=THEME["text"],
        )
        self.offline_4gb_chk.pack(side="left", padx=(0, 14))
        self._bind_i18n(self.offline_4gb_chk, "text", "tab6.offline_4gb")
        lbl_ps = ctk.CTkLabel(r1, text=i18n.t("tab6.pilot_scenes", lang), text_color=THEME["text"])
        lbl_ps.pack(side="left", padx=(4, 4))
        self._bind_i18n(lbl_ps, "text", "tab6.pilot_scenes")
        ctk.CTkEntry(r1, textvariable=self.var_pilot_scenes, width=50, fg_color=THEME["surface"]).pack(side="left")

        r2 = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        r2.pack(fill="x", padx=14, pady=(6, 4))
        lbl_ep = ctk.CTkLabel(r2, text=i18n.t("tab6.ep_num", lang), text_color=THEME["text"])
        lbl_ep.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_ep, "text", "tab6.ep_num")
        ctk.CTkEntry(r2, textvariable=self.var_render_ep, width=48, fg_color=THEME["surface"]).pack(side="left", padx=(0, 6))
        btn_ren = ctk.CTkButton(r2, text=i18n.t("tab6.render_ep", lang), fg_color=THEME["accent"], text_color=THEME["crust"], command=self._on_render_episode)
        btn_ren.pack(side="left", padx=(0, 14))
        self._bind_i18n(btn_ren, "text", "tab6.render_ep")

        lbl_meps = ctk.CTkLabel(r2, text=i18n.t("tab6.marathon_eps", lang), text_color=THEME["text"])
        lbl_meps.pack(side="left", padx=(0, 4))
        self._bind_i18n(lbl_meps, "text", "tab6.marathon_eps")
        ctk.CTkEntry(r2, textvariable=self.var_marathon_eps, width=80, fg_color=THEME["surface"]).pack(side="left", padx=(0, 6))
        btn_mar = ctk.CTkButton(r2, text=i18n.t("tab6.stitch_marathon", lang), fg_color=THEME["surface1"], command=self._on_stitch_marathon)
        btn_mar.pack(side="left", padx=(0, 14))
        self._bind_i18n(btn_mar, "text", "tab6.stitch_marathon")

        btn_pilot = ctk.CTkButton(
            r2,
            text=i18n.t("tab6.run_demo_pilot", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_run_demo_pilot,
        )
        btn_pilot.pack(side="right")
        self._bind_i18n(btn_pilot, "text", "tab6.run_demo_pilot")

        r3 = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        r3.pack(fill="x", padx=14, pady=(2, 10))
        self.sample_30s_btn = ctk.CTkButton(
            r3,
            text=i18n.t("tab6.sample_30s", lang),
            fg_color=THEME["yellow"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_render_sample_30s,
        )
        self.sample_30s_btn.pack(side="left", padx=(0, 10))
        self._bind_i18n(self.sample_30s_btn, "text", "tab6.sample_30s")
        self.render_1shot_tab6_btn = ctk.CTkButton(
            r3,
            text=i18n.t("tab6.render_1shot", lang),
            fg_color=THEME["green"],
            text_color=THEME["crust"],
            font=ctk.CTkFont(weight="bold"),
            command=self._on_test_render_one_shot,
        )
        self.render_1shot_tab6_btn.pack(side="left", padx=(0, 10))
        self._bind_i18n(self.render_1shot_tab6_btn, "text", "tab6.render_1shot")
        self.batch_plan_btn = ctk.CTkButton(
            r3,
            text=i18n.t("tab6.batch_plan", lang),
            fg_color=THEME["surface1"],
            text_color=THEME["text"],
            command=self._on_preview_batch_plan,
        )
        self.batch_plan_btn.pack(side="left")
        self._bind_i18n(self.batch_plan_btn, "text", "tab6.batch_plan")

        r4 = ctk.CTkFrame(ctrl_card, fg_color="transparent")
        r4.pack(fill="x", padx=14, pady=(0, 8))
        self.batch_plan_label = ctk.CTkLabel(
            r4,
            textvariable=self.var_batch_plan_summary,
            text_color=THEME["subtext"],
            anchor="w",
        )
        self.batch_plan_label.pack(fill="x")

        prog_card = self._card(tab, "Live Progress & Render Console", i18n_key="tab6.prog_card")
        self.progress_bar = ctk.CTkProgressBar(prog_card, progress_color=THEME["accent"], fg_color=THEME["surface"])
        self.progress_bar.pack(fill="x", padx=14, pady=(4, 8))
        self.progress_bar.set(0.0)

        self.log_console = ctk.CTkTextbox(prog_card, height=285, fg_color=THEME["crust"], text_color=THEME["text"])
        self.log_console.pack(fill="both", expand=True, padx=14, pady=(0, 12))
        self.log_console.insert("1.0", i18n.t("tab6.console_idle", lang))

    # ------------------------------------------------------------------
    # Thread-safe UI helpers
    # ------------------------------------------------------------------
    def append_log(self, msg: str) -> None:
        line = msg.rstrip("\n") + "\n"
        self.log_queue.put(line)
        self.dispatcher.post(self._flush_logs_to_widget)

    def _flush_logs_to_widget(self) -> None:
        lines: list[str] = []
        while True:
            try:
                lines.append(self.log_queue.get_nowait())
            except queue.Empty:
                break
        if lines and hasattr(self, "log_console"):
            self.log_console.insert("end", "".join(lines))
            self.log_console.see("end")

    def set_status(self, text: str, *, is_error: bool = False) -> None:
        def _apply() -> None:
            self.var_status.set(text)
            self.status_badge.configure(text_color=THEME["red"] if is_error else THEME["green"])

        self.dispatcher.post(_apply)

    def set_progress(self, frac: float) -> None:
        val = max(0.0, min(1.0, float(frac)))
        self.dispatcher.post(lambda: self.progress_bar.set(val))

    def _run_background(self, task_name: str, fn: Callable[[], None]) -> None:
        with self._busy_lock:
            if self._is_busy:
                self.append_log(f"[Busy] Another job is still running; wait before starting '{task_name}'.")
                return
            self._is_busy = True

        self.set_status(f"Running: {task_name}...")

        def _worker() -> None:
            try:
                fn()
                self.set_status(f"Completed: {task_name}")
            except Exception as exc:
                self.append_log(f"[ERROR] {task_name}: {exc}")
                self.set_status(f"Error: {task_name}", is_error=True)
            finally:
                with self._busy_lock:
                    self._is_busy = False

        threading.Thread(target=_worker, daemon=True, name=f"mm-{task_name}").start()

    # ------------------------------------------------------------------
    # Config / Project state helpers
    # ------------------------------------------------------------------
    def _build_current_config(self) -> ProjectConfig:
        if threading.current_thread() is not threading.main_thread():
            raise RuntimeError("_build_current_config must run on the main thread.")
        return ProjectConfig(
            project_slug=self.var_slug.get().strip() or "pilot_huyenhuyen",
            title=self.var_title.get().strip() or "MakingMovie Series",
            genre_id=self._decode_option_value(self.var_genre.get(), "genre") or "xianxia_3d_cg",
            data_root=self.var_data_root.get().strip() or DEFAULT_DATA_ROOT,
            quota_mode=self._decode_option_value(self.var_quota_mode.get(), "quota_mode") or QuotaMode.ZERO_QUOTA.value,
            resolution_profile=self._decode_option_value(self.var_resolution.get(), "resolution") or ResolutionProfile.P720_30.value,
            subtitle_style=self._decode_option_value(self.var_sub_style.get(), "sub_style") or SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
            burn_subtitles=bool(self.var_burn_subs.get()),
            bgm_override_path=self.var_bgm_override.get().strip(),
            use_godot_3d=bool(self.var_use_godot.get()),
            threads=4,
            min_free_gib=3.0,
            require_generative_motion=not bool(self.var_legacy_depth3d.get()),
            flow_model_mode=self._decode_option_value(self.var_flow_model.get(), "flow_model") or "omni_flash",
            preserve_raw_flow_audio=bool(self.var_preserve_raw_flow_audio.get()),
            dialogue_prompt_mode=self._decode_option_value(self.var_dialogue_prompt_mode.get(), "dialogue_mode") or DialoguePromptMode.CLOSEUP_ONLY.value,
            default_voice_region=self._decode_option_value(self.var_voice_region.get(), "voice_region") or VoiceRegion.BAC.value,
            voice_profile_overrides={
                self.var_preview_role.get().strip() or "Narrator": self.var_voice_preset.get().strip()
            }
            if self.var_voice_preset.get().strip()
            else {},
            flow_pool_policy=self._decode_option_value(self.var_flow_pool_policy.get(), "flow_pool_policy") or FlowPoolPolicy.ULTRA_PRIORITY.value,
            allow_watermarked_free=bool(self.var_allow_watermarked_free.get()),
            ui_language=self.current_lang,
            enable_offline_4gb_fallback=bool(self.var_offline_4gb.get()),
            pause_at_keyframes=bool(self.var_pause_at_keyframes.get()),
        )

    def _snapshot_style_overrides(self) -> tuple[str, list[str], str]:
        if threading.current_thread() is not threading.main_thread():
            raise RuntimeError("_snapshot_style_overrides must run on the main thread.")
        camera_style = self._decode_option_value(self.var_camera_style.get(), "camera_style") or "dynamic_parallax"
        selected_vfx = [name for name, var in self.vfx_vars.items() if bool(var.get())]
        bgm_mood = self._decode_option_value(self.var_bgm_mood.get(), "bgm_mood") or BgmMood.XIANXIA_EPIC.value
        return camera_style, selected_vfx, bgm_mood

    @staticmethod
    def _apply_style_overrides(
        plan: EpisodePlan,
        *,
        camera_style: str,
        selected_vfx: list[str],
        bgm_mood: str,
    ) -> EpisodePlan:
        if bgm_mood:
            plan.bgm_mood = bgm_mood

        parallax_cycle = ("orbit_drift", "zoom_in", "pan_right", "pan_left", "tilt_up", "camera_shake")
        distinct_motions = {sc.camera_motion for sc in plan.scenes if sc.camera_motion}
        tier_s_preserved = {"camera_shake", "lightning", "night_rain"}

        for idx, sc in enumerate(plan.scenes):
            if bgm_mood:
                sc.bgm_mood = bgm_mood
            merged_vfx = list(selected_vfx)
            if sc.scene_tier == "TIER_S":
                for fx in sc.vfx_effects or []:
                    if fx in tier_s_preserved and fx not in merged_vfx:
                        merged_vfx.append(fx)
            sc.vfx_effects = merged_vfx
            if camera_style == "gentle_drift":
                sc.camera_motion = "orbit_drift"
            elif camera_style == "dramatic_push":
                sc.camera_motion = "camera_shake" if sc.scene_tier == "TIER_S" else "zoom_in"
            elif camera_style == "dynamic_parallax" and len(distinct_motions) <= 1:
                sc.camera_motion = parallax_cycle[idx % len(parallax_cycle)]
        return plan

    def _ensure_project_loaded(
        self,
        cfg: ProjectConfig | None = None,
        *,
        overlay_ui: bool = True,
    ) -> tuple[ProjectConfig, WorldBible, StoryMemory]:
        if cfg is None:
            cfg = self._build_current_config()
        pdir = project_dir(cfg)
        proj_json = pdir / "project.json"
        if proj_json.is_file():
            loaded_cfg = ProjectConfig.from_dict(read_json(proj_json))
            loaded_cfg.data_root = cfg.data_root
            if overlay_ui:
                # Overlay live GUI choices onto loaded project config
                loaded_cfg.quota_mode = cfg.quota_mode
                loaded_cfg.resolution_profile = cfg.resolution_profile
                loaded_cfg.subtitle_style = cfg.subtitle_style
                loaded_cfg.burn_subtitles = cfg.burn_subtitles
                loaded_cfg.bgm_override_path = cfg.bgm_override_path
                loaded_cfg.use_godot_3d = cfg.use_godot_3d
                loaded_cfg.require_generative_motion = cfg.require_generative_motion
                loaded_cfg.flow_model_mode = cfg.flow_model_mode
                loaded_cfg.preserve_raw_flow_audio = cfg.preserve_raw_flow_audio
                loaded_cfg.dialogue_prompt_mode = cfg.dialogue_prompt_mode
                loaded_cfg.default_voice_region = cfg.default_voice_region
                if cfg.voice_profile_overrides:
                    merged_ov = dict(loaded_cfg.voice_profile_overrides)
                    merged_ov.update(cfg.voice_profile_overrides)
                    loaded_cfg.voice_profile_overrides = merged_ov
                loaded_cfg.flow_pool_policy = cfg.flow_pool_policy
                loaded_cfg.allow_watermarked_free = cfg.allow_watermarked_free
                loaded_cfg.ui_language = cfg.ui_language
                loaded_cfg.enable_offline_4gb_fallback = cfg.enable_offline_4gb_fallback
                loaded_cfg.pause_at_keyframes = cfg.pause_at_keyframes
                loaded_cfg.zero_narrator_mode = getattr(loaded_cfg, "zero_narrator_mode", False) or getattr(cfg, "zero_narrator_mode", False)
                loaded_cfg.prefer_veo_ambient_bed = getattr(loaded_cfg, "prefer_veo_ambient_bed", True)
            bible_p = pdir / "world_bible.json"
            mem_p = pdir / "story_memory.json"
            bible = WorldBible.from_dict(read_json(bible_p)) if bible_p.is_file() else WorldBible(project_slug=loaded_cfg.project_slug, title=loaded_cfg.title, genre_id=loaded_cfg.genre_id)
            memory = StoryMemory.from_dict(read_json(mem_p)) if mem_p.is_file() else StoryMemory(project_slug=loaded_cfg.project_slug)
            self.active_config, self.active_bible, self.active_memory = loaded_cfg, bible, memory
            return loaded_cfg, bible, memory

        cfg, bible, memory = story_engine.init_project(cfg, title=cfg.title)
        self.active_config, self.active_bible, self.active_memory = cfg, bible, memory
        return cfg, bible, memory

    def _refresh_bible_viewer(self, bible: WorldBible, memory: StoryMemory) -> None:
        lines = [
            f"=== WorldBible: {bible.title} ({bible.project_slug}) ===",
            f"Genre: {bible.genre_id} | Locked: {bible.locked_at}",
            "",
            "Characters:",
        ]
        for cid, ch in bible.characters.items():
            lines.append(f"  - {ch.name} [{cid}] ({ch.voice_role}, seed={ch.seed}): {ch.outfit_locked}")
        if bible.age_timelines:
            lines.append("")
            lines.append("Age Timelines:")
            for cid, tl in bible.age_timelines.items():
                ms_desc = ", ".join(
                    f"tick>={m.from_tick}:{m.age_stage}({m.chronological_age})"
                    for m in tl.milestones
                )
                lines.append(f"  - {cid}: {ms_desc or '(none)'}")
        if memory.physical_states:
            lines.append("")
            lines.append("Physical States / Injuries:")
            for cid, recs in memory.physical_states.items():
                rec_desc = ", ".join(
                    f"{r.limb_or_region}={r.condition}@tick{r.effective_from_tick}"
                    for r in recs
                )
                lines.append(f"  - {cid}: {rec_desc or '(intact)'}")

        scene_states = getattr(memory, "scene_states", None) or {}
        lines.append("")
        lines.append(f"{i18n.t('tab2.saved_scene_states', self.current_lang)} ({len(scene_states)}):")
        if isinstance(scene_states, dict) and scene_states:
            for s_key, snap in list(scene_states.items())[:24]:
                if isinstance(snap, dict):
                    s_tick = snap.get("timeline_tick", 0)
                    s_set = snap.get("setting_key", "")
                    s_cast = ", ".join(snap.get("active_characters") or [])
                    s_spk = ", ".join(snap.get("active_speakers") or [])
                else:
                    s_tick = getattr(snap, "timeline_tick", 0)
                    s_set = getattr(snap, "setting_key", "")
                    s_cast = ", ".join(getattr(snap, "active_characters", None) or [])
                    s_spk = ", ".join(getattr(snap, "active_speakers", None) or [])
                lines.append(
                    f"  - {s_key} @tick{s_tick} [{s_set}] | cast=[{s_cast}] | speakers=[{s_spk}]"
                )
        else:
            lines.append("  (none)")

        voice_states = getattr(memory, "voice_states", None) or {}
        lines.append("")
        lines.append(f"{i18n.t('tab2.saved_voice_states', self.current_lang)} ({len(voice_states)}):")
        if isinstance(voice_states, dict) and voice_states:
            for cid, vs in list(voice_states.items())[:24]:
                if isinstance(vs, dict):
                    v_pid = vs.get("voice_profile_id", "")
                    v_stage = vs.get("age_stage", "")
                    v_tick = vs.get("timeline_tick", 0)
                    v_pitch = float(vs.get("pitch_semitones", 0.0) or 0.0)
                    v_rate = float(vs.get("cadence_rate", 1.0) or 1.0)
                else:
                    v_pid = getattr(vs, "voice_profile_id", "")
                    v_stage = getattr(vs, "age_stage", "")
                    v_tick = getattr(vs, "timeline_tick", 0)
                    v_pitch = float(getattr(vs, "pitch_semitones", 0.0) or 0.0)
                    v_rate = float(getattr(vs, "cadence_rate", 1.0) or 1.0)
                lines.append(
                    f"  - {cid}: {v_pid} (stage={v_stage or '-'}, tick={v_tick}, "
                    f"pitch={v_pitch:+.2f}st, rate={v_rate:.2f}x)"
                )
        else:
            lines.append("  (none)")

        age_snapshots = getattr(memory, "age_snapshots", None) or {}
        lines.append("")
        lines.append(f"{i18n.t('tab2.saved_age_snapshots', self.current_lang)} ({len(age_snapshots)}):")
        if isinstance(age_snapshots, dict) and age_snapshots:
            for cid, tick_map in list(age_snapshots.items())[:24]:
                if isinstance(tick_map, dict) and tick_map:
                    ordered = sorted(
                        tick_map.items(),
                        key=lambda kv: int(kv[0]) if str(kv[0]).lstrip("-").isdigit() else 0,
                    )
                    snap_desc = ", ".join(f"tick{k}->{v}" for k, v in ordered)
                else:
                    snap_desc = "(none)"
                lines.append(f"  - {cid}: {snap_desc}")
        else:
            lines.append("  (none)")

        roster_state = getattr(memory, "battlefield_roster_state", None) or {}
        if isinstance(roster_state, dict) and any(roster_state.get(k) for k in ("alive", "fallen", "detached")):
            lines.append("")
            lines.append(
                f"Battlefield Roster: alive={len(roster_state.get('alive') or [])}, "
                f"fallen={len(roster_state.get('fallen') or [])}, "
                f"detached={len(roster_state.get('detached') or [])}"
            )

        lines.append("")
        lines.append("StoryMemory Summaries:")
        for item in memory.episode_summaries:
            lines.append(f"  - Ep {item.get('episode_num')}: {item.get('title')} — {item.get('summary')}")
        if not memory.episode_summaries:
            lines.append("  (No episodes planned/rendered yet)")
        text = "\n".join(lines)

        def _apply() -> None:
            self.bible_viewer.delete("1.0", "end")
            self.bible_viewer.insert("1.0", text)

        self.dispatcher.post(_apply)

    def _refresh_portrait_previews(self, cfg: ProjectConfig, bible: WorldBible) -> None:
        """Load portrait thumbnails off-Tk, then construct CTkImage strictly on the Tk main thread."""
        pdir = project_dir(cfg)
        loaded_items: list[tuple[str, str, Image.Image | None]] = []
        for cid, prof in bible.characters.items():
            if cid == "narrator" or prof.outfit_locked.strip().lower().startswith("none"):
                continue
            cand_paths: list[Path] = []
            if prof.portrait_path:
                cand_paths.append(Path(prof.portrait_path))
            cand_paths.append(pdir / "characters" / f"{prof.char_id}_portrait.png")

            pil_thumb: Image.Image | None = None
            for cand in cand_paths:
                if cand.is_file():
                    try:
                        with Image.open(cand) as im:
                            rgb = im.convert("RGB")
                            rgb.thumbnail((84, 112), Image.Resampling.LANCZOS)
                            pil_thumb = rgb.copy()
                        break
                    except Exception:
                        pil_thumb = None
            loaded_items.append((cid, prof.name, pil_thumb))

        def _apply_main_thread() -> None:
            if not hasattr(self, "portrait_strip"):
                return
            for child in list(self.portrait_strip.winfo_children()):
                child.destroy()
            self._portrait_ctk_images.clear()

            if not loaded_items:
                self._portrait_counts = (0, 0)
                empty_lbl = ctk.CTkLabel(
                    self.portrait_strip,
                    text=i18n.t("tab2.portrait_empty", self.current_lang),
                    text_color=THEME["subtext"],
                )
                empty_lbl.pack(padx=12, pady=18)
                self._bind_i18n(empty_lbl, "text", "tab2.portrait_empty")
                self.portrait_info_label.configure(
                    text=i18n.t("tab2.portrait_zero", self.current_lang)
                )
                return

            ready_count = 0
            for idx, (cid, cname, pil_img) in enumerate(loaded_items):
                card = ctk.CTkFrame(
                    self.portrait_strip,
                    fg_color=THEME["surface"],
                    corner_radius=8,
                )
                card.grid(row=idx // 6, column=idx % 6, padx=6, pady=6, sticky="n")

                if pil_img is not None:
                    ready_count += 1
                    ctk_img = ctk.CTkImage(
                        light_image=pil_img,
                        dark_image=pil_img,
                        size=(72, 96),
                    )
                    self._portrait_ctk_images.append(ctk_img)
                    ctk.CTkLabel(card, image=ctk_img, text="").pack(padx=8, pady=(8, 4))
                else:
                    ctk.CTkLabel(
                        card,
                        text="Pending",
                        width=72,
                        height=96,
                        fg_color=THEME["crust"],
                        text_color=THEME["subtext"],
                        corner_radius=6,
                    ).pack(padx=8, pady=(8, 4))

                ctk.CTkLabel(
                    card,
                    text=cname[:16],
                    font=ctk.CTkFont(size=12, weight="bold"),
                    text_color=THEME["text"],
                ).pack(padx=6, pady=(0, 2))
                ctk.CTkLabel(
                    card,
                    text=cid[:16],
                    font=ctk.CTkFont(size=10),
                    text_color=THEME["subtext"],
                ).pack(padx=6, pady=(0, 6))

            self._portrait_counts = (ready_count, len(loaded_items))
            self.portrait_info_label.configure(
                text=i18n.t(
                    "tab2.portrait_loaded",
                    self.current_lang,
                    ready=ready_count,
                    total=len(loaded_items),
                )
            )

        self.dispatcher.post(_apply_main_thread)

    def _refresh_reroll_scene_options(self, plan: EpisodePlan | None) -> None:
        if plan is None or not plan.scenes:
            return
        scene_ids = [sc.scene_id for sc in plan.scenes if sc.scene_id]
        if not scene_ids:
            return

        def _apply() -> None:
            if not hasattr(self, "reroll_scene_menu"):
                return
            self.reroll_scene_menu.configure(values=scene_ids)
            if self.var_reroll_scene.get() not in scene_ids:
                self.var_reroll_scene.set(scene_ids[0])
            self.var_reroll_ep.set(str(plan.episode_num))

        self.dispatcher.post(_apply)
        self._refresh_retake_shot_options(plan)

    def _refresh_retake_shot_options(self, plan: EpisodePlan | None) -> None:
        if plan is None or not plan.scenes:
            return
        shot_ids: list[str] = []
        for sc in plan.scenes:
            if sc.shots:
                for sh in sc.shots:
                    if sh.shot_id:
                        shot_ids.append(sh.shot_id)
            elif sc.scene_id:
                shot_ids.append(f"{sc.scene_id}_shot_01")
        if not shot_ids:
            return

        def _apply() -> None:
            if not hasattr(self, "retake_shot_menu"):
                return
            self.retake_shot_menu.configure(values=shot_ids)
            if self.var_retake_shot.get() not in shot_ids:
                self.var_retake_shot.set(shot_ids[0])

        self.dispatcher.post(_apply)

    def _refresh_flow_slots_ui(
        self, selected_slot: str | None = None, data_root: str | None = None
    ) -> None:
        resolved_root = (
            self.var_data_root.get() if data_root is None else data_root
        ).strip() or DEFAULT_DATA_ROOT
        slots = flow_browser_launcher.list_slots(data_root=resolved_root)
        slot_ids = [str(s.get("slot_id")) for s in slots if s.get("slot_id")]
        if not slot_ids:
            slot_ids = ["slot_1"]

        def _apply() -> None:
            if not hasattr(self, "flow_slot_menu"):
                return
            self.flow_slot_menu.configure(values=slot_ids)
            if selected_slot and selected_slot in slot_ids:
                self.var_flow_slot.set(selected_slot)
            elif self.var_flow_slot.get() not in slot_ids:
                self.var_flow_slot.set(slot_ids[0])

        if threading.current_thread() is threading.main_thread():
            _apply()
        else:
            self.dispatcher.post(_apply)

    def _load_secrets_into_ui(self) -> None:
        """Load masked secrets from <data_root>/_secrets.json into Tab 3 without exposing raw keys."""
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        stored = secrets_store.load_secrets(data_root)
        masked = stored.masked_dict()
        gemini_masked = ", ".join(masked.get("gemini_api_keys") or [])
        hf_masked_list = [m for m in (masked.get("hf_tokens") or []) if m]
        if not hf_masked_list and masked.get("hf_token"):
            hf_masked_list = [str(masked.get("hf_token"))]
        hf_masked = ", ".join(hf_masked_list)
        cf_acc_masked = str(masked.get("cloudflare_account_id") or "")
        cf_tok_masked = str(masked.get("cloudflare_api_token") or "")
        pexels_masked = str(masked.get("pexels_api_key") or "")
        bridge_tok_masked = str(masked.get("flow_bridge_token") or "")

        self._loaded_masked_secrets = {
            "gemini": gemini_masked,
            "hf": hf_masked,
            "cf_acc": cf_acc_masked,
            "cf_tok": cf_tok_masked,
            "pexels": pexels_masked,
        }

        self.var_secret_gemini.set(gemini_masked)
        self.var_secret_hf.set(hf_masked)
        self.var_secret_cf_account.set(cf_acc_masked)
        self.var_secret_cf_token.set(cf_tok_masked)
        self.var_secret_pexels.set(pexels_masked)
        self.var_chrome_port.set(str(stored.chrome_debug_port))
        self.var_chrome_profile.set(stored.chrome_user_data_dir)
        self.var_flow_token_masked.set(
            f"Token: {bridge_tok_masked or '(auto on bridge/copy)'}"
        )

        summary = (
            f"Secrets ({secrets_store.secrets_file_path(data_root)}): "
            f"Gemini={len(stored.gemini_api_keys)} key(s) [{gemini_masked or 'none'}] | "
            f"HF={len(stored.hf_tokens)} token(s) [{hf_masked or 'none'}] | "
            f"CF={cf_tok_masked or 'none'} | Pexels={pexels_masked or 'none'} | "
            f"Port={stored.chrome_debug_port}"
        )
        self.var_secrets_status.set(summary)
        self._refresh_flow_slots_ui()
        self._update_watermark_warning_banner()
        self._refresh_ledger_summary_ui()

    def _update_watermark_warning_banner(self) -> None:
        policy = self._decode_option_value(
            self.var_flow_pool_policy.get() or FlowPoolPolicy.ULTRA_PRIORITY.value,
            "flow_pool_policy",
        )
        allow_free = bool(self.var_allow_watermarked_free.get())
        if policy == FlowPoolPolicy.FREE_POOL.value or allow_free:
            self.var_watermark_warning.set(flow_account_ledger.VISIBLE_WATERMARK_WARNING)
            if hasattr(self, "watermark_warning_label"):
                self.watermark_warning_label.configure(text_color=THEME["red"])
        else:
            self.var_watermark_warning.set(i18n.t("tab3.watermark_clean", self.current_lang))
            if hasattr(self, "watermark_warning_label"):
                self.watermark_warning_label.configure(text_color=THEME["green"])

    def _refresh_voice_preset_menu(self) -> None:
        region = (self.var_voice_region.get() or VoiceRegion.BAC.value).strip()
        gender = (self.var_voice_gender.get() or "").strip()
        age = (self.var_voice_age.get() or "").strip()
        include_npc = (
            bool(self.var_include_npc_voices.get())
            if hasattr(self, "var_include_npc_voices")
            else True
        )
        matches = audio_engine.list_voice_profiles(
            region=region,
            gender=gender,
            age_group=age,
            include_npc=include_npc,
        )
        if not matches and region:
            matches = audio_engine.list_voice_profiles(
                region=region,
                gender=gender,
                include_npc=include_npc,
            )
        if not matches and region:
            matches = audio_engine.list_voice_profiles(
                region=region,
                include_npc=include_npc,
            )
        if not matches:
            matches = audio_engine.list_voice_profiles(include_npc=include_npc)
        ids = [m.profile_id for m in matches]
        if include_npc and (not region or region.lower() == VoiceRegion.BAC.value):
            npc_cat = getattr(audio_engine, "CHARACTER_NPC_VOICE_CATALOG", {})
            for p in audio_engine.list_voice_profiles(region=region or None, include_npc=True):
                if p.profile_id in npc_cat and p.profile_id not in ids:
                    ids.append(p.profile_id)
        if not ids:
            ids = ["bac_nam_trung_nien"]
        if hasattr(self, "voice_preset_menu"):
            self.voice_preset_menu.configure(values=ids)
        if self.var_voice_preset.get().strip() not in ids:
            self.var_voice_preset.set(ids[0])

    def _refresh_ledger_summary_ui(self, data_root: str | None = None) -> str:
        resolved_root = (
            self.var_data_root.get() if data_root is None else data_root
        ).strip() or DEFAULT_DATA_ROOT
        lpath = flow_account_ledger.ledger_path(resolved_root)
        lang = self.current_lang
        if not lpath.is_file():
            txt = i18n.t("tab3.ledger_no_file", lang)
        else:
            ledger = FlowAccountLedger(data_root=resolved_root)
            accts = ledger.list_accounts()
            total_c = sum(int(a.remaining_credits) for a in accts)
            ultra_c = sum(1 for a in accts if a.tier == FlowAccountTier.ULTRA.value)
            txt = i18n.t(
                "tab3.ledger_summary",
                lang,
                count=len(accts),
                ultra=ultra_c,
                credits=f"{total_c:,}",
            )

        def _apply() -> None:
            self.var_ledger_summary.set(txt)

        if threading.current_thread() is threading.main_thread():
            _apply()
        else:
            self.dispatcher.post(_apply)
        return txt

    def _on_add_flow_account(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        auth_idx = max(0, min(9, _parse_positive_int(self.var_acct_authuser.get(), 0, minimum=0)))
        tier = self.var_acct_tier.get().strip() or FlowAccountTier.FREE.value
        credits_raw = self.var_acct_credits.get().strip()
        credits = int(credits_raw) if credits_raw.isdigit() else None
        label = self.var_acct_label.get().strip()
        policy = self.var_flow_pool_policy.get().strip() or FlowPoolPolicy.ULTRA_PRIORITY.value
        allow_wm = bool(self.var_allow_watermarked_free.get())

        def _job() -> None:
            ledger = FlowAccountLedger(data_root=data_root)
            rec = ledger.register_account(
                slot_id,
                auth_idx,
                label=label,
                tier=tier,
                remaining_credits=credits,
            )
            self._refresh_ledger_summary_ui(data_root=data_root)
            self._on_refresh_flow_accounts_sync(ledger, policy=policy, allow_wm=allow_wm)
            msg = (
                f"[FlowLedger] Saved {rec.account_id}: tier={rec.tier}, "
                f"credits={rec.remaining_credits}/{rec.credit_ceiling}, watermark_forced={rec.watermark_forced}"
            )
            self.append_log(msg)
            if rec.watermark_forced:
                self.append_log(f"[FlowLedger] {flow_account_ledger.VISIBLE_WATERMARK_WARNING}")

        self._run_background(f"add_flow_acct_{slot_id}_u{auth_idx}", _job)

    def _on_refresh_flow_accounts_sync(
        self,
        ledger: FlowAccountLedger,
        *,
        policy: str | None = None,
        allow_wm: bool | None = None,
    ) -> None:
        resolved_policy = (
            self.var_flow_pool_policy.get() if policy is None else policy
        ).strip() or FlowPoolPolicy.ULTRA_PRIORITY.value
        resolved_allow_wm = (
            bool(self.var_allow_watermarked_free.get())
            if allow_wm is None
            else bool(allow_wm)
        )
        accts = ledger.list_accounts()
        lines = [
            f"=== FLOW ACCOUNT LEDGER ({ledger.path}) ===",
            f"Policy: {resolved_policy} | AllowFreeWM: {resolved_allow_wm}",
            "-" * 72,
        ]
        if not accts:
            lines.append("Chưa có tài khoản Flow nào. Hãy chọn /u/<idx>, Tier, Credits rồi bấm 'Save / Update Account'.")
        for acc in accts:
            wm = "WM_FORCED" if acc.watermark_forced else "CLEAN"
            lines.append(
                f"  {acc.account_id:10s} | tier={acc.tier:5s} | credits={acc.remaining_credits:6d}/{acc.credit_ceiling:<6d} "
                f"| {wm:9s} | reset={acc.reset_period}@{acc.reset_at_iso} | {acc.label}"
            )
        self._show_diagnostic_in_flow_box(lines)

    def _on_refresh_flow_accounts(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        policy = self.var_flow_pool_policy.get().strip() or FlowPoolPolicy.ULTRA_PRIORITY.value
        allow_wm = bool(self.var_allow_watermarked_free.get())

        def _job() -> None:
            ledger = FlowAccountLedger(data_root=data_root)
            ledger.refresh_due_resets()
            summary_txt = self._refresh_ledger_summary_ui(data_root=data_root)
            self._on_refresh_flow_accounts_sync(ledger, policy=policy, allow_wm=allow_wm)
            self.append_log(f"[FlowLedger] {summary_txt}")

        self._run_background("refresh_flow_accounts", _job)

    def _on_reset_flow_accounts(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        policy = self.var_flow_pool_policy.get().strip() or FlowPoolPolicy.ULTRA_PRIORITY.value
        allow_wm = bool(self.var_allow_watermarked_free.get())

        def _job() -> None:
            ledger = FlowAccountLedger(data_root=data_root)
            reset_list = ledger.refresh_due_resets()
            self._refresh_ledger_summary_ui(data_root=data_root)
            self._on_refresh_flow_accounts_sync(ledger, policy=policy, allow_wm=allow_wm)
            self.append_log(f"[FlowLedger] Refreshed due resets: {len(reset_list)} account(s) replenished.")

        self._run_background("reset_flow_accounts", _job)

    def _on_switch_flow_account(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        auth_idx = max(0, min(9, _parse_positive_int(self.var_acct_authuser.get(), 0, minimum=0)))

        def _job() -> None:
            bridge = flow_studio_bridge.get_active_flow_bridge()
            res = flow_browser_launcher.switch_slot_account(
                slot_id,
                auth_idx,
                data_root=data_root,
                bridge=bridge,
            )
            self.append_log(
                f"[SwitchAccount] {slot_id} -> /u/{auth_idx}: ok={res.get('ok')} "
                f"({res.get('method') or res.get('url') or res.get('error') or ''})"
            )
            if bridge is not None and bridge.is_running:
                self._update_flow_bridge_indicator(bridge.port, True, bridge.get_health_snapshot())

        self._run_background(f"switch_acct_{slot_id}_u{auth_idx}", _job)

    def _on_create_backup_snapshot(self) -> None:
        if threading.current_thread() is not threading.main_thread():
            return
        slug = self.var_slug.get().strip() or "studio"
        confirmed = messagebox.askyesno(
            i18n.t("dialog.backup_title", self.current_lang),
            i18n.t("dialog.backup_body", self.current_lang),
        )
        if not confirmed:
            self.append_log("[Backup] Đã hủy theo lựa chọn người dùng (strict on-demand).")
            return

        repo_root = Path(__file__).resolve().parent

        def _job() -> None:
            res = backup_manager.create_snapshot(
                repo_root,
                label=f"gui_{slug}",
                explicit_user_request=True,
                run_tests=False,
            )
            kb = float(res.get("total_compressed_bytes", 0)) / 1024.0
            self.append_log(
                f"📦 [Backup Snapshot OK] {res['snapshot_dir']} | {res['total_files']} files | "
                f"{kb:.1f} KiB | sha256={str(res['archive_sha256'])[:16]}..."
            )

        self._run_background("backup_snapshot", _job)

    def _on_preview_batch_plan(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_render_ep.get(), 1, minimum=1)

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, _mem = self._ensure_project_loaded(cfg_in)
            sb = episode_dir(cfg, ep_num) / "storyboard.json"
            if not sb.is_file():
                msg = f"Batch Plan: chưa tìm thấy storyboard cho Ep {ep_num:03d} — hãy chạy 'Plan Episodes' trước."
                self.dispatcher.post(lambda m=msg: self.var_batch_plan_summary.set(m))
                self.append_log(f"[BatchPlan] {msg}")
                return
            plan = story_engine.load_storyboard(sb)
            all_shots: list[ShotSpec] = []
            director = ShotDirector()
            for sc in plan.scenes:
                if sc.shots:
                    all_shots.extend(sc.shots)
                else:
                    all_shots.extend(
                        director.split_scene_into_shots(
                            sc,
                            float(sc.measured_audio_sec or sc.target_duration_sec or 4.5),
                            bible=bible,
                            dialogue_prompt_mode=cfg.dialogue_prompt_mode,
                        )
                    )
            ledger = FlowAccountLedger(data_root=cfg.data_root)
            report = BatchShotPlanner.split_shots_into_batches(
                all_shots,
                ledger,
                policy=cfg.flow_pool_policy,
                model_mode=cfg.flow_model_mode,
                allow_watermarked_free=cfg.allow_watermarked_free,
            )
            summary = (
                f"Batch Plan Ep {ep_num:03d} ({report.policy}/{report.model_mode}): "
                f"{len(all_shots)} shot(s) -> {len(report.batches)} batch(es) "
                f"| est_credits={report.total_estimated_credits} | unassigned={len(report.unassigned_shots)}"
            )
            has_warn = bool(report.warnings)

            def _apply_summary() -> None:
                self.var_batch_plan_summary.set(summary)
                if hasattr(self, "batch_plan_label"):
                    self.batch_plan_label.configure(
                        text_color=THEME["yellow"] if has_warn else THEME["green"]
                    )

            self.dispatcher.post(_apply_summary)
            self.append_log(f"[BatchPlan] {summary}")
            for b in report.batches:
                wm = "WATERMARK" if b.watermark_forced else "CLEAN"
                self.append_log(
                    f"  - Batch {b.batch_index}: {b.account_id} (/u/{b.authuser_index}, {b.tier}, {wm}) "
                    f"-> {len(b.shot_ids)} shot(s), est={b.estimated_credits} cr"
                )
            for w in report.warnings:
                self.append_log(f"  [BatchPlan Warning] {w}")

        self._run_background(f"batch_plan_ep_{ep_num:03d}", _job)

    def _on_save_secrets(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        raw_gemini = self.var_secret_gemini.get().strip()
        raw_hf = self.var_secret_hf.get().strip()
        raw_cf_acc = self.var_secret_cf_account.get().strip()
        raw_cf_tok = self.var_secret_cf_token.get().strip()
        raw_pexels = self.var_secret_pexels.get().strip()
        port_val = _parse_positive_int(
            self.var_chrome_port.get(),
            secrets_store.DEFAULT_CHROME_DEBUG_PORT,
            minimum=1,
        )
        if port_val > 65535:
            port_val = secrets_store.DEFAULT_CHROME_DEBUG_PORT
        chrome_profile = self.var_chrome_profile.get().strip()
        masked_snap = dict(self._loaded_masked_secrets)

        def _job() -> None:
            existing = secrets_store.load_secrets(data_root)

            def _resolve_field(entered: str, prev_masked: str, prev_raw: str) -> str:
                if not entered:
                    return ""
                if prev_masked and entered == prev_masked:
                    return prev_raw
                return entered

            def _resolve_list_field(
                entered: str, prev_masked: str, existing_list: list[str]
            ) -> list[str]:
                if not entered:
                    return []
                if prev_masked and entered == prev_masked:
                    return list(existing_list)
                buckets: defaultdict[str, deque[str]] = defaultdict(deque)
                for k in existing_list:
                    buckets[secrets_store.mask_secret(k)].append(k)
                parts = [
                    p.strip()
                    for p in entered.replace(";", ",").replace("\n", ",").split(",")
                    if p.strip()
                ]
                return [
                    buckets[p].popleft() if buckets.get(p) else p
                    for p in parts
                ]

            gemini_keys = _resolve_list_field(
                raw_gemini, str(masked_snap.get("gemini") or ""), existing.gemini_api_keys
            )
            hf_tokens = _resolve_list_field(
                raw_hf, str(masked_snap.get("hf") or ""), existing.hf_tokens
            )

            updated = secrets_store.SecretsConfig(
                gemini_api_keys=gemini_keys,
                hf_token=hf_tokens[0] if hf_tokens else "",
                hf_tokens=hf_tokens,
                cloudflare_account_id=_resolve_field(
                    raw_cf_acc, str(masked_snap.get("cf_acc") or ""), existing.cloudflare_account_id
                ),
                cloudflare_api_token=_resolve_field(
                    raw_cf_tok, str(masked_snap.get("cf_tok") or ""), existing.cloudflare_api_token
                ),
                pexels_api_key=_resolve_field(
                    raw_pexels, str(masked_snap.get("pexels") or ""), existing.pexels_api_key
                ),
                chrome_debug_port=port_val,
                chrome_user_data_dir=chrome_profile,
                flow_bridge_token=existing.flow_bridge_token,
            )
            saved_path = secrets_store.save_secrets(updated, data_root)
            masked_summary = updated.masked_dict()
            self.dispatcher.post(self._load_secrets_into_ui)
            self.append_log(
                f"[Secrets] Saved masked config -> {saved_path} "
                f"(Gemini={len(updated.gemini_api_keys)} key(s), "
                f"HF={len(updated.hf_tokens)} token(s) [{masked_summary['hf_token'] or 'none'}], "
                f"Port={updated.chrome_debug_port})"
            )

        self._run_background("save_secrets", _job)

    def _copy_token_main_thread(self, raw_token: str, *, suffix: str = "") -> None:
        if not raw_token:
            return
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(raw_token)
            self.root.update_idletasks()
        except Exception:
            pass
        masked = secrets_store.mask_secret(raw_token)
        self.var_flow_token_masked.set(f"Token: {masked}{suffix}")

    def _update_flow_bridge_indicator(
        self,
        port: int,
        running: bool,
        health: dict[str, Any] | None = None,
    ) -> None:
        lang = self.current_lang

        def _apply() -> None:
            if running:
                active_cnt = len((health or {}).get("active_slots") or [])
                healthy_cnt = len((health or {}).get("healthy_slots") or [])
                q_depth = int((health or {}).get("queue_depth") or 0)
                self.var_flow_bridge_status.set(
                    i18n.t(
                        "tab3.bridge_running",
                        lang,
                        port=port,
                        active=active_cnt,
                        healthy=healthy_cnt,
                        queue=q_depth,
                    )
                )
                if hasattr(self, "flow_bridge_status_label"):
                    self.flow_bridge_status_label.configure(text_color=THEME["green"])
                if hasattr(self, "flow_bridge_toggle_btn"):
                    self.flow_bridge_toggle_btn.configure(
                        text=i18n.t("tab3.stop_bridge", lang, port=port)
                    )
            else:
                self.var_flow_bridge_status.set(
                    i18n.t("tab3.bridge_stopped", lang, port=port)
                )
                if hasattr(self, "flow_bridge_status_label"):
                    self.flow_bridge_status_label.configure(text_color=THEME["yellow"])
                if hasattr(self, "flow_bridge_toggle_btn"):
                    self.flow_bridge_toggle_btn.configure(
                        text=i18n.t("tab3.start_bridge", lang, port=port)
                    )

        self.dispatcher.post(_apply)

    def _on_create_flow_slot(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        browser_choice = self.var_flow_browser.get().strip() or "auto"

        def _job() -> None:
            slot = flow_browser_launcher.create_slot(
                browser_id=browser_choice, data_root=data_root
            )
            self._refresh_flow_slots_ui(selected_slot=slot["slot_id"], data_root=data_root)
            self.append_log(
                f"[FlowSlot] Created {slot['slot_id']} -> {slot['profile_dir']}"
            )

        self._run_background("create_flow_slot", _job)

    def _on_copy_flow_bridge_token(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT

        def _job() -> None:
            token = secrets_store.ensure_flow_bridge_token(data_root)
            masked = secrets_store.mask_secret(token)
            self.dispatcher.post(
                lambda t=token: self._copy_token_main_thread(t, suffix=" (copied)")
            )
            self.append_log(f"[FlowBridge] Copied bridge token ({masked}) to clipboard.")

        self._run_background("copy_flow_token", _job)

    def _on_bridge_state_changed(self, health: dict[str, Any]) -> None:
        """Lightweight in-memory callback invoked whenever a browser slot heartbeats."""
        port = int(health.get("port") or flow_studio_bridge.DEFAULT_FLOW_PORT)
        self._update_flow_bridge_indicator(port, True, health)
        slots_map = dict(health.get("slots") or {})
        if not slots_map:
            return

        def _apply_edge_badge() -> None:
            sid = self.var_flow_slot.get().strip() or next(iter(slots_map.keys()))
            sinfo = slots_map.get(sid) or next(iter(slots_map.values()))
            dbg = sinfo.get("debug_port") or flow_browser_launcher.slot_debug_port(sinfo.get("slot_id"))
            tab_title = str(sinfo.get("tab_title") or "").strip()
            tab_url = str(sinfo.get("tab_url") or "").strip()
            badge = (
                f"🟢 ĐÃ NHẬN DIỆN EDGE [{sinfo.get('slot_id')}] · Addon ONLINE · CDP 127.0.0.1:{dbg} "
                f"· Tab: {(tab_title or tab_url or 'flow.google.com')[:68]}"
            )
            self.var_edge_detect_status.set(badge)
            if hasattr(self, "edge_detect_label"):
                self.edge_detect_label.configure(text_color=THEME["green"])

        self.dispatcher.post(_apply_edge_badge)

    def _apply_live_edge_identity(self, edge_info: dict[str, Any]) -> None:
        sid = edge_info.get("slot_id") or "slot_1"
        pid = int(edge_info.get("primary_pid") or 0)
        dbg = int(edge_info.get("debug_port") or 0)
        cdp_ok = bool(edge_info.get("cdp_open"))
        addon_ok = bool(edge_info.get("addon_online"))
        tab_lbl = (edge_info.get("active_tab_title") or edge_info.get("active_tab_url") or "Chưa mở tab Flow")[:64]

        if addon_ok or cdp_ok or pid > 0:
            color = THEME["green"] if addon_ok else THEME["yellow"]
            icon = "🟢" if addon_ok else "🟡"
            addon_txt = "Addon ONLINE" if addon_ok else "Chờ Addon (nhấn F5 tab Flow)"
            msg = (
                f"{icon} ĐÃ NHẬN DIỆN EDGE [{sid}] · PID={pid or '?'} · CDP 127.0.0.1:{dbg}({'OPEN' if cdp_ok else 'wait'}) "
                f"· {addon_txt} · {tab_lbl}"
            )
        else:
            color = THEME["subtext"]
            msg = f"⚪ Cửa sổ Edge [{sid}] chưa mở (CDP {dbg} đóng). Bấm '🚀 Mở Edge Chuyên Dụng' để bật."

        def _apply() -> None:
            self.var_edge_detect_status.set(msg)
            if hasattr(self, "edge_detect_label"):
                self.edge_detect_label.configure(text_color=color)

        self.dispatcher.post(_apply)

    def _on_header_open_edge_and_test_tab(self) -> None:
        try:
            self.tabview.set(TAB_NAMES[2])
        except Exception:
            pass
        self._on_launch_flow_slot()

    def _stop_bridge_and_cdp(self) -> None:
        drv = getattr(self, "_cdp_slot_driver", None)
        if drv is not None:
            try:
                drv.stop()
            except Exception:
                pass
            self._cdp_slot_driver = None
        flow_studio_bridge.stop_flow_bridge()

    def _ensure_cdp_slot_driver(
        self, bridge: flow_studio_bridge.FlowStudioBridge, slot_id: str, data_root: str
    ) -> None:
        if os.path.normcase(os.path.abspath(str(data_root))) != os.path.normcase(
            os.path.abspath(DEFAULT_DATA_ROOT)
        ):
            return
        from making_movie.flow_cdp_driver import CdpFlowSlotDriver

        drv = getattr(self, "_cdp_slot_driver", None)
        if drv is not None and getattr(drv, "slot_id", "") == slot_id and getattr(drv, "bridge", None) is bridge:
            drv.start()
            return
        if drv is not None:
            try:
                drv.stop()
            except Exception:
                pass
        self._cdp_slot_driver = CdpFlowSlotDriver(bridge, slot_id=slot_id, data_root=data_root).start()

    def _on_toggle_flow_bridge(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )
        if port > 65535:
            port = flow_studio_bridge.DEFAULT_FLOW_PORT

        def _job() -> None:
            active = flow_studio_bridge.get_active_flow_bridge()
            if active is not None and active.is_running:
                old_port = active.port
                self._stop_bridge_and_cdp()
                self._update_flow_bridge_indicator(old_port, False)
                self.append_log(f"[FlowBridge] Stopped 127.0.0.1:{old_port}")
                return

            bridge = flow_studio_bridge.get_flow_bridge(
                port=port,
                data_root=data_root,
                log_fn=lambda msg: self.append_log(f"[FlowBridge] {msg}"),
                on_state_change=self._on_bridge_state_changed,
                account_ledger=FlowAccountLedger(data_root=data_root),
            )
            flow_browser_launcher.sync_addon_local_bridge_config(
                bridge.token, bridge.port, data_root=data_root
            )
            self._ensure_cdp_slot_driver(bridge, slot_id, data_root)
            health = bridge.get_health_snapshot()
            masked = secrets_store.mask_secret(bridge.token)
            self.dispatcher.post(
                lambda m=masked: self.var_flow_token_masked.set(f"Token: {m}")
            )
            self._update_flow_bridge_indicator(bridge.port, True, health)

        self._run_background("toggle_flow_bridge", _job)

    def _on_refresh_flow_bridge_status(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job() -> None:
            active = flow_studio_bridge.get_active_flow_bridge()
            health = active.get_health_snapshot() if (active is not None and active.is_running) else None
            if active is not None and active.is_running and health is not None:
                self._update_flow_bridge_indicator(active.port, True, health)
                self.append_log(
                    f"[FlowBridge] 127.0.0.1:{active.port} active={health.get('active_slots')}, "
                    f"healthy={health.get('healthy_slots')}"
                )
            else:
                self._update_flow_bridge_indicator(port, False)
                self.append_log(f"[FlowBridge] 127.0.0.1:{port} is Stopped.")
            edge_info = flow_browser_launcher.detect_running_slot_edge(
                slot_id,
                data_root=data_root,
                bridge_health=health,
            )
            self._apply_live_edge_identity(edge_info)

        self._run_background("refresh_flow_bridge", _job)

    def _on_launch_flow_slot(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        browser_choice = self.var_flow_browser.get().strip() or "msedge"
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job() -> None:
            active = flow_studio_bridge.get_active_flow_bridge()
            ledger = FlowAccountLedger(data_root=data_root)
            if active is None or not active.is_running:
                active = flow_studio_bridge.get_flow_bridge(
                    port=port,
                    data_root=data_root,
                    log_fn=lambda msg: self.append_log(f"[FlowBridge] {msg}"),
                    on_state_change=self._on_bridge_state_changed,
                    account_ledger=ledger,
                )
            else:
                active.on_state_change = self._on_bridge_state_changed
                if getattr(active, "account_ledger", None) is None:
                    active.account_ledger = ledger

            token = active.token or secrets_store.ensure_flow_bridge_token(data_root)
            flow_browser_launcher.sync_addon_local_bridge_config(
                token, active.port, data_root=data_root
            )
            self._ensure_cdp_slot_driver(active, slot_id, data_root)
            self.dispatcher.post(
                lambda t=token: self._copy_token_main_thread(t, suffix=" (auto-synced)")
            )
            self._update_flow_bridge_indicator(
                active.port, True, active.get_health_snapshot()
            )
            launch_res = flow_browser_launcher.launch_flow_slot(
                slot_id=slot_id,
                browser_choice=browser_choice,
                bridge_port=active.port,
                data_root=data_root,
            )
            self._refresh_flow_slots_ui(selected_slot=slot_id, data_root=data_root)
            if not launch_res.get("ok"):
                self.append_log(
                    f"[FlowSlot] Launch failed for {slot_id}: {launch_res.get('error')}"
                )
                return

            b_lbl = (launch_res.get("browser") or {}).get("label", browser_choice)
            dbg_port = launch_res.get("debug_port")
            self.append_log(
                f"🚀 [AskCpl-Edge] Đã mở {slot_id} ({b_lbl}, PID={launch_res.get('pid')}, "
                f"CDP=127.0.0.1:{dbg_port}) -> {launch_res.get('url')}"
            )

            # Wait up to 6s for CDP 9331 & Addon heartbeat so exact Edge identity lights up green immediately
            t_deadline = time.monotonic() + 6.0
            edge_info: dict[str, Any] = {}
            while time.monotonic() < t_deadline:
                health_now = active.get_health_snapshot()
                edge_info = flow_browser_launcher.detect_running_slot_edge(
                    slot_id,
                    data_root=data_root,
                    bridge_health=health_now,
                    scan_processes=False,
                    persist_status=False,
                )
                if edge_info.get("addon_online") and edge_info.get("cdp_open"):
                    break
                time.sleep(0.5)

            health_final = active.get_health_snapshot()
            edge_info = flow_browser_launcher.detect_running_slot_edge(
                slot_id,
                data_root=data_root,
                bridge_health=health_final,
                scan_processes=True,
                persist_status=True,
            )
            flow_browser_launcher.boost_slot_browser_priority(slot_id, data_root=data_root)
            self._update_flow_bridge_indicator(active.port, True, health_final)
            self._apply_live_edge_identity(edge_info)
            self.append_log(
                f"✅ [Nhận Diện Edge] slot={slot_id} | root_pids={edge_info.get('root_pids')} | "
                f"cdp=127.0.0.1:{edge_info.get('debug_port')}({edge_info.get('cdp_open')}) | "
                f"addon_online={edge_info.get('addon_online')} | tab={edge_info.get('active_tab_url') or '-'}"
            )

        self._run_background(f"launch_flow_{slot_id}", _job)

    def _on_boost_flow_browser(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"

        def _job() -> None:
            res = flow_browser_launcher.boost_slot_browser_priority(slot_id, data_root=data_root)
            active = flow_studio_bridge.get_active_flow_bridge()
            health = active.get_health_snapshot() if (active is not None and active.is_running) else None
            edge_info = flow_browser_launcher.detect_running_slot_edge(
                slot_id,
                data_root=data_root,
                bridge_health=health,
            )
            self._apply_live_edge_identity(edge_info)
            self.append_log(
                f"⚡ [Boost Edge] {slot_id}: Đã bơm ưu tiên {res.get('boosted')}/{res.get('total_processes')} "
                f"tiến trình (root_pids={res.get('root_pids')}, tắt EcoQoS={res.get('ecoqos_disabled')})"
            )

        self._run_background(f"boost_edge_{slot_id}", _job)

    def _ensure_bridge_for_test_job(
        self, data_root: str, port: int, slot_id: str = "slot_1"
    ) -> flow_studio_bridge.FlowStudioBridge:
        active = flow_studio_bridge.get_active_flow_bridge()
        ledger = FlowAccountLedger(data_root=data_root)
        if active is None or not active.is_running:
            active = flow_studio_bridge.get_flow_bridge(
                port=port,
                data_root=data_root,
                log_fn=lambda msg: self.append_log(f"[FlowBridge] {msg}"),
                on_state_change=self._on_bridge_state_changed,
                account_ledger=ledger,
            )
            flow_browser_launcher.sync_addon_local_bridge_config(
                active.token, active.port, data_root=data_root
            )
        else:
            active.on_state_change = self._on_bridge_state_changed
            if getattr(active, "account_ledger", None) is None:
                active.account_ledger = ledger
        self._ensure_cdp_slot_driver(active, slot_id or "slot_1", data_root)
        return active

    def _show_diagnostic_in_flow_box(self, lines: list[str]) -> None:
        text = "\n".join(lines)

        def _apply() -> None:
            if hasattr(self, "flow_table_box"):
                self.flow_table_box.delete("1.0", "end")
                self.flow_table_box.insert("1.0", text)

        self.dispatcher.post(_apply)

    def _on_test_flow_inspect_dom(self) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job() -> None:
            bridge = self._ensure_bridge_for_test_job(data_root, port, slot_id)
            health = bridge.get_health_snapshot()
            edge_info = flow_browser_launcher.detect_running_slot_edge(
                slot_id,
                data_root=data_root,
                bridge_health=health,
            )
            self._apply_live_edge_identity(edge_info)

            report = [
                f"=== CHẨN ĐOÁN NHẬN DIỆN MICROSOFT EDGE [{slot_id}] (0 TÍN DỤNG) ===",
                f"• Cửa sổ Edge đang mở : {edge_info.get('window_open')} (PID gốc={edge_info.get('primary_pid')}, tất cả PID={edge_info.get('root_pids')})",
                f"• Cổng định danh CDP  : 127.0.0.1:{edge_info.get('debug_port')} -> {'ĐANG MỞ' if edge_info.get('cdp_open') else 'CHƯA MỞ'} ({edge_info.get('browser_version') or '-'})",
                f"• Hồ sơ cách ly       : {edge_info.get('profile_dir')}",
                f"• Tiện ích Flow Addon : {'ONLINE (Sẵn sàng nhận lệnh)' if edge_info.get('addon_online') else 'CHƯA KẾT NỐI (hãy bấm Mở Edge Chuyên Dụng hoặc nhấn F5 tab Flow)'}",
                f"• Tab Google Flow     : {edge_info.get('active_tab_title') or '-'} | {edge_info.get('active_tab_url') or '-'}",
                "-" * 74,
            ]

            meta = flow_studio_bridge.inspect_flow_slot_dom(
                timeout_sec=15.0,
                bridge=bridge,
                port=bridge.port,
                data_root=data_root,
            )
            if isinstance(meta, dict):
                btns = [
                    b.get("text") or b.get("aria")
                    for b in (meta.get("buttons") or [])[:14]
                    if (b.get("text") or b.get("aria"))
                ]
                prompt_ok = meta.get("prompt_found") if "prompt_found" in meta else meta.get("composerFound")
                vid_cnt = meta.get("video_element_count") if "video_element_count" in meta else meta.get("videoCount")
                card_cnt = meta.get("play_trigger_count") if "play_trigger_count" in meta else meta.get("playableCardCount")
                cap_urls = meta.get("captured_main_urls") if "captured_main_urls" in meta else (meta.get("capturedMediaUrls") or [])
                report.extend(
                    [
                        "✅ KẾT QUẢ QUÉT DOM TRỰC TIẾP TRÊN TAB FLOW:",
                        f"  - URL thực tế           : {meta.get('url')}",
                        f"  - Thấy ô nhập prompt    : {prompt_ok} ({meta.get('composerTag') or 'ProseMirror'})",
                        f"  - Đang tạo video dở     : {meta.get('isGenerating', False)}",
                        f"  - Thẻ <video> / Nút ▶   : video={vid_cnt} | card_play={card_cnt}",
                        f"  - Media URLs bắt được   : {len(cap_urls or [])}",
                        f"  - Các nút trên màn hình : {btns}",
                    ]
                )
                self.append_log(
                    f"🔍 [Inspect DOM] OK trên {slot_id}: composer={meta.get('composerFound')}, "
                    f"playableCards={meta.get('playableCardCount')}, videos={meta.get('videoCount')}"
                )
            else:
                report.append(
                    "⚠️ Chưa nhận được phản hồi DOM từ Addon. Nếu cửa sổ Edge này được mở từ phiên cũ, "
                    "hãy vào edge://extensions bấm Reload (↻) tiện ích MakingMovie Flow Worker rồi F5 tab Flow!"
                )
                self.append_log("[Inspect DOM] Chưa nhận được phản hồi từ Addon (kiểm tra F5 tab Flow trên Edge).")

            self._show_diagnostic_in_flow_box(report)

        self._run_background("test_flow_inspect_dom", _job)

    def _on_test_flow_harvest_video(self) -> None:
        cfg_snap = self._build_current_config()
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            bridge = self._ensure_bridge_for_test_job(cfg_in.data_root, port, slot_id)
            out_dir = Path(cfg_in.data_root) / (cfg_in.project_slug or "pilot_huyenhuyen")
            out_dir.mkdir(parents=True, exist_ok=True)
            harvest_mp4 = out_dir / "Harvested_Edge_Clip.mp4"
            self.append_log(f"📥 [Harvest 0-Credit] Đang gặt video sẵn có trên Edge ({slot_id}) -> {harvest_mp4}...")
            got = flow_studio_bridge.harvest_latest_flow_video(
                harvest_mp4,
                timeout_sec=35.0,
                bridge=bridge,
                port=bridge.port,
                data_root=cfg_in.data_root,
            )
            if got is not None and got.is_file():
                sz_mb = got.stat().st_size / 1048576.0
                qa_note = "Đang kiểm tra QA..."
                try:
                    from making_movie import visual_qa_gate

                    q1 = visual_qa_gate.check_video_segment_quality(got, context="gui_harvest")
                    q2 = visual_qa_gate.check_non_rigid_video_motion(got, context="gui_harvest")
                    qa_note = f"ĐẠT QA ({q1.get('width')}x{q1.get('height')}, motion_diff={q2.get('mean_diff'):.2f})"
                except Exception as exc:
                    qa_note = f"Ghi chú QA: {exc}"
                msg = f"🎉 ĐÃ GẶT VIDEO THÀNH CÔNG (0 TÍN DỤNG): {got} ({sz_mb:.2f} MiB) | {qa_note}"
                self.append_log(msg)
                self._show_diagnostic_in_flow_box(["=== KẾT QUẢ GẶT VIDEO TRÊN EDGE (0 TÍN DỤNG) ===", msg])
                if os.name == "nt":
                    subprocess.Popen(["explorer.exe", f"/select,{got}"])
            else:
                warn = "⚠️ Không tìm thấy thẻ video nào sẵn sàng trên tab Flow hiện tại (hãy mở vào Bộ sưu tập có video trên Edge)."
                self.append_log(warn)
                self._show_diagnostic_in_flow_box([warn])

        self._run_background("test_flow_harvest", _job)

    def _on_test_render_one_shot(self) -> None:
        cfg_snap = self._build_current_config()
        camera_style, selected_vfx, bgm_mood = self._snapshot_style_overrides()
        ep_num = _parse_positive_int(self.var_render_ep.get(), 1, minimum=1)
        offline = bool(self.var_offline_tts.get())
        slot_id = self.var_flow_slot.get().strip() or "slot_1"
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job(
            cfg_in: ProjectConfig = cfg_snap,
            cam_style: str = camera_style,
            vfx_list: list[str] = selected_vfx,
            mood: str = bgm_mood,
        ) -> None:
            bridge = self._ensure_bridge_for_test_job(cfg_in.data_root, port, slot_id)
            # If default slug has no storyboard yet, auto-switch to thu_nghiem_online_v3 if available
            cand_sb = episode_dir(cfg_in, ep_num) / "storyboard.json"
            alt_slug = "thu_nghiem_online_v3"
            alt_sb = Path(cfg_in.data_root) / alt_slug / "episodes" / f"ep_{ep_num:03d}" / "storyboard.json"
            if not cand_sb.is_file() and alt_sb.is_file():
                cfg_in.project_slug = alt_slug
                self.dispatcher.post(lambda: self.var_slug.set(alt_slug))

            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            cfg.require_generative_motion = True
            sb = episode_dir(cfg, ep_num) / "storyboard.json"
            if not sb.is_file():
                self.append_log(f"[Test 1-Shot] Chưa có storyboard cho '{cfg.project_slug}', đang tự khởi tạo kịch bản mẫu 4 cảnh...")
                bible, plans, mem = story_engine.plan_episodes_from_idea(
                    cfg,
                    bible,
                    mem,
                    cfg.title or "Thanh Vân Thiên Kiếp",
                    num_episodes=1,
                    scenes_per_episode=4,
                    target_episode_sec=32.0,
                )
                ShotDirector().direct_episode(
                    plans[0],
                    [float(sc.target_duration_sec or 4.5) for sc in plans[0].scenes],
                    bible=bible,
                    dialogue_prompt_mode=cfg.dialogue_prompt_mode,
                )
                story_engine.save_storyboard(plans[0], sb)
                plan = plans[0]
            else:
                plan = story_engine.load_storyboard(sb)

            self._apply_style_overrides(
                plan,
                camera_style=cam_style,
                selected_vfx=vfx_list,
                bgm_mood=mood,
            )
            self.set_progress(0.02)
            self.append_log(
                f"🎬 [Test 1-Shot] Bắt đầu dựng thử 1 cú máy đầu tiên cho '{cfg.project_slug}' "
                f"(model={cfg.flow_model_mode}, ~12 tín dụng)..."
            )
            res = render_pipeline.render_episode(
                cfg,
                bible,
                plan,
                allow_network_tts=not offline,
                progress_cb=lambda msg, frac: (
                    self.set_progress(frac),
                    self.append_log(f"[1-Shot {int(round(frac * 100)):3d}%] {msg}"),
                ),
                require_generative_motion=True,
                flow_bridge=bridge,
                bridge_port=bridge.port,
                max_shots=1,
            )
            self.set_progress(1.0)
            out_p = Path(res.output_mp4)
            for w in res.warnings:
                self.append_log(f"[1-Shot Warning] {w}")
            if getattr(res, "raw_flow_audio_path", ""):
                self.append_log(f"[1-Shot Audio] Raw Flow Audio: {res.raw_flow_audio_path}")
            if getattr(res, "audio_artifacts", None):
                self.append_log(f"[1-Shot Audio] Stems: {res.audio_artifacts}")
            summary = (
                f"🎉 [Test 1-Shot OK] -> {out_p} ({res.duration_sec:.2f}s, "
                f"{res.size_bytes / 1048576.0:.2f} MiB, sources={res.scene_sources})\n"
                f"💡 Cú máy 1 đã được lưu tại {out_p.parent / 'shots'} — khi bấm 'Render Episode' trọn tập sẽ tự dùng lại (không tốn lại 12 tín dụng)!"
            )
            self.append_log(summary)
            self._show_diagnostic_in_flow_box(["=== HOÀN TẤT DỰNG THỬ 1 CÚ MÁY ===", summary])
            if os.name == "nt" and out_p.is_file():
                subprocess.Popen(["explorer.exe", f"/select,{out_p}"])

        self._run_background(f"test_1shot_ep_{ep_num:03d}", _job)

    def _on_launch_chrome(self, target_url: str, label: str) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        port = _parse_positive_int(
            self.var_chrome_port.get(),
            secrets_store.DEFAULT_CHROME_DEBUG_PORT,
            minimum=1,
        )
        profile = self.var_chrome_profile.get().strip() or str(
            Path(data_root) / "_chrome_flow_profile"
        )

        def _job() -> None:
            proc = flow_browser_bridge.launch_chrome_debug(
                target_url,
                port=port,
                user_data_dir=profile,
            )
            if proc is None:
                self.append_log(f"[Chrome:{label}] Chrome executable not found or failed to launch.")
                return
            self.append_log(
                f"[Chrome:{label}] Launched Chrome debug port {port} (profile={profile}) -> {target_url}"
            )
            is_open = flow_browser_bridge.is_chrome_debug_port_open(port)
            self._update_port_indicator(port, is_open)

        self._run_background(f"launch_chrome_{label.lower()}", _job)

    def _update_port_indicator(self, port: int, is_open: bool) -> None:
        def _apply() -> None:
            state_txt = "Open" if is_open else "Closed"
            self.var_port_status.set(f"Port {port}: {state_txt}")
            if hasattr(self, "port_status_label"):
                self.port_status_label.configure(
                    text_color=THEME["green"] if is_open else THEME["red"]
                )

        self.dispatcher.post(_apply)

    def _on_check_chrome_port(self) -> None:
        port = _parse_positive_int(
            self.var_chrome_port.get(),
            secrets_store.DEFAULT_CHROME_DEBUG_PORT,
            minimum=1,
        )

        def _job() -> None:
            is_open = flow_browser_bridge.is_chrome_debug_port_open(port)
            self._update_port_indicator(port, is_open)
            self.append_log(
                f"[Chrome] Debug port {port} status: {'Open' if is_open else 'Closed'}"
            )

        self._run_background("check_chrome_port", _job)

    def _on_auto_push_flow_batch(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)
        all_tiers = bool(self.var_flow_all_tiers.get())
        port = _parse_positive_int(
            self.var_chrome_port.get(),
            secrets_store.DEFAULT_CHROME_DEBUG_PORT,
            minimum=1,
        )

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            if not flow_browser_bridge.is_chrome_debug_port_open(port):
                self._update_port_indicator(port, False)
                self.append_log(
                    f"[FlowBatch] Chrome debug port {port} is Closed. Launch Chrome (Flow) and sign in first."
                )
                return

            self._update_port_indicator(port, True)
            cfg, bible, _mem = self._ensure_project_loaded(cfg_in)
            sb = episode_dir(cfg, ep_num) / "storyboard.json"
            if not sb.is_file():
                raise FileNotFoundError(f"Storyboard missing: {sb}. Plan episodes first.")
            plan = story_engine.load_storyboard(sb)
            inbox = quota_bridge.scan_inbox_clips(cfg, ep_num)
            ep_inbox = episode_dir(cfg, ep_num) / "inbox_clips"
            ep_inbox.mkdir(parents=True, exist_ok=True)

            target_tiers = (
                {"TIER_S", "TIER_A", "TIER_B"} if all_tiers else {"TIER_S", "TIER_A"}
            )
            pushed = 0
            for sc in plan.scenes:
                if sc.scene_tier not in target_tiers:
                    continue
                if sc.scene_id in inbox:
                    continue
                is_tier_s = sc.scene_tier == "TIER_S"
                out_path = ep_inbox / (
                    f"{sc.scene_id}.mp4" if is_tier_s else f"{sc.scene_id}.png"
                )
                ingredients = [
                    Path(bible.characters[cid].portrait_path)
                    for cid in sc.characters_present
                    if cid in bible.characters
                    and bible.characters[cid].portrait_path
                    and Path(bible.characters[cid].portrait_path).is_file()
                ]
                prompt = (
                    (sc.video_prompt_en if is_tier_s else sc.image_prompt_en).strip()
                    or sc.visual_prompt
                )
                self.append_log(f"[FlowBatch] Pushing {sc.scene_id} ({sc.scene_tier}) to Google Flow...")
                res = flow_browser_bridge.submit_flow_job(
                    prompt,
                    out_path,
                    ingredient_paths=ingredients or None,
                    port=port,
                    prefer_video=is_tier_s,
                )
                if res is not None and Path(res).is_file():
                    pushed += 1
                    self.append_log(f"[FlowBatch] Saved {sc.scene_id} -> {res}")
                else:
                    self.append_log(
                        f"[FlowBatch] Stopped/skipped {sc.scene_id} (Flow unavailable, login gate, or credits exhausted)."
                    )
                    break

            self._populate_flow_table(cfg, plan)
            self.append_log(f"[FlowBatch] Completed: {pushed} asset(s) saved into {ep_inbox}")

        self._run_background("auto_push_flow_batch", _job)

    def _on_generate_portraits(self) -> None:
        cfg_snap = self._build_current_config()

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            self.append_log(f"[Portraits] Generating/refreshing 3D CG portraits for '{cfg.project_slug}'...")
            portraits = story_engine.ensure_character_portraits(cfg, bible)
            self.active_config, self.active_bible, self.active_memory = cfg, bible, mem
            self._refresh_bible_viewer(bible, mem)
            self._refresh_portrait_previews(cfg, bible)
            self.append_log(f"[Portraits] Ready: {len(portraits)} character portrait(s).")

        self._run_background("generate_portraits", _job)

    def _on_reroll_scene(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_reroll_ep.get(), 1, minimum=1)
        scene_id = self.var_reroll_scene.get().strip() or "scene_001"

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, _mem = self._ensure_project_loaded(cfg_in)
            sb_path = episode_dir(cfg, ep_num) / "storyboard.json"
            if not sb_path.is_file():
                raise FileNotFoundError(f"Storyboard missing: {sb_path}. Plan episodes first.")
            plan = story_engine.load_storyboard(sb_path)
            target_scene = next((sc for sc in plan.scenes if sc.scene_id == scene_id), None)
            if target_scene is None:
                raise ValueError(f"Scene '{scene_id}' not found in Episode {ep_num:03d}.")

            runtime_secrets = secrets_store.resolve_runtime_secrets(cfg.data_root)
            ai_client = ZeroKeyMediaClient(
                data_root=cfg.data_root,
                hf_token=runtime_secrets.hf_token,
                hf_tokens=runtime_secrets.hf_tokens,
            )
            inbox_map = quota_bridge.scan_inbox_clips(cfg, ep_num)
            assets_dir = episode_dir(cfg, ep_num) / "assets"
            assets_dir.mkdir(parents=True, exist_ok=True)

            self.append_log(
                f"[Reroll] Re-rolling {scene_id} (Ep {ep_num:03d}, tier={target_scene.scene_tier}) with force_reroll=True..."
            )
            source_tier, visual_asset = quota_bridge.acquire_scene_visual(
                target_scene,
                cfg,
                bible,
                inbox_map,
                assets_dir,
                ai_client=ai_client,
                secrets=runtime_secrets,
                force_reroll=True,
            )
            target_scene.visual_source_tier = source_tier
            if isinstance(visual_asset, dict):
                asset_p = (
                    visual_asset.get("video")
                    or visual_asset.get("image")
                    or visual_asset.get("preview")
                    or ""
                )
                target_scene.visual_asset_path = str(asset_p)
                if visual_asset.get("depth"):
                    target_scene.depth_map_path = str(visual_asset["depth"])
            else:
                target_scene.visual_asset_path = str(visual_asset)

            story_engine.save_storyboard(plan, sb_path)
            self._populate_flow_table(cfg, plan)
            self._refresh_reroll_scene_options(plan)
            self.append_log(
                f"[Reroll] Updated {scene_id} -> tier={source_tier}, "
                f"asset={target_scene.visual_asset_path}, depth={target_scene.depth_map_path}"
            )

        self._run_background(f"reroll_{scene_id}", _job)

    def _on_retake_shot(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_reroll_ep.get(), 1, minimum=1)
        shot_id = self.var_retake_shot.get().strip() or "scene_001_shot_01"
        bridge_port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            import shutil

            cfg, bible, _mem = self._ensure_project_loaded(cfg_in)
            ep_d = episode_dir(cfg, ep_num)
            sb_path = ep_d / "storyboard.json"
            if not sb_path.is_file():
                raise FileNotFoundError(f"Storyboard missing: {sb_path}. Plan episodes first.")
            plan = story_engine.load_storyboard(sb_path)

            target_scene = None
            target_shot: ShotSpec | None = None
            target_idx = -1
            for sc in plan.scenes:
                if not sc.shots and shot_id.startswith(f"{sc.scene_id}_shot_"):
                    sc.shots = ShotDirector().split_scene_into_shots(
                        sc,
                        float(sc.measured_audio_sec or sc.target_duration_sec or 4.5),
                        bible=bible,
                    )
                for s_i, sh in enumerate(sc.shots):
                    if sh.shot_id == shot_id:
                        target_scene = sc
                        target_shot = sh
                        target_idx = s_i
                        break
                if target_shot is not None:
                    break

            if target_scene is None or target_shot is None:
                raise ValueError(f"Shot '{shot_id}' not found in Episode {ep_num:03d}.")

            runtime_secrets = secrets_store.resolve_runtime_secrets(cfg.data_root)
            ai_client = ZeroKeyMediaClient(
                data_root=cfg.data_root,
                hf_token=runtime_secrets.hf_token,
                hf_tokens=runtime_secrets.hf_tokens,
            )
            shots_dir = ep_d / "shots"
            shots_dir.mkdir(parents=True, exist_ok=True)

            prev_shot_mp4: Path | None = None
            if target_idx > 0:
                prev_sh = target_scene.shots[target_idx - 1]
                for cand in (
                    Path(prev_sh.visual_asset_path) if prev_sh.visual_asset_path else None,
                    shots_dir / f"{prev_sh.shot_id}.mp4",
                ):
                    if cand is not None and cand.is_file():
                        prev_shot_mp4 = cand
                        break

            audio_slice: Path | None = None
            tmp_slice_dir = ep_d / "shots" / "_tmp_retake"
            for ext in (".mp3", ".wav"):
                cand_voice = ep_d / "audio" / f"{target_scene.scene_id}_voice{ext}"
                if cand_voice.is_file():
                    tmp_slice_dir.mkdir(parents=True, exist_ok=True)
                    audio_slice = render_pipeline._slice_shot_audio_wav(
                        cand_voice,
                        target_shot.audio_slice_start,
                        target_shot.audio_slice_end,
                        tmp_slice_dir / f"{target_shot.shot_id}.wav",
                    )
                    break

            try:
                self.append_log(
                    f"[Retake] Regenerating {target_shot.shot_id} ({target_shot.shot_type}) with force_reroll=True..."
                )
                source_tier, resolved_mp4 = video_motion_router.resolve_shot_video(
                    target_shot,
                    cfg,
                    bible,
                    shots_dir,
                    scene=target_scene,
                    audio_path=audio_slice,
                    prev_shot_mp4=prev_shot_mp4,
                    flow_bridge=flow_studio_bridge.get_active_flow_bridge(),
                    bridge_port=bridge_port,
                    media_client=ai_client,
                    secrets=runtime_secrets,
                    force_reroll=True,
                    episode_num=ep_num,
                    log_fn=self.append_log,
                )
                canonical_mp4 = shots_dir / f"{target_shot.shot_id}.mp4"
                if Path(resolved_mp4).resolve() != canonical_mp4.resolve():
                    shutil.copy2(resolved_mp4, canonical_mp4)
                target_shot.visual_source_tier = source_tier
                target_shot.visual_asset_path = str(canonical_mp4)
                if target_idx == 0:
                    target_scene.visual_source_tier = source_tier
                    target_scene.visual_asset_path = str(canonical_mp4)

                last_png = shots_dir / f"{target_shot.shot_id}_last.png"
                try:
                    video_motion_router.extract_last_frame(canonical_mp4, last_png)
                    if target_idx + 1 < len(target_scene.shots):
                        next_sh = target_scene.shots[target_idx + 1]
                        if next_sh.chain_from_prev_last_frame:
                            next_sh.first_frame_path = str(last_png)
                except Exception:
                    pass

                story_engine.save_storyboard(plan, sb_path)
                self._populate_flow_table(cfg, plan)
                self._refresh_reroll_scene_options(plan)
                self.append_log(
                    f"[Retake] Updated {target_shot.shot_id} -> tier={source_tier}, asset={canonical_mp4}"
                )
            finally:
                shutil.rmtree(tmp_slice_dir, ignore_errors=True)

        self._run_background(f"retake_{shot_id}", _job)

    # ------------------------------------------------------------------
    # File pickers (main thread only)
    # ------------------------------------------------------------------
    def _browse_data_root(self) -> None:
        chosen = ctk.filedialog.askdirectory(initialdir=self.var_data_root.get() or "D:\\")
        if chosen:
            self.var_data_root.set(chosen)

    def _browse_ref_video(self) -> None:
        chosen = ctk.filedialog.askopenfilename(
            filetypes=[("Video files", "*.mp4 *.mov *.mkv"), ("All files", "*.*")]
        )
        if chosen:
            self.var_ref_path.set(chosen)

    def _browse_story_file(self) -> None:
        chosen = ctk.filedialog.askopenfilename(
            filetypes=[("Story/Storyboard", "*.txt *.md *.json"), ("All files", "*.*")]
        )
        if chosen:
            self.var_story_file.set(chosen)

    def _browse_script_style_file(self) -> None:
        chosen = ctk.filedialog.askopenfilename(
            filetypes=[("Script UTF-8", "*.txt *.md"), ("All files", "*.*")]
        )
        if chosen:
            self.var_script_style_path.set(chosen)

    def _collect_style_bank_values(self, data_root: str | None = None) -> list[str]:
        root = (
            data_root
            if data_root is not None
            else (self.var_data_root.get().strip() if hasattr(self, "var_data_root") else DEFAULT_DATA_ROOT)
        ) or DEFAULT_DATA_ROOT
        slug = self.var_slug.get().strip() if hasattr(self, "var_slug") else ""
        cdirs = [Path(root) / "custom_presets"] + ([Path(root) / slug / "custom_presets"] if slug else [])
        seen: list[str] = []
        for p in presets.list_presets(custom_dir=cdirs):
            if p.preset_id not in seen:
                seen.append(p.preset_id)
        try:
            for sp in ref_analyzer.list_style_profiles(root):
                if sp.video_type and sp.video_type not in seen:
                    seen.append(sp.video_type)
        except Exception:
            pass
        return seen or ["xianxia_3d_cg"]

    def _refresh_style_bank_menu(self, selected_video_type: str | None = None) -> None:
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        vals = self._collect_style_bank_values(data_root)

        def _apply() -> None:
            if hasattr(self, "style_bank_menu"):
                self.style_bank_menu.configure(values=vals)
            if selected_video_type:
                self.var_video_type.set(selected_video_type)
            elif self.var_video_type.get().strip() not in vals and vals:
                self.var_video_type.set(vals[0])

        if threading.current_thread() is threading.main_thread():
            _apply()
        else:
            self.dispatcher.post(_apply)

    def _on_ingest_script_style(self) -> None:
        script_p = self.var_script_style_path.get().strip()
        if not script_p:
            self.append_log("[StyleBank] Pick a .txt/.md script file first.")
            return
        vtype = self.var_video_type.get().strip() or self.var_genre.get().strip() or "xianxia_3d_cg"
        data_root = self.var_data_root.get().strip() or DEFAULT_DATA_ROOT
        allow_override = bool(self.var_allow_aspect_override.get())
        res_prof = self._decode_option_value(self.var_resolution.get(), "resolution")
        aspect = "9:16" if str(res_prof).startswith("shorts_") else "16:9"

        def _job() -> None:
            prof = ref_analyzer.ingest_script_to_style_bank(
                script_p,
                vtype,
                data_root=data_root,
                aspect_ratio=aspect,
                allow_aspect_override=allow_override,
            )
            report = (
                f"=== Style Bank Script Ingest (0-Quota) ===\n"
                f"video_type         : {prof.video_type} (samples={prof.sample_count})\n"
                f"aspect_ratio       : {prof.aspect_ratio} | genre={prof.genre_preset_id}\n"
                f"avg_cut_interval   : {prof.avg_cut_interval_sec:.2f}s | wpm={prof.dialogue_density_wpm:.1f}\n"
                f"pacing_curve       : {prof.scene_pacing_curve}\n"
                f"camera_grammar     : {prof.camera_grammar_tokens}\n"
            )

            def _apply() -> None:
                self.ref_report_box.delete("1.0", "end")
                self.ref_report_box.insert("1.0", report)
                self.var_genre.set(prof.genre_preset_id)

            self.dispatcher.post(_apply)
            self._refresh_style_bank_menu(selected_video_type=prof.video_type)
            self.append_log(f"[StyleBank] Ingested script '{script_p}' -> {prof.video_type} ({prof.genre_preset_id})")

        self._run_background("ingest_script_style", _job)

    def _show_contact_sheet_preview(self, shot_video: Path, shot_id: str, data_root: str) -> None:
        out_img = Path(data_root) / "_tmp_ui" / f"{shot_id}_sheet.jpg"
        sheet_path = visual_qa_gate.build_3frame_contact_sheet(shot_video, out_img)
        with Image.open(sheet_path) as im:
            rgb = im.convert("RGB")
            rgb.thumbnail((720, 150), Image.Resampling.LANCZOS)
            pil_copy = rgb.copy()
        disp_size = pil_copy.size

        def _apply() -> None:
            if not hasattr(self, "contact_sheet_label"):
                return
            ctk_img = ctk.CTkImage(light_image=pil_copy, dark_image=pil_copy, size=disp_size)
            self._contact_sheet_ctk_image = ctk_img
            self._contact_sheet_loaded = True
            self.contact_sheet_label.configure(image=ctk_img, text="")

        self.dispatcher.post(_apply)

    def _on_preview_shot_contact_sheet(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_reroll_ep.get(), 1, minimum=1)
        shot_id = self.var_retake_shot.get().strip() or "scene_001_shot_01"

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, _bible, _mem = self._ensure_project_loaded(cfg_in)
            ep_d = episode_dir(cfg, ep_num)
            cand = None
            for p in (
                ep_d / "normalized_shots" / f"{shot_id}.mp4",
                ep_d / "shots" / f"{shot_id}.mp4",
            ):
                if p.is_file():
                    cand = p
                    break
            if cand is None:
                raise FileNotFoundError(f"Shot video not found for '{shot_id}' in {ep_d}")
            self._show_contact_sheet_preview(cand, shot_id, cfg.data_root)
            self.append_log(f"[QA Sheet] Loaded 3-frame contact sheet for {shot_id} ({cand.name})")

        self._run_background(f"preview_sheet_{shot_id}", _job)

    def _on_repair_shot(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_reroll_ep.get(), 1, minimum=1)
        shot_id = self.var_retake_shot.get().strip() or "scene_001_shot_01"
        defect_reason = self._decode_option_value(self.var_defect_reason.get(), "defect_reason")
        corrective_prompt = self.var_corrective_prompt.get().strip()
        delta_mode = self._decode_option_value(self.var_delta_mode.get(), "delta_mode")
        delta_ms_raw = self.var_delta_ms.get().strip()
        offline = bool(self.var_offline_tts.get())
        bridge_port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            ep_d = episode_dir(cfg, ep_num)
            sb_path = ep_d / "storyboard.json"
            if not sb_path.is_file():
                raise FileNotFoundError(f"Storyboard missing: {sb_path}. Plan episodes first.")
            plan = story_engine.load_storyboard(sb_path)

            target_dur: float | None = None
            if delta_mode == "custom":
                try:
                    delta_ms = int(delta_ms_raw or "0")
                except ValueError:
                    delta_ms = 0
                if delta_ms != 0:
                    for sc in plan.scenes:
                        for sh in sc.shots or []:
                            if sh.shot_id == shot_id:
                                target_dur = max(0.5, float(sh.duration_sec) + delta_ms / 1000.0)
                                break
                        if target_dur is not None:
                            break

            self.set_progress(0.05)
            res = render_pipeline.repair_shot(
                cfg,
                bible,
                ep_num,
                shot_id,
                memory=mem,
                defect_reason=defect_reason,
                corrective_prompt=corrective_prompt,
                target_duration_sec=target_dur,
                max_hops=1,
                allow_network_tts=not offline,
                flow_bridge=flow_studio_bridge.get_active_flow_bridge(),
                bridge_port=bridge_port,
                progress_cb=lambda msg, frac: (
                    self.set_progress(frac),
                    self.append_log(f"[Repair {int(round(frac * 100)):3d}%] {msg}"),
                ),
            )
            updated_plan = story_engine.load_storyboard(sb_path)
            self._populate_flow_table(cfg, updated_plan)
            self._refresh_reroll_scene_options(updated_plan)
            for cand in (
                ep_d / "normalized_shots" / f"{shot_id}.mp4",
                ep_d / "shots" / f"{shot_id}.mp4",
            ):
                if cand.is_file():
                    try:
                        self._show_contact_sheet_preview(cand, shot_id, cfg.data_root)
                    except Exception:
                        pass
                    break
            self.append_log(
                f"[Repair] {shot_id} OK -> {res.output_mp4} (dur={res.duration_sec:.2f}s, sources={res.scene_sources})"
            )

        self._run_background(f"repair_shot_{shot_id}", _job)

    def _on_run_pass1(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)
        target_rt = max(10.0, float(_parse_positive_int(self.var_target_runtime.get(), 150, minimum=10)))
        vtype = self.var_video_type.get().strip() or cfg_snap.genre_id
        mode = self._decode_option_value(self.var_story_mode.get(), "story_mode")
        story_file = self.var_story_file.get().strip()
        idea_text = self.idea_textbox.get("1.0", "end").strip()

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            router = (
                SmartAIRouter(state_dir=Path(cfg.data_root) / "_shared_state")
                if cfg.quota_mode == QuotaMode.HYBRID_QUOTA.value
                else None
            )
            src_text = idea_text
            if mode.startswith("Novel") and story_file and Path(story_file).is_file():
                src_text = Path(story_file).read_text(encoding="utf-8")
            plan = story_engine.run_pass1_beat_sheet(
                cfg,
                bible,
                mem,
                src_text or cfg.title or cfg.project_slug,
                episode_num=ep_num,
                target_runtime_sec=target_rt,
                video_type=vtype,
                router=router,
            )
            self.dispatcher.post(lambda s=plan.workflow_stage: self.var_workflow_stage.set(s))
            self._refresh_bible_viewer(bible, mem)
            self._populate_flow_table(cfg, plan)
            self.append_log(f"[Pass 1] Ep {ep_num:03d} -> stage={plan.workflow_stage}, scenes={len(plan.scenes)}")

        self._run_background(f"pass1_ep_{ep_num:03d}", _job)

    def _on_run_pass23(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            ep_d = episode_dir(cfg, ep_num)
            plan = story_engine.load_workflow_plan(ep_d)
            router = (
                SmartAIRouter(state_dir=Path(cfg.data_root) / "_shared_state")
                if cfg.quota_mode == QuotaMode.HYBRID_QUOTA.value
                else None
            )
            plan = story_engine.run_pass2_3_staging_and_dialogue(
                cfg, bible, mem, plan, router=router
            )
            self.dispatcher.post(lambda s=plan.workflow_stage: self.var_workflow_stage.set(s))
            self._refresh_bible_viewer(bible, mem)
            self._populate_flow_table(cfg, plan)
            self.append_log(f"[Pass 2-3] Ep {ep_num:03d} -> stage={plan.workflow_stage}")

        self._run_background(f"pass23_ep_{ep_num:03d}", _job)

    def _on_run_pass4(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            ep_d = episode_dir(cfg, ep_num)
            plan = story_engine.load_workflow_plan(ep_d)
            try:
                preset_obj = presets.resolve_project_preset(cfg.genre_id, cfg)
            except KeyError:
                preset_obj = None
            plan = ShotDirector().run_pass4_segmentation(
                plan,
                bible=bible,
                preset=preset_obj,
                memory=mem,
                dialogue_prompt_mode=cfg.dialogue_prompt_mode,
            )
            story_engine.save_workflow_plan(ep_d, plan)
            self.dispatcher.post(lambda s=plan.workflow_stage: self.var_workflow_stage.set(s))
            self._populate_flow_table(cfg, plan)
            self._refresh_reroll_scene_options(plan)
            shot_cnt = sum(len(sc.shots) for sc in plan.scenes)
            self.append_log(f"[Pass 4] Ep {ep_num:03d} -> stage={plan.workflow_stage}, shots={shot_cnt}")

        self._run_background(f"pass4_ep_{ep_num:03d}", _job)

    def _on_lock_pass(self, target_stage: str) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, _bible, _mem = self._ensure_project_loaded(cfg_in)
            ep_d = episode_dir(cfg, ep_num)
            plan = story_engine.load_workflow_plan(ep_d)
            plan = story_engine.lock_workflow_stage(plan, target_stage, ep_dir_path=ep_d)
            self.dispatcher.post(lambda s=plan.workflow_stage: self.var_workflow_stage.set(s))
            self.append_log(f"[Workflow Lock] Ep {ep_num:03d} locked -> {plan.workflow_stage}")

        self._run_background(f"lock_{target_stage}", _job)

    def _browse_bgm_file(self) -> None:
        chosen = ctk.filedialog.askopenfilename(
            filetypes=[("Audio files", "*.mp3 *.wav *.m4a"), ("All files", "*.*")]
        )
        if chosen:
            self.var_bgm_override.set(chosen)

    # ------------------------------------------------------------------
    # Action handlers
    # ------------------------------------------------------------------
    def _on_genre_selected(self, genre_id: str) -> None:
        try:
            dr = Path(self.var_data_root.get() or DEFAULT_DATA_ROOT)
            slug = self.var_slug.get().strip() if hasattr(self, "var_slug") else ""
            cdirs = [dr / "custom_presets"] + ([dr / slug / "custom_presets"] if slug else [])
            preset = presets.get_preset(genre_id, custom_dir=cdirs)
            self.var_sub_style.set(preset.subtitle_style)
            self.var_bgm_mood.set(preset.bgm_mood)
            self.var_camera_style.set(preset.camera_style)
            for name, var in self.vfx_vars.items():
                var.set(name in preset.default_vfx)
        except Exception:
            pass

    def _on_init_project(self) -> None:
        cfg = self._build_current_config()

        def _job() -> None:
            out_cfg, bible, mem = story_engine.init_project(cfg, title=cfg.title)
            self.active_config, self.active_bible, self.active_memory = out_cfg, bible, mem
            self._refresh_bible_viewer(bible, mem)
            self._refresh_portrait_previews(out_cfg, bible)
            self.dispatcher.post(self._load_secrets_into_ui)
            self.append_log(f"[Project] Initialized '{out_cfg.project_slug}' at {project_dir(out_cfg)}")

        self._run_background("init_project", _job)

    def _on_load_project(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)

        def _job(cfg_in: ProjectConfig = cfg_snap, target_ep: int = ep_num) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in, overlay_ui=False)

            def _sync_loaded_cfg_to_ui() -> None:
                cdirs = [Path(cfg.data_root) / "custom_presets", project_dir(cfg) / "custom_presets"]
                vals = [p.preset_id for p in presets.list_presets(custom_dir=cdirs)]
                if hasattr(self, "genre_menu") and vals:
                    self.genre_menu.configure(values=vals)
                if cfg.title:
                    self.var_title.set(cfg.title)
                if cfg.genre_id:
                    self.var_genre.set(cfg.genre_id)
                if cfg.resolution_profile:
                    self.var_resolution.set(cfg.resolution_profile)
                if cfg.quota_mode:
                    self.var_quota_mode.set(cfg.quota_mode)
                self.var_offline_4gb.set(bool(getattr(cfg, "enable_offline_4gb_fallback", False)))
                self.var_pause_at_keyframes.set(bool(getattr(cfg, "pause_at_keyframes", False)))

            self.dispatcher.post(_sync_loaded_cfg_to_ui)
            self._refresh_bible_viewer(bible, mem)
            self._refresh_portrait_previews(cfg, bible)
            self.dispatcher.post(self._load_secrets_into_ui)
            sb = episode_dir(cfg, target_ep) / "storyboard.json"
            if sb.is_file():
                plan = story_engine.load_storyboard(sb)
                self._populate_flow_table(cfg, plan)
                self._refresh_reroll_scene_options(plan)
            self.append_log(f"[Project] Loaded '{cfg.project_slug}' from {project_dir(cfg)}")

        self._run_background("load_project", _job)

    def _on_analyze_ref(self) -> None:
        vpath = self.var_ref_path.get().strip()
        if not vpath:
            self.append_log("[RefAnalyzer] Pick a reference video first.")
            return

        def _job() -> None:
            res = ref_analyzer.analyze_reference_video(vpath)
            self.last_ref_analysis = res
            report = ref_analyzer.format_analysis_report(res)

            def _update_ui() -> None:
                self.ref_report_box.delete("1.0", "end")
                self.ref_report_box.insert("1.0", report)
                self.var_genre.set(res.suggested_preset_id)
                self.var_sub_style.set(res.recommended_subtitle_style)

            self.dispatcher.post(_update_ui)
            self.append_log(f"[RefAnalyzer] Analyzed {vpath} -> suggested={res.suggested_preset_id}")

        self._run_background("analyze_ref", _job)

    def _on_save_ref_preset(self) -> None:
        analysis = self.last_ref_analysis
        if analysis is None:
            self.append_log("[Presets] Run 'Analyze Reference' first.")
            return
        pid = self.var_custom_preset_id.get().strip() or "custom_ref_style"
        cdir = Path(self.var_data_root.get().strip() or DEFAULT_DATA_ROOT) / "custom_presets"

        def _job(ref_res: RefAnalysisResult = analysis, preset_id: str = pid, custom_dir: Path = cdir) -> None:
            preset = presets.preset_from_ref_analysis(
                ref_res,
                preset_id=preset_id,
                display_name=f"Ref ({preset_id})",
                base_genre_id=ref_res.suggested_preset_id,
            )
            saved = presets.save_custom_preset(preset, custom_dir)
            slug = self.var_slug.get().strip() if hasattr(self, "var_slug") else ""
            cdirs = [custom_dir] + ([custom_dir.parent / slug / "custom_presets"] if slug else [])
            vals = [p.preset_id for p in presets.list_presets(custom_dir=cdirs)]
            new_pid = preset.preset_id

            def _apply_preset_ui() -> None:
                self.genre_menu.configure(values=vals)
                self.var_genre.set(new_pid)

            self.dispatcher.post(_apply_preset_ui)
            self.append_log(f"[Presets] Saved custom preset '{preset.preset_id}' -> {saved}")

        self._run_background("save_custom_preset", _job)

    def _on_plan_episodes(self) -> None:
        cfg_snap = self._build_current_config()
        camera_style, selected_vfx, bgm_mood = self._snapshot_style_overrides()
        mode = self._decode_option_value(self.var_story_mode.get(), "story_mode")
        story_file = self.var_story_file.get().strip()
        idea_text = self.idea_textbox.get("1.0", "end").strip()
        n_eps = _parse_positive_int(self.var_episodes_count.get(), 2, minimum=1)
        n_scenes = _parse_positive_int(self.var_scenes_count.get(), 12, minimum=1)

        def _job(
            cfg_in: ProjectConfig = cfg_snap,
            cam_style: str = camera_style,
            vfx_list: list[str] = selected_vfx,
            mood: str = bgm_mood,
        ) -> None:
            cfg, bible, mem = self._ensure_project_loaded(cfg_in)
            router = None
            if cfg.quota_mode == QuotaMode.HYBRID_QUOTA.value:
                router = SmartAIRouter(state_dir=Path(cfg.data_root) / "_shared_state")

            if mode.startswith("Storyboard") and story_file:
                bible, plans, mem = story_engine.import_storyboard_json(cfg, bible, mem, story_file)
            elif mode.startswith("Novel") and story_file:
                bible, plans, mem = story_engine.plan_episodes_from_novel(
                    cfg, bible, mem, story_file, max_episodes=n_eps, scenes_per_episode=n_scenes, router=router
                )
            else:
                bible, plans, mem = story_engine.plan_episodes_from_idea(
                    cfg, bible, mem, idea_text, num_episodes=n_eps, scenes_per_episode=n_scenes, router=router
                )

            for ep in plans:
                self._apply_style_overrides(
                    ep,
                    camera_style=cam_style,
                    selected_vfx=vfx_list,
                    bgm_mood=mood,
                )
                if cfg.require_generative_motion:
                    ShotDirector().direct_episode(
                        ep,
                        [float(sc.target_duration_sec or 4.5) for sc in ep.scenes],
                        bible=bible,
                        dialogue_prompt_mode=cfg.dialogue_prompt_mode,
                    )
                story_engine.save_storyboard(ep, episode_dir(cfg, ep.episode_num) / "storyboard.json")

            self.active_bible, self.active_plans, self.active_memory = bible, plans, mem
            self._refresh_bible_viewer(bible, mem)
            self._refresh_portrait_previews(cfg, bible)
            self._populate_flow_table(cfg, plans[0] if plans else None)
            self._refresh_reroll_scene_options(plans[0] if plans else None)
            self.append_log(f"[Story] Planned {len(plans)} episode(s) for '{cfg.project_slug}'.")

        self._run_background("plan_episodes", _job)

    def _populate_flow_table(self, cfg: ProjectConfig, plan: EpisodePlan | None) -> None:
        if plan is None:
            return
        inbox = quota_bridge.scan_inbox_clips(cfg, plan.episode_num)
        counts = {t: sum(1 for s in plan.scenes if s.scene_tier == t) for t in ("TIER_S", "TIER_A", "TIER_B")}
        lines = [
            f"Episode {plan.episode_num:03d}: {plan.title} | Mode={cfg.quota_mode}",
            f"Tier Distribution -> TIER_S={counts['TIER_S']}, TIER_A={counts['TIER_A']}, TIER_B={counts['TIER_B']}",
            f"Inbox Clips Found -> {len(inbox)} ({episode_dir(cfg, plan.episode_num) / 'inbox_clips'})",
            "-" * 72,
            f"{'Scene':10s} | {'Tier':7s} | {'Setting':18s} | {'Speaker':18s} | {'Source'}",
            "-" * 72,
        ]
        for sc in plan.scenes:
            if sc.scene_id in inbox:
                src = f"INBOX: {inbox[sc.scene_id].name}"
            elif sc.visual_asset_path:
                tier_lbl = sc.visual_source_tier or "AI"
                src = f"{tier_lbl}: {Path(sc.visual_asset_path).name}"
            else:
                src = "0-Key AI Waterfall / API"
            lines.append(f"{sc.scene_id:10s} | {sc.scene_tier:7s} | {sc.setting_key:18s} | {sc.speaker_name[:18]:18s} | {src}")
        text = "\n".join(lines)

        def _apply() -> None:
            self.flow_table_box.delete("1.0", "end")
            self.flow_table_box.insert("1.0", text)

        self.dispatcher.post(_apply)

    def _on_export_flow_pack(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)
        all_tiers = bool(self.var_flow_all_tiers.get())

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, bible, _mem = self._ensure_project_loaded(cfg_in)
            sb = episode_dir(cfg, ep_num) / "storyboard.json"
            if not sb.is_file():
                raise FileNotFoundError(f"Storyboard missing: {sb}. Plan episodes first.")
            plan = story_engine.load_storyboard(sb)
            pack_dir = quota_bridge.export_google_flow_pack(cfg, bible, plan, include_all_tiers=all_tiers)
            self._populate_flow_table(cfg, plan)
            self.append_log(f"[FlowPack] Exported Google_Flow_Pack -> {pack_dir}")

        self._run_background("export_flow_pack", _job)

    def _on_scan_inbox(self) -> None:
        cfg_snap = self._build_current_config()
        ep_num = _parse_positive_int(self.var_flow_episode.get(), 1, minimum=1)

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, _bible, _mem = self._ensure_project_loaded(cfg_in)
            sb = episode_dir(cfg, ep_num) / "storyboard.json"
            if sb.is_file():
                plan = story_engine.load_storyboard(sb)
                self._populate_flow_table(cfg, plan)
            hits = quota_bridge.scan_inbox_clips(cfg, ep_num)
            self.append_log(f"[Inbox] Found {len(hits)} clip(s) for Ep {ep_num:03d}: {list(hits.keys())}")

        self._run_background("scan_inbox", _job)

    def _on_preview_voice(self) -> None:
        cfg_snap = self._build_current_config()
        role = self.var_preview_role.get()
        offline = bool(self.var_offline_tts.get())
        selected_profile = self.var_voice_preset.get().strip()
        selected_region = self.var_voice_region.get().strip() or VoiceRegion.BAC.value

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, _bible, _mem = self._ensure_project_loaded(cfg_in)
            out_p = project_dir(cfg) / "tmp" / f"preview_{role}.mp3"
            actual, dur, backend = audio_engine.synthesize_scene_voice(
                f"Xin chào, đây là giọng thử nghiệm cho vai {role} tại Thanh Vân Sơn.",
                role,
                out_p,
                allow_network_tts=not offline,
                voice_profile=selected_profile,
                region=selected_region,
            )
            self.append_log(
                f"[Audio] Voice preview ({role}, region={selected_region}, preset={selected_profile}) -> {actual} ({dur:.2f}s via {backend})"
            )

        self._run_background("preview_voice", _job)

    def _on_render_episode(self) -> None:
        cfg_snap = self._build_current_config()
        camera_style, selected_vfx, bgm_mood = self._snapshot_style_overrides()
        ep_num = _parse_positive_int(self.var_render_ep.get(), 1, minimum=1)
        offline = bool(self.var_offline_tts.get())
        bridge_port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job(
            cfg_in: ProjectConfig = cfg_snap,
            cam_style: str = camera_style,
            vfx_list: list[str] = selected_vfx,
            mood: str = bgm_mood,
            port_snap: int = bridge_port,
        ) -> None:
            cfg, bible, _mem = self._ensure_project_loaded(cfg_in)
            sb = episode_dir(cfg, ep_num) / "storyboard.json"
            if not sb.is_file():
                raise FileNotFoundError(f"Storyboard missing: {sb}. Plan episodes first.")
            plan = story_engine.load_storyboard(sb)
            self._apply_style_overrides(
                plan,
                camera_style=cam_style,
                selected_vfx=vfx_list,
                bgm_mood=mood,
            )
            self.set_progress(0.0)
            res = render_pipeline.render_episode(
                cfg,
                bible,
                plan,
                allow_network_tts=not offline,
                progress_cb=lambda msg, frac: (
                    self.set_progress(frac),
                    self.append_log(f"[{int(round(frac * 100)):3d}%] {msg}"),
                ),
                require_generative_motion=cfg.require_generative_motion,
                flow_bridge=flow_studio_bridge.get_active_flow_bridge(),
                bridge_port=port_snap,
                pause_at_keyframes=bool(getattr(cfg, "pause_at_keyframes", False)),
            )
            self.append_log(
                f"[Render] Episode {ep_num:03d} OK -> {res.output_mp4} "
                f"({res.duration_sec:.2f}s, {res.encoder_used}, sources={res.scene_sources})"
            )
            if getattr(res, "raw_flow_audio_path", ""):
                self.append_log(f"[Render Audio] Raw Flow Audio: {res.raw_flow_audio_path}")
            if getattr(res, "audio_artifacts", None):
                self.append_log(f"[Render Audio] Stems: {res.audio_artifacts}")
            for w in res.warnings:
                self.append_log(f"[Render Warning] {w}")

        self._run_background(f"render_ep_{ep_num:03d}", _job)

    def _on_stitch_marathon(self) -> None:
        cfg_snap = self._build_current_config()
        raw_eps = self.var_marathon_eps.get().replace(",", " ").split()
        ep_nums = [int(x) for x in raw_eps if x.strip().isdigit()]
        if not ep_nums:
            self.append_log("[Marathon] Enter space-separated episode numbers (e.g. '1 2').")
            return

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            cfg, _bible, _mem = self._ensure_project_loaded(cfg_in)
            mp4s = [episode_dir(cfg, n) / f"Episode_{n:03d}.mp4" for n in ep_nums]
            tag = "_".join(f"{n:02d}" for n in ep_nums)
            out_p = project_dir(cfg) / "marathon" / f"Marathon_Full_Ep{tag}.mp4"
            res = render_pipeline.stitch_marathon(mp4s, out_p, threads=cfg.threads, min_free_gib=cfg.min_free_gib)
            self.set_progress(1.0)
            self.append_log(
                f"[Marathon] Stitched -> {res.output_mp4} ({res.duration_sec:.2f}s, {res.encoder_used})"
            )

        self._run_background("stitch_marathon", _job)

    def _on_run_demo_pilot(self) -> None:
        scenes = _parse_positive_int(self.var_pilot_scenes.get(), 12, minimum=4)
        offline = bool(self.var_offline_tts.get())
        base_cfg = self._build_current_config()
        pilot_cfg = ProjectConfig(
            project_slug=base_cfg.project_slug,
            title="Thanh Vân Thiên Kiếp — Huyền Huyễn Pilot",
            genre_id="xianxia_3d_cg",
            data_root=base_cfg.data_root,
            quota_mode=QuotaMode.ZERO_QUOTA.value,
            resolution_profile=base_cfg.resolution_profile,
            subtitle_style=base_cfg.subtitle_style,
            burn_subtitles=base_cfg.burn_subtitles,
            bgm_override_path=base_cfg.bgm_override_path,
            use_godot_3d=base_cfg.use_godot_3d,
            threads=base_cfg.threads,
            min_free_gib=base_cfg.min_free_gib,
            require_generative_motion=False,
        )

        def _job(cfg_in: ProjectConfig = pilot_cfg) -> None:
            self.set_progress(0.02)
            self.append_log(f"=== Starting 0-Quota 2-Episode Demo Pilot ({cfg_in.project_slug}, {scenes} scenes/ep) ===")
            cfg, bible, mem = story_engine.init_project(
                cfg_in,
                title=cfg_in.title,
                idea_seed="Thiên Kiếp Thanh Vân Sơn và Huyết Chiến Vạn Kiếm Trận",
            )
            bible, plans, mem = story_engine.plan_episodes_from_idea(
                cfg,
                bible,
                mem,
                "Thiên Kiếp Thanh Vân Sơn — Lâm Hạo và Tô Linh Nhi bảo vệ Linh Thụ trước Ma Tôn Huyết Ảnh",
                num_episodes=2,
                scenes_per_episode=scenes,
                target_episode_sec=float(scenes * 12.0),
                router=None,
            )
            self.active_config, self.active_bible, self.active_memory, self.active_plans = cfg, bible, mem, plans
            self.append_log("[Pilot] Ensuring 3D CG character portraits before Google_Flow_Pack & render...")
            story_engine.ensure_character_portraits(cfg, bible)
            self._refresh_bible_viewer(bible, mem)
            self._refresh_portrait_previews(cfg, bible)
            self._populate_flow_table(cfg, plans[0])
            self._refresh_reroll_scene_options(plans[0])

            ep_mp4s: list[Path] = []
            for idx, ep in enumerate(plans):
                pack_dir = quota_bridge.export_google_flow_pack(cfg, bible, ep)
                self.append_log(f"[Ep {ep.episode_num:03d}] Google_Flow_Pack -> {pack_dir}")
                base_frac = 0.05 + idx * 0.45

                def _cb(msg: str, frac: float, _ep=ep.episode_num, _base=base_frac) -> None:
                    self.set_progress(_base + frac * 0.42)
                    self.append_log(f"[Ep {_ep:02d} {int(round(frac * 100)):3d}%] {msg}")

                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    ep,
                    allow_network_tts=not offline,
                    progress_cb=_cb,
                )
                ep_mp4s.append(Path(res.output_mp4))
                self.append_log(
                    f"[Ep {ep.episode_num:03d}] Done -> {res.output_mp4} ({res.duration_sec:.2f}s, {res.encoder_used})"
                )

            marathon_out = project_dir(cfg) / "marathon" / "Marathon_Full_Ep01_02.mp4"
            m_res = render_pipeline.stitch_marathon(
                ep_mp4s,
                marathon_out,
                threads=cfg.threads,
                min_free_gib=cfg.min_free_gib,
            )
            self.set_progress(1.0)
            self.append_log(
                f"[Marathon] Complete -> {m_res.output_mp4} ({m_res.duration_sec:.2f}s, {m_res.encoder_used})"
            )

        self._run_background("demo_pilot", _job)

    def _on_render_sample_30s(self) -> None:
        cfg_snap = self._build_current_config()
        offline = bool(self.var_offline_tts.get())
        port = _parse_positive_int(
            self.var_flow_bridge_port.get(),
            flow_studio_bridge.DEFAULT_FLOW_PORT,
            minimum=1,
        )

        def _job(cfg_in: ProjectConfig = cfg_snap) -> None:
            out_path = Path(cfg_in.data_root).resolve() / "sample_30s_gate0.mp4"
            self.set_progress(0.02)
            self.append_log(f"[Gate0] Rendering ~30s generative-motion sample -> {out_path}")
            res = render_pipeline.render_sample_30s(
                out_path,
                data_root=cfg_in.data_root,
                genre_id=cfg_in.genre_id,
                resolution_profile=cfg_in.resolution_profile,
                allow_network_tts=not offline,
                use_mock_worker=False,
                flow_bridge=flow_studio_bridge.get_active_flow_bridge(),
                bridge_port=port,
                min_free_gib=min(0.5, cfg_in.min_free_gib),
                progress_cb=lambda msg, frac: (
                    self.set_progress(frac),
                    self.append_log(f"[Gate0 {int(round(frac * 100)):3d}%] {msg}"),
                ),
            )
            self.set_progress(1.0)
            self.append_log(
                f"[Gate0] Sample 30s Complete -> {res.output_mp4} "
                f"({res.duration_sec:.2f}s, {res.encoder_used}, sources={res.scene_sources})"
            )

        self._run_background("render_sample_30s", _job)

    def run(self) -> int:
        self.root.mainloop()
        return 0


def launch_studio() -> int:
    """Create and run the MakingMovie Studio desktop window."""
    studio = MakingMovieStudioApp()
    return studio.run()


__all__ = [
    "APP_GEOMETRY",
    "APP_TITLE",
    "TAB_NAMES",
    "THEME",
    "MakingMovieStudioApp",
    "launch_studio",
]

if __name__ == "__main__":
    raise SystemExit(launch_studio())
