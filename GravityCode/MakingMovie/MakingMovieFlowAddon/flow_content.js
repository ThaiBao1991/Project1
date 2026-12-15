// flow_content.js — Content worker for Google Flow (flow.google.com / labs.google) & Grok tabs
(function () {
  if (window.__MM_FLOW_CONTENT_ACTIVE__) return;
  window.__MM_FLOW_CONTENT_ACTIVE__ = true;

  const QUOTA_MARKERS = [
    "out of credits",
    "no credits left",
    "insufficient credits",
    "0 credits remaining",
    "credit limit reached",
    "credits exhausted",
    "quota exceeded",
    "reached your limit",
    "generation limit reached",
    "daily limit reached",
    "too many requests",
    "error 429",
    "http 429",
    "hết tín dụng",
    "không đủ tín dụng",
    "đã hết lượt"
  ];

  let keepAlivePort = null;
  let wakeLockAbort = null;
  let activeJobId = null;
  let running = true;
  const capturedMainMedia = new Map();

  window.addEventListener("message", (ev) => {
    try {
      const d = ev && ev.data;
      if (!d || typeof d !== "object") return;
      if (d.__mmMediaDetected === 1 && typeof d.url === "string" && d.url) {
        capturedMainMedia.set(d.url, {
          url: d.url,
          source: String(d.source || "main"),
          ts: Number(d.ts) || Date.now()
        });
      } else if (Array.isArray(d.__mmMediaList)) {
        for (const item of d.__mmMediaList) {
          if (item && typeof item.url === "string" && item.url) {
            capturedMainMedia.set(item.url, {
              url: item.url,
              source: String(item.source || "main"),
              ts: Number(item.ts) || Date.now()
            });
          }
        }
      }
    } catch (e) {}
  });

  function syncMainCapturedMedia() {
    try {
      window.postMessage({ __mmQueryMedia: 1 }, "*");
    } catch (e) {}
  }

  function queryAllDeep(selector, rootNode) {
    const results = [];
    const visited = new Set();
    function walk(node) {
      if (!node || visited.has(node)) return;
      visited.add(node);
      try {
        if (typeof node.querySelectorAll === "function") {
          const matched = node.querySelectorAll(selector);
          for (const el of matched) {
            results.push(el);
          }
          const allEls = node.querySelectorAll("*");
          for (const el of allEls) {
            if (el && el.shadowRoot) {
              walk(el.shadowRoot);
            }
          }
        }
      } catch (e) {}
    }
    walk(rootNode || document);
    return results;
  }

  function swDelay(ms) {
    const waitMs = Math.max(0, Number(ms) || 0);
    if (
      waitMs > 0 &&
      waitMs <= 25000 &&
      typeof chrome !== "undefined" &&
      chrome.runtime &&
      chrome.runtime.sendMessage
    ) {
      return new Promise((resolve) => {
        let done = false;
        const finish = () => {
          if (!done) {
            done = true;
            resolve();
          }
        };
        const guard = setTimeout(finish, waitMs + 3000);
        try {
          chrome.runtime.sendMessage({ action: "sw_delay", ms: waitMs }, () => {
            void (chrome.runtime && chrome.runtime.lastError);
            clearTimeout(guard);
            finish();
          });
        } catch (e) {
          clearTimeout(guard);
          setTimeout(finish, waitMs);
        }
      });
    }
    return new Promise((resolve) => setTimeout(resolve, waitMs));
  }

  function sendRuntimeMsg(payload) {
    return new Promise((resolve) => {
      try {
        chrome.runtime.sendMessage(payload, (resp) => {
          void (chrome.runtime && chrome.runtime.lastError);
          resolve(resp || null);
        });
      } catch (e) {
        resolve(null);
      }
    });
  }

  function connectKeepAlive() {
    if (keepAlivePort || !(chrome.runtime && chrome.runtime.connect)) return;
    try {
      const port = chrome.runtime.connect({ name: "mm-flow-keepalive" });
      keepAlivePort = port;
      port.onDisconnect.addListener(() => {
        if (keepAlivePort === port) keepAlivePort = null;
        if (running) {
          swDelay(1500).then(() => {
            if (running) connectKeepAlive();
          });
        }
      });
    } catch (e) {
      keepAlivePort = null;
    }
  }

  function acquireWakeLock() {
    if (wakeLockAbort || typeof navigator === "undefined" || !navigator.locks) return;
    try {
      wakeLockAbort = new AbortController();
      navigator.locks
        .request(
          "mm_flow_wakeLock",
          { mode: "shared", signal: wakeLockAbort.signal },
          () => new Promise(() => {})
        )
        .catch(() => {
          wakeLockAbort = null;
        });
    } catch (e) {}
  }

  async function bootstrapQueryParams() {
    try {
      const params = new URLSearchParams(window.location.search || "");
      const patch = {};
      const slot = (params.get("mm_slot") || "").trim();
      const port = parseInt(params.get("mm_port") || "", 10);
      if (slot) patch.mm_slot = slot;
      if (port >= 1 && port <= 65535) patch.mm_port = port;
      if (Object.keys(patch).length > 0) {
        await sendRuntimeMsg({ action: "mm_set_config", config: patch });
      }
    } catch (e) {}
  }

  async function getBridgeConfig() {
    const resp = await sendRuntimeMsg({ action: "mm_get_config" });
    if (resp && resp.ok && resp.config) return resp.config;
    return { mm_slot: "slot_1", mm_port: 5695, mm_token: "", mm_paused: false };
  }

  async function bridgeApi(cfg, path, method = "POST", body = null, timeoutMs = 10000) {
    const url = `http://127.0.0.1:${cfg.mm_port}${path}`;
    const headers = {};
    if (cfg.mm_token) headers["X-MakingMovie-Bridge"] = cfg.mm_token;
    return await sendRuntimeMsg({
      action: "mm_api_fetch",
      url,
      method,
      headers,
      body,
      timeoutMs
    });
  }

  function detectQuotaOrRateLimit() {
    try {
      const text = (document.body ? document.body.innerText || "" : "").toLowerCase();
      for (const marker of QUOTA_MARKERS) {
        if (text.includes(marker)) return marker;
      }
    } catch (e) {}
    return "";
  }

  function parseCreditsNumber(rawStr) {
    const cleaned = String(rawStr || "").replace(/[^\d]/g, "");
    if (!cleaned) return null;
    const n = parseInt(cleaned, 10);
    return Number.isFinite(n) ? n : null;
  }

  function detectAccountTelemetry() {
    const out = {
      active_authuser_index: null,
      credits_remaining: null,
      watermark_forced: null,
      account_tier: ""
    };
    try {
      const urlMatch =
        (location.pathname || "").match(/\/u\/(\d+)(?:\/|$)/) ||
        (location.search || "").match(/[?&]authuser=(\d+)(?:&|$)/);
      if (urlMatch) {
        const idx = parseInt(urlMatch[1], 10);
        if (idx >= 0 && idx <= 9) out.active_authuser_index = idx;
      }
      if (out.active_authuser_index === null) {
        const activeAcctLink = queryAllDeep('a[aria-current="page"][href*="/u/"], button[aria-label*="/u/"]').find((el) =>
          isElementVisible(el)
        );
        if (activeAcctLink) {
          const href = activeAcctLink.getAttribute("href") || activeAcctLink.getAttribute("aria-label") || "";
          const m = href.match(/\/u\/(\d+)/);
          if (m) {
            const idx = parseInt(m[1], 10);
            if (idx >= 0 && idx <= 9) out.active_authuser_index = idx;
          }
        }
      }

      const bodyText = document.body ? document.body.innerText || "" : "";
      const explicitCreditsMatch = bodyText.match(/(\d[\d,.\s]{0,12})\s*(?:credits?|tín dụng)\b/i);
      if (explicitCreditsMatch) {
        out.credits_remaining = parseCreditsNumber(explicitCreditsMatch[1]);
      } else {
        const creditEls = queryAllDeep(
          '[class*="credit"], [aria-label*="credit"], [aria-label*="tín dụng"], [data-testid*="credit"]'
        );
        for (const el of creditEls) {
          if (!isElementVisible(el)) continue;
          const txt = elementLabelText(el);
          const m = txt.match(/\b(\d{1,3}(?:[,.]\d{3})+|\d{1,6})\b/);
          if (m) {
            out.credits_remaining = parseCreditsNumber(m[1]);
            break;
          }
        }
      }

      if (/visible watermarking|hình mờ hiển thị/i.test(bodyText)) {
        out.watermark_forced = !/visible watermarking\s*(?:off|disabled|tắt)/i.test(bodyText);
      }

      const uiBadgeEls = queryAllDeep(
        'header, nav, [role="banner"], [role="menu"], [role="menuitem"], [role="dialog"], [class*="account"], [class*="badge"], [class*="plan"], [class*="tier"], [data-testid*="plan"], [data-testid*="tier"], [aria-label*="Google AI"]'
      ).filter((el) => {
        if (!isElementVisible(el)) return false;
        if (
          typeof el.closest === "function" &&
          el.closest('.ProseMirror, [contenteditable="true"], textarea, input')
        ) {
          return false;
        }
        if (
          typeof el.querySelector === "function" &&
          el.querySelector('.ProseMirror, [contenteditable="true"], textarea')
        ) {
          return false;
        }
        return true;
      });
      const uiBadgeText = uiBadgeEls.map((el) => elementLabelText(el)).join(" ");

      if (
        /\bgoogle\s*ai\s*ultra\b/i.test(uiBadgeText) ||
        (out.credits_remaining !== null && out.credits_remaining >= 5000)
      ) {
        out.account_tier = "ultra";
        if (out.watermark_forced === null) out.watermark_forced = false;
      } else if (
        out.watermark_forced === true ||
        /\bfree\s*(?:plan|tier)\b|\bgói\s*miễn\s*phí\b/i.test(uiBadgeText)
      ) {
        out.account_tier = "free";
      }
    } catch (e) {}
    return out;
  }

  function base64ToUint8Array(b64) {
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) {
      bytes[i] = bin.charCodeAt(i);
    }
    return bytes;
  }

  function arrayBufferToBase64(buf) {
    const bytes = new Uint8Array(buf);
    let binary = "";
    const chunk = 8192;
    for (let i = 0; i < bytes.length; i += chunk) {
      binary += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
    }
    return btoa(binary);
  }

  function isValidVideoBuffer(buf) {
    if (!buf || buf.byteLength < 4096) return false;
    const b = new Uint8Array(buf, 0, Math.min(32, buf.byteLength));
    // MP4/MOV ISO BMFF box 'ftyp' at offset 4..7
    if (b.length >= 8 && b[4] === 0x66 && b[5] === 0x74 && b[6] === 0x79 && b[7] === 0x70) {
      return true;
    }
    // WebM / Matroska EBML header 1A 45 DF A3
    if (b.length >= 4 && b[0] === 0x1a && b[1] === 0x45 && b[2] === 0xdf && b[3] === 0xa3) {
      return true;
    }
    return false;
  }

  function isElementVisible(el) {
    if (!el || !el.isConnected) return false;
    if (el.disabled || el.getAttribute("aria-disabled") === "true") return false;
    try {
      const rect = el.getBoundingClientRect();
      if (rect.width <= 1 || rect.height <= 1) return false;
      const st = window.getComputedStyle(el);
      return Boolean(st && st.display !== "none" && st.visibility !== "hidden" && st.opacity !== "0");
    } catch (e) {
      return el.offsetParent !== null;
    }
  }

  function elementLabelText(el) {
    if (!el) return "";
    return [
      el.innerText || el.textContent || "",
      el.getAttribute("aria-label") || "",
      el.getAttribute("title") || "",
      el.getAttribute("placeholder") || "",
      el.getAttribute("mattooltip") || ""
    ]
      .join(" ")
      .replace(/\s+/g, " ")
      .trim();
  }

  function findPromptElement() {
    // 1. Exact ProseMirror creation composer in Flow Angular workspace
    const pmCandidates = queryAllDeep('div.ProseMirror[contenteditable="true"]').filter((el) =>
      isElementVisible(el)
    );
    for (const pm of pmCandidates) {
      const aria = (pm.getAttribute("aria-label") || "").toLowerCase();
      if (/(bạn muốn tạo gì|what do you want|create|describe|prompt)/i.test(aria)) {
        return pm;
      }
    }
    if (pmCandidates.length > 0) {
      return pmCandidates[0];
    }

    const candidates = queryAllDeep(
      'textarea, [contenteditable="true"][role="textbox"], div[contenteditable="true"], [role="textbox"]'
    ).filter((el) => isElementVisible(el));

    // Prefer the Flow creation prompt and avoid search bars or collection rename inputs
    for (const el of candidates) {
      const lbl = elementLabelText(el).toLowerCase();
      if (/(search|tìm kiếm|filter|lọc|văn bản có thể chỉnh sửa)/i.test(lbl)) continue;
      if (/(bạn muốn tạo gì|what do you want|create|describe|prompt|nhập)/i.test(lbl)) {
        return el;
      }
    }
    for (const el of candidates) {
      const lbl = elementLabelText(el).toLowerCase();
      if (/(search|tìm kiếm|filter|lọc|văn bản có thể chỉnh sửa)/i.test(lbl)) continue;
      if (el.tagName === "TEXTAREA" || el.getAttribute("contenteditable") === "true") {
        return el;
      }
    }
    return null;
  }

  function setReactCompatiblePrompt(el, promptText) {
    if (!el) return false;
    try {
      el.focus({ preventScroll: true });
    } catch (e) {
      try {
        el.focus();
      } catch (e2) {}
    }
    if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
      const proto =
        el.tagName === "TEXTAREA"
          ? window.HTMLTextAreaElement.prototype
          : window.HTMLInputElement.prototype;
      const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
      if (setter) setter.call(el, promptText);
      else el.value = promptText;
      try {
        el.dispatchEvent(
          new InputEvent("input", {
            bubbles: true,
            composed: true,
            inputType: "insertText",
            data: promptText
          })
        );
      } catch (e) {
        el.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
      }
      el.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
      return true;
    }

    let insertedViaExec = false;
    try {
      const sel = window.getSelection && window.getSelection();
      if (sel && document.createRange) {
        const range = document.createRange();
        range.selectNodeContents(el);
        sel.removeAllRanges();
        sel.addRange(range);
      }
      if (typeof document.execCommand === "function") {
        insertedViaExec = Boolean(document.execCommand("insertText", false, promptText));
      }
    } catch (e) {}
    if (!insertedViaExec) {
      el.textContent = promptText;
    }
    try {
      el.dispatchEvent(
        new InputEvent("input", {
          bubbles: true,
          composed: true,
          inputType: "insertText",
          data: promptText
        })
      );
    } catch (e) {
      el.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
    }
    el.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
    return true;
  }

  async function clearComposerFirst() {
    try {
      for (let i = 0; i < 4; i++) {
        const chip = queryAllDeep(
          "flow-image-ingredient-chip .hover-icon-overlay, flow-image-ingredient-chip button.chip-container, flow-ingredient-chip .hover-icon-overlay"
        ).find((el) => isElementVisible(el));
        if (!chip) break;
        chip.click();
        await swDelay(300);
      }
      const clr = queryAllDeep("button").find(
        (b) =>
          isElementVisible(b) &&
          ["xoá câu lệnh", "clear prompt"].includes((b.getAttribute("aria-label") || "").toLowerCase())
      );
      if (clr) {
        clr.click();
        await swDelay(150);
      }
    } catch (e) {}
  }

  async function applyFlowSystemSettings(job) {
    if (!job) return;
    const targetAspect = String(job.aspect_ratio || "16:9").includes("9:16") ? "9:16" : "16:9";
    const jobType = String(job.job_type || "generate").toLowerCase();
    const flowJobMode = String(
      job.flow_job_mode ||
        (jobType === "generate_image" || jobType === "create_image"
          ? "create_image"
          : jobType === "frames_to_video"
            ? "frames_to_video"
            : "ingredients_to_video")
    ).toLowerCase();
    const isImageJob =
      jobType === "generate_image" || jobType === "create_image" || flowJobMode === "create_image";

    try {
      // 1. Close Creative Agent right panel & turn off Flow Agent (spark_off) for Direct Studio Mode
      const closePanelBtn = queryAllDeep("flow-agent-panel button").find(
        (b) =>
          isElementVisible(b) &&
          ((b.innerText || "").includes("right_panel_close") || (b.getAttribute("aria-label") || "") === "Đóng")
      );
      if (closePanelBtn) {
        closePanelBtn.click();
        await swDelay(500);
      }
      const sparkSwitch = queryAllDeep(
        'flow-agent-mode-switch button, button[aria-label="Tác nhân Flow"], button[aria-label="Flow Agent"]'
      ).find((b) => isElementVisible(b));
      if (
        sparkSwitch &&
        (sparkSwitch.getAttribute("aria-pressed") === "true" ||
          ((sparkSwitch.innerText || "").trim() === "spark" && !(sparkSwitch.innerText || "").includes("spark_off")))
      ) {
        sparkSwitch.click();
        await swDelay(450);
      }

      // 2. Open Direct Studio settings popover ('Điều kiện kích hoạt cài đặt')
      const settingsTrig = queryAllDeep(
        'button.settings-trigger-button, button[aria-label="Điều kiện kích hoạt cài đặt"]'
      ).find((b) => isElementVisible(b));
      if (settingsTrig) {
        settingsTrig.click();
        await swDelay(450);
        const clickRadio = async (re) => {
          const radios = queryAllDeep('.cdk-overlay-container button[role="radio"]');
          const hit = radios.find(
            (b) => isElementVisible(b) && re.test((b.innerText || "").replace(/\s+/g, " ").trim())
          );
          if (hit && hit.getAttribute("aria-checked") !== "true") {
            hit.click();
            await swDelay(350);
          }
        };
        if (isImageJob) {
          await clickRadio(/image.*Hình ảnh|Create image|^Hình ảnh$|^Image$/i);
          await clickRadio(/^x1$/i);
        } else {
          await clickRadio(/videocam.*Video|^Video$/i);
          if (flowJobMode === "frames_to_video") {
            await clickRadio(/crop_free.*Khung hình|Frames|^Khung hình$/i);
          } else {
            await clickRadio(/chrome_extension.*Thành phần|Ingredients|^Thành phần$/i);
          }
          await clickRadio(targetAspect === "9:16" ? /crop_9_16.*9:16/i : /crop_16_9.*16:9/i);
          await clickRadio(/^720p$/i);
          await clickRadio(/^x1$/i);
        }
        document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
        await swDelay(250);
      }
    } catch (e) {}
  }

  async function ensureInsideFlowProject() {
    if (findPromptElement()) return true;
    // If on home dashboard (/), click existing project card or 'Dự án mới' / 'New project'
    if (location.pathname === "/" || !location.pathname.includes("/project/")) {
      const projLinks = queryAllDeep('a[href*="/project/"]').filter((el) => isElementVisible(el));
      if (projLinks.length > 0) {
        projLinks[0].click();
        await swDelay(3500);
        if (findPromptElement()) return true;
      }
      const newProjBtns = queryAllDeep("button").filter((b) => {
        if (!isElementVisible(b)) return false;
        return /(dự án mới|new project)/i.test(elementLabelText(b));
      });
      if (newProjBtns.length > 0) {
        newProjBtns[0].click();
        await swDelay(4000);
      }
    }
    return Boolean(findPromptElement());
  }

  async function uploadFrameSlotsIfPresent(job) {
    const startB64 = String((job && (job.start_frame_b64 || job.ingredient_b64)) || "").trim();
    const startMime = (job && (job.start_frame_mime || job.ingredient_mime)) || "image/png";
    const endB64 = String((job && job.end_frame_b64) || "").trim();
    const endMime = (job && job.end_frame_mime) || "image/png";
    if (!startB64 && !endB64) return false;

    const attachSlot = async (b64Data, mime, slotKind) => {
      if (!b64Data) return false;
      const name = slotKind === "end" ? "end_frame.png" : "start_frame.png";
      const labelRe = slotKind === "end" ? /(kết thúc|end)/i : /(bắt đầu|start)/i;
      let listener = null;
      let timerId = null;
      try {
        const attachedPromise = new Promise((resolve) => {
          listener = (ev) => {
            try {
              const d = ev && ev.data;
              if (d && d.__mmFileAttached === 1 && (!d.name || d.name === name)) {
                resolve(true);
              }
            } catch (e) {}
          };
          window.addEventListener("message", listener);
          timerId = setTimeout(() => resolve(false), 2400);
        });

        window.postMessage({ __mmSetPendingFile: { b64: b64Data, mime, name } }, "*");

        let attached = false;
        const emptyChip = queryAllDeep(
          "flow-ingredient-bar button.empty-chip, flow-base-prompt-box button.empty-chip"
        ).find((btn) => isElementVisible(btn) && labelRe.test(elementLabelText(btn)));
        if (emptyChip) {
          emptyChip.click();
          await swDelay(500);
          const uploadMenuBtn = queryAllDeep(
            '.cdk-overlay-container button, .cdk-overlay-container [role="menuitem"]'
          ).find((el) => {
            if (!isElementVisible(el)) return false;
            return /(tải nội dung nghe nhìn lên|upload|tải lên)/i.test(elementLabelText(el));
          });
          if (uploadMenuBtn) {
            uploadMenuBtn.click();
            await attachedPromise;
            attached = true;
          } else {
            document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
          }
        }

        if (!attached) {
          const bytes = base64ToUint8Array(b64Data);
          const file = new File([bytes], name, { type: mime });
          const dt = new DataTransfer();
          dt.items.add(file);
          const fileInputs = queryAllDeep('input[type="file"]');
          if (fileInputs.length > 0) {
            const fileInput = fileInputs[fileInputs.length - 1];
            fileInput.files = dt.files;
            fileInput.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
            fileInput.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
            attached = true;
          }
        }

        if (attached) {
          for (let k = 0; k < 10; k++) {
            await swDelay(450);
            const insertBtn = queryAllDeep(".cdk-overlay-container button, button").find((btn) => {
              if (!isElementVisible(btn)) return false;
              return /(thêm vào câu lệnh|add to prompt)/i.test(elementLabelText(btn));
            });
            if (insertBtn && !insertBtn.disabled) {
              insertBtn.click();
              await swDelay(450);
              break;
            }
          }
          for (let k = 0; k < 8; k++) {
            const spinners = queryAllDeep(
              'flow-ingredient-bar mat-progress-spinner, flow-ingredient-bar [role="progressbar"], flow-base-prompt-box mat-progress-spinner'
            ).filter((el) => isElementVisible(el));
            if (spinners.length === 0) break;
            await swDelay(450);
          }
        }
        return attached;
      } catch (e) {
        return false;
      } finally {
        if (timerId !== null) clearTimeout(timerId);
        if (listener) window.removeEventListener("message", listener);
      }
    };

    const okStart = await attachSlot(startB64, startMime, "start");
    const okEnd = await attachSlot(endB64, endMime, "end");
    return Boolean(okStart || okEnd);
  }

  async function uploadIngredientIfPresent(job, promptEl) {
    const items =
      Array.isArray(job && job.ingredients_b64) && job.ingredients_b64.length > 0
        ? job.ingredients_b64.slice(0, 3)
        : job && job.ingredient_b64
          ? [
              {
                ingredient_b64: job.ingredient_b64,
                ingredient_mime: job.ingredient_mime,
                ingredient_name: job.ingredient_name
              }
            ]
          : [];
    if (items.length === 0) return false;

    let anyUploaded = false;
    for (let idx = 0; idx < items.length; idx++) {
      const item = items[idx];
      if (!item || !item.ingredient_b64) continue;
      const mime = item.ingredient_mime || "image/png";
      const name = item.ingredient_name || `character_ref_${idx + 1}.png`;
      let listener = null;
      let timerId = null;

      try {
        const attachedPromise = new Promise((resolve) => {
          listener = (ev) => {
            try {
              const d = ev && ev.data;
              if (d && d.__mmFileAttached === 1 && (!d.name || d.name === name)) {
                resolve(true);
              }
            } catch (e) {}
          };
          window.addEventListener("message", listener);
          timerId = setTimeout(() => resolve(false), 2200);
        });

        // Arm silent MAIN-world <input type="file"> click interceptor (0 OS dialogs!)
        window.postMessage(
          {
            __mmSetPendingFile: {
              b64: item.ingredient_b64,
              mime,
              name
            }
          },
          "*"
        );

        let slotDone = false;
        // Click Flow Angular '+' ('Thêm thành phần vào ô nhập câu lệnh') -> 'Tải nội dung nghe nhìn lên'
        const addIngredientBtn = queryAllDeep("button").find((btn) => {
          if (!isElementVisible(btn)) return false;
          const lbl = elementLabelText(btn).toLowerCase();
          return /(thêm thành phần vào ô nhập|add.*to prompt|add ingredient)/i.test(lbl);
        });
        if (addIngredientBtn) {
          addIngredientBtn.click();
          await swDelay(500);
          const uploadMenuBtn = queryAllDeep(
            '.cdk-overlay-container button, .cdk-overlay-container [role="menuitem"]'
          ).find((el) => {
            if (!isElementVisible(el)) return false;
            const lbl = elementLabelText(el).toLowerCase();
            return /(tải nội dung nghe nhìn lên|upload|tải lên)/i.test(lbl);
          });
          if (uploadMenuBtn) {
            uploadMenuBtn.click();
            await attachedPromise;
            await swDelay(300);
            slotDone = true;
            anyUploaded = true;
          } else {
            document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
          }
        }

        if (!slotDone) {
          const bytes = base64ToUint8Array(item.ingredient_b64);
          const file = new File([bytes], name, { type: mime });
          const dt = new DataTransfer();
          dt.items.add(file);
          const fileInputs = queryAllDeep('input[type="file"]');
          if (fileInputs.length > 0) {
            const fileInput = fileInputs[fileInputs.length - 1];
            fileInput.files = dt.files;
            fileInput.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
            fileInput.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
            await swDelay(900);
            anyUploaded = true;
          }
        }
      } catch (e) {
      } finally {
        if (timerId !== null) clearTimeout(timerId);
        if (listener) window.removeEventListener("message", listener);
      }
    }
    return anyUploaded;
  }

  function clickGenerateButton(promptEl) {
    const pRect = promptEl ? promptEl.getBoundingClientRect() : null;
    const buttons = queryAllDeep("button");

    // 1. Prefer send/submit button near the prompt composer
    if (pRect) {
      for (const btn of buttons) {
        if (!isElementVisible(btn)) continue;
        const r = btn.getBoundingClientRect();
        if (Math.abs(r.top - pRect.top) > 130) continue;
        const label = elementLabelText(btn).toLowerCase();
        if (/(từ chối|reject|cancel|hủy|attach|thêm|đính kèm|mic|voice)/i.test(label)) continue;
        if (/(send|submit|generate|create|arrow_upward|arrow_forward|gửi|tạo)/i.test(label)) {
          btn.click();
          return true;
        }
      }
    }

    // 2. General generate/submit button scan
    for (const btn of buttons) {
      if (!isElementVisible(btn)) continue;
      const label = elementLabelText(btn).toLowerCase();
      if (/(từ chối|reject|cancel|hủy)/i.test(label)) continue;
      if (/(generate|create|submit|send|arrow_upward|arrow_forward|tạo video|gửi)/i.test(label)) {
        btn.click();
        return true;
      }
    }

    const submitBtn = queryAllDeep('button[type="submit"]').find((b) => isElementVisible(b));
    if (submitBtn) {
      submitBtn.click();
      return true;
    }

    if (promptEl) {
      promptEl.dispatchEvent(
        new KeyboardEvent("keydown", {
          key: "Enter",
          code: "Enter",
          keyCode: 13,
          which: 13,
          bubbles: true,
          composed: true
        })
      );
      return true;
    }
    return false;
  }

  const recentApprovalClicks = new WeakMap();

  function clickApprovalGateIfPresent() {
    const now = Date.now();
    const candidates = queryAllDeep('button, [role="button"], [role="radio"], .option-row').filter((el) =>
      isElementVisible(el)
    );

    // Pass 1 (Highest Priority): "Luôn phê duyệt trong dự án" / "Always approve in project"
    for (const btn of candidates) {
      const lastClick = recentApprovalClicks.get(btn) || 0;
      if (now - lastClick < 5000) continue;
      const txt = elementLabelText(btn)
        .replace(/\b(check|close)\b/gi, "")
        .replace(/[✓✔✕✖]/g, "")
        .replace(/\s+/g, " ")
        .trim()
        .toLowerCase();
      if (!txt || txt.length > 80) continue;
      if (/(từ chối|reject|deny|hủy|cancel)/i.test(txt)) continue;
      if (
        /(luôn phê duyệt trong dự án|always approve in project|luôn phê duyệt|always approve|always allow)/i.test(
          txt
        )
      ) {
        recentApprovalClicks.set(btn, now);
        btn.click();
        return `always_approve:${txt}`;
      }
    }

    // Pass 2: Single-shot "Phê duyệt" / "Approve"
    for (const btn of candidates) {
      const lastClick = recentApprovalClicks.get(btn) || 0;
      if (now - lastClick < 5000) continue;
      const txt = elementLabelText(btn)
        .replace(/\b(check|close)\b/gi, "")
        .replace(/[✓✔✕✖]/g, "")
        .replace(/\s+/g, " ")
        .trim()
        .toLowerCase();
      if (!txt || txt.length > 50) continue;
      if (/(từ chối|reject|deny|hủy|cancel)/i.test(txt)) continue;
      if (/^(phê duyệt|approve|đồng ý|xác nhận|confirm|start generation|bắt đầu tạo)$/i.test(txt)) {
        recentApprovalClicks.set(btn, now);
        btn.click();
        return `approve:${txt}`;
      }
    }
    return "";
  }

  function findPlayableVideoTriggers() {
    const triggers = [];
    // 1. Angular <flow-video-tile> cards on collection grid & chat stream
    const tiles = queryAllDeep("flow-video-tile");
    for (const tile of tiles) {
      if (!isElementVisible(tile)) continue;
      const target = tile.querySelector("img.thumbnail, .container") || tile;
      triggers.push(target);
    }
    // 2. Fallback play buttons
    const allBtns = queryAllDeep('button, [role="button"]');
    for (const el of allBtns) {
      if (!isElementVisible(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.left < 200 || r.top < 55) continue;
      const lbl = elementLabelText(el).toLowerCase();
      if (
        lbl === "play_arrow" ||
        lbl === "play_circle" ||
        /\b(play_arrow|play_circle|play video|phát video|xem video)\b/i.test(lbl) ||
        (/^(play|phát)$/i.test((el.getAttribute("aria-label") || "").trim()))
      ) {
        triggers.push(el);
      }
    }
    return triggers;
  }

  function collectMediaUrls(minTimestampMs = 0) {
    syncMainCapturedMedia();
    const urls = [];

    // 1. Live <video> and <source> elements across DOM + Shadow DOM
    for (const v of queryAllDeep("video")) {
      if (v.currentSrc) urls.push(v.currentSrc);
      if (v.src) urls.push(v.src);
      for (const s of v.querySelectorAll("source")) {
        if (s.src) urls.push(s.src);
      }
    }

    // 2. Download links
    for (const a of queryAllDeep('a[download], a[href^="blob:"], a[href*=".mp4"]')) {
      if (a.href) urls.push(a.href);
    }

    // 3. MAIN-world captured media URLs (newest first)
    const mainEntries = Array.from(capturedMainMedia.values())
      .filter((it) => it.ts >= minTimestampMs)
      .sort((a, b) => b.ts - a.ts);
    for (const it of mainEntries) {
      urls.push(it.url);
    }

    return Array.from(new Set(urls.filter((u) => u && !/(\/banners\/|gstatic\.com\/aitestkitchen\/website\/)/i.test(u))));
  }

  function returnFromEditViewIfNeeded() {
    try {
      if (location.pathname.includes("/edit/")) {
        const backBtn = queryAllDeep("button").find((b) =>
          /(quay lại|back)/i.test(elementLabelText(b))
        );
        if (backBtn) backBtn.click();
      }
    } catch (e) {}
  }

  function pauseAllPreviewVideos() {
    try {
      for (const v of queryAllDeep("video")) {
        if (!v.paused && typeof v.pause === "function") {
          v.pause();
        }
      }
    } catch (e) {}
  }

  function collectImageTileUrls() {
    const urls = [];
    for (const img of queryAllDeep("flow-image-tile img.image, flow-image-tile img")) {
      if (img.closest && img.closest("flow-pending-tile")) continue;
      if (img.src && !/(\/banners\/|gstatic\.com\/aitestkitchen\/website\/)/i.test(img.src)) {
        urls.push(img.src);
      }
    }
    return Array.from(new Set(urls));
  }

  async function fetchImageBase64(url) {
    if (!url) return "";
    if (url.startsWith("data:image/")) {
      const comma = url.indexOf(",");
      return comma >= 0 ? url.slice(comma + 1) : "";
    }
    try {
      const resp = await fetch(url, { credentials: "include" });
      if (resp.ok) {
        const buf = await resp.arrayBuffer();
        if (buf && buf.byteLength >= 1024) return arrayBufferToBase64(buf);
      }
    } catch (e) {}
    const bgRes = await sendRuntimeMsg({ action: "mm_fetch_media_b64", url, minBytes: 1024 });
    if (bgRes && bgRes.ok && (bgRes.image_b64 || bgRes.video_b64)) {
      return bgRes.image_b64 || bgRes.video_b64;
    }
    return "";
  }

  async function fetchVideoBase64(url) {
    if (!url || /(\/banners\/|gstatic\.com\/aitestkitchen\/website\/)/i.test(url)) return "";
    if (url.startsWith("data:video/")) {
      const comma = url.indexOf(",");
      return comma >= 0 ? url.slice(comma + 1) : "";
    }
    try {
      const resp = await fetch(url);
      if (resp.ok) {
        const buf = await resp.arrayBuffer();
        if (isValidVideoBuffer(buf)) return arrayBufferToBase64(buf);
      }
    } catch (e) {}
    if (!url.startsWith("blob:")) {
      const bgRes = await sendRuntimeMsg({ action: "mm_fetch_media_b64", url });
      if (bgRes && bgRes.ok && bgRes.video_b64) {
        return bgRes.video_b64;
      }
    }
    return "";
  }

  function inspectDomSnapshot() {
    syncMainCapturedMedia();
    const buttons = queryAllDeep('button, [role="button"]')
      .filter((el) => isElementVisible(el))
      .slice(0, 60)
      .map((el) => {
        const r = el.getBoundingClientRect();
        return {
          text: (el.innerText || el.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80),
          aria: (el.getAttribute("aria-label") || "").slice(0, 80),
          title: (el.getAttribute("title") || el.getAttribute("mattooltip") || "").slice(0, 80),
          rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]
        };
      });

    const inputs = queryAllDeep(
      'textarea, input, [contenteditable="true"], [role="textbox"]'
    )
      .slice(0, 25)
      .map((el) => ({
        tag: el.tagName,
        type: el.getAttribute("type") || "",
        visible: isElementVisible(el),
        placeholder: (el.getAttribute("placeholder") || "").slice(0, 80),
        aria: (el.getAttribute("aria-label") || "").slice(0, 80)
      }));

    const videos = queryAllDeep("video").map((v) => ({
      src: (v.currentSrc || v.src || "").slice(0, 180),
      readyState: v.readyState,
      width: v.videoWidth,
      height: v.videoHeight
    }));

    const playTriggers = findPlayableVideoTriggers().map((el) => {
      const r = el.getBoundingClientRect();
      return {
        label: elementLabelText(el).slice(0, 80),
        rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]
      };
    });

    const telemetry = detectAccountTelemetry();
    return {
      url: location.href,
      title: document.title,
      prompt_found: Boolean(findPromptElement()),
      file_input_count: queryAllDeep('input[type="file"]').length,
      video_element_count: videos.length,
      videos,
      play_trigger_count: playTriggers.length,
      play_triggers: playTriggers,
      captured_main_urls: Array.from(capturedMainMedia.values()).slice(-10),
      active_authuser_index: telemetry.active_authuser_index,
      credits_remaining: telemetry.credits_remaining,
      watermark_forced: telemetry.watermark_forced,
      account_tier: telemetry.account_tier,
      buttons,
      inputs
    };
  }

  async function executeHarvestLatest(job, cfg) {
    activeJobId = job.job_id;
    try {
      // 1. Check already mounted <video> or captured URLs first
      let candidates = collectMediaUrls(0);
      for (const u of candidates) {
        try {
          const b64 = await fetchVideoBase64(u);
          if (b64) {
            pauseAllPreviewVideos();
            await bridgeApi(
              cfg,
              "/api/flow/result",
              "POST",
              { job_id: job.job_id, slot_id: cfg.mm_slot, ok: true, video_b64: b64 },
              30000
            );
            activeJobId = null;
            return;
          }
        } catch (e) {}
      }

      // 2. Click play trigger on the newest rendered video card on the grid/chat to mount <video>
      const triggers = findPlayableVideoTriggers();
      if (triggers.length > 0) {
        triggers[0].click();
        const waitEnd = Date.now() + 9000;
        while (Date.now() < waitEnd) {
          await swDelay(800);
          candidates = collectMediaUrls(0);
          for (const u of candidates) {
            try {
              const b64 = await fetchVideoBase64(u);
              if (b64) {
                pauseAllPreviewVideos();
                returnFromEditViewIfNeeded();
                await bridgeApi(
                  cfg,
                  "/api/flow/result",
                  "POST",
                  { job_id: job.job_id, slot_id: cfg.mm_slot, ok: true, video_b64: b64 },
                  30000
                );
                activeJobId = null;
                return;
              }
            } catch (e) {}
          }
        }
      }

      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: false,
        error: "no_harvestable_video_found_on_page"
      });
    } finally {
      activeJobId = null;
    }
  }

  async function executeSwitchAccount(job, cfg) {
    const rawIdx = job.target_authuser_index;
    const targetIdx = Number.isFinite(Number(rawIdx)) ? parseInt(String(rawIdx), 10) : 0;
    if (targetIdx < 0 || targetIdx > 9) {
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: false,
        error: `invalid_target_authuser_index:${targetIdx}`
      });
      return;
    }

    const telemetry = detectAccountTelemetry();
    if (telemetry.active_authuser_index === targetIdx) {
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: true,
        status: "ok",
        active_authuser_index: targetIdx,
        credits_remaining: telemetry.credits_remaining,
        watermark_forced: telemetry.watermark_forced,
        account_tier: telemetry.account_tier
      });
      return;
    }

    activeJobId = job.job_id;
    await sendRuntimeMsg({
      action: "mm_set_config",
      config: {
        mm_pending_switch: {
          job_id: job.job_id,
          target_authuser_index: targetIdx,
          ts: Date.now()
        }
      }
    });

    // 1. Try in-page Switch account / Chuyển đổi tài khoản trigger if visible
    try {
      const directLink = queryAllDeep('a[href*="/u/"]').find((a) => {
        if (!isElementVisible(a)) return false;
        const href = a.getAttribute("href") || "";
        return new RegExp(`/u/${targetIdx}(?:/|\\?|$)`).test(href);
      });
      if (directLink) {
        directLink.click();
        await swDelay(1500);
      } else {
        const switchTrigger = queryAllDeep('button, [role="button"], [role="menuitem"]').find((el) => {
          if (!isElementVisible(el)) return false;
          return /switch account|chuyển đổi tài khoản/i.test(elementLabelText(el));
        });
        if (switchTrigger) {
          switchTrigger.click();
          await swDelay(500);
          const itemLink = queryAllDeep('a[href*="/u/"], [role="menuitem"], button').find((el) => {
            if (!isElementVisible(el)) return false;
            const txt = (el.getAttribute("href") || "") + " " + elementLabelText(el);
            return new RegExp(`/u/${targetIdx}(?:/|\\?|$)`).test(txt);
          });
          if (itemLink) {
            itemLink.click();
            await swDelay(1500);
          }
        }
      }
    } catch (e) {}

    // 2. If still not on /u/<targetIdx>, navigate cleanly via tab update or window.location
    const afterClick = detectAccountTelemetry();
    if (afterClick.active_authuser_index === targetIdx) {
      await sendRuntimeMsg({ action: "mm_set_config", config: { mm_pending_switch: null } });
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: true,
        status: "ok",
        active_authuser_index: targetIdx,
        credits_remaining: afterClick.credits_remaining,
        watermark_forced: afterClick.watermark_forced,
        account_tier: afterClick.account_tier
      });
      activeJobId = null;
      return;
    }

    const targetUrl = `https://flow.google.com/u/${targetIdx}/?mm_slot=${encodeURIComponent(
      cfg.mm_slot
    )}&mm_port=${encodeURIComponent(String(cfg.mm_port))}`;
    const navResp = await sendRuntimeMsg({ action: "mm_navigate_tab", url: targetUrl });
    if (!navResp || !navResp.ok) {
      window.location.assign(targetUrl);
    }
    await swDelay(5000);
    activeJobId = null;
  }

  async function executeFlowJob(job, cfg) {
    const jobType = String(job.job_type || "generate").toLowerCase();
    if (jobType === "switch_account") {
      await executeSwitchAccount(job, cfg);
      return;
    }
    if (jobType === "inspect_dom") {
      const snap = inspectDomSnapshot();
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: true,
        meta: snap
      });
      return;
    }
    if (jobType === "inspect_composer_modes") {
      await ensureInsideFlowProject();
      await applyFlowSystemSettings(job);
      const snap = inspectDomSnapshot();
      const sumEl = queryAllDeep(".settings-summary, button.settings-trigger-button").find((el) =>
        isElementVisible(el)
      );
      snap.job_type = jobType;
      snap.flow_job_mode = String(job.flow_job_mode || "");
      snap.settings_summary = sumEl ? (sumEl.innerText || "").replace(/\s+/g, " ").trim() : "";
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: true,
        meta: snap
      });
      return;
    }
    if (jobType === "harvest_latest") {
      await executeHarvestLatest(job, cfg);
      return;
    }

    activeJobId = job.job_id;
    const jobStartTs = Date.now();
    const timeoutMs = Math.max(15000, (Number(job.timeout_sec) || 300) * 1000);
    const deadline = jobStartTs + timeoutMs;

    const initialQuota = detectQuotaOrRateLimit();
    if (initialQuota) {
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: false,
        quota_exhausted: true,
        error: `quota_detected: ${initialQuota}`
      });
      activeJobId = null;
      return;
    }

    await ensureInsideFlowProject();
    await swDelay(1200);
    const isImageJob =
      jobType === "generate_image" ||
      jobType === "create_image" ||
      String(job.flow_job_mode || "").toLowerCase() === "create_image";
    const beforeUrls = new Set(collectMediaUrls(0));
    const beforeImageUrls = new Set(collectImageTileUrls());
    const beforeTriggers = new Set(findPlayableVideoTriggers());
    const clickedNewTriggers = new WeakSet();

    await clearComposerFirst();
    await applyFlowSystemSettings(job);
    await clearComposerFirst();

    const promptEl = findPromptElement();
    if (!promptEl) {
      await bridgeApi(cfg, "/api/flow/result", "POST", {
        job_id: job.job_id,
        slot_id: cfg.mm_slot,
        ok: false,
        error: "prompt_input_not_found"
      });
      activeJobId = null;
      return;
    }

    const flowJobMode = String(
      job.flow_job_mode || (jobType === "frames_to_video" ? "frames_to_video" : "")
    ).toLowerCase();
    if (!isImageJob && flowJobMode === "frames_to_video") {
      await uploadFrameSlotsIfPresent(job);
    } else {
      await uploadIngredientIfPresent(job, promptEl);
    }

    const activePromptEl = findPromptElement() || promptEl;
    setReactCompatiblePrompt(activePromptEl, String(job.prompt || ""));
    for (let w = 0; w < 8; w++) {
      await swDelay(400);
      const genBtn = queryAllDeep("button").find((btn) => {
        if (!isElementVisible(btn)) return false;
        const lbl = elementLabelText(btn).toLowerCase();
        if (/(từ chối|reject|cancel|hủy|attach|thêm|đính kèm|mic|voice)/i.test(lbl)) return false;
        return /(bắt đầu tạo|send|submit|generate|create|arrow_upward|arrow_forward|gửi|tạo)/i.test(lbl);
      });
      if (!genBtn || !genBtn.disabled) break;
    }
    clickGenerateButton(activePromptEl);

    let lastHbAt = Date.now();
    while (Date.now() < deadline && running) {
      // 1. Auto-click Agent credit confirmation gate ("Luôn phê duyệt trong dự án" / "Phê duyệt")
      const approvedAction = clickApprovalGateIfPresent();
      if (approvedAction) {
        await swDelay(900);
      }

      // 2. Check quota / credit exhaustion
      const quotaHit = detectQuotaOrRateLimit();
      if (quotaHit) {
        await bridgeApi(cfg, "/api/flow/result", "POST", {
          job_id: job.job_id,
          slot_id: cfg.mm_slot,
          ok: false,
          quota_exhausted: true,
          error: `quota_detected: ${quotaHit}`
        });
        activeJobId = null;
        return;
      }

      // 3. Check newly generated image tiles when running Stage-1 Create Image
      if (isImageJob) {
        const curImgUrls = collectImageTileUrls();
        for (const iu of curImgUrls) {
          if (beforeImageUrls.has(iu)) continue;
          const imgB64 = await fetchImageBase64(iu);
          if (imgB64) {
            await bridgeApi(
              cfg,
              "/api/flow/result",
              "POST",
              {
                job_id: job.job_id,
                slot_id: cfg.mm_slot,
                ok: true,
                image_b64: imgB64
              },
              30000
            );
            activeJobId = null;
            return;
          }
        }
        await swDelay(1400);
        continue;
      }

      // 3b. Check newly captured media URLs (DOM <video> + MAIN-world RPC/blob hooks)
      const currentUrls = collectMediaUrls(jobStartTs - 500);
      for (const u of currentUrls) {
        if (beforeUrls.has(u)) continue;
        try {
          const videoB64 = await fetchVideoBase64(u);
          if (videoB64) {
            pauseAllPreviewVideos();
            returnFromEditViewIfNeeded();
            await bridgeApi(
              cfg,
              "/api/flow/result",
              "POST",
              {
                job_id: job.job_id,
                slot_id: cfg.mm_slot,
                ok: true,
                video_b64: videoB64
              },
              30000
            );
            activeJobId = null;
            return;
          }
        } catch (e) {}
      }

      // 4. If a new playable video card appeared on the grid/chat, click play once to mount <video>
      if (Date.now() - jobStartTs >= 4000) {
        const curTriggers = findPlayableVideoTriggers();
        for (const trig of curTriggers) {
          if (!beforeTriggers.has(trig) && !clickedNewTriggers.has(trig)) {
            clickedNewTriggers.add(trig);
            try {
              trig.click();
            } catch (e) {}
            break;
          }
        }
      }

      if (Date.now() - lastHbAt >= 8000) {
        lastHbAt = Date.now();
        const browserId = /Edg\//i.test(navigator.userAgent)
          ? "msedge"
          : /Brave/i.test(navigator.userAgent)
            ? "brave"
            : "chromium";
        const tel = detectAccountTelemetry();
        let sessCdpTs = 0;
        try {
          sessCdpTs = Number(sessionStorage.getItem("mmCdpDriverTs") || 0);
        } catch (e) {}
        const cdpTs = Math.max(
          sessCdpTs,
          Number(
            (document.documentElement &&
              document.documentElement.dataset &&
              document.documentElement.dataset.mmCdpDriverTs) ||
              0
          )
        );
        if (cdpTs > 0 && Date.now() - cdpTs < 25000 && !activeJobId) {
          await swDelay(2500);
          continue;
        }

        const hb = await bridgeApi(cfg, "/api/flow/heartbeat", "POST", {
          slot_id: cfg.mm_slot,
          paused: false,
          job_id: job.job_id,
          generating: true,
          browser_id: browserId,
          tab_title: (document.title || "").slice(0, 140),
          tab_url: location.href.slice(0, 200),
          active_authuser_index: tel.active_authuser_index,
          credits_remaining: tel.credits_remaining,
          watermark_forced: tel.watermark_forced,
          account_tier: tel.account_tier
        });
        if (hb && hb.data && hb.data.cancel_current) {
          activeJobId = null;
          return;
        }
      }

      await swDelay(1400);
    }

    await bridgeApi(cfg, "/api/flow/result", "POST", {
      job_id: job.job_id,
      slot_id: cfg.mm_slot,
      ok: false,
      error: "flow_worker_generation_timeout"
    });
    activeJobId = null;
  }

  async function runPollLoop() {
    await bootstrapQueryParams();
    syncMainCapturedMedia();
    connectKeepAlive();
    acquireWakeLock();

    while (running) {
      try {
        const cfg = await getBridgeConfig();
        const telemetry = detectAccountTelemetry();

        if (cfg.mm_pending_switch && cfg.mm_pending_switch.job_id) {
          const pendingSw = cfg.mm_pending_switch;
          const ageMs = Date.now() - (Number(pendingSw.ts) || 0);
          const targetIdx = Number(pendingSw.target_authuser_index);
          const hasExplicitUrlUser =
            /\/u\/\d+(?:\/|$)/.test(location.pathname || "") ||
            /[?&]authuser=\d+(?:&|$)/.test(location.search || "");
          const docReady =
            document.readyState === "interactive" || document.readyState === "complete";
          const zeroRedirectResolved =
            targetIdx === 0 &&
            telemetry.active_authuser_index === null &&
            !hasExplicitUrlUser &&
            ageMs > 1500 &&
            docReady;
          if (ageMs > 25000) {
            await sendRuntimeMsg({ action: "mm_set_config", config: { mm_pending_switch: null } });
          } else if (telemetry.active_authuser_index === targetIdx || zeroRedirectResolved) {
            const resolvedAuthIdx = zeroRedirectResolved ? 0 : telemetry.active_authuser_index;
            await sendRuntimeMsg({ action: "mm_set_config", config: { mm_pending_switch: null } });
            await bridgeApi(cfg, "/api/flow/result", "POST", {
              job_id: pendingSw.job_id,
              slot_id: cfg.mm_slot,
              ok: true,
              status: "ok",
              active_authuser_index: resolvedAuthIdx,
              credits_remaining: telemetry.credits_remaining,
              watermark_forced: telemetry.watermark_forced,
              account_tier: telemetry.account_tier
            });
          }
        }

        const browserId = /Edg\//i.test(navigator.userAgent)
          ? "msedge"
          : /Brave/i.test(navigator.userAgent)
            ? "brave"
            : "chromium";
        if (cfg.mm_paused) {
          await bridgeApi(cfg, "/api/flow/heartbeat", "POST", {
            slot_id: cfg.mm_slot,
            paused: true,
            job_id: null,
            browser_id: browserId,
            tab_title: (document.title || "").slice(0, 140),
            tab_url: location.href.slice(0, 200),
            active_authuser_index: telemetry.active_authuser_index,
            credits_remaining: telemetry.credits_remaining,
            watermark_forced: telemetry.watermark_forced,
            account_tier: telemetry.account_tier
          });
          await swDelay(3000);
          continue;
        }

        let sessCdpTs = 0;
        try {
          sessCdpTs = Number(sessionStorage.getItem("mmCdpDriverTs") || 0);
        } catch (e) {}
        const cdpTs = Math.max(
          sessCdpTs,
          Number(
            (document.documentElement &&
              document.documentElement.dataset &&
              document.documentElement.dataset.mmCdpDriverTs) ||
              0
          )
        );
        if (cdpTs > 0 && Date.now() - cdpTs < 25000 && !activeJobId) {
          await swDelay(2500);
          continue;
        }

        const hb = await bridgeApi(cfg, "/api/flow/heartbeat", "POST", {
          slot_id: cfg.mm_slot,
          paused: false,
          job_id: activeJobId,
          browser_id: browserId,
          tab_title: (document.title || "").slice(0, 140),
          tab_url: location.href.slice(0, 200),
          active_authuser_index: telemetry.active_authuser_index,
          credits_remaining: telemetry.credits_remaining,
          watermark_forced: telemetry.watermark_forced,
          account_tier: telemetry.account_tier
        });

        if (hb && hb.ok && hb.data && hb.data.job) {
          await executeFlowJob(hb.data.job, cfg);
          await swDelay(500);
          continue;
        }
      } catch (e) {}

      await swDelay(2000);
    }
  }

  runPollLoop();
})();
