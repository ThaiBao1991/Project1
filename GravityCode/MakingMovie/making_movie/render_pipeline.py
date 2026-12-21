"""Hardware-guarded episode render pipeline and lossless Marathon stitcher."""

from __future__ import annotations

import base64
import dataclasses
import hashlib
import importlib
import inspect
import io
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.request
import uuid
import wave
from pathlib import Path
from typing import Any, Callable

import numpy as np
from PIL import Image
from mywork_shared import (
    GPUMutex,
    check_disk_headroom,
    extract_qa_frames,
    measure_duration_sec,
)
from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN, MediaWaterfall

from making_movie import audio_engine, lip_sync_engine, subtitle_engine
from making_movie.models import (
    DEFAULT_DATA_ROOT,
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    RenderJobResult,
    ResolutionProfile,
    SceneSpec,
    SceneTier,
    ShotSpec,
    StoryMemory,
    SubtitleStyleName,
    VoiceRegion,
    VoiceRole,
    VoiceStateSnapshot,
    WorldBible,
    atomic_write_json,
    episode_dir,
    get_resolution_dims,
    project_dir,
    read_json,
    utc_now_iso,
)
from making_movie.presets import get_preset


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _clamp_threads(threads: int) -> int:
    return max(1, min(6, int(threads)))


def _parse_rate(rate_str: Any) -> float:
    text = str(rate_str or "").strip()
    if not text:
        return 0.0
    if "/" in text:
        num_s, den_s = text.split("/", 1)
        try:
            num = float(num_s)
            den = float(den_s)
            return num / den if den > 0.0 else 0.0
        except ValueError:
            return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def _probe_stream_info(media_path: Path) -> dict[str, Any]:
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
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=45,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"ffprobe failed (rc={proc.returncode}) on {media_path}: {proc.stderr.strip()}"
        )
    payload = json.loads(proc.stdout or "{}")
    streams = payload.get("streams") or []
    fmt = payload.get("format") or {}

    v_stream = next(
        (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"),
        None,
    )
    a_stream = next(
        (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "audio"),
        None,
    )
    duration_raw = fmt.get("duration") or (v_stream or {}).get("duration") or 0.0
    try:
        duration_sec = max(0.0, float(duration_raw))
    except (TypeError, ValueError):
        duration_sec = 0.0

    r_fps_str = str((v_stream or {}).get("r_frame_rate") or "")
    avg_fps_str = str((v_stream or {}).get("avg_frame_rate") or "")
    fps = _parse_rate(avg_fps_str) or _parse_rate(r_fps_str)

    return {
        "duration_sec": duration_sec,
        "has_video": v_stream is not None,
        "video_codec": str((v_stream or {}).get("codec_name") or ""),
        "video_profile": str((v_stream or {}).get("profile") or ""),
        "pix_fmt": str((v_stream or {}).get("pix_fmt") or ""),
        "width": int((v_stream or {}).get("width") or 0),
        "height": int((v_stream or {}).get("height") or 0),
        "r_frame_rate": r_fps_str,
        "avg_frame_rate": avg_fps_str,
        "fps": fps,
        "time_base": str((v_stream or {}).get("time_base") or ""),
        "has_audio": a_stream is not None,
        "audio_codec": str((a_stream or {}).get("codec_name") or ""),
        "sample_rate": int((a_stream or {}).get("sample_rate") or 0),
        "channels": int((a_stream or {}).get("channels") or 0),
    }


def _is_canonical_video(
    info: dict[str, Any], target_w: int, target_h: int, target_fps: int
) -> bool:
    if not info.get("has_video"):
        return False
    if str(info.get("video_codec", "")).lower() != "h264":
        return False
    if str(info.get("video_profile", "")).lower() != "high":
        return False
    if str(info.get("pix_fmt", "")).lower() != "yuv420p":
        return False
    if int(info.get("width", 0)) != target_w or int(info.get("height", 0)) != target_h:
        return False
    r_fps_str = str(info.get("r_frame_rate", ""))
    if r_fps_str != f"{target_fps}/1":
        return False
    r_fps = _parse_rate(r_fps_str)
    avg_fps = _parse_rate(info.get("avg_frame_rate")) or r_fps
    if abs(r_fps - float(target_fps)) > 0.05:
        return False
    if abs(avg_fps - float(target_fps)) > 0.5:
        return False
    if str(info.get("time_base", "")) != "1/15360":
        return False
    return True


def _is_canonical_episode_stream(
    info: dict[str, Any], target_w: int, target_h: int, target_fps: int
) -> bool:
    if not _is_canonical_video(info, target_w, target_h, target_fps):
        return False
    if not info.get("has_audio"):
        return False
    if str(info.get("audio_codec", "")).lower() != "aac":
        return False
    if int(info.get("sample_rate", 0)) != 44100:
        return False
    if int(info.get("channels", 0)) != 2:
        return False
    return True


def _normalize_ffmpeg_cmd(cmd: list[str], threads: int) -> list[str]:
    out = [str(part) for part in cmd]
    if not out or Path(out[0]).name.lower() not in {"ffmpeg", "ffmpeg.exe"}:
        out = [FFMPEG_BIN, *out]
    if "-threads" not in out:
        out = [out[0], "-threads", str(_clamp_threads(threads)), *out[1:]]
    return out


def encode_with_nvenc_or_cpu(
    ffmpeg_args_builder: Callable[[list[str]], list[str]],
    *,
    prefer_nvenc: bool = True,
    threads: int = 4,
    cpu_preset: str = "veryfast",
    cpu_crf: str = "22",
) -> str:
    """Run FFmpeg encode preferring h264_nvenc under GPUMutex, falling back to libx264."""
    t_clamped = _clamp_threads(threads)
    nvenc_args = [
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p4",
        "-cq",
        "22",
        "-profile:v",
        "high",
        "-pix_fmt",
        "yuv420p",
    ]
    cpu_args = [
        "-c:v",
        "libx264",
        "-preset",
        str(cpu_preset or "veryfast"),
        "-crf",
        str(cpu_crf or "22"),
        "-profile:v",
        "high",
        "-pix_fmt",
        "yuv420p",
    ]

    if prefer_nvenc:
        nv_cmd = _normalize_ffmpeg_cmd(ffmpeg_args_builder(nvenc_args), t_clamped)
        try:
            with GPUMutex(
                "making_movie_render", timeout_sec=180.0, evict_ollama_first=True
            ):
                proc = subprocess.run(
                    nv_cmd,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    creationflags=_creationflags(),
                    timeout=1800,
                )
            if proc.returncode == 0:
                return "h264_nvenc"
        except Exception:
            pass

    cpu_cmd = _normalize_ffmpeg_cmd(ffmpeg_args_builder(cpu_args), t_clamped)
    proc = subprocess.run(
        cpu_cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=1800,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"FFmpeg libx264 encode failed (rc={proc.returncode}): {proc.stderr[-1200:]}"
        )
    return "libx264"


def _write_concat_list(paths: list[Path], out_txt: Path) -> Path:
    lines = [
        "file '" + p.resolve().as_posix().replace("'", "'\\''") + "'"
        for p in paths
    ]
    out_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_txt


def _emit_progress(
    progress_cb: Callable[[str, float], None] | None,
    message: str,
    fraction: float,
) -> None:
    if progress_cb is not None:
        progress_cb(message, max(0.0, min(1.0, float(fraction))))


_PROMPT_DUR_RE = re.compile(r"\((\d+(?:\.\d+)?)s\)")
_RICH_BASE_CACHE: dict[tuple[int, int, int, str], np.ndarray] = {}


def _synthesize_rich_base_image(
    width: int,
    height: int,
    *,
    seed: int = 2026,
    ingredient_b64: str = "",
) -> np.ndarray:
    """Build a rich 3D-textured RGB uint8 array (optionally from ingredient_b64)."""
    ing_hash = (
        hashlib.blake2b(ingredient_b64.encode("ascii", errors="ignore"), digest_size=8).hexdigest()
        if ingredient_b64
        else ""
    )
    cache_key = (int(width), int(height), int(seed), ing_hash)
    cached = _RICH_BASE_CACHE.get(cache_key)
    if cached is not None:
        return cached

    out_arr: np.ndarray | None = None
    if ingredient_b64:
        try:
            raw = base64.b64decode(ingredient_b64, validate=False)
            with Image.open(io.BytesIO(raw)) as im:
                rgb = im.convert("RGB").resize((width, height), Image.Resampling.LANCZOS)
                arr = np.asarray(rgb, dtype=np.float32)
                # Blend subtle multi-frequency micro-detail so smooth portraits remain QA-rich
                xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
                ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
                detail = (
                    8.0 * np.sin(xs * 220.0 + ys * 160.0)
                    + 6.0 * np.cos(xs * 390.0 - ys * 290.0)
                )
                out_arr = np.clip(np.rint(arr + detail[..., None]), 0, 255).astype(np.uint8)
        except Exception:
            out_arr = None

    if out_arr is None:
        xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
        ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
        phase = (seed % 17) * 0.37
        base = 0.5 * np.sin(xs * 8.0 + ys * 5.0 + phase) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
        subj = np.exp(-(((xs - 0.50) ** 2) / 0.14 + ((ys - 0.38) ** 2) / 0.16))
        folds = np.tanh(24.0 * np.sin(xs * 145.0 + ys * 105.0 + phase)) * subj
        fine = (
            0.55 * np.sin(xs * 520.0 + ys * 390.0)
            + 0.45 * np.cos(xs * 770.0 - ys * 610.0)
        ) * (0.35 + 1.25 * subj)
        rng = np.random.default_rng(int(seed) & 0xFFFFFFFF)
        grain = rng.normal(0.0, 18.0, size=(height, width)).astype(np.float32) * (0.30 + 1.50 * subj)
        r = 95.0 + 55.0 * base + 105.0 * folds + 36.0 * fine + grain
        g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0 + phase) + 92.0 * folds + 34.0 * fine + grain
        b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0 + phase) + 98.0 * folds + 36.0 * fine + grain
        out_arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)

    if len(_RICH_BASE_CACHE) >= 16:
        _RICH_BASE_CACHE.pop(next(iter(_RICH_BASE_CACHE)))
    _RICH_BASE_CACHE[cache_key] = out_arr
    return out_arr


def _render_nonrigid_mock_clip(
    out_mp4: Path,
    *,
    width: int = 640,
    height: int = 360,
    fps: int = 20,
    duration_sec: float = 4.0,
    seed: int = 2026,
    ingredient_b64: str = "",
) -> Path:
    """Generate a fast non-rigid animated MP4 passing check_video_segment_quality + check_non_rigid_video_motion."""
    w = max(320, int(width))
    h = max(180, int(height))
    fps_i = max(12, int(fps))
    n_frames = max(18, int(round(max(1.0, float(duration_sec)) * fps_i)))

    arr0 = _synthesize_rich_base_image(w, h, seed=seed, ingredient_b64=ingredient_b64).astype(np.float32)
    yy, xx = np.meshgrid(
        np.arange(h, dtype=np.float32),
        np.arange(w, dtype=np.float32),
        indexing="ij",
    )

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-threads",
        "2",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{w}x{h}",
        "-r",
        str(fps_i),
        "-i",
        "pipe:0",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        creationflags=_creationflags(),
    )
    assert proc.stdin is not None
    try:
        # Compute 1 seamless periodic cycle (2*pi) and repeat frames cleanly for fast mock generation
        period_frames = min(n_frames, 10)
        cycle_bytes: list[bytes] = []
        two_pi = 2.0 * math.pi
        for i in range(period_frames):
            t = (i / float(period_frames)) * two_pi
            dx = 12.0 * np.sin(yy * 0.035 + t) * np.cos(xx * 0.025 - t)
            dy = 10.0 * np.cos(xx * 0.030 + t)
            sx = np.clip(np.rint(xx + dx).astype(np.int32), 0, w - 1)
            sy = np.clip(np.rint(yy + dy).astype(np.int32), 0, h - 1)
            frame = arr0[sy, sx]
            wave = (20.0 * np.sin(xx * 0.05 + yy * 0.05 + t))[..., None]
            rgb_u8 = np.clip(np.rint(frame + wave), 0, 255).astype(np.uint8)
            cycle_bytes.append(rgb_u8.tobytes())
        for i in range(n_frames):
            proc.stdin.write(cycle_bytes[i % period_frames])
    finally:
        try:
            proc.stdin.close()
        except OSError:
            pass
    _, err = proc.communicate(timeout=60)
    if proc.returncode != 0 or not out_mp4.is_file() or out_mp4.stat().st_size <= 0:
        raise RuntimeError(
            f"Mock non-rigid clip generation failed (rc={proc.returncode}): "
            f"{(err or b'').decode('utf-8', errors='replace')[-600:]}"
        )
    return out_mp4


class LocalMockFlowWorker:
    """In-process mock Google Flow worker attached to FlowStudioBridge on 127.0.0.1."""

    def __init__(
        self,
        *,
        bridge: Any | None = None,
        port: int = 5695,
        slot_id: str = "slot_1",
        bridge_token: str | None = None,
        data_root: Path | str | None = None,
        width: int = 640,
        height: int = 360,
        fps: int = 20,
        default_duration_sec: float = 4.0,
        poll_interval: float = 0.04,
        start_bridge_if_needed: bool = True,
    ) -> None:
        self._passed_bridge = bridge
        self._port = int(port)
        self.slot_id = str(slot_id or "slot_1").strip() or "slot_1"
        self._bridge_token = bridge_token
        self._data_root = Path(data_root) if data_root is not None else None
        self.width = int(width)
        self.height = int(height)
        self.fps = int(fps)
        self.default_duration_sec = float(default_duration_sec)
        self.poll_interval = max(0.01, float(poll_interval))
        self._start_bridge_if_needed = bool(start_bridge_if_needed)

        self.bridge: Any | None = None
        self._owns_bridge = False
        self._token = ""
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None
        self.jobs_completed = 0

    def _post_json(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        assert self.bridge is not None
        url = f"http://127.0.0.1:{self.bridge.port}{path}"
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Content-Type": "application/json",
                "X-MakingMovie-Bridge": self._token,
                "Connection": "close",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw else {}

    def start(self) -> LocalMockFlowWorker:
        if self._thread is not None and self._thread.is_alive():
            return self

        flow_studio_bridge = importlib.import_module("making_movie.flow_studio_bridge")
        if self._passed_bridge is not None:
            self.bridge = self._passed_bridge
            self._owns_bridge = False
            if not self.bridge.is_running:
                self.bridge.start()
        else:
            active = flow_studio_bridge.get_active_flow_bridge()
            if active is not None and active.is_running and (
                self._port in (0, active.port)
            ):
                self.bridge = active
                self._owns_bridge = False
            elif self._start_bridge_if_needed:
                self.bridge = flow_studio_bridge.FlowStudioBridge(
                    port=self._port,
                    bridge_token=self._bridge_token,
                    data_root=self._data_root or DEFAULT_DATA_ROOT,
                )
                self.bridge.start()
                self._owns_bridge = True
            else:
                raise RuntimeError("No running FlowStudioBridge available for LocalMockFlowWorker.")

        self._token = str(self.bridge.token)
        self._stop_event.clear()
        # Immediate heartbeat registration so submit_flow_video_job sees healthy slot immediately
        self._post_json("/api/flow/heartbeat", {"slot_id": self.slot_id})

        self._thread = threading.Thread(
            target=self._run_loop,
            name=f"LocalMockFlowWorker-{self.slot_id}",
            daemon=True,
        )
        self._thread.start()
        return self

    def _run_loop(self) -> None:
        seed_counter = 2026
        while not self._stop_event.is_set():
            try:
                hb = self._post_json("/api/flow/heartbeat", {"slot_id": self.slot_id})
                job = hb.get("job") if isinstance(hb, dict) else None
                if isinstance(job, dict) and job.get("job_id"):
                    seed_counter += 17
                    prompt = str(job.get("prompt") or "")
                    dur_m = _PROMPT_DUR_RE.search(prompt)
                    dur = (
                        max(1.2, min(6.0, float(dur_m.group(1))))
                        if dur_m
                        else self.default_duration_sec
                    )
                    aspect = str(job.get("aspect_ratio") or "16:9")
                    w, h = self.width, self.height
                    if aspect == "9:16" and w > h:
                        w, h = h, w

                    with tempfile.TemporaryDirectory(prefix="mm_mock_flow_") as td:
                        clip_mp4 = Path(td) / "mock_shot.mp4"
                        _render_nonrigid_mock_clip(
                            clip_mp4,
                            width=w,
                            height=h,
                            fps=self.fps,
                            duration_sec=dur,
                            seed=seed_counter,
                            ingredient_b64=str(job.get("ingredient_b64") or ""),
                        )
                        video_b64 = base64.b64encode(clip_mp4.read_bytes()).decode("ascii")

                    self._post_json(
                        "/api/flow/result",
                        {
                            "job_id": job["job_id"],
                            "slot_id": self.slot_id,
                            "ok": True,
                            "video_b64": video_b64,
                        },
                    )
                    self.jobs_completed += 1
                    continue
            except (urllib.error.URLError, ConnectionError, OSError, ValueError):
                if self._stop_event.is_set():
                    break
            except Exception:
                if self._stop_event.is_set():
                    break
            self._stop_event.wait(self.poll_interval)

    def stop(self) -> None:
        self._stop_event.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=3.0)
        self._thread = None
        if self._owns_bridge and self.bridge is not None:
            try:
                self.bridge.stop()
            except Exception:
                pass
            self._owns_bridge = False

    def __enter__(self) -> LocalMockFlowWorker:
        return self.start()

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.stop()


def _allocate_shot_frames(shots: list[ShotSpec], scene_n_frames: int, fps: int) -> list[int]:
    """Allocate integer frames across shots using largest-remainder so sum(shot_frames) == scene_n_frames."""
    n = len(shots)
    if n == 0:
        return []
    total_frames = max(n, int(scene_n_frames))
    weights = [max(0.05, float(sh.duration_sec or 0.05)) for sh in shots]
    w_sum = sum(weights)
    quotas = [total_frames * (w / w_sum) for w in weights]
    frames = [max(1, int(math.floor(q))) for q in quotas]
    max_v52_frames = max(1, int(math.floor(4.90 * max(1, int(fps)))))
    cap_v52 = bool(
        all(
            (getattr(sh, "flow_job_mode", "") == "frames_to_video" or bool(getattr(sh, "setup_id", "")))
            and float(sh.duration_sec or 0.0) <= 4.905
            for sh in shots
        )
        and total_frames <= n * max_v52_frames
    )
    if cap_v52:
        for i in range(n):
            if frames[i] > max_v52_frames:
                frames[i] = max_v52_frames
    diff = total_frames - sum(frames)
    if diff > 0:
        order = sorted(range(n), key=lambda k: quotas[k] - frames[k], reverse=True)
        if cap_v52:
            for k in order:
                if diff <= 0:
                    break
                if frames[k] < max_v52_frames:
                    frames[k] += 1
                    diff -= 1
            while diff > 0:
                eligible = [k for k in order if frames[k] < max_v52_frames]
                if not eligible:
                    break
                for k in eligible:
                    if diff <= 0:
                        break
                    frames[k] += 1
                    diff -= 1
        if diff > 0:
            for k in order[:diff]:
                frames[k] += 1
    elif diff < 0:
        for _ in range(-diff):
            idx_max = max(range(n), key=lambda k: frames[k])
            if frames[idx_max] > 1:
                frames[idx_max] -= 1
    return frames


def _slice_shot_audio_wav(
    voice_path: Path,
    start_sec: float,
    end_sec: float,
    out_wav: Path,
) -> Path | None:
    """Slice a scene's TTS audio to a shot's [start_sec, end_sec] interval at 1.0x pace."""
    if not voice_path.is_file() or voice_path.stat().st_size <= 0:
        return None
    dur = max(0.1, float(end_sec) - float(start_sec))
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-nostdin",
        "-ss",
        f"{max(0.0, float(start_sec)):.3f}",
        "-t",
        f"{dur:.3f}",
        "-i",
        str(voice_path),
        "-ar",
        "44100",
        "-ac",
        "2",
        "-c:a",
        "pcm_s16le",
        str(out_wav),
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
    if proc.returncode == 0 and out_wav.is_file() and out_wav.stat().st_size > 44:
        return out_wav
    return None


def _normalize_shot_clip_1x(
    src_mp4: Path,
    out_mp4: Path,
    *,
    width: int,
    height: int,
    fps: int,
    target_frames: int,
    threads: int,
    prefer_nvenc: bool,
    fast_intermediate: bool = False,
    preserve_end_frame: bool = False,
) -> tuple[Path, str]:
    """Normalize a generative shot clip to canonical stream (preserving full Start->End arc when dual-bound)."""
    info = _probe_stream_info(src_mp4)
    raw_dur = float(info.get("duration_sec") or 0.0)
    target_dur = target_frames / float(fps)

    vf_parts = [
        f"scale={width}:{height}:force_original_aspect_ratio=increase",
        f"crop={width}:{height}",
    ]
    if preserve_end_frame and raw_dur > target_dur + (1.0 / float(fps)) and target_dur > 0.1:
        pts_ratio = max(0.25, target_dur / raw_dur)
        vf_parts.append(f"setpts={pts_ratio:.6f}*PTS")
    vf_parts.extend([
        f"fps={fps}",
        "format=yuv420p",
    ])
    if raw_dur + (0.5 / float(fps)) < target_dur:
        pad_dur = max(0.05, target_dur - raw_dur + 0.25)
        vf_parts.append(f"tpad=stop_mode=clone:stop_duration={pad_dur:.3f}")
    vf = ",".join(vf_parts)

    out_mp4.parent.mkdir(parents=True, exist_ok=True)

    def _build_cmd(v_enc_args: list[str]) -> list[str]:
        return [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-threads",
            str(_clamp_threads(threads)),
            "-i",
            str(src_mp4),
            "-vf",
            vf,
            *v_enc_args,
            "-r",
            str(fps),
            "-fps_mode",
            "cfr",
            "-frames:v",
            str(int(target_frames)),
            "-video_track_timescale",
            "15360",
            "-an",
            "-movflags",
            "+faststart",
            str(out_mp4),
        ]

    enc = encode_with_nvenc_or_cpu(
        _build_cmd,
        prefer_nvenc=prefer_nvenc,
        threads=threads,
        cpu_preset="ultrafast" if fast_intermediate else "superfast",
        cpu_crf="16" if fast_intermediate else "22",
    )
    return out_mp4, enc


def _concat_video_only_segments(segments: list[Path], out_mp4: Path) -> Path:
    if len(segments) == 1:
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(segments[0], out_mp4)
        return out_mp4

    concat_txt = _write_concat_list(segments, out_mp4.with_suffix(".concat.txt"))
    try:
        proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_txt),
                "-c:v",
                "copy",
                "-an",
                "-video_track_timescale",
                "15360",
                str(out_mp4),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=600,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"Video segment concat failed (rc={proc.returncode}): {proc.stderr[-1000:]}"
            )
        return out_mp4
    finally:
        concat_txt.unlink(missing_ok=True)


def _append_unique_warning(warnings: list[str], msg: str) -> None:
    cleaned = str(msg or "").strip()
    if cleaned and cleaned not in warnings:
        warnings.append(cleaned)


def _shot_needs_lipsync(shot: ShotSpec) -> bool:
    """C2 — shot cần khớp khẩu hình: cận nói lipsync hoặc bị đánh dấu spoken_in_flow_prompt."""
    blocking = str(getattr(shot, "blocking_mode", "") or "").strip().lower()
    return blocking == "closeup_lipsync" or bool(getattr(shot, "spoken_in_flow_prompt", False))


def _should_keep_native_flow_speech(
    shot: ShotSpec,
    clip_path: Path | str,
    config: ProjectConfig,
) -> tuple[bool, dict[str, Any]]:
    """V5.4 Hybrid Native-First Lip-Sync: preserve Flow/Veo native speech when A8 passes."""
    strategy = str(
        getattr(config, "audio_lipsync_strategy", "hybrid_native_first") or "hybrid_native_first"
    ).strip().lower()
    if strategy != "hybrid_native_first":
        return False, {"passed": False, "reason": f"strategy={strategy}"}
    if not bool(getattr(shot, "spoken_in_flow_prompt", False)):
        return False, {"passed": False, "reason": "not_spoken_in_flow"}
    check_fn = getattr(audio_engine, "check_native_speech_energy", None)
    if not callable(check_fn):
        return False, {"passed": False, "reason": "check_fn_missing"}
    energy = check_fn(clip_path)
    return bool(energy.get("passed")), energy


