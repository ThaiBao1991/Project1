"""Hybrid Quota Bridge V2: Flow Pack + Ingredients, Browser Bridge, Gemini/Cloudflare, and 0-Key AI Waterfall."""

from __future__ import annotations

import base64
import json
import os
import re
import time
import warnings
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFilter, ImageFont
from mywork_shared import MediaWaterfall

from making_movie.ai_media_clients import ZeroKeyMediaClient, estimate_local_depth_map
from making_movie.models import (
    VISUAL_DNA_KEYS,
    CharacterProfile,
    EpisodePlan,
    LocationEpoch,
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    SceneTier,
    ShotSpec,
    StoryMemory,
    WorldBible,
    atomic_write_json,
    episode_dir,
    get_resolution_dims,
    project_dir,
    utc_now_iso,
)
from making_movie.presets import BUILTIN_PRESETS, get_preset
from making_movie.secrets_store import SecretsConfig, resolve_runtime_secrets
from making_movie.video_motion_router import GenerativeMotionUnavailableError
from making_movie.visual_qa_gate import (
    check_image_quality,
    check_non_rigid_video_motion,
    check_video_segment_quality,
)


_VIDEO_EXTS = (".mp4", ".mov", ".mkv")
_IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")
_ALL_EXTS = _VIDEO_EXTS + _IMAGE_EXTS

DEFAULT_WARDROBE_CAP_BYTES = 50 * 1024 * 1024
DEFAULT_LOCATION_EPOCH_CAP_BYTES = 30 * 1024 * 1024


def _safe_asset_token(raw: str, default: str = "default") -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9._-]+", "_", str(raw or "").strip()).strip("._")
    return cleaned or default


def _evict_lru_dir(
    folder: Path,
    pattern: str,
    max_bytes: int,
    *,
    protected: set[Path] | None = None,
) -> list[Path]:
    if not folder.is_dir():
        return []
    prot_resolved = {p.resolve() for p in (protected or set())}
    entries: list[tuple[int, str, Path, int]] = []
    total_size = 0
    for item in folder.glob(pattern):
        if not item.is_file():
            continue
        try:
            st = item.stat()
        except OSError:
            continue
        total_size += int(st.st_size)
        entries.append((int(st.st_mtime_ns), item.name, item, int(st.st_size)))

    if total_size <= max_bytes:
        return []

    entries.sort(key=lambda t: (t[0], t[1]))
    evicted: list[Path] = []
    for _mtime, _name, path_obj, size in entries:
        if total_size <= max_bytes:
            break
        try:
            if path_obj.resolve() in prot_resolved:
                continue
            path_obj.unlink(missing_ok=True)
            sidecar_json = path_obj.with_suffix(".json")
            if sidecar_json.is_file():
                sidecar_json.unlink(missing_ok=True)
            total_size -= size
            evicted.append(path_obj)
        except OSError:
            continue
    return evicted


