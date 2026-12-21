"""Selenium Chrome debug bridge for pre-authenticated Google Flow and Gemini Web."""

from __future__ import annotations

import base64
import os
import shutil
import socket
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from pathlib import Path
from typing import Any

from making_movie.models import DEFAULT_DATA_ROOT

try:
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
except Exception:  # pragma: no cover - defensive fallback if selenium unavailable
    webdriver = None  # type: ignore[assignment]
    Service = None  # type: ignore[assignment]
    By = None  # type: ignore[assignment]
    Keys = None  # type: ignore[assignment]

GOOGLE_FLOW_URL = "https://labs.google/fx/tools/flow"
GEMINI_WEB_URL = "https://gemini.google.com"

_MEDIA_DOWNLOAD_EXTS = (".mp4", ".mov", ".webm", ".png", ".jpg", ".jpeg", ".webp")
_INCOMPLETE_DOWNLOAD_EXTS = (".crdownload", ".tmp", ".part")

_CREDIT_EXHAUSTED_MARKERS = (
    "out of credits",
    "no credits left",
    "insufficient credits",
    "0 credits",
    "credit limit",
    "credits exhausted",
    "quota exceeded",
    "reached your limit",
    "generation limit",
    "daily limit reached",
    "hết tín dụng",
    "hết lượt",
)

_LOGIN_GATE_MARKERS = (
    "sign in to continue",
    "sign in with google",
    "you need to sign in",
    "choose an account",
)


def find_chrome_executable() -> Path | None:
    """Locate Google Chrome executable on Windows/PATH, or return None."""
    candidates: list[Path] = []
    for env_key in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(env_key, "").strip()
        if base:
            candidates.append(Path(base) / "Google" / "Chrome" / "Application" / "chrome.exe")

    candidates.extend(
        [
            Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
            Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        ]
    )

    for exe_name in ("chrome", "chrome.exe", "google-chrome"):
        found = shutil.which(exe_name)
        if found:
            candidates.append(Path(found))

    seen: set[str] = set()
    for path in candidates:
        key = str(path).lower()
        if key in seen:
            continue
        seen.add(key)
        try:
            if path.is_file():
                return path
        except OSError:
            continue
    return None


def is_chrome_debug_port_open(
    port: int = 9222,
    host: str = "127.0.0.1",
    timeout: float = 0.8,
) -> bool:
    """Fast non-hanging TCP check for Chrome remote debugging port."""
    try:
        port_num = int(port)
    except (TypeError, ValueError):
        return False
    if port_num < 1 or port_num > 65535:
        return False
    try:
        with socket.create_connection((host, port_num), timeout=max(0.1, float(timeout))):
            return True
    except (OSError, ValueError):
        return False


def launch_chrome_debug(
    url: str = GOOGLE_FLOW_URL,
    *,
    port: int = 9222,
    user_data_dir: str | Path | None = None,
) -> subprocess.Popen[bytes] | None:
    """Launch Chrome with persistent user profile and remote debugging enabled."""
    chrome_exe = find_chrome_executable()
    if chrome_exe is None:
        return None
    try:
        port_num = int(port)
        if port_num < 1 or port_num > 65535:
            port_num = 9222
    except (TypeError, ValueError):
        port_num = 9222

    if user_data_dir is not None and str(user_data_dir).strip():
        profile_dir = Path(user_data_dir)
    else:
        profile_dir = Path(DEFAULT_DATA_ROOT) / "_chrome_flow_profile"

    try:
        profile_dir.mkdir(parents=True, exist_ok=True)
        cmd = [
            str(chrome_exe),
            f"--remote-debugging-port={port_num}",
            f"--user-data-dir={str(profile_dir)}",
            "--no-first-run",
            "--no-default-browser-check",
            str(url or GOOGLE_FLOW_URL),
        ]
        kwargs: dict[str, Any] = {
            "stdout": subprocess.DEVNULL,
            "stderr": subprocess.DEVNULL,
        }
        if os.name == "nt":
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        return subprocess.Popen(cmd, **kwargs)
    except Exception:
        return None


