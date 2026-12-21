#!/usr/bin/env python3
"""ram_manager.py — Bộ Quản Trị, Cảm Biến & Tối Ưu RAM chuẩn OCCT tích hợp cho LocalAI.

Đọc trực tiếp cấu hình cảm biến/ngưỡng an toàn từ `LocalAI/OCCT/OCCT.config.json` và cung cấp:
  1. Telemetry bộ nhớ chuẩn OCCT (Physical RAM, System File Cache, Virtual Commit Limit/Used/Free,
     ước tính số GiB Experts Qwen4 có thể ghim vào RAM ngay thời điểm hiện tại).
  2. Cảm biến GPU mở rộng kiểu OCCT (VRAM, Core/Mem Clock MHz, Power Draw W, Temp °C + cảnh báo nhiệt).
  3. Bảng phân tích Top ứng dụng đang chiếm RAM/Commit (gom nhóm theo tên tiến trình, chạy <15ms bằng Win32 API).
  4. Smart RAM Boost (`EmptyWorkingSet` Win32 API): Thu hồi an toàn các trang RAM nhàn rỗi của app nền
     (bảo vệ tuyệt đối `strata.exe` và tiến trình hệ thống) để tối đa hóa RAM vật lý trống trước khi chạy AI.
  5. Mở trực tiếp `LocalAI/OCCT/OCCT.exe` khi cần kiểm tra tải (Stress Test) phần cứng.
"""

from __future__ import annotations

import argparse
import ctypes
from ctypes import wintypes
import json
import os
import pathlib
import subprocess
import time
from typing import Any

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_OCCT_DIR = HERE / "OCCT"
DEFAULT_OCCT_EXE = DEFAULT_OCCT_DIR / "OCCT.exe"
DEFAULT_OCCT_CFG = DEFAULT_OCCT_DIR / "OCCT.config.json"

CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000 if os.name == "nt" else 0)

# Kích thước toàn bộ kho Experts Qwen4-35B-A3B UD-Q3_K_XL ngoài VRAM và mức chừa an toàn của Strata
QWEN4_EXPERT_ARENA_GIB = 16.14
STRATA_SAFETY_HEADROOM_GIB = 1.50

# Không bao giờ thu hồi working set của engine AI hoặc tiến trình lõi Windows
PROTECTED_PROCESS_NAMES = {
    "strata.exe",
    "system",
    "idle",
    "registry",
    "memcompression",
    "smss.exe",
    "csrss.exe",
    "wininit.exe",
    "services.exe",
    "lsass.exe",
    "dwm.exe",
    "audiodg.exe",
}


class _MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


class _PERFORMANCE_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD),
        ("CommitTotal", ctypes.c_size_t),
        ("CommitLimit", ctypes.c_size_t),
        ("CommitPeak", ctypes.c_size_t),
        ("PhysicalTotal", ctypes.c_size_t),
        ("PhysicalAvailable", ctypes.c_size_t),
        ("SystemCache", ctypes.c_size_t),
        ("KernelTotal", ctypes.c_size_t),
        ("KernelPaged", ctypes.c_size_t),
        ("KernelNonpaged", ctypes.c_size_t),
        ("PageSize", ctypes.c_size_t),
        ("HandleCount", wintypes.DWORD),
        ("ProcessCount", wintypes.DWORD),
        ("ThreadCount", wintypes.DWORD),
    ]


class _PROCESS_MEMORY_COUNTERS_EX(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD),
        ("PageFaultCount", wintypes.DWORD),
        ("PeakWorkingSetSize", ctypes.c_size_t),
        ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t),
        ("PeakPagefileUsage", ctypes.c_size_t),
        ("PrivateUsage", ctypes.c_size_t),
    ]


