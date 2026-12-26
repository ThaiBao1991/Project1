let currentLanguage = "";
// Tăng chuỗi này mỗi lần nội dung ngày thay đổi để bỏ qua HTTP/CDN cache cũ.
const COURSE_DATA_VERSION = "2026-12-10-ja1";
const LAST_STATE_KEY = "vocabapp_last_state_v1";
const LAST_VIEW_KEY = "vocabapp_last_view_v1";
let languageLoadToken = 0;
let courseLoadToken = 0;
let courseRenderToken = 0;
let pendingDay = 0;
let courseDayNumbers = [];
let currentView = "list";   // view đang hiện (Gói 10: dùng để nạp lại khóa học khi đổi ngôn ngữ)
let vocabularies = [];
let filteredVocabs = [];
let vocabCache = {};        // slug -> mảng từ vựng (cache RAM theo phiên)
let vocabLoading = {};      // slug -> Promise đang tải
let flashcardIndex = 0;

// Pagination for Lazy Loading
let currentPage = 1;
// paths.js (script load TRƯỚC) đã khai `const VOCAB_SLUG` toàn cục.
// KHÔNG được khai lại cùng tên bằng var/const/function — mọi cách đều ném
// SyntaxError "Identifier 'VOCAB_SLUG' has already been declared" NGAY khi
// instantiate ⇒ toàn bộ script.js chết (mọi hàm undefined). Dùng alias nội bộ.
const slugOf = (typeof VOCAB_SLUG === "function")
    ? VOCAB_SLUG
    : (s) => String(s || "").trim().toLowerCase().replace(/\s+/g, "_");

const ITEMS_PER_PAGE = 30;

const langSelect = document.getElementById("language-select");
const searchInput = document.getElementById("search-input");
const clearSearchBtn = document.getElementById("clear-search");
const filterTopic = document.getElementById("filter-topic");
const filterType = document.getElementById("filter-type");
const filterDate = document.getElementById("filter-date");
const listContainer = document.getElementById("vocab-list");
const loadMoreTrigger = document.getElementById("load-more-trigger");

const btnList = document.getElementById("btn-list");
const btnFlashcard = document.getElementById("btn-flashcard");
const btnCourse = document.getElementById("btn-course");
const viewList = document.getElementById("list-view");
const viewFlashcard = document.getElementById("flashcard-view");
const viewCourse = document.getElementById("course-view");

// ─── Chuyển đổi view 4 chiều (+ Ôn tập SM-2 — Gói 3) ─────────────────────────
const btnReview = document.getElementById("btn-review");
const viewReview = document.getElementById("review-view");

async function switchView(name, opts = {}) {
    GuidedLesson.stop();
    document.body.dataset.view = name;
    currentView = name;
    try { localStorage.setItem(LAST_VIEW_KEY, name); } catch (e) { }
    const views = {
        list:      [btnList, viewList],
        flashcard: [btnFlashcard, viewFlashcard],
        course:    [btnCourse, viewCourse],
        review:    [btnReview, viewReview],
    };
    Object.entries(views).forEach(([key, [b, v]]) => {
        if (!b || !v) return;
        b.classList.toggle("active", key === name);
        v.classList.toggle("active", key === name);
        b.setAttribute("aria-selected", key === name ? "true" : "false");
    });
    if (name === "course") {
        if (!opts.skipEnsure) {
            // Không await: chuyển view phải tức thì; lỗi cũng phải mở khoá ô ngày.
            ensureCourseLoaded().catch(() => {
                if (dayInput) dayInput.disabled = false;
            });
        }
        return;
    }
    // Các view còn lại mới cần danh sách từ vựng đầy đủ (5–7 MB) ⇒ tải lazy.
    try { await ensureVocabLoaded(currentLanguage); } catch (e) { }
    if (name === "list") {
        populateFilters();
        applyFilters();
    }
    if (name === "flashcard") renderFlashcard();
    if (name === "review") loadSrsQueue();
}

// ─── Helper: escape HTML để an toàn khi dùng innerHTML ───────────────────────
function escapeHtml(str) {
    if (!str) return "";
    return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
}

// ─── Markdown mini-renderer (Gói 3 — 2026-11-12) ────────────────────────────────
// TRƯỚC: `marked.parse()` + `DOMPurify.sanitize()` tải từ CDN jsdelivr.
//   ① Mất mạng / CDN bị chặn ⇒ `marked` undefined ở top-level ⇒ script.js CHẾT
//      HOÀN TOÀN ⇒ trang trắng (app local-first lại phụ thuộc mạng ngoài).
//   ② Nếu DOMPurify lỗi nhưng marked tải được ⇒ innerHTML THÔ của nội dung AI
//      (stored XSS trong app local).
// NAY: tự escape trước, rồi áp markdown cơ bản ⇒ không mạng, không XSS.
function formatText(str) {
    if (!str) return "";
    let t = escapeHtml(String(str));
    // code inline
    t = t.replace(/`([^`\n]+)`/g, "<code>$1</code>");
    // **đậm** / *nghiêng*
    t = t.replace(/\*\*([^*\n]+)\*\*/g, "<strong>$1</strong>");
    t = t.replace(/(^|[\s(])\*([^*\n]+)\*(?=[\s).,;:!?]|$)/g, "$1<em>$2</em>");
    // gạch ngang
    t = t.replace(/~~([^~\n]+)~~/g, "<del>$1</del>");
    // link an toàn (chỉ http/https)
    t = t.replace(/\[([^\]\n]+)\]\((https?:\/\/[^)\s]+)\)/g,
                  '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
    // dòng mới → <br>
    t = t.replace(/\r\n/g, "\n").replace(/\n/g, "<br>");
    return t;
}

// Fetch languages list
function getLastState() {
    try {
        return JSON.parse(localStorage.getItem(LAST_STATE_KEY) || "{}") || {};
    } catch (e) { return {}; }
}

/** fetch có timeout — tránh UI kẹt "đang tải" khi mạng/server chậm. */
function fetchWithTimeout(url, opts = {}, timeoutMs = 10000) {
    if (typeof AbortController === "undefined") return fetch(url, opts);
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), timeoutMs);
    return fetch(url, Object.assign({}, opts, { signal: ctrl.signal }))
        .finally(() => clearTimeout(timer));
}

async function init() {
    try {
        let res = await fetch("data/index.json").catch(() => null);
        if (!res || !res.ok) {
            res = await fetch("../data/index.json").catch(() => null);
        }
        if (!res || !res.ok) throw new Error("Could not load index.json");
        const data = await res.json();
        
        langSelect.innerHTML = "";
        if (data.languages && data.languages.length > 0) {
            // Gói 3: dùng tên hiển thị đẹp nếu server có ("names").
            const names = data.names || {};
            data.languages.forEach(lang => {
                const opt = document.createElement("option");
                opt.value = lang;
                opt.textContent = names[lang] || lang;
                langSelect.appendChild(opt);
            });
            // Khôi phục ngôn ngữ + view lần trước (nếu còn hợp lệ).
            const last = getLastState();
            const link = new URLSearchParams(location.search);
            const requested = link.get("lang");
            const chosen = data.languages.includes(requested) ? requested : (last.lang && data.languages.includes(last.lang))
                ? last.lang : data.languages[0];
            const linkedDay = Number(link.get("day"));
            const linked = data.languages.includes(requested) && Number.isInteger(linkedDay) && linkedDay >= 1 && linkedDay <= 2520;
            const lastView = linked ? "course" : localStorage.getItem(LAST_VIEW_KEY) || "course";
            currentView = ["course","list","review","flashcard"].includes(lastView) ? lastView : "course";
            langSelect.value = chosen;
            await loadLanguage(chosen, linked ? linkedDay : 0);
            await switchView(currentView, { skipEnsure: true });
        } else {
            langSelect.innerHTML = "<option>Chưa có khóa học nào</option>";
        }
    } catch (e) {
        // Dữ liệu (từ vựng/ảnh/audio) nằm LOCAL trong data/ của máy — trang
        // phải qua server nội bộ app (127.0.0.1:5690). KHÔNG cần GitHub.
        langSelect.innerHTML = (location.protocol === "file:")
            ? "<option>⚠ Mở sai cách (file://) — mở app VocabApp rồi vào 127.0.0.1:5690/index</option>"
            : "<option>⚠ Không tải được dữ liệu local — mở qua app VocabApp (127.0.0.1:5690)</option>";
        console.error(e);
    }
}

/** Tải danh sách từ vựng đầy đủ theo nhu cầu (list/flashcard/review).
 *  View "Khóa học AI" chỉ cần index + day JSON nên KHÔNG tải file 5–7 MB. */
async function ensureVocabLoaded(lang) {
    const key = slugOf(lang);
    if (!key) return [];
    if (vocabCache[key]) {
        vocabularies = vocabCache[key];
        return vocabCache[key];
    }
    if (vocabLoading[key]) {
        const d = await vocabLoading[key];
        if (slugOf(currentLanguage) === key) vocabularies = d;
        return d;
    }
    vocabLoading[key] = (async () => {
        let res = await fetch(`data/${key}.json`).catch(() => null);const jvsStatic=!!res?.ok;
        if (!res || !res.ok) res = await fetch(`../data/${key}.json`).catch(() => null);
        if (!res || !res.ok) throw new Error("Could not load vocab data");
        const data = await res.json();
        const list = data.vocabularies || [];
        if(jvsStatic && key==="tiếng_nhật" && Array.isArray(list))jvsFlatExports.add(list);
        vocabCache[key] = list;
        return list;
    })();
    try {
        const d = await vocabLoading[key];
        if (slugOf(currentLanguage) === key) vocabularies = d;
        return d;
    } finally {
        delete vocabLoading[key];
    }
}

async function loadLanguage(lang, initialDay = 0) {
    GuidedLesson.stop();
    const token = ++languageLoadToken;
    currentLanguage = lang;
    try { localStorage.setItem("vocabapp_last_lang", lang); } catch (e) { }
    if (langSelect) langSelect.value = lang;
    // Reset cache khóa học AI theo ngôn ngữ mới (tránh dữ liệu khóa cũ).
    courseData = null;
    courseSlug = "";
    courseIndex = null;
    courseDayCache = {};
    staticCourseMeta = null;
    staticMediaMap = {};
    pendingDay = initialDay;
    const key = slugOf(lang);
    vocabularies = vocabCache[key] || [];
    filteredVocabs = [];
    if (currentView === "course") {
        // Chỉ tải index + 1 ngày; KHÔNG tải file từ vựng 5–7 MB.
        try { await ensureCourseLoaded(); } catch (e) {
            console.error(e);
            if (dayInput) dayInput.disabled = false;
        }
        return;
    }
    try {
        await ensureVocabLoaded(lang);
        if (token !== languageLoadToken) return;
        populateFilters();
        applyFilters();
        if (currentView === "flashcard") renderFlashcard();
        if (currentView === "review") loadSrsQueue();
    } catch (e) {
        console.error(e);
        listContainer.innerHTML = (location.protocol === "file:")
            ? "<p>⚠ Mở sai cách (file://) — dữ liệu đọc từ máy qua app VocabApp: vào <b>http://127.0.0.1:5690/index</b></p>"
            : "<p>⚠ Không tải được dữ liệu local — mở app VocabApp rồi vào <b>http://127.0.0.1:5690/index</b></p>";
    }
}

function populateFilters() {
    const topics = new Set();
    const types = new Set();
    const dates = new Set();
    
    vocabularies.forEach(v => {
        if(v.topic) topics.add(v.topic);
        if(v.word_type) types.add(v.word_type);
        if(v.date_tag) dates.add(v.date_tag);
    });
    
    filterTopic.innerHTML = '<option value="">All Topics</option>' + Array.from(topics).map(t => `<option value="${escapeHtml(t)}">${escapeHtml(t)}</option>`).join("");
    filterType.innerHTML  = '<option value="">All Types</option>'  + Array.from(types).map(t => `<option value="${escapeHtml(t)}">${escapeHtml(t)}</option>`).join("");
    filterDate.innerHTML  = '<option value="">All Dates</option>'  + Array.from(dates).map(t => `<option value="${escapeHtml(t)}">${escapeHtml(t)}</option>`).join("");
}

function applyFilters() {
    const q = searchInput.value.toLowerCase();
    const tTopic = filterTopic.value;
    const tType = filterType.value;
    const tDate = filterDate.value;
    
    // Toggle Clear button visibility
    // Gói 3: <button> dùng thuộc tính `hidden` (đúng ngữ nghĩa) thay vì display.
    clearSearchBtn.hidden = !(q.length > 0);
    
    filteredVocabs = vocabularies.filter(v => {
        if (tTopic && v.topic !== tTopic) return false;
        if (tType && v.word_type !== tType) return false;
        if (tDate && v.date_tag !== tDate) return false;
        if (q) {
            const haystack = `${v.word} ${v.meaning} ${v.pronunciation} ${v.example} ${v.example_meaning} ${v.note}`.toLowerCase();
            if (!haystack.includes(q)) return false;
        }
        return true;
    });
    
    renderList(true); // reset list
    flashcardIndex = 0;
    renderFlashcard();
}


// Japanese display-only pronunciation labels. A cached/generated ipa_ev is not a verification.
function jaPronRows(v, trusted=true) {
    if (!v || typeof v !== "object" || Array.isArray(v)) return [];
    const txt=k=>typeof v[k]==="string"?v[k].trim():"";
    const [p,rd,word,ipa,ev]=["pronunciation","reading","word","ipa","ipa_ev"].map(txt);
    const rows=[],seen=new Set([rd,word].filter(Boolean));
    const notation=x=>/^(?:\/[^/\r\n]+\/|\[[^\[\]\r\n]+\])$/u.test(x) && !x.includes("\n") && !x.includes("\r");
    if(p){
        let label;
        if(!trusted) label="Cách đọc (tham khảo)";
        else if(/^[A-Za-z\u00c0-\u024f\u1e00-\u1eff\u0300-\u036f'’ .-]+$/u.test(p)&&/[A-Za-z\u00c0-\u024f\u1e00-\u1eff]/u.test(p))label="Rōmaji (chữ Latinh)";
        else if(/[\u3040-\u30ff\u3400-\u9fff]/u.test(p)&&/[A-Za-z]/u.test(p))label="Cách đọc (chữ Nhật/rōmaji)";
        else if(/^[\u3040-\u30ff\u3000\s]+$/u.test(p))label="Kana (chữ Nhật)";
        else if(notation(p))label="Phiên âm tham khảo (chưa xác minh)";
        else label="Cách đọc";
        rows.push([label,p]);seen.add(p);
    }
    // No independently attested IPA value exists in the installed JA course.
    // A generic URL or substring quote is not a reading-bound verification.
    for(const val of [ipa,ev]){
        if(val&&!seen.has(val)){rows.push(["Phiên âm tham khảo (chưa xác minh)",val]);seen.add(val);}
    }
    return rows;
}
function jaPronText(v,trusted=true){return jaPronRows(v,trusted).map(([label,value])=>label+": "+value).join(" · ");}
function jaPronHtml(v,trusted=true){return jaPronRows(v,trusted).map(([label,value])=>'<div class="vocab-pronunciation" title="'+escapeHtml(label)+'">'+escapeHtml(label)+": "+escapeHtml(value)+'</div>').join("");}

function renderList(reset = true) {
    if (reset) {
        listContainer.innerHTML = "";
        currentPage = 1;
    }
    
    if (filteredVocabs.length === 0) {
        listContainer.innerHTML = "<p style='color:var(--text-muted);padding:20px;text-align:center;'>Không tìm thấy từ vựng nào phù hợp.</p>";
        loadMoreTrigger.textContent = "";
        return;
    }
    
    const startIndex = (currentPage - 1) * ITEMS_PER_PAGE;
    const endIndex = Math.min(startIndex + ITEMS_PER_PAGE, filteredVocabs.length);
    const itemsToRender = filteredVocabs.slice(startIndex, endIndex);
    
    if (itemsToRender.length === 0) return;
    
    itemsToRender.forEach((v, relativeIdx) => {
        const item = document.createElement("div");
        item.className = "vocab-item";
        const idx = startIndex + relativeIdx;

        const hasExample = v.example && v.example.trim() !== "";

        item.innerHTML = `
            <div class="vocab-header">
                <div>
                    <div class="vocab-word">${escapeHtml(v.word)}</div>
                    ${slugOf(currentLanguage)==="tiếng_nhật" ? jaPronHtml({pronunciation:v.pronunciation},vocabularies===vocabCache["tiếng_nhật"]) : (v.pronunciation ? `<div class="vocab-pronunciation">/${escapeHtml(v.pronunciation)}/</div>` : "")}
                </div>
                ${v.word_type ? `<span class="badge">${escapeHtml(v.word_type)}</span>` : ""}
            </div>
            <div class="vocab-meaning">${formatText(v.meaning)}</div>
            ${hasExample ? `
            <button class="toggle-example-btn" data-idx="${idx}" data-open="false">📖 Xem ví dụ</button>
            <div class="vocab-example" id="example-block-${idx}">
                <div class="vocab-example-content">
                    ${formatText(v.example)}
                    ${v.example_meaning ? `<div class="vocab-example-meaning">${formatText(v.example_meaning)}</div>` : ""}
                </div>
            </div>` : ""}
        `;
        listContainer.appendChild(item);
    });

    // Handle Example Toggle with Smooth Accordion
    const toggleBtns = listContainer.querySelectorAll(".toggle-example-btn");
    // Only bind events to newly added buttons
    for (let i = toggleBtns.length - itemsToRender.length; i < toggleBtns.length; i++) {
        if (i < 0) continue;
        const btn = toggleBtns[i];
        btn.addEventListener("click", function() {
            const block = document.getElementById(`example-block-${this.dataset.idx}`);
            const isOpen = this.dataset.open === "true";
            if (isOpen) {
                block.classList.remove("expanded");
                this.textContent = "📖 Xem ví dụ";
                this.dataset.open = "false";
            } else {
                block.classList.add("expanded");
                this.textContent = "🔼 Ẩn ví dụ";
                this.dataset.open = "true";
            }
        });
    }
    
    if (endIndex >= filteredVocabs.length) {
        loadMoreTrigger.textContent = "Hết danh sách";
    } else {
        loadMoreTrigger.textContent = "Đang tải thêm...";
    }
}

// Intersection Observer for Lazy Loading
const listObserver = new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting && filteredVocabs.length > currentPage * ITEMS_PER_PAGE) {
        currentPage++;
        renderList(false);
    }
}, { rootMargin: "100px" });
if (loadMoreTrigger) listObserver.observe(loadMoreTrigger);

// ─── Flashcard logic ──────────────────────────────────────────────────────────
const fcCard    = document.getElementById("flashcard");
const fcWord    = document.getElementById("fc-word");
const fcPron    = document.getElementById("fc-pronunciation");
const fcType    = document.getElementById("fc-type");
const fcMean    = document.getElementById("fc-meaning");
const fcEx      = document.getElementById("fc-example");
const fcExMean  = document.getElementById("fc-example-meaning");
const fcCounter = document.getElementById("fc-counter");
const fcAudioBox = document.getElementById("fc-audio-box");
const fcAudio   = document.getElementById("fc-audio");
const btnPlayAudio = document.getElementById("btn-play-audio");

const JVS_FLAT="ja-verified-flat-v1";
function jvsFlatIntent(v){return v&&(Object.hasOwn(v,"editorial_audio_flat_mode")||Object.hasOwn(v,"course_audio_origin"))}
function jvsFlatExpected(d,w,i){const get=(o,k)=>Object.hasOwn(o,k)?o[k]:"";return {word:get(w,"word"),meaning:get(w,"meaning_vi"),reading:w.reading||get(w,"pronunciation"),type:w.part_of_speech||get(w,"pos"),topic:d.topic||get(d,"title"),date_tag:"Day "+d.day,example:get(w,"example_sentence"),image_ref:get(w,"image_ref"),audio_ref:get(w,"audio_ref"),pronunciation:get(w,"pronunciation"),meaning_audio_ref:get(w,"meaning_audio_ref"),editorial_audio_flat_mode:JVS_FLAT,course_audio_origin:{kind:JVS_FLAT,day:d.day,revision:d.reference_quiz_revision,slot:i}}}
async function jvsFlatData(v){
 if(!jvsFlatIntent(v))return null;
 try{
  const o=v.course_audio_origin,i=o.slot,n=o.day;if(!Number.isInteger(n)||n<1||n>9999||!Number.isInteger(i)||i<0||i>=160)return null;
  const u=new URL("./data/"+encodeURIComponent("tiếng_nhật")+"/day/"+String(n).padStart(4,"0")+".json",document.baseURI);
  if(u.origin!==location.origin)return null;const resp=await fetch(u,{redirect:"error",credentials:"same-origin"});if(!resp.ok||Number(resp.headers.get("Content-Length")||0)>1500000)return null;
  const bytes=await resp.arrayBuffer();if(bytes.byteLength>1500000)return null;const d=JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(bytes)),w=d?.vocab?.[i];if(!w||n!==d.day||d.reference_quiz_revision!==o.revision)return null;
  for(const [k,val] of Object.entries(jvsFlatExpected(d,w,i)))if(!Object.hasOwn(v,k)||JSON.stringify(s681Canonical(v[k]))!==JSON.stringify(s681Canonical(val)))return null;
  const m=await jvsBind("tiếng_nhật",d);return m?.vocab[i]||null;
 }catch(_){return null}
}
function jvsFlatMark(v){
 btnPlayAudio.disabled=true;btnPlayAudio.hidden=true;btnPlayAudio.dataset.ttsMode="verified-flat";delete btnPlayAudio.dataset.ttsWord;fcAudio.pause();fcAudio.removeAttribute("src");fcAudioBox.style.display="block";
 const row=document.createElement("div");row.className="jvs-flat-controls";row.setAttribute("aria-live","polite");row.textContent="Đang kiểm bản ghi của đúng thẻ…";fcAudioBox.appendChild(row);
 void jvsFlatData(v).then(c=>{if(!row.isConnected||filteredVocabs[flashcardIndex]!==v||slugOf(currentLanguage)!=="tiếng_nhật")return;row.innerHTML=jvsCue(c?.[0],"Từ tiếng Nhật",c)+jvsCue(c?.[1],"Nghĩa tiếng Việt",c);void s681Hydrate(row)}).catch(()=>{if(row.isConnected)row.textContent="Không xác minh được bản ghi của thẻ này."});
}

const jvsFlatExports=new WeakSet();
function jvsFlatOfficialLegacy(v) {
 return jvsFlatExports.has(vocabularies)&&v&&!Object.hasOwn(v,'id')&&/^Day [1-9][0-9]{0,3}$/.test(v.date_tag||"")&&["word","reading","meaning","topic","example","image_ref","audio_ref"].every(k=>Object.hasOwn(v,k));
}
async function jvsFlatStale(v){
 try {
  const n=Number(v.date_tag.slice(4));if(!Number.isInteger(n)||n<1||n>9999)return true;
  async function doc(path,max,optional=false){
   const u=new URL(path,document.baseURI);if(u.origin!==location.origin)throw Error();
   const r=await fetch(u,{credentials:"same-origin",redirect:"error"});
   if(optional&&r.status===404)return null;
   if(!r.ok||Number(r.headers.get("Content-Length")||0)>max)throw Error();
   const b=await r.arrayBuffer();if(!b.byteLength||b.byteLength>max)throw Error();
   return JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(b));
  }
  const base="./data/"+encodeURIComponent("tiếng_nhật")+"/";
  const [idx,d,ci]=await Promise.all([doc("./ja-audio-slots/index-v1.json",1048576,true),doc(base+"day/"+String(n).padStart(4,"0")+".json",1500000),doc(base+"index.json",2000000)]);
  if(idx&&(idx.schema!=="ja-verified-slot-index-v1"||!idx.entries||typeof idx.entries!=="object"||Array.isArray(idx.entries)||Object.keys(idx.entries).some(k=>k.split(":")[0]===String(n))))return true;
  if(!d||d.day!==n||!Array.isArray(d.vocab)||Object.hasOwn(d,"editorial_audio_policy")||Object.hasOwn(d,"editorial_audio_slot_mode"))return true;
  const matches=Array.isArray(ci?.days)?ci.days.filter(x=>x.day===n):[];if(matches.length!==1)return true;
  const m=matches[0];if((m.reference_quiz_revision||"")!==(d.reference_quiz_revision||"")||m.title!==d.title||m.n_vocab!==d.vocab.length)return true;
  return d.vocab.filter((w,i)=>{const x=jvsFlatExpected(d,w,i);return ["word","meaning","reading","type","topic","date_tag","example","image_ref","audio_ref"].every(k=>Object.hasOwn(v,k)&&(v[k]===x[k]||(k==="image_ref"&&[null,""].includes(v[k])&&[null,""].includes(x[k]))))}).length!==1;
 }catch(_){return true}
}
function jvsLegacyWait(v){
 btnPlayAudio.disabled=true;btnPlayAudio.hidden=true;btnPlayAudio.dataset.ttsMode="verified-flat";delete btnPlayAudio.dataset.ttsWord;fcAudio.pause();fcAudio.removeAttribute("src");fcAudioBox.style.display="block";
 const r=document.createElement("div");r.className="jvs-flat-controls";r.textContent="Đang đối chiếu phiên bản thẻ…";fcAudioBox.appendChild(r);
 void jvsFlatStale(v).then(stale=>{if(!r.isConnected||filteredVocabs[flashcardIndex]!==v)return;if(stale)r.textContent="Thẻ của bản cũ hoặc chưa đối chiếu được. Tải lại danh sách khi có mạng; không dùng giọng đọc thay.";else renderFlashcard(v)}).catch(()=>{if(r.isConnected)r.textContent="Không xác minh được phiên bản của thẻ."});
}

function renderFlashcard(verifiedLegacy=null) {
    fcAudioBox.querySelector(".jvs-flat-controls")?.remove();btnPlayAudio.hidden=false;btnPlayAudio.disabled=false;
    fcCard.classList.remove("is-flipped");
    if (filteredVocabs.length === 0) {
        fcWord.textContent = "Không có thẻ";
        fcPron.textContent = "";
        fcType.textContent = "";
        fcMean.innerHTML = "Hãy thử thay đổi bộ lọc";
        fcEx.innerHTML   = "";
        fcExMean.innerHTML = "";
        fcCounter.textContent = "0 / 0";
        fcAudioBox.style.display = "none";
        return;
    }
    
    const v = filteredVocabs[flashcardIndex];

    // Mặt trước
    fcWord.textContent = v.word;
    fcPron.textContent = slugOf(currentLanguage)==="tiếng_nhật"
        ? jaPronText({pronunciation:v.pronunciation},vocabularies===vocabCache["tiếng_nhật"])
        : (v.pronunciation ? `/${v.pronunciation}/` : "");
    fcType.textContent = v.word_type || "";

    // Mặt sau — dùng innerHTML để hiện \n thành xuống dòng
    fcMean.innerHTML   = formatText(v.meaning) || "<em style='color:var(--text-muted)'>Chưa có nghĩa</em>";
    fcEx.innerHTML     = formatText(v.example) || "<em style='color:var(--text-muted)'>Chưa có ví dụ</em>";
    fcExMean.innerHTML = formatText(v.example_meaning) || "";

    fcCounter.textContent = `${flashcardIndex + 1} / ${filteredVocabs.length}`;

    if(slugOf(currentLanguage)==="tiếng_nhật"&&jvsFlatIntent(v)){jvsFlatMark(v);return}
    if(slugOf(currentLanguage)==="tiếng_nhật" && verifiedLegacy!==v && jvsFlatOfficialLegacy(v)){jvsLegacyWait(v);return}

    // ── Audio: MP3 nếu có, fallback Web Speech API ──
    fcAudioBox.style.display = "block"; // luôn hiện nút phát
    if (v.mp3_gdrive_id) {
        fcAudio.src = `https://docs.google.com/uc?export=download&id=${v.mp3_gdrive_id}`;
        btnPlayAudio.title = "Phát MP3 gốc";
        btnPlayAudio.dataset.ttsMode = "mp3";
    } else {
        fcAudio.src = "";
        btnPlayAudio.title = "Đọc bằng TTS (Text-to-Speech)";
        btnPlayAudio.dataset.ttsMode = "tts";
        btnPlayAudio.dataset.ttsWord = v.word;
    }
}

