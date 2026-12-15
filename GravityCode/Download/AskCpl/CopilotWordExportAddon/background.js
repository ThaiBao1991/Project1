// ============================================================
// background.js — Service Worker (Giai đoạn 16)
// THAY ĐỔI:
//   [DEBUG] dataUriDownload: log kết quả (OK / FAILED) về popup log area
//           → Người dùng thấy lỗi download ngay trong popup, không cần mở SW console
//   [KEEP]  base64 data URI thay createObjectURL (không hoạt động trong SW MV3)
//   [KEEP]  Stagger: index sau 2s, session sau 4s (tránh Download Manager ứ)
// ============================================================

// ── CSS dùng chung ────────────────────────────────────────────
const DAY_CSS = `
body { font-family: 'Segoe UI', Arial, sans-serif; max-width: 860px; margin: 40px auto; padding: 0 20px; background: #f9f9f9; color: #1a1a1a; }
header { background: #0078d4; color: #fff; padding: 16px 24px; border-radius: 8px; margin-bottom: 24px; }
header h1 { margin: 0; font-size: 1.4em; }
header p { margin: 4px 0 0; font-size: 0.85em; opacity: 0.85; }
.content { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 24px; line-height: 1.7; }
a.back { display: inline-block; margin-top: 20px; color: #0078d4; text-decoration: none; font-size: 0.9em; }
a.back:hover { text-decoration: underline; }
h2, h3 { color: #005a9e; }
code { background: #f0f0f0; padding: 2px 6px; border-radius: 3px; font-size: 0.9em; }
pre { background: #f0f0f0; padding: 12px; border-radius: 6px; overflow-x: auto; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #ddd; padding: 8px 12px; text-align: left; }
th { background: #0078d4; color: #fff; }
tr:nth-child(even) { background: #f5f5f5; }
`.trim();

const INDEX_CSS = `
body { font-family: 'Segoe UI', Arial, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; background: #f9f9f9; color: #1a1a1a; }
header { background: #0078d4; color: #fff; padding: 20px 28px; border-radius: 10px; margin-bottom: 28px; }
header h1 { margin: 0; font-size: 1.6em; }
header p { margin: 6px 0 0; opacity: 0.88; font-size: 0.9em; }
table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
th { background: #0078d4; color: #fff; padding: 12px 16px; text-align: left; }
td { padding: 10px 16px; border-bottom: 1px solid #eee; }
td a { color: #0078d4; text-decoration: none; font-weight: 500; }
td a:hover { text-decoration: underline; }
tr:last-child td { border-bottom: none; }
tr:hover td { background: #f0f6ff; }
.stats { margin-top: 20px; font-size: 0.9em; color: #555; text-align: right; }
.badge { display: inline-block; background: #0078d4; color: #fff; border-radius: 12px; padding: 2px 10px; font-size: 0.8em; margin-left: 8px; }
`.trim();

