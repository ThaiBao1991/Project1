"""Built-in genre presets and custom preset management for MakingMovie Studio."""

from __future__ import annotations

from dataclasses import dataclass
import re
from pathlib import Path
from typing import Iterable

from making_movie.models import (
    BgmMood,
    DEFAULT_DATA_ROOT,
    GenrePreset,
    ProjectConfig,
    RESOLUTION_PROFILES,
    RefAnalysisResult,
    SubtitleStyleName,
    VideoTypeStyleProfile,
    VoiceRole,
    atomic_write_json,
    project_dir,
    read_json,
    utc_now_iso,
)


@dataclass(frozen=True)
class GenreChoreographySpec:
    genre_id: str
    epic_scale_marker: str
    foreground_anchor: str
    midground_tactical: str
    deep_horizon_scale: str
    combat_motion_grammar: str
    camera_trajectory_cycle: tuple[str, ...]
    vfx_hooks: tuple[str, ...]
    genre_limitation_policy: str  # "realistic_strict" | "fantasy_regrowth"


GENRE_CHOREOGRAPHY_SPECS: dict[str, GenreChoreographySpec] = {
    "xianxia_3d_cg": GenreChoreographySpec(
        genre_id="xianxia_3d_cg",
        epic_scale_marker="floating multi-tiered temples, ten-thousand spirit sword arrays above cloud seas",
        foreground_anchor="hero silhouette and glowing spirit-sword edge anchored in lower-left third",
        midground_tactical="cultivator formations, carved temple pillars, swirling qi banners across courtyard",
        deep_horizon_scale="colossal floating mountain peaks and tiered celestial palaces veiled in volumetric mist",
        combat_motion_grammar="mid-air sword-qi clashes, palm-seal shockwaves, billowing Daoist silk sleeves",
        camera_trajectory_cycle=("24mm crane", "50mm 3/4 OTS", "85mm kinetic", "35mm dolly chain"),
        vfx_hooks=("embers", "spirit_mist", "sword_aura"),
        genre_limitation_policy="fantasy_regrowth",
    ),
    "romance_urban_25d": GenreChoreographySpec(
        genre_id="romance_urban_25d",
        epic_scale_marker="sunlit city bridges, sweeping cherry-blossom avenues, warm glass atriums",
        foreground_anchor="character shoulder and fluttering scarf or umbrella rim in soft foreground bokeh",
        midground_tactical="golden-hour pedestrian bridge, cafe terrace tables, gentle blossom drift",
        deep_horizon_scale="glowing sunset metropolitan skyline and pastel clouds across the river",
        combat_motion_grammar="emotional micro-gestures, shared umbrella walk, eye-line turns and soft hair breeze",
        camera_trajectory_cycle=("35mm drift", "50mm OTS", "85mm soft close-up", "35mm dolly"),
        vfx_hooks=("petals_bokeh",),
        genre_limitation_policy="realistic_strict",
    ),
    "historical_heroic": GenreChoreographySpec(
        genre_id="historical_heroic",
        epic_scale_marker="vast siege battlements, crimson banner battalions, burning watchtowers",
        foreground_anchor="armored vanguard general and dragon-spear shaft in lower foreground third",
        midground_tactical="phalanx shield-walls, charging cavalry dust plumes, siege ladders",
        deep_horizon_scale="towering imperial fortress battlements and smoke-lit dawn mountains",
        combat_motion_grammar="spear and halberd thrusts, shield-wall impacts, swirling war cloaks and dust plumes",
        camera_trajectory_cycle=("24mm siege crane", "35mm push", "85mm armor clash", "handheld impact"),
        vfx_hooks=("embers", "camera_shake"),
        genre_limitation_policy="realistic_strict",
    ),
    "scifi_apocalypse": GenreChoreographySpec(
        genre_id="scifi_apocalypse",
        epic_scale_marker="towering collapsed megastructures, orbital debris sky, neon storm canyons",
        foreground_anchor="exo-armored commander visor edge and plasma blade glow in foreground third",
        midground_tactical="shattered highway overpasses, holographic drones, armored squad barricades",
        deep_horizon_scale="tilted skyscraper skeletons and orbital ring debris under electric storm clouds",
        combat_motion_grammar="exo-armor boost dashes, plasma blade parries, crackling electromagnetic arcs",
        camera_trajectory_cycle=("24mm wide ruin", "low-angle 35mm", "85mm muzzle/blade", "35mm track"),
        vfx_hooks=("night_rain", "lightning"),
        genre_limitation_policy="fantasy_regrowth",
    ),
    "horror_spiritual": GenreChoreographySpec(
        genre_id="horror_spiritual",
        epic_scale_marker="endless fog-choked ancestral courtyards, towering shadowed shrines",
        foreground_anchor="flickering lantern or peachwood talisman edge in dim foreground third",
        midground_tactical="corridor of ancestral tablets, creeping indigo mist, swaying paper banners",
        deep_horizon_scale="looming dark shrine eaves and storm-lit haunted ridge swallowed by fog",
        combat_motion_grammar="talisman throws, sudden lantern flicker recoils, creeping shadow lunges",
        camera_trajectory_cycle=("24mm slow drift", "35mm canted OTS", "85mm hand/bell", "50mm lock"),
        vfx_hooks=("spirit_mist", "night_rain", "lightning"),
        genre_limitation_policy="fantasy_regrowth",
    ),
    "urban_modern": GenreChoreographySpec(
        genre_id="urban_modern",
        epic_scale_marker="twilight glass-tower canyons, elevated highway light trails",
        foreground_anchor="tailored coat shoulder or glass railing edge in foreground third",
        midground_tactical="modern plaza traffic reflections, glass atrium walkways, wet asphalt crosswalks",
        deep_horizon_scale="panoramic illuminated financial district towers against twilight sky",
        combat_motion_grammar="foot-chase vaulting, sharp door breaches, tense boardroom standoffs",
        camera_trajectory_cycle=("24mm skyline glide", "35mm tracking", "50mm OTS", "85mm detail"),
        vfx_hooks=("romantic_bokeh",),
        genre_limitation_policy="realistic_strict",
    ),
    "action_martial": GenreChoreographySpec(
        genre_id="action_martial",
        epic_scale_marker="rain-slicked rooftops, multi-level neon market scaffolding",
        foreground_anchor="wrapped fist or carbon-steel tonfa silhouette in dynamic foreground third",
        midground_tactical="narrow rain-soaked scaffolding ledges, neon signboards, crashing crates",
        deep_horizon_scale="dense multi-tiered city rooftops and glowing neon towers in storm mist",
        combat_motion_grammar="rapid 3-beat strikes, tonfa and dagger parries, torso pivots, wet-ground slides",
        camera_trajectory_cycle=("35mm whip-pan", "85mm strike", "50mm counter", "35mm chain"),
        vfx_hooks=("embers", "camera_shake", "sword_aura"),
        genre_limitation_policy="realistic_strict",
    ),
    "western_magic": GenreChoreographySpec(
        genre_id="western_magic",
        epic_scale_marker="vaulted gothic cathedrals, colossal spinning brass astrolabes",
        foreground_anchor="carved oak rune staff crystal or floating grimoire edge in foreground third",
        midground_tactical="towering arched stone nave, levitating bookshelves, glowing floor sigil rings",
        deep_horizon_scale="soaring stained-glass cathedral rose windows and astral starlight dome",
        combat_motion_grammar="wand and staff rune-circle casts, ward deflections, arcane beam clashes",
        camera_trajectory_cycle=("24mm cathedral tilt", "35mm orbit", "85mm rune hand", "35mm push"),
        vfx_hooks=("embers", "spirit_mist", "lightning"),
        genre_limitation_policy="fantasy_regrowth",
    ),
    "mystery_detective": GenreChoreographySpec(
        genre_id="mystery_detective",
        epic_scale_marker="rain-drenched noir alleys, sweeping searchlights, tall archive halls",
        foreground_anchor="trench coat lapel or brass flashlight beam in chiaroscuro foreground third",
        midground_tactical="wet cobblestone alley, venetian-blind office desk, pinned red-string city map",
        deep_horizon_scale="fog-bound brick warehouses and distant harbor searchlights in midnight rain",
        combat_motion_grammar="evidence reveals, shadowy coat-tail pursuits, sudden flashlight sweeps",
        camera_trajectory_cycle=("28mm venetian chiaroscuro", "50mm OTS", "85mm clue", "35mm creep"),
        vfx_hooks=("night_rain", "spirit_mist"),
        genre_limitation_policy="realistic_strict",
    ),
    "slice_of_life_healing": GenreChoreographySpec(
        genre_id="slice_of_life_healing",
        epic_scale_marker="panoramic sunlit countryside valleys, warm timber cafe terraces",
        foreground_anchor="ceramic pour-over kettle or wooden windowsill flowers in foreground third",
        midground_tactical="warm timber porch tables, fluttering linen curtains, sunlit garden path",
        deep_horizon_scale="rolling emerald countryside hills and soft cumulus clouds in morning light",
        combat_motion_grammar="gentle cooking, sketching, pouring motions, and soft wind in linen curtains",
        camera_trajectory_cycle=("35mm gentle drift", "50mm warm two-shot", "85mm hands/cup"),
        vfx_hooks=("petals_bokeh",),
        genre_limitation_policy="realistic_strict",
    ),
}