def _splice_native_speech_over_voice_track(
    voice_path: Path,
    overlays: list[tuple[Path, float, float]],
    out_path: Path,
    *,
    threads: int = 2,
) -> Path | None:
    """Replace TTS speech spans with normalized native Flow/Veo lip-synced dialogue audio."""
    if not voice_path.is_file() or not overlays:
        return None
    cmd: list[str] = [FFMPEG_BIN, "-y", "-hide_banner", "-nostdin", "-i", str(voice_path)]
    filter_parts: list[str] = []
    # Build volume enable mask muting TTS during native speech intervals
    mute_terms = [
        f"between(t,{max(0.0, st):.3f},{max(0.05, st + dur):.3f})"
        for _, st, dur in overlays
    ]
    expr = "+".join(mute_terms)
    filter_parts.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=enable='{expr}':volume=0[tts]")
    mix_labels = ["[tts]"]
    for idx, (nat_p, st, dur) in enumerate(overlays, start=1):
        cmd.extend(["-i", str(nat_p)])
        delay_ms = max(0, int(round(st * 1000.0)))
        filter_parts.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"atrim=0:{max(0.1, dur):.3f},loudnorm=I=-16:TP=-1.5:LRA=7,"
            f"adelay={delay_ms}|{delay_ms}[nat{idx}]"
        )
        mix_labels.append(f"[nat{idx}]")
    filter_parts.append(
        "".join(mix_labels) + f"amix=inputs={len(mix_labels)}:duration=first:normalize=0[outa]"
    )
    cmd.extend(["-filter_complex", ";".join(filter_parts), "-map", "[outa]", "-threads", str(threads), str(out_path)])
    proc = subprocess.run(cmd, capture_output=True)
    return out_path if proc.returncode == 0 and out_path.is_file() else None


def _apply_shot_lipsync(
    *,
    shot: ShotSpec,
    norm_path: Path,
    slice_wav: Path,
    out_dir: Path,
    backend: str,
    weights_root: Path,
    python_bin: Path,
    runner_script: Path,
    width: int,
    height: int,
    fps: int,
    target_frames: int,
    threads: int,
    prefer_nvenc: bool,
    fast_intermediate: bool,
    preserve_end_frame: bool,
    warnings: list[str],
    timeout_sec: int = 1800,
) -> Path | None:
    """Chạy lip sync THẬT cho 1 shot bằng runner trong venv mm_ai.

    Trả về clip đã khớp khẩu hình (đã ép lại đúng target_frames/fps/res, strip audio)
    hoặc ``None`` nếu bất kỳ bước nào lỗi — caller giữ clip gốc + có warning trung thực.
    """
    if not Path(norm_path).is_file() or not Path(slice_wav).is_file():
        return None
    ls_out = out_dir / f"lipsync_{shot.shot_id}.mp4"
    ls_out.unlink(missing_ok=True)
    cmd = lip_sync_engine.build_lipsync_command(
        python_bin=python_bin,
        runner_script=runner_script,
        video=norm_path,
        audio=slice_wav,
        out_mp4=ls_out,
        backend=backend,
        weights_root=weights_root,
        language="vi",
    )
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=timeout_sec,
        )
    except subprocess.TimeoutExpired:
        _append_unique_warning(
            warnings,
            f"{shot.shot_id}: lip sync quá {timeout_sec // 60} phút — giữ clip gốc",
        )
        return None
    ls_ok = ls_out.is_file() and ls_out.stat().st_size > 1024
    if proc.returncode != 0 or not ls_ok:
        detail = ""
        try:
            payload = json.loads((proc.stdout or "").strip() or "{}")
            detail = str(payload.get("error") or "")[:300]
        except Exception:
            detail = (proc.stdout or "")[-300:]
        if not detail:
            detail = (proc.stderr or "")[-300:]
        _append_unique_warning(
            warnings,
            f"{shot.shot_id}: lip sync thất bại (rc={proc.returncode}) — giữ clip gốc: {detail}",
        )
        return None
    # Output Wav2Lip có thể lệch 1–2 frame so với target — ép lại đúng như shot thường
    # (đồng thời strip audio vì timeline audio dùng track riêng).
    try:
        rels_path, _enc = _normalize_shot_clip_1x(
            ls_out,
            out_dir / f"lipsync_norm_{shot.shot_id}.mp4",
            width=width,
            height=height,
            fps=fps,
            target_frames=target_frames,
            threads=threads,
            prefer_nvenc=prefer_nvenc,
            fast_intermediate=fast_intermediate,
            preserve_end_frame=preserve_end_frame,
        )
        return rels_path
    except Exception as exc:
        _append_unique_warning(
            warnings,
            f"{shot.shot_id}: lip sync normalize lỗi ({exc}) — giữ clip gốc",
        )
        return None


_QUOTA_EXHAUSTION_KEYWORDS: tuple[str, ...] = (
    "quota",
    "credit",
    "exhausted",
    "insufficient",
    "limit_reached",
    "out_of_credits",
    "no_credits",
    "balance_low",
)


def _is_quota_exhausted_error(exc: BaseException) -> bool:
    msg = str(exc or "").strip().lower()
    if not msg:
        return False
    return any(tok in msg for tok in _QUOTA_EXHAUSTION_KEYWORDS)


def _record_shot_account_failure(
    account_ledger: Any,
    account_id: str,
    exc: BaseException,
    warnings: list[str],
    *,
    shot_id: str = "",
    cooldown_sec: float = 15.0,
) -> None:
    if account_ledger is None or not account_id:
        return
    if _is_quota_exhausted_error(exc):
        if hasattr(account_ledger, "mark_account_exhausted"):
            account_ledger.mark_account_exhausted(account_id, str(exc))
        return
    _append_unique_warning(
        warnings,
        f"Shot {shot_id or '?'} failed on {account_id} (non-quota error; credits preserved): {exc}",
    )
    if hasattr(account_ledger, "update_account"):
        try:
            account_ledger.update_account(
                account_id,
                cooldown_until=time.time() + max(1.0, float(cooldown_sec)),
                last_error=str(exc),
            )
        except Exception:
            pass


DEFAULT_NORMALIZED_CACHE_MAX_BYTES: int = int(1.5 * 1024 * 1024 * 1024)


def _is_draft_stage(workflow_stage: str) -> bool:
    return str(workflow_stage or "pass4_locked").strip().endswith("_draft")


def _resolve_effective_tick_safe(
    story_engine_mod: Any | None,
    scene: SceneSpec,
    episode_plan: EpisodePlan | None = None,
) -> int:
    fn = getattr(story_engine_mod, "resolve_effective_tick", None) if story_engine_mod else None
    if callable(fn):
        try:
            return int(fn(scene, episode_plan))
        except Exception:
            pass
    fb_tick = getattr(scene, "flashback_target_tick", None)
    if fb_tick is not None:
        return int(fb_tick)
    sc_tick = int(getattr(scene, "timeline_tick", 0) or 0)
    if sc_tick:
        return sc_tick
    return int(getattr(episode_plan, "timeline_tick", 0) or 0) if episode_plan is not None else 0


def _load_story_memory_safe(
    story_engine_mod: Any | None,
    config: ProjectConfig,
    explicit_memory: StoryMemory | None = None,
) -> StoryMemory | None:
    if explicit_memory is not None:
        return explicit_memory
    load_fn = getattr(story_engine_mod, "load_story_memory", None) if story_engine_mod else None
    if callable(load_fn):
        try:
            loaded = load_fn(config)
            if isinstance(loaded, StoryMemory):
                return loaded
        except Exception:
            pass
    mem_path = project_dir(config) / "story_memory.json"
    if mem_path.is_file():
        try:
            return StoryMemory.from_dict(read_json(mem_path))
        except Exception:
            return None
    return None


def manage_normalized_shots_lru(
    project_root: Path | str,
    *,
    max_bytes: int = DEFAULT_NORMALIZED_CACHE_MAX_BYTES,
    protected_paths: set[Path] | None = None,
) -> list[Path]:
    """Enforce rolling LRU byte budget across `episodes/*/normalized_shots/*.mp4`."""
    proj = Path(project_root)
    episodes_dir = proj / "episodes"
    if not episodes_dir.is_dir():
        return []

    protected: set[Path] = set()
    for p in protected_paths or set():
        try:
            protected.add(Path(p).resolve())
        except OSError:
            pass

    entries: list[tuple[int, int, Path]] = []
    total_bytes = 0
    for ep_sub in sorted(episodes_dir.iterdir()):
        if not ep_sub.is_dir():
            continue
        norm_dir = ep_sub / "normalized_shots"
        if not norm_dir.is_dir():
            continue
        for mp4 in norm_dir.glob("*.mp4"):
            if not mp4.is_file():
                continue
            try:
                st = mp4.stat()
                resolved = mp4.resolve()
            except OSError:
                continue
            entries.append((int(st.st_mtime_ns), int(st.st_size), resolved))
            total_bytes += int(st.st_size)

    budget = max(0, int(max_bytes))
    if total_bytes <= budget:
        return []

    entries.sort(key=lambda item: (item[0], str(item[2])))
    evicted: list[Path] = []
    for _mtime, fsize, fpath in entries:
        if total_bytes <= budget:
            break
        if fpath in protected:
            continue
        try:
            fpath.unlink(missing_ok=True)
            total_bytes -= fsize
            evicted.append(fpath)
        except OSError:
            continue
    return evicted


def _resolve_scene_voice_profile(
    config: ProjectConfig,
    scene: SceneSpec,
) -> tuple[Any | None, str]:
    default_region = str(getattr(config, "default_voice_region", "bac") or "bac").strip().lower()
    overrides = getattr(config, "voice_profile_overrides", None) or {}
    override_id = ""
    if isinstance(overrides, dict):
        for key in (
            scene.speaker_role,
            scene.speaker_name,
            *(scene.characters_present or []),
        ):
            k_str = str(key or "").strip()
            if k_str and k_str in overrides and str(overrides[k_str]).strip():
                override_id = str(overrides[k_str]).strip()
                break
    resolve_fn = getattr(audio_engine, "resolve_voice_profile", None)
    if not callable(resolve_fn):
        return None, default_region
    prof = resolve_fn(
        scene.speaker_role,
        profile_id=override_id,
        region=default_region,
    )
    eff_region = str(getattr(prof, "region", default_region) or default_region).strip().lower()
    return prof, eff_region


def _resolve_scene_speaker_char_id(
    scene: SceneSpec,
    bible: WorldBible | None = None,
) -> str:
    if bible is None or not isinstance(getattr(bible, "characters", None), dict):
        return ""
    spk_name_low = str(scene.speaker_name or "").strip().lower()
    if spk_name_low and spk_name_low != "narrator":
        for cid, cprof in bible.characters.items():
            if str(cid).lower() == spk_name_low or str(getattr(cprof, "name", "")).strip().lower() == spk_name_low:
                return cid
    if spk_name_low != "narrator" and str(scene.speaker_role or "") != VoiceRole.NARRATOR.value:
        for cid in (scene.characters_present or []):
            if str(cid).strip().lower() == "narrator":
                continue
            cprof = bible.characters.get(cid)
            if cprof is not None and str(getattr(cprof, "voice_role", "")) == str(scene.speaker_role or ""):
                return cid
        for cid in (scene.characters_present or []):
            if str(cid).strip().lower() != "narrator" and cid in bible.characters:
                return cid
    return ""


def _resolve_scene_voice_aging(
    config: ProjectConfig,
    scene: SceneSpec,
    *,
    bible: WorldBible | None = None,
    episode_plan: EpisodePlan | None = None,
    story_engine_mod: Any | None = None,
) -> tuple[Any | None, str, float, float]:
    """Resolve VoiceProfile + region + CharacterAgeTimeline (pitch_semitones, speed_rate)."""
    default_region = str(getattr(config, "default_voice_region", "bac") or "bac").strip().lower()
    overrides = getattr(config, "voice_profile_overrides", None) or {}
    speaker_cid = _resolve_scene_speaker_char_id(scene, bible)
    eff_tick = _resolve_effective_tick_safe(story_engine_mod, scene, episode_plan)

    override_id = ""
    is_narrator_scene = (
        str(scene.speaker_role or "") == VoiceRole.NARRATOR.value
        and (not scene.speaker_name or str(scene.speaker_name).strip().lower() == "narrator")
    )
    if isinstance(overrides, dict):
        if is_narrator_scene:
            cand_keys: list[str] = ["narrator", str(scene.speaker_name or ""), str(scene.speaker_role or "")]
        else:
            cand_keys = [
                speaker_cid,
                str(scene.speaker_name or ""),
                str(scene.speaker_role or ""),
                *(
                    str(c)
                    for c in (scene.characters_present or [])
                    if str(c).strip().lower() != "narrator"
                ),
            ]
        for key in cand_keys:
            k_str = str(key or "").strip()
            if k_str and k_str in overrides and str(overrides[k_str]).strip():
                override_id = str(overrides[k_str]).strip()
                break

    if not override_id and bible is not None and speaker_cid and speaker_cid in bible.characters:
        prof_vp = str(getattr(bible.characters[speaker_cid], "voice_profile_id", "") or "").strip()
        if prof_vp:
            override_id = prof_vp

    age_group = ""
    pitch_semitones = 0.0
    cadence_rate = 1.0
    milestone = None
    if bible is not None and speaker_cid:
        timelines = getattr(bible, "age_timelines", None) or {}
        tl = timelines.get(speaker_cid)
        if tl is not None and hasattr(tl, "resolve_at_tick"):
            milestone = tl.resolve_at_tick(eff_tick)
            if milestone is not None:
                age_group = str(getattr(milestone, "age_stage", "") or "").strip().lower()
                pitch_semitones = float(getattr(milestone, "vocal_pitch_semitones", 0.0) or 0.0)
                cadence_rate = float(getattr(milestone, "vocal_cadence_rate", 1.0) or 1.0)

    resolve_fn = getattr(audio_engine, "resolve_voice_profile", None)
    if not callable(resolve_fn):
        return None, default_region, pitch_semitones, cadence_rate

    try:
        res_sig_target = getattr(resolve_fn, "side_effect", None)
        if not callable(res_sig_target):
            res_sig_target = resolve_fn
        res_params = inspect.signature(res_sig_target).parameters
        res_has_varkw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in res_params.values()
        )
    except (TypeError, ValueError):
        res_params = {}
        res_has_varkw = False

    if override_id:
        # Preserve manual voice_profile_overrides / CharacterProfile.voice_profile_id;
        # apply only age pitch_semitones / cadence_rate deltas.
        prof = resolve_fn(
            scene.speaker_role,
            profile_id=override_id,
            region=default_region,
        )
    else:
        r_kw: dict[str, Any] = {"profile_id": "", "region": default_region}
        if age_group and (res_has_varkw or "age_group" in res_params):
            r_kw["age_group"] = age_group
        if speaker_cid and (res_has_varkw or "char_id" in res_params):
            r_kw["char_id"] = speaker_cid
        if res_has_varkw or "timeline_tick" in res_params:
            r_kw["timeline_tick"] = eff_tick
        prof = resolve_fn(scene.speaker_role, **r_kw)

    eff_region = str(getattr(prof, "region", default_region) or default_region).strip().lower()
    return prof, eff_region, pitch_semitones, cadence_rate


def _record_scene_voice_snapshots(
    scene: SceneSpec,
    *,
    episode_plan: EpisodePlan | None,
    bible: WorldBible | None,
    story_engine_mod: Any | None,
    voice_prof: Any | None,
    eff_region: str,
    pitch_semitones: float,
    cadence_rate: float,
    turn_timings: list[dict[str, Any]] | None = None,
) -> None:
    eff_tick = _resolve_effective_tick_safe(story_engine_mod, scene, episode_plan)
    ep_num = int(getattr(episode_plan, "episode_num", 0) or 0) if episode_plan is not None else 0

    def _age_stage_for(cid: str) -> str:
        if bible is not None:
            tl = (getattr(bible, "age_timelines", None) or {}).get(cid)
            if tl is not None and hasattr(tl, "resolve_at_tick"):
                ms = tl.resolve_at_tick(eff_tick)
                if ms is not None and getattr(ms, "age_stage", ""):
                    return str(ms.age_stage)
        return str((scene.persisted_age_stages or {}).get(cid, "") or getattr(voice_prof, "age_group", "") or "")

    existing_voices = getattr(scene, "persisted_voice_states", None)
    if not isinstance(existing_voices, dict):
        existing_voices = {}
        scene.persisted_voice_states = existing_voices

    def _snap_attr(snap: Any, name: str, default: Any = None) -> Any:
        if snap is None:
            return default
        if isinstance(snap, dict):
            return snap.get(name, default)
        return getattr(snap, name, default)

    if turn_timings:
        for tinfo in turn_timings:
            if not isinstance(tinfo, dict):
                continue
            sp_id = str(tinfo.get("speaker_id") or "").strip()
            if not sp_id or sp_id.lower() == "narrator":
                continue

            existing_snap = existing_voices.get(sp_id)
            ex_vp_id = str(_snap_attr(existing_snap, "voice_profile_id", "") or "").strip()
            ex_region = str(_snap_attr(existing_snap, "region", "") or "").strip()
            ex_age_stage = str(_snap_attr(existing_snap, "age_stage", "") or "").strip()
            ex_pitch_raw = _snap_attr(existing_snap, "pitch_semitones", None)
            ex_cadence_raw = _snap_attr(existing_snap, "cadence_rate", None)
            ex_tags_raw = _snap_attr(existing_snap, "voice_quality_tags", None)
            ex_tick_raw = _snap_attr(existing_snap, "timeline_tick", None)

            vp_id = str(tinfo.get("voice_profile_id") or "").strip() or ex_vp_id
            region_val = str(tinfo.get("region") or "").strip() or ex_region or eff_region or VoiceRegion.BAC.value
            stage = str(tinfo.get("age_stage") or "").strip() or ex_age_stage or _age_stage_for(sp_id)
            if stage:
                scene.persisted_age_stages[sp_id] = stage

            if tinfo.get("pitch_semitones") is not None:
                pitch_val = float(tinfo["pitch_semitones"])
            elif ex_pitch_raw is not None and (abs(float(ex_pitch_raw)) > 1e-6 or bool(ex_vp_id)):
                pitch_val = float(ex_pitch_raw)
            else:
                pitch_val = float(pitch_semitones)

            if tinfo.get("cadence_rate") is not None:
                cadence_val = float(tinfo["cadence_rate"])
            elif ex_cadence_raw is not None and (abs(float(ex_cadence_raw) - 1.0) > 1e-6 or bool(ex_vp_id)):
                cadence_val = float(ex_cadence_raw)
            else:
                cadence_val = float(cadence_rate)

            t_tags_raw = tinfo.get("voice_quality_tags")
            if isinstance(t_tags_raw, (list, tuple)) and len(t_tags_raw) > 0:
                tags_val = [str(x) for x in t_tags_raw if x is not None and str(x).strip()]
            elif isinstance(ex_tags_raw, (list, tuple)) and len(ex_tags_raw) > 0:
                tags_val = [str(x) for x in ex_tags_raw if x is not None and str(x).strip()]
            else:
                tags_val = []

            snap_tick = int(tinfo.get("timeline_tick") or ex_tick_raw or eff_tick)
            scene.persisted_voice_states[sp_id] = VoiceStateSnapshot(
                char_id=sp_id,
                timeline_tick=snap_tick,
                voice_profile_id=vp_id,
                region=region_val,
                age_stage=stage,
                pitch_semitones=pitch_val,
                cadence_rate=cadence_val,
                voice_quality_tags=tags_val,
                episode_num=ep_num,
                scene_id=scene.scene_id,
            )

    speaker_cid = _resolve_scene_speaker_char_id(scene, bible)
    if speaker_cid and speaker_cid.lower() != "narrator" and speaker_cid not in scene.persisted_voice_states:
        stage = _age_stage_for(speaker_cid)
        if stage:
            scene.persisted_age_stages[speaker_cid] = stage
        scene.persisted_voice_states[speaker_cid] = VoiceStateSnapshot(
            char_id=speaker_cid,
            timeline_tick=int(eff_tick),
            voice_profile_id=str(getattr(voice_prof, "profile_id", "") or ""),
            region=eff_region or VoiceRegion.BAC.value,
            age_stage=stage,
            pitch_semitones=float(pitch_semitones),
            cadence_rate=float(cadence_rate),
            episode_num=ep_num,
            scene_id=scene.scene_id,
        )


def _synthesize_scene_audio_with_turns(
    config: ProjectConfig,
    scene: SceneSpec,
    voice_target: Path,
    *,
    bible: WorldBible | None,
    memory: StoryMemory | None,
    episode_plan: EpisodePlan | None,
    story_engine_mod: Any | None,
    allow_network_tts: bool,
    sherpa_dir_arg: Path | None,
    vieneu_dir_arg: Path | None,
    voice_notices: list[str] | None = None,
    turn_timings_out: list[dict[str, Any]] | None = None,
) -> tuple[Path, float, str]:
    voice_prof, eff_region, age_pitch_semi, age_cadence_rate = _resolve_scene_voice_aging(
        config,
        scene,
        bible=bible,
        episode_plan=episode_plan,
        story_engine_mod=story_engine_mod,
    )
    reality_turns = [
        t
        for t in (getattr(scene, "dialogue_turns", None) or [])
        if bool(getattr(t, "speaking_in_reality", True)) and str(getattr(t, "text", "") or "").strip()
    ]
    has_acting_beats = bool(getattr(scene, "acting_beats", None))
    turns_fn = getattr(audio_engine, "synthesize_scene_dialogue_turns", None)
    if (len(reality_turns) >= 1 or has_acting_beats) and callable(turns_fn):
        sig_target = getattr(turns_fn, "side_effect", None)
        if not callable(sig_target):
            sig_target = turns_fn
        try:
            t_params = inspect.signature(sig_target).parameters
            t_has_varkw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in t_params.values())
        except (TypeError, ValueError):
            t_params = {}
            t_has_varkw = False
        t_kw: dict[str, Any] = {}
        opt_t = {
            "config": config,
            "bible": bible,
            "memory": memory,
            "episode_plan": episode_plan,
            "allow_network_tts": allow_network_tts,
            "sherpa_model_dir": sherpa_dir_arg,
            "vieneu_model_dir": vieneu_dir_arg,
            "notices_out": voice_notices,
        }
        for tk, tv in opt_t.items():
            if (t_has_varkw or tk in t_params) and tv is not None:
                t_kw[tk] = tv
        res = turns_fn(scene, voice_target, **t_kw)
        if isinstance(res, tuple) and len(res) >= 4:
            actual_voice, raw_dur, tts_backend, turn_timings = res[0], res[1], res[2], res[3]
        else:
            actual_voice, raw_dur, tts_backend = res[0], res[1], res[2]
            turn_timings = []
        if turn_timings_out is not None and isinstance(turn_timings, list):
            turn_timings_out.clear()
            turn_timings_out.extend(turn_timings)
        _record_scene_voice_snapshots(
            scene,
            episode_plan=episode_plan,
            bible=bible,
            story_engine_mod=story_engine_mod,
            voice_prof=voice_prof,
            eff_region=eff_region,
            pitch_semitones=age_pitch_semi,
            cadence_rate=age_cadence_rate,
            turn_timings=turn_timings if isinstance(turn_timings, list) else None,
        )
        return Path(actual_voice), float(raw_dur), str(tts_backend)

    spoken = (scene.narration_text or scene.subtitle_text or f"Cảnh {scene.scene_index}").strip()
    synth_fn = audio_engine.synthesize_scene_voice
    synth_sig_target = getattr(synth_fn, "side_effect", None)
    if not callable(synth_sig_target):
        synth_sig_target = synth_fn
    try:
        synth_params = inspect.signature(synth_sig_target).parameters
        synth_has_varkw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in synth_params.values()
        )
    except (TypeError, ValueError):
        synth_params = {}
        synth_has_varkw = False
    synth_kwargs: dict[str, Any] = {
        "allow_network_tts": allow_network_tts,
        "sherpa_model_dir": sherpa_dir_arg,
    }
    if synth_has_varkw or "voice_profile" in synth_params:
        synth_kwargs["voice_profile"] = voice_prof
    if synth_has_varkw or "region" in synth_params:
        synth_kwargs["region"] = eff_region
    if synth_has_varkw or "vieneu_model_dir" in synth_params:
        synth_kwargs["vieneu_model_dir"] = vieneu_dir_arg
    if (synth_has_varkw or "notices_out" in synth_params) and voice_notices is not None:
        synth_kwargs["notices_out"] = voice_notices
    if (synth_has_varkw or "pitch_semitones" in synth_params) and abs(age_pitch_semi) >= 0.05:
        synth_kwargs["pitch_semitones"] = age_pitch_semi
    if (synth_has_varkw or "speed_rate" in synth_params) and abs(age_cadence_rate - 1.0) >= 0.02:
        synth_kwargs["speed_rate"] = age_cadence_rate

    actual_voice, raw_dur, tts_backend = synth_fn(
        spoken,
        scene.speaker_role,
        voice_target,
        **synth_kwargs,
    )
    _record_scene_voice_snapshots(
        scene,
        episode_plan=episode_plan,
        bible=bible,
        story_engine_mod=story_engine_mod,
        voice_prof=voice_prof,
        eff_region=eff_region,
        pitch_semitones=age_pitch_semi,
        cadence_rate=age_cadence_rate,
    )
    return Path(actual_voice), float(raw_dur), str(tts_backend)