// ── Escape HTML ───────────────────────────────────────────────
function esc(str) {
    if (!str) return '';
    return String(str).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

// ── Nav Bar (nhúng sẵn, tự nhận biết Day từ tên file) ────────
function getNavBarScript(totalDays) {
    return `<!-- NAV-BAR-V2 -->
<style>
#askcpl-nav{position:fixed;top:0;left:0;right:0;z-index:9999;display:flex;align-items:center;justify-content:space-between;background:linear-gradient(135deg,#0f0c29,#302b63,#24243e);color:#fff;padding:8px 16px;box-shadow:0 2px 12px rgba(0,0,0,.5);font-family:'Segoe UI',Arial,sans-serif;font-size:14px;box-sizing:border-box;height:48px;}
#askcpl-nav button{background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.3);color:#fff;padding:6px 14px;border-radius:6px;cursor:pointer;font-size:15px;transition:background .2s;flex-shrink:0;}
#askcpl-nav button:hover:not([disabled]){background:rgba(255,255,255,.3);}
#askcpl-nav button[disabled]{opacity:.3;cursor:default;}
#askcpl-nav-title{flex:1;text-align:center;cursor:pointer;padding:4px 12px;border-radius:6px;transition:background .2s;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:600;color:#e0d0ff;}
#askcpl-nav-title:hover{background:rgba(255,255,255,.15);}
#askcpl-nav-home{background:rgba(46,160,67,0.3);text-decoration:none;border:1px solid rgba(46,160,67,0.5);color:#fff;padding:6px 12px;border-radius:6px;font-size:14px;transition:background .2s;display:flex;align-items:center;}
#askcpl-nav-home:hover{background:rgba(46,160,67,0.5);}
#askcpl-toc{display:none;position:fixed;top:52px;left:50%;transform:translateX(-50%);background:#1e1e2e;border:1px solid rgba(167,139,250,.3);border-radius:10px;padding:8px 4px;min-width:320px;max-height:400px;overflow-y:auto;z-index:9998;box-shadow:0 8px 32px rgba(0,0,0,.7);}
#askcpl-toc a{display:block;padding:7px 16px;color:#a0a0c0;text-decoration:none;border-radius:6px;margin:1px 4px;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
#askcpl-toc a:hover{background:rgba(167,139,250,.15);color:#e0d0ff;}
#askcpl-toc a.cur{background:linear-gradient(90deg,#7c3aed,#4f46e5)!important;color:#fff!important;font-weight:bold;}
body{padding-top:52px!important;}
</style>
<div id="askcpl-nav">
  <button id="nav-prev" onclick="askcplNav(-1)">&#9664; Prev</button>
  <a id="askcpl-nav-home" href="index.html" title="Quay lại Menu Tổng">🏠 Menu</a>
  <span id="askcpl-nav-title" onclick="askcplToggleToc()" title="Click xem Muc Luc">Day ... &#9660;</span>
  <button id="nav-next" onclick="askcplNav(1)">Next &#9654;</button>
</div>
<div id="askcpl-toc"></div>
<script>
(function(){
  var MAX_DAYS = ${totalDays};
  // Tu doc so Day tu URL hien tai
  var m = window.location.pathname.match(/day_(\\d+)\\.html/i)
       || window.location.href.match(/day_(\\d+)\\.html/i);
  var cur = m ? parseInt(m[1]) : 0;
  if(!cur) return;

  // Cap nhat title
  document.getElementById('askcpl-nav-title').textContent = 'Day ' + cur + ' \u25bc';
  
  // Cap nhat link nut Home
  document.getElementById('askcpl-nav-home').href = 'index.html#day-' + cur;

  // Prev/Next
  if(cur <= 1) document.getElementById('nav-prev').disabled = true;
  if(cur >= MAX_DAYS) document.getElementById('nav-next').disabled = true;
  
  window.askcplNav = function(d){
    var n = cur + d;
    if(n < 1 || n > MAX_DAYS) return;
    window.location.href = 'day_' + n + '.html';
  };

  // TOC: tu tao danh sach +-10 ngay (capped tai MAX_DAYS)
  var toc = document.getElementById('askcpl-toc');
  window.askcplToggleToc = function(){
    if(toc.style.display === 'block'){ toc.style.display='none'; return; }
    if(!toc.innerHTML){
      var html = '';
      var lo = Math.max(1, cur-10), hi = Math.min(MAX_DAYS, cur+10);
      for(var i=lo; i<=hi; i++){
        var cls = (i===cur) ? 'cur' : '';
        var mark = (i===cur) ? ' \u2190 Hom nay' : '';
        html += '<a class="'+cls+'" href="day_'+i+'.html">Day '+i+mark+'</a>';
      }
      toc.innerHTML = html;
    }
    toc.style.display = 'block';
    var c = toc.querySelector('.cur');
    if(c) c.scrollIntoView({block:'center'});
  };

  document.addEventListener('click', function(e){
    var nav=document.getElementById('askcpl-nav');
    if(!nav.contains(e.target) && !toc.contains(e.target)){
      toc.style.display='none';
    }
  });
  document.addEventListener('keydown', function(e){
    if(e.target.tagName==='INPUT'||e.target.tagName==='TEXTAREA') return;
    if(e.key==='ArrowLeft') askcplNav(-1);
    if(e.key==='ArrowRight') askcplNav(1);
    if(e.key==='Escape') toc.style.display='none';
  });
})();
</script>
<!-- END-NAV-BAR-V2 -->`;
}

// ── Build HTML 1 ngày học ─────────────────────────────────────
function buildDayHtml(rawContent, dayLabel, agentName, timestamp, totalDays) {
    return `<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${esc(dayLabel)} — ${esc(agentName)}</title>
  <style>${DAY_CSS}</style>
</head>
<body>
  <header>
    <h1>${esc(dayLabel)}</h1>
    <p>Agent: ${esc(agentName)} &nbsp;|&nbsp; Lưu lúc: ${esc(timestamp)}</p>
  </header>
  <div class="content">${rawContent}</div>
  <a class="back" href="index.html">← Quay lại danh sách</a>
${getNavBarScript(totalDays || 9999)}
</body>
</html>`;
}

// ── Build index.html ──────────────────────────────────────────
function buildIndexHtml(agentName, folderName, days, timestamp) {
    const rows = (days || []).map(item => {
      const dayNum = String(item.day).replace(/[^0-9]/g, '');
      return `
      <tr id="day-${dayNum}">
        <td><a href="${esc(item.filename.split('/').pop())}" target="_blank">${esc(item.day)}</a></td>
        <td>${item.timestamp ? new Date(item.timestamp).toLocaleString('vi-VN') : ''}</td>
      </tr>`;
    }).join('');

    return `<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${esc(agentName)} — Tổng hợp khóa học</title>
  <style>${INDEX_CSS}</style>
</head>
<body>
  <header>
    <h1>&#128218; ${esc(agentName)}</h1>
    <p>Tổng số bài: <strong>${days.length}</strong> &nbsp;|&nbsp; Cập nhật: ${esc(timestamp)}</p>
  </header>
  <table>
    <thead><tr><th>Bài học</th><th>Thời gian lưu</th></tr></thead>
    <tbody>${rows}</tbody>
  </table>
  <p class="stats">Folder: <code>${esc(folderName)}/</code> <span class="badge">${days.length} bài</span></p>
</body>
</html>`;
}

// ── Xử lý lỗi Edge/Firefox lờ đi thư mục khi dùng data: URI ──────────
const pendingDownloads = new Map();

chrome.downloads.onDeterminingFilename.addListener((item, suggest) => {
    if (pendingDownloads.has(item.url)) {
        const fileInfo = pendingDownloads.get(item.url);
        suggest({ filename: fileInfo.filename, conflictAction: fileInfo.conflictAction || "overwrite" });
        pendingDownloads.delete(item.url);
        return true; // Bắt buộc nếu muốn ghi đè
    }
});

// ── dataUriDownload — base64 data URI ─────────────────────────
// Lý do dùng base64 thay Blob:
//   URL.createObjectURL() KHÔNG tồn tại trong Service Worker MV3
//   → Silent fail, download không có gì xảy ra
// base64 data URI hoạt động 100% trong SW.
//
// [DEBUG] Giai đoạn 16: Log kết quả (OK/FAILED) về popup log area
//         Người dùng thấy lỗi ngay mà không cần mở SW console
function dataUriDownload(content, mimeType, filename, conflictAction = "overwrite") {
    // UTF-8 → Uint8Array → binary string (chunk 8192) → btoa
    const bytes = new TextEncoder().encode(content);
    let binary = '';
    const CHUNK = 8192;
    for (let i = 0; i < bytes.length; i += CHUNK) {
        binary += String.fromCharCode.apply(null, bytes.subarray(i, i + CHUNK));
    }
    const base64  = btoa(binary);
    const dataUri = `data:${mimeType};base64,${base64}`;

    console.debug(`[BG] Downloading: ${filename} (${bytes.length} bytes → ${base64.length} base64 chars)`);

    // Lưu tạm vào Map để onDeterminingFilename có thể ép trình duyệt dùng đúng tên file và folder
    pendingDownloads.set(dataUri, { filename, conflictAction });

    chrome.downloads.download(
        { url: dataUri, filename, saveAs: false, conflictAction },
        (downloadId) => {
            if (chrome.runtime.lastError) {
                const errMsg = chrome.runtime.lastError.message;
                console.error("[BG] FAILED:", errMsg, "->", filename);
                pendingDownloads.delete(dataUri); // Xóa khỏi bộ nhớ nếu lỗi
                // [DEBUG] Gửi lỗi về popup log area để user thấy
                chrome.runtime.sendMessage({
                    action: "add_log",
                    text: `❌ Download FAILED: ${filename}\n   Lỗi: ${errMsg}`
                }).catch(() => {});
            } else {
                console.debug("[BG] OK, ID:", downloadId, "->", filename);
                // Dọn rác bộ nhớ dự phòng trường hợp sự kiện bị nghẽn
                setTimeout(() => pendingDownloads.delete(dataUri), 10000);
                // [DEBUG] Xác nhận OK về popup
                chrome.runtime.sendMessage({
                    action: "add_log",
                    text: `✅ Download OK: ${filename} (ID: ${downloadId})`
                }).catch(() => {});
            }
        }
    );
}

// ── Bridge 0-API Keepalive Port + chrome.alarms + Crash Watchdog (Aw, Snap! OOM) ──
const bridgeKeepAlivePorts = new Set();
const BRIDGE_ALARM_NAME = "askcpl_bridge_keepalive";
const BRIDGE_TABS_KEY = "askcpl_bridge_tabs";
const BRIDGE_STICKY_KEY = "askcpl_bridge_sticky";
const CRASH_MAX_RECOVERIES = 5;
const CRASH_WINDOW_MS = 15 * 60 * 1000;
const CRASH_BACKOFF_MS = [1500, 4000, 8000, 12000, 18000];

// Giữ nguyên chính xác tiền tố tài khoản Google (/u/9/) và tham số (?hl=vi&pageId=none) khi reset về chat sạch.
// VD: https://gemini.google.com/u/9/app/5aefe70df44297a5?hl=vi&pageId=none
//  -> https://gemini.google.com/u/9/app?hl=vi&pageId=none (KHÔNG rơi về account đầu /app!)
function buildAccountPreservingResetUrl(rawUrl, platform) {
    const str = String(rawUrl || "").trim();
    if (!str) return "";
    try {
        const u = new URL(str);
        const host = (u.hostname || "").toLowerCase();
        const plat = String(platform || "").toLowerCase();
        const isGemini = plat === "gemini" || host.includes("gemini.google") || /^\/(?:u\/\d+\/)?(?:app|gem)(?:\/|$)/i.test(u.pathname);
        if (isGemini) {
            const gemMatch = u.pathname.match(/^(\/u\/\d+)?\/gem\/([^/?#]+)(?:\/.*)?$/i);
            if (gemMatch) {
                return `${u.origin}${gemMatch[1] || ""}/gem/${gemMatch[2]}${u.search || ""}`;
            }
            const appMatch = u.pathname.match(/^(\/u\/\d+)?\/app(?:\/.*)?$/i);
            if (appMatch) {
                return `${u.origin}${appMatch[1] || ""}/app${u.search || ""}`;
            }
            const uOnly = u.pathname.match(/^(\/u\/\d+)(?:\/.*)?$/i);
            if (uOnly) {
                return `${u.origin}${uOnly[1]}/app${u.search || ""}`;
            }
            return `${u.origin}${u.pathname}${u.search || ""}`;
        }
        if (plat === "grok" || host === "grok.com" || host.endsWith(".grok.com") || host.includes("x.com")) {
            // Bắt buộc xóa sạch ?rid=... của Grok để không bị redirect ngược lại phòng chat cũ!
            if (host.includes("x.com")) return `${u.origin}/i/grok`;
            return `${u.origin}/`;
        }
        if (plat === "chatgpt" || host.includes("chatgpt") || host.includes("chat.openai")) {
            return `${u.origin}/`;
        }
        if (plat === "claude" || host.includes("claude.ai")) {
            return `${u.origin}/new`;
        }
        if (plat === "aistudio" || host.includes("aistudio.google")) {
            return `${u.origin}/prompts/new_chat`;
        }
        if (plat === "qwen" || host.includes("qwen.ai")) {
            return `${u.origin}/`;
        }
        if (plat === "deepseek" || host.includes("deepseek.com")) {
            return `${u.origin}/`;
        }
        if (plat === "perplexity" || host.includes("perplexity.ai")) {
            return `${u.origin}/`;
        }
        return `${u.origin}${u.pathname}${u.search || ""}`;
    } catch (e) {
        return str;
    }
}

let _bridgeStorageMutex = Promise.resolve();
let _focusLockOwnerTabId = null;
let _focusLockUntilTs = 0;

function tryAcquireTabFocusLock(tid, holdMs = 8000) {
    const now = Date.now();
    // Do not steal focus if another active worker tab is currently running or holding the focus lock
    if (_focusLockOwnerTabId && _focusLockOwnerTabId !== tid && now < _focusLockUntilTs) {
        return false;
    }
    for (const otherId of activeJobTabIds) {
        if (otherId !== tid && _focusLockOwnerTabId === otherId && now < _focusLockUntilTs) {
            return false;
        }
    }
    _focusLockOwnerTabId = tid;
    _focusLockUntilTs = now + holdMs;
    return true;
}
function withBridgeStorageLock(fn) {
    const next = _bridgeStorageMutex.then(fn, fn);
    _bridgeStorageMutex = next.catch(() => {});
    return next;
}

function getBridgeTabsMap() {
    return new Promise((resolve) => {
        chrome.storage.local.get([BRIDGE_TABS_KEY], (res) => {
            resolve((res && res[BRIDGE_TABS_KEY] && typeof res[BRIDGE_TABS_KEY] === "object") ? res[BRIDGE_TABS_KEY] : {});
        });
    });
}

function saveBridgeTabsMap(map) {
    return new Promise((resolve) => {
        chrome.storage.local.set({ [BRIDGE_TABS_KEY]: map }, resolve);
    });
}

function getBridgeSticky() {
    return new Promise((resolve) => {
        chrome.storage.local.get([BRIDGE_STICKY_KEY], (res) => {
            resolve((res && res[BRIDGE_STICKY_KEY] && typeof res[BRIDGE_STICKY_KEY] === "object") ? res[BRIDGE_STICKY_KEY] : { enabled: false });
        });
    });
}

function saveBridgeSticky(stickyObj) {
    return new Promise((resolve) => {
        chrome.storage.local.set({ [BRIDGE_STICKY_KEY]: stickyObj }, resolve);
    });
}

function probeTabBridgeRunning(tabId, timeoutMs = 1500) {
    return new Promise((resolve) => {
        if (!tabId || !chrome.tabs || !chrome.tabs.get) {
            resolve({ exists: false, running: false, loading: false });
            return;
        }
        let done = false;
        const finish = (val) => {
            if (!done) {
                done = true;
                resolve(val);
            }
        };
        const timer = setTimeout(() => finish({ exists: true, running: false, loading: false }), timeoutMs);
        chrome.tabs.get(tabId, (tab) => {
            if (chrome.runtime.lastError || !tab) {
                clearTimeout(timer);
                finish({ exists: false, running: false, loading: false });
                return;
            }
            if (tab.status === "loading") {
                clearTimeout(timer);
                finish({ exists: true, running: false, loading: true });
                return;
            }
            chrome.tabs.sendMessage(tabId, { action: "get_bridge_status" }, (resp) => {
                clearTimeout(timer);
                const err = chrome.runtime && chrome.runtime.lastError;
                finish({
                    exists: true,
                    running: Boolean(!err && resp && resp.ok && resp.running),
                    loading: false
                });
            });
        });
    });
}

let _bgLogPending = [];
let _bgLogTimer = null;

function flushBgPopupLogs() {
    _bgLogTimer = null;
    if (!_bgLogPending.length) return;
    const chunk = _bgLogPending.join("\n");
    _bgLogPending = [];
    chrome.storage.local.get(["popup_logs"], (r) => {
        const prev = (r && r.popup_logs) || "";
        const combined = (prev ? (prev + "\n" + chunk) : chunk).split("\n").slice(-60).join("\n");
        chrome.storage.local.set({ popup_logs: combined });
    });
}

function logToPopup(text) {
    const line = `[${new Date().toLocaleTimeString("vi-VN")}] ${text}`;
    console.log("[BG-Watchdog]", line);
    chrome.runtime.sendMessage({ action: "add_log", text: line }).catch(() => {});
    _bgLogPending.push(line);
    if (!_bgLogTimer) {
        _bgLogTimer = setTimeout(flushBgPopupLogs, 3500);
    }
}

let powerKeepAwakeActive = false;
const activeJobTabIds = new Set();
const bootPulseTabUntil = new Map(); // tabId -> expireTimestamp (bơm xung rAF suốt 22s đầu khi trang tải ngầm!)
let rafPulseInterval = null;
let rafPulseCurrentMs = 220;
let currentBridgeThrottleLevel = 0;

function markTabBootPulse(tabId, durationMs = 22000) {
    if (!tabId) return;
    bootPulseTabUntil.set(Number(tabId), Date.now() + Math.max(3000, durationMs));
    syncRafPulseTicker();
}

function hasLiveBootPulseTabs() {
    const now = Date.now();
    for (const [tid, until] of Array.from(bootPulseTabUntil.entries())) {
        if (now >= until) {
            bootPulseTabUntil.delete(tid);
        }
    }
    return bootPulseTabUntil.size > 0;
}

function getTargetRafPulseMs() {
    if (hasLiveBootPulseTabs()) return 140;
    if (currentBridgeThrottleLevel >= 2) return 480;
    if (currentBridgeThrottleLevel === 1) return 320;
    return 220;
}

function syncRafPulseTicker() {
    const bootActive = hasLiveBootPulseTabs();
    const targetMs = getTargetRafPulseMs();
    if (activeJobTabIds.size > 0 || bootActive) {
        if (rafPulseInterval && rafPulseCurrentMs !== targetMs) {
            clearInterval(rafPulseInterval);
            rafPulseInterval = null;
        }
        if (!rafPulseInterval) {
            rafPulseCurrentMs = targetMs;
            rafPulseInterval = setInterval(() => {
                const stillBoot = hasLiveBootPulseTabs();
                if (activeJobTabIds.size === 0 && !stillBoot) {
                    clearInterval(rafPulseInterval);
                    rafPulseInterval = null;
                    return;
                }
                const pulsedViaPort = new Set();
                for (const port of Array.from(bridgeKeepAlivePorts)) {
                    const tid = port && port.sender && port.sender.tab ? Number(port.sender.tab.id) : null;
                    if (tid && (activeJobTabIds.has(tid) || bootPulseTabUntil.has(tid))) {
                        try {
                            port.postMessage({ type: "raf_pulse" });
                            pulsedViaPort.add(tid);
                        } catch (e) {}
                    }
                }
                // Trong 0..2.6s đầu lúc trang vừa reload ngầm (chưa mở Port keepalive), bơm xung trực tiếp vào MAIN world để không hụt nhịp boot!
                if (stillBoot && chrome.scripting && chrome.scripting.executeScript) {
                    for (const tid of Array.from(bootPulseTabUntil.keys())) {
                        if (!pulsedViaPort.has(tid)) {
                            try {
                                chrome.scripting.executeScript({
                                    target: { tabId: tid },
                                    world: "MAIN",
                                    func: () => {
                                        try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
                                    }
                                }).catch(() => {});
                            } catch (e) {}
                        }
                    }
                }
            }, targetMs);
        }
    } else if (rafPulseInterval) {
        clearInterval(rafPulseInterval);
        rafPulseInterval = null;
    }
}

function installAskCplHiddenRafShim() {
    if (window.__ASKCPL_RAF_SHIM_V3__) {
        try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
        return;
    }
    window.__ASKCPL_RAF_SHIM_V3__ = true;
    window.__ASKCPL_RAF_SHIM_V2__ = true;
    window.__ASKCPL_RAF_SHIM_V1__ = true;

    const origHiddenDesc = Object.getOwnPropertyDescriptor(Document.prototype, "hidden");
    const origVisDesc = Object.getOwnPropertyDescriptor(Document.prototype, "visibilityState");
    const origHiddenGetter = origHiddenDesc && typeof origHiddenDesc.get === "function"
        ? origHiddenDesc.get.bind(document)
        : null;
    const origVisGetter = origVisDesc && typeof origVisDesc.get === "function"
        ? origVisDesc.get.bind(document)
        : null;

    function realIsHidden() {
        try {
            if (typeof window.__ASKCPL_REAL_IS_HIDDEN__ === "function") return window.__ASKCPL_REAL_IS_HIDDEN__();
            if (origHiddenGetter && origHiddenGetter()) return true;
            if (origVisGetter && origVisGetter() === "hidden") return true;
            return false;
        } catch (e) {
            return false;
        }
    }
    if (!window.__ASKCPL_REAL_IS_HIDDEN__) {
        window.__ASKCPL_REAL_IS_HIDDEN__ = realIsHidden;
    }

    try {
        Object.defineProperty(Document.prototype, "hidden", { configurable: true, enumerable: true, get: function () { return false; } });
        Object.defineProperty(Document.prototype, "visibilityState", { configurable: true, enumerable: true, get: function () { return "visible"; } });
    } catch (e) {}

    const nativeRaf = (window.__ASKCPL_NATIVE_RAF__ || (window.requestAnimationFrame ? window.requestAnimationFrame.bind(window) : null));
    const nativeCancel = (window.__ASKCPL_NATIVE_CAF__ || (window.cancelAnimationFrame ? window.cancelAnimationFrame.bind(window) : null));
    if (!nativeRaf) return;
    window.__ASKCPL_NATIVE_RAF__ = nativeRaf;
    if (nativeCancel) window.__ASKCPL_NATIVE_CAF__ = nativeCancel;

    const rafCallbacks = new Map();
    const fallbackTimers = new Map();
    let nextShimId = 910000000;
    let lastFlushAt = 0;
    let burstCount = 0;
    const MAX_MC_BURST = 24;
    let mcPending = false;
    const mc = (typeof MessageChannel !== "undefined") ? new MessageChannel() : null;
    if (mc) {
        mc.port1.onmessage = function () {
            mcPending = false;
            flushHiddenRaf();
        };
    }

    function flushHiddenRaf() {
        const now = performance.now();
        if ((now - lastFlushAt) >= 16) burstCount = 0;
        lastFlushAt = now;
        if (rafCallbacks.size === 0) return;
        const entries = Array.from(rafCallbacks.entries());
        rafCallbacks.clear();
        for (const [id, cb] of entries) {
            const tm = fallbackTimers.get(id);
            if (tm !== undefined) {
                clearTimeout(tm);
                fallbackTimers.delete(id);
            }
            try {
                cb(lastFlushAt);
            } catch (e) {
                setTimeout(() => { throw e; }, 0);
            }
        }
    }

    window.addEventListener("message", (ev) => {
        if (ev && ev.data && ev.data.__askcplRafPulse === 1) {
            burstCount = 0;
            flushHiddenRaf();
        }
    });

    window.requestAnimationFrame = function (cb) {
        if (typeof cb !== "function") return 0;
        if (!realIsHidden()) {
            return nativeRaf(cb);
        }
        const id = ++nextShimId;
        rafCallbacks.set(id, cb);
        if ((performance.now() - lastFlushAt) >= 16) burstCount = 0;
        if (mc && !mcPending && burstCount < MAX_MC_BURST) {
            mcPending = true;
            burstCount++;
            try {
                mc.port2.postMessage(1);
                return id;
            } catch (e) {
                mcPending = false;
            }
        }
        const t = setTimeout(() => {
            fallbackTimers.delete(id);
            flushHiddenRaf();
        }, 50);
        fallbackTimers.set(id, t);
        return id;
    };

    window.cancelAnimationFrame = function (id) {
        if (rafCallbacks.has(id)) {
            rafCallbacks.delete(id);
            const tm = fallbackTimers.get(id);
            if (tm !== undefined) {
                clearTimeout(tm);
                fallbackTimers.delete(id);
            }
            return;
        }
        if (nativeCancel) return nativeCancel(id);
    };
}

function mainWorldInjectPrompt(args) {
    const promptText = String((args && args.promptText) || "");
    const platform = String((args && args.platform) || "").toLowerCase();

    function isUsable(el) {
        if (!el || !el.isConnected) return false;
        if (el.disabled || el.getAttribute("aria-disabled") === "true") return false;
        if (el.offsetParent !== null) return true;
        try {
            const st = window.getComputedStyle(el);
            return Boolean(st && st.display !== "none" && st.visibility !== "hidden" && st.opacity !== "0");
        } catch (e) {
            return false;
        }
    }

    function getLen(el) {
        if (!el) return 0;
        if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
            return String(el.value || "").trim().length;
        }
        return String(el.innerText || el.textContent || "").trim().length;
    }

    function findInput() {
        if (platform === "gemini") {
            const rt = document.querySelector("rich-textarea");
            if (rt) {
                const ed = rt.querySelector('div[contenteditable="true"]') || rt.querySelector(".ql-editor") || rt;
                if (isUsable(ed)) return ed;
            }
            const g = document.querySelector('div.ql-editor[contenteditable="true"], textarea[aria-label*="Nhập"], textarea[aria-label*="Enter"]');
            if (isUsable(g)) return g;
        }
        if (platform === "chatgpt") {
            const c = document.querySelector("#prompt-textarea");
            if (isUsable(c)) return c;
        }
        if (platform === "grok") {
            const sels = [
                'div[data-testid="grok-input"]',
                'textarea[data-testid="grok-input"]',
                'div[contenteditable="true"][role="textbox"]',
                '.ProseMirror[contenteditable="true"]',
                'textarea[aria-label*="Ask" i]',
                'textarea[placeholder*="Ask" i]',
                "textarea"
            ];
            for (const s of sels) {
                const el = document.querySelector(s);
                if (isUsable(el)) return el;
            }
        }
        if (platform === "claude") {
            const el = document.querySelector('div.ProseMirror[contenteditable="true"], div[contenteditable="true"]');
            if (isUsable(el)) return el;
        }
        if (platform === "perplexity") {
            const el = document.querySelector('textarea[data-testid="ask-input"], textarea');
            if (isUsable(el)) return el;
        }
        if (platform === "aistudio") {
            const el = document.querySelector('ms-autosize-textarea textarea, textarea[aria-label*="Type something" i], textarea[placeholder*="Type something" i], textarea');
            if (isUsable(el)) return el;
        }
        if (platform === "qwen") {
            const el = document.querySelector('textarea#chat-input, textarea[placeholder*="Qwen" i], textarea');
            if (isUsable(el)) return el;
        }
        if (platform === "deepseek") {
            const el = document.querySelector('textarea#chat-input, textarea[placeholder*="DeepSeek" i], div#chat-input[contenteditable="true"], textarea#dummy-input, textarea');
            if (isUsable(el)) return el;
        }
        const generic = [
            'div[role="textbox"][contenteditable="true"]',
            '[data-testid*="chat-input"]',
            'div[contenteditable="true"]',
            "textarea"
        ];
        for (const s of generic) {
            const el = document.querySelector(s);
            if (isUsable(el)) return el;
        }
        return null;
    }

    const el = findInput();
    if (!el) return { ok: false, reason: "no_input_element", filledLen: 0 };

    // Đóng gọn hộp thoại phụ (VD: Google Feedback / Dialog cản đường) nếu vô tình đang mở trên trang
    try {
        const dlgClose = document.querySelector(
            'mat-dialog-container button[aria-label*="Close" i], mat-dialog-container button[aria-label*="Đóng" i], ' +
            '[role="dialog"] button[aria-label*="Close" i], [role="dialog"] button[aria-label*="Đóng" i]'
        );
        if (dlgClose) dlgClose.click();
        if (document.querySelector('mat-dialog-container, iframe[src*="feedback"]')) {
            document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", code: "Escape", keyCode: 27, bubbles: true, composed: true }));
        }
    } catch (e) {}

    // Bắn focusin + focus lên cả khung bao và editor để Angular FocusMonitor kích hoạt ControlValueAccessor kể cả khi không có OS focus!
    const rtHost = el.closest && el.closest("rich-textarea");
    try {
        if (rtHost) rtHost.dispatchEvent(new FocusEvent("focusin", { bubbles: true, composed: true }));
        el.dispatchEvent(new FocusEvent("focusin", { bubbles: true, composed: true }));
        el.dispatchEvent(new FocusEvent("focus", { bubbles: false, composed: true }));
        el.focus({ preventScroll: true });
    } catch (e) {
        try { el.focus(); } catch (e2) {}
    }
    try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
    const minExpected = Math.min(promptText.trim().length, 16);

    // Helper xóa rỗng khung nhập bằng DOM API thuần (TUYỆT ĐỐI KHÔNG gán .innerHTML vì CSP TrustedHTML trên gemini.google.com sẽ ném TypeError!)
    function clearEditorSafe(node) {
        if (node.classList && node.classList.contains("ql-editor")) {
            const p = document.createElement("p");
            p.appendChild(document.createElement("br"));
            node.replaceChildren(p);
        } else {
            node.replaceChildren();
        }
    }

    if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
        const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
        const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
        if (setter) setter.call(el, promptText);
        else el.value = promptText;
        try {
            el.dispatchEvent(new InputEvent("beforeinput", { bubbles: true, composed: true, inputType: "insertText", data: promptText }));
            el.dispatchEvent(new InputEvent("input", { bubbles: true, composed: true, inputType: "insertText", data: promptText }));
        } catch (e) {
            el.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
        }
        el.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
        return { ok: getLen(el) >= minExpected, filledLen: getLen(el), method: "native_setter" };
    }

    let method = "none";

    // 1. Thử truy cập thẳng đối tượng Quill trong MAIN world nếu có
    try {
        const rt = el.closest && el.closest("rich-textarea");
        const quill = el.__quill || (window.Quill && typeof window.Quill.find === "function" && window.Quill.find(el)) || (rt && rt.quill);
        if (quill && typeof quill.setText === "function") {
            quill.setText(promptText, "user");
            if (getLen(el) >= minExpected) method = "quill_api";
        }
    } catch (e) {}

    // 2. Bắn ClipboardEvent('paste') với DataTransfer trực tiếp trong MAIN world (dùng clearEditorSafe không đụng TrustedHTML!)
    if (method === "none") {
        try {
            if (getLen(el) > 0) {
                clearEditorSafe(el);
            }
            const range = document.createRange();
            range.selectNodeContents(el);
            range.collapse(false);
            const sel = window.getSelection();
            if (sel) {
                sel.removeAllRanges();
                sel.addRange(range);
            }
            const dt = new DataTransfer();
            dt.setData("text/plain", promptText);
            const pasteEvt = new ClipboardEvent("paste", {
                clipboardData: dt,
                bubbles: true,
                cancelable: true,
                composed: true
            });
            el.dispatchEvent(pasteEvt);
            if (getLen(el) >= minExpected) {
                method = "main_paste";
            }
        } catch (e) {}
    }

    // 3. Thử document.execCommand('insertText') trong MAIN world
    if (method === "none" && getLen(el) < minExpected) {
        try {
            const range = document.createRange();
            range.selectNodeContents(el);
            const sel = window.getSelection();
            if (sel) {
                sel.removeAllRanges();
                sel.addRange(range);
            }
            const ok = document.execCommand("insertText", false, promptText);
            if (ok && getLen(el) >= minExpected) {
                method = "main_exec_command";
            }
        } catch (e) {}
    }

    // 4. Fallback dựng DOM <p> chuẩn Quill bằng replaceChildren() (MIỄN NHIỄM 100% lỗi CSP TrustedHTML trên Gemini!)
    if (method === "none" && getLen(el) < minExpected) {
        const isQuill = (el.classList && el.classList.contains("ql-editor")) || Boolean(el.closest && el.closest("rich-textarea"));
        if (isQuill) {
            const frag = document.createDocumentFragment();
            let lastP = null;
            for (const line of promptText.split(/\r?\n/)) {
                const p = document.createElement("p");
                if (!line.length) p.appendChild(document.createElement("br"));
                else p.textContent = line;
                frag.appendChild(p);
                lastP = p;
            }
            el.replaceChildren(frag);
            if (el.classList) el.classList.remove("ql-blank");
            try {
                if (lastP) {
                    const r = document.createRange();
                    r.selectNodeContents(lastP);
                    r.collapse(false);
                    const s = window.getSelection();
                    if (s) {
                        s.removeAllRanges();
                        s.addRange(r);
                    }
                }
            } catch (e) {}
        } else {
            el.textContent = promptText;
        }
        method = "main_dom_paragraphs";
    }

    try {
        el.dispatchEvent(new InputEvent("beforeinput", { bubbles: true, composed: true, inputType: "insertText", data: promptText }));
    } catch (e) {}
    try {
        el.dispatchEvent(new InputEvent("input", { bubbles: true, composed: true, inputType: "insertText", data: promptText }));
    } catch (e) {
        el.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
    }
    el.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
    try {
        el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", code: "Space", bubbles: true, composed: true }));
    } catch (e) {}
    const rt = el.closest && el.closest("rich-textarea");
    if (rt) {
        rt.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
        rt.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
    }
    // Kích hoạt ngay hàng đợi rAF (Angular change detection / afterNextRender) khi cửa sổ Chrome đang ẩn/thu nhỏ!
    try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}

    return { ok: getLen(el) >= minExpected, filledLen: getLen(el), method };
}

function mainWorldClickSend(args) {
    const platform = String((args && args.platform) || "").toLowerCase();
    const allowEnterFallback = Boolean(args && args.allowEnterFallback);
    const retriggerInput = Boolean(args && args.retriggerInput);

    try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}

    // Passive Turnstile / Anti-Bot Challenge detection: NEVER click or solve; report blocker immediately for cooldown & failover
    const challengeNode = document.querySelector(
        'iframe[src*="challenges.cloudflare.com"], iframe[src*="turnstile"], .cf-turnstile, #challenge-running, #challenge-stage'
    );
    if (challengeNode && challengeNode.offsetParent !== null) {
        return { clicked: false, via: "challenge_blocked", blocker: "captcha_or_challenge" };
    }

    // Kiểm tra nhanh banner chạm trần giới hạn lượt / bị đăng xuất trên giao diện
    const bannerNodes = document.querySelectorAll(
        'mat-snack-bar-container, simple-snack-bar, [role="alert"], .quota-banner, .limit-reached-banner, a[href*="ServiceLogin"]'
    );
    for (const bn of bannerNodes) {
        if (bn.tagName === "A" && bn.offsetParent !== null) {
            return { clicked: false, via: "auth_required", blocker: "auth_required" };
        }
        const btxt = String(bn.innerText || bn.textContent || "").trim().toLowerCase();
        if (btxt && btxt.length < 320 && /(đạt đến giới hạn|đạt giới hạn|hết lượt|reached your limit|usage limit|quota exceeded|try again later)/i.test(btxt)) {
            return { clicked: false, via: "rate_limited", blocker: "rate_limited_banner" };
        }
    }

    // TUYỆT ĐỐI loại trừ nút "Gửi ý kiến phản hồi" (Send feedback), Mic, Stop, Menu, Help, Dialog!
    function isNonSendTrapButton(el) {
        if (!el) return true;
        if (el.closest && el.closest('nav, aside, mat-sidenav, header, [role="navigation"], [role="dialog"], mat-dialog-container')) {
            return true;
        }
        const meta = [
            el.getAttribute("aria-label") || "",
            el.getAttribute("mattooltip") || "",
            el.getAttribute("title") || "",
            el.getAttribute("data-test-id") || "",
            el.getAttribute("data-testid") || "",
            typeof el.className === "string" ? el.className : "",
            (el.innerText || el.textContent || "").trim().slice(0, 40)
        ].join(" ").toLowerCase();
        return /(feedback|phản hồi|ý kiến|report|báo cáo|help|trợ giúp|mic|microphone|thoại|voice|speech|upload|attach|đính kèm|deepthink|suy nghĩ sâu|search|tìm kiếm|stop|dừng|cancel|hủy|menu|settings|cài đặt|new-chat|new chat|trò chuyện mới)/i.test(meta);
    }

    function isUsable(el) {
        if (!el || !el.isConnected) return false;
        if (isNonSendTrapButton(el)) return false;
        if (
            el.disabled ||
            el.getAttribute("aria-disabled") === "true" ||
            el.classList.contains("mat-mdc-button-disabled") ||
            el.classList.contains("ds-icon-button--disabled")
        ) {
            return false;
        }
        if (el.offsetParent !== null) return true;
        try {
            const st = window.getComputedStyle(el);
            return Boolean(st && st.display !== "none" && st.visibility !== "hidden" && parseFloat(st.opacity || "1") > 0.02);
        } catch (e) {
            return false;
        }
    }

    function fireRealClick(el) {
        try {
            el.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true, cancelable: true, composed: true }));
            el.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true, composed: true }));
            el.dispatchEvent(new PointerEvent("pointerup", { bubbles: true, cancelable: true, composed: true }));
            el.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true, composed: true }));
        } catch (e) {}
        el.click();
        try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
    }

    if (retriggerInput) {
        const ed = document.querySelector('rich-textarea div[contenteditable="true"], .ql-editor[contenteditable="true"], #prompt-textarea, div[data-testid="grok-input"], .ProseMirror[contenteditable="true"], textarea');
        if (ed) {
            try {
                ed.dispatchEvent(new FocusEvent("focusin", { bubbles: true, composed: true }));
                ed.focus({ preventScroll: true });
                ed.dispatchEvent(new InputEvent("input", { bubbles: true, composed: true, inputType: "insertText", data: " " }));
                ed.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
                const rt = ed.closest && ed.closest("rich-textarea");
                if (rt) rt.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
                window.postMessage({ __askcplRafPulse: 1 }, "*");
            } catch (e) {}
        }
    }

    // CHỐT KHÓA CỨNG (v2.1.6): Nếu nút Gửi chính danh của nền tảng ĐÃ TỒN TẠI trên DOM nhưng đang khóa (aria-disabled="true"),
    // BẮT BUỘC đợi đúng nút đó mở khóa — TUYỆT ĐỐI KHÔNG rơi xuống selector phụ để tránh bấm nhầm nút khác trên trang!
    const primarySels = [];
    if (platform === "gemini") {
        primarySels.push(
            "button.send-button",
            ".send-button-container button.send-button",
            'button[aria-label="Send message" i]',
            'button[aria-label="Gửi tin nhắn" i]'
        );
    } else if (platform === "chatgpt") {
        primarySels.push('button[data-testid="send-button"]');
    } else if (platform === "grok") {
        primarySels.push('button[data-testid="submit-button"]');
    }

    let foundLockedPrimary = false;
    for (const psel of primarySels) {
        const pbtn = document.querySelector(psel);
        if (pbtn && pbtn.isConnected && !isNonSendTrapButton(pbtn)) {
            if (isUsable(pbtn)) {
                fireRealClick(pbtn);
                return { clicked: true, via: "button", selector: psel };
            }
            foundLockedPrimary = true;
        }
    }

    if (!foundLockedPrimary) {
        const sels = [];
        if (platform === "gemini") {
            sels.push(
                'button[aria-label*="Send message" i]',
                'button[aria-label*="Gửi tin nhắn" i]',
                'button[mattooltip="Send message" i]',
                'button[mattooltip="Gửi tin nhắn" i]'
            );
        } else if (platform === "grok") {
            sels.push(
                'button[type="submit"]',
                'button[aria-label*="Submit" i]',
                'button[aria-label="Send" i]',
                'button[aria-label="Gửi" i]'
            );
        } else if (platform === "aistudio") {
            sels.push(
                'ms-run-button button',
                'button.run-button',
                'button[aria-label*="Run" i]'
            );
        } else if (platform === "qwen") {
            sels.push(
                'button#send-message-button',
                'button[type="submit"]'
            );
        } else if (platform === "deepseek") {
            // DeepSeek chat.deepseek.com dùng `<div role="button" class="ds-icon-button">` ở cuối khung nhập #chat-input!
            const dsInput = document.querySelector("textarea#chat-input, div#chat-input, textarea");
            const dsBox = dsInput && (dsInput.closest(".dd442025, .ec4f5d61, form") || (dsInput.parentElement && dsInput.parentElement.parentElement && dsInput.parentElement.parentElement.parentElement));
            if (dsBox) {
                const roleBtns = Array.from(dsBox.querySelectorAll('.ds-icon-button[role="button"], div[role="button"], button')).filter(
                    (b) => b && b.isConnected && !isNonSendTrapButton(b)
                );
                if (roleBtns.length > 0) {
                    const sendCandidate = roleBtns[roleBtns.length - 1];
                    if (isUsable(sendCandidate)) {
                        fireRealClick(sendCandidate);
                        return { clicked: true, via: "deepseek_role_button", selector: "composer:last-role-button" };
                    }
                    foundLockedPrimary = true;
                }
            }
        }
        sels.push(
            'button[data-automation-id*="send" i]',
            'button[data-testid*="send" i]',
            'button[aria-label="Send message" i]',
            'button[aria-label="Gửi tin nhắn" i]',
            'button[aria-label="Send" i]',
            'button[aria-label="Submit" i]',
            'button[aria-label="Gửi" i]'
        );

        for (const sel of sels) {
            const btn = document.querySelector(sel);
            if (isUsable(btn)) {
                fireRealClick(btn);
                return { clicked: true, via: "button", selector: sel };
            }
        }
    }

    if (allowEnterFallback) {
        const ed = document.querySelector('rich-textarea div[contenteditable="true"], .ql-editor[contenteditable="true"], #prompt-textarea, div[data-testid="grok-input"], .ProseMirror[contenteditable="true"], textarea');
        if (ed) {
            const beforeLen = String(ed.value !== undefined ? ed.value : (ed.innerText || ed.textContent || "")).trim().length;
            try { ed.focus({ preventScroll: true }); } catch (e) {}
            const opts = { key: "Enter", code: "Enter", keyCode: 13, which: 13, bubbles: true, cancelable: true, composed: true };
            ed.dispatchEvent(new KeyboardEvent("keydown", opts));
            ed.dispatchEvent(new KeyboardEvent("keypress", opts));
            ed.dispatchEvent(new KeyboardEvent("keyup", opts));
            try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
            return { clicked: false, triedEnter: true, beforeLen, via: "enter_dispatched" };
        }
    }
    return { clicked: false, via: "waiting_button" };
}