VOICE_ROLE_MAP: dict[str, dict[str, str]] = {
    VoiceRole.NARRATOR.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "+0%",
        "pitch": "-2Hz",
    },
    VoiceRole.MALE_LEAD.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "+4%",
        "pitch": "+3Hz",
    },
    VoiceRole.FEMALE_LEAD.value: {
        "voice": "vi-VN-HoaiMyNeural",
        "rate": "+2%",
        "pitch": "+4Hz",
    },
    VoiceRole.ELDER.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "-10%",
        "pitch": "-12Hz",
    },
    VoiceRole.VILLAIN.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "-4%",
        "pitch": "-18Hz",
    },
}


BUILTIN_PRESETS: dict[str, GenrePreset] = {
    "xianxia_3d_cg": GenrePreset(
        preset_id="xianxia_3d_cg",
        display_name="3D Tiên Hiệp / Huyền Huyễn CG",
        description=(
            "Phong cách tiên hiệp huyền huyễn 3D CG: nhịp cắt nhanh 3.5-4.5s, "
            "phụ đề viền dày chữ hoa nổi bật, linh khí, tàn lửa và kiếm khí."
        ),
        palette_hex=["#0d1321", "#1d2d44", "#3e5c76", "#f0a500", "#72efdd"],
        avg_shot_sec=4.0,
        subtitle_style=SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
        bgm_mood=BgmMood.XIANXIA_EPIC.value,
        default_vfx=["embers", "spirit_mist", "sword_aura"],
        camera_style="dynamic_parallax",
        visual_style_prompt=(
            "3D xianxia donghua CG cinematic lighting, bioluminescent spirit energy, "
            "floating mountain temples, dramatic volumetric mist, rich dark teal and gold"
        ),
    ),
    "romance_urban_25d": GenrePreset(
        preset_id="romance_urban_25d",
        display_name="Ngôn Tình / Đô Thị 2.5D",
        description=(
            "Phong cách ngôn tình đô thị 2.5D ấm áp: chuyển cảnh mượt 5-6s, "
            "phụ đề hộp trắng chữ tối thanh lịch, ánh nắng hoàng hôn và bokeh cánh hoa."
        ),
        palette_hex=["#2b2d42", "#8d99ae", "#ffb5a7", "#fcd5ce", "#fff1e6"],
        avg_shot_sec=5.5,
        subtitle_style=SubtitleStyleName.ROMANCE_WHITE_BOX.value,
        bgm_mood=BgmMood.ROMANTIC_SOFT.value,
        default_vfx=["petals_bokeh"],
        camera_style="gentle_drift",
        visual_style_prompt=(
            "2.5D urban romance anime illustration, warm golden hour sunbeams, "
            "soft pastel bokeh, cherry blossom petals, delicate emotional atmosphere"
        ),
    ),
    "historical_heroic": GenrePreset(
        preset_id="historical_heroic",
        display_name="Lịch Sử Cổ Trang Hào Hùng",
        description=(
            "Phong cách sử thi cổ trang hào hùng: đại cảnh hoàng cung và sa trường, "
            "nhịp dựng dồn dập, trống trận và hiệu ứng rung chấn chiến trường."
        ),
        palette_hex=["#1a1412", "#4a2511", "#8c3b19", "#d4a373", "#f6bd60"],
        avg_shot_sec=4.5,
        subtitle_style=SubtitleStyleName.CINEMA_CLASSIC.value,
        bgm_mood=BgmMood.BATTLE_INTENSE.value,
        default_vfx=["embers", "camera_shake"],
        camera_style="dramatic_push",
        visual_style_prompt=(
            "Epic ancient Asian historical cinema, crimson banners, gilded palace roofs, "
            "burning torches and rising war embers, high-contrast warm bronze palette"
        ),
    ),
    "scifi_apocalypse": GenrePreset(
        preset_id="scifi_apocalypse",
        display_name="Sci-Fi / Mạt Thế",
        description=(
            "Phong cách khoa học viễn tưởng hậu tận thế: đô thị đổ nát trong mưa đêm, "
            "ánh chớp neon lạnh, tiết tấu kịch tính cao."
        ),
        palette_hex=["#0b0f19", "#1b263b", "#415a77", "#00bbf9", "#e0fbfc"],
        avg_shot_sec=4.0,
        subtitle_style=SubtitleStyleName.CINEMA_CLASSIC.value,
        bgm_mood=BgmMood.BATTLE_INTENSE.value,
        default_vfx=["night_rain", "lightning"],
        camera_style="dynamic_parallax",
        visual_style_prompt=(
            "Cyberpunk post-apocalypse sci-fi concept art, storm-drenched megastructure ruins, "
            "cold cyan lightning arcs, dramatic rain streaks, steel blue shadows"
        ),
    ),
    "horror_spiritual": GenrePreset(
        preset_id="horror_spiritual",
        display_name="Kinh Dị Tâm Linh",
        description=(
            "Phong cách kinh dị tâm linh u ám: sương mù lạnh lẽo, từ đường cổ mờ tối, "
            "mưa đêm và tia chớp bất chợt tạo căng thẳng."
        ),
        palette_hex=["#0a090c", "#1c1b29", "#34314c", "#7f5af0", "#94a1b2"],
        avg_shot_sec=5.0,
        subtitle_style=SubtitleStyleName.CINEMA_CLASSIC.value,
        bgm_mood=BgmMood.MYSTERY_DARK.value,
        default_vfx=["spirit_mist", "night_rain", "lightning"],
        camera_style="gentle_drift",
        visual_style_prompt=(
            "Dark Asian spiritual horror atmosphere, eerie indigo fog, flickering ancestral candles, "
            "stormy midnight shadows, unsettling supernatural contrast"
        ),
    ),
    "urban_modern": GenrePreset(
        preset_id="urban_modern",
        display_name="Đô Thị Hiện Đại (Urban)",
        description=(
            "Phong cách đô thị hiện đại: nhịp dựng mượt 4.5-5.0s, ánh đèn thành phố lúc hoàng hôn, "
            "phụ đề điện ảnh gọn gàng và màu sắc ấm áp tương phản."
        ),
        palette_hex=["#141b29", "#2c3e50", "#e07a5f", "#f2cc8f", "#f4f1de"],
        avg_shot_sec=4.8,
        subtitle_style=SubtitleStyleName.CINEMA_CLASSIC.value,
        bgm_mood=BgmMood.ROMANTIC_SOFT.value,
        default_vfx=["romantic_bokeh"],
        camera_style="gentle_drift",
        visual_style_prompt=(
            "Modern metropolitan cinema, neon twilight skyline, glass skyscrapers, "
            "warm streetlamps and wet asphalt reflections, sleek contemporary color grading"
        ),
    ),
    "action_martial": GenrePreset(
        preset_id="action_martial",
        display_name="Hành Động / Võ Thuật (Action)",
        description=(
            "Phong cách hành động võ thuật tốc độ cao: nhịp cắt dồn dập 3.0-3.5s, "
            "rung chấn va chạm, tia lửa và ánh sáng kịch tính."
        ),
        palette_hex=["#0f111a", "#2b1917", "#b5171e", "#f77f00", "#eae2b7"],
        avg_shot_sec=3.2,
        subtitle_style=SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
        bgm_mood=BgmMood.BATTLE_INTENSE.value,
        default_vfx=["embers", "camera_shake", "sword_aura"],
        camera_style="dramatic_push",
        visual_style_prompt=(
            "High-octane martial arts action cinema, kinetic combat choreography, "
            "flying sparks and dynamic rain droplets, high-contrast rim lighting"
        ),
    ),
    "western_magic": GenrePreset(
        preset_id="western_magic",
        display_name="Ma Thuật Phương Tây (Western Magic)",
        description=(
            "Phong cách kỳ ảo ma thuật phương Tây: học viện gothic cổ điển, vòng tròn cổ ngữ "
            "phát sáng, sương ma pháp và tia chớp phép thuật."
        ),
        palette_hex=["#100b1c", "#24193c", "#5e3a8c", "#f4b942", "#9bf6ff"],
        avg_shot_sec=4.2,
        subtitle_style=SubtitleStyleName.CINEMA_CLASSIC.value,
        bgm_mood=BgmMood.XIANXIA_EPIC.value,
        default_vfx=["embers", "spirit_mist", "lightning"],
        camera_style="dynamic_parallax",
        visual_style_prompt=(
            "Epic Western arcane fantasy cinema, gothic vaulted academy halls, glowing golden rune circles, "
            "floating spellbooks, sapphire and amber volumetric magic light"
        ),
    ),
    "mystery_detective": GenrePreset(
        preset_id="mystery_detective",
        display_name="Trinh Thám / Huyền Bí (Mystery)",
        description=(
            "Phong cách trinh thám noir huyền bí: hẻm mưa đêm, ánh đèn vàng cắt bóng "
            "tương phản mạnh và nhịp điều tra căng thẳng."
        ),
        palette_hex=["#0b0d12", "#1c222e", "#3d4c5c", "#d4a373", "#cbd5e1"],
        avg_shot_sec=4.6,
        subtitle_style=SubtitleStyleName.CINEMA_CLASSIC.value,
        bgm_mood=BgmMood.MYSTERY_DARK.value,
        default_vfx=["night_rain", "spirit_mist"],
        camera_style="gentle_drift",
        visual_style_prompt=(
            "Atmospheric neo-noir detective thriller, rain-slicked midnight alleyways, "
            "dramatic chiaroscuro venetian-blind shadows, muted amber streetlamps"
        ),
    ),
    "slice_of_life_healing": GenrePreset(
        preset_id="slice_of_life_healing",
        display_name="Đời Thường / Chữa Lành (Slice of Life)",
        description=(
            "Phong cách đời thường chữa lành nhẹ nhàng: khung hình 5.5s thư thái, "
            "quán cà phê nắng sớm, đồng quê thanh bình và sắc pastel dịu mắt."
        ),
        palette_hex=["#3d405b", "#81b29a", "#f2cc8f", "#f4f1de", "#e07a5f"],
        avg_shot_sec=5.5,
        subtitle_style=SubtitleStyleName.ROMANCE_WHITE_BOX.value,
        bgm_mood=BgmMood.ROMANTIC_SOFT.value,
        default_vfx=["petals_bokeh"],
        camera_style="gentle_drift",
        visual_style_prompt=(
            "Serene slice-of-life healing animation, sunlit countryside cafe, "
            "warm pastel morning rays, gentle breeze and comforting natural depth"
        ),
    ),
}


