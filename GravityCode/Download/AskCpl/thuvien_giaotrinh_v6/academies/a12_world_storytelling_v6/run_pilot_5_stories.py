"""5-Story Literary Book Edition V2 Pilot Runner for Academy #15 (`a12_world_storytelling_v6`).

Generates 5 iconic stories into `<academy>/dldata_book/` (leaving `<academy>/dldata/`
untouched as v1 backup) so the user can compare the new Book Mode & prose quality:
  1. Nhị Đào Sát Tam Sĩ
  2. Kê Minh Cẩu Đạo
  3. Ba Cái Sàng Của Socrates
  4. Cô Bé Quàng Khăn Đỏ
  5. Trạng Quỳnh Dâng Món 'Mầm Đá'

Usage:
    python -B -X utf8 thuvien_giaotrinh_v6/academies/a12_world_storytelling_v6/run_pilot_5_stories.py [--mode auto|web_addon|gemini_api]
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASKCPL_ROOT = HERE.parents[2]
if str(ASKCPL_ROOT) not in sys.path:
    sys.path.insert(0, str(ASKCPL_ROOT))

import auto_ai_worker as aaw
from curriculum_schema import flatten_days, load_curriculum
from offline_exporter import export_offline_studio
from settings import load_settings
from web_ai_bridge import AskCplBridge, TOKEN_HEADER

TARGET_STORY_PATTERNS: list[tuple[str, tuple[str, ...]]] = [
    ("Nhị Đào Sát Tam Sĩ", ("nhị đào sát tam sĩ",)),
    ("Kê Minh Cẩu Đạo", ("kê minh cẩu đạo",)),
    ("Ba Cái Sàng Của Socrates", ("ba cái sàng",)),
    ("Cô Bé Quàng Khăn Đỏ", ("cô bé quàng khăn đỏ",)),
    ("Trạng Quỳnh Dâng Món Mầm Đá", ("mầm đá",)),
]


def find_unified_v6_path() -> Path:
    cands = sorted((HERE / "output").glob("world_storytelling_complete_*d.v6.json"))
    if not cands:
        raise FileNotFoundError(f"Missing world_storytelling_complete_*d.v6.json in {HERE / 'output'}")
    return cands[-1]


def find_pilot_day_specs(v6_path: Path) -> list[dict]:
    cur = load_curriculum(v6_path)
    days = flatten_days(cur)
    picked: list[dict] = []
    seen_days: set[int] = set()
    for label, keywords in TARGET_STORY_PATTERNS:
        match = next(
            (
                d for d in days
                if any(kw in str(d.get("title") or "").casefold() for kw in keywords)
                and int(d["day"]) not in seen_days
            ),
            None,
        )
        if match is not None:
            seen_days.add(int(match["day"]))
            picked.append(match)
        else:
            print(f"[WARN] Could not find story matching '{label}' in {v6_path.name}")
    return picked


def check_live_bridge_workers(port: int = 5688, token: str = "") -> list[str]:
    try:
        headers = {TOKEN_HEADER: token} if token else {}
        req = urllib.request.Request(f"http://127.0.0.1:{port}/api/bridge/status", headers=headers)
        with urllib.request.urlopen(req, timeout=1.8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        workers = data.get("workers") or []
        return [str(w.get("platform") or w) for w in workers]
    except Exception:
        return []


def run_pilot(mode: str = "auto") -> int:
    v6_path = find_unified_v6_path()
    out_dir = HERE / "dldata_book"
    out_dir.mkdir(parents=True, exist_ok=True)
    targets = find_pilot_day_specs(v6_path)
    if not targets:
        print("No target pilot stories found.")
        return 1

    print(f"=== 5-Story Literary Pilot ({v6_path.name} -> {out_dir}) ===")
    for d in targets:
        print(f"  - Day {d['day']:3d}: {d['title']}")

    st = load_settings().get("gemini", {})
    tok = str(st.get("bridge_token") or "")
    plats = [p.strip().lower() for p in str(st.get("run_platforms", "gemini,deepseek,grok")).split(",") if p.strip()]
    api_keys = st.get("api_keys", [])

    bridge = None
    chosen_mode = mode
    api_keys_for_run = api_keys
    if chosen_mode == "auto":
        live_workers = check_live_bridge_workers(5688, tok)
        if live_workers:
            chosen_mode = "web_addon"
            print(f"Live Bridge :5688 detected with workers: {live_workers}")
        else:
            # Start an in-process bridge only if user has workers ready, else fall back to gemini_api (capped to 2 active keys so it fails fast if quota is exhausted)
            active_keys = [k for k in api_keys if k.get("status") in ("active", "Chưa kiểm tra trạng thái")]
            if active_keys:
                chosen_mode = "gemini_api"
                api_keys_for_run = active_keys[:2]
                print(f"Bridge :5688 offline; trying Gemini API ({len(api_keys_for_run)}/{len(active_keys)} candidate keys)...")
            else:
                print("Bridge :5688 offline and no active Gemini API key available.")
                export_offline_studio(out_dir, curriculum=load_curriculum(v6_path))
                return 2

    if chosen_mode in ("web_addon", "hybrid"):
        try:
            bridge = AskCplBridge(port=5688, token=tok or None)
            bridge.start()
        except OSError:
            print("Bridge :5688 is held by open AskCpl.py window; please click run inside AskCpl or close AskCpl first.")
            export_offline_studio(out_dir, curriculum=load_curriculum(v6_path))
            return 2

    processed_total = 0
    try:
        for d in targets:
            dn = int(d["day"])
            print(f"\n>>> Generating Pilot Story Day {dn}: {d['title']} <<<")
            res = aaw.run_unified_course_builder(
                str(v6_path),
                str(out_dir),
                print,
                transport_mode=chosen_mode,
                preferred_platforms=plats or ["gemini", "grok"],
                api_keys_list=api_keys_for_run,
                bridge=bridge,
                bridge_port=5688,
                bridge_token=tok or None,
                start_day=dn,
                end_day=dn,
                force=False,
                enable_visuals=True,
                enable_wikimedia=True,
                keep_awake=False,
                worker_offline_wait_sec=10.0,
            )
            processed_total += int(res.get("processed") or 0)
            if res.get("paused_due_to_offline") or res.get("failed_days"):
                print(f"Stopped cleanly on Day {dn} (offline/failed). Refreshing Offline Studio...")
                break
    finally:
        if bridge is not None:
            try:
                bridge.stop()
            except Exception:
                pass

    export_offline_studio(out_dir, curriculum=load_curriculum(v6_path))
    print(f"\nPilot finished: {processed_total}/5 stories generated -> {out_dir / 'index.html'}")
    return 0 if processed_total > 0 else 2


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Run 5-Story Literary Book V2 Pilot into dldata_book")
    ap.add_argument("--mode", default="auto", choices=["auto", "web_addon", "gemini_api", "hybrid"])
    args = ap.parse_args()
    raise SystemExit(run_pilot(args.mode))