def load_occt_profile(occt_cfg_path: pathlib.Path | None = None) -> dict[str, Any]:
    """Đọc các ngưỡng cấu hình từ OCCT.config.json đã dời về LocalAI/OCCT."""
    cfg_file = occt_cfg_path or DEFAULT_OCCT_CFG
    profile: dict[str, Any] = {
        "occt_installed": DEFAULT_OCCT_EXE.is_file(),
        "occt_exe": str(DEFAULT_OCCT_EXE),
        "occt_config": str(cfg_file),
        "temp_alert_c": 90,
        "ram_ceiling_percent": 80,
        "poll_interval_sec": 2,
        "motherboard": "System",
    }
    if cfg_file.is_file():
        try:
            raw = json.loads(cfg_file.read_text(encoding="utf-8", errors="replace"))
            profile["temp_alert_c"] = int(raw.get("TemperatureAlertValue") or 90)
            profile["poll_interval_sec"] = int(raw.get("MonitoringUpdateInterval") or 2)
            profile["motherboard"] = str(raw.get("MotherboardName") or "System")
            periods = (raw.get("StabilitySchedule") or {}).get("Periods") or []
            if periods and isinstance(periods[0], dict):
                mem_cfg = periods[0].get("MemoryConfig") or {}
                if mem_cfg.get("MemoryInPercent"):
                    profile["ram_ceiling_percent"] = int(mem_cfg["MemoryInPercent"])
        except Exception:
            pass
    return profile


def get_full_memory_snapshot(occt_profile: dict[str, Any] | None = None) -> dict[str, Any]:
    """Đo chi tiết Physical RAM, File Cache/Standby và Virtual Commit Charge bằng Win32 API."""
    prof = occt_profile or load_occt_profile()
    if os.name != "nt":
        return {"ok": False}

    kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
    psapi = ctypes.windll.psapi  # type: ignore[attr-defined]

    mstat = _MEMORYSTATUSEX()
    mstat.dwLength = ctypes.sizeof(_MEMORYSTATUSEX)
    kernel32.GlobalMemoryStatusEx(ctypes.byref(mstat))

    pinfo = _PERFORMANCE_INFORMATION()
    pinfo.cb = ctypes.sizeof(_PERFORMANCE_INFORMATION)
    has_pinfo = bool(psapi.GetPerformanceInfo(ctypes.byref(pinfo), pinfo.cb))

    total_phys_gb = mstat.ullTotalPhys / (1024**3)
    free_phys_gb = mstat.ullAvailPhys / (1024**3)
    used_phys_gb = max(0.0, total_phys_gb - free_phys_gb)

    commit_limit_gb = mstat.ullTotalPageFile / (1024**3)
    commit_free_gb = mstat.ullAvailPageFile / (1024**3)
    commit_used_gb = max(0.0, commit_limit_gb - commit_free_gb)
    commit_percent = (commit_used_gb * 100.0 / commit_limit_gb) if commit_limit_gb > 0 else 0.0

    cache_gb = 0.0
    kernel_nonpaged_gb = 0.0
    process_count = 0
    if has_pinfo and pinfo.PageSize > 0:
        cache_gb = (pinfo.SystemCache * pinfo.PageSize) / (1024**3)
        kernel_nonpaged_gb = (pinfo.KernelNonpaged * pinfo.PageSize) / (1024**3)
        process_count = int(pinfo.ProcessCount)

    effective_avail_gb = min(free_phys_gb, commit_free_gb)
    pinnable_gb = max(0.0, min(QWEN4_EXPERT_ARENA_GIB, effective_avail_gb - STRATA_SAFETY_HEADROOM_GIB))
    pin_ratio_pct = round((pinnable_gb / QWEN4_EXPERT_ARENA_GIB) * 100.0, 1)

    ceiling = int(prof.get("ram_ceiling_percent", 80))
    health_state = "OPTIMAL"
    if mstat.dwMemoryLoad >= 90 or commit_free_gb < 4.0:
        health_state = "CRITICAL"
    elif mstat.dwMemoryLoad >= ceiling or pinnable_gb < 8.0:
        health_state = "HIGH_LOAD"

    return {
        "ok": True,
        "total_gb": round(total_phys_gb, 2),
        "used_gb": round(used_phys_gb, 2),
        "free_gb": round(free_phys_gb, 2),
        "percent": float(mstat.dwMemoryLoad),
        "system_cache_gb": round(cache_gb, 2),
        "kernel_nonpaged_gb": round(kernel_nonpaged_gb, 2),
        "commit_limit_gb": round(commit_limit_gb, 2),
        "commit_used_gb": round(commit_used_gb, 2),
        "commit_free_gb": round(commit_free_gb, 2),
        "commit_percent": round(commit_percent, 1),
        "pagefile_size_gb": round(max(0.0, commit_limit_gb - total_phys_gb), 2),
        "estimated_expert_pin_gb": round(pinnable_gb, 2),
        "expert_arena_total_gb": QWEN4_EXPERT_ARENA_GIB,
        "expert_pin_percent": pin_ratio_pct,
        "process_count": process_count,
        "health_state": health_state,
        "dimm_spec": "2×16 GB DDR4-3200MHz",
    }