def _call_update_story_memory_safe(
    story_engine_mod: Any,
    memory: StoryMemory,
    episode_plan: EpisodePlan,
    bible: WorldBible | None,
) -> StoryMemory:
    fn = getattr(story_engine_mod, "update_story_memory", None)
    if not callable(fn):
        return memory
    try:
        params = inspect.signature(fn).parameters
        has_varkw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values())
        if has_varkw or "bible" in params:
            return fn(memory, episode_plan, bible=bible)
    except (TypeError, ValueError):
        pass
    return fn(memory, episode_plan)


def _get_bridge_slot_authuser(bridge: Any | None, slot_id: str) -> int | None:
    if bridge is None or not slot_id:
        return None
    getter = getattr(bridge, "slot_authuser_index", None)
    if callable(getter):
        try:
            val = getter(slot_id)
            return int(val) if val is not None else None
        except Exception:
            pass
    slots_map = getattr(bridge, "_slots", None)
    if isinstance(slots_map, dict):
        entry = slots_map.get(slot_id)
        if isinstance(entry, dict) and entry.get("active_authuser_index") is not None:
            try:
                return int(entry["active_authuser_index"])
            except (TypeError, ValueError):
                pass
    return None


def _extract_batch_assignments(
    plan_report: Any,
    ledger: Any,
    model_mode: str,
) -> tuple[dict[str, tuple[str, str, int | None, int]], list[str]]:
    """Normalize BatchPlanReport or list[ShotBatchAssignment] into shot_id -> (slot_id, account_id, u_idx, est_cost)."""
    assignments: dict[str, tuple[str, str, int | None, int]] = {}
    batch_warnings: list[str] = []
    if plan_report is None:
        return assignments, batch_warnings

    raw_warnings = getattr(plan_report, "warnings", None) or []
    for w in raw_warnings:
        w_str = str(w or "").strip()
        if w_str:
            batch_warnings.append(w_str)

    raw_batches = getattr(plan_report, "batches", None)
    if raw_batches is None:
        raw_batches = plan_report if isinstance(plan_report, list) else []

    est_fn = getattr(ledger, "estimated_shot_cost", None)
    for item in raw_batches:
        slot_id = str(getattr(item, "slot_id", "") or "")
        account_id = str(getattr(item, "account_id", "") or "")
        u_raw = getattr(item, "authuser_index", None)
        u_idx = int(u_raw) if u_raw is not None else None
        tier = str(getattr(item, "tier", "free") or "free")

        # Handle either per-batch (item.shots) or per-shot (item.shot_id) structures
        item_shots = getattr(item, "shots", None)
        if isinstance(item_shots, (list, tuple)) and item_shots:
            for sh in item_shots:
                sh_id = str(getattr(sh, "shot_id", sh) or "")
                sh_dur = float(getattr(sh, "duration_sec", 4.0) or 4.0)
                if callable(est_fn):
                    cost = int(est_fn(model_mode, sh_dur, tier))
                else:
                    cost = int(getattr(item, "estimated_credits", 10) or 10)
                if sh_id and account_id:
                    assignments[sh_id] = (slot_id, account_id, u_idx, cost)
        else:
            sh_id = str(getattr(item, "shot_id", "") or "")
            sh_dur = float(getattr(item, "duration_sec", 4.0) or 4.0)
            if callable(est_fn):
                cost = int(est_fn(model_mode, sh_dur, tier))
            else:
                cost = int(getattr(item, "estimated_credits", 10) or 10)
            if sh_id and account_id:
                assignments[sh_id] = (slot_id, account_id, u_idx, cost)

    return assignments, batch_warnings


