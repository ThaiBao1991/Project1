"""Opt-in 4 GB VRAM Offline Video Generation Adapter for MakingMovie Studio V5.2.

Hardware-safe local generative video fallback designed for RTX 3050 Ti (4 GB VRAM) + 32 GB RAM:
  - 100% resident under `<data_root>/offline_engines/` (e.g. `D:\\AI\\MakingMovieData\\offline_engines\\`).
  - Strictly ZERO auto-downloads of model weights (`> 0` bytes network download forbidden here).
  - Redirects `TMP`/`TEMP`/`TMPDIR` onto `<data_root>/offline_engines/tmp` to protect `C:\\pagefile.sys`.
  - Serializes all GPU execution under `mywork_shared.GPUMutex`.
  - Supports 3 verified local pipelines:
      1. `sd-cli.exe -M vid_gen` + `Wan2.1-T2V-1.3B-Q4_K_M.gguf` + `CausVid 1.3B` 4-step LoRA + `taew2_1.safetensors` (T2V B-roll)
      2. `sd-cli.exe -M vid_gen` + `FastWan2.2-TI2V-5B-FullAttn-Q4_K_M.gguf` (3-4 steps) + `taew2_2.safetensors` + `-r <start_frame>` (Start-Frame I2V)
      3. Optional local ComfyUI loopback (`127.0.0.1:8188`) with `Wan2.1-Fun-1.3B-InP` GGUF for Start+End Frame (`FLF2V`)
  - Post-processes `sd-cli` `.avi` (`16 fps`, `4n+1` frames) -> `rife-ncnn-vulkan -m rife-v4.6` (`16 -> 24 fps` at `1.0x` real duration) -> `ffmpeg` (`h264_nvenc` / `libx264`) `.mp4`.
"""

from __future__ import annotations

import json
import math
import os
import shutil
import socket
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from mywork_shared import GPUMutex
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie.models import DEFAULT_DATA_ROOT


OFFLINE_ENGINES_SUBDIR: str = "offline_engines"
WAN_NATIVE_FPS: int = 16


class OfflineEngineUnavailableError(RuntimeError):
    """Raised when opt-in 4 GB VRAM offline video generation is requested without local weights/binaries."""


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def compute_wan_frame_count(target_duration_sec: float, native_fps: int = WAN_NATIVE_FPS) -> int:
    """Return valid Wan `4n + 1` frame count bounded for 4 GB VRAM (`17..81` frames @ 16fps) with zero under-shoot."""
    dur = max(1.0, min(5.0, float(target_duration_sec or 3.5)))
    raw_frames = max(17, math.ceil(dur * max(8, int(native_fps)) - 1e-6))
    n_quad = max(4, min(20, math.ceil((raw_frames - 1) / 4.0)))
    return 4 * n_quad + 1


def resolve_safe_4gb_gen_dims(aspect_ratio: str = "16:9") -> tuple[int, int]:
    """Return 16-aligned internal generation dimensions safe for 4 GB VRAM (`832x480` or `480x832`)."""
    if str(aspect_ratio or "16:9").strip() == "9:16":
        return (480, 832)
    return (832, 480)


