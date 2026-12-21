// popup.js — Popup UI for MakingMovie Flow Bridge
(function () {
  const slotInput = document.getElementById("slotInput");
  const portInput = document.getElementById("portInput");
  const tokenInput = document.getElementById("tokenInput");
  const saveBtn = document.getElementById("saveBtn");
  const pingBtn = document.getElementById("pingBtn");
  const pauseBtn = document.getElementById("pauseBtn");
  const statusBox = document.getElementById("statusBox");

  let currentPaused = false;

  const TOKEN_CLIP_RE = /^[a-f0-9]{24,64}$/i;

  function setStatus(text) {
    if (statusBox) statusBox.textContent = text;
  }

  async function tryBootstrapTokenFromClipboard() {
    if (!tokenInput || tokenInput.value.trim()) return tokenInput ? tokenInput.value.trim() : "";
    if (!navigator.clipboard || typeof navigator.clipboard.readText !== "function") return "";
    try {
      const clip = String((await navigator.clipboard.readText()) || "").trim();
      if (TOKEN_CLIP_RE.test(clip)) {
        tokenInput.value = clip;
        await sendMsg({ action: "mm_set_config", config: { mm_token: clip } });
        return clip;
      }
    } catch (e) {}
    return "";
  }

  function renderPauseButton() {
    if (!pauseBtn) return;
    if (currentPaused) {
      pauseBtn.textContent = "Resume Worker";
      pauseBtn.className = "btn-resume";
    } else {
      pauseBtn.textContent = "Pause Worker";
      pauseBtn.className = "btn-pause";
    }
  }

  function sendMsg(payload) {
    return new Promise((resolve) => {
      chrome.runtime.sendMessage(payload, (resp) => {
        void (chrome.runtime && chrome.runtime.lastError);
        resolve(resp || null);
      });
    });
  }

  async function loadInitialConfig() {
    const resp = await sendMsg({ action: "mm_get_config" });
    if (resp && resp.ok && resp.config) {
      slotInput.value = resp.config.mm_slot || "slot_1";
      portInput.value = String(resp.config.mm_port || 5695);
      tokenInput.value = resp.config.mm_token || "";
      currentPaused = Boolean(resp.config.mm_paused);
      renderPauseButton();
      if (!tokenInput.value.trim()) {
        await tryBootstrapTokenFromClipboard();
      }
      setStatus(
        `Slot: ${slotInput.value} | Port: ${portInput.value} | State: ${
          currentPaused ? "PAUSED" : "ACTIVE"
        }`
      );
    } else {
      setStatus("Ready (unable to read storage).");
    }
    await runPing(false);
  }

  async function saveCurrentConfig() {
    if (tokenInput && !tokenInput.value.trim()) {
      await tryBootstrapTokenFromClipboard();
    }
    const patch = {
      mm_slot: (slotInput.value || "slot_1").trim() || "slot_1",
      mm_port: parseInt(portInput.value, 10) || 5695,
      mm_token: (tokenInput.value || "").trim(),
      mm_paused: currentPaused
    };
    const resp = await sendMsg({ action: "mm_set_config", config: patch });
    if (resp && resp.ok) {
      setStatus(
        `Saved: Slot=${resp.config.mm_slot}, Port=${resp.config.mm_port}, ${
          resp.config.mm_paused ? "PAUSED" : "ACTIVE"
        }`
      );
    } else {
      setStatus("Failed to save settings.");
    }
  }

  async function runPing(showConnecting = true) {
    if (tokenInput && !tokenInput.value.trim()) {
      await tryBootstrapTokenFromClipboard();
    }
    if (showConnecting) setStatus("Pinging local bridge...");
    const port = parseInt(portInput.value, 10) || 5695;
    const resp = await sendMsg({ action: "mm_test_ping", port });
    if (resp && resp.ok && resp.data) {
      const d = resp.data;
      const activeCount = Array.isArray(d.active_slots) ? d.active_slots.length : 0;
      const healthyCount = Array.isArray(d.healthy_slots) ? d.healthy_slots.length : 0;
      setStatus(
        `Bridge OK (127.0.0.1:${d.port || port}) | State: ${d.state || "idle"} | ` +
          `Active: ${activeCount}, Healthy: ${healthyCount}, Queue: ${d.queue_depth || 0}`
      );
    } else {
      setStatus(
        `Bridge offline on 127.0.0.1:${port} (${
          (resp && (resp.error || `HTTP ${resp.status}`)) || "unreachable"
        })`
      );
    }
  }

  if (saveBtn) {
    saveBtn.addEventListener("click", () => {
      saveCurrentConfig();
    });
  }

  if (pingBtn) {
    pingBtn.addEventListener("click", () => {
      runPing(true);
    });
  }

  if (pauseBtn) {
    pauseBtn.addEventListener("click", async () => {
      currentPaused = !currentPaused;
      renderPauseButton();
      await saveCurrentConfig();
    });
  }

  loadInitialConfig();
})();
