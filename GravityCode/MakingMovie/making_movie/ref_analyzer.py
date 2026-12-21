"""Bounded reference video analyzer using FFprobe, FFmpeg, Pillow, and NumPy."""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
import tempfile
import unicodedata
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN

from making_movie.models import (
    DEFAULT_DATA_ROOT,
    RefAnalysisResult,
    SubtitleStyleName,
    VideoTypeStyleProfile,
    atomic_write_json,
    read_json,
    utc_now_iso,
)


_PTS_TIME_RE = re.compile(r"pts_time:\s*([0-9]+(?:\.[0-9]+)?)")
_SCRIPT_CLAUSE_RE = re.compile(r"[^.!?;,。！？；\n]+[.!?;,。！？；]*")

# 10-genre style centroids:
# genre_id -> (subtitle_style, avg_shot_sec, avg_brightness, avg_saturation, warm_cool_bias)
_GENRE_STYLE_CENTROIDS: dict[str, tuple[str, float, float, float, float]] = {
    "action_martial": (SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value, 3.2, 0.36, 0.68, 0.35),
    "xianxia_3d_cg": (SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value, 4.0, 0.35, 0.52, -0.08),
    "scifi_apocalypse": (SubtitleStyleName.CINEMA_CLASSIC.value, 4.0, 0.29, 0.30, -0.38),
    "horror_spiritual": (SubtitleStyleName.CINEMA_CLASSIC.value, 5.0, 0.18, 0.16, -0.22),
    "mystery_detective": (SubtitleStyleName.CINEMA_CLASSIC.value, 4.6, 0.28, 0.26, 0.08),
    "western_magic": (SubtitleStyleName.CINEMA_CLASSIC.value, 4.2, 0.38, 0.62, -0.05),
    "historical_heroic": (SubtitleStyleName.CINEMA_CLASSIC.value, 4.5, 0.40, 0.58, 0.38),
    "urban_modern": (SubtitleStyleName.CINEMA_CLASSIC.value, 4.8, 0.48, 0.42, 0.14),
    "romance_urban_25d": (SubtitleStyleName.ROMANCE_WHITE_BOX.value, 5.4, 0.58, 0.44, 0.30),
    "slice_of_life_healing": (SubtitleStyleName.ROMANCE_WHITE_BOX.value, 5.6, 0.72, 0.34, 0.18),
}

_GENRE_LEXICON: dict[str, tuple[str, ...]] = {
    "xianxia_3d_cg": (
        "tiên hiệp", "linh khí", "linh thụ", "tu tiên", "kiếm khí", "thanh vân",
        "đạo hữu", "trúc cơ", "ngọc ấn", "pháp bảo", "đại điện", "vạn kiếm",
        "huyết ma", "cultivator", "daoist", "immortal", "spirit qi", "xianxia",
        "sword array", "sect",
    ),
    "action_martial": (
        "võ thuật", "quyền cước", "sát thủ", "đấu võ", "tung đòn", "chém",
        "phản đòn", "dao găm", "hành động", "cao thủ", "huyết chiến",
        "martial", "kung fu", "tonfa", "assassin", "brawl", "strike", "parry",
        "rooftop fight", "kick", "punch",
    ),
    "scifi_apocalypse": (
        "mạt thế", "tận thế", "cyberpunk", "plasma", "robot", "hologram",
        "tín hiệu", "trạm vũ trụ", "laser", "ngoài hành tinh", "cơ giáp",
        "exoskeleton", "apocalypse", "sci-fi", "orbital", "cyborg", "android",
        "megastructure", "mech",
    ),
    "horror_spiritual": (
        "kinh dị", "ma ám", "oan hồn", "từ đường", "âm khí", "bùa chú",
        "ma quái", "rùng rợn", "bóng ma", "xác sống", "lời nguyền",
        "ghost", "haunted", "curse", "spectral", "talisman", "exorcism", "horror",
        "phantom", "candlelight",
    ),
    "mystery_detective": (
        "thám tử", "án mạng", "manh mối", "hung thủ", "điều tra", "pháp y",
        "hồ sơ", "trinh thám", "bí ẩn", "vụ án", "hiện trường", "nghi phạm",
        "detective", "clue", "forensic", "suspect", "alibi", "noir", "murder",
        "investigate",
    ),
    "western_magic": (
        "ma thuật", "pháp sư", "cổ ngữ", "đũa phép", "học viện ma pháp",
        "ma pháp", "phép thuật", "tinh linh", "arcane", "wizard", "sorceress",
        "rune", "spellbook", "grimoire", "mage", "cathedral", "wand", "astrolabe",
    ),
    "historical_heroic": (
        "tướng quân", "sa trường", "triều đình", "hoàng cung", "binh lính",
        "công thành", "chiến mã", "sử thi", "cổ trang", "hoàng đế", "chiến trường",
        "general", "siege", "battalion", "emperor", "spear", "dynasty", "throne",
        "banner", "halberd",
    ),
    "urban_modern": (
        "đô thị", "tập đoàn", "giám đốc", "công ty", "cao ốc", "sân thượng",
        "nhà báo", "hiện đại", "thành phố", "văn phòng", "hợp đồng",
        "skyline", "corporate", "apartment", "office", "metropolitan",
        "journalist", "modern", "boardroom", "skyscraper",
    ),
    "romance_urban_25d": (
        "ngôn tình", "tình yêu", "hẹn hò", "hoàng hôn", "cánh hoa anh đào",
        "rung động", "nhớ nhung", "trái tim", "nắm tay", "yêu thương",
        "romance", "love", "blossom", "sunset", "crush", "embrace", "heart",
        "umbrella", "confess",
    ),
    "slice_of_life_healing": (
        "chữa lành", "đời thường", "quán cà phê", "miền quê", "nắng sớm",
        "vườn hoa", "bình yên", "trà chiều", "nhẹ nhàng", "làn gió",
        "slice of life", "healing", "cafe", "countryside", "breeze", "tea",
        "sketchbook", "peaceful", "morning", "garden",
    ),
}

