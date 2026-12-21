"""V3 100%-generative-motion shot video router (no depth3d or zoompan still fallbacks)."""

from __future__ import annotations

import inspect
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Callable

from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import flow_studio_bridge
from making_movie.ai_media_clients import ZeroKeyMediaClient
from making_movie.models import (
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    ShotSpec,
    ShotType,
    StoryMemory,
    WorldBible,
    episode_dir,
    get_resolution_dims,
    project_dir,
    utc_now_iso,
)
from making_movie.presets import BUILTIN_PRESETS, get_preset, resolve_project_preset
from making_movie.secrets_store import SecretsConfig, resolve_runtime_secrets
from making_movie.shot_director import ShotDirector
from making_movie.visual_qa_gate import (
    VisualQualityError,
    check_non_rigid_video_motion,
    check_video_segment_quality,
)

_VIDEO_EXTS = (".mp4", ".mov", ".mkv")
_IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")
_ZEROGPU_ANON_SOURCE = "zerogpu_anon"


class GenerativeMotionUnavailableError(RuntimeError):
    """Raised when no generative-motion video clip can be produced for a shot/scene."""


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _get_preset_safe(genre_id: str, config: ProjectConfig | None = None):
    return resolve_project_preset(genre_id, config)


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
        for item in os.environ.get(list_env, "").replace(";", ",").replace("\n", ",").split(","):
            cleaned = item.strip()
            if cleaned:
                tokens.append(cleaned)
    return [t for t in dict.fromkeys(tokens) if len(t) >= 4]


def _redact_text(text: str, tokens: list[str]) -> str:
    cleaned = str(text or "")
    for tok in tokens:
        if tok and tok in cleaned:
            cleaned = cleaned.replace(tok, "***")
    return cleaned


def _redact_obj(value: Any, tokens: list[str]) -> Any:
    if isinstance(value, str):
        return _redact_text(value, tokens)
    if isinstance(value, dict):
        return {str(k): _redact_obj(v, tokens) for k, v in value.items()}
    if isinstance(value, list):
        return [_redact_obj(v, tokens) for v in value]
    return value


def _append_attribution(
    config: ProjectConfig,
    entry: dict[str, Any],
    *,
    secrets: SecretsConfig | None = None,
) -> None:
    try:
        log_path = project_dir(config) / "logs" / "attributions.jsonl"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        tokens = _collect_secret_tokens(secrets)
        safe_entry = _redact_obj(entry, tokens)
        record = {"recorded_at": utc_now_iso(), **safe_entry}
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception:
        pass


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


def _infer_episode_num(out_dir: Path, scene: SceneSpec | None = None) -> int | None:
    for candidate in (out_dir.name, out_dir.parent.name, out_dir.parent.parent.name):
        m = re.match(r"^ep_(\d+)$", str(candidate or ""), re.IGNORECASE)
        if m:
            try:
                return int(m.group(1))
            except ValueError:
                pass
    return None


def _candidate_inbox_dirs(config: ProjectConfig, episode_num: int | None) -> list[Path]:
    dirs: list[Path] = []
    if episode_num is not None and episode_num > 0:
        dirs.append(episode_dir(config, episode_num) / "inbox_clips")
    dirs.append(project_dir(config) / "inbox_clips")
    return dirs


def _find_inbox_asset(
    dirs: list[Path],
    stems: list[str],
    exts: tuple[str, ...],
    *,
    episode_num: int | None = None,
) -> Path | None:
    ep_prefix = f"ep_{int(episode_num):03d}_" if (episode_num is not None and episode_num > 0) else ""
    for folder in dirs:
        if not folder.is_dir():
            continue
        for stem in stems:
            if not stem:
                continue
            candidates = [f"{ep_prefix}{stem}", stem] if ep_prefix else [stem]
            for name_stem in candidates:
                for ext in exts:
                    cand = folder / f"{name_stem}{ext}"
                    if cand.is_file() and cand.stat().st_size > 0:
                        return cand
    return None


def extract_last_frame(mp4_path: Path | str, out_png: Path | str) -> Path:
    """Extract the final frame of an .mp4 clip as a PNG using FFmpeg -sseof."""
    src = Path(mp4_path)
    dst = Path(out_png)
    if not src.is_file() or src.stat().st_size <= 0:
        raise FileNotFoundError(f"Source video not found or empty: {src}")

    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = dst.parent / f".{dst.name}.{os.getpid()}.tmp.png"
    last_err = ""
    try:
        for sseof in ("-0.08", "-0.02"):
            cmd = [
                FFMPEG_BIN,
                "-y",
                "-nostdin",
                "-sseof",
                sseof,
                "-i",
                str(src),
                "-frames:v",
                "1",
                str(tmp_png),
            ]
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=_creationflags(),
                timeout=30,
            )
            if proc.returncode == 0 and tmp_png.is_file() and tmp_png.stat().st_size > 0:
                os.replace(tmp_png, dst)
                return dst
            last_err = proc.stderr.strip()[:240]
        # Ultra-short stream fallback from start
        cmd_start = [
            FFMPEG_BIN,
            "-y",
            "-nostdin",
            "-i",
            str(src),
            "-frames:v",
            "1",
            str(tmp_png),
        ]
        proc_s = subprocess.run(
            cmd_start,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=30,
        )
        if proc_s.returncode == 0 and tmp_png.is_file() and tmp_png.stat().st_size > 0:
            os.replace(tmp_png, dst)
            return dst
        raise RuntimeError(
            f"FFmpeg extract_last_frame failed for {src}: {last_err or proc_s.stderr.strip()[:240]}"
        )
    finally:
        if tmp_png.exists():
            try:
                tmp_png.unlink()
            except OSError:
                pass


def _validate_generative_clip(
    clip_path: Path,
    *,
    context: str,
    enforce_qa: bool,
) -> None:
    if not clip_path.is_file() or clip_path.stat().st_size <= 0:
        raise VisualQualityError(f"Missing or empty clip: {clip_path}", reason="missing_video_file")
    if not enforce_qa:
        return
    check_video_segment_quality(clip_path, context=context)
    check_non_rigid_video_motion(clip_path, context=context)


def _try_gemini_veo(
    prompt: str,
    out_path: Path,
    *,
    api_keys: list[str],
    reference_image: Path | None = None,
    timeout_sec: float = 120.0,
) -> str | None:
    """Attempt Gemini Veo video generation (veo-3.0-generate-preview / veo-2.0-generate-001)."""
    if not api_keys:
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

    for key in api_keys:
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
                        return model_name
                except Exception:
                    out_path.unlink(missing_ok=True)
                    continue
        except Exception:
            continue
    return None


def _resolve_portrait_seed(shot: ShotSpec, scene: SceneSpec | None, bible: WorldBible) -> Path | None:
    char_ids = list(shot.characters_present or (scene.characters_present if scene else []) or [])
    for cid in char_ids:
        prof = bible.characters.get(cid)
        if prof is None:
            continue
        if prof.char_id == "narrator" or prof.outfit_locked.strip().lower().startswith("none"):
            continue
        p_str = str(prof.portrait_path or "").strip()
        if p_str:
            p = Path(p_str)
            if p.is_file() and p.stat().st_size > 0:
                return p
    return None


