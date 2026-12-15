"""Optional Gemini native-image asset generation (routed through gemini_safe pacing).

Note: Free-tier Gemini API keys typically have hard quota `limit: 0` for native
image models. This module is used only as Tier 4 when explicitly enabled with a
paid/eligible key; visual_pipeline.py handles 0-API Web AI, Mermaid, Wikimedia,
and SVG card fallbacks automatically.
"""

from __future__ import annotations

import base64
import os
import re
from typing import Any

import requests

from gemini_safe import classify_response, pace, track_call


def _safe_part(value: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", str(value or "")).strip("_") or "day"


def generate_visual_assets(
    api_key: str,
    model: str,
    prompts: list[str],
    output_dir: str,
    day_id: str,
    timeout: int = 180,
) -> list[dict[str, Any]]:
    """Generate up to three opted-in visuals and return canonical visual_assets dicts.

    Each returned item follows the canonical `lesson_schema` / `offline_viewer` format:
    `{"path": "<relpath>", "kind": "image", "source": "gemini_image", "caption": "...", "prompt": "..."}`.

    A failure leaves the lesson intact: generated visuals are enhancement assets,
    never a condition for declaring a physical project safe or complete.
    """
    if not api_key or not prompts:
        return []
    asset_dir = os.path.join(output_dir, "assets", _safe_part(day_id))
    os.makedirs(asset_dir, exist_ok=True)
    output: list[dict[str, Any]] = []
    for index, prompt in enumerate(prompts[:3], start=1):
        pace()
        track_call()
        payload: dict[str, Any] = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]},
        }
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        }
        response = requests.post(url, headers=headers, json=payload, timeout=timeout)
        if response.status_code != 200:
            try:
                body: Any = response.json()
            except Exception:
                body = getattr(response, "text", "") or ""
            kind, msg = classify_response(response.status_code, body)
            raise RuntimeError(f"Gemini image API [{kind}] HTTP {response.status_code}: {str(msg)[:140]}")
        data = response.json() if hasattr(response, "json") else {}
        candidates = data.get("candidates") if isinstance(data, dict) else None
        first_cand = candidates[0] if isinstance(candidates, list) and candidates and isinstance(candidates[0], dict) else {}
        parts = first_cand.get("content", {}).get("parts", []) if isinstance(first_cand.get("content"), dict) else []
        for part in parts:
            if not isinstance(part, dict):
                continue
            inline = part.get("inlineData") or part.get("inline_data") or {}
            encoded = inline.get("data")
            if not encoded:
                continue
            mime = inline.get("mimeType") or inline.get("mime_type") or "image/png"
            extension = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp"}.get(mime, "png")
            filename = f"visual_{index:02d}.{extension}"
            target = os.path.join(asset_dir, filename)
            with open(target, "wb") as handle:
                handle.write(base64.b64decode(encoded))
            rel_path = os.path.relpath(target, output_dir).replace("\\", "/")
            output.append({
                "path": rel_path,
                "kind": "image",
                "source": "gemini_image",
                "caption": str(prompt).strip()[:120],
                "prompt": str(prompt).strip(),
            })
            break
    return output
