"""Import a human-reviewed CSV folder into a Knowledge Pack JSON file."""

from __future__ import annotations

import csv
import json
import os
import tempfile
from typing import Any

from verified_knowledge import ENTITY_TYPES, empty_pack, validate_pack


def _list(value: Any) -> list[str]:
    if value is None:
        return []
    return [part.strip() for part in str(value).split("|") if part.strip()]


def _clean_csv_row(row: dict[Any, Any]) -> dict[str, Any]:
    cleaned: dict[str, Any] = {}
    for key, value in row.items():
        if key is None:
            continue
        k = str(key).strip()
        if not k:
            continue
        if value is None:
            cleaned[k] = ""
        elif isinstance(value, str):
            cleaned[k] = value.strip()
        else:
            cleaned[k] = value
    return cleaned


def import_csv_folder(folder: str, output_path: str, title: str = "") -> dict[str, Any]:
    """Import sources.csv and optional heroes/units/items/secrets/builds.csv.

    Each entity CSV needs id,name,source_ids,verification_status. Additional
    columns are preserved, so game-specific fields (stats, skill, location)
    do not require a new app release.
    """
    pack = empty_pack(title)
    for file_name, destination in (("sources.csv", "sources"),):
        path = os.path.join(folder, file_name)
        if not os.path.isfile(path):
            continue
        with open(path, "r", encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                pack[destination].append(_clean_csv_row(row))
    for kind in ENTITY_TYPES:
        path = os.path.join(folder, f"{kind}.csv")
        if not os.path.isfile(path):
            continue
        with open(path, "r", encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                item = _clean_csv_row(row)
                item["source_ids"] = _list(item.get("source_ids"))
                pack["entities"][kind].append(item)
    errors = validate_pack(pack)
    if errors:
        raise ValueError("Knowledge Pack không hợp lệ: " + "; ".join(errors))
    out_dir = os.path.dirname(os.path.abspath(output_path)) or "."
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix=".kpack_", suffix=".tmp", dir=out_dir, text=True)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(pack, handle, ensure_ascii=False, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, output_path)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    return pack
