#!/usr/bin/env python3
"""install_strata_qwen4.py — Tự động tải (Resume) & đóng gói Qwen4-35B-A3B Abliterated cho 4gbVramStrata.

Quy tắc cứng về ổ đĩa:
  - TUYỆT ĐỐI KHÔNG ghi hay tạm lưu bất kỳ byte nào lên ổ F:.
  - Điều phối thông minh giữa 2 ổ NVMe C: và D::
      1. Tải tạm Shard 1 (18.03 GB) vào C:\\...\\Strata_Qwen4\\staging.
      2. Tách trunk40 (17.5 GB) + đóng gói native pack (2.5 GB) + tokenizer sang D:\\4gbVramStrata.
      3. Xóa ngay Shard 1 tạm trên C: để thu hồi 18.03 GB dung lượng.
      4. Tải Shard 2 PLE (10.73 GB) cố định tại C:\\...\\Strata_Qwen4\\ple (đọc song song 2 ổ NVMe).
      5. Ghi cấu hình chuẩn strata-qwen4-ud-q3_k_xl.json của 4gbVramStrata.
"""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
from typing import Any

HERE = pathlib.Path(__file__).resolve().parent
CONFIG_PATH = HERE / "config.json"


def guard_no_f_drive(*paths: pathlib.Path) -> None:
    for p in paths:
        s = str(p.resolve())
        if s.upper().startswith("F:"):
            raise RuntimeError(f"Vi phạm quy tắc: Đường dẫn {s} nằm trên ổ F:!")


def free_gb(path: pathlib.Path) -> float:
    probe = path
    while not probe.exists() and probe.parent != probe:
        probe = probe.parent
    return shutil.disk_usage(probe).free / (1024**3)


