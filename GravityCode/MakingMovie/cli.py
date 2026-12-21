"""MakingMovie Studio CLI — 12 subcommands for V4 multi-account Flow, regional audio, spatial blocking, backup & Marathon."""

from __future__ import annotations

import argparse
import inspect
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

if sys.platform == "win32":
    for _stream_name in ("stdout", "stderr"):
        _stream = getattr(sys, _stream_name, None)
        if _stream is not None and hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

from mywork_shared import SmartAIRouter
from mywork_shared.media_waterfall import FFPROBE_BIN

from making_movie import (
    DEFAULT_DATA_ROOT,
    audio_engine,
    backup_manager,
    flow_account_ledger,
    flow_browser_launcher,
    flow_studio_bridge,
    i18n,
    presets,
    quota_bridge,
    ref_analyzer,
    render_pipeline,
    secrets_store,
    story_engine,
)
from making_movie.flow_account_ledger import (
    BatchShotPlanner,
    FlowAccountLedger,
    FlowAccountTier,
    FlowPoolPolicy,
)
from making_movie.models import (
    DialoguePromptMode,
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    ResolutionProfile,
    ShotSpec,
    StoryMemory,
    SubtitleStyleName,
    VoiceRegion,
    WorldBible,
    atomic_write_json,
    episode_dir,
    project_dir,
    read_json,
)
from making_movie.shot_director import ShotDirector


def _custom_presets_dir(data_root: str | Path) -> Path:
    return Path(data_root) / "custom_presets"


def _load_project_bundle(
    slug: str, data_root: str | Path
) -> tuple[ProjectConfig, WorldBible, StoryMemory]:
    root = Path(data_root) / slug
    proj_file = root / "project.json"
    alt_proj_file = root / "project_config.json"
    if not proj_file.is_file() and alt_proj_file.is_file():
        proj_file = alt_proj_file
    if not proj_file.is_file():
        raise FileNotFoundError(
            f"Project '{slug}' not found at {proj_file}. Run `init-project` first."
        )
    cfg = ProjectConfig.from_dict(read_json(proj_file))
    # Honor explicit data_root if project was moved/accessed via flag
    cfg.data_root = str(Path(data_root))

    bible_file = root / "world_bible.json"
    if bible_file.is_file():
        bible = WorldBible.from_dict(read_json(bible_file))
    else:
        bible = WorldBible(
            project_slug=cfg.project_slug,
            title=cfg.title,
            genre_id=cfg.genre_id,
        )

    mem_file = root / "story_memory.json"
    if mem_file.is_file():
        memory = StoryMemory.from_dict(read_json(mem_file))
    else:
        memory = StoryMemory(project_slug=cfg.project_slug)

    return cfg, bible, memory


def _probe_media_json(media_path: Path) -> dict[str, Any]:
    cmd = [
        FFPROBE_BIN,
        "-v",
        "error",
        "-show_format",
        "-show_streams",
        "-of",
        "json",
        str(media_path),
    ]
    creationflags = 0
    if sys.platform == "win32":
        creationflags = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
            subprocess, "CREATE_NO_WINDOW", 0
        )
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=creationflags,
        timeout=30,
    )
    if proc.returncode != 0:
        return {}
    try:
        return json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        return {}


def _format_ffprobe_summary(media_path: Path) -> str:
    payload = _probe_media_json(media_path)
    fmt = payload.get("format") or {}
    streams = payload.get("streams") or []
    v_st = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_st = next((s for s in streams if s.get("codec_type") == "audio"), None)
    dur = float(fmt.get("duration") or (v_st or {}).get("duration") or 0.0)
    size_mb = (media_path.stat().st_size / (1024 * 1024)) if media_path.is_file() else 0.0
    v_desc = (
        f"{v_st.get('codec_name')} ({v_st.get('profile')}, {v_st.get('pix_fmt')}) "
        f"{v_st.get('width')}x{v_st.get('height')} @ {v_st.get('r_frame_rate')}"
        if v_st
        else "none"
    )
    a_desc = (
        f"{a_st.get('codec_name')} {a_st.get('sample_rate')}Hz {a_st.get('channels')}ch"
        if a_st
        else "none"
    )
    return (
        f"FFprobe Summary -> {media_path}\n"
        f"  Duration : {dur:.2f}s ({dur / 60.0:.2f} min) | Size: {size_mb:.2f} MiB\n"
        f"  Video    : {v_desc}\n"
        f"  Audio    : {a_desc}"
    )


def _cmd_analyze_ref(args: argparse.Namespace) -> int:
    video_path = str(getattr(args, "video", "") or "").strip()
    script_path = str(getattr(args, "script", "") or "").strip()
    if not video_path and not script_path:
        print("Error: Provide --video and/or --script.", file=sys.stderr)
        return 2

    res = None
    if video_path:
        res = ref_analyzer.analyze_reference_video(
            video_path,
            sample_duration_sec=args.sample_sec,
            scene_threshold=args.threshold,
        )
        if not getattr(args, "json", False):
            print(ref_analyzer.format_analysis_report(res))

    style_profile = None
    video_type = str(getattr(args, "video_type", "") or "").strip()
    if script_path or video_type:
        target_vtype = video_type or (res.suggested_preset_id if res is not None else "default_style")
        style_profile = ref_analyzer.ingest_reference_to_style_bank(
            res,
            video_type=target_vtype,
            script_path=(script_path or None),
            data_root=args.data_root,
            aspect_ratio=str(getattr(args, "aspect_ratio", "16:9") or "16:9"),
            allow_aspect_override=bool(getattr(args, "allow_aspect_override", False)),
            auto_branch=bool(getattr(args, "auto_branch", False)),
        )
        if not getattr(args, "json", False):
            print(
                f"Style Bank -> video_type={style_profile.video_type} | samples={style_profile.sample_count} "
                f"| aspect={style_profile.aspect_ratio} | genre={style_profile.genre_preset_id} "
                f"| avg_cut={style_profile.avg_cut_interval_sec:.2f}s | wpm={style_profile.dialogue_density_wpm:.1f}"
            )

    payload: dict[str, Any] = {}
    if res is not None and style_profile is not None:
        payload = res.to_dict()
        payload["style_profile"] = style_profile.to_dict()
    elif res is not None:
        payload = res.to_dict()
    elif style_profile is not None:
        payload = style_profile.to_dict()

    if getattr(args, "json", False):
        print(json.dumps(payload, ensure_ascii=False, indent=2))

    if args.out_json:
        out_p = atomic_write_json(Path(args.out_json), payload)
        if not getattr(args, "json", False):
            print(f"Saved analysis JSON: {out_p}")

    if args.save_preset_id and res is not None:
        display_name = args.display_name or f"Ref Preset ({args.save_preset_id})"
        preset = presets.preset_from_ref_analysis(
            res,
            preset_id=args.save_preset_id,
            display_name=display_name,
            base_genre_id=args.base_genre or res.suggested_preset_id,
        )
        cdir = Path(args.custom_presets_dir) if args.custom_presets_dir else _custom_presets_dir(args.data_root)
        saved_p = presets.save_custom_preset(preset, cdir)
        if not getattr(args, "json", False):
            print(f"Saved custom preset '{preset.preset_id}' -> {saved_p}")

    return 0


def _emit_voice_catalog(
    *,
    region: str = "",
    include_npc: bool = False,
    as_json: bool = False,
) -> int:
    profiles = audio_engine.list_voice_profiles(
        region=region or None,
        include_npc=bool(include_npc),
    )
    if as_json:
        print(json.dumps([p.to_dict() for p in profiles], ensure_ascii=False, indent=2))
        return 0
    print(
        f"=== Vietnamese Voice Presets (count={len(profiles)}, include_npc={bool(include_npc)}, "
        f"region={region or 'all'}) ==="
    )
    for prof in profiles:
        print(
            f"  - {prof.profile_id:24s} | region={prof.region:5s} | gender={prof.gender:7s} "
            f"| age={prof.age_group:5s} | pitch={prof.offline_pitch_semitones:+5.2f}st "
            f"| speed={prof.offline_speed:.2f} | {prof.display_name}"
        )
    return 0


def _run_continuity_audit(
    plans: list[EpisodePlan],
    bible: WorldBible,
    memory: StoryMemory,
    *,
    strict: bool = False,
    zero_narrator: bool = False,
) -> list[dict[str, Any]]:
    val_fn = getattr(story_engine, "validate_episode_continuity", None)
    if not callable(val_fn):
        val_fn = getattr(story_engine, "audit_episode_continuity", None)
    if not callable(val_fn):
        print("[Continuity] validate_episode_continuity not available on story_engine; skipped.")
        return []

    try:
        sig = inspect.signature(val_fn)
        params = sig.parameters
        has_varkw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values())
    except (TypeError, ValueError):
        params = {}
        has_varkw = False

    all_findings: list[dict[str, Any]] = []
    for ep in plans:
        kw: dict[str, Any] = {}
        if has_varkw or "strict" in params:
            kw["strict"] = bool(strict)
        if zero_narrator and (has_varkw or "zero_narrator" in params):
            kw["zero_narrator"] = True
        findings = val_fn(ep, bible, memory, **kw) or []
        for f in findings:
            item = dict(f) if isinstance(f, dict) else {"message": str(f)}
            item.setdefault("episode_num", ep.episode_num)
            all_findings.append(item)

    if not all_findings:
        print(f"[Continuity] PASS — 0 scene-cast continuity issue(s) across {len(plans)} episode(s).")
    else:
        print(f"[Continuity] Found {len(all_findings)} issue(s):")
        for item in all_findings[:20]:
            print(
                f"  - Ep {item.get('episode_num', '?')} | {item.get('scene_id', '?')} "
                f"| {item.get('rule', item.get('code', 'CHECK'))}: {item.get('message', item)}"
            )
    return all_findings


