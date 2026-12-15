// background.js — MV3 Service Worker for MakingMovie Flow Bridge
const DEFAULT_SLOT = "slot_1";
const DEFAULT_PORT = 5695;
const ALARM_NAME = "mm_flow_keepalive_alarm";
const keepAlivePorts = new Set();
let powerKeepAwakeActive = false;

async function readLocalBootstrapConfig() {
  try {
    if (!chrome.runtime || !chrome.runtime.getURL) return null;
    const resp = await fetch(chrome.runtime.getURL("_local_bridge_config.json"), {
      cache: "no-store"
    });
    if (!resp.ok) return null;
    const obj = await resp.json();
    if (obj && typeof obj === "object") return obj;
  } catch (e) {}
  return null;
}

function getConfig() {
  return new Promise((resolve) => {
    chrome.storage.local.get(
      ["mm_slot", "mm_port", "mm_token", "mm_paused", "mm_pending_switch"],
      async (res) => {
        const data = res || {};
        let tok = String(data.mm_token || "").trim();
        let port = parseInt(data.mm_port, 10) || DEFAULT_PORT;
        if (!tok) {
          const boot = await readLocalBootstrapConfig();
          if (boot && boot.mm_token) {
            tok = String(boot.mm_token).trim();
            if (!data.mm_port && boot.mm_port) {
              port = parseInt(boot.mm_port, 10) || DEFAULT_PORT;
            }
            chrome.storage.local.set({ mm_token: tok, mm_port: port }, () => {});
          }
        }
        resolve({
          mm_slot: String(data.mm_slot || DEFAULT_SLOT).trim() || DEFAULT_SLOT,
          mm_port: port,
          mm_token: tok,
          mm_paused: Boolean(data.mm_paused),
          mm_pending_switch: data.mm_pending_switch || null
        });
      }
    );
  });
}

function injectIntoExistingFlowTabs() {
  if (!chrome.tabs || !chrome.tabs.query || !chrome.scripting || !chrome.scripting.executeScript) {
    return;
  }
  chrome.tabs.query(
    {
      url: [
        "https://flow.google.com/*",
        "https://*.flow.google.com/*",
        "https://labs.google/*",
        "https://*.labs.google/*",
        "https://flow.google/*"
      ]
    },
    (tabs) => {
      void (chrome.runtime && chrome.runtime.lastError);
      for (const tab of tabs || []) {
        if (!tab || !tab.id) continue;
        chrome.scripting
          .executeScript({
            target: { tabId: tab.id },
            world: "MAIN",
            files: ["raf_awake_main.js"]
          })
          .catch(() => {});
        chrome.scripting
          .executeScript({
            target: { tabId: tab.id },
            files: ["flow_content.js"]
          })
          .catch(() => {});
      }
    }
  );
}

if (chrome.runtime && chrome.runtime.onInstalled) {
  chrome.runtime.onInstalled.addListener(() => {
    injectIntoExistingFlowTabs();
  });
}
injectIntoExistingFlowTabs();

function setConfig(patch) {
  return new Promise((resolve) => {
    const update = {};
    if (patch.mm_slot !== undefined) {
      update.mm_slot = String(patch.mm_slot || DEFAULT_SLOT).trim() || DEFAULT_SLOT;
    }
    if (patch.mm_port !== undefined) {
      const p = parseInt(patch.mm_port, 10);
      if (p >= 1 && p <= 65535) update.mm_port = p;
    }
    if (patch.mm_token !== undefined) {
      update.mm_token = String(patch.mm_token || "").trim();
    }
    if (patch.mm_paused !== undefined) {
      update.mm_paused = Boolean(patch.mm_paused);
    }
    if (patch.mm_pending_switch !== undefined) {
      update.mm_pending_switch = patch.mm_pending_switch;
    }
    chrome.storage.local.set(update, () => resolve(update));
  });
}