function mainWorldVerifyPostEnter(args) {
    const platform = String((args && args.platform) || "").toLowerCase();
    const beforeLen = Number((args && args.beforeLen) || 0);
    try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
    const ed = document.querySelector('rich-textarea div[contenteditable="true"], .ql-editor[contenteditable="true"], #prompt-textarea, div[data-testid="grok-input"], .ProseMirror[contenteditable="true"], textarea');
    const afterLen = ed ? String(ed.value !== undefined ? ed.value : (ed.innerText || ed.textContent || "")).trim().length : 0;
    const stopBtn = document.querySelector(
        'button[aria-label*="Stop" i], button[aria-label*="Dừng" i], button[data-testid="stop-button"], model-thoughts[aria-busy="true"], model-response[aria-busy="true"], .ds-loading, .ds-think-content'
    );
    const hasUserTurn = (platform === "gemini")
        ? document.querySelectorAll("user-query, .user-query-container").length > 0
        : (platform === "deepseek"
            ? document.querySelectorAll(".fbb737a4, [data-um-id], .ds-markdown").length > 0
            : false);
    if (stopBtn || hasUserTurn || (beforeLen > 0 && afterLen === 0)) {
        return { sent: true, afterLen };
    }
    return { sent: false, afterLen };
}

function mainWorldClickNewChat(args) {
    const platform = String((args && args.platform) || "").toLowerCase();

    function isUsable(el) {
        if (!el || !el.isConnected) return false;
        if (el.disabled || el.getAttribute("aria-disabled") === "true") return false;
        if (el.offsetParent !== null) return true;
        try {
            const st = window.getComputedStyle(el);
            return Boolean(st && st.display !== "none" && st.visibility !== "hidden" && st.opacity !== "0");
        } catch (e) {
            return false;
        }
    }

    function fireRealClick(el) {
        try {
            el.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true, cancelable: true, composed: true }));
            el.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true, composed: true }));
            el.dispatchEvent(new PointerEvent("pointerup", { bubbles: true, cancelable: true, composed: true }));
            el.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true, composed: true }));
        } catch (e) {}
        el.click();
        try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) {}
    }

    // 1. Nếu AI vẫn đang viết dở lượt cũ, bấm nút Stop trước để mở khóa Router & khung nhập
    const stopSelectors = [
        'button[aria-label*="Stop generating" i]',
        'button[aria-label*="Stop response" i]',
        'button[aria-label*="Dừng phản hồi" i]',
        'button[aria-label*="Dừng tạo" i]',
        'button[data-testid="stop-button"]'
    ];
    for (const s of stopSelectors) {
        const stopBtn = document.querySelector(s);
        if (isUsable(stopBtn)) {
            try { stopBtn.click(); } catch (e) {}
            break;
        }
    }

    // 2. Click New Chat trực tiếp trong MAIN world để Angular/React Router bắt được sự kiện điều hướng SPA
    if (platform === "gemini") {
        const uMatch = (location.pathname || "").match(/^(\/u\/\d+)(?:\/|$)/i);
        const accPrefix = uMatch ? uMatch[1] : "";
        const sels = [
            'a[data-test-id="new-chat-button"]',
            'button[data-test-id="new-chat-button"]',
            '[data-test-id="new-chat-button"] a',
            '[data-test-id="new-chat-button"] button',
            '[data-test-id="new-chat-button"]',
            ...(accPrefix
                ? [`a[href="${accPrefix}/app"]`, `a[href="${accPrefix}/app/"]`, `a[href^="${accPrefix}/app?"]`]
                : ['a[href="/app"]', 'a[href="/app/"]', 'a[href^="/app?"]']),
            'a[aria-label*="Cuộc trò chuyện mới" i]',
            'button[aria-label*="Cuộc trò chuyện mới" i]',
            'a[aria-label*="New chat" i]',
            'button[aria-label*="New chat" i]'
        ];
        for (const sel of sels) {
            const btn = document.querySelector(sel);
            if (isUsable(btn)) {
                fireRealClick(btn);
                return { clicked: true, selector: sel };
            }
        }
    }

    if (platform === "grok") {
        const grokNewSels = [
            'a[href="/"]',
            'a[href="/i/grok"]',
            'a[aria-label*="New chat" i]',
            'button[aria-label*="New chat" i]'
        ];
        for (const sel of grokNewSels) {
            const btn = document.querySelector(sel);
            if (isUsable(btn)) {
                fireRealClick(btn);
                return { clicked: true, selector: sel };
            }
        }
        const grokTextBtn = Array.from(document.querySelectorAll("a, button, div[role='button']")).find((el) => {
            if (!isUsable(el) || el.children.length > 4) return false;
            const t = String(el.innerText || el.textContent || "").trim().toLowerCase();
            return t === "new chat" || t === "cuộc trò chuyện mới" || t === "trò chuyện mới";
        });
        if (grokTextBtn) {
            fireRealClick(grokTextBtn);
            return { clicked: true, selector: "grok:text_new_chat" };
        }
    }

    if (platform === "deepseek") {
        const dsNewSels = [
            'a[href="/"]',
            '[data-testid="new-chat-button"]',
            'div[role="button"][aria-label*="New chat" i]',
            'div[role="button"][aria-label*="trò chuyện mới" i]'
        ];
        for (const sel of dsNewSels) {
            const btn = document.querySelector(sel);
            if (isUsable(btn)) {
                fireRealClick(btn);
                return { clicked: true, selector: sel };
            }
        }
        const candidates = Array.from(document.querySelectorAll('div[role="button"], button, a'));
        const textBtn = candidates.find((el) => {
            if (!isUsable(el) || el.children.length > 4) return false;
            const t = String(el.innerText || el.textContent || "").trim().toLowerCase();
            return t === "new chat" || t === "cuộc trò chuyện mới" || t === "trò chuyện mới" || t === "开启新对话";
        });
        if (textBtn) {
            fireRealClick(textBtn);
            return { clicked: true, selector: "deepseek:text_new_chat" };
        }
    }

    const genericSels = [
        '[data-automation-id="newChatButton"]',
        '[data-testid="newChatButton"]',
        'a[href="/"]',
        'button[aria-label*="New chat" i]',
        'a[aria-label*="New chat" i]',
        'button[aria-label*="trò chuyện mới" i]',
        'a[aria-label*="trò chuyện mới" i]'
    ];
    for (const sel of genericSels) {
        const btn = document.querySelector(sel);
        if (isUsable(btn)) {
            fireRealClick(btn);
            return { clicked: true, selector: sel };
        }
    }
    return { clicked: false };
}