def _cmd_init_project(args: argparse.Namespace) -> int:
    if getattr(args, "list_voices", False):
        return _emit_voice_catalog(
            region=str(getattr(args, "voice_region", "") or ""),
            include_npc=bool(getattr(args, "include_npc", False)),
            as_json=bool(getattr(args, "json", False)),
        )
    if not getattr(args, "slug", "") or not getattr(args, "title", "") or not getattr(args, "genre", ""):
        print("Error: --slug, --title, and --genre are required for init-project.", file=sys.stderr)
        return 2

    cdirs = [_custom_presets_dir(args.data_root), Path(args.data_root) / args.slug / "custom_presets"]
    try:
        preset = presets.get_preset(args.genre, custom_dir=cdirs)
    except KeyError:
        avail = ", ".join(p.preset_id for p in presets.list_presets(custom_dir=cdirs))
        print(f"Error: Unknown genre preset {args.genre!r}. Available: {avail}", file=sys.stderr)
        return 2
    sub_style = args.subtitle_style or preset.subtitle_style
    require_gen = not bool(getattr(args, "legacy_depth3d", False))

    flow_model = str(getattr(args, "flow_model", "omni_flash") or "omni_flash")
    voice_region = str(
        getattr(args, "voice_region", VoiceRegion.BAC.value) or VoiceRegion.BAC.value
    )
    dialogue_mode = str(
        getattr(args, "dialogue_mode", DialoguePromptMode.CLOSEUP_ONLY.value)
        or DialoguePromptMode.CLOSEUP_ONLY.value
    )
    flow_policy = str(
        getattr(args, "flow_pool_policy", FlowPoolPolicy.ULTRA_PRIORITY.value)
        or FlowPoolPolicy.ULTRA_PRIORITY.value
    )
    allow_wm_free = bool(getattr(args, "allow_watermarked_free", False))
    preserve_raw = not bool(getattr(args, "no_preserve_raw_flow_audio", False))

    cfg = ProjectConfig(
        project_slug=args.slug,
        title=args.title,
        genre_id=preset.preset_id,
        data_root=str(args.data_root),
        quota_mode=args.quota_mode,
        resolution_profile=args.resolution,
        subtitle_style=sub_style,
        burn_subtitles=True,
        require_generative_motion=require_gen,
        flow_model_mode=flow_model,
        preserve_raw_flow_audio=preserve_raw,
        default_voice_region=voice_region,
        dialogue_prompt_mode=dialogue_mode,
        flow_pool_policy=flow_policy,
        allow_watermarked_free=allow_wm_free,
        zero_narrator_mode=bool(getattr(args, "zero_narrator", False)),
    )
    cfg, bible, _memory = story_engine.init_project(
        cfg,
        title=args.title,
        idea_seed=args.idea or "",
    )
    pdir = project_dir(cfg)
    print(f"Initialized project '{cfg.project_slug}' at {pdir}")
    print(f"  Genre     : {preset.display_name} ({cfg.genre_id})")
    print(
        f"  Quota Mode: {cfg.quota_mode} | Resolution: {cfg.resolution_profile} "
        f"| V3/V4 Generative Motion: {cfg.require_generative_motion}"
    )
    print(
        f"  V4 Controls: Region={cfg.default_voice_region} | Dialogue={cfg.dialogue_prompt_mode} "
        f"| FlowPolicy={cfg.flow_pool_policy} | AllowFreeWM={cfg.allow_watermarked_free} "
        f"| PreserveRawFlowAudio={cfg.preserve_raw_flow_audio}"
    )
    print(f"  Characters: {', '.join(bible.characters.keys())}")
    return 0


def _cmd_plan_episode(args: argparse.Namespace) -> int:
    if getattr(args, "list_voices", False):
        return _emit_voice_catalog(
            include_npc=bool(getattr(args, "include_npc", False)),
            as_json=bool(getattr(args, "json", False)),
        )
    if not getattr(args, "slug", ""):
        print("Error: --slug is required for plan-episode.", file=sys.stderr)
        return 2

    cfg, bible, memory = _load_project_bundle(args.slug, args.data_root)
    brief_text = str(getattr(args, "brief_to_14block", "") or "").strip()
    if brief_text:
        from making_movie import cinema_blueprint_compiler

        ep_num_bp = int(getattr(args, "episode", None) or 1)
        ep_d_bp = episode_dir(cfg, ep_num_bp)
        bp = cinema_blueprint_compiler.compile_brief_to_14block_blueprint(
            core_brief=brief_text,
            project_slug=cfg.project_slug,
            title=cfg.title or f"{cfg.project_slug} Draft Ep {ep_num_bp}",
            config=cfg,
            world_bible=bible,
        )
        rep = cinema_blueprint_compiler.audit_cinema_blueprint_prompts(bp, strict_portraits=False)
        out_bp_dir = ep_d_bp / "MultiShot_15s_Pack"
        cinema_blueprint_compiler.export_multishot_15s_pack(bp, out_bp_dir, audit_report=rep)
        if getattr(args, "json", False):
            print(json.dumps({"blueprint": bp.to_dict(), "audit": rep, "pack_dir": str(out_bp_dir)}, ensure_ascii=False, indent=2))
        else:
            checks = rep.get("checks", {})
            print(
                f"14-Block Draft Compiled -> {out_bp_dir} | Audit={'PASS' if rep.get('passed') else 'FAIL'} "
                f"(A1={checks.get('A1')} A2={checks.get('A2')} A3={checks.get('A3')} A4={checks.get('A4')})"
            )
            if getattr(args, "draft_review", False):
                print("Draft review mode active: inspect README_WORKFLOW.md and NanoBanana_Image1_Prompts.txt before video credits.")
        return 0 if rep.get("passed") else 1

    router = None
    if cfg.quota_mode == QuotaMode.HYBRID_QUOTA.value:
        router = SmartAIRouter(state_dir=Path(cfg.data_root) / "_shared_state")

    pass_stage = str(getattr(args, "pass_stage", "") or "").strip()
    lock_pass = str(getattr(args, "lock_pass", "") or "").strip()
    target_runtime = getattr(args, "target_runtime", None)
    eff_target_sec = float(target_runtime if target_runtime is not None else args.target_sec)

    if pass_stage or lock_pass:
        ep_num = int(args.episode or 1)
        ep_d = episode_dir(cfg, ep_num)
        vtype = str(getattr(args, "video_type", "") or cfg.genre_id or "").strip()
        force_flag = bool(getattr(args, "force", False))
        plan: EpisodePlan | None = None

        if pass_stage in {"1", "all"}:
            if args.novel and Path(args.novel).is_file():
                src_text = Path(args.novel).read_text(encoding="utf-8")
            else:
                src_text = (args.idea or cfg.title or cfg.project_slug).strip()
            plan = story_engine.run_pass1_beat_sheet(
                cfg,
                bible,
                memory,
                src_text,
                episode_num=ep_num,
                target_runtime_sec=eff_target_sec,
                video_type=vtype,
                router=router,
                force=force_flag,
            )
            if pass_stage == "all":
                plan = story_engine.lock_workflow_stage(plan, "pass1_locked", ep_dir_path=ep_d)

        if pass_stage in {"23", "all"}:
            if plan is None:
                plan = story_engine.load_workflow_plan(ep_d)
            plan = story_engine.run_pass2_3_staging_and_dialogue(
                cfg,
                bible,
                memory,
                plan,
                router=router,
                force=force_flag,
            )
            if pass_stage == "all":
                plan = story_engine.lock_workflow_stage(plan, "pass2_3_locked", ep_dir_path=ep_d)

        if pass_stage in {"4", "all"}:
            if plan is None:
                plan = story_engine.load_workflow_plan(ep_d)
            try:
                preset_obj = presets.resolve_project_preset(cfg.genre_id, cfg)
            except KeyError:
                preset_obj = None
            plan = ShotDirector().run_pass4_segmentation(
                plan,
                bible=bible,
                preset=preset_obj,
                memory=memory,
                dialogue_prompt_mode=cfg.dialogue_prompt_mode,
                force=force_flag,
                lock=(pass_stage == "all"),
            )
            story_engine.save_workflow_plan(ep_d, plan)

        if lock_pass:
            lock_map = {
                "1": "pass1_locked",
                "23": "pass2_3_locked",
                "4": "pass4_locked",
            }
            if plan is None:
                plan = story_engine.load_workflow_plan(ep_d)
            plan = story_engine.lock_workflow_stage(plan, lock_map[lock_pass], ep_dir_path=ep_d)

        assert plan is not None
        if getattr(args, "validate_continuity", False) or getattr(args, "strict_continuity", False):
            eff_zero_narr = bool(getattr(args, "zero_narrator", False) or getattr(cfg, "zero_narrator_mode", False))
            findings = _run_continuity_audit(
                [plan],
                bible,
                memory,
                strict=bool(getattr(args, "strict_continuity", False)),
                zero_narrator=eff_zero_narr,
            )
            if findings and getattr(args, "strict_continuity", False):
                return 1
        shot_cnt = sum(len(s.shots) for s in plan.scenes)
        est_dur = sum(s.target_duration_sec for s in plan.scenes)
        sb_path = ep_d / "storyboard.json"
        print(
            f"Workflow Ep {plan.episode_num:03d}: stage={plan.workflow_stage} | "
            f"{len(plan.scenes)} scenes ({shot_cnt} shots) | target ~{est_dur:.1f}s -> {sb_path}"
        )
        return 0

    if args.storyboard:
        bible, plans, memory = story_engine.import_storyboard_json(
            cfg,
            bible,
            memory,
            args.storyboard,
            episode_num_override=args.episode,
        )
    elif args.novel:
        bible, plans, memory = story_engine.plan_episodes_from_novel(
            cfg,
            bible,
            memory,
            args.novel,
            max_episodes=args.episodes,
            scenes_per_episode=args.scenes,
            target_episode_sec=eff_target_sec,
            router=router,
        )
    else:
        idea_text = (args.idea or cfg.title or cfg.project_slug).strip()
        bible, plans, memory = story_engine.plan_episodes_from_idea(
            cfg,
            bible,
            memory,
            idea_text,
            num_episodes=args.episodes,
            scenes_per_episode=args.scenes,
            target_episode_sec=eff_target_sec,
            router=router,
        )

    v3_flag = getattr(args, "v3_shots", None)
    use_v3_shots = bool(v3_flag) if v3_flag is not None else bool(cfg.require_generative_motion)
    if use_v3_shots:
        director = ShotDirector()
        try:
            preset_obj = presets.resolve_project_preset(cfg.genre_id, cfg)
        except KeyError:
            preset_obj = None
        for ep in plans:
            director.direct_episode(
                ep,
                [float(sc.target_duration_sec or 4.5) for sc in ep.scenes],
                bible=bible,
                preset=preset_obj,
                dialogue_prompt_mode=cfg.dialogue_prompt_mode,
            )
            story_engine.save_storyboard(ep, episode_dir(cfg, ep.episode_num) / "storyboard.json")

    print(f"Planned {len(plans)} episode(s) for '{cfg.project_slug}':")
    for ep in plans:
        est_dur = sum(s.target_duration_sec for s in ep.scenes)
        shot_cnt = sum(len(s.shots) for s in ep.scenes)
        tiers = {
            t: sum(1 for s in ep.scenes if s.scene_tier == t)
            for t in ("TIER_S", "TIER_A", "TIER_B")
        }
        sb_path = episode_dir(cfg, ep.episode_num) / "storyboard.json"
        print(
            f"  Ep {ep.episode_num:03d}: {ep.title} | {len(ep.scenes)} scenes ({shot_cnt} shots) "
            f"(S={tiers['TIER_S']}, A={tiers['TIER_A']}, B={tiers['TIER_B']}) "
            f"| target ~{est_dur:.1f}s -> {sb_path}"
        )
    if getattr(args, "validate_continuity", False) or getattr(args, "strict_continuity", False):
        eff_zero_narr = bool(getattr(args, "zero_narrator", False) or getattr(cfg, "zero_narrator_mode", False))
        findings = _run_continuity_audit(
            plans,
            bible,
            memory,
            strict=bool(getattr(args, "strict_continuity", False)),
            zero_narrator=eff_zero_narr,
        )
        if findings and getattr(args, "strict_continuity", False):
            return 1
    return 0


