#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LDPlayer 9 Clean VM Provisioner & All-Favorites Unfavorite Engine
("gỡ favorite ko cần quan tâm db")

Features:
1. Clean Standalone VM Provisioning (`TikTok_Clean_VN`) on LDPlayer 9:
   - Non-root (`--root 0` / `basicSettings.rootMode=false`), portrait `1080,1920,420`,
     4 CPU, 4096 MB RAM, Samsung Galaxy S23 Ultra VN (`samsung` / `SM-S918B`).
   - Non-`00:DB` genuine Samsung OUI MAC address, Luhn-valid IMEI & ICCID,
     Vietnam Viettel SIM (`MCC/MNC=45204`, `IMSI=45204...`, `ICCID=898404...`,
     `+8498...`), Vietnam GPS (`ldconsole locate`), `Asia/Ho_Chi_Minh` timezone,
     and runtime `gsm.*` SIM operator properties.
   - Hard protection guard: NEVER modifies, boots, or deletes existing user VMs
     (`leidian0` / `leidian1`).
2. Dynamic LDPlayer 9 ADB Serial / Port Resolution for `TikTok_Clean_VN`.
3. Pure-RAM Screenshot & Computer-Vision Unfavorite Loop (`adb exec-out screencap -p`):
   - Zero temp files on `C:`, zero touch on `D:\\dlvideott`, zero PC cookie requests.
   - Dynamically locates the right-rail Yellow Bookmark ribbon (`#FACE15` / `#FFB800`)
     across both Standard Video posts and Photo-mode posts on `1080x1920`.
   - Verifies active Yellow fill + ribbon V-notch geometry before tapping with human
     coordinate/timing jitter, and verifies transition to White/unselected.
   - Never taps an already-white icon or unavailable video placeholder.
   - Natural human swipe-up, frozen-frame & moving-video bounce end-of-feed detection,
     automatic Favorites grid refresh (`Back` -> pull-to-refresh -> tap first card)
     until `0` Favorites remain, and protective pause on Captcha / rate-limit toast.
