// ============================================================
// raf_awake_main.js — Chạy ở world: "MAIN", run_at: "document_start" (v2.1.4)
// 1. Giữ nguyên getter ẩn thực tế (`realIsHidden`) cho nội bộ shim, nhưng trả
//    `document.hidden = false` & `document.visibilityState = "visible"` đối với
//    JS của trang (Angular/Wiz/Quill trên Gemini, Grok, ChatGPT...) để khi trang
//    bị reload ngầm sau >5 phút ẩn, framework KHÔNG hoãn khởi tạo nút Gửi!
//    (Không ảnh hưởng `document.hidden` của content_script.js ở Isolated World).
// 2. Kết hợp `MessageChannel` (miễn nhiễm IntensiveWakeUpThrottling 60s của
//    Chromium!) có giới hạn nhịp >=16ms với xung IPC `__askcplRafPulse` từ SW.
// ============================================================
(function () {
    if (window.__ASKCPL_RAF_SHIM_V3__) return;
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
            if (origHiddenGetter && origHiddenGetter()) return true;
            if (origVisGetter && origVisGetter() === "hidden") return true;
            return false;
        } catch (e) {
            return false;
        }
    }
    window.__ASKCPL_REAL_IS_HIDDEN__ = realIsHidden;

    // Ẩn trạng thái ngủ/che khuất đối với framework của trang web trong MAIN world
    try {
        Object.defineProperty(Document.prototype, "hidden", {
            configurable: true,
            enumerable: true,
            get: function () { return false; }
        });
        Object.defineProperty(Document.prototype, "visibilityState", {
            configurable: true,
            enumerable: true,
            get: function () { return "visible"; }
        });
        Object.defineProperty(Document.prototype, "webkitHidden", {
            configurable: true,
            enumerable: true,
            get: function () { return false; }
        });
        Object.defineProperty(Document.prototype, "webkitVisibilityState", {
            configurable: true,
            enumerable: true,
            get: function () { return "visible"; }
        });
    } catch (e) {}

    // Chặn sự kiện visibilitychange báo ẩn làm Gemini/Angular tạm dừng composer ở nền
    const blockHiddenVisibilityEvent = (ev) => {
        if (realIsHidden()) {
            try { ev.stopImmediatePropagation(); } catch (e) {}
        } else {
            flushHiddenRaf();
        }
    };
    document.addEventListener("visibilitychange", blockHiddenVisibilityEvent, true);
    window.addEventListener("visibilitychange", blockHiddenVisibilityEvent, true);

    const nativeRaf = window.requestAnimationFrame ? window.requestAnimationFrame.bind(window) : null;
    const nativeCancel = window.cancelAnimationFrame ? window.cancelAnimationFrame.bind(window) : null;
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

    function nowMs() {
        return (typeof performance !== "undefined" && performance.now) ? performance.now() : Date.now();
    }

    function flushHiddenRaf() {
        const now = nowMs();
        if ((now - lastFlushAt) >= 16) {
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

        // MessageChannel KHÔNG bị IntensiveWakeUpThrottling 60s bóp kể cả khi tab đã ẩn >5 phút!
        // Cho phép chuỗi tối đa 24 khung rAF liên tiếp (Angular earlyRead -> write -> mixedReadWrite -> Quill -> mở khóa nút Gửi)
        // chạy tức thì < 2ms qua MessageChannel, đồng thời khóa các spinner lặp vô tận sau 24 nhịp để CPU nghỉ 0%!
        const elapsedSinceFlush = nowMs() - lastFlushAt;
        if (elapsedSinceFlush >= 16) {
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
})();
