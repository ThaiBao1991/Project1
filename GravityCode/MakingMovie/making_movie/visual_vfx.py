"""3D Per-Pixel Depth Displacement, Soft Gaussian Optical VFX, NVENC/CPU pipe renderer, and Godot wrapper."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import hashlib
import math
import os
import subprocess
import tempfile
import threading
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageFilter
from mywork_shared import GPUMutex, render_godot_movie
from mywork_shared.media_waterfall import FFMPEG_BIN, GODOT_BIN

from making_movie import visual_qa_gate
from making_movie.models import GenrePreset, SceneSpec, SceneTier
from making_movie.presets import BUILTIN_PRESETS


_VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}
_OVERSCAN_SCALE = 1.08
_EDGE_MIN_BRIGHTNESS = 0.60


def _subprocess_creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def ease_in_out_cubic(t: float) -> float:
    """Smooth cubic ease-in-out curve clamped to [0.0, 1.0]."""
    x = max(0.0, min(1.0, float(t)))
    if x < 0.5:
        return 4.0 * x * x * x
    return 1.0 - ((-2.0 * x + 2.0) ** 3) / 2.0


_GENRE_GRADE_AFFINE: dict[str, tuple[float, float, float, float, float, float]] = {
    "xianxia_3d_cg": (
        1.04 * 1.02,
        1.03,
        1.02 * 0.99,
        (128.0 + 1.5 - 128.0 * 1.04) * 1.02,
        128.0 + 2.5 - 128.0 * 1.03,
        (128.0 + 4.5 - 128.0 * 1.02) * 0.99,
    ),
    "romance_urban_25d": (1.045, 1.010, 0.960, 3.5, 1.5, 0.0),
    "historical_heroic": (
        1.05 * 1.04,
        1.03,
        1.02 * 0.94,
        128.0 * (1.0 - 1.05) * 1.04,
        128.0 * (1.0 - 1.03),
        128.0 * (1.0 - 1.02) * 0.94,
    ),
    "scifi_apocalypse": (
        1.05 * 0.95,
        1.04 * 1.01,
        1.05 * 1.06,
        128.0 * (1.0 - 1.05) * 0.95,
        128.0 * (1.0 - 1.04) * 1.01,
        128.0 * (1.0 - 1.05) * 1.06,
    ),
    "horror_spiritual": (0.96, 0.97, 1.05, 2.5, 2.5, 4.0),
    "urban_modern": (1.03, 1.01, 0.99, 2.0, 0.5, -1.0),
    "action_martial": (1.08, 1.02, 0.96, -5.0, -3.0, -2.0),
    "western_magic": (1.02, 0.99, 1.07, 1.5, -1.0, 4.0),
    "mystery_detective": (0.97, 0.98, 1.02, -6.0, -5.0, -2.0),
    "slice_of_life_healing": (1.03, 1.02, 0.98, 4.5, 3.5, 1.5),
}


def apply_genre_color_grade(frame: np.ndarray, genre_id: str) -> np.ndarray:
    """Apply subtle cinematic color grading tailored to the target genre."""
    is_u8 = frame.dtype == np.uint8
    if is_u8 or frame.dtype != np.float32:
        work = frame.astype(np.float32, copy=True)
    else:
        work = frame

    gid = str(genre_id or "").strip().lower()
    affine = _GENRE_GRADE_AFFINE.get(gid)
    if affine is not None:
        s0, s1, s2, o0, o1, o2 = affine
        if work.flags.c_contiguous and work.ndim == 3 and work.shape[2] == 3:
            w2 = work.reshape(-1, 3)
            w2[:, 0] *= s0
            w2[:, 0] += o0
            w2[:, 1] *= s1
            w2[:, 1] += o1
            w2[:, 2] *= s2
            w2[:, 2] += o2
        else:
            work[:, :, 0] *= s0
            work[:, :, 0] += o0
            work[:, :, 1] *= s1
            work[:, :, 1] += o1
            work[:, :, 2] *= s2
            work[:, :, 2] += o2
    else:
        work *= 1.03
        work -= 3.84

    np.clip(work, 0.0, 255.0, out=work)
    if is_u8:
        work += 0.5
        np.clip(work, 0.0, 255.0, out=work)
        return work.astype(np.uint8)
    return work


def letterbox_dims(width: int, height: int, aspect: float = 2.39) -> tuple[int, int, int, int]:
    """A3 — kích thước letterbox: (active_w, active_h, bar_top, bar_bottom), làm tròn chẵn."""
    w = max(2, int(width))
    h = max(2, int(height))
    a = float(aspect or 0.0)
    if a <= 0:
        return w, h, 0, 0
    ah = int(round(w / a))
    ah = min(h, max(2, ah - (ah % 2)))
    bars = h - ah
    top = bars // 2
    return w, ah, top, bars - top


def build_cinematic_finishing_vf(
    width: int,
    height: int,
    *,
    aspect: float = 2.39,
    grain: int = 6,
    grade: bool = True,
    fps: int | None = None,
) -> str:
    """A3 — chuỗi filter ffmpeg cho khung hình điện ảnh (letterbox + grade + grain).

    - Letterbox ``aspect`` (mặc định 2.39:1): picture lấp đầy **chiều rộng**, thanh đen
      trên/dưới; không kéo méo tỉ lệ, không cắt mép ngang (phần trên/dưới bị che là bản
      chất của letterbox).
    - Grade nhẹ + film grain áp **trước** khi đổ thanh đen → thanh đen tuyệt đối sạch.
    - Trả về chuỗi filter rỗng khi ``aspect <= 0`` và tắt cả grain/grade.
    """
    w, ah, top, _bottom = letterbox_dims(width, height, aspect)
    h = max(2, int(height))
    g = max(0, int(grain or 0))
    use_grade = bool(grade)
    if ah >= h and g <= 0 and not use_grade:
        return ""

    parts: list[str] = []
    if ah < h:
        # Cover vào đúng dải 2.39:1 rồi căn giữa — không kéo méo, không mất mép ngang.
        parts.append(f"scale={w}:{ah}:force_original_aspect_ratio=increase")
        parts.append(f"crop={w}:{ah}:(iw-{w})/2:(ih-{ah})/2")
    else:
        parts.append(f"scale={w}:{h}:force_original_aspect_ratio=decrease")
        parts.append(f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black")
    if use_grade:
        parts.append("eq=contrast=1.04:saturation=1.07:brightness=-0.012:gamma=1.01")
    if g > 0:
        parts.append(f"noise=alls={min(20, max(1, g))}:allf=t+u")
    if ah < h:
        parts.append(f"pad={w}:{h}:0:{top}:color=black")
    if fps:
        parts.append(f"fps={int(fps)}")
    parts.append("format=yuv420p")
    return ",".join(parts)


def _make_gaussian_sprite(
    radius: int,
    sigma: float,
    color_rgb: tuple[float, float, float],
    *,
    core_boost: float = 0.0,
    rim_boost: float = 0.0,
) -> np.ndarray:
    """Build a soft circular Gaussian radial sprite (H, W, 3) in float32 [0, 255]."""
    r = max(5, int(radius))
    sig = max(1.2, float(sigma))
    coords = np.arange(-r, r + 1, dtype=np.float32)
    yy, xx = np.meshgrid(coords, coords, indexing="ij")
    dist2 = xx * xx + yy * yy
    dist = np.sqrt(dist2)

    # Smooth radial window so outer boundary is strictly zero (zero square edges)
    window = np.clip(1.0 - (dist / float(r)) ** 4, 0.0, 1.0)
    gauss = np.exp(-dist2 / (2.0 * sig * sig)) * window

    col = np.array(color_rgb, dtype=np.float32).reshape(1, 1, 3)
    sprite = gauss[:, :, None] * col

    if core_boost > 0.0:
        core_sig = max(1.0, sig * 0.42)
        core = np.exp(-dist2 / (2.0 * core_sig * core_sig)) * window
        core_col = np.array([255.0, 245.0, 215.0], dtype=np.float32).reshape(1, 1, 3)
        sprite = sprite + (core[:, :, None] * core_col * float(core_boost))

    if rim_boost > 0.0:
        rim_r = r * 0.74
        rim_sig = max(1.0, r * 0.14)
        rim = np.exp(-((dist - rim_r) ** 2) / (2.0 * rim_sig * rim_sig)) * window
        sprite = sprite + (rim[:, :, None] * col * float(rim_boost))

    return np.clip(sprite, 0.0, 255.0).astype(np.float32)


def _make_streak_sprite(
    length: int,
    dx_total: float,
    sigma_perp: float,
    color_rgb: tuple[float, float, float],
) -> np.ndarray:
    """Build an anti-aliased soft Gaussian diagonal rain streak sprite (H, W, 3) in float32."""
    h = max(16, int(length))
    w = max(9, int(abs(dx_total)) + 9)
    cy = (h - 1) * 0.5
    cx = (w - 1) * 0.5
    x0, y0 = cx + dx_total * 0.5, 2.0
    x1, y1 = cx - dx_total * 0.5, h - 3.0

    vx = x1 - x0
    vy = y1 - y0
    seg_len2 = max(1.0, vx * vx + vy * vy)

    yy, xx = np.meshgrid(
        np.arange(h, dtype=np.float32),
        np.arange(w, dtype=np.float32),
        indexing="ij",
    )
    t_proj = np.clip(((xx - x0) * vx + (yy - y0) * vy) / seg_len2, 0.0, 1.0)
    px = x0 + t_proj * vx
    py = y0 + t_proj * vy
    d_perp2 = (xx - px) ** 2 + (yy - py) ** 2

    perp_falloff = np.exp(-d_perp2 / (2.0 * sigma_perp * sigma_perp))
    # Soft taper at streak endpoints (clip sin>=0 to avoid float32 NaN at pi)
    long_taper = np.clip(np.sin(t_proj * math.pi), 0.0, 1.0) ** 0.75
    intensity = perp_falloff * long_taper

    col = np.array(color_rgb, dtype=np.float32).reshape(1, 1, 3)
    return (intensity[:, :, None] * col).astype(np.float32)


class OpticalVfxCompositor:
    """Precomputed soft circular Gaussian optical VFX compositor (Screen / Additive Glow)."""

    _SUPPORTED_EFFECTS = {
        "embers",
        "spirit_mist",
        "night_rain",
        "lightning",
        "sword_aura",
        "romantic_bokeh",
        "petals_bokeh",
    }

    def __init__(
        self,
        width: int,
        height: int,
        vfx_effects: list[str] | tuple[str, ...] | set[str],
        seed: int = 42,
        *,
        genre_id: str = "xianxia_3d_cg",
    ) -> None:
        self.w = max(16, int(width))
        self.h = max(16, int(height))
        self.genre_id = str(genre_id or "xianxia_3d_cg")
        raw_effects = {str(e).strip().lower() for e in (vfx_effects or []) if e}
        # Normalize petals_bokeh alias to romantic_bokeh handling
        self.effects = raw_effects & self._SUPPORTED_EFFECTS
        self.rng = np.random.default_rng(int(seed))

        # 1. Embers: multi-radius warm gold/amber Gaussian glow orbs + core bloom
        if "embers" in self.effects:
            n_emb = 34
            self.emb_x = self.rng.uniform(0.0, self.w, n_emb).astype(np.float32)
            self.emb_y = self.rng.uniform(0.0, self.h, n_emb).astype(np.float32)
            self.emb_vy = self.rng.uniform(1.4, 3.6, n_emb).astype(np.float32)
            self.emb_vx = self.rng.uniform(-0.7, 0.7, n_emb).astype(np.float32)
            self.emb_phase = self.rng.uniform(0.0, 2.0 * math.pi, n_emb).astype(np.float32)
            self.emb_kind = self.rng.integers(0, 3, n_emb)
            self.emb_alpha = self.rng.uniform(0.55, 0.95, n_emb).astype(np.float32)
            self.ember_sprites = [
                _make_gaussian_sprite(6, 2.2, (235.0, 125.0, 28.0), core_boost=0.55),
                _make_gaussian_sprite(10, 3.5, (245.0, 145.0, 35.0), core_boost=0.45),
                _make_gaussian_sprite(15, 5.2, (255.0, 160.0, 45.0), core_boost=0.35),
            ]

        # 2. Spirit mist: soft volumetric sinusoidal mist bands (Screen blend)
        if "spirit_mist" in self.effects:
            mist_h = min(self.h, max(48, int(self.h * 0.42)))
            self.mist_y0 = self.h - mist_h
            yy = np.linspace(-1.0, 1.0, mist_h, dtype=np.float32)[:, None]
            xx = np.linspace(0.0, 2.0 * math.pi, self.w, dtype=np.float32)[None, :]
            # Soft Gaussian vertical envelope peaking in lower midground
            self._mist_env = np.exp(-((yy - 0.12) ** 2) / (2.0 * 0.46 * 0.46)) * 0.24
            self._mist_xx = xx
            self._mist_2x = (2.0 * xx).astype(np.float32)
            self._mist_3x = (3.0 * xx).astype(np.float32)
            self._mist_col = np.array([175.0, 222.0, 238.0], dtype=np.float32).reshape(1, 1, 3)
            self._mist_col_1d = np.array([175.0, 222.0, 238.0], dtype=np.float32)
            self._mist_wave = np.empty((1, self.w), dtype=np.float32)
            self._mist_cos = np.empty((1, self.w), dtype=np.float32)
            self._mist_alpha = np.empty((mist_h, self.w), dtype=np.float32)
            self._mist_src = np.empty((mist_h, self.w, 3), dtype=np.float32)
            self._mist_tmp = np.empty((mist_h, self.w, 3), dtype=np.float32)

        # 3. Night rain: anti-aliased soft diagonal rain streaks
        if "night_rain" in self.effects:
            n_drop = 64
            self.rain_x = self.rng.uniform(0.0, self.w, n_drop).astype(np.float32)
            self.rain_y = self.rng.uniform(0.0, self.h, n_drop).astype(np.float32)
            self.rain_spd = self.rng.uniform(18.0, 30.0, n_drop).astype(np.float32)
            self.rain_kind = self.rng.integers(0, 3, n_drop)
            self.rain_alpha = self.rng.uniform(0.32, 0.56, n_drop).astype(np.float32)
            self.rain_sprites = [
                _make_streak_sprite(24, 9.0, 0.90, (175.0, 208.0, 245.0)),
                _make_streak_sprite(32, 12.0, 0.95, (190.0, 220.0, 255.0)),
                _make_streak_sprite(40, 15.0, 1.05, (165.0, 200.0, 240.0)),
            ]

        # 4. Lightning: dual-pulse sky bloom + soft-glow jagged bolt
        if "lightning" in self.effects:
            self._bolt_patch, self._bolt_origin = self._build_soft_bolt()
            # Precompute upper-sky atmospheric bloom around bolt origin
            bx = self._bolt_origin[0] + self._bolt_patch.shape[1] * 0.5
            by = self.h * 0.16
            yy_f, xx_f = np.meshgrid(
                np.arange(self.h, dtype=np.float32),
                np.arange(self.w, dtype=np.float32),
                indexing="ij",
            )
            sx = max(60.0, self.w * 0.34)
            sy = max(40.0, self.h * 0.28)
            bloom = np.exp(-(((xx_f - bx) ** 2) / (2.0 * sx * sx) + ((yy_f - by) ** 2) / (2.0 * sy * sy)))
            bloom_col = np.array([150.0, 190.0, 245.0], dtype=np.float32).reshape(1, 1, 3)
            self._lightning_bloom = (bloom[:, :, None] * bloom_col).astype(np.float32)
            self._lightning_src = np.empty_like(self._lightning_bloom)
            self._lightning_tmp = np.empty_like(self._lightning_bloom)

        # 5. Sword aura: curved Gaussian luminous energy slash + trailing spark orbs
        if "sword_aura" in self.effects:
            aw = max(90, int(self.w * 0.22))
            ah = max(44, int(self.h * 0.15))
            ay = np.linspace(-1.0, 1.0, ah, dtype=np.float32)[:, None]
            ax = np.linspace(-1.0, 1.0, aw, dtype=np.float32)[None, :]
            curve_dist = (ay - 0.38 * (ax * ax - 0.35)) ** 2
            edge_win = (np.clip(1.0 - ax * ax, 0.0, 1.0) ** 2) * (
                np.clip(1.0 - ay * ay, 0.0, 1.0) ** 2
            )
            arc_halo = np.exp(-curve_dist * 10.0) * np.exp(-(ax * ax) * 1.9) * edge_win
            arc_core = np.exp(-curve_dist * 34.0) * np.exp(-(ax * ax) * 2.5) * edge_win
            halo_col = np.array([85.0, 225.0, 220.0], dtype=np.float32).reshape(1, 1, 3)
            core_col = np.array([235.0, 255.0, 245.0], dtype=np.float32).reshape(1, 1, 3)
            self._aura_sprite = np.clip(
                arc_halo[:, :, None] * halo_col * 0.85 + arc_core[:, :, None] * core_col * 0.70,
                0.0,
                255.0,
            ).astype(np.float32)
            self._aura_spark = _make_gaussian_sprite(8, 2.6, (120.0, 245.0, 230.0), core_boost=0.6)

        # 6. Romantic bokeh (and alias petals_bokeh)
        if "romantic_bokeh" in self.effects or "petals_bokeh" in self.effects:
            n_bokeh = 22
            self.bok_x = self.rng.uniform(0.0, self.w, n_bokeh).astype(np.float32)
            self.bok_y = self.rng.uniform(0.0, self.h, n_bokeh).astype(np.float32)
            self.bok_vy = self.rng.uniform(0.7, 1.8, n_bokeh).astype(np.float32)
            self.bok_vx = self.rng.uniform(0.3, 1.2, n_bokeh).astype(np.float32)
            self.bok_kind = self.rng.integers(0, 3, n_bokeh)
            self.bok_alpha = self.rng.uniform(0.38, 0.70, n_bokeh).astype(np.float32)
            self.bokeh_sprites = [
                _make_gaussian_sprite(14, 7.5, (255.0, 195.0, 205.0), rim_boost=0.55),
                _make_gaussian_sprite(20, 10.5, (255.0, 220.0, 175.0), rim_boost=0.50),
                _make_gaussian_sprite(26, 13.5, (250.0, 185.0, 215.0), rim_boost=0.45),
            ]

        # Preallocate small reusable sprite scratch buffers for zero-alloc _blend_sprite
        max_sh, max_sw = 1, 1
        for spr_attr in ("ember_sprites", "rain_sprites", "bokeh_sprites"):
            for sp in getattr(self, spr_attr, ()):
                max_sh = max(max_sh, sp.shape[0])
                max_sw = max(max_sw, sp.shape[1])
        for sp_attr in ("_aura_sprite", "_aura_spark"):
            sp = getattr(self, sp_attr, None)
            if sp is not None:
                max_sh = max(max_sh, sp.shape[0])
                max_sw = max(max_sw, sp.shape[1])
        self._spr_max_h = max_sh
        self._spr_max_w = max_sw
        self._spr_src = np.empty((max_sh, max_sw, 3), dtype=np.float32)
        self._spr_tmp = np.empty((max_sh, max_sw, 3), dtype=np.float32)

    def _build_soft_bolt(self) -> tuple[np.ndarray, tuple[int, int]]:
        start_x = int(self.w * 0.66)
        pts: list[tuple[float, float]] = [(float(start_x), 0.0)]
        cx = float(start_x)
        cy = 0.0
        segs = 9
        step_y = max(14.0, (self.h * 0.64) / segs)
        for _ in range(segs):
            cx = max(24.0, min(self.w - 24.0, cx + float(self.rng.integers(-34, 35))))
            cy = min(self.h - 16.0, cy + step_y)
            pts.append((cx, cy))

        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        pad = 24
        x_min = max(0, int(math.floor(min(xs))) - pad)
        x_max = min(self.w, int(math.ceil(max(xs))) + pad)
        y_min = max(0, int(math.floor(min(ys))) - pad)
        y_max = min(self.h, int(math.ceil(max(ys))) + pad)

        pw = max(16, x_max - x_min)
        ph = max(16, y_max - y_min)
        yy, xx = np.meshgrid(
            np.arange(ph, dtype=np.float32) + y_min,
            np.arange(pw, dtype=np.float32) + x_min,
            indexing="ij",
        )
        min_d2 = np.full((ph, pw), 1e9, dtype=np.float32)
        for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
            vx, vy = bx - ax, by - ay
            len2 = max(1.0, vx * vx + vy * vy)
            t = np.clip(((xx - ax) * vx + (yy - ay) * vy) / len2, 0.0, 1.0)
            px = ax + t * vx
            py = ay + t * vy
            d2 = (xx - px) ** 2 + (yy - py) ** 2
            np.minimum(min_d2, d2, out=min_d2)

        core = np.exp(-min_d2 / (2.0 * 1.6 * 1.6))
        halo = np.exp(-min_d2 / (2.0 * 7.0 * 7.0))
        core_col = np.array([245.0, 250.0, 255.0], dtype=np.float32).reshape(1, 1, 3)
        halo_col = np.array([110.0, 175.0, 255.0], dtype=np.float32).reshape(1, 1, 3)
        patch = np.clip(core[:, :, None] * core_col + halo[:, :, None] * halo_col * 0.75, 0.0, 255.0)
        return patch.astype(np.float32), (x_min, y_min)

    def _blend_sprite(
        self,
        canvas: np.ndarray,
        sprite: np.ndarray,
        cx: float,
        cy: float,
        alpha: float = 1.0,
        *,
        mode: str = "additive",
    ) -> None:
        sh, sw = sprite.shape[:2]
        x0 = int(round(cx - sw * 0.5))
        y0 = int(round(cy - sh * 0.5))
        x1 = x0 + sw
        y1 = y0 + sh

        dx0 = max(0, x0)
        dy0 = max(0, y0)
        dx1 = min(self.w, x1)
        dy1 = min(self.h, y1)
        if dx1 <= dx0 or dy1 <= dy0:
            return

        sx0 = dx0 - x0
        sy0 = dy0 - y0
        sx1 = sx0 + (dx1 - dx0)
        sy1 = sy0 + (dy1 - dy0)

        h_s = dy1 - dy0
        w_s = dx1 - dx0
        dst = canvas[dy0:dy1, dx0:dx1]
        src = sprite[sy0:sy1, sx0:sx1]
        if h_s <= self._spr_max_h and w_s <= self._spr_max_w:
            if alpha != 1.0:
                src_buf = self._spr_src[:h_s, :w_s]
                np.multiply(src, float(alpha), out=src_buf)
                src = src_buf
            if mode == "screen":
                tmp_buf = self._spr_tmp[:h_s, :w_s]
                np.multiply(dst, src, out=tmp_buf)
                tmp_buf *= -1.0 / 255.0
                tmp_buf += src
                dst += tmp_buf
            else:
                dst += src
                np.minimum(dst, 255.0, out=dst)
        else:
            if alpha != 1.0:
                src = src * float(alpha)
            if mode == "screen":
                dst += src - (dst * src) * (1.0 / 255.0)
            else:
                dst += src
                np.minimum(dst, 255.0, out=dst)

    def apply(self, frame: np.ndarray, t_idx: int, n_frames: int) -> np.ndarray:
        """Composite soft Gaussian optical VFX onto frame (uint8 or float32)."""
        if not self.effects:
            return frame

        is_u8 = frame.dtype == np.uint8
        if is_u8 or frame.dtype != np.float32:
            work = frame.astype(np.float32, copy=True)
        else:
            work = frame

        # 1. Spirit mist (soft volumetric Gaussian+sinusoidal Screen blend)
        if "spirit_mist" in self.effects:
            phase = t_idx * 0.075
            np.add(self._mist_2x, phase, out=self._mist_wave)
            np.sin(self._mist_wave, out=self._mist_wave)
            self._mist_wave *= 0.25
            self._mist_wave += 0.55

            np.subtract(self._mist_3x, 0.65 * phase, out=self._mist_cos)
            np.cos(self._mist_cos, out=self._mist_cos)
            self._mist_cos *= 0.20
            self._mist_wave += self._mist_cos

            np.multiply(self._mist_env, self._mist_wave, out=self._mist_alpha)
            np.clip(self._mist_alpha, 0.0, 0.45, out=self._mist_alpha)
            np.einsum("hw,c->hwc", self._mist_alpha, self._mist_col_1d, out=self._mist_src)

            region = work[self.mist_y0 :, :, :]
            np.multiply(region, self._mist_src, out=self._mist_tmp)
            self._mist_tmp *= -1.0 / 255.0
            self._mist_tmp += self._mist_src
            region += self._mist_tmp

        # 2. Sword aura (curved Gaussian arc + trailing circular Gaussian sparks)
        if "sword_aura" in self.effects:
            period = max(18, n_frames // 2)
            prog = (t_idx % period) / float(period)
            cx = self.w * (0.16 + 0.68 * prog)
            cy = self.h * (0.64 - 0.34 * prog)
            self._blend_sprite(work, self._aura_sprite, cx, cy, alpha=0.95, mode="additive")
            for k in range(1, 8):
                back_prog = max(0.0, prog - k * 0.025)
                sx = self.w * (0.16 + 0.68 * back_prog)
                sy = self.h * (0.64 - 0.34 * back_prog) + math.sin(k * 1.7 + t_idx * 0.4) * 9.0
                self._blend_sprite(
                    work,
                    self._aura_spark,
                    sx,
                    sy,
                    alpha=max(0.15, 0.72 - k * 0.08),
                    mode="additive",
                )

        # 3. Night rain (anti-aliased soft diagonal Gaussian streaks)
        if "night_rain" in self.effects:
            ry_arr = (self.rain_y + t_idx * self.rain_spd) % self.h
            rx_arr = (self.rain_x - t_idx * 5.2) % self.w
            for i in range(len(rx_arr)):
                spr = self.rain_sprites[int(self.rain_kind[i])]
                self._blend_sprite(
                    work,
                    spr,
                    float(rx_arr[i]),
                    float(ry_arr[i]),
                    alpha=float(self.rain_alpha[i]),
                    mode="screen",
                )

        # 4. Embers (multi-radius soft circular Gaussian orbs, Additive Glow)
        if "embers" in self.effects:
            ey = (self.emb_y - t_idx * self.emb_vy) % self.h
            ex = (self.emb_x + t_idx * self.emb_vx + np.sin(t_idx * 0.09 + self.emb_phase) * 7.5) % self.w
            flicker = 0.78 + 0.22 * np.sin(t_idx * 0.25 + self.emb_phase)
            for i in range(len(ex)):
                spr = self.ember_sprites[int(self.emb_kind[i])]
                self._blend_sprite(
                    work,
                    spr,
                    float(ex[i]),
                    float(ey[i]),
                    alpha=float(self.emb_alpha[i] * flicker[i]),
                    mode="additive",
                )

        # 5. Romantic bokeh / petals_bokeh (soft rimmed Gaussian bokeh, Screen blend)
        if "romantic_bokeh" in self.effects or "petals_bokeh" in self.effects:
            by = (self.bok_y + t_idx * self.bok_vy) % self.h
            bx = (self.bok_x + t_idx * self.bok_vx + np.sin(t_idx * 0.07 + self.bok_x) * 9.0) % self.w
            for i in range(len(bx)):
                spr = self.bokeh_sprites[int(self.bok_kind[i])]
                self._blend_sprite(
                    work,
                    spr,
                    float(bx[i]),
                    float(by[i]),
                    alpha=float(self.bok_alpha[i]),
                    mode="screen",
                )

        # 6. Lightning (dual-pulse sky bloom + soft-glow jagged bolt)
        if "lightning" in self.effects:
            beat = t_idx % 90
            pulse = 0.0
            if beat in (6, 10):
                pulse = 0.58
            elif beat in (7, 11):
                pulse = 0.30
            if pulse > 0.0:
                np.multiply(self._lightning_bloom, pulse, out=self._lightning_src)
                np.multiply(work, self._lightning_src, out=self._lightning_tmp)
                self._lightning_tmp *= -1.0 / 255.0
                self._lightning_tmp += self._lightning_src
                work += self._lightning_tmp
                bx0, by0 = self._bolt_origin
                bh, bw = self._bolt_patch.shape[:2]
                bx1, by1 = min(self.w, bx0 + bw), min(self.h, by0 + bh)
                if bx1 > bx0 and by1 > by0:
                    dst_b = work[by0:by1, bx0:bx1]
                    bolt_h = by1 - by0
                    bolt_w = bx1 - bx0
                    if bolt_h <= self._spr_max_h and bolt_w <= self._spr_max_w:
                        src_b = self._spr_src[:bolt_h, :bolt_w]
                        np.multiply(
                            self._bolt_patch[:bolt_h, :bolt_w],
                            0.65 + 0.55 * pulse,
                            out=src_b,
                        )
                    else:
                        src_b = self._bolt_patch[:bolt_h, :bolt_w] * (0.65 + 0.55 * pulse)
                    dst_b += src_b
                    np.minimum(dst_b, 255.0, out=dst_b)

        np.clip(work, 0.0, 255.0, out=work)
        if is_u8:
            work += 0.5
            np.clip(work, 0.0, 255.0, out=work)
            return work.astype(np.uint8)
        return work

    def apply_genre_color_grade(
        self, frame: np.ndarray, genre_id: str | None = None
    ) -> np.ndarray:
        """Apply subtle cinematic color grading for genre_id (defaults to compositor's genre)."""
        return apply_genre_color_grade(frame, genre_id or self.genre_id)

    def apply_edge_transition(
        self,
        frame: np.ndarray,
        t_idx: int,
        n_frames: int,
        fps: int = 30,
    ) -> np.ndarray:
        """Apply smooth entry/exit edge transitions with brightness multiplier strictly >= 0.55."""
        if n_frames <= 1:
            return frame
        fade_frames = max(1, min(int(0.08 * max(1, int(fps))), n_frames // 4))
        if fade_frames <= 0:
            return frame

        mult = 1.0
        if t_idx < fade_frames:
            prog = t_idx / float(max(1, fade_frames))
            mult = _EDGE_MIN_BRIGHTNESS + (1.0 - _EDGE_MIN_BRIGHTNESS) * ease_in_out_cubic(prog)
        elif t_idx >= n_frames - fade_frames:
            rem = (n_frames - 1) - t_idx
            prog = rem / float(max(1, fade_frames))
            mult = _EDGE_MIN_BRIGHTNESS + (1.0 - _EDGE_MIN_BRIGHTNESS) * ease_in_out_cubic(prog)

        mult = max(0.55, min(1.0, float(mult)))
        if mult >= 0.9999:
            return frame

        if frame.dtype == np.uint8:
            work = frame.astype(np.float32, copy=True)
            work *= mult
            work += 0.5
            np.clip(work, 0.0, 255.0, out=work)
            return work.astype(np.uint8)
        frame *= mult
        return frame


def _load_and_overscan_image(
    image_path: Path | str,
    width: int,
    height: int,
    overscan: float = _OVERSCAN_SCALE,
) -> tuple[np.ndarray, tuple[int, int], tuple[int, int, int, int, int, int]]:
    """Aspect-preserving cover-crop + overscan into float32 (over_h, over_w, 3)."""
    over_w = max(width + 16, int(round(width * overscan)))
    over_h = max(height + 16, int(round(height * overscan)))

    with Image.open(Path(image_path)) as im:
        rgb = im.convert("RGB")
        src_w, src_h = rgb.size
        scale = max(over_w / max(1, src_w), over_h / max(1, src_h))
        fit_w = max(over_w, int(math.ceil(src_w * scale)))
        fit_h = max(over_h, int(math.ceil(src_h * scale)))
        if (fit_w, fit_h) != (src_w, src_h):
            rgb = rgb.resize((fit_w, fit_h), Image.Resampling.LANCZOS)
        x0 = max(0, (fit_w - over_w) // 2)
        y0 = max(0, (fit_h - over_h) // 2)
        cropped = rgb.crop((x0, y0, x0 + over_w, y0 + over_h))
        # Compensate slightly for 1.08x overscan + bilinear resampling attenuation
        cropped = cropped.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=2))
        arr = np.asarray(cropped, dtype=np.float32).copy()

    return arr, (src_w, src_h), (fit_w, fit_h, x0, y0, over_w, over_h)


def _fallback_local_depth_array(img_over: np.ndarray) -> np.ndarray:
    """Fast zero-network deterministic smooth depth array in [0, 1] (1=near foreground)."""
    h, w = img_over.shape[:2]
    gray = 0.299 * img_over[:, :, 0] + 0.587 * img_over[:, :, 1] + 0.114 * img_over[:, :, 2]

    # 1. Vertical ground/horizon prior (bottom closer than top sky)
    y_grad = np.linspace(0.12, 0.88, h, dtype=np.float32)[:, None]

    # 2. Central subject prominence prior
    yy, xx = np.meshgrid(
        np.linspace(-1.0, 1.0, h, dtype=np.float32),
        np.linspace(-1.0, 1.0, w, dtype=np.float32),
        indexing="ij",
    )
    center_prior = np.exp(-((xx * 1.15) ** 2 + ((yy - 0.10) * 1.05) ** 2) * 1.4)

    # 3. Local detail / edge saliency
    gx = np.abs(np.diff(gray, axis=1, prepend=gray[:, :1]))
    gy = np.abs(np.diff(gray, axis=0, prepend=gray[:1, :]))
    edge = np.sqrt(gx * gx + gy * gy)
    edge_norm = np.clip(edge / max(12.0, float(np.percentile(edge, 95))), 0.0, 1.0)

    raw = 0.48 * y_grad + 0.34 * center_prior + 0.18 * edge_norm
    raw = np.clip(raw, 0.0, 1.0)
    pil_d = Image.fromarray(np.rint(raw * 255.0).astype(np.uint8), mode="L")
    smooth_d = pil_d.filter(ImageFilter.GaussianBlur(radius=14))
    arr = np.asarray(smooth_d, dtype=np.float32) / 255.0
    d_min, d_max = float(arr.min()), float(arr.max())
    if d_max - d_min > 1e-4:
        arr = (arr - d_min) / (d_max - d_min)
    return np.clip(arr, 0.0, 1.0).astype(np.float32)


def _resolve_depth_array(
    depth_map: Path | str | np.ndarray | None,
    image_path: Path | str,
    img_over: np.ndarray,
    src_size: tuple[int, int],
    crop_meta: tuple[int, int, int, int, int, int],
    width: int,
    height: int,
) -> np.ndarray:
    """Resolve and align depth map into float32 (over_h, over_w) in [0.0, 1.0]."""
    fit_w, fit_h, x0, y0, over_w, over_h = crop_meta
    src_w, src_h = src_size

    if depth_map is None:
        try:
            from making_movie.ai_media_clients import estimate_local_depth_map

            with tempfile.TemporaryDirectory(prefix="mm_depth_") as td:
                tmp_depth = Path(td) / "local_depth.png"
                generated = estimate_local_depth_map(
                    Path(image_path), tmp_depth, width=width, height=height
                )
                if Path(generated).is_file():
                    with Image.open(generated) as dim:
                        d_l = dim.convert("L").resize((over_w, over_h), Image.Resampling.BILINEAR)
                        d_l = d_l.filter(ImageFilter.GaussianBlur(radius=6))
                        arr = np.asarray(d_l, dtype=np.float32) / 255.0
                        return np.clip(arr, 0.0, 1.0).astype(np.float32)
        except Exception:
            pass
        return _fallback_local_depth_array(img_over)

    if isinstance(depth_map, np.ndarray):
        arr = np.asarray(depth_map, dtype=np.float32)
        if arr.ndim == 3:
            if arr.shape[2] >= 3:
                arr = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
            else:
                arr = arr[:, :, 0]
        max_v = float(arr.max()) if arr.size else 1.0
        if max_v > 255.5:
            arr = arr / 65535.0
        elif max_v > 1.5:
            arr = arr / 255.0
        arr = np.clip(arr, 0.0, 1.0)
        d_pil = Image.fromarray(np.rint(arr * 255.0).astype(np.uint8), mode="L")
    else:
        with Image.open(Path(depth_map)) as dim:
            d_pil = dim.convert("L")

    dw, dh = d_pil.size
    src_aspect = src_w / max(1.0, float(src_h))
    d_aspect = dw / max(1.0, float(dh))
    if abs(d_aspect - src_aspect) < 0.05 and (dw, dh) != (width, height):
        if (fit_w, fit_h) != (dw, dh):
            d_pil = d_pil.resize((fit_w, fit_h), Image.Resampling.BILINEAR)
        d_pil = d_pil.crop((x0, y0, x0 + over_w, y0 + over_h))
    elif (dw, dh) != (over_w, over_h):
        d_pil = d_pil.resize((over_w, over_h), Image.Resampling.BILINEAR)

    d_pil = d_pil.filter(ImageFilter.GaussianBlur(radius=6))
    arr_out = np.asarray(d_pil, dtype=np.float32) / 255.0
    return np.clip(arr_out, 0.0, 1.0).astype(np.float32)


def _resolve_trajectory(
    camera_trajectory: str | None, scene: SceneSpec
) -> tuple[str, float]:
    raw = str(camera_trajectory or scene.camera_motion or "slow_push_in").strip().lower()
    pan_dir = -1.0 if raw == "pan_left" else 1.0

    mapping = {
        "zoom_in": "slow_push_in",
        "slow_push_in": "slow_push_in",
        "push_in": "slow_push_in",
        "tilt_up": "heroic_crane_up",
        "heroic_crane_up": "heroic_crane_up",
        "crane_up": "heroic_crane_up",
        "orbit_drift": "lateral_orbit",
        "lateral_orbit": "lateral_orbit",
        "pan_left": "lateral_orbit",
        "pan_right": "lateral_orbit",
        "camera_shake": "combat_shake",
        "combat_shake": "combat_shake",
    }
    traj = mapping.get(raw, "slow_push_in")
    if camera_trajectory is None and "camera_shake" in (scene.vfx_effects or []):
        traj = "combat_shake"
    return traj, pan_dir


def _build_ffmpeg_pipe_cmd(
    width: int,
    height: int,
    fps: int,
    exact_dur: float,
    audio_path: Path | None,
    out_mp4: Path,
    *,
    encoder: str,
    threads: int,
) -> list[str]:
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-threads",
        str(threads),
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{width}x{height}",
        "-r",
        str(fps),
        "-i",
        "pipe:0",
    ]
    if audio_path is not None:
        cmd.extend(["-i", str(audio_path)])

    if encoder == "h264_nvenc":
        vcodec_args = ["-c:v", "h264_nvenc", "-preset", "p4", "-cq", "19", "-profile:v", "high"]
    else:
        vcodec_args = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-profile:v", "high"]

    cmd.extend(vcodec_args)
    cmd.extend(
        [
            "-pix_fmt",
            "yuv420p",
            "-r",
            str(fps),
            "-fps_mode",
            "cfr",
            "-video_track_timescale",
            "15360",
        ]
    )

    if audio_path is not None:
        cmd.extend(
            [
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-af",
                f"apad,atrim=0:{exact_dur:.6f}",
                "-c:a",
                "aac",
                "-ar",
                "44100",
                "-ac",
                "2",
                "-t",
                f"{exact_dur:.6f}",
            ]
        )
    else:
        cmd.extend(["-an", "-t", f"{exact_dur:.6f}"])

    cmd.extend(["-movflags", "+faststart", str(out_mp4)])
    return cmd


def render_depth_3d_motion_clip(
    image_path: Path | str,
    depth_map: Path | str | np.ndarray | None,
    scene: SceneSpec,
    out_mp4: Path | str,
    *,
    audio_path: Path | str | None = None,
    duration_sec: float = 12.0,
    width: int = 1280,
    height: int = 720,
    fps: int = 30,
    preset: GenrePreset | None = None,
    camera_trajectory: str | None = None,
    intensity: float = 1.0,
    threads: int = 4,
    prefer_nvenc: bool = True,
    enforce_qa: bool = True,
) -> tuple[Path, str]:
    """Render 3D per-pixel depth parallax (bilinear NumPy sampling) + Optical VFX into MP4."""
    out_path = Path(out_mp4)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fps_i = max(1, int(fps))
    n_frames = max(1, round(float(duration_sec) * fps_i))
    exact_dur = n_frames / float(fps_i)
    cpu_threads = max(1, min(6, int(threads)))
    aud = Path(audio_path) if audio_path is not None else None
    vel = max(0.25, float(intensity))
    src_path = Path(image_path)

    if enforce_qa:
        visual_qa_gate.check_image_quality(
            src_path, context=f"{scene.scene_id}:src", check_watermarks=True
        )

    img_over, src_size, crop_meta = _load_and_overscan_image(
        src_path, width, height, overscan=_OVERSCAN_SCALE
    )
    _, _, _, _, over_w, over_h = crop_meta
    depth_over = _resolve_depth_array(
        depth_map, src_path, img_over, src_size, crop_meta, width, height
    )

    # Extract base output-aligned depth field and precompute spatial coordinate grids
    off_x = max(0, (over_w - width) // 2)
    off_y = max(0, (over_h - height) // 2)
    depth_crop = depth_over[off_y : off_y + height, off_x : off_x + width]

    fg_breath_weight = np.clip((depth_crop - 0.55) / 0.45, 0.0, 1.0)
    parallax_factor = 0.35 + 0.65 * depth_crop

    cx_over = (over_w - 1) * 0.5
    cy_over = (over_h - 1) * 0.5
    u_base = (np.arange(width, dtype=np.float32) - (width - 1) * 0.5)[None, :]
    v_base = (np.arange(height, dtype=np.float32) - (height - 1) * 0.5)[:, None]
    margin_x = max(4.0, (over_w - width) * 0.5)
    margin_y = max(4.0, (over_h - height) * 0.5)
    max_shift_x = margin_x * 0.72
    max_shift_y = margin_y * 0.72

    active_preset = preset or BUILTIN_PRESETS["xianxia_3d_cg"]
    effects = list(
        dict.fromkeys(
            [*(scene.vfx_effects or []), *(active_preset.default_vfx if not scene.vfx_effects else [])]
        )
    )
    traj, pan_dir = _resolve_trajectory(camera_trajectory, scene)
    has_extra_shake = ("camera_shake" in effects) and (traj != "combat_shake")

    img_flat_u8 = np.ascontiguousarray(np.clip(img_over, 0.0, 255.0).astype(np.uint8).reshape(-1, 3))
    hw = height * width
    max_x_f = over_w - 1.001
    max_y_f = over_h - 1.001
    max_x_i = over_w - 1
    max_y_i = over_h - 1

    # Precompute trajectory-invariant depth terms outside the frame loop
    if traj == "slow_push_in":
        zoom_depth = (0.045 + 0.035 * depth_crop) * min(1.8, vel)
    elif traj == "heroic_crane_up":
        zoom_depth = 0.020 * depth_crop
    elif traj == "lateral_orbit":
        zoom_depth = 0.015 * depth_crop
    else:  # combat_shake
        zoom_depth = (0.040 + 0.030 * depth_crop) * min(1.6, vel)

    seed_int = int.from_bytes(
        hashlib.sha256(f"{scene.scene_id}:{scene.scene_index}".encode("utf-8")).digest()[:4],
        "big",
    )

    def _run_pipe_attempt(encoder: str) -> tuple[bool, str]:
        compositor = OpticalVfxCompositor(
            width, height, effects, seed_int, genre_id=active_preset.preset_id
        )
        # Preallocate ALL (H, W) and (H, W, 3) temporary buffers once outside the frame loop
        sx_buf = np.empty((height, width), dtype=np.float32)
        sy_buf = np.empty((height, width), dtype=np.float32)
        dx_buf = np.empty((height, width), dtype=np.float32)
        dy_buf = np.empty((height, width), dtype=np.float32)
        zoom_buf = np.empty((height, width), dtype=np.float32)
        breath_dy_buf = np.empty((height, width), dtype=np.float32)
        breath_scale_buf = np.empty((height, width), dtype=np.float32)
        wx_buf = np.empty((height, width), dtype=np.float32)
        wy_buf = np.empty((height, width), dtype=np.float32)
        w_buf = np.empty((height, width), dtype=np.float32)
        tmp_2d = np.empty((height, width), dtype=np.float32)

        x0_buf = np.empty((height, width), dtype=np.intp)
        y0_buf = np.empty((height, width), dtype=np.intp)
        x1_buf = np.empty((height, width), dtype=np.intp)
        y1_buf = np.empty((height, width), dtype=np.intp)
        row0_buf = np.empty((height, width), dtype=np.intp)
        row1_buf = np.empty((height, width), dtype=np.intp)
        idx_buf = np.empty((height, width), dtype=np.intp)

        frame_f = np.empty((height, width, 3), dtype=np.float32)
        bot_f = np.empty((height, width, 3), dtype=np.float32)
        tmp_f = np.empty((height, width, 3), dtype=np.float32)
        g_u8 = np.empty((height, width, 3), dtype=np.uint8)
        frame_u8 = np.empty((height, width, 3), dtype=np.uint8)

        n_workers = (
            1
            if (
                n_frames <= 8
                or threading.current_thread() is not threading.main_thread()
                or height < 128
                or hw < 65536
            )
            else min(4, max(1, os.cpu_count() or 1))
        )
        step = max(1, height // n_workers)
        row_ranges = [
            (k * step, height if k == n_workers - 1 else (k + 1) * step)
            for k in range(n_workers)
        ]

        # Pre-bind per-slice views once outside the frame loop (zero per-frame slice overhead)
        chunk_views = []
        for r0, r1 in row_ranges:
            nhw = (r1 - r0) * width
            wx_c = wx_buf[r0:r1]
            wy_c = wy_buf[r0:r1]
            idx_c = idx_buf[r0:r1]
            chunk_views.append(
                (
                    fg_breath_weight[r0:r1],
                    parallax_factor[r0:r1],
                    zoom_depth[r0:r1],
                    v_base[r0:r1],
                    sx_buf[r0:r1],
                    sy_buf[r0:r1],
                    dx_buf[r0:r1],
                    dy_buf[r0:r1],
                    zoom_buf[r0:r1],
                    breath_dy_buf[r0:r1],
                    breath_scale_buf[r0:r1],
                    wx_c,
                    wy_c,
                    w_buf[r0:r1],
                    tmp_2d[r0:r1],
                    x0_buf[r0:r1],
                    y0_buf[r0:r1],
                    x1_buf[r0:r1],
                    y1_buf[r0:r1],
                    row0_buf[r0:r1],
                    row1_buf[r0:r1],
                    idx_c,
                    idx_c.ravel(),
                    wx_c.ravel(),
                    wy_c.ravel(),
                    frame_f[r0:r1],
                    frame_f[r0:r1].reshape(nhw, 3),
                    bot_f[r0:r1].reshape(nhw, 3),
                    tmp_f[r0:r1].reshape(nhw, 3),
                    g_u8[r0:r1].reshape(nhw, 3),
                    frame_u8[r0:r1],
                )
            )

        def _warp_chunk(
            cv_idx: int,
            e: float,
            prog: float,
            t_idx: int,
            breath: float,
        ) -> None:
            (
                fg_bw_c,
                pf_c,
                zd_c,
                vb_c,
                sx_c,
                sy_c,
                dx_c,
                dy_c,
                zm_c,
                bdy_c,
                bsc_c,
                wx_c,
                wy_c,
                w_c,
                tmp2_c,
                x0_c,
                y0_c,
                x1_c,
                y1_c,
                row0_c,
                row1_c,
                idx_c,
                idx_1c,
                wx_1c,
                wy_1c,
                _ff_3d,
                ff_c,
                bf_c,
                tf_c,
                gu_c,
                _fu8_c,
            ) = chunk_views[cv_idx]

            np.multiply(fg_bw_c, breath * 3.5 * vel, out=bdy_c)
            np.multiply(fg_bw_c, breath * 0.008 * vel, out=bsc_c)
            bsc_c += 1.0

            if traj == "slow_push_in":
                np.multiply(zd_c, e, out=zm_c)
                zm_c += 1.0
                np.multiply(pf_c, (e - 0.5) * 0.28 * max_shift_x * vel, out=dx_c)
                np.multiply(pf_c, (e - 0.5) * 0.12 * max_shift_y * vel, out=dy_c)
            elif traj == "heroic_crane_up":
                np.multiply(zd_c, e, out=zm_c)
                zm_c += 1.0 + 0.025 * e * min(1.5, vel)
                np.multiply(pf_c, (0.5 - e) * 1.45 * max_shift_y * vel, out=dy_c)
                np.multiply(pf_c, math.sin(e * math.pi) * 0.20 * max_shift_x * vel, out=dx_c)
            elif traj == "lateral_orbit":
                np.multiply(
                    pf_c,
                    pan_dir * math.sin((e - 0.5) * math.pi) * 0.95 * max_shift_x * vel,
                    out=dx_c,
                )
                np.multiply(pf_c, math.cos(e * math.pi * 2.0) * 0.35 * max_shift_y * vel, out=dy_c)
                np.multiply(zd_c, e, out=zm_c)
                zm_c += 1.0 + 0.025 * math.sin(e * math.pi) * min(1.5, vel)
            else:  # combat_shake
                np.multiply(zd_c, e, out=zm_c)
                zm_c += 1.0
                decay = math.exp(-1.8 * prog) * 0.60 + 0.40
                amp_x = max(5.0, max_shift_x * 0.42) * decay * vel
                amp_y = max(4.0, max_shift_y * 0.42) * decay * vel
                np.multiply(
                    pf_c,
                    (math.sin(t_idx * 1.45) * 0.70 + math.sin(t_idx * 2.90) * 0.30) * amp_x,
                    out=dx_c,
                )
                np.multiply(
                    pf_c,
                    (math.cos(t_idx * 1.85) * 0.70 + math.cos(t_idx * 3.40) * 0.30) * amp_y,
                    out=dy_c,
                )

            if has_extra_shake:
                decay_s = math.exp(-2.0 * prog) * 0.55 + 0.45
                np.multiply(
                    pf_c,
                    math.sin(t_idx * 1.45) * max(3.5, max_shift_x * 0.25) * decay_s * vel,
                    out=tmp2_c,
                )
                dx_c += tmp2_c
                np.multiply(
                    pf_c,
                    math.cos(t_idx * 1.85) * max(3.0, max_shift_y * 0.25) * decay_s * vel,
                    out=tmp2_c,
                )
                dy_c += tmp2_c

            zm_c *= bsc_c

            np.divide(u_base, zm_c, out=sx_c)
            sx_c += cx_over
            sx_c += dx_c
            np.clip(sx_c, 0.0, max_x_f, out=sx_c)

            np.divide(vb_c, zm_c, out=sy_c)
            sy_c += cy_over
            sy_c += dy_c
            sy_c += bdy_c
            np.clip(sy_c, 0.0, max_y_f, out=sy_c)

            # Vectorized 1D flat NumPy bilinear sampling with preallocated buffers
            np.floor(sx_c, out=w_c)
            np.subtract(sx_c, w_c, out=wx_c)
            np.copyto(x0_c, w_c, casting="unsafe")

            np.floor(sy_c, out=w_c)
            np.subtract(sy_c, w_c, out=wy_c)
            np.copyto(y0_c, w_c, casting="unsafe")

            np.add(x0_c, 1, out=x1_c)
            np.minimum(x1_c, max_x_i, out=x1_c)
            np.add(y0_c, 1, out=y1_c)
            np.minimum(y1_c, max_y_i, out=y1_c)

            np.multiply(y0_c, over_w, out=row0_c)
            np.multiply(y1_c, over_w, out=row1_c)

            np.add(row0_c, x0_c, out=idx_c)
            np.take(img_flat_u8, idx_1c, axis=0, out=gu_c)
            np.copyto(ff_c, gu_c)
            np.add(row0_c, x1_c, out=idx_c)
            np.take(img_flat_u8, idx_1c, axis=0, out=gu_c)
            np.copyto(tf_c, gu_c)
            tf_c -= ff_c
            np.einsum("ij,i->ij", tf_c, wx_1c, out=tf_c)
            ff_c += tf_c

            np.add(row1_c, x0_c, out=idx_c)
            np.take(img_flat_u8, idx_1c, axis=0, out=gu_c)
            np.copyto(bf_c, gu_c)
            np.add(row1_c, x1_c, out=idx_c)
            np.take(img_flat_u8, idx_1c, axis=0, out=gu_c)
            np.copyto(tf_c, gu_c)
            tf_c -= bf_c
            np.einsum("ij,i->ij", tf_c, wx_1c, out=tf_c)
            bf_c += tf_c

            bf_c -= ff_c
            np.einsum("ij,i->ij", bf_c, wy_1c, out=bf_c)
            ff_c += bf_c

        def _post_chunk(cv_idx: int, t_idx: int) -> None:
            cv = chunk_views[cv_idx]
            ff_3d = cv[25]
            fu8_c = cv[30]
            fw_c = compositor.apply_genre_color_grade(ff_3d, active_preset.preset_id)
            fw_c = compositor.apply_edge_transition(fw_c, t_idx, n_frames, fps_i)
            fw_c += 0.5
            np.clip(fw_c, 0.0, 255.0, out=fw_c)
            np.copyto(fu8_c, fw_c, casting="unsafe")

        cmd = _build_ffmpeg_pipe_cmd(
            width,
            height,
            fps_i,
            exact_dur,
            aud,
            out_path,
            encoder=encoder,
            threads=cpu_threads,
        )
        proc = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            creationflags=_subprocess_creationflags(),
        )
        pipe_broken = False
        executor = ThreadPoolExecutor(max_workers=n_workers) if n_workers > 1 else None
        try:
            assert proc.stdin is not None
            inv_n_m1 = 1.0 / float(max(1, n_frames - 1))
            inv_fps = 1.0 / float(fps_i)
            for t_idx in range(n_frames):
                prog = t_idx * inv_n_m1
                e = ease_in_out_cubic(prog)
                t_sec = t_idx * inv_fps
                breath = math.sin(2.0 * math.pi * (t_sec / 3.2))

                if executor is not None:
                    futs = [executor.submit(_warp_chunk, k, e, prog, t_idx, breath) for k in range(n_workers)]
                    for fut in futs:
                        fut.result()
                else:
                    _warp_chunk(0, e, prog, t_idx, breath)

                frame_work = compositor.apply(frame_f, t_idx, n_frames)
                if executor is not None and frame_work is frame_f:
                    futs = [executor.submit(_post_chunk, k, t_idx) for k in range(n_workers)]
                    for fut in futs:
                        fut.result()
                elif frame_work is frame_f:
                    _post_chunk(0, t_idx)
                else:
                    frame_work = compositor.apply_genre_color_grade(frame_work, active_preset.preset_id)
                    frame_work = compositor.apply_edge_transition(frame_work, t_idx, n_frames, fps_i)
                    frame_work += 0.5
                    np.clip(frame_work, 0.0, 255.0, out=frame_work)
                    np.copyto(frame_u8, frame_work, casting="unsafe")

                try:
                    proc.stdin.write(memoryview(frame_u8))
                except (BrokenPipeError, OSError):
                    pipe_broken = True
                    break
        finally:
            if executor is not None:
                executor.shutdown(wait=True)
            if proc.stdin is not None:
                try:
                    proc.stdin.close()
                except OSError:
                    pass
            _, stderr_bytes = proc.communicate()

        stderr_txt = (stderr_bytes or b"").decode("utf-8", errors="replace").strip()
        ok = (not pipe_broken) and (proc.returncode == 0) and out_path.exists() and out_path.stat().st_size > 0
        if not ok and out_path.exists():
            out_path.unlink(missing_ok=True)
        return ok, stderr_txt

    enc_used = ""
    if prefer_nvenc:
        try:
            with GPUMutex("making_movie_render", timeout_sec=180.0, evict_ollama_first=True):
                ok_nv, _err_nv = _run_pipe_attempt("h264_nvenc")
            if ok_nv:
                enc_used = "h264_nvenc"
        except Exception:
            if out_path.exists():
                out_path.unlink(missing_ok=True)

    if not enc_used:
        ok_cpu, err_cpu = _run_pipe_attempt("libx264")
        if not ok_cpu:
            raise RuntimeError(f"Scene segment render failed for {scene.scene_id}: {err_cpu}")
        enc_used = "libx264"

    if enforce_qa:
        visual_qa_gate.check_video_segment_quality(
            out_path, context=scene.scene_id, check_watermarks=False
        )

    return out_path, enc_used


def _render_external_video_clip(
    clip_path: Path,
    scene: SceneSpec,
    audio_path: Path | None,
    exact_dur: float,
    out_mp4: Path,
    *,
    width: int,
    height: int,
    fps: int,
    threads: int,
    prefer_nvenc: bool,
    enforce_qa: bool = True,
) -> tuple[Path, str]:
    """Scale & cover-crop an external video clip cleanly without aspect stretching."""
    use_shake = (
        scene.camera_motion in {"camera_shake", "combat_shake"}
        or "camera_shake" in (scene.vfx_effects or [])
        or scene.scene_tier == SceneTier.TIER_S.value
    )
    if use_shake:
        base_vf = (
            f"scale={width + 24}:{height + 24}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height}:(iw-ow)/2+6*sin(n*1.3):(ih-oh)/2+6*cos(n*1.7),"
            f"fps={fps},format=yuv420p"
        )
    else:
        base_vf = (
            f"scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},"
            f"fps={fps},format=yuv420p"
        )

    encoders = ["h264_nvenc", "libx264"] if prefer_nvenc else ["libx264"]
    last_err = ""
    chosen_enc = ""
    for enc in encoders:
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "error",
            "-threads",
            str(threads),
            "-stream_loop",
            "-1",
            "-i",
            str(clip_path),
        ]
        if audio_path is not None:
            cmd.extend(["-i", str(audio_path)])

        cmd.extend(["-vf", base_vf])
        if enc == "h264_nvenc":
            cmd.extend(["-c:v", "h264_nvenc", "-preset", "p4", "-cq", "22", "-profile:v", "high"])
        else:
            cmd.extend(["-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-profile:v", "high"])

        cmd.extend(
            [
                "-pix_fmt",
                "yuv420p",
                "-r",
                str(fps),
                "-fps_mode",
                "cfr",
                "-video_track_timescale",
                "15360",
            ]
        )
        if audio_path is not None:
            cmd.extend(
                [
                    "-map",
                    "0:v:0",
                    "-map",
                    "1:a:0",
                    "-af",
                    f"apad,atrim=0:{exact_dur:.6f}",
                    "-c:a",
                    "aac",
                    "-ar",
                    "44100",
                    "-ac",
                    "2",
                    "-t",
                    f"{exact_dur:.6f}",
                ]
            )
        else:
            cmd.extend(["-an", "-t", f"{exact_dur:.6f}"])

        cmd.extend(["-movflags", "+faststart", str(out_mp4)])

        if enc == "h264_nvenc":
            try:
                with GPUMutex("making_movie_render", timeout_sec=180.0, evict_ollama_first=True):
                    proc = subprocess.run(
                        cmd,
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                        creationflags=_subprocess_creationflags(),
                    )
            except Exception as exc:
                last_err = str(exc)
                if out_mp4.exists():
                    out_mp4.unlink(missing_ok=True)
                continue
        else:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=_subprocess_creationflags(),
            )

        if proc.returncode == 0 and out_mp4.exists() and out_mp4.stat().st_size > 0:
            chosen_enc = enc
            break
        last_err = proc.stderr.strip()
        if out_mp4.exists():
            out_mp4.unlink(missing_ok=True)

    if not chosen_enc:
        raise RuntimeError(f"FFmpeg external clip encode failed: {last_err}")

    if enforce_qa:
        visual_qa_gate.check_video_segment_quality(
            out_mp4, context=scene.scene_id, check_watermarks=True
        )

    return out_mp4, chosen_enc


def render_scene_video_segment(
    scene: SceneSpec,
    visual_asset: Path | str | dict[str, Any],
    audio_path: Path | str | None = None,
    duration_sec: float = 4.0,
    out_mp4: Path | str = Path("segment.mp4"),
    *,
    width: int = 1280,
    height: int = 720,
    fps: int = 30,
    preset: GenrePreset | None = None,
    threads: int = 4,
    prefer_nvenc: bool = True,
    enforce_qa: bool = True,
) -> tuple[Path, str]:
    """Render a scene segment using external AI/inbox video or 3D depth parallax + Optical VFX."""
    out_path = Path(out_mp4)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fps_i = max(1, int(fps))
    n_frames = max(1, round(float(duration_sec) * fps_i))
    exact_dur = n_frames / float(fps_i)
    cpu_threads = max(1, min(6, int(threads)))
    aud = Path(audio_path) if audio_path is not None else None

    video_candidate: Path | None = None
    image_candidate: Path | None = None
    depth_candidate: Path | str | np.ndarray | None = None

    if isinstance(visual_asset, dict):
        if "video" in visual_asset and visual_asset["video"]:
            cand = Path(visual_asset["video"])
            if cand.exists():
                video_candidate = cand
        if video_candidate is None:
            raw_img = visual_asset.get("image") or visual_asset.get("preview")
            if raw_img is not None:
                image_candidate = Path(raw_img)
            depth_candidate = visual_asset.get("depth")
    else:
        vpath = Path(visual_asset)
        if vpath.suffix.lower() in _VIDEO_EXTS:
            video_candidate = vpath
        else:
            image_candidate = vpath

    if video_candidate is not None:
        return _render_external_video_clip(
            video_candidate,
            scene,
            aud,
            exact_dur,
            out_path,
            width=width,
            height=height,
            fps=fps_i,
            threads=cpu_threads,
            prefer_nvenc=prefer_nvenc,
            enforce_qa=enforce_qa,
        )

    if image_candidate is None or not image_candidate.exists():
        raise FileNotFoundError(f"Visual asset not found for {scene.scene_id}: {visual_asset!r}")

    if enforce_qa:
        visual_qa_gate.check_image_quality(
            image_candidate, context=scene.scene_id, check_watermarks=True
        )

    if depth_candidate is None and getattr(scene, "depth_map_path", ""):
        cand_d = Path(scene.depth_map_path)
        if cand_d.is_file():
            depth_candidate = cand_d

    is_tier_s = scene.scene_tier == SceneTier.TIER_S.value
    traj = "combat_shake" if is_tier_s else None
    intensity = 1.6 if is_tier_s else 1.0

    return render_depth_3d_motion_clip(
        image_candidate,
        depth_candidate,
        scene,
        out_path,
        audio_path=aud,
        duration_sec=exact_dur,
        width=width,
        height=height,
        fps=fps_i,
        preset=preset,
        camera_trajectory=traj,
        intensity=intensity,
        threads=cpu_threads,
        prefer_nvenc=prefer_nvenc,
        enforce_qa=enforce_qa,
    )


def render_godot_scene_optional(
    project_dir: Path,
    scene_res: str,
    out_mp4: Path,
    *,
    fps: int = 30,
    frames: int = 180,
) -> Path | None:
    """Optionally render a Godot 4.5.1 scene via --write-movie; returns None cleanly if unavailable."""
    pdir = Path(project_dir)
    if not Path(GODOT_BIN).exists():
        return None
    if not (pdir / "project.godot").exists():
        return None
    try:
        res_path = render_godot_movie(
            pdir,
            scene_res,
            Path(out_mp4),
            fixed_fps=int(fps),
            quit_after_frames=int(frames),
            godot_exe=GODOT_BIN,
        )
        return res_path if res_path.exists() else None
    except Exception:
        return None


__all__ = [
    "ease_in_out_cubic",
    "apply_genre_color_grade",
    "OpticalVfxCompositor",
    "render_depth_3d_motion_clip",
    "render_scene_video_segment",
    "render_godot_scene_optional",
]
