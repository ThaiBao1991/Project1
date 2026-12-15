"""Out-of-Git atomic JSON storage for API keys and Chrome debug settings."""

from __future__ import annotations

import os
import secrets as _secrets
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Self

from making_movie.models import (
    DEFAULT_DATA_ROOT,
    _coerce_int,
    _coerce_str,
    atomic_write_json,
    read_json,
)

SECRETS_FILENAME = "_secrets.json"
DEFAULT_CHROME_DEBUG_PORT = 9222


def mask_secret(value: str) -> str:
    """Mask a credential for safe display (e.g. 'AIzaSyD1234' -> 'AIza...****')."""
    text = "" if value is None else str(value).strip()
    if not text:
        return ""
    if len(text) <= 4:
        return "****"
    return f"{text[:4]}...****"


def _normalize_key_list(value: Any) -> list[str]:
    items: list[str] = []
    if value is None:
        return items
    if isinstance(value, str):
        raw_parts = value.replace(";", ",").replace("\n", ",").split(",")
    elif isinstance(value, (list, tuple)):
        raw_parts = []
        for item in value:
            if item is not None:
                raw_parts.extend(str(item).replace(";", ",").replace("\n", ",").split(","))
    else:
        raw_parts = str(value).replace(";", ",").replace("\n", ",").split(",")

    seen: set[str] = set()
    for part in raw_parts:
        cleaned = part.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            items.append(cleaned)
    return items


def _normalize_port(value: Any, default: int = DEFAULT_CHROME_DEBUG_PORT) -> int:
    port = _coerce_int(value, default)
    if 1 <= port <= 65535:
        return port
    return default


@dataclass
class SecretsConfig:
    gemini_api_keys: list[str] = field(default_factory=list)
    hf_token: str = ""
    hf_tokens: list[str] = field(default_factory=list)
    cloudflare_account_id: str = ""
    cloudflare_api_token: str = ""
    pexels_api_key: str = ""
    chrome_debug_port: int = DEFAULT_CHROME_DEBUG_PORT
    chrome_user_data_dir: str = ""
    flow_bridge_token: str = ""

    def __post_init__(self) -> None:
        self.gemini_api_keys = _normalize_key_list(self.gemini_api_keys)
        self.hf_tokens = _normalize_key_list(self.hf_tokens)
        single_hf = _coerce_str(self.hf_token, "").strip()
        if not self.hf_tokens and single_hf:
            self.hf_tokens = _normalize_key_list(single_hf)
        self.hf_token = self.hf_tokens[0] if self.hf_tokens else ""
        self.cloudflare_account_id = _coerce_str(self.cloudflare_account_id, "").strip()
        self.cloudflare_api_token = _coerce_str(self.cloudflare_api_token, "").strip()
        self.pexels_api_key = _coerce_str(self.pexels_api_key, "").strip()
        self.chrome_debug_port = _normalize_port(
            self.chrome_debug_port, DEFAULT_CHROME_DEBUG_PORT
        )
        self.chrome_user_data_dir = _coerce_str(self.chrome_user_data_dir, "").strip()
        self.flow_bridge_token = _coerce_str(self.flow_bridge_token, "").strip()

    def to_dict(self) -> dict[str, Any]:
        return {
            "gemini_api_keys": list(self.gemini_api_keys),
            "hf_token": self.hf_token,
            "hf_tokens": list(self.hf_tokens),
            "cloudflare_account_id": self.cloudflare_account_id,
            "cloudflare_api_token": self.cloudflare_api_token,
            "pexels_api_key": self.pexels_api_key,
            "chrome_debug_port": int(self.chrome_debug_port),
            "chrome_user_data_dir": self.chrome_user_data_dir,
            "flow_bridge_token": self.flow_bridge_token,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            gemini_api_keys=_normalize_key_list(d.get("gemini_api_keys")),
            hf_token=_coerce_str(d.get("hf_token"), "").strip(),
            hf_tokens=_normalize_key_list(d.get("hf_tokens")),
            cloudflare_account_id=_coerce_str(d.get("cloudflare_account_id"), "").strip(),
            cloudflare_api_token=_coerce_str(d.get("cloudflare_api_token"), "").strip(),
            pexels_api_key=_coerce_str(d.get("pexels_api_key"), "").strip(),
            chrome_debug_port=_normalize_port(
                d.get("chrome_debug_port"), DEFAULT_CHROME_DEBUG_PORT
            ),
            chrome_user_data_dir=_coerce_str(d.get("chrome_user_data_dir"), "").strip(),
            flow_bridge_token=_coerce_str(d.get("flow_bridge_token"), "").strip(),
        )

    def masked_dict(self) -> dict[str, Any]:
        return {
            "gemini_api_keys": [mask_secret(k) for k in self.gemini_api_keys],
            "hf_token": mask_secret(self.hf_token),
            "hf_tokens": [mask_secret(k) for k in self.hf_tokens],
            "cloudflare_account_id": mask_secret(self.cloudflare_account_id),
            "cloudflare_api_token": mask_secret(self.cloudflare_api_token),
            "pexels_api_key": mask_secret(self.pexels_api_key),
            "chrome_debug_port": int(self.chrome_debug_port),
            "chrome_user_data_dir": self.chrome_user_data_dir,
            "flow_bridge_token": mask_secret(self.flow_bridge_token),
        }

    def __repr__(self) -> str:
        masked = self.masked_dict()
        return (
            "SecretsConfig("
            f"gemini_api_keys={masked['gemini_api_keys']!r}, "
            f"hf_token={masked['hf_token']!r}, "
            f"hf_tokens={masked['hf_tokens']!r}, "
            f"cloudflare_account_id={masked['cloudflare_account_id']!r}, "
            f"cloudflare_api_token={masked['cloudflare_api_token']!r}, "
            f"pexels_api_key={masked['pexels_api_key']!r}, "
            f"chrome_debug_port={masked['chrome_debug_port']!r}, "
            f"chrome_user_data_dir={masked['chrome_user_data_dir']!r}, "
            f"flow_bridge_token={masked['flow_bridge_token']!r}"
            ")"
        )

    def __str__(self) -> str:
        return self.__repr__()


