#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Validate file YAML 1 cảnh trước khi render (docs/KICH_BAN_QUY_TRINH.md — Bước 4).

Kiểm tra: schema SceneSpec, zero-narrator, Rule C1 (speaker có mặt), setup_id hợp lệ,
spellcheck tiếng Việt (A6), rubric thoại (A6), coverage khẩu hình CU/OTS/MCU (A1),
cue phụ đề (A6 — warning).

Sử dụng:
  python -X utf8 tools/kich_ban/validate_script.py docs/kich_ban/*.yaml
  python -X utf8 tools/kich_ban/validate_script.py --json docs/kich_ban/sc_01.yaml

Exit: 0 = không lỗi, 1 = có ERROR, 2 = lỗi đọc/cú pháp file.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import yaml  # noqa: E402

# 13 setting_key chuẩn của dự án Thánh Gióng (docs/thanh_giong_90m/03, mục Bối cảnh)
_PROJECT_SETTINGS: frozenset[str] = frozenset(
    {
        "village_home",
        "rice_paddy_field",
        "banyan_gate",
        "forest_hunting_ground",
        "river_duong_bank",
        "village_training_yard",
        "enemy_outpost_night",
        "village_raid_battle",
        "guerrilla_valley",
        "burning_mountain_ring",
        "blood_breakout_pass",
        "duel_scorched_clearing",
        "royal_court_hall",
    }
)


def default_known_settings(bible: Any = None) -> set[str]:
    """Tập setting_key hợp lệ: 13 setting dự án + registry generic + WorldBible (nếu có)."""
    keys: set[str] = set(_PROJECT_SETTINGS)
    try:
        from making_movie import story_engine as _se

        keys |= set(getattr(_se, "_DEFAULT_LOCATIONS", None) or {})
        keys |= set(getattr(_se, "_DEFAULT_LOCATIONS_EN", None) or {})
    except Exception:
        pass
    try:
        from making_movie import shot_director as _sd

        keys |= set(getattr(_sd, "_SETTING_DESC_EN", None) or {})
    except Exception:
        pass
    if bible is not None:
        keys |= {str(k) for k in (getattr(bible, "locations", None) or {})}
    return keys


def _load_scene(path: Path):
    """Đọc YAML → SceneSpec. Trả (scene, None) hoặc (None, thông báo lỗi)."""
    from making_movie.models import SceneSpec

    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        return None, f"không đọc được file: {exc}"
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        return None, f"YAML sai cú pháp: {exc}"
    if not isinstance(data, dict):
        return None, "YAML phải là mapping (kiểu dict) ở cấp trên cùng"
    try:
        return SceneSpec.from_dict(data), None
    except Exception as exc:  # schema không khớp
        return None, f"không nạp được SceneSpec: {exc}"


def validate_scene(
    scene: Any,
    *,
    allow_narration: bool = False,
    min_coverage: float = 0.95,
    allow_voice_override: bool = False,
    known_settings: set[str] | None = None,
    bible: Any = None,
) -> dict[str, Any]:
    """Chấm 1 cảnh → dict {scene_id, errors, warnings, stats}.

    Ngoài các check A1/A6:
      - C5 khung cảnh: setting_key bắt buộc + thuộc danh sách chuẩn, shot không được
        lệch bối cảnh, sub_zone hợp lệ, chain liên cảnh phải có chủ đích.
      - C4 giọng theo độ tuổi: voice_profile_id phải tồn tại và age_group khớp
        độ tuổi nhân vật tại timeline_tick (``allow_voice_override`` hạ xuống warning).
      - C3 nhânật: khi có ``bible``, mọi char_id phải tồn tại trong WorldBible.
    """
    from making_movie.story_engine import rubric_dialogue_lines, spellcheck_vietnamese
    from making_movie.shot_director import audit_dialogue_coverage
    from making_movie.subtitle_engine import (
        build_shot_subtitle_cues,
        validate_subtitle_cues,
    )

    errors: list[str] = []
    warnings: list[str] = []
    sid = str(getattr(scene, "scene_id", "") or "?")

    # C5 — khung cảnh: setting_key bắt buộc + thuộc danh sách chuẩn
    if known_settings is None:
        known_settings = default_known_settings(bible)
    setting = str(getattr(scene, "setting_key", "") or "").strip()
    if not setting:
        errors.append("C5: setting_key rỗng — cảnh không có bối cảnh")
    elif known_settings is not None and setting not in known_settings:
        errors.append(
            f"C5: setting_key '{setting}' không có trong danh sách bối cảnh chuẩn"
        )

    # 1. Zero-narrator (V4.0)
    narration = str(getattr(scene, "narration_text", "") or "").strip()
    if narration:
        msg = f"narration_text không rỗng (zero_narrator_mode): \"{narration[:60]}\""
        (warnings if allow_narration else errors).append(msg)

    cast = {str(c).strip() for c in (getattr(scene, "characters_present", None) or [])}
    setup_ids = {
        str(cs.setup_id)
        for cs in (getattr(scene, "camera_setups", None) or [])
        if str(getattr(cs, "setup_id", "") or "").strip()
    }

    # 2. DialogueTurn — speaker phải có mặt, không được là narrator
    for turn in list(getattr(scene, "dialogue_turns", None) or []):
        t_sp = str(getattr(turn, "speaker_id", "") or "").strip()
        t_text = str(getattr(turn, "text", "") or "").strip()
        t_idx = getattr(turn, "turn_index", "?")
        if t_sp.lower() == "narrator":
            errors.append(f"turn {t_idx}: speaker_id='narrator' (zero_narrator_mode)")
        elif t_sp and t_sp not in cast:
            errors.append(
                f"turn {t_idx}: speaker '{t_sp}' không có trong characters_present (Rule C1)"
            )
        for iss in spellcheck_vietnamese(t_text):
            errors.append(f"turn {t_idx}: {iss}")

    # C4 — giọng nói phải đổi theo độ tuổi tại timeline_tick của cảnh
    tick = int(getattr(scene, "timeline_tick", 0) or 0)
    try:
        from making_movie.audio_engine import (
            _lookup_catalog_profile,
            resolve_character_voice_at_tick,
        )

        for turn in list(getattr(scene, "dialogue_turns", None) or []):
            t_sp = str(getattr(turn, "speaker_id", "") or "").strip()
            t_idx = getattr(turn, "turn_index", "?")
            if not t_sp or t_sp.lower() == "narrator":
                continue
            actual_id = str(getattr(turn, "voice_profile_id", "") or "").strip()
            try:
                expected, _pitch, _speed, _age_stage = resolve_character_voice_at_tick(
                    t_sp, tick
                )
            except Exception as exc:
                warnings.append(f"turn {t_idx}: không resolve được giọng kỳ vọng ({exc})")
                continue
            if not actual_id:
                warnings.append(
                    f"C4: turn {t_idx} thiếu voice_profile_id — sẽ tự resolve theo tuổi "
                    f"(kỳ vọng '{expected.profile_id}' @tick {tick})"
                )
                continue
            actual = _lookup_catalog_profile(actual_id)
            if actual is None:
                errors.append(
                    f"C4: turn {t_idx} voice_profile_id '{actual_id}' không tồn tại trong registry"
                )
                continue
            if actual.age_group != expected.age_group:
                msg = (
                    f"C4: turn {t_idx} giọng '{actual_id}' (age={actual.age_group}) không khớp "
                    f"độ tuổi của '{t_sp}' tại tick {tick} (kỳ vọng age={expected.age_group}, "
                    f"profile '{expected.profile_id}')"
                )
                (warnings if allow_voice_override else errors).append(msg)
    except ImportError:
        warnings.append("C4: audio_engine không import được — bỏ qua kiểm tra giọng tuổi")

    # 3. Shots — id, setup, cast, chính tả
    seen_ids: set[str] = set()
    shots = list(getattr(scene, "shots", None) or [])
    for shot in shots:
        label = str(getattr(shot, "shot_id", "?"))
        if label in seen_ids:
            errors.append(f"{label}: shot_id trùng lặp")
        seen_ids.add(label)
        if sid != "?" and not label.startswith(sid):
            errors.append(f"{label}: shot_id phải bắt đầu bằng scene_id '{sid}'")
        setup_id = str(getattr(shot, "setup_id", "") or "").strip()
        if setup_id and setup_id not in setup_ids:
            errors.append(f"{label}: setup_id '{setup_id}' không tồn tại trong camera_setups")
        s_sp = str(getattr(shot, "speaker_id", "") or "").strip()
        blocking = str(getattr(shot, "blocking_mode", "") or "").strip()
        shot_cast = {str(c).strip() for c in (getattr(shot, "characters_present", None) or [])}
        if s_sp and s_sp.lower() == "narrator":
            errors.append(f"{label}: speaker_id='narrator' (zero_narrator_mode)")
        elif (
            s_sp
            and blocking != "listener_reaction"
            and shot_cast
            and s_sp not in shot_cast
        ):
            errors.append(f"{label}: người nói '{s_sp}' không có trong shot.characters_present")
        text = str(getattr(shot, "dialogue_text", "") or "").strip()
        for iss in spellcheck_vietnamese(text):
            errors.append(f"{label}: {iss}")

        # C2 — khẩu hình: shot lipsync phải có audio phủ đủ thời lượng shot,
        # shot spoken phải thực sự có lời thoại để khớp môi.
        blocking = str(getattr(shot, "blocking_mode", "") or "").strip().lower()
        spoken_flag = bool(getattr(shot, "spoken_in_flow_prompt", False))
        if blocking == "closeup_lipsync" or spoken_flag:
            dur_c2 = float(getattr(shot, "duration_sec", 0.0) or 0.0)
            a_start = float(getattr(shot, "audio_slice_start", 0.0) or 0.0)
            a_end = float(getattr(shot, "audio_slice_end", 0.0) or 0.0)
            if dur_c2 > 0 and (a_end - a_start) < dur_c2 * 0.85:
                errors.append(
                    f"C2: {label}: audio_slice {a_start:.2f}–{a_end:.2f}s không phủ "
                    f"shot {dur_c2:.2f}s (>=85%) — khẩu hình sẽ lệch môi"
                )
            if spoken_flag and not text:
                errors.append(
                    f"C2: {label}: spoken_in_flow_prompt=true nhưng dialogue_text rỗng"
                )

    # C5 — shot không được lệch bối cảnh, sub_zone hợp lệ, chain liên cảnh có chủ đích
    scene_zones = {
        str(getattr(z, "sub_zone_id", z) or "").strip()
        for z in (getattr(scene, "sub_zones", None) or [])
    }
    for sh_i, shot in enumerate(shots):
        label = str(getattr(shot, "shot_id", "?"))
        shot_setting = str(getattr(shot, "setting_key", "") or "").strip()
        if shot_setting and setting and shot_setting != setting:
            errors.append(
                f"C5: {label}: setting_key '{shot_setting}' lệch bối cảnh cảnh '{setting}'"
            )
        zid = str(getattr(shot, "sub_zone_id", "") or "").strip()
        if zid and scene_zones and zid not in scene_zones:
            errors.append(
                f"C5: {label}: sub_zone_id '{zid}' không thuộc sub_zones của cảnh "
                f"{sorted(scene_zones)}"
            )
        if sh_i == 0 and bool(getattr(shot, "chain_from_prev_last_frame", False)):
            warnings.append(
                f"C5: {label}: shot đầu cảnh có chain_from_prev_last_frame=true — "
                f"kéo frame từ cảnh trước, phải có chủ đích (transition_kind)"
            )

    # C3 — nhân vật phải tồn tại trong WorldBible (khi có bible)
    if bible is not None:
        bible_chars = {
            str(k) for k in (getattr(bible, "characters", None) or {}).keys()
        }
        if bible_chars:
            for c in sorted(cast):
                if c not in bible_chars:
                    errors.append(f"C3: char_id '{c}' không có trong WorldBible")

    # 4. Rubric thoại (A6) — tốc độ đọc, trùng lặp
    rub = rubric_dialogue_lines([scene])
    errors.extend(f"rubric: {e}" for e in (rub.get("errors") or []))
    warnings.extend(f"rubric: {w}" for w in (rub.get("warnings") or []))

    # 5. Coverage khẩu hình (A1)
    cov = audit_dialogue_coverage([scene], min_ratio=float(min_coverage))
    if not cov.get("ok", True):
        missing = ", ".join(cov.get("missing") or []) or "n/a"
        errors.append(
            f"coverage: {cov.get('detail')} — shot thiếu cận: {missing}"
        )

    # 6. Cue phụ đề (A6) — warning
    try:
        cues = build_shot_subtitle_cues(
            [scene], [max(0.05, float(getattr(scene, "target_duration_sec", 1.0) or 1.0))]
        )
        for iss in validate_subtitle_cues(cues):
            warnings.append(f"cue: {iss}")
    except Exception as exc:
        warnings.append(f"cue: không build được cue ({exc})")

    # 7. Thời lượng shot vs cảnh
    shot_sum = sum(
        max(0.0, float(getattr(sh, "duration_sec", 0.0) or 0.0)) for sh in shots
    )
    target = float(getattr(scene, "target_duration_sec", 0.0) or 0.0)
    if shots and target > 0 and abs(shot_sum - target) / target > 0.25:
        warnings.append(
            f"tổng duration_sec của shot = {shot_sum:.1f}s lệch >25% target {target:.1f}s"
        )

    return {
        "scene_id": sid,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "shots": len(shots),
            "dialogue_shots": int(cov.get("total_dialogue_shots", 0)),
            "coverage": float(cov.get("ratio", 1.0)),
            "rubric_score": int(rub.get("score", 100)),
            "target_duration_sec": target,
            "shot_duration_sec": round(shot_sum, 2),
        },
    }


def collect_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for p in paths:
        path = Path(p)
        if path.is_dir():
            files.extend(
                sorted(
                    f
                    for f in path.glob("*.yaml")
                    if not f.name.upper().startswith("TEMPLATE")
                )
            )
        elif path.is_file():
            files.append(path)
        else:
            # glob pattern — dùng glob.glob chuẩn vì pathlib (3.14) cấm pattern tuyệt đối
            import glob as _glob

            matches = sorted(Path(m) for m in _glob.glob(p))
            if not matches:
                raise FileNotFoundError(f"Không tìm thấy: {p}")
            files.extend(m for m in matches if m.is_file())
    # loại trùng, giữ thứ tự
    uniq: list[Path] = []
    seen: set[Path] = set()
    for f in files:
        rp = f.resolve()
        if rp not in seen:
            seen.add(rp)
            uniq.append(f)
    return uniq


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="validate_script.py",
        description="Validate file YAML 1 cảnh (schema + A1/A6 gates).",
    )
    p.add_argument("paths", nargs="+", help="file .yaml, thư mục, hoặc glob")
    p.add_argument("--json", action="store_true", help="in kết quả JSON")
    p.add_argument(
        "--allow-narration",
        action="store_true",
        help="hạ narration_text từ ERROR xuống WARNING",
    )
    p.add_argument(
        "--min-coverage",
        type=float,
        default=0.95,
        help="ngưỡng % shot thoại trên setup cận (mặc định 0.95)",
    )
    p.add_argument(
        "--allow-voice-override",
        action="store_true",
        help="hạ lỗi C4 (giọng không khớp độ tuổi) xuống warning",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        files = collect_files(args.paths)
    except FileNotFoundError as exc:
        print(f"LỖ: {exc}", file=sys.stderr)
        return 2
    if not files:
        print("Không có file .yaml nào để validate.", file=sys.stderr)
        return 2

    results: list[dict[str, Any]] = []
    parse_failed = False
    for f in files:
        scene, err = _load_scene(f)
        if scene is None:
            parse_failed = True
            results.append(
                {"scene_id": f.stem, "file": str(f), "errors": [err], "warnings": [], "stats": {}}
            )
            continue
        r = validate_scene(
            scene,
            allow_narration=args.allow_narration,
            min_coverage=args.min_coverage,
            allow_voice_override=args.allow_voice_override,
        )
        r["file"] = str(f)
        results.append(r)

    n_err = sum(len(r["errors"]) for r in results)
    n_warn = sum(len(r["warnings"]) for r in results)

    if args.json:
        print(
            json.dumps(
                {
                    "ok": n_err == 0 and not parse_failed,
                    "files": len(results),
                    "errors": n_err,
                    "warnings": n_warn,
                    "results": results,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        for r in results:
            st = r.get("stats") or {}
            status = "FAIL" if r["errors"] else "OK  "
            head = f"[{status}] {r['scene_id']}"
            if st:
                head += (
                    f" — {st.get('shots', 0)} shot, {st.get('dialogue_shots', 0)} thoại,"
                    f" coverage {float(st.get('coverage', 1.0)):.0%},"
                    f" rubric {st.get('rubric_score', 100)}/100"
                )
            print(head)
            for e in r["errors"]:
                print(f"    ERROR: {e}")
            for w in r["warnings"]:
                print(f"    WARN : {w}")
        print(
            f"\nTổng: {len(results)} file | {n_err} lỗi | {n_warn} cảnh báo"
            + (" | EXIT 1" if n_err else " | EXIT 0")
        )

    if parse_failed:
        return 2
    return 1 if n_err else 0


if __name__ == "__main__":
    raise SystemExit(main())