_PACING_CLIMAX_RE = re.compile(
    r"!|！|chém|đánh|bùng\s+nổ|gào|nổ\s+tung|sấm\s+sét|tấn\s+công|lao\s+tới|hét|"
    r"\b(?:clash|strike|slash|explode|attack|roar|shatter|surge|kiss)\b",
    re.IGNORECASE,
)
_PACING_COOLDOWN_RE = re.compile(
    r"lắng\s+dịu|bình\s+minh|nhẹ\s+nhàng|lặng\s+lẽ|thì\s+thầm|thanh\s+bình|mỉm\s+cười|"
    r"\b(?:whisper|calm|peaceful|dawn|stillness|gentle|sigh|quiet)\b",
    re.IGNORECASE,
)
_CAMERA_GRAMMAR_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (
        re.compile(
            r"ngước\s+nhìn|nhìn\s+lên|nhìn\s+xuống|ngắm|trăng|cửa\s+sổ|vực\s+sâu|"
            r"\b(?:look(?:ing)?\s+up|gaz(?:e|ing)|moon|window|abyss|horizon)\b",
            re.IGNORECASE,
        ),
        "three_quarter_ots_gaze",
    ),
    (
        re.compile(
            r"rượt\s+đuổi|lao\s+tới|xông\s+lên|chém|đánh|vung|tấn\s+công|"
            r"\b(?:chase|dash|rush|strike|slash|clash|dodge|parry)\b",
            re.IGNORECASE,
        ),
        "dynamic_push",
    ),
    (
        re.compile(
            r"toàn\s+cảnh|biển\s+mây|đại\s+điện|thung\s+lũng|chiến\s+trường|đỉnh\s+núi|"
            r"\b(?:wide|panoramic|skyline|landscape|castle|cathedral|courtyard|palace)\b",
            re.IGNORECASE,
        ),
        "wide_crane",
    ),
    (
        re.compile(
            r"cận\s+mặt|thì\s+thầm|ánh\s+mắt|khóc|nụ\s+cười|nói|hét|trả\s+lời|"
            r"\b(?:close[\s-]*up|whisper|tears|smile|speak|shout|reply)\b",
            re.IGNORECASE,
        ),
        "closeup_lipsync",
    ),
)


def _subprocess_creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _run_subprocess(cmd: list[str], *, timeout_sec: float = 120.0) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout_sec,
        creationflags=_subprocess_creationflags(),
    )


def _parse_fps(rate_str: Any) -> float:
    if not rate_str:
        return 30.0
    text = str(rate_str).strip()
    if "/" in text:
        num_s, den_s = text.split("/", 1)
        try:
            num = float(num_s)
            den = float(den_s)
            if den > 0.0 and num > 0.0:
                return num / den
        except ValueError:
            return 30.0
    try:
        val = float(text)
        return val if val > 0.0 else 30.0
    except ValueError:
        return 30.0


