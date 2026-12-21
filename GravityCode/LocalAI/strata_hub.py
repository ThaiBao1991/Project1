#!/usr/bin/env python3
"""strata_hub.py — Bộ điều khiển trung tâm cho 4gbVramStrata (Qwen4-35B-A3B Abliterated) + Quản trị RAM chuẩn OCCT.

Quản lý vòng đời server 4gbVramStrata (D:\\4gbVramStrata\\serve\\server.py + engine-qwen4\\strata.exe),
tích hợp trực tiếp `ram_manager.py` (cảm biến chuẩn OCCT, Smart RAM Boost tự động trước khi nạp AI,
theo dõi Physical RAM / Commit Charge / GPU Watt-Clock-Temp và thu hồi sạch bộ nhớ khi tắt).
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from ram_manager import (  # noqa: E402
    get_full_memory_snapshot,
    get_gpu_occt_sensors,
    get_top_memory_processes,
    launch_occt,
    load_occt_profile,
    smart_ram_boost,
)

CONFIG_PATH = HERE / "config.json"
STATE_PATH = HERE / ".strata_runtime_state.json"

CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000 if os.name == "nt" else 0)
CREATE_NEW_PROCESS_GROUP = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x00000200 if os.name == "nt" else 0)
CREATE_BREAKAWAY_FROM_JOB = 0x01000000 if os.name == "nt" else 0


def load_config() -> dict[str, Any]:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def save_config(cfg: dict[str, Any]) -> None:
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")


def get_disk_free_gb() -> dict[str, float]:
    out: dict[str, float] = {}
    for drv in ("C:\\", "D:\\"):
        if os.path.exists(drv):
            usage = shutil.disk_usage(drv)
            out[drv[0]] = round(usage.free / (1024**3), 2)
    return out


class StrataHub:
    """Quản lý kết nối, tối ưu RAM kiểu OCCT và tiến trình server 4gbVramStrata."""

    def __init__(self, cfg: dict[str, Any] | None = None) -> None:
        self.cfg = cfg or load_config()
        self.strata_root = pathlib.Path(self.cfg["strata_root"])
        self.venv_python = pathlib.Path(self.cfg["venv_python"])
        self.engine_exe = pathlib.Path(self.cfg["engine_exe"])
        self.run_config = pathlib.Path(self.cfg["run_config"])
        self.host = str(self.cfg.get("host", "127.0.0.1"))
        self.port = int(self.cfg.get("port", 8080))
        self.base_url = f"http://{self.host}:{self.port}"
        self.occt_profile = load_occt_profile(
            pathlib.Path(self.cfg["occt_config"]) if self.cfg.get("occt_config") else None
        )

    def _http_json(self, path: str, payload: dict[str, Any] | None = None, timeout: float = 4.0) -> tuple[int, dict[str, Any]]:
        url = f"{self.base_url}{path}"
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"} if data is not None else {},
            method="POST" if data is not None else "GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return resp.status, json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace") if exc.fp else ""
            try:
                return exc.code, json.loads(raw) if raw else {"error": str(exc)}
            except Exception:
                return exc.code, {"error": raw or str(exc)}
        except Exception as exc:
            return 0, {"error": str(exc)}

    def installation_status(self) -> dict[str, Any]:
        ple_dir = pathlib.Path(self.cfg["ple_dir"])
        ple_files = list(ple_dir.glob("*.gguf")) if ple_dir.exists() else []
        models_dir = pathlib.Path(self.cfg["models_dir"])
        trunk_files = list(models_dir.glob("qwen4-trunk40-*.gguf")) if models_dir.exists() else []
        pack_dir = pathlib.Path(self.cfg["pack_dir"])
        pack_ready = (pack_dir / "native_experts.txt").exists() and (pack_dir / "tokenizer" / "vocab.json").exists()
        occt_exe = pathlib.Path(self.cfg.get("occt_exe") or (HERE / "OCCT" / "OCCT.exe"))
        return {
            "strata_cloned": (self.strata_root / "serve" / "server.py").is_file(),
            "engine_built": self.engine_exe.is_file(),
            "trunk_ready": bool(trunk_files),
            "ple_ready": bool(ple_files),
            "pack_ready": pack_ready,
            "run_config_ready": self.run_config.is_file(),
            "occt_ready": occt_exe.is_file(),
            "all_ready": (
                self.engine_exe.is_file()
                and bool(trunk_files)
                and bool(ple_files)
                and pack_ready
                and self.run_config.is_file()
            ),
        }

    def server_status(self, include_top_procs: bool = False) -> dict[str, Any]:
        code, health = self._http_json("/health", timeout=2.5)
        online = code == 200 and health.get("service") == "strata"
        loaded = bool(health.get("loaded")) if online else False
        model_name = ""
        if online:
            c2, cur = self._http_json("/api/models/current", timeout=2.5)
            if c2 == 200 and isinstance(cur.get("model"), dict):
                model_name = str(cur["model"].get("display_name") or cur["model"].get("id") or "")
        out: dict[str, Any] = {
            "online": online,
            "loaded": loaded,
            "model": model_name or self.cfg.get("model_id", ""),
            "base_url": self.base_url,
            "health": health if online else {},
            "install": self.installation_status(),
            "gpu": get_gpu_occt_sensors(int(self.occt_profile.get("temp_alert_c", 90))),
            "ram": get_full_memory_snapshot(self.occt_profile),
            "disks": get_disk_free_gb(),
            "occt": self.occt_profile,
        }
        if include_top_procs:
            out["top_processes"] = get_top_memory_processes(6)
        return out

    def start_server(
        self,
        wait_ready: bool = True,
        timeout_sec: float = 240.0,
        boost_ram_first: bool | None = None,
    ) -> dict[str, Any]:
        st = self.server_status()
        if st["online"] and st["loaded"]:
            return {"ok": True, "already_running": True, "base_url": self.base_url, "status": st}

        inst = st["install"]
        if not inst["all_ready"]:
            missing = [k for k, v in inst.items() if k not in ("all_ready", "occt_ready") and not v]
            return {
                "ok": False,
                "error": f"Chưa cài đủ thành phần ({', '.join(missing)}). Hãy chạy install_strata_qwen4.py trước.",
            }

        do_boost = self.cfg.get("auto_boost_ram_on_start", True) if boost_ram_first is None else boost_ram_first
        boost_result: dict[str, Any] | None = None
        if do_boost:
            boost_result = smart_ram_boost()

        log_path = HERE / "strata_server.log"
        cuda_bin = pathlib.Path(r"C:\Users\games\AppData\Local\Strata_Qwen4\cuda13.3\bin")
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"
        if cuda_bin.is_dir():
            env["PATH"] = f"{cuda_bin};{env.get('PATH', '')}"

        cmd = [
            str(self.venv_python),
            str(self.strata_root / "serve" / "server.py"),
            "--engine",
            "strata",
            "--config",
            str(self.run_config),
            "--port",
            str(self.port),
        ]

        log_fh = open(log_path, "a", encoding="utf-8")
        base_flags = CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP
        try:
            proc = subprocess.Popen(
                cmd,
                cwd=str(self.strata_root),
                env=env,
                stdout=log_fh,
                stderr=subprocess.STDOUT,
                creationflags=base_flags | CREATE_BREAKAWAY_FROM_JOB,
            )
        except OSError:
            proc = subprocess.Popen(
                cmd,
                cwd=str(self.strata_root),
                env=env,
                stdout=log_fh,
                stderr=subprocess.STDOUT,
                creationflags=base_flags,
            )

        STATE_PATH.write_text(
            json.dumps({"pid": proc.pid, "port": self.port, "started_at": time.time(), "log": str(log_path)}, indent=2),
            encoding="utf-8",
        )

        if not wait_ready:
            return {"ok": True, "pid": proc.pid, "base_url": self.base_url, "starting": True, "ram_boost": boost_result}

        deadline = time.time() + timeout_sec
        while time.time() < deadline:
            if proc.poll() is not None:
                tail = ""
                try:
                    tail = "\n".join(log_path.read_text(encoding="utf-8", errors="replace").splitlines()[-25:])
                except Exception:
                    pass
                return {"ok": False, "error": f"Server thoát sớm (mã {proc.returncode}). Log:\n{tail}"}
            cur = self.server_status()
            if cur["online"] and cur["loaded"]:
                return {
                    "ok": True,
                    "pid": proc.pid,
                    "base_url": self.base_url,
                    "ram_boost": boost_result,
                    "status": cur,
                }
            time.sleep(1.5)

        return {"ok": False, "error": f"Quá thời gian chờ ({int(timeout_sec)}s) khi nạp Qwen4-35B-A3B. Kiểm tra {log_path}."}

    def stop_server(self) -> dict[str, Any]:
        killed: list[int] = []
        if STATE_PATH.exists():
            try:
                meta = json.loads(STATE_PATH.read_text(encoding="utf-8"))
                pid = int(meta.get("pid") or 0)
                if pid > 0:
                    subprocess.run(
                        ["taskkill", "/PID", str(pid), "/T", "/F"],
                        capture_output=True,
                        creationflags=CREATE_NO_WINDOW,
                    )
                    killed.append(pid)
            except Exception:
                pass
            STATE_PATH.unlink(missing_ok=True)

        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/IM", "strata.exe", "/F"],
                capture_output=True,
                creationflags=CREATE_NO_WINDOW,
            )
        time.sleep(1.0)
        return {"ok": True, "killed_pids": killed, "status": self.server_status()}

    def open_occt_app(self) -> dict[str, Any]:
        occt_exe = pathlib.Path(self.cfg.get("occt_exe") or (HERE / "OCCT" / "OCCT.exe"))
        return launch_occt(occt_exe)

    def run_benchmark(self) -> subprocess.CompletedProcess[str]:
        cuda_bin = pathlib.Path(r"C:\Users\games\AppData\Local\Strata_Qwen4\cuda13.3\bin")
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"
        if cuda_bin.is_dir():
            env["PATH"] = f"{cuda_bin};{env.get('PATH', '')}"
        return subprocess.run(
            [
                str(self.venv_python),
                str(self.strata_root / "fourgbvramstrata.py"),
                "benchmark",
                "--model",
                str(self.cfg["model_id"]),
                "--port",
                str(self.port),
            ],
            cwd=str(self.strata_root),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="Quản lý Server 4gbVramStrata & Tối ưu RAM chuẩn OCCT")
    ap.add_argument(
        "action",
        choices=["status", "start", "stop", "benchmark", "boost-ram", "ram-report", "open-occt"],
        nargs="?",
        default="status",
    )
    ap.add_argument("--no-wait", action="store_true", help="Khởi động nền không chờ nạp xong")
    ap.add_argument("--no-boost", action="store_true", help="Không tự dọn RAM trước khi bật")
    args = ap.parse_args()

    hub = StrataHub()
    if args.action == "status":
        print(json.dumps(hub.server_status(include_top_procs=True), indent=2, ensure_ascii=False))
        return 0
    if args.action == "ram-report":
        print(json.dumps(hub.server_status(include_top_procs=True)["ram"], indent=2, ensure_ascii=False))
        return 0
    if args.action == "boost-ram":
        print(json.dumps(smart_ram_boost(), indent=2, ensure_ascii=False))
        return 0
    if args.action == "open-occt":
        print(json.dumps(hub.open_occt_app(), indent=2, ensure_ascii=False))
        return 0
    if args.action == "start":
        res = hub.start_server(
            wait_ready=not args.no_wait,
            boost_ram_first=(False if args.no_boost else None),
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res.get("ok") else 1
    if args.action == "stop":
        res = hub.stop_server()
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    if args.action == "benchmark":
        proc = hub.run_benchmark()
        print(proc.stdout)
        if proc.stderr:
            print(proc.stderr, file=sys.stderr)
        return proc.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
