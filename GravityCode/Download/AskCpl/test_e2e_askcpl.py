"""Live end-to-end GUI + Gemini API smoke test (requires ASKCPL_LIVE_TEST=1)."""

from __future__ import annotations

import os
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def get_active_api_keys():
    from settings import load_settings

    state = load_settings()
    keys = state.get("gemini", {}).get("api_keys", [])
    return [k for k in keys if k.get("status") == "active"]


def run_live_e2e_askcpl():
    import tkinter as tk
    from AskCpl import AskCplApp
    from auto_ai_worker import run_auto_ai

    out_dir = str(BASE_DIR / "test_output")
    os.makedirs(out_dir, exist_ok=True)

    print("=== KHỞI TẠO ASK CPL ENGINE ===")
    root = tk.Tk()
    root.withdraw()
    app = AskCplApp(root)

    def mock_log(msg):
        print(f"[Engine] {msg}")

    app.roadmap_gen_log = mock_log
    app.ai_roadmap_domain_var.set("Sango Heros 7")
    app.ai_roadmap_time_var.set("30 phút")
    app.ai_roadmap_days_var.set("2")
    app.ai_roadmap_save_var.set(out_dir)
    app.ai_roadmap_expand_mode.set("ai")

    context_text = (
        "Bản yêu cầu đã chuẩn hóa:\n"
        "1. Tổng quan & cơ chế cốt lõi\n"
        "2. Tướng lĩnh & chỉ số\n"
    )
    app.ai_roadmap_context_text.delete("1.0", tk.END)
    app.ai_roadmap_context_text.insert(tk.END, context_text)

    snapshot = app._roadmap_snapshot()
    try:
        app._roadmap_v5_step1(snapshot)
        snapshot = app._show_saved_plan_and_snapshot(snapshot, prefer_reviewed=False)
        app._roadmap_v5_step2(snapshot)
        snapshot = app._show_saved_plan_and_snapshot(snapshot, prefer_reviewed=True)
        app._roadmap_v5_step3(snapshot)
    finally:
        root.destroy()

    artifacts = app._roadmap_artifacts(snapshot)
    roadmap_path = artifacts["final"]
    if not os.path.exists(roadmap_path):
        print("Không tìm thấy file roadmap, quá trình tạo roadmap thất bại.")
        return

    api_keys = get_active_api_keys()
    if not api_keys:
        print("Không tìm thấy API Key nào đang active.")
        return

    run_auto_ai(
        api_keys_list=api_keys,
        roadmap_path=roadmap_path,
        doc_dir=out_dir,
        out_dir=out_dir,
        log_callback=lambda msg: print(f"[AutoAI] {msg}"),
        force=True,
        enable_followup=False,
        max_followup=0,
        start_day=1,
        adaptive_mode=False,
        generate_visuals=False,
    )


@unittest.skipUnless(
    os.environ.get("ASKCPL_LIVE_TEST") == "1",
    "Live E2E GUI + Gemini API test skipped by default (set ASKCPL_LIVE_TEST=1 to run).",
)
class TestLiveE2EAskCpl(unittest.TestCase):
    def test_e2e_askcpl(self):
        run_live_e2e_askcpl()


if __name__ == "__main__":
    if os.environ.get("ASKCPL_LIVE_TEST") == "1":
        run_live_e2e_askcpl()
    else:
        print("Skipped live E2E test. Set ASKCPL_LIVE_TEST=1 to execute.")
