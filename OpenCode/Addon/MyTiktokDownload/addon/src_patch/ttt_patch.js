/* ===== MYFAVETTT STANDALONE MULTI-STRATEGY RESCUE + AUTO PYTHON FALLBACK ===== */
(function(){
if(window.__tttPatched) return;
window.__tttPatched = true;

window.__tttStop = false;
window.__tttIsDownloading = false;
window.__tttCurrent = null;
window.__tttLastKey = "";
window.__tttLog = [];
window.__tttFetchLog = [];
window.__tttWaiters = [];
window.__tttStats = { addonDirect: 0, addonRescued: 0, pythonRescued: 0, finalFailed: 0 };
window.__tttPythonAvailable = null; // null = unknown, true = ready, false = standalone-only

// Settings persisted in localStorage
window.__tttAutoSkip = localStorage.getItem('ttt_auto_skip') !== 'false';
window.__tttUseStandaloneRescue = localStorage.getItem('ttt_standalone_rescue') !== 'false'; // Mặc định BẬT (100% độc lập trong Addon)
window.__tttUsePythonFallback = localStorage.getItem('ttt_python_fallback') !== 'false';     // Mặc định BẬT (Tự động bỏ qua êm nếu máy không cài Python)

function __tttGetInternal(){
  return window.__tttInternal || {};
}

function __tttGetState(){
  var intl = __tttGetInternal();
  return (intl.T && intl.T.e) || (typeof T !== 'undefined' && T && T.e) || (typeof O !== 'undefined' && O && O.e) || null;
}

function __tttGetRootDir(){
  var intl = __tttGetInternal();
  return (intl.T && intl.T.a) || (typeof T !== 'undefined' && T && T.a) || (typeof O !== 'undefined' && O && O.a) || window.__tttManualRootDir || null;
}

function __tttLoadQueue(){
  try {
    var raw = localStorage.getItem('ttt_failed_queue');
    var parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch(e) {
    return [];
  }
}
window.__tttFailedQueue = __tttLoadQueue();

// ==================== CẦU NỐI IPC TỚI CONTENT SCRIPT / SERVICE WORKER ====================
var __tttReqSeq = 0;
var __tttPendingReqs = new Map();

window.addEventListener('message', function(evt){
  if(!evt || !evt.data || evt.data.type !== 'myfaveTTT:sw_response') return;
  var reqId = evt.data.reqId;
  var entry = __tttPendingReqs.get(reqId);
  if(entry){
    __tttPendingReqs.delete(reqId);
    clearTimeout(entry.timer);
    entry.resolve(evt.data.result);
  }
});

function __tttCallSW(action, payload, timeoutMs){
  return new Promise(function(resolve){
    var reqId = 'req_' + Date.now() + '_' + (++__tttReqSeq);
    var ms = timeoutMs || 30000;
    var timer = setTimeout(function(){
      __tttPendingReqs.delete(reqId);
      resolve({ success: false, error: 'sw_timeout_' + ms + 'ms' });
    }, ms);
    __tttPendingReqs.set(reqId, { resolve: resolve, timer: timer });
    window.postMessage({
      type: 'myfaveTTT:sw_request',
      reqId: reqId,
      action: action,
      payload: payload || {}
    }, '*');
  });
}
window.__tttCallSW = __tttCallSW;

// ==================== 4-LAYER UNSTOPPABLE BACKGROUND KEEP-ALIVE & UNTHROTTLED SW SLEEP ====================
window.__tttKeepAliveActive = false;
window.__tttKeepAliveLayers = { swPort: false, webLock: false, webrtcLoopback: false };
window.__tttActiveSleepCancels = new Set();
var __tttWebLockRelease = null;
var __tttRtcState = null;

function __tttWakeInterruptibleSleeps(){
  var fns = Array.from(window.__tttActiveSleepCancels);
  window.__tttActiveSleepCancels.clear();
  for(var i = 0; i < fns.length; i++){
    try { fns[i](); } catch(_){}
  }
}
window.__tttWakeInterruptibleSleeps = __tttWakeInterruptibleSleeps;

// Bộ ngủ chính xác qua Service Worker (miễn nhiễm 100% Intensive Background Tab Throttling 60s của Chrome/Edge)
window.__tttUnthrottledSleep = async function(ms, shouldAbortFn){
  var totalMs = Math.max(0, Number(ms) || 0);
  if(totalMs <= 0) return ms;
  var deadline = Date.now() + totalMs;
  var interruptible = (typeof shouldAbortFn === 'function');

  while(Date.now() < deadline){
    if(interruptible && shouldAbortFn()) break;
    var rem = deadline - Date.now();
    if(rem <= 0) break;
    var slice = Math.min(10000, rem);
    var sleepId = 'slp_' + Date.now() + '_' + (++__tttReqSeq);

    var swRes = await new Promise(function(resolve){
      var settled = false;
      var cancelFn = null;
      function done(val){
        if(settled) return;
        settled = true;
        if(cancelFn) window.__tttActiveSleepCancels.delete(cancelFn);
        resolve(val);
      }
      if(interruptible){
        cancelFn = function(){
          __tttCallSW('SW_SLEEP_CANCEL', { sleepId: sleepId }, 2000).catch(function(){});
          done({ success: true, ok: true, cancelled: true });
        };
        window.__tttActiveSleepCancels.add(cancelFn);
      }
      __tttCallSW('SW_SLEEP', { sleepId: sleepId, ms: slice }, slice + 5000).then(done);
    });

    if(interruptible && shouldAbortFn()) break;
    if(!swRes || swRes.success === false){
      var fallbackRem = Math.min(slice, Math.max(0, deadline - Date.now()));
      if(fallbackRem > 0){
        await new Promise(function(r){ setTimeout(r, fallbackRem); });
      }
    }
  }
  return ms;
};

async function __tttStartWebRtcLoopback(){
  if(__tttRtcState || typeof RTCPeerConnection === 'undefined') return;
  var state = { pc1: null, pc2: null, dc: null, active: true };
  __tttRtcState = state;
  try {
    var pc1 = new RTCPeerConnection({ iceServers: [] });
    var pc2 = new RTCPeerConnection({ iceServers: [] });
    state.pc1 = pc1;
    state.pc2 = pc2;
    pc1.onicecandidate = function(e){
      if(e && e.candidate && state.active) pc2.addIceCandidate(e.candidate).catch(function(){});
    };
    pc2.onicecandidate = function(e){
      if(e && e.candidate && state.active) pc1.addIceCandidate(e.candidate).catch(function(){});
    };
    var dc = pc1.createDataChannel('ttt_keepalive');
    state.dc = dc;
    window.__tttKeepAliveLayers.webrtcLoopback = true;
    pc2.ondatachannel = function(ev){
      if(ev && ev.channel) ev.channel.onmessage = function(){};
    };
    var offer = await pc1.createOffer();
    if(!state.active) return;
    await pc1.setLocalDescription(offer);
    await pc2.setRemoteDescription(offer);
    var answer = await pc2.createAnswer();
    if(!state.active) return;
    await pc2.setLocalDescription(answer);
    await pc1.setRemoteDescription(answer);
    (async function pingLoop(){
      while(state.active && __tttRtcState === state){
        await window.__tttUnthrottledSleep(10000, function(){ return !state.active; });
        if(!state.active) break;
        try {
          if(dc.readyState === 'open') dc.send('ping');
        } catch(_){}
      }
    })();
  } catch(_){
    __tttStopWebRtcLoopback();
  }
}

function __tttStopWebRtcLoopback(){
  var st = __tttRtcState;
  __tttRtcState = null;
  window.__tttKeepAliveLayers.webrtcLoopback = false;
  if(!st) return;
  st.active = false;
  try { if(st.dc) st.dc.close(); } catch(_){}
  try { if(st.pc1) st.pc1.close(); } catch(_){}
  try { if(st.pc2) st.pc2.close(); } catch(_){}
}

window.__tttSyncKeepAlive = function(){
  var clRunning = !!(window.__tttCleanupState && window.__tttCleanupState.running);
  var dlRunning = !!(window.__tttIsDownloading && !window.__tttStop);
  var retryRunning = !!window.__tttRetryRunning;
  var wantActive = clRunning || dlRunning || retryRunning;

  if(wantActive && !window.__tttKeepAliveActive){
    window.__tttKeepAliveActive = true;
    window.__tttKeepAliveLayers.swPort = true;
    window.postMessage({ type: 'myfaveTTT:keepalive_set', active: true }, '*');
    if(navigator.locks && typeof navigator.locks.request === 'function' && !__tttWebLockRelease){
      try {
        var holdPromise = new Promise(function(resolve){ __tttWebLockRelease = resolve; });
        window.__tttKeepAliveLayers.webLock = true;
        navigator.locks.request('myfaveTTT_active_job_' + window.__tttSessionToken, function(){
          return holdPromise;
        }).catch(function(){});
      } catch(_){}
    }
    __tttStartWebRtcLoopback();
  } else if(!wantActive && window.__tttKeepAliveActive){
    window.__tttKeepAliveActive = false;
    window.__tttKeepAliveLayers.swPort = false;
    window.postMessage({ type: 'myfaveTTT:keepalive_set', active: false }, '*');
    if(__tttWebLockRelease){
      var rel = __tttWebLockRelease;
      __tttWebLockRelease = null;
      window.__tttKeepAliveLayers.webLock = false;
      try { rel(); } catch(_){}
    }
    __tttStopWebRtcLoopback();
    __tttWakeInterruptibleSleeps();
  }
};

// Stream binary (MP4 / Cover) qua Port chunked từ Service Worker (vượt CORS + không bị giới hạn 10MB IPC)
function __tttFetchBinaryViaSW(url, referer, timeoutMs){
  if(!url) return Promise.resolve(null);
  return new Promise(function(resolve){
    var streamId = 'str_' + Date.now() + '_' + (++__tttReqSeq);
    var chunks = [];
    var totalLen = 0;
    var done = false;
    var ms = timeoutMs || 75000;

    function finish(buf){
      if(done) return;
      done = true;
      clearTimeout(timer);
      window.removeEventListener('message', onChunk);
      resolve(buf);
    }

    var timer = setTimeout(function(){
      finish(null);
    }, ms);

    function onChunk(evt){
      if(!evt || !evt.data || evt.data.streamId !== streamId) return;
      var d = evt.data;
      if(d.type === 'myfaveTTT:stream_chunk'){
        try {
          var bin = atob(d.b64 || '');
          var arr = new Uint8Array(bin.length);
          for(var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
          chunks.push(arr);
          totalLen += arr.byteLength;
        } catch(e){
          finish(null);
        }
      } else if(d.type === 'myfaveTTT:stream_end'){
        if(!d.success || totalLen === 0){
          finish(null);
          return;
        }
        var merged = new Uint8Array(totalLen);
        var offset = 0;
        for(var j = 0; j < chunks.length; j++){
          merged.set(chunks[j], offset);
          offset += chunks[j].byteLength;
        }
        chunks = [];
        finish(merged.buffer);
      }
    }

    window.addEventListener('message', onChunk);
    window.postMessage({
      type: 'myfaveTTT:stream_start',
      streamId: streamId,
      url: url,
      referer: referer || 'https://www.tiktok.com/'
    }, '*');
  });
}
window.__tttFetchBinaryViaSW = __tttFetchBinaryViaSW;

// Kiểm tra MP4 hợp lệ bằng cây box ISO BMFF (moov -> trak -> mdia -> hdlr === 'vide'), chặn tuyệt đối file chỉ có nhạc nền!
function __tttIsValidMp4Buffer(buf){
  if(!buf || buf.byteLength < 4096) return false;
  try {
    var u8 = new Uint8Array(buf);
    var dv = new DataView(buf);
    var headLen = Math.min(64, u8.length);
    var headStr = '';
    for(var h = 0; h < headLen; h++) headStr += String.fromCharCode(u8[h]);
    if(headStr.indexOf('<!DOCTYPE') === 0 || headStr.indexOf('<html') === 0 || headStr.indexOf('{') === 0) return false;
    if(headStr.indexOf('ftyp') < 0 && headStr.indexOf('moov') < 0 && headStr.indexOf('mdat') < 0) return false;

    function readFourCC(off){
      return String.fromCharCode(u8[off], u8[off + 1], u8[off + 2], u8[off + 3]);
    }
    function scanBoxes(start, end, depth){
      var pos = start;
      while(pos + 8 <= end){
        var sz = dv.getUint32(pos, false);
        var tp = readFourCC(pos + 4);
        var hdr = 8;
        if(sz === 1){
          if(pos + 16 > end) break;
          var hi = dv.getUint32(pos + 8, false);
          var lo = dv.getUint32(pos + 12, false);
          sz = hi * 4294967296 + lo;
          hdr = 16;
        } else if(sz === 0){
          sz = end - pos;
        }
        if(sz < hdr || pos + sz > end) break;
        if(tp === 'hdlr'){
          if(sz >= hdr + 12 && readFourCC(pos + hdr + 8) === 'vide'){
            return true;
          }
        } else if((tp === 'moov' || tp === 'trak' || tp === 'mdia' || tp === 'minf' || tp === 'stbl') && depth < 6){
          if(scanBoxes(pos + hdr, pos + sz, depth + 1)) return true;
        }
        pos += sz;
      }
      return false;
    }
    return scanBoxes(0, u8.length, 0);
  } catch(e){
    return false;
  }
}
window.__tttIsValidMp4Buffer = __tttIsValidMp4Buffer;

// ==================== ĐÁNH DẤU PHIÊN THƯ MỤC ĐỂ PYTHON TỰ DÒ ĐƯỜNG DẪN ====================
window.__tttSessionToken = 'ttt_' + Date.now() + '_' + Math.random().toString(36).slice(2, 10);

async function __tttWriteBridgeSessionMarker(rootDir){
  try {
    var dir = rootDir || __tttGetRootDir();
    if(!dir) return;
    var marker = {
      sessionToken: window.__tttSessionToken,
      folderName: dir.name || '',
      updatedAt: new Date().toISOString()
    };
    await __writeTextToFileHandle(dir, 'data/.appdata/bridge_session.json', JSON.stringify(marker, null, 2));
  } catch(_){}
}
window.__tttWriteBridgeSessionMarker = __tttWriteBridgeSessionMarker;

async function __writeTextToFileHandle(rootDir, relPath, text){
  try {
    var parts = relPath.split('/');
    var fileName = parts.pop();
    var dir = rootDir;
    for(var i = 0; i < parts.length; i++){
      dir = await dir.getDirectoryHandle(parts[i], { create: true });
    }
    var handle = await dir.getFileHandle(fileName, { create: true });
    var writable = await handle.createWritable();
    await writable.write(text);
    await writable.close();
    return true;
  } catch(err){
    return false;
  }
}
window.__writeCookieToFileHandle = __writeTextToFileHandle;

async function __writeBufferToFileHandle(rootDir, relPath, arrayBuf){
  try {
    var parts = relPath.split('/');
    var fileName = parts.pop();
    var dir = rootDir;
    for(var i = 0; i < parts.length; i++){
      dir = await dir.getDirectoryHandle(parts[i], { create: true });
    }
    var handle = await dir.getFileHandle(fileName, { create: true });
    var writable = await handle.createWritable();
    await writable.write(new Blob([arrayBuf]));
    await writable.close();
    return true;
  } catch(err){
    return false;
  }
}

// Kiểm tra video đã nằm trong danh sách downloaded của Addon chưa
function __tttIsAlreadyDownloaded(vidId, category, authorId){
  var state = __tttGetState();
  if(!state || !vidId) return false;
  vidId = String(vidId);
  var cat = String(category || '').toLowerCase();
  if(cat === 'liked' || cat === 'likes' || cat === 'l'){
    return !!(state.likes && state.likes.downloaded && state.likes.downloaded.has(vidId));
  }
  if(cat === 'following' || cat === 'f'){
    var aid = String(authorId || '');
    return !!(aid && state.following && state.following.authorItems && state.following.authorItems[aid] && state.following.authorItems[aid].inFolder && state.following.authorItems[aid].inFolder.has(vidId));
  }
  return !!(state.bookmarked && state.bookmarked.downloaded && state.bookmarked.downloaded.has(vidId));
}
window.__tttIsAlreadyDownloaded = __tttIsAlreadyDownloaded;

// Cập nhật trực tiếp bộ nhớ sống T.e của Addon (Zero-Race-Condition với db_*.js)
async function __tttMarkSavedInAddonDB(item, category, sizeBytes){
  try {
    var intl = __tttGetInternal();
    var state = __tttGetState();
    if(!state || !item || !item.id) return false;
    var vidId = String(item.id);
    var catType = (category === 'l' || category === 'likes') ? 'liked' : (category === 'f' ? 'following' : (category || 'bookmarked'));
    var authorObj = item.author || {};
    var authorId = String(authorObj.id || item.authorId || 'unknown');
    var uniqueId = String(authorObj.uniqueId || item.authorUniqueId || authorId);
    var nickname = String(authorObj.nickname || uniqueId);

    // Đảm bảo cấu trúc item đầy đủ cho Mr() hoặc tự cập nhật state
    if(!state.videoDescriptions) state.videoDescriptions = {};
    if(item.desc || item.title){
      state.videoDescriptions[vidId] = item.desc || item.title;
      if(intl.C) intl.C('videoDescriptions');
    }

    if(!state.videos) state.videos = {};
    var sizeMb = ((Number(sizeBytes) || 0) / (1024 * 1024)).toFixed(1) + 'MB';
    var prevVid = state.videos[vidId] || {};
    state.videos[vidId] = Object.assign({}, prevVid, {
      authorId: authorId,
      createTime: item.createTime || prevVid.createTime || Math.floor(Date.now() / 1000),
      itemMute: !!item.itemMute,
      diggCount: (item.stats && item.stats.diggCount) || prevVid.diggCount || 0,
      playCount: (item.stats && item.stats.playCount) || prevVid.playCount || 0,
      audioId: (item.music && item.music.id) || prevVid.audioId || '',
      size: sizeMb
    });
    if(intl.C) intl.C('videos');

    if(catType !== 'following' && authorId && authorId !== 'unknown'){
      if(!state.authors) state.authors = {};
      var prevAuth = state.authors[authorId] || { uniqueIds: [], nicknames: [], followerCount: 0, heartCount: 0, videoCount: 0 };
      var uids = Array.from(new Set([uniqueId].concat(prevAuth.uniqueIds || []).filter(Boolean)));
      var nicks = Array.from(new Set([nickname].concat(prevAuth.nicknames || []).filter(Boolean)));
      state.authors[authorId] = Object.assign({}, prevAuth, { uniqueIds: uids, nicknames: nicks });
      if(intl.C) intl.C('authors');
    }

    if(catType === 'liked'){
      state.likes.downloaded.add(vidId);
      if(intl.C) intl.C('mainOrLikes');
      if(intl.postUI) intl.postUI(23, state.likes.downloaded.size);
    } else if(catType === 'bookmarked'){
      state.bookmarked.downloaded.add(vidId);
      if(intl.C) intl.C('bookmarked');
      if(intl.postUI) intl.postUI(41, { numLocalMp4: state.bookmarked.downloaded.size });
    } else if(catType === 'following'){
      if(!state.following.authorItems[authorId]){
        state.following.authorItems[authorId] = { inFolder: new Set(), disappeared: new Set() };
      }
      state.following.authorItems[authorId].inFolder.add(vidId);
      if(intl.C) intl.C('following');
      if(intl.postUI) intl.postUI(29, { authorId: authorId, count: state.following.authorItems[authorId].inFolder.size });
    }

    if(intl.T && typeof intl.T.m === 'function'){
      await intl.T.m();
    }

    // Tự động xóa khỏi failed queue nếu từng bị ghi lỗi trước đó
    var beforeLen = window.__tttFailedQueue.length;
    window.__tttFailedQueue = window.__tttFailedQueue.filter(function(q){ return String(q.id) !== vidId; });
    if(window.__tttFailedQueue.length !== beforeLen){
      __tttSaveQueue();
    }
    __renderMiniBadge();
    return true;
  } catch(err){
    console.warn('[myfaveTTT] Lỗi cập nhật DB nội bộ:', err);
    return false;
  }
}
window.__tttMarkSavedInAddonDB = __tttMarkSavedInAddonDB;

// ==================== TẦNG 1: STANDALONE IN-ADDON MULTI-STRATEGY RESCUE (0 PHỤ THUỘC NGOÀI) ====================
// Hydrate lại item bị thiếu bestQuality.url / cover / duration ngay trước khi U(t) kiểm tra
window.__tttHydrateItemIfNeeded = async function(item, category, nowAt){
  try {
    if(!window.__tttUseStandaloneRescue) return item;
    if(!item || item.imagePost || !item.id) return item;
    var authorId = (item.author && item.author.id) || '';
    if(__tttIsAlreadyDownloaded(item.id, category, authorId)) return item;

    var hasUrl = !!(item.bestQuality && item.bestQuality.url);
    var hasCover = !!(item.video && item.video.cover);
    if(hasUrl && hasCover){
      if(!item.video.duration) item.video.duration = 15;
      if(!item.video.id) item.video.id = item.id;
      if(!item.video.format) item.video.format = 'mp4';
      return item;
    }

    // Báo ngay số thứ tự đang xử lý lên Sidebar thay vì để chữ skip..
    var intl = __tttGetInternal();
    if(nowAt && intl.postUI){
      if(category === 'bookmarked') intl.postUI(41, { nowAt: nowAt });
      else if(category === 'liked') intl.postUI(26, nowAt);
    }

    var uniqueId = (item.author && item.author.uniqueId) || '';
    var pageUrl = __vidUrl(item.id, uniqueId);
    var resolved = await __tttCallSW('STANDALONE_RESOLVE_VIDEO', {
      videoId: String(item.id),
      author: uniqueId,
      pageUrl: pageUrl,
      isPrivateAuthor: !!(item.author && item.author.privateAccount),
      preferAvc: (window.__tttGetInternal && __tttGetInternal().O && __tttGetInternal().O.u && __tttGetInternal().O.u.preferences && __tttGetInternal().O.u.preferences.downloadBestQuality === false)
    }, 120000);
    item.__tttStandaloneTried = true;

    if(resolved && (resolved.permanentDeleted || resolved.permanentMutedShop)){
      item.__tttPermanentDeleted = true;
      item.__tttPermanentReason = resolved.error || 'Video đã bị xóa hoặc bị tắt tiếng bản quyền trên TikTok';
      return item;
    }
    if(resolved && resolved.isImagePost){
      item.imagePost = { images: [1] };
      return item;
    }

    if(resolved && resolved.success && resolved.candidates && resolved.candidates.length > 0){
      var best = resolved.candidates[0];
      if(!item.video) item.video = {};
      item.video.id = item.id;
      item.video.format = 'mp4';
      item.video.duration = item.video.duration || resolved.duration || 15;
      item.video.playAddr = best.url;
      if(!item.video.cover && resolved.cover){
        item.video.cover = resolved.cover;
      }
      item.bestQuality = {
        url: best.url,
        width: best.width || 576,
        bitrate: best.bitrate || 1000000,
        size: best.size || 1048576,
        codec: best.codec || 'avc'
      };
      item.__tttCandidateUrls = resolved.candidates.map(function(c){ return c.url; });
      if(resolved.desc && !item.desc) item.desc = resolved.desc;
      if(resolved.authorId && (!item.author || !item.author.id)){
        item.author = Object.assign({}, item.author || {}, {
          id: resolved.authorId,
          uniqueId: resolved.uniqueId || uniqueId,
          nickname: resolved.nickname || uniqueId
        });
      }
    }
  } catch(e){
    console.warn('[myfaveTTT:Hydrate] Lỗi hydrate item:', e);
  }
  return item;
};

// Cứu tải MP4 ngay bên trong ei.#a(e) (trả về ArrayBuffer hợp lệ để s.js tự ghi đĩa chuẩn 100%)
window.__tttStandaloneRescueMp4Buffer = async function(item){
  if(!window.__tttUseStandaloneRescue || !item || !item.id) return null;
  var uniqueId = (item.author && item.author.uniqueId) || '';
  var pageUrl = __vidUrl(item.id, uniqueId);
  var tried = new Set();
  var candidateUrls = [];

  if(item.bestQuality && item.bestQuality.url) candidateUrls.push(item.bestQuality.url);
  if(item.video && item.video.playAddr) candidateUrls.push(item.video.playAddr);
  if(item.video && item.video.downloadAddr) candidateUrls.push(item.video.downloadAddr);
  if(Array.isArray(item.__tttCandidateUrls)){
    candidateUrls = candidateUrls.concat(item.__tttCandidateUrls);
  }

  // Bước 1A: Thử tải các URL hiện có qua Service Worker (vượt CORS + tự gắn Referer + Cookie)
  for(var i = 0; i < candidateUrls.length; i++){
    var u = candidateUrls[i];
    if(!u || tried.has(u)) continue;
    tried.add(u);
    var buf1 = await __tttFetchBinaryViaSW(u, pageUrl, 60000);
    if(__tttIsValidMp4Buffer(buf1)){
      window.__tttStats.addonRescued++;
      return buf1;
    }
  }

  // Bước 1B: Gọi bộ giải mã đa chiến lược trong Service Worker (Webpage + Shop HD + Signed Mobile Feed 8404) nếu chưa gọi ở bước Hydrate
  if(item.__tttPermanentDeleted || item.__tttStandaloneTried) return null;
  var resolved = await __tttCallSW('STANDALONE_RESOLVE_VIDEO', {
    videoId: String(item.id),
    author: uniqueId,
    pageUrl: pageUrl,
    isPrivateAuthor: !!(item.author && item.author.privateAccount),
    preferAvc: false
  }, 120000);
  item.__tttStandaloneTried = true;

  if(resolved && (resolved.permanentDeleted || resolved.permanentMutedShop)){
    item.__tttPermanentDeleted = true;
    item.__tttPermanentReason = resolved.error || 'Video đã bị xóa hoặc bị tắt tiếng bản quyền trên TikTok';
    return null;
  }
  if(resolved && resolved.isImagePost){
    item.imagePost = { images: [1] };
    return null;
  }

  if(resolved && resolved.success && Array.isArray(resolved.candidates)){
    if(resolved.cover && item.video && !item.video.cover){
      item.video.cover = resolved.cover;
    }
    for(var j = 0; j < resolved.candidates.length; j++){
      var cu = resolved.candidates[j] && resolved.candidates[j].url;
      if(!cu || tried.has(cu)) continue;
      tried.add(cu);
      var buf2 = await __tttFetchBinaryViaSW(cu, pageUrl, 75000);
      if(__tttIsValidMp4Buffer(buf2)){
        window.__tttStats.addonRescued++;
        return buf2;
      }
    }
  }
  return null;
};

// Cứu tải ảnh bìa Cover qua Service Worker (nếu cover bị CORS hoặc hết hạn)
window.__tttStandaloneRescueCoverBuffer = async function(item){
  if(!item || !item.id) return null;
  var uniqueId = (item.author && item.author.uniqueId) || '';
  var pageUrl = __vidUrl(item.id, uniqueId);
  var coverUrl = (item.video && item.video.cover) || '';
  if(coverUrl){
    var cBuf = await __tttFetchBinaryViaSW(coverUrl, pageUrl, 20000);
    if(cBuf && cBuf.byteLength > 256) return cBuf;
  }
  var resolved = await __tttCallSW('STANDALONE_RESOLVE_VIDEO', {
    videoId: String(item.id),
    author: uniqueId,
    pageUrl: pageUrl
  }, 20000);
  if(resolved && resolved.cover){
    if(item.video) item.video.cover = resolved.cover;
    var cBuf2 = await __tttFetchBinaryViaSW(resolved.cover, pageUrl, 20000);
    if(cBuf2 && cBuf2.byteLength > 256) return cBuf2;
  }
  return null;
};

// Đường dẫn tương đối trong thư mục Archive chuẩn myfaveTT
function __tttRelPaths(vidId, category, authorId){
  var cat = String(category || 'bookmarked').toLowerCase();
  var folder = 'Favorites';
  if(cat === 'liked' || cat === 'likes' || cat === 'l') folder = 'Likes';
  else if(cat === 'following' || cat === 'f') folder = 'Following/' + (authorId || 'unknown');
  return {
    videoRel: 'data/' + folder + '/videos/' + vidId + '.mp4',
    coverRel: 'data/' + folder + '/covers/' + vidId + '.jpg'
  };
}

// Cứu hộ toàn phần trực tiếp bằng File System Access API trong Addon + Tự động gọi Python nếu Addon bó tay
window.__tttRescueOrPythonFallback = async function(item, category, errCode, errMsg, nowAt){
  try {
    if(!item || item.imagePost || !item.id) return false;
    var vidId = String(item.id);
    var authorId = (item.author && item.author.id) || item.authorId || '';
    var uniqueId = (item.author && item.author.uniqueId) || item.author || '';

    if(__tttIsAlreadyDownloaded(vidId, category, authorId)){
      return true;
    }

    // Nếu Webpage Rehydration đã xác nhận link video bị xóa vĩnh viễn trên TikTok (10204/10215/10217/10221) -> Dừng nhanh ngay, không tốn thời gian thử lại
    if(item.__tttPermanentDeleted){
      window.__tttStats.finalFailed++;
      window.__tttRecordFailedVideo(item, 'DELETED', item.__tttPermanentReason || 'Video đã bị xóa trên TikTok', category);
      return false;
    }

    // Hiển thị rõ số thứ tự video đang tự cứu trên Sidebar thay vì chữ skip..
    var intl = __tttGetInternal();
    if(nowAt && intl.postUI){
      if(category === 'bookmarked') intl.postUI(41, { nowAt: nowAt });
      else if(category === 'liked') intl.postUI(26, nowAt);
    }

    var rootDir = __tttGetRootDir();
    var rels = __tttRelPaths(vidId, category, authorId || uniqueId);

    // ---- TẦNG 1 CUỐI: Thử tự tải trực tiếp trong Addon & ghi thẳng qua File System Access API ----
    if(window.__tttUseStandaloneRescue && rootDir){
      var mp4Buf = await window.__tttStandaloneRescueMp4Buffer(item);
      if(__tttIsValidMp4Buffer(mp4Buf)){
        var wroteVideo = await __writeBufferToFileHandle(rootDir, rels.videoRel, mp4Buf);
        if(wroteVideo){
          var covBuf = await window.__tttStandaloneRescueCoverBuffer(item);
          if(covBuf && covBuf.byteLength > 256){
            await __writeBufferToFileHandle(rootDir, rels.coverRel, covBuf);
          }
          await __tttMarkSavedInAddonDB(item, category, mp4Buf.byteLength);
          __tttShowToast('RESCUE OK', '✅ Addon tự cứu thành công video ' + vidId + ' (@' + (uniqueId || 'tiktok') + ') — Không cần Python!', '#00b894');
          return true;
        }
      }
    }

    // ---- TẦNG 2: Addon không tải được -> Tự động gọi ngầm Python (nếu được bật & có sẵn trên máy) ----
    var pythonReason = '';
    if(window.__tttUsePythonFallback){
      if(rootDir){
        await __tttWriteBridgeSessionMarker(rootDir);
      }
      var catShort = (category === 'liked' || category === 'likes' || category === 'l') ? 'l' : ((category === 'following' || category === 'f') ? 'following' : 'b');
      var pyRes = await __tttCallSW('PYTHON_FALLBACK_DOWNLOAD', {
        id: vidId,
        url: __vidUrl(vidId, uniqueId),
        author: uniqueId,
        authorId: String(authorId || ''),
        category: catShort,
        title: item.desc || item.title || '',
        cover: (item.video && item.video.cover) || '',
        sessionToken: window.__tttSessionToken,
        folderName: rootDir ? (rootDir.name || '') : ''
      }, 110000);

      if(pyRes && pyRes.success){
        window.__tttPythonAvailable = true;
        window.__tttStats.pythonRescued++;
        // Nếu Python trả kèm base64 (trường hợp ổ đĩa mạng không dò được đường dẫn trực tiếp), ghi qua rootDir
        if(!pyRes.writtenDirectly && pyRes.videoBase64 && rootDir){
          var bin = atob(pyRes.videoBase64);
          var arr = new Uint8Array(bin.length);
          for(var k = 0; k < bin.length; k++) arr[k] = bin.charCodeAt(k);
          await __writeBufferToFileHandle(rootDir, rels.videoRel, arr.buffer);
        }
        await __tttMarkSavedInAddonDB(item, category, pyRes.fileSize || 0);
        __tttShowToast('PYTHON OK', '🐍 Addon tự gọi Python tải thành công video ' + vidId + ' (@' + (uniqueId || 'tiktok') + ')!', '#0984e3');
        return true;
      }

      if(pyRes && pyRes.unavailable){
        // Máy không cài Python hoặc chưa đăng ký Bridge -> chạy thuần Standalone êm ái, không báo lỗi thiếu Python!
        window.__tttPythonAvailable = false;
        pythonReason = 'Chế độ Độc lập (không dùng Python ngoài)';
      } else {
        window.__tttPythonAvailable = true;
        pythonReason = 'Python yt-dlp cũng thất bại: ' + ((pyRes && pyRes.error) || 'Không rõ lỗi');
      }
    }

    // ---- TẦNG 3: Chỉ xuất vào failed_videos.json khi CẢ Addon LẪN Python đều không tải được ----
    window.__tttStats.finalFailed++;
    var combinedMsg = (errMsg || errCode || 'Addon không lấy được stream') + (pythonReason ? (' | ' + pythonReason) : '');
    window.__tttRecordFailedVideo(item, errCode || 'ALL_FAILED', combinedMsg, category);
    return false;
  } catch(e){
    console.warn('[myfaveTTT:RescueOrPython] Exception:', e);
    window.__tttRecordFailedVideo(item, errCode || 'EX', String(e && e.message || e), category);
    return false;
  }
};

// ==================== TẠM DỪNG / TIẾP TỤC ====================
window.__tttPauseDownload = function(){
  window.__tttStop = true;
  window.__tttIsDownloading = false;
  window.__tttSyncKeepAlive();
  __renderMiniBadge();
  __tttShowToast("PAUSED", "⏸️ Đã dừng tải sau video hiện tại. Bấm ▶️ Tiếp tục để tiếp.", "#f39c12");
};

window.__tttResumeDownload = function(){
  window.__tttIsDownloading = true;
  __tttResumeAll();
  window.__tttSyncKeepAlive();
  __renderMiniBadge();
  __tttShowToast("RESUMED", "▶️ Đã tiếp tục tải.", "#00b894");
};

window.__tttWaitResume = function(){
  if(!window.__tttStop) return Promise.resolve();
  return new Promise(function(res){
    window.__tttWaiters.push(res);
  });
};

function __tttResumeAll(){
  window.__tttStop = false;
  var w = window.__tttWaiters;
  window.__tttWaiters = [];
  for(var i = 0; i < w.length; i++){
    try { w[i](); } catch(e){}
  }
}
window.__tttResumeAll = __tttResumeAll;

// ==================== PHÂN LOẠI & LƯU DANH SÁCH LỖI CUỐI CÙNG (TẦNG 3) ====================
function __detectVideoType(item, customReason){
  if(!item) return { type: "UNKNOWN", label: "❌ LỖI TẢI", isShop: false, reason: customReason || "Không có thông tin video" };
  var reasonStr = String(customReason || "");
  if(item.itemMute && (item.isECVideo || /itemMute\+Shop|tắt tiếng bản quyền/i.test(reasonStr)) || /itemMute\+Shop|tắt tiếng bản quyền/i.test(reasonStr)){
    return {
      type: "MUTED_SHOP",
      label: "🔇🛍️ TẮT TIẾNG + SHOP",
      isShop: true,
      reason: customReason || "Video Giỏ hàng bị TikTok tắt tiếng bản quyền nên máy chủ ẩn luồng phát trên cả Web lẫn Mobile Feed"
    };
  }
  if(item.__tttPermanentDeleted || /10204|10215|10217|10221|video doesn't exist|has been removed|đã bị xóa/i.test(reasonStr)){
    return {
      type: "DELETED",
      label: "🗑️ LINK ĐÃ XÓA",
      isShop: false,
      reason: customReason || "Video đã bị xóa hoặc không còn tồn tại trên TikTok"
    };
  }

  var isShop = !!item.isECVideo;
  if(item.anchors && item.anchors.length > 0){
    for(var i = 0; i < item.anchors.length; i++){
      var a = item.anchors[i];
      if(a.type === 3 || a.type === 28 || a.keyword === "TikTok Shop" || (a.name && /shop|product|giỏ|sản phẩm/i.test(a.name)) || (a.description && /shop/i.test(a.description))){
        isShop = true; break;
      }
    }
  }
  if(item.hasCommerceModel || item.commerceInfo || item.isCommerce || item.cart_info || item.commerce_info){
    isShop = true;
  }
  var desc = String(item.desc || item.title || "");
  if(/#tiktokshop|tiktok shop|giỏ hàng|mua ngay|freeship|sản phẩm/i.test(desc)){
    isShop = true;
  }

  var isPrivAuthor = !!(item.author && item.author.privateAccount);
  if(isShop && (isPrivAuthor || item.privateItem)){
    return {
      type: "PRIVATE_SHOP",
      label: "🔒🛍️ RIÊNG TƯ + SHOP",
      isShop: true,
      reason: customReason || "Video Giỏ hàng trên kênh Riêng tư (cần Cookie tài khoản đang theo dõi)"
    };
  }
  if(isShop){
    return {
      type: "TIKTOK_SHOP",
      label: "🛍️ TIKTOK SHOP",
      isShop: true,
      reason: customReason || "Video giỏ hàng TikTok Shop bị khóa stream trên cả Addon & Python"
    };
  }
  if(item.privateItem || isPrivAuthor){
    return {
      type: "PRIVATE",
      label: "🔒 RIÊNG TƯ",
      isShop: false,
      reason: customReason || "Video đặt chế độ riêng tư / chỉ người theo dõi"
    };
  }
  return {
    type: "UNAVAILABLE",
    label: "❌ BẤT KHẢ KHÁNG",
    isShop: false,
    reason: customReason || "Video đã bị xóa hoặc khóa quyền truy cập trên cả Addon & Python"
  };
}
window.__detectVideoType = __detectVideoType;

window.__tttRecordFailedVideo = function(item, code, msg, categoryOverride){
  try {
    if(!item || !item.id) return;
    var vidId = String(item.id);
    var author = (item.author && (item.author.uniqueId || item.author.id)) || item.author || item.authorId || "";
    var authorId = (item.author && item.author.id) || item.authorId || "";
    var catRaw = categoryOverride || item.type || item.category || "b";
    var cat = (catRaw === "liked" || catRaw === "likes" || catRaw === "l") ? "l" : ((catRaw === "following" || catRaw === "f") ? "following" : "b");

    if(__tttIsAlreadyDownloaded(vidId, cat, authorId)) return;

    var title = item.desc || item.title || "";
    var cover = (item.video && (item.video.cover || item.video.coverUrl)) || item.cover || "";
    var url = __vidUrl(vidId, author);
    var detected = __detectVideoType(item, msg);

    var queueItem = {
      id: vidId,
      url: url,
      author: author,
      authorId: String(authorId || ""),
      category: cat,
      type: cat === "l" ? "liked" : (cat === "following" ? "following" : "bookmarked"),
      title: title,
      cover: cover,
      errorCode: code || detected.type,
      errorLabel: detected.label,
      isShop: detected.isShop,
      errorMessage: detected.reason,
      failedAt: new Date().toISOString()
    };

    var existingIdx = -1;
    for(var i = 0; i < window.__tttFailedQueue.length; i++){
      if(String(window.__tttFailedQueue[i].id) === vidId){
        existingIdx = i;
        break;
      }
    }
    if(existingIdx >= 0){
      window.__tttFailedQueue[existingIdx] = queueItem;
    } else {
      window.__tttFailedQueue.push(queueItem);
    }

    __tttSaveQueue();
    __renderMiniBadge();

    if(window.__tttAutoSkip){
      __tttShowToast(code || "FAILED", "Cả Addon & Python đều không tải được video " + vidId + " (@" + (author || "tiktok") + ") -> Đã lưu vào danh sách lỗi cuối.", "#ff3b5c");
    } else {
      window.__tttStop = true;
      __render(code || "FAILED", detected.reason, url, { id: vidId, author: author, authorId: authorId, itemData: item }, true);
    }
  } catch(e){}
};

function __tttSaveQueue(){
  try {
    localStorage.setItem('ttt_failed_queue', JSON.stringify(window.__tttFailedQueue));
  } catch(e){}
  try {
    var rootDir = __tttGetRootDir();
    if(rootDir){
      __writeTextToFileHandle(rootDir, 'data/.appdata/failed_videos.json', JSON.stringify(window.__tttFailedQueue, null, 2));
    }
  } catch(e){}
}
window.__tttSaveQueue = __tttSaveQueue;

function __tttCleanCompletedFromQueue(){
  var state = __tttGetState();
  if(!state) return 0;
  var before = window.__tttFailedQueue.length;
  var bDL = (state.bookmarked && state.bookmarked.downloaded) || new Set();
  var lDL = (state.likes && state.likes.downloaded) || new Set();

  window.__tttFailedQueue = window.__tttFailedQueue.filter(function(item){
    var id = String(item.id || '');
    if(bDL.has && bDL.has(id)) return false;
    if(lDL.has && lDL.has(id)) return false;
    return true;
  });

  var removed = before - window.__tttFailedQueue.length;
  if(removed > 0){
    __tttSaveQueue();
  }
  return removed;
}
window.__tttCleanCompletedFromQueue = __tttCleanCompletedFromQueue;

function __esc(s){
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function __vidUrl(id, author){
  return (id && author)
    ? ("https://www.tiktok.com/@" + author + "/video/" + id)
    : (id ? ("https://www.tiktok.com/video/" + id) : location.href);
}

function __tttExportFailedJson(){
  try {
    var dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(window.__tttFailedQueue, null, 2));
    var dlAnchor = document.createElement('a');
    dlAnchor.setAttribute("href", dataStr);
    dlAnchor.setAttribute("download", "failed_videos.json");
    document.body.appendChild(dlAnchor);
    dlAnchor.click();
    dlAnchor.remove();
  } catch(e){
    prompt("Copy JSON dữ liệu lỗi:", JSON.stringify(window.__tttFailedQueue));
  }
}
window.__tttExportFailedJson = __tttExportFailedJson;

// ==================== XUẤT COOKIE TIKTOK ====================
window.__tttExportCookies = function(callback, isSilent){
  try {
    var cb = typeof callback === 'function' ? callback : function(){};
    __tttCallSW('GET_TIKTOK_COOKIES', {}, 10000).then(function(res){
      res = res || {};
      if(!res.success || !res.netscape){
        if(!isSilent) alert('Không thể lấy cookies: ' + (res.error || 'Lỗi không xác định'));
        cb(false, res.error);
        return;
      }
      var netscapeText = res.netscape;
      try {
        localStorage.setItem('ttt_cookies_netscape', netscapeText);
        localStorage.setItem('ttt_cookies_time', Date.now());
      } catch(_){}

      var rootDir = __tttGetRootDir();
      if(rootDir){
        __writeTextToFileHandle(rootDir, 'cookies.txt', netscapeText);
        __writeTextToFileHandle(rootDir, 'data/.appdata/cookies.txt', netscapeText);
      }

      if(!isSilent){
        try {
          var blob = new Blob([netscapeText], { type: 'text/plain;charset=utf-8' });
          var a = document.createElement('a');
          a.href = URL.createObjectURL(blob);
          a.download = 'cookies.txt';
          document.body.appendChild(a);
          a.click();
          setTimeout(function(){ document.body.removeChild(a); URL.revokeObjectURL(a.href); }, 1000);
        } catch(_){}
        __tttShowToast('COOKIE', '✅ Đã trích xuất & lưu ' + (res.count || '') + ' cookies TikTok thành công!', '#00b894');
      }
      cb(true, netscapeText);
    });
  } catch(e){
    if(!isSilent) alert('Lỗi lấy cookies: ' + e.message);
  }
};

// ==================== CHỈ GHI LOG FETCH SERVER (KHÔNG ĐẨY SỚM VÀO FAILED QUEUE KHI ĐANG CỨU HỘ) ====================
var __FETCH = ["Mar695","Chv322","Uhb368","Swa471","Yzy056","Qot679","Ifw969","Jsy087","ll88","Dyb767","Mcy770","Onn977"];

window.__tttOnErr = function(code, msg){
  try {
    code = String(code || "");
    msg = String(msg == null ? "" : msg);
    var isFetch = __FETCH.indexOf(code) >= 0;
    if(!isFetch) return; // Lỗi từng video giờ được xử lý qua __tttRescueOrPythonFallback trước khi quyết định ghi lỗi!

    var key = code + ":batch:" + Math.floor(Date.now() / 5000);
    if(key === window.__tttLastKey) return;
    window.__tttLastKey = key;

    window.__tttFetchLog.unshift({
      t: new Date().toLocaleTimeString(),
      ts: new Date().toISOString(),
      code: code,
      msg: msg.slice(0, 300)
    });
    if(window.__tttFetchLog.length > 20) window.__tttFetchLog.length = 20;
    __renderMiniBadge();
  } catch(e){}
};

// ==================== GIAO DIỆN TOAST / FLOATING BADGE / MODAL ====================
function __tttShowToast(code, msg, borderColor){
  var toastId = "myfaveTTT-toast";
  var toast = document.getElementById(toastId);
  var col = borderColor || "#ff3b5c";
  if(!toast){
    toast = document.createElement("div");
    toast.id = toastId;
    toast.style.cssText = [
      "position:fixed","top:70px","right:20px","z-index:2147483647",
      "width:370px","background:#1a1a2e","color:#eee",
      "border:2px solid " + col,"border-radius:10px",
      "padding:12px 14px","font-family:system-ui,sans-serif",
      "font-size:12px","box-shadow:0 6px 25px rgba(0,0,0,0.5)",
      "transition:opacity 0.3s","cursor:pointer"
    ].join(";");
    document.body.appendChild(toast);
  }
  toast.style.borderColor = col;
  if(toast._hideTimer) clearTimeout(toast._hideTimer);
  toast.style.opacity = "1";
  toast.style.display = "block";
  toast.innerHTML =
    '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
    + '<span style="background:' + col + ';color:#fff;padding:2px 8px;border-radius:5px;font-weight:700;font-size:11px;">[' + __esc(code) + ']</span>'
    + '<span id="ttt-toast-close" style="cursor:pointer;color:#aaa;font-size:16px;line-height:1;">✕</span>'
    + '</div>'
    + '<div style="color:#f1f2f6;word-break:break-word;margin-bottom:8px;line-height:1.5;">'
    + __esc(msg.slice(0, 220))
    + '</div>'
    + '<div style="display:flex;gap:6px;">'
    + '<button id="ttt-toast-open" style="flex:1;padding:5px;background:' + col + ';color:#fff;border:none;border-radius:5px;font-size:11px;font-weight:600;cursor:pointer;">⚙️ Bảng điều khiển & Lỗi</button>'
    + '</div>';
  var closeToast = function(){
    toast.style.opacity = "0";
    setTimeout(function(){ toast.style.display = "none"; }, 300);
  };
  var closeBtn = document.getElementById("ttt-toast-close");
  if(closeBtn) closeBtn.onclick = function(e){ e.stopPropagation(); closeToast(); };
  var openBtn = document.getElementById("ttt-toast-open");
  if(openBtn) openBtn.onclick = function(e){ e.stopPropagation(); closeToast(); __render("INFO", "", location.href, window.__tttCurrent || {}, false); };
  toast._hideTimer = setTimeout(closeToast, 6500);
}
window.__tttShowToast = __tttShowToast;

function __renderMiniBadge(){
  var badge = document.getElementById("myfaveTTT-badge");
  if(!badge){
    badge = document.createElement("div");
    badge.id = "myfaveTTT-badge";
    badge.style.cssText = "position:fixed;bottom:20px;right:20px;z-index:2147483647;cursor:pointer;font-family:system-ui,sans-serif;";
    document.body.appendChild(badge);
  }
  var count = window.__tttFailedQueue.length;
  var rescued = window.__tttStats.addonRescued + window.__tttStats.pythonRescued;
  var isRunning = window.__tttIsDownloading && !window.__tttStop;
  var clState = window.__tttCleanupState;
  var clRunning = !!(clState && clState.running);
  badge.style.display = "block";
  badge.innerHTML = '<div style="background:#121212;color:#fff;border:1px solid #25f4ee;padding:8px 14px;border-radius:20px;box-shadow:0 4px 15px rgba(0,0,0,0.6);font-size:12px;font-weight:600;display:flex;align-items:center;gap:8px;user-select:none;" title="Click để mở Bảng điều khiển Cứu hộ Addon / Python & Danh sách lỗi cuối">'
    + '<span style="color:#25f4ee;font-size:14px;">🛡️</span>'
    + (rescued > 0 ? ('<span>Tự cứu: <b style="color:#2ed573;">' + rescued + '</b></span>') : '')
    + (clRunning ? ('<span id="ttt-badge-cl-btn" style="background:#ff4757;color:#fff;padding:2px 7px;border-radius:10px;font-size:11px;">🧹 Đã hủy: <b>' + clState.removed + '</b></span>') : '')
    + '<span>Lỗi cuối: <b style="color:' + (count > 0 ? '#fe2c55' : '#25f4ee') + ';">' + count + '</b></span>'
    + (window.__tttKeepAliveActive ? '<span style="background:#00b894;color:#fff;padding:2px 6px;border-radius:4px;font-size:10px;font-weight:bold;">🟢 CHẠY NGẦM</span>' : '<span style="background:#2ed573;color:#000;padding:2px 6px;border-radius:4px;font-size:10px;font-weight:bold;">STANDALONE</span>')
    + (window.__tttStop ? '<span style="background:#d63031;color:#fff;padding:2px 6px;border-radius:4px;font-size:10px;">DỪNG</span>' : '')
    + (window.__tttIsDownloading
        ? ('<span id="ttt-badge-stop-btn" style="background:' + (isRunning ? '#e74c3c' : '#00b894') + ';color:#fff;padding:3px 8px;border-radius:4px;font-size:10px;cursor:pointer;font-weight:bold;">'
           + (isRunning ? '🛑 Dừng' : '▶️ Tiếp') + '</span>')
        : '')
    + '</div>';
  badge.onclick = function(){
    if(window.__tttCleanupState && window.__tttCleanupState.running){
      window.__tttOpenCleanupModal();
      return;
    }
    __render("INFO", "Quản lý Cứu hộ Độc lập & Video lỗi cuối", location.href, window.__tttCurrent || {}, window.__tttStop);
  };
  var stopBtn = document.getElementById("ttt-badge-stop-btn");
  if(stopBtn){
    stopBtn.onclick = function(e){
      e.stopPropagation();
      if(window.__tttIsDownloading && !window.__tttStop){
        window.__tttPauseDownload();
      } else {
        window.__tttResumeDownload();
      }
    };
  }
}
window.__renderMiniBadge = __renderMiniBadge;

function __render(code, msg, url, cur, isDL){
  var box = document.getElementById("myfaveTTT-error-box");
  if(!box){
    box = document.createElement("div");
    box.id = "myfaveTTT-error-box";
    box.style.cssText = "position:fixed;top:15px;right:20px;z-index:2147483647;width:440px;font-family:system-ui,-apple-system,sans-serif;color:#161823;";
    document.body.appendChild(box);
  }
  box.style.display = "block";

  __tttCleanCompletedFromQueue();

  var queueCount = window.__tttFailedQueue.length;
  var isStopped = !!window.__tttStop;
  var pyStateLabel = window.__tttPythonAvailable === true
    ? '<span style="color:#00b894;font-weight:700;">🟢 Đã kết nối</span>'
    : (window.__tttPythonAvailable === false
        ? '<span style="color:#0984e3;font-weight:700;">🔵 Chế độ Độc lập 100% (Không cần Python)</span>'
        : '<span style="color:#666;">⚪ Sẵn sàng tự gọi khi cần</span>');

  var queueRows = window.__tttFailedQueue.map(function(item){
    return '<div style="padding:6px 0;border-bottom:1px solid #f0f0f0;display:flex;justify-content:space-between;align-items:center;gap:6px;">'
      + '<div style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">'
      + (item.isShop ? '<span style="background:#fff3cd;color:#856404;padding:1px 5px;border-radius:3px;font-weight:bold;font-size:10px;">🛍️ SHOP</span> ' : '<span style="background:#ffebee;color:#d32f2f;padding:1px 5px;border-radius:3px;font-weight:bold;font-size:10px;">' + __esc(item.errorLabel || item.errorCode) + '</span> ')
      + '<b style="color:#fe2c55;">@' + __esc(item.author || "tiktok") + '</b> '
      + (item.title ? ('<span style="color:#666;font-size:11px;">- ' + __esc(item.title.slice(0, 40)) + '</span>') : '')
      + '<div style="display:flex;align-items:center;gap:6px;margin-top:2px;">'
      + '<a href="' + __esc(item.url) + '" target="_blank" style="color:#0084ff;font-weight:600;text-decoration:underline;word-break:break-all;font-size:11px;">' + __esc(item.url) + '</a>'
      + '<button class="ttt-copy-one-link" data-url="' + __esc(item.url) + '" style="padding:2px 6px;border:1px solid #ccc;background:#f8f9fa;border-radius:4px;font-size:10px;cursor:pointer;">Copy</button>'
      + '</div>'
      + '<div style="font-size:10px;color:#888;margin-top:2px;white-space:normal;">Lý do: ' + __esc(item.errorMessage || item.errorCode) + '</div>'
      + '</div>'
      + '<button class="ttt-remove-item" data-id="' + __esc(item.id) + '" style="border:none;background:none;color:#999;cursor:pointer;font-size:15px;padding:4px 6px;" title="Xóa khỏi list">✕</button>'
      + '</div>';
  }).join("");

  box.innerHTML = '<div style="background:#ffffff;border:1px solid #e0e0e0;border-radius:12px;padding:16px;box-shadow:0 8px 30px rgba(0,0,0,0.22);max-height:86vh;display:flex;flex-direction:column;">'
    + '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid #eee;">'
    + '<div style="display:flex;align-items:center;gap:6px;">'
    + '<span style="font-size:16px;">🛡️</span>'
    + '<b style="color:#222;font-size:13px;">TIKTOK STANDALONE + AUTO PYTHON BRIDGE</b>'
    + '</div>'
    + '<button id="ttt-btn-close" style="border:none;background:none;font-size:18px;cursor:pointer;color:#888;padding:0 4px;">✕</button>'
    + '</div>'

    // Stats bar
    + '<div style="background:#f1f8ff;border:1px solid #cce5ff;border-radius:8px;padding:8px 10px;margin-bottom:10px;font-size:11px;line-height:1.6;">'
    + '<div>⚡ <b>Addon tự cứu (Độc lập 0 phụ thuộc):</b> <b style="color:#00b894;">' + window.__tttStats.addonRescued + '</b> video | 🐍 <b>Python tự cứu:</b> <b style="color:#0984e3;">' + window.__tttStats.pythonRescued + '</b> video</div>'
    + '<div>🔌 Trạng thái cầu nối Python: ' + pyStateLabel + '</div>'
    + '</div>'

    // Switches
    + '<div style="background:#f8f9fa;border-radius:6px;padding:8px 10px;margin-bottom:10px;display:flex;flex-direction:column;gap:6px;font-size:12px;">'
    + '<label style="display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none;">'
    + '<input type="checkbox" id="ttt-chk-standalone" ' + (window.__tttUseStandaloneRescue ? 'checked' : '') + ' />'
    + '<span><b>Tầng 1 — Addon Tự Cứu Độc Lập</b> (Web + Shop HD + Signed Mobile Cookie, 0 cần Python)</span>'
    + '</label>'
    + '<label style="display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none;">'
    + '<input type="checkbox" id="ttt-chk-pyfallback" ' + (window.__tttUsePythonFallback ? 'checked' : '') + ' />'
    + '<span><b>Tầng 2 — Tự gọi ngầm Python yt-dlp</b> nếu Tầng 1 bó tay (tự bỏ qua nếu máy không có Python)</span>'
    + '</label>'
    + '<label style="display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none;">'
    + '<input type="checkbox" id="ttt-chk-autoskip" ' + (window.__tttAutoSkip ? 'checked' : '') + ' />'
    + '<span>Tự động chạy tiếp khi gặp video bất khả kháng (chỉ lưu lỗi ở Tầng 3)</span>'
    + '</label>'
    + '</div>'

    // Failed Queue List Section
    + '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
    + '<b style="font-size:12px;color:#333;">📕 Video bất khả kháng (cả Addon & Python bó tay: <span style="color:#ff3b5c;">' + queueCount + '</span>):</b>'
    + '<div style="display:flex;gap:4px;">'
    + '<button id="ttt-btn-retry-now" style="border:none;background:#e3f2fd;color:#0984e3;padding:2px 6px;border-radius:4px;font-size:10px;font-weight:600;cursor:pointer;" title="Thử cứu lại ngay các video trong danh sách này">🔁 Thử cứu lại</button>'
    + '<button id="ttt-btn-clear-shop" style="border:none;background:#fff3cd;color:#856404;padding:2px 6px;border-radius:4px;font-size:10px;cursor:pointer;">🛍️ Xóa Shop</button>'
    + '<button id="ttt-btn-clear" style="border:none;background:#ffebee;color:#c62828;padding:2px 6px;border-radius:4px;font-size:10px;cursor:pointer;">🗑️ Xóa hết</button>'
    + '</div></div>'

    + '<div style="max-height:175px;overflow-y:auto;border:1px solid #f0f0f0;border-radius:6px;padding:4px 8px;margin-bottom:10px;font-size:11px;">'
    + (queueRows || '<div style="color:#00b894;text-align:center;padding:14px 0;font-weight:600;">🎉 Tuyệt vời! Không có video nào bị lỗi!</div>')
    + '</div>'

    + '<div style="margin-bottom:10px;">'
    + '<button id="ttt-btn-open-cleanup" style="width:100%;padding:9px 12px;background:linear-gradient(90deg,#ff4757,#ff6b81);color:#fff;border:none;border-radius:8px;font-weight:700;font-size:12px;cursor:pointer;box-shadow:0 3px 10px rgba(255,71,87,0.28);">🧹 Mở Trình Dọn Favorites / Likes Trên Nick TikTok</button>'
    + '</div>'

    + '<div style="display:flex;gap:6px;margin-top:auto;">'
    + '<button id="ttt-btn-export" style="flex:1;padding:8px;background:#2f3542;color:#fff;border:none;border-radius:6px;font-weight:600;font-size:11px;cursor:pointer;">💾 Xuất failed_videos.json</button>'
    + '<button id="ttt-btn-export-cookies" style="flex:1;padding:8px;background:#e67e22;color:#fff;border:none;border-radius:6px;font-weight:600;font-size:11px;cursor:pointer;">🍪 Xuất Cookies.txt</button>'
    + '<button id="ttt-btn-copy-all" style="padding:8px 12px;background:#dfe4ea;color:#2f3542;border:none;border-radius:6px;font-weight:600;font-size:11px;cursor:pointer;">Copy</button>'
    + '</div>'
    + '</div>';

  document.getElementById("ttt-btn-close").onclick = function(){
    box.style.display = "none";
    __renderMiniBadge();
  };

  var chkStandalone = document.getElementById("ttt-chk-standalone");
  if(chkStandalone){
    chkStandalone.onchange = function(){
      window.__tttUseStandaloneRescue = this.checked;
      localStorage.setItem('ttt_standalone_rescue', String(this.checked));
    };
  }

  var chkPy = document.getElementById("ttt-chk-pyfallback");
  if(chkPy){
    chkPy.onchange = function(){
      window.__tttUsePythonFallback = this.checked;
      localStorage.setItem('ttt_python_fallback', String(this.checked));
    };
  }

  var chkAuto = document.getElementById("ttt-chk-autoskip");
  if(chkAuto){
    chkAuto.onchange = function(){
      window.__tttAutoSkip = this.checked;
      localStorage.setItem('ttt_auto_skip', String(this.checked));
      if(window.__tttAutoSkip && window.__tttStop) __tttResumeAll();
    };
  }

  var btnRetryNow = document.getElementById("ttt-btn-retry-now");
  if(btnRetryNow){
    if(window.__tttRetryRunning){
      btnRetryNow.textContent = "⏹️ Dừng cứu (" + (window.__tttRetryProgressText || "...") + ")";
      btnRetryNow.style.background = "#ffebee";
      btnRetryNow.style.color = "#c62828";
    }
    btnRetryNow.onclick = async function(){
      if(window.__tttRetryRunning){
        window.__tttRetryStopReq = true;
        btnRetryNow.textContent = "⏳ Đang dừng...";
        return;
      }
      var snapshot = window.__tttFailedQueue.slice();
      if(!snapshot.length) return;

      // Nếu chưa mở thư mục lưu trữ trong phiên này mà bật Tầng 1 độc lập, hỏi chọn thư mục kho để Addon ghi trực tiếp .mp4
      if(window.__tttUseStandaloneRescue && !__tttGetRootDir() && typeof window.showDirectoryPicker === 'function'){
        try {
          window.__tttManualRootDir = await window.showDirectoryPicker({ mode: 'readwrite' });
          await __tttWriteBridgeSessionMarker(window.__tttManualRootDir);
        } catch(_){}
      }

      window.__tttRetryRunning = true;
      window.__tttRetryStopReq = false;
      window.__tttSyncKeepAlive();
      __renderMiniBadge();

      var okCount = 0;
      var skippedDead = 0;
      try {
        for(var idx = 0; idx < snapshot.length; idx++){
          if(window.__tttRetryStopReq) break;
          var q = snapshot[idx];
          window.__tttRetryProgressText = (idx + 1) + "/" + snapshot.length + " | OK:" + okCount;
          var liveBtn = document.getElementById("ttt-btn-retry-now");
          if(liveBtn){
            liveBtn.textContent = "⏹️ Dừng (" + window.__tttRetryProgressText + ")";
            liveBtn.style.background = "#ffebee";
            liveBtn.style.color = "#c62828";
          }
          var fakeItem = {
            id: q.id,
            desc: q.title || '',
            isECVideo: q.isShop ? 1 : 0,
            author: { id: q.authorId || '', uniqueId: q.author || '', nickname: q.author || '' },
            video: { id: q.id, cover: q.cover || '', format: 'mp4', duration: 15 }
          };
          var ok = await window.__tttRescueOrPythonFallback(fakeItem, q.category || 'b', 'RETRY', q.errorMessage);
          if(ok) okCount++;
          else if(fakeItem.__tttPermanentDeleted) skippedDead++;
        }
      } finally {
        window.__tttRetryRunning = false;
        window.__tttRetryStopReq = false;
        window.__tttRetryProgressText = "";
        window.__tttSyncKeepAlive();
      }
      __tttShowToast(
        "RETRY DONE",
        "🔁 Hoàn tất cứu lại: Thành công " + okCount + "/" + snapshot.length + " video" + (skippedDead > 0 ? (" (" + skippedDead + " link đã bị xóa trên TikTok)") : "") + "!",
        okCount > 0 ? "#00b894" : "#f39c12"
      );
      __render(code, msg, url, cur, isDL);
    };
  }

  var btnOpenCleanup = document.getElementById("ttt-btn-open-cleanup");
  if(btnOpenCleanup){
    btnOpenCleanup.onclick = function(){
      box.style.display = "none";
      window.__tttOpenCleanupModal();
    };
  }

  var btnExport = document.getElementById("ttt-btn-export");
  if(btnExport) btnExport.onclick = function(){ __tttExportFailedJson(); };

  var btnExportCookies = document.getElementById("ttt-btn-export-cookies");
  if(btnExportCookies) btnExportCookies.onclick = function(){ window.__tttExportCookies(); };

  var btnCopyAll = document.getElementById("ttt-btn-copy-all");
  if(btnCopyAll){
    btnCopyAll.onclick = function(){
      var b = this;
      var text = JSON.stringify(window.__tttFailedQueue, null, 2);
      try {
        navigator.clipboard.writeText(text).then(function(){ b.textContent = "Đã copy!"; });
      } catch(e){ prompt("Copy JSON:", text); }
    };
  }

  var btnClearShop = document.getElementById("ttt-btn-clear-shop");
  if(btnClearShop){
    btnClearShop.onclick = function(){
      window.__tttFailedQueue = window.__tttFailedQueue.filter(function(item){
        return !item.isShop && item.errorCode !== 'TIKTOK_SHOP';
      });
      __tttSaveQueue();
      __render(code, msg, url, cur, isDL);
    };
  }

  var btnClear = document.getElementById("ttt-btn-clear");
  if(btnClear){
    btnClear.onclick = function(){
      if(confirm("Xóa toàn bộ danh sách video lỗi cuối?")){
        window.__tttFailedQueue = [];
        __tttSaveQueue();
        __render(code, msg, url, cur, isDL);
      }
    };
  }

  var copyOneBtns = box.querySelectorAll(".ttt-copy-one-link");
  for(var cIdx = 0; cIdx < copyOneBtns.length; cIdx++){
    copyOneBtns[cIdx].onclick = function(){
      var u = this.getAttribute("data-url");
      var btn = this;
      try {
        navigator.clipboard.writeText(u).then(function(){ btn.textContent = "OK!"; setTimeout(function(){ btn.textContent = "Copy"; }, 1500); });
      } catch(_){ prompt("Copy link:", u); }
    };
  }

  var removeBtns = box.querySelectorAll(".ttt-remove-item");
  for(var r = 0; r < removeBtns.length; r++){
    removeBtns[r].onclick = function(){
      var idToRemove = this.getAttribute("data-id");
      window.__tttFailedQueue = window.__tttFailedQueue.filter(function(item){
        return String(item.id) !== String(idToRemove);
      });
      __tttSaveQueue();
      __render(code, msg, url, cur, isDL);
    };
  }

  __renderMiniBadge();
}

function __initBadgeWhenReady(){
  if(document.body){
    __renderMiniBadge();
  } else {
    setTimeout(__initBadgeWhenReady, 500);
  }
}
__initBadgeWhenReady();

// ==================== MÔ-ĐUN DỌN / HỦY FAVORITES & LIKES TRÊN NICK TIKTOK (ADAPTIVE + UNSTOPPABLE BACKGROUND) ====================
var __TTT_SPEED_PROFILES = {
  adaptive:  { minMs: 3200, maxMs: 5000, breakEvery: 70, breakSec: 35, label: '⚖️ Chuẩn Thích Ứng (3.2–5.0s/bài — Khuyên dùng)' },
  overnight: { minMs: 5500, maxMs: 8500, breakEvery: 60, breakSec: 45, label: '🐢 Chậm Bền Bỉ Qua Đêm (5.5–8.5s/bài — Siêu êm)' },
  fast:      { minMs: 2000, maxMs: 3200, breakEvery: 90, breakSec: 30, label: '⚡ Nhanh (2.0–3.2s/bài — Tự hãm nếu quá tốc độ)' }
};

var __tttSavedSpeed = 'adaptive';
try {
  var _sp = localStorage.getItem('ttt_cleanup_speed');
  if(_sp && __TTT_SPEED_PROFILES[_sp]) __tttSavedSpeed = _sp;
} catch(_){}

window.__tttCleanupState = {
  target: 'bookmarked',       // 'bookmarked' (Favorites) | 'likes' (Likes)
  onlyDownloaded: false,      // Mặc định DỌN TRẮNG TẤT CẢ 100% (mở lên bấm chạy luôn, không bắt chọn DB)
  batchLimit: 0,              // Mặc định 0 = KHÔNG GIỚI HẠN (Hủy hết sạch toàn bộ một mạch)
  speedProfile: __tttSavedSpeed,
  adaptiveFactor: 1.0,
  consecutiveRateLimits: 0,
  consecutiveOk: 0,
  cooldownCount: 0,
  running: false,
  probeMode: false,
  paused: false,
  stopRequested: false,
  userStopRequested: false,
  confirmStep: false,
  scanned: 0,
  removed: 0,
  skippedNotInDb: 0,
  failed: 0,
  haltedByError: false,
  statusText: 'Sẵn sàng',
  cooldownLeft: 0,
  logs: [],
  localDb: { folderName: '', bookmarked: null, likes: null },
  capturedTemplates: { collect: '', digg: '' }
};

var __tttCleanupResumeWaiters = [];
function __tttNotifyCleanupStateChange(){
  __tttWakeInterruptibleSleeps();
  if(!window.__tttCleanupState.paused || window.__tttCleanupState.stopRequested){
    var w = __tttCleanupResumeWaiters.slice();
    __tttCleanupResumeWaiters.length = 0;
    for(var i = 0; i < w.length; i++){
      try { w[i](); } catch(_){}
    }
  }
}

function __tttWaitCleanupUnpaused(){
  var st = window.__tttCleanupState;
  if(!st.paused || st.stopRequested) return Promise.resolve();
  return new Promise(function(resolve){
    __tttCleanupResumeWaiters.push(resolve);
  });
}

// Nghe mẫu URL collect/digg thực tế từ params-guard (nếu người dùng có thao tác trên trang)
try {
  var __tttGuardChan = new BroadcastChannel('myfaveTTT:params-guard');
  __tttGuardChan.addEventListener('message', function(ev){
    var u = ev && ev.data && ev.data.url;
    if(!u || typeof u !== 'string') return;
    if(u.indexOf('/api/item/collect') >= 0 || u.indexOf('/api/Action/collect') >= 0){
      window.__tttCleanupState.capturedTemplates.collect = u;
    } else if(u.indexOf('/api/commit/item/digg') >= 0){
      window.__tttCleanupState.capturedTemplates.digg = u;
    }
  });
} catch(_){}

function __tttCleanupLog(msg){
  var st = window.__tttCleanupState;
  var line = '[' + new Date().toLocaleTimeString() + '] ' + msg;
  st.logs.unshift(line);
  if(st.logs.length > 60) st.logs.length = 60;
  __tttRefreshCleanupModalProgress();
}

function __tttGetDownloadedSetForCleanup(target){
  var st = window.__tttCleanupState;
  var liveState = __tttGetState();
  var merged = new Set();
  if(target === 'bookmarked'){
    if(liveState && liveState.bookmarked && liveState.bookmarked.downloaded && liveState.bookmarked.downloaded.size > 0){
      liveState.bookmarked.downloaded.forEach(function(id){ merged.add(String(id)); });
    }
    if(st.localDb.bookmarked && st.localDb.bookmarked.size > 0){
      st.localDb.bookmarked.forEach(function(id){ merged.add(String(id)); });
    }
  } else {
    if(liveState && liveState.likes && liveState.likes.downloaded && liveState.likes.downloaded.size > 0){
      liveState.likes.downloaded.forEach(function(id){ merged.add(String(id)); });
    }
    if(st.localDb.likes && st.localDb.likes.size > 0){
      st.localDb.likes.forEach(function(id){ merged.add(String(id)); });
    }
  }
  return merged;
}

// Giải nén db_bookmarked.js / db_likes.js trực tiếp ở chế độ CHỈ ĐỌC (mode: 'read', an toàn 100% cho ổ cứng)
async function __tttDecodeGzipDbFile(appdataDir, fileName){
  try {
    var fh = await appdataDir.getFileHandle(fileName, { create: false });
    var file = await fh.getFile();
    var txt = await file.text();
    var m = txt.match(/=\s*["']([A-Za-z0-9+/=\s]+)["']/);
    if(!m || !m[1]) return new Set();
    var bin = atob(m[1].replace(/\s+/g, ''));
    var bytes = new Uint8Array(bin.length);
    for(var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    var ds = new DecompressionStream('gzip');
    var stream = new Blob([bytes]).stream().pipeThrough(ds);
    var jsonStr = await new Response(stream).text();
    var parsed = JSON.parse(jsonStr);
    var arr = (parsed && Array.isArray(parsed.downloaded)) ? parsed.downloaded : [];
    var out = new Set();
    for(var j = 0; j < arr.length; j++) out.add(String(arr[j]));
    return out;
  } catch(e){
    return new Set();
  }
}

window.__tttPickLocalDbForCleanup = async function(){
  try {
    if(!window.showDirectoryPicker){
      alert('Trình duyệt này không hỗ trợ chọn thư mục File System Access API.');
      return false;
    }
    var dir = await window.showDirectoryPicker({ mode: 'read' });
    var appdataDir = dir;
    if(dir.name !== '.appdata'){
      try {
        var dataDir = (dir.name === 'data') ? dir : await dir.getDirectoryHandle('data', { create: false });
        appdataDir = await dataDir.getDirectoryHandle('.appdata', { create: false });
      } catch(_){}
    }
    var bSet = await __tttDecodeGzipDbFile(appdataDir, 'db_bookmarked.js');
    var lSet = await __tttDecodeGzipDbFile(appdataDir, 'db_likes.js');
    var st = window.__tttCleanupState;
    st.localDb = {
      folderName: dir.name || 'Archive',
      bookmarked: bSet,
      likes: lSet
    };
    if(!st.running){
      var loadedCount = (st.target === 'bookmarked' ? bSet.size : lSet.size);
      st.statusText = '✅ Đã nạp kho "' + (dir.name || 'Archive') + '" (' + loadedCount.toLocaleString() + ' ID) — Sẵn sàng!';
    }
    __tttCleanupLog('📂 Đã nạp DB chỉ đọc từ "' + dir.name + '": ' + bSet.size + ' Favorites, ' + lSet.size + ' Likes.');
    __tttRenderCleanupModal();
    return true;
  } catch(err){
    if(err && err.name !== 'AbortError'){
      __tttCleanupLog('⚠️ Không đọc được thư mục DB: ' + (err.message || err));
    }
    return false;
  }
};

function __tttIsElementVisible(el){
  if(!el) return false;
  try {
    var st = window.getComputedStyle ? window.getComputedStyle(el) : null;
    if(st && (st.display === 'none' || st.visibility === 'hidden' || Number(st.opacity) === 0)) return false;
    var rect = (typeof el.getBoundingClientRect === 'function') ? el.getBoundingClientRect() : null;
    if(rect && rect.width > 4 && rect.height > 4) return true;
    return el.offsetParent !== null;
  } catch(_){
    return el.offsetParent !== null;
  }
}

function __tttDetectCaptchaOnPage(){
  var selectors = [
    '#captcha-verify-image',
    '.captcha_verify_container',
    '[id*="tiktok-verify"]',
    '.secsdk-captcha-wrapper',
    '#zti-idv-modal-container',
    '#zti-idv-modal-backdrop',
    '[id*="bdturing"]',
    '[class*="bdturing"]',
    'iframe[src*="captcha"]',
    'iframe[src*="verify"]'
  ];
  for(var i = 0; i < selectors.length; i++){
    var nodes = document.querySelectorAll(selectors[i]);
    for(var j = 0; j < nodes.length; j++){
      if(__tttIsElementVisible(nodes[j])) return true;
    }
  }
  return false;
}
window.__tttDetectCaptchaOnPage = __tttDetectCaptchaOnPage;

// Bắt thụ động header tt-ticket-guard-result / bdturing-verify & HTTP status cho mọi loại phản hồi (kể cả HTTP 200 body rỗng phi JSON của digg!)
var __tttActionMetaByVid = new Map();
function __tttExtractActionVidFromUrl(urlStr){
  if(!urlStr || typeof urlStr !== 'string') return '';
  try {
    var u = new URL(urlStr, location.origin);
    return String(u.searchParams.get('itemId') || u.searchParams.get('aweme_id') || '').trim();
  } catch(_){
    var m = urlStr.match(/[?&](?:itemId|aweme_id)=([^&#]+)/);
    return m ? decodeURIComponent(m[1]) : '';
  }
}

function __tttRecordActionHttpMeta(urlStr, httpStatus, tgHeader, bdturingFlag){
  var key = __tttExtractActionVidFromUrl(urlStr);
  if(__tttActionMetaByVid.size > 64){
    var oldest = __tttActionMetaByVid.keys().next().value;
    if(oldest !== undefined) __tttActionMetaByVid.delete(oldest);
  }
  var entry = {
    status: Number(httpStatus || 0),
    tg: String(tgHeader || '').trim(),
    bdturing: !!bdturingFlag,
    ts: Date.now()
  };
  if(key) __tttActionMetaByVid.set(key, entry);
  __tttActionMetaByVid.set('__latest__', entry);
}

function __tttInstallPassiveActionHeaderSniffer(){
  try {
    var curFetch = window.fetch;
    if(typeof curFetch !== 'function' || curFetch.__tttActionSniffer) return;
    var wrappedFetch = function(input, init){
      var urlStr = '';
      try {
        urlStr = (typeof input === 'string')
          ? input
          : ((input && typeof input.url === 'string')
              ? input.url
              : ((input && typeof input.href === 'string') ? input.href : ''));
      } catch(_){}
      var p = curFetch.apply(this, arguments);
      if(urlStr && (urlStr.indexOf('/api/item/collect') >= 0 || urlStr.indexOf('/api/commit/item/digg') >= 0) && p && typeof p.then === 'function'){
        p.then(function(resp){
          try {
            if(resp && resp.headers && typeof resp.headers.get === 'function'){
              var tg = String(resp.headers.get('tt-ticket-guard-result') || '').trim();
              var bd = !!(resp.headers.get('bdturing-verify') || resp.headers.get('x-tt-verify-idv-decision-conf'));
              __tttRecordActionHttpMeta(urlStr, Number(resp.status || 0), tg, bd);
            }
          } catch(_){}
        }, function(){});
      }
      return p;
    };
    wrappedFetch.__tttActionSniffer = true;
    window.fetch = wrappedFetch;
  } catch(_){}
}
__tttInstallPassiveActionHeaderSniffer();

function __tttGetCookieVal(name){
  var m = document.cookie.match(new RegExp('(?:^|;\\s*)' + name + '=([^;]*)'));
  return m ? decodeURIComponent(m[1]) : '';
}

window.__tttNativeWpHttp = null;
window.__tttNativeWpInitPromise = null;
window.__tttResetNativeWpHttp = function(){
  window.__tttNativeWpHttp = null;
  window.__tttNativeWpInitPromise = null;
};

// Nạp trực tiếp bộ HTTP Client gốc của TikTok Web (fetch@tiktok/webapp-common) + kích hoạt đủ 3 SDK bảo mật (SecSDK + Cthulhu + ZTI SecureSDK tt-ticket-guard)
async function __tttGetTikTokNativeHttp(){
  if(window.__tttNativeWpHttp) return window.__tttNativeWpHttp;
  if(window.__tttNativeWpInitPromise) return window.__tttNativeWpInitPromise;

  var chunks = window.__LOADABLE_LOADED_CHUNKS__ || window.webpackChunk_N_E || window.webpackChunktiktok_webapp;
  if(!Array.isArray(chunks) || typeof chunks.push !== 'function'){
    return null;
  }

  window.__tttNativeWpInitPromise = (async function(){
    try {
      var wpReq = null;
      chunks.push([['__myfaveTTT_wp_' + Date.now()], {}, function(req){ wpReq = req; }]);
      if(!wpReq || !wpReq.m) return null;

      var allIds = Object.keys(wpReq.m);
      var httpModId = null;
      var sdkModId = null;

      // Ưu tiên kiểm tra nhanh ID phổ biến trước (0.01ms), tự động quét chữ ký hàm nếu TikTok đổi mã bundle trong tương lai
      if(wpReq.m['345146']){
        var sFastHttp = Function.prototype.toString.call(wpReq.m['345146']);
        if(sFastHttp.indexOf('fetch@tiktok/webapp-common') >= 0 || (sFastHttp.indexOf('beforeHandleQuery') >= 0 && sFastHttp.indexOf('csrfToken') >= 0)){
          httpModId = '345146';
        }
      }
      if(wpReq.m['239034']){
        var sFastSdk = Function.prototype.toString.call(wpReq.m['239034']);
        if(sFastSdk.indexOf('_FETCH_SDK_INIT_CTHULHU') >= 0 && sFastSdk.indexOf('_FETCH_SDK_INIT_ZTI') >= 0){
          sdkModId = '239034';
        }
      }

      if(!httpModId || !sdkModId){
        for(var i = 0; i < allIds.length; i++){
          var id = allIds[i];
          var fn = wpReq.m[id];
          if(typeof fn !== 'function') continue;
          var src = Function.prototype.toString.call(fn);
          if(!httpModId && (src.indexOf('fetch@tiktok/webapp-common') >= 0 || (src.indexOf('beforeHandleQuery') >= 0 && src.indexOf('csrfToken') >= 0))){
            httpModId = id;
          }
          if(!sdkModId && src.indexOf('_FETCH_SDK_INIT_CTHULHU') >= 0 && src.indexOf('_FETCH_SDK_INIT_ZTI') >= 0){
            sdkModId = id;
          }
          if(httpModId && sdkModId) break;
        }
      }

      if(!httpModId) return null;
      var httpMod = wpReq(httpModId);
      var nativeHttp = (httpMod && httpMod.h && typeof httpMod.h.post === 'function' && typeof httpMod.h.get === 'function')
        ? httpMod.h
        : null;
      if(!nativeHttp && httpMod && typeof httpMod === 'object'){
        var expKeys = Object.keys(httpMod);
        for(var kIdx = 0; kIdx < expKeys.length; kIdx++){
          var cand = httpMod[expKeys[kIdx]];
          if(cand && typeof cand.post === 'function' && typeof cand.get === 'function'){
            nativeHttp = cand;
            break;
          }
        }
      }
      if(!nativeHttp) return null;

      // Tiền khởi tạo đầy đủ 3 SDK chữ ký bảo mật (SecSDK + Cthulhu + ZTI SecureSDK tt-ticket-guard) ngay cả khi đang đứng ở trang chủ '/'
      if(sdkModId){
        try {
          var sdkMod = wpReq(sdkModId);
          if(sdkMod && typeof sdkMod === 'object'){
            var sKeys = Object.keys(sdkMod);
            for(var sIdx = 0; sIdx < sKeys.length; sIdx++){
              var loaderObj = sdkMod[sKeys[sIdx]];
              if(loaderObj && typeof loaderObj.load === 'function'){
                try { await loaderObj.load(); } catch(_){}
              }
            }
          }
        } catch(_){}
      }

      if(!nativeHttp.appContext && typeof nativeHttp.init === 'function'){
        try { await nativeHttp.init(); } catch(_){}
      }

      // Đảm bảo lớp bắt thụ động header tt-ticket-guard-result luôn nằm ngoài cùng ngay cả sau khi SecSDK vừa quấn window.fetch
      __tttInstallPassiveActionHeaderSniffer();

      // Bọc nhẹ onJsonResponse 1 lần để đọc chính xác header tt-ticket-guard-result mà không can thiệp luồng ký
      if(nativeHttp.options && typeof nativeHttp.options.onJsonResponse === 'function' && !nativeHttp.options.__tttWrapped){
        var origOnJson = nativeHttp.options.onJsonResponse;
        nativeHttp.options.onJsonResponse = function(ctx){
          try {
            if(ctx && ctx.response && ctx.response.headers && typeof ctx.response.headers.get === 'function'){
              var rTg = String(ctx.response.headers.get('tt-ticket-guard-result') || '').trim();
              var rSt = Number(ctx.response.status || 200);
              var rBd = !!(ctx.response.headers.get('bdturing-verify') || ctx.response.headers.get('x-tt-verify-idv-decision-conf'));
              __tttRecordActionHttpMeta(ctx.response.url || '', rSt, rTg, rBd);
              if(ctx.json && typeof ctx.json === 'object'){
                ctx.json.__tttTicketGuard = rTg;
                ctx.json.__tttHttpStatus = rSt;
                ctx.json.__tttBdturing = rBd;
              }
            }
          } catch(_){}
          return origOnJson.apply(this, arguments);
        };
        nativeHttp.options.__tttWrapped = true;
      }

      // Đồng bộ mốc thời gian máy chủ tt-ticket-guard-server-ts qua providerPath '/passport/token/beat/web/' để chống lệch giờ máy tính
      if(!location.port && !window.__tttSkipTokenBeat){
        try {
          nativeHttp.isPageVisible = true;
          nativeHttp.isFocus = true;
          await nativeHttp.get('/passport/token/beat/web/', {
            query: { aid: '1459' },
            baseUrlType: 2
          });
        } catch(_){}
      }

      window.__tttNativeWpHttp = nativeHttp;
      return nativeHttp;
    } catch(_e){
      return null;
    } finally {
      window.__tttNativeWpInitPromise = null;
    }
  })();

  return window.__tttNativeWpInitPromise;
}

async function __tttEnsureUserContextReady(){
  var secUid = '';
  try {
    var nativeHttp = await __tttGetTikTokNativeHttp();
    if(nativeHttp && nativeHttp.appContext && nativeHttp.appContext.user && nativeHttp.appContext.user.secUid){
      secUid = String(nativeHttp.appContext.user.secUid);
    }
  } catch(_){}
  var intl = __tttGetInternal();
  try {
    if(intl && intl.z && intl.z.r === 'unset' && typeof intl.z.ae === 'function'){
      await intl.z.ae();
    }
  } catch(_){}
  if(!secUid){
    secUid = (intl && intl.z && intl.z.x && intl.z.x.secUid) || '';
  }
  if(!secUid){
    try {
      var uniEl = document.getElementById('__UNIVERSAL_DATA_FOR_REHYDRATION__');
      if(uniEl && uniEl.textContent){
        var uni = JSON.parse(uniEl.textContent);
        secUid = (uni && uni.__DEFAULT_SCOPE__ && uni.__DEFAULT_SCOPE__['webapp.app-context'] && uni.__DEFAULT_SCOPE__['webapp.app-context'].user && uni.__DEFAULT_SCOPE__['webapp.app-context'].user.secUid) || '';
      }
    } catch(_){}
  }
  if(!secUid && window.__$UNIVERSAL_DATA$__){
    try {
      secUid = (window.__$UNIVERSAL_DATA$__.__DEFAULT_SCOPE__['webapp.app-context'].user.secUid) || '';
    } catch(_){}
  }
  return secUid;
}

function __tttBuildSignedActionUrl(mode, vidId, authorSecUid){
  var intl = __tttGetInternal();
  var endpoint = (mode === 'bookmarked')
    ? 'https://www.tiktok.com/api/item/collect/'
    : 'https://www.tiktok.com/api/commit/item/digg/';
  var u = new URL(endpoint);
  if(location.hostname.indexOf('tiktok.com') >= 0) u.host = location.host;

  var baseParams = {};
  try {
    if(intl.Bn) Object.assign(baseParams, intl.Bn());
    if(intl.Hn) Object.assign(baseParams, intl.Hn());
  } catch(_){}
  if(!baseParams.aid) baseParams.aid = '1988';
  if(!baseParams.app_name) baseParams.app_name = 'tiktok_web';
  if(!baseParams.device_platform) baseParams.device_platform = 'web_pc';
  baseParams.from_page = (mode === 'bookmarked') ? 'video' : (baseParams.from_page || 'user');

  Object.keys(baseParams).forEach(function(k){
    if(baseParams[k] !== undefined && baseParams[k] !== null && baseParams[k] !== ''){
      u.searchParams.set(k, String(baseParams[k]));
    }
  });
  // Chỉ gắn thủ công msToken khi SecSDK chưa can thiệp để tránh nhân đôi 2 tham số msToken trên URL
  if(!window._FETCH_SDK_INIT_SECSDK){
    var msToken = __tttGetCookieVal('msToken');
    if(msToken) u.searchParams.set('msToken', msToken);
  }

  if(mode === 'bookmarked'){
    u.searchParams.delete('aweme_id');
    u.searchParams.set('itemId', String(vidId));
    u.searchParams.set('action', '2'); // 2 = ITEM_CANCEL_COLLECT (Bỏ lưu Yêu thích)
    u.searchParams.set('secUid', String(authorSecUid || ''));
  } else {
    u.searchParams.delete('itemId');
    u.searchParams.set('aweme_id', String(vidId));
    u.searchParams.set('type', '0');   // 0 = Undigg (Bỏ Thả tim)
    u.searchParams.set('channel_id', '3');
  }
  return u.toString();
}

function __tttIsAlreadyGoneCode(code){
  return code === 2054 || code === 2752 || code === 10201 || code === 10204 || code === 10215 || code === 10217 || code === 10221 || code === 10241;
}

function __tttIsCaptchaCode(code){
  return code === -1 || code === -4 || code === 10000 || code === 10113 || code === 10114;
}

function __tttIsAuthExpiredCode(code){
  return code === 10102 || code === 56009 || code === 209002;
}

function __tttShouldVerifyRemovalAt(liveCount){
  return liveCount === 1 || liveCount === 5 || (liveCount >= 10 && liveCount % 10 === 0);
}
window.__tttShouldVerifyRemovalAt = __tttShouldVerifyRemovalAt;

function __tttComputeJitteredPageDelayMs(minMs, maxMs){
  if(typeof window.__tttCleanupMinDelayOverrideMs === 'number' && window.__tttCleanupMinDelayOverrideMs >= 0){
    return window.__tttCleanupMinDelayOverrideMs;
  }
  var lo = minMs || 1100;
  var hi = maxMs || 2100;
  var base = lo + Math.floor(Math.random() * (hi - lo + 1));
  var factor = (window.__tttCleanupState && window.__tttCleanupState.adaptiveFactor) || 1.0;
  return Math.round(base * factor);
}

function __tttClassifyActionResponse(j, httpStatus, tgHeader, methodLabel, mode, nonJsonHint, bdturingFlag){
  var normStatus = Number(httpStatus || 0);
  var normTg = String(tgHeader || '').trim();
  var via = methodLabel || 'API';
  var hasBdturing = !!bdturingFlag;

  if(normStatus === 429 || normStatus === 503){
    return {
      ok: false,
      rateLimited: true,
      code: normStatus,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'HTTP ' + normStatus + ' (TikTok báo quá tốc độ tạm thời)'
    };
  }
  // Phát hiện từ chối ngầm tt-ticket-guard (ví dụ 1104) ngay cả khi body rỗng phi JSON hoặc JSON trả status_code=0 giả!
  if(normTg && normTg !== '0'){
    return {
      ok: false,
      ticketGuardFailed: true,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'Máy chủ TikTok từ chối ngầm thao tác do thiếu/lệch khóa bảo mật phiên (tt-ticket-guard-result=' + normTg + '). Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần!'
    };
  }
  if(hasBdturing){
    return {
      ok: false,
      captcha: true,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (header bdturing-verify)'
    };
  }
  if(!j || typeof j !== 'object'){
    if(__tttDetectCaptchaOnPage()){
      return {
        ok: false,
        captcha: true,
        tgCode: normTg,
        httpStatus: normStatus,
        method: via,
        reason: 'Phát hiện khung xác minh Captcha khi nhận phản hồi rỗng/phi JSON'
      };
    }
    return {
      ok: false,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: nonJsonHint || ('empty_or_non_json_http_' + normStatus)
    };
  }

  if(
    String(j.type || '').toLowerCase() === 'verify'
    || j.verify_center_decision_conf
    || j.bdturing_verify
    || (j.code !== undefined && j.code !== null && j.code !== '' && __tttIsCaptchaCode(Number(j.code)))
  ){
    var vCode = (j.code !== undefined && j.code !== null && j.code !== '') ? Number(j.code) : 10000;
    return {
      ok: false,
      captcha: true,
      code: vCode,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (code=' + vCode + ')'
    };
  }

  var rawCode = (j.status_code !== undefined) ? j.status_code : j.statusCode;
  var code = (rawCode !== undefined && rawCode !== null && rawCode !== '') ? Number(rawCode) : NaN;
  var msgTxt = String(j.status_msg || j.statusMsg || j.message || '');

  if(__tttIsAuthExpiredCode(code)){
    return {
      ok: false,
      authExpired: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'Phiên đăng nhập TikTok đã hết hạn hoặc bị đăng xuất bảo vệ (mã ' + code + (msgTxt ? ': ' + msgTxt : '') + '). Hãy tải lại trang và đăng nhập lại nick TikTok!'
    };
  }
  if(__tttIsAlreadyGoneCode(code)){
    return {
      ok: true,
      method: 'GONE',
      alreadyGone: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus
    };
  }
  if(code === 2150 || code === 2210){
    return {
      ok: false,
      rateLimited: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok giới hạn tốc độ (mã ' + code + (msgTxt ? ': ' + msgTxt : '') + ')'
    };
  }
  if(__tttIsCaptchaCode(code)){
    return {
      ok: false,
      captcha: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (code=' + code + ')'
    };
  }
  if(code === 0){
    // Trên TikTok Web (module 186035), khi gọi /api/commit/item/digg/ với type=0 (Undigg),
    // nếu j.is_digg === 0 (trùng với request type=0) nghĩa là backend từ chối ngầm (interaction_error="backend")!
    if(mode === 'likes' && j.is_digg !== undefined && j.is_digg !== null && Number(j.is_digg) === 0){
      return {
        ok: false,
        silentReject: true,
        code: 0,
        isDigg: 0,
        tgCode: normTg,
        httpStatus: normStatus,
        method: via,
        reason: 'Máy chủ TikTok từ chối ngầm thao tác Bỏ tim (status_code=0 nhưng is_digg=0 — backend silent reject)'
      };
    }
    return {
      ok: true,
      method: via,
      code: 0,
      tgCode: normTg,
      httpStatus: normStatus
    };
  }
  if(/too fast|quá nhanh|frequency|try again later|thử lại sau|ratelimit|rate limit|operated too frequently|thao tác quá nhanh/i.test(msgTxt)){
    return {
      ok: false,
      rateLimited: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok giới hạn tốc độ (mã ' + code + (msgTxt ? ': ' + msgTxt : '') + ')'
    };
  }
  if(/captcha|verify|shark/i.test(msgTxt)){
    return {
      ok: false,
      captcha: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (code=' + code + ')'
    };
  }
  return {
    ok: false,
    code: code,
    tgCode: normTg,
    httpStatus: normStatus,
    method: via,
    reason: 'api_code_' + code + ':' + msgTxt
  };
}
window.__tttClassifyActionResponse = __tttClassifyActionResponse;

function __tttWithTimeout(promise, ms, timeoutTag){
  return new Promise(function(resolve, reject){
    var done = false;
    var timer = setTimeout(function(){
      if(done) return;
      done = true;
      reject(new Error(timeoutTag || ('timeout_' + ms + 'ms')));
    }, ms);
    Promise.resolve(promise).then(function(val){
      if(done) return;
      done = true;
      clearTimeout(timer);
      resolve(val);
    }, function(err){
      if(done) return;
      done = true;
      clearTimeout(timer);
      reject(err);
    });
  });
}

// Tầng A: Hủy qua bộ HTTP Client gốc của TikTok Web (F.h.post -> tự động đính kèm đủ tt-ticket-guard-client-data + cthulhu + X-Dynosaur + X-Gnarly!)
async function __tttApiUnmarkItem(itemObj, mode){
  var vidId = String((itemObj && itemObj.id) || itemObj || '');
  var authorSecUid = (itemObj && itemObj.author && (itemObj.author.secUid || itemObj.author.sec_uid)) || '';
  if(__tttDetectCaptchaOnPage()){
    return { ok: false, captcha: true, reason: 'Phát hiện khung Captcha trên trang' };
  }
  await __tttEnsureUserContextReady();
  var nativeHttp = await __tttGetTikTokNativeHttp();

  var csrf = (nativeHttp && nativeHttp.csrfToken) || __tttGetCookieVal('tt_csrf_token') || __tttGetCookieVal('passport_csrf_token') || '';
  if(!csrf && !window.__tttCachedSwCsrfChecked){
    window.__tttCachedSwCsrfChecked = true;
    try {
      var ckRes = await __tttCallSW('GET_TIKTOK_COOKIES', {}, 5000);
      if(ckRes && ckRes.map && ckRes.map.tt_csrf_token){
        window.__tttCachedSwCsrf = ckRes.map.tt_csrf_token;
      }
    } catch(_){}
  }
  if(!csrf && window.__tttCachedSwCsrf) csrf = window.__tttCachedSwCsrf;

  // 1) Nhánh chính trên TikTok thật: Gọi đúng singleton F.h.post của TikTok Web để SecureSDK ký khóa phiên localStorage['security-sdk/s_sdk_crypt_sdk']
  if(nativeHttp){
    var endpointPath = (mode === 'bookmarked') ? '/api/item/collect/' : '/api/commit/item/digg/';
    var targetEndpoint = location.port ? (location.origin + endpointPath) : endpointPath;
    var queryObj = (mode === 'bookmarked')
      ? {
          aid: 1988,
          itemId: String(vidId),
          action: 2,
          secUid: String(authorSecUid || '')
        }
      : {
          aid: 1988,
          aweme_id: String(vidId),
          channel_id: 3,
          type: 0
        };
    var postOpts = {
      query: queryObj,
      baseUrlType: 2,
      headers: csrf ? { 'tt-csrf-token': csrf } : {}
    };
    __tttActionMetaByVid.delete(String(vidId));
    __tttActionMetaByVid.delete('__latest__');
    try {
      nativeHttp.isPageVisible = true;
      nativeHttp.isFocus = true;
      var nj = await __tttWithTimeout(nativeHttp.post(targetEndpoint, postOpts), 15000, 'native_post_timeout_15s');
      var meta = __tttActionMetaByVid.get(String(vidId)) || __tttActionMetaByVid.get('__latest__') || null;
      var nTg = (nj && typeof nj === 'object' && nj.__tttTicketGuard)
        ? String(nj.__tttTicketGuard)
        : ((meta && meta.tg) ? String(meta.tg) : '');
      var nStatus = (nj && typeof nj === 'object' && nj.__tttHttpStatus)
        ? Number(nj.__tttHttpStatus)
        : ((meta && meta.status) ? Number(meta.status) : 200);
      var nBdturing = !!((nj && typeof nj === 'object' && nj.__tttBdturing) || (meta && meta.bdturing));
      var nonJsonHint = '';
      if(typeof nj === 'string'){
        var trimmed = nj.trim();
        if(!trimmed){
          nj = null;
          nonJsonHint = 'native_empty_http_' + nStatus;
        } else {
          try {
            nj = JSON.parse(trimmed);
          } catch(_){
            nonJsonHint = 'native_non_json_http_' + nStatus + ':' + trimmed.slice(0, 60);
            nj = null;
          }
        }
      }
      var classified = __tttClassifyActionResponse(nj, nStatus, nTg, 'NATIVE_SDK', mode, nonJsonHint, nBdturing);
      classified.usedNativeHttp = true;
      return classified;
    } catch(err){
      var errMeta = __tttActionMetaByVid.get(String(vidId)) || __tttActionMetaByVid.get('__latest__') || null;
      // fetchData trong module 345146 reject đối tượng Response khi HTTP status >= 400 hoặc khi R.json() ném lỗi trên HTTP 200 body rỗng!
      if(err && typeof err.status === 'number'){
        var errTg = (err.headers && typeof err.headers.get === 'function')
          ? String(err.headers.get('tt-ticket-guard-result') || '').trim()
          : '';
        if(!errTg && errMeta && errMeta.tg) errTg = String(errMeta.tg);
        var errBd = !!(
          (err.headers && typeof err.headers.get === 'function' && (err.headers.get('bdturing-verify') || err.headers.get('x-tt-verify-idv-decision-conf')))
          || (errMeta && errMeta.bdturing)
        );
        var errJson = null;
        var errHint = 'native_http_' + err.status;
        try {
          if(!err.bodyUsed && typeof err.text === 'function'){
            var errTxt = await err.text();
            if(errTxt && errTxt.trim()){
              errJson = JSON.parse(errTxt);
            } else {
              errHint = 'native_empty_http_' + err.status;
            }
          }
        } catch(_){}
        var rejRes = __tttClassifyActionResponse(errJson, err.status, errTg, 'NATIVE_SDK', mode, errHint, errBd);
        rejRes.usedNativeHttp = true;
        return rejRes;
      }
      var nem = String((err && err.message) || err);
      if(/timeout/i.test(nem)){
        if(__tttDetectCaptchaOnPage() || (errMeta && errMeta.bdturing)){
          return {
            ok: false,
            captcha: true,
            usedNativeHttp: true,
            method: 'NATIVE_SDK',
            reason: 'TikTok đang mở khung xác minh Captcha (checkVerify) — Hãy giải Captcha rồi bấm Tiếp tục'
          };
        }
        return { ok: false, usedNativeHttp: true, method: 'NATIVE_SDK', reason: 'fetch_timeout_15s' };
      }
      if(__tttDetectCaptchaOnPage() || (errMeta && errMeta.bdturing)){
        return {
          ok: false,
          captcha: true,
          usedNativeHttp: true,
          method: 'NATIVE_SDK',
          reason: 'Phát hiện khung xác minh Captcha trên trang'
        };
      }
      if(errMeta && errMeta.status > 0){
        var metaRes = __tttClassifyActionResponse(null, errMeta.status, errMeta.tg, 'NATIVE_SDK', mode, 'native_parse_err_http_' + errMeta.status, errMeta.bdturing);
        metaRes.usedNativeHttp = true;
        return metaRes;
      }
      // Khi nativeHttp đang hoạt động, TUYỆT ĐỐI KHÔNG rơi xuống window.fetch thô (vì window.fetch thô thiếu tt-ticket-guard-client-data sẽ nhận status_code=0 giả!)
      return {
        ok: false,
        usedNativeHttp: true,
        method: 'NATIVE_SDK',
        reason: 'native_post_err:' + nem
      };
    }
  }

  // 2) Nhánh dự phòng tiêu chuẩn (chỉ dùng cho môi trường mock offline hoặc khi chunk Webpack chưa nạp)
  var url = __tttBuildSignedActionUrl(mode, vidId, authorSecUid);
  var ctrl = new AbortController();
  var timer = setTimeout(function(){ ctrl.abort(); }, 15000);
  try {
    var hdrs = {
      'Accept': 'application/json, text/plain, */*'
    };
    if(csrf){
      hdrs['tt-csrf-token'] = csrf;
    }
    var resp = await window.fetch(url, {
      method: 'POST',
      credentials: 'include',
      headers: hdrs,
      signal: ctrl.signal
    });
    if(resp.status === 429 || resp.status === 503){
      return { ok: false, rateLimited: true, code: resp.status, httpStatus: resp.status, reason: 'HTTP ' + resp.status + ' (TikTok báo quá tốc độ tạm thời)' };
    }
    var tgHeader = (resp.headers && typeof resp.headers.get === 'function')
      ? String(resp.headers.get('tt-ticket-guard-result') || '').trim()
      : '';
    var bdHeader = !!(resp.headers && typeof resp.headers.get === 'function' && (resp.headers.get('bdturing-verify') || resp.headers.get('x-tt-verify-idv-decision-conf')));
    var txt = await resp.text();
    if(!txt || !txt.trim()){
      return __tttClassifyActionResponse(null, resp.status, tgHeader, 'API', mode, 'empty_http_' + resp.status, bdHeader);
    }
    var j = null;
    try {
      j = JSON.parse(txt);
    } catch(_){
      return __tttClassifyActionResponse(null, resp.status, tgHeader, 'API', mode, 'http_' + resp.status + '_non_json:' + txt.slice(0, 60), bdHeader);
    }
    return __tttClassifyActionResponse(j, resp.status, tgHeader, 'API', mode, '', bdHeader);
  } catch(e){
    if(__tttDetectCaptchaOnPage()){
      return { ok: false, captcha: true, reason: 'Phát hiện khung xác minh Captcha trên trang' };
    }
    var em = String((e && e.message) || e);
    if(/abort|timeout/i.test(em)) return { ok: false, reason: 'fetch_timeout_15s' };
    return { ok: false, reason: em };
  } finally {
    clearTimeout(timer);
  }
}
window.__tttApiUnmarkItem = __tttApiUnmarkItem;

// Tầng B (Chỉ dùng dự phòng khi KHÔNG có nativeHttp — tuyệt đối không click mù khi nativeHttp đã hoạt động hoặc khi URL không khớp vidId!)
async function __tttUiFallbackUnmarkItem(vidId, mode){
  try {
    if(window.__tttNativeWpHttp){
      return { ok: false, reason: 'ui_fallback_disabled_when_native_http_active' };
    }
    var cardLink = document.querySelector('a[href*="/video/' + vidId + '"], a[href*="/photo/' + vidId + '"]');
    if(cardLink){
      cardLink.click();
      await window.__tttUnthrottledSleep(1400);
    }
    if(location.pathname.indexOf(String(vidId)) < 0){
      return { ok: false, reason: 'ui_card_not_in_dom' };
    }
    var sels = (mode === 'bookmarked')
      ? ['[data-e2e="browse-favorite-icon"]', '[data-e2e="favorite-icon"]', '[data-e2e="undefined-icon"]', '[data-e2e="browse-collect-icon"]', '[data-e2e*="collect-icon"]']
      : ['[data-e2e="browse-like-icon"]', '[data-e2e="like-icon"]'];

    var iconEl = null;
    for(var i = 0; i < sels.length; i++){
      var cand = document.querySelector(sels[i]);
      if(cand){ iconEl = cand; break; }
    }
    if(!iconEl) return { ok: false, reason: 'ui_button_not_found' };

    var btn = iconEl.closest('button, [role="button"]') || iconEl;
    var ariaPressed = btn.getAttribute('aria-pressed');
    if(ariaPressed === 'false'){
      return { ok: true, method: 'UI_ALREADY_OFF' };
    }
    btn.click();
    await window.__tttUnthrottledSleep(600);
    var closeBtn = document.querySelector('[data-e2e="browse-close"]');
    if(closeBtn) closeBtn.click();
    return { ok: true, method: 'UI_CLICK' };
  } catch(e){
    return { ok: false, reason: 'ui_err:' + String(e && e.message || e) };
  }
}
window.__tttUiFallbackUnmarkItem = __tttUiFallbackUnmarkItem;

// Bộ phân tích nghiêm ngặt JSON danh sách Favorites / Likes (chống tuyệt đối lỗi ép undefined -> 0 -> [] gây dương tính giả verified=true!)
function __tttParseListJsonPayload(j, httpStatus, cursor, sourceLabel){
  var curStr = String(cursor || '0');
  var stNum = Number(httpStatus || 200);
  var src = sourceLabel || 'list';
  if(!j || typeof j !== 'object'){
    return { error: src + '_non_object_http_' + stNum, items: [], hasMore: false, nextCursor: curStr };
  }

  if(
    String(j.type || '').toLowerCase() === 'verify'
    || j.verify_center_decision_conf
    || j.bdturing_verify
    || (j.code !== undefined && j.code !== null && j.code !== '' && __tttIsCaptchaCode(Number(j.code)))
  ){
    var vCode = (j.code !== undefined && j.code !== null && j.code !== '') ? Number(j.code) : 10000;
    return { captcha: true, code: vCode, items: [], hasMore: false, nextCursor: curStr };
  }

  var rawCode = (j.status_code !== undefined && j.status_code !== null && j.status_code !== '')
    ? j.status_code
    : ((j.statusCode !== undefined && j.statusCode !== null && j.statusCode !== '') ? j.statusCode : undefined);
  var hasExplicitCode = (rawCode !== undefined);
  var code = hasExplicitCode ? Number(rawCode) : NaN;

  if(hasExplicitCode && !isNaN(code)){
    if(__tttIsAuthExpiredCode(code)){
      return { authExpired: true, code: code, error: 'auth_expired_' + code, items: [], hasMore: false, nextCursor: curStr };
    }
    if(code === 2150 || code === 2210){
      return { rateLimited: true, code: code, items: [], hasMore: false, nextCursor: curStr };
    }
    if(__tttIsCaptchaCode(code)){
      return { captcha: true, code: code, items: [], hasMore: false, nextCursor: curStr };
    }
  }

  var msgTxt = String(j.status_msg || j.statusMsg || j.message || '');
  if(/captcha|verify|shark/i.test(msgTxt) && String(j.message || '').toLowerCase() !== 'error'){
    return { captcha: true, code: isNaN(code) ? 10000 : code, items: [], hasMore: false, nextCursor: curStr };
  }

  if(stNum >= 400){
    return {
      error: src + '_http_' + stNum + ((!isNaN(code) && code !== stNum) ? ('_code_' + code) : ''),
      items: [],
      hasMore: false,
      nextCursor: curStr
    };
  }
  if(!hasExplicitCode || isNaN(code) || String(j.message || '').toLowerCase() === 'error'){
    return { error: src + '_invalid_schema', items: [], hasMore: false, nextCursor: curStr };
  }
  if(code !== 0){
    return { error: src + '_status_' + code, items: [], hasMore: false, nextCursor: curStr };
  }

  var hasItemsArr = Array.isArray(j.itemList);
  var explicitEmpty = (j.hasMore === false || j.hasMore === 0 || j.has_more === false || j.has_more === 0);
  if(!hasItemsArr && !explicitEmpty){
    return { error: src + '_missing_item_list', items: [], hasMore: false, nextCursor: curStr };
  }

  var items = hasItemsArr ? j.itemList : [];
  var nextCur = String(j.cursor !== undefined && j.cursor !== null ? j.cursor : '0');
  var rawHasMore = (j.hasMore !== undefined) ? j.hasMore : j.has_more;
  var hasMore = !!rawHasMore && nextCur !== '0' && nextCur !== '-1';
  return { items: items, hasMore: hasMore, nextCursor: nextCur, source: src };
}

// Tải 1 trang danh sách Favorites hoặc Likes từ TikTok (Ưu tiên F.h.get có chữ ký needSign -> intl.B fetch -> dự phòng Signed Mobile listcollection)
async function __tttFetchTikTokListPage(mode, cursor, disableMobileFallback){
  var secUid = await __tttEnsureUserContextReady();
  var nativeHttp = await __tttGetTikTokNativeHttp();
  var listPath = (mode === 'bookmarked') ? '/api/user/collect/item_list/' : '/api/favorite/item_list/';
  var lastErr = '';

  // 1) Nhánh chính: dùng nativeHttp.get(..., { needSign: true, cache: 'no-store' }) — hoạt động ổn định 100% ngay cả từ trang chủ '/'
  if(nativeHttp){
    try {
      nativeHttp.isPageVisible = true;
      nativeHttp.isFocus = true;
      var targetListEndpoint = location.port ? (location.origin + listPath) : listPath;
      var nj = await __tttWithTimeout(
        nativeHttp.get(targetListEndpoint, {
          query: {
            aid: 1988,
            count: 16,
            cursor: String(cursor || '0'),
            secUid: secUid
          },
          baseUrlType: 2,
          needSign: true,
          cache: 'no-store'
        }),
        15000,
        'native_list_timeout_15s'
      );
      if(typeof nj === 'string' && nj.trim()){
        nj = JSON.parse(nj);
      }
      if(nj && typeof nj === 'object'){
        var nParsed = __tttParseListJsonPayload(nj, Number(nj.__tttHttpStatus || 200), cursor, 'native_web');
        if(nParsed.authExpired || nParsed.rateLimited || nParsed.captcha || !nParsed.error){
          return nParsed;
        }
        lastErr = nParsed.error;
      }
    } catch(nErr){
      if(__tttDetectCaptchaOnPage()){
        return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      if(nErr && (nErr.status === 429 || nErr.status === 503)){
        return { rateLimited: true, code: nErr.status, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      if(nErr && typeof nErr.status === 'number'){
        if(nErr.headers && typeof nErr.headers.get === 'function' && (nErr.headers.get('bdturing-verify') || nErr.headers.get('x-tt-verify-idv-decision-conf'))){
          return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
        }
        try {
          if(!nErr.bodyUsed && typeof nErr.text === 'function'){
            var nErrTxt = await nErr.text();
            if(nErrTxt && nErrTxt.trim()){
              var nErrJson = JSON.parse(nErrTxt);
              var neParsed = __tttParseListJsonPayload(nErrJson, nErr.status, cursor, 'native_list');
              if(neParsed.authExpired || neParsed.rateLimited || neParsed.captcha){
                return neParsed;
              }
            }
          }
        } catch(_){}
        lastErr = 'native_list_http_' + nErr.status;
      } else {
        lastErr = 'native_list_err';
      }
    }
  }

  // 2) Nhánh thứ cấp: intl.B + window.fetch
  var intl = __tttGetInternal();
  var apiUrl = '';
  if(intl && intl.B){
    var builder = new intl.B(mode === 'bookmarked' ? 'bookmarked' : 'likes').P(String(cursor || '0')).b(16);
    if(secUid && typeof builder.Te === 'function'){
      builder.Te(secUid);
    }
    var parsedApi = new URL(builder.y());
    if(location.hostname.indexOf('tiktok.com') >= 0) parsedApi.host = location.host;
    apiUrl = parsedApi.toString();
  } else {
    apiUrl = location.origin + listPath + '?aid=1988&app_name=tiktok_web&device_platform=web_pc&count=16&cursor=' + encodeURIComponent(String(cursor || '0')) + '&secUid=' + encodeURIComponent(secUid);
  }

  for(var att = 0; att < 2; att++){
    try {
      var resp = await window.fetch(apiUrl, { method: 'GET', credentials: 'include', cache: 'no-store' });
      if(resp.status === 429 || resp.status === 503){
        return { rateLimited: true, code: resp.status, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      if(resp.headers && typeof resp.headers.get === 'function' && (resp.headers.get('bdturing-verify') || resp.headers.get('x-tt-verify-idv-decision-conf'))){
        return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      var raw = await resp.text();
      if(!raw || !raw.trim()){
        lastErr = (!resp.ok) ? ('list_http_' + resp.status) : (lastErr || ('list_non_json_http_' + resp.status));
        if(att === 0 && resp.status >= 500) await window.__tttUnthrottledSleep(500);
        else if(!resp.ok) break;
        else if(att === 0) await window.__tttUnthrottledSleep(500);
        continue;
      }
      var j = null;
      try {
        j = JSON.parse(raw);
      } catch(_pErr){
        lastErr = (!resp.ok) ? ('list_http_' + resp.status) : ('list_parse_err_http_' + resp.status);
        if(att === 0 && resp.status >= 500) await window.__tttUnthrottledSleep(500);
        else break;
        continue;
      }
      var wParsed = __tttParseListJsonPayload(j, resp.status, cursor, 'list');
      if(wParsed.authExpired || wParsed.rateLimited || wParsed.captcha){
        return wParsed;
      }
      if(wParsed.error){
        lastErr = (!resp.ok) ? ('list_http_' + resp.status) : wParsed.error;
        if(att === 0 && resp.status >= 500){
          await window.__tttUnthrottledSleep(500);
          continue;
        }
        break;
      }
      wParsed.source = 'web';
      return wParsed;
    } catch(_e){
      if(__tttDetectCaptchaOnPage()){
        return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      lastErr = lastErr || 'list_fetch_err';
    }
  }

  // 3) Dự phòng trực tiếp từ Mobile API listcollection (luôn đọc được danh sách Favorites trên điện thoại kể cả khi Web trả rỗng)
  if(mode === 'bookmarked' && !disableMobileFallback && !window.__tttSkipMobileVerify){
    try {
      var swList = await __tttCallSW('SW_LIST_COLLECTION', {
        cursor: String(cursor || '0'),
        count: 16,
        localTestOrigin: location.port ? location.origin : ''
      }, 20000);
      if(swList && swList.success && Array.isArray(swList.items)){
        return {
          items: swList.items,
          hasMore: !!swList.hasMore,
          nextCursor: String(swList.nextCursor || '0'),
          source: 'mobile_listcollection'
        };
      }
    } catch(_){}
  }

  return { error: lastErr || 'list_unavailable', items: [], hasMore: false, nextCursor: '0' };
}
window.__tttFetchTikTokListPage = __tttFetchTikTokListPage;

// Kiểm chứng chéo với máy chủ (Web + Mobile listcollection trên điện thoại) có chống trễ đồng bộ replica 3 nhịp;
// TUYỆT ĐỐI KHÔNG trả verified=true giả khi API danh sách bị lỗi / rateLimited / captcha!
async function __tttVerifyRemovedOnServer(mode, expectedGoneId, checkCursor, checkPhoneToo){
  var cur = String(checkCursor || '0');
  var targetId = String(expectedGoneId || '');
  if(!targetId) return { verified: true };

  var fastMs = (typeof window.__tttVerifyFastRetryMs === 'number' && window.__tttVerifyFastRetryMs >= 0)
    ? window.__tttVerifyFastRetryMs
    : null;
  var waitSchedule = (fastMs !== null) ? [fastMs, fastMs, fastMs] : [500, 1100, 2000];
  var abortCheckFn = function(){ return !!(window.__tttCleanupState && window.__tttCleanupState.running && window.__tttCleanupState.stopRequested); };

  var webConfirmedGone = false;
  var phoneConfirmedGone = false;
  var lastVerifyErr = '';
  var sawCaptcha = false;
  var sawRateLimit = false;
  var sawAuthExpired = false;

  for(var retry = 0; retry < waitSchedule.length; retry++){
    await window.__tttUnthrottledSleep(waitSchedule[retry], abortCheckFn);
    if(abortCheckFn()){
      return { verified: false, aborted: true, reason: 'Đã dừng theo yêu cầu người dùng' };
    }
    var webPage = await __tttFetchTikTokListPage(mode, cur, true);
    if(webPage && webPage.authExpired){
      sawAuthExpired = true;
      lastVerifyErr = 'auth_expired_' + (webPage.code || '');
      break;
    }
    if(webPage && webPage.captcha){
      sawCaptcha = true;
      lastVerifyErr = 'captcha_' + (webPage.code || '');
      break;
    }
    if(!webPage || webPage.error || webPage.rateLimited || !Array.isArray(webPage.items)){
      if(webPage && webPage.rateLimited){
        sawRateLimit = true;
        lastVerifyErr = 'rate_limited_' + (webPage.code || '');
      } else {
        lastVerifyErr = (webPage && webPage.error) || 'web_list_unavailable';
      }
      continue;
    }
    var stillInWeb = webPage.items.some(function(x){ return x && String(x.id) === targetId; });
    if(!stillInWeb){
      webConfirmedGone = true;
      break;
    }
    if(retry === waitSchedule.length - 1){
      return {
        verified: false,
        source: 'web_list',
        reason: 'Video ' + targetId + ' vẫn còn nguyên trong danh sách trên máy chủ Web sau khi gọi API hủy'
      };
    }
  }

  // Đối chiếu với danh sách Favorites gốc trên điện thoại (aweme/v1/aweme/listcollection/):
  // - Chạy ở bài đầu tiên (checkPhoneToo && mobileCursorCompatible), HOẶC
  // - Chạy làm nguồn xác minh dự phòng khi danh sách Web bị lỗi (!webConfirmedGone)
  var numCur = Number(cur);
  var mobileCursorCompatible = (cur === '0') || (!isNaN(numCur) && numCur > 0 && numCur < 100000);
  var needPhoneCheck = (mode === 'bookmarked' && !window.__tttSkipMobileVerify && !sawAuthExpired && ((checkPhoneToo && mobileCursorCompatible) || !webConfirmedGone));
  if(needPhoneCheck){
    var mobQueryCursor = mobileCursorCompatible ? cur : '0';
    var mobCount = (cur === '0') ? 24 : 30;
    for(var mTry = 0; mTry < 2; mTry++){
      if(abortCheckFn()){
        return { verified: false, aborted: true, reason: 'Đã dừng theo yêu cầu người dùng' };
      }
      try {
        var mobPage = await __tttCallSW('SW_LIST_COLLECTION', {
          cursor: mobQueryCursor,
          count: mobCount,
          localTestOrigin: location.port ? location.origin : ''
        }, 15000);
        if(mobPage && mobPage.success && Array.isArray(mobPage.items)){
          var stillOnPhone = mobPage.items.some(function(x){ return x && String(x.id) === targetId; });
          if(!stillOnPhone){
            // Công nhận phoneConfirmedGone khi cursor tương thích (cur === '0' hoặc offset < 100000), HOẶC khi mobQueryCursor='0' trả hết toàn bộ danh sách (!mobPage.hasMore)
            if(mobileCursorCompatible || !mobPage.hasMore){
              phoneConfirmedGone = true;
            }
            break;
          }
          if(mTry === 0){
            await window.__tttUnthrottledSleep(fastMs !== null ? fastMs : 1500, abortCheckFn);
            continue;
          }
          return {
            verified: false,
            source: 'phone_listcollection',
            reason: 'Video ' + targetId + ' vẫn còn nguyên trên danh sách Favorites điện thoại (máy chủ từ chối ngầm thao tác xóa)'
          };
        } else if(mobPage && mobPage.error){
          lastVerifyErr = lastVerifyErr || String(mobPage.error);
        }
        break;
      } catch(_){
        break;
      }
    }
  }

  if(!webConfirmedGone && !phoneConfirmedGone){
    return {
      verified: false,
      verifyUnavailable: true,
      captcha: sawCaptcha || __tttDetectCaptchaOnPage(),
      rateLimited: sawRateLimit,
      authExpired: sawAuthExpired,
      source: 'verify_unavailable',
      reason: 'Không tải được danh sách hợp lệ từ máy chủ (' + (lastVerifyErr || 'list_unavailable') + ') để xác nhận video ' + targetId + ' đã xóa thật'
    };
  }

  return { verified: true, source: webConfirmedGone ? 'web_list' : 'phone_listcollection' };
}
window.__tttVerifyRemovedOnServer = __tttVerifyRemovedOnServer;

// Chẩn đoán chính xác nguyên nhân khi máy chủ trả status_code=0 nhưng bài vẫn chưa xóa khỏi danh sách:
// Phân biệt rõ lỗi khóa phiên (1104 -> đăng nhập lại) với cơ chế TikTok tạm khóa ngầm ghi Favorites trên Web (ticket-guard=0 -> chờ 24-72h)
function __tttBuildUnverifiedDiagnosis(mode, vidId, actionRes, vCheck, liveCount){
  var tg = String((actionRes && actionRes.tgCode) || '').trim();
  var via = String((actionRes && actionRes.method) || 'API');
  var httpSt = Number((actionRes && actionRes.httpStatus) || 200);
  var src = (vCheck && vCheck.source) || 'server';
  var rawReason = (vCheck && vCheck.reason) || ('Video ' + vidId + ' vẫn còn trong danh sách máy chủ');

  if(tg && tg !== '0'){
    return {
      kind: 'session_key_mismatch',
      statusText: '⚠️ Phiên đăng nhập TikTok bị lệch khóa bảo mật thao tác (tt-ticket-guard=' + tg + '). Máy chủ trả mã 0 nhưng từ chối ghi DB. Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần để làm mới khóa phiên, sau đó chạy lại!',
      logs: [
        '🛑 PHÁT HIỆN LỆCH KHÓA PHIÊN [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', tt-ticket-guard=' + tg + ', method=' + via + ')'
      ]
    };
  }

  if(tg === '0' || liveCount > 1 || via === 'NATIVE_SDK'){
    if(mode === 'bookmarked'){
      return {
        kind: 'server_antispam_write_freeze',
        statusText: '🧊 Máy chủ TikTok đang TẠM KHÓA NGẦM thao tác Bỏ lưu (Favorites) trên Web của nick này do chống spam (API trả status_code=0 & tt-ticket-guard=' + (tg || '0') + ' hợp lệ nhưng máy chủ lặng lẽ bỏ qua không ghi DB — kể cả bấm nút Bỏ lưu thủ công trên Web TikTok hiện cũng bị máy chủ phớt lờ, trong khi mục Hủy Likes ❤️ vẫn xóa bình thường). Cách xử lý: (1) Tạm nghỉ 24–72h KHÔNG chạy hay bấm Lưu/Bỏ lưu trên Web để TikTok tự gỡ khóa (hoặc bỏ lưu trực tiếp trên App điện thoại); (2) Sau đó bấm nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" bên dưới để kiểm tra an toàn — khi mở khóa lại hãy chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm".',
        logs: [
          '🛑 PHÁT HIỆN KHÓA GHI NGẦM TỪ MÁY CHỦ TIKTOK [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', status_code=0, tt-ticket-guard=' + (tg || '0') + ', method=' + via + ', bài thử #' + liveCount + ')',
          '🧊 CHẨN ĐOÁN: Khóa bảo mật trình duyệt hợp lệ 100% (KHÔNG phải lỗi đăng nhập 1104), nhưng tài khoản đang bị máy chủ TikTok tạm đóng băng ghi /api/item/collect/ trên Web sau đợt hủy số lượng lớn (tự tay bấm nút Bookmark trên Web cũng không ghi DB, còn Hủy Likes vẫn hoạt động bình thường). Hãy chờ 24–72h không gọi collect (hoặc gỡ trên App điện thoại), rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" và chạy ở nhịp Chậm Bền Bỉ.'
        ]
      };
    }
    return {
      kind: 'server_antispam_write_freeze',
      statusText: '🧊 Máy chủ TikTok đang TẠM KHÓA NGẦM thao tác Bỏ tim (Likes) trên Web của nick này do chống spam (API trả status_code=0 & tt-ticket-guard=' + (tg || '0') + ' nhưng chưa ghi DB). Hãy tạm nghỉ 24–72h không spam Likes, sau đó bấm "🔍 Kiểm tra mở khóa (Thử 1 bài)" để kiểm tra và chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm".',
      logs: [
        '🛑 PHÁT HIỆN KHÓA GHI NGẦM LIKES [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', tt-ticket-guard=' + (tg || '0') + ', method=' + via + ')'
      ]
    };
  }

  return {
    kind: 'unverified_no_sdk_header',
    statusText: '❌ Máy chủ TikTok trả status_code=0 nhưng chưa xóa thật trên điện thoại (chưa thấy header tt-ticket-guard hoặc nick đang bị tạm khóa ghi ngầm 24–72h). Hãy bấm F5 tải lại trang TikTok rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)"; nếu vẫn giữ nguyên thì tài khoản đang bị TikTok tạm đóng băng ghi trên Web 24–72h (mục Hủy Likes vẫn dùng bình thường).',
    logs: [
      '🛑 PHÁT HIỆN XÓA GIẢ [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', method=' + via + ', tt-ticket-guard=trống)'
    ]
  };
}
window.__tttBuildUnverifiedDiagnosis = __tttBuildUnverifiedDiagnosis;

async function __tttSleepInterruptible(ms){
  var st = window.__tttCleanupState;
  if(st.stopRequested) return;
  if(st.paused) await __tttWaitCleanupUnpaused();
  if(st.stopRequested) return;
  await window.__tttUnthrottledSleep(ms, function(){
    return st.stopRequested || st.paused;
  });
  if(st.paused && !st.stopRequested){
    await __tttWaitCleanupUnpaused();
  }
}

async function __tttHandleRateLimitCooldown(reasonText, targetHint){
  var st = window.__tttCleanupState;
  st.consecutiveRateLimits = (st.consecutiveRateLimits || 0) + 1;
  st.cooldownCount = (st.cooldownCount || 0) + 1;
  st.consecutiveOk = 0;
  st.adaptiveFactor = Math.min(2.5, Number(((st.adaptiveFactor || 1.0) * 1.25).toFixed(2)));

  var ladder = [90, 180, 360, 600];
  var waitSec = ladder[Math.min(ladder.length - 1, st.consecutiveRateLimits - 1)];
  if(typeof window.__tttRateLimitCooldownOverrideSec === 'number' && window.__tttRateLimitCooldownOverrideSec > 0){
    waitSec = Math.max(1, Math.round(window.__tttRateLimitCooldownOverrideSec));
  }

  __tttCleanupLog('⏳ ' + reasonText + ' -> Tự chờ nguội ' + waitSec + 's & giãn nhịp lên ' + st.adaptiveFactor + 'x rồi tự thử lại ' + targetHint + '...');
  __tttRefreshCleanupModalProgress();

  for(var cd = waitSec; cd > 0; cd--){
    if(st.stopRequested) break;
    if(st.paused) await __tttWaitCleanupUnpaused();
    if(st.stopRequested) break;
    st.cooldownLeft = cd;
    st.statusText = '⏳ Quá tốc độ — Tự chờ nguội còn ' + cd + 's (nhịp ' + st.adaptiveFactor + 'x), sẽ tự chạy tiếp ' + targetHint + '...';
    __tttRefreshCleanupModalProgress();
    await __tttSleepInterruptible(1000);
  }
  st.cooldownLeft = 0;
}

// Chế độ kiểm tra mở khóa an toàn 1-click: Chỉ thử đúng 1 bài hợp lệ (tôn trọng bộ lọc DB nếu đang bật) + đối chiếu máy chủ để kiểm tra TikTok đã gỡ khóa ghi chưa
window.__tttRunUnlockProbe = async function(){
  var st = window.__tttCleanupState;
  if(st.running) return;

  var dlSet = __tttGetDownloadedSetForCleanup(st.target);
  if(st.onlyDownloaded && dlSet.size === 0){
    st.statusText = '⚠️ Đang chọn "Tùy chọn lọc DB" nhưng chưa nạp thư mục kho! Hãy bấm "📂 Chọn kho D:\\dlvideott" trước khi thử 1 bài (hoặc chuyển sang Hủy tất cả).';
    __tttCleanupLog('⚠️ Kiểm tra 1 bài cần nạp thư mục DB khi đang bật chế độ Lọc DB.');
    __tttRenderCleanupModal();
    return;
  }

  st.running = true;
  st.probeMode = true;
  st.paused = false;
  st.stopRequested = false;
  st.userStopRequested = false;
  st.confirmStep = false;
  st.scanned = 0;
  st.removed = 0;
  st.skippedNotInDb = 0;
  st.failed = 0;
  st.cooldownLeft = 0;
  st.haltedByError = false;

  window.__tttSyncKeepAlive();
  __renderMiniBadge();

  var labelTarget = st.target === 'bookmarked' ? 'Favorites (Đã lưu)' : 'Likes (Đã tim)';
  st.statusText = '🔍 Đang kiểm tra mở khóa ' + labelTarget + ' (chỉ thử tối đa 1 bài sống, không chạy hàng loạt)...';
  __tttRenderCleanupModal();
  __tttCleanupLog('🔍 Bắt đầu Kiểm tra mở khóa (Thử 1 bài) cho ' + labelTarget + ' | Chế độ: ' + (st.onlyDownloaded ? ('Chỉ bài trong DB (' + dlSet.size + ' ID)') : 'Tất cả'));

  var cursor = '0';
  var visited = new Set();
  var maxProbePages = 15;
  var deadSkippedInProbe = 0;
  var finishedProbe = false;

  try {
    await __tttGetTikTokNativeHttp();
    for(var pIdx = 0; pIdx < maxProbePages && !st.stopRequested && !finishedProbe; pIdx++){
      if(__tttDetectCaptchaOnPage()){
        st.haltedByError = true;
        st.statusText = '🛡️ Phát hiện khung xác minh Captcha trên trang TikTok! Hãy giải Captcha trước rồi bấm Kiểm tra lại.';
        __tttCleanupLog('🛡️ Dừng kiểm tra 1 bài do đang có khung Captcha trên trang.');
        break;
      }

      var page = await __tttFetchTikTokListPage(st.target, cursor);
      if(st.stopRequested) break;
      if(page.authExpired){
        st.haltedByError = true;
        st.statusText = '⚠️ Phiên đăng nhập TikTok đã hết hạn hoặc bị đăng xuất (mã ' + page.code + '). Hãy tải lại trang và đăng nhập lại nick TikTok!';
        __tttCleanupLog('🛑 Phiên đăng nhập hết hạn khi tải danh sách kiểm tra (mã ' + page.code + ').');
        break;
      }
      if(page.captcha){
        st.haltedByError = true;
        st.statusText = '🛡️ TikTok yêu cầu xác minh Captcha khi tải danh sách (mã ' + page.code + '). Hãy giải Captcha rồi thử lại!';
        __tttCleanupLog('🛡️ Gặp Captcha khi tải danh sách kiểm tra (mã ' + page.code + ').');
        break;
      }
      if(page.rateLimited){
        st.haltedByError = true;
        st.statusText = '⏳ Máy chủ TikTok đang giới hạn tốc độ tải danh sách (mã ' + page.code + '). Hãy chờ vài phút rồi kiểm tra lại.';
        __tttCleanupLog('⏳ Giới hạn tốc độ khi tải danh sách kiểm tra (mã ' + page.code + ').');
        break;
      }
      if(page.error){
        st.haltedByError = true;
        st.statusText = '❌ Không tải được danh sách kiểm tra từ TikTok: ' + page.error + ' (Hãy bấm F5 tải lại trang TikTok rồi thử lại).';
        __tttCleanupLog('❌ Lỗi tải danh sách kiểm tra: ' + page.error);
        break;
      }

      var fresh = page.items.filter(function(it){ return it && it.id && !visited.has(String(it.id)); });
      if(fresh.length === 0){
        if(pIdx === 0 && st.scanned === 0){
          st.statusText = '✅ Danh sách ' + labelTarget + ' trên máy chủ hiện đã trống (0 bài)!';
          __tttCleanupLog('ℹ️ Danh sách ' + labelTarget + ' hiện không còn bài nào.');
        } else {
          st.statusText = 'ℹ️ Đã quét ' + st.scanned + ' bài đầu tiên nhưng không tìm thấy bài nào khớp điều kiện lọc DB để thử.';
          __tttCleanupLog('ℹ️ Không tìm thấy bài khớp DB trong ' + st.scanned + ' bài đã quét.');
        }
        break;
      }

      for(var i = 0; i < fresh.length && !st.stopRequested; i++){
        var it = fresh[i];
        var vidId = String(it.id);
        var authorName = (it.author && (it.author.uniqueId || it.author.unique_id || it.author.nickname)) || 'tiktok';
        visited.add(vidId);
        st.scanned++;

        if(st.onlyDownloaded && !dlSet.has(vidId)){
          st.skippedNotInDb++;
          __tttRefreshCleanupModalProgress();
          continue;
        }

        st.statusText = '🔍 Đang gửi thử lệnh hủy 1 bài: ' + vidId + ' (@' + authorName + ')...';
        __tttRefreshCleanupModalProgress();

        var res = await __tttApiUnmarkItem(it, st.target);
        if(st.stopRequested){
          st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
          finishedProbe = true;
          break;
        }
        if(res.authExpired){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⚠️ ' + res.reason;
          __tttCleanupLog('🛑 ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.ticketGuardFailed){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⚠️ Phiên đăng nhập TikTok bị lệch khóa bảo mật thao tác (tt-ticket-guard=' + res.tgCode + '). Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần, sau đó kiểm tra lại!';
          __tttCleanupLog('🛑 Kiểm tra 1 bài phát hiện lỗi khóa phiên: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.captcha){
          st.haltedByError = true;
          st.statusText = '🛡️ ' + res.reason + ' — Hãy giải Captcha trên trang TikTok rồi bấm Kiểm tra lại!';
          __tttCleanupLog('🛡️ Kiểm tra 1 bài gặp Captcha: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.rateLimited){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⏳ Tài khoản vẫn đang bị giới hạn tần suất trực tiếp (' + (res.reason || ('mã ' + res.code)) + '). Hãy nghỉ thêm rồi kiểm tra lại!';
          __tttCleanupLog('⏳ Kiểm tra 1 bài gặp giới hạn tốc độ: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.silentReject){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '🧊 Máy chủ TikTok vẫn đang từ chối ngầm thao tác Bỏ tim trên Web (status_code=0 nhưng is_digg=0). Hãy nghỉ 24–72h rồi kiểm tra lại!';
          __tttCleanupLog('🛑 Kiểm tra 1 bài bị từ chối ngầm Likes: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(!res.ok){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '❌ Thử hủy bài ' + vidId + ' thất bại: ' + (res.reason || 'unknown');
          __tttCleanupLog('❌ Kiểm tra 1 bài thất bại trên ' + vidId + ': ' + (res.reason || 'unknown'));
          finishedProbe = true;
          break;
        }

        if(res.alreadyGone){
          st.removed++;
          deadSkippedInProbe++;
          __tttCleanupLog('🗑️ Bài ' + vidId + ' đã bị xóa gốc trên TikTok (mã ' + (res.code || 'GONE') + ') -> Chuyển sang kiểm tra bài đang sống kế tiếp...');
          __tttRefreshCleanupModalProgress();
          if(deadSkippedInProbe >= 3){
            st.statusText = 'ℹ️ Đã dọn ' + deadSkippedInProbe + ' link video đã bị xóa sẵn trên TikTok. Bấm "🔍 Kiểm tra mở khóa (Thử 1 bài)" thêm 1 lần để kiểm tra tiếp bài đang sống.';
            finishedProbe = true;
            break;
          }
          continue;
        }

        // Đối chiếu máy chủ ngay cho bài sống duy nhất này
        st.statusText = '🔍 Đang đối chiếu máy chủ xem video ' + vidId + ' đã biến mất thật khỏi danh sách chưa...';
        __tttRefreshCleanupModalProgress();
        var vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, true);
        if(vCheck.aborted){
          st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
          finishedProbe = true;
          break;
        }
        if(vCheck.verifyUnavailable){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⚠️ Đã gửi lệnh hủy 1 bài (' + vidId + ') nhưng chưa tải lại được danh sách đối chiếu (' + vCheck.reason + '). Hãy bấm F5 tải lại trang TikTok để kiểm tra.';
          __tttCleanupLog('⚠️ Chưa xác minh được kết quả kiểm tra 1 bài: ' + vCheck.reason);
          finishedProbe = true;
          break;
        }
        if(!vCheck.verified){
          st.failed++;
          st.haltedByError = true;
          var diag = __tttBuildUnverifiedDiagnosis(st.target, vidId, res, vCheck, 1);
          st.statusText = diag.statusText;
          for(var dIdx = 0; dIdx < diag.logs.length; dIdx++){
            __tttCleanupLog(diag.logs[dIdx]);
          }
          finishedProbe = true;
          break;
        }

        st.removed++;
        st.statusText = '🟢 ĐÃ MỞ KHÓA THÀNH CÔNG! Đã thử hủy & xác minh video ' + vidId + ' (@' + authorName + ') biến mất thật khỏi máy chủ TikTok. Bạn có thể bắt đầu dọn (khuyên chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm" để bảo vệ tài khoản)!';
        __tttCleanupLog('🟢 KIỂM TRA MỞ KHÓA THÀNH CÔNG [' + (vCheck.source || 'server') + ']: Video ' + vidId + ' (@' + authorName + ') đã xóa thật 100%!');
        finishedProbe = true;
        break;
      }

      if(finishedProbe || st.stopRequested) break;
      if(page.hasMore && page.nextCursor && page.nextCursor !== cursor){
        cursor = page.nextCursor;
        await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(700, 1200));
      } else {
        st.statusText = 'ℹ️ Đã quét hết ' + st.scanned + ' bài nhưng không có bài nào nằm trong DB đã tải để thử hủy.';
        break;
      }
    }
    if(!finishedProbe && !st.haltedByError && !st.stopRequested && !st.statusText.startsWith('✅') && !st.statusText.startsWith('ℹ️') && !st.statusText.startsWith('🟢')){
      st.statusText = 'ℹ️ Đã quét ' + st.scanned + ' bài trên ' + maxProbePages + ' trang đầu nhưng chưa gặp bài khớp DB đã tải.';
    }
  } catch(err){
    st.haltedByError = true;
    st.statusText = '❌ Lỗi khi kiểm tra 1 bài: ' + String(err && err.message || err);
    __tttCleanupLog('❌ Ngoại lệ kiểm tra 1 bài: ' + String(err && err.message || err));
  } finally {
    var probeStoppedByUser = !!(st.stopRequested || st.userStopRequested);
    st.running = false;
    st.probeMode = false;
    st.paused = false;
    st.cooldownLeft = 0;
    window.__tttSyncKeepAlive();
    __tttNotifyCleanupStateChange();
    st.stopRequested = false;
    st.userStopRequested = false;
    if(probeStoppedByUser && !finishedProbe && !st.haltedByError){
      st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
    }
    __renderMiniBadge();
    __tttRenderCleanupModal();
  }
};

window.__tttRunCleanupJob = async function(){
  var st = window.__tttCleanupState;
  if(st.running) return;

  var dlSet = __tttGetDownloadedSetForCleanup(st.target);
  if(st.onlyDownloaded && dlSet.size === 0){
    __tttCleanupLog('⚠️ Chưa có dữ liệu DB đã tải! Hãy bấm "Chọn thư mục kho (D:\\dlvideott)" hoặc mở khóa "Hủy tất cả".');
    st.statusText = '⚠️ Cần chọn thư mục DB trước khi chạy (hoặc chuyển sang Hủy tất cả)';
    __tttRenderCleanupModal();
    return;
  }

  st.running = true;
  st.probeMode = false;
  st.paused = false;
  st.stopRequested = false;
  st.userStopRequested = false;
  st.confirmStep = false;
  st.scanned = 0;
  st.removed = 0;
  st.skippedNotInDb = 0;
  st.failed = 0;
  st.cooldownLeft = 0;
  st.adaptiveFactor = 1.0;
  st.consecutiveRateLimits = 0;
  st.consecutiveOk = 0;
  st.cooldownCount = 0;
  st.haltedByError = false;

  window.__tttSyncKeepAlive();
  __renderMiniBadge();

  var prof = __TTT_SPEED_PROFILES[st.speedProfile] || __TTT_SPEED_PROFILES.adaptive;
  var labelTarget = st.target === 'bookmarked' ? 'Favorites (Đã lưu)' : 'Likes (Đã tim)';
  st.statusText = 'Đang khởi tạo bộ ký bảo mật TikTok Web & quét ' + labelTarget + '...';
  __tttRenderCleanupModal();
  __tttCleanupLog('🚀 Bắt đầu dọn ' + labelTarget + ' | Chế độ: ' + (st.onlyDownloaded ? ('Chỉ bài đã tải (' + dlSet.size + ' ID trong DB)') : 'TẤT CẢ') + ' | Nhịp: ' + prof.label + ' | Kiểm chứng xóa thật (1, 5, mỗi 10 bài): BẬT');

  var readyNative = await __tttGetTikTokNativeHttp();
  if(readyNative){
    __tttCleanupLog('🔐 Đã kết nối bộ ký gốc TikTok Web (SecureSDK tt-ticket-guard + Cthulhu + SecSDK)');
  }

  var visitedIds = new Set();
  var cursor = '0';
  var removedInCurrentSweep = 0;
  var liveApiRemovedCount = 0;
  var consecutiveSilentRejects = 0;
  var consecutiveActionFailures = 0;

  try {
    while(!st.stopRequested){
      if(st.paused && !st.stopRequested){
        st.statusText = '⏸️ Đang tạm dừng (Bấm Tiếp tục để chạy tiếp)';
        __tttRefreshCleanupModalProgress();
        await __tttWaitCleanupUnpaused();
      }
      if(st.stopRequested) break;

      if(__tttDetectCaptchaOnPage()){
        st.paused = true;
        st.statusText = '🛡️ Phát hiện Captcha! Hãy giải Captcha rồi bấm Tiếp tục.';
        __tttCleanupLog('🛡️ Tạm dừng tự động do phát hiện khung Captcha trên TikTok.');
        __tttRenderCleanupModal();
        continue;
      }

      st.statusText = 'Đang tải trang danh sách ' + labelTarget + ' (cursor=' + cursor + ')...';
      __tttRefreshCleanupModalProgress();
      var page = await __tttFetchTikTokListPage(st.target, cursor);

      if(page.authExpired){
        st.haltedByError = true;
        st.stopRequested = true;
        st.statusText = '⚠️ Phiên đăng nhập TikTok đã hết hạn hoặc bị đăng xuất bảo vệ (mã ' + page.code + '). Hãy tải lại trang, đăng nhập lại nick TikTok rồi chạy lại!';
        __tttCleanupLog('🛑 DỪNG BẢO VỆ: Phiên đăng nhập hết hạn khi tải danh sách (mã ' + page.code + ').');
        break;
      }
      if(page.rateLimited){
        await __tttHandleRateLimitCooldown('TikTok giới hạn tốc độ khi tải danh sách (mã ' + page.code + ')', 'trang cursor=' + cursor);
        continue;
      }
      if(page.captcha){
        st.paused = true;
        st.statusText = '🛡️ TikTok yêu cầu xác minh Captcha — Hãy giải Captcha rồi bấm Tiếp tục!';
        __tttCleanupLog('🛡️ Gặp Captcha khi lấy danh sách (mã ' + (page.code || 10000) + ') -> Tự động tạm dừng bảo vệ nick.');
        __tttRenderCleanupModal();
        continue;
      }
      if(page.error){
        st.haltedByError = true;
        __tttCleanupLog('❌ Lỗi lấy danh sách: ' + page.error);
        st.statusText = '❌ Lỗi lấy danh sách từ TikTok: ' + page.error + ' (Hãy tải lại trang TikTok rồi thử lại)';
        break;
      }

      var freshItems = page.items.filter(function(it){ return it && it.id && !visitedIds.has(String(it.id)); });
      if(freshItems.length === 0){
        if(page.hasMore && page.nextCursor && page.nextCursor !== cursor){
          cursor = page.nextCursor;
          await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(1100, 2000));
          continue;
        }
        // Nếu vừa xóa nhiều mục trong lượt quét này, quét kiểm tra lại từ cursor='0' thêm 1 vòng sạch để không sót bài nào ở biên trang
        if(removedInCurrentSweep > 0 && cursor !== '0'){
          removedInCurrentSweep = 0;
          cursor = '0';
          await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(1400, 2400));
          continue;
        }
        break;
      }

      var removedOnThisPage = 0;
      var keptOnThisPage = 0;

      for(var i = 0; i < freshItems.length; i++){
        if(st.stopRequested) break;
        if(st.paused && !st.stopRequested){
          st.statusText = '⏸️ Đang tạm dừng';
          __tttRefreshCleanupModalProgress();
          await __tttWaitCleanupUnpaused();
        }
        if(st.stopRequested) break;

        var it = freshItems[i];
        var vidId = String(it.id);
        var authorName = (it.author && (it.author.uniqueId || it.author.unique_id || it.author.nickname)) || 'tiktok';
        visitedIds.add(vidId);
        st.scanned++;

        if(st.onlyDownloaded && !dlSet.has(vidId)){
          st.skippedNotInDb++;
          keptOnThisPage++;
          st.statusText = 'Giữ lại (chưa tải về máy): ' + vidId + ' (@' + authorName + ')';
          __tttRefreshCleanupModalProgress();
          continue;
        }

        st.statusText = 'Đang hủy #' + (st.removed + 1) + ': ' + vidId + ' (@' + authorName + ') [Nhịp ' + st.adaptiveFactor + 'x]...';
        __tttRefreshCleanupModalProgress();

        var res = await __tttApiUnmarkItem(it, st.target);
        if(st.stopRequested){
          st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
          finishedProbe = true;
          break;
        }
        if(res.authExpired){
          st.failed++;
          st.haltedByError = true;
          st.stopRequested = true;
          st.statusText = '⚠️ ' + res.reason;
          __tttCleanupLog('🛑 DỪNG BẢO VỆ: ' + res.reason);
          __tttRefreshCleanupModalProgress();
          break;
        }
        if(res.ticketGuardFailed){
          st.failed++;
          st.haltedByError = true;
          st.stopRequested = true;
          st.statusText = '⚠️ Phiên đăng nhập TikTok thiếu/lệch khóa bảo mật thao tác (tt-ticket-guard=' + res.tgCode + '). Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần, sau đó chạy lại là xóa thật 100%!';
          __tttCleanupLog('🛑 DỪNG BẢO VỆ: ' + res.reason);
          __tttRefreshCleanupModalProgress();
          break;
        }

        // TUYỆT ĐỐI KHÔNG click mù DOM khi nativeHttp đang hoạt động (tránh tự bật lại Bookmark/Tim hoặc che giấu lỗi từ chối của API!)
        var nativeActive = !!(readyNative || window.__tttNativeWpHttp || res.usedNativeHttp);
        if(!nativeActive && !res.ok && !res.captcha && !res.rateLimited && !res.silentReject){
          var uiRes = await __tttUiFallbackUnmarkItem(vidId, st.target);
          if(uiRes.ok) res = uiRes;
        }

        if(res.rateLimited){
          await __tttHandleRateLimitCooldown(res.reason || 'TikTok báo quá tốc độ', 'video ' + vidId);
          visitedIds.delete(vidId);
          st.scanned = Math.max(0, st.scanned - 1);
          i--;
          continue;
        }

        if(res.captcha){
          visitedIds.delete(vidId);
          st.scanned = Math.max(0, st.scanned - 1);
          st.paused = true;
          st.statusText = '🛡️ ' + res.reason + ' — Đã tự tạm dừng chờ giải Captcha! Hãy giải Captcha rồi bấm Tiếp tục chạy.';
          __tttCleanupLog('🛡️ ' + res.reason + ' -> Đã tạm dừng tại video ' + vidId);
          __tttRenderCleanupModal();
          await __tttWaitCleanupUnpaused();
          if(st.stopRequested) break;
          i--;
          continue;
        }

        if(res.silentReject){
          consecutiveSilentRejects++;
          st.failed++;
          keptOnThisPage++;
          __tttCleanupLog('🛑 Máy chủ từ chối ngầm Bỏ tim ' + vidId + ' (@' + authorName + '): ' + res.reason);
          if(st.removed === 0 || consecutiveSilentRejects >= 2){
            st.haltedByError = true;
            st.stopRequested = true;
            st.statusText = '🧊 Máy chủ TikTok đang TẠM KHÓA NGẦM thao tác Bỏ tim (Likes) trên Web của nick này (API trả status_code=0 nhưng is_digg=0 — từ chối ghi DB). Hãy tạm nghỉ 24–72h rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" và chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm".';
            __tttRefreshCleanupModalProgress();
            break;
          }
          __tttRefreshCleanupModalProgress();
          continue;
        }

        if(res.ok){
          consecutiveSilentRejects = 0;
          consecutiveActionFailures = 0;
          // Kiểm chứng chéo thực tế với máy chủ tại bài #1, #5 và mỗi 10 bài (1, 5, 10, 20, 30...) để dừng sớm nếu TikTok kích hoạt khóa ngầm giữa chừng!
          if(!res.alreadyGone){
            liveApiRemovedCount++;
            if(__tttShouldVerifyRemovalAt(liveApiRemovedCount)){
              st.statusText = '🔍 Đang đối chiếu máy chủ xác nhận video ' + vidId + ' (mốc #' + liveApiRemovedCount + ') đã xóa thật...';
              __tttRefreshCleanupModalProgress();
              var vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, liveApiRemovedCount === 1);
              var verifyRateRetried = false;
              while(!st.stopRequested && vCheck && vCheck.verifyUnavailable && (vCheck.captcha || (vCheck.rateLimited && !verifyRateRetried))){
                if(vCheck.captcha){
                  st.paused = true;
                  st.statusText = '🛡️ TikTok yêu cầu xác minh Captcha khi đối chiếu danh sách — Hãy giải Captcha rồi bấm Tiếp tục chạy!';
                  __tttCleanupLog('🛡️ Tạm dừng chờ giải Captcha khi đối chiếu video ' + vidId);
                  __tttRenderCleanupModal();
                  await __tttWaitCleanupUnpaused();
                  if(st.stopRequested) break;
                  st.statusText = '🔍 Đang đối chiếu lại máy chủ xác nhận video ' + vidId + ' (mốc #' + liveApiRemovedCount + ') sau khi giải Captcha...';
                  __tttRefreshCleanupModalProgress();
                  vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, liveApiRemovedCount === 1);
                } else {
                  verifyRateRetried = true;
                  await __tttHandleRateLimitCooldown('Giới hạn tốc độ khi đối chiếu máy chủ', 'xác minh video ' + vidId);
                  if(st.stopRequested) break;
                  vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, liveApiRemovedCount === 1);
                }
              }
              if(st.stopRequested || (vCheck && vCheck.aborted)){
                break;
              }
              if(vCheck.verifyUnavailable){
                st.failed++;
                st.haltedByError = true;
                st.stopRequested = true;
                st.statusText = vCheck.authExpired
                  ? '⚠️ Phiên đăng nhập TikTok đã hết hạn khi đối chiếu máy chủ. Hãy tải lại trang, đăng nhập lại rồi thử lại!'
                  : ('⚠️ Đã dừng bảo vệ tại mốc #' + liveApiRemovedCount + ': ' + vCheck.reason + '. Hãy bấm F5 tải lại trang TikTok rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" để kiểm tra an toàn (không cộng đếm ảo)!');
                __tttCleanupLog('🛑 DỪNG BẢO VỆ (không xác minh được danh sách): ' + vCheck.reason);
                __tttRefreshCleanupModalProgress();
                break;
              }
              if(!vCheck.verified){
                st.failed++;
                st.haltedByError = true;
                st.stopRequested = true;
                var diagInfo = __tttBuildUnverifiedDiagnosis(st.target, vidId, res, vCheck, liveApiRemovedCount);
                st.statusText = diagInfo.statusText;
                for(var dlIdx = 0; dlIdx < diagInfo.logs.length; dlIdx++){
                  __tttCleanupLog(diagInfo.logs[dlIdx]);
                }
                __tttRefreshCleanupModalProgress();
                break;
              }
              __tttCleanupLog('✔️ Đã xác minh máy chủ (mốc #' + liveApiRemovedCount + '): video ' + vidId + ' đã biến mất thật khỏi danh sách!');
            }
          }

          st.removed++;
          removedInCurrentSweep++;
          removedOnThisPage++;
          st.consecutiveOk = (st.consecutiveOk || 0) + 1;
          if(st.consecutiveOk >= 5){
            st.consecutiveRateLimits = 0;
          }
          if(st.consecutiveOk >= 25 && st.adaptiveFactor > 1.0){
            st.adaptiveFactor = Math.max(1.0, Number((st.adaptiveFactor * 0.9).toFixed(2)));
            st.consecutiveOk = 0;
          }
          __tttCleanupLog((res.alreadyGone ? '🗑️ Đã xóa sẵn trên TikTok [' : '✅ Đã hủy [') + res.method + '] ' + vidId + ' (@' + authorName + ')');
          __renderMiniBadge();
        } else {
          consecutiveActionFailures++;
          st.failed++;
          keptOnThisPage++;
          __tttCleanupLog('❌ Không hủy được ' + vidId + ' (@' + authorName + '): ' + (res.reason || 'unknown'));
          if(consecutiveActionFailures >= 5){
            st.haltedByError = true;
            st.stopRequested = true;
            st.statusText = '🛑 Đã dừng bảo vệ tài khoản sau ' + consecutiveActionFailures + ' lỗi liên tiếp (' + (res.reason || 'unknown') + '). Hãy kiểm tra mạng hoặc bấm F5 tải lại trang TikTok rồi thử lại!';
            __tttCleanupLog('🛑 DỪNG BẢO VỆ: Gặp ' + consecutiveActionFailures + ' lỗi hủy liên tiếp (' + (res.reason || 'unknown') + ').');
            __tttRefreshCleanupModalProgress();
            break;
          }
        }
        __tttRefreshCleanupModalProgress();

        if(st.batchLimit > 0 && st.removed >= st.batchLimit){
          st.statusText = '🎉 Đã đạt giới hạn đợt (' + st.removed + '/' + st.batchLimit + ' bài)!';
          __tttCleanupLog('🎉 Hoàn thành đúng giới hạn đợt: ' + st.removed + ' bài.');
          st.stopRequested = true;
          break;
        }

        var curProf = __TTT_SPEED_PROFILES[st.speedProfile] || __TTT_SPEED_PROFILES.adaptive;
        if(st.removed > 0 && st.removed % curProf.breakEvery === 0 && !st.stopRequested){
          var brkSec = Math.round(curProf.breakSec * (st.adaptiveFactor || 1.0));
          for(var cd = brkSec; cd > 0; cd--){
            if(st.stopRequested) break;
            if(st.paused) await __tttWaitCleanupUnpaused();
            if(st.stopRequested) break;
            st.cooldownLeft = cd;
            st.statusText = '☕ Nghỉ bảo vệ nick sau ' + curProf.breakEvery + ' bài... còn ' + cd + 's';
            __tttRefreshCleanupModalProgress();
            await __tttSleepInterruptible(1000);
          }
          st.cooldownLeft = 0;
        } else {
          var baseDelay = curProf.minMs + Math.floor(Math.random() * (curProf.maxMs - curProf.minMs + 1));
          var actualDelay = Math.round(baseDelay * (st.adaptiveFactor || 1.0));
          if(res.alreadyGone) actualDelay = Math.min(actualDelay, 800);
          if(typeof window.__tttCleanupMinDelayOverrideMs === 'number' && window.__tttCleanupMinDelayOverrideMs >= 0){
            actualDelay = window.__tttCleanupMinDelayOverrideMs;
          }
          await __tttSleepInterruptible(actualDelay);
        }
      }

      if(st.stopRequested) break;
      var pageDelay = __tttComputeJitteredPageDelayMs(1100, 2100);
      // Khi toàn bộ bài trên trang đầu (cursor='0') đã bị xóa hết, các bài kế tiếp tự dồn lên cursor='0' -> giữ nguyên cursor='0' để không nhảy cóc bỏ sót bài!
      if(cursor === '0' && removedOnThisPage > 0 && keptOnThisPage === 0){
        cursor = '0';
        await __tttSleepInterruptible(pageDelay);
      } else if(page.hasMore && page.nextCursor){
        var numNext = Number(page.nextCursor);
        if(!isNaN(numNext) && numNext > 0 && numNext < 100000000 && removedOnThisPage > 0){
          cursor = String(Math.max(0, numNext - removedOnThisPage));
        } else {
          cursor = page.nextCursor;
        }
        await __tttSleepInterruptible(pageDelay);
      } else if(removedInCurrentSweep > 0 && cursor !== '0'){
        removedInCurrentSweep = 0;
        cursor = '0';
        await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(1400, 2400));
      } else {
        break;
      }
    }
  } catch(err){
    st.haltedByError = true;
    __tttCleanupLog('❌ Lỗi ngoại lệ: ' + String(err && err.message || err));
    st.statusText = 'Dừng do lỗi: ' + String(err && err.message || err);
  } finally {
    var batchStoppedByUser = !!st.userStopRequested;
    st.running = false;
    st.probeMode = false;
    st.paused = false;
    st.cooldownLeft = 0;
    window.__tttSyncKeepAlive();
    __tttNotifyCleanupStateChange();
    st.stopRequested = false;
    st.userStopRequested = false;
    __renderMiniBadge();
    if(
      !st.haltedByError
      && !st.statusText.startsWith('🎉')
      && !st.statusText.startsWith('Dừng do lỗi')
      && !st.statusText.startsWith('❌')
      && !st.statusText.startsWith('🛑')
      && !st.statusText.startsWith('⚠️')
      && !st.statusText.startsWith('🧊')
      && !st.statusText.startsWith('🛡️')
    ){
      if(batchStoppedByUser){
        st.statusText = '⏹️ Đã dừng theo yêu cầu! Đã hủy thật: ' + st.removed + ' | Giữ lại: ' + st.skippedNotInDb + ' | Lỗi: ' + st.failed;
      } else {
        st.statusText = '✅ Hoàn tất! Đã hủy thật: ' + st.removed + ' | Giữ lại: ' + st.skippedNotInDb + ' | Lỗi: ' + st.failed + (st.cooldownCount > 0 ? (' | Tự vượt quá tốc độ: ' + st.cooldownCount + ' lần') : '');
      }
    }
    __tttCleanupLog('🏁 Kết thúc phiên dọn: Đã hủy thật=' + st.removed + ', Giữ lại=' + st.skippedNotInDb + ', Lỗi=' + st.failed + ', Lần tự chờ nguội=' + st.cooldownCount);
    __tttRenderCleanupModal();
  }
};

function __tttResolveStatusTextColor(txt){
  var s = String(txt || '');
  if(s.startsWith('❌') || s.startsWith('🛑') || s.startsWith('Dừng do lỗi')) return '#ff6b81';
  if(s.startsWith('🧊') || s.startsWith('⚠️') || s.startsWith('⏳') || s.startsWith('🛡️')) return '#ffa502';
  if(s.startsWith('🟢') || s.startsWith('✅') || s.startsWith('🎉')) return '#2ed573';
  return '#70a1ff';
}

function __tttRefreshCleanupModalProgress(){
  var stEl = document.getElementById('ttt-cl-status');
  if(stEl){
    stEl.textContent = window.__tttCleanupState.statusText;
    stEl.style.color = __tttResolveStatusTextColor(window.__tttCleanupState.statusText);
  }
  var numScan = document.getElementById('ttt-cl-scanned');
  if(numScan) numScan.textContent = String(window.__tttCleanupState.scanned);
  var numRem = document.getElementById('ttt-cl-removed');
  if(numRem) numRem.textContent = String(window.__tttCleanupState.removed);
  var numSkip = document.getElementById('ttt-cl-skipped');
  if(numSkip) numSkip.textContent = String(window.__tttCleanupState.skippedNotInDb);
  var numFail = document.getElementById('ttt-cl-failed');
  if(numFail) numFail.textContent = String(window.__tttCleanupState.failed);
  var kaBar = document.getElementById('ttt-cl-keepalive-bar');
  if(kaBar){
    var st = window.__tttCleanupState;
    kaBar.innerHTML = st.running
      ? ('🟢 <b>Chạy ngầm chống đóng băng tab: ĐANG BẬT</b> (Chuyển tab / thu nhỏ thoải mái) | Nhịp: <b>' + st.adaptiveFactor + 'x</b>' + (st.cooldownCount > 0 ? (' | Tự vượt quá tốc độ: <b>' + st.cooldownCount + '</b> lần') : ''))
      : '🛡️ Đã tích hợp chống ngủ đông tab, đối chiếu xóa thật (mốc 1, 5, mỗi 10 bài) & tự chờ nguội (2150 / 2210 / 429)';
  }
  var logBox = document.getElementById('ttt-cl-logs');
  if(logBox){
    logBox.textContent = window.__tttCleanupState.logs.join('\n') || 'Chưa có nhật ký hoạt động.';
  }
}

function __tttRenderCleanupModal(){
  var modal = document.getElementById('myfaveTTT-cleanup-modal');
  if(!modal){
    modal = document.createElement('div');
    modal.id = 'myfaveTTT-cleanup-modal';
    modal.style.cssText = 'position:fixed;top:12px;right:405px;z-index:2147483647;width:460px;max-width:calc(100vw - 30px);font-family:system-ui,-apple-system,sans-serif;color:#161823;';
    document.body.appendChild(modal);
  }
  if(window.innerWidth < 900){
    modal.style.right = '15px';
  } else {
    var asideEl = document.getElementById('myfaveTTT-container');
    modal.style.right = (asideEl && asideEl.offsetWidth > 100) ? '402px' : '20px';
  }
  modal.style.display = 'block';

  var st = window.__tttCleanupState;
  var dlSet = __tttGetDownloadedSetForCleanup(st.target);
  var targetLabel = st.target === 'bookmarked' ? '⭐ Favorites (Video đã lưu)' : '❤️ Likes (Video đã thả tim)';
  var dbSourceName = ( __tttGetRootDir() && __tttGetRootDir().name ) || st.localDb.folderName || '';
  var stColor = __tttResolveStatusTextColor(st.statusText);

  modal.innerHTML = '<div style="background:#1e1e2e;color:#f1f2f6;border:1px solid #ff6b81;border-radius:12px;padding:13px 14px;box-shadow:0 12px 38px rgba(0,0,0,0.55);max-height:calc(100vh - 24px);overflow-y:auto;box-sizing:border-box;">'
    + '<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:8px;border-bottom:1px solid #33354d;margin-bottom:9px;">'
    + '<div style="font-weight:700;font-size:14px;color:#ff6b81;">🧹 DỌN FAVORITES / LIKES TRÊN NICK TIKTOK</div>'
    + '<button id="ttt-cl-close" style="border:none;background:none;color:#aaa;font-size:18px;cursor:pointer;padding:0 4px;">✕</button>'
    + '</div>'

    // Chọn danh mục: Favorites vs Likes
    + '<div style="display:flex;gap:8px;margin-bottom:8px;">'
    + '<button id="ttt-cl-tab-fav" ' + (st.running ? 'disabled' : '') + ' style="flex:1;padding:8px;border-radius:7px;border:1px solid ' + (st.target === 'bookmarked' ? '#f1c40f' : '#3d3d5c') + ';background:' + (st.target === 'bookmarked' ? '#3a3318' : '#2a2a3d') + ';color:#fff;font-weight:700;font-size:12px;cursor:pointer;">⭐ Hủy Favorites (Đã lưu)</button>'
    + '<button id="ttt-cl-tab-like" ' + (st.running ? 'disabled' : '') + ' style="flex:1;padding:8px;border-radius:7px;border:1px solid ' + (st.target === 'likes' ? '#ff4757' : '#3d3d5c') + ';background:' + (st.target === 'likes' ? '#3b1c24' : '#2a2a3d') + ';color:#fff;font-weight:700;font-size:12px;cursor:pointer;">❤️ Hủy Likes (Đã tim)</button>'
    + '</div>'

    // Khối chọn chế độ phạm vi (Mặc định: Dọn trắng TẤT CẢ 100%)
    + '<div style="background:#26263a;border:1px solid #39395a;border-radius:8px;padding:10px;margin-bottom:9px;font-size:12px;">'
    + '<label style="display:flex;align-items:center;gap:7px;cursor:pointer;margin-bottom:6px;">'
    + '<input type="radio" name="ttt-cl-scope" id="ttt-cl-scope-all" ' + (!st.onlyDownloaded ? 'checked' : '') + ' ' + (st.running ? 'disabled' : '') + ' />'
    + '<span style="color:#ff9f43;">🔥 <b>Mặc định: Hủy sạch TẤT CẢ 100% trên TikTok</b> (Không cần chọn DB)</span>'
    + '</label>'
    + '<label style="display:flex;align-items:center;gap:7px;cursor:pointer;margin-bottom:6px;">'
    + '<input type="radio" name="ttt-cl-scope" id="ttt-cl-scope-safe" ' + (st.onlyDownloaded ? 'checked' : '') + ' ' + (st.running ? 'disabled' : '') + ' />'
    + '<span>🔒 <b>Tùy chọn lọc DB:</b> Chỉ hủy bài ĐÃ TẢI trong DB máy tính (' + dlSet.size.toLocaleString() + ' ID)</span>'
    + '</label>'
    + (st.onlyDownloaded
        ? ('<div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px;padding-top:6px;border-top:1px dashed #3d3d5c;">'
           + '<span>📦 Đã nạp: <b style="color:#2ed573;">' + dlSet.size.toLocaleString() + '</b> ID ' + (dbSourceName ? ('(' + __esc(dbSourceName) + ')') : '(chưa kết nối)') + '</span>'
           + '<button id="ttt-cl-pick-db" ' + (st.running ? 'disabled' : '') + ' style="padding:4px 8px;background:#0984e3;color:#fff;border:none;border-radius:5px;font-size:11px;font-weight:600;cursor:pointer;">📂 Chọn kho D:\\dlvideott</button>'
           + '</div>')
        : '')
    + '<div style="font-size:10.5px;color:#a4b0be;margin-top:5px;">💡 Dữ liệu video & lịch sử DB trên ổ cứng máy tính luôn được giữ nguyên 100%.</div>'
    + '</div>'

    // Chọn giới hạn mỗi đợt (Mặc định: TẤT CẢ KHÔNG GIỚI HẠN)
    + '<div style="display:flex;align-items:center;justify-content:space-between;background:#26263a;border-radius:8px;padding:7px 10px;margin-bottom:7px;font-size:12px;">'
    + '<span>♾️ Số lượng hủy:</span>'
    + '<select id="ttt-cl-limit" ' + (st.running ? 'disabled' : '') + ' style="background:#161622;color:#2ed573;font-weight:600;border:1px solid #555;border-radius:5px;padding:4px 8px;font-size:11.5px;">'
    + '<option value="0" ' + (st.batchLimit === 0 ? 'selected' : '') + '>Tất cả — Không giới hạn (Hủy hết sạch một mạch)</option>'
    + '<option value="500" ' + (st.batchLimit === 500 ? 'selected' : '') + '>500 bài</option>'
    + '<option value="1000" ' + (st.batchLimit === 1000 ? 'selected' : '') + '>1.000 bài</option>'
    + '</select>'
    + '</div>'

    // Chọn nhịp tốc độ chống giới hạn tần suất (Mặc định: Chuẩn Thích Ứng)
    + '<div style="display:flex;align-items:center;justify-content:space-between;background:#26263a;border-radius:8px;padding:7px 10px;margin-bottom:8px;font-size:12px;gap:8px;">'
    + '<span style="white-space:nowrap;">⏱️ Nhịp tốc độ:</span>'
    + '<select id="ttt-cl-speed" ' + (st.running ? 'disabled' : '') + ' style="flex:1;background:#161622;color:#70a1ff;font-weight:600;border:1px solid #555;border-radius:5px;padding:4px 6px;font-size:11.5px;">'
    + '<option value="adaptive" ' + (st.speedProfile === 'adaptive' ? 'selected' : '') + '>' + __esc(__TTT_SPEED_PROFILES.adaptive.label) + '</option>'
    + '<option value="overnight" ' + (st.speedProfile === 'overnight' ? 'selected' : '') + '>' + __esc(__TTT_SPEED_PROFILES.overnight.label) + '</option>'
    + '<option value="fast" ' + (st.speedProfile === 'fast' ? 'selected' : '') + '>' + __esc(__TTT_SPEED_PROFILES.fast.label) + '</option>'
    + '</select>'
    + '</div>'

    // Thanh trạng thái Chạy ngầm & Chống quá tốc độ
    + '<div id="ttt-cl-keepalive-bar" style="background:' + (st.running ? '#143026' : '#1f2438') + ';border:1px solid ' + (st.running ? '#2ed573' : '#3742fa') + ';color:' + (st.running ? '#7bed9f' : '#a4b0be') + ';border-radius:7px;padding:6px 9px;margin-bottom:9px;font-size:11px;line-height:1.4;">'
    + (st.running
        ? ('🟢 <b>Chạy ngầm chống đóng băng tab: ĐANG BẬT</b> (Chuyển tab / thu nhỏ thoải mái) | Nhịp: <b>' + st.adaptiveFactor + 'x</b>' + (st.cooldownCount > 0 ? (' | Tự vượt quá tốc độ: <b>' + st.cooldownCount + '</b> lần') : ''))
        : '🛡️ Đã tích hợp chống ngủ đông tab, đối chiếu xóa thật (mốc 1, 5, mỗi 10 bài) & tự chờ nguội (2150 / 2210 / 429)')
    + '</div>'

    // Bảng thống kê tiến độ trực tiếp (hiển thị trọn vẹn nhiều dòng, không cắt cụt ellipsis!)
    + '<div style="background:#151521;border:1px solid #2f3542;border-radius:8px;padding:9px 10px;margin-bottom:9px;">'
    + '<div id="ttt-cl-status" style="font-size:12px;font-weight:600;color:' + stColor + ';margin-bottom:8px;white-space:normal;word-break:break-word;line-height:1.45;max-height:118px;overflow-y:auto;">' + __esc(st.statusText) + '</div>'
    + '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;text-align:center;font-size:11px;">'
    + '<div style="background:#222236;padding:5px;border-radius:5px;">Đã quét<br><b id="ttt-cl-scanned" style="font-size:14px;color:#fff;">' + st.scanned + '</b></div>'
    + '<div style="background:#1b3326;padding:5px;border-radius:5px;">Đã hủy<br><b id="ttt-cl-removed" style="font-size:14px;color:#2ed573;">' + st.removed + '</b></div>'
    + '<div style="background:#2c2c44;padding:5px;border-radius:5px;">Giữ lại<br><b id="ttt-cl-skipped" style="font-size:14px;color:#ffa502;">' + st.skippedNotInDb + '</b></div>'
    + '<div style="background:#3a1c24;padding:5px;border-radius:5px;">Lỗi<br><b id="ttt-cl-failed" style="font-size:14px;color:#ff4757;">' + st.failed + '</b></div>'
    + '</div>'
    + '</div>'

    // Nhật ký chi tiết mở rộng dễ đọc
    + '<pre id="ttt-cl-logs" style="background:#11111b;color:#ced6e0;border:1px solid #2a2a3c;border-radius:6px;padding:8px;height:132px;overflow-y:auto;font-size:10.5px;line-height:1.42;word-break:break-word;margin:0 0 10px 0;white-space:pre-wrap;font-family:Consolas,monospace;">'
    + __esc(st.logs.join('\n') || 'Chưa có nhật ký hoạt động.')
    + '</pre>'

    // Khu vực nút hành động, Kiểm tra mở khóa 1 bài & Xác nhận 2 bước
    + (st.running
        ? (st.probeMode
            ? ('<div style="display:flex;gap:8px;">'
               + '<button id="ttt-cl-stop" style="flex:1;padding:9px;background:#ff4757;color:#fff;border:none;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;">⏹️ Hủy kiểm tra 1 bài</button>'
               + '</div>')
            : ('<div style="display:flex;gap:8px;">'
               + '<button id="ttt-cl-pause" style="flex:1;padding:9px;background:' + (st.paused ? '#2ed573' : '#ffa502') + ';color:#111;border:none;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;">' + (st.paused ? '▶️ Tiếp tục chạy' : '⏸️ Tạm dừng') + '</button>'
               + '<button id="ttt-cl-stop" style="flex:1;padding:9px;background:#ff4757;color:#fff;border:none;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;">⏹️ Dừng hẳn</button>'
               + '</div>'))
        : (st.confirmStep
            ? ('<div style="background:#3b1c24;border:1px solid #ff4757;border-radius:8px;padding:10px;">'
               + '<div style="font-size:12px;font-weight:700;color:#ff6b81;margin-bottom:6px;">⚠️ XÁC NHẬN LẦN 2 TRƯỚC KHI CHẠY:</div>'
               + '<div style="font-size:11.5px;margin-bottom:8px;line-height:1.45;">Bạn sắp gỡ <b>' + targetLabel + '</b> trên tài khoản TikTok '
               + (st.onlyDownloaded ? ('(chỉ các bài nằm trong <b>' + dlSet.size.toLocaleString() + '</b> ID đã tải)') : '(<b style="color:#ff4757;">TOÀN BỘ KỂ CẢ BÀI CHƯA TẢI!</b>)')
               + ', tối đa <b>' + (st.batchLimit || 'Tất cả') + '</b> bài.</div>'
               + '<div style="display:flex;gap:8px;">'
               + '<button id="ttt-cl-confirm-yes" style="flex:1;padding:8px;background:#ff4757;color:#fff;border:none;border-radius:6px;font-weight:700;font-size:12px;cursor:pointer;">✅ Đồng ý, Bắt đầu Hủy</button>'
               + '<button id="ttt-cl-confirm-no" style="padding:8px 14px;background:#57606f;color:#fff;border:none;border-radius:6px;font-weight:600;font-size:12px;cursor:pointer;">Quay lại</button>'
               + '</div></div>')
            : ('<div style="display:flex;flex-direction:column;gap:7px;">'
               + '<button id="ttt-cl-probe" style="width:100%;padding:8px 10px;background:#1e3799;border:1px solid #4a69bd;color:#fff;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;" title="Chỉ thử hủy đúng 1 bài và đối chiếu máy chủ để kiểm tra TikTok đã mở khóa ghi chưa (không chạy hàng loạt)">🔍 Kiểm tra mở khóa (Thử 1 bài)</button>'
               + '<button id="ttt-cl-start" style="width:100%;padding:10px;background:linear-gradient(90deg,#ff4757,#ff6b81);color:#fff;border:none;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer;">🧹 Chuẩn bị Hủy ' + targetLabel + ' (Qua bước xác nhận)</button>'
               + '</div>')))
    + '</div>';

  var btnClose = document.getElementById('ttt-cl-close');
  if(btnClose) btnClose.onclick = function(){ modal.style.display = 'none'; };

  var btnTabFav = document.getElementById('ttt-cl-tab-fav');
  if(btnTabFav){
    btnTabFav.onclick = function(){
      if(!st.running){
        if(st.target !== 'bookmarked') st.statusText = 'Sẵn sàng (Favorites)';
        st.target = 'bookmarked';
        st.confirmStep = false;
        __tttRenderCleanupModal();
      }
    };
  }

  var btnTabLike = document.getElementById('ttt-cl-tab-like');
  if(btnTabLike){
    btnTabLike.onclick = function(){
      if(!st.running){
        if(st.target !== 'likes') st.statusText = 'Sẵn sàng (Likes)';
        st.target = 'likes';
        st.confirmStep = false;
        __tttRenderCleanupModal();
      }
    };
  }

  var btnPickDb = document.getElementById('ttt-cl-pick-db');
  if(btnPickDb) btnPickDb.onclick = function(){ window.__tttPickLocalDbForCleanup(); };

  var rdSafe = document.getElementById('ttt-cl-scope-safe');
  if(rdSafe){
    rdSafe.onchange = function(){
      if(this.checked){
        st.onlyDownloaded = true;
        st.confirmStep = false;
        __tttRenderCleanupModal();
      }
    };
  }

  var rdAll = document.getElementById('ttt-cl-scope-all');
  if(rdAll){
    rdAll.onchange = function(){
      if(this.checked){
        st.onlyDownloaded = false;
        st.confirmStep = false;
        if(!st.running && /chưa nạp thư mục kho|Cần chọn thư mục DB/i.test(String(st.statusText || ''))){
          st.statusText = 'Sẵn sàng';
        }
        __tttRenderCleanupModal();
      }
    };
  }

  var selLim = document.getElementById('ttt-cl-limit');
  if(selLim) selLim.onchange = function(){ st.batchLimit = Number(this.value) || 0; st.confirmStep = false; };

  var selSpeed = document.getElementById('ttt-cl-speed');
  if(selSpeed){
    selSpeed.onchange = function(){
      var val = String(this.value || 'adaptive');
      if(__TTT_SPEED_PROFILES[val]){
        st.speedProfile = val;
        try { localStorage.setItem('ttt_cleanup_speed', val); } catch(_){}
      }
      st.confirmStep = false;
    };
  }

  var btnProbe = document.getElementById('ttt-cl-probe');
  if(btnProbe){
    btnProbe.onclick = function(){
      window.__tttRunUnlockProbe();
    };
  }

  var btnStart = document.getElementById('ttt-cl-start');
  if(btnStart){
    btnStart.onclick = function(){
      if(st.onlyDownloaded && __tttGetDownloadedSetForCleanup(st.target).size === 0){
        alert('Chế độ An toàn cần đối chiếu DB máy tính: Hãy bấm nút "📂 Chọn kho D:\\dlvideott" trước (hoặc chuyển sang chế độ Dọn trắng).');
        return;
      }
      st.confirmStep = true;
      __tttRenderCleanupModal();
    };
  }

  var btnYes = document.getElementById('ttt-cl-confirm-yes');
  if(btnYes) btnYes.onclick = function(){ window.__tttRunCleanupJob(); };

  var btnNo = document.getElementById('ttt-cl-confirm-no');
  if(btnNo) btnNo.onclick = function(){ st.confirmStep = false; __tttRenderCleanupModal(); };

  var btnPause = document.getElementById('ttt-cl-pause');
  if(btnPause){
    btnPause.onclick = function(){
      st.paused = !st.paused;
      __tttNotifyCleanupStateChange();
      __tttCleanupLog(st.paused ? '⏸️ Người dùng tạm dừng.' : '▶️ Người dùng tiếp tục.');
      __tttRenderCleanupModal();
    };
  }

  var btnStop = document.getElementById('ttt-cl-stop');
  if(btnStop){
    btnStop.onclick = function(){
      st.stopRequested = true;
      st.userStopRequested = true;
      st.paused = false;
      __tttNotifyCleanupStateChange();
      __tttCleanupLog(st.probeMode ? '⏹️ Đã hủy kiểm tra 1 bài.' : '⏹️ Đã gửi lệnh dừng hẳn.');
      __tttRenderCleanupModal();
    };
  }
}

window.__tttOpenCleanupModal = function(){
  __tttRenderCleanupModal();
};

// Lắng nghe lệnh mở bảng Dọn dẹp từ nút bên trong Sidebar iframe (qua r.js -> direction: 3)
window.addEventListener('message', function(ev){
  if(!ev || !ev.data || typeof ev.data !== 'object') return;
  if(ev.data.direction === 3 && ev.data.type === 'open_cleanup_manager'){
    window.__tttOpenCleanupModal();
  }
});

})();