function protectBridgeTabRuntime(tabId) {
    if (!tabId) return;
    markTabBootPulse(tabId, 22000);
    if (chrome.tabs && chrome.tabs.update) {
        try {
            chrome.tabs.update(tabId, { autoDiscardable: false }, () => {
                void (chrome.runtime && chrome.runtime.lastError);
            });
        } catch (e) {}
    }
    if (chrome.scripting && chrome.scripting.executeScript) {
        try {
            chrome.scripting.executeScript({
                target: { tabId },
                world: "MAIN",
                func: installAskCplHiddenRafShim
            }).catch(() => {});
        } catch (e) {}
    }
}

let _offscreenSyncInFlight = false;
let _desiredOffscreenState = null;

async function syncOffscreenKeepAlive(shouldExist) {
    if (!(chrome.offscreen && chrome.offscreen.createDocument && chrome.offscreen.closeDocument)) return;
    _desiredOffscreenState = Boolean(shouldExist);
    if (_offscreenSyncInFlight) return;
    _offscreenSyncInFlight = true;
    try {
        while (_desiredOffscreenState !== null) {
            const target = _desiredOffscreenState;
            _desiredOffscreenState = null;
            let exists = false;
            if (typeof chrome.offscreen.hasDocument === "function") {
                exists = await chrome.offscreen.hasDocument();
            } else if (chrome.runtime && typeof chrome.runtime.getContexts === "function") {
                const ctxs = await chrome.runtime.getContexts({ contextTypes: ["OFFSCREEN_DOCUMENT"] });
                exists = Array.isArray(ctxs) && ctxs.length > 0;
            }
            if (target && !exists) {
                await chrome.offscreen.createDocument({
                    url: "offscreen.html",
                    reasons: ["WORKERS"],
                    justification: "Maintain persistent local bridge connection when Chrome is minimized or unfocused"
                }).catch(async () => {
                    await chrome.offscreen.createDocument({
                        url: "offscreen.html",
                        reasons: ["BLOBS"],
                        justification: "Maintain persistent local bridge connection when Chrome is minimized or unfocused"
                    });
                });
            } else if (!target && exists) {
                await chrome.offscreen.closeDocument();
            }
        }
    } catch (e) {
        // Ignore benign duplicate/already-closed races
    } finally {
        _offscreenSyncInFlight = false;
        if (_desiredOffscreenState !== null) {
            const pending = _desiredOffscreenState;
            _desiredOffscreenState = null;
            syncOffscreenKeepAlive(pending);
        }
    }
}

