#!/usr/bin/env python3
"""LocalAI_Strata_Studio.py — Bảng điều khiển Desktop, Quản trị RAM chuẩn OCCT & Playground cho Qwen4-35B-A3B Abliterated.

Tuân thủ chuẩn Python 3.14 Tcl/Tk 9.0 (mywork_shared.ctk_kit: sanitize_geometry, UIQueueDispatcher, bind_clean_exit)
và giao diện Dark Mode Catppuccin Mocha mượt 60fps.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys
import threading
import time
import webbrowser
from typing import Any

import customtkinter as ctk

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from qwen4_client import Qwen4Client  # noqa: E402
from ram_manager import smart_ram_boost  # noqa: E402
from strata_hub import StrataHub, load_config, save_config  # noqa: E402

try:
    from mywork_shared.ctk_kit import UIQueueDispatcher, bind_clean_exit, sanitize_geometry
except Exception:

    def sanitize_geometry(spec: str) -> str:
        return spec.replace(" ", "")

    class UIQueueDispatcher:  # type: ignore[no-redef]
        def __init__(self, root: Any, poll_ms: int = 100) -> None:
            self.root = root
            self.poll_ms = poll_ms
            self._items: list[tuple[Any, tuple[Any, ...], dict[str, Any]]] = []
            self._closed = False

        def post(self, fn: Any, *args: Any, **kwargs: Any) -> None:
            if not self._closed:
                self._items.append((fn, args, kwargs))

        def start(self) -> None:
            self._tick()

        def stop(self) -> None:
            self._closed = True

        def _tick(self) -> None:
            if self._closed:
                return
            while self._items:
                fn, a, kw = self._items.pop(0)
                try:
                    fn(*a, **kw)
                except Exception:
                    pass
            self.root.after(self.poll_ms, self._tick)

    def bind_clean_exit(root: Any, dispatcher: Any = None, exit_process: bool = False) -> None:
        def _close() -> None:
            if dispatcher:
                dispatcher.stop()
            root.destroy()

        root.protocol("WM_DELETE_WINDOW", _close)


BG_BASE = "#1e1e2e"
BG_PANEL = "#181825"
BG_CARD = "#313244"
FG_TEXT = "#cdd6f4"
FG_SUB = "#a6adc8"
ACCENT_GREEN = "#a6e3a1"
ACCENT_BLUE = "#89b4fa"
ACCENT_RED = "#f38ba8"
ACCENT_PEACH = "#fab387"
ACCENT_MAUVE = "#cba6f7"


class LocalAIStrataStudio:
    def __init__(self) -> None:
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.cfg = load_config()
        self.hub = StrataHub(self.cfg)
        self.client = Qwen4Client(auto_start=False)
        self._busy = False

        self.root = ctk.CTk()
        self.root.title("LocalAI Studio — Qwen4-35B-A3B Abliterated + OCCT RAM Manager")
        self.root.geometry(sanitize_geometry("1240x820"))
        self.root.configure(fg_color=BG_BASE)

        self.ui = UIQueueDispatcher(self.root, poll_ms=80)
        bind_clean_exit(self.root, self.ui, exit_process=False)

        self._build_layout()
        self.ui.start()
        self._start_telemetry_loop()

    def _build_layout(self) -> None:
        # 1. Thanh tiêu đề & trạng thái
        top = ctk.CTkFrame(self.root, fg_color=BG_PANEL, corner_radius=10)
        top.pack(fill="x", padx=14, pady=(10, 6))

        title_box = ctk.CTkFrame(top, fg_color="transparent")
        title_box.pack(side="left", padx=14, pady=8)
        ctk.CTkLabel(
            title_box,
            text="🚀 Qwen4-35B-A3B Abliterated — 4gbVramStrata + OCCT RAM Manager",
            font=("Segoe UI Semibold", 18),
            text_color=FG_TEXT,
        ).pack(anchor="w")
        ctk.CTkLabel(
            title_box,
            text=(
                f"API: {self.hub.base_url}/v1  |  Engine: q4_lite (--resident-experts)  |  "
                f"Motherboard: {self.hub.occt_profile.get('motherboard', 'System')}"
            ),
            font=("Consolas", 12),
            text_color=FG_SUB,
        ).pack(anchor="w")

        self.lbl_badge = ctk.CTkLabel(
            top,
            text="● ĐANG KIỂM TRA...",
            font=("Segoe UI Bold", 13),
            text_color=ACCENT_PEACH,
            fg_color=BG_CARD,
            corner_radius=8,
            padx=14,
            pady=8,
        )
        self.lbl_badge.pack(side="right", padx=14, pady=8)

        # 2. BẢNG CẢM BIẾN & QUẢN TRỊ RAM CHUẨN OCCT (3 CỘT)
        occt_box = ctk.CTkFrame(self.root, fg_color=BG_PANEL, corner_radius=10)
        occt_box.pack(fill="x", padx=14, pady=(0, 6))
        occt_box.grid_columnconfigure((0, 1, 2), weight=1)

        # Cột A: Physical RAM + Virtual Commit
        col_ram = ctk.CTkFrame(occt_box, fg_color=BG_CARD, corner_radius=8)
        col_ram.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=10)
        self.lbl_ram_title = ctk.CTkLabel(
            col_ram,
            text="🧠 PHYSICAL RAM (2×16GB DDR4-3200): -- / 31.3 GB",
            font=("Consolas", 12, "bold"),
            text_color=ACCENT_GREEN,
        )
        self.lbl_ram_title.pack(anchor="w", padx=10, pady=(8, 2))
        self.bar_ram = ctk.CTkProgressBar(col_ram, height=10, progress_color=ACCENT_GREEN)
        self.bar_ram.set(0.0)
        self.bar_ram.pack(fill="x", padx=10, pady=(0, 4))

        self.lbl_commit_title = ctk.CTkLabel(
            col_ram,
            text="💾 VIRTUAL COMMIT (RAM + Pagefile): -- / 53.2 GB",
            font=("Consolas", 11),
            text_color=ACCENT_MAUVE,
        )
        self.lbl_commit_title.pack(anchor="w", padx=10, pady=(2, 2))
        self.bar_commit = ctk.CTkProgressBar(col_ram, height=8, progress_color=ACCENT_MAUVE)
        self.bar_commit.set(0.0)
        self.bar_commit.pack(fill="x", padx=10, pady=(0, 4))

        self.lbl_expert_pin = ctk.CTkLabel(
            col_ram,
            text="⚡ Khả năng ghim Experts lên RAM: -- / 16.14 GB (--%)",
            font=("Consolas", 11),
            text_color=ACCENT_PEACH,
        )
        self.lbl_expert_pin.pack(anchor="w", padx=10, pady=(0, 8))

        # Cột B: Cảm biến GPU & Ổ cứng kiểu OCCT
        col_gpu = ctk.CTkFrame(occt_box, fg_color=BG_CARD, corner_radius=8)
        col_gpu.grid(row=0, column=1, sticky="nsew", padx=5, pady=10)
        self.lbl_gpu_title = ctk.CTkLabel(
            col_gpu,
            text="🎮 RTX 3050 Ti VRAM: -- / 4096 MiB",
            font=("Consolas", 12, "bold"),
            text_color=ACCENT_BLUE,
        )
        self.lbl_gpu_title.pack(anchor="w", padx=10, pady=(8, 2))
        self.bar_vram = ctk.CTkProgressBar(col_gpu, height=10, progress_color=ACCENT_BLUE)
        self.bar_vram.set(0.0)
        self.bar_vram.pack(fill="x", padx=10, pady=(0, 6))

        self.lbl_gpu_sensors = ctk.CTkLabel(
            col_gpu,
            text="🌡️ Nhiệt: --°C  |  ⚡ Điện: --W  |  ⏱️ Xung: -- MHz",
            font=("Consolas", 11),
            text_color=FG_TEXT,
        )
        self.lbl_gpu_sensors.pack(anchor="w", padx=10, pady=(2, 4))

        self.lbl_disks = ctk.CTkLabel(
            col_gpu,
            text="💿 NVMe Trống — C: -- GB (PLE) | D: -- GB (Strata)",
            font=("Consolas", 11),
            text_color=FG_SUB,
        )
        self.lbl_disks.pack(anchor="w", padx=10, pady=(2, 8))

        # Cột C: Top App ngốn RAM + Công cụ OCCT
        col_top = ctk.CTkFrame(occt_box, fg_color=BG_CARD, corner_radius=8)
        col_top.grid(row=0, column=2, sticky="nsew", padx=(5, 10), pady=10)
        ctk.CTkLabel(
            col_top,
            text="📊 TOP TIẾN TRÌNH NGỐN RAM (OCCT MONITOR)",
            font=("Consolas", 11, "bold"),
            text_color=FG_TEXT,
        ).pack(anchor="w", padx=10, pady=(6, 2))
        self.lbl_top_procs = ctk.CTkLabel(
            col_top,
            text="Đang quét tiến trình...",
            font=("Consolas", 11),
            text_color=FG_SUB,
            justify="left",
        )
        self.lbl_top_procs.pack(anchor="w", padx=10, pady=(0, 6))

        # 3. Cụm nút điều khiển 1-chạm (Server + Dọn RAM + OCCT)
        actions = ctk.CTkFrame(self.root, fg_color=BG_PANEL, corner_radius=10)
        actions.pack(fill="x", padx=14, pady=(0, 8))

        self.btn_start = ctk.CTkButton(
            actions,
            text="▶ BẬT SERVER STRATA",
            fg_color="#2ea043",
            hover_color="#238636",
            font=("Segoe UI Bold", 12),
            width=170,
            command=self._on_start_server,
        )
        self.btn_start.pack(side="left", padx=(10, 5), pady=8)

        self.btn_stop = ctk.CTkButton(
            actions,
            text="■ TẮT & XẢ RAM",
            fg_color="#da3633",
            hover_color="#b62324",
            font=("Segoe UI Bold", 12),
            width=145,
            command=self._on_stop_server,
        )
        self.btn_stop.pack(side="left", padx=5, pady=8)

        self.btn_boost = ctk.CTkButton(
            actions,
            text="🧹 DỌN & TỐI ƯU RAM",
            fg_color="#8839ef",
            hover_color="#7287fd",
            font=("Segoe UI Bold", 12),
            width=165,
            command=self._on_boost_ram,
        )
        self.btn_boost.pack(side="left", padx=5, pady=8)

        ctk.CTkButton(
            actions,
            text="🌐 WEB CHAT STRATA",
            fg_color="#1f6feb",
            hover_color="#1158c7",
            font=("Segoe UI Semibold", 12),
            width=160,
            command=lambda: webbrowser.open(self.hub.base_url),
        ).pack(side="left", padx=5, pady=8)

        ctk.CTkButton(
            actions,
            text="🔬 MỞ OCCT",
            fg_color=BG_CARD,
            hover_color="#45475a",
            font=("Segoe UI Semibold", 12),
            width=115,
            command=self._on_open_occt,
        ).pack(side="left", padx=5, pady=8)

        self.var_autoboost = ctk.BooleanVar(value=bool(self.cfg.get("auto_boost_ram_on_start", True)))
        ctk.CTkCheckBox(
            actions,
            text="Tự dọn RAM khi bật AI",
            variable=self.var_autoboost,
            font=("Segoe UI", 12),
            text_color=FG_TEXT,
            command=self._on_toggle_autoboost,
        ).pack(side="left", padx=10, pady=8)

        ctk.CTkButton(
            actions,
            text="📋 COPY API",
            fg_color=BG_CARD,
            hover_color="#45475a",
            font=("Segoe UI Semibold", 12),
            width=110,
            command=self._on_show_api_guide,
        ).pack(side="right", padx=(5, 10), pady=8)

        # 4. Khung Playground & Log trực tiếp
        body = ctk.CTkFrame(self.root, fg_color=BG_PANEL, corner_radius=10)
        body.pack(fill="both", expand=True, padx=14, pady=(0, 10))

        preset_bar = ctk.CTkFrame(body, fg_color="transparent")
        preset_bar.pack(fill="x", padx=12, pady=(8, 4))
        ctk.CTkLabel(preset_bar, text="Chế độ vận dụng:", font=("Segoe UI Semibold", 13), text_color=FG_TEXT).pack(
            side="left", padx=(0, 8)
        )

        self._preset_map: dict[str, str] = {}
        labels: list[str] = []
        for k, v in self.cfg.get("presets", {}).items():
            lbl = str(v.get("label") or k)
            self._preset_map[lbl] = k
            labels.append(lbl)

        self.cmb_preset = ctk.CTkOptionMenu(preset_bar, values=labels, width=420, font=("Segoe UI", 13))
        if labels:
            self.cmb_preset.set(labels[-1])
        self.cmb_preset.pack(side="left", padx=4)

        ctk.CTkButton(
            preset_bar,
            text="💬 Terminal Chat",
            fg_color=BG_CARD,
            hover_color="#45475a",
            font=("Segoe UI", 12),
            width=130,
            height=28,
            command=self._on_open_terminal_chat,
        ).pack(side="right", padx=4)

        self.lbl_speed = ctk.CTkLabel(preset_bar, text="", font=("Consolas", 12), text_color=ACCENT_PEACH)
        self.lbl_speed.pack(side="right", padx=10)

        self.txt_output = ctk.CTkTextbox(
            body,
            font=("Consolas", 13),
            fg_color="#11111b",
            text_color=FG_TEXT,
            wrap="word",
            corner_radius=8,
        )
        self.txt_output.pack(fill="both", expand=True, padx=12, pady=6)
        self.txt_output.insert(
            "end",
            "Sẵn sàng! Đã tích hợp Bộ Quản Trị RAM chuẩn OCCT (dời về LocalAI\\OCCT\\OCCT.exe) + chế độ `--resident-experts`.\n"
            "• Nhấn [🧹 DỌN & TỐI ƯU RAM] để thu hồi RAM nền bất cứ lúc nào (bảo vệ tuyệt đối tiến trình AI).\n"
            "• Nhấn [▶ BẬT SERVER STRATA] để tự động dọn RAM và ghim tối đa Qwen4-35B-A3B Abliterated lên RAM 32GB + RTX 3050 Ti.\n\n",
        )

        inp_frame = ctk.CTkFrame(body, fg_color="transparent")
        inp_frame.pack(fill="x", padx=12, pady=(4, 10))

        self.ent_prompt = ctk.CTkEntry(
            inp_frame,
            placeholder_text="Nhập câu hỏi, đoạn code, hoặc kịch bản không giới hạn cần Qwen4-35B-A3B xử lý...",
            font=("Segoe UI", 13),
            height=38,
        )
        self.ent_prompt.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.ent_prompt.bind("<Return>", lambda _e: self._on_send_prompt())

        self.btn_send = ctk.CTkButton(
            inp_frame,
            text="GỬI TỚI QWEN4 ↵",
            font=("Segoe UI Bold", 13),
            height=38,
            width=160,
            command=self._on_send_prompt,
        )
        self.btn_send.pack(side="right")

    def _append_log(self, text: str) -> None:
        self.txt_output.insert("end", text)
        self.txt_output.see("end")

    def _on_toggle_autoboost(self) -> None:
        self.cfg["auto_boost_ram_on_start"] = bool(self.var_autoboost.get())
        save_config(self.cfg)

    def _start_telemetry_loop(self) -> None:
        interval = max(2.0, float(self.hub.occt_profile.get("poll_interval_sec", 2)))

        def _worker() -> None:
            tick = 0
            cached_top: list[dict[str, Any]] = []
            while True:
                try:
                    want_top = (tick % 2 == 0) or not cached_top
                    st = self.hub.server_status(include_top_procs=want_top)
                    if want_top:
                        cached_top = st.get("top_processes", [])
                    else:
                        st["top_processes"] = cached_top
                    self.ui.post(self._apply_telemetry, st)
                    tick += 1
                except Exception:
                    pass
                time.sleep(interval)

        threading.Thread(target=_worker, daemon=True).start()

    def _apply_telemetry(self, st: dict[str, Any]) -> None:
        gpu = st["gpu"]
        ram = st["ram"]
        disks = st["disks"]
        inst = st["install"]
        top_procs = st.get("top_processes") or []

        # RAM & Commit
        ram_pct = max(0.0, min(1.0, float(ram.get("percent", 0.0)) / 100.0))
        self.bar_ram.set(ram_pct)
        ram_color = ACCENT_RED if ram.get("health_state") == "CRITICAL" else (ACCENT_PEACH if ram_pct >= 0.8 else ACCENT_GREEN)
        self.bar_ram.configure(progress_color=ram_color)
        self.lbl_ram_title.configure(
            text=(
                f"🧠 RAM: {ram.get('used_gb', 0):.1f}/{ram.get('total_gb', 0):.1f} GB "
                f"(Trống {ram.get('free_gb', 0):.1f} GB · Cache {ram.get('system_cache_gb', 0):.1f} GB)"
            ),
            text_color=ram_color,
        )

        com_pct = max(0.0, min(1.0, float(ram.get("commit_percent", 0.0)) / 100.0))
        self.bar_commit.set(com_pct)
        self.lbl_commit_title.configure(
            text=(
                f"💾 Commit: {ram.get('commit_used_gb', 0):.1f}/{ram.get('commit_limit_gb', 0):.1f} GB "
                f"(Còn trống {ram.get('commit_free_gb', 0):.1f} GB)"
            )
        )
        if st["online"] and st["loaded"]:
            self.lbl_expert_pin.configure(text="⚡ Chế độ `--resident-experts` đang hoạt động (Ghim RAM + OS Cache)")
        else:
            self.lbl_expert_pin.configure(
                text=(
                    f"⚡ Sẵn sàng ghim: ~{ram.get('estimated_expert_pin_gb', 0):.1f} / "
                    f"{ram.get('expert_arena_total_gb', 16.14):.2f} GB Experts ({ram.get('expert_pin_percent', 0):.0f}%)"
                )
            )

        # GPU Sensors
        vram_pct = max(0.0, min(1.0, float(gpu.get("used_mib", 0)) / max(1.0, float(gpu.get("total_mib", 4096)))))
        self.bar_vram.set(vram_pct)
        self.lbl_gpu_title.configure(
            text=f"🎮 RTX 3050 Ti VRAM: {gpu.get('used_mib', 0)} / {gpu.get('total_mib', 4096)} MiB (Load {gpu.get('gpu_util', 0)}%)"
        )
        temp_color = ACCENT_RED if gpu.get("temp_warning") else FG_TEXT
        self.lbl_gpu_sensors.configure(
            text=(
                f"🌡️ {gpu.get('temp_c', 0)}°C  |  ⚡ {gpu.get('power_w', 0):.1f}/{gpu.get('power_limit_w', 60):.0f}W  |  "
                f"⏱️ Core {gpu.get('clock_core_mhz', 0)} MHz"
            ),
            text_color=temp_color,
        )
        self.lbl_disks.configure(text=f"💿 NVMe Trống — C: {disks.get('C', 0):.1f} GB (PLE) | D: {disks.get('D', 0):.1f} GB (Strata)")

        if top_procs:
            lines = []
            for p in top_procs[:4]:
                cnt = f"({p['instances']})" if p["instances"] > 1 else ""
                lines.append(f"• {p['name'][:18]}{cnt}: {p['ram_mb']:.0f} MB RAM")
            self.lbl_top_procs.configure(text="\n".join(lines))

        if st["online"] and st["loaded"]:
            self.lbl_badge.configure(text="● ĐANG CHẠY (READY)", text_color=ACCENT_GREEN)
        elif st["online"]:
            self.lbl_badge.configure(text="◐ ĐANG NẠP MODEL...", text_color=ACCENT_PEACH)
        elif not inst["all_ready"]:
            self.lbl_badge.configure(text="○ CHƯA ĐỦ FILE MODEL", text_color=ACCENT_PEACH)
        else:
            self.lbl_badge.configure(text="○ ĐÃ TẮT (RAM/VRAM RẢNH)", text_color=FG_SUB)

    def _on_boost_ram(self) -> None:
        self._append_log("\n[OCCT RAM Manager] Đang thu hồi Working Set các tiến trình nền nhàn rỗi...\n")

        def _work() -> None:
            res = smart_ram_boost()
            msg = (
                f"[Hoàn tất Dọn RAM] Đã tối ưu {res['trimmed_processes']} tiến trình — "
                f"RAM trống tăng từ {res['before_free_gb']:.2f} GB -> {res['after_free_gb']:.2f} GB "
                f"(+{res['freed_mb']:.0f} MB)! Sẵn sàng ghim ~{res['estimated_expert_pin_gb']:.2f} GB Experts.\n"
            )
            self.ui.post(self._append_log, msg)

        threading.Thread(target=_work, daemon=True).start()

    def _on_open_occt(self) -> None:
        res = self.hub.open_occt_app()
        if res.get("ok"):
            self._append_log(f"\n[OCCT] Đã mở công cụ kiểm tra phần cứng tại: {res['exe']}\n")
        else:
            self._append_log(f"\n[Lỗi OCCT] {res.get('error')}\n")

    def _on_start_server(self) -> None:
        if self._busy:
            return
        self._busy = True
        auto_b = bool(self.var_autoboost.get())
        self._append_log(
            f"\n[Hệ thống] Đang khởi động 4gbVramStrata (Tự dọn RAM trước khi nạp: {'BẬT' if auto_b else 'TẮT'})...\n"
        )

        def _work() -> None:
            res = self.hub.start_server(wait_ready=True, boost_ram_first=auto_b)

            def _done() -> None:
                self._busy = False
                rb = res.get("ram_boost")
                if rb and rb.get("ok"):
                    self._append_log(
                        f"[OCCT RAM Boost] Đã giải phóng +{rb['freed_mb']:.0f} MB RAM "
                        f"(RAM trống đạt {rb['after_free_gb']:.2f} GB trước khi nạp AI).\n"
                    )
                if res.get("ok"):
                    self._append_log(f"[Thành công] Server Qwen4-35B-A3B Abliterated đã sẵn sàng tại {self.hub.base_url}!\n")
                else:
                    self._append_log(f"[Lỗi] {res.get('error')}\n")

            self.ui.post(_done)

        threading.Thread(target=_work, daemon=True).start()

    def _on_stop_server(self) -> None:
        self._append_log("\n[Hệ thống] Đang dừng server và xả toàn bộ RAM + VRAM...\n")

        def _work() -> None:
            self.hub.stop_server()
            self.ui.post(lambda: self._append_log("[Thành công] Đã tắt Strata và giải phóng toàn bộ RAM/VRAM.\n"))

        threading.Thread(target=_work, daemon=True).start()

    def _on_open_terminal_chat(self) -> None:
        cmd = f'start "Qwen4 Strata Chat" cmd /k "chcp 65001 >nul && python -X utf8 \"{HERE / "qwen4_client.py"}\" --interactive --preset uncensored_creative"'
        subprocess.Popen(cmd, shell=True)

    def _on_show_api_guide(self) -> None:
        snippet = (
            "\n=== CẤU HÌNH TÍCH HỢP QWEN4-35B-A3B ABLITERATED (4gbVramStrata) ===\n"
            f"1. OpenAI-Compatible Endpoint (VS Code Continue / Cline / OpenCode / SillyTavern):\n"
            f"   • Base URL : {self.hub.base_url}/v1\n"
            f"   • API Key  : local-strata\n"
            f"   • Model ID : {self.cfg['model_id']}\n\n"
            f"2. Anthropic-Compatible Endpoint (Claude Code / Anthropic SDK):\n"
            f"   • ANTHROPIC_BASE_URL={self.hub.base_url}\n"
            f"   • ANTHROPIC_API_KEY=local-strata\n\n"
            f"3. Gọi trực tiếp từ code Python:\n"
            f"   import sys; sys.path.append(r\"{HERE}\")\n"
            f"   from qwen4_client import ask_qwen4\n"
            f"   print(ask_qwen4(\"Viết nội dung...\", preset=\"uncensored_creative\"))\n\n"
        )
        self.root.clipboard_clear()
        self.root.clipboard_append(f"{self.hub.base_url}/v1")
        self._append_log(snippet + "[Đã copy Base URL vào Clipboard!]\n")

    def _on_send_prompt(self) -> None:
        prompt = self.ent_prompt.get().strip()
        if not prompt or self._busy:
            return
        self.ent_prompt.delete(0, "end")
        preset_key = self._preset_map.get(self.cmb_preset.get(), "fast_chat")
        self._busy = True
        self._append_log(
            f"\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n🧑 Bạn ({preset_key}): {prompt}\n🤖 Qwen4: "
        )

        def _work() -> None:
            t0 = time.perf_counter()
            chunks = 0
            in_think = False
            try:
                client = Qwen4Client(auto_start=True)
                for piece in client.stream_chat([{"role": "user", "content": prompt}], preset=preset_key):
                    if piece["kind"] == "reasoning":
                        if not in_think:
                            self.ui.post(self._append_log, "\n[Đang suy luận...] ")
                            in_think = True
                        self.ui.post(self._append_log, piece["text"])
                    else:
                        if in_think:
                            self.ui.post(self._append_log, "\n\n[Kết quả]\n")
                            in_think = False
                        self.ui.post(self._append_log, piece["text"])
                        chunks += 1
                dt = max(0.01, time.perf_counter() - t0)
                self.ui.post(self._append_log, "\n")
                self.ui.post(lambda: self.lbl_speed.configure(text=f"Hoàn tất: {dt:.1f}s (~{chunks / dt:.1f} tok/s)"))
            except Exception as exc:
                self.ui.post(self._append_log, f"\n[Lỗi gọi AI] {exc}\n")
            finally:
                self.ui.post(self._clear_busy)

        threading.Thread(target=_work, daemon=True).start()

    def _clear_busy(self) -> None:
        self._busy = False

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    LocalAIStrataStudio().run()