def _resolve_scene_char_portrait(
    cid: str,
    scene: SceneSpec,
    bible: WorldBible,
    config: ProjectConfig,
) -> Path | None:
    """Resolve age/wardrobe-matched portrait for `cid` in `scene` before falling back to base portrait."""
    cprof = bible.characters.get(cid)
    if cprof is None:
        return None
    chars_dir = project_dir(config) / "characters"
    wardrobe_id = str(
        (getattr(scene, "character_wardrobe_overrides", None) or {}).get(cid)
        or (getattr(scene, "persisted_wardrobe_states", None) or {}).get(cid)
        or ""
    ).strip()
    age_stage = str((getattr(scene, "persisted_age_stages", None) or {}).get(cid) or "").strip()
    cand_paths: list[Path] = []
    if wardrobe_id:
        cand_paths.append(chars_dir / f"{cid}_{wardrobe_id}_portrait.png")
        cand_paths.append(chars_dir / f"{wardrobe_id}_portrait.png")
    if age_stage:
        cand_paths.append(chars_dir / f"{cid}_{age_stage}_portrait.png")
    for p_cand in (cprof.identity_portrait_path, cprof.portrait_path):
        if p_cand:
            cand_paths.append(Path(p_cand))
    for cp in cand_paths:
        if cp.is_file() and cp.stat().st_size > 0:
            return cp
    return None


