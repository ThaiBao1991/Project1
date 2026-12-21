"""Portable JSON configuration & per-module directory persistence."""

from __future__ import annotations

import copy
import json
import os
from pathlib import Path
from typing import Any

from app import CONFIG_DIR

MAX_RECENT_FOLDERS = 10

DEFAULT_SETTINGS: dict[str, Any] = {
    "language": "vi",
    "theme": "dark",
    "window_geometry": "1260x820",
    "last_module": "merge",
    "global_last_dir": "",
    "module_dirs": {},
    "recent_folders": [],
    "module_options": {},
    "play_sound": True,
    "ask_overwrite_confirm": True,
    "default_environment": "",
    "thumb_workers": 3,
    "log_level": "INFO",
}


class ConfigManager:
    """Manages portable settings.json with atomic writes and per-module folder memory."""

    def __init__(self, settings_path: str | Path | None = None) -> None:
        self.path = Path(settings_path) if settings_path else (CONFIG_DIR / "settings.json")
        self.data: dict[str, Any] = copy.deepcopy(DEFAULT_SETTINGS)
        self.load()

    def load(self) -> None:
        if not self.path.exists():
            return
        try:
            raw = self.path.read_text(encoding="utf-8")
            parsed = json.loads(raw)
            if isinstance(parsed, dict):
                merged = copy.deepcopy(DEFAULT_SETTINGS)
                merged.update(parsed)
                if not isinstance(merged.get("module_dirs"), dict):
                    merged["module_dirs"] = {}
                if not isinstance(merged.get("recent_folders"), list):
                    merged["recent_folders"] = []
                if not isinstance(merged.get("module_options"), dict):
                    merged["module_options"] = {}
                self.data = merged
        except Exception:
            self.data = copy.deepcopy(DEFAULT_SETTINGS)

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = self.path.with_suffix(".json.tmp")
        payload = json.dumps(self.data, ensure_ascii=False, indent=2)
        tmp_path.write_text(payload, encoding="utf-8")
        os.replace(tmp_path, self.path)

    def get(self, key: str, default: Any = None) -> Any:
        return self.data.get(key, default)

    def set(self, key: str, value: Any, auto_save: bool = True) -> None:
        self.data[key] = value
        if auto_save:
            self.save()

    @staticmethod
    def _normalize_to_dir(path_str: str) -> str:
        if not path_str:
            return ""
        p = Path(path_str)
        if p.exists() and p.is_file():
            return str(p.parent)
        if p.exists() and p.is_dir():
            return str(p)
        # If path doesn't exist yet (e.g. a save target file), check suffix or parent
        if p.suffix:
            parent = p.parent
            if parent.exists() and parent.is_dir():
                return str(parent)
        return ""

    def get_module_dir(self, module_key: str, kind: str = "input") -> str:
        """Return best existing directory for module (input/output -> opposite -> global -> home)."""
        mod_dirs = self.data.get("module_dirs", {}).get(module_key, {})
        candidates = [
            mod_dirs.get(kind, ""),
            mod_dirs.get("output" if kind == "input" else "input", ""),
            self.data.get("global_last_dir", ""),
            os.path.expanduser("~"),
        ]
        for cand in candidates:
            if cand and os.path.isdir(cand):
                return cand
        return os.path.expanduser("~")

    def set_module_dir(
        self,
        module_key: str,
        path_str: str,
        kind: str = "input",
        auto_save: bool = True,
    ) -> str:
        """Record last directory for a module and prepend it to recent_folders."""
        dir_path = self._normalize_to_dir(path_str)
        if not dir_path:
            return ""
        module_dirs = self.data.setdefault("module_dirs", {})
        mod_entry = module_dirs.setdefault(module_key, {})
        mod_entry[kind] = dir_path
        self.data["global_last_dir"] = dir_path
        self._push_recent_folder(dir_path)
        if auto_save:
            self.save()
        return dir_path

    def _push_recent_folder(self, dir_path: str) -> None:
        norm_new = os.path.normcase(os.path.normpath(dir_path))
        existing = [
            d for d in self.data.get("recent_folders", [])
            if d and os.path.isdir(d) and os.path.normcase(os.path.normpath(d)) != norm_new
        ]
        self.data["recent_folders"] = [dir_path] + existing[: MAX_RECENT_FOLDERS - 1]

    def get_recent_folders(self) -> list[str]:
        valid = [d for d in self.data.get("recent_folders", []) if d and os.path.isdir(d)]
        if len(valid) != len(self.data.get("recent_folders", [])):
            self.data["recent_folders"] = valid
        return list(valid)

    def clear_recent_folders(self, auto_save: bool = True) -> None:
        self.data["recent_folders"] = []
        if auto_save:
            self.save()

    def get_module_options(self, module_key: str) -> dict[str, Any]:
        opts = self.data.get("module_options", {}).get(module_key, {})
        return copy.deepcopy(opts) if isinstance(opts, dict) else {}

    def set_module_options(self, module_key: str, opts: dict[str, Any], auto_save: bool = True) -> None:
        all_opts = self.data.setdefault("module_options", {})
        all_opts[module_key] = copy.deepcopy(opts)
        if auto_save:
            self.save()
