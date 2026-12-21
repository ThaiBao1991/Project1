"""Download & verify pure-ONNX InsightFace models (SCRFD, ArcFace, GenderAge) strictly on D:\\."""

from __future__ import annotations

import argparse
import sys
import urllib.request
from pathlib import Path

DEFAULT_DATA_ROOT = Path(r"D:\AI\MakingMovieData")

MODEL_SPECS: dict[str, tuple[str, int]] = {
    "det_10g.onnx": (
        "https://huggingface.co/public-data/insightface/resolve/main/models/buffalo_l/det_10g.onnx",
        10_000_000,
    ),
    "w600k_mbf.onnx": (
        "https://huggingface.co/immich-app/buffalo_s/resolve/main/recognition/model.onnx",
        10_000_000,
    ),
    "genderage.onnx": (
        "https://huggingface.co/public-data/insightface/resolve/main/models/buffalo_l/genderage.onnx",
        500_000,
    ),
}


def _download_atomic(url: str, target: Path, min_bytes: int) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file() and target.stat().st_size >= min_bytes:
        print(f"  [SKIP] {target.name} ({target.stat().st_size / 1048576:.2f} MiB)")
        return
    tmp = target.with_name(f".{target.name}.download.tmp")
    print(f"  [GET]  {target.name} <- {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "MakingMovieStudio/5.4"})
    with urllib.request.urlopen(req, timeout=180) as resp, tmp.open("wb") as fh:
        while True:
            chunk = resp.read(262144)
            if not chunk:
                break
            fh.write(chunk)
    size = tmp.stat().st_size
    if size < min_bytes:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"Downloaded {target.name} too small ({size} bytes < {min_bytes})")
    tmp.replace(target)
    print(f"  [OK]   {target.name} ({size / 1048576:.2f} MiB)")


def verify_onnx_sessions(model_dir: Path) -> None:
    import onnxruntime as ort

    for fname in MODEL_SPECS:
        p = model_dir / fname
        if not p.is_file():
            raise FileNotFoundError(f"Missing ONNX model: {p}")
        sess = ort.InferenceSession(str(p), providers=["CPUExecutionProvider"])
        inps = [(i.name, i.shape) for i in sess.get_inputs()]
        outs = [(o.name, o.shape) for o in sess.get_outputs()]
        print(f"  [ORT]  {fname}: inputs={inps} outputs={outs}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage InsightFace ONNX models on D:\\AI\\MakingMovieData")
    ap.add_argument("--data-root", default=str(DEFAULT_DATA_ROOT), help="External data root on D:\\")
    args = ap.parse_args(argv)

    data_root = Path(args.data_root)
    model_dir = data_root / "models" / "insightface"
    print(f"=== Staging Pure-ONNX Identity & Age QA Models -> {model_dir} ===")
    for fname, (url, min_b) in MODEL_SPECS.items():
        _download_atomic(url, model_dir / fname, min_b)
    verify_onnx_sessions(model_dir)
    total_mb = sum((model_dir / f).stat().st_size for f in MODEL_SPECS) / 1048576.0
    print(f"=== DONE: {len(MODEL_SPECS)} ONNX models ready ({total_mb:.2f} MiB on {model_dir.drive}) ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