document.getElementById("btn-flip").addEventListener("click", () => {
    fcCard.classList.toggle("is-flipped");
});

fcCard.addEventListener("click", () => {
    fcCard.classList.toggle("is-flipped");
});

document.getElementById("btn-prev").addEventListener("click", () => {
    if (filteredVocabs.length === 0) return;
    flashcardIndex = (flashcardIndex - 1 + filteredVocabs.length) % filteredVocabs.length;
    renderFlashcard();
});

document.getElementById("btn-next").addEventListener("click", () => {
    if (filteredVocabs.length === 0) return;
    flashcardIndex = (flashcardIndex + 1) % filteredVocabs.length;
    renderFlashcard();
});

// ─── Keyboard shortcuts cho Flashcard (Space = lật, ←/→ = chuyển thẻ) ────────
document.addEventListener("keydown", (e) => {
    // Bỏ qua nếu đang gõ trong input/select/textarea hoặc modal luyện viết mở
    const tag = (document.activeElement && document.activeElement.tagName) || "";
    if (/^(INPUT|SELECT|TEXTAREA)$/.test(tag)) return;
    if (writingModal.style.display === "flex") return;
    if (!viewFlashcard.classList.contains("active")) return;

    if (e.code === "Space") {
        e.preventDefault();
        fcCard.classList.toggle("is-flipped");
    } else if (e.key === "ArrowLeft") {
        document.getElementById("btn-prev").click();
    } else if (e.key === "ArrowRight") {
        document.getElementById("btn-next").click();
    }
});

// ─── Language → SpeechSynthesis locale mapping ────────────────────────────
function getLangCode(langName) {
    const name = (langName || "").toLowerCase();
    if (name.includes("anh") || name.includes("english"))   return "en-US";
    if (name.includes("nh\u1eadt") || name.includes("japan")) return "ja-JP";
    if (name.includes("trung") || name.includes("chin"))    return "zh-CN";
    if (name.includes("vi\u1ec7t") || name.includes("viet"))  return "vi-VN";
    if (name.includes("h\u00e0n") || name.includes("korea"))  return "ko-KR";
    if (name.includes("ph\u00e1p") || name.includes("french")) return "fr-FR";
    if (name.includes("\u0111\u1ee9c") || name.includes("german")) return "de-DE";
    return "en-US"; // fallback
}

// ─── Web Speech API TTS ────────────────────────────────────────────────────
function speakWord(word, langCode) {
    if (!window.speechSynthesis) {
        alert("Trình duyệt của bạn không hỗ trợ Text-to-Speech.");
        return;
    }
    window.speechSynthesis.cancel(); // dừng nếu đang đọc
    const utter = new SpeechSynthesisUtterance(word);
    utter.lang = langCode;
    utter.rate = 0.9;  // tốc độ hơi chậm, dễ nghe
    utter.pitch = 1.0;

    // Thử chọn giọng native tốt nhất cho ngôn ngữ đó
    const voices = window.speechSynthesis.getVoices();
    const matched = voices.find(v => v.lang === langCode && !v.name.includes("Google"));
    const googleVoice = voices.find(v => v.lang === langCode);
    utter.voice = matched || googleVoice || null;

    window.speechSynthesis.speak(utter);
}

btnPlayAudio.addEventListener("click", (e) => {
    e.stopPropagation();
    if(btnPlayAudio.dataset.ttsMode==="verified-flat"||btnPlayAudio.disabled)return;
    if (btnPlayAudio.dataset.ttsMode === "tts") {
        const word     = btnPlayAudio.dataset.ttsWord || "";
        const langName = langSelect ? langSelect.value : "";
        speakWord(word, getLangCode(langName));
    } else {
        fcAudio.play();
    }
});

// ─── Debounce helper ──────────────────────────────────────────────────────────
function debounce(func, wait) {
    let timeout;
    return function(...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func.apply(this, args), wait);
    };
}

// ─── Event Listeners ──────────────────────────────────────────────────────────
langSelect.addEventListener("change", (e) => loadLanguage(e.target.value));

// Use debounce for search input
searchInput.addEventListener("input", debounce(applyFilters, 300));
clearSearchBtn.addEventListener("click", () => {
    searchInput.value = "";
    applyFilters();
    searchInput.focus();
});
filterTopic.addEventListener("change", applyFilters);
filterType.addEventListener("change", applyFilters);
filterDate.addEventListener("change", applyFilters);

btnList.addEventListener("click", () => switchView("list"));

btnFlashcard.addEventListener("click", () => switchView("flashcard"));

btnCourse.addEventListener("click", () => {
    courseStudyMode = "today";
    switchView("course");
});

btnReview.addEventListener("click", () => switchView("review"));

// ─── Khóa học AI (lưu database kiểu AskCpl: data/ai_courses/<lang>/course.json) ─
const dayInput = document.getElementById("course-day-input");
const dayGo = document.getElementById("course-day-go");
const dayPrev = document.getElementById("course-day-prev");
const dayNext = document.getElementById("course-day-next");
const dayLabel = document.getElementById("course-day-label");
const courseContent = document.getElementById("course-content");
const progressBadge = document.getElementById("course-progress-badge");

let courseData = null;
let courseSlug = "";
let courseStudyMode = "today";

// Six-turn practice is read-only: never consult or change learner scores.
const jaListenIndexSha = "3e55828c30ec314cde7c5f3f8e828ef03c7e86ee0b2dc4fff86e510f3938921d";
const jaListenBase = "./ja-listen-practice/";
let jaListenIndexRequest = null;
async function jaListenHash(bytes) {
    const raw = await crypto.subtle.digest("SHA-256", bytes);
    return Array.from(new Uint8Array(raw), n => n.toString(16).padStart(2,"0")).join("");
}
function jaListenRows(d) {
    if (!Number.isInteger(d?.day) || d.day<1 || d.day>2520 || !Array.isArray(d.dialogue) || d.dialogue.length!==1) return null;
    const rows=d.dialogue[0]?.turns;
    if (!Array.isArray(rows) || rows.length!==6) return null;
    const out=[];
    for (const t of rows) {
        if (!t) return null;
        const r = /^course-audio\/([0-9a-f]{16})\.mp3$/.exec(t.audio_ref);
        if (!r || r[0]!==t.audio_ref || ![t.speaker,t.line_target,t.line_vi].every(s=>typeof s==="string" && s.trim().length)) return null;
        out.push([t.speaker,t.line_target,t.line_vi,r[1]]);
    }
    return out;
}
async function jaListenIndex() {
    if (!globalThis.crypto?.subtle) return null;
    if (!jaListenIndexRequest) {
        jaListenIndexRequest = (async()=>{
            const r=await fetch(new URL(jaListenBase+"day-signatures.json",document.baseURI),{credentials:"same-origin",redirect:"error"});
            if (!r.ok) throw new Error("index unavailable");
            const bytes=await r.arrayBuffer();
            if (await jaListenHash(bytes)!==jaListenIndexSha) throw new Error("index changed");
            return JSON.parse(new TextDecoder().decode(bytes));
        })().catch(()=>{jaListenIndexRequest=null;return null;});
    }
    return jaListenIndexRequest;
}
async function jaListenCachedEditionFor(url,day) {
    if (!globalThis.caches) return false;
    const response=await caches.match(url);
    if (!response || !response.ok) return false;
    const digest=await jaListenHash(await response.arrayBuffer());
    if (digest==='2ff6404cb0280bd645222e2c1c4b9d373ce82799225ab8a5549761df35e3a6f5') return true;
    if (digest==='f156b013f0df297fb1606f25f1dcb996267cffeff8d5d6c290cf81a3dab4dc0a') return ![4,8,9,10,14,15,16,17,21,22,23,24,25,30,31,32,33,34,37,38,39,41,43,44,45,46,47,49,50,52,53,54,56,57,58,59,60,61,62,63,64,67,68,69,70,71,72,73,74,76,77,79,80,82,83,84,85,86,88,89,92,93,94,96,97,98,99,100,101,103,104,121,122,124,127,128,131,133,134,136,137,139,142,143,146,148,149,151,152,154,157,158,161,163,164,166,167,172,173,176,178,179,181,182,184,187,188,191,193,196,197,199,202,203,206,208,209,211,212,214,217,218,221,223,224,226,227,229,232,233,236,238,239,241,242,244,247,248,251,253,254,256,257,259,262,263,266,268,269,271,272,274,277,278,281,283,284,286,287,289,292,293,296,298,299,301,302,304,307,308,311,313,314,316,317,319,322,323,326,328,329,331,332,334,338,341,343,344,346,347,349,352,353,356,358,359,361,362,364,367,368,371,373,374,376,377,379,382,383,386,388,389,391,392,394,397,398,401,403,404,406,407,409,412,413,418,419,422,424,427,428,431,433,434,436,437,439,442,443,446,449,451,452,454,457,458,461,463,464,466,467,469,472,473,478,479,481,482,484,487,488,491,493,494,496,497,499,502,506,508,509,511,512,514,517,518,521,523,524,526,527,529,532,533,536,538,539,541,542,544,547,548,551,553,554,556,557,559,562,563,566,568,569,572,574,577,578,583,584,586,587,589,592,593,596,598,599,601,602,604,607,608,611,613,614,616,619,623,626,628,629,631,632,634,637,638,641,643,644,646,647,649,652,653,656,658,659,661,662,664,667,668,671,673,674,676,677,682,683,686,688,689,691,692,697,698,701,703,704,706,707,709,712,713,716,719,721,722,724,727,728,731,733,734,736,737,739,742,743,746,748,749,751,752,754,757,758,761,763,764,766,767,769,772,773,776,778,779,781,782,784,787,788,791,793,794,796,797,799,802,803,806,808,809,811,812,814,817,818,821,823,824,826,827,829,832,833,836,838,839,841,842,844,847,848,851,853,854,856,857,859,862,863,866,868,869,871,872,874,877,878,881,884,886,887,889,892,893,896,898,899,901,902,904,907,908,911,913,914,916,917,919,922,923,926,928,931,932,934,937,938,941,943,944,946,947,949,952,953,956,958,959,961,962,964,967,968,971,973,974,976,977,979,982,983,986,988,989,991,992,994,997,998,1001,1003,1004,1006,1007,1009,1012,1013,1016,1018,1019,1021,1022,1024,1027,1028,1031,1033,1034,1036,1037,1039,1042,1043,1046,1048,1049,1051,1052,1054,1057,1058,1061,1063,1064,1066,1067,1069,1072,1073,1076,1078,1079,1081,1082,1084,1087,1088,1091,1093,1094,1096,1097,1099,1102,1103,1106,1108,1109,1112,1117,1118,1121,1123,1124,1126,1127,1129,1133,1136,1138,1139,1141,1142,1144,1147,1148,1151,1153,1154,1156,1157,1159,1162,1163,1166,1169,1171,1174,1177,1178,1181,1183,1184,1186,1187,1189,1192,1196,1198,1199,1201,1202,1204,1208,1211,1213,1214,1216,1217,1219,1223,1226,1228,1229,1231,1234,1237,1238,1241,1243,1244,1246,1247,1249,1252,1253,1256,1258,1259,1261,1262,1264,1267,1268,1271,1273,1274,1276,1277,1279,1282,1283,1286,1288,1289,1291,1292,1294,1297,1298,1301,1303,1304,1306,1307,1309,1312,1313,1316,1318,1319,1321,1322,1324,1327,1331,1333,1334,1336,1337,1339,1342,1343,1346,1348,1349,1351,1352,1354,1357,1358,1361,1363,1364,1366,1369,1372,1373,1376,1378,1379,1381,1382,1384,1387,1388,1391,1393,1394,1396,1397,1399,1402,1406,1409,1412,1414,1421,1423,1424,1427,1432,1433,1438,1439,1441,1442,1444,1447,1448,1451,1453,1454,1456,1457,1565,2422].includes(day);
    if (digest==='d1075ebef13627ff5334f9b37481b737054410b4b3758668e6eb1ecd3b4528b8') return ![4,8,9,10,12,14,15,16,17,19,21,22,23,24,25,26,28,29,30,31,32,33,34,37,38,39,41,43,44,45,46,47,49,50,52,53,54,56,57,58,59,60,61,62,63,64,67,68,69,70,71,72,73,74,76,77,79,80,82,83,84,85,86,88,89,92,93,94,96,97,98,99,100,101,103,104,121,122,124,127,128,131,133,134,136,137,139,142,143,146,148,149,151,152,154,157,158,161,163,164,166,167,172,173,176,178,179,181,182,184,187,188,191,193,196,197,199,202,203,206,208,209,211,212,214,217,218,221,223,224,226,227,229,232,233,236,238,239,241,242,244,247,248,251,253,254,256,257,259,262,263,266,268,269,271,272,274,277,278,281,283,284,286,287,289,292,293,296,298,299,301,302,304,307,308,311,313,314,316,317,319,322,323,326,328,329,331,332,334,338,341,343,344,346,347,349,352,353,356,358,359,361,362,364,367,368,371,373,374,376,377,379,382,383,386,388,389,391,392,394,397,398,401,403,404,406,407,409,412,413,418,419,422,424,427,428,431,433,434,436,437,439,442,443,446,449,451,452,454,457,458,461,463,464,466,467,469,472,473,478,479,481,482,484,487,488,491,493,494,496,497,499,502,506,508,509,511,512,514,517,518,521,523,524,526,527,529,532,533,536,538,539,541,542,544,547,548,551,553,554,556,557,559,562,563,566,568,569,572,574,577,578,583,584,586,587,589,592,593,596,598,599,601,602,604,607,608,611,613,614,616,619,623,626,628,629,631,632,634,637,638,641,643,644,646,647,649,652,653,656,658,659,661,662,664,667,668,671,673,674,676,677,682,683,686,688,689,691,692,697,698,701,703,704,706,707,709,712,713,716,719,721,722,724,727,728,731,733,734,736,737,739,742,743,746,748,749,751,752,754,757,758,761,763,764,766,767,769,772,773,776,778,779,781,782,784,787,788,791,793,794,796,797,799,802,803,806,808,809,811,812,814,817,818,821,823,824,826,827,829,832,833,836,838,839,841,842,844,847,848,851,853,854,856,857,859,862,863,866,868,869,871,872,874,877,878,881,884,886,887,889,892,893,896,898,899,901,902,904,907,908,911,913,914,916,917,919,922,923,926,928,931,932,934,937,938,941,943,944,946,947,949,952,953,956,958,959,961,962,964,967,968,971,973,974,976,977,979,982,983,986,988,989,991,992,994,997,998,1001,1003,1004,1006,1007,1009,1012,1013,1016,1018,1019,1021,1022,1024,1027,1028,1031,1033,1034,1036,1037,1039,1042,1043,1046,1048,1049,1051,1052,1054,1057,1058,1061,1063,1064,1066,1067,1069,1072,1073,1076,1078,1079,1081,1082,1084,1087,1088,1091,1093,1094,1096,1097,1099,1102,1103,1106,1108,1109,1112,1117,1118,1121,1123,1124,1126,1127,1129,1133,1136,1138,1139,1141,1142,1144,1147,1148,1151,1153,1154,1156,1157,1159,1162,1163,1166,1169,1171,1174,1177,1178,1181,1183,1184,1186,1187,1189,1192,1196,1198,1199,1201,1202,1204,1208,1211,1213,1214,1216,1217,1219,1223,1226,1228,1229,1231,1234,1237,1238,1241,1243,1244,1246,1247,1249,1252,1253,1256,1258,1259,1261,1262,1264,1267,1268,1271,1273,1274,1276,1277,1279,1282,1283,1286,1288,1289,1291,1292,1294,1297,1298,1301,1303,1304,1306,1307,1309,1312,1313,1316,1318,1319,1321,1322,1324,1327,1331,1333,1334,1336,1337,1339,1342,1343,1346,1348,1349,1351,1352,1354,1357,1358,1361,1363,1364,1366,1369,1372,1373,1376,1378,1379,1381,1382,1384,1387,1388,1391,1393,1394,1396,1397,1399,1402,1406,1409,1412,1414,1421,1423,1424,1427,1432,1433,1438,1439,1441,1442,1444,1447,1448,1451,1453,1454,1456,1457,1565,2016,2161,2350,2422,2424,2490,2497].includes(day);
    return digest==='44df9d16178c6ba953e1db829019fbf92a0ed8c9dae7d000f8c78178208ef5c8' && ![1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,19,21,22,23,24,25,26,28,29,30,31,32,33,34,37,38,39,41,43,44,45,46,47,49,50,52,53,54,56,57,58,59,60,61,62,63,64,67,68,69,70,71,72,73,74,76,77,79,80,82,83,84,85,86,88,89,92,93,94,96,97,98,99,100,101,103,104,121,122,124,127,128,131,133,134,136,137,139,142,143,146,148,149,151,152,154,157,158,161,163,164,166,167,172,173,176,178,179,181,182,184,187,188,191,193,196,197,199,202,203,206,208,209,211,212,214,217,218,221,223,224,226,227,229,232,233,236,238,239,241,242,244,247,248,251,253,254,256,257,259,262,263,266,268,269,271,272,274,277,278,281,283,284,286,287,289,292,293,296,298,299,301,302,304,307,308,311,313,314,316,317,319,322,323,326,328,329,331,332,334,338,341,343,344,346,347,349,352,353,356,358,359,361,362,364,367,368,371,373,374,376,377,379,382,383,386,388,389,391,392,394,397,398,401,403,404,406,407,409,412,413,418,419,422,424,427,428,431,433,434,436,437,439,442,443,446,449,451,452,454,457,458,461,463,464,466,467,469,472,473,478,479,481,482,484,487,488,491,493,494,496,497,499,502,506,508,509,511,512,514,517,518,521,523,524,526,527,529,532,533,536,538,539,541,542,544,547,548,551,553,554,556,557,559,562,563,566,568,569,572,574,577,578,583,584,586,587,589,592,593,596,598,599,601,602,604,607,608,611,613,614,616,619,623,626,628,629,631,632,634,637,638,641,643,644,646,647,649,652,653,656,658,659,661,662,664,667,668,671,673,674,676,677,682,683,686,688,689,691,692,697,698,701,703,704,706,707,709,712,713,716,719,721,722,724,727,728,731,733,734,736,737,739,742,743,746,748,749,751,752,754,757,758,761,763,764,766,767,769,772,773,776,778,779,781,782,784,787,788,791,793,794,796,797,799,802,803,806,808,809,811,812,814,817,818,821,823,824,826,827,829,832,833,836,838,839,841,842,844,847,848,851,853,854,856,857,859,862,863,866,868,869,871,872,874,877,878,881,884,886,887,889,892,893,896,898,899,901,902,904,907,908,911,913,914,916,917,919,922,923,926,928,931,932,934,937,938,941,943,944,946,947,949,952,953,956,958,959,961,962,964,967,968,971,973,974,976,977,979,982,983,986,988,989,991,992,994,997,998,1001,1003,1004,1006,1007,1009,1012,1013,1016,1018,1019,1021,1022,1024,1027,1028,1031,1033,1034,1036,1037,1039,1042,1043,1046,1048,1049,1051,1052,1054,1057,1058,1061,1063,1064,1066,1067,1069,1072,1073,1076,1078,1079,1081,1082,1084,1087,1088,1091,1093,1094,1096,1097,1099,1102,1103,1106,1108,1109,1112,1117,1118,1121,1123,1124,1126,1127,1129,1133,1136,1138,1139,1141,1142,1144,1147,1148,1151,1153,1154,1156,1157,1159,1162,1163,1166,1169,1171,1174,1177,1178,1181,1183,1184,1186,1187,1189,1192,1196,1198,1199,1201,1202,1204,1208,1211,1213,1214,1216,1217,1219,1223,1226,1228,1229,1231,1234,1237,1238,1241,1243,1244,1246,1247,1249,1252,1253,1256,1258,1259,1261,1262,1264,1267,1268,1271,1273,1274,1276,1277,1279,1282,1283,1286,1288,1289,1291,1292,1294,1297,1298,1301,1303,1304,1306,1307,1309,1312,1313,1316,1318,1319,1321,1322,1324,1327,1331,1333,1334,1336,1337,1339,1342,1343,1346,1348,1349,1351,1352,1354,1357,1358,1361,1363,1364,1366,1369,1372,1373,1376,1378,1379,1381,1382,1384,1387,1388,1391,1393,1394,1396,1397,1399,1402,1406,1409,1412,1414,1421,1423,1424,1427,1432,1433,1438,1439,1441,1442,1444,1447,1448,1451,1453,1454,1456,1457,1565,2016,2161,2350,2422,2424,2490,2497].includes(day);
}
async function offerJaListen(nav,slug,day,d) {
    if (slug!=="tiếng_nhật" || Number(day)!==d?.day) return;
    try {
        const rows=jaListenRows(d);
        if (!rows) return;
        const table=await jaListenIndex();
        if (!table?.[d.day] || await jaListenHash(new TextEncoder().encode(JSON.stringify(rows)))!==table[d.day]) return;
        const url=new URL(jaListenBase+"index.html",document.baseURI);
        if (url.origin!==location.origin || (!navigator.onLine && !(await jaListenCachedEditionFor(url,d.day)))) return;
        if (!nav.isConnected || !courseContent.contains(nav)) return;
        url.hash="day="+d.day;
        const a=document.createElement("a");
        a.href=url.href; a.target="_blank"; a.rel="noopener noreferrer"; a.dataset.jaListenDay=String(d.day);
        a.textContent="Nghe và tự đáp ↗"; a.style.cssText="grid-column:1/-1;display:block;padding:8px 10px;min-height:44px;color:inherit;text-align:center";
        a.setAttribute("aria-label","Mở bài nghe và tự đáp trong tab riêng; không thay đổi điểm");
        nav.appendChild(a);
    } catch (_) { /* The original lesson and its independent activities remain usable. */ }
}

// Data-only reviewed-source additions: retain the historical navigator and its scores.
const reviewedSourceBase="./communication-lab/";
let reviewedSourceCatalogPromise=null;
function validReviewedCatalog(d) {
    if(!d || JSON.stringify(Object.keys(d).sort())!==JSON.stringify(["days","language","schema"]) || d.schema!=="ja-reviewed-source-v1" || d.language!=="tiếng_nhật" || !d.days || Array.isArray(d.days) || typeof d.days!=="object")return null;
    for(const [key,row] of Object.entries(d.days)) {
        if(!/^[1-9][0-9]{0,3}$/.test(key)||String(+key)!==key||+key>2520||!row||JSON.stringify(Object.keys(row).sort())!==JSON.stringify(["anchor_sha256","page","page_sha256","source_sha256"])||row.page!=="source681-"+key+".html"||![row.source_sha256,row.page_sha256,row.anchor_sha256].every(x=>typeof x==="string"&&x.length===64&&/^[0-9a-f]+$/.test(x)))return null;
    }
    return d.days;
}
function reviewedSourceProjection(d) {
    if(!Number.isInteger(d?.day)||d.day<1||d.day>2520||![d.title,d.topic,d.phase,d.level].every(x=>typeof x==="string")||!Array.isArray(d.vocab)||!d.vocab.length)return null;
    const vals=[];for(const w of d.vocab){const triple=[w?.word,w?.pronunciation,w?.meaning_vi];if(!triple.every(x=>typeof x==="string"))return null;vals.push(triple);}
    return [d.day,d.title,d.topic,d.phase,d.level,vals];
}
async function reviewedSourceBytes(url,max) {
    if(url.origin!==location.origin)return null;
    let response=null;
    if(!navigator.onLine){if(globalThis.caches)response=await caches.match(url);}
    else response=await fetch(url,{redirect:"error",credentials:"same-origin"});
    if(!response?.ok || Number(response.headers.get("Content-Length")||0)>max)return null;
    const b=await response.arrayBuffer();return b.byteLength>0&&b.byteLength<=max?b:null;
}
function reviewedSourceCatalog(){
    if(!reviewedSourceCatalogPromise) reviewedSourceCatalogPromise=(async()=>{
        const bytes=await reviewedSourceBytes(new URL(reviewedSourceBase+"source-catalog-v1.json",document.baseURI),1500000);
        if(!bytes)throw Error();
        const t=validReviewedCatalog(JSON.parse(new TextDecoder().decode(bytes)));
        if(!t)throw Error();return t;
    })().catch(()=>{reviewedSourceCatalogPromise=null;return null;});
    return reviewedSourceCatalogPromise;
}
async function offerReviewedSource(nav,slug,day,d) {
    if(slug!=="tiếng_nhật"||!d||Number(day)!==d.day||!crypto?.subtle||nav.querySelector("[data-communication-module]"))return;
    try{
        const table=await reviewedSourceCatalog(),row=table?.[d.day];if(!row)return;
        const projected=reviewedSourceProjection(d);
        if(!projected||await jaListenHash(new TextEncoder().encode(JSON.stringify(projected)))!==row.anchor_sha256)return;
        const url=new URL(reviewedSourceBase+row.page,document.baseURI), b=await reviewedSourceBytes(url,3000000);
        if(!b||await jaListenHash(b)!==row.page_sha256||!nav.isConnected||!courseContent.contains(nav)||nav.querySelector("[data-communication-module]"))return;
        const a=document.createElement("a");a.href=url.href;a.target="_blank";a.rel="noopener noreferrer";a.dataset.communicationModule="source681-"+d.day;
        a.textContent="Xưởng giao tiếp · bài thực hành bổ sung ↗";a.setAttribute("aria-label","Mở bài bổ trợ đã đối chiếu; không đổi điểm khóa học");a.style.cssText="grid-column:1/-1;display:block;padding:8px 10px;min-height:44px;color:inherit;text-align:center";nav.appendChild(a);
    }catch(_){/* No supplement is preferable to a stale or mislinked one. */}
}

