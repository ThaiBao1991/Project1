"""Adaptive 4-Tier System & Browser RAM Governor + Chrome NetworkService Healer (Zero external dependencies).

Prevents Python `MemoryError`, Chrome/Edge `Aw, Snap! Out of Memory`, and OS-suspended
`network.mojom.NetworkService` freezes on 8 GB RAM machines by:
  1. Reading real-time Windows Physical RAM & Commit Charge (`GlobalMemoryStatusEx`) +
     own Working Set (`K32GetProcessMemoryInfo` with 64-bit HANDLE safety).
  2. Gradual 4-Tier Step-Down Pacing (`throttle_level` 0..3: normal -> warm -> tight -> critical)
     based on BOTH Physical RAM and Commit Charge so AskCpl slows down smoothly *before* hitting OOM.
  3. Proactively trimming Python's Working Set (`gc.collect()` + `SetProcessWorkingSetSize(-1, -1, -1)`),
     discarding idle browser tabs (`chrome.tabs.discard`), and shortening AI DOM refresh cycles (4 -> 3 -> 2).
  4. Detecting & thawing OS-suspended Chrome/Edge `network.mojom.NetworkService` utility processes
     via pure Win32 `CreateToolhelp32Snapshot` + `NtQueryInformationThread(ThreadSuspendCount)` +
     `NtResumeProcess` (with safe utility-only restart fallback if permanently wedged at 0 MB).
"""

from __future__ import annotations

import ctypes
import gc
import sys
import time
from typing import Any, Callable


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


class _PROCESS_MEMORY_COUNTERS(ctypes.Structure):
    _fields_ = [
        ("cb", ctypes.c_ulong),
        ("PageFaultCount", ctypes.c_ulong),
        ("PeakWorkingSetSize", ctypes.c_size_t),
        ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t),
        ("PeakPagefileUsage", ctypes.c_size_t),
    ]


class _PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize", ctypes.c_ulong),
        ("cntUsage", ctypes.c_ulong),
        ("th32ProcessID", ctypes.c_ulong),
        ("th32DefaultHeapID", ctypes.c_size_t),
        ("th32ModuleID", ctypes.c_ulong),
        ("cntThreads", ctypes.c_ulong),
        ("th32ParentProcessID", ctypes.c_ulong),
        ("pcPriClassBase", ctypes.c_long),
        ("dwFlags", ctypes.c_ulong),
        ("szExeFile", ctypes.c_wchar * 260),
    ]


class _THREADENTRY32(ctypes.Structure):
    _fields_ = [
        ("dwSize", ctypes.c_ulong),
        ("cntUsage", ctypes.c_ulong),
        ("th32ThreadID", ctypes.c_ulong),
        ("th32OwnerProcessID", ctypes.c_ulong),
        ("tpBasePri", ctypes.c_long),
        ("tpDeltaPri", ctypes.c_long),
        ("dwFlags", ctypes.c_ulong),
    ]


class _UNICODE_STRING(ctypes.Structure):
    _fields_ = [
        ("Length", ctypes.c_ushort),
        ("MaximumLength", ctypes.c_ushort),
        ("Buffer", ctypes.c_wchar_p),
    ]


class _PROCESS_POWER_THROTTLING_STATE(ctypes.Structure):
    _fields_ = [
        ("Version", ctypes.c_ulong),
        ("ControlMask", ctypes.c_ulong),
        ("StateMask", ctypes.c_ulong),
    ]