function syncPowerAndAlarm() {
  const hasWorkers = keepAlivePorts.size > 0;
  if (hasWorkers) {
    if (chrome.alarms && chrome.alarms.create) {
      try {
        chrome.alarms.create(ALARM_NAME, { periodInMinutes: 0.5 });
      } catch (e) {}
    }
    if (chrome.power && chrome.power.requestKeepAwake && !powerKeepAwakeActive) {
      try {
        chrome.power.requestKeepAwake("system");
        powerKeepAwakeActive = true;
      } catch (e) {}
    }
  } else {
    if (chrome.alarms && chrome.alarms.clear) {
      try {
        chrome.alarms.clear(ALARM_NAME);
      } catch (e) {}
    }
    if (chrome.power && chrome.power.releaseKeepAwake && powerKeepAwakeActive) {
      try {
        chrome.power.releaseKeepAwake();
        powerKeepAwakeActive = false;
      } catch (e) {}
    }
  }
}

if (chrome.alarms && chrome.alarms.onAlarm) {
  chrome.alarms.onAlarm.addListener((alarm) => {
    if (!alarm || alarm.name !== ALARM_NAME) return;
    for (const port of Array.from(keepAlivePorts)) {
      try {
        port.postMessage({ type: "alarm_tick", ts: Date.now() });
      } catch (e) {
        keepAlivePorts.delete(port);
      }
    }
    syncPowerAndAlarm();
  });
}

if (chrome.runtime && chrome.runtime.onConnect) {
  chrome.runtime.onConnect.addListener((port) => {
    if (!port || port.name !== "mm-flow-keepalive") return;
    keepAlivePorts.add(port);
    syncPowerAndAlarm();
    port.onMessage.addListener((msg) => {
      if (msg && msg.type === "ping") {
        try {
          port.postMessage({ type: "pong", ts: Date.now() });
        } catch (e) {}
      }
    });
    port.onDisconnect.addListener(() => {
      keepAlivePorts.delete(port);
      syncPowerAndAlarm();
    });
  });
}