// ─── Can-do tiếng Nhật (Phase 3): task bank theo ngày/band, rubric 4 trục, lưu cục bộ ───
// Chỉ tải cho slug tiếng Nhật; lỗi tải/schema ⇒ ẩn nút, không chặn bài học. Không gửi dữ liệu ra ngoài.
const JA_CANDO_STORE_KEY = "vocabapp_ja_cando_v1";
const JA_CANDO_CEFR = ["A1", "A2", "B1", "B2", "C1", "C2"];
const JA_CANDO_SKILLS = ["speaking", "writing", "interaction", "mediation", "register", "pronunciation"];
let jaCanDoBankRequest = null;
let jaCanDoStyleReady = false;
let jaCanDoRecorder = null;

function jaCanDoValid(b) {
    if (!b || typeof b !== "object" || Array.isArray(b)) return false;
    if (b.schema !== "vocabapp.can_do_taskbank.v1" || b.slug !== "tiếng_nhật" || b.language !== "Tiếng Nhật") return false;
    const r = b.rubric;
    if (!r || !Array.isArray(r.scale) || r.scale.length !== 4 || !Array.isArray(r.axes) || r.axes.length !== 4) return false;
    if (r.axes.map(a => a && a.id).join("|") !== "task|language|register|interaction") return false;
    if (!r.scale.every((s, i) => s && s.score === i && typeof s.label === "string" && typeof s.desc === "string")) return false;
    if (!r.axes.every(a => a && typeof a.name === "string" && typeof a.desc === "string")) return false;
    if (typeof r.pass_rule !== "string" || typeof r.evidence_rule !== "string") return false;
    if (!Array.isArray(b.bands) || b.bands.length !== 6) return false;
    const seen = new Set();
    for (const band of b.bands) {
        if (!band || !JA_CANDO_CEFR.includes(band.cefr) || !Array.isArray(band.day_range) || band.day_range.length !== 2) return false;
        const [lo, hi] = band.day_range;
        if (!Number.isInteger(lo) || !Number.isInteger(hi) || lo < 1 || hi > 2520 || lo > hi) return false;
        if (typeof band.phase !== "string" || typeof band.can_do_summary !== "string" || !Array.isArray(band.tasks)) return false;
        for (const t of band.tasks) {
            if (!t || typeof t.id !== "string" || !t.id || seen.has(t.id) || t.cefr !== band.cefr) return false;
            if (!Array.isArray(t.anchor_days) || !t.anchor_days.length ||
                !t.anchor_days.every(n => Number.isInteger(n) && n >= lo && n <= hi)) return false;
            if (!["title_vi", "can_do_statement", "scenario_vi", "prompt_for_learner", "evidence_required", "rubric_primary_axis", "anchor_content"]
                .every(k => typeof t[k] === "string")) return false;
            if (!Array.isArray(t.constraints) || !t.constraints.every(x => typeof x === "string")) return false;
            if (!Array.isArray(t.success_criteria) || !t.success_criteria.every(x => typeof x === "string")) return false;
            if (!Array.isArray(t.ja_targets) || !t.ja_targets.every(x => typeof x === "string")) return false;
            if (!Array.isArray(t.skills) || !t.skills.length || !t.skills.every(x => JA_CANDO_SKILLS.includes(x))) return false;
            if (t.human_assessment_required !== true || t.no_model_answer_shown_before_attempt !== true) return false;
            seen.add(t.id);
        }
    }
    return seen.size === 36;
}

function jaCanDoBank() {
    if (!jaCanDoBankRequest) {
        jaCanDoBankRequest = (async () => {
            const base = (VOCAB_DATA_CFG && VOCAB_DATA_CFG.dataBase) ? VOCAB_DATA_CFG.dataBase : "data";
            const url = new URL(base + "/" + encodeURIComponent("tiếng_nhật") + "/can_do_ja.json", document.baseURI);
            if (url.origin !== location.origin) return null;
            const r = await fetchWithTimeout(url.href, { credentials: "same-origin", redirect: "error", cache: "default" }, 8000);
            if (!r.ok) throw new Error("can-do unavailable");
            const data = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(await r.arrayBuffer()));
            if (!jaCanDoValid(data)) throw new Error("can-do schema invalid");
            return data;
        })().catch(() => { jaCanDoBankRequest = null; return null; });
    }
    return jaCanDoBankRequest;
}

function jaCanDoRevision(lesson) {
    return jaRefRevision("tiếng_nhật", lesson) || "no-revision";
}

function jaCanDoReadStore() {
    let raw;
    try { raw = localStorage.getItem(JA_CANDO_STORE_KEY); }
    catch (e) { return { ok: false, error: "Không đọc được bộ nhớ cục bộ." }; }
    if (raw === null) return { ok: true, data: { version: 1, entries: {} } };
    try {
        const d = JSON.parse(raw);
        if (!d || typeof d !== "object" || Array.isArray(d) || d.version !== 1 ||
            !d.entries || typeof d.entries !== "object" || Array.isArray(d.entries)) throw new Error("bad store");
        return { ok: true, data: d };
    } catch (e) {
        return { ok: false, error: "Dữ liệu Can-do cục bộ bị lỗi định dạng; chưa ghi đè." };
    }
}

function jaCanDoEntryKey(day, revision, taskId) {
    return String(day) + "|" + revision + "|" + taskId;
}

function jaCanDoLoadEntry(day, revision, taskId) {
    const s = jaCanDoReadStore();
    if (!s.ok) return null;
    const e = s.data.entries[jaCanDoEntryKey(day, revision, taskId)];
    return e && typeof e === "object" && !Array.isArray(e) ? e : null;
}

function jaCanDoSaveEntry(record) {
    const s = jaCanDoReadStore();
    if (!s.ok) return { ok: false, error: s.error };
    s.data.entries[jaCanDoEntryKey(record.day, record.revision, record.task_id)] = record;
    try { localStorage.setItem(JA_CANDO_STORE_KEY, JSON.stringify(s.data)); }
    catch (e) { return { ok: false, error: "Không lưu được vào bộ nhớ cục bộ." }; }
    return { ok: true };
}

function jaCanDoDeleteEntry(day, revision, taskId) {
    const s = jaCanDoReadStore();
    if (!s.ok) return { ok: false, error: s.error };
    delete s.data.entries[jaCanDoEntryKey(day, revision, taskId)];
    try { localStorage.setItem(JA_CANDO_STORE_KEY, JSON.stringify(s.data)); }
    catch (e) { return { ok: false, error: "Không lưu được vào bộ nhớ cục bộ." }; }
    return { ok: true };
}

function jaCanDoStatusText(entry) {
    if (!entry) return "Trạng thái: chưa có bản lưu — tự luyện, chưa có người chấm (chưa đạt).";
    const who = typeof entry.assessor === "string" ? entry.assessor.trim() : "";
    if (who) {
        const when = typeof entry.assessed_date === "string" && entry.assessed_date.trim() ? " · ngày " + entry.assessed_date.trim() : "";
        return "Trạng thái: đã ghi người chấm “" + who + "”" + when + " — cần người chấm độc lập 2 tình huống mới theo rubric; hệ thống không tự công nhận đạt.";
    }
    return "Trạng thái: đã lưu tự luyện — chưa có người chấm (chưa đạt).";
}

function jaCanDoEnsureStyle() {
    if (jaCanDoStyleReady || document.getElementById("ja-can-do-style")) return;
    const st = document.createElement("style");
    st.id = "ja-can-do-style";
    st.textContent = `
.ja-cando{margin-top:12px}
.ja-cando-head{padding:12px;border:1px solid var(--border,#d7d7d7);border-radius:10px;background:var(--card-bg,#fff);margin-bottom:12px}
.ja-cando-band{font-weight:700;margin:6px 0}
.ja-cando-note{font-size:.9rem;color:var(--text-muted,#666);margin:6px 0}
.ja-cando-task{padding:12px;border:1px solid var(--border,#d7d7d7);border-radius:10px;background:var(--card-bg,#fff);margin:12px 0}
.ja-cando-task h4{margin:6px 0}
.ja-cando-badges{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:4px}
.ja-cando-task ul{margin:4px 0 8px 20px}
.ja-cando-task p{margin:6px 0}
.ja-cando-targets{margin:8px 0}
.ja-cando-form{border-top:1px dashed var(--border,#ccc);margin-top:10px;padding-top:10px}
.ja-cando-axis{display:block;margin:8px 0}
.ja-cando-axis select,.ja-cando-form input,.ja-cando-form textarea{width:100%;max-width:100%;padding:8px;border:1px solid var(--border,#ccc);border-radius:8px;font:inherit;background:var(--card-bg,#fff);color:inherit}
.ja-cando-form textarea{min-height:64px}
.ja-cando-axisdesc{font-size:.85rem;color:var(--text-muted,#666);margin:2px 0 6px}
.ja-cando-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.ja-cando-actions button,.ja-cando-targets button,.ja-cando-rec button{min-height:44px;padding:8px 12px;border:1px solid var(--border,#ccc);border-radius:8px;background:var(--card-bg,#fff);color:inherit;font:inherit;cursor:pointer}
.ja-cando-actions button.primary{font-weight:700;border-color:currentColor}
.ja-cando-status{margin-top:8px;font-size:.9rem;font-weight:600}
.ja-cando-msg{margin-top:6px;font-size:.9rem}
.ja-cando-error{color:var(--danger,#b00)}
.ja-cando-rec{margin-top:8px;padding-top:8px;border-top:1px dashed var(--border,#ccc)}
.ja-cando-rec audio{width:100%;margin-top:6px}
`;
    document.head.appendChild(st);
    jaCanDoStyleReady = true;
}

function jaCanDoStopRecording() {
    const r = jaCanDoRecorder;
    if (!r) return;
    jaCanDoRecorder = null;
    r.cancelled = true;
    try { if (r.recorder && r.recorder.state !== "inactive") r.recorder.stop(); } catch (_) { }
    try { r.stream.getTracks().forEach(t => t.stop()); } catch (_) { }
    if (r.url) { try { URL.revokeObjectURL(r.url); } catch (_) { } }
}

function jaCanDoEscape(x) {
    return escapeHtml(String(x == null ? "" : x));
}

function jaCanDoTaskHtml(t, bank, day, revision, entry) {
    const axes = bank.rubric.axes.map(a => {
        const saved = entry && entry.self_scores && Number.isInteger(entry.self_scores[a.id]) && entry.self_scores[a.id] >= 0 && entry.self_scores[a.id] <= 3
            ? String(entry.self_scores[a.id]) : "";
        const opts = `<option value=""${saved === "" ? " selected" : ""}>— chọn 0–3 —</option>` +
            bank.rubric.scale.map(s => `<option value="${s.score}"${saved === String(s.score) ? " selected" : ""}>${s.score} · ${jaCanDoEscape(s.label)}</option>`).join("");
        return `<label class="ja-cando-axis"><b>${jaCanDoEscape(a.name)}</b>
            <select data-cando-axis="${jaCanDoEscape(a.id)}" aria-label="${jaCanDoEscape(a.name)}">${opts}</select>
            <div class="ja-cando-axisdesc">${jaCanDoEscape(a.desc)}</div></label>`;
    }).join("");
    const constraints = t.constraints.map(x => `<li>${jaCanDoEscape(x)}</li>`).join("");
    const criteria = t.success_criteria.map(x => `<li>${jaCanDoEscape(x)}</li>`).join("");
    const targets = t.ja_targets.map(x => `<li>${jaCanDoEscape(x)}</li>`).join("");
    const isOral = t.skills.some(s => s === "speaking" || s === "pronunciation");
    const assessor = entry && typeof entry.assessor === "string" ? entry.assessor : "";
    const assessedDate = entry && typeof entry.assessed_date === "string" ? entry.assessed_date : "";
    const evidence = entry && typeof entry.evidence === "string" ? entry.evidence : "";
    const status = jaCanDoStatusText(entry);
    const recHtml = isOral ? `<div class="ja-cando-rec" data-cando-rec>
        <button type="button" data-cando-rec-toggle>Ghi âm thử (cục bộ, không gửi ra ngoài)</button>
        <div class="ja-cando-note" data-cando-rec-status>Bản ghi chỉ nằm trong tab này; không tự lưu vào bộ nhớ trình duyệt và không được gửi đi đâu.</div>
        <audio controls data-cando-rec-audio hidden></audio>
    </div>` : "";
    return `<article class="ja-cando-task" data-cando-task="${jaCanDoEscape(t.id)}" data-cando-day="${day}" data-cando-revision="${jaCanDoEscape(revision)}">
        <div class="ja-cando-badges"><span class="badge">${jaCanDoEscape(t.id)}</span><span class="badge">${jaCanDoEscape(t.cefr)}</span><span class="badge">${jaCanDoEscape(t.skills.join(" · "))}</span></div>
        <h4>${jaCanDoEscape(t.title_vi)}</h4>
        <div>${jaCanDoEscape(t.can_do_statement)}</div>
        <p><b>Tình huống:</b> ${jaCanDoEscape(t.scenario_vi)}</p>
        <p><b>Yêu cầu:</b> ${jaCanDoEscape(t.prompt_for_learner)}</p>
        <p><b>Ngày neo:</b> ${t.anchor_days.map(Number).join(", ")} · ${jaCanDoEscape(t.anchor_content)}</p>
        <p><b>Ràng buộc:</b></p><ul>${constraints}</ul>
        <p><b>Tiêu chí hoàn thành:</b></p><ul>${criteria}</ul>
        <p><b>Bằng chứng cần:</b> ${jaCanDoEscape(t.evidence_required)}</p>
        <div class="ja-cando-targets">
            <button type="button" data-cando-toggle-targets aria-expanded="false">Hiện từ/mẫu neo (ja_targets)</button>
            <ul data-cando-targets hidden>${targets}</ul>
        </div>
        <div class="ja-cando-form" data-cando-form>
            <b>Tự đánh giá 4 trục (0–3) và ghi bằng chứng</b>
            ${axes}
            <label class="ja-cando-axis"><b>Người chấm</b>
                <input type="text" data-cando-field="assessor" maxlength="200" placeholder="Họ tên/người chấm độc lập (để trống = tự luyện)" value="${jaCanDoEscape(assessor)}"></label>
            <label class="ja-cando-axis"><b>Ngày chấm</b>
                <input type="date" data-cando-field="assessed_date" value="${jaCanDoEscape(assessedDate)}"></label>
            <label class="ja-cando-axis"><b>Bằng chứng / ghi chú lỗi cụ thể</b>
                <textarea data-cando-field="evidence" maxlength="4000" placeholder="Bản ghi/bài viết, tình huống, lỗi trợ từ/chia thể/kính ngữ/âm dài…">${jaCanDoEscape(evidence)}</textarea></label>
            <div class="ja-cando-actions">
                <button type="button" class="primary" data-cando-save>Lưu bản tự đánh giá</button>
                <button type="button" data-cando-delete${entry ? "" : " disabled"}>Xóa bản lưu</button>
            </div>
            <div class="ja-cando-status" data-cando-status>${jaCanDoEscape(status)}</div>
            <div class="ja-cando-msg" data-cando-msg aria-live="polite"></div>
            ${recHtml}
        </div>
    </article>`;
}

function jaCanDoRenderPanel(host, bank, day, lesson) {
    jaCanDoEnsureStyle();
    const revision = jaCanDoRevision(lesson);
    const band = bank.bands.find(b => day >= b.day_range[0] && day <= b.day_range[1]);
    if (!band) {
        host.innerHTML = `<p class="ja-cando-note">Ngày ${day} không nằm trong band Can-do nào.</p>`;
        return;
    }
    const exact = band.tasks.filter(t => t.anchor_days.includes(day));
    const rest = band.tasks.filter(t => !t.anchor_days.includes(day));
    const taskHtml = t => jaCanDoTaskHtml(t, bank, day, revision, jaCanDoLoadEntry(day, revision, t.id));
    const scaleRows = bank.rubric.scale.map(s => `<li><b>${s.score}</b> · ${jaCanDoEscape(s.label)} — ${jaCanDoEscape(s.desc)}</li>`).join("");
    const rubricHtml = `<details class="ja-cando-rubric"><summary>Rubric 4 trục 0–3 & điều kiện đạt (đề xuất)</summary>
        <ul>${scaleRows}</ul>
        <p><b>Điều kiện đề xuất:</b> ${jaCanDoEscape(bank.rubric.pass_rule)}</p>
        <p><b>Bằng chứng:</b> ${jaCanDoEscape(bank.rubric.evidence_rule)}</p>
    </details>`;
    const exactSection = exact.length
        ? `<div class="section-title">🎯 Nhiệm vụ neo ngày ${day} (${exact.length})</div>${exact.map(taskHtml).join("")}`
        : `<p class="ja-cando-note">Ngày ${day} chưa có nhiệm vụ neo riêng — hiển thị ${band.tasks.length} nhiệm vụ của band ${jaCanDoEscape(band.cefr)}.</p>`;
    const restSection = exact.length && rest.length
        ? `<details class="ja-cando-rest"><summary>Nhiệm vụ khác trong band ${jaCanDoEscape(band.cefr)} (${rest.length})</summary>${rest.map(taskHtml).join("")}</details>`
        : (exact.length ? "" : rest.map(taskHtml).join(""));
    host.innerHTML = `<div class="ja-cando">
        <div class="ja-cando-head">
            <div class="lesson-title">🎯 Can-do · Ngày ${day} — ${jaCanDoEscape(lesson.title || "")}</div>
            <div class="ja-cando-band">Band ${jaCanDoEscape(band.cefr)} · ngày ${band.day_range[0]}–${band.day_range[1]} · ${jaCanDoEscape(band.phase)}</div>
            <div>${jaCanDoEscape(band.can_do_summary)}</div>
            <div class="ja-cando-note">Revision lưu cục bộ: ${jaCanDoEscape(revision)} · Rubric đề xuất, không phải chứng nhận CEFR/JLPT · Cần người chấm độc lập trên 2 tình huống mới; hệ thống không tự công nhận đạt.</div>
            ${rubricHtml}
        </div>
        ${exactSection}
        ${restSection}
    </div>`;
    host.querySelectorAll("[data-cando-task]").forEach(art => {
        const taskId = art.getAttribute("data-cando-task");
        const statusEl = art.querySelector("[data-cando-status]");
        const msgEl = art.querySelector("[data-cando-msg]");
        const setMsg = (text, isErr) => {
            if (!msgEl) return;
            msgEl.textContent = text;
            msgEl.className = "ja-cando-msg" + (isErr ? " ja-cando-error" : "");
        };
        const toggle = art.querySelector("[data-cando-toggle-targets]");
        if (toggle) toggle.addEventListener("click", () => {
            const list = art.querySelector("[data-cando-targets]");
            const show = list.hidden;
            list.hidden = !show;
            toggle.setAttribute("aria-expanded", String(show));
            toggle.textContent = show ? "Ẩn từ/mẫu neo (ja_targets)" : "Hiện từ/mẫu neo (ja_targets)";
        });
        const saveBtn = art.querySelector("[data-cando-save]");
        if (saveBtn) saveBtn.addEventListener("click", () => {
            const scores = {};
            let ok = true;
            for (const axis of bank.rubric.axes) {
                const sel = art.querySelector(`select[data-cando-axis="${axis.id}"]`);
                const v = sel ? sel.value : "";
                if (!/^[0-3]$/.test(v)) { ok = false; continue; }
                scores[axis.id] = Number(v);
            }
            if (!ok) { setMsg("Chọn điểm 0–3 cho đủ 4 trục trước khi lưu.", true); return; }
            const val = name => {
                const el = art.querySelector(`[data-cando-field="${name}"]`);
                return el ? String(el.value || "").trim() : "";
            };
            const assessor = val("assessor").slice(0, 200);
            const assessedDate = val("assessed_date").slice(0, 32);
            const evidence = val("evidence").slice(0, 4000);
            const record = {
                day: day, revision: revision, task_id: taskId, cefr: band.cefr,
                self_scores: scores, assessor: assessor, assessed_date: assessedDate, evidence: evidence,
                human_assessment_required: true,
                status: assessor ? "assessor_recorded" : "self_practice",
                updated_at: new Date().toISOString()
            };
            const res = jaCanDoSaveEntry(record);
            if (!res.ok) { setMsg(res.error, true); return; }
            const del = art.querySelector("[data-cando-delete]");
            if (del) del.disabled = false;
            if (statusEl) statusEl.textContent = jaCanDoStatusText(record);
            setMsg("Đã lưu cục bộ theo ngày/revision (không đụng SRS/progress).", false);
        });
        const delBtn = art.querySelector("[data-cando-delete]");
        if (delBtn) delBtn.addEventListener("click", () => {
            const res = jaCanDoDeleteEntry(day, revision, taskId);
            if (!res.ok) { setMsg(res.error, true); return; }
            delBtn.disabled = true;
            if (statusEl) statusEl.textContent = jaCanDoStatusText(null);
            setMsg("Đã xóa bản lưu của nhiệm vụ này (chỉ dữ liệu Can-do cục bộ).", false);
        });
        const recToggle = art.querySelector("[data-cando-rec-toggle]");
        if (recToggle) recToggle.addEventListener("click", async () => {
            const status = art.querySelector("[data-cando-rec-status]");
            const audio = art.querySelector("[data-cando-rec-audio]");
            const write = text => { if (status) status.textContent = text; };
            if (jaCanDoRecorder && jaCanDoRecorder.article === art) {
                try { jaCanDoRecorder.recorder.stop(); } catch (_) { jaCanDoStopRecording(); }
                recToggle.textContent = "Đang xử lý bản ghi…";
                return;
            }
            if (!navigator.mediaDevices || typeof navigator.mediaDevices.getUserMedia !== "function" || typeof window.MediaRecorder === "undefined") {
                write("Trình duyệt không hỗ trợ ghi âm — dùng ô bằng chứng/ghi chú.");
                return;
            }
            try {
                jaCanDoStopRecording();
                recToggle.disabled = true;
                const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                if (!art.isConnected) {
                    try { stream.getTracks().forEach(t => t.stop()); } catch (_) { }
                    return;
                }
                const chunks = [];
                const recorder = new MediaRecorder(stream);
                const state = { article: art, stream, recorder, chunks, url: null, cancelled: false };
                jaCanDoRecorder = state;
                recorder.ondataavailable = e => { if (e.data && e.data.size) chunks.push(e.data); };
                recorder.onstop = () => {
                    try { stream.getTracks().forEach(t => t.stop()); } catch (_) { }
                    if (!state.cancelled) {
                        if (chunks.length && audio) {
                            const blob = new Blob(chunks, { type: recorder.mimeType || chunks[0].type || "audio/webm" });
                            if (state.url) { try { URL.revokeObjectURL(state.url); } catch (_) { } }
                            state.url = URL.createObjectURL(blob);
                            audio.src = state.url;
                            audio.hidden = false;
                            write("Đã ghi xong (chỉ trong tab này, không gửi ra ngoài). Nghe lại rồi tự ghi chú bằng chứng.");
                        } else {
                            write("Không có dữ liệu ghi âm — vẫn có thể ghi chú bằng chứng.");
                        }
                        recToggle.textContent = "Ghi âm thử (cục bộ, không gửi ra ngoài)";
                        recToggle.disabled = false;
                    }
                    if (jaCanDoRecorder === state) jaCanDoRecorder = null;
                };
                recorder.start();
                recToggle.disabled = false;
                recToggle.textContent = "Dừng ghi âm";
                write("Đang ghi âm cục bộ… bấm Dừng ghi âm khi xong.");
            } catch (e) {
                jaCanDoStopRecording();
                recToggle.disabled = false;
                recToggle.textContent = "Ghi âm thử (cục bộ, không gửi ra ngoài)";
                write("Không mở được micro (bị từ chối/không có thiết bị) — vẫn có thể ghi chú bằng chứng.");
            }
        });
    });
}

