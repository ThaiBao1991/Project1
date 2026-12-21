"""Short-shot cinematic director for MakingMovie Studio V3."""

from __future__ import annotations

import math
import re
import unicodedata
import wave
from pathlib import Path
from typing import Any, Iterable

import numpy as np

from making_movie.models import (
    ActingBeat,
    CameraSetupSpec,
    DialoguePromptMode,
    EpisodePlan,
    FlowJobMode,
    GenrePreset,
    InjuryRecord,
    PhysicalStateConflictError,
    SceneFloorplan,
    SceneSpec,
    ShotSpec,
    ShotType,
    StoryMemory,
    TransitionKind,
    VoiceRole,
    WorldBible,
)
from making_movie.prompt_director import (
    SpatialBlockingResult,
    resolve_spatial_blocking,
    sanitize_flow_prompt_syntax,
    separate_paired_concepts,
)

MIN_SHOT_SEC: float = 3.0
MAX_SHOT_SEC: float = 5.5
IDEAL_MIN_SHOT_SEC: float = 3.5
IDEAL_MAX_SHOT_SEC: float = 5.5
FLOW_5S_MIN_SEC: float = 2.40
FLOW_5S_SAFE_MAX_SEC: float = 4.90

SHOT_TYPE_CYCLE: tuple[str, ...] = (
    ShotType.DIALOGUE_SPEAKING.value,
    ShotType.CHARACTER_ACTION.value,
    ShotType.ENVIRONMENT_DYNAMIC.value,
    ShotType.FIRST_LAST_CHAIN.value,
)

_DOMESTIC_ACTOR_ACTION_TEMPLATE: str = (
    "{subject} performs grounded natural physical motion, expressive hand and posture adjustment "
    "with authentic fabric movement and steady eye-line"
)
_TRIPOD_CAMERA_TEMPLATES: dict[str, str] = {
    "WS": "Tripod-locked 35mm medium-wide establishing composition, steady horizon, zero camera shake",
    "MS": "Tripod-locked 35mm medium two-shot composition respecting the 180-degree axis, zero background drift",
    "OTS": "Tripod-locked 50mm over-the-shoulder medium close-up respecting the 180-degree axis, shallow depth of field",
    "MCU": "Tripod-locked 50mm medium close-up framing head and upper shoulders, natural shallow depth of field, zero pan",
    "ECU": "Tripod-locked 85mm close-up insert focused on hands and props, crisp foreground texture, steady frame",
}
_COMBAT_SCENE_CUE_RE = re.compile(
    r"\b(?:sword|blade|spear|halberd|dagger|weapon|battle|combat|strike|clash|siege|ambush|"
    r"kiếm|đao|giáo|thương|chiến|trận|chém|phục\s+kích|vây\s+đánh)\b",
    re.IGNORECASE,
)


def _is_combat_or_weapon_scene(scene: SceneSpec | None) -> bool:
    if scene is None:
        return True
    vfx_set = {str(v).strip().lower() for v in (scene.vfx_effects or [])}
    sfx_set = {str(s).strip().lower() for s in (scene.sfx_cues or [])}
    if vfx_set & {"sword_aura", "camera_shake", "lightning"}:
        return True
    if sfx_set & {"sword_slash", "war_drum", "aura_burst"}:
        return True
    combined = f"{scene.narration_text or ''} {scene.visual_prompt or ''} {scene.image_prompt_en or ''}"
    return bool(_COMBAT_SCENE_CUE_RE.search(combined))


def _char_name_map(bible: WorldBible | None) -> dict[str, str]:
    if bible is None:
        return {}
    return {
        str(cid): sanitize_flow_prompt_syntax(prof.name)
        for cid, prof in bible.characters.items()
        if prof is not None and prof.name
    }

_CLAUSE_RE = re.compile(r"[^.!?;,。！？；\n]+[.!?;,。！？；]*")

_CAMERA_TEMPLATES: dict[str, str] = {
    ShotType.DIALOGUE_SPEAKING.value: (
        "Medium eye-level 50mm speaking shot, natural shallow depth of field, "
        "subtle organic push-in framing speaker head and upper torso"
    ),
    ShotType.CHARACTER_ACTION.value: (
        "Close-up 85mm kinetic action shot focused on hands, weapon, and garment motion, "
        "crisp foreground separation and dynamic whip-pan follow"
    ),
    ShotType.ENVIRONMENT_DYNAMIC.value: (
        "Wide 24mm dynamic establishing shot revealing sweeping landscape scale, "
        "fluid crane glide across layered midground and sky"
    ),
    ShotType.FIRST_LAST_CHAIN.value: (
        "35mm smooth tracking dolly continuation shot, seamless visual momentum "
        "bridging directly from the previous shot's final pose"
    ),
}

_ACTOR_MOTION_TEMPLATES: dict[str, str] = {
    ShotType.DIALOGUE_SPEAKING.value: (
        "{subject} shows expressive facial emotion, blinking eyes, subtle head micro-tilts, "
        "and natural breathing micro-motion without spoken English dialogue"
    ),
    ShotType.CHARACTER_ACTION.value: (
        "{subject} performs decisive kinetic motion — gripping weapon or gesturing sharply, "
        "muscles tensing, sleeves and hair whipping dynamically with physical momentum"
    ),
    ShotType.ENVIRONMENT_DYNAMIC.value: (
        "{subject} moves naturally within the wide vista, cloak and hair rippling in the wind "
        "as posture shifts purposefully through the scene"
    ),
    ShotType.FIRST_LAST_CHAIN.value: (
        "{subject} continues seamlessly from the exact ending pose of the previous shot "
        "into fluid follow-through body and facial movement"
    ),
}

_SETTING_DESC_EN: dict[str, str] = {
    "spirit_tree": (
        "ancient bioluminescent spirit tree glowing cyan-jade inside misty Thanh Van Mountain valley"
    ),
    "ancestral_hall": (
        "solemn Thanh Van Sect ancestral hall with two separate carved wooden pillars: "
        "the left pillar carved exclusively with an eastern sinuous wingless Chinese dragon motif "
        "(scales, whiskers, horns, NO wings, NO feathers), and the right pillar carved exclusively with "
        "a separate crowned phoenix bird motif (feathered wings, tail plumes, NO dragon scales); "
        "strictly distinct sculptures with zero hybrid chimera blending, warm amber lanterns and crimson blood moon visible outside"
    ),
    "grand_palace": (
        "floating multi-tiered gilded immortal palace above a billowing sea of clouds at dawn"
    ),
    "rainy_sword_night": (
        "sheer mountain cliff in a midnight thunderstorm with crackling cyan-violet sword qi"
    ),
    "sunset_classroom": (
        "warm golden-hour rooftop classroom bathed in slanted sunset beams and floating blossom petals"
    ),
    "urban_skyline": (
        "modern metropolitan glass skyscraper rooftop at twilight with glowing warm city lights"
    ),
    "neon_alley_rain": (
        "rain-slicked midnight urban alleyway with glowing neon signs and shimmering puddle reflections"
    ),
    "arcane_library": (
        "gothic vaulted arcane academy library with floating spellbooks and glowing golden rune circles"
    ),
    "magic_observatory": (
        "stone tower magic observatory with rotating brass celestial armillary sphere beneath starlit nebulae"
    ),
    "detective_office": (
        "moody neo-noir detective office with venetian-blind chiaroscuro shadows and warm desk lamp"
    ),
    "sunlit_cafe": (
        "warm sunlit countryside wooden cafe with open windows overlooking blooming garden flowers"
    ),
}

_SETTING_ENV_MOTION: dict[str, str] = {
    "spirit_tree": (
        "Bioluminescent spirit leaves sway in mountain wind, glowing qi particles drift upward, "
        "volumetric valley mist flows steadily across ancient roots"
    ),
    "ancestral_hall": (
        "Incense smoke curls through warm amber lantern beams, flickering candlelight casts "
        "shifting shadows along the separate left dragon pillar and right phoenix pillar, hanging banners sway gently"
    ),
    "grand_palace": (
        "Layered sea of clouds billows past floating gilded eaves, dawn sunbeams sweep across "
        "jade steps, silk standards ripple in high-altitude gusts"
    ),
    "rainy_sword_night": (
        "Diagonal storm rain streaks through flashing lightning arcs, wet robes and cliff grass "
        "thrash in gale winds, swirling qi sparks scatter in the mist"
    ),
    "sunset_classroom": (
        "Warm golden-hour sunbeams shift slowly through curtains, floating dust motes and "
        "cherry blossom petals drift across window light, sheer drapes ripple"
    ),
    "urban_skyline": (
        "Warm twilight clouds drift across glass skyscrapers, distant city traffic lights shimmer softly, "
        "evening breeze stirs clothing and hair"
    ),
    "neon_alley_rain": (
        "Steady midnight rain splashes into neon-lit puddles, rising street steam drifts past "
        "glowing shop signs and wet asphalt"
    ),
    "arcane_library": (
        "Floating spellbooks orbit slowly beneath gothic stone arches, golden rune dust motes "
        "rise gently from glowing floor circles"
    ),
    "magic_observatory": (
        "Brass armillary rings rotate smoothly above arcane astrolabe gears while starlight mist "
        "drifts past tall arched observatory windows"
    ),
    "detective_office": (
        "Ceiling fan shadows sweep slowly across venetian blinds, wisps of warm coffee steam curl "
        "above scattered case dossiers"
    ),
    "sunlit_cafe": (
        "Soft morning breeze rustles sheer linen curtains, sunlit garden leaves sway outside "
        "the open wooden window while warm dust motes float indoors"
    ),
}

_VFX_ENV_HINTS: dict[str, str] = {
    "embers": "rising glowing embers and warm heat shimmer",
    "spirit_mist": "flowing translucent volumetric mist layers",
    "night_rain": "driving diagonal rain streaks and wet surface reflections",
    "lightning": "sudden atmospheric storm lightning illumination",
    "sword_aura": "crackling cyan-gold sword qi energy arcs",
    "romantic_bokeh": "drifting warm sunlit bokeh orbs",
    "petals_bokeh": "floating blossom petals caught in golden breeze",
    "camera_shake": "kinetic impact shockwaves in dust and debris",
}


def _split_clauses(text: str) -> list[str]:
    cleaned = " ".join(str(text or "").split())
    if not cleaned:
        return []
    parts = [m.group(0).strip() for m in _CLAUSE_RE.finditer(cleaned) if m.group(0).strip()]
    return parts if parts else [cleaned]


def _resolve_shot_wardrobes(
    scene: SceneSpec | None,
    char_ids: Iterable[str],
    bible: WorldBible | None,
    memory: StoryMemory | None,
    *,
    running_daily_wardrobes: dict[str, str] | None = None,
) -> dict[str, str]:
    """Resolve per-shot wardrobe_state_id overrides without leaking event-only outfits."""
    if scene is None and memory is None and bible is None and running_daily_wardrobes is None:
        return {}
    sc_overrides = getattr(scene, "character_wardrobe_overrides", None) or {} if scene is not None else {}
    is_fb = bool(
        scene is not None
        and (bool(getattr(scene, "is_flashback", False)) or getattr(scene, "flashback_target_tick", None) is not None)
    )
    daily_source = (
        running_daily_wardrobes
        if running_daily_wardrobes is not None
        else ((getattr(memory, "wardrobe_states", None) or {}) if memory is not None else {})
    )
    mem_wardrobes = {} if is_fb else daily_source
    out: dict[str, str] = {}
    for raw_cid in char_ids or ():
        cid = str(raw_cid or "").strip()
        if not cid or cid.lower() == "narrator":
            continue
        prof = bible.characters.get(cid) if bible is not None else None
        event_only = set(getattr(prof, "event_only_wardrobes", None) or []) if prof is not None else set()
        explicit = str(sc_overrides.get(cid) or "").strip()
        if explicit:
            out[cid] = explicit
            if not is_fb and explicit not in event_only and running_daily_wardrobes is not None:
                running_daily_wardrobes[cid] = explicit
            continue
        sticky = str(mem_wardrobes.get(cid) or "").strip()
        if sticky and sticky not in event_only:
            out[cid] = sticky
            continue
        if prof is not None:
            prof_def = str(getattr(prof, "wardrobe_state_id", "") or "").strip()
            if prof_def and prof_def != "default" and prof_def not in event_only:
                out[cid] = prof_def
    return out


def _pick_subject_label(scene: SceneSpec, bible: WorldBible | None, memory: StoryMemory | None = None) -> str:
    wardrobes = _resolve_shot_wardrobes(scene, scene.characters_present, bible, memory)
    if bible is not None:
        for cid in scene.characters_present:
            prof = bible.characters.get(cid)
            if prof is not None and prof.name and prof.name.lower() != "narrator":
                dna = prof.visual_dna_prompt(wardrobes.get(cid, ""))
                return f"{prof.name} ({dna})" if dna else prof.name
        if scene.speaker_name and scene.speaker_name.lower() != "narrator":
            for cid_k, prof in bible.characters.items():
                if prof.name == scene.speaker_name:
                    dna = prof.visual_dna_prompt(wardrobes.get(cid_k, ""))
                    return f"{prof.name} ({dna})" if dna else prof.name
    if scene.speaker_name and scene.speaker_name.lower() != "narrator":
        return scene.speaker_name
    if scene.characters_present:
        non_narr = [
            c for c in scene.characters_present if str(c).strip().lower() != "narrator"
        ]
        if non_narr:
            return ", ".join(non_narr)
    return "The protagonist"


def _pick_subject_short_name(scene: SceneSpec, bible: WorldBible | None) -> str:
    if bible is not None:
        for cid in scene.characters_present:
            prof = bible.characters.get(cid)
            if prof is not None and prof.name and prof.name.lower() != "narrator":
                return prof.name
        if scene.speaker_name and scene.speaker_name.lower() != "narrator":
            for prof in bible.characters.values():
                if prof.name == scene.speaker_name:
                    return prof.name
    if scene.speaker_name and scene.speaker_name.lower() != "narrator":
        return scene.speaker_name
    if scene.characters_present:
        non_narr = [
            c for c in scene.characters_present if str(c).strip().lower() != "narrator"
        ]
        if non_narr:
            return ", ".join(non_narr)
    return "The protagonist"


def _build_environment_motion(
    scene: SceneSpec,
    shot_type: str,
    bible: WorldBible | None,
    preset: GenrePreset | None,
) -> str:
    parts: list[str] = []
    base_env = _SETTING_ENV_MOTION.get(
        scene.setting_key,
        "Natural atmospheric wind motion, drifting clouds or dust motes, and dynamic shifting light",
    )
    parts.append(base_env)

    if (
        bible is not None
        and scene.setting_key not in _SETTING_ENV_MOTION
        and scene.setting_key in bible.locations
    ):
        loc_desc = bible.locations[scene.setting_key].strip()
        if loc_desc:
            parts.append(f"Setting context: {loc_desc}")

    vfx_notes = [
        _VFX_ENV_HINTS[tag]
        for tag in (scene.vfx_effects or [])
        if tag in _VFX_ENV_HINTS
    ]
    if not vfx_notes and preset is not None:
        vfx_notes = [
            _VFX_ENV_HINTS[tag]
            for tag in (preset.default_vfx or [])
            if tag in _VFX_ENV_HINTS
        ]
    if vfx_notes:
        parts.append("Atmospheric dynamics: " + ", ".join(vfx_notes))

    if shot_type == ShotType.ENVIRONMENT_DYNAMIC.value:
        parts.append("Strong foreground-to-background environmental parallax and lively weather motion")
    return ". ".join(p.rstrip(".") for p in parts if p).strip() + "."


LAYER1_ANATOMY_HAND_GUARD: str = (
    "five-fingered natural hands, accurate human limb count, no extra fingers, "
    "no fused digits, anatomically grounded weapon grip"
)

_HAND_WEAPON_COMBAT_RE = re.compile(
    r"\b(?:hand|hands|finger|fingers|grip|gripping|hold|holding|sword|blade|weapon|"
    r"dagger|staff|whisk|spear|halberd|tonfa|fist|combat|strike|clash|parry|punch|clench)\b",
    re.IGNORECASE,
)

_SPIRIT_PHYSICAL_INTERACTION_EN_RE = re.compile(
    r"\b(?:touches?|touched|touching|holds?|held|holding|lifts?|lifted|lifting|hugs?|hugged|hugging|grabs?|grabbed|grabbing)\b",
    re.IGNORECASE,
)
_SPIRIT_PHYSICAL_INTERACTION_VI_RE = re.compile(
    r"(?<!\w)(?:cầm|nắm|chạm|ôm)(?!\w)",
    re.IGNORECASE | re.UNICODE,
)


def _collect_spirit_profiles(
    char_ids: Iterable[str],
    bible: WorldBible | None,
) -> list:
    if bible is None:
        return []
    spirits = []
    for cid in char_ids or ():
        prof = bible.characters.get(str(cid).strip())
        if prof is not None and (
            bool(getattr(prof, "no_physical_interaction", False))
            or str(getattr(prof, "entity_type", "") or "").strip().lower() == "spirit"
        ):
            spirits.append(prof)
    return spirits


def sanitize_spirit_physical_interaction(
    text: str,
    spirit_profiles: Iterable,
) -> tuple[str, bool]:
    """Flag and strip physical interaction verbs when no_physical_interaction/spirit entities are active."""
    if not list(spirit_profiles) or not str(text or "").strip():
        return str(text or ""), False
    out = unicodedata.normalize("NFC", str(text))
    violated = bool(
        _SPIRIT_PHYSICAL_INTERACTION_EN_RE.search(out)
        or _SPIRIT_PHYSICAL_INTERACTION_VI_RE.search(out)
    )
    if not violated:
        return out, False
    out = _SPIRIT_PHYSICAL_INTERACTION_EN_RE.sub("hovers ethereally near", out)
    out = _SPIRIT_PHYSICAL_INTERACTION_VI_RE.sub("lơ lửng tĩnh lặng bên", out)
    out = re.sub(r"\s{2,}", " ", out).strip()
    return out, True


def _find_missing_speaker_id(
    speaker_id: str,
    speaker_name: str,
    speaker_role: str,
    characters_present: Iterable[str],
    bible: WorldBible | None,
) -> str:
    sp_id = str(speaker_id or "").strip()
    sp_name = unicodedata.normalize("NFC", str(speaker_name or "").strip())
    sp_role = str(speaker_role or "").strip()
    if sp_role == VoiceRole.NARRATOR.value and (not sp_name or sp_name.lower() == "narrator") and (not sp_id or sp_id.lower() == "narrator"):
        return ""
    present_set = {str(c).strip() for c in (characters_present or ()) if str(c).strip()}
    if sp_id and sp_id.lower() != "narrator":
        return "" if sp_id in present_set else sp_id
    if bible is not None and sp_name and sp_name.lower() != "narrator":
        sp_low = sp_name.lower()
        for cid, prof in bible.characters.items():
            if cid.lower() == sp_low or unicodedata.normalize("NFC", prof.name).strip().lower() == sp_low:
                return "" if cid in present_set else cid
    if not present_set and sp_role != VoiceRole.NARRATOR.value:
        return sp_name or sp_role
    return ""


