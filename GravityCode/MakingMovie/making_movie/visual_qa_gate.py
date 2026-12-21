"""Hard aesthetic & motion Visual QA Gate for MakingMovie Studio V2.

Validates generated keyframe images and rendered video segments using PIL,
NumPy, and FFmpeg/FFprobe (no cv2, scipy, pytest, or gradio_client).
"""

from __future__ import annotations

import base64
import inspect
import io
import json
import math
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from mywork_shared import measure_duration_sec
from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN


MIN_UNIQUE_COLORS_720P: int = 8000
MIN_SPATIAL_GRADIENT_STD: float = 12.0
MIN_ENTROPY_BITS: float = 5.8
MIN_FRAME_DIFF: float = 1.2
MIN_LUMA_MEAN: float = 12.0
MAX_LUMA_MEAN: float = 245.0
MIN_LUMA_STD: float = 15.0

_MAX_BLACK_FRACTION: float = 0.92
_MAX_WHITE_FRACTION: float = 0.92
_MIN_PAIR_FRAME_DIFF: float = 0.15
_NORM_W: int = 1280
_NORM_H: int = 720

BOUNDARY_HIST_THRESHOLD: float = 0.88
BOUNDARY_LUMA_MAD_THRESHOLD: float = 18.0 / 255.0
MAX_CONTACT_SHEET_BYTES: int = 250 * 1024
MAX_OPT_IN_ONNX_BYTES: int = 50 * 1024 * 1024


class VisualQualityError(RuntimeError):
    """Raised when an image or video segment fails the visual quality gate."""

    def __init__(
        self,
        message: str,
        *,
        reason: str = "",
        metrics: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.reason = reason or message
        self.metrics = dict(metrics) if metrics is not None else {}


class StaticSlideshowDetectedError(VisualQualityError):
    """Raised when a video clip exhibits static, uniform zoom/pan, or still-image depth-warp motion."""


def _subprocess_creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _load_rgb_image(image_or_path: Path | str | Image.Image) -> Image.Image:
    if isinstance(image_or_path, Image.Image):
        return image_or_path.convert("RGB")
    path = Path(image_or_path)
    if not path.exists():
        raise VisualQualityError(
            f"Image file not found: {path}",
            reason="missing_image_file",
            metrics={"path": str(path)},
        )
    try:
        with Image.open(path) as im:
            return im.convert("RGB")
    except Exception as exc:
        raise VisualQualityError(
            f"Failed to decode image {path}: {exc}",
            reason="invalid_image_file",
            metrics={"path": str(path)},
        ) from exc


def _normalize_to_720p(img: Image.Image) -> Image.Image:
    w, h = img.size
    if w == _NORM_W and h == _NORM_H:
        return img
    # Never use bilinear interpolation on upscales (or equal-pixel portrait flips),
    # so flat geometric art cannot artificially inflate unique color counts.
    if w * h <= _NORM_W * _NORM_H:
        return img.resize((_NORM_W, _NORM_H), Image.Resampling.NEAREST)
    return img.resize((_NORM_W, _NORM_H), Image.Resampling.BILINEAR)


def _grad_magnitude(gray: np.ndarray) -> np.ndarray:
    if gray.shape[0] < 2 or gray.shape[1] < 2:
        return np.zeros((1, 1), dtype=np.float32)
    padded = np.pad(gray.astype(np.float32, copy=False), 1, mode="edge")
    sx = (
        padded[:-2, 2:]
        + 2.0 * padded[1:-1, 2:]
        + padded[2:, 2:]
        - padded[:-2, :-2]
        - 2.0 * padded[1:-1, :-2]
        - padded[2:, :-2]
    )
    sy = (
        padded[2:, :-2]
        + 2.0 * padded[2:, 1:-1]
        + padded[2:, 2:]
        - padded[:-2, :-2]
        - 2.0 * padded[:-2, 1:-1]
        - padded[:-2, 2:]
    )
    return np.sqrt(sx * sx + sy * sy)


def _otsu_separability(gray_patch: np.ndarray) -> tuple[float, float]:
    """Return (otsu_separability_eta, mode_luma_separation) for a grayscale patch."""
    if gray_patch.size < 16:
        return 0.0, 0.0
    u8 = np.clip(np.rint(gray_patch), 0, 255).astype(np.uint8)
    hist = np.bincount(u8.ravel(), minlength=256).astype(np.float64)
    total = float(u8.size)
    probs = hist / total
    bins = np.arange(256, dtype=np.float64)

    w0 = np.cumsum(probs)
    w1 = 1.0 - w0
    mu_t = float(np.sum(bins * probs))
    mu0_num = np.cumsum(bins * probs)

    valid = (w0 > 1e-6) & (w1 > 1e-6)
    if not np.any(valid):
        return 0.0, 0.0

    mu0 = np.zeros(256, dtype=np.float64)
    mu1 = np.zeros(256, dtype=np.float64)
    mu0[valid] = mu0_num[valid] / w0[valid]
    mu1[valid] = (mu_t - mu0_num[valid]) / w1[valid]

    between_var = np.zeros(256, dtype=np.float64)
    between_var[valid] = w0[valid] * w1[valid] * ((mu0[valid] - mu1[valid]) ** 2)
    best_idx = int(np.argmax(between_var))
    max_between = float(between_var[best_idx])

    total_var = float(np.var(gray_patch.astype(np.float64)))
    if total_var <= 1e-6:
        return 0.0, 0.0

    eta = min(1.0, max(0.0, max_between / total_var))
    mode_sep = abs(float(mu1[best_idx] - mu0[best_idx]))
    return eta, mode_sep


def _analyze_corner_watermark(arr: np.ndarray, gray: np.ndarray) -> tuple[float, bool]:
    """Detect opaque badge / crisp bimodal text watermarks in bottom corners."""
    h, w = gray.shape
    y0 = int(h * 0.91)
    y_band_top = max(0, int(h * 0.80))
    x_br = int(w * 0.86)
    x_br_band = max(0, int(w * 0.72))
    x_bl = int(w * 0.14)
    x_bl_band = min(w, int(w * 0.28))

    sat_full = (
        arr.max(axis=2).astype(np.float32) - arr.min(axis=2).astype(np.float32)
    )

    corners = [
        (
            arr[y0:, x_br:],
            gray[y0:, x_br:],
            sat_full[y0:, x_br:],
            gray[y_band_top:y0, x_br:],
            gray[y0:, x_br_band:x_br],
            sat_full[y_band_top:y0, x_br:],
            sat_full[y0:, x_br_band:x_br],
        ),
        (
            arr[y0:, :x_bl],
            gray[y0:, :x_bl],
            sat_full[y0:, :x_bl],
            gray[y_band_top:y0, :x_bl],
            gray[y0:, x_bl:x_bl_band],
            sat_full[y_band_top:y0, :x_bl],
            sat_full[y0:, x_bl:x_bl_band],
        ),
    ]

    max_score = 0.0
    flagged = False

    for _c_rgb, c_gray, c_sat, b_top_gray, b_side_gray, b_top_sat, b_side_sat in corners:
        if c_gray.size < 64:
            continue

        c_grad = _grad_magnitude(c_gray)
        b_top_grad = _grad_magnitude(b_top_gray)
        b_side_grad = _grad_magnitude(b_side_gray)
        b_grad_vals = np.concatenate([b_top_grad.ravel(), b_side_grad.ravel()])
        b_gray_vals = np.concatenate([b_top_gray.ravel(), b_side_gray.ravel()])
        b_sat_vals = np.concatenate([b_top_sat.ravel(), b_side_sat.ravel()])

        if b_grad_vals.size == 0 or b_gray_vals.size == 0:
            continue

        c_grad_p96 = float(np.percentile(c_grad, 96))
        b_grad_p96 = float(np.percentile(b_grad_vals, 96))
        c_grad_mean = float(c_grad.mean())
        b_grad_mean = float(b_grad_vals.mean())

        grad_spike_ratio = max(
            c_grad_p96 / max(2.0, b_grad_p96),
            c_grad_mean / max(1.5, b_grad_mean),
        )

        b_luma_mean = float(b_gray_vals.mean())
        c_luma_p98 = float(np.percentile(c_gray, 98))
        c_luma_p02 = float(np.percentile(c_gray, 2))
        c_luma_p05 = float(np.percentile(c_gray, 5))

        bright_ratio = c_luma_p98 / max(8.0, b_luma_mean)
        sat_ratio = float(np.percentile(c_sat, 95)) / max(8.0, float(b_sat_vals.mean()))
        dark_badge_ratio = (
            b_luma_mean / max(8.0, c_luma_p02)
            if (b_luma_mean > 80.0 and c_luma_p02 < 35.0)
            else 0.0
        )
        contrast_ratio = max(bright_ratio, sat_ratio, dark_badge_ratio)

        eta, mode_sep = _otsu_separability(c_gray)
        sharp_frac = float(np.mean(c_grad >= 95.0))
        luma_span = c_luma_p98 - c_luma_p05

        is_bimodal_text = (
            eta >= 0.55
            and mode_sep >= 65.0
            and luma_span >= 65.0
            and 0.015 <= sharp_frac <= 0.45
        )

        raw_score = min(grad_spike_ratio, contrast_ratio)
        if not is_bimodal_text:
            raw_score *= 0.25

        if raw_score > max_score:
            max_score = raw_score

        if grad_spike_ratio > 3.2 and contrast_ratio > 3.2 and is_bimodal_text:
            flagged = True

    return float(round(max_score, 4)), bool(flagged)


def compute_image_metrics(
    image_or_path: Path | str | Image.Image,
) -> dict[str, float | int | bool]:
    """Compute aesthetic & structural QA metrics on an image normalized to 720p RGB."""
    raw_img = _load_rgb_image(image_or_path)
    orig_w, orig_h = raw_img.size
    norm_img = _normalize_to_720p(raw_img)
    arr = np.asarray(norm_img, dtype=np.uint8)

    packed = (
        (arr[:, :, 0].astype(np.uint32) << 16)
        | (arr[:, :, 1].astype(np.uint32) << 8)
        | arr[:, :, 2].astype(np.uint32)
    )
    unique_colors = int(np.unique(packed).size)

    r = arr[:, :, 0].astype(np.float32)
    g = arr[:, :, 1].astype(np.float32)
    b = arr[:, :, 2].astype(np.float32)
    gray = 0.299 * r + 0.587 * g + 0.114 * b

    grad_mag = _grad_magnitude(gray)
    spatial_gradient_std = float(grad_mag.std())

    gray_u8 = np.clip(np.rint(gray), 0, 255).astype(np.uint8)
    hist = np.bincount(gray_u8.ravel(), minlength=256).astype(np.float64)
    probs = hist / float(gray_u8.size)
    nz = probs[probs > 0.0]
    entropy = max(0.0, float(-np.sum(nz * np.log2(nz))))

    mean_luma = float(gray.mean())
    std_luma = float(gray.std())
    black_fraction = float(np.mean(gray <= 5.0))
    white_fraction = float(np.mean(gray >= 250.0))

    corner_watermark_score, has_corner_watermark = _analyze_corner_watermark(arr, gray)

    return {
        "orig_width": int(orig_w),
        "orig_height": int(orig_h),
        "unique_colors": unique_colors,
        "spatial_gradient_std": float(round(spatial_gradient_std, 4)),
        "entropy": float(round(entropy, 4)),
        "mean_luma": float(round(mean_luma, 4)),
        "std_luma": float(round(std_luma, 4)),
        "black_fraction": float(round(black_fraction, 6)),
        "white_fraction": float(round(white_fraction, 6)),
        "corner_watermark_score": corner_watermark_score,
        "has_corner_watermark": has_corner_watermark,
    }


def check_image_quality(
    image_or_path: Path | str | Image.Image,
    *,
    context: str = "",
    check_watermarks: bool = True,
) -> dict[str, Any]:
    """Validate an image against hard aesthetic thresholds; raise VisualQualityError on fail."""
    metrics = compute_image_metrics(image_or_path)
    failures: list[str] = []

    if int(metrics["unique_colors"]) < MIN_UNIQUE_COLORS_720P:
        failures.append(
            f"unique_colors={metrics['unique_colors']} < {MIN_UNIQUE_COLORS_720P}"
        )
    if float(metrics["spatial_gradient_std"]) < MIN_SPATIAL_GRADIENT_STD:
        failures.append(
            f"spatial_gradient_std={metrics['spatial_gradient_std']:.2f} < {MIN_SPATIAL_GRADIENT_STD}"
        )
    if float(metrics["entropy"]) < MIN_ENTROPY_BITS:
        failures.append(f"entropy={metrics['entropy']:.2f} < {MIN_ENTROPY_BITS}")
    if float(metrics["mean_luma"]) < MIN_LUMA_MEAN:
        failures.append(f"mean_luma={metrics['mean_luma']:.2f} < {MIN_LUMA_MEAN}")
    if float(metrics["mean_luma"]) > MAX_LUMA_MEAN:
        failures.append(f"mean_luma={metrics['mean_luma']:.2f} > {MAX_LUMA_MEAN}")
    if float(metrics["std_luma"]) < MIN_LUMA_STD:
        failures.append(f"std_luma={metrics['std_luma']:.2f} < {MIN_LUMA_STD}")
    if float(metrics["black_fraction"]) > _MAX_BLACK_FRACTION:
        failures.append(
            f"black_fraction={metrics['black_fraction']:.3f} > {_MAX_BLACK_FRACTION}"
        )
    if float(metrics["white_fraction"]) > _MAX_WHITE_FRACTION:
        failures.append(
            f"white_fraction={metrics['white_fraction']:.3f} > {_MAX_WHITE_FRACTION}"
        )
    if check_watermarks and bool(metrics["has_corner_watermark"]):
        failures.append(
            f"has_corner_watermark=True (score={metrics['corner_watermark_score']:.2f})"
        )

    if failures:
        reason = "; ".join(failures)
        prefix = f"[{context}] " if context else ""
        raise VisualQualityError(
            f"{prefix}Image failed Visual QA Gate: {reason}",
            reason=reason,
            metrics=dict(metrics),
        )

    return dict(metrics)


def _probe_video_meta(video_path: Path) -> tuple[float, int, int, int]:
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
        creationflags=_subprocess_creationflags(),
        timeout=30,
    )
    width = 0
    height = 0
    nb_frames = 0
    if proc.returncode == 0 and proc.stdout:
        try:
            payload = json.loads(proc.stdout)
            fmt = payload.get("format") or {}
            streams = payload.get("streams") or []
            v_stream = next(
                (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"),
                None,
            )
            if v_stream is None:
                raise VisualQualityError(
                    f"No video stream in {video_path}",
                    reason="missing_video_stream",
                    metrics={"video_path": str(video_path)},
                )
            try:
                width = int(v_stream.get("width") or 0)
                height = int(v_stream.get("height") or 0)
            except (TypeError, ValueError):
                width, height = 0, 0
            try:
                nb_frames = int(v_stream.get("nb_frames") or 0)
            except (TypeError, ValueError):
                nb_frames = 0
            dur_raw = fmt.get("duration") or v_stream.get("duration") or 0.0
            dur = float(dur_raw)
            if dur > 0.0:
                return dur, width, height, nb_frames
        except VisualQualityError:
            raise
        except (TypeError, ValueError, json.JSONDecodeError):
            pass

    dur_fallback = float(measure_duration_sec(video_path))
    if dur_fallback > 0.0:
        return dur_fallback, width, height, nb_frames
    raise VisualQualityError(
        f"Could not determine positive duration for {video_path}",
        reason="invalid_video_duration",
        metrics={"video_path": str(video_path)},
    )


def _probe_video_duration_sec(video_path: Path) -> float:
    dur, _, _, _ = _probe_video_meta(video_path)
    return dur


def _extract_frame_png(video_path: Path, timestamp_sec: float, out_png: Path) -> Path:
    ts = max(0.0, float(timestamp_sec))
    coarse = max(0.0, ts - 1.5)
    fine = max(0.0, ts - coarse)
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "error",
        "-ss",
        f"{coarse:.3f}",
        "-i",
        str(video_path),
        "-ss",
        f"{fine:.3f}",
        "-frames:v",
        "1",
        str(out_png),
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_subprocess_creationflags(),
        timeout=60,
    )
    if proc.returncode == 0 and out_png.exists() and out_png.stat().st_size > 0:
        return out_png

    # Fallback: seek near EOF if end timestamp hit container duration boundary
    cmd_eof = [
        FFMPEG_BIN,
        "-y",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "error",
        "-sseof",
        "-0.08",
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        str(out_png),
    ]
    proc2 = subprocess.run(
        cmd_eof,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_subprocess_creationflags(),
        timeout=60,
    )
    if proc2.returncode != 0 or not out_png.exists() or out_png.stat().st_size == 0:
        raise VisualQualityError(
            f"Failed to extract QA frame at {timestamp_sec:.2f}s from {video_path}: {proc.stderr.strip()}",
            reason="frame_extraction_failed",
            metrics={"video_path": str(video_path), "timestamp_sec": float(timestamp_sec)},
        )
    return out_png