def get_memory_snapshot() -> dict[str, Any]:
    """Return real-time physical RAM, Windows commit charge, and current Python process memory in MB."""
    if sys.platform != "win32":
        return {
            "supported": False,
            "load_pct": 0,
            "total_phys_mb": 8192.0,
            "avail_phys_mb": 4096.0,
            "total_commit_mb": 16384.0,
            "avail_commit_mb": 8192.0,
            "self_ws_mb": 0.0,
            "self_commit_mb": 0.0,
        }
    try:
        ms = _MEMORYSTATUSEX()
        ms.dwLength = ctypes.sizeof(_MEMORYSTATUSEX)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms))

        self_ws_mb = 0.0
        self_commit_mb = 0.0
        try:
            k32 = ctypes.windll.kernel32
            k32.GetCurrentProcess.argtypes = []
            k32.GetCurrentProcess.restype = ctypes.c_void_p
            pmc = _PROCESS_MEMORY_COUNTERS()
            pmc.cb = ctypes.sizeof(_PROCESS_MEMORY_COUNTERS)
            proc = k32.GetCurrentProcess()
            get_mem_info = getattr(k32, "K32GetProcessMemoryInfo", None) or ctypes.windll.psapi.GetProcessMemoryInfo
            get_mem_info.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PROCESS_MEMORY_COUNTERS), ctypes.c_ulong]
            get_mem_info.restype = ctypes.c_int
            ok = get_mem_info(proc, ctypes.byref(pmc), pmc.cb)
            if ok:
                self_ws_mb = round(pmc.WorkingSetSize / (1024 * 1024), 1)
                self_commit_mb = round(pmc.PagefileUsage / (1024 * 1024), 1)
        except Exception:
            pass

        return {
            "supported": True,
            "load_pct": int(ms.dwMemoryLoad),
            "total_phys_mb": round(ms.ullTotalPhys / (1024 * 1024), 1),
            "avail_phys_mb": round(ms.ullAvailPhys / (1024 * 1024), 1),
            "total_commit_mb": round(ms.ullTotalPageFile / (1024 * 1024), 1),
            "avail_commit_mb": round(ms.ullAvailPageFile / (1024 * 1024), 1),
            "self_ws_mb": self_ws_mb,
            "self_commit_mb": self_commit_mb,
        }
    except Exception:
        return {
            "supported": False,
            "load_pct": 0,
            "total_phys_mb": 8192.0,
            "avail_phys_mb": 4096.0,
            "total_commit_mb": 16384.0,
            "avail_commit_mb": 8192.0,
            "self_ws_mb": 0.0,
            "self_commit_mb": 0.0,
        }


def trim_self_working_set(min_ws_mb: float = 260.0) -> bool:
    """Run Python GC and only trim OS Working Set when above `min_ws_mb` (keeps tcl9tk90.dll resident in RAM)."""
    gc.collect()
    if sys.platform != "win32":
        return False
    try:
        if min_ws_mb > 0:
            snap = get_memory_snapshot()
            if float(snap.get("self_ws_mb", 0.0)) < float(min_ws_mb):
                return False
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.argtypes = []
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        proc = k32.GetCurrentProcess()
        k32.SetProcessWorkingSetSize.argtypes = [ctypes.c_void_p, ctypes.c_ssize_t, ctypes.c_ssize_t]
        k32.SetProcessWorkingSetSize.restype = ctypes.c_int
        return bool(k32.SetProcessWorkingSetSize(proc, -1, -1))
    except Exception:
        return False


# ── Pure Win32 Process Suspension Inspector & Chrome NetworkService Healer ──

def _get_process_cmdline_win32(pid: int) -> str:
    """Read a process command line in <0.5ms via ProcessCommandLineInformation (60) without spawning WMI/PowerShell."""
    if sys.platform != "win32" or pid <= 0:
        return ""
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    ProcessCommandLineInformation = 60
    k32 = ctypes.windll.kernel32
    ntdll = ctypes.windll.ntdll
    k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    ntdll.NtQueryInformationProcess.argtypes = [
        ctypes.c_void_p,
        ctypes.c_ulong,
        ctypes.c_void_p,
        ctypes.c_ulong,
        ctypes.POINTER(ctypes.c_ulong),
    ]
    ntdll.NtQueryInformationProcess.restype = ctypes.c_long

    h_proc = k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, 0, int(pid))
    if not h_proc:
        return ""
    try:
        ret_len = ctypes.c_ulong(0)
        ntdll.NtQueryInformationProcess(h_proc, ProcessCommandLineInformation, None, 0, ctypes.byref(ret_len))
        if ret_len.value == 0 or ret_len.value > 65536:
            return ""
        buf = ctypes.create_string_buffer(ret_len.value)
        status = ntdll.NtQueryInformationProcess(
            h_proc, ProcessCommandLineInformation, buf, ret_len.value, ctypes.byref(ret_len)
        )
        if status != 0:
            return ""
        ustr = _UNICODE_STRING.from_buffer(buf)
        return str(ustr.Buffer or "")
    except Exception:
        return ""
    finally:
        k32.CloseHandle(h_proc)


