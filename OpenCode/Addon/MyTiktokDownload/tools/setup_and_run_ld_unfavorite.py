#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TikTok Favorites Cleaner — LDPlayer 9 Clean VM Setup & Unfavorite Tool
("gỡ favorite ko cần quan tâm db")

Supports:
- Dark-mode CustomTkinter GUI (Python 3.14 / Tcl 9.0 thread-safe via SimpleQueue)
- Full CLI modes:
    --setup-vm     Create/configure clean standalone VM `TikTok_Clean_VN`
    --boot-vm      Boot `TikTok_Clean_VN`, apply VN props/timezone & open Google Play TikTok
    --check        Verify ADB connectivity, root=0, 1080x1920, VN SIM props & current screen
    --probe-one    Test unfavoriting 1 active Yellow Bookmark item (`🔍 Gỡ thử 1 bài`)
    --run          Run All-Favorites Cleanup until 0 Favorites remain
    --self-test    Run automated CV, safety guard, grid/frozen-frame & Tcl 9 GUI self-tests
"""

from __future__ import annotations

import argparse
import dataclasses
import importlib
import importlib.util
import json
import os
import queue
import site
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Ensure required GUI / imaging dependencies
def _ensure_dependencies() -> None:
    missing: List[str] = []
    if importlib.util.find_spec("PIL") is None:
        missing.append("Pillow>=10.0.0")
    if importlib.util.find_spec("customtkinter") is None:
        missing.append("customtkinter>=5.2.0")
    if missing:
        cmd = [sys.executable, "-m", "pip", "install"]
        if sys.prefix == sys.base_prefix:
            cmd.append("--user")
        cmd.extend(missing)
        subprocess.check_call(cmd)
        user_site = site.getusersitepackages()
        if os.path.isdir(user_site) and user_site not in sys.path:
            sys.path.insert(0, user_site)
        importlib.invalidate_caches()


_ensure_dependencies()

import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from PIL import Image, ImageDraw

_TOOLS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _TOOLS_DIR.parent
_SRC_DIR = _PROJECT_ROOT / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from ldplayer_unfavorite import (
    CLEAN_VM_NAME,
    DEFAULT_LDPLAYER_DIR,
    LDPlayerUnfavoriteEngine,
    SPEED_PROFILES,
    TIKTOK_PACKAGE_VN,
    UnfavoriteStats,
    analyze_favorites_grid,
    analyze_tiktok_screen,
    compute_feed_signatures,
    generate_vn_samsung_identity,
    is_same_feed_item,
    verify_luhn,
    verify_yellow_to_white_transition,
)

APP_TITLE = "TikTok Favorites Cleaner — LDPlayer Clean VM"
APP_VERSION = "1.0.0"

PROFILE_LABEL_TO_KEY: Dict[str, str] = {p.label: p.key for p in SPEED_PROFILES.values()}
PROFILE_KEY_TO_LABEL: Dict[str, str] = {p.key: p.label for p in SPEED_PROFILES.values()}


# ---------------------------------------------------------------------------
# Python 3.14 / Tcl 9.0 Safe CustomTkinter Desktop GUI
# ---------------------------------------------------------------------------

class LDUnfavoriteApp(ctk.CTk):
    def __init__(
        self,
        ldplayer_dir: Path = DEFAULT_LDPLAYER_DIR,
        vm_name: str = CLEAN_VM_NAME,
        auto_close_ms: Optional[int] = None,
    ) -> None:
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title(f"{APP_TITLE} v{APP_VERSION}")
        # Strict Tcl 9.0 geometry format: NO spaces around 'x'
        self.geometry("1060x740")
        self.minsize(920, 630)

        self._ld_dir = Path(ldplayer_dir)
        self._vm_name = vm_name
        # Thread-safe tuple queue: worker threads ONLY push tuples; main thread polls
        self._ui_queue: "queue.SimpleQueue[Tuple[str, object]]" = queue.SimpleQueue()
        self._stop_event = threading.Event()
        self._pause_event = threading.Event()
        self._worker_busy = False
        self._cleanup_running = False
        self._closing = False
        self._poll_after_id: Optional[str] = None
        self._auto_close_id: Optional[str] = None
        self._log_line_count = 0

        self._engine = LDPlayerUnfavoriteEngine(
            ldplayer_dir=self._ld_dir,
            vm_name=self._vm_name,
            log_fn=self._enqueue_log,
        )

        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self._poll_after_id = self.after(90, self._poll_ui_queue)

        if auto_close_ms is not None and auto_close_ms > 0:
            self._auto_close_id = self.after(auto_close_ms, self._on_close)
        else:
            self._enqueue_log(
                f"Sẵn sàng. Thư mục LDPlayer: {self._ld_dir} | Máy ảo đích: {self._vm_name} "
                "(Bảo vệ tuyệt đối leidian0 & leidian1, không đụng D:\\dlvideott)."
            )

    # ------------------ Queue Helpers (Worker-Thread Safe) ------------------

    def _enqueue_log(self, text: str) -> None:
        self._ui_queue.put(("log", text))

    def _enqueue_status(self, badge_text: str, badge_color: str) -> None:
        self._ui_queue.put(("badge", (badge_text, badge_color)))

    def _enqueue_stats(self, stats: UnfavoriteStats, status_line: str) -> None:
        self._ui_queue.put(("stats", (dataclasses.replace(stats), status_line)))

    def _poll_ui_queue(self) -> None:
        if self._closing:
            return
        try:
            for _ in range(80):
                kind, payload = self._ui_queue.get_nowait()
                if kind == "log":
                    self._append_log_ui(str(payload))
                elif kind == "badge":
                    txt, col = payload  # type: ignore[misc]
                    self._lbl_badge.configure(text=txt, text_color=col)
                elif kind == "stats":
                    st, s_line = payload  # type: ignore[misc]
                    self._apply_stats_ui(st, s_line)
                elif kind == "worker_done":
                    self._on_worker_finished_ui(str(payload))
        except queue.Empty:
            pass
        finally:
            if not self._closing:
                try:
                    self._poll_after_id = self.after(90, self._poll_ui_queue)
                except Exception:
                    pass

    # ------------------ UI Construction ------------------

    def _build_ui(self) -> None:
        # Top Header
        header = ctk.CTkFrame(self, height=56, corner_radius=0, fg_color="#0b0d17")
        header.pack(fill="x", side="top")

        ctk.CTkLabel(
            header,
            text="📱 TikTok Favorites Cleaner — Giả Lập Sạch LDPlayer (Không Cần DB)",
            font=ctk.CTkFont("Segoe UI", 16, "bold"),
            text_color="#fe2c55",
        ).pack(side="left", padx=16, pady=12)

        self._lbl_badge = ctk.CTkLabel(
            header,
            text="⚪ Chưa kiểm tra máy ảo",
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            text_color="#a4b0be",
        )
        self._lbl_badge.pack(side="right", padx=18)

        # Quick Guide Card
        guide = ctk.CTkFrame(self, corner_radius=8, fg_color="#15192b")
        guide.pack(fill="x", padx=14, pady=(10, 6))
        ctk.CTkLabel(
            guide,
            text=(
                "Quy trình 4 bước:  "
                "(1) Tạo/Cấu hình máy ảo sạch TikTok_Clean_VN  →  "
                "(2) Bật máy ảo & cài TikTok từ Google Play, đăng nhập tài khoản  →  "
                "(3) Vào Hồ sơ → Tab Đã lưu (Bookmark) → Mở video đầu tiên & bấm [🔍 Gỡ thử 1 bài]  →  "
                "(4) Bấm [▶️ Bắt đầu Dọn Tất Cả] để tự động gỡ đến 0 bài."
            ),
            font=ctk.CTkFont("Segoe UI", 11),
            text_color="#dfe4ea",
            justify="left",
            wraplength=1010,
        ).pack(anchor="w", padx=14, pady=8)

        # Step 1-3 Provisioning & Calibration Buttons Row
        vm_card = ctk.CTkFrame(self, corner_radius=8, fg_color="#171b2e")
        vm_card.pack(fill="x", padx=14, pady=6)

        ctk.CTkLabel(
            vm_card,
            text="🛠️ Quản lý Máy Ảo Sạch & Kiểm chuẩn ADB:",
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            text_color="#25f4ee",
        ).pack(anchor="w", padx=12, pady=(8, 4))

        btn_row1 = ctk.CTkFrame(vm_card, fg_color="transparent")
        btn_row1.pack(fill="x", padx=10, pady=(0, 10))

        self._btn_setup = ctk.CTkButton(
            btn_row1,
            text="🛠️ 1. Tạo / Cấu hình TikTok_Clean_VN",
            width=250,
            height=36,
            fg_color="#2f3542",
            hover_color="#3d4454",
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            command=self._on_click_setup_vm,
        )
        self._btn_setup.pack(side="left", padx=4)

        self._btn_boot = ctk.CTkButton(
            btn_row1,
            text="🚀 2. Bật Máy Ảo & Mở Google Play",
            width=245,
            height=36,
            fg_color="#1e90ff",
            hover_color="#187bcd",
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            command=self._on_click_boot_vm,
        )
        self._btn_boot.pack(side="left", padx=4)

        self._btn_open_tt = ctk.CTkButton(
            btn_row1,
            text="📲 Mở App TikTok",
            width=140,
            height=36,
            fg_color="#3742fa",
            hover_color="#2f36d6",
            font=ctk.CTkFont("Segoe UI", 12),
            command=self._on_click_open_tiktok,
        )
        self._btn_open_tt.pack(side="left", padx=4)

        self._btn_check = ctk.CTkButton(
            btn_row1,
            text="🔌 3. Kiểm tra ADB",
            width=150,
            height=36,
            fg_color="#2f3542",
            hover_color="#3d4454",
            font=ctk.CTkFont("Segoe UI", 12),
            command=self._on_click_check_adb,
        )
        self._btn_check.pack(side="left", padx=4)

        self._btn_probe = ctk.CTkButton(
            btn_row1,
            text="🔍 Gỡ thử 1 bài",
            width=165,
            height=36,
            fg_color="#ffa502",
            hover_color="#e08e00",
            text_color="#111111",
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            command=self._on_click_probe_one,
        )
        self._btn_probe.pack(side="left", padx=4)

        # Step 4 Cleanup Controls Card
        run_card = ctk.CTkFrame(self, corner_radius=8, fg_color="#171b2e")
        run_card.pack(fill="x", padx=14, pady=6)

        opt_row = ctk.CTkFrame(run_card, fg_color="transparent")
        opt_row.pack(fill="x", padx=10, pady=(10, 6))

        ctk.CTkLabel(
            opt_row,
            text="Nhịp tốc độ:",
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
        ).pack(side="left", padx=(4, 6))

        self._profile_var = ctk.StringVar(value=PROFILE_KEY_TO_LABEL["adaptive"])
        self._opt_profile = ctk.CTkOptionMenu(
            opt_row,
            values=list(PROFILE_LABEL_TO_KEY.keys()),
            variable=self._profile_var,
            width=355,
            fg_color="#2f3542",
            button_color="#3d4454",
        )
        self._opt_profile.pack(side="left", padx=4)

        ctk.CTkLabel(
            opt_row,
            text="Giới hạn số bài (0 = Dọn sạch đến 0):",
            font=ctk.CTkFont("Segoe UI", 12),
        ).pack(side="left", padx=(18, 6))

        self._max_var = ctk.StringVar(value="0")
        self._ent_max = ctk.CTkEntry(opt_row, textvariable=self._max_var, width=90)
        self._ent_max.pack(side="left", padx=4)

        ctrl_row = ctk.CTkFrame(run_card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=10, pady=(4, 10))

        self._btn_start = ctk.CTkButton(
            ctrl_row,
            text="▶️ Bắt đầu Dọn Tất Cả Favorites",
            width=270,
            height=40,
            fg_color="#00b894",
            hover_color="#009e7f",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            command=self._on_click_start_cleanup,
        )
        self._btn_start.pack(side="left", padx=4)

        self._btn_pause = ctk.CTkButton(
            ctrl_row,
            text="⏸️ Tạm dừng",
            width=165,
            height=40,
            fg_color="#f39c12",
            hover_color="#d68910",
            text_color="#111111",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            state="disabled",
            command=self._on_click_toggle_pause,
        )
        self._btn_pause.pack(side="left", padx=6)

        self._btn_stop = ctk.CTkButton(
            ctrl_row,
            text="⏹️ Dừng hẳn",
            width=145,
            height=40,
            fg_color="#e74c3c",
            hover_color="#c0392b",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            state="disabled",
            command=self._on_click_stop_cleanup,
        )
        self._btn_stop.pack(side="left", padx=4)

        self._btn_clear_log = ctk.CTkButton(
            ctrl_row,
            text="🧹 Xóa nhật ký",
            width=125,
            height=40,
            fg_color="#2f3542",
            hover_color="#3d4454",
            font=ctk.CTkFont("Segoe UI", 11),
            command=self._clear_log_ui,
        )
        self._btn_clear_log.pack(side="right", padx=4)

        # Live Counters Strip
        stats_frame = ctk.CTkFrame(self, corner_radius=8, fg_color="#111424")
        stats_frame.pack(fill="x", padx=14, pady=(4, 6))
        for col_idx in range(4):
            stats_frame.columnconfigure(col_idx, weight=1)

        self._lbl_unfav = self._make_counter_tile(stats_frame, 0, "✅ ĐÃ GỠ THÀNH CÔNG", "0", "#2ed573")
        self._lbl_skip = self._make_counter_tile(stats_frame, 1, "⏭️ ĐÃ TRẮNG / BỎ QUA", "0", "#70a1ff")
        self._lbl_refresh = self._make_counter_tile(stats_frame, 2, "🔄 LÀM MỚI LƯỚI", "0", "#a29bfe")
        self._lbl_action = self._make_counter_tile(stats_frame, 3, "⏱️ TRẠNG THÁI HIỆN TẠI", "Chờ lệnh", "#ffa502", small=True)

        # Direct CTkTextbox Log Viewer (NOT nested in CTkScrollableFrame)
        self._log_box = ctk.CTkTextbox(
            self,
            fg_color="#0d101d",
            text_color="#dfe6e9",
            font=ctk.CTkFont("Consolas", 11),
            wrap="word",
            corner_radius=8,
            state="disabled",
        )
        self._log_box.pack(fill="both", expand=True, padx=14, pady=(4, 14))

    def _make_counter_tile(
        self,
        parent: ctk.CTkFrame,
        col: int,
        title: str,
        init_val: str,
        val_color: str,
        *,
        small: bool = False,
    ) -> ctk.CTkLabel:
        tile = ctk.CTkFrame(parent, corner_radius=6, fg_color="#191e34")
        tile.grid(row=0, column=col, padx=6, pady=8, sticky="nsew")
        ctk.CTkLabel(
            tile,
            text=title,
            font=ctk.CTkFont("Segoe UI", 10, "bold"),
            text_color="#8395a7",
        ).pack(anchor="w", padx=10, pady=(6, 0))
        val_lbl = ctk.CTkLabel(
            tile,
            text=init_val,
            font=ctk.CTkFont("Segoe UI", 12 if small else 20, "bold"),
            text_color=val_color,
            anchor="w",
        )
        val_lbl.pack(anchor="w", padx=10, pady=(2, 6), fill="x")
        return val_lbl

    # ------------------ UI State Updates (Main Thread Only) ------------------

    def _append_log_ui(self, msg: str) -> None:
        ts = datetime.now().strftime("%H:%M:%S")
        self._log_box.configure(state="normal")
        self._log_box.insert("end", f"[{ts}] {msg}\n")
        self._log_line_count += 1
        if self._log_line_count > 1500:
            self._log_box.delete("1.0", "301.0")
            self._log_line_count -= 300
        self._log_box.see("end")
        self._log_box.configure(state="disabled")

    def _clear_log_ui(self) -> None:
        self._log_box.configure(state="normal")
        self._log_box.delete("1.0", "end")
        self._log_line_count = 0
        self._log_box.configure(state="disabled")

    def _apply_stats_ui(self, st: UnfavoriteStats, status_line: str) -> None:
        self._lbl_unfav.configure(text=f"{st.unfavorited:,}")
        self._lbl_skip.configure(text=f"{st.skipped_white + st.skipped_unavailable:,}")
        self._lbl_refresh.configure(text=f"{st.grid_refreshes:,}")
        short_status = status_line if len(status_line) <= 44 else (status_line[:41] + "...")
        self._lbl_action.configure(text=short_status)

        # Sync Pause/Resume button automatically if protective pause triggered
        if self._cleanup_running:
            if self._pause_event.is_set() or st.paused_reason:
                self._btn_pause.configure(
                    text="▶️ Tiếp tục chạy",
                    fg_color="#00b894",
                    hover_color="#009e7f",
                    text_color="#ffffff",
                )
                self._lbl_badge.configure(
                    text=f"🛡️ Đang tạm dừng bảo vệ ({st.paused_reason or 'Tạm dừng'})",
                    text_color="#ffa502",
                )
            else:
                self._btn_pause.configure(
                    text="⏸️ Tạm dừng",
                    fg_color="#f39c12",
                    hover_color="#d68910",
                    text_color="#111111",
                )

    def _set_busy_ui(self, busy: bool, *, is_cleanup: bool = False) -> None:
        self._worker_busy = busy
        self._cleanup_running = busy and is_cleanup
        action_state = "disabled" if busy else "normal"
        for b in (
            self._btn_setup,
            self._btn_boot,
            self._btn_open_tt,
            self._btn_check,
            self._btn_probe,
            self._btn_start,
        ):
            b.configure(state=action_state)

        if self._cleanup_running:
            self._btn_pause.configure(
                state="normal",
                text="⏸️ Tạm dừng",
                fg_color="#f39c12",
                hover_color="#d68910",
                text_color="#111111",
            )
            self._btn_stop.configure(state="normal")
        else:
            self._btn_pause.configure(
                state="disabled",
                text="⏸️ Tạm dừng",
                fg_color="#f39c12",
                hover_color="#d68910",
                text_color="#111111",
            )
            self._btn_stop.configure(state="disabled")

    def _on_worker_finished_ui(self, summary: str) -> None:
        self._set_busy_ui(False)
        if summary:
            self._lbl_action.configure(text=summary[:44])

    # ------------------ Button Handlers ------------------

    def _run_bg_task(self, fn, *, is_cleanup: bool = False) -> None:
        if self._worker_busy:
            messagebox.showwarning("Đang xử lý", "Đang có tác vụ chạy, vui lòng chờ hoặc bấm Dừng!")
            return
        self._stop_event.clear()
        self._pause_event.clear()
        self._set_busy_ui(True, is_cleanup=is_cleanup)

        def _wrapper() -> None:
            summary = "Hoàn tất"
            try:
                res = fn()
                if isinstance(res, str) and res:
                    summary = res
            except Exception as exc:
                err_txt = str(exc)
                self._enqueue_log(f"❌ Lỗi: {err_txt}")
                self._enqueue_status("🔴 Gặp lỗi", "#ff4757")
                summary = "Gặp lỗi"
            finally:
                self._ui_queue.put(("worker_done", summary))

        threading.Thread(target=_wrapper, daemon=True).start()

    def _on_click_setup_vm(self) -> None:
        def _task() -> str:
            self._enqueue_status("⚙️ Đang cấu hình máy ảo...", "#ffa502")
            res = self._engine.setup_clean_vm()
            ident = res["identity"]
            self._enqueue_log(
                f"📋 Thông số '{res['vm_name']}' (index={res['vm_index']}): "
                f"Model={ident['model']}, IMSI={ident['imsi']}, ICCID={ident['simserial']}, "
                f"MAC={ident['mac']}, SĐT={ident['pnumber']}, GPS=({ident['gps_lat']}, {ident['gps_lng']}), root=0."
            )
            self._enqueue_status(f"🟢 Đã cấu hình {res['vm_name']} (index {res['vm_index']})", "#2ed573")
            return f"Đã cấu hình index {res['vm_index']}"

        self._run_bg_task(_task)

    def _on_click_boot_vm(self) -> None:
        def _task() -> str:
            self._enqueue_status("🚀 Đang khởi động TikTok_Clean_VN...", "#1e90ff")
            res = self._engine.boot_vm_and_wait(
                open_play_store=True,
                stop_event=self._stop_event,
            )
            props = res["props"]
            self._enqueue_log(
                f"✅ Máy ảo sẵn sàng! Serial={res['serial']} | "
                f"SIM={props.get('gsm.sim.operator.numeric')}/{props.get('gsm.sim.operator.iso-country')} | "
                f"TZ={props.get('persist.sys.timezone')} | Đã gửi lệnh mở Google Play ({TIKTOK_PACKAGE_VN})."
            )
            self._enqueue_status(f"🟢 {self._vm_name} Online ({res['serial']})", "#2ed573")
            return f"Online ({res['serial']})"

        self._run_bg_task(_task)

    def _on_click_open_tiktok(self) -> None:
        def _task() -> str:
            out = self._engine.launch_tiktok_app()
            self._enqueue_log(f"📲 Kết quả mở TikTok: {out[:160]}")
            return "Đã mở TikTok"

        self._run_bg_task(_task)

    def _on_click_check_adb(self) -> None:
        def _task() -> str:
            self._enqueue_status("🔌 Đang kiểm tra ADB...", "#1e90ff")
            info = self._engine.check_environment()
            if not info.get("exists"):
                self._enqueue_log(f"⚠️ Máy ảo '{self._vm_name}' chưa tồn tại! Hãy bấm Bước 1 để tạo.")
                self._enqueue_status("⚪ Chưa tạo máy ảo", "#ffa502")
                return "Chưa tạo VM"
            if not info.get("running"):
                self._enqueue_log(
                    f"ℹ️ Máy ảo '{self._vm_name}' (index={info['vm_index']}, model={info['model']}, "
                    f"rootMode={info['root_mode_config']}, MAC={info['mac']}) đang TẮT. Hãy bấm Bước 2 để bật."
                )
                self._enqueue_status("🟡 Máy ảo đang tắt", "#ffa502")
                return "Máy ảo đang tắt"

            props = info.get("props", {})
            self._enqueue_log(
                f"✅ ADB OK: serial={info['serial']} | {info['wm_size']} | "
                f"rootMode={info['root_mode_config']} ({info['shell_id']}) | "
                f"SIM={props.get('gsm.sim.operator.numeric')}/{props.get('gsm.sim.operator.iso-country')} | "
                f"TZ={props.get('persist.sys.timezone')} | TikTok={info.get('tiktok_installed') or 'Chưa cài'}"
            )
            self._enqueue_log(
                f"🖥️ Foreground={info.get('foreground_package')} | "
                f"Screen={info.get('screenshot_size')} -> [{info.get('screen_state')}] {info.get('screen_detail')}"
            )
            self._enqueue_status(f"🟢 ADB Sẵn sàng ({info['serial']})", "#2ed573")
            return str(info.get("screen_state", "ADB OK"))

        self._run_bg_task(_task)

    def _on_click_probe_one(self) -> None:
        def _task() -> str:
            self._enqueue_status("🔍 Đang gỡ thử 1 bài...", "#ffa502")
            res = self._engine.probe_one()
            if res.get("ok"):
                self._enqueue_status("🟢 Gỡ thử 1 bài thành công!", "#2ed573")
                return "Gỡ thử 1 bài OK"
            self._enqueue_status(f"🟡 Chưa gỡ ({res.get('reason')})", "#ffa502")
            return f"Chưa gỡ: {res.get('reason')}"

        self._run_bg_task(_task)

    def _on_click_start_cleanup(self) -> None:
        prof_label = self._profile_var.get()
        prof_key = PROFILE_LABEL_TO_KEY.get(prof_label, "adaptive")
        raw_max = self._max_var.get().strip()
        try:
            max_items = max(0, int(raw_max or "0"))
        except ValueError:
            messagebox.showerror("Giá trị không hợp lệ", "Giới hạn số bài phải là số nguyên >= 0!")
            return

        def _task() -> str:
            self._enqueue_status("🟢 Đang tự động dọn Favorites...", "#2ed573")
            st = self._engine.run_all_favorites_cleanup(
                profile_key=prof_key,
                max_items=max_items,
                stop_event=self._stop_event,
                pause_event=self._pause_event,
                on_progress=self._enqueue_stats,
            )
            self._enqueue_stats(
                st,
                "🎉 Đã dọn sạch 0 bài!" if st.finished_all_zero else f"Đã dừng (Đã gỡ: {st.unfavorited})",
            )
            if st.finished_all_zero:
                self._enqueue_status(f"🎉 Hoàn tất 100% ({st.unfavorited} bài)", "#2ed573")
                return f"Hoàn tất 100% ({st.unfavorited})"
            self._enqueue_status(f"⚪ Đã dừng (Đã gỡ: {st.unfavorited})", "#a4b0be")
            return f"Đã gỡ {st.unfavorited} bài"

        self._run_bg_task(_task, is_cleanup=True)

    def _on_click_toggle_pause(self) -> None:
        if not self._cleanup_running:
            return
        if self._pause_event.is_set():
            self._pause_event.clear()
            self._btn_pause.configure(
                text="⏸️ Tạm dừng",
                fg_color="#f39c12",
                hover_color="#d68910",
                text_color="#111111",
            )
            self._lbl_badge.configure(text="🟢 Đang tiếp tục dọn Favorites...", text_color="#2ed573")
            self._append_log_ui("▶️ Đã tiếp tục tiến trình dọn Favorites.")
        else:
            self._pause_event.set()
            self._btn_pause.configure(
                text="▶️ Tiếp tục chạy",
                fg_color="#00b894",
                hover_color="#009e7f",
                text_color="#ffffff",
            )
            self._lbl_badge.configure(text="🟡 Đang tạm dừng", text_color="#ffa502")
            self._append_log_ui("⏸️ Đã tạm dừng tiến trình (bấm [▶️ Tiếp tục chạy] để chạy tiếp).")

    def _on_click_stop_cleanup(self) -> None:
        if not self._worker_busy:
            return
        self._stop_event.set()
        self._pause_event.clear()
        self._append_log_ui("⏹️ Đang gửi tín hiệu dừng an toàn...")
        self._lbl_badge.configure(text="🔴 Đang dừng...", text_color="#ff4757")

    def _on_close(self) -> None:
        if self._closing:
            return
        self._closing = True
        self._stop_event.set()
        self._pause_event.clear()
        for aid in (self._poll_after_id, self._auto_close_id):
            if aid is not None:
                try:
                    self.after_cancel(aid)
                except Exception:
                    pass
        try:
            self.quit()
        except Exception:
            pass
        try:
            self.destroy()
        except Exception:
            pass


# ---------------------------------------------------------------------------
# Automated Self-Test Suite (`--self-test`)
# ---------------------------------------------------------------------------

def _draw_bookmark_ribbon(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    color: Tuple[int, int, int],
    *,
    w: int = 58,
    h: int = 72,
    notch_h: int = 19,
) -> None:
    """Draw a realistic TikTok right-rail Bookmark ribbon polygon with bottom inverted V-notch."""
    x0 = cx - w // 2
    x1 = cx + w // 2
    y0 = cy - h // 2
    y1 = cy + h // 2
    poly = [
        (x0, y0),
        (x1, y0),
        (x1, y1),
        (cx, y1 - notch_h),
        (x0, y1),
    ]
    draw.polygon(poly, fill=color)


def _make_synthetic_video_frame(
    *,
    bookmark_color: Optional[Tuple[int, int, int]] = (250, 206, 21),
    bookmark_xy: Tuple[int, int] = (996, 1392),
    bg_seed: int = 10,
    caption_tag: str = "author_a",
) -> Image.Image:
    """Build a textured 1080x1920 video/photo frame with right-rail icons & bottom caption."""
    img = Image.new("RGB", (1080, 1920), (26, 30, 44))
    draw = ImageDraw.Draw(img)
    # Varied video scenery rectangles so frame is non-uniform like real video
    for i in range(14):
        y = 140 + i * 105
        c = ((bg_seed * 37 + i * 19) % 140 + 30, (bg_seed * 53 + i * 29) % 130 + 35, (bg_seed * 71 + i * 17) % 150 + 40)
        draw.rectangle([40 + (i % 3) * 35, y, 890 - (i % 2) * 40, y + 85], fill=c)

    # Right-rail Heart (Red #FE2C55) & Comment (White circle) & Share
    draw.ellipse([964, 1025, 1028, 1085], fill=(254, 44, 85))
    draw.ellipse([966, 1185, 1026, 1242], fill=(238, 238, 242))
    if bookmark_color is not None:
        _draw_bookmark_ribbon(draw, bookmark_xy[0], bookmark_xy[1], bookmark_color)
    draw.polygon([(972, 1555), (1024, 1555), (998, 1525)], fill=(235, 235, 240))

    # Bottom-left @username & caption bars (white UI text over moving video)
    if caption_tag == "author_a":
        draw.rectangle([48, 1555, 290, 1582], fill=(242, 242, 242))
        draw.rectangle([48, 1605, 560, 1630], fill=(236, 236, 240))
    else:
        draw.rectangle([48, 1530, 470, 1556], fill=(242, 242, 244))
        draw.rectangle([48, 1645, 250, 1698], fill=(238, 238, 242))
    return img


def run_self_tests(test_gui: bool = True) -> int:
    print("=== CHẠY KIỂM THỬ TỰ ĐỘNG (SELF-TEST) LDPLAYER UNFAVORITE ENGINE ===", flush=True)
    checks_passed = 0

    def _ok(name: str) -> None:
        nonlocal checks_passed
        checks_passed += 1
        print(f"  [PASS #{checks_passed:02d}] {name}", flush=True)

    # 1. Identity generator & Luhn & Non-00:DB MAC & Protected VM Guard
    for _ in range(25):
        ident = generate_vn_samsung_identity()
        assert ident["manufacturer"] == "samsung" and ident["model"] == "SM-S918B"
        assert len(ident["imei"]) == 15 and verify_luhn(ident["imei"])
        assert ident["imsi"].startswith("45204") and len(ident["imsi"]) == 15
        assert ident["simserial"].startswith("898404") and len(ident["simserial"]) == 20 and verify_luhn(ident["simserial"])
        assert ident["pnumber"].startswith("+8498") and len(ident["pnumber"]) == 12
        assert len(ident["mac"]) == 12 and not ident["mac"].upper().startswith("00DB")
    eng = LDPlayerUnfavoriteEngine()
    for bad_idx in (0, 1):
        try:
            eng.get_vm_config_path(bad_idx)
            raise AssertionError(f"Protected VM index {bad_idx} was NOT blocked!")
        except RuntimeError:
            pass
    _ok("Sinh định danh Samsung VN (IMEI/ICCID Luhn, Viettel 45204, MAC khác 00:DB) & khóa bảo vệ leidian0/leidian1")

    # 2. Standard Video Yellow Bookmark (#FACE15 & #FFB800)
    f_std_y1 = _make_synthetic_video_frame(bookmark_color=(250, 206, 21), bookmark_xy=(996, 1392))
    an_y1 = analyze_tiktok_screen(f_std_y1)
    assert an_y1.state == "VIDEO_YELLOW_BOOKMARK" and an_y1.yellow_bookmark is not None
    assert abs(an_y1.yellow_bookmark.cx - 996) <= 4 and abs(an_y1.yellow_bookmark.cy - 1392) <= 6

    f_std_y2 = _make_synthetic_video_frame(bookmark_color=(255, 184, 0), bookmark_xy=(998, 1410))
    an_y2 = analyze_tiktok_screen(f_std_y2)
    assert an_y2.state == "VIDEO_YELLOW_BOOKMARK" and an_y2.yellow_bookmark is not None
    _ok("Nhận diện chính xác Bookmark VÀNG (#FACE15 & #FFB800) trên bài Video chuẩn")

    # 3. Photo-Mode Shifted Yellow Bookmark (y=1215)
    f_photo = _make_synthetic_video_frame(bookmark_color=(250, 206, 21), bookmark_xy=(994, 1215), bg_seed=4)
    an_photo = analyze_tiktok_screen(f_photo)
    assert an_photo.state == "VIDEO_YELLOW_BOOKMARK" and an_photo.yellow_bookmark is not None
    assert abs(an_photo.yellow_bookmark.cy - 1215) <= 6
    _ok("Nhận diện động Bookmark VÀNG dịch vị trí trên bài Chế độ Ảnh (Photo-mode)")

    # 4. Already-White Bookmark (MUST NOT report yellow!)
    f_white = _make_synthetic_video_frame(bookmark_color=(236, 238, 240), bookmark_xy=(996, 1392))
    an_white = analyze_tiktok_screen(f_white)
    assert an_white.state == "VIDEO_WHITE_BOOKMARK" and an_white.yellow_bookmark is None
    _ok("Phân biệt chuẩn Bookmark TRẮNG đã gỡ sẵn (không bao giờ chạm nhầm)")

    # 5. False-Positive Rejection: Full Yellow Video Background & Solid Yellow Circle Avatar/Disc
    f_yellow_bg = Image.new("RGB", (1080, 1920), (250, 206, 21))
    draw_ybg = ImageDraw.Draw(f_yellow_bg)
    _draw_bookmark_ribbon(draw_ybg, 996, 1392, (245, 245, 245))
    an_ybg = analyze_tiktok_screen(f_yellow_bg)
    assert an_ybg.state != "VIDEO_YELLOW_BOOKMARK"

    f_yellow_circle = _make_synthetic_video_frame(bookmark_color=(238, 238, 240), bookmark_xy=(996, 1392))
    ImageDraw.Draw(f_yellow_circle).ellipse([964, 1356, 1028, 1424], fill=(250, 206, 21))
    # Overwrite white ribbon with a convex yellow circle — V-notch geometry check must reject circle!
    f_only_circle = _make_synthetic_video_frame(bookmark_color=None)
    ImageDraw.Draw(f_only_circle).ellipse([964, 1356, 1028, 1424], fill=(250, 206, 21))
    an_circ = analyze_tiktok_screen(f_only_circle)
    assert an_circ.state != "VIDEO_YELLOW_BOOKMARK"
    _ok("Chống dương tính giả: loại bỏ nền video màu vàng rực & hình tròn vàng (nhờ kiểm định khía chữ V)")

    # 6. Yellow -> White Post-Tap Verification (True on White, False on Still-Yellow, False on White Comment Drawer)
    ok_tr, msg_tr = verify_yellow_to_white_transition(f_white, an_y1.yellow_bookmark)
    assert ok_tr, f"Expected True on Yellow->White, got {msg_tr}"
    ok_still, _ = verify_yellow_to_white_transition(f_std_y1, an_y1.yellow_bookmark)
    assert not ok_still, "Expected False when bookmark stays Yellow"

    f_comment_sheet = f_white.copy()
    ImageDraw.Draw(f_comment_sheet).rectangle([0, 760, 1080, 1920], fill=(250, 250, 250))
    ok_sheet, _ = verify_yellow_to_white_transition(f_comment_sheet, an_y1.yellow_bookmark)
    assert not ok_sheet, "Expected False when white comment drawer covers lower screen"
    _ok("Kiểm chứng hậu chạm Vàng → Trắng & chặn nhầm lẫn khi bung khung Bình luận trắng")

    # 7. Unavailable Video Screen Rejection
    f_unavail = Image.new("RGB", (1080, 1920), (22, 23, 28))
    draw_u = ImageDraw.Draw(f_unavail)
    draw_u.ellipse([495, 810, 585, 900], outline=(130, 132, 140), width=4)
    draw_u.rectangle([310, 935, 770, 965], fill=(150, 150, 158))
    an_unavail = analyze_tiktok_screen(f_unavail)
    assert an_unavail.state == "VIDEO_UNAVAILABLE" and an_unavail.yellow_bookmark is None
    _ok("Nhận diện màn hình Video không khả dụng / đã xóa (bỏ qua an toàn không chạm)")

    # 8. Captcha Modal Detection
    f_cap = Image.new("RGB", (1080, 1920), (24, 25, 30))
    draw_c = ImageDraw.Draw(f_cap)
    draw_c.rectangle([150, 500, 930, 1400], fill=(248, 248, 250))
    draw_c.rectangle([180, 680, 900, 1180], fill=(75, 115, 155))  # puzzle image inside card
    an_cap = analyze_tiktok_screen(f_cap)
    assert an_cap.state == "CAPTCHA"
    _ok("Nhận diện khung xác minh Captcha bảo vệ phiên")

    # 9. Favorites 3-Column Grid: Populated (Multi & 1-Card) vs Empty (0 Favorites) in Light & Dark Mode
    for bg_col in ((255, 255, 255), (18, 18, 22)):
        fg_txt = (40, 40, 45) if bg_col[0] > 200 else (220, 220, 228)
        # Empty Grid (0 items, centered empty-state message)
        g_empty = Image.new("RGB", (1080, 1920), bg_col)
        de = ImageDraw.Draw(g_empty)
        de.ellipse([460, 250, 620, 410], fill=(120, 130, 150))  # profile avatar
        de.line([(40, 810), (1040, 810)], fill=(180, 180, 185), width=2)  # tab divider
        de.rectangle([310, 1180, 770, 1280], fill=fg_txt)  # centered "Chưa có video yêu thích"
        st_e, xy_e, _ = analyze_favorites_grid(g_empty)
        assert st_e == "GRID_EMPTY" and xy_e is None

        # Single Remaining Card in Column 1 (even a dark video card with play count!)
        g_one = g_empty.copy()
        d1 = ImageDraw.Draw(g_one)
        d1.rectangle([4, 940, 356, 1415], fill=(32, 34, 42))
        d1.polygon([(28, 1365), (28, 1395), (52, 1380)], fill=(250, 250, 250))  # play triangle
        d1.rectangle([62, 1370, 145, 1392], fill=(245, 245, 245))  # view count
        st_1, xy_1, _ = analyze_favorites_grid(g_one)
        assert st_1 == "GRID_HAS_ITEMS" and xy_1 is not None and 100 <= xy_1[0] <= 260
    _ok("Phân tích lưới Favorites 3 cột: nhận diện chính xác Còn bài (kể cả 1 bài tối) vs Trống 0 bài (Sáng & Tối)")

    # 10. Frozen-Frame & Moving-Video End-of-Feed Bounce Detection
    sig_v1_a = compute_feed_signatures(f_white)
    # Static frozen frame
    same_static, _ = is_same_feed_item(sig_v1_a, sig_v1_a, curr_bookmark_is_white=True)
    assert same_static
    # Moving last video (different video background seed, SAME @username caption strip, bookmark already white)
    f_moving_bounce = _make_synthetic_video_frame(
        bookmark_color=(236, 238, 240), bg_seed=99, caption_tag="author_a"
    )
    same_bounce, _ = is_same_feed_item(
        sig_v1_a, compute_feed_signatures(f_moving_bounce), curr_bookmark_is_white=True
    )
    assert same_bounce
    # Distinct next video (even if its bookmark is ALSO white, different @username/caption layout must return False!)
    f_next_vid = _make_synthetic_video_frame(
        bookmark_color=(236, 238, 240), bg_seed=77, caption_tag="author_b"
    )
    same_next, _ = is_same_feed_item(
        sig_v1_a, compute_feed_signatures(f_next_vid), curr_bookmark_is_white=True
    )
    assert not same_next
    _ok("Phát hiện kẹt khung hình & chạm đáy danh sách (kể cả khi video cuối cùng đang chuyển động)")

    # 11. CustomTkinter Python 3.14 / Tcl 9.0 GUI Smoke Check
    if test_gui:
        app = LDUnfavoriteApp(auto_close_ms=350)
        app._enqueue_log("Self-test SimpleQueue message")
        app._enqueue_stats(UnfavoriteStats(unfavorited=7, skipped_white=2, grid_refreshes=1), "Self-test OK")
        app.mainloop()
        _ok("Khởi tạo & đóng sạch giao diện CustomTkinter Dark-Mode (Python 3.14 / Tcl 9.0 SimpleQueue)")

    # 12. End-to-End State-Machine Cleanup Loop Simulation (Grid -> Unfav -> Skip White/Unavail -> Photo -> Bounce -> Empty 0)
    class _SimEngine(LDPlayerUnfavoriteEngine):
        def __init__(self) -> None:
            super().__init__(log_fn=lambda _: None)
            self.taps: List[Tuple[int, int]] = []
            self.keyevents: List[str] = []
            self.feed_idx = -1  # -1 = on populated Favorites grid; -2 = on empty Favorites grid
            self.items = [
                {"state": "yellow", "xy": (996, 1392), "seed": 11, "tag": "author_a"},
                {"state": "white", "xy": (996, 1392), "seed": 22, "tag": "author_b"},
                {"state": "unavail"},
                {"state": "yellow", "xy": (994, 1215), "seed": 33, "tag": "author_a"},
            ]

        def resolve_adb_serial(self, vm_index: Optional[int] = None) -> str:
            return "emulator-5558"

        def get_foreground_window_info(self, serial: Optional[str] = None) -> Tuple[str, str]:
            return TIKTOK_PACKAGE_VN, "com.ss.android.ugc.aweme.main.MainActivity"

        def _interruptible_sleep(self, seconds: float, *, stop_event=None, pause_event=None) -> bool:
            if stop_event and stop_event.is_set():
                return False
            if pause_event and pause_event.is_set():
                return False
            return True

        def capture_screenshot_ram(self, serial: Optional[str] = None) -> Image.Image:
            if self.feed_idx == -1:
                return g_one
            if self.feed_idx == -2:
                return g_empty
            it = self.items[self.feed_idx]
            if it["state"] == "unavail":
                return f_unavail
            col = (250, 206, 21) if it["state"] == "yellow" else (236, 238, 240)
            return _make_synthetic_video_frame(
                bookmark_color=col, bookmark_xy=it["xy"], bg_seed=it["seed"], caption_tag=it["tag"]
            )

        def human_tap(self, cx: int, cy: int, *, serial: str, jitter_x: int = 9, jitter_y: int = 11, screen_size=(1080, 1920)) -> Tuple[int, int]:
            self.taps.append((cx, cy))
            if self.feed_idx == -1:
                self.feed_idx = 0
            elif 0 <= self.feed_idx < len(self.items):
                it = self.items[self.feed_idx]
                if it["state"] == "yellow":
                    it["state"] = "white"
            return cx, cy

        def human_swipe_next_video(self, *, serial: str, screen_size=(1080, 1920)) -> None:
            if self.feed_idx < len(self.items) - 1:
                self.feed_idx += 1
            else:
                # Simulate moving last video bouncing at end-of-feed
                self.items[self.feed_idx]["seed"] = 99

        def _run_adb(self, args, *, serial=None, timeout=20.0, binary=False):
            if len(args) >= 4 and args[:3] == ["shell", "input", "keyevent"] and args[3] == "4":
                self.keyevents.append("BACK")
                # After unfavoriting all yellow items, backing out + refreshing shows empty 0 grid
                has_yellow_left = any(x.get("state") == "yellow" for x in self.items)
                self.feed_idx = -1 if has_yellow_left else -2
            return subprocess.CompletedProcess(args, 0, stdout="", stderr="")

    sim = _SimEngine()
    sim_stats = sim.run_all_favorites_cleanup(profile_key="adaptive")
    assert sim_stats.finished_all_zero is True
    assert sim_stats.unfavorited == 2
    assert sim_stats.skipped_white == 1
    assert sim_stats.skipped_unavailable == 1
    assert sim_stats.grid_refreshes == 1
    # Exactly 3 taps: 1 to open first card on grid + 2 yellow bookmarks (0 taps on white or unavailable!)
    assert len(sim.taps) == 3, f"Expected exactly 3 taps, got {sim.taps}"
    _ok("Mô phỏng E2E vòng lặp dọn Favorites: Mở lưới → Gỡ Video & Ảnh → Bỏ qua Trắng/Ẩn (0 chạm) → Chạm đáy → Làm mới lưới → 0 bài")

    # 13. Protective Pause on Captcha & Rate-Limit Snap-Back + gui_manager Launcher Check
    class _CaptchaEngine(_SimEngine):
        def capture_screenshot_ram(self, serial: Optional[str] = None) -> Image.Image:
            return f_cap

    cap_eng = _CaptchaEngine()
    p_ev = threading.Event()
    cap_stats = cap_eng.run_all_favorites_cleanup(pause_event=p_ev)
    assert p_ev.is_set() and cap_stats.paused_reason == "CAPTCHA"

    class _RateLimitEngine(_SimEngine):
        def human_tap(self, cx: int, cy: int, **kw) -> Tuple[int, int]:
            # Simulate TikTok rate-limit toast keeping bookmark yellow after tap
            self.taps.append((cx, cy))
            if self.feed_idx == -1:
                self.feed_idx = 0
            return cx, cy

    rl_eng = _RateLimitEngine()
    rl_eng.feed_idx = 0
    rl_eng.items = [
        {"state": "yellow", "xy": (996, 1392), "seed": 11, "tag": "author_a"},
        {"state": "yellow", "xy": (996, 1392), "seed": 44, "tag": "author_b"},
    ]
    p_ev2 = threading.Event()
    rl_stats = rl_eng.run_all_favorites_cleanup(pause_event=p_ev2)
    assert p_ev2.is_set() and rl_stats.paused_reason == "RATE_LIMIT"

    import gui_manager
    assert hasattr(gui_manager.TikTokDownloadManagerApp, "_open_ldplayer_unfavorite_tool")
    _ok("Cầu chì tạm dừng bảo vệ khi gặp Captcha / Rate-limit & tích hợp nút mở từ gui_manager.py")

    # 14. Real TikTok Top-Bar Icons (+Friend & Hamburger Menu) on Empty & Populated Grids
    g_real_top = Image.new("RGB", (1080, 1920), (255, 255, 255))
    drt = ImageDraw.Draw(g_real_top)
    drt.ellipse([54, 130, 82, 156], outline=(22, 24, 35), width=4)
    drt.arc([46, 154, 92, 182], 180, 360, fill=(22, 24, 35), width=4)
    for yy in (132, 148, 164):
        drt.rectangle([978, yy, 1028, yy + 5], fill=(22, 24, 35))
    drt.ellipse([460, 250, 620, 410], fill=(120, 130, 150))
    drt.rectangle([310, 1180, 770, 1280], fill=(40, 40, 45))
    st_rt_e, xy_rt_e, _ = analyze_favorites_grid(g_real_top)
    assert st_rt_e == "GRID_EMPTY" and xy_rt_e is None

    g_real_cards = g_real_top.copy()
    drc = ImageDraw.Draw(g_real_cards)
    for col_x in (4, 362, 720):
        drc.rectangle([col_x, 960, col_x + 354, 1435], fill=(60, 90, 140))
        drc.rectangle([col_x + 20, 1380, col_x + 120, 1405], fill=(245, 245, 245))
    st_rt_c, xy_rt_c, _ = analyze_favorites_grid(g_real_cards)
    assert st_rt_c == "GRID_HAS_ITEMS" and xy_rt_c is not None and 980 <= xy_rt_c[1] <= 1410
    _ok("Lưới Hồ sơ thực tế có icon +Bạn bè & Menu 3 gạch trên thanh đỉnh: nhận diện đúng Trống & Còn bài")

    # 15. Tall Expanded Profile Header + Bio + Tab Bar + Sub-Chips + Collections Carousel Above Video Grid
    g_tall = g_real_top.copy()
    dt = ImageDraw.Draw(g_tall)
    # Remove centered empty message, draw Bio + Tab bar (y=975..1075) + [Bài đăng | Bộ sưu tập] + Collection folder card
    dt.rectangle([280, 1150, 800, 1300], fill=(255, 255, 255))
    dt.rectangle([220, 860, 860, 882], fill=(30, 30, 35))
    dt.line([(0, 975), (1080, 975)], fill=(220, 220, 225), width=2)
    for tx in (110, 390, 670, 950):
        dt.rectangle([tx, 1005, tx + 52, 1050], outline=(25, 25, 30), width=4)
    dt.line([(0, 1075), (1080, 1075)], fill=(220, 220, 225), width=2)
    dt.rectangle([42, 1095, 210, 1158], fill=(24, 24, 28))
    dt.rectangle([230, 1095, 450, 1158], fill=(240, 240, 244))
    # Padded horizontal Collection folder card (x>=42, height=110px) above Video Grid
    dt.rectangle([42, 1175, 480, 1285], fill=(235, 236, 242))
    # Actual 3-column edge-to-edge Video Grid starting at y=1310..1715
    for col_x in (2, 362, 722):
        dt.rectangle([col_x, 1310, col_x + 356, 1715], fill=(45, 85, 130))
        dt.rectangle([col_x + 24, 1665, col_x + 130, 1692], fill=(245, 245, 245))
    st_tall, xy_tall, _ = analyze_favorites_grid(g_tall)
    assert st_tall == "GRID_HAS_ITEMS" and xy_tall is not None and 1330 <= xy_tall[1] <= 1700, f"Got {st_tall}, {xy_tall}"
    _ok("Hồ sơ mở rộng có Bio dài + Thanh Tab + Chip Bộ sưu tập: chạm đúng Thẻ Video #1 (không chạm nhầm Tab/Folder)")

    # 16. Blank Loading Flash Rejection & Low-Positioned Dark Card in Dark Mode
    for blank_col in ((255, 255, 255), (18, 18, 22)):
        st_bl, _, _ = analyze_favorites_grid(Image.new("RGB", (1080, 1920), blank_col))
        assert st_bl == "NOT_GRID", f"Blank loading screen {blank_col} falsely matched {st_bl}"

    g_dark_low = Image.new("RGB", (1080, 1920), (18, 18, 22))
    ddl = ImageDraw.Draw(g_dark_low)
    ddl.ellipse([460, 250, 620, 410], fill=(120, 130, 150))
    ddl.rectangle([4, 1160, 356, 1635], fill=(23, 24, 29))
    ddl.polygon([(22, 1590), (22, 1618), (44, 1604)], fill=(250, 250, 250))
    ddl.rectangle([54, 1594, 145, 1616], fill=(245, 245, 245))
    st_dl, xy_dl, _ = analyze_favorites_grid(g_dark_low)
    assert st_dl == "GRID_HAS_ITEMS" and xy_dl is not None and 1200 <= xy_dl[1] <= 1600, f"Got {st_dl}, {xy_dl}"
    _ok("Chặn báo 0 bài giả khi màn hình trắng/tối đang tải & bắt trọn 1 thẻ video tối nằm thấp ở Dark Mode")

    # 17. Bright/White Video Background Post-Tap Yellow -> White Transition (with pre_img)
    f_bright_pre = Image.new("RGB", (1080, 1920), (244, 245, 247))
    dbp = ImageDraw.Draw(f_bright_pre)
    dbp.rectangle([60, 220, 880, 900], fill=(120, 165, 215))
    _draw_bookmark_ribbon(dbp, 996, 1392, (250, 206, 21))
    an_bp = analyze_tiktok_screen(f_bright_pre)
    assert an_bp.state == "VIDEO_YELLOW_BOOKMARK" and an_bp.yellow_bookmark is not None
    f_bright_post = f_bright_pre.copy()
    _draw_bookmark_ribbon(ImageDraw.Draw(f_bright_post), 996, 1392, (252, 252, 254))
    ok_bright, msg_bright = verify_yellow_to_white_transition(
        f_bright_post, an_bp.yellow_bookmark, pre_img=f_bright_pre
    )
    assert ok_bright, f"Bright background Yellow->White failed: {msg_bright}"
    # Still rejects newly opened white comment sheet even when pre_img is passed!
    ok_sheet2, _ = verify_yellow_to_white_transition(
        f_comment_sheet, an_y1.yellow_bookmark, pre_img=f_std_y1
    )
    assert not ok_sheet2
    _ok("Hậu kiểm Vàng → Trắng chính xác ngay cả trên video nền trắng sáng (phân biệt với bung khung Bình luận)")

    # 18. Captcha Modal Over 55%-Dimmed Bright Daylight Video
    f_day = _make_synthetic_video_frame(bookmark_color=(250, 206, 21))
    dday = ImageDraw.Draw(f_day)
    dday.rectangle([0, 100, 1080, 900], fill=(225, 235, 248))
    dday.rectangle([200, 180, 500, 310], fill=(60, 85, 110))
    dday.rectangle([0, 900, 1080, 1800], fill=(195, 205, 185))
    f_dimmed_cap = f_day.point(lambda p: int(p * 0.45))
    dc2 = ImageDraw.Draw(f_dimmed_cap)
    dc2.rectangle([150, 500, 930, 1400], fill=(248, 248, 250))
    dc2.rectangle([180, 680, 900, 1180], fill=(75, 115, 155))
    assert analyze_tiktok_screen(f_dimmed_cap).state == "CAPTCHA"
    # Undimmed daylight video with yellow bookmark MUST still be VIDEO_YELLOW_BOOKMARK, NOT CAPTCHA
    _draw_bookmark_ribbon(dday, 996, 1392, (250, 206, 21))
    assert analyze_tiktok_screen(f_day).state == "VIDEO_YELLOW_BOOKMARK"
    _ok("Nhận diện Captcha chuẩn xác kể cả khi phủ lớp mờ 55% trên nền video ban ngày sáng rực")

    # 19. Narrow/High-Shifted Yellow Ribbon, White Ribbon Touching Count Text ('12.3K') & Outlined White Ribbon
    f_narrow_high = _make_synthetic_video_frame(bookmark_color=None)
    _draw_bookmark_ribbon(ImageDraw.Draw(f_narrow_high), 996, 895, (250, 206, 21), w=42, h=74, notch_h=20)
    an_nh = analyze_tiktok_screen(f_narrow_high)
    assert an_nh.state == "VIDEO_YELLOW_BOOKMARK" and an_nh.yellow_bookmark is not None
    assert abs(an_nh.yellow_bookmark.cy - 895) <= 6

    f_w_count = _make_synthetic_video_frame(bookmark_color=None)
    dwc = ImageDraw.Draw(f_w_count)
    _draw_bookmark_ribbon(dwc, 996, 1392, (238, 238, 242), w=56, h=70, notch_h=18)
    # Count digits 1px/touching below prongs (y1=1427 -> label at 1428..1452)
    dwc.rectangle([956, 1428, 1036, 1452], fill=(235, 235, 240))
    assert analyze_tiktok_screen(f_w_count).state == "VIDEO_WHITE_BOOKMARK"

    f_w_outlined = _make_synthetic_video_frame(bookmark_color=None)
    dwo = ImageDraw.Draw(f_w_outlined)
    poly_out = [(968, 1356), (1024, 1356), (1024, 1428), (996, 1408), (968, 1428), (968, 1356)]
    dwo.line(poly_out, fill=(242, 242, 246), width=6)
    assert analyze_tiktok_screen(f_w_outlined).state == "VIDEO_WHITE_BOOKMARK"
    _ok("Bắt trọn Bookmark vàng hẹp/dịch cao, tách nhãn số đếm '12.3K' sát chân icon & hỗ trợ Bookmark trắng viền rỗng")

    # 20. No-Caption / Soft-Nav-Bar Shifted @username & Bright-Bottom Distinct Videos Not Mistaken for End-of-Feed
    f_nc1 = _make_synthetic_video_frame(bookmark_color=(238, 238, 242), bg_seed=10, caption_tag="author_a")
    ImageDraw.Draw(f_nc1).rectangle([36, 1520, 700, 1740], fill=(28, 32, 45))
    ImageDraw.Draw(f_nc1).rectangle([48, 1468, 265, 1496], fill=(242, 242, 242))
    f_nc2 = _make_synthetic_video_frame(bookmark_color=(238, 238, 242), bg_seed=85, caption_tag="author_b")
    ImageDraw.Draw(f_nc2).rectangle([36, 1520, 700, 1740], fill=(35, 28, 40))
    ImageDraw.Draw(f_nc2).rectangle([48, 1466, 510, 1496], fill=(242, 242, 242))
    same_nc, _ = is_same_feed_item(
        compute_feed_signatures(f_nc1), compute_feed_signatures(f_nc2), curr_bookmark_is_white=True
    )
    assert not same_nc

    f_snow1 = _make_synthetic_video_frame(bookmark_color=(238, 238, 242), bg_seed=12)
    ImageDraw.Draw(f_snow1).rectangle([0, 1380, 900, 1800], fill=(244, 246, 248))
    f_snow2 = _make_synthetic_video_frame(bookmark_color=(238, 238, 242), bg_seed=64)
    ImageDraw.Draw(f_snow2).rectangle([0, 1380, 900, 1800], fill=(246, 245, 248))
    same_snow, _ = is_same_feed_item(
        compute_feed_signatures(f_snow1), compute_feed_signatures(f_snow2), curr_bookmark_is_white=True
    )
    assert not same_snow
    _ok("Chống báo chạm đáy giả khi lướt qua 2 video không caption (@username dịch cao) hoặc nền dưới sáng trắng")

    print(f"\n🎉 TẤT CẢ {checks_passed}/{checks_passed} BÀI SELF-TEST ĐỀU ĐẠT 100%!", flush=True)
    return 0


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------

def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="TikTok Favorites Cleaner via Clean LDPlayer 9 VM (No DB required)"
    )
    p.add_argument(
        "--ld-dir",
        default=str(DEFAULT_LDPLAYER_DIR),
        help="Đường dẫn thư mục cài LDPlayer 9 (mặc định: D:\\LDPlayer\\LDPlayer9)",
    )
    p.add_argument(
        "--vm-name",
        default=CLEAN_VM_NAME,
        help=f"Tên máy ảo độc lập (mặc định: {CLEAN_VM_NAME})",
    )
    p.add_argument("--setup-vm", action="store_true", help="Tạo & cấu hình máy ảo sạch TikTok_Clean_VN")
    p.add_argument(
        "--regenerate-identity",
        action="store_true",
        help="Sinh bộ IMEI/IMSI/MAC Samsung VN mới khi đi kèm --setup-vm",
    )
    p.add_argument(
        "--boot-vm",
        action="store_true",
        help="Khởi động máy ảo, nạp SIM/Timezone VN và mở Google Play trang TikTok",
    )
    p.add_argument(
        "--no-play-store",
        action="store_true",
        help="Khi đi kèm --boot-vm, không tự mở Google Play",
    )
    p.add_argument("--check", action="store_true", help="Kiểm tra kết nối ADB, cấu hình máy ảo & màn hình hiện tại")
    p.add_argument("--probe-one", action="store_true", help="🔍 Gỡ thử 1 bài trên màn hình TikTok hiện tại")
    p.add_argument("--run", action="store_true", help="Chạy tự động dọn toàn bộ Favorites đến khi còn 0 bài")
    p.add_argument(
        "--profile",
        choices=list(SPEED_PROFILES.keys()),
        default="adaptive",
        help="Nhịp tốc độ khi chạy --run (mặc định: adaptive)",
    )
    p.add_argument("--max-items", type=int, default=0, help="Giới hạn số bài gỡ (0 = không giới hạn)")
    p.add_argument("--self-test", action="store_true", help="Chạy bộ kiểm thử tự động toàn diện")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_tests(test_gui=True)

    has_cli_action = any((args.setup_vm, args.boot_vm, args.check, args.probe_one, args.run))
    if not has_cli_action:
        app = LDUnfavoriteApp(ldplayer_dir=Path(args.ld_dir), vm_name=args.vm_name)
        app.mainloop()
        return 0

    engine = LDPlayerUnfavoriteEngine(ldplayer_dir=Path(args.ld_dir), vm_name=args.vm_name)

    if args.setup_vm:
        res = engine.setup_clean_vm(regenerate_identity=args.regenerate_identity)
        print(json.dumps(res, indent=2, ensure_ascii=False), flush=True)

    if args.boot_vm:
        res = engine.boot_vm_and_wait(open_play_store=not args.no_play_store)
        print(json.dumps(res, indent=2, ensure_ascii=False), flush=True)

    if args.check:
        info = engine.check_environment()
        print(json.dumps(info, indent=2, ensure_ascii=False), flush=True)

    if args.probe_one:
        res = engine.probe_one()
        print(json.dumps(res, indent=2, ensure_ascii=False), flush=True)
        if not res.get("ok"):
            return 1

    if args.run:
        stop_ev = threading.Event()
        try:
            st = engine.run_all_favorites_cleanup(
                profile_key=args.profile,
                max_items=max(0, args.max_items),
                stop_event=stop_ev,
            )
            print(json.dumps(dataclasses.asdict(st), indent=2, ensure_ascii=False), flush=True)
        except KeyboardInterrupt:
            stop_ev.set()
            print("\n⏹️ Đã dừng an toàn (Ctrl+C).", flush=True)

    return 0


if __name__ == "__main__":
    sys.exit(main())
