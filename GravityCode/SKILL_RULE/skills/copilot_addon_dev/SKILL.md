---
name: "chrome-ai-autochat-extractor-addon"
description: "Build or maintain Chrome/Edge Manifest V3 extensions that automate conversations with web AI assistants, extract replies, and export results. Use for content-script injection, CSP or download failures, chrome.storage limits, dropped IPC payloads, Unicode/Base64 corruption, session resume and crash recovery, minimized-tab throttling, multi-tab/profile collisions, false-positive scraped errors, CJK word counts, or large roadmap data freezing the popup."
---

# Hướng dẫn phát triển Addon Auto-Chat & Extract (mẫu: AskCpl)

Kỹ năng này cung cấp kiến thức nền tảng và tài liệu tham khảo về luồng hoạt động của dạng addon tự động lặp hội thoại với trợ lý AI trên web (Copilot, Gemini, ChatGPT, Claude...), trích xuất nội dung trả lời và xuất file. Áp dụng cho addon gốc `AskCpl` lẫn mọi bản fork/clone/addon mới xây trên cùng kiến trúc. Khi bảo trì hoặc phát triển tính năng mới cho loại addon này, hãy luôn tuân theo các quy ước và ghi nhớ các bẫy kỹ thuật dưới đây.

---

## 1. Cấu trúc Addon (Manifest V3)

| File | Vai trò |
|------|---------|
| `manifest.json` | Phân quyền (`downloads`, `storage`, `scripting`), Host Permission |
| `popup.html` & `popup.js` | Giao diện điều khiển — nạp Roadmap, gửi Start/Stop/Resume |
| `background.js` | Service Worker — xử lý `chrome.downloads` (CSP workaround) |
| `content_script.js` | "Bộ não" — DOM injection, điền prompt, thu thập kết quả |

---

## 2. Luồng hoạt động chính (State Machine)

1. **Khởi tạo**: Popup → `{ action: "start_loop", tabId }` → Content Script.
2. **State Memory**: `isRunning = true`, `currentTabId` → lưu vào `chrome.storage.local`.
3. **Run Day X**: `_runNextDayAttempt()` → tìm ô nhập → điền prompt → Enter/Click → `waitForResponseComplete()`.
4. **Trích xuất & Tải file**: HTML → gửi về `background.js` Base64 Data URI → `chrome.downloads.download()`.
5. **Chuyển ngày**: Tăng `currentDay` → cập nhật storage → reload nếu cần → tiếp tục loop.

---

## 3. QUY TẮC BẮT BUỘC KHI VIẾT CODE

### ⚠️ VÀNG — Mã hóa Base64 UTF-8 hai chiều
Khi lưu/đọc dữ liệu JSON qua Base64 có Unicode, dùng `TextEncoder` và `TextDecoder`. Không dùng `escape` hoặc `unescape` vì chúng đã lỗi thời.

```javascript
const bytesToBinary = (bytes) => {
  let binary = "";
  for (let index = 0; index < bytes.length; index += 0x8000) {
    binary += String.fromCharCode(...bytes.subarray(index, index + 0x8000));
  }
  return binary;
};

const encodeBase64Utf8 = (obj) =>
  btoa(bytesToBinary(new TextEncoder().encode(JSON.stringify(obj))));

const decodeBase64Utf8 = (encoded) => {
  const bytes = Uint8Array.from(atob(encoded), (char) => char.charCodeAt(0));
  return JSON.parse(new TextDecoder().decode(bytes));
};
```

**Hậu quả nếu encode/decode không đối xứng:** Chuỗi byte UTF-8 có thể bị hiểu nhầm thành Latin-1. Sau nhiều vòng Auto-Resume, dữ liệu bị nhân bản/phình to → IPC bị drop → addon treo.

### ⚠️ IPC (sendMessage) giới hạn kích thước payload
- `chrome.runtime.sendMessage` bị **drop im lặng** nếu payload quá lớn (~5-10MB).
- **Không bao giờ nhúng Roadmap Data** (3000 bài) vào payload.
- Luôn lưu vào `chrome.storage.local` key riêng (`roadmap_active`, `roadmap_{profile}`) rồi đọc trong Content Script.

### ⚠️ chrome.storage.local giới hạn 10MB/key
- Không lưu toàn bộ `addonConfigs` (bao gồm roadmap) vào 1 key duy nhất.
- Roadmap phải lưu tách biệt: `chrome.storage.local.set({ ['roadmap_' + profileName]: data })`.

---

## 4. LỖI KINH ĐIỂN & GIẢI PHÁP (Đã áp dụng)

### A. Edge không tạo thư mục khi tải file
- **Hiện tượng**: Edge bỏ qua tham số `filename` từ `data:` URI, đổ hết ra thư mục Downloads ngoài.
- **Giải pháp**: Dùng `chrome.downloads.onDeterminingFilename` trong `background.js`. Dùng `suggest({ filename: "thu_muc/file.html" })` để ép tên file.

### B. Vòng lặp vô tận sau Stop (Thread Leaking)
- **Hiện tượng**: Bấm Stop, trang vẫn tự chạy sau khi reload.
- **Giải pháp**: Ghi `isRunning = false` xuống `chrome.storage.local` khi Stop. Chèn `if (!isRunning) return 'stop';` tại **mọi điểm await** trong luồng chính.

### C. Multi-Tab xung đột (chung biến `runningState`)
- **Hiện tượng**: Tab B vô tình chạy cùng Tab A.
- **Giải pháp**: Lưu trạng thái theo Dictionary `runningStates[tabId]`. Tab chỉ Auto-Resume khi `get_tab_id` từ Background khớp với tabId lưu trong storage.

### D. Roadmap quá lớn → Popup treo + IPC Drop [GĐ 43/44]
- **Hiện tượng**: Load session.json → click Run → Addon không phản hồi, icon không lên.
- **Giải pháp**:
  - Strip `roadmapData` khỏi `sendMessage` payload.
  - Lưu roadmap vào key riêng `roadmap_active`.
  - `updateRoadmapPreview` chỉ hiển thị số bài, không `JSON.stringify` toàn bộ.
  - Content Script đọc roadmap từ storage (async) thay vì nhận qua IPC.

### E. Encoding Loop → file JSON phình to [GĐ 45]
- **Hiện tượng**: Sau nhiều ngày chạy, session.json phình từ 4MB lên 28-53MB. Nội dung xuất hiện ký tự lỗi "ÃÂÃÂ...".
- **Nguyên nhân**: Dữ liệu Unicode bị đọc như Latin-1, hoặc encode/decode không đối xứng.
- **Giải pháp**: Dùng cùng cặp `encodeBase64Utf8` / `decodeBase64Utf8` ở mọi điểm lưu và tải session.

### F. `isErrorContent` False Positive — Day 1503 bị reject [GĐ 46]
- **Hiện tượng**: Add-on kẹt mãi ở bài có số chứa mã lỗi HTTP (VD: Day **1503** chứa **503**).
- **Nguyên nhân**: `isErrorContent()` dùng `.includes('503')` → số `1503` bị nhận nhầm là lỗi 503.
- **Giải pháp**:
  1. **Length guard**: nếu `text.length > 400` → bypass kiểm tra (chắc chắn là bài giảng).
  2. **Word Boundary**: dùng regex `\b503\b` thay cho `.includes('503')`.

### G. `validateContent` False Reject với tiếng Nhật/Trung [GĐ 46]
- **Nguyên nhân**: Đếm số từ bằng `split(/\s+/)`. Tiếng Nhật/Trung không có khoảng trắng → 2000 ký tự = "1 từ" → spam filter kích hoạt sai.
- **Giải pháp**: Đổi sang tỷ lệ ký tự: `nameCharCount > text.length * 0.4`.

### H. Background Throttling — Chrome chậm khi bị ẩn [GĐ 47]
- **Hiện tượng**: Khi dùng app khác (Chrome bị ẩn/thu nhỏ), cả tiếng chưa xong 1 bài.
- **Nguyên nhân**: Chrome throttle `setTimeout` của tab bị ẩn. Silent Audio có thể bị block bởi Autoplay Policy sau reload → bị tắt ngầm → throttle kích hoạt.
- **Giải pháp (A+B)**:
  - **A — Audio Health Check**: `_audioHealthInterval` (5s) kiểm tra `_silentAudio.paused` → tự `play()` lại nếu bị tắt.
  - **B — Web Locks API**: `navigator.locks.request('askcpl_wakeLock', { mode: 'shared' }, () => new Promise(...))` — giữ lock suốt vòng lặp. Tab giữ lock sẽ không bị Chrome/Edge đưa vào trạng thái ngủ/frozen.

---

## 5. KIẾN TRÚC KEEPALIVE (chống Chrome throttle)

```
setupKeepAlive()
  ├── _silentAudio (loop=true, volume=0.01)    ← phát audio im lặng
  ├── _audioHealthInterval (5s)                ← restart audio nếu bị tắt [GĐ47-A]
  ├── _wakeLockAbort (Web Locks API)           ← giữ lock chặn throttle [GĐ47-B]
  ├── _keepAliveInterval (20s)                 ← ping background Service Worker
  └── _heartbeatInterval (15s)                 ← cập nhật timestamp cho popup

teardownKeepAlive()
  ├── pause + removeAttribute('src') _silentAudio
  ├── clearInterval _audioHealthInterval
  ├── _wakeLockAbort._resolve() + .abort()     ← giải phóng lock
  ├── clearInterval _keepAliveInterval
  └── clearInterval _heartbeatInterval
```

---

## 6. TÍNH NĂNG NÂNG CAO

| Tính năng | Mô tả |
|-----------|-------|
| **Auto-Summarizer** | Hỏi AI secondary prompt tóm tắt < 20 từ sau mỗi bài. Xây dựng `historySummaries`. |
| **Multi-Step Interrogation** | Hỏi sâu chủ đề đến khi đủ `targetCount`. Lưu vào `topicMemory`. |
| **Roadmap Injection** | Nạp danh sách bài từ `.md` (cú pháp `## Day X`), tạo mục lục `index.html`. |
| **Multi-Platform** | Hỗ trợ Gemini (`message-content`), Copilot (`.ac-textBlock`), ChatGPT (`div.markdown`). |
| **Tab Binding** | Mỗi tab AI chạy lộ trình riêng song song. Trạng thái lưu theo `runningStates[tabId]`. |
| **Auto End Day** | Tự tính ngày kết thúc từ số bài trong Roadmap nếu không nhập `endDay`. |

---

## 7. Ghi chú phạm vi

Skill này chỉ chứa kiến thức kỹ thuật (cấu trúc addon, bẫy code, giải pháp đã kiểm chứng) — áp dụng chung cho mọi addon cùng dạng pattern. Quy trình làm việc (đọc log trước, xin duyệt plan, verify sau khi sửa...) được quản lý tập trung trong `AGENTS.md` / `GEMINI.md` ở cấp workspace/global, không lặp lại ở đây để tránh 2 nguồn quy tắc lệch nhau theo thời gian.

---

## 8. KỸ THUẬT NÂNG CAO — Bài học từ phân tích extension myfaveTT (19/07/2026)

### I. Header Hijacking — Mượn chữ ký xác thực của chính trình duyệt

**Bối cảnh:** API có cơ chế chống bot phức tạp (token động, cookie, chữ ký như X-Bogus). Không thể tự tạo token hợp lệ từ bên ngoài.

**Ý tưởng:** Thay vì tự tạo token → để trình duyệt tạo token khi người dùng lướt web bình thường → intercept header đó rồi tái sử dụng.

```javascript
// background.js (service worker):
chrome.webRequest.onSendHeaders.addListener(
  function(details) {
    const { requestHeaders, url } = details;
    const ch = new BroadcastChannel("mychannel");
    ch.postMessage({ type: "HEADERS_INTERCEPTED", payload: { requestHeaders, url } });
    ch.close();
  },
  { urls: ["https://api.target.com/endpoint/*"] },
  ["requestHeaders"]
);
```

**Lưu ý:** Khai báo `"webRequest"` trong `permissions` và URL pattern trong `host_permissions`. Token có thời hạn — cần logic re-intercept.

---

### J. BroadcastChannel Collision — Xung đột kênh khi fork extension

**Hiện tượng:** Fork extension + load cả 2 bản → một bản bị block ngay khi khởi động với thông báo *"already running in another tab"*.

**Nguyên nhân:** `BroadcastChannel("tenkenh")` hoạt động trên **toàn bộ trình duyệt**. 2 extension dùng chung tên → handshake khởi động bị phản hồi bởi extension kia → block nhau.