def render_episode(
    config: ProjectConfig,
    bible: WorldBible,
    episode_plan: EpisodePlan,
    *,
    allow_network_tts: bool = True,
    progress_cb: Callable[[str, float], None] | None = None,
    enforce_qa: bool = True,
    reroll_scenes: set[str] | list[str] | tuple[str, ...] | None = None,
    require_generative_motion: bool | None = None,
    flow_bridge: Any | None = None,
    bridge_port: int = 5695,
    prefer_nvenc: bool = True,
    max_shots: int | None = None,
    memory: StoryMemory | None = None,
    force: bool = False,
    pause_at_keyframes: bool | None = None,
) -> RenderJobResult:
    """Render an EpisodePlan into a canonical MP4 with multi-voice audio, VFX, and subtitles."""
    if not episode_plan.scenes:
        raise ValueError("episode_plan.scenes must not be empty")

    wf_stage = str(getattr(episode_plan, "workflow_stage", "pass4_locked") or "pass4_locked").strip()
    if _is_draft_stage(wf_stage) and not force:
        raise RuntimeError(
            f"Episode {episode_plan.episode_num} is in draft workflow stage ({wf_stage!r}). "
            "Lock the pass (pass4_locked) or pass force=True to render."
        )

    # Lazy M2/V2 imports so M3 remains decoupled when testing stitch_marathon standalone
    quota_bridge = importlib.import_module("making_movie.quota_bridge")
    secrets_store = importlib.import_module("making_movie.secrets_store")
    story_engine = importlib.import_module("making_movie.story_engine")
    visual_qa_gate = importlib.import_module("making_movie.visual_qa_gate")
    visual_vfx = importlib.import_module("making_movie.visual_vfx")
    ZeroKeyMediaClient = importlib.import_module(
        "making_movie.ai_media_clients"
    ).ZeroKeyMediaClient
    active_memory = _load_story_memory_safe(story_engine, config, memory)

    has_existing_shots = any(bool(getattr(s, "shots", None)) for s in episode_plan.scenes)
    v3_mode = (
        bool(require_generative_motion)
        if require_generative_motion is not None
        else (bool(getattr(config, "require_generative_motion", False)) or has_existing_shots)
    )

    if isinstance(reroll_scenes, str):
        raw_reroll = [reroll_scenes]
    else:
        raw_reroll = list(reroll_scenes or ())
    reroll_set = {str(sid).strip().lower() for sid in raw_reroll if str(sid).strip()}

    proj_dir = project_dir(config).resolve()
    proj_dir.mkdir(parents=True, exist_ok=True)
    _emit_progress(progress_cb, "Checking disk headroom...", 0.02)
    check_disk_headroom(proj_dir, min_free_gib=config.min_free_gib)

    ep_dir = episode_dir(config, episode_plan.episode_num).resolve()
    audio_dir = ep_dir / "audio"
    sfx_dir = audio_dir / "sfx"
    sub_dir = ep_dir / "subtitles"
    qa_dir = ep_dir / "qa_frames"
    logs_dir = proj_dir / "logs"
    tmp_root = proj_dir / "tmp"
    ep_tmp = tmp_root / f"ep_{episode_plan.episode_num:03d}_{uuid.uuid4().hex[:8]}"

    for d in (ep_dir, audio_dir, sfx_dir, sub_dir, qa_dir, logs_dir, ep_tmp):
        d.mkdir(parents=True, exist_ok=True)

    from making_movie.presets import resolve_project_preset

    preset = resolve_project_preset(config.genre_id, config)

    width, height, fps = get_resolution_dims(config.resolution_profile)
    threads = _clamp_threads(config.threads)

    warnings: list[str] = []
    scene_sources: dict[str, int] = {}

    # C2 — lip sync THẬT (Wav2Lip/MuseTalk) chạy trong venv mm_ai; weight phải có local,
    # code KHÔNG BAO GIỜ tự tải (LipSyncWeightsMissing). Thiếu gì thì bỏ qua + cảnh báo
    # (chỉ cảnh báo khi thư mục weight đã tồn tại — dự án thật đã cấu hình lip sync).
    lipsync_weights_root = Path(config.data_root) / "models" / "lipsync"
    lipsync_backend, _ls_backend_dir, lipsync_detail = lip_sync_engine.resolve_lipsync_backend(
        lipsync_weights_root
    )
    lipsync_python = Path(config.data_root) / "envs" / "mm_ai" / "Scripts" / "python.exe"
    lipsync_runner = Path(__file__).resolve().parent / "lipsync_runner.py"
    lipsync_ready = bool(lipsync_backend and lipsync_python.is_file() and lipsync_runner.is_file())
    if not lipsync_ready and lipsync_weights_root.is_dir():
        if lipsync_backend is None:
            _append_unique_warning(warnings, f"lip sync bỏ qua: {lipsync_detail}")
        elif not lipsync_python.is_file():
            _append_unique_warning(
                warnings,
                f"lip sync bỏ qua: thiếu venv AI {lipsync_python} (cần torch cu126)",
            )

    try:
        inbox_map = quota_bridge.scan_inbox_clips(config, episode_plan.episode_num)
        waterfall: MediaWaterfall | None = None
        if config.quota_mode == "hybrid_quota":
            shared_state = Path(config.data_root).resolve() / "_shared_state"
            waterfall = MediaWaterfall(state_dir=shared_state)

        n_scenes = len(episode_plan.scenes)
        scene_entries: list[tuple[Path, float, float, list[str]]] = []
        scene_durations_exact: list[float] = []
        scene_shot_frames: list[list[int]] = []
        shot_cap: int | None = (
            int(max_shots)
            if v3_mode and max_shots is not None and int(max_shots) > 0
            else None
        )
        is_preview = shot_cap is not None
        active_scenes: list[SceneSpec] = []
        remaining_shots = shot_cap if shot_cap is not None else 0

        shot_director_cls = (
            importlib.import_module("making_movie.shot_director").ShotDirector
            if v3_mode
            else None
        )
        director = shot_director_cls() if shot_director_cls is not None else None

        default_sherpa_dir = Path(config.data_root) / "models" / "tts_vi"
        sherpa_dir_arg = default_sherpa_dir if default_sherpa_dir.is_dir() else None
        default_vieneu_dir = Path(config.data_root) / "models" / "vieneu_tts"
        vieneu_dir_arg = default_vieneu_dir if default_vieneu_dir.is_dir() else None

        dialogue_mode = str(
            getattr(config, "dialogue_prompt_mode", "closeup_only") or "closeup_only"
        ).strip().lower()
        split_has_dpm = False
        split_has_memory = False
        split_has_turn_timings = False
        split_has_varkw = False
        if director is not None:
            try:
                split_params = inspect.signature(director.split_scene_into_shots).parameters
                split_has_varkw = any(
                    p.kind == inspect.Parameter.VAR_KEYWORD for p in split_params.values()
                )
                split_has_dpm = "dialogue_prompt_mode" in split_params or split_has_varkw
                split_has_memory = "memory" in split_params or split_has_varkw
                split_has_turn_timings = "turn_timings" in split_params or split_has_varkw
            except (TypeError, ValueError):
                split_has_dpm = False
                split_has_memory = False
                split_has_turn_timings = False
                split_has_varkw = False

        # 1. Synthesize voices and lock exact frame-quantized scene durations
        for idx, scene in enumerate(episode_plan.scenes):
            if is_preview and remaining_shots <= 0:
                break
            _emit_progress(
                progress_cb,
                f"Synthesizing voice {idx + 1}/{n_scenes} ({scene.scene_id})...",
                0.04 + 0.18 * (idx / n_scenes),
            )
            voice_target = audio_dir / f"{scene.scene_id}_voice.mp3"
            voice_notices: list[str] = []
            scene_turn_timings: list[dict[str, Any]] = []
            actual_voice, _raw_dur, tts_backend = _synthesize_scene_audio_with_turns(
                config,
                scene,
                voice_target,
                bible=bible,
                memory=active_memory,
                episode_plan=episode_plan,
                story_engine_mod=story_engine,
                allow_network_tts=allow_network_tts,
                sherpa_dir_arg=sherpa_dir_arg,
                vieneu_dir_arg=vieneu_dir_arg,
                voice_notices=voice_notices,
                turn_timings_out=scene_turn_timings,
            )
            for vn in voice_notices:
                _append_unique_warning(warnings, vn)
            measured_tts_sec = measure_duration_sec(actual_voice)
            scene.measured_audio_sec = round(measured_tts_sec, 4)

            if allow_network_tts and tts_backend != "edge_tts":
                warnings.append(f"{scene.scene_id}: used fallback TTS ({tts_backend})")

            if v3_mode:
                assert director is not None
                raw_dur = max(0.3, measured_tts_sec)
                n_frames = max(1, int(round(raw_dur * fps)))
                scene_dur_exact = n_frames / float(fps)

                existing_shots = list(scene.shots or [])
                existing_sum = sum(float(sh.duration_sec or 0.0) for sh in existing_shots)
                has_explicit_stateful_shots = bool(
                    len(existing_shots) > 1
                    and not getattr(scene, "acting_beats", None)
                    and any(
                        str(getattr(sh, "end_frame_path", "") or "").strip()
                        or bool(getattr(sh, "mutates_setup_ids", None))
                        for sh in existing_shots
                    )
                )
                if not has_explicit_stateful_shots and (
                    not existing_shots
                    or (measured_tts_sec > 5.5 and len(existing_shots) <= 1)
                    or abs(existing_sum - measured_tts_sec) > 0.5
                ):
                    split_kw: dict[str, Any] = {"bible": bible, "preset": preset}
                    if split_has_dpm:
                        split_kw["dialogue_prompt_mode"] = dialogue_mode
                    if split_has_memory and active_memory is not None:
                        split_kw["memory"] = active_memory
                    if split_has_turn_timings and scene_turn_timings:
                        split_kw["turn_timings"] = scene_turn_timings
                    scene.shots = director.split_scene_into_shots(
                        scene,
                        measured_tts_sec,
                        **split_kw,
                    )
                elif dialogue_mode in {"closeup_only", "always_silent", "all_visible_speakers"}:
                    shot_director_mod = importlib.import_module("making_movie.shot_director")
                    classify_fn = getattr(shot_director_mod, "_classify_dialogue_blocking", None)
                    sync_actor_fn = getattr(
                        shot_director_mod, "sync_actor_motion_for_dialogue_mode", None
                    )
                    pick_subj_fn = getattr(shot_director_mod, "_pick_subject_short_name", None)
                    resolve_blocking_fn = getattr(
                        shot_director_mod, "resolve_spatial_blocking", None
                    )
                    has_vis = bool(
                        [
                            c
                            for c in (scene.characters_present or [])
                            if str(c).strip().lower() != "narrator"
                        ]
                        or (scene.speaker_name and scene.speaker_name.lower() != "narrator")
                    )
                    scene_subj = (
                        pick_subj_fn(scene, bible)
                        if callable(pick_subj_fn)
                        else (
                            scene.speaker_name
                            if scene.speaker_name and scene.speaker_name.lower() != "narrator"
                            else "The protagonist"
                        )
                    )
                    blocking = (
                        resolve_blocking_fn(
                            scene.narration_text or scene.subtitle_text,
                            scene.visual_prompt,
                            scene.setting_key,
                            subject_name=scene_subj,
                            characters_present=scene.characters_present,
                        )
                        if callable(resolve_blocking_fn)
                        else None
                    )
                    # A1 — ép shot thoại về setup cận thấy người nói TRƯỚC khi phân loại
                    # lại blocking (setup_scale_map dựng từ scene.camera_setups).
                    repair_cov_fn = getattr(shot_director_mod, "repair_dialogue_coverage", None)
                    if callable(repair_cov_fn):
                        try:
                            for cov_note in repair_cov_fn(scene, existing_shots) or []:
                                _append_unique_warning(warnings, cov_note)
                        except Exception as cov_exc:  # pragma: no cover - biên bảo vệ
                            _append_unique_warning(
                                warnings,
                                f"{scene.scene_id}: dialogue coverage repair lỗi: {cov_exc}",
                            )
                    setup_scale_map = {
                        cs.setup_id: str(cs.shot_scale or "").upper()
                        for cs in (getattr(scene, "camera_setups", None) or [])
                        if getattr(cs, "setup_id", "")
                    }
                    classify_has_v52_kw = False
                    classify_has_shot_chars = False
                    if callable(classify_fn):
                        try:
                            c_params = inspect.signature(classify_fn).parameters
                            has_vk = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in c_params.values())
                            classify_has_v52_kw = "shot_dialogue_text" in c_params or has_vk
                            classify_has_shot_chars = "shot_characters_present" in c_params or has_vk
                        except (TypeError, ValueError):
                            classify_has_v52_kw = False
                            classify_has_shot_chars = False

                    for sh in existing_shots:
                        is_v52_shot = bool(
                            getattr(sh, "setup_id", "")
                            or getattr(sh, "flow_job_mode", "") == "frames_to_video"
                        )
                        prev_spoken = bool(sh.spoken_in_flow_prompt)
                        sh_chars = [
                            str(c).strip()
                            for c in (sh.characters_present or scene.characters_present or [])
                            if str(c).strip()
                        ]
                        sh_vis_actors = [c.lower() for c in sh_chars if c.lower() != "narrator"]
                        sh_has_vis = bool(sh_vis_actors) if sh.characters_present else has_vis
                        sh_sp_id_low = str(getattr(sh, "speaker_id", "") or "").strip().lower()
                        sh_is_listener = bool(
                            sh.blocking_mode == "listener_reaction"
                            or (
                                sh_sp_id_low
                                and sh_sp_id_low != "narrator"
                                and sh_vis_actors
                                and sh_sp_id_low not in sh_vis_actors
                            )
                        )
                        if callable(classify_fn):
                            if is_v52_shot and classify_has_v52_kw:
                                sh_has_dlg = bool((sh.dialogue_text or "").strip())
                                c_kw: dict[str, Any] = {
                                    "shot_dialogue_text": sh.dialogue_text,
                                    "shot_speaker_role": sh.speaker_role,
                                    "shot_speaker_name": sh.speaker_name,
                                    "shot_speaker_id": getattr(sh, "speaker_id", ""),
                                    "beat_kind": "dialogue" if sh_has_dlg else "silent_acting",
                                    "listener_reaction": sh_is_listener,
                                    "setup_scale": setup_scale_map.get(getattr(sh, "setup_id", ""), ""),
                                }
                                if classify_has_shot_chars:
                                    c_kw["shot_characters_present"] = sh_chars
                                sp_flag, blk_mode = classify_fn(
                                    scene,
                                    sh.shot_type,
                                    sh_has_vis,
                                    dialogue_mode,
                                    **c_kw,
                                )
                            else:
                                sp_flag, blk_mode = classify_fn(
                                    scene, sh.shot_type, sh_has_vis, dialogue_mode
                                )
                            sh.spoken_in_flow_prompt = bool(sp_flag)
                            sh.blocking_mode = str(blk_mode)
                        elif dialogue_mode == "always_silent" and sh.spoken_in_flow_prompt:
                            sh.spoken_in_flow_prompt = False
                            if sh.blocking_mode == "closeup_lipsync":
                                sh.blocking_mode = "silent_acting"

                        if sh.actor_motion_prompt and sh.actor_motion_prompt.strip():
                            if is_v52_shot:
                                if prev_spoken and not sh.spoken_in_flow_prompt:
                                    sh.actor_motion_prompt = sh.actor_motion_prompt.replace(
                                        "speaks naturally in Vietnamese with realistic lip movement; ",
                                        "",
                                    ).replace(
                                        "speaks naturally in Vietnamese with realistic lip movement",
                                        "maintains expressive natural emotion",
                                    )
                                continue
                            sh_subj = (
                                sh.speaker_name
                                if sh.speaker_name and sh.speaker_name.lower() != "narrator"
                                else scene_subj
                            )
                            if callable(sync_actor_fn):
                                sh.actor_motion_prompt = sync_actor_fn(
                                    sh.actor_motion_prompt,
                                    spoken_in_flow_prompt=bool(sh.spoken_in_flow_prompt),
                                    shot_type=sh.shot_type,
                                    blocking=blocking,
                                    subject_label=sh_subj,
                                )
                            elif not sh.spoken_in_flow_prompt:
                                sh.actor_motion_prompt = sh.actor_motion_prompt.replace(
                                    "speaks concisely in Vietnamese with natural lip synchronization, "
                                    "expressive facial emotion, blinking eyes, and subtle head micro-tilts",
                                    "shows expressive facial emotion, blinking eyes, subtle head micro-tilts, "
                                    "and natural breathing micro-motion without spoken English dialogue",
                                )
                            else:
                                sh.actor_motion_prompt = sh.actor_motion_prompt.replace(
                                    "without spoken English dialogue",
                                    "with natural Vietnamese spoken lip-sync",
                                )

                frames_alloc = _allocate_shot_frames(scene.shots, n_frames, fps)
                cursor_f = 0
                for sh_i, sh in enumerate(scene.shots):
                    sh_f = frames_alloc[sh_i]
                    sh.audio_slice_start = round(cursor_f / float(fps), 3)
                    cursor_f += sh_f
                    sh.audio_slice_end = round(cursor_f / float(fps), 3)
                    sh.duration_sec = round(sh_f / float(fps), 3)

                if is_preview and len(scene.shots) > remaining_shots:
                    kept_shots = list(scene.shots[:remaining_shots])
                    kept_frames = list(frames_alloc[:remaining_shots])
                    partial_frames = max(1, sum(kept_frames))
                    partial_dur_exact = partial_frames / float(fps)
                    cap_voice_wav = _slice_shot_audio_wav(
                        actual_voice,
                        0.0,
                        kept_shots[-1].audio_slice_end,
                        ep_tmp / f"{scene.scene_id}_voice_cap.wav",
                    )
                    partial_text = " ".join(
                        sh.dialogue_text.strip()
                        for sh in kept_shots
                        if sh.dialogue_text and sh.dialogue_text.strip()
                    ).strip()
                    preview_scene = dataclasses.replace(
                        scene,
                        shots=kept_shots,
                        subtitle_text=partial_text or scene.subtitle_text,
                        narration_text=partial_text or scene.narration_text,
                    )
                    active_scenes.append(preview_scene)
                    scene_shot_frames.append(kept_frames)
                    scene_entries.append(
                        (
                            cap_voice_wav or actual_voice,
                            partial_dur_exact,
                            partial_dur_exact,
                            list(scene.sfx_cues),
                        )
                    )
                    scene_durations_exact.append(partial_dur_exact)
                    remaining_shots = 0
                    break

                active_scenes.append(scene)
                scene_shot_frames.append(frames_alloc)
                if is_preview:
                    remaining_shots -= len(scene.shots)
            else:
                raw_dur = max(measured_tts_sec + 0.6, float(scene.target_duration_sec or 0.0))
                n_frames = max(1, int(round(raw_dur * fps)))
                scene_dur_exact = n_frames / float(fps)
                active_scenes.append(scene)

            scene_entries.append(
                (actual_voice, measured_tts_sec, scene_dur_exact, list(scene.sfx_cues))
            )
            scene_durations_exact.append(scene_dur_exact)

        # 2. Ensure 3D character portraits, acquire visuals, and render per-scene video-only segments
        ensure_portraits_fn = getattr(story_engine, "ensure_character_portraits", None)
        if callable(ensure_portraits_fn):
            _emit_progress(progress_cb, "Ensuring 3D character portraits...", 0.21)
            ensure_portraits_fn(config, bible)

        secrets = secrets_store.resolve_runtime_secrets(config.data_root)
        ai_client = ZeroKeyMediaClient(
            data_root=config.data_root,
            hf_token=secrets.hf_token,
            hf_tokens=secrets.hf_tokens,
        )

        seg_files: list[Path] = []
        seg_meta: list[dict[str, Any]] = []  # C1: metadata theo scene cho gate chống trôi ảnh
        seg_encoders: list[str] = []
        preserve_raw_flow = bool(getattr(config, "preserve_raw_flow_audio", True))
        raw_flow_shot_entries: list[tuple[Path | None, float]] = []
        raw_flow_dir = audio_dir / "raw_flow"

        if v3_mode:
            video_motion_router = importlib.import_module("making_movie.video_motion_router")
            shots_dir = ep_dir / "shots"
            shots_dir.mkdir(parents=True, exist_ok=True)
            norm_shots_dir = ep_dir / "normalized_shots"
            if not is_preview:
                norm_shots_dir.mkdir(parents=True, exist_ok=True)
            ep_norm_paths: list[Path] = []
            shot_audio_dir = ep_tmp / "shot_audio"
            shot_audio_dir.mkdir(parents=True, exist_ok=True)

            # Pre-check reusable cached shots so BatchShotPlanner plans only uncached shots
            reused_shot_ids: set[str] = set()
            uncached_shots: list[ShotSpec] = []
            for idx, scene in enumerate(active_scenes):
                scene_reroll = scene.scene_id.strip().lower() in reroll_set
                for sh_idx, shot in enumerate(scene.shots):
                    shot_reroll = scene_reroll or (shot.shot_id.strip().lower() in reroll_set)
                    persistent_mp4 = shots_dir / f"{shot.shot_id}.mp4"
                    shot_reused = False
                    if not shot_reroll:
                        cand_paths: list[Path] = []
                        if shot.visual_asset_path:
                            cand_paths.append(Path(shot.visual_asset_path))
                        if persistent_mp4 not in cand_paths:
                            cand_paths.append(persistent_mp4)
                        for cand in cand_paths:
                            if not cand.is_file() or cand.stat().st_size <= 0:
                                continue
                            try:
                                if enforce_qa:
                                    visual_qa_gate.check_video_segment_quality(
                                        cand, context=f"reuse:{shot.shot_id}"
                                    )
                                    visual_qa_gate.check_non_rigid_video_motion(
                                        cand, context=f"reuse:{shot.shot_id}"
                                    )
                                if cand.resolve() != persistent_mp4.resolve():
                                    shutil.copy2(cand, persistent_mp4)
                                shot.visual_asset_path = str(persistent_mp4)
                                if not shot.visual_source_tier:
                                    shot.visual_source_tier = "tier2_flow_studio"
                                shot_reused = True
                                break
                            except Exception:
                                continue
                    if shot_reused:
                        reused_shot_ids.add(shot.shot_id)
                    else:
                        uncached_shots.append(shot)

            # Optional multi-account FlowAccountLedger & BatchShotPlanner routing
            ledger_mod = None
            launcher_mod = None
            bridge_mod = None
            try:
                ledger_mod = importlib.import_module("making_movie.flow_account_ledger")
            except ImportError:
                ledger_mod = None
            try:
                launcher_mod = importlib.import_module("making_movie.flow_browser_launcher")
            except ImportError:
                launcher_mod = None
            try:
                bridge_mod = importlib.import_module("making_movie.flow_studio_bridge")
            except ImportError:
                bridge_mod = None

            active_bridge = (
                flow_bridge
                if flow_bridge is not None
                else (bridge_mod.get_active_flow_bridge() if bridge_mod is not None else None)
            )
            flow_ready = bool(
                active_bridge is not None
                and getattr(active_bridge, "is_running", False)
                and active_bridge.healthy_slots()
            )
            account_ledger: Any | None = None
            shot_assignments: dict[str, tuple[str, str, int | None, int]] = {}
            flow_pool_policy = str(getattr(config, "flow_pool_policy", "ultra_priority") or "ultra_priority")
            allow_watermarked_free = bool(getattr(config, "allow_watermarked_free", False))
            flow_model_mode = str(getattr(config, "flow_model_mode", "omni_flash") or "omni_flash")

            if flow_ready and ledger_mod is not None and uncached_shots:
                try:
                    ledger_cls = getattr(ledger_mod, "FlowAccountLedger", None)
                    planner_cls = getattr(ledger_mod, "BatchShotPlanner", None)
                    if ledger_cls is not None:
                        cand_ledger = ledger_cls(config.data_root)
                        if hasattr(cand_ledger, "refresh_due_resets"):
                            cand_ledger.refresh_due_resets()
                        if cand_ledger.list_accounts():
                            account_ledger = cand_ledger
                            if planner_cls is not None:
                                planner = planner_cls()
                                plan_report = planner.split_shots_into_batches(
                                    uncached_shots,
                                    account_ledger,
                                    policy=flow_pool_policy,
                                    model_mode=flow_model_mode,
                                    allow_watermarked_free=allow_watermarked_free,
                                )
                                shot_assignments, batch_warns = _extract_batch_assignments(
                                    plan_report, account_ledger, flow_model_mode
                                )
                                for bw in batch_warns:
                                    _append_unique_warning(warnings, bw)
                except Exception as exc:
                    _append_unique_warning(warnings, f"FlowAccountLedger scheduling skipped: {exc}")

            resolve_fn = video_motion_router.resolve_shot_video
            resolve_sig_target = getattr(resolve_fn, "side_effect", None)
            if not callable(resolve_sig_target):
                resolve_sig_target = resolve_fn
            try:
                resolve_params = inspect.signature(resolve_sig_target).parameters
                resolve_has_varkw = any(
                    p.kind == inspect.Parameter.VAR_KEYWORD for p in resolve_params.values()
                )
            except (TypeError, ValueError):
                resolve_params = {}
                resolve_has_varkw = False

            total_shots = max(1, sum(len(sc.shots) for sc in active_scenes))
            done_shots = 0

            # V5.2 Stage-1: Generate / lock Tripod Master Camera Setup keyframes & contact sheet
            eff_pause_at_kf = (
                bool(pause_at_keyframes)
                if pause_at_keyframes is not None
                else bool(getattr(config, "pause_at_keyframes", False))
            )
            ensure_kf_fn = getattr(video_motion_router, "ensure_scene_setup_keyframes", None)
            contact_sheet_paths: list[Path] = []
            if callable(ensure_kf_fn):
                keyframes_dir = ep_dir / "keyframes"
                for sc_kf in active_scenes:
                    if not getattr(sc_kf, "camera_setups", None):
                        continue
                    _emit_progress(
                        progress_cb,
                        f"Stage 1: Locking tripod setup keyframes ({sc_kf.scene_id})...",
                        0.215,
                    )
                    sc_reroll_kf = sc_kf.scene_id.strip().lower() in reroll_set
                    sheet_p = ensure_kf_fn(
                        sc_kf,
                        config,
                        bible,
                        keyframes_dir,
                        flow_bridge=active_bridge,
                        bridge_port=bridge_port,
                        media_client=ai_client,
                        secrets=secrets,
                        force_reroll=sc_reroll_kf,
                        enforce_qa=enforce_qa,
                    )
                    if sheet_p is not None and Path(sheet_p).is_file():
                        contact_sheet_paths.append(Path(sheet_p))

            if eff_pause_at_kf:
                story_engine.save_storyboard(episode_plan, ep_dir / "storyboard.json")
                primary_sheet = contact_sheet_paths[0] if contact_sheet_paths else (ep_dir / "storyboard.json")
                return RenderJobResult(
                    ok=True,
                    episode_num=int(episode_plan.episode_num),
                    output_mp4=str(primary_sheet),
                    srt_path="",
                    ass_path="",
                    qa_frames=[str(p) for p in contact_sheet_paths],
                    duration_sec=round(float(sum(scene_durations_exact)), 3),
                    size_bytes=int(primary_sheet.stat().st_size) if primary_sheet.is_file() else 0,
                    encoder_used="paused_at_keyframes",
                    scene_sources={"stage1_keyframes": len(contact_sheet_paths)},
                    warnings=warnings,
                )

            for idx, (scene, scene_dur_exact) in enumerate(
                zip(active_scenes, scene_durations_exact)
            ):
                voice_path = scene_entries[idx][0]
                frames_alloc = scene_shot_frames[idx]
                scene_reroll = scene.scene_id.strip().lower() in reroll_set
                prev_shot_mp4: Path | None = None
                prev_last_png_qa: Path | None = None
                scene_setup_objs: dict[str, Any] = {
                    str(cs.setup_id): cs
                    for cs in (getattr(scene, "camera_setups", None) or [])
                    if getattr(cs, "setup_id", "")
                }
                scene_setup_anchors: dict[str, Path] = {}
                for sid_a, cs_a in scene_setup_objs.items():
                    act_a = (
                        cs_a.active_anchor_path()
                        if hasattr(cs_a, "active_anchor_path")
                        else str(getattr(cs_a, "anchor_keyframe_path", "") or "").strip()
                    )
                    if act_a and Path(act_a).is_file():
                        scene_setup_anchors[sid_a] = Path(act_a)
                shot_norm_segments: list[Path] = []
                native_overlays_for_scene: list[tuple[Path, float, float]] = []

                for sh_idx, shot in enumerate(scene.shots):
                    _emit_progress(
                        progress_cb,
                        f"Resolving generative shot {done_shots + 1}/{total_shots} ({shot.shot_id})...",
                        0.22 + 0.50 * (done_shots / total_shots),
                    )
                    n_sh_frames = frames_alloc[sh_idx]
                    shot_dur_exact = n_sh_frames / float(fps)
                    shot_reroll = scene_reroll or (shot.shot_id.strip().lower() in reroll_set)
                    persistent_mp4 = shots_dir / f"{shot.shot_id}.mp4"
                    persistent_last_png = shots_dir / f"{shot.shot_id}_last.png"

                    slice_wav = _slice_shot_audio_wav(
                        voice_path,
                        shot.audio_slice_start,
                        shot.audio_slice_end,
                        shot_audio_dir / f"{shot.shot_id}.wav",
                    )

                    reused = shot.shot_id in reused_shot_ids
                    if not reused:
                        assigned_slot, assigned_acc, assigned_u, est_cost = shot_assignments.get(
                            shot.shot_id, ("", "", None, 0)
                        )
                        if (
                            account_ledger is not None
                            and assigned_acc
                            and hasattr(account_ledger, "get_account")
                        ):
                            try:
                                cur_rec = account_ledger.get_account(assigned_acc)
                                if cur_rec is not None and (
                                    not getattr(cur_rec, "enabled", True)
                                    or float(getattr(cur_rec, "cooldown_until", 0.0) or 0.0) > time.time()
                                    or int(getattr(cur_rec, "remaining_credits", 0) or 0)
                                    <= int(getattr(cur_rec, "min_credit_threshold", 0) or 0)
                                ):
                                    assigned_slot, assigned_acc, assigned_u, est_cost = ("", "", None, 0)
                            except Exception:
                                pass
                        if (
                            account_ledger is not None
                            and not assigned_acc
                            and hasattr(account_ledger, "select_account")
                        ):
                            try:
                                sel = account_ledger.select_account(
                                    flow_pool_policy,
                                    flow_model_mode,
                                    shot_dur_exact,
                                    allow_watermarked_free=allow_watermarked_free,
                                )
                                if getattr(sel, "warning_message", ""):
                                    _append_unique_warning(warnings, sel.warning_message)
                                if getattr(sel, "account", None) is not None:
                                    acc_obj = sel.account
                                    assigned_acc = str(getattr(acc_obj, "account_id", "") or "")
                                    assigned_slot = str(getattr(acc_obj, "slot_id", "") or "")
                                    u_raw = getattr(acc_obj, "authuser_index", None)
                                    assigned_u = int(u_raw) if u_raw is not None else None
                                    est_fn = getattr(account_ledger, "estimated_shot_cost", None)
                                    if callable(est_fn):
                                        est_cost = int(
                                            est_fn(
                                                flow_model_mode,
                                                shot_dur_exact,
                                                str(getattr(acc_obj, "tier", "free") or "free"),
                                            )
                                        )
                            except Exception:
                                pass

                        def _maybe_switch_slot(target_slot: str, target_u: int | None) -> None:
                            if not target_slot or target_u is None or launcher_mod is None:
                                return
                            switch_fn = getattr(launcher_mod, "switch_slot_account", None)
                            if not callable(switch_fn):
                                return
                            cur_u = _get_bridge_slot_authuser(active_bridge, target_slot)
                            if (cur_u is not None and cur_u != target_u) or (cur_u is None and target_u > 0):
                                try:
                                    switch_fn(
                                        target_slot,
                                        target_u,
                                        data_root=config.data_root,
                                        bridge=active_bridge,
                                    )
                                except Exception as sw_exc:
                                    _append_unique_warning(
                                        warnings,
                                        f"Switch account warning ({target_slot}/u/{target_u}): {sw_exc}",
                                    )

                        def _call_resolve(
                            acc_id: str,
                            u_idx: int | None,
                            slot_id_val: str,
                            est_cost_val: int,
                        ) -> tuple[str, Path, bool]:
                            deducted_for_attempt = [False]

                            def _on_harvested(src_tier: str, _clip_path: Path) -> None:
                                if (
                                    not deducted_for_attempt[0]
                                    and account_ledger is not None
                                    and acc_id
                                    and src_tier == "tier2_flow_studio"
                                    and est_cost_val > 0
                                    and hasattr(account_ledger, "deduct_credits")
                                ):
                                    account_ledger.deduct_credits(acc_id, est_cost_val)
                                    deducted_for_attempt[0] = True

                            r_kwargs: dict[str, Any] = {
                                "scene": scene,
                                "audio_path": slice_wav,
                                "prev_shot_mp4": prev_shot_mp4,
                                "flow_bridge": active_bridge,
                                "bridge_port": bridge_port,
                                "media_client": ai_client,
                                "secrets": secrets,
                                "force_reroll": shot_reroll,
                                "enforce_qa": enforce_qa,
                                "episode_num": episode_plan.episode_num,
                            }
                            shot_end_str = str(getattr(shot, "end_frame_path", "") or "").strip()
                            if (
                                (resolve_has_varkw or "end_image_path" in resolve_params)
                                and shot_end_str
                                and Path(shot_end_str).is_file()
                            ):
                                r_kwargs["end_image_path"] = Path(shot_end_str)
                            if (resolve_has_varkw or "memory" in resolve_params) and active_memory is not None:
                                r_kwargs["memory"] = active_memory
                            if resolve_has_varkw or "on_flow_harvested" in resolve_params:
                                r_kwargs["on_flow_harvested"] = _on_harvested
                            if account_ledger is not None:
                                opt_r: dict[str, Any] = {
                                    "account_id": acc_id,
                                    "authuser_index": u_idx,
                                    "target_slot_id": slot_id_val,
                                    "account_ledger": account_ledger,
                                }
                                for rk, rv in opt_r.items():
                                    if (resolve_has_varkw or rk in resolve_params) and rv not in ("", None):
                                        r_kwargs[rk] = rv
                            tier_res, path_res = resolve_fn(
                                shot,
                                config,
                                bible,
                                shots_dir,
                                **r_kwargs,
                            )
                            return tier_res, path_res, deducted_for_attempt[0]

                        _maybe_switch_slot(assigned_slot, assigned_u)
                        try:
                            source_tier, resolved_mp4, already_deducted = _call_resolve(
                                assigned_acc, assigned_u, assigned_slot, est_cost
                            )
                            if (
                                not already_deducted
                                and account_ledger is not None
                                and assigned_acc
                                and source_tier == "tier2_flow_studio"
                                and est_cost > 0
                                and hasattr(account_ledger, "deduct_credits")
                            ):
                                account_ledger.deduct_credits(assigned_acc, est_cost)
                        except Exception as res_exc:
                            if (
                                account_ledger is None
                                or not assigned_acc
                                or not (
                                    hasattr(account_ledger, "mark_account_exhausted")
                                    or hasattr(account_ledger, "update_account")
                                )
                            ):
                                raise
                            _record_shot_account_failure(
                                account_ledger,
                                assigned_acc,
                                res_exc,
                                warnings,
                                shot_id=shot.shot_id,
                            )
                            tried_accounts: set[str] = {assigned_acc}
                            max_failovers = 1
                            if hasattr(account_ledger, "list_accounts"):
                                try:
                                    max_failovers = max(1, min(10, len(account_ledger.list_accounts())))
                                except Exception:
                                    max_failovers = 1
                            resolved_ok = False
                            last_exc: Exception = res_exc
                            for _ in range(max_failovers):
                                sel2 = (
                                    account_ledger.select_account(
                                        flow_pool_policy,
                                        flow_model_mode,
                                        shot_dur_exact,
                                        allow_watermarked_free=allow_watermarked_free,
                                    )
                                    if hasattr(account_ledger, "select_account")
                                    else None
                                )
                                next_acc = getattr(sel2, "account", None) if sel2 is not None else None
                                n_acc_id = str(getattr(next_acc, "account_id", "") or "") if next_acc is not None else ""
                                if not n_acc_id or n_acc_id in tried_accounts:
                                    break
                                tried_accounts.add(n_acc_id)
                                if getattr(sel2, "warning_message", ""):
                                    _append_unique_warning(warnings, sel2.warning_message)
                                n_slot = str(getattr(next_acc, "slot_id", "") or "")
                                nu_raw = getattr(next_acc, "authuser_index", None)
                                n_u = int(nu_raw) if nu_raw is not None else None
                                est_fn = getattr(account_ledger, "estimated_shot_cost", None)
                                n_cost = (
                                    int(
                                        est_fn(
                                            flow_model_mode,
                                            shot_dur_exact,
                                            str(getattr(next_acc, "tier", "free") or "free"),
                                        )
                                    )
                                    if callable(est_fn)
                                    else est_cost
                                )
                                _maybe_switch_slot(n_slot, n_u)
                                try:
                                    source_tier, resolved_mp4, already_deducted_2 = _call_resolve(
                                        n_acc_id, n_u, n_slot, n_cost
                                    )
                                    if (
                                        not already_deducted_2
                                        and source_tier == "tier2_flow_studio"
                                        and n_cost > 0
                                        and hasattr(account_ledger, "deduct_credits")
                                    ):
                                        account_ledger.deduct_credits(n_acc_id, n_cost)
                                    resolved_ok = True
                                    break
                                except Exception as retry_exc:
                                    last_exc = retry_exc
                                    _record_shot_account_failure(
                                        account_ledger,
                                        n_acc_id,
                                        retry_exc,
                                        warnings,
                                        shot_id=shot.shot_id,
                                    )
                            if not resolved_ok:
                                raise last_exc

                        if Path(resolved_mp4).resolve() != persistent_mp4.resolve():
                            shutil.copy2(resolved_mp4, persistent_mp4)
                        shot.visual_source_tier = source_tier
                        shot.visual_asset_path = str(persistent_mp4)

                    # Extract raw Flow audio BEFORE _normalize_shot_clip_1x strips audio via -an
                    keep_native_audio = False
                    raw_wav: Path | None = None
                    if preserve_raw_flow:
                        extract_fn = getattr(audio_engine, "extract_raw_flow_audio", None)
                        if callable(extract_fn):
                            raw_wav = extract_fn(
                                persistent_mp4,
                                raw_flow_dir / f"{shot.shot_id}_raw.wav",
                                target_duration_sec=shot_dur_exact,
                            )
                        raw_flow_shot_entries.append((raw_wav, shot_dur_exact))
                        keep_native_audio, native_energy = _should_keep_native_flow_speech(
                            shot, persistent_mp4, config
                        )
                        if keep_native_audio and raw_wav is not None and Path(raw_wav).is_file():
                            native_overlays_for_scene.append(
                                (
                                    Path(raw_wav),
                                    float(getattr(shot, "audio_slice_start", 0.0) or 0.0),
                                    shot_dur_exact,
                                )
                            )
                            _append_unique_warning(
                                warnings,
                                f"[HybridNative] Kept native lip-synced audio for {shot.shot_id} "
                                f"(mean={native_energy.get('mean_db')} dB)",
                            )

                    tier_key = shot.visual_source_tier or "tier2_flow_studio"
                    scene_sources[tier_key] = scene_sources.get(tier_key, 0) + 1

                    norm_shot_mp4 = ep_tmp / f"shot_{idx:03d}_{sh_idx:03d}.mp4"
                    has_dual_end = bool(
                        str(getattr(shot, "end_frame_path", "") or "").strip()
                        or bool(getattr(shot, "mutates_setup_ids", None))
                    )
                    norm_path, norm_enc = _normalize_shot_clip_1x(
                        persistent_mp4,
                        norm_shot_mp4,
                        width=width,
                        height=height,
                        fps=fps,
                        target_frames=n_sh_frames,
                        threads=threads,
                        prefer_nvenc=prefer_nvenc,
                        fast_intermediate=bool(config.burn_subtitles),
                        preserve_end_frame=has_dual_end,
                    )
                    # C2 — khớp khẩu hình THẬT cho shot nói (Wav2Lip/MuseTalk trong venv mm_ai).
                    # V5.4: giữ nguyên khẩu hình gốc khi Hybrid Native Speech PASS (không ghi đè MuseTalk).
                    if lipsync_ready and _shot_needs_lipsync(shot) and not keep_native_audio:
                        _emit_progress(
                            progress_cb,
                            f"Lip sync {shot.shot_id} ({done_shots + 1}/{total_shots})...",
                            0.22 + 0.50 * (done_shots / total_shots),
                        )
                        ls_norm = _apply_shot_lipsync(
                            shot=shot,
                            norm_path=norm_path,
                            slice_wav=slice_wav,
                            out_dir=ep_tmp,
                            backend=lipsync_backend,
                            weights_root=lipsync_weights_root,
                            python_bin=lipsync_python,
                            runner_script=lipsync_runner,
                            width=width,
                            height=height,
                            fps=fps,
                            target_frames=n_sh_frames,
                            threads=threads,
                            prefer_nvenc=prefer_nvenc,
                            fast_intermediate=bool(config.burn_subtitles),
                            preserve_end_frame=has_dual_end,
                            warnings=warnings,
                        )
                        if ls_norm is not None:
                            norm_path = ls_norm
                    if not is_preview:
                        cached_norm_dst = norm_shots_dir / f"{shot.shot_id}.mp4"
                        tmp_cache_mp4 = norm_shots_dir / f".{shot.shot_id}.{uuid.uuid4().hex[:6]}.tmp.mp4"
                        shutil.copy2(norm_path, tmp_cache_mp4)
                        os.replace(tmp_cache_mp4, cached_norm_dst)
                        ep_norm_paths.append(cached_norm_dst)
                        shot_norm_segments.append(cached_norm_dst)
                        final_norm_mp4 = cached_norm_dst
                    else:
                        shot_norm_segments.append(norm_path)
                        final_norm_mp4 = norm_path

                    # V5.2 Continuity Fix: extract _last.png & chain prev_shot_mp4 from the TRIMMED normalized clip
                    # actually shown on screen (eliminating the 1.4s unshown Veo tail jump bug!).
                    if not (
                        reused
                        and persistent_last_png.is_file()
                        and persistent_last_png.stat().st_size > 0
                    ):
                        try:
                            video_motion_router.extract_last_frame(
                                final_norm_mp4, persistent_last_png
                            )
                        except Exception:
                            pass

                    if enforce_qa:
                        eff_trans_qa = str(getattr(shot, "transition_kind", "") or "").strip().lower()
                        if not eff_trans_qa:
                            eff_trans_qa = (
                                "seamless_chain"
                                if (shot.chain_from_prev_last_frame and not getattr(shot, "scene_cut_reset", False))
                                else "angle_cut"
                            )
                        anchor_for_qa = scene_setup_anchors.get(str(getattr(shot, "setup_id", "") or ""))
                        if (sh_idx > 0 and prev_last_png_qa is not None) or (
                            eff_trans_qa == "return_to_setup" and anchor_for_qa is not None
                        ):
                            try:
                                cur_first_qa = _extract_first_frame(
                                    final_norm_mp4,
                                    ep_tmp / f"qa_first_{shot.shot_id}.png",
                                )
                                cont_qa = visual_qa_gate.check_shot_transition_continuity(
                                    prev_last_png_qa,
                                    cur_first_qa,
                                    eff_trans_qa,
                                    setup_anchor_frame=anchor_for_qa,
                                )
                                if not cont_qa.get("ok", True):
                                    _append_unique_warning(
                                        warnings,
                                        f"Transition continuity warning on {shot.shot_id} ({eff_trans_qa}): "
                                        f"hist_cosine={float(cont_qa.get('hist_cosine', 0.0)):.3f}, "
                                        f"luma_mad={float(cont_qa.get('luma_mad', 0.0)):.4f}",
                                    )
                            except Exception:
                                pass
                        try:
                            built_shot_prompt = (
                                director.build_shot_video_prompt(
                                    shot,
                                    scene,
                                    bible=bible,
                                    preset=preset,
                                    memory=memory,
                                )
                                if director is not None
                                else f"{shot.camera_prompt} {getattr(shot, 'action_delta_en', '') or shot.actor_motion_prompt}"
                            )
                            anat_qa = visual_qa_gate.check_anatomy_3layer(
                                final_norm_mp4,
                                shot_prompt=built_shot_prompt,
                                quota_mode="zero_quota",
                            )
                            if not anat_qa.get("ok", True):
                                _append_unique_warning(
                                    warnings,
                                    f"Anatomy QA warning on {shot.shot_id}: {anat_qa.get('defect_reason', 'anatomy_check_failed')}",
                                )
                        except (OSError, RuntimeError, ValueError):
                            pass

                    # V5.3 Stateful Setup Anchor Mutation: once a shot mutates props/posture (e.g. picking 1 sweet potato
                    # from a tray of 3 or washing muddy hands), advance target setup anchors to State_B so subsequent
                    # return_to_setup cuts NEVER rewind reality back to t=0!
                    mut_ids = list(getattr(shot, "mutates_setup_ids", None) or [])
                    post_tag = str(getattr(shot, "post_action_state_tag", "") or "").strip()
                    if not mut_ids and post_tag and getattr(shot, "setup_id", ""):
                        mut_ids = [str(shot.setup_id)]
                    if mut_ids:
                        shot_end_cand = str(getattr(shot, "end_frame_path", "") or "").strip()
                        new_state_png: Path | None = (
                            Path(shot_end_cand)
                            if (shot_end_cand and Path(shot_end_cand).is_file())
                            else (persistent_last_png if persistent_last_png.is_file() else None)
                        )
                        if new_state_png is not None and new_state_png.is_file():
                            for m_sid in mut_ids:
                                cs_mut = scene_setup_objs.get(str(m_sid))
                                if cs_mut is not None and hasattr(cs_mut, "mutate_anchor"):
                                    cs_mut.mutate_anchor(new_state_png, state_tag=post_tag or "mutated")
                                scene_setup_anchors[str(m_sid)] = new_state_png

                    prev_last_png_qa = persistent_last_png if persistent_last_png.is_file() else None
                    prev_shot_mp4 = final_norm_mp4
                    seg_encoders.append(norm_enc)
                    done_shots += 1

                seg_mp4 = ep_tmp / f"seg_{idx:03d}.mp4"
                _concat_video_only_segments(shot_norm_segments, seg_mp4)
                seg_files.append(seg_mp4)
                if native_overlays_for_scene and Path(voice_path).is_file():
                    spliced_voice = _splice_native_speech_over_voice_track(
                        Path(voice_path),
                        native_overlays_for_scene,
                        ep_tmp / f"voice_hybrid_{scene.scene_id}.wav",
                        threads=threads,
                    )
                    if spliced_voice is not None and spliced_voice.is_file():
                        _ve = scene_entries[idx]
                        scene_entries[idx] = (spliced_voice, _ve[1], _ve[2], _ve[3])
                seg_meta.append(
                    {
                        "scene_id": str(getattr(scene, "scene_id", "") or ""),
                        "setting_key": str(getattr(scene, "setting_key", "") or ""),
                    }
                )
                if scene.shots:
                    orig_sc = episode_plan.scenes[idx]
                    orig_sc.visual_source_tier = scene.shots[0].visual_source_tier
                    orig_sc.visual_asset_path = scene.shots[0].visual_asset_path

            if not is_preview and ep_norm_paths:
                manage_normalized_shots_lru(
                    proj_dir,
                    max_bytes=DEFAULT_NORMALIZED_CACHE_MAX_BYTES,
                    protected_paths=set(ep_norm_paths),
                )
        else:
            acquire_fn = quota_bridge.acquire_scene_visual
            try:
                acq_params = inspect.signature(acquire_fn).parameters
                acq_has_varkw = any(
                    p.kind == inspect.Parameter.VAR_KEYWORD for p in acq_params.values()
                )
            except (TypeError, ValueError):
                acq_params = {}
                acq_has_varkw = False

            render_seg_fn = visual_vfx.render_scene_video_segment
            try:
                seg_params = inspect.signature(render_seg_fn).parameters
                seg_has_varkw = any(
                    p.kind == inspect.Parameter.VAR_KEYWORD for p in seg_params.values()
                )
            except (TypeError, ValueError):
                seg_params = {}
                seg_has_varkw = False

            assets_dir = ep_tmp / "assets"
            assets_dir.mkdir(parents=True, exist_ok=True)

            godot_proj_dir: Path | None = None
            if config.use_godot_3d:
                for candidate in (ep_dir / "godot_project", proj_dir / "godot_project"):
                    if (candidate / "project.godot").is_file():
                        godot_proj_dir = candidate
                        break

            for idx, (scene, scene_dur_exact) in enumerate(
                zip(episode_plan.scenes, scene_durations_exact)
            ):
                _emit_progress(
                    progress_cb,
                    f"Rendering scene {idx + 1}/{n_scenes} ({scene.scene_id})...",
                    0.22 + 0.50 * (idx / n_scenes),
                )
                source_tier = ""
                visual_asset: Path | dict[str, Path] | None = None

                if config.use_godot_3d and godot_proj_dir is not None:
                    godot_out = ep_tmp / f"godot_{scene.scene_id}.mp4"
                    n_godot_frames = max(1, int(round(scene_dur_exact * fps)))
                    scene_res = (
                        f"res://scenes/{scene.scene_id}.tscn"
                        if (godot_proj_dir / "scenes" / f"{scene.scene_id}.tscn").is_file()
                        else "res://main.tscn"
                    )
                    try:
                        rendered_godot = visual_vfx.render_godot_scene_optional(
                            godot_proj_dir,
                            scene_res,
                            godot_out,
                            fps=fps,
                            frames=n_godot_frames,
                        )
                        if rendered_godot is not None and rendered_godot.is_file():
                            source_tier = "tier3_godot"
                            visual_asset = rendered_godot
                    except Exception as exc:
                        warnings.append(f"{scene.scene_id}: Godot fallback ({exc})")

                if visual_asset is None:
                    acquire_kwargs: dict[str, Any] = {"waterfall": waterfall}
                    if acq_has_varkw or "ai_client" in acq_params:
                        acquire_kwargs["ai_client"] = ai_client
                    if acq_has_varkw or "secrets" in acq_params:
                        acquire_kwargs["secrets"] = secrets
                    if acq_has_varkw or "force_reroll" in acq_params:
                        acquire_kwargs["force_reroll"] = (
                            scene.scene_id.strip().lower() in reroll_set
                        )
                    source_tier, visual_asset = acquire_fn(
                        scene,
                        config,
                        bible,
                        inbox_map,
                        assets_dir,
                        **acquire_kwargs,
                    )

                scene.visual_source_tier = source_tier
                if isinstance(visual_asset, dict):
                    asset_choice = (
                        visual_asset.get("video")
                        or visual_asset.get("image")
                        or visual_asset.get("preview")
                        or visual_asset
                    )
                    scene.visual_asset_path = str(asset_choice)
                    if "depth" in visual_asset and visual_asset["depth"]:
                        scene.depth_map_path = str(visual_asset["depth"])
                else:
                    scene.visual_asset_path = str(visual_asset)
                scene_sources[source_tier] = scene_sources.get(source_tier, 0) + 1

                seg_mp4 = ep_tmp / f"seg_{idx:03d}.mp4"
                seg_kwargs: dict[str, Any] = {
                    "audio_path": None,
                    "duration_sec": scene_dur_exact,
                    "out_mp4": seg_mp4,
                    "width": width,
                    "height": height,
                    "fps": fps,
                    "preset": preset,
                    "threads": threads,
                    "prefer_nvenc": prefer_nvenc,
                }
                if seg_has_varkw or "enforce_qa" in seg_params:
                    seg_kwargs["enforce_qa"] = enforce_qa
                rendered_seg, seg_enc = render_seg_fn(
                    scene,
                    visual_asset,
                    **seg_kwargs,
                )
                seg_files.append(rendered_seg)
                seg_meta.append(
                    {
                        "scene_id": str(getattr(scene, "scene_id", "") or ""),
                        "setting_key": str(getattr(scene, "setting_key", "") or ""),
                    }
                )
                seg_encoders.append(seg_enc)

        # 3. BGM + Episode Audio Mix
        _emit_progress(progress_cb, "Synthesizing BGM & mixing episode audio...", 0.74)
        total_dur_exact = sum(scene_durations_exact)
        override_path = Path(config.bgm_override_path) if config.bgm_override_path else None
        if override_path is not None and override_path.is_file():
            bgm_path = override_path.resolve()
        else:
            if config.bgm_override_path:
                warnings.append(
                    f"bgm_override_path not found ({config.bgm_override_path}); using procedural BGM"
                )
            bgm_path = (
                ep_tmp / f"bgm_{episode_plan.episode_code}_preview_{shot_cap}.wav"
                if is_preview
                else audio_dir / f"bgm_{episode_plan.episode_code}.wav"
            )
            audio_engine.synthesize_procedural_bgm(
                episode_plan.bgm_mood or preset.bgm_mood,
                max(4.0, total_dur_exact),
                bgm_path,
            )

        mixed_m4a = (
            audio_dir / f"{episode_plan.episode_code}_preview_{shot_cap}shot_mix.m4a"
            if is_preview
            else audio_dir / f"{episode_plan.episode_code}_mix.m4a"
        )
        # V5.3 4-Layer Audio: collect exact shot-timed foley events & speech-free Veo ambient beds
        timed_sfx_events: list[tuple[str, int, float]] = []
        ambient_bed_entries: list[tuple[Path | str, int, float]] = []
        if v3_mode:
            sc_offset_ms = 0.0
            raw_shot_cursor = 0
            prefer_veo_amb = bool(getattr(config, "prefer_veo_ambient_bed", True))
            for sc_mix, sc_dur_mix in zip(active_scenes, scene_durations_exact):
                for sh_mix in getattr(sc_mix, "shots", None) or []:
                    sh_start_ms = int(round((sc_offset_ms + float(getattr(sh_mix, "audio_slice_start", 0.0) or 0.0)) * 1000.0))
                    sh_dur_s = max(0.2, float(getattr(sh_mix, "duration_sec", 0.0) or 0.0))
                    for fc in getattr(sh_mix, "foley_cues_timed", None) or []:
                        if isinstance(fc, dict) and fc.get("tag"):
                            timed_sfx_events.append(
                                (
                                    str(fc["tag"]),
                                    sh_start_ms + max(0, int(fc.get("offset_ms") or 0)),
                                    float(fc.get("gain") or 0.45),
                                )
                            )
                    if (
                        prefer_veo_amb
                        and preserve_raw_flow
                        and raw_shot_cursor < len(raw_flow_shot_entries)
                        and bool(getattr(sh_mix, "preserve_veo_ambience", False))
                        and not bool(getattr(sh_mix, "spoken_in_flow_prompt", False))
                    ):
                        raw_amb_p, raw_amb_dur = raw_flow_shot_entries[raw_shot_cursor]
                        if raw_amb_p is not None and Path(raw_amb_p).is_file():
                            ambient_bed_entries.append((raw_amb_p, sh_start_ms, min(sh_dur_s, float(raw_amb_dur))))
                    raw_shot_cursor += 1
                sc_offset_ms += float(sc_dur_mix)

        mix_fn = audio_engine.build_episode_audio_mix
        mix_sig_target = getattr(mix_fn, "side_effect", None)
        if not callable(mix_sig_target):
            mix_sig_target = mix_fn
        try:
            mix_params = inspect.signature(mix_sig_target).parameters
            mix_has_varkw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in mix_params.values())
        except (TypeError, ValueError):
            mix_params = {}
            mix_has_varkw = False
        mix_kw: dict[str, Any] = {"sfx_dir": sfx_dir, "threads": threads}
        if timed_sfx_events and (mix_has_varkw or "timed_sfx_events" in mix_params):
            mix_kw["timed_sfx_events"] = timed_sfx_events
        if ambient_bed_entries and (mix_has_varkw or "ambient_bed_entries" in mix_params):
            mix_kw["ambient_bed_entries"] = ambient_bed_entries
        mix_fn(
            scene_entries,
            bgm_path,
            mixed_m4a,
            **mix_kw,
        )

        voice_only_m4a = (
            audio_dir / f"{episode_plan.episode_code}_preview_{shot_cap}shot_voice_only.m4a"
            if is_preview
            else audio_dir / f"{episode_plan.episode_code}_voice_only.m4a"
        )
        voice_only_fn = getattr(audio_engine, "build_voice_only_track", None)
        if callable(voice_only_fn):
            voice_only_fn(scene_entries, voice_only_m4a, threads=threads)

        raw_flow_m4a: Path | None = None
        if v3_mode and preserve_raw_flow and raw_flow_shot_entries:
            raw_flow_target = (
                audio_dir / f"{episode_plan.episode_code}_preview_{shot_cap}shot_raw_flow_audio.m4a"
                if is_preview
                else audio_dir / f"{episode_plan.episode_code}_raw_flow_audio.m4a"
            )
            concat_raw_fn = getattr(audio_engine, "concat_raw_flow_audio_tracks", None)
            if callable(concat_raw_fn):
                raw_flow_m4a = concat_raw_fn(
                    raw_flow_shot_entries,
                    raw_flow_target,
                    threads=threads,
                )

        audio_artifacts: dict[str, str] = {}
        if raw_flow_m4a is not None and raw_flow_m4a.is_file():
            audio_artifacts["raw_flow_audio"] = str(raw_flow_m4a)
        if voice_only_m4a.is_file():
            audio_artifacts["voice_only"] = str(voice_only_m4a)
        if bgm_path.is_file() and not is_preview:
            audio_artifacts["bgm"] = str(bgm_path)
        if mixed_m4a.is_file():
            audio_artifacts["mix"] = str(mixed_m4a)

        # 4. Subtitles (.srt + .ass + shot-level _cues.json)
        _emit_progress(progress_cb, "Building .srt and .ass subtitles...", 0.80)
        has_active_shots = v3_mode and any(
            bool(getattr(sc, "shots", None)) for sc in active_scenes
        )
        if has_active_shots and hasattr(subtitle_engine, "build_shot_subtitle_cues"):
            cues = subtitle_engine.build_shot_subtitle_cues(
                active_scenes, scene_durations_exact
            )
        else:
            cues = subtitle_engine.build_subtitle_cues(
                active_scenes, scene_durations_exact
            )
        ep_stem = (
            f"Episode_{episode_plan.episode_num:03d}_Preview_{shot_cap}Shot"
            if is_preview
            else f"Episode_{episode_plan.episode_num:03d}"
        )
        atomic_write_json(sub_dir / f"{ep_stem}_cues.json", cues)
        srt_path = subtitle_engine.write_srt(cues, sub_dir / f"{ep_stem}.srt")
        ass_path = subtitle_engine.write_ass(
            cues,
            sub_dir / f"{ep_stem}.ass",
            style_name=config.subtitle_style or preset.subtitle_style,
            width=width,
            height=height,
        )

        # 5. Concat video segments & final burn-in / mux
        _emit_progress(progress_cb, "Concatenating & encoding final episode...", 0.85)
        concat_txt = _write_concat_list(seg_files, ep_tmp / "concat.txt")
        concat_v_mp4 = ep_tmp / "concat_video.mp4"
        concat_proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_txt),
                "-c:v",
                "copy",
                "-an",
                "-video_track_timescale",
                "15360",
                str(concat_v_mp4),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=600,
        )
        if concat_proc.returncode != 0:
            raise RuntimeError(
                f"Episode segment concat failed (rc={concat_proc.returncode}): "
                f"{concat_proc.stderr[-1000:]}"
            )

        out_mp4 = ep_dir / f"{ep_stem}.mp4"
        # A3 — chuỗi finishing điện ảnh (letterbox 2.39:1 + grade + grain) cho bản render cuối
        from making_movie import visual_vfx as _vfx

        _aspect = float(getattr(config, "output_aspect_ratio", 0.0) or 0.0)
        _grain = int(getattr(config, "film_grain_strength", 0) or 0)
        _grade = bool(getattr(config, "cinematic_grade", False))
        _finishing_fn = getattr(_vfx, "build_cinematic_finishing_vf", None)
        finishing_vf = (
            _finishing_fn(
                width, height, aspect=_aspect, grain=_grain, grade=_grade, fps=fps
            )
            if callable(_finishing_fn)
            else ""
        )
        finishing_active = bool(finishing_vf) and (_aspect > 0 or _grain > 0 or _grade)
        if config.burn_subtitles and cues:
            ass_expr = subtitle_engine.ffmpeg_ass_filter_expr(ass_path)
            burn_vf = f"{finishing_vf},{ass_expr}" if finishing_active else ass_expr

            def _build_burn_cmd(v_enc_args: list[str]) -> list[str]:
                return [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    str(threads),
                    "-i",
                    str(concat_v_mp4),
                    "-i",
                    str(mixed_m4a),
                    "-vf",
                    burn_vf,
                    "-map",
                    "0:v:0",
                    "-map",
                    "1:a:0",
                    *v_enc_args,
                    "-r",
                    str(fps),
                    "-fps_mode",
                    "cfr",
                    "-video_track_timescale",
                    "15360",
                    "-c:a",
                    "aac",
                    "-b:a",
                    "192k",
                    "-ar",
                    "44100",
                    "-ac",
                    "2",
                    "-shortest",
                    "-movflags",
                    "+faststart",
                    str(out_mp4),
                ]

            final_encoder = encode_with_nvenc_or_cpu(
                _build_burn_cmd, prefer_nvenc=prefer_nvenc, threads=threads
            )
        else:
            v_info = _probe_stream_info(concat_v_mp4)
            if _is_canonical_video(v_info, width, height, fps) and not finishing_active:
                mux_proc = subprocess.run(
                    [
                        FFMPEG_BIN,
                        "-y",
                        "-hide_banner",
                        "-nostdin",
                        "-i",
                        str(concat_v_mp4),
                        "-i",
                        str(mixed_m4a),
                        "-map",
                        "0:v:0",
                        "-map",
                        "1:a:0",
                        "-c:v",
                        "copy",
                        "-c:a",
                        "copy",
                        "-video_track_timescale",
                        "15360",
                        "-shortest",
                        "-movflags",
                        "+faststart",
                        str(out_mp4),
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    creationflags=_creationflags(),
                    timeout=600,
                )
                if mux_proc.returncode != 0:
                    raise RuntimeError(
                        f"Episode mux failed (rc={mux_proc.returncode}): {mux_proc.stderr[-1000:]}"
                    )
                final_encoder = "concat_copy"
            else:
                def _build_norm_cmd(v_enc_args: list[str]) -> list[str]:
                    return [
                        FFMPEG_BIN,
                        "-y",
                        "-hide_banner",
                        "-nostdin",
                        "-threads",
                        str(threads),
                        "-i",
                        str(concat_v_mp4),
                        "-i",
                        str(mixed_m4a),
                        "-vf",
                        (
                            finishing_vf
                            if finishing_active
                            else (
                                f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
                                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=#0d1321,"
                                f"fps={fps},format=yuv420p"
                            )
                        ),
                        "-map",
                        "0:v:0",
                        "-map",
                        "1:a:0",
                        *v_enc_args,
                        "-r",
                        str(fps),
                        "-fps_mode",
                        "cfr",
                        "-video_track_timescale",
                        "15360",
                        "-c:a",
                        "aac",
                        "-b:a",
                        "192k",
                        "-ar",
                        "44100",
                        "-ac",
                        "2",
                        "-shortest",
                        "-movflags",
                        "+faststart",
                        str(out_mp4),
                    ]

                final_encoder = encode_with_nvenc_or_cpu(
                    _build_norm_cmd, prefer_nvenc=prefer_nvenc, threads=threads
                )

        # 6. QA frames, ffprobe verification, StoryMemory & render_history.jsonl
        _emit_progress(progress_cb, "Extracting QA verification frames...", 0.94)
        qa_out_dir = (
            ep_dir / f"qa_frames_preview_{shot_cap}shot"
            if is_preview
            else qa_dir
        )
        qa_out_dir.mkdir(parents=True, exist_ok=True)
        # A3 — QA phải chấm trên frame NỘI DUNG (trước letterbox), nếu không thanh đen
        # 2.39:1 sẽ kéo giảm entropy và gate nhầm phim tốt thành lỗi.
        qa_source_mp4 = concat_v_mp4 if finishing_active else out_mp4
        qa_paths = extract_qa_frames(qa_source_mp4, qa_out_dir)
        if enforce_qa:
            for qa_idx, qa_frame in enumerate(qa_paths):
                visual_qa_gate.check_image_quality(
                    qa_frame,
                    context=f"{ep_stem}:qa_{qa_idx:02d}",
                )
        final_info = _probe_stream_info(out_mp4)

        # A5 — gate nghiệm thu cuối tập: loudness −23 LUFS / letterbox 2.39:1 /
        # coverage thoại / face identity (opt-in). Báo cáo nằm trong warnings;
        # enforce_qa=True thì chặn render bằng VisualQualityError.
        gate_report: dict[str, Any] = {}
        gate_failures: list[str] = []
        try:
            if Path(mixed_m4a).is_file():
                g_loud = audio_engine.check_audio_loudness(mixed_m4a)
                gate_report["loudness"] = g_loud
                if not g_loud.get("ok", True):
                    gate_failures.append(f"loudness: {g_loud.get('detail', '')}")
            if finishing_active and _aspect > 0:
                g_asp = visual_qa_gate.check_letterbox_aspect(
                    out_mp4, aspect=_aspect, context=ep_stem
                )
                gate_report["aspect"] = g_asp
                if not g_asp.get("ok", True):
                    gate_failures.append(f"aspect_letterbox: {g_asp.get('detail', '')}")
            sd_mod = importlib.import_module("making_movie.shot_director")
            audit_fn = getattr(sd_mod, "audit_dialogue_coverage", None)
            if callable(audit_fn):
                g_cov = audit_fn(active_scenes)
                gate_report["dialogue_coverage"] = g_cov
                if not g_cov.get("ok", True):
                    gate_failures.append(f"dialogue_coverage: {g_cov.get('detail', '')}")
            # Face identity — opt-in: chỉ chạy khi user đã tự cấp model ArcFace
            # (mặc định <data_root>/models/face/arcface.onnx; code không tự tải weight)
            _face_onnx_raw = str(getattr(config, "face_identity_onnx_path", "") or "").strip()
            face_onnx = (
                Path(_face_onnx_raw)
                if _face_onnx_raw
                else Path(str(config.data_root)) / "models" / "face" / "arcface.onnx"
            )
            if face_onnx.is_file():
                face_refs: list[str] = []
                for prof in (getattr(bible, "characters", None) or {}).values():
                    for attr in ("identity_portrait_path", "portrait_path"):
                        pp = str(getattr(prof, attr, "") or "")
                        if pp and Path(pp).is_file():
                            face_refs.append(pp)
                            break
                    if len(face_refs) >= 3:
                        break
                if face_refs:
                    g_face = visual_qa_gate.check_face_identity(
                        out_mp4,
                        reference_images=face_refs,
                        face_onnx_path=face_onnx,
                        context=ep_stem,
                    )
                    gate_report["face_identity"] = g_face
                    if not g_face.get("ok", True):
                        gate_failures.append(f"face_identity: {g_face.get('detail', '')}")
                else:
                    _append_unique_warning(
                        warnings,
                        f"{ep_stem}: ArcFace ONNX có nhưng thiếu reference portrait "
                        f"nhân vật — face_identity gate bỏ qua",
                    )
            elif _face_onnx_raw:
                # C3 — đã cấu hình rõ đường dẫn nhưng file không có → chặn (cấu hình hỏng)
                gate_failures.append(
                    f"face_identity: face_identity_onnx_path đã cấu hình nhưng file "
                    f"không tồn tại: {face_onnx}"
                )
            else:
                _append_unique_warning(
                    warnings,
                    f"{ep_stem}: face_identity gate chưa bật — đặt ArcFace ONNX vào "
                    f"{face_onnx} để bắt lỗi mặt nhân vật",
                )
            # A6 — chất lượng kịch bản/phụ đề: chỉ CẢNH BÁO (warning), không chặn render
            rubric_fn = getattr(story_engine, "rubric_dialogue_lines", None)
            if callable(rubric_fn):
                g_rub = rubric_fn(active_scenes)
                gate_report["dialogue_rubric"] = g_rub
                if not g_rub.get("ok", True):
                    errs = list(g_rub.get("errors") or [])
                    _append_unique_warning(
                        warnings,
                        f"{ep_stem}: dialogue rubric score "
                        f"{g_rub.get('score')}/100 — {errs[0] if errs else g_rub.get('detail')}",
                    )
            cue_val_fn = getattr(subtitle_engine, "validate_subtitle_cues", None)
            if callable(cue_val_fn) and cues:
                cue_issues = cue_val_fn(cues)
                gate_report["subtitle_cues"] = {
                    "ok": not cue_issues,
                    "issues": cue_issues[:10],
                    "total": len(cue_issues),
                }
                if cue_issues:
                    _append_unique_warning(
                        warnings,
                        f"{ep_stem}: phụ đề có {len(cue_issues)} vấn đề — {cue_issues[0]}",
                    )
            # C1 — gate chống trôi ảnh: frame cuối scene i vs frame đầu scene i+1.
            # Cùng bối cảnh mà lệch → lỗi chặn (enforce_qa); khác bối cảnh = cut, chỉ đo.
            if len(seg_files) >= 2:
                cont_boundaries: list[dict[str, Any]] = []
                for _ci in range(len(seg_files) - 1):
                    _ma = seg_meta[_ci] if _ci < len(seg_meta) else {}
                    _mb = seg_meta[_ci + 1] if _ci + 1 < len(seg_meta) else {}
                    cont_boundaries.append(
                        {
                            "scene_id": _ma.get("scene_id", ""),
                            "setting_key": _ma.get("setting_key", ""),
                            "scene_id_next": _mb.get("scene_id", ""),
                            "setting_key_next": _mb.get("setting_key", ""),
                        }
                    )
                g_cont = visual_qa_gate.check_episode_visual_continuity(
                    seg_files,
                    cont_boundaries,
                    qa_dir=ep_tmp / "cont_qa",
                    context=ep_stem,
                )
                gate_report["visual_continuity"] = {
                    k: v for k, v in g_cont.items() if k != "boundaries"
                }
                gate_report["visual_continuity"]["boundaries"] = g_cont.get("boundaries", [])[:8]
                for cf in g_cont.get("failures", []):
                    gate_failures.append(f"visual_continuity: {cf}")
                for cw in g_cont.get("warnings", []):
                    _append_unique_warning(warnings, f"{ep_stem}: {cw}")
            # C2 — khớp khẩu hình/audio: duration audio↔video + audio phủ từng shot lipsync
            if Path(mixed_m4a).is_file():
                lipsync_shots = [
                    sh
                    for sc in active_scenes
                    for sh in (getattr(sc, "shots", None) or [])
                    if str(getattr(sh, "blocking_mode", "") or "").strip().lower()
                    == "closeup_lipsync"
                    or bool(getattr(sh, "spoken_in_flow_prompt", False))
                ]
                if lipsync_shots:
                    g_lip = lip_sync_engine.check_lipsync_alignment(
                        out_mp4,
                        mixed_m4a,
                        lipsync_shots,
                        language=str(getattr(config, "dialogue_language", "") or "vi"),
                    )
                    gate_report["lipsync_alignment"] = {
                        k: v for k, v in g_lip.items() if k != "profile"
                    }
                    gate_report["lipsync_alignment"]["profile"] = g_lip.get("profile", {})
                    for li in g_lip.get("issues", []):
                        _append_unique_warning(
                            warnings, f"{ep_stem}: lipsync — {li}"
                        )
            # V5.5 A9 / A10 / A11 — kiểm định từng segment (khóa phòng, chữ rác, người nói/trục 180°)
            if seg_files and getattr(config, "single_shot_speaker_lock", False):
                seg_qa_entries: list[dict[str, Any]] = []
                id_mod = importlib.import_module("making_movie.identity_qa_gate")
                a9_fn = getattr(visual_qa_gate, "check_intraclip_room_and_lighting_continuity", None)
                a11_fn = getattr(visual_qa_gate, "detect_raw_burned_text_artifacts", None)
                a10_fn = getattr(id_mod, "audit_speaker_mouth_and_eyeline", None)
                for _si, _sp in enumerate(seg_files[:16]):
                    if not Path(_sp).is_file():
                        continue
                    _smeta = seg_meta[_si] if _si < len(seg_meta) else {}
                    _entry: dict[str, Any] = {"segment": Path(_sp).name, "issues": []}
                    if callable(a9_fn):
                        _g9 = a9_fn(_sp, context=f"{ep_stem}:seg_{_si}")
                        _entry["A9"] = _g9.get("status")
                        _entry["issues"].extend(_g9.get("issues") or [])
                    if callable(a11_fn):
                        _g11 = a11_fn(_sp, context=f"{ep_stem}:seg_{_si}")
                        _entry["A11"] = _g11.get("status")
                        _entry["issues"].extend(_g11.get("issues") or [])
                    if callable(a10_fn) and getattr(config, "enable_identity_qa_gate", True):
                        _g10 = a10_fn(
                            _sp,
                            [],
                            speaker_id=str(_smeta.get("speaker_id") or ""),
                            data_root=str(config.data_root),
                            context=f"{ep_stem}:seg_{_si}",
                        )
                        _entry["A10"] = _g10.get("status")
                        _entry["issues"].extend(_g10.get("issues") or [])
                    for _iss in _entry["issues"]:
                        _append_unique_warning(warnings, f"{ep_stem}: {_entry['segment']} — {_iss}")
                    seg_qa_entries.append(_entry)
                if seg_qa_entries:
                    gate_report["v55_segment_qa"] = seg_qa_entries
        except Exception as exc:
            gate_report["error"] = str(exc)
            _append_unique_warning(warnings, f"{ep_stem}: QA gate lỗi (không chặn): {exc}")
        for gf in gate_failures:
            _append_unique_warning(warnings, f"{ep_stem}: QA gate FAILED — {gf}")
        if enforce_qa and gate_failures:
            raise visual_qa_gate.VisualQualityError(
                f"{ep_stem}: " + "; ".join(gate_failures)
            )
        if gate_report and not is_preview:
            try:
                atomic_write_json(ep_dir / "qa_gate_report.json", gate_report)
            except Exception:
                pass

        if not is_preview:
            mem_path = proj_dir / "story_memory.json"
            if mem_path.is_file():
                mem_to_update = StoryMemory.from_dict(read_json(mem_path))
            elif active_memory is not None:
                mem_to_update = StoryMemory.from_dict(active_memory.to_dict())
            else:
                mem_to_update = StoryMemory(project_slug=config.project_slug)
            mem_to_update = _call_update_story_memory_safe(
                story_engine, mem_to_update, episode_plan, bible
            )
            atomic_write_json(mem_path, mem_to_update.to_dict())

        story_engine.save_storyboard(episode_plan, ep_dir / "storyboard.json")

        result = RenderJobResult(
            ok=True,
            episode_num=int(episode_plan.episode_num),
            output_mp4=str(out_mp4),
            srt_path=str(srt_path),
            ass_path=str(ass_path),
            qa_frames=[str(p) for p in qa_paths],
            duration_sec=round(float(final_info["duration_sec"]), 3),
            size_bytes=int(out_mp4.stat().st_size),
            encoder_used=final_encoder,
            scene_sources=scene_sources,
            warnings=warnings,
            raw_flow_audio_path=str(raw_flow_m4a) if raw_flow_m4a is not None and raw_flow_m4a.is_file() else "",
            audio_artifacts=audio_artifacts,
        )

        history_entry = {
            "timestamp": utc_now_iso(),
            "type": "episode",
            **result.to_dict(),
        }
        with (logs_dir / "render_history.jsonl").open("a", encoding="utf-8") as hf:
            hf.write(json.dumps(history_entry, ensure_ascii=False) + "\n")

        _emit_progress(progress_cb, "Episode render complete.", 1.0)
        return result
    finally:
        shutil.rmtree(ep_tmp, ignore_errors=True)
        # Remove tmp_root if now empty
        try:
            if tmp_root.is_dir() and not any(tmp_root.iterdir()):
                tmp_root.rmdir()
        except OSError:
            pass


def stitch_marathon(
    episode_mp4s: list[str | Path],
    out_marathon_mp4: str | Path,
    *,
    target_width: int | None = None,
    target_height: int | None = None,
    target_fps: int = 30,
    threads: int = 4,
    min_free_gib: float = 3.0,
    prefer_nvenc: bool = True,
) -> RenderJobResult:
    """Losslessly concatenate canonical episodes (normalizing mismatched streams once)."""
    if not episode_mp4s:
        raise ValueError("episode_mp4s must not be empty")

    inputs = [Path(p).resolve() for p in episode_mp4s]
    for inp in inputs:
        if not inp.is_file():
            raise FileNotFoundError(f"Episode MP4 not found: {inp}")

    out = Path(out_marathon_mp4).resolve()
    if out in inputs:
        raise ValueError(f"out_marathon_mp4 collides with an input episode path: {out}")

    out.parent.mkdir(parents=True, exist_ok=True)
    check_disk_headroom(out.parent, min_free_gib=min_free_gib)

    probed = [_probe_stream_info(inp) for inp in inputs]
    w = int(target_width) if target_width is not None else int(probed[0]["width"] or 1280)
    h = int(target_height) if target_height is not None else int(probed[0]["height"] or 720)
    fps = max(1, int(target_fps))
    t_clamped = _clamp_threads(threads)

    warnings: list[str] = []
    normalized_count = 0
    passthrough_count = 0

    with tempfile.TemporaryDirectory(prefix=".mm_marathon_", dir=str(out.parent)) as td:
        tmp_dir = Path(td)
        concat_inputs: list[Path] = []

        for idx, (inp, info) in enumerate(zip(inputs, probed)):
            if _is_canonical_episode_stream(info, w, h, fps):
                concat_inputs.append(inp)
                passthrough_count += 1
                continue

            norm_mp4 = tmp_dir / f"norm_{idx:03d}.mp4"
            vf = (
                f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
                f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=#0d1321,"
                f"fps={fps},format=yuv420p"
            )
            has_audio = bool(info.get("has_audio"))
            src_dur = max(0.05, float(info.get("duration_sec") or 0.05))

            def _build_norm_cmd(v_enc_args: list[str], *, _inp=inp, _norm=norm_mp4, _has_audio=has_audio, _vf=vf, _dur=src_dur) -> list[str]:
                if _has_audio:
                    return [
                        FFMPEG_BIN,
                        "-y",
                        "-hide_banner",
                        "-nostdin",
                        "-threads",
                        str(t_clamped),
                        "-i",
                        str(_inp),
                        "-vf",
                        _vf,
                        "-map",
                        "0:v:0",
                        "-map",
                        "0:a:0",
                        *v_enc_args,
                        "-r",
                        str(fps),
                        "-fps_mode",
                        "cfr",
                        "-video_track_timescale",
                        "15360",
                        "-af",
                        "aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo",
                        "-c:a",
                        "aac",
                        "-b:a",
                        "192k",
                        "-ar",
                        "44100",
                        "-ac",
                        "2",
                        str(_norm),
                    ]
                return [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    str(t_clamped),
                    "-i",
                    str(_inp),
                    "-f",
                    "lavfi",
                    "-t",
                    f"{_dur:.6f}",
                    "-i",
                    "anullsrc=r=44100:cl=stereo",
                    "-vf",
                    _vf,
                    "-map",
                    "0:v:0",
                    "-map",
                    "1:a:0",
                    *v_enc_args,
                    "-r",
                    str(fps),
                    "-fps_mode",
                    "cfr",
                    "-video_track_timescale",
                    "15360",
                    "-c:a",
                    "aac",
                    "-b:a",
                    "192k",
                    "-ar",
                    "44100",
                    "-ac",
                    "2",
                    str(_norm),
                ]

            enc_used = encode_with_nvenc_or_cpu(
                _build_norm_cmd, prefer_nvenc=prefer_nvenc, threads=t_clamped
            )
            normalized_count += 1
            warnings.append(
                f"Normalized non-canonical input {inp.name} via {enc_used}"
                + ("" if has_audio else " (synthesized silent stereo AAC)")
            )
            concat_inputs.append(norm_mp4)

        concat_txt = _write_concat_list(concat_inputs, tmp_dir / "concat.txt")
        proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_txt),
                "-c",
                "copy",
                "-movflags",
                "+faststart",
                str(out),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=900,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"Marathon concat -c copy failed (rc={proc.returncode}): {proc.stderr[-1200:]}"
            )

    qa_dir = out.parent / "qa_frames"
    qa_paths = extract_qa_frames(out, qa_dir)
    final_info = _probe_stream_info(out)

    return RenderJobResult(
        ok=True,
        episode_num=None,
        output_mp4=str(out),
        srt_path="",
        ass_path="",
        qa_frames=[str(p) for p in qa_paths],
        duration_sec=round(float(final_info["duration_sec"]), 3),
        size_bytes=int(out.stat().st_size),
        encoder_used="concat_copy",
        scene_sources={
            "episodes_stitched": len(inputs),
            "passthrough_copy": passthrough_count,
            "normalized_once": normalized_count,
        },
        warnings=warnings,
    )