function studyModeNav(active, changeMode, alphabetOnly = false, lessonDay = null, lessonSlug = null, lesson = null) {
    const nav = document.createElement("nav");
    nav.className = "study-modes";
    nav.setAttribute("aria-label", "Chế độ học của ngày");
    for (const [mode, label] of [["full","Tất cả"], ["vocab","Từ vựng"], ["grammar","Ngữ pháp"], ["dialogue","Hội thoại"]]) {
        if (alphabetOnly && mode === "dialogue") continue;
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.dataset.mode = mode;
        button.setAttribute("aria-pressed", String(active === mode));
        button.onclick = () => changeMode(mode);
        nav.appendChild(button);
    }
    if (String(lessonSlug || "") === "tiếng_nhật") {
        const cando = document.createElement("button");
        cando.type = "button";
        cando.textContent = "Can-do";
        cando.dataset.mode = "cando";
        cando.setAttribute("aria-pressed", String(active === "cando"));
        cando.onclick = () => changeMode("cando");
        cando.hidden = true;
        nav.appendChild(cando);
        jaCanDoBank().then(bank => {
            if (!bank || !nav.isConnected || slugOf(currentLanguage) !== "tiếng_nhật") return;
            if (String(lessonSlug || "") !== "tiếng_nhật") return;
            cando.hidden = false;
        });
        const module = ({"1":"start","107":"start","120":"start","66":"route","140":"route","201":"route","425":"notice","621":"notice","663":"notice","861":"work","882":"work","1374":"work","1850":"work","1564":"research","1627":"research","1733":"research","2177":"mediate","2242":"mediate","2520":"mediate","158":"source681-158","166":"source681-166","232":"source681-232","284":"source681-284","332":"source681-332","913":"source681-913"})[Number(lessonDay)];
        if (module) {
            const activity = document.createElement("a");
            activity.textContent = "Xưởng giao tiếp · bài thực hành tùy chọn ↗";
            activity.href = module.startsWith("source681-") ? "./communication-lab/" + module + ".html" : "./communication-lab/index.html#" + module;
            activity.target = "_blank"; activity.rel = "noopener noreferrer";
            activity.dataset.communicationModule = module;
            activity.style.cssText = "grid-column:1/-1;display:block;padding:8px 10px;min-height:44px;color:inherit;text-align:center";
            activity.setAttribute("aria-label", "Mở Xưởng giao tiếp của ngày này trong tab riêng; không đổi điểm khóa học");
            nav.appendChild(activity);
        }
    }
    offerJaListen(nav, lessonSlug, lessonDay, lesson);
    offerReviewedSource(nav, lessonSlug, lessonDay, lesson);
    return nav;
}

function updateDayPicker(dayNum, lesson) {
    const days = (courseData && courseData.days) || [];
    if (dayInput) {
        dayInput.value = String(dayNum);
    }
    if (dayPrev) dayPrev.disabled = dayNum <= courseDayNumbers[0];
    if (dayNext) dayNext.disabled = dayNum >= courseDayNumbers.at(-1);
    const meta = days.find(d => Number(d.day) === Number(dayNum));
    const title = (lesson && lesson.title) || (meta && meta.title) || "";
    if (dayLabel) {
        dayLabel.textContent = `Ngày ${dayNum}${title ? " · " + title : ""}`;
    }
}

function goToDay(n) {
    n = Math.floor(Number(n));
    if (!n || n < 1) {
        if (dayInput) dayInput.value = String(currentLessonDay || 1);
        return;
    }
    if (!courseData || !courseDayNumbers.length) {
        pendingDay = n;   // đang tải khóa — áp dụng sau khi renderCourseShell
        return;
    }
    n = Math.min(courseDayNumbers.at(-1), Math.max(courseDayNumbers[0], n));
    if (!courseDayNumbers.includes(n)) {
        dayInput.setCustomValidity(`Ngày ${n} chưa có trong gói học này.`);
        dayInput.reportValidity();
        dayInput.setCustomValidity("");
        return;
    }
    if (dayInput) dayInput.value = String(n);
    renderCourseDay(n);
}

if (dayGo) dayGo.addEventListener("click", () => goToDay(dayInput && dayInput.value));
if (dayPrev) dayPrev.addEventListener("click", () => goToDay(courseDayNumbers[courseDayNumbers.indexOf(currentLessonDay) - 1]));
if (dayNext) dayNext.addEventListener("click", () => goToDay(courseDayNumbers[courseDayNumbers.indexOf(currentLessonDay) + 1]));
if (dayInput) {
    dayInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
            e.preventDefault();
            goToDay(dayInput.value);
        }
    });
}

function courseProgressKey() {
    return `vocabapp_ai_progress_${courseSlug}`;
}

function getCourseProgress() {
    try {
        const p=JSON.parse(localStorage.getItem(courseProgressKey()) || "{}");
        if(slugOf(currentLanguage)!=='tiếng_nhật')return p;
        // Read-only display projection. All writes independently reread and validate the original record.
        if(!p || typeof p!=='object' || Array.isArray(p))return {};
        if('completed_days' in p && !Array.isArray(p.completed_days))p.completed_days=[];
        if(!p.quiz_scores||typeof p.quiz_scores!=='object'||Array.isArray(p.quiz_scores))p.quiz_scores={};
        return p;
    } catch (e) { return {}; }
}

function saveCourseProgress(p) {
    localStorage.setItem(courseProgressKey(), JSON.stringify(p));
}

function saveLastDay(slug, day) {
    if (!slug) return;
    const n = Number(day) || 1;
    try {
        const prog = slug==='tiếng_nhật' ? jaRefStrictProgress() : getCourseProgress();
        prog.last_day = n;
        prog.last_at = new Date().toISOString();
        saveCourseProgress(prog);
        localStorage.setItem(LAST_STATE_KEY, JSON.stringify({
            lang: currentLanguage, day: n, at: Date.now()
        }));
    } catch (e) { }
}

// ─── Khóa học: tải THEO NGÀY thay vì cả file (Gói 3) ──────────────────────────
// Trước: web tải TOÀN BỘ course.json (khóa Nhật 47 MB) + manifest media
// 38 MB ⇒ mở tab nặng, đổi ngày không nhẹ. Nay: API index (danh sách ngày)
// + API day/<n> (1 ngày ~40 KB), có fallback về course.json cũ.
let courseIndex = null;      // [{day,title,phase,topic}]
let courseDayCache = {};     // day → lesson
// slug → {days, level, meta}: đổi ngôn ngữ qua lại không phải tải lại index.
const courseIndexCache = {};

// ─── BẢN ONLINE (Gói 10): nguồn dữ liệu tĩnh + gói media .zip ───────────────
const VOCAB_DATA_CFG = (typeof window !== "undefined" && window.VOCAB_DATA) || null;
let staticCourseMeta = null;              // index.json của khóa (chế độ static)
let staticMediaMap = {};                  // ref → rel_path (của ngày đang xem)
let currentLessonDay = 1;                 // ngày đang xem (để tìm gói media)
let mediaBundles = {};                    // "slug|m01" → { "d0010/x.webp": BlobURL }
let mediaBundlePromise = {};              // chống tải trùng gói

function _cfgMode() {
    return (VOCAB_DATA_CFG && VOCAB_DATA_CFG.mode) || "local";
}

/** Đường dẫn gói .zip của 1 (khóa, nhóm 30 ngày) trên GitHub Releases. */
function _bundleUrl(slug, monthKey) {
    if (!VOCAB_DATA_CFG || !VOCAB_DATA_CFG.releases) return "";
    const tag = VOCAB_DATA_CFG.releases[slug];
    if (!tag) return "";
    return `https://github.com/${VOCAB_DATA_CFG.repo}/releases/download/${tag}/m${monthKey}.zip`;
}

/** index.json của repo dữ liệu: { "<slug>": {dir, months} } (cache localStorage). */
let mediaIndexCfg = null;
async function _mediaIndex() {
    if (mediaIndexCfg) return mediaIndexCfg;
    const ck = "vocab_media_index_v1";
    try {
        const raw = localStorage.getItem(ck);
        if (raw) {
            const o = JSON.parse(raw);
            // TTL 1 ngày — để khóa mới thêm vào repo dữ liệu sớm được nhận.
            if (o && o.d && (Date.now() - (o.t || 0)) < 24 * 3600 * 1000) {
                mediaIndexCfg = o.d;
                return o.d;
            }
        }
    } catch (e) { }
    const r = await fetch(`${VOCAB_DATA_CFG.mediaRawBase}/index.json`, { cache: "no-cache" });
    if (!r.ok) throw new Error("HTTP " + r.status);
    const d = await r.json();
    mediaIndexCfg = d;
    try { localStorage.setItem(ck, JSON.stringify({ t: Date.now(), d })); } catch (e) { }
    return d;
}

/** Danh sách asset của 1 release (cache RAM + localStorage 7 ngày).
 *  ⚠ GitHub API không token chỉ cho **60 request/giờ/IP** ⇒ phải cache để
 *  mở app nhiều lần không bị 403. */
let releaseCache = {};
async function _releaseAssets(tag) {
    if (releaseCache[tag]) return releaseCache[tag];
    const ck = "vocab_rel_" + tag;
    const readCache = () => {
        try {
            const raw = localStorage.getItem(ck);
            if (!raw) return null;
            const o = JSON.parse(raw);
            return (o && Array.isArray(o.a)) ? o : null;
        } catch (e) { return null; }
    };
    const old = readCache();
    if (old && (Date.now() - (old.t || 0)) < 7 * 24 * 3600 * 1000) {
        releaseCache[tag] = old.a;
        return old.a;
    }
    const r = await fetch(`https://api.github.com/repos/${VOCAB_DATA_CFG.repo}/releases/tags/${encodeURIComponent(tag)}`);
    if (!r.ok) {
        // 403 = hết quota 60/giờ ⇒ dùng cache cũ (nếu có) thay vì bỏ media.
        if (old) { releaseCache[tag] = old.a; return old.a; }
        throw new Error("HTTP " + r.status);
    }
    const j = await r.json();
    const assets = (j.assets || []).map(a => ({ id: a.id, name: a.name, size: a.size }));
    releaseCache[tag] = assets;
    try { localStorage.setItem(ck, JSON.stringify({ t: Date.now(), a: assets })); } catch (e) { }
    return assets;
}

/**
 * Tải 1 gói .zip từ GitHub Releases.
 * ⚠ KHÔNG dùng `github.com/.../releases/download/...` — bị CORS chặn (đo thật:
 *   "blocked by CORS policy: No 'Access-Control-Allow-Origin'"). Phải đi qua
 *   api.github.com (có CORS) với header Accept: application/octet-stream.
 */
function bundleRevision(slug, monthKey) {
    const meta = courseIndexCache[slug]?.meta;
    return meta?.months?.find(m => m.key === monthKey)?.revision || "";
}
async function _fetchBundleBytes(slug, monthKey, revision) {
    const suffix = revision ? "?v=" + encodeURIComponent(revision) : "";
    const cacheKey = `https://vocab.local/media/${encodeURIComponent(slug)}/m${monthKey}.zip` + suffix;
    let cache = null;
    try {
        if (typeof caches !== "undefined") cache = await caches.open("vocab-media-v1");
        if (cache) {
            const hit = await cache.match(cacheKey);
            if (hit) return await hit.arrayBuffer();
        }
    } catch (e) { cache = null; }

    // 1) REPO DỮ LIỆU qua raw.githubusercontent.com — CÓ CORS, không giới hạn
    //    60 request/giờ như api.github.com.
    try {
        const idx = await _mediaIndex();
        const info = idx[slug];
        if (info && info.dir) {
            const month = courseIndexCache[slug]?.meta?.months?.find(m => m.key === monthKey);
            const commit = month?.media_commit || "";
            const base = /^[a-f0-9]{40}$/.test(commit)
                ? VOCAB_DATA_CFG.mediaRawBase.replace(/\/main\/media$/, "/" + commit + "/media")
                : VOCAB_DATA_CFG.mediaRawBase;
            const url = `${base}/${info.dir}/m${monthKey}.zip`;
            const r = await fetch(url + suffix);
            if (r.ok) {
                const buf = await r.arrayBuffer();
                if (revision) {
                    const bytes = new Uint8Array(await crypto.subtle.digest("SHA-256", buf));
                    const actual = Array.from(bytes, b => b.toString(16).padStart(2, "0")).join("");
                    if (actual !== revision) throw Error("Gói âm thanh chưa khớp phiên bản bài học.");
                }
                if (cache && buf.byteLength > 1024) {
                    try { await cache.put(cacheKey, new Response(buf.slice(0))); } catch (e) { }
                }
                return buf;
            }
            if (r.status === 404) return null;   // tháng chưa có gói
        }
    } catch (e) {
        if (revision) throw e;
        console.warn("raw media lỗi, thử GitHub API", e);
    }
    if (revision) return null;

    // 2) Fallback: GitHub Releases qua API (có thể bị CORS ở bước tải bytes)
    const tag = VOCAB_DATA_CFG.releases && VOCAB_DATA_CFG.releases[slug];
    if (!tag) return null;
    const assets = await _releaseAssets(tag);
    const name = `m${monthKey}.zip`;
    const a = assets.find(x => x.name === name);
    if (!a) return null;
    const r = await fetch(`https://api.github.com/repos/${VOCAB_DATA_CFG.repo}/releases/assets/${a.id}`,
        { headers: { Accept: "application/octet-stream" } });
    if (!r.ok) throw new Error("HTTP " + r.status);
    const buf = await r.arrayBuffer();
    if (cache && buf.byteLength > 1024) {
        try { await cache.put(cacheKey, new Response(buf.slice(0))); } catch (e) { }
    }
    return buf;
}

/** Tải + giải nén 1 gói media (nếu chưa có) → map đường dẫn → object URL. */
async function ensureMediaBundle(slug, monthKey) {
    if (_cfgMode() !== "static") return null;
    const revision = bundleRevision(slug, monthKey);
    const key = `${slug}|m${monthKey}|${revision}`;
    if (mediaBundles[key]) return mediaBundles[key];
    if (mediaBundlePromise[key]) return mediaBundlePromise[key];
    mediaBundlePromise[key] = (async () => {
        try {
            if (!(window.VOCAB_ZIP && VOCAB_ZIP.supported())) {
                console.warn("Bộ giải nén ZIP không khả dụng (DecompressionStream)");
                return null;
            }
            const buf = await _fetchBundleBytes(slug, monthKey, revision);
            if (!buf) return null;
            const files = await VOCAB_ZIP.read(buf);
            const map = {};
            for (const [name, bytes] of Object.entries(files)) {
                // "d0010/word_00_x.webp" → "media/<slug>/d0010/word_00_x.webp"
                map[`media/${slug}/${name}`] = URL.createObjectURL(
                    new Blob([bytes], { type: _mimeOf(name) }));
            }
            mediaBundles[key] = map;
            return map;
        } catch (e) {
            console.warn("Không tải được gói media", key, e);
            const m = String(e && e.message || e);
            if (m.includes("403")) {
                _notifyMediaLimited("⚠ GitHub tạm giới hạn lượt tải (60 lượt/giờ cho mỗi IP). "
                    + "Nội dung chữ vẫn học bình thường; ảnh/âm thanh sẽ tự có lại sau ít phút. "
                    + "Gói media đã tải trước đó vẫn dùng được.");
            } else if (m.includes("404")) {
                _notifyMediaLimited("⚠ Gói media của tháng này chưa có trên GitHub Releases "
                    + "(media đang được bổ sung dần). Nội dung chữ vẫn học được.");
            }
            return null;
        } finally {
            delete mediaBundlePromise[key];
        }
    })();
    return mediaBundlePromise[key];
}

/** Cảnh báo 1 lần khi GitHub giới hạn lượt tải (60/giờ/IP). */
let _mediaLimitWarned = false;
function _notifyMediaLimited(msg) {
    if (_mediaLimitWarned) return;
    _mediaLimitWarned = true;
    const box = document.getElementById("course-content");
    if (!box) return;
    const div = document.createElement("div");
    div.className = "media-limit-note";
    div.style.cssText = "margin:10px 0;padding:10px 12px;border-radius:10px;"
        + "background:rgba(255,193,7,.12);border:1px solid rgba(255,193,7,.35);"
        + "color:#ffd54f;font-size:.9em;line-height:1.45;";
    div.textContent = msg;
    box.insertBefore(div, box.firstChild);
}

function _mimeOf(name) {
    if (name.endsWith(".webp")) return "image/webp";
    if (name.endsWith(".png")) return "image/png";
    if (name.endsWith(".jpg") || name.endsWith(".jpeg")) return "image/jpeg";
    if (name.endsWith(".mp3")) return "audio/mpeg";
    if (name.endsWith(".wav")) return "audio/wav";
    return "application/octet-stream";
}

/** Ngày thuộc nhóm 30 ngày nào (trùng với tools/publish_online.py). */
function _monthKeyOf(day) {
    // Python: mkey = day // 30 + 1  ⇒ ngày 1-29 → 01, 30-59 → 02, 60-89 → 03
    return String(Math.floor(Number(day) / 30) + 1).padStart(2, "0");
}

// Tải trước ngày kế bên (1 file ~20 KB) để bấm ←/→ là hiện ngay.
const prefetchingDays = new Set();
function prefetchDay(dayNum) {
    const n = Number(dayNum);
    const slug = slugOf(currentLanguage);
    if (!n || !slug || !courseIndex) return;
    if (courseDayCache[n] || prefetchingDays.has(n)) return;
    if (!VOCAB_DATA_CFG) return;
    if (navigator.connection && (navigator.connection.saveData
            || /2g/.test(navigator.connection.effectiveType || ""))) return;
    prefetchingDays.add(n);
    const base = `${VOCAB_DATA_CFG.dataBase}/${encodeURIComponent(slug)}`;
    fetch(`${base}/day/${String(n).padStart(4, "0")}.json?v=${COURSE_DATA_VERSION}`,
          { cache: "default" })
        .then(r => r.ok ? r.json() : null)
        .then(j => {
            if (j && (j.vocab || j.quiz || j.dialogue) && slug === slugOf(currentLanguage)) {
                courseDayCache[n] = j;
            }
        })
        .catch(() => { })
        .finally(() => prefetchingDays.delete(n));
}


async function ensureCourseLoaded() {
    const slug = slugOf(currentLanguage);
    if (!slug) {
        // Gói 10: chưa chọn được ngôn ngữ (đang tải danh sách) ⇒ chờ, đừng
        // báo "Chưa có khóa học AI" (sai lệch thông tin).
        return;
    }
    const token = ++courseLoadToken;
    if (courseData && courseSlug === slug && courseIndex) {
        renderCourseShell();
        return;
    }
    // Cache index theo khóa: đổi đi đổi lại gần như tức thì.
    const cached = courseIndexCache[slug];
    if (cached && Array.isArray(cached.days) && cached.days.length) {
        courseSlug = slug;
        courseIndex = cached.days;
        staticCourseMeta = cached.meta || null;
        courseData = { days: cached.days, level: cached.level || "" };
        if (dayInput) dayInput.disabled = false;
        renderCourseShell();
        return;
    }
    courseSlug = slug;
    courseData = null;
    courseIndex = null;
    courseDayCache = {};
    if (dayInput) dayInput.disabled = true;

    // 0) DỮ LIỆU TĨNH (data/<slug>/index.json) — có sẵn cho cả 8 khóa, dùng
    //    cho CẢ local lẫn static để không phải parse course.json 87–101 MB.
    if (VOCAB_DATA_CFG) {
        try {
            const base = `${VOCAB_DATA_CFG.dataBase}/${encodeURIComponent(slug)}`;
            const ir = await fetchWithTimeout(
                `${base}/index.json?v=${COURSE_DATA_VERSION}`,
                { cache: "default" }, 10000).catch(() => null);
            if (token !== courseLoadToken || slug !== slugOf(currentLanguage)) return;
            if (ir && ir.ok) {
                const idx = await ir.json();
                if (token !== courseLoadToken || slug !== slugOf(currentLanguage)) return;
                if (idx && Array.isArray(idx.days) && idx.days.length) {
                    courseIndex = idx.days;
                    staticCourseMeta = idx;
                    courseData = { days: idx.days, level: idx.level || "" };
                    courseIndexCache[slug] = {
                        days: idx.days, level: idx.level || "", meta: idx
                    };
                    if (dayInput) dayInput.disabled = false;
                    renderCourseShell();
                    return;
                }
            }
        } catch (e) { /* không có dữ liệu tĩnh ⇒ thử API bên dưới */ }
    }

    // 1) API nhẹ: index + tải từng ngày
    try {
        const r = await fetchWithTimeout(
            `api/vocab/course/${encodeURIComponent(slug)}/index`, {}, 15000);
        if (r.ok) {
            const j = await r.json();
            if (token !== courseLoadToken || slug !== slugOf(currentLanguage)) return;
            if (j && j.ok && Array.isArray(j.days) && j.days.length) {
                courseIndex = j.days;
                courseData = { days: j.days, level: j.level || "" };
                courseIndexCache[slug] = {
                    days: j.days, level: j.level || "", meta: null
                };
                if (dayInput) dayInput.disabled = false;
                // Gói 9: KHÔNG nạp manifest ở đây — renderCourseDay sẽ nạp
                // manifest THEO NGÀY (vài KB) để trang mở nhanh.
                renderCourseShell();
                return;
            }
        }
    } catch (e) { /* không có API ⇒ fallback bên dưới */ }

    // 2) fallback: tải course.json (file lớn)
    try {
        let res = await fetch(`data/ai_courses/${slug}/course.json`).catch(() => null);
        if (!res || !res.ok) res = await fetch(`../data/ai_courses/${slug}/course.json`).catch(() => null);
        if (!res || !res.ok) throw new Error("no course");
        const full = await res.json();
        if (token !== courseLoadToken || slug !== slugOf(currentLanguage)) return;
        courseData = full;
    } catch (e) {
        if (token !== courseLoadToken || slug !== slugOf(currentLanguage)) return;
        if (dayInput) dayInput.disabled = false;
        if (dayLabel) dayLabel.textContent = "";
        progressBadge.textContent = "";
        // Không còn nhắc việc đẩy dữ liệu lên git — dữ liệu nằm NGAY trên máy,
        // trang đọc trực tiếp từ data/ local qua server của app.
        const tip = (location.protocol === "file:")
            ? `⚠ Trang đang mở sai cách (file://).<br>
                Dữ liệu (từ vựng · ảnh · âm thanh) nằm <b>ngay trên máy bạn</b> —<br>
                mở app VocabApp rồi vào <b>http://127.0.0.1:5690/index</b> là thấy ngay, không cần GitHub.`
            : `🤖 Chưa có khóa học AI cho <b>${escapeHtml(currentLanguage || "(chưa chọn khóa)")}</b>.<br><br>
                Mở app desktop → tab 🎓 Học Tập → bấm 🤖 Sinh khóa học AI —<br>
                khóa học lưu ngay trên máy, trang này đọc trực tiếp từ <b>data/</b> local.`;
        courseContent.innerHTML = `
            <p style="color:var(--text-muted);padding:30px 10px;text-align:center;">
                ${tip}
            </p>`;
        return;
    }
    // Gói 9 (17/11): KHÔNG nạp manifest toàn bộ ở đây (103 MB) — renderCourseDay
    // sẽ nạp manifest THEO NGÀY (vài KB) ⇒ trang mở nhanh.
    renderCourseShell();
}

// ─── Manifest media (ảnh minh họa + âm thanh) ───────────────────────────────
let mediaIndex = null;
let mediaIndexPromise = null;
const mediaLoadedDays = new Set();

// Gói 9 (17/11): manifest media đầy đủ = 211.524 entry ≈ 103 MB ⇒ tải file
// mất **82 giây** (đo thật) ⇒ trang học như đứng hình. Nay nạp manifest
// **theo ngày** qua API `/api/media/manifest?slug=..&day=..` ⇒ chỉ vài chục KB.
async function loadMediaIndex(day) {
    const slug = (typeof slugOf === "function" ? slugOf(currentLanguage) : (currentLanguage || ""));
    const key = day ? `${slug}#${day}` : slug;
    if (mediaLoadedDays.has(key)) return mediaIndex;

    // 1) API theo ngày (nhanh)
    try {
        const q = day ? `?slug=${encodeURIComponent(slug)}&day=${encodeURIComponent(day)}`
                      : `?slug=${encodeURIComponent(slug)}`;
        const res = await fetch(`api/media/manifest${q}`).catch(() => null);
        if (res && res.ok) {
            const j = await res.json();
            if (j && j.items) {
                mediaIndex = mediaIndex || { items: {} };
                Object.assign(mediaIndex.items, j.items);
                mediaLoadedDays.add(key);
                return mediaIndex;
            }
        }
    } catch (e) { /* fallback xuống dưới */ }

    // 2) Fallback: tải file manifest đầy đủ (chậm nhưng vẫn hoạt động)
    if (mediaIndexPromise) return mediaIndexPromise;
    mediaIndexPromise = (async () => {
        try {
            let res = await fetch("data/media/index.json").catch(() => null);
            if (!res || !res.ok) res = await fetch("../data/media/index.json").catch(() => null);
            if (!res || !res.ok) { mediaIndex = { items: {} }; return mediaIndex; }
            mediaIndex = await res.json();
            if (!mediaIndex.items) mediaIndex.items = {};
        } catch (e) {
            mediaIndex = { items: {} };
        }
        return mediaIndex;
    })();
    return mediaIndexPromise;
}

