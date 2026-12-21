"""Trusted Chrome DevTools Protocol (CDP) driver for Microsoft Edge Google Flow slots (127.0.0.1:9331+).

Provides hardware-trusted mouse/keyboard dispatch (`isTrusted: true`), OS-dialog-free
character portrait attachment (`DOM.setFileInputFiles`), automatic `div[role="radio"].option-row`
credit confirmation (`Luôn phê duyệt trong dự án`), and lossless `flow-content.google/video/`
harvesting directly into `FlowStudioBridge`.
"""

from __future__ import annotations

import base64
import json
import os
import re
import socket
import struct
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from making_movie import flow_browser_launcher, flow_studio_bridge
from making_movie.models import DEFAULT_DATA_ROOT


def cdp_call(ws_url: str, method: str, params: dict[str, Any] | None = None, timeout: float = 20.0) -> dict[str, Any]:
    """Execute a single CDP command over stdlib WebSocket without external dependencies."""
    parsed = urllib.parse.urlparse(ws_url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 9331
    path = parsed.path + (f"?{parsed.query}" if parsed.query else "")

    ws_key = base64.b64encode(os.urandom(16)).decode("ascii")
    sock = socket.create_connection((host, port), timeout=timeout)
    try:
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {ws_key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        sock.sendall(req.encode("ascii"))
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = sock.recv(4096)
            if not chunk:
                raise RuntimeError("CDP websocket handshake EOF")
            buf += chunk
        buf = buf[buf.find(b"\r\n\r\n") + 4 :]

        payload = json.dumps({"id": 1, "method": method, "params": params or {}}).encode("utf-8")
        mask = os.urandom(4)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        plen = len(payload)
        if plen < 126:
            hdr = struct.pack("!BB", 0x81, 0x80 | plen)
        elif plen < 65536:
            hdr = struct.pack("!BBH", 0x81, 0x80 | 126, plen)
        else:
            hdr = struct.pack("!BBQ", 0x81, 0x80 | 127, plen)
        sock.sendall(hdr + mask + masked)

        def _read_exact(cnt: int) -> bytes:
            nonlocal buf
            while len(buf) < cnt:
                part = sock.recv(65536)
                if not part:
                    raise RuntimeError("CDP websocket frame EOF")
                buf += part
            out, buf = buf[:cnt], buf[cnt:]
            return out

        while True:
            b0, b1 = _read_exact(2)
            opcode = b0 & 0x0F
            srv_masked = bool(b1 & 0x80)
            flen = b1 & 0x7F
            if flen == 126:
                flen = struct.unpack("!H", _read_exact(2))[0]
            elif flen == 127:
                flen = struct.unpack("!Q", _read_exact(8))[0]
            s_mask = _read_exact(4) if srv_masked else b""
            fdata = _read_exact(flen)
            if srv_masked:
                fdata = bytes(b ^ s_mask[i % 4] for i, b in enumerate(fdata))
            if opcode == 0x8:
                raise RuntimeError("CDP websocket closed")
            if opcode == 0x9:
                sock.sendall(struct.pack("!BB", 0x8A, 0x80) + os.urandom(4))
                continue
            if opcode == 0x1:
                msg = json.loads(fdata.decode("utf-8", errors="replace"))
                if msg.get("id") == 1:
                    return msg
    finally:
        sock.close()


_ORIG_CDP_CALL = cdp_call


class _CdpPersistentSession:
    """Single-WebSocket CDP session so RemoteObjectId stays valid across Runtime.evaluate -> DOM.setFileInputFiles."""

    def __init__(self, ws_url: str, timeout: float = 20.0) -> None:
        parsed = urllib.parse.urlparse(ws_url)
        host = parsed.hostname or "127.0.0.1"
        port = parsed.port or 9331
        path = parsed.path + (f"?{parsed.query}" if parsed.query else "")
        ws_key = base64.b64encode(os.urandom(16)).decode("ascii")
        self.sock = socket.create_connection((host, port), timeout=timeout)
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {ws_key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode("ascii"))
        self.buf = b""
        while b"\r\n\r\n" not in self.buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                self.sock.close()
                raise RuntimeError("CDP persistent websocket handshake EOF")
            self.buf += chunk
        self.buf = self.buf[self.buf.find(b"\r\n\r\n") + 4 :]
        self._cid = 0

    def _read_exact(self, cnt: int) -> bytes:
        while len(self.buf) < cnt:
            part = self.sock.recv(65536)
            if not part:
                raise RuntimeError("CDP persistent websocket frame EOF")
            self.buf += part
        out, self.buf = self.buf[:cnt], self.buf[cnt:]
        return out

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self._cid += 1
        cid = self._cid
        payload = json.dumps({"id": cid, "method": method, "params": params or {}}).encode("utf-8")
        mask = os.urandom(4)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        plen = len(payload)
        if plen < 126:
            hdr = struct.pack("!BB", 0x81, 0x80 | plen)
        elif plen < 65536:
            hdr = struct.pack("!BBH", 0x81, 0x80 | 126, plen)
        else:
            hdr = struct.pack("!BBQ", 0x81, 0x80 | 127, plen)
        self.sock.sendall(hdr + mask + masked)
        while True:
            b0, b1 = self._read_exact(2)
            opcode = b0 & 0x0F
            srv_masked = bool(b1 & 0x80)
            flen = b1 & 0x7F
            if flen == 126:
                flen = struct.unpack("!H", self._read_exact(2))[0]
            elif flen == 127:
                flen = struct.unpack("!Q", self._read_exact(8))[0]
            s_mask = self._read_exact(4) if srv_masked else b""
            fdata = self._read_exact(flen)
            if srv_masked:
                fdata = bytes(b ^ s_mask[i % 4] for i, b in enumerate(fdata))
            if opcode == 0x8:
                raise RuntimeError("CDP persistent websocket closed")
            if opcode == 0x9:
                self.sock.sendall(struct.pack("!BB", 0x8A, 0x80) + os.urandom(4))
                continue
            if opcode == 0x1:
                msg = json.loads(fdata.decode("utf-8", errors="replace"))
                if msg.get("id") == cid:
                    return msg

    def close(self) -> None:
        try:
            self.sock.close()
        except OSError:
            pass


def _set_file_input_files_reliable(ws_url: str, file_path: Path) -> bool:
    """Attach a local file to the captured file input; falls back to single-WS session if objectId expired."""
    expr = "window.__mmCapturedFileInput || document.querySelector('input[type=\"file\"]')"
    obj_res = cdp_call(ws_url, "Runtime.evaluate", {"expression": expr})
    obj_id = obj_res.get("result", {}).get("result", {}).get("objectId")
    if obj_id:
        cdp_call(ws_url, "DOM.enable", {})
        set_res = cdp_call(
            ws_url,
            "DOM.setFileInputFiles",
            {"files": [str(file_path)], "objectId": obj_id},
        )
        if not isinstance(set_res, dict) or "error" not in set_res:
            return True
    if cdp_call is not _ORIG_CDP_CALL:
        return False
    sess = _CdpPersistentSession(ws_url)
    try:
        sess.call("DOM.enable", {})
        ev = sess.call("Runtime.evaluate", {"expression": expr})
        oid = ev.get("result", {}).get("result", {}).get("objectId")
        if not oid:
            return False
        sr = sess.call("DOM.setFileInputFiles", {"files": [str(file_path)], "objectId": oid})
        return isinstance(sr, dict) and "error" not in sr
    finally:
        sess.close()


def _trusted_press_escape(ws_url: str) -> None:
    for ev_type in ("keyDown", "keyUp"):
        cdp_call(
            ws_url,
            "Input.dispatchKeyEvent",
            {
                "type": ev_type,
                "windowsVirtualKeyCode": 27,
                "nativeVirtualKeyCode": 27,
                "key": "Escape",
                "code": "Escape",
            },
        )
        time.sleep(0.03)


def _eval_js(ws_url: str, expr: str, *, user_gesture: bool = False, timeout: float = 20.0) -> Any:
    res = cdp_call(
        ws_url,
        "Runtime.evaluate",
        {
            "expression": expr,
            "returnByValue": True,
            "awaitPromise": True,
            "userGesture": user_gesture,
        },
        timeout=timeout,
    )
    return res.get("result", {}).get("result", {}).get("value")


def _trusted_click_xy(ws_url: str, x: float, y: float) -> None:
    for ev_type in ("mouseMoved", "mousePressed", "mouseReleased"):
        params: dict[str, Any] = {
            "type": ev_type,
            "x": float(x),
            "y": float(y),
            "button": "left",
            "clickCount": 1,
        }
        if ev_type == "mouseMoved":
            params["button"] = "none"
            params["clickCount"] = 0
        cdp_call(ws_url, "Input.dispatchMouseEvent", params)
        time.sleep(0.04)


def _trusted_press_enter(ws_url: str) -> None:
    for ev_type in ("rawKeyDown", "keyUp"):
        cdp_call(
            ws_url,
            "Input.dispatchKeyEvent",
            {
                "type": ev_type,
                "windowsVirtualKeyCode": 13,
                "nativeVirtualKeyCode": 13,
                "key": "Enter",
                "code": "Enter",
            },
        )
        time.sleep(0.03)


def _find_flow_tab(cdp_port: int) -> dict[str, Any] | None:
    try:
        with socket.create_connection(("127.0.0.1", int(cdp_port)), timeout=0.15):
            pass
        with urllib.request.urlopen(f"http://127.0.0.1:{int(cdp_port)}/json/list", timeout=1.5) as resp:
            tabs = json.loads(resp.read().decode("utf-8", errors="replace") or "[]")
        if not isinstance(tabs, list):
            return None
        for t in tabs:
            if not isinstance(t, dict) or t.get("type") != "page":
                continue
            u = str(t.get("url") or "").lower()
            if ("flow.google.com" in u or "labs.google" in u) and t.get("webSocketDebuggerUrl"):
                return t
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        return None
    return None


def parse_authuser_from_url(url: str) -> int | None:
    """Extract /u/<index> or ?authuser=<index> from a Google Flow URL."""
    raw = str(url or "").strip()
    if not raw:
        return None
    m = re.search(r"/u/(\d+)(?:/|\?|$)", raw)
    if m:
        try:
            idx = int(m.group(1))
            if 0 <= idx <= 9:
                return idx
        except ValueError:
            pass
    m2 = re.search(r"[?&]authuser=(\d+)(?:&|$)", raw)
    if m2:
        try:
            idx = int(m2.group(1))
            if 0 <= idx <= 9:
                return idx
        except ValueError:
            pass
    return None


def close_browser_via_cdp(cdp_port: int, *, timeout_sec: float = 3.0) -> bool:
    """Ask the Chromium/Edge browser bound to cdp_port to close gracefully via Browser.close."""
    port_num = int(cdp_port or 0)
    if port_num <= 0 or port_num > 65535:
        return False
    try:
        with socket.create_connection(("127.0.0.1", port_num), timeout=min(0.3, timeout_sec)):
            pass
        with urllib.request.urlopen(
            f"http://127.0.0.1:{port_num}/json/version",
            timeout=min(1.5, timeout_sec),
        ) as resp:
            vdata = json.loads(resp.read().decode("utf-8", errors="replace") or "{}")
        ws_url = str((vdata or {}).get("webSocketDebuggerUrl") or "").strip()
        if not ws_url:
            return False
        cdp_call(ws_url, "Browser.close", {}, timeout=max(1.0, float(timeout_sec)))
        return True
    except Exception:
        return False


def extract_account_status_via_cdp(cdp_port: int, *, timeout_sec: float = 3.0) -> dict[str, Any]:
    """Read current /u/<index>, credits text, and visible watermarking status from an open Flow tab."""
    tab = _find_flow_tab(cdp_port)
    if not tab:
        return {"ok": False, "error": "flow_tab_not_found"}
    ws_url = str(tab["webSocketDebuggerUrl"])
    tab_url = str(tab.get("url") or "")
    try:
        info = _eval_js(
            ws_url,
            r"""(() => {
              const bodyText = (document.body ? document.body.innerText || '' : '');
              const urlMatch = location.pathname.match(/\/u\/(\d+)/) || location.search.match(/[?&]authuser=(\d+)/);
              let authIdx = urlMatch ? parseInt(urlMatch[1], 10) : null;
              let credits = null;
              const creditMatch = bodyText.match(/(\d[\d,\.]*)\s*(?:credits?|tín dụng)\b/i);
              if (creditMatch) {
                const n = parseInt(creditMatch[1].replace(/[,\.]/g, ''), 10);
                if (!Number.isNaN(n)) credits = n;
              }
              const wmForced = /visible watermarking|hình mờ hiển thị/i.test(bodyText)
                ? !/watermark(?:ing)?\s*(?:off|disabled|tắt)/i.test(bodyText)
                : null;
              const composerReady = Boolean(document.querySelector('div.ProseMirror'));
              return {
                url: location.href,
                active_authuser_index: authIdx,
                credits_remaining: credits,
                watermark_forced: wmForced,
                composer_ready: composerReady
              };
            })()""",
            timeout=timeout_sec,
        )
        if isinstance(info, dict):
            if info.get("active_authuser_index") is None:
                info["active_authuser_index"] = parse_authuser_from_url(str(info.get("url") or tab_url))
            return {"ok": True, **info}
    except Exception as exc:
        return {"ok": False, "error": str(exc)[:200]}
    return {"ok": False, "error": "cdp_eval_failed"}


def switch_account_via_cdp(
    cdp_port: int,
    target_authuser_index: int,
    *,
    slot_id: str = "slot_1",
    bridge_port: int = 5695,
    timeout_sec: float = 20.0,
) -> dict[str, Any]:
    """Switch active Google account on an open Flow tab via Switch account menu or /u/<index>."""
    idx = int(target_authuser_index)
    if idx < 0 or idx > 9:
        return {"ok": False, "error": f"invalid_authuser_index:{idx}"}
    tab = _find_flow_tab(cdp_port)
    if not tab:
        return {"ok": False, "error": "flow_tab_not_found"}

    ws_url = str(tab["webSocketDebuggerUrl"])
    cur_url = str(tab.get("url") or "")
    cur_idx = parse_authuser_from_url(cur_url)
    if cur_idx == idx:
        status = extract_account_status_via_cdp(cdp_port)
        if status.get("ok") and status.get("composer_ready"):
            return {
                "ok": True,
                "already_active": True,
                "active_authuser_index": idx,
                "url": str(status.get("url") or cur_url),
                "composer_ready": True,
            }

    # Attempt clicking in-page Switch account / Chuyển đổi tài khoản trigger if an explicit /u/<idx> link exists
    try:
        menu_res = _eval_js(
            ws_url,
            f"""(async () => {{
              const idx = {idx};
              const directLink = Array.from(document.querySelectorAll('a[href*="/u/"]')).find(a => new RegExp('/u/' + idx + '(?:\\\\/|\\\\?|$)').test(a.getAttribute('href') || ''));
              if (directLink) {{
                directLink.click();
                return {{ clicked: 'direct_link' }};
              }}
              const btns = Array.from(document.querySelectorAll('button, [role="button"], [role="menuitem"]'));
              const acctBtn = btns.find(b => /switch account|chuyển đổi tài khoản|account|tài khoản/i.test((b.innerText || '') + ' ' + (b.getAttribute('aria-label') || '')));
              if (acctBtn) {{
                acctBtn.click();
                await new Promise(r => setTimeout(r, 350));
                const uLink = Array.from(document.querySelectorAll('a[href*="/u/"], [role="menuitem"]')).find(el => new RegExp('/u/' + idx + '(?:\\\\/|\\\\?|$)').test(el.getAttribute('href') || el.innerText || ''));
                if (uLink) {{
                  uLink.click();
                  return {{ clicked: 'menu_item' }};
                }}
              }}
              return {{ clicked: null }};
            }})()""",
            user_gesture=True,
            timeout=5.0,
        )
    except Exception:
        menu_res = None

    if not (isinstance(menu_res, dict) and menu_res.get("clicked")):
        target_url = (
            f"https://flow.google.com/u/{idx}/?mm_slot={urllib.parse.quote(str(slot_id))}"
            f"&mm_port={int(bridge_port)}"
        )
        try:
            cdp_call(ws_url, "Page.navigate", {"url": target_url}, timeout=10.0)
        except Exception as exc:
            return {"ok": False, "error": f"cdp_navigate_failed:{exc}"}

    deadline = time.monotonic() + max(2.0, float(timeout_sec))
    last_url = cur_url
    composer_ready = False
    while time.monotonic() < deadline:
        time.sleep(0.5)
        st = extract_account_status_via_cdp(cdp_port, timeout_sec=2.0)
        if st.get("ok"):
            last_url = str(st.get("url") or last_url)
            composer_ready = bool(st.get("composer_ready"))
            if st.get("active_authuser_index") == idx and composer_ready:
                return {
                    "ok": True,
                    "already_active": False,
                    "active_authuser_index": idx,
                    "url": last_url,
                    "composer_ready": True,
                    "credits_remaining": st.get("credits_remaining"),
                    "watermark_forced": st.get("watermark_forced"),
                }
            if st.get("active_authuser_index") == idx and (deadline - time.monotonic()) < 2.0:
                return {
                    "ok": True,
                    "already_active": False,
                    "active_authuser_index": idx,
                    "url": last_url,
                    "composer_ready": composer_ready,
                    "credits_remaining": st.get("credits_remaining"),
                    "watermark_forced": st.get("watermark_forced"),
                }
    return {
        "ok": False,
        "active_authuser_index": parse_authuser_from_url(last_url),
        "url": last_url,
        "composer_ready": composer_ready,
        "error": f"switch_account_timeout_u{idx}",
    }


class CdpFlowSlotDriver:
    """Background worker bridging an open Edge slot's CDP port (e.g. 9331) directly to FlowStudioBridge."""

    def __init__(
        self,
        bridge: flow_studio_bridge.FlowStudioBridge,
        *,
        slot_id: str = "slot_1",
        data_root: Path | str = DEFAULT_DATA_ROOT,
        poll_sec: float = 1.5,
    ) -> None:
        self.bridge = bridge
        self.slot_id = slot_id
        self.data_root = Path(data_root)
        self.cdp_port = flow_browser_launcher.slot_debug_port(slot_id)
        self.poll_sec = max(0.5, float(poll_sec))
        self._stop_evt = threading.Event()
        self._active_job_id: str | None = None
        self._thread: threading.Thread | None = None

    def start(self) -> CdpFlowSlotDriver:
        if self._thread is not None and self._thread.is_alive():
            return self
        self._stop_evt.clear()
        self._thread = threading.Thread(
            target=self._run_loop,
            name=f"CdpFlowSlotDriver-{self.slot_id}",
            daemon=True,
        )
        self._thread.start()
        return self

    def stop(self) -> None:
        self._stop_evt.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=2.0)
        self._thread = None

    def _ensure_inside_project(self, ws_url: str) -> str:
        info = _eval_js(
            ws_url,
            r"""(() => {
              if (location.pathname.includes('/chat/')) {
                const baseProj = location.href.replace(/\/chat\/.*$/, '');
                location.href = baseProj;
                return { ready: false, exited_chat: true, target: baseProj };
              }
              const pm = document.querySelector('div.ProseMirror');
              if (pm && pm.offsetParent !== null) return { ready: true, href: location.href };
              const link = document.querySelector('a[href*="/project/"]');
              if (link) { link.click(); return { ready: false, clicked: 'project_link' }; }
              const newBtn = Array.from(document.querySelectorAll('button')).find(b => /dự án mới|new project/i.test((b.innerText || '') + ' ' + (b.getAttribute('aria-label') || '')));
              if (newBtn) { newBtn.click(); return { ready: false, clicked: 'new_project', x: newBtn.getBoundingClientRect().left + 20, y: newBtn.getBoundingClientRect().top + 20 }; }
              return { ready: false };
            })()""",
            user_gesture=True,
        )
        if isinstance(info, dict) and not info.get("ready"):
            if info.get("x") and info.get("y"):
                _trusted_click_xy(ws_url, info["x"], info["y"])
            time.sleep(4.0)
            tab = _find_flow_tab(self.cdp_port)
            if tab:
                return str(tab["webSocketDebuggerUrl"])
        return ws_url

    def _ensure_direct_studio_mode(self, ws_url: str) -> None:
        """Turn off new Flow Agent UI / muted video toggle in Settings and close Agent panel."""
        close_xy = _eval_js(
            ws_url,
            r"""(() => {
              const p = document.querySelector('flow-agent-panel');
              if (!p || p.offsetParent === null) return null;
              const b = Array.from(p.querySelectorAll('button')).find(x =>
                (x.innerText || '').includes('right_panel_close') || (x.getAttribute('aria-label') || '') === 'Đóng'
              );
              if (!b || b.offsetParent === null) return null;
              const r = b.getBoundingClientRect();
              return r.width > 4 ? { x: r.left + r.width / 2, y: r.top + r.height / 2 } : null;
            })()""",
        )
        if isinstance(close_xy, dict) and close_xy.get("x"):
            _trusted_click_xy(ws_url, close_xy["x"], close_xy["y"])
            time.sleep(0.6)

        needs_settings_fix = _eval_js(
            ws_url,
            r"""(() => {
              const rail = document.querySelector('flow-agent-centric-nav-rail');
              const trig = document.querySelector('button.settings-trigger-button, button[aria-label="Điều kiện kích hoạt cài đặt"], button[aria-label*="Settings"]');
              return Boolean((rail && rail.offsetParent !== null) || !trig || trig.offsetParent === null);
            })()""",
        )
        if needs_settings_fix:
            cfg_xy = _eval_js(
                ws_url,
                r"""(() => {
                  const b = Array.from(document.querySelectorAll('button')).find(x =>
                    x.offsetParent !== null && (x.getAttribute('aria-label') === 'Cài đặt' || x.getAttribute('aria-label') === 'Settings')
                  );
                  if (!b) return null;
                  const r = b.getBoundingClientRect();
                  return r.width > 4 ? { x: r.left + r.width / 2, y: r.top + r.height / 2 } : null;
                })()""",
            )
            if isinstance(cfg_xy, dict) and cfg_xy.get("x"):
                _trusted_click_xy(ws_url, cfg_xy["x"], cfg_xy["y"])
                time.sleep(0.55)
                toggled_agent = False
                switches = _eval_js(
                    ws_url,
                    r"""(() => {
                      const out = [];
                      const sw = Array.from(document.querySelectorAll('.cdk-overlay-container [role="switch"], .cdk-overlay-container mat-slide-toggle button'));
                      for (const el of sw) {
                        if (el.getAttribute('aria-checked') !== 'true') continue;
                        let cur = el.parentElement;
                        let txt = '';
                        for (let i = 0; i < 3 && cur; i++) {
                          const t = (cur.innerText || '').replace(/\s+/g, ' ').trim();
                          if (t.length > 4 && t.length < 95 && /Tác nhân Flow mới|Use new Flow Agent|không có âm thanh|Return muted video/i.test(t)) {
                            txt = t;
                            break;
                          }
                          cur = cur.parentElement;
                        }
                        if (/Sử dụng Tác nhân Flow mới|Use new Flow Agent|Trả về video không có âm thanh|Return muted video/i.test(txt)) {
                          const r = el.getBoundingClientRect();
                          out.push({ txt, isAgent: /Tác nhân Flow mới|Flow Agent/i.test(txt), x: r.left + r.width / 2, y: r.top + r.height / 2 });
                        }
                      }
                      return out;
                    })()""",
                ) or []
                for item in switches:
                    if isinstance(item, dict) and item.get("x"):
                        _trusted_click_xy(ws_url, item["x"], item["y"])
                        time.sleep(0.35)
                        if item.get("isAgent"):
                            toggled_agent = True
                _trusted_press_escape(ws_url)
                time.sleep(3.0 if toggled_agent else 0.4)

        spark_xy = _eval_js(
            ws_url,
            r"""(() => {
              const b = document.querySelector('flow-agent-mode-switch button, button[aria-label="Tác nhân Flow"], button[aria-label="Flow Agent"]');
              if (!b || b.offsetParent === null) return null;
              const txt = (b.innerText || '').trim();
              const pressed = b.getAttribute('aria-pressed');
              if (pressed === 'true' || (txt === 'spark' && !txt.includes('spark_off'))) {
                const r = b.getBoundingClientRect();
                return r.width > 4 ? { x: r.left + r.width / 2, y: r.top + r.height / 2 } : null;
              }
              return null;
            })()""",
        )
        if isinstance(spark_xy, dict) and spark_xy.get("x"):
            _trusted_click_xy(ws_url, spark_xy["x"], spark_xy["y"])
            time.sleep(0.5)

    def _clear_composer_first(self, ws_url: str) -> None:
        """Remove any leftover ingredient/start/end frame chips and clear ProseMirror text."""
        has_ov = _eval_js(
            ws_url,
            r"Boolean(document.querySelector('.cdk-overlay-container button, .cdk-overlay-container mat-button-toggle'))",
        )
        if has_ov:
            _trusted_press_escape(ws_url)
            time.sleep(0.25)

        for _ in range(6):
            chip_xy = _eval_js(
                ws_url,
                r"""(() => {
                  const cancelIcon = document.querySelector(
                    'flow-ingredient-bar .disabled-cancel-icon, flow-ingredient-bar .hover-icon-overlay, flow-image-ingredient-chip .hover-icon-overlay, flow-ingredient-chip .hover-icon-overlay'
                  );
                  if (cancelIcon) {
                    try { cancelIcon.click(); } catch (e) {}
                  }
                  const chip = document.querySelector(
                    'flow-ingredient-bar button.chip-container, flow-image-ingredient-chip button.chip-container, flow-ingredient-chip button.chip-container'
                  );
                  if (!chip || chip.offsetParent === null) return null;
                  const r = chip.getBoundingClientRect();
                  return r.width > 4 ? { x: r.left + r.width / 2, y: r.top + r.height / 2 } : null;
                })()""",
                user_gesture=True,
            )
            if not (isinstance(chip_xy, dict) and chip_xy.get("x")):
                break
            cdp_call(ws_url, "Input.dispatchMouseEvent", {"type": "mouseMoved", "x": float(chip_xy["x"]), "y": float(chip_xy["y"])})
            time.sleep(0.2)
            _trusted_click_xy(ws_url, chip_xy["x"], chip_xy["y"])
            time.sleep(0.35)

        _eval_js(
            ws_url,
            r"""(async () => {
              const clr = Array.from(document.querySelectorAll('button')).find(b =>
                ['Xoá câu lệnh', 'Clear prompt'].includes(b.getAttribute('aria-label') || '') && b.offsetParent !== null
              );
              if (clr) { clr.click(); await new Promise(r => setTimeout(r, 120)); }
              const pm = document.querySelector('flow-base-prompt-box div.ProseMirror, div.ProseMirror');
              if (pm && (pm.innerText || '').trim().length > 0) {
                pm.focus();
                document.execCommand('selectAll', false, null);
                document.execCommand('delete', false, null);
              }
            })()""",
            user_gesture=True,
        )

    def _select_flow_composer_mode(
        self,
        ws_url: str,
        flow_job_mode: str,
        *,
        aspect_ratio: str = "16:9",
        model_mode: str = "veo_fast",
        duration_sec: float = 4.5,
    ) -> dict[str, Any]:
        """Deterministically switch Direct Studio Mode between create_image, frames_to_video, and ingredients_to_video."""
        self._ensure_direct_studio_mode(ws_url)
        try:
            cdp_call(ws_url, "Page.bringToFront", {})
        except Exception:
            pass
        mode_norm = str(flow_job_mode or "ingredients_to_video").strip().lower()
        ar_norm = "9:16" if "9:16" in str(aspect_ratio or "") else "16:9"

        trig_xy = _eval_js(
            ws_url,
            r"""(() => {
              const b = document.querySelector('button.settings-trigger-button, button[aria-label="Điều kiện kích hoạt cài đặt"], button[aria-label*="Settings"]');
              if (!b || b.offsetParent === null) return null;
              const r = b.getBoundingClientRect();
              return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
            })()""",
        )
        if not (isinstance(trig_xy, dict) and trig_xy.get("x")):
            return {"ok": False, "error": "settings_trigger_not_found"}

        _trusted_click_xy(ws_url, trig_xy["x"], trig_xy["y"])
        time.sleep(0.45)
        has_overlay = bool(
            _eval_js(
                ws_url,
                r"(() => document.querySelectorAll('.cdk-overlay-container button[role=\"radio\"], .cdk-overlay-container [role=\"radio\"]').length > 0)()",
            )
        )
        if not has_overlay:
            _eval_js(
                ws_url,
                r"""(() => {
                  const b = document.querySelector('button.settings-trigger-button, button[aria-label="Điều kiện kích hoạt cài đặt"], button[aria-label*="Settings"]');
                  if (b) b.click();
                })()""",
                user_gesture=True,
            )
            time.sleep(0.55)

        def _click_radio_regex(pattern_js: str) -> bool:
            xy = _eval_js(
                ws_url,
                f"""(() => {{
                  const btns = Array.from(document.querySelectorAll('.cdk-overlay-container button[role="radio"], .cdk-overlay-container [role="radio"], .cdk-overlay-container mat-button-toggle button'));
                  const b = btns.find(x => x.offsetParent !== null && /{pattern_js}/i.test((x.innerText || '').replace(/\\s+/g, ' ').trim()));
                  if (!b) return null;
                  if (b.getAttribute('aria-checked') === 'true') return {{ already: true }};
                  b.click();
                  const r = b.getBoundingClientRect();
                  return {{ x: r.left + r.width / 2, y: r.top + r.height / 2, clicked: true }};
                }})()""",
                user_gesture=True,
            )
            if isinstance(xy, dict):
                if xy.get("already"):
                    return True
                if xy.get("x"):
                    time.sleep(0.25)
                    still_unchecked = _eval_js(
                        ws_url,
                        f"""(() => {{
                          const btns = Array.from(document.querySelectorAll('.cdk-overlay-container button[role="radio"], .cdk-overlay-container [role="radio"], .cdk-overlay-container mat-button-toggle button'));
                          const b = btns.find(x => x.offsetParent !== null && /{pattern_js}/i.test((x.innerText || '').replace(/\\s+/g, ' ').trim()));
                          return b ? (b.getAttribute('aria-checked') !== 'true') : false;
                        }})()""",
                    )
                    if still_unchecked:
                        _trusted_click_xy(ws_url, xy["x"], xy["y"])
                        time.sleep(0.35)
                    return True
            return False

        if mode_norm == "create_image":
            _click_radio_regex(r"image.*Hình ảnh|Create image|^Hình ảnh$|^Image$")
            time.sleep(0.3)
            if not _click_radio_regex(r"crop_9_16.*9:16" if ar_norm == "9:16" else r"crop_16_9.*16:9"):
                cur_ar = _eval_js(
                    ws_url,
                    r"""(() => {
                      const b = document.querySelector('.cdk-overlay-container button[aria-label*="Tỷ lệ khung hình"], .cdk-overlay-container button[aria-label*="Aspect ratio"]');
                      return b ? (b.innerText || '').trim() : '';
                    })()""",
                ) or ""
                if ar_norm not in str(cur_ar):
                    ar_btn = _eval_js(
                        ws_url,
                        r"""(() => {
                          const b = document.querySelector('.cdk-overlay-container button[aria-label*="Tỷ lệ khung hình"], .cdk-overlay-container button[aria-label*="Aspect ratio"]');
                          if (!b) return null;
                          b.click();
                          const r = b.getBoundingClientRect();
                          return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                        })()""",
                        user_gesture=True,
                    )
                    if isinstance(ar_btn, dict) and ar_btn.get("x"):
                        time.sleep(0.4)
                        _eval_js(
                            ws_url,
                            f"""(() => {{
                              const o = Array.from(document.querySelectorAll('.cdk-overlay-container [role="menuitem"], .cdk-overlay-container [role="option"], .cdk-overlay-container button')).find(e => (e.innerText || '').includes({json.dumps(ar_norm)}));
                              if (o) o.click();
                            }})()""",
                            user_gesture=True,
                        )
                        time.sleep(0.4)
            _click_radio_regex(r"^x1$")
        else:
            _click_radio_regex(r"videocam.*Video|^Video$")
            if mode_norm == "frames_to_video":
                _click_radio_regex(r"crop_free.*Khung hình|Frames|^Khung hình$")
            else:
                _click_radio_regex(r"chrome_extension.*Thành phần|Ingredients|^Thành phần$")
            _click_radio_regex(r"crop_9_16.*9:16" if ar_norm == "9:16" else r"crop_16_9.*16:9")

            # Select Veo 3.1 - Lite [Lower Priority] (0-credit) or Veo 3.1 Fast / Omni 1.2 Flash
            mode_str = str(model_mode or "").strip().lower()
            dur_val = float(duration_sec or 4.5)
            want_veo_fast_paid = mode_str in ("veo_fast_paid", "veo31_fast")
            want_omni_only = mode_str == "omni_flash_paid" or (mode_str == "omni_flash" and dur_val >= 8.0)
            m_btn = _eval_js(
                ws_url,
                r"""(() => {
                  const b = document.querySelector('.cdk-overlay-container button[aria-label="Chọn nhóm mô hình"], .cdk-overlay-container button[aria-label*="Model"]');
                  if (!b || b.offsetParent === null) return null;
                  const r = b.getBoundingClientRect();
                  return { text: (b.innerText || '').trim(), x: r.left + r.width / 2, y: r.top + r.height / 2 };
                })()""",
            )
            if isinstance(m_btn, dict) and m_btn.get("x"):
                cur_m = str(m_btn.get("text") or "")
                if want_veo_fast_paid:
                    target_candidates = ["Veo 3.1 - Fast", "Omni 1.2 Flash", "Veo 3.1 - Lite [Lower Priority]", "Veo 3.1 - Lite"]
                elif want_omni_only:
                    target_candidates = ["Omni 1.2 Flash", "Gemini Omni Flash", "Veo 3.1 - Fast", "Veo 3.1 - Lite [Lower Priority]"]
                else:
                    target_candidates = ["Veo 3.1 - Lite [Lower Priority]", "Veo 3.1 - Lite", "Omni 1.2 Flash"]
                if cur_m.replace("arrow_drop_down", "").strip() != target_candidates[0]:
                    _trusted_click_xy(ws_url, m_btn["x"], m_btn["y"])
                    time.sleep(0.45)
                    for cand_m in target_candidates:
                        opt_xy = _eval_js(
                            ws_url,
                            f"""(() => {{
                              const opts = Array.from(document.querySelectorAll('.cdk-overlay-container [role="menuitem"], .cdk-overlay-container [role="option"], .cdk-overlay-container button'));
                              const hit = opts.find(e => e.offsetParent !== null && (e.innerText || '').replace(/\\s+/g, ' ').trim() === {json.dumps(cand_m)});
                              if (!hit) return null;
                              const r = hit.getBoundingClientRect();
                              return {{ x: r.left + r.width / 2, y: r.top + r.height / 2 }};
                            }})()""",
                        )
                        if isinstance(opt_xy, dict) and opt_xy.get("x"):
                            _trusted_click_xy(ws_url, opt_xy["x"], opt_xy["y"])
                            time.sleep(0.45)
                            break

            # Select optimal duration clip (4s / 6s / 8s / 10s) so multi-shot blocks never clip early
            if dur_val >= 9.0:
                dur_pat = r"^10\s*(?:giây|s)$"
            elif dur_val <= 3.75:
                dur_pat = r"^4\s*(?:giây|s)$"
            elif dur_val <= 5.75:
                dur_pat = r"^6\s*(?:giây|s)$"
            else:
                dur_pat = r"^8\s*(?:giây|s)$"
            if not _click_radio_regex(dur_pat):
                _click_radio_regex(r"^8\s*(?:giây|s)$|^6\s*(?:giây|s)$")
            _click_radio_regex(r"^720p$")
            _click_radio_regex(r"^x1$")

        summary = _eval_js(
            ws_url,
            r"(() => ((document.querySelector('.settings-summary') || {}).innerText || '').replace(/\s+/g, ' ').trim())()",
        ) or ""
        _trusted_press_escape(ws_url)
        time.sleep(0.35)
        return {"ok": True, "mode": mode_norm, "summary": summary}

    def _complete_picker_upload_and_insert(self, ws_url: str, filename: str, prev_chip_imgs: int) -> bool:
        """Accept first-time upload rights dialog if present, wait for upload completion, and insert into prompt."""
        deadline = time.monotonic() + 16.0
        selected_once = False
        while time.monotonic() < deadline:
            time.sleep(0.8)
            agree_xy = _eval_js(
                ws_url,
                r"""(() => {
                  const btns = Array.from(document.querySelectorAll('.cdk-overlay-container button')).filter(b => b.offsetParent !== null);
                  const hit = btns.find(b => /^(tôi đồng ý|đồng ý|i agree|agree|chấp nhận)$/i.test((b.innerText || '').replace(/\s+/g, ' ').trim()));
                  if (!hit) return null;
                  const r = hit.getBoundingClientRect();
                  return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                })()""",
            )
            if isinstance(agree_xy, dict) and agree_xy.get("x"):
                _trusted_click_xy(ws_url, agree_xy["x"], agree_xy["y"])
                time.sleep(0.8)
                continue

            cur_imgs = int(
                _eval_js(
                    ws_url,
                    r"(() => document.querySelectorAll('flow-ingredient-bar img, flow-image-ingredient-chip img, flow-base-prompt-box img').length)()",
                )
                or 0
            )
            if cur_imgs > prev_chip_imgs:
                has_ov = _eval_js(ws_url, r"Boolean(document.querySelector('.cdk-overlay-container [role=\"listbox\"]'))")
                if has_ov:
                    _trusted_press_escape(ws_url)
                    time.sleep(0.25)
                return True

            picker_state = _eval_js(
                ws_url,
                f"""(() => {{
                  const ov = document.querySelector('.cdk-overlay-container');
                  if (!ov) return {{ open: false }};
                  const txt = (ov.innerText || '');
                  const uploading = txt.includes('Đang tải lên') || /uploading/i.test(txt);
                  const item = Array.from(ov.querySelectorAll('[role="option"], button')).find(e =>
                    e.offsetParent !== null && (e.innerText || '').includes({json.dumps(filename)}) && !(e.innerText || '').includes('Đang tải lên')
                  );
                  const addBtn = Array.from(ov.querySelectorAll('button')).find(e =>
                    e.offsetParent !== null && /thêm vào câu lệnh|add to prompt/i.test(e.innerText || '')
                  );
                  return {{
                    open: true,
                    uploading,
                    item_xy: item ? (() => {{ const r = item.getBoundingClientRect(); return {{ x: r.left + r.width / 2, y: r.top + r.height / 2 }}; }})() : null,
                    add_xy: addBtn ? (() => {{ const r = addBtn.getBoundingClientRect(); return {{ x: r.left + r.width / 2, y: r.top + r.height / 2 }}; }})() : null
                  }};
                }})()""",
            )
            if isinstance(picker_state, dict) and picker_state.get("open") and not picker_state.get("uploading"):
                if picker_state.get("item_xy") and not selected_once:
                    _trusted_click_xy(ws_url, picker_state["item_xy"]["x"], picker_state["item_xy"]["y"])
                    selected_once = True
                    time.sleep(0.4)
                if picker_state.get("add_xy"):
                    _trusted_click_xy(ws_url, picker_state["add_xy"]["x"], picker_state["add_xy"]["y"])
                    time.sleep(0.5)
        return False

    @staticmethod
    def _write_compact_upload_file(
        raw_bytes: bytes,
        mime: str,
        prefix: str,
        *,
        tmp_dir: Path | str | None = None,
    ) -> Path:
        """Write upload image to disk under <data_root>/tmp; compress >280KB PNGs to high-quality JPEG so browser upload finishes in <0.2s."""
        target_dir: str | None = None
        if tmp_dir is not None:
            td = Path(tmp_dir)
            td.mkdir(parents=True, exist_ok=True)
            target_dir = str(td)
        mime_low = str(mime or "image/png").lower()
        if len(raw_bytes) > 280 * 1024:
            try:
                import io
                from PIL import Image

                with Image.open(io.BytesIO(raw_bytes)) as im:
                    rgb = im.convert("RGB")
                    buf = io.BytesIO()
                    rgb.save(buf, format="JPEG", quality=92, optimize=True)
                    jpg_bytes = buf.getvalue()
                if len(jpg_bytes) > 1024:
                    fd, tmp_name = tempfile.mkstemp(suffix=".jpg", prefix=prefix, dir=target_dir)
                    os.close(fd)
                    tmp_path = Path(tmp_name)
                    tmp_path.write_bytes(jpg_bytes)
                    return tmp_path
            except Exception:
                pass
        suffix = ".webp" if "webp" in mime_low else (".jpg" if "jpeg" in mime_low or "jpg" in mime_low else ".png")
        fd, tmp_name = tempfile.mkstemp(suffix=suffix, prefix=prefix, dir=target_dir)
        os.close(fd)
        tmp_path = Path(tmp_name)
        tmp_path.write_bytes(raw_bytes)
        return tmp_path

    def _attach_frame_slot_if_present(
        self,
        ws_url: str,
        b64_data: str,
        mime: str,
        *,
        slot_kind: str = "start",
        defer_cleanup_files: list[Path] | None = None,
    ) -> bool:
        """Attach Start Frame ('Bắt đầu') or End Frame ('Kết thúc') in Frames-to-Video ('Khung hình') mode."""
        clean_b64 = str(b64_data or "").strip()
        if not clean_b64:
            return False
        raw_bytes = base64.b64decode(clean_b64)
        tmp_path = self._write_compact_upload_file(
            raw_bytes,
            mime,
            f"mm_flow_{slot_kind}_",
            tmp_dir=self.data_root / "tmp",
        )
        if defer_cleanup_files is not None:
            defer_cleanup_files.append(tmp_path)
        try:
            prev_imgs = int(
                _eval_js(
                    ws_url,
                    r"(() => document.querySelectorAll('flow-ingredient-bar img, flow-image-ingredient-chip img, flow-base-prompt-box img').length)()",
                )
                or 0
            )
            label_re = r"kết thúc|end" if slot_kind == "end" else r"bắt đầu|start"
            chip_xy = _eval_js(
                ws_url,
                f"""(() => {{
                  const b = Array.from(document.querySelectorAll('flow-ingredient-bar button.empty-chip, flow-base-prompt-box button.empty-chip')).find(x =>
                    x.offsetParent !== null && /{label_re}/i.test((x.innerText || '').trim())
                  );
                  if (!b) return null;
                  const r = b.getBoundingClientRect();
                  return {{ x: r.left + r.width / 2, y: r.top + r.height / 2 }};
                }})()""",
            )
            if not (isinstance(chip_xy, dict) and chip_xy.get("x")):
                return False

            _eval_js(
                ws_url,
                r"""(() => {
                  if (!window.__mmOrigFileClick) {
                    window.__mmOrigFileClick = HTMLInputElement.prototype.click;
                    HTMLInputElement.prototype.click = function() {
                      if (this && this.type === 'file' && window.__mmSuppressDialogUntil > Date.now()) {
                        window.__mmCapturedFileInput = this;
                        return;
                      }
                      return window.__mmOrigFileClick.apply(this, arguments);
                    };
                  }
                  window.__mmSuppressDialogUntil = Date.now() + 10000;
                  window.__mmCapturedFileInput = null;
                })()""",
            )
            _trusted_click_xy(ws_url, chip_xy["x"], chip_xy["y"])
            time.sleep(0.5)
            up_xy = _eval_js(
                ws_url,
                r"""(() => {
                  const el = Array.from(document.querySelectorAll('.cdk-overlay-container button, .cdk-overlay-container [role="menuitem"]')).find(x =>
                    x.offsetParent !== null && /tải nội dung nghe nhìn lên|upload|tải lên/i.test((x.innerText || '') + ' ' + (x.getAttribute('aria-label') || ''))
                  );
                  if (!el) return null;
                  const r = el.getBoundingClientRect();
                  return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                })()""",
            )
            if isinstance(up_xy, dict) and up_xy.get("x"):
                _trusted_click_xy(ws_url, up_xy["x"], up_xy["y"])
                time.sleep(0.45)

            if not _set_file_input_files_reliable(ws_url, tmp_path):
                return False
            ok_ins = self._complete_picker_upload_and_insert(ws_url, tmp_path.name, prev_imgs)
            # Wait up to 4s for background chip upload stream to finalize cleanly
            for _ in range(8):
                time.sleep(0.45)
                st = _eval_js(
                    ws_url,
                    r"""(() => {
                      const bar = document.querySelector('flow-ingredient-bar, flow-base-prompt-box');
                      const txt = bar ? (bar.innerText || '').toLowerCase() : '';
                      const spin = Boolean(bar && bar.querySelector('mat-progress-spinner, [role="progressbar"]'));
                      return { err: txt.includes('error'), spin };
                    })()""",
                )
                if isinstance(st, dict) and not st.get("spin"):
                    break
            return ok_ins
        finally:
            if defer_cleanup_files is None:
                tmp_path.unlink(missing_ok=True)

    def _attach_ingredient_if_present(
        self,
        ws_url: str,
        job: dict[str, Any],
        *,
        defer_cleanup_files: list[Path] | None = None,
    ) -> None:
        raw_list = job.get("ingredients_b64")
        items: list[dict[str, Any]] = []
        if isinstance(raw_list, list) and raw_list:
            items = [
                it
                for it in raw_list[:3]
                if isinstance(it, dict) and str(it.get("ingredient_b64") or "").strip()
            ]
        elif str(job.get("ingredient_b64") or "").strip():
            items = [
                {
                    "ingredient_b64": job.get("ingredient_b64"),
                    "ingredient_mime": job.get("ingredient_mime") or "image/png",
                    "ingredient_name": job.get("ingredient_name") or "character_ref.png",
                }
            ]
        if not items:
            return

        tmp_files: list[Path] = []
        try:
            for item in items:
                b64_data = str(item.get("ingredient_b64") or "").strip()
                if not b64_data:
                    continue
                mime = str(item.get("ingredient_mime") or "image/png").lower()
                raw_bytes = base64.b64decode(b64_data)
                tmp_path = self._write_compact_upload_file(
                    raw_bytes,
                    mime,
                    "mm_flow_ing_",
                    tmp_dir=self.data_root / "tmp",
                )
                tmp_files.append(tmp_path)
                if defer_cleanup_files is not None:
                    defer_cleanup_files.append(tmp_path)

                # Intercept file input click in page so OS dialog never opens, then setFileInputFiles via CDP DOM!
                _eval_js(
                    ws_url,
                    r"""(() => {
                      if (!window.__mmOrigFileClick) {
                        window.__mmOrigFileClick = HTMLInputElement.prototype.click;
                        HTMLInputElement.prototype.click = function() {
                          if (this && this.type === 'file' && window.__mmSuppressDialogUntil > Date.now()) {
                            window.__mmCapturedFileInput = this;
                            return;
                          }
                          return window.__mmOrigFileClick.apply(this, arguments);
                        };
                      }
                      window.__mmSuppressDialogUntil = Date.now() + 6000;
                      window.__mmCapturedFileInput = null;
                    })()""",
                )
                prev_imgs = int(
                    _eval_js(
                        ws_url,
                        r"(() => document.querySelectorAll('flow-ingredient-bar img, flow-image-ingredient-chip img, flow-base-prompt-box img').length)()",
                    )
                    or 0
                )
                add_xy = _eval_js(
                    ws_url,
                    r"""(() => {
                      const b = Array.from(document.querySelectorAll('button')).find(x => (x.getAttribute('aria-label') || '').includes('Thêm thành phần vào ô nhập') && x.offsetParent !== null);
                      if (!b) return null;
                      const r = b.getBoundingClientRect();
                      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                    })()""",
                )
                if add_xy:
                    _trusted_click_xy(ws_url, add_xy["x"], add_xy["y"])
                    time.sleep(0.5)
                    up_xy = _eval_js(
                        ws_url,
                        r"""(() => {
                          const el = Array.from(document.querySelectorAll('.cdk-overlay-container button, .cdk-overlay-container [role="menuitem"]')).find(x => /tải nội dung nghe nhìn lên|upload|tải lên/i.test((x.innerText || '') + ' ' + (x.getAttribute('aria-label') || '')));
                          if (!el) return null;
                          const r = el.getBoundingClientRect();
                          return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                        })()""",
                    )
                    if up_xy:
                        _trusted_click_xy(ws_url, up_xy["x"], up_xy["y"])
                        time.sleep(0.5)

                obj_res = cdp_call(
                    ws_url,
                    "Runtime.evaluate",
                    {"expression": "window.__mmCapturedFileInput || document.querySelector('input[type=\"file\"]')"},
                )
                obj_id = obj_res.get("result", {}).get("result", {}).get("objectId")
                attached_ok = False
                if obj_id:
                    cdp_call(ws_url, "DOM.enable", {})
                    set_res = cdp_call(ws_url, "DOM.setFileInputFiles", {"files": [str(tmp_path)], "objectId": obj_id})
                    attached_ok = not isinstance(set_res, dict) or ("error" not in set_res)
                if not attached_ok and cdp_call is _ORIG_CDP_CALL:
                    attached_ok = _set_file_input_files_reliable(ws_url, tmp_path)
                if attached_ok and add_xy:
                    self._complete_picker_upload_and_insert(ws_url, tmp_path.name, prev_imgs)
                else:
                    time.sleep(1.0)
        except Exception:
            pass
        finally:
            if defer_cleanup_files is None:
                for tmp_path in tmp_files:
                    tmp_path.unlink(missing_ok=True)

    def _harvest_tile_image(self, ws_url: str, img_src: str | None = None) -> bytes:
        """Harvest lossless generated image bytes from flow-image-tile via fetch, canvas export, or cookie urllib."""
        data_url = _eval_js(
            ws_url,
            f"""(async () => {{
              const imgs = Array.from(document.querySelectorAll('flow-image-tile img.image, flow-image-tile img')).filter(i => i.src && !i.closest('flow-pending-tile'));
              const target = {json.dumps(img_src)} ? imgs.find(i => i.src === {json.dumps(img_src)}) : imgs[0];
              if (!target || !target.src) return '';
              try {{
                const resp = await fetch(target.src, {{ credentials: 'include' }});
                if (resp.ok) {{
                  const blob = await resp.blob();
                  return await new Promise((resolve) => {{
                    const fr = new FileReader();
                    fr.onloadend = () => resolve(String(fr.result || ''));
                    fr.readAsDataURL(blob);
                  }});
                }}
              }} catch (e) {{}}
              try {{
                const c = document.createElement('canvas');
                c.width = target.naturalWidth || target.width || 1280;
                c.height = target.naturalHeight || target.height || 720;
                c.getContext('2d').drawImage(target, 0, 0);
                return c.toDataURL('image/png');
              }} catch (e2) {{
                return '';
              }}
            }})()""",
            timeout=30.0,
        )
        text = str(data_url or "").strip()
        if text and "," in text:
            raw = base64.b64decode(text.split(",", 1)[1])
            if len(raw) > 1024:
                return raw
        return b""

    def _harvest_tile_mp4(self, ws_url: str, thumb_src: str | None = None) -> bytes:
        try:
            cdp_call(ws_url, "Page.bringToFront", {})
        except Exception:
            pass
        project_url = str(_eval_js(ws_url, "location.href") or "")
        xy = _eval_js(
            ws_url,
            f"""(() => {{
              const imgs = Array.from(document.querySelectorAll('flow-video-tile img.thumbnail, flow-video-tile img'));
              const targetImg = {json.dumps(thumb_src)} ? imgs.find(i => i.src === {json.dumps(thumb_src)}) : imgs[0];
              const tile = targetImg ? targetImg.closest('flow-video-tile') : document.querySelector('flow-video-tile');
              const clickEl = targetImg || tile;
              if (!clickEl) return null;
              clickEl.scrollIntoView({{ block: 'center' }});
              const r = clickEl.getBoundingClientRect();
              return {{ x: r.left + r.width / 2, y: r.top + r.height / 2 }};
            }})()""",
        )
        if not xy:
            return b""
        _trusted_click_xy(ws_url, xy["x"], xy["y"])
        v_url = ""
        for poll in range(20):
            time.sleep(0.6)
            tab = _find_flow_tab(self.cdp_port)
            if not tab:
                break
            ws_url = str(tab["webSocketDebuggerUrl"])
            v_url = str(
                _eval_js(
                    ws_url,
                    r"""(() => {
                      const vs = Array.from(document.querySelectorAll('video'));
                      const urls = vs.map(v => {
                        const s = v.querySelector('source');
                        return v.currentSrc || v.src || (s ? s.src : '') || '';
                      }).filter(Boolean);
                      const cdn = urls.find(u => u.includes('flow-content.google'));
                      if (cdn) return cdn;
                      return urls.find(u => u.startsWith('blob:')) || urls.find(u => u.startsWith('https://')) || '';
                    })()""",
                )
                or ""
            )
            if v_url.startswith(("https://", "blob:")) and "flow-content.google" in v_url:
                break
            if poll >= 6 and v_url.startswith("blob:"):
                break
            if poll in (4, 10):
                _eval_js(
                    ws_url,
                    f"""(() => {{
                      const imgs = Array.from(document.querySelectorAll('flow-video-tile img.thumbnail, flow-video-tile img'));
                      const targetImg = {json.dumps(thumb_src)} ? imgs.find(i => i.src === {json.dumps(thumb_src)}) : imgs[0];
                      const tile = targetImg ? targetImg.closest('flow-video-tile') : document.querySelector('flow-video-tile');
                      const el = targetImg || (tile ? tile.querySelector('video, img') : null) || tile;
                      if (el) el.click();
                    }})()""",
                    user_gesture=True,
                )
        if not v_url:
            return b""
        data = b""
        if "flow-content.google" in v_url:
            req = urllib.request.Request(v_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
        if len(data) <= 4096:
            # Prefer cookie-authenticated in-page fetch for blob:/same-origin URLs, fallback to urllib
            in_page_b64 = _eval_js(
                ws_url,
                f"""(async () => {{
                  try {{
                    const r = await fetch({json.dumps(v_url)}, {{ credentials: 'include' }});
                    if (!r.ok) return '';
                    const b = await r.blob();
                    return await new Promise((resolve) => {{
                      const fr = new FileReader();
                      fr.onloadend = () => resolve(String(fr.result || ''));
                      fr.readAsDataURL(b);
                    }});
                  }} catch (e) {{
                    return '';
                  }}
                }})()""",
                timeout=45.0,
            )
            if isinstance(in_page_b64, str) and "," in in_page_b64:
                try:
                    data = base64.b64decode(in_page_b64.split(",", 1)[1])
                except Exception:
                    data = b""
        if len(data) <= 4096 and v_url.startswith("https://"):
            req = urllib.request.Request(v_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                data = resp.read()
        cur_href = str(_eval_js(ws_url, "location.href") or "")
        back_res = _eval_js(
            ws_url,
            r"(() => { const b = Array.from(document.querySelectorAll('button')).find(x => x.offsetParent !== null && /quay lại|back|arrow_back/i.test((x.getAttribute('aria-label') || '') + ' ' + (x.innerText || ''))); if (b) { b.click(); return 'clicked'; } if (/\/(edit|asset|video)\//.test(location.pathname)) { window.history.back(); return 'history_back'; } return 'stay'; })()",
            user_gesture=True,
        )
        if back_res == "stay" and ("/edit/" in cur_href or "/asset/" in cur_href) and "/project/" in project_url:
            cdp_call(ws_url, "Page.navigate", {"url": project_url})
        time.sleep(1.0)
        return data if len(data) > 4096 else b""

    def _handle_job(self, job: dict[str, Any], ws_url: str) -> None:
        jid = str(job["job_id"])
        jtype = str(job.get("job_type") or "generate").lower()
        self._active_job_id = jid
        job_temp_files: list[Path] = []
        try:
            if jtype == "inspect_dom":
                snap = _eval_js(
                    ws_url,
                    r"""(() => {
                      const pm = document.querySelector('div.ProseMirror');
                      const tiles = document.querySelectorAll('flow-video-tile');
                      const vids = document.querySelectorAll('video');
                      const btns = Array.from(document.querySelectorAll('button, [role="button"], [role="radio"]')).filter(b => b.offsetParent !== null).slice(0, 30).map(b => ({
                        text: (b.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60),
                        aria: (b.getAttribute('aria-label') || '').slice(0, 60)
                      }));
                      return {
                        url: location.href,
                        title: document.title,
                        prompt_found: Boolean(pm && pm.offsetParent !== null),
                        composerTag: pm ? 'ProseMirror' : None,
                        video_element_count: vids.length,
                        play_trigger_count: tiles.length,
                        captured_main_urls: [],
                        buttons: btns
                      };
                    })()""".replace("None", "null"),
                )
                self.bridge.record_result({"job_id": jid, "slot_id": self.slot_id, "ok": True, "meta": snap or {}})
                return

            if jtype == "harvest_latest":
                mp4_bytes = self._harvest_tile_mp4(ws_url, None)
                if mp4_bytes:
                    self.bridge.record_result(
                        {
                            "job_id": jid,
                            "slot_id": self.slot_id,
                            "ok": True,
                            "video_b64": base64.b64encode(mp4_bytes).decode("ascii"),
                        }
                    )
                else:
                    self.bridge.record_result(
                        {"job_id": jid, "slot_id": self.slot_id, "ok": False, "error": "no_video_tile_found"}
                    )
                return

            if jtype == "switch_account":
                target_idx = int(job.get("target_authuser_index") or 0)
                sw_res = switch_account_via_cdp(
                    self.cdp_port,
                    target_idx,
                    slot_id=self.slot_id,
                    bridge_port=getattr(self.bridge, "port", 5695),
                    timeout_sec=min(25.0, float(job.get("timeout_sec") or 20.0)),
                )
                self.bridge.record_result(
                    {
                        "job_id": jid,
                        "slot_id": self.slot_id,
                        "ok": bool(sw_res.get("ok")),
                        "status": "ok" if sw_res.get("ok") else "error",
                        "active_authuser_index": sw_res.get("active_authuser_index"),
                        "credits_remaining": sw_res.get("credits_remaining"),
                        "watermark_forced": sw_res.get("watermark_forced"),
                        "error": str(sw_res.get("error") or ""),
                    }
                )
                return

            if jtype == "inspect_composer_modes":
                ws_url = self._ensure_inside_project(ws_url)
                self._ensure_direct_studio_mode(ws_url)
                mode_check = self._select_flow_composer_mode(
                    ws_url,
                    str(job.get("flow_job_mode") or "frames_to_video"),
                    aspect_ratio=str(job.get("aspect_ratio") or "16:9"),
                )
                self.bridge.record_result(
                    {"job_id": jid, "slot_id": self.slot_id, "ok": True, "meta": mode_check}
                )
                return

            ws_url = self._ensure_inside_project(ws_url)
            flow_job_mode = str(
                job.get("flow_job_mode")
                or (
                    "create_image"
                    if jtype in ("generate_image", "create_image")
                    else ("frames_to_video" if jtype == "frames_to_video" else "ingredients_to_video")
                )
            ).strip().lower()
            is_image_job = (jtype in ("generate_image", "create_image")) or (flow_job_mode == "create_image")

            # Drain any leftover in-flight pending tile before starting a new composer job
            t_drain = time.monotonic() + 45.0
            while time.monotonic() < t_drain and not self._stop_evt.is_set():
                pend_pre = int(
                    _eval_js(ws_url, r"(() => document.querySelectorAll('flow-pending-tile').length)()") or 0
                )
                if pend_pre == 0:
                    break
                time.sleep(1.5)

            self._clear_composer_first(ws_url)
            self._select_flow_composer_mode(
                ws_url,
                "create_image" if is_image_job else flow_job_mode,
                aspect_ratio=str(job.get("aspect_ratio") or "16:9"),
                model_mode=str(job.get("model_mode") or "veo_fast"),
                duration_sec=float(job.get("duration_sec") or 4.5),
            )
            self._clear_composer_first(ws_url)

            if not is_image_job and flow_job_mode == "frames_to_video":
                start_b64 = str(job.get("start_frame_b64") or job.get("ingredient_b64") or "").strip()
                start_mime = str(job.get("start_frame_mime") or job.get("ingredient_mime") or "image/png")
                if start_b64:
                    self._attach_frame_slot_if_present(
                        ws_url, start_b64, start_mime, slot_kind="start", defer_cleanup_files=job_temp_files
                    )
                end_b64 = str(job.get("end_frame_b64") or "").strip()
                end_mime = str(job.get("end_frame_mime") or "image/png")
                if end_b64:
                    self._attach_frame_slot_if_present(
                        ws_url, end_b64, end_mime, slot_kind="end", defer_cleanup_files=job_temp_files
                    )
            else:
                self._attach_ingredient_if_present(ws_url, job, defer_cleanup_files=job_temp_files)

            prep = _eval_js(
                ws_url,
                r"""(async () => {
                  const pm = document.querySelector('flow-base-prompt-box div.ProseMirror, div.ProseMirror');
                  if (!pm || pm.offsetParent === null) return null;
                  pm.focus();
                  const r = pm.getBoundingClientRect();
                  return { x: r.left + 24, y: r.top + 10 };
                })()""",
                user_gesture=True,
            )
            if not prep:
                self.bridge.record_result(
                    {"job_id": jid, "slot_id": self.slot_id, "ok": False, "error": "prosemirror_not_found"}
                )
                return

            _trusted_click_xy(ws_url, prep["x"], prep["y"])
            time.sleep(0.15)
            cdp_call(ws_url, "Input.insertText", {"text": str(job.get("prompt") or "")})

            # Poll up to 12s until ingredient/frame upload spinners clear AND 'Bắt đầu tạo' button becomes enabled
            send_xy = None
            for _ in range(24):
                time.sleep(0.45)
                send_xy = _eval_js(
                    ws_url,
                    r"""(() => {
                      const box = document.querySelector('flow-base-prompt-box') || document;
                      const busy = box.querySelector('mat-progress-spinner, mat-spinner, [role="progressbar"]');
                      if (busy && busy.offsetParent !== null) return null;
                      const b = Array.from(document.querySelectorAll('flow-base-prompt-box button, button')).find(x =>
                        x.offsetParent !== null &&
                        ['Bắt đầu tạo', 'Generate', 'Create'].includes(x.getAttribute('aria-label') || '') &&
                        !x.disabled &&
                        x.getAttribute('aria-disabled') !== 'true'
                      );
                      if (!b) return null;
                      const r = b.getBoundingClientRect();
                      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                    })()""",
                )
                if send_xy:
                    break

            # Clear any leftover failed 'Không thành công' error tiles before snapshotting gallery
            _eval_js(
                ws_url,
                r"""(() => {
                  const tiles = Array.from(document.querySelectorAll('flow-video-tile, flow-image-tile'));
                  for (const t of tiles) {
                    const txt = (t.innerText || '');
                    if (/không thành công|lợi ích của các nhà cung cấp|unable to generate|couldn't generate/i.test(txt)) {
                      const delBtn = Array.from(t.querySelectorAll('button')).find(b => (b.innerText || '').includes('delete_forever'));
                      if (delBtn) { try { delBtn.click(); } catch (e) {} }
                    }
                  }
                })()""",
                user_gesture=True,
            )
            # Snapshot existing tiles AFTER ingredient/frame uploads have completely settled in the workspace gallery!
            prev_img_cnt = -1
            before_images: set[str] = set()
            for _ in range(5):
                time.sleep(0.55)
                cur_set = set(
                    _eval_js(
                        ws_url,
                        r"(() => Array.from(document.querySelectorAll('flow-image-tile img.image, flow-image-tile img')).filter(i => !i.closest('flow-pending-tile')).map(i => i.src).filter(Boolean))()",
                    )
                    or []
                )
                before_images |= cur_set
                if len(cur_set) == prev_img_cnt:
                    break
                prev_img_cnt = len(cur_set)
            before_thumbs = set(
                _eval_js(
                    ws_url,
                    r"(() => Array.from(document.querySelectorAll('flow-video-tile img.thumbnail')).map(i => i.src).filter(Boolean))()",
                )
                or []
            )

            if send_xy:
                try:
                    cdp_call(ws_url, "Page.bringToFront", {})
                except Exception:
                    pass
                _trusted_click_xy(ws_url, send_xy["x"], send_xy["y"])
                time.sleep(0.5)
            # Poll up to 1.5s for pending tile OR cleared prompt before fallback Enter (prevents double-submit)
            pending_check = 0
            rem_chars = 0
            for _ in range(5):
                sub_st = _eval_js(
                    ws_url,
                    r"""(() => {
                      const pm = document.querySelector('flow-base-prompt-box div.ProseMirror, div.ProseMirror');
                      const chars = pm ? (pm.innerText || '').trim().length : 0;
                      const pending = document.querySelectorAll('flow-pending-tile').length;
                      return { chars, pending };
                    })()""",
                ) or {}
                pending_check = int(sub_st.get("pending") or 0)
                rem_chars = int(sub_st.get("chars") or 0)
                if pending_check > 0 or rem_chars <= 10:
                    break
                time.sleep(0.3)
            if pending_check == 0 and rem_chars > 10:
                _trusted_press_enter(ws_url)

            submit_ts = time.monotonic()
            saw_pending = False

            deadline = time.monotonic() + max(60.0, float(job.get("timeout_sec") or 300.0))
            last_hb = 0.0
            while time.monotonic() < deadline and not self._stop_evt.is_set():
                time.sleep(2.0)
                tab = _find_flow_tab(self.cdp_port)
                if not tab:
                    continue
                ws_url = str(tab["webSocketDebuggerUrl"])

                if (time.monotonic() - last_hb) >= 5.0:
                    last_hb = time.monotonic()
                    try:
                        _eval_js(
                            ws_url,
                            "(() => { const ts = String(Date.now()); document.documentElement.dataset.mmCdpDriverTs = ts; try { sessionStorage.setItem('mmCdpDriverTs', ts); } catch (e) {} })()",
                        )
                    except Exception:
                        pass
                    self.bridge.record_heartbeat(
                        self.slot_id,
                        paused=False,
                        job_id=jid,
                        tab_url=str(tab.get("url") or ""),
                        tab_title=str(tab.get("title") or ""),
                        generating=True,
                        browser_id="msedge",
                        dispatch_next=False,
                        driver_source="cdp_driver",
                    )

                # Auto-click 'Luôn phê duyệt trong dự án' / 'Phê duyệt' if Creative Agent gate ever appears
                gate_xy = _eval_js(
                    ws_url,
                    r"""(() => {
                      const all = Array.from(document.querySelectorAll('button, [role="button"], [role="radio"], .option-row')).filter(el => el.offsetParent !== null && el.getAttribute('aria-disabled') !== 'true');
                      for (const el of all) {
                        const t = ((el.getAttribute('aria-label') || '') + ' ' + (el.innerText || '')).replace(/\b(check|close)\b/gi, '').replace(/[✓✔✕✖]/g, '').replace(/\s+/g, ' ').trim();
                        if (/luôn phê duyệt trong dự án|always approve in project/i.test(t)) {
                          el.scrollIntoView({ block: 'nearest' });
                          const r = el.getBoundingClientRect();
                          if (r.width > 10 && r.height > 10) return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                        }
                      }
                      for (const el of all) {
                        const t = ((el.getAttribute('aria-label') || '') + ' ' + (el.innerText || '')).replace(/\b(check|close)\b/gi, '').replace(/[✓✔✕✖]/g, '').replace(/\s+/g, ' ').trim();
                        if (/^(phê duyệt|approve)$/i.test(t)) {
                          el.scrollIntoView({ block: 'nearest' });
                          const r = el.getBoundingClientRect();
                          if (r.width > 10 && r.height > 10) return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
                        }
                      }
                      return null;
                    })()""",
                )
                if gate_xy:
                    _trusted_click_xy(ws_url, gate_xy["x"], gate_xy["y"])
                    time.sleep(1.2)

                pending_now = int(
                    _eval_js(ws_url, r"(() => document.querySelectorAll('flow-pending-tile').length)()") or 0
                )
                if pending_now > 0:
                    saw_pending = True
                    continue
                if not saw_pending and (time.monotonic() - submit_ts) < 4.5:
                    continue

                # Fail fast (<3s instead of 240s) if Google Flow rejected the prompt with an error tile
                err_tile_msg = _eval_js(
                    ws_url,
                    r"""(() => {
                      const tiles = Array.from(document.querySelectorAll('flow-video-tile, flow-image-tile'));
                      for (const t of tiles.slice(0, 3)) {
                        const txt = (t.innerText || '').replace(/\s+/g, ' ').trim();
                        if (/không thành công|lợi ích của các nhà cung cấp|unable to generate|couldn't generate/i.test(txt)) {
                          const delBtn = Array.from(t.querySelectorAll('button')).find(b => (b.innerText || '').includes('delete_forever'));
                          if (delBtn) { try { delBtn.click(); } catch (e) {} }
                          return txt.slice(0, 180);
                        }
                      }
                      return '';
                    })()""",
                    user_gesture=True,
                )
                if isinstance(err_tile_msg, str) and err_tile_msg.strip():
                    self.bridge.record_result(
                        {
                            "job_id": jid,
                            "slot_id": self.slot_id,
                            "ok": False,
                            "error": f"flow_generation_refused: {err_tile_msg.strip()}",
                        }
                    )
                    return

                if is_image_job:
                    cur_imgs = (
                        _eval_js(
                            ws_url,
                            r"(() => Array.from(document.querySelectorAll('flow-image-tile img.image, flow-image-tile img')).filter(i => !i.closest('flow-pending-tile')).map(i => i.src).filter(Boolean))()",
                        )
                        or []
                    )
                    new_imgs = [s for s in cur_imgs if s and s not in before_images]
                    if new_imgs:
                        img_bytes = self._harvest_tile_image(ws_url, new_imgs[0])
                        if img_bytes:
                            self.bridge.record_result(
                                {
                                    "job_id": jid,
                                    "slot_id": self.slot_id,
                                    "ok": True,
                                    "image_b64": base64.b64encode(img_bytes).decode("ascii"),
                                }
                            )
                            return
                else:
                    cur_thumbs = (
                        _eval_js(
                            ws_url,
                            r"(() => Array.from(document.querySelectorAll('flow-video-tile img.thumbnail')).map(i => i.src).filter(Boolean))()",
                        )
                        or []
                    )
                    new_thumbs = [s for s in cur_thumbs if s and s not in before_thumbs]
                    if new_thumbs:
                        mp4_bytes = self._harvest_tile_mp4(ws_url, new_thumbs[0])
                        if mp4_bytes:
                            self.bridge.record_result(
                                {
                                    "job_id": jid,
                                    "slot_id": self.slot_id,
                                    "ok": True,
                                    "video_b64": base64.b64encode(mp4_bytes).decode("ascii"),
                                }
                            )
                            return

            self.bridge.record_result(
                {"job_id": jid, "slot_id": self.slot_id, "ok": False, "error": "cdp_flow_generation_timeout"}
            )
        finally:
            self._active_job_id = None
            for tf in job_temp_files:
                try:
                    tf.unlink(missing_ok=True)
                except OSError:
                    pass

    def _run_loop(self) -> None:
        while not self._stop_evt.is_set():
            try:
                if not self.bridge.is_running:
                    break
                tab = _find_flow_tab(self.cdp_port)
                if tab is not None:
                    ws_live = str(tab["webSocketDebuggerUrl"])
                    try:
                        _eval_js(
                            ws_live,
                            "(() => { const ts = String(Date.now()); document.documentElement.dataset.mmCdpDriverTs = ts; try { sessionStorage.setItem('mmCdpDriverTs', ts); } catch (e) {} })()",
                        )
                    except Exception:
                        pass
                    tab_url = str(tab.get("url") or "")
                    hb = self.bridge.record_heartbeat(
                        self.slot_id,
                        paused=False,
                        job_id=self._active_job_id,
                        tab_url=tab_url,
                        tab_title=str(tab.get("title") or ""),
                        generating=bool(self._active_job_id),
                        browser_id="msedge",
                        active_authuser_index=parse_authuser_from_url(tab_url),
                        dispatch_next=self._active_job_id is None,
                        driver_source="cdp_driver",
                    )
                    job = hb.get("job") if isinstance(hb, dict) else None
                    if isinstance(job, dict) and job.get("job_id") and self._active_job_id is None:
                        self._handle_job(job, str(tab["webSocketDebuggerUrl"]))
                        continue
            except Exception:
                pass
            self._stop_evt.wait(self.poll_sec)


__all__ = [
    "CdpFlowSlotDriver",
    "cdp_call",
    "close_browser_via_cdp",
    "extract_account_status_via_cdp",
    "parse_authuser_from_url",
    "switch_account_via_cdp",
]
