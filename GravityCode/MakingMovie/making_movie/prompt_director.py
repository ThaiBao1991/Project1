"""Clean-room cinematographic spatial blocking and paired-concept separation rules."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Any, Iterable

from making_movie import presets as _presets
from making_movie.models import LocationEpoch, SceneFloorplan, SceneTier, ShotType

try:
    from making_movie.presets import get_choreography_spec  # type: ignore[attr-defined]
except ImportError:
    get_choreography_spec = None  # type: ignore[assignment]


def _nfc(value: object) -> str:
    return unicodedata.normalize("NFC", str(value or ""))


@dataclass(frozen=True)
class SpatialBlockingResult:
    camera_blocking: str = ""
    gaze_target: str = ""
    camera_directive: str = ""
    actor_gaze_directive: str = ""
    setting_directive: str = ""
    overrides_frontal_speaking: bool = False
    matched_rule: str = ""


@dataclass(frozen=True)
class ConceptSeparationRule:
    rule_id: str
    pattern: re.Pattern[str]
    replacement: str
    signature: str


CONCEPT_SEPARATION_RULES: tuple[ConceptSeparationRule, ...] = (
    ConceptSeparationRule(
        rule_id="dragon_and_phoenix_pillars",
        pattern=re.compile(
            r"\bdragon[\s-]+and[\s-]+phoenix\s+(?:carved\s+)?(?:wooden\s+)?pillars?\b"
            r"|rồng[\s,-]+(?:và[\s-]+)?phượng(?:\s+trên\s+cột(?:\s+gỗ(?:\s+lim)?)?)?"
            r"|dragon[\s-]+and[\s-]+phoenix",
            re.IGNORECASE,
        ),
        replacement=(
            "two separate carved wooden pillars: the left pillar carved exclusively with an eastern "
            "sinuous wingless Chinese dragon motif (scales, whiskers, horns, NO wings, NO feathers), "
            "and the right pillar carved exclusively with a separate crowned phoenix bird motif "
            "(feathered wings, tail plumes, NO dragon scales); strictly distinct sculptures with "
            "zero hybrid chimera blending"
        ),
        signature="strictly distinct sculptures with zero hybrid chimera blending",
    ),
    ConceptSeparationRule(
        rule_id="tiger_and_dragon",
        pattern=re.compile(
            r"\btiger[\s-]+and[\s-]+dragon\b|\bdragon[\s-]+and[\s-]+tiger\b"
            r"|rồng[\s-]+(?:và[\s-]+)?hổ|hổ[\s-]+(?:và[\s-]+)?rồng|long[\s-]+hổ",
            re.IGNORECASE,
        ),
        replacement=(
            "two separate relief motifs: the left side depicting exclusively an eastern wingless "
            "dragon (serpentine scaled body, whiskers, horns, NO feline fur), and the right side "
            "depicting exclusively a striped tiger (feline stripes, claws, NO dragon scales); "
            "strictly separate creatures with zero hybrid blending"
        ),
        signature="strictly separate creatures with zero hybrid blending",
    ),
    ConceptSeparationRule(
        rule_id="sun_and_moon",
        pattern=re.compile(
            r"\bsun[\s-]+and[\s-]+moon\b|nhật[\s-]+nguyệt|mặt\s+trời\s+và\s+mặt\s+trăng",
            re.IGNORECASE,
        ),
        replacement=(
            "two spatially separated celestial emblems: a radiant golden sun disc on the left side "
            "and a pale silver crescent moon on the right side, strictly distinct symbols with zero overlap"
        ),
        signature="strictly distinct symbols with zero overlap",
    ),
    ConceptSeparationRule(
        rule_id="ice_and_fire",
        pattern=re.compile(
            r"\bice[\s-]+and[\s-]+fire\b|\bfire[\s-]+and[\s-]+ice\b|băng[\s-]+(?:và\s+)?hỏa",
            re.IGNORECASE,
        ),
        replacement=(
            "two spatially separated elemental forces: crystalline frost-blue ice surging on the left side "
            "and blazing amber-crimson fire erupting on the right side, strictly separated with zero merged glow"
        ),
        signature="strictly separated with zero merged glow",
    ),
    ConceptSeparationRule(
        rule_id="sword_and_shield",
        pattern=re.compile(
            r"\bsword[\s-]+and[\s-]+shield\b|kiếm\s+và\s+khiên",
            re.IGNORECASE,
        ),
        replacement=(
            "two distinct separate artifacts: a straight forged steel sword held on the right side "
            "and an embossed round shield held on the left side, clearly separated objects"
        ),
        signature="clearly separated objects",
    ),
)

_GENERIC_COMPOUND_MOTIF_RE = re.compile(
    r"\b([a-z]{3,16})-and-([a-z]{3,16})\s+"
    r"(carved|engraved|painted|sculpted|embroidered)\s+"
    r"(pillars|columns|reliefs|murals|statues|banners|gates|doors)\b",
    re.IGNORECASE,
)

_MOON_MODIFIER_RE = r"(?:đỏ(?:\s+rực)?|huyết|máu|tròn|rằm|sáng|bạc|khuyết|non|tà|mờ|thu|vàng|khuya|lên|treo)"

_MOON_TARGET_RE = re.compile(
    rf"(?:vầng|mặt|ánh|bóng|mảnh)\s+trăng(?:\s+{_MOON_MODIFIER_RE})?|"
    rf"huyết\s+nguyệt|nguyệt\s+thực|minh\s+nguyệt|vọng\s+nguyệt|thưởng\s+nguyệt|"
    rf"trăng\s+{_MOON_MODIFIER_RE}\b|"
    r"(?:nhìn|ngước|ngắm|ngẩng|trông)(?:\s+(?:mắt|đầu|mặt|nhìn|lên))?\s+trăng(?:\s+(?:đỏ(?:\s+rực)?|huyết|máu|rằm|sáng|bạc|khuyết|tròn))?\b|"
    r"\btrăng\b(?!\s+trối\b)|"
    r"crimson\s+blood\s+moon|blood\s+moon|crimson\s+moon|glowing\s+(?:red\s+)?moon|full\s+moon|crescent\s+moon|\bmoon\b",
    re.IGNORECASE,
)

_GAZE_VERB_RE = re.compile(
    r"nhìn\s+lên|nhìn\s+xuống|ngước(?:\s+(?:mắt|đầu|mặt))?(?:\s+(?:nhìn|lên|ngắm|trông))?|"
    r"ngẩng(?:\s+(?:mắt|đầu|mặt))?(?:\s+(?:nhìn|lên|ngắm|trông))?|"
    r"ngắm\s+nhìn|\bngắm\b|nhìn\s+ra|nhìn\s+về|nhìn\s+theo|nhìn\s+ngắm|"
    r"hướng\s+(?:ánh\s+)?mắt|hướng\s+về|nhìn\s+thấu|trông\s+ra|trông\s+lên|trông\s+xuống|trông\s+về|"
    r"dõi\s+mắt|dõi\s+theo|phóng\s+tầm\s+mắt|đưa\s+mắt\s+nhìn|liếc\s+nhìn|đăm\s+chiêu\s+nhìn|cúi\s+nhìn|"
    r"vọng\s+nguyệt|thưởng\s+nguyệt|"
    r"\bgaz(?:e|es|ing)(?:\s+(?:up|down|out|at|toward|towards))?\b|"
    r"\blook(?:s|ing)?\s+(?:up|down|out|at|toward|towards)\b|"
    r"\bpeer(?:s|ing)?\s+(?:up|down|out|at|toward|towards)\b|"
    r"\bstar(?:e|es|ing)\s+(?:up|down|out|at|toward|towards)\b",
    re.IGNORECASE,
)

_DOWNWARD_GAZE_RE = re.compile(
    r"nhìn\s+xuống|trông\s+xuống|cúi\s+nhìn|"
    r"\b(?:look(?:s|ing)?|gaz(?:e|es|ing)|peer(?:s|ing)?|star(?:e|es|ing))\s+down\b",
    re.IGNORECASE,
)

_SKY_OR_DISTANT_RE = re.compile(
    r"bầu\s+trời|trời\s+đêm|khung\s+trời|chân\s+trời|ngoài\s+điện|ngoài\s+cửa|cửa\s+sổ|vực\s+sâu|biển\s+mây|"
    r"phương\s+bắc|màn\s+đêm|tầng\s+mây|night\s+sky|starry\s+sky|horizon|abyss|window|courtyard|doorway|"
    r"storm\s+vortex|distant\s+sky|cliffside\s+lookout",
    re.IGNORECASE,
)

_INTERACTION_RE = re.compile(
    r"đối\s+mặt|trao\s+cho|trao\s+tâm\s+pháp|nhắc\s+|nói\s+với|truyền\s+lệnh|"
    r"đứng\s+bên\s+cạnh|sóng\s+vai|face\s+each\s+other|confront|passing\s+.*?\s+to",
    re.IGNORECASE,
)

_SEED_META_BRACKET_RE = re.compile(r"\s*\[seed=\d+[^\]]*\]", re.IGNORECASE)
_SHORT_ALIAS_PAREN_RE = re.compile(
    r"\b([A-ZÀ-Ỹ][\wÀ-ỹ]*(?:\s+[A-ZÀ-Ỹ][\wÀ-ỹ]*){0,2})\s*"
    r"\(\s*([A-ZÀ-Ỹ][\wÀ-ỹ]*(?:\s+[A-ZÀ-Ỹ][\wÀ-ỹ]*){0,3})\s*\)"
)
_PROTECTED_PAREN_KEYWORDS = (
    "mode",
    "year",
    "yo",
    "old",
    "male",
    "female",
    "robe",
    "tunic",
    "blouse",
    "hair",
    "eyes",
    "face",
    "scar",
    "armor",
    "foreground",
    "midground",
    "horizon",
    "no ",
    "int",
    "ext",
)


def sanitize_flow_prompt_syntax(
    text: str,
    *,
    retired_props: Iterable[str] | None = None,
) -> str:
    """Clean Flow prompt syntax: remove em-dashes, wall-text alias parentheticals, and retired props."""
    raw = _nfc(text)
    if not raw.strip():
        return raw

    out = _SEED_META_BRACKET_RE.sub("", raw)
    # Replace em-dash / en-dash separators that confuse Flow's clause parser
    out = re.sub(r"\s*[—–]+\s*", ", ", out)

    def _strip_alias(match: re.Match[str]) -> str:
        main_name, inner = match.group(1), match.group(2)
        inner_low = inner.strip().lower()
        if any(ch.isdigit() for ch in inner_low) or any(k in inner_low for k in _PROTECTED_PAREN_KEYWORDS):
            return match.group(0)
        return main_name

    out = _SHORT_ALIAS_PAREN_RE.sub(_strip_alias, out)

    for raw_prop in retired_props or ():
        phrase = _nfc(raw_prop).strip()
        if not phrase:
            continue
        pat = re.compile(
            rf"(?:[,;]\s*)?(?:\b(?:and|with|holding|carrying|strictly\s+no|without|no)\s+)?{re.escape(phrase)}(?:\s+indoors)?(?:\s+and\b)?",
            re.IGNORECASE,
        )
        out = pat.sub("", out)

    out = re.sub(r",\s*,+", ", ", out)
    out = re.sub(r";\s*,+", "; ", out)
    out = re.sub(r"\(\s*,+\s*", "(", out)
    out = re.sub(r"\s*,+\s*\)", ")", out)
    out = re.sub(r"\(\s*\)", "", out)
    out = re.sub(r"\s+([,.;:])", r"\1", out)
    out = re.sub(r"\s{2,}", " ", out).strip(" ,;")
    return out


def separate_paired_concepts(text: str) -> str:
    """Rewrite paired motifs (e.g. dragon-and-phoenix) into spatially isolated clauses.

    Idempotent: re-running on already-separated text returns the text unchanged.
    """
    raw = _nfc(text)
    if not raw.strip():
        return raw

    out = raw
    for rule in CONCEPT_SEPARATION_RULES:
        if rule.signature in out:
            continue
        if rule.pattern.search(out):
            out = rule.pattern.sub(rule.replacement, out)

    if "strictly separate motifs with zero hybrid blending" not in out:
        def _replace_generic(match: re.Match[str]) -> str:
            a, b, verb, noun = match.groups()
            return (
                f"two separate {verb} {noun}: the left {noun.rstrip('s')} {verb} exclusively with "
                f"a {a} motif (NO {b} traits), and the right {noun.rstrip('s')} {verb} exclusively "
                f"with a {b} motif (NO {a} traits); strictly separate motifs with zero hybrid blending"
            )

        out = _GENERIC_COMPOUND_MOTIF_RE.sub(_replace_generic, out)

    return out


def _describe_distant_target(combined: str) -> tuple[str, str]:
    norm_combined = _nfc(combined)
    moon_match = _MOON_TARGET_RE.search(norm_combined)
    if moon_match:
        tok = moon_match.group(0).lower()
        if any(k in tok for k in ("đỏ", "huyết", "máu", "crimson", "blood")):
            return (
                "crimson blood moon in the distant night sky",
                "moon_sky_gaze",
            )
        return (
            "luminous moon in the distant night sky",
            "moon_sky_gaze",
        )

    if re.search(r"cửa\s+sổ|window", norm_combined, re.IGNORECASE):
        return ("distant cityscape and sky outside the open window", "window_lookout")
    if re.search(r"vực\s+sâu|abyss", norm_combined, re.IGNORECASE):
        return ("deep mist-filled mountain abyss beyond the cliff edge", "horizon_lookout")
    if re.search(r"chân\s+trời|phương\s+bắc|horizon", norm_combined, re.IGNORECASE):
        return ("distant horizon across the open sky", "horizon_lookout")
    return ("open night sky beyond the threshold", "sky_lookout")


def resolve_spatial_blocking(
    narration_text: str = "",
    visual_prompt: str = "",
    setting_key: str = "",
    *,
    subject_name: str = "The protagonist",
    characters_present: Iterable[str] | None = None,
    floorplan: SceneFloorplan | None = None,
    subject_char_id: str = "",
    char_names: dict[str, str] | None = None,
) -> SpatialBlockingResult:
    """Resolve camera framing and actor gaze direction from narrative spatial cues."""
    narr = " ".join(_nfc(narration_text).split())
    vis = " ".join(_nfc(visual_prompt).split())
    setting_norm = _nfc(setting_key).strip()
    combined = f"{narr} {vis}".strip()
    subj = sanitize_flow_prompt_syntax(_nfc(subject_name or "The protagonist").strip()) or "The protagonist"

    visible_chars = [
        _nfc(c).strip()
        for c in (characters_present or [])
        if _nfc(c).strip() and _nfc(c).strip().lower() != "narrator"
    ]
    clean_names: dict[str, str] = {}
    for k, v in (char_names or {}).items():
        ks = _nfc(k).strip()
        vs = sanitize_flow_prompt_syntax(_nfc(v).strip())
        if ks and vs:
            clean_names[ks] = vs

    # 1. Explicit SceneFloorplan 180-degree axis lock (NEVER flips when speaker changes!)
    if floorplan is not None and (
        floorplan.axis_180_left_char_id or floorplan.axis_180_right_char_id or floorplan.eye_line_map
    ):
        left_cid = _nfc(floorplan.axis_180_left_char_id).strip()
        right_cid = _nfc(floorplan.axis_180_right_char_id).strip()
        left_label = clean_names.get(left_cid, left_cid or "Left character")
        right_label = clean_names.get(right_cid, right_cid or "Right character")

        resolved_subj_cid = _nfc(subject_char_id).strip()
        if not resolved_subj_cid:
            subj_low = subj.lower()
            for cid_cand, cname_cand in clean_names.items():
                if cid_cand.lower() == subj_low or cname_cand.lower() == subj_low:
                    resolved_subj_cid = cid_cand
                    break
            if not resolved_subj_cid:
                for cid_cand in (left_cid, right_cid, *visible_chars):
                    if cid_cand and cid_cand.lower() == subj_low:
                        resolved_subj_cid = cid_cand
                        break

        subj_side = floorplan.screen_side_for(resolved_subj_cid)
        subj_eyeline = floorplan.eye_line_for(resolved_subj_cid).replace("_", "-")
        is_right_side = bool(
            subj_side == "frame-right"
            or (right_cid and resolved_subj_cid == right_cid)
        )
        if is_right_side:
            eff_side = "frame-right"
            eff_look = subj_eyeline or "screen-left"
            companion_target = (
                f"{left_label} on frame-left" if left_cid else "the focal point on frame-left"
            )
        else:
            eff_side = "frame-left"
            eff_look = subj_eyeline or "screen-right"
            companion_target = (
                f"{right_label} on frame-right" if right_cid else "the focal point on frame-right"
            )

        if left_cid and right_cid:
            extra_clause = ""
            if resolved_subj_cid and resolved_subj_cid not in {left_cid, right_cid}:
                extra_clause = f", with {subj} anchored on {eff_side} looking {eff_look}"
            axis_clause = (
                f"{left_label} strictly anchored on frame-left looking screen-right and "
                f"{right_label} strictly anchored on frame-right looking screen-left{extra_clause}"
            )
            setting_dir = (
                f"180-degree spatial lock: {left_label} remains on frame-left and "
                f"{right_label} remains on frame-right{extra_clause}; never swap screen sides"
            )
        else:
            axis_clause = f"{subj} strictly anchored on {eff_side} looking {eff_look}"
            setting_dir = f"180-degree spatial lock: {subj} remains on {eff_side}"

        camera_directive = (
            f"Tripod-locked 50mm composition respecting the invariant 180-degree axis: "
            f"{axis_clause}; zero axis crossing"
        )
        actor_gaze_directive = (
            f"{subj} remains positioned on {eff_side} looking {eff_look} toward {companion_target} "
            f"with natural eye-line continuity without staring directly at the camera lens"
        )
        return SpatialBlockingResult(
            camera_blocking="locked_180_axis",
            gaze_target=companion_target,
            camera_directive=camera_directive,
            actor_gaze_directive=actor_gaze_directive,
            setting_directive=setting_dir,
            overrides_frontal_speaking=True,
            matched_rule="floorplan_180_axis",
        )

    has_moon = bool(_MOON_TARGET_RE.search(combined))
    has_gaze = bool(_GAZE_VERB_RE.search(combined))
    has_sky_or_distant = bool(_SKY_OR_DISTANT_RE.search(combined))

    if (has_gaze and (has_moon or has_sky_or_distant)) or (
        has_moon
        and re.search(
            r"nhìn|ngước|ngắm|ngẩng|trông|dõi|chiêm\s+ngưỡng|thưởng|vọng|"
            r"gaze|look|watch|peer|stare|admire",
            combined,
            re.IGNORECASE,
        )
    ):
        gaze_target, rule_id = _describe_distant_target(combined)
        is_downward = bool(_DOWNWARD_GAZE_RE.search(combined))
        if is_downward and not has_moon:
            upward_cue = "gazing downward toward"
        elif has_moon or re.search(r"lên|ngước|ngẩng|\bbầu\s+trời\b|\bsky\b|\bmoon\b|\bup\b", combined, re.IGNORECASE):
            upward_cue = "head tilted slightly upward gazing directly at"
        else:
            upward_cue = "gazing steadily toward"
        threshold_cue = (
            "open ancestral hall doorway/courtyard on the right"
            if setting_norm == "ancestral_hall"
            else "open vista/sky on the right"
        )
        camera_directive = (
            f"Three-quarter side-profile or over-the-shoulder 35mm medium-wide composition: "
            f"{subj} positioned in foreground-left facing three-quarters away toward the {threshold_cue}, "
            f"keeping both {subj}'s angled side-profile expression and the {gaze_target} clearly visible "
            f"together in the distant upper-right frame; NEVER face the camera directly with the "
            f"{gaze_target} behind {subj}'s head"
        )
        actor_gaze_directive = (
            f"{subj} stands angled three-quarters toward the right side of the frame, "
            f"{upward_cue} the {gaze_target} in solemn stillness without turning directly toward the camera lens"
        )
        setting_directive = (
            f"Spatial layout: {gaze_target} clearly framed in the open upper-right background opposite {subj}"
        )
        return SpatialBlockingResult(
            camera_blocking="three_quarter_ots_gaze",
            gaze_target=gaze_target,
            camera_directive=camera_directive,
            actor_gaze_directive=actor_gaze_directive,
            setting_directive=setting_directive,
            overrides_frontal_speaking=True,
            matched_rule=rule_id,
        )

    if len(visible_chars) >= 2 and _INTERACTION_RE.search(combined):
        left_cid = visible_chars[0]
        right_cid = visible_chars[1]
        left_name = clean_names.get(left_cid, left_cid)
        right_name = clean_names.get(right_cid, right_cid)
        resolved_subj_cid = _nfc(subject_char_id).strip()
        is_right_speaker = bool(
            (resolved_subj_cid and resolved_subj_cid == right_cid)
            or subj.lower() in {right_cid.lower(), right_name.lower()}
        )
        if is_right_speaker:
            camera_directive = (
                f"Over-the-shoulder 50mm two-shot respecting the 180-degree axis: "
                f"{subj} positioned on frame-right facing three-quarters left toward the companion in frame-left"
            )
            actor_gaze_directive = (
                f"{subj} remains on frame-right maintaining natural eye-line screen-left toward the companion across the frame rather than staring at the lens"
            )
        else:
            camera_directive = (
                f"Over-the-shoulder 50mm two-shot respecting the 180-degree axis: "
                f"{subj} positioned on frame-left facing three-quarters right toward the companion in frame-right"
            )
            actor_gaze_directive = (
                f"{subj} maintains natural eye-line toward the companion across the frame rather than staring at the lens"
            )
        return SpatialBlockingResult(
            camera_blocking="over_the_shoulder_dialogue",
            gaze_target="companion across the frame",
            camera_directive=camera_directive,
            actor_gaze_directive=actor_gaze_directive,
            setting_directive="",
            overrides_frontal_speaking=True,
            matched_rule="two_char_ots",
        )

    return SpatialBlockingResult()


_FALLBACK_CHOREOGRAPHY: dict[str, dict[str, Any]] = {
    "xianxia_3d_cg": {
        "epic_scale_marker": "floating multi-tiered temples, ten-thousand spirit sword arrays above cloud seas",
        "foreground_anchor": "cultivator silhouette and spirit-blade hilt in lower-left foreground third",
        "midground_tactical": "dueling sword formations across jade courtyard steps and swirling spirit mist",
        "deep_horizon_scale": "colossal floating mountain palaces piercing sunlit cloud seas",
        "combat_motion_grammar": "mid-air sword-qi clashes, palm-seal shockwaves, billowing Daoist silk sleeves",
        "camera_trajectory_cycle": ("24mm crane", "50mm 3/4 OTS", "85mm kinetic", "35mm dolly chain"),
    },
    "romance_urban_25d": {
        "epic_scale_marker": "sunlit city bridges, sweeping cherry-blossom avenues, warm glass atriums",
        "foreground_anchor": "soft-focus shoulder or umbrella edge in foreground third",
        "midground_tactical": "couple walking along golden-hour pedestrian promenade",
        "deep_horizon_scale": "panoramic sunset river skyline and warm glowing high-rises",
        "combat_motion_grammar": "emotional micro-gestures, shared umbrella walk, eye-line turns",
        "camera_trajectory_cycle": ("35mm drift", "50mm OTS", "85mm soft close-up", "35mm dolly"),
    },
    "historical_heroic": {
        "epic_scale_marker": "vast siege battlements, crimson banner battalions, burning watchtowers",
        "foreground_anchor": "armored general shoulder plate and halberd shaft in foreground third",
        "midground_tactical": "shield-wall clash and spear phalanx formations in churning dust",
        "deep_horizon_scale": "towering fortress ramparts and smoke-lit mountain horizon",
        "combat_motion_grammar": "spear and halberd thrusts, shield-wall impacts, cavalry dust plumes",
        "camera_trajectory_cycle": ("24mm siege crane", "35mm push", "85mm armor clash", "handheld impact"),
    },
    "scifi_apocalypse": {
        "epic_scale_marker": "towering collapsed megastructures, orbital debris sky, neon storm canyons",
        "foreground_anchor": "exo-armored visor silhouette and plasma carbine barrel in foreground third",
        "midground_tactical": "squad maneuvering through shattered highway pillars and sparks",
        "deep_horizon_scale": "broken orbital elevator spires beneath lightning-lit storm clouds",
        "combat_motion_grammar": "exo-armor boost dashes, plasma blade parries, electromagnetic arcs",
        "camera_trajectory_cycle": ("24mm wide ruin", "low-angle 35mm", "85mm muzzle/blade", "35mm track"),
    },
    "horror_spiritual": {
        "epic_scale_marker": "endless fog-choked ancestral courtyards, towering shadowed shrines",
        "foreground_anchor": "trembling paper talisman and swaying brass lantern in foreground third",
        "midground_tactical": "isolated figure backing across damp stone tiles toward spirit altar",
        "deep_horizon_scale": "looming black-timber pagoda silhouettes swallowed by indigo mist",
        "combat_motion_grammar": "talisman throws, sudden lantern flicker recoils, creeping shadow lunges",
        "camera_trajectory_cycle": ("24mm slow drift", "35mm canted OTS", "85mm hand/bell", "50mm lock"),
    },
    "urban_modern": {
        "epic_scale_marker": "twilight glass-tower canyons, elevated highway light trails",
        "foreground_anchor": "tailored coat shoulder or glass balustrade in foreground third",
        "midground_tactical": "rapid pursuit or tense standoff across wet rooftop or atrium",
        "deep_horizon_scale": "sweeping metropolitan skyline and glowing traffic arteries",
        "combat_motion_grammar": "foot-chase vaulting, sharp door breaches, tense boardroom standoffs",
        "camera_trajectory_cycle": ("24mm skyline glide", "35mm tracking", "50mm OTS", "85mm detail"),
    },
    "action_martial": {
        "epic_scale_marker": "rain-slicked rooftops, multi-level neon market scaffolding",
        "foreground_anchor": "wrapped fist guard or steel blade edge in foreground third",
        "midground_tactical": "close-quarters martial duel weaving between market stalls and beams",
        "deep_horizon_scale": "dense rain-lashed neon district rooftops receding into night fog",
        "combat_motion_grammar": "rapid 3-beat strikes, tonfa and dagger parries, torso pivots, wet-ground slides",
        "camera_trajectory_cycle": ("35mm whip-pan", "85mm strike", "50mm counter", "35mm chain"),
    },
    "western_magic": {
        "epic_scale_marker": "vaulted gothic cathedrals, colossal spinning brass astrolabes",
        "foreground_anchor": "carved oak rune staff and billowing velvet sleeve in foreground third",
        "midground_tactical": "mages dueling across concentric glowing floor rune circles",
        "deep_horizon_scale": "soaring stained-glass arches and suspended astral library galleries",
        "combat_motion_grammar": "wand and staff rune-circle casts, ward deflections, arcane beam clashes",
        "camera_trajectory_cycle": ("24mm cathedral tilt", "35mm orbit", "85mm rune hand", "35mm push"),
    },
    "mystery_detective": {
        "epic_scale_marker": "rain-drenched noir alleys, sweeping searchlights, tall archive halls",
        "foreground_anchor": "trench-coat lapel and brass flashlight beam in foreground third",
        "midground_tactical": "investigator tracking wet footprints past brick alley arches",
        "deep_horizon_scale": "misty harbor cranes and towering noir clocktower in distant rain",
        "combat_motion_grammar": "evidence reveals, shadowy coat-tail pursuits, sudden flashlight sweeps",
        "camera_trajectory_cycle": ("28mm venetian chiaroscuro", "50mm OTS", "85mm clue", "35mm creep"),
    },
    "slice_of_life_healing": {
        "epic_scale_marker": "panoramic sunlit countryside valleys, warm timber cafe terraces",
        "foreground_anchor": "ceramic coffee cup or wooden windowsill edge in foreground third",
        "midground_tactical": "characters sharing unhurried daily tasks across sunlit wooden table",
        "deep_horizon_scale": "rolling emerald hills, distant village rooftops, and soft cumulus clouds",
        "combat_motion_grammar": "gentle cooking, sketching, and pouring motions with wind in linen curtains",
        "camera_trajectory_cycle": ("35mm gentle drift", "50mm warm two-shot", "85mm hands/cup"),
    },
}


def _resolve_choreography_fields(genre_id: str) -> dict[str, Any]:
    gid = str(genre_id or "").strip().lower() or "xianxia_3d_cg"
    fn = get_choreography_spec if callable(get_choreography_spec) else getattr(_presets, "get_choreography_spec", None)
    if callable(fn):
        try:
            spec = fn(gid)
            if spec is not None:
                return {
                    "epic_scale_marker": getattr(spec, "epic_scale_marker", ""),
                    "foreground_anchor": getattr(spec, "foreground_anchor", ""),
                    "midground_tactical": getattr(spec, "midground_tactical", ""),
                    "deep_horizon_scale": getattr(spec, "deep_horizon_scale", ""),
                    "combat_motion_grammar": getattr(spec, "combat_motion_grammar", ""),
                    "camera_trajectory_cycle": getattr(spec, "camera_trajectory_cycle", ()),
                }
        except Exception:
            pass
    return _FALLBACK_CHOREOGRAPHY.get(gid, _FALLBACK_CHOREOGRAPHY["xianxia_3d_cg"])


def build_epic_scale_clause(
    genre_id: str,
    scene_tier: str,
    shot_type: str = "",
) -> str:
    """Emit 3-layer spatial depth & 24mm wide scale framing for TIER_S or ENVIRONMENT_DYNAMIC."""
    tier_norm = str(scene_tier or "").strip().upper()
    shot_norm = str(shot_type or "").strip().lower()
    if tier_norm != SceneTier.TIER_S.value and shot_norm != ShotType.ENVIRONMENT_DYNAMIC.value:
        return ""
    fields = _resolve_choreography_fields(genre_id)
    fg = str(fields.get("foreground_anchor") or "").strip()
    mg = str(fields.get("midground_tactical") or "").strip()
    dh = str(fields.get("deep_horizon_scale") or "").strip()
    marker = str(fields.get("epic_scale_marker") or "").strip()
    clause = (
        f"Wide 24mm epic composition with 3-layer spatial depth: "
        f"foreground anchor ({fg}), midground tactical ({mg}), deep horizon scale ({dh}), "
        f"epic scale featuring {marker}"
    )
    return separate_paired_concepts(clause)


def build_combat_choreography_clause(
    genre_id: str,
    *,
    is_combat: bool = True,
) -> str:
    """Emit genre-specific kinetic/combat motion grammar and camera trajectory cycle."""
    if not is_combat:
        return ""
    fields = _resolve_choreography_fields(genre_id)
    grammar = str(fields.get("combat_motion_grammar") or "").strip()
    traj_raw = fields.get("camera_trajectory_cycle") or ()
    if isinstance(traj_raw, (list, tuple)):
        traj = " -> ".join(str(x).strip() for x in traj_raw if str(x).strip())
    else:
        traj = str(traj_raw or "").strip()
    parts: list[str] = []
    if grammar:
        parts.append(f"Kinetic choreography: {grammar}")
    if traj:
        parts.append(f"Camera trajectory cycle: {traj}")
    return separate_paired_concepts("; ".join(parts))


def build_location_epoch_prompt(
    base_desc: str,
    epoch: LocationEpoch | Any | None,
) -> str:
    """Assemble immutable location layout with LocationEpoch delta and concept separation."""
    base = _nfc(base_desc).strip()
    if epoch is None:
        return separate_paired_concepts(base)
    if isinstance(epoch, dict):
        delta = _nfc(epoch.get("delta_prompt_en", "")).strip()
        marks_raw = epoch.get("cumulative_marks") or []
    else:
        delta = _nfc(getattr(epoch, "delta_prompt_en", "")).strip()
        marks_raw = getattr(epoch, "cumulative_marks", None) or []
    marks = [_nfc(m).strip() for m in marks_raw if _nfc(m).strip()]
    extra_marks = [m for m in marks if m.lower() not in delta.lower()]
    parts = [p for p in (base, delta, ", ".join(extra_marks)) if p]
    return separate_paired_concepts("; ".join(parts))


__all__ = [
    "CONCEPT_SEPARATION_RULES",
    "ConceptSeparationRule",
    "SpatialBlockingResult",
    "build_combat_choreography_clause",
    "build_epic_scale_clause",
    "build_location_epoch_prompt",
    "resolve_spatial_blocking",
    "sanitize_flow_prompt_syntax",
    "separate_paired_concepts",
]