def _clone_preset(preset: GenrePreset) -> GenrePreset:
    return GenrePreset.from_dict(preset.to_dict())


def _safe_preset_filename(preset_id: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9._-]+", "_", preset_id.strip()).strip("._")
    return cleaned or "custom_preset"


def list_presets(custom_dir: Path | str | Iterable[Path | str] | None = None) -> list[GenrePreset]:
    """Return all built-in presets merged with any custom presets from custom_dir(s)."""
    by_id: dict[str, GenrePreset] = {
        pid: _clone_preset(p) for pid, p in BUILTIN_PRESETS.items()
    }
    if custom_dir is not None:
        if isinstance(custom_dir, (Path, str)):
            dirs = [Path(custom_dir)]
        else:
            dirs = [Path(d) for d in custom_dir if d is not None and str(d).strip()]
        for cdir in dirs:
            if cdir.is_dir():
                for json_file in sorted(cdir.glob("*.json")):
                    try:
                        raw = read_json(json_file)
                        if isinstance(raw, dict):
                            loaded = GenrePreset.from_dict(raw)
                            if loaded.preset_id:
                                by_id[loaded.preset_id] = loaded
                    except Exception:
                        continue
    return list(by_id.values())


def get_preset(
    preset_id: str,
    custom_dir: Path | str | Iterable[Path | str] | None = None,
) -> GenrePreset:
    """Lookup a preset by preset_id across built-in and optional custom_dir(s) presets."""
    for preset in list_presets(custom_dir=custom_dir):
        if preset.preset_id == preset_id:
            return preset
    raise KeyError(f"Unknown genre preset: {preset_id!r}")