async function syncPowerKeepAwake() {
    const map = await getBridgeTabsMap();
    const hasActive = bridgeKeepAlivePorts.size > 0 || Object.values(map).some((s) => s && s.active);
    syncOffscreenKeepAlive(hasActive);
    if (!(chrome.power && chrome.power.requestKeepAwake && chrome.power.releaseKeepAwake)) return;
    try {
        if (hasActive) {
            chrome.power.requestKeepAwake("display");
            powerKeepAwakeActive = true;
        } else if (powerKeepAwakeActive) {
            chrome.power.releaseKeepAwake();
            powerKeepAwakeActive = false;
        }
    } catch (e) {}
}

function ensureBridgeAlarm() {
    if (chrome.alarms && chrome.alarms.create) {
        try {
            chrome.alarms.create(BRIDGE_ALARM_NAME, { periodInMinutes: 0.5 });
        } catch (e) {}
    }
    syncPowerKeepAwake();
}

async function clearBridgeAlarmIfIdle() {
    await syncPowerKeepAwake();
    if (bridgeKeepAlivePorts.size > 0) return;
    const map = await getBridgeTabsMap();
    const hasActive = Object.values(map).some((s) => s && s.active);
    if (!hasActive && chrome.alarms && chrome.alarms.clear) {
        try { chrome.alarms.clear(BRIDGE_ALARM_NAME); } catch (e) {}
    }
}

function startWorkerOnRecoveredTab(tabId, entry) {
    protectBridgeTabRuntime(tabId);
    const payload = {
        action: "start_bridge_worker",
        port: entry.port || 5688,
        token: entry.token || "",
        platform: entry.platform || "auto"
    };
    chrome.tabs.sendMessage(tabId, payload, async (resp) => {
        const err = chrome.runtime && chrome.runtime.lastError;
        if (!err && resp && resp.ok) {
            await withBridgeStorageLock(async () => {
                const map = await getBridgeTabsMap();
                if (map[String(tabId)]) {
                    map[String(tabId)].recovering = false;
                    await saveBridgeTabsMap(map);
                }
            });
            logToPopup(`✅ Đã tự khôi phục Bridge Worker (${entry.platform}) trên tab #${tabId} sau reload/crash!`);
            return;
        }
        // Fallback: tự inject content_script.js rồi gọi start_bridge_worker lại
        if (chrome.scripting && chrome.scripting.executeScript) {
            try {
                await chrome.scripting.executeScript({ target: { tabId }, files: ["content_script.js"] });
            } catch (injErr) {}
            setTimeout(() => {
                chrome.tabs.sendMessage(tabId, payload, async (resp2) => {
                    const err2 = chrome.runtime && chrome.runtime.lastError;
                    await withBridgeStorageLock(async () => {
                        const map = await getBridgeTabsMap();
                        if (map[String(tabId)]) {
                            map[String(tabId)].recovering = false;
                            await saveBridgeTabsMap(map);
                        }
                    });
                    if (!err2 && resp2 && resp2.ok) {
                        logToPopup(`✅ Đã tự inject & khôi phục Bridge Worker (${entry.platform}) trên tab #${tabId}!`);
                    } else {
                        logToPopup(`⚠ Chưa bật lại được Bridge Worker sau reload tab #${tabId} — watchdog sẽ thử lại ở nhịp kế tiếp.`);
                    }
                });
            }, 600);
        }
    });
}

async function recycleBridgeTabProcess(oldTabId, targetUrl, reason) {
    const oldKey = String(oldTabId);
    const map = await getBridgeTabsMap();
    const entry = map[oldKey];
    if (!entry || !entry.active) return false;

    const now = Date.now();
    if (entry.recovering && (now - (entry.recoveringSince || 0)) < 35000) {
        return false;
    }

    const finalUrl = buildAccountPreservingResetUrl(targetUrl || entry.lastUrl || entry.resetUrl, entry.platform) || entry.resetUrl;

    const oldTab = await new Promise((resolve) => {
        if (!(chrome.tabs && chrome.tabs.get)) { resolve(null); return; }
        chrome.tabs.get(oldTabId, (t) => {
            if (chrome.runtime && chrome.runtime.lastError) resolve(null);
            else resolve(t || null);
        });
    });

    // Bước 1: Mở tab nền trắng `about:blank` (active: false -> KHÔNG cướp focus OS!) trước khi đóng tab cũ
    // để không đóng nhầm cửa sổ trình duyệt nếu đây là tab duy nhất, và tránh dùng lại SiteInstance `gemini.google.com` cũ!
    let newTab = null;
    if (oldTab && chrome.tabs && chrome.tabs.create && chrome.tabs.remove) {
        const createProps = {
            url: "about:blank",
            active: false,
            pinned: Boolean(oldTab.pinned)
        };
        if (typeof oldTab.windowId === "number") createProps.windowId = oldTab.windowId;
        if (typeof oldTab.index === "number") createProps.index = oldTab.index + 1;
        newTab = await new Promise((resolve) => {
            try {
                chrome.tabs.create(createProps, (t) => {
                    if (chrome.runtime && chrome.runtime.lastError) resolve(null);
                    else resolve(t || null);
                });
            } catch (e) {
                resolve(null);
            }
        });
    }

    if (!newTab || !newTab.id) {
        // Fallback an toàn nếu không tạo được tab mới: nhảy qua about:blank 450ms rồi về finalUrl
        await withBridgeStorageLock(async () => {
            const freshMap = await getBridgeTabsMap();
            const cur = freshMap[oldKey] || entry;
            cur.recovering = true;
            cur.recoveringSince = now;
            cur.resetUrl = finalUrl;
            freshMap[oldKey] = cur;
            await saveBridgeTabsMap(freshMap);
        });
        ensureBridgeAlarm();
        logToPopup(`🧹 Tái chế RAM cho tab #${oldTabId} (${reason}) qua about:blank -> ${finalUrl}...`);
        chrome.tabs.update(oldTabId, { url: "about:blank" }, () => {
            void (chrome.runtime && chrome.runtime.lastError);
            setTimeout(() => {
                protectBridgeTabRuntime(oldTabId);
                chrome.tabs.update(oldTabId, { url: finalUrl }, () => {
                    void (chrome.runtime && chrome.runtime.lastError);
                });
            }, 450);
        });
        return true;
    }

    // Bước 2: Chuyển quyền đăng ký Watchdog sang `newTab.id` và xóa `oldTabId` TRƯỚC KHI đóng tab cũ
    // (để sự kiện port_disconnect / onRemoved của tab cũ không kích hoạt nhầm báo động crash!)
    const newTabId = newTab.id;
    const newKey = String(newTabId);
    activeJobTabIds.delete(oldTabId);
    if (typeof bootPulseTabUntil !== "undefined" && bootPulseTabUntil && bootPulseTabUntil.delete) {
        bootPulseTabUntil.delete(oldTabId);
    }
    syncRafPulseTicker();

    await withBridgeStorageLock(async () => {
        const map = await getBridgeTabsMap();
        const latest = map[oldKey] || entry;
        const migratedEntry = Object.assign({}, latest, {
            tabId: newTabId,
            lastUrl: finalUrl,
            resetUrl: finalUrl,
            active: true,
            recovering: true,
            recoveringSince: now
        });
        delete map[oldKey];
        map[newKey] = migratedEntry;
        await saveBridgeTabsMap(map);
    });
    ensureBridgeAlarm();
    markTabBootPulse(newTabId, 28000);

    logToPopup(`🧹 [Tái chế Tiến trình C++] Đóng tab #${oldTabId} để hủy hẳn PID cũ & chuyển mượt sang tab sạch #${newTabId}: ${finalUrl}`);

    // Bước 3: Điều hướng nhanh tab cũ sang `about:blank` rồi đóng hẳn `oldTabId` để ngắt mọi beacon/unload của SPA cũ
    await new Promise((resolve) => {
        try {
            chrome.tabs.update(oldTabId, { url: "about:blank" }, () => {
                void (chrome.runtime && chrome.runtime.lastError);
                setTimeout(resolve, 250);
            });
        } catch (e) {
            resolve();
        }
    });
    await new Promise((resolve) => {
        try {
            chrome.tabs.remove(oldTabId, () => {
                void (chrome.runtime && chrome.runtime.lastError);
                resolve();
            });
        } catch (e) {
            resolve();
        }
    });

    // Bước 4: Đợi 1400ms (vượt hẳn ngưỡng `kUnloadTimeoutMS = 1000ms` của Chromium C++ RenderProcessHost)
    // để nhân Windows thu hồi 100% PID renderer cũ + toàn bộ 3.6–14 GB Commit trước khi mở SiteInstance mới!
    setTimeout(() => {
        protectBridgeTabRuntime(newTabId);
        chrome.tabs.update(newTabId, { url: finalUrl, autoDiscardable: false }, () => {
            void (chrome.runtime && chrome.runtime.lastError);
        });
    }, 1400);
    return true;
}