def get_process_thread_suspension(pid: int) -> tuple[int, int]:
    """Return `(suspended_threads, total_threads)` for `pid` using `NtQueryInformationThread(ThreadSuspendCount=35)`."""
    if sys.platform != "win32" or pid <= 0:
        return (0, 0)
    TH32CS_SNAPTHREAD = 0x00000004
    THREAD_QUERY_LIMITED_INFORMATION = 0x0800
    ThreadSuspendCount = 35

    k32 = ctypes.windll.kernel32
    ntdll = ctypes.windll.ntdll
    k32.CreateToolhelp32Snapshot.argtypes = [ctypes.c_ulong, ctypes.c_ulong]
    k32.CreateToolhelp32Snapshot.restype = ctypes.c_void_p
    k32.Thread32First.argtypes = [ctypes.c_void_p, ctypes.POINTER(_THREADENTRY32)]
    k32.Thread32First.restype = ctypes.c_int
    k32.Thread32Next.argtypes = [ctypes.c_void_p, ctypes.POINTER(_THREADENTRY32)]
    k32.Thread32Next.restype = ctypes.c_int
    k32.OpenThread.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    k32.OpenThread.restype = ctypes.c_void_p
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    ntdll.NtQueryInformationThread.argtypes = [
        ctypes.c_void_p,
        ctypes.c_ulong,
        ctypes.c_void_p,
        ctypes.c_ulong,
        ctypes.POINTER(ctypes.c_ulong),
    ]
    ntdll.NtQueryInformationThread.restype = ctypes.c_long

    invalid = ctypes.c_void_p(-1).value
    snap = k32.CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0)
    if not snap or snap == invalid:
        return (0, 0)
    try:
        te = _THREADENTRY32()
        te.dwSize = ctypes.sizeof(_THREADENTRY32)
        total = 0
        suspended = 0
        ok = k32.Thread32First(snap, ctypes.byref(te))
        while ok:
            if te.th32OwnerProcessID == int(pid):
                total += 1
                ht = k32.OpenThread(THREAD_QUERY_LIMITED_INFORMATION, 0, te.th32ThreadID)
                if ht:
                    try:
                        sc = ctypes.c_ulong(0)
                        st = ntdll.NtQueryInformationThread(ht, ThreadSuspendCount, ctypes.byref(sc), ctypes.sizeof(sc), None)
                        if st == 0 and sc.value > 0:
                            suspended += 1
                    finally:
                        k32.CloseHandle(ht)
            ok = k32.Thread32Next(snap, ctypes.byref(te))
        return (suspended, total)
    finally:
        k32.CloseHandle(snap)


def heal_suspended_process_by_pid(pid: int, *, allow_terminate_fallback: bool = False) -> dict[str, Any]:
    """If 100% of threads in `pid` are OS-suspended, thaw via `NtResumeProcess` (up to 4 nested suspend counts)."""
    if sys.platform != "win32" or pid <= 0:
        return {"inspected": False, "was_frozen": False, "healed": False, "action": "unsupported"}

    susp, total = get_process_thread_suspension(pid)
    if total == 0 or susp < total:
        return {
            "inspected": True,
            "pid": int(pid),
            "suspended_threads": susp,
            "total_threads": total,
            "was_frozen": False,
            "healed": False,
            "action": "healthy",
        }

    PROCESS_SUSPEND_RESUME = 0x0800
    PROCESS_TERMINATE = 0x0001
    k32 = ctypes.windll.kernel32
    ntdll = ctypes.windll.ntdll
    k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.TerminateProcess.argtypes = [ctypes.c_void_p, ctypes.c_uint]
    k32.TerminateProcess.restype = ctypes.c_int
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    ntdll.NtResumeProcess.argtypes = [ctypes.c_void_p]
    ntdll.NtResumeProcess.restype = ctypes.c_long

    h_proc = k32.OpenProcess(PROCESS_SUSPEND_RESUME, 0, int(pid))
    if h_proc:
        try:
            for _ in range(4):
                ntdll.NtResumeProcess(h_proc)
                s_now, t_now = get_process_thread_suspension(pid)
                if t_now > 0 and s_now < t_now:
                    return {
                        "inspected": True,
                        "pid": int(pid),
                        "suspended_threads": s_now,
                        "total_threads": t_now,
                        "was_frozen": True,
                        "healed": True,
                        "action": "resumed",
                    }
        finally:
            k32.CloseHandle(h_proc)

    if allow_terminate_fallback:
        h_kill = k32.OpenProcess(PROCESS_TERMINATE, 0, int(pid))
        if h_kill:
            try:
                if k32.TerminateProcess(h_kill, 1):
                    return {
                        "inspected": True,
                        "pid": int(pid),
                        "suspended_threads": susp,
                        "total_threads": total,
                        "was_frozen": True,
                        "healed": True,
                        "action": "restarted_utility",
                    }
            finally:
                k32.CloseHandle(h_kill)

    return {
        "inspected": True,
        "pid": int(pid),
        "suspended_threads": susp,
        "total_threads": total,
        "was_frozen": True,
        "healed": False,
        "action": "still_frozen",
    }


