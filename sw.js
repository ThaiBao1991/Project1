// sw.js â€” SERVICE WORKER cho báº£n há»c trÃªn Ä‘iá»‡n thoáº¡i (GitHub Pages).
//
// Má»¤C TIÃŠU: má»Ÿ app khi KHÃ”NG cÃ³ máº¡ng váº«n há»c Ä‘Æ°á»£c nhá»¯ng ngÃ y Ä‘Ã£ xem.
//   â€¢ App shell (html/css/js/icon): cache-first, cáº­p nháº­t ngáº§m.
//   â€¢ data/<khÃ³a>/index.json: network-first (Ä‘á»ƒ biáº¿t khÃ³a má»›i), fallback cache.
//   â€¢ data/<khÃ³a>/day/<n>.json: stale-while-revalidate (má»Ÿ tá»©c thÃ¬, ná»n cáº­p nháº­t).
//   â€¢ GÃ³i media .zip (GitHub API): KHÃ”NG cache á»Ÿ Ä‘Ã¢y â€” script.js tá»± cache
//     trong CacheStorage "vocab-media-v1" (xem _fetchBundleBytes).
//
// Äá»•i VERSION khi sá»­a app shell Ä‘á»ƒ buá»™c cáº­p nháº­t.
// Parity 2026-12-26: 2520-day listening + local parity audio via VocabularyAudio; retain offline lessons.
const VERSION = "vocab-v21"; // refresh reference-quiz and optional score-version UI R4 2026-12-24; preserve same offline day cache
const SHELL = [ // source681 reviewed supplement documents; keep the installed cache namespace
    "./ja-listen-practice/day-signatures.json", // Keep the large page out of install; cache it only on actual use.
    "./communication-lab/source-catalog-v1.json", // New approved supplements are verified and cached on relevant day, not all during install.
    "./communication-lab/performance-checkpoints.html",
    "./communication-lab/early-transfer.html",
    "./communication-lab/label-workshop.html",
    "./communication-lab/source681-158.html",
    "./communication-lab/source681-166.html",
    "./communication-lab/source681-232.html",
    "./communication-lab/source681-284.html",
    "./communication-lab/source681-332.html",
    "./communication-lab/source681-913.html",
    "./communication-lab/advanced.html", // Two optional long-form JA practice units; keep the existing user cache.
    "./communication-lab/index.html", // optional, small self-contained Japanese activity; no progress cache changed
    "./",
    "./index.html",
    "./style.css",
    "./script.js",
    "./lesson.js",
    "./paths.js",
    "./zipreader.js",
    "./data-config.js",
    "./manifest.json",
    "./icons/icon192.png",
    "./icons/icon512.png",
];

self.addEventListener("install", (e) => {
    e.waitUntil((async () => {
        const c = await caches.open(VERSION);
        // ThÃªm tá»«ng file (má»™t file lá»—i khÃ´ng lÃ m há»ng cáº£ install)
        await Promise.all(SHELL.map((u) => c.add(new Request(u, { cache: "reload" })).catch(() => null)));
        self.skipWaiting();
    })());
});

self.addEventListener("activate", (e) => {
    e.waitUntil((async () => {
        const keys = await caches.keys();
        await Promise.all(keys.filter((k) => /^vocab-v\d+$/.test(k) && k !== VERSION)
            .map((k) => caches.delete(k)));
        await self.clients.claim();
    })());
});

function isDayJson(url) {
    return /\/data\/[^/]+\/day\/\d+\.json$/.test(url.pathname);
}
function isCourseIndex(url) {
    return /\/data\/(index\.json|[^/]+\/index\.json)$/.test(url.pathname);
}