def _cmd_export_flow_pack(args: argparse.Namespace) -> int:
    cfg, bible, _memory = _load_project_bundle(args.slug, args.data_root)
    sb_path = episode_dir(cfg, args.episode) / "storyboard.json"
    if not sb_path.is_file():
        raise FileNotFoundError(
            f"Storyboard not found for episode {args.episode}: {sb_path}. Run `plan-episode` first."
        )
    plan = story_engine.load_storyboard(sb_path)
    fmt = str(getattr(args, "format", "standard") or "standard").strip().lower()
    pack_dir = quota_bridge.export_google_flow_pack(
        cfg,
        bible,
        plan,
        include_all_tiers=bool(args.all_tiers),
        export_format=fmt,
    )
    print(f"Exported Google_Flow_Pack ({fmt}) -> {pack_dir}")
    print(f"Drop external clips into: {episode_dir(cfg, args.episode) / 'inbox_clips'}")
    return 0


def _print_progress(msg: str, frac: float) -> None:
    pct = int(round(max(0.0, min(1.0, frac)) * 100.0))
    print(f"[{pct:3d}%] {msg}")


def _reroll_kwargs(args: argparse.Namespace) -> dict[str, Any]:
    reroll_scenes = [
        str(s).strip()
        for s in (getattr(args, "reroll_scene", None) or [])
        if str(s).strip()
    ]
    if not reroll_scenes:
        return {}
    try:
        sig = inspect.signature(render_pipeline.render_episode)
        params = sig.parameters
        accepts_kw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values()
        )
        if accepts_kw or "reroll_scenes" in params:
            return {"reroll_scenes": reroll_scenes}
    except (ValueError, TypeError):
        pass
    print(
        "Warning: render_pipeline.render_episode does not accept reroll_scenes; "
        f"ignoring --reroll-scene={reroll_scenes}"
    )
    return {}


def _v3_render_kwargs(args: argparse.Namespace) -> dict[str, Any]:
    extra: dict[str, Any] = {}
    if getattr(args, "legacy_depth3d", False):
        req_gen: bool | None = False
    elif getattr(args, "require_generative_motion", False):
        req_gen = True
    else:
        req_gen = None
    flow_port = int(getattr(args, "flow_port", 5695) or 5695)
    max_shots = getattr(args, "max_shots", None)
    try:
        sig = inspect.signature(render_pipeline.render_episode)
        params = sig.parameters
        accepts_kw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values()
        )
        if accepts_kw or "require_generative_motion" in params:
            if req_gen is not None:
                extra["require_generative_motion"] = req_gen
        if accepts_kw or "bridge_port" in params:
            extra["bridge_port"] = flow_port
        if max_shots is not None and (accepts_kw or "max_shots" in params):
            extra["max_shots"] = int(max_shots)
        if getattr(args, "pause_at_keyframes", False) and (accepts_kw or "pause_at_keyframes" in params):
            extra["pause_at_keyframes"] = True
    except (ValueError, TypeError):
        pass
    return extra


def _cmd_render_episode(args: argparse.Namespace) -> int:
    cfg, bible, _memory = _load_project_bundle(args.slug, args.data_root)
    sb_path = episode_dir(cfg, args.episode) / "storyboard.json"
    if not sb_path.is_file():
        raise FileNotFoundError(
            f"Storyboard not found for episode {args.episode}: {sb_path}. Run `plan-episode` first."
        )
    plan = story_engine.load_storyboard(sb_path)

    if args.no_burn_subs:
        cfg.burn_subtitles = False
    if args.bgm:
        cfg.bgm_override_path = str(args.bgm)
    if args.subtitle_style:
        cfg.subtitle_style = args.subtitle_style
    if args.use_godot:
        cfg.use_godot_3d = True
    if getattr(args, "legacy_depth3d", False):
        cfg.require_generative_motion = False
    elif getattr(args, "require_generative_motion", False):
        cfg.require_generative_motion = True
    if getattr(args, "flow_model", ""):
        cfg.flow_model_mode = str(args.flow_model)
    if getattr(args, "flow_pool_policy", ""):
        cfg.flow_pool_policy = str(args.flow_pool_policy)
    if getattr(args, "allow_watermarked_free", False):
        cfg.allow_watermarked_free = True
    if getattr(args, "dialogue_mode", ""):
        cfg.dialogue_prompt_mode = str(args.dialogue_mode)
    if getattr(args, "voice_region", ""):
        cfg.default_voice_region = str(args.voice_region)
    if getattr(args, "no_preserve_raw_flow_audio", False):
        cfg.preserve_raw_flow_audio = False
    if getattr(args, "resolution", ""):
        cfg.resolution_profile = str(args.resolution)
    if getattr(args, "offline_4gb", False):
        cfg.enable_offline_4gb_fallback = True
    if getattr(args, "pause_at_keyframes", False):
        cfg.pause_at_keyframes = True
    if getattr(args, "zero_narrator", False):
        cfg.zero_narrator_mode = True
    if getattr(args, "audio_lipsync_strategy", ""):
        cfg.audio_lipsync_strategy = str(args.audio_lipsync_strategy)
    if getattr(args, "identity_qa", None) is not None:
        cfg.enable_identity_qa_gate = bool(args.identity_qa)
    if getattr(args, "multi_angle_grid", None) is not None:
        cfg.enable_multi_angle_grid = bool(args.multi_angle_grid)

    if getattr(args, "validate_continuity", False):
        _run_continuity_audit(
            [plan],
            bible,
            _memory,
            strict=False,
            zero_narrator=bool(getattr(cfg, "zero_narrator_mode", False)),
        )

    started_local_bridge = False
    started_cdp_drivers: list[Any] = []
    active_bridge: Any = flow_studio_bridge.get_active_flow_bridge()
    flow_port = int(getattr(args, "flow_port", 5695) or 5695)
    ext_health = _probe_flow_bridge_health(flow_port) if active_bridge is None else None
    if cfg.require_generative_motion and active_bridge is None:
        if ext_health is not None and (ext_health.get("healthy_slots") or []):
            active_bridge = flow_studio_bridge.RemoteFlowBridgeClient(
                port=flow_port,
                data_root=cfg.data_root,
            )
        elif ext_health is None and flow_browser_launcher.list_slots(cfg.data_root):
            try:
                active_bridge = flow_studio_bridge.get_flow_bridge(
                    port=flow_port,
                    data_root=cfg.data_root,
                )
                started_local_bridge = True
                try:
                    if (Path(cfg.data_root) / "FlowBrowserProfiles").is_dir():
                        from making_movie import flow_cdp_driver

                        for s_entry in flow_browser_launcher.list_slots(cfg.data_root):
                            sid_c = str(s_entry.get("slot_id") or "").strip()
                            if not sid_c:
                                continue
                            det = flow_browser_launcher.detect_running_slot_edge(
                                sid_c, data_root=cfg.data_root, scan_processes=False, persist_status=False
                            )
                            if det.get("cdp_open"):
                                drv = flow_cdp_driver.CdpFlowSlotDriver(
                                    active_bridge, slot_id=sid_c, data_root=cfg.data_root
                                ).start()
                                started_cdp_drivers.append(drv)
                except Exception:
                    pass
                t_wait = time.monotonic() + 4.0
                while time.monotonic() < t_wait and not active_bridge.healthy_slots():
                    time.sleep(0.25)
            except OSError:
                active_bridge = None

    try:
        v3_kw = _v3_render_kwargs(args)
        if active_bridge is not None:
            v3_kw["flow_bridge"] = active_bridge
        res = render_pipeline.render_episode(
            cfg,
            bible,
            plan,
            allow_network_tts=not bool(args.offline_tts),
            progress_cb=_print_progress,
            **(_reroll_kwargs(args)),
            **v3_kw,
        )
    finally:
        for drv in started_cdp_drivers:
            try:
                drv.stop()
            except Exception:
                pass
        if started_local_bridge:
            flow_studio_bridge.stop_flow_bridge()
    print(f"Rendered Episode {args.episode:03d}: {res.output_mp4}")
    print(
        f"  Encoder: {res.encoder_used} | Duration: {res.duration_sec:.2f}s | "
        f"Size: {res.size_bytes / (1024 * 1024):.2f} MiB"
    )
    print(f"  Scene Sources: {res.scene_sources}")
    print(f"  Subtitles: SRT={res.srt_path} | ASS={res.ass_path}")
    if getattr(res, "raw_flow_audio_path", ""):
        print(f"  Raw Flow Audio: {res.raw_flow_audio_path}")
    if getattr(res, "audio_artifacts", None):
        print(f"  Audio Stems: {res.audio_artifacts}")
    print(f"  QA Frames: {', '.join(res.qa_frames)}")
    if res.warnings:
        print(f"  Warnings ({len(res.warnings)}):")
        for w in res.warnings[:8]:
            print(f"    - {w}")
    if getattr(args, "validate_continuity", False):
        mem_file = project_dir(cfg) / "story_memory.json"
        mem_now = StoryMemory.from_dict(read_json(mem_file)) if mem_file.is_file() else _memory
        sc_cnt = len(getattr(mem_now, "scene_states", None) or {})
        vs_cnt = len(getattr(mem_now, "voice_states", None) or {})
        ag_cnt = len(getattr(mem_now, "age_snapshots", None) or {})
        print(
            f"  Persisted Continuity State: scene_states={sc_cnt}, "
            f"voice_states={vs_cnt}, age_snapshots={ag_cnt}"
        )
    if res.encoder_used != "paused_at_keyframes" and Path(res.output_mp4).suffix.lower() in {".mp4", ".mov", ".mkv"}:
        print(_format_ffprobe_summary(Path(res.output_mp4)))
    return 0


def _cmd_stitch_marathon(args: argparse.Namespace) -> int:
    cfg, _bible, _memory = _load_project_bundle(args.slug, args.data_root)
    ep_nums = [int(n) for n in args.episodes]
    ep_mp4s: list[Path] = []
    for num in ep_nums:
        p = episode_dir(cfg, num) / f"Episode_{num:03d}.mp4"
        if not p.is_file():
            raise FileNotFoundError(f"Rendered episode MP4 missing: {p}")
        ep_mp4s.append(p)

    if args.out:
        out_path = Path(args.out)
    else:
        ep_tag = "_".join(f"{n:02d}" for n in ep_nums)
        out_path = project_dir(cfg) / "marathon" / f"Marathon_Full_Ep{ep_tag}.mp4"

    res = render_pipeline.stitch_marathon(
        ep_mp4s,
        out_path,
        threads=cfg.threads,
        min_free_gib=cfg.min_free_gib,
    )
    print(f"Stitched Marathon -> {res.output_mp4}")
    print(f"  Encoder: {res.encoder_used} | Sources: {res.scene_sources}")
    print(f"  QA Frames: {', '.join(res.qa_frames)}")
    if res.encoder_used != "paused_at_keyframes" and Path(res.output_mp4).suffix.lower() in {".mp4", ".mov", ".mkv"}:
        print(_format_ffprobe_summary(Path(res.output_mp4)))
    return 0