def download_resumable(url: str, dst: pathlib.Path, label: str) -> None:
    import requests  # từ D:\4gbVramStrata\.venv

    guard_no_f_drive(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    part = dst.with_name(dst.name + ".part")

    # Kiểm tra kích thước chuẩn từ server
    head = requests.get(url, stream=True, timeout=30, headers={"User-Agent": "4gbVramStrata-Installer/1.0"})
    head.raise_for_status()
    expected_bytes = int(head.headers.get("Content-Length") or 0)
    head.close()

    if dst.is_file() and (expected_bytes == 0 or dst.stat().st_size == expected_bytes):
        print(f"[OK] Đã có sẵn {label}: {dst} ({dst.stat().st_size / (1024**3):.2f} GB)", flush=True)
        return

    existing = part.stat().st_size if part.is_file() else 0
    if expected_bytes > 0 and existing > expected_bytes:
        part.unlink(missing_ok=True)
        existing = 0

    headers = {"User-Agent": "4gbVramStrata-Installer/1.0"}
    mode = "wb"
    if existing > 0:
        headers["Range"] = f"bytes={existing}-"
        mode = "ab"
        print(f"[RESUME] Tiếp tục tải {label} từ {existing / (1024**3):.2f} GB ...", flush=True)
    else:
        print(f"[DOWNLOAD] Bắt đầu tải {label} ({expected_bytes / (1024**3):.2f} GB) -> {dst}", flush=True)

    t0 = time.time()
    last_log = t0
    downloaded = existing

    with requests.get(url, stream=True, timeout=60, headers=headers) as resp:
        if existing > 0 and resp.status_code == 200:
            # Server không trả 206 -> ghi lại từ đầu
            mode = "wb"
            downloaded = 0
        resp.raise_for_status()
        with open(part, mode) as fh:
            for chunk in resp.iter_content(chunk_size=4 * 1024 * 1024):
                if not chunk:
                    continue
                fh.write(chunk)
                downloaded += len(chunk)
                now = time.time()
                if now - last_log >= 5.0:
                    pct = (downloaded * 100.0 / expected_bytes) if expected_bytes else 0.0
                    speed_mb = (downloaded - existing) / max(0.1, now - t0) / (1024**2)
                    rem_s = ((expected_bytes - downloaded) / max(1.0, (downloaded - existing) / max(0.1, now - t0))) if expected_bytes else 0
                    print(
                        f"  ... {label}: {downloaded / (1024**3):.2f} / {expected_bytes / (1024**3):.2f} GB "
                        f"({pct:.1f}%) | {speed_mb:.1f} MB/s | ETA ~{int(rem_s // 60)}m{int(rem_s % 60):02d}s",
                        flush=True,
                    )
                    last_log = now

    if expected_bytes > 0 and part.stat().st_size != expected_bytes:
        raise RuntimeError(
            f"Kích thước tải về không khớp cho {label}: {part.stat().st_size} != {expected_bytes}"
        )
    os.replace(part, dst)
    print(f"[DONE] Tải hoàn tất {label}: {dst} ({dst.stat().st_size / (1024**3):.2f} GB)", flush=True)


def verify_gguf_magic(path: pathlib.Path) -> None:
    with open(path, "rb") as fh:
        magic = fh.read(4)
    if magic != b"GGUF":
        raise RuntimeError(f"File {path} không có header GGUF hợp lệ (magic={magic!r})")


def main() -> int:
    cfg: dict[str, Any] = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    strata_root = pathlib.Path(cfg["strata_root"])
    venv_py = pathlib.Path(cfg["venv_python"])
    engine_exe = pathlib.Path(cfg["engine_exe"])
    run_cfg_path = pathlib.Path(cfg["run_config"])
    ple_dir = pathlib.Path(cfg["ple_dir"])
    staging_dir = pathlib.Path(cfg["staging_dir"])
    models_dir = pathlib.Path(cfg["models_dir"])
    pack_dir = pathlib.Path(cfg["pack_dir"])
    quant = str(cfg["quant"])
    hf_repo = str(cfg["hf_repo"])
    port = int(cfg.get("port", 8080))

    guard_no_f_drive(strata_root, venv_py, engine_exe, run_cfg_path, ple_dir, staging_dir, models_dir, pack_dir)

    print("=== KIỂM TRA DUNG LƯỢNG TRỐNG C: & D: (0 BYTE TRÊN F:) ===", flush=True)
    print(f"  Ổ C: trống {free_gb( pathlib.Path('C:/') ):.2f} GB", flush=True)
    print(f"  Ổ D: trống {free_gb( pathlib.Path('D:/') ):.2f} GB", flush=True)

    if not engine_exe.is_file():
        raise RuntimeError(f"Chưa tìm thấy engine {engine_exe}. Hãy biên dịch strata.exe (q4_lite) trước.")

    # Nạp module setup của 4gbVramStrata
    import certifi

    os.environ["SSL_CERT_FILE"] = certifi.where()
    os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()
    sys.path.insert(0, str(strata_root))
    import setup as strata_setup  # type: ignore

    # Đảm bảo llama.cpp gguf-py sẵn sàng cho qwen4_split_gguf.py / iq_pack.py / strata_tokenizer.py
    print("\n=== BƯỚC 1: CHUẨN BỊ GGUF-PY TỪ 4GBVRAMSTRATA ===", flush=True)
    llama_dir = strata_setup.get_llama_cpp()
    gguf_env = dict(
        os.environ,
        PYTHONUTF8="1",
        PYTHONIOENCODING="utf-8",
        STRATA_GGUF_PY=str(pathlib.Path(llama_dir) / "gguf-py"),
    )

    trunk_path = models_dir / f"qwen4-trunk40-{quant.lower()}.gguf"
    models_dir.mkdir(parents=True, exist_ok=True)
    pack_dir.mkdir(parents=True, exist_ok=True)
    ple_dir.mkdir(parents=True, exist_ok=True)

    need_shard1_work = not (
        trunk_path.is_file()
        and (pack_dir / "native_experts.txt").is_file()
        and (pack_dir / "compat-bf16.json").is_file()
        and (pack_dir / "tokenizer" / "vocab.json").is_file()
    )

    shard1_url = (
        f"https://huggingface.co/{hf_repo}/resolve/main/{quant}/"
        f"Qwen4-35B-A3B-abliterated-{quant}-00001-of-00002.gguf"
    )
    shard2_url = (
        f"https://huggingface.co/{hf_repo}/resolve/main/{quant}/"
        f"Qwen4-35B-A3B-abliterated-{quant}-00002-of-00002.gguf"
    )

    shard1_tmp = staging_dir / f"Qwen4-35B-A3B-{quant}-00001-of-00002.gguf"
    shard2_ple = ple_dir / f"Qwen4-35B-A3B-{quant}-00002-of-00002.gguf"

    if need_shard1_work:
        if not shard1_tmp.is_file() and free_gb(pathlib.Path("C:/")) < 19.5:
            raise RuntimeError(f"Ổ C: cần tối thiểu 19.5 GB trống để tải tạm Shard 1 (hiện có {free_gb(pathlib.Path('C:/')):.2f} GB)")
        if free_gb(pathlib.Path("D:/")) < 21.0:
            raise RuntimeError(f"Ổ D: cần tối thiểu 21.0 GB trống cho trunk40 + pack (hiện có {free_gb(pathlib.Path('D:/')):.2f} GB)")

        print("\n=== BƯỚC 2: TẢI TẠM SHARD 1 (ABLITERATED) VÀO C: NVME ===", flush=True)
        download_resumable(shard1_url, shard1_tmp, f"Shard 1 ({quant} Abliterated)")
        verify_gguf_magic(shard1_tmp)

        if not (pack_dir / "tokenizer" / "vocab.json").is_file():
            print("\n=== BƯỚC 3A: TRÍCH XUẤT TOKENIZER ===", flush=True)
            subprocess.run(
                [
                    str(venv_py),
                    str(strata_root / "tools" / "strata_tokenizer.py"),
                    "--gguf",
                    str(shard1_tmp),
                    "--out",
                    str(pack_dir),
                ],
                env=gguf_env,
                check=True,
            )

        if not trunk_path.is_file():
            print("\n=== BƯỚC 3B: TÁCH TRUNK 40 LỚP SANG D:\\4gbVramStrata\\models ===", flush=True)
            trunk_part = trunk_path.with_name(trunk_path.name + ".part")
            trunk_part.unlink(missing_ok=True)
            subprocess.run(
                [
                    str(venv_py),
                    str(strata_root / "tools" / "qwen4_split_gguf.py"),
                    "--gguf",
                    str(shard1_tmp),
                    "--out",
                    str(trunk_part),
                ],
                env=gguf_env,
                check=True,
            )
            os.replace(trunk_part, trunk_path)

        # Xóa ngay Shard 1 tạm trên C: trước khi chạy iq_pack / tải Shard 2 để ổ C: luôn rộng rãi!
        print("\n=== BƯỚC 3C: DỌN SẠCH SHARD 1 TẠM TRÊN C: (+18.03 GB) ===", flush=True)
        shard1_tmp.unlink(missing_ok=True)
        shutil.rmtree(staging_dir, ignore_errors=True)
        print(f"  Ổ C: sau khi dọn Shard 1 tạm còn trống {free_gb(pathlib.Path('C:/')):.2f} GB", flush=True)

        if not ((pack_dir / "native_experts.txt").is_file() and (pack_dir / "compat-bf16.json").is_file()):
            print("\n=== BƯỚC 3D: ĐÓNG GÓI NATIVE PACK (iq_pack.py) TRÊN D: ===", flush=True)
            subprocess.run(
                [
                    str(venv_py),
                    str(strata_root / "tools" / "iq_pack.py"),
                    "--gguf",
                    str(trunk_path),
                    "--out",
                    str(pack_dir),
                    "--compat-bf16",
                ],
                env=gguf_env,
                check=True,
            )

    profile_dst = pack_dir / "expert-profile.bin"
    shipped_profile = strata_root / "data" / "qwen4-expert-profile-trace.bin"
    if not profile_dst.is_file():
        if shipped_profile.is_file():
            shutil.copyfile(shipped_profile, profile_dst)
            print("[OK] Đã gắn expert-profile-trace.bin chuẩn RTX 3050 4GB", flush=True)
        else:
            subprocess.run(
                [
                    str(venv_py),
                    str(strata_root / "tools" / "make_profile.py"),
                    "--no-base",
                    "--n-layer",
                    "40",
                    "--n-expert",
                    "256",
                    "--out",
                    str(profile_dst),
                ],
                env=gguf_env,
                check=True,
            )

    print("\n=== BƯỚC 4: TẢI SHARD 2 (BẢNG N-GRAM PLE 10.73 GB) VÀO C: NVME ===", flush=True)
    if not shard2_ple.is_file() and free_gb(pathlib.Path("C:/")) < 12.0:
        raise RuntimeError(f"Ổ C: cần tối thiểu 12.0 GB trống cho PLE shard (hiện có {free_gb(pathlib.Path('C:/')):.2f} GB)")
    download_resumable(shard2_url, shard2_ple, f"Shard 2 PLE ({quant})")
    verify_gguf_magic(shard2_ple)

    print("\n=== BƯỚC 5: GHI BUILD.JSON & CẤU HÌNH CHẠY 4GBVRAMSTRATA ===", flush=True)
    cuda_bin = pathlib.Path(r"C:\Users\games\AppData\Local\Strata_Qwen4\cuda13.3\bin")
    cuda_dirs = [str(cuda_bin)] if cuda_bin.is_dir() else []

    stamp_path = engine_exe.parent / "BUILD.json"
    stamp_data = {
        "source": "local",
        "version": strata_setup.source_version(),
        "geometry": "q4_lite",
        "archs": [86],
        "toolkit": 13,
        "src": strata_setup.source_hash(strata_setup.ENGINE_SOURCES),
        "cuda_dirs": cuda_dirs,
    }
    stamp_path.write_text(json.dumps(stamp_data, indent=2), encoding="utf-8")

    fam = strata_setup.QWEN4_FAMILIES["qwen4"]
    d = fam["models"][quant]
    vram_gb = 4.0
    ram_gb = 31.34
    ctx = 16384 if os.name == "nt" else strata_setup.qwen4_context(vram_gb)
    slots = strata_setup.qwen4_cache_slots(quant, d, vram_gb)
    resident = strata_setup.qwen4_resident_budget(d, ram_gb)
    reserve = 512 if os.name == "nt" else 240
    args = strata_setup.qwen4_args(
        pack_dir,
        trunk_path,
        shard2_ple,
        profile_dst if profile_dst.exists() else None,
        ctx,
        slots,
        resident,
        reserve,
    )
    if os.name == "nt":
        # Windows WDDM + OCCT RAM Manager optimization:
        # 160 slots (4/layer) + 512 MiB reserve leaves WDDM VRAM headroom,
        # and --resident-experts (kResidentWhatFits) pins the maximum hot experts fitting in boosted RAM!
        cleaned_args: list[str] = []
        skip_next = False
        for idx, val in enumerate(args):
            if skip_next:
                skip_next = False
                continue
            if val == "--resident-budget-gib":
                cleaned_args.append("--resident-experts")
                skip_next = True
                continue
            if val == "--expert-cache" and idx + 1 < len(args):
                cleaned_args.extend(["--expert-cache", "160"])
                skip_next = True
                continue
            cleaned_args.append(val)
        args = cleaned_args
    env_cfg = strata_setup.qwen4_env(False)
    if os.name == "nt":
        # Allow Windows Standby File Cache to hold cold experts in free physical RAM without hitting Commit Charge limit
        env_cfg["STRATA_UNBUFFERED_LOAD"] = "0"
    run_cfg = {
        "exe": str(engine_exe),
        "args": args,
        "env": env_cfg,
        "cwd": str(strata_root),
        "tokenizer": str(pack_dir / "tokenizer"),
        "model_name": f"qwen4-35b-a3b-{quant.lower()}",
        "display_name": f"Qwen4-35B-A3B Abliterated {quant} (4gbVramStrata)",
        "arch": "qwen4exp",
        "log": str(strata_root / f"strata-qwen4-{quant.lower()}.log"),
        "lib_dirs": cuda_dirs,
        "port": port,
        "gpu": 0,
        "gpus_asked": True,
        "fit_max_tokens": True,
        "switch_on_request": True,
        "reasoning_budget_tokens": 4096,
        "reasoning_close_retry": True,
        "reasoning_loop_recovery": "wrap",
    }
    run_cfg_path.write_text(json.dumps(run_cfg, indent=2, ensure_ascii=False), encoding="utf-8")

    # Dọn thư mục build trung gian nếu còn để tiết kiệm dung lượng ổ D:
    build_dir = strata_root / "build-qwen4"
    if build_dir.is_dir():
        shutil.rmtree(build_dir, ignore_errors=True)

    print("\n=== HOÀN TẤT ĐÓNG GÓI QWEN4-35B-A3B ABLITERATED TRÊN 4GBVRAMSTRATA ===", flush=True)
    print(f"  Run config : {run_cfg_path}", flush=True)
    print(f"  Engine     : {engine_exe}", flush=True)
    print(f"  Trunk (D:) : {trunk_path} ({trunk_path.stat().st_size / (1024**3):.2f} GB)", flush=True)
    print(f"  PLE   (C:) : {shard2_ple} ({shard2_ple.stat().st_size / (1024**3):.2f} GB)", flush=True)
    print(f"  Ổ C: trống : {free_gb(pathlib.Path('C:/')):.2f} GB", flush=True)
    print(f"  Ổ D: trống : {free_gb(pathlib.Path('D:/')):.2f} GB", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