def check_and_heal_browser_network_service(log_fn: Callable[[str], None] | None = None) -> list[dict[str, Any]]:
    """Scan ONLY `chrome.exe` / `msedge.exe` `--utility-sub-type=network.mojom.NetworkService` and thaw if 100% suspended."""
    if sys.platform != "win32":
        return []
    TH32CS_SNAPPROCESS = 0x00000002
    k32 = ctypes.windll.kernel32
    k32.CreateToolhelp32Snapshot.argtypes = [ctypes.c_ulong, ctypes.c_ulong]
    k32.CreateToolhelp32Snapshot.restype = ctypes.c_void_p
    k32.Process32FirstW.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PROCESSENTRY32W)]
    k32.Process32FirstW.restype = ctypes.c_int
    k32.Process32NextW.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PROCESSENTRY32W)]
    k32.Process32NextW.restype = ctypes.c_int
    k32.CloseHandle.argtypes = [ctypes.c_void_p]

    invalid = ctypes.c_void_p(-1).value
    snap = k32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if not snap or snap == invalid:
        return []

    candidates: list[tuple[int, str]] = []
    try:
        pe = _PROCESSENTRY32W()
        pe.dwSize = ctypes.sizeof(_PROCESSENTRY32W)
        ok = k32.Process32FirstW(snap, ctypes.byref(pe))
        while ok:
            exe = str(pe.szExeFile or "").lower()
            if exe in ("chrome.exe", "msedge.exe"):
                cmd = _get_process_cmdline_win32(pe.th32ProcessID)
                if "network.mojom.networkservice" in cmd.lower():
                    candidates.append((int(pe.th32ProcessID), exe))
            ok = k32.Process32NextW(snap, ctypes.byref(pe))
    finally:
        k32.CloseHandle(snap)

    healed_list: list[dict[str, Any]] = []
    for pid, exe in candidates:
        res = heal_suspended_process_by_pid(pid, allow_terminate_fallback=True)
        res["exe"] = exe
        if res.get("was_frozen"):
            healed_list.append(res)
            if log_fn:
                try:
                    log_fn(
                        f"🧊→🔥 [Tự rã băng mạng {exe}] Phát hiện tiến trình NetworkService (PID {pid}) bị đóng băng "
                        f"100% luồng — đã tự xử lý ({res.get('action')}) mà không tắt trình duyệt!"
                    )
                except Exception:
                    pass
    return healed_list


def _get_process_memory_mb_win32(pid: int) -> tuple[float, float]:
    """Return `(working_set_mb, commit_mb)` for `pid` in <0.2ms via `K32GetProcessMemoryInfo`."""
    if sys.platform != "win32" or pid <= 0:
        return (0.0, 0.0)
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    k32 = ctypes.windll.kernel32
    k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    h_proc = k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, 0, int(pid))
    if not h_proc:
        return (0.0, 0.0)
    try:
        pmc = _PROCESS_MEMORY_COUNTERS()
        pmc.cb = ctypes.sizeof(_PROCESS_MEMORY_COUNTERS)
        get_mem_info = getattr(k32, "K32GetProcessMemoryInfo", None) or ctypes.windll.psapi.GetProcessMemoryInfo
        get_mem_info.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PROCESS_MEMORY_COUNTERS), ctypes.c_ulong]
        get_mem_info.restype = ctypes.c_int
        if get_mem_info(h_proc, ctypes.byref(pmc), pmc.cb):
            return (
                round(pmc.WorkingSetSize / (1024 * 1024), 1),
                round(pmc.PagefileUsage / (1024 * 1024), 1),
            )
        return (0.0, 0.0)
    except Exception:
        return (0.0, 0.0)
    finally:
        k32.CloseHandle(h_proc)