def resolve_project_preset(
    genre_id: str,
    config: ProjectConfig | None = None,
) -> GenrePreset:
    """Resolve preset layering built-in -> <data_root>/custom_presets -> <project_dir>/custom_presets."""
    dirs: list[Path] = []
    if config is not None:
        if str(getattr(config, "data_root", "") or "").strip():
            dirs.append(Path(config.data_root) / "custom_presets")
        try:
            dirs.append(project_dir(config) / "custom_presets")
        except Exception:
            pass
    try:
        return get_preset(genre_id, custom_dir=dirs if dirs else None)
    except KeyError:
        return _clone_preset(BUILTIN_PRESETS["xianxia_3d_cg"])


def save_custom_preset(preset: GenrePreset, custom_dir: Path) -> Path:
    """Persist a custom GenrePreset as UTF-8 JSON inside custom_dir."""
    cdir = Path(custom_dir)
    cdir.mkdir(parents=True, exist_ok=True)
    target = cdir / f"{_safe_preset_filename(preset.preset_id)}.json"
    return atomic_write_json(target, preset.to_dict())


def preset_from_ref_analysis(
    analysis: RefAnalysisResult,
    preset_id: str,
    display_name: str,
    base_genre_id: str = "xianxia_3d_cg",
) -> GenrePreset:
    """Build a customizable GenrePreset derived from a RefAnalysisResult."""
    try:
        base = get_preset(base_genre_id)
    except KeyError:
        try:
            base = get_preset(analysis.suggested_preset_id)
        except KeyError:
            base = _clone_preset(BUILTIN_PRESETS["xianxia_3d_cg"])

    palette = [c for c in analysis.dominant_palette_hex if isinstance(c, str) and c.startswith("#")]
    if not palette:
        palette = list(base.palette_hex)
    while len(palette) < 4:
        palette.append(palette[-1])
    palette = palette[:6]

    shot_sec = round(max(1.5, min(20.0, float(analysis.avg_shot_sec or base.avg_shot_sec))), 2)
    subtitle_style = analysis.recommended_subtitle_style or base.subtitle_style
    source_name = Path(analysis.source_path).name if analysis.source_path else "reference.mp4"

    return GenrePreset(
        preset_id=preset_id,
        display_name=display_name,
        description=(
            f"Derived from {source_name} "
            f"({analysis.width}x{analysis.height}@{analysis.fps:.2f}fps, "
            f"avg_shot={shot_sec:.2f}s, brightness={analysis.avg_brightness:.2f}, "
            f"saturation={analysis.avg_saturation:.2f})."
        ),
        palette_hex=palette,
        avg_shot_sec=shot_sec,
        subtitle_style=subtitle_style,
        bgm_mood=base.bgm_mood,
        default_vfx=list(base.default_vfx),
        camera_style=base.camera_style,
        visual_style_prompt=(
            f"{base.visual_style_prompt}; palette {', '.join(palette)}; "
            f"shot pacing ~{shot_sec:.1f}s"
        ).strip("; "),
    )