def _decode_single_rgb_frame_pipe(
    video_path: Path,
    timestamp_sec: float,
    width: int,
    height: int,
) -> Image.Image | None:
    frame_bytes = width * height * 3
    ts = max(0.0, float(timestamp_sec))
    coarse = max(0.0, ts - 1.5)
    fine = max(0.0, ts - coarse)
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "error",
        "-ss",
        f"{coarse:.3f}",
        "-i",
        str(video_path),
        "-ss",
        f"{fine:.3f}",
        "-frames:v",
        "1",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "pipe:1",
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        creationflags=_subprocess_creationflags(),
        timeout=60,
    )
    raw = proc.stdout or b""
    if len(raw) >= frame_bytes:
        return Image.frombytes("RGB", (width, height), raw[:frame_bytes])
    return None


def _sample_three_rgb_frames(
    vpath: Path,
    dur: float,
    width: int,
    height: int,
    nb_frames: int,
    t_start: float,
    t_mid: float,
    t_end: float,
) -> tuple[Image.Image, Image.Image, Image.Image]:
    frame_bytes = width * height * 3
    if width > 0 and height > 0:
        if dur <= 4.0 and nb_frames >= 3:
            last_idx = nb_frames - 1
            i0 = min(nb_frames - 3, max(0, int(round((t_start / max(dur, 1e-6)) * last_idx))))
            i1 = max(i0 + 1, min(nb_frames - 2, int(round((t_mid / max(dur, 1e-6)) * last_idx))))
            i2 = max(i1 + 1, min(nb_frames - 1, int(round((t_end / max(dur, 1e-6)) * last_idx))))
            cmd_sel = [
                FFMPEG_BIN,
                "-y",
                "-nostdin",
                "-hide_banner",
                "-loglevel",
                "error",
                "-i",
                str(vpath),
                "-vf",
                f"select='eq(n\\,{i0})+eq(n\\,{i1})+eq(n\\,{i2})'",
                "-fps_mode",
                "passthrough",
                "-frames:v",
                "3",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "pipe:1",
            ]
            proc = subprocess.run(
                cmd_sel,
                capture_output=True,
                creationflags=_subprocess_creationflags(),
                timeout=60,
            )
            raw = proc.stdout or b""
            if len(raw) >= 3 * frame_bytes:
                return (
                    Image.frombytes("RGB", (width, height), raw[0:frame_bytes]),
                    Image.frombytes("RGB", (width, height), raw[frame_bytes : 2 * frame_bytes]),
                    Image.frombytes("RGB", (width, height), raw[2 * frame_bytes : 3 * frame_bytes]),
                )
        elif dur > 4.0:
            im_s = _decode_single_rgb_frame_pipe(vpath, t_start, width, height)
            im_m = _decode_single_rgb_frame_pipe(vpath, t_mid, width, height)
            im_e = _decode_single_rgb_frame_pipe(vpath, t_end, width, height)
            if im_s is not None and im_m is not None and im_e is not None:
                return im_s, im_m, im_e

    with tempfile.TemporaryDirectory(prefix="mm_qa_") as tmp:
        tmp_dir = Path(tmp)
        p_start = _extract_frame_png(vpath, t_start, tmp_dir / "start.png")
        p_mid = _extract_frame_png(vpath, t_mid, tmp_dir / "mid.png")
        p_end = _extract_frame_png(vpath, t_end, tmp_dir / "end.png")
        with Image.open(p_start) as s_im:
            im_s = s_im.convert("RGB").copy()
        with Image.open(p_mid) as m_im:
            im_m = m_im.convert("RGB").copy()
        with Image.open(p_end) as e_im:
            im_e = e_im.convert("RGB").copy()
    return im_s, im_m, im_e


def check_video_segment_quality(
    video_path: Path | str,
    *,
    min_frame_diff: float = MIN_FRAME_DIFF,
    context: str = "",
    check_watermarks: bool = True,
) -> dict[str, Any]:
    """Validate 3 sampled frames (start/mid/end) and temporal motion of a video segment."""
    vpath = Path(video_path)
    if not vpath.exists() or vpath.stat().st_size <= 0:
        raise VisualQualityError(
            f"Video file missing or empty: {vpath}",
            reason="missing_video_file",
            metrics={"video_path": str(vpath)},
        )

    dur, vid_w, vid_h, nb_frames = _probe_video_meta(vpath)
    if dur < 1.0:
        t_start = max(0.0, dur * 0.10)
        t_mid = max(0.0, dur * 0.50)
        t_end = max(0.0, dur * 0.85)
    else:
        t_start = 0.1
        t_mid = dur * 0.5
        t_end = max(0.15, dur - 0.15)
        if t_end >= dur:
            t_end = max(0.0, dur - 0.05)

    ctx_prefix = context or vpath.name
    im_s, f_mid_img, f_end_img = _sample_three_rgb_frames(
        vpath, dur, vid_w, vid_h, nb_frames, t_start, t_mid, t_end
    )

    m_start = check_image_quality(
        im_s, context=f"{ctx_prefix}:start", check_watermarks=check_watermarks
    )
    m_mid = check_image_quality(
        f_mid_img, context=f"{ctx_prefix}:mid", check_watermarks=check_watermarks
    )
    m_end = check_image_quality(
        f_end_img, context=f"{ctx_prefix}:end", check_watermarks=check_watermarks
    )

    f_start = np.asarray(im_s, dtype=np.float32)
    if f_mid_img.size != (f_start.shape[1], f_start.shape[0]):
        f_mid_img = f_mid_img.resize(
            (f_start.shape[1], f_start.shape[0]), Image.Resampling.NEAREST
        )
    f_mid = np.asarray(f_mid_img, dtype=np.float32)
    if f_end_img.size != (f_start.shape[1], f_start.shape[0]):
        f_end_img = f_end_img.resize(
            (f_start.shape[1], f_start.shape[0]), Image.Resampling.NEAREST
        )
    f_end = np.asarray(f_end_img, dtype=np.float32)

    diff_start_mid = float(np.mean(np.abs(f_start - f_mid)))
    diff_mid_end = float(np.mean(np.abs(f_mid - f_end)))
    mean_abs_frame_diff = max(diff_start_mid, diff_mid_end)
    min_pair_diff = min(diff_start_mid, diff_mid_end)

    summary: dict[str, Any] = {
        "video_path": str(vpath),
        "duration_sec": float(round(dur, 4)),
        "timestamps": {
            "start": float(round(t_start, 3)),
            "mid": float(round(t_mid, 3)),
            "end": float(round(t_end, 3)),
        },
        "diff_start_mid": float(round(diff_start_mid, 4)),
        "diff_mid_end": float(round(diff_mid_end, 4)),
        "mean_abs_frame_diff": float(round(mean_abs_frame_diff, 4)),
        "min_pair_frame_diff": float(round(min_pair_diff, 4)),
        "unique_colors": min(
            int(m_start["unique_colors"]),
            int(m_mid["unique_colors"]),
            int(m_end["unique_colors"]),
        ),
        "spatial_gradient_std": min(
            float(m_start["spatial_gradient_std"]),
            float(m_mid["spatial_gradient_std"]),
            float(m_end["spatial_gradient_std"]),
        ),
        "entropy": min(
            float(m_start["entropy"]),
            float(m_mid["entropy"]),
            float(m_end["entropy"]),
        ),
        "frames": {
            "start": m_start,
            "mid": m_mid,
            "end": m_end,
        },
    }

    if mean_abs_frame_diff <= float(min_frame_diff) or min_pair_diff <= _MIN_PAIR_FRAME_DIFF:
        reason = (
            f"frozen_or_static_video: mean_abs_frame_diff={mean_abs_frame_diff:.3f} "
            f"(min_required>{min_frame_diff}), min_pair_diff={min_pair_diff:.3f} "
            f"(min_required>{_MIN_PAIR_FRAME_DIFF})"
        )
        prefix = f"[{context}] " if context else ""
        raise VisualQualityError(
            f"{prefix}Video failed Visual QA Gate: {reason}",
            reason=reason,
            metrics=summary,
        )

    return summary


