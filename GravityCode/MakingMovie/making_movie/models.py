"""Core data models, constants, and atomic UTF-8 JSON I/O for MakingMovie Studio."""

from __future__ import annotations

import json
import os
import tempfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from pathlib import Path
from typing import Any, Self


DEFAULT_DATA_ROOT: str = r"D:\AI\MakingMovieData"


class PhysicalStateConflictError(ValueError):
    """Raised when strict injury/limb pre-gen validation detects an irreconcilable contradiction."""


class SceneCastContinuityError(ValueError):
    """Raised when strict scene-cast, spirit restraint, or battlefield roster validation fails."""


STRUCTURAL_STATES: tuple[str, ...] = (
    "pristine",
    "under_construction",
    "damaged",
    "ruined",
    "rebuilt",
)

INJURY_CONDITIONS: tuple[str, ...] = (
    "intact",
    "wounded",
    "scarred",
    "severed",
    "prosthetic",
    "healed",
)

WORKFLOW_STAGES: tuple[str, ...] = (
    "pass1_draft",
    "pass1_locked",
    "pass2_3_draft",
    "pass2_3_locked",
    "pass4_draft",
    "pass4_locked",
)

IDENTITY_ANCHOR_KEYS: tuple[str, ...] = (
    "age_gender",
    "face",
    "eyes_brows",
    "hair_ornament",
    "permanent_marks",
)


class QuotaMode(StrEnum):
    ZERO_QUOTA = "zero_quota"
    HYBRID_QUOTA = "hybrid_quota"


class SceneTier(StrEnum):
    TIER_S = "TIER_S"
    TIER_A = "TIER_A"
    TIER_B = "TIER_B"


class ShotType(StrEnum):
    DIALOGUE_SPEAKING = "dialogue_speaking"
    CHARACTER_ACTION = "character_action"
    ENVIRONMENT_DYNAMIC = "environment_dynamic"
    FIRST_LAST_CHAIN = "first_last_chain"


class FlowJobMode(StrEnum):
    INGREDIENTS_TO_VIDEO = "ingredients_to_video"
    CREATE_IMAGE = "create_image"
    FRAMES_TO_VIDEO = "frames_to_video"
    EXTEND_VIDEO = "extend_video"


class TransitionKind(StrEnum):
    SEAMLESS_CHAIN = "seamless_chain"
    RETURN_TO_SETUP = "return_to_setup"
    ANGLE_CUT = "angle_cut"


class ResolutionProfile(StrEnum):
    P720_24 = "720p24"
    P1080_24 = "1080p24"
    P720_30 = "720p30"
    P1080_30 = "1080p30"
    SHORTS_720 = "shorts_720"
    SHORTS_1080 = "shorts_1080"


RESOLUTION_PROFILES: dict[str, tuple[int, int, int]] = {
    ResolutionProfile.P720_24.value: (1280, 720, 24),
    ResolutionProfile.P1080_24.value: (1920, 1080, 24),
    ResolutionProfile.P720_30.value: (1280, 720, 30),
    ResolutionProfile.P1080_30.value: (1920, 1080, 30),
    ResolutionProfile.SHORTS_720.value: (720, 1280, 30),
    ResolutionProfile.SHORTS_1080.value: (1080, 1920, 30),
}


class VoiceRole(StrEnum):
    NARRATOR = "Narrator"
    MALE_LEAD = "MaleLead"
    FEMALE_LEAD = "FemaleLead"
    ELDER = "Elder"
    VILLAIN = "Villain"


class VoiceRegion(StrEnum):
    BAC = "bac"
    TRUNG = "trung"
    NAM = "nam"


class VoiceGender(StrEnum):
    MALE = "male"
    FEMALE = "female"
    NEUTRAL = "neutral"


class VoiceAgeGroup(StrEnum):
    CHILD = "child"
    YOUNG = "young"
    ADULT = "adult"
    ELDER = "elder"


class DialoguePromptMode(StrEnum):
    CLOSEUP_ONLY = "closeup_only"
    ALWAYS_SILENT = "always_silent"
    ALL_VISIBLE_SPEAKERS = "all_visible_speakers"


class SubtitleStyleName(StrEnum):
    XIANXIA_BOLD_OUTLINE = "xianxia_bold_outline"
    ROMANCE_WHITE_BOX = "romance_white_box"
    CINEMA_CLASSIC = "cinema_classic"


class BgmMood(StrEnum):
    XIANXIA_EPIC = "xianxia_epic"
    BATTLE_INTENSE = "battle_intense"
    ROMANTIC_SOFT = "romantic_soft"
    MYSTERY_DARK = "mystery_dark"


class SfxTag(StrEnum):
    THUNDER = "thunder"
    SWORD_SLASH = "sword_slash"
    AURA_BURST = "aura_burst"
    WAR_DRUM = "war_drum"
    BELL_CHIME = "bell_chime"
    HEARTH_FIRE_SOFT = "hearth_fire_soft"
    BAMBOO_WIND = "bamboo_wind"


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def get_resolution_dims(profile: str) -> tuple[int, int, int]:
    """Return (width, height, fps) for a resolution profile with safe 720p30 fallback."""
    return RESOLUTION_PROFILES.get(str(profile), (1280, 720, 30))


def _coerce_str(value: Any, default: str = "") -> str:
    if value is None:
        return default
    return str(value)


def _coerce_int(value: Any, default: int = 0) -> int:
    if value is None or value == "":
        return default
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _coerce_float(value: Any, default: float = 0.0) -> float:
    if value is None or value == "":
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _coerce_bool(value: Any, default: bool = False) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        lowered = value.strip().lower()
        if lowered in {"1", "true", "yes", "on"}:
            return True
        if lowered in {"0", "false", "no", "off"}:
            return False
    return bool(value)


def _coerce_str_list(value: Any, default: list[str] | None = None) -> list[str]:
    if value is None:
        return list(default) if default is not None else []
    if isinstance(value, (list, tuple)):
        return [str(item) for item in value if item is not None]
    return [str(value)]


def _coerce_str_dict(value: Any) -> dict[str, str]:
    if not isinstance(value, dict):
        return {}
    return {
        str(k): _coerce_str(v, "")
        for k, v in value.items()
        if k is not None and v is not None
    }


def _coerce_optional_int(value: Any) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _coerce_unit_range(value: Any, default: tuple[float, float]) -> tuple[float, float]:
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        lo = max(0.08, min(0.92, _coerce_float(value[0], default[0])))
        hi = max(0.08, min(0.92, _coerce_float(value[1], default[1])))
        if lo > hi:
            lo, hi = hi, lo
        return (round(lo, 4), round(hi, 4))
    return (
        max(0.08, min(0.92, float(default[0]))),
        max(0.08, min(0.92, float(default[1]))),
    )


@dataclass
class VideoTypeStyleProfile:
    video_type: str
    sample_count: int = 0
    source_refs: list[str] = field(default_factory=list)
    source_scripts: list[str] = field(default_factory=list)
    palette_hex: list[str] = field(default_factory=list)
    brightness_range: tuple[float, float] = (0.35, 0.55)
    saturation_range: tuple[float, float] = (0.30, 0.60)
    avg_cut_interval_sec: float = 4.25
    aspect_ratio: str = "16:9"
    camera_grammar_tokens: list[str] = field(default_factory=list)
    dialogue_density_wpm: float = 135.0
    scene_pacing_curve: list[str] = field(default_factory=list)
    genre_preset_id: str = "xianxia_3d_cg"
    updated_at: str = ""

    def __post_init__(self) -> None:
        self.brightness_range = _coerce_unit_range(self.brightness_range, (0.35, 0.55))
        self.saturation_range = _coerce_unit_range(self.saturation_range, (0.30, 0.60))
        self.avg_cut_interval_sec = max(1.5, min(15.0, float(self.avg_cut_interval_sec)))
        self.aspect_ratio = "9:16" if str(self.aspect_ratio).strip() == "9:16" else "16:9"
        if not self.updated_at:
            self.updated_at = utc_now_iso()

    def to_dict(self) -> dict[str, Any]:
        return {
            "video_type": self.video_type,
            "sample_count": int(self.sample_count),
            "source_refs": list(self.source_refs),
            "source_scripts": list(self.source_scripts),
            "palette_hex": list(self.palette_hex),
            "brightness_range": [float(self.brightness_range[0]), float(self.brightness_range[1])],
            "saturation_range": [float(self.saturation_range[0]), float(self.saturation_range[1])],
            "avg_cut_interval_sec": float(self.avg_cut_interval_sec),
            "aspect_ratio": self.aspect_ratio,
            "camera_grammar_tokens": list(self.camera_grammar_tokens),
            "dialogue_density_wpm": float(self.dialogue_density_wpm),
            "scene_pacing_curve": list(self.scene_pacing_curve),
            "genre_preset_id": self.genre_preset_id,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            video_type=_coerce_str(d.get("video_type"), "default_style") or "default_style",
            sample_count=max(0, _coerce_int(d.get("sample_count"), 0)),
            source_refs=_coerce_str_list(d.get("source_refs"), []),
            source_scripts=_coerce_str_list(d.get("source_scripts"), []),
            palette_hex=_coerce_str_list(d.get("palette_hex"), []),
            brightness_range=_coerce_unit_range(d.get("brightness_range"), (0.35, 0.55)),
            saturation_range=_coerce_unit_range(d.get("saturation_range"), (0.30, 0.60)),
            avg_cut_interval_sec=max(
                1.5, min(15.0, _coerce_float(d.get("avg_cut_interval_sec"), 4.25))
            ),
            aspect_ratio="9:16"
            if _coerce_str(d.get("aspect_ratio"), "16:9").strip() == "9:16"
            else "16:9",
            camera_grammar_tokens=_coerce_str_list(d.get("camera_grammar_tokens"), []),
            dialogue_density_wpm=max(0.0, _coerce_float(d.get("dialogue_density_wpm"), 135.0)),
            scene_pacing_curve=_coerce_str_list(d.get("scene_pacing_curve"), []),
            genre_preset_id=_coerce_str(d.get("genre_preset_id"), "xianxia_3d_cg") or "xianxia_3d_cg",
            updated_at=_coerce_str(d.get("updated_at"), utc_now_iso()),
        )


@dataclass
class AgeMilestone:
    from_tick: int = 0
    chronological_age: int = 18
    age_stage: str = VoiceAgeGroup.YOUNG.value
    visual_age_delta_en: str = ""
    vocal_pitch_semitones: float = 0.0
    vocal_cadence_rate: float = 1.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "from_tick": int(self.from_tick),
            "chronological_age": int(self.chronological_age),
            "age_stage": self.age_stage,
            "visual_age_delta_en": self.visual_age_delta_en,
            "vocal_pitch_semitones": float(self.vocal_pitch_semitones),
            "vocal_cadence_rate": float(self.vocal_cadence_rate),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        valid_stages = {a.value for a in VoiceAgeGroup}
        stage = _coerce_str(d.get("age_stage"), VoiceAgeGroup.YOUNG.value).strip()
        if stage not in valid_stages:
            stage = VoiceAgeGroup.YOUNG.value
        return cls(
            from_tick=_coerce_int(d.get("from_tick"), 0),
            chronological_age=max(0, _coerce_int(d.get("chronological_age"), 18)),
            age_stage=stage,
            visual_age_delta_en=_coerce_str(d.get("visual_age_delta_en"), ""),
            vocal_pitch_semitones=max(
                -12.0, min(12.0, _coerce_float(d.get("vocal_pitch_semitones"), 0.0))
            ),
            vocal_cadence_rate=max(
                0.5, min(2.0, _coerce_float(d.get("vocal_cadence_rate"), 1.0))
            ),
        )