function mediaEntry(ref) {
    if (!ref) return null;
    if (isCourseRecording(ref)) return {url:courseAudioUrl(ref, slugOf(currentLanguage))};
    // BẢN ONLINE: ref → đường dẫn file lấy từ `media_map` của ngày (đã tải).
    if (_cfgMode() === "static") {
        const rel = staticMediaMap[ref];
        if (rel) return { rel_path: rel, _static: true };
        // Chưa tải gói media ⇒ thử đường dẫn trực tiếp (nếu bản deploy có
        // kèm media) — nếu không thì trả null ⇒ hiện "chưa có media".
        return null;
    }
    let r = (mediaIndex && mediaIndex.items) ? mediaIndex.items[ref] : null;
    if (r) return r;
    // Parity desktop: ref không phải m_* → chấp nhận rel_path kho data/
    // ("media/<slug>/d0001/x.webp" hoặc "audio/<slug>/.../x.mp3", có thể "data/" prefix).
    if (typeof ref !== "string") return null;
    const safe = String(ref).trim().replace(/\\/g, "/").replace(/^data\//, "");
    if (!safe || safe.includes("..") || safe.startsWith("/")) return null;
    if (!/^(media|audio)\//.test(safe)) return null;
    return { rel_path: safe, _direct: true };
}

function isCourseRecording(ref) {
    return typeof ref === "string" && /^course-audio\/[0-9a-f]{16}\.mp3$/.test(ref);
}

function courseAudioUrl(ref, slug) {
    const base = VOCAB_DATA_CFG?.courseAudioBase?.[slug];
    if (!base || !isCourseRecording(ref)) return ref;
    const file = ref.slice("course-audio/".length);
    return base + "/" + file.slice(0, 2) + "/" + file;
}

function mediaUrl(ref) {
    const e = mediaEntry(ref);
    if (!e) return "";
    if (e.url) return e.url;
    if (!e.rel_path) return "";
    // Bản ONLINE: file nằm trong gói .zip đã giải nén ⇒ dùng object URL.
    if (e._static) {
        const rel = e.rel_path;
        const parts = /^media\/([^/]+)\/d(\d+)\//.exec(rel);
        if (parts) {
            const month = _monthKeyOf(parts[2]);
            const key = parts[1] + "|m" + month + "|" + bundleRevision(parts[1], month);
            if (mediaBundles[key]?.[rel]) return mediaBundles[key][rel];
        }
        return "";      // chưa có gói media ⇒ không hiện ảnh/audio
    }
    // rel_path = "media/<slug>/d0001/xxx.webp" ; web root chứa "data/"
    return "data/" + e.rel_path;
}


// Approved VocabularyApp-owned illustrations, bound to complete original card content; not a dictionary.
const CURATED_LOCAL_JA = {"567":{"name":"ja12.webp","sha":"ed875f82cf0fb1a56acb7f376e564cbe33d540e92685eb3b2c08462e44904495","row":{"word":"花見","reading":"はなみ","pronunciation":"hanami","part_of_speech":"Danh từ","meaning_vi":"việc ngắm hoa, thường là hoa anh đào","example_sentence":"春ですね。暖かい日に花見をするのが好きです。","example_meaning_vi":"Mùa xuân. Tôi thích đi ngắm hoa vào ngày ấm.","example_target":"春ですね。暖かい日に花見をするのが好きです。","example_vi":"Mùa xuân. Tôi thích đi ngắm hoa vào ngày ấm.","audio_ref":"course-audio/7c3b37f2dc389207.mp3","meaning_audio_ref":"course-audio/6e68643c9218981b.mp3"}},"1290":{"name":"ja03.webp","sha":"d563bfa209f3d85dfa24fd6a671270ca0c19dab38396c8d51df8f60a6c999921","row":{"word":"カメラ","reading":"カメラ","pronunciation":"kamera","part_of_speech":"Danh từ","meaning_vi":"máy ảnh","example_sentence":"かしこまりました。海岸までの車の手配が完了しました。カメラをお忘れなく。","example_meaning_vi":"Vâng ạ. Tôi đã thu xếp xong xe đưa quý khách đến bờ biển. Quý khách nhớ mang theo máy ảnh nhé.","example_target":"かしこまりました。海岸までの車の手配が完了しました。カメラをお忘れなく。","example_vi":"Vâng ạ. Tôi đã thu xếp xong xe đưa quý khách đến bờ biển. Quý khách nhớ mang theo máy ảnh nhé.","audio_ref":"course-audio/fb2e9d0e260d8f8d.mp3","meaning_audio_ref":"course-audio/185ce3af8b43d246.mp3"}}};
const curatedLocalCache = new Map(); // max two approved images, per browser page lifetime
// Explicit complete citation + quiz per reviewed course day, never a dictionary lookup.
const P02_UI = {"933":{"word":"日","reading":"にち","pronunciation":"nichi","word_audio_ref":"course-audio/e0914aca4210ee74.mp3","bare_audio_sha256":"fcbd36fc737a8fcf0702fa2dee46ed769b6f91aa7d30447ac60ce81eb017a3f3","contextual_citation":{"schema_version":1,"display":"何日","reading":"なんにち","romaji":"nannichi","meaning_vi":"bao nhiêu ngày","audio_ref":"course-audio/32737b7769196faf.mp3","audio_sha256":"960b108d5e3e20d5d6da1775668e6afe67426bc6c8d516c7145fa1be16bad687","utterance_ja":"はい。私には、週に何日休めるかが大事です。夜の仕事が続くと、体はたいへん疲れますから。","turn":2,"start":9,"end":11,"source":{"kind":"frozen_original_staged_scene","day":933,"path":"data/logs/ja_parallel/before_v5_reviewed_20261217/main.gz","sha256":"7e34e8e8e6e43c156b1d413834acc1945369be4a092c87466d7a3f82f7fb91ce","day_sha256":"d68dae3cc64fc34f4ff89205515fd1ec5e68d4045a9eedca53996940524ab275","original_turn":2,"original_ja":"はい。仕事が大変でも、週に何日休めるかを見ています。","start":13,"end":15,"word":"日","reading":"にち","romaji":"nichi","word_row_sha256":"00cf2f512e79df6ec91686e5bb88c3da44865f4da2e17b97191d8f0834e487e2"}},"contextual_audio_ref":"course-audio/32737b7769196faf.mp3","mixed_question":{"question":"Người tìm việc muốn xác nhận điều gì về số ngày nghỉ?","options":["Số ngày nghỉ trong mỗi tuần","Ngày bắt đầu làm việc","Số tháng trong thời gian thử việc","Giờ kết thúc ca đêm"],"answer_index":0,"explanation":"Trong lời thoại, 何日 (なんにち) nghĩa là bao nhiêu ngày.","contextual_card_word":"日","contextual_citation_schema_version":1},"raw_core":{"word":"日","reading":"にち","pronunciation":"nichi","part_of_speech":"Trợ số từ","meaning_vi":"ngày, đơn vị đếm số ngày","example_sentence":"はい。私には、週に何日休めるかが大事です。夜の仕事が続くと、体はたいへん疲れますから。","example_meaning_vi":"Vâng. Với tôi, quan trọng là mỗi tuần được nghỉ mấy ngày. Nếu phải làm đêm liên tiếp thì người rất mệt.","example_target":"はい。私には、週に何日休めるかが大事です。夜の仕事が続くと、体はたいへん疲れますから。","example_vi":"Vâng. Với tôi, quan trọng là mỗi tuần được nghỉ mấy ngày. Nếu phải làm đêm liên tiếp thì người rất mệt.","audio_ref":"course-audio/e0914aca4210ee74.mp3","meaning_audio_ref":"course-audio/72e96ea038a87bec.mp3","contextual_audio_ref":"course-audio/32737b7769196faf.mp3"},"normalized_core":{"word":"日","reading":"にち","pronunciation":"nichi","part_of_speech":"Trợ số từ","meaning_vi":"ngày, đơn vị đếm số ngày","example_sentence":"はい。私には、週に何日休めるかが大事です。夜の仕事が続くと、体はたいへん疲れますから。","example_meaning_vi":"Vâng. Với tôi, quan trọng là mỗi tuần được nghỉ mấy ngày. Nếu phải làm đêm liên tiếp thì người rất mệt.","example_target":"はい。私には、週に何日休めるかが大事です。夜の仕事が続くと、体はたいへん疲れますから。","example_vi":"Vâng. Với tôi, quan trọng là mỗi tuần được nghỉ mấy ngày. Nếu phải làm đêm liên tiếp thì người rất mệt.","audio_ref":"course-audio/e0914aca4210ee74.mp3","meaning_audio_ref":"course-audio/72e96ea038a87bec.mp3","contextual_audio_ref":"course-audio/32737b7769196faf.mp3","ipa":"nichi","pos":"num.","phonetic_note":"","image_prompt":null,"image_ref":null,"syllables":[],"pitch_accent":"","rhymes":[],"etymology":"","sources":[]}},"2453":{"word":"分","reading":"ふん","pronunciation":"fun","word_audio_ref":"course-audio/4b3388be26d41aa7.mp3","bare_audio_sha256":"3d9fab8c387e61338be3393998c0d203c45982b53b8861a1027e355a946de85b","contextual_citation":{"schema_version":1,"display":"15分","reading":"じゅうごふん","romaji":"juugofun","meaning_vi":"15 phút","audio_ref":"course-audio/63615696d4be989d.mp3","audio_sha256":"0d47dab08582f94745817286623ff0442fb110fb5f4f5ef670116720d8919e4d","utterance_ja":"私は15分単位で昼寝の時間を決めています。きのうは二回分で、30分取りました。","turn":2,"start":2,"end":5,"source":{"kind":"selected_unmatched_v2","day":2453,"path":"selected-unmatched-v2.json","sha256":"ab408f31d6493a8df2f8a4c607fab35f03b134ecbb84fc03f5ce6afe9506c965","day_sha256":"a8a87a784821a5ba079c86cf4ba0b7daccfb8fecab4c0ae7575b45af70ceba31","original_turn":2,"original_ja":"15分単位で取るようにしてます。30分くらい?","start":0,"end":3,"word":"分","reading":"ふん","romaji":"fun","word_row_sha256":"6e66effb5ee1f13badd8aa7802c9dbb35fd6579bc3e4775ced0c378d9116746b","id":7835}},"contextual_audio_ref":"course-audio/63615696d4be989d.mp3","mixed_question":{"question":"Người nói chia thời lượng ngủ trưa thành những khoảng bao lâu?","options":["30 phút","15 phút","Một tiếng rưỡi","Nửa ngày"],"answer_index":1,"explanation":"Trong lời thoại, 15分 (じゅうごふん) nghĩa là 15 phút.","contextual_card_word":"分","contextual_citation_schema_version":1},"raw_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"私は15分単位で昼寝の時間を決めています。きのうは二回分で、30分取りました。","example_meaning_vi":"Tôi chia thời gian ngủ trưa thành từng khoảng 15 phút. Hôm qua tôi dành hai khoảng, tức 30 phút.","example_target":"私は15分単位で昼寝の時間を決めています。きのうは二回分で、30分取りました。","example_vi":"Tôi chia thời gian ngủ trưa thành từng khoảng 15 phút. Hôm qua tôi dành hai khoảng, tức 30 phút.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/63615696d4be989d.mp3"},"normalized_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"私は15分単位で昼寝の時間を決めています。きのうは二回分で、30分取りました。","example_meaning_vi":"Tôi chia thời gian ngủ trưa thành từng khoảng 15 phút. Hôm qua tôi dành hai khoảng, tức 30 phút.","example_target":"私は15分単位で昼寝の時間を決めています。きのうは二回分で、30分取りました。","example_vi":"Tôi chia thời gian ngủ trưa thành từng khoảng 15 phút. Hôm qua tôi dành hai khoảng, tức 30 phút.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/63615696d4be989d.mp3","ipa":"fun","pos":"n.","phonetic_note":"","image_prompt":null,"image_ref":null,"syllables":[],"pitch_accent":"","rhymes":[],"etymology":"","sources":[]}},"2456":{"word":"分","reading":"ふん","pronunciation":"fun","word_audio_ref":"course-audio/4b3388be26d41aa7.mp3","bare_audio_sha256":"3d9fab8c387e61338be3393998c0d203c45982b53b8861a1027e355a946de85b","contextual_citation":{"schema_version":1,"display":"1分","reading":"いっぷん","romaji":"ippun","meaning_vi":"1 phút","audio_ref":"course-audio/3cace3494331dca6.mp3","audio_sha256":"eb2bbae74f0dbf22595e5f2ec28c8f356c61afcbc966786ecfc9db8d4a8898c5","utterance_ja":"その区には小さな宿があります。駅の北口から徒歩で1分です。","turn":3,"start":24,"end":26,"source":{"kind":"selected_unmatched_v2","day":2456,"path":"selected-unmatched-v2.json","sha256":"ab408f31d6493a8df2f8a4c607fab35f03b134ecbb84fc03f5ce6afe9506c965","day_sha256":"9c20d0a35593835582c1797872757f693a304c72865389eed63c1c17bf835639","original_turn":3,"original_ja":"はい。エリアは中区で、チェックアウト終了時刻は午前10:00になります。また、最寄り駅の元町・中華街駅から徒歩で1分です。","start":56,"end":58,"word":"分","reading":"ふん","romaji":"fun","word_row_sha256":"5f5bf782e290a908d4ce94710b42cf80fa0551280f84339e0b58027f2cc18d3d","id":3194}},"contextual_audio_ref":"course-audio/3cace3494331dca6.mp3","mixed_question":{"question":"Theo lời nhân viên, đi bộ từ cửa bắc nhà ga tới chỗ trọ mất bao lâu?","options":["Một giờ","Mười phút","Một phút","Một ngày"],"answer_index":2,"explanation":"Trong lời thoại, 1分 (いっぷん) nghĩa là 1 phút.","contextual_card_word":"分","contextual_citation_schema_version":1},"raw_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"その区には小さな宿があります。駅の北口から徒歩で1分です。","example_meaning_vi":"Trong quận đó có một chỗ trọ nhỏ. Từ cửa bắc nhà ga, đi bộ đến đó mất một phút.","example_target":"その区には小さな宿があります。駅の北口から徒歩で1分です。","example_vi":"Trong quận đó có một chỗ trọ nhỏ. Từ cửa bắc nhà ga, đi bộ đến đó mất một phút.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/3cace3494331dca6.mp3"},"normalized_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"その区には小さな宿があります。駅の北口から徒歩で1分です。","example_meaning_vi":"Trong quận đó có một chỗ trọ nhỏ. Từ cửa bắc nhà ga, đi bộ đến đó mất một phút.","example_target":"その区には小さな宿があります。駅の北口から徒歩で1分です。","example_vi":"Trong quận đó có một chỗ trọ nhỏ. Từ cửa bắc nhà ga, đi bộ đến đó mất một phút.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/3cace3494331dca6.mp3","ipa":"fun","pos":"n.","phonetic_note":"","image_prompt":null,"image_ref":null,"syllables":[],"pitch_accent":"","rhymes":[],"etymology":"","sources":[]}},"2503":{"word":"分","reading":"ふん","pronunciation":"fun","word_audio_ref":"course-audio/4b3388be26d41aa7.mp3","bare_audio_sha256":"3d9fab8c387e61338be3393998c0d203c45982b53b8861a1027e355a946de85b","contextual_citation":{"schema_version":1,"display":"8時30分","reading":"はちじさんじゅっぷん","romaji":"hachiji sanjuppun","meaning_vi":"8 giờ 30","audio_ref":"course-audio/9e6f3a6aadcfcb74.mp3","audio_sha256":"dd57e1b723deaa60acd024886c4c4f53af1da3be7bfc26d59f18e55268b47e3c","utterance_ja":"今年の案内では、点灯は夜の8時、火が消えるのは8時30分です。見物の場所は、それより前に決めておきましょう。","turn":6,"start":23,"end":28,"source":{"kind":"selected_unmatched_v2","day":2503,"path":"selected-unmatched-v2.json","sha256":"ab408f31d6493a8df2f8a4c607fab35f03b134ecbb84fc03f5ce6afe9506c965","day_sha256":"0d466baa6e841f5dec1b825660c06e65ae4505bd1f309824835521cf7d5965a7","original_turn":6,"original_ja":"観光という観点だと、午後8時着火で8時30分には消えるので、結構シビアなイベントです。","start":17,"end":22,"word":"分","reading":"ふん","romaji":"fun","word_row_sha256":"68edc52d2237275520094afc12647fc3b71e091bf96d1029b40e85e8177027c6","id":10946}},"contextual_audio_ref":"course-audio/9e6f3a6aadcfcb74.mp3","mixed_question":{"question":"Theo thông báo mà người nói nhắc tới, lửa tắt lúc mấy giờ?","options":["8 giờ tối","30 phút trước 8 giờ","8 giờ 30 sáng","8 giờ 30 tối"],"answer_index":3,"explanation":"Trong lời thoại, 8時30分 (はちじさんじゅっぷん) nghĩa là 8 giờ 30.","contextual_card_word":"分","contextual_citation_schema_version":1},"raw_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"今年の案内では、点灯は夜の8時、火が消えるのは8時30分です。見物の場所は、それより前に決めておきましょう。","example_meaning_vi":"Theo thông báo năm nay, lửa được thắp lúc tám giờ tối và tắt lúc tám giờ rưỡi tối. Mình chọn chỗ đứng xem trước thời điểm đó nhé.","example_target":"今年の案内では、点灯は夜の8時、火が消えるのは8時30分です。見物の場所は、それより前に決めておきましょう。","example_vi":"Theo thông báo năm nay, lửa được thắp lúc tám giờ tối và tắt lúc tám giờ rưỡi tối. Mình chọn chỗ đứng xem trước thời điểm đó nhé.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/9e6f3a6aadcfcb74.mp3"},"normalized_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"今年の案内では、点灯は夜の8時、火が消えるのは8時30分です。見物の場所は、それより前に決めておきましょう。","example_meaning_vi":"Theo thông báo năm nay, lửa được thắp lúc tám giờ tối và tắt lúc tám giờ rưỡi tối. Mình chọn chỗ đứng xem trước thời điểm đó nhé.","example_target":"今年の案内では、点灯は夜の8時、火が消えるのは8時30分です。見物の場所は、それより前に決めておきましょう。","example_vi":"Theo thông báo năm nay, lửa được thắp lúc tám giờ tối và tắt lúc tám giờ rưỡi tối. Mình chọn chỗ đứng xem trước thời điểm đó nhé.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/9e6f3a6aadcfcb74.mp3","ipa":"fun","pos":"n.","phonetic_note":"","image_prompt":null,"image_ref":null,"syllables":[],"pitch_accent":"","rhymes":[],"etymology":"","sources":[]}},"2504":{"word":"分","reading":"ふん","pronunciation":"fun","word_audio_ref":"course-audio/4b3388be26d41aa7.mp3","bare_audio_sha256":"3d9fab8c387e61338be3393998c0d203c45982b53b8861a1027e355a946de85b","contextual_citation":{"schema_version":1,"display":"10分","reading":"じゅっぷん","romaji":"juppun","meaning_vi":"10 phút","audio_ref":"course-audio/59daf4d0a2a0fffa.mp3","audio_sha256":"494ef4b15ba9243f0619002313ff8c0568d4c1cc2ef5ba72dc2658e94298fce2","utterance_ja":"その役所なら、ここから車で10分くらいです。道が混むと、もう少しかかります。","turn":2,"start":13,"end":16,"source":{"kind":"selected_unmatched_v2","day":2504,"path":"selected-unmatched-v2.json","sha256":"ab408f31d6493a8df2f8a4c607fab35f03b134ecbb84fc03f5ce6afe9506c965","day_sha256":"1053ecc313819ddca78f0df1f204f9c4b8dd173c01090d1c3d925aecf70713bc","original_turn":2,"original_ja":"市役所までは、車で10分くらいですね。","start":9,"end":12,"word":"分","reading":"ふん","romaji":"fun","word_row_sha256":"6e66effb5ee1f13badd8aa7802c9dbb35fd6579bc3e4775ced0c378d9116746b","id":10297}},"contextual_audio_ref":"course-audio/59daf4d0a2a0fffa.mp3","mixed_question":{"question":"Nếu đường không đông, người nói ước tính lái xe tới cơ quan hành chính mất bao lâu?","options":["Khoảng 10 phút","Khoảng một giờ","Đúng 30 phút","Chưa tới một phút"],"answer_index":0,"explanation":"Trong lời thoại, 10分 (じゅっぷん) nghĩa là 10 phút.","contextual_card_word":"分","contextual_citation_schema_version":1},"raw_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"その役所なら、ここから車で10分くらいです。道が混むと、もう少しかかります。","example_meaning_vi":"Nếu là cơ quan đó thì từ đây lái xe mất khoảng mười phút. Nếu đường đông sẽ lâu hơn một chút.","example_target":"その役所なら、ここから車で10分くらいです。道が混むと、もう少しかかります。","example_vi":"Nếu là cơ quan đó thì từ đây lái xe mất khoảng mười phút. Nếu đường đông sẽ lâu hơn một chút.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/59daf4d0a2a0fffa.mp3"},"normalized_core":{"word":"分","reading":"ふん","pronunciation":"fun","part_of_speech":"Danh từ chỉ đơn vị, trợ số từ","meaning_vi":"phút, đơn vị thời gian","example_sentence":"その役所なら、ここから車で10分くらいです。道が混むと、もう少しかかります。","example_meaning_vi":"Nếu là cơ quan đó thì từ đây lái xe mất khoảng mười phút. Nếu đường đông sẽ lâu hơn một chút.","example_target":"その役所なら、ここから車で10分くらいです。道が混むと、もう少しかかります。","example_vi":"Nếu là cơ quan đó thì từ đây lái xe mất khoảng mười phút. Nếu đường đông sẽ lâu hơn một chút.","audio_ref":"course-audio/4b3388be26d41aa7.mp3","meaning_audio_ref":"course-audio/48a4cddf15933a08.mp3","contextual_audio_ref":"course-audio/59daf4d0a2a0fffa.mp3","ipa":"fun","pos":"n.","phonetic_note":"","image_prompt":null,"image_ref":null,"syllables":[],"pitch_accent":"","rhymes":[],"etymology":"","sources":[]}},"2249":{"word":"回","reading":"かい","pronunciation":"kai","word_audio_ref":"course-audio/9bd0ba7d0e56d04c.mp3","bare_audio_sha256":"94fc6978647d3ca108aa14a9ec05f09e4371365b29fc7bcd81e58636cff4e28b","contextual_citation":{"schema_version":1,"display":"二回","reading":"にかい","romaji":"nikai","meaning_vi":"hai lần","audio_ref":"course-audio/c079bc1a162df77a.mp3","audio_sha256":"c90e3d7981f949dfce6078d8e37482f54da3d1a774ee08d52fa7315f2dc53a42","utterance_ja":"私はジムに二回入会しましたが、どちらも途中で行かなくなりました。","turn":4,"start":5,"end":7,"source":{"kind":"selected_unmatched_v2","day":2249,"path":"selected-unmatched-v2.json","sha256":"ab408f31d6493a8df2f8a4c607fab35f03b134ecbb84fc03f5ce6afe9506c965","id":4740,"day_sha256":"b8a53af6ed20e24223b4fc3069cdbc5d53697e875e5fca4e20fbde9e35f74979","original_turn":4,"original_ja":"そうなんですよ、ジムも二回入会してどちらも途中で行かなくなりました","start":11,"end":13,"word":"回","reading":"かい","romaji":"kai","word_row_sha256":"e4aee7cb3e926ac7fe0a5dc4141b3276124962803d24c75d4a3331c1b94b70e6"}},"contextual_audio_ref":"course-audio/c079bc1a162df77a.mp3","mixed_question":{"question":"Người nói đã đăng ký làm hội viên phòng gym bao nhiêu lần?","options":["Một lần","Hai lần","Mỗi tuần hai buổi","Ba lần"],"answer_index":1,"explanation":"二回 (にかい) trong câu này đếm hai lần đăng ký hội viên, không phải số buổi tập trong tuần.","contextual_card_word":"回","contextual_citation_schema_version":1},"raw_core":{"word":"回","reading":"かい","pronunciation":"kai","part_of_speech":"Trợ số từ","meaning_vi":"lần, đơn vị đếm số lần thực hiện một việc","example_sentence":"私はジムに二回入会しましたが、どちらも途中で行かなくなりました。","example_meaning_vi":"Tôi đã đăng ký làm hội viên phòng gym hai lần, nhưng lần nào cũng bỏ dở, không đến tập nữa.","example_target":"私はジムに二回入会しましたが、どちらも途中で行かなくなりました。","example_vi":"Tôi đã đăng ký làm hội viên phòng gym hai lần, nhưng lần nào cũng bỏ dở, không đến tập nữa.","audio_ref":"course-audio/9bd0ba7d0e56d04c.mp3","meaning_audio_ref":"course-audio/036fcab1a1f76e19.mp3","contextual_audio_ref":"course-audio/c079bc1a162df77a.mp3"},"normalized_core":{"word":"回","reading":"かい","pronunciation":"kai","part_of_speech":"Trợ số từ","meaning_vi":"lần, đơn vị đếm số lần thực hiện một việc","example_sentence":"私はジムに二回入会しましたが、どちらも途中で行かなくなりました。","example_meaning_vi":"Tôi đã đăng ký làm hội viên phòng gym hai lần, nhưng lần nào cũng bỏ dở, không đến tập nữa.","example_target":"私はジムに二回入会しましたが、どちらも途中で行かなくなりました。","example_vi":"Tôi đã đăng ký làm hội viên phòng gym hai lần, nhưng lần nào cũng bỏ dở, không đến tập nữa.","audio_ref":"course-audio/9bd0ba7d0e56d04c.mp3","meaning_audio_ref":"course-audio/036fcab1a1f76e19.mp3","contextual_audio_ref":"course-audio/c079bc1a162df77a.mp3","ipa":"kai","pos":"num.","phonetic_note":"","image_prompt":null,"image_ref":null,"syllables":[],"pitch_accent":"","rhymes":[],"etymology":"","sources":[]}}};
const p02Eq=(a,b)=>a===b||(a!==null&&b!==null&&typeof a==='object'&&typeof b==='object'&&Array.isArray(a)===Array.isArray(b)&&Object.keys(a).length===Object.keys(b).length&&Object.keys(a).every(k=>Object.hasOwn(b,k)&&p02Eq(a[k],b[k])));
function p02Card(slug,lesson,v,q=null) {
 const p=slug==='tiếng_nhật'&&P02_UI[String(lesson?.day)];
 if(!p||!v||!p02Eq(v.contextual_citation,p.contextual_citation)||v.contextual_audio_ref!==p.contextual_audio_ref||v.word!==p.word||v.reading!==p.reading||v.pronunciation!==p.pronunciation||v.audio_ref!==p.word_audio_ref)return null;
 const core=Object.fromEntries(Object.entries(v).filter(([k])=>k!=='contextual_citation'));if(!p02Eq(core,p.raw_core)&&!p02Eq(core,p.normalized_core))return null;
 const c=p.contextual_citation,line=lesson.dialogue?.[0]?.turns?.[c.turn-1]?.line_target;
 if(line!==c.utterance_ja||Array.from(line).slice(c.start,c.end).join('')!==c.display||v.example_sentence!==line)return null;
 if(q&&!p02Eq(Object.fromEntries(Object.entries(q).filter(([k])=>k!=='_category')),p.mixed_question))return null;
 return c;
}
const p02AudioCache=new Map();
async function p02Panel(el,c) {
 if(!el||!c||!el.isConnected||!globalThis.crypto?.subtle)return;
 try{
 if(!p02AudioCache.has(c.audio_sha256))p02AudioCache.set(c.audio_sha256,(async()=>{
 // Owned course audio only. Same-origin relative assets; do not follow redirects or fetch foreign hosts.
 if(!/^course-audio\/[0-9a-f]{16}\.mp3$/.test(c.audio_ref))throw Error('ref');
 const u=new URL(c.audio_ref,location.href);
 if(u.origin!==location.origin)throw Error('origin');
 const r=await fetch(u,{redirect:'error',credentials:'same-origin'});if(!r.ok)throw Error('missing');
 const bytes=await r.arrayBuffer();const sum=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),b=>b.toString(16).padStart(2,'0')).join('');
 if(sum!==c.audio_sha256)throw Error('mismatch');return URL.createObjectURL(new Blob([bytes],{type:'audio/mpeg'}));
 })());
 const url=await p02AudioCache.get(c.audio_sha256);if(!el.isConnected)return;
 const p=document.createElement('p');p.className='p02-text';p.textContent='Cụm trong bài: '+c.display+' · '+c.reading+' ('+c.romaji+') · '+c.meaning_vi;
 const l=document.createElement('label');l.textContent='Nghe cả cụm: ';const a=document.createElement('audio');a.controls=true;a.preload='none';a.src=url;a.setAttribute('aria-label','Nghe cả cụm '+c.display);l.append(a);el.append(p,l);
 }catch(_){p02AudioCache.delete(c.audio_sha256);el.remove()}
}
function p02Hydrate(el,slug,lesson){
 for(const e of el.querySelectorAll('[data-p02-vocab]'))void p02Panel(e,p02Card(slug,lesson,lesson.vocab[Number(e.dataset.p02Vocab)]));
}