def _probe_video(path: Path) -> dict[str, Any]:
    cmd = [
        FFPROBE_BIN,
        "-v",
        "error",
        "-show_format",
        "-show_streams",
        "-of",
        "json",
        str(path),
    ]
    proc = _run_subprocess(cmd, timeout_sec=30.0)
    if proc.returncode != 0:
        raise RuntimeError(
            f"ffprobe failed (rc={proc.returncode}) on {path}: {proc.stderr.strip()}"
        )
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"ffprobe returned invalid JSON for {path}: {exc}") from exc

    streams = payload.get("streams") or []
    fmt = payload.get("format") or {}

    video_stream = next(
        (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"),
        None,
    )
    if video_stream is None:
        raise RuntimeError(f"No video stream found in {path}")

    audio_stream = next(
        (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "audio"),
        None,
    )

    duration_raw = fmt.get("duration") or video_stream.get("duration") or 0.0
    try:
        duration_sec = max(0.0, float(duration_raw))
    except (TypeError, ValueError):
        duration_sec = 0.0

    width = int(video_stream.get("width") or 1280)
    height = int(video_stream.get("height") or 720)
    fps = _parse_fps(
        video_stream.get("avg_frame_rate") or video_stream.get("r_frame_rate")
    )
    video_codec = str(video_stream.get("codec_name") or "unknown")
    audio_codec = str(audio_stream.get("codec_name") or "none") if audio_stream else "none"

    return {
        "duration_sec": duration_sec,
        "width": width,
        "height": height,
        "fps": round(fps, 3),
        "video_codec": video_codec,
        "audio_codec": audio_codec,
    }


def compute_sample_windows(
    duration_sec: float, sample_duration_sec: float
) -> list[tuple[float, float]]:
    """Compute bounded (offset_sec, actual_window_sec) sampling windows."""
    budget = max(1.0, float(sample_duration_sec))
    if duration_sec <= 0.0:
        return [(0.0, 0.0)]

    if duration_sec <= 120.0:
        actual = min(budget, max(0.1, duration_sec))
        return [(0.0, actual)]

    half = max(1.0, budget / 2.0)
    raw_offsets = [60.0, min(duration_sec * 0.25, 3600.0)]
    windows: list[tuple[float, float]] = []
    seen_offsets: set[float] = set()
    for off in raw_offsets:
        off_r = round(off, 3)
        if off_r in seen_offsets:
            continue
        seen_offsets.add(off_r)
        remaining = duration_sec - off
        if remaining <= 0.1:
            continue
        actual = min(half, max(0.1, remaining))
        windows.append((off, actual))

    if not windows:
        actual = min(budget, max(0.1, duration_sec))
        windows.append((0.0, actual))
    return windows


_plan_sampling_windows = compute_sample_windows


def _count_scene_cuts(
    video_path: Path,
    offset_sec: float,
    window_sec: float,
    scene_threshold: float,
) -> int:
    vf = f"select='gt(scene,{scene_threshold:.3f})',showinfo"
    cmd = [
        FFMPEG_BIN,
        "-hide_banner",
        "-nostdin",
        "-threads",
        "4",
        "-ss",
        f"{offset_sec:.3f}",
        "-t",
        f"{window_sec:.3f}",
        "-i",
        str(video_path),
        "-an",
        "-vf",
        vf,
        "-f",
        "null",
        "-",
    ]
    proc = _run_subprocess(cmd, timeout_sec=120.0)
    if proc.returncode != 0 and not proc.stderr:
        return 0
    matches = _PTS_TIME_RE.findall(proc.stderr or "")
    return len(matches)


def _extract_sample_frames(
    video_path: Path,
    windows: list[tuple[float, float]],
    tmp_dir: Path,
    *,
    max_frames: int = 8,
) -> list[Path]:
    extracted: list[Path] = []
    if not windows:
        return extracted

    per_win = max(1, max_frames // len(windows))
    for idx, (off, win) in enumerate(windows):
        sample_fps = max(0.2, per_win / max(0.5, win))
        pattern = str(tmp_dir / f"win{idx}_%03d.png")
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-threads",
            "4",
            "-ss",
            f"{off:.3f}",
            "-t",
            f"{win:.3f}",
            "-i",
            str(video_path),
            "-an",
            "-vf",
            f"fps={sample_fps:.4f},scale=320:-1",
            "-frames:v",
            str(per_win),
            pattern,
        ]
        _run_subprocess(cmd, timeout_sec=90.0)

    extracted = sorted(tmp_dir.glob("win*.png"))
    if not extracted:
        fallback = tmp_dir / "fallback_001.png"
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-threads",
            "4",
            "-ss",
            f"{windows[0][0]:.3f}",
            "-i",
            str(video_path),
            "-an",
            "-vf",
            "scale=320:-1",
            "-frames:v",
            "1",
            str(fallback),
        ]
        _run_subprocess(cmd, timeout_sec=60.0)
        if fallback.exists():
            extracted = [fallback]

    return extracted[:max_frames]