def get_gpu_occt_sensors(temp_alert_c: int = 90) -> dict[str, Any]:
    """Đọc đầy đủ cảm biến GPU kiểu OCCT: VRAM, Load %, Nhiệt độ, Điện năng (W), Xung nhịp Core/Mem (MHz)."""
    try:
        res = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.used,memory.total,utilization.gpu,temperature.gpu,power.draw,power.limit,clocks.current.graphics,clocks.current.memory",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=4,
            creationflags=CREATE_NO_WINDOW,
        )
        if res.returncode == 0 and res.stdout.strip():
            parts = [p.strip() for p in res.stdout.strip().splitlines()[0].split(",")]
            if len(parts) >= 9:
                def _f(s: str, default: float = 0.0) -> float:
                    try:
                        return float(s)
                    except Exception:
                        return default

                used_mib = int(_f(parts[1]))
                total_mib = int(_f(parts[2], 4096.0))
                temp_c = int(_f(parts[4]))
                pwr_w = round(_f(parts[5]), 1)
                pwr_cap = round(_f(parts[6], 60.0), 1)
                clk_core = int(_f(parts[7]))
                clk_mem = int(_f(parts[8]))
                return {
                    "ok": True,
                    "name": parts[0],
                    "used_mib": used_mib,
                    "total_mib": total_mib,
                    "free_mib": max(0, total_mib - used_mib),
                    "gpu_util": int(_f(parts[3])),
                    "temp_c": temp_c,
                    "temp_warning": temp_c >= temp_alert_c,
                    "power_w": pwr_w,
                    "power_limit_w": pwr_cap,
                    "clock_core_mhz": clk_core,
                    "clock_mem_mhz": clk_mem,
                }
    except Exception:
        pass
    return {
        "ok": False,
        "name": "NVIDIA GeForce RTX 3050 Ti Laptop GPU",
        "used_mib": 0,
        "total_mib": 4096,
        "free_mib": 4096,
        "gpu_util": 0,
        "temp_c": 0,
        "temp_warning": False,
        "power_w": 0.0,
        "power_limit_w": 60.0,
        "clock_core_mhz": 0,
        "clock_mem_mhz": 0,
    }


def _iter_win32_processes() -> list[tuple[int, str, int, int]]:
    """Liệt kê nhanh `(pid, exe_name, working_set_bytes, private_commit_bytes)` thuần Win32 API (<15 ms)."""
    if os.name != "nt":
        return []
    kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
    psapi = ctypes.windll.psapi  # type: ignore[attr-defined]

    arr = (wintypes.DWORD * 4096)()
    needed = wintypes.DWORD(0)
    if not psapi.EnumProcesses(ctypes.byref(arr), ctypes.sizeof(arr), ctypes.byref(needed)):
        return []
    count = int(needed.value // ctypes.sizeof(wintypes.DWORD))

    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    PROCESS_VM_READ = 0x0010
    buf = ctypes.create_unicode_buffer(1024)
    pmc = _PROCESS_MEMORY_COUNTERS_EX()
    pmc.cb = ctypes.sizeof(_PROCESS_MEMORY_COUNTERS_EX)

    rows: list[tuple[int, str, int, int]] = []
    for i in range(count):
        pid = int(arr[i])
        if pid <= 4:
            continue
        h = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION | PROCESS_VM_READ, False, pid)
        if not h:
            h = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if not h:
            continue
        try:
            sz = wintypes.DWORD(1024)
            name = f"pid-{pid}"
            if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(sz)):
                name = os.path.basename(buf.value)
            ws = 0
            priv = 0
            if psapi.GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
                ws = int(pmc.WorkingSetSize)
                priv = int(pmc.PrivateUsage)
            if ws > 0 or priv > 0:
                rows.append((pid, name, ws, priv))
        finally:
            kernel32.CloseHandle(h)
    return rows


