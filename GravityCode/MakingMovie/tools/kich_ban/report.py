#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Báo cáo tổng hợp bộ file kịch bản YAML (docs/KICH_BAN_QUY_TRINH.md — Bước 5).

In bảng: scene_id | tier | giây | shot | thoại | coverage | rubric | lỗi | cảnh báo
kèm dòng tổng (tổng thời lượng, phân bố tier, trung bình coverage/rubric).

Sử dụng:
  python -X utf8 tools/kich_ban/report.py docs/kich_ban/
  python -X utf8 tools/kich_ban/report.py --strict docs/kich_ban/    # exit 1 nếu còn ERROR
  python -X utf8 tools/kich_ban/report.py --json docs/kich_ban/

Exit: 0 = đạt (hoặc không bật --strict), 1 = còn lỗi khi bật --strict, 2 = lỗi đọc file.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

sys.path.insert(0, str(Path(__file__).resolve().parent))

from validate_script import _load_scene, collect_files, validate_scene  # noqa: E402


def build_report(
    files: list[Path],
    *,
    allow_narration: bool = False,
    min_coverage: float = 0.95,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    parse_failed: list[str] = []
    for f in files:
        scene, err = _load_scene(f)
        if scene is None:
            parse_failed.append(f"{f.name}: {err}")
            continue
        r = validate_scene(
            scene, allow_narration=allow_narration, min_coverage=min_coverage
        )
        st = r["stats"]
        rows.append(
            {
                "file": f.name,
                "scene_id": r["scene_id"],
                "tier": str(getattr(scene, "scene_tier", "") or ""),
                "target_duration_sec": st.get("target_duration_sec", 0.0),
                "shot_duration_sec": st.get("shot_duration_sec", 0.0),
                "shots": st.get("shots", 0),
                "dialogue_shots": st.get("dialogue_shots", 0),
                "coverage": st.get("coverage", 1.0),
                "rubric_score": st.get("rubric_score", 100),
                "errors": len(r["errors"]),
                "warnings": len(r["warnings"]),
                "error_list": r["errors"][:5],
            }
        )

    tiers: dict[str, int] = {}
    for row in rows:
        tiers[row["tier"]] = tiers.get(row["tier"], 0) + 1
    n = len(rows)
    cov_values = [row["coverage"] for row in rows if row["dialogue_shots"] > 0]
    return {
        "scenes": n,
        "parse_failed": parse_failed,
        "total_target_duration_sec": round(
            sum(float(row["target_duration_sec"]) for row in rows), 1
        ),
        "total_shots": sum(int(row["shots"]) for row in rows),
        "total_dialogue_shots": sum(int(row["dialogue_shots"]) for row in rows),
        "tier_distribution": dict(sorted(tiers.items())),
        "avg_coverage": round(sum(cov_values) / len(cov_values), 4) if cov_values else 1.0,
        "avg_rubric_score": round(
            sum(int(row["rubric_score"]) for row in rows) / n, 1
        )
        if n
        else 100,
        "total_errors": sum(int(row["errors"]) for row in rows)
        + len(parse_failed),
        "total_warnings": sum(int(row["warnings"]) for row in rows),
        "rows": rows,
    }


def _print_table(rep: dict[str, Any]) -> None:
    header = (
        f"{'scene_id':<12} {'tier':<8} {'giây':>6} {'shot':>5} "
        f"{'thoại':>6} {'cover':>7} {'rubric':>7} {'lỗi':>5} {'báo':>5}"
    )
    print(header)
    print("-" * len(header))
    for row in rep["rows"]:
        print(
            f"{row['scene_id']:<12} {row['tier']:<8} "
            f"{float(row['target_duration_sec']):>6.1f} {int(row['shots']):>5} "
            f"{int(row['dialogue_shots']):>6} {float(row['coverage']):>6.0%} "
            f"{int(row['rubric_score']):>6} {int(row['errors']):>5} "
            f"{int(row['warnings']):>5}"
        )
        for e in row["error_list"]:
            print(f"{'':<12} └─ ERROR: {e}")
    print("-" * len(header))
    print(
        f"TỔNG: {rep['scenes']} cảnh | {rep['total_target_duration_sec']} giây | "
        f"{rep['total_shots']} shot ({rep['total_dialogue_shots']} thoại) | "
        f"tier {rep['tier_distribution']}"
    )
    print(
        f"Trung bình: coverage {rep['avg_coverage']:.0%} | rubric "
        f"{rep['avg_rubric_score']}/100 | lỗi {rep['total_errors']} | "
        f"cảnh báo {rep['total_warnings']}"
    )
    for pf in rep["parse_failed"]:
        print(f"  PARSE FAIL: {pf}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="report.py",
        description="Báo cáo tổng hợp bộ file kịch bản YAML.",
    )
    p.add_argument("paths", nargs="+", help="file .yaml, thư mục, hoặc glob")
    p.add_argument("--json", action="store_true", help="in JSON")
    p.add_argument(
        "--strict",
        action="store_true",
        help="exit 1 khi còn ERROR (dùng cho Master Script Lock, Bước 6)",
    )
    p.add_argument("--allow-narration", action="store_true")
    p.add_argument("--min-coverage", type=float, default=0.95)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        files = collect_files(args.paths)
    except FileNotFoundError as exc:
        print(f"LỖ: {exc}", file=sys.stderr)
        return 2
    if not files:
        print("Không có file .yaml nào.", file=sys.stderr)
        return 2

    rep = build_report(
        files,
        allow_narration=args.allow_narration,
        min_coverage=args.min_coverage,
    )
    if args.json:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        _print_table(rep)

    if rep["parse_failed"]:
        return 2
    if args.strict and rep["total_errors"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