async function performLocalBridgeFetch(url, options = {}) {
  if (!/^http:\/\/(?:127\.0\.0\.1|localhost):\d+\/api\/flow\//i.test(url)) {
    return {
      ok: false,
      status: 403,
      error: "blocked_non_local_flow_url",
      data: { error: "blocked_non_local_flow_url" }
    };
  }
  const cfg = await getConfig();
  const method = String(options.method || "GET").toUpperCase();
  const headers = Object.assign({}, options.headers || {});
  if (cfg.mm_token && !headers["X-MakingMovie-Bridge"]) {
    headers["X-MakingMovie-Bridge"] = cfg.mm_token;
  }
  if (method !== "GET" && method !== "HEAD" && !headers["Content-Type"]) {
    headers["Content-Type"] = "application/json";
  }

  const timeoutMs = Math.max(
    1500,
    Math.min(30000, parseInt(options.timeoutMs, 10) || 10000)
  );
  const ctrl = typeof AbortController !== "undefined" ? new AbortController() : null;
  const timer = ctrl ? setTimeout(() => ctrl.abort(), timeoutMs) : null;
  const fetchOpts = {
    method,
    headers,
    cache: "no-store",
    ...(ctrl ? { signal: ctrl.signal } : {})
  };
  if (
    options.body !== undefined &&
    options.body !== null &&
    method !== "GET" &&
    method !== "HEAD"
  ) {
    fetchOpts.body =
      typeof options.body === "string" ? options.body : JSON.stringify(options.body);
  }

  try {
    const resp = await fetch(url, fetchOpts);
    if (timer) clearTimeout(timer);
    const raw = await resp.text();
    let data;
    try {
      data = JSON.parse(raw);
    } catch (e) {
      data = { raw };
    }
    return { ok: resp.ok, status: resp.status, data };
  } catch (err) {
    if (timer) clearTimeout(timer);
    const msg =
      err && err.name === "AbortError"
        ? `bridge_fetch_timeout_${timeoutMs}ms`
        : String(err && err.message ? err.message : err);
    return { ok: false, status: 0, error: msg, data: { error: msg } };
  }
}

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (!request || typeof request !== "object") return false;

  if (request.action === "sw_delay") {
    const waitMs = Math.min(25000, Math.max(0, parseInt(request.ms, 10) || 0));
    setTimeout(() => {
      try {
        sendResponse({ ok: true, waited: waitMs });
      } catch (e) {}
    }, waitMs);
    return true;
  }

  if (request.action === "mm_get_config") {
    getConfig()
      .then((cfg) => sendResponse({ ok: true, config: cfg }))
      .catch(() => sendResponse({ ok: false }));
    return true;
  }

  if (request.action === "mm_set_config") {
    setConfig(request.config || {})
      .then(async () => {
        const cfg = await getConfig();
        sendResponse({ ok: true, config: cfg });
      })
      .catch(() => sendResponse({ ok: false }));
    return true;
  }

  if (request.action === "mm_api_fetch") {
    const url = String(request.url || "");
    performLocalBridgeFetch(url, {
      method: request.method,
      headers: request.headers,
      body: request.body,
      timeoutMs: request.timeoutMs
    }).then((result) => {
      try {
        sendResponse(result);
      } catch (e) {}
    });
    return true;
  }

  if (request.action === "mm_test_ping") {
    getConfig()
      .then((cfg) => {
        const port = parseInt(request.port, 10) || cfg.mm_port || DEFAULT_PORT;
        return performLocalBridgeFetch(`http://127.0.0.1:${port}/api/flow/health`, {
          method: "GET",
          timeoutMs: 4000
        });
      })
      .then((result) => {
        try {
          sendResponse(result);
        } catch (e) {}
      });
    return true;
  }

  if (request.action === "mm_fetch_media_b64") {
    const mediaUrl = String(request.url || "").trim();
    if (!/^https:\/\/([a-z0-9.-]*\.)?(flow-content\.google|flow\.google\.com|googleapis\.com|googleusercontent\.com)\//i.test(mediaUrl)) {
      sendResponse({ ok: false, error: "disallowed_media_domain" });
      return false;
    }
    const minBytes = Math.max(256, parseInt(request.minBytes, 10) || 1024);
    fetch(mediaUrl, { credentials: "include", cache: "no-store" })
      .then(async (resp) => {
        if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
        const buf = await resp.arrayBuffer();
        const bytes = new Uint8Array(buf);
        if (bytes.length < minBytes) throw new Error("buffer_too_small");
        let binary = "";
        const chunk = 8192;
        for (let i = 0; i < bytes.length; i += chunk) {
          binary += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
        }
        const b64 = btoa(binary);
        sendResponse({ ok: true, video_b64: b64, image_b64: b64, size: bytes.length });
      })
      .catch((err) => {
        try {
          sendResponse({ ok: false, error: String(err && err.message ? err.message : err) });
        } catch (e) {}
      });
    return true;
  }

  if (request.action === "mm_tab_pulse") {
    const tid = sender && sender.tab ? sender.tab.id : null;
    if (tid && chrome.scripting && chrome.scripting.executeScript) {
      chrome.scripting
        .executeScript({
          target: { tabId: tid },
          world: "MAIN",
          func: () => {
            try {
              window.postMessage({ __mmRafPulse: 1 }, "*");
            } catch (e) {}
          }
        })
        .catch(() => {});
    }
    sendResponse({ ok: Boolean(tid) });
    return false;
  }

  if (request.action === "mm_navigate_tab") {
    const targetUrl = String(request.url || "").trim();
    if (!/^https:\/\/([a-z0-9.-]*\.)?(flow\.google\.com|flow\.google|labs\.google)\//i.test(targetUrl)) {
      sendResponse({ ok: false, error: "disallowed_navigation_url" });
      return false;
    }
    const tid = sender && sender.tab ? sender.tab.id : null;
    if (tid && chrome.tabs && chrome.tabs.update) {
      chrome.tabs.update(tid, { url: targetUrl }, () => {
        const err = chrome.runtime && chrome.runtime.lastError ? chrome.runtime.lastError.message : "";
        sendResponse({ ok: !err, error: err || "" });
      });
      return true;
    }
    sendResponse({ ok: false, error: "tab_not_found" });
    return false;
  }

  return false;
});