def get_top_memory_processes(limit: int = 8) -> list[dict[str, Any]]:
    """Gom nhóm các ứng dụng đang chiếm nhiều RAM nhất (ví dụ: gộp nhiều tab Firefox/Edge)."""
    grouped: dict[str, dict[str, Any]] = {}
    for _pid, name, ws, priv in _iter_win32_processes():
        key = name.lower()
        entry = grouped.setdefault(
            key,
            {"name": name, "instances": 0, "ram_mb": 0.0, "commit_mb": 0.0},
        )
        entry["instances"] += 1
        entry["ram_mb"] += ws / (1024**2)
        entry["commit_mb"] += priv / (1024**2)

    ranked = sorted(grouped.values(), key=lambda r: r["ram_mb"], reverse=True)[: max(1, limit)]
    for r in ranked:
        r["ram_mb"] = round(r["ram_mb"], 1)
        r["commit_mb"] = round(r["commit_mb"], 1)
    return ranked


def smart_ram_boost() -> dict[str, Any]:
    """Dọn Working Set các tiến trình nhàn rỗi bằng Win32 `EmptyWorkingSet` (không đóng app, không cần Admin)."""
    if os.name != "nt":
        return {"ok": False, "freed_mb": 0.0}

    before = get_full_memory_snapshot()
    kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
    psapi = ctypes.windll.psapi  # type: ignore[attr-defined]

    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    PROCESS_SET_QUOTA = 0x0100
    my_pid = os.getpid()

    trimmed = 0
    skipped = 0
    for pid, name, ws, _priv in _iter_win32_processes():
        if pid == my_pid or name.lower() in PROTECTED_PROCESS_NAMES or ws < 8 * 1024 * 1024:
            skipped += 1
            continue
        h = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION | PROCESS_SET_QUOTA, False, pid)
        if not h:
            skipped += 1
            continue
        try:
            if psapi.EmptyWorkingSet(h):
                trimmed += 1
            else:
                skipped += 1
        finally:
            kernel32.CloseHandle(h)

    time.sleep(0.35)
    after = get_full_memory_snapshot()
    freed_gb = max(0.0, after["free_gb"] - before["free_gb"])
    freed_mb = round(freed_gb * 1024.0, 1)
    return {
        "ok": True,
        "trimmed_processes": trimmed,
        "skipped_processes": skipped,
        "before_free_gb": before["free_gb"],
        "after_free_gb": after["free_gb"],
        "freed_mb": freed_mb,
        "freed_gb": round(freed_gb, 2),
        "estimated_expert_pin_gb": after["estimated_expert_pin_gb"],
        "expert_pin_percent": after["expert_pin_percent"],
        "snapshot": after,
    }


def launch_occt(occt_exe: pathlib.Path | None = None) -> dict[str, Any]:
    """Mở giao diện OCCT gốc đã dời về LocalAI/OCCT/OCCT.exe."""
    exe = occt_exe or DEFAULT_OCCT_EXE
    if not exe.is_file():
        return {"ok": False, "error": f"Không tìm thấy OCCT tại {exe}"}
    subprocess.Popen([str(exe)], cwd=str(exe.parent))
    return {"ok": True, "exe": str(exe)}


def main() -> int:
    ap = argparse.ArgumentParser(description="Quản lý & Tối ưu RAM chuẩn OCCT cho LocalAI")
    ap.add_argument("action", choices=["report", "boost", "top", "open-occt"], nargs="?", default="report")
    args = ap.parse_args()

    prof = load_occt_profile()
    if args.action == "report":
        out = {
            "occt_profile": prof,
            "memory": get_full_memory_snapshot(prof),
            "gpu": get_gpu_occt_sensors(prof["temp_alert_c"]),
            "top_processes": get_top_memory_processes(10),
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    if args.action == "boost":
        print(json.dumps(smart_ram_boost(), indent=2, ensure_ascii=False))
        return 0
    if args.action == "top":
        print(json.dumps(get_top_memory_processes(15), indent=2, ensure_ascii=False))
        return 0
    if args.action == "open-occt":
        print(json.dumps(launch_occt(pathlib.Path(prof["occt_exe"])), indent=2, ensure_ascii=False))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