**Giải pháp:** Khi fork, đổi tên kênh sang tên độc nhất, **đồng bộ ở TẤT CẢ các file** (background.js, content_script.js, relay script):
```javascript
// Bản gốc:  new BroadcastChannel("myfaveTT")
// Bản fork: new BroadcastChannel("mycustomFaveTT")
```

---

### K. Iframe `src` — Đường dẫn tương đối bị resolve sai origin

**Hiện tượng:** `iframe.src = "ui_offline/index.html"` → iframe trắng, không load được file.

**Nguyên nhân:** Script chạy trong context trang host (VD: `tiktok.com`) → resolve thành `tiktok.com/ui_offline/index.html` → 404.

**Giải pháp:** Dùng `chrome.runtime.getURL()`:
```javascript
// SAI:
iframe.src = "ui_offline/index.html";

// ĐÚNG:
iframe.src = chrome.runtime.getURL("ui_offline/index.html");
// → chrome-extension://[id]/ui_offline/index.html
```

File phải được khai báo trong `web_accessible_resources` của `manifest.json`.

---

### L. Fork Extension Offline — Checklist tách bản gốc thành bản Standalone

```
1. TẢI SOURCE:    Tải CRX → tìm ZIP magic bytes (PK\x03\x04) → giải nén
2. PHÂN TÍCH:     Đọc manifest.json → Grep tất cả https:// → liệt kê phụ thuộc
3. XÓA KEY:       Xóa trường "key" trong manifest → Chrome tạo ID mới, không ghi đè bản gốc
4. ĐỔI CHANNEL:   Đổi tên BroadcastChannel sang tên độc nhất
5. CÀO UI:        Scrape HTML/CSS/JS từ server UI về thư mục ui_offline/
6. SỬA LOADER:    iframe.src = chrome.runtime.getURL("ui_offline/index.html")
7. MANIFEST:      Thêm "ui_offline/*" vào web_accessible_resources
8. BYPASS AUTH:   Tìm biến kiểm soát xác thực → set = true khi khởi tạo
9. UNLOCK CAP:    Tìm hàm giới hạn số lượng → tăng lên 9999999
10. VERIFY:       Load unpacked → kiểm tra chạy song song với bản gốc
```

```python
import urllib.request, zipfile, io, os

def download_crx(ext_id, out_dir):
    url = (f"https://clients2.google.com/service/update2/crx"
           f"?response=redirect&prodversion=114.0"
           f"&x=id%3D{ext_id}%26uc")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as r:
        crx = r.read()
    start = crx.find(b'PK\x03\x04')  # ZIP magic bytes
    with zipfile.ZipFile(io.BytesIO(crx[start:])) as z:
        z.extractall(out_dir)
```

---

### M. Bơm Script Trực Tiếp Vào MAIN World Bằng MV3 (Bypass CSP)

**Bối cảnh:** Trong MV3, khi muốn ghi đè các hàm native (như `window.fetch`, `document.execCommand`...) hoặc chui ra khỏi Isolated World của Content Script, cách cũ là chèn thẻ `<script>` vào DOM. Nhưng cách này thường bị chặn bởi CSP (Content Security Policy) của trang đích.

**Giải pháp (Từ HangMauIntramart):** Sử dụng API `chrome.scripting.executeScript` với cờ `world: 'MAIN'`. Điều này cho phép Extension bơm trực tiếp hàm JavaScript vào ngữ cảnh của trang đích mà không cần can thiệp DOM hay lo ngại CSP.

```javascript
// background.js:
async function executeMainScript(tabId, delaySeconds) {
    await chrome.scripting.executeScript({
        target: { tabId: tabId, frameIds: [0] },
        world: 'MAIN',  // <-- QUAN TRỌNG: Chạy thẳng vào context của trang
        func: getInjectedAutomationCode,
        args: [delaySeconds || 5]
    });
}

function getInjectedAutomationCode(delaySeconds) {
    // Đoạn mã này có toàn quyền truy cập window.* của trang web gốc
    window.__my_custom_flag = true;
    const originalFetch = window.fetch;
    // ... Override native APIs thoải mái ...
}
```

---

### N. Chống Throttle Khi Chuyển Tab/Minimized Bằng AudioContext (Silent Oscillator)

**Bối cảnh:** Chromium bóp (throttle) các hàm như `setTimeout` và `setInterval` khi tab không còn active (minimized, chuyển ứng dụng khác). Điều này làm các luồng tự động chạy ngầm bị delay nặng.

**Giải pháp (Từ HangMauIntramart):** Sử dụng Web Audio API để giữ tab hoạt động hết công suất. Bằng cách tạo ra một luồng âm thanh "im lặng" (gain = 0), trình duyệt sẽ ưu tiên tab này và không throttle nó.

```javascript
function keepTabAwake() {
    try {
        const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        const oscillator = audioCtx.createOscillator();
        const gainNode = audioCtx.createGain();
        gainNode.gain.value = 0; // Mute hoàn toàn (Im lặng)
        oscillator.connect(gainNode);
        gainNode.connect(audioCtx.destination);
        oscillator.start();
        console.log('🔊 Đã bật khiên chống ngủ gật cho Tab (Chạy nền 100% công lực)');
    } catch(e) {
        console.log('Không thể bật chống ngủ gật: ' + e.message);
    }
}
```
**Lưu ý:** `AudioContext` thường yêu cầu tương tác (User Gesture) từ người dùng trước khi được phép phát tiếng, nên gọi hàm này sau khi người dùng click một nút (ví dụ: nút Start). Có thể kết hợp cùng Web Locks API (`navigator.locks`) để tạo thành lớp bảo vệ kép.

---

### O. Bảo Toàn Trạng Thái Script Khi Frame Con Tải Lại (Top-Window Injection)

**Bối cảnh:** Đối với các hệ thống doanh nghiệp (như Intramart) sử dụng thẻ `<frameset>` lồng nhau phức tạp. Nếu dùng cấu hình `all_frames: true` trong `manifest.json` để nhúng `content_script.js` vào frame con (vd: `IM_MAIN`), mỗi khi frame này chuyển trang hoặc tải lại dữ liệu, script sẽ bị trình duyệt "khai tử" (killed), làm đứt gãy hoàn toàn luồng tự động hóa đang chạy dở.

**Giải pháp (Từ HangMauIntramart):** 
1. Ép Script CHỈ khởi chạy và lưu trạng thái ở cửa sổ gốc (Top Window) bằng điều kiện `if (window === window.top)`. Top Window hiếm khi bị reload nên trạng thái vòng lặp được bảo toàn.
2. Từ Top Window, dùng hàm đệ quy duyệt qua mảng `window.frames` để mò vào tận Frame con cần thao tác. Nhờ cơ chế cùng nguồn gốc (Same-Origin), code từ Top Frame có thể thao tác DOM của Sub-Frame dễ dàng.

```javascript
// content_script.js
if (window === window.top) {
    console.log("Khởi chạy ở Top Window, an toàn không lo bị reload.");
    
    // Hàm đệ quy xuyên thấu các lớp frame
    function getMainFrame() {
        let foundFrame = null;
        function collectFrames(win) {
            if (win.name === 'IM_MAIN') foundFrame = win;
            if (foundFrame || !win.frames) return;
            for (let i = 0; i < win.frames.length; i++) {
                try { collectFrames(win.frames[i]); } catch(e) {}
            }
        }
        collectFrames(window);
        return foundFrame;
    }

    // Vòng lặp hoặc thao tác logic đặt ở Top Window
    setInterval(() => {
        const frame = getMainFrame();
        if (frame && frame.document.readyState === 'complete') {
            // Thao tác DOM an toàn vào frame con
            const table = frame.document.getElementById('list_table');
            if (table) console.log("Tìm thấy bảng dữ liệu!");
        }
    }, 1000);
}
```
---

## 9. BÀI HỌC 2026-08-19 — Fix "Addon hay dừng & đứng" (CopilotWordExportAddon)

Những nguyên nhân khiến addon vòng lặp tự động bị dừng/đứng lặng lẽ (không crash, không lỗi hiển thị):

### P. maxFollowUp mặc định quá lớn → 1 ngày kẹt hàng giờ
- **Nguyên nhân**: `maxFollowUp = 999` + vòng `while (!isCompleted && followUpCount < maxFollowUp)` — nếu AI cứ trả lời nội dung bổ sung mà không nói "Đã đầy đủ", addon hỏi bồi tới 999 lần, mỗi lần chờ tới 10 phút.
- **Giải pháp**: mặc định 3 + **cap dung lượng tổng** `fullDayHtml` (~3MB) — `fullDayHtml` còn phình vô hạn gây treo tab & IPC drop khi gửi download. Log phân biệt rõ lý do dừng: "vượt dung lượng" vs "đạt giới hạn lần".

### Q. Roadmap nhúng trong IPC payload → sendMessage drop im lặng
- **Nguyên nhân**: Dù đã strip roadmapData khỏi session, vẫn còn sót trong: payload `start_loop` (popup.js), `buildConfigFromUI` (lưu vào addonConfigs >10MB/key), và `saveSession()` (session.json). Roadmap hàng nghìn bài (~MB) → `chrome.runtime.sendMessage`/`tabs.sendMessage` drop im lặng → **bấm Start không có gì xảy ra** / session.json không bao giờ tải được.
- **Giải pháp**: roadmapData CHỈ nằm trong `chrome.storage.local` (`roadmap_active` / `roadmap_{profile}`). Content Script đọc từ storage, không nhận qua IPC. Khi load session file → fallback đọc roadmap từ storage.

### R. Vòng retry vô hạn khi AI lỗi liên tục
- **Nguyên nhân**: `while(isRunning){ retry++; ... }` không giới hạn — AI lỗi 503/rate-limit liên tục → retry vô hạn, mỗi lần chờ 10 phút → tưởng như "đứng" ở 1 ngày.
- **Giải pháp**: `MAX_RETRIES = 5` → thất bại đủ 5 lần thì **bỏ qua ngày** (lưu session, nhảy ngày kế tiếp) kèm log rõ.

### S. Ngưỡng stall quá nhạy → false-positive retry với AI chậm stream
- **Nguyên nhân**: `checkStable15s` coi kẹt khi chữ không tăng trong 60s — nhưng Copilot có thể mất >60s trước khi stream token đầu (đang xếp hàng) → bị tưởng kẹt → retry lại từ đầu → ngày không bao giờ xong.
- **Giải pháp**: 60s→**120s** + chỉ coi kẹt khi `!isAIGenerating()` (không có stop-generating button / loading indicator). Nếu UI còn báo generating → cho phép chờ tiếp.

### T. Vòng reload vô hạn khi nút New Chat không tìm thấy
- **Nguyên nhân**: `waitForNewChatReady` timeout 30s → `location.reload()` → resume → lại timeout → reload... vô hạn nếu nút New Chat không xuất hiện.
- **Giải pháp**: (1) kiểm tra kết quả `clickNewChat()` — fail thì thử lần 2 sau 10s, vẫn fail thì **dừng hẳn** với log; (2) `waitForNewChatReady` giới hạn **3 lần reload** (biến đếm trong storage) rồi dừng; reset bộ đếm khi 1 ngày thành công.

### U. MAX_TOTAL chờ phản hồi quá dài
- **Nguyên nhân**: `MAX_TOTAL = 600000` (10 phút) — mỗi lần retry chết chậm.
- **Giải pháp**: giảm xuống **240000** (4 phút) — retry nhanh, ít thời gian "đứng".

**Kinh nghiệm chung**: Với loop dài hạn, mọi vòng lặp (follow-up, retry, reload, chờ phản hồi) đều phải có 2 lớp chặn: **giới hạn số lần** + **giới hạn thời gian/dung lượng**. Kiểm tra kết quả trả về của mọi thao tác DOM quan trọng (click, input) thay vì giả định thành công. Không bao giờ đưa dữ liệu lớn (~MB) qua IPC — chỉ qua chrome.storage.local.

---

## 10. BÀI HỌC 2026-11-24 — Kiến Trúc Local Bridge 0-API (MV3), Chạy Nền Không Focus & Tự Cứu New Chat

Khi chuyển từ vòng lặp độc lập trong Extension sang kiến trúc **Local HTTP Bridge 0-API** (`Python Desktop 127.0.0.1:5688` ↔ `MV3 Service Worker` ↔ `Content Script` trên Gemini/Grok/ChatGPT), những lỗi sản xuất sau đã xảy ra trên Chrome thật và cần áp dụng thành chuẩn bắt buộc:

### V. Trang HTTPS gọi thẳng `http://127.0.0.1` bị Mixed Content / PNA chặn → Bắt buộc Proxy qua MV3 Service Worker
- **Triệu chứng**: Content script chạy trên `https://gemini.google.com` gọi `fetch("http://127.0.0.1:5688/...")` nhận `TypeError: Failed to fetch` (Mixed Content / Private Network Access / CSP của trang AI).
- **Giải pháp**:
  1. Thêm `"http://127.0.0.1:5688/*"` và `"http://localhost:5688/*"` vào `host_permissions` trong `manifest.json`.
  2. Server local phải trả header `Access-Control-Allow-Private-Network: true` cùng CORS headers.
  3. Mọi request Bridge đi qua `background.js` (`action: "bridge_api_fetch"`) với **allowlist URL chặt** (`/^http:\/\/(?:127\.0\.0\.1|localhost):\d+\/api\/bridge\//i`), `AbortController` timeout cứng (8s), và bên `content_script.js` bọc `chrome.runtime.sendMessage` bằng **callback + timeout cứng 10s** (`sendRuntimeMessageWithTimeout`) để không bao giờ treo promise vô hạn.
  4. **Lỗ hổng rò kênh MV3**: Ở cuối `chrome.runtime.onMessage.addListener` trong `background.js`, **PHẢI `return false`** cho các tin nhắn không gửi `sendResponse` (như `add_log`, `update_status`), KHÔNG `return true` đại trà — nếu không, Chrome treo mở kênh IPC rồi tự hủy listener.
  5. Bọc toàn bộ `content_script.js` trong **IIFE Guard** (`if (window.__ASKCPL_CS_LOADED__) return; window.__ASKCPL_CS_LOADED__ = true;`) để `popup.js` có thể tự `chrome.scripting.executeScript` khi tab chưa kịp inject (tránh lỗi `Identifier already declared`).

### W. Chrome Profile giữ Cache Service Worker cũ (`sw_timeout_5s` / `sw_message_timeout_10000ms`)
- **Triệu chứng**: Code `background.js` mới đã đúng, chạy 100% ở Edge/Profile mới, nhưng trên Chrome Profile từng cài bản cũ, bấm Reload Extension vẫn bị `SW Proxy: sw_timeout_5s` dù server cổng 5688 sống.
- **Nguyên nhân thật**: File `Secure Preferences` của Chrome Profile còn dính `service_worker_registration_info: { version: "1.0" }` cũ chưa được hủy đăng ký; nút Reload không xóa cache đăng ký SW này.
- **Giải pháp**:
  1. Tăng `"version"` trong `manifest.json` mỗi khi đổi lớn ở `background.js`.
  2. Cung cấp nút **Chẩn đoán 3 tầng** trong Popup (Tầng 1: Bridge Health, Tầng 2: SW Proxy `ping`, Tầng 3: Content Script `via`/`pollCount`/`lastHttpStatus`/`lastError`) để khoanh vùng đúng lỗi tại SW trong 1 giây.
  3. Hướng dẫn người dùng **Gỡ (Remove) → Tải tiện ích đã giải nén (Load unpacked)** lại thư mục Extension và F5 tab AI (cấp phát lại registration sạch ngay lập tức).

### X. Chạy nền / không focus Chrome làm hỏng nhập liệu Quill, đứng render Gemini & rớt Worker TTL
- **Triệu chứng thực tế (Day 3–8)**: Khi để Chrome ở trước thì Day 1–2 đạt >20.000 ký tự đầy đủ; nhưng ngay khi không giữ Chrome active, Day 3–4 bị cắt cụt ở 85–111 ký tự đầu tiên, rồi Day 5–8 dính `addon_timeout_240s` liên tiếp với `provider: "any"`.
- **4 nguyên nhân phối hợp & cách trị dứt điểm**:
  1. **Worker hết hạn giữa chừng**: `WORKER_TTL_SECONDS = 35s` quá ngắn trong khi AI viết 1 bài mất 60–180s mà `waitForBridgeResponse` không gửi heartbeat. **Fix**: Tăng `WORKER_TTL_SECONDS = 95s` và bắn `POST /api/bridge/heartbeat` mỗi **15s** suốt quá trình chờ (kèm `tab_hidden`, `chars_so_far`).
  2. **Chrome Intensive Wake-Up Throttling (1 timer/phút ở tab nền)**: `<audio>` data URI dễ bị Autoplay Policy chặn. **Fix 3 lớp**: (a) `AudioContext` Silent Oscillator (`1 Hz`, `gain = 0.00001`, tự `resume()` trên `pointerdown`/`keydown`), (b) Web Locks API (`navigator.locks`), (c) **MV3 Long-Lived Port (`chrome.runtime.connect`) + `chrome.alarms` 30s** từ `background.js` bắn `alarm_tick` đánh thức content script (alarm của SW không bị renderer timer-throttling bóp!).
  3. **`document.execCommand('insertText')` thất bại khi Chrome mất focus**: Khi cửa sổ khác đè lên Chrome, `execCommand` trả `false`; fallback `el.textContent = value` làm hỏng `<p>` / `.ql-blank` của Quill trên Gemini nên nút Gửi không bật. **Fix**: Kiểm tra `document.hasFocus()` + độ dài chữ sau điền; khi không focus thì tạo các thẻ `<p>` DOM chuẩn Quill + gỡ class `ql-blank` + fallback `ClipboardEvent('paste')` bằng `DataTransfer` + bắn đủ `beforeinput`/`input`/`change`/`keyup` lên cả editor lẫn `rich-textarea`, sau đó xác minh ô nhập đã xóa sạch hoặc AI bắt đầu sinh mới tính là gửi thành công.
  4. **Ẩn tab làm dừng `requestAnimationFrame` + nhận diện DOM tiếng Việt thiếu**:
     - `isAIGenerating()` phải bắt đủ nhãn nút dừng tiếng Việt/Anh của Gemini (`"Dừng câu trả lời"`, `"Stop response"`, `"Dừng phản hồi"`, `mat-progress-spinner`, `[aria-busy="true"]`).
     - `clickNewChat()` phải khớp cả `"Cuộc trò chuyện mới"`, `a[href^="/app?"]`, và biết bấm mở sidebar menu nếu cửa sổ hẹp làm ẩn nút New Chat.
     - Không phụ thuộc cứng `el.offsetParent !== null` (dùng helper `isElementUsable(el)` kiểm tra `isConnected` + `getComputedStyle` `display/visibility/opacity` + `!disabled`).
     - Khi `document.hidden === true` và chữ đứng yên >35s → gọi `bridge_wake_tab` (`chrome.tabs.update(tabId, { active: true })` chỉ kích hoạt tab trong Chrome, không cướp focus ứng dụng Windows khác).

### Y. Tự Mở New Chat & Hỏi Lại Khi Dừng/Cụt + Chốt Chờ Worker (Wait-for-Worker Guard)
- **Nguyên tắc chống lưu bài cụt & chạy tuột hàng loạt**:
  1. **Không bao giờ chấp nhận bài cụt làm kết quả thành công**: Khi prompt yêu cầu bài đầy đủ (có `[HOÀN_TẤT_BÀI]`) mà phản hồi dừng ở `< 400` ký tự (và không phải refusal/rate-limit) hoặc không có token nào sau 55s → đánh dấu `stalled` ngay trong Bridge Worker và **tự bấm New Chat mới để hỏi lại** (tối đa 2 lần/job).
  2. **Retry cấp Transport (Python)**: Khi `AITransport` chỉ có 1 nền tảng kết nối (vd chỉ mở Gemini) mà gặp `addon_timeout_*`, `stalled_*`, `empty_web_response`, hoặc sau continuation bài vẫn cụt `< 400` ký tự → tự động mở **New Chat mới (`new_chat=True`)** hỏi lại (tối đa `max_new_chat_retries = 2`), không retry refusal trên cùng nền tảng.
  3. **Chốt chờ Worker (`Wait-for-Worker Guard`)**: Trước khi đẩy lệnh, nếu `connected_platforms()` rỗng → chờ Worker kết nối (`wait_for_worker`) thay vì đẩy mù rồi chờ timeout 240s. Nếu ở vòng lặp khóa học (`auto_ai_worker.py`) bị mất Worker hoặc 2 Day liên tiếp timeout → **tự động tạm dừng sạch** (không ghi hàng loạt bản ghi lỗi giả cho các Day sau), chờ Worker sống lại rồi chạy tiếp đúng Day bị dừng.
  4. **Khuyến nghị vận hành thực tế**: Để chạy dài hàng trăm Day không bị Chromium dừng `requestAnimationFrame`, nên để tab Gemini ở **1 cửa sổ Chrome riêng không thu nhỏ xuống taskbar** (có thể kéo nhỏ hoặc để phía sau cửa sổ làm việc khác).