def _cmd_demo_pilot(args: argparse.Namespace) -> int:
    slug = args.slug or "pilot_huyenhuyen"
    data_root = str(args.data_root or DEFAULT_DATA_ROOT)
    scenes = max(2, int(args.scenes))
    allow_net_tts = not bool(args.offline_tts)

    target_sec = float(args.target_sec) if args.target_sec is not None else float(scenes * 12.0)

    print("=== MakingMovie Studio V2: 0-Quota 2-Episode Fantasy Pilot ===")
    print(f"Project: {slug} | Data Root: {data_root} | Scenes/Ep: {scenes} | Quota Mode: zero_quota")

    cfg = ProjectConfig(
        project_slug=slug,
        title="Thanh Vân Thiên Kiếp — Huyền Huyễn Pilot",
        genre_id="xianxia_3d_cg",
        data_root=data_root,
        quota_mode=QuotaMode.ZERO_QUOTA.value,
        resolution_profile=ResolutionProfile.P720_30.value,
        subtitle_style=SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
        burn_subtitles=True,
        threads=4,
        min_free_gib=float(args.min_free_gib),
        require_generative_motion=False,
    )
    cfg, bible, memory = story_engine.init_project(
        cfg,
        title=cfg.title,
        idea_seed="Thiên Kiếp Thanh Vân Sơn và Huyết Chiến Vạn Kiếm Trận",
    )

    bible, plans, memory = story_engine.plan_episodes_from_idea(
        cfg,
        bible,
        memory,
        "Thiên Kiếp Thanh Vân Sơn — Lâm Hạo và Tô Linh Nhi bảo vệ Linh Thụ trước Ma Tôn Huyết Ảnh",
        num_episodes=2,
        scenes_per_episode=scenes,
        target_episode_sec=target_sec,
        router=None,  # Strictly 0-Quota: never touch SmartAIRouter
    )

    portraits = story_engine.ensure_character_portraits(cfg, bible)
    portrait_summary = ", ".join(f"{cid}={Path(p).name}" for cid, p in portraits.items())
    print(f"[Portraits] Ensured {len(portraits)} 3D CG character portrait(s): {portrait_summary}")

    rendered_mp4s: list[Path] = []
    for ep in plans:
        pack_dir = quota_bridge.export_google_flow_pack(cfg, bible, ep, include_all_tiers=False)
        ing_dir = pack_dir / "ingredients"
        ing_count = len(list(ing_dir.glob("*.png"))) if ing_dir.is_dir() else 0
        print(
            f"[Ep {ep.episode_num:03d}] Exported Google_Flow_Pack -> {pack_dir} "
            f"(ingredients={ing_count}, sheet=character_sheet.png)"
        )

        res = render_pipeline.render_episode(
            cfg,
            bible,
            ep,
            allow_network_tts=allow_net_tts,
            progress_cb=lambda msg, frac, _ep=ep.episode_num: _print_progress(
                f"Ep{_ep:02d} {msg}", frac
            ),
        )
        rendered_mp4s.append(Path(res.output_mp4))
        print(
            f"[Ep {ep.episode_num:03d}] Rendered {res.output_mp4} "
            f"({res.duration_sec:.2f}s, {res.encoder_used}, "
            f"size={res.size_bytes / (1024 * 1024):.2f} MiB, sources={res.scene_sources})"
        )
        print(f"  Subtitles: SRT={res.srt_path} | ASS={res.ass_path}")
        print(f"  QA Frames: {', '.join(res.qa_frames)}")
        if res.warnings:
            print(f"  Warnings ({len(res.warnings)}): {res.warnings[:3]}")

    marathon_out = project_dir(cfg) / "marathon" / "Marathon_Full_Ep01_02.mp4"
    m_res = render_pipeline.stitch_marathon(
        rendered_mp4s,
        marathon_out,
        threads=cfg.threads,
        min_free_gib=cfg.min_free_gib,
    )
    print(f"[Marathon] Stitched -> {m_res.output_mp4}")
    print(f"  Mode: {m_res.encoder_used} | Info: {m_res.scene_sources}")
    print(f"  QA Frames: {', '.join(m_res.qa_frames)}")
    print(_format_ffprobe_summary(Path(m_res.output_mp4)))
    return 0


def _probe_flow_bridge_health(port: int) -> dict[str, Any] | None:
    url = f"http://127.0.0.1:{int(port)}/api/flow/health"
    try:
        with urllib.request.urlopen(url, timeout=0.6) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            data = json.loads(raw) if raw else {}
            return data if isinstance(data, dict) else None
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        return None


def _cmd_flow_slots(args: argparse.Namespace) -> int:
    data_root = str(args.data_root or DEFAULT_DATA_ROOT)
    port = int(getattr(args, "port", 5695) or 5695)

    if getattr(args, "create", False):
        created = flow_browser_launcher.create_slot(
            browser_id=str(getattr(args, "browser", "auto") or "auto"),
            data_root=data_root,
        )
        if not getattr(args, "json", False):
            print(f"Created Flow slot: {created['slot_id']} -> {created['profile_dir']}")

    slots = flow_browser_launcher.list_slots(data_root=data_root)
    health = _probe_flow_bridge_health(port)
    want_inspect = bool(getattr(args, "inspect_dom", False))
    harvest_out = str(getattr(args, "harvest_out", "") or "").strip()

    dom_meta: dict[str, Any] | None = None
    harvested_path: str = ""
    if want_inspect or harvest_out:
        started_temp = False
        temp_bridge: flow_studio_bridge.FlowStudioBridge | None = None
        if health is None:
            try:
                temp_bridge = flow_studio_bridge.get_flow_bridge(port=port, data_root=data_root)
                started_temp = True
                t_w = time.monotonic() + 8.0
                while time.monotonic() < t_w and not temp_bridge.healthy_slots():
                    time.sleep(0.25)
                health = temp_bridge.get_health_snapshot()
            except OSError:
                temp_bridge = None
        try:
            if want_inspect:
                if temp_bridge is not None:
                    dom_meta = flow_studio_bridge.inspect_flow_slot_dom(
                        timeout_sec=20.0,
                        bridge=temp_bridge,
                        port=port,
                        data_root=data_root,
                    )
                else:
                    rem = flow_studio_bridge.submit_remote_bridge_job(
                        {"job_type": "inspect_dom", "prompt": "", "timeout_sec": 20.0},
                        port=port,
                        data_root=data_root,
                        timeout_sec=20.0,
                    )
                    if isinstance(rem, dict) and isinstance(rem.get("meta"), dict):
                        dom_meta = rem["meta"]
            if harvest_out:
                out_p = Path(harvest_out).resolve()
                if temp_bridge is not None:
                    got = flow_studio_bridge.harvest_latest_flow_video(
                        out_p,
                        timeout_sec=30.0,
                        bridge=temp_bridge,
                        port=port,
                        data_root=data_root,
                    )
                    if got is not None:
                        harvested_path = str(got)
                else:
                    rem_h = flow_studio_bridge.submit_remote_bridge_job(
                        {
                            "job_type": "harvest_latest",
                            "prompt": "",
                            "out_path": str(out_p),
                            "timeout_sec": 30.0,
                        },
                        port=port,
                        data_root=data_root,
                        timeout_sec=30.0,
                    )
                    if isinstance(rem_h, dict) and rem_h.get("ok") and out_p.is_file():
                        harvested_path = str(out_p)
        finally:
            if started_temp:
                flow_studio_bridge.stop_flow_bridge()

    if getattr(args, "json", False):
        live_edges = [
            flow_browser_launcher.detect_running_slot_edge(
                sl["slot_id"],
                data_root=data_root,
                bridge_health=health,
                scan_processes=want_inspect,
                persist_status=False,
            )
            for sl in slots
        ]
        payload_out: dict[str, Any] = {
            "port": port,
            "bridge_online": health is not None,
            "bridge": health,
            "slots": slots,
            "live_edge_windows": live_edges,
        }
        if want_inspect:
            payload_out["dom_meta"] = dom_meta
        if harvest_out:
            payload_out["harvested_path"] = harvested_path
        print(json.dumps(payload_out, ensure_ascii=False, indent=2))
        return 0

    print(f"=== Flow Browser Slots ({flow_browser_launcher.profiles_root(data_root)}) ===")
    if health is not None:
        print(
            f"Bridge 127.0.0.1:{port} -> ONLINE | state={health.get('state')} | "
            f"active={health.get('active_slots')} | healthy={health.get('healthy_slots')}"
        )
    else:
        print(f"Bridge 127.0.0.1:{port} -> OFFLINE")

    if not slots:
        print("No registered slots yet. Run `cli.py flow-slots --create` or `cli.py launch-flow-slot --slot slot_1`.")
        return 0

    for sl in slots:
        live = flow_browser_launcher.detect_running_slot_edge(
            sl["slot_id"],
            data_root=data_root,
            bridge_health=health,
            scan_processes=want_inspect,
            persist_status=False,
        )
        print(
            f"  - {sl['slot_id']:8s} | browser={sl.get('browser_id', 'auto'):8s} "
            f"| pid={live.get('primary_pid', 0):6d} | cdp={live.get('debug_port', 0)}({'OPEN' if live.get('cdp_open') else 'closed'}) "
            f"| addon={'ONLINE' if live.get('addon_online') else 'offline'} "
            f"| jobs_ok={int(sl.get('jobs_ok', 0)):3d} "
            f"| tab={live.get('active_tab_url') or '-'}"
        )
    if want_inspect:
        print(f"DOM Inspect: {json.dumps(dom_meta, ensure_ascii=False, indent=2)}")
    if harvest_out:
        print(f"Harvest Latest Video: {harvested_path or 'NOT_FOUND'}")
    return 0


def _copy_text_to_clipboard(text: str) -> bool:
    if not text:
        return False
    if sys.platform == "win32":
        try:
            proc = subprocess.run(
                ["clip"],
                input=text,
                text=True,
                encoding="utf-8",
                capture_output=True,
                timeout=3,
            )
            return proc.returncode == 0
        except Exception:
            return False
    return False