def _analyze_frame_colors(
    frame_paths: list[Path], num_palette_colors: int
) -> tuple[list[str], float, float]:
    target_n = max(1, int(num_palette_colors))
    if not frame_paths:
        default_pal = ["#0d1321", "#1d2d44", "#3e5c76", "#f0a500", "#e0fbfc"]
        while len(default_pal) < target_n:
            default_pal.append(default_pal[-1])
        return default_pal[:target_n], 0.5, 0.5

    brightness_vals: list[float] = []
    saturation_vals: list[float] = []
    thumbs: list[Image.Image] = []

    for fp in frame_paths:
        with Image.open(fp) as raw_img:
            img = raw_img.convert("RGB")
            arr = np.asarray(img, dtype=np.float32) / 255.0
            cmax = arr.max(axis=2)
            cmin = arr.min(axis=2)
            delta = cmax - cmin
            brightness_vals.append(float(cmax.mean()))
            sat = np.where(cmax > 1e-6, delta / np.maximum(cmax, 1e-6), 0.0)
            saturation_vals.append(float(sat.mean()))
            thumbs.append(img.resize((160, 90), Image.Resampling.BILINEAR))

    avg_brightness = round(float(np.mean(brightness_vals)), 4)
    avg_saturation = round(float(np.mean(saturation_vals)), 4)

    mosaic = Image.new("RGB", (160, 90 * len(thumbs)))
    for i, thumb in enumerate(thumbs):
        mosaic.paste(thumb, (0, i * 90))
        thumb.close()

    quantized = mosaic.quantize(colors=target_n, method=Image.Quantize.MEDIANCUT)
    raw_palette = quantized.getpalette() or []
    color_counts = quantized.getcolors(maxcolors=max(256, target_n * 4)) or []
    color_counts.sort(key=lambda item: item[0], reverse=True)

    hex_colors: list[str] = []
    for _count, pal_idx in color_counts:
        base = int(pal_idx) * 3
        if base + 2 < len(raw_palette):
            r = max(0, min(255, int(raw_palette[base])))
            g = max(0, min(255, int(raw_palette[base + 1])))
            b = max(0, min(255, int(raw_palette[base + 2])))
            hex_code = f"#{r:02x}{g:02x}{b:02x}"
            if hex_code not in hex_colors:
                hex_colors.append(hex_code)
        if len(hex_colors) >= target_n:
            break

    if not hex_colors:
        # Walk raw palette directly if getcolors returned nothing
        for i in range(0, len(raw_palette) - 2, 3):
            r, g, b = raw_palette[i], raw_palette[i + 1], raw_palette[i + 2]
            hex_colors.append(f"#{int(r):02x}{int(g):02x}{int(b):02x}")
            if len(hex_colors) >= target_n:
                break

    if not hex_colors:
        mean_rgb = np.asarray(mosaic, dtype=np.float32).mean(axis=(0, 1))
        r, g, b = (max(0, min(255, int(round(c)))) for c in mean_rgb)
        hex_colors.append(f"#{r:02x}{g:02x}{b:02x}")

    while len(hex_colors) < target_n:
        hex_colors.append(hex_colors[-1])

    return hex_colors[:target_n], avg_brightness, avg_saturation


def _palette_warm_cool_bias(palette_hex: list[str] | None) -> float:
    """Return warm (+) vs cool (-) bias in [-1.0, 1.0] from #RRGGBB swatches."""
    if not palette_hex:
        return 0.0
    biases: list[float] = []
    for raw in palette_hex:
        s = str(raw or "").strip().lstrip("#")
        if len(s) != 6:
            continue
        try:
            r = int(s[0:2], 16)
            b = int(s[4:6], 16)
            biases.append((r - b) / 255.0)
        except ValueError:
            continue
    if not biases:
        return 0.0
    return max(-1.0, min(1.0, float(sum(biases) / len(biases))))


def _suggest_style(
    avg_brightness: float,
    avg_saturation: float,
    avg_shot_sec: float,
    *,
    palette_hex: list[str] | None = None,
    script_signals: dict[str, Any] | None = None,
) -> tuple[str, str]:
    """Route deterministically across all 10 BUILTIN_PRESETS using 4D metrics + optional script prior."""
    bri = float(avg_brightness)
    sat = float(avg_saturation)
    shot = float(avg_shot_sec)
    has_palette = bool(palette_hex)
    warm_bias = _palette_warm_cool_bias(palette_hex)

    raw_scores: dict[str, Any] = {}
    if isinstance(script_signals, dict) and isinstance(script_signals.get("genre_scores"), dict):
        raw_scores = script_signals["genre_scores"]
    max_script_score = max((float(v) for v in raw_scores.values() if isinstance(v, (int, float))), default=0.0)

    best_genre = "xianxia_3d_cg"
    best_sub = SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value
    best_cost: float | None = None

    for genre_id, (sub_style, c_shot, c_bri, c_sat, c_warm) in _GENRE_STYLE_CENTROIDS.items():
        d_shot = (shot - c_shot) / 1.4
        d_bri = (bri - c_bri) / 0.16
        d_sat = (sat - c_sat) / 0.18
        d_warm = (warm_bias - c_warm) / 0.35
        w_warm = 0.75 if has_palette else 0.0
        dist = math.sqrt(1.15 * d_shot * d_shot + 1.35 * d_bri * d_bri + 1.05 * d_sat * d_sat + w_warm * d_warm * d_warm)

        prior_bonus = 0.0
        if max_script_score > 0.0:
            sc_val = float(raw_scores.get(genre_id, 0.0) or 0.0)
            prior_bonus = (sc_val / max_script_score) * 2.6

        cost = dist - prior_bonus
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_genre = genre_id
            best_sub = sub_style

    return best_genre, best_sub