def _seed_sample_portraits(
    cfg: ProjectConfig,
    bible: WorldBible,
) -> None:
    """Create deterministic rich 3D-textured portrait PNGs offline for Gate 0 mock-worker runs."""
    char_dir = project_dir(cfg) / "characters"
    char_dir.mkdir(parents=True, exist_ok=True)
    for cid, prof in bible.characters.items():
        if cid == "narrator" or prof.outfit_locked.strip().lower().startswith("none"):
            continue
        out_png = char_dir / f"{prof.char_id}_portrait.png"
        if not out_png.is_file():
            arr = _synthesize_rich_base_image(512, 640, seed=int(prof.seed or 42))
            Image.fromarray(arr, mode="RGB").save(out_png, format="PNG", compress_level=1)
        prof.portrait_path = str(out_png)


def _trim_or_repeat_words(text: str, target_words: int) -> str:
    words = text.strip().split()
    if not words:
        return text
    if target_words <= 0:
        return words[0]
    if len(words) == target_words:
        return text.strip()
    if len(words) > target_words:
        return " ".join(words[:target_words]).rstrip(",;") + "."
    out = list(words)
    while len(out) < target_words:
        out.extend(words[: max(1, target_words - len(out))])
    return " ".join(out[:target_words])


def render_sample_30s(
    out_mp4: str | Path,
    *,
    data_root: str | Path = DEFAULT_DATA_ROOT,
    slug: str = "sample_30s_gate0",
    genre_id: str = "xianxia_3d_cg",
    resolution_profile: str = ResolutionProfile.P720_30.value,
    allow_network_tts: bool = False,
    use_mock_worker: bool = False,
    flow_bridge: Any | None = None,
    bridge_port: int = 5695,
    min_free_gib: float = 0.5,
    target_total_sec: float = 30.0,
    prefer_nvenc: bool = True,
    progress_cb: Callable[[str, float], None] | None = None,
) -> RenderJobResult:
    """Render a Gate 0 ~30s multi-voice, 100%-generative-motion sample movie and clean up scratch files."""
    story_engine = importlib.import_module("making_movie.story_engine")
    ShotDirector = importlib.import_module("making_movie.shot_director").ShotDirector

    out_path = Path(out_mp4).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    root_path = Path(data_root).resolve()
    root_path.mkdir(parents=True, exist_ok=True)
    check_disk_headroom(out_path.parent, min_free_gib=min_free_gib)

    sample_slug = f"_{slug}_{uuid.uuid4().hex[:8]}"
    cfg = ProjectConfig(
        project_slug=sample_slug,
        title="Thanh Vân Sơn — Gate 0 Sample 30s",
        genre_id=genre_id,
        data_root=str(root_path),
        quota_mode=QuotaMode.ZERO_QUOTA.value,
        resolution_profile=resolution_profile,
        subtitle_style=SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
        burn_subtitles=True,
        threads=4,
        min_free_gib=float(min_free_gib),
        require_generative_motion=True,
    )
    proj_path = project_dir(cfg).resolve()

    worker: LocalMockFlowWorker | None = None
    try:
        cfg, bible, _mem = story_engine.init_project(
            cfg,
            title=cfg.title,
            idea_seed="Thanh Vân Kiếm Trận Gate 0",
        )
        if use_mock_worker:
            _seed_sample_portraits(cfg, bible)

        scale = max(0.25, float(target_total_sec) / 30.0)
        words_per_scene = max(6, int(round(32 * scale)))

        s1_text = _trim_or_repeat_words(
            "Màn sương xanh thẫm cuộn trào quanh cổ thụ Linh Thụ trên đỉnh Thanh Vân Sơn. "
            "Ánh kiếm lam ngọc chợt bừng sáng xé tan đêm tối lạnh lẽo, báo hiệu trận đại chiến sắp sửa khai màn.",
            words_per_scene,
        )
        s2_text = _trim_or_repeat_words(
            "Lâm Hạo nắm chặt chuôi cổ kiếm, ánh mắt sắc bén nhìn thẳng vào tầng mây đen cuồn cuộn phía trước. "
            "Hắn trầm giọng quát lớn, thúc giục toàn bộ chân nguyên hóa thành kiếm khí hộ thể.",
            words_per_scene,
        )
        s3_text = _trim_or_repeat_words(
            "Tô Linh Nhi khẽ phất tay áo lụa trắng, từng đóa liên hoa ngọc bích xoay tròn giữa không trung. "
            "Nàng khẽ đáp lại đầy kiên định, kết nối linh trận bảo vệ toàn bộ sơn môn trước cơn cuồng phong.",
            words_per_scene,
        )

        char_keys = [
            cid
            for cid, p in bible.characters.items()
            if cid != "narrator" and not p.outfit_locked.strip().lower().startswith("none")
        ]
        c_male = "lam_hao" if "lam_hao" in bible.characters else (char_keys[0] if char_keys else "")
        c_female = (
            "to_linh_nhi"
            if "to_linh_nhi" in bible.characters
            else (char_keys[min(1, len(char_keys) - 1)] if char_keys else "")
        )

        scenes = [
            SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                scene_tier=SceneTier.TIER_S.value,
                setting_key="spirit_tree",
                speaker_role=VoiceRole.NARRATOR.value,
                speaker_name="Narrator",
                narration_text=s1_text,
                visual_prompt="Bioluminescent spirit tree swaying in mountain gale with glowing cyan qi mist",
                characters_present=[c_male] if c_male else [],
                vfx_effects=["spirit_mist", "embers"],
                sfx_cues=["bell_chime"],
                target_duration_sec=max(2.5, words_per_scene / 3.2),
            ),
            SceneSpec(
                scene_id="scene_002",
                scene_index=2,
                scene_tier=SceneTier.TIER_S.value,
                setting_key="rainy_sword_night",
                speaker_role=VoiceRole.MALE_LEAD.value,
                speaker_name=bible.characters[c_male].name if c_male else "Lâm Hạo",
                narration_text=s2_text,
                visual_prompt="Cultivator drawing glowing cyan spirit sword amidst storm rain and lightning",
                characters_present=[c_male] if c_male else [],
                vfx_effects=["night_rain", "sword_aura", "lightning"],
                sfx_cues=["sword_slash"],
                target_duration_sec=max(2.5, words_per_scene / 3.2),
            ),
            SceneSpec(
                scene_id="scene_003",
                scene_index=3,
                scene_tier=SceneTier.TIER_A.value,
                setting_key="ancestral_hall",
                speaker_role=VoiceRole.FEMALE_LEAD.value,
                speaker_name=bible.characters[c_female].name if c_female else "Tô Linh Nhi",
                narration_text=s3_text,
                visual_prompt="Immortal maiden weaving luminous jade lotus barrier in lantern-lit hall",
                characters_present=[c_female] if c_female else [],
                vfx_effects=["spirit_mist", "embers"],
                sfx_cues=["aura_burst"],
                target_duration_sec=max(2.5, words_per_scene / 3.2),
            ),
        ]

        ep_plan = EpisodePlan(
            episode_num=1,
            episode_code="ep_001",
            title="Gate 0 Sample 30s",
            synopsis="Multi-voice shot-directed generative motion Gate 0 sample.",
            bgm_mood="xianxia_epic",
            scenes=scenes,
        )
        director = ShotDirector()
        director.direct_episode(
            ep_plan,
            [sc.target_duration_sec for sc in ep_plan.scenes],
            bible=bible,
        )

        active_bridge = flow_bridge
        active_port = int(bridge_port)
        if use_mock_worker:
            rw, rh, rfps = get_resolution_dims(cfg.resolution_profile)
            worker = LocalMockFlowWorker(
                bridge=flow_bridge,
                port=active_port,
                data_root=root_path,
                width=min(640, max(320, int(rw))),
                height=min(360, max(180, int(rh))),
                fps=min(20, max(12, int(rfps))),
            ).start()
            active_bridge = worker.bridge
            active_port = int(worker.bridge.port)

        res = render_episode(
            cfg,
            bible,
            ep_plan,
            allow_network_tts=allow_network_tts,
            progress_cb=progress_cb,
            enforce_qa=True,
            require_generative_motion=True,
            flow_bridge=active_bridge,
            bridge_port=active_port,
            prefer_nvenc=prefer_nvenc,
        )

        rendered_src = Path(res.output_mp4).resolve()
        if rendered_src != out_path:
            tmp_out = out_path.with_name(f".{out_path.name}.{uuid.uuid4().hex[:6]}.tmp.mp4")
            try:
                shutil.copy2(rendered_src, tmp_out)
                os.replace(tmp_out, out_path)
            finally:
                tmp_out.unlink(missing_ok=True)

        info = _probe_stream_info(out_path)
        return RenderJobResult(
            ok=True,
            episode_num=res.episode_num,
            output_mp4=str(out_path),
            srt_path="",
            ass_path="",
            qa_frames=[],
            duration_sec=round(float(info["duration_sec"]), 3),
            size_bytes=int(out_path.stat().st_size),
            encoder_used=res.encoder_used,
            scene_sources=dict(res.scene_sources),
            warnings=list(res.warnings),
        )
    finally:
        if worker is not None:
            worker.stop()
        try:
            if not out_path.is_relative_to(proj_path):
                shutil.rmtree(proj_path, ignore_errors=True)
        except Exception:
            shutil.rmtree(proj_path, ignore_errors=True)