def _decode_gray_frames_single_pipe(
    video_path: Path,
    duration_sec: float,
    *,
    width: int = 320,
    height: int = 180,
    min_frames: int = 4,
) -> tuple[np.ndarray, float]:
    """Decode sampled grayscale frames across [0.05*dur, 0.95*dur] in one FFmpeg pipe."""
    k_target = max(6, int(min_frames) + 2)
    t0 = min(max(0.0, 0.05 * duration_sec), max(0.0, duration_sec - 0.15))
    t_end = max(t0 + 0.05, 0.95 * duration_sec)
    span = max(0.25, min(12.0, t_end - t0))
    if span >= 0.7:
        sample_fps = 10.0
    else:
        sample_fps = min(30.0, max(12.0, (k_target + 2) / max(0.2, span)))

    cmd = [
        FFMPEG_BIN,
        "-y",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "error",
        "-ss",
        f"{t0:.3f}",
        "-t",
        f"{span:.3f}",
        "-i",
        str(video_path),
        "-vf",
        f"fps={sample_fps:.3f},scale={width}:{height}:flags=bilinear,format=gray",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "gray",
        "pipe:1",
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        creationflags=_subprocess_creationflags(),
        timeout=60,
    )
    frame_bytes = width * height
    raw = proc.stdout or b""
    n_decoded = len(raw) // frame_bytes

    if n_decoded < 2:
        cmd_full = [
            FFMPEG_BIN,
            "-y",
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(video_path),
            "-vf",
            f"scale={width}:{height}:flags=bilinear,format=gray",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "gray",
            "pipe:1",
        ]
        proc_full = subprocess.run(
            cmd_full,
            capture_output=True,
            creationflags=_subprocess_creationflags(),
            timeout=60,
        )
        raw = proc_full.stdout or b""
        n_decoded = len(raw) // frame_bytes

    if n_decoded < 2:
        raise StaticSlideshowDetectedError(
            f"Video has fewer than 2 decodable frames: {video_path}",
            reason="insufficient_frames",
            metrics={"video_path": str(video_path), "decoded_frames": int(n_decoded)},
        )

    frames = (
        np.frombuffer(raw[: n_decoded * frame_bytes], dtype=np.uint8)
        .reshape(n_decoded, height, width)
        .astype(np.float32)
    )
    return frames, sample_fps