"""

from __future__ import annotations

import collections
import dataclasses
import io
import json
import math
import os
import random
import re
import secrets
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from PIL import Image, ImageStat

# ---------------------------------------------------------------------------
# Constants & Safety Boundaries
# ---------------------------------------------------------------------------

DEFAULT_LDPLAYER_DIR = Path(r"D:\LDPlayer\LDPlayer9")
CLEAN_VM_NAME = "TikTok_Clean_VN"
TIKTOK_PACKAGE_VN = "com.ss.android.ugc.trill"
TIKTOK_PACKAGE_GLOBAL = "com.zhiliaoapp.musically"
TIKTOK_PACKAGES = (TIKTOK_PACKAGE_VN, TIKTOK_PACKAGE_GLOBAL)

# Sacred existing user VMs that MUST NEVER be modified or deleted
PROTECTED_VM_INDICES = frozenset({0, 1})
PROTECTED_CONFIG_NAMES = frozenset({"leidian0.config", "leidian1.config"})

# Genuine Samsung Electronics unicast OUIs (never LDPlayer's signature 00:DB:xx)
SAMSUNG_MAC_OUIS = ("D022BE", "A47733", "F409D8", "283926", "E47CF9", "BC72B1")
# Samsung Galaxy S23 Ultra (SM-S918B) TAC prefixes (8 digits)
SM_S918B_TACS = ("35096667", "35189681", "35247911")
# Ho Chi Minh City central coordinates (Lng, Lat for ldconsole locate --LLI)
VN_BASE_LNG = 106.7009
VN_BASE_LAT = 10.7769


@dataclass(frozen=True)
class SpeedProfile:
    key: str
    label: str
    min_delay_sec: float
    max_delay_sec: float
    batch_break_every: int
    batch_break_sec: float


SPEED_PROFILES: Dict[str, SpeedProfile] = {
    "adaptive": SpeedProfile(
        key="adaptive",
        label="Chuẩn Thích Ứng (5.5–8.5s/bài + nghỉ 45s/50 bài)",
        min_delay_sec=5.5,
        max_delay_sec=8.5,
        batch_break_every=50,
        batch_break_sec=45.0,
    ),
    "overnight": SpeedProfile(
        key="overnight",
        label="Chậm Qua Đêm (8.0–12.0s/bài + nghỉ 60s/40 bài)",
        min_delay_sec=8.0,
        max_delay_sec=12.0,
        batch_break_every=40,
        batch_break_sec=60.0,
    ),
    "fast": SpeedProfile(
        key="fast",
        label="Nhanh (3.5–5.5s/bài + nghỉ 30s/75 bài)",
        min_delay_sec=3.5,
        max_delay_sec=5.5,
        batch_break_every=75,
        batch_break_sec=30.0,
    ),
}


@dataclass
class VMInstanceInfo:
    index: int
    name: str
    top_hwnd: int = 0
    bind_hwnd: int = 0
    android_started: int = 0
    pid: int = -1
    vbox_pid: int = -1
    width: int = 0
    height: int = 0
    dpi: int = 0

    @property
    def is_running(self) -> bool:
        return self.android_started == 1 or self.vbox_pid > 0


@dataclass
class BookmarkCandidate:
    cx: int
    cy: int
    bbox: Tuple[int, int, int, int]  # (x0, y0, x1, y1) in original image coords
    pixel_count: int
    core_ratio: float
    ring_ratio: float
    symmetry_diff: float
    upper_center_fill: float
    bottom_center_fill: float
    bottom_side_fill: float


@dataclass
class ScreenAnalysis:
    state: str
    # States:
    # - "CAPTCHA": security puzzle / verify modal detected
    # - "VIDEO_YELLOW_BOOKMARK": playable video/photo post with active yellow bookmark
    # - "VIDEO_WHITE_BOOKMARK": video/photo post whose bookmark is already white/unselected
    # - "VIDEO_UNAVAILABLE": deleted/private/unavailable video placeholder without active yellow bookmark
    # - "GRID_HAS_ITEMS": Profile Favorites 3-column grid with >= 1 video card
    # - "GRID_EMPTY": Profile Favorites grid with 0 videos remaining
    # - "UNKNOWN": unfamiliar screen (launcher, Play Store, loading, comment sheet, etc.)
    width: int
    height: int
    yellow_bookmark: Optional[BookmarkCandidate] = None
    white_bookmark: Optional[BookmarkCandidate] = None
    first_grid_card: Optional[Tuple[int, int]] = None
    detail: str = ""


@dataclass
class UnfavoriteStats:
    unfavorited: int = 0
    skipped_white: int = 0
    skipped_unavailable: int = 0
    grid_refreshes: int = 0
    swipes: int = 0
    paused_reason: str = ""
    finished_all_zero: bool = False
    stopped_by_user: bool = False


# ---------------------------------------------------------------------------
# Identity Generators (Vietnam Samsung SM-S918B + Viettel 45204)
# ---------------------------------------------------------------------------

def luhn_complete(prefix_digits: str) -> str:
    """Append the ISO/IEC 7812 Luhn check digit to a numeric prefix."""
    if not prefix_digits.isdigit():
        raise ValueError(f"Prefix must be digits only, got: {prefix_digits!r}")
    total = 0
    # Payload digits before check digit: rightmost payload digit is doubled
    for idx, ch in enumerate(reversed(prefix_digits)):
        d = ord(ch) - 48
        if idx % 2 == 0:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    check = (10 - (total % 10)) % 10
    return f"{prefix_digits}{check}"


def verify_luhn(number: str) -> bool:
    if not number or not number.isdigit() or len(number) < 2:
        return False
    return luhn_complete(number[:-1]) == number


def generate_vn_samsung_identity(rng: Optional[random.Random] = None) -> Dict[str, str]:
    """Generate a coherent Vietnam Samsung SM-S918B + Viettel 45204 device profile."""
    r = rng or random.SystemRandom()
    tac = r.choice(SM_S918B_TACS)
    serial6 = "".join(str(r.randint(0, 9)) for _ in range(6))
    imei = luhn_complete(tac + serial6)  # 15 digits

    # Viettel Vietnam: MCC=452, MNC=04 -> 15-digit IMSI
    imsi_tail = "".join(str(r.randint(0, 9)) for _ in range(10))
    imsi = f"45204{imsi_tail}"

    # ICCID: 89 (Telecom) + 84 (Vietnam) + 04 (Viettel) + 13 digits + Luhn = 20 digits
    iccid_body = "898404" + "".join(str(r.randint(0, 9)) for _ in range(13))
    iccid = luhn_complete(iccid_body)

    # Viettel mobile number +8498xxxxxxx
    phone = "+8498" + "".join(str(r.randint(0, 9)) for _ in range(7))

    # Non-00:DB genuine Samsung OUI + 6 random hex chars
    oui = r.choice(SAMSUNG_MAC_OUIS)
    mac_tail = "".join(r.choice("0123456789ABCDEF") for _ in range(6))
    mac = f"{oui}{mac_tail}"

    # Clean 16-hex Android ID
    android_id = "".join(r.choice("0123456789abcdef") for _ in range(16))

    # Vietnam GPS (Ho Chi Minh City District 1/3 with realistic micro-offset)
    lng = round(VN_BASE_LNG + r.uniform(-0.012, 0.012), 6)
    lat = round(VN_BASE_LAT + r.uniform(-0.012, 0.012), 6)

    return {
        "manufacturer": "samsung",
        "model": "SM-S918B",
        "imei": imei,
        "imsi": imsi,
        "simserial": iccid,
        "pnumber": phone,
        "androidid": android_id,
        "mac": mac,
        "gps_lng": f"{lng:.6f}",
        "gps_lat": f"{lat:.6f}",
    }


# ---------------------------------------------------------------------------
# Pure-RAM Computer Vision for TikTok 1080x1920
# ---------------------------------------------------------------------------

def is_tiktok_yellow_rgb(r: int, g: int, b: int) -> bool:
    """
    Match TikTok's active Bookmark golden-yellow fill (#FACE15 / #FFB800 / #FFC107).
    Rejects TikTok Heart red (#FE2C55), white/gray icons, skin/orange, and green share icons.
    """
    return (
        r >= 198
        and 138 <= g <= 246
        and b <= 96
        and (r - b) >= 122
        and (g - b) >= 72
        and r >= (g - 12)
        and (r - g) <= 108
    )


def is_neutral_white_rgb(r: int, g: int, b: int) -> bool:
    """Match TikTok's unselected white/translucent-white right-rail icon glyph."""
    if r < 188 or g < 188 or b < 188:
        return False
    hi = r if r >= g else g
    if b > hi:
        hi = b
    lo = r if r <= g else g
    if b < lo:
        lo = b
    return (hi - lo) <= 30


def _normalize_canvas(img: Image.Image) -> Tuple[Image.Image, float, float]:
    """
    Normalize screenshot to canonical 1080x1920 portrait coordinates if needed.
    Returns (canonical_rgb_img, scale_x_to_orig, scale_y_to_orig).
    """
    rgb = img.convert("RGB") if img.mode != "RGB" else img
    w, h = rgb.size
    if (w, h) == (1080, 1920):
        return rgb, 1.0, 1.0
    canon = rgb.resize((1080, 1920), Image.Resampling.BILINEAR)
    return canon, (w / 1080.0), (h / 1920.0)


def _find_ribbon_candidates(
    canon_img: Image.Image,
    pixel_pred: Callable[[int, int, int], bool],
    *,
    roi: Tuple[int, int, int, int] = (912, 780, 1072, 1660),
    min_area: int = 340,
    max_area: int = 5600,
    min_core_ratio: float = 0.32,
    max_ring_ratio: float = 0.30,
    min_contrast: float = 0.22,
    require_v_notch: bool = True,
    allow_outlined_v_notch: bool = False,
) -> List[BookmarkCandidate]:
    """
    Locate connected components matching `pixel_pred` in the right-rail ROI that satisfy:
    - TikTok right-rail horizontal alignment (`cx in [942, 1052]`, `cy in [810, 1630]`)
    - Bookmark ribbon size & aspect ratio (`bw/bh in [0.50, 1.26]`)
    - Pinch-row neck trimming so numeric count text (`12.3K`) right under prongs never fuses
    - High foreground fill inside bbox vs low background fill in outer margin ring
    - Bilateral horizontal symmetry & bottom inverted V-notch ribbon profile
    """
    rx0, ry0, rx1, ry1 = roi
    rw = rx1 - rx0
    rh = ry1 - ry0
    crop_bytes = canon_img.crop(roi).tobytes()

    mask = bytearray(rw * rh)
    idx = 0
    for off in range(0, len(crop_bytes), 3):
        if pixel_pred(crop_bytes[off], crop_bytes[off + 1], crop_bytes[off + 2]):
            mask[idx] = 1
        idx += 1

    # 8-connectivity (radius-1) prevents jumping across empty rows into count labels below prongs
    visited = bytearray(rw * rh)
    candidates: List[BookmarkCandidate] = []

    for sy in range(rh):
        row_off = sy * rw
        for sx in range(rw):
            start = row_off + sx
            if not mask[start] or visited[start]:
                continue

            q = collections.deque([(sx, sy)])
            visited[start] = 1
            pts: List[Tuple[int, int]] = []
            min_x = max_x = sx
            min_y = max_y = sy

            while q:
                px, py = q.popleft()
                pts.append((px, py))
                if px < min_x:
                    min_x = px
                if px > max_x:
                    max_x = px
                if py < min_y:
                    min_y = py
                if py > max_y:
                    max_y = py

                y_lo = 0 if py < 1 else py - 1
                y_hi = rh - 1 if py + 1 >= rh else py + 1
                x_lo = 0 if px < 1 else px - 1
                x_hi = rw - 1 if px + 1 >= rw else px + 1
                for ny in range(y_lo, y_hi + 1):
                    nrow = ny * rw
                    for nx in range(x_lo, x_hi + 1):
                        ni = nrow + nx
                        if mask[ni] and not visited[ni]:
                            visited[ni] = 1
                            q.append((nx, ny))

            # Detach touching count text ('12.3K') below bottom prongs if a horizontal pinch neck exists
            raw_bw = max_x - min_x + 1
            raw_bh = max_y - min_y + 1
            if raw_bh >= 54 and raw_bw >= 22:
                row_counts = [0] * raw_bh
                for _, py in pts:
                    row_counts[py - min_y] += 1
                pinch_thresh = max(4, int(raw_bw * 0.18))
                neck_start = int(raw_bh * 0.46)
                neck_end = raw_bh - 5
                cut_rel_y: Optional[int] = None
                for ry_rel in range(neck_start, max(neck_start, neck_end)):
                    if row_counts[ry_rel] <= pinch_thresh:
                        below_max = max(row_counts[ry_rel + 1 :], default=0)
                        if below_max >= max(10, int(raw_bw * 0.34)):
                            cut_rel_y = ry_rel
                            break
                if cut_rel_y is not None:
                    trim_y = min_y + cut_rel_y
                    pts = [(px, py) for px, py in pts if py <= trim_y]
                    if not pts:
                        continue
                    min_x = min(px for px, _ in pts)
                    max_x = max(px for px, _ in pts)
                    min_y = min(py for _, py in pts)
                    max_y = max(py for _, py in pts)

            area = len(pts)
            eff_min_area = 220 if allow_outlined_v_notch else min_area
            if area < eff_min_area or area > max_area:
                continue

            bw = max_x - min_x + 1
            bh = max_y - min_y + 1
            if not (22 <= bw <= 98 and 30 <= bh <= 114):
                continue

            aspect = bw / float(bh)
            if not (0.50 <= aspect <= 1.26):
                continue

            abs_x0 = rx0 + min_x
            abs_y0 = ry0 + min_y
            abs_x1 = rx0 + max_x + 1
            abs_y1 = ry0 + max_y + 1
            cx = rx0 + int(round(sum(p[0] for p in pts) / area))
            cy = ry0 + int(round(sum(p[1] for p in pts) / area))

            if not (942 <= cx <= 1052 and 810 <= cy <= 1630):
                continue

            core_ratio = area / float(bw * bh)
            eff_min_core = 0.22 if allow_outlined_v_notch else min_core_ratio
            if core_ratio < eff_min_core:
                continue

            # Outer ring contrast check (14..32 px outside bbox on canonical image)
            ox0 = max(855, abs_x0 - 32)
            oy0 = max(720, abs_y0 - 28)
            ox1 = min(1076, abs_x1 + 26)
            oy1 = min(1720, abs_y1 + 28)
            ix0 = max(ox0, abs_x0 - 10)
            iy0 = max(oy0, abs_y0 - 10)
            ix1 = min(ox1, abs_x1 + 10)
            iy1 = min(oy1, abs_y1 + 10)

            outer_bytes = canon_img.crop((ox0, oy0, ox1, oy1)).tobytes()
            ow = ox1 - ox0
            oh = oy1 - oy0
            ring_total = 0
            ring_match = 0
            for yy in range(oh):
                ay = oy0 + yy
                for xx in range(ow):
                    ax = ox0 + xx
                    if ix0 <= ax < ix1 and iy0 <= ay < iy1:
                        continue
                    ring_total += 1
                    boff = (yy * ow + xx) * 3
                    if pixel_pred(outer_bytes[boff], outer_bytes[boff + 1], outer_bytes[boff + 2]):
                        ring_match += 1

            ring_ratio = (ring_match / float(ring_total)) if ring_total > 0 else 1.0
            eff_min_contrast = 0.16 if allow_outlined_v_notch else min_contrast
            if ring_ratio > max_ring_ratio or (core_ratio - ring_ratio) < eff_min_contrast:
                continue

            # Bilateral horizontal symmetry inside bbox
            mid_x = min_x + (bw / 2.0)
            left_px = sum(1 for px, _ in pts if px + 0.5 < mid_x)
            right_px = sum(1 for px, _ in pts if px + 0.5 > mid_x)
            symmetry_diff = abs(left_px - right_px) / float(area)
            if symmetry_diff > 0.28:
                continue

            # Ribbon vertical profile: upper solid body vs bottom inverted V-notch
            c_left = min_x + int(bw * 0.34)
            c_right = min_x + max(int(bw * 0.66), int(bw * 0.34) + 1)
            up_y0 = min_y + int(bh * 0.14)
            up_y1 = min_y + max(int(bh * 0.58), int(bh * 0.14) + 1)
            bot_y0 = min_y + int(bh * 0.74)
            bot_y1 = max_y + 1

            up_center_tot = max(1, (c_right - c_left) * (up_y1 - up_y0))
            up_center_hit = 0
            for yy in range(up_y0, up_y1):
                roff = yy * rw
                for xx in range(c_left, c_right):
                    if mask[roff + xx]:
                        up_center_hit += 1
            upper_center_fill = up_center_hit / float(up_center_tot)

            bot_center_tot = max(1, (c_right - c_left) * (bot_y1 - bot_y0))
            bot_center_hit = 0
            bot_side_tot = 0
            bot_side_hit = 0
            s_left_hi = min_x + max(1, int(bw * 0.30))
            s_right_lo = min_x + min(bw - 1, int(bw * 0.70))
            for yy in range(bot_y0, bot_y1):
                roff = yy * rw
                for xx in range(c_left, c_right):
                    if mask[roff + xx]:
                        bot_center_hit += 1
                for xx in range(min_x, s_left_hi):
                    bot_side_tot += 1
                    if mask[roff + xx]:
                        bot_side_hit += 1
                for xx in range(s_right_lo, max_x + 1):
                    bot_side_tot += 1
                    if mask[roff + xx]:
                        bot_side_hit += 1

            bottom_center_fill = bot_center_hit / float(bot_center_tot)
            bottom_side_fill = (bot_side_hit / float(bot_side_tot)) if bot_side_tot > 0 else 0.0

            if require_v_notch:
                solid_v_ok = (
                    upper_center_fill >= 0.55
                    and bottom_center_fill < upper_center_fill * 0.82
                    and bottom_side_fill >= bottom_center_fill * 0.95
                )
                outlined_v_ok = False
                if not solid_v_ok and allow_outlined_v_notch:
                    # Hollow outlined white bookmark ribbon: closed top bar, straight side walls, open V-notch tip
                    top_y1 = min_y + max(2, int(bh * 0.18))
                    top_hit = sum(
                        1
                        for yy in range(min_y, top_y1)
                        for xx in range(c_left, c_right)
                        if mask[yy * rw + xx]
                    )
                    top_fill = top_hit / float(max(1, (top_y1 - min_y) * (c_right - c_left)))
                    wall_y0 = min_y + int(bh * 0.18)
                    wall_y1 = min(max_y + 1, max(wall_y0 + 1, min_y + int(bh * 0.82)))
                    lw_x1 = min_x + max(2, int(bw * 0.24))
                    rw_x0 = max_x + 1 - max(2, int(bw * 0.24))
                    lw_hit = sum(
                        1 for yy in range(wall_y0, wall_y1) for xx in range(min_x, lw_x1) if mask[yy * rw + xx]
                    )
                    rw_hit = sum(
                        1 for yy in range(wall_y0, wall_y1) for xx in range(rw_x0, max_x + 1) if mask[yy * rw + xx]
                    )
                    lw_fill = lw_hit / float(max(1, (wall_y1 - wall_y0) * (lw_x1 - min_x)))
                    rw_fill = rw_hit / float(max(1, (wall_y1 - wall_y0) * (max_x + 1 - rw_x0)))
                    tip_y0 = min_y + int(bh * 0.86)
                    tip_hit = sum(
                        1 for yy in range(tip_y0, max_y + 1) for xx in range(c_left, c_right) if mask[yy * rw + xx]
                    )
                    tip_fill = tip_hit / float(max(1, (max_y + 1 - tip_y0) * (c_right - c_left)))
                    outlined_v_ok = (
                        top_fill >= 0.28
                        and lw_fill >= 0.28
                        and rw_fill >= 0.28
                        and upper_center_fill <= 0.42
                        and tip_fill <= 0.30
                        and bottom_side_fill >= 0.15
                    )
                if not (solid_v_ok or outlined_v_ok):
                    continue

            candidates.append(
                BookmarkCandidate(
                    cx=cx,
                    cy=cy,
                    bbox=(abs_x0, abs_y0, abs_x1, abs_y1),
                    pixel_count=area,
                    core_ratio=round(core_ratio, 4),
                    ring_ratio=round(ring_ratio, 4),
                    symmetry_diff=round(symmetry_diff, 4),
                    upper_center_fill=round(upper_center_fill, 4),
                    bottom_center_fill=round(bottom_center_fill, 4),
                    bottom_side_fill=round(bottom_side_fill, 4),
                )
            )

    # Sort best candidate first (strongest core-vs-ring contrast & ribbon area)
    candidates.sort(
        key=lambda c: ((c.core_ratio - c.ring_ratio), -c.symmetry_diff, c.pixel_count),
        reverse=True,
    )
    return candidates


def _scale_candidate(cand: BookmarkCandidate, sx: float, sy: float) -> BookmarkCandidate:
    if sx == 1.0 and sy == 1.0:
        return cand
    x0, y0, x1, y1 = cand.bbox
    return dataclasses.replace(
        cand,
        cx=int(round(cand.cx * sx)),
        cy=int(round(cand.cy * sy)),
        bbox=(
            int(round(x0 * sx)),
            int(round(y0 * sy)),
            int(round(x1 * sx)),
            int(round(y1 * sy)),
        ),
    )


def _detect_captcha_modal(canon_img: Image.Image) -> bool:
    """
    Detect ByteDance/TikTok centered Captcha verification modal (bdturing puzzle/3D/rotate):
    - Outer top, bottom, left, and right-rail margins are covered by Android's ~50-60% dark scrim
      (even over a bright daylight video, outer mean luma <= 138 and undimmed >=195 pixels < 1.5%).
    - Central modal card contains crisp undimmed bright white header and slider/footer strips
      jumping >= 85 luma above the dimmed backdrop, with a non-blank puzzle region in between.
    """
    outer_boxes = [
        (120, 150, 960, 320),    # top backdrop
        (120, 1580, 960, 1760),  # bottom backdrop
        (18, 620, 96, 1300),     # left narrow backdrop outside modal card
        (984, 620, 1064, 1520),  # right narrow backdrop covering right-rail icons
    ]
    outer_means: List[float] = []
    for box in outer_boxes:
        gray_strip = canon_img.crop(box).convert("L")
        st = ImageStat.Stat(gray_strip)
        if st.mean[0] > 138.0:
            return False
        raw_l = gray_strip.tobytes()
        bright_hits = sum(1 for px in raw_l if px >= 195)
        if (bright_hits / float(max(1, len(raw_l)))) > 0.015:
            return False
        outer_means.append(st.mean[0])

    # Check central modal header & bottom slider bar for undimmed bright white card surface
    header_crop = canon_img.crop((210, 520, 870, 660))
    footer_crop = canon_img.crop((210, 1210, 870, 1380))
    puzzle_crop = canon_img.crop((220, 690, 860, 1170))

    def _white_surface_ratio(buf: bytes) -> float:
        tot = len(buf) // 3
        hits = 0
        for i in range(0, len(buf), 3):
            r, g, b = buf[i], buf[i + 1], buf[i + 2]
            if r >= 225 and g >= 225 and b >= 225 and (max(r, g, b) - min(r, g, b)) <= 20:
                hits += 1
        return hits / float(max(1, tot))

    if _white_surface_ratio(header_crop.tobytes()) < 0.42:
        return False
    if _white_surface_ratio(footer_crop.tobytes()) < 0.40:
        return False
    if _white_surface_ratio(puzzle_crop.tobytes()) > 0.88:
        return False

    card_luma = (
        ImageStat.Stat(header_crop.convert("L")).mean[0]
        + ImageStat.Stat(footer_crop.convert("L")).mean[0]
    ) * 0.5
    avg_outer = sum(outer_means) / float(len(outer_means))
    return (card_luma - avg_outer) >= 85.0


def _detect_unavailable_video(canon_img: Image.Image) -> bool:
    """
    Detect TikTok unavailable/deleted/private video placeholder in full-screen player:
    Overwhelmingly uniform dark gray/black background across upper, left, and lower video canvas
    with no active right-rail icons.
    """
    patches = [
        (80, 260, 920, 680),    # upper video area (above centered notice)
        (80, 1180, 780, 1480),  # lower-middle video area (below centered notice)
        (935, 1020, 1055, 1520),  # right-rail column (empty on unavailable placeholder)
    ]
    for box in patches:
        st = ImageStat.Stat(canon_img.crop(box).convert("L"))
        if not (6.0 <= st.mean[0] <= 52.0 and st.stddev[0] <= 11.5):
            return False
    # Centered notice text/icon creates slight contrast right in the middle (780..1080 Y)
    mid_st = ImageStat.Stat(canon_img.crop((220, 760, 860, 1120)).convert("L"))
    return mid_st.stddev[0] >= 6.0


def analyze_favorites_grid(img: Image.Image) -> Tuple[str, Optional[Tuple[int, int]], str]:
    """
    Analyze a TikTok Profile -> Favorites tab screenshot.
    Returns (grid_state, first_card_tap_xy, detail) where grid_state is:
    - "GRID_EMPTY": 0 Favorites remaining (confirmed Profile UI + flat outer columns + non-blank center message)
    - "GRID_HAS_ITEMS": >= 1 video card detected in Column 1 (immune to top-bar icons, Bio/Tab/Sub-chip height, & Collections)
    - "NOT_GRID": does not match Profile Favorites grid structure (or blank loading flash)
    """
    canon, sx, sy = _normalize_canvas(img)
    gray = canon.convert("L")

    # 1. Detect Light or Dark Profile Top Navigation Bar (y=72..198) by pixel-mode fraction.
    # Tolerates top-left (+friend/Back) & top-right (Share/Hamburger menu) icons cleanly.
    top_rgb = canon.crop((0, 72, 1080, 198)).tobytes()
    top_tot = max(1, len(top_rgb) // 3)
    light_hits = 0
    dark_hits = 0
    light_sum = 0
    dark_sum = 0
    for i in range(0, len(top_rgb), 3):
        r, g, b = top_rgb[i], top_rgb[i + 1], top_rgb[i + 2]
        chroma = max(r, g, b) - min(r, g, b)
        if r >= 234 and g >= 234 and b >= 234 and chroma <= 18:
            light_hits += 1
            light_sum += (r + g + b) // 3
        elif r <= 34 and g <= 34 and b <= 38 and chroma <= 16:
            dark_hits += 1
            dark_sum += (r + g + b) // 3

    is_light_theme = (light_hits / float(top_tot)) >= 0.72
    is_dark_theme = (dark_hits / float(top_tot)) >= 0.72
    if not (is_light_theme or is_dark_theme):
        return ("NOT_GRID", None, "Không phải màn hình lưới Hồ sơ Favorites")

    theme_luma = (light_sum / float(light_hits)) if is_light_theme else (dark_sum / float(dark_hits))

    # 2. Reject 100%-blank white/dark loading flashes so refresh lag is never mistaken for 0 items
    upper_st = ImageStat.Stat(gray.crop((0, 72, 1080, 960)))
    lower_st = ImageStat.Stat(gray.crop((0, 960, 1080, 1720)))
    if upper_st.stddev[0] < 3.5 and lower_st.stddev[0] < 3.5:
        return ("NOT_GRID", None, "Màn hình trống đang tải dữ liệu (chưa hiện lưới Hồ sơ)")

    # 3. Locate first 3:4 video thumbnail card row (y=360..1720).
    # Profile Header widgets (Avatar, Stats, Edit Profile, Bio, Tab icons, [Bài đăng | Bộ sưu tập] chips,
    # and Collection folder carousels) all carry >=36px horizontal screen padding (leaving x=4..34 as
    # pure flat theme background) and/or are <130px tall between full-width theme-bg bands.
    # Edge-to-edge 3-column video cards bleed directly across x=4..354 (~475px tall).
    scan_y0 = 360
    scan_y1 = 1720
    scan_h = scan_y1 - scan_y0
    gray_bytes = gray.crop((0, scan_y0, 1080, scan_y1)).tobytes()
    bg_tol = 13
    t_lo = max(0, int(round(theme_luma)) - bg_tol)
    t_hi = min(255, int(round(theme_luma)) + bg_tol)

    active_card_row = [False] * scan_h
    full_divider_ys: List[int] = []

    for ry in range(scan_h):
        roff = ry * 1080
        # Outer-left edge bleed (x=4..34, 30 px) + Column 1 body (x=4..354, 350 px)
        edge_non_bg = 0
        for x in range(4, 34):
            v = gray_bytes[roff + x]
            if v < t_lo or v > t_hi:
                edge_non_bg += 1

        col1_non_bg = edge_non_bg
        for x in range(34, 354):
            v = gray_bytes[roff + x]
            if v < t_lo or v > t_hi:
                col1_non_bg += 1

        # Also check Col1/Col2 border around x=359 gutter for white-bordered meme cards in multi-card rows
        c1_inner_non_bg = 0
        c2_inner_non_bg = 0
        for x in range(320, 355):
            v = gray_bytes[roff + x]
            if v < t_lo or v > t_hi:
                c1_inner_non_bg += 1
        for x in range(364, 399):
            v = gray_bytes[roff + x]
            if v < t_lo or v > t_hi:
                c2_inner_non_bg += 1

        is_col1_bleed = (edge_non_bg >= 6) and (col1_non_bg >= 78)
        is_dual_gutter_card = (col1_non_bg >= 88) and (c1_inner_non_bg >= 10) and (c2_inner_non_bg >= 10)
        if is_col1_bleed or is_dual_gutter_card:
            active_card_row[ry] = True

        # Detect full-width horizontal tab divider lines (y=640..1240)
        abs_y = scan_y0 + ry
        if 640 <= abs_y <= 1240 and edge_non_bg == 0:
            line_non_bg = sum(1 for x in range(40, 1040, 4) if not (t_lo <= gray_bytes[roff + x] <= t_hi))
            if line_non_bg >= 210:  # >= 84% of width is a horizontal divider rule
                full_divider_ys.append(abs_y)

    # Bridge tiny <=6px horizontal gaps inside a letterboxed/meme card, then find first run >=190px tall
    bridged = list(active_card_row)
    i_r = 0
    while i_r < scan_h:
        if not bridged[i_r]:
            j_r = i_r
            while j_r < scan_h and not bridged[j_r]:
                j_r += 1
            if i_r > 0 and j_r < scan_h and (j_r - i_r) <= 6:
                for k_r in range(i_r, j_r):
                    bridged[k_r] = True
            i_r = j_r
        else:
            i_r += 1

    best_card_cy: Optional[int] = None
    i_r = 0
    while i_r < scan_h:
        if bridged[i_r]:
            j_r = i_r
            while j_r < scan_h and bridged[j_r]:
                j_r += 1
            run_len = j_r - i_r
            if run_len >= 190:
                run_y0 = scan_y0 + i_r
                best_card_cy = min(1680, run_y0 + min(215, run_len // 2))
                break
            i_r = j_r
        else:
            i_r += 1

    # Fallback for 1 remaining card whose dark/light video frame nearly matches theme_luma
    # (detected via its bright/contrasting bottom-left `▷ <views>` badge at x=18..180 while Col 2 & 3 are empty)
    if best_card_cy is None:
        for y_badge in range(780, 1685, 16):
            badge_edge = gray.crop((18, y_badge, 40, y_badge + 36))
            badge_box = gray.crop((18, y_badge, 185, y_badge + 36))
            b_ext = badge_box.getextrema()
            be_ext = badge_edge.getextrema()
            edge_contrast = max(abs(be_ext[0] - theme_luma), abs(be_ext[1] - theme_luma))
            if (b_ext[1] - b_ext[0]) >= 80 and edge_contrast >= 85.0:
                empty_right = gray.crop((380, max(480, y_badge - 220), 1056, min(1720, y_badge + 36)))
                er_st = ImageStat.Stat(empty_right)
                er_ext = empty_right.getextrema()
                if er_st.stddev[0] < 4.5 and (er_ext[1] - er_ext[0]) < 25:
                    best_card_cy = max(480, y_badge - 180)
                    break

    if best_card_cy is not None:
        tap_x = int(round(180 * sx))
        tap_y = int(round(best_card_cy * sy))
        return (
            "GRID_HAS_ITEMS",
            (tap_x, tap_y),
            f"Phát hiện thẻ video đầu tiên trên lưới tại ({tap_x}, {tap_y})",
        )

    # 4. Check GRID_EMPTY (0 Favorites remaining):
    # Start empty-zone check below any detected tab-bar divider + sub-chips band.
    y_empty_top = 980
    if full_divider_ys:
        last_div = max(full_divider_ys)
        if last_div >= 920:
            y_empty_top = min(1320, last_div + 115)

    c1_outer = gray.crop((16, y_empty_top, 185, 1710))
    c3_outer = gray.crop((895, y_empty_top, 1064, 1710))
    st1 = ImageStat.Stat(c1_outer)
    st3 = ImageStat.Stat(c3_outer)
    ext1 = c1_outer.getextrema()
    ext3 = c3_outer.getextrema()
    span1 = ext1[1] - ext1[0]
    span3 = ext3[1] - ext3[0]

    center_empty = gray.crop((220, max(940, y_empty_top - 20), 860, 1710))
    st_center = ImageStat.Stat(center_empty)
    ext_center = center_empty.getextrema()
    span_center = ext_center[1] - ext_center[0]
    profile_above_st = ImageStat.Stat(gray.crop((0, 72, 1080, y_empty_top)))

    if (
        profile_above_st.stddev[0] >= 4.0
        and st1.stddev[0] < 4.5
        and st3.stddev[0] < 4.5
        and span1 < 25
        and span3 < 25
        and abs(st1.mean[0] - st3.mean[0]) < 6.0
        and abs(st1.mean[0] - theme_luma) < 18.0
        and (st_center.stddev[0] >= 4.5 or span_center >= 40)
    ):
        return (
            "GRID_EMPTY",
            None,
            f"Lưới Favorites trống 100% (std={st1.stddev[0]:.2f}/{st3.stddev[0]:.2f}, span={span1}/{span3})",
        )

    return ("NOT_GRID", None, "Không phải màn hình lưới Hồ sơ Favorites")


def analyze_tiktok_screen(img: Image.Image, *, assume_grid: bool = False) -> ScreenAnalysis:
    """
    Classify a live `1080x1920` TikTok screenshot in pure RAM.
    """
    w, h = img.size
    canon, sx, sy = _normalize_canvas(img)

    # 1. Captcha modal check always takes highest priority
    if _detect_captcha_modal(canon):
        return ScreenAnalysis(
            state="CAPTCHA",
            width=w,
            height=h,
            detail="Phát hiện khung xác minh bảo mật Captcha trên màn hình",
        )

    # 2. If caller just navigated back to Favorites grid, check grid first
    if assume_grid:
        g_state, card_xy, g_detail = analyze_favorites_grid(img)
        if g_state in ("GRID_EMPTY", "GRID_HAS_ITEMS"):
            return ScreenAnalysis(
                state=g_state,
                width=w,
                height=h,
                first_grid_card=card_xy,
                detail=g_detail,
            )

    # 3. Search for active Yellow Bookmark ribbon on right rail (Standard Video & Photo-mode)
    yellow_cands = _find_ribbon_candidates(canon, is_tiktok_yellow_rgb, require_v_notch=True)
    if yellow_cands:
        best_y = _scale_candidate(yellow_cands[0], sx, sy)
        return ScreenAnalysis(
            state="VIDEO_YELLOW_BOOKMARK",
            width=w,
            height=h,
            yellow_bookmark=best_y,
            detail=(
                f"Bookmark VÀNG tại ({best_y.cx}, {best_y.cy}) "
                f"[px={best_y.pixel_count}, core={best_y.core_ratio:.2f}, ring={best_y.ring_ratio:.2f}]"
            ),
        )

    # 4. Search for already-White unselected Bookmark ribbon on right rail (filled or outlined)
    white_cands = _find_ribbon_candidates(
        canon,
        is_neutral_white_rgb,
        min_area=260,
        max_area=5600,
        min_core_ratio=0.28,
        max_ring_ratio=0.34,
        min_contrast=0.18,
        require_v_notch=True,
        allow_outlined_v_notch=True,
    )
    if white_cands:
        best_w = _scale_candidate(white_cands[0], sx, sy)
        return ScreenAnalysis(
            state="VIDEO_WHITE_BOOKMARK",
            width=w,
            height=h,
            white_bookmark=best_w,
            detail=f"Bookmark TRẮNG (đã gỡ sẵn) tại ({best_w.cx}, {best_w.cy})",
        )

    # 5. Check if video is an unavailable/deleted placeholder (never tap!)
    if _detect_unavailable_video(canon):
        return ScreenAnalysis(
            state="VIDEO_UNAVAILABLE",
            width=w,
            height=h,
            detail="Video không khả dụng / riêng tư / đã xóa (không có Bookmark vàng)",
        )

    # 6. Check if user is sitting on Profile Favorites Grid
    g_state, card_xy, g_detail = analyze_favorites_grid(img)
    if g_state in ("GRID_EMPTY", "GRID_HAS_ITEMS"):
        return ScreenAnalysis(
            state=g_state,
            width=w,
            height=h,
            first_grid_card=card_xy,
            detail=g_detail,
        )

    return ScreenAnalysis(
        state="UNKNOWN",
        width=w,
        height=h,
        detail="Chưa nhận diện được nút Bookmark (có thể đang tải, mở khung bình luận, hoặc chưa mở video TikTok)",
    )


def verify_yellow_to_white_transition(
    post_img: Image.Image,
    pre_bookmark: BookmarkCandidate,
    pre_img: Optional[Image.Image] = None,
) -> Tuple[bool, str]:
    """
    Verify after tapping `pre_bookmark` that:
    1. No Captcha modal popped up.
    2. Yellow pixels inside the tapped bookmark bbox disappeared (< 22% of pre-tap count).
    3. Neutral white unselected bookmark pixels now occupy that same icon box, while distinguishing
       a newly opened white comment/share bottom sheet from a video that already had a bright background.
    """
    canon, sx, sy = _normalize_canvas(post_img)
    if _detect_captcha_modal(canon):
        return False, "CAPTCHA"

    # Map pre_bookmark bbox back to canonical 1080x1920
    cx0 = max(895, int(round(pre_bookmark.bbox[0] / sx)) - 6)
    cy0 = max(760, int(round(pre_bookmark.bbox[1] / sy)) - 6)
    cx1 = min(1076, int(round(pre_bookmark.bbox[2] / sx)) + 6)
    cy1 = min(1680, int(round(pre_bookmark.bbox[3] / sy)) + 6)

    patch = canon.crop((cx0, cy0, cx1, cy1)).tobytes()
    yellow_now = 0
    white_now = 0
    for i in range(0, len(patch), 3):
        r, g, b = patch[i], patch[i + 1], patch[i + 2]
        if is_tiktok_yellow_rgb(r, g, b):
            yellow_now += 1
        elif r >= 165 and g >= 165 and b >= 165 and (max(r, g, b) - min(r, g, b)) <= 34:
            white_now += 1

    max_allowed_yellow = max(75, int(pre_bookmark.pixel_count * 0.22))
    if yellow_now > max_allowed_yellow:
        return (
            False,
            f"STILL_YELLOW (còn {yellow_now} px vàng, trước đó {pre_bookmark.pixel_count} px)",
        )

    def _white_ratio_in_box(c_img: Image.Image, box: Tuple[int, int, int, int]) -> float:
        raw = c_img.crop(box).tobytes()
        hits = sum(
            1
            for k in range(0, len(raw), 3)
            if is_neutral_white_rgb(raw[k], raw[k + 1], raw[k + 2])
        )
        return hits / float(max(1, len(raw) // 3))

    # Ensure we didn't open a white bottom sheet (compare against pre_img if available, or upper canvas)
    left_box = (420, cy0, 820, cy1)
    bg_white_ratio = _white_ratio_in_box(canon, left_box)
    sheet_opened = False
    if bg_white_ratio >= 0.72:
        if pre_img is not None:
            pre_canon, _, _ = _normalize_canvas(pre_img)
            pre_bg_white = _white_ratio_in_box(pre_canon, left_box)
            sheet_opened = (bg_white_ratio - pre_bg_white) >= 0.30
        else:
            upper_white = _white_ratio_in_box(canon, (180, 160, 820, 560))
            lower_slab_std = ImageStat.Stat(canon.crop((120, max(780, cy0 - 80), 860, min(1800, cy1 + 120))).convert("L")).stddev[0]
            sheet_opened = (upper_white < 0.45) and (lower_slab_std < 18.0)

    if white_now >= 150 and not sheet_opened:
        return (
            True,
            f"OK_WHITE (vàng {pre_bookmark.pixel_count}->{yellow_now} px, trắng={white_now} px)",
        )

    # Fallback full right-rail white ribbon check
    analysis = analyze_tiktok_screen(post_img)
    if analysis.state == "VIDEO_WHITE_BOOKMARK":
        return True, f"OK_WHITE_RAIL ({analysis.detail})"

    return (
        False,
        f"UNCONFIRMED (vàng={yellow_now} px, trắng={white_now} px, bg_white={bg_white_ratio:.2f})",
    )


def compute_feed_signatures(img: Image.Image) -> Tuple[bytes, bytes]:
    """
    Return `(center_canvas_sig, caption_white_text_sig)` on canonical 1080x1920:
    - `center_canvas_sig`: 32x32 RGB thumbnail of central video area `(90, 260, 880, 1420)`.
    - `caption_white_text_sig`: 32x16 white-glyph density map of bottom-left `@username` &
      caption region `(36, 1420, 700, 1740)`. Extracting the neutral-white UI text mask makes
      the signature invariant to moving video pixels behind the transparent caption overlay!
    """
    canon, _, _ = _normalize_canvas(img)
    center_sig = (
        canon.crop((90, 260, 880, 1420))
        .resize((32, 32), Image.Resampling.BILINEAR)
        .tobytes()
    )

    cap_crop = canon.crop((36, 1420, 700, 1740))
    cw, ch = cap_crop.size
    cap_rgb = cap_crop.tobytes()
    white_mask = bytearray(cw * ch)
    px_idx = 0
    for off in range(0, len(cap_rgb), 3):
        if is_neutral_white_rgb(cap_rgb[off], cap_rgb[off + 1], cap_rgb[off + 2]):
            white_mask[px_idx] = 255
        px_idx += 1

    mask_img = Image.frombytes("L", (cw, ch), bytes(white_mask))
    caption_sig = mask_img.resize((32, 16), Image.Resampling.BOX).tobytes()
    return center_sig, caption_sig


def signature_mad(sig_a: bytes, sig_b: bytes) -> float:
    """Mean Absolute Difference per channel byte between two equal-length signatures."""
    if not sig_a or len(sig_a) != len(sig_b):
        return 255.0
    total = sum(abs(a - b) for a, b in zip(sig_a, sig_b))
    return total / float(len(sig_a))


def _mask_cell_iou(mask_a: bytes, mask_b: bytes, threshold: int = 20) -> float:
    """
    Intersection-over-Union of sparse white-text character cells in two 32x16 masks.
    Returns 0.0 when no text cells exist (`union < 3`) or when a bright white video background
    floods >58% of the caption crop (not sparse UI text glyphs).
    """
    if not mask_a or len(mask_a) != len(mask_b):
        return 0.0
    inter = 0
    union = 0
    for a, b in zip(mask_a, mask_b):
        ha = a >= threshold
        hb = b >= threshold
        if ha and hb:
            inter += 1
            union += 1
        elif ha or hb:
            union += 1
    if union < 3 or union > int(len(mask_a) * 0.58):
        return 0.0
    return inter / float(union)


def is_same_feed_item(
    prev_sigs: Tuple[bytes, bytes],
    curr_sigs: Tuple[bytes, bytes],
    *,
    curr_bookmark_is_white: bool = False,
) -> Tuple[bool, str]:
    """
    Detect frozen frame OR end-of-feed bounce (including moving last video whose `@username`
    & caption white-text layout stays identical while its bookmark is already white).
    """
    center_mad = signature_mad(prev_sigs[0], curr_sigs[0])
    caption_mad = signature_mad(prev_sigs[1], curr_sigs[1])
    caption_iou = _mask_cell_iou(prev_sigs[1], curr_sigs[1])

    if center_mad < 5.5 and caption_mad < 6.0:
        return (
            True,
            f"Khung hình đứng yên / chạm đáy danh sách (center_mad={center_mad:.2f}, caption_mad={caption_mad:.2f})",
        )

    if curr_bookmark_is_white and caption_mad < 8.5 and caption_iou >= 0.72:
        return (
            True,
            f"Chạm đáy danh sách trên video động (caption_iou={caption_iou:.2f}, caption_mad={caption_mad:.2f})",
        )

    return (
        False,
        f"Đã qua bài mới (center_mad={center_mad:.2f}, caption_iou={caption_iou:.2f})",
    )


# ---------------------------------------------------------------------------
# Subprocess Helper (Windows No-Window Safe)
# ---------------------------------------------------------------------------

def _win_creationflags() -> int:
    return getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0


# ---------------------------------------------------------------------------
# LDPlayer 9 Controller & All-Favorites Unfavorite Engine
# ---------------------------------------------------------------------------

class LDPlayerUnfavoriteEngine:
    def __init__(
        self,
        ldplayer_dir: Path | str = DEFAULT_LDPLAYER_DIR,
        vm_name: str = CLEAN_VM_NAME,
        log_fn: Optional[Callable[[str], None]] = None,
    ) -> None:
        self.ld_dir = Path(ldplayer_dir)
        self.vm_name = vm_name
        self.ldconsole = self.ld_dir / "ldconsole.exe"
        self.adb = self.ld_dir / "adb.exe"
        self.config_dir = self.ld_dir / "vms" / "config"
        self._log_fn = log_fn or (lambda msg: print(msg, flush=True))
        self._cached_serial: Optional[str] = None
        self._vn_env_applied_key: Optional[Tuple[int, int, str]] = None

    def log(self, msg: str) -> None:
        self._log_fn(msg)

    def ensure_binaries(self) -> None:
        if not self.ldconsole.is_file():
            raise FileNotFoundError(f"Không tìm thấy ldconsole.exe tại: {self.ldconsole}")
        if not self.adb.is_file():
            raise FileNotFoundError(f"Không tìm thấy adb.exe tại: {self.adb}")

    def _run_ldconsole(self, args: Sequence[str], timeout: float = 30.0) -> subprocess.CompletedProcess:
        self.ensure_binaries()
        cmd = [str(self.ldconsole), *args]
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            creationflags=_win_creationflags(),
        )

    def _run_adb(
        self,
        args: Sequence[str],
        *,
        serial: Optional[str] = None,
        timeout: float = 20.0,
        binary: bool = False,
    ) -> subprocess.CompletedProcess:
        self.ensure_binaries()
        cmd = [str(self.adb)]
        if serial:
            cmd.extend(["-s", serial])
        cmd.extend(args)
        if binary:
            return subprocess.run(
                cmd,
                capture_output=True,
                timeout=timeout,
                creationflags=_win_creationflags(),
            )
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            creationflags=_win_creationflags(),
        )

    # ------------------ VM Discovery & Safety Guards ------------------

    def list_vms(self) -> List[VMInstanceInfo]:
        res = self._run_ldconsole(["list2"], timeout=15.0)
        vms: List[VMInstanceInfo] = []
        for raw_line in (res.stdout or "").splitlines():
            line = raw_line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) < 7 or not parts[0].lstrip("-").isdigit():
                continue
            try:
                vms.append(
                    VMInstanceInfo(
                        index=int(parts[0]),
                        name=parts[1],
                        top_hwnd=int(parts[2]),
                        bind_hwnd=int(parts[3]),
                        android_started=int(parts[4]),
                        pid=int(parts[5]),
                        vbox_pid=int(parts[6]),
                        width=int(parts[7]) if len(parts) > 7 else 0,
                        height=int(parts[8]) if len(parts) > 8 else 0,
                        dpi=int(parts[9]) if len(parts) > 9 else 0,
                    )
                )
            except ValueError:
                continue
        return vms

    def get_target_vm(self) -> Optional[VMInstanceInfo]:
        for vm in self.list_vms():
            if vm.name == self.vm_name:
                return vm
        return None

    def _assert_vm_not_protected(self, vm_index: int, config_path: Optional[Path] = None) -> None:
        if vm_index in PROTECTED_VM_INDICES:
            raise RuntimeError(
                f"CHẶN AN TOÀN: Từ chối can thiệp máy ảo gốc index={vm_index} "
                f"(leidian0 / leidian1 được bảo vệ tuyệt đối)!"
            )
        if config_path is not None and config_path.name.lower() in PROTECTED_CONFIG_NAMES:
            raise RuntimeError(
                f"CHẶN AN TOÀN: Từ chối ghi file cấu hình được bảo vệ: {config_path}!"
            )

    def get_vm_config_path(self, vm_index: int) -> Path:
        cfg = self.config_dir / f"leidian{vm_index}.config"
        self._assert_vm_not_protected(vm_index, cfg)
        return cfg

    def read_vm_config(self, vm_index: int) -> Dict[str, object]:
        cfg_path = self.get_vm_config_path(vm_index)
        if not cfg_path.is_file():
            return {}
        return json.loads(cfg_path.read_text(encoding="utf-8"))

    # ------------------ Clean VM Provisioning ------------------

    def setup_clean_vm(self, *, regenerate_identity: bool = False) -> Dict[str, object]:
        """
        Create (if missing) and configure standalone clean VM `TikTok_Clean_VN`:
        - `--root 0` (non-root), `1080,1920,420`, `4` CPU, `4096` MB RAM
        - Samsung VN `SM-S918B`, non-`00:DB` Samsung MAC, Viettel `45204` SIM/IMSI/ICCID/`+8498...`
        - Vietnam GPS via `ldconsole locate` & `basicSettings.adbDebug = 1`
        - Existing VMs `leidian0` and `leidian1` are 100% untouched.
        """
        self.ensure_binaries()
        vm = self.get_target_vm()
        created_new = False

        if vm is None:
            self.log(f"🆕 Đang tạo máy ảo độc lập mới: {self.vm_name} ...")
            add_res = self._run_ldconsole(["add", "--name", self.vm_name], timeout=30.0)
            for _ in range(10):
                time.sleep(0.5)
                vm = self.get_target_vm()
                if vm is not None:
                    break
            if vm is None:
                raise RuntimeError(
                    f"Không tìm thấy máy ảo '{self.vm_name}' sau lệnh ldconsole add "
                    f"(rc={add_res.returncode}, out={add_res.stderr or add_res.stdout})!"
                )
            created_new = True

        self._assert_vm_not_protected(vm.index)

        # Ensure VM is stopped before modifying hardware & config JSON
        if vm.is_running:
            self.log(f"⏹️ Máy ảo {self.vm_name} (index={vm.index}) đang chạy — tạm tắt để ghi cấu hình sạch...")
            self._run_ldconsole(["quit", "--index", str(vm.index)], timeout=20.0)
            deadline = time.time() + 25.0
            while time.time() < deadline:
                cur = self.get_target_vm()
                if cur and not cur.is_running:
                    break
                time.sleep(1.0)

        cfg_path = self.get_vm_config_path(vm.index)
        existing_cfg = self.read_vm_config(vm.index)

        # Preserve already-clean VN Samsung identity across re-runs unless regenerate_identity=True
        cur_imsi = str(existing_cfg.get("propertySettings.phoneIMSI", ""))
        cur_iccid = str(existing_cfg.get("propertySettings.phoneSimSerial", ""))
        cur_mac = str(existing_cfg.get("propertySettings.macAddress", "")).upper()
        cur_imei = str(existing_cfg.get("propertySettings.phoneIMEI", ""))
        cur_phone = str(existing_cfg.get("propertySettings.phoneNumber", ""))
        cur_aid = str(existing_cfg.get("propertySettings.phoneAndroidId", ""))

        has_clean_vn_identity = (
            not created_new
            and not regenerate_identity
            and cur_imsi.startswith("45204")
            and len(cur_imsi) == 15
            and cur_iccid.startswith("898404")
            and verify_luhn(cur_iccid)
            and len(cur_mac) == 12
            and not cur_mac.startswith("00DB")
            and verify_luhn(cur_imei)
            and cur_phone.startswith("+8498")
            and len(cur_aid) == 16
        )

        fresh_id = generate_vn_samsung_identity()
        identity = (
            {
                "manufacturer": "samsung",
                "model": "SM-S918B",
                "imei": cur_imei,
                "imsi": cur_imsi,
                "simserial": cur_iccid,
                "pnumber": cur_phone,
                "androidid": cur_aid,
                "mac": cur_mac,
                "gps_lng": str(existing_cfg.get("locationSettings.gpsLng", fresh_id["gps_lng"])),
                "gps_lat": str(existing_cfg.get("locationSettings.gpsLat", fresh_id["gps_lat"])),
            }
            if has_clean_vn_identity
            else fresh_id
        )

        self.log(
            f"⚙️ Áp dụng cấu hình Samsung VN (index={vm.index}, model={identity['model']}, "
            f"IMSI={identity['imsi'][:5]}***, MAC={identity['mac'][:6]}**, root=0, 1080x1920x420)..."
        )

        mod_args = [
            "modify",
            "--index", str(vm.index),
            "--resolution", "1080,1920,420",
            "--cpu", "4",
            "--memory", "4096",
            "--manufacturer", identity["manufacturer"],
            "--model", identity["model"],
            "--pnumber", identity["pnumber"],
            "--imei", identity["imei"],
            "--imsi", identity["imsi"],
            "--simserial", identity["simserial"],
            "--androidid", identity["androidid"],
            "--mac", identity["mac"],
            "--autorotate", "0",
            "--lockwindow", "0",
            "--root", "0",
        ]
        mod_res = self._run_ldconsole(mod_args, timeout=30.0)

        # Set Vietnam GPS coordinates via ldconsole locate (--LLI Lng,Lat)
        lli = f"{identity['gps_lng']},{identity['gps_lat']}"
        self._run_ldconsole(["locate", "--index", str(vm.index), "--LLI", lli], timeout=15.0)

        # Enforce hardware, SIM, basicSettings.adbDebug=1 & rootMode=false in leidian<idx>.config ONLY
        # (Note: ldconsole v9.2.6.1 often exits with code 1 even on success, so we verify & enforce JSON directly)
        self._assert_vm_not_protected(vm.index, cfg_path)
        cfg_data = self.read_vm_config(vm.index)
        if not cfg_data and mod_res.returncode != 0:
            raise RuntimeError(
                f"ldconsole modify không tạo được cấu hình cho index={vm.index}: "
                f"{mod_res.stderr or mod_res.stdout}"
            )
        cfg_data["statusSettings.playerName"] = self.vm_name
        cfg_data["advancedSettings.resolution"] = {"width": 1080, "height": 1920}
        cfg_data["advancedSettings.resolutionDpi"] = 420
        cfg_data["advancedSettings.cpuCount"] = 4
        cfg_data["advancedSettings.memorySize"] = 4096
        cfg_data["basicSettings.adbDebug"] = 1
        cfg_data["basicSettings.rootMode"] = False
        cfg_data["basicSettings.autoRotate"] = False
        cfg_data["basicSettings.lockWindow"] = False
        cfg_data["basicSettings.isForceLandscape"] = False
        cfg_data["propertySettings.phoneManufacturer"] = identity["manufacturer"]
        cfg_data["propertySettings.phoneModel"] = identity["model"]
        cfg_data["propertySettings.phoneIMEI"] = identity["imei"]
        cfg_data["propertySettings.phoneIMSI"] = identity["imsi"]
        cfg_data["propertySettings.phoneSimSerial"] = identity["simserial"]
        cfg_data["propertySettings.phoneNumber"] = identity["pnumber"]
        cfg_data["propertySettings.phoneAndroidId"] = identity["androidid"]
        cfg_data["propertySettings.macAddress"] = identity["mac"]
        cfg_data["locationSettings.gpsLng"] = float(identity["gps_lng"])
        cfg_data["locationSettings.gpsLat"] = float(identity["gps_lat"])

        tmp_cfg = cfg_path.with_suffix(".config.tmp")
        tmp_cfg.write_text(json.dumps(cfg_data, indent=4, ensure_ascii=False), encoding="utf-8")
        os.replace(tmp_cfg, cfg_path)

        self.log(f"✅ Đã cấu hình xong máy ảo sạch '{self.vm_name}' (leidian{vm.index}.config)!")
        return {
            "created_new": created_new,
            "vm_index": vm.index,
            "vm_name": self.vm_name,
            "config_path": str(cfg_path),
            "identity": identity,
        }

    # ------------------ Dynamic ADB Serial Resolution ------------------

    def _list_online_adb_serials(self) -> List[str]:
        res = self._run_adb(["devices"], timeout=10.0)
        serials: List[str] = []
        for line in (res.stdout or "").splitlines():
            line = line.strip()
            if not line or line.startswith("List of devices"):
                continue
            parts = line.split()
            if len(parts) >= 2 and parts[1] == "device":
                serials.append(parts[0])
        return serials

    def resolve_adb_serial(self, vm_index: Optional[int] = None) -> str:
        """
        Dynamically resolve and verify the ADB serial belonging strictly to `TikTok_Clean_VN`.
        Cross-checks LDPlayer port formulas (`emulator-{5554+2*idx}` / `127.0.0.1:{5555+2*idx}`),
        `ldconsole adb --command get-serialno`, and configured `android_id`.
        """
        vm = self.get_target_vm()
        if vm is None:
            raise RuntimeError(f"Máy ảo '{self.vm_name}' chưa được tạo! Hãy chạy Cấu hình Máy Ảo trước.")
        idx = vm.index if vm_index is None else vm_index
        self._assert_vm_not_protected(idx)

        expected_tcp = f"127.0.0.1:{5555 + idx * 2}"
        expected_emu = f"emulator-{5554 + idx * 2}"

        # Ensure ADB server is up and try direct TCP connect for this instance's ADB port
        self._run_adb(["start-server"], timeout=12.0)
        self._run_adb(["connect", expected_tcp], timeout=8.0)

        online = self._list_online_adb_serials()

        # Candidate priority list
        ordered_candidates: List[str] = []
        if self._cached_serial and self._cached_serial in online:
            ordered_candidates.append(self._cached_serial)

        # Ask ldconsole directly which serial belongs to --index idx
        ld_adb = self._run_ldconsole(
            ["adb", "--index", str(idx), "--command", "get-serialno"],
            timeout=8.0,
        )
        ld_serial = (ld_adb.stdout or "").strip().splitlines()
        if ld_serial:
            s0 = ld_serial[-1].strip()
            if s0 in online and s0 not in ordered_candidates:
                ordered_candidates.append(s0)

        for cand in (expected_emu, expected_tcp):
            if cand in online and cand not in ordered_candidates:
                ordered_candidates.append(cand)

        for cand in online:
            if cand not in ordered_candidates:
                ordered_candidates.append(cand)

        if not ordered_candidates:
            raise RuntimeError(
                f"Chưa thấy kết nối ADB online cho '{self.vm_name}' "
                f"(mong đợi {expected_emu} hoặc {expected_tcp}). Hãy kiểm tra máy ảo đã khởi động xong chưa."
            )

        cfg = self.read_vm_config(idx)
        expected_aid = str(cfg.get("propertySettings.phoneAndroidId", "")).strip().lower()

        # Prefer candidate whose android_id matches leidian<idx>.config (prevents cross-VM collision!)
        fallback_good: Optional[str] = None
        for serial in ordered_candidates:
            aid_res = self._run_adb(
                ["shell", "settings", "get", "secure", "android_id"],
                serial=serial,
                timeout=6.0,
            )
            if aid_res.returncode != 0:
                continue
            got_aid = (aid_res.stdout or "").strip().lower()
            if expected_aid and got_aid == expected_aid:
                self._cached_serial = serial
                return serial
            if serial in (expected_emu, expected_tcp) and fallback_good is None:
                fallback_good = serial

        if fallback_good:
            self._cached_serial = fallback_good
            return fallback_good

        raise RuntimeError(
            f"Có thiết bị ADB ({online}) nhưng không khớp Android ID của '{self.vm_name}'!"
        )

    # ------------------ Boot, VN Runtime Props & Google Play ------------------

    def apply_runtime_vn_environment(self, vm_index: int, serial: str) -> Dict[str, str]:
        """
        Apply Vietnam Viettel (`45204` / `vn`) SIM/network operator properties, GPS location,
        and `Asia/Ho_Chi_Minh` timezone to the running VM without requiring root mode.
        """
        self._assert_vm_not_protected(vm_index)
        props_to_set = {
            "gsm.sim.operator.numeric": "45204",
            "gsm.operator.numeric": "45204",
            "gsm.sim.operator.iso-country": "vn",
            "gsm.operator.iso-country": "vn",
            "gsm.sim.operator.alpha": "Viettel",
            "gsm.operator.alpha": "Viettel",
            "gsm.sim.state": "READY",
            "persist.sys.timezone": "Asia/Ho_Chi_Minh",
            "persist.sys.country": "VN",
            "persist.sys.language": "vi",
        }

        for key, val in props_to_set.items():
            # ldconsole setprop communicates with LDPlayer's internal guest daemon even when root=0
            self._run_ldconsole(
                ["setprop", "--index", str(vm_index), "--key", key, "--value", val],
                timeout=8.0,
            )

        # Reinforce Vietnam GPS live on running VM
        lng = round(VN_BASE_LNG + random.uniform(-0.005, 0.005), 6)
        lat = round(VN_BASE_LAT + random.uniform(-0.005, 0.005), 6)
        self._run_ldconsole(
            ["locate", "--index", str(vm_index), "--LLI", f"{lng:.6f},{lat:.6f}"],
            timeout=8.0,
        )

        # Disable auto_time_zone override so Asia/Ho_Chi_Minh sticks cleanly
        self._run_adb(
            ["shell", "settings", "put", "global", "auto_time_zone", "0"],
            serial=serial,
            timeout=6.0,
        )
        self._run_adb(
            ["shell", "service", "call", "alarm", "3", "s16", "Asia/Ho_Chi_Minh"],
            serial=serial,
            timeout=6.0,
        )

        # Read back verified runtime properties
        verified: Dict[str, str] = {}
        for key in (
            "ro.product.manufacturer",
            "ro.product.model",
            "gsm.sim.operator.numeric",
            "gsm.sim.operator.iso-country",
            "gsm.operator.iso-country",
            "persist.sys.timezone",
        ):
            r = self._run_adb(["shell", "getprop", key], serial=serial, timeout=6.0)
            verified[key] = (r.stdout or "").strip()
        vm = self.get_target_vm()
        if vm is not None:
            self._vn_env_applied_key = (vm_index, vm.vbox_pid, serial)
        return verified

    def _ensure_runtime_vn_if_running(self, serial: str) -> None:
        """
        Ensure volatile `gsm.sim.operator.*` (`45204`/`vn`) & `Asia/Ho_Chi_Minh` props are injected
        even when the user booted `TikTok_Clean_VN` manually via LDPlayer Desktop shortcut.
        """
        try:
            vm = self.get_target_vm()
        except Exception:
            return
        if vm is None or not vm.is_running or vm.index in PROTECTED_VM_INDICES:
            return
        key = (vm.index, vm.vbox_pid, serial)
        if self._vn_env_applied_key == key:
            return
        cur_num = self._run_adb(
            ["shell", "getprop", "gsm.sim.operator.numeric"], serial=serial, timeout=5.0
        )
        cur_iso = self._run_adb(
            ["shell", "getprop", "gsm.operator.iso-country"], serial=serial, timeout=5.0
        )
        cur_tz = self._run_adb(
            ["shell", "getprop", "persist.sys.timezone"], serial=serial, timeout=5.0
        )
        if (
            (cur_num.stdout or "").strip() == "45204"
            and (cur_iso.stdout or "").strip().lower() == "vn"
            and (cur_tz.stdout or "").strip() == "Asia/Ho_Chi_Minh"
        ):
            self._vn_env_applied_key = key
            return
        self.apply_runtime_vn_environment(vm.index, serial)

    def boot_vm_and_wait(
        self,
        *,
        timeout_sec: float = 140.0,
        open_play_store: bool = True,
        stop_event: Optional[threading.Event] = None,
    ) -> Dict[str, object]:
        """
        Boot `TikTok_Clean_VN`, wait for Android `sys.boot_completed=1` & ADB ready,
        apply Vietnam SIM/timezone runtime properties, and optionally open Google Play
        directly on TikTok (`market://details?id=com.ss.android.ugc.trill`).
        """
        vm = self.get_target_vm()
        if vm is None:
            self.log(f"ℹ️ Máy ảo '{self.vm_name}' chưa có — tự động tạo cấu hình sạch trước khi bật...")
            self.setup_clean_vm()
            vm = self.get_target_vm()
            assert vm is not None

        self._assert_vm_not_protected(vm.index)

        if not vm.is_running:
            self.log(
                f"🚀 Đang khởi động máy ảo '{self.vm_name}' (index={vm.index})... "
                "(Nếu Windows hiện bảng hỏi quyền UAC cho dnplayer.exe, hãy bấm 'Yes' / 'Có')"
            )
            launch_res = self._run_ldconsole(["launch", "--index", str(vm.index)], timeout=20.0)
            started_spawn = False
            for wait_i in range(15):
                time.sleep(1.0)
                cur_vm = self.get_target_vm()
                if cur_vm and (cur_vm.is_running or cur_vm.top_hwnd > 0 or cur_vm.pid > 0):
                    started_spawn = True
                    break
                if wait_i == 6:
                    self.log("⏳ Đang chờ cửa sổ LDPlayer khởi chạy (hãy kiểm tra hộp thoại UAC trên thanh tác vụ nếu có)...")
            if not started_spawn and launch_res.returncode != 0 and (launch_res.stderr or "").strip():
                raise RuntimeError(
                    f"Không thể khởi chạy '{self.vm_name}' (rc={launch_res.returncode}): "
                    f"{launch_res.stderr or launch_res.stdout}"
                )
        else:
            self.log(f"🟢 Máy ảo '{self.vm_name}' (index={vm.index}) đang hoạt động.")

        deadline = time.time() + timeout_sec
        serial: Optional[str] = None
        boot_ok = False
        while time.time() < deadline:
            if stop_event and stop_event.is_set():
                raise InterruptedError("Đã hủy chờ khởi động theo yêu cầu người dùng.")
            cur = self.get_target_vm()
            if cur and cur.android_started == 1:
                try:
                    serial = self.resolve_adb_serial(vm.index)
                    bc = self._run_adb(
                        ["shell", "getprop", "sys.boot_completed"],
                        serial=serial,
                        timeout=6.0,
                    )
                    pm = self._run_adb(
                        ["shell", "pm", "path", "android"],
                        serial=serial,
                        timeout=8.0,
                    )
                    if (bc.stdout or "").strip() == "1" and "package:" in (pm.stdout or ""):
                        boot_ok = True
                        break
                except Exception:
                    pass
            time.sleep(2.0)

        if not boot_ok or not serial:
            raise TimeoutError(
                f"Quá thời gian chờ ({int(timeout_sec)}s) khởi động Android & ADB cho '{self.vm_name}'."
            )

        self.log(f"🔌 Đã kết nối ADB tới '{self.vm_name}' qua serial `{serial}` — đang nạp môi trường VN...")
        props = self.apply_runtime_vn_environment(vm.index, serial)

        play_intent_output = ""
        if open_play_store:
            play_intent_output = self.open_google_play_tiktok(serial=serial)

        return {
            "vm_index": vm.index,
            "serial": serial,
            "props": props,
            "play_intent": play_intent_output,
        }

    def open_google_play_tiktok(
        self,
        *,
        package_name: str = TIKTOK_PACKAGE_VN,
        serial: Optional[str] = None,
    ) -> str:
        s = serial or self.resolve_adb_serial()
        self.log(f"🛒 Đang mở Google Play trang cài TikTok ({package_name})...")
        res = self._run_adb(
            [
                "shell",
                "am",
                "start",
                "-a",
                "android.intent.action.VIEW",
                "-d",
                f"market://details?id={package_name}",
                "com.android.vending",
            ],
            serial=s,
            timeout=12.0,
        )
        out = ((res.stdout or "") + "\n" + (res.stderr or "")).strip()
        if res.returncode != 0 or "Error:" in out or "Unable to resolve" in out:
            res2 = self._run_adb(
                [
                    "shell",
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-d",
                    f"https://play.google.com/store/apps/details?id={package_name}",
                ],
                serial=s,
                timeout=12.0,
            )
            out = ((res2.stdout or "") + "\n" + (res2.stderr or "")).strip()
        return out

    def get_installed_tiktok_package(self, serial: Optional[str] = None) -> Optional[str]:
        s = serial or self.resolve_adb_serial()
        for pkg in TIKTOK_PACKAGES:
            r = self._run_adb(["shell", "pm", "path", pkg], serial=s, timeout=8.0)
            if "package:" in (r.stdout or ""):
                return pkg
        return None

    def launch_tiktok_app(self, serial: Optional[str] = None) -> str:
        s = serial or self.resolve_adb_serial()
        self._ensure_runtime_vn_if_running(s)
        pkg = self.get_installed_tiktok_package(serial=s)
        if not pkg:
            self.log("ℹ️ Chưa phát hiện TikTok đã cài — chuyển sang mở Google Play để cài đặt...")
            return self.open_google_play_tiktok(serial=s)
        self.log(f"📲 Đang mở ứng dụng TikTok ({pkg})...")
        r = self._run_adb(
            ["shell", "monkey", "-p", pkg, "-c", "android.intent.category.LAUNCHER", "1"],
            serial=s,
            timeout=10.0,
        )
        return (r.stdout or r.stderr or "").strip()

    # ------------------ Health Check & ADB Primitives ------------------

    def check_environment(self) -> Dict[str, object]:
        """Full diagnostic of `TikTok_Clean_VN`, ADB, root=0, 1080x1920, VN SIM props, and screen."""
        vm = self.get_target_vm()
        if vm is None:
            return {"exists": False, "running": False, "vm_name": self.vm_name}

        cfg = self.read_vm_config(vm.index)
        info: Dict[str, object] = {
            "exists": True,
            "vm_index": vm.index,
            "vm_name": vm.name,
            "running": vm.is_running,
            "root_mode_config": bool(cfg.get("basicSettings.rootMode", False)),
            "adb_debug_config": cfg.get("basicSettings.adbDebug", 0),
            "mac": cfg.get("propertySettings.macAddress", ""),
            "imsi": cfg.get("propertySettings.phoneIMSI", ""),
            "iccid": cfg.get("propertySettings.phoneSimSerial", ""),
            "phone": cfg.get("propertySettings.phoneNumber", ""),
            "model": cfg.get("propertySettings.phoneModel", ""),
        }
        if not vm.is_running:
            return info

        serial = self.resolve_adb_serial(vm.index)
        # Re-ensure runtime VN props in case VM was booted manually from LDMultiPlayer
        props = self.apply_runtime_vn_environment(vm.index, serial)
        wm_res = self._run_adb(["shell", "wm", "size"], serial=serial, timeout=6.0)
        id_res = self._run_adb(["shell", "id"], serial=serial, timeout=6.0)
        su_res = self._run_adb(["shell", "which su || echo no_su"], serial=serial, timeout=6.0)
        fg_pkg, fg_win = self.get_foreground_window_info(serial=serial)
        installed_tt = self.get_installed_tiktok_package(serial=serial)

        img = self.capture_screenshot_ram(serial=serial)
        analysis = analyze_tiktok_screen(img)

        info.update(
            {
                "serial": serial,
                "wm_size": (wm_res.stdout or "").strip(),
                "shell_id": (id_res.stdout or "").strip(),
                "su_check": (su_res.stdout or "").strip(),
                "props": props,
                "foreground_package": fg_pkg,
                "foreground_window": fg_win,
                "tiktok_installed": installed_tt,
                "screenshot_size": f"{img.width}x{img.height}",
                "screen_state": analysis.state,
                "screen_detail": analysis.detail,
            }
        )
        return info

    def get_foreground_window_info(self, serial: Optional[str] = None) -> Tuple[str, str]:
        """Return `(foreground_package, window_or_activity_name)` in < 80ms via dumpsys window."""
        s = serial or self.resolve_adb_serial()
        res = self._run_adb(["shell", "dumpsys", "window", "windows"], serial=s, timeout=8.0)
        out = res.stdout or ""
        for pat in (
            r"mCurrentFocus=Window\{[^\}]*\s+([A-Za-z0-9._]+)/([^\s\}]+)\}",
            r"mFocusedApp=AppWindowToken\{[^\}]*\s+token=Token\{[^\}]*\s+ActivityRecord\{[^\}]*\s+([A-Za-z0-9._]+)/([^\s\}]+)",
        ):
            m = re.search(pat, out)
            if m:
                return m.group(1), m.group(2)
        return "", ""

    def is_captcha_window_active(self, fg_win: str) -> bool:
        low = (fg_win or "").lower()
        return any(k in low for k in ("captcha", "bdturing", "secverify", "verifyactivity", "turing"))

    def capture_screenshot_ram(self, serial: Optional[str] = None) -> Image.Image:
        """
        Capture Android framebuffer directly in RAM via `adb exec-out screencap -p`.
        Zero temporary files written to `C:` or `/sdcard`. Self-heals transient ADB disconnects.
        """
        s = serial or self.resolve_adb_serial()
        last_err = ""
        for attempt in range(3):
            res = self._run_adb(["exec-out", "screencap", "-p"], serial=s, timeout=12.0, binary=True)
            raw = res.stdout or b""
            if res.returncode == 0 and raw.startswith(b"\x89PNG\r\n\x1a\n"):
                try:
                    img = Image.open(io.BytesIO(raw))
                    img.load()
                    return img.convert("RGB")
                except Exception as exc:
                    last_err = str(exc)
            else:
                last_err = f"rc={res.returncode}, bytes={len(raw)}"
            if attempt == 1:
                # Transient Windows ADB TCP hiccup: re-connect & re-resolve serial
                self._cached_serial = None
                try:
                    s = self.resolve_adb_serial()
                except Exception:
                    pass
                time.sleep(0.85)
            else:
                time.sleep(0.30)
        raise RuntimeError(f"Không chụp được màn hình RAM qua adb exec-out screencap -p ({last_err})")

    def human_tap(
        self,
        cx: int,
        cy: int,
        *,
        serial: str,
        jitter_x: int = 9,
        jitter_y: int = 11,
        screen_size: Tuple[int, int] = (1080, 1920),
    ) -> Tuple[int, int]:
        """Tap with Gaussian human coordinate & micro-press timing jitter."""
        w, h = screen_size
        dx = int(round(random.gauss(0, jitter_x * 0.45)))
        dy = int(round(random.gauss(0, jitter_y * 0.45)))
        dx = max(-jitter_x, min(jitter_x, dx))
        dy = max(-jitter_y, min(jitter_y, dy))
        tx = max(12, min(w - 12, cx + dx))
        ty = max(12, min(h - 12, cy + dy))

        if random.random() < 0.55:
            dur = random.randint(52, 92)
            tx2 = max(12, min(w - 12, tx + random.randint(-1, 1)))
            ty2 = max(12, min(h - 12, ty + random.randint(-1, 1)))
            self._run_adb(
                ["shell", "input", "swipe", str(tx), str(ty), str(tx2), str(ty2), str(dur)],
                serial=serial,
                timeout=8.0,
            )
        else:
            self._run_adb(
                ["shell", "input", "tap", str(tx), str(ty)],
                serial=serial,
                timeout=8.0,
            )
        return tx, ty

    def human_swipe_next_video(
        self,
        *,
        serial: str,
        screen_size: Tuple[int, int] = (1080, 1920),
    ) -> None:
        """Swipe up naturally like a thumb scrolling to the next TikTok Favorites item."""
        w, h = screen_size
        sx = w / 1080.0
        sy = h / 1920.0
        x1 = int(round((535 + random.randint(-55, 55)) * sx))
        y1 = int(round(random.randint(1380, 1500) * sy))
        x2 = int(round((x1 / sx + random.randint(-28, 28)) * sx))
        y2 = int(round(random.randint(360, 475) * sy))
        dur = random.randint(245, 375)
        self._run_adb(
            ["shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(dur)],
            serial=serial,
            timeout=8.0,
        )

    def _interruptible_sleep(
        self,
        seconds: float,
        *,
        stop_event: Optional[threading.Event] = None,
        pause_event: Optional[threading.Event] = None,
    ) -> bool:
        """
        Sleep in 0.15s slices while respecting `stop_event` and `pause_event`
        (when `pause_event.is_set()`, execution pauses until cleared or stopped).
        Returns False if stopped, True otherwise.
        """
        end_t = time.monotonic() + max(0.0, seconds)
        while True:
            if stop_event and stop_event.is_set():
                return False
            while pause_event and pause_event.is_set():
                if stop_event and stop_event.is_set():
                    return False
                time.sleep(0.18)
                # Shift deadline slightly while paused so resume doesn't burst immediately
                end_t = max(end_t, time.monotonic() + 0.4)
            rem = end_t - time.monotonic()
            if rem <= 0:
                return True
            time.sleep(min(0.15, rem))

    # ------------------ Probe 1 Item (`🔍 Gỡ thử 1 bài`) ------------------

    def probe_one(self) -> Dict[str, object]:
        """
        Calibrate & test unfavoriting exactly 1 active item on the current TikTok screen:
        - Captures screen in RAM, verifies TikTok is open and Bookmark is Yellow,
        - Taps once with human jitter, waits ~1.0s, verifies transition to White!
        """
        try:
            serial = self.resolve_adb_serial()
        except Exception as exc:
            msg = f"⚠️ {exc}"
            self.log(msg)
            return {"ok": False, "reason": "ADB_OFFLINE", "message": msg}
        self._ensure_runtime_vn_if_running(serial)
        fg_pkg, fg_win = self.get_foreground_window_info(serial=serial)
        if self.is_captcha_window_active(fg_win):
            msg = f"🛡️ Đang có cửa sổ xác minh Captcha ({fg_win})! Hãy giải Captcha trước."
            self.log(msg)
            return {"ok": False, "reason": "CAPTCHA", "message": msg}

        if fg_pkg and fg_pkg not in TIKTOK_PACKAGES:
            msg = (
                f"⚠️ Ứng dụng đang mở là `{fg_pkg}` (chưa ở trong TikTok). "
                "Hãy mở TikTok → Hồ sơ → Tab Đã lưu (Bookmark) → bấm mở video đầu tiên rồi thử lại!"
            )
            self.log(msg)
            return {"ok": False, "reason": "NOT_IN_TIKTOK", "message": msg}

        img = self.capture_screenshot_ram(serial=serial)
        analysis = analyze_tiktok_screen(img)
        self.log(f"🔍 Chẩn đoán màn hình ({img.width}x{img.height}): [{analysis.state}] {analysis.detail}")

        if analysis.state == "CAPTCHA":
            msg = "🛡️ Phát hiện khung Captcha trên màn hình! Hãy kéo giải Captcha trên LDPlayer trước."
            self.log(msg)
            return {"ok": False, "reason": "CAPTCHA", "message": msg}

        if analysis.state != "VIDEO_YELLOW_BOOKMARK" or analysis.yellow_bookmark is None:
            hint_map = {
                "VIDEO_WHITE_BOOKMARK": "⚪ Bài hiện tại có Bookmark màu TRẮNG (đã gỡ sẵn). Hãy lướt sang bài có Bookmark VÀNG để thử!",
                "VIDEO_UNAVAILABLE": "🚫 Bài hiện tại không khả dụng / đã xóa (không có Bookmark vàng) — hệ thống tự bảo vệ KHÔNG chạm.",
                "GRID_HAS_ITEMS": "📱 Bạn đang ở màn hình lưới Favorites — hãy chạm mở video đầu tiên (hoặc bấm Bắt đầu Dọn Tất Cả để tool tự mở).",
                "GRID_EMPTY": "🎉 Danh sách Favorites đang trống 100% (0 bài còn lại)!",
            }
            msg = hint_map.get(
                analysis.state,
                "⚠️ Chưa thấy nút Bookmark VÀNG trên cột bên phải. Hãy mở 1 video trong mục Đã lưu (Favorites) rồi bấm thử lại!",
            )
            self.log(msg)
            return {"ok": False, "reason": analysis.state, "message": msg}

        bm = analysis.yellow_bookmark
        tx, ty = self.human_tap(bm.cx, bm.cy, serial=serial, screen_size=img.size)
        self.log(f"👆 Đã chạm gỡ Bookmark vàng tại ({tx}, {ty}) [tâm icon=({bm.cx}, {bm.cy})] — chờ kiểm chứng...")
        time.sleep(random.uniform(0.90, 1.15))

        post_img = self.capture_screenshot_ram(serial=serial)
        ok_white, verify_msg = verify_yellow_to_white_transition(post_img, bm, pre_img=img)
        if ok_white:
            msg = f"✅ GỠ THỬ 1 BÀI THÀNH CÔNG! Bookmark đã chuyển VÀNG → TRẮNG ({verify_msg})."
            self.log(msg)
            return {
                "ok": True,
                "tapped": (tx, ty),
                "center": (bm.cx, bm.cy),
                "verify": verify_msg,
                "message": msg,
            }

        msg = (
            f"⚠️ Đã chạm nhưng Bookmark chưa chuyển sang Trắng ({verify_msg}). "
            "Có thể mạng chậm hoặc TikTok báo thao tác nhanh — hãy kiểm tra cửa sổ LDPlayer."
        )
        self.log(msg)
        return {"ok": False, "reason": "VERIFY_FAILED", "verify": verify_msg, "message": msg}

    # ------------------ Favorites Grid Refresh ------------------

    def _refresh_favorites_grid_and_reopen(
        self,
        *,
        serial: str,
        stop_event: Optional[threading.Event] = None,
        pause_event: Optional[threading.Event] = None,
    ) -> str:
        """
        Execute: `Back` -> pull-to-refresh on Favorites 3-column grid -> check if `0` items remain
        -> otherwise tap first video card to reopen fresh Favorites feed.
        Returns:
        - "EMPTY": 0 Favorites remain!
        - "REOPENED": tapped first video card back into Favorites feed
        - "CAPTCHA": Captcha detected
        - "STOPPED": user stopped
        - "FAILED": could not confirm Favorites grid
        """
        self.log("🔄 Làm mới lưới Favorites: bấm Back → kéo làm mới → mở lại bài đầu tiên...")
        self._run_adb(["shell", "input", "keyevent", "4"], serial=serial, timeout=8.0)
        if not self._interruptible_sleep(1.4, stop_event=stop_event, pause_event=pause_event):
            return "STOPPED"

        img = self.capture_screenshot_ram(serial=serial)
        pre_check = analyze_tiktok_screen(img, assume_grid=True)
        if pre_check.state == "CAPTCHA":
            return "CAPTCHA"

        # If a comment/share overlay consumed the first BACK and we are still inside the video player, send 1 more BACK
        if pre_check.state in ("VIDEO_YELLOW_BOOKMARK", "VIDEO_WHITE_BOOKMARK", "VIDEO_UNAVAILABLE"):
            self._run_adb(["shell", "input", "keyevent", "4"], serial=serial, timeout=8.0)
            if not self._interruptible_sleep(1.4, stop_event=stop_event, pause_event=pause_event):
                return "STOPPED"
            img = self.capture_screenshot_ram(serial=serial)

        w, h = img.size
        sx, sy = w / 1080.0, h / 1920.0

        # Pull-to-refresh gesture down the center of the Favorites grid
        px1 = int(round((540 + random.randint(-30, 30)) * sx))
        py1 = int(round(620 * sy))
        px2 = int(round((540 + random.randint(-20, 20)) * sx))
        py2 = int(round(1360 * sy))
        self._run_adb(
            ["shell", "input", "swipe", str(px1), str(py1), str(px2), str(py2), str(random.randint(390, 480))],
            serial=serial,
            timeout=8.0,
        )
        if not self._interruptible_sleep(2.5, stop_event=stop_event, pause_event=pause_event):
            return "STOPPED"

        refreshed_img = self.capture_screenshot_ram(serial=serial)
        grid_analysis = analyze_tiktok_screen(refreshed_img, assume_grid=True)
        if grid_analysis.state == "CAPTCHA":
            return "CAPTCHA"

        # If a tall expanded Profile Bio/Showcase pushed the video grid below view, collapse header gently once
        if grid_analysis.state not in ("GRID_EMPTY", "GRID_HAS_ITEMS"):
            cx_s = int(round(540 * sx))
            self._run_adb(
                [
                    "shell",
                    "input",
                    "swipe",
                    str(cx_s),
                    str(int(round(1380 * sy))),
                    str(cx_s),
                    str(int(round(860 * sy))),
                    "340",
                ],
                serial=serial,
                timeout=8.0,
            )
            if not self._interruptible_sleep(1.2, stop_event=stop_event, pause_event=pause_event):
                return "STOPPED"
            refreshed_img = self.capture_screenshot_ram(serial=serial)
            grid_analysis = analyze_tiktok_screen(refreshed_img, assume_grid=True)
            if grid_analysis.state == "CAPTCHA":
                return "CAPTCHA"

        if grid_analysis.state == "GRID_EMPTY":
            # Double-confirm after 1.4s so a loading flash is never mistaken for 0 items
            if not self._interruptible_sleep(1.4, stop_event=stop_event, pause_event=pause_event):
                return "STOPPED"
            confirm_img = self.capture_screenshot_ram(serial=serial)
            confirm_analysis = analyze_tiktok_screen(confirm_img, assume_grid=True)
            if confirm_analysis.state == "GRID_EMPTY":
                return "EMPTY"
            grid_analysis = confirm_analysis

        if grid_analysis.state == "GRID_HAS_ITEMS" and grid_analysis.first_grid_card:
            cx, cy = grid_analysis.first_grid_card
            tx, ty = self.human_tap(cx, cy, serial=serial, jitter_x=22, jitter_y=28, screen_size=refreshed_img.size)
            self.log(f"📲 Mở lại video đầu tiên trên lưới Favorites tại ({tx}, {ty})...")
            if not self._interruptible_sleep(1.8, stop_event=stop_event, pause_event=pause_event):
                return "STOPPED"
            return "REOPENED"

        self.log(f"⚠️ Chưa nhận diện rõ lưới Favorites sau khi Back ({grid_analysis.state}: {grid_analysis.detail}).")
        return "FAILED"

    # ------------------ Full All-Favorites Cleanup Loop ------------------

    def run_all_favorites_cleanup(
        self,
        *,
        profile_key: str = "adaptive",
        max_items: int = 0,
        stop_event: Optional[threading.Event] = None,
        pause_event: Optional[threading.Event] = None,
        on_progress: Optional[Callable[[UnfavoriteStats, str], None]] = None,
    ) -> UnfavoriteStats:
        """
        Continuously unfavorite ALL items in TikTok Favorites without consulting any local DB:
        - If started on the Favorites 3-column grid, automatically taps the first video card.
        - Verifies Yellow Bookmark -> taps with human jitter -> verifies White transition.
        - Never taps already-white bookmarks or unavailable video placeholders.
        - Swipes up naturally, detects frozen frames / end-of-feed / periodic batch refresh,
          refreshes the Favorites grid (`Back` -> pull-to-refresh -> tap first card) until `0`
          Favorites remain.
        - Pauses protectively if Captcha or rate-limit snap-back/toast occurs.
        """
        profile = SPEED_PROFILES.get(profile_key, SPEED_PROFILES["adaptive"])
        stats = UnfavoriteStats()
        serial = self.resolve_adb_serial()
        self._ensure_runtime_vn_if_running(serial)

        def _emit(status_text: str) -> None:
            if on_progress:
                on_progress(stats, status_text)

        def _trigger_protective_pause(reason_code: str, msg: str) -> bool:
            stats.paused_reason = reason_code
            if pause_event is not None:
                pause_event.set()
            self.log(msg)
            _emit(msg)
            if pause_event is not None:
                # Wait while paused until user resolves Captcha/cooldown and clicks Resume, or clicks Stop
                ok = self._interruptible_sleep(0.5, stop_event=stop_event, pause_event=pause_event)
                if ok:
                    stats.paused_reason = ""
                return ok
            # CLI mode without interactive pause_event: stop protectively so session stays safe
            return False

        self.log(
            f"🚀 Bắt đầu dọn toàn bộ Favorites (chế độ: {profile.label}, "
            f"giới hạn: {'Tất cả đến 0' if max_items <= 0 else max_items})..."
        )
        _emit("Đang kiểm tra màn hình TikTok...")

        items_since_grid_refresh = 0
        consecutive_no_yellow = 0
        consecutive_frozen_swipes = 0
        consecutive_rate_limit_snaps = 0
        consecutive_empty_refresh_cycles = 0
        unfavorited_in_current_cycle = 0

        while True:
            if stop_event and stop_event.is_set():
                stats.stopped_by_user = True
                self.log("⏹️ Đã dừng theo yêu cầu người dùng.")
                _emit("Đã dừng an toàn.")
                return stats

            if pause_event and pause_event.is_set():
                if not self._interruptible_sleep(0.2, stop_event=stop_event, pause_event=pause_event):
                    stats.stopped_by_user = True
                    return stats

            if max_items > 0 and stats.unfavorited >= max_items:
                self.log(f"✅ Đã đạt số lượng giới hạn đặt trước ({stats.unfavorited}/{max_items} bài).")
                _emit(f"Hoàn tất {stats.unfavorited}/{max_items} bài.")
                return stats

            # Check foreground package & window (< 80ms)
            fg_pkg, fg_win = self.get_foreground_window_info(serial=serial)
            if self.is_captcha_window_active(fg_win):
                if not _trigger_protective_pause(
                    "CAPTCHA",
                    f"🛡️ TẠM DỪNG BẢO VỆ: Phát hiện cửa sổ xác minh Captcha ({fg_win})! "
                    "Hãy giải Captcha trên LDPlayer rồi bấm [▶️ Tiếp tục].",
                ):
                    return stats
                continue

            if fg_pkg and fg_pkg not in TIKTOK_PACKAGES:
                if not _trigger_protective_pause(
                    "NOT_IN_TIKTOK",
                    f"🛡️ TẠM DỪNG BẢO VỆ: Màn hình hiện tại đang ở `{fg_pkg}` (ngoài ứng dụng TikTok). "
                    "Hãy mở lại màn hình video Favorites của TikTok rồi bấm [▶️ Tiếp tục].",
                ):
                    return stats
                continue

            img = self.capture_screenshot_ram(serial=serial)
            analysis = analyze_tiktok_screen(img)

            # 1. Captcha modal check
            if analysis.state == "CAPTCHA":
                if not _trigger_protective_pause(
                    "CAPTCHA",
                    "🛡️ TẠM DỪNG BẢO VỆ: Phát hiện khung xác minh Captcha trên màn hình! "
                    "Hãy kéo giải Captcha trên cửa sổ LDPlayer rồi bấm [▶️ Tiếp tục].",
                ):
                    return stats
                continue

            # 2. If user started directly on the Profile Favorites Grid, handle Empty or Open Card #1
            if analysis.state == "GRID_EMPTY":
                stats.finished_all_zero = True
                self.log("🎉 Đã xác nhận danh sách Favorites TRỐNG 100% (0 bài còn lại)!")
                _emit("🎉 Hoàn tất: 0 Favorites còn lại!")
                return stats

            if analysis.state == "GRID_HAS_ITEMS" and analysis.first_grid_card:
                cx, cy = analysis.first_grid_card
                tx, ty = self.human_tap(cx, cy, serial=serial, jitter_x=20, jitter_y=26, screen_size=img.size)
                self.log(f"📲 Đang ở lưới Favorites — tự động mở thẻ video đầu tiên tại ({tx}, {ty})...")
                if not self._interruptible_sleep(1.8, stop_event=stop_event, pause_event=pause_event):
                    stats.stopped_by_user = True
                    return stats
                continue

            # 3. Active Yellow Bookmark found -> Tap with jitter & verify Yellow -> White
            tapped_this_turn = False
            curr_now_white = False

            if analysis.state == "VIDEO_YELLOW_BOOKMARK" and analysis.yellow_bookmark is not None:
                bm = analysis.yellow_bookmark
                tx, ty = self.human_tap(bm.cx, bm.cy, serial=serial, screen_size=img.size)
                if not self._interruptible_sleep(
                    random.uniform(0.88, 1.15), stop_event=stop_event, pause_event=pause_event
                ):
                    stats.stopped_by_user = True
                    return stats

                post_img = self.capture_screenshot_ram(serial=serial)
                ok_white, verify_msg = verify_yellow_to_white_transition(post_img, bm, pre_img=img)

                # One gentle retry if first tap missed due to UI frame hitch (unless Captcha)
                if not ok_white and verify_msg != "CAPTCHA":
                    self.log(f"↻ Thử chạm lại lần 2 trên bài hiện tại ({verify_msg})...")
                    if not self._interruptible_sleep(1.1, stop_event=stop_event, pause_event=pause_event):
                        stats.stopped_by_user = True
                        return stats
                    retry_img = self.capture_screenshot_ram(serial=serial)
                    retry_an = analyze_tiktok_screen(retry_img)
                    if retry_an.state == "CAPTCHA":
                        verify_msg = "CAPTCHA"
                    elif retry_an.state == "VIDEO_WHITE_BOOKMARK":
                        ok_white = True
                        verify_msg = "OK_WHITE_ON_RECHECK"
                        post_img = retry_img
                    elif retry_an.state == "VIDEO_YELLOW_BOOKMARK" and retry_an.yellow_bookmark:
                        bm2 = retry_an.yellow_bookmark
                        tx, ty = self.human_tap(bm2.cx, bm2.cy, serial=serial, screen_size=retry_img.size)
                        if not self._interruptible_sleep(1.15, stop_event=stop_event, pause_event=pause_event):
                            stats.stopped_by_user = True
                            return stats
                        post_img = self.capture_screenshot_ram(serial=serial)
                        ok_white, verify_msg = verify_yellow_to_white_transition(
                            post_img, bm2, pre_img=retry_img
                        )

                if verify_msg == "CAPTCHA":
                    if not _trigger_protective_pause(
                        "CAPTCHA",
                        "🛡️ TẠM DỪNG BẢO VỆ: Xuất hiện Captcha ngay sau thao tác! "
                        "Hãy giải Captcha trên LDPlayer rồi bấm [▶️ Tiếp tục].",
                    ):
                        return stats
                    continue

                if ok_white:
                    stats.unfavorited += 1
                    items_since_grid_refresh += 1
                    unfavorited_in_current_cycle += 1
                    consecutive_no_yellow = 0
                    consecutive_rate_limit_snaps = 0
                    consecutive_empty_refresh_cycles = 0
                    tapped_this_turn = True
                    curr_now_white = True
                    img = post_img
                    self.log(
                        f"✅ [#{stats.unfavorited}] Đã gỡ Favorites tại ({tx}, {ty}) — xác nhận VÀNG → TRẮNG."
                    )
                    _emit(f"Đã gỡ #{stats.unfavorited} bài")
                else:
                    if verify_msg.startswith("STILL_YELLOW"):
                        consecutive_rate_limit_snaps += 1
                    else:
                        consecutive_no_yellow += 1
                    if consecutive_rate_limit_snaps >= 2:
                        if not _trigger_protective_pause(
                            "RATE_LIMIT",
                            "🛡️ TẠM DỪNG BẢO VỆ: Nút Bookmark giữ nguyên màu Vàng sau 2 bài liên tiếp "
                            "(nghi ngờ TikTok báo thao tác nhanh / giới hạn tần suất). "
                            "Hãy chờ vài phút rồi bấm [▶️ Tiếp tục].",
                        ):
                            return stats
                        consecutive_rate_limit_snaps = 0
                        continue
                    self.log(
                        f"⚠️ Bookmark chưa chuyển Trắng ({verify_msg}) — tạm lướt sang bài kế để kiểm tra."
                    )

            elif analysis.state == "VIDEO_WHITE_BOOKMARK":
                stats.skipped_white += 1
                consecutive_no_yellow += 1
                curr_now_white = True
                self.log(f"⏭️ Bỏ qua bài đã trắng sẵn ({analysis.detail}).")

            elif analysis.state == "VIDEO_UNAVAILABLE":
                stats.skipped_unavailable += 1
                consecutive_no_yellow += 1
                self.log("⏭️ Bỏ qua video không khả dụng / đã ẩn (tuyệt đối không chạm).")

            else:
                consecutive_no_yellow += 1
                self.log(f"ℹ️ {analysis.detail}")
                if consecutive_no_yellow >= 4:
                    if not _trigger_protective_pause(
                        "UNKNOWN_SCREEN",
                        "🛡️ TẠM DỪNG BẢO VỆ: 4 nhịp liên tiếp không thấy giao diện video Favorites. "
                        "Hãy kiểm tra cửa sổ LDPlayer (đảm bảo đang mở video trong tab Đã lưu) rồi bấm [▶️ Tiếp tục].",
                    ):
                        return stats
                    consecutive_no_yellow = 0
                    continue

            # Stop early if we just hit max_items
            if max_items > 0 and stats.unfavorited >= max_items:
                self.log(f"✅ Đã đạt số lượng giới hạn đặt trước ({stats.unfavorited}/{max_items} bài).")
                _emit(f"Hoàn tất {stats.unfavorited}/{max_items} bài.")
                return stats

            # 4. Periodic Batch Break (e.g., 45s break every 50 unfavorited items on `adaptive`)
            if (
                tapped_this_turn
                and profile.batch_break_every > 0
                and (stats.unfavorited % profile.batch_break_every == 0)
            ):
                brk = profile.batch_break_sec + random.uniform(-3.0, 5.0)
                self.log(
                    f"☕ Nghỉ giải lao chống quét {brk:.1f}s sau mốc {stats.unfavorited} bài..."
                )
                _emit(f"☕ Đang nghỉ chống quét {int(brk)}s (mốc {stats.unfavorited} bài)...")
                if not self._interruptible_sleep(brk, stop_event=stop_event, pause_event=pause_event):
                    stats.stopped_by_user = True
                    return stats

            # 5. Periodic Grid Refresh after every 35 unfavorited items so feed stays compact & fresh
            need_grid_refresh = items_since_grid_refresh >= 35 or consecutive_no_yellow >= 5

            if not need_grid_refresh:
                # Pace delay before swiping to next item (full profile delay when tapped, shorter when skipping white)
                if tapped_this_turn:
                    # Subtract ~1s already spent on post-tap verification so total cycle matches profile target
                    wait_s = max(1.2, random.uniform(profile.min_delay_sec, profile.max_delay_sec) - 1.05)
                else:
                    wait_s = random.uniform(1.4, 2.3)

                _emit(f"Chờ nhịp tự nhiên {wait_s:.1f}s rồi lướt bài kế...")
                if not self._interruptible_sleep(wait_s, stop_event=stop_event, pause_event=pause_event):
                    stats.stopped_by_user = True
                    return stats

                prev_sigs = compute_feed_signatures(img)
                self.human_swipe_next_video(serial=serial, screen_size=img.size)
                stats.swipes += 1
                if not self._interruptible_sleep(
                    random.uniform(1.05, 1.40), stop_event=stop_event, pause_event=pause_event
                ):
                    stats.stopped_by_user = True
                    return stats

                after_swipe_img = self.capture_screenshot_ram(serial=serial)
                after_an = analyze_tiktok_screen(after_swipe_img)
                if after_an.state == "CAPTCHA":
                    if not _trigger_protective_pause(
                        "CAPTCHA",
                        "🛡️ TẠM DỪNG BẢO VỆ: Phát hiện Captcha sau khi lướt! "
                        "Hãy giải Captcha trên LDPlayer rồi bấm [▶️ Tiếp tục].",
                    ):
                        return stats
                    continue

                curr_sigs = compute_feed_signatures(after_swipe_img)
                same_frame, same_detail = is_same_feed_item(
                    prev_sigs,
                    curr_sigs,
                    curr_bookmark_is_white=(after_an.state == "VIDEO_WHITE_BOOKMARK"),
                )
                if same_frame:
                    consecutive_frozen_swipes += 1
                    self.log(f"📌 {same_detail} (lần {consecutive_frozen_swipes})")
                    if (
                        consecutive_frozen_swipes >= 2
                        or curr_now_white
                        or analysis.state in ("VIDEO_WHITE_BOOKMARK", "VIDEO_UNAVAILABLE")
                    ):
                        need_grid_refresh = True
                else:
                    consecutive_frozen_swipes = 0

            # 6. Execute Favorites Grid Refresh when needed
            if need_grid_refresh:
                stats.grid_refreshes += 1
                _emit(f"🔄 Làm mới lưới Favorites (lần #{stats.grid_refreshes})...")
                ref_status = self._refresh_favorites_grid_and_reopen(
                    serial=serial,
                    stop_event=stop_event,
                    pause_event=pause_event,
                )
                items_since_grid_refresh = 0
                consecutive_frozen_swipes = 0
                consecutive_no_yellow = 0

                if ref_status == "STOPPED":
                    stats.stopped_by_user = True
                    return stats
                if ref_status == "CAPTCHA":
                    if not _trigger_protective_pause(
                        "CAPTCHA",
                        "🛡️ TẠM DỪNG BẢO VỆ: Phát hiện Captcha khi làm mới lưới Favorites! "
                        "Hãy giải Captcha rồi bấm [▶️ Tiếp tục].",
                    ):
                        return stats
                    continue
                if ref_status == "EMPTY":
                    stats.finished_all_zero = True
                    self.log(
                        f"🎉 HOÀN TẤT 100%! Đã dọn sạch toàn bộ Favorites — lưới còn 0 bài "
                        f"(tổng đã gỡ phiên này: {stats.unfavorited} bài)."
                    )
                    _emit(f"🎉 Đã dọn sạch 100% (0 bài còn lại | Đã gỡ: {stats.unfavorited})!")
                    return stats
                if ref_status == "FAILED":
                    if not _trigger_protective_pause(
                        "GRID_REFRESH_NEEDS_CHECK",
                        "🛡️ TẠM DỪNG BẢO VỆ: Không tìm thấy lưới Favorites sau khi bấm Back. "
                        "Hãy mở lại tab Đã lưu (Bookmark) trên Hồ sơ TikTok rồi bấm [▶️ Tiếp tục].",
                    ):
                        return stats
                    continue

                # Guard against infinite refresh cycles if only dead/unavailable videos remain
                if unfavorited_in_current_cycle == 0:
                    consecutive_empty_refresh_cycles += 1
                    if consecutive_empty_refresh_cycles >= 2:
                        self.log(
                            "ℹ️ Đã làm mới lưới 2 vòng liên tiếp không còn bài nào có Bookmark vàng "
                            "(các bài còn lại đều đã gỡ hoặc video gốc không khả dụng). Dừng an toàn!"
                        )
                        _emit("Hoàn tất: không còn bài có Bookmark vàng.")
                        return stats
                else:
                    consecutive_empty_refresh_cycles = 0
                unfavorited_in_current_cycle = 0
