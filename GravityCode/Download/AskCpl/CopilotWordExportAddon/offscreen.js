// offscreen.js — Giữ kết nối MV3 Service Worker sống 100% không bị bóp timer
// kể cả khi cửa sổ Chrome bị Minimize hoặc người dùng chuyển sang ứng dụng khác hàng giờ.
(function () {
    let anchorPort = null;

    function connectAnchor() {
        if (anchorPort || !(chrome.runtime && chrome.runtime.connect)) return;
        try {
            anchorPort = chrome.runtime.connect({ name: "askcpl-offscreen-anchor" });
            anchorPort.onDisconnect.addListener(() => {
                anchorPort = null;
                setTimeout(connectAnchor, 1000);
            });
        } catch (e) {
            anchorPort = null;
        }
    }

    connectAnchor();

    // Chủ động xoay vòng Port trước mốc 5 phút của Chromium và bắn nhịp tim 18s (< ngưỡng ngủ 30s của MV3 SW)
    setInterval(() => {
        if (!anchorPort) connectAnchor();
        try {
            if (anchorPort) anchorPort.postMessage({ type: "offscreen_ping", ts: Date.now() });
        } catch (e) {
            anchorPort = null;
        }
        try {
            chrome.runtime.sendMessage({ action: "offscreen_keepalive_tick", ts: Date.now() }).catch(() => {});
        } catch (e) {}
    }, 18000);

    setInterval(() => {
        if (anchorPort) {
            try { anchorPort.disconnect(); } catch (e) {}
            anchorPort = null;
            connectAnchor();
        }
    }, 240000);
})();