def _save_compact_png(img: Image.Image, target: Path, *, max_target_bytes: int = 320 * 1024) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target.with_name(f".{target.name}.{os.getpid()}.tmp.png")
    try:
        rgb = img.convert("RGB")
        rgb.save(tmp_path, format="PNG", compress_level=6)
        if tmp_path.stat().st_size > max_target_bytes:
            for colors_cap in (256, 32):
                quant = rgb.quantize(colors=colors_cap, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
                quant.save(tmp_path, format="PNG", compress_level=6)
                if tmp_path.stat().st_size <= max_target_bytes:
                    break
        if tmp_path.stat().st_size > max_target_bytes:
            smoothed = rgb.filter(ImageFilter.BoxBlur(1))
            for colors_cap in (48, 16):
                quant = smoothed.quantize(colors=colors_cap, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
                quant.save(tmp_path, format="PNG", compress_level=6)
                if tmp_path.stat().st_size <= max_target_bytes:
                    break
        if tmp_path.stat().st_size > max_target_bytes:
            orig_w, orig_h = rgb.size
            for scale_num, colors_cap in ((3, 64), (2, 48), (1, 32)):
                sw = max(160, (orig_w * scale_num) // 4) if scale_num > 1 else max(160, orig_w // 3)
                sh = max(90, (orig_h * scale_num) // 4) if scale_num > 1 else max(90, orig_h // 3)
                sub = rgb.resize((sw, sh), Image.Resampling.BILINEAR)
                q_sub = sub.quantize(colors=colors_cap, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
                q_sub.save(tmp_path, format="PNG", compress_level=6)
                if tmp_path.stat().st_size <= max_target_bytes:
                    break
        os.replace(tmp_path, target)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
    return target


def _save_compact_webp(img: Image.Image, target: Path, *, max_target_bytes: int = 350 * 1024) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target.with_name(f".{target.name}.{os.getpid()}.tmp.webp")
    try:
        rgb = img.convert("RGB")
        for quality in (88, 76, 64, 52, 40):
            rgb.save(tmp_path, format="WEBP", quality=quality, method=6)
            if tmp_path.stat().st_size <= max_target_bytes:
                break
        os.replace(tmp_path, target)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
    return target


class WardrobeAssetLibrary:
    """LRU-bounded (<= 50 MB) Identity + Wardrobe + Age + PhysicalState passport PNG library."""

    def __init__(
        self,
        project_root: Path | str | ProjectConfig,
        *,
        max_bytes: int = DEFAULT_WARDROBE_CAP_BYTES,
    ) -> None:
        self.project_root = (
            project_dir(project_root)
            if isinstance(project_root, ProjectConfig)
            else Path(project_root)
        )
        self.wardrobes_dir = self.project_root / "characters" / "wardrobes"
        self.max_bytes = max(1, int(max_bytes))

    def passport_path(
        self,
        char_id: str,
        age_stage: str = "young",
        wardrobe_state_id: str = "default",
        physical_state_sig: str = "intact",
    ) -> Path:
        cid = _safe_asset_token(char_id, "char")
        age = _safe_asset_token(age_stage, "young")
        ward = _safe_asset_token(wardrobe_state_id, "default")
        phys = _safe_asset_token(physical_state_sig, "intact")
        return self.wardrobes_dir / f"{cid}__{age}__{ward}__{phys}_passport.png"

    def evict_lru(self, *, protected: set[Path] | None = None) -> list[Path]:
        return _evict_lru_dir(
            self.wardrobes_dir,
            "*.png",
            self.max_bytes,
            protected=protected,
        )

    def _render_passport_image(
        self,
        profile: CharacterProfile,
        *,
        age_stage: str,
        wardrobe_state_id: str,
        physical_state_sig: str,
        visual_age_delta: str = "",
        injury_overrides: list[str] | tuple[str, ...] | None = None,
    ) -> Image.Image:
        """Render a 100% zero-UI-text visual reference sheet (prevents Veo wall-text hallucination)."""
        _ = (visual_age_delta, injury_overrides)
        w, h = 1280, 720
        img = Image.new("RGB", (w, h), (24, 26, 34))
        draw = ImageDraw.Draw(img)
        accent = _hex_to_rgb(profile.accent_color_hex)

        src_portrait = None
        for cand_str in (
            getattr(profile, "identity_portrait_path", ""),
            getattr(profile, "portrait_path", ""),
        ):
            if cand_str and Path(cand_str).is_file():
                src_portrait = Path(cand_str)
                break

        # Left panel: Clean full head-and-shoulders reference crop (zero text/labels)
        lx0, ly0, lw, lh = 24, 20, 608, 680
        draw.rounded_rectangle(
            [lx0, ly0, lx0 + lw, ly0 + lh],
            radius=10,
            fill=(32, 35, 46),
            outline=(58, 62, 78),
            width=2,
        )
        thumb_main = _cover_crop_thumbnail(src_portrait, lw - 16, lh - 16) if src_portrait else None
        if thumb_main is not None:
            img.paste(thumb_main, (lx0 + 8, ly0 + 8))
        else:
            # Deterministic text-free visual silhouette & lighting block when offline/no portrait
            seed_hash = sum(ord(ch) for ch in f"{profile.char_id}:{age_stage}:{wardrobe_state_id}:{physical_state_sig}")
            tone_a = (
                42 + (seed_hash % 36),
                44 + ((seed_hash // 3) % 32),
                54 + ((seed_hash // 7) % 36),
            )
            draw.rectangle([lx0 + 8, ly0 + 8, lx0 + lw - 8, ly0 + lh - 8], fill=tone_a)
            cx, cy = lx0 + lw // 2, ly0 + 230
            draw.ellipse([cx - 86, cy - 102, cx + 86, cy + 102], fill=(74, 78, 96))
            draw.rounded_rectangle([cx - 170, cy + 114, cx + 170, ly0 + lh - 24], radius=48, fill=accent)

        # Right-top panel: Closer facial identity detail crop (zero text)
        rx0, ry0, rw, rh_top = 652, 20, 604, 468
        draw.rounded_rectangle(
            [rx0, ry0, rx0 + rw, ry0 + rh_top],
            radius=10,
            fill=(30, 33, 44),
            outline=(58, 62, 78),
            width=2,
        )
        if src_portrait is not None:
            try:
                with Image.open(src_portrait) as im_face:
                    rgb_f = im_face.convert("RGB")
                    fw, fh = rgb_f.size
                    crop_w = max(32, int(fw * 0.72))
                    crop_h = max(32, int(fh * 0.56))
                    fx0 = max(0, (fw - crop_w) // 2)
                    fy0 = max(0, int(fh * 0.06))
                    face_crop = rgb_f.crop((fx0, fy0, min(fw, fx0 + crop_w), min(fh, fy0 + crop_h)))
                    face_resized = face_crop.resize((rw - 16, rh_top - 16), Image.Resampling.LANCZOS)
                    img.paste(face_resized, (rx0 + 8, ry0 + 8))
            except Exception:
                if thumb_main is not None:
                    img.paste(
                        thumb_main.resize((rw - 16, rh_top - 16), Image.Resampling.LANCZOS),
                        (rx0 + 8, ry0 + 8),
                    )

        # Right-bottom panel: Pure color-harmony & wardrobe fabric swatches (zero text!)
        sy0, sh_bot = 504, 196
        draw.rounded_rectangle(
            [rx0, sy0, rx0 + rw, sy0 + sh_bot],
            radius=10,
            fill=(28, 31, 42),
            outline=(58, 62, 78),
            width=2,
        )
        w_hash = sum((i + 1) * ord(c) for i, c in enumerate(f"{wardrobe_state_id}:{age_stage}:{physical_state_sig}"))
        swatches = [
            accent,
            (
                max(20, min(230, accent[0] // 2 + (w_hash % 45))),
                max(20, min(230, accent[1] // 2 + ((w_hash // 5) % 45))),
                max(20, min(230, accent[2] // 2 + ((w_hash // 11) % 45))),
            ),
            (92 + (w_hash % 35), 72 + ((w_hash // 7) % 28), 56 + ((w_hash // 13) % 24)),
            (54, 58, 68),
        ]
        pad = 14
        sw_w = (rw - pad * (len(swatches) + 1)) // len(swatches)
        for idx, col in enumerate(swatches):
            bx0 = rx0 + pad + idx * (sw_w + pad)
            draw.rounded_rectangle(
                [bx0, sy0 + 16, bx0 + sw_w, sy0 + sh_bot - 16],
                radius=8,
                fill=col,
            )
        return img

    def _build_passport_metadata(
        self,
        profile: CharacterProfile,
        *,
        age_stage: str,
        wardrobe_state_id: str,
        physical_state_sig: str,
        visual_age_delta: str = "",
        injury_overrides: list[str] | tuple[str, ...] | None = None,
    ) -> dict[str, Any]:
        return {
            "char_id": profile.char_id,
            "name": profile.name,
            "voice_role": profile.voice_role,
            "seed": int(profile.seed),
            "age_stage": age_stage,
            "wardrobe_state_id": wardrobe_state_id,
            "physical_state_sig": physical_state_sig,
            "identity_anchor_en": profile.identity_anchor_prompt() or profile.appearance_locked,
            "wardrobe_prompt_en": profile.resolve_wardrobe_prompt(wardrobe_state_id),
            "visual_age_delta_en": visual_age_delta,
            "injury_overrides_en": [str(x).strip() for x in (injury_overrides or []) if str(x).strip()],
            "zero_ui_text_overlay": True,
            "updated_at": utc_now_iso(),
        }

    def get_or_build_passport(
        self,
        profile: CharacterProfile,
        *,
        age_stage: str = "young",
        wardrobe_state_id: str = "",
        physical_state_sig: str = "intact",
        reuse_count: int = 0,
        persist: bool = False,
        visual_age_delta: str = "",
        injury_overrides: list[str] | tuple[str, ...] | None = None,
    ) -> Path | None:
        eff_wardrobe = str(wardrobe_state_id or getattr(profile, "wardrobe_state_id", "default") or "default").strip() or "default"
        eff_age = str(age_stage or "young").strip() or "young"
        eff_phys = str(physical_state_sig or "intact").strip() or "intact"
        target = self.passport_path(profile.char_id, eff_age, eff_wardrobe, eff_phys)

        if target.is_file() and target.stat().st_size > 0:
            try:
                os.utime(target, None)
            except OSError:
                pass
            self.evict_lru(protected={target.resolve()})
            return target

        if not persist and int(reuse_count) < 3:
            return None

        img = self._render_passport_image(
            profile,
            age_stage=eff_age,
            wardrobe_state_id=eff_wardrobe,
            physical_state_sig=eff_phys,
            visual_age_delta=visual_age_delta,
            injury_overrides=injury_overrides,
        )
        _save_compact_png(img, target, max_target_bytes=min(300 * 1024, self.max_bytes))
        try:
            meta = self._build_passport_metadata(
                profile,
                age_stage=eff_age,
                wardrobe_state_id=eff_wardrobe,
                physical_state_sig=eff_phys,
                visual_age_delta=visual_age_delta,
                injury_overrides=injury_overrides,
            )
            atomic_write_json(target.with_suffix(".json"), meta)
        except Exception:
            pass
        self.evict_lru(protected={target.resolve()})
        return target


class LocationEpochLibrary:
    """Milestone-bounded LRU (<= 30 MB) recurring-hub LocationEpoch keyframe library."""

    def __init__(
        self,
        project_root: Path | str | ProjectConfig,
        *,
        max_bytes: int = DEFAULT_LOCATION_EPOCH_CAP_BYTES,
    ) -> None:
        self.project_root = (
            project_dir(project_root)
            if isinstance(project_root, ProjectConfig)
            else Path(project_root)
        )
        self.epochs_dir = self.project_root / "locations" / "epochs"
        self.max_bytes = max(1, int(max_bytes))

    def epoch_path(
        self,
        location_base_id: str,
        epoch_id: str,
        sub_zone_id: str = "",
    ) -> Path:
        loc = _safe_asset_token(location_base_id, "loc")
        ep = _safe_asset_token(epoch_id, "epoch_00")
        sz = _safe_asset_token(sub_zone_id, "") if str(sub_zone_id or "").strip() else ""
        if sz:
            return self.epochs_dir / f"{loc}__{ep}__{sz}.webp"
        return self.epochs_dir / f"{loc}__{ep}.webp"

    def evict_lru(self, *, protected: set[Path] | None = None) -> list[Path]:
        return _evict_lru_dir(
            self.epochs_dir,
            "*.webp",
            self.max_bytes,
            protected=protected,
        )

    def register_epoch_anchor(
        self,
        location_base_id: str,
        epoch_id: str,
        source_image: Path | str,
        *,
        sub_zone_id: str = "",
        max_file_bytes: int = 350 * 1024,
    ) -> Path | None:
        src = Path(source_image)
        if not src.is_file() or src.stat().st_size <= 0:
            return None
        target = self.epoch_path(location_base_id, epoch_id, sub_zone_id=sub_zone_id)
        try:
            with Image.open(src) as im:
                rgb = im.convert("RGB")
                if rgb.size[0] > 1280 or rgb.size[1] > 720:
                    rgb.thumbnail((1280, 720), Image.Resampling.LANCZOS)
                _save_compact_webp(rgb, target, max_target_bytes=min(max_file_bytes, self.max_bytes))
        except Exception:
            return None
        self.evict_lru(protected={target.resolve()})
        return target

    def get_epoch_anchor(
        self,
        location_base_id: str,
        epoch_id: str,
        *,
        sub_zone_id: str = "",
        epoch: LocationEpoch | None = None,
        reuse_count: int = 0,
        persist: bool = False,
        source_image: Path | str | None = None,
    ) -> Path | None:
        if not str(location_base_id or "").strip() or not str(epoch_id or "").strip():
            return None
        target = self.epoch_path(location_base_id, epoch_id, sub_zone_id=sub_zone_id)
        if target.is_file() and target.stat().st_size > 0:
            try:
                os.utime(target, None)
            except OSError:
                pass
            self.evict_lru(protected={target.resolve()})
            return target
        if sub_zone_id:
            fallback_base = self.epoch_path(location_base_id, epoch_id, sub_zone_id="")
            if fallback_base.is_file() and fallback_base.stat().st_size > 0 and source_image is None:
                try:
                    os.utime(fallback_base, None)
                except OSError:
                    pass
                self.evict_lru(protected={fallback_base.resolve()})
                return fallback_base

        src_cand: Path | None = None
        if source_image is not None and str(source_image).strip():
            p = Path(source_image)
            if p.is_file() and p.stat().st_size > 0:
                src_cand = p
        elif epoch is not None and str(getattr(epoch, "anchor_image_path", "") or "").strip():
            p = Path(str(epoch.anchor_image_path))
            if p.is_file() and p.stat().st_size > 0:
                src_cand = p

        if src_cand is not None:
            if persist or int(reuse_count) >= 3:
                return self.register_epoch_anchor(
                    location_base_id, epoch_id, src_cand, sub_zone_id=sub_zone_id
                )
            if epoch is not None and str(getattr(epoch, "anchor_image_path", "") or "").strip():
                return src_cand
        return None


def _pack_passport_grid(passports: list[Path], out_png: Path) -> Path:
    if len(passports) == 1:
        return passports[0]
    w, h = 1280, 720
    canvas = Image.new("RGB", (w, h), (18, 20, 30))
    cell_w = w // 2
    for idx, p in enumerate(passports[:2]):
        thumb = _cover_crop_thumbnail(p, cell_w - 8, h - 8)
        if thumb is not None:
            canvas.paste(thumb, (idx * cell_w + 4, 4))
    _save_compact_png(canvas, out_png, max_target_bytes=320 * 1024)
    return out_png


def resolve_shot_ingredients(
    shot: ShotSpec,
    scene: SceneSpec | None,
    config: ProjectConfig,
    bible: WorldBible,
    *,
    memory: StoryMemory | None = None,
    prev_last_frame: Path | None = None,
    max_slots: int = 3,
) -> list[Path]:
    """Resolve up to 3 Flow ingredient anchors: Slot1 prev_last_frame, Slot2 Passport Grid, Slot3 LocationEpoch."""
    cap = max(1, min(3, int(max_slots or 3)))
    proj_root = project_dir(config)
    wardrobe_lib = WardrobeAssetLibrary(proj_root)
    loc_lib = LocationEpochLibrary(proj_root)

    slots: list[Path] = []
    seen: set[Path] = set()

    def _add_slot(cand: Path | None) -> None:
        if cand is None or len(slots) >= cap:
            return
        try:
            p = Path(cand)
            if not p.is_file() or p.stat().st_size <= 0:
                return
            rp = p.resolve()
            if rp in seen:
                return
            seen.add(rp)
            slots.append(p)
        except OSError:
            return

    # Slot 1: prev_last_frame if chained & not scene_cut_reset
    if (
        bool(getattr(shot, "chain_from_prev_last_frame", False))
        and not bool(getattr(shot, "scene_cut_reset", False))
        and prev_last_frame is not None
    ):
        _add_slot(Path(prev_last_frame))

    # Resolve effective tick for AgeTimeline & InjuryRecord
    if scene is not None and getattr(scene, "flashback_target_tick", None) is not None:
        effective_tick = int(scene.flashback_target_tick)  # type: ignore[arg-type]
    elif scene is not None:
        effective_tick = int(getattr(scene, "timeline_tick", 0) or 0)
    else:
        effective_tick = 0

    # Slot 2: Identity + Wardrobe Passport Grid (up to 2 foreground characters)
    char_ids = list(getattr(shot, "characters_present", None) or (scene.characters_present if scene else []) or [])
    overrides = getattr(shot, "character_wardrobe_overrides", None) or {}
    passports: list[Path] = []
    for cid in char_ids:
        prof = bible.characters.get(cid)
        if prof is None or _is_voice_only_character(prof):
            continue
        age_stage = "young"
        visual_age_delta = ""
        tl = (getattr(bible, "age_timelines", None) or {}).get(cid)
        if tl is not None:
            ms = tl.resolve_at_tick(effective_tick)
            if ms is not None:
                age_stage = str(ms.age_stage or "young")
                visual_age_delta = str(ms.visual_age_delta_en or "")

        active_injuries = []
        if memory is not None:
            for rec in (getattr(memory, "physical_states", None) or {}).get(cid, []):
                if rec.is_active_at(effective_tick) and str(rec.condition or "intact") != "intact":
                    active_injuries.append(rec)
        if active_injuries:
            phys_sig = "_".join(
                f"{_safe_asset_token(r.limb_or_region)}_{_safe_asset_token(r.condition)}"
                for r in active_injuries[:3]
            )
            inj_overrides = [r.visual_prompt_override_en for r in active_injuries if r.visual_prompt_override_en]
        else:
            phys_sig = "intact"
            inj_overrides = []

        default_wardrobe = str(getattr(prof, "wardrobe_state_id", "default") or "default").strip() or "default"
        override_wardrobe = str(overrides.get(cid) or "").strip()
        wardrobe_id = override_wardrobe or default_wardrobe
        is_one_off_override = bool(override_wardrobe and override_wardrobe != default_wardrobe)
        has_portrait = bool(
            (getattr(prof, "identity_portrait_path", "") and Path(prof.identity_portrait_path).is_file())
            or (getattr(prof, "portrait_path", "") and Path(prof.portrait_path).is_file())
        )
        passport = wardrobe_lib.get_or_build_passport(
            prof,
            age_stage=age_stage,
            wardrobe_state_id=wardrobe_id,
            physical_state_sig=phys_sig,
            persist=(has_portrait and not is_one_off_override),
            visual_age_delta=visual_age_delta,
            injury_overrides=inj_overrides,
        )
        if passport is not None:
            passports.append(passport)
        if len(passports) >= 2:
            break

    # Slot 3: Sub-Zone Empty Plate or LocationEpoch anchor when available
    shot_sub_zone = str(getattr(shot, "sub_zone_id", "") or "").strip()
    shot_setting = str(getattr(shot, "setting_key", "") or "").strip()
    scene_setting = str(getattr(scene, "setting_key", "") or "").strip() if scene is not None else ""
    epoch_id = str(getattr(scene, "location_epoch_id", "") or "").strip() if scene is not None else ""
    loc_anchor: Path | None = None
    if shot_sub_zone and scene is not None:
        for sz_obj in getattr(scene, "sub_zones", None) or []:
            if str(getattr(sz_obj, "sub_zone_id", "") or "") == shot_sub_zone:
                plate_str = str(getattr(sz_obj, "empty_plate_path", "") or "").strip()
                if plate_str and Path(plate_str).is_file() and Path(plate_str).stat().st_size > 0:
                    loc_anchor = Path(plate_str)
                    break
    if loc_anchor is None and epoch_id:
        for cand_loc in dict.fromkeys(k for k in (shot_setting, scene_setting) if k):
            ep_obj = None
            for candidate_ep in (getattr(bible, "location_epochs", None) or {}).get(cand_loc, []):
                if str(getattr(candidate_ep, "epoch_id", "") or "") == epoch_id:
                    ep_obj = candidate_ep
                    break
            loc_anchor = loc_lib.get_epoch_anchor(
                cand_loc, epoch_id, sub_zone_id=shot_sub_zone, epoch=ep_obj
            )
            if loc_anchor is not None:
                break

    if len(passports) == 1:
        _add_slot(passports[0])
    elif len(passports) >= 2:
        if len(slots) == 0 and loc_anchor is None and cap >= 2:
            _add_slot(passports[0])
            _add_slot(passports[1])
        else:
            grid_name = f"_grid_{_safe_asset_token(passports[0].stem)}__{_safe_asset_token(passports[1].stem)}.png"
            grid_path = _pack_passport_grid(passports[:2], wardrobe_lib.wardrobes_dir / grid_name)
            _add_slot(grid_path)

    if loc_anchor is not None and len(slots) < cap:
        _add_slot(loc_anchor)

    return slots[:cap]


def _get_preset_safe(genre_id: str, config: ProjectConfig | None = None):
    from making_movie.presets import resolve_project_preset

    return resolve_project_preset(genre_id, config)


def _hex_to_rgb(
    hex_color: str, fallback: tuple[int, int, int] = (137, 180, 250)
) -> tuple[int, int, int]:
    text = str(hex_color or "").strip().lstrip("#")
    if len(text) == 6:
        try:
            return (int(text[0:2], 16), int(text[2:4], 16), int(text[4:6], 16))
        except ValueError:
            return fallback
    return fallback


def _is_voice_only_character(prof: CharacterProfile) -> bool:
    return prof.char_id == "narrator" or prof.outfit_locked.strip().lower().startswith("none")


def _build_locked_scene_prompt(
    scene: SceneSpec, bible: WorldBible, style_prompt: str
) -> str:
    char_bits: list[str] = []
    for cid in scene.characters_present:
        prof = bible.characters.get(cid)
        if prof and not _is_voice_only_character(prof):
            dna_text = prof.visual_dna_prompt()
            char_bits.append(
                f"{prof.name} [seed={prof.seed}, accent={prof.accent_color_hex}]: {dna_text}"
            )
    loc_desc = bible.locations.get(scene.setting_key, scene.setting_key)
    core_prompt = (scene.image_prompt_en or "").strip() or scene.visual_prompt
    parts = [style_prompt, f"Location ({scene.setting_key}): {loc_desc}", core_prompt]
    if char_bits:
        parts.append("Locked characters -> " + " | ".join(char_bits))
    if scene.vfx_effects:
        parts.append("VFX: " + ", ".join(scene.vfx_effects))
    return " | ".join(p.strip() for p in parts if p and p.strip())


_UNICODE_FONT_CANDIDATES = (
    r"C:\Windows\Fonts\arial.ttf",
    r"C:\Windows\Fonts\segoeui.ttf",
    r"C:\Windows\Fonts\tahoma.ttf",
    r"C:\Windows\Fonts\DejaVuSans.ttf",
    "DejaVuSans.ttf",
)

_CJK_FONT_CANDIDATES = (
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simsun.ttc",
    r"C:\Windows\Fonts\YuGothR.ttc",
    r"C:\Windows\Fonts\malgun.ttf",
)


def _load_font_from_candidates(
    candidates: tuple[str, ...], size: int, *, fallback_default: bool
) -> ImageFont.FreeTypeFont | ImageFont.ImageFont | None:
    for candidate in candidates:
        try:
            p = Path(candidate)
            if p.is_absolute() and not p.exists():
                continue
            return ImageFont.truetype(str(candidate), size=size)
        except OSError:
            continue
    return ImageFont.load_default() if fallback_default else None


def _load_unicode_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    font = _load_font_from_candidates(
        _UNICODE_FONT_CANDIDATES, size, fallback_default=True
    )
    assert font is not None
    return font


def _is_cjk_char(ch: str) -> bool:
    code = ord(ch)
    return (
        0x4E00 <= code <= 0x9FFF
        or 0x3400 <= code <= 0x4DBF
        or 0x3000 <= code <= 0x30FF
        or 0xFF00 <= code <= 0xFFEF
    )


def _split_font_runs(
    text: str,
    primary_font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    cjk_font: ImageFont.FreeTypeFont | ImageFont.ImageFont | None,
) -> list[tuple[str, ImageFont.FreeTypeFont | ImageFont.ImageFont]]:
    if cjk_font is None or not text:
        return [(text, primary_font)]
    runs: list[tuple[str, ImageFont.FreeTypeFont | ImageFont.ImageFont]] = []
    cur_chars: list[str] = []
    cur_is_cjk: bool | None = None
    for ch in text:
        ch_cjk = _is_cjk_char(ch)
        if cur_is_cjk is None or ch_cjk == cur_is_cjk:
            cur_chars.append(ch)
            cur_is_cjk = ch_cjk
        else:
            runs.append(
                ("".join(cur_chars), cjk_font if cur_is_cjk else primary_font)
            )
            cur_chars = [ch]
            cur_is_cjk = ch_cjk
    if cur_chars:
        runs.append(("".join(cur_chars), cjk_font if cur_is_cjk else primary_font))
    return runs


def _measure_text_width(
    draw: ImageDraw.ImageDraw,
    text: str,
    primary_font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    cjk_font: ImageFont.FreeTypeFont | ImageFont.ImageFont | None,
) -> float:
    return sum(
        draw.textlength(seg, font=fnt)
        for seg, fnt in _split_font_runs(text, primary_font, cjk_font)
        if seg
    )


def _draw_mixed_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    fill: tuple[int, int, int],
    primary_font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    cjk_font: ImageFont.FreeTypeFont | ImageFont.ImageFont | None,
) -> None:
    x, y = float(xy[0]), float(xy[1])
    for seg, fnt in _split_font_runs(text, primary_font, cjk_font):
        if not seg:
            continue
        draw.text((x, y), seg, fill=fill, font=fnt)
        x += draw.textlength(seg, font=fnt)


def _wrap_text_to_width(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    max_width: int,
    max_lines: int,
    cjk_font: ImageFont.FreeTypeFont | ImageFont.ImageFont | None = None,
) -> list[str]:
    words = (text or "-").split()
    if not words:
        return ["-"]
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if _measure_text_width(draw, candidate, font, cjk_font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
                if len(lines) >= max_lines:
                    return lines
                current = word
            else:
                trimmed = word
                while (
                    len(trimmed) > 1
                    and _measure_text_width(draw, trimmed + "…", font, cjk_font)
                    > max_width
                ):
                    trimmed = trimmed[:-1]
                lines.append(trimmed + ("…" if trimmed != word else ""))
                if len(lines) >= max_lines:
                    return lines
                current = ""
    if current and len(lines) < max_lines:
        lines.append(current)
    return lines


def _cover_crop_thumbnail(src_path: Path, box_w: int, box_h: int) -> Image.Image | None:
    try:
        with Image.open(src_path) as im:
            rgb = im.convert("RGB")
            sw, sh = rgb.size
            if sw <= 0 or sh <= 0:
                return None
            scale = max(box_w / float(sw), box_h / float(sh))
            nw = max(box_w, int(round(sw * scale)))
            nh = max(box_h, int(round(sh * scale)))
            if (nw, nh) != (sw, sh):
                rgb = rgb.resize((nw, nh), Image.Resampling.LANCZOS)
            x0 = max(0, (nw - box_w) // 2)
            # Bias slightly toward top for portrait head/shoulders framing
            y0 = max(0, (nh - box_h) // 4)
            return rgb.crop((x0, y0, x0 + box_w, y0 + box_h))
    except Exception:
        return None


def _render_character_sheet_png(bible: WorldBible, out_png: Path) -> Path:
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), (24, 24, 37))
    draw = ImageDraw.Draw(img)

    title_font = _load_unicode_font(22)
    title_cjk = _load_font_from_candidates(
        _CJK_FONT_CANDIDATES, 22, fallback_default=False
    )
    subtitle_font = _load_unicode_font(14)
    subtitle_cjk = _load_font_from_candidates(
        _CJK_FONT_CANDIDATES, 14, fallback_default=False
    )
    body_font = _load_unicode_font(12)
    body_cjk = _load_font_from_candidates(
        _CJK_FONT_CANDIDATES, 12, fallback_default=False
    )

    # Header bar
    draw.rectangle([0, 0, w, 84], fill=(17, 17, 27))
    draw.rectangle([0, 82, w, 86], fill=(137, 180, 250))
    _draw_mixed_text(
        draw,
        (32, 18),
        f"MAKINGMOVIE V2 CHARACTER SHEET — {bible.title or bible.project_slug}",
        (205, 214, 244),
        title_font,
        title_cjk,
    )
    _draw_mixed_text(
        draw,
        (32, 50),
        f"Genre: {bible.genre_id} | Locked: {bible.locked_at}",
        (166, 173, 200),
        subtitle_font,
        subtitle_cjk,
    )

    all_chars = list(bible.characters.values())
    if len(all_chars) > 5:
        on_screen = [c for c in all_chars if not _is_voice_only_character(c)]
        off_screen = [c for c in all_chars if _is_voice_only_character(c)]
        chars = (on_screen + off_screen)[:5]
    else:
        chars = all_chars

    if not chars:
        draw.text(
            (40, 140),
            "No characters defined in WorldBible.",
            fill=(205, 214, 244),
            font=subtitle_font,
        )
        img.save(out_png, format="PNG")
        return out_png

    cols = min(5, max(1, len(chars)))
    margin_x = 24
    gap_x = 16
    card_w = (w - 2 * margin_x - gap_x * (cols - 1)) // cols
    card_y0 = 104
    card_h = h - card_y0 - 24
    max_text_w = max(80, card_w - 24)

    for idx, prof in enumerate(chars[:cols]):
        x0 = margin_x + idx * (card_w + gap_x)
        x1 = x0 + card_w
        accent = _hex_to_rgb(prof.accent_color_hex)
        banner_lum = 0.299 * accent[0] + 0.587 * accent[1] + 0.114 * accent[2]
        seed_fg = (17, 17, 27) if banner_lum >= 128 else (235, 240, 250)

        draw.rounded_rectangle(
            [x0, card_y0, x1, card_y0 + card_h],
            radius=14,
            fill=(36, 39, 58),
            outline=accent,
            width=3,
        )
        # Color swatch banner
        draw.rectangle([x0 + 10, card_y0 + 10, x1 - 10, card_y0 + 44], fill=accent)
        draw.text(
            (x0 + 18, card_y0 + 20),
            f"SEED {prof.seed}",
            fill=seed_fg,
            font=subtitle_font,
        )

        y_cursor = card_y0 + 52

        # Real 3D CG portrait thumbnail if available
        thumb_w = max(80, card_w - 24)
        thumb_h = 185
        portrait_file = Path(prof.portrait_path) if prof.portrait_path else None
        thumb = (
            _cover_crop_thumbnail(portrait_file, thumb_w, thumb_h)
            if portrait_file is not None and portrait_file.is_file()
            else None
        )
        if thumb is not None:
            tx = x0 + (card_w - thumb_w) // 2
            img.paste(thumb, (tx, y_cursor))
            draw.rectangle(
                [tx, y_cursor, tx + thumb_w, y_cursor + thumb_h],
                outline=accent,
                width=2,
            )
            y_cursor += thumb_h + 10
        else:
            draw.rectangle(
                [x0 + 12, y_cursor, x1 - 12, y_cursor + 46],
                fill=(49, 50, 68),
                outline=(88, 91, 112),
                width=1,
            )
            placeholder = (
                "Voice-Only Narrator"
                if _is_voice_only_character(prof)
                else "3D Portrait Pending"
            )
            draw.text(
                (x0 + 20, y_cursor + 16),
                placeholder,
                fill=(166, 173, 200),
                font=body_font,
            )
            y_cursor += 56

        # Metadata text lines wrapped cleanly inside card width
        for name_line in _wrap_text_to_width(
            draw, prof.name, subtitle_font, max_text_w, max_lines=2, cjk_font=subtitle_cjk
        ):
            _draw_mixed_text(
                draw,
                (x0 + 12, y_cursor),
                name_line,
                (205, 214, 244),
                subtitle_font,
                subtitle_cjk,
            )
            y_cursor += 18
        y_cursor += 2
        for meta_line, meta_fill in (
            (f"Role: {prof.voice_role}", accent),
            (f"ID: {prof.char_id}", (166, 173, 200)),
        ):
            trimmed_meta = _wrap_text_to_width(
                draw, meta_line, body_font, max_text_w, max_lines=1, cjk_font=body_cjk
            )[0]
            _draw_mixed_text(
                draw, (x0 + 12, y_cursor), trimmed_meta, meta_fill, body_font, body_cjk
            )
            y_cursor += 16
        y_cursor += 6

        if prof.visual_dna_en and not _is_voice_only_character(prof):
            draw.text(
                (x0 + 12, y_cursor),
                "Visual DNA (EN):",
                fill=(249, 226, 175),
                font=body_font,
            )
            y_cursor += 16
            dna_items = [
                (k, str(prof.visual_dna_en.get(k) or "").strip())
                for k in VISUAL_DNA_KEYS
                if str(prof.visual_dna_en.get(k) or "").strip()
            ]
            for dna_key, dna_val in dna_items:
                if y_cursor > card_y0 + card_h - 18:
                    break
                line_text = f"- {dna_key}: {dna_val}"
                wrapped = _wrap_text_to_width(
                    draw, line_text, body_font, max_text_w, max_lines=2, cjk_font=body_cjk
                )
                for line in wrapped:
                    if y_cursor > card_y0 + card_h - 16:
                        break
                    _draw_mixed_text(
                        draw,
                        (x0 + 12, y_cursor),
                        line,
                        (205, 214, 244),
                        body_font,
                        body_cjk,
                    )
                    y_cursor += 15
        else:
            for label, body in (
                ("Appearance:", prof.appearance_locked),
                ("Outfit:", prof.outfit_locked),
            ):
                if y_cursor > card_y0 + card_h - 32:
                    break
                draw.text((x0 + 12, y_cursor), label, fill=(249, 226, 175), font=body_font)
                y_cursor += 16
                wrapped = _wrap_text_to_width(
                    draw, body, body_font, max_text_w, max_lines=5, cjk_font=body_cjk
                )
                for line in wrapped:
                    if y_cursor > card_y0 + card_h - 16:
                        break
                    _draw_mixed_text(
                        draw,
                        (x0 + 12, y_cursor),
                        line,
                        (205, 214, 244),
                        body_font,
                        body_cjk,
                    )
                    y_cursor += 15
                y_cursor += 6

    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png, format="PNG")
    return out_png


def export_google_flow_pack(
    config: ProjectConfig,
    bible: WorldBible,
    episode_plan: EpisodePlan,
    *,
    include_all_tiers: bool = False,
    force: bool = False,
    export_format: str = "standard",
) -> Path:
    """Export Google Flow / Whisk / Veo 2.0 prompt pack (and optional HappyWan 15s pack)."""
    wf_stage = str(getattr(episode_plan, "workflow_stage", "pass4_locked") or "pass4_locked")
    draft_warning = ""
    if wf_stage.endswith("_draft") and not force:
        draft_warning = (
            f"WARNING: Exporting Google Flow Pack while workflow_stage='{wf_stage}' is still in draft "
            "(lock Pass 4 or pass force=True once approved)."
        )
        warnings.warn(draft_warning, UserWarning, stacklevel=2)

    ep_dir = episode_dir(config, episode_plan.episode_num)
    pack_dir = ep_dir / "Google_Flow_Pack"
    ingredients_dir = pack_dir / "ingredients"
    pack_dir.mkdir(parents=True, exist_ok=True)
    ingredients_dir.mkdir(parents=True, exist_ok=True)
    (ep_dir / "inbox_clips").mkdir(parents=True, exist_ok=True)
    (project_dir(config) / "inbox_clips").mkdir(parents=True, exist_ok=True)

    preset = _get_preset_safe(config.genre_id, config)

    copied_ingredients: dict[str, Path] = {}
    for cid, prof in bible.characters.items():
        if _is_voice_only_character(prof):
            continue
        p_str = (prof.portrait_path or "").strip()
        if not p_str:
            continue
        src_p = Path(p_str)
        if not src_p.is_file():
            continue
        dst_p = ingredients_dir / f"{prof.char_id}_portrait.png"
        try:
            with Image.open(src_p) as im:
                im.convert("RGB").save(dst_p, format="PNG")
            copied_ingredients[cid] = dst_p
        except Exception:
            continue

    readme_text = (
        f"MakingMovie Studio V2 — Google Flow / Whisk / Veo Pack\n"
        f"Project: {bible.title} ({config.project_slug})\n"
        f"Episode: {episode_plan.episode_num:03d} — {episode_plan.title}\n"
        + (f"{draft_warning}\n" if draft_warning else "")
        + f"\n"
        f"HOW TO USE (0-API-QUOTA / FLOW BRIDGE WORKFLOW):\n"
        f"1. Upload character portraits from 'ingredients/<char_id>_portrait.png' or 'character_sheet.png' into Google Flow / Whisk as Ingredients.\n"
        f"2. Copy scene prompts (image_prompt_en / video_prompt_en) from 'prompts.txt' (or 'prompts.json') to generate TIER_S / TIER_A clips.\n"
        f"3. Drop resulting .mp4 / .mov / .mkv / .png / .jpg files into:\n"
        f"     - Episode folder (highest priority): {ep_dir / 'inbox_clips'}\n"
        f"       named e.g. scene_007.mp4 or scene_009.png\n"
        f"     - Project folder (fallback):         {project_dir(config) / 'inbox_clips'}\n"
        f"       named e.g. ep_{episode_plan.episode_num:03d}_scene_007.mp4 or scene_007.mp4\n"
        f"4. Re-run render-episode: MakingMovie automatically prioritizes inbox_clips/ ahead of AI waterfall.\n"
    )
    (pack_dir / "README.txt").write_text(readme_text, encoding="utf-8")

    chars_json_payload: dict[str, Any] = {}
    for cid, prof in bible.characters.items():
        cdata = prof.to_dict()
        cdata["visual_dna_prompt"] = prof.visual_dna_prompt()
        if cid in copied_ingredients:
            cdata["ingredient_file"] = f"ingredients/{copied_ingredients[cid].name}"
        chars_json_payload[cid] = cdata

    ingredients_payload = {
        "project_slug": bible.project_slug,
        "title": bible.title,
        "genre_id": bible.genre_id,
        "locked_at": bible.locked_at,
        "characters": chars_json_payload,
    }
    atomic_write_json(pack_dir / "character_ingredients.json", ingredients_payload)

    md_lines = [
        f"# Character Ingredients — {bible.title}",
        f"- **Project Slug:** `{bible.project_slug}`",
        f"- **Genre:** `{bible.genre_id}`",
        f"- **Locked At:** `{bible.locked_at}`",
        "",
    ]
    for cid, prof in bible.characters.items():
        md_lines.extend(
            [
                f"## {prof.name} (`{cid}`)",
                f"- **Voice Role:** {prof.voice_role}",
                f"- **Seed:** `{prof.seed}` | **Accent:** `{prof.accent_color_hex}`",
                f"- **Portrait:** `{copied_ingredients[cid].name if cid in copied_ingredients else (prof.portrait_path or 'pending')}`",
                f"- **Appearance (Locked):** {prof.appearance_locked}",
                f"- **Outfit (Locked):** {prof.outfit_locked}",
            ]
        )
        if prof.visual_dna_en:
            md_lines.append("- **Visual DNA (EN):**")
            for k in VISUAL_DNA_KEYS:
                val = str(prof.visual_dna_en.get(k) or "").strip()
                if val:
                    md_lines.append(f"  - `{k}`: {val}")
        md_lines.append("")
    (pack_dir / "character_ingredients.md").write_text(
        "\n".join(md_lines), encoding="utf-8"
    )

    _render_character_sheet_png(bible, pack_dir / "character_sheet.png")

    selected_tiers = (
        {SceneTier.TIER_S.value, SceneTier.TIER_A.value, SceneTier.TIER_B.value}
        if include_all_tiers
        else {SceneTier.TIER_S.value, SceneTier.TIER_A.value}
    )
    selected_scenes = [s for s in episode_plan.scenes if s.scene_tier in selected_tiers]

    prompts_list: list[dict[str, Any]] = []
    txt_blocks: list[str] = []
    for sc in selected_scenes:
        full_prompt = _build_locked_scene_prompt(sc, bible, preset.visual_style_prompt)
        img_prompt_en = (sc.image_prompt_en or "").strip() or full_prompt
        vid_prompt_en = (sc.video_prompt_en or "").strip() or img_prompt_en

        scene_dna: dict[str, dict[str, str]] = {}
        dna_lines: list[str] = []
        for cid in sc.characters_present:
            prof = bible.characters.get(cid)
            if prof and not _is_voice_only_character(prof):
                if prof.visual_dna_en:
                    scene_dna[cid] = dict(prof.visual_dna_en)
                dna_lines.append(f"  - {prof.name} ({cid}): {prof.visual_dna_prompt()}")

        expected_drop = f"inbox_clips/{sc.scene_id}.mp4"
        item = {
            "scene_id": sc.scene_id,
            "scene_index": sc.scene_index,
            "scene_tier": sc.scene_tier,
            "setting_key": sc.setting_key,
            "target_duration_sec": sc.target_duration_sec,
            "expected_drop_path": expected_drop,
            "expected_drop_png": f"inbox_clips/{sc.scene_id}.png",
            "characters_present": list(sc.characters_present),
            "visual_dna_en": scene_dna,
            "camera_motion": sc.camera_motion,
            "vfx_effects": list(sc.vfx_effects),
            "image_prompt_en": img_prompt_en,
            "video_prompt_en": vid_prompt_en,
            "prompt": full_prompt,
        }
        prompts_list.append(item)

        dna_block = ("\nVisual DNA:\n" + "\n".join(dna_lines)) if dna_lines else ""
        txt_blocks.append(
            f"[{sc.scene_id}] ({sc.scene_tier} | {sc.setting_key} | {sc.target_duration_sec:.1f}s)\n"
            f"Drop as: {expected_drop} (or .png)\n"
            f"Image Prompt (EN): {img_prompt_en}\n"
            f"Video Prompt (EN): {vid_prompt_en}{dna_block}\n"
            f"Prompt: {full_prompt}\n"
        )

    prompts_payload: dict[str, Any] = {
        "episode_num": episode_plan.episode_num,
        "episode_code": episode_plan.episode_code,
        "title": episode_plan.title,
        "workflow_stage": wf_stage,
        "include_all_tiers": include_all_tiers,
        "prompts": prompts_list,
    }
    if draft_warning:
        prompts_payload["workflow_stage_warning"] = draft_warning
    atomic_write_json(pack_dir / "prompts.json", prompts_payload)
    (pack_dir / "prompts.txt").write_text(
        "\n---\n".join(txt_blocks) + ("\n" if txt_blocks else ""),
        encoding="utf-8",
    )
    if str(export_format or "").strip().lower() in ("happywan15s", "happywan_15s", "15s", "multishot"):
        from .cinema_blueprint_compiler import (
            audit_cinema_blueprint_prompts,
            compile_brief_to_14block_blueprint,
            export_multishot_15s_pack,
        )

        brief_lines = [
            (sc.summary or sc.setting_key or sc.scene_id)
            for sc in selected_scenes
            if (sc.summary or sc.setting_key or sc.scene_id)
        ]
        core_brief = " -> ".join(brief_lines) if brief_lines else episode_plan.title
        bp = compile_brief_to_14block_blueprint(
            core_brief=core_brief,
            project_slug=config.project_slug,
            title=episode_plan.title,
            config=config,
            world_bible=bible,
            episode_plan=episode_plan,
        )
        rep = audit_cinema_blueprint_prompts(bp, strict_portraits=False)
        multishot_dir = ep_dir / "MultiShot_15s_Pack"
        export_multishot_15s_pack(bp, multishot_dir, audit_report=rep)
    return pack_dir


def _scan_dir_for_clips(folder: Path, prefix: str = "") -> dict[str, Path]:
    """Return scene_id -> Path within a single folder, preferring video exts over image exts."""
    if not folder.is_dir():
        return {}
    found: dict[str, tuple[int, Path]] = {}
    for entry in sorted(folder.iterdir()):
        if not entry.is_file():
            continue
        ext = entry.suffix.lower()
        if ext not in _ALL_EXTS:
            continue
        stem = entry.stem
        if prefix:
            if not stem.lower().startswith(prefix.lower()):
                continue
            scene_key = stem[len(prefix) :].lower()
        else:
            if re.match(r"^ep_\d{3}_", stem, re.I):
                continue
            scene_key = stem.lower()
        if not scene_key:
            continue
        ext_rank = _ALL_EXTS.index(ext)
        prev = found.get(scene_key)
        if prev is None or ext_rank < prev[0]:
            found[scene_key] = (ext_rank, entry)
    return {k: v[1] for k, v in found.items()}


def scan_inbox_clips(config: ProjectConfig, episode_num: int) -> dict[str, Path]:
    """Scan inbox_clips folders and resolve scene_id -> Path with strict priority order.

    Priority:
      1) <ep_dir>/inbox_clips/<scene_id>.*
      2) <project_dir>/inbox_clips/ep_<num:03d>_<scene_id>.*
      3) <project_dir>/inbox_clips/<scene_id>.*
    Video extensions (.mp4/.mov/.mkv) beat image extensions (.png/.jpg/.jpeg/.webp).
    """
    p_inbox = project_dir(config) / "inbox_clips"
    ep_inbox = episode_dir(config, episode_num) / "inbox_clips"
    ep_prefix = f"ep_{int(episode_num):03d}_"

    resolved: dict[str, Path] = {}
    resolved.update(_scan_dir_for_clips(p_inbox, prefix=""))
    resolved.update(_scan_dir_for_clips(p_inbox, prefix=ep_prefix))
    resolved.update(_scan_dir_for_clips(ep_inbox, prefix=""))
    return resolved


def _redact_secret_values(
    value: Any, secret_tokens: list[str]
) -> Any:
    if isinstance(value, str):
        cleaned = value
        for tok in secret_tokens:
            if tok and tok in cleaned:
                cleaned = cleaned.replace(tok, "***")
        return cleaned
    if isinstance(value, dict):
        return {str(k): _redact_secret_values(v, secret_tokens) for k, v in value.items()}
    if isinstance(value, list):
        return [_redact_secret_values(v, secret_tokens) for v in value]
    return value


def _collect_secret_tokens(secrets: SecretsConfig | None = None) -> list[str]:
    tokens: list[str] = []
    if secrets is not None:
        tokens.extend(secrets.gemini_api_keys)
        tokens.extend(secrets.hf_tokens)
        for val in (
            secrets.hf_token,
            secrets.cloudflare_account_id,
            secrets.cloudflare_api_token,
            secrets.pexels_api_key,
            secrets.flow_bridge_token,
        ):
            if val:
                tokens.append(val)
    for env_key in (
        "GEMINI_API_KEY",
        "HF_TOKEN",
        "CLOUDFLARE_ACCOUNT_ID",
        "CLOUDFLARE_API_TOKEN",
        "PEXELS_API_KEY",
    ):
        ev = os.environ.get(env_key, "").strip()
        if ev:
            tokens.append(ev)
    for list_env in ("GEMINI_API_KEYS", "HF_TOKENS"):
        for ev_item in (
            os.environ.get(list_env, "").replace(";", ",").replace("\n", ",").split(",")
        ):
            cleaned = ev_item.strip()
            if cleaned:
                tokens.append(cleaned)
    return [t for t in dict.fromkeys(tokens) if len(t) >= 4]


def _append_attribution(
    config: ProjectConfig,
    entry: dict[str, Any],
    *,
    secrets: SecretsConfig | None = None,
) -> None:
    log_path = project_dir(config) / "logs" / "attributions.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    tokens = _collect_secret_tokens(secrets)
    safe_entry = _redact_secret_values(entry, tokens)
    record = {"recorded_at": utc_now_iso(), **safe_entry}
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def _get_gemini_keys(secrets: SecretsConfig | None = None) -> list[str]:
    if secrets is not None and secrets.gemini_api_keys:
        return list(secrets.gemini_api_keys)
    keys = [
        k.strip()
        for k in os.environ.get("GEMINI_API_KEYS", "").split(",")
        if k.strip()
    ]
    single = os.environ.get("GEMINI_API_KEY", "").strip()
    if single and single not in keys:
        keys.insert(0, single)
    return keys


def _try_gemini_image(
    prompt: str,
    out_path: Path,
    *,
    api_keys: list[str] | None = None,
    reference_images: list[Path] | None = None,
) -> str | None:
    """Attempt Gemini Imagen 3 or Gemini image generation with optional portrait refs; return model or None."""
    keys = list(api_keys) if api_keys else _get_gemini_keys()
    if not keys:
        return None
    try:
        from google import genai  # type: ignore
    except Exception:
        return None

    ref_pil_images: list[Image.Image] = []
    if reference_images:
        for ref_p in reference_images[:3]:
            try:
                if Path(ref_p).is_file():
                    with Image.open(ref_p) as im:
                        ref_pil_images.append(im.convert("RGB"))
            except Exception:
                continue

    for key in keys:
        try:
            client = genai.Client(api_key=key)

            # 1) Imagen 3
            try:
                resp = client.models.generate_images(
                    model="imagen-3.0-generate-002",
                    prompt=prompt,
                )
                generated = getattr(resp, "generated_images", None) or []
                if generated:
                    img_obj = getattr(generated[0], "image", None)
                    img_bytes = getattr(img_obj, "image_bytes", None)
                    if img_bytes:
                        out_path.parent.mkdir(parents=True, exist_ok=True)
                        out_path.write_bytes(bytes(img_bytes))
                        try:
                            check_image_quality(out_path, context="gemini:imagen-3")
                            return "imagen-3.0-generate-002"
                        except Exception:
                            out_path.unlink(missing_ok=True)
            except Exception:
                pass

            # 2) Gemini 2.5 Flash Image / 2.0 Flash Image Generation (supports portrait refs)
            contents: Any = (
                [prompt, *ref_pil_images] if ref_pil_images else prompt
            )
            for model_name in (
                "gemini-2.5-flash-image",
                "gemini-2.0-flash-exp-image-generation",
            ):
                try:
                    resp_c = client.models.generate_content(
                        model=model_name,
                        contents=contents,
                    )
                    for cand in getattr(resp_c, "candidates", None) or []:
                        content = getattr(cand, "content", None)
                        for part in getattr(content, "parts", None) or []:
                            inline = getattr(part, "inline_data", None)
                            data = getattr(inline, "data", None) if inline else None
                            if data:
                                raw_bytes = (
                                    base64.b64decode(data)
                                    if isinstance(data, str)
                                    else bytes(data)
                                )
                                if raw_bytes:
                                    out_path.parent.mkdir(parents=True, exist_ok=True)
                                    out_path.write_bytes(raw_bytes)
                                    try:
                                        check_image_quality(
                                            out_path, context=f"gemini:{model_name}"
                                        )
                                        return model_name
                                    except Exception:
                                        out_path.unlink(missing_ok=True)
                except Exception:
                    continue
        except Exception:
            continue
    return None


def _try_gemini_video(
    prompt: str,
    out_path: Path,
    *,
    api_keys: list[str] | None = None,
    reference_image: Path | None = None,
    timeout_sec: float = 120.0,
) -> str | None:
    """Attempt Gemini Veo video generation for TIER_S; return model used or None."""
    keys = list(api_keys) if api_keys else _get_gemini_keys()
    if not keys:
        return None
    try:
        from google import genai  # type: ignore
    except Exception:
        return None

    ref_obj: Any = None
    if reference_image is not None and Path(reference_image).is_file():
        try:
            from google.genai import types as genai_types  # type: ignore

            if hasattr(genai_types, "Image") and hasattr(genai_types.Image, "from_file"):
                ref_obj = genai_types.Image.from_file(location=str(reference_image))
        except Exception:
            ref_obj = None

    for key in keys:
        try:
            client = genai.Client(api_key=key)
            for model_name in ("veo-3.0-generate-preview", "veo-2.0-generate-001"):
                try:
                    kwargs: dict[str, Any] = {"model": model_name, "prompt": prompt}
                    if ref_obj is not None:
                        kwargs["image"] = ref_obj
                    try:
                        operation = client.models.generate_videos(**kwargs)
                    except TypeError:
                        kwargs.pop("image", None)
                        operation = client.models.generate_videos(**kwargs)

                    deadline = time.monotonic() + max(5.0, float(timeout_sec))
                    while not getattr(operation, "done", False):
                        if time.monotonic() > deadline:
                            raise TimeoutError("Gemini Veo operation timed out")
                        time.sleep(4.0)
                        operation = client.operations.get(operation)

                    response = getattr(operation, "response", None) or getattr(
                        operation, "result", None
                    )
                    videos = getattr(response, "generated_videos", None) or []
                    if not videos:
                        continue
                    vid_handle = getattr(videos[0], "video", None)
                    if vid_handle is None:
                        continue

                    out_path.parent.mkdir(parents=True, exist_ok=True)
                    raw_bytes = getattr(vid_handle, "video_bytes", None)
                    if raw_bytes:
                        out_path.write_bytes(bytes(raw_bytes))
                    elif hasattr(client, "files") and hasattr(client.files, "download"):
                        downloaded = client.files.download(file=vid_handle)
                        if isinstance(downloaded, (bytes, bytearray)):
                            out_path.write_bytes(bytes(downloaded))
                        elif hasattr(vid_handle, "save"):
                            vid_handle.save(str(out_path))
                    elif hasattr(vid_handle, "save"):
                        vid_handle.save(str(out_path))

                    if out_path.is_file() and out_path.stat().st_size > 0:
                        try:
                            check_video_segment_quality(
                                out_path, context=f"gemini:{model_name}"
                            )
                            return model_name
                        except Exception:
                            out_path.unlink(missing_ok=True)
                except Exception:
                    out_path.unlink(missing_ok=True)
                    continue
        except Exception:
            continue
    return None


def _run_cloudflare_flux_with_secrets(
    wf: MediaWaterfall,
    prompt: str,
    out_path: Path,
    secrets: SecretsConfig | None,
) -> bool:
    """Invoke MediaWaterfall.generate_cloudflare_flux with scoped env credentials."""
    saved_env: dict[str, str | None] = {}
    updates: dict[str, str] = {}
    if secrets is not None:
        if secrets.cloudflare_account_id:
            updates["CLOUDFLARE_ACCOUNT_ID"] = secrets.cloudflare_account_id
        if secrets.cloudflare_api_token:
            updates["CLOUDFLARE_API_TOKEN"] = secrets.cloudflare_api_token

    for k, v in updates.items():
        saved_env[k] = os.environ.get(k)
        os.environ[k] = v
    try:
        return bool(wf.generate_cloudflare_flux(prompt, out_path))
    finally:
        for k, prev in saved_env.items():
            if prev is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = prev


def _sync_waterfall_attribution(
    config: ProjectConfig,
    waterfall: MediaWaterfall,
    out_img: Path,
    default_source: str,
    *,
    secrets: SecretsConfig | None = None,
) -> None:
    try:
        if waterfall.credits_file.exists():
            lines = waterfall.credits_file.read_text(encoding="utf-8").splitlines()
            for line in reversed(lines):
                if not line.strip():
                    continue
                rec = json.loads(line)
                if rec.get("file") == str(out_img):
                    _append_attribution(config, rec, secrets=secrets)
                    return
    except Exception:
        pass
    _append_attribution(
        config,
        {"source": default_source, "file": str(out_img)},
        secrets=secrets,
    )


def _scene_seed(scene: SceneSpec) -> int:
    return 42 + max(1, int(scene.scene_index or 1)) * 101


def _collect_scene_portraits(
    scene: SceneSpec, bible: WorldBible
) -> list[Path]:
    refs: list[Path] = []
    for cid in scene.characters_present:
        prof = bible.characters.get(cid)
        if prof is None or _is_voice_only_character(prof):
            continue
        p_str = (prof.portrait_path or "").strip()
        if p_str:
            p = Path(p_str)
            if p.is_file() and p not in refs:
                refs.append(p)
    return refs


def _estimate_depth_for_asset(
    image_path: Path,
    out_depth: Path,
    *,
    width: int,
    height: int,
    ai_client: ZeroKeyMediaClient | None = None,
    hf_token: str = "",
    hf_tokens: list[str] | None = None,
    data_root: str | Path = "",
) -> tuple[Path, str]:
    try:
        if ai_client is not None:
            return ai_client.estimate_depth(
                image_path, out_depth, width=width, height=height
            )
        if data_root:
            client = ZeroKeyMediaClient(
                data_root=data_root,
                hf_token=hf_token,
                hf_tokens=hf_tokens,
            )
            return client.estimate_depth(
                image_path, out_depth, width=width, height=height
            )
    except Exception:
        pass
    return (
        estimate_local_depth_map(image_path, out_depth, width=width, height=height),
        "local_depth_smooth",
    )


def acquire_scene_visual(
    scene: SceneSpec,
    config: ProjectConfig,
    bible: WorldBible,
    inbox_map: dict[str, Path],
    out_dir: Path,
    *,
    waterfall: MediaWaterfall | None = None,
    ai_client: ZeroKeyMediaClient | None = None,
    secrets: SecretsConfig | None = None,
    force_reroll: bool = False,
    allow_depth3d_fallback: bool = True,
) -> tuple[str, Path | dict[str, Path]]:
    """Acquire visual asset: inbox_clips > [hybrid: Flow Bridge -> Gemini -> CF] > 0-Key AI Waterfall.

    When `config.require_generative_motion` is True or `allow_depth3d_fallback` is False,
    still-image and depth3d pseudo-motion fallbacks are strictly forbidden and
    `GenerativeMotionUnavailableError` is raised if no generative video clip can be produced.
    """
    odir = Path(out_dir)
    odir.mkdir(parents=True, exist_ok=True)
    depth3d_allowed = bool(allow_depth3d_fallback) and not bool(
        getattr(config, "require_generative_motion", False)
    )

    seed_image_override: Path | None = None

    # 1. Tier 2: inbox_clips/ ALWAYS highest priority unless explicitly re-rolling
    if not force_reroll:
        inbox_hit = inbox_map.get(scene.scene_id) or inbox_map.get(
            scene.scene_id.lower()
        )
        if inbox_hit is not None and Path(inbox_hit).exists():
            hit_path = Path(inbox_hit)
            if depth3d_allowed:
                return "tier2_inbox", hit_path
            if hit_path.suffix.lower() in _VIDEO_EXTS or hit_path.suffix.lower() == ".webm":
                check_video_segment_quality(hit_path, context=f"inbox:{scene.scene_id}")
                check_non_rigid_video_motion(hit_path, context=f"inbox:{scene.scene_id}")
                return "tier2_inbox", hit_path
            # Still image in inbox_clips is used as seed input, never as final scene video in V3
            seed_image_override = hit_path

    preset = _get_preset_safe(config.genre_id, config)
    w, h, _ = get_resolution_dims(config.resolution_profile)
    runtime_secrets = (
        secrets
        if secrets is not None
        else resolve_runtime_secrets(config.data_root)
    )

    locked_prompt = _build_locked_scene_prompt(
        scene, bible, preset.visual_style_prompt
    )
    image_prompt = (scene.image_prompt_en or "").strip() or locked_prompt
    video_prompt = (scene.video_prompt_en or "").strip() or image_prompt
    ref_portraits = _collect_scene_portraits(scene, bible)
    is_tier_s = scene.scene_tier == SceneTier.TIER_S.value
    seed = _scene_seed(scene)

    if not depth3d_allowed:
        # Strict V3 generative-motion path (no still image or depth3d fallback)
        try:
            from making_movie import flow_studio_bridge

            active_bridge = flow_studio_bridge.get_active_flow_bridge()
            if (
                active_bridge is not None
                and active_bridge.is_running
                and active_bridge.healthy_slots()
            ):
                flow_v3_out = odir / f"{scene.scene_id}_flow_studio.mp4"
                ing_img = seed_image_override or (ref_portraits[0] if ref_portraits else None)
                aspect = "9:16" if w < h else "16:9"
                flow_res = flow_studio_bridge.submit_flow_video_job(
                    video_prompt,
                    ingredient_image_path=ing_img,
                    model_mode="veo_fast",
                    aspect_ratio=aspect,
                    out_path=flow_v3_out,
                    bridge=active_bridge,
                    data_root=config.data_root,
                )
                if flow_res is not None and Path(flow_res).is_file():
                    res_p = Path(flow_res)
                    try:
                        check_video_segment_quality(res_p, context=f"flow_studio:{scene.scene_id}")
                        check_non_rigid_video_motion(res_p, context=f"flow_studio:{scene.scene_id}")
                        _append_attribution(
                            config,
                            {
                                "source": "google_flow_studio",
                                "scene_id": scene.scene_id,
                                "file": str(res_p),
                            },
                            secrets=runtime_secrets,
                        )
                        return "tier2_flow_studio", res_p
                    except Exception:
                        res_p.unlink(missing_ok=True)
        except Exception:
            pass

        if config.quota_mode == QuotaMode.HYBRID_QUOTA.value:
            gemini_keys = _get_gemini_keys(runtime_secrets)
            if gemini_keys:
                tier1_vid = odir / f"{scene.scene_id}_veo.mp4"
                veo_model = _try_gemini_video(
                    video_prompt,
                    tier1_vid,
                    api_keys=gemini_keys,
                    reference_image=seed_image_override or (ref_portraits[0] if ref_portraits else None),
                )
                if veo_model and tier1_vid.is_file() and tier1_vid.stat().st_size > 0:
                    try:
                        check_non_rigid_video_motion(tier1_vid, context=f"veo:{scene.scene_id}")
                        _append_attribution(
                            config,
                            {
                                "source": "google_genai_veo",
                                "model": veo_model,
                                "scene_id": scene.scene_id,
                                "file": str(tier1_vid),
                            },
                            secrets=runtime_secrets,
                        )
                        return "tier1_api", tier1_vid
                    except Exception:
                        tier1_vid.unlink(missing_ok=True)

        client_0k = ai_client or ZeroKeyMediaClient(
            data_root=config.data_root,
            hf_token=runtime_secrets.hf_token,
            hf_tokens=runtime_secrets.hf_tokens,
        )
        anon_cooled = bool(
            isinstance(client_0k, ZeroKeyMediaClient)
            and not client_0k._hf_tokens
            and client_0k._is_source_cooled_down("zerogpu_anon")
        )
        seed_img: Path | None = seed_image_override or (ref_portraits[0] if ref_portraits else None)
        if seed_img is None and not anon_cooled:
            keyframe_png = odir / f"{scene.scene_id}_keyframe.png"
            try:
                kf_path, _ = client_0k.generate_image(
                    image_prompt,
                    keyframe_png,
                    width=w,
                    height=h,
                    seed=seed,
                    negative_prompt=(
                        "blurry, distorted, low quality, flat vector, stick figure, "
                        "watermark, text, logo, signature"
                    ),
                    force_reroll=force_reroll,
                )
                seed_img = Path(kf_path)
            except Exception:
                seed_img = None

        i2v_mp4 = odir / f"{scene.scene_id}_i2v.mp4"
        i2v_res: Path | None = None
        i2v_source = "i2v_unavailable"
        if hasattr(client_0k, "generate_shot_i2v"):
            i2v_res, i2v_source = client_0k.generate_shot_i2v(
                video_prompt,
                i2v_mp4,
                first_frame_path=seed_img,
                motion_kind="action_motion",
                target_duration_sec=float(scene.target_duration_sec or 4.0),
                width=w,
                height=h,
                seed=seed,
                force_reroll=force_reroll,
                enforce_qa=True,
            )
        elif seed_img is not None and hasattr(client_0k, "generate_i2v"):
            i2v_res, i2v_source = client_0k.generate_i2v(
                seed_img,
                video_prompt,
                i2v_mp4,
                target_duration_sec=float(scene.target_duration_sec or 4.0),
                width=w,
                height=h,
                seed=seed,
                force_reroll=force_reroll,
            )

        if i2v_res is not None and Path(i2v_res).is_file():
            res_vid = Path(i2v_res)
            try:
                check_video_segment_quality(res_vid, context=f"i2v:{scene.scene_id}")
                check_non_rigid_video_motion(res_vid, context=f"i2v:{scene.scene_id}")
                _append_attribution(
                    config,
                    {
                        "source": i2v_source,
                        "scene_id": scene.scene_id,
                        "file": str(res_vid),
                    },
                    secrets=runtime_secrets,
                )
                return "tier0_ai_i2v", res_vid
            except Exception:
                res_vid.unlink(missing_ok=True)

        raise GenerativeMotionUnavailableError(
            f"Generative motion unavailable for scene '{scene.scene_id}' ({i2v_source}). "
            "depth3d/zoompan fallback is disabled (require_generative_motion=True / allow_depth3d_fallback=False). "
            "Launch a Google Flow browser slot (`cli.py launch-flow-slot --slot slot_1`) "
            "or configure rotating HF_TOKENS."
        )

    # 2. Hybrid Quota ONLY: Flow Browser Bridge -> Gemini API -> Cloudflare Flux
    if config.quota_mode == QuotaMode.HYBRID_QUOTA.value:
        # 2a) Chrome Google Flow / Gemini Web Bridge
        try:
            from making_movie import flow_browser_bridge

            port = int(runtime_secrets.chrome_debug_port or 9222)
            if flow_browser_bridge.is_chrome_debug_port_open(port):
                flow_inbox = project_dir(config) / "inbox_clips"
                flow_inbox.mkdir(parents=True, exist_ok=True)
                flow_out = flow_inbox / (
                    f"{scene.scene_id}.mp4" if is_tier_s else f"{scene.scene_id}.png"
                )
                flow_res = flow_browser_bridge.submit_flow_job(
                    video_prompt if is_tier_s else image_prompt,
                    flow_out,
                    ingredient_paths=ref_portraits or None,
                    port=port,
                    prefer_video=is_tier_s,
                )
                if flow_res is None and not is_tier_s:
                    flow_res = flow_browser_bridge.submit_gemini_web_job(
                        image_prompt,
                        flow_out,
                        reference_image=ref_portraits[0] if ref_portraits else None,
                        port=port,
                    )
                if flow_res is not None and Path(flow_res).is_file():
                    res_p = Path(flow_res)
                    try:
                        if res_p.suffix.lower() in _VIDEO_EXTS or res_p.suffix.lower() == ".webm":
                            check_video_segment_quality(
                                res_p, context=f"flow_bridge:{scene.scene_id}"
                            )
                        else:
                            check_image_quality(
                                res_p, context=f"flow_bridge:{scene.scene_id}"
                            )
                            depth_out = odir / f"{scene.scene_id}_depth.png"
                            d_path, _ = _estimate_depth_for_asset(
                                res_p,
                                depth_out,
                                width=w,
                                height=h,
                                ai_client=ai_client,
                                hf_token=runtime_secrets.hf_token,
                                hf_tokens=runtime_secrets.hf_tokens,
                                data_root=config.data_root,
                            )
                            scene.depth_map_path = str(d_path)
                        _append_attribution(
                            config,
                            {
                                "source": "google_flow_bridge",
                                "scene_id": scene.scene_id,
                                "file": str(res_p),
                            },
                            secrets=runtime_secrets,
                        )
                        return "tier2_flow_bridge", res_p
                    except Exception:
                        res_p.unlink(missing_ok=True)
        except Exception:
            pass

        # 2b) Gemini API (Veo for TIER_S; Imagen / Gemini 2.5 Flash Image with portrait refs)
        gemini_keys = _get_gemini_keys(runtime_secrets)
        if is_tier_s and gemini_keys:
            tier1_vid = odir / f"{scene.scene_id}_veo.mp4"
            veo_model = _try_gemini_video(
                video_prompt,
                tier1_vid,
                api_keys=gemini_keys,
                reference_image=ref_portraits[0] if ref_portraits else None,
            )
            if veo_model and tier1_vid.is_file() and tier1_vid.stat().st_size > 0:
                _append_attribution(
                    config,
                    {
                        "source": "google_genai_veo",
                        "model": veo_model,
                        "scene_id": scene.scene_id,
                        "file": str(tier1_vid),
                    },
                    secrets=runtime_secrets,
                )
                return "tier1_api", tier1_vid

        tier1_img = odir / f"{scene.scene_id}_tier1.png"
        gemini_model = _try_gemini_image(
            image_prompt,
            tier1_img,
            api_keys=gemini_keys or None,
            reference_images=ref_portraits or None,
        )
        if gemini_model and tier1_img.is_file() and tier1_img.stat().st_size > 0:
            try:
                check_image_quality(tier1_img, context=f"tier1_gemini:{scene.scene_id}")
                depth_out = odir / f"{scene.scene_id}_depth.png"
                d_path, _ = _estimate_depth_for_asset(
                    tier1_img,
                    depth_out,
                    width=w,
                    height=h,
                    ai_client=ai_client,
                    hf_token=runtime_secrets.hf_token,
                    hf_tokens=runtime_secrets.hf_tokens,
                    data_root=config.data_root,
                )
                scene.depth_map_path = str(d_path)
                _append_attribution(
                    config,
                    {
                        "source": "google_genai",
                        "model": gemini_model,
                        "scene_id": scene.scene_id,
                        "file": str(tier1_img),
                    },
                    secrets=runtime_secrets,
                )
                return "tier1_api", tier1_img
            except Exception:
                tier1_img.unlink(missing_ok=True)

        # 2c) Cloudflare Workers AI Flux
        wf = waterfall or MediaWaterfall(
            state_dir=Path(config.data_root) / "_shared_state"
        )
        try:
            if (
                _run_cloudflare_flux_with_secrets(
                    wf, image_prompt, tier1_img, runtime_secrets
                )
                and tier1_img.is_file()
                and tier1_img.stat().st_size > 0
            ):
                check_image_quality(tier1_img, context=f"tier1_cf:{scene.scene_id}")
                depth_out = odir / f"{scene.scene_id}_depth.png"
                d_path, _ = _estimate_depth_for_asset(
                    tier1_img,
                    depth_out,
                    width=w,
                    height=h,
                    ai_client=ai_client,
                    hf_token=runtime_secrets.hf_token,
                    hf_tokens=runtime_secrets.hf_tokens,
                    data_root=config.data_root,
                )
                scene.depth_map_path = str(d_path)
                _sync_waterfall_attribution(
                    config,
                    wf,
                    tier1_img,
                    "cloudflare_workers_ai",
                    secrets=runtime_secrets,
                )
                return "tier1_api", tier1_img
        except Exception:
            tier1_img.unlink(missing_ok=True)

    # 3. 0-Key AI Waterfall (strictly isolated in zero_quota; smooth fallback in hybrid_quota)
    client_0k = ai_client or ZeroKeyMediaClient(
        data_root=config.data_root,
        hf_token=runtime_secrets.hf_token,
        hf_tokens=runtime_secrets.hf_tokens,
    )
    keyframe_png = odir / f"{scene.scene_id}_keyframe.png"
    keyframe_path, img_source = client_0k.generate_image(
        image_prompt,
        keyframe_png,
        width=w,
        height=h,
        seed=seed,
        negative_prompt=(
            "blurry, distorted, low quality, flat vector, stick figure, "
            "watermark, text, logo, signature"
        ),
        force_reroll=force_reroll,
    )

    depth_png = odir / f"{scene.scene_id}_depth.png"
    depth_path, depth_source = client_0k.estimate_depth(
        keyframe_path,
        depth_png,
        width=w,
        height=h,
    )
    scene.depth_map_path = str(depth_path)

    if is_tier_s:
        i2v_mp4 = odir / f"{scene.scene_id}_i2v.mp4"
        i2v_res, i2v_source = client_0k.generate_i2v(
            keyframe_path,
            video_prompt,
            i2v_mp4,
            target_duration_sec=float(scene.target_duration_sec or 12.0),
            width=w,
            height=h,
            seed=seed,
            force_reroll=force_reroll,
        )
        if i2v_res is not None and Path(i2v_res).is_file():
            _append_attribution(
                config,
                {
                    "source": i2v_source,
                    "image_source": img_source,
                    "depth_source": depth_source,
                    "scene_id": scene.scene_id,
                    "file": str(i2v_res),
                },
                secrets=runtime_secrets,
            )
            return "tier0_ai_i2v", Path(i2v_res)

    _append_attribution(
        config,
        {
            "source": img_source,
            "depth_source": depth_source,
            "scene_id": scene.scene_id,
            "file": str(keyframe_path),
        },
        secrets=runtime_secrets,
    )
    return "tier0_ai_depth3d", {
        "image": Path(keyframe_path),
        "depth": Path(depth_path),
    }


__all__ = [
    "DEFAULT_LOCATION_EPOCH_CAP_BYTES",
    "DEFAULT_WARDROBE_CAP_BYTES",
    "LocationEpochLibrary",
    "WardrobeAssetLibrary",
    "acquire_scene_visual",
    "export_google_flow_pack",
    "resolve_shot_ingredients",
    "scan_inbox_clips",
]
