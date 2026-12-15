/* AskCpl Offline Knowledge Studio — 100% Offline App Controller
 * Dual-mode loader: works directly via file:// (dynamic <script> lazy loading)
 * AND via local HTTP server / PWA (fetch + fallback script + sw.js). Zero external CDN calls.
 */
(function () {
  const MANIFEST = window.__ASKCPL_MANIFEST__ || { course: {}, stats: {}, chapters: [], flashcards: [] };
  const WARNINGS = window.__ASKCPL_WARNINGS__ || { summary: {}, by_chapter: [], warnings: [] };
  const GLOSSARY = window.__ASKCPL_GLOSSARY__ || [];
  const SEARCH   = window.__ASKCPL_SEARCH__   || [];

  // Cache search lookup once at init (avoids O(N) Map rebuild on every filter/keystroke)
  const SEARCH_MAP = new Map(SEARCH.map(s => [Number(s.day), s]));

  function hashTitle(str) {
    let h = 2166136261;
    const s = String(str || "default");
    for (let i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return (h >>> 0).toString(16).padStart(8, "0");
  }

  const COURSE_TITLE_RAW = (MANIFEST.course && MANIFEST.course.title) || "default";
  const LEGACY_STORAGE_KEY = "askcpl_studio_" + COURSE_TITLE_RAW.slice(0, 40);
  const STORAGE_KEY = "askcpl_studio_" + hashTitle(COURSE_TITLE_RAW) + "_" + COURSE_TITLE_RAW.slice(0, 24);
  const MAX_DAY_CACHE = 80;

  let userState = loadState();
  let dayCache = new Map();
  let pendingCallbacks = new Map();
  let currentDayNum = null;
  let allDayOrder = [];
  let expandedChapters = new Set();
  let autoCollapseLarge = ((MANIFEST.chapters || []).length > 6);
  // Store rendered chapter HTML fragments for lazy DOM mounting on huge courses (6,000+ days)
  let chapterBodyHtmlMap = new Map();

  const READER_PREF_KEY = "askcpl_reader_prefs_" + hashTitle(COURSE_TITLE_RAW);
  const DEFAULT_BOOK_MODE = Boolean(MANIFEST.course && MANIFEST.course.book_mode_default);
  let readerPrefs = loadReaderPrefs();

  function loadReaderPrefs() {
    try {
      const raw = localStorage.getItem(READER_PREF_KEY);
      if (raw) {
        const p = JSON.parse(raw);
        return {
          bookMode: typeof p.bookMode === "boolean" ? p.bookMode : DEFAULT_BOOK_MODE,
          theme: ["light", "sepia", "dark"].includes(p.theme) ? p.theme : "sepia",
          fontSize: Math.max(14, Math.min(26, Number(p.fontSize) || 18)),
        };
      }
    } catch (e) {}
    return { bookMode: DEFAULT_BOOK_MODE, theme: "sepia", fontSize: 18 };
  }
  function saveReaderPrefs() {
    try { localStorage.setItem(READER_PREF_KEY, JSON.stringify(readerPrefs)); } catch (e) {}
  }
  function applyReaderPrefs() {
    document.body.classList.toggle("book-mode", !!readerPrefs.bookMode);
    document.body.classList.remove("theme-light", "theme-sepia", "theme-dark");
    if (readerPrefs.bookMode) {
      document.body.classList.add("theme-" + readerPrefs.theme);
      document.body.style.setProperty("--reader-font-size", readerPrefs.fontSize + "px");
    } else {
      document.body.style.removeProperty("--reader-font-size");
    }
    const bookBtn = document.getElementById("bookModeBtn");
    const ctrl = document.getElementById("readerControls");
    if (bookBtn) bookBtn.classList.toggle("active", !!readerPrefs.bookMode);
    if (ctrl) ctrl.style.display = readerPrefs.bookMode ? "inline-flex" : "none";
    document.querySelectorAll(".theme-chip[data-theme]").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.theme === readerPrefs.theme);
    });
    const st = MANIFEST.stats || {};
    const hideEmptyTabs = !!readerPrefs.bookMode;
    const fcTab = document.getElementById("navTabFlashcards");
    const warnTab = document.getElementById("navTabWarnings");
    const glossTab = document.getElementById("navTabGlossary");
    if (fcTab) fcTab.style.display = (hideEmptyTabs && (st.total_flashcards || 0) === 0) ? "none" : "";
    if (glossTab) glossTab.style.display = (hideEmptyTabs && (st.total_glossary || 0) === 0) ? "none" : "";
    if (warnTab) warnTab.style.display = (hideEmptyTabs && (st.errors || 0) === 0 && (st.warnings || 0) === 0) ? "none" : "";
  }

  function debounce(fn, delayMs) {
    let timer = null;
    return function (...args) {
      if (timer) clearTimeout(timer);
      timer = setTimeout(() => { timer = null; fn.apply(this, args); }, delayMs);
    };
  }

  function cacheSetDay(dayNum, payload) {
    const n = Number(dayNum);
    if (dayCache.has(n)) dayCache.delete(n);
    dayCache.set(n, payload);
    while (dayCache.size > MAX_DAY_CACHE) {
      const oldestKey = dayCache.keys().next().value;
      dayCache.delete(oldestKey);
    }
  }

  function cacheGetDay(dayNum) {
    const n = Number(dayNum);
    if (!dayCache.has(n)) return undefined;
    const val = dayCache.get(n);
    // Refresh LRU recency
    dayCache.delete(n);
    dayCache.set(n, val);
    return val;
  }

  function sanitizeLessonHtml(rawHtml) {
    const tpl = document.createElement("template");
    tpl.innerHTML = String(rawHtml || "");
    tpl.content.querySelectorAll("script, iframe, object, embed, link, meta, base").forEach(el => el.remove());
    tpl.content.querySelectorAll("*").forEach(el => {
      Array.from(el.attributes).forEach(attr => {
        const name = attr.name.toLowerCase();
        const val = String(attr.value || "").trim().toLowerCase();
        if (name.startsWith("on")) {
          el.removeAttribute(attr.name);
        } else if ((name === "href" || name === "src" || name === "action") && (val.startsWith("javascript:") || val.startsWith("vbscript:"))) {
          el.removeAttribute(attr.name);
        }
      });
    });
    return tpl.innerHTML;
  }

  function findChapterIdForDay(dayNum) {
    const target = Number(dayNum);
    for (const ch of (MANIFEST.chapters || [])) {
      for (const u of (ch.units || [])) {
        for (const d of (u.days || [])) {
          if (Number(d.day) === target) return ch.chapter_id || ch.title;
        }
      }
    }
    return null;
  }

  function initModuleFilter() {
    const mods = MANIFEST.modules || [];
    const wrap = document.getElementById("moduleFilterWrap");
    const sel = document.getElementById("filterModule");
    if (!wrap || !sel) return;
    if (mods.length <= 1) {
      wrap.style.display = "none";
      return;
    }
    wrap.style.display = "block";
    const totalDays = (MANIFEST.stats && MANIFEST.stats.total_days) || 0;
    const totalGen = (MANIFEST.stats && MANIFEST.stats.generated_days) || 0;
    sel.innerHTML = `<option value="">📚 Tất cả ${mods.length} Phần (${totalGen}/${totalDays} ngày)</option>` +
      mods.map((m, idx) => {
        const shortT = String(m.title || m.module_id).replace(/^Khóa\s+\d+\s*[:★]*\s*/i, "").slice(0, 48);
        return `<option value="${esc(m.module_id)}">P${idx + 1}: ${esc(shortT)} (D${m.day_start}–${m.day_end} · ${m.generated_days}/${m.total_days})</option>`;
      }).join("");
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem(LEGACY_STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        return Object.assign({ done: {}, bookmarks: {}, notes: {}, srs: {} }, parsed);
      }
    } catch (e) {}
    return { done: {}, bookmarks: {}, notes: {}, srs: {} };
  }
  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(userState)); } catch (e) {}
    updateProgressUI();
  }
  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  // Lazy-load callback used by data/days/day_XXXX.js (works on file:// with zero CORS!)
  window.__ASKCPL_LOAD_DAY__ = function (dayNum, payload) {
    cacheSetDay(dayNum, payload);
    const cbs = pendingCallbacks.get(Number(dayNum)) || [];
    pendingCallbacks.delete(Number(dayNum));
    cbs.forEach(fn => fn(payload));
  };

  function loadDayViaScript(n, padded) {
    return new Promise(resolve => {
      if (!pendingCallbacks.has(n)) pendingCallbacks.set(n, []);
      pendingCallbacks.get(n).push(resolve);
      const script = document.createElement("script");
      script.src = `data/days/day_${padded}.js`;
      script.onload = () => { script.remove(); };
      script.onerror = () => {
        script.remove();
        const cbs = pendingCallbacks.get(n) || [];
        pendingCallbacks.delete(n);
        cbs.forEach(fn => fn(null));
      };
      document.head.appendChild(script);
    });
  }

  function loadDayData(dayNum) {
    const n = Number(dayNum);
    const cached = cacheGetDay(n);
    if (cached !== undefined) return Promise.resolve(cached);
    const padded = String(n).padStart(4, "0");

    if (location.protocol !== "file:") {
      return fetch(`data/days/day_${padded}.json`, { cache: "no-store" })
        .then(r => (r.ok ? r.json() : null))
        .then(d => {
          if (d) {
            cacheSetDay(n, d);
            return d;
          }
          // Fallback to day_XXXX.js if JSON wasn't exported or returned 404
          return loadDayViaScript(n, padded);
        })
        .catch(() => loadDayViaScript(n, padded));
    }

    return loadDayViaScript(n, padded);
  }

  function updateProgressUI() {
    const total = (MANIFEST.stats && MANIFEST.stats.total_days) || allDayOrder.length || 1;
    const doneCount = Object.values(userState.done).filter(Boolean).length;
    const pct = Math.round((doneCount / total) * 100);
    document.getElementById("progressText").textContent = `Tiến độ học: ${doneCount}/${total} ngày (${pct}%)`;
    document.getElementById("progressFill").style.width = `${pct}%`;
  }

  function renderTree() {
    const q = (document.getElementById("searchInput").value || "").trim().toLowerCase();
    const modSel = document.getElementById("filterModule");
    const modFilter = (modSel && modSel.value) ? modSel.value : "";
    const warnOnly = document.getElementById("filterWarnOnly").checked;
    const todoOnly = document.getElementById("filterTodoOnly").checked;
    const forceExpandAll = !!(q || warnOnly || todoOnly);
    const tree = document.getElementById("curriculumTree");
    allDayOrder = [];
    chapterBodyHtmlMap.clear();

    const hasMultiModules = (MANIFEST.modules || []).length > 1;
    let lastModId = "";
    const activeChId = currentDayNum ? findChapterIdForDay(currentDayNum) : null;
    if (activeChId) expandedChapters.add(activeChId);

    const html = (MANIFEST.chapters || []).map((ch, chIdx) => {
      if (modFilter && ch.module_id !== modFilter) return "";
      const chKey = ch.chapter_id || ch.title || ("ch_" + chIdx);
      let visibleInCh = 0;
      const unitsHtml = (ch.units || []).map(u => {
        const daysHtml = (u.days || []).map(d => {
          const dn = Number(d.day);
          allDayOrder.push(dn);
          const sRow = SEARCH_MAP.get(dn);
          const hay = (d.title + " " + ch.title + " " + (ch.module_title || "") + " " + (sRow ? (sRow.summary + " " + (sRow.keywords || []).join(" ")) : "")).toLowerCase();
          if (q && !hay.includes(q)) return "";
          const hasWarn = (d.errors > 0) || (d.warnings > 0);
          if (warnOnly && !hasWarn) return "";
          const isDone = !!userState.done[dn];
          if (todoOnly && isDone) return "";
          visibleInCh++;
          const icon = d.errors > 0 ? "🔴" : (d.warnings > 0 ? "🟠" : (d.generated ? "✅" : "⏳"));
          const activeCls = currentDayNum === dn ? " active" : "";
          const doneCls = isDone ? " done" : "";
          const bm = userState.bookmarks[dn] ? "⭐ " : "";
          return `<button class="day-btn${activeCls}${doneCls}" data-day="${dn}">
            <span class="day-btn-top"><span class="day-btn-meta">${bm}Day ${dn} · ${esc(d.lesson_type)}</span><span>${icon} ${d.visuals ? "🖼️" + d.visuals : ""}</span></span>
            <span class="day-btn-title">${esc(d.title)}</span>
          </button>`;
        }).join("");
        if (!daysHtml) return "";
        const uLabel = (u.days || []).length > 1 ? `<div class="unit-lbl">📦 ${esc(u.title)} (${u.days.length}d)</div>` : "";
        return uLabel + daysHtml;
      }).join("");
      if (!unitsHtml) return "";

      let modDivider = "";
      if (hasMultiModules && !modFilter && ch.module_id && ch.module_id !== lastModId) {
        lastModId = ch.module_id;
        modDivider = `<div class="mod-divider">📂 ${esc(ch.module_title || ch.module_id)}</div>`;
      }

      const shouldCollapse = !forceExpandAll && autoCollapseLarge && !expandedChapters.has(chKey);
      const chevron = shouldCollapse ? "▸" : "▾";
      chapterBodyHtmlMap.set(chKey, unitsHtml);
      // Lazy-mount collapsed chapters so 6,000+ day courses render instantaneously
      const renderedBody = shouldCollapse ? "" : unitsHtml;
      return `${modDivider}<div class="ch-group${shouldCollapse ? " collapsed" : ""}" data-ch="${esc(chKey)}">
        <div class="ch-header"><span><span class="ch-chevron">${chevron}</span> ${esc(ch.title)}</span><span>${visibleInCh}</span></div>
        <div class="ch-body" data-mounted="${shouldCollapse ? "0" : "1"}">${renderedBody}</div>
      </div>`;
    }).join("");

    tree.innerHTML = html || '<p class="muted">Không có bài nào khớp bộ lọc.</p>';
    updateProgressUI();
  }

  function ensureChapterMounted(grp) {
    if (!grp) return;
    const body = grp.querySelector(".ch-body");
    if (body && body.dataset.mounted !== "1") {
      const key = grp.dataset.ch;
      body.innerHTML = chapterBodyHtmlMap.get(key) || "";
      body.dataset.mounted = "1";
    }
  }

  function updateSidebarDayButtonInPlace(dayNum) {
    const btn = document.querySelector(`.day-btn[data-day="${Number(dayNum)}"]`);
    if (!btn) return;
    const isDone = !!userState.done[dayNum];
    const isBm = !!userState.bookmarks[dayNum];
    btn.classList.toggle("done", isDone);
    const metaEl = btn.querySelector(".day-btn-meta");
    if (metaEl) {
      const clean = metaEl.textContent.replace(/^⭐\s*/, "");
      metaEl.textContent = (isBm ? "⭐ " : "") + clean;
    }
  }

  async function openDay(dayNum) {
    currentDayNum = Number(dayNum);
    switchView("study");
    const chKey = findChapterIdForDay(currentDayNum);
    if (chKey) {
      expandedChapters.add(chKey);
      const grp = document.querySelector(`.ch-group[data-ch="${CSS.escape(chKey)}"]`);
      if (grp) {
        ensureChapterMounted(grp);
        grp.classList.remove("collapsed");
        const chev = grp.querySelector(".ch-chevron");
        if (chev) chev.textContent = "▾";
      }
    }
    document.querySelectorAll(".day-btn.active").forEach(b => b.classList.remove("active"));
    const activeBtn = document.querySelector(`.day-btn[data-day="${currentDayNum}"]`);
    if (activeBtn) activeBtn.classList.add("active");
    const box = document.getElementById("lessonContainer");
    box.innerHTML = `<p class="muted">⏳ Đang nạp Day ${currentDayNum}...</p>`;

    const rec = await loadDayData(currentDayNum);
    if (!rec) {
      box.innerHTML = `<h1>Day ${currentDayNum}</h1><p class="warn-box warn">Bài học này chưa được sinh nội dung chi tiết. Hãy chạy bước Tải tài liệu (0-API hoặc API) trong app AskCpl.</p>`;
      return;
    }

    const prov = rec.provenance || {};
    const warns = rec.warnings || [];
    const assets = rec.visual_assets || [];
    const isDone = !!userState.done[currentDayNum];
    const isBm = !!userState.bookmarks[currentDayNum];

    const warnHtml = warns.length
      ? warns.map(w => `<div class="warn-box ${w.severity === "error" ? "" : "warn"}"><strong>[${esc(w.code)}]</strong> ${esc(w.message)}<br><small>💡 ${esc(w.suggested_action || "")}</small></div>`).join("")
      : "";

    const galleryHtml = assets.length
      ? `<h2>🖼️ Hình ảnh &amp; Sơ đồ Minh họa Cục bộ</h2><div class="visual-gallery">` +
        assets.map(a => `<div class="visual-item" data-src="${esc(a.rel_path)}" data-cap="${esc(a.alt || "")} — ${esc(a.credit || "")}">
          <img src="${esc(a.rel_path)}" alt="${esc(a.alt || "")}" loading="lazy">
          <div class="visual-cap"><strong>${esc(a.alt || "Minh họa")}</strong><div class="visual-credit">${esc(a.credit || "")} ${a.license ? "(" + esc(a.license) + ")" : ""}</div></div>
        </div>`).join("") + `</div>`
      : "";

    const idx = allDayOrder.indexOf(currentDayNum);
    const prevDay = idx > 0 ? allDayOrder[idx - 1] : null;
    const nextDay = idx >= 0 && idx + 1 < allDayOrder.length ? allDayOrder[idx + 1] : null;
    const safeBodyHtml = sanitizeLessonHtml(rec.html || "");

    const headerMetaHtml = readerPrefs.bookMode
      ? `<div class="book-breadcrumb">📖 Trang ${rec.day} · ${esc(rec.chapter_title || "")}</div>`
      : `<div class="badge-row">
          <span class="badge info">Day ${rec.day}</span>
          <span class="badge info">${esc(rec.chapter_title || "")}</span>
          <span class="badge ok">Nguồn: ${esc(prov.provider || prov.backend || "local")}</span>
          ${assets.length || (rec.mermaid_blocks || []).length ? `<span class="badge ok">🖼️ ${assets.length} ảnh · ${(rec.mermaid_blocks || []).length} sơ đồ</span>` : `<span class="badge warn">Chưa có hình minh họa</span>`}
          ${warns.length ? `<span class="badge ${warns.some(w => w.severity === "error") ? "err" : "warn"}">⚠ ${warns.length} cảnh báo</span>` : `<span class="badge ok">✅ Sạch cảnh báo</span>`}
        </div>`;

    box.innerHTML = `
      <div class="lesson-header">
        ${headerMetaHtml}
        <h1>${esc(rec.title)}</h1>
        <div class="action-bar">
          ${prevDay ? `<button class="btn" id="prevDayBtn">◀ ${readerPrefs.bookMode ? "Trang" : "Day"} ${prevDay}</button>` : ""}
          <button class="btn done-btn ${isDone ? "is-done" : ""}" id="toggleDoneBtn">${isDone ? "✅ Đã đọc xong" : "☐ Đánh dấu đã đọc"}</button>
          <button class="btn" id="toggleBmBtn">${isBm ? "⭐ Đã lưu Bookmark" : "☆ Bookmark"}</button>
          ${nextDay ? `<button class="btn primary" id="nextDayBtn">${readerPrefs.bookMode ? "Trang" : "Day"} ${nextDay} ▶</button>` : ""}
        </div>
      </div>
      ${readerPrefs.bookMode ? "" : warnHtml}
      ${galleryHtml}
      <div class="lesson-body">${safeBodyHtml}</div>
      <div class="notes-box">
        <h3>📝 Ghi chú nghiên cứu cá nhân (Lưu offline trên trình duyệt)</h3>
        <textarea id="dayNoteInput" placeholder="Ghi lại ý chính, câu hỏi mở rộng, hoặc dữ liệu thực tế của bạn...">${esc(userState.notes[currentDayNum] || "")}</textarea>
      </div>
    `;

    if (window.AskCplMermaidLite) window.AskCplMermaidLite.renderAll(box);
    if (prevDay) document.getElementById("prevDayBtn").onclick = () => openDay(prevDay);
    if (nextDay) document.getElementById("nextDayBtn").onclick = () => openDay(nextDay);

    // Update Done/Bookmark buttons & sidebar in-place (preserves scroll position & note textarea focus!)
    const doneBtn = document.getElementById("toggleDoneBtn");
    doneBtn.onclick = () => {
      const nextVal = !userState.done[currentDayNum];
      userState.done[currentDayNum] = nextVal;
      saveState();
      doneBtn.classList.toggle("is-done", nextVal);
      doneBtn.textContent = readerPrefs.bookMode
        ? (nextVal ? "✅ Đã đọc xong" : "☐ Đánh dấu đã đọc")
        : (nextVal ? "✅ Đã học xong" : "☐ Đánh dấu đã học");
      if (document.getElementById("filterTodoOnly").checked) {
        renderTree();
      } else {
        updateSidebarDayButtonInPlace(currentDayNum);
      }
    };
    const bmBtn = document.getElementById("toggleBmBtn");
    bmBtn.onclick = () => {
      const nextVal = !userState.bookmarks[currentDayNum];
      userState.bookmarks[currentDayNum] = nextVal;
      saveState();
      bmBtn.textContent = nextVal ? "⭐ Đã lưu Bookmark" : "☆ Bookmark";
      updateSidebarDayButtonInPlace(currentDayNum);
    };
    document.getElementById("dayNoteInput").addEventListener("input", e => {
      userState.notes[currentDayNum] = e.target.value;
      saveState();
    });
    box.querySelectorAll(".visual-item").forEach(el => {
      el.addEventListener("click", () => {
        document.getElementById("lightboxImg").src = el.dataset.src;
        document.getElementById("lightboxCaption").textContent = el.dataset.cap;
        document.getElementById("lightbox").style.display = "flex";
      });
    });
    history.replaceState(null, "", "#day-" + currentDayNum);
  }

  // ── Flashcards SM-2 ─────────────────────────────────────────
  function renderFlashcards() {
    const cards = MANIFEST.flashcards || [];
    const stage = document.getElementById("fcStage");
    const now = Date.now();
    const due = cards.filter(c => !userState.srs[c.id] || (userState.srs[c.id].next || 0) <= now);
    document.getElementById("fcMeta").textContent = `Tổng ${cards.length} thẻ · Cần ôn hôm nay: ${due.length} thẻ`;
    if (!cards.length) { stage.innerHTML = '<p class="muted">Chưa có thẻ ghi nhớ nào trong khóa học này.</p>'; return; }
    if (!due.length) {
      stage.innerHTML = `<div class="fc-card"><div class="fc-q">🎉 Bạn đã ôn hết toàn bộ thẻ đến hạn hôm nay!</div><button class="btn primary" id="fcResetAll" style="margin-top:12px;">Ôn lại tất cả</button></div>`;
      document.getElementById("fcResetAll").onclick = () => { userState.srs = {}; saveState(); renderFlashcards(); };
      return;
    }
    const card = due[0];
    stage.innerHTML = `
      <div class="fc-card">
        <div class="muted">Day ${card.day} — ${esc(card.day_title)}</div>
        <div class="fc-q" style="margin-top:8px;">${esc(card.q)}</div>
        <button class="btn primary" id="fcShowBtn" style="margin-top:14px;">👁 Hiện đáp án</button>
        <div class="fc-a" id="fcAns" style="display:none">
          <div>${esc(card.a)}</div>
          <div class="fc-btns">
            <button class="btn" data-q="1">🔴 Quên (10 phút)</button>
            <button class="btn" data-q="3">🟠 Khó (1 ngày)</button>
            <button class="btn primary" data-q="4">🟢 Tốt (3 ngày)</button>
            <button class="btn" data-q="5">🔵 Dễ (7 ngày)</button>
          </div>
        </div>
      </div>`;
    document.getElementById("fcShowBtn").onclick = () => {
      document.getElementById("fcAns").style.display = "block";
      document.getElementById("fcShowBtn").style.display = "none";
    };
    stage.querySelectorAll("[data-q]").forEach(btn => {
      btn.addEventListener("click", () => {
        const quality = Number(btn.dataset.q);
        const cur = userState.srs[card.id] || { reps: 0, interval: 1, ef: 2.5 };
        if (quality < 3) { cur.reps = 0; cur.interval = 0.007; }
        else {
          cur.reps += 1;
          cur.interval = cur.reps === 1 ? (quality === 5 ? 7 : quality === 4 ? 3 : 1) : Math.round(cur.interval * cur.ef);
          cur.ef = Math.max(1.3, cur.ef + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)));
        }
        cur.next = Date.now() + cur.interval * 86400 * 1000;
        userState.srs[card.id] = cur;
        saveState();
        renderFlashcards();
      });
    });
  }

  // ── Warnings Dashboard ──────────────────────────────────────
  function renderWarningsView() {
    const s = WARNINGS.summary || {};
    const list = WARNINGS.warnings || [];
    document.getElementById("warnBadge").textContent = String(list.length);
    document.getElementById("auditSummary").innerHTML = `
      <span class="badge ${s.pass_gate ? "ok" : "err"}">${s.pass_gate ? "✅ PASS GATE" : "🔴 CẦN XỬ LÝ"}</span>
      <span class="badge info">Điểm sức khỏe: ${s.health_score ?? "—"}/100</span>
      <span class="badge err">🔴 Lỗi: ${s.errors || 0}</span>
      <span class="badge warn">🟠 Cảnh báo: ${s.warnings || 0}</span>
      <span class="badge info">🟡 Lưu ý: ${s.infos || 0}</span>
    `;

    const codeSel = document.getElementById("warnCodeFilter");
    if (codeSel.options.length <= 1) {
      Object.keys(s.by_code || {}).forEach(code => {
        const opt = document.createElement("option");
        opt.value = code;
        opt.textContent = `${code} (${s.by_code[code]})`;
        codeSel.appendChild(opt);
      });
    }

    const chRows = (WARNINGS.by_chapter || []).map(ch => `<tr>
      <td>${esc(ch.chapter_title)}</td>
      <td>${ch.day_range && ch.day_range.length ? `Day ${ch.day_range[0]}–${ch.day_range[1]}` : "—"}</td>
      <td>${ch.status === "clean" ? "✅ Sạch" : (ch.status === "error" ? "🔴 Có lỗi" : "🟠 Lưu ý")}</td>
      <td>${ch.errors}</td><td>${ch.warnings}</td>
    </tr>`).join("");
    document.getElementById("chapterHealthTable").innerHTML =
      `<table class="audit-table"><thead><tr><th>Chương</th><th>Dải ngày</th><th>Trạng thái</th><th>🔴 Lỗi</th><th>🟠 Cảnh báo</th></tr></thead><tbody>${chRows}</tbody></table>`;

    const codeF = codeSel.value;
    const sevF = document.getElementById("warnSevFilter").value;
    const filtered = list.filter(w => (!codeF || w.code === codeF) && (!sevF || w.severity === sevF)).slice(0, 150);
    document.getElementById("warningsList").innerHTML = filtered.length
      ? filtered.map(w => `<div class="warn-box ${w.severity === "error" ? "" : "warn"}">
          <strong>[${esc(w.code)}]</strong> · ${esc(w.chapter_title || "Toàn khóa")} ·
          ${w.day ? `<a href="#day-${w.day}" class="jump-day" data-day="${w.day}">Day ${w.day}</a>` : "Cấp Chương"}:
          ${esc(w.message)}<br><small>💡 ${esc(w.suggested_action || "")}</small>
        </div>`).join("")
      : '<p class="muted">Không có cảnh báo nào khớp bộ lọc.</p>';

    document.querySelectorAll(".jump-day").forEach(a => {
      a.addEventListener("click", e => { e.preventDefault(); openDay(Number(a.dataset.day)); });
    });
  }

  // ── Glossary ────────────────────────────────────────────────
  function renderGlossary() {
    document.getElementById("glossBadge").textContent = String(GLOSSARY.length);
    const q = (document.getElementById("glossarySearch").value || "").trim().toLowerCase();
    const filtered = GLOSSARY.filter(g => !q || (g.term + " " + g.definition).toLowerCase().includes(q));
    document.getElementById("glossaryList").innerHTML = filtered.length
      ? filtered.map(g => `<div class="gloss-item">
          <strong>${esc(g.term)}</strong>: ${esc(g.definition)}
          <div class="gloss-days">Xuất hiện tại: ${(g.days || []).map(d => `<a data-day="${d}">Day ${d}</a>`).join("")}</div>
        </div>`).join("")
      : '<p class="muted">Chưa có thuật ngữ phù hợp.</p>';
    document.querySelectorAll(".gloss-days a").forEach(a => {
      a.addEventListener("click", () => openDay(Number(a.dataset.day)));
    });
  }

  function switchView(name) {
    document.querySelectorAll(".nav-btn").forEach(b => b.classList.toggle("active", b.dataset.view === name));
    document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === "view-" + name));
    if (name === "flashcards") renderFlashcards();
    if (name === "warnings") renderWarningsView();
    if (name === "glossary") renderGlossary();
  }

  // ── Event Delegation for Curriculum Tree (scales smoothly to 6,410+ days) ──
  const treeEl = document.getElementById("curriculumTree");
  if (treeEl) {
    treeEl.addEventListener("click", (e) => {
      const dayBtn = e.target.closest(".day-btn");
      if (dayBtn) {
        openDay(Number(dayBtn.dataset.day));
        return;
      }
      const header = e.target.closest(".ch-header");
      if (header) {
        const grp = header.parentElement;
        const key = grp.dataset.ch;
        const willExpand = grp.classList.contains("collapsed");
        if (willExpand) ensureChapterMounted(grp);
        const nowCollapsed = grp.classList.toggle("collapsed");
        const chev = header.querySelector(".ch-chevron");
        if (chev) chev.textContent = nowCollapsed ? "▸" : "▾";
        if (nowCollapsed) expandedChapters.delete(key);
        else expandedChapters.add(key);
      }
    });
  }

  // ── Init ────────────────────────────────────────────────────
  document.getElementById("courseTitle").textContent = "📚 " + ((MANIFEST.course && MANIFEST.course.title) || "AskCpl Offline Course");
  const st = MANIFEST.stats || {};
  const modPart = (st.total_modules && st.total_modules > 1) ? `${st.total_modules} Phần · ` : "";
  document.getElementById("courseStats").textContent =
    `${modPart}${st.total_chapters || 0} Chương · ${st.generated_days || 0}/${st.total_days || 0} bài đã sinh · Điểm chất lượng: ${st.health_score ?? "—"}/100`;

  initModuleFilter();
  applyReaderPrefs();
  document.querySelectorAll(".nav-btn[data-view]").forEach(b => b.addEventListener("click", () => switchView(b.dataset.view)));
  const bookBtn = document.getElementById("bookModeBtn");
  if (bookBtn) {
    bookBtn.addEventListener("click", () => {
      readerPrefs.bookMode = !readerPrefs.bookMode;
      saveReaderPrefs();
      applyReaderPrefs();
      if (currentDayNum) openDay(currentDayNum);
    });
  }
  document.querySelectorAll(".theme-chip[data-theme]").forEach(btn => {
    btn.addEventListener("click", () => {
      readerPrefs.theme = btn.dataset.theme;
      saveReaderPrefs();
      applyReaderPrefs();
    });
  });
  const decBtn = document.getElementById("fontDecBtn");
  const incBtn = document.getElementById("fontIncBtn");
  if (decBtn) decBtn.addEventListener("click", () => {
    readerPrefs.fontSize = Math.max(14, readerPrefs.fontSize - 1);
    saveReaderPrefs();
    applyReaderPrefs();
  });
  if (incBtn) incBtn.addEventListener("click", () => {
    readerPrefs.fontSize = Math.min(26, readerPrefs.fontSize + 1);
    saveReaderPrefs();
    applyReaderPrefs();
  });
  document.getElementById("searchInput").addEventListener("input", debounce(renderTree, 150));
  const filterModEl = document.getElementById("filterModule");
  if (filterModEl) filterModEl.addEventListener("change", () => {
    if (filterModEl.value) {
      const firstCh = (MANIFEST.chapters || []).find(c => c.module_id === filterModEl.value);
      if (firstCh) expandedChapters.add(firstCh.chapter_id || firstCh.title);
    }
    renderTree();
  });
  const toggleAllBtn = document.getElementById("toggleAllChaptersBtn");
  if (toggleAllBtn) {
    toggleAllBtn.addEventListener("click", () => {
      const groups = Array.from(document.querySelectorAll("#curriculumTree .ch-group"));
      const anyCollapsed = groups.some(g => g.classList.contains("collapsed"));
      groups.forEach(g => {
        const key = g.dataset.ch;
        if (anyCollapsed) ensureChapterMounted(g);
        g.classList.toggle("collapsed", !anyCollapsed);
        const chev = g.querySelector(".ch-chevron");
        if (chev) chev.textContent = anyCollapsed ? "▾" : "▸";
        if (anyCollapsed) expandedChapters.add(key);
        else expandedChapters.delete(key);
      });
      autoCollapseLarge = !anyCollapsed;
      toggleAllBtn.textContent = anyCollapsed ? "⊟ Thu gọn" : "⊞ Mở hết";
    });
  }
  document.getElementById("filterWarnOnly").addEventListener("change", renderTree);
  document.getElementById("filterTodoOnly").addEventListener("change", renderTree);
  document.getElementById("warnCodeFilter").addEventListener("change", renderWarningsView);
  document.getElementById("warnSevFilter").addEventListener("change", renderWarningsView);
  document.getElementById("glossarySearch").addEventListener("input", debounce(renderGlossary, 150));
  document.getElementById("lightboxClose").onclick = () => { document.getElementById("lightbox").style.display = "none"; };
  document.getElementById("lightbox").addEventListener("click", e => { if (e.target.id === "lightbox") e.target.style.display = "none"; });

  document.getElementById("exportProgressBtn").onclick = () => {
    const blob = new Blob([JSON.stringify(userState, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "askcpl_study_progress.json";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  document.getElementById("importProgressBtn").onclick = () => document.getElementById("importProgressFile").click();
  document.getElementById("importProgressFile").addEventListener("change", e => {
    const f = e.target.files[0]; if (!f) return;
    const r = new FileReader();
    r.onload = () => {
      try { userState = Object.assign({ done: {}, bookmarks: {}, notes: {}, srs: {} }, JSON.parse(r.result)); saveState(); renderTree(); } catch (err) {}
    };
    r.readAsText(f, "utf-8");
  });

  if (location.protocol !== "file:") {
    const ml = document.createElement("link");
    ml.rel = "manifest";
    ml.href = "manifest.json";
    document.head.appendChild(ml);
    if ("serviceWorker" in navigator) {
      navigator.serviceWorker.register("./sw.js").catch(() => {});
    }
  }

  renderTree();
  renderWarningsView();
  renderGlossary();

  const hashDay = (location.hash.match(/#day-(\d+)/) || [])[1];
  const firstGen = SEARCH.length ? SEARCH[0].day : (allDayOrder[0] || null);
  if (hashDay) openDay(Number(hashDay));
  else if (firstGen) openDay(Number(firstGen));
})();
