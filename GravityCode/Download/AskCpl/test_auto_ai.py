"""Live manual integration test for auto_ai_worker (requires ASKCPL_LIVE_TEST=1)."""

from __future__ import annotations

import base64
import json
import os
import unittest
import urllib.parse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def get_active_api_keys():
    from settings import load_settings

    state = load_settings()
    keys = state.get("gemini", {}).get("api_keys", [])
    return [k for k in keys if k.get("status") == "active"]


def logger(msg):
    print(msg)


def run_live_auto_ai_smoke():
    from auto_ai_worker import run_auto_ai

    api_keys = get_active_api_keys()
    if not api_keys:
        print("Không tìm thấy API Key nào đang active.")
        return

    roadmap_path = str(BASE_DIR / "test_roadmap.md")
    doc_dir = str(BASE_DIR / "docs")
    out_dir = str(BASE_DIR / "test_output")

    os.makedirs(doc_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    session_file = os.path.join(out_dir, "session.json")
    if os.path.exists(session_file):
        os.remove(session_file)

    print("=== BẮT ĐẦU CHẠY AUTO AI WORKER ===")
    run_auto_ai(
        api_keys_list=api_keys,
        roadmap_path=roadmap_path,
        doc_dir=doc_dir,
        out_dir=out_dir,
        log_callback=logger,
        force=True,
        enable_followup=False,
        max_followup=0,
        start_day=1,
        adaptive_mode=False,
        generate_visuals=False,
    )

    if os.path.exists(session_file):
        print("\n=== KẾT QUẢ ĐÃ LƯU VÀO SESSION.JSON ===")
        with open(session_file, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if content.startswith('"') and content.endswith('"'):
                decoded_bytes = base64.b64decode(content[1:-1])
                json_str = urllib.parse.unquote(decoded_bytes.decode("latin-1"))
                data = json.loads(json_str)
                print(json.dumps(data, ensure_ascii=False, indent=2))
            else:
                print(content)


@unittest.skipUnless(
    os.environ.get("ASKCPL_LIVE_TEST") == "1",
    "Live Gemini API test skipped by default (set ASKCPL_LIVE_TEST=1 to run).",
)
class TestLiveAutoAI(unittest.TestCase):
    def test_run_ai(self):
        run_live_auto_ai_smoke()


if __name__ == "__main__":
    if os.environ.get("ASKCPL_LIVE_TEST") == "1":
        run_live_auto_ai_smoke()
    else:
        print("Skipped live API test. Set ASKCPL_LIVE_TEST=1 to execute.")
