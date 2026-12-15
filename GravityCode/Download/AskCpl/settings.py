import base64
import copy
import json
import os
import socket
import sys
import tempfile
import threading

_SETTINGS_LOCK = threading.RLock()


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("10.255.255.255", 1))
            return s.getsockname()[0]
        finally:
            s.close()
    except Exception:
        return "127.0.0.1"


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SETTINGS_PATH = os.path.join(BASE_DIR, "settings.json")

DEFAULT_SETTINGS = {
    "github": {
        "username": "",
        "token": "",
        "repo_name": "",
        "pages_url": "",
    },
    "editor": {
        "ex_dir": "",
        "ex_file": "",
        "note_dir": "",
        "note_file": "",
    },
    "server": {
        "host": "127.0.0.1",
        "port": 5678,
    },
    "gemini": {
        "api_key": "",
        "api_keys": [],
        "bridge_token": "",
        "last_roadmap": "",
        "last_doc_dir": "",
        "last_out_dir": "",
        "run_transport_mode": "web_addon",
        "run_platforms": "gemini,deepseek,grok",
        "roadmap_generator": {
            "domain": "",
            "time_per_day": "1 tiếng",
            "days": "Auto",
            "depth": "standard",
            "context": "",
            "reference_files": [],
            "save_dir": "",
            "expand_mode": "llm",
            "transport_mode": "hybrid",
            "preferred_platforms": "gemini,deepseek,grok",
            "gen_mode": "course",
        },
        "enable_followup": True,
        "max_followup": 3,
        "enable_visuals": True,
        "enable_wikimedia": True,
        "keep_awake": True,
        "enable_mcp_fallback": True,
        "priority_browser": "auto",
        "custom_browser_exe": "",
    },
}

_BROWSER_LABEL_NORMALIZATION = {
    "tự động (edge/chrome)": "auto",
    "tu dong (edge/chrome)": "auto",
    "auto (edge/chrome)": "auto",
    "microsoft edge": "edge",
    "google chrome": "chrome",
}


# ─────────────────────────────────────────────────────────────
# Windows DPAPI secret encryption (with backward-compatible ENC: fallback)
# ─────────────────────────────────────────────────────────────
def _dpapi_protect(raw_bytes: bytes) -> bytes | None:
    if sys.platform != "win32":
        return None
    try:
        import ctypes
        from ctypes import wintypes

        class DATA_BLOB(ctypes.Structure):
            _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]

        crypt32 = ctypes.windll.crypt32
        kernel32 = ctypes.windll.kernel32
        buf = ctypes.create_string_buffer(raw_bytes, len(raw_bytes))
        in_blob = DATA_BLOB(len(raw_bytes), buf)
        out_blob = DATA_BLOB()
        # CRYPTPROTECT_UI_FORBIDDEN = 0x01
        if not crypt32.CryptProtectData(
            ctypes.byref(in_blob), None, None, None, None, 0x01, ctypes.byref(out_blob)
        ):
            return None
        try:
            return ctypes.string_at(out_blob.pbData, out_blob.cbData)
        finally:
            kernel32.LocalFree(out_blob.pbData)
    except Exception:
        return None


def _dpapi_unprotect(enc_bytes: bytes) -> bytes | None:
    if sys.platform != "win32":
        return None
    try:
        import ctypes
        from ctypes import wintypes

        class DATA_BLOB(ctypes.Structure):
            _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]

        crypt32 = ctypes.windll.crypt32
        kernel32 = ctypes.windll.kernel32
        buf = ctypes.create_string_buffer(enc_bytes, len(enc_bytes))
        in_blob = DATA_BLOB(len(enc_bytes), buf)
        out_blob = DATA_BLOB()
        if not crypt32.CryptUnprotectData(
            ctypes.byref(in_blob), None, None, None, None, 0x01, ctypes.byref(out_blob)
        ):
            return None
        try:
            return ctypes.string_at(out_blob.pbData, out_blob.cbData)
        finally:
            kernel32.LocalFree(out_blob.pbData)
    except Exception:
        return None


def encode_token(token: str, *, portable: bool = False) -> str:
    """Encrypt secret token.

    Uses Windows DPAPI (`DPAPI:`) by default on Windows for OS-user-bound at-rest
    protection, falling back to backward-compatible `ENC:` when `portable=True`
    or on non-Windows hosts.
    """
    if not token or not isinstance(token, str):
        return ""
    if token.startswith(("DPAPI:", "ENC:")):
        if portable and token.startswith("DPAPI:"):
            token = decode_token(token)
            if not token:
                return ""
        else:
            return token
    if not portable and os.environ.get("ASKCPL_PORTABLE_TOKENS", "") != "1":
        protected = _dpapi_protect(token.encode("utf-8"))
        if protected is not None:
            return "DPAPI:" + base64.b64encode(protected).decode("ascii")
    b64 = base64.b64encode(token[::-1].encode("utf-8")).decode("ascii")
    return f"ENC:{b64}"