### Z. Tự Phục Hồi Tab Crash (`Aw, Snap! Out of Memory`) Qua MV3 Watchdog, Giữ Đúng Multi-Account `/u/<N>/` & Xả RAM Định Kỳ
- **Triệu chứng thực tế**: Chạy hàng chục bài dài trên Gemini Angular SPA tích tụ RAM >2–4 GB → tab văng **`Aw, Snap! Error code: Out of Memory`**. Toàn bộ `content_script.js` bị Chrome khai tử lập tức (không thể chạy `pagehide` hay `location.reload()` trong tab). Ngoài ra, nếu điều hướng về `https://gemini.google.com/app`, Google tự chuyển về **tài khoản đầu tiên (`/u/0/`)** thay vì tài khoản người dùng đang chọn (`/u/9/`).
- **Giải pháp chuẩn MV3**:
  1. **Thêm quyền `"tabs"`** trong `manifest.json` để Service Worker (`background.js`) đọc `tab.url`, kiểm tra `chrome.tabs.get` và gọi `chrome.tabs.update(tabId, { url })`.
  2. **Giữ đúng tiền tố Multi-Account & Query (`buildAccountPreservingResetUrl`)**:
     - `https://gemini.google.com/u/9/app/5aefe70df44297a5?hl=vi&pageId=none` → **`https://gemini.google.com/u/9/app?hl=vi&pageId=none`** (giữ nguyên `/u/9/` và `?hl=vi&pageId=none`, bỏ mã chat cũ phình RAM để mở chat sạch đúng tài khoản #9; hỗ trợ cả `/u/<N>/gem/<gemId>`).
     - `clickNewChat()` tuyệt đối không click `a[href="/app"]` trần khi `location.pathname` đang mang `/u/<N>/`.
  3. **Crash Watchdog 2 lớp trong `background.js`**:
     - Lưu phiên đang chạy vào `chrome.storage.local` (`askcpl_bridge_tabs[tabId]`). Phân biệt rạch ròi **Crash** vs **User dừng/đóng tab** qua `bridge_session_stop` và `chrome.tabs.onRemoved`.
     - **Lớp 1 (Tức thì ~2.5s)**: `port.onDisconnect` → `chrome.tabs.get(tabId)` + ping `get_bridge_status` → nếu nhận `Receiving end does not exist` → gọi `chrome.tabs.update(tabId, { url: resetUrl })` để tạo tiến trình renderer mới sạch RAM đúng tài khoản `/u/<N>/` → bắt `chrome.tabs.onUpdated (status === "complete")` → tự inject (nếu cần) & khởi động lại `start_bridge_worker`.
     - **Lớp 2 (Dự phòng 30s)**: `chrome.alarms.onAlarm` rà `askcpl_bridge_tabs` (cứu tab ngay cả khi SW từng ngủ trước khi crash).
     - **Chống vòng lặp crash**: Giới hạn tối đa **5 lần phục hồi / 15 phút** kèm backoff (`1.5s → 4s → 8s → 12s → 18s`), tự reset bộ đếm khi có bài hoàn thành (`bridge_session_job_ok`).
  4. **Xả RAM chủ động (Preventive Memory Refresh)**: Sau mỗi **8 bài hoàn thành** (lúc rảnh giữa 2 bài, không tính vào quota crash), tự điều hướng sạch về `resetUrl` (`/u/<N>/app?hl=vi&pageId=none`) và tự bật lại Bridge Worker để ngăn OOM từ gốc.
  5. **Trích xuất DOM giữ Markdown (`extractRichMarkdownFromElement`)**: Không dùng `respEl.innerText` trần (vì làm mất dấu rào ```` ```mermaid ```` / ```` ```python ```` và HTML comment `<!-- SECTION:... -->`); hãy đi cây DOM chuyển `<code-block>` / `<pre><code>` về fenced Markdown chuẩn và bảo toàn comment `SECTION:*`.

### AA. Triệt Tiêu Lệch Pha Python ↔ Addon (`cancel_current`), Chặn Continuation Rác & Tự Nối Lại 3 Tầng (F5 + Sticky `v2.0.3`)
- **4 điểm nghẽn thực chiến và chuẩn khắc phục (`v2.0.3`)**:
  1. **Lệch pha timeout Python vs Addon gây "mù worker" 2–3 phút**: Khi Python hủy/timeout lệnh viết nối ở 150s nhưng Addon vẫn ôm lệnh cũ tới 240–300s (không poll `/api/bridge/next`), Day kế tiếp tưởng mất kết nối (`no_web_worker`). **Fix**: Khi Python gọi `cancel_job(job_id)` / `cancel_all()`, Bridge ghi nhận vào `_cancelled_jobs` và trả `cancel_current: true` ngay trong phản hồi `POST /api/bridge/heartbeat` (mỗi 10s). Content script thấy `cancelCurrent === true` lập tức bấm nút Stop Generating, hủy chờ lệnh cũ và quay về vòng poll `/api/bridge/next` trong ≤10s!
  2. **Không gửi lệnh viết nối (`continuation`) trên mẩu cụt lỗi (`< 1500` ký tự)**: Nếu AI bị khựng tab nền chỉ nhả 100–300 ký tự đầu tiên mà thiếu `[HOÀN_TẤT_BÀI]`, gửi 2 lượt viết nối trong cùng chat hỏng chỉ tốn thêm 3–4 phút vô ích. **Fix**: Chỉ chạy continuation khi phần 1 đã dài `>= min_continuation_chars` (`1500` ký tự); nếu ngắn hơn thì nhảy thẳng sang mở **New Chat mới** hỏi lại. Đồng thời neo độ dài tối ưu 1 lượt (`~2.200–3.500 từ` / `10.000–15.000 ký tự`) trong prompt Web Addon để Gemini hoàn thành gọn trước trần ~18.000 ký tự/lượt.
  3. **Tránh Double-Reload Race khi bấm F5**: Khi user bấm F5, `port.onDisconnect` kích hoạt `checkAndRecoverBridgeTab` sau 2.5s trong khi trang mới vừa load xong nhưng chưa kịp chạy timer auto-start (`running: false, entry.recovering: false`). Trong `checkAndRecoverBridgeTab`, hễ `get_bridge_status` trả `{ ok: true, running: false }` thì gọi `startWorkerOnRecoveredTab` bật ngay tại chỗ (bỏ điều kiện `&& entry.recovering`) để không bao giờ reload chồng lần 2.
  4. **Tự động nối lại 3 tầng (`askcpl_bridge_sticky` + Persisted Bridge Token)**:
     - App Python lưu bền vững `bridge_token` trong `settings.json` qua các lần tắt/mở.
     - Addon lưu `askcpl_bridge_sticky` (`enabled`, `port`, `token`, `byPlatform`) khi đăng ký phiên và chỉ tắt khi user chủ động bấm **⏹ Dừng Bridge** (`bridge_session_stop`).
     - Khi bất kỳ tab AI nào tải xong: Tầng 1 kiểm tra cờ reload chủ đích → Tầng 2 kiểm tra `askcpl_bridge_tabs[tabId]` (cùng tab vừa F5) → Tầng 3 gọi `bridge_should_sticky_autostart` (chỉ tự bật khi chưa có tab nào khác cùng nền tảng đang chạy `running: true`, tránh cướp tab cá nhân thứ 2). Nhờ đó F5, mở tab mới hay khởi động lại Chrome đều tự nối lại Bridge trong ~1.5s mà không cần mở Popup!
  5. **Cảnh báo quyền mới khi nâng cấp Unpacked Extension**: Khi thêm quyền mới (`"alarms"`, `"tabs"`) vào `manifest.json`, Chrome hiện nút **`Action required`** góc phải thanh công cụ và giữ SW cũ (`2.0.0`) cho tới khi user bấm chấp nhận quyền hoặc bấm **Reload (↻)** trong `chrome://extensions`.

### AB. Chống DOM Sanitizer Xóa Mất Thẻ Mục, Xử Lý Toán Học KaTeX Kép & Nối Đuôi Thông Minh (`v2.0.4`)
- **3 bẫy trích xuất thực tế trên Gemini Web / ChatGPT / Claude & giải pháp dứt điểm**:
  1. **DOM Sanitizer xóa sạch HTML comment `<!-- SECTION:... -->`**: Mọi comment HTML viết ngoài code block đều bị Gemini/ChatGPT gỡ khỏi DOM trước khi render, khiến toàn bộ bài học gom thành 1 cục `core`, mất tiêu đề phân mục và rỗng `Glossary` / `VISUAL_QUERIES`. **Fix**: Luôn dùng **Visible Bracket Heading** bền vững qua mọi DOM sanitizer: `## [SECTION:SUMMARY] Tóm tắt & Mục tiêu`, `## [SECTION:VISUAL_QUERIES] ...` (parser hỗ trợ song song cả `[SECTION:...]` lẫn `<!-- SECTION:... -->` cũ). Đồng thời đặt `VISUAL_QUERIES` **ngay đầu bài sau `SUMMARY`** để dù cuối bài chạm trần token vẫn bảo toàn 100% từ khóa ảnh.
  2. **KaTeX trên Gemini DOM nhân đôi & vỡ dòng (`16\n=\n2\n4\n16=2\n4`)**: Gemini render song song `.katex-mathml` và `.katex-html` (tách từng ký tự vào các `<span>`). Trong `extractRichMarkdownFromElement`, phải bắt `.katex` / `math-inline` / `math-block` **trước** bộ lọc `aria-hidden`, ưu tiên trích xuất `<annotation encoding="application/x-tex">` (trả về `$16 = 2^4$` gọn 1 dòng) và bỏ qua `.katex-mathml` rời. Với dữ liệu cũ đã lỡ lưu dạng vỡ dòng, dùng bộ khử trùng hai nửa `compact(left) == compact(right)` (`clean_broken_katex_artifacts`) để gộp sạch không ảnh hưởng văn xuôi.
  3. **Smart Tail Continuation Repair cho bài dài bị cụt đuôi (`>= 3.000` ký tự)**: Khi chạy bù bài đã hoàn chỉnh 90–95% (VD 18.000 ký tự chỉ thiếu vài dòng cuối + `[HOÀN_TẤT_BÀI]`), không xóa trắng làm lại từ đầu mà gửi 1 lệnh nối đuôi độc lập kèm ~520 ký tự cuối (`standalone_new_chat=True`) rồi ghép bằng `dedup_merge`.

### AC. Chống Đứng Tiến Trình Khi Tắt Màn Hình / Khóa Máy (`Win+L`) / Treo Qua Đêm (`v2.0.5`)
- **Nguyên nhân gốc rễ (đã kiểm chứng trên Windows `VIDEOIDLE = 120s`)**:
  - Dù máy cắm sạc đặt `Sleep = Never`, chỉ sau 2 phút không đụng chuột Windows tự tắt tín hiệu màn hình (`GUID_CONSOLE_DISPLAY_STATE = 0`). Lúc đó `NativeWindowOcclusionTrackerWin` của Chrome lập tức đánh dấu **mọi cửa sổ Chrome là `OCCLUDED` (`document.hidden = true`)** → (1) Gemini Angular SPA khóa `window.requestAnimationFrame` về **0 FPS** làm đông cứng chữ giữa chừng; (2) Sau 5 phút, `IntensiveWakeUpThrottling` bóp mọi `window.setTimeout` trong Content Script xuống **60s/lần** khiến 6 bước `delay()` mất 360s (> timeout 240s); (3) Chrome Memory Saver có thể discard tab; (4) Windows 11 bật EcoQoS bóp tiến trình nền.
- **Bộ giáp 5 tầng bắt buộc cho chạy treo máy hàng trăm bài (`v2.0.5`)**:
  1. **Quyền `"power"` + `autoDiscardable: false` trong MV3 `background.js`**: Gọi `chrome.power.requestKeepAwake("display")` khi có phiên Bridge hoạt động (tự `releaseKeepAwake()` ngay khi dừng) và đặt `chrome.tabs.update(tabId, { autoDiscardable: false })` chống Chrome Memory Saver xả tab. Người dùng vẫn tắt nút nguồn màn hình rời hoặc hạ độ sáng thoải mái mà Chrome không bị tính là `occluded`.
  2. **Ủy quyền `delay(ms)` qua Service Worker (`action: "sw_delay"`) khi `document.hidden === true`**: Timer của MV3 Service Worker không bao giờ bị renderer `IntensiveWakeUpThrottling` bóp 60s, nên kể cả khi chủ động khóa máy `Win+L` các bước `delay(1500)` vẫn thức dậy đúng 1.5s.
  3. **Shim `window.requestAnimationFrame` trong `world: "MAIN"` khi `document.hidden === true`**: Khi tab hiển thị bình thường dùng 100% `nativeRaf`; chỉ khi `document.hidden === true` mới fallback sang `setTimeout(cb, 50)` để Angular/Gemini vẫn đổ chữ ra DOM mượt mà lúc khóa màn hình.
  4. **`WindowsPowerGuard` trong Python (`SetThreadExecutionState` trên luồng riêng + tắt EcoQoS)**: Giữ `ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED` làm mới mỗi 45s trên cùng 1 OS thread (vì Win32 `SetThreadExecutionState` tính theo từng thread!) kèm tắt `ProcessPowerThrottling` (`EcoQoS`), và luôn giải phóng `ES_CONTINUOUS` trong khối `finally`.
  5. **Tự hồi sinh ban đêm (`force_reload` trước khi dừng)**: Khi 2 Day liên tiếp bị timeout mà Worker vẫn kết nối, Python bắn cờ `force_reload: true` qua Bridge để nạp sạch lại `/u/<N>/app?hl=vi&pageId=none`, chờ 15s xả nghẽn rồi chạy tiếp; chỉ tạm dừng nếu đã reload cứu tab mà vẫn lỗi liên tiếp 4 lần.

### AD. Cạm Bẫy Cờ Tĩnh `window.__MY_CS_LOADED__ = true` Chặn Tự Tiêm Lại Sau Khi Reload Extension (`v2.0.6`)
- **Triệu chứng thực tế**: Người dùng có sẵn tab `https://gemini.google.com/u/9/app?hl=vi&pageId=none`, vào `chrome://extensions` bấm **Reload (↻)** tiện ích rồi mở Popup bấm bật → báo lỗi `❌ Không tiêm được script vào tab (...). Hãy tải lại tab AI (F5) rồi thử lại.` dù `chrome.scripting.executeScript` không hề ném lỗi quyền!
- **Nguyên nhân thật trong Isolated World của Chromium**:
  - Cùng một Extension ID dùng chung 1 đối tượng `window` của Isolated World trên tab đang mở.
  - Khi bấm Reload Extension, Chrome hủy `chrome.runtime` của bản cũ (`chrome.runtime.id` trở thành `undefined`), **nhưng biến `window.__ASKCPL_CS_LOADED__ = true` của bản cũ vẫn tồn tại trên `window`**!
  - Khi `popup.js` gọi `executeScript({ files: ['content_script.js'] })`, file mới chạy tới `if (window.__ASKCPL_CS_LOADED__) return;` liền thoát sớm, không đăng ký `onMessage` mới → lệnh `sendMessage` ngay sau đó văng `Receiving end does not exist`!
- **Giải pháp chuẩn 3 lớp (`v2.0.6`)**:
  1. **Context-Alive Guard + Orphan Teardown**: Không bao giờ dùng boolean tĩnh! Lưu closure `window.__ASKCPL_CS_IS_ALIVE__ = () => Boolean(chrome?.runtime?.id)` kèm `window.__ASKCPL_CS_TEARDOWN__()`. Nếu bản cũ còn sống → chống nạp trùng; nếu bản cũ mất context → gọi teardown dọn sạch timer cũ rồi cho phép bản mới khởi tạo đè ngay lập tức mà **không cần F5 tab**!
  2. **Auto-Reattach trên `onInstalled` / SW Startup**: Khi Service Worker vừa reload/khởi động, tự quét các tab AI đang mở và tiêm lại `content_script.js` ngay trong nền.
  3. **3-Step `ensureContentScriptReady` trong Popup**: (1) Ping `get_bridge_status` → (2) `executeScript` tại chỗ → (3) Nếu tab đang bị `Aw, Snap!` crash hoặc `discarded`, tự động gọi `chrome.tabs.update(tab.id, { url: accountSafeUrl })` chờ `complete` rồi bật luôn trong 1 cú click.

### AE. Chống Nghẽn 100% Khi Tab AI Không Được Chọn (`tab.active === false`) & Hỗ Trợ AI Suy Nghĩ Sâu (`v2.0.7`)
- **4 nguyên nhân phối hợp gây nghẽn `max_total_timeout_empty (0 ký tự)` / `send_not_triggered` khi chuyển sang tab khác**:
  1. **Race Condition giữa `New Chat` SPA và ô nhập cũ + Lỗi nhận diện "gửi giả" (`!inputEl.isConnected`)**: Ở tab ẩn (`document.hidden === true`), Angular Router của Gemini mất `1.8s–3.5s` để hủy `<rich-textarea>` cũ và dựng `<rich-textarea>` mới. Nếu chỉ kiểm tra `getInputTextLength(inp) === 0` thì sẽ chộp nhầm ô nhập cũ (vốn đang rỗng); 0.5s sau Angular hủy node cũ làm `!inputEl.isConnected === true` → hàm kiểm tra gửi tưởng nhầm đã gửi thành công và ngồi chờ trên trang trắng suốt 4–7 phút!
  2. **Điền `innerHTML` từ Isolated World bị Quill 2 / Angular / ProseMirror bỏ qua khi `document.hasFocus() === false`**: Sửa DOM thô không cập nhật state nội bộ trong `MAIN` world nên nút `send-button` giữ `aria-disabled="true"`.
  3. **`window.setTimeout` trong `rAF` shim & `delay(<250ms)` bị `IntensiveWakeUpThrottling` kẹp 60s/lần** sau 5 phút không chọn tab; cơ chế `bridge_wake_tab` cũ lại tự ý giật chuyển tab của người dùng.
  4. **Các mô hình suy luận sâu (Gemini Thinking / Deep Research, Grok Think)** cần `60s–120s` ở trạng thái `Thinking...` (`0` ký tự đầu ra) và `3–8 phút` để viết bài dài — ngưỡng tĩnh 55s / 240s dễ cắt ngang câu trả lời hợp lệ.
- **Kiến trúc chuẩn 5 trụ cột (`v2.0.7`)**:
  1. **Bơm Prompt & Bấm Gửi trực tiếp trong `world: "MAIN"` (`bridge_main_world_fill_and_send`)**: Service Worker gọi `chrome.scripting.executeScript({ target: { tabId }, world: "MAIN" })` ưu tiên Quill API / `ClipboardEvent('paste')` với `DataTransfer('text/plain', promptText)` / `execCommand` / native prototype setter, chờ trên **timer không bị throttle của Service Worker** cho tới khi nút `send-button` mở khóa rồi `.click()` ngay trong `MAIN` world.
  2. **Rào chắn `New Chat` 2 nhịp & Xác minh gửi thật**: Chỉ coi New Chat sẵn sàng khi phản hồi cũ đã về `0` (hoặc đổi khỏi URL chat con) **và** node `findChatInput()` giữ nguyên cùng 1 tham chiếu sống (`inp1 === inp2 && inp2.isConnected`) qua 2 nhịp liên tiếp. Tuyệt đối **không dùng `!inputEl.isConnected`** làm bằng chứng gửi; chỉ xác nhận khi tăng `<user-query>`, `isAIGenerating() === true`, tăng khối phản hồi, hoặc cùng 1 node input sống đã rỗng bền vững (nếu SPA remount giữa chừng thì tự điền lại vào node mới).
  3. **Xung IPC `raf_pulse` V2 + `sw_delay` toàn phần (Không giật tab)**: Mở `sw_delay` cho **mọi `waitMs > 0`** khi `document.hidden === true`; trong lúc có job đang chạy, `background.js` bắn xung `raf_pulse` mỗi `220ms` qua `Port` sang `window.postMessage` (chạy trên **Unthrottled IPC Task Queue** của Blink, tự ngắt 0% CPU khi nghỉ), xóa bỏ hoàn toàn lệnh giật tab `bridge_wake_tab`.
  4. **Đánh thức Long-Poll tức thì (`wait_ms=1800`, `< 25ms`) + Gia hạn động theo Heartbeat suy nghĩ (`generating=True`)**: Server `AskCplBridge` dùng `threading.Condition` nhả `/api/bridge/next` ngay khoảnh khắc `push_job()` (~20ms); nhận diện đủ `model-thoughts[aria-busy="true"]` / Grok Think (nâng ngưỡng chờ token đầu lên `120s`, nghỉ giữa bài `40s+` khi chưa có `[HOÀN_TẤT_BÀI]`), và tự động gia hạn rolling lease trong `submit_and_wait()` lên tới `420s–840s` chừng nào worker còn báo `generating=True` hoặc `chars_so_far` tăng; lưu `bridgeWorkerId` trong `sessionStorage` để tự requeue nếu tab reload giữa chừng.
  5. **Popup nhận diện Tab Worker chạy ngầm**: Khi mở Popup ở một tab bất kỳ, tự tra `askcpl_bridge_tabs` hiển thị trạng thái live của tab AI đang chạy ngầm.
  6. **Chống Dương Tính Giả `isAIGenerating()` Trên DOM Gemini & Ưu Tiên Thoát Ngay Theo `[HOÀN_TẤT_BÀI]` (`v2.0.8`)**:
     - **Bẫy thực tế**: Trên `gemini.google.com`, thẻ `.stop-icon` (nằm trong wrapper `opacity: 0` ở trạng thái nghỉ), `mat-progress-spinner` và các class chứa chuỗi `streaming` vẫn nằm vĩnh viễn trong DOM Angular sau khi Gemini viết xong (`offsetParent !== null` vẫn `true`), làm `isAIGenerating()` trả `true` mãi mãi và giữ mỗi bài tới hết sạch `maxTotalMs` (`240s–450s`) dù chữ đã xong từ phút thứ 1.5!
     - **Giải pháp kép**: (a) Dùng `isElementVisiblyRendered(el, requireBox)` duyệt ngược tối đa 7 cấp cha kiểm tra `opacity > 0.02`, `visibility !== "hidden"`, `transform !== "scale(0)"` + `getBoundingClientRect() >= 4x4` và loại bỏ `.stop-icon` rời / `[class*="streaming"]`; (b) Khi nội dung mới **đã xuất hiện `[HOÀN_TẤT_BÀI]`** và đứng yên `>= 3.5s–5.5s`, **trả bài ngay lập tức bất kể cờ `generating`** (giảm thời gian từ 4–7 phút xuống ~1.5 phút/bài mà vẫn giữ nguyên 100% thời gian chờ sâu khi `lastLen === 0` lúc AI đang Thinking!).

### AF. Chế Độ Siêu Nhẹ Chống Crash Cho Máy RAM 8GB & Chốt Chờ Hydrate Sau Khi Xả RAM (`v2.0.9`)
- **Bối cảnh thực tế (Máy 7.34 GB RAM khả dụng, chạy song song pipeline nặng khác còn < 700 MB RAM trống)**:
  - Tab Gemini tích tụ 8 hội thoại dài (~24.000 ký tự/bài) dễ vượt 1 GB RAM gây văng Crashpad `.dmp` (`Aw, Snap! Out of Memory`); mặt khác ngay sau khi reload xả RAM trên máy đang swap nặng, Angular/Quill mất `4–8 giây` mới dựng xong `.ql-editor` nên nếu kéo bài ngay sau `1.2s` sẽ bị gửi hụt liên hoàn (`max_total_timeout_empty`).
- **5 kỹ thuật tối ưu RAM & I/O bắt buộc (`v2.0.9`)**:
  1. **Tắt `snapshotBeforeSend()` (`querySelectorAll('*')`)** trên mọi nền tảng đã có selector phản hồi riêng (Gemini/Grok/ChatGPT/Claude/DeepSeek/Perplexity) → bỏ hoàn toàn việc gắn `dataset` lên hàng vạn thẻ DOM mỗi bài.
  2. **Tắt `AudioContext` + `<audio>` WAV loop trong chế độ Bridge**: vì Service Worker đã giữ nhịp qua `sw_delay` + `chrome.alarms` + `chrome.power` + IPC `raf_pulse`, bỏ hẳn luồng Audio Renderer giúp tiết kiệm bộ nhớ trình duyệt.
  3. **Cắt 95% I/O LevelDB `popup_logs` & giảm 70% tải IPC**: gom ghi `popup_logs` tối đa `10s/lần` (giữ tối đa `60` dòng) và không gửi `raw_html` qua IPC khi đã trích xuất đủ `markdown` (`>= 200` ký tự); phía Python đọc kiểm định & xuất Offline Studio theo kiểu cuốn chiếu từng bài (`lesson_loader` + `gc.collect()`), không nạp cả trăm bài vào RAM cùng lúc.
  4. **Xả RAM sớm mỗi `4 bài` (`BRIDGE_MEM_REFRESH_EVERY = 4`) + Cổng chờ Hydrate Ô Nhập (`Boot Hydration Gate`)**: Trước khi gọi `/api/bridge/register` và kéo bài mới sau khi reload, `startAskCplBridgeWorker` bắt buộc chờ tới khi `findChatInput()` gắn ổn định qua 2 nhịp liên tiếp (tối đa `18s`), triệt tiêu hoàn toàn lỗi gửi hụt trên máy tải nặng.

### AG. Diệt Tận Gốc `werkzeug` 10MB `MemoryError` & Điều Tiết Đệm RAM Hệ Thống + Trình Duyệt (`>= 520 MB`) (`v2.1.0`)
- **Triệu chứng thực tế trên CMD khi máy tải 93% RAM (`~500 MB` trống)**:
  1. `werkzeug\serving.py`, line 356, in `execute`: `data = self.rfile.read(10_000_000) -> MemoryError` văng liên hoàn mỗi khi socket còn dữ liệu chưa đọc hết (polling ngắt giữa chừng, lỗi 401 hoặc keep-alive).
  2. `[*] Starting Exercise Server on http://192.168.43.52:5678 -> The requested address is not valid in its context` do `settings.json` lưu cứng IP Wi-Fi cũ và khởi chạy Flask server ngay lúc mở app dù người dùng không mở tab đó.
  3. `check_and_install_packages()` dùng `__import__(mod)` khiến `PyMuPDF (fitz)` (~65 MB), `Flask/Werkzeug` (~35 MB) và `google-genai` bị nạp cưỡng bức vào RAM ngay từ giây đầu tiên kèm cảnh báo `fitz` deprecated.
- **Kiến trúc chuẩn 4 tầng giữ máy siêu nhẹ & luôn chừa đệm `>= 520 MB` RAM (`v2.1.0`)**:
  1. **Zero-Werkzeug Local HTTP Bridge (`http.server.ThreadingHTTPServer` + đọc từng khối `64 KB`)**: Bỏ hoàn toàn `Flask/Werkzeug` khỏi Bridge `:5688`. Đọc `rfile` theo từng mảng nhỏ `65.536 bytes` (`64 KB`) kèm `Connection: close` và giới hạn trần `MAX_CONTENT_LENGTH` → **triệt tiêu vĩnh viễn lỗi cấp phát mảng liền kề 10 MB gây `MemoryError`** và giảm ~35–40 MB RAM nền.
  2. **Kiểm tra thư viện bằng `importlib.util.find_spec()` + Lazy Server + IP Fallback**: Không bao giờ gọi `__import__()` khi chỉ kiểm tra cài đặt gói; chỉ khởi động server phụ (`exercise_server`) khi người dùng thực sự bấm sang tab tương ứng, đồng thời thử `socket.bind((host, 0))` trước — nếu IP LAN cũ không còn hiệu lực thì tự động fallback về `127.0.0.1`.
  3. **`SystemMemoryGovernor` bằng Win32 API 64-bit thuần (`ctypes` `GlobalMemoryStatusEx` + `K32GetProcessMemoryInfo` + `SetProcessWorkingSetSize(-1, -1, -1)`)**: Không cần cài `psutil`; bắt buộc khai báo `GetCurrentProcess.restype = ctypes.c_void_p` trên Windows 64-bit để HANDLE giả `-1` (`0xFFFFFFFFFFFFFFFF`) không bị cắt cụt về 32-bit! Tự động thu gọn Working Set sau khi khởi tạo UI và mỗi 2 bài học. Trước mỗi bài mới, tính cả phần phình bộ nhớ dự kiến của tab Chrome/Edge (`+220 MB`) để đảm bảo luôn còn đệm an toàn `>= 520 MB` (trên Windows 11 có Standby Cache, giới hạn chờ vật lý tối đa `45s` nếu Commit Charge vẫn dư `>= 1000 MB`, và khóa chặt tới `240s` nếu Commit Charge xuống `< 600 MB`).
  4. **Phối hợp xả RAM hai chiều Python ↔ Chrome/Edge (`discard_idle_tabs` + chu kỳ xả DOM `2 bài`)**: Khi bộ nhớ vào vùng `tight`/`critical`, Bridge gắn cờ `low_memory: true` và `discard_idle_tabs: true` trong phản hồi `/api/bridge/{register,heartbeat,next}`. Service Worker gọi `chrome.tabs.discard(tab.id)` để ngủ đông các tab web nền nhàn rỗi (**bảo vệ tuyệt đối** tab đang xem `tab.active`, tab ghim `pinned`, tab phát âm thanh `audible`, mọi tab AI và mọi tab Bridge Worker), đồng thời Content Script tự động hạ chu kỳ nạp sạch DOM (`BRIDGE_MEM_REFRESH_EVERY`) từ `4` xuống **`2 bài/lần`** (giữ nguyên URL `/u/<N>/...`).

### AH. Giảm Tốc Từ Từ 4 Cấp (Adaptive Backoff) & Tự Rã Băng `network.mojom.NetworkService` Của Chrome (`v2.1.1`)
- **Sự cố thực tế hiếm gặp trên Windows 11 khi cạn Commit Charge (`30.3 / 31.0 GB`)**:
  - Tiến trình phụ `chrome.exe --type=utility --utility-sub-type=network.mojom.NetworkService` (xử lý 100% kết nối mạng cho mọi tab **và** cả lệnh `fetch("http://127.0.0.1:5688/...")` của Extension!) bị hệ điều hành đẩy vào trạng thái **`100% luồng WaitReason = Suspended` (`0 MB` Working Set)**. Vì tiến trình chưa chết hẳn nên Chrome không tự khởi động lại nó → mọi tab xoay vòng mãi không vào được bất kỳ trang nào và Bridge mất liên lạc hoàn toàn.
- **Giải pháp kép phòng ngừa + tự cứu (`v2.1.1`)**:
  1. **Giảm tốc từ từ 4 nấc (`throttle_level = 0..3`) theo cả RAM vật lý lẫn Commit Charge**:
     - `0 (normal)`: RAM `>= 1100 MB` & Commit `>= 3000 MB` → nghỉ `1.5s`/bài, poll `350ms`, heartbeat `10s`, `raf_pulse` `220ms`, xả DOM mỗi `4 bài`.
     - `1 (warm)`: RAM `< 1100 MB` hoặc Commit `< 3000 MB` → nghỉ `4.5s`/bài, poll `1.2s`, heartbeat `12.5s`, `raf_pulse` `320ms`, xả DOM mỗi `3 bài`, gom rác Working Set Python sau mỗi bài.
     - `2 (tight)`: RAM `< 780 MB` hoặc Commit `< 1600 MB` → nghỉ `10s`/bài, poll `2.5s`, heartbeat `16s`, `raf_pulse` `480ms` (giảm ~60% áp lực lên `NetworkService` & IPC), ngủ đông tab nền nhàn rỗi và xả DOM mỗi `2 bài`.
     - `3 (critical)`: RAM `< 520 MB` hoặc Commit `< 900 MB` → tạm dừng giao bài mới chờ hồi đệm an toàn rồi nhả từ từ kèm nghỉ `15s`.
  2. **Tự rã băng `NetworkService` từ Python bằng Win32 API thuần (`check_and_heal_browser_network_service`)**:
     - Dùng `CreateToolhelp32Snapshot` + `NtQueryInformationProcess(ProcessCommandLineInformation=60)` + `NtQueryInformationThread(ThreadSuspendCount=35)` (quét trong `< 15ms`, không gọi PowerShell/WMI).
     - Chỉ khi phát hiện tiến trình `network.mojom.NetworkService` của `chrome.exe`/`msedge.exe` bị **`100%` luồng `Suspended`**, tự động gọi `ntdll.NtResumeProcess` để rã băng tại chỗ (và nếu vẫn kẹt cứng thì chỉ kết thúc riêng tiến trình phụ `NetworkService` để Chrome tự bật lại dịch vụ mạng mới trong `0.5s` mà không tắt trình duyệt hay mất tab).

### AI. Chống Liệt Nút Gửi `send_not_triggered` Sau Khi Reload Ngầm & Liên Kết Cố Định `chrome.offscreen` (`v2.1.2`)
- **Sự cố thực tế khi người dùng chuyển sang ứng dụng khác / Minimize Chrome (`Day 35..38` OK → `Day 39` `send_not_triggered`)**:
  1. **Reload lạnh SPA khi `document.hidden === true`**: 4 bài đầu chạy mượt nhờ nút **New Chat** chỉ xóa hội thoại mà giữ nguyên bộ khung Angular/Quill đã khởi tạo. Tới cuối bài thứ 4 (`[19:08:16]`), việc tự gọi `chrome.tabs.update` reload toàn trang trong lúc cửa sổ Chrome đang bị ứng dụng khác che khuất làm Gemini khởi động mới từ đầu khi `document.hidden === true`. Vì shim `rAF` trước đây tới giây thứ 7 mới tiêm vào, các callback `afterNextRender()` / `requestAnimationFrame` đầu đời của Angular bị nhốt cứng trong hàng đợi `rAF` gốc của Blink → ô nhập có chữ nhưng nút Gửi bị liệt hoàn toàn (`send_not_triggered`).
  2. **Đứt mạch Keep-Alive sau 5 phút ở nền**: `window.setInterval(20s)` bên trong Content Script bị `IntensiveWakeUpThrottling` bóp lên `60s` trong khi MV3 Service Worker ngủ sau `30s`, đồng thời Chrome tự ngắt `Port` mỗi `5 phút`.
- **Kiến trúc chuẩn 4 lớp bất tử khi chạy sau ứng dụng khác / Minimize (`v2.1.2`)**:
  1. **`raf_awake_main.js` khai báo `"world": "MAIN", "run_at": "document_start"` trong `manifest.json`**: Đón lõng `window.requestAnimationFrame` ngay từ mili-giây `0` trước cả khi trang kịp tải thẻ `<script>` đầu tiên (chạy nhanh `16ms` trong 25s đầu để Angular/Quill hydrate 100% nút Gửi kể cả khi cửa sổ đang `SW_MINIMIZE`).
  2. **Liên kết cố định chuẩn MV3 bằng `chrome.offscreen` (`offscreen.html` + `offscreen.js`)**: Tạo tài liệu Offscreen siêu nhẹ (`reasons: ["BLOBS"]`, tự đóng ngay khi dừng Bridge) bắn nhịp tim `18s` không bao giờ bị bóp timer và tự xoay vòng `Port` mỗi `240s` trước mốc cắt 5 phút của Chromium; Service Worker chủ động đẩy `sw_keepalive_ping` từ trên xuống tab và Content Script tự đồng bộ lại `job_state` ngay khi nối lại `Port`.
  3. **Ưu tiên `New Chat`, hoãn reload toàn trang khi `document.hidden === true`**: Vì `New Chat` đã dọn sạch DOM hội thoại về 0 phần tử, khi `document.hidden === true` nâng ngưỡng reload toàn trang lên `20 bài` (thay vì 2–4 bài).
  4. **Chống `ImportError` khi cập nhật nóng module Python (`importlib.reload`)**: Khi GUI `AskCpl.py` mở lâu giữ module cũ trong `sys.modules`, worker tự kiểm tra `hasattr` và `importlib.reload()` an toàn thay vì import cứng tên hàm mới.

### AJ. Chống Cộng Dồn Hội Thoại Khổng Lồ (Mega-Thread 400K Ký Tự) & Bóc Nhầm Bài Cũ Khi `New Chat` Ở Nền Bị Bỏ Qua (`v2.1.3`)
- **Sự cố thực tế từ chạy 16 bài Gemini liên tiếp ở nền (`Day 39 -> Day 55`)**:
  1. **Cộng dồn 16 bài vào chung 1 cuộc hội thoại (`addon_timeout_420s` ở Day 55)**: Khi tab Gemini chạy nền, `btn.click()` từ Isolated World vào `[data-test-id="new-chat-button"]` đôi khi bị Angular Router phớt lờ, nhưng `openNewChatForBridge` hết vòng chờ lại `return true` cho qua. Kết quả là cả 16 bài (~385.000 ký tự / >150.000 token) nằm chồng chất trong **cùng 1 hội thoại duy nhất** → thời gian Gemini suy nghĩ phình tuyến tính từ `2m13s` (Day 40) lên `6m20s` (Day 54) và nổ `addon_timeout_420s` ở Day 55, đồng thời DOM ôm 385K ký tự ngốn cạn RAM.
  2. **Bóc nhầm bài liền trước (Stale-DOM Copy)**: Khi hội thoại cũ còn nguyên (`prevElCount > 0`), biểu thức `len !== prevTextLen` bị kích hoạt giả khi DOM bài cũ dịch chuyển vài ký tự (kèm sẵn thẻ `[HOÀN_TẤT_BÀI]` của bài cũ!) → chộp nhầm bài ngày `N-1` lưu vào ngày `N` chỉ sau ~60s!
- **4 chốt khóa cứng vĩnh viễn (`v2.1.3`)**:
  1. **Click `New Chat` trong `world: "MAIN"` + Bấm `Stop` trước khi mở chat mới**: Đảm bảo sự kiện `PointerEvent` + `MouseEvent` + `.click()` chạy trực tiếp trong `MAIN` world và dừng ngay lượt sinh dở trước đó.
  2. **Rào chắn `0-History` bắt buộc trong `openNewChatForBridge`**: Sau `5s`, nếu `getResponseElementCount(platform) > 0` hoặc `getUserTurnCount(platform) > 0` (hoặc vẫn kẹt ở URL con `/app/<chat_id>`), **tuyệt đối không `return true` trên hội thoại bẩn** mà tự điều hướng sạch về URL tài khoản gốc (`/u/9/app?hl=vi&pageId=none`, requeue bài hiện tại qua `requeue_worker_inflight`), giữ **100% các bài chạy trên hội thoại trắng 0 lịch sử**.
  3. **Cấm đọc lại `prevLastEl` (`hasNewContent = len > 0 && (prevElCount === 0 || isNewNode)`)**: Khi `prevElCount > 0`, bắt buộc phải xuất hiện node phản hồi mới (`curCount > prevElCount` hoặc `el !== prevLastEl`), triệt tiêu 100% khả năng chép nhầm bài trước.
  4. **Kiểm định hậu kỳ `W_TOPIC_MISMATCH` (`curriculum_auditor.py`)**: So sánh Jaccard từ khóa mở đầu (`\w{5,}`) giữa 2 bài liên tiếp; nếu trùng `>= 52%` thì tự động gắn cờ lỗi `W_TOPIC_MISMATCH` để hệ thống chạy bù lại ngay.

### AK. Triệt Tiêu Đứt Mạch `send_not_triggered` Sau 20 Bài Chạy Nền (`IntensiveWakeUpThrottling` 60s + Reload Lạnh Tab Ẩn > 5 Phút — `v2.1.4`)
- **Sự cố thực tế từ dấu thời gian ổ đĩa (`Day 111..129` = 20 bài; `Day 130..149` = 20 bài mượt 100% ở `tab_hidden: true`, rồi đứt đúng bài thứ 21 — `Day 150..153` báo `send_not_triggered`)**:
  1. **Tự bắn vào chân bởi ngưỡng reload mù 20 bài ở nền**: Nhờ `New Chat` trong `MAIN` world (`v2.1.3`) đã dọn sạch DOM hội thoại về `0` phần tử sau mỗi bài, tiến trình Gemini sau 20 bài thực tế chỉ chiếm **`~46.6 MB` Working Set**. Thế nhưng bộ đếm cứng `effectiveRefreshEvery = 20` tự ép `chrome.tabs.update` reload toàn bộ trang ngay cuối bài thứ 20 (`05:27:08`).
  2. **Cơ chế `IntensiveWakeUpThrottling` tính giờ ẩn theo `WebContents` (không reset khi reload!)**: Vì tab Gemini đã nằm ẩn liên tục `25 phút (> 5 phút)`, ngay khoảnh khắc trang mới nạp lại, mọi lệnh `window.setTimeout(..., 16..50)` trong trang (kể cả fallback của `raf_awake_main.js` V2 và `setTimeout(..., 2200)` khôi phục worker!) bị Chromium kẹp cứng lên **`60.000 ms` (1 phút)**. Đồng thời lúc trang đang boot chưa có `activeJobTabIds` nên Service Worker gửi `0` xung `raf_pulse`.
  3. **Angular/Wiz trên Gemini kiểm tra `document.visibilityState` lúc khởi động + `enter_fallback` báo ảo**: Khi thấy `document.hidden === true` ở `MAIN` world lúc tải mới, framework hoãn gắn kết sự kiện cho `<button class="send-button" aria-disabled="true">`. Ở nhịp thử thứ 6 (`1.4s`), `mainWorldClickSend` bắn phím `Enter` vào nút đang bị khóa và trả về `{ clicked: true, via: "enter_fallback" }` ngay mà không kiểm tra ô nhập đã xóa hay chưa → dẫn tới `send_not_triggered` dây chuyền.
- **Kiến trúc chuẩn 5 chốt giải quyết vĩnh viễn chạy nền vô hạn bài (`v2.1.4`)**:
  1. **Cách ly hiển thị 2 thế giới trong `raf_awake_main.js` V3 (`world: "MAIN", run_at: "document_start"`)**: Lưu getter gốc vào `window.__ASKCPL_REAL_IS_HIDDEN__()` trước khi ghi đè `Document.prototype.hidden -> false`, `Document.prototype.visibilityState -> "visible"` (cùng `webkitHidden`/`webkitVisibilityState`) và chặn lan truyền `visibilitychange` khi đang ẩn thực sự. Nhờ cơ chế cô lập prototype của Chrome Extension, **JS của Gemini trong `MAIN` world luôn thấy tab đang mở (`visible`) để hydrate 100% nút Gửi ngay khi reload lạnh**, trong khi **`content_script.js` ở `Isolated World` vẫn giữ nguyên `document.hidden === true` thật** để định tuyến timer sang `sw_delay`!
  2. **Giỏ xung `MessageChannel` đa pha (`MAX_MC_BURST = 24`) thay `setTimeout`**: Trong `raf_awake_main.js`, dùng `new MessageChannel()` (chạy trên hàng đợi task không bị `IntensiveWakeUpThrottling` 60s bóp!) cho phép chuỗi tối đa `24` khung `requestAnimationFrame` liên tiếp (Angular `earlyRead -> write -> mixedReadWrite -> read -> Quill -> mở khóa nút Gửi`) chạy tức thì `< 2ms`, nhưng tự khóa sau 24 nhịp đối với các spinner lặp vô tận để giữ `0%` CPU khi nghỉ.
  3. **`bootPulseTabUntil` (25s) từ Service Worker + `delay(2200)` (`sw_delay`) khi tự khôi phục sau reload**: Bất cứ khi nào tab Bridge rơi vào `tabs.onUpdated` (`loading` / `complete`) hoặc gọi `protectBridgeTabRuntime`, Service Worker bật nhịp xung `140ms` suốt `25s` đầu đời trang (bơm qua `Port` hoặc `executeScript` trực tiếp trong `0..2.6s` đầu khi `Port` chưa mở), và mọi nhánh tự khôi phục worker trong `content_script.js` bắt buộc dùng `delay(2200)` (`sw_delay`) thay cho `setTimeout`.
  4. **Bỏ hẳn reload mù 20 bài khi `document.hidden === true`**: Khi tab đang chạy nền, tuyệt đối không tự reload theo số lượng bài — chỉ reload nếu `performance.memory.usedJSHeapSize > 700 MB` (khi tab đang mở trước mắt thì xả nhẹ mỗi `25 bài` hoặc `> 420 MB`).
  5. **Xác thực hậu kiểm `mainWorldVerifyPostEnter` + đánh thức nội bộ không cướp focus**: Không bao giờ trả `{ ok: true }` mù quáng sau khi bắn phím `Enter`; bắt buộc chờ `320ms` trên timer của SW rồi kiểm tra ô nhập đã rỗng / xuất hiện `<user-query>` / nút `Stop`. Nếu sau `1.2s` nút Gửi vẫn khóa ở tab ẩn, gọi `chrome.tabs.update(tid, { active: true })` (chỉ chọn tab bên trong cửa sổ Chrome đang nằm dưới nền, **tuyệt đối không gọi `chrome.windows.update({ focused: true })`** nên không bao giờ cướp chuột/bàn phím của ứng dụng người dùng đang làm việc!) kèm nhận diện sớm banner hết lượt (`rate_limited_banner`) / văng đăng nhập (`auth_required`).

### AL. Chống Chrome Tự Hạ Cấp `PriorityClass = Idle` + `EcoQoS`, Xả Bộ Nhớ C++ Renderer & Trình Duyệt AI Chuyên Dụng (`v2.1.5`)
- **4 thủ phạm tầng C++ / Hệ điều hành khi chạy hàng trăm bài trên máy 8 GB RAM**:
  1. **Chromium tự giáng cấp Renderer tab ẩn & Extension SW xuống `IDLE_PRIORITY_CLASS` (`0x40`) + `EcoQoS` (Efficiency Mode lá xanh của Windows 11)**: Ngay khi cửa sổ Chrome bị che khuất, tiến trình Renderer của Gemini và tiến trình Extension bị ép về mức ưu tiên thấp nhất hệ điều hành và đẩy sang nhân tiết kiệm điện (E-core), gây nghẽn CPU nghiêm trọng khi máy chạy song song IDE/ứng dụng khác.
  2. **Rò rỉ bộ nhớ C++ Blink/GPU/Wasm vượt `1.35 GB` ngoài tầm nhìn của `performance.memory.usedJSHeapSize`**: Dù V8 JS Heap chỉ ~250 MB, `PrivateMemorySize64` (`PagefileUsage`) của tiến trình Renderer có thể tích tụ lên `1.35 GB`, kéo RAM vật lý trống của máy xuống `< 70 MB`.
  3. **Dùng chung cửa sổ Chrome cá nhân thiếu cờ gốc C++ chống bóp nền** (`--disable-renderer-backgrounding`, `--disable-backgrounding-occluded-windows`, `--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling`).
  4. **Gọi `SetProcessWorkingSetSize(-1, -1)` không ngưỡng lên tiến trình Tkinter GUI**: Đẩy Working Set của cửa sổ Python xuống `~14 MB` trên Pagefile, làm giao diện ngừng vẽ dòng log mới dù luồng worker vẫn đang chạy.
- **Kiến trúc chuẩn 4 mũi giáp công (`v2.1.5`)**:
  1. **Trình Duyệt AI Chuyên Dụng 1-Click (`browser_launcher.py`)**: Khởi chạy Chrome/Edge/Brave (hoặc `.exe` tùy chọn) trên thư mục profile độc lập siêu nhẹ (`D:\AskCplBrowserProfile\<browser>`) kèm trọn bộ cờ C++ `--disable-renderer-backgrounding --disable-backgrounding-occluded-windows --disable-background-timer-throttling --disable-ipc-flooding-protection --disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling` (tự động gắn `--load-extension` trên Edge/Brave; bỏ cờ này trên Google Chrome 137+ để tránh cảnh báo hạn chế cờ).
  2. **Bơm Quyền Ưu Tiên Win32 & Tắt Hẳn `EcoQoS` (`boost_browser_priority_and_disable_ecoqos`)**: Quét bằng `CreateToolhelp32Snapshot` (< 10ms), nâng Browser chính, `NetworkService`, `--extension-process` và 2 Renderer hoạt động lớn nhất khỏi `IDLE`/`BELOW_NORMAL` lên **`ABOVE_NORMAL_PRIORITY_CLASS` (`0x8000`)** đồng thời gọi `SetProcessInformation(ProcessPowerThrottling=4, ControlMask=1, StateMask=0)` tắt sạch `EcoQoS`.
  3. **Giám sát C++ `PagefileUsage` của Renderer (`>= 880 MB`)**: Đọc trực tiếp `K32GetProcessMemoryInfo` từ Python; khi Renderer AI phình vượt `880 MB` Private Memory, chủ động gọi `request_worker_reload()` giữa 2 bài học để thu hồi ~1 GB RAM trước khi máy chạm đáy bộ nhớ.
  4. **Bảo vệ Working Set giao diện (`min_ws_mb=180.0`) + Gom lô `log_ai` (`150ms`, tối đa `600` dòng)**: Không đẩy bộ nhớ GUI Tkinter ra đĩa khi `< 180 MB` và gom cập nhật Text widget theo lô để giao diện luôn cuộn mượt tức thì.

### AM. Triệt Tiêu Bộ Ba Lỗi `TrustedHTML` CSP + Bẫy Nút `"Gửi ý kiến phản hồi"` (`Send feedback`) + Reload Ảo Wasm `PagefileUsage` (`v2.1.6`)
- **Sự cố thực tế sau khi bật reload chủ động (`Day 150 -> Day 274` chạy mượt 125 bài không reload; vừa reload ở `13:11:26` và `13:53:11` lập tức nổ `send_not_triggered` sau đúng `3.6s`)**:
  1. **Reload oan do đọc nhầm vùng nhớ ảo Wasm (`PagefileUsage = 1.679–1.903 MB`)**: Trên Windows 64-bit, ngay khi trang Gemini tải module WebAssembly / V8 Pointer Cage ở bài đầu tiên, `pmc.PagefileUsage` tự động đặt chỗ ~1.68 GB dù RAM vật lý thực chiếm (`WorkingSetSize`) chỉ ~280 MB → chốt `> 880 MB` theo `PagefileUsage` ép reload oan tab đang khỏe.
  2. **Chính sách `Content-Security-Policy: require-trusted-types-for 'script'` (`TrustedHTML`) trên `gemini.google.com`**: Khi cửa sổ đang ẩn/thu nhỏ (`execCommand('insertText') === false`), nhánh fallback dựng thẻ `<p>` gọi `el.innerHTML = ""` (`background.js` & `content_script.js`) bị Blink ném ngay `TypeError: This document requires 'TrustedHTML' assignment`, làm đứt bước cập nhật Quill/Angular nên `button.send-button` vẫn khóa (`aria-disabled="true"`).
  3. **Selector rộng `button[aria-label*="Gửi" i]` / `button[aria-label*="Send" i]` bấm nhầm vào nút `"Gửi ý kiến phản hồi"` (`Send feedback`) ở mili-giây `160ms`**: Khi `button.send-button` đang `aria-disabled="true"` chờ mở khóa, vòng lặp `for (const sel of sels)` chạy tuột xuống `button[aria-label*="Gửi" i]`, click thẳng vào nút `"Gửi ý kiến phản hồi"` luôn sáng sẵn trên thanh bên Gemini → vừa trả về `{ clicked: true }` giả tạo ở `0.6s`, vừa bật hộp thoại Google Feedback đè chết mọi bài kế tiếp!
- **3 quy tắc bất di bất dịch (`v2.1.6`)**:
  1. **Cấm tuyệt đối gán `.innerHTML` khi thao tác khung nhập (`replaceChildren` thuần DOM)**: Luôn dùng `document.createElement('p')` + `document.createElement('br')` + `el.replaceChildren(frag)` để vượt 100% CSP `TrustedHTML` trên mọi trang Google/Microsoft.
  2. **Chốt khóa nút Gửi chính danh (`Primary Send Button Lock`) + Bộ lọc bẫy `isNonSendTrapButton`**: Loại trừ vĩnh viễn mọi nút nằm trong `nav/aside/header/[role="dialog"]` hoặc có nhãn chứa `feedback|phản hồi|ý kiến|mic|thoại|voice|help|stop|dừng`. Đặc biệt: khi nút gửi chính (`button.send-button`, `send-button`, `submit-button`) **đã tồn tại trong DOM nhưng đang `aria-disabled="true"`**, bắt buộc trả về trạng thái chờ nút đó mở khóa — **tuyệt đối không rơi xuống selector dự phòng**!
  3. **Chỉ xả RAM theo `WorkingSetSize` vật lý (`>= 1.450 MB`) KẾT HỢP máy cạn RAM vật lý (`avail_phys_mb < 450 MB`, cách nhau `>= 30` bài)** và bỏ hẳn bộ đếm tự reload 25 bài trong Content Script (`usedHeapMb > 850`).

### AN. Chặn Đứng Rò Rỉ `14.5 GB` Commit Charge C++ Renderer (`Event ID 2004`), Tái Chế Hoán Đổi Tab & Hàng Đợi `SimpleQueue` Chống Sập `tcl9tk90.dll` (`v2.1.7`)
- **2 thủ phạm gây tắt sập app Python & trình duyệt sau nhiều giờ chạy nền liên tục**:
  1. **Điểm mù `WorkingSetSize` khi Windows đẩy bộ nhớ rò rỉ ra Pagefile (`Event ID 2004: msedge.exe = 14.49 GB Commit`)**: Khi một tab SPA (`Gemini`/`Grok`) chạy hàng chục bài hoặc kẹt vòng lặp retry, bộ nhớ C++/Blink/Detached DOM rò rỉ lên `12–14.5 GB` **Commit Charge (`PagefileUsage`)**, nhưng Windows Memory Manager âm thầm nén/đẩy phần rò rỉ đó sang `pagefile.sys` khiến `WorkingSetSize` chỉ còn `~75 MB`! Nếu chỉ gác theo `WorkingSetSize >= 1450 MB`, bộ gác không bao giờ kích hoạt cho tới khi toàn máy chạm trần Commit `29.2 GB / 29.9 GB`. Ngoài ra, `chrome.tabs.update(tabId, { url })` cùng domain **tái sử dụng nguyên tiến trình C++ Renderer cũ** (không trả Commit về cho OS).
  2. **Đụng độ đa luồng `root.after(0, ...)` trên Python 3.13 + `tcl9tk90.dll` (`Event ID 1000: Exception 0xc0000005` tại offset `+0xf8aa`)**: Gọi `self.root.after(0, ...)` trực tiếp từ các luồng phụ (Worker thread, HTTP Bridge thread) tranh chấp danh sách sự kiện nội bộ của Tcl 9 khi tải cao, làm văng `python.exe` ngay tức khắc mà không kịp vào `try/except` Python.
- **Kiến trúc khắc phục triệt để (`v2.1.7`)**:
  1. **Trần Kép Commit Charge (`renderer_commit_reload_mb = 3600 MB`, khẩn cấp `4600 MB`) + Tắt `BackForwardCache,Prerender2`**: Tách ngưỡng đặt chỗ Wasm bình thường (`~1.7–2.2 GB`) khỏi ngưỡng rò rỉ thật (`>= 3.6 GB` Commit mỗi Renderer hoặc `>= 6.2 GB` tổng Commit trình duyệt).
  2. **Tái chế Hủy Tiến trình C++ bằng Hoán đổi Tab (`recycleBridgeTabProcess` trong `background.js`)**: Tạo tab `about:blank` giữ chỗ trong cùng cửa sổ nền -> chuyển mục `askcpl_active_bridge_tabs` sang `newTabId` -> phản hồi `sendResponse` ngay -> gọi `chrome.tabs.remove(oldTabId)` + chờ `1.400ms` (vượt ngưỡng `kUnloadTimeoutMS = 1000ms` của Chromium để OS thu hồi hẳn PID C++ cũ và giải phóng hàng GB Commit!) -> nạp URL giữ nguyên tài khoản trên `newTabId` và chờ `worker_id` **mới** đăng ký về Python Bridge.
  3. **Cấm 100% gọi `.after()` từ luồng phụ — Dùng `queue.SimpleQueue()` + 1 bộ rút `60ms` duy nhất trên Main Thread (`call_on_ui` / `_drain_ui_queue`)**: Mọi cập nhật UI từ luồng nền chỉ đẩy tuple `(fn, args, kwargs)` vào `SimpleQueue` phi khóa (an toàn tuyệt đối ở tầng C của CPython), loại bỏ hoàn toàn crash `tcl9tk90.dll`.

### AO. Chạy Song Song Đa Tab (`Gemini + DeepSeek + Grok`) & Đặc Thù DOM `<div role="button">` / `.ds-think-content` Của `chat.deepseek.com` (`v2.2.0`)
- **5 bẫy kỹ thuật khi mở rộng sang Đa Tab song song và tích hợp `chat.deepseek.com`**:
  1. **Popup ẩn nút `Bật Bridge Worker` trên Tab thứ 2 (`popup.js`)**: Nếu `refreshBridgeUI()` kiểm tra trạng thái chạy toàn cục thay vì theo đúng `activeTab.id` hiện tại, khi Tab 1 (`Gemini`) đang chạy ngầm thì mở Popup ở Tab 2 (`DeepSeek`) sẽ bị ẩn mất nút `▶ Bật Bridge Worker`! **Giải pháp**: Hiển thị danh sách `#bridgeMultiTabList` liệt kê mọi tab đang chạy (`listAllRunningBridgeTabs`), nhưng nút Bật/Dừng luôn xét riêng trạng thái của **tab đang mở trước mặt** và mặc định chọn `Tự nhận diện (Auto)` để không gán nhầm nhãn nền tảng giữa các tab.
  2. **Nút Gửi & New Chat trên `chat.deepseek.com` là `<div role="button" class="ds-icon-button">` (KHÔNG phải `<button>`)**: Mọi truy vấn chỉ tìm `button[...]` sẽ trượt 100% trên DeepSeek (`send_not_triggered`). Phải bổ sung `.ds-icon-button[role="button"]:not(.ds-icon-button--disabled)` (chọn nút nằm ngoài cùng bên phải trong cùng container với `textarea#chat-input`) và loại trừ 2 nút bật/tắt `DeepThink (R1)` / `Search` qua `isNonSendTrapButton`.
  3. ** Lọc sạch vùng nháp suy luận `.ds-think-content` của DeepSeek R1**: Khi người dùng bật `DeepThink`, DeepSeek sinh ra **2 khối `.ds-markdown`** trong cùng 1 lượt (khối 1 nằm trong `.ds-think-content` chứa nháp suy nghĩ nội bộ, khối 2 mới là bài trả lời chính thức). Bắt buộc loại trừ `!el.closest('.ds-think-content, [class*="think-content"]')` ở cả `getResponseElements('deepseek')`, `extractDeltaContent` và `extractRichMarkdownFromElement`.
  4. **Reset URL sạch cho DeepSeek (`/a/chat/s/<uuid>` -> `${origin}/`)**: Bổ sung mẫu `/\/a\/chat\/s\/[^/?#]+/i` vào biểu thức nhận diện sub-chat để tự đưa DeepSeek về trang gốc sạch mà không văng phiên đăng nhập.
  5. **Thử lại Khung Học Thuật trên cả 1 Tab lẫn Đa Tab + Cứu hộ 3 tầng MCP (`mcp_knowledge_hub.py`)**: Khi Tab 1 (`Gemini`) từ chối chính sách (`W_POLICY_REFUSAL`), `AITransport` chuyển ngay sang Tab 2 (`DeepSeek` / `Grok`) kèm `academic_reframe=True` (hoặc thử lại 1 lần ngay trên chính tab đó nếu chỉ mở 1 tab); nếu mọi tab vẫn từ chối, tự động kích hoạt `mcp_knowledge_hub` (MCP `stdio`/`Streamable HTTP` + Wikipedia/ArXiv 0-API) để tránh khuyết bài.

### AP. Chống Bẫy Redirect `?rid=...` Trên `grok.com`, Thu Hồi Job Mồ Côi Xuyên Tab (`requeue_worker_inflight`) & Nhảy Tab Khi Timeout (`v2.2.1`)
- **3 bài học xương máu khi chạy thực tế 3 Tab (`Gemini + Grok + DeepSeek`)**:
  1. **Bẫy tham số `?rid=<uuid>` trên `grok.com`**: Khi đang ở `https://grok.com/c/<chat_id>?rid=<resp_id>`, nếu hàm tạo URL reset giữ lại `${u.search}` (`https://grok.com/?rid=<resp_id>`), Router của Grok sẽ **redirect ngược về đúng phòng chat cũ `/c/<chat_id>?rid=<resp_id>`**! Chỉ duy nhất `gemini.google.com` mới được giữ `?hl=...&pageId=none`; trên `grok.com`, `chatgpt.com`, `deepseek.com`, `claude.ai`, `perplexity.ai` bắt buộc cắt sạch `u.search`.
  2. **Tách biệt `sameTabNavigate: true` (dọn New Chat đầu bài) và `recycleBridgeTabProcess` (xả RAM giữa 2 bài) + Thu hồi Job cùng nền tảng**: Nếu đóng tab cũ mở tab mới ngay giữa lúc đang giữ 1 job trong `_inflight`, tab mới sinh `sessionStorage.worker_id` mới; nếu `requeue_worker_inflight` chỉ so khớp `worker_id` cũ thì job bị mồ côi `420s`. Do đó: (a) dọn New Chat đầu bài luôn dùng `chrome.tabs.update(tid, { url })` (`sameTabNavigate: true`) giữ nguyên `worker_id`; (b) `requeue_worker_inflight(wid, plat)` đồng thời thu hồi mọi job mồ côi cùng `platform` khi worker cũ ngừng heartbeat.
  3. **Cách ly tức thì Tab bị lỗi gửi / timeout để nhảy sang Tab kế tiếp & Bảo toàn `had_any_refusal`**: Trong môi trường Đa Tab, nếu Tab 2 (`grok`) gặp lỗi gửi hoặc timeout khi còn Tab 3 (`deepseek`) đang khỏe, `AITransport` phải đưa `grok` vào `failed_platforms` (cooldown `90s`) và chuyển ngay sang `deepseek` kèm `academic_reframe=True`; đồng thời giữ nguyên cờ `refusal_detected = True` của Lượt 1 nếu mọi tab sau đều lỗi để tầng **MCP Knowledge Rescue** luôn kích hoạt cứu bài.

### AQ. Ngắt Sớm `25s` Khi Tab Bị Discard Không Kéo Lệnh (`pickup_timeout_sec`), Chuyển Tab Ngay Ở `truncated_short_*` & Cấm Khóa Vĩnh Viễn `entry.active = false` Khi Cạn RAM (`v2.2.2`)
- **4 bài học thực chiến từ phiên chạy Hybrid dưới áp lực RAM thấp (`14 MB` vật lý / `478 MB` Commit)**:
  1. **Tách `pickup_timeout_sec = 25s` khỏi `timeout_sec = 420s` trong `submit_and_wait`**: Khi Chrome tự `discard` các tab nền lúc máy cạn RAM, không còn content script nào gọi `/api/bridge/next`, nhưng worker vẫn còn hạn sống `WORKER_TTL_SECONDS = 95s`. Nếu sau `25s` kể từ lúc `push_job` mà job vẫn nằm nguyên trong `_pending` (chưa sang `_inflight`), phải hủy ngay với mã `worker_unresponsive_pickup_25s` và loại bỏ worker chết khỏi `_workers` thay vì chờ vô nghĩa `420s × 3 tab = 21 phút`!
  2. **Không bao giờ gán `entry.active = false` vĩnh viễn khi chạm `CRASH_MAX_RECOVERIES` & Bỏ qua `tab.discarded` lúc `throttleLevel >= 3`**: Trong cơn thiếu RAM kéo dài 3–5 phút, nếu bộ canh gác cứ mỗi `30s` nạp lại tab vừa bị Chrome ngủ đông thì sau 5 lần (2,5 phút) sẽ chạm trần crash. Bắt buộc: (a) nếu `tab.discarded === true` và `currentBridgeThrottleLevel >= 3` thì đứng yên chờ RAM hồi phục; khi đánh thức tab bị discard thì không cộng vào hạn ngạch crash; (b) khi chạm `CRASH_MAX_RECOVERIES`, chỉ đặt `entry.recoveryCooldownUntil = now + 180000` (tạm nghỉ 3 phút) để tab tự động sống lại ngay khi RAM trống.
  3. **Nhảy tab ngay ở nhánh `truncated_short_*` (`< 400` ký tự)**: Khi có nhiều tab kết nối mà 1 tab trả về đoạn cụt `80–138` ký tự, phải đưa tab đó vào `failed_platforms` để chuyển ngay sang tab khỏe kế tiếp (`grok`/`deepseek`) thay vì đốt hết 3 lượt trên cùng 1 tab.
  4. **Xoay Key tức thì với lỗi `"free tier is not available"` / `"set up billing"` (`gemini_safe.py`)**: Phân loại `400/403` chứa `"free tier is not available"`, `"not available for this project"`, `"set up billing"` thành `ErrorKind.INVALID_KEY` (không thử tiếp 6 model còn lại trên key hỏng đó) và ưu tiên bốc các key có `status == "active"` trước các key chưa kiểm tra.