def _find_cached_chromedriver() -> Path | None:
    which_driver = shutil.which("chromedriver") or shutil.which("chromedriver.exe")
    if which_driver:
        p = Path(which_driver)
        if p.is_file():
            return p
    cache_dir = Path.home() / ".cache" / "selenium" / "chromedriver"
    if not cache_dir.is_dir():
        return None
    try:
        matches = sorted(
            (p for p in cache_dir.rglob("chromedriver*") if p.is_file() and p.suffix in ("", ".exe")),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        return matches[0] if matches else None
    except OSError:
        return None


def _is_mock_object(obj: Any) -> bool:
    mod = getattr(type(obj), "__module__", "")
    return "unittest.mock" in mod


def _attach_chrome_driver(port: int, attach_timeout_sec: float = 15.0) -> Any | None:
    """Attach Selenium to an existing Chrome debug port without ever calling quit()."""
    if webdriver is None:
        return None

    options = webdriver.ChromeOptions()
    options.add_experimental_option("debuggerAddress", f"127.0.0.1:{int(port)}")

    chrome_cls = webdriver.Chrome
    if _is_mock_object(chrome_cls):
        driver = chrome_cls(options=options)
    else:
        service = None
        local_driver = _find_cached_chromedriver()
        if local_driver is not None and Service is not None:
            service = Service(executable_path=str(local_driver))

        def _create() -> Any:
            if service is not None:
                return chrome_cls(options=options, service=service)
            return chrome_cls(options=options)

        pool = ThreadPoolExecutor(max_workers=1)
        future = pool.submit(_create)
        try:
            driver = future.result(timeout=max(2.0, float(attach_timeout_sec)))
        except (FuturesTimeoutError, Exception):
            pool.shutdown(wait=False, cancel_futures=True)
            return None
        pool.shutdown(wait=False)

    try:
        driver.set_page_load_timeout(20.0)
        driver.set_script_timeout(20.0)
    except Exception:
        pass
    return driver


def _configure_cdp_download(driver: Any, download_dir: Path) -> None:
    download_dir.mkdir(parents=True, exist_ok=True)
    resolved = str(download_dir.resolve())
    try:
        driver.execute_cdp_cmd(
            "Browser.setDownloadBehavior",
            {"behavior": "allow", "downloadPath": resolved},
        )
    except Exception:
        try:
            driver.execute_cdp_cmd(
                "Page.setDownloadBehavior",
                {"behavior": "allow", "downloadPath": resolved},
            )
        except Exception:
            pass


def _is_login_or_credit_blocked(driver: Any) -> bool:
    try:
        current_url = str(getattr(driver, "current_url", "") or "").lower()
        if (
            "accounts.google.com" in current_url
            or "/servicelogin" in current_url
            or "/signin" in current_url
        ):
            return True
    except Exception:
        return True

    try:
        body_text = str(
            driver.execute_script(
                "return document.body ? (document.body.innerText || '') : '';"
            )
            or ""
        ).lower()
    except Exception:
        body_text = ""

    if any(marker in body_text for marker in _CREDIT_EXHAUSTED_MARKERS):
        return True

    if any(marker in body_text for marker in _LOGIN_GATE_MARKERS):
        # Only treat as blocked if no prompt textbox is present
        if not _find_prompt_element(driver):
            return True
    return False


def _find_prompt_element(driver: Any) -> Any | None:
    if By is None:
        return None
    selectors = (
        "textarea",
        "[contenteditable='true'][role='textbox']",
        "div[contenteditable='true']",
        "[role='textbox']",
        "input[type='text']",
    )
    for css in selectors:
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, css)
        except Exception:
            continue
        for elem in elements:
            try:
                if hasattr(elem, "is_displayed") and not elem.is_displayed():
                    continue
                return elem
            except Exception:
                return elem
    return None


def _upload_ingredients(driver: Any, paths: list[Path | str] | None) -> None:
    if not paths or By is None:
        return
    valid_files = [str(Path(p).resolve()) for p in paths if Path(p).is_file()]
    if not valid_files:
        return
    try:
        file_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
    except Exception:
        return
    if not file_inputs:
        return
    target_input = file_inputs[0]
    try:
        multiple = target_input.get_attribute("multiple")
        if multiple and len(valid_files) > 1:
            target_input.send_keys("\n".join(valid_files))
        else:
            for file_path in valid_files:
                target_input.send_keys(file_path)
    except Exception:
        pass


def _enter_prompt_and_submit(driver: Any, prompt: str) -> bool:
    elem = _find_prompt_element(driver)
    if elem is None:
        return False
    try:
        elem.click()
    except Exception:
        pass
    try:
        elem.clear()
    except Exception:
        pass
    try:
        elem.send_keys(prompt)
    except Exception:
        try:
            driver.execute_script(
                "arguments[0].focus();"
                "if ('value' in arguments[0]) { arguments[0].value = arguments[1]; }"
                "else { arguments[0].innerText = arguments[1]; }"
                "arguments[0].dispatchEvent(new Event('input', {bubbles: true}));",
                elem,
                prompt,
            )
        except Exception:
            return False

    if By is not None:
        try:
            buttons = driver.find_elements(By.TAG_NAME, "button")
            for btn in buttons:
                try:
                    if hasattr(btn, "is_displayed") and not btn.is_displayed():
                        continue
                    if hasattr(btn, "is_enabled") and not btn.is_enabled():
                        continue
                    label = " ".join(
                        filter(
                            None,
                            [
                                str(btn.text or ""),
                                str(btn.get_attribute("aria-label") or ""),
                                str(btn.get_attribute("title") or ""),
                            ],
                        )
                    ).lower()
                    if any(
                        kw in label
                        for kw in ("generate", "create", "submit", "send", "tạo", "gửi")
                    ):
                        btn.click()
                        return True
                except Exception:
                    continue
        except Exception:
            pass

    if Keys is not None:
        try:
            elem.send_keys(Keys.RETURN)
            return True
        except Exception:
            pass
    return True