def decode_token(encoded: str) -> str:
    """Decode `DPAPI:` or legacy `ENC:` tokens back to plaintext."""
    if not encoded or not isinstance(encoded, str):
        return ""
    if encoded.startswith("DPAPI:"):
        try:
            raw = base64.b64decode(encoded[6:].encode("ascii"))
            plain = _dpapi_unprotect(raw)
            return plain.decode("utf-8") if plain is not None else ""
        except Exception:
            return ""
    if encoded.startswith("ENC:"):
        try:
            b64 = encoded[4:]
            return base64.b64decode(b64.encode("utf-8")).decode("utf-8")[::-1]
        except Exception:
            return ""
    return encoded


def _deep_merge(base: dict, override: dict) -> dict:
    result = copy.deepcopy(base)
    if not isinstance(override, dict):
        return result
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(result.get(k), dict):
            result[k] = _deep_merge(result[k], v)
        else:
            result[k] = copy.deepcopy(v)
    return result


def _normalize_loaded_settings(merged: dict) -> dict:
    # Enforce loopback host by default for security (LAN only if explicitly opted in)
    allow_lan = os.environ.get("ASKCPL_ALLOW_LAN", "").strip() == "1"
    srv = merged.setdefault("server", {})
    host = str(srv.get("host") or "127.0.0.1").strip()
    if not allow_lan and host not in ("127.0.0.1", "localhost"):
        srv["host"] = "127.0.0.1"
    elif not host:
        srv["host"] = "127.0.0.1"

    # Normalize priority_browser display labels into canonical keys
    gem = merged.setdefault("gemini", {})
    pb = str(gem.get("priority_browser") or "auto").strip()
    pb_norm = _BROWSER_LABEL_NORMALIZATION.get(pb.lower())
    if pb_norm:
        gem["priority_browser"] = pb_norm

    return merged


def _atomic_write_json(path: str, data: dict) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix=".settings_", suffix=".tmp", dir=parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def load_settings() -> dict:
    with _SETTINGS_LOCK:
        if not os.path.exists(SETTINGS_PATH):
            return copy.deepcopy(DEFAULT_SETTINGS)
        try:
            with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)

            merged = _deep_merge(DEFAULT_SETTINGS, data)
            merged = _normalize_loaded_settings(merged)

            # Decrypt stored credentials
            token = merged["github"].get("token")
            if token:
                merged["github"]["token"] = decode_token(token)

            gemini_api = merged["gemini"].get("api_key")
            if gemini_api:
                merged["gemini"]["api_key"] = decode_token(gemini_api)

            bridge_tok = merged["gemini"].get("bridge_token")
            if bridge_tok:
                merged["gemini"]["bridge_token"] = decode_token(bridge_tok)

            if not isinstance(merged["gemini"].get("api_keys"), list):
                merged["gemini"]["api_keys"] = []

            if merged["gemini"]["api_key"] and len(merged["gemini"]["api_keys"]) == 0:
                merged["gemini"]["api_keys"].append({
                    "key": merged["gemini"]["api_key"],
                    "email": "Chưa đặt tên",
                    "status": "active",
                    "reset_time": 0,
                })

            for item in merged["gemini"]["api_keys"]:
                if isinstance(item, dict) and item.get("key"):
                    item["key"] = decode_token(item["key"])

            return merged
        except Exception:
            return copy.deepcopy(DEFAULT_SETTINGS)


def save_settings(settings: dict, *, portable: bool = False):
    with _SETTINGS_LOCK:
        data_to_save = copy.deepcopy(settings)
        gh = data_to_save.get("github")
        if isinstance(gh, dict) and gh.get("token"):
            gh["token"] = encode_token(gh["token"], portable=portable)

        gem = data_to_save.get("gemini")
        if isinstance(gem, dict):
            if gem.get("api_key"):
                gem["api_key"] = encode_token(gem["api_key"], portable=portable)
            if gem.get("bridge_token"):
                gem["bridge_token"] = encode_token(gem["bridge_token"], portable=portable)
            if isinstance(gem.get("api_keys"), list):
                for item in gem["api_keys"]:
                    if isinstance(item, dict) and item.get("key"):
                        item["key"] = encode_token(item["key"], portable=portable)

        _atomic_write_json(SETTINGS_PATH, data_to_save)


def get_github_settings() -> dict:
    return load_settings()["github"]


def update_github_settings(**kwargs):
    with _SETTINGS_LOCK:
        s = load_settings()
        s.setdefault("github", copy.deepcopy(DEFAULT_SETTINGS["github"])).update(kwargs)
        save_settings(s)


def update_editor_settings(**kwargs):
    with _SETTINGS_LOCK:
        s = load_settings()
        s.setdefault("editor", copy.deepcopy(DEFAULT_SETTINGS["editor"])).update(kwargs)
        save_settings(s)


def update_gemini_settings(**kwargs):
    with _SETTINGS_LOCK:
        s = load_settings()
        s.setdefault("gemini", copy.deepcopy(DEFAULT_SETTINGS["gemini"])).update(kwargs)
        save_settings(s)