function curatedLocalCard(slug, day, v) {
    const s = slug === 'tiếng_nhật' && CURATED_LOCAL_JA[String(day)];
    return s && v && !v.image_ref && Object.keys(v).length === Object.keys(s.row).length
        && Object.entries(s.row).every(([k,x])=>Object.hasOwn(v,k) && v[k]===x) ? s : null;
}
async function hydrateCuratedLocal(root, slug, day, rows) {
    // First paint is never held while bytes are verified.
    for (const el of root.querySelectorAll('span[data-curated-local]')) {
        const i=Number(el.dataset.curatedLocal), s=curatedLocalCard(slug,day,rows[i]);
        if(!s || !el.isConnected || !globalThis.crypto?.subtle) continue;
        try {
            if(!curatedLocalCache.has(s.sha)) curatedLocalCache.set(s.sha, (async()=>{
                const u=new URL('lessons/media/'+s.name, location.href);
                if(u.origin!==location.origin) throw Error('origin');
                const r=await fetch(u,{redirect:'error',credentials:'same-origin'});
                if(!r.ok) throw Error('missing');
                const b=await r.arrayBuffer();
                const h=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',b)),x=>x.toString(16).padStart(2,'0')).join('');
                if(h!==s.sha) throw Error('changed');
                return URL.createObjectURL(new Blob([b],{type:'image/webp'}));
            })());
            const url=await curatedLocalCache.get(s.sha);
            if(!el.isConnected) continue;
            const box=document.createElement('div'); box.className='media-img-wrap';
            const img=document.createElement('img');img.className='media-img';img.loading='lazy';img.alt=s.row.meaning_vi;img.src=url;
            const credit=document.createElement('a');credit.className='media-credit';credit.href='lessons/CREDITS.md';credit.textContent='Tranh của VocabularyApp · OpenAI ImageGen';
            box.append(img,credit); el.replaceWith(box);
        } catch (_) {curatedLocalCache.delete(s.sha);el.remove();}
    }
}
function mediaImgHtml(ref, alt) {
    const e = mediaEntry(ref);
    if (!e) return "";
    const url = mediaUrl(ref);
    if (!url) return e._static ? '<span data-pending-image="' + escapeHtml(ref) + '" data-label="' + escapeHtml(alt || "") + '"></span>' : "";
    const credit = e.credit ? `<div class="media-credit">📷 ${escapeHtml(e.credit)}${e.license ? " · " + escapeHtml(e.license) : ""}</div>` : "";
    // FIX 2026-11-12 (Gói 3): file hỏng → hiện chip cảnh báo thay vì xoá im
    // lặng (trước: onerror xoá element ⇒ người dùng không biết là "không có
    // ảnh" hay "tải hỏng").
    return `<div class="media-img-wrap">
        <img class="media-img" loading="lazy" src="${escapeHtml(url)}" alt="${escapeHtml(alt || "")}"
             onerror="this.style.display='none';this.parentNode?.querySelector('.media-missing')?.remove();this.parentNode?.insertAdjacentHTML('beforeend','<div class=&quot;media-missing&quot;>⚠ Ảnh không tải được</div>');">
        ${credit}
    </div>`;
}

const S681_122_PINS={"たくさん":["たくさん","takusan","nhiều","course-audio/5ff3a7d78c96b84b.mp3","4deb1cd37592589c9af4a589d189fef096238d908c39414bf709c66e768f4210","course-audio/019c702b969b481d.mp3","80bd6b097ce8e35a838f0add992400e173d10a585ccadbd833426ef30784c3c3"],"地図":["ちず","chizu","bản đồ","course-audio/f4fee54ae260064c.mp3","eebe0ab08c4087ab94a019dd40a3854e7fedbb35c58dbbe425c54327dc1b16d8","course-audio/2883e8df99851be4.mp3","47987fc130c100a1b2ec4f29adc44c0b34b93ab5da47cb63beb061c79182c971"],"家族":["かぞく","kazoku","gia đình","course-audio/f1108b83491514a4.mp3","32bd9ad85db227c3d32854658ae7502d57802f4fe557d47cbf0b49160f0d843a","course-audio/ea45ee30f1678a99.mp3","238b9b6ac2c715d95fff5b8b63b6eb5b4a05b350ca8baef6abd716a675182812"],"忘れる":["わすれる","wasureru","để quên","course-audio/1193959626fd12ac.mp3","a2afb1c19de1770de0ddbc98113122ea27ca9ba0175f8ec8dbdbfb7c202a4c8b","course-audio/a72d6cc23da51a96.mp3","18e1878418cf262e3923fd25619b502f606ba4199c6e5742df34513bed27205f"],"本":["ほん","hon","sách","course-audio/3323b6a61acdb283.mp3","f3cf426ff6a29a2a6f9a3e0be35755b9c72add0bbbe97fcc21c7c90f29610f10","course-audio/aed5df72bf2aefa5.mp3","a6adac376f1a564534ce974d3f99678bf2d9d198b618a2378d8c22d5008cd408"],"欲しい":["ほしい","hoshii","muốn có","course-audio/8e8b959c7ec09dba.mp3","09e7fbc8a16c3eb2044d7505375d90cf4cbac239f0258bcd9f68cf63d0961d1e","course-audio/f78da7c276807e1f.mp3","1a0cbf71a9e2e5578af4e76424ecdfd5d176b41332f3211e36aec3a01edd81b1"],"読む":["よむ","yomu","đọc","course-audio/78f591c1f1d8b848.mp3","d6ff34390da182f99a5be4d0d9a805bbebb06c136f4c269bcecbcdda50272cad","course-audio/6cea41d7b1de240d.mp3","13cb26490700112b76c876a8747842a9d47b30f9c4bac22db9b7ecd9e8249f17"],"近く":["ちかく","chikaku","khu vực gần","course-audio/ebeee64864f26e06.mp3","f6b9259cb7f7d82608f5743dfa119e4805a5b4172fb6ef79f83cd93c2d563455","course-audio/fdc6d32822009461.mp3","56ffc8f0828b3d7a6a5a2dd277415ec070acd808d9a977edf57cd0164765aaf0"]};
const S681_122_SIG="1e9c32a817f3e6e35688f1db4a3dbfc7ae170b734987ec9604dbee0fc545ea08";
const S681_122_CACHE=new Map();
function s681Guard(slug,d){return slug==="tiếng_nhật"&&d?.day===122&&(d.reference_quiz_revision==="ja-s681-122-r1"||d.editorial_audio_policy?.source_sha==="3b74b4cecc049e564ca4f41d86d65570847a6cf7d6329125661cf0bb179c161b");}
function s681Canonical(v){if(Array.isArray(v))return v.map(s681Canonical);if(v&&typeof v==="object")return Object.fromEntries(Object.keys(v).sort().map(k=>[k,s681Canonical(v[k])]));return v;}
async function s681Valid(d){
 try{
  if(d.dialogue.length!==1||Object.keys(d.media?.dialogue_audio||{}).length||d.dialogue[0].audio_ref)return false;
  const w=d.vocab.map(v=>[v.word,v.reading,v.pronunciation,v.meaning_vi,v.audio_ref||"",v.meaning_audio_ref||""]),t=d.dialogue[0].turns.map(x=>[x.speaker,x.line_target,x.line_vi,x.audio_ref||"",x.vi_audio_ref||"",x.recording_status??null]);
  return await jaListenHash(new TextEncoder().encode(JSON.stringify(s681Canonical([d.day,d.reference_quiz_revision,d.title,d.topic,d.level,d.editorial_audio_policy,w,t]))))===S681_122_SIG;
 }catch(_){return false}
}
function s681WordCue(v,isVi,valid){
 const p=S681_122_PINS[v.word];if(!valid||!p)return '<span class="s681-missing">Chưa có bản ghi đã đối chiếu.</span>';
 return '<span class="s681-asset" data-s681-ref="'+p[isVi?5:3]+'" data-s681-sha="'+p[isVi?6:4]+'" data-s681-lang="'+(isVi?'VI':'JA')+'">Đang kiểm bản ghi…</span>';
}
async function s681Hydrate(root){
 const entries=[...root.querySelectorAll('.s681-asset')];
 await Promise.all(entries.map(async el=>{
  const ref=el.dataset.s681Ref,sh=el.dataset.s681Sha;
  try{
   if(!S681_122_CACHE.has(sh))S681_122_CACHE.set(sh,(async()=>{
    const u=new URL(ref,document.baseURI);if(u.origin!==location.origin)throw Error('origin');
    const res=await fetch(u,{redirect:"error",credentials:"same-origin"});if(!res.ok||Number(res.headers.get("Content-Length")||0)>3000000)throw Error('missing');
    const b=await res.arrayBuffer();if(!b.byteLength||b.byteLength>3000000||await jaListenHash(b)!==sh)throw Error('not verified');
    return URL.createObjectURL(new Blob([b],{type:"audio/mpeg"}));
   })().catch(e=>{S681_122_CACHE.delete(sh);throw e;}));
   const src=await S681_122_CACHE.get(sh);if(!el.isConnected)return;
   const a=document.createElement("audio");a.className='media-audio';a.controls=true;a.preload='none';a.src=src;a.setAttribute("aria-label",el.dataset.jvsLabel || (el.dataset.s681Lang==="JA"?"Nghe từ tiếng Nhật":"Nghe nghĩa tiếng Việt"));el.replaceChildren(a);
  }catch(_){if(el.isConnected)el.textContent=el.dataset.jvsLabel?el.dataset.jvsLabel+': tệp chưa có trên thiết bị hoặc không khớp.':'Chưa có bản ghi đã đối chiếu.';}
 }));
}

const JVS_KIND="ja-verified-slots-v1", JVS_SHA=/^[0-9a-f]{64}$/, JVS_REF=/^course-audio\/[0-9a-f]{16}\.mp3$/;
function jvsIntent(slug,d){return slug==="tiếng_nhật"&&d&&(d.editorial_audio_policy?.kind===JVS_KIND||d.editorial_audio_slot_mode===JVS_KIND)}
function jvsProjection(d){
 const st=x=>typeof x==="string"?x:"", get=(x,ks)=>ks.map(k=>st(x[k]));
 return [d.day,d.reference_quiz_revision,st(d.title),st(d.topic),st(d.phase),st(d.level),d.vocab.map(v=>get(v,['word','reading','pronunciation','meaning_vi','audio_ref','meaning_audio_ref'])),d.dialogue.map(q=>[st(q.audio_ref),q.turns.map(t=>get(t,['speaker','line_target','line_vi','audio_ref','vi_audio_ref']))]),d.media?.dialogue_audio||{}];
}
async function jvsChecked(d,idx,bytes){
 try{
  const rev=d.reference_quiz_revision,day=d.day;if(!Number.isInteger(day)||day<1||day>9999||typeof rev!=="string"||rev.length>64||!/^ja-[a-z0-9]+(?:-[a-z0-9]+)*$/.test(rev)||!jvsIntent("tiếng_nhật",d)||d.editorial_audio_slot_mode!==JVS_KIND||d.editorial_audio_policy?.kind!==JVS_KIND||Object.keys(d.editorial_audio_policy).length!==1)return null;
  const r=idx.entries?.[day+':'+rev];if(idx.schema!=="ja-verified-slot-index-v1"||!r||Object.keys(r).sort().join()!=="file_sha256,projection_sha256"||!JVS_SHA.test(r.file_sha256)||!JVS_SHA.test(r.projection_sha256)||!bytes?.byteLength||bytes.byteLength>180000||await jaListenHash(bytes)!==r.file_sha256)return null;
  const m=JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(bytes)),p=jvsProjection(d),t=p[7],v=p[6],keys=Object.keys(m).sort().join();if(keys!=="day,dialogue,projection_sha256,revision,schema,vocab"||m.schema!=="ja-verified-slot-sidecar-v1"||m.day!==day||m.revision!==rev||await jaListenHash(new TextEncoder().encode(JSON.stringify(s681Canonical(p))))!==r.projection_sha256||r.projection_sha256!==m.projection_sha256||Object.keys(p[8]).length||t.some(q=>q[0])||v.length<1||v.length>160||m.vocab.length!==v.length||m.dialogue.length!==t.length||t.length>32)return null;
  function pair(q,refs){return Array.isArray(q)&&q.length===2&&q.every((c,j)=>refs[j]?(Array.isArray(c)&&c.length===2&&c[0]===refs[j]&&typeof c[1]==="string"&&JVS_REF.test(c[0])&&JVS_SHA.test(c[1])):c===null)}
  if(!v.every((w,i)=>pair(m.vocab[i],w.slice(-2)))||!t.every((gs,i)=>Array.isArray(m.dialogue[i])&&m.dialogue[i].length===gs[1].length&&gs[1].length<=128&&gs[1].every((r,j)=>pair(m.dialogue[i][j],r.slice(-2)))))return null;
  return m;
 }catch(_){return null}
}
async function jvsBind(slug,d){
 if(!jvsIntent(slug,d))return null;
 try{
  const base=new URL("./ja-audio-slots/",document.baseURI);
  const read=async(name,max)=>{const u=new URL(name,base);if(u.origin!==location.origin)return null;const r=await fetch(u,{credentials:"same-origin",redirect:"error"});if(!r.ok||Number(r.headers.get("Content-Length")||0)>max)return null;const a=await r.arrayBuffer();return a.byteLength&&a.byteLength<=max?a:null;};
  const idx=JSON.parse(new TextDecoder().decode(await read("index-v1.json",1048576))),sha=idx.entries?.[d.day+":"+d.reference_quiz_revision]?.file_sha256;
  return JVS_SHA.test(sha)?await jvsChecked(d,idx,await read(sha+".json",180000)):null;
 }catch(_){return null}
}
function jvsCue(cell,label,trust){
 if(!cell)return '<span class="jvs-missing">'+label+': '+(trust?'chưa có bản ghi.':'chưa xác minh được bản ghi.')+'</span>';
 return '<span class="s681-asset jvs-asset" data-s681-ref="'+cell[0]+'" data-s681-sha="'+cell[1]+'" data-jvs-label="'+label+'">Đang kiểm '+label.toLowerCase()+'…</span>';
}
function jvsSummary(m,d){
 const t=d.dialogue.reduce((n,s)=>n+s.turns.length,0);
 if(!m)return 'Chưa đối chiếu được bản ghi của phiên bản này; bạn vẫn có thể đọc lời.';
 const r=m.dialogue.flat();return 'Bản ghi đã đối chiếu trong gói · Nhật '+r.filter(x=>x[0]).length+'/'+t+' lượt · Việt '+r.filter(x=>x[1]).length+'/'+t+' lượt. Phát được khi có tệp trên thiết bị.';
}

function mediaAudioHtml(ref, label) {
    const e = mediaEntry(ref);
    if (!e) return "";
    const url = mediaUrl(ref);
    if (!url) return e._static ? '<span data-pending-audio="' + escapeHtml(ref) + '" data-label="' + escapeHtml(label || "") + '"></span>' : "";
    // FIX 2026-11-12 (Gói 3): lỗi/404 → chip "⚠ Không có audio" (thay vì
    // xoá lặng lẽ ⇒ không phân biệt được "chưa sinh" với "file hỏng").
    return `<span class="media-audio-wrap">
        <audio class="media-audio" controls preload="none" src="${escapeHtml(url)}"
               onerror="this.style.display='none';this.parentNode?.querySelector('.media-missing')?.remove();this.parentNode?.insertAdjacentHTML('beforeend','<span class=&quot;media-missing&quot;>⚠ Không có audio</span>');"></audio>
    </span>`;
}

function renderCourseShell() {
    const days = (courseData.days || []).slice().sort((a, b) => a.day - b.day);
    courseDayNumbers = days.map(d => Number(d.day));
    if (!days.length) {
        // Không có ngày (dữ liệu lỗi/stub) ⇒ vẫn phải mở khoá ô ngày để người
        // dùng thử khóa khác, không được để kẹt disabled.
        if (dayInput) dayInput.disabled = false;
        courseContent.innerHTML = `<p style="color:var(--text-muted);padding:20px;text-align:center;">Khóa học chưa có ngày nào.</p>`;
        return;
    }
    if (dayInput) {
        dayInput.disabled = false;
        dayInput.min = String(courseDayNumbers[0]);
        dayInput.max = String(courseDayNumbers.at(-1));
    }
    const prog = getCourseProgress();
    const completed = jaRefDone(slugOf(currentLanguage),days,prog);
    const level = (courseData.level || "").trim();
    const levelTag = level ? ` · trình độ: ${escapeHtml(level)}` : "";
    progressBadge.textContent = `Hoàn thành ${completed.size}/${days.length} ngày${levelTag}`;

    // Nhớ ngày đang học; nếu chưa có thì lấy ngày chưa hoàn thành đầu tiên.
    const last = Number(prog.last_day || 0);
    const hasLast = last >= 1 && days.some(d => Number(d.day) === last);
    const firstPending = days.find(d => !completed.has(d.day));
    let initialDay = hasLast ? last : (firstPending || days[0]).day;
    if (courseDayNumbers.includes(pendingDay)) {
        initialDay = pendingDay;
    }
    pendingDay = 0;
    updateDayPicker(initialDay, null);
    renderCourseDay(initialDay);
}

// Presentation only. Canonical quiz objects, grading keys and saved scores are never rewritten.
let jaReferenceAttempt = null;
function jaRefRevision(slug,d){
 const r=d?.reference_quiz_revision;
 return slug==='tiếng_nhật' && typeof r==='string' && r.length<=64 && /^ja-[a-z0-9]+(?:-[a-z0-9]+)*$/.test(r) && r.trim()===r ? r : '';
}
function jaRefStrictProgress(){
 const raw=localStorage.getItem(courseProgressKey());if(raw===null)return {};
 const o=JSON.parse(raw),obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
 if(!obj(o)||('completed_days' in o && !Array.isArray(o.completed_days))||('quiz_scores' in o && !obj(o.quiz_scores))||('reference_quiz_versions' in o && !obj(o.reference_quiz_versions)))throw Error('Lịch sử điểm không hợp lệ; chưa thay đổi dữ liệu.');
 return o;
}
function jaRefCacheDiff(slug,meta,lesson){
 if(slug!=='tiếng_nhật')return false;
 const idx=jaRefRevision(slug,meta),rev=jaRefRevision(slug,lesson);
 return (!!idx && idx!==rev) || (!!lesson && Object.hasOwn(lesson,'reference_quiz_revision') && !rev) || (!!meta && Object.hasOwn(meta,'reference_quiz_revision') && !idx);
}
function jaRefScore(v){return Number.isInteger(v?.score)&&v.score>=0&&v.score<=100?v.score:null}
function jaRefState(slug,lesson,p){
 const rev=jaRefRevision(slug,lesson);if(!rev)return null;
 const day=String(lesson.day),pool=p.reference_quiz_versions?.[day] || {},s=jaRefScore(pool[rev]),old=jaRefScore(p.quiz_scores?.[day]);
 const prev=old!==null?['đề trước: '+old+'%']:((p.completed_days || []).includes(Number(day))?['đã hoàn thành đề trước']:[]);
 Object.keys(pool).sort().forEach(k=>{const z=jaRefScore(pool[k]);if(k!==rev && z!==null && jaRefRevision(slug,{reference_quiz_revision:k}))prev.push(k+': '+z+'%')});
 const label=(s===null?'Đề hiện tại: chưa làm':'Đề hiện tại: '+s+'% '+(s>=80?'· đạt':'· cần luyện lại'))+(prev.length?' | Lịch sử: '+prev.join('; '):'');
 return {passed:s!==null&&s>=80,score:s,revision:rev,label};
}
function jaRefDone(slug,days,p){
 const done=new Set(p.completed_days || []);if(slug==='tiếng_nhật')for(const d of days||[]){if(!d.reference_quiz_revision)continue;const s=jaRefState(slug,d,p);if(s){if(s.passed)done.add(Number(d.day));else done.delete(Number(d.day))}}return done;
}
function jaRefSet(p,day,rev,score,at){
 if(!jaRefRevision('tiếng_nhật',{reference_quiz_revision:rev})||jaRefScore({score})===null)throw Error('Mã đề hoặc điểm không hợp lệ');
 const valid=x=>x!==null && typeof x==='object'&&!Array.isArray(x);
 if(!Object.hasOwn(p,'reference_quiz_versions'))p.reference_quiz_versions={};const pool=p.reference_quiz_versions;
 if(!valid(pool)) throw Error('Lịch sử phiên bản không hợp lệ');
 const key=String(day);if(!Object.hasOwn(pool,key))pool[key]={};const hist=pool[key];
 if(!valid(hist) || (Object.hasOwn(hist,rev) && jaRefScore(hist[rev])===null))throw Error('Điểm lịch sử không hợp lệ');
 const old=jaRefScore(hist[rev]);if(old===null || score>old)hist[rev]={score,at};
 return p;
}
function jaOrderOptions(q, take) {
 const a=q.options || [], o=Array.from({length:a.length},(_,i)=>i);
 if(a.length<2 || a.length>26 || !Number.isInteger(q.answer_index) || q.answer_index<0 || q.answer_index>=a.length ||
    !a.every(x=>typeof x==='string' && x.trim()) || new Set(a.map(x=>x.normalize('NFKC').trim().toLowerCase())).size!==a.length) return o;
 const t=[q.question || '',q.explanation || '',...a].join('\n');
 if(/(?:^|[^\p{L}\p{N}_])[A-H](?![\p{L}\p{N}_])/u.test(t) || /(?:đáp án|phương án|lựa chọn)\s+(?:(?:là|thứ|số)\s+)?(?:[a-h](?![\p{L}\p{N}_])|[0-9]+(?![\p{L}\p{N}_])|trên|dưới|đầu|cuối)|(?:ở|nêu|kể)\s+(?:bên\s+)?(?:trên|dưới)|(?:câu|ý|mục|phương án|đáp án|lựa chọn|phát biểu)\s+(?:(?:ở|phía)\s+)?(?:trên|dưới|đầu tiên|cuối cùng|thứ\s+(?:nhất|hai|ba|tư|bốn|năm|sáu|bảy|tám)|đầu|cuối)|(?:đáp án|đáp số)\s+(?:đúng\s+)?(?:là\s+)?(?:[0-9]+|[a-h])(?![\p{L}\p{N}_])|(?:all|none) of the above|いずれも正しい|上記の(?:すべて|全て)/iu.test(t)) return o;
 const buf=new Uint32Array(1); if(!take && !globalThis.crypto?.getRandomValues) return o;
 const below=take || (n=>{const lim=0x100000000-(0x100000000 % n);do{globalThis.crypto.getRandomValues(buf)}while(buf[0]>=lim);return buf[0]%n});
 for(let i=o.length-1;i>0;--i){const j=below(i+1);[o[i],o[j]]=[o[j],o[i]]}return o;
}
function jaReferenceFor(slug,day,quiz,revisionKey=""){
 if(slug!=='tiếng_nhật' || !quiz.length)return null;
 const tag=JSON.stringify([day,revisionKey,quiz]);
 if(!jaReferenceAttempt || jaReferenceAttempt.tag!==tag) jaReferenceAttempt={day:Number(day),tag,orders:quiz.map(q=>jaOrderOptions(q)),answers:{},submitted:false};
 return jaReferenceAttempt;
}

function flattenQuiz(quizData) {
    if (Array.isArray(quizData)) return quizData;
    if (!quizData || typeof quizData !== "object") return [];
    const catNames = { vocab: "Từ vựng", pattern: "Cách dùng câu",
                       common: "Câu thông dụng", grammar: "Ngữ pháp", mixed: "Tổng hợp" };
    const out = [];
    ["vocab", "pattern", "common", "grammar", "mixed"].forEach(cat => {
        (quizData[cat] || []).forEach(q => {
            if (q && q.question) {
                out.push(Object.assign({}, q, { _category: catNames[cat] || cat }));
            }
        });
    });
    return out;
}

/** Bao bọc render: lỗi dữ liệu không được để màn hình kẹt "Đang tải…". */
async function renderCourseDay(dayNum, mode = courseStudyMode) {
    try {
        return await _renderCourseDay(dayNum, mode);
    } catch (e) {
        console.error("renderCourseDay lỗi", dayNum, e);
        const box = document.getElementById("course-content");
        if (box) {
            box.innerHTML = `<p style="color:var(--danger);padding:20px;text-align:center;line-height:1.5;">
                ⚠ Không hiển thị được Ngày ${escapeHtml(String(dayNum))}.<br>
                <span style="font-size:.85em;color:var(--text-muted);">${escapeHtml(String(e && e.message || e))}</span>
            </p>`;
        }
    }
}

