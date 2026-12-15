"""Resilient 0-Key AI Waterfall, Gradio v4/v5 multi-protocol client, Depth-Anything-V2, and TIER_S I2V."""

from __future__ import annotations

import base64
import hashlib
import io
import json
import mimetypes
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Callable
from urllib.parse import quote, urljoin, urlparse

import numpy as np
import requests
from PIL import Image, ImageFilter
from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN

from making_movie.models import DEFAULT_DATA_ROOT, atomic_write_json, read_json
from making_movie.visual_qa_gate import (
    VisualQualityError,
    check_image_quality,
    check_non_rigid_video_motion,
    check_video_segment_quality,
)


class AIClientError(RuntimeError):
    """Raised when all AI generation sources fail or fail Visual QA Gate."""


_QUOTA_COOLDOWN_SEC: float = 300.0
_FREE_LIMIT_COOLDOWN_SEC: float = 45.0
_TRANSIENT_IMAGE_COOLDOWN_SEC: float = 15.0
_TRANSIENT_I2V_COOLDOWN_SEC: float = 0.0
_DEFAULT_HOST_SPACING_SEC: float = 1.5
_POLLINATIONS_HOST_SPACING_SEC: float = 46.0
_AI_HORDE_HOST_SPACING_SEC: float = 2.0

_LIVE_HOST_LOCK = threading.Lock()
_LIVE_HOST_LAST_TS: dict[str, float] = {}

_AI_HORDE_BASE = "https://stablehorde.net/api/v2"
_AI_HORDE_ANON_KEY = "0000000000"
_POLLINATIONS_BASE = "https://image.pollinations.ai/prompt/"

_QUOTA_ERROR_MARKERS: tuple[str, ...] = (
    "429",
    "too many requests",
    "rate limit",
    "ratelimit",
    "quota",
    "zerogpu",
    "gpu quota",
    "exceeded your gpu",
    "daily limit",
    "credit",
    "insufficient kudos",
)

_IMAGE_SOURCES: tuple[dict[str, str], ...] = (
    {
        "name": "hf:black-forest-labs-flux-1-schnell",
        "kind": "gradio",
        "base_url": "https://black-forest-labs-flux-1-schnell.hf.space",
        "endpoint": "/infer",
        "schema_key": "flux_schnell",
    },
    {
        "name": "hf:black-forest-labs-flux-1-dev",
        "kind": "gradio",
        "base_url": "https://black-forest-labs-flux-1-dev.hf.space",
        "endpoint": "/infer",
        "schema_key": "flux_dev",
    },
    {
        "name": "hf:multimodalart-flux-1-merged",
        "kind": "gradio",
        "base_url": "https://multimodalart-flux-1-merged.hf.space",
        "endpoint": "/infer",
        "schema_key": "flux_merged",
    },
    {
        "name": "hf:stabilityai-stable-diffusion-3-5-large-turbo",
        "kind": "gradio",
        "base_url": "https://stabilityai-stable-diffusion-3-5-large-turbo.hf.space",
        "endpoint": "/infer",
        "schema_key": "sd35_turbo",
    },
    {
        "name": "ai_horde",
        "kind": "ai_horde",
        "base_url": _AI_HORDE_BASE,
        "endpoint": "/generate/async",
        "schema_key": "ai_horde",
    },
    {
        "name": "pollinations_flux",
        "kind": "pollinations",
        "base_url": "https://image.pollinations.ai",
        "endpoint": "/prompt",
        "schema_key": "pollinations",
    },
)

_I2V_SOURCES: tuple[dict[str, str], ...] = (
    {
        "name": "hf:lightricks-ltx-video-distilled",
        "base_url": "https://lightricks-ltx-video-distilled.hf.space",
        "endpoint": "/image_to_video",
        "schema_key": "ltx_distilled",
    },
    {
        "name": "hf:upsampler-ltx-video",
        "base_url": "https://upsampler-ltx-video.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "upsampler_ltx",
    },
    {
        "name": "hf:alibaba-pai-wan2-1-fun-1-3b-inp",
        "base_url": "https://alibaba-pai-wan2-1-fun-1-3b-inp.hf.space",
        "endpoint": "/generate",
        "schema_key": "wan_fun",
    },
    {
        "name": "hf:fffiloni-wan2-1-vace-1-3b",
        "base_url": "https://fffiloni-wan2-1-vace-1-3b.hf.space",
        "endpoint": "/generate",
        "schema_key": "wan_vace",
    },
)

_DIALOGUE_VIDEO_SPACES: tuple[dict[str, str], ...] = (
    {
        "name": "hf:wan-ai-wan2-2-s2v",
        "base_url": "https://wan-ai-wan2-2-s2v.hf.space",
        "endpoint": "/predict",
        "schema_key": "wan_s2v",
    },
    {
        "name": "hf:multimodalart-moda-fast-talking-head",
        "base_url": "https://multimodalart-moda-fast-talking-head.hf.space",
        "endpoint": "/generate_motion",
        "schema_key": "moda_talking_head",
    },
    {
        "name": "hf:alexnasa-ltx-2-turbo",
        "base_url": "https://alexnasa-ltx-2-turbo.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "ltx2_turbo",
    },
)

_ACTION_I2V_SPACES: tuple[dict[str, str], ...] = (
    {
        "name": "hf:zerogpu-aoti-wan2-2-fp8da-aoti-faster",
        "base_url": "https://zerogpu-aoti-wan2-2-fp8da-aoti-faster.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "wan22_aoti",
    },
    {
        "name": "hf:lightricks-ltx-2-3",
        "base_url": "https://lightricks-ltx-2-3.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "ltx23",
    },
    {
        "name": "hf:alexnasa-ltx-2-turbo",
        "base_url": "https://alexnasa-ltx-2-turbo.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "ltx2_turbo",
    },
    {
        "name": "hf:multimodalart-wan-2-2-first-last-frame",
        "base_url": "https://multimodalart-wan-2-2-first-last-frame.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "wan22_flf",
    },
    {
        "name": "hf:lightricks-ltx-video-distilled",
        "base_url": "https://lightricks-ltx-video-distilled.hf.space",
        "endpoint": "/image_to_video",
        "schema_key": "ltx_distilled",
    },
    {
        "name": "hf:multimodalart-wan2-1-fast",
        "base_url": "https://multimodalart-wan2-1-fast.hf.space",
        "endpoint": "/generate_video",
        "schema_key": "wan21_fast",
    },
)

_ZEROGPU_ANON_SOURCE = "zerogpu_anon"
_ZEROGPU_QUOTA_MARKERS: tuple[str, ...] = (
    "zerogpu quota",
    "zero-gpu quota",
    "zero gpu quota",
    "exceeded your gpu",
    "exceeded your zerogpu",
    "gpu quota exceeded",
    "zerogpu quota exceeded",
    "quota exceeded",
)

_DEPTH_SOURCES: tuple[dict[str, str], ...] = (
    {
        "name": "hf:depth-anything-v2",
        "base_url": "https://depth-anything-depth-anything-v2.hf.space",
        "endpoint": "/on_submit",
        "schema_key": "depth_anything",
    },
    {
        "name": "hf:upsampler-depth-anything-v2",
        "base_url": "https://upsampler-depth-anything-v2.hf.space",
        "endpoint": "/on_submit",
        "schema_key": "depth_anything",
    },
)


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _normalize_hf_tokens(
    hf_token: str = "",
    hf_tokens: list[str] | tuple[str, ...] | str | None = None,
) -> list[str]:
    raw_items: list[str] = []
    single = str(hf_token or "").strip()
    if single:
        raw_items.extend(single.replace(";", ",").replace("\n", ",").split(","))
    if isinstance(hf_tokens, str):
        raw_items.extend(hf_tokens.replace(";", ",").replace("\n", ",").split(","))
    elif isinstance(hf_tokens, (list, tuple)):
        for item in hf_tokens:
            if item is not None:
                raw_items.extend(str(item).replace(";", ",").replace("\n", ",").split(","))
    elif hf_tokens is not None:
        raw_items.append(str(hf_tokens))

    deduped: list[str] = []
    seen: set[str] = set()
    for part in raw_items:
        cleaned = part.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            deduped.append(cleaned)
    return deduped


def _sanitize_error_text(
    text: str,
    secret: str | list[str] | tuple[str, ...] = "",
) -> str:
    cleaned = str(text or "").strip()
    if isinstance(secret, str):
        secrets_list = [secret] if secret else []
    else:
        secrets_list = [str(s) for s in secret if s]
    for tok in secrets_list:
        if tok and tok in cleaned:
            cleaned = cleaned.replace(tok, "***")
    if len(cleaned) > 320:
        cleaned = cleaned[:317] + "..."
    return cleaned


def _is_zerogpu_quota_error(message: str, status_code: int | None = None) -> bool:
    if status_code == 429:
        return True
    low = str(message or "").lower()
    return any(marker in low for marker in _ZEROGPU_QUOTA_MARKERS)


def _is_token_auth_or_quota_error(message: str, status_code: int | None = None) -> bool:
    if status_code in (401, 403, 429):
        return True
    if _is_zerogpu_quota_error(message, status_code=status_code):
        return True
    low = str(message or "").lower()
    return "unauthorized" in low or "invalid token" in low or "expired token" in low


def _is_quota_error(message: str, status_code: int | None = None) -> bool:
    if status_code == 429:
        return True
    low = str(message or "").lower()
    return any(marker in low for marker in _QUOTA_ERROR_MARKERS)


def _is_free_limit_error(message: str, status_code: int | None = None) -> bool:
    if status_code == 402:
        return True
    low = str(message or "").lower()
    return "free_limit" in low or "free limit" in low


def _parse_retry_after_sec(text: str) -> float | None:
    match = re.search(r"retry\s+after\s+([0-9]+(?:\.[0-9]+)?)\s*s", str(text or ""), re.IGNORECASE)
    if match:
        try:
            return max(0.0, float(match.group(1)))
        except ValueError:
            return None
    if _is_free_limit_error(text):
        return 45.0
    return None


def _trim_pollinations_prompt(prompt: str, max_chars: int = 480) -> str:
    """Trim prompt cleanly at a word/comma boundary to stay under GET URL limits."""
    clean = " ".join(str(prompt or "").split()).strip()
    if len(clean) <= max_chars:
        return clean
    window = clean[:max_chars]
    min_cut = max_chars // 2
    for sep in (", ", " "):
        idx = window.rfind(sep)
        if idx >= min_cut:
            return window[:idx].rstrip(" ,.;:|")
    return window.rstrip(" ,.;:|")


def _schema_wants_str(param_spec: dict[str, Any], default_val: Any) -> bool:
    if isinstance(default_val, str):
        return True
    comp = str(param_spec.get("component") or "").strip().lower()
    if comp in {"textbox", "textarea"}:
        return True
    py_type = param_spec.get("python_type")
    if isinstance(py_type, dict):
        py_type = py_type.get("type")
    if str(py_type or "").strip().lower() in {"str", "string"}:
        return True
    schema_type = param_spec.get("type")
    if isinstance(schema_type, dict):
        schema_type = schema_type.get("type")
    if str(schema_type or "").strip().lower() in {"str", "string"}:
        return True
    return False


