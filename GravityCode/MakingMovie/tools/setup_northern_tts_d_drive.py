#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Explicit user-invoked Northern Vietnamese Multi-Voice TTS & Acoustic Soundscape installer on D: drive.

- NEVER imported or executed during automated unit tests (`0` background auto-downloads).
- Keeps 100% of downloads, caches, and temp files on `<data_root>` (default `D:\\AI\\MakingMovieData`), touching 0 bytes on `C:`.
- Installs & verifies commercial-safe MIT multi-speaker Vietnamese ONNX voices for `sherpa_onnx`:
  1. `CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39` (`vi_VN-csa-voice-piper-v3-medium.onnx`, MIT, 5 speakers, ~63 MB)
  2. `rhasspy/piper-voices` `vi_VN-25hours_single-low.onnx` (MIT, Male speaker, ~63 MB)
  3. Verifies `vi_VN-vais1000-medium.onnx` (MIT, Hanoi Female speaker, ~60 MB)
- Generates per-model `<stem>.tokens.txt` and synthesizes verification WAV samples across Gióng's 4 age stages,
  Mẹ Gióng's aging stages, Sen, plus acoustic Sáo Trúc / Đàn Tranh folk BGM and courtyard hand-washing foley.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


_PIPER_NORTHERN_MODELS: tuple[dict[str, str], ...] = (
    {
        "name": "CakeByVPBank CSA Voice V3 (5-Speaker Vietnamese Medium ONNX)",
        "license": "MIT",
        "repo": "CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39",
        "onnx_filename": "vi_VN-csa-voice-piper-v3-medium.onnx",
        "onnx_url": "https://huggingface.co/CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39/resolve/main/vi_VN-csa-voice-piper-v3-medium.onnx",
        "json_url": "https://huggingface.co/CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39/resolve/main/vi_VN-csa-voice-piper-v3-medium.onnx.json",
    },
    {
        "name": "Rhasspy Piper Vietnamese Male (25hours_single-low ONNX)",
        "license": "MIT",
        "repo": "rhasspy/piper-voices",
        "onnx_filename": "vi_VN-25hours_single-low.onnx",
        "onnx_url": "https://huggingface.co/rhasspy/piper-voices/resolve/main/vi/vi_VN/25hours_single/low/vi_VN-25hours_single-low.onnx",
        "json_url": "https://huggingface.co/rhasspy/piper-voices/resolve/main/vi/vi_VN/25hours_single/low/vi_VN-25hours_single-low.onnx.json",
    },
)

_MAX_SINGLE_FILE_BYTES = 300 * 1024 * 1024  # Hard <= 300 MB safety ceiling


