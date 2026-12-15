# -*- coding: utf-8 -*-
"""tools/dialogue_daily.py — một lượt tự động cho hội thoại tiếng Nhật.

Thứ tự:
  1. Sinh lại hội thoại còn thiếu (dừng sạch khi API hết quota — mã 2).
  2. Sinh audio từng lượt (Nhật + Việt) cho ngày đã có hội thoại mới, 3 luồng.
  3. Ghi log tổng kết; nếu đủ >= 1.200 ngày thì tạo cờ hoàn tất.

Dùng cho automation 00:10 hằng ngày; chạy tay cũng được.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
sys.path.insert(0, os.path.join(BASE, "tools"))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import proc_lock  # noqa: E402

LOGS = os.path.join(BASE, "data", "logs")
LANG = "tiếng_nhật"
TARGET_DONE = 1200
FLAG = os.path.join(LOGS, "dialogue_ja_done.flag")


def log(m: str) -> None:
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {m}", flush=True)


def count_new() -> int:
    try:
        from ai import course_db
        c = course_db.get_course(LANG, persist=False) or {}
        n = 0
        for les in c.get("days") or []:
            if any(t.get("turn_type") for d in (les.get("dialogue") or [])
                   for t in (d.get("turns") or [])):
                n += 1
        return n
    except Exception:
        return 0


def run(args: list[str], label: str) -> int:
    log(f"▶ {label}")
    p = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=BASE)
    log(f"◀ {label}: mã {p.returncode}")
    return p.returncode


def main() -> int:
    if not proc_lock.acquire("dialogue_daily"):
        log("⏸ đã có dialogue_daily chạy — thoát")
        return 0
    try:
        if os.path.isfile(FLAG):
            log("✓ đã đủ ngưỡng trước đó — chỉ chạy audio còn thiếu")
            run(["tools/dialogue_audio_turns.py", "--lang", LANG,
                 "--only-new", "--workers", "3"], "audio")
            return 0

        n0 = count_new()
        log(f"bắt đầu: {n0} ngày hội thoại kiểu mới")
        rc = run(["tools/regen_dialogues.py", "--lang", LANG, "--scope", "offline"],
                 "sinh hội thoại")
        run(["tools/dialogue_audio_turns.py", "--lang", LANG,
             "--only-new", "--workers", "3"], "audio")
        n1 = count_new()
        log(f"kết thúc: {n1} ngày (+{n1 - n0}) · regen mã {rc}")
        if n1 >= TARGET_DONE:
            with open(FLAG, "w", encoding="utf-8") as f:
                f.write(f"done {datetime.now():%Y-%m-%d %H:%M:%S} · {n1} ngày\n")
            log(f"🎉 đạt ngưỡng {TARGET_DONE} — tạo cờ {os.path.basename(FLAG)}")
        if rc == 2:
            log("⛔ API hết quota — đã dừng sạch, hẹn lượt sau")
        return 0
    finally:
        proc_lock.release("dialogue_daily")


if __name__ == "__main__":
    sys.exit(main())