async function _renderCourseDay(dayNum, mode) {
    const slug = slugOf(currentLanguage);
    if (mode === "cando" && slug !== "tiếng_nhật") {
        mode = "today";
        if (courseStudyMode === "cando") courseStudyMode = "today";
    }
    const token = ++courseRenderToken;
    if (jaReferenceAttempt && (slug!=='tiếng_nhật' || Number(dayNum)!==jaReferenceAttempt.day)) jaReferenceAttempt=null;
    GuidedLesson.stop();
    jaCanDoStopRecording();
    courseContent.querySelectorAll("audio").forEach(player => player.pause());
    if (!courseData || !Array.isArray(courseData.days)) return;
    const changeMode = async next => {
        if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
        // The original is a reference for this day only. Next day resumes the main dialogue.
        courseStudyMode = next === "original" ? "dialogue" : next;
        await renderCourseDay(dayNum, next);
        if (token + 1 === courseRenderToken) {
            courseContent.querySelector(".study-modes [aria-pressed=true]")?.focus({preventScroll:true});
        }
    };
    const guideRequest = mode === "today" || mode === "dialogue"
        ? GuidedLesson.find(slug, dayNum).catch(() => null) : null;
    let lesson = (courseData.days || []).find(d => Number(d.day) === Number(dayNum));
    // Gói 3: khi dùng API theo ngày, `courseData.days` chỉ là metadata ⇒ phải
    // tải nội dung ngày đó (cache theo ngày).
    const hasContent = d => d && (d.vocab || d.quiz || d.dialogue || d.alphabet || d.grammar || d.sentence_patterns || d.common_sentences);
    if (!hasContent(lesson)) {
        const cached = courseDayCache[dayNum];
        if (cached) {
            lesson = cached;
        } else if (courseIndex) {
            courseContent.innerHTML =
                `<p style="color:var(--text-muted);padding:20px;text-align:center;">⏳ Đang tải Ngày ${dayNum}…</p>`;
            // Nội dung tĩnh theo ngày (data/<slug>/day/<n>.json) — dùng cho cả
            // local lẫn static; thiếu/lỗi mới gọi API (tránh parse 90 MB).
            if (VOCAB_DATA_CFG) {
                try {
                    const base = `${VOCAB_DATA_CFG.dataBase}/${encodeURIComponent(slug)}`;
                    const r = await fetchWithTimeout(
                        `${base}/day/${String(dayNum).padStart(4, "0")}.json?v=${COURSE_DATA_VERSION}`,
                        { cache: "default" }, 10000);
                    if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
                    if (r.ok) {
                        const j = await r.json();
                        if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
                        if (hasContent(j)) {
                            lesson = j;
                            courseDayCache[dayNum] = lesson;
                            if (_cfgMode() === "static") {
                                staticMediaMap = j.media_map || staticMediaMap;
                            }
                        }
                    }
                } catch (e) { /* không có ⇒ thử API bên dưới */ }
            }
            if (!hasContent(lesson) && _cfgMode() !== "static") {
                try {
                    const r = await fetchWithTimeout(`api/vocab/course/${encodeURIComponent(slug)}/day/${dayNum}`, {}, 10000);
                    if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
                    if (r.ok) {
                        const j = await r.json();
                        if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
                        if (j && j.ok && j.lesson) {
                            lesson = j.lesson;
                            courseDayCache[dayNum] = lesson;
                        }
                    }
                } catch (e) { /* giữ nguyên nội dung cũ */ }
            }
        }
    }
    const guide = await guideRequest;
    if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
    const selectedMeta=(courseData.days||[]).find(d=>Number(d.day)===Number(dayNum));
    const refMismatch=jaRefCacheDiff(slug,selectedMeta,lesson);
    if (!refMismatch && selectedMeta && jaRefRevision(slug,lesson) && !selectedMeta.reference_quiz_revision) selectedMeta.reference_quiz_revision=lesson.reference_quiz_revision;
    if ((refMismatch||jaRefRevision(slug,lesson)) && progressBadge) progressBadge.textContent=`Hoàn thành ${jaRefDone(slug,courseData.days,getCourseProgress()).size}/${courseData.days.length} ngày`;
    const alphabetOnly = lesson?.alphabet?.rows?.length && !lesson.vocab?.length
        && !lesson.sentence_patterns?.length && !lesson.common_sentences?.length
        && !(Array.isArray(lesson.grammar) ? lesson.grammar.length : lesson.grammar?.title);
    if (guide && !alphabetOnly) {
        currentLessonDay = Number(dayNum);
        updateDayPicker(dayNum, lesson);
        if (dayInput) dayInput.disabled = false;
        saveLastDay(slug, dayNum);
        const body = document.createElement("div");
        courseContent.replaceChildren(studyModeNav("dialogue", changeMode, false, dayNum, slug, lesson), body);
        GuidedLesson.mount(body, slug, guide, () => changeMode("original"), lesson);
        return;
    }
    if (!hasContent(lesson)) {
        const note = document.createElement("p");
        note.textContent = "Chưa tải được tài liệu của ngày này. Hãy thử lại khi có mạng.";
        courseContent.replaceChildren(studyModeNav(mode === "original" ? "dialogue" : mode, changeMode), note);
        return;
    }
    if (mode === "cando" && slug === "tiếng_nhật") {
        const bank = await jaCanDoBank();
        if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
        if (!bank) {
            mode = "full";
            if (courseStudyMode === "cando") courseStudyMode = "full";
        } else {
            currentLessonDay = Number(dayNum) || 1;
            jaCanDoStopRecording();
            courseContent.replaceChildren(studyModeNav("cando", changeMode, alphabetOnly, dayNum, slug, lesson));
            const host = document.createElement("div");
            courseContent.appendChild(host);
            jaCanDoRenderPanel(host, bank, Number(dayNum), lesson);
            window.scrollTo({ top: 0 });
            if (dayInput) dayInput.disabled = false;
            updateDayPicker(dayNum, lesson);
            return;
        }
    }
    currentLessonDay = Number(dayNum) || 1;
    if (alphabetOnly && ["today", "dialogue", "original"].includes(mode)) mode = "vocab";
    if (mode === "today") mode = !alphabetOnly && lesson.dialogue?.some(d => d.turns?.length) ? "dialogue" : "full";
    const s681Scoped=s681Guard(slug,lesson),s681Verified=s681Scoped&&await s681Valid(lesson);
    const jvsScoped=jvsIntent(slug,lesson),jvsManifest=jvsScoped?await jvsBind(slug,lesson):null;
    const showVocabulary = mode === "full" || mode === "vocab";
    const showGrammar = mode === "full" || mode === "grammar";
    const showDialogue = !alphabetOnly && (mode === "full" || mode === "dialogue" || mode === "original");
    if (_cfgMode() === "static") staticMediaMap = lesson.media_map || {};
    // Gói 9 (17/11): nạp manifest media CỦA NGÀY NÀY (vài KB) trước khi vẽ
    // ⇒ không phải tải manifest 103 MB. Nếu API lỗi ⇒ fallback tải file.
    let bundle;
    if (mode !== "grammar" && _cfgMode() !== "static") {
        try { await loadMediaIndex(dayNum); } catch (e) { /* bỏ qua */ }
    } else if (mode !== "grammar" && VOCAB_DATA_CFG.autoFetchMedia && Object.keys(staticMediaMap).length) {
        // Bản ONLINE: tải gói .zip của nhóm 30 ngày chứa ngày này (~11 MB)
        bundle = ensureMediaBundle(slug, _monthKeyOf(dayNum));
    }
    const prog = getCourseProgress();
    const alreadyDone = new Set(prog.completed_days || []).has(Number(dayNum));

    let html = `<div class="lesson-title">📚 Ngày ${lesson.day} — ${escapeHtml(lesson.title || "")}</div>`;
    const phase = (lesson.phase || "").trim();
    if (phase) {
        html += `<div style="margin:-4px 0 10px;"><span class="phase-badge">🏷️ ${escapeHtml(phase)}</span></div>`;
    }

    // ── Bảng chữ cái (Hiragana / Katakana / Hangul / Cyrillic…) ──
    const alpha = lesson.alphabet;
    if (showVocabulary && alpha && Array.isArray(alpha.rows) && alpha.rows.length) {
        html += `<div class="section-title">🔤 ${escapeHtml(alpha.title || "Bảng chữ cái")}</div>`;
        if (alpha.note) html += `<div class="alphabet-note">${escapeHtml(alpha.note)}</div>`;
        html += `<div class="alphabet-grid">`;
        alpha.rows.forEach(r => {
            const kana = String(r.kana || "").trim();
            html += `<div class="kana-cell${kana ? "" : " kana-empty"}">
                <div class="kana">${escapeHtml(kana)}</div>
                <div class="romaji">${escapeHtml(r.romaji || "")}</div>
            </div>`;
        });
        html += `</div>`;
    }

    // ── Từ vựng ──
    (showVocabulary ? lesson.vocab || [] : []).forEach((v, i) => {
        const ipa = v.ipa || v.pronunciation || "";
        const showIpa = ipa && ipa !== v.pronunciation;
        const sources = (Array.isArray(v.sources) ? v.sources : []).filter(Boolean);
        const hasEvidence = sources.length > 0 || v.etymology;
        const audioRef = (lesson.media && lesson.media.vocab_audio)
            ? (lesson.media.vocab_audio[v.word] || v.audio_ref) : v.audio_ref;
        html += `
        <div class="vocab-item">
            <div class="vocab-header">
                <div>
                    <div class="vocab-word">${i + 1}. ${escapeHtml(v.word)}</div>
                    ${v.reading && v.reading !== v.word && v.reading !== v.pronunciation ? `<div class="vocab-pronunciation">${escapeHtml(v.reading)}</div>` : ""}
                    ${slug==="tiếng_nhật" ? jaPronHtml(v,courseSlug===slug) : (
                       (v.pronunciation ? `<div class="vocab-pronunciation">/${escapeHtml(v.pronunciation)}/</div>` : "")
                       + (showIpa ? `<div class="vocab-ipa" title="Phiên âm quốc tế">🔊 ${escapeHtml(ipa)}</div>` : "")
                       + (v.ipa_ev && v.ipa_ev !== ipa ? `<div class="vocab-ipa" title="IPA chuẩn theo Wiktionary">📖 ${escapeHtml(v.ipa_ev)}</div>` : ""))}
                    ${v.pos ? `<span class="pos-badge">${escapeHtml(v.pos)}</span>` : ""}
                </div>
                ${v.part_of_speech ? `<span class="badge">${escapeHtml(v.part_of_speech)}</span>` : ""}
            </div>
            ${curatedLocalCard(slug,dayNum,v) ? '<span data-curated-local="' + i + '"></span>' : mediaImgHtml(v.image_ref, v.meaning_vi || v.word)}
            <div class="vocab-meaning">${escapeHtml(v.meaning_vi || "")}</div>
            ${v.contextual_citation && p02Card(slug,lesson,v) ? '<div data-p02-vocab="'+i+'"></div>' : ""}
            ${v.phonetic_note ? `<div class="phonetic-note">👄 ${escapeHtml(v.phonetic_note)}</div>` : ""}
            ${v.explanation ? `<div class="lesson-explanation">💡 ${formatText(v.explanation)}</div>` : ""}
            ${v.example_sentence ? `
            <div class="vocab-example expanded">
                <div class="vocab-example-content">
                    ${formatText(v.example_sentence)}
                    ${v.example_meaning_vi ? `<div class="vocab-example-meaning">${formatText(v.example_meaning_vi)}</div>` : ""}
                </div>
            </div>` : ""}
            ${jvsScoped ? jvsCue(jvsManifest?.vocab[i]?.[0],"Từ tiếng Nhật",jvsManifest) : s681Scoped ? s681WordCue(v,false,s681Verified) : audioRef ? `<div class="media-audio-row">${mediaAudioHtml(audioRef, v.word)}</div>` : ""}
            ${jvsScoped ? jvsCue(jvsManifest?.vocab[i]?.[1],"Nghĩa tiếng Việt",jvsManifest) : s681Scoped ? s681WordCue(v,true,s681Verified) : v.meaning_audio_ref ? `<div class="media-audio-row"><span class="media-audio-label">🔈 Nghĩa (tiếng Việt)</span>${mediaAudioHtml(v.meaning_audio_ref, v.meaning_vi)}</div>` : ""}
            ${hasEvidence ? `
            <div class="evidence-box">
                ${sources.map(s => {
                    const linkText = s.title || s.kind || "nguồn";
                    return `<div class="evidence-source">
                    ${s.url ? `<a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer">📚 ${escapeHtml(linkText)}</a>` : `<span>📚 ${escapeHtml(linkText)}</span>`}
                    ${s.license ? `<span class="evidence-license"> — ${escapeHtml(s.license)}</span>` : ""}
                    ${s.quote ? `<div class="evidence-quote">“${escapeHtml(String(s.quote).slice(0, 160))}”</div>` : ""}
                </div>`;
                }).join("")}
                ${v.etymology ? `<div class="evidence-etymology">🏛️ Từ nguyên: ${escapeHtml(String(v.etymology).slice(0, 200))}</div>` : ""}
            </div>` : ""}
        </div>`;
    });

    // ── Cách dùng câu ──
    const patterns = showGrammar ? lesson.sentence_patterns || [] : [];
    if (patterns.length) {
        html += `<div class="section-title">📝 Cách dùng câu / Mẫu câu</div>`;
        patterns.forEach((p, i) => {
            html += `<div class="pattern-item">
                <b>${i + 1}. ${escapeHtml(p.pattern || "")}</b> — ${escapeHtml(p.meaning_vi || "")}
                ${p.structure_note ? `<div class="pattern-note">${escapeHtml(p.structure_note)}</div>` : ""}
                ${p.example_sentence ? `<div class="pattern-example">💬 ${formatText(p.example_sentence)}${p.example_meaning_vi ? `<div class="vocab-example-meaning">${formatText(p.example_meaning_vi)}</div>` : ""}</div>` : ""}
            </div>`;
        });
    }

    // Phần lõi (tiêu đề + bảng chữ cái + từ vựng + mẫu câu) vẽ ngay;
    // các phần nặng hơn (câu thông dụng/ngữ pháp/hội thoại/quiz) vẽ sau 1 nhịp.
    const coreHtml = html;

    // ── Câu thông dụng ──
    const common = showGrammar ? lesson.common_sentences || [] : [];
    if (common.length) {
        html += `<div class="section-title">💬 Câu thông dụng giao tiếp</div>`;
        common.forEach((s, i) => {
            html += `<div class="common-item">
                <b>${i + 1}.</b> ${escapeHtml(s.sentence || "")} — ${escapeHtml(s.meaning_vi || "")}
                ${s.situation ? `<div class="common-situation">📌 ${escapeHtml(s.situation)}</div>` : ""}
            </div>`;
        });
    }

    // ── Ngữ pháp (list hoặc dict cũ) ──
    let grammarItems = showGrammar ? lesson.grammar || [] : [];
    if (!Array.isArray(grammarItems)) grammarItems = grammarItems.title ? [grammarItems] : [];
    if (grammarItems.length) {
        html += `<div class="section-title">📐 Ngữ pháp</div>`;
        grammarItems.forEach((g, gi) => {
            // FIX 2026-11-19: `common_mistakes` trong dữ liệu có thể là CHUỖI
            // (69.964 mục ở cả 8 khóa) chứ không phải mảng. Trước đây gọi
            // `.map()` lên chuỗi ⇒ TypeError ⇒ màn hình kẹt "Đang tải…".
            const mistakes = Array.isArray(g.common_mistakes)
                ? g.common_mistakes
                : (g.common_mistakes ? [g.common_mistakes] : []);
            html += `<div class="grammar-box">
                <h4>Bài ${gi + 1}: ${escapeHtml(g.title || "")}</h4>
                <div>${formatText(g.explanation || "")}</div>
                ${(Array.isArray(g.examples) ? g.examples : []).map(ex => `
                    <div style="margin-top:8px;">💬 ${formatText(ex.sentence || "")}
                        ${ex.meaning_vi ? `<div class="vocab-example-meaning">${formatText(ex.meaning_vi)}</div>` : ""}
                    </div>`).join("")}
                ${g.pronunciation_focus ? `<div class="phonetic-note">👄 ${escapeHtml(g.pronunciation_focus)}</div>` : ""}
                ${mistakes.map(m => {
                    if (typeof m === "string") {
                        return `<div class="mistake-box"><div class="mistake-note">⚠️ ${escapeHtml(m)}</div></div>`;
                    }
                    if (!m || typeof m !== "object") return "";
                    return `<div class="mistake-box">
                        <div class="mistake-wrong">❌ ${escapeHtml(m.wrong || "")}</div>
                        <div class="mistake-right">✅ ${escapeHtml(m.right || "")}</div>
                        ${m.why_vi ? `<div class="vocab-example-meaning">${escapeHtml(m.why_vi)}</div>` : ""}
                    </div>`;
                }).join("")}
            </div>`;
        });
    }

    // ── HộI THOẠI (roleplay) ──
    const dialogues = showDialogue ? lesson.dialogue || [] : [];
    if (dialogues.length) {
        html += `<div class="section-title">💬 Hội thoại gốc của giáo trình</div>${jvsScoped ? '<p class="jvs-status">'+escapeHtml(jvsSummary(jvsManifest,lesson))+'</p>' : ""}${s681Scoped ? `<p class="s681-dialogue-status">Hội thoại đọc · ${(lesson.dialogue || []).reduce((n,d)=>n+(d.turns||[]).filter(t=>t.audio_ref).length,0)}/${(lesson.dialogue || []).reduce((n,d)=>n+(d.turns||[]).length,0)} lượt có bản ghi Nhật · ${(lesson.dialogue || []).reduce((n,d)=>n+(d.turns||[]).filter(t=>t.vi_audio_ref).length,0)}/${(lesson.dialogue || []).reduce((n,d)=>n+(d.turns||[]).length,0)} lượt Việt. Các bản thu từ vựng nằm ở mục Từ vựng.</p>` : ""}`;
        dialogues.forEach((dlg, di) => {
            const dAudio = (lesson.media && lesson.media.dialogue_audio)
                ? (lesson.media.dialogue_audio[String(di)] || dlg.audio_ref) : dlg.audio_ref;
            html += `<div class="dialogue-box">
                <div class="dialogue-head">
                    <b>${escapeHtml(dlg.title || `Kịch bản ${di + 1}`)}</b>
                    ${dlg.level_tag ? `<span class="phase-badge">${escapeHtml(dlg.level_tag)}</span>` : ""}
                </div>
                ${dlg.situation ? `<div class="dialogue-situation">📌 ${escapeHtml(dlg.situation)}</div>` : ""}
                ${(!jvsScoped && !s681Scoped && dAudio) ? `<div class="media-audio-row">${mediaAudioHtml(dAudio, dlg.title || "")}</div>` : ""}
                ${(dlg.turns || []).map((t,ti) => `
                    <div class="dialogue-turn">
                        <span class="dialogue-speaker">${escapeHtml(t.speaker || "A")}</span>
                        <div class="dialogue-line">
                            <div class="dialogue-target">${formatText(t.line_target || "")}</div>
                            ${t.line_vi ? `<div class="vocab-example-meaning">${formatText(t.line_vi)}</div>` : ""}
                            ${jvsScoped ? '<div class="dialogue-audio-inline">'+jvsCue(jvsManifest?.dialogue[di]?.[ti]?.[0],"Lượt tiếng Nhật",jvsManifest)+jvsCue(jvsManifest?.dialogue[di]?.[ti]?.[1],"Lượt tiếng Việt",jvsManifest)+'</div>' : ((!s681Scoped || s681Verified) && (t.audio_ref || t.vi_audio_ref)) ? `<div class="dialogue-audio-inline">
                                ${t.audio_ref ? `<span class="dlg-audio-chip">🔊 Gốc ${mediaAudioHtml(t.audio_ref, "gốc")}</span>` : ""}
                                ${t.vi_audio_ref ? `<span class="dlg-audio-chip">🔊 Việt ${mediaAudioHtml(t.vi_audio_ref, "vi")}</span>` : ""}
                            </div>` : ""}
                            ${t.tone || t.emotion ? `<div class="dialogue-tone">🎭 ${escapeHtml([t.emotion, t.tone].filter(Boolean).join(" · "))}</div>` : ""}
                        </div>
                    </div>`).join("")}
                ${dlg.cultural_note ? `<div class="dialogue-culture">🌏 ${escapeHtml(dlg.cultural_note)}</div>` : ""}
            </div>`;
        });
    }

    // ── Trắc nghiệm ──
    if (mode === "vocab" && !lesson.vocab?.length && !alpha?.rows?.length) html += "<p>Ngày này chưa có mục từ vựng.</p>";
    if (mode === "grammar" && !patterns.length && !common.length && !grammarItems.length) html += "<p>Ngày này chưa có mục ngữ pháp.</p>";
    if ((mode === "dialogue" || mode === "original") && !dialogues.some(d => d.turns?.length)) html += "<p>Ngày này chưa có hội thoại. Bạn có thể chọn Tất cả để học nội dung của ngày.</p>";
    const quiz = mode === "full" ? flattenQuiz(lesson.quiz) : [];
    const attempted=jaReferenceFor(slug,dayNum,quiz,JSON.stringify([jaRefRevision(slug,selectedMeta),jaRefRevision(slug,lesson)]));
    if (quiz.length) {
        const catCounts = {};
        quiz.forEach(q => { const c = q._category || ""; catCounts[c] = (catCounts[c] || 0) + 1; });
        const summary = Object.entries(catCounts).map(([c, n]) => `${c} (${n})`).join(" · ");
        html += `<h3 style="margin-top:18px;">📝 Trắc nghiệm Ngày ${lesson.day} — ${summary}</h3>`;
        quiz.forEach((q, qi) => {
            const catBadge = q._category ? `<span class="quiz-cat-badge">${escapeHtml(q._category)}</span>` : "";
            html += `<div class="quiz-q" data-qi="${qi}">
                <b>${qi + 1}. ${catBadge} ${formatText(q.question)}</b>
                ${(attempted ? attempted.orders[qi] : (q.options || []).map((_,i)=>i)).map((oi, displayed) =>
                    `<button class="quiz-opt" data-oi="${oi}">${String.fromCharCode(65 + displayed)}. ${escapeHtml(q.options[oi])}</button>`
                ).join("")}
                <div class="quiz-exp"></div>
            </div>`;
        });
        html += `<button id="btn-submit-quiz" class="submit-btn">✅ Nộp bài</button>
                 <div id="quiz-result"></div>`;
        const vs=jaRefState(slug,lesson,prog);
        if(refMismatch){html+='<p class="ja-ref-version-warning">Mục lục và đề chưa khớp phiên bản. Bạn vẫn có thể luyện, nhưng điểm sẽ không được lưu. Hãy cập nhật bài và mục lục.</p>'}
        else if(vs){html+='<p class="ja-ref-version-status">'+escapeHtml(vs.label)+'</p>'}
        else if (alreadyDone && prog.quiz_scores && prog.quiz_scores[String(dayNum)] != null) {
            html += `<p style="text-align:center;color:var(--success);margin-top:8px;">
                        ✅ Bạn đã hoàn thành ngày này — điểm cao nhất: ${prog.quiz_scores[String(dayNum)].score}% (có thể làm lại)
                     </p>`;
        }
    }

    if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
    const restHtml = html.slice(coreHtml.length);
    courseContent.innerHTML = coreHtml
        + `<div id="course-rest" class="course-rest-loading">⏳ Đang tải phần còn lại…</div>`;
    courseContent.prepend(studyModeNav(mode === "original" ? "dialogue" : mode, changeMode, alphabetOnly, dayNum, slug, lesson));
    window.scrollTo({ top: 0 });
    if (dayInput) dayInput.disabled = false;
    updateDayPicker(dayNum, lesson);
    saveLastDay(slug, dayNum);

    const renderRest = () => {
        if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
        const rest = document.getElementById("course-rest");
        if (!rest) return;
        if (restHtml) rest.outerHTML = restHtml;
        else rest.remove();
        if ((showVocabulary && s681Scoped) || jvsScoped) void s681Hydrate(courseContent);
        if (showVocabulary && P02_UI[String(lesson.day)]) p02Hydrate(courseContent,slug,lesson);
        if (showVocabulary) void hydrateCuratedLocal(courseContent, slug, dayNum, lesson.vocab || []);
        if (quiz.length) bindQuiz(lesson, quiz, attempted,refMismatch);
        if (bundle) {
            const hydrate = assets => {
                if (token !== courseRenderToken || slug !== slugOf(currentLanguage)) return;
                if (!assets) {
                    let retry = courseContent.querySelector(".media-retry");
                    if (retry) return;
                    retry = document.createElement("button");
                    retry.className = "media-retry"; retry.textContent = "Chưa tải được ảnh và âm thanh · Thử lại";
                    retry.onclick = () => { retry.remove(); ensureMediaBundle(slug, _monthKeyOf(dayNum)).then(hydrate); };
                    courseContent.prepend(retry); return;
                }
                courseContent.querySelectorAll("[data-pending-image],[data-pending-audio]").forEach(node => {
                    const d = node.dataset;
                    const ref = d.pendingImage || d.pendingAudio;
                    if (mediaUrl(ref)) node.outerHTML = d.pendingImage ? mediaImgHtml(ref, d.label) : mediaAudioHtml(ref, d.label);
                });
            };
            bundle.then(hydrate);
        }
    };
    if (window.requestIdleCallback) {
        requestIdleCallback(renderRest, { timeout: 250 });
    } else {
        setTimeout(renderRest, 0);
    }
    // Tải trước 2 ngày kế bên sau khi trang đã rảnh.
    setTimeout(() => {
        const dayPosition = courseDayNumbers.indexOf(Number(dayNum));
        prefetchDay(courseDayNumbers[dayPosition - 1]);
        prefetchDay(courseDayNumbers[dayPosition + 1]);
    }, 1200);
}

function bindQuiz(lesson, quiz, attempted=null,refMismatch=false) {
    const answers = attempted ? attempted.answers : {};
    document.querySelectorAll(".quiz-q").forEach(qEl => {
        qEl.querySelectorAll(".quiz-opt").forEach(btnEl => {
            if (answers[qEl.dataset.qi] === Number(btnEl.dataset.oi)) btnEl.classList.add("selected");
            btnEl.addEventListener("click", () => {
                qEl.querySelectorAll(".quiz-opt").forEach(b => b.classList.remove("selected"));
                btnEl.classList.add("selected");
                answers[qEl.dataset.qi] = parseInt(btnEl.dataset.oi, 10);
            });
        });
    });

    const grade = (restore=false) => {
        const submit = document.getElementById("btn-submit-quiz");
        if (submit.disabled) return;
        if (Object.keys(answers).length !== quiz.length) {
            document.getElementById("quiz-result").textContent = "Hãy trả lời đủ " + quiz.length + " câu trước khi nộp.";
            return;
        }
        submit.disabled = true;
        let correct = 0;
        quiz.forEach((q, qi) => {
            const qEl = document.querySelector(`.quiz-q[data-qi="${qi}"]`);
            const chosen = answers[qi];
            qEl.querySelectorAll(".quiz-opt").forEach(b => {
                b.disabled = true;
                const oi = parseInt(b.dataset.oi, 10);
                if (oi === q.answer_index) b.classList.add("correct");
                else if (oi === chosen) b.classList.add("wrong");
            });
            const exp = qEl.querySelector(".quiz-exp");
            exp.style.display = "block";
            if (chosen === q.answer_index) correct++;
            exp.textContent = (chosen === q.answer_index ? "✅ Đúng! " : "❌ Sai. ")
                + "💡 " + (q.explanation || "");
            if(q.contextual_card_word){const c=(lesson.vocab||[]).map(v=>p02Card(slugOf(currentLanguage),lesson,v,q)).find(Boolean);if(c){const panel=document.createElement('div');panel.className='p02-quiz-after';exp.append(panel);void p02Panel(panel,c)}}
        });
        const score = Math.round(correct / quiz.length * 100);
        document.getElementById("quiz-result").innerHTML =
            `<div class="quiz-score-banner">🏆 Kết quả: ${correct}/${quiz.length} đúng — ${score}%</div>`;

        if (attempted) {
            attempted.submitted=true;
            const again=document.createElement('button');again.type='button';again.textContent='Làm lượt mới';again.className='submit-btn ja-reference-retry';
            again.onclick=()=>{if(jaReferenceAttempt===attempted){jaReferenceAttempt=null;void renderCourseDay(lesson.day,'full')}};
            document.getElementById('quiz-result').append(again);
        }
        if (score < 80) document.getElementById("quiz-result").append(" Cần luyện lại để đạt 80%.");
        if (restore) return; // repaint submitted feedback without saving progress twice
        // Lưu tiến độ vào localStorage (database phía người dùng)
        if(refMismatch){document.getElementById('quiz-result').append(' Không lưu điểm: đề và mục lục khác phiên bản.');return}
        const refRev=jaRefRevision(slugOf(currentLanguage),lesson);let prog;
        try{prog=slugOf(currentLanguage)==='tiếng_nhật'?jaRefStrictProgress():getCourseProgress()}
        catch(err){document.getElementById('quiz-result').append(' Không lưu điểm: lịch sử hiện có không đọc được.');return}
        if(refRev){
            try{jaRefSet(prog,lesson.day,refRev,score,new Date().toISOString())}
            catch(err){document.getElementById('quiz-result').append(' Không lưu được lịch sử đề mới: '+err.message);return}
        }else{
        prog.completed_days = prog.completed_days || [];
        if (score >= 80 && !prog.completed_days.includes(lesson.day)) prog.completed_days.push(lesson.day);
        prog.quiz_scores = prog.quiz_scores || {};
        const old = prog.quiz_scores[String(lesson.day)];
        if (!old || score > old.score) {
            prog.quiz_scores[String(lesson.day)] = { score: score, at: new Date().toISOString() };
        }
        }
        try{saveCourseProgress(prog)}catch(err){document.getElementById('quiz-result').append(' Không lưu được điểm trên thiết bị.');return}
        const totalDays = (courseData.days || []).length;
        progressBadge.textContent = `Hoàn thành ${jaRefDone(slugOf(currentLanguage),courseData.days,prog).size}/${totalDays} ngày`;
        const vs=jaRefState(slugOf(currentLanguage),lesson,prog);const note=document.querySelector('.ja-ref-version-status');
        if(vs&&note)note.textContent=vs.label;
        updateDayPicker(lesson.day, lesson);
    };
    document.getElementById('btn-submit-quiz').addEventListener('click',()=>grade());
    if(attempted?.submitted)grade(true);
}

// Init
init();

// ─── Writing Practice — Pixel Similarity Scoring ─────────────────────────────
const btnPracticeWrite = document.getElementById("btn-practice-write");
const writingModal    = document.getElementById("writing-modal");
const closeWritingBtn = document.getElementById("close-writing-modal");
const modeSelection   = document.getElementById("writing-mode-selection");
const practiceCont    = document.getElementById("canvas-practice-container");

const btnModeHanzi  = document.getElementById("btn-mode-hanzi");   // Có chấm điểm
const btnModeCanvas = document.getElementById("btn-mode-canvas");   // Bảng nháp

const refCanvas  = document.getElementById("ref-canvas");
const bgCanvas   = document.getElementById("bg-canvas");
const drawCanvas = document.getElementById("draw-canvas");

const refCtx  = refCanvas.getContext("2d", { willReadFrequently: true });
const bgCtx   = bgCanvas.getContext("2d");
const drawCtx = drawCanvas.getContext("2d", { willReadFrequently: true });

const PW = 280, PH = 280;  // practice canvas size

let practiceChars  = [];
let practiceIndex  = 0;
let practiceMode   = "scored";   // "scored" | "free"
let isPracticing   = false;
let pLastX = 0, pLastY = 0;

// ── Open modal ──────────────────────────────────────────────────────────────
if (btnPracticeWrite) {
    btnPracticeWrite.addEventListener("click", (e) => {
        e.stopPropagation();
        if (filteredVocabs.length === 0) return;
        writingModal.style.display = "flex";
        modeSelection.style.display = "flex";
        practiceCont.style.display  = "none";
    });
}

closeWritingBtn.addEventListener("click", () => {
    writingModal.style.display = "none";
});

// ── Start practice ──────────────────────────────────────────────────────────
btnModeHanzi.addEventListener("click",  () => startPractice("scored"));
btnModeCanvas.addEventListener("click", () => startPractice("free"));

function startPractice(mode) {
    practiceMode  = mode;
    const word    = fcWord.textContent;
    practiceChars = word.replace(/\s+/g, "").split("").filter(c => c.trim() !== "");
    practiceIndex = 0;
    if (practiceChars.length === 0) return;

    modeSelection.style.display  = "none";
    practiceCont.style.display   = "block";

    document.getElementById("btn-score-check").style.display =
        mode === "scored" ? "inline-block" : "none";

    document.getElementById("practice-hint").textContent =
        mode === "scored"
            ? "Vẽ đè lên chữ mờ → nhấn ⭐ Chấm điểm khi xong."
            : "Bảng nháp tự do — vẽ theo chữ mờ phía dưới.";

    document.getElementById("score-display").style.display = "none";
    renderPracticeChar();
}

// ── Render a character ──────────────────────────────────────────────────────
function renderPracticeChar() {
    const char = practiceChars[practiceIndex];
    document.getElementById("char-indicator").textContent =
        `${practiceIndex + 1} / ${practiceChars.length}`;
    document.getElementById("score-display").style.display = "none";

    // 1. Draw crisp black char on offscreen ref-canvas (with shadow for tolerance)
    refCtx.clearRect(0, 0, PW, PH);
    refCtx.fillStyle = "white";
    refCtx.fillRect(0, 0, PW, PH);
    refCtx.save();
    refCtx.fillStyle   = "black";
    refCtx.shadowColor = "black";
    refCtx.shadowBlur  = 6;          // Creates wider "hit zone" for scoring
    const fontSize = Math.floor(PW * 0.72);
    refCtx.font          = `normal ${fontSize}px "Noto Sans", "MS Gothic", "Meiryo", "Arial Unicode MS", sans-serif`;
    refCtx.textAlign     = "center";
    refCtx.textBaseline  = "middle";
    refCtx.fillText(char, PW / 2, PH / 2);
    refCtx.restore();

    // 2. Draw faint char on bg-canvas (user sees this as a guide)
    bgCtx.clearRect(0, 0, PW, PH);
    bgCtx.fillStyle = "white";
    bgCtx.fillRect(0, 0, PW, PH);
    bgCtx.globalAlpha = 0.10;
    bgCtx.drawImage(refCanvas, 0, 0);
    bgCtx.globalAlpha = 1.0;

    // 3. Clear draw-canvas
    drawCtx.clearRect(0, 0, PW, PH);
}

// ── Score calculation (F1 = 2·precision·recall / (precision+recall)) ────────
function calcScore() {
    const refData  = refCtx.getImageData(0, 0, PW, PH).data;
    const drawData = drawCtx.getImageData(0, 0, PW, PH).data;

    let refPx = 0, userPx = 0, overlap = 0;

    for (let i = 0; i < PW * PH; i++) {
        const idx = i * 4;
        // Reference: pixel is "dark" (char stroke)
        const isRef  = (refData[idx] + refData[idx+1] + refData[idx+2]) < 450;
        // User: any drawn pixel (non-transparent)
        const isUser = drawData[idx + 3] > 30;

        if (isRef)           refPx++;
        if (isUser)          userPx++;
        if (isRef && isUser) overlap++;
    }

    if (refPx === 0 || userPx === 0) return 0;

    const recall    = overlap / refPx;
    const precision = overlap / userPx;
    if (recall + precision === 0) return 0;

    return Math.round((2 * recall * precision) / (recall + precision) * 100);
}

document.getElementById("btn-score-check").addEventListener("click", () => {
    const score = calcScore();
    const scoreDisplay = document.getElementById("score-display");
    document.getElementById("score-value").textContent = score + "%";

    let msg   = "", color = "";
    if      (score >= 85) { msg = "🌟 Xuất sắc! Chữ rất chuẩn!";          color = "#03dac6"; }
    else if (score >= 70) { msg = "✅ Tốt! Cần luyện thêm một chút.";       color = "#bb86fc"; }
    else if (score >= 50) { msg = "👍 Khá ổn! Hãy thử lại lần nữa.";       color = "#ffb300"; }
    else                  { msg = "💪 Cần luyện tập thêm! Thử lại nhé.";    color = "#cf6679"; }

    document.getElementById("score-msg").textContent = msg;
    document.querySelector(".score-ring").style.borderColor = color;
    document.getElementById("score-value").style.color      = color;
    scoreDisplay.style.display = "block";
});

// ── Navigation ───────────────────────────────────────────────────────────────
document.getElementById("btn-char-prev").addEventListener("click", () => {
    if (practiceIndex > 0) { practiceIndex--; renderPracticeChar(); }
});
document.getElementById("btn-char-next").addEventListener("click", () => {
    if (practiceIndex < practiceChars.length - 1) { practiceIndex++; renderPracticeChar(); }
});
document.getElementById("btn-clear-draw").addEventListener("click", () => {
    drawCtx.clearRect(0, 0, PW, PH);
    document.getElementById("score-display").style.display = "none";
});

// ── Drawing input ────────────────────────────────────────────────────────────
function getPracticePos(e) {
    const rect   = drawCanvas.getBoundingClientRect();
    const scaleX = PW / rect.width;
    const scaleY = PH / rect.height;
    const src    = e.touches ? e.touches[0] : e;
    return {
        x: (src.clientX - rect.left) * scaleX,
        y: (src.clientY - rect.top)  * scaleY
    };
}

function practiceStroke(x, y) {
    drawCtx.beginPath();
    drawCtx.moveTo(pLastX, pLastY);
    drawCtx.lineTo(x, y);
    drawCtx.strokeStyle = "#1a1a2e";
    drawCtx.lineWidth   = 20;
    drawCtx.lineCap     = "round";
    drawCtx.lineJoin    = "round";
    drawCtx.stroke();
    pLastX = x; pLastY = y;
}

drawCanvas.addEventListener("mousedown", (e) => {
    isPracticing = true;
    const p = getPracticePos(e); pLastX = p.x; pLastY = p.y;
});
drawCanvas.addEventListener("mousemove", (e) => {
    if (!isPracticing) return;
    const p = getPracticePos(e); practiceStroke(p.x, p.y);
});
drawCanvas.addEventListener("mouseup",  () => { isPracticing = false; });
drawCanvas.addEventListener("mouseout", () => { isPracticing = false; });

drawCanvas.addEventListener("touchstart", (e) => {
    e.preventDefault(); isPracticing = true;
    const p = getPracticePos(e); pLastX = p.x; pLastY = p.y;
}, { passive: false });
drawCanvas.addEventListener("touchmove", (e) => {
    e.preventDefault(); if (!isPracticing) return;
    const p = getPracticePos(e); practiceStroke(p.x, p.y);
}, { passive: false });
drawCanvas.addEventListener("touchend", () => { isPracticing = false; });

// ════════════════════════════════════════════════════════════════════════════
// ÔN TẬP SM-2 (Gói 3 — 2026-11-12)
// Trước đây web KHÔNG có bất kỳ API ghi tiến độ học nào ⇒ "học từ online"
// không đóng được vòng lặp (tiến độ chỉ nằm trong localStorage của trình
// duyệt, app desktop không thấy). Nay dùng chung engine SM-2 sẵn có
// (ai/srs.py + database/review_store.py) qua API, và GHI CHUNG file
// data/reviews/<slug>.json với app desktop.
// ════════════════════════════════════════════════════════════════════════════
const srsState = { items: [], idx: 0, revealed: false, stats: null };

// ════════════════════════════════════════════════════════════════════════════
// SRS CỤC BỘ cho bản ONLINE (Gói 10): tiến độ nằm trong localStorage.
// Thuật toán SM-2 rút gọn: again 10 phút · hard ×1.2 · good ×2.5 · easy ×3.2
// ════════════════════════════════════════════════════════════════════════════
function _srsKey(slug) { return "vocab_srs_v1_" + slug; }

function _srsLoad(slug) {
    try {
        const raw = localStorage.getItem(_srsKey(slug));
        const d = raw ? JSON.parse(raw) : null;
        if (d && typeof d === "object") {
            d.cards = d.cards || {};
            d.days = d.days || {};
            return d;
        }
    } catch (e) { }
    return { cards: {}, days: {} };
}

function _srsSave(slug, data) {
    try { localStorage.setItem(_srsKey(slug), JSON.stringify(data)); } catch (e) { }
}

function _todayKey() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

function _dayOfVocab(v) {
    const m = /(\d+)/.exec(String(v.date_tag || ""));
    return m ? Number(m[1]) : 0;
}

function _srsItemFromVocab(v) {
    return {
        word: v.word || "",
        pronunciation: v.reading || "",
        meaning_vi: v.meaning || "",
        example_sentence: v.example || "",
        example_meaning_vi: "",
        image_ref: v.image_ref || "",
        audio_ref: v.audio_ref || "",
        meaning_audio_ref: "",
        day: _dayOfVocab(v),
    };
}

/** Hàng đợi ôn tập cục bộ: thẻ đến hạn trước, sau đó thẻ mới. */
function dueQuizCards(slug) {
    return Object.entries(_srsLoad(slug).cards).filter(([id,c]) => id.startsWith("quiz:") && c.prompt && c.due <= Date.now())
        .map(([word,c]) => ({word, prompt:c.prompt, meaning_vi:c.meaning_vi, day:c.day, clip:c.clip, localQuiz:true}));
}

function localSrsQueue(slug, limit = 20) {
    const data = _srsLoad(slug);
    const now = Date.now();
    const due = [];
    const fresh = [];
    for (const v of (vocabularies || [])) {
        if (!v || !v.word) continue;
        const c = data.cards[v.word];
        if (!c) { fresh.push(v); continue; }
        if ((c.due || 0) <= now) due.push(v);
    }
    due.sort((a, b) => (data.cards[a.word].due || 0) - (data.cards[b.word].due || 0));
    const items = dueQuizCards(slug).concat(due.concat(fresh).slice(0, limit).map(_srsItemFromVocab)).slice(0, limit);
    return { items, stats: localSrsStats(slug) };
}

function localSrsStats(slug) {
    const data = _srsLoad(slug);
    const now = Date.now();
    const cards = Object.values(data.cards || {});
    const due = cards.filter(c => (c.due || 0) <= now).length;
    const mastered = cards.filter(c => (c.interval || 0) >= 21).length;
    // streak: số ngày liên tiếp có ôn (tính từ hôm nay/lùi về)
    let streak = 0;
    const d = new Date();
    for (;;) {
        const k = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
        if (data.days[k]) { streak += 1; d.setDate(d.getDate() - 1); }
        else break;
    }
    return { total: cards.length, mastered, due, streak };
}

/** Chấm điểm 1 thẻ (localStorage) → { next_review_in_days }. */
function localSrsGrade(slug, word, grade) {
    const data = _srsLoad(slug);
    const now = Date.now();
    const c = data.cards[word] || { ef: 2.5, interval: 0, reps: 0, lapses: 0, due: now };
    const g = String(grade || "good");
    if (g === "again") {
        c.ef = Math.max(1.3, (c.ef || 2.5) - 0.2);
        c.interval = 10 / (24 * 60);      // 10 phút
        c.lapses = (c.lapses || 0) + 1;
    } else if (g === "hard") {
        c.interval = Math.max(1, (c.interval || 0) * 1.2);
    } else if (g === "easy") {
        c.interval = Math.max(3, (c.interval || 0) * 3.2);
    } else {
        c.interval = (c.interval || 0) < 1 ? 1 : c.interval * 2.5;
    }
    c.reps = (c.reps || 0) + 1;
    c.due = now + c.interval * 24 * 60 * 60 * 1000;
    c.last = now;
    data.cards[word] = c;
    const tk = _todayKey();
    data.days[tk] = (data.days[tk] || 0) + 1;
    _srsSave(slug, data);
    return { next_review_in_days: c.interval };
}

/** Nạp media_map + gói media của 1 ngày (dùng cho thẻ ôn tập ở bản online). */
async function _staticPreloadSrsMedia(it) {
    if (_cfgMode() !== "static" || !it || !it.day) return false;
    const slug = slugOf(currentLanguage);
    const day = Number(it.day);
    if (!slug || !day) return false;
    if (!courseDayCache[day]) {
        try {
            const base = `${VOCAB_DATA_CFG.dataBase}/${encodeURIComponent(slug)}`;
            const r = await fetch(`${base}/day/${String(day).padStart(4, "0")}.json?v=${COURSE_DATA_VERSION}`, { cache: "no-store" });
            if (r.ok) courseDayCache[day] = await r.json();
        } catch (e) { }
    }
    const j = courseDayCache[day];
    if (j && j.media_map) Object.assign(staticMediaMap, j.media_map);
    try { await ensureMediaBundle(slug, _monthKeyOf(day)); } catch (e) { }
    return true;
}

async function loadSrsQueue() {
    const slug = slugOf(currentLanguage);
    const card = document.getElementById("srs-card");
    const actions = document.getElementById("srs-actions");
    const fb = document.getElementById("srs-feedback");
    if (!slug) {
        card.innerHTML = '<p class="srs-hint">Chọn khóa học trước khi ôn tập.</p>';
        actions.hidden = true;
        return;
    }
    card.innerHTML = '<p class="srs-hint">⏳ Đang tải hàng đợi ôn tập…</p>';
    // BẢN ONLINE: hàng đợi + tiến độ nằm trong localStorage (không cần server)
    if (_cfgMode() === "static") {
        try {
            const q = localSrsQueue(slug, 20);
            srsState.items = q.items;
            srsState._pronSlug = slug;
            srsState.stats = q.stats;
            srsState.idx = 0;
            srsState.revealed = false;
            renderSrsStats();
            renderSrsCard();
            if (q.items[0]) {
                _staticPreloadSrsMedia(q.items[0]).then((ok) => { if (ok) renderSrsCard(); });
            }
        } catch (e) {
            card.innerHTML = '<p class="srs-hint">⚠ Không đọc được tiến độ ôn tập trên máy.</p>';
        }
        return;
    }
    try {
        const r = await fetch(`api/vocab/srs/queue?lang=${encodeURIComponent(slug)}&limit=20`);
        if (!r.ok) throw new Error("HTTP " + r.status);
        const j = await r.json();
        srsState.items = dueQuizCards(slug).concat(j.items || []).slice(0, 20);
        srsState._pronSlug = slug;
        srsState.stats = j.stats || null;
        srsState.idx = 0;
        srsState.revealed = false;
        renderSrsStats();
        renderSrsCard();
    } catch (e) {
        card.innerHTML = '<p class="srs-hint">⚠ Không tải được hàng đợi ôn tập. '
            + 'Cần khóa học AI có sẵn trên máy (mở app VocabApp → sinh khóa học).</p>';
        actions.hidden = true;
        if (fb) fb.textContent = "";
    }
}

function renderSrsStats() {
    const box = document.getElementById("srs-stats");
    if (!box) return;
    const s = srsState.stats || {};
    const total = s.total ?? 0;
    const mastered = s.mastered ?? 0;
    const due = s.due ?? s.due_today ?? 0;
    const streak = s.streak ?? 0;
    box.innerHTML = `
        <span class="srs-stat"><b>${escapeHtml(String(due))}</b> đến hạn</span>
        <span class="srs-stat"><b>${escapeHtml(String(mastered))}</b>/${escapeHtml(String(total))} đã thuộc</span>
        <span class="srs-stat">🔥 ${escapeHtml(String(streak))} ngày liền</span>`;
}

function renderSrsCard() {
    const card = document.getElementById("srs-card");
    const actions = document.getElementById("srs-actions");
    const fb = document.getElementById("srs-feedback");
    if (!card) return;
    const it = srsState.items[srsState.idx];
    if (!it) {
        card.innerHTML = '<p class="srs-hint">🎉 Hết hàng đợi! Hôm nay đã ôn xong.</p>';
        if (actions) actions.hidden = true;
        if (fb) fb.textContent = "";
        return;
    }
    if (actions) actions.hidden = false;
    const audio = /^media\/[a-f0-9]{16}\.mp3$/.test(it.clip || "")
        ? '<audio controls src="lessons/' + it.clip + '"></audio>' : mediaAudioHtml(it.audio_ref);
    if (!srsState.revealed) {
        card.innerHTML = `
            <div class="srs-word">${escapeHtml(it.prompt || it.word)}</div>
            <div class="srs-pron">${slugOf(currentLanguage)==="tiếng_nhật" ? escapeHtml(jaPronText({pronunciation:it.pronunciation},srsState._pronSlug==="tiếng_nhật"&&!it.prompt)) : (it.pronunciation ? "/" + escapeHtml(it.pronunciation) + "/" : "")}</div>
            ${audio}
            <button class="srs-reveal" id="srs-reveal">👀 Xem nghĩa</button>`;
        const rv = document.getElementById("srs-reveal");
        if (rv) rv.addEventListener("click", () => {
            srsState.revealed = true;
            renderSrsCard();
        });
        // KHÔNG xoá feedback ở đây (Gói 3 fix): sau khi chấm điểm, thông báo
        // "ôn lại sau N ngày" phải còn lại cho tới lần chấm kế tiếp.
    } else {
        const meanAudio = it.meaning_audio_ref ? mediaAudioHtml(it.meaning_audio_ref) : "";
        card.innerHTML = `
            <div class="srs-word">${escapeHtml(it.prompt || it.word)}</div>
            <div class="srs-pron">${slugOf(currentLanguage)==="tiếng_nhật" ? escapeHtml(jaPronText({pronunciation:it.pronunciation},srsState._pronSlug==="tiếng_nhật"&&!it.prompt)) : (it.pronunciation ? "/" + escapeHtml(it.pronunciation) + "/" : "")}</div>
            <div class="srs-meaning">${escapeHtml(it.meaning_vi || "")}</div>
            ${it.example_sentence ? `<div class="srs-example">${formatText(it.example_sentence)}
                <div class="muted">${escapeHtml(it.example_meaning_vi || "")}</div></div>` : ""}
            ${mediaImgHtml(it.image_ref, it.word)}
            ${audio}${meanAudio}
            <div class="srs-day">📚 Ngày ${escapeHtml(String(it.day ?? ""))}</div>`;
    }
}

async function srsGrade(grade) {
    const it = srsState.items[srsState.idx];
    const fb = document.getElementById("srs-feedback");
    if (!it) return;
    // BẢN ONLINE: lưu vào localStorage, không gọi server.
    if (_cfgMode() === "static" || it.localQuiz) {
        try {
            const info = localSrsGrade(slugOf(currentLanguage), it.word, grade);
            const d = info.next_review_in_days;
            const when = (d == null) ? "?" :
                (d < 1 ? Math.round(d * 24 * 60) + " phút" : Math.round(d) + " ngày");
            if (fb) fb.textContent = `✅ Đã lưu — ôn lại sau ${when}.`;
        } catch (e) {
            if (fb) fb.textContent = "⚠ Không lưu được kết quả ôn tập.";
        }
        srsState.idx += 1;
        srsState.revealed = false;
        srsState.stats = localSrsStats(slugOf(currentLanguage));
        renderSrsStats();
        renderSrsCard();
        const nx = srsState.items[srsState.idx];
        if (nx) _staticPreloadSrsMedia(nx).then((ok) => { if (ok) renderSrsCard(); });
        return;
    }
    try {
        const r = await fetch("api/vocab/srs/review", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                lang: slugOf(currentLanguage),
                word: it.word,
                grade: grade,
                correct: grade !== "again",
            }),
        });
        const j = await r.json().catch(() => ({}));
        if (j && j.ok && j.info) {
            const d = j.info.next_review_in_days;
            const when = (d == null) ? "?" :
                (d < 1 ? Math.round(d * 24 * 60) + " phút" : Math.round(d) + " ngày");
            if (fb) fb.textContent = `✅ Đã lưu — ôn lại sau ${when}.`;
        } else {
            if (fb) fb.textContent = "⚠ Không lưu được kết quả ôn tập.";
        }
    } catch (e) {
        if (fb) fb.textContent = "⚠ Lỗi mạng khi lưu kết quả ôn tập.";
    }
    srsState.idx += 1;
    srsState.revealed = false;
    try {
        const r2 = await fetch(`api/vocab/srs/stats?lang=${encodeURIComponent(slugOf(currentLanguage))}`);
        const j2 = await r2.json();
        if (j2 && j2.stats) srsState.stats = j2.stats;
    } catch (e) { /* giữ stats cũ */ }
    renderSrsStats();
    renderSrsCard();
}

document.querySelectorAll(".srs-btn").forEach(b => {
    b.addEventListener("click", () => srsGrade(b.dataset.grade));
});

// Phím tắt 1-4 để chấm điểm nhanh (chỉ khi đang ở tab Ôn tập)
document.addEventListener("keydown", (e) => {
    if (!viewReview || !viewReview.classList.contains("active")) return;
    if (e.target && ["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName)) return;
    const map = { "1": "again", "2": "hard", "3": "good", "4": "easy" };
    const g = map[e.key];
    if (!g) return;
    if (!srsState.revealed && e.key !== "1") return;   // lộ nghĩa trước
    srsGrade(g);
});