def _cmd_launch_flow_slot(args: argparse.Namespace) -> int:
    data_root = str(args.data_root or DEFAULT_DATA_ROOT)
    slot_id = str(args.slot or "slot_1").strip() or "slot_1"
    port = int(getattr(args, "port", 5695) or 5695)
    browser = str(getattr(args, "browser", "auto") or "auto")
    custom_exe = str(getattr(args, "custom_exe", "") or "")

    if getattr(args, "create", False):
        flow_browser_launcher.create_slot(slot_id, browser_id=browser, data_root=data_root)

    token = secrets_store.ensure_flow_bridge_token(data_root)
    flow_browser_launcher.sync_addon_local_bridge_config(token, port)
    copied = _copy_text_to_clipboard(token) if getattr(args, "copy_token", False) else False

    res = flow_browser_launcher.launch_flow_slot(
        slot_id=slot_id,
        browser_choice=browser,
        custom_exe=custom_exe,
        bridge_port=port,
        data_root=data_root,
    )
    if not res.get("ok"):
        print(f"Launch failed for {slot_id}: {res.get('error', 'unknown error')}", file=sys.stderr)
        return 1

    b_info = res.get("browser") or {}
    print(f"Launched Flow slot '{res['slot_id']}' (pid={res.get('pid')})")
    print(
        f"  Browser : {b_info.get('label', b_info.get('id'))} | "
        f"Auto-load Addon: {res.get('auto_loaded_addon')}"
    )
    print(f"  Profile : {res.get('profile_dir')}")
    print(f"  URL     : {res.get('url')}")
    print(
        f"  Bridge Token: {secrets_store.mask_secret(token)} "
        f"({'copied to clipboard' if copied else 'saved in _secrets.json'})"
    )
    return 0


def _cmd_render_sample_30s(args: argparse.Namespace) -> int:
    data_root = str(args.data_root or DEFAULT_DATA_ROOT)
    port = int(getattr(args, "port", 5695) or 5695)
    use_mock = bool(getattr(args, "mock_worker", False))
    started_local_bridge = False
    active_bridge = flow_studio_bridge.get_active_flow_bridge()
    if (
        not use_mock
        and active_bridge is None
        and _probe_flow_bridge_health(port) is None
        and flow_browser_launcher.list_slots(data_root)
    ):
        try:
            active_bridge = flow_studio_bridge.get_flow_bridge(port=port, data_root=data_root)
            started_local_bridge = True
            t_wait = time.monotonic() + 4.0
            while time.monotonic() < t_wait and not active_bridge.healthy_slots():
                time.sleep(0.25)
        except OSError:
            active_bridge = None

    try:
        res = render_pipeline.render_sample_30s(
            args.out,
            data_root=data_root,
            genre_id=str(args.genre or "xianxia_3d_cg"),
            resolution_profile=str(args.resolution or ResolutionProfile.P720_30.value),
            allow_network_tts=not bool(getattr(args, "offline_tts", False)),
            use_mock_worker=use_mock,
            flow_bridge=active_bridge,
            bridge_port=port,
            min_free_gib=float(getattr(args, "min_free_gib", 0.5)),
            progress_cb=_print_progress,
        )
    finally:
        if started_local_bridge:
            flow_studio_bridge.stop_flow_bridge()
    print(f"Rendered Gate 0 30s Sample -> {res.output_mp4}")
    print(
        f"  Encoder: {res.encoder_used} | Duration: {res.duration_sec:.2f}s | "
        f"Size: {res.size_bytes / (1024 * 1024):.2f} MiB | Sources: {res.scene_sources}"
    )
    if res.encoder_used != "paused_at_keyframes" and Path(res.output_mp4).suffix.lower() in {".mp4", ".mov", ".mkv"}:
        print(_format_ffprobe_summary(Path(res.output_mp4)))
    return 0


def _cmd_flow_accounts(args: argparse.Namespace) -> int:
    data_root = str(args.data_root or DEFAULT_DATA_ROOT)
    ledger = FlowAccountLedger(data_root=data_root)
    ledger.refresh_due_resets()
    want_json = bool(getattr(args, "json", False))

    if getattr(args, "add", False):
        slot_id = str(getattr(args, "slot", "") or "slot_1").strip() or "slot_1"
        auth_idx = int(getattr(args, "u", 0) or 0)
        tier = str(getattr(args, "tier", FlowAccountTier.FREE.value) or FlowAccountTier.FREE.value)
        credits = getattr(args, "credits", None)
        reset_period = str(getattr(args, "reset_period", "") or "").strip() or None
        label = str(getattr(args, "label", "") or "")
        rec = ledger.register_account(
            slot_id,
            auth_idx,
            label=label,
            tier=tier,
            remaining_credits=credits,
            reset_period=reset_period,
        )
        if want_json:
            print(json.dumps(rec.to_dict(), ensure_ascii=False, indent=2))
        else:
            print(
                f"Saved Flow account {rec.account_id}: tier={rec.tier}, "
                f"credits={rec.remaining_credits}/{rec.credit_ceiling}, "
                f"reset={rec.reset_period}@{rec.reset_at_iso}, watermark_forced={rec.watermark_forced}"
            )
            if rec.watermark_forced:
                print(f"  {flow_account_ledger.VISIBLE_WATERMARK_WARNING}")
        return 0

    if getattr(args, "update_credits", False):
        slot_id = str(getattr(args, "slot", "") or "slot_1").strip() or "slot_1"
        auth_idx = int(getattr(args, "u", 0) or 0)
        account_id = str(getattr(args, "account", "") or f"{slot_id}:u{auth_idx}").strip()
        credits = getattr(args, "credits", None)
        if credits is None:
            print("Error: --credits is required with --update-credits", file=sys.stderr)
            return 2
        try:
            rec = ledger.update_account(account_id, remaining_credits=int(credits))
        except KeyError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        if want_json:
            print(json.dumps(rec.to_dict(), ensure_ascii=False, indent=2))
        else:
            print(f"Updated {rec.account_id}: remaining_credits={rec.remaining_credits}")
        return 0

    if getattr(args, "reset", False):
        account_id = str(getattr(args, "account", "") or "").strip()
        if not account_id and getattr(args, "slot", ""):
            account_id = f"{str(args.slot).strip()}:u{int(getattr(args, 'u', 0) or 0)}"
        if account_id:
            existing = ledger.get_account(account_id)
            if existing is None:
                print(f"Error: Unknown Flow account_id: {account_id}", file=sys.stderr)
                return 2
            rec = ledger.update_account(
                account_id,
                remaining_credits=existing.credit_ceiling,
                cooldown_until=0.0,
                last_error="",
            )
            if want_json:
                print(json.dumps(rec.to_dict(), ensure_ascii=False, indent=2))
            else:
                print(f"Reset {rec.account_id}: credits={rec.remaining_credits}/{rec.credit_ceiling}")
            return 0
        reset_list = ledger.refresh_due_resets()
        if want_json:
            print(json.dumps([a.to_dict() for a in reset_list], ensure_ascii=False, indent=2))
        else:
            print(f"Refreshed due resets: {len(reset_list)} account(s) replenished.")
        return 0

    if getattr(args, "plan_batches", False):
        slug = str(getattr(args, "slug", "") or "").strip()
        if not slug:
            print("Error: --slug is required with --plan-batches", file=sys.stderr)
            return 2
        ep_num = int(getattr(args, "episode", 1) or 1)
        cfg, bible, _mem = _load_project_bundle(slug, data_root)
        sb_path = episode_dir(cfg, ep_num) / "storyboard.json"
        if not sb_path.is_file():
            raise FileNotFoundError(
                f"Storyboard not found for episode {ep_num}: {sb_path}. Run `plan-episode` first."
            )
        plan = story_engine.load_storyboard(sb_path)
        all_shots: list[ShotSpec] = []
        director = ShotDirector()
        for sc in plan.scenes:
            if sc.shots:
                all_shots.extend(sc.shots)
            else:
                all_shots.extend(
                    director.split_scene_into_shots(
                        sc,
                        float(sc.measured_audio_sec or sc.target_duration_sec or 4.5),
                        bible=bible,
                        dialogue_prompt_mode=cfg.dialogue_prompt_mode,
                    )
                )
        policy = str(
            getattr(args, "policy", "") or cfg.flow_pool_policy or FlowPoolPolicy.ULTRA_PRIORITY.value
        ).strip()
        model_mode = str(
            getattr(args, "model", "") or cfg.flow_model_mode or "omni_flash"
        ).strip()
        allow_wm = bool(getattr(args, "allow_watermarked_free", False) or cfg.allow_watermarked_free)
        report = BatchShotPlanner.split_shots_into_batches(
            all_shots,
            ledger,
            policy=policy,
            model_mode=model_mode,
            allow_watermarked_free=allow_wm,
        )
        if want_json:
            print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
        else:
            print(
                f"=== Flow Batch Plan: {slug} Ep {ep_num:03d} "
                f"(policy={report.policy}, model={report.model_mode}, total_est_credits={report.total_estimated_credits}) ==="
            )
            for b in report.batches:
                wm_tag = " [WATERMARK]" if b.watermark_forced else " [CLEAN]"
                print(
                    f"  Batch {b.batch_index}: {b.account_id} (slot={b.slot_id}, /u/{b.authuser_index}, tier={b.tier}{wm_tag}) "
                    f"-> {len(b.shot_ids)} shot(s) {b.shot_ids} | est_credits={b.estimated_credits}"
                )
            if report.unassigned_shots:
                print(f"  Unassigned shots ({len(report.unassigned_shots)}): {report.unassigned_shots}")
            for w in report.warnings:
                print(f"  WARNING: {w}")
        return 0

    # Default / --list
    slot_filter = str(getattr(args, "slot", "") or "").strip() or None
    accounts = ledger.list_accounts(slot_id=slot_filter)
    if want_json:
        print(json.dumps([a.to_dict() for a in accounts], ensure_ascii=False, indent=2))
        return 0
    print(f"=== Flow Accounts Ledger ({ledger.path}) ===")
    if not accounts:
        print("No Flow accounts registered. Use `cli.py flow-accounts --add --slot slot_1 --u 0 --tier ultra --credits 25023`.")
        return 0
    for acc in accounts:
        wm = "WM_FORCED" if acc.watermark_forced else "NO_WM"
        print(
            f"  - {acc.account_id:12s} | tier={acc.tier:5s} | credits={acc.remaining_credits:5d}/{acc.credit_ceiling:<5d} "
            f"| min_skip<={acc.min_credit_threshold} | {wm:9s} | reset={acc.reset_period}@{acc.reset_at_iso} | {acc.label}"
        )
    return 0