def _snapshot_dir_files(folder: Path) -> dict[Path, tuple[int, int]]:
    snap: dict[Path, tuple[int, int]] = {}
    if not folder.is_dir():
        return snap
    for entry in folder.iterdir():
        try:
            if entry.is_file():
                st = entry.stat()
                snap[entry] = (st.st_mtime_ns, st.st_size)
        except OSError:
            continue
    return snap


def _atomic_write_bytes(target: Path, payload: bytes) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(target.parent),
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, target)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise
    return target


def _atomic_move_file(src: Path, dst: Path) -> Path:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.resolve() == dst.resolve():
        return dst
    tmp_dst = dst.with_name(f".{dst.name}.{os.getpid()}.tmp")
    shutil.copyfile(src, tmp_dst)
    os.replace(tmp_dst, dst)
    try:
        src.unlink()
    except OSError:
        pass
    return dst


def _find_new_download(
    folder: Path,
    before: dict[Path, tuple[int, int]],
    *,
    prefer_video: bool,
) -> Path | None:
    if not folder.is_dir():
        return None
    # Wait if any active partial download exists
    for entry in folder.iterdir():
        if entry.suffix.lower() in _INCOMPLETE_DOWNLOAD_EXTS:
            return None

    candidates: list[Path] = []
    for entry in folder.iterdir():
        if not entry.is_file():
            continue
        if entry.suffix.lower() not in _MEDIA_DOWNLOAD_EXTS:
            continue
        try:
            st = entry.stat()
        except OSError:
            continue
        if st.st_size <= 0:
            continue
        prev = before.get(entry)
        if prev is None or prev != (st.st_mtime_ns, st.st_size):
            candidates.append(entry)

    if not candidates:
        return None

    def _rank(p: Path) -> tuple[int, int]:
        is_vid = p.suffix.lower() in (".mp4", ".mov", ".webm")
        pref_score = 0 if (is_vid == prefer_video) else 1
        try:
            mtime = -int(p.stat().st_mtime_ns)
        except OSError:
            mtime = 0
        return (pref_score, mtime)

    candidates.sort(key=_rank)
    chosen = candidates[0]
    try:
        size_a = chosen.stat().st_size
        time.sleep(0.2)
        size_b = chosen.stat().st_size
        if size_a != size_b or size_b <= 0:
            return None
    except OSError:
        return None
    return chosen


def _collect_dom_media_urls(driver: Any, *, prefer_video: bool) -> list[str]:
    script = """
    const preferVideo = Boolean(arguments[0]);
    const urls = [];
    if (preferVideo) {
        for (const v of document.querySelectorAll('video')) {
            if (v.currentSrc) urls.push(v.currentSrc);
            if (v.src) urls.push(v.src);
            for (const s of v.querySelectorAll('source')) {
                if (s.src) urls.push(s.src);
            }
        }
    }
    for (const img of document.querySelectorAll('img')) {
        const w = img.naturalWidth || img.width || 0;
        const h = img.naturalHeight || img.height || 0;
        if ((w >= 256 && h >= 256) || (img.src && img.src.startsWith('blob:'))) {
            if (img.currentSrc) urls.push(img.currentSrc);
            if (img.src) urls.push(img.src);
        }
    }
    if (!preferVideo) {
        for (const v of document.querySelectorAll('video')) {
            if (v.currentSrc) urls.push(v.currentSrc);
            if (v.src) urls.push(v.src);
        }
    }
    return Array.from(new Set(urls.filter(Boolean)));
    """
    try:
        res = driver.execute_script(script, prefer_video)
        if isinstance(res, list):
            return [str(u) for u in res if u]
    except Exception:
        pass
    return []


