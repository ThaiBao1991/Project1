"""C2 — Lip sync engine: khớp khẩu hình theo từng ngôn ngữ (audio-driven).

Thiết kế:
- Model **audio-driven** (MuseTalk fp16 → Wav2Lip fallback) nên KHÔNG cần bảng viseme
  theo ngôn ngữ — nhưng audio phải chuẩn hóa đúng yêu cầu model (mono, 16 kHz)
  và ngôn ngữ phải có profile TTS phù hợp.
- **Code cấm auto-download**: weight do người dùng tự cấp vào thư mục local;
  thiếu thì raise ``LipSyncWeightsMissing`` với hướng dẫn (không bao giờ tự tải).
- Chạy trong venv AI riêng ``<data_root>/envs/mm_ai`` (torch cu126) qua subprocess,
  không đụng env sherpa chính.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN

# ---------------------------------------------------------------------------
# Cấu hình theo ngôn ngữ
# ---------------------------------------------------------------------------
# sample_rate: rate mà model lip sync yêu cầu (wav2vec2/MuseTalk: 16 kHz mono).
# tts: pipeline TTS được phép dùng cho ngôn ngữ này (KHÔNG pitch-shift giả giọng).
# note: lưu ý phoneme/âm học cho người vận hành.
LANGUAGE_AUDIO_PROFILES: dict[str, dict[str, Any]] = {
    "vi": {
        "language": "vi",
        "sample_rate": 16000,
        "tts": "sherpa_onnx (bac_* presets) | F5-TTS Vietnamese cho trẻ em",
        "note": "âm Việt có thanh điệu — TTS thật, cấm pitch-shift giả giọng trẻ em",
    },
    "en": {
        "language": "en",
        "sample_rate": 16000,
        "tts": "edge-tts en-US-Neural",
        "note": "âm bật hơi nhiều — giữ level đồng nhất trước khi cho model",
    },
    "ja": {
        "language": "ja",
        "sample_rate": 16000,
        "tts": "edge-tts ja-JP-Neural",
        "note": "mora-timed, nhịp nhanh — check duration chặt hơn",
    },
    "ko": {"language": "ko", "sample_rate": 16000, "tts": "edge-tts ko-KR-Neural", "note": ""},
    "zh": {"language": "zh", "sample_rate": 16000, "tts": "edge-tts zh-CN-Neural", "note": "tonal như vi"},
    "fr": {"language": "fr", "sample_rate": 16000, "tts": "edge-tts fr-FR-Neural", "note": ""},
    "es": {"language": "es", "sample_rate": 16000, "tts": "edge-tts es-ES-Neural", "note": ""},
    "de": {"language": "de", "sample_rate": 16000, "tts": "edge-tts de-DE-Neural", "note": ""},
}

# Ngưỡng QA khớp audio↔video
ALIGN_TOLERANCE_SEC: float = 0.25
SHOT_AUDIO_COVER_RATIO: float = 0.85


class LipSyncWeightsMissing(RuntimeError):
    """Weight lip sync chưa được người dùng cấp — KHÔNG tự tải về."""

    reason = "weights_missing"


def get_language_profile(language: str) -> dict[str, Any]:
    """Trả profile theo ngôn ngữ; không nhận dạng được thì trả profile generic."""
    lang = str(language or "vi").strip().lower().replace("_", "-")
    base = lang.split("-")[0]
    if lang in LANGUAGE_AUDIO_PROFILES:
        prof = dict(LANGUAGE_AUDIO_PROFILES[lang])
        prof["language"] = lang.split("-")[0]
        prof["language_tag"] = lang
        return prof
    if base in LANGUAGE_AUDIO_PROFILES:
        prof = dict(LANGUAGE_AUDIO_PROFILES[base])
        prof["language"] = base
        prof["language_tag"] = lang
        prof["known"] = True
        return prof
    return {
        "language": lang or "vi",
        "sample_rate": 16000,
        "tts": "",
        "note": f"ngôn ngữ '{language}' chưa có profile — kiểm tra TTS thủ công",
        "known": False,
    }


def _has_weight_file(directory: Path) -> bool:
    if not directory.is_dir():
        return False
    for p in directory.rglob("*"):
        if p.is_file() and p.suffix.lower() in {".pt", ".pth", ".safetensors", ".onnx", ".ckpt"}:
            return True
    return False


def resolve_lipsync_backend(weights_root: Path | str) -> tuple[str | None, Path | None, str]:
    """Trả (backend, backend_dir, detail).

    - ``musetalk`` nếu ``<root>/musetalk`` hoặc ``<data_root>/models/musetalk`` có weight (fp16, hợp RTX 3050 Ti 4GB).
    - fallback ``wav2lip`` nếu ``<root>/wav2lip`` có weight.
    - Cả hai thiếu → (None, None, hướng dẫn cấp weight). KHÔNG BAO GIỜ tự tải.
    """
    root = Path(weights_root)
    mt_candidates = [root / "musetalk"]
    if root.name.lower() == "lipsync" and root.parent.name.lower() == "models":
        mt_candidates.append(root.parent / "musetalk")
    for mt_dir in mt_candidates:
        if _has_weight_file(mt_dir):
            return "musetalk", mt_dir, f"musetalk weights tại {mt_dir}"
    wl_dir = root / "wav2lip"
    if _has_weight_file(wl_dir):
        return "wav2lip", wl_dir, f"wav2lip weights tại {wl_dir}"
    return (
        None,
        None,
        "thiếu weight lip sync — tự tải từ HuggingFace rồi đặt vào: "
        f"{mt_candidates[0]} (TMElyralab/MuseTalk) hoặc {wl_dir} (camenduru/Wav2Lip). "
        "Code không tự download weight.",
    )


def export_latentsync_kaggle_batch(
    shots_manifest: list[dict[str, Any]],
    out_dir: Path | str,
) -> Path:
    """Export LatentSync 1.6 Kaggle T4x2 cloud batch manifest + starter runner script (zero local VRAM)."""
    dst_dir = Path(out_dir)
    dst_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "engine": "bytedance/LatentSync",
        "version": "1.6",
        "sample_rate": 16000,
        "inference_steps": 20,
        "guidance_scale": 1.5,
        "shots": list(shots_manifest or []),
    }
    manifest_path = dst_dir / "latentsync_batch.json"
    manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    runner_code = '''"""Kaggle Free T4x2 batch runner for ByteDance LatentSync 1.6 (no local GPU needed)."""
import json
import subprocess
from pathlib import Path

BATCH = json.loads(Path("latentsync_batch.json").read_text(encoding="utf-8"))
for item in BATCH.get("shots", []):
    vid = item.get("video_path", "")
    aud = item.get("audio_path", "")
    out = item.get("out_path", "lipsync_out.mp4")
    if not (vid and aud):
        continue
    cmd = [
        "python", "-m", "scripts.inference",
        "--unet_config_path", "configs/unet/stage2.yaml",
        "--inference_ckpt_path", "checkpoints/latentsync_unet.pt",
        "--inference_steps", str(BATCH.get("inference_steps", 20)),
        "--guidance_scale", str(BATCH.get("guidance_scale", 1.5)),
        "--video_path", vid,
        "--audio_path", aud,
        "--video_out_path", out,
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
'''
    (dst_dir / "run_kaggle_latentsync.py").write_text(runner_code, encoding="utf-8")
    return manifest_path


def standardize_audio_for_model(
    src_wav: Path | str,
    out_wav: Path | str,
    *,
    sample_rate: int = 16000,
) -> Path:
    """Ép audio về mono @ sample_rate (yêu cầu wav2vec2/MuseTalk) qua ffmpeg."""
    src = Path(src_wav)
    out = Path(out_wav)
    if not src.is_file():
        raise FileNotFoundError(f"audio không tồn tại: {src}")
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-i",
            str(src),
            "-ac",
            "1",
            "-ar",
            str(int(sample_rate)),
            "-c:a",
            "pcm_s16le",
            str(out),
        ],
        capture_output=True,
    )
    if proc.returncode != 0 or not out.is_file():
        raise RuntimeError(
            f"standardize audio thất bại (rc={proc.returncode}): "
            f"{proc.stderr.decode('utf-8', 'replace')[-400:]}"
        )
    return out


def probe_duration_sec(path: Path | str) -> float:
    proc = subprocess.run(
        [FFPROBE_BIN, "-v", "error", "-show_entries", "format=duration",
         "-of", "json", str(path)],
        capture_output=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe lỗi: {path}")
    data = json.loads(proc.stdout.decode("utf-8", "replace") or "{}")
    return float(data.get("format", {}).get("duration", 0.0) or 0.0)


def build_lipsync_command(
    *,
    python_bin: Path | str,
    runner_script: Path | str,
    video: Path | str,
    audio: Path | str,
    out_mp4: Path | str,
    backend: str,
    weights_root: Path | str,
    language: str = "vi",
) -> list[str]:
    """Xây argv chạy lip sync trong venv mm_ai (subprocess, không import torch ở đây).

    Không chứa bất kỳ flag/cờ nào khuyến khích auto-download — weight chỉ đọc local.
    """
    return [
        str(python_bin),
        str(runner_script),
        "--backend",
        str(backend),
        "--video",
        str(video),
        "--audio",
        str(audio),
        "--out",
        str(out_mp4),
        "--weights-root",
        str(weights_root),
        "--language",
        str(language),
        "--no-download",
    ]


def check_lipsync_alignment(
    video_path: Path | str,
    audio_path: Path | str,
    shots: list[Any] | None = None,
    *,
    language: str = "vi",
    tolerance_sec: float = ALIGN_TOLERANCE_SEC,
) -> dict[str, Any]:
    """C2 QA — khớp khẩu hình/audio: duration audio↔video, phủ audio từng shot, profile ngôn ngữ.

    Trả {ok, issues, language, profile, video_sec, audio_sec}. Không tự sửa — báo để
    render/validate sửa ở nguồn.
    """
    issues: list[str] = []
    profile = get_language_profile(language)
    if not profile.get("known", True):
        issues.append(profile.get("note", "ngôn ngữ chưa có profile"))

    video_sec = audio_sec = 0.0
    try:
        video_sec = probe_duration_sec(video_path)
        audio_sec = probe_duration_sec(audio_path)
    except Exception as exc:
        issues.append(f"không probe được duration ({exc})")
    if video_sec > 0 and audio_sec > 0:
        delta = abs(video_sec - audio_sec)
        if delta > float(tolerance_sec):
            issues.append(
                f"audio {audio_sec:.2f}s lệch video {video_sec:.2f}s "
                f"({delta:.2f}s > {tolerance_sec}s) — khẩu hình sẽ lệch môi"
            )

    checked_shots = 0
    for shot in list(shots or []):
        blocking = str(getattr(shot, "blocking_mode", "") or "").strip().lower()
        spoken = bool(getattr(shot, "spoken_in_flow_prompt", False))
        needs_lip = blocking == "closeup_lipsync" or spoken
        if not needs_lip:
            continue
        checked_shots += 1
        dur = float(getattr(shot, "duration_sec", 0.0) or 0.0)
        a_start = float(getattr(shot, "audio_slice_start", 0.0) or 0.0)
        a_end = float(getattr(shot, "audio_slice_end", 0.0) or 0.0)
        if dur > 0 and (a_end - a_start) < dur * float(SHOT_AUDIO_COVER_RATIO):
            label = str(getattr(shot, "shot_id", "?"))
            issues.append(
                f"{label}: audio_slice {a_start:.2f}–{a_end:.2f}s phủ "
                f"{max(0.0, a_end - a_start):.2f}s < {dur * SHOT_AUDIO_COVER_RATIO:.2f}s "
                f"của shot {dur:.2f}s — môi sẽ ngừng nói giữa chừng"
            )

    return {
        "ok": not issues,
        "status": "pass" if not issues else "fail",
        "language": profile.get("language", language),
        "profile": profile,
        "video_sec": round(video_sec, 3),
        "audio_sec": round(audio_sec, 3),
        "lipsync_shots": checked_shots,
        "issues": issues[:20],
        "detail": (
            f"{checked_shots} shot lipsync, audio {audio_sec:.2f}s / video {video_sec:.2f}s, "
            f"{len(issues)} vấn đề"
        ),
    }


__all__ = [
    "LANGUAGE_AUDIO_PROFILES",
    "ALIGN_TOLERANCE_SEC",
    "LipSyncWeightsMissing",
    "get_language_profile",
    "resolve_lipsync_backend",
    "export_latentsync_kaggle_batch",
    "standardize_audio_for_model",
    "probe_duration_sec",
    "build_lipsync_command",
    "check_lipsync_alignment",
]