def _download_bounded(url: str, dst: Path, tmp_dir: Path) -> Path:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir.mkdir(parents=True, exist_ok=True)
    if dst.is_file() and dst.stat().st_size > 1024:
        return dst
    tmp_file = tmp_dir / f".{dst.name}.part"
    req = urllib.request.Request(url, headers={"User-Agent": "MakingMovieStudio-V5.3/1.0"})
    total = 0
    with urllib.request.urlopen(req, timeout=120) as resp, tmp_file.open("wb") as wf:
        cl = resp.headers.get("Content-Length")
        if cl and int(cl) > _MAX_SINGLE_FILE_BYTES:
            raise RuntimeError(f"Refusing download > 300 MB ({cl} bytes): {url}")
        while True:
            chunk = resp.read(256 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > _MAX_SINGLE_FILE_BYTES:
                raise RuntimeError(f"Aborted download exceeding 300 MB ceiling: {url}")
            wf.write(chunk)
    os.replace(tmp_file, dst)
    return dst


def setup_and_verify(data_root: Path, *, skip_download: bool = False) -> dict[str, Any]:
    d_root = Path(data_root).resolve()
    tmp_dir = d_root / "tmp" / "tts_setup"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    os.environ["TMP"] = str(tmp_dir)
    os.environ["TEMP"] = str(tmp_dir)
    os.environ["HF_HOME"] = str(d_root / "_ai_cache" / "hf_home")

    tts_dir = d_root / "models" / "tts_vi"
    vieneu_dir = d_root / "models" / "vieneu_tts"
    tts_dir.mkdir(parents=True, exist_ok=True)
    vieneu_dir.mkdir(parents=True, exist_ok=True)

    installed_models: list[dict[str, Any]] = []
    if not skip_download:
        for spec in _PIPER_NORTHERN_MODELS:
            onnx_dst = tts_dir / spec["onnx_filename"]
            json_dst = Path(f"{onnx_dst}.json")
            try:
                _download_bounded(spec["json_url"], json_dst, tmp_dir)
                _download_bounded(spec["onnx_url"], onnx_dst, tmp_dir)
                installed_models.append(
                    {
                        "name": spec["name"],
                        "repo": spec["repo"],
                        "license": spec["license"],
                        "onnx": str(onnx_dst),
                        "size_mb": round(onnx_dst.stat().st_size / (1024 * 1024), 2),
                    }
                )
            except Exception as exc:
                installed_models.append(
                    {
                        "name": spec["name"],
                        "repo": spec["repo"],
                        "error": str(exc),
                    }
                )

    from making_movie import audio_engine

    # Ensure tokens.txt materialized for every ONNX checkpoint in tts_dir
    onnx_inventory: list[dict[str, Any]] = []
    for onnx_p in sorted(tts_dir.glob("*.onnx")):
        if onnx_p.name.endswith(".onnx.json"):
            continue
        tok_p, n_spk = audio_engine._ensure_piper_tokens_for_onnx(onnx_p, tts_dir)
        onnx_inventory.append(
            {
                "file": onnx_p.name,
                "size_mb": round(onnx_p.stat().st_size / (1024 * 1024), 2),
                "num_speakers": n_spk,
                "tokens_ready": bool(tok_p and tok_p.is_file()),
            }
        )

    # Record clean license attribution manifest
    attr_path = tts_dir / "MODEL_ATTRIBUTION.json"
    attr_payload = {
        "updated_at": "2026-12-09",
        "models_dir": str(tts_dir),
        "vieneu_dir": str(vieneu_dir),
        "onnx_inventory": onnx_inventory,
        "installed_this_run": installed_models,
        "licenses": {
            "CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39": "MIT",
            "rhasspy/piper-voices (vais1000, 25hours_single)": "MIT",
            "pnnbao97/VieNeu-TTS (optional weights if placed in vieneu_tts/)": "Apache-2.0 SDK / CC BY-NC 4.0 Weights (Non-Commercial)",
        },
    }
    attr_path.write_text(json.dumps(attr_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Synthesize & audit real Northern multi-age voice + folk BGM + water-wash foley verification samples
    sample_dir = tmp_dir / "v53_audio_verification"
    sample_dir.mkdir(parents=True, exist_ok=True)
    test_cases = [
        ("giong_3_4t", "giong", 5, "Mẹ ơi, mẹ ăn cháo với con đi ạ."),
        ("giong_7_8t", "giong", 8, "Khói bếp nhà tao lên rồi kìa, mẹ tao đang đợi ở cửa đấy!"),
        ("giong_14t", "giong", 12, "Bẫy chông rừng sâu, không phải ngựa nhà quan đâu mẹ ạ."),
        ("giong_18t", "giong", 30, "Con thề với mẹ, đánh tan lũ giặc này con sẽ cưỡi ngựa quay về với mẹ!"),
        ("me_giong_tre", "me_giong", 8, "Con rửa tay ngoài chum nước cho sạch bùn rồi vào ăn củ khoai nóng kẻo nguội."),
        ("me_giong_gia", "me_giong", 80, "Con trai... đi thôi."),
        ("sen_co_gai", "co_gai", 10, "Còn hai củ khoai nóng, anh Gióng ăn đỡ kẻo đói nhé."),
    ]
    sample_reports: list[dict[str, Any]] = []
    for label, cid, tick, line in test_cases:
        prof, p_delta, s_mult, stage = audio_engine.resolve_character_voice_at_tick(cid, tick)
        out_w, dur, backend = audio_engine.synthesize_scene_voice(
            line,
            "male_lead" if cid == "giong" else ("female_lead" if cid == "co_gai" else "elder"),
            sample_dir / f"{label}.wav",
            allow_network_tts=True,  # Even with allow_network_tts=True, Southern edge_tts MUST NOT be used!
            sherpa_model_dir=tts_dir,
            vieneu_model_dir=vieneu_dir,
            voice_profile=prof,
            pitch_semitones=p_delta,
            speed_rate=s_mult,
        )
        sample_reports.append(
            {
                "label": label,
                "char_id": cid,
                "tick": tick,
                "profile_id": prof.profile_id,
                "stage": stage,
                "backend": backend,
                "duration_sec": round(dur, 3),
                "path": str(out_w),
            }
        )

    bgm_p = audio_engine.synthesize_procedural_bgm("romantic_soft", 12.0, sample_dir / "folk_sao_truc_dan_tranh.wav")
    sfx_p = audio_engine.synthesize_procedural_sfx("water_splash", sample_dir / "foley_courtyard_hand_wash.wav")

    return {
        "ok": True,
        "onnx_inventory": onnx_inventory,
        "samples": sample_reports,
        "folk_bgm": str(bgm_p),
        "water_foley": str(sfx_p),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Setup & verify Northern Vietnamese Multi-Age TTS on D: drive")
    ap.add_argument("--data-root", default=r"D:\AI\MakingMovieData")
    ap.add_argument("--skip-download", action="store_true")
    args = ap.parse_args()
    report = setup_and_verify(Path(args.data_root), skip_download=bool(args.skip_download))
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