def get_choreography_spec(genre_id: str) -> GenreChoreographySpec:
    """Return GenreChoreographySpec for genre_id with safe xianxia_3d_cg fallback."""
    key = str(genre_id or "").strip()
    return GENRE_CHOREOGRAPHY_SPECS.get(key, GENRE_CHOREOGRAPHY_SPECS["xianxia_3d_cg"])


def resolve_style_profile(
    video_type: str,
    *,
    ref_video: Path | str | None = None,
    script_path: Path | str | None = None,
    force_reanalyze: bool = False,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    allow_aspect_override: bool = False,
    auto_branch: bool = False,
) -> VideoTypeStyleProfile:
    """Cache-first style profile resolution from _style_bank, analyzing video/script only when needed."""
    from making_movie import ref_analyzer

    vt = str(video_type or "").strip() or "xianxia_3d_cg"
    cached = ref_analyzer.load_style_profile(vt, data_root)
    if cached is not None and not force_reanalyze:
        if script_path is not None:
            sp_str = str(script_path)
            if sp_str not in cached.source_scripts:
                return ref_analyzer.ingest_script_to_style_bank(
                    script_path,
                    video_type=cached.video_type,
                    data_root=data_root,
                    aspect_ratio=cached.aspect_ratio,
                    allow_aspect_override=allow_aspect_override,
                    auto_branch=auto_branch,
                )
        return cached

    if ref_video is not None:
        ref_res = ref_analyzer.analyze_reference_video(ref_video)
        return ref_analyzer.ingest_reference_to_style_bank(
            ref_res,
            video_type=vt,
            script_path=script_path,
            data_root=data_root,
            allow_aspect_override=allow_aspect_override,
            auto_branch=auto_branch,
        )

    if script_path is not None:
        return ref_analyzer.ingest_script_to_style_bank(
            script_path,
            video_type=vt,
            data_root=data_root,
            allow_aspect_override=allow_aspect_override,
            auto_branch=auto_branch,
        )

    try:
        preset = get_preset(vt)
    except KeyError:
        preset = _clone_preset(BUILTIN_PRESETS["xianxia_3d_cg"])

    choreo = get_choreography_spec(preset.preset_id)
    return VideoTypeStyleProfile(
        video_type=vt,
        sample_count=0,
        source_refs=[],
        source_scripts=[],
        palette_hex=list(preset.palette_hex[:5]),
        brightness_range=(0.35, 0.55),
        saturation_range=(0.30, 0.60),
        avg_cut_interval_sec=max(1.5, min(15.0, float(preset.avg_shot_sec or 4.25))),
        aspect_ratio="16:9",
        camera_grammar_tokens=list(choreo.camera_trajectory_cycle),
        dialogue_density_wpm=135.0,
        scene_pacing_curve=["setup", "rising", "climax", "cooldown"],
        genre_preset_id=preset.preset_id,
        updated_at=utc_now_iso(),
    )


__all__ = [
    "BUILTIN_PRESETS",
    "GENRE_CHOREOGRAPHY_SPECS",
    "GenreChoreographySpec",
    "RESOLUTION_PROFILES",
    "VOICE_ROLE_MAP",
    "get_choreography_spec",
    "list_presets",
    "get_preset",
    "preset_from_ref_analysis",
    "resolve_project_preset",
    "resolve_style_profile",
    "save_custom_preset",
]