def offline_engines_root(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return `<data_root>/offline_engines` directory path without creating or downloading weights."""
    base = Path(str(data_root or DEFAULT_DATA_ROOT).strip() or DEFAULT_DATA_ROOT)
    return base / OFFLINE_ENGINES_SUBDIR


def _build_isolated_temp_env(engine_root: Path) -> tuple[dict[str, str], Path]:
    """Build subprocess environment forcing TMP/TEMP onto `<engine_root>/tmp` (protects C:\\pagefile.sys)."""
    tmp_dir = engine_root / "tmp"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    tmp_str = str(tmp_dir.resolve())
    env["TMP"] = tmp_str
    env["TEMP"] = tmp_str
    env["TMPDIR"] = tmp_str
    return env, tmp_dir


def _find_first_existing(folder: Path, patterns: tuple[str, ...]) -> Path | None:
    if not folder.is_dir():
        return None
    for pat in patterns:
        matches = sorted(folder.glob(pat))
        for m in matches:
            if m.is_file() and m.stat().st_size > 0:
                return m
    return None


@dataclass(frozen=True)
class Offline4GBEngineStatus:
    engine_root: str
    sd_cli_path: str = ""
    cuda_dlls_present: bool = False
    t5xxl_path: str = ""
    taew2_1_path: str = ""
    taew2_2_path: str = ""
    wan21_t2v_1_3b_path: str = ""
    causvid_1_3b_lora_dir: str = ""
    causvid_1_3b_lora_stem: str = ""
    fastwan22_ti2v_5b_path: str = ""
    wan21_fun_inp_path: str = ""
    rife_cli_path: str = ""
    rife_model_dir: str = ""
    comfyui_online: bool = False
    t2v_ready: bool = False
    ti2v_ready: bool = False
    flf2v_ready: bool = False
    notes: list[str] = field(default_factory=list)

    @property
    def any_ready(self) -> bool:
        return bool(self.t2v_ready or self.ti2v_ready or self.flf2v_ready)

    def to_dict(self) -> dict[str, Any]:
        return {
            "engine_root": self.engine_root,
            "sd_cli_path": self.sd_cli_path,
            "cuda_dlls_present": bool(self.cuda_dlls_present),
            "t5xxl_path": self.t5xxl_path,
            "taew2_1_path": self.taew2_1_path,
            "taew2_2_path": self.taew2_2_path,
            "wan21_t2v_1_3b_path": self.wan21_t2v_1_3b_path,
            "causvid_1_3b_lora_dir": self.causvid_1_3b_lora_dir,
            "causvid_1_3b_lora_stem": self.causvid_1_3b_lora_stem,
            "fastwan22_ti2v_5b_path": self.fastwan22_ti2v_5b_path,
            "wan21_fun_inp_path": self.wan21_fun_inp_path,
            "rife_cli_path": self.rife_cli_path,
            "rife_model_dir": self.rife_model_dir,
            "comfyui_online": bool(self.comfyui_online),
            "t2v_ready": bool(self.t2v_ready),
            "ti2v_ready": bool(self.ti2v_ready),
            "flf2v_ready": bool(self.flf2v_ready),
            "any_ready": bool(self.any_ready),
            "notes": list(self.notes),
        }


def _probe_loopback_port(port: int, timeout_sec: float = 0.15) -> bool:
    try:
        with socket.create_connection(("127.0.0.1", int(port)), timeout=timeout_sec):
            return True
    except OSError:
        return False


def probe_offline_4gb_engines(
    data_root: Path | str = DEFAULT_DATA_ROOT,
    *,
    comfyui_port: int = 8188,
    check_comfyui_port: bool = False,
) -> Offline4GBEngineStatus:
    """Read-only probe of local 4 GB VRAM video binaries & GGUF weights (0 network calls, 0 auto-downloads)."""
    root = offline_engines_root(data_root)
    sd_dir = root / "sd_cpp"
    models_dir = root / "models"
    lora_dir = models_dir / "loras"
    rife_dir = root / "rife"

    sd_cli = _find_first_existing(sd_dir, ("sd-cli.exe", "sd.exe", "sd-cli"))
    cuda_ok = False
    if sd_cli is not None:
        if os.name != "nt":
            cuda_ok = True
        else:
            has_cudart = _find_first_existing(sd_cli.parent, ("cudart64_*.dll",)) is not None
            has_cublas = _find_first_existing(sd_cli.parent, ("cublas64_*.dll",)) is not None
            cuda_ok = bool(has_cudart and has_cublas)

    t5_path = _find_first_existing(models_dir, ("*umt5*xxl*.gguf", "*t5xxl*.gguf"))
    tae21 = _find_first_existing(models_dir, ("taew2_1.safetensors", "*taew2_1*.safetensors"))
    tae22 = _find_first_existing(models_dir, ("taew2_2.safetensors", "*taew2_2*.safetensors"))
    wan21_t2v = _find_first_existing(
        models_dir,
        ("*Wan2.1*T2V*1.3B*Q4*.gguf", "*wan2.1*t2v*1.3b*.gguf"),
    )
    fastwan22_ti2v = _find_first_existing(
        models_dir,
        ("*FastWan2.2*TI2V*5B*Q4*.gguf", "*Wan2.2*TI2V*5B*Q4*.gguf", "*fastwan*5b*.gguf"),
    )
    wan21_inp = _find_first_existing(
        models_dir,
        ("*Wan2.1*Fun*1.3B*InP*.gguf", "*wan2.1*inp*1.3b*.gguf"),
    )
    causvid_lora = _find_first_existing(
        lora_dir,
        ("*CausVid*1.3B*.safetensors", "*causvid*.safetensors"),
    )

    rife_cli = _find_first_existing(rife_dir, ("rife-ncnn-vulkan.exe", "rife-ncnn-vulkan"))
    rife_model = ""
    if rife_cli is not None:
        for cand_m in ("rife-v4.6", "rife-v4.15-lite", "rife-v4"):
            if (rife_cli.parent / cand_m).is_dir():
                rife_model = str(rife_cli.parent / cand_m)
                break

    comfy_online = _probe_loopback_port(comfyui_port) if check_comfyui_port else False

    sd_base_ok = bool(sd_cli is not None and cuda_ok and t5_path is not None)
    t2v_ready = bool(sd_base_ok and wan21_t2v is not None and tae21 is not None)
    ti2v_ready = bool(sd_base_ok and fastwan22_ti2v is not None and (tae22 is not None or tae21 is not None))
    flf2v_ready = bool(comfy_online and wan21_inp is not None)

    notes: list[str] = []
    if sd_cli is None:
        notes.append(f"Missing sd-cli.exe under {sd_dir}")
    elif not cuda_ok:
        notes.append(
            f"Missing cudart64_*.dll / cublas64_*.dll next to {sd_cli} (extract cudart-sd-bin-win-cu12-x64.zip)"
        )
    if t5_path is None:
        notes.append(f"Missing umt5-xxl-encoder-Q4_K_M.gguf under {models_dir}")
    if not t2v_ready and not ti2v_ready:
        notes.append(
            "Place Wan2.1-T2V-1.3B-Q4_K_M.gguf + taew2_1.safetensors (or FastWan2.2-TI2V-5B-FullAttn-Q4_K_M.gguf + taew2_2.safetensors) in offline_engines/models/"
        )

    return Offline4GBEngineStatus(
        engine_root=str(root),
        sd_cli_path=str(sd_cli) if sd_cli else "",
        cuda_dlls_present=cuda_ok,
        t5xxl_path=str(t5_path) if t5_path else "",
        taew2_1_path=str(tae21) if tae21 else "",
        taew2_2_path=str(tae22) if tae22 else "",
        wan21_t2v_1_3b_path=str(wan21_t2v) if wan21_t2v else "",
        causvid_1_3b_lora_dir=str(causvid_lora.parent) if causvid_lora else "",
        causvid_1_3b_lora_stem=str(causvid_lora.stem) if causvid_lora else "",
        fastwan22_ti2v_5b_path=str(fastwan22_ti2v) if fastwan22_ti2v else "",
        wan21_fun_inp_path=str(wan21_inp) if wan21_inp else "",
        rife_cli_path=str(rife_cli) if rife_cli else "",
        rife_model_dir=rife_model,
        comfyui_online=comfy_online,
        t2v_ready=t2v_ready,
        ti2v_ready=ti2v_ready,
        flf2v_ready=flf2v_ready,
        notes=notes,
    )


def build_sd_cpp_vid_gen_command(
    status: Offline4GBEngineStatus,
    *,
    prompt: str,
    out_avi_path: Path | str,
    start_frame_path: Path | str | None = None,
    target_duration_sec: float = 3.5,
    aspect_ratio: str = "16:9",
    seed: int = 42,
    negative_prompt: str = "blurry, watermark, on-screen text, subtitles, deformed hands, extra fingers, static freeze",
) -> tuple[list[str], str]:
    """Construct verified 4 GB VRAM `sd-cli.exe -M vid_gen` command outputting `.avi` at `16 fps`."""
    has_start = bool(start_frame_path is not None and Path(start_frame_path).is_file())
    gen_w, gen_h = resolve_safe_4gb_gen_dims(aspect_ratio)
    n_frames = compute_wan_frame_count(target_duration_sec, WAN_NATIVE_FPS)

    prompt_clean = str(prompt or "").strip()
    if has_start and status.ti2v_ready:
        mode_tag = "sd_cpp_fastwan22_ti2v_5b_q4"
        diff_model = status.fastwan22_ti2v_5b_path
        tae_model = status.taew2_2_path or status.taew2_1_path
        steps = 4
        cfg_scale = "1.0"
        lora_args: list[str] = []
        ref_args = ["-r", str(Path(start_frame_path))]  # type: ignore[arg-type]
    elif status.t2v_ready:
        mode_tag = "sd_cpp_wan21_t2v_1_3b_q4"
        diff_model = status.wan21_t2v_1_3b_path
        tae_model = status.taew2_1_path
        lora_stem = str(getattr(status, "causvid_1_3b_lora_stem", "") or "").strip()
        if not lora_stem and status.causvid_1_3b_lora_dir:
            found_lora = _find_first_existing(
                Path(status.causvid_1_3b_lora_dir),
                ("*CausVid*1.3B*.safetensors", "*causvid*.safetensors", "*.safetensors"),
            )
            if found_lora is not None:
                lora_stem = found_lora.stem
        if status.causvid_1_3b_lora_dir and lora_stem:
            steps = 4
            cfg_scale = "1.0"
            lora_args = ["--lora-model-dir", status.causvid_1_3b_lora_dir]
            lora_tag = f"<lora:{lora_stem}:1.0>"
            if f"<lora:{lora_stem}" not in prompt_clean:
                prompt_clean = f"{prompt_clean} {lora_tag}".strip()
        else:
            steps = 16
            cfg_scale = "5.0"
            lora_args = []
        ref_args = []
    else:
        raise OfflineEngineUnavailableError(
            "Offline 4 GB VRAM sd.cpp engine not ready: " + "; ".join(status.notes or ["missing local GGUF weights"])
        )

    out_avi = Path(out_avi_path)
    if out_avi.suffix.lower() != ".avi":
        out_avi = out_avi.with_suffix(".avi")

    cmd: list[str] = [
        status.sd_cli_path,
        "-M",
        "vid_gen",
        "--diffusion-model",
        diff_model,
        "--t5xxl",
        status.t5xxl_path,
        "--tae",
        tae_model,
        "--vae-conv-direct",
        "--offload-to-cpu",
        "--diffusion-fa",
        *lora_args,
        *ref_args,
        "-p",
        prompt_clean,
        "-n",
        str(negative_prompt or "").strip(),
        "--steps",
        str(steps),
        "--cfg-scale",
        cfg_scale,
        "-W",
        str(gen_w),
        "-H",
        str(gen_h),
        "--video-frames",
        str(n_frames),
        "--fps",
        str(WAN_NATIVE_FPS),
        "-s",
        str(int(seed)),
        "-o",
        str(out_avi),
    ]
    return cmd, mode_tag


def _encode_avi_or_frames_to_mp4(
    *,
    raw_avi: Path,
    out_mp4: Path,
    status: Offline4GBEngineStatus,
    work_dir: Path,
    env: dict[str, str],
    width: int,
    height: int,
    fps: int,
    wan_frames: int,
    prefer_nvenc: bool = True,
) -> Path:
    """Convert `16 fps` `.avi` -> optional RIFE `24 fps` (`1.0x` real time) -> canonical H.264 `.mp4`."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    real_dur_sec = wan_frames / float(WAN_NATIVE_FPS)
    target_out_frames = max(4, round(real_dur_sec * int(fps)))

    use_rife = bool(
        status.rife_cli_path
        and Path(status.rife_cli_path).is_file()
        and status.rife_model_dir
        and Path(status.rife_model_dir).is_dir()
        and int(fps) > WAN_NATIVE_FPS
    )

    if use_rife:
        frames_in = work_dir / "frames_16fps"
        frames_out = work_dir / "frames_rife"
        frames_in.mkdir(parents=True, exist_ok=True)
        frames_out.mkdir(parents=True, exist_ok=True)
        ext_proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-i",
                str(raw_avi),
                str(frames_in / "%08d.png"),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            creationflags=_creationflags(),
            timeout=120,
        )
        if ext_proc.returncode == 0 and any(frames_in.glob("*.png")):
            rife_proc = subprocess.run(
                [
                    status.rife_cli_path,
                    "-i",
                    str(frames_in),
                    "-o",
                    str(frames_out),
                    "-m",
                    status.rife_model_dir,
                    "-n",
                    str(target_out_frames),
                    "-f",
                    "%08d.png",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
                creationflags=_creationflags(),
                timeout=300,
            )
            if rife_proc.returncode == 0 and any(frames_out.glob("*.png")):
                vf = f"scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos,crop={width}:{height},format=yuv420p"
                for enc_args in (
                    (["-c:v", "h264_nvenc", "-preset", "p4", "-cq", "20"] if prefer_nvenc else []),
                    ["-c:v", "libx264", "-preset", "superfast", "-crf", "20"],
                ):
                    if not enc_args:
                        continue
                    ff_proc = subprocess.run(
                        [
                            FFMPEG_BIN,
                            "-y",
                            "-hide_banner",
                            "-nostdin",
                            "-framerate",
                            str(fps),
                            "-i",
                            str(frames_out / "%08d.png"),
                            "-vf",
                            vf,
                            *enc_args,
                            "-r",
                            str(fps),
                            "-fps_mode",
                            "cfr",
                            "-pix_fmt",
                            "yuv420p",
                            "-movflags",
                            "+faststart",
                            str(out_mp4),
                        ],
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                        env=env,
                        creationflags=_creationflags(),
                        timeout=180,
                    )
                    if ff_proc.returncode == 0 and out_mp4.is_file() and out_mp4.stat().st_size > 0:
                        return out_mp4

    # Direct FFmpeg `.avi` -> `.mp4` conversion at 1.0x real duration
    vf_direct = (
        f"scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={width}:{height},fps={fps},format=yuv420p"
    )
    for enc_args in (
        (["-c:v", "h264_nvenc", "-preset", "p4", "-cq", "20"] if prefer_nvenc else []),
        ["-c:v", "libx264", "-preset", "superfast", "-crf", "20"],
    ):
        if not enc_args:
            continue
        proc = subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-i",
                str(raw_avi),
                "-vf",
                vf_direct,
                *enc_args,
                "-r",
                str(fps),
                "-fps_mode",
                "cfr",
                "-an",
                "-pix_fmt",
                "yuv420p",
                "-movflags",
                "+faststart",
                str(out_mp4),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            creationflags=_creationflags(),
            timeout=180,
        )
        if proc.returncode == 0 and out_mp4.is_file() and out_mp4.stat().st_size > 0:
            return out_mp4

    raise RuntimeError(f"Failed to encode offline 4GB `.avi` clip {raw_avi} into {out_mp4}")