_REPAIR_DEFECT_GUIDES: dict[str, str] = {
    "anatomy_hands": (
        "five-fingered natural hands, accurate digit count, no extra fingers, "
        "no fused digits, anatomically grounded weapon grip"
    ),
    "anatomy_limbs": (
        "accurate human limb count, natural joint proportions, "
        "anatomically consistent arms and legs"
    ),
    "face_drift": (
        "strictly preserve character facial identity, bone structure, "
        "eye shape, and hairstyle from reference passport"
    ),
    "prop_merge": (
        "strictly separate held weapon or prop from fingers and garments "
        "with zero merged geometry"
    ),
    "motion_freeze": (
        "continuous fluid 1.0x natural motion across character, cloth, hair, and atmosphere"
    ),
}


def _extract_first_frame(mp4_path: Path, out_png: Path) -> Path:
    src = Path(mp4_path)
    dst = Path(out_png)
    if not src.is_file() or src.stat().st_size <= 0:
        raise FileNotFoundError(f"Source video not found or empty: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = dst.parent / f".{dst.name}.{uuid.uuid4().hex[:6]}.tmp.png"
    try:
        proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-nostdin",
                "-hide_banner",
                "-loglevel",
                "error",
                "-i",
                str(src),
                "-frames:v",
                "1",
                str(tmp_png),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=30,
        )
        if proc.returncode != 0 or not tmp_png.is_file() or tmp_png.stat().st_size == 0:
            raise RuntimeError(
                f"Failed to extract first frame from {src}: {proc.stderr.strip()[:240]}"
            )
        os.replace(tmp_png, dst)
        return dst
    finally:
        if tmp_png.exists():
            try:
                tmp_png.unlink()
            except OSError:
                pass