def _cmd_backup(args: argparse.Namespace) -> int:
    repo_root = Path(str(getattr(args, "repo_root", "") or Path(__file__).resolve().parent)).resolve()
    want_json = bool(getattr(args, "json", False))

    want_create = bool(getattr(args, "create", False))
    want_list = bool(getattr(args, "list", False))
    verify_target = str(getattr(args, "verify", "") or "").strip()
    restore_target = str(getattr(args, "restore", "") or "").strip()

    if not (want_create or want_list or verify_target or restore_target):
        p_help = getattr(args, "_backup_parser", None)
        if p_help is not None:
            p_help.print_help()
        else:
            print("Specify one of --create, --list, --verify <snapshot>, or --restore <snapshot> --target <dir>.")
        return 0

    if want_list:
        snaps = backup_manager.list_snapshots(repo_root)
        if want_json:
            print(json.dumps(snaps, ensure_ascii=False, indent=2))
            return 0
        print(f"=== On-Demand Snapshots ({repo_root / 'backups'}) ===")
        if not snaps:
            print("No snapshots found.")
            return 0
        for s in snaps:
            kb = s["total_compressed_bytes"] / 1024.0
            print(
                f"  - {s['snapshot_name']} | files={s['total_files']} | size={kb:.1f} KiB "
                f"| sha256={str(s['archive_sha256'])[:12]}... | created={s['created_at_utc']}"
            )
        return 0

    if verify_target:
        res = backup_manager.verify_snapshot(verify_target, repo_root=repo_root)
        if want_json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            status = "PASS" if res.get("ok") else "FAIL"
            print(
                f"[Backup Verify: {status}] {res.get('snapshot_dir')} | "
                f"files={res.get('verified_files', 0)}/{res.get('expected_files', 0)} | "
                f"sha256={str(res.get('archive_sha256') or '')[:16]}..."
            )
            for err in res.get("errors") or []:
                print(f"  ERROR: {err}", file=sys.stderr)
        return 0 if res.get("ok") else 1

    if restore_target:
        target_dir = str(getattr(args, "target", "") or "").strip()
        if not target_dir:
            print("Error: --target <dir> is required with --restore", file=sys.stderr)
            return 2
        try:
            res = backup_manager.restore_snapshot(
                restore_target,
                target_dir,
                overwrite=bool(getattr(args, "overwrite", False)),
                repo_root=repo_root,
            )
        except (
            backup_manager.SnapshotVerificationError,
            FileNotFoundError,
            FileExistsError,
            OSError,
        ) as exc:
            if want_json:
                print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False, indent=2))
            else:
                print(f"[Backup Restore: FAIL] {exc}", file=sys.stderr)
            return 1
        if want_json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(
                f"[Backup Restore: OK] {res['snapshot_dir']} -> {res['target_dir']} "
                f"({res['restored_files']} file(s) restored)"
            )
        return 0

    # Explicit --create
    try:
        res = backup_manager.create_snapshot(
            repo_root,
            label=str(getattr(args, "label", "manual") or "manual"),
            explicit_user_request=True,
            run_tests=bool(getattr(args, "run_tests", False)),
            min_free_gib=float(getattr(args, "min_free_gib", 0.5)),
        )
    except Exception as exc:
        print(f"[Backup Create: FAIL] {exc}", file=sys.stderr)
        return 1

    if want_json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        kb = res["total_compressed_bytes"] / 1024.0
        print(
            f"[Backup Create: OK] {res['snapshot_dir']} | files={res['total_files']} | "
            f"zip_size={kb:.1f} KiB | sha256={res['archive_sha256'][:16]}..."
        )
    return 0