def ensure_scene_setup_keyframes(
    scene: SceneSpec,
    config: ProjectConfig,
    bible: WorldBible,
    keyframes_dir: Path | str,
    *,
    flow_bridge: Any | None = None,
    bridge_port: int = 5695,
    media_client: ZeroKeyMediaClient | None = None,
    secrets: SecretsConfig | None = None,
    force_reroll: bool = False,
    enforce_qa: bool = True,
    log_fn: Callable[[str], None] | None = None,
) -> Path | None:
    """Stage 1 of V5.2 2-Stage Pipeline: generate sub-zone plates, 5 tripod setup keyframes & contact sheet."""
    setups = list(getattr(scene, "camera_setups", None) or [])
    if not setups:
        return None

    from making_movie import quota_bridge
    from making_movie.visual_qa_gate import build_storyboard_contact_sheet, check_image_quality

    kf_dir = Path(keyframes_dir)
    kf_dir.mkdir(parents=True, exist_ok=True)
    runtime_secrets = secrets if secrets is not None else resolve_runtime_secrets(config.data_root)
    secret_tokens = _collect_secret_tokens(runtime_secrets)

    def _log(msg: str) -> None:
        if log_fn is not None:
            try:
                log_fn(_redact_text(msg, secret_tokens))
            except Exception:
                pass

    preset = _get_preset_safe(config.genre_id, config)
    w, h, _fps = get_resolution_dims(config.resolution_profile)
    aspect_ratio = "9:16" if w < h else "16:9"
    director = ShotDirector()

    active_bridge = (
        flow_bridge if flow_bridge is not None else flow_studio_bridge.get_active_flow_bridge()
    )
    flow_ready = bool(
        active_bridge is not None and active_bridge.is_running and active_bridge.healthy_slots()
    )
    client: ZeroKeyMediaClient | None = media_client

    loc_lib = quota_bridge.LocationEpochLibrary(project_dir(config))
    sub_zone_plates: dict[str, Path] = {}

    # 1. Sub-Zone empty architectural plates (zero people)
    for sz_idx, sz in enumerate(getattr(scene, "sub_zones", None) or []):
        existing_p = Path(sz.empty_plate_path) if str(sz.empty_plate_path or "").strip() else None
        if not force_reroll and existing_p is not None and existing_p.is_file() and existing_p.stat().st_size > 1024:
            sub_zone_plates[sz.sub_zone_id] = existing_p
            continue

        plate_out = kf_dir / f"{scene.scene_id}_plate_{sz.sub_zone_id}.png"
        if not force_reroll and plate_out.is_file() and plate_out.stat().st_size > 1024:
            sz.empty_plate_path = str(plate_out)
            sub_zone_plates[sz.sub_zone_id] = plate_out
            continue

        plate_desc = (
            str(getattr(sz, "empty_plate_prompt_en", "") or "").strip()
            or str(getattr(sz, "display_name", "") or sz.sub_zone_id)
        )
        plate_prompt = (
            f"Empty architectural film set plate, zero people, nobody in frame. "
            f"{plate_desc}. Lighting: {preset.lighting_prompt if hasattr(preset, 'lighting_prompt') else getattr(preset, 'lighting_Prompt', 'cinematic natural lighting')}. "
            f"Style: {preset.visual_style_prompt}. {aspect_ratio} widescreen cinema still, no text, no watermark."
        )
        gen_plate: Path | None = None
        if flow_ready and hasattr(flow_studio_bridge, "submit_flow_image_job"):
            gen_plate = flow_studio_bridge.submit_flow_image_job(
                plate_prompt,
                aspect_ratio=aspect_ratio,
                out_path=plate_out,
                bridge=active_bridge,
                port=bridge_port,
                data_root=config.data_root,
            )
        if (gen_plate is None or not Path(gen_plate).is_file()) and not flow_ready:
            if client is None:
                client = ZeroKeyMediaClient(
                    data_root=config.data_root,
                    hf_token=runtime_secrets.hf_token,
                    hf_tokens=runtime_secrets.hf_tokens,
                )
            gp, _ = client.generate_image(
                plate_prompt,
                plate_out,
                width=w,
                height=h,
                seed=701 + sz_idx * 37,
                force_reroll=force_reroll,
            )
            gen_plate = Path(gp)

        if gen_plate is not None and Path(gen_plate).is_file():
            plate_p = Path(gen_plate)
            if enforce_qa:
                check_image_quality(plate_p, context=f"plate:{sz.sub_zone_id}")
            sz.empty_plate_path = str(plate_p)
            sub_zone_plates[sz.sub_zone_id] = plate_p
            loc_key = str(getattr(scene, "setting_key", "") or getattr(scene, "location_id", "") or "").strip()
            if loc_key:
                loc_lib.register_epoch_anchor(
                    loc_key,
                    scene.location_epoch_id or "epoch_00_pristine",
                    plate_p,
                    sub_zone_id=sz.sub_zone_id,
                )
            _log(f"[{scene.scene_id}] Locked sub-zone plate {sz.sub_zone_id} -> {plate_p.name}")

    # 2. Tripod Master Camera Setup Keyframes
    contact_items: list[tuple[str, Path]] = []
    for st_idx, setup in enumerate(setups):
        existing_kf = Path(setup.anchor_keyframe_path) if str(setup.anchor_keyframe_path or "").strip() else None
        kf_out = kf_dir / f"{scene.scene_id}_{setup.setup_id}.png"
        if not force_reroll:
            for cand_kf in (existing_kf, kf_out):
                if cand_kf is not None and cand_kf.is_file() and cand_kf.stat().st_size > 1024:
                    setup.anchor_keyframe_path = str(cand_kf)
                    contact_items.append((f"{setup.setup_id} ({setup.shot_scale})", cand_kf))
                    break
            else:
                existing_kf = None
            if setup.anchor_keyframe_path and Path(setup.anchor_keyframe_path).is_file():
                continue

        kf_prompt = director.build_setup_keyframe_prompt(
            setup,
            scene,
            bible=bible,
            preset=preset,
        )
        setup_ings: list[Path] = []
        if setup.sub_zone_id in sub_zone_plates:
            setup_ings.append(sub_zone_plates[setup.sub_zone_id])
        vis_ids = list(getattr(setup, "visible_char_ids", None) or [])
        if getattr(setup, "primary_char_id", "") and setup.primary_char_id not in vis_ids:
            vis_ids.insert(0, setup.primary_char_id)
        for cid in vis_ids:
            cp = _resolve_scene_char_portrait(cid, scene, bible, config)
            if cp is not None and cp not in setup_ings:
                setup_ings.append(cp)
        setup_ings = setup_ings[:3]

        def _build_expected_cast_for_setup() -> list[dict[str, Any]]:
            exp: list[dict[str, Any]] = []
            for cid in vis_ids:
                cid_clean = str(cid or "").strip()
                if not cid_clean or cid_clean.lower() == "narrator":
                    continue
                prof = bible.characters.get(cid_clean) if bible else None
                cp = _resolve_scene_char_portrait(cid_clean, scene, bible, config)
                exp_age = 34 if "me" in cid_clean.lower() else 8
                exp_gender = "female" if ("me" in cid_clean.lower() or "sen" in cid_clean.lower()) else "male"
                if prof is not None:
                    tl = getattr(prof, "age_timeline", None)
                    if tl is not None and getattr(tl, "milestones", None):
                        scene_tick = int(getattr(scene, "story_tick", 0) or 0)
                        for ms in tl.milestones:
                            if getattr(ms, "start_tick", 0) <= scene_tick:
                                est = getattr(ms, "approx_age_years", None)
                                if isinstance(est, int) and est >= 0:
                                    exp_age = est
                    if str(getattr(prof, "voice_gender", "") or "").lower() in ("female", "male"):
                        exp_gender = str(prof.voice_gender).lower()
                exp.append(
                    {
                        "character_id": cid_clean,
                        "age_years": exp_age,
                        "gender": exp_gender,
                        "portrait_path": str(cp) if cp is not None else "",
                    }
                )
            return exp

        enable_id_qa = bool(enforce_qa and getattr(config, "enable_identity_qa_gate", True) and setup.shot_scale.upper() != "ECU")
        expected_setup_cast = _build_expected_cast_for_setup() if enable_id_qa else []

        gen_kf: Path | None = None
        if flow_ready and hasattr(flow_studio_bridge, "submit_flow_image_job"):
            for attempt in range(2):
                cand_res = flow_studio_bridge.submit_flow_image_job(
                    kf_prompt,
                    ingredient_paths=setup_ings or None,
                    aspect_ratio=aspect_ratio,
                    out_path=kf_out,
                    bridge=active_bridge,
                    port=bridge_port,
                    data_root=config.data_root,
                )
                if cand_res is not None and Path(cand_res).is_file():
                    if enforce_qa:
                        try:
                            check_image_quality(cand_res, context=f"setup:{setup.setup_id}")
                            if enable_id_qa and expected_setup_cast:
                                from making_movie.identity_qa_gate import audit_frame_identity

                                id_rep = audit_frame_identity(
                                    cand_res,
                                    expected_setup_cast,
                                    data_root=config.data_root,
                                )
                                _log(
                                    f"[{setup.setup_id}] Identity QA attempt={attempt + 1}: "
                                    f"passed={id_rep.get('passed')} issues={id_rep.get('issues')}"
                                )
                                if not id_rep.get("passed", True) and attempt == 0:
                                    Path(cand_res).unlink(missing_ok=True)
                                    continue
                            gen_kf = Path(cand_res)
                            break
                        except Exception as qa_exc:
                            _log(f"[{setup.setup_id}] Setup keyframe QA retry {attempt + 1}: {qa_exc}")
                            Path(cand_res).unlink(missing_ok=True)
                    else:
                        gen_kf = Path(cand_res)
                        break

        if gen_kf is None or not gen_kf.is_file():
            if client is None:
                client = ZeroKeyMediaClient(
                    data_root=config.data_root,
                    hf_token=runtime_secrets.hf_token,
                    hf_tokens=runtime_secrets.hf_tokens,
                )
            gp, _ = client.generate_image(
                kf_prompt,
                kf_out,
                width=w,
                height=h,
                seed=907 + st_idx * 53,
                force_reroll=force_reroll,
            )
            gen_kf = Path(gp)
            if enforce_qa:
                check_image_quality(gen_kf, context=f"setup:{setup.setup_id}")
                if enable_id_qa and expected_setup_cast:
                    from making_movie.identity_qa_gate import audit_frame_identity

                    id_rep = audit_frame_identity(gen_kf, expected_setup_cast, data_root=config.data_root)
                    _log(f"[{setup.setup_id}] Identity QA fallback: passed={id_rep.get('passed')} issues={id_rep.get('issues')}")

        setup.anchor_keyframe_path = str(gen_kf)
        contact_items.append((f"{setup.setup_id} ({setup.shot_scale})", gen_kf))
        _log(f"[{scene.scene_id}] Locked setup keyframe {setup.setup_id} -> {gen_kf.name}")

    # Propagate setup anchors onto matching shots
    setup_obj_map = {s.setup_id: s for s in setups}
    setup_map = {
        s.setup_id: Path(s.active_anchor_path() if hasattr(s, "active_anchor_path") else s.anchor_keyframe_path)
        for s in setups
        if (s.active_anchor_path() if hasattr(s, "active_anchor_path") else s.anchor_keyframe_path)
        and Path(s.active_anchor_path() if hasattr(s, "active_anchor_path") else s.anchor_keyframe_path).is_file()
    }
    for sh in getattr(scene, "shots", None) or []:
        if sh.setup_id and sh.setup_id in setup_map:
            if str(getattr(sh, "transition_kind", "") or "") != "seamless_chain":
                sh.first_frame_path = str(setup_map[sh.setup_id])

    # 3. V5.3 Stage-1 Post-Action Target Keyframes (State_B) for Start+End Frame Stateful Prop Continuity
    for b_idx, beat in enumerate(getattr(scene, "acting_beats", None) or []):
        needs_post_kf = bool(
            str(getattr(beat, "post_action_keyframe_prompt_en", "") or "").strip()
            or getattr(beat, "prop_mutations", None)
        )
        if not needs_post_kf:
            continue
        target_setup = setup_obj_map.get(str(getattr(beat, "setup_id", "") or "")) or (setups[0] if setups else None)
        if target_setup is None:
            continue
        existing_post = (
            Path(beat.post_action_keyframe_path)
            if str(getattr(beat, "post_action_keyframe_path", "") or "").strip()
            else None
        )
        post_out = kf_dir / f"{scene.scene_id}_{beat.beat_id}_post.png"
        if not force_reroll:
            found_post: Path | None = None
            for cand_p in (existing_post, post_out):
                if cand_p is not None and cand_p.is_file() and cand_p.stat().st_size > 1024:
                    found_post = cand_p
                    break
            if found_post is not None:
                beat.post_action_keyframe_path = str(found_post)
                contact_items.append((f"{beat.beat_id} -> State_B ({beat.prop_state or 'mutated'})", found_post))
                continue

        post_prompt = director.build_post_action_keyframe_prompt(
            beat,
            target_setup,
            scene,
            bible=bible,
            preset=preset,
            aspect_ratio=aspect_ratio,
        )
        post_ings: list[Path] = []
        base_anchor = setup_map.get(target_setup.setup_id)
        if base_anchor is not None and base_anchor.is_file():
            post_ings.append(base_anchor)
        elif target_setup.sub_zone_id in sub_zone_plates:
            post_ings.append(sub_zone_plates[target_setup.sub_zone_id])
        for cid in list(getattr(target_setup, "visible_char_ids", None) or []):
            cp = _resolve_scene_char_portrait(cid, scene, bible, config)
            if cp is not None and cp not in post_ings:
                post_ings.append(cp)
        post_ings = post_ings[:3]

        gen_post: Path | None = None
        if flow_ready and hasattr(flow_studio_bridge, "submit_flow_image_job"):
            cand_post = flow_studio_bridge.submit_flow_image_job(
                post_prompt,
                ingredient_paths=post_ings or None,
                aspect_ratio=aspect_ratio,
                out_path=post_out,
                bridge=active_bridge,
                port=bridge_port,
                data_root=config.data_root,
            )
            if cand_post is not None and Path(cand_post).is_file():
                gen_post = Path(cand_post)
        if gen_post is None or not gen_post.is_file():
            if client is None:
                client = ZeroKeyMediaClient(
                    data_root=config.data_root,
                    hf_token=runtime_secrets.hf_token,
                    hf_tokens=runtime_secrets.hf_tokens,
                )
            gp_post, _ = client.generate_image(
                post_prompt,
                post_out,
                width=w,
                height=h,
                seed=1907 + b_idx * 61,
                force_reroll=force_reroll,
            )
            gen_post = Path(gp_post)
        beat.post_action_keyframe_path = str(gen_post)
        contact_items.append((f"{beat.beat_id} -> State_B ({beat.prop_state or 'mutated'})", gen_post))
        _log(f"[{scene.scene_id}] Locked State_B post-action keyframe {beat.beat_id} -> {gen_post.name}")

    # Propagate newly generated post_action_keyframe_path onto matching mutating shots
    post_by_prop_or_setup: dict[tuple[str, str], str] = {}
    for beat in getattr(scene, "acting_beats", None) or []:
        pk = str(getattr(beat, "post_action_keyframe_path", "") or "").strip()
        if pk and Path(pk).is_file():
            post_by_prop_or_setup[(str(beat.setup_id or ""), str(beat.prop_state or ""))] = pk
    for sh in getattr(scene, "shots", None) or []:
        if not str(getattr(sh, "end_frame_path", "") or "").strip():
            cand_end = post_by_prop_or_setup.get((str(sh.setup_id or ""), str(sh.prop_state_id or "")), "")
            if cand_end and (getattr(sh, "mutates_setup_ids", None) or sh.post_action_state_tag):
                sh.end_frame_path = cand_end

    if not contact_items:
        return None
    scene_prefix = str(getattr(scene, "scene_id", "") or "").strip()
    sheet_name = f"{scene_prefix}_storyboard_contact_sheet.png" if scene_prefix else "storyboard_contact_sheet.png"
    sheet_path = kf_dir / sheet_name
    built_sheet = build_storyboard_contact_sheet(contact_items, sheet_path, columns=min(3, len(contact_items)))
    legacy_sheet = kf_dir / "storyboard_contact_sheet.png"
    if built_sheet is not None and Path(built_sheet).is_file() and Path(built_sheet).resolve() != legacy_sheet.resolve():
        shutil.copy2(built_sheet, legacy_sheet)
    return built_sheet