def elevate_process_priority_and_disable_ecoqos(pid: int, target_priority: int = 0x00008000) -> dict[str, Any]:
    """Elevate `pid` out of `IDLE` / `BELOW_NORMAL` to `target_priority` and turn OFF Windows 11 EcoQoS."""
    if sys.platform != "win32" or pid <= 0:
        return {"ok": False, "pid": pid, "was_low": False, "changed": False}
    PROCESS_SET_INFORMATION = 0x0200
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    IDLE_PRIORITY_CLASS = 0x00000040
    BELOW_NORMAL_PRIORITY_CLASS = 0x00004000
    ProcessPowerThrottling = 4
    PROCESS_POWER_THROTTLING_EXECUTION_SPEED = 0x1

    k32 = ctypes.windll.kernel32
    k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.GetPriorityClass.argtypes = [ctypes.c_void_p]
    k32.GetPriorityClass.restype = ctypes.c_ulong
    k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
    k32.SetPriorityClass.restype = ctypes.c_int
    k32.CloseHandle.argtypes = [ctypes.c_void_p]

    h_proc = k32.OpenProcess(PROCESS_SET_INFORMATION | PROCESS_QUERY_LIMITED_INFORMATION, 0, int(pid))
    if not h_proc:
        return {"ok": False, "pid": pid, "was_low": False, "changed": False}
    try:
        prev_pri = int(k32.GetPriorityClass(h_proc) or 0)
        was_low = prev_pri in (IDLE_PRIORITY_CLASS, BELOW_NORMAL_PRIORITY_CLASS)
        changed = False
        if prev_pri != int(target_priority):
            if k32.SetPriorityClass(h_proc, int(target_priority)):
                changed = True

        eco_cleared = False
        set_proc_info = getattr(k32, "SetProcessInformation", None)
        if set_proc_info is not None:
            try:
                set_proc_info.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_ulong]
                set_proc_info.restype = ctypes.c_int
                pstate = _PROCESS_POWER_THROTTLING_STATE(
                    Version=1,
                    ControlMask=PROCESS_POWER_THROTTLING_EXECUTION_SPEED,
                    StateMask=0,  # 0 = explicitly disable EcoQoS / Efficiency Mode!
                )
                eco_cleared = bool(
                    set_proc_info(h_proc, ProcessPowerThrottling, ctypes.byref(pstate), ctypes.sizeof(pstate))
                )
            except Exception:
                pass

        new_pri = int(k32.GetPriorityClass(h_proc) or prev_pri)
        return {
            "ok": True,
            "pid": int(pid),
            "prev_priority": prev_pri,
            "new_priority": new_pri,
            "was_low": was_low,
            "changed": changed,
            "ecoqos_disabled": eco_cleared,
        }
    finally:
        k32.CloseHandle(h_proc)