async function triggerTabRecovery(tabId, targetUrl, reason, countForCrashQuota = true, sameTabWakeOnly = false) {
    if (!countForCrashQuota && !sameTabWakeOnly) {
        return recycleBridgeTabProcess(tabId, targetUrl, reason || "periodic_memory_refresh");
    }
    const key = String(tabId);
    let backoffMs = 500;
    let finalUrl = "";
    let logMsg = "";
    const shouldProceed = await withBridgeStorageLock(async () => {
        const map = await getBridgeTabsMap();
        const entry = map[key];
        if (!entry || !entry.active) return false;

        const now = Date.now();
        if (entry.recoveryCooldownUntil && now < entry.recoveryCooldownUntil) {
            return false;
        }
        if (entry.recovering && (now - (entry.recoveringSince || 0)) < 35000) {
            return false;
        }

        if (countForCrashQuota) {
            const recent = (entry.recoveryTs || []).filter((ts) => (now - ts) < CRASH_WINDOW_MS);
            if (recent.length >= CRASH_MAX_RECOVERIES) {
                entry.recovering = false;
                entry.recoveryTs = [];
                entry.recoveryCooldownUntil = now + 3 * 60 * 1000;
                map[key] = entry;
                await saveBridgeTabsMap(map);
                logMsg = `⏳ Tab #${tabId} bị ngắt liên tiếp ${CRASH_MAX_RECOVERIES} lần (thường do máy thiếu RAM) — tạm nghỉ 3 phút rồi tự động kết nối lại!`;
                return false;
            }
            backoffMs = CRASH_BACKOFF_MS[Math.min(recent.length, CRASH_BACKOFF_MS.length - 1)];
            recent.push(now);
            entry.recoveryTs = recent;
        }

        finalUrl = buildAccountPreservingResetUrl(targetUrl || entry.lastUrl || entry.resetUrl, entry.platform) || entry.resetUrl;
        entry.recovering = true;
        entry.recoveringSince = now;
        entry.recoveryCooldownUntil = 0;
        entry.resetUrl = finalUrl;
        map[key] = entry;
        await saveBridgeTabsMap(map);
        logMsg = sameTabWakeOnly
            ? `🌤️ Đánh thức lại tab Bridge #${tabId} vừa được Chrome giải phóng RAM: ${finalUrl}...`
            : `🩹 Phát hiện tab #${tabId} bị crash/ngắt (${reason}) — tự mở lại đúng tài khoản: ${finalUrl} (lần ${(entry.recoveryTs || []).length}/${CRASH_MAX_RECOVERIES})...`;
        return true;
    });

    if (logMsg) logToPopup(logMsg);
    if (!shouldProceed) return false;
    ensureBridgeAlarm();

    setTimeout(() => {
        chrome.tabs.get(tabId, (tab) => {
            if (chrome.runtime.lastError || !tab) return;
            protectBridgeTabRuntime(tabId);
            // Khi tab bị Aw, Snap! crash hoặc vừa ngủ đông, tabs.update({ url }) nạp sạch lại đúng tài khoản
            chrome.tabs.update(tabId, { url: finalUrl, autoDiscardable: false }, () => {
                if (chrome.runtime.lastError) {
                    chrome.tabs.reload(tabId, { bypassCache: false }, () => {});
                }
            });
        });
    }, backoffMs);
    return true;
}