def _fetch_media_bytes_from_browser(driver: Any, url: str) -> bytes | None:
    if url.startswith("data:"):
        try:
            _, b64 = url.split(",", 1)
            return base64.b64decode(b64)
        except Exception:
            return None

    async_script = """
    const url = arguments[0];
    const done = arguments[arguments.length - 1];
    fetch(url)
      .then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.arrayBuffer(); })
      .then(buf => {
          const bytes = new Uint8Array(buf);
          let binary = '';
          const chunk = 0x8000;
          for (let i = 0; i < bytes.length; i += chunk) {
              binary += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
          }
          done(btoa(binary));
      })
      .catch(() => done(null));
    """
    try:
        b64_payload = driver.execute_async_script(async_script, url)
        if isinstance(b64_payload, str) and b64_payload:
            raw = base64.b64decode(b64_payload)
            return raw if raw else None
    except Exception:
        return None
    return None


def _run_browser_generation_job(
    *,
    prompt: str,
    out_path: Path | str,
    upload_paths: list[Path | str] | None,
    port: int,
    target_url: str,
    timeout_sec: float,
    prefer_video: bool,
) -> Path | None:
    if not is_chrome_debug_port_open(port):
        return None

    out_target = Path(out_path)
    out_target.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + max(2.0, float(timeout_sec))

    driver = _attach_chrome_driver(port, attach_timeout_sec=min(15.0, max(3.0, timeout_sec * 0.25)))
    if driver is None:
        return None

    try:
        _configure_cdp_download(driver, out_target.resolve().parent)

        current_url = str(getattr(driver, "current_url", "") or "")
        target_host = target_url.split("/")[2] if "://" in target_url else target_url
        if target_host not in current_url:
            driver.get(target_url)

        # Wait briefly for workspace DOM or login gate
        wait_dom_until = min(deadline, time.monotonic() + 8.0)
        while time.monotonic() < wait_dom_until:
            if _is_login_or_credit_blocked(driver):
                return None
            if _find_prompt_element(driver) is not None:
                break
            time.sleep(0.35)

        if _is_login_or_credit_blocked(driver):
            return None

        before_files = _snapshot_dir_files(out_target.resolve().parent)
        before_urls = set(_collect_dom_media_urls(driver, prefer_video=prefer_video))

        _upload_ingredients(driver, upload_paths)
        if not _enter_prompt_and_submit(driver, prompt):
            return None

        while time.monotonic() < deadline:
            if _is_login_or_credit_blocked(driver):
                return None

            downloaded = _find_new_download(
                out_target.resolve().parent,
                before_files,
                prefer_video=prefer_video,
            )
            if downloaded is not None:
                return _atomic_move_file(downloaded, out_target)

            current_urls = _collect_dom_media_urls(driver, prefer_video=prefer_video)
            new_urls = [u for u in current_urls if u not in before_urls]
            for url in new_urls:
                payload = _fetch_media_bytes_from_browser(driver, url)
                if payload:
                    _atomic_write_bytes(out_target, payload)
                    if out_target.is_file() and out_target.stat().st_size > 0:
                        return out_target

            time.sleep(1.0)
        return None
    except Exception:
        return None
    finally:
        # NEVER call driver.quit() on attached user Chrome; only drop Python ref.
        driver = None


def submit_flow_job(
    prompt: str,
    out_path: Path | str,
    *,
    ingredient_paths: list[Path | str] | None = None,
    port: int = 9222,
    target_url: str = GOOGLE_FLOW_URL,
    timeout_sec: float = 90.0,
    prefer_video: bool = True,
) -> Path | None:
    """Submit a Google Flow Veo/image job to user's attached Chrome session."""
    try:
        return _run_browser_generation_job(
            prompt=prompt,
            out_path=out_path,
            upload_paths=ingredient_paths,
            port=port,
            target_url=target_url,
            timeout_sec=timeout_sec,
            prefer_video=prefer_video,
        )
    except Exception:
        return None


def submit_gemini_web_job(
    prompt: str,
    out_path: Path | str,
    *,
    reference_image: Path | str | None = None,
    port: int = 9222,
    timeout_sec: float = 75.0,
) -> Path | None:
    """Submit a Gemini Web Nano Banana / image job to user's attached Chrome session."""
    try:
        uploads = [reference_image] if reference_image is not None else None
        return _run_browser_generation_job(
            prompt=prompt,
            out_path=out_path,
            upload_paths=uploads,
            port=port,
            target_url=GEMINI_WEB_URL,
            timeout_sec=timeout_sec,
            prefer_video=False,
        )
    except Exception:
        return None


__all__ = [
    "GEMINI_WEB_URL",
    "GOOGLE_FLOW_URL",
    "find_chrome_executable",
    "is_chrome_debug_port_open",
    "launch_chrome_debug",
    "submit_flow_job",
    "submit_gemini_web_job",
]
