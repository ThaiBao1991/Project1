#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Tạo file YAML 1 cảnh cho quy trình kịch bản (docs/KICH_BAN_QUY_TRINH.md — Bước 3).

Hai chế độ:
  1. Tạo mới từ template:
       python -X utf8 tools/kich_ban/gen_scene_yaml.py --new sc_07 --out docs/kich_ban/
  2. Export cảnh có sẵn từ storyboard.json:
       python -X utf8 tools/kich_ban/gen_scene_yaml.py --from-storyboard <storyboard.json> \\
           [--scene sc_03 ...] --out docs/kich_ban/

Exit code: 0 = thành công, 1 = lỗi nghiệp vụ, 2 = lỗi tham số/cú pháp.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import yaml  # noqa: E402

DEFAULT_TEMPLATE = ROOT / "docs" / "kich_ban" / "TEMPLATE_sc_XX.yaml"
DEFAULT_OUT = ROOT / "docs" / "kich_ban"


def _scene_index_of(scene_id: str) -> int:
    m = re.search(r"(\d+)$", str(scene_id or ""))
    return int(m.group(1)) if m else 1


def create_from_template(
    scene_id: str,
    *,
    template_path: Path = DEFAULT_TEMPLATE,
    out_dir: Path = DEFAULT_OUT,
    overwrite: bool = False,
) -> Path:
    """Sao template → file cảnh mới, tự điền scene_id / scene_index."""
    if not template_path.is_file():
        raise FileNotFoundError(f"Template không tồn tại: {template_path}")
    data = yaml.safe_load(template_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Template không phải YAML mapping: {template_path}")
    data["scene_id"] = str(scene_id)
    data["scene_index"] = _scene_index_of(scene_id)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{scene_id}.yaml"
    if out.exists() and not overwrite:
        raise FileExistsError(f"File đã tồn tại (dùng --overwrite để ghi đè): {out}")
    header = (
        f"# Cảnh {scene_id} — sinh từ {template_path.name}. "
        f"Viết tay rồi chạy validate_script.py (xem docs/KICH_BAN_QUY_TRINH.md)\n"
    )
    body = yaml.safe_dump(data, allow_unicode=True, sort_keys=False)
    out.write_text(header + body, encoding="utf-8")
    return out


def export_from_storyboard(
    storyboard_path: Path,
    *,
    out_dir: Path = DEFAULT_OUT,
    scene_ids: list[str] | None = None,
    overwrite: bool = False,
) -> list[Path]:
    """Export cảnh từ storyboard.json (EpisodePlan) ra file YAML riêng từng cảnh."""
    from making_movie.story_engine import load_storyboard

    storyboard_path = Path(storyboard_path)
    if not storyboard_path.is_file():
        raise FileNotFoundError(f"storyboard.json không tồn tại: {storyboard_path}")
    plan = load_storyboard(storyboard_path)
    scenes = list(getattr(plan, "scenes", None) or [])
    if scene_ids:
        wanted = {str(s) for s in scene_ids}
        scenes = [sc for sc in scenes if str(sc.scene_id) in wanted]
        missing = wanted - {str(sc.scene_id) for sc in scenes}
        if missing:
            raise ValueError(f"storyboard không có cảnh: {sorted(missing)}")
    if not scenes:
        raise ValueError(f"storyboard không có cảnh nào: {storyboard_path}")

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for sc in scenes:
        out = out_dir / f"{sc.scene_id}.yaml"
        if out.exists() and not overwrite:
            raise FileExistsError(f"File đã tồn tại (dùng --overwrite): {out}")
        header = (
            f"# Export từ {storyboard_path.name} (episode "
            f"{getattr(plan, 'episode_num', '?')}) — {sc.scene_id}\n"
        )
        body = yaml.safe_dump(sc.to_dict(), allow_unicode=True, sort_keys=False)
        out.write_text(header + body, encoding="utf-8")
        written.append(out)
    return written


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="gen_scene_yaml.py",
        description="Tạo/export file YAML 1 cảnh cho quy trình kịch bản.",
    )
    p.add_argument("--new", metavar="SC_ID", help="tạo cảnh mới từ template, vd: sc_07")
    p.add_argument("--from-storyboard", metavar="PATH", help="export từ storyboard.json")
    p.add_argument(
        "--scene",
        action="append",
        default=None,
        metavar="SC_ID",
        help="chỉ export cảnh này (lặp lại được; bỏ trống = mọi cảnh)",
    )
    p.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="đường dẫn template")
    p.add_argument("--out", default=str(DEFAULT_OUT), help="thư mục xuất file")
    p.add_argument("--overwrite", action="store_true", help="ghi đè file đã có")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if bool(args.new) == bool(args.from_storyboard):
        print("Cần đúng 1 trong 2: --new <sc_id> HOẶC --from-storyboard <path>", file=sys.stderr)
        return 2
    out_dir = Path(args.out)
    try:
        if args.new:
            out = create_from_template(
                args.new,
                template_path=Path(args.template),
                out_dir=out_dir,
                overwrite=args.overwrite,
            )
            print(f"Đã tạo: {out}")
            print("Tiếp theo: viết tay nội dung rồi chạy validate_script.py")
        else:
            outs = export_from_storyboard(
                Path(args.from_storyboard),
                out_dir=out_dir,
                scene_ids=args.scene,
                overwrite=args.overwrite,
            )
            for o in outs:
                print(f"Đã export: {o}")
            print(f"Tổng {len(outs)} file. Tiếp theo: validate_script.py")
    except (FileNotFoundError, FileExistsError, ValueError) as exc:
        print(f"LỖ: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