def _append_defect_reason(existing: str, reason: str) -> str:
    parts = [p.strip() for p in str(existing or "").split(",") if p.strip()]
    if reason and reason not in parts:
        parts.append(reason)
    return ",".join(parts)


def find_silence_breath_windows(
    wav_path: Path | str,
    *,
    window_ms: int = 40,
    silence_floor_dbfs: float = -38.0,
    min_pause_ms: int = 180,
) -> list[tuple[int, int]]:
    """Scan a PCM WAV file using pure NumPy + wave to locate silence/breath windows (start_ms, end_ms)."""
    if not wav_path:
        return []
    path = Path(wav_path)
    if not path.is_file():
        return []
    win_ms = max(10, int(window_ms))
    min_p_ms = max(win_ms, int(min_pause_ms))
    floor_db = float(silence_floor_dbfs)

    try:
        with wave.open(str(path), "rb") as wf:
            nchannels = wf.getnchannels()
            sampwidth = wf.getsampwidth()
            framerate = wf.getframerate()
            nframes = wf.getnframes()
            if framerate <= 0 or nframes <= 0 or nchannels <= 0:
                return []
            raw = wf.readframes(nframes)
    except (OSError, wave.Error, EOFError, ValueError):
        return []

    if not raw:
        return []

    if sampwidth == 1:
        samples = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128.0) / 128.0
    elif sampwidth == 2:
        samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    elif sampwidth == 3:
        raw_u8 = np.frombuffer(raw, dtype=np.uint8)
        n_triplets = len(raw_u8) // 3
        if n_triplets <= 0:
            return []
        triplets = raw_u8[: n_triplets * 3].reshape(-1, 3)
        vals = (
            triplets[:, 0].astype(np.int32)
            | (triplets[:, 1].astype(np.int32) << 8)
            | (triplets[:, 2].astype(np.int32) << 16)
        )
        vals = np.where(vals >= 0x800000, vals - 0x1000000, vals)
        samples = vals.astype(np.float32) / 8388608.0
    elif sampwidth == 4:
        samples = np.frombuffer(raw, dtype=np.int32).astype(np.float32) / 2147483648.0
    else:
        return []

    if nchannels > 1:
        usable = (len(samples) // nchannels) * nchannels
        if usable <= 0:
            return []
        samples = samples[:usable].reshape(-1, nchannels).mean(axis=1)

    win_samples = max(1, round(framerate * win_ms / 1000.0))
    n_wins = len(samples) // win_samples
    if n_wins <= 0:
        return []

    framed = samples[: n_wins * win_samples].reshape(n_wins, win_samples)
    rms = np.sqrt(np.mean(framed * framed, axis=1))
    dbfs = 20.0 * np.log10(np.maximum(rms, 1e-9))
    silent_flags = dbfs <= floor_db

    windows: list[tuple[int, int]] = []
    run_start: int | None = None
    for idx, is_silent in enumerate(silent_flags):
        if is_silent and run_start is None:
            run_start = idx
        elif not is_silent and run_start is not None:
            s_ms = round(run_start * win_samples * 1000.0 / framerate)
            e_ms = round(idx * win_samples * 1000.0 / framerate)
            if (e_ms - s_ms) >= min_p_ms:
                windows.append((s_ms, e_ms))
            run_start = None
    if run_start is not None:
        s_ms = round(run_start * win_samples * 1000.0 / framerate)
        e_ms = round(n_wins * win_samples * 1000.0 / framerate)
        if (e_ms - s_ms) >= min_p_ms:
            windows.append((s_ms, e_ms))
    return windows


def _compute_shot_boundaries_ms(
    total_ms: int,
    n_shots: int,
    min_shot_ms: int,
    max_shot_ms: int,
    clauses: list[str],
    *,
    silence_windows_ms: list[tuple[int, int]] | None = None,
) -> tuple[list[int], list[str]]:
    """Compute strictly monotonic ms cut boundaries and aligned dialogue slices."""
    even_cuts = [round(i * total_ms / n_shots) for i in range(n_shots + 1)]
    even_cuts[0] = 0
    even_cuts[-1] = total_ms

    silence_mids = [
        (int(s) + int(e)) // 2
        for s, e in (silence_windows_ms or [])
        if int(e) > int(s)
    ]

    # Build cumulative character weights for clause boundaries
    clause_cum_ms: list[tuple[int, int]] = []
    if len(clauses) >= n_shots:
        weights = [max(1, len(c)) for c in clauses]
        total_w = sum(weights)
        running = 0
        for idx, w in enumerate(weights[:-1], start=1):
            running += w
            clause_cum_ms.append((idx, round(total_ms * running / total_w)))

    cuts = [0]
    snapped_points: list[tuple[int, int]] = [(0, 0)]
    prev_clause_idx = 0

    for i in range(1, n_shots):
        prev_ms = cuts[-1]
        remaining_shots = n_shots - i
        lo_ms = max(prev_ms + min_shot_ms, total_ms - remaining_shots * max_shot_ms)
        hi_ms = min(prev_ms + max_shot_ms, total_ms - remaining_shots * min_shot_ms)

        target_ms = even_cuts[i]
        chosen_ms: int | None = None
        chosen_clause_idx: int | None = None

        if lo_ms <= hi_ms:
            best_dist: int | None = None
            snap_pad_ms = 600
            for c_idx, cand_ms in clause_cum_ms:
                if c_idx <= prev_clause_idx:
                    continue
                if len(clauses) - c_idx < remaining_shots:
                    continue
                if (lo_ms - snap_pad_ms) <= cand_ms <= (hi_ms + snap_pad_ms):
                    clamped_ms = max(lo_ms, min(hi_ms, cand_ms))
                    dist = abs(cand_ms - target_ms)
                    if best_dist is None or dist < best_dist:
                        best_dist = dist
                        chosen_ms = clamped_ms
                        chosen_clause_idx = c_idx

            if silence_mids:
                eligible_sil = [sm for sm in silence_mids if lo_ms <= sm <= hi_ms]
                if eligible_sil:
                    if chosen_ms is not None:
                        near_clause = [sm for sm in eligible_sil if abs(sm - chosen_ms) <= 500]
                        if near_clause:
                            chosen_ms = min(near_clause, key=lambda sm: abs(sm - chosen_ms))
                        else:
                            chosen_ms = min(eligible_sil, key=lambda sm: abs(sm - target_ms))
                    else:
                        chosen_ms = min(eligible_sil, key=lambda sm: abs(sm - target_ms))

            if chosen_ms is None:
                chosen_ms = max(lo_ms, min(hi_ms, target_ms))
        else:
            chosen_ms = max(prev_ms + 100, min(total_ms - remaining_shots * 100, target_ms))

        cuts.append(chosen_ms)
        if chosen_clause_idx is not None:
            prev_clause_idx = chosen_clause_idx
            snapped_points.append((i, chosen_clause_idx))

    cuts.append(total_ms)
    snapped_points.append((n_shots, len(clauses)))

    # Build aligned text slices without overlapping or splitting mid-word
    slices: list[str] = []
    if clauses:
        raw_joined = "".join(clauses).strip()
        join_sep = "" if len(raw_joined.split()) <= 1 else " "
        for (s0, c0), (s1, c1) in zip(snapped_points[:-1], snapped_points[1:]):
            span_text = join_sep.join(clauses[c0:c1]).strip()
            m_shots = s1 - s0
            if m_shots <= 1:
                slices.append(span_text)
                continue
            words = span_text.split()
            if not words:
                slices.extend([""] * m_shots)
                continue
            span_t0 = cuts[s0]
            span_t1 = cuts[s1]
            span_ms = max(1, span_t1 - span_t0)
            if len(words) <= 1 and len(span_text) >= m_shots:
                total_chars = len(span_text)
                prev_c = 0
                for j in range(s0, s1):
                    remaining = s1 - 1 - j
                    if j == s1 - 1:
                        next_c = total_chars
                    else:
                        frac = (cuts[j + 1] - span_t0) / span_ms
                        target_c = round(total_chars * frac)
                        next_c = max(prev_c + 1, min(total_chars - remaining, target_c))
                    slices.append(span_text[prev_c:next_c])
                    prev_c = next_c
                continue
            prev_w = 0
            for j in range(s0, s1):
                if j == s1 - 1:
                    next_w = len(words)
                else:
                    frac = (cuts[j + 1] - span_t0) / span_ms
                    next_w = max(prev_w, min(len(words), round(len(words) * frac)))
                slices.append(" ".join(words[prev_w:next_w]).strip())
                prev_w = next_w
    else:
        slices = [""] * n_shots

    return cuts, slices


def _first_nonempty_text(*candidates: object) -> str:
    for item in candidates:
        cleaned = str(item or "").strip()
        if cleaned:
            return cleaned
    return ""


# A1 — coverage thoại: shot có lời thoại phải nằm trên setup cận thấy rõ khẩu hình.
DIALOGUE_CLOSE_SCALES: frozenset[str] = frozenset({"CU", "OTS", "MCU"})


def _setup_shows_speaker(setup: CameraSetupSpec | None, speaker_id: str) -> bool:
    """True khi setup nhìn thấy người nói (visible_char_ids rỗng = không giới hạn)."""
    if setup is None:
        return False
    sp = str(speaker_id or "").strip().lower()
    if not sp:
        return True
    visible = [str(c).strip().lower() for c in (getattr(setup, "visible_char_ids", None) or [])]
    if not visible:
        return True
    return sp in visible


def _sanitize_setup_id(raw_id: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]+", "_", str(raw_id or "").strip()).strip("_")
    return cleaned[:64] or "SETUP_LIPSYNC"


def pick_dialogue_closeup_setup(
    setups: Iterable[CameraSetupSpec],
    speaker_id: str,
    *,
    prefer_zone: str = "",
    exclude_setup_id: str = "",
) -> CameraSetupSpec | None:
    """Chọn setup CU/OTS/MCU nhìn thấy người nói cho shot thoại (A1 coverage)."""
    sp = str(speaker_id or "").strip().lower()
    if not sp or sp == "narrator":
        return None
    exclude = str(exclude_setup_id or "").strip()
    best: CameraSetupSpec | None = None
    best_score = -1e9
    for idx, cs in enumerate(setups or []):
        cs_id = str(getattr(cs, "setup_id", "") or "").strip()
        if not cs_id or cs_id == exclude:
            continue
        if str(getattr(cs, "shot_scale", "") or "").strip().upper() not in DIALOGUE_CLOSE_SCALES:
            continue
        if not _setup_shows_speaker(cs, sp):
            continue
        score = 0.0
        if str(getattr(cs, "primary_char_id", "") or "").strip().lower() == sp:
            score += 8.0
        if prefer_zone and str(getattr(cs, "sub_zone_id", "") or "") == prefer_zone:
            score += 3.0
        score -= float(idx) * 0.01
        if score > best_score:
            best_score = score
            best = cs
    return best


def _synthesize_closeup_setup(
    setups: Iterable[CameraSetupSpec],
    speaker_id: str,
    speaker_name: str = "",
    *,
    prefer_zone: str = "",
) -> CameraSetupSpec:
    """Tạo setup CU cho người nói khi scene chưa có (keyframe tự sinh ở stage 1)."""
    sp = str(speaker_id or "").strip()
    name = str(speaker_name or "").strip() or sp
    base: CameraSetupSpec | None = None
    for cs in setups or []:
        if str(getattr(cs, "setup_id", "") or "").strip() and _setup_shows_speaker(cs, sp):
            base = cs
            break
    if base is None:
        base = next(
            (cs for cs in (setups or []) if str(getattr(cs, "setup_id", "") or "").strip()),
            None,
        )
    zone = str(prefer_zone or "").strip() or (
        str(getattr(base, "sub_zone_id", "") or "").strip() if base is not None else ""
    )
    setup_id = _sanitize_setup_id(f"SETUP_LIPSYNC_{sp.upper()}")
    if any(
        str(getattr(cs, "setup_id", "") or "").strip() == setup_id for cs in (setups or [])
    ):
        setup_id = _sanitize_setup_id(f"{setup_id}_{abs(hash(sp)) % 997}")
    return CameraSetupSpec(
        setup_id=setup_id,
        sub_zone_id=zone,
        focal_mm=85,
        support_mode=str(getattr(base, "support_mode", "") or "tripod_locked") or "tripod_locked",
        shot_scale="CU",
        primary_char_id=sp,
        visible_char_ids=[sp],
        framing_prompt_en=(
            f"Tripod-locked 85mm eye-level close-up single shot of {name} speaking directly, "
            "face and mouth clearly visible in sharp focus, shallow depth of field, "
            "natural blinking and precise lip movement, subtle head micro-motion"
        ),
        camera_motion_style=str(getattr(base, "camera_motion_style", "") or "") or "static",
    )


def _apply_closeup_setup_to_shot(shot: ShotSpec, setup: CameraSetupSpec) -> None:
    """Chuyển shot sang setup cận: anchor, camera prompt, bỏ chain từ setup cũ."""
    prev_id = str(getattr(shot, "setup_id", "") or "").strip()
    new_id = str(getattr(setup, "setup_id", "") or "").strip()
    if new_id:
        shot.setup_id = new_id
    zone = str(getattr(setup, "sub_zone_id", "") or "").strip()
    if zone:
        shot.sub_zone_id = zone
    anchor = ""
    try:
        anchor = str(setup.active_anchor_path() or "").strip()
    except Exception:
        anchor = ""
    if not anchor:
        anchor = str(getattr(setup, "anchor_keyframe_path", "") or "").strip()
    shot.first_frame_path = anchor
    framing = str(getattr(setup, "framing_prompt_en", "") or "").strip()
    if framing:
        shot.camera_prompt = sanitize_flow_prompt_syntax(separate_paired_concepts(framing))
    if prev_id and new_id and prev_id != new_id:
        shot.chain_from_prev_last_frame = False
        shot.transition_kind = TransitionKind.RETURN_TO_SETUP.value
    if str(getattr(shot, "shot_type", "") or "") in {
        ShotType.CHARACTER_ACTION.value,
        ShotType.ENVIRONMENT_DYNAMIC.value,
    }:
        shot.shot_type = ShotType.DIALOGUE_SPEAKING.value


def _ensure_speaker_in_shot_cast(shot: ShotSpec, speaker_id: str) -> None:
    sp = str(speaker_id or "").strip()
    if not sp:
        return
    cast = [str(c).strip() for c in (getattr(shot, "characters_present", None) or []) if str(c).strip()]
    if sp.lower() in {c.lower() for c in cast}:
        return
    cast.append(sp)
    shot.characters_present = cast


def repair_dialogue_coverage(
    scene: SceneSpec,
    shots: Iterable[ShotSpec] | None = None,
) -> list[str]:
    """A1/A5 — ép shot thoại về setup CU/OTS/MCU thấy người nói.

    - Scene thiếu setup cận cho người nói → tự tạo ``SETUP_LIPSYNC_<id>`` và thêm vào
      ``scene.camera_setups`` (keyframe tự được sinh ở ``ensure_scene_setup_keyframes``).
    - Shot ``listener_reaction`` (người nói đứng ngoài khung) được giữ nguyên —
      mức phủ theo turn được kiểm ở coverage gate.
    - Trả về danh sách cảnh báo/chẩn đoán.
    """
    shot_list = list(shots if shots is not None else (getattr(scene, "shots", None) or []))
    setups = list(getattr(scene, "camera_setups", None) or [])
    setup_map = {
        str(cs.setup_id): cs for cs in setups if str(getattr(cs, "setup_id", "") or "").strip()
    }
    notes: list[str] = []
    for shot in shot_list:
        text = str(getattr(shot, "dialogue_text", "") or "").strip()
        if not text:
            continue
        sp = str(getattr(shot, "speaker_id", "") or "").strip()
        if not sp:
            sp_name = str(getattr(shot, "speaker_name", "") or "").strip()
            if not sp_name or sp_name.lower() == "narrator":
                continue
            notes.append(
                f"{getattr(shot, 'shot_id', '')}: có thoại nhưng thiếu speaker_id "
                f"('{sp_name}') — không thể ép cận cảnh"
            )
            continue
        if sp.lower() == "narrator":
            continue
        if str(getattr(shot, "blocking_mode", "") or "").strip() == "listener_reaction":
            continue
        cur = setup_map.get(str(getattr(shot, "setup_id", "") or "").strip())
        cur_scale = str(getattr(cur, "shot_scale", "") or "").strip().upper() if cur is not None else ""
        if (
            cur is not None
            and cur_scale in DIALOGUE_CLOSE_SCALES
            and _setup_shows_speaker(cur, sp)
        ):
            _ensure_speaker_in_shot_cast(shot, sp)
            continue
        prefer_zone = (
            str(getattr(cur, "sub_zone_id", "") or "").strip()
            if cur is not None
            else str(getattr(shot, "sub_zone_id", "") or "").strip()
        )
        alt = pick_dialogue_closeup_setup(
            setups,
            sp,
            prefer_zone=prefer_zone,
            exclude_setup_id=str(getattr(cur, "setup_id", "") or "") if cur is not None else "",
        )
        if alt is None:
            alt = _synthesize_closeup_setup(
                setups,
                sp,
                str(getattr(shot, "speaker_name", "") or ""),
                prefer_zone=prefer_zone,
            )
            setups.append(alt)
            setup_map[str(alt.setup_id)] = alt
            if hasattr(scene, "camera_setups") and scene.camera_setups is not None:
                if all(
                    str(cs.setup_id) != str(alt.setup_id) for cs in scene.camera_setups
                ):
                    scene.camera_setups.append(alt)
            notes.append(
                f"{getattr(scene, 'scene_id', '')}: tự tạo setup cận {alt.setup_id} cho "
                f"'{sp}' (scene chưa có CU/OTS/MCU thấy người nói)"
            )
        _apply_closeup_setup_to_shot(shot, alt)
        _ensure_speaker_in_shot_cast(shot, sp)
        notes.append(
            f"{getattr(shot, 'shot_id', '')}: thoại dời từ scale "
            f"'{cur_scale or 'UNKNOWN'}' → setup cận {alt.setup_id}"
        )

    # Turn-level coverage (A5): mỗi câu thoại của người thật phải có >=1 shot
    # thấy người nói ở scale cận. Shot listener còn lại vẫn giữ làm reaction.
    def _turn_field(turn: Any, key: str, default: str = "") -> str:
        if isinstance(turn, dict):
            return str(turn.get(key, default) or default)
        return str(getattr(turn, key, default) or default)

    def _text_matches(a: str, b: str) -> bool:
        na = " ".join(str(a or "").split()).lower()
        nb = " ".join(str(b or "").split()).lower()
        if not na or not nb:
            return False
        return na in nb or nb in na or na[:24] == nb[:24]

    def _shot_covered(shot: ShotSpec) -> bool:
        sp_c = str(getattr(shot, "speaker_id", "") or "").strip().lower()
        if not sp_c or sp_c == "narrator":
            return False
        if str(getattr(shot, "blocking_mode", "") or "").strip() == "listener_reaction":
            return False
        setup_c = setup_map.get(str(getattr(shot, "setup_id", "") or "").strip())
        return (
            setup_c is not None
            and str(getattr(setup_c, "shot_scale", "") or "").strip().upper()
            in DIALOGUE_CLOSE_SCALES
            and _setup_shows_speaker(setup_c, sp_c)
        )

    for turn in list(getattr(scene, "dialogue_turns", None) or []):
        t_sp = _turn_field(turn, "speaker_id", "narrator").strip()
        t_text = _turn_field(turn, "text").strip()
        if not t_text or not t_sp or t_sp.lower() == "narrator":
            continue
        cands = [
            s
            for s in shot_list
            if _text_matches(str(getattr(s, "dialogue_text", "") or ""), t_text)
        ]
        if not cands:
            notes.append(
                f"{getattr(scene, 'scene_id', '')}: turn "
                f"{_turn_field(turn, 'turn_index', '?')} ('{t_text[:48]}') không có shot nào mang lời thoại"
            )
            continue
        if any(_shot_covered(s) for s in cands):
            continue
        target = cands[0]
        sp_t = str(getattr(target, "speaker_id", "") or "").strip() or t_sp
        if not sp_t or sp_t.lower() == "narrator":
            continue
        cur_t = setup_map.get(str(getattr(target, "setup_id", "") or "").strip())
        prefer_t = (
            str(getattr(cur_t, "sub_zone_id", "") or "").strip()
            if cur_t is not None
            else str(getattr(target, "sub_zone_id", "") or "").strip()
        )
        alt_t = pick_dialogue_closeup_setup(
            setups,
            sp_t,
            prefer_zone=prefer_t,
            exclude_setup_id=str(getattr(cur_t, "setup_id", "") or "") if cur_t is not None else "",
        )
        if alt_t is None:
            alt_t = _synthesize_closeup_setup(
                setups,
                sp_t,
                str(getattr(target, "speaker_name", "") or _turn_field(turn, "speaker_name")),
                prefer_zone=prefer_t,
            )
            setups.append(alt_t)
            setup_map[str(alt_t.setup_id)] = alt_t
            if hasattr(scene, "camera_setups") and scene.camera_setups is not None:
                if all(str(cs.setup_id) != str(alt_t.setup_id) for cs in scene.camera_setups):
                    scene.camera_setups.append(alt_t)
        # Turn chưa có shot thấy người nói → đổi shot này sang người nói (bỏ nhãn listener).
        target.blocking_mode = ""
        _apply_closeup_setup_to_shot(target, alt_t)
        _ensure_speaker_in_shot_cast(target, sp_t)
        notes.append(
            f"{getattr(target, 'shot_id', '')}: turn "
            f"{_turn_field(turn, 'turn_index', '?')} chưa có shot thấy người nói "
            f"'{sp_t}' → chuyển shot này sang setup cận {alt_t.setup_id}"
        )
    return notes


def audit_dialogue_coverage(
    scenes: Iterable[SceneSpec],
    *,
    min_ratio: float = 0.95,
) -> dict[str, Any]:
    """A5 gate — % shot thoại của người thật phải nằm trên setup CU/OTS/MCU thấy người nói.

    Không tính shot ``listener_reaction`` (reaction có chủ đích) và voiceover narrator.
    Trả dict ``ok/status/ratio/missing`` để render pipeline warn hoặc chặn theo ``enforce_qa``.
    """
    total = 0
    covered = 0
    missing: list[str] = []
    for scene in list(scenes or []):
        setup_map = {
            str(cs.setup_id): cs
            for cs in (getattr(scene, "camera_setups", None) or [])
            if str(getattr(cs, "setup_id", "") or "").strip()
        }
        for shot in list(getattr(scene, "shots", None) or []):
            text = str(getattr(shot, "dialogue_text", "") or "").strip()
            sp = str(getattr(shot, "speaker_id", "") or "").strip().lower()
            if not text or not sp or sp == "narrator":
                continue
            if str(getattr(shot, "blocking_mode", "") or "").strip() == "listener_reaction":
                continue
            total += 1
            setup = setup_map.get(str(getattr(shot, "setup_id", "") or "").strip())
            scale = str(getattr(setup, "shot_scale", "") or "").strip().upper() if setup else ""
            if (
                setup is not None
                and scale in DIALOGUE_CLOSE_SCALES
                and _setup_shows_speaker(setup, sp)
            ):
                covered += 1
            else:
                missing.append(
                    f"{getattr(shot, 'shot_id', '')}({scale or 'UNKNOWN'}:{sp})"
                )
    if total == 0:
        return {
            "ok": True,
            "status": "skipped",
            "total_dialogue_shots": 0,
            "covered": 0,
            "ratio": 1.0,
            "missing": [],
            "detail": "không có shot thoại người thật để chấm",
        }
    ratio = covered / total
    ok = ratio >= float(min_ratio)
    return {
        "ok": bool(ok),
        "status": "pass" if ok else "fail",
        "total_dialogue_shots": total,
        "covered": covered,
        "ratio": round(ratio, 4),
        "missing": missing[:8],
        "detail": (
            f"{covered}/{total} shot thoại trên setup cận "
            f"({ratio:.1%}, ngưỡng {float(min_ratio):.0%})"
        ),
    }


def _classify_dialogue_blocking(
    scene: SceneSpec,
    shot_type: str,
    has_visible_actor: bool,
    dialogue_prompt_mode: str,
    *,
    shot_dialogue_text: str | None = None,
    shot_speaker_role: str | None = None,
    shot_speaker_name: str | None = None,
    shot_speaker_id: str | None = None,
    beat_kind: str = "",
    listener_reaction: bool = False,
    setup_scale: str = "",
    shot_characters_present: Iterable[str] | None = None,
) -> tuple[bool, str]:
    """Return (spoken_in_flow_prompt, blocking_mode) using shot/turn speaker rather than scene-level Narrator."""
    mode = str(dialogue_prompt_mode or DialoguePromptMode.CLOSEUP_ONLY.value).strip().lower()
    eff_role = str(
        shot_speaker_role if (shot_speaker_role is not None and str(shot_speaker_role).strip()) else (scene.speaker_role or "")
    ).strip().lower()
    eff_name = str(
        shot_speaker_name if (shot_speaker_name is not None and str(shot_speaker_name).strip()) else (scene.speaker_name or "")
    ).strip().lower()
    eff_id = str(shot_speaker_id or "").strip().lower()

    scale_norm = str(setup_scale or "").strip().upper()
    if str(beat_kind or "").strip().lower() == "silent_acting":
        return False, "silent_acting"
    if listener_reaction:
        return False, "listener_reaction"
    if scale_norm == "ECU":
        return False, "silent_acting"

    speaker_is_narrator = (
        eff_role == VoiceRole.NARRATOR.value.lower()
        or eff_name == "narrator"
        or eff_id == "narrator"
    )
    vis_actor_ids = [
        str(c).strip().lower()
        for c in (shot_characters_present or [])
        if str(c).strip() and str(c).strip().lower() != "narrator"
    ]
    if vis_actor_ids and eff_id and not speaker_is_narrator and eff_id not in vis_actor_ids:
        return False, "listener_reaction"
    speaker_is_visible = bool(has_visible_actor and not speaker_is_narrator)
    if shot_dialogue_text is not None:
        has_spoken_text = bool(str(shot_dialogue_text or "").strip())
    else:
        has_spoken_text = bool(_first_nonempty_text(scene.subtitle_text, scene.narration_text))

    if not has_visible_actor:
        return False, "offscreen_narration"
    if not has_spoken_text:
        return False, "silent_acting"
    if mode == DialoguePromptMode.ALWAYS_SILENT.value:
        return False, "silent_acting" if speaker_is_visible else "offscreen_narration"
    if not speaker_is_visible:
        if shot_type == ShotType.ENVIRONMENT_DYNAMIC.value:
            return False, "cutaway_action"
        return False, "offscreen_narration"

    if scale_norm in {"MCU", "OTS", "CU"}:
        return True, "closeup_lipsync"
    if scale_norm in {"WS", "MS"} and mode == DialoguePromptMode.CLOSEUP_ONLY.value:
        return False, "silent_acting"

    if shot_type == ShotType.DIALOGUE_SPEAKING.value:
        return True, "closeup_lipsync"
    if (
        mode == DialoguePromptMode.ALL_VISIBLE_SPEAKERS.value
        and shot_type in {ShotType.FIRST_LAST_CHAIN.value, ShotType.CHARACTER_ACTION.value}
    ):
        return True, "closeup_lipsync"
    if shot_type == ShotType.ENVIRONMENT_DYNAMIC.value:
        return False, "cutaway_action"
    return False, "silent_acting"


_FULL_SPOKEN_ACTOR_RE = re.compile(
    r"\bspeaks\s+concisely\s+in\s+Vietnamese\s+with\s+natural\s+lip\s+synchronization"
    r"(?:,\s*expressive\s+facial\s+emotion,\s*blinking\s+eyes,\s*and\s+subtle\s+head\s+micro-tilts)?",
    re.IGNORECASE,
)
_STALE_SPOKEN_PHRASE_RE = re.compile(
    r"(?:,?\s*\bspeaking\s+concisely\s+in\s+Vietnamese(?:\s+with\s+natural\s+lip\s+synchronization)?|"
    r"\bspeaks?\s+concisely\s+in\s+Vietnamese(?:\s+with\s+natural\s+lip\s+synchronization|\s+matching\s+natural\s+lip\s+movement)?|"
    r"\bwith\s+natural\s+Vietnamese\s+spoken\s+lip-sync\b|"
    r"\bnatural\s+lip\s+synchronization\b|"
    r"\bmatching\s+natural\s+lip\s+movement\b)",
    re.IGNORECASE,
)


def sync_actor_motion_for_dialogue_mode(
    actor_motion: str,
    *,
    spoken_in_flow_prompt: bool,
    shot_type: str = "",
    blocking: SpatialBlockingResult | None = None,
    subject_label: str = "The protagonist",
) -> str:
    """Keep actor_motion_prompt consistent with spoken_in_flow_prompt when mode changes."""
    text = str(actor_motion or "").strip()
    if not text:
        return ""

    if spoken_in_flow_prompt:
        text = text.replace("without spoken English dialogue", "with natural Vietnamese spoken lip-sync")
        text = text.replace("silent expressive acting", "expressive speaking acting")
        low = text.lower()
        if "lip" not in low and "speak" not in low:
            if shot_type == ShotType.DIALOGUE_SPEAKING.value:
                if (
                    blocking is not None
                    and blocking.overrides_frontal_speaking
                    and blocking.actor_gaze_directive
                    and "without turning directly toward the camera lens" in text
                ):
                    text = (
                        f"{subject_label} speaks concisely in Vietnamese with natural lip synchronization, "
                        f"expressive facial emotion, blinking eyes, and subtle head micro-tilts; {text}"
                    )
                else:
                    text = f"{text}, speaking concisely in Vietnamese with natural lip synchronization"
            else:
                text = f"{text}, with natural Vietnamese spoken lip-sync"
        return text.strip()

    if (
        blocking is not None
        and blocking.overrides_frontal_speaking
        and shot_type == ShotType.DIALOGUE_SPEAKING.value
        and blocking.actor_gaze_directive
    ):
        if (
            "without turning directly toward the camera lens" not in text
            or _FULL_SPOKEN_ACTOR_RE.search(text)
            or _STALE_SPOKEN_PHRASE_RE.search(text)
        ):
            return blocking.actor_gaze_directive

    if ";" in text and _FULL_SPOKEN_ACTOR_RE.search(text):
        prefix, suffix = text.split(";", 1)
        if _FULL_SPOKEN_ACTOR_RE.search(prefix) and "without turning directly toward the camera lens" in suffix:
            text = suffix.strip()

    if _FULL_SPOKEN_ACTOR_RE.search(text):
        text = _FULL_SPOKEN_ACTOR_RE.sub(
            "shows expressive facial emotion, blinking eyes, subtle head micro-tilts, "
            "and natural breathing micro-motion without spoken English dialogue",
            text,
        )

    if "with natural Vietnamese spoken lip-sync" in text:
        repl = "" if "without spoken English dialogue" in text else "without spoken English dialogue"
        text = text.replace("with natural Vietnamese spoken lip-sync", repl)
    text = text.replace("expressive speaking acting", "silent expressive acting")

    if _STALE_SPOKEN_PHRASE_RE.search(text):
        repl = (
            ""
            if ("without spoken English dialogue" in text or "silent expressive acting" in text)
            else "silent expressive acting without spoken English dialogue"
        )
        text = _STALE_SPOKEN_PHRASE_RE.sub(repl, text)

    text = re.sub(r"\s+([,.;])", r"\1", text)
    text = re.sub(r"\s{2,}", " ", text).strip(" ,;")
    if not text:
        tmpl = _ACTOR_MOTION_TEMPLATES.get(shot_type) or _ACTOR_MOTION_TEMPLATES[ShotType.DIALOGUE_SPEAKING.value]
        text = tmpl.format(subject=subject_label)
    return text


def _build_actor_motion_prompt(
    subject_label: str,
    shot_type: str,
    has_visible_actor: bool,
    spoken_in_flow_prompt: bool,
    blocking_actor_directive: str,
    overrides_frontal_speaking: bool,
    *,
    is_combat: bool = True,
) -> str:
    if not has_visible_actor:
        return "Pure atmospheric landscape establishing shot with no people in frame"
    if spoken_in_flow_prompt and shot_type == ShotType.DIALOGUE_SPEAKING.value:
        base = (
            f"{subject_label} speaks concisely in Vietnamese with natural lip synchronization, "
            "expressive facial emotion, blinking eyes, and subtle head micro-tilts"
        )
        if overrides_frontal_speaking and blocking_actor_directive:
            return f"{base}; {blocking_actor_directive}"
        return base
    if overrides_frontal_speaking and blocking_actor_directive and shot_type == ShotType.DIALOGUE_SPEAKING.value:
        return blocking_actor_directive
    if not is_combat and shot_type == ShotType.CHARACTER_ACTION.value:
        return _DOMESTIC_ACTOR_ACTION_TEMPLATE.format(subject=subject_label)
    return _ACTOR_MOTION_TEMPLATES[shot_type].format(subject=subject_label)


def _build_camera_prompt(
    shot_type: str,
    blocking_camera_directive: str,
    overrides_frontal_speaking: bool,
) -> str:
    if overrides_frontal_speaking and blocking_camera_directive and shot_type == ShotType.DIALOGUE_SPEAKING.value:
        return blocking_camera_directive
    return _CAMERA_TEMPLATES[shot_type]


def _resolve_scene_tick(scene: SceneSpec | None, episode: EpisodePlan | None = None) -> int:
    if scene is None:
        return int(getattr(episode, "timeline_tick", 0) or 0) if episode is not None else 0
    if scene.flashback_target_tick is not None:
        return int(scene.flashback_target_tick)
    sc_tick = int(getattr(scene, "timeline_tick", 0) or 0)
    if sc_tick:
        return sc_tick
    return int(getattr(episode, "timeline_tick", 0) or 0) if episode is not None else 0


def _collect_active_injuries(
    memory: StoryMemory | None,
    char_ids: Iterable[str],
    effective_tick: int,
) -> list[InjuryRecord]:
    if memory is None:
        return []
    out: list[InjuryRecord] = []
    for cid in char_ids:
        for rec in memory.physical_states.get(str(cid), []):
            if rec.is_active_at(effective_tick):
                out.append(rec)
    return out


def _filter_actor_injuries(
    actor_text: str,
    subject_label: str,
    active_injuries: list[InjuryRecord],
    bible: WorldBible | None,
    char_ids: Iterable[str],
) -> list[InjuryRecord]:
    if not active_injuries:
        return []
    text_nfc = unicodedata.normalize("NFC", str(actor_text or "")).lower()
    subj_nfc = unicodedata.normalize("NFC", str(subject_label or "")).strip().lower()
    acting_cids: set[str] = set()
    cand_cids = [
        str(c) for c in char_ids if str(c).strip() and str(c).strip().lower() != "narrator"
    ]

    if bible is not None:
        for cid, prof in bible.characters.items():
            if cid == "narrator" or prof.name.lower() == "narrator":
                continue
            pname = unicodedata.normalize("NFC", prof.name).strip().lower()
            cid_low = cid.strip().lower()
            if (subj_nfc and (subj_nfc == pname or subj_nfc == cid_low)) or (
                (pname and pname in text_nfc) or (cid_low and cid_low in text_nfc)
            ):
                acting_cids.add(cid)

    for cid in cand_cids:
        cid_low = cid.strip().lower()
        if subj_nfc == cid_low or (cid_low and cid_low in text_nfc):
            acting_cids.add(cid)

    if acting_cids:
        return [
            r
            for r in active_injuries
            if r.character_id in acting_cids or not str(r.character_id or "").strip()
        ]
    if not subj_nfc or subj_nfc == "the protagonist":
        return active_injuries
    return [r for r in active_injuries if not str(r.character_id or "").strip()]


def sanitize_prompt_for_injuries(
    text: str,
    active_injuries: list[InjuryRecord],
    *,
    strict: bool = False,
) -> str:
    """Sanitize character/action prompts against active severed/injured limbs."""
    out = unicodedata.normalize("NFC", str(text or ""))
    if not out.strip() or not active_injuries:
        return out

    severed_limbs = {
        str(r.limb_or_region or "").strip().lower()
        for r in active_injuries
        if r.condition == "severed"
    }
    lost_right = bool(severed_limbs & {"right_arm", "right_hand"})
    lost_left = bool(severed_limbs & {"left_arm", "left_hand"})

    if lost_right and lost_left:
        rem_en = "no arms"
        rem_vi = "không còn tay"
    elif lost_right:
        rem_en = "remaining left hand"
        rem_vi = "bàn tay trái còn lại"
    elif lost_left:
        rem_en = "remaining right hand"
        rem_vi = "bàn tay phải còn lại"
    else:
        rem_en = ""
        rem_vi = ""

    # 1. Strip hardcoded V4 right/left-hand defaults first
    if lost_right:
        out = re.sub(
            r"(?:glowing\s+)?(?:cyan\s+)?spirit\s+aura\s+(?:swirling\s+)?around\s+right\s+hand",
            "subtle spirit aura around torso",
            out,
            flags=re.IGNORECASE,
        )
        out = re.sub(
            r"(?:luminous\s+[\w-]+\s+spirit\s+qi\s+aura\s+swirling\s+around\s+hand)",
            "luminous spirit qi aura swirling around torso",
            out,
            flags=re.IGNORECASE,
        )
    if lost_left:
        out = re.sub(
            r"(?:glowing\s+)?(?:cyan\s+)?spirit\s+aura\s+(?:swirling\s+)?around\s+left\s+hand",
            "subtle spirit aura around torso",
            out,
            flags=re.IGNORECASE,
        )

    # 2. Check & sanitize explicit bilateral/bimanual actions
    if lost_right or lost_left:
        bimanual_rules: tuple[tuple[re.Pattern[str], str, str], ...] = (
            (
                re.compile(r"\bclaps?\s+(?:both\s+)?hands?\b", re.IGNORECASE),
                "claps hands",
                f"bows head in solemn greeting with {rem_en} over heart" if not (lost_right and lost_left) else "bows head in solemn greeting",
            ),
            (
                re.compile(r"chắp\s+(?:hai\s+)?tay", re.IGNORECASE),
                "chắp tay",
                f"cúi đầu chào bằng {rem_vi} đặt trước ngực" if not (lost_right and lost_left) else "cúi đầu chào trang nghiêm",
            ),
            (
                re.compile(r"\btwo[\s-]+handed(?:\s+grip)?\b", re.IGNORECASE),
                "two-handed grip",
                f"single-handed {rem_en} grip" if not (lost_right and lost_left) else "torso-anchored stance",
            ),
            (
                re.compile(r"\bwields?\s+twin\s+(daggers|blades|swords|tonfas)\b", re.IGNORECASE),
                "wields twin weapons",
                f"wields a single \\1 in {rem_en}" if not (lost_right and lost_left) else "stands unarmed in defensive stance",
            ),
            (
                re.compile(r"\btwin\s+(?:translucent\s+|weighted\s+)?(?:spirit-jade\s+|combat\s+)?(daggers|blades|swords)\b", re.IGNORECASE),
                "twin weapons",
                f"single \\1 carried for {rem_en}" if not (lost_right and lost_left) else "empty scabbard at waist",
            ),
            (
                re.compile(r"song\s+(?:kiếm|đao|dao)", re.IGNORECASE),
                "song kiếm",
                f"đơn kiếm cầm bằng {rem_vi}" if not (lost_right and lost_left) else "tư thế phòng thủ không vũ khí",
            ),
            (
                re.compile(r"\bboth\s+hands\b", re.IGNORECASE),
                "both hands",
                rem_en if not (lost_right and lost_left) else "shoulders",
            ),
            (
                re.compile(r"\bhai\s+tay\b", re.IGNORECASE),
                "hai tay",
                rem_vi if not (lost_right and lost_left) else "hai vai",
            ),
        )
        for pat, label, repl in bimanual_rules:
            if pat.search(out):
                if strict:
                    raise PhysicalStateConflictError(
                        f"Bimanual action '{label}' conflicts with severed limb(s) {sorted(severed_limbs)}."
                    )
                out = pat.sub(repl, out)

        if lost_right:
            explicit_right = re.search(r"\b(?:with|in|using)\s+(?:his|her|their\s+)?right\s+(?:hand|arm)\b|\bright\s+hand\s+(?:holds|grips|raises|wields)\b", out, re.IGNORECASE)
            if explicit_right:
                if strict:
                    raise PhysicalStateConflictError(
                        f"Action '{explicit_right.group(0)}' conflicts with severed right_arm/right_hand."
                    )
                out = re.sub(
                    r"\b(?:with|in|using)\s+(?:his|her|their\s+)?right\s+(?:hand|arm)\b",
                    f"using {rem_en}",
                    out,
                    flags=re.IGNORECASE,
                )
                out = re.sub(
                    r"\bright\s+hand\s+(holds|grips|raises|wields)\b",
                    rf"{rem_en} \1" if not (lost_right and lost_left) else r"torso-supported \1",
                    out,
                    flags=re.IGNORECASE,
                )
        if lost_left:
            explicit_left = re.search(r"\b(?:with|in|using)\s+(?:his|her|their\s+)?left\s+(?:hand|arm)\b|\bleft\s+hand\s+(?:holds|grips|raises|wields)\b", out, re.IGNORECASE)
            if explicit_left:
                if strict:
                    raise PhysicalStateConflictError(
                        f"Action '{explicit_left.group(0)}' conflicts with severed left_arm/left_hand."
                    )
                out = re.sub(
                    r"\b(?:with|in|using)\s+(?:his|her|their\s+)?left\s+(?:hand|arm)\b",
                    f"using {rem_en}",
                    out,
                    flags=re.IGNORECASE,
                )
                out = re.sub(
                    r"\bleft\s+hand\s+(holds|grips|raises|wields)\b",
                    rf"{rem_en} \1" if not (lost_right and lost_left) else r"torso-supported \1",
                    out,
                    flags=re.IGNORECASE,
                )

        # 3. Bind unspecified-handedness verbs to the remaining hand
        if not (lost_right and lost_left):
            out = re.sub(
                r"\bgripping\s+weapon(?!\s+using\s+remaining)\b",
                f"gripping weapon using {rem_en}",
                out,
                flags=re.IGNORECASE,
            )
            out = re.sub(
                r"\bpicks?\s+up\s+([\w\s-]+?(?:sword|blade|weapon|dagger|staff|scroll|cup))(?!\s+using\s+remaining)\b",
                rf"picks up \1 using {rem_en}",
                out,
                flags=re.IGNORECASE,
            )
            out = re.sub(
                r"\bholds?\s+(?:the\s+)?(sword|blade|weapon|dagger|staff|whisk)(?!\s+using\s+remaining)\b",
                rf"holds \1 using {rem_en}",
                out,
                flags=re.IGNORECASE,
            )
            out = re.sub(
                r"cầm\s+(kiếm|đao|chén|thư)(?!\s+bằng\s+bàn\s+tay)",
                rf"cầm \1 bằng {rem_vi}",
                out,
                flags=re.IGNORECASE,
            )

    # 4. Check explicit forbidden_contradictions from records
    for rec in active_injuries:
        for forb in rec.forbidden_contradictions:
            phrase = unicodedata.normalize("NFC", str(forb or "").strip())
            if not phrase:
                continue
            pat = re.compile(re.escape(phrase), re.IGNORECASE)
            if pat.search(out):
                if strict:
                    raise PhysicalStateConflictError(
                        f"Prompt contains forbidden contradiction '{phrase}' for {rec.character_id}:{rec.limb_or_region}."
                    )
                override_note = rec.visual_prompt_override_en.strip()
                out = pat.sub(override_note, out)

    out = re.sub(r"\s{2,}", " ", out).strip(" ,;")
    return out


def _shot_has_visible_actor(shot: ShotSpec) -> bool:
    non_narr = [c for c in (shot.characters_present or []) if str(c).strip().lower() != "narrator"]
    if non_narr:
        return True
    sp = str(shot.speaker_name or "").strip().lower()
    return bool(sp and sp != "narrator")


def _build_motion_bridge_cue(
    prev_shot: ShotSpec | None,
    cur_shot_type: str,
    subject_label: str,
) -> str:
    if prev_shot is None:
        return ""
    if prev_shot.shot_type == ShotType.CHARACTER_ACTION.value:
        return f"continuing {subject_label}'s kinetic follow-through momentum from {prev_shot.shot_id} into {cur_shot_type}"
    if prev_shot.shot_type == ShotType.DIALOGUE_SPEAKING.value:
        return f"carrying {subject_label}'s exact head-turn and gaze vector smoothly from {prev_shot.shot_id}"
    return f"matching fluid camera glide and posture continuity from {prev_shot.shot_id} into {cur_shot_type}"


class ShotDirector:
    """Decomposes scenes into generative-motion shots aligned to 1.0x audio with V5.2 180-axis coverage."""

    def plan_coverage_setups(
        self,
        scene: SceneSpec,
        *,
        bible: WorldBible | None = None,
    ) -> tuple[SceneFloorplan | None, list[CameraSetupSpec]]:
        """Return (floorplan, camera_setups) for Walter Murch tripod coverage respecting 180-degree axis."""
        vis_chars = [
            str(c).strip()
            for c in (scene.characters_present or [])
            if str(c).strip() and str(c).strip().lower() != "narrator"
        ]
        names = _char_name_map(bible)
        floorplan = scene.floorplan
        if floorplan is None and len(vis_chars) >= 2:
            floorplan = SceneFloorplan(
                axis_180_left_char_id=vis_chars[0],
                axis_180_right_char_id=vis_chars[1],
            )
        elif floorplan is None and len(vis_chars) == 1:
            floorplan = SceneFloorplan(axis_180_left_char_id=vis_chars[0])

        if floorplan is not None:
            for idx_c, cid_c in enumerate(vis_chars):
                if (
                    cid_c
                    and cid_c != floorplan.axis_180_left_char_id
                    and cid_c != floorplan.axis_180_right_char_id
                    and cid_c not in floorplan.eye_line_map
                ):
                    floorplan.eye_line_map[cid_c] = (
                        "screen_right" if idx_c % 2 == 0 else "screen_left"
                    )

        if scene.camera_setups:
            return floorplan, list(scene.camera_setups)

        default_zone = scene.sub_zones[0].sub_zone_id if scene.sub_zones else "main_zone"
        left_cid = floorplan.axis_180_left_char_id if floorplan else (vis_chars[0] if vis_chars else "")
        right_cid = floorplan.axis_180_right_char_id if floorplan else (vis_chars[1] if len(vis_chars) >= 2 else "")
        left_name = names.get(left_cid, left_cid or "Character A")
        right_name = names.get(right_cid, right_cid or "Character B")

        setups: list[CameraSetupSpec] = [
            CameraSetupSpec(
                setup_id="SETUP_A_ESTABLISHING",
                sub_zone_id=default_zone,
                focal_mm=35,
                support_mode="tripod_locked",
                shot_scale="WS",
                primary_char_id=right_cid or left_cid,
                visible_char_ids=list(vis_chars),
                framing_prompt_en=(
                    "Tripod-locked 35mm medium-wide establishing shot revealing spatial geography and morning atmosphere"
                ),
            )
        ]
        if left_cid and right_cid:
            setups.extend(
                [
                    CameraSetupSpec(
                        setup_id="SETUP_B_2SHOT_MASTER",
                        sub_zone_id=default_zone,
                        focal_mm=35,
                        support_mode="tripod_locked",
                        shot_scale="MS",
                        primary_char_id=left_cid,
                        visible_char_ids=[left_cid, right_cid],
                        framing_prompt_en=(
                            f"Tripod-locked 35mm medium two-shot: {left_name} seated on frame-left facing screen-right, "
                            f"{right_name} seated on frame-right facing screen-left across the central focal area"
                        ),
                    ),
                    CameraSetupSpec(
                        setup_id="SETUP_C_LEFT_MCU",
                        sub_zone_id=default_zone,
                        focal_mm=50,
                        support_mode="tripod_locked",
                        shot_scale="OTS",
                        primary_char_id=left_cid,
                        visible_char_ids=[left_cid, right_cid],
                        framing_prompt_en=(
                            f"Tripod-locked 50mm over-the-shoulder medium close-up favoring {left_name} on frame-left "
                            f"looking screen-right past subtle foreground shoulder hint of {right_name} on far frame-right"
                        ),
                    ),
                    CameraSetupSpec(
                        setup_id="SETUP_D_RIGHT_MCU",
                        sub_zone_id=default_zone,
                        focal_mm=50,
                        support_mode="tripod_locked",
                        shot_scale="OTS",
                        primary_char_id=right_cid,
                        visible_char_ids=[left_cid, right_cid],
                        framing_prompt_en=(
                            f"Tripod-locked 50mm over-the-shoulder medium close-up favoring {right_name} on frame-right "
                            f"looking screen-left past subtle foreground shoulder hint of {left_name} on far frame-left"
                        ),
                    ),
                    CameraSetupSpec(
                        setup_id="SETUP_E_PROP_INSERT",
                        sub_zone_id=default_zone,
                        focal_mm=85,
                        support_mode="tripod_locked",
                        shot_scale="ECU",
                        primary_char_id=right_cid,
                        visible_char_ids=[left_cid, right_cid],
                        camera_motion_style="rack_focus",
                        framing_prompt_en=(
                            "Tripod-locked 85mm close-up tabletop insert framing hands and shared meal props in warm firelight, "
                            "clay stove positioned safely in far background corner away from hands, unobstructed reach with zero flame blocking arms"
                        ),
                    ),
                    CameraSetupSpec(
                        setup_id="SETUP_F_LEFT_CU",
                        sub_zone_id=default_zone,
                        focal_mm=85,
                        support_mode="tripod_locked",
                        shot_scale="CU",
                        primary_char_id=left_cid,
                        visible_char_ids=[left_cid],
                        camera_motion_style="slow_push_in",
                        framing_prompt_en=(
                            f"Intimate 85mm emotional close-up of {left_name} on frame-left looking screen-right, "
                            f"subtle expressive eye glint and authentic micro-expressions in soft shallow depth of field"
                        ),
                    ),
                    CameraSetupSpec(
                        setup_id="SETUP_G_RIGHT_CU",
                        sub_zone_id=default_zone,
                        focal_mm=85,
                        support_mode="tripod_locked",
                        shot_scale="CU",
                        primary_char_id=right_cid,
                        visible_char_ids=[right_cid],
                        camera_motion_style="slow_push_in",
                        framing_prompt_en=(
                            f"Intimate 85mm emotional close-up of {right_name} on frame-right looking screen-left, "
                            f"expressive eyes and natural facial warmth in soft shallow depth of field"
                        ),
                    ),
                ]
            )
            for idx_extra, extra_cid in enumerate(vis_chars):
                if not extra_cid or extra_cid in {left_cid, right_cid}:
                    continue
                extra_name = names.get(extra_cid, extra_cid)
                extra_side = (
                    floorplan.screen_side_for(extra_cid) if floorplan is not None else ""
                ) or ("frame-left" if idx_extra % 2 == 0 else "frame-right")
                if extra_side == "frame-right":
                    look_dir = "screen-left"
                    opp_id, opp_name, opp_side = left_cid, left_name, "far frame-left"
                else:
                    extra_side = "frame-left"
                    look_dir = "screen-right"
                    opp_id, opp_name, opp_side = right_cid, right_name, "far frame-right"
                setups.append(
                    CameraSetupSpec(
                        setup_id=f"SETUP_MCU_{extra_cid.upper()}",
                        sub_zone_id=default_zone,
                        focal_mm=50,
                        support_mode="tripod_locked",
                        shot_scale="OTS",
                        primary_char_id=extra_cid,
                        visible_char_ids=[extra_cid, opp_id] if opp_id else [extra_cid],
                        framing_prompt_en=(
                            f"Tripod-locked 50mm over-the-shoulder medium close-up favoring {extra_name} on {extra_side} "
                            f"looking {look_dir} past subtle foreground shoulder hint of {opp_name} on {opp_side}"
                        ),
                    )
                )
        elif left_cid:
            setups.append(
                CameraSetupSpec(
                    setup_id="SETUP_C_SOLO_MCU",
                    sub_zone_id=default_zone,
                    focal_mm=50,
                    support_mode="tripod_locked",
                    shot_scale="MCU",
                    primary_char_id=left_cid,
                    visible_char_ids=[left_cid],
                    framing_prompt_en=(
                        f"Tripod-locked 50mm medium close-up of {left_name} on frame-left looking screen-right"
                    ),
                )
            )
        return floorplan, setups

    def build_setup_keyframe_prompt(
        self,
        setup: CameraSetupSpec,
        scene: SceneSpec,
        *,
        bible: WorldBible | None = None,
        preset: GenrePreset | None = None,
        aspect_ratio: str = "16:9",
    ) -> str:
        """Build Stage-1 Google Flow Create-Image prompt for a Tripod Master Camera Setup."""
        orient = "portrait 9:16" if str(aspect_ratio).strip() == "9:16" else "landscape 16:9"
        parts: list[str] = [f"Create 1 photorealistic {orient} cinema still frame"]
        if preset is not None and preset.visual_style_prompt.strip():
            parts.append(separate_paired_concepts(preset.visual_style_prompt.strip()))

        sub_zone_obj = next(
            (sz for sz in (scene.sub_zones or []) if sz.sub_zone_id == setup.sub_zone_id),
            None,
        )
        if sub_zone_obj is not None and sub_zone_obj.empty_plate_prompt_en.strip():
            parts.append(f"Sub-Zone ({sub_zone_obj.zone_type}): {sub_zone_obj.empty_plate_prompt_en.strip()}")
        elif bible is not None and scene.setting_key in bible.locations:
            parts.append(f"Setting: {separate_paired_concepts(bible.locations[scene.setting_key].strip())}")

        if setup.framing_prompt_en.strip():
            parts.append(f"Camera Setup ({setup.focal_mm}mm tripod-locked): {setup.framing_prompt_en.strip()}")

        floorplan = scene.floorplan
        names = _char_name_map(bible)
        vis_ids = setup.visible_char_ids or [
            c for c in (scene.characters_present or []) if str(c).strip().lower() != "narrator"
        ]
        solo_vis = [c for c in vis_ids if str(c).strip().lower() != "narrator"]
        if len(solo_vis) == 1 and setup.shot_scale.upper() != "ECU":
            solo_id = solo_vis[0]
            solo_name = sanitize_flow_prompt_syntax(names.get(solo_id, solo_id))
            parts.append(
                f"Solo Framing Lock: ONLY {solo_name} visible inside frame, strictly zero other people, "
                "no offscreen person entering frame, no foreground shoulders, no bystanders, no strangers"
            )
        elif (
            len(solo_vis) >= 2
            and floorplan is not None
            and floorplan.axis_180_left_char_id
            and floorplan.axis_180_right_char_id
            and setup.shot_scale.upper() != "ECU"
        ):
            l_name = names.get(floorplan.axis_180_left_char_id, floorplan.axis_180_left_char_id)
            r_name = names.get(floorplan.axis_180_right_char_id, floorplan.axis_180_right_char_id)
            parts.append(
                f"180-Degree Axis Lock: {l_name} strictly on frame-left facing screen-right; "
                f"{r_name} strictly on frame-right facing screen-left"
            )

        if bible is not None and vis_ids and setup.shot_scale.upper() != "ECU":
            wardrobes = _resolve_shot_wardrobes(scene, vis_ids, bible, None)
            c_clauses: list[str] = []
            for cid in vis_ids:
                prof = bible.characters.get(cid)
                if prof is None or prof.name.lower() == "narrator":
                    continue
                clean_name = sanitize_flow_prompt_syntax(prof.name)
                anchor = prof.identity_anchor_prompt()
                costume = prof.resolve_wardrobe_prompt(wardrobes.get(cid, ""))
                desc = ", ".join(p for p in (anchor, costume) if p)
                c_clauses.append(f"{clean_name} ({desc})" if desc else clean_name)
            if c_clauses:
                parts.append("Characters: " + "; ".join(c_clauses))

        parts.append(
            "Clean film frame, natural shallow depth of field, zero UI overlays, zero text, "
            "zero character name labels, zero subtitles, zero watermark"
        )
        return sanitize_flow_prompt_syntax(". ".join(p.rstrip(".") for p in parts if p) + ".")

    def build_post_action_keyframe_prompt(
        self,
        beat: ActingBeat,
        setup: CameraSetupSpec,
        scene: SceneSpec,
        *,
        bible: WorldBible | None = None,
        preset: GenrePreset | None = None,
        aspect_ratio: str = "16:9",
    ) -> str:
        """Build Stage-1 target State_B keyframe prompt so Start+End Frame & Stateful Anchor Mutation preserve changed props."""
        base_prompt = self.build_setup_keyframe_prompt(
            setup,
            scene,
            bible=bible,
            preset=preset,
            aspect_ratio=aspect_ratio,
        ).rstrip(".")
        state_clauses: list[str] = []
        if beat.post_action_keyframe_prompt_en.strip():
            state_clauses.append(beat.post_action_keyframe_prompt_en.strip())
        if beat.prop_mutations:
            mut_desc = "; ".join(f"{k}: {v}" for k, v in beat.prop_mutations.items() if k and v)
            if mut_desc:
                state_clauses.append(f"Updated Prop State after action: {mut_desc}")
        if not state_clauses and beat.action_delta_en.strip():
            state_clauses.append(f"Completed Post-Action State: {beat.action_delta_en.strip()}")
        retired = (
            scene.floorplan.retired_props_at(beat.prop_state)
            if (scene.floorplan is not None and beat.prop_state)
            else []
        )
        merged = ". ".join([base_prompt, *state_clauses]).strip() + "."
        return sanitize_flow_prompt_syntax(merged, retired_props=retired)

    def _split_v52_cinematic_coverage(
        self,
        scene: SceneSpec,
        total_ms: int,
        *,
        reality_turns: list[Any],
        turn_timings: list[dict[str, Any]] | None,
        bible: WorldBible | None,
        preset: GenrePreset | None,
        dialogue_prompt_mode: str,
        silence_windows: list[tuple[int, int]] | None,
        memory: StoryMemory | None,
        prev_scene_last_shot: ShotSpec | None,
        setting_cut: bool,
        epoch_cut: bool,
        strict_physical_state: bool,
        running_daily_wardrobes: dict[str, str] | None,
    ) -> list[ShotSpec]:
        """Segment scene using CameraSetupBank + ActingBeat + turn_timings with <= 4.90s hard ceiling."""
        floorplan, setups = self.plan_coverage_setups(scene, bible=bible)
        setup_map: dict[str, CameraSetupSpec] = {cs.setup_id: cs for cs in setups}
        default_setup = setups[0] if setups else None
        names_map = _char_name_map(bible)
        is_combat = _is_combat_or_weapon_scene(scene)
        eff_tick = _resolve_scene_tick(scene)
        active_injuries = _collect_active_injuries(memory, scene.characters_present or [], eff_tick)
        spirit_profiles = _collect_spirit_profiles(scene.characters_present or [], bible)
        _clean_vis, vis_spirit_violation = sanitize_spirit_physical_interaction(
            scene.visual_prompt, spirit_profiles
        )
        explicit_v52_flow = bool(scene.camera_setups or scene.acting_beats)
        # 4850 ms (<= 117 frames @ 24fps = 4.875s) ensures largest-remainder quantization never exceeds 4.90s
        safe_max_ms = min(round(FLOW_5S_SAFE_MAX_SEC * 1000), 4850)
        ideal_max_ms = 4700
        min_beat_ms = round(FLOW_5S_MIN_SEC * 1000)  # 2400 ms

        turn_by_idx: dict[int, Any] = {}
        for pos, t_obj in enumerate(reality_turns):
            t_i = int(getattr(t_obj, "turn_index", pos) if getattr(t_obj, "turn_index", None) is not None else pos)
            turn_by_idx[t_i] = t_obj

        # Build canonical beat sequence
        raw_beats: list[ActingBeat] = list(scene.acting_beats or [])
        if not raw_beats:
            left_cid = floorplan.axis_180_left_char_id if floorplan else ""
            right_cid = floorplan.axis_180_right_char_id if floorplan else ""
            for pos, t_obj in enumerate(reality_turns):
                t_i = int(getattr(t_obj, "turn_index", pos) if getattr(t_obj, "turn_index", None) is not None else pos)
                sp_id = str(getattr(t_obj, "speaker_id", "") or "narrator").strip()
                sp_role = str(getattr(t_obj, "speaker_role", "") or scene.speaker_role).strip()
                sp_name = str(getattr(t_obj, "speaker_name", "") or "").strip()
                if not sp_name and sp_id and bible is not None and sp_id in bible.characters:
                    sp_name = bible.characters[sp_id].name
                txt = str(getattr(t_obj, "text", "") or "").strip()
                if sp_id.lower() == "narrator" or sp_role == VoiceRole.NARRATOR.value:
                    chosen_setup = "SETUP_A_ESTABLISHING" if pos == 0 else "SETUP_B_2SHOT_MASTER"
                elif sp_id == left_cid and "SETUP_C_LEFT_MCU" in setup_map:
                    chosen_setup = "SETUP_C_LEFT_MCU"
                elif sp_id == right_cid and "SETUP_D_RIGHT_MCU" in setup_map:
                    chosen_setup = "SETUP_D_RIGHT_MCU"
                elif sp_id and f"SETUP_MCU_{sp_id.upper()}" in setup_map:
                    chosen_setup = f"SETUP_MCU_{sp_id.upper()}"
                else:
                    matched_mcu = next(
                        (
                            cs.setup_id
                            for cs in setups
                            if cs.primary_char_id == sp_id
                            and cs.shot_scale.upper() in {"OTS", "MCU", "CU"}
                        ),
                        "",
                    )
                    if matched_mcu:
                        chosen_setup = matched_mcu
                    elif "SETUP_C_SOLO_MCU" in setup_map:
                        chosen_setup = "SETUP_C_SOLO_MCU"
                    else:
                        chosen_setup = default_setup.setup_id if default_setup else ""
                if chosen_setup not in setup_map and default_setup is not None:
                    chosen_setup = default_setup.setup_id
                est_w = max(2.8, len(txt.split()) / 2.6)
                raw_beats.append(
                    ActingBeat(
                        beat_id=f"{scene.scene_id}_beat_{pos + 1:02d}",
                        beat_index=pos,
                        beat_kind="dialogue",
                        turn_index=t_i,
                        speaker_id=sp_id,
                        speaker_name=sp_name,
                        speaker_role=sp_role,
                        dialogue_text=txt,
                        duration_sec=est_w,
                        setup_id=chosen_setup,
                    )
                )
            if not raw_beats:
                fallback_txt = (scene.subtitle_text or "").strip() or (scene.narration_text or "").strip()
                fb_role = str(scene.speaker_role or VoiceRole.NARRATOR.value).strip()
                fb_name = str(scene.speaker_name or "Narrator").strip()
                fb_sp_id = (
                    "narrator"
                    if fb_role == VoiceRole.NARRATOR.value or fb_name.lower() == "narrator"
                    else ""
                )
                if not fb_sp_id and bible is not None:
                    for cid_b, prof_b in bible.characters.items():
                        if prof_b.name.strip().lower() == fb_name.lower():
                            fb_sp_id = cid_b
                            break
                if not fb_sp_id and left_cid and fb_role != VoiceRole.NARRATOR.value:
                    fb_sp_id = left_cid
                if not fallback_txt:
                    chosen_fb_setup = default_setup.setup_id if default_setup else ""
                    raw_beats.append(
                        ActingBeat(
                            beat_id=f"{scene.scene_id}_beat_01",
                            beat_index=0,
                            beat_kind="silent_acting",
                            duration_sec=max(2.4, total_ms / 1000.0),
                            setup_id=chosen_fb_setup,
                            action_delta_en=(scene.visual_prompt or "").strip(),
                        )
                    )
                else:
                    if fb_sp_id == left_cid and "SETUP_C_LEFT_MCU" in setup_map:
                        chosen_fb_setup = "SETUP_C_LEFT_MCU"
                    elif fb_sp_id == right_cid and "SETUP_D_RIGHT_MCU" in setup_map:
                        chosen_fb_setup = "SETUP_D_RIGHT_MCU"
                    elif fb_sp_id and f"SETUP_MCU_{fb_sp_id.upper()}" in setup_map:
                        chosen_fb_setup = f"SETUP_MCU_{fb_sp_id.upper()}"
                    elif "SETUP_C_SOLO_MCU" in setup_map and fb_role != VoiceRole.NARRATOR.value:
                        chosen_fb_setup = "SETUP_C_SOLO_MCU"
                    else:
                        chosen_fb_setup = default_setup.setup_id if default_setup else ""
                    raw_beats.append(
                        ActingBeat(
                            beat_id=f"{scene.scene_id}_beat_01",
                            beat_index=0,
                            beat_kind="dialogue",
                            turn_index=0,
                            speaker_id=fb_sp_id or "narrator",
                            speaker_name=fb_name,
                            speaker_role=fb_role,
                            dialogue_text=fallback_txt,
                            duration_sec=max(2.4, total_ms / 1000.0),
                            setup_id=chosen_fb_setup,
                        )
                    )

        # Resolve exact millisecond window [b_start_ms, b_end_ms] for every beat without crossing speakers
        beat_windows_ms: list[tuple[ActingBeat, int, int, str]] = []
        timing_by_beat: dict[int, tuple[int, int]] = {}
        timing_by_turn: dict[int, tuple[int, int]] = {}
        for item in turn_timings or []:
            if not isinstance(item, dict):
                continue
            s_val = round(max(0.0, float(item.get("start_sec") or 0.0)) * 1000)
            e_val = round(max(float(item.get("start_sec") or 0.0), float(item.get("end_sec") or 0.0)) * 1000)
            if item.get("beat_index") is not None and e_val > s_val:
                timing_by_beat[int(item["beat_index"])] = (s_val, e_val)
            if item.get("turn_index") is not None and e_val > s_val:
                t_k = int(item["turn_index"])
                if t_k in timing_by_turn:
                    prev_s, prev_e = timing_by_turn[t_k]
                    timing_by_turn[t_k] = (min(prev_s, s_val), max(prev_e, e_val))
                else:
                    timing_by_turn[t_k] = (s_val, e_val)

        if len(timing_by_beat) == len(raw_beats) and raw_beats:
            ordered_b = sorted(raw_beats, key=lambda b: int(b.beat_index))
            cursor_b = 0
            for pos_b, b_obj in enumerate(ordered_b):
                _s_raw, e_raw = timing_by_beat[int(b_obj.beat_index)]
                b_s = cursor_b
                b_e = total_ms if pos_b == len(ordered_b) - 1 else max(b_s + 200, min(total_ms, e_raw))
                cursor_b = b_e
                b_txt = (
                    b_obj.dialogue_text.strip()
                    if b_obj.beat_kind == "dialogue"
                    else ""
                )
                if b_obj.beat_kind == "dialogue" and not b_txt and b_obj.turn_index is not None:
                    t_ref = turn_by_idx.get(int(b_obj.turn_index))
                    if t_ref is not None:
                        b_txt = str(getattr(t_ref, "text", "") or "").strip()
                beat_windows_ms.append((b_obj, b_s, b_e, b_txt))
        elif timing_by_turn and all(b.beat_kind == "dialogue" and b.turn_index in timing_by_turn for b in raw_beats):
            # Group beats by turn_index so multiple beats on one turn partition that turn's exact audio span
            cursor_b = 0
            n_b = len(raw_beats)
            idx_b = 0
            while idx_b < n_b:
                t_k = int(raw_beats[idx_b].turn_index)  # type: ignore[arg-type]
                grp: list[ActingBeat] = []
                while idx_b < n_b and raw_beats[idx_b].turn_index == t_k:
                    grp.append(raw_beats[idx_b])
                    idx_b += 1
                _ts, te = timing_by_turn[t_k]
                # Extend turn end up to next turn's start (absorbs inter-turn breath pause cleanly)
                if idx_b < n_b and raw_beats[idx_b].turn_index in timing_by_turn:
                    next_ts, _ = timing_by_turn[int(raw_beats[idx_b].turn_index)]  # type: ignore[arg-type]
                    span_end = max(cursor_b + 200 * len(grp), min(total_ms, next_ts))
                else:
                    span_end = total_ms
                span_start = cursor_b
                span_len = max(len(grp) * 200, span_end - span_start)
                weights_g = [max(0.5, float(g.duration_sec or 1.0)) for g in grp]
                w_sum_g = sum(weights_g)
                t_ref = turn_by_idx.get(t_k)
                full_turn_txt = str(getattr(t_ref, "text", "") or "").strip() if t_ref is not None else ""
                has_explicit_beat_txt = all(bool(g.dialogue_text.strip()) for g in grp)
                turn_clauses = _split_clauses(full_turn_txt) if not has_explicit_beat_txt else []
                g_cuts = [span_start]
                running_w = 0.0
                for g_i, gw in enumerate(weights_g[:-1]):
                    running_w += gw
                    g_cuts.append(span_start + round(span_len * (running_w / w_sum_g)))
                g_cuts.append(span_end)
                if not has_explicit_beat_txt and len(grp) > 1 and full_turn_txt:
                    _, g_slices = _compute_shot_boundaries_ms(
                        total_ms=max(100, span_end - span_start),
                        n_shots=len(grp),
                        min_shot_ms=200,
                        max_shot_ms=max(500, span_end - span_start),
                        clauses=turn_clauses or [full_turn_txt],
                    )
                else:
                    g_slices = [
                        (g.dialogue_text.strip() or (full_turn_txt if len(grp) == 1 else ""))
                        for g in grp
                    ]
                for g_pos, g_obj in enumerate(grp):
                    beat_windows_ms.append((g_obj, g_cuts[g_pos], g_cuts[g_pos + 1], g_slices[g_pos]))
                cursor_b = span_end
        else:
            # Proportional allocation by beat duration weights (with turn text partitioned across same-turn beats)
            weights_all: list[float] = []
            for b_obj in raw_beats:
                if (
                    b_obj.beat_kind == "dialogue"
                    and b_obj.turn_index is not None
                    and int(b_obj.turn_index) in timing_by_turn
                ):
                    ts_v, te_v = timing_by_turn[int(b_obj.turn_index)]
                    same_turn_cnt = max(
                        1,
                        sum(1 for x in raw_beats if x.beat_kind == "dialogue" and x.turn_index == b_obj.turn_index),
                    )
                    weights_all.append(max(0.5, (te_v - ts_v) / 1000.0 / same_turn_cnt))
                else:
                    weights_all.append(max(0.5, float(b_obj.duration_sec or 3.0)))
            w_total = max(0.1, sum(weights_all))
            # Partition turn texts across beats sharing a turn_index when beat.dialogue_text is empty
            turn_beat_indices: dict[int, list[int]] = {}
            for b_i, b_obj in enumerate(raw_beats):
                if b_obj.beat_kind == "dialogue" and b_obj.turn_index is not None:
                    turn_beat_indices.setdefault(int(b_obj.turn_index), []).append(b_i)
            resolved_texts: list[str] = [
                (b.dialogue_text.strip() if b.beat_kind == "dialogue" else "")
                for b in raw_beats
            ]
            for t_k, b_indices in turn_beat_indices.items():
                if any(resolved_texts[i] for i in b_indices):
                    continue
                t_ref = turn_by_idx.get(t_k)
                t_txt = str(getattr(t_ref, "text", "") or "").strip() if t_ref is not None else ""
                if not t_txt:
                    continue
                if len(b_indices) == 1:
                    resolved_texts[b_indices[0]] = t_txt
                else:
                    words = t_txt.split()
                    sub_w = [weights_all[i] for i in b_indices]
                    sw_sum = sum(sub_w)
                    prev_w = 0
                    acc_w = 0.0
                    for pos_idx, bi in enumerate(b_indices):
                        acc_w += sub_w[pos_idx]
                        if pos_idx == len(b_indices) - 1:
                            nw = len(words)
                        else:
                            nw = max(prev_w, min(len(words), round(len(words) * (acc_w / sw_sum))))
                        resolved_texts[bi] = " ".join(words[prev_w:nw]).strip()
                        prev_w = nw

            cursor_b = 0
            acc_weight = 0.0
            for b_i, (b_obj, bw) in enumerate(zip(raw_beats, weights_all)):
                acc_weight += bw
                b_s = cursor_b
                if b_i == len(raw_beats) - 1:
                    b_e = total_ms
                else:
                    b_e = max(b_s + 200, min(total_ms - (len(raw_beats) - 1 - b_i) * 200, round(total_ms * (acc_weight / w_total))))
                cursor_b = b_e
                beat_windows_ms.append((b_obj, b_s, b_e, resolved_texts[b_i]))

        # Expand any beat > 4.90s (4900 ms) into sub-shots strictly <= 4.90s
        shots: list[ShotSpec] = []
        seen_setups: set[str] = set()
        base_cast = [str(c).strip() for c in (scene.characters_present or []) if str(c).strip()]

        for b_obj, b_s_ms, b_e_ms, b_text in beat_windows_ms:
            span_ms = max(200, b_e_ms - b_s_ms)
            n_sub = max(1, math.ceil(span_ms / safe_max_ms))
            if span_ms > ideal_max_ms and n_sub == 1 and span_ms > safe_max_ms:
                n_sub = 2

            if n_sub == 1:
                sub_cuts = [b_s_ms, b_e_ms]
                sub_texts = [b_text if b_obj.beat_kind == "dialogue" else ""]
            else:
                local_sil = [
                    (max(0, s0 - b_s_ms), min(span_ms, e0 - b_s_ms))
                    for s0, e0 in (silence_windows or [])
                    if e0 > b_s_ms and s0 < b_e_ms
                ]
                eff_min_ms = min(min_beat_ms, span_ms // n_sub)
                rel_cuts, sub_texts = _compute_shot_boundaries_ms(
                    total_ms=span_ms,
                    n_shots=n_sub,
                    min_shot_ms=max(200, eff_min_ms),
                    max_shot_ms=safe_max_ms,
                    clauses=_split_clauses(b_text) if (b_obj.beat_kind == "dialogue" and b_text) else [],
                    silence_windows_ms=local_sil,
                )
                sub_cuts = [b_s_ms + rc for rc in rel_cuts]
                if b_obj.beat_kind != "dialogue":
                    sub_texts = [""] * n_sub

            t_ref = (
                turn_by_idx.get(int(b_obj.turn_index))
                if b_obj.turn_index is not None
                else None
            )
            sp_id = (
                b_obj.speaker_id.strip()
                or (str(getattr(t_ref, "speaker_id", "") or "").strip() if t_ref is not None else "")
                or ("narrator" if b_obj.beat_kind == "dialogue" else "")
            )
            sp_role = (
                b_obj.speaker_role.strip()
                or (str(getattr(t_ref, "speaker_role", "") or "").strip() if t_ref is not None else "")
                or (scene.speaker_role if b_obj.beat_kind == "dialogue" else VoiceRole.NARRATOR.value)
            )
            sp_name = (
                b_obj.speaker_name.strip()
                or (str(getattr(t_ref, "speaker_name", "") or "").strip() if t_ref is not None else "")
            )
            if not sp_name and sp_id and bible is not None and sp_id in bible.characters:
                sp_name = bible.characters[sp_id].name
            if not sp_name:
                sp_name = scene.speaker_name if sp_role != VoiceRole.NARRATOR.value else "Narrator"
            sp_name = sanitize_flow_prompt_syntax(sp_name) or sp_name

            for sub_i in range(n_sub):
                shot_index = len(shots) + 1
                prev_sh = shots[-1] if shots else prev_scene_last_shot

                # Choose setup for this sub-shot (insert listener reaction cutaway in middle of 3+ sub-shots if available)
                cur_setup_id = b_obj.setup_id.strip()
                is_listener_cut = bool(b_obj.listener_reaction)
                if not cur_setup_id and default_setup is not None:
                    cur_setup_id = default_setup.setup_id
                if (
                    n_sub >= 3
                    and sub_i == 1
                    and b_obj.beat_kind == "dialogue"
                    and not b_obj.listener_reaction
                    and floorplan is not None
                ):
                    cur_setup_obj_0 = setup_map.get(cur_setup_id)
                    cur_zone_0 = cur_setup_obj_0.sub_zone_id if cur_setup_obj_0 else b_obj.sub_zone_id
                    if sp_id == floorplan.axis_180_left_char_id:
                        opp_cid = floorplan.axis_180_right_char_id
                    elif sp_id == floorplan.axis_180_right_char_id:
                        opp_cid = floorplan.axis_180_left_char_id
                    elif sp_id and floorplan.screen_side_for(sp_id) == "frame-left":
                        opp_cid = floorplan.axis_180_right_char_id
                    elif sp_id and floorplan.screen_side_for(sp_id) == "frame-right":
                        opp_cid = floorplan.axis_180_left_char_id
                    else:
                        opp_cid = ""
                    if opp_cid:
                        opp_setup = next(
                            (
                                cs
                                for cs in setups
                                if cs.primary_char_id == opp_cid
                                and (not cur_zone_0 or cs.sub_zone_id == cur_zone_0)
                                and cs.shot_scale.upper() in {"OTS", "MCU"}
                            ),
                            None,
                        )
                        if opp_setup is not None:
                            cur_setup_id = opp_setup.setup_id
                            is_listener_cut = True

                setup_obj = setup_map.get(cur_setup_id, default_setup)
                # A1 — thoại không được đặt trên shot wide/medium/ECU (môi không nhìn rõ):
                # dời về setup CU/OTS/MCU thấy người nói; thiếu thì tự tạo SETUP_LIPSYNC_<id>.
                if (
                    b_obj.beat_kind == "dialogue"
                    and b_text.strip()
                    and sp_id
                    and sp_id.lower() != "narrator"
                    and not is_listener_cut
                    and str(getattr(setup_obj, "shot_scale", "") or "").strip().upper()
                    not in DIALOGUE_CLOSE_SCALES
                ):
                    _prefer_zone = (
                        str(getattr(setup_obj, "sub_zone_id", "") or "").strip()
                        or str(getattr(b_obj, "sub_zone_id", "") or "").strip()
                    )
                    alt_setup = pick_dialogue_closeup_setup(
                        setups, sp_id, prefer_zone=_prefer_zone
                    )
                    if alt_setup is None:
                        alt_setup = _synthesize_closeup_setup(
                            setups, sp_id, sp_name, prefer_zone=_prefer_zone
                        )
                        setups.append(alt_setup)
                        setup_map[str(alt_setup.setup_id)] = alt_setup
                        if scene.camera_setups is None:
                            scene.camera_setups = []
                        if all(
                            str(cs.setup_id) != str(alt_setup.setup_id)
                            for cs in scene.camera_setups
                        ):
                            scene.camera_setups.append(alt_setup)
                    setup_obj = alt_setup
                    cur_setup_id = str(alt_setup.setup_id)
                eff_setup_id = setup_obj.setup_id if setup_obj is not None else cur_setup_id
                eff_sub_zone = (
                    b_obj.sub_zone_id.strip()
                    or (setup_obj.sub_zone_id if setup_obj is not None else "")
                )
                setup_scale = setup_obj.shot_scale.upper() if setup_obj is not None else ""

                # Preserve canonical cast order (never flip 180-degree order by speaker!)
                if setup_obj is not None and setup_obj.visible_char_ids:
                    vis_for_shot = list(setup_obj.visible_char_ids)
                    shot_cast = [c for c in base_cast if c in vis_for_shot or c.lower() == "narrator"]
                    for vc in vis_for_shot:
                        if vc not in shot_cast:
                            shot_cast.append(vc)
                else:
                    shot_cast = list(base_cast)
                # A1 — người nói phải có mặt trong cast của shot (tránh bị phân loại
                # nhầm thành listener_reaction khi setup không khai báo visible_char_ids).
                if (
                    b_obj.beat_kind == "dialogue"
                    and sp_id
                    and sp_id.lower() != "narrator"
                    and not is_listener_cut
                    and not (setup_obj is not None and setup_obj.visible_char_ids)
                    and sp_id not in shot_cast
                ):
                    shot_cast.append(sp_id)

                has_vis_actor = bool(
                    [c for c in shot_cast if str(c).strip().lower() != "narrator"]
                )
                sub_zone_changed = bool(
                    prev_sh is not None
                    and getattr(prev_sh, "sub_zone_id", "")
                    and eff_sub_zone
                    and prev_sh.sub_zone_id != eff_sub_zone
                )
                prev_is_env_no_actor = bool(
                    prev_sh is not None
                    and prev_sh.shot_type == ShotType.ENVIRONMENT_DYNAMIC.value
                    and not _shot_has_visible_actor(prev_sh)
                )
                scene_cut_reset = bool(
                    sub_zone_changed
                    or (prev_is_env_no_actor and has_vis_actor)
                    or (shot_index == 1 and (setting_cut or epoch_cut))
                )

                # Determine TransitionKind & first-frame chaining
                if shot_index == 1 or scene_cut_reset:
                    trans_kind = (
                        TransitionKind.RETURN_TO_SETUP.value
                        if eff_setup_id
                        else TransitionKind.ANGLE_CUT.value
                    )
                    chain_prev = False
                elif sub_i > 0 and prev_sh is not None and prev_sh.setup_id == eff_setup_id:
                    trans_kind = TransitionKind.SEAMLESS_CHAIN.value
                    chain_prev = True
                elif b_obj.transition_kind == TransitionKind.SEAMLESS_CHAIN.value and (
                    prev_sh is not None and prev_sh.setup_id == eff_setup_id
                ):
                    trans_kind = TransitionKind.SEAMLESS_CHAIN.value
                    chain_prev = True
                elif eff_setup_id and eff_setup_id in seen_setups:
                    trans_kind = TransitionKind.RETURN_TO_SETUP.value
                    chain_prev = False
                else:
                    trans_kind = b_obj.transition_kind or TransitionKind.ANGLE_CUT.value
                    if trans_kind == TransitionKind.SEAMLESS_CHAIN.value and (
                        prev_sh is None or prev_sh.setup_id != eff_setup_id
                    ):
                        trans_kind = TransitionKind.ANGLE_CUT.value
                    chain_prev = trans_kind == TransitionKind.SEAMLESS_CHAIN.value

                # V5.4 Age & Face Drift Cap: never chain > 1 consecutive SEAMLESS_CHAIN on CU/MCU shots;
                # reset cleanly back to the locked tripod setup anchor keyframe instead.
                if (
                    chain_prev
                    and setup_scale in {"CU", "MCU"}
                    and prev_sh is not None
                    and getattr(prev_sh, "transition_kind", "") == TransitionKind.SEAMLESS_CHAIN.value
                    and eff_setup_id
                ):
                    trans_kind = TransitionKind.RETURN_TO_SETUP.value
                    chain_prev = False

                if eff_setup_id:
                    seen_setups.add(eff_setup_id)

                if b_obj.beat_kind == "silent_acting" or setup_scale == "ECU":
                    shot_type = (
                        ShotType.CHARACTER_ACTION.value
                        if has_vis_actor
                        else ShotType.ENVIRONMENT_DYNAMIC.value
                    )
                elif sp_id.lower() == "narrator" or sp_role == VoiceRole.NARRATOR.value:
                    shot_type = (
                        ShotType.ENVIRONMENT_DYNAMIC.value
                        if setup_scale == "WS"
                        else ShotType.CHARACTER_ACTION.value
                    )
                elif chain_prev:
                    shot_type = ShotType.DIALOGUE_SPEAKING.value
                else:
                    shot_type = ShotType.DIALOGUE_SPEAKING.value

                shot_dlg = sub_texts[sub_i].strip() if sub_i < len(sub_texts) else ""
                spoken_flag, blocking_mode = _classify_dialogue_blocking(
                    scene,
                    shot_type,
                    has_vis_actor,
                    dialogue_prompt_mode,
                    shot_dialogue_text=shot_dlg,
                    shot_speaker_role=sp_role,
                    shot_speaker_name=sp_name,
                    shot_speaker_id=sp_id,
                    beat_kind=b_obj.beat_kind,
                    listener_reaction=is_listener_cut,
                    setup_scale=setup_scale,
                    shot_characters_present=shot_cast,
                )

                focus_cid = (
                    (setup_obj.primary_char_id if (is_listener_cut and setup_obj and setup_obj.primary_char_id) else "")
                    or (sp_id if sp_id and sp_id.lower() != "narrator" else "")
                    or (setup_obj.primary_char_id if setup_obj else "")
                )
                focus_name = (
                    names_map.get(focus_cid, "")
                    or (sp_name if sp_name and sp_name.lower() != "narrator" else "")
                    or _pick_subject_short_name(scene, bible)
                )
                focus_name = sanitize_flow_prompt_syntax(focus_name) or focus_name

                blocking = resolve_spatial_blocking(
                    shot_dlg or scene.narration_text,
                    scene.visual_prompt,
                    scene.setting_key,
                    subject_name=focus_name,
                    characters_present=shot_cast,
                    floorplan=floorplan,
                    subject_char_id=focus_cid,
                    char_names=names_map,
                )

                retired_props = (
                    floorplan.retired_props_at(b_obj.prop_state)
                    if (floorplan is not None and b_obj.prop_state)
                    else []
                )
                non_narr_shot_cast = [c for c in shot_cast if str(c).strip().lower() != "narrator"]
                include_gaze_directive = bool(
                    setup_scale != "ECU"
                    and has_vis_actor
                    and (
                        len(non_narr_shot_cast) >= 2
                        or (setup_scale in {"MCU", "OTS", "CU"} and focus_cid in non_narr_shot_cast)
                    )
                )
                gaze_tail = blocking.actor_gaze_directive if include_gaze_directive else ""
                raw_delta = b_obj.action_delta_en.strip()
                if is_listener_cut or blocking_mode == "listener_reaction":
                    listener_delta = (
                        f"{focus_name} listens attentively with warm emotional micro-expressions, "
                        f"natural blinking and gentle nod while maintaining eye-line"
                    )
                    effective_delta = listener_delta
                    actor_base = f"{listener_delta}; {gaze_tail}".strip("; ")
                elif raw_delta:
                    effective_delta = raw_delta
                    if spoken_flag:
                        actor_base = "; ".join(
                            p
                            for p in (
                                raw_delta,
                                f"{focus_name} speaks naturally in Vietnamese with realistic lip movement",
                                gaze_tail,
                            )
                            if p
                        )
                    else:
                        actor_base = f"{raw_delta}; {gaze_tail}".strip("; ")
                else:
                    effective_delta = ""
                    actor_base = _build_actor_motion_prompt(
                        focus_name,
                        shot_type,
                        has_vis_actor,
                        spoken_flag,
                        gaze_tail or blocking.actor_gaze_directive,
                        blocking.overrides_frontal_speaking,
                        is_combat=is_combat,
                    )

                actor_prompt = sanitize_flow_prompt_syntax(
                    separate_paired_concepts(actor_base),
                    retired_props=retired_props,
                )

                missing_cid = (
                    _find_missing_speaker_id(sp_id, sp_name, sp_role, base_cast, bible)
                    if b_obj.beat_kind == "dialogue"
                    else ""
                )
                shot_defect = "missing_speaker_in_cast" if missing_cid else ""
                if vis_spirit_violation:
                    shot_defect = _append_defect_reason(shot_defect, "spirit_physical_interaction")
                if spirit_profiles:
                    actor_prompt, act_sp_v = sanitize_spirit_physical_interaction(
                        actor_prompt, spirit_profiles
                    )
                    if act_sp_v:
                        shot_defect = _append_defect_reason(shot_defect, "spirit_physical_interaction")
                if active_injuries:
                    actor_injuries = _filter_actor_injuries(
                        actor_prompt, focus_name, active_injuries, bible, shot_cast
                    )
                    if actor_injuries:
                        actor_prompt = sanitize_prompt_for_injuries(
                            actor_prompt, actor_injuries, strict=strict_physical_state
                        )

                env_prompt = sanitize_flow_prompt_syntax(
                    separate_paired_concepts(_build_environment_motion(scene, shot_type, bible, preset)),
                    retired_props=retired_props,
                )
                if setup_obj is not None and setup_obj.framing_prompt_en.strip():
                    cam_raw = setup_obj.framing_prompt_en.strip()
                elif setup_scale in _TRIPOD_CAMERA_TEMPLATES:
                    cam_raw = _TRIPOD_CAMERA_TEMPLATES[setup_scale]
                else:
                    cam_raw = _build_camera_prompt(
                        shot_type,
                        blocking.camera_directive,
                        blocking.overrides_frontal_speaking,
                    )
                cam_prompt = sanitize_flow_prompt_syntax(
                    separate_paired_concepts(cam_raw),
                    retired_props=retired_props,
                )

                s_ms = sub_cuts[sub_i]
                e_ms = sub_cuts[sub_i + 1]
                start_sec = round(s_ms / 1000.0, 3)
                end_sec = round(e_ms / 1000.0, 3)
                dur_sec = round(max(0.1, (e_ms - s_ms) / 1000.0), 3)

                motion_bridge = (
                    _build_motion_bridge_cue(prev_sh, shot_type, focus_name)
                    if chain_prev and not scene_cut_reset
                    else ""
                )
                overlap_pad = 80 if (chain_prev and not scene_cut_reset) else 0
                shot_wardrobes = _resolve_shot_wardrobes(
                    scene, shot_cast, bible, memory, running_daily_wardrobes=running_daily_wardrobes
                )
                active_setup_kf = (
                    setup_obj.active_anchor_path()
                    if (setup_obj is not None and hasattr(setup_obj, "active_anchor_path"))
                    else (str(setup_obj.anchor_keyframe_path or "").strip() if setup_obj is not None else "")
                )
                anchor_kf = active_setup_kf if (setup_obj is not None and not chain_prev) else ""
                flow_mode = (
                    FlowJobMode.FRAMES_TO_VIDEO.value
                    if (explicit_v52_flow or anchor_kf)
                    else ""
                )
                is_last_subshot = sub_i == len(sub_cuts) - 2
                post_kf_path = (
                    str(getattr(b_obj, "post_action_keyframe_path", "") or "").strip()
                    if is_last_subshot
                    else ""
                )
                mut_setups = (
                    list(getattr(b_obj, "mutates_setup_ids", None) or [])
                    if is_last_subshot
                    else []
                )
                if (
                    is_last_subshot
                    and not mut_setups
                    and (post_kf_path or getattr(b_obj, "prop_mutations", None) or getattr(b_obj, "post_action_keyframe_prompt_en", ""))
                    and eff_setup_id
                ):
                    mut_setups = [eff_setup_id]
                cam_motion_style = (
                    str(getattr(b_obj, "camera_motion_style", "") or "").strip()
                    or (str(getattr(setup_obj, "camera_motion_style", "") or "").strip() if setup_obj is not None else "")
                )
                timed_foley = [
                    {
                        "tag": str(tag_s).strip(),
                        "offset_ms": int(getattr(b_obj, "foley_offset_ms", 0) or 0),
                        "gain": 0.55,
                    }
                    for tag_s in (b_obj.sfx_cues or [])
                    if str(tag_s).strip()
                ] if sub_i == 0 else []

                shots.append(
                    ShotSpec(
                        shot_id=f"{scene.scene_id}_shot_{shot_index:02d}",
                        scene_id=scene.scene_id,
                        shot_index=shot_index,
                        shot_type=shot_type,
                        duration_sec=dur_sec,
                        audio_slice_start=start_sec,
                        audio_slice_end=end_sec,
                        actor_motion_prompt=actor_prompt,
                        environment_motion_prompt=env_prompt,
                        camera_prompt=cam_prompt,
                        chain_from_prev_last_frame=chain_prev,
                        dialogue_text=shot_dlg,
                        speaker_role=sp_role,
                        speaker_name=sp_name,
                        setting_key=scene.setting_key,
                        characters_present=shot_cast,
                        first_frame_path=anchor_kf,
                        spoken_in_flow_prompt=spoken_flag,
                        blocking_mode=blocking_mode,
                        camera_blocking=blocking.camera_blocking,
                        gaze_target=blocking.gaze_target,
                        motion_bridge_cue=motion_bridge,
                        overlap_pad_ms=overlap_pad,
                        scene_cut_reset=scene_cut_reset,
                        character_wardrobe_overrides=shot_wardrobes,
                        defect_reason=shot_defect,
                        setup_id=eff_setup_id,
                        sub_zone_id=eff_sub_zone,
                        transition_kind=trans_kind,
                        flow_job_mode=flow_mode,
                        end_frame_path=post_kf_path,
                        prop_state_id=b_obj.prop_state.strip(),
                        action_delta_en=sanitize_flow_prompt_syntax(effective_delta, retired_props=retired_props),
                        speaker_id=sp_id,
                        emotion_directive_en=str(getattr(b_obj, "emotion_directive_en", "") or "").strip(),
                        foley_cues_timed=timed_foley,
                        mutates_setup_ids=mut_setups,
                        post_action_state_tag=(b_obj.prop_state.strip() if mut_setups else ""),
                        preserve_veo_ambience=bool(b_obj.beat_kind == "silent_acting"),
                        camera_motion_style=cam_motion_style,
                    )
                )
        return shots

    def split_scene_into_shots(
        self,
        scene: SceneSpec,
        total_audio_sec: float,
        *,
        bible: WorldBible | None = None,
        preset: GenrePreset | None = None,
        prefer_chain: bool = True,
        dialogue_prompt_mode: str = DialoguePromptMode.CLOSEUP_ONLY.value,
        audio_path: Path | str | None = None,
        memory: StoryMemory | None = None,
        prev_scene_last_shot: ShotSpec | None = None,
        prev_scene: SceneSpec | None = None,
        strict_physical_state: bool = False,
        running_daily_wardrobes: dict[str, str] | None = None,
        turn_timings: list[dict[str, Any]] | None = None,
    ) -> list[ShotSpec]:
        dur_total = round(max(0.1, float(total_audio_sec)), 3)
        total_ms = round(dur_total * 1000)
        dur_total = round(total_ms / 1000.0, 3)

        reality_turns = [
            t
            for t in (getattr(scene, "dialogue_turns", None) or [])
            if bool(getattr(t, "speaking_in_reality", True))
            and str(getattr(t, "text", "") or "").strip()
        ]
        full_text = (scene.subtitle_text or "").strip() or (scene.narration_text or "").strip()
        if not full_text and reality_turns:
            full_text = " ".join(str(t.text).strip() for t in reality_turns).strip()
        clauses = _split_clauses(full_text)
        has_visible_actor = bool(
            [c for c in (scene.characters_present or []) if str(c).strip().lower() != "narrator"]
            or (scene.speaker_name and scene.speaker_name.lower() != "narrator")
        )
        subject_label = _pick_subject_short_name(scene, bible)
        blocking = resolve_spatial_blocking(
            scene.narration_text or full_text,
            scene.visual_prompt,
            scene.setting_key,
            subject_name=subject_label,
            characters_present=scene.characters_present,
        )
        eff_tick = _resolve_scene_tick(scene)
        active_injuries = _collect_active_injuries(
            memory,
            scene.characters_present or [],
            eff_tick,
        )

        prev_env_only = bool(
            prev_scene_last_shot is not None
            and prev_scene_last_shot.shot_type == ShotType.ENVIRONMENT_DYNAMIC.value
            and not _shot_has_visible_actor(prev_scene_last_shot)
        )
        setting_cut = bool(
            prev_scene_last_shot is not None
            and prev_scene_last_shot.setting_key
            and scene.setting_key
            and prev_scene_last_shot.setting_key != scene.setting_key
        )
        epoch_cut = bool(
            prev_scene is not None
            and (
                (str(prev_scene.location_epoch_id or "") != str(scene.location_epoch_id or ""))
                or (bool(prev_scene.is_flashback) != bool(scene.is_flashback))
                or (prev_scene.flashback_target_tick != scene.flashback_target_tick)
            )
        )
        spirit_profiles = _collect_spirit_profiles(scene.characters_present or [], bible)
        _clean_vis, vis_spirit_violation = sanitize_spirit_physical_interaction(
            scene.visual_prompt, spirit_profiles
        )
        is_combat = _is_combat_or_weapon_scene(scene)
        silence_windows = find_silence_breath_windows(audio_path) if audio_path else None

        # Route V5.2 multi-turn / floorplan / CameraSetupBank / ActingBeat scenes through 180-axis coverage!
        use_v52_coverage = bool(
            getattr(scene, "acting_beats", None)
            or getattr(scene, "camera_setups", None)
            or getattr(scene, "floorplan", None)
            or turn_timings
            or len(reality_turns) >= 2
        )
        if use_v52_coverage:
            return self._split_v52_cinematic_coverage(
                scene,
                total_ms,
                reality_turns=reality_turns,
                turn_timings=turn_timings,
                bible=bible,
                preset=preset,
                dialogue_prompt_mode=dialogue_prompt_mode,
                silence_windows=silence_windows,
                memory=memory,
                prev_scene_last_shot=prev_scene_last_shot,
                setting_cut=setting_cut,
                epoch_cut=epoch_cut,
                strict_physical_state=strict_physical_state,
                running_daily_wardrobes=running_daily_wardrobes,
            )

        def _align_shot_turn_cast(
            turn_obj: Any | None,
        ) -> tuple[str, str, str, str, list[str], str]:
            base_cast = [str(c).strip() for c in (scene.characters_present or []) if str(c).strip()]
            if turn_obj is None:
                sp_role = scene.speaker_role
                sp_name = scene.speaker_name
                sp_id = ""
                shot_cast = list(base_cast)
            else:
                sp_id = str(getattr(turn_obj, "speaker_id", "") or "").strip()
                sp_role = str(getattr(turn_obj, "speaker_role", "") or scene.speaker_role).strip() or scene.speaker_role
                sp_name = str(getattr(turn_obj, "speaker_name", "") or "").strip()
                if not sp_name and sp_id and bible is not None and sp_id in bible.characters:
                    sp_name = bible.characters[sp_id].name
                if not sp_name:
                    sp_name = scene.speaker_name
                shot_cast = list(base_cast)

            missing_cid = _find_missing_speaker_id(sp_id, sp_name, sp_role, shot_cast, bible)
            defect = "missing_speaker_in_cast" if missing_cid else ""
            if vis_spirit_violation:
                defect = _append_defect_reason(defect, "spirit_physical_interaction")
            subj = (
                sp_name
                if sp_name and sp_name.lower() != "narrator" and sp_role != VoiceRole.NARRATOR.value
                else subject_label
            )
            return sp_id, sp_role, sp_name, subj, shot_cast, defect

        if dur_total <= MAX_SHOT_SEC:
            shot_type = (
                ShotType.DIALOGUE_SPEAKING.value
                if has_visible_actor
                else ShotType.ENVIRONMENT_DYNAMIC.value
            )
            turn0 = reality_turns[0] if reality_turns else None
            sp_id, sp_role, sp_name, turn_subj, shot_cast, shot_defect = _align_shot_turn_cast(turn0)
            spoken_flag, blocking_mode = _classify_dialogue_blocking(
                scene,
                shot_type,
                has_visible_actor,
                dialogue_prompt_mode,
                shot_dialogue_text=full_text,
                shot_speaker_role=sp_role,
                shot_speaker_name=sp_name,
                shot_speaker_id=sp_id,
            )
            actor_prompt = separate_paired_concepts(
                _build_actor_motion_prompt(
                    turn_subj,
                    shot_type,
                    has_visible_actor,
                    spoken_flag,
                    blocking.actor_gaze_directive,
                    blocking.overrides_frontal_speaking,
                    is_combat=is_combat,
                )
            )
            if spirit_profiles:
                actor_prompt, act_spirit_violation = sanitize_spirit_physical_interaction(
                    actor_prompt, spirit_profiles
                )
                if act_spirit_violation:
                    shot_defect = _append_defect_reason(shot_defect, "spirit_physical_interaction")
            if active_injuries:
                actor_injuries = _filter_actor_injuries(
                    actor_prompt, turn_subj, active_injuries, bible, shot_cast
                )
                if actor_injuries:
                    actor_prompt = sanitize_prompt_for_injuries(
                        actor_prompt, actor_injuries, strict=strict_physical_state
                    )
            env_prompt = separate_paired_concepts(
                _build_environment_motion(scene, shot_type, bible, preset)
            )
            cam_prompt = separate_paired_concepts(
                _build_camera_prompt(
                    shot_type,
                    blocking.camera_directive,
                    blocking.overrides_frontal_speaking,
                )
            )
            scene_cut_reset = bool((prev_env_only and has_visible_actor) or setting_cut or epoch_cut)
            shot_wardrobes = _resolve_shot_wardrobes(
                scene, shot_cast, bible, memory, running_daily_wardrobes=running_daily_wardrobes
            )
            return [
                ShotSpec(
                    shot_id=f"{scene.scene_id}_shot_01",
                    scene_id=scene.scene_id,
                    shot_index=1,
                    shot_type=shot_type,
                    duration_sec=dur_total,
                    audio_slice_start=0.0,
                    audio_slice_end=dur_total,
                    actor_motion_prompt=actor_prompt,
                    environment_motion_prompt=env_prompt,
                    camera_prompt=cam_prompt,
                    chain_from_prev_last_frame=False,
                    dialogue_text=full_text,
                    speaker_role=sp_role,
                    speaker_name=sp_name,
                    setting_key=scene.setting_key,
                    characters_present=shot_cast,
                    spoken_in_flow_prompt=spoken_flag,
                    blocking_mode=blocking_mode,
                    camera_blocking=blocking.camera_blocking,
                    gaze_target=blocking.gaze_target,
                    motion_bridge_cue="",
                    overlap_pad_ms=0,
                    scene_cut_reset=scene_cut_reset,
                    character_wardrobe_overrides=shot_wardrobes,
                    defect_reason=shot_defect,
                    speaker_id=sp_id,
                )
            ]

        min_n = math.ceil(dur_total / MAX_SHOT_SEC)
        if dur_total >= 7.0:
            shot_min_sec = IDEAL_MIN_SHOT_SEC
            max_n = max(min_n, math.floor(dur_total / IDEAL_MIN_SHOT_SEC))
        else:
            shot_min_sec = MIN_SHOT_SEC
            max_n = max(min_n, math.floor(dur_total / MIN_SHOT_SEC))

        ideal_n = round(dur_total / 4.1)
        n_shots = max(min_n, min(max_n, ideal_n))

        min_shot_ms = round(shot_min_sec * 1000)
        max_shot_ms = round(MAX_SHOT_SEC * 1000)
        cuts_ms, text_slices = _compute_shot_boundaries_ms(
            total_ms=total_ms,
            n_shots=n_shots,
            min_shot_ms=min_shot_ms,
            max_shot_ms=max_shot_ms,
            clauses=clauses,
            silence_windows_ms=silence_windows,
        )

        cycle = (
            (SHOT_TYPE_CYCLE if prefer_chain else SHOT_TYPE_CYCLE[:3])
            if has_visible_actor
            else (
                ShotType.ENVIRONMENT_DYNAMIC.value,
                ShotType.FIRST_LAST_CHAIN.value if prefer_chain else ShotType.ENVIRONMENT_DYNAMIC.value,
            )
        )
        shots: list[ShotSpec] = []
        for idx in range(n_shots):
            shot_index = idx + 1
            shot_type = cycle[idx % len(cycle)]
            prev_sh = shots[-1] if shots else prev_scene_last_shot
            prev_is_env_no_actor = bool(
                prev_sh is not None
                and prev_sh.shot_type == ShotType.ENVIRONMENT_DYNAMIC.value
                and not _shot_has_visible_actor(prev_sh)
            )
            scene_cut_reset = bool(
                (prev_is_env_no_actor and has_visible_actor)
                or (idx == 0 and (setting_cut or epoch_cut))
            )
            chain_prev = (
                shot_index > 1
                and shot_type == ShotType.FIRST_LAST_CHAIN.value
                and not scene_cut_reset
            )

            turn_idx = (
                min(len(reality_turns) - 1, (idx * len(reality_turns)) // max(1, n_shots))
                if reality_turns
                else -1
            )
            turn_obj = reality_turns[turn_idx] if turn_idx >= 0 else None
            sp_id, sp_role, sp_name, turn_subj, shot_cast, shot_defect = _align_shot_turn_cast(turn_obj)
            shot_dlg_text = text_slices[idx] or (str(getattr(turn_obj, "text", "") or "").strip() if turn_obj else "")

            s_ms = cuts_ms[idx]
            e_ms = cuts_ms[idx + 1]
            start_sec = round(s_ms / 1000.0, 3)
            end_sec = round(e_ms / 1000.0, 3)
            dur_sec = round((e_ms - s_ms) / 1000.0, 3)

            spoken_flag, blocking_mode = _classify_dialogue_blocking(
                scene,
                shot_type,
                has_visible_actor,
                dialogue_prompt_mode,
                shot_dialogue_text=shot_dlg_text,
                shot_speaker_role=sp_role,
                shot_speaker_name=sp_name,
                shot_speaker_id=sp_id,
            )
            actor_prompt = separate_paired_concepts(
                _build_actor_motion_prompt(
                    turn_subj,
                    shot_type,
                    has_visible_actor,
                    spoken_flag,
                    blocking.actor_gaze_directive,
                    blocking.overrides_frontal_speaking,
                    is_combat=is_combat,
                )
            )
            if spirit_profiles:
                actor_prompt, act_spirit_violation = sanitize_spirit_physical_interaction(
                    actor_prompt, spirit_profiles
                )
                if act_spirit_violation:
                    shot_defect = _append_defect_reason(shot_defect, "spirit_physical_interaction")
            if active_injuries:
                actor_injuries = _filter_actor_injuries(
                    actor_prompt, turn_subj, active_injuries, bible, shot_cast
                )
                if actor_injuries:
                    actor_prompt = sanitize_prompt_for_injuries(
                        actor_prompt, actor_injuries, strict=strict_physical_state
                    )
            env_prompt = separate_paired_concepts(
                _build_environment_motion(scene, shot_type, bible, preset)
            )
            cam_prompt = separate_paired_concepts(
                _build_camera_prompt(
                    shot_type,
                    blocking.camera_directive,
                    blocking.overrides_frontal_speaking,
                )
            )
            motion_bridge = (
                _build_motion_bridge_cue(prev_sh, shot_type, turn_subj)
                if chain_prev and not scene_cut_reset
                else ""
            )
            overlap_pad = 120 if (chain_prev and not scene_cut_reset) else 0
            shot_wardrobes = _resolve_shot_wardrobes(
                scene, shot_cast, bible, memory, running_daily_wardrobes=running_daily_wardrobes
            )

            shots.append(
                ShotSpec(
                    shot_id=f"{scene.scene_id}_shot_{shot_index:02d}",
                    scene_id=scene.scene_id,
                    shot_index=shot_index,
                    shot_type=shot_type,
                    duration_sec=dur_sec,
                    audio_slice_start=start_sec,
                    audio_slice_end=end_sec,
                    actor_motion_prompt=actor_prompt,
                    environment_motion_prompt=env_prompt,
                    camera_prompt=cam_prompt,
                    chain_from_prev_last_frame=chain_prev,
                    dialogue_text=shot_dlg_text,
                    speaker_role=sp_role,
                    speaker_name=sp_name,
                    setting_key=scene.setting_key,
                    characters_present=shot_cast,
                    spoken_in_flow_prompt=spoken_flag,
                    blocking_mode=blocking_mode,
                    camera_blocking=blocking.camera_blocking,
                    gaze_target=blocking.gaze_target,
                    motion_bridge_cue=motion_bridge,
                    overlap_pad_ms=overlap_pad,
                    scene_cut_reset=scene_cut_reset,
                    character_wardrobe_overrides=shot_wardrobes,
                    defect_reason=shot_defect,
                    speaker_id=sp_id,
                )
            )
        return shots

    def direct_episode(
        self,
        episode_plan: EpisodePlan,
        scene_audio_durations: dict[str, float] | Iterable[float],
        *,
        bible: WorldBible | None = None,
        preset: GenrePreset | None = None,
        prefer_chain: bool = True,
        dialogue_prompt_mode: str = DialoguePromptMode.CLOSEUP_ONLY.value,
        memory: StoryMemory | None = None,
        tts_audio_paths: dict[str, Path | str] | None = None,
        strict_physical_state: bool = False,
    ) -> list[ShotSpec]:
        dur_list: list[float] | None = None
        dur_map: dict[str, float] = {}
        if isinstance(scene_audio_durations, dict):
            dur_map = {str(k): float(v) for k, v in scene_audio_durations.items()}
        else:
            dur_list = [float(v) for v in scene_audio_durations]

        all_shots: list[ShotSpec] = []
        prev_scene_last: ShotSpec | None = None
        prev_scene: SceneSpec | None = None
        running_daily_wardrobes: dict[str, str] = {}
        if memory is not None:
            for cid_k, w_val in (getattr(memory, "wardrobe_states", None) or {}).items():
                prof_k = bible.characters.get(cid_k) if bible is not None else None
                ev_k = set(getattr(prof_k, "event_only_wardrobes", None) or []) if prof_k is not None else set()
                if w_val and w_val not in ev_k:
                    running_daily_wardrobes[str(cid_k)] = str(w_val)
        for idx, scene in enumerate(episode_plan.scenes):
            if dur_list is not None and idx < len(dur_list):
                dur_sec = dur_list[idx]
            elif scene.scene_id in dur_map:
                dur_sec = dur_map[scene.scene_id]
            elif scene.measured_audio_sec > 0.0:
                dur_sec = scene.measured_audio_sec
            else:
                dur_sec = scene.target_duration_sec

            audio_p = (tts_audio_paths or {}).get(scene.scene_id)
            scene_shots = self.split_scene_into_shots(
                scene,
                dur_sec,
                bible=bible,
                preset=preset,
                prefer_chain=prefer_chain,
                dialogue_prompt_mode=dialogue_prompt_mode,
                audio_path=audio_p,
                memory=memory,
                prev_scene_last_shot=prev_scene_last,
                prev_scene=prev_scene,
                strict_physical_state=strict_physical_state,
                running_daily_wardrobes=running_daily_wardrobes,
            )
            scene.shots = scene_shots
            all_shots.extend(scene_shots)
            if scene_shots:
                prev_scene_last = scene_shots[-1]
            prev_scene = scene
        return all_shots

    def run_pass4_segmentation(
        self,
        episode_plan: EpisodePlan,
        scene_audio_durations: dict[str, float] | Iterable[float] | None = None,
        *,
        bible: WorldBible | None = None,
        preset: GenrePreset | None = None,
        memory: StoryMemory | None = None,
        tts_audio_paths: dict[str, Path | str] | None = None,
        prefer_chain: bool = True,
        dialogue_prompt_mode: str = DialoguePromptMode.CLOSEUP_ONLY.value,
        force: bool = False,
        lock: bool = False,
        strict_physical_state: bool = False,
    ) -> EpisodePlan:
        """Pass 4: Smooth-stitch shot segmentation with pass2_3_locked checkpoint guard."""
        stage = str(episode_plan.workflow_stage or "pass4_locked")
        if stage not in {"pass2_3_locked", "pass4_draft", "pass4_locked"} and not force:
            raise RuntimeError(
                f"Pass 4 requires 'pass2_3_locked' before segmentation (current='{stage}'). "
                "Pass force=True to override."
            )
        if stage == "pass4_locked" and not force and any(sc.shots for sc in episode_plan.scenes):
            raise RuntimeError(
                "Episode plan is already locked at 'pass4_locked' with segmented shots. "
                "Pass force=True to re-segment."
            )

        dur_input: dict[str, float] | Iterable[float] = (
            scene_audio_durations
            if scene_audio_durations is not None
            else {
                sc.scene_id: (sc.measured_audio_sec if sc.measured_audio_sec > 0.0 else sc.target_duration_sec)
                for sc in episode_plan.scenes
            }
        )
        self.direct_episode(
            episode_plan,
            dur_input,
            bible=bible,
            preset=preset,
            prefer_chain=prefer_chain,
            dialogue_prompt_mode=dialogue_prompt_mode,
            memory=memory,
            tts_audio_paths=tts_audio_paths,
            strict_physical_state=strict_physical_state,
        )
        episode_plan.workflow_stage = "pass4_locked" if lock else "pass4_draft"
        return episode_plan

    def build_shot_video_prompt(
        self,
        shot: ShotSpec,
        scene: SceneSpec | None = None,
        *,
        bible: WorldBible | None = None,
        preset: GenrePreset | None = None,
        aspect_ratio: str = "16:9",
        model_mode: str = "",
        memory: StoryMemory | None = None,
        effective_tick: int | None = None,
        genre_id: str | None = None,
        strict_physical_state: bool = False,
    ) -> str:
        clean_dur_int = 5 if float(shot.duration_sec or 5.0) <= 6.0 else 8
        orient = "portrait 9:16" if str(aspect_ratio).strip() == "9:16" else "landscape 16:9"
        model_tag = ""
        mode_low = str(model_mode or "").strip().lower()
        if mode_low == "veo_quality":
            model_tag = ", quality mode"
        elif mode_low == "omni_flash":
            model_tag = ", fast mode"

        eff_tick = (
            int(effective_tick)
            if effective_tick is not None
            else _resolve_scene_tick(scene)
        )
        char_ids = shot.characters_present or (scene.characters_present if scene else [])
        active_injuries = _collect_active_injuries(memory, char_ids, eff_tick)
        spirit_profiles = _collect_spirit_profiles(char_ids, bible)
        missing_sp = _find_missing_speaker_id(
            getattr(shot, "speaker_id", ""),
            shot.speaker_name,
            shot.speaker_role,
            (scene.characters_present if (scene and scene.characters_present) else char_ids),
            bible,
        )
        if missing_sp:
            shot.defect_reason = _append_defect_reason(shot.defect_reason, "missing_speaker_in_cast")

        floorplan = getattr(scene, "floorplan", None) if scene is not None else None
        names_map = _char_name_map(bible)
        retired_props = (
            floorplan.retired_props_at(getattr(shot, "prop_state_id", ""))
            if (floorplan is not None and getattr(shot, "prop_state_id", ""))
            else []
        )

        # V5.2 Frames-to-Video Delta-Only Motion Prompt (prevents Veo redrawing room or re-spawning retired props!)
        is_frames_mode = (
            str(getattr(shot, "flow_job_mode", "") or "").strip().lower()
            == FlowJobMode.FRAMES_TO_VIDEO.value
        )
        has_locked_frame = bool(
            str(getattr(shot, "first_frame_path", "") or "").strip()
            or (
                scene is not None
                and getattr(shot, "setup_id", "")
                and any(
                    cs.setup_id == shot.setup_id and str(cs.anchor_keyframe_path or "").strip()
                    for cs in (scene.camera_setups or [])
                )
            )
        )
        if is_frames_mode:
            has_end_frame = bool(str(getattr(shot, "end_frame_path", "") or "").strip())
            hdr = (
                f"Animate smoothly from the locked start frame to the end frame in {orient} ({clean_dur_int}s{model_tag})"
                if has_end_frame
                else f"Animate smoothly from the locked start frame in {orient} ({clean_dur_int}s{model_tag})"
            )
            delta_sections: list[str] = [
                hdr,
                "Preserve exact room architecture, background props, lighting, facial identity, and garments from the start frame with zero layout redraw",
            ]
            f2v_setup_scale = ""
            if scene is not None and getattr(shot, "setup_id", ""):
                for cs in scene.camera_setups or []:
                    if cs.setup_id == shot.setup_id:
                        f2v_setup_scale = str(cs.shot_scale or "").strip().upper()
                        break
            vis_char_ids_f2v = [
                str(c).strip().lower()
                for c in char_ids
                if str(c).strip() and str(c).strip().lower() != "narrator"
            ]
            shot_sp_id_low = str(getattr(shot, "speaker_id", "") or "").strip().lower()
            is_offscreen_listener_f2v = bool(
                str(getattr(shot, "blocking_mode", "") or "").strip().lower() == "listener_reaction"
                or (
                    shot_sp_id_low
                    and shot_sp_id_low != "narrator"
                    and vis_char_ids_f2v
                    and shot_sp_id_low not in vis_char_ids_f2v
                )
            )
            blocking_f2v = resolve_spatial_blocking(
                shot.dialogue_text,
                "",
                shot.setting_key or (scene.setting_key if scene else ""),
                subject_name=(
                    shot.speaker_name
                    if (shot.speaker_name and shot.speaker_name.lower() != "narrator" and not is_offscreen_listener_f2v)
                    else (_pick_subject_short_name(scene, bible) if scene else "The protagonist")
                ),
                characters_present=char_ids,
                floorplan=floorplan,
                subject_char_id=(vis_char_ids_f2v[0] if is_offscreen_listener_f2v and vis_char_ids_f2v else getattr(shot, "speaker_id", "")),
                char_names=names_map,
            )
            if blocking_f2v.setting_directive and f2v_setup_scale != "ECU" and vis_char_ids_f2v:
                delta_sections.append(blocking_f2v.setting_directive)

            cam_style = str(getattr(shot, "camera_motion_style", "") or "").strip().lower()
            cam_style_map = {
                "slow_push_in": "Gentle slow stabilized cinema push-in toward subject, zero camera shake",
                "gentle_pan_follow": "Smooth gentle stabilized horizontal pan following subject motion, zero shake",
                "rack_focus": "Subtle shallow-depth-of-field rack focus shifting smoothly onto primary detail, tripod-stabilized",
            }
            cam_base = shot.camera_prompt.strip() or "Tripod-locked static camera, zero pan, zero camera shake"
            if cam_style in cam_style_map and cam_style.replace("_", " ") not in cam_base.lower():
                cam_base = f"{cam_base}; {cam_style_map[cam_style]}"
            cam_f2v = sanitize_flow_prompt_syntax(
                cam_base,
                retired_props=retired_props,
            )
            delta_sections.append(f"Camera: {cam_f2v}")

            raw_dlg_f2v = " ".join(str(shot.dialogue_text or "").replace('"', "").replace("'", "").split())
            short_line_f2v = raw_dlg_f2v[:110].rstrip(" ,;:")
            eff_spoken_f2v = bool(
                shot.spoken_in_flow_prompt
                and short_line_f2v
                and not is_offscreen_listener_f2v
                and f2v_setup_scale != "ECU"
            )

            act_delta = (
                getattr(shot, "action_delta_en", "").strip()
                or shot.actor_motion_prompt.strip()
            )
            act_delta = sanitize_flow_prompt_syntax(act_delta, retired_props=retired_props)
            if active_injuries:
                subj_lbl = shot.speaker_name or "The protagonist"
                act_inj = _filter_actor_injuries(act_delta, subj_lbl, active_injuries, bible, char_ids)
                if act_inj:
                    act_delta = sanitize_prompt_for_injuries(act_delta, act_inj, strict=strict_physical_state)
            if spirit_profiles:
                act_delta, sp_v = sanitize_spirit_physical_interaction(act_delta, spirit_profiles)
                if sp_v:
                    shot.defect_reason = _append_defect_reason(shot.defect_reason, "spirit_physical_interaction")
            if act_delta:
                delta_sections.append(f"Action Delta: {separate_paired_concepts(act_delta)}")

            if shot.environment_motion_prompt.strip():
                micro_env = sanitize_flow_prompt_syntax(
                    shot.environment_motion_prompt.strip(),
                    retired_props=retired_props,
                )
                delta_sections.append(f"Micro-Environment: {separate_paired_concepts(micro_env)}")

            if _HAND_WEAPON_COMBAT_RE.search(" ".join(delta_sections)):
                if _is_combat_or_weapon_scene(scene):
                    delta_sections.append(LAYER1_ANATOMY_HAND_GUARD)
                else:
                    delta_sections.append(
                        "Five-fingered natural hands, accurate human limb count, no extra fingers, "
                        "no fused digits, anatomically grounded hand posture"
                    )

            if eff_spoken_f2v:
                sp_clean = sanitize_flow_prompt_syntax(shot.speaker_name) or "The speaker"
                n_syllables = max(1, len(short_line_f2v.split()))
                emo_clause = sanitize_flow_prompt_syntax(
                    str(getattr(shot, "emotion_directive_en", "") or "").strip()
                    or "warm authentic Vietnamese facial micro-expressions matching the emotional tone"
                )
                clean_line_unquoted = re.sub(r"[\"'“”‘’«»\[\]()]", "", short_line_f2v).strip()
                delta_sections.append(
                    f"Continuous 1.0x natural motion, {sp_clean} speaks in Northern Vietnamese Hanoi accent "
                    f"with {emo_clause} and accurate {n_syllables}-syllable lip-sync cadence matching the spoken phrase {clean_line_unquoted}, "
                    f"no static freeze, strictly zero burned-in subtitles, no on-screen text, no captions, no watermark"
                )
            else:
                emo_silent = sanitize_flow_prompt_syntax(
                    str(getattr(shot, "emotion_directive_en", "") or "").strip(),
                    retired_props=retired_props,
                )
                emo_tail = f" ({emo_silent})" if emo_silent else ""
                delta_sections.append(
                    "Audio: quiet ambient room tone and soft natural foley only, zero human voice. "
                    f"Continuous 1.0x natural motion, silent expressive acting{emo_tail}, "
                    "calm gentle resting lips, no static freeze, no on-screen text, no subtitles, no watermark"
                )
            return sanitize_flow_prompt_syntax(
                ". ".join(s.rstrip(".") for s in delta_sections if s).strip() + ".",
                retired_props=retired_props,
            )

        sections: list[str] = [f"Create 1 {orient} video ({clean_dur_int}s{model_tag})"]
        if preset is not None and preset.visual_style_prompt.strip():
            sections.append(separate_paired_concepts(preset.visual_style_prompt.strip()))

        setting_key = shot.setting_key or (scene.setting_key if scene else "")
        setting_text = ""
        if setting_key in _SETTING_DESC_EN:
            setting_text = separate_paired_concepts(_SETTING_DESC_EN[setting_key])
        elif bible is not None and setting_key in bible.locations:
            loc = bible.locations[setting_key].strip()
            if loc:
                setting_text = separate_paired_concepts(loc)

        if setting_text and bible is not None and scene is not None and scene.location_epoch_id:
            ep_match = next(
                (
                    ep
                    for ep in bible.location_epochs.get(setting_key, [])
                    if ep.epoch_id == scene.location_epoch_id
                ),
                None,
            )
            if ep_match is not None and ep_match.delta_prompt_en.strip():
                setting_text = separate_paired_concepts(
                    f"{setting_text}; {ep_match.delta_prompt_en.strip()}"
                )
        if setting_text:
            sections.append(f"Setting: {setting_text}")

        if bible is not None and char_ids:
            resolved_scene_w = _resolve_shot_wardrobes(scene, char_ids, bible, memory)
            shot_overrides = getattr(shot, "character_wardrobe_overrides", None) or {}
            char_descs: list[str] = []
            for cid in char_ids:
                prof = bible.characters.get(cid)
                if prof is not None and prof.name.lower() != "narrator":
                    eff_w_id = str(shot_overrides.get(cid) or resolved_scene_w.get(cid) or "").strip()
                    event_only = set(getattr(prof, "event_only_wardrobes", None) or [])
                    sc_explicit = str((getattr(scene, "character_wardrobe_overrides", None) or {}).get(cid) or "").strip() if scene is not None else ""
                    if eff_w_id in event_only and scene is not None and sc_explicit != eff_w_id:
                        eff_w_id = resolved_scene_w.get(cid, "")
                    dna = prof.visual_dna_prompt(eff_w_id)
                    if cid:
                        char_injuries = [
                            r
                            for r in active_injuries
                            if r.character_id == cid or not str(r.character_id or "").strip()
                        ]
                    else:
                        char_injuries = active_injuries
                    if char_injuries:
                        dna = sanitize_prompt_for_injuries(
                            dna, char_injuries, strict=strict_physical_state
                        )
                    age_tl = bible.age_timelines.get(cid)
                    milestone = age_tl.resolve_at_tick(eff_tick) if age_tl is not None else None
                    age_delta = (
                        milestone.visual_age_delta_en.strip()
                        if milestone is not None and milestone.visual_age_delta_en.strip()
                        else ""
                    )
                    parts_c = [p for p in (dna, age_delta) if p]
                    joined_c = ", ".join(parts_c)
                    char_descs.append(f"{prof.name} ({joined_c})" if joined_c else prof.name)
            if char_descs:
                sections.append("Characters: " + separate_paired_concepts("; ".join(char_descs)))

        injury_overrides = [
            rec.visual_prompt_override_en.strip()
            for rec in active_injuries
            if rec.visual_prompt_override_en.strip()
        ]
        if injury_overrides:
            sections.append("Physical Continuity: " + "; ".join(dict.fromkeys(injury_overrides)))

        blocking = resolve_spatial_blocking(
            (scene.narration_text if scene else "") or shot.dialogue_text,
            scene.visual_prompt if scene else "",
            setting_key,
            subject_name=(
                shot.speaker_name
                if shot.speaker_name and shot.speaker_name.lower() != "narrator"
                else (_pick_subject_short_name(scene, bible) if scene else "The protagonist")
            ),
            characters_present=char_ids,
            floorplan=floorplan,
            subject_char_id=getattr(shot, "speaker_id", ""),
            char_names=names_map,
        )
        if blocking.setting_directive:
            sections.append(blocking.setting_directive)

        has_explicit_shot_beats = bool(
            scene is not None and (getattr(scene, "acting_beats", None) or getattr(scene, "dialogue_turns", None))
        )
        effective_dialogue_text = (
            str(shot.dialogue_text or "").strip()
            if has_explicit_shot_beats
            else _first_nonempty_text(
                shot.dialogue_text,
                scene.subtitle_text if scene is not None else "",
                scene.narration_text if scene is not None else "",
            )
        )
        raw_line = " ".join(effective_dialogue_text.replace('"', "'").split())
        short_line = raw_line[:110].rstrip(" ,;:")
        effective_spoken = bool(shot.spoken_in_flow_prompt and short_line)

        actor_motion = shot.actor_motion_prompt.strip()
        if actor_motion:
            subject_label = (
                shot.speaker_name
                if shot.speaker_name and shot.speaker_name.lower() != "narrator"
                else (_pick_subject_short_name(scene, bible) if scene else "The protagonist")
            )
            actor_motion = sync_actor_motion_for_dialogue_mode(
                actor_motion,
                spoken_in_flow_prompt=effective_spoken,
                shot_type=shot.shot_type,
                blocking=blocking,
                subject_label=subject_label,
            )
            if active_injuries:
                actor_injuries = _filter_actor_injuries(
                    actor_motion, subject_label, active_injuries, bible, char_ids
                )
                if actor_injuries:
                    actor_motion = sanitize_prompt_for_injuries(
                        actor_motion, actor_injuries, strict=strict_physical_state
                    )
            if spirit_profiles:
                actor_motion, act_spirit_violation = sanitize_spirit_physical_interaction(
                    actor_motion, spirit_profiles
                )
                if act_spirit_violation:
                    shot.defect_reason = _append_defect_reason(
                        shot.defect_reason, "spirit_physical_interaction"
                    )
            sections.append(f"Actor Motion: {separate_paired_concepts(actor_motion)}")
        if spirit_profiles:
            sections.append(
                "Spirit Restraint: translucent ethereal presence, strictly no physical contact with living beings or objects"
            )

        if shot.environment_motion_prompt.strip():
            sections.append(f"Environment Motion: {separate_paired_concepts(shot.environment_motion_prompt.strip())}")

        cam_text = shot.camera_prompt.strip()
        if cam_text:
            if (
                blocking.overrides_frontal_speaking
                and shot.shot_type == ShotType.DIALOGUE_SPEAKING.value
                and "Medium eye-level 50mm speaking shot" in cam_text
                and blocking.camera_directive
            ):
                cam_text = blocking.camera_directive
            sections.append(f"Camera: {separate_paired_concepts(cam_text)}")

        if shot.motion_bridge_cue.strip() and not shot.scene_cut_reset:
            sections.append(f"Motion Bridge: {shot.motion_bridge_cue.strip()}")

        combined_preview = " ".join(sections)
        if (
            shot.shot_type == ShotType.CHARACTER_ACTION.value
            or _HAND_WEAPON_COMBAT_RE.search(combined_preview)
        ):
            sections.append(LAYER1_ANATOMY_HAND_GUARD)

        if effective_spoken:
            sections.append(
                f'Continuous 1.0x natural motion, character speaks concisely in Vietnamese matching natural lip movement: '
                f'"{short_line}", no static freeze, no on-screen text, no subtitles, no watermark'
            )
        else:
            sections.append(
                "Continuous 1.0x natural motion, silent expressive acting without spoken English dialogue, "
                "closed lips and no spoken lines in video, no static freeze, no on-screen text, no subtitles, no watermark"
            )
        out_prompt = ". ".join(s.rstrip(".") for s in sections if s).strip() + "."
        if retired_props or floorplan is not None:
            out_prompt = sanitize_flow_prompt_syntax(out_prompt, retired_props=retired_props)
        return out_prompt


def build_nano_banana_2x2_grid_prompt(
    anchor_desc: str,
    cast_summary: str,
    panel_specs: list[str] | None = None,
    *,
    aspect_ratio: str = "16:9",
) -> str:
    """Build Nano Banana 2x2 photographic storyboard contact sheet prompt referencing @Image 1."""
    panels = list(panel_specs or [])
    while len(panels) < 4:
        defaults = [
            "Medium establishing shot matching @Image 1 geometry and lighting",
            "Tight close-up reaction preserving exact facial pores, age, and expression",
            "Over-the-shoulder reverse framing preserving 180-degree axis and wardrobe",
            "Atmospheric wide cinematic hold showing room architecture and twilight rim light",
        ]
        panels.append(defaults[len(panels)])

    raw = (
        f"Clean 2x2 photographic storyboard contact sheet grid ({aspect_ratio} per panel, "
        "4 equal seamless quadrants, zero white borders, zero divider lines, zero text labels, zero watermarks), "
        f"preserving 100% identical character faces, fixed single-age proportions, garments, and location from @Image 1: "
        f"{anchor_desc}. Cast lock: {cast_summary}. "
        f"Panel 1 (Top-Left): {panels[0]}. "
        f"Panel 2 (Top-Right): {panels[1]}. "
        f"Panel 3 (Bottom-Left): {panels[2]}. "
        f"Panel 4 (Bottom-Right): {panels[3]}. "
        "GENERATE THE STORYBOARD IMAGE NOW."
    )
    return sanitize_flow_prompt_syntax(raw.replace("\u2014", " - ").replace("\u2013", "-"))


def slice_2x2_grid_panels(
    grid_image_path: str | Path,
    out_dir: str | Path,
    prefix: str = "panel",
    trim_ratio: float = 0.015,
) -> list[Path]:
    """Slice a 2x2 storyboard image cleanly into 4 equal panel PNGs (zero cv2)."""
    from PIL import Image

    src = Path(grid_image_path)
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    names = ("1_tl", "2_tr", "3_bl", "4_br")
    saved: list[Path] = []
    with Image.open(src) as im:
        rgb = im.convert("RGB")
        w, h = rgb.size
        hw, hh = w // 2, h // 2
        tx = max(0, int(round(w * max(0.0, min(0.08, trim_ratio)))))
        ty = max(0, int(round(h * max(0.0, min(0.08, trim_ratio)))))
        boxes = (
            (0, 0, hw - tx, hh - ty),
            (hw + tx, 0, w, hh - ty),
            (0, hh + ty, hw - tx, h),
            (hw + tx, hh + ty, w, h),
        )
        for tag, box in zip(names, boxes):
            x1, y1, x2, y2 = box
            if x2 <= x1 or y2 <= y1:
                x1, y1, x2, y2 = 0, 0, max(1, hw), max(1, hh)
            panel = rgb.crop((x1, y1, x2, y2))
            out_p = target_dir / f"{prefix}_{tag}.png"
            panel.save(out_p, format="PNG")
            saved.append(out_p)
    return saved


__all__ = [
    "FLOW_5S_MIN_SEC",
    "FLOW_5S_SAFE_MAX_SEC",
    "IDEAL_MAX_SHOT_SEC",
    "IDEAL_MIN_SHOT_SEC",
    "LAYER1_ANATOMY_HAND_GUARD",
    "MAX_SHOT_SEC",
    "MIN_SHOT_SEC",
    "SHOT_TYPE_CYCLE",
    "ShotDirector",
    "audit_dialogue_coverage",
    "build_nano_banana_2x2_grid_prompt",
    "find_silence_breath_windows",
    "repair_dialogue_coverage",
    "sanitize_prompt_for_injuries",
    "sanitize_spirit_physical_interaction",
    "slice_2x2_grid_panels",
]