def analyze_reference_video(
    video_path: str | Path,
    *,
    sample_duration_sec: float = 45.0,
    scene_threshold: float = 0.32,
    num_palette_colors: int = 5,
) -> RefAnalysisResult:
    """Analyze reference video using bounded seek windows for O(1) runtime even on 14h+ files."""
    path = Path(video_path)
    if not path.exists():
        raise FileNotFoundError(f"Reference video not found: {path}")

    meta = _probe_video(path)
    duration_sec = float(meta["duration_sec"])
    windows = compute_sample_windows(duration_sec, sample_duration_sec)

    sampled_sec = 0.0
    total_cuts = 0
    for off, win in windows:
        sampled_sec += win
        total_cuts += _count_scene_cuts(path, off, win, scene_threshold)

    sampled_sec = round(sampled_sec, 3)
    if sampled_sec > 0.0:
        raw_shot = sampled_sec / max(1, total_cuts + 1)
        avg_shot_sec = round(max(1.5, min(20.0, raw_shot)), 2)
    else:
        avg_shot_sec = 4.5

    with tempfile.TemporaryDirectory(prefix="mm_ref_") as tmp_dir_str:
        frames = _extract_sample_frames(
            path, windows, Path(tmp_dir_str), max_frames=8
        )
        palette_hex, avg_brightness, avg_saturation = _analyze_frame_colors(
            frames, num_palette_colors
        )

    suggested_preset, recommended_sub = _suggest_style(
        avg_brightness,
        avg_saturation,
        avg_shot_sec,
        palette_hex=palette_hex,
    )

    return RefAnalysisResult(
        source_path=str(path),
        duration_sec=round(duration_sec, 3),
        width=int(meta["width"]),
        height=int(meta["height"]),
        fps=float(meta["fps"]),
        video_codec=str(meta["video_codec"]),
        audio_codec=str(meta["audio_codec"]),
        sampled_sec=sampled_sec,
        estimated_cuts=int(total_cuts),
        avg_shot_sec=avg_shot_sec,
        dominant_palette_hex=palette_hex,
        avg_brightness=avg_brightness,
        avg_saturation=avg_saturation,
        suggested_preset_id=suggested_preset,
        recommended_subtitle_style=recommended_sub,
    )


def format_analysis_report(res: RefAnalysisResult) -> str:
    """Format RefAnalysisResult into a human-readable multi-line UTF-8 report."""
    mins, secs = divmod(res.duration_sec, 60.0)
    hrs, mins = divmod(mins, 60.0)
    duration_fmt = f"{int(hrs):02d}h{int(mins):02d}m{secs:05.2f}s"
    lines = [
        f"Reference Video: {res.source_path}",
        f"  Resolution / FPS : {res.width}x{res.height} @ {res.fps:.2f} fps",
        f"  Codecs           : video={res.video_codec or 'none'}, audio={res.audio_codec or 'none'}",
        f"  Duration         : {res.duration_sec:.2f}s ({duration_fmt})",
        f"  Sampled Window   : {res.sampled_sec:.2f}s | Cuts={res.estimated_cuts} | Avg Shot={res.avg_shot_sec:.2f}s",
        f"  Color Metrics    : brightness={res.avg_brightness:.3f}, saturation={res.avg_saturation:.3f}",
        f"  Palette          : {', '.join(res.dominant_palette_hex)}",
        f"  Suggested Preset : {res.suggested_preset_id}",
        f"  Subtitle Style   : {res.recommended_subtitle_style}",
    ]
    return "\n".join(lines)