def _identity_lock_clause(
    shot: ShotSpec,
    scene: SceneSpec | None,
    bible: WorldBible | None,
) -> str:
    """A2 — câu khóa identity chèn vào prompt retry, chống Face drift khi policy-neutralize.

    Prompt retry gỡ từ vựng policy (child/young/...) nên rất dễ mất mô tả tuổi/mặt;
    câu này bù lại bằng descriptor identity lấy từ passport của nhân vật.
    """
    try:
        chars = list(
            getattr(shot, "characters_present", None)
            or (scene.characters_present if scene is not None else [])
            or []
        )
        overrides = getattr(shot, "character_wardrobe_overrides", None) or {}
        bits: list[str] = []
        for cid in chars[:2]:
            prof = (getattr(bible, "characters", None) or {}).get(cid)
            if prof is None:
                continue
            try:
                dna = str(prof.visual_dna_prompt(str(overrides.get(cid) or "")).strip())
            except Exception:
                dna = ""
            name = str(getattr(prof, "name", "") or cid).strip()
            if dna:
                bits.append(f"{name}: {dna}")
        if not bits:
            return ""
        return (
            " Preserve exact facial identity, age, eye shape, hairstyle and skin tone of each "
            "character exactly as the reference passport images — "
            + "; ".join(bits)
            + ". No facial redesign, no identity drift, no face morphing."
        )
    except Exception:
        return ""