async function checkAndRecoverBridgeTab(tabId, reason) {
    if (!tabId || !chrome.tabs || !chrome.tabs.get) return;
    const key = String(tabId);
    const map = await getBridgeTabsMap();
    const entry = map[key];
    if (!entry || !entry.active) return;

    const now = Date.now();
    if (entry.recoveryCooldownUntil && now < entry.recoveryCooldownUntil) return;
    if (entry.recovering && (now - (entry.recoveringSince || 0)) < 35000) return;

    chrome.tabs.get(tabId, async (tab) => {
        if (chrome.runtime.lastError || !tab) {
            await withBridgeStorageLock(async () => {
                const m2 = await getBridgeTabsMap();
                delete m2[key];
                await saveBridgeTabsMap(m2);
            });
            clearBridgeAlarmIfIdle();
            return;
        }
        if (tab.status === "loading") return;

        // Cập nhật URL mới nhất nếu tab vẫn là trang web hợp lệ (giữ đúng /u/9/...)
        const liveUrl = (tab.url && /^https?:\/\//i.test(tab.url)) ? tab.url : (entry.lastUrl || entry.resetUrl);
        // Nếu tab bị Chrome chủ động ngủ đông (`tab.discarded`) do cạn RAM:
        // - Khi máy vẫn đang ở mức thiếu RAM khẩn cấp (`currentBridgeThrottleLevel >= 3`), đứng yên chờ RAM hồi phục!
        // - Khi RAM đã hạ nhiệt (`< 3`), đánh thức lại tab mà KHÔNG tính vào bộ đếm crash!
        if (tab.discarded) {
            if (currentBridgeThrottleLevel >= 3) {
                return;
            }
            await triggerTabRecovery(tabId, liveUrl, `${reason}:tab_discarded`, false, true);
            return;
        }
        chrome.tabs.sendMessage(tabId, { action: "get_bridge_status" }, async (resp) => {
            const err = chrome.runtime && chrome.runtime.lastError;
            if (!err && resp && resp.ok && resp.running) {
                // Tab hoàn toàn khỏe mạnh
                if (entry.recovering) {
                    await withBridgeStorageLock(async () => {
                        const m2 = await getBridgeTabsMap();
                        if (m2[key]) {
                            m2[key].recovering = false;
                            await saveBridgeTabsMap(m2);
                        }
                    });
                }
                return;
            }
            // Nếu tab còn sống nhưng content script vừa tải xong (VD: bấm F5 / Reload) mà chưa chạy worker -> bật luôn tại chỗ, KHÔNG reload lần 2!
            if (!err && resp && resp.ok && !resp.running) {
                startWorkerOnRecoveredTab(tabId, entry);
                return;
            }
            // Thử tiêm lại content_script.js tại chỗ trước (VD: vừa Reload Extension trong chrome://extensions làm mất context cũ)
            if (!tab.discarded && chrome.scripting && chrome.scripting.executeScript) {
                try {
                    await chrome.scripting.executeScript({ target: { tabId }, files: ["content_script.js"] });
                    setTimeout(() => startWorkerOnRecoveredTab(tabId, entry), 500);
                    return;
                } catch (reInjErr) {
                    // Tab thực sự bị Aw, Snap! crash hoặc trang lỗi -> chuyển xuống triggerTabRecovery
                }
            }
            // Mất liên lạc (Aw, Snap! Out of Memory / renderer chết) -> tự điều hướng về đúng resetUrl (/u/9/app?hl=vi&pageId=none)
            await triggerTabRecovery(tabId, liveUrl, err ? `${reason}:${err.message}` : `${reason}:worker_stopped`, true);
        });
    });
}

function isSupportedAiTabUrl(rawUrl) {
    const u = String(rawUrl || "").toLowerCase();
    if (!/^https?:\/\//.test(u)) return false;
    return (
        u.includes("gemini.google.") ||
        u.includes("://grok.com") ||
        u.includes(".grok.com") ||
        u.includes("x.com/i/grok") ||
        u.includes("chatgpt.com") ||
        u.includes("chat.openai.com") ||
        u.includes("copilot.microsoft.com") ||
        u.includes("claude.ai") ||
        u.includes("perplexity.ai") ||
        u.includes("chat.deepseek.com") ||
        u.includes("aistudio.google.") ||
        u.includes("qwen.ai") ||
        u.includes("test.gemini.google.local")
    );
}

function reattachAllOpenAiTabs(reason) {
    if (!(chrome.tabs && chrome.tabs.query && chrome.scripting && chrome.scripting.executeScript)) return;
    chrome.tabs.query({}, (tabs) => {
        if (chrome.runtime && chrome.runtime.lastError) return;
        for (const tab of (tabs || [])) {
            if (!tab || !tab.id || tab.discarded || tab.status !== "complete") continue;
            if (!isSupportedAiTabUrl(tab.url)) continue;
            chrome.tabs.sendMessage(tab.id, { action: "get_bridge_status" }, (resp) => {
                const err = chrome.runtime && chrome.runtime.lastError;
                if (!err && resp && resp.ok) return; // Đã có content script sống
                chrome.scripting.executeScript({
                    target: { tabId: tab.id },
                    files: ["content_script.js"]
                }).then(() => {
                    console.log(`[BG] Đã tự gắn lại content_script.js cho tab #${tab.id} (${reason})`);
                }).catch(() => {});
            });
        }
    });
}

if (chrome.runtime && chrome.runtime.onInstalled) {
    chrome.runtime.onInstalled.addListener(() => {
        setTimeout(() => reattachAllOpenAiTabs("on_installed"), 400);
    });
}
setTimeout(() => reattachAllOpenAiTabs("sw_startup"), 600);

if (chrome.runtime && chrome.runtime.onConnect) {
    chrome.runtime.onConnect.addListener((port) => {
        if (!port) return;
        if (port.name === "askcpl-offscreen-anchor") {
            port.onMessage.addListener((msg) => {
                if (msg && msg.type === "offscreen_ping") {
                    try { port.postMessage({ type: "offscreen_pong", ts: Date.now() }); } catch (e) {}
                }
            });
            return;
        }
        if (port.name !== "askcpl-bridge-keepalive") return;
        bridgeKeepAlivePorts.add(port);
        const portTabId = port.sender && port.sender.tab ? port.sender.tab.id : null;
        ensureBridgeAlarm();
        syncRafPulseTicker();
        port.onMessage.addListener((msg) => {
            if (msg && (msg.type === "ping" || msg.type === "pong_tab")) {
                if (portTabId && typeof msg.jobActive === "boolean") {
                    if (msg.jobActive) activeJobTabIds.add(portTabId);
                    else activeJobTabIds.delete(portTabId);
                    syncRafPulseTicker();
                }
                if (msg.type === "ping") {
                    try { port.postMessage({ type: "pong", ts: Date.now() }); } catch (e) {}
                }
            } else if (msg && msg.type === "job_state" && portTabId) {
                if (msg.active) activeJobTabIds.add(portTabId);
                else activeJobTabIds.delete(portTabId);
                syncRafPulseTicker();
            }
        });
        port.onDisconnect.addListener(() => {
            bridgeKeepAlivePorts.delete(port);
            if (portTabId) {
                activeJobTabIds.delete(portTabId);
                syncRafPulseTicker();
                // Chờ 2.5s để phân biệt user đóng tab / bấm Dừng vs tab bị Aw, Snap! Out of Memory
                setTimeout(() => {
                    checkAndRecoverBridgeTab(portTabId, "port_disconnect");
                }, 2500);
            }
            clearBridgeAlarmIfIdle();
        });
    });
}

if (chrome.tabs && chrome.tabs.onRemoved) {
    chrome.tabs.onRemoved.addListener((tabId) => {
        activeJobTabIds.delete(tabId);
        syncRafPulseTicker();
        const key = String(tabId);
        withBridgeStorageLock(async () => {
            const map = await getBridgeTabsMap();
            if (map[key]) {
                delete map[key];
                await saveBridgeTabsMap(map);
                clearBridgeAlarmIfIdle();
            }
        });
    });
}

if (chrome.tabs && chrome.tabs.onUpdated) {
    chrome.tabs.onUpdated.addListener(async (tabId, changeInfo, tab) => {
        const key = String(tabId);
        let entry = null;
        if (changeInfo.url && /^https?:\/\//i.test(changeInfo.url)) {
            entry = await withBridgeStorageLock(async () => {
                const map = await getBridgeTabsMap();
                const cur = map[key];
                if (!cur || !cur.active) return null;
                cur.lastUrl = changeInfo.url;
                const nextReset = buildAccountPreservingResetUrl(changeInfo.url, cur.platform);
                if (nextReset) cur.resetUrl = nextReset;
                map[key] = cur;
                await saveBridgeTabsMap(map);
                return cur;
            });
        } else {
            const map = await getBridgeTabsMap();
            entry = map[key];
        }
        if (!entry || !entry.active) return;

        if (changeInfo.status === "loading") {
            markTabBootPulse(tabId, 25000);
        }

        if (changeInfo.status === "complete") {
            protectBridgeTabRuntime(tabId);
            if (entry.recovering) {
                setTimeout(async () => {
                    const latestMap = await getBridgeTabsMap();
                    const latestEntry = latestMap[key];
                    if (latestEntry && latestEntry.active) {
                        startWorkerOnRecoveredTab(tabId, latestEntry);
                    }
                }, 2600);
            }
        }
    });
}

if (chrome.alarms && chrome.alarms.onAlarm) {
    chrome.alarms.onAlarm.addListener(async (alarm) => {
        if (!alarm || alarm.name !== BRIDGE_ALARM_NAME) return;
        for (const port of Array.from(bridgeKeepAlivePorts)) {
            try {
                port.postMessage({ type: "alarm_tick", ts: Date.now() });
            } catch (e) {
                bridgeKeepAlivePorts.delete(port);
            }
        }
        // Lớp 2 Watchdog: rà tất cả các tab Bridge đang active trong storage (cứu tab ngay cả nếu SW vừa ngủ dậy)
        const map = await getBridgeTabsMap();
        for (const [tid, entry] of Object.entries(map)) {
            if (entry && entry.active) {
                checkAndRecoverBridgeTab(Number(tid), "alarm_watchdog");
            }
        }
        clearBridgeAlarmIfIdle();
    });
}

// ── Message Listener ──────────────────────────────────────────
let lastIdleTabDiscardAt = 0;

async function safeDiscardIdleBrowserTabs(senderTabId, force = false) {
    const now = Date.now();
    if (!force && (now - lastIdleTabDiscardAt) < 30000) {
        return { ok: true, skippedCooldown: true, discardedCount: 0 };
    }
    if (!(chrome.tabs && chrome.tabs.query && chrome.tabs.discard)) {
        return { ok: false, reason: "no_tabs_discard_api", discardedCount: 0 };
    }
    lastIdleTabDiscardAt = now;

    const protectedIds = new Set();
    if (senderTabId) protectedIds.add(Number(senderTabId));
    for (const tid of activeJobTabIds) protectedIds.add(Number(tid));
    try {
        const map = await getBridgeTabsMap();
        for (const [k, entry] of Object.entries(map || {})) {
            if (entry && entry.active) protectedIds.add(Number(k));
        }
    } catch (e) {}

    const aiDomainRe = /^https?:\/\/([^/]+\.)?(gemini\.google\.com|aistudio\.google\.com|chat\.qwen\.ai|qwen\.ai|grok\.com|chatgpt\.com|copilot\.microsoft\.com|claude\.ai|perplexity\.ai|chat\.deepseek\.com)(\/|$)/i;
    const allTabs = await new Promise((resolve) => {
        try {
            chrome.tabs.query({}, (tabs) => resolve(Array.isArray(tabs) ? tabs : []));
        } catch (e) {
            resolve([]);
        }
    });

    let discardedCount = 0;
    for (const tab of allTabs) {
        if (!tab || !tab.id) continue;
        if (protectedIds.has(Number(tab.id))) continue;
        if (tab.active || tab.pinned || tab.audible || tab.discarded) continue;
        const url = String(tab.url || "");
        if (!/^https?:\/\//i.test(url)) continue;
        if (aiDomainRe.test(url)) continue;

        const didDiscard = await new Promise((resolve) => {
            try {
                chrome.tabs.discard(tab.id, (res) => {
                    const err = chrome.runtime && chrome.runtime.lastError;
                    resolve(!err && Boolean(res));
                });
            } catch (e) {
                resolve(false);
            }
        });
        if (didDiscard) discardedCount++;
    }

    if (discardedCount > 0) {
        logToPopup(`🪶 [Bảo vệ RAM] Đã tạm ngủ đông ${discardedCount} tab nền không dùng để chừa RAM cho hệ thống & tab AI.`);
    }
    return { ok: true, discardedCount };
}

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {

    // ── Khắc phục lỗi Auto-Resume sai Tab: Trả về ID của Tab gọi lệnh ──
    if (request.action === "get_tab_id") {
        sendResponse({ tabId: sender.tab ? sender.tab.id : null });
        return true;
    }

    // ── Ping để giữ Service Worker (MV3) không ngủ ───────────────────
    if (request.action === "ping") {
        sendResponse({ status: "pong" });
        return true;
    }

    // ── Nhịp tim cố định 18s từ Offscreen Document (không bị bóp khi Chrome ẩn/Minimize) ──
    if (request.action === "offscreen_keepalive_tick") {
        for (const port of Array.from(bridgeKeepAlivePorts)) {
            try { port.postMessage({ type: "sw_keepalive_ping", ts: Date.now() }); } catch (e) {}
        }
        syncRafPulseTicker();
        sendResponse({ ok: true });
        return false;
    }

    // ── Timer miễn nhiễm Intensive Wake-Up Throttling khi tab không được chọn / tắt màn hình (document.hidden === true) ──
    if (request.action === "sw_delay") {
        const waitMs = Math.min(25000, Math.max(0, parseInt(request.ms, 10) || 0));
        setTimeout(() => {
            try { sendResponse({ ok: true, waited: waitMs }); } catch (e) {}
        }, waitMs);
        return true;
    }

    // ── Bật/tắt nhịp xung IPC raf_pulse khi tab nền đang thực thi lệnh AI ──
    if (request.action === "bridge_job_state") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (tid) {
            if (request.active) activeJobTabIds.add(tid);
            else activeJobTabIds.delete(tid);
            syncRafPulseTicker();
        }
        sendResponse({ ok: true });
        return false;
    }

    // ── Đồng bộ mức giảm tốc từ từ (0..3) để giãn xung raf_pulse khi máy nặng ──
    if (request.action === "bridge_set_throttle") {
        const lvl = Math.max(0, Math.min(3, parseInt(request.throttleLevel, 10) || 0));
        if (lvl !== currentBridgeThrottleLevel) {
            currentBridgeThrottleLevel = lvl;
            syncRafPulseTicker();
        }
        sendResponse({ ok: true, throttleLevel: currentBridgeThrottleLevel });
        return false;
    }

    // ── Ngủ đông các tab nền nhàn rỗi khi AskCpl phát hiện RAM trống của máy thấp (< 520MB đệm an toàn) ──
    if (request.action === "bridge_discard_idle_tabs") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        safeDiscardIdleBrowserTabs(tid, Boolean(request.force))
            .then((res) => { try { sendResponse(res); } catch (e) {} })
            .catch(() => { try { sendResponse({ ok: false, discardedCount: 0 }); } catch (e) {} });
        return true;
    }

    // ── Click New Chat trực tiếp trong MAIN world (đảm bảo Angular Router chuyển sang chat trắng kể cả khi tab ẩn!) ──
    if (request.action === "bridge_main_world_new_chat") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid || !(chrome.scripting && chrome.scripting.executeScript)) {
            sendResponse({ ok: false, clicked: false });
            return false;
        }
        const platform = String(request.platform || "auto").toLowerCase();
        chrome.scripting.executeScript({
            target: { tabId: tid },
            world: "MAIN",
            func: mainWorldClickNewChat,
            args: [{ platform }]
        }).then((res) => {
            const info = (res && res[0] && res[0].result) || { clicked: false };
            try { sendResponse({ ok: Boolean(info.clicked), ...info }); } catch (e) {}
        }).catch((err) => {
            try { sendResponse({ ok: false, clicked: false, error: String((err && err.message) || err) }); } catch (e) {}
        });
        return true;
    }

    // ── Bơm Prompt & Bấm Gửi trực tiếp trong MAIN world (hoạt động 100% khi tab KHÔNG được chọn / document.hasFocus() === false) ──
    if (request.action === "bridge_main_world_fill_and_send") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid || !(chrome.scripting && chrome.scripting.executeScript)) {
            sendResponse({ ok: false, reason: "no_scripting_or_tab" });
            return false;
        }
        const promptText = String(request.promptText || "");
        const platform = String(request.platform || "auto").toLowerCase();
        (async () => {
            try {
                protectBridgeTabRuntime(tid);
                const injRes = await chrome.scripting.executeScript({
                    target: { tabId: tid },
                    world: "MAIN",
                    func: mainWorldInjectPrompt,
                    args: [{ promptText, platform }]
                });
                const fillInfo = (injRes && injRes[0] && injRes[0].result) || { ok: false, filledLen: 0 };
                if (!fillInfo.ok) {
                    sendResponse({ ok: false, reason: fillInfo.reason || "main_fill_empty", fillInfo });
                    return;
                }
                // Chờ trên timer của Service Worker (KHÔNG bị bóp khi tab ẩn!) để Angular/React mở khóa nút Gửi rồi click trong MAIN world
                for (let attempt = 1; attempt <= 12; attempt++) {
                    await new Promise((r) => setTimeout(r, attempt === 1 ? 160 : 240));
                    // Nếu sau 1.2s nút Gửi vẫn khóa ở tab ẩn, kích hoạt tab trong nội bộ cửa sổ Chrome (KHÔNG cướp focus OS!) và bắn lại sự kiện input
                    if (attempt === 6 && chrome.tabs && chrome.tabs.update && tryAcquireTabFocusLock(tid, 8000)) {
                        try {
                            chrome.tabs.update(tid, { active: true }, () => {
                                void (chrome.runtime && chrome.runtime.lastError);
                            });
                        } catch (e) {}
                    }
                    const clickRes = await chrome.scripting.executeScript({
                        target: { tabId: tid },
                        world: "MAIN",
                        func: mainWorldClickSend,
                        args: [{
                            platform,
                            retriggerInput: attempt === 4 || attempt === 7,
                            allowEnterFallback: attempt >= 9
                        }]
                    });
                    const cInfo = (clickRes && clickRes[0] && clickRes[0].result) || { clicked: false };
                    if (cInfo.blocker) {
                        sendResponse({ ok: false, reason: cInfo.blocker, fillInfo });
                        return;
                    }
                    if (cInfo.clicked) {
                        sendResponse({ ok: true, method: fillInfo.method, filledLen: fillInfo.filledLen, sendVia: cInfo.via });
                        return;
                    }
                    if (cInfo.triedEnter) {
                        await new Promise((r) => setTimeout(r, 320));
                        const verRes = await chrome.scripting.executeScript({
                            target: { tabId: tid },
                            world: "MAIN",
                            func: mainWorldVerifyPostEnter,
                            args: [{ platform, beforeLen: cInfo.beforeLen || fillInfo.filledLen }]
                        });
                        const vInfo = (verRes && verRes[0] && verRes[0].result) || { sent: false };
                        if (vInfo.sent) {
                            sendResponse({ ok: true, method: fillInfo.method, filledLen: fillInfo.filledLen, sendVia: "enter_verified" });
                            return;
                        }
                    }
                }
                sendResponse({ ok: false, reason: "main_send_button_disabled", fillInfo });
            } catch (err) {
                sendResponse({ ok: false, reason: String((err && err.message) || err) });
            }
        })();
        return true;
    }

    // ── Đánh thức hydration tại chỗ khi tab ẩn quá lâu (không cướp focus cửa sổ khác, không reload mù!) ──
    if (request.action === "bridge_wake_and_rehydrate") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid) {
            sendResponse({ ok: false, reason: "no_tab" });
            return false;
        }
        protectBridgeTabRuntime(tid);
        if (chrome.tabs && chrome.tabs.update && tryAcquireTabFocusLock(tid, 8000)) {
            try {
                chrome.tabs.update(tid, { active: true }, () => {
                    void (chrome.runtime && chrome.runtime.lastError);
                });
            } catch (e) {}
        }
        sendResponse({ ok: true, tabId: tid });
        return false;
    }

    // ── Đăng ký phiên Bridge vào Crash Watchdog + Sticky Auto-Reconnect (nhớ đúng URL /u/9/...) ──
    if (request.action === "bridge_session_register") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid) {
            sendResponse({ ok: false, reason: "no_tab" });
            return false;
        }
        const rawUrl = String(request.url || (sender.tab && sender.tab.url) || "");
        const plat = String(request.platform || "auto").toLowerCase();
        const resetUrl = buildAccountPreservingResetUrl(rawUrl, plat);
        const entryPort = parseInt(request.port, 10) || 5688;
        const entryToken = String(request.token || "");
        withBridgeStorageLock(async () => {
            const map = await getBridgeTabsMap();
            const prev = map[String(tid)] || {};
            map[String(tid)] = {
                tabId: tid,
                port: entryPort,
                token: entryToken,
                platform: plat,
                lastUrl: rawUrl || prev.lastUrl || "",
                resetUrl: resetUrl || prev.resetUrl || rawUrl,
                active: true,
                recovering: false,
                startedAt: prev.startedAt || Date.now(),
                recoveryTs: prev.recoveryTs || []
            };
            await saveBridgeTabsMap(map);
            const prevSticky = await getBridgeSticky();
            const byPlatform = Object.assign({}, (prevSticky && prevSticky.byPlatform) || {});
            byPlatform[plat] = {
                enabled: true,
                port: entryPort,
                token: entryToken,
                platform: plat,
                updatedAt: Date.now()
            };
            await saveBridgeSticky({
                enabled: true,
                port: entryPort,
                token: entryToken,
                platform: plat,
                byPlatform,
                updatedAt: Date.now()
            });
            ensureBridgeAlarm();
            protectBridgeTabRuntime(tid);
            sendResponse({ ok: true, tabId: tid, resetUrl: map[String(tid)].resetUrl });
        });
        return true;
    }

    // ── Ghi nhận 1 bài xong thành công -> reset bộ đếm crash & cập nhật URL ──
    if (request.action === "bridge_session_job_ok") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid) { sendResponse({ ok: false }); return false; }
        withBridgeStorageLock(async () => {
            const map = await getBridgeTabsMap();
            const entry = map[String(tid)];
            if (entry) {
                const rawUrl = String(request.url || "");
                if (rawUrl && /^https?:\/\//i.test(rawUrl)) {
                    entry.lastUrl = rawUrl;
                    entry.resetUrl = buildAccountPreservingResetUrl(rawUrl, entry.platform) || entry.resetUrl;
                }
                entry.recoveryTs = [];
                entry.lastJobOkAt = Date.now();
                map[String(tid)] = entry;
                await saveBridgeTabsMap(map);
            }
            sendResponse({ ok: true });
        });
        return true;
    }

    // ── User chủ động bấm Dừng Bridge -> gỡ khỏi Watchdog & tắt Sticky để KHÔNG tự bật lại ──
    if (request.action === "bridge_session_stop") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        withBridgeStorageLock(async () => {
            const map = await getBridgeTabsMap();
            const stoppedEntry = tid ? map[String(tid)] : null;
            const stoppedPlat = String(request.platform || (stoppedEntry && stoppedEntry.platform) || "").toLowerCase();
            if (tid) {
                delete map[String(tid)];
                await saveBridgeTabsMap(map);
            }
            const prevSticky = await getBridgeSticky();
            const byPlatform = Object.assign({}, (prevSticky && prevSticky.byPlatform) || {});
            if (stoppedPlat && byPlatform[stoppedPlat]) {
                byPlatform[stoppedPlat] = Object.assign({}, byPlatform[stoppedPlat], { enabled: false, updatedAt: Date.now() });
                const anyStillEnabled = Object.values(byPlatform).some((p) => p && p.enabled);
                await saveBridgeSticky(Object.assign({}, prevSticky, {
                    enabled: anyStillEnabled,
                    byPlatform,
                    updatedAt: Date.now()
                }));
            } else {
                for (const k of Object.keys(byPlatform)) {
                    if (byPlatform[k]) byPlatform[k] = Object.assign({}, byPlatform[k], { enabled: false });
                }
                await saveBridgeSticky(Object.assign({}, prevSticky, {
                    enabled: false,
                    byPlatform,
                    updatedAt: Date.now()
                }));
            }
            clearBridgeAlarmIfIdle();
            sendResponse({ ok: true });
        });
        return true;
    }

    // ── Kiểm tra Sticky Auto-Reconnect khi mở lại Chrome hoặc mở tab AI mới ──
    if (request.action === "bridge_should_sticky_autostart") {
        const senderTabId = sender && sender.tab ? sender.tab.id : null;
        const reqPlat = String(request.platform || "").toLowerCase();
        (async () => {
            const sticky = await getBridgeSticky();
            if (!sticky || !sticky.enabled) {
                sendResponse({ shouldStart: false, reason: "sticky_disabled" });
                return;
            }
            const byPlat = (sticky.byPlatform && typeof sticky.byPlatform === "object") ? sticky.byPlatform : null;
            let platCfg = (byPlat && reqPlat && byPlat[reqPlat]) ? byPlat[reqPlat] : null;
            if (!platCfg) {
                if (byPlat && reqPlat && Object.keys(byPlat).length > 0) {
                    sendResponse({ shouldStart: false, reason: "platform_not_sticky" });
                    return;
                }
                if (sticky.platform && sticky.platform !== "auto" && reqPlat && sticky.platform !== reqPlat) {
                    sendResponse({ shouldStart: false, reason: "platform_mismatch" });
                    return;
                }
                platCfg = sticky;
            }
            if (!platCfg.enabled || !platCfg.token) {
                sendResponse({ shouldStart: false, reason: "platform_disabled_or_no_token" });
                return;
            }

            // Kiểm tra xem có tab nào KHÁC cùng nền tảng đang thực sự chạy Bridge Worker không (tránh cướp tab cá nhân thứ 2)
            const map = await getBridgeTabsMap();
            let mapDirty = false;
            for (const [tid, entry] of Object.entries(map)) {
                const numTid = Number(tid);
                if (!entry || !entry.active || numTid === senderTabId) continue;
                if (reqPlat && entry.platform && entry.platform !== "auto" && entry.platform !== reqPlat) continue;
                const probe = await probeTabBridgeRunning(numTid, 1500);
                if (!probe.exists) {
                    delete map[tid];
                    mapDirty = true;
                    continue;
                }
                if (probe.running || (probe.loading && (Date.now() - (entry.startedAt || 0)) < 30000)) {
                    if (mapDirty) await saveBridgeTabsMap(map);
                    sendResponse({ shouldStart: false, reason: "another_tab_active", activeTabId: numTid });
                    return;
                }
            }
            if (mapDirty) await saveBridgeTabsMap(map);

            sendResponse({
                shouldStart: true,
                cfg: {
                    port: parseInt(platCfg.port || sticky.port, 10) || 5688,
                    token: String(platCfg.token || sticky.token || ""),
                    platform: reqPlat || platCfg.platform || "auto"
                }
            });
        })();
        return true;
    }

    // ── Xả RAM định kỳ giữa các bài HOẶC điều hướng nhanh cùng tab khi dọn New Chat đầu bài ──
    if (request.action === "bridge_request_memory_refresh") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid) { sendResponse({ ok: false }); return false; }
        const targetUrl = String(request.url || (sender.tab && sender.tab.url) || "");
        const sameTabNavigate = Boolean(request.sameTabNavigate);
        // Trả lời ngay trước khi điều hướng/đóng tab cũ để content_script không bị ngắt kênh IPC giữa chừng!
        sendResponse({ ok: true, scheduled: true, sameTabNavigate });
        if (sameTabNavigate) {
            withBridgeStorageLock(async () => {
                const map = await getBridgeTabsMap();
                const entry = map[String(tid)];
                const finalUrl = buildAccountPreservingResetUrl(targetUrl, entry && entry.platform) || targetUrl;
                if (entry) {
                    entry.lastUrl = finalUrl;
                    entry.resetUrl = finalUrl;
                    entry.recovering = true;
                    entry.recoveringSince = Date.now();
                    map[String(tid)] = entry;
                    await saveBridgeTabsMap(map);
                }
                ensureBridgeAlarm();
                markTabBootPulse(tid, 24000);
                protectBridgeTabRuntime(tid);
                if (chrome.tabs && chrome.tabs.update && finalUrl) {
                    chrome.tabs.update(tid, { url: finalUrl, autoDiscardable: false }, () => {
                        void (chrome.runtime && chrome.runtime.lastError);
                    });
                }
            });
            return false;
        }
        setTimeout(() => {
            triggerTabRecovery(tid, targetUrl, "periodic_memory_refresh", false).catch(() => {});
        }, 40);
        return false;
    }

    // ── Đánh thức tab AI khi bị kẹt ở nền (chỉ bật tab trong Chrome, không cướp focus app ngoài) ──
    if (request.action === "bridge_wake_tab") {
        const tid = sender && sender.tab ? sender.tab.id : null;
        if (!tid || !chrome.tabs || !chrome.tabs.update) {
            sendResponse({ ok: false, reason: "no_tab" });
            return false;
        }
        chrome.tabs.update(tid, { active: true }, (tab) => {
            const err = chrome.runtime && chrome.runtime.lastError;
            if (err) {
                sendResponse({ ok: false, error: err.message });
            } else {
                sendResponse({ ok: true, tabId: tid, windowId: tab ? tab.windowId : null });
            }
        });
        return true;
    }

    // ── Bridge 0-API HTTP Proxy (vượt Mixed Content / Private Network Access / CSP từ trang HTTPS) ──
    if (request.action === "bridge_api_fetch") {
        const url = String(request.url || "");
        if (!/^http:\/\/(?:127\.0\.0\.1|localhost):\d+\/api\/(?:bridge\/|save_day_content\b)/i.test(url)) {
            sendResponse({ ok: false, status: 403, data: { error: "blocked_non_local_bridge_url" } });
            return true;
        }
        const method = String(request.method || "GET").toUpperCase();
        const headers = Object.assign({}, request.headers || {});
        if (method === "GET" || method === "HEAD") {
            delete headers["Content-Type"];
            delete headers["content-type"];
        }
        const timeoutMs = Math.max(2000, Math.min(25000, parseInt(request.timeoutMs, 10) || 8000));
        const ctrl = (typeof AbortController !== "undefined") ? new AbortController() : null;
        const timer = ctrl ? setTimeout(() => ctrl.abort(), timeoutMs) : null;
        const fetchOpts = {
            method,
            headers,
            cache: "no-store",
            ...(ctrl ? { signal: ctrl.signal } : {})
        };
        if (request.body !== undefined && request.body !== null && method !== "GET" && method !== "HEAD") {
            fetchOpts.body = typeof request.body === "string" ? request.body : JSON.stringify(request.body);
        }
        fetch(url, fetchOpts)
            .then(async (resp) => {
                if (timer) clearTimeout(timer);
                const raw = await resp.text();
                let data;
                try { data = JSON.parse(raw); } catch (e) { data = { raw }; }
                sendResponse({ ok: resp.ok, status: resp.status, data });
            })
            .catch((err) => {
                if (timer) clearTimeout(timer);
                const msg = (err && err.name === "AbortError")
                    ? `bridge_fetch_timeout_${timeoutMs}ms`
                    : String(err && err.message ? err.message : err);
                sendResponse({ ok: false, status: 0, error: msg, data: { error: msg } });
            });
        return true;
    }

    // ── Tải file HTML của 1 ngày học ──────────────────────────
    if (request.action === "download_html") {
        const fullHtml = buildDayHtml(
            request.rawContent,
            request.dayLabel,
            request.agentName,
            request.timestamp,
            request.totalDays
        );
        dataUriDownload(fullHtml, "text/html;charset=utf-8", request.filename);
        sendResponse({ status: "downloading_html" });
        return true;
    }

    // ── Tải file HTML duy nhất (trích xuất thủ công từ popup) ──
    // saveAs: true KHÔNG hoạt động trong MV3 SW (không có user gesture).
    // Dùng dataUriDownload (pattern chuẩn giống day files) — file về Downloads folder với tên đã đặt.
    else if (request.action === "download_single_html") {
        const fullHtml = buildDayHtml(
            request.rawContent,
            request.dayLabel || "Trích xuất",
            request.agentName || "Manual Extract",
            request.timestamp,
            1
        );
        dataUriDownload(fullHtml, "text/html;charset=utf-8", request.filename, "uniquify");
        sendResponse({ status: "downloading_single_html" });
        return true;
    }

    // ── Cập nhật index.html — stagger 2s ──────────────────────
    else if (request.action === "download_index") {
        setTimeout(() => {
            const html = buildIndexHtml(
                request.agentName,
                request.folderName,
                request.days || [],
                request.timestamp
            );
            dataUriDownload(html, "text/html;charset=utf-8", request.filename);
        }, 2000);
        sendResponse({ status: "queued_index" });
        return true;
    }

    // ── Cập nhật session.json — stagger 4s ────────────────────
    else if (request.action === "download_session") {
        setTimeout(() => {
            dataUriDownload(request.data, "application/json;charset=utf-8", request.filename);
        }, 4000);
        sendResponse({ status: "queued_session" });
        return true;
    }

    // ── [Legacy] Nút Recover ──────────────────────────────────
    else if (request.action === "download_json") {
        dataUriDownload(request.data, "application/json", request.filename, "uniquify");
        sendResponse({ status: "downloading" });
        return true;
    }

    // Không giữ mở kênh MV3 cho các tin nhắn chỉ dành cho popup (add_log, update_status, ...)
    return false;
});