def boost_browser_priority_and_disable_ecoqos(
    target_exe: str = "auto",
    *,
    top_renderers: int = 2,
    renderer_reload_threshold_mb: float = 1350.0,
    renderer_commit_reload_mb: float = 3600.0,
    renderer_commit_emergency_mb: float = 4600.0,
    total_browser_commit_reload_mb: float = 5400.0,
) -> dict[str, Any]:
    """Un-throttle active Chrome/Edge/Brave AI processes (Idle -> AboveNormal + EcoQoS OFF) and guard WS + Commit Charge."""
    if sys.platform != "win32":
        return {
            "supported": False,
            "boosted_pids": [],
            "demoted_before_count": 0,
            "max_renderer_pid": 0,
            "max_commit_renderer_pid": 0,
            "max_renderer_ws_mb": 0.0,
            "max_renderer_commit_mb": 0.0,
            "total_browser_ws_mb": 0.0,
            "total_browser_commit_mb": 0.0,
            "needs_renderer_reload": False,
            "emergency_renderer_reload": False,
            "reload_reason": "",
        }

    norm_target = str(target_exe or "auto").strip().lower()
    if norm_target in ("", "auto"):
        allowed_exes = {"chrome.exe", "msedge.exe", "brave.exe"}
    else:
        if not norm_target.endswith(".exe"):
            norm_target += ".exe"
        allowed_exes = {norm_target}

    TH32CS_SNAPPROCESS = 0x00000002
    ABOVE_NORMAL_PRIORITY_CLASS = 0x00008000
    NORMAL_PRIORITY_CLASS = 0x00000020

    k32 = ctypes.windll.kernel32
    k32.CreateToolhelp32Snapshot.argtypes = [ctypes.c_ulong, ctypes.c_ulong]
    k32.CreateToolhelp32Snapshot.restype = ctypes.c_void_p
    k32.Process32FirstW.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PROCESSENTRY32W)]
    k32.Process32FirstW.restype = ctypes.c_int
    k32.Process32NextW.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PROCESSENTRY32W)]
    k32.Process32NextW.restype = ctypes.c_int
    k32.CloseHandle.argtypes = [ctypes.c_void_p]

    invalid = ctypes.c_void_p(-1).value
    snap = k32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if not snap or snap == invalid:
        return {
            "supported": True,
            "boosted_pids": [],
            "demoted_before_count": 0,
            "max_renderer_pid": 0,
            "max_commit_renderer_pid": 0,
            "max_renderer_ws_mb": 0.0,
            "max_renderer_commit_mb": 0.0,
            "total_browser_ws_mb": 0.0,
            "total_browser_commit_mb": 0.0,
            "needs_renderer_reload": False,
            "emergency_renderer_reload": False,
            "reload_reason": "",
        }

    infra_pids: list[tuple[int, int]] = []  # (pid, target_priority)
    renderer_candidates: list[tuple[float, float, int]] = []  # (commit_mb, ws_mb, pid)
    total_browser_ws_mb = 0.0
    total_browser_commit_mb = 0.0

    try:
        pe = _PROCESSENTRY32W()
        pe.dwSize = ctypes.sizeof(_PROCESSENTRY32W)
        ok = k32.Process32FirstW(snap, ctypes.byref(pe))
        while ok:
            exe = str(pe.szExeFile or "").lower()
            if exe in allowed_exes:
                pid = int(pe.th32ProcessID)
                ws_mb, commit_mb = _get_process_memory_mb_win32(pid)
                total_browser_ws_mb += ws_mb
                total_browser_commit_mb += commit_mb
                cmd = _get_process_cmdline_win32(pid).lower()
                if cmd:
                    if "--type=" not in cmd:
                        infra_pids.append((pid, ABOVE_NORMAL_PRIORITY_CLASS))
                    elif (
                        "network.mojom.networkservice" in cmd
                        or "--extension-process" in cmd
                        or "storage.mojom.storageservice" in cmd
                    ):
                        infra_pids.append((pid, ABOVE_NORMAL_PRIORITY_CLASS))
                    elif "--type=gpu-process" in cmd:
                        infra_pids.append((pid, NORMAL_PRIORITY_CLASS))
                    elif "--type=renderer" in cmd and "--ntp-process" not in cmd:
                        if commit_mb >= 25.0 or ws_mb >= 15.0:
                            renderer_candidates.append((commit_mb, ws_mb, pid))
            ok = k32.Process32NextW(snap, ctypes.byref(pe))
    finally:
        k32.CloseHandle(snap)

    # Measure BOTH highest physical WS renderer AND highest virtual Commit (`PagefileUsage`) renderer independently!
    # On 8 GB RAM Windows, a leaked Gemini renderer can be swapped out to `WS = 78 MB` while holding `12.7 GB` Commit!
    by_ws = sorted(renderer_candidates, key=lambda t: (t[1], t[0]), reverse=True)
    by_commit = sorted(renderer_candidates, key=lambda t: (t[0], t[1]), reverse=True)
    max_ren_ws = by_ws[0][1] if by_ws else 0.0
    max_ws_pid = by_ws[0][2] if by_ws else 0
    max_ren_commit = by_commit[0][0] if by_commit else 0.0
    max_commit_pid = by_commit[0][2] if by_commit else 0
    max_ren_pid = max_commit_pid if max_ren_commit >= 2400.0 else max_ws_pid

    boosted_pids: list[int] = []
    demoted_before = 0
    for pid, pri in infra_pids:
        r = elevate_process_priority_and_disable_ecoqos(pid, pri)
        if r.get("ok"):
            if r.get("was_low"):
                demoted_before += 1
            if r.get("changed") or r.get("was_low"):
                boosted_pids.append(pid)

    # Boost both top-WS and top-Commit renderers so a swapped-out active AI tab never stays at Idle priority
    top_r_pids: list[int] = []
    for _c, _w, r_pid in by_ws[: max(1, int(top_renderers))] + by_commit[: max(1, int(top_renderers))]:
        if r_pid not in top_r_pids:
            top_r_pids.append(r_pid)
    for r_pid in top_r_pids[: max(2, int(top_renderers) + 1)]:
        r = elevate_process_priority_and_disable_ecoqos(r_pid, ABOVE_NORMAL_PRIORITY_CLASS)
        if r.get("ok"):
            if r.get("was_low"):
                demoted_before += 1
            if r.get("changed") or r.get("was_low"):
                boosted_pids.append(r_pid)

    sys_snap = get_memory_snapshot()
    avail_phys_mb = float(sys_snap.get("avail_phys_mb", 4096.0))
    avail_commit_mb = float(sys_snap.get("avail_commit_mb", 8192.0))

    # Hard Commit Charge & Physical WS guard (prevents 12.7-14.5 GB renderer leaks -> Event ID 2004 OOM):
    # Baseline fresh Gemini renderer Commit is ~1.7-2.2 GB (V8 + Wasm cage), so 3,600 MB gives ~1.5 GB headroom above fresh load.
    reload_reason = ""
    emergency_reload = False
    if max_ren_commit >= float(renderer_commit_emergency_mb) or (avail_commit_mb < 2400.0 and max_ren_commit >= 2200.0):
        emergency_reload = True
        reload_reason = f"renderer_commit_emergency({max_ren_commit:.0f}MB)"
    elif max_ren_commit >= float(renderer_commit_reload_mb):
        reload_reason = f"renderer_commit_ceiling({max_ren_commit:.0f}MB)"
    elif total_browser_commit_mb >= float(total_browser_commit_reload_mb) and max_ren_commit >= 2400.0:
        reload_reason = f"browser_total_commit({total_browser_commit_mb:.0f}MB)"
    elif avail_commit_mb < 3500.0 and max_ren_commit >= 2500.0:
        reload_reason = f"low_system_commit({avail_commit_mb:.0f}MB_free)"
    elif max_ren_ws >= float(renderer_reload_threshold_mb) and avail_phys_mb < 550.0:
        reload_reason = f"physical_ws_pressure({max_ren_ws:.0f}MB)"

    needs_reload = bool(reload_reason)

    return {
        "supported": True,
        "target_exe": norm_target,
        "boosted_pids": boosted_pids,
        "demoted_before_count": demoted_before,
        "max_renderer_pid": max_ren_pid,
        "max_commit_renderer_pid": max_commit_pid,
        "max_renderer_ws_mb": max_ren_ws,
        "max_renderer_commit_mb": max_ren_commit,
        "total_browser_ws_mb": round(total_browser_ws_mb, 1),
        "total_browser_commit_mb": round(total_browser_commit_mb, 1),
        "avail_phys_mb": avail_phys_mb,
        "avail_commit_mb": avail_commit_mb,
        "needs_renderer_reload": needs_reload,
        "emergency_renderer_reload": emergency_reload,
        "reload_reason": reload_reason,
    }


