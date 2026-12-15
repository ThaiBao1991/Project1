// raf_awake_main.js — MAIN world, run_at: document_start
// Prevents background tab throttling via visibilityState shim + MessageChannel rAF loop.
(function () {
  if (window.__MM_FLOW_RAF_SHIM__) return;
  window.__MM_FLOW_RAF_SHIM__ = true;

  const origHiddenDesc = Object.getOwnPropertyDescriptor(Document.prototype, "hidden");
  const origVisDesc = Object.getOwnPropertyDescriptor(Document.prototype, "visibilityState");
  const origHiddenGetter =
    origHiddenDesc && typeof origHiddenDesc.get === "function"
      ? origHiddenDesc.get.bind(document)
      : null;
  const origVisGetter =
    origVisDesc && typeof origVisDesc.get === "function"
      ? origVisDesc.get.bind(document)
      : null;

  function realIsHidden() {
    try {
      if (origHiddenGetter && origHiddenGetter()) return true;
      if (origVisGetter && origVisGetter() === "hidden") return true;
      return false;
    } catch (e) {
      return false;
    }
  }
  window.__MM_REAL_IS_HIDDEN__ = realIsHidden;

  try {
    Object.defineProperty(Document.prototype, "hidden", {
      configurable: true,
      enumerable: true,
      get: function () {
        return false;
      }
    });
    Object.defineProperty(Document.prototype, "visibilityState", {
      configurable: true,
      enumerable: true,
      get: function () {
        return "visible";
      }
    });
    Object.defineProperty(Document.prototype, "webkitHidden", {
      configurable: true,
      enumerable: true,
      get: function () {
        return false;
      }
    });
    Object.defineProperty(Document.prototype, "webkitVisibilityState", {
      configurable: true,
      enumerable: true,
      get: function () {
        return "visible";
      }
    });
  } catch (e) {}

  const blockHiddenVisibility = (ev) => {
    if (realIsHidden()) {
      try {
        ev.stopImmediatePropagation();
      } catch (e) {}
    } else {
      flushHiddenRaf();
    }
  };
  document.addEventListener("visibilitychange", blockHiddenVisibility, true);
  window.addEventListener("visibilitychange", blockHiddenVisibility, true);

  const nativeRaf = window.requestAnimationFrame
    ? window.requestAnimationFrame.bind(window)
    : null;
  const nativeCancel = window.cancelAnimationFrame
    ? window.cancelAnimationFrame.bind(window)
    : null;
  if (!nativeRaf) return;

  const rafCallbacks = new Map();
  const fallbackTimers = new Map();
  let nextShimId = 920000000;
  let lastFlushAt = 0;
  let burstCount = 0;
  const MAX_MC_BURST = 24;
  let mcPending = false;

  const mc = typeof MessageChannel !== "undefined" ? new MessageChannel() : null;
  if (mc) {
    mc.port1.onmessage = function () {
      mcPending = false;
      flushHiddenRaf();
    };
  }

  function nowMs() {
    return typeof performance !== "undefined" && performance.now
      ? performance.now()
      : Date.now();
  }

  function flushHiddenRaf() {
    const now = nowMs();
    if (now - lastFlushAt >= 16) {
      burstCount = 0;
    }
    lastFlushAt = now;
    if (rafCallbacks.size === 0) return;
    const entries = Array.from(rafCallbacks.entries());
    rafCallbacks.clear();
    const ts = lastFlushAt;
    for (const [id, cb] of entries) {
      const tm = fallbackTimers.get(id);
      if (tm !== undefined) {
        clearTimeout(tm);
        fallbackTimers.delete(id);
      }
      try {
        cb(ts);
      } catch (e) {
        setTimeout(() => {
          throw e;
        }, 0);
      }
    }
  }

  window.addEventListener("message", (ev) => {
    if (ev && ev.data && ev.data.__mmRafPulse === 1) {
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
    if (nowMs() - lastFlushAt >= 16) {
      burstCount = 0;
    }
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

  // --- MAIN-world media URL observer (captures blob:, <video>.src, and RPC signed .mp4 URLs) ---
  const capturedMedia = [];
  const MAX_CAPTURED_MEDIA = 40;

  function looksLikeVideoUrl(u) {
    if (!u || typeof u !== "string") return false;
    const s = u.trim();
    if (!s || s.length < 8) return false;
    if (/(\/banners\/|gstatic\.com\/aitestkitchen\/website\/|zero_states\/)/i.test(s)) {
      return false;
    }
    if (s.startsWith("blob:") || s.startsWith("data:video/")) return true;
    if (!/^https?:\/\//i.test(s)) return false;
    if (/flow-content\.google\/video\//i.test(s)) return true;
    if (/\.(mp4|webm)(\?|#|$)/i.test(s)) return true;
    if (
      /(videoplayback|mime=video|video%2Fmp4|storage\.googleapis\.com\/.*video|googleusercontent\.com\/.*=m\d+)/i.test(
        s
      )
    ) {
      return true;
    }
    return false;
  }

  function recordMediaUrl(rawUrl, source) {
    try {
      if (!rawUrl || typeof rawUrl !== "string") return;
      const clean = rawUrl
        .replace(/\\u003d/gi, "=")
        .replace(/\\u0026/gi, "&")
        .replace(/\\\//g, "/")
        .trim();
      if (!looksLikeVideoUrl(clean)) return;
      const ts = Date.now();
      const existing = capturedMedia.find((item) => item.url === clean);
      if (existing) {
        existing.ts = ts;
      } else {
        capturedMedia.push({ url: clean, source: String(source || "main"), ts });
        if (capturedMedia.length > MAX_CAPTURED_MEDIA) {
          capturedMedia.shift();
        }
      }
      window.__MM_CAPTURED_MEDIA__ = capturedMedia.slice();
      window.postMessage(
        { __mmMediaDetected: 1, url: clean, source: String(source || "main"), ts },
        "*"
      );
    } catch (e) {}
  }

  function scanTextForVideoUrls(text, source) {
    if (!text || typeof text !== "string" || text.length < 16) return;
    try {
      const normalized = text
        .replace(/\\u003d/gi, "=")
        .replace(/\\u0026/gi, "&")
        .replace(/\\\//g, "/");
      const mp4Regex = /https:\/\/[^\s"'<>\\]+?(?:\.mp4|videoplayback|mime=video)[^\s"'<>\\]*/gi;
      let m;
      let count = 0;
      while ((m = mp4Regex.exec(normalized)) !== null && count < 8) {
        count++;
        recordMediaUrl(m[0], source);
      }
    } catch (e) {}
  }

  try {
    if (window.URL && typeof window.URL.createObjectURL === "function") {
      const origCreateObjUrl = window.URL.createObjectURL.bind(window.URL);
      window.URL.createObjectURL = function (obj) {
        const outUrl = origCreateObjUrl(obj);
        try {
          if (obj && typeof obj.type === "string" && obj.type.toLowerCase().startsWith("video/")) {
            recordMediaUrl(outUrl, "blob_video");
          }
        } catch (e) {}
        return outUrl;
      };
    }
  } catch (e) {}

  try {
    if (typeof HTMLMediaElement !== "undefined") {
      const mediaSrcDesc = Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype, "src");
      if (mediaSrcDesc && typeof mediaSrcDesc.set === "function") {
        Object.defineProperty(HTMLMediaElement.prototype, "src", {
          configurable: true,
          enumerable: true,
          get: mediaSrcDesc.get,
          set: function (val) {
            recordMediaUrl(String(val || ""), "video_src");
            return mediaSrcDesc.set.call(this, val);
          }
        });
      }
    }
  } catch (e) {}

  try {
    if (typeof window.fetch === "function") {
      const origFetch = window.fetch.bind(window);
      window.fetch = async function (...args) {
        const resp = await origFetch(...args);
        try {
          const ct = String((resp.headers && resp.headers.get("content-type")) || "").toLowerCase();
          if (ct.startsWith("video/") && resp.url) {
            recordMediaUrl(resp.url, "fetch_video");
          } else if (
            resp.url &&
            /(batchexecute|aisandbox|flow\.google|labs\.google)/i.test(resp.url) &&
            (ct.includes("json") || ct.includes("text") || ct.includes("javascript"))
          ) {
            resp
              .clone()
              .text()
              .then((txt) => scanTextForVideoUrls(txt, "fetch_rpc"))
              .catch(() => {});
          }
        } catch (e) {}
        return resp;
      };
    }
  } catch (e) {}

  try {
    if (typeof XMLHttpRequest !== "undefined") {
      const origOpen = XMLHttpRequest.prototype.open;
      const origSend = XMLHttpRequest.prototype.send;
      XMLHttpRequest.prototype.open = function (method, url, ...rest) {
        this.__mmReqUrl = String(url || "");
        return origOpen.call(this, method, url, ...rest);
      };
      XMLHttpRequest.prototype.send = function (...args) {
        this.addEventListener("load", function () {
          try {
            const ct = String(this.getResponseHeader("content-type") || "").toLowerCase();
            if (ct.startsWith("video/") && this.responseURL) {
              recordMediaUrl(this.responseURL, "xhr_video");
            } else if (
              typeof this.responseText === "string" &&
              /(batchexecute|aisandbox|flow\.google|labs\.google)/i.test(
                this.responseURL || this.__mmReqUrl || ""
              )
            ) {
              scanTextForVideoUrls(this.responseText, "xhr_rpc");
            }
          } catch (e) {}
        });
        return origSend.apply(this, args);
      };
    }
  } catch (e) {}

  // Silent OS-dialog-free file input interceptor for Angular 'Tải nội dung nghe nhìn lên'
  let pendingFilePayload = null;
  let pendingFileExpireAt = 0;
  const origInputClick = HTMLInputElement.prototype.click;
  HTMLInputElement.prototype.click = function () {
    if (
      this &&
      this.type === "file" &&
      pendingFilePayload &&
      Date.now() < pendingFileExpireAt
    ) {
      const payload = pendingFilePayload;
      pendingFilePayload = null;
      pendingFileExpireAt = 0;
      try {
        const bin = atob(payload.b64);
        const bytes = new Uint8Array(bin.length);
        for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
        const file = new File([bytes], payload.name || "character_ref.png", {
          type: payload.mime || "image/png"
        });
        const dt = new DataTransfer();
        dt.items.add(file);
        try {
          this.files = dt.files;
        } catch (e) {
          Object.defineProperty(this, "files", { value: dt.files, configurable: true });
        }
        this.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
        this.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
        window.postMessage({ __mmFileAttached: 1, name: payload.name || "" }, "*");
        return;
      } catch (e) {}
    }
    return origInputClick.apply(this, arguments);
  };

  window.addEventListener("message", (ev) => {
    if (ev && ev.data && ev.data.__mmSetPendingFile) {
      pendingFilePayload = ev.data.__mmSetPendingFile;
      pendingFileExpireAt = Date.now() + 6000;
      return;
    }
    if (ev && ev.data && ev.data.__mmQueryMedia === 1) {
      window.postMessage({ __mmMediaList: capturedMedia.slice() }, "*");
    }
  });
})();