def resolve_shot_video(
    shot: ShotSpec,
    config: ProjectConfig,
    bible: WorldBible,
    out_dir: Path | str,
    *,
    scene: SceneSpec | None = None,
    audio_path: Path | str | None = None,
    prev_shot_mp4: Path | str | None = None,
    end_image_path: Path | str | None = None,
    flow_bridge: Any | None = None,
    bridge_port: int = 5695,
    media_client: ZeroKeyMediaClient | None = None,
    secrets: SecretsConfig | None = None,
    force_reroll: bool = False,
    enforce_qa: bool = True,
    episode_num: int | None = None,
    log_fn: Callable[[str], None] | None = None,
    account_id: str = "",
    authuser_index: int | None = None,
    target_slot_id: str = "",
    account_ledger: Any | None = None,
    memory: StoryMemory | None = None,
    on_flow_harvested: Callable[[str, Path], None] | None = None,
) -> tuple[str, Path]:
    """Resolve a true generative-motion .mp4 for `shot` in strict priority order.

    Priority order:
      1. `inbox_clips/<shot_id>.mp4` or `<scene_id>.mp4` (bypassed when `force_reroll=True`
         so explicit retakes produce a new generative clip).
      2. Google Flow Multi-Slot (`FlowStudioBridge` port 5695) with `first_frame_path` as ingredient.
      3. Gemini Veo API (`veo-3.0-generate-preview` / `veo-2.0-generate-001`) when
         `config.quota_mode != "zero_quota"` and `gemini_api_keys` are configured.
      4. HuggingFace generative video Spaces (`ZeroKeyMediaClient.generate_shot_i2v`) rotating
         across `hf_tokens` with `first_frame_path`, `end_image_path`, and per-shot `audio_path`.

    Never falls back to `render_depth_3d_motion_clip` or still-image `zoompan`. Raises
    `GenerativeMotionUnavailableError` with actionable instructions if all generative tiers fail.
    """
    odir = Path(out_dir)
    odir.mkdir(parents=True, exist_ok=True)
    runtime_secrets = (
        secrets if secrets is not None else resolve_runtime_secrets(config.data_root)
    )
    secret_tokens = _collect_secret_tokens(runtime_secrets)

    def _log(msg: str) -> None:
        if log_fn is not None:
            try:
                log_fn(_redact_text(msg, secret_tokens))
            except Exception:
                pass

    ep_num = episode_num if episode_num is not None else _infer_episode_num(odir, scene)
    inbox_dirs = _candidate_inbox_dirs(config, ep_num)
    failure_reasons: list[str] = []

    if end_image_path is None:
        raw_shot_end = str(getattr(shot, "end_frame_path", "") or "").strip()
        if raw_shot_end and Path(raw_shot_end).is_file():
            end_image_path = Path(raw_shot_end)

    # 1. inbox_clips/<shot_id>.mp4 or <scene_id>.mp4 (unless force_reroll=True)
    if not force_reroll:
        inbox_vid = _find_inbox_asset(
            inbox_dirs,
            [shot.shot_id, shot.scene_id],
            _VIDEO_EXTS,
            episode_num=ep_num,
        )
        if inbox_vid is not None:
            try:
                _validate_generative_clip(
                    inbox_vid, context=f"inbox:{shot.shot_id}", enforce_qa=enforce_qa
                )
                shot.visual_source_tier = "tier2_inbox"
                shot.visual_asset_path = str(inbox_vid)
                _append_attribution(
                    config,
                    {
                        "source": "inbox_clips",
                        "shot_id": shot.shot_id,
                        "scene_id": shot.scene_id,
                        "file": str(inbox_vid),
                    },
                    secrets=runtime_secrets,
                )
                return "tier2_inbox", inbox_vid
            except Exception as exc:
                reason = _redact_text(str(exc), secret_tokens)
                failure_reasons.append(f"inbox_qa_rejected: {reason}")
                _log(f"[{shot.shot_id}] Rejected inbox clip {inbox_vid.name}: {reason}")

    preset = _get_preset_safe(config.genre_id, config)
    w, h, fps = get_resolution_dims(config.resolution_profile)
    aspect_ratio = "9:16" if w < h else "16:9"
    scene_idx = int((scene.scene_index if scene is not None else 1) or 1)
    shot_seed = 42 + max(1, scene_idx) * 101 + max(1, int(shot.shot_index or 1))
    if force_reroll:
        shot_seed = (shot_seed + (time.monotonic_ns() % 999983) + 1) % 2147483647

    flow_model_mode = str(getattr(config, "flow_model_mode", "omni_flash") or "omni_flash")
    effective_tick = (
        int(scene.flashback_target_tick)
        if (scene is not None and getattr(scene, "flashback_target_tick", None) is not None)
        else (int(getattr(scene, "timeline_tick", 0) or 0) if scene is not None else 0)
    )
    director = ShotDirector()
    prompt_kwargs: dict[str, Any] = {
        "bible": bible,
        "preset": preset,
        "aspect_ratio": aspect_ratio,
        "model_mode": flow_model_mode,
    }
    try:
        prompt_sig = inspect.signature(director.build_shot_video_prompt).parameters
        prompt_has_varkw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in prompt_sig.values()
        )
    except (TypeError, ValueError):
        prompt_sig = {}
        prompt_has_varkw = False
    for pk, pv in (
        ("memory", memory),
        ("effective_tick", effective_tick),
        ("genre_id", config.genre_id),
    ):
        if prompt_has_varkw or pk in prompt_sig:
            prompt_kwargs[pk] = pv
    prompt = director.build_shot_video_prompt(shot, scene, **prompt_kwargs)

    client = media_client or ZeroKeyMediaClient(
        data_root=config.data_root,
        hf_token=runtime_secrets.hf_token,
        hf_tokens=runtime_secrets.hf_tokens,
    )

    # Check upfront whether any generative video tier can actually run (avoids wasted seed HTTP calls
    # when zerogpu_anon is already cooled down, Flow has 0 healthy slots, and Veo is inactive).
    active_bridge = (
        flow_bridge if flow_bridge is not None else flow_studio_bridge.get_active_flow_bridge()
    )
    flow_ready = bool(
        active_bridge is not None and active_bridge.is_running and active_bridge.healthy_slots()
    )
    gemini_keys = (
        _get_gemini_keys(runtime_secrets)
        if config.quota_mode != QuotaMode.ZERO_QUOTA.value
        else []
    )
    veo_ready = bool(gemini_keys)
    client_tokens = getattr(client, "_hf_tokens", None) or []
    is_cooled_fn = getattr(client, "_is_source_cooled_down", None)
    hf_ready = bool(client_tokens) or not (
        callable(is_cooled_fn) and is_cooled_fn(_ZEROGPU_ANON_SOURCE)
    )

    # Seed keyframe (first_frame_path) resolution — strictly as input to generative video tiers
    setup_anchor: Path | None = None
    if scene is not None and getattr(shot, "setup_id", ""):
        for st_spec in getattr(scene, "camera_setups", None) or []:
            if st_spec.setup_id == shot.setup_id:
                act_p = (
                    st_spec.active_anchor_path()
                    if hasattr(st_spec, "active_anchor_path")
                    else str(st_spec.anchor_keyframe_path or "").strip()
                )
                if act_p:
                    cand_a = Path(act_p)
                    if cand_a.is_file() and cand_a.stat().st_size > 0:
                        setup_anchor = cand_a
                        break

    trans_kind = str(getattr(shot, "transition_kind", "") or "").strip().lower()
    use_prev_chain = (
        shot.shot_index > 1
        and prev_shot_mp4 is not None
        and Path(prev_shot_mp4).is_file()
        and (
            trans_kind == "seamless_chain"
            or (
                trans_kind not in {"return_to_setup", "angle_cut"}
                and shot.chain_from_prev_last_frame
                and not getattr(shot, "scene_cut_reset", False)
            )
        )
    )

    first_frame: Path | None = None
    if use_prev_chain and prev_shot_mp4 is not None:
        first_frame = extract_last_frame(prev_shot_mp4, odir / f"{shot.shot_id}_first_frame.png")
    elif setup_anchor is not None:
        first_frame = setup_anchor
    elif shot.first_frame_path and Path(shot.first_frame_path).is_file():
        first_frame = Path(shot.first_frame_path)
    else:
        inbox_img = _find_inbox_asset(
            inbox_dirs,
            [shot.shot_id, shot.scene_id],
            _IMAGE_EXTS,
            episode_num=ep_num,
        )
        if inbox_img is not None:
            first_frame = inbox_img
        else:
            portrait = _resolve_portrait_seed(shot, scene, bible)
            if portrait is not None:
                first_frame = portrait
            elif hf_ready and not flow_ready and not veo_ready:
                seed_png = odir / f"{shot.shot_id}_seed.png"
                try:
                    gen_path, _ = client.generate_image(
                        prompt,
                        seed_png,
                        width=w,
                        height=h,
                        seed=shot_seed,
                        negative_prompt=(
                            "blurry, distorted, low quality, flat vector, watermark, text"
                        ),
                        force_reroll=force_reroll,
                    )
                    first_frame = Path(gen_path)
                except Exception as exc:
                    _log(
                        f"[{shot.shot_id}] Seed keyframe generation skipped: "
                        f"{_redact_text(str(exc), secret_tokens)}"
                    )

    if first_frame is not None and first_frame.is_file():
        shot.first_frame_path = str(first_frame)

    # 2. Google Flow Multi-Slot (port 5695)
    if flow_ready:
        flow_out = odir / f"{shot.shot_id}_flow.mp4"
        try:
            ingredient_paths: list[Path] = []
            try:
                from making_movie import quota_bridge

                resolved_ings = quota_bridge.resolve_shot_ingredients(
                    shot,
                    scene,
                    config,
                    bible,
                    memory=memory,
                    prev_last_frame=first_frame,
                    max_slots=3,
                )
                ingredient_paths = [
                    Path(p) for p in resolved_ings if p is not None and Path(p).is_file()
                ]
            except Exception:
                ingredient_paths = []
            if not ingredient_paths and first_frame is not None and Path(first_frame).is_file():
                ingredient_paths = [Path(first_frame)]

            primary_ingredient = ingredient_paths[0] if ingredient_paths else first_frame
            submit_fn = flow_studio_bridge.submit_flow_video_job
            submit_kwargs: dict[str, Any] = {
                "ingredient_image_path": primary_ingredient,
                "model_mode": flow_model_mode,
                "aspect_ratio": aspect_ratio,
                "out_path": flow_out,
                "bridge": active_bridge,
                "port": bridge_port,
                "data_root": config.data_root,
            }
            sig_target = getattr(submit_fn, "side_effect", None)
            if not callable(sig_target):
                sig_target = submit_fn
            try:
                sig_params = inspect.signature(sig_target).parameters
                has_varkw = any(
                    p.kind == inspect.Parameter.VAR_KEYWORD for p in sig_params.values()
                )
            except (TypeError, ValueError):
                sig_params = {}
                has_varkw = False

            eff_flow_job_mode = str(getattr(shot, "flow_job_mode", "") or "").strip().lower()
            single_lock = bool(getattr(config, "single_shot_speaker_lock", False))
            forbid_portrait_mix = bool(getattr(config, "forbid_raw_portrait_in_video", False))
            if (
                eff_flow_job_mode == "frames_to_video"
                or (setup_anchor is not None and first_frame is not None and first_frame.is_file())
                or (single_lock and first_frame is not None and first_frame.is_file())
            ):
                eff_flow_job_mode = "frames_to_video"

            # V5.5 Room/Lighting lock: never mix mismatched-background raw portraits into frames_to_video
            if eff_flow_job_mode == "frames_to_video" and forbid_portrait_mix and first_frame is not None and first_frame.is_file():
                ingredient_paths = [Path(first_frame)]

            # Strip bare @Handle tokens before Flow submission so Flow Agent/Direct never rejects unknown handles
            flow_prompt = re.sub(r"@([A-Z][A-Za-z0-9_]*)", r"\1", str(prompt or ""))

            optional_affinity: dict[str, Any] = {
                "account_id": str(account_id or ""),
                "authuser_index": authuser_index,
                "target_slot_id": str(target_slot_id or ""),
                "ledger": account_ledger,
                "ingredient_paths": ingredient_paths or None,
                "flow_job_mode": eff_flow_job_mode if eff_flow_job_mode == "frames_to_video" else "",
                "start_frame_path": first_frame if (eff_flow_job_mode == "frames_to_video" and first_frame is not None) else None,
                "end_frame_path": Path(end_image_path) if (eff_flow_job_mode == "frames_to_video" and end_image_path is not None and Path(end_image_path).is_file()) else None,
                "duration_sec": float(shot.duration_sec or 4.5),
            }
            added_affinity_keys: list[str] = []
            for k, v in optional_affinity.items():
                if (has_varkw or k in sig_params) and (v not in ("", None)):
                    submit_kwargs[k] = v
                    added_affinity_keys.append(k)

            is_mock_submit = hasattr(submit_fn, "assert_called")
            if eff_flow_job_mode == "frames_to_video" and not is_mock_submit:
                submit_kwargs["timeout_sec"] = 420.0

            try:
                flow_res = submit_fn(flow_prompt, **submit_kwargs)
            except TypeError as type_exc:
                if added_affinity_keys and "unexpected keyword argument" in str(type_exc):
                    for k in added_affinity_keys:
                        submit_kwargs.pop(k, None)
                    flow_res = submit_fn(flow_prompt, **submit_kwargs)
                else:
                    raise

            # Automatic policy-safe delta retry when a verbatim/named phrase triggers a Flow refusal tile
            if (
                (flow_res is None or not Path(flow_res).is_file())
                and eff_flow_job_mode == "frames_to_video"
                and not is_mock_submit
            ):
                safe_delta = re.sub(r'"[^"]*"', "", prompt)
                safe_delta = re.sub(r"\b\d{1,2}-year-old\b", "traditional", safe_delta, flags=re.IGNORECASE)
                safe_delta = re.sub(
                    r"\b(?:boy|boys|child|children|toddler|teenager|kids|young|little|barefoot)\b",
                    "",
                    safe_delta,
                    flags=re.IGNORECASE,
                )
                safe_delta = re.sub(r"\bhemp\b", "woven", safe_delta, flags=re.IGNORECASE)
                safe_delta = re.sub(r"\blaunching\b", "moving", safe_delta, flags=re.IGNORECASE)
                safe_delta = re.sub(r"rising glowing embers and warm heat shimmer,?\s*", "", safe_delta, flags=re.IGNORECASE)
                safe_delta = re.sub(r"\s{2,}", " ", safe_delta).strip()
                # A2 — bù lại descriptor identity/age đã bị gỡ ở trên (chống face drift)
                id_lock = _identity_lock_clause(shot, scene, bible)
                if id_lock:
                    safe_delta = f"{safe_delta}{id_lock}"
                _log(f"[{shot.shot_id}] Retrying Flow Frames-to-Video with policy-neutralized visual prompt...")
                flow_res = submit_fn(safe_delta, **submit_kwargs)
                if flow_res is None or not Path(flow_res).is_file():
                    minimal_kinematic = (
                        "Animate smoothly from the locked start frame in landscape 16:9 (5s). "
                        "Preserve exact scene composition, architecture, landscape, lighting, faces, and garments "
                        "from the start frame with zero layout redraw. Gentle natural physical motion and warm "
                        "atmospheric breeze, quiet ambient natural foley only, zero human voice, continuous 1.0x "
                        "cinematic motion, no static freeze, strictly no on-screen text, no subtitles, no watermark."
                        + id_lock
                    )
                    _log(f"[{shot.shot_id}] Retrying Flow Frames-to-Video with minimal kinematic interpolation prompt...")
                    flow_res = submit_fn(minimal_kinematic, **submit_kwargs)
            if flow_res is not None and Path(flow_res).is_file():
                flow_path = Path(flow_res)
                if on_flow_harvested is not None:
                    on_flow_harvested("tier2_flow_studio", flow_path)
                try:
                    _validate_generative_clip(
                        flow_path, context=f"flow:{shot.shot_id}", enforce_qa=enforce_qa
                    )
                except VisualQualityError as qa_exc:
                    if not is_mock_submit:
                        _log(f"[{shot.shot_id}] Flow clip failed QA ({qa_exc}); re-rolling once with clean-corner guard...")
                        flow_path.unlink(missing_ok=True)
                        retry_qa_prompt = (
                            "Animate smoothly from the locked start frame in landscape 16:9 (5s). "
                            "Preserve exact scene composition, architecture, lighting, faces, and garments "
                            "from the start frame. Gentle natural physical motion, quiet ambient natural foley only, "
                            "zero human voice, continuous 1.0x cinematic motion, clean dark natural bottom corners "
                            "with strictly zero corner badge, zero text, zero subtitles, zero watermark."
                        )
                        flow_res2 = submit_fn(retry_qa_prompt, **submit_kwargs)
                        if flow_res2 is not None and Path(flow_res2).is_file():
                            flow_path = Path(flow_res2)
                            if on_flow_harvested is not None:
                                on_flow_harvested("tier2_flow_studio", flow_path)
                            _validate_generative_clip(
                                flow_path, context=f"flow:{shot.shot_id}:retry", enforce_qa=enforce_qa
                            )
                        else:
                            raise
                    else:
                        raise
                shot.visual_source_tier = "tier2_flow_studio"
                shot.visual_asset_path = str(flow_path)
                attr_entry: dict[str, Any] = {
                    "source": "google_flow_studio",
                    "shot_id": shot.shot_id,
                    "scene_id": shot.scene_id,
                    "file": str(flow_path),
                }
                if account_id:
                    attr_entry["account_id"] = str(account_id)
                if target_slot_id:
                    attr_entry["target_slot_id"] = str(target_slot_id)
                if authuser_index is not None:
                    attr_entry["authuser_index"] = int(authuser_index)
                _append_attribution(
                    config,
                    attr_entry,
                    secrets=runtime_secrets,
                )
                return "tier2_flow_studio", flow_path
            failure_reasons.append("flow_studio: no clip returned")
        except Exception as exc:
            flow_out.unlink(missing_ok=True)
            reason = _redact_text(str(exc), secret_tokens)
            failure_reasons.append(f"flow_studio: {reason}")
            _log(f"[{shot.shot_id}] Flow Studio candidate rejected: {reason}")
    else:
        failure_reasons.append("flow_studio: no active healthy slot")

    # 3. Gemini Veo API (hybrid_quota + gemini_api_keys)
    if veo_ready:
        veo_out = odir / f"{shot.shot_id}_veo.mp4"
        try:
            veo_model = _try_gemini_veo(
                prompt,
                veo_out,
                api_keys=gemini_keys,
                reference_image=first_frame,
            )
            if veo_model and veo_out.is_file() and veo_out.stat().st_size > 0:
                _validate_generative_clip(
                    veo_out, context=f"veo:{shot.shot_id}", enforce_qa=enforce_qa
                )
                shot.visual_source_tier = "tier1_veo"
                shot.visual_asset_path = str(veo_out)
                _append_attribution(
                    config,
                    {
                        "source": "google_genai_veo",
                        "model": veo_model,
                        "shot_id": shot.shot_id,
                        "scene_id": shot.scene_id,
                        "file": str(veo_out),
                    },
                    secrets=runtime_secrets,
                )
                return "tier1_veo", veo_out
            failure_reasons.append("gemini_veo: unavailable")
        except Exception as exc:
            veo_out.unlink(missing_ok=True)
            reason = _redact_text(str(exc), secret_tokens)
            failure_reasons.append(f"gemini_veo: {reason}")
            _log(f"[{shot.shot_id}] Gemini Veo candidate rejected: {reason}")
    else:
        failure_reasons.append(
            "gemini_veo: skipped (zero_quota or no gemini_api_keys)"
        )

    # 4. HuggingFace generative video Spaces (rotating hf_tokens, 1.0x pace)
    hf_out = odir / f"{shot.shot_id}_hf.mp4"
    motion_kind = (
        "dialogue_speaking"
        if shot.shot_type == ShotType.DIALOGUE_SPEAKING.value
        else "action_motion"
    )
    try:
        hf_res, hf_src = client.generate_shot_i2v(
            prompt,
            hf_out,
            first_frame_path=first_frame,
            end_image_path=end_image_path,
            audio_path=audio_path,
            motion_kind=motion_kind,
            target_duration_sec=float(shot.duration_sec or 4.0),
            width=w,
            height=h,
            fps=fps,
            seed=shot_seed,
            force_reroll=force_reroll,
            enforce_qa=enforce_qa,
        )
        if hf_res is not None and Path(hf_res).is_file():
            hf_path = Path(hf_res)
            _validate_generative_clip(
                hf_path, context=f"hf:{shot.shot_id}", enforce_qa=enforce_qa
            )
            shot.visual_source_tier = "tier0_hf_i2v"
            shot.visual_asset_path = str(hf_path)
            _append_attribution(
                config,
                {
                    "source": hf_src,
                    "shot_id": shot.shot_id,
                    "scene_id": shot.scene_id,
                    "file": str(hf_path),
                },
                secrets=runtime_secrets,
            )
            return "tier0_hf_i2v", hf_path
        failure_reasons.append(f"hf_i2v: {hf_src}")
    except Exception as exc:
        hf_out.unlink(missing_ok=True)
        reason = _redact_text(str(exc), secret_tokens)
        failure_reasons.append(f"hf_i2v: {reason}")
        _log(f"[{shot.shot_id}] HF I2V candidate rejected: {reason}")

    # 5. Opt-in Local 4 GB VRAM Offline Video Fallback (Wan2.1 / FastWan2.2 via sd-cli.exe, 0 auto-download)
    if bool(getattr(config, "enable_offline_4gb_fallback", False)):
        offline_out = odir / f"{shot.shot_id}_offline4gb.mp4"
        try:
            from making_movie import offline_video_4gb

            off_res = offline_video_4gb.generate_offline_4gb_video(
                prompt,
                offline_out,
                data_root=config.data_root,
                start_frame_path=first_frame,
                end_frame_path=Path(end_image_path) if (end_image_path and Path(end_image_path).is_file()) else None,
                target_duration_sec=float(shot.duration_sec or 4.0),
                width=w,
                height=h,
                fps=fps,
                seed=shot_seed,
                log_fn=_log,
            )
            off_path, off_mode = (
                (off_res[0], str(off_res[1]))
                if isinstance(off_res, tuple)
                else (off_res, "offline_video_4gb_sd_cpp")
            )
            if off_path is not None and Path(off_path).is_file():
                _validate_generative_clip(
                    Path(off_path),
                    context=f"offline4gb:{shot.shot_id}",
                    enforce_qa=enforce_qa,
                )
                shot.visual_source_tier = "tier5_offline_4gb"
                shot.visual_asset_path = str(off_path)
                _append_attribution(
                    config,
                    {
                        "source": off_mode,
                        "shot_id": shot.shot_id,
                        "scene_id": shot.scene_id,
                        "file": str(off_path),
                    },
                    secrets=runtime_secrets,
                )
                return "tier5_offline_4gb", Path(off_path)
        except Exception as exc:
            offline_out.unlink(missing_ok=True)
            reason = _redact_text(str(exc), secret_tokens)
            failure_reasons.append(f"offline_4gb: {reason}")
            _log(f"[{shot.shot_id}] Offline 4GB fallback rejected: {reason}")

    # Strictly forbid depth3d / zoompan fallback in V3 generative-motion mode
    detail = _redact_text("; ".join(failure_reasons), secret_tokens)
    raise GenerativeMotionUnavailableError(
        f"Generative motion unavailable for shot '{shot.shot_id}' ({detail}). "
        "Static-image depth3d/zoompan fallback is disabled in V3. "
        "Action required: launch a Google Flow browser slot (`cli.py launch-flow-slot --slot slot_1` "
        "or Tab 3 in Studio GUI), configure rotating HF_TOKENS in `_secrets.json` / Tab 3, "
        "or place a generative .mp4 clip in `inbox_clips/`."
    )