def _fit_wav_slice_duration(
    src_wav: Path | None,
    target_dur_sec: float,
    out_wav: Path,
) -> Path:
    """Pad or trim a PCM16 stereo 44.1kHz WAV slice to exact target_dur_sec."""
    sr = 44100
    n_target = max(1, int(round(max(0.05, float(target_dur_sec)) * sr)))
    out_wav.parent.mkdir(parents=True, exist_ok=True)

    pcm_2ch: np.ndarray | None = None
    if src_wav is not None and Path(src_wav).is_file() and Path(src_wav).stat().st_size > 44:
        try:
            with wave.open(str(src_wav), "rb") as wf:
                if wf.getframerate() == sr and wf.getnchannels() == 2 and wf.getsampwidth() == 2:
                    raw = wf.readframes(wf.getnframes())
                    if raw:
                        pcm_2ch = np.frombuffer(raw, dtype=np.int16).reshape(-1, 2).copy()
        except Exception:
            pcm_2ch = None

    if pcm_2ch is None and src_wav is not None and Path(src_wav).is_file():
        norm_wav = out_wav.with_name(f".{out_wav.stem}_norm.wav")
        proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-i",
                str(src_wav),
                "-ar",
                str(sr),
                "-ac",
                "2",
                "-c:a",
                "pcm_s16le",
                str(norm_wav),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=30,
        )
        try:
            if proc.returncode == 0 and norm_wav.is_file() and norm_wav.stat().st_size > 44:
                with wave.open(str(norm_wav), "rb") as wf:
                    raw = wf.readframes(wf.getnframes())
                    if raw:
                        pcm_2ch = np.frombuffer(raw, dtype=np.int16).reshape(-1, 2).copy()
        finally:
            norm_wav.unlink(missing_ok=True)

    if pcm_2ch is None or pcm_2ch.shape[0] == 0:
        fitted = np.zeros((n_target, 2), dtype=np.int16)
    elif pcm_2ch.shape[0] < n_target:
        pad = np.zeros((n_target - pcm_2ch.shape[0], 2), dtype=np.int16)
        fitted = np.vstack([pcm_2ch, pad])
    elif pcm_2ch.shape[0] > n_target:
        fitted = pcm_2ch[:n_target, :].copy()
        fade_n = min(220, n_target // 4)
        if fade_n > 0:
            ramp = np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]
            fitted[-fade_n:, :] = np.rint(
                fitted[-fade_n:, :].astype(np.float32) * ramp
            ).astype(np.int16)
    else:
        fitted = pcm_2ch

    tmp_w = out_wav.with_name(f".{out_wav.name}.{uuid.uuid4().hex[:6]}.tmp.wav")
    try:
        with wave.open(str(tmp_w), "wb") as wf_out:
            wf_out.setnchannels(2)
            wf_out.setsampwidth(2)
            wf_out.setframerate(sr)
            wf_out.writeframes(fitted.tobytes())
        os.replace(tmp_w, out_wav)
        return out_wav
    finally:
        tmp_w.unlink(missing_ok=True)


def _concat_pcm16_stereo_wavs(wav_paths: list[Path], out_wav: Path) -> Path:
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    tmp_w = out_wav.with_name(f".{out_wav.name}.{uuid.uuid4().hex[:6]}.tmp.wav")
    try:
        with wave.open(str(tmp_w), "wb") as wf_out:
            wf_out.setnchannels(2)
            wf_out.setsampwidth(2)
            wf_out.setframerate(44100)
            for wp in wav_paths:
                if not wp.is_file() or wp.stat().st_size <= 44:
                    continue
                with wave.open(str(wp), "rb") as wf_in:
                    wf_out.writeframes(wf_in.readframes(wf_in.getnframes()))
        os.replace(tmp_w, out_wav)
        return out_wav
    finally:
        tmp_w.unlink(missing_ok=True)


def _append_repair_guidance(
    shot: ShotSpec,
    *,
    defect_reason: str = "",
    corrective_prompt: str = "",
    next_shot: ShotSpec | None = None,
    out_chained: bool = False,
) -> None:
    additions: list[str] = []
    reason_key = str(defect_reason or "").strip().lower()
    if reason_key in _REPAIR_DEFECT_GUIDES:
        additions.append(_REPAIR_DEFECT_GUIDES[reason_key])
    elif reason_key:
        additions.append(f"fix defect: {reason_key}")
    if corrective_prompt and corrective_prompt.strip():
        additions.append(corrective_prompt.strip())
    if out_chained and next_shot is not None:
        next_cue = (next_shot.actor_motion_prompt or next_shot.camera_prompt or "").strip()
        if next_cue:
            additions.append(
                f"smoothly converge tail pose and framing toward next shot: {next_cue[:120]}"
            )
    if not additions:
        return
    base = str(shot.actor_motion_prompt or "").strip()
    low_base = base.lower()
    filtered = [a for a in additions if a.lower() not in low_base]
    if filtered:
        joined = "; ".join(filtered)
        shot.actor_motion_prompt = f"{base}; {joined}".strip("; ") if base else joined
    delta_base = str(getattr(shot, "action_delta_en", "") or "").strip()
    if delta_base or str(getattr(shot, "flow_job_mode", "") or "").strip().lower() == "frames_to_video":
        low_delta = delta_base.lower()
        delta_filtered = [a for a in additions if a.lower() not in low_delta]
        if delta_filtered:
            delta_joined = "; ".join(delta_filtered)
            shot.action_delta_en = (
                f"{delta_base}; {delta_joined}".strip("; ") if delta_base else delta_joined
            )