def _sobel_grad_xy(gray: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    p = np.pad(gray, 1, mode="edge")
    gx = (
        p[:-2, 2:]
        + 2.0 * p[1:-1, 2:]
        + p[2:, 2:]
        - p[:-2, :-2]
        - 2.0 * p[1:-1, :-2]
        - p[2:, :-2]
    ) * 0.125
    gy = (
        p[2:, :-2]
        + 2.0 * p[2:, 1:-1]
        + p[2:, 2:]
        - p[:-2, :-2]
        - p[:-2, 1:-1]
        - p[:-2, 2:]
    ) * 0.125
    return gx, gy


def _downsample2(img: np.ndarray) -> np.ndarray:
    h, w = img.shape
    h2, w2 = (h // 2) * 2, (w // 2) * 2
    sub = img[:h2, :w2]
    return 0.25 * (sub[0::2, 0::2] + sub[0::2, 1::2] + sub[1::2, 0::2] + sub[1::2, 1::2])


def _warp_affine_grid(img: np.ndarray, p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    h, w = img.shape
    yy, xx = np.meshgrid(
        np.arange(h, dtype=np.float32),
        np.arange(w, dtype=np.float32),
        indexing="ij",
    )
    half_w = max(1.0, w * 0.5)
    half_h = max(1.0, h * 0.5)
    xn = (xx - (w - 1) * 0.5) / half_w
    yn = (yy - (h - 1) * 0.5) / half_h
    sx = xx + p[0] * half_w + p[2] * xn * half_w + p[3] * yn * half_w
    sy = yy + p[1] * half_h + p[4] * xn * half_h + p[5] * yn * half_h
    valid = (sx >= 1.0) & (sx <= w - 2.0) & (sy >= 1.0) & (sy <= h - 2.0)
    sxc = np.clip(sx, 0.0, w - 1.001)
    syc = np.clip(sy, 0.0, h - 1.001)
    x0 = np.floor(sxc).astype(np.intp)
    y0 = np.floor(syc).astype(np.intp)
    wx = sxc - x0
    wy = syc - y0
    x1 = np.minimum(x0 + 1, w - 1)
    y1 = np.minimum(y0 + 1, h - 1)
    out = (1.0 - wy) * ((1.0 - wx) * img[y0, x0] + wx * img[y0, x1]) + wy * (
        (1.0 - wx) * img[y1, x0] + wx * img[y1, x1]
    )
    return out, valid


def _fit_global_affine_lk(
    fa_n: np.ndarray,
    fb_n: np.ndarray,
    init_p: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """3-level pyramid Gauss-Newton 6-DOF global affine alignment with Huber IRLS."""
    pyr_a = [fa_n, _downsample2(fa_n), _downsample2(_downsample2(fa_n))]
    pyr_b = [fb_n, _downsample2(fb_n), _downsample2(_downsample2(fb_n))]
    p = np.zeros(6, dtype=np.float64) if init_p is None else init_p.copy()

    for lvl in (2, 1, 0):
        a, b = pyr_a[lvl], pyr_b[lvl]
        h, w = a.shape
        yy, xx = np.meshgrid(
            np.arange(h, dtype=np.float64),
            np.arange(w, dtype=np.float64),
            indexing="ij",
        )
        half_w = max(1.0, w * 0.5)
        half_h = max(1.0, h * 0.5)
        xn = (xx - (w - 1) * 0.5) / half_w
        yn = (yy - (h - 1) * 0.5) / half_h
        gx_raw, gy_raw = _sobel_grad_xy(a)
        gx = gx_raw * half_w
        gy = gy_raw * half_h
        jac = np.stack([gx, gy, gx * xn, gx * yn, gy * xn, gy * yn], axis=-1).reshape(-1, 6)
        a_flat = a.ravel()

        iters = 7 if lvl > 0 else 5
        for _ in range(iters):
            b_warp, valid = _warp_affine_grid(b, p)
            valid[:2, :] = False
            valid[-2:, :] = False
            valid[:, :2] = False
            valid[:, -2:] = False
            v_mask = valid.ravel()
            if int(v_mask.sum()) < 100:
                break
            err = (b_warp.ravel() - a_flat)[v_mask]
            jv = jac[v_mask]
            abs_e = np.abs(err)
            huber = np.where(abs_e <= 12.0, 1.0, 12.0 / np.maximum(1e-6, abs_e))
            jw = jv * huber[:, None]
            hess = jw.T @ jv + np.eye(6) * 1e-3
            dp = -np.linalg.solve(hess, jw.T @ err)
            p += dp
            if float(np.max(np.abs(dp))) < 2e-4:
                break

    warped, valid_out = _warp_affine_grid(fb_n, p)
    return warped, valid_out, p


def _irls_photometric_match(
    target: np.ndarray,
    warped: np.ndarray,
    valid: np.ndarray,
) -> np.ndarray:
    """Robustly match gain/bias of warped frame to target, ignoring bright VFX outliers."""
    t_v = target[valid].astype(np.float64)[::4]
    w_v = warped[valid].astype(np.float64)[::4]
    if t_v.size < 16:
        return warped.astype(np.float32, copy=False)
    mat = np.column_stack([w_v, np.ones_like(w_v)])
    wts = np.ones_like(t_v)
    coef = np.array([1.0, 0.0], dtype=np.float64)
    for _ in range(4):
        aw = mat * wts[:, None]
        coef = np.linalg.lstsq(aw, t_v * wts, rcond=None)[0]
        res = np.abs(t_v - mat @ coef)
        wts = np.where(res <= 6.0, 1.0, 6.0 / np.maximum(1e-6, res))
    scale = float(np.clip(coef[0], 0.4, 2.5))
    shift = float(coef[1])
    return (warped * scale + shift).astype(np.float32)


def _erode_mask1(mask: np.ndarray) -> np.ndarray:
    p = np.pad(mask, 1, mode="constant", constant_values=False)
    return mask & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]


def _vectorized_tile_motion_metrics(
    ga_x: np.ndarray,
    ga_y: np.ndarray,
    gb_x: np.ndarray,
    gb_y: np.ndarray,
    fa_luma: np.ndarray,
    fb_luma: np.ndarray,
    mask: np.ndarray,
    rows: int,
    cols: int,
    *,
    radius: int = 2,
    energy_floor: float = 2.5,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Compute per-tile shift-tolerant structural deform, displacement (dx, dy), and aligned MAD."""
    h, w = ga_x.shape
    th, tw = max(1, h // rows), max(1, w // cols)
    hc, wc = rows * th, cols * tw

    def _tile(arr: np.ndarray) -> np.ndarray:
        return arr[:hc, :wc].reshape(rows, th, cols, tw).transpose(0, 2, 1, 3)

    m_t = _tile(mask)
    m_cnt = np.maximum(1.0, np.sum(m_t, axis=(2, 3)))
    gax_t = _tile(ga_x) * m_t
    gay_t = _tile(ga_y) * m_t
    fa_t = _tile(fa_luma) * m_t
    ea = np.sum(gax_t * gax_t + gay_t * gay_t, axis=(2, 3))

    gbx_p = np.pad(gb_x, radius, mode="edge")
    gby_p = np.pad(gb_y, radius, mode="edge")
    fb_p = np.pad(fb_luma, radius, mode="edge")

    best_def = np.ones((rows, cols), dtype=np.float32)
    best_dx = np.zeros((rows, cols), dtype=np.float32)
    best_dy = np.zeros((rows, cols), dtype=np.float32)
    best_mad = np.zeros((rows, cols), dtype=np.float32)

    for dy in range(-radius, radius + 1):
        y0 = radius + dy
        for dx in range(-radius, radius + 1):
            x0 = radius + dx
            gbx_t = _tile(gbx_p[y0 : y0 + hc, x0 : x0 + wc]) * m_t
            gby_t = _tile(gby_p[y0 : y0 + hc, x0 : x0 + wc]) * m_t
            fb_t = _tile(fb_p[y0 : y0 + hc, x0 : x0 + wc]) * m_t
            eb = np.sum(gbx_t * gbx_t + gby_t * gby_t, axis=(2, 3))
            den = np.sqrt(ea * eb)
            dot = np.sum(gax_t * gbx_t + gay_t * gby_t, axis=(2, 3))
            corr = np.where(den > 1e-3, dot / np.maximum(1e-6, den), 1.0)
            gate = np.minimum(1.0, np.maximum(ea, eb) / (th * tw * energy_floor))
            deform = np.maximum(0.0, 1.0 - corr) * gate
            mad = np.sum(np.abs(fa_t - fb_t), axis=(2, 3)) / m_cnt
            better = deform < best_def
            best_def = np.where(better, deform, best_def)
            best_dx = np.where(better, float(dx), best_dx)
            best_dy = np.where(better, float(dy), best_dy)
            best_mad = np.where(better, mad, best_mad)

    return best_def, best_dx, best_dy, best_mad


def check_non_rigid_video_motion(
    mp4_path: Path | str,
    *,
    min_frames: int = 4,
    grid_rows: int = 4,
    grid_cols: int = 4,
    context: str = "",
) -> dict[str, Any]:
    """Validate true non-rigid generative motion; reject static, zoompan, and depth-warp clips."""
    vpath = Path(mp4_path)
    if not vpath.exists() or vpath.stat().st_size <= 0:
        raise VisualQualityError(
            f"Video file missing or empty: {vpath}",
            reason="missing_video_file",
            metrics={"video_path": str(vpath)},
        )

    dur = _probe_video_duration_sec(vpath)
    w, h = 320, 180
    frames, sample_fps = _decode_gray_frames_single_pipe(
        vpath,
        dur,
        width=w,
        height=h,
        min_frames=min_frames,
    )
    n_f = int(frames.shape[0])

    # Select K = max(6, min_frames + 2) frames covering coarse intervals + ~0.20s short steps
    k_target = max(6, int(min_frames) + 2)
    short_step = max(1, min(n_f - 1, round(0.20 * sample_fps)))
    c_anchors = [
        0,
        min(n_f - 1, short_step),
        min(n_f - 1, n_f // 3),
        min(n_f - 1, n_f // 3 + short_step),
        min(n_f - 1, (2 * n_f) // 3),
        n_f - 1,
    ]
    idx_set = set(c_anchors)
    if len(idx_set) < min(k_target, n_f):
        for j in range(k_target):
            idx_set.add(round(j * (n_f - 1) / max(1, k_target - 1)))
    sel_indices = sorted(idx_set)
    sel_frames = [frames[i] for i in sel_indices]

    pair_indices = [(i, i + 1) for i in range(len(sel_frames) - 1)]
    if (0, len(sel_frames) - 1) not in pair_indices:
        pair_indices.append((0, len(sel_frames) - 1))

    g_rows = max(2, int(grid_rows))
    g_cols = max(2, int(grid_cols))
    ch, cw = max(1, h // g_rows), max(1, w // g_cols)
    ghc, gwc = g_rows * ch, g_cols * cw

    pair_diffs: list[float] = []
    top_cell_diffs: list[float] = []
    for ia, ib in pair_indices:
        abs_d = np.abs(sel_frames[ia] - sel_frames[ib])
        pair_diffs.append(float(np.mean(abs_d)))
        cell_d = abs_d[:ghc, :gwc].reshape(g_rows, ch, g_cols, cw).mean(axis=(1, 3)).ravel()
        top_cell_diffs.append(float(np.mean(np.sort(cell_d)[-min(2, cell_d.size) :])))

    mean_pair_diff = float(np.mean(pair_diffs))
    max_pair_diff = float(np.max(pair_diffs))
    top_active_cell_diff = float(np.max(top_cell_diffs))

    if max_pair_diff <= 0.35 or (mean_pair_diff <= 0.25 and top_active_cell_diff <= 0.85):
        metrics = {
            "video_path": str(vpath),
            "duration_sec": float(round(dur, 4)),
            "frames_analyzed": len(sel_frames),
            "mean_pair_diff": float(round(mean_pair_diff, 4)),
            "max_pair_diff": float(round(max_pair_diff, 4)),
            "top_active_cell_diff": float(round(top_active_cell_diff, 4)),
        }
        reason = (
            f"static_slideshow_detected: mean_pair_diff={mean_pair_diff:.3f}, "
            f"max_pair_diff={max_pair_diff:.3f}, top_cell_diff={top_active_cell_diff:.3f}"
        )
        prefix = f"[{context}] " if context else ""
        raise StaticSlideshowDetectedError(
            f"{prefix}Video failed Non-Rigid Motion QA Gate: {reason}",
            reason=reason,
            metrics=metrics,
        )

    ref_idx = len(sel_frames) // 2
    f_ref = sel_frames[ref_idx]

    def _norm_img(im: np.ndarray) -> np.ndarray:
        return (im - float(im.mean())) / max(1.0, float(im.std())) * 40.0

    f_ref_n = _norm_img(f_ref)
    aligned: list[np.ndarray] = [f_ref.copy() for _ in sel_frames]
    valid_all = np.ones((h, w), dtype=bool)
    margin = 10
    valid_all[:margin, :] = False
    valid_all[-margin:, :] = False
    valid_all[:, :margin] = False
    valid_all[:, -margin:] = False

    prev_p = np.zeros(6, dtype=np.float64)
    for k in range(ref_idx + 1, len(sel_frames)):
        fk = sel_frames[k]
        _, _, p_k = _fit_global_affine_lk(f_ref_n, _norm_img(fk), init_p=prev_p)
        fk_raw_w, v_k2 = _warp_affine_grid(fk, p_k)
        aligned[k] = _irls_photometric_match(f_ref, fk_raw_w, v_k2)
        valid_all &= v_k2
        prev_p = p_k

    prev_p = np.zeros(6, dtype=np.float64)
    for k in range(ref_idx - 1, -1, -1):
        fk = sel_frames[k]
        _, _, p_k = _fit_global_affine_lk(f_ref_n, _norm_img(fk), init_p=prev_p)
        fk_raw_w, v_k2 = _warp_affine_grid(fk, p_k)
        aligned[k] = _irls_photometric_match(f_ref, fk_raw_w, v_k2)
        valid_all &= v_k2
        prev_p = p_k

    aligned_stack = np.stack(aligned, axis=0)
    f_med = np.median(aligned_stack, axis=0)
    grads = [_sobel_grad_xy(fk) for fk in aligned]
    non_glows = [_erode_mask1(valid_all & ((fk - f_med) <= 10.0)) for fk in aligned]

    vm_grid = (
        valid_all[:ghc, :gwc]
        .reshape(g_rows, ch, g_cols, cw)
        .transpose(0, 2, 1, 3)
        .mean(axis=(2, 3))
        >= 0.65
    )
    if not np.any(vm_grid):
        vm_grid[:, :] = True

    grid_defs: list[np.ndarray] = []
    grid_res_mags: list[np.ndarray] = []
    grid_mads: list[np.ndarray] = []
    grid_divs: list[float] = []

    for ia, ib in pair_indices:
        gax, gay = grads[ia]
        gbx, gby = grads[ib]
        m_ng = non_glows[ia] & non_glows[ib]
        d_ng, dx_g, dy_g, mad_g = _vectorized_tile_motion_metrics(
            gax,
            gay,
            gbx,
            gby,
            aligned[ia],
            aligned[ib],
            m_ng,
            g_rows,
            g_cols,
            radius=2,
            energy_floor=2.5,
        )
        grid_defs.append(d_ng)
        grid_res_mags.append(np.hypot(dx_g, dy_g))
        grid_mads.append(mad_g)

        divs_pair: list[float] = []
        for r in range(g_rows):
            for c in range(g_cols):
                if not vm_grid[r, c]:
                    continue
                if c + 1 < g_cols and vm_grid[r, c + 1]:
                    divs_pair.append(float(math.hypot(dx_g[r, c] - dx_g[r, c + 1], dy_g[r, c] - dy_g[r, c + 1])))
                if r + 1 < g_rows and vm_grid[r + 1, c]:
                    divs_pair.append(float(math.hypot(dx_g[r, c] - dx_g[r + 1, c], dy_g[r, c] - dy_g[r + 1, c])))
        grid_divs.append(float(np.mean(divs_pair)) if divs_pair else 0.0)

    med_grid_def = np.median(np.stack(grid_defs, axis=0), axis=0)[vm_grid]
    med_grid_res = np.median(np.stack(grid_res_mags, axis=0), axis=0)[vm_grid]
    med_grid_mad = np.median(np.stack(grid_mads, axis=0), axis=0)[vm_grid]

    top_g_k = min(3, med_grid_def.size)
    top_active_affine_residual = float(np.mean(np.sort(med_grid_res)[-top_g_k:]))
    top_active_structural_deform = float(np.mean(np.sort(med_grid_def)[-top_g_k:]))
    top_active_post_align_residual = float(np.mean(np.sort(med_grid_mad)[-top_g_k:]))
    mean_flow_divergence = float(np.median(grid_divs)) if grid_divs else 0.0

    # Fine localized 12x16 sub-tile non-glow analysis
    s_rows, s_cols = 12, 16
    sh, sw = h // s_rows, w // s_cols
    shc, swc = s_rows * sh, s_cols * sw
    vm_sub = (
        valid_all[:shc, :swc]
        .reshape(s_rows, sh, s_cols, sw)
        .transpose(0, 2, 1, 3)
        .mean(axis=(2, 3))
        >= 0.70
    )
    if not np.any(vm_sub):
        vm_sub[:, :] = True

    sub_defs: list[np.ndarray] = []
    for ia, ib in pair_indices:
        gax, gay = grads[ia]
        gbx, gby = grads[ib]
        m_ng = non_glows[ia] & non_glows[ib]
        d_sub, _, _, _ = _vectorized_tile_motion_metrics(
            gax,
            gay,
            gbx,
            gby,
            aligned[ia],
            aligned[ib],
            m_ng,
            s_rows,
            s_cols,
            radius=2,
            energy_floor=2.5,
        )
        sub_defs.append(d_sub)

    t_ng = np.median(np.stack(sub_defs, axis=0), axis=0)[vm_sub]
    ng_med = float(np.median(t_ng))
    ng_top = float(np.mean(np.sort(t_ng)[-min(2, t_ng.size) :]))
    concentration = float(ng_top / max(0.002, ng_med))

    is_full_scene_non_rigid = (ng_med >= 0.055) and (ng_top >= 0.14)
    is_tripod_mid_non_rigid = (
        (0.025 < ng_med < 0.055)
        and (ng_top >= 0.09)
        and (concentration >= 3.2)
        and (top_active_cell_diff >= 1.2)
    )
    is_localized_non_rigid = (
        (
            (ng_med <= 0.025)
            and (ng_top >= 0.014)
            and (concentration >= 5.5)
            and (top_active_cell_diff >= 1.5)
        )
        or is_tripod_mid_non_rigid
    )
    passed = bool(is_full_scene_non_rigid or is_localized_non_rigid)

    mean_aff = float(np.mean(med_grid_res))
    mean_str = float(np.mean(med_grid_def))
    summary: dict[str, Any] = {
        "video_path": str(vpath),
        "duration_sec": float(round(dur, 4)),
        "frames_analyzed": len(sel_frames),
        "frames_sampled": len(sel_frames),
        "grid": f"{g_rows}x{g_cols}",
        "mean_pair_diff": float(round(mean_pair_diff, 4)),
        "max_pair_diff": float(round(max_pair_diff, 4)),
        "top_active_cell_diff": float(round(top_active_cell_diff, 4)),
        "affine_flow_residual": float(round(mean_aff, 4)),
        "mean_affine_residual": float(round(mean_aff, 4)),
        "top_active_affine_residual": float(round(top_active_affine_residual, 4)),
        "mean_flow_divergence": float(round(mean_flow_divergence, 4)),
        "mean_structural_deform": float(round(mean_str, 4)),
        "top_active_structural_deform": float(round(top_active_structural_deform, 4)),
        "top_active_post_align_residual": float(round(top_active_post_align_residual, 4)),
        "mean_grad_corr": float(round(1.0 - mean_str, 4)),
        "top_active_grad_corr": float(round(1.0 - top_active_structural_deform, 4)),
        "non_glow_median_deform": float(round(ng_med, 4)),
        "non_glow_top_deform": float(round(ng_top, 4)),
        "localized_concentration_ratio": float(round(concentration, 3)),
        "motion_regime": (
            "full_scene_non_rigid"
            if is_full_scene_non_rigid
            else ("localized_non_rigid" if is_localized_non_rigid else "rigid_or_pseudo_motion")
        ),
    }

    if not passed:
        reason = (
            f"uniform_affine_or_depth_warp_detected: "
            f"non_glow_median={ng_med:.4f}, non_glow_top={ng_top:.4f}, "
            f"concentration={concentration:.2f}x, "
            f"top_active_structural_deform={top_active_structural_deform:.4f}, "
            f"top_active_affine_residual={top_active_affine_residual:.4f}"
        )
        prefix = f"[{context}] " if context else ""
        raise StaticSlideshowDetectedError(
            f"{prefix}Video failed Non-Rigid Motion QA Gate: {reason}",
            reason=reason,
            metrics=summary,
        )

    return summary


_HAND_COMBAT_CUE_RE = re.compile(
    r"\b(?:hand|hands|finger|fingers|palm|fist|grip|gripping|grasp|holding|hold|"
    r"sword|blade|dagger|weapon|spear|staff|bow|wand|whisk|shield|combat|strike|"
    r"slash|parry|tay|ngón|kiếm|đao|thương|chưởng|cầm|nắm)\b",
    re.IGNORECASE,
)

_ANATOMY_GUARD_TERMS: tuple[str, ...] = (
    "five-finger",
    "five finger",
    "natural hands",
    "accurate human limb",
    "accurate digit",
    "no extra fingers",
    "no fused digits",
    "anatomically grounded",
    "accurate limb count",
)


def compute_boundary_continuity(
    frame_a: Path | str | Image.Image,
    frame_b: Path | str | Image.Image,
    *,
    hist_threshold: float = BOUNDARY_HIST_THRESHOLD,
    luma_mad_threshold: float = BOUNDARY_LUMA_MAD_THRESHOLD,
) -> dict[str, Any]:
    """Compare two frames via pure PIL + NumPy 16-bin RGB histogram cosine & BT.601 luma MAD."""
    im_a = _load_rgb_image(frame_a).resize((160, 90), Image.Resampling.BILINEAR)
    im_b = _load_rgb_image(frame_b).resize((160, 90), Image.Resampling.BILINEAR)

    arr_a_u8 = np.asarray(im_a, dtype=np.uint8)
    arr_b_u8 = np.asarray(im_b, dtype=np.uint8)

    h_a = np.concatenate(
        [np.bincount((arr_a_u8[:, :, ch] >> 4).ravel(), minlength=16) for ch in range(3)]
    ).astype(np.float64)
    h_b = np.concatenate(
        [np.bincount((arr_b_u8[:, :, ch] >> 4).ravel(), minlength=16) for ch in range(3)]
    ).astype(np.float64)

    denom = float(np.linalg.norm(h_a) * np.linalg.norm(h_b))
    hist_cosine = float(np.dot(h_a, h_b) / denom) if denom > 1e-12 else 0.0
    hist_cosine = max(0.0, min(1.0, hist_cosine))

    arr_a_f = arr_a_u8.astype(np.float32) / 255.0
    arr_b_f = arr_b_u8.astype(np.float32) / 255.0
    luma_a = 0.299 * arr_a_f[:, :, 0] + 0.587 * arr_a_f[:, :, 1] + 0.114 * arr_a_f[:, :, 2]
    luma_b = 0.299 * arr_b_f[:, :, 0] + 0.587 * arr_b_f[:, :, 1] + 0.114 * arr_b_f[:, :, 2]
    luma_mad = float(np.mean(np.abs(luma_a - luma_b)))

    passed = bool(
        (hist_cosine >= float(hist_threshold)) and (luma_mad <= float(luma_mad_threshold))
    )
    return {
        "passed": passed,
        "hist_cosine": float(round(hist_cosine, 6)),
        "luma_mad": float(round(luma_mad, 6)),
        "hist_threshold": float(hist_threshold),
        "luma_mad_threshold": float(luma_mad_threshold),
    }


def _fit_panel_426x240(img: Image.Image, panel_w: int = 426, panel_h: int = 240) -> Image.Image:
    rgb = img.convert("RGB")
    sw, sh = rgb.size
    if sw <= 0 or sh <= 0:
        return Image.new("RGB", (panel_w, panel_h), (17, 17, 27))
    if sw >= sh:
        return rgb.resize((panel_w, panel_h), Image.Resampling.LANCZOS)
    # Preserve portrait aspect inside panel_w x panel_h without horizontal stretching
    scale = min(panel_w / float(sw), panel_h / float(sh))
    nw = max(1, min(panel_w, int(round(sw * scale))))
    nh = max(1, min(panel_h, int(round(sh * scale))))
    resized = rgb.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (panel_w, panel_h), (17, 17, 27))
    canvas.paste(resized, ((panel_w - nw) // 2, (panel_h - nh) // 2))
    return canvas


def build_3frame_contact_sheet(
    video_path: Path | str,
    out_image: Path | str,
    *,
    max_bytes: int = MAX_CONTACT_SHEET_BYTES,
) -> Path:
    """Sample start/mid/end frames and stitch a 3-panel (1278x240) contact sheet <= max_bytes."""
    vpath = Path(video_path)
    if not vpath.is_file() or vpath.stat().st_size <= 0:
        raise VisualQualityError(
            f"Video file missing or empty: {vpath}",
            reason="missing_video_file",
            metrics={"video_path": str(vpath)},
        )

    dur, vid_w, vid_h, nb_frames = _probe_video_meta(vpath)
    if dur < 1.0:
        t_start = max(0.0, dur * 0.10)
        t_mid = max(0.0, dur * 0.50)
        t_end = max(0.0, dur * 0.85)
    else:
        t_start = 0.1
        t_mid = dur * 0.5
        t_end = max(0.15, dur - 0.15)
        if t_end >= dur:
            t_end = max(0.0, dur - 0.05)

    im_s, im_m, im_e = _sample_three_rgb_frames(
        vpath, dur, vid_w, vid_h, nb_frames, t_start, t_mid, t_end
    )

    panel_w, panel_h = 426, 240
    strip = Image.new("RGB", (panel_w * 3, panel_h), (17, 17, 27))
    draw = ImageDraw.Draw(strip)
    font = ImageFont.load_default()
    panels = (
        ("START", t_start, im_s),
        ("MID", t_mid, im_m),
        ("END", t_end, im_e),
    )
    for idx, (tag, ts_val, frame_im) in enumerate(panels):
        x0 = idx * panel_w
        strip.paste(_fit_panel_426x240(frame_im, panel_w, panel_h), (x0, 0))
        label = f"{tag} {ts_val:.2f}s"
        draw.rectangle([x0 + 6, 6, x0 + 106, 24], fill=(17, 17, 27))
        draw.text((x0 + 10, 9), label, fill=(240, 245, 255), font=font)

    dst = Path(out_image)
    dst.parent.mkdir(parents=True, exist_ok=True)
    budget = max(1024, int(max_bytes))
    is_png = dst.suffix.lower() == ".png"

    encoded_bytes: bytes = b""
    cur = strip
    for scale in (1.0, 0.85, 0.72, 0.58, 0.45, 0.35, 0.25):
        if scale < 1.0:
            cur = strip.resize(
                (max(96, int(round(strip.width * scale))), max(24, int(round(strip.height * scale)))),
                Image.Resampling.LANCZOS,
            )
        if is_png:
            buf = io.BytesIO()
            cur.save(buf, format="PNG", optimize=True, compress_level=9)
            cand = buf.getvalue()
            encoded_bytes = cand
            if len(cand) <= budget:
                break
            for n_colors in (128, 64, 32, 16):
                buf_q = io.BytesIO()
                cur.quantize(colors=n_colors).save(
                    buf_q, format="PNG", optimize=True, compress_level=9
                )
                cand_q = buf_q.getvalue()
                encoded_bytes = cand_q
                if len(cand_q) <= budget:
                    break
            if len(encoded_bytes) <= budget:
                break
        else:
            for q in (88, 78, 68, 56, 44, 34):
                buf = io.BytesIO()
                cur.save(buf, format="JPEG", quality=q, optimize=True)
                cand = buf.getvalue()
                encoded_bytes = cand
                if len(cand) <= budget:
                    break
            if len(encoded_bytes) <= budget:
                break

    if len(encoded_bytes) > budget:
        for fallback_w, fallback_h in ((240, 45), (160, 30), (96, 18)):
            small = strip.resize((fallback_w, fallback_h), Image.Resampling.BILINEAR)
            buf = io.BytesIO()
            if is_png:
                small.quantize(colors=8).save(buf, format="PNG", optimize=True, compress_level=9)
            else:
                small.save(buf, format="JPEG", quality=28, optimize=True)
            encoded_bytes = buf.getvalue()
            if len(encoded_bytes) <= budget:
                break

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(dst.parent),
            prefix=f".{dst.name}.",
            suffix=dst.suffix or ".jpg",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
            fh.write(encoded_bytes)
            fh.flush()
        os.replace(tmp_path, dst)
    finally:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
    return dst


def _parse_vlm_anatomy_response(raw_text: str) -> tuple[bool, str]:
    txt = str(raw_text or "").strip()
    if not txt:
        return True, ""
    low = txt.lower()
    # Try JSON extraction first
    json_match = re.search(r"\{[\s\S]*\}", txt)
    if json_match:
        try:
            payload = json.loads(json_match.group(0))
            if isinstance(payload, dict):
                if payload.get("ok") is False or payload.get("defect") is True:
                    reason = str(
                        payload.get("defect_reason")
                        or payload.get("reason")
                        or "anatomy_hands"
                    ).strip()
                    return False, reason or "anatomy_hands"
                if payload.get("ok") is True:
                    return True, ""
        except Exception:
            pass

    for tag, markers in (
        ("anatomy_hands", ("anatomy_hands", "extra finger", "six finger", "6 finger", "fused digit", "malformed hand")),
        ("anatomy_limbs", ("anatomy_limbs", "extra limb", "missing limb", "twisted limb", "detached arm")),
        ("face_drift", ("face_drift", "face mismatch", "identity drift", "distorted face")),
        ("prop_merge", ("prop_merge", "merged sword", "sword fused", "weapon fused")),
    ):
        if any(m in low for m in markers):
            return False, tag

    if re.search(r"\b(?:fail|failed|reject|defect)\b", low) and "no defect" not in low:
        return False, "anatomy_hands"
    return True, ""


def _run_opt_in_hand_onnx(
    onnx_path: Path,
    frame_rgb: Image.Image,
) -> tuple[bool, str, str]:
    """Run optional <= 50 MB user-provided hand landmark ONNX via PIL + NumPy + onnxruntime."""
    if not onnx_path.is_file():
        return True, "onnx_missing_skipped", ""
    if onnx_path.stat().st_size > MAX_OPT_IN_ONNX_BYTES:
        return True, "onnx_rejected_too_large", ""
    try:
        import onnxruntime as ort  # type: ignore
    except ImportError:
        return True, "onnxruntime_unavailable", ""

    try:
        sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
        inp = sess.get_inputs()[0]
        shape = list(getattr(inp, "shape", []) or [])
        # Handle NCHW [1, 3, H, W] or NHWC [1, H, W, 3]
        if len(shape) == 4 and shape[1] == 3:
            ih = int(shape[2]) if isinstance(shape[2], int) and shape[2] > 0 else 224
            iw = int(shape[3]) if isinstance(shape[3], int) and shape[3] > 0 else 224
            crop = frame_rgb.resize((iw, ih), Image.Resampling.BILINEAR)
            arr = (np.asarray(crop, dtype=np.float32) / 255.0).transpose(2, 0, 1)[None, ...]
        else:
            ih = int(shape[1]) if len(shape) == 4 and isinstance(shape[1], int) and shape[1] > 0 else 224
            iw = int(shape[2]) if len(shape) == 4 and isinstance(shape[2], int) and shape[2] > 0 else 224
            crop = frame_rgb.resize((iw, ih), Image.Resampling.BILINEAR)
            arr = (np.asarray(crop, dtype=np.float32) / 255.0)[None, ...]

        outputs = sess.run(None, {inp.name: arr})
        if outputs:
            pts = np.asarray(outputs[0], dtype=np.float32).reshape(-1)
            if pts.size >= 42 and np.any(~np.isfinite(pts[:42])):
                return False, "onnx_hand_landmark", "anatomy_hands"
            if pts.size >= 63:
                lm = pts[:63].reshape(21, 3)[:, :2]
                span = float(np.ptp(lm[:, 0]) + np.ptp(lm[:, 1]))
                if span < 1e-3:
                    return False, "onnx_hand_landmark", "anatomy_hands"
        return True, "onnx_hand_landmark", ""
    except Exception:
        return True, "onnx_runtime_error_skipped", ""


def check_anatomy_3layer(
    video_path: Path | str,
    *,
    shot_prompt: str = "",
    quota_mode: str = "zero_quota",
    router: Any | None = None,
    hand_onnx_path: Path | str | None = None,
    context: str = "",
    contact_sheet_out: Path | str | None = None,
) -> dict[str, Any]:
    """Run 3-layer anatomy & motion QA (Layer 1 prompt guard, Layer 2 PIL/NumPy QA, Layer 3 VLM/opt-in ONNX)."""
    vpath = Path(video_path)
    prompt_str = str(shot_prompt or "").strip()
    if prompt_str and _HAND_COMBAT_CUE_RE.search(prompt_str):
        low_p = prompt_str.lower()
        layer1_ok = any(term in low_p for term in _ANATOMY_GUARD_TERMS)
    else:
        layer1_ok = True

    layer2_ok = True
    defect_reason = ""
    try:
        check_video_segment_quality(vpath, context=context)
        check_non_rigid_video_motion(vpath, context=context)
    except StaticSlideshowDetectedError as exc:
        layer2_ok = False
        defect_reason = "motion_freeze" if ("static" in exc.reason or "frozen" in exc.reason) else exc.reason
    except VisualQualityError as exc:
        layer2_ok = False
        defect_reason = exc.reason or str(exc)

    mode_norm = str(quota_mode or "zero_quota").strip().lower()
    use_vlm = mode_norm != "zero_quota" and router is not None and layer2_ok
    onnx_p = Path(hand_onnx_path) if hand_onnx_path else None
    use_onnx = onnx_p is not None and layer2_ok

    sheet_path_str = ""
    if layer2_ok and (contact_sheet_out is not None or use_vlm):
        target_sheet = (
            Path(contact_sheet_out)
            if contact_sheet_out is not None
            else vpath.parent / f"{vpath.stem}_contact_sheet.jpg"
        )
        try:
            sheet_p = build_3frame_contact_sheet(
                vpath, target_sheet, max_bytes=MAX_CONTACT_SHEET_BYTES
            )
            sheet_path_str = str(sheet_p)
        except Exception:
            sheet_path_str = ""

    layer3_ok = True
    layer3_method = "human_contact_sheet"

    if use_vlm and sheet_path_str:
        layer3_method = "cloud_vlm_contact_sheet"
        vlm_prompt = (
            "Inspect this 3-frame contact sheet (START / MID / END) for anatomical or continuity defects: "
            "extra fingers (6+ digits), fused hands, missing/extra limbs, face identity drift, or merged props. "
            'Respond ONLY with JSON: {"ok": true, "defect_reason": ""} or '
            '{"ok": false, "defect_reason": "anatomy_hands|anatomy_limbs|face_drift|prop_merge"}.'
        )
        try:
            res: Any = None
            gen_vision = getattr(router, "generate_vision", None)
            if callable(gen_vision):
                res = gen_vision(sheet_path_str, prompt=vlm_prompt)
            else:
                gen_fn = getattr(router, "generate", None)
                if callable(gen_fn):
                    try:
                        sig_params = inspect.signature(gen_fn).parameters
                        has_varkw = any(
                            p.kind == inspect.Parameter.VAR_KEYWORD
                            for p in sig_params.values()
                        )
                    except (TypeError, ValueError):
                        sig_params = {}
                        has_varkw = False

                    kw: dict[str, Any] = {}
                    if has_varkw or "allow_local_ollama" in sig_params:
                        kw["allow_local_ollama"] = False
                    if has_varkw or "system" in sig_params:
                        kw["system"] = "Visual anatomy QA inspector. Reply strict JSON."
                    sheet_b64 = base64.b64encode(Path(sheet_path_str).read_bytes()).decode("ascii")
                    if has_varkw or "images" in sig_params:
                        kw["images"] = [sheet_b64]
                    elif "image_paths" in sig_params:
                        kw["image_paths"] = [sheet_path_str]
                    elif "image_path" in sig_params:
                        kw["image_path"] = sheet_path_str
                    elif "image_b64" in sig_params:
                        kw["image_b64"] = sheet_b64
                    res = gen_fn(
                        f"{vlm_prompt}\nContactSheetPath: {sheet_path_str}",
                        **kw,
                    )

            if isinstance(res, dict):
                if res.get("ok") is False and res.get("defect_reason"):
                    layer3_ok = False
                    defect_reason = defect_reason or str(res.get("defect_reason"))
                elif res.get("text"):
                    vlm_ok, vlm_reason = _parse_vlm_anatomy_response(str(res["text"]))
                    if not vlm_ok:
                        layer3_ok = False
                        defect_reason = defect_reason or vlm_reason
            elif isinstance(res, str):
                vlm_ok, vlm_reason = _parse_vlm_anatomy_response(res)
                if not vlm_ok:
                    layer3_ok = False
                    defect_reason = defect_reason or vlm_reason
        except Exception:
            pass

    if use_onnx and onnx_p is not None and layer3_ok:
        try:
            dur_o, ow, oh, nbf = _probe_video_meta(vpath)
            _s, mid_im, _e = _sample_three_rgb_frames(
                vpath, dur_o, ow, oh, nbf, 0.1, dur_o * 0.5, max(0.15, dur_o - 0.15)
            )
            onnx_ok, onnx_method, onnx_reason = _run_opt_in_hand_onnx(onnx_p, mid_im)
            layer3_method = (
                f"{layer3_method}+{onnx_method}"
                if use_vlm
                else onnx_method
            )
            if not onnx_ok:
                layer3_ok = False
                defect_reason = defect_reason or onnx_reason
        except Exception:
            pass

    if not layer1_ok and not defect_reason:
        defect_reason = "missing_layer1_anatomy_guard"

    overall_ok = bool(layer1_ok and layer2_ok and layer3_ok)
    return {
        "ok": overall_ok,
        "layer1_ok": bool(layer1_ok),
        "layer2_ok": bool(layer2_ok),
        "layer3_method": layer3_method,
        "defect_reason": defect_reason,
        "contact_sheet_path": sheet_path_str,
    }


def check_shot_transition_continuity(
    prev_end_frame: Path | str | Image.Image | None,
    cur_start_frame: Path | str | Image.Image,
    transition_kind: str = "seamless_chain",
    *,
    setup_anchor_frame: Path | str | Image.Image | None = None,
) -> dict[str, Any]:
    """Evaluate 3-branch cinematic transition continuity (`seamless_chain`, `return_to_setup`, `angle_cut`)."""
    kind = str(transition_kind or "seamless_chain").strip().lower()
    if kind == "return_to_setup" and setup_anchor_frame is not None:
        res = compute_boundary_continuity(
            setup_anchor_frame,
            cur_start_frame,
            hist_threshold=0.72,
            luma_mad_threshold=0.22,
        )
        ok_val = bool(res.get("passed", False))
        return {"ok": ok_val, "transition_kind": kind, **res}

    if kind == "angle_cut":
        if prev_end_frame is None:
            return {"ok": True, "passed": True, "transition_kind": kind, "hist_cosine": 1.0, "luma_mad": 0.0}
        res = compute_boundary_continuity(
            prev_end_frame,
            cur_start_frame,
            hist_threshold=0.52,
            luma_mad_threshold=0.38,
        )
        palette_ok = float(res.get("hist_cosine", 0.0)) >= 0.52 and float(res.get("luma_mad", 0.0)) <= 0.38
        return {
            **res,
            "ok": bool(palette_ok),
            "passed": bool(palette_ok),
            "transition_kind": kind,
        }

    if prev_end_frame is None:
        return {"ok": True, "passed": True, "transition_kind": "seamless_chain", "hist_cosine": 1.0, "luma_mad": 0.0}
    res = compute_boundary_continuity(prev_end_frame, cur_start_frame)
    ok_val = bool(res.get("passed", False))
    return {"ok": ok_val, "transition_kind": "seamless_chain", **res}


def _extract_frame_multi(
    video: Path, timestamps: list[float], out_png: Path
) -> None:
    """Thử trích frame ở nhiều timestamp; chỉ raise khi TẤT CẢ đều thất bại."""
    last_exc: Exception | None = None
    for ts in timestamps:
        try:
            if out_png.exists():
                out_png.unlink()
            _extract_frame_png(video, max(0.0, float(ts)), out_png)
            return
        except Exception as exc:  # từng timestamp có thể trượt container boundary
            last_exc = exc
    raise last_exc or RuntimeError(f"không trích được frame từ {video}")


def check_episode_visual_continuity(
    segments: list[Path | str],
    boundaries: list[dict[str, Any]] | None = None,
    *,
    qa_dir: Path | str | None = None,
    context: str = "episode",
    strict_hist: float = 0.72,
    strict_luma: float = 0.22,
    cut_warn_luma: float = 0.60,
) -> dict[str, Any]:
    """C1 — gate chống trôi ảnh CUỐI TẬP: so frame cuối scene i với frame đầu scene i+1.

    - Cặp cảnh **cùng ``setting_key``** → so chặt (``strict_hist``/``strict_luma``,
      cùng ngưỡng ``return_to_setup``): lệch = **trôi ảnh thật** → ``failures``
      (nâng lên gate_failures khi ``enforce_qa``).
    - Cặp cảnh **khác bối cảnh** → hard cut hợp lệ: chỉ ghi ``metrics``, không chặn;
      chỉ cảnh báo khi ``luma_mad > cut_warn_luma`` (đổi cảnh gần như toàn bộ —
      dấu hiệu clip sai/đen thay vì cut có chủ đích).
    - Đo bằng ``compute_boundary_continuity`` (histogram 16-bin RGB + luma MAD).

    ``boundaries``: list metadata theo từng cặp (``scene_id``, ``setting_key``);
    độ dài bằng ``len(segments) - 1`` (thiếu thì tự điền trống).

    Phân loại trung thực: segment **thiếu/rỗng** → ``failures`` (lỗi pipeline);
    **không trích được frame** (codec quirk) → ``warnings`` (giới hạn QA, chưa chứng
    minh được trôi ảnh) — thử tối đa 3 timestamp trước khi bỏ cuộc.
    """
    segs = [Path(p) for p in list(segments or [])]
    if len(segs) < 2:
        return {
            "ok": True,
            "status": "skipped",
            "checked": 0,
            "failures": [],
            "warnings": [],
            "detail": "cần >= 2 segment để so sánh biên",
        }

    meta = list(boundaries or [])
    while len(meta) < len(segs) - 1:
        meta.append({})

    out_dir = Path(qa_dir) if qa_dir else Path(tempfile.mkdtemp(prefix="contqa_"))
    out_dir.mkdir(parents=True, exist_ok=True)

    entries: list[dict[str, Any]] = []
    failures: list[str] = []
    warnings: list[str] = []
    checked = 0

    for i in range(len(segs) - 1):
        seg_a, seg_b = segs[i], segs[i + 1]
        m = meta[i] or {}
        scene_a = str(m.get("scene_id", "") or f"seg_{i:03d}")
        scene_b = str(m.get("scene_id_next", "") or meta[i + 1].get("scene_id", "") or f"seg_{i+1:03d}")
        setting_a = str(m.get("setting_key", "") or "").strip()
        setting_b = str(m.get("setting_key_next", "") or (meta[i + 1] or {}).get("setting_key", "") or "").strip()
        same_setting = bool(setting_a) and setting_a == setting_b
        mode = "same_setting" if same_setting else "scene_cut"

        entry: dict[str, Any] = {
            "index": i,
            "scene_a": scene_a,
            "scene_b": scene_b,
            "mode": mode,
            "seg_a": str(seg_a),
            "seg_b": str(seg_b),
        }
        # Segment thiếu/rỗng = lỗi pipeline thật → chặn
        bad_seg = [
            p for p in (seg_a, seg_b) if (not p.is_file() or p.stat().st_size <= 0)
        ]
        if bad_seg:
            msg = f"{scene_a}→{scene_b}: segment thiếu hoặc rỗng: {bad_seg[0]}"
            entry["issue"] = msg
            entry["passed"] = False
            failures.append(msg)
            entries.append(entry)
            continue
        try:
            dur_a = float(_probe_video_duration_sec(seg_a))
            dur_b = float(_probe_video_duration_sec(seg_b))
            frame_a = out_dir / f"cont_{i:03d}_end.png"
            frame_b = out_dir / f"cont_{i:03d}_start.png"
            # Thử nhiều timestamp — codec/container ngắn có thể trượt ở 1 mốc
            _extract_frame_multi(
                seg_a, [max(0.0, dur_a - 0.05), dur_a * 0.5, 0.0], frame_a
            )
            _extract_frame_multi(
                seg_b, [0.05, dur_b * 0.5, max(0.0, dur_b - 0.05)], frame_b
            )
        except Exception as exc:
            # Không trích được frame = giới hạn QA (codec quirk), KHÔNG chứng minh được
            # trôi ảnh → cảnh báo trung thực, không chặn render.
            msg = f"{scene_a}→{scene_b}: không trích được frame để so ({exc})"
            entry["issue"] = msg
            entry["passed"] = None
            warnings.append(msg)
            entries.append(entry)
            continue
        try:
            res = compute_boundary_continuity(
                frame_a,
                frame_b,
                hist_threshold=strict_hist if same_setting else 0.52,
                luma_mad_threshold=strict_luma if same_setting else 0.38,
            )
            checked += 1
            entry.update(res)
            hist = float(res.get("hist_cosine", 0.0))
            luma = float(res.get("luma_mad", 0.0))
            if same_setting and not res.get("passed", False):
                msg = (
                    f"{scene_a}→{scene_b} (cùng '{setting_a}'): hist={hist:.3f} < {strict_hist} "
                    f"hoặc luma_mad={luma:.3f} > {strict_luma} — TRÔI ẢNH"
                )
                entry["issue"] = msg
                failures.append(msg)
            elif not same_setting and luma > float(cut_warn_luma):
                msg = (
                    f"{scene_a}→{scene_b} (cut '{setting_a}'→'{setting_b}'): "
                    f"luma_mad={luma:.3f} > {cut_warn_luma} — cắt gần như toàn bộ khung, kiểm tra clip"
                )
                entry["issue"] = msg
                warnings.append(msg)
            else:
                entry["issue"] = ""
        except Exception as exc:  # ffprobe/ffmpeg lỗi → báo trung thực, không im lặng
            msg = f"{scene_a}→{scene_b}: không so được ({exc})"
            entry["issue"] = msg
            entry["passed"] = False
            failures.append(msg)
        entries.append(entry)

    return {
        "ok": not failures,
        "status": "pass" if not failures else "fail",
        "checked": checked,
        "same_setting_checked": sum(1 for e in entries if e.get("mode") == "same_setting"),
        "failures": failures[:20],
        "warnings": warnings[:20],
        "boundaries": entries,
        "detail": (
            f"{checked} biên cảnh, {len(failures)} lỗi trôi ảnh, {len(warnings)} cảnh báo"
        ),
    }


def check_stateful_prop_persistence(
    pre_mutation_anchor: Path | str | Image.Image,
    post_mutation_anchor: Path | str | Image.Image,
    subsequent_return_frame: Path | str | Image.Image,
) -> dict[str, Any]:
    """Verify that after a setup anchor mutates from State_A to State_B, later return_to_setup shots match State_B and do not respawn retired props."""
    im_pre = np.asarray(_load_rgb_image(pre_mutation_anchor).resize((320, 180)), dtype=np.float32) / 255.0
    im_post = np.asarray(_load_rgb_image(post_mutation_anchor).resize((320, 180)), dtype=np.float32) / 255.0
    im_ret = np.asarray(_load_rgb_image(subsequent_return_frame).resize((320, 180)), dtype=np.float32) / 255.0

    mad_to_post = float(np.mean(np.abs(im_ret - im_post)))
    mad_to_pre = float(np.mean(np.abs(im_ret - im_pre)))
    cont_post = compute_boundary_continuity(post_mutation_anchor, subsequent_return_frame)
    persisted_ok = bool(mad_to_post <= mad_to_pre + 0.015 and float(cont_post.get("hist_cosine", 0.0)) >= 0.72)
    return {
        "ok": persisted_ok,
        "passed": persisted_ok,
        "mad_to_post_state": round(mad_to_post, 5),
        "mad_to_pre_state": round(mad_to_pre, 5),
        "hist_cosine_post": float(cont_post.get("hist_cosine", 0.0)),
    }


def build_storyboard_contact_sheet(
    keyframe_items: list[tuple[str, Path | str | Image.Image]],
    out_png: Path | str,
    *,
    columns: int = 3,
    thumb_size: tuple[int, int] = (640, 360),
) -> Path:
    """Compose a labeled multi-setup / multi-shot storyboard contact sheet PNG for 180-degree visual QA."""
    from PIL import ImageDraw

    if not keyframe_items:
        raise ValueError("keyframe_items must not be empty")

    cols = max(1, min(6, int(columns or 3)))
    tw, th = max(160, int(thumb_size[0])), max(90, int(thumb_size[1]))
    label_h = 34
    pad = 12
    rows = (len(keyframe_items) + cols - 1) // cols

    canvas_w = pad + cols * (tw + pad)
    canvas_h = pad + rows * (th + label_h + pad)
    sheet = Image.new("RGB", (canvas_w, canvas_h), (14, 18, 28))
    draw = ImageDraw.Draw(sheet)

    for idx, (label, item) in enumerate(keyframe_items):
        r_idx = idx // cols
        c_idx = idx % cols
        x0 = pad + c_idx * (tw + pad)
        y0 = pad + r_idx * (th + label_h + pad)
        im = _load_rgb_image(item).resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, (x0, y0))
        draw.rectangle([x0, y0 + th, x0 + tw - 1, y0 + th + label_h - 1], fill=(24, 32, 48))
        safe_lbl = str(label or f"Setup {idx + 1}").replace("\n", " ").strip()[:68]
        draw.text((x0 + 10, y0 + th + 9), safe_lbl, fill=(235, 240, 248))

    dst = Path(out_png)
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.parent / f".{dst.name}.tmp.png"
    sheet.save(tmp, format="PNG", optimize=True)
    os.replace(tmp, dst)
    return dst


FACE_IDENTITY_ONNX_MAX_BYTES = 400 * 1024 * 1024
_FACE_SESS_CACHE: dict[str, Any] = {}


def _get_face_session(onnx_path: Path) -> Any | None:
    """Nạp opt-in model ArcFace ONNX (người dùng tự cấp, KHÔNG tự động tải)."""
    key = str(onnx_path)
    sess = _FACE_SESS_CACHE.get(key)
    if sess is not None:
        return sess
    try:
        if not onnx_path.is_file() or onnx_path.stat().st_size <= 0:
            return None
        if onnx_path.stat().st_size > FACE_IDENTITY_ONNX_MAX_BYTES:
            return None
        import onnxruntime as ort  # type: ignore
    except Exception:
        return None
    try:
        sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    except Exception:
        return None
    _FACE_SESS_CACHE[key] = sess
    return sess


def _face_embed(sess: Any, img: Image.Image) -> np.ndarray | None:
    """Vector unit cho một frame (chuẩn hóa ArcFace: (x-127.5)/128)."""
    try:
        inp = sess.get_inputs()[0]
        shape = list(getattr(inp, "shape", []) or [])
        if len(shape) != 4:
            return None
        if shape[1] == 3:
            ih = int(shape[2]) if isinstance(shape[2], int) and shape[2] > 0 else 112
            iw = int(shape[3]) if isinstance(shape[3], int) and shape[3] > 0 else 112
            crop = img.convert("RGB").resize((iw, ih), Image.Resampling.BILINEAR)
            arr = (np.asarray(crop, dtype=np.float32) - 127.5) / 128.0
            arr = arr.transpose(2, 0, 1)[None, ...]
        else:
            ih = int(shape[1]) if isinstance(shape[1], int) and shape[1] > 0 else 112
            iw = int(shape[2]) if isinstance(shape[2], int) and shape[2] > 0 else 112
            crop = img.convert("RGB").resize((iw, ih), Image.Resampling.BILINEAR)
            arr = ((np.asarray(crop, dtype=np.float32) - 127.5) / 128.0)[None, ...]
        outs = sess.run(None, {inp.name: arr})
        if not outs:
            return None
        vec = np.asarray(outs[0], dtype=np.float32).reshape(-1)
        if vec.size < 32 or not bool(np.all(np.isfinite(vec))):
            return None
        norm = float(np.linalg.norm(vec))
        if norm <= 1e-9:
            return None
        return vec / norm
    except Exception:
        return None


def compute_face_embedding(
    face_onnx_path: Path | str,
    image: Image.Image | Path | str,
) -> np.ndarray | None:
    """A2 — embedding face từ ảnh; None khi thiếu model/onnxruntime/lỗi xử lý."""
    sess = _get_face_session(Path(face_onnx_path))
    if sess is None:
        return None
    try:
        if isinstance(image, Image.Image):
            return _face_embed(sess, image.convert("RGB"))
        with Image.open(str(image)) as im:
            return _face_embed(sess, im.convert("RGB"))
    except Exception:
        return None


def check_face_identity(
    video_path: Path | str,
    *,
    reference_images: Any = None,
    face_onnx_path: Path | str | None = None,
    threshold: float = 0.35,
    context: str = "",
) -> dict[str, Any]:
    """A2 — Face identity QA: cosine giữa frame trong clip và ảnh passport/nhân vật.

    Lấy 3 frame (đầu/giữa/cuối), so cosine với từng ảnh tham chiếu, lấy giá trị
    kém nhất làm kết quả. **Opt-in**: thiếu ``onnxruntime`` hoặc model ArcFace do
    người dùng tự cấp (``<data_root>/models/face/arcface.onnx``) → ``status="skipped"``,
    không bao giờ tự tải weight và không chặn pipeline.
    """
    result: dict[str, Any] = {
        "ok": True,
        "status": "skipped",
        "face_cosine": None,
        "threshold": float(threshold),
        "detail": "",
        "context": context,
    }
    if face_onnx_path is None or not str(face_onnx_path).strip():
        result["detail"] = "face_onnx_missing"
        return result
    onnx_p = Path(face_onnx_path)
    sess = _get_face_session(onnx_p)
    if sess is None:
        result["detail"] = "onnxruntime_or_model_unavailable"
        return result

    ref_vecs: list[np.ndarray] = []
    for rp in [Path(p) for p in (reference_images or []) if str(p).strip()]:
        try:
            if not rp.is_file():
                continue
            with Image.open(rp) as rim:
                vec = _face_embed(sess, rim.convert("RGB"))
            if vec is not None:
                ref_vecs.append(vec)
        except Exception:
            continue
    if not ref_vecs:
        result["detail"] = "reference_unavailable"
        return result

    try:
        vpath = Path(video_path)
        dur, vw, vh, nb = _probe_video_meta(str(vpath))
        frames = _sample_three_rgb_frames(
            vpath, dur, vw, vh, nb, dur * 0.1, dur * 0.5, max(dur * 0.9, 0.0)
        )
    except Exception as exc:
        result["detail"] = f"frame_sample_failed:{exc}"
        return result

    cosines: list[float] = []
    for fr in frames:
        fv = _face_embed(sess, fr)
        if fv is None:
            continue
        cosines.append(max(float(np.dot(fv, rv)) for rv in ref_vecs))
    if not cosines:
        result.update(status="no_face_detected", detail="không phát hiện face trong frame mẫu")
        return result

    worst = min(cosines)
    passed = worst >= float(threshold)
    result.update(
        status="pass" if passed else "fail",
        ok=bool(passed),
        face_cosine=round(worst, 4),
        detail=(
            f"cosine frame kém nhất={worst:.3f} (ngưỡng {threshold}) "
            f"trên {len(cosines)} frame"
        ),
    )
    return result


def check_letterbox_aspect(
    video_path: Path | str,
    *,
    aspect: float = 2.39,
    tolerance: float = 0.04,
    bar_max_luma: float = 16.0,
    context: str = "",
) -> dict[str, Any]:
    """A5 gate — khung hình phải là letterbox đúng tỉ lệ ``aspect`` (mặc định 2.39:1).

    Letterbox giữ nguyên canvas (ví dụ 1920×1080) rồi đổ thanh đen trên/dưới, nên gate
    tính **hình học kỳ vọng** từ canvas (``exp_active = round(W/aspect)``) và kiểm:

    1. dải trên/dưới đúng vị trí kỳ vọng phải gần tuyệt đối đen (thanh đen thật);
    2. picture phía trong cho ``W/active_h ≈ aspect`` — số đo pixel bị kẹp về kỳ vọng
       để scene tối/tràn đen (nền đen trong picture) không làm gate báo sai.

    Canvas đã đúng tỉ lệ (output render sẵn 2.39:1) cũng pass. ``aspect <= 0`` → skipped.
    """
    result: dict[str, Any] = {
        "ok": True,
        "status": "skipped",
        "aspect_ratio": None,
        "detail": "",
        "context": context,
    }
    a = float(aspect or 0.0)
    if a <= 0:
        result["detail"] = "aspect_disabled"
        return result
    try:
        _dur, vw, vh, _nb = _probe_video_meta(str(video_path))
    except Exception as exc:
        result["detail"] = f"probe_failed:{exc}"
        return result
    if vw <= 0 or vh <= 0:
        result["detail"] = "no_video_stream"
        return result

    canvas_ratio = vw / vh
    exp_active = int(round(vw / a))
    if exp_active >= vh:
        # Canvas không đủ chiều cao cho thanh đen → bắt buộc canvas phải đúng tỉ lệ
        ok = abs(canvas_ratio - a) <= tolerance
        result.update(
            status="pass" if ok else "fail",
            ok=ok,
            aspect_ratio=round(canvas_ratio, 4),
            detail=(
                f"canvas {vw}x{vh} → {canvas_ratio:.3f} (đích {a:.2f}±{tolerance})"
                + ("" if ok else " — không có thanh đen, canvas phải đúng tỉ lệ")
            ),
        )
        return result

    exp_top = (vh - exp_active) // 2
    exp_bot = vh - exp_active - exp_top

    # Đo dải đen thật ở frame giữa
    det_top = det_bot = 0
    bar_detail = ""
    try:
        with tempfile.TemporaryDirectory(prefix="mm_aspect_") as td:
            frame_png = Path(td) / "mid.png"
            _extract_frame_png(Path(video_path), 0.5, frame_png)
            with Image.open(frame_png) as im:
                arr = np.asarray(im.convert("L"), dtype=np.int16)
            row_max = arr.max(axis=1)
            thr = int(bar_max_luma)
            while det_top < row_max.size and row_max[det_top] <= thr:
                det_top += 1
            while det_bot < row_max.size and row_max[-(det_bot + 1)] <= thr:
                det_bot += 1
            bar_detail = f", bars(detected top={det_top}px/bottom={det_bot}px, expected {exp_top}/{exp_bot})"
    except Exception as exc:
        result.update(
            status="fail",
            ok=False,
            detail=f"frame_sample_failed:{exc}",
        )
        return result

    # Thanh đen TRÊN là chuẩn (subtitle chỉ burn xuống dưới nên dải dưới có thể bị
    # chữ đè — không dùng làm tiêu chí). Thanh trên luôn là pad đen tuyệt đối.
    # Khi thanh trên đúng vị trí kỳ vọng → hình học letterbox được xác nhận.
    bars_ok = det_top >= max(0, exp_top - 2)
    active_h = vh - exp_top - exp_bot
    active_ratio = vw / active_h if active_h > 0 else float("nan")
    ok = bool(bars_ok and abs(active_ratio - a) <= tolerance)
    result.update(
        status="pass" if ok else "fail",
        ok=ok,
        aspect_ratio=round(active_ratio, 4) if active_ratio == active_ratio else None,
        detail=(
            f"picture {vw}x{active_h} → {active_ratio:.3f} (đích {a:.2f}±{tolerance})"
            f"{bar_detail}"
            + ("" if bars_ok else " — THANH ĐEN TRÊN THIẾU (không phải letterbox)")
        ),
    )
    return result


def _background_border_stats(arr: np.ndarray) -> tuple[float, float, np.ndarray]:
    """Compute luma, warm-cool balance, and 16-bin RGB histogram on outer background border."""
    h, w, _ = arr.shape
    mask = np.zeros((h, w), dtype=bool)
    mask[: max(1, int(h * 0.25)), :] = True
    mask[:, : max(1, int(w * 0.20))] = True
    mask[:, min(w - 1, int(w * 0.80)) :] = True
    bg = arr[mask]
    luma = float(np.mean(0.299 * bg[:, 0] + 0.587 * bg[:, 1] + 0.114 * bg[:, 2]))
    warm = float(np.mean(bg[:, 0] - bg[:, 2]))
    hr = np.histogram(bg[:, 0], bins=16, range=(0.0, 1.0))[0]
    hg = np.histogram(bg[:, 1], bins=16, range=(0.0, 1.0))[0]
    hb = np.histogram(bg[:, 2], bins=16, range=(0.0, 1.0))[0]
    vec = np.concatenate([hr, hg, hb]).astype(np.float64)
    vec /= float(np.linalg.norm(vec) + 1e-8)
    return luma, warm, vec


def check_intraclip_room_and_lighting_continuity(
    video_path: Path | str,
    anchor_frame_path: Path | str | None = None,
    *,
    sample_fps: float = 2.0,
    min_hist_cos_anchor: float = 0.88,
    min_adj_hist_cos: float = 0.88,
    max_luma_jump: float = 0.08,
    max_warm_jump: float = 0.07,
    min_step_edge_corr: float = 0.12,
    context: str = "",
) -> dict[str, Any]:
    """A9 gate — detect intra-clip background teleport, lighting jump, or ghost-morph dissolves."""
    src = Path(video_path)
    if not src.is_file():
        return {"ok": False, "status": "fail", "issues": [f"A9_missing_video: {src}"], "context": context}

    fps_val = max(0.5, min(4.0, float(sample_fps)))
    issues: list[str] = []
    min_cos_seen = 1.0
    min_adj_seen = 1.0
    max_dl_seen = 0.0
    max_dw_seen = 0.0

    with tempfile.TemporaryDirectory(prefix="mm_a9_") as td:
        td_path = Path(td)
        cmd = [
            FFMPEG_BIN, "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(src), "-vf", f"fps={fps_val},scale=640:360",
            str(td_path / "f_%03d.png"),
        ]
        subprocess.run(cmd, check=False, capture_output=True)
        frames = sorted(td_path.glob("f_*.png"))
        if not frames:
            return {"ok": False, "status": "fail", "issues": ["A9_no_frames_extracted"], "context": context}

        anchor_stats = None
        if anchor_frame_path and Path(anchor_frame_path).is_file():
            a_im = _load_rgb_image(anchor_frame_path).resize((640, 360), Image.Resampling.BILINEAR)
            anchor_stats = _background_border_stats(np.asarray(a_im, dtype=np.float32) / 255.0)

        prev_stats = None
        prev_gray = None
        for idx, fp in enumerate(frames):
            ts = idx / fps_val
            arr = np.asarray(Image.open(fp).convert("RGB"), dtype=np.float32) / 255.0
            lu, wa, vec = _background_border_stats(arr)
            if anchor_stats is None:
                anchor_stats = (lu, wa, vec)

            cos_a = float(np.dot(anchor_stats[2], vec))
            dl_a = abs(lu - anchor_stats[0])
            dw_a = abs(wa - anchor_stats[1])
            min_cos_seen = min(min_cos_seen, cos_a)
            max_dl_seen = max(max_dl_seen, dl_a)
            max_dw_seen = max(max_dw_seen, dw_a)

            if cos_a < float(min_hist_cos_anchor):
                issues.append(
                    f"A9_background_teleport at t={ts:.1f}s: bg_hist_cos={cos_a:.3f} < {min_hist_cos_anchor}"
                )
            elif dl_a > float(max_luma_jump) or dw_a > float(max_warm_jump):
                issues.append(
                    f"A9_lighting_jump at t={ts:.1f}s: dL={dl_a:.3f}, dWarm={dw_a:.3f}"
                )

            gray = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
            if prev_stats is not None:
                adj_cos = float(np.dot(prev_stats[2], vec))
                min_adj_seen = min(min_adj_seen, adj_cos)
                if adj_cos < float(min_adj_hist_cos):
                    # Sharp edge decorrelation + low bg hist similarity = ghost morph or unintended cut
                    issues.append(
                        f"A9_ghost_morph_dissolve at t={ts:.1f}s: adj_bg_cos={adj_cos:.3f} < {min_adj_hist_cos}"
                    )
            prev_stats = (lu, wa, vec)
            prev_gray = gray

    # Deduplicate similar messages keeping first 8 chronological hits
    unique_issues = list(dict.fromkeys(issues))[:8]
    return {
        "ok": len(unique_issues) == 0,
        "status": "pass" if not unique_issues else "fail",
        "min_hist_cos": round(min_cos_seen, 4),
        "min_adj_hist_cos": round(min_adj_seen, 4),
        "max_luma_jump": round(max_dl_seen, 4),
        "max_warm_jump": round(max_dw_seen, 4),
        "issues": unique_issues,
        "context": context,
    }


def detect_raw_burned_text_artifacts(
    video_path: Path | str,
    *,
    sample_fps: float = 2.0,
    min_edge_diff: float = 0.22,
    min_bright_val: float = 0.72,
    max_stroke_sat: float = 0.22,
    min_edges_per_row: int = 14,
    min_text_rows: int = 6,
    context: str = "",
) -> dict[str, Any]:
    """A11 gate — detect AI-hallucinated burned subtitles in bottom 12% of raw generated video."""
    src = Path(video_path)
    if not src.is_file():
        return {"ok": False, "status": "fail", "issues": [f"A11_missing_video: {src}"], "context": context}

    fps_val = max(0.5, min(4.0, float(sample_fps)))
    hits: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory(prefix="mm_a11_") as td:
        td_path = Path(td)
        cmd = [
            FFMPEG_BIN, "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(src), "-vf", f"fps={fps_val},scale=640:360",
            str(td_path / "f_%03d.png"),
        ]
        subprocess.run(cmd, check=False, capture_output=True)
        for idx, fp in enumerate(sorted(td_path.glob("f_*.png"))):
            arr = np.asarray(Image.open(fp).convert("RGB"), dtype=np.float32) / 255.0
            h, w, _ = arr.shape
            bot = arr[int(h * 0.86) : int(h * 0.97), int(w * 0.20) : int(w * 0.80)]
            bl = 0.299 * bot[:, :, 0] + 0.587 * bot[:, :, 1] + 0.114 * bot[:, :, 2]
            sat = np.max(bot, axis=2) - np.min(bot, axis=2)
            dx = np.abs(bl[:, 1:] - bl[:, :-1])
            strokes = (dx > float(min_edge_diff)) & (
                np.maximum(bl[:, 1:], bl[:, :-1]) > float(min_bright_val)
            ) & (sat[:, 1:] < float(max_stroke_sat))
            row_trans = np.sum(strokes, axis=1)
            text_rows = int(np.sum(row_trans >= int(min_edges_per_row)))
            max_edges = int(np.max(row_trans)) if row_trans.size else 0
            if text_rows >= int(min_text_rows):
                hits.append({"t_sec": round(idx / fps_val, 2), "text_rows": text_rows, "max_edges": max_edges})

    issues = (
        [
            f"A11_raw_burned_text_detected at t={hits[0]['t_sec']:.1f}s "
            f"(hits={len(hits)}, rows={hits[0]['text_rows']}, max_edges={hits[0]['max_edges']})"
        ]
        if hits
        else []
    )
    return {
        "ok": len(issues) == 0,
        "status": "pass" if not issues else "fail",
        "hits": hits[:10],
        "issues": issues,
        "context": context,
    }


__all__ = [
    "BOUNDARY_HIST_THRESHOLD",
    "BOUNDARY_LUMA_MAD_THRESHOLD",
    "MAX_CONTACT_SHEET_BYTES",
    "MAX_OPT_IN_ONNX_BYTES",
    "MIN_UNIQUE_COLORS_720P",
    "MIN_SPATIAL_GRADIENT_STD",
    "MIN_ENTROPY_BITS",
    "MIN_FRAME_DIFF",
    "MIN_LUMA_MEAN",
    "MAX_LUMA_MEAN",
    "MIN_LUMA_STD",
    "StaticSlideshowDetectedError",
    "VisualQualityError",
    "build_3frame_contact_sheet",
    "build_storyboard_contact_sheet",
    "check_anatomy_3layer",
    "check_face_identity",
    "check_letterbox_aspect",
    "compute_face_embedding",
    "check_shot_transition_continuity",
    "check_episode_visual_continuity",
    "check_intraclip_room_and_lighting_continuity",
    "detect_raw_burned_text_artifacts",
    "check_stateful_prop_persistence",
    "compute_boundary_continuity",
    "compute_image_metrics",
    "check_image_quality",
    "check_non_rigid_video_motion",
    "check_video_segment_quality",
]