def _coerce_schema_value(val: Any, param_spec: dict[str, Any], default_val: Any) -> Any:
    if val is None:
        return val
    if _schema_wants_str(param_spec, default_val):
        return str(val)
    if isinstance(default_val, bool):
        return bool(val)
    if isinstance(default_val, int):
        try:
            return int(val)
        except (TypeError, ValueError):
            return val
    if isinstance(default_val, float):
        try:
            return float(val)
        except (TypeError, ValueError):
            return val
    return val


def _sha256_text(payload: str) -> str:
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _atomic_copy_file(src: Path, dst: Path) -> Path:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=str(dst.parent),
            prefix=f".{dst.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
        shutil.copyfile(src, tmp_path)
        os.replace(tmp_path, dst)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise
    return dst


def _atomic_write_bytes(dst: Path, data: bytes) -> Path:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(dst.parent),
            prefix=f".{dst.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, dst)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise
    return dst


def _compute_pollinations_overscan_dims(width: int, height: int) -> tuple[int, int]:
    """Compute /8-aligned overscan request dims (~1.0625x W, ~1.1111x H)."""
    w = max(64, int(width))
    h = max(64, int(height))
    req_w = ((int(round(w * 1.0625)) + 7) // 8) * 8
    req_h = ((int(round(h * 1.1111)) + 7) // 8) * 8
    return max(w, req_w), max(h, req_h)


def _crop_pollinations_overscan(
    img: Image.Image,
    target_width: int,
    target_height: int,
    req_width: int,
    req_height: int,
) -> Image.Image:
    """Proportionally crop top-left clean area and resize to target dims."""
    rgb = img.convert("RGB")
    actual_w, actual_h = rgb.size
    crop_w = max(1, min(actual_w, int(actual_w * target_width / max(1, req_width))))
    crop_h = max(1, min(actual_h, int(actual_h * target_height / max(1, req_height))))
    cropped = rgb.crop((0, 0, crop_w, crop_h))
    if cropped.size != (target_width, target_height):
        cropped = cropped.resize((target_width, target_height), Image.Resampling.LANCZOS)
    return cropped


def _compute_horde_dims(width: int, height: int) -> tuple[int, int]:
    """Return /64-aligned dims within AI Horde free-tier pixel budget (~262k px)."""
    w = max(64, int(width))
    h = max(64, int(height))
    if abs(w - h) <= 32:
        return (512, 512)
    if w > h:
        return (576, 320)
    if (w / h) >= 0.68:
        return (384, 512)
    return (320, 576)


def _compute_i2v_space_dims(width: int, height: int) -> tuple[int, int]:
    """Return /32-aligned Space-safe dimensions matching aspect orientation."""
    w = max(64, int(width))
    h = max(64, int(height))
    if w > h * 1.15:
        return (768, 448)
    if h > w * 1.15:
        return (448, 768)
    return (512, 512)


def _sobel_magnitude(gray: np.ndarray) -> np.ndarray:
    if gray.shape[0] < 3 or gray.shape[1] < 3:
        return np.zeros_like(gray, dtype=np.float32)
    padded = np.pad(gray.astype(np.float32), ((1, 1), (1, 1)), mode="edge")
    gx = (
        -padded[:-2, :-2]
        + padded[:-2, 2:]
        - 2.0 * padded[1:-1, :-2]
        + 2.0 * padded[1:-1, 2:]
        - padded[2:, :-2]
        + padded[2:, 2:]
    )
    gy = (
        -padded[:-2, :-2]
        - 2.0 * padded[:-2, 1:-1]
        - padded[:-2, 2:]
        + padded[2:, :-2]
        + 2.0 * padded[2:, 1:-1]
        + padded[2:, 2:]
    )
    return np.sqrt(gx * gx + gy * gy)


def estimate_local_depth_map(
    image_path: Path | str,
    out_depth_path: Path | str,
    *,
    width: int = 1280,
    height: int = 720,
) -> Path:
    """Instant zero-network smooth depth map using horizon prior, multi-scale Sobel saliency, and Gaussian blur."""
    src = Path(image_path)
    dst = Path(out_depth_path)
    dst.parent.mkdir(parents=True, exist_ok=True)
    w = max(64, int(width))
    h = max(64, int(height))

    if src.exists():
        with Image.open(src) as im:
            rgb_img = im.convert("RGB").resize((w, h), Image.Resampling.BILINEAR)
    else:
        rgb_img = Image.new("RGB", (w, h), (96, 112, 128))

    arr = np.asarray(rgb_img, dtype=np.float32) / 255.0
    r = arr[:, :, 0]
    g = arr[:, :, 1]
    b = arr[:, :, 2]
    gray = 0.299 * r + 0.587 * g + 0.114 * b

    # 1. Vertical horizon gradient prior (top=far 0.08, bottom=near 0.88)
    y_grad = np.linspace(0.08, 0.88, h, dtype=np.float32)[:, None]
    horizon_prior = np.broadcast_to(y_grad, (h, w)).copy()

    # 2. Multi-scale Sobel edge/detail saliency
    sobel_full = _sobel_magnitude(gray)
    half_img = rgb_img.resize((max(16, w // 2), max(16, h // 2)), Image.Resampling.BILINEAR)
    half_gray = (
        np.asarray(half_img.convert("L"), dtype=np.float32) / 255.0
    )
    sobel_half_raw = _sobel_magnitude(half_gray)
    sobel_half = (
        np.asarray(
            Image.fromarray(
                np.clip(sobel_half_raw * 64.0, 0, 255).astype(np.uint8), mode="L"
            ).resize((w, h), Image.Resampling.BILINEAR),
            dtype=np.float32,
        )
        / 64.0
    )
    detail_raw = 0.55 * sobel_full + 0.45 * sobel_half
    p95 = float(np.percentile(detail_raw, 95))
    detail_norm = np.clip(detail_raw / max(0.05, p95), 0.0, 1.0)

    # 3. Central subject warmth + contrast prior
    yy = np.linspace(-1.0, 1.0, h, dtype=np.float32)[:, None]
    xx = np.linspace(-1.0, 1.0, w, dtype=np.float32)[None, :]
    center_radial = np.exp(-((xx * xx) / 0.65 + ((yy - 0.12) ** 2) / 0.75))
    warmth = np.clip((r - b) * 0.5 + 0.5, 0.0, 1.0)
    luma_contrast = np.clip(np.abs(gray - float(gray.mean())) * 2.0, 0.0, 1.0)
    subject_prior = center_radial * (0.45 + 0.30 * warmth + 0.25 * luma_contrast)

    combined = 0.50 * horizon_prior + 0.25 * detail_norm + 0.25 * subject_prior
    c_min = float(combined.min())
    c_max = float(combined.max())
    if c_max - c_min > 1e-5:
        norm = (combined - c_min) / (c_max - c_min)
    else:
        norm = horizon_prior

    depth_u8 = np.clip(np.rint(norm * 255.0), 0, 255).astype(np.uint8)
    depth_img = Image.fromarray(depth_u8, mode="L").filter(
        ImageFilter.GaussianBlur(radius=14)
    )

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=str(dst.parent),
            prefix=f".{dst.name}.",
            suffix=".png",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
        depth_img.save(tmp_path, format="PNG")
        os.replace(tmp_path, dst)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise
    return dst


def _probe_video_duration_sec(video_path: Path) -> float:
    cmd = [
        FFPROBE_BIN,
        "-v",
        "error",
        "-show_format",
        "-show_streams",
        "-of",
        "json",
        str(video_path),
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=30,
    )
    if proc.returncode != 0:
        return 0.0
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        return 0.0
    fmt = payload.get("format") or {}
    streams = payload.get("streams") or []
    v_stream = next(
        (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"),
        None,
    )
    if v_stream is None:
        return 0.0
    raw = fmt.get("duration") or v_stream.get("duration") or 0.0
    try:
        return max(0.0, float(raw))
    except (TypeError, ValueError):
        return 0.0


def _choose_pingpong_pts_factor(raw_dur: float, target_dur: float) -> float:
    """Pick a gentle setpts multiplier <= 1.35 so target mid-point isn't a zero-phase duplicate."""
    if raw_dur <= 0.1 or target_dur <= 0.2:
        return 1.0
    # Single ping-pong cycle duration is ~2 * raw_dur * factor.
    # Avoid target_dur * 0.5 landing near an integer multiple of cycle_dur.
    candidates = (1.0, 1.15, 1.28, 1.35)
    best_factor = 1.0
    best_dist = -1.0
    for factor in candidates:
        cycle = 2.0 * raw_dur * factor
        if cycle <= 0.1:
            continue
        phase = ((target_dur * 0.5) % cycle) / cycle
        dist_from_edge = min(phase, 1.0 - phase)
        if dist_from_edge > best_dist:
            best_dist = dist_from_edge
            best_factor = factor
        if dist_from_edge >= 0.22:
            return factor
    return best_factor


def _postprocess_i2v_clip(
    raw_mp4: Path,
    out_mp4: Path,
    *,
    width: int,
    height: int,
    target_duration_sec: float,
) -> Path:
    """Upscale, sharpen, ping-pong time-match, and write canonical yuv420p MP4."""
    raw_dur = _probe_video_duration_sec(raw_mp4)
    if raw_dur <= 0.2:
        raise AIClientError(f"I2V clip has invalid duration ({raw_dur}s)")

    target_dur = max(1.0, float(target_duration_sec))
    pts_factor = _choose_pingpong_pts_factor(raw_dur, target_dur)

    scale_crop = (
        f"scale={int(width)}:{int(height)}:flags=lanczos:force_original_aspect_ratio=increase,"
        f"crop={int(width)}:{int(height)},unsharp=5:5:0.7:5:5:0.0"
    )

    if raw_dur * 1.35 >= target_dur and raw_dur >= target_dur * 0.74:
        gentle = max(1.0, min(1.35, target_dur / raw_dur))
        vf = f"[0:v]{scale_crop},setpts={gentle:.4f}*PTS,fps=30,format=yuv420p[v]"
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-nostdin",
            "-i",
            str(raw_mp4),
            "-filter_complex",
            vf,
            "-map",
            "[v]",
            "-an",
            "-t",
            f"{target_dur:.3f}",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            str(out_mp4),
        ]
    else:
        cycle_dur = max(0.5, 2.0 * raw_dur * pts_factor)
        loops_needed = max(1, int(np.ceil(target_dur / cycle_dur)) + 1)
        concat_inputs = "".join(f"[p{i}]" for i in range(loops_needed))
        split_labels = "".join(f"[p{i}]" for i in range(loops_needed))
        vf = (
            f"[0:v]{scale_crop},setpts={pts_factor:.4f}*PTS,fps=30[fwd];"
            f"[fwd]split=2[f0][r_in];"
            f"[r_in]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[rev];"
            f"[f0][rev]concat=n=2:v=1:a=0[pp];"
            f"[pp]split={loops_needed}{split_labels};"
            f"{concat_inputs}concat=n={loops_needed}:v=1:a=0,format=yuv420p[v]"
        )
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-nostdin",
            "-i",
            str(raw_mp4),
            "-filter_complex",
            vf,
            "-map",
            "[v]",
            "-an",
            "-t",
            f"{target_dur:.3f}",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            str(out_mp4),
        ]

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=120,
    )
    if proc.returncode != 0 or not out_mp4.exists() or out_mp4.stat().st_size == 0:
        raise AIClientError(
            f"FFmpeg I2V postprocess failed (rc={proc.returncode}): {proc.stderr.strip()[:240]}"
        )
    return out_mp4


def _postprocess_shot_clip_1x(
    raw_mp4: Path,
    out_mp4: Path,
    *,
    width: int,
    height: int,
    target_duration_sec: float,
    fps: int = 30,
) -> Path:
    """Normalize a V3 generative shot clip at strictly 1.0x natural pace (no slowdown, no reverse)."""
    raw_dur = _probe_video_duration_sec(raw_mp4)
    if raw_dur <= 0.2:
        raise AIClientError(f"Shot clip has invalid duration ({raw_dur}s)")

    target_dur = max(0.3, float(target_duration_sec))
    out_fps = max(12, int(fps))
    scale_crop = (
        f"scale={int(width)}:{int(height)}:flags=lanczos:force_original_aspect_ratio=increase,"
        f"crop={int(width)}:{int(height)},unsharp=5:5:0.7:5:5:0.0"
    )
    if raw_dur >= target_dur - 0.05:
        vf = f"[0:v]{scale_crop},fps={out_fps},format=yuv420p[v]"
    else:
        pad_sec = max(0.05, target_dur - raw_dur + 0.15)
        vf = (
            f"[0:v]{scale_crop},fps={out_fps},"
            f"tpad=stop_mode=clone:stop_duration={pad_sec:.3f},format=yuv420p[v]"
        )

    cmd = [
        FFMPEG_BIN,
        "-y",
        "-nostdin",
        "-i",
        str(raw_mp4),
        "-filter_complex",
        vf,
        "-map",
        "[v]",
        "-an",
        "-t",
        f"{target_dur:.3f}",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        str(out_mp4),
    ]
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=120,
    )
    if proc.returncode != 0 or not out_mp4.exists() or out_mp4.stat().st_size == 0:
        raise AIClientError(
            f"FFmpeg 1.0x shot postprocess failed (rc={proc.returncode}): {proc.stderr.strip()[:240]}"
        )
    return out_mp4


class ZeroKeyMediaClient:
    """0-Key AI Waterfall client with hash cache, pacing/cooldown, Gradio v4/v5, AI Horde, Pollinations, I2V, and Depth."""

    def __init__(
        self,
        *,
        data_root: Path | str = DEFAULT_DATA_ROOT,
        hf_token: str = "",
        hf_tokens: list[str] | tuple[str, ...] | str | None = None,
        image_timeout_sec: float = 130.0,
        i2v_timeout_sec: float = 180.0,
        timeout_sec: float | None = None,
    ) -> None:
        self.data_root = Path(data_root)
        self._hf_tokens: list[str] = _normalize_hf_tokens(hf_token=hf_token, hf_tokens=hf_tokens)
        self._hf_token: str = self._hf_tokens[0] if self._hf_tokens else ""
        if timeout_sec is not None:
            t_val = max(1.0, float(timeout_sec))
            self.image_timeout_sec = t_val
            self.i2v_timeout_sec = t_val
        else:
            self.image_timeout_sec = max(1.0, float(image_timeout_sec))
            self.i2v_timeout_sec = max(1.0, float(i2v_timeout_sec))

        self.cache_root = self.data_root / "_ai_cache"
        self.health_path = self.data_root / "_shared_state" / "ai_clients_health.json"
        self._lock = threading.Lock()
        self._tls = threading.local()
        self._host_last_ts: dict[str, float] = {}
        self._session = requests.Session()
        self._session.headers.update({"User-Agent": "MakingMovieStudio/2.0"})

    def __repr__(self) -> str:
        tok_state = "configured" if self._hf_tokens else "none"
        return (
            f"ZeroKeyMediaClient(data_root={str(self.data_root)!r}, "
            f"hf_token={tok_state!r}, hf_tokens_count={len(self._hf_tokens)}, "
            f"image_timeout_sec={self.image_timeout_sec}, "
            f"i2v_timeout_sec={self.i2v_timeout_sec})"
        )

    @staticmethod
    def _token_health_key(token: str) -> str:
        return f"hf_tok:{_sha256_text(token)[:10]}"

    def _is_token_cooled_down(self, token: str) -> bool:
        return self._is_source_cooled_down(self._token_health_key(token))

    def _record_token_cooldown(
        self,
        token: str,
        reason: str,
        *,
        status_code: int | None = None,
        cooldown_sec: float = _QUOTA_COOLDOWN_SEC,
    ) -> None:
        key = self._token_health_key(token)
        sanitized = _sanitize_error_text(reason, self._hf_tokens)
        with self._lock:
            health = self._load_health()
            sources = health.setdefault("sources", {})
            sources[key] = {
                "cooldown_until": time.time() + max(1.0, float(cooldown_sec)),
                "cooldown_sec": float(cooldown_sec),
                "last_status": f"token_http_{status_code}" if status_code else "token_quota_cooldown",
                "last_error": sanitized,
                "updated_at": time.time(),
            }
            self._save_health(health)

    def _record_zerogpu_anon_cooldown(
        self,
        reason: str,
        *,
        cooldown_sec: float = _QUOTA_COOLDOWN_SEC,
    ) -> None:
        sanitized = _sanitize_error_text(reason, self._hf_tokens)
        with self._lock:
            health = self._load_health()
            sources = health.setdefault("sources", {})
            sources[_ZEROGPU_ANON_SOURCE] = {
                "cooldown_until": time.time() + max(1.0, float(cooldown_sec)),
                "cooldown_sec": float(cooldown_sec),
                "last_status": "zerogpu_anon_cooldown",
                "last_error": sanitized,
                "updated_at": time.time(),
            }
            self._save_health(health)

    def _cache_path(self, kind: str, key_hash: str, ext: str) -> Path:
        return self.cache_root / kind / f"{key_hash}{ext}"

    def _load_health(self) -> dict[str, Any]:
        if not self.health_path.is_file():
            return {"sources": {}, "hosts": {}}
        try:
            data = read_json(self.health_path)
        except Exception:
            return {"sources": {}, "hosts": {}}
        if not isinstance(data, dict):
            return {"sources": {}, "hosts": {}}
        data.setdefault("sources", {})
        data.setdefault("hosts", {})
        return data

    def _save_health(self, payload: dict[str, Any]) -> None:
        try:
            atomic_write_json(self.health_path, payload)
        except Exception:
            pass

    def _is_source_cooled_down(self, source_name: str) -> bool:
        with self._lock:
            health = self._load_health()
            entry = (health.get("sources") or {}).get(source_name)
            if not isinstance(entry, dict):
                return False
            until = float(entry.get("cooldown_until") or 0.0)
            return time.time() < until

    def _record_source_success(self, source_name: str) -> None:
        with self._lock:
            health = self._load_health()
            sources = health.setdefault("sources", {})
            sources[source_name] = {
                "cooldown_until": 0.0,
                "last_status": "ok",
                "last_error": "",
                "updated_at": time.time(),
            }
            self._save_health(health)

    def _record_source_failure(
        self,
        source_name: str,
        reason: str,
        *,
        is_i2v: bool = False,
        status_code: int | None = None,
        is_qa_reject: bool = False,
    ) -> None:
        sanitized = _sanitize_error_text(reason, self._hf_tokens)
        low = sanitized.lower()
        qa_only = is_qa_reject or ("visual qa gate" in low) or ("failed visual qa" in low)
        if source_name in {"ai_horde", "pollinations_flux"} and qa_only:
            cooldown = 0.0
            status_label = "qa_rejected"
        elif _is_free_limit_error(sanitized, status_code=status_code):
            cooldown = _FREE_LIMIT_COOLDOWN_SEC
            status_label = "free_limit_cooldown"
        elif source_name == "pollinations_flux" and status_code in {429, 502, 503, 504}:
            cooldown = _TRANSIENT_IMAGE_COOLDOWN_SEC
            status_label = "transient_error"
        elif _is_quota_error(sanitized, status_code=status_code):
            cooldown = _QUOTA_COOLDOWN_SEC
            status_label = "quota_cooldown"
        elif is_i2v:
            cooldown = _TRANSIENT_I2V_COOLDOWN_SEC
            status_label = "transient_error"
        else:
            cooldown = _TRANSIENT_IMAGE_COOLDOWN_SEC
            status_label = "transient_error"

        with self._lock:
            health = self._load_health()
            sources = health.setdefault("sources", {})
            sources[source_name] = {
                "cooldown_until": time.time() + cooldown if cooldown > 0 else 0.0,
                "cooldown_sec": cooldown,
                "last_status": status_label,
                "last_error": sanitized,
                "updated_at": time.time(),
            }
            self._save_health(health)

    def _is_mocked_session(self) -> bool:
        if not isinstance(self._session, requests.Session):
            return True
        for obj in (
            self._session,
            getattr(self._session, "request", None),
            getattr(self._session, "get", None),
            getattr(self._session, "post", None),
        ):
            if obj is None:
                continue
            mod = str(getattr(type(obj), "__module__", ""))
            if mod.startswith("unittest.mock") or hasattr(obj, "assert_called"):
                return True
        return False

    def _pace_host(
        self,
        url: str,
        min_spacing: float = _DEFAULT_HOST_SPACING_SEC,
        *,
        deadline: float | None = None,
    ) -> None:
        if self._is_mocked_session():
            return
        host = urlparse(url).netloc.lower() or url
        spacing = max(0.0, float(min_spacing))
        with self._lock:
            now_mono = time.monotonic()
            now_wall = time.time()
            wait = 0.0
            with _LIVE_HOST_LOCK:
                last_mono = max(
                    self._host_last_ts.get(host, 0.0),
                    _LIVE_HOST_LAST_TS.get(host, 0.0),
                )
            if last_mono > 0.0:
                wait = max(wait, spacing - (now_mono - last_mono))
            if spacing > 5.0:
                health = self._load_health()
                last_wall = float((health.get("hosts") or {}).get(host) or 0.0)
                if last_wall > 0.0:
                    wait = max(wait, spacing - (now_wall - last_wall))

            if wait > 0.0:
                if deadline is not None:
                    rem = deadline - time.monotonic()
                    if wait > max(0.0, rem - 8.0):
                        err = AIClientError(
                            f"Host spacing for {host} ({wait:.1f}s) exceeds remaining deadline"
                        )
                        if spacing > 5.0:
                            setattr(err, "status_code", 402)
                        raise err
                time.sleep(min(wait, 60.0))

            stamped_mono = time.monotonic()
            self._host_last_ts[host] = stamped_mono
            with _LIVE_HOST_LOCK:
                _LIVE_HOST_LAST_TS[host] = stamped_mono
            if spacing > 5.0:
                health = self._load_health()
                hosts = health.setdefault("hosts", {})
                hosts[host] = time.time()
                self._save_health(health)

    def _active_token(self) -> str:
        tok = getattr(self._tls, "active_hf_token", None)
        if tok is not None:
            return str(tok).strip()
        return self._hf_token

    def _auth_headers(self, use_auth: bool) -> dict[str, str]:
        tok = self._active_token()
        if use_auth and tok:
            return {"Authorization": f"Bearer {tok}"}
        return {}

    def _request_with_401_retry(
        self,
        method: str,
        url: str,
        *,
        use_auth: bool,
        timeout: float | tuple[float, float],
        pace_spacing: float = _DEFAULT_HOST_SPACING_SEC,
        **kwargs: Any,
    ) -> tuple[requests.Response, bool]:
        """Execute HTTP request; if 401 with auth header, retry once without auth when allowed."""
        extra_headers = dict(kwargs.pop("headers", {}) or {})
        tok = self._active_token()
        attempt_auth = bool(use_auth and tok)
        allow_401_anon = bool(getattr(self._tls, "retry_without_auth_on_401", True))

        self._pace_host(url, min_spacing=pace_spacing)
        headers = {**extra_headers, **self._auth_headers(attempt_auth)}
        resp = self._session.request(method, url, headers=headers, timeout=timeout, **kwargs)
        if resp.status_code == 401 and attempt_auth and allow_401_anon:
            try:
                resp.close()
            except Exception:
                pass
            attempt_auth = False
            self._pace_host(url, min_spacing=0.25)
            headers_no_auth = dict(extra_headers)
            resp = self._session.request(
                method, url, headers=headers_no_auth, timeout=timeout, **kwargs
            )
        return resp, attempt_auth

    def _gradio_fetch_info(
        self,
        base_url: str,
        *,
        use_auth: bool,
        deadline: float,
    ) -> tuple[dict[str, Any] | None, bool]:
        for path in ("/gradio_api/info", "/info"):
            rem = deadline - time.monotonic()
            if rem <= 0.2:
                break
            url = f"{base_url.rstrip('/')}{path}"
            try:
                resp, use_auth = self._request_with_401_retry(
                    "GET",
                    url,
                    use_auth=use_auth,
                    timeout=min(10.0, rem),
                    pace_spacing=0.3,
                )
                if resp.status_code == 200:
                    payload = resp.json()
                    if isinstance(payload, dict):
                        return payload, use_auth
                elif resp.status_code == 429 or _is_zerogpu_quota_error(
                    resp.text, status_code=resp.status_code
                ):
                    err = AIClientError(
                        f"Gradio info HTTP {resp.status_code} on {base_url}: "
                        f"{_sanitize_error_text(resp.text, self._hf_tokens)}"
                    )
                    setattr(err, "status_code", resp.status_code)
                    raise err
                elif resp.status_code == 401 and not bool(
                    getattr(self._tls, "retry_without_auth_on_401", True)
                ):
                    err = AIClientError(
                        f"Gradio info HTTP 401 on {base_url}: "
                        f"{_sanitize_error_text(resp.text, self._hf_tokens)}"
                    )
                    setattr(err, "status_code", 401)
                    raise err
            except AIClientError:
                raise
            except Exception:
                continue
        return None, use_auth

    def _gradio_upload_file(
        self,
        base_url: str,
        file_path: Path,
        *,
        use_auth: bool,
        deadline: float,
    ) -> tuple[dict[str, Any], bool]:
        mime, _ = mimetypes.guess_type(str(file_path))
        mime = mime or "application/octet-stream"
        file_bytes = file_path.read_bytes()
        last_err = "upload failed"
        for path in ("/gradio_api/upload", "/upload"):
            rem = deadline - time.monotonic()
            if rem <= 0.5:
                raise TimeoutError("Gradio upload deadline exceeded")
            url = f"{base_url.rstrip('/')}{path}"
            try:
                resp, use_auth = self._request_with_401_retry(
                    "POST",
                    url,
                    use_auth=use_auth,
                    timeout=min(25.0, rem),
                    pace_spacing=0.3,
                    files={"files": (file_path.name, file_bytes, mime)},
                )
                if resp.status_code == 200:
                    data = resp.json()
                    uploaded_path: str | None = None
                    if isinstance(data, list) and data:
                        first = data[0]
                        if isinstance(first, str):
                            uploaded_path = first
                        elif isinstance(first, dict) and first.get("path"):
                            uploaded_path = str(first["path"])
                    elif isinstance(data, dict) and data.get("path"):
                        uploaded_path = str(data["path"])
                    if uploaded_path:
                        return (
                            {
                                "path": uploaded_path,
                                "orig_name": file_path.name,
                                "meta": {"_type": "gradio.FileData"},
                            },
                            use_auth,
                        )
                    last_err = f"unexpected upload response: {str(data)[:120]}"
                else:
                    err = AIClientError(
                        f"Gradio upload HTTP {resp.status_code} on {base_url}: "
                        f"{_sanitize_error_text(resp.text, self._hf_tokens)}"
                    )
                    setattr(err, "status_code", resp.status_code)
                    if resp.status_code in (404, 405):
                        last_err = str(err)
                        continue
                    raise err
            except AIClientError:
                raise
            except Exception as exc:
                last_err = _sanitize_error_text(str(exc), self._hf_tokens)
        raise AIClientError(f"Gradio upload failed on {base_url}: {last_err}")

    def _build_gradio_payload(
        self,
        info: dict[str, Any] | None,
        endpoint: str,
        schema_key: str,
        params: dict[str, Any],
    ) -> list[Any]:
        ep_clean = "/" + endpoint.lstrip("/")
        ep_info: dict[str, Any] | None = None
        if isinstance(info, dict):
            named = info.get("named_endpoints") or {}
            if isinstance(named, dict):
                ep_info = named.get(ep_clean) or named.get(ep_clean.lstrip("/"))

        if isinstance(ep_info, dict) and isinstance(ep_info.get("parameters"), list) and ep_info["parameters"]:
            data: list[Any] = []
            image_filled = False
            for p in ep_info["parameters"]:
                if not isinstance(p, dict):
                    data.append(None)
                    continue
                pname = str(p.get("parameter_name") or "").strip().lower()
                plabel = str(p.get("label") or "").strip().lower()
                comp = str(p.get("component") or "").strip().lower()
                has_default = p.get("parameter_has_default", "parameter_default" in p or "default" in p)
                val = p.get("parameter_default", p.get("default")) if has_default else None

                if pname in {"prompt", "positive_prompt", "text_prompt"} or plabel == "prompt":
                    val = params.get("prompt", val)
                elif pname in {"negative_prompt", "neg_prompt"} or "negative prompt" in plabel:
                    val = params.get("negative_prompt", val if val is not None else "")
                elif pname == "randomize_seed" or "randomize seed" in plabel:
                    val = False
                elif (
                    pname in {"seed", "seed_ui", "infer_seed", "seed_textbox"}
                    or pname.startswith("seed_")
                    or pname.endswith("_seed")
                    or plabel == "seed"
                ):
                    val = _coerce_schema_value(params.get("seed", val), p, val)
                elif pname in {"width", "width_ui", "output_width"} or plabel == "width":
                    raw_w = params.get("width", val)
                    val = str(raw_w) if (schema_key == "wan_vace" and pname == "output_width") else _coerce_schema_value(raw_w, p, val)
                elif pname in {"height", "height_ui", "output_height"} or plabel == "height":
                    raw_h = params.get("height", val)
                    val = str(raw_h) if (schema_key == "wan_vace" and pname == "output_height") else _coerce_schema_value(raw_h, p, val)
                elif pname in {"duration", "duration_ui"} or plabel == "duration":
                    val = _coerce_schema_value(params.get("duration", val), p, val)
                elif pname in {"num_inference_steps", "sample_steps", "steps"} or "steps" in plabel:
                    if "steps" in params:
                        val = _coerce_schema_value(params["steps"], p, val)
                elif pname in {"guidance_scale", "ui_guidance_scale", "guide_scale", "cfg_scale"}:
                    if "guidance_scale" in params:
                        val = _coerce_schema_value(params["guidance_scale"], p, val)
                elif pname in {
                    "end_image",
                    "last_image",
                    "last_frame",
                    "target_image",
                    "end_frame",
                } or ("end" in plabel and "image" in plabel) or (
                    "last" in plabel and ("image" in plabel or "frame" in plabel)
                ):
                    if "end_image_data" in params:
                        val = params["end_image_data"]
                elif pname in {
                    "audio",
                    "audio_path",
                    "driving_audio",
                    "input_audio",
                    "speech",
                    "voice",
                } or comp == "audio":
                    if "audio_data" in params:
                        val = params["audio_data"]
                elif pname in {
                    "input_image",
                    "input_image_filepath",
                    "image",
                    "src_ref_image_1",
                    "img",
                    "start_image",
                    "first_frame",
                    "first_image",
                    "init_image",
                    "source_image",
                    "ref_image",
                }:
                    if "image_data" in params and not image_filled:
                        val = params["image_data"]
                        image_filled = True
                elif comp == "image" and "image_data" in params and not image_filled:
                    val = params["image_data"]
                    image_filled = True
                elif pname == "mode" and "mode" in params:
                    val = params["mode"]
                elif pname == "enhance_prompt" and "enhance_prompt" in params:
                    val = params["enhance_prompt"]
                elif pname == "improve_texture_flag" and "improve_texture_flag" in params:
                    val = params["improve_texture_flag"]
                elif pname == "ui_frames_to_use" and "ui_frames_to_use" in params:
                    val = params["ui_frames_to_use"]
                data.append(val)
            return data

        # Verified live fallback parameter schemas (SPEC.md §4.6.1)
        prompt = params.get("prompt", "")
        neg = params.get("negative_prompt", "")
        seed = int(params.get("seed", 42))
        w = int(params.get("width", 1280))
        h = int(params.get("height", 720))
        image_data = params.get("image_data")
        end_image_data = params.get("end_image_data")
        audio_data = params.get("audio_data")
        dur = float(params.get("duration", 4.0))

        if schema_key == "flux_schnell":
            return [prompt, seed, False, w, h, 4]
        if schema_key == "flux_dev":
            return [prompt, seed, False, w, h, 3.5, 28]
        if schema_key == "flux_merged":
            return [prompt, seed, False, w, h, 3.5, 8]
        if schema_key == "sd35_turbo":
            return [prompt, neg, seed, False, w, h, 0.0, 4]
        if schema_key == "ltx_distilled":
            return [
                prompt,
                neg or "low quality, blurry, watermark, distorted",
                image_data,
                None,
                h,
                w,
                "image-to-video",
                dur,
                9,
                seed,
                False,
                1.0,
                True,
            ]
        if schema_key == "upsampler_ltx":
            return [image_data, prompt, dur, False, seed, False, h, w]
        if schema_key == "wan_fun":
            return [image_data, prompt, neg, h, w, str(seed)]
        if schema_key == "wan_vace":
            return [image_data, prompt, seed, str(h), str(w)]
        if schema_key == "wan_s2v":
            return [image_data, audio_data, prompt, neg, dur, seed]
        if schema_key == "moda_talking_head":
            return [image_data, audio_data, prompt]
        if schema_key == "ltx2_turbo":
            return [image_data, audio_data, prompt, neg, h, w, dur, seed]
        if schema_key == "wan22_aoti":
            return [image_data, prompt, neg, dur, seed]
        if schema_key == "ltx23":
            return [image_data, prompt, neg, h, w, dur, seed]
        if schema_key == "wan22_flf":
            return [image_data, end_image_data, prompt, neg, dur, seed]
        if schema_key == "wan21_fast":
            return [image_data, prompt, neg, dur, seed]
        if schema_key == "depth_anything":
            return [image_data]
        return [prompt]

    def _gradio_call_sse(
        self,
        base_url: str,
        endpoint: str,
        data: list[Any],
        *,
        use_auth: bool,
        deadline: float,
    ) -> tuple[list[Any], bool]:
        fn_name = endpoint.lstrip("/")
        base = base_url.rstrip("/")

        event_id: str | None = None
        active_prefix = "/gradio_api/call"
        last_err = ""

        for prefix in ("/gradio_api/call", "/call"):
            rem = deadline - time.monotonic()
            if rem <= 0.3:
                raise TimeoutError("Gradio call deadline exceeded")
            call_url = f"{base}{prefix}/{fn_name}"
            resp, use_auth = self._request_with_401_retry(
                "POST",
                call_url,
                use_auth=use_auth,
                timeout=min(20.0, rem),
                pace_spacing=_DEFAULT_HOST_SPACING_SEC,
                json={"data": data},
            )
            if resp.status_code in (404, 405):
                last_err = f"HTTP {resp.status_code} on {prefix}"
                continue
            if resp.status_code >= 400:
                body_preview = _sanitize_error_text(resp.text, self._hf_tokens)
                err = AIClientError(f"HTTP {resp.status_code}: {body_preview}")
                setattr(err, "status_code", resp.status_code)
                raise err
            payload = resp.json()
            if isinstance(payload, dict) and payload.get("event_id"):
                event_id = str(payload["event_id"])
                active_prefix = prefix
                break
            if isinstance(payload, dict) and isinstance(payload.get("data"), list):
                return list(payload["data"]), use_auth
            last_err = f"Missing event_id in response: {str(payload)[:160]}"

        if event_id:
            sse_url = f"{base}{active_prefix}/{fn_name}/{event_id}"
            rem = deadline - time.monotonic()
            if rem <= 0.3:
                raise TimeoutError("Gradio SSE deadline exceeded")

            resp, use_auth = self._request_with_401_retry(
                "GET",
                sse_url,
                use_auth=use_auth,
                timeout=(min(15.0, rem), min(90.0, rem)),
                pace_spacing=0.25,
                stream=True,
                headers={"Accept": "text/event-stream"},
            )
            if resp.status_code >= 400:
                body_preview = _sanitize_error_text(resp.text, self._hf_tokens)
                err = AIClientError(f"SSE HTTP {resp.status_code}: {body_preview}")
                setattr(err, "status_code", resp.status_code)
                raise err

            current_event = "message"
            data_buf: list[str] = []

            def _handle_event(ev: str, raw_data: str) -> list[Any] | None:
                if ev == "heartbeat":
                    return None
                if ev == "complete":
                    parsed = json.loads(raw_data) if raw_data else []
                    if isinstance(parsed, list):
                        return parsed
                    return [parsed]
                if ev == "error":
                    msg = raw_data or "Gradio SSE error"
                    try:
                        parsed_err = json.loads(raw_data)
                        if isinstance(parsed_err, dict):
                            msg = str(parsed_err.get("message") or parsed_err.get("error") or parsed_err)
                        elif parsed_err is not None:
                            msg = str(parsed_err)
                    except Exception:
                        pass
                    raise AIClientError(_sanitize_error_text(msg, self._hf_tokens))
                return None

            try:
                for raw_line in resp.iter_lines(decode_unicode=True):
                    if time.monotonic() > deadline:
                        raise TimeoutError("Gradio SSE wall-clock deadline exceeded")
                    if raw_line is None:
                        continue
                    line = raw_line.strip("\r")
                    if line == "":
                        if data_buf:
                            joined = "\n".join(data_buf)
                            res = _handle_event(current_event, joined)
                            if res is not None:
                                return res, use_auth
                        current_event = "message"
                        data_buf = []
                        continue
                    if line.startswith(":"):
                        continue
                    if line.startswith("event:"):
                        current_event = line[6:].strip()
                    elif line.startswith("data:"):
                        data_buf.append(line[5:].strip())
                # Flush final frame if stream ended without trailing blank line
                if data_buf:
                    res = _handle_event(current_event, "\n".join(data_buf))
                    if res is not None:
                        return res, use_auth
            finally:
                try:
                    resp.close()
                except Exception:
                    pass
            raise AIClientError(f"Gradio SSE stream ended without complete event ({base_url})")

        # Fallback: /run/predict or /api/predict
        for legacy in ("/run/predict", "/api/predict"):
            rem = deadline - time.monotonic()
            if rem <= 0.3:
                break
            legacy_url = f"{base}{legacy}"
            resp, use_auth = self._request_with_401_retry(
                "POST",
                legacy_url,
                use_auth=use_auth,
                timeout=min(25.0, rem),
                pace_spacing=0.3,
                json={"data": data, "fn_index": 0},
            )
            if resp.status_code == 200:
                payload = resp.json()
                if isinstance(payload, dict) and isinstance(payload.get("data"), list):
                    return list(payload["data"]), use_auth
        raise AIClientError(f"Gradio endpoints unavailable on {base_url}: {last_err}")

    def _extract_file_candidates(
        self,
        items: list[Any],
        base_url: str,
        *,
        preferred_indices: tuple[int, ...] = (),
    ) -> list[str]:
        ordered: list[Any] = []
        seen_idx: set[int] = set()
        for idx in preferred_indices:
            if 0 <= idx < len(items):
                ordered.append(items[idx])
                seen_idx.add(idx)
        for idx, item in enumerate(items):
            if idx not in seen_idx:
                ordered.append(item)

        urls: list[str] = []

        def _collect(obj: Any) -> None:
            if isinstance(obj, str):
                s = obj.strip()
                if s.startswith(("http://", "https://", "data:")):
                    urls.append(s)
                elif s.startswith("/"):
                    urls.append(urljoin(base_url.rstrip("/") + "/", s.lstrip("/")))
            elif isinstance(obj, dict):
                for nested_key in ("video", "image", "value"):
                    if isinstance(obj.get(nested_key), (dict, str)):
                        _collect(obj[nested_key])
                u = obj.get("url")
                p = obj.get("path")
                if isinstance(u, str) and u.strip():
                    if u.startswith(("http://", "https://", "data:")):
                        urls.append(u.strip())
                    else:
                        urls.append(urljoin(base_url.rstrip("/") + "/", u.lstrip("/")))
                elif isinstance(p, str) and p.strip():
                    if p.startswith(("http://", "https://", "data:")):
                        urls.append(p.strip())
                    else:
                        clean_p = p.lstrip("/")
                        urls.append(f"{base_url.rstrip('/')}/gradio_api/file={clean_p}")
                        urls.append(f"{base_url.rstrip('/')}/file={clean_p}")
            elif isinstance(obj, (list, tuple)):
                for sub in obj:
                    _collect(sub)

        for elem in ordered:
            _collect(elem)
        return urls

    def _download_candidate_bytes(
        self,
        urls: list[str],
        *,
        use_auth: bool,
        deadline: float,
    ) -> bytes:
        last_err = "no downloadable candidate"
        for url in urls:
            if url.startswith("data:"):
                try:
                    _hdr, b64 = url.split(",", 1)
                    return base64.b64decode(b64)
                except Exception as exc:
                    last_err = str(exc)
                    continue
            rem = deadline - time.monotonic()
            if rem <= 0.3:
                raise TimeoutError("Download deadline exceeded")
            try:
                resp, use_auth = self._request_with_401_retry(
                    "GET",
                    url,
                    use_auth=use_auth,
                    timeout=min(30.0, rem),
                    pace_spacing=0.2,
                )
                if resp.status_code == 200 and resp.content:
                    return resp.content
                last_err = f"HTTP {resp.status_code}"
            except Exception as exc:
                last_err = _sanitize_error_text(str(exc), self._hf_tokens)
        raise AIClientError(f"Failed to download Gradio output: {last_err}")

    def _generate_via_gradio_image(
        self,
        source: dict[str, str],
        prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed: int,
        deadline: float,
    ) -> Image.Image:
        base_url = source["base_url"]
        endpoint = source["endpoint"]
        use_auth = bool(self._hf_token)

        info, use_auth = self._gradio_fetch_info(base_url, use_auth=use_auth, deadline=deadline)
        # Proportionally scale dims so max(req_w, req_h) <= 1024 and /8-aligned for Space sliders
        max_dim = 1024
        raw_w = max(64, int(width))
        raw_h = max(64, int(height))
        if max(raw_w, raw_h) > max_dim:
            scale = max_dim / float(max(raw_w, raw_h))
            scaled_w = max(256, int(round(raw_w * scale)))
            scaled_h = max(256, int(round(raw_h * scale)))
        else:
            scaled_w = max(256, raw_w)
            scaled_h = max(256, raw_h)
        req_w = max(256, min(max_dim, ((scaled_w + 7) // 8) * 8))
        req_h = max(256, min(max_dim, ((scaled_h + 7) // 8) * 8))
        data = self._build_gradio_payload(
            info,
            endpoint,
            source["schema_key"],
            {
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "seed": int(seed),
                "width": req_w,
                "height": req_h,
            },
        )
        out_items, use_auth = self._gradio_call_sse(
            base_url, endpoint, data, use_auth=use_auth, deadline=deadline
        )
        urls = self._extract_file_candidates(out_items, base_url)
        raw_bytes = self._download_candidate_bytes(urls, use_auth=use_auth, deadline=deadline)
        with Image.open(io.BytesIO(raw_bytes)) as im:
            rgb = im.convert("RGB")
        if rgb.size != (width, height):
            rgb = rgb.resize((width, height), Image.Resampling.LANCZOS)
        return rgb

    def _generate_via_ai_horde(
        self,
        prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed: int,
        deadline: float,
    ) -> Image.Image:
        req_w, req_h = _compute_horde_dims(width, height)
        base_prompt = str(prompt or "").strip()
        if "crisp intricate textures" not in base_prompt.lower():
            base_prompt = (
                f"{base_prompt}, crisp intricate textures, sharp 3d cg detail"
                if base_prompt
                else "crisp intricate textures, sharp 3d cg detail"
            )
        full_prompt = f"{base_prompt} ### {negative_prompt}" if negative_prompt else base_prompt
        payload = {
            "prompt": full_prompt,
            "params": {
                "width": req_w,
                "height": req_h,
                "steps": 24,
                "cfg_scale": 7.0,
                "seed": str(int(seed)),
                "sampler_name": "k_euler_a",
            },
            "models": [
                "FLUX.1-Schnell fp8 (Compact)",
                "AlbedoBase XL (SDXL)",
                "AlbedoBase XL 3.1",
                "Juggernaut XL",
                "Dreamshaper XL",
            ],
            "nsfw": False,
            "censor_nsfw": False,
            "r2": True,
        }
        headers = {
            "apikey": _AI_HORDE_ANON_KEY,
            "Client-Agent": "MakingMovieStudio:2.0:local",
            "Content-Type": "application/json",
        }
        rem = deadline - time.monotonic()
        if rem <= 0.5:
            raise TimeoutError("AI Horde deadline exceeded")

        self._pace_host(_AI_HORDE_BASE, min_spacing=_AI_HORDE_HOST_SPACING_SEC)
        submit = self._session.post(
            f"{_AI_HORDE_BASE}/generate/async",
            headers=headers,
            json=payload,
            timeout=min(20.0, rem),
        )
        if submit.status_code >= 400:
            err = AIClientError(f"AI Horde HTTP {submit.status_code}: {submit.text[:160]}")
            setattr(err, "status_code", submit.status_code)
            raise err
        job_id = str((submit.json() or {}).get("id") or "").strip()
        if not job_id:
            raise AIClientError("AI Horde did not return a job id")

        while True:
            rem = deadline - time.monotonic()
            if rem <= 0.5:
                raise TimeoutError("AI Horde polling deadline exceeded")
            self._pace_host(_AI_HORDE_BASE, min_spacing=2.0)
            chk = self._session.get(
                f"{_AI_HORDE_BASE}/generate/check/{job_id}",
                headers={"apikey": _AI_HORDE_ANON_KEY},
                timeout=min(15.0, rem),
            )
            if chk.status_code >= 400:
                err = AIClientError(f"AI Horde check HTTP {chk.status_code}")
                setattr(err, "status_code", chk.status_code)
                raise err
            cdata = chk.json() or {}
            if cdata.get("faulted"):
                raise AIClientError("AI Horde generation faulted")
            if cdata.get("done"):
                break
            time.sleep(min(2.0, max(0.2, deadline - time.monotonic())))

        rem = deadline - time.monotonic()
        if rem <= 0.3:
            raise TimeoutError("AI Horde status deadline exceeded")
        st = self._session.get(
            f"{_AI_HORDE_BASE}/generate/status/{job_id}",
            headers={"apikey": _AI_HORDE_ANON_KEY},
            timeout=min(20.0, rem),
        )
        if st.status_code >= 400:
            raise AIClientError(f"AI Horde status HTTP {st.status_code}")
        gens = (st.json() or {}).get("generations") or []
        if not gens or not isinstance(gens[0], dict) or not gens[0].get("img"):
            raise AIClientError("AI Horde returned no generations")
        img_ref = str(gens[0]["img"]).strip()
        if img_ref.startswith(("http://", "https://")):
            rem = deadline - time.monotonic()
            dl = self._session.get(img_ref, timeout=min(25.0, max(1.0, rem)))
            if dl.status_code != 200:
                raise AIClientError(f"AI Horde image download HTTP {dl.status_code}")
            img_bytes = dl.content
        else:
            if "," in img_ref and img_ref.startswith("data:"):
                img_ref = img_ref.split(",", 1)[1]
            img_bytes = base64.b64decode(img_ref)

        with Image.open(io.BytesIO(img_bytes)) as im:
            rgb = im.convert("RGB")
        if rgb.size != (width, height):
            rgb = rgb.resize((width, height), Image.Resampling.LANCZOS)
            rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.0, percent=45, threshold=2))
        return rgb

    def _generate_via_pollinations(
        self,
        prompt: str,
        width: int,
        height: int,
        seed: int,
        deadline: float,
    ) -> Image.Image:
        req_w, req_h = _compute_pollinations_overscan_dims(width, height)
        trimmed_prompt = _trim_pollinations_prompt(prompt, max_chars=480)
        encoded = quote(trimmed_prompt, safe="")
        last_status: int | None = None
        last_body: str = ""

        for attempt in range(4):
            model = "turbo" if (attempt == 3 and last_status in {502, 503, 504}) else "flux"
            url = (
                f"{_POLLINATIONS_BASE}{encoded}"
                f"?width={req_w}&height={req_h}&model={model}&nologo=true&seed={int(seed)}"
            )
            rem = deadline - time.monotonic()
            if rem <= 0.5:
                raise TimeoutError("Pollinations deadline exceeded")
            if attempt == 0:
                self._pace_host(
                    url,
                    min_spacing=_POLLINATIONS_HOST_SPACING_SEC,
                    deadline=deadline,
                )
            else:
                self._pace_host(url, min_spacing=0.25, deadline=deadline)
            rem = deadline - time.monotonic()
            if rem <= 0.5:
                raise TimeoutError("Pollinations deadline exceeded")
            resp = self._session.get(url, timeout=min(45.0, rem))
            if resp.status_code in {402, 429, 502, 503, 504}:
                last_status = resp.status_code
                last_body = _sanitize_error_text(resp.text, self._hf_tokens)
                if attempt < 3:
                    retry_wait = _parse_retry_after_sec(last_body)
                    if retry_wait is None:
                        retry_wait = 45.0 if resp.status_code == 402 else 12.0
                    rem_after = deadline - time.monotonic()
                    sleep_s = min(retry_wait + 2.0, rem_after - 8.0)
                    can_sleep = sleep_s > 0.0 and (rem_after - sleep_s) >= 8.0
                    if resp.status_code == 402 and retry_wait > (rem_after - 8.0):
                        can_sleep = False
                    if can_sleep:
                        time.sleep(sleep_s)
                        continue
                err = AIClientError(f"Pollinations HTTP {resp.status_code}: {last_body}")
                setattr(err, "status_code", resp.status_code)
                raise err
            if resp.status_code >= 400:
                body_text = _sanitize_error_text(resp.text, self._hf_tokens)
                err = AIClientError(f"Pollinations HTTP {resp.status_code}: {body_text}")
                setattr(err, "status_code", resp.status_code)
                raise err
            ctype = str(resp.headers.get("Content-Type") or "").lower()
            if ctype and not ctype.startswith("image/"):
                raise AIClientError(f"Pollinations unexpected Content-Type: {ctype}")
            with Image.open(io.BytesIO(resp.content)) as im:
                cropped = _crop_pollinations_overscan(im, width, height, req_w, req_h)
            return cropped

        err = AIClientError(
            f"Pollinations HTTP {last_status or 503}: {last_body or 'unavailable'}"
        )
        setattr(err, "status_code", last_status or 503)
        raise err

    def _run_image_source_pass(
        self,
        sources: tuple[dict[str, str], ...] | list[dict[str, str]],
        *,
        prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed_val: int,
        dst: Path,
        cache_file: Path,
        errors: list[str],
    ) -> tuple[Path, str] | None:
        for source in sources:
            sname = source["name"]
            if self._is_source_cooled_down(sname):
                errors.append(f"{sname}: cooldown")
                continue

            deadline = time.monotonic() + self.image_timeout_sec
            try:
                kind = source["kind"]
                if kind == "gradio":
                    img = self._generate_via_gradio_image(
                        source, prompt, negative_prompt, width, height, seed_val, deadline
                    )
                elif kind == "ai_horde":
                    img = self._generate_via_ai_horde(
                        prompt, negative_prompt, width, height, seed_val, deadline
                    )
                elif kind == "pollinations":
                    img = self._generate_via_pollinations(
                        prompt, width, height, seed_val, deadline
                    )
                else:
                    continue

                with tempfile.NamedTemporaryFile(
                    dir=str(dst.parent),
                    prefix=".ai_img_",
                    suffix=".png",
                    delete=False,
                ) as fh:
                    tmp_png = Path(fh.name)
                try:
                    img.convert("RGB").save(tmp_png, format="PNG")
                    check_image_quality(tmp_png, context=sname)
                    self.cache_root.joinpath("images").mkdir(parents=True, exist_ok=True)
                    _atomic_copy_file(tmp_png, cache_file)
                    os.replace(tmp_png, dst)
                except Exception:
                    if tmp_png.exists():
                        try:
                            tmp_png.unlink()
                        except OSError:
                            pass
                    raise

                self._record_source_success(sname)
                return dst, sname
            except Exception as exc:
                status_code = getattr(exc, "status_code", None)
                msg = _sanitize_error_text(str(exc), self._hf_tokens)
                errors.append(f"{sname}: {msg}")
                self._record_source_failure(
                    sname,
                    msg,
                    is_i2v=False,
                    status_code=status_code,
                    is_qa_reject=isinstance(exc, VisualQualityError),
                )
        return None

    def generate_image(
        self,
        prompt: str,
        out_path: Path | str,
        *,
        width: int = 1280,
        height: int = 720,
        seed: int = 42,
        negative_prompt: str = "",
        force_reroll: bool = False,
    ) -> tuple[Path, str]:
        """Generate a QA-verified 3D CG image through the 6-source 0-Key AI waterfall."""
        dst = Path(out_path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        w = max(64, int(width))
        h = max(64, int(height))

        effective_seed = int(seed)
        if force_reroll:
            effective_seed = (
                abs(effective_seed) + (time.monotonic_ns() % 999983) + 1
            ) % 2147483647

        cache_key = _sha256_text(
            json.dumps(
                {
                    "v": 2,
                    "prompt": prompt,
                    "negative_prompt": negative_prompt,
                    "width": w,
                    "height": h,
                    "seed": int(seed),
                },
                sort_keys=True,
                ensure_ascii=False,
            )
        )
        cache_file = self._cache_path("images", cache_key, ".png")

        if not force_reroll and cache_file.is_file():
            try:
                check_image_quality(cache_file, context=f"cache:{cache_file.name}")
                _atomic_copy_file(cache_file, dst)
                return dst, "ai_cache"
            except Exception:
                pass

        errors: list[str] = []
        hit = self._run_image_source_pass(
            _IMAGE_SOURCES,
            prompt=prompt,
            negative_prompt=negative_prompt,
            width=w,
            height=h,
            seed_val=effective_seed,
            dst=dst,
            cache_file=cache_file,
            errors=errors,
        )
        if hit is not None:
            return hit

        # Up to 3 live retry passes over resilient generative sources (never in mocked unit tests)
        if not self._is_mocked_session():
            retry_sources = [
                s for s in _IMAGE_SOURCES if s["name"] in {"ai_horde", "pollinations_flux"}
            ]
            for live_pass in range(1, 4):
                health = self._load_health()
                sources_map = health.get("sources") or {}
                short_cooldowns: list[float] = []
                now_wall = time.time()
                for s in retry_sources:
                    entry = sources_map.get(s["name"])
                    if not isinstance(entry, dict):
                        short_cooldowns.append(0.0)
                        continue
                    cd_sec = float(entry.get("cooldown_sec") or 0.0)
                    if cd_sec >= _QUOTA_COOLDOWN_SEC:
                        continue
                    rem_cd = max(0.0, float(entry.get("cooldown_until") or 0.0) - now_wall)
                    short_cooldowns.append(rem_cd)

                if not short_cooldowns:
                    break
                min_short_cooldown = min(short_cooldowns)
                wait_sec = min(max(12.0, min_short_cooldown + 1.0), 48.0)
                time.sleep(wait_sec)
                hit_retry = self._run_image_source_pass(
                    retry_sources,
                    prompt=prompt,
                    negative_prompt=negative_prompt,
                    width=w,
                    height=h,
                    seed_val=effective_seed + 101 * live_pass,
                    dst=dst,
                    cache_file=cache_file,
                    errors=errors,
                )
                if hit_retry is not None:
                    return hit_retry

        raise AIClientError(
            "All 6 0-Key AI image sources failed or failed Visual QA Gate: "
            + " | ".join(errors)
        )

    def generate_i2v(
        self,
        image_path: Path | str,
        prompt: str,
        out_path: Path | str,
        *,
        target_duration_sec: float = 12.0,
        width: int = 1280,
        height: int = 720,
        seed: int = 42,
        force_reroll: bool = False,
    ) -> tuple[Path | None, str]:
        """Generate an AI Image-to-Video clip across 4 free Spaces, post-processed & QA-gated."""
        src_img = Path(image_path)
        dst = Path(out_path)
        if not src_img.is_file():
            return None, "i2v_unavailable_fallback_depth3d"

        w = max(64, int(width))
        h = max(64, int(height))
        target_dur = max(1.0, float(target_duration_sec))
        effective_seed = int(seed)
        if force_reroll:
            effective_seed = (
                abs(effective_seed) + (time.monotonic_ns() % 999983) + 1
            ) % 2147483647

        img_hash = _sha256_file(src_img)
        cache_key = _sha256_text(
            json.dumps(
                {
                    "v": 2,
                    "img_hash": img_hash,
                    "prompt": prompt,
                    "dur": round(target_dur, 2),
                    "width": w,
                    "height": h,
                    "seed": int(seed),
                },
                sort_keys=True,
                ensure_ascii=False,
            )
        )
        cache_file = self._cache_path("videos", cache_key, ".mp4")

        if not force_reroll and cache_file.is_file():
            try:
                check_video_segment_quality(cache_file, context=f"cache:{cache_file.name}")
                _atomic_copy_file(cache_file, dst)
                return dst, "ai_cache_i2v"
            except Exception:
                pass

        i2v_w, i2v_h = _compute_i2v_space_dims(w, h)
        i2v_dur = min(5.0, max(2.0, min(target_dur, 5.0)))

        # Prepare a Space-safe /32-aligned resized copy for upload so ZeroGPU memory stays bounded
        with tempfile.TemporaryDirectory(prefix="mm_i2v_") as tmp:
            tmp_dir = Path(tmp)
            upload_png = tmp_dir / "input_i2v.png"
            with Image.open(src_img) as im:
                im.convert("RGB").resize((i2v_w, i2v_h), Image.Resampling.LANCZOS).save(
                    upload_png, format="PNG"
                )

            for source in _I2V_SOURCES:
                sname = source["name"]
                if self._is_source_cooled_down(sname):
                    continue

                base_url = source["base_url"]
                endpoint = source["endpoint"]
                deadline = time.monotonic() + self.i2v_timeout_sec
                use_auth = bool(self._hf_token)

                try:
                    info, use_auth = self._gradio_fetch_info(
                        base_url, use_auth=use_auth, deadline=deadline
                    )
                    image_data, use_auth = self._gradio_upload_file(
                        base_url, upload_png, use_auth=use_auth, deadline=deadline
                    )
                    data = self._build_gradio_payload(
                        info,
                        endpoint,
                        source["schema_key"],
                        {
                            "prompt": prompt,
                            "negative_prompt": "blurry, distorted, static frame, watermark, text",
                            "image_data": image_data,
                            "width": i2v_w,
                            "height": i2v_h,
                            "duration": i2v_dur,
                            "seed": effective_seed,
                            "mode": "image-to-video",
                            "ui_frames_to_use": 9,
                            "enhance_prompt": False,
                            "improve_texture_flag": True,
                        },
                    )
                    out_items, use_auth = self._gradio_call_sse(
                        base_url, endpoint, data, use_auth=use_auth, deadline=deadline
                    )
                    urls = self._extract_file_candidates(out_items, base_url)
                    raw_bytes = self._download_candidate_bytes(
                        urls, use_auth=use_auth, deadline=deadline
                    )

                    raw_mp4 = tmp_dir / "raw_i2v.mp4"
                    raw_mp4.write_bytes(raw_bytes)
                    processed_mp4 = tmp_dir / "processed_i2v.mp4"
                    _postprocess_i2v_clip(
                        raw_mp4,
                        processed_mp4,
                        width=w,
                        height=h,
                        target_duration_sec=target_dur,
                    )
                    check_video_segment_quality(processed_mp4, context=sname)
                    self.cache_root.joinpath("videos").mkdir(parents=True, exist_ok=True)
                    _atomic_copy_file(processed_mp4, cache_file)
                    _atomic_copy_file(processed_mp4, dst)
                    self._record_source_success(sname)
                    return dst, sname
                except Exception as exc:
                    status_code = getattr(exc, "status_code", None)
                    msg = _sanitize_error_text(str(exc), self._hf_tokens)
                    self._record_source_failure(
                        sname, msg, is_i2v=True, status_code=status_code
                    )

        return None, "i2v_unavailable_fallback_depth3d"

    @staticmethod
    def _info_accepts_param(
        info: dict[str, Any] | None,
        endpoint: str,
        names: set[str],
        *,
        component: str = "",
    ) -> bool:
        if not isinstance(info, dict):
            return False
        ep_clean = "/" + endpoint.lstrip("/")
        named = info.get("named_endpoints") or {}
        if not isinstance(named, dict):
            return False
        ep_info = named.get(ep_clean) or named.get(ep_clean.lstrip("/"))
        if not isinstance(ep_info, dict):
            return False
        params = ep_info.get("parameters")
        if not isinstance(params, list):
            return False
        for p in params:
            if not isinstance(p, dict):
                continue
            pname = str(p.get("parameter_name") or "").strip().lower()
            comp = str(p.get("component") or "").strip().lower()
            if pname in names or (component and comp == component.lower()):
                return True
        return False

    def _run_shot_space_once(
        self,
        source: dict[str, str],
        *,
        tmp_dir: Path,
        upload_png: Path,
        upload_end_png: Path | None,
        audio_file: Path | None,
        prompt: str,
        i2v_w: int,
        i2v_h: int,
        i2v_dur: float,
        effective_seed: int,
        out_w: int,
        out_h: int,
        target_dur: float,
        fps: int,
        enforce_qa: bool,
        use_auth: bool,
    ) -> Path:
        base_url = source["base_url"]
        endpoint = source["endpoint"]
        schema_key = source["schema_key"]
        sname = source["name"]
        deadline = time.monotonic() + self.i2v_timeout_sec

        info, use_auth = self._gradio_fetch_info(
            base_url, use_auth=use_auth, deadline=deadline
        )
        image_data, use_auth = self._gradio_upload_file(
            base_url, upload_png, use_auth=use_auth, deadline=deadline
        )

        payload_params: dict[str, Any] = {
            "prompt": prompt,
            "negative_prompt": "blurry, distorted, static frame, watermark, text",
            "image_data": image_data,
            "width": i2v_w,
            "height": i2v_h,
            "duration": i2v_dur,
            "seed": effective_seed,
            "mode": "image-to-video",
            "ui_frames_to_use": 9,
            "enhance_prompt": False,
            "improve_texture_flag": True,
        }

        wants_end = schema_key == "wan22_flf" or self._info_accepts_param(
            info, endpoint, {"end_image", "last_image", "last_frame", "target_image", "end_frame"}
        )
        if wants_end and upload_end_png is not None and upload_end_png.is_file():
            end_data, use_auth = self._gradio_upload_file(
                base_url, upload_end_png, use_auth=use_auth, deadline=deadline
            )
            payload_params["end_image_data"] = end_data

        wants_audio = schema_key in {"wan_s2v", "moda_talking_head", "ltx2_turbo"} or self._info_accepts_param(
            info,
            endpoint,
            {"audio", "audio_path", "driving_audio", "input_audio", "speech", "voice"},
            component="audio",
        )
        if wants_audio and audio_file is not None and audio_file.is_file():
            audio_data, use_auth = self._gradio_upload_file(
                base_url, audio_file, use_auth=use_auth, deadline=deadline
            )
            payload_params["audio_data"] = audio_data

        data = self._build_gradio_payload(info, endpoint, schema_key, payload_params)
        out_items, use_auth = self._gradio_call_sse(
            base_url, endpoint, data, use_auth=use_auth, deadline=deadline
        )
        urls = self._extract_file_candidates(out_items, base_url)
        raw_bytes = self._download_candidate_bytes(
            urls, use_auth=use_auth, deadline=deadline
        )
        raw_mp4 = tmp_dir / f"raw_{schema_key}.mp4"
        raw_mp4.write_bytes(raw_bytes)
        processed_mp4 = tmp_dir / f"proc_{schema_key}.mp4"
        _postprocess_shot_clip_1x(
            raw_mp4,
            processed_mp4,
            width=out_w,
            height=out_h,
            target_duration_sec=target_dur,
            fps=fps,
        )
        check_video_segment_quality(processed_mp4, context=sname)
        if enforce_qa:
            check_non_rigid_video_motion(processed_mp4, context=sname)
        return processed_mp4

    def generate_shot_i2v(
        self,
        prompt: str,
        out_path: Path | str,
        *,
        first_frame_path: Path | str | None = None,
        end_image_path: Path | str | None = None,
        audio_path: Path | str | None = None,
        motion_kind: str = "action_motion",
        target_duration_sec: float = 4.0,
        width: int = 1280,
        height: int = 720,
        fps: int = 30,
        seed: int = 42,
        force_reroll: bool = False,
        enforce_qa: bool = True,
    ) -> tuple[Path | None, str]:
        """Generate a V3 1.0x generative-motion shot clip with multi-HF-token rotation and ZeroGPU fast-fail."""
        # Fast-fail BEFORE any HTTP calls when anonymous ZeroGPU quota is already in cooldown
        if not self._hf_tokens and self._is_source_cooled_down(_ZEROGPU_ANON_SOURCE):
            return None, "hf_zerogpu_anon_cooldown"

        if self._hf_tokens and all(self._is_token_cooled_down(t) for t in self._hf_tokens):
            return None, "hf_all_tokens_cooled_down"

        dst = Path(out_path)
        w = max(64, int(width))
        h = max(64, int(height))
        out_fps = max(12, int(fps))
        target_dur = max(0.3, float(target_duration_sec))
        effective_seed = int(seed)
        if force_reroll:
            effective_seed = (
                abs(effective_seed) + (time.monotonic_ns() % 999983) + 1
            ) % 2147483647

        src_first = Path(first_frame_path) if first_frame_path else None
        src_end = Path(end_image_path) if end_image_path else None
        src_audio = Path(audio_path) if audio_path else None
        if src_end is not None and not src_end.is_file():
            src_end = None
        if src_audio is not None and not src_audio.is_file():
            src_audio = None

        img_hash = _sha256_file(src_first) if (src_first is not None and src_first.is_file()) else ""
        end_hash = _sha256_file(src_end) if src_end is not None else ""
        aud_hash = _sha256_file(src_audio) if src_audio is not None else ""

        cache_key = _sha256_text(
            json.dumps(
                {
                    "v": 3,
                    "motion_kind": str(motion_kind or "action_motion"),
                    "img_hash": img_hash,
                    "end_hash": end_hash,
                    "aud_hash": aud_hash,
                    "prompt": prompt,
                    "dur": round(target_dur, 3),
                    "width": w,
                    "height": h,
                    "fps": out_fps,
                    "seed": int(seed),
                },
                sort_keys=True,
                ensure_ascii=False,
            )
        )
        cache_file = self._cache_path("shot_videos", cache_key, ".mp4")
        if not force_reroll and img_hash and cache_file.is_file():
            try:
                check_video_segment_quality(cache_file, context=f"cache:{cache_file.name}")
                if enforce_qa:
                    check_non_rigid_video_motion(cache_file, context=f"cache:{cache_file.name}")
                _atomic_copy_file(cache_file, dst)
                return dst, "ai_cache_shot_i2v"
            except Exception:
                pass

        i2v_w, i2v_h = _compute_i2v_space_dims(w, h)
        i2v_dur = min(5.5, max(2.0, min(target_dur, 5.5)))

        is_dialogue = str(motion_kind or "").strip().lower() in {
            "dialogue_speaking",
            "dialogue",
            "talking_head",
            "lip_sync",
        }
        ordered_sources: list[dict[str, str]] = []
        seen_names: set[str] = set()
        if is_dialogue:
            primary_list = list(_DIALOGUE_VIDEO_SPACES) + list(_ACTION_I2V_SPACES)
        else:
            primary_list = list(_ACTION_I2V_SPACES)
            if src_end is not None:
                primary_list.sort(
                    key=lambda s: 0 if s["schema_key"] == "wan22_flf" else 1
                )
        for src_item in primary_list:
            if src_item["name"] not in seen_names:
                seen_names.add(src_item["name"])
                ordered_sources.append(src_item)

        with tempfile.TemporaryDirectory(prefix="mm_shot_i2v_") as tmp:
            tmp_dir = Path(tmp)
            if src_first is None or not src_first.is_file():
                seed_png = tmp_dir / "seed_first_frame.png"
                try:
                    self.generate_image(
                        prompt,
                        seed_png,
                        width=w,
                        height=h,
                        seed=effective_seed,
                        force_reroll=force_reroll,
                    )
                    src_first = seed_png
                except Exception:
                    return None, "hf_seed_image_failed"

            upload_png = tmp_dir / "input_first_frame.png"
            with Image.open(src_first) as im:
                im.convert("RGB").resize((i2v_w, i2v_h), Image.Resampling.LANCZOS).save(
                    upload_png, format="PNG"
                )

            upload_end_png: Path | None = None
            if src_end is not None:
                upload_end_png = tmp_dir / "input_end_frame.png"
                with Image.open(src_end) as im_e:
                    im_e.convert("RGB").resize((i2v_w, i2v_h), Image.Resampling.LANCZOS).save(
                        upload_end_png, format="PNG"
                    )

            for source in ordered_sources:
                sname = source["name"]
                if self._is_source_cooled_down(sname):
                    continue

                if self._hf_tokens:
                    any_token_tried = False
                    for token in self._hf_tokens:
                        if self._is_token_cooled_down(token):
                            continue
                        any_token_tried = True
                        prev_tok = getattr(self._tls, "active_hf_token", None)
                        prev_retry = getattr(self._tls, "retry_without_auth_on_401", True)
                        self._tls.active_hf_token = token
                        self._tls.retry_without_auth_on_401 = False
                        try:
                            processed_mp4 = self._run_shot_space_once(
                                source,
                                tmp_dir=tmp_dir,
                                upload_png=upload_png,
                                upload_end_png=upload_end_png,
                                audio_file=src_audio,
                                prompt=prompt,
                                i2v_w=i2v_w,
                                i2v_h=i2v_h,
                                i2v_dur=i2v_dur,
                                effective_seed=effective_seed,
                                out_w=w,
                                out_h=h,
                                target_dur=target_dur,
                                fps=out_fps,
                                enforce_qa=enforce_qa,
                                use_auth=True,
                            )
                            self.cache_root.joinpath("shot_videos").mkdir(parents=True, exist_ok=True)
                            _atomic_copy_file(processed_mp4, cache_file)
                            _atomic_copy_file(processed_mp4, dst)
                            self._record_source_success(sname)
                            return dst, sname
                        except Exception as exc:
                            status_code = getattr(exc, "status_code", None)
                            msg = _sanitize_error_text(str(exc), self._hf_tokens)
                            if _is_token_auth_or_quota_error(msg, status_code=status_code):
                                self._record_token_cooldown(token, msg, status_code=status_code)
                                continue
                            self._record_source_failure(
                                sname,
                                msg,
                                is_i2v=True,
                                status_code=status_code,
                                is_qa_reject=isinstance(exc, VisualQualityError),
                            )
                            break
                        finally:
                            self._tls.active_hf_token = prev_tok
                            self._tls.retry_without_auth_on_401 = prev_retry

                    if not any_token_tried or all(
                        self._is_token_cooled_down(t) for t in self._hf_tokens
                    ):
                        return None, "hf_all_tokens_cooled_down"
                else:
                    prev_tok = getattr(self._tls, "active_hf_token", None)
                    prev_retry = getattr(self._tls, "retry_without_auth_on_401", True)
                    self._tls.active_hf_token = ""
                    self._tls.retry_without_auth_on_401 = True
                    try:
                        processed_mp4 = self._run_shot_space_once(
                            source,
                            tmp_dir=tmp_dir,
                            upload_png=upload_png,
                            upload_end_png=upload_end_png,
                            audio_file=src_audio,
                            prompt=prompt,
                            i2v_w=i2v_w,
                            i2v_h=i2v_h,
                            i2v_dur=i2v_dur,
                            effective_seed=effective_seed,
                            out_w=w,
                            out_h=h,
                            target_dur=target_dur,
                            fps=out_fps,
                            enforce_qa=enforce_qa,
                            use_auth=False,
                        )
                        self.cache_root.joinpath("shot_videos").mkdir(parents=True, exist_ok=True)
                        _atomic_copy_file(processed_mp4, cache_file)
                        _atomic_copy_file(processed_mp4, dst)
                        self._record_source_success(sname)
                        return dst, sname
                    except Exception as exc:
                        status_code = getattr(exc, "status_code", None)
                        msg = _sanitize_error_text(str(exc), self._hf_tokens)
                        if (
                            ".hf.space" in source["base_url"].lower()
                            and _is_zerogpu_quota_error(msg, status_code=status_code)
                        ):
                            self._record_zerogpu_anon_cooldown(msg)
                            return None, "hf_zerogpu_anon_cooldown"
                        self._record_source_failure(
                            sname,
                            msg,
                            is_i2v=True,
                            status_code=status_code,
                            is_qa_reject=isinstance(exc, VisualQualityError),
                        )
                    finally:
                        self._tls.active_hf_token = prev_tok
                        self._tls.retry_without_auth_on_401 = prev_retry

        return None, "hf_shot_i2v_unavailable"

    def estimate_depth(
        self,
        image_path: Path | str,
        out_path: Path | str,
        *,
        width: int = 1280,
        height: int = 720,
    ) -> tuple[Path, str]:
        """Estimate 3D depth map via Depth-Anything-V2 Spaces with instant smooth local fallback."""
        src_img = Path(image_path)
        dst = Path(out_path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        w = max(64, int(width))
        h = max(64, int(height))

        if not src_img.is_file():
            estimate_local_depth_map(src_img, dst, width=w, height=h)
            return dst, "local_depth_smooth"

        img_hash = _sha256_file(src_img)
        cache_key = _sha256_text(
            json.dumps({"v": 2, "img_hash": img_hash, "w": w, "h": h}, sort_keys=True)
        )
        cache_file = self._cache_path("depth", cache_key, ".png")
        if cache_file.is_file():
            try:
                with Image.open(cache_file) as im:
                    if im.size == (w, h):
                        _atomic_copy_file(cache_file, dst)
                        return dst, "ai_cache_depth"
            except Exception:
                pass

        for source in _DEPTH_SOURCES:
            sname = source["name"]
            if self._is_source_cooled_down(sname):
                continue

            base_url = source["base_url"]
            endpoint = source["endpoint"]
            deadline = time.monotonic() + min(45.0, self.image_timeout_sec)
            use_auth = bool(self._hf_token)

            try:
                info, use_auth = self._gradio_fetch_info(
                    base_url, use_auth=use_auth, deadline=deadline
                )
                image_data, use_auth = self._gradio_upload_file(
                    base_url, src_img, use_auth=use_auth, deadline=deadline
                )
                data = self._build_gradio_payload(
                    info, endpoint, source["schema_key"], {"image_data": image_data}
                )
                out_items, use_auth = self._gradio_call_sse(
                    base_url, endpoint, data, use_auth=use_auth, deadline=deadline
                )
                # Prefer 2nd/3rd item (grayscale depth map / 16-bit raw) per SPEC.md §4.6.1
                urls = self._extract_file_candidates(
                    out_items, base_url, preferred_indices=(1, 2, 0)
                )
                raw_bytes = self._download_candidate_bytes(
                    urls, use_auth=use_auth, deadline=deadline
                )
                with Image.open(io.BytesIO(raw_bytes)) as im:
                    gray = im.convert("L")
                    if gray.size != (w, h):
                        gray = gray.resize((w, h), Image.Resampling.LANCZOS)
                arr = np.asarray(gray, dtype=np.float32)
                if float(arr.std()) < 3.0:
                    raise AIClientError("Depth map returned nearly flat image")

                tmp_png = dst.parent / f".{dst.name}.tmp.png"
                try:
                    gray.save(tmp_png, format="PNG")
                    self.cache_root.joinpath("depth").mkdir(parents=True, exist_ok=True)
                    _atomic_copy_file(tmp_png, cache_file)
                    os.replace(tmp_png, dst)
                except Exception:
                    if tmp_png.exists():
                        try:
                            tmp_png.unlink()
                        except OSError:
                            pass
                    raise

                self._record_source_success(sname)
                return dst, sname
            except Exception as exc:
                status_code = getattr(exc, "status_code", None)
                msg = _sanitize_error_text(str(exc), self._hf_tokens)
                self._record_source_failure(
                    sname, msg, is_i2v=False, status_code=status_code
                )

        estimate_local_depth_map(src_img, dst, width=w, height=h)
        self.cache_root.joinpath("depth").mkdir(parents=True, exist_ok=True)
        try:
            _atomic_copy_file(dst, cache_file)
        except Exception:
            pass
        return dst, "local_depth_smooth"


__all__ = [
    "AIClientError",
    "ZeroKeyMediaClient",
    "estimate_local_depth_map",
]
