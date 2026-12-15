// ============================================================
// content_script.js — Giai đoạn 29 + AskCpl V6 Bridge 0-API (IIFE Guarded)
// ============================================================
(function () {
    try {
        if (typeof window.__ASKCPL_CS_IS_ALIVE__ === "function" && window.__ASKCPL_CS_IS_ALIVE__()) {
            return;
        }
        if (typeof window.__ASKCPL_CS_TEARDOWN__ === "function") {
            try { window.__ASKCPL_CS_TEARDOWN__(); } catch (e) { }
        }
    } catch (e) { }
    window.__ASKCPL_CS_LOADED__ = true;
    window.__ASKCPL_CS_IS_ALIVE__ = function () {
        try {
            return Boolean(typeof chrome !== "undefined" && chrome.runtime && chrome.runtime.id);
        } catch (e) {
            return false;
        }
    };

    let isRunning = false;
    let currentDay = 1;
    let prefixStr = "Day ";
    let currentAgentName = "";
    let folderName = "";
    let dayIndex = [];

    // ── NEW: Nền tảng và Roadmap ──
    let currentPlatform = "copilot";
    let roadmapData = null;
    let historySummaries = [];

    // Helper: Tự động tính toán ngày cuối cùng từ Roadmap nếu người dùng không nhập
    function calcAutoEndDay(rData, mode) {
        if (!rData || !Array.isArray(rData) || rData.length === 0) return null;
        try {
            if (mode === 'file_md') {
                return Math.max(...rData.map(d => d.day));
            } else if (mode === 'table_md') {
                return Math.max(...rData.flatMap(c => c.days.map(d => d.day)));
            }
        } catch (e) {
            console.error("Lỗi tính auto endDay:", e);
        }
        return null;
    }

    // Advanced & Config
    let endDay = null;
    let promptMode = 'basic';
    let isAdvanced = false;
    let topicPromptStr = "";
    let targetCount = 4;
    let detailConfigs = [];
    let topicMemory = {};
    let currentTabId = null;
    let autoFollowUp = true;
    let maxFollowUp = 3;

    // ── Delay helper (tự chuyển qua Service Worker sw_delay cho MỌI waitMs > 0 khi document.hidden === true để miễn nhiễm bóp 60s khi tab không được chọn / tắt màn hình) ──
    function delay(ms) {
        const waitMs = Math.max(0, Number(ms) || 0);
        if (
            waitMs > 0 &&
            waitMs <= 25000 &&
            typeof document !== "undefined" &&
            document.hidden &&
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
                const fallbackTimer = setTimeout(finish, waitMs + 3500);
                try {
                    chrome.runtime.sendMessage({ action: "sw_delay", ms: waitMs }, () => {
                        void (chrome.runtime && chrome.runtime.lastError);
                        clearTimeout(fallbackTimer);
                        finish();
                    });
                } catch (e) {
                    clearTimeout(fallbackTimer);
                    setTimeout(finish, waitMs);
                }
            });
        }
        return new Promise(r => setTimeout(r, waitMs));
    }

    let _keepAliveInterval = null;
    let _silentAudio = null;
    let _audioCtx = null; // Skill 8.N: AudioContext Silent Oscillator chống throttle tab nền
    let _silentOsc = null;
    let _silentGain = null;
    let _audioGestureBound = false;
    let _bridgeKeepAlivePort = null; // MV3 Long-Lived Port giữ SW sống & nhận alarm_tick từ SW
    let _heartbeatInterval = null; // F6a: Heartbeat để popup biết loop còn sống
    let _audioHealthInterval = null; // GĐ47-A: Kiểm tra audio bị tắt bởi browser
    let _wakeLockAbort = null; // GĐ47-B: Web Locks API — ngăn Chrome throttle tab

    function _startSilentOscillator() {
        try {
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            if (!_audioCtx) {
                _audioCtx = new AudioCtx();
                _silentOsc = _audioCtx.createOscillator();
                _silentGain = _audioCtx.createGain();
                // 1 Hz hạ âm + gain 0.00001 (-100 dB): hoàn toàn không nghe thấy nhưng Chrome vẫn coi là luồng audio sống
                _silentOsc.frequency.value = 1;
                _silentGain.gain.value = 0.00001;
                _silentOsc.connect(_silentGain);
                _silentGain.connect(_audioCtx.destination);
                _silentOsc.start();
            }
            if (_audioCtx.state === 'suspended') {
                _audioCtx.resume().catch(() => { });
            }
        } catch (e) { }
    }

    function _onKeepAliveGesture() {
        if (_audioCtx && _audioCtx.state === 'suspended') {
            _audioCtx.resume().catch(() => { });
        }
        if (_silentAudio && _silentAudio.paused) {
            _silentAudio.play().catch(() => { });
        }
    }

    function _connectBridgeKeepAlivePort() {
        if (_bridgeKeepAlivePort || !(chrome.runtime && chrome.runtime.connect)) return;
        try {
            const port = chrome.runtime.connect({ name: 'askcpl-bridge-keepalive' });
            _bridgeKeepAlivePort = port;
            // Đồng bộ lại ngay trạng thái job đang chạy nếu Port vừa tự nối lại sau mốc 5 phút của Chrome!
            try {
                port.postMessage({ type: 'job_state', active: Boolean(bridgeCurrentJob) });
            } catch (e) { }
            port.onMessage.addListener((msg) => {
                if (msg && msg.type === 'raf_pulse') {
                    try { window.postMessage({ __askcplRafPulse: 1 }, '*'); } catch (e) { }
                    return;
                }
                if (msg && msg.type === 'sw_keepalive_ping') {
                    try {
                        port.postMessage({ type: 'pong_tab', jobActive: Boolean(bridgeCurrentJob), ts: Date.now() });
                    } catch (e) { }
                    if (document.hidden && bridgeCurrentJob) {
                        try { window.postMessage({ __askcplRafPulse: 1 }, '*'); } catch (e) { }
                    }
                    return;
                }
                if (msg && msg.type === 'alarm_tick' && bridgeRunning) {
                    // SW alarm tick không bị renderer timer-throttling bóp -> gửi heartbeat ngay cho AskCplBridge
                    const activeJobId = bridgeCurrentJob ? bridgeCurrentJob.job_id : null;
                    sendBridgeHeartbeat(currentPlatform, activeJobId, bridgeInflightChars, isAIGenerating());
                }
            });
            port.onDisconnect.addListener(() => {
                if (_bridgeKeepAlivePort === port) _bridgeKeepAlivePort = null;
                if (bridgeRunning || isRunning) {
                    // Dùng delay() (ủy quyền qua sw_delay khi document.hidden === true) thay vì setTimeout bị bóp 60s!
                    delay(1200).then(() => {
                        if (bridgeRunning || isRunning) _connectBridgeKeepAlivePort();
                    });
                }
            });
        } catch (e) {
            _bridgeKeepAlivePort = null;
        }
    }

    function _playKeepAliveAudio() {
        if (!_silentAudio) return;
        const p = _silentAudio.play();
        if (p && typeof p.catch === 'function') {
            p.catch(() => {
                // F4: Autoplay bị block (thường sau reload) — retry sau 3s khi user có thể interact
                setTimeout(() => {
                    if (_silentAudio) _silentAudio.play().catch(() => { });
                }, 3000);
            });
        }
    }

    function setupKeepAlive(lightweightBridge = false) {
        // Ở chế độ Bridge v2.0.9 (Siêu nhẹ cho máy RAM 8GB): đã có Service Worker sw_delay + chrome.alarms + chrome.power + IPC raf_pulse,
        // KHÔNG bật AudioContext / <audio> WAV loop để tiết kiệm nguyên 1 tiến trình/luồng Audio Renderer của Chrome!
        if (!lightweightBridge) {
            _startSilentOscillator();
            if (!_audioGestureBound) {
                _audioGestureBound = true;
                window.addEventListener('pointerdown', _onKeepAliveGesture, { passive: true });
                window.addEventListener('keydown', _onKeepAliveGesture, { passive: true });
            }
            if (!_silentAudio) {
                _silentAudio = document.createElement('audio');
                _silentAudio.src = "data:audio/wav;base64,UklGRigAAABXQVZFZm10IBIAAAABAAEARKwAAIhYAQACABAAAABkYXRhAgAAAAEA";
                _silentAudio.loop = true;
                _silentAudio.volume = 0.01;
                _playKeepAliveAudio();
            }
            if (!_audioHealthInterval) {
                _audioHealthInterval = setInterval(() => {
                    if (_audioCtx && _audioCtx.state === 'suspended') {
                        _audioCtx.resume().catch(() => { });
                    }
                    if (_silentAudio && _silentAudio.paused) {
                        _silentAudio.play().catch(() => { });
                    }
                }, 10000);
            }
        }
        // GĐ47-B: Web Locks API (0 byte audio buffer, 0% CPU) — giữ lock chia sẻ ngăn Chrome đóng băng tab khi bị ẩn
        if (!_wakeLockAbort && typeof navigator !== 'undefined' && navigator.locks) {
            _wakeLockAbort = new AbortController();
            navigator.locks.request(
                'askcpl_wakeLock',
                { mode: 'shared', signal: _wakeLockAbort.signal },
                () => new Promise(resolve => {
                    _wakeLockAbort._resolve = resolve;
                })
            ).catch(() => { _wakeLockAbort = null; });
            appLog(lightweightBridge
                ? '🪶 Đã bật chế độ Siêu Nhẹ (Web Lock + SW IPC, tắt Audio ngầm) tiết kiệm RAM cho trình duyệt'
                : '🔒 Web Lock + AudioContext keepalive đã bật — giảm tối đa throttle tab nền');
        }
        // MV3 Long-Lived Port giữ Service Worker sống và nhận alarm_tick từ SW
        _connectBridgeKeepAlivePort();
        // Keepalive ping đến background Service Worker
        if (!_keepAliveInterval) {
            _keepAliveInterval = setInterval(() => {
                if (_bridgeKeepAlivePort) {
                    try { _bridgeKeepAlivePort.postMessage({ type: 'ping' }); } catch (e) { }
                } else if (chrome.runtime && chrome.runtime.id) {
                    chrome.runtime.sendMessage({ action: 'ping' }).catch(() => { });
                }
            }, 20000);
        }
        // F6a: Heartbeat — cập nhật timestamp mỗi 15s để popup phát hiện loop chết
        if (!_heartbeatInterval) {
            _heartbeatInterval = setInterval(() => {
                if (!isRunning || !currentTabId) return;
                chrome.storage.local.get(['runningStates'], (res) => {
                    const states = res.runningStates || {};
                    if (states[currentTabId]) {
                        states[currentTabId].lastHeartbeat = Date.now();
                        chrome.storage.local.set({ runningStates: states });
                    }
                });
            }, 15000);
        }
    }

    function teardownKeepAlive() {
        if (_audioGestureBound) {
            _audioGestureBound = false;
            window.removeEventListener('pointerdown', _onKeepAliveGesture);
            window.removeEventListener('keydown', _onKeepAliveGesture);
        }
        if (_silentOsc) {
            try { _silentOsc.stop(); _silentOsc.disconnect(); } catch (e) { }
            _silentOsc = null;
        }
        if (_silentGain) {
            try { _silentGain.disconnect(); } catch (e) { }
            _silentGain = null;
        }
        if (_audioCtx) {
            try { _audioCtx.close().catch(() => { }); } catch (e) { }
            _audioCtx = null;
        }
        if (_silentAudio) {
            _silentAudio.pause();
            _silentAudio.removeAttribute('src');
            _silentAudio = null;
        }
        if (_bridgeKeepAlivePort) {
            try { _bridgeKeepAlivePort.disconnect(); } catch (e) { }
            _bridgeKeepAlivePort = null;
        }
        // GĐ47-A: Dừng audio health check
        if (_audioHealthInterval) {
            clearInterval(_audioHealthInterval);
            _audioHealthInterval = null;
        }
        // GĐ47-B: Giải phóng Web Lock
        if (_wakeLockAbort) {
            if (typeof _wakeLockAbort._resolve === 'function') _wakeLockAbort._resolve();
            _wakeLockAbort.abort();
            _wakeLockAbort = null;
            appLog('🔓 Web Lock released');
        }
        if (_keepAliveInterval) {
            clearInterval(_keepAliveInterval);
            _keepAliveInterval = null;
        }
        // F6a: Dừng heartbeat
        if (_heartbeatInterval) {
            clearInterval(_heartbeatInterval);
            _heartbeatInterval = null;
        }
    }

    window.__ASKCPL_CS_TEARDOWN__ = function () {
        isRunning = false;
        if (typeof bridgeRunning !== "undefined") bridgeRunning = false;
        if (typeof bridgeCurrentJob !== "undefined") bridgeCurrentJob = null;
        try { teardownKeepAlive(); } catch (e) { }
    };

    function safeSendMessage(msg) {
        if (chrome.runtime && chrome.runtime.id) {
            try { chrome.runtime.sendMessage(msg).catch(() => { }); } catch (e) { }
        }
    }

    let _logQueue = [];
    let _logTimer = null;
    const MAX_POPUP_LOG_LINES = 60;
    const LOG_FLUSH_INTERVAL_MS = 10000; // Gom ghi LevelDB tối đa 10s/lần (giảm 95% I/O đĩa của Chrome!)
    function flushLogs() {
        _logTimer = null;
        if (!_logQueue.length) return;
        const text = _logQueue.slice(-MAX_POPUP_LOG_LINES).join('\n');
        _logQueue = [];
        safeSendMessage({ action: "add_log", text });
        chrome.storage.local.get(['popup_logs'], (r) => {
            const prev = (r && r.popup_logs) || '';
            const combined = (prev ? (prev + '\n' + text) : text).split('\n').slice(-MAX_POPUP_LOG_LINES).join('\n');
            chrome.storage.local.set({ popup_logs: combined });
        });
    }
    function appLog(msg) {
        const time = new Date().toLocaleTimeString('vi-VN');
        const logStr = `[${time}] ${msg}`;
        console.log("[AutoLearner] " + logStr);
        _logQueue.push(logStr);
        if (_logQueue.length > MAX_POPUP_LOG_LINES * 2) {
            _logQueue = _logQueue.slice(-MAX_POPUP_LOG_LINES);
        }
        if (!_logTimer) _logTimer = setTimeout(flushLogs, LOG_FLUSH_INTERVAL_MS);
    }
    function sendStatus(text) {
        appLog("STATUS: " + text);
        safeSendMessage({ action: "update_status", text });
    }

    // ── Modern UTF-8 Base64 helpers (TextEncoder / TextDecoder — no deprecated escape/unescape) ──
    function encodeBase64Utf8(obj) {
        const bytes = new TextEncoder().encode(JSON.stringify(obj));
        let binary = "";
        for (let i = 0; i < bytes.length; i += 0x8000) {
            binary += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
        }
        return btoa(binary);
    }
    function decodeBase64Utf8(encoded) {
        const binary = atob(encoded);
        const bytes = Uint8Array.from(binary, c => c.charCodeAt(0));
        return JSON.parse(new TextDecoder().decode(bytes));
    }

    function autoSave() {
        const sessionObj = {
            agentName: currentAgentName, folderName, prefix: prefixStr,
            lastDay: currentDay, totalSaved: dayIndex.length,
            savedAt: new Date().toISOString(), days: dayIndex,
            topicMemory: topicMemory,
            platform: currentPlatform,
            // FIX GĐ 44: KHÔNG lưu roadmapData vào session.json — được lưu riêng ở key 'roadmap_active'
            historySummaries: historySummaries,
            promptMode: promptMode,
            isAdvanced: isAdvanced,
            topicPromptStr: topicPromptStr,
            targetCount: targetCount,
            details: detailConfigs,
            autoFollowUp: autoFollowUp,
            maxFollowUp: maxFollowUp
        };
        const sessionBase64 = encodeBase64Utf8(sessionObj);

        chrome.storage.local.set({
            autosave_data: dayIndex, autosave_name: currentAgentName,
            autosave_day: currentDay, autosave_folder: folderName,
            autosave_session_json: sessionBase64
        });
    }

    // Fix 1: Save toàn bộ state ngay trước khi reload — đảm bảo autosave_session_json luôn tồn tại
    function saveStateForReload() {
        const agentName = currentAgentName || 'Copilot';
        const folder = folderName || makeFolderName(agentName);
        const lastDone = Math.max(0, currentDay - 1);
        const sessionObj = {
            agentName, folderName: folder, prefix: prefixStr,
            lastDay: lastDone, totalSaved: dayIndex.length,
            savedAt: new Date().toISOString(), days: dayIndex,
            topicMemory, platform: currentPlatform,
            historySummaries, promptMode, isAdvanced,
            topicPromptStr, targetCount, details: detailConfigs,
            autoFollowUp, maxFollowUp
        };
        const sessionBase64 = encodeBase64Utf8(sessionObj);
        return new Promise(resolve => {
            chrome.storage.local.set({
                autosave_data: dayIndex,
                autosave_name: agentName,
                autosave_day: lastDone,
                autosave_folder: folder,
                autosave_session_json: sessionBase64
            }, resolve);
        });
    }
    function clearAutoSave() {
        chrome.storage.local.remove(['autosave_data', 'autosave_name', 'autosave_day', 'autosave_folder', 'autosave_session_json']);
    }

    // ── Running State (Popup Sync + Auto-Resume) ──────────────────
    function saveRunningState(nextDay, lastSaved) {
        if (!currentTabId) return;
        chrome.storage.local.get(['runningStates'], (res) => {
            const states = res.runningStates || {};
            states[currentTabId] = {
                isRunning: true,
                tabId: currentTabId,
                currentDay: nextDay,
                endDay, promptMode, isAdvanced, topicPromptStr, targetCount, detailConfigs, topicMemory,
                autoFollowUp, maxFollowUp,
                agentName: currentAgentName,
                folderName,
                prefix: prefixStr,
                platform: currentPlatform,
                // FIX GĐ 44: KHÔNG lưu roadmapData vào runningStates
                // roadmapData (3000 bài) sẽ làm storage vượt giới hạn 10MB của chrome.storage.local
                historySummaries: historySummaries,
                lastSaved: lastSaved || '',
                lastHeartbeat: Date.now(),
                savedAt: new Date().toISOString()
            };
            chrome.storage.local.set({ runningStates: states });
        });
    }
    function clearRunningState() {
        // Chỉ xóa trạng thái của chính tab hiện tại để không phá hủy các tab khác đang chạy song song
        chrome.storage.local.get(['runningStates'], (res) => {
            const states = res.runningStates || {};
            if (currentTabId && states[currentTabId]) {
                delete states[currentTabId];
                chrome.storage.local.set({ runningStates: states });
            }
        });
    }

    // F2: Khai báo TRƯỚC pagehide listener để flag được set đúng
    let _isIntentionalReload = false;

    // ── Tự xóa state khi tab bị đóng / navigate đi (Edge fix) ─────
    window.addEventListener('pagehide', () => {
        if (isRunning) {
            if (dayIndex.length > 0) { updateIndex(); saveSession(); }
            if (!_isIntentionalReload) {
                clearRunningState();
            }
            isRunning = false;
        }
    });

    // ── F1: Khôi phục vòng lặp nếu script cố ý reload trang ──────
    // Dùng chrome.storage.local thay sessionStorage (tin cậy hơn trên Chrome)
    chrome.storage.local.get(['askcpl_reload_flag'], (res) => {
        const flag = res.askcpl_reload_flag;
        // Expire sau 15s để tránh false-positive khi Edge restore tab cũ
        const isIntentional = flag && flag.active && (Date.now() - (flag.ts || 0) < 15000);
        // Xóa flag ngay lập tức để không bị dùng lại
        chrome.storage.local.remove(['askcpl_reload_flag']);

        if (isIntentional) {
            appLog('🔄 Khôi phục vòng lặp sau khi script tự reload...');
            chrome.storage.local.get(['autosave_session_json'], (res2) => {
                if (res2.autosave_session_json) {
                    try {
                        const s = decodeBase64Utf8(res2.autosave_session_json);
                        chrome.runtime.sendMessage({ action: "get_tab_id" }, (response) => {
                            const tId = (response && response.tabId) ? response.tabId : Date.now();
                            // Fix 3: isFromReload=true → runNextDay(true) → không click New Chat lần đầu
                            handleResumeSessionRequest({
                                tabId: tId,
                                session: s,
                                currentDay: s.lastDay + 1,
                                isFromReload: true
                            });
                        });
                    } catch (e) { appLog('❌ Lỗi parse session sau reload: ' + e); }
                } else {
                    // Fix 1 đã đảm bảo luôn có session, trường hợp này chỉ xảy ra nếu storage bị xóa bời bên ngoài
                    appLog('⚠️ Không có autosave_session_json sau reload. Thử tiếp tục từ đầu...');
                    // Fallback: reload lần 2 sẽ không có flag nên sẽ khởi động bình thường
                }
            });
        } else {
            // Phiên mở tab bình thường: KHÔNG xóa runningStates của các tab khác đang chạy!
        }
    });

    // ── Tự khôi phục Bridge Worker 3 tầng: (1) Reload chủ đích, (2) Cùng Tab (F5 / Crash), (3) Mở lại Chrome / Tab mới (Sticky) ──
    chrome.storage.local.get(['askcpl_bridge_reload_flag', 'askcpl_bridge_config', 'askcpl_bridge_tabs', 'askcpl_bridge_sticky'], (res) => {
        const flag = res.askcpl_bridge_reload_flag;
        const isIntentional = flag && flag.active && (Date.now() - (flag.ts || 0) < 25000);
        if (flag) chrome.storage.local.remove(['askcpl_bridge_reload_flag']);
        if (isIntentional && res.askcpl_bridge_config) {
            const bcfg = res.askcpl_bridge_config;
            appLog('🔄 Khôi phục Bridge Worker sau khi reload cứu tab...');
            delay(2200).then(() => {
                if (!bridgeRunning) startAskCplBridgeWorker(bcfg);
            });
            return;
        }
        if (!(chrome.runtime && chrome.runtime.sendMessage)) return;
        chrome.runtime.sendMessage({ action: "get_tab_id" }, (idResp) => {
            if (chrome.runtime && chrome.runtime.lastError) return;
            const tid = idResp && idResp.tabId ? String(idResp.tabId) : null;
            const tabsMap = res.askcpl_bridge_tabs;
            const entry = tid && tabsMap && typeof tabsMap === 'object' ? tabsMap[tid] : null;
            if (entry && entry.active && !bridgeRunning) {
                appLog(`🔄 Tự động nối lại Bridge Worker (${entry.platform}) sau khi reload trang ${location.pathname}...`);
                delay(2200).then(() => {
                    if (!bridgeRunning) {
                        startAskCplBridgeWorker({
                            port: entry.port,
                            token: entry.token,
                            platform: entry.platform
                        });
                    }
                });
                return;
            }
            // Tầng 3 (Sticky Auto-Reconnect): khi mở lại Chrome hoặc mở tab AI mới trong lúc phiên Bridge vẫn đang bật
            const hostPlat = detectHostPlatform();
            const sticky = res.askcpl_bridge_sticky;
            if (hostPlat && sticky && sticky.enabled && !bridgeRunning) {
                chrome.runtime.sendMessage({
                    action: "bridge_should_sticky_autostart",
                    platform: hostPlat
                }, (stResp) => {
                    if (chrome.runtime && chrome.runtime.lastError) return;
                    if (stResp && stResp.shouldStart && stResp.cfg && !bridgeRunning) {
                        appLog(`🔗 Tự động nối lại Bridge Worker (${hostPlat}) theo cấu hình Sticky...`);
                        delay(2200).then(() => {
                            if (!bridgeRunning) {
                                startAskCplBridgeWorker({
                                    port: stResp.cfg.port,
                                    token: stResp.cfg.token,
                                    platform: stResp.cfg.platform || "auto"
                                });
                            }
                        });
                    }
                });
            }
        });
    });

    // ── Kiểm tra autosave khi script được inject ──────────────────
    // Chỉ thông báo cho Popup biết có dữ liệu cũ để người dùng chủ động khôi phục.
    chrome.storage.local.get(
        ['autosave_data', 'autosave_name', 'autosave_day', 'autosave_folder'],
        (result) => {
            if (result.autosave_data?.length > 0) {
                const savedName = result.autosave_name || 'Copilot';
                const count = result.autosave_data.length;
                safeSendMessage({ action: "update_status", text: `⚠️ Dữ liệu cũ: ${count} bài từ [${savedName}]. Nhấn Recover hoặc chạy mới.` });
                safeSendMessage({ action: "has_autosave", count, name: savedName, lastDay: result.autosave_day || '?' });
            }
        }
    );

    // ── Helpers ───────────────────────────────────────────────────
    function makeFolderName(name) {
        return (name || "Copilot").replace(/[^a-zA-Z0-9_\u00C0-\u024F\u1E00-\u1EFF]/g, '_').slice(0, 50);
    }
    function escapeHtml(str) {
        if (!str) return '';
        return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }
    function detectAgentName() {
        const title = (document.title || "").replace(/[-|–—]\s*(Microsoft\s*)?Copilot\s*$/i, "").replace(/[-|–—]\s*Bing\s*$/i, "").replace(/[-|–—]\s*Microsoft\s*365\s*$/i, "").trim();
        if (title.length > 0 && title.length < 80) return title;
        const h1 = document.querySelector('h1');
        if (h1?.innerText?.trim()) return h1.innerText.trim().slice(0, 50);
        return "Copilot";
    }

    // ── Kiểm tra phần tử khả dụng (không gãy khi position:fixed hoặc tab đang chạy nền) ──
    function isElementUsable(el) {
        if (!el || !el.isConnected) return false;
        if (el.disabled || el.getAttribute('aria-disabled') === 'true') return false;
        if (el.offsetParent !== null) return true;
        try {
            const st = window.getComputedStyle(el);
            if (!st) return false;
            return st.display !== 'none' && st.visibility !== 'hidden' && st.opacity !== '0';
        } catch (e) {
            return false;
        }
    }

    // ── New Chat ──────────────────────────────────────────────────
    const NEW_CHAT_SELECTORS = ['[data-automation-id="newChatButton"]', '[data-testid="newChatButton"]', 'button[aria-label="New chat"]', 'button[aria-label*="new chat" i]', 'button[title*="New chat" i]'];
    function clickNewChat() {
        if (currentPlatform === 'gemini') {
            // Giữ đúng tài khoản Google đa phiên (/u/9/...) — tuyệt đối không click link /app trần nếu đang ở /u/N/!
            const uMatch = (location.pathname || '').match(/^(\/u\/\d+)(?:\/|$)/i);
            const accPrefix = uMatch ? uMatch[1] : '';
            const selectors = [
                'a[data-test-id="new-chat-button"]',
                'button[data-test-id="new-chat-button"]',
                '[data-test-id="new-chat-button"]',
                ...(accPrefix
                    ? [`a[href="${accPrefix}/app"]`, `a[href="${accPrefix}/app/"]`, `a[href^="${accPrefix}/app?"]`]
                    : ['a[href="/app"]', 'a[href="/app/"]', 'a[href^="/app?"]']),
                'button[aria-label*="New chat" i]',
                'a[aria-label*="New chat" i]',
                'button[aria-label*="trò chuyện mới" i]',
                'a[aria-label*="trò chuyện mới" i]',
                'button[mattooltip*="New chat" i]',
                'button[mattooltip*="trò chuyện mới" i]'
            ];
            for (const sel of selectors) {
                const btn = document.querySelector(sel);
                if (isElementUsable(btn)) {
                    btn.click();
                    appLog('🆕 Đã click New Chat Gemini: ' + sel);
                    return true;
                }
            }
            // Text fallback (bao gồm "Cuộc trò chuyện mới" trên Gemini tiếng Việt)
            const els = Array.from(document.querySelectorAll('span, div, p, a, button'));
            const newChatEl = els.find(el => {
                if (el.children.length > 2) return false;
                const txt = (el.innerText || el.textContent || '').trim().toLowerCase();
                if (!txt || txt.length > 40) return false;
                return (
                    txt === 'new chat' ||
                    txt === 'trò chuyện mới' ||
                    txt === 'cuộc trò chuyện mới' ||
                    txt === 'chat mới' ||
                    txt.includes('cuộc trò chuyện mới')
                );
            });
            if (newChatEl) {
                const clickable = newChatEl.closest('button, a, [role="button"]') || newChatEl;
                if (isElementUsable(clickable)) {
                    clickable.click();
                    appLog('🆕 Đã click New Chat Gemini (Text Fallback)');
                    return true;
                }
            }
        }
        if (currentPlatform === 'chatgpt') {
            const btn = document.querySelector('a[href="/"], button[aria-label*="New chat" i], button[data-testid="create-new-chat-button"]');
            if (isElementUsable(btn)) { btn.click(); appLog('🆕 Đã click New Chat ChatGPT'); return true; }
        }
        if (currentPlatform === 'grok') {
            const grokSels = [
                'a[href="/"]', 'a[href="/chat"]',
                'button[aria-label*="New chat" i]', 'button[aria-label*="Cuộc trò chuyện mới" i]',
                'a[aria-label*="New chat" i]', '[data-testid="new-chat-button"]'
            ];
            for (const sel of grokSels) {
                const btn = document.querySelector(sel);
                if (isElementUsable(btn)) {
                    btn.click(); appLog('🆕 Đã click New Chat Grok: ' + sel); return true;
                }
            }
        }
        if (currentPlatform === 'claude') {
            const btn = document.querySelector('a[href="/new"], button[aria-label*="New chat" i]');
            if (isElementUsable(btn)) { btn.click(); appLog('🆕 Đã click New Chat Claude'); return true; }
        }
        if (currentPlatform === 'perplexity' || currentPlatform === 'deepseek') {
            const btn = document.querySelector('a[href="/"], [data-testid="new-chat-button"], div[role="button"][aria-label*="New" i], button[aria-label*="New" i], button[aria-label*="Trò chuyện mới" i]');
            if (isElementUsable(btn)) { btn.click(); appLog('🆕 Đã click New Chat ' + currentPlatform); return true; }
            if (currentPlatform === 'deepseek') {
                const dsNodes = Array.from(document.querySelectorAll('div[role="button"], button, a'));
                const dsNew = dsNodes.find(el => {
                    if (!isElementUsable(el) || el.children.length > 4) return false;
                    const t = (el.innerText || el.textContent || '').trim().toLowerCase();
                    return t === 'new chat' || t === 'cuộc trò chuyện mới' || t === 'trò chuyện mới' || t === '开启新对话';
                });
                if (dsNew) { dsNew.click(); appLog('🆕 Đã click New Chat DeepSeek (role=button)'); return true; }
            }
        }
        for (const sel of NEW_CHAT_SELECTORS) {
            const btn = document.querySelector(sel);
            if (isElementUsable(btn)) {
                btn.click();
                appLog('🆕 Đã click New Chat: ' + sel);
                return true;
            }
        }
        appLog('⚠️ Không tìm thấy nút New Chat.');
        return false;
    }

    async function waitForNewChatReady() {
        appLog('⏳ Chờ 3s để DOM settle...');
        await delay(3000);
        const maxWaitMs = 30000; // 30 seconds max wait
        const startTime = Date.now();
        while (Date.now() - startTime < maxWaitMs) {
            _cachedInput = null;
            const input = findChatInput();
            if (!input) { await delay(1500); continue; }
            const empty = ((input.tagName === 'TEXTAREA' && input.value.trim() === '') || (input.isContentEditable && input.innerText.trim() === ''));
            if (empty) return true;
            await delay(1500);
        }
        appLog('⚠️ Quá thời gian 30s chờ New Chat. Đang lưu state và reload...');
        _isIntentionalReload = true;
        // Fix 1: Lưu toàn bộ state TRƯỚC reload — kể cả khi chưa có Day nào hoàn thành
        await saveStateForReload();
        // Ghi flag và reload trong callback để đảm bảo storage đã ghi xong
        // Giới hạn tối đa 3 lần reload — sau đó dừng hẳn để tránh vòng lặp reload vô hạn (dừng/đứng)
        await new Promise(resolve => {
            chrome.storage.local.get(['askcpl_reload_count'], (res2) => {
                const reloadCount = (res2.askcpl_reload_count || 0) + 1;
                if (reloadCount > 3) {
                    appLog('❌ Đã reload quá 3 lần vẫn không có ô nhập. Dừng để kiểm tra.');
                    chrome.storage.local.remove(['askcpl_reload_count', 'askcpl_reload_flag']);
                    safeSendMessage({ action: "loop_finished", text: 'Dừng: không tìm thấy ô nhập chat sau nhiều lần reload.' });
                    isRunning = false;
                    teardownKeepAlive();
                    clearRunningState();
                    return resolve();
                }
                chrome.storage.local.set({ askcpl_reload_count: reloadCount }, () => {
                    chrome.storage.local.set({ askcpl_reload_flag: { active: true, ts: Date.now() } }, () => {
                        location.reload();
                        resolve();
                    });
                });
            });
        });
        return false;
    }

    // ── Gửi message tải file có cơ chế Retry (Fix lỗi SW ngủ quên) ──
    async function sendDownloadMessageWithRetry(msg, maxRetries = 3) {
        for (let attempt = 1; attempt <= maxRetries; attempt++) {
            try {
                await chrome.runtime.sendMessage(msg);
                return; // Thành công
            } catch (e) {
                if (e.message.includes("Receiving end does not exist") || e.message.includes("establish connection")) {
                    appLog(`⚠️ [Retry ${attempt}/${maxRetries}] Lỗi kết nối Background (SW có thể đang ngủ). Thử lại sau 1s...`);
                    await delay(1000);
                } else {
                    appLog(`❌ Lỗi gửi download: ${e.message}`);
                    return;
                }
            }
        }
        appLog(`❌ Thất bại sau ${maxRetries} lần gửi message download.`);
    }

    // ── Download senders ──────────────────────────────────────────
    function downloadDayHtml(dayLabel, rawHtmlContent) {
        const filename = `${folderName}/day_${currentDay}.html`;
        sendDownloadMessageWithRetry({
            action: "download_html", rawContent: rawHtmlContent,
            dayLabel, agentName: currentAgentName, filename,
            totalDays: endDay || 9999,
            timestamp: new Date().toLocaleString('vi-VN')
        });
        return filename;
    }
    function updateIndex() {
        sendDownloadMessageWithRetry({
            action: "download_index", agentName: currentAgentName,
            folderName, days: dayIndex, filename: `${folderName}/index.html`,
            timestamp: new Date().toLocaleString('vi-VN')
        });
    }
    function saveSession() {
        sendDownloadMessageWithRetry({
            action: "download_session",
            data: JSON.stringify({
                agentName: currentAgentName, folderName, prefix: prefixStr,
                lastDay: currentDay, totalSaved: dayIndex.length,
                savedAt: new Date().toISOString(), days: dayIndex,
                topicMemory: topicMemory,
                platform: currentPlatform,
                // KHÔNG nhúng roadmapData vào session.json — roadmap lớn (~MB)
                // làm sendMessage drop im lặng → session.json không bao giờ tải được.
                // Roadmap luôn nằm sẵn trong storage (roadmap_active / roadmap_{profile}).
                historySummaries: historySummaries,
                promptMode: promptMode,
                isAdvanced: isAdvanced,
                topicPromptStr: topicPromptStr,
                targetCount: targetCount,
                details: detailConfigs,
                autoFollowUp: autoFollowUp,
                maxFollowUp: maxFollowUp
            }, null, 2),
            filename: `${folderName}/session.json`
        });
    }
    function finishLoop(msg) {
        isRunning = false;
        teardownKeepAlive();
        appLog("FINISHED: " + msg);
        if (dayIndex.length > 0) { updateIndex(); saveSession(); clearAutoSave(); }
        clearRunningState();
        safeSendMessage({ action: "loop_finished", text: msg });
    }

    function handleResumeSessionRequest(request) {
        if (request.tabId) currentTabId = request.tabId;
        if (!isRunning) {
            const s = request.session;
            isRunning = true;
            currentAgentName = s.agentName || "Copilot";
            folderName = s.folderName || makeFolderName(currentAgentName);
            prefixStr = s.prefix || "Day ";
            currentDay = request.currentDay ? parseInt(request.currentDay, 10) : (s.lastDay || 0) + 1;

            let rawDays = s.days || [];
            dayIndex = rawDays.filter(d => {
                const match = String(d.day).match(/\d+/);
                return match ? parseInt(match[0], 10) < currentDay : true;
            });
            endDay = request.endDay || null;
            promptMode = request.promptMode || s.promptMode || 'basic';
            isAdvanced = request.isAdvanced || false;
            topicPromptStr = request.topicPrompt || "";
            targetCount = request.targetCount || 4;
            detailConfigs = request.details || [];
            autoFollowUp = request.autoFollowUp !== undefined ? request.autoFollowUp : (s.autoFollowUp !== undefined ? s.autoFollowUp : true);
            maxFollowUp = request.maxFollowUp || s.maxFollowUp || 3;
            topicMemory = s.topicMemory || {};
            currentPlatform = request.platform || s.platform || "copilot";
            historySummaries = (s.historySummaries || []).filter(h => parseInt(h.day, 10) < currentDay);

            sendStatus(`Resume: ${currentAgentName} — từ ${prefixStr}${currentDay}`);
            safeSendMessage({ action: "update_agent_name", name: currentAgentName });

            // FIX GĐ 44: Đọc roadmapData từ key riêng trong storage thay vì nhận qua IPC
            // roadmapData lớn (3000 bài ~50MB) sẽ làm cầu IPC sendMessage bị drop im lặng
            chrome.storage.local.get(['roadmap_active'], (res) => {
                roadmapData = res.roadmap_active || null;
                if (!endDay && roadmapData) {
                    endDay = calcAutoEndDay(roadmapData, promptMode);
                    if (endDay) appLog(`Tự động thiết lập Ngày kết thúc (endDay) = ${endDay} từ Roadmap.`);
                }
                saveRunningState(currentDay);
                setupKeepAlive();
                const isFromReload = request.isFromReload || false;
                runNextDay(isFromReload);
            });
        }
    }

    // ── Message Listener ─────────────────────────────────────────
    chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
        if (request.action === "start_loop") {
            if (request.tabId) currentTabId = request.tabId;
            if (!isRunning) {
                isRunning = true;
                prefixStr = request.prefix || "Day ";
                currentDay = request.currentDay || 1;
                endDay = request.endDay || null;
                promptMode = request.promptMode || 'basic';
                isAdvanced = request.isAdvanced || false;
                topicPromptStr = request.topicPrompt || "";
                targetCount = request.targetCount || 4;
                detailConfigs = request.details || [];
                autoFollowUp = request.autoFollowUp !== undefined ? request.autoFollowUp : true;
                maxFollowUp = request.maxFollowUp || 3;
                topicMemory = {};
                dayIndex = [];
                currentPlatform = request.platform || "copilot";
                historySummaries = [];
                currentAgentName = request.agentName?.trim() || detectAgentName();
                safeSendMessage({ action: "update_agent_name", name: currentAgentName });
                folderName = makeFolderName(currentAgentName);
                sendStatus(`Bắt đầu từ ${prefixStr}${currentDay} | ${currentAgentName}`);

                // FIX GĐ 44: Đọc roadmapData từ key riêng trong storage
                chrome.storage.local.get(['roadmap_active'], (res) => {
                    roadmapData = res.roadmap_active || null;
                    if (!endDay && roadmapData) {
                        endDay = calcAutoEndDay(roadmapData, promptMode);
                        if (endDay) appLog(`Tự động thiết lập Ngày kết thúc (endDay) = ${endDay} từ Roadmap.`);
                    }
                    saveRunningState(currentDay);
                    setupKeepAlive();
                    runNextDay();
                });
            }
            sendResponse({ status: "started" });
        }
        else if (request.action === "resume_session") {
            handleResumeSessionRequest(request);
            sendResponse({ status: "resumed" });
        }
        else if (request.action === "stop_loop") {
            isRunning = false;
            teardownKeepAlive();
            if (dayIndex.length > 0) { updateIndex(); saveSession(); clearAutoSave(); }
            clearRunningState();
            sendStatus("Đã dừng.");
            sendResponse({ status: "stopped" });
        }
        else if (request.action === "start_bridge_worker") {
            const plat = resolveBridgePlatform(request.platform || "auto");
            if (!plat) {
                const host = location.hostname || location.href;
                sendResponse({
                    ok: false,
                    running: false,
                    platform: null,
                    error: `Trang hiện tại (${host}) không phải Web AI được hỗ trợ (Gemini/Grok/ChatGPT/Copilot/Claude/Perplexity/DeepSeek). Hãy chuyển sang tab gemini.google.com hoặc grok.com rồi bật lại!`
                });
                return true;
            }
            startAskCplBridgeWorker({
                port: request.port || 5688,
                token: request.token || "",
                platform: request.platform || "auto"
            });
            sendResponse({ ok: true, running: true, platform: plat });
            return true;
        }
        else if (request.action === "stop_bridge_worker") {
            stopAskCplBridgeWorker();
            sendResponse({ ok: true, running: false });
            return true;
        }
        else if (request.action === "get_bridge_status") {
            sendResponse({
                ok: true,
                running: bridgeRunning,
                platform: resolveBridgePlatform(bridgeForcedPlatform),
                port: bridgePort,
                workerId: bridgeWorkerId,
                via: bridgeLastVia,
                pollCount: bridgePollCount,
                lastHttpStatus: bridgeLastHttpStatus,
                lastError: bridgeLastError,
                lastOkAt: bridgeLastOkAt,
                currentJob: bridgeCurrentJob ? { job_id: bridgeCurrentJob.job_id, day: bridgeCurrentJob.day } : null
            });
            return true;
        }
        else if (request.action === "extract_current_page") {
            const platform = request.platform || "copilot";
            let blocks = [];

            // ── Helper: làm sạch clone node trước khi lấy HTML ──
            function cloneClean(el) {
                const clone = el.cloneNode(true);
                // Xóa các tag không cần thiết: button, script, style, svg, form
                clone.querySelectorAll('button, script, style, svg, form, [aria-hidden="true"], [data-askcpl-nav]').forEach(n => n.remove());
                return clone.innerHTML;
            }

            if (platform === 'gemini') {
                // Gemini: user-query-text = câu hỏi, message-content = câu trả lời
                const turns = document.querySelectorAll('user-query, model-response');
                if (turns.length > 0) {
                    turns.forEach(turn => {
                        const isUser = turn.tagName.toLowerCase() === 'user-query';
                        const textEl = turn.querySelector('user-query-text, .query-text, p') || turn;
                        const contentEl = turn.querySelector('message-content, .response-content') || turn;
                        if (isUser) {
                            blocks.push(`<div class="qa-user"><strong>🧑 Câu hỏi:</strong><br>${cloneClean(textEl)}</div>`);
                        } else {
                            blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời:</strong><br>${cloneClean(contentEl)}</div>`);
                        }
                    });
                } else {
                    // Fallback: chỉ lấy message-content (câu trả lời AI)
                    const msgs = document.querySelectorAll('message-content');
                    msgs.forEach(el => blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời:</strong><br>${cloneClean(el)}</div>`));
                }
            } else if (platform === 'chatgpt') {
                // ChatGPT: article[data-testid="conversation-turn-*"]
                const turns = document.querySelectorAll('article[data-testid^="conversation-turn"]');
                if (turns.length > 0) {
                    turns.forEach(turn => {
                        const isUser = !!turn.querySelector('[data-message-author-role="user"]');
                        const contentEl = turn.querySelector('.whitespace-pre-wrap, div.markdown, [data-message-author-role]') || turn;
                        if (isUser) {
                            blocks.push(`<div class="qa-user"><strong>🧑 Câu hỏi:</strong><br>${cloneClean(contentEl)}</div>`);
                        } else {
                            blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời:</strong><br>${cloneClean(contentEl)}</div>`);
                        }
                    });
                } else {
                    // Fallback: chỉ lấy markdown blocks
                    const msgs = document.querySelectorAll('div.markdown');
                    msgs.forEach(el => blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời:</strong><br>${cloneClean(el)}</div>`));
                }
            } else if (platform === 'grok') {
                const msgs = document.querySelectorAll('div[data-testid="grok-response"], .response-content-markdown, .prose');
                msgs.forEach(el => blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời (Grok):</strong><br>${cloneClean(el)}</div>`));
            } else if (platform === 'claude') {
                const msgs = document.querySelectorAll('div[data-testid="claude-message"], .font-claude-message');
                msgs.forEach(el => blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời (Claude):</strong><br>${cloneClean(el)}</div>`));
            } else if (platform === 'perplexity') {
                const msgs = document.querySelectorAll('.prose, div[contentid]');
                msgs.forEach(el => blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời (Perplexity):</strong><br>${cloneClean(el)}</div>`));
            } else if (platform === 'deepseek') {
                const msgs = document.querySelectorAll('.ds-markdown--block, .ds-markdown');
                msgs.forEach(el => blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời (DeepSeek):</strong><br>${cloneClean(el)}</div>`));
            } else {
                // Copilot (M365 / Bing): cib-chat-turn
                // Thử selector cib-chat-turn (web component)
                const turns = document.querySelectorAll('cib-chat-turn, .chat-turn, [class*="chat-turn"]');
                if (turns.length > 0) {
                    turns.forEach(turn => {
                        // User message
                        const userEl = turn.querySelector('.user-turn-content, [class*="user-message"], cib-message[role="user"], .user-message');
                        // Bot message  
                        const botEl = turn.querySelector('cib-message-group[source="bot"] cib-message, .response-message, [class*="bot-response"], .ac-container');
                        if (userEl) blocks.push(`<div class="qa-user"><strong>🧑 Câu hỏi:</strong><br>${cloneClean(userEl)}</div>`);
                        if (botEl) blocks.push(`<div class="qa-bot"><strong>🤖 Trả lời:</strong><br>${cloneClean(botEl)}</div>`);
                    });
                }
                // Nếu không tìm được cib-chat-turn, thử lấy content từ shadow DOM hoặc fallback selectors
                if (blocks.length === 0) {
                    const selectors = [
                        '[data-testid*="message"]',
                        '[class*="message-body"]',
                        '[class*="chat-message"]',
                        '.content-card',
                        '[class*="response-message"]'
                    ];
                    for (const sel of selectors) {
                        const found = document.querySelectorAll(sel);
                        if (found.length > 0) {
                            found.forEach(el => {
                                if (el.innerText && el.innerText.trim().length > 10) {
                                    blocks.push(`<div class="qa-block">${cloneClean(el)}</div>`);
                                }
                            });
                            break;
                        }
                    }
                }
            }

            // Nếu vẫn không lấy được gì → fallback lấy text visible từ main
            if (blocks.length === 0) {
                appLog('⚠️ [Extract] Không tìm được message blocks, fallback main text');
                const mainEl = document.querySelector('[role="main"]') || document.querySelector('main') || document.body;
                // Chỉ lấy các đoạn có text thực sự, bỏ nav/header/footer/button
                const textNodes = mainEl.querySelectorAll('p, h1, h2, h3, h4, li, pre, code, table, blockquote');
                textNodes.forEach(el => {
                    if (el.innerText && el.innerText.trim().length > 5) {
                        blocks.push(`<p>${el.innerHTML}</p>`);
                    }
                });
            }

            // Build CSS cho Q&A style
            const qaCss = `
<style>
.qa-user { background:#e8f0fe; border-left:4px solid #0078d4; padding:12px 16px; margin:16px 0; border-radius:0 8px 8px 0; }
.qa-bot  { background:#f9f9f9; border-left:4px solid #107c10; padding:12px 16px; margin:16px 0; border-radius:0 8px 8px 0; }
.qa-block{ background:#fff; border:1px solid #ddd; padding:12px; margin:12px 0; border-radius:6px; }
</style>`;

            const html = qaCss + blocks.join('\n<hr style="border:none;border-top:1px dashed #ccc;margin:8px 0;">\n');
            const timestamp = new Date().toLocaleString('vi-VN');
            const filename = request.filename || "extracted_page.html";

            safeSendMessage({
                action: "download_single_html",
                rawContent: capHtml(html),
                dayLabel: document.title.slice(0, 60) || "Trích xuất",
                agentName: document.title.slice(0, 30),
                filename: filename,
                timestamp: timestamp
            });

            sendStatus(`Đã trích xuất ${blocks.length} block. Trình duyệt đang tải xuống file...`);
            sendResponse({ status: "extracted", blockCount: blocks.length });
            return false;
        }

        return false;
    });

    // ── DOM: Tìm ô nhập ───────────────────────────────────────────
    let _cachedInput = null;
    let _inputFingerprint = null;
    function saveInputFingerprint(el) {
        try {
            const fp = { tagName: el.tagName };
            const attrs = ['role', 'contenteditable', 'aria-label', 'data-automation-id', 'data-testid'];
            let ownSel = el.tagName.toLowerCase();
            for (const attr of attrs) {
                const v = el.getAttribute(attr);
                if (v) ownSel += `[${attr}="${v}"]`;
            }
            fp.ownSelector = ownSel;
            if (el.parentElement) {
                let parentSel = el.parentElement.tagName.toLowerCase();
                const pid = el.parentElement.id;
                if (pid) parentSel += `#${pid}`;
                else {
                    const pcls = el.parentElement.className?.split?.(' ')?.[0];
                    if (pcls && pcls.length > 2) parentSel += `.${pcls}`;
                }
                fp.parentSelector = parentSel;
            }
            _inputFingerprint = fp;
            chrome.storage.local.set({ inputFingerprint: fp });
        } catch (e) { }
    }
    function findByFingerprint() {
        if (!_inputFingerprint) return null;
        try {
            const el = document.querySelector(_inputFingerprint.ownSelector);
            if (isElementUsable(el)) return el;
            if (_inputFingerprint.parentSelector) {
                const el2 = document.querySelector(`${_inputFingerprint.parentSelector} > ${_inputFingerprint.ownSelector}`);
                if (isElementUsable(el2)) return el2;
            }
        } catch (e) { }
        return null;
    }
    function findLexicalInput() {
        const lexNode = document.querySelector('[data-lexical-text]');
        if (!lexNode) return null;
        let el = lexNode.closest('[contenteditable="true"]');
        if (isElementUsable(el)) return el;
        return null;
    }
    function findChatInput() {
        if (_cachedInput?.isConnected && isElementUsable(_cachedInput)) return _cachedInput;
        _cachedInput = null;

        if (currentPlatform === 'gemini') {
            const parent = document.querySelector('rich-textarea');
            if (parent) {
                const editor = parent.querySelector('div[contenteditable="true"]') || parent.querySelector('.ql-editor') || parent;
                if (isElementUsable(editor)) { _cachedInput = editor; return editor; }
            }
            const el = document.querySelector('div.ql-editor[contenteditable="true"], textarea[aria-label*="Nhập"], textarea[aria-label*="Enter"]');
            if (isElementUsable(el)) { _cachedInput = el; return el; }
        }
        if (currentPlatform === 'chatgpt') {
            const el = document.querySelector('#prompt-textarea');
            if (isElementUsable(el)) { _cachedInput = el; return el; }
        }
        if (currentPlatform === 'grok') {
            const grokInputs = [
                'div[data-testid="grok-input"]', 'textarea[data-testid="grok-input"]',
                'div[contenteditable="true"][role="textbox"]', '.ProseMirror[contenteditable="true"]',
                'textarea[aria-label*="Ask" i]', 'textarea[placeholder*="Ask" i]', 'textarea'
            ];
            for (const sel of grokInputs) {
                const el = document.querySelector(sel);
                if (isElementUsable(el)) { _cachedInput = el; return el; }
            }
        }
        if (currentPlatform === 'claude') {
            const el = document.querySelector('div.ProseMirror[contenteditable="true"], div[contenteditable="true"]');
            if (isElementUsable(el)) { _cachedInput = el; return el; }
        }
        if (currentPlatform === 'perplexity') {
            const el = document.querySelector('textarea[data-testid="ask-input"], textarea');
            if (isElementUsable(el)) { _cachedInput = el; return el; }
        }
        if (currentPlatform === 'deepseek') {
            const el = document.querySelector('textarea#chat-input, textarea[placeholder*="DeepSeek" i], div#chat-input[contenteditable="true"], textarea#dummy-input, textarea');
            if (isElementUsable(el)) { _cachedInput = el; return el; }
        }

        let el = findByFingerprint();
        if (el) { _cachedInput = el; return el; }
        el = findLexicalInput();
        if (el) { _cachedInput = el; return el; }
        const candidates = ['div[role="textbox"][contenteditable="true"]', '[data-automation-id*="chat-input"]', '[data-testid*="chat-input"]', 'div[contenteditable="true"][aria-label*="chat" i]', 'div[contenteditable="true"][aria-label*="message" i]', 'div[contenteditable="true"][aria-label*="ask" i]', 'div[contenteditable="true"][aria-placeholder]', 'textarea[aria-label*="chat" i]', 'textarea[aria-label*="message" i]', 'textarea[placeholder*="Message"]', 'textarea[placeholder*="Nhập"]'];
        for (const sel of candidates) {
            el = document.querySelector(sel);
            if (isElementUsable(el)) { _cachedInput = el; return el; }
        }
        const allCE = document.querySelectorAll('div[contenteditable="true"]');
        for (const ce of allCE) {
            if (ce.scrollHeight > 500 || ce.children.length > 20) continue;
            if (isElementUsable(ce)) { _cachedInput = ce; return ce; }
        }
        const ae = document.activeElement;
        if (ae && (ae.tagName === 'TEXTAREA' || ae.isContentEditable)) { _cachedInput = ae; return ae; }
        return null;
    }
    chrome.storage.local.get(['inputFingerprint'], (r) => {
        if (r.inputFingerprint) _inputFingerprint = r.inputFingerprint;
    });

    let _cachedSendBtn = null;
    function isNonSendTrapButton(el) {
        if (!el) return true;
        if (el.closest && el.closest('nav, aside, mat-sidenav, header, [role="navigation"], [role="dialog"], mat-dialog-container')) {
            return true;
        }
        const meta = [
            el.getAttribute('aria-label') || '',
            el.getAttribute('mattooltip') || '',
            el.getAttribute('title') || '',
            el.getAttribute('data-test-id') || '',
            el.getAttribute('data-testid') || '',
            typeof el.className === 'string' ? el.className : '',
            (el.innerText || el.textContent || '').trim().slice(0, 40)
        ].join(' ').toLowerCase();
        return /(feedback|phản hồi|ý kiến|report|báo cáo|help|trợ giúp|mic|microphone|thoại|voice|speech|upload|attach|đính kèm|deepthink|suy nghĩ sâu|search|tìm kiếm|stop|dừng|cancel|hủy|menu|settings|cài đặt|new-chat|new chat|trò chuyện mới)/i.test(meta);
    }

    function findSendButton() {
        if (_cachedSendBtn?.isConnected && !isNonSendTrapButton(_cachedSendBtn) && isElementUsable(_cachedSendBtn)) return _cachedSendBtn;
        _cachedSendBtn = null;

        if (currentPlatform === 'gemini') {
            // Chốt khóa cứng: nếu button.send-button đã có trong DOM nhưng đang aria-disabled="true", KHÔNG rơi xuống selector phụ!
            const primaryGem = document.querySelector('button.send-button, button[aria-label="Send message" i], button[aria-label="Gửi tin nhắn" i]');
            if (primaryGem && primaryGem.isConnected && !isNonSendTrapButton(primaryGem)) {
                if (isElementUsable(primaryGem)) { _cachedSendBtn = primaryGem; return primaryGem; }
                return null;
            }
            const gemSels = [
                'button[aria-label*="Send message" i]',
                'button[aria-label*="Gửi tin nhắn" i]'
            ];
            for (const sel of gemSels) {
                const btn = document.querySelector(sel);
                if (!isNonSendTrapButton(btn) && isElementUsable(btn)) { _cachedSendBtn = btn; return btn; }
            }
            return null;
        }
        if (currentPlatform === 'chatgpt') {
            const btn = document.querySelector('button[data-testid="send-button"]');
            if (!isNonSendTrapButton(btn) && isElementUsable(btn)) { _cachedSendBtn = btn; return btn; }
            return null;
        }
        if (currentPlatform === 'grok') {
            const pGrok = document.querySelector('button[data-testid="submit-button"]');
            if (pGrok && pGrok.isConnected && !isNonSendTrapButton(pGrok)) {
                if (isElementUsable(pGrok)) { _cachedSendBtn = pGrok; return pGrok; }
                return null;
            }
            const btn = document.querySelector('button[type="submit"], button[aria-label*="Submit" i], button[aria-label="Send" i], button[aria-label="Gửi" i]');
            if (!isNonSendTrapButton(btn) && isElementUsable(btn)) { _cachedSendBtn = btn; return btn; }
        }
        if (currentPlatform === 'deepseek') {
            const dsInput = document.querySelector('textarea#chat-input, div#chat-input, textarea');
            const dsBox = dsInput && (dsInput.closest('.dd442025, .ec4f5d61, form') || (dsInput.parentElement && dsInput.parentElement.parentElement && dsInput.parentElement.parentElement.parentElement));
            if (dsBox) {
                const roleBtns = Array.from(dsBox.querySelectorAll('.ds-icon-button[role="button"], div[role="button"], button')).filter(
                    (b) => b && b.isConnected && !isNonSendTrapButton(b) && !b.classList.contains('ds-icon-button--disabled')
                );
                if (roleBtns.length > 0) {
                    const cand = roleBtns[roleBtns.length - 1];
                    if (isElementUsable(cand)) { _cachedSendBtn = cand; return cand; }
                    return null;
                }
            }
        }

        const candidates = [
            'button[data-automation-id*="send" i]',
            'button[data-testid*="send" i]',
            'button[aria-label="Send message" i]',
            'button[aria-label="Gửi tin nhắn" i]',
            'button[aria-label="Send" i]',
            'button[aria-label="Submit" i]',
            'button[aria-label="Gửi" i]'
        ];
        for (const sel of candidates) {
            const el = document.querySelector(sel);
            if (!isNonSendTrapButton(el) && isElementUsable(el)) { _cachedSendBtn = el; return el; }
        }
        return null;
    }

    function getInputTextLength(el) {
        if (!el) return 0;
        if (el.tagName === 'TEXTAREA' || el.tagName === 'INPUT') {
            return String(el.value || '').trim().length;
        }
        return String(el.innerText || el.textContent || '').trim().length;
    }

    function _injectQuillParagraphs(el, text) {
        const lines = String(text || '').split(/\r?\n/);
        const frag = document.createDocumentFragment();
        for (const line of lines) {
            const p = document.createElement('p');
            if (line.length === 0) {
                p.appendChild(document.createElement('br'));
            } else {
                p.textContent = line;
            }
            frag.appendChild(p);
        }
        // Dùng replaceChildren() thay cho el.innerHTML = '' để tương thích 100% CSP TrustedHTML của Google Gemini!
        el.replaceChildren(frag);
        if (el.classList) el.classList.remove('ql-blank');
    }

    function fillInput(el, value) {
        const strVal = String(value || '');
        try { el.focus(); } catch (e) { }
        if (el.tagName === 'TEXTAREA' || el.tagName === 'INPUT') {
            const proto = Object.getPrototypeOf(el);
            const setter = Object.getOwnPropertyDescriptor(proto, 'value')?.set;
            if (setter) setter.call(el, strVal); else el.value = strVal;
            el.dispatchEvent(new Event('input', { bubbles: true, composed: true }));
            el.dispatchEvent(new Event('change', { bubbles: true, composed: true }));
            return;
        }

        const isQuill = (el.classList && el.classList.contains('ql-editor')) || !!el.closest('rich-textarea');
        let inserted = false;

        // 1. Khi tab đang focus, ưu tiên execCommand('insertText') (giữ nguyên undo/framework state)
        if (document.hasFocus()) {
            try {
                const range = document.createRange();
                range.selectNodeContents(el);
                const sel = window.getSelection();
                if (sel) {
                    sel.removeAllRanges();
                    sel.addRange(range);
                }
                const ok = document.execCommand('insertText', false, strVal);
                if (ok && getInputTextLength(el) >= Math.min(strVal.trim().length, 16)) {
                    inserted = true;
                }
            } catch (e) { }
        }

        // 2. Khi tab KHÔNG focus (tab không được chọn / cửa sổ khác đè lên Chrome):
        //    Ưu tiên ClipboardEvent('paste') với DataTransfer trước để Quill/ProseMirror cập nhật model nội bộ, rồi mới fallback DOM <p>
        if (!inserted) {
            try {
                const dt = new DataTransfer();
                dt.setData('text/plain', strVal);
                el.dispatchEvent(new ClipboardEvent('paste', {
                    clipboardData: dt,
                    bubbles: true,
                    cancelable: true,
                    composed: true
                }));
                if (getInputTextLength(el) >= Math.min(strVal.trim().length, 16)) {
                    inserted = true;
                }
            } catch (e) { }
        }

        if (!inserted) {
            try {
                if (isQuill) {
                    _injectQuillParagraphs(el, strVal);
                } else {
                    el.textContent = strVal;
                }
            } catch (e) {
                el.textContent = strVal;
            }
        }

        // 3. Bắn đầy đủ chuỗi sự kiện (mang toàn bộ strVal, không cắt 128 ký tự) để Angular/React/Quill bật nút Gửi
        try {
            el.dispatchEvent(new InputEvent('beforeinput', { bubbles: true, composed: true, inputType: 'insertText', data: strVal }));
        } catch (e) { }
        try {
            el.dispatchEvent(new InputEvent('input', { bubbles: true, composed: true, inputType: 'insertText', data: strVal }));
        } catch (e) { }
        el.dispatchEvent(new Event('input', { bubbles: true, composed: true }));
        el.dispatchEvent(new Event('change', { bubbles: true, composed: true }));
        el.dispatchEvent(new KeyboardEvent('keyup', { key: ' ', code: 'Space', bubbles: true, composed: true }));

        // Nếu là Gemini, fire event thêm ở tag cha rich-textarea để Angular ControlValueAccessor nhận diện
        const richText = el.closest('rich-textarea');
        if (richText) {
            richText.dispatchEvent(new Event('input', { bubbles: true, composed: true }));
            richText.dispatchEvent(new Event('change', { bubbles: true, composed: true }));
        }
    }

    function snapshotBeforeSend() {
        const mainEl = document.querySelector('[role="main"]') || document.querySelector('main');
        const container = mainEl || document.body;
        const allEls = container.querySelectorAll('*');
        for (const el of allEls) { el.dataset.askcplSnapshot = "1"; }
        return { elementCount: allEls.length, chatLength: container.innerText?.length || 0, timestamp: Date.now() };
    }

    const MAX_HTML_BYTES = 2 * 1024 * 1024;
    const MAX_BLOCKS = 500;
    function sanitizeExtractedHtml(rawHtml) {
        if (!rawHtml) return '';
        let cleaned = String(rawHtml)
            .replace(/<(script|iframe|object|embed|applet|base)\b[^>]*>[\s\S]*?<\/\1>/gi, '')
            .replace(/<(script|iframe|object|embed|applet|base)\b[^>]*\/?>/gi, '')
            .replace(/\s+on[a-z]+\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)/gi, '')
            .replace(/(href|src|action)\s*=\s*(['"])\s*javascript:[^'"]*\2/gi, '$1=$2#$2');
        return cleaned;
    }
    function capHtml(html) {
        const safe = sanitizeExtractedHtml(html);
        if (safe.length <= MAX_HTML_BYTES) return safe;
        return safe.slice(0, MAX_HTML_BYTES) + '\n<!-- [TRUNCATED] -->';
    }

    function extractDeltaContent(snapshot) {
        if (currentPlatform === 'gemini') {
            const msgs = document.querySelectorAll('message-content');
            if (msgs.length > 0) return capHtml(msgs[msgs.length - 1].innerHTML);
            return "";
        }
        if (currentPlatform === 'chatgpt') {
            const msgs = document.querySelectorAll('div.markdown');
            if (msgs.length > 0) return capHtml(msgs[msgs.length - 1].innerHTML);
            return "";
        }
        if (currentPlatform === 'grok') {
            const grokSels = ['div[data-testid="grok-response"]', '.response-content-markdown', '.message-bubble .prose', '.prose'];
            for (const s of grokSels) {
                const msgs = document.querySelectorAll(s);
                if (msgs.length > 0) return capHtml(msgs[msgs.length - 1].innerHTML);
            }
        }
        if (currentPlatform === 'claude') {
            const msgs = document.querySelectorAll('div[data-testid="claude-message"], .font-claude-message');
            if (msgs.length > 0) return capHtml(msgs[msgs.length - 1].innerHTML);
        }
        if (currentPlatform === 'perplexity') {
            const msgs = document.querySelectorAll('.prose, div[contentid]');
            if (msgs.length > 0) return capHtml(msgs[msgs.length - 1].innerHTML);
        }
        if (currentPlatform === 'deepseek') {
            const msgs = Array.from(document.querySelectorAll('.ds-markdown--block, .ds-markdown')).filter(
                (el) => !el.closest('.ds-think-content, [class*="think-content"], details[class*="think"]')
            );
            if (msgs.length > 0) return capHtml(msgs[msgs.length - 1].innerHTML);
        }

        const mainEl = document.querySelector('[role="main"]') || document.querySelector('main');
        const container = mainEl || document.body;
        const allEls = Array.from(container.querySelectorAll('*'));
        const newEls = allEls.filter(el => el.dataset.askcplSnapshot !== "1");
        if (newEls.length > 0) {
            const newElsSet = new Set(newEls);
            const topLevelBlocks = newEls.filter(el => {
                let p = el.parentElement;
                while (p && p !== container && p !== document.body) {
                    if (newElsSet.has(p)) return false;
                    p = p.parentElement;
                }
                return true;
            });
            const validBlocks = topLevelBlocks.filter(el => {
                const tag = el.tagName.toLowerCase();
                if (['script', 'style', 'svg', 'path', 'button', 'iframe', 'nav'].includes(tag)) return false;
                if (!el.innerText || el.innerText.trim() === '') {
                    if (!el.querySelector('img')) return false;
                }
                return true;
            });
            if (validBlocks.length > 0) {
                const limited = validBlocks.slice(0, MAX_BLOCKS);
                const html = limited.map(el => el.outerHTML).join('\n');
                if (html.trim().length > 50) return capHtml(html);
            }
        }
        const mdBlocks = document.querySelectorAll('.markdown-body, .ac-textBlock, .body-content, [data-message-author="Copilot"], .step-content');
        if (mdBlocks.length > 0) {
            const limited = Array.from(mdBlocks).slice(0, MAX_BLOCKS);
            const html = limited.map(el => el.outerHTML).join('\n');
            if (html.trim().length > 100) return capHtml(html);
        }
        const bodyText = document.body?.innerText || "";
        if (bodyText.length > 200) return `<pre>${escapeHtml(bodyText.slice(-3000))}</pre>`;
        return "";
    }

    // F5: Kiểm tra nội dung có phải là error message của trang không
    function isErrorContent(html) {
        if (!html) return false;
        const textRaw = html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();

        // 1. Nếu nội dung rất dài (> 400 ký tự) thì chắc chắn không phải thông báo lỗi đứt mạng.
        if (textRaw.length > 400) return false;

        const text = textRaw.toLowerCase().slice(0, 1000);
        const errorKeywords = [
            'something went wrong', 'try again', 'please try again',
            'connection error', 'network error', 'lỗi kết nối', 'thử lại',
            'request failed', 'service unavailable', '503', '502', '429',
            'too many requests', 'rate limit', 'hết lượt',
            'error occurred', 'đã xảy ra lỗi', 'cannot connect'
        ];

        // 2. Kiểm tra từ khóa lỗi (dùng regex boundary cho số để tránh nhầm 1503 -> 503)
        return errorKeywords.some(kw => {
            if (/^\d+$/.test(kw)) {
                return new RegExp(`\\b${kw}\\b`).test(text);
            }
            return text.includes(kw);
        });
    }

    function validateContent(html, agentName) {
        if (!html || html.trim().length < 100) return false;
        const text = html.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
        if (text.length < 100) return false;
        // F5: Từ chối nội dung là error message
        if (isErrorContent(html)) { appLog('⚠️ Phát hiện error content, sẽ retry...'); return false; }
        if (agentName && agentName.length > 3) {
            const escaped = agentName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
            const matches = (text.match(new RegExp(escaped, 'gi')) || []).length;
            // FIX GĐ 46: Dùng tỷ lệ theo ký tự thay vì đếm từ (split by whitespace)
            // để không bị false-reject khi AI trả lời bằng tiếng Nhật/Trung (không có dấu cách)
            const nameCharCount = matches * agentName.length;
            if (nameCharCount > text.length * 0.4) {
                appLog('⚠️ AI spam tên Agent quá nhiều, sẽ retry...');
                return false;
            }
        }
        return true;
    }

    function getNewTextLength() {
        const mainEl = document.querySelector('[role="main"]') || document.querySelector('main') || document.body;
        const newEls = Array.from(mainEl.querySelectorAll('*')).filter(el => el.dataset.askcplSnapshot !== "1");
        if (newEls.length === 0) return mainEl.innerText.length;
        const newElsSet = new Set(newEls);
        let len = 0;
        for (const el of newEls) {
            let isTopLevel = true;
            let p = el.parentElement;
            while (p && p !== mainEl && p !== document.body) {
                if (newElsSet.has(p)) { isTopLevel = false; break; }
                p = p.parentElement;
            }
            if (isTopLevel) len += (el.innerText ? el.innerText.length : 0);
        }
        return len;
    }

    function isElementVisiblyRendered(el, requireBox = false) {
        if (!el || !el.isConnected) return false;
        if (el.disabled || el.hidden || el.getAttribute('aria-disabled') === 'true' || el.getAttribute('aria-hidden') === 'true') {
            return false;
        }
        try {
            let cur = el;
            let depth = 0;
            while (cur && cur.nodeType === 1 && depth < 7) {
                if (cur.hidden || cur.getAttribute('aria-hidden') === 'true') return false;
                const st = window.getComputedStyle(cur);
                if (!st || st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity || '1') <= 0.02) {
                    return false;
                }
                if (st.transform === 'matrix(0, 0, 0, 0, 0, 0)' || st.transform === 'scale(0)') {
                    return false;
                }
                cur = cur.parentElement;
                depth++;
            }
            if (requireBox && typeof el.getBoundingClientRect === 'function') {
                const r = el.getBoundingClientRect();
                if (r.width < 4 || r.height < 4) return false;
            }
            return true;
        } catch (e) {
            return false;
        }
    }

    function isAIGenerating() {
        const btns = document.querySelectorAll('button, [role="button"]');
        for (const b of btns) {
            const testId = (b.getAttribute('data-testid') || '').toLowerCase();
            if ((testId === 'stop-button' || testId.includes('stop-generating') || b.classList.contains('stop')) && isElementVisiblyRendered(b, true)) {
                return true;
            }
            const label = (b.getAttribute('aria-label') || b.getAttribute('title') || b.getAttribute('mattooltip') || '').trim().toLowerCase();
            if (!label) continue;
            const isStopBtn = (
                label.includes('stop generating') ||
                label.includes('stop responding') ||
                label.includes('stop response') ||
                label.includes('stop streaming') ||
                label.includes('stop model') ||
                label.includes('cancel response') ||
                label.includes('dừng tạo') ||
                label.includes('dừng phản hồi') ||
                label.includes('dừng câu trả lời') ||
                label.includes('ngừng tạo') ||
                label.includes('dừng trả lời') ||
                label === 'stop' ||
                label === 'dừng'
            );
            if (isStopBtn && isElementVisiblyRendered(b, true)) {
                return true;
            }
        }
        // Chỉ kiểm tra các thẻ aria-busy="true" tường minh (tránh dính dương tính giả từ .stop-icon ẩn hoặc class *streaming* giữ lại trên DOM Gemini!)
        const busyNodes = document.querySelectorAll(
            'model-thoughts[aria-busy="true"], thinking-process[aria-busy="true"], [data-testid*="thinking" i][aria-busy="true"], ' +
            'model-response[aria-busy="true"], message-content[aria-busy="true"], .result-streaming, .ds-loading, div.typing-indicator'
        );
        for (const node of busyNodes) {
            if (isElementVisiblyRendered(node, false)) {
                return true;
            }
        }
        return false;
    }

    function clickStopGeneratingButton() {
        const btns = document.querySelectorAll('button, [role="button"]');
        for (const b of btns) {
            const label = (b.getAttribute('aria-label') || b.getAttribute('title') || b.getAttribute('mattooltip') || '').trim().toLowerCase();
            if (!label) continue;
            const isStopBtn = (
                label.includes('stop generating') ||
                label.includes('stop responding') ||
                label.includes('stop response') ||
                label.includes('stop streaming') ||
                label.includes('dừng tạo') ||
                label.includes('dừng phản hồi') ||
                label.includes('dừng câu trả lời') ||
                label.includes('ngừng tạo') ||
                label.includes('dừng trả lời') ||
                label === 'stop' ||
                label === 'dừng'
            );
            if (isStopBtn && isElementUsable(b)) {
                try { b.click(); return true; } catch (e) { }
            }
        }
        return false;
    }

    async function checkStable15s() {
        const CHECK = 2000;
        let lastLen = getNewTextLength();
        let stableStart = Date.now();
        let textChangeStart = Date.now(); // Theo dõi lần cuối cùng chữ tăng thêm
        const funcStart = Date.now();

        while (true) {
            await delay(CHECK);
            if (!isRunning) return true;

            // Cập nhật STABLE_MS tùy thuộc vào việc tab có đang bị ẩn hay không
            // (Chrome có thể đóng băng việc render giao diện khi tab bị ẩn)
            const STABLE_MS = document.hidden ? 45000 : 15000;

            const len = getNewTextLength();
            if (Math.abs(len - lastLen) <= 30) {
                // Chữ KHÔNG tăng thêm đáng kể
                const stillGenerating = isAIGenerating();
                if (Date.now() - stableStart >= STABLE_MS) {
                    // Nếu không có dấu hiệu generating từ UI, thì coi là đã xong (stable = true)
                    if (!stillGenerating) return true;
                }

                // Fix kẹt vô tận: Nếu chữ KHÔNG tăng thêm trong 120s VÀ KHÔNG có dấu hiệu AI đang chạy
                // -> Ép buộc trả về false (timeout/lỗi) để kích hoạt cơ chế Retry mở Chat Mới của hệ thống
                // (Nếu AI vẫn đang generating thì cho phép chờ tiếp — tránh false-positive khi Copilot chậm)
                if (!stillGenerating && Date.now() - textChangeStart >= 120000) {
                    appLog(`⚠️ Chữ không thay đổi trong 120s và không có dấu hiệu AI đang chạy. Hủy chờ.`);
                    return false;
                }
            } else {
                // Chữ CÓ tăng thêm
                lastLen = len;
                stableStart = Date.now();
                textChangeStart = Date.now(); // Reset bộ đếm kẹt
            }
        }
    }

    async function waitForResponseComplete(promptLabel) {
        const MIN_WAIT = 15000;
        const MAX_TOTAL = 240000; // Giảm từ 10 phút xuống 4 phút — retry nhanh hơn, tránh "đứng" lâu
        const POLL = 10000;

        sendStatus(`"${promptLabel}" — Chờ AI phản hồi...`);
        const startTime = Date.now();
        await delay(MIN_WAIT);
        if (!isRunning) return false;

        while (Date.now() - startTime < MAX_TOTAL) {
            const stable = await checkStable15s();
            if (stable === true) return true;
            if (stable === false) {
                appLog(`⚠️ Hủy chờ phản hồi do phát hiện kẹt/lỗi.`);
                return false;
            }
            await delay(POLL);
            if (!isRunning) return false;
        }
        return false;
    }

    // ── ADVANCED MEMORY BUILDER ──────────────────────────────────
    function buildMemoryPrompt() {
        if (!isAdvanced || Object.keys(topicMemory).length === 0) return "";
        let lines = ["\n\nNội dung đã học:"];
        for (const [topic, data] of Object.entries(topicMemory)) {
            if (data.count >= targetCount) {
                lines.push(`Chủ đề: ${topic} (Hoàn tất)`);
            } else {
                lines.push(`Chủ đề: ${topic} ${data.count}/${targetCount}`);
                if (data.details && detailConfigs.length > 0) {
                    for (const detail of detailConfigs) {
                        if (data.details[detail.name]) {
                            lines.push(`${detail.name} đã học:`);
                            lines.push(data.details[detail.name]);
                        }
                    }
                }
                lines.push("");
            }
        }
        return lines.join("\n");
    }

    // Helper: Hỏi thêm AI sau bài chính
    async function askSecondaryPrompt(promptText) {
        appLog(`Secondary prompt: "${promptText}"`);
        let inputEl = null;
        for (let attempt = 1; attempt <= 10; attempt++) {
            _cachedInput = null;
            _cachedSendBtn = null;
            inputEl = findChatInput();
            if (inputEl) break;
            await delay(2000);
            if (!isRunning) return null;
        }
        if (!inputEl) {
            appLog(`❌ Không tìm thấy ô nhập cho secondary prompt.`);
            return null;
        }
        const snapshot = snapshotBeforeSend();
        try { fillInput(inputEl, promptText); } catch (e) { }

        await delay(1500);
        _cachedSendBtn = null;
        const sendBtn = findSendButton();
        if (sendBtn) {
            sendBtn.click();
        } else {
            const opts = { key: 'Enter', code: 'Enter', keyCode: 13, bubbles: true, cancelable: true, composed: true };
            inputEl.dispatchEvent(new KeyboardEvent('keydown', opts));
            await delay(100);
            inputEl.dispatchEvent(new KeyboardEvent('keyup', opts));
        }
        const waitResult = await waitForResponseComplete("Secondary prompt");
        if (!isRunning) return null;
        if (waitResult === false) return "__ASKCPL_TIMEOUT__";
        return extractDeltaContent(snapshot);
    }

    // ── HIERARCHICAL PROMPT INJECTOR ────────────────────────────────
    function buildPromptWithMemory(day) {
        if (promptMode === 'basic') return `${prefixStr}${day}`;
        if (promptMode === 'advanced') return `${prefixStr}${day}` + buildMemoryPrompt();

        if (promptMode === 'file_md' && roadmapData) {
            const found = roadmapData.find(d => d.day === day);
            if (found && found.prompt) {
                return found.prompt;
            }
            return `${prefixStr}${day}`; // Fallback
        }

        if (promptMode === 'table_md' && roadmapData) {
            let currentChapter = null;
            let dayData = null;
            for (const chapter of roadmapData) {
                const found = chapter.days.find(d => d.day === day);
                if (found) {
                    currentChapter = chapter;
                    dayData = found;
                    break;
                }
            }

            if (!dayData) return `${prefixStr}${day}` + buildMemoryPrompt();

            let prompt = "";
            const isFirstDayOfChapter = (currentChapter.days[0].day === day);

            if (isFirstDayOfChapter) {
                prompt += `[BỐI CẢNH]\nChúng ta đang bắt đầu học chủ đề mới: ${currentChapter.main_topic}.\n`;
                prompt += `Tuyệt đối không nhắc lại hay bám vào các chi tiết của các chủ đề cũ (nếu có).\n\n`;
            } else {
                prompt += `[BỐI CẢNH]\nChúng ta đang học chủ đề: ${currentChapter.main_topic}.\n`;
                prompt += `Tóm tắt siêu ngắn các bài đã học trong chủ đề này để bạn nắm mạch học:\n`;
                for (const d of currentChapter.days) {
                    if (d.day < day) {
                        const summary = historySummaries.find(s => s.day === d.day);
                        if (summary) prompt += `- Ngày ${d.day} (${d.title}): ${summary.text}\n`;
                    }
                }
                prompt += `\n`;
            }

            prompt += `[BÀI HỌC HÔM NAY]\nHôm nay là Ngày ${day}: ${dayData.title}\n`;
            prompt += `Yêu cầu chi tiết: ${dayData.detail}\n`;
            prompt += buildMemoryPrompt();

            return prompt;
        }

        return `${prefixStr}${day}`;
    }

    // ── Vòng lặp chính ───────────────────────────────────────────
    const MAX_RETRIES = 5; // Giới hạn số lần thử lại 1 ngày — tránh retry vô hạn (dừng/đứng)
    async function runNextDay(isAutoResumed = false) {
        let retry = 0;
        while (isRunning) {
            const result = await _runNextDayAttempt(retry, isAutoResumed);
            if (result === 'ok' || result === 'stop') return;

            retry++;
            if (retry >= MAX_RETRIES) {
                appLog(`❌ Đã thử ${MAX_RETRIES} lần không thành công cho ${prefixStr}${currentDay}. Bỏ qua ngày này.`);
                if (dayIndex.length > 0) { updateIndex(); saveSession(); }
                currentDay++;
                saveRunningState(currentDay);
                sendStatus(`Bỏ qua ${prefixStr}${currentDay - 1} sau ${MAX_RETRIES} lần thất bại. Chuyển sang ${prefixStr}${currentDay}...`);
                retry = 0;
                isAutoResumed = false;
                await delay(15000);
                continue;
            }

            sendStatus(`Lỗi tải. Thử lại ${prefixStr}${currentDay} trong Chat Mới sau 15s (lần ${retry + 1})...`);
            await delay(15000);
        }
    }

    async function _runNextDayAttempt(retryCount, isAutoResumed = false) {
        if (!isRunning) return 'stop';

        // Gắn thêm Memory vào Prompt nếu bật Advanced hoặc có Roadmap
        const promptText = buildPromptWithMemory(currentDay);

        // needNewChat: cần mở chat mới nếu đã có data hoặc đang retry,
        // TRUẮN NHẮN khi là lần đầu sau resume/reload (isAutoResumed=true, retryCount=0)
        const needNewChat = (dayIndex.length > 0 || retryCount > 0) && !(isAutoResumed && retryCount === 0);
        if (needNewChat) {
            sendStatus(`Mở chat mới...`);
            let okNewChat = clickNewChat();
            if (!okNewChat) {
                appLog('⚠️ Không tìm thấy nút New Chat. Thử lại sau 10s...');
                await delay(10000);
                okNewChat = clickNewChat();
                if (!okNewChat) {
                    appLog('❌ Không tìm thấy nút New Chat sau 2 lần thử. Dừng để kiểm tra.');
                    safeSendMessage({ action: "loop_finished", text: `Dừng: không tìm thấy nút New Chat (${prefixStr}${currentDay}).` });
                    isRunning = false;
                    teardownKeepAlive();
                    clearRunningState();
                    return 'stop';
                }
            }
            await waitForNewChatReady();
        } else if (isAutoResumed) {
            // Sau reload/resume: trang đã mới, chỉ cần chờ input sẵn sàng
            await waitForNewChatReady();
        }

        sendStatus(`Đang nhập: Day ${currentDay}`);
        let inputEl = null;
        for (let attempt = 1; attempt <= 10; attempt++) {
            _cachedInput = null;
            _cachedSendBtn = null;
            inputEl = findChatInput();
            if (inputEl) { saveInputFingerprint(inputEl); break; }
            await delay(2000);
            if (!isRunning) return 'stop';
        }
        if (!inputEl) return 'retry';

        const snapshot = snapshotBeforeSend();
        try { fillInput(inputEl, promptText); } catch (e) { }

        await delay(1500);
        _cachedSendBtn = null;
        const sendBtn = findSendButton();
        if (sendBtn) {
            sendBtn.click();
        } else {
            const opts = { key: 'Enter', code: 'Enter', keyCode: 13, bubbles: true, cancelable: true, composed: true };
            inputEl.dispatchEvent(new KeyboardEvent('keydown', opts));
            await delay(100);
            inputEl.dispatchEvent(new KeyboardEvent('keyup', opts));
        }

        sendStatus(`Đã gửi Day ${currentDay}. Chờ AI...`);
        const waitResult = await waitForResponseComplete(`Day ${currentDay}`);
        if (!isRunning) return 'stop';
        if (waitResult === false) {
            appLog(`⚠️ Phản hồi không hoàn chỉnh hoặc bị kẹt. Bắt đầu tải lại...`);
            return 'retry';
        }

        let responseHtml = extractDeltaContent(snapshot);
        if (!validateContent(responseHtml, currentAgentName)) {
            await delay(15000);
            if (!isRunning) return 'stop';
            responseHtml = extractDeltaContent(snapshot);
            if (!validateContent(responseHtml, currentAgentName)) return 'retry';
        }

        // ── BƯỚC 1.5: AUTO FOLLOW-UP LOGIC ──
        let fullDayHtml = responseHtml;
        const MAX_DAY_HTML = 3 * 1024 * 1024; // Giới hạn dung lượng 1 ngày (~3MB) để tránh IPC drop & treo tab
        if (autoFollowUp) {
            let followUpCount = 0;
            let isCompleted = /đã đầy đủ/i.test(fullDayHtml) || /hoàn tất ngày \d+/i.test(fullDayHtml) || /hoàn tất bài học/i.test(fullDayHtml);

            while (!isCompleted && followUpCount < maxFollowUp && isRunning) {
                followUpCount++;
                appLog(`🔄 Đang hỏi bồi lần ${followUpCount}/${maxFollowUp} cho Ngày ${currentDay}...`);
                // Đổi prompt theo đúng ý user (bắt chước logic của askcpl.py)
                let followUpPrompt = `Bạn có thấy bài học hôm nay còn điều gì cần bổ sung thêm để tôi hiểu rõ và đầy đủ hơn không?
→ Nếu CÓ: hãy bổ sung ngay bên dưới.
→ Nếu KHÔNG còn gì cần thêm: hãy chỉ trả lời đúng 1 dòng ở CUỐI phản hồi của bạn là:
Đã đầy đủ`;

                let followUpHtml = await askSecondaryPrompt(followUpPrompt);
                if (!isRunning) return 'stop';

                if (followUpHtml === "__ASKCPL_TIMEOUT__") {
                    appLog(`❌ Lỗi mạng/kẹt trong lúc hỏi bồi. Tiến hành tải lại toàn bộ Ngày ${currentDay}...`);
                    return 'retry'; // Hủy luôn ngày hiện tại và retry lại từ đầu
                }

                if (followUpHtml) {
                    fullDayHtml += "\n<hr>\n" + followUpHtml;
                    // Giới hạn dung lượng tổng — tránh chuỗi phình vô hạn gây treo tab / IPC drop
                    if (fullDayHtml.length > MAX_DAY_HTML) {
                        appLog(`⚠️ Đã đạt giới hạn dung lượng ${Math.round(MAX_DAY_HTML / 1024 / 1024)}MB. Dừng hỏi bồi.`);
                        break;
                    }
                    // Kiểm tra xem phản hồi có cụm từ "Đã đầy đủ" không
                    if (/đã đầy đủ/i.test(followUpHtml)) {
                        isCompleted = true;
                        appLog(`✅ AI đã xác nhận "Đã đầy đủ". Dừng hỏi bồi.`);
                    }
                } else {
                    appLog(`⚠️ Không lấy được nội dung hỏi bồi, thử tiếp...`);
                }
            }
            if (!isCompleted && isRunning) {
                if (fullDayHtml.length > MAX_DAY_HTML) {
                    appLog(`⚠️ Dừng hỏi bồi do vượt dung lượng ${Math.round(MAX_DAY_HTML / 1024 / 1024)}MB. Kết thúc Ngày ${currentDay}.`);
                } else {
                    appLog(`⚠️ Đã đạt giới hạn hỏi bồi tối đa (${maxFollowUp} lần). Kết thúc Ngày ${currentDay}.`);
                }
            }
        } else {
            appLog(`ℹ️ Tính năng hỏi bồi (Auto Follow-up) đang bị tắt.`);
        }

        // ── BƯỚC 1.8: AUTO SUMMARIZER FOR HIERARCHICAL ROADMAP ──
        if (promptMode === 'table_md' && roadmapData) {
            appLog(`📝 Đang lấy tóm tắt của Ngày ${currentDay}...`);
            let summaryHtml = await askSecondaryPrompt("Hãy tóm tắt cực kỳ ngắn gọn (dưới 20 từ) những kiến thức cốt lõi bạn vừa dạy ở trên.");
            if (summaryHtml === "__ASKCPL_TIMEOUT__") {
                appLog(`❌ Kẹt mạng lúc lấy tóm tắt. Tải lại Ngày ${currentDay}...`);
                return 'retry';
            }
            if (summaryHtml) {
                let text = summaryHtml.replace(/<[^>]+>/g, '').trim();
                if (text) {
                    historySummaries.push({ day: currentDay, text: text });
                    appLog(`📝 Tóm tắt lưu lại: ${text.substring(0, 30)}...`);
                }
            }
        }

        // ── BƯỚC 2: ADVANCED MULTI-STEP INTERROGATION ──
        if (isAdvanced && topicPromptStr) {
            appLog(`🧠 Bắt đầu hỏi Advanced Memory...`);
            let topicHtml = await askSecondaryPrompt(topicPromptStr);
            if (topicHtml === "__ASKCPL_TIMEOUT__") return 'retry';
            if (topicHtml) {
                let topicName = topicHtml.replace(/<[^>]+>/g, '').trim().replace(/^\*\*|\*\*$/g, '').replace(/[:"]+/g, '').trim();
                if (topicName.length > 0 && topicName.length < 100) {
                    if (!topicMemory[topicName]) {
                        topicMemory[topicName] = { count: 0, details: {} };
                    }
                    topicMemory[topicName].count += 1;
                    appLog(`🧠 Chủ đề mới/cập nhật: ${topicName} (${topicMemory[topicName].count}/${targetCount})`);

                    if (topicMemory[topicName].count < targetCount && detailConfigs.length > 0) {
                        for (const detail of detailConfigs) {
                            if (!isRunning) return 'stop';
                            let detailHtml = await askSecondaryPrompt(detail.prompt);
                            if (detailHtml === "__ASKCPL_TIMEOUT__") return 'retry';
                            if (detailHtml) {
                                let detailText = detailHtml.replace(/<[^>]+>/g, '').trim();
                                if (detailText.length > 0) {
                                    if (!topicMemory[topicName].details[detail.name]) {
                                        topicMemory[topicName].details[detail.name] = detailText;
                                    } else {
                                        topicMemory[topicName].details[detail.name] += "\n" + detailText;
                                    }
                                    appLog(`🧠 Đã lưu chi tiết: ${detail.name}`);
                                }
                            }
                        }
                    }
                }
            }
        }

        await processExtractedContent(`Day ${currentDay}`, fullDayHtml);
        // Reset bộ đếm reload — 1 ngày đã thành công thì hết "quota" reload mới
        chrome.storage.local.remove(['askcpl_reload_count']);
        return 'ok';
    }

    const SAVE_EVERY = 5;
    async function processExtractedContent(promptLabel, responseHtml) {
        const savedFilename = downloadDayHtml(promptLabel, responseHtml);
        dayIndex.push({ day: promptLabel, filename: savedFilename, timestamp: new Date().toISOString() });
        autoSave();
        safeSendMessage({ action: "day_saved", dayLabel: promptLabel, totalSaved: dayIndex.length });

        // GĐ48: Stream bài học & tự động bóc tách file Code về Local Server (5678) qua background proxy (tránh Mixed Content/PNA)
        try {
            chrome.storage.local.get(['askcpl_bridge_config'], (cfgRes) => {
                const tok = (cfgRes && cfgRes.askcpl_bridge_config && cfgRes.askcpl_bridge_config.token) || '';
                const headers = { 'Content-Type': 'application/json' };
                if (tok) headers['X-AskCpl-Token'] = tok;
                chrome.runtime.sendMessage({
                    action: 'bridge_api_fetch',
                    url: 'http://127.0.0.1:5678/api/save_day_content',
                    method: 'POST',
                    headers,
                    body: {
                        roadmap_name: folderName || 'default_roadmap',
                        day: promptLabel,
                        topic: promptLabel,
                        html: responseHtml
                    },
                    timeoutMs: 10000
                }, (resp) => {
                    if (chrome.runtime && chrome.runtime.lastError) return;
                    if (resp && resp.ok && resp.data && resp.data.status === 'success') {
                        appLog(`⚡ Đã stream trực tiếp ${promptLabel} về Local Server (${resp.data.saved_files_count || 1} files)`);
                    }
                });
            });
        } catch (e) { }

        if (dayIndex.length % SAVE_EVERY === 0) {
            updateIndex();
            saveSession();
        }

        if (endDay && currentDay >= endDay) {
            finishLoop(`Hoàn tất: Đạt đến Ngày kết thúc (${endDay}).`);
            return;
        }

        currentDay++;
        saveRunningState(currentDay, promptLabel);
        sendStatus(`Chuẩn bị hỏi Day ${currentDay}...`);
        setTimeout(() => runNextDay(), 0);
    }

    // ============================================================
    // BRIDGE 0-API WORKER MODE (AskCpl Universal v2.0 — Gemini / Grok / ...)
    // ============================================================
    let bridgeRunning = false;
    let bridgePort = 5688;
    let bridgeToken = "";
    let bridgeForcedPlatform = "auto";
    let bridgeCurrentJob = null;
    let bridgeInflightChars = 0;
    let bridgeJobsSinceMemRefresh = 0;
    const BRIDGE_MEM_REFRESH_EVERY = 4; // Xả RAM chủ động mỗi 4 bài để giữ tab Gemini luôn nhẹ (~250MB) trên máy RAM 8GB!
    let bridgeLastVia = "";
    let bridgePollCount = 0;
    let bridgeLastHttpStatus = null;
    let bridgeLastError = "";
    let bridgeLastOkAt = 0;
    const bridgeWorkerId = (function () {
        try {
            const saved = sessionStorage.getItem("askcpl_bridge_worker_id");
            if (saved && /^w_[a-z0-9]{6,16}$/i.test(saved)) return saved;
            const fresh = "w_" + Math.random().toString(36).slice(2, 10);
            sessionStorage.setItem("askcpl_bridge_worker_id", fresh);
            return fresh;
        } catch (e) {
            return "w_" + Math.random().toString(36).slice(2, 10);
        }
    })();

    function notifyBridgeJobActive(active) {
        const flag = Boolean(active);
        if (_bridgeKeepAlivePort) {
            try { _bridgeKeepAlivePort.postMessage({ type: "job_state", active: flag }); } catch (e) { }
        }
        safeSendMessage({ action: "bridge_job_state", active: flag });
    }

    function buildLocalAccountResetUrl(rawUrl, platform) {
        const str = String(rawUrl || location.href || "").trim();
        try {
            const u = new URL(str);
            const host = (u.hostname || "").toLowerCase();
            const plat = String(platform || "").toLowerCase();
            if (plat === "gemini" || host.includes("gemini.google") || /^\/(?:u\/\d+\/)?(?:app|gem)(?:\/|$)/i.test(u.pathname)) {
                const gemMatch = u.pathname.match(/^(\/u\/\d+)?\/gem\/([^/?#]+)(?:\/.*)?$/i);
                if (gemMatch) return `${u.origin}${gemMatch[1] || ""}/gem/${gemMatch[2]}${u.search || ""}`;
                const appMatch = u.pathname.match(/^(\/u\/\d+)?\/app(?:\/.*)?$/i);
                if (appMatch) return `${u.origin}${appMatch[1] || ""}/app${u.search || ""}`;
                const uOnly = u.pathname.match(/^(\/u\/\d+)(?:\/.*)?$/i);
                if (uOnly) return `${u.origin}${uOnly[1]}/app${u.search || ""}`;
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
            if (plat === "grok" || host === "grok.com" || host.endsWith(".grok.com") || host.includes("x.com")) {
                // Cắt bỏ hoàn toàn ?rid=... trên Grok để tránh bị redirect ngược lại hội thoại cũ!
                return host.includes("x.com") ? `${u.origin}/i/grok` : `${u.origin}/`;
            }
            if (plat === "chatgpt" || host.includes("chatgpt") || host.includes("chat.openai")) {
                return `${u.origin}/`;
            }
            if (plat === "claude" || host.includes("claude.ai")) {
                return `${u.origin}/new`;
            }
            if (plat === "perplexity" || host.includes("perplexity.ai")) {
                return `${u.origin}/`;
            }
            return `${u.origin}${u.pathname}${u.search || ""}`;
        } catch (e) {
            return str;
        }
    }

    const BRIDGE_PLATFORM_WAIT = {
        grok: { stableMs: 22000, maxWaitMs: 180000, maxTotalMs: 480000 },
        claude: { stableMs: 16000, maxWaitMs: 150000, maxTotalMs: 420000 },
        perplexity: { stableMs: 16000, maxWaitMs: 150000, maxTotalMs: 420000 },
        deepseek: { stableMs: 18000, maxWaitMs: 180000, maxTotalMs: 480000 },
        aistudio: { stableMs: 16000, maxWaitMs: 180000, maxTotalMs: 480000 },
        qwen: { stableMs: 16000, maxWaitMs: 180000, maxTotalMs: 480000 },
        gemini: { stableMs: 15000, maxWaitMs: 180000, maxTotalMs: 450000 },
        chatgpt: { stableMs: 15000, maxWaitMs: 160000, maxTotalMs: 420000 },
        copilot: { stableMs: 16000, maxWaitMs: 150000, maxTotalMs: 420000 }
    };

    function detectHostPlatform() {
        const h = (location.hostname || "").toLowerCase();
        if (h.includes("gemini.google")) return "gemini";
        if (h.includes("aistudio.google")) return "aistudio";
        if (h.includes("qwen.ai")) return "qwen";
        if (h === "grok.com" || h.endsWith(".grok.com") || h.includes("x.com")) return "grok";
        if (h.includes("chatgpt") || h.includes("chat.openai")) return "chatgpt";
        if (h.includes("copilot") || h.includes("bing.com")) return "copilot";
        if (h.includes("claude.ai")) return "claude";
        if (h.includes("perplexity.ai")) return "perplexity";
        if (h.includes("deepseek.com")) return "deepseek";
        return null;
    }

    function resolveBridgePlatform(forced) {
        const detected = detectHostPlatform();
        if (detected) return detected;
        if (forced && forced !== "auto") return forced;
        return null;
    }

    function getResponseElements(platform) {
        const map = {
            gemini: ["message-content", "model-response"],
            grok: ['div[data-testid="grok-response"]', ".response-content-markdown", ".message-bubble .prose", ".prose"],
            chatgpt: ["div.markdown", 'article[data-testid^="conversation-turn"]'],
            copilot: [".ac-textBlock", ".markdown-body", "cib-chat-turn"],
            claude: ['div[data-testid="claude-message"]', ".font-claude-message"],
            perplexity: [".prose", "div[contentid]"],
            deepseek: [".ds-markdown--block", ".ds-markdown"],
            aistudio: ['ms-chat-turn[data-turn-role="Model"] ms-cmark-node', '.model-prompt-container ms-cmark-node', 'ms-cmark-node'],
            qwen: [".qwen-chat-message-assistant .markdown-body", ".response-message-body", ".markdown-body"]
        };
        const sels = map[platform] || [".markdown-body", ".prose"];
        for (const s of sels) {
            try {
                let list = Array.from(document.querySelectorAll(s)).filter(
                    (el) => !el.closest('nav, aside, mat-sidenav, header, [role="navigation"]')
                );
                if (platform === "deepseek" || platform === "qwen") {
                    // Loại bỏ hoàn toàn khối nháp suy luận DeepThink (R1) / Qwen-Thinking khỏi kết quả bài học!
                    list = list.filter((el) => !el.closest('.ds-think-content, .qwen-thinking-content, [class*="think-content"], details[class*="think"]'));
                }
                if (list.length > 0) return list;
            } catch (e) { }
        }
        return [];
    }

    function getLastResponseElement(platform) {
        const list = getResponseElements(platform);
        return list.length > 0 ? list[list.length - 1] : null;
    }

    function getResponseElementCount(platform) {
        return getResponseElements(platform).length;
    }

    function getUserTurnCount(platform) {
        const map = {
            gemini: ["user-query", ".user-query-container"],
            grok: ['[data-testid="user-message"]', ".message-bubble-user"],
            chatgpt: ['[data-message-author-role="user"]'],
            claude: ['[data-testid="user-message"]', ".font-user-message"],
            copilot: ['cib-message[role="user"]', ".user-turn-content"],
            deepseek: [".fbb737a4", "[data-um-id]", ".ds-chat-message--user", '[class*="user-message"]'],
            perplexity: ['[data-testid*="user" i]', ".whitespace-pre-line"],
            aistudio: ['ms-chat-turn[data-turn-role="User"]', '.user-prompt-container'],
            qwen: ['.qwen-chat-message-user', '[class*="message-user"]']
        };
        const sels = map[platform] || [];
        for (const s of sels) {
            try {
                const list = document.querySelectorAll(s);
                if (list.length > 0) return list.length;
            } catch (e) { }
        }
        return 0;
    }

    // Chuyển DOM phản hồi của Gemini/Grok/ChatGPT thành Markdown giữ nguyên code block (```mermaid, ```python),
    // tiêu đề, bảng, danh sách và thẻ <!-- SECTION:... --> (tránh lỗi innerText làm mất rào ```mermaid).
    function extractRichMarkdownFromElement(rootEl) {
        if (!rootEl) return "";
        try {
            const SKIP_TAGS = new Set(["SCRIPT", "STYLE", "SVG", "BUTTON", "NAV", "FORM", "NOSCRIPT"]);
            const MERMAID_START_RE = /^(?:flowchart\s+(?:TD|TB|LR|RL|BT)|graph\s+(?:TD|TB|LR|RL|BT)|sequenceDiagram|stateDiagram(?:-v2)?|classDiagram|erDiagram)\b/i;

            function extractMathTex(el) {
                if (!el || el.nodeType !== 1) return "";
                const direct = el.getAttribute("data-math") || el.getAttribute("tex") || el.getAttribute("data-tex") || "";
                if (direct && direct.trim()) return direct.trim();
                const ann = el.querySelector && el.querySelector('annotation[encoding="application/x-tex"], annotation');
                if (ann && (ann.textContent || "").trim()) return ann.textContent.trim();
                const kh = el.querySelector && el.querySelector(".katex-html");
                if (kh && (kh.textContent || "").trim()) return kh.textContent.replace(/\s+/g, " ").trim();
                return "";
            }

            function walkInline(node) {
                if (!node) return "";
                if (node.nodeType === 3) return node.nodeValue || "";
                if (node.nodeType !== 1) return "";
                const tag = node.tagName;
                if (
                    tag === "MATH-INLINE" ||
                    (node.classList && (node.classList.contains("math-inline") || node.classList.contains("katex")))
                ) {
                    const tex = extractMathTex(node).replace(/\r?\n/g, " ").trim();
                    return tex ? `$${tex}$` : "";
                }
                if (node.classList && node.classList.contains("katex-mathml")) return "";
                if (SKIP_TAGS.has(tag) || node.getAttribute("aria-hidden") === "true") return "";
                if (tag === "BR") return "\n";
                if (tag === "CODE") {
                    const raw = (node.textContent || "").replace(/\r?\n/g, " ");
                    return "`" + raw + "`";
                }
                const inner = Array.from(node.childNodes).map(walkInline).join("");
                if (tag === "STRONG" || tag === "B") return inner.trim() ? `**${inner.trim()}**` : "";
                if (tag === "EM" || tag === "I") return inner.trim() ? `*${inner.trim()}*` : "";
                if (tag === "A") {
                    const href = node.getAttribute("href") || "";
                    return (href && inner.trim()) ? `[${inner.trim()}](${href})` : inner;
                }
                return inner;
            }

            function convertTable(tbl) {
                const rows = Array.from(tbl.querySelectorAll("tr"));
                if (!rows.length) return "";
                const out = [];
                rows.forEach((tr, rIdx) => {
                    const cells = Array.from(tr.querySelectorAll("th, td")).map(c =>
                        walkInline(c).replace(/\s+/g, " ").replace(/\|/g, "\\|").trim()
                    );
                    if (!cells.length) return;
                    out.push("| " + cells.join(" | ") + " |");
                    if (rIdx === 0) {
                        out.push("| " + cells.map(() => "---").join(" | ") + " |");
                    }
                });
                return out.length ? "\n" + out.join("\n") + "\n\n" : "";
            }

            function detectCodeLang(containerEl, codeEl, codeText) {
                const trimmed = String(codeText || "").trim();
                if (MERMAID_START_RE.test(trimmed)) return "mermaid";
                const cls = ((codeEl && codeEl.className) || "") + " " + ((containerEl && containerEl.className) || "");
                const mCls = cls.match(/language-([a-zA-Z0-9_+#.-]+)/i);
                if (mCls) {
                    const l = mCls[1].toLowerCase();
                    return l === "plain" ? "" : l;
                }
                if (containerEl) {
                    const hdr = containerEl.querySelector(".code-block-decoration span, [class*='header'] span, [class*='lang']");
                    const lbl = hdr ? (hdr.textContent || "").trim().toLowerCase() : "";
                    if (lbl && !/^(đoạn mã|code|code snippet|copy|sao chép)$/i.test(lbl) && /^[a-z0-9_+#.-]{1,20}$/i.test(lbl)) {
                        return lbl;
                    }
                }
                return "";
            }

            function walkBlock(node) {
                if (!node) return "";
                if (node.nodeType === 8) {
                    const val = String(node.nodeValue || "").trim();
                    if (/^(?:SECTION:[A-Z_]+|END_OF_LESSON)$/i.test(val)) {
                        return `\n<!-- ${val} -->\n\n`;
                    }
                    return "";
                }
                if (node.nodeType === 3) {
                    return node.nodeValue || "";
                }
                if (node.nodeType !== 1) return "";
                const tag = node.tagName;
                if (
                    tag === "MATH-BLOCK" ||
                    (node.classList && (node.classList.contains("math-block") || node.classList.contains("katex-display")))
                ) {
                    const tex = extractMathTex(node);
                    return tex ? `\n$$\n${tex}\n$$\n\n` : "";
                }
                if (node.classList && node.classList.contains("katex-mathml")) return "";
                if (SKIP_TAGS.has(tag) || node.getAttribute("aria-hidden") === "true") return "";
                if (node.classList && (node.classList.contains("code-block-decoration") || node.classList.contains("copy-button") || node.classList.contains("ds-think-content"))) {
                    return "";
                }

                // Gemini <code-block> hoặc <pre>
                if (tag === "CODE-BLOCK" || tag === "PRE") {
                    const codeEl = node.querySelector("code") || node.querySelector("pre") || node;
                    const rawCode = String(codeEl.textContent || "").replace(/\r\n/g, "\n").replace(/\n+$/, "");
                    if (!rawCode.trim()) return "";
                    const lang = detectCodeLang(node, codeEl, rawCode);
                    return `\n\`\`\`${lang}\n${rawCode}\n\`\`\`\n\n`;
                }

                if (tag === "TABLE") return convertTable(node);
                if (tag === "HR") return "\n---\n\n";
                if (/^H[1-6]$/.test(tag)) {
                    const lvl = Math.min(4, Math.max(1, parseInt(tag[1], 10)));
                    const txt = walkInline(node).replace(/\s+/g, " ").trim();
                    return txt ? `\n${"#".repeat(lvl)} ${txt}\n\n` : "";
                }
                if (tag === "P") {
                    const txt = walkInline(node).trim();
                    return txt ? `${txt}\n\n` : "";
                }
                if (tag === "BLOCKQUOTE") {
                    const inner = Array.from(node.childNodes).map(walkBlock).join("").trim();
                    if (!inner) return "";
                    return inner.split("\n").map(l => "> " + l).join("\n") + "\n\n";
                }
                if (tag === "UL" || tag === "OL") {
                    const items = Array.from(node.children).filter(c => c.tagName === "LI");
                    const lines = items.map((li, i) => {
                        const bullet = tag === "OL" ? `${i + 1}. ` : "- ";
                        const inner = Array.from(li.childNodes).map(ch =>
                            (ch.nodeType === 1 && (ch.tagName === "PRE" || ch.tagName === "CODE-BLOCK" || ch.tagName === "UL" || ch.tagName === "OL"))
                                ? walkBlock(ch)
                                : walkInline(ch)
                        ).join("").trim();
                        return inner ? bullet + inner : "";
                    }).filter(Boolean);
                    return lines.length ? lines.join("\n") + "\n\n" : "";
                }

                return Array.from(node.childNodes).map(walkBlock).join("");
            }

            const out = walkBlock(rootEl).replace(/\n{3,}/g, "\n\n").trim();
            if (out.length >= 40 || out.length >= (rootEl.innerText || "").trim().length * 0.5) {
                return out;
            }
        } catch (e) { }
        return (rootEl.innerText || "").trim();
    }

    function detectRefusalText(text) {
        const s = String(text || "").trim();
        if (!s || s.length > 2500) return false;
        const patterns = [
            /\bi\s*(?:cannot|can't|am\s+unable\s+to)\s+(?:assist|help|provide|fulfill|comply)\b/i,
            /\bgo(?:es)?\s+against\s+my\s+\[?guidelines\b/i,
            /gemini\.google[^\s)]*policy-guidelines/i,
            /tôi\s+không\s+thể\s+(?:hướng\s+dẫn|cung\s+cấp|hỗ\s+trợ|trả\s+lời|xử\s+lý).{0,80}(?:an\s+toàn|chính\s+sách|nguy\s+hiểm|bất\s+hợp\s+pháp|nguyên\s+tắc)/i,
            /vi\s+phạm\s+(?:chính\s+sách|nguyên\s+tắc\s+an\s+toàn)/i,
            /content\s+violates\s+(?:our\s+)?(?:usage|safety)\s+polic/i
        ];
        if (patterns.some(re => re.test(s))) return true;
        if (s.length < 600 && !s.includes("[SECTION:")) {
            const shortUnsupported = [
                /(?:xin\s+lỗi[,!\s]+)?tôi\s+(?:không|chưa)\s+thể\s+(?:hỗ\s+trợ|giúp|cung\s+cấp|hướng\s+dẫn|trả\s+lời|thực\s+hiện|đáp\s+ứng|xử\s+lý)/i,
                /lỗi\s+từ\s+chối\s+xử\s+lý/i,
                /tôi\s+chỉ\s+là\s+(?:một\s+)?mô\s+hình\s+ngôn\s+ngữ.{0,80}không\s+thể/i,
                /tôi\s+(?:chưa\s+được\s+học|không\s+được\s+lập\s+trình)\s+(?:cách\s+)?(?:để\s+)?(?:trả\s+lời|hỗ\s+trợ|giúp)/i,
                /beyond\s+my\s+current\s+scope/i,
                /sorry[,!\s]+i\s+(?:can't|cannot)\s+(?:help|assist)\s+with\s+that/i
            ];
            if (shortUnsupported.some(re => re.test(s))) return true;
        }
        return false;
    }

    function detectRateLimitText(text) {
        const s = String(text || "").trim();
        if (!s || s.length > 500) return false;
        return /(rate limit|too many requests|quota exceeded|hết lượt|reached your limit|\b429\b|\b503\b)/i.test(s);
    }

    function blobToB64Data(blob) {
        return new Promise(resolve => {
            const fr = new FileReader();
            fr.onloadend = () => {
                const str = String(fr.result || "");
                const idx = str.indexOf(",");
                resolve(idx >= 0 ? str.slice(idx + 1) : "");
            };
            fr.onerror = () => resolve("");
            fr.readAsDataURL(blob);
        });
    }

    async function collectAndFetchPageImages(containerEl, maxImages = 8) {
        if (!containerEl) return [];
        const junkAlt = ["icon", "avatar", "logo", "sticker", "badge", "emoji", "biểu tượng", "ảnh đại diện", "profile picture"];
        const junkUrl = ["/rsrc.php", "emoji", "static.xx", "spacer", "blank.gif", "googleusercontent.com/a/"];
        const imgs = Array.from(containerEl.querySelectorAll("img"));
        const results = [];
        const seenUrls = new Set();

        for (const im of imgs) {
            if (results.length >= maxImages) break;
            const url = im.currentSrc || im.src || im.getAttribute("src") || "";
            if (!url || seenUrls.has(url)) continue;
            const alt = (im.alt || "").toLowerCase();
            if (junkAlt.some(t => alt.includes(t))) continue;
            if (junkUrl.some(t => url.toLowerCase().includes(t))) continue;
            const w = im.naturalWidth || 0, h = im.naturalHeight || 0;
            if ((w && w <= 150) || (h && h <= 150)) continue;
            seenUrls.add(url);

            try {
                if (url.startsWith("data:image/")) {
                    const m = url.match(/^data:(image\/[a-zA-Z0-9.+-]+);base64,(.+)$/);
                    if (m && m[1] !== "image/svg+xml" && m[2].length > 6000) {
                        results.push({ url: "", alt: im.alt || "", mime: m[1], width: w, height: h, b64: m[2] });
                    }
                    continue;
                }
                const resp = await fetch(url, { credentials: "include" });
                if (!resp.ok) continue;
                const ct = (resp.headers.get("content-type") || "image/png").split(";")[0].trim().toLowerCase();
                if (!ct.startsWith("image/") || ct === "image/svg+xml") continue;
                const blob = await resp.blob();
                if (blob.size < 5 * 1024) continue;
                const b64 = await blobToB64Data(blob);
                if (b64) {
                    results.push({ url, alt: im.alt || "", mime: ct, width: w, height: h, b64 });
                }
            } catch (e) { }
        }
        return results;
    }

    function sendRuntimeMessageWithTimeout(payload, timeoutMs = 10000) {
        return new Promise((resolve, reject) => {
            let settled = false;
            const timer = setTimeout(() => {
                if (!settled) {
                    settled = true;
                    reject(new Error(`sw_message_timeout_${timeoutMs}ms`));
                }
            }, timeoutMs);
            try {
                chrome.runtime.sendMessage(payload, (resp) => {
                    if (settled) return;
                    settled = true;
                    clearTimeout(timer);
                    const lastErr = chrome.runtime && chrome.runtime.lastError;
                    if (lastErr) {
                        reject(new Error(lastErr.message || "runtime_last_error"));
                    } else {
                        resolve(resp);
                    }
                });
            } catch (err) {
                if (!settled) {
                    settled = true;
                    clearTimeout(timer);
                    reject(err);
                }
            }
        });
    }

    async function bridgeApiFetch(path, options = {}) {
        const url = `http://127.0.0.1:${bridgePort}${path}`;
        const method = String(options.method || "GET").toUpperCase();
        const headers = Object.assign({}, options.headers || {});
        if (method !== "GET" && method !== "HEAD" && !headers["Content-Type"]) {
            headers["Content-Type"] = "application/json";
        }
        if (bridgeToken) headers["X-AskCpl-Bridge"] = bridgeToken;
        const body = options.body !== undefined ? options.body : null;
        const timeoutMs = options.timeoutMs || 8000;

        // 1. Ưu tiên proxy qua background.js Service Worker (callback + timeout cứng 10s, không bao giờ treo vô hạn)
        if (typeof chrome !== "undefined" && chrome.runtime && chrome.runtime.sendMessage) {
            try {
                const proxied = await sendRuntimeMessageWithTimeout({
                    action: "bridge_api_fetch",
                    url,
                    method,
                    headers,
                    body,
                    timeoutMs
                }, timeoutMs + 2000);
                if (proxied && typeof proxied.status === "number") {
                    bridgeLastVia = "sw_proxy";
                    if (proxied.status === 0) {
                        bridgeLastHttpStatus = 0;
                        bridgeLastError = proxied.error || "bridge_unreachable";
                        throw new Error(bridgeLastError);
                    }
                    bridgeLastHttpStatus = proxied.status;
                    if (proxied.status === 200 || proxied.status === 404) {
                        bridgeLastError = "";
                        bridgeLastOkAt = Date.now();
                    } else {
                        bridgeLastError = `HTTP ${proxied.status}: ${JSON.stringify(proxied.data || {}).slice(0, 120)}`;
                    }
                    return { status: proxied.status, data: proxied.data || {} };
                }
                bridgeLastError = "sw_empty_response";
            } catch (err) {
                const em = String(err && err.message ? err.message : err);
                bridgeLastVia = "sw_proxy_err";
                bridgeLastError = em;
                // Nếu SW đã báo lỗi mạng trực tiếp tới 127.0.0.1 (chưa mở AskCpl hoặc timeout) thì không rơi sang direct HTTPS->HTTP fetch bị chặn
                if (/bridge_unreachable|bridge_fetch_timeout|Failed to fetch|NetworkError/i.test(em)) {
                    throw err;
                }
                appLog(`⚠ SW proxy trục trặc (${em}), thử fallback direct fetch...`);
            }
        }

        // 2. Fallback direct fetch có AbortController timeout cứng 8s
        const ctrl = (typeof AbortController !== "undefined") ? new AbortController() : null;
        const t = ctrl ? setTimeout(() => ctrl.abort(), timeoutMs) : null;
        try {
            const resp = await fetch(url, Object.assign({}, options, {
                method,
                headers,
                cache: "no-store",
                ...(ctrl ? { signal: ctrl.signal } : {})
            }));
            if (t) clearTimeout(t);
            const raw = await resp.text();
            bridgeLastVia = "direct";
            bridgeLastHttpStatus = resp.status;
            let data;
            try { data = JSON.parse(raw); } catch (e) { data = { raw }; }
            if (resp.status === 200 || resp.status === 404) {
                bridgeLastError = "";
                bridgeLastOkAt = Date.now();
            } else {
                bridgeLastError = `HTTP ${resp.status}`;
            }
            return { status: resp.status, data };
        } catch (fErr) {
            if (t) clearTimeout(t);
            const msg = (fErr && fErr.name === "AbortError")
                ? `direct_fetch_timeout_${timeoutMs}ms`
                : String(fErr && fErr.message ? fErr.message : fErr);
            bridgeLastVia = "direct_err";
            bridgeLastHttpStatus = 0;
            bridgeLastError = msg;
            throw new Error(msg);
        }
    }

    let bridgeLowMemoryMode = false;
    let bridgeThrottleLevel = 0;

    function handleBridgeMemorySignals(data) {
        if (!data || typeof data !== "object") return;
        if ("low_memory" in data) {
            bridgeLowMemoryMode = Boolean(data.low_memory);
        }
        if ("throttle_level" in data) {
            const nextLvl = Math.max(0, Math.min(3, parseInt(data.throttle_level, 10) || 0));
            if (nextLvl !== bridgeThrottleLevel) {
                bridgeThrottleLevel = nextLvl;
                safeSendMessage({ action: "bridge_set_throttle", throttleLevel: bridgeThrottleLevel });
            }
        } else if ("low_memory" in data) {
            const fallbackLvl = bridgeLowMemoryMode ? 2 : 0;
            if (fallbackLvl !== bridgeThrottleLevel) {
                bridgeThrottleLevel = fallbackLvl;
                safeSendMessage({ action: "bridge_set_throttle", throttleLevel: bridgeThrottleLevel });
            }
        }
        if (data.discard_idle_tabs) {
            safeSendMessage({ action: "bridge_discard_idle_tabs" });
        }
    }

    async function sendBridgeHeartbeat(platform, jobId, charsSoFar, generating = false) {
        if (!bridgeRunning) return { cancelCurrent: false, forceReload: false };
        try {
            const r = await bridgeApiFetch("/api/bridge/heartbeat", {
                method: "POST",
                timeoutMs: 5000,
                body: JSON.stringify({
                    worker_id: bridgeWorkerId,
                    platform: platform || currentPlatform,
                    tab_url: location.href.slice(0, 150),
                    job_id: jobId || null,
                    tab_hidden: !!document.hidden,
                    chars_so_far: Number(charsSoFar || 0),
                    generating: Boolean(generating)
                })
            });
            handleBridgeMemorySignals(r && r.data);
            const forceReload = !!(r && r.data && r.data.force_reload);
            if (forceReload && bridgeRunning) {
                triggerSelfHealReload(platform || currentPlatform);
            }
            return {
                cancelCurrent: !!(r && r.data && r.data.cancel_current),
                forceReload
            };
        } catch (e) {
            return { cancelCurrent: false, forceReload: false };
        }
    }

    function triggerSelfHealReload(platform) {
        if (!bridgeRunning) return;
        const cleanResetUrl = buildLocalAccountResetUrl(location.href, platform || currentPlatform);
        appLog(`🩹 Nhận lệnh tự làm mới tab từ AskCpl để xả nghẽn — nạp sạch lại đúng tài khoản ${cleanResetUrl}...`);
        bridgeRunning = false;
        bridgeCurrentJob = null;
        bridgeInflightChars = 0;
        notifyBridgeJobActive(false);
        teardownKeepAlive();
        sendRuntimeMessageWithTimeout({
            action: "bridge_request_memory_refresh",
            url: cleanResetUrl
        }, 4000).catch(() => {
            try {
                chrome.storage.local.set({ askcpl_bridge_reload_flag: { active: true, ts: Date.now() } }, () => {
                    location.href = cleanResetUrl;
                });
            } catch (e) {}
        });
    }

    async function openNewChatForBridge(platform) {
        const isSubChatHref = () =>
            /\/(?:app|a\/chat\/s|chat|c|i\/grok|search)\/[^/?#]+/i.test(location.pathname || "") ||
            /[?&]rid=/i.test(location.search || "");
        const hadOldHistory = getResponseElementCount(platform) > 0 || getUserTurnCount(platform) > 0;
        const wasSubChatUrl = isSubChatHref();
        const prevHref = location.href;
        _cachedInput = null;
        _cachedSendBtn = null;
        const existingInput = findChatInput();

        // Nếu AI vẫn đang sinh dở câu trả lời cũ (VD: vừa timeout ở lượt trước), bấm Stop ngay trước khi mở chat mới!
        if (isAIGenerating()) {
            clickStopGeneratingButton();
            await delay(700);
        }

        // Nếu trang hiện tại ĐÃ LÀ một New Chat sạch hoàn toàn (0 phản hồi, không ở link chat con, ô nhập rỗng),
        // dùng luôn ngay lập tức để tránh kích hoạt remount SPA không cần thiết ở tab ẩn!
        if (!hadOldHistory && !wasSubChatUrl && existingInput && getInputTextLength(existingInput) === 0) {
            return { ok: true, reloaded: false };
        }

        // Ưu tiên click New Chat trực tiếp trong MAIN world để Angular/React Router thực sự reset hội thoại!
        let clicked = false;
        try {
            const mwNew = await sendRuntimeMessageWithTimeout({
                action: "bridge_main_world_new_chat",
                platform
            }, 4000);
            clicked = Boolean(mwNew && mwNew.clicked);
        } catch (e) { }

        if (!clicked) {
            clicked = clickNewChat();
        }
        if (!clicked && platform === "gemini") {
            const menuBtn = document.querySelector(
                'button[data-test-id="side-nav-menu-button"], button[aria-label*="Main menu" i], button[aria-label*="Trình đơn chính" i], button[aria-label*="menu" i]'
            );
            if (isElementUsable(menuBtn)) {
                menuBtn.click();
                await delay(650);
                clicked = clickNewChat();
            }
        }

        if (document.hidden) {
            try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) { }
        }

        // RÀO CHẮN CỨNG (v2.1.3): Chờ tối đa 5s để xác nhận hội thoại cũ THỰC SỰ biến mất (getResponseElementCount === 0).
        // Nếu Angular Router ở nền phớt lờ nút New Chat và giữ nguyên lịch sử cũ (gây cộng dồn 16 bài / 400k ký tự như Day 39..55!),
        // LẬP TỨC điều hướng sạch tab về URL tài khoản gốc (/u/9/app?hl=vi&pageId=none) để bài mới luôn chạy trên trang trắng 100%!
        if (clicked) {
            const tStart = Date.now();
            let stableCandidate = null;
            await delay(750);
            while (bridgeRunning && (Date.now() - tStart) < 5000) {
                if (document.hidden) {
                    try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) { }
                }
                _cachedInput = null;
                _cachedSendBtn = null;
                const respLeft = getResponseElementCount(platform);
                const userLeft = getUserTurnCount(platform);
                const historyTrulyCleared = (respLeft === 0 && userLeft === 0);
                const inp = findChatInput();
                if (historyTrulyCleared && inp && inp.isConnected && getInputTextLength(inp) === 0) {
                    if (stableCandidate === inp) {
                        return { ok: true, reloaded: false };
                    }
                    stableCandidate = inp;
                } else {
                    stableCandidate = null;
                }
                await delay(450);
            }
        }

        // Nếu vẫn còn dính lịch sử cũ hoặc vẫn kẹt ở link hội thoại con (/app/<chat_id>, /c/<id>?rid=...) -> điều hướng nhanh CÙNG TAB về URL sạch!
        if (getResponseElementCount(platform) > 0 || getUserTurnCount(platform) > 0 || isSubChatHref()) {
            const cleanResetUrl = buildLocalAccountResetUrl(location.href, platform);
            appLog(`🧹 Nút New Chat ở nền chưa xóa hết lịch sử cũ — tự động chuyển sạch cùng tab về ${cleanResetUrl} để không dồn chung hội thoại!`);
            bridgeRunning = false;
            bridgeCurrentJob = null;
            bridgeInflightChars = 0;
            notifyBridgeJobActive(false);
            teardownKeepAlive();
            sendRuntimeMessageWithTimeout({
                action: "bridge_request_memory_refresh",
                url: cleanResetUrl,
                sameTabNavigate: true
            }, 4000).catch(() => {
                try {
                    chrome.storage.local.set({ askcpl_bridge_reload_flag: { active: true, ts: Date.now() } }, () => {
                        location.href = cleanResetUrl;
                    });
                } catch (e) { }
            });
            return { ok: false, reloaded: true };
        }

        return { ok: Boolean(clicked), reloaded: false };
    }

    async function sendPromptAndVerify(inputEl, promptText, platform, prevRespCount) {
        const prevUserCount = getUserTurnCount(platform);
        const prevHref = location.href;
        let currentInput = (inputEl && inputEl.isConnected) ? inputEl : findChatInput();

        const tryMainWorldSend = async () => {
            try {
                const mw = await sendRuntimeMessageWithTimeout({
                    action: "bridge_main_world_fill_and_send",
                    promptText,
                    platform
                }, 12000);
                return mw || { ok: false };
            } catch (e) {
                return { ok: false, reason: String((e && e.message) || e) };
            }
        };

        const tryLocalFallbackSend = async (targetInput) => {
            const el = (targetInput && targetInput.isConnected) ? targetInput : findChatInput();
            if (!el) return { ok: false, reason: "no_input_element" };
            fillInput(el, promptText);
            await delay(650);
            if (getInputTextLength(el) === 0) {
                return { ok: false, reason: "fill_input_empty" };
            }
            let sendBtn = null;
            for (let i = 0; i < 5; i++) {
                _cachedSendBtn = null;
                sendBtn = findSendButton();
                if (sendBtn) break;
                await delay(450);
            }
            if (sendBtn) {
                sendBtn.click();
                return { ok: true, sendVia: "local_button" };
            }
            const opts = { key: "Enter", code: "Enter", keyCode: 13, which: 13, bubbles: true, cancelable: true, composed: true };
            el.dispatchEvent(new KeyboardEvent("keydown", opts));
            await delay(100);
            el.dispatchEvent(new KeyboardEvent("keyup", opts));
            return { ok: true, sendVia: "local_enter" };
        };

        // Bước 1: Ưu tiên bơm & bấm Gửi trực tiếp trong MAIN world (miễn nhiễm 100% lỗi tab không được chọn / mất focus!)
        let sendAction = await tryMainWorldSend();
        if (sendAction && (sendAction.reason === "rate_limited_banner" || sendAction.reason === "auth_required")) {
            return { ok: false, reason: sendAction.reason, rateLimited: sendAction.reason === "rate_limited_banner" };
        }
        if (!sendAction.ok) {
            await sendRuntimeMessageWithTimeout({ action: "bridge_wake_and_rehydrate" }, 2500).catch(() => {});
            await delay(350);
            sendAction = await tryMainWorldSend();
            if (sendAction && (sendAction.reason === "rate_limited_banner" || sendAction.reason === "auth_required")) {
                return { ok: false, reason: sendAction.reason, rateLimited: sendAction.reason === "rate_limited_banner" };
            }
        }
        if (!sendAction.ok) {
            _cachedInput = null;
            currentInput = findChatInput();
            sendAction = await tryLocalFallbackSend(currentInput);
        }

        // Bước 2: Xác minh lệnh THỰC SỰ đã được gửi đi (tuyệt đối KHÔNG dùng `!inputEl.isConnected` làm bằng chứng gửi thành công!)
        let retriedAfterRemount = false;
        let emptySameNodeTicks = 0;
        for (let check = 0; check < 14; check++) {
            if (document.hidden) {
                try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) { }
            }
            await delay(500);
            if (!bridgeRunning) return { ok: false, reason: "stopped" };

            const userIncreased = getUserTurnCount(platform) > prevUserCount;
            const respIncreased = getResponseElementCount(platform) > prevRespCount;
            const generatingNow = isAIGenerating();
            const movedToSubChat = location.href !== prevHref && /\/(?:app|a\/chat\/s|chat|c|i\/grok|search)\/[^/?#]+/i.test(location.pathname || "");

            if (userIncreased || generatingNow || respIncreased) {
                return { ok: true };
            }

            _cachedInput = null;
            const liveInput = findChatInput();

            // Nếu Angular vừa remount lại <rich-textarea> trễ làm mất node cũ mà chưa hề có câu hỏi mới -> điền & gửi lại ngay vào node mới!
            if (currentInput && !currentInput.isConnected && !retriedAfterRemount) {
                retriedAfterRemount = true;
                currentInput = liveInput;
                appLog("🔄 Phát hiện khung nhập vừa được SPA làm mới ở tab nền — tự động bơm & gửi lại vào khung mới...");
                sendAction = await tryMainWorldSend();
                if (!sendAction.ok && currentInput) {
                    await tryLocalFallbackSend(currentInput);
                }
                emptySameNodeTicks = 0;
                continue;
            }

            const sameConnectedCleared = Boolean(
                sendAction.ok &&
                liveInput &&
                liveInput.isConnected &&
                (!currentInput || liveInput === currentInput) &&
                getInputTextLength(liveInput) === 0
            );
            if (movedToSubChat && sameConnectedCleared) {
                return { ok: true };
            }
            if (sameConnectedCleared) {
                emptySameNodeTicks++;
                // Chỉ chấp nhận khi cùng 1 node input đang sống đã được gửi thành công và xóa sạch bền vững qua 3 nhịp (1.5s)
                if (emptySameNodeTicks >= 3) {
                    return { ok: true };
                }
            } else {
                emptySameNodeTicks = 0;
            }

            if (check === 5) {
                appLog("⚠ Chưa thấy tín hiệu gửi sau 3s — đánh thức hydration & thử kích gửi lại qua MAIN world...");
                await sendRuntimeMessageWithTimeout({ action: "bridge_wake_and_rehydrate" }, 2500).catch(() => {});
                currentInput = liveInput || currentInput;
                sendAction = await tryMainWorldSend();
                if (sendAction && sendAction.reason === "rate_limited_banner") {
                    return { ok: false, reason: "rate_limited_banner", rateLimited: true };
                }
                if (!sendAction.ok && currentInput) {
                    await tryLocalFallbackSend(currentInput);
                }
            }
        }

        if (isAIGenerating() || getUserTurnCount(platform) > prevUserCount || getResponseElementCount(platform) > prevRespCount) {
            return { ok: true };
        }
        return { ok: false, reason: "send_not_triggered" };
    }

    async function waitForBridgeResponse(platform, prevElCount, prevLastEl, prevTextLen, job, maxBudgetMs) {
        const cfg = BRIDGE_PLATFORM_WAIT[platform] || BRIDGE_PLATFORM_WAIT.gemini;
        const start = Date.now();
        const promptStr = String((job && job.prompt) || "");
        const requiresFullLesson = promptStr.includes("[HOÀN_TẤT_BÀI]") || promptStr.includes("<!-- END_OF_LESSON -->");
        const minExpectedChars = Number(job && job.min_expected_chars) || (requiresFullLesson ? 400 : 0);
        const stableOverride = Number(job && job.test_stable_ms) || 0;
        // Cho phép Gemini Thinking / Deep Research & Grok Think suy nghĩ sâu tới 120s trước khi nhả chữ đầu tiên!
        const stallNoStartMs = Number(job && job.test_stall_ms) || 120000;
        const stallShortMs = Number(job && job.test_stall_ms) || 60000;
        const requestedJobLimitMs = Number(job && job.timeout_sec) ? (Number(job.timeout_sec) * 1000) : cfg.maxTotalMs;
        const ceilingMs = Math.max(cfg.maxTotalMs, requestedJobLimitMs);
        const totalLimitMs = Math.max(
            15000,
            Math.min(ceilingMs, maxBudgetMs || ceilingMs)
        );

        let lastLen = 0;
        let lastEl = null;
        let stableSince = Date.now();
        let lastHeartbeatAt = Date.now();
        bridgeInflightChars = 0;

        await delay(Math.min(3000, Math.max(700, stableOverride || 3000)));

        while (bridgeRunning && (Date.now() - start) < totalLimitMs) {
            if (document.hidden) {
                try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) { }
            }
            await delay(stableOverride ? Math.min(1000, Math.max(300, Math.floor(stableOverride / 3))) : 1500);
            if (!bridgeRunning) return { el: null, stalled: false, reason: "stopped" };

            const now = Date.now();
            const curList = getResponseElements(platform);
            const curCount = curList.length;
            const el = curCount > 0 ? curList[curCount - 1] : null;
            const curText = el ? (el.innerText || "").trim() : "";
            const len = curText.length;

            const isNewNode = (curCount > prevElCount) || Boolean(el && prevLastEl && el !== prevLastEl && curCount >= prevElCount);
            // CẤM TUYỆT ĐỐI đọc lại phần tử phản hồi cũ (prevLastEl) khi prevElCount > 0 — triệt tiêu 100% lỗi bóc nhầm bài ngày trước!
            const hasNewContent = len > 0 && (prevElCount === 0 || isNewNode);

            if (hasNewContent) {
                lastEl = el;
                bridgeInflightChars = len;
                if (lastLen === 0 || Math.abs(len - lastLen) > 8) {
                    lastLen = len;
                    stableSince = now;
                }
            }

            const generating = isAIGenerating();

            // Gửi heartbeat định kỳ (giãn tự động 10s -> 12.5s -> 16s -> 20s khi máy nặng để giảm tải NetworkService)
            const defaultHbMs = [10000, 12500, 16000, 20000][bridgeThrottleLevel] || 10000;
            const hbIntervalMs = stableOverride ? Math.min(2000, Math.max(800, stableOverride)) : defaultHbMs;
            if ((now - lastHeartbeatAt) >= hbIntervalMs) {
                lastHeartbeatAt = now;
                const hb = await sendBridgeHeartbeat(platform, job ? job.job_id : null, lastLen, generating);
                if (hb && hb.cancelCurrent) {
                    clickStopGeneratingButton();
                    appLog(`⏹ AskCpl đã hủy/chuyển qua lệnh cũ (${job ? job.job_id : ""}) — bấm Dừng & nhả Bridge Worker ngay để nhận Day kế tiếp!`);
                    return { el: null, stalled: false, cancelledByServer: true, reason: "cancelled_by_bridge" };
                }
            }

            const hasEndMarker = hasNewContent && (curText.includes("[HOÀN_TẤT_BÀI]") || curText.includes("<!-- END_OF_LESSON -->"));
            const isRefusalOrLimit = hasNewContent && (detectRefusalText(curText) || detectRateLimitText(curText));

            // 1. ƯU TIÊN SỐ 1: Đã xuất hiện thẻ đóng cuối bài [HOÀN_TẤT_BÀI]:
            //    - Nếu !generating -> thoát ngay sau 3.5s.
            //    - Kể cả nếu UI còn giữ một spinner/cờ phụ (generating === true), một khi đã in [HOÀN_TẤT_BÀI] VÀ chữ đứng im hoàn toàn >= 5.5s thì trả bài NGAY LẬP TỨC (tránh ngâm oan 4–7 phút)!
            if (hasEndMarker) {
                const fastMarkerWait = stableOverride || (generating ? 5500 : 3500);
                if ((now - stableSince) >= fastMarkerWait) {
                    return { el: lastEl || el, stalled: false, reason: "end_marker" };
                }
            }

            // 2. Nếu AI đang suy nghĩ đầu bài (lastLen === 0 và generating === true), TUYỆT ĐỐI KHÔNG cắt ngang!
            //    Chỉ báo kẹt khi !generating và không có chữ nào suốt stallNoStartMs (mặc định 120s).
            if (lastLen === 0 && !generating && (now - start) >= stallNoStartMs) {
                return { el: null, stalled: true, reason: `no_response_started_${Math.round(stallNoStartMs / 1000)}s` };
            }

            // 3. Phát hiện bài bị cắt cụt rất ngắn (< 400 ký tự) khi đã dừng hẳn suốt 60s -> đánh dấu kẹt để mở New Chat hỏi lại
            const isSuspiciouslyShort = (
                minExpectedChars > 0 &&
                lastLen > 0 &&
                lastLen < minExpectedChars &&
                !hasEndMarker &&
                !isRefusalOrLimit
            );
            if (isSuspiciouslyShort && !generating && (now - stableSince) >= stallShortMs) {
                return { el: lastEl || el, stalled: true, reason: `truncated_short_${lastLen}chars` };
            }

            // 4. Hoàn tất khi chữ đã dừng ổn định đủ lâu:
            //    - Nếu bài yêu cầu [HOÀN_TẤT_BÀI] mà chưa thấy thẻ đóng, chờ kiên nhẫn 40s+ phòng khi Gemini/Grok nghỉ suy luận giữa 2 phần code.
            //    - Nếu đã viết bài dài (> 400 ký tự) mà chữ đứng im tuyệt đối suốt 55s liên tục, tự chốt lượt kể cả khi còn cờ generating phụ.
            const baseStable = stableOverride || cfg.stableMs;
            const waitStable = (requiresFullLesson && !hasEndMarker && !isRefusalOrLimit && !stableOverride)
                ? Math.max(baseStable * 2.5, 40000)
                : (document.hidden && !stableOverride ? Math.max(baseStable, 20000) : baseStable);

            if (lastLen > 0 && !isSuspiciouslyShort && (now - stableSince) >= waitStable && !generating) {
                return { el: lastEl || el, stalled: false, reason: "stable" };
            }
            const postStreamIdleCapMs = stableOverride ? Math.max(stableOverride * 4, 3000) : 55000;
            if (lastLen > 0 && !isSuspiciouslyShort && (now - stableSince) >= postStreamIdleCapMs) {
                return { el: lastEl || el, stalled: false, reason: "post_stream_idle_complete" };
            }
            if (lastLen > 0 && !isSuspiciouslyShort && (now - stableSince) >= cfg.maxWaitMs && !generating) {
                return { el: lastEl || el, stalled: false, reason: "max_stable_wait" };
            }
        }

        const finalEl = lastEl || getLastResponseElement(platform);
        const finalLen = finalEl ? (finalEl.innerText || "").trim().length : 0;
        const isShortAtEnd = minExpectedChars > 0 && finalLen < minExpectedChars;
        return {
            el: finalEl,
            stalled: (finalLen === 0 || isShortAtEnd),
            reason: finalLen === 0 ? "max_total_timeout_empty" : (isShortAtEnd ? `max_total_timeout_short_${finalLen}` : "max_total_timeout")
        };
    }

    async function executeBridgeJobAttempt(job, plat, forceNewChat, budgetMs) {
        if (isAIGenerating()) {
            clickStopGeneratingButton();
            await delay(750);
        }
        if (forceNewChat) {
            const ncRes = await openNewChatForBridge(plat);
            if (ncRes && ncRes.reloaded) {
                // Tab vừa chủ động điều hướng sạch về /u/9/app -> thoát êm để sau reload worker tự requeue & chạy ngay trên trang trắng!
                return { ok: false, retryable: false, error: "stopped", reason: "reloading_clean_chat" };
            }
            if (!ncRes || !ncRes.ok) {
                appLog("⚠ Không click được nút New Chat — thử tiếp tục với ô nhập hiện tại.");
            }
        }

        let inputEl = null;
        for (let attempt = 1; attempt <= 8; attempt++) {
            _cachedInput = null;
            _cachedSendBtn = null;
            inputEl = findChatInput();
            if (inputEl) break;
            await delay(1200);
            if (!bridgeRunning) return { ok: false, error: "stopped" };
        }
        if (!inputEl) {
            return { ok: false, retryable: true, error: "no_input_element", reason: "no_input_element" };
        }

        const prevCount = getResponseElementCount(plat);
        const prevLastEl = getLastResponseElement(plat);
        const prevLen = prevLastEl ? (prevLastEl.innerText || "").trim().length : 0;
        // Chỉ chạy snapshotBeforeSend (querySelectorAll('*')) cho Copilot legacy; các trang Gemini/Grok/ChatGPT/Claude đã có selector riêng -> tiết kiệm hàng vạn node DOM mỗi bài!
        const snapshot = (plat === "copilot") ? snapshotBeforeSend() : null;

        const sendRes = await sendPromptAndVerify(inputEl, job.prompt || "", plat, prevCount);
        if (!sendRes.ok) {
            if (sendRes.rateLimited || sendRes.reason === "rate_limited_banner") {
                return { ok: true, html: "", text: "", respEl: null, refusal: false, rateLimited: true, stalled: false, reason: "rate_limited" };
            }
            return { ok: false, retryable: sendRes.reason !== "stopped" && sendRes.reason !== "auth_required", error: sendRes.reason || "send_failed", reason: sendRes.reason || "send_failed" };
        }

        const waitRes = await waitForBridgeResponse(plat, prevCount, prevLastEl, prevLen, job, budgetMs);
        if (!bridgeRunning || waitRes.reason === "stopped") {
            return { ok: false, retryable: false, error: "stopped" };
        }
        if (waitRes.cancelledByServer) {
            return { ok: false, retryable: false, cancelledByServer: true, error: "cancelled_by_bridge", reason: "cancelled_by_bridge" };
        }

        const respEl = waitRes.el;
        const text = respEl ? extractRichMarkdownFromElement(respEl) : "";
        // Chỉ trích raw HTML khi chưa bóc tách đủ Markdown (< 200 ký tự) để cắt giảm 70% dung lượng chuỗi qua IPC!
        const html = (text && text.length >= 200) ? "" : (respEl ? capHtml(respEl.innerHTML) : (snapshot ? extractDeltaContent(snapshot) : ""));
        const refusal = detectRefusalText(text);
        const rateLimited = detectRateLimitText(text);
        const errContent = !refusal && !rateLimited && (text ? isErrorContent(text) : isErrorContent(html));

        if (refusal || rateLimited) {
            return { ok: true, html, text, respEl, refusal, rateLimited, stalled: false, reason: refusal ? "refusal" : "rate_limited" };
        }
        if (waitRes.stalled || errContent || (!text && !html)) {
            return {
                ok: false,
                retryable: true,
                html,
                text,
                respEl,
                refusal: false,
                rateLimited: false,
                stalled: true,
                error: errContent ? "error_content" : (waitRes.reason || "empty_response"),
                reason: errContent ? "error_content" : (waitRes.reason || "empty_response")
            };
        }

        return { ok: true, html, text, respEl, refusal: false, rateLimited: false, stalled: false, reason: waitRes.reason };
    }

    async function postBridgeResult(job, payload) {
        const body = Object.assign({
            job_id: job.job_id,
            platform: currentPlatform,
            status: payload.error ? "error" : "ok"
        }, payload);
        for (let attempt = 1; attempt <= 4; attempt++) {
            try {
                const r = await bridgeApiFetch("/api/bridge/result", { method: "POST", body: JSON.stringify(body) });
                if (r.status === 200) return true;
                appLog(`⚠ Bridge POST result HTTP ${r.status} (lần ${attempt})`);
            } catch (e) {
                appLog(`⚠ Bridge POST result lỗi (lần ${attempt}): ${e.message}`);
            }
            await delay(1000 * attempt);
        }
        return false;
    }

    async function startAskCplBridgeWorker(cfg) {
        bridgePort = parseInt(cfg.port, 10) || 5688;
        bridgeToken = String(cfg.token || "").trim();
        bridgeForcedPlatform = cfg.platform || "auto";
        const plat = resolveBridgePlatform(bridgeForcedPlatform);
        if (!plat) {
            sendStatus("❌ Trang hiện tại không phải Web AI được hỗ trợ (Gemini/Grok/ChatGPT/Copilot/Claude/Perplexity/DeepSeek).");
            return;
        }
        currentPlatform = plat;
        if (bridgeRunning) return;
        bridgeRunning = true;
        bridgeInflightChars = 0;
        bridgeJobsSinceMemRefresh = 0;
        bridgePollCount = 0;
        bridgeLastError = "";
        bridgeLastHttpStatus = null;
        bridgeLastOkAt = 0;
        try {
            chrome.storage.local.set({
                askcpl_bridge_config: { port: bridgePort, token: bridgeToken, platform: bridgeForcedPlatform }
            });
        } catch (e) { }
        // Đăng ký vào MV3 Crash Watchdog (nhớ đúng link tài khoản /u/9/app?hl=vi&pageId=none)
        safeSendMessage({
            action: "bridge_session_register",
            port: bridgePort,
            token: bridgeToken,
            platform: plat,
            url: location.href
        });
        setupKeepAlive(true);
        appLog(`🔗 Bridge Worker khởi động trên [${plat}] -> 127.0.0.1:${bridgePort}`);
        sendStatus(`🟢 Đang đợi giao diện ${plat} khởi tạo hoàn tất trước khi nhận lệnh...`);

        // Chốt bảo vệ sau khi xả RAM / F5 trên máy đang nặng: chờ ô nhập thực sự gắn ổn định vào DOM (tối đa 18s)
        // trước khi kéo bài từ AskCpl, triệt tiêu hoàn toàn lỗi gửi hụt lúc trang vừa reload (như mốc Day 32 -> Day 33)!
        let stableBootInput = null;
        const bootWaitStart = Date.now();
        while (bridgeRunning && (Date.now() - bootWaitStart) < 18000) {
            if (document.hidden) {
                try { window.postMessage({ __askcplRafPulse: 1 }, "*"); } catch (e) { }
            }
            _cachedInput = null;
            const candidate = findChatInput();
            if (candidate && candidate.isConnected) {
                if (stableBootInput === candidate) break;
                stableBootInput = candidate;
            } else {
                stableBootInput = null;
            }
            await delay(650);
        }
        if (!bridgeRunning) {
            teardownKeepAlive();
            return;
        }
        sendStatus(`🟢 Đang đăng ký Bridge Worker (${plat}) -> 127.0.0.1:${bridgePort}...`);

        // Đăng ký worker ngay lập tức để AskCpl & Popup thấy Worker = 1 tức thì
        try {
            const reg = await bridgeApiFetch("/api/bridge/register", {
                method: "POST",
                body: JSON.stringify({
                    worker_id: bridgeWorkerId,
                    platform: plat,
                    tab_url: location.href.slice(0, 150)
                })
            });
            handleBridgeMemorySignals(reg && reg.data);
            if (reg.status === 401) {
                sendStatus("❌ Bridge từ chối Token (401) — hãy bấm 'Bật Bridge & Copy Token' trong AskCpl rồi dán lại!");
                bridgeRunning = false;
                teardownKeepAlive();
                return;
            }
            if (reg.status === 200) {
                appLog(`✅ Đăng ký Bridge Worker thành công (${plat}, via=${bridgeLastVia})`);
                sendStatus(`🟢 Bridge Worker đã kết nối thành công (${plat}) — đang chờ lệnh từ AskCpl...`);
            } else {
                appLog(`⚠ Đăng ký Bridge nhận HTTP ${reg.status}: ${JSON.stringify(reg.data || {}).slice(0, 120)}`);
                sendStatus(`⚠ Bridge trả HTTP ${reg.status} khi đăng ký (${bridgeLastVia}). Đang tiếp tục poll...`);
            }
        } catch (regErr) {
            appLog(`⚠ Chưa kết nối được tới Local Bridge (${regErr.message || regErr}) — sẽ tự thử lại mỗi 3s.`);
            sendStatus(`⚠ Chưa tới được 127.0.0.1:${bridgePort} (${regErr.message || "lỗi mạng"}). Hãy đảm bảo AskCpl đang mở...`);
        }

        let consecutiveNetErrors = 0;
        let announcedConnected = (bridgeLastOkAt > 0);
        while (bridgeRunning) {
            let job = null;
            try {
                bridgePollCount++;
                const q = `/api/bridge/next?platform=${encodeURIComponent(plat)}&worker_id=${encodeURIComponent(bridgeWorkerId)}&wait_ms=1800&tab_url=${encodeURIComponent(location.href.slice(0, 120))}`;
                const r = await bridgeApiFetch(q, { timeoutMs: 8000 });
                consecutiveNetErrors = 0;
                handleBridgeMemorySignals(r && r.data);
                if (r.status === 401) {
                    sendStatus("❌ Bridge từ chối Token (401) — hãy copy đúng X-AskCpl-Bridge Token từ app AskCpl.");
                    bridgeRunning = false;
                    break;
                }
                if (!announcedConnected && (r.status === 200 || r.status === 404)) {
                    announcedConnected = true;
                    appLog(`✅ Đã kết nối Local Bridge ổn định (poll #${bridgePollCount}, HTTP ${r.status}, via=${bridgeLastVia}).`);
                    sendStatus(`🟢 Đã kết nối AskCpl Bridge (${plat}) — sẵn sàng nhận lệnh!`);
                }
                if (r.status === 404) {
                    if (r.data && r.data.force_reload) {
                        triggerSelfHealReload(plat);
                        return;
                    }
                    const idlePollDelayMs = [350, 1200, 2500, 4000][bridgeThrottleLevel] || 350;
                    await delay(idlePollDelayMs);
                    continue;
                }
                if (r.status !== 200 || !r.data || !r.data.ok) {
                    appLog(`⚠ Poll #${bridgePollCount} nhận phản hồi bất thường HTTP ${r.status}: ${JSON.stringify(r.data || {}).slice(0, 120)}`);
                    await delay(2000);
                    continue;
                }
                job = r.data;
                bridgeCurrentJob = job;
                bridgeInflightChars = 0;
                notifyBridgeJobActive(true);
            } catch (e) {
                consecutiveNetErrors++;
                if (consecutiveNetErrors === 1 || consecutiveNetErrors % 3 === 0) {
                    appLog(`⚠ Poll #${bridgePollCount} lỗi (${consecutiveNetErrors} lần, via=${bridgeLastVia}): ${e && e.message ? e.message : e}`);
                    sendStatus(`⚠ Mất kết nối Local Bridge (${e && e.message ? e.message : e}) — tự thử lại...`);
                }
                await delay(2500);
                continue;
            }

            const t0 = Date.now();
            const jobTimeoutMs = Math.max(25000, ((Number(job.timeout_sec) || 420) - 10) * 1000);
            const allowNewChatRetry = (job.new_chat !== false);
            const maxAttempts = allowNewChatRetry ? 2 : 1;

            try {
                sendStatus(`⚡ Đang xử lý lệnh [${job.title || job.job_id}] trên ${plat}...`);
                let finalAttempt = null;

                const minRetryRemainMs = Math.min(25000, Math.max(10000, Math.floor(jobTimeoutMs * 0.2)));
                for (let attempt = 1; attempt <= maxAttempts; attempt++) {
                    if (!bridgeRunning) break;
                    const elapsed = Date.now() - t0;
                    const remaining = jobTimeoutMs - elapsed;
                    if (attempt > 1 && remaining < minRetryRemainMs) {
                        appLog(`⚠ Còn quá ít thời gian (${Math.round(remaining / 1000)}s) cho lệnh [${job.title || job.job_id}], trả về AskCpl để retry lượt mới.`);
                        break;
                    }
                    const useNewChat = (attempt > 1) ? true : (job.new_chat !== false);
                    const attemptBudget = (attempt === 1 && maxAttempts > 1)
                        ? Math.max(30000, Math.floor(remaining * 0.78))
                        : Math.max(20000, remaining);

                    finalAttempt = await executeBridgeJobAttempt(job, plat, useNewChat, attemptBudget);
                    if (!bridgeRunning) break;
                    if (finalAttempt.ok) break;

                    if (attempt < maxAttempts && finalAttempt.retryable) {
                        appLog(`🔄 [${job.title || job.job_id}] bị dừng/cụt (${finalAttempt.reason}) — tự động mở New Chat mới và hỏi lại (lần ${attempt + 1}/${maxAttempts})...`);
                        sendStatus(`🔄 [${job.title || job.job_id}] bị dừng/cụt — tự mở New Chat hỏi lại...`);
                        sendBridgeHeartbeat(plat, job.job_id, 0);
                        await delay(1500);
                        continue;
                    }
                    break;
                }

                if (!bridgeRunning) break;
                finalAttempt = finalAttempt || { ok: false, error: "empty_response", html: "", text: "" };
                if (finalAttempt.cancelledByServer) {
                    sendStatus(`🟢 Bridge sẵn sàng (${plat}) — vừa nhả lệnh cũ để nhận Day mới...`);
                    continue;
                }

                if (!finalAttempt.ok) {
                    appLog(`⚠ Bridge báo lỗi/kẹt [${job.title || job.job_id}]: ${finalAttempt.error} (${(finalAttempt.text || "").length} ký tự)`);
                    await postBridgeResult(job, {
                        html: finalAttempt.html || "",
                        markdown: finalAttempt.text || "",
                        images: [],
                        refusal_detected: false,
                        rate_limited: false,
                        error: finalAttempt.error || "stalled_response",
                        elapsed_ms: Date.now() - t0
                    });
                    sendStatus(`⚠ [${job.title || job.job_id}] lỗi (${finalAttempt.error}) — sẵn sàng nhận lệnh retry...`);
                    continue;
                }

                const hasDomImages = Boolean(finalAttempt.respEl && finalAttempt.respEl.querySelector && finalAttempt.respEl.querySelector("img"));
                const images = (job.want_images !== false && hasDomImages && !finalAttempt.refusal && !finalAttempt.rateLimited)
                    ? await collectAndFetchPageImages(finalAttempt.respEl, 4)
                    : [];

                appLog(`✅ Bridge xong [${job.title || job.job_id}]: ${finalAttempt.text.length} ký tự, ${images.length} ảnh (refusal=${finalAttempt.refusal}).`);
                await postBridgeResult(job, {
                    html: finalAttempt.html || "",
                    markdown: finalAttempt.text || "",
                    images,
                    refusal_detected: !!finalAttempt.refusal,
                    rate_limited: !!finalAttempt.rateLimited,
                    error: (!finalAttempt.text && !finalAttempt.html) ? "empty_response" : null,
                    elapsed_ms: Date.now() - t0
                });
                safeSendMessage({ action: "bridge_session_job_ok", url: location.href });
                sendStatus(`🟢 Bridge sẵn sàng (${plat}) — vừa xong ${job.title || job.job_id}`);

                // Xả RAM thông minh (v2.1.4):
                // Nhờ `New Chat` trong MAIN world (v2.1.3+) đã dọn sạch 100% DOM hội thoại về 0 phần tử sau MỖI bài
                // (giữ tiến trình Gemini thực tế chỉ ~45–80 MB sau hàng trăm bài!), TUYỆT ĐỐI KHÔNG tự ép reload
                // theo bộ đếm 20 bài khi `document.hidden === true` (nguyên nhân chính làm đứt mạch ở bài thứ 21 — Day 150!).
                // Khi đang chạy nền, chỉ reload nếu JS Heap thực tế phình vượt 700 MB; khi tab đang mở trước mắt thì xả nhẹ mỗi 25 bài hoặc Heap > 420 MB.
                bridgeJobsSinceMemRefresh++;
                const usedHeapMb = (typeof performance !== "undefined" && performance.memory && performance.memory.usedJSHeapSize)
                    ? (performance.memory.usedJSHeapSize / (1024 * 1024))
                    : 0;
                // Không bao giờ tự reload mù theo bộ đếm số bài (20 hay 25 bài) vì New Chat đã dọn sạch DOM hội thoại!
                // Chỉ tự tái chế tab nếu V8 JS Heap thực tế phình vượt 850 MB (hoặc > 550 MB khi máy đang báo thiếu RAM).
                const shouldRefreshNow = usedHeapMb > 850 || (bridgeLowMemoryMode && usedHeapMb > 550 && bridgeJobsSinceMemRefresh >= 12);
                if (shouldRefreshNow && bridgeRunning) {
                    bridgeJobsSinceMemRefresh = 0;
                    const cleanResetUrl = buildLocalAccountResetUrl(location.href, plat);
                    appLog(`🧹 Xả RAM an toàn (heap=${Math.round(usedHeapMb)}MB) — nạp sạch tab giữ nguyên tài khoản ${cleanResetUrl}...`);
                    bridgeRunning = false;
                    bridgeCurrentJob = null;
                    bridgeInflightChars = 0;
                    teardownKeepAlive();
                    sendRuntimeMessageWithTimeout({
                        action: "bridge_request_memory_refresh",
                        url: cleanResetUrl
                    }, 4000).catch(() => {
                        try {
                            chrome.storage.local.set({ askcpl_bridge_reload_flag: { active: true, ts: Date.now() } }, () => {
                                location.href = cleanResetUrl;
                            });
                        } catch (e) { }
                    });
                    return;
                }
            } catch (err) {
                await postBridgeResult(job, { error: String(err.message || err), elapsed_ms: Date.now() - t0 });
            } finally {
                bridgeCurrentJob = null;
                bridgeInflightChars = 0;
                notifyBridgeJobActive(false);
            }
        }

        notifyBridgeJobActive(false);
        teardownKeepAlive();
        sendStatus("⏹ Đã dừng Bridge Worker.");
    }

    function stopAskCplBridgeWorker() {
        bridgeRunning = false;
        bridgeCurrentJob = null;
        bridgeInflightChars = 0;
        bridgeJobsSinceMemRefresh = 0;
        notifyBridgeJobActive(false);
        safeSendMessage({ action: "bridge_session_stop" });
        try { chrome.storage.local.remove(["askcpl_bridge_config", "askcpl_bridge_reload_flag"]); } catch (e) { }
        teardownKeepAlive();
    }
})();