@dataclass
class CharacterAgeTimeline:
    character_id: str
    milestones: list[AgeMilestone] = field(default_factory=list)

    def resolve_at_tick(self, effective_tick: int) -> AgeMilestone | None:
        if not self.milestones:
            return None
        ordered = sorted(self.milestones, key=lambda m: int(m.from_tick))
        tick_val = int(effective_tick)
        eligible = [m for m in ordered if int(m.from_tick) <= tick_val]
        return eligible[-1] if eligible else ordered[0]

    def to_dict(self) -> dict[str, Any]:
        return {
            "character_id": self.character_id,
            "milestones": [
                m.to_dict() if isinstance(m, AgeMilestone) else AgeMilestone.from_dict(m).to_dict()
                for m in self.milestones
            ],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        raw_ms = d.get("milestones")
        milestones: list[AgeMilestone] = []
        if isinstance(raw_ms, list):
            for item in raw_ms:
                if isinstance(item, AgeMilestone):
                    milestones.append(item)
                elif isinstance(item, dict):
                    milestones.append(AgeMilestone.from_dict(item))
        return cls(
            character_id=_coerce_str(d.get("character_id"), "char_unknown") or "char_unknown",
            milestones=milestones,
        )


@dataclass
class LocationEpoch:
    epoch_id: str
    location_base_id: str
    epoch_idx: int = 0
    structural_state: str = "pristine"
    delta_prompt_en: str = ""
    cumulative_marks: list[str] = field(default_factory=list)
    anchor_image_path: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "epoch_id": self.epoch_id,
            "location_base_id": self.location_base_id,
            "epoch_idx": int(self.epoch_idx),
            "structural_state": self.structural_state,
            "delta_prompt_en": self.delta_prompt_en,
            "cumulative_marks": list(self.cumulative_marks),
            "anchor_image_path": self.anchor_image_path,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        state = _coerce_str(d.get("structural_state"), "pristine").strip()
        if state not in STRUCTURAL_STATES:
            state = "pristine"
        return cls(
            epoch_id=_coerce_str(d.get("epoch_id"), "epoch_00") or "epoch_00",
            location_base_id=_coerce_str(d.get("location_base_id"), "loc_default") or "loc_default",
            epoch_idx=max(0, _coerce_int(d.get("epoch_idx"), 0)),
            structural_state=state,
            delta_prompt_en=_coerce_str(d.get("delta_prompt_en"), ""),
            cumulative_marks=_coerce_str_list(d.get("cumulative_marks"), []),
            anchor_image_path=_coerce_str(d.get("anchor_image_path"), ""),
        )


@dataclass
class InjuryRecord:
    state_id: str
    character_id: str
    limb_or_region: str
    condition: str = "intact"
    effective_from_tick: int = 0
    healed_at_tick: int | None = None
    regenerated_at_tick: int | None = None
    visual_prompt_override_en: str = ""
    forbidden_contradictions: list[str] = field(default_factory=list)

    def is_active_at(self, effective_tick: int) -> bool:
        tick_val = int(effective_tick)
        return (
            int(self.effective_from_tick) <= tick_val
            and (self.healed_at_tick is None or tick_val < int(self.healed_at_tick))
            and (self.regenerated_at_tick is None or tick_val < int(self.regenerated_at_tick))
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "state_id": self.state_id,
            "character_id": self.character_id,
            "limb_or_region": self.limb_or_region,
            "condition": self.condition,
            "effective_from_tick": int(self.effective_from_tick),
            "healed_at_tick": self.healed_at_tick,
            "regenerated_at_tick": self.regenerated_at_tick,
            "visual_prompt_override_en": self.visual_prompt_override_en,
            "forbidden_contradictions": list(self.forbidden_contradictions),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        cond = _coerce_str(d.get("condition"), "intact").strip()
        if cond not in INJURY_CONDITIONS:
            cond = "intact"
        return cls(
            state_id=_coerce_str(d.get("state_id"), "injury_01") or "injury_01",
            character_id=_coerce_str(d.get("character_id"), "char_unknown") or "char_unknown",
            limb_or_region=_coerce_str(d.get("limb_or_region"), "body") or "body",
            condition=cond,
            effective_from_tick=_coerce_int(d.get("effective_from_tick"), 0),
            healed_at_tick=_coerce_optional_int(d.get("healed_at_tick")),
            regenerated_at_tick=_coerce_optional_int(d.get("regenerated_at_tick")),
            visual_prompt_override_en=_coerce_str(d.get("visual_prompt_override_en"), ""),
            forbidden_contradictions=_coerce_str_list(d.get("forbidden_contradictions"), []),
        )


CharacterPhysicalState = InjuryRecord


@dataclass
class VoiceProfile:
    profile_id: str
    display_name: str
    region: str = VoiceRegion.BAC.value
    gender: str = VoiceGender.MALE.value
    age_group: str = VoiceAgeGroup.ADULT.value
    offline_backend: str = "sherpa_onnx"
    offline_model_hint: str = ""
    offline_speaker_id: int = 0
    offline_speed: float = 1.0
    offline_pitch_semitones: float = 0.0
    edge_voice: str = "vi-VN-NamMinhNeural"
    edge_rate: str = "+0%"
    edge_pitch: str = "+0Hz"

    def to_dict(self) -> dict[str, Any]:
        return {
            "profile_id": self.profile_id,
            "display_name": self.display_name,
            "region": self.region,
            "gender": self.gender,
            "age_group": self.age_group,
            "offline_backend": self.offline_backend,
            "offline_model_hint": self.offline_model_hint,
            "offline_speaker_id": int(self.offline_speaker_id),
            "offline_speed": float(self.offline_speed),
            "offline_pitch_semitones": float(self.offline_pitch_semitones),
            "edge_voice": self.edge_voice,
            "edge_rate": self.edge_rate,
            "edge_pitch": self.edge_pitch,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            profile_id=_coerce_str(d.get("profile_id"), "default_voice"),
            display_name=_coerce_str(d.get("display_name"), "Default Voice"),
            region=_coerce_str(d.get("region"), VoiceRegion.BAC.value) or VoiceRegion.BAC.value,
            gender=_coerce_str(d.get("gender"), VoiceGender.MALE.value) or VoiceGender.MALE.value,
            age_group=_coerce_str(d.get("age_group"), VoiceAgeGroup.ADULT.value) or VoiceAgeGroup.ADULT.value,
            offline_backend=_coerce_str(d.get("offline_backend"), "sherpa_onnx") or "sherpa_onnx",
            offline_model_hint=_coerce_str(d.get("offline_model_hint"), ""),
            offline_speaker_id=_coerce_int(d.get("offline_speaker_id"), 0),
            offline_speed=max(0.5, min(2.0, _coerce_float(d.get("offline_speed"), 1.0))),
            offline_pitch_semitones=max(-12.0, min(12.0, _coerce_float(d.get("offline_pitch_semitones"), 0.0))),
            edge_voice=_coerce_str(d.get("edge_voice"), "vi-VN-NamMinhNeural") or "vi-VN-NamMinhNeural",
            edge_rate=_coerce_str(d.get("edge_rate"), "+0%") or "+0%",
            edge_pitch=_coerce_str(d.get("edge_pitch"), "+0Hz") or "+0Hz",
        )


@dataclass
class GenrePreset:
    preset_id: str
    display_name: str
    description: str = ""
    palette_hex: list[str] = field(
        default_factory=lambda: ["#0d1321", "#1d2d44", "#3e5c76", "#f0a500", "#e0fbfc"]
    )
    avg_shot_sec: float = 4.5
    subtitle_style: str = SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value
    bgm_mood: str = BgmMood.XIANXIA_EPIC.value
    default_vfx: list[str] = field(default_factory=list)
    camera_style: str = "dynamic_parallax"
    visual_style_prompt: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "preset_id": self.preset_id,
            "display_name": self.display_name,
            "description": self.description,
            "palette_hex": list(self.palette_hex),
            "avg_shot_sec": float(self.avg_shot_sec),
            "subtitle_style": self.subtitle_style,
            "bgm_mood": self.bgm_mood,
            "default_vfx": list(self.default_vfx),
            "camera_style": self.camera_style,
            "visual_style_prompt": self.visual_style_prompt,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            preset_id=_coerce_str(d.get("preset_id"), "custom_preset"),
            display_name=_coerce_str(d.get("display_name"), "Custom Preset"),
            description=_coerce_str(d.get("description"), ""),
            palette_hex=_coerce_str_list(
                d.get("palette_hex"),
                ["#0d1321", "#1d2d44", "#3e5c76", "#f0a500", "#e0fbfc"],
            ),
            avg_shot_sec=_coerce_float(d.get("avg_shot_sec"), 4.5),
            subtitle_style=_coerce_str(
                d.get("subtitle_style"), SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value
            ),
            bgm_mood=_coerce_str(d.get("bgm_mood"), BgmMood.XIANXIA_EPIC.value),
            default_vfx=_coerce_str_list(d.get("default_vfx"), []),
            camera_style=_coerce_str(d.get("camera_style"), "dynamic_parallax"),
            visual_style_prompt=_coerce_str(d.get("visual_style_prompt"), ""),
        )


@dataclass
class RefAnalysisResult:
    source_path: str = ""
    duration_sec: float = 0.0
    width: int = 1280
    height: int = 720
    fps: float = 30.0
    video_codec: str = ""
    audio_codec: str = ""
    sampled_sec: float = 0.0
    estimated_cuts: int = 0
    avg_shot_sec: float = 4.5
    dominant_palette_hex: list[str] = field(default_factory=list)
    avg_brightness: float = 0.5
    avg_saturation: float = 0.5
    suggested_preset_id: str = "xianxia_3d_cg"
    recommended_subtitle_style: str = SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_path": self.source_path,
            "duration_sec": float(self.duration_sec),
            "width": int(self.width),
            "height": int(self.height),
            "fps": float(self.fps),
            "video_codec": self.video_codec,
            "audio_codec": self.audio_codec,
            "sampled_sec": float(self.sampled_sec),
            "estimated_cuts": int(self.estimated_cuts),
            "avg_shot_sec": float(self.avg_shot_sec),
            "dominant_palette_hex": list(self.dominant_palette_hex),
            "avg_brightness": float(self.avg_brightness),
            "avg_saturation": float(self.avg_saturation),
            "suggested_preset_id": self.suggested_preset_id,
            "recommended_subtitle_style": self.recommended_subtitle_style,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            source_path=_coerce_str(d.get("source_path"), ""),
            duration_sec=_coerce_float(d.get("duration_sec"), 0.0),
            width=_coerce_int(d.get("width"), 1280),
            height=_coerce_int(d.get("height"), 720),
            fps=_coerce_float(d.get("fps"), 30.0),
            video_codec=_coerce_str(d.get("video_codec"), ""),
            audio_codec=_coerce_str(d.get("audio_codec"), ""),
            sampled_sec=_coerce_float(d.get("sampled_sec"), 0.0),
            estimated_cuts=_coerce_int(d.get("estimated_cuts"), 0),
            avg_shot_sec=_coerce_float(d.get("avg_shot_sec"), 4.5),
            dominant_palette_hex=_coerce_str_list(d.get("dominant_palette_hex"), []),
            avg_brightness=_coerce_float(d.get("avg_brightness"), 0.5),
            avg_saturation=_coerce_float(d.get("avg_saturation"), 0.5),
            suggested_preset_id=_coerce_str(
                d.get("suggested_preset_id"), "xianxia_3d_cg"
            ),
            recommended_subtitle_style=_coerce_str(
                d.get("recommended_subtitle_style"),
                SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
            ),
        )


VISUAL_DNA_KEYS: tuple[str, ...] = (
    "age_gender",
    "face",
    "eyes_brows",
    "hair_ornament",
    "costume_layers",
    "weapon_artifact",
    "aura_color",
)


def _coerce_visual_dna_dict(value: Any) -> dict[str, str]:
    if value is None:
        return {}
    if isinstance(value, dict):
        return {str(k): _coerce_str(v, "") for k, v in value.items() if k is not None}
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return {}
        if text.startswith("{") and text.endswith("}"):
            try:
                parsed = json.loads(text)
                if isinstance(parsed, dict):
                    return {
                        str(k): _coerce_str(v, "")
                        for k, v in parsed.items()
                        if k is not None
                    }
            except json.JSONDecodeError:
                pass
        return {"summary": text}
    return {"summary": _coerce_str(value, "")}


@dataclass
class DialogueTurn:
    turn_index: int = 0
    speaker_id: str = "narrator"
    speaker_name: str = ""
    speaker_role: str = VoiceRole.NARRATOR.value
    text: str = ""
    voice_profile_id: str = ""
    emotion_tag: str = "neutral"
    pause_after_ms: int = 260
    speaking_in_reality: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "turn_index": int(self.turn_index),
            "speaker_id": self.speaker_id,
            "speaker_name": self.speaker_name,
            "speaker_role": self.speaker_role,
            "text": self.text,
            "voice_profile_id": self.voice_profile_id,
            "emotion_tag": self.emotion_tag,
            "pause_after_ms": max(0, int(self.pause_after_ms)),
            "speaking_in_reality": bool(self.speaking_in_reality),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            turn_index=max(0, _coerce_int(d.get("turn_index"), 0)),
            speaker_id=_coerce_str(d.get("speaker_id"), "narrator") or "narrator",
            speaker_name=_coerce_str(d.get("speaker_name"), ""),
            speaker_role=_coerce_str(d.get("speaker_role"), VoiceRole.NARRATOR.value) or VoiceRole.NARRATOR.value,
            text=_coerce_str(d.get("text"), ""),
            voice_profile_id=_coerce_str(d.get("voice_profile_id"), ""),
            emotion_tag=_coerce_str(d.get("emotion_tag"), "neutral") or "neutral",
            pause_after_ms=max(0, _coerce_int(d.get("pause_after_ms"), 260)),
            speaking_in_reality=_coerce_bool(d.get("speaking_in_reality"), True),
        )


@dataclass
class SceneCastPresence:
    char_id: str
    role_in_scene: str = "active"
    entrance_cue: str = ""
    exit_cue: str = ""
    squad_group: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "char_id": self.char_id,
            "role_in_scene": self.role_in_scene,
            "entrance_cue": self.entrance_cue,
            "exit_cue": self.exit_cue,
            "squad_group": self.squad_group,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            char_id=_coerce_str(d.get("char_id"), "char_unknown") or "char_unknown",
            role_in_scene=_coerce_str(d.get("role_in_scene"), "active") or "active",
            entrance_cue=_coerce_str(d.get("entrance_cue"), ""),
            exit_cue=_coerce_str(d.get("exit_cue"), ""),
            squad_group=_coerce_str(d.get("squad_group"), ""),
        )


@dataclass
class VoiceStateSnapshot:
    char_id: str
    timeline_tick: int = 0
    voice_profile_id: str = ""
    region: str = VoiceRegion.BAC.value
    age_stage: str = ""
    pitch_semitones: float = 0.0
    cadence_rate: float = 1.0
    voice_quality_tags: list[str] = field(default_factory=list)
    episode_num: int = 0
    scene_id: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "char_id": self.char_id,
            "timeline_tick": int(self.timeline_tick),
            "voice_profile_id": self.voice_profile_id,
            "region": self.region,
            "age_stage": self.age_stage,
            "pitch_semitones": float(self.pitch_semitones),
            "cadence_rate": float(self.cadence_rate),
            "voice_quality_tags": list(self.voice_quality_tags),
            "episode_num": int(self.episode_num),
            "scene_id": self.scene_id,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            char_id=_coerce_str(d.get("char_id"), "char_unknown") or "char_unknown",
            timeline_tick=_coerce_int(d.get("timeline_tick"), 0),
            voice_profile_id=_coerce_str(d.get("voice_profile_id"), ""),
            region=_coerce_str(d.get("region"), VoiceRegion.BAC.value) or VoiceRegion.BAC.value,
            age_stage=_coerce_str(d.get("age_stage"), ""),
            pitch_semitones=max(-12.0, min(12.0, _coerce_float(d.get("pitch_semitones"), 0.0))),
            cadence_rate=max(0.5, min(2.0, _coerce_float(d.get("cadence_rate"), 1.0))),
            voice_quality_tags=_coerce_str_list(d.get("voice_quality_tags"), []),
            episode_num=max(0, _coerce_int(d.get("episode_num"), 0)),
            scene_id=_coerce_str(d.get("scene_id"), ""),
        )