# ── 4-Tier Gradual Step-Down SystemMemoryGovernor ───────────────────────────

class SystemMemoryGovernor:
    """Maintains a safe RAM & Commit cushion with 4-tier gradual step-down pacing (0..3)."""

    def __init__(
        self,
        *,
        min_free_mb: float = 520.0,
        ai_tab_headroom_mb: float = 260.0,
        warm_free_mb: float = 1100.0,
        min_commit_mb: float = 900.0,
        tight_commit_mb: float = 1600.0,
        warm_commit_mb: float = 3000.0,
        snapshot_fn: Callable[[], dict[str, Any]] = get_memory_snapshot,
    ) -> None:
        self.min_free_mb = max(250.0, float(min_free_mb))
        self.ai_tab_headroom_mb = max(120.0, float(ai_tab_headroom_mb))
        self.tight_free_mb = self.min_free_mb + self.ai_tab_headroom_mb  # default 780 MB
        self.warm_free_mb = max(self.tight_free_mb + 200.0, float(warm_free_mb))  # default 1100 MB
        self.min_commit_mb = max(400.0, float(min_commit_mb))  # default 900 MB
        self.tight_commit_mb = max(self.min_commit_mb + 400.0, float(tight_commit_mb))  # default 1600 MB
        self.warm_commit_mb = max(self.tight_commit_mb + 600.0, float(warm_commit_mb))  # default 3000 MB
        self._snapshot_fn = snapshot_fn

    def classify(self, snap: dict[str, Any] | None = None) -> dict[str, Any]:
        s = snap if snap is not None else self._snapshot_fn()
        avail_phys = float(s.get("avail_phys_mb", 4096.0))
        avail_commit = float(s.get("avail_commit_mb", 8192.0))

        critical_commit = avail_commit < self.min_commit_mb
        critical_phys = avail_phys < self.min_free_mb

        if critical_commit or critical_phys:
            level = "critical"
            throttle_level = 3
            cooldown_sec = 15.0
        elif avail_phys < self.tight_free_mb or avail_commit < self.tight_commit_mb:
            level = "tight"
            throttle_level = 2
            cooldown_sec = 10.0
        elif avail_phys < self.warm_free_mb or avail_commit < self.warm_commit_mb:
            level = "warm"
            throttle_level = 1
            cooldown_sec = 4.5
        else:
            level = "normal"
            throttle_level = 0
            cooldown_sec = 1.5

        low_memory = throttle_level >= 2
        return {
            **s,
            "level": level,
            "throttle_level": throttle_level,
            "recommended_cooldown_sec": cooldown_sec,
            "low_memory": low_memory,
            "critical_phys": critical_phys,
            "critical_commit": critical_commit,
        }

    def ensure_headroom(
        self,
        *,
        bridge: Any = None,
        stop_check: Callable[[], bool] | None = None,
        log_fn: Callable[[str], None] | None = None,
        max_phys_wait_sec: float = 45.0,
        max_commit_wait_sec: float = 240.0,
        poll_sec: float = 5.0,
    ) -> dict[str, Any]:
        """Gradually adjust throttle_level (0..3) and ensure safe headroom before dispatching the next job."""
        info = self.classify()
        if info["throttle_level"] == 0:
            if bridge is not None and hasattr(bridge, "set_memory_pressure"):
                bridge.set_memory_pressure(low_memory=False, discard_idle_tabs=False, throttle_level=0)
            return info

        # Tier 1..3: proactively trim Python working set so our footprint stays minimal
        trim_self_working_set()
        info = self.classify()

        should_discard = bool(
            info["throttle_level"] >= 3
            or info["avail_phys_mb"] < (self.min_free_mb + 120.0)
            or info["avail_commit_mb"] < (self.min_commit_mb + 350.0)
        )
        if bridge is not None and hasattr(bridge, "set_memory_pressure"):
            bridge.set_memory_pressure(
                low_memory=bool(info["throttle_level"] >= 2),
                discard_idle_tabs=should_discard,
                throttle_level=int(info["throttle_level"]),
            )

        if info["level"] != "critical":
            return info

        # Tier 3 (Critical): actively hold and reclaim memory until safe cushion returns
        t0 = time.time()
        last_log = 0.0
        while True:
            if stop_check and stop_check():
                return self.classify()

            elapsed = time.time() - t0
            info = self.classify()
            if bridge is not None and hasattr(bridge, "set_memory_pressure"):
                bridge.set_memory_pressure(
                    low_memory=bool(info["throttle_level"] >= 2),
                    discard_idle_tabs=bool(info["throttle_level"] >= 3),
                    throttle_level=int(info["throttle_level"]),
                )

            if info["level"] != "critical":
                if log_fn and last_log > 0:
                    try:
                        log_fn(
                            f"🟢 [Bảo vệ RAM] Đệm bộ nhớ đã hồi phục an toàn "
                            f"(RAM trống: {info['avail_phys_mb']:.0f} MB · Commit trống: {info['avail_commit_mb']:.0f} MB) — tiếp tục chạy êm!"
                        )
                    except Exception:
                        pass
                return info

            if not info["critical_commit"] and info["avail_commit_mb"] >= 1400.0 and elapsed >= max_phys_wait_sec:
                return info
            if elapsed >= max_commit_wait_sec:
                return info

            now = time.time()
            if log_fn and (now - last_log) >= 15.0:
                last_log = now
                try:
                    log_fn(
                        f"🛡️ [Bảo vệ RAM >= {self.min_free_mb:.0f}MB] Bộ nhớ trống đang thấp "
                        f"(RAM vật lý: {info['avail_phys_mb']:.0f} MB · Commit: {info['avail_commit_mb']:.0f} MB) — "
                        f"đã thu gọn RAM Python & báo Chrome ngủ đông tab phụ, chờ hồi bộ nhớ..."
                    )
                except Exception:
                    pass

            trim_self_working_set()
            time.sleep(max(0.2, float(poll_sec)))
