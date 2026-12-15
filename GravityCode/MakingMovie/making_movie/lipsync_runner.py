# -*- coding: utf-8 -*-
"""Lip sync runner — chạy trong venv AI ``<data_root>/envs/mm_ai`` (torch cu126).

Hợp đồng CLI (do ``lip_sync_engine.build_lipsync_command`` xây):

    python lipsync_runner.py --backend wav2lip --video V.mp4 --audio A.wav \
        --out OUT.mp4 --weights-root ROOT --language vi --no-download

Nguyên tắc bất di bất dịch:
- **KHÔNG BAO GIỜ tự tải weight** (``--no-download`` là mặc định ngầm định):
  weight phải nằm local dưới ``ROOT/<backend>/``; thiếu thì thoát mã 2 với JSON lỗi.
- Output ``OUT.mp4`` = video đã khớp khẩu hình + audio mux (renderer sẽ strip audio
  lại bằng ``_normalize_shot_clip_1x`` vì timeline audio dùng riêng).
- In JSON ra stdout để renderer đọc kết quả; lỗi cũng là JSON (không nuốt lỗi im lặng).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

FFMPEG = "ffmpeg"  # wav2lip inference.py cũng cần ffmpeg trên PATH
FFPROBE = "ffprobe"


def _fail(code: int, error: str, **extra) -> int:
    print(json.dumps({"ok": False, "error": error, **extra}, ensure_ascii=False))
    return code


def _probe_video_stream(path: Path) -> tuple[int, float]:
    """Trả (nb_frames, fps) của stream video. Lỗi thì trả (0, 0.0)."""
    try:
        proc = subprocess.run(
            [
                FFPROBE, "-v", "error", "-select_streams", "v:0",
                "-count_frames",
                "-show_entries", "stream=nb_read_frames,r_frame_rate",
                "-of", "json", str(path),
            ],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=180,
        )
        payload = json.loads(proc.stdout or "{}")
        st = (payload.get("streams") or [{}])[0]
        n = int(float(st.get("nb_read_frames") or 0))
        rate = str(st.get("r_frame_rate") or "0/0")
        num, _, den = rate.partition("/")
        fps = float(num) / float(den) if den and float(den) else 0.0
        return n, fps
    except Exception:
        return 0, 0.0


def _force_video_frames(src: Path, dst: Path, n_frames: int, fps: float) -> None:
    """Ép video đúng ``n_frames`` (clone frame cuối nếu thiếu), giữ nguyên audio.

    Wav2Lip chỉ sinh ra ``len(mel_chunks)`` frame — thường ÍT hơn video gốc
    (đo được 45/48 @2s 24fps). Container duration vẫn = 2.0s nhờ track audio nên
    ``_normalize_shot_clip_1x`` tưởng đã đủ và KHÔNG pad → shot ngắn hơn 0.125s
    → lệch timeline so với audio. Sửa ngay tại nguồn.
    """
    if n_frames <= 0:
        return
    fps = fps if fps > 0 else 24.0
    pad_sec = max(1.0, (n_frames + 5) / fps)
    tmp = dst.with_name(dst.stem + ".fixframes.mp4")
    tmp.unlink(missing_ok=True)
    proc = subprocess.run(
        [
            FFMPEG, "-y", "-hide_banner", "-nostdin",
            "-i", str(src),
            "-vf", f"tpad=stop_mode=clone:stop_duration={pad_sec:.3f}",
            "-r", f"{fps:g}",
            "-fps_mode", "cfr",
            "-frames:v", str(int(n_frames)),
            "-c:a", "copy",
            "-movflags", "+faststart",
            str(tmp),
        ],
        capture_output=True,
    )
    if proc.returncode != 0 or not tmp.is_file() or tmp.stat().st_size <= 1024:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(
            "ép số frame thất bại: " + proc.stderr.decode("utf-8", "replace")[-400:]
        )
    dst.unlink(missing_ok=True)
    tmp.replace(dst)


def _find_wav2lip_weight(bdir: Path) -> Path | None:
    for cand in (
        bdir / "checkpoints" / "wav2lip_gan.pth",
        bdir / "wav2lip_gan.pth",
        bdir / "checkpoints" / "wav2lip.pth",
    ):
        if cand.is_file() and cand.stat().st_size > 1024 * 1024:
            return cand
    return None


def _standardize_audio(src: Path, dst: Path) -> Path:
    dst.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [
            FFMPEG, "-y", "-hide_banner", "-nostdin",
            "-i", str(src),
            "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le",
            str(dst),
        ],
        capture_output=True,
    )
    if proc.returncode != 0 or not dst.is_file() or dst.stat().st_size <= 64:
        raise RuntimeError(
            "standardize audio thất bại: "
            + proc.stderr.decode("utf-8", "replace")[-400:]
        )
    return dst


def _run_wav2lip(bdir: Path, weight: Path, video: Path, audio16k: Path, out: Path, batch: int) -> None:
    inference_py = bdir / "inference.py"
    if not inference_py.is_file():
        raise FileNotFoundError(
            f"thiếu inference.py trong {bdir} — dán code Wav2Lip (camenduru/Wav2Lip) vào đó"
        )
    (bdir / "temp").mkdir(parents=True, exist_ok=True)
    # face_det_batch_size PHẢI nhỏ: s3fd chạy trên frame 1080p, batch 4 nuốt ~3.9 GB VRAM
    # trên card 4 GB → WDDM paging thầm lặng (không báo OOM) → 347s vẫn không xong.
    # Đã đo: 8/1 → 65.7s OK; 32/4 → treo. Không tự ý tăng lại.
    cmd = [
        sys.executable,
        str(inference_py),
        "--checkpoint_path", str(weight),
        "--face", str(video),
        "--audio", str(audio16k),
        "--outfile", str(out),
        "--wav2lip_batch_size", str(int(batch)),
        "--face_det_batch_size", "1",
    ]
    proc = subprocess.run(cmd, cwd=str(bdir), capture_output=True, timeout=1800)
    if proc.returncode != 0 or not out.is_file() or out.stat().st_size <= 1024:
        tail = (proc.stderr or b"").decode("utf-8", "replace")[-800:]
        raise RuntimeError(f"wav2lip inference rc={proc.returncode}: {tail}")
    # Wav2Lip sinh ra đúng số mel chunk → hay THIẾT frame so với clip gốc. Ép lại.
    n_in, fps_in = _probe_video_stream(video)
    n_out, _ = _probe_video_stream(out)
    if n_in > 0 and n_out != n_in:
        _force_video_frames(out, out, n_in, fps_in)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="MakingMovie lip sync runner (no auto-download)")
    ap.add_argument("--backend", required=True, choices=["musetalk", "wav2lip"])
    ap.add_argument("--video", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--weights-root", required=True)
    ap.add_argument("--language", default="vi")
    ap.add_argument("--no-download", action="store_true", help="weight chỉ đọc local, không tải")
    ap.add_argument(
        "--batch-size",
        type=int,
        default=8,
        help="wav2lip batch (mặc định 8 — đã đo: 32 làm cạn VRAM 4GB trên 1080p)",
    )
    args = ap.parse_args(argv)

    video = Path(args.video)
    audio = Path(args.audio)
    out = Path(args.out)
    bdir = Path(args.weights_root) / args.backend

    if not video.is_file():
        return _fail(4, f"video không tồn tại: {video}")
    if not audio.is_file():
        return _fail(4, f"audio không tồn tại: {audio}")

    if args.backend == "musetalk":
        # Weight MuseTalk chưa được cấp (user chưa tải) — không tự tải, không phá render.
        has_mt = any(
            p.suffix.lower() in {".pt", ".pth", ".bin", ".onnx"}
            for p in (bdir.rglob("*") if bdir.is_dir() else [])
            if p.is_file()
        )
        if not has_mt:
            return _fail(
                2,
                f"musetalk weights chưa có tại {bdir} — tự tải từ "
                "huggingface.co/TMElyralab/MuseTalk rồi đặt vào đó (code không tự tải)",
            )
        return _fail(3, f"musetalk backend chưa được cài code inference trong runner ({bdir})")

    weight = _find_wav2lip_weight(bdir)
    if weight is None:
        return _fail(
            2,
            f"thiếu weight wav2lip tại {bdir} — tự tải wav2lip_gan.pth từ "
            "huggingface.co/camenduru/Wav2Lip rồi đặt vào (code không tự tải)",
        )

    out.parent.mkdir(parents=True, exist_ok=True)
    audio16k = out.with_name(out.stem + "_16k.wav")
    try:
        _standardize_audio(audio, audio16k)
        _run_wav2lip(bdir, weight, video, audio16k, out, args.batch_size)
    except subprocess.TimeoutExpired:
        return _fail(5, "wav2lip inference quá 30 phút")
    except Exception as exc:
        return _fail(1, str(exc))
    finally:
        try:
            audio16k.unlink(missing_ok=True)
        except OSError:
            pass

    print(
        json.dumps(
            {
                "ok": True,
                "backend": args.backend,
                "out": str(out),
                "bytes": out.stat().st_size,
                "weight": str(weight),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