@dataclass
class SceneStateSnapshot:
    scene_id: str
    episode_num: int = 0
    timeline_tick: int = 0
    setting_key: str = ""
    location_epoch_id: str = ""
    active_characters: list[str] = field(default_factory=list)
    active_speakers: list[str] = field(default_factory=list)
    battlefield_alive_roster: list[str] = field(default_factory=list)
    battlefield_fallen_roster: list[str] = field(default_factory=list)
    battlefield_detached_roster: list[str] = field(default_factory=list)
    active_wardrobes: dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "scene_id": self.scene_id,
            "episode_num": int(self.episode_num),
            "timeline_tick": int(self.timeline_tick),
            "setting_key": self.setting_key,
            "location_epoch_id": self.location_epoch_id,
            "active_characters": list(self.active_characters),
            "active_speakers": list(self.active_speakers),
            "battlefield_alive_roster": list(self.battlefield_alive_roster),
            "battlefield_fallen_roster": list(self.battlefield_fallen_roster),
            "battlefield_detached_roster": list(self.battlefield_detached_roster),
            "active_wardrobes": dict(self.active_wardrobes),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            scene_id=_coerce_str(d.get("scene_id"), "scene_001") or "scene_001",
            episode_num=max(0, _coerce_int(d.get("episode_num"), 0)),
            timeline_tick=_coerce_int(d.get("timeline_tick"), 0),
            setting_key=_coerce_str(d.get("setting_key"), ""),
            location_epoch_id=_coerce_str(d.get("location_epoch_id"), ""),
            active_characters=_coerce_str_list(d.get("active_characters"), []),
            active_speakers=_coerce_str_list(d.get("active_speakers"), []),
            battlefield_alive_roster=_coerce_str_list(d.get("battlefield_alive_roster"), []),
            battlefield_fallen_roster=_coerce_str_list(d.get("battlefield_fallen_roster"), []),
            battlefield_detached_roster=_coerce_str_list(d.get("battlefield_detached_roster"), []),
            active_wardrobes=_coerce_str_dict(d.get("active_wardrobes")),
        )