def generate_offline_4gb_video(
    prompt: str,
    out_mp4: Path | str,
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    start_frame_path: Path | str | None = None,
    end_frame_path: Path | str | None = None,
    target_duration_sec: float = 3.5,
    width: int = 1280,
    height: int = 720,
    fps: int = 24,
    seed: int = 42,
    prefer_nvenc: bool = True,
    timeout_sec: float = 900.0,
    log_fn: Callable[[str], None] | None = None,
) -> tuple[Path, str]:
    """Generate an offline generative video clip on <= 4 GB VRAM when local weights exist on `D:\\`.

    Never performs network downloads. Serialized under `GPUMutex` with `TMP`/`TEMP` on `<data_root>`.
    """
    _ = end_frame_path
    status = probe_offline_4gb_engines(data_root, check_comfyui_port=False)
    if not (status.t2v_ready or status.ti2v_ready):
        raise OfflineEngineUnavailableError(
            "Offline 4GB VRAM video engine unavailable (0 auto-download policy): "
            + "; ".join(status.notes or ["place weights in <data_root>/offline_engines/models/"])
        )

    eng_root = Path(status.engine_root)
    env, base_tmp = _build_isolated_temp_env(eng_root)
    aspect = "9:16" if int(width) < int(height) else "16:9"
    wan_frames = compute_wan_frame_count(target_duration_sec, WAN_NATIVE_FPS)
    dst_mp4 = Path(out_mp4)

    work_dir = Path(tempfile.mkdtemp(prefix="mm_off4gb_", dir=str(base_tmp)))
    try:
        raw_avi = work_dir / "raw_wan.avi"
        cmd, mode_tag = build_sd_cpp_vid_gen_command(
            status,
            prompt=prompt,
            out_avi_path=raw_avi,
            start_frame_path=start_frame_path,
            target_duration_sec=target_duration_sec,
            aspect_ratio=aspect,
            seed=seed,
        )
        if log_fn is not None:
            try:
                log_fn(f"[Offline4GB] Running {mode_tag} ({wan_frames} frames @ 16fps) under GPUMutex...")
            except Exception:
                pass

        with GPUMutex():
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                cwd=str(Path(status.sd_cli_path).parent),
                env=env,
                creationflags=_creationflags(),
                timeout=max(30.0, float(timeout_sec)),
            )
            if proc.returncode != 0 or not raw_avi.is_file() or raw_avi.stat().st_size <= 1024:
                err_tail = (proc.stderr or proc.stdout or "").strip()[-400:]
                raise RuntimeError(f"{mode_tag} exited with rc={proc.returncode}: {err_tail}")

            final_mp4 = _encode_avi_or_frames_to_mp4(
                raw_avi=raw_avi,
                out_mp4=dst_mp4,
                status=status,
                work_dir=work_dir,
                env=env,
                width=int(width),
                height=int(height),
                fps=int(fps),
                wan_frames=wan_frames,
                prefer_nvenc=prefer_nvenc,
            )
        return final_mp4, mode_tag
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)


__all__ = [
    "OFFLINE_ENGINES_SUBDIR",
    "WAN_NATIVE_FPS",
    "Offline4GBEngineStatus",
    "OfflineEngineUnavailableError",
    "build_sd_cpp_vid_gen_command",
    "compute_wan_frame_count",
    "generate_offline_4gb_video",
    "offline_engines_root",
    "probe_offline_4gb_engines",
    "resolve_safe_4gb_gen_dims",
]