def secrets_file_path(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return path to out-of-Git secrets JSON file under data_root."""
    return Path(data_root) / SECRETS_FILENAME


def load_secrets(data_root: Path | str = DEFAULT_DATA_ROOT) -> SecretsConfig:
    """Load SecretsConfig from <data_root>/_secrets.json safely without mutating disk."""
    target = secrets_file_path(data_root)
    if not target.is_file():
        return SecretsConfig()
    try:
        raw = read_json(target)
    except Exception:
        return SecretsConfig()
    if not isinstance(raw, dict):
        return SecretsConfig()
    return SecretsConfig.from_dict(raw)


def save_secrets(
    secrets: SecretsConfig | dict[str, Any],
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> Path:
    """Persist SecretsConfig atomically to <data_root>/_secrets.json as UTF-8 JSON."""
    cfg = secrets if isinstance(secrets, SecretsConfig) else SecretsConfig.from_dict(secrets)
    target = secrets_file_path(data_root)
    return atomic_write_json(target, cfg.to_dict())


def ensure_flow_bridge_token(data_root: Path | str = DEFAULT_DATA_ROOT) -> str:
    """Return existing persisted flow_bridge_token or generate and save a new 32-hex token."""
    cfg = load_secrets(data_root)
    if cfg.flow_bridge_token:
        return cfg.flow_bridge_token
    cfg.flow_bridge_token = _secrets.token_hex(16)
    save_secrets(cfg, data_root)
    return cfg.flow_bridge_token


def _env_gemini_keys() -> list[str]:
    keys = _normalize_key_list(os.environ.get("GEMINI_API_KEYS", ""))
    single = os.environ.get("GEMINI_API_KEY", "").strip()
    if single and single not in keys:
        keys.insert(0, single)
    return keys


def _env_hf_tokens() -> list[str]:
    tokens = _normalize_key_list(os.environ.get("HF_TOKENS", ""))
    single = os.environ.get("HF_TOKEN", "").strip()
    if single and single not in tokens:
        tokens.insert(0, single)
    return tokens


def resolve_runtime_secrets(data_root: Path | str = DEFAULT_DATA_ROOT) -> SecretsConfig:
    """Merge <data_root>/_secrets.json with os.environ fallbacks in memory only."""
    stored = load_secrets(data_root)

    merged_gemini = list(stored.gemini_api_keys)
    if not merged_gemini:
        merged_gemini = _env_gemini_keys()

    merged_hf = list(stored.hf_tokens)
    if not merged_hf:
        merged_hf = _env_hf_tokens()

    cf_account = (
        stored.cloudflare_account_id
        or os.environ.get("CLOUDFLARE_ACCOUNT_ID", "").strip()
    )
    cf_token = (
        stored.cloudflare_api_token
        or os.environ.get("CLOUDFLARE_API_TOKEN", "").strip()
    )
    pexels_key = stored.pexels_api_key or os.environ.get("PEXELS_API_KEY", "").strip()

    return SecretsConfig(
        gemini_api_keys=merged_gemini,
        hf_token=merged_hf[0] if merged_hf else "",
        hf_tokens=merged_hf,
        cloudflare_account_id=cf_account,
        cloudflare_api_token=cf_token,
        pexels_api_key=pexels_key,
        chrome_debug_port=stored.chrome_debug_port,
        chrome_user_data_dir=stored.chrome_user_data_dir,
        flow_bridge_token=stored.flow_bridge_token,
    )


__all__ = [
    "DEFAULT_CHROME_DEBUG_PORT",
    "SECRETS_FILENAME",
    "SecretsConfig",
    "ensure_flow_bridge_token",
    "load_secrets",
    "mask_secret",
    "resolve_runtime_secrets",
    "save_secrets",
    "secrets_file_path",
]