self.addEventListener("fetch", (e) => {
    const req = e.request;
    if (req.method !== "GET") return;
    let url;
    try { url = new URL(req.url); } catch (_) { return; }
    const publicRecording = url.origin === "https://raw.githubusercontent.com" &&
        /^\/ThaiBao1991\/(?:VocabularyData|VocabularyAudio)\/main\/course-audio\/[0-9a-f]{2}\/[0-9a-f]{16}\.mp3$/.test(url.pathname);
    if (url.origin !== self.location.origin && !publicRecording) return;

    if ((url.pathname.includes("/lessons/") || url.pathname.includes("/course-audio/")) && url.pathname.endsWith(".mp3")) {
        e.respondWith((async () => {
            const cache = await caches.open("vocab-guided-v1").catch(() => null);
            let hit = cache && await cache.match(url.href).catch(() => null);
            if (!hit) {
                hit = await fetch(url.href);
                if (!hit.ok) return hit;
                if (cache && hit.status === 200) {
                    await cache.put(url.href, hit.clone()).catch(() => {});
                }
            }
            const range = req.headers.get("Range");
            if (!range) return hit;
            const blob = await hit.blob(), match = /^bytes=(\d+)-(\d*)$/.exec(range);
            if (!match) return hit;
            const start = Number(match[1]), end = match[2] ? Math.min(Number(match[2]), blob.size-1) : blob.size-1;
            if (start > end) return new Response(null, {status:416,headers:{"Content-Range":"bytes */"+blob.size}});
            return new Response(blob.slice(start,end+1), {status:206,headers:{
                "Content-Type":"audio/mpeg","Accept-Ranges":"bytes","Content-Length":String(end-start+1),
                "Content-Range":"bytes "+start+"-"+end+"/"+blob.size}});
        })());
        return;
    }
    // Ná»™i dung ngÃ y: stale-while-revalidate
    if (isDayJson(url)) {
        e.respondWith((async () => {
            const c = await caches.open(VERSION);
            const saved = await caches.open("vocab-guided-v1");
            const hit = await c.match(req) || await saved.match(req);
            const net = fetch(req).then((r) => {
                if (r && r.ok) c.put(req, r.clone()).catch(() => {});
                return r;
            }).catch(() => null);
            if (hit) return hit;
            const fresh = await net;
            if (fresh?.ok) return fresh;
            return await saved.match(req, {ignoreSearch:true}) || fresh ||
                new Response("{}", { status: 503, headers: { "Content-Type": "application/json" } });
        })());
        return;
    }

    // index.json: network-first
    if (isCourseIndex(url)) {
        e.respondWith((async () => {
            const c = await caches.open(VERSION);
            try {
                const r = await fetch(req);
                if (r && r.ok) c.put(req, r.clone()).catch(() => {});
                return r;
            } catch (err) {
                const hit = await c.match(req) || await (await caches.open("vocab-guided-v1")).match(req, {ignoreSearch:true});
                if (hit) return hit;
                throw err;
            }
        })());
        return;
    }

    // App shell + asset tÄ©nh: NETWORK-FIRST (Ä‘á»ƒ báº£n má»›i Ã¡p dá»¥ng ngay),
    // fallback cache khi máº¥t máº¡ng. `cache: "reload"` Ä‘á»ƒ KHÃ”NG dÃ¹ng HTTP cache
    // cÅ© cá»§a trÃ¬nh duyá»‡t (Ä‘o tháº­t: sá»­a data-config.js mÃ  Ä‘iá»‡n thoáº¡i váº«n cháº¡y
    // báº£n cÅ© vÃ¬ HTTP cache + SW cache-first).
    if (url.pathname.endsWith("/") || /\.(html|css|js|json|png|webp|svg|ico)$/.test(url.pathname)) {
        e.respondWith((async () => {
            const c = await caches.open(VERSION);
            try {
                const r = await fetch(req, { cache: "reload" });
                if (r && r.ok) c.put(req, r.clone()).catch(() => {});
                return r;
            } catch (err) {
                const hit = await c.match(req, {ignoreSearch:true}) || await (await caches.open("vocab-guided-v1")).match(req);
                if (hit) return hit;
                throw err;
            }
        })());
    }
});