@dataclass
class CharacterProfile:
    char_id: str
    name: str
    voice_role: str = VoiceRole.NARRATOR.value
    appearance_locked: str = ""
    outfit_locked: str = ""
    accent_color_hex: str = "#f0a500"
    seed: int = 42
    notes: str = ""
    portrait_path: str = ""
    visual_dna_en: dict[str, str] = field(default_factory=dict)
    identity_anchor_en: dict[str, str] = field(default_factory=dict)
    wardrobe_state_id: str = "default"
    identity_portrait_path: str = ""
    voice_profile_id: str = ""
    entity_type: str = "human"
    no_physical_interaction: bool = False
    restraint_rule: str = ""
    wardrobe_catalog: dict[str, str] = field(default_factory=dict)
    event_only_wardrobes: list[str] = field(default_factory=list)
    wardrobe_min_ticks: dict[str, int] = field(default_factory=dict)

    def resolve_wardrobe_prompt(self, wardrobe_state_id: str = "") -> str:
        w_id = _coerce_str(wardrobe_state_id, "").strip()
        if w_id and w_id in self.wardrobe_catalog:
            desc = _coerce_str(self.wardrobe_catalog.get(w_id), "").strip()
            if desc:
                return desc
        if self.wardrobe_state_id and self.wardrobe_state_id in self.wardrobe_catalog and not w_id:
            desc = _coerce_str(self.wardrobe_catalog.get(self.wardrobe_state_id), "").strip()
            if desc:
                return desc
        costume = _coerce_str(self.visual_dna_en.get("costume_layers"), "").strip()
        if costume:
            return costume
        return self.outfit_locked.strip()

    def visual_dna_prompt(self, wardrobe_state_id: str = "") -> str:
        w_id = _coerce_str(wardrobe_state_id, "").strip()
        override_costume = (
            _coerce_str(self.wardrobe_catalog.get(w_id), "").strip()
            if (w_id and w_id in self.wardrobe_catalog)
            else ""
        )
        parts: list[str] = []
        seen: set[str] = set()
        for key in VISUAL_DNA_KEYS:
            if key == "costume_layers" and override_costume:
                parts.append(override_costume)
                seen.add(key)
                continue
            val = _coerce_str(self.visual_dna_en.get(key), "").strip()
            if val:
                parts.append(val)
            seen.add(key)
        for key, raw_val in self.visual_dna_en.items():
            if key in seen:
                continue
            val = _coerce_str(raw_val, "").strip()
            if val:
                parts.append(val)
        if parts:
            if override_costume and "costume_layers" not in self.visual_dna_en and override_costume not in parts:
                parts.append(override_costume)
            return ", ".join(parts)
        outfit_str = override_costume or self.outfit_locked
        fallback = [
            part.strip()
            for part in (self.appearance_locked, outfit_str)
            if part and part.strip()
        ]
        return ", ".join(fallback)

    def identity_anchor_prompt(self) -> str:
        parts: list[str] = []
        seen: set[str] = set()
        for key in IDENTITY_ANCHOR_KEYS:
            val = _coerce_str(self.identity_anchor_en.get(key), "").strip()
            if val:
                parts.append(val)
            seen.add(key)
        for key, raw_val in self.identity_anchor_en.items():
            if key in seen:
                continue
            val = _coerce_str(raw_val, "").strip()
            if val:
                parts.append(val)
        if parts:
            return ", ".join(parts)
        dna_parts = [
            _coerce_str(self.visual_dna_en.get(k), "").strip()
            for k in ("age_gender", "face", "eyes_brows", "hair_ornament")
            if _coerce_str(self.visual_dna_en.get(k), "").strip()
        ]
        if dna_parts:
            return ", ".join(dna_parts)
        return self.appearance_locked.strip()

    def to_dict(self) -> dict[str, Any]:
        return {
            "char_id": self.char_id,
            "name": self.name,
            "voice_role": self.voice_role,
            "appearance_locked": self.appearance_locked,
            "outfit_locked": self.outfit_locked,
            "accent_color_hex": self.accent_color_hex,
            "seed": int(self.seed),
            "notes": self.notes,
            "portrait_path": self.portrait_path,
            "visual_dna_en": dict(self.visual_dna_en),
            "identity_anchor_en": dict(self.identity_anchor_en),
            "wardrobe_state_id": self.wardrobe_state_id,
            "identity_portrait_path": self.identity_portrait_path,
            "voice_profile_id": self.voice_profile_id,
            "entity_type": self.entity_type,
            "no_physical_interaction": bool(self.no_physical_interaction),
            "restraint_rule": self.restraint_rule,
            "wardrobe_catalog": dict(self.wardrobe_catalog),
            "event_only_wardrobes": list(self.event_only_wardrobes),
            "wardrobe_min_ticks": {str(k): int(v) for k, v in self.wardrobe_min_ticks.items()},
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        raw_min_ticks = d.get("wardrobe_min_ticks")
        min_ticks: dict[str, int] = {}
        if isinstance(raw_min_ticks, dict):
            for wk, wv in raw_min_ticks.items():
                w_str = _coerce_str(wk, "").strip()
                if w_str:
                    min_ticks[w_str] = _coerce_int(wv, 0)
        return cls(
            char_id=_coerce_str(d.get("char_id"), "char_unknown"),
            name=_coerce_str(d.get("name"), "Unknown"),
            voice_role=_coerce_str(d.get("voice_role"), VoiceRole.NARRATOR.value),
            appearance_locked=_coerce_str(d.get("appearance_locked"), ""),
            outfit_locked=_coerce_str(d.get("outfit_locked"), ""),
            accent_color_hex=_coerce_str(d.get("accent_color_hex"), "#f0a500"),
            seed=_coerce_int(d.get("seed"), 42),
            notes=_coerce_str(d.get("notes"), ""),
            portrait_path=_coerce_str(d.get("portrait_path"), ""),
            visual_dna_en=_coerce_visual_dna_dict(d.get("visual_dna_en")),
            identity_anchor_en=_coerce_visual_dna_dict(d.get("identity_anchor_en")),
            wardrobe_state_id=_coerce_str(d.get("wardrobe_state_id"), "default") or "default",
            identity_portrait_path=_coerce_str(d.get("identity_portrait_path"), ""),
            voice_profile_id=_coerce_str(d.get("voice_profile_id"), ""),
            entity_type=_coerce_str(d.get("entity_type"), "human") or "human",
            no_physical_interaction=_coerce_bool(d.get("no_physical_interaction"), False),
            restraint_rule=_coerce_str(d.get("restraint_rule"), ""),
            wardrobe_catalog=_coerce_str_dict(d.get("wardrobe_catalog")),
            event_only_wardrobes=_coerce_str_list(d.get("event_only_wardrobes"), []),
            wardrobe_min_ticks=min_ticks,
        )


@dataclass
class WorldBible:
    project_slug: str
    title: str = ""
    genre_id: str = "xianxia_3d_cg"
    world_rules: list[str] = field(default_factory=list)
    locations: dict[str, str] = field(default_factory=dict)
    characters: dict[str, CharacterProfile] = field(default_factory=dict)
    locked_at: str = ""
    location_epochs: dict[str, list[LocationEpoch]] = field(default_factory=dict)
    age_timelines: dict[str, CharacterAgeTimeline] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.locked_at:
            self.locked_at = utc_now_iso()

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_slug": self.project_slug,
            "title": self.title,
            "genre_id": self.genre_id,
            "world_rules": list(self.world_rules),
            "locations": dict(self.locations),
            "characters": {
                cid: (
                    prof.to_dict()
                    if isinstance(prof, CharacterProfile)
                    else CharacterProfile.from_dict(prof).to_dict()
                )
                for cid, prof in self.characters.items()
            },
            "locked_at": self.locked_at,
            "location_epochs": {
                loc_id: [
                    ep.to_dict() if isinstance(ep, LocationEpoch) else LocationEpoch.from_dict(ep).to_dict()
                    for ep in epochs
                ]
                for loc_id, epochs in self.location_epochs.items()
            },
            "age_timelines": {
                cid: (
                    tl.to_dict()
                    if isinstance(tl, CharacterAgeTimeline)
                    else CharacterAgeTimeline.from_dict(tl).to_dict()
                )
                for cid, tl in self.age_timelines.items()
            },
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        raw_locations = d.get("locations")
        locations: dict[str, str] = {}
        if isinstance(raw_locations, dict):
            locations = {str(k): _coerce_str(v) for k, v in raw_locations.items()}

        raw_chars = d.get("characters")
        characters: dict[str, CharacterProfile] = {}
        if isinstance(raw_chars, dict):
            for cid, cval in raw_chars.items():
                if isinstance(cval, CharacterProfile):
                    characters[str(cid)] = cval
                elif isinstance(cval, dict):
                    merged = dict(cval)
                    merged.setdefault("char_id", str(cid))
                    characters[str(cid)] = CharacterProfile.from_dict(merged)
        elif isinstance(raw_chars, list):
            for item in raw_chars:
                if isinstance(item, CharacterProfile):
                    characters[item.char_id] = item
                elif isinstance(item, dict):
                    prof = CharacterProfile.from_dict(item)
                    characters[prof.char_id] = prof

        raw_epochs = d.get("location_epochs")
        location_epochs: dict[str, list[LocationEpoch]] = {}
        if isinstance(raw_epochs, dict):
            for loc_id, ep_list in raw_epochs.items():
                if isinstance(ep_list, list):
                    parsed_epochs: list[LocationEpoch] = []
                    for item in ep_list:
                        if isinstance(item, LocationEpoch):
                            parsed_epochs.append(item)
                        elif isinstance(item, dict):
                            merged = dict(item)
                            merged.setdefault("location_base_id", str(loc_id))
                            parsed_epochs.append(LocationEpoch.from_dict(merged))
                    location_epochs[str(loc_id)] = parsed_epochs

        raw_timelines = d.get("age_timelines")
        age_timelines: dict[str, CharacterAgeTimeline] = {}
        if isinstance(raw_timelines, dict):
            for cid, tl_val in raw_timelines.items():
                if isinstance(tl_val, CharacterAgeTimeline):
                    age_timelines[str(cid)] = tl_val
                elif isinstance(tl_val, dict):
                    merged = dict(tl_val)
                    merged.setdefault("character_id", str(cid))
                    age_timelines[str(cid)] = CharacterAgeTimeline.from_dict(merged)

        return cls(
            project_slug=_coerce_str(d.get("project_slug"), "default_project"),
            title=_coerce_str(d.get("title"), ""),
            genre_id=_coerce_str(d.get("genre_id"), "xianxia_3d_cg"),
            world_rules=_coerce_str_list(d.get("world_rules"), []),
            locations=locations,
            characters=characters,
            locked_at=_coerce_str(d.get("locked_at"), utc_now_iso()),
            location_epochs=location_epochs,
            age_timelines=age_timelines,
        )


@dataclass
class SceneSubZone:
    sub_zone_id: str
    zone_type: str = "INT"
    display_name: str = ""
    empty_plate_prompt_en: str = ""
    empty_plate_path: str = ""

    def __post_init__(self) -> None:
        zt = str(self.zone_type or "INT").strip().upper()
        self.zone_type = "EXT" if zt == "EXT" else "INT"

    def to_dict(self) -> dict[str, Any]:
        return {
            "sub_zone_id": self.sub_zone_id,
            "zone_type": self.zone_type,
            "display_name": self.display_name,
            "empty_plate_prompt_en": self.empty_plate_prompt_en,
            "empty_plate_path": self.empty_plate_path,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            sub_zone_id=_coerce_str(d.get("sub_zone_id"), "main_zone") or "main_zone",
            zone_type=_coerce_str(d.get("zone_type"), "INT") or "INT",
            display_name=_coerce_str(d.get("display_name"), ""),
            empty_plate_prompt_en=_coerce_str(d.get("empty_plate_prompt_en"), ""),
            empty_plate_path=_coerce_str(d.get("empty_plate_path"), ""),
        )


@dataclass
class SceneFloorplan:
    axis_180_left_char_id: str = ""
    axis_180_right_char_id: str = ""
    eye_line_map: dict[str, str] = field(default_factory=dict)
    prop_progression: list[str] = field(default_factory=list)
    retired_props_by_state: dict[str, list[str]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        left_id = _coerce_str(self.axis_180_left_char_id, "").strip()
        right_id = _coerce_str(self.axis_180_right_char_id, "").strip()
        self.axis_180_left_char_id = left_id
        self.axis_180_right_char_id = right_id
        if left_id and left_id not in self.eye_line_map:
            self.eye_line_map[left_id] = "screen_right"
        if right_id and right_id not in self.eye_line_map:
            self.eye_line_map[right_id] = "screen_left"

    def screen_side_for(self, char_id: str) -> str:
        cid = _coerce_str(char_id, "").strip()
        if not cid:
            return ""
        if cid == self.axis_180_left_char_id:
            return "frame-left"
        if cid == self.axis_180_right_char_id:
            return "frame-right"
        eye = str(self.eye_line_map.get(cid) or "").strip().lower()
        if "right" in eye:
            return "frame-left"
        if "left" in eye:
            return "frame-right"
        return ""

    def eye_line_for(self, char_id: str) -> str:
        cid = _coerce_str(char_id, "").strip()
        if not cid:
            return ""
        if cid in self.eye_line_map:
            return str(self.eye_line_map[cid]).strip()
        if cid == self.axis_180_left_char_id:
            return "screen_right"
        if cid == self.axis_180_right_char_id:
            return "screen_left"
        return ""

    def retired_props_at(self, prop_state_id: str) -> list[str]:
        state = _coerce_str(prop_state_id, "").strip()
        if not state:
            return []
        retired: list[str] = []
        if self.prop_progression and state in self.prop_progression:
            idx = self.prop_progression.index(state)
            for s_key in self.prop_progression[: idx + 1]:
                for tok in self.retired_props_by_state.get(s_key, []):
                    if tok and tok not in retired:
                        retired.append(tok)
        else:
            for tok in self.retired_props_by_state.get(state, []):
                if tok and tok not in retired:
                    retired.append(tok)
        return retired

    def to_dict(self) -> dict[str, Any]:
        return {
            "axis_180_left_char_id": self.axis_180_left_char_id,
            "axis_180_right_char_id": self.axis_180_right_char_id,
            "eye_line_map": dict(self.eye_line_map),
            "prop_progression": list(self.prop_progression),
            "retired_props_by_state": {
                str(k): _coerce_str_list(v, [])
                for k, v in self.retired_props_by_state.items()
            },
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        raw_ret = d.get("retired_props_by_state")
        ret_map: dict[str, list[str]] = {}
        if isinstance(raw_ret, dict):
            for rk, rv in raw_ret.items():
                k_str = _coerce_str(rk, "").strip()
                if k_str:
                    ret_map[k_str] = _coerce_str_list(rv, [])
        return cls(
            axis_180_left_char_id=_coerce_str(d.get("axis_180_left_char_id"), ""),
            axis_180_right_char_id=_coerce_str(d.get("axis_180_right_char_id"), ""),
            eye_line_map=_coerce_str_dict(d.get("eye_line_map")),
            prop_progression=_coerce_str_list(d.get("prop_progression"), []),
            retired_props_by_state=ret_map,
        )


@dataclass
class CameraSetupSpec:
    setup_id: str
    sub_zone_id: str = ""
    focal_mm: int = 35
    support_mode: str = "tripod_locked"
    shot_scale: str = "MS"
    primary_char_id: str = ""
    visible_char_ids: list[str] = field(default_factory=list)
    framing_prompt_en: str = ""
    anchor_keyframe_path: str = ""
    current_anchor_keyframe_path: str = ""
    state_tag: str = ""
    camera_motion_style: str = ""

    def active_anchor_path(self) -> str:
        cur = _coerce_str(self.current_anchor_keyframe_path, "").strip()
        if cur and Path(cur).is_file():
            return cur
        return _coerce_str(self.anchor_keyframe_path, "").strip()

    def mutate_anchor(self, new_keyframe_path: str | Path, state_tag: str = "") -> None:
        p_str = _coerce_str(new_keyframe_path, "").strip()
        if p_str:
            self.current_anchor_keyframe_path = p_str
        if state_tag:
            self.state_tag = _coerce_str(state_tag, "").strip()

    def to_dict(self) -> dict[str, Any]:
        return {
            "setup_id": self.setup_id,
            "sub_zone_id": self.sub_zone_id,
            "focal_mm": int(self.focal_mm),
            "support_mode": self.support_mode,
            "shot_scale": self.shot_scale,
            "primary_char_id": self.primary_char_id,
            "visible_char_ids": list(self.visible_char_ids),
            "framing_prompt_en": self.framing_prompt_en,
            "anchor_keyframe_path": self.anchor_keyframe_path,
            "current_anchor_keyframe_path": self.current_anchor_keyframe_path,
            "state_tag": self.state_tag,
            "camera_motion_style": self.camera_motion_style,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        return cls(
            setup_id=_coerce_str(d.get("setup_id"), "SETUP_MASTER") or "SETUP_MASTER",
            sub_zone_id=_coerce_str(d.get("sub_zone_id"), ""),
            focal_mm=max(14, min(200, _coerce_int(d.get("focal_mm"), 35))),
            support_mode=_coerce_str(d.get("support_mode"), "tripod_locked") or "tripod_locked",
            shot_scale=_coerce_str(d.get("shot_scale"), "MS") or "MS",
            primary_char_id=_coerce_str(d.get("primary_char_id"), ""),
            visible_char_ids=_coerce_str_list(d.get("visible_char_ids"), []),
            framing_prompt_en=_coerce_str(d.get("framing_prompt_en"), ""),
            anchor_keyframe_path=_coerce_str(d.get("anchor_keyframe_path"), ""),
            current_anchor_keyframe_path=_coerce_str(d.get("current_anchor_keyframe_path"), ""),
            state_tag=_coerce_str(d.get("state_tag"), ""),
            camera_motion_style=_coerce_str(d.get("camera_motion_style"), ""),
        )


@dataclass
class ActingBeat:
    beat_id: str
    beat_index: int = 0
    beat_kind: str = "dialogue"
    turn_index: int | None = None
    speaker_id: str = ""
    speaker_name: str = ""
    speaker_role: str = ""
    dialogue_text: str = ""
    duration_sec: float = 3.5
    setup_id: str = ""
    sub_zone_id: str = ""
    transition_kind: str = TransitionKind.ANGLE_CUT.value
    prop_state: str = ""
    sfx_cues: list[str] = field(default_factory=list)
    action_delta_en: str = ""
    listener_reaction: bool = False
    bridge_role: str = ""
    causal_precondition: str = ""
    causal_postcondition: str = ""
    prop_mutations: dict[str, str] = field(default_factory=dict)
    emotion_directive_en: str = ""
    foley_offset_ms: int = 0
    camera_motion_style: str = ""
    post_action_keyframe_prompt_en: str = ""
    post_action_keyframe_path: str = ""
    mutates_setup_ids: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        bk = str(self.beat_kind or "dialogue").strip().lower()
        if bk == "causal_bridge":
            self.beat_kind = "silent_acting"
            if not self.bridge_role:
                self.bridge_role = "causal_bridge"
        else:
            self.beat_kind = "silent_acting" if bk == "silent_acting" else "dialogue"
        self.duration_sec = max(0.5, float(self.duration_sec or 3.5))
        self.foley_offset_ms = max(0, int(self.foley_offset_ms or 0))

    def to_dict(self) -> dict[str, Any]:
        return {
            "beat_id": self.beat_id,
            "beat_index": int(self.beat_index),
            "beat_kind": self.beat_kind,
            "turn_index": self.turn_index,
            "speaker_id": self.speaker_id,
            "speaker_name": self.speaker_name,
            "speaker_role": self.speaker_role,
            "dialogue_text": self.dialogue_text,
            "duration_sec": float(self.duration_sec),
            "setup_id": self.setup_id,
            "sub_zone_id": self.sub_zone_id,
            "transition_kind": self.transition_kind,
            "prop_state": self.prop_state,
            "sfx_cues": list(self.sfx_cues),
            "action_delta_en": self.action_delta_en,
            "listener_reaction": bool(self.listener_reaction),
            "bridge_role": self.bridge_role,
            "causal_precondition": self.causal_precondition,
            "causal_postcondition": self.causal_postcondition,
            "prop_mutations": dict(self.prop_mutations),
            "emotion_directive_en": self.emotion_directive_en,
            "foley_offset_ms": int(self.foley_offset_ms),
            "camera_motion_style": self.camera_motion_style,
            "post_action_keyframe_prompt_en": self.post_action_keyframe_prompt_en,
            "post_action_keyframe_path": self.post_action_keyframe_path,
            "mutates_setup_ids": list(self.mutates_setup_ids),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        b_idx = max(0, _coerce_int(d.get("beat_index"), 0))
        return cls(
            beat_id=_coerce_str(d.get("beat_id"), f"beat_{b_idx:02d}") or f"beat_{b_idx:02d}",
            beat_index=b_idx,
            beat_kind=_coerce_str(d.get("beat_kind"), "dialogue") or "dialogue",
            turn_index=_coerce_optional_int(d.get("turn_index")),
            speaker_id=_coerce_str(d.get("speaker_id"), ""),
            speaker_name=_coerce_str(d.get("speaker_name"), ""),
            speaker_role=_coerce_str(d.get("speaker_role"), ""),
            dialogue_text=_coerce_str(d.get("dialogue_text"), ""),
            duration_sec=max(0.5, _coerce_float(d.get("duration_sec"), 3.5)),
            setup_id=_coerce_str(d.get("setup_id"), ""),
            sub_zone_id=_coerce_str(d.get("sub_zone_id"), ""),
            transition_kind=_coerce_str(
                d.get("transition_kind"), TransitionKind.ANGLE_CUT.value
            )
            or TransitionKind.ANGLE_CUT.value,
            prop_state=_coerce_str(d.get("prop_state"), ""),
            sfx_cues=_coerce_str_list(d.get("sfx_cues"), []),
            action_delta_en=_coerce_str(d.get("action_delta_en"), ""),
            listener_reaction=_coerce_bool(d.get("listener_reaction"), False),
            bridge_role=_coerce_str(d.get("bridge_role"), ""),
            causal_precondition=_coerce_str(d.get("causal_precondition"), ""),
            causal_postcondition=_coerce_str(d.get("causal_postcondition"), ""),
            prop_mutations=_coerce_str_dict(d.get("prop_mutations")),
            emotion_directive_en=_coerce_str(d.get("emotion_directive_en"), ""),
            foley_offset_ms=max(0, _coerce_int(d.get("foley_offset_ms"), 0)),
            camera_motion_style=_coerce_str(d.get("camera_motion_style"), ""),
            post_action_keyframe_prompt_en=_coerce_str(d.get("post_action_keyframe_prompt_en"), ""),
            post_action_keyframe_path=_coerce_str(d.get("post_action_keyframe_path"), ""),
            mutates_setup_ids=_coerce_str_list(d.get("mutates_setup_ids"), []),
        )


@dataclass
class ShotSpec:
    shot_id: str
    scene_id: str
    shot_index: int = 1
    shot_type: str = ShotType.DIALOGUE_SPEAKING.value
    duration_sec: float = 4.0
    audio_slice_start: float = 0.0
    audio_slice_end: float = 4.0
    actor_motion_prompt: str = ""
    environment_motion_prompt: str = ""
    camera_prompt: str = ""
    chain_from_prev_last_frame: bool = False
    dialogue_text: str = ""
    speaker_role: str = VoiceRole.NARRATOR.value
    speaker_name: str = "Narrator"
    setting_key: str = "spirit_tree"
    characters_present: list[str] = field(default_factory=list)
    visual_source_tier: str = ""
    visual_asset_path: str = ""
    first_frame_path: str = ""
    spoken_in_flow_prompt: bool = False
    blocking_mode: str = "offscreen_narration"
    camera_blocking: str = ""
    gaze_target: str = ""
    motion_bridge_cue: str = ""
    overlap_pad_ms: int = 0
    scene_cut_reset: bool = False
    character_wardrobe_overrides: dict[str, str] = field(default_factory=dict)
    defect_reason: str = ""
    setup_id: str = ""
    sub_zone_id: str = ""
    transition_kind: str = ""
    flow_job_mode: str = ""
    end_frame_path: str = ""
    prop_state_id: str = ""
    action_delta_en: str = ""
    speaker_id: str = ""
    emotion_directive_en: str = ""
    foley_cues_timed: list[dict[str, Any]] = field(default_factory=list)
    mutates_setup_ids: list[str] = field(default_factory=list)
    post_action_state_tag: str = ""
    preserve_veo_ambience: bool = False
    camera_motion_style: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "shot_id": self.shot_id,
            "scene_id": self.scene_id,
            "shot_index": int(self.shot_index),
            "shot_type": self.shot_type,
            "duration_sec": float(self.duration_sec),
            "audio_slice_start": float(self.audio_slice_start),
            "audio_slice_end": float(self.audio_slice_end),
            "actor_motion_prompt": self.actor_motion_prompt,
            "environment_motion_prompt": self.environment_motion_prompt,
            "camera_prompt": self.camera_prompt,
            "chain_from_prev_last_frame": bool(self.chain_from_prev_last_frame),
            "dialogue_text": self.dialogue_text,
            "speaker_role": self.speaker_role,
            "speaker_name": self.speaker_name,
            "setting_key": self.setting_key,
            "characters_present": list(self.characters_present),
            "visual_source_tier": self.visual_source_tier,
            "visual_asset_path": self.visual_asset_path,
            "first_frame_path": self.first_frame_path,
            "spoken_in_flow_prompt": bool(self.spoken_in_flow_prompt),
            "blocking_mode": self.blocking_mode,
            "camera_blocking": self.camera_blocking,
            "gaze_target": self.gaze_target,
            "motion_bridge_cue": self.motion_bridge_cue,
            "overlap_pad_ms": max(0, min(250, int(self.overlap_pad_ms))),
            "scene_cut_reset": bool(self.scene_cut_reset),
            "character_wardrobe_overrides": dict(self.character_wardrobe_overrides),
            "defect_reason": self.defect_reason,
            "setup_id": self.setup_id,
            "sub_zone_id": self.sub_zone_id,
            "transition_kind": self.transition_kind,
            "flow_job_mode": self.flow_job_mode,
            "end_frame_path": self.end_frame_path,
            "prop_state_id": self.prop_state_id,
            "action_delta_en": self.action_delta_en,
            "speaker_id": self.speaker_id,
            "emotion_directive_en": self.emotion_directive_en,
            "foley_cues_timed": [dict(item) for item in self.foley_cues_timed if isinstance(item, dict)],
            "mutates_setup_ids": list(self.mutates_setup_ids),
            "post_action_state_tag": self.post_action_state_tag,
            "preserve_veo_ambience": bool(self.preserve_veo_ambience),
            "camera_motion_style": self.camera_motion_style,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        idx = max(1, _coerce_int(d.get("shot_index"), 1))
        scene_id = _coerce_str(d.get("scene_id"), "scene_001")
        shot_id = _coerce_str(d.get("shot_id"), f"{scene_id}_shot_{idx:02d}")
        dur = max(0.1, _coerce_float(d.get("duration_sec"), 4.0))
        a_start = max(0.0, _coerce_float(d.get("audio_slice_start"), 0.0))
        a_end_raw = d.get("audio_slice_end")
        a_end = (
            max(a_start, _coerce_float(a_end_raw, a_start + dur))
            if a_end_raw is not None
            else round(a_start + dur, 3)
        )
        raw_fct = d.get("foley_cues_timed")
        foley_cues_timed: list[dict[str, Any]] = []
        if isinstance(raw_fct, list):
            for item in raw_fct:
                if isinstance(item, dict) and item.get("tag"):
                    foley_cues_timed.append(
                        {
                            "tag": _coerce_str(item.get("tag"), "").strip(),
                            "offset_ms": max(0, _coerce_int(item.get("offset_ms"), 0)),
                            "gain": max(0.0, min(2.0, _coerce_float(item.get("gain"), 0.55))),
                        }
                    )
        return cls(
            shot_id=shot_id,
            scene_id=scene_id,
            shot_index=idx,
            shot_type=_coerce_str(d.get("shot_type"), ShotType.DIALOGUE_SPEAKING.value),
            duration_sec=dur,
            audio_slice_start=a_start,
            audio_slice_end=a_end,
            actor_motion_prompt=_coerce_str(d.get("actor_motion_prompt"), ""),
            environment_motion_prompt=_coerce_str(d.get("environment_motion_prompt"), ""),
            camera_prompt=_coerce_str(d.get("camera_prompt"), ""),
            chain_from_prev_last_frame=_coerce_bool(d.get("chain_from_prev_last_frame"), False),
            dialogue_text=_coerce_str(d.get("dialogue_text"), ""),
            speaker_role=_coerce_str(d.get("speaker_role"), VoiceRole.NARRATOR.value),
            speaker_name=_coerce_str(d.get("speaker_name"), "Narrator"),
            setting_key=_coerce_str(d.get("setting_key"), "spirit_tree"),
            characters_present=_coerce_str_list(d.get("characters_present"), []),
            visual_source_tier=_coerce_str(d.get("visual_source_tier"), ""),
            visual_asset_path=_coerce_str(d.get("visual_asset_path"), ""),
            first_frame_path=_coerce_str(d.get("first_frame_path"), ""),
            spoken_in_flow_prompt=_coerce_bool(d.get("spoken_in_flow_prompt"), False),
            blocking_mode=_coerce_str(d.get("blocking_mode"), "offscreen_narration") or "offscreen_narration",
            camera_blocking=_coerce_str(d.get("camera_blocking"), ""),
            gaze_target=_coerce_str(d.get("gaze_target"), ""),
            motion_bridge_cue=_coerce_str(d.get("motion_bridge_cue"), ""),
            overlap_pad_ms=max(0, min(250, _coerce_int(d.get("overlap_pad_ms"), 0))),
            scene_cut_reset=_coerce_bool(d.get("scene_cut_reset"), False),
            character_wardrobe_overrides=_coerce_str_dict(d.get("character_wardrobe_overrides")),
            defect_reason=_coerce_str(d.get("defect_reason"), ""),
            setup_id=_coerce_str(d.get("setup_id"), ""),
            sub_zone_id=_coerce_str(d.get("sub_zone_id"), ""),
            transition_kind=_coerce_str(d.get("transition_kind"), ""),
            flow_job_mode=_coerce_str(d.get("flow_job_mode"), ""),
            end_frame_path=_coerce_str(d.get("end_frame_path"), ""),
            prop_state_id=_coerce_str(d.get("prop_state_id"), ""),
            action_delta_en=_coerce_str(d.get("action_delta_en"), ""),
            speaker_id=_coerce_str(d.get("speaker_id"), ""),
            emotion_directive_en=_coerce_str(d.get("emotion_directive_en"), ""),
            foley_cues_timed=foley_cues_timed,
            mutates_setup_ids=_coerce_str_list(d.get("mutates_setup_ids"), []),
            post_action_state_tag=_coerce_str(d.get("post_action_state_tag"), ""),
            preserve_veo_ambience=_coerce_bool(d.get("preserve_veo_ambience"), False),
            camera_motion_style=_coerce_str(d.get("camera_motion_style"), ""),
        )


@dataclass
class SceneSpec:
    scene_id: str
    scene_index: int = 1
    scene_tier: str = SceneTier.TIER_B.value
    setting_key: str = "spirit_tree"
    speaker_role: str = VoiceRole.NARRATOR.value
    speaker_name: str = "Narrator"
    narration_text: str = ""
    subtitle_text: str = ""
    visual_prompt: str = ""
    characters_present: list[str] = field(default_factory=list)
    camera_motion: str = "zoom_in"
    vfx_effects: list[str] = field(default_factory=list)
    sfx_cues: list[str] = field(default_factory=list)
    bgm_mood: str = BgmMood.XIANXIA_EPIC.value
    target_duration_sec: float = 12.0
    measured_audio_sec: float = 0.0
    visual_source_tier: str = ""
    visual_asset_path: str = ""
    image_prompt_en: str = ""
    video_prompt_en: str = ""
    depth_map_path: str = ""
    shots: list[ShotSpec] = field(default_factory=list)
    timeline_tick: int = 0
    flashback_target_tick: int | None = None
    is_flashback: bool = False
    location_epoch_id: str = ""
    active_speakers: list[str] = field(default_factory=list)
    cast_presence: list[SceneCastPresence] = field(default_factory=list)
    dialogue_turns: list[DialogueTurn] = field(default_factory=list)
    battlefield_alive_roster: list[str] = field(default_factory=list)
    battlefield_fallen_roster: list[str] = field(default_factory=list)
    battlefield_detached_roster: list[str] = field(default_factory=list)
    persisted_voice_states: dict[str, VoiceStateSnapshot] = field(default_factory=dict)
    persisted_age_stages: dict[str, str] = field(default_factory=dict)
    character_wardrobe_overrides: dict[str, str] = field(default_factory=dict)
    floorplan: SceneFloorplan | None = None
    sub_zones: list[SceneSubZone] = field(default_factory=list)
    camera_setups: list[CameraSetupSpec] = field(default_factory=list)
    acting_beats: list[ActingBeat] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.subtitle_text and self.narration_text:
            self.subtitle_text = self.narration_text

    def to_dict(self) -> dict[str, Any]:
        return {
            "scene_id": self.scene_id,
            "scene_index": int(self.scene_index),
            "scene_tier": self.scene_tier,
            "setting_key": self.setting_key,
            "speaker_role": self.speaker_role,
            "speaker_name": self.speaker_name,
            "narration_text": self.narration_text,
            "subtitle_text": self.subtitle_text,
            "visual_prompt": self.visual_prompt,
            "characters_present": list(self.characters_present),
            "camera_motion": self.camera_motion,
            "vfx_effects": list(self.vfx_effects),
            "sfx_cues": list(self.sfx_cues),
            "bgm_mood": self.bgm_mood,
            "target_duration_sec": float(self.target_duration_sec),
            "measured_audio_sec": float(self.measured_audio_sec),
            "visual_source_tier": self.visual_source_tier,
            "visual_asset_path": self.visual_asset_path,
            "image_prompt_en": self.image_prompt_en,
            "video_prompt_en": self.video_prompt_en,
            "depth_map_path": self.depth_map_path,
            "shots": [
                s.to_dict() if isinstance(s, ShotSpec) else ShotSpec.from_dict(s).to_dict()
                for s in self.shots
            ],
            "timeline_tick": int(self.timeline_tick),
            "flashback_target_tick": self.flashback_target_tick,
            "is_flashback": bool(self.is_flashback),
            "location_epoch_id": self.location_epoch_id,
            "active_speakers": list(self.active_speakers),
            "cast_presence": [
                cp.to_dict()
                if isinstance(cp, SceneCastPresence)
                else SceneCastPresence.from_dict(cp).to_dict()
                for cp in self.cast_presence
            ],
            "dialogue_turns": [
                dt.to_dict()
                if isinstance(dt, DialogueTurn)
                else DialogueTurn.from_dict(dt).to_dict()
                for dt in self.dialogue_turns
            ],
            "battlefield_alive_roster": list(self.battlefield_alive_roster),
            "battlefield_fallen_roster": list(self.battlefield_fallen_roster),
            "battlefield_detached_roster": list(self.battlefield_detached_roster),
            "persisted_voice_states": {
                cid: (
                    vs.to_dict()
                    if isinstance(vs, VoiceStateSnapshot)
                    else VoiceStateSnapshot.from_dict(vs).to_dict()
                )
                for cid, vs in self.persisted_voice_states.items()
            },
            "persisted_age_stages": dict(self.persisted_age_stages),
            "character_wardrobe_overrides": dict(self.character_wardrobe_overrides),
            "floorplan": (
                self.floorplan.to_dict()
                if isinstance(self.floorplan, SceneFloorplan)
                else (SceneFloorplan.from_dict(self.floorplan).to_dict() if isinstance(self.floorplan, dict) else None)
            ),
            "sub_zones": [
                sz.to_dict() if isinstance(sz, SceneSubZone) else SceneSubZone.from_dict(sz).to_dict()
                for sz in self.sub_zones
            ],
            "camera_setups": [
                cs.to_dict() if isinstance(cs, CameraSetupSpec) else CameraSetupSpec.from_dict(cs).to_dict()
                for cs in self.camera_setups
            ],
            "acting_beats": [
                ab.to_dict() if isinstance(ab, ActingBeat) else ActingBeat.from_dict(ab).to_dict()
                for ab in self.acting_beats
            ],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        idx = _coerce_int(d.get("scene_index"), 1)
        scene_id = _coerce_str(d.get("scene_id"), f"scene_{idx:03d}")
        narration = _coerce_str(d.get("narration_text"), "")
        subtitle = _coerce_str(d.get("subtitle_text"), "")
        if not subtitle and narration:
            subtitle = narration
        raw_shots = d.get("shots")
        shots: list[ShotSpec] = []
        if isinstance(raw_shots, list):
            for s_idx, item in enumerate(raw_shots, start=1):
                if isinstance(item, ShotSpec):
                    shots.append(item)
                elif isinstance(item, dict):
                    merged = dict(item)
                    merged.setdefault("scene_id", scene_id)
                    merged.setdefault("shot_index", s_idx)
                    merged.setdefault("shot_id", f"{scene_id}_shot_{s_idx:02d}")
                    shots.append(ShotSpec.from_dict(merged))

        raw_cp = d.get("cast_presence")
        cast_presence: list[SceneCastPresence] = []
        if isinstance(raw_cp, list):
            for item in raw_cp:
                if isinstance(item, SceneCastPresence):
                    cast_presence.append(item)
                elif isinstance(item, dict):
                    cast_presence.append(SceneCastPresence.from_dict(item))

        raw_turns = d.get("dialogue_turns")
        dialogue_turns: list[DialogueTurn] = []
        if isinstance(raw_turns, list):
            for t_idx, item in enumerate(raw_turns):
                if isinstance(item, DialogueTurn):
                    dialogue_turns.append(item)
                elif isinstance(item, dict):
                    merged_t = dict(item)
                    merged_t.setdefault("turn_index", t_idx)
                    dialogue_turns.append(DialogueTurn.from_dict(merged_t))

        raw_pvs = d.get("persisted_voice_states")
        persisted_voice_states: dict[str, VoiceStateSnapshot] = {}
        if isinstance(raw_pvs, dict):
            for cid, vs_val in raw_pvs.items():
                if isinstance(vs_val, VoiceStateSnapshot):
                    persisted_voice_states[str(cid)] = vs_val
                elif isinstance(vs_val, dict):
                    merged_vs = dict(vs_val)
                    merged_vs.setdefault("char_id", str(cid))
                    persisted_voice_states[str(cid)] = VoiceStateSnapshot.from_dict(merged_vs)

        raw_fp = d.get("floorplan")
        floorplan: SceneFloorplan | None = None
        if isinstance(raw_fp, SceneFloorplan):
            floorplan = raw_fp
        elif isinstance(raw_fp, dict) and raw_fp:
            floorplan = SceneFloorplan.from_dict(raw_fp)

        raw_sz = d.get("sub_zones")
        sub_zones: list[SceneSubZone] = []
        if isinstance(raw_sz, list):
            for item in raw_sz:
                if isinstance(item, SceneSubZone):
                    sub_zones.append(item)
                elif isinstance(item, dict):
                    sub_zones.append(SceneSubZone.from_dict(item))

        raw_cs = d.get("camera_setups")
        camera_setups: list[CameraSetupSpec] = []
        if isinstance(raw_cs, list):
            for item in raw_cs:
                if isinstance(item, CameraSetupSpec):
                    camera_setups.append(item)
                elif isinstance(item, dict):
                    camera_setups.append(CameraSetupSpec.from_dict(item))

        raw_ab = d.get("acting_beats")
        acting_beats: list[ActingBeat] = []
        if isinstance(raw_ab, list):
            for b_idx, item in enumerate(raw_ab):
                if isinstance(item, ActingBeat):
                    acting_beats.append(item)
                elif isinstance(item, dict):
                    merged_b = dict(item)
                    merged_b.setdefault("beat_index", b_idx)
                    acting_beats.append(ActingBeat.from_dict(merged_b))

        return cls(
            scene_id=scene_id,
            scene_index=idx,
            scene_tier=_coerce_str(d.get("scene_tier"), SceneTier.TIER_B.value),
            setting_key=_coerce_str(d.get("setting_key"), "spirit_tree"),
            speaker_role=_coerce_str(d.get("speaker_role"), VoiceRole.NARRATOR.value),
            speaker_name=_coerce_str(d.get("speaker_name"), "Narrator"),
            narration_text=narration,
            subtitle_text=subtitle,
            visual_prompt=_coerce_str(d.get("visual_prompt"), ""),
            characters_present=_coerce_str_list(d.get("characters_present"), []),
            camera_motion=_coerce_str(d.get("camera_motion"), "zoom_in"),
            vfx_effects=_coerce_str_list(d.get("vfx_effects"), []),
            sfx_cues=_coerce_str_list(d.get("sfx_cues"), []),
            bgm_mood=_coerce_str(d.get("bgm_mood"), BgmMood.XIANXIA_EPIC.value),
            target_duration_sec=_coerce_float(d.get("target_duration_sec"), 12.0),
            measured_audio_sec=_coerce_float(d.get("measured_audio_sec"), 0.0),
            visual_source_tier=_coerce_str(d.get("visual_source_tier"), ""),
            visual_asset_path=_coerce_str(d.get("visual_asset_path"), ""),
            image_prompt_en=_coerce_str(d.get("image_prompt_en"), ""),
            video_prompt_en=_coerce_str(d.get("video_prompt_en"), ""),
            depth_map_path=_coerce_str(d.get("depth_map_path"), ""),
            shots=shots,
            timeline_tick=_coerce_int(d.get("timeline_tick"), 0),
            flashback_target_tick=_coerce_optional_int(d.get("flashback_target_tick")),
            is_flashback=_coerce_bool(d.get("is_flashback"), False),
            location_epoch_id=_coerce_str(d.get("location_epoch_id"), ""),
            active_speakers=_coerce_str_list(d.get("active_speakers"), []),
            cast_presence=cast_presence,
            dialogue_turns=dialogue_turns,
            battlefield_alive_roster=_coerce_str_list(d.get("battlefield_alive_roster"), []),
            battlefield_fallen_roster=_coerce_str_list(d.get("battlefield_fallen_roster"), []),
            battlefield_detached_roster=_coerce_str_list(d.get("battlefield_detached_roster"), []),
            persisted_voice_states=persisted_voice_states,
            persisted_age_stages=_coerce_str_dict(d.get("persisted_age_stages")),
            character_wardrobe_overrides=_coerce_str_dict(d.get("character_wardrobe_overrides")),
            floorplan=floorplan,
            sub_zones=sub_zones,
            camera_setups=camera_setups,
            acting_beats=acting_beats,
        )


@dataclass
class EpisodePlan:
    episode_num: int = 1
    episode_code: str = ""
    title: str = ""
    synopsis: str = ""
    bgm_mood: str = BgmMood.XIANXIA_EPIC.value
    scenes: list[SceneSpec] = field(default_factory=list)
    created_at: str = ""
    workflow_stage: str = "pass4_locked"
    timeline_tick: int = 0
    is_flashback: bool = False

    def __post_init__(self) -> None:
        if not self.episode_code:
            self.episode_code = f"ep_{int(self.episode_num):03d}"
        if not self.created_at:
            self.created_at = utc_now_iso()
        if not self.workflow_stage or self.workflow_stage not in WORKFLOW_STAGES:
            self.workflow_stage = "pass4_locked"

    def to_dict(self) -> dict[str, Any]:
        return {
            "episode_num": int(self.episode_num),
            "episode_code": self.episode_code,
            "title": self.title,
            "synopsis": self.synopsis,
            "bgm_mood": self.bgm_mood,
            "scenes": [
                s.to_dict() if isinstance(s, SceneSpec) else SceneSpec.from_dict(s).to_dict()
                for s in self.scenes
            ],
            "created_at": self.created_at,
            "workflow_stage": self.workflow_stage,
            "timeline_tick": int(self.timeline_tick),
            "is_flashback": bool(self.is_flashback),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        ep_num = _coerce_int(d.get("episode_num"), 1)
        ep_code = _coerce_str(d.get("episode_code"), f"ep_{ep_num:03d}")
        raw_scenes = d.get("scenes")
        scenes: list[SceneSpec] = []
        if isinstance(raw_scenes, list):
            for i, item in enumerate(raw_scenes, start=1):
                if isinstance(item, SceneSpec):
                    scenes.append(item)
                elif isinstance(item, dict):
                    merged = dict(item)
                    merged.setdefault("scene_index", i)
                    merged.setdefault("scene_id", f"scene_{i:03d}")
                    scenes.append(SceneSpec.from_dict(merged))
        wf_stage = _coerce_str(d.get("workflow_stage"), "pass4_locked").strip()
        if wf_stage not in WORKFLOW_STAGES:
            wf_stage = "pass4_locked"
        return cls(
            episode_num=ep_num,
            episode_code=ep_code,
            title=_coerce_str(d.get("title"), f"Episode {ep_num}"),
            synopsis=_coerce_str(d.get("synopsis"), ""),
            bgm_mood=_coerce_str(d.get("bgm_mood"), BgmMood.XIANXIA_EPIC.value),
            scenes=scenes,
            created_at=_coerce_str(d.get("created_at"), utc_now_iso()),
            workflow_stage=wf_stage,
            timeline_tick=_coerce_int(d.get("timeline_tick"), 0),
            is_flashback=_coerce_bool(d.get("is_flashback"), False),
        )


@dataclass
class StoryMemory:
    project_slug: str
    episode_summaries: list[dict[str, Any]] = field(default_factory=list)
    active_threads: list[str] = field(default_factory=list)
    character_states: dict[str, str] = field(default_factory=dict)
    updated_at: str = ""
    physical_states: dict[str, list[InjuryRecord]] = field(default_factory=dict)
    age_stages: dict[str, str] = field(default_factory=dict)
    scene_states: dict[str, SceneStateSnapshot] = field(default_factory=dict)
    voice_states: dict[str, VoiceStateSnapshot] = field(default_factory=dict)
    voice_history: list[VoiceStateSnapshot] = field(default_factory=list)
    age_snapshots: dict[str, dict[int, str]] = field(default_factory=dict)
    battlefield_roster_state: dict[str, list[str]] = field(
        default_factory=lambda: {"alive": [], "fallen": [], "detached": []}
    )
    wardrobe_states: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.updated_at:
            self.updated_at = utc_now_iso()
        if not isinstance(self.battlefield_roster_state, dict):
            self.battlefield_roster_state = {"alive": [], "fallen": [], "detached": []}
        else:
            for k in ("alive", "fallen", "detached"):
                self.battlefield_roster_state.setdefault(k, [])

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_slug": self.project_slug,
            "episode_summaries": [
                dict(item) for item in self.episode_summaries if isinstance(item, dict)
            ],
            "active_threads": list(self.active_threads),
            "character_states": dict(self.character_states),
            "updated_at": self.updated_at,
            "physical_states": {
                cid: [
                    rec.to_dict() if isinstance(rec, InjuryRecord) else InjuryRecord.from_dict(rec).to_dict()
                    for rec in records
                ]
                for cid, records in self.physical_states.items()
            },
            "age_stages": dict(self.age_stages),
            "scene_states": {
                key: (
                    snap.to_dict()
                    if isinstance(snap, SceneStateSnapshot)
                    else SceneStateSnapshot.from_dict(snap).to_dict()
                )
                for key, snap in self.scene_states.items()
            },
            "voice_states": {
                cid: (
                    vs.to_dict()
                    if isinstance(vs, VoiceStateSnapshot)
                    else VoiceStateSnapshot.from_dict(vs).to_dict()
                )
                for cid, vs in self.voice_states.items()
            },
            "voice_history": [
                vs.to_dict()
                if isinstance(vs, VoiceStateSnapshot)
                else VoiceStateSnapshot.from_dict(vs).to_dict()
                for vs in self.voice_history
            ],
            "age_snapshots": {
                str(cid): {int(k): str(v) for k, v in ticks.items()}
                for cid, ticks in self.age_snapshots.items()
                if isinstance(ticks, dict)
            },
            "battlefield_roster_state": {
                str(k): _coerce_str_list(v, [])
                for k, v in self.battlefield_roster_state.items()
            },
            "wardrobe_states": dict(self.wardrobe_states),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        raw_summaries = d.get("episode_summaries")
        summaries: list[dict[str, Any]] = []
        if isinstance(raw_summaries, list):
            for item in raw_summaries:
                if isinstance(item, dict):
                    summaries.append(dict(item))
        raw_states = d.get("character_states")
        states: dict[str, str] = {}
        if isinstance(raw_states, dict):
            states = {str(k): _coerce_str(v) for k, v in raw_states.items()}
        raw_phys = d.get("physical_states")
        physical_states: dict[str, list[InjuryRecord]] = {}
        if isinstance(raw_phys, dict):
            for cid, rec_list in raw_phys.items():
                if isinstance(rec_list, list):
                    parsed_recs: list[InjuryRecord] = []
                    for item in rec_list:
                        if isinstance(item, InjuryRecord):
                            parsed_recs.append(item)
                        elif isinstance(item, dict):
                            merged = dict(item)
                            merged.setdefault("character_id", str(cid))
                            parsed_recs.append(InjuryRecord.from_dict(merged))
                    physical_states[str(cid)] = parsed_recs

        raw_scene_states = d.get("scene_states")
        scene_states: dict[str, SceneStateSnapshot] = {}
        if isinstance(raw_scene_states, dict):
            for skey, sval in raw_scene_states.items():
                if isinstance(sval, SceneStateSnapshot):
                    scene_states[str(skey)] = sval
                elif isinstance(sval, dict):
                    scene_states[str(skey)] = SceneStateSnapshot.from_dict(sval)

        raw_voice_states = d.get("voice_states")
        voice_states: dict[str, VoiceStateSnapshot] = {}
        if isinstance(raw_voice_states, dict):
            for cid, vval in raw_voice_states.items():
                if isinstance(vval, VoiceStateSnapshot):
                    voice_states[str(cid)] = vval
                elif isinstance(vval, dict):
                    merged_v = dict(vval)
                    merged_v.setdefault("char_id", str(cid))
                    voice_states[str(cid)] = VoiceStateSnapshot.from_dict(merged_v)

        raw_voice_hist = d.get("voice_history")
        voice_history: list[VoiceStateSnapshot] = []
        if isinstance(raw_voice_hist, list):
            for item in raw_voice_hist:
                if isinstance(item, VoiceStateSnapshot):
                    voice_history.append(item)
                elif isinstance(item, dict):
                    voice_history.append(VoiceStateSnapshot.from_dict(item))

        raw_age_snaps = d.get("age_snapshots")
        age_snapshots: dict[str, dict[int, str]] = {}
        if isinstance(raw_age_snaps, dict):
            for cid, tick_map in raw_age_snaps.items():
                if not isinstance(tick_map, dict):
                    continue
                parsed_ticks: dict[int, str] = {}
                for raw_tick, stage_val in tick_map.items():
                    try:
                        tick_int = int(raw_tick)
                    except (TypeError, ValueError):
                        continue
                    parsed_ticks[tick_int] = _coerce_str(stage_val, "")
                age_snapshots[str(cid)] = parsed_ticks

        raw_roster = d.get("battlefield_roster_state")
        battlefield_roster_state: dict[str, list[str]] = {
            "alive": [],
            "fallen": [],
            "detached": [],
        }
        if isinstance(raw_roster, dict):
            for rk, rv in raw_roster.items():
                battlefield_roster_state[str(rk)] = _coerce_str_list(rv, [])
            for req_k in ("alive", "fallen", "detached"):
                battlefield_roster_state.setdefault(req_k, [])

        return cls(
            project_slug=_coerce_str(d.get("project_slug"), "default_project"),
            episode_summaries=summaries,
            active_threads=_coerce_str_list(d.get("active_threads"), []),
            character_states=states,
            updated_at=_coerce_str(d.get("updated_at"), utc_now_iso()),
            physical_states=physical_states,
            age_stages=_coerce_str_dict(d.get("age_stages")),
            scene_states=scene_states,
            voice_states=voice_states,
            voice_history=voice_history,
            age_snapshots=age_snapshots,
            battlefield_roster_state=battlefield_roster_state,
            wardrobe_states=_coerce_str_dict(d.get("wardrobe_states")),
        )


@dataclass
class BlueprintCharacterSpec:
    handle: str
    character_id: str
    display_name: str
    role_summary: str
    voice_spec: str = ""
    age_years: int = 8
    gender: str = "male"
    portrait_path: str = ""
    speaking_in_block: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "handle": str(self.handle),
            "character_id": str(self.character_id),
            "display_name": str(self.display_name),
            "role_summary": str(self.role_summary),
            "voice_spec": str(self.voice_spec),
            "age_years": int(self.age_years),
            "gender": str(self.gender),
            "portrait_path": str(self.portrait_path),
            "speaking_in_block": bool(self.speaking_in_block),
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BlueprintCharacterSpec":
        return cls(
            handle=_coerce_str(d.get("handle"), "@Character"),
            character_id=_coerce_str(d.get("character_id"), "char"),
            display_name=_coerce_str(d.get("display_name"), "Character"),
            role_summary=_coerce_str(d.get("role_summary"), ""),
            voice_spec=_coerce_str(d.get("voice_spec"), ""),
            age_years=max(0, _coerce_int(d.get("age_years"), 8)),
            gender=_coerce_str(d.get("gender"), "male"),
            portrait_path=_coerce_str(d.get("portrait_path"), ""),
            speaking_in_block=_coerce_bool(d.get("speaking_in_block"), True),
        )


@dataclass
class MultiShotCutSpec:
    shot_index: int
    start_sec: float
    end_sec: float
    scale_label: str
    lens_deg: int
    camera_motion: str
    action_description: str
    dialogue_line: str = ""
    speaker_handle: str = ""
    end_shot_state: str = ""
    hard_cut_after: bool = True
    location_id: str = ""
    lighting_lock: str = ""
    addressee_handle: str = ""
    actor_handle: str = ""
    silent_handles: list[str] = field(default_factory=list)
    eyeline_direction: str = ""
    single_shot_mode: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "shot_index": int(self.shot_index),
            "start_sec": float(self.start_sec),
            "end_sec": float(self.end_sec),
            "scale_label": str(self.scale_label),
            "lens_deg": int(self.lens_deg),
            "camera_motion": str(self.camera_motion),
            "action_description": str(self.action_description),
            "dialogue_line": str(self.dialogue_line),
            "speaker_handle": str(self.speaker_handle),
            "end_shot_state": str(self.end_shot_state),
            "hard_cut_after": bool(self.hard_cut_after),
            "location_id": str(self.location_id),
            "lighting_lock": str(self.lighting_lock),
            "addressee_handle": str(self.addressee_handle),
            "actor_handle": str(self.actor_handle),
            "silent_handles": list(self.silent_handles),
            "eyeline_direction": str(self.eyeline_direction),
            "single_shot_mode": bool(self.single_shot_mode),
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MultiShotCutSpec":
        return cls(
            shot_index=max(1, _coerce_int(d.get("shot_index"), 1)),
            start_sec=max(0.0, _coerce_float(d.get("start_sec"), 0.0)),
            end_sec=max(0.5, _coerce_float(d.get("end_sec"), 3.0)),
            scale_label=_coerce_str(d.get("scale_label"), "TRUNG CANH"),
            lens_deg=max(10, _coerce_int(d.get("lens_deg"), 35)),
            camera_motion=_coerce_str(d.get("camera_motion"), "máy đứng yên"),
            action_description=_coerce_str(d.get("action_description"), ""),
            dialogue_line=_coerce_str(d.get("dialogue_line"), ""),
            speaker_handle=_coerce_str(d.get("speaker_handle"), ""),
            end_shot_state=_coerce_str(d.get("end_shot_state"), ""),
            hard_cut_after=_coerce_bool(d.get("hard_cut_after"), True),
            location_id=_coerce_str(d.get("location_id"), ""),
            lighting_lock=_coerce_str(d.get("lighting_lock"), ""),
            addressee_handle=_coerce_str(d.get("addressee_handle"), ""),
            actor_handle=_coerce_str(d.get("actor_handle"), ""),
            silent_handles=_coerce_str_list(d.get("silent_handles"), []),
            eyeline_direction=_coerce_str(d.get("eyeline_direction"), ""),
            single_shot_mode=_coerce_bool(d.get("single_shot_mode"), True),
        )


@dataclass
class MultiShotBlockSpec:
    block_id: str
    title: str
    duration_sec: int = 8
    target_platform: str = "flow_8s"
    aspect_ratio: str = "16:9"
    fps: int = 24
    reference_image_prompt_vi: str = ""
    reference_image_prompt_en: str = ""
    grid_2x2_prompt_en: str = ""
    context_boi_canh: str = ""
    reference_cast: list[BlueprintCharacterSpec] = field(default_factory=list)
    scene_layout_so_do: str = ""
    opening_frame_khung_hinh_dau: str = ""
    structure_cau_truc: str = ""
    lens_ong_kinh: str = ""
    camera_may_quay: str = ""
    shots_dien_tien: list[MultiShotCutSpec] = field(default_factory=list)
    acting_dien_xuat: str = ""
    physics_vat_ly: str = ""
    lighting_anh_sang: str = ""
    audio_am_thanh: str = ""
    style_phong_cach: str = ""
    output_thong_so_xuat: str = ""
    invariants_giu_nguyen_suot_clip: list[str] = field(default_factory=list)
    rendered_14block_prompt_vi: str = ""
    rendered_14block_prompt_en: str = ""
    audit_status: str = "PENDING"
    audit_issues: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "block_id": str(self.block_id),
            "title": str(self.title),
            "duration_sec": int(self.duration_sec),
            "target_platform": str(self.target_platform),
            "aspect_ratio": str(self.aspect_ratio),
            "fps": int(self.fps),
            "reference_image_prompt_vi": str(self.reference_image_prompt_vi),
            "reference_image_prompt_en": str(self.reference_image_prompt_en),
            "grid_2x2_prompt_en": str(self.grid_2x2_prompt_en),
            "context_boi_canh": str(self.context_boi_canh),
            "reference_cast": [c.to_dict() for c in self.reference_cast],
            "scene_layout_so_do": str(self.scene_layout_so_do),
            "opening_frame_khung_hinh_dau": str(self.opening_frame_khung_hinh_dau),
            "structure_cau_truc": str(self.structure_cau_truc),
            "lens_ong_kinh": str(self.lens_ong_kinh),
            "camera_may_quay": str(self.camera_may_quay),
            "shots_dien_tien": [s.to_dict() for s in self.shots_dien_tien],
            "acting_dien_xuat": str(self.acting_dien_xuat),
            "physics_vat_ly": str(self.physics_vat_ly),
            "lighting_anh_sang": str(self.lighting_anh_sang),
            "audio_am_thanh": str(self.audio_am_thanh),
            "style_phong_cach": str(self.style_phong_cach),
            "output_thong_so_xuat": str(self.output_thong_so_xuat),
            "invariants_giu_nguyen_suot_clip": [str(x) for x in self.invariants_giu_nguyen_suot_clip],
            "rendered_14block_prompt_vi": str(self.rendered_14block_prompt_vi),
            "rendered_14block_prompt_en": str(self.rendered_14block_prompt_en),
            "audit_status": str(self.audit_status),
            "audit_issues": [str(x) for x in self.audit_issues],
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MultiShotBlockSpec":
        raw_cast = d.get("reference_cast")
        cast = (
            [BlueprintCharacterSpec.from_dict(x) for x in raw_cast if isinstance(x, dict)]
            if isinstance(raw_cast, list)
            else []
        )
        raw_shots = d.get("shots_dien_tien")
        shots = (
            [MultiShotCutSpec.from_dict(x) for x in raw_shots if isinstance(x, dict)]
            if isinstance(raw_shots, list)
            else []
        )
        raw_inv = d.get("invariants_giu_nguyen_suot_clip")
        invs = [str(x) for x in raw_inv if str(x).strip()] if isinstance(raw_inv, list) else []
        raw_issues = d.get("audit_issues")
        issues = [str(x) for x in raw_issues if str(x).strip()] if isinstance(raw_issues, list) else []
        return cls(
            block_id=_coerce_str(d.get("block_id"), "blk_01"),
            title=_coerce_str(d.get("title"), ""),
            duration_sec=max(4, _coerce_int(d.get("duration_sec"), 8)),
            target_platform=_coerce_str(d.get("target_platform"), "flow_8s"),
            aspect_ratio=_coerce_str(d.get("aspect_ratio"), "16:9"),
            fps=max(12, _coerce_int(d.get("fps"), 24)),
            reference_image_prompt_vi=_coerce_str(d.get("reference_image_prompt_vi"), ""),
            reference_image_prompt_en=_coerce_str(d.get("reference_image_prompt_en"), ""),
            grid_2x2_prompt_en=_coerce_str(d.get("grid_2x2_prompt_en"), ""),
            context_boi_canh=_coerce_str(d.get("context_boi_canh"), ""),
            reference_cast=cast,
            scene_layout_so_do=_coerce_str(d.get("scene_layout_so_do"), ""),
            opening_frame_khung_hinh_dau=_coerce_str(d.get("opening_frame_khung_hinh_dau"), ""),
            structure_cau_truc=_coerce_str(d.get("structure_cau_truc"), ""),
            lens_ong_kinh=_coerce_str(d.get("lens_ong_kinh"), ""),
            camera_may_quay=_coerce_str(d.get("camera_may_quay"), ""),
            shots_dien_tien=shots,
            acting_dien_xuat=_coerce_str(d.get("acting_dien_xuat"), ""),
            physics_vat_ly=_coerce_str(d.get("physics_vat_ly"), ""),
            lighting_anh_sang=_coerce_str(d.get("lighting_anh_sang"), ""),
            audio_am_thanh=_coerce_str(d.get("audio_am_thanh"), ""),
            style_phong_cach=_coerce_str(d.get("style_phong_cach"), ""),
            output_thong_so_xuat=_coerce_str(d.get("output_thong_so_xuat"), ""),
            invariants_giu_nguyen_suot_clip=invs,
            rendered_14block_prompt_vi=_coerce_str(d.get("rendered_14block_prompt_vi"), ""),
            rendered_14block_prompt_en=_coerce_str(d.get("rendered_14block_prompt_en"), ""),
            audit_status=_coerce_str(d.get("audit_status"), "PENDING"),
            audit_issues=issues,
        )


@dataclass
class CinemaBlueprint:
    project_slug: str
    title: str
    core_brief: str
    era_setting: str = "Bắc Bộ Việt Nam cổ trang bình dị"
    visual_style_anchor: str = (
        "Live-action 35mm Vietnamese period cinema, photorealistic skin texture, "
        "warm 3200K interior vs cool 6500K dusk sky"
    )
    characters: list[BlueprintCharacterSpec] = field(default_factory=list)
    blocks_flow_8s: list[MultiShotBlockSpec] = field(default_factory=list)
    blocks_happywan_15s: list[MultiShotBlockSpec] = field(default_factory=list)
    draft_approved: bool = False
    created_at: str = ""

    def __post_init__(self) -> None:
        if not self.created_at:
            self.created_at = utc_now_iso()

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_slug": str(self.project_slug),
            "title": str(self.title),
            "core_brief": str(self.core_brief),
            "era_setting": str(self.era_setting),
            "visual_style_anchor": str(self.visual_style_anchor),
            "characters": [c.to_dict() for c in self.characters],
            "blocks_flow_8s": [b.to_dict() for b in self.blocks_flow_8s],
            "blocks_happywan_15s": [b.to_dict() for b in self.blocks_happywan_15s],
            "draft_approved": bool(self.draft_approved),
            "created_at": str(self.created_at),
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CinemaBlueprint":
        raw_chars = d.get("characters")
        chars = (
            [BlueprintCharacterSpec.from_dict(x) for x in raw_chars if isinstance(x, dict)]
            if isinstance(raw_chars, list)
            else []
        )
        raw_flow = d.get("blocks_flow_8s")
        flow_blocks = (
            [MultiShotBlockSpec.from_dict(x) for x in raw_flow if isinstance(x, dict)]
            if isinstance(raw_flow, list)
            else []
        )
        raw_hw = d.get("blocks_happywan_15s")
        hw_blocks = (
            [MultiShotBlockSpec.from_dict(x) for x in raw_hw if isinstance(x, dict)]
            if isinstance(raw_hw, list)
            else []
        )
        return cls(
            project_slug=_coerce_str(d.get("project_slug"), "thanh_giong_90m"),
            title=_coerce_str(d.get("title"), ""),
            core_brief=_coerce_str(d.get("core_brief"), ""),
            era_setting=_coerce_str(d.get("era_setting"), "Bắc Bộ Việt Nam cổ trang bình dị"),
            visual_style_anchor=_coerce_str(
                d.get("visual_style_anchor"),
                "Live-action 35mm Vietnamese period cinema, photorealistic skin texture, warm 3200K interior vs cool 6500K dusk sky",
            ),
            characters=chars,
            blocks_flow_8s=flow_blocks,
            blocks_happywan_15s=hw_blocks,
            draft_approved=_coerce_bool(d.get("draft_approved"), False),
            created_at=_coerce_str(d.get("created_at"), utc_now_iso()),
        )


@dataclass
class ProjectConfig:
    project_slug: str
    title: str = ""
    genre_id: str = "xianxia_3d_cg"
    data_root: str = DEFAULT_DATA_ROOT
    quota_mode: str = QuotaMode.ZERO_QUOTA.value
    resolution_profile: str = ResolutionProfile.P720_30.value
    subtitle_style: str = SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value
    burn_subtitles: bool = True
    bgm_override_path: str = ""
    use_godot_3d: bool = False
    threads: int = 4
    min_free_gib: float = 3.0
    created_at: str = ""
    require_generative_motion: bool = False
    flow_model_mode: str = "omni_flash"
    preserve_raw_flow_audio: bool = True
    dialogue_prompt_mode: str = DialoguePromptMode.CLOSEUP_ONLY.value
    default_voice_region: str = VoiceRegion.BAC.value
    voice_profile_overrides: dict[str, str] = field(default_factory=dict)
    flow_pool_policy: str = "ultra_priority"
    allow_watermarked_free: bool = False
    ui_language: str = "vi"
    enable_offline_4gb_fallback: bool = False
    pause_at_keyframes: bool = False
    zero_narrator_mode: bool = False
    prefer_veo_ambient_bed: bool = True
    # A3 — điện ảnh output: letterbox 2.39:1 (thanh đen, không mép ngang, không kéo méo)
    output_aspect_ratio: float = 2.39
    film_grain_strength: int = 6
    cinematic_grade: bool = True
    # A5 — face identity gate: đường dẫn ArcFace ONNX do người dùng tự cấp (rỗng = tự
    # dò <data_root>/models/face/arcface.onnx; không có thì gate skipped, code không tự tải)
    face_identity_onnx_path: str = ""
    audio_lipsync_strategy: str = "hybrid_native_first"
    enable_multi_angle_grid: bool = True
    enable_identity_qa_gate: bool = True
    target_multi_shot_sec: int = 8
    single_shot_speaker_lock: bool = True
    forbid_raw_portrait_in_video: bool = True

    def __post_init__(self) -> None:
        if not self.created_at:
            self.created_at = utc_now_iso()
        if not self.flow_model_mode:
            self.flow_model_mode = "omni_flash"
        if not self.dialogue_prompt_mode:
            self.dialogue_prompt_mode = DialoguePromptMode.CLOSEUP_ONLY.value
        if not self.default_voice_region:
            self.default_voice_region = VoiceRegion.BAC.value
        if not self.flow_pool_policy:
            self.flow_pool_policy = "ultra_priority"
        self.ui_language = "en" if str(self.ui_language or "").strip().lower() == "en" else "vi"

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_slug": self.project_slug,
            "title": self.title,
            "genre_id": self.genre_id,
            "data_root": self.data_root,
            "quota_mode": self.quota_mode,
            "resolution_profile": self.resolution_profile,
            "subtitle_style": self.subtitle_style,
            "burn_subtitles": bool(self.burn_subtitles),
            "bgm_override_path": self.bgm_override_path,
            "use_godot_3d": bool(self.use_godot_3d),
            "threads": int(self.threads),
            "min_free_gib": float(self.min_free_gib),
            "created_at": self.created_at,
            "require_generative_motion": bool(self.require_generative_motion),
            "flow_model_mode": self.flow_model_mode,
            "preserve_raw_flow_audio": bool(self.preserve_raw_flow_audio),
            "dialogue_prompt_mode": self.dialogue_prompt_mode,
            "default_voice_region": self.default_voice_region,
            "voice_profile_overrides": dict(self.voice_profile_overrides),
            "flow_pool_policy": self.flow_pool_policy,
            "allow_watermarked_free": bool(self.allow_watermarked_free),
            "ui_language": self.ui_language,
            "enable_offline_4gb_fallback": bool(self.enable_offline_4gb_fallback),
            "pause_at_keyframes": bool(self.pause_at_keyframes),
            "zero_narrator_mode": bool(self.zero_narrator_mode),
            "prefer_veo_ambient_bed": bool(self.prefer_veo_ambient_bed),
            "output_aspect_ratio": float(self.output_aspect_ratio),
            "film_grain_strength": int(self.film_grain_strength),
            "cinematic_grade": bool(self.cinematic_grade),
            "face_identity_onnx_path": str(self.face_identity_onnx_path),
            "audio_lipsync_strategy": str(self.audio_lipsync_strategy),
            "enable_multi_angle_grid": bool(self.enable_multi_angle_grid),
            "enable_identity_qa_gate": bool(self.enable_identity_qa_gate),
            "target_multi_shot_sec": int(self.target_multi_shot_sec),
            "single_shot_speaker_lock": bool(self.single_shot_speaker_lock),
            "forbid_raw_portrait_in_video": bool(self.forbid_raw_portrait_in_video),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        raw_lang = _coerce_str(d.get("ui_language"), "vi").strip().lower()
        ui_lang = "en" if raw_lang == "en" else "vi"
        return cls(
            project_slug=_coerce_str(d.get("project_slug"), "default_project"),
            title=_coerce_str(d.get("title"), ""),
            genre_id=_coerce_str(d.get("genre_id"), "xianxia_3d_cg"),
            data_root=_coerce_str(d.get("data_root"), DEFAULT_DATA_ROOT),
            quota_mode=_coerce_str(d.get("quota_mode"), QuotaMode.ZERO_QUOTA.value),
            resolution_profile=_coerce_str(
                d.get("resolution_profile"), ResolutionProfile.P720_30.value
            ),
            subtitle_style=_coerce_str(
                d.get("subtitle_style"), SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value
            ),
            burn_subtitles=_coerce_bool(d.get("burn_subtitles"), True),
            bgm_override_path=_coerce_str(d.get("bgm_override_path"), ""),
            use_godot_3d=_coerce_bool(d.get("use_godot_3d"), False),
            threads=max(1, _coerce_int(d.get("threads"), 4)),
            min_free_gib=_coerce_float(d.get("min_free_gib"), 3.0),
            created_at=_coerce_str(d.get("created_at"), utc_now_iso()),
            require_generative_motion=_coerce_bool(d.get("require_generative_motion"), False),
            flow_model_mode=_coerce_str(d.get("flow_model_mode"), "omni_flash") or "omni_flash",
            preserve_raw_flow_audio=_coerce_bool(d.get("preserve_raw_flow_audio"), True),
            dialogue_prompt_mode=(
                _coerce_str(d.get("dialogue_prompt_mode"), DialoguePromptMode.CLOSEUP_ONLY.value)
                or DialoguePromptMode.CLOSEUP_ONLY.value
            ),
            default_voice_region=(
                _coerce_str(d.get("default_voice_region"), VoiceRegion.BAC.value)
                or VoiceRegion.BAC.value
            ),
            voice_profile_overrides=_coerce_str_dict(d.get("voice_profile_overrides")),
            flow_pool_policy=_coerce_str(d.get("flow_pool_policy"), "ultra_priority") or "ultra_priority",
            allow_watermarked_free=_coerce_bool(d.get("allow_watermarked_free"), False),
            ui_language=ui_lang,
            enable_offline_4gb_fallback=_coerce_bool(d.get("enable_offline_4gb_fallback"), False),
            pause_at_keyframes=_coerce_bool(d.get("pause_at_keyframes"), False),
            zero_narrator_mode=_coerce_bool(d.get("zero_narrator_mode"), False),
            prefer_veo_ambient_bed=_coerce_bool(d.get("prefer_veo_ambient_bed"), True),
            output_aspect_ratio=_coerce_float(d.get("output_aspect_ratio"), 2.39),
            film_grain_strength=max(0, _coerce_int(d.get("film_grain_strength"), 6)),
            cinematic_grade=_coerce_bool(d.get("cinematic_grade"), True),
            face_identity_onnx_path=_coerce_str(d.get("face_identity_onnx_path"), ""),
            audio_lipsync_strategy=_coerce_str(
                d.get("audio_lipsync_strategy"), "hybrid_native_first"
            ),
            enable_multi_angle_grid=_coerce_bool(d.get("enable_multi_angle_grid"), True),
            enable_identity_qa_gate=_coerce_bool(d.get("enable_identity_qa_gate"), True),
            target_multi_shot_sec=max(4, min(15, _coerce_int(d.get("target_multi_shot_sec"), 8))),
            single_shot_speaker_lock=_coerce_bool(d.get("single_shot_speaker_lock"), True),
            forbid_raw_portrait_in_video=_coerce_bool(d.get("forbid_raw_portrait_in_video"), True),
        )


@dataclass
class RenderJobResult:
    ok: bool = False
    episode_num: int | None = None
    output_mp4: str = ""
    srt_path: str = ""
    ass_path: str = ""
    qa_frames: list[str] = field(default_factory=list)
    duration_sec: float = 0.0
    size_bytes: int = 0
    encoder_used: str = ""
    scene_sources: dict[str, int] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    raw_flow_audio_path: str = ""
    audio_artifacts: dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": bool(self.ok),
            "episode_num": self.episode_num,
            "output_mp4": self.output_mp4,
            "srt_path": self.srt_path,
            "ass_path": self.ass_path,
            "qa_frames": list(self.qa_frames),
            "duration_sec": float(self.duration_sec),
            "size_bytes": int(self.size_bytes),
            "encoder_used": self.encoder_used,
            "scene_sources": dict(self.scene_sources),
            "warnings": list(self.warnings),
            "raw_flow_audio_path": self.raw_flow_audio_path,
            "audio_artifacts": dict(self.audio_artifacts),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        ep_num_raw = d.get("episode_num")
        ep_num = None if ep_num_raw is None else _coerce_int(ep_num_raw, 0)
        raw_sources = d.get("scene_sources")
        sources: dict[str, int] = {}
        if isinstance(raw_sources, dict):
            sources = {str(k): _coerce_int(v, 0) for k, v in raw_sources.items()}
        return cls(
            ok=_coerce_bool(d.get("ok"), False),
            episode_num=ep_num,
            output_mp4=_coerce_str(d.get("output_mp4"), ""),
            srt_path=_coerce_str(d.get("srt_path"), ""),
            ass_path=_coerce_str(d.get("ass_path"), ""),
            qa_frames=_coerce_str_list(d.get("qa_frames"), []),
            duration_sec=_coerce_float(d.get("duration_sec"), 0.0),
            size_bytes=_coerce_int(d.get("size_bytes"), 0),
            encoder_used=_coerce_str(d.get("encoder_used"), ""),
            scene_sources=sources,
            warnings=_coerce_str_list(d.get("warnings"), []),
            raw_flow_audio_path=_coerce_str(d.get("raw_flow_audio_path"), ""),
            audio_artifacts=_coerce_str_dict(d.get("audio_artifacts")),
        )


def atomic_write_json(path: Path | str, data: dict[str, Any] | list[Any]) -> Path:
    """Atomically write JSON with UTF-8 encoding and ensure_ascii=False."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=str(target.parent),
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
            fh.write(payload)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, target)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise
    return target


def read_json(path: Path | str) -> Any:
    """Read UTF-8 JSON file from disk."""
    target = Path(path)
    with target.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def project_dir(cfg: ProjectConfig) -> Path:
    """Return project root directory under cfg.data_root."""
    return Path(cfg.data_root) / cfg.project_slug


def episode_dir(cfg: ProjectConfig, episode_num: int) -> Path:
    """Return episode directory under project_dir(cfg)/episodes/ep_XXX."""
    return project_dir(cfg) / "episodes" / f"ep_{int(episode_num):03d}"


__all__ = [
    "DEFAULT_DATA_ROOT",
    "RESOLUTION_PROFILES",
    "STRUCTURAL_STATES",
    "INJURY_CONDITIONS",
    "WORKFLOW_STAGES",
    "IDENTITY_ANCHOR_KEYS",
    "VISUAL_DNA_KEYS",
    "PhysicalStateConflictError",
    "SceneCastContinuityError",
    "QuotaMode",
    "SceneTier",
    "ShotType",
    "FlowJobMode",
    "TransitionKind",
    "ResolutionProfile",
    "VoiceRole",
    "VoiceRegion",
    "VoiceGender",
    "VoiceAgeGroup",
    "DialoguePromptMode",
    "SubtitleStyleName",
    "BgmMood",
    "SfxTag",
    "VoiceProfile",
    "GenrePreset",
    "RefAnalysisResult",
    "VideoTypeStyleProfile",
    "AgeMilestone",
    "CharacterAgeTimeline",
    "LocationEpoch",
    "InjuryRecord",
    "CharacterPhysicalState",
    "DialogueTurn",
    "SceneCastPresence",
    "VoiceStateSnapshot",
    "SceneStateSnapshot",
    "SceneSubZone",
    "SceneFloorplan",
    "CameraSetupSpec",
    "ActingBeat",
    "CharacterProfile",
    "WorldBible",
    "ShotSpec",
    "SceneSpec",
    "EpisodePlan",
    "StoryMemory",
    "BlueprintCharacterSpec",
    "MultiShotCutSpec",
    "MultiShotBlockSpec",
    "CinemaBlueprint",
    "ProjectConfig",
    "RenderJobResult",
    "utc_now_iso",
    "get_resolution_dims",
    "atomic_write_json",
    "read_json",
    "project_dir",
    "episode_dir",
]