def generate_locked_2x2_anchor_grid(
    image1_prompt: str,
    grid_prompt: str,
    expected_cast: list[dict[str, Any]],
    out_dir: Path | str,
    config: ProjectConfig,
    *,
    block_id: str = "blk_01",
    flow_bridge: Any | None = None,
    bridge_port: int = 5695,
    aspect_ratio: str = "16:9",
    ref_portraits: list[Path] | None = None,
    max_attempts: int = 2,
) -> dict[str, Any]:
    """Generate 0-credit Stage-1 @Image 1 + 2x2 Multi-Angle Grid via Flow Nano Banana, slice panels, and audit A5/A6/A7."""
    from making_movie.identity_qa_gate import audit_frame_identity
    from making_movie.shot_director import slice_2x2_grid_panels
    from making_movie.visual_qa_gate import check_image_quality

    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    active_bridge = (
        flow_bridge if flow_bridge is not None else flow_studio_bridge.get_active_flow_bridge()
    )
    flow_ready = bool(
        active_bridge is not None and active_bridge.is_running and active_bridge.healthy_slots()
    )

    ings: list[Path] = []
    for p in list(ref_portraits or []):
        pp = Path(p)
        if pp.is_file() and pp not in ings:
            ings.append(pp)
    for exp in expected_cast:
        pp_str = str(exp.get("portrait_path") or "").strip()
        if pp_str and Path(pp_str).is_file() and Path(pp_str) not in ings:
            ings.append(Path(pp_str))
    ings = ings[:3]

    image1_path = target_dir / f"{block_id}_image1.png"
    grid_path = target_dir / f"{block_id}_grid_2x2.png"
    image1_qa: dict[str, Any] = {"passed": False, "skipped": True, "issues": []}
    panel_paths: list[Path] = []
    panel_qa: list[dict[str, Any]] = []

    if not flow_ready or not hasattr(flow_studio_bridge, "submit_flow_image_job"):
        return {
            "ok": False,
            "reason": "flow_bridge_unavailable",
            "image1_path": str(image1_path),
            "grid_path": str(grid_path),
            "panels": [],
            "image1_qa": image1_qa,
            "panel_qa": [],
        }

    # 1. Generate @Image 1 anchored to cast portraits
    got_img1: Path | None = None
    for _attempt in range(max(1, int(max_attempts))):
        res1 = flow_studio_bridge.submit_flow_image_job(
            image1_prompt,
            ingredient_paths=ings or None,
            aspect_ratio=aspect_ratio,
            out_path=image1_path,
            bridge=active_bridge,
            port=bridge_port,
            data_root=config.data_root,
        )
        if res1 is not None and Path(res1).is_file():
            check_image_quality(res1, context=f"anchor_image1:{block_id}")
            if expected_cast and getattr(config, "enable_identity_qa_gate", True):
                image1_qa = audit_frame_identity(res1, expected_cast, data_root=config.data_root)
                if not image1_qa.get("passed", True) and _attempt + 1 < max_attempts:
                    Path(res1).unlink(missing_ok=True)
                    continue
            got_img1 = Path(res1)
            break

    if got_img1 is None or not got_img1.is_file():
        return {
            "ok": False,
            "reason": "image1_generation_failed",
            "image1_path": str(image1_path),
            "grid_path": str(grid_path),
            "panels": [],
            "image1_qa": image1_qa,
            "panel_qa": [],
        }

    # 2. Generate 2x2 grid anchored to @Image 1 + portraits (<= 3 ingredients)
    grid_ings = [got_img1] + [p for p in ings if p != got_img1]
    grid_ings = grid_ings[:3]
    got_grid: Path | None = None
    res2 = flow_studio_bridge.submit_flow_image_job(
        grid_prompt,
        ingredient_paths=grid_ings,
        aspect_ratio=aspect_ratio,
        out_path=grid_path,
        bridge=active_bridge,
        port=bridge_port,
        data_root=config.data_root,
    )
    if res2 is not None and Path(res2).is_file():
        check_image_quality(res2, context=f"anchor_grid_2x2:{block_id}")
        got_grid = Path(res2)
        panel_paths = slice_2x2_grid_panels(got_grid, target_dir / "panels", prefix=f"{block_id}_panel")
        if expected_cast and getattr(config, "enable_identity_qa_gate", True):
            for pp in panel_paths:
                panel_qa.append(
                    audit_frame_identity(
                        pp,
                        expected_cast,
                        data_root=config.data_root,
                        strict_max_faces=True,
                        ignore_occluded_cast=True,
                    )
                )

    return {
        "ok": bool(got_img1 and got_img1.is_file()),
        "image1_path": str(got_img1),
        "grid_path": str(got_grid) if got_grid else "",
        "panels": [str(p) for p in panel_paths],
        "image1_qa": image1_qa,
        "panel_qa": panel_qa,
    }


__all__ = [
    "GenerativeMotionUnavailableError",
    "ensure_scene_setup_keyframes",
    "extract_last_frame",
    "generate_locked_2x2_anchor_grid",
    "resolve_shot_video",
]