def repair_shot(
    config: ProjectConfig,
    bible: WorldBible,
    episode_num: int,
    shot_id: str,
    *,
    memory: StoryMemory | None = None,
    defect_reason: str = "",
    corrective_prompt: str = "",
    target_duration_sec: float | None = None,
    max_hops: int = 1,
    allow_network_tts: bool = True,
    flow_bridge: Any | None = None,
    bridge_port: int = 5695,
    prefer_nvenc: bool = True,
    enforce_qa: bool = True,
    progress_cb: Callable[[str, float], None] | None = None,
) -> RenderJobResult:
    """Surgically regenerate and restitch a single defective shot (with <=1 hop continuity & audio/sub sync)."""
    story_engine = importlib.import_module("making_movie.story_engine")
    visual_qa_gate = importlib.import_module("making_movie.visual_qa_gate")
    video_motion_router = importlib.import_module("making_movie.video_motion_router")
    secrets_store = importlib.import_module("making_movie.secrets_store")
    ZeroKeyMediaClient = importlib.import_module(
        "making_movie.ai_media_clients"
    ).ZeroKeyMediaClient

    proj_dir = project_dir(config).resolve()
    ep_dir = episode_dir(config, episode_num).resolve()
    sb_path = ep_dir / "storyboard.json"
    if not sb_path.is_file():
        raise FileNotFoundError(f"Storyboard not found for episode {episode_num}: {sb_path}")

    check_disk_headroom(proj_dir, min_free_gib=config.min_free_gib)
    episode_plan = story_engine.load_storyboard(sb_path)
    active_memory = _load_story_memory_safe(story_engine, config, memory)

    flat_shots: list[tuple[int, int, SceneSpec, ShotSpec]] = []
    target_idx: int | None = None
    target_sid = str(shot_id or "").strip()
    for sc_i, sc in enumerate(episode_plan.scenes):
        for sh_i, sh in enumerate(sc.shots or []):
            if sh.shot_id == target_sid and target_idx is None:
                target_idx = len(flat_shots)
            flat_shots.append((sc_i, sh_i, sc, sh))

    if target_idx is None:
        raise ValueError(f"Shot '{shot_id}' not found in {sb_path}")

    n_idx = target_idx
    _target_sc_i, _target_sh_i, target_scene, target_shot = flat_shots[n_idx]
    if defect_reason:
        target_shot.defect_reason = str(defect_reason).strip()

    width, height, fps = get_resolution_dims(config.resolution_profile)
    threads = _clamp_threads(config.threads)

    from making_movie.presets import resolve_project_preset

    preset = resolve_project_preset(config.genre_id, config)

    shots_dir = ep_dir / "shots"
    norm_shots_dir = ep_dir / "normalized_shots"
    audio_dir = ep_dir / "audio"
    sfx_dir = audio_dir / "sfx"
    raw_flow_dir = audio_dir / "raw_flow"
    sub_dir = ep_dir / "subtitles"
    qa_dir = ep_dir / "qa_frames"
    logs_dir = proj_dir / "logs"
    tmp_root = proj_dir / "tmp"
    ep_tmp = tmp_root / f"repair_{episode_num:03d}_{uuid.uuid4().hex[:8]}"

    for d in (shots_dir, norm_shots_dir, audio_dir, sfx_dir, sub_dir, qa_dir, logs_dir, ep_tmp):
        d.mkdir(parents=True, exist_ok=True)

    warnings: list[str] = []
    scene_sources: dict[str, int] = {}

    orig_frames_list = [
        max(1, int(round(max(0.1, float(sh.duration_sec or 4.0)) * fps)))
        for _, _, _, sh in flat_shots
    ]
    old_dur_sec = orig_frames_list[n_idx] / float(fps)

    if target_duration_sec is not None:
        new_frames_n = max(1, int(round(max(0.1, float(target_duration_sec)) * fps)))
        new_dur_sec = new_frames_n / float(fps)
        delta_ms = int(round((new_dur_sec - old_dur_sec) * 1000.0))
        if new_frames_n == orig_frames_list[n_idx]:
            delta_ms = 0
    else:
        new_frames_n = orig_frames_list[n_idx]
        new_dur_sec = old_dur_sec
        delta_ms = 0

    def _ensure_canonical_shot(sh_obj: ShotSpec, target_frames: int) -> Path:
        norm_p = norm_shots_dir / f"{sh_obj.shot_id}.mp4"
        if norm_p.is_file() and norm_p.stat().st_size > 0:
            try:
                info = _probe_stream_info(norm_p)
                if _is_canonical_video(info, width, height, fps):
                    return norm_p
            except Exception:
                pass
        raw_candidates: list[Path] = [shots_dir / f"{sh_obj.shot_id}.mp4"]
        if sh_obj.visual_asset_path:
            raw_candidates.append(Path(sh_obj.visual_asset_path))
        raw_src = next(
            (c for c in raw_candidates if c.is_file() and c.stat().st_size > 0),
            None,
        )
        if raw_src is None:
            raise FileNotFoundError(
                f"Cannot re-normalize evicted shot '{sh_obj.shot_id}': raw clip missing in {shots_dir}"
            )
        tmp_norm = ep_tmp / f"renorm_{sh_obj.shot_id}.mp4"
        _normalize_shot_clip_1x(
            raw_src,
            tmp_norm,
            width=width,
            height=height,
            fps=fps,
            target_frames=target_frames,
            threads=threads,
            prefer_nvenc=prefer_nvenc,
            fast_intermediate=bool(config.burn_subtitles),
        )
        tmp_dst = norm_shots_dir / f".{sh_obj.shot_id}.{uuid.uuid4().hex[:6]}.tmp.mp4"
        shutil.copy2(tmp_norm, tmp_dst)
        os.replace(tmp_dst, norm_p)
        return norm_p

    try:
        _emit_progress(progress_cb, f"Preparing surgical repair for {target_shot.shot_id}...", 0.08)

        in_chained = (
            n_idx > 0
            and bool(target_shot.chain_from_prev_last_frame)
            and not bool(target_shot.scene_cut_reset)
        )
        prev_norm: Path | None = None
        in_anchor: Path | None = None
        if in_chained:
            prev_norm = _ensure_canonical_shot(flat_shots[n_idx - 1][3], orig_frames_list[n_idx - 1])
            in_anchor = video_motion_router.extract_last_frame(
                prev_norm, ep_tmp / f"in_anchor_{target_shot.shot_id}.png"
            )

        has_next = (n_idx + 1) < len(flat_shots)
        next_shot = flat_shots[n_idx + 1][3] if has_next else None
        out_chained = (
            has_next
            and next_shot is not None
            and bool(next_shot.chain_from_prev_last_frame)
            and not bool(next_shot.scene_cut_reset)
        )
        out_anchor: Path | None = None
        if has_next and next_shot is not None:
            next_norm = _ensure_canonical_shot(next_shot, orig_frames_list[n_idx + 1])
            out_anchor = _extract_first_frame(
                next_norm, ep_tmp / f"out_anchor_{target_shot.shot_id}.png"
            )

        target_shot.duration_sec = round(new_dur_sec, 3)
        _append_repair_guidance(
            target_shot,
            defect_reason=defect_reason,
            corrective_prompt=corrective_prompt,
            next_shot=next_shot,
            out_chained=out_chained,
        )

        # Ledger + Bridge setup
        secrets = secrets_store.resolve_runtime_secrets(config.data_root)
        ai_client = ZeroKeyMediaClient(
            data_root=config.data_root,
            hf_token=secrets.hf_token,
            hf_tokens=secrets.hf_tokens,
        )

        ledger_mod = None
        launcher_mod = None
        bridge_mod = None
        try:
            ledger_mod = importlib.import_module("making_movie.flow_account_ledger")
        except ImportError:
            ledger_mod = None
        try:
            launcher_mod = importlib.import_module("making_movie.flow_browser_launcher")
        except ImportError:
            launcher_mod = None
        try:
            bridge_mod = importlib.import_module("making_movie.flow_studio_bridge")
        except ImportError:
            bridge_mod = None

        active_bridge = (
            flow_bridge
            if flow_bridge is not None
            else (bridge_mod.get_active_flow_bridge() if bridge_mod is not None else None)
        )
        flow_ready = bool(
            active_bridge is not None
            and getattr(active_bridge, "is_running", False)
            and active_bridge.healthy_slots()
        )
        account_ledger: Any | None = None
        flow_pool_policy = str(getattr(config, "flow_pool_policy", "ultra_priority") or "ultra_priority")
        allow_watermarked_free = bool(getattr(config, "allow_watermarked_free", False))
        flow_model_mode = str(getattr(config, "flow_model_mode", "omni_flash") or "omni_flash")
        if flow_ready and ledger_mod is not None:
            try:
                ledger_cls = getattr(ledger_mod, "FlowAccountLedger", None)
                if ledger_cls is not None:
                    cand_ledger = ledger_cls(config.data_root)
                    if hasattr(cand_ledger, "refresh_due_resets"):
                        cand_ledger.refresh_due_resets()
                    if cand_ledger.list_accounts():
                        account_ledger = cand_ledger
            except Exception as exc:
                _append_unique_warning(warnings, f"FlowAccountLedger skipped during repair: {exc}")

        resolve_fn = video_motion_router.resolve_shot_video
        resolve_sig_target = getattr(resolve_fn, "side_effect", None)
        if not callable(resolve_sig_target):
            resolve_sig_target = resolve_fn
        try:
            resolve_params = inspect.signature(resolve_sig_target).parameters
            resolve_has_varkw = any(
                p.kind == inspect.Parameter.VAR_KEYWORD for p in resolve_params.values()
            )
        except (TypeError, ValueError):
            resolve_params = {}
            resolve_has_varkw = False

        def _maybe_switch_slot(target_slot: str, target_u: int | None) -> None:
            if not target_slot or target_u is None or launcher_mod is None:
                return
            switch_fn = getattr(launcher_mod, "switch_slot_account", None)
            if not callable(switch_fn):
                return
            cur_u = _get_bridge_slot_authuser(active_bridge, target_slot)
            if (cur_u is not None and cur_u != target_u) or (cur_u is None and target_u > 0):
                try:
                    switch_fn(
                        target_slot,
                        target_u,
                        data_root=config.data_root,
                        bridge=active_bridge,
                    )
                except Exception as sw_exc:
                    _append_unique_warning(
                        warnings,
                        f"Switch account warning ({target_slot}/u/{target_u}): {sw_exc}",
                    )

        def _find_scene_voice_source(sc_obj: SceneSpec) -> Path | None:
            for ext in (".mp3", ".wav"):
                cand = audio_dir / f"{sc_obj.scene_id}_voice{ext}"
                if cand.is_file() and cand.stat().st_size > 0:
                    return cand
            return None

        def _resolve_and_normalize_single_shot(
            sc_obj: SceneSpec,
            sh_obj: ShotSpec,
            sh_frames: int,
            *,
            prev_norm_mp4: Path | None,
            seed_first_frame: Path | None,
            end_anchor_png: Path | None,
        ) -> Path:
            sh_dur_exact = sh_frames / float(fps)
            if seed_first_frame is not None and seed_first_frame.is_file():
                sh_obj.first_frame_path = str(seed_first_frame)

            scene_voice_src = _find_scene_voice_source(sc_obj)
            slice_wav = (
                _slice_shot_audio_wav(
                    scene_voice_src,
                    sh_obj.audio_slice_start,
                    sh_obj.audio_slice_end,
                    ep_tmp / f"repair_slice_{sh_obj.shot_id}.wav",
                )
                if scene_voice_src is not None
                else None
            )

            assigned_slot, assigned_acc, assigned_u, est_cost = ("", "", None, 0)
            if account_ledger is not None and hasattr(account_ledger, "select_account"):
                try:
                    sel = account_ledger.select_account(
                        flow_pool_policy,
                        flow_model_mode,
                        sh_dur_exact,
                        allow_watermarked_free=allow_watermarked_free,
                    )
                    if getattr(sel, "warning_message", ""):
                        _append_unique_warning(warnings, sel.warning_message)
                    if getattr(sel, "account", None) is not None:
                        acc_obj = sel.account
                        assigned_acc = str(getattr(acc_obj, "account_id", "") or "")
                        assigned_slot = str(getattr(acc_obj, "slot_id", "") or "")
                        u_raw = getattr(acc_obj, "authuser_index", None)
                        assigned_u = int(u_raw) if u_raw is not None else None
                        est_fn = getattr(account_ledger, "estimated_shot_cost", None)
                        if callable(est_fn):
                            est_cost = int(
                                est_fn(
                                    flow_model_mode,
                                    sh_dur_exact,
                                    str(getattr(acc_obj, "tier", "free") or "free"),
                                )
                            )
                except Exception:
                    pass

            def _call_resolve(
                acc_id: str,
                u_idx: int | None,
                slot_id_val: str,
                est_cost_val: int,
            ) -> tuple[str, Path, bool]:
                deducted_for_attempt = [False]

                def _on_harvested(src_tier: str, _clip_path: Path) -> None:
                    if (
                        not deducted_for_attempt[0]
                        and account_ledger is not None
                        and acc_id
                        and src_tier == "tier2_flow_studio"
                        and est_cost_val > 0
                        and hasattr(account_ledger, "deduct_credits")
                    ):
                        account_ledger.deduct_credits(acc_id, est_cost_val)
                        deducted_for_attempt[0] = True

                r_kwargs: dict[str, Any] = {
                    "scene": sc_obj,
                    "audio_path": slice_wav,
                    "prev_shot_mp4": prev_norm_mp4,
                    "flow_bridge": active_bridge,
                    "bridge_port": bridge_port,
                    "media_client": ai_client,
                    "secrets": secrets,
                    "force_reroll": True,
                    "enforce_qa": enforce_qa,
                    "episode_num": episode_num,
                }
                if (resolve_has_varkw or "end_image_path" in resolve_params) and end_anchor_png is not None:
                    r_kwargs["end_image_path"] = end_anchor_png
                if (resolve_has_varkw or "memory" in resolve_params) and active_memory is not None:
                    r_kwargs["memory"] = active_memory
                if resolve_has_varkw or "on_flow_harvested" in resolve_params:
                    r_kwargs["on_flow_harvested"] = _on_harvested
                if account_ledger is not None:
                    opt_r: dict[str, Any] = {
                        "account_id": acc_id,
                        "authuser_index": u_idx,
                        "target_slot_id": slot_id_val,
                        "account_ledger": account_ledger,
                    }
                    for rk, rv in opt_r.items():
                        if (resolve_has_varkw or rk in resolve_params) and rv not in ("", None):
                            r_kwargs[rk] = rv
                tier_res, path_res = resolve_fn(
                    sh_obj,
                    config,
                    bible,
                    shots_dir,
                    **r_kwargs,
                )
                return tier_res, path_res, deducted_for_attempt[0]

            _maybe_switch_slot(assigned_slot, assigned_u)
            try:
                source_tier, resolved_mp4, already_deducted = _call_resolve(
                    assigned_acc, assigned_u, assigned_slot, est_cost
                )
                if (
                    not already_deducted
                    and account_ledger is not None
                    and assigned_acc
                    and source_tier == "tier2_flow_studio"
                    and est_cost > 0
                    and hasattr(account_ledger, "deduct_credits")
                ):
                    account_ledger.deduct_credits(assigned_acc, est_cost)
            except Exception as res_exc:
                if (
                    account_ledger is None
                    or not assigned_acc
                    or not (
                        hasattr(account_ledger, "mark_account_exhausted")
                        or hasattr(account_ledger, "update_account")
                    )
                ):
                    raise
                _record_shot_account_failure(
                    account_ledger,
                    assigned_acc,
                    res_exc,
                    warnings,
                    shot_id=sh_obj.shot_id,
                )
                tried_accounts: set[str] = {assigned_acc}
                max_failovers = 1
                if hasattr(account_ledger, "list_accounts"):
                    try:
                        max_failovers = max(1, min(10, len(account_ledger.list_accounts())))
                    except Exception:
                        max_failovers = 1
                resolved_ok = False
                last_exc: Exception = res_exc
                for _ in range(max_failovers):
                    sel2 = (
                        account_ledger.select_account(
                            flow_pool_policy,
                            flow_model_mode,
                            sh_dur_exact,
                            allow_watermarked_free=allow_watermarked_free,
                        )
                        if hasattr(account_ledger, "select_account")
                        else None
                    )
                    next_acc = getattr(sel2, "account", None) if sel2 is not None else None
                    n_acc_id = str(getattr(next_acc, "account_id", "") or "") if next_acc is not None else ""
                    if not n_acc_id or n_acc_id in tried_accounts:
                        break
                    tried_accounts.add(n_acc_id)
                    if getattr(sel2, "warning_message", ""):
                        _append_unique_warning(warnings, sel2.warning_message)
                    n_slot = str(getattr(next_acc, "slot_id", "") or "")
                    nu_raw = getattr(next_acc, "authuser_index", None)
                    n_u = int(nu_raw) if nu_raw is not None else None
                    est_fn = getattr(account_ledger, "estimated_shot_cost", None)
                    n_cost = (
                        int(
                            est_fn(
                                flow_model_mode,
                                sh_dur_exact,
                                str(getattr(next_acc, "tier", "free") or "free"),
                            )
                        )
                        if callable(est_fn)
                        else est_cost
                    )
                    _maybe_switch_slot(n_slot, n_u)
                    try:
                        source_tier, resolved_mp4, already_deducted_2 = _call_resolve(
                            n_acc_id, n_u, n_slot, n_cost
                        )
                        if (
                            not already_deducted_2
                            and source_tier == "tier2_flow_studio"
                            and n_cost > 0
                            and hasattr(account_ledger, "deduct_credits")
                        ):
                            account_ledger.deduct_credits(n_acc_id, n_cost)
                        resolved_ok = True
                        break
                    except Exception as retry_exc:
                        last_exc = retry_exc
                        _record_shot_account_failure(
                            account_ledger,
                            n_acc_id,
                            retry_exc,
                            warnings,
                            shot_id=sh_obj.shot_id,
                        )
                if not resolved_ok:
                    raise last_exc

            persistent_mp4 = shots_dir / f"{sh_obj.shot_id}.mp4"
            if Path(resolved_mp4).resolve() != persistent_mp4.resolve():
                shutil.copy2(resolved_mp4, persistent_mp4)
            sh_obj.visual_source_tier = source_tier
            sh_obj.visual_asset_path = str(persistent_mp4)
            scene_sources[source_tier] = scene_sources.get(source_tier, 0) + 1

            tmp_norm = ep_tmp / f"norm_{sh_obj.shot_id}.mp4"
            has_dual_end_rep = bool(
                str(getattr(sh_obj, "end_frame_path", "") or "").strip()
                or bool(getattr(sh_obj, "mutates_setup_ids", None))
            )
            _normalize_shot_clip_1x(
                persistent_mp4,
                tmp_norm,
                width=width,
                height=height,
                fps=fps,
                target_frames=sh_frames,
                threads=threads,
                prefer_nvenc=prefer_nvenc,
                fast_intermediate=bool(config.burn_subtitles),
                preserve_end_frame=has_dual_end_rep,
            )
            norm_dst = norm_shots_dir / f"{sh_obj.shot_id}.mp4"
            tmp_dst = norm_shots_dir / f".{sh_obj.shot_id}.{uuid.uuid4().hex[:6]}.tmp.mp4"
            shutil.copy2(tmp_norm, tmp_dst)
            os.replace(tmp_dst, norm_dst)

            try:
                video_motion_router.extract_last_frame(
                    norm_dst, shots_dir / f"{sh_obj.shot_id}_last.png"
                )
            except Exception:
                pass

            if enforce_qa:
                visual_qa_gate.check_video_segment_quality(
                    norm_dst, context=f"repair:{sh_obj.shot_id}"
                )
                visual_qa_gate.check_non_rigid_video_motion(
                    norm_dst, context=f"repair:{sh_obj.shot_id}"
                )
                try:
                    repair_director = importlib.import_module("making_movie.shot_director").ShotDirector()
                    built_rep_prompt = repair_director.build_shot_video_prompt(
                        sh_obj,
                        sc_obj,
                        bible=bible,
                        preset=preset,
                        memory=active_memory,
                    )
                    anat_rep = visual_qa_gate.check_anatomy_3layer(
                        norm_dst,
                        shot_prompt=built_rep_prompt,
                        quota_mode="zero_quota",
                    )
                    if not anat_rep.get("ok", True):
                        _append_unique_warning(
                            warnings,
                            f"Anatomy QA warning on repaired {sh_obj.shot_id}: {anat_rep.get('defect_reason', 'anatomy_check_failed')}",
                        )
                except (OSError, RuntimeError, ValueError):
                    pass
            return norm_dst

        _emit_progress(progress_cb, f"Regenerating {target_shot.shot_id}...", 0.25)
        norm_n = _resolve_and_normalize_single_shot(
            target_scene,
            target_shot,
            new_frames_n,
            prev_norm_mp4=prev_norm if in_chained else None,
            seed_first_frame=in_anchor if in_chained else None,
            end_anchor_png=out_anchor if out_chained else None,
        )
        repaired_indices: set[int] = {n_idx}

        # Incoming boundary check (3-branch V5.2 continuity or seamless chain)
        repair_trans_kind = str(getattr(target_shot, "transition_kind", "") or "").strip().lower()
        repair_setup_anchor: Path | None = None
        if getattr(target_shot, "setup_id", ""):
            for cs_rep in getattr(target_scene, "camera_setups", None) or []:
                if cs_rep.setup_id == target_shot.setup_id:
                    rep_act_p = (
                        cs_rep.active_anchor_path()
                        if hasattr(cs_rep, "active_anchor_path")
                        else str(getattr(cs_rep, "anchor_keyframe_path", "") or "").strip()
                    )
                    if rep_act_p and Path(rep_act_p).is_file():
                        repair_setup_anchor = Path(rep_act_p)
                        break
        if in_chained and in_anchor is not None:
            n_first_png = _extract_first_frame(
                norm_n, ep_tmp / f"first_{target_shot.shot_id}.png"
            )
            in_cont = visual_qa_gate.check_shot_transition_continuity(
                in_anchor,
                n_first_png,
                repair_trans_kind or "seamless_chain",
                setup_anchor_frame=repair_setup_anchor,
            )
            if not in_cont["passed"]:
                _append_unique_warning(
                    warnings,
                    f"Incoming boundary continuity below threshold on {target_shot.shot_id} "
                    f"(hist_cosine={in_cont['hist_cosine']:.3f}, luma_mad={in_cont['luma_mad']:.4f}).",
                )
        elif repair_trans_kind == "return_to_setup" and repair_setup_anchor is not None:
            n_first_png = _extract_first_frame(
                norm_n, ep_tmp / f"first_{target_shot.shot_id}.png"
            )
            in_cont = visual_qa_gate.check_shot_transition_continuity(
                None,
                n_first_png,
                "return_to_setup",
                setup_anchor_frame=repair_setup_anchor,
            )
            if not in_cont["ok"]:
                _append_unique_warning(
                    warnings,
                    f"Return-to-setup continuity below threshold on {target_shot.shot_id} "
                    f"(hist_cosine={in_cont['hist_cosine']:.3f}, luma_mad={in_cont['luma_mad']:.4f}).",
                )

        # Outgoing boundary check + bounded <= 1 hop cap
        if out_chained and out_anchor is not None and next_shot is not None:
            n_last_png = video_motion_router.extract_last_frame(
                norm_n, ep_tmp / f"last_{target_shot.shot_id}.png"
            )
            out_cont = visual_qa_gate.compute_boundary_continuity(n_last_png, out_anchor)
            if not out_cont["passed"]:
                if int(max_hops) >= 1:
                    _emit_progress(
                        progress_cb,
                        f"Boundary continuity hop 1/1 on {next_shot.shot_id}...",
                        0.45,
                    )
                    next_scene = flat_shots[n_idx + 1][2]
                    has_n2 = (n_idx + 2) < len(flat_shots)
                    n2_shot = flat_shots[n_idx + 2][3] if has_n2 else None
                    n2_chained = (
                        has_n2
                        and n2_shot is not None
                        and bool(n2_shot.chain_from_prev_last_frame)
                        and not bool(n2_shot.scene_cut_reset)
                    )
                    hop_out_anchor: Path | None = None
                    if has_n2 and n2_shot is not None:
                        n2_norm = _ensure_canonical_shot(n2_shot, orig_frames_list[n_idx + 2])
                        hop_out_anchor = _extract_first_frame(
                            n2_norm, ep_tmp / f"hop_out_{next_shot.shot_id}.png"
                        )
                    _append_repair_guidance(
                        next_shot,
                        next_shot=n2_shot,
                        out_chained=n2_chained,
                    )
                    norm_n1 = _resolve_and_normalize_single_shot(
                        next_scene,
                        next_shot,
                        orig_frames_list[n_idx + 1],
                        prev_norm_mp4=norm_n,
                        seed_first_frame=n_last_png,
                        end_anchor_png=hop_out_anchor if n2_chained else None,
                    )
                    repaired_indices.add(n_idx + 1)

                    if n2_chained and hop_out_anchor is not None and n2_shot is not None:
                        n1_last_png = video_motion_router.extract_last_frame(
                            norm_n1, ep_tmp / f"last_{next_shot.shot_id}.png"
                        )
                        hop_cont = visual_qa_gate.compute_boundary_continuity(
                            n1_last_png, hop_out_anchor
                        )
                        if not hop_cont["passed"]:
                            n2_shot.scene_cut_reset = True
                            n2_shot.chain_from_prev_last_frame = False
                            _append_unique_warning(
                                warnings,
                                f"Boundary continuity failed after max_hops=1 between {next_shot.shot_id} "
                                f"and {n2_shot.shot_id}; forced scene_cut_reset=True.",
                            )
                else:
                    next_shot.scene_cut_reset = True
                    next_shot.chain_from_prev_last_frame = False
                    _append_unique_warning(
                        warnings,
                        f"Outgoing boundary continuity failed on {target_shot.shot_id} with max_hops=0; "
                        f"forced {next_shot.shot_id}.scene_cut_reset=True.",
                    )

        # Assemble all unburned canonical segments + enforce <= 1.5 GiB LRU
        _emit_progress(progress_cb, "Assembling canonical segments & checking LRU...", 0.60)
        all_norm_segments: list[Path] = []
        for k_idx, (_, _, _, sh_obj) in enumerate(flat_shots):
            if k_idx == n_idx:
                all_norm_segments.append(norm_n)
            elif k_idx in repaired_indices:
                all_norm_segments.append(norm_shots_dir / f"{sh_obj.shot_id}.mp4")
            else:
                all_norm_segments.append(_ensure_canonical_shot(sh_obj, orig_frames_list[k_idx]))

        manage_normalized_shots_lru(
            proj_dir,
            max_bytes=DEFAULT_NORMALIZED_CACHE_MAX_BYTES,
            protected_paths=set(all_norm_segments),
        )

        # Raw Flow audio re-extraction for repaired shots + re-concat
        preserve_raw_flow = bool(getattr(config, "preserve_raw_flow_audio", True))
        raw_flow_m4a: Path | None = None
        if preserve_raw_flow:
            extract_fn = getattr(audio_engine, "extract_raw_flow_audio", None)
            if callable(extract_fn):
                for r_idx in sorted(repaired_indices):
                    r_sh = flat_shots[r_idx][3]
                    r_dur = new_dur_sec if r_idx == n_idx else (orig_frames_list[r_idx] / float(fps))
                    extract_fn(
                        shots_dir / f"{r_sh.shot_id}.mp4",
                        raw_flow_dir / f"{r_sh.shot_id}_raw.wav",
                        target_duration_sec=r_dur,
                    )
            raw_flow_entries: list[tuple[Path | None, float]] = []
            for k_idx, (_, _, _, sh_obj) in enumerate(flat_shots):
                k_dur = new_dur_sec if k_idx == n_idx else (orig_frames_list[k_idx] / float(fps))
                rw = raw_flow_dir / f"{sh_obj.shot_id}_raw.wav"
                raw_flow_entries.append((rw if rw.is_file() else None, k_dur))
            concat_raw_fn = getattr(audio_engine, "concat_raw_flow_audio_tracks", None)
            if callable(concat_raw_fn):
                raw_flow_m4a = concat_raw_fn(
                    raw_flow_entries,
                    audio_dir / f"{episode_plan.episode_code}_raw_flow_audio.m4a",
                    threads=threads,
                )

        # Audio & Subtitle sync: Mode A (delta_ms == 0) vs Mode B (delta_ms != 0)
        ep_stem = f"Episode_{episode_num:03d}"
        mixed_m4a = audio_dir / f"{episode_plan.episode_code}_mix.m4a"
        voice_only_m4a = audio_dir / f"{episode_plan.episode_code}_voice_only.m4a"
        bgm_override = Path(config.bgm_override_path) if config.bgm_override_path else None
        bgm_path = (
            bgm_override.resolve()
            if (bgm_override is not None and bgm_override.is_file())
            else (audio_dir / f"bgm_{episode_plan.episode_code}.wav")
        )
        cues_json_path = sub_dir / f"{ep_stem}_cues.json"
        srt_path = sub_dir / f"{ep_stem}.srt"
        ass_path = sub_dir / f"{ep_stem}.ass"

        if delta_ms == 0 and mixed_m4a.is_file() and srt_path.is_file() and ass_path.is_file():
            # Mode A: Frame-locked repair keeps scene TTS slices & downstream cues untouched
            _emit_progress(progress_cb, "Mode A (frame-locked): preserving TTS & subtitle cues...", 0.74)
            cues = read_json(cues_json_path) if cues_json_path.is_file() else []
        else:
            _emit_progress(progress_cb, "Mode B: slicing immutable TTS & rippling cues...", 0.74)
            # Load pre-repair cues BEFORE modifying scene durations if _cues.json is absent
            if cues_json_path.is_file():
                try:
                    raw_cues = read_json(cues_json_path)
                    base_cues = raw_cues if isinstance(raw_cues, list) else []
                except Exception:
                    base_cues = []
            else:
                base_cues = []

            if not base_cues:
                # Reconstruct pre-repair shot durations cleanly
                pre_scenes: list[SceneSpec] = []
                pre_durs: list[float] = []
                for sc_i, sc in enumerate(episode_plan.scenes):
                    sc_copy = SceneSpec.from_dict(sc.to_dict())
                    if sc_i == _target_sc_i:
                        for sh_copy in sc_copy.shots:
                            if sh_copy.shot_id == target_shot.shot_id:
                                sh_copy.duration_sec = round(old_dur_sec, 3)
                    sc_pre_dur = sum(
                        max(1, int(round(max(0.1, float(sh.duration_sec or 4.0)) * fps)))
                        for sh in (sc_copy.shots or [])
                    ) / float(fps)
                    pre_scenes.append(sc_copy)
                    pre_durs.append(max(0.05, sc_pre_dur))
                base_cues = subtitle_engine.build_shot_subtitle_cues(pre_scenes, pre_durs)

            # Locate immutable original voice source for target_scene (NEVER overwrite _voice.*)
            immutable_voice = _find_scene_voice_source(target_scene)
            if immutable_voice is None:
                default_sherpa_dir = Path(config.data_root) / "models" / "tts_vi"
                default_vieneu_dir = Path(config.data_root) / "models" / "vieneu_tts"
                immutable_voice, _dur, _bk = _synthesize_scene_audio_with_turns(
                    config,
                    target_scene,
                    audio_dir / f"{target_scene.scene_id}_voice.mp3",
                    bible=bible,
                    memory=active_memory,
                    episode_plan=episode_plan,
                    story_engine_mod=story_engine,
                    allow_network_tts=allow_network_tts,
                    sherpa_dir_arg=default_sherpa_dir if default_sherpa_dir.is_dir() else None,
                    vieneu_dir_arg=default_vieneu_dir if default_vieneu_dir.is_dir() else None,
                    voice_notices=warnings,
                )

            # Slice each shot j from immutable _voice.* at original [audio_slice_start, audio_slice_end]
            fitted_wavs: list[Path] = []
            for sh_j in target_scene.shots:
                raw_sl = _slice_shot_audio_wav(
                    immutable_voice,
                    sh_j.audio_slice_start,
                    sh_j.audio_slice_end,
                    ep_tmp / f"orig_slice_{sh_j.shot_id}.wav",
                )
                fitted_wav = _fit_wav_slice_duration(
                    raw_sl,
                    float(sh_j.duration_sec or 4.0),
                    ep_tmp / f"fitted_slice_{sh_j.shot_id}.wav",
                )
                fitted_wavs.append(fitted_wav)

            repaired_scene_wav = audio_dir / f"{target_scene.scene_id}_voice_repaired.wav"
            _concat_pcm16_stereo_wavs(fitted_wavs, repaired_scene_wav)
            target_scene.measured_audio_sec = round(
                sum(float(sh.duration_sec or 0.0) for sh in target_scene.shots), 4
            )

            # Rebuild scene_entries across all scenes for episode audio mix
            scene_entries: list[tuple[Path, float, float, list[str]]] = []
            for sc in episode_plan.scenes:
                rep_wav = audio_dir / f"{sc.scene_id}_voice_repaired.wav"
                sc_voice = rep_wav if rep_wav.is_file() else _find_scene_voice_source(sc)
                if sc_voice is None:
                    sc_voice = _fit_wav_slice_duration(
                        None,
                        max(0.5, float(sc.measured_audio_sec or sc.target_duration_sec or 4.0)),
                        ep_tmp / f"silent_{sc.scene_id}.wav",
                    )
                if sc.shots:
                    sc_frames = sum(
                        max(1, int(round(max(0.1, float(sh.duration_sec or 4.0)) * fps)))
                        for sh in sc.shots
                    )
                    sc_dur_exact = sc_frames / float(fps)
                else:
                    sc_dur_exact = max(1, int(round(max(0.3, float(sc.measured_audio_sec or 4.0)) * fps))) / float(fps)
                sc_voice_dur = measure_duration_sec(sc_voice)
                scene_entries.append((sc_voice, sc_voice_dur, sc_dur_exact, list(sc.sfx_cues)))

            total_dur_exact = sum(e[2] for e in scene_entries)
            if not bgm_path.is_file():
                audio_engine.synthesize_procedural_bgm(
                    episode_plan.bgm_mood or preset.bgm_mood,
                    max(4.0, total_dur_exact),
                    bgm_path,
                )
            audio_engine.build_episode_audio_mix(
                scene_entries,
                bgm_path,
                mixed_m4a,
                sfx_dir=sfx_dir,
                threads=threads,
            )
            voice_only_fn = getattr(audio_engine, "build_voice_only_track", None)
            if callable(voice_only_fn):
                voice_only_fn(scene_entries, voice_only_m4a, threads=threads)

            cues = (
                subtitle_engine.ripple_from_shot(base_cues, target_shot.shot_id, delta_ms)
                if delta_ms != 0
                else base_cues
            )
            atomic_write_json(cues_json_path, cues)
            srt_path = subtitle_engine.write_srt(cues, srt_path)
            ass_path = subtitle_engine.write_ass(
                cues,
                ass_path,
                style_name=config.subtitle_style or preset.subtitle_style,
                width=width,
                height=height,
            )

        # Concat all unburned canonical shots with -c:v copy, mux audio, and burn .ass once
        _emit_progress(progress_cb, "Restitching episode with -c:v copy...", 0.85)
        concat_v_mp4 = ep_tmp / "concat_video.mp4"
        _concat_video_only_segments(all_norm_segments, concat_v_mp4)

        out_mp4 = ep_dir / f"{ep_stem}.mp4"
        has_ass_burn = bool(config.burn_subtitles and ass_path.is_file() and (cues or ass_path.stat().st_size > 0))
        if has_ass_burn:
            ass_expr = subtitle_engine.ffmpeg_ass_filter_expr(ass_path)

            def _build_burn_cmd(v_enc_args: list[str]) -> list[str]:
                return [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    str(threads),
                    "-i",
                    str(concat_v_mp4),
                    "-i",
                    str(mixed_m4a),
                    "-vf",
                    ass_expr,
                    "-map",
                    "0:v:0",
                    "-map",
                    "1:a:0",
                    *v_enc_args,
                    "-r",
                    str(fps),
                    "-fps_mode",
                    "cfr",
                    "-video_track_timescale",
                    "15360",
                    "-c:a",
                    "aac",
                    "-b:a",
                    "192k",
                    "-ar",
                    "44100",
                    "-ac",
                    "2",
                    "-shortest",
                    "-movflags",
                    "+faststart",
                    str(out_mp4),
                ]

            final_encoder = encode_with_nvenc_or_cpu(
                _build_burn_cmd, prefer_nvenc=prefer_nvenc, threads=threads
            )
        else:
            mux_proc = subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-i",
                    str(concat_v_mp4),
                    "-i",
                    str(mixed_m4a),
                    "-map",
                    "0:v:0",
                    "-map",
                    "1:a:0",
                    "-c:v",
                    "copy",
                    "-c:a",
                    "copy",
                    "-video_track_timescale",
                    "15360",
                    "-shortest",
                    "-movflags",
                    "+faststart",
                    str(out_mp4),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=_creationflags(),
                timeout=600,
            )
            if mux_proc.returncode != 0:
                raise RuntimeError(
                    f"Repair mux failed (rc={mux_proc.returncode}): {mux_proc.stderr[-1000:]}"
                )
            final_encoder = "concat_copy"

        _emit_progress(progress_cb, "Verifying repaired episode QA...", 0.94)
        qa_paths = extract_qa_frames(out_mp4, qa_dir)
        if enforce_qa:
            for qa_idx, qa_frame in enumerate(qa_paths):
                visual_qa_gate.check_image_quality(
                    qa_frame,
                    context=f"{ep_stem}:repair_qa_{qa_idx:02d}",
                )
        final_info = _probe_stream_info(out_mp4)
        mem_path = proj_dir / "story_memory.json"
        if mem_path.is_file() or active_memory is not None:
            if mem_path.is_file():
                mem_to_update = StoryMemory.from_dict(read_json(mem_path))
            else:
                assert active_memory is not None
                mem_to_update = StoryMemory.from_dict(active_memory.to_dict())
            mem_to_update = _call_update_story_memory_safe(
                story_engine, mem_to_update, episode_plan, bible
            )
            atomic_write_json(mem_path, mem_to_update.to_dict())
        story_engine.save_storyboard(episode_plan, sb_path)

        audio_artifacts: dict[str, str] = {}
        if raw_flow_m4a is not None and raw_flow_m4a.is_file():
            audio_artifacts["raw_flow_audio"] = str(raw_flow_m4a)
        elif (audio_dir / f"{episode_plan.episode_code}_raw_flow_audio.m4a").is_file():
            rf_existing = audio_dir / f"{episode_plan.episode_code}_raw_flow_audio.m4a"
            audio_artifacts["raw_flow_audio"] = str(rf_existing)
            raw_flow_m4a = rf_existing
        if voice_only_m4a.is_file():
            audio_artifacts["voice_only"] = str(voice_only_m4a)
        if bgm_path.is_file():
            audio_artifacts["bgm"] = str(bgm_path)
        if mixed_m4a.is_file():
            audio_artifacts["mix"] = str(mixed_m4a)

        result = RenderJobResult(
            ok=True,
            episode_num=int(episode_plan.episode_num),
            output_mp4=str(out_mp4),
            srt_path=str(srt_path) if srt_path.is_file() else "",
            ass_path=str(ass_path) if ass_path.is_file() else "",
            qa_frames=[str(p) for p in qa_paths],
            duration_sec=round(float(final_info["duration_sec"]), 3),
            size_bytes=int(out_mp4.stat().st_size),
            encoder_used=final_encoder,
            scene_sources=scene_sources,
            warnings=warnings,
            raw_flow_audio_path=str(raw_flow_m4a) if raw_flow_m4a is not None and raw_flow_m4a.is_file() else "",
            audio_artifacts=audio_artifacts,
        )

        history_entry = {
            "timestamp": utc_now_iso(),
            "type": "repair_shot",
            "shot_id": target_shot.shot_id,
            "delta_ms": delta_ms,
            "hops": len(repaired_indices) - 1,
            **result.to_dict(),
        }
        with (logs_dir / "render_history.jsonl").open("a", encoding="utf-8") as hf:
            hf.write(json.dumps(history_entry, ensure_ascii=False) + "\n")

        _emit_progress(progress_cb, f"Surgical repair complete ({target_shot.shot_id}).", 1.0)
        return result
    finally:
        shutil.rmtree(ep_tmp, ignore_errors=True)
        try:
            if tmp_root.is_dir() and not any(tmp_root.iterdir()):
                tmp_root.rmdir()
        except OSError:
            pass


__all__ = [
    "DEFAULT_NORMALIZED_CACHE_MAX_BYTES",
    "LocalMockFlowWorker",
    "encode_with_nvenc_or_cpu",
    "manage_normalized_shots_lru",
    "render_episode",
    "render_sample_30s",
    "repair_shot",
    "stitch_marathon",
]