def style_bank_dir(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return persistent VideoTypeStyleBank directory (<data_root>/_style_bank)."""
    return Path(data_root) / "_style_bank"


def safe_video_type_id(video_type: str) -> str:
    """Normalize a video_type name into a filesystem-safe ASCII identifier."""
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "_", str(video_type or "").strip().lower()).strip("_-")
    return cleaned or "default_style"


def load_style_bank_index(data_root: Path | str = DEFAULT_DATA_ROOT) -> dict[str, Any]:
    """Load <data_root>/_style_bank/index.json safely with empty default."""
    idx_path = style_bank_dir(data_root) / "index.json"
    if not idx_path.is_file():
        return {"version": 1, "profiles": {}}
    try:
        raw = read_json(idx_path)
    except Exception:
        return {"version": 1, "profiles": {}}
    if not isinstance(raw, dict):
        return {"version": 1, "profiles": {}}
    profiles = raw.get("profiles")
    if not isinstance(profiles, dict):
        profiles = {}
    return {
        "version": int(raw.get("version") or 1),
        "updated_at": str(raw.get("updated_at") or ""),
        "profiles": dict(profiles),
    }


def load_style_profile(
    video_type: str,
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> VideoTypeStyleProfile | None:
    """Load a persisted VideoTypeStyleProfile by video_type, or return None."""
    safe_id = safe_video_type_id(video_type)
    prof_path = style_bank_dir(data_root) / "profiles" / f"{safe_id}.json"
    if not prof_path.is_file():
        return None
    try:
        raw = read_json(prof_path)
        if not isinstance(raw, dict):
            return None
        return VideoTypeStyleProfile.from_dict(raw)
    except Exception:
        return None


def save_style_profile(
    profile: VideoTypeStyleProfile,
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> Path:
    """Atomically persist VideoTypeStyleProfile and update _style_bank/index.json."""
    bank = style_bank_dir(data_root)
    safe_id = safe_video_type_id(profile.video_type)
    profile.updated_at = utc_now_iso()
    prof_path = bank / "profiles" / f"{safe_id}.json"
    atomic_write_json(prof_path, profile.to_dict())

    index = load_style_bank_index(data_root)
    profiles_map = index.setdefault("profiles", {})
    profiles_map[safe_id] = {
        "video_type": profile.video_type,
        "safe_id": safe_id,
        "aspect_ratio": profile.aspect_ratio,
        "sample_count": int(profile.sample_count),
        "genre_preset_id": profile.genre_preset_id,
        "avg_cut_interval_sec": float(profile.avg_cut_interval_sec),
        "updated_at": profile.updated_at,
        "profile_path": str(prof_path),
    }
    index["version"] = 1
    index["updated_at"] = profile.updated_at
    atomic_write_json(bank / "index.json", index)
    return prof_path


def list_style_profiles(
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> list[VideoTypeStyleProfile]:
    """List all valid VideoTypeStyleProfile entries stored in _style_bank/profiles/."""
    prof_dir = style_bank_dir(data_root) / "profiles"
    if not prof_dir.is_dir():
        return []
    out: list[VideoTypeStyleProfile] = []
    for json_file in sorted(prof_dir.glob("*.json")):
        try:
            raw = read_json(json_file)
            if isinstance(raw, dict):
                out.append(VideoTypeStyleProfile.from_dict(raw))
        except Exception:
            continue
    return out


def extract_script_style_signals(script_path: Path | str) -> dict[str, Any]:
    """Deterministically analyze a UTF-8 .txt/.md script in 0-quota mode (zero LLM/network calls)."""
    path = Path(script_path)
    if not path.is_file():
        raise FileNotFoundError(f"Script file not found: {path}")

    raw_text = path.read_text(encoding="utf-8").lstrip("\ufeff")
    text = unicodedata.normalize("NFC", raw_text).strip()
    words = text.split()
    word_count = max(1, len(words))

    quoted_spans = re.findall(r'["“«]([^"”»\n]+)["”»]', text)
    speaker_lines = re.findall(r"(?m)^[^\n:]{1,32}:\s*(.+)$", text)
    dialogue_words = sum(len(span.split()) for span in quoted_spans) + sum(
        len(line.split()) for line in speaker_lines
    )
    dialogue_ratio = min(1.0, dialogue_words / word_count)

    clauses = [m.group(0).strip() for m in _SCRIPT_CLAUSE_RE.finditer(text) if m.group(0).strip()]
    avg_clause_words = (
        sum(len(c.split()) for c in clauses) / max(1, len(clauses))
        if clauses
        else float(word_count)
    )
    excl_count = text.count("!") + text.count("！")
    climax_hits = len(_PACING_CLIMAX_RE.findall(text))
    cooldown_hits = len(_PACING_COOLDOWN_RE.findall(text))

    # Deterministic dialogue WPM estimate [85..210]
    wpm_raw = 112.0 + 68.0 * dialogue_ratio + min(18.0, excl_count * 1.5) - max(0.0, (avg_clause_words - 16.0) * 0.8)
    dialogue_density_wpm = round(max(85.0, min(210.0, wpm_raw)), 2)

    # Chunk script into pacing phases
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    if len(paragraphs) < 2 and len(clauses) >= 4:
        step = max(1, len(clauses) // 4)
        paragraphs = [
            " ".join(clauses[i : i + step])
            for i in range(0, len(clauses), step)
        ][:4]
    elif not paragraphs:
        paragraphs = [text or "setup"]

    scene_pacing_curve: list[str] = []
    n_chunks = len(paragraphs)
    for idx, chunk in enumerate(paragraphs):
        c_hit = len(_PACING_CLIMAX_RE.findall(chunk))
        cool_hit = len(_PACING_COOLDOWN_RE.findall(chunk))
        if c_hit >= 2 or (c_hit >= 1 and idx >= n_chunks // 2 and idx < n_chunks - 1):
            label = "climax"
        elif idx == 0 and c_hit == 0:
            label = "setup"
        elif idx == n_chunks - 1 and cool_hit >= c_hit:
            label = "cooldown"
        elif cool_hit > c_hit and idx >= max(1, n_chunks - 2):
            label = "cooldown"
        else:
            label = "rising"
        scene_pacing_curve.append(label)

    # Camera grammar tokens
    camera_tokens: list[str] = []
    for pat, token in _CAMERA_GRAMMAR_PATTERNS:
        if pat.search(text) and token not in camera_tokens:
            camera_tokens.append(token)
    if not camera_tokens:
        camera_tokens = ["wide_crane", "three_quarter_ots_gaze"]

    # 10-genre lexicon scoring
    low_text = text.lower()
    genre_scores: dict[str, int] = {}
    for genre_id, keywords in _GENRE_LEXICON.items():
        score = 0
        for kw in keywords:
            if kw in low_text:
                score += low_text.count(kw)
        genre_scores[genre_id] = score

    best_score = max(genre_scores.values(), default=0)
    if best_score > 0:
        suggested_genre_id = max(
            _GENRE_STYLE_CENTROIDS.keys(),
            key=lambda gid: (genre_scores.get(gid, 0), -list(_GENRE_STYLE_CENTROIDS.keys()).index(gid)),
        )
    else:
        suggested_genre_id = "xianxia_3d_cg"

    base_shot = _GENRE_STYLE_CENTROIDS[suggested_genre_id][1]
    action_ratio = climax_hits / max(1.0, len(clauses))
    calm_ratio = cooldown_hits / max(1.0, len(clauses))
    est_shot_sec = round(max(2.4, min(7.0, base_shot - action_ratio * 0.9 + calm_ratio * 0.7)), 2)

    return {
        "script_path": str(path),
        "word_count": word_count,
        "dialogue_ratio": round(dialogue_ratio, 4),
        "dialogue_density_wpm": dialogue_density_wpm,
        "estimated_shot_sec": est_shot_sec,
        "scene_pacing_curve": scene_pacing_curve,
        "camera_grammar_tokens": camera_tokens,
        "genre_scores": genre_scores,
        "suggested_genre_id": suggested_genre_id,
    }


def _merge_unique_palette(
    primary: list[str],
    secondary: list[str],
    *,
    limit: int = 5,
) -> list[str]:
    merged: list[str] = []
    for i in range(max(len(primary), len(secondary))):
        for src in (primary, secondary):
            if i < len(src):
                col = str(src[i] or "").strip().lower()
                if re.match(r"^#[0-9a-f]{6}$", col) and col not in merged:
                    merged.append(col)
                    if len(merged) >= limit:
                        return merged
    return merged[:limit]


def ingest_reference_to_style_bank(
    ref_result: RefAnalysisResult | None = None,
    *,
    video_type: str,
    script_path: Path | str | None = None,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    aspect_ratio: str = "16:9",
    allow_aspect_override: bool = False,
    auto_branch: bool = False,
) -> VideoTypeStyleProfile:
    """Ingest a RefAnalysisResult and/or UTF-8 .txt/.md script into _style_bank with conflict & EMA guards."""
    if ref_result is None and script_path is None:
        raise ValueError("Either ref_result or script_path must be provided.")

    script_signals = extract_script_style_signals(script_path) if script_path is not None else None

    if ref_result is not None:
        cand_ratio = "9:16" if int(ref_result.height) > int(ref_result.width) else "16:9"
    else:
        cand_ratio = "9:16" if str(aspect_ratio or "").strip() == "9:16" else "16:9"

    target_type = str(video_type or "").strip() or "default_style"
    existing = load_style_profile(target_type, data_root)

    if existing is not None and existing.aspect_ratio != cand_ratio and not allow_aspect_override:
        if auto_branch:
            target_type = f"{safe_video_type_id(target_type)}__{cand_ratio.replace(':', 'x')}"
            existing = load_style_profile(target_type, data_root)
        else:
            raise ValueError(
                f"Aspect-ratio conflict for video_type '{target_type}': "
                f"stored='{existing.aspect_ratio}' vs incoming='{cand_ratio}'. "
                "Use --allow-aspect-override (allow_aspect_override=True) or auto_branch=True."
            )

    if ref_result is not None:
        raw_shot = float(ref_result.avg_shot_sec or 4.25)
        cand_shot = max(1.5, min(15.0, raw_shot))
        cand_bri = max(0.08, min(0.92, float(ref_result.avg_brightness)))
        cand_sat = max(0.08, min(0.92, float(ref_result.avg_saturation)))
        cand_palette = [
            str(c).strip().lower()
            for c in (ref_result.dominant_palette_hex or [])
            if re.match(r"^#[0-9a-f]{6}$", str(c or "").strip().lower())
        ]
        cand_bri_range = (
            max(0.08, round(cand_bri - 0.10, 4)),
            min(0.92, round(cand_bri + 0.10, 4)),
        )
        cand_sat_range = (
            max(0.08, round(cand_sat - 0.12, 4)),
            min(0.92, round(cand_sat + 0.12, 4)),
        )
        cand_genre, _ = _suggest_style(
            cand_bri,
            cand_sat,
            cand_shot,
            palette_hex=cand_palette,
            script_signals=script_signals,
        )
    else:
        assert script_signals is not None
        from making_movie.presets import BUILTIN_PRESETS

        cand_genre = str(script_signals["suggested_genre_id"])
        preset = BUILTIN_PRESETS.get(cand_genre, BUILTIN_PRESETS["xianxia_3d_cg"])
        _, c_shot, c_bri, c_sat, _ = _GENRE_STYLE_CENTROIDS.get(
            cand_genre, _GENRE_STYLE_CENTROIDS["xianxia_3d_cg"]
        )
        cand_shot = max(1.5, min(15.0, float(script_signals.get("estimated_shot_sec") or c_shot)))
        cand_palette = [c.lower() for c in preset.palette_hex[:5]]
        cand_bri_range = (
            max(0.08, round(c_bri - 0.10, 4)),
            min(0.92, round(c_bri + 0.10, 4)),
        )
        cand_sat_range = (
            max(0.08, round(c_sat - 0.12, 4)),
            min(0.92, round(c_sat + 0.12, 4)),
        )

    if existing is None or existing.sample_count <= 0:
        sample_count = 1
        avg_cut = round(cand_shot, 4)
        bri_range = cand_bri_range
        sat_range = cand_sat_range
        palette = cand_palette[:5]
        wpm = float(script_signals["dialogue_density_wpm"]) if script_signals else 135.0
        pacing = (
            list(script_signals["scene_pacing_curve"])
            if script_signals
            else ["setup", "rising", "climax", "cooldown"]
        )
        cam_tokens = (
            list(script_signals["camera_grammar_tokens"])
            if script_signals
            else []
        )
        final_genre = cand_genre
        final_ratio = cand_ratio
        source_refs = [str(ref_result.source_path)] if ref_result and ref_result.source_path else []
        source_scripts = [str(script_path)] if script_path is not None else []
    else:
        sample_val = max(1.5, min(15.0, cand_shot))
        if existing.sample_count >= 3:
            lo_win = max(1.5, 0.4 * float(existing.avg_cut_interval_sec))
            hi_win = min(15.0, 2.5 * float(existing.avg_cut_interval_sec))
            sample_val = max(lo_win, min(hi_win, sample_val))
        alpha = min(0.30, 1.0 / (existing.sample_count + 1))
        avg_cut = round(
            max(1.5, min(15.0, (1.0 - alpha) * float(existing.avg_cut_interval_sec) + alpha * sample_val)),
            4,
        )

        if ref_result is not None:
            b_lo = max(0.08, min(0.92, (1.0 - alpha) * existing.brightness_range[0] + alpha * cand_bri_range[0]))
            b_hi = max(0.08, min(0.92, (1.0 - alpha) * existing.brightness_range[1] + alpha * cand_bri_range[1]))
            if b_lo > b_hi:
                b_lo, b_hi = b_hi, b_lo
            bri_range = (round(b_lo, 4), round(b_hi, 4))

            s_lo = max(0.08, min(0.92, (1.0 - alpha) * existing.saturation_range[0] + alpha * cand_sat_range[0]))
            s_hi = max(0.08, min(0.92, (1.0 - alpha) * existing.saturation_range[1] + alpha * cand_sat_range[1]))
            if s_lo > s_hi:
                s_lo, s_hi = s_hi, s_lo
            sat_range = (round(s_lo, 4), round(s_hi, 4))
            palette = _merge_unique_palette(cand_palette, list(existing.palette_hex), limit=5)
        else:
            bri_range = existing.brightness_range
            sat_range = existing.saturation_range
            palette = _merge_unique_palette(list(existing.palette_hex), cand_palette, limit=5)

        if script_signals is not None:
            wpm = round(
                (1.0 - alpha) * float(existing.dialogue_density_wpm)
                + alpha * float(script_signals["dialogue_density_wpm"]),
                2,
            )
            pacing = list(script_signals["scene_pacing_curve"]) or list(existing.scene_pacing_curve)
            cam_tokens = list(existing.camera_grammar_tokens)
            for tok in script_signals["camera_grammar_tokens"]:
                if tok not in cam_tokens:
                    cam_tokens.append(tok)
        else:
            wpm = float(existing.dialogue_density_wpm)
            pacing = list(existing.scene_pacing_curve)
            cam_tokens = list(existing.camera_grammar_tokens)

        mid_bri = (bri_range[0] + bri_range[1]) / 2.0
        mid_sat = (sat_range[0] + sat_range[1]) / 2.0
        if ref_result is None and existing.source_refs:
            final_genre = existing.genre_preset_id
        else:
            final_genre, _ = _suggest_style(
                mid_bri,
                mid_sat,
                avg_cut,
                palette_hex=palette,
                script_signals=script_signals,
            )

        sample_count = existing.sample_count + 1
        final_ratio = cand_ratio if allow_aspect_override else existing.aspect_ratio
        source_refs = list(existing.source_refs)
        if ref_result is not None and ref_result.source_path and ref_result.source_path not in source_refs:
            source_refs.append(str(ref_result.source_path))
        source_scripts = list(existing.source_scripts)
        if script_path is not None and str(script_path) not in source_scripts:
            source_scripts.append(str(script_path))

    profile = VideoTypeStyleProfile(
        video_type=target_type,
        sample_count=sample_count,
        source_refs=source_refs,
        source_scripts=source_scripts,
        palette_hex=palette,
        brightness_range=bri_range,
        saturation_range=sat_range,
        avg_cut_interval_sec=avg_cut,
        aspect_ratio=final_ratio,
        camera_grammar_tokens=cam_tokens,
        dialogue_density_wpm=wpm,
        scene_pacing_curve=pacing,
        genre_preset_id=final_genre,
        updated_at=utc_now_iso(),
    )
    save_style_profile(profile, data_root)
    return profile


def ingest_script_to_style_bank(
    script_path: Path | str,
    video_type: str,
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    aspect_ratio: str = "16:9",
    allow_aspect_override: bool = False,
    auto_branch: bool = False,
) -> VideoTypeStyleProfile:
    """0-quota .txt/.md-only ingestion into _style_bank without requiring a reference video."""
    return ingest_reference_to_style_bank(
        None,
        video_type=video_type,
        script_path=script_path,
        data_root=data_root,
        aspect_ratio=aspect_ratio,
        allow_aspect_override=allow_aspect_override,
        auto_branch=auto_branch,
    )


__all__ = [
    "analyze_reference_video",
    "compute_sample_windows",
    "extract_script_style_signals",
    "format_analysis_report",
    "ingest_reference_to_style_bank",
    "ingest_script_to_style_bank",
    "list_style_profiles",
    "load_style_bank_index",
    "load_style_profile",
    "safe_video_type_id",
    "save_style_profile",
    "style_bank_dir",
]