def _cmd_repair_shot(args: argparse.Namespace) -> int:
    cfg, bible, memory = _load_project_bundle(args.slug, args.data_root)
    if getattr(args, "offline_4gb", False):
        cfg.enable_offline_4gb_fallback = True
    want_json = bool(getattr(args, "json", False))
    flow_port = int(getattr(args, "flow_port", 5695) or 5695)

    started_local_bridge = False
    started_cdp_drivers: list[Any] = []
    active_bridge: Any = flow_studio_bridge.get_active_flow_bridge()
    ext_health = _probe_flow_bridge_health(flow_port) if active_bridge is None else None
    if cfg.require_generative_motion and active_bridge is None:
        if ext_health is not None and (ext_health.get("healthy_slots") or []):
            active_bridge = flow_studio_bridge.RemoteFlowBridgeClient(
                port=flow_port,
                data_root=cfg.data_root,
            )
        elif ext_health is None and flow_browser_launcher.list_slots(cfg.data_root):
            try:
                active_bridge = flow_studio_bridge.get_flow_bridge(
                    port=flow_port,
                    data_root=cfg.data_root,
                )
                started_local_bridge = True
                try:
                    if (Path(cfg.data_root) / "FlowBrowserProfiles").is_dir():
                        from making_movie import flow_cdp_driver

                        for s_entry in flow_browser_launcher.list_slots(cfg.data_root):
                            sid_c = str(s_entry.get("slot_id") or "").strip()
                            if not sid_c:
                                continue
                            det = flow_browser_launcher.detect_running_slot_edge(
                                sid_c, data_root=cfg.data_root, scan_processes=False, persist_status=False
                            )
                            if det.get("cdp_open"):
                                drv = flow_cdp_driver.CdpFlowSlotDriver(
                                    active_bridge, slot_id=sid_c, data_root=cfg.data_root
                                ).start()
                                started_cdp_drivers.append(drv)
                except Exception:
                    pass
                t_wait = time.monotonic() + 4.0
                while time.monotonic() < t_wait and not active_bridge.healthy_slots():
                    time.sleep(0.25)
            except OSError:
                active_bridge = None

    try:
        res = render_pipeline.repair_shot(
            cfg,
            bible,
            int(args.episode),
            args.shot_id,
            memory=memory,
            defect_reason=str(getattr(args, "defect_reason", "") or ""),
            corrective_prompt=str(getattr(args, "corrective_prompt", "") or ""),
            target_duration_sec=getattr(args, "target_sec", None),
            max_hops=int(getattr(args, "max_hops", 1)),
            allow_network_tts=not bool(getattr(args, "offline_tts", False)),
            flow_bridge=active_bridge,
            bridge_port=flow_port,
            progress_cb=(None if want_json else _print_progress),
        )
    finally:
        for drv in started_cdp_drivers:
            try:
                drv.stop()
            except Exception:
                pass
        if started_local_bridge:
            flow_studio_bridge.stop_flow_bridge()

    if want_json:
        print(json.dumps(res.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(f"Repaired Shot '{args.shot_id}' in Episode {args.episode:03d}: {res.output_mp4}")
        print(
            f"  Encoder: {res.encoder_used} | Duration: {res.duration_sec:.2f}s | "
            f"Sources: {res.scene_sources}"
        )
        if res.warnings:
            print(f"  Warnings ({len(res.warnings)}):")
            for w in res.warnings[:8]:
                print(f"    - {w}")
    return 0


def _preparse_lang_and_data_root(argv: list[str] | None = None) -> str:
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--lang", default=None)
    pre.add_argument("--data-root", default=None)
    known, _unknown = pre.parse_known_args(argv)
    if known.lang is not None:
        return i18n.normalize_language(known.lang)
    return i18n.load_ui_language(known.data_root)


def build_parser(lang: str = i18n.DEFAULT_LANGUAGE) -> argparse.ArgumentParser:
    norm_lang = i18n.normalize_language(lang)
    lang_parent = argparse.ArgumentParser(add_help=False)
    lang_parent.add_argument(
        "--lang",
        choices=list(i18n.SUPPORTED_LANGUAGES),
        default=argparse.SUPPRESS,
        help=i18n.t("cli.arg_lang", norm_lang),
    )

    parser = argparse.ArgumentParser(
        prog="makingmovie",
        description=i18n.t("cli.root_desc", norm_lang),
        parents=[lang_parent],
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # 1. analyze-ref
    p_ref = sub.add_parser(
        "analyze-ref",
        parents=[lang_parent],
        help=i18n.t("cli.sub.analyze_ref", norm_lang),
        description=i18n.t("cli.sub.analyze_ref", norm_lang),
    )
    p_ref.add_argument("--video", default="", help=i18n.t("cli.arg.video", norm_lang))
    p_ref.add_argument("--script", default="", help=i18n.t("cli.arg.script", norm_lang))
    p_ref.add_argument("--video-type", default="", help=i18n.t("cli.arg.video_type", norm_lang))
    p_ref.add_argument("--aspect-ratio", choices=["16:9", "9:16"], default="16:9", help=i18n.t("cli.arg.aspect_ratio", norm_lang))
    p_ref.add_argument("--allow-aspect-override", action="store_true", help=i18n.t("cli.arg.allow_aspect_override", norm_lang))
    p_ref.add_argument("--auto-branch", action="store_true", help=i18n.t("cli.arg.auto_branch", norm_lang))
    p_ref.add_argument("--out-json", default="", help=i18n.t("cli.arg.out_json", norm_lang))
    p_ref.add_argument("--save-preset-id", default="", help=i18n.t("cli.arg.save_preset_id", norm_lang))
    p_ref.add_argument("--display-name", default="", help=i18n.t("cli.arg.display_name", norm_lang))
    p_ref.add_argument("--base-genre", default="", help=i18n.t("cli.arg.base_genre", norm_lang))
    p_ref.add_argument("--custom-presets-dir", default="", help=i18n.t("cli.arg.custom_presets_dir", norm_lang))
    p_ref.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_ref.add_argument("--sample-sec", type=float, default=45.0, help=i18n.t("cli.arg.sample_sec", norm_lang))
    p_ref.add_argument("--threshold", type=float, default=0.32, help=i18n.t("cli.arg.threshold", norm_lang))
    p_ref.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_ref.set_defaults(func=_cmd_analyze_ref)

    # 2. init-project
    p_init = sub.add_parser(
        "init-project",
        parents=[lang_parent],
        help=i18n.t("cli.sub.init_project", norm_lang),
        description=i18n.t("cli.sub.init_project", norm_lang),
    )
    p_init.add_argument("--slug", default="", help=i18n.t("cli.arg.slug", norm_lang))
    p_init.add_argument("--title", default="", help=i18n.t("cli.arg.title", norm_lang))
    p_init.add_argument(
        "--genre",
        default="",
        help=i18n.t("cli.arg.genre", norm_lang),
    )
    p_init.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_init.add_argument(
        "--quota-mode",
        choices=[QuotaMode.ZERO_QUOTA.value, QuotaMode.HYBRID_QUOTA.value],
        default=QuotaMode.ZERO_QUOTA.value,
    )
    p_init.add_argument(
        "--resolution",
        choices=[r.value for r in ResolutionProfile],
        default=ResolutionProfile.P720_30.value,
    )
    p_init.add_argument("--subtitle-style", default="", help=i18n.t("cli.arg.subtitle_style", norm_lang))
    p_init.add_argument("--idea", default="", help=i18n.t("cli.arg.idea", norm_lang))
    p_init.add_argument(
        "--legacy-depth3d",
        action="store_true",
        help=i18n.t("cli.arg.legacy_depth3d", norm_lang),
    )
    p_init.add_argument(
        "--flow-model",
        choices=["omni_flash", "veo_fast", "veo_quality"],
        default="omni_flash",
        help=i18n.t("cli.arg.flow_model", norm_lang),
    )
    p_init.add_argument(
        "--voice-region",
        "--region",
        dest="voice_region",
        choices=[r.value for r in VoiceRegion],
        default="",
        help=i18n.t("cli.arg.voice_region", norm_lang),
    )
    p_init.add_argument(
        "--dialogue-mode",
        choices=[m.value for m in DialoguePromptMode],
        default=DialoguePromptMode.CLOSEUP_ONLY.value,
        help=i18n.t("cli.arg.dialogue_mode", norm_lang),
    )
    p_init.add_argument(
        "--flow-pool-policy",
        "--flow-policy",
        dest="flow_pool_policy",
        choices=[p.value for p in FlowPoolPolicy],
        default=FlowPoolPolicy.ULTRA_PRIORITY.value,
        help=i18n.t("cli.arg.flow_pool_policy", norm_lang),
    )
    p_init.add_argument(
        "--allow-watermarked-free",
        action="store_true",
        help=i18n.t("cli.arg.allow_wm_free", norm_lang),
    )
    p_init.add_argument(
        "--no-preserve-raw-flow-audio",
        action="store_true",
        help=i18n.t("cli.arg.no_preserve_raw_audio", norm_lang),
    )
    p_init.add_argument(
        "--list-voices",
        action="store_true",
        help=i18n.t("cli.arg.list_voices", norm_lang),
    )
    p_init.add_argument(
        "--include-npc",
        action="store_true",
        help=i18n.t("cli.arg.include_npc", norm_lang),
    )
    p_init.add_argument(
        "--zero-narrator",
        action="store_true",
        help=i18n.t("cli.arg.zero_narrator", norm_lang),
    )
    p_init.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_init.set_defaults(func=_cmd_init_project)

    # 3. plan-episode
    p_plan = sub.add_parser(
        "plan-episode",
        parents=[lang_parent],
        help=i18n.t("cli.sub.plan_episode", norm_lang),
        description=i18n.t("cli.sub.plan_episode", norm_lang),
    )
    p_plan.add_argument("--slug", default="", help=i18n.t("cli.arg.slug", norm_lang))
    p_plan.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    src_grp = p_plan.add_mutually_exclusive_group()
    src_grp.add_argument("--idea", default="", help=i18n.t("cli.arg.idea", norm_lang))
    src_grp.add_argument("--novel", default="", help=i18n.t("cli.arg.novel", norm_lang))
    src_grp.add_argument("--storyboard", default="", help=i18n.t("cli.arg.storyboard", norm_lang))
    p_plan.add_argument("--episode", type=int, default=None, help=i18n.t("cli.arg.episode_override", norm_lang))
    p_plan.add_argument("--episodes", type=int, default=2, help=i18n.t("cli.arg.episodes_count", norm_lang))
    p_plan.add_argument("--scenes", type=int, default=12, help=i18n.t("cli.arg.scenes_count", norm_lang))
    p_plan.add_argument("--target-sec", type=float, default=150.0, help=i18n.t("cli.arg.target_sec", norm_lang))
    p_plan.add_argument("--video-type", default="", help=i18n.t("cli.arg.video_type", norm_lang))
    p_plan.add_argument("--target-runtime", type=float, default=None, help=i18n.t("cli.arg.target_runtime", norm_lang))
    p_plan.add_argument("--pass", dest="pass_stage", choices=["1", "23", "4", "all"], default="", help=i18n.t("cli.arg.pass_stage", norm_lang))
    p_plan.add_argument("--lock-pass", choices=["1", "23", "4"], default="", help=i18n.t("cli.arg.lock_pass", norm_lang))
    p_plan.add_argument("--force", action="store_true", help=i18n.t("cli.arg.force", norm_lang))
    v3_grp = p_plan.add_mutually_exclusive_group()
    v3_grp.add_argument("--v3-shots", dest="v3_shots", action="store_true", default=None, help=i18n.t("cli.arg.v3_shots", norm_lang))
    v3_grp.add_argument("--no-v3-shots", dest="v3_shots", action="store_false", help=i18n.t("cli.arg.no_v3_shots", norm_lang))
    p_plan.add_argument(
        "--validate-continuity",
        action="store_true",
        help=i18n.t("cli.arg.validate_continuity", norm_lang),
    )
    p_plan.add_argument(
        "--strict-continuity",
        action="store_true",
        help=i18n.t("cli.arg.strict_continuity", norm_lang),
    )
    p_plan.add_argument(
        "--list-voices",
        action="store_true",
        help=i18n.t("cli.arg.list_voices", norm_lang),
    )
    p_plan.add_argument(
        "--include-npc",
        action="store_true",
        help=i18n.t("cli.arg.include_npc", norm_lang),
    )
    p_plan.add_argument(
        "--zero-narrator",
        action="store_true",
        help=i18n.t("cli.arg.zero_narrator", norm_lang),
    )
    p_plan.add_argument(
        "--brief-to-14block",
        default="",
        help=i18n.t("cli.arg.brief_to_14block", norm_lang),
    )
    p_plan.add_argument(
        "--draft-review",
        action="store_true",
        help=i18n.t("cli.arg.draft_review", norm_lang),
    )
    p_plan.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_plan.set_defaults(func=_cmd_plan_episode)

    # 4. export-flow-pack
    p_flow = sub.add_parser(
        "export-flow-pack",
        parents=[lang_parent],
        help=i18n.t("cli.sub.export_flow_pack", norm_lang),
        description=i18n.t("cli.sub.export_flow_pack", norm_lang),
    )
    p_flow.add_argument("--slug", required=True, help=i18n.t("cli.arg.slug", norm_lang))
    p_flow.add_argument("--episode", type=int, required=True, help=i18n.t("cli.arg.episode", norm_lang))
    p_flow.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_flow.add_argument("--all-tiers", action="store_true", help=i18n.t("cli.arg.all_tiers", norm_lang))
    p_flow.add_argument(
        "--format",
        choices=["standard", "happywan15s"],
        default="standard",
        help=i18n.t("cli.arg.export_format", norm_lang),
    )
    p_flow.set_defaults(func=_cmd_export_flow_pack)

    # 5. render-episode
    p_ren = sub.add_parser(
        "render-episode",
        parents=[lang_parent],
        help=i18n.t("cli.sub.render_episode", norm_lang),
        description=i18n.t("cli.sub.render_episode", norm_lang),
    )
    p_ren.add_argument("--slug", required=True, help=i18n.t("cli.arg.slug", norm_lang))
    p_ren.add_argument("--episode", type=int, required=True, help=i18n.t("cli.arg.episode", norm_lang))
    p_ren.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_ren.add_argument("--no-burn-subs", action="store_true", help=i18n.t("cli.arg.no_burn_subs", norm_lang))
    p_ren.add_argument("--offline-tts", action="store_true", help=i18n.t("cli.arg.offline_tts", norm_lang))
    p_ren.add_argument("--bgm", default="", help=i18n.t("cli.arg.bgm", norm_lang))
    p_ren.add_argument(
        "--subtitle-style",
        choices=[s.value for s in SubtitleStyleName],
        default="",
        help=i18n.t("cli.arg.subtitle_style", norm_lang),
    )
    p_ren.add_argument("--use-godot", action="store_true", help=i18n.t("cli.arg.use_godot", norm_lang))
    p_ren.add_argument(
        "--reroll-scene",
        action="append",
        default=[],
        help=i18n.t("cli.arg.reroll_scene", norm_lang),
    )
    p_ren.add_argument(
        "--require-generative-motion",
        action="store_true",
        help=i18n.t("cli.arg.require_gen", norm_lang),
    )
    p_ren.add_argument(
        "--legacy-depth3d",
        action="store_true",
        help=i18n.t("cli.arg.legacy_depth3d", norm_lang),
    )
    p_ren.add_argument(
        "--flow-port",
        type=int,
        default=5695,
        help=i18n.t("cli.arg.flow_port", norm_lang),
    )
    p_ren.add_argument(
        "--flow-model",
        choices=["omni_flash", "veo_fast", "veo_quality"],
        default="",
        help=i18n.t("cli.arg.flow_model", norm_lang),
    )
    p_ren.add_argument(
        "--max-shots",
        type=int,
        default=None,
        help=i18n.t("cli.arg.max_shots", norm_lang),
    )
    p_ren.add_argument(
        "--flow-pool-policy",
        "--flow-policy",
        dest="flow_pool_policy",
        choices=[p.value for p in FlowPoolPolicy],
        default="",
        help=i18n.t("cli.arg.flow_pool_policy", norm_lang),
    )
    p_ren.add_argument(
        "--allow-watermarked-free",
        action="store_true",
        help=i18n.t("cli.arg.allow_wm_free", norm_lang),
    )
    p_ren.add_argument(
        "--dialogue-mode",
        choices=[m.value for m in DialoguePromptMode],
        default="",
        help=i18n.t("cli.arg.dialogue_mode", norm_lang),
    )
    p_ren.add_argument(
        "--voice-region",
        "--region",
        dest="voice_region",
        choices=[r.value for r in VoiceRegion],
        default="",
        help=i18n.t("cli.arg.voice_region", norm_lang),
    )
    p_ren.add_argument(
        "--no-preserve-raw-flow-audio",
        action="store_true",
        help=i18n.t("cli.arg.no_preserve_raw_audio", norm_lang),
    )
    p_ren.add_argument(
        "--validate-continuity",
        action="store_true",
        help=i18n.t("cli.arg.validate_continuity", norm_lang),
    )
    p_ren.add_argument(
        "--resolution",
        choices=[r.value for r in ResolutionProfile],
        default="",
        help=i18n.t("cli.arg.resolution", norm_lang),
    )
    p_ren.add_argument(
        "--pause-at-keyframes",
        action="store_true",
        help=i18n.t("cli.arg.pause_at_keyframes", norm_lang),
    )
    p_ren.add_argument(
        "--offline-4gb",
        action="store_true",
        help=i18n.t("cli.arg.offline_4gb", norm_lang),
    )
    p_ren.add_argument(
        "--zero-narrator",
        action="store_true",
        help=i18n.t("cli.arg.zero_narrator", norm_lang),
    )
    p_ren.add_argument(
        "--audio-lipsync-strategy",
        choices=["hybrid_native_first", "tts_plus_musetalk", "tts_only"],
        default="",
        help=i18n.t("cli.arg.audio_lipsync_strategy", norm_lang),
    )
    id_grp = p_ren.add_mutually_exclusive_group()
    id_grp.add_argument(
        "--identity-qa",
        dest="identity_qa",
        action="store_true",
        default=None,
        help=i18n.t("cli.arg.identity_qa", norm_lang),
    )
    id_grp.add_argument(
        "--no-identity-qa",
        dest="identity_qa",
        action="store_false",
        help=i18n.t("cli.arg.identity_qa", norm_lang),
    )
    mg_grp = p_ren.add_mutually_exclusive_group()
    mg_grp.add_argument(
        "--multi-angle-grid",
        dest="multi_angle_grid",
        action="store_true",
        default=None,
        help=i18n.t("cli.arg.multi_angle_grid", norm_lang),
    )
    mg_grp.add_argument(
        "--no-multi-angle-grid",
        dest="multi_angle_grid",
        action="store_false",
        help=i18n.t("cli.arg.multi_angle_grid", norm_lang),
    )
    p_ren.set_defaults(func=_cmd_render_episode)

    # 6. stitch-marathon
    p_mar = sub.add_parser(
        "stitch-marathon",
        parents=[lang_parent],
        help=i18n.t("cli.sub.stitch_marathon", norm_lang),
        description=i18n.t("cli.sub.stitch_marathon", norm_lang),
    )
    p_mar.add_argument("--slug", required=True, help=i18n.t("cli.arg.slug", norm_lang))
    p_mar.add_argument("--episodes", nargs="+", type=int, required=True, help=i18n.t("cli.arg.episodes_list", norm_lang))
    p_mar.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_mar.add_argument("--out", default="", help=i18n.t("cli.arg.out_mp4", norm_lang))
    p_mar.set_defaults(func=_cmd_stitch_marathon)

    # 7. demo-pilot
    p_demo = sub.add_parser(
        "demo-pilot",
        parents=[lang_parent],
        help=i18n.t("cli.sub.demo_pilot", norm_lang),
        description=i18n.t("cli.sub.demo_pilot", norm_lang),
    )
    p_demo.add_argument("--slug", default="pilot_huyenhuyen", help=i18n.t("cli.arg.slug", norm_lang))
    p_demo.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_demo.add_argument("--scenes", type=int, default=12, help=i18n.t("cli.arg.scenes_count", norm_lang))
    p_demo.add_argument("--target-sec", type=float, default=None, help=i18n.t("cli.arg.target_sec", norm_lang))
    p_demo.add_argument("--min-free-gib", type=float, default=3.0, help=i18n.t("cli.arg.min_free_gib", norm_lang))
    p_demo.add_argument("--offline-tts", action="store_true", help=i18n.t("cli.arg.offline_tts", norm_lang))
    p_demo.set_defaults(func=_cmd_demo_pilot)

    # 8. flow-slots
    p_slots = sub.add_parser(
        "flow-slots",
        parents=[lang_parent],
        help=i18n.t("cli.sub.flow_slots", norm_lang),
        description=i18n.t("cli.sub.flow_slots", norm_lang),
    )
    p_slots.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_slots.add_argument("--port", type=int, default=5695, help=i18n.t("cli.arg.flow_port", norm_lang))
    p_slots.add_argument("--create", action="store_true", help=i18n.t("cli.arg.create_slot", norm_lang))
    p_slots.add_argument("--browser", default="auto", help=i18n.t("cli.arg.browser", norm_lang))
    p_slots.add_argument("--custom-exe", default="", help=i18n.t("cli.arg.custom_exe", norm_lang))
    p_slots.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_slots.add_argument("--inspect-dom", action="store_true", help=i18n.t("cli.arg.inspect_dom", norm_lang))
    p_slots.add_argument("--harvest-out", default="", help=i18n.t("cli.arg.harvest_out", norm_lang))
    p_slots.set_defaults(func=_cmd_flow_slots)

    # 9. launch-flow-slot
    p_launch = sub.add_parser(
        "launch-flow-slot",
        parents=[lang_parent],
        help=i18n.t("cli.sub.launch_flow_slot", norm_lang),
        description=i18n.t("cli.sub.launch_flow_slot", norm_lang),
    )
    p_launch.add_argument("--slot", default="slot_1", help=i18n.t("cli.arg.slot_id", norm_lang))
    p_launch.add_argument("--browser", default="auto", help=i18n.t("cli.arg.browser", norm_lang))
    p_launch.add_argument("--custom-exe", default="", help=i18n.t("cli.arg.custom_exe", norm_lang))
    p_launch.add_argument("--port", type=int, default=5695, help=i18n.t("cli.arg.flow_port", norm_lang))
    p_launch.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_launch.add_argument("--create", action="store_true", help=i18n.t("cli.arg.create_slot", norm_lang))
    p_launch.add_argument("--copy-token", action="store_true", help=i18n.t("cli.arg.copy_token", norm_lang))
    p_launch.set_defaults(func=_cmd_launch_flow_slot)

    # 10. render-sample-30s
    p_s30 = sub.add_parser(
        "render-sample-30s",
        parents=[lang_parent],
        help=i18n.t("cli.sub.render_sample_30s", norm_lang),
        description=i18n.t("cli.sub.render_sample_30s", norm_lang),
    )
    p_s30.add_argument("--out", required=True, help=i18n.t("cli.arg.out_mp4", norm_lang))
    p_s30.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_s30.add_argument("--genre", default="xianxia_3d_cg", help=i18n.t("cli.arg.genre", norm_lang))
    p_s30.add_argument(
        "--resolution",
        choices=[r.value for r in ResolutionProfile],
        default=ResolutionProfile.P720_30.value,
        help=i18n.t("cli.arg.resolution", norm_lang),
    )
    p_s30.add_argument("--port", type=int, default=5695, help=i18n.t("cli.arg.flow_port", norm_lang))
    p_s30.add_argument("--mock-worker", action="store_true", help=i18n.t("cli.arg.mock_worker", norm_lang))
    p_s30.add_argument("--offline-tts", action="store_true", help=i18n.t("cli.arg.offline_tts", norm_lang))
    p_s30.add_argument("--min-free-gib", type=float, default=0.5, help=i18n.t("cli.arg.min_free_gib", norm_lang))
    p_s30.set_defaults(func=_cmd_render_sample_30s)

    # 11. flow-accounts
    p_accts = sub.add_parser(
        "flow-accounts",
        parents=[lang_parent],
        help=i18n.t("cli.sub.flow_accounts", norm_lang),
        description=i18n.t("cli.sub.flow_accounts", norm_lang),
    )
    p_accts.add_argument("--list", action="store_true", help=i18n.t("cli.arg.accts_list", norm_lang))
    p_accts.add_argument("--add", action="store_true", help=i18n.t("cli.arg.accts_add", norm_lang))
    p_accts.add_argument("--update-credits", action="store_true", help=i18n.t("cli.arg.accts_update_credits", norm_lang))
    p_accts.add_argument("--reset", action="store_true", help=i18n.t("cli.arg.accts_reset", norm_lang))
    p_accts.add_argument("--plan-batches", action="store_true", help=i18n.t("cli.arg.accts_plan_batches", norm_lang))
    p_accts.add_argument(
        "--policy",
        choices=[p.value for p in FlowPoolPolicy],
        default="",
        help=i18n.t("cli.arg.flow_pool_policy", norm_lang),
    )
    p_accts.add_argument("--slot", default="", help=i18n.t("cli.arg.slot_id", norm_lang))
    p_accts.add_argument("--u", type=int, default=0, help=i18n.t("cli.arg.accts_u", norm_lang))
    p_accts.add_argument("--account", default="", help=i18n.t("cli.arg.accts_account", norm_lang))
    p_accts.add_argument(
        "--tier",
        choices=[t.value for t in FlowAccountTier],
        default=FlowAccountTier.FREE.value,
        help=i18n.t("cli.arg.accts_tier", norm_lang),
    )
    p_accts.add_argument("--credits", type=int, default=None, help=i18n.t("cli.arg.accts_credits", norm_lang))
    p_accts.add_argument("--reset-period", choices=["daily", "monthly"], default="", help=i18n.t("cli.arg.accts_reset_period", norm_lang))
    p_accts.add_argument("--label", default="", help=i18n.t("cli.arg.accts_label", norm_lang))
    p_accts.add_argument("--slug", default="", help=i18n.t("cli.arg.slug", norm_lang))
    p_accts.add_argument("--episode", type=int, default=1, help=i18n.t("cli.arg.episode", norm_lang))
    p_accts.add_argument(
        "--model",
        choices=["omni_flash", "veo_fast", "veo_quality"],
        default="",
        help=i18n.t("cli.arg.flow_model", norm_lang),
    )
    p_accts.add_argument(
        "--allow-watermarked-free",
        action="store_true",
        help=i18n.t("cli.arg.allow_wm_free", norm_lang),
    )
    p_accts.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_accts.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_accts.set_defaults(func=_cmd_flow_accounts)

    # 12. backup
    p_bak = sub.add_parser(
        "backup",
        parents=[lang_parent],
        help=i18n.t("cli.sub.backup", norm_lang),
        description=i18n.t("cli.sub.backup", norm_lang),
    )
    p_bak.add_argument("--create", action="store_true", help=i18n.t("cli.arg.bak_create", norm_lang))
    p_bak.add_argument("--label", default="manual", help=i18n.t("cli.arg.bak_label", norm_lang))
    p_bak.add_argument("--run-tests", action="store_true", help=i18n.t("cli.arg.bak_run_tests", norm_lang))
    p_bak.add_argument("--list", action="store_true", help=i18n.t("cli.arg.bak_list", norm_lang))
    p_bak.add_argument("--verify", default="", help=i18n.t("cli.arg.bak_verify", norm_lang))
    p_bak.add_argument("--restore", default="", help=i18n.t("cli.arg.bak_restore", norm_lang))
    p_bak.add_argument("--target", default="", help=i18n.t("cli.arg.bak_target", norm_lang))
    p_bak.add_argument("--overwrite", action="store_true", help=i18n.t("cli.arg.bak_overwrite", norm_lang))
    p_bak.add_argument("--min-free-gib", type=float, default=0.5, help=i18n.t("cli.arg.min_free_gib", norm_lang))
    p_bak.add_argument("--repo-root", default="", help=i18n.t("cli.arg.bak_repo_root", norm_lang))
    p_bak.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_bak.set_defaults(func=_cmd_backup, _backup_parser=p_bak)

    # 13. repair-shot
    p_rep = sub.add_parser(
        "repair-shot",
        parents=[lang_parent],
        help=i18n.t("cli.sub.repair_shot", norm_lang),
        description=i18n.t("cli.sub.repair_shot", norm_lang),
    )
    p_rep.add_argument("--slug", required=True, help=i18n.t("cli.arg.slug", norm_lang))
    p_rep.add_argument("--episode", type=int, required=True, help=i18n.t("cli.arg.episode", norm_lang))
    p_rep.add_argument("--shot-id", required=True, help=i18n.t("cli.arg.shot_id", norm_lang))
    p_rep.add_argument("--data-root", default=DEFAULT_DATA_ROOT, help=i18n.t("cli.arg.data_root", norm_lang))
    p_rep.add_argument("--defect-reason", default="", help=i18n.t("cli.arg.defect_reason", norm_lang))
    p_rep.add_argument("--corrective-prompt", default="", help=i18n.t("cli.arg.corrective_prompt", norm_lang))
    p_rep.add_argument("--target-sec", type=float, default=None, help=i18n.t("cli.arg.target_sec", norm_lang))
    p_rep.add_argument("--max-hops", type=int, default=1, help=i18n.t("cli.arg.max_hops", norm_lang))
    p_rep.add_argument("--offline-tts", action="store_true", help=i18n.t("cli.arg.offline_tts", norm_lang))
    p_rep.add_argument("--offline-4gb", action="store_true", help=i18n.t("cli.arg.offline_4gb", norm_lang))
    p_rep.add_argument("--flow-port", type=int, default=5695, help=i18n.t("cli.arg.flow_port", norm_lang))
    p_rep.add_argument("--json", action="store_true", help=i18n.t("cli.arg.json", norm_lang))
    p_rep.set_defaults(func=_cmd_repair_shot)

    return parser


def main(argv: list[str] | None = None) -> int:
    lang = _preparse_lang_and_data_root(argv)
    parser = build_parser(lang=lang)
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
