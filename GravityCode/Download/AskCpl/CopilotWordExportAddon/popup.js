// ============================================================
// popup.js — Giai đoạn 19: Advanced Memory & Multi Profiles
// ============================================================

let loadedSession = null;
let currentRoadmapData = null; // Lưu trữ JSON Roadmap đã parse

// ── QUẢN LÝ PROFILE (CONFIGS) ────────────────────────────────
let addonConfigs = {};
const DEFAULT_PROFILE = 'Default';

function loadProfiles() {
  chrome.storage.local.get(['addonConfigs', 'lastProfile'], (r) => {
    addonConfigs = r.addonConfigs || {};
    if (Object.keys(addonConfigs).length === 0) {
      addonConfigs[DEFAULT_PROFILE] = getDefaultConfig();
    }
    
    const select = document.getElementById('profileSelect');
    select.innerHTML = '';
    for (const key of Object.keys(addonConfigs)) {
      const opt = document.createElement('option');
      opt.value = key;
      opt.textContent = key;
      select.appendChild(opt);
    }
    
    const lastProfile = r.lastProfile || DEFAULT_PROFILE;
    if (addonConfigs[lastProfile]) {
      select.value = lastProfile;
      applyConfigToUI(addonConfigs[lastProfile], lastProfile);
    } else {
      const firstKey = Object.keys(addonConfigs)[0];
      select.value = firstKey;
      applyConfigToUI(addonConfigs[firstKey], firstKey);
    }
  });
}

function getDefaultConfig() {
  return {
    platform: 'copilot',
    agentName: '',
    prefix: 'Day ',
    startDay: 1,
    endDay: '',
    isAdvanced: false, // Giữ lại cho tương thích ngược
    promptMode: 'basic',
    topicPrompt: 'Cho tôi biết tên chủ đề của bài học này ngắn gọn nhất có thể (chỉ tên, không giải thích).',
    targetCount: 4,
    details: [],
    roadmapData: null,
    autoFollowUp: true,
    maxFollowUp: 3
  };
}

function applyConfigToUI(config, profileKey) {
  document.getElementById('platformSelect').value = config.platform || 'copilot';
  document.getElementById('agentInput').value = config.agentName || '';
  document.getElementById('prefixInput').value = config.prefix || 'Day ';
  document.getElementById('startDayInput').value = config.startDay || 1;
  document.getElementById('endDayInput').value = config.endDay || '';
  
  const pMode = config.promptMode || (config.isAdvanced ? 'advanced' : 'basic');
  document.getElementById('promptModeSelect').value = pMode;
  updatePromptModeUI(pMode);
  
  document.getElementById('topicPromptInput').value = config.topicPrompt || '';
  document.getElementById('targetCountInput').value = config.targetCount || 4;
  
  const container = document.getElementById('detailsContainer');
  container.innerHTML = '';
  if (config.details) {
    config.details.forEach(d => addDetailUI(d.name, d.prompt));
  }

  const chkFollowUp = document.getElementById('chkFollowUp');
  if (chkFollowUp) {
    chkFollowUp.checked = config.autoFollowUp !== undefined ? config.autoFollowUp : true;
    document.getElementById('divFollowUpMax').style.display = chkFollowUp.checked ? 'flex' : 'none';
  }
  const numFollowUpMax = document.getElementById('numFollowUpMax');
  if (numFollowUpMax) {
    numFollowUpMax.value = config.maxFollowUp || 3;
  }

  // FIX GĐ 33: Load roadmap từ key riêng, không từ config (để tránh lưu dữ liệu khổng lồ trong addonConfigs)
  currentRoadmapData = null;
  updateRoadmapPreview(null);
  if (profileKey) {
    chrome.storage.local.get([`roadmap_${profileKey}`], (r) => {
      const saved = r[`roadmap_${profileKey}`];
      if (saved && saved.length > 0) {
        currentRoadmapData = saved;
        updateRoadmapPreview(currentRoadmapData);
      }
    });
  }
}

function buildConfigFromUI() {
  const details = [];
  document.querySelectorAll('.detail-item').forEach(el => {
    const name = el.querySelector('.detail-name').value.trim();
    const prompt = el.querySelector('.detail-prompt').value.trim();
    if (name && prompt) details.push({ name, prompt });
  });

  return {
    platform: document.getElementById('platformSelect').value,
    agentName: document.getElementById('agentInput').value.trim(),
    prefix: document.getElementById('prefixInput').value,
    startDay: parseInt(document.getElementById('startDayInput').value, 10) || 1,
    endDay: parseInt(document.getElementById('endDayInput').value, 10) || null,
    promptMode: document.getElementById('promptModeSelect').value,
    isAdvanced: document.getElementById('promptModeSelect').value === 'advanced',
    topicPrompt: document.getElementById('topicPromptInput').value.trim(),
    targetCount: parseInt(document.getElementById('targetCountInput').value, 10) || 4,
    details: details,
    // KHÔNG nhúng roadmapData vào config — roadmap lưu riêng ở key roadmap_{profile}
    // để tránh phình addonConfigs vượt giới hạn 10MB của chrome.storage.local
    autoFollowUp: document.getElementById('chkFollowUp') ? document.getElementById('chkFollowUp').checked : true,
    maxFollowUp: parseInt(document.getElementById('numFollowUpMax') ? document.getElementById('numFollowUpMax').value : "3", 10) || 3
  };
}

document.getElementById('profileSelect').addEventListener('change', (e) => {
  const val = e.target.value;
  if (addonConfigs[val]) {
    applyConfigToUI(addonConfigs[val], val); // FIX GĐ 33: truyền profileKey để load roadmap riêng
    chrome.storage.local.set({ lastProfile: val });
  }
});

document.getElementById('saveProfileBtn').addEventListener('click', () => {
  const val = document.getElementById('profileSelect').value;
  if (!val) return;
  const cfg = buildConfigFromUI();
  // FIX GĐ 44: KHÔNG lưu roadmapData vào addonConfigs — lưu riêng key roadmap_{profile}
  addonConfigs[val] = cfg;
  chrome.storage.local.set({ addonConfigs: addonConfigs, lastProfile: val });
  if (currentRoadmapData && currentRoadmapData.length > 0) {
    chrome.storage.local.set({ [`roadmap_${val}`]: currentRoadmapData });
  }
  document.getElementById('status').innerText = `✅ Đã lưu cấu hình [${val}]`;
});

document.getElementById('addProfileBtn').addEventListener('click', () => {
  const name = prompt('Nhập tên cấu hình mới (Ví dụ: Copilot - Từ vựng):');
  if (name && name.trim() !== '') {
    const safeName = name.trim();
    if (!addonConfigs[safeName]) {
      addonConfigs[safeName] = buildConfigFromUI();
      chrome.storage.local.set({ addonConfigs: addonConfigs, lastProfile: safeName });
      loadProfiles();
    }
  }
});

document.getElementById('deleteProfileBtn').addEventListener('click', () => {
  const val = document.getElementById('profileSelect').value;
  if (Object.keys(addonConfigs).length <= 1) {
    alert("Không thể xóa cấu hình duy nhất!");
    return;
  }
  if (confirm(`Xóa cấu hình [${val}]?`)) {
    delete addonConfigs[val];
    chrome.storage.local.remove([`roadmap_${val}`]);
    chrome.storage.local.set({ addonConfigs: addonConfigs, lastProfile: Object.keys(addonConfigs)[0] });
    loadProfiles();
  }
});

// ── PROMPT MODE UI ─────────────────────────────────────────────
document.getElementById('promptModeSelect').addEventListener('change', (e) => {
  updatePromptModeUI(e.target.value);
});

function updatePromptModeUI(mode) {
  document.getElementById('panel-advanced').style.display = (mode === 'advanced') ? 'block' : 'none';
  document.getElementById('panel-table-md').style.display = (mode === 'table_md') ? 'block' : 'none';
  document.getElementById('panel-file-md').style.display  = (mode === 'file_md')  ? 'block' : 'none';
  
  // Update Preview Visibility
  if (mode === 'table_md' || mode === 'file_md') {
    updateRoadmapPreview(currentRoadmapData);
  } else {
    document.getElementById('roadmapPreview').style.display = 'none';
  }
}

document.getElementById('addDetailBtn').addEventListener('click', () => {
  addDetailUI('', '');
});

function addDetailUI(name, prompt) {
  const container = document.getElementById('detailsContainer');
  const div = document.createElement('div');
  div.className = 'detail-item';
  div.innerHTML = `
    <button class="remove-btn" title="Xóa">✕</button>
    <div style="margin-bottom:4px">
      <input type="text" class="detail-name" placeholder="Tên (VD: Từ vựng)" value="${escapeHtml(name)}" style="font-weight:bold">
    </div>
    <div>
      <input type="text" class="detail-prompt" placeholder="Câu hỏi cho AI (VD: Từ vựng là gì...)" value="${escapeHtml(prompt)}">
    </div>
  `;
  div.querySelector('.remove-btn').addEventListener('click', () => div.remove());
  container.appendChild(div);
}

// ── QUẢN LÝ ROADMAP ──────────────────────────────────────────
// FIX GĐ 33: Không dump toàn bộ JSON vào pre (gây treo popup khi roadmap 3000 ngày)
// Chỉ hiển thị tóm tắt nhẹ: số bài + vài mục đầu
function updateRoadmapPreview(data) {
  const pre = document.getElementById('roadmapPreview');
  if (!data || data.length === 0) {
    pre.style.display = 'none';
    pre.innerText = '';
    return;
  }
  // Đếm tổng số ngày học trong roadmap (có thể là mảng flat hoặc nested)
  let totalDays = 0;
  if (data[0] && data[0].days) {
    // Format table_md: [{main_topic, days:[]}]
    data.forEach(section => { totalDays += (section.days || []).length; });
  } else {
    // Format file_md: [{day, title, prompt}]
    totalDays = data.length;
  }
  pre.style.display = 'block';
  pre.innerText = `✅ Roadmap đã nạp: ${totalDays} bài học\n(Xem chi tiết trong file .md gốc)`;
}

document.getElementById('parseRoadmapBtn').addEventListener('click', () => {
  const text = document.getElementById('roadmapInput').value;
  const lines = text.split('\n').map(l => l.trim()).filter(l => l.startsWith('|'));
  if (lines.length < 3) {
    alert("Vui lòng dán Bảng Markdown có chứa ít nhất 1 dòng dữ liệu hợp lệ.\n(Cần có header và gạch ngang ---)");
    return;
  }
  
  const roadmap = [];
  let currentTopicObj = null;
  
  // Dòng 0: Header, Dòng 1: ---
  for (let i = 2; i < lines.length; i++) {
    const cols = lines[i].split('|').map(c => c.trim());
    if (cols.length < 5) continue;
    
    // VD: | 1 | Chương 1: JS | Biến | Học let, const |
    const day = parseInt(cols[1]);
    const chapter = cols[2];
    const topic = cols[3];
    const detail = cols[4];
    
    if (isNaN(day)) continue;

    if (!currentTopicObj || currentTopicObj.main_topic !== chapter) {
      currentTopicObj = { main_topic: chapter, days: [] };
      roadmap.push(currentTopicObj);
    }
    currentTopicObj.days.push({ day, title: topic, detail });
  }
  
  if (roadmap.length > 0) {
    currentRoadmapData = roadmap;
    updateRoadmapPreview(currentRoadmapData);
    
    // FIX GĐ 33: Lưu roadmap riêng theo key tên profile, KHÔNG nhúng vào addonConfigs
    // để tránh serialize dữ liệu khổng lồ mỗi khi gọi chrome.storage.local.set(addonConfigs)
    const val = document.getElementById('profileSelect').value;
    if (val) {
      chrome.storage.local.set({ [`roadmap_${val}`]: currentRoadmapData });
    }
    document.getElementById('status').innerText = '✅ Đã tạo Roadmap thành công!';
  } else {
    alert("Không tìm thấy dữ liệu ngày hợp lệ trong bảng.");
  }
});

// ── FILE MD ROADMAP PARSER ──────────────────────────────────
document.getElementById('loadRoadmapFileBtn').addEventListener('click', () => {
  document.getElementById('roadmapFileInput').click();
});

document.getElementById('roadmapFileInput').addEventListener('change', (e) => {
  const file = e.target.files[0];
  if (!file) return;

  const reader = new FileReader();
  reader.onload = (ev) => {
    const text = ev.target.result;
    const roadmap = parseMarkdownRoadmap(text);
    
    if (roadmap && roadmap.length > 0) {
      currentRoadmapData = roadmap;
      updateRoadmapPreview(currentRoadmapData);
      document.getElementById('roadmapFileInfo').innerText = `Đã nạp file: ${file.name} (${roadmap.length} bài)`;
      
      // FIX GĐ 33: Lưu roadmap riêng theo key tên profile
      const val = document.getElementById('profileSelect').value;
      if (val) {
        chrome.storage.local.set({ [`roadmap_${val}`]: currentRoadmapData });
      }
      document.getElementById('status').innerText = `✅ Đã load ${roadmap.length} bài từ file MD!`;
    } else {
      document.getElementById('status').innerText = `❌ Lỗi: Không tìm thấy cấu trúc "## Day X" trong file.`;
    }
  };
  reader.onerror = () => {
    document.getElementById('status').innerText = `❌ Lỗi hệ thống khi đọc file MD.`;
  };
  reader.onloadend = () => { e.target.value = ''; }; // Reset chỉ sau khi đọc xong
  reader.readAsText(file, 'utf-8');
});

function parseMarkdownRoadmap(text) {
  const normalized = String(text || '').replace(/\r\n/g, '\n').replace(/\r/g, '\n');
  // Khớp chính xác tiêu đề bài học chuẩn curriculum_schema: `## Day N` hoặc `## Day Na — Tiêu đề`
  const headerRe = /^##\s+Day\s+(\d+)([a-zA-Z]?)\s*(?:[—–:\-]\s*(.*))?$/gm;
  const matches = [];
  let m;
  while ((m = headerRe.exec(normalized)) !== null) {
    matches.push({
      index: m.index,
      headerEnd: m.index + m[0].length,
      dayNum: parseInt(m[1], 10),
      daySuffix: (m[2] || '').toLowerCase(),
      dayTitle: (m[3] || '').trim(),
    });
  }

  const roadmap = [];
  for (let i = 0; i < matches.length; i++) {
    const cur = matches[i];
    const nextStart = i + 1 < matches.length ? matches[i + 1].index : normalized.length;
    const block = normalized.slice(cur.headerEnd, nextStart);

    // Dừng Prompt tại mục **Bài tập:** hoặc **Tags:** (KHÔNG cắt ngang ở tiêu đề in đậm `\n**...` bên trong Prompt!)
    const promptMatch = block.match(/\*\*Prompt:\*\*\s*([\s\S]*?)(?=\n\*\*(?:Bài\s*tập|Tags|Exercise|Tag)\s*:|$)/i);
    let promptText = "";
    if (promptMatch && promptMatch[1]) {
      promptText = promptMatch[1].trim();
    } else {
      const fallbackEnd = block.search(/\n\*\*(?:Bài\s*tập|Tags|Exercise|Tag)\s*:/i);
      promptText = (fallbackEnd >= 0 ? block.slice(0, fallbackEnd) : block).trim();
    }

    if (promptText) {
      roadmap.push({
        day: cur.dayNum,
        dayLabel: cur.daySuffix ? `${cur.dayNum}${cur.daySuffix}` : String(cur.dayNum),
        title: cur.dayTitle,
        prompt: promptText,
      });
    }
  }
  return roadmap;
}

// ── Sync trạng thái khi popup mở ─────────────────────────────
async function syncRunningState() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab) return;
  chrome.storage.local.get(['runningStates'], (result) => {
    const states = result.runningStates || {};
    const state = states[tab.id]; // Chỉ lấy trạng thái của Tab hiện tại
    
    // F6b: Kiểm tra heartbeat — nếu loop đã chết (không có heartbeat trong 45s)
    // mà vẫn còn state cũ thì tự clear để không hiện nút STOP sai
    const HEARTBEAT_TIMEOUT = 45000; // 45s
    const heartbeatAge = state && state.lastHeartbeat ? (Date.now() - state.lastHeartbeat) : null;
    const isStale = heartbeatAge !== null && heartbeatAge > HEARTBEAT_TIMEOUT;
    const isAlive = state && state.isRunning && !isStale;
    
    if (isAlive) {
      showRunningBanner(state);
      document.getElementById('startBtn').style.display = 'none';
      document.getElementById('stopBtn').style.display  = 'block';
      document.getElementById('agentInput').value = state.agentName || '';
      document.getElementById('status').innerText = `Loop đang chạy ở Tab này — đóng popup không dừng. Nhấn ⏹ nếu muốn dừng.`;
    } else {
      // State cũ nhưng loop đã chết (heartbeat hết hạn) → tự clean up
      if (state && state.isRunning && isStale) {
        const age = Math.round(heartbeatAge / 1000);
        console.warn(`[AskCpl Popup] Loop state cũ (${age}s không heartbeat) — tự xóa.`);
        delete states[tab.id];
        chrome.storage.local.set({ runningStates: states });
      }
      hideRunningBanner();
      document.getElementById('startBtn').style.display = 'block';
      document.getElementById('stopBtn').style.display  = 'none';
      document.getElementById('status').innerText = 'Sẵn sàng. Chọn Agent hoặc tải phiên cũ để bắt đầu!';
    }
  });
}

function showRunningBanner(state) {
  const banner = document.getElementById('runningBanner');
  banner.style.display = 'block';
  document.getElementById('bannerAgent').textContent = 'Agent: ' + (state.agentName || 'N/A');
  document.getElementById('bannerDay').textContent = state.lastSaved
      ? `Đã lưu đến: ${state.lastSaved}`
      : `Day ${state.currentDay || '?'} đang xử lý...`;
}

function hideRunningBanner() {
  document.getElementById('runningBanner').style.display = 'none';
}

function loadPersistedLogs() {
  chrome.storage.local.get(['popup_logs', 'runningStates'], (r) => {
    const logArea = document.getElementById('logArea');
    const states = r.runningStates || {};
    const hasAnyRunning = Object.values(states).some(s => s && s.isRunning);

    if (r.popup_logs && hasAnyRunning) {
      // Chỉ tải log cũ nếu loop ĐANG THỰC SỰ chạy — tránh gây nhầm lẫn khi Edge restore
      if (logArea) {
        const time = new Date().toLocaleTimeString('vi-VN');
        logArea.value = r.popup_logs.trim() + `\n── [Popup mở lại lúc ${time}] ──\n`;
        logArea.scrollTop = logArea.scrollHeight;
      }
    } else {
      // Loop không chạy → xóa log cũ để tránh nhầm lẫn
      chrome.storage.local.remove(['popup_logs']);
      if (logArea) logArea.value = '';
    }
  });
}

// Init
const _chk = document.getElementById('chkFollowUp');
if (_chk) {
  _chk.addEventListener('change', (e) => {
    document.getElementById('divFollowUpMax').style.display = e.target.checked ? 'flex' : 'none';
  });
}

loadProfiles();
syncRunningState();
loadPersistedLogs();

// ── Nút Start ────────────────────────────────────────────
document.getElementById('startBtn').addEventListener('click', async () => {
  const config = buildConfigFromUI();

  document.getElementById('startBtn').style.display = 'none';
  document.getElementById('stopBtn').style.display  = 'block';
  document.getElementById('status').innerText = 'Đang chạy vòng lặp...';

  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab) return;

  // FIX GĐ 44: Lưu roadmapData vào key riêng TRONG storage trước khi gửi message
  // TUYỆT ĐỐI không gửi roadmapData qua IPC sendMessage (quá lớn gây drop im lặng)
  await new Promise(resolve => {
    if (currentRoadmapData && currentRoadmapData.length > 0) {
      chrome.storage.local.set({ roadmap_active: currentRoadmapData }, resolve);
    } else {
      chrome.storage.local.remove(['roadmap_active'], resolve);
    }
  });

  // Strip roadmapData + days khỏi session trước khi gửi (giảm kích thước IPC message)
  let sessionMeta = null;
  if (loadedSession) {
    sessionMeta = Object.assign({}, loadedSession);
    delete sessionMeta.roadmapData; // Đã lưu riêng ở roadmap_active
  }

  const payload = {
    action: loadedSession ? "resume_session" : "start_loop",
    tabId: tab.id,
    session: sessionMeta,         // không có roadmapData
    platform: config.platform,
    prefix: config.prefix,
    currentDay: config.startDay,
    endDay: config.endDay,
    agentName: config.agentName,
    promptMode: config.promptMode,
    isAdvanced: config.isAdvanced,
    topicPrompt: config.topicPrompt,
    targetCount: config.targetCount,
    details: config.details,
    // FIX: KHÔNG gửi roadmapData qua IPC — roadmap lớn (hàng nghìn bài) làm
    // chrome.tabs.sendMessage drop im lặng → bấm Start không chạy.
    // Content Script đọc từ key riêng 'roadmap_active' ở trên.
    autoFollowUp: config.autoFollowUp,
    maxFollowUp: config.maxFollowUp
  };

  try {
    await ensureContentScriptReady(tab);
    await chrome.tabs.sendMessage(tab.id, payload);
  } catch (err) {
    showError(String(err && err.message ? err.message : 'Không tìm thấy Addon trên trang này. Hãy F5 trang AI.'));
  }
});

// ── Nút Stop ─────────────────────────────────────────────────
document.getElementById('stopBtn').addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab) return;
  
  chrome.tabs.sendMessage(tab.id, { action: "stop_loop" }).catch(() => {});
  
  document.getElementById('startBtn').style.display = 'block';
  document.getElementById('stopBtn').style.display  = 'none';
  document.getElementById('status').innerText = 'Đang lưu index & session...';
  loadedSession = null;
  hideRunningBanner();
  
  chrome.storage.local.get(['runningStates'], (res) => {
    const states = res.runningStates || {};
    delete states[tab.id];
    chrome.storage.local.set({ runningStates: states });
  });
  
  chrome.storage.local.remove(['popup_logs']);
});

// ── Nút Recover (từ chrome.storage) ──────────────────────────
document.getElementById('recoverBtn').addEventListener('click', async () => {
  chrome.storage.local.get(['autosave_data', 'autosave_name', 'autosave_day'], (result) => {
    if (!result.autosave_data || result.autosave_data.length === 0) {
      document.getElementById('status').innerText = 'Không có dữ liệu cũ nào trong storage.';
      return;
    }
    const name  = result.autosave_name || 'Copilot';
    const count = result.autosave_data.length;
    document.getElementById('status').innerText = `Đang tải lại ${count} bài từ [${name}]...`;

    const safeName = name.replace(/[^a-zA-Z0-9_\u00A0-\uFFFF]/g, '_');
    const fileName = `${safeName}_RECOVERED_${new Date().toISOString().slice(0,10).replace(/-/g,'')}.json`;
    const dataStr  = JSON.stringify(result.autosave_data, null, 2);

    chrome.runtime.sendMessage({
      action: "download_json",
      data: dataStr,
      filename: fileName
    }).then(() => {
      document.getElementById('status').innerText = `✅ Đã tải lại ${count} bài thành công!`;
      document.getElementById('recoverBtn').style.display = 'none';
      chrome.storage.local.remove(['autosave_data', 'autosave_name', 'autosave_day', 'autosave_folder']);
    }).catch(e => {
      document.getElementById('status').innerText = 'Lỗi khi tải lại: ' + e.message;
    });
  });
});

// ── File Picker: session.json ─────────────────────────────────
document.getElementById('loadSessionBtn').addEventListener('click', () => {
  document.getElementById('sessionFileInput').click();
});

document.getElementById('sessionFileInput').addEventListener('change', (e) => {
  const file = e.target.files[0];
  if (!file) return;

  const reader = new FileReader();
  reader.onload = (ev) => {
    try {
      const session = JSON.parse(ev.target.result);
      
      // Fallback cho file cũ: Tự lấy agentName từ folderName, nếu không có mặc định là "Copilot"
      if (!session.agentName) {
          session.agentName = session.folderName || "Copilot";
      }
      
      // Fallback cho lastDay: Nếu undefined, tự đếm số ngày đã lưu
      if (session.lastDay === undefined) {
          session.lastDay = session.days ? session.days.length : 0;
      }
      
      // Nếu file nạp vào thực sự không chứa một format nào quen thuộc (không có mảng days, lastDay hay folderName) thì mới báo lỗi
      if (session.lastDay === undefined && !session.folderName && !session.agentName) {
        document.getElementById('status').innerText = '❌ File JSON không hợp lệ (Không nhận diện được cấu trúc).';
        return;
      }

      loadedSession = session;
      document.getElementById('platformSelect').value = session.platform || 'copilot';
      document.getElementById('agentInput').value     = session.agentName;
      document.getElementById('prefixInput').value    = session.prefix || 'Day ';
      document.getElementById('startDayInput').value  = (session.lastDay || 0) + 1;
      document.getElementById('agentInput').style.border = '2px solid #5c6bc0';

      // Restore Advanced / Prompt Mode settings
      if (session.promptMode) {
          const modeSelect = document.getElementById('promptModeSelect');
          if (modeSelect) {
              modeSelect.value = session.promptMode;
              updatePromptModeUI(session.promptMode);
          }
      } else if (session.isAdvanced) {
          document.getElementById('promptModeSelect').value = 'advanced';
          updatePromptModeUI('advanced');
      }
      
      if (session.topicPromptStr) {
          const tpInput = document.getElementById('topicPromptInput');
          if (tpInput) tpInput.value = session.topicPromptStr;
      }
      if (session.targetCount) {
          const tcInput = document.getElementById('targetCountInput');
          if (tcInput) tcInput.value = session.targetCount;
      }
      if (session.details && Array.isArray(session.details)) {
          const container = document.getElementById('detailsContainer');
          if (container) {
              container.innerHTML = ''; // clear old
              session.details.forEach(d => addDetailUI(d.name, d.prompt));
          }
      }

      // FIX GĐ 33: Roadmap từ session.json — chỉ dùng trong bộ nhớ, không dump vào HTML.
      // Session.json mới KHÔNG còn nhúng roadmapData (tránh IPC drop) → fallback lấy từ storage.
      currentRoadmapData = session.roadmapData || null;
      if (!currentRoadmapData) {
        chrome.storage.local.get(['roadmap_active', `roadmap_${document.getElementById('profileSelect').value}`], (r) => {
          currentRoadmapData = r.roadmap_active || r[`roadmap_${document.getElementById('profileSelect').value}`] || null;
          updateRoadmapPreview(currentRoadmapData);
        });
      } else {
        updateRoadmapPreview(currentRoadmapData); // An toàn: chỉ hiện summary
      }

      const infoEl = document.getElementById('sessionInfo');
      infoEl.style.display = 'block';
      const safePrefix = escapeHtml(session.prefix || 'Day ');
      const safeLastDay = Number(session.lastDay || 0) || 0;
      const safeTotalSaved = Number(session.totalSaved || session.days?.length || 0) || 0;
      infoEl.innerHTML = `
        <strong>📁 ${escapeHtml(session.agentName)}</strong><br>
        Đã lưu: <strong>${safeTotalSaved} bài</strong>
        (đến ${safePrefix}${escapeHtml(String(session.lastDay ?? ''))})<br>
        ▶ Sẽ tiếp tục từ: <strong>${safePrefix}${safeLastDay + 1}</strong>
      `;
      document.getElementById('clearSessionBtn').style.display = 'block';
      document.getElementById('status').innerText = `✅ Đã tải phiên: ${session.agentName}. Nhấn Start!`;
    } catch (err) {
      document.getElementById('status').innerText = '❌ Lỗi đọc file JSON: ' + err.message;
    }
  };
  reader.onerror = () => {
    document.getElementById('status').innerText = '❌ Lỗi hệ thống: Không thể đọc file này.';
  };
  reader.onloadend = () => {
    e.target.value = ''; // Reset file input ONLY after read completes or fails
  };
  reader.readAsText(file, 'utf-8');
});

document.getElementById('clearSessionBtn').addEventListener('click', () => {
  loadedSession = null;
  document.getElementById('sessionInfo').style.display    = 'none';
  document.getElementById('clearSessionBtn').style.display = 'none';
  document.getElementById('agentInput').style.border      = '';
  document.getElementById('status').innerText = 'Đã bỏ chọn phiên. Sẵn sàng chạy mới.';
});

// ── Helpers ───────────────────────────────────────────────────
function showError(msg) {
  document.getElementById('status').innerText = 'Lỗi: ' + msg;
  document.getElementById('startBtn').style.display = 'block';
  document.getElementById('stopBtn').style.display  = 'none';
}
function escapeHtml(str) {
  if (!str) return '';
  return String(str).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

// ── Message Listener từ content script ───────────────────────
chrome.runtime.onMessage.addListener((message) => {
  if (message.action === "update_status") {
    document.getElementById('status').innerText = message.text;
  }
  if (message.action === "day_saved") {
    document.getElementById('status').innerText = `✅ Đã lưu ${message.dayLabel} — Tổng: ${message.totalSaved} bài`;
    // F6b: Fix key sai: dùng 'runningStates' (plural) thay vì 'runningState'
    chrome.storage.local.get(['runningStates'], (r) => {
      chrome.tabs.query({ active: true, currentWindow: true }, ([tab]) => {
        if (!tab) return;
        const state = (r.runningStates || {})[tab.id];
        if (state?.isRunning) showRunningBanner(state);
      });
    });
  }
  if (message.action === "update_agent_name") {
    const agentInput = document.getElementById('agentInput');
    if (agentInput && agentInput.value.trim() === '') {
      agentInput.value = message.name;
      agentInput.style.border = '2px solid #107c10';
    }
  }
  if (message.action === "loop_finished") {
    document.getElementById('startBtn').style.display = 'block';
    document.getElementById('stopBtn').style.display  = 'none';
    document.getElementById('status').innerText = message.text || '✅ Đã hoàn tất!';
    loadedSession = null;
    hideRunningBanner();
    chrome.tabs.query({ active: true, currentWindow: true }, ([tab]) => {
      if (!tab) return;
      chrome.storage.local.get(['runningStates'], (r) => {
        const states = r.runningStates || {};
        if (states[tab.id]) {
          delete states[tab.id];
          chrome.storage.local.set({ runningStates: states });
        }
      });
    });
  }
  if (message.action === "has_autosave") {
    document.getElementById('recoverBtn').style.display = 'block';
    document.getElementById('startDayInput').value = message.lastDay || 1;
  }
  if (message.action === "add_log") {
    const logArea = document.getElementById('logArea');
    logArea.value += message.text + '\n';
    logArea.scrollTop = logArea.scrollHeight;
  }
});

// ── Tab Switching Logic (Auto Run | Bridge 0-API | Trích Xuất) ──
function switchPopupTab(activeName) {
  const tabs = ['auto', 'bridge', 'extract'];
  tabs.forEach(name => {
    const btn = document.getElementById(`btn-tab-${name}`);
    const panel = document.getElementById(`tab-${name}`);
    if (btn) btn.classList.toggle('active', name === activeName);
    if (panel) panel.classList.toggle('active', name === activeName);
  });
}

document.getElementById('btn-tab-auto').addEventListener('click', () => switchPopupTab('auto'));
document.getElementById('btn-tab-bridge').addEventListener('click', () => {
  switchPopupTab('bridge');
  refreshBridgeUI();
});
document.getElementById('btn-tab-extract').addEventListener('click', () => switchPopupTab('extract'));

// ── Bridge 0-API Controls ─────────────────────────────────────
function detectPlatformFromUrl(url) {
  const u = String(url || '').toLowerCase();
  if (u.includes('gemini.google.')) return 'gemini';
  if (u.includes('://grok.com') || u.includes('.grok.com') || u.includes('x.com/i/grok')) return 'grok';
  if (u.includes('chatgpt.com') || u.includes('chat.openai.com')) return 'chatgpt';
  if (u.includes('copilot.microsoft.com') || u.includes('bing.com')) return 'copilot';
  if (u.includes('claude.ai')) return 'claude';
  if (u.includes('perplexity.ai')) return 'perplexity';
  if (u.includes('chat.deepseek.com')) return 'deepseek';
  return null;
}

function buildPopupAccountSafeUrl(rawUrl) {
  const str = String(rawUrl || '').trim();
  try {
    const u = new URL(str);
    if ((u.hostname || '').toLowerCase().includes('gemini.google')) {
      const gemMatch = u.pathname.match(/^(\/u\/\d+)?\/gem\/([^/?#]+)(?:\/.*)?$/i);
      if (gemMatch) return `${u.origin}${gemMatch[1] || ''}/gem/${gemMatch[2]}${u.search || ''}`;
      const appMatch = u.pathname.match(/^(\/u\/\d+)?\/app(?:\/.*)?$/i);
      if (appMatch) return `${u.origin}${appMatch[1] || ''}/app${u.search || ''}`;
      const uOnly = u.pathname.match(/^(\/u\/\d+)(?:\/.*)?$/i);
      if (uOnly) return `${u.origin}${uOnly[1]}/app${u.search || ''}`;
    }
    return str;
  } catch (e) {
    return str;
  }
}

async function waitForTabComplete(tabId, timeoutMs = 12000) {
  const start = Date.now();
  while ((Date.now() - start) < timeoutMs) {
    try {
      const t = await chrome.tabs.get(tabId);
      if (t && t.status === 'complete' && !t.discarded) return t;
    } catch (e) {
      break;
    }
    await new Promise(r => setTimeout(r, 350));
  }
  return null;
}

async function ensureContentScriptReady(tab) {
  const url = String(tab?.url || '');
  if (!url || /^(chrome|edge|about|chrome-extension|brave|opera|view-source):/i.test(url) ||
      url.startsWith('https://chrome.google.com/webstore') || url.startsWith('https://chromewebstore.google.com')) {
    throw new Error('Tab hiện tại là trang hệ thống trình duyệt. Hãy chuyển sang tab https://gemini.google.com hoặc https://grok.com rồi bấm lại!');
  }

  // Bước 1: Thử gọi thẳng nếu content script đang sống
  try {
    const pong = await chrome.tabs.sendMessage(tab.id, { action: 'get_bridge_status' });
    if (pong && pong.ok) return true;
  } catch (e) {}

  // Bước 2: Tự tiêm đè content_script.js tại chỗ (v2.0.6 đã có Context-Alive Guard nên không bị chặn bởi cờ cũ sau khi Reload Extension!)
  let lastInjectErr = null;
  if (!tab.discarded) {
    try {
      if (tab.status === 'loading') {
        await waitForTabComplete(tab.id, 6000);
      }
      await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ['content_script.js'] });
      for (let retry = 0; retry < 4; retry++) {
        await new Promise(r => setTimeout(r, 250));
        try {
          const pong2 = await chrome.tabs.sendMessage(tab.id, { action: 'get_bridge_status' });
          if (pong2 && pong2.ok) return true;
        } catch (pingErr) {
          lastInjectErr = pingErr;
        }
      }
    } catch (injectErr) {
      lastInjectErr = injectErr;
    }
  }

  // Bước 3: Tự động nạp sạch lại tab (giữ nguyên /u/9/app?hl=vi&pageId=none) nếu tab đang bị Aw, Snap! crash hoặc Chrome Discard!
  try {
    const statusBox = document.getElementById('bridgeStatusBox');
    if (statusBox) {
      statusBox.innerHTML = '🔄 Tab AI đang ở trạng thái treo/cũ — đang tự động làm mới tab (giữ nguyên tài khoản) và kết nối...';
    }
    const safeUrl = buildPopupAccountSafeUrl(url);
    await chrome.tabs.update(tab.id, { url: safeUrl });
    await new Promise(r => setTimeout(r, 800));
    const readyTab = await waitForTabComplete(tab.id, 12000);
    if (readyTab) {
      try {
        await chrome.tabs.sendMessage(tab.id, { action: 'get_bridge_status' });
        return true;
      } catch (e3) {
        await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ['content_script.js'] });
        await new Promise(r => setTimeout(r, 350));
        await chrome.tabs.sendMessage(tab.id, { action: 'get_bridge_status' });
        return true;
      }
    }
  } catch (reloadErr) {
    lastInjectErr = reloadErr;
  }

  const detail = lastInjectErr && lastInjectErr.message ? ` [Chi tiết: ${lastInjectErr.message}]` : '';
  throw new Error(`Không tiêm được script vào tab (${url.slice(0, 55)}).${detail}`);
}

async function checkBridgeHealthBox(port) {
  const box = document.getElementById('bridgeStatusBox');
  const lines = [];
  let healthData = null;

  // Chặng 1: Popup -> Local Bridge
  try {
    const r = await fetch(`http://127.0.0.1:${port}/api/bridge/health`, { cache: 'no-store' });
    healthData = await r.json();
    lines.push(`✅ <strong>AskCpl Bridge:</strong> sống (cổng ${healthData.port}) · Worker: <b>${healthData.connected_workers}</b> (${escapeHtml((healthData.platforms || []).join(', ') || 'chưa có')}) · Hàng đợi: ${healthData.queue_depth}`);
  } catch (e) {
    lines.push(`❌ <strong>AskCpl Bridge:</strong> không kết nối được 127.0.0.1:${port} (${escapeHtml(e.message || 'chưa mở AskCpl')})`);
  }

  // Chặng 2: Service Worker background.js -> Local Bridge
  try {
    const swResp = await new Promise((resolve, reject) => {
      const tm = setTimeout(() => reject(new Error('sw_timeout_5s')), 5000);
      chrome.runtime.sendMessage({
        action: 'bridge_api_fetch',
        url: `http://127.0.0.1:${port}/api/bridge/health`,
        method: 'GET',
        timeoutMs: 4000
      }, (resp) => {
        clearTimeout(tm);
        if (chrome.runtime.lastError) reject(new Error(chrome.runtime.lastError.message));
        else resolve(resp);
      });
    });
    if (swResp && swResp.status === 200) {
      lines.push(`✅ <strong>SW Proxy (background.js):</strong> OK (HTTP 200)`);
    } else {
      lines.push(`❌ <strong>SW Proxy:</strong> lỗi (status=${escapeHtml(String(swResp?.status))}, err=${escapeHtml(String(swResp?.error || 'unknown'))})`);
    }
  } catch (swErr) {
    lines.push(`❌ <strong>SW Proxy:</strong> ${escapeHtml(String(swErr.message || swErr))}`);
  }

  // Chặng 3: Content Script trên tab hiện tại HOẶC tab Bridge Worker đang chạy ngầm
  try {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    let cs = null;
    let targetTabLabel = 'Tab hiện tại';
    if (tab) {
      try {
        cs = await chrome.tabs.sendMessage(tab.id, { action: 'get_bridge_status' });
      } catch (e) {}
    }
    if (!cs || !cs.running) {
      const bgInfo = await findRunningBackgroundBridgeTab(tab ? tab.id : null);
      if (bgInfo && bgInfo.status) {
        cs = bgInfo.status;
        targetTabLabel = `Tab chạy ngầm #${bgInfo.tabId}`;
      }
    }
    if (cs) {
      const diag = `running=${cs.running ? 'ON' : 'OFF'} · poll #${cs.pollCount || 0} · HTTP ${cs.lastHttpStatus ?? '-'} · via=${cs.via || '-'}`;
      lines.push(`${cs.running && !cs.lastError ? '🟢' : '🟡'} <strong>${escapeHtml(targetTabLabel)} (${escapeHtml(cs.platform || '?')}):</strong> ${escapeHtml(diag)}` +
        (cs.lastError ? `<br><span style="color:#b91c1c">Lỗi cuối: ${escapeHtml(cs.lastError)}</span>` : ''));
    } else {
      lines.push(`⚪ <strong>Tab hiện tại:</strong> chưa bật Bridge Worker`);
    }
  } catch (csErr) {
    lines.push(`⚪ <strong>Tab hiện tại:</strong> chưa có content script (${escapeHtml(String(csErr.message || 'chưa bật'))})`);
  }

  box.innerHTML = lines.join('<br>');
  return healthData;
}

let activeBridgeTargetTabId = null;

async function listAllRunningBridgeTabs() {
  const out = [];
  try {
    const res = await chrome.storage.local.get(['askcpl_bridge_tabs']);
    const map = (res && res.askcpl_bridge_tabs && typeof res.askcpl_bridge_tabs === 'object') ? res.askcpl_bridge_tabs : {};
    for (const [tidStr, entry] of Object.entries(map)) {
      const tid = Number(tidStr);
      if (!tid || !entry || !entry.active) continue;
      try {
        const st = await chrome.tabs.sendMessage(tid, { action: 'get_bridge_status' });
        if (st && st.ok && st.running) {
          out.push({ tabId: tid, status: st, entry });
        }
      } catch (e) {}
    }
  } catch (e) {}
  return out;
}

async function findRunningBackgroundBridgeTab(excludeTabId = null) {
  const all = await listAllRunningBridgeTabs();
  return all.find((x) => x.tabId !== excludeTabId) || null;
}

function renderMultiTabRoster(allWorkers, currentTabId) {
  const rosterEl = document.getElementById('bridgeMultiTabList');
  if (!rosterEl) return;
  if (!allWorkers || allWorkers.length === 0) {
    rosterEl.style.display = 'none';
    rosterEl.innerHTML = '';
    return;
  }
  rosterEl.style.display = 'block';
  const rows = allWorkers.map((w) => {
    const plat = escapeHtml((w.status && w.status.platform) || (w.entry && w.entry.platform) || '?');
    const isCur = w.tabId === currentTabId;
    const jobTxt = (w.status && w.status.currentJob)
      ? `⚡ Day ${escapeHtml(String(w.status.currentJob.day || w.status.currentJob.job_id))}`
      : 'sẵn sàng';
    return `<div>🟢 <b>${plat.toUpperCase()}</b> (tab #${w.tabId}${isCur ? ' · tab này' : ''}) — ${jobTxt}</div>`;
  });
  rosterEl.innerHTML = `<strong>📡 Các Tab AI đang nối Bridge (${allWorkers.length}):</strong>` + rows.join('');
}

function renderRunningBridgeBox(box, resp, tabNote = '') {
  document.getElementById('bridgeStartBtn').style.display = 'none';
  document.getElementById('bridgeStopBtn').style.display = 'block';
  document.getElementById('bridgeStopBtn').textContent = `⏹ Dừng Bridge Worker (${resp.platform || 'tab này'})`;
  const hb = `Poll #${resp.pollCount || 0} · HTTP ${resp.lastHttpStatus ?? '...'} · via=${resp.via || '...'}`;
  const errHtml = resp.lastError ? `<br><span style="color:#b91c1c">⚠ ${escapeHtml(resp.lastError)}</span>` : '';
  box.innerHTML = `${resp.lastError ? '🟠' : '🟢'} <strong>Bridge Worker (${escapeHtml(resp.platform || '?')})</strong> · cổng ${resp.port}${tabNote}<br>` +
    `<small>${escapeHtml(hb)}</small>` +
    (resp.currentJob ? `<br>⚡ Đang chạy: Day ${escapeHtml(String(resp.currentJob.day || resp.currentJob.job_id))}` : '<br>Đang chờ lệnh từ AskCpl...') +
    errHtml;
}

function refreshBridgeUI() {
  activeBridgeTargetTabId = null;
  chrome.storage.local.get(['askcpl_bridge_port', 'askcpl_bridge_token', 'askcpl_bridge_platform', 'askcpl_bridge_sticky', 'askcpl_bridge_config'], (r) => {
    const savedPort = r.askcpl_bridge_port || r.askcpl_bridge_sticky?.port || r.askcpl_bridge_config?.port;
    const savedTok = r.askcpl_bridge_token || r.askcpl_bridge_sticky?.token || r.askcpl_bridge_config?.token;
    if (savedPort) document.getElementById('bridgePortInput').value = savedPort;
    if (savedTok && !document.getElementById('bridgeTokenInput').value.trim()) {
      document.getElementById('bridgeTokenInput').value = savedTok;
    } else if (r.askcpl_bridge_token) {
      document.getElementById('bridgeTokenInput').value = r.askcpl_bridge_token;
    }
    // Luôn giữ 'auto' khi chuyển giữa nhiều tab AI khác nhau (Gemini <-> DeepSeek <-> Grok) để không ép nhầm tên nền tảng của tab trước!
    document.getElementById('bridgePlatformSelect').value = 'auto';
  });
  chrome.tabs.query({ active: true, currentWindow: true }, async ([tab]) => {
    if (!tab) return;
    const box = document.getElementById('bridgeStatusBox');
    const startBtn = document.getElementById('bridgeStartBtn');
    const stopBtn = document.getElementById('bridgeStopBtn');
    const urlPlat = detectPlatformFromUrl(tab.url);
    const allWorkers = await listAllRunningBridgeTabs();
    renderMultiTabRoster(allWorkers, tab.id);

    try {
      const resp = await chrome.tabs.sendMessage(tab.id, { action: 'get_bridge_status' });
      if (resp && resp.running) {
        activeBridgeTargetTabId = tab.id;
        renderRunningBridgeBox(box, resp, '');
        return;
      }
    } catch (e) {}

    // QUAN TRỌNG CHO ĐA TAB (v2.2.0):
    // Nếu tab hiện tại LÀ một trang AI hỗ trợ (VD: DeepSeek/Grok) mà chưa bật Bridge,
    // BẮT BUỘC giữ nguyên nút "🔗 BẬT BRIDGE WORKER" cho tab này kể cả khi tab Gemini khác đã chạy ngầm!
    if (urlPlat) {
      startBtn.style.display = 'block';
      startBtn.textContent = `🔗 BẬT BRIDGE TRÊN TAB ${urlPlat.toUpperCase()} NÀY`;
      stopBtn.style.display = 'none';
      if (box) {
        const otherNote = allWorkers.length > 0
          ? `<br><span style="color:#15803d">✔ Đã có ${allWorkers.length} tab AI khác đang chạy ngầm — bấm nút trên để nối thêm <b>${escapeHtml(urlPlat)}</b> chạy song song/dự phòng!</span>`
          : '';
        box.innerHTML = `🟡 Phát hiện tab <b>${escapeHtml(urlPlat)}</b> chưa bật Bridge.${otherNote}`;
      }
      return;
    }

    // Chỉ khi đang đứng ở tab thường (không phải trang AI) mới hiển thị điều khiển của tab AI chạy ngầm
    const bgWorker = allWorkers[0] || null;
    if (bgWorker && bgWorker.status) {
      activeBridgeTargetTabId = bgWorker.tabId;
      renderRunningBridgeBox(box, bgWorker.status, ` <span style="color:#0369a1">(chạy ngầm ở tab #${bgWorker.tabId})</span>`);
      return;
    }

    startBtn.style.display = 'block';
    startBtn.textContent = '🔗 BẬT BRIDGE WORKER (NHẬN LỆNH TỪ ASKCPL)';
    stopBtn.style.display = 'none';
    if (box) {
      box.innerHTML = `⚪ Chưa bật Bridge Worker. Mở tab <b>gemini.google.com</b>, <b>chat.deepseek.com</b> hoặc <b>grok.com</b> để bật!`;
    }
  });
}

document.getElementById('bridgeStartBtn').addEventListener('click', async () => {
  const port = parseInt(document.getElementById('bridgePortInput').value, 10) || 5688;
  let token = document.getElementById('bridgeTokenInput').value.trim();
  const platform = document.getElementById('bridgePlatformSelect').value || 'auto';

  if (!token) {
    try {
      const clip = (await navigator.clipboard.readText()).trim();
      if (/^[a-f0-9]{24,64}$/i.test(clip)) {
        token = clip;
        document.getElementById('bridgeTokenInput').value = token;
      }
    } catch (e) {}
  }
  if (!token) {
    const msg = 'Ô Bridge Token đang trống! Hãy qua cửa sổ AskCpl bấm nút "🔗 Bật Bridge & Copy Token" rồi dán (Ctrl+V) vào ô Token trước khi bật.';
    document.getElementById('bridgeStatusBox').innerHTML = `⚠️ ${escapeHtml(msg)}`;
    showError(msg);
    return;
  }
  chrome.storage.local.set({ askcpl_bridge_port: port, askcpl_bridge_token: token, askcpl_bridge_platform: platform });

  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab) return;
  const urlPlat = detectPlatformFromUrl(tab.url);
  if (platform === 'auto' && !urlPlat) {
    const msg = 'Tab hiện tại không phải trang Web AI (Gemini/Grok/ChatGPT/Copilot/Claude/Perplexity/DeepSeek). Hãy chuyển sang tab gemini.google.com hoặc grok.com rồi bấm lại!';
    document.getElementById('bridgeStatusBox').innerHTML = `⚠️ ${escapeHtml(msg)}`;
    showError(msg);
    return;
  }

  try {
    await ensureContentScriptReady(tab);
    const resp = await chrome.tabs.sendMessage(tab.id, {
      action: 'start_bridge_worker',
      port, token, platform
    });
    if (resp && resp.ok) {
      document.getElementById('bridgeStartBtn').style.display = 'none';
      document.getElementById('bridgeStopBtn').style.display = 'block';
      document.getElementById('bridgeStatusBox').innerHTML = `🟢 Đã bật Bridge Worker trên <b>${escapeHtml(resp.platform || platform)}</b> (cổng ${port}). Đang đăng ký với AskCpl...`;
      document.getElementById('status').innerText = `🔗 Bridge Worker đang chạy (${resp.platform || platform})`;
      setTimeout(() => checkBridgeHealthBox(port), 700);
    } else {
      const errMsg = (resp && resp.error) || 'Không khởi động được Bridge Worker trên tab này.';
      document.getElementById('bridgeStatusBox').innerHTML = `❌ ${escapeHtml(errMsg)}`;
      showError(errMsg);
    }
  } catch (err) {
    const errMsg = String(err && err.message ? err.message : err);
    document.getElementById('bridgeStatusBox').innerHTML = `❌ ${escapeHtml(errMsg)}`;
    showError(errMsg);
  }
});

document.getElementById('bridgeStopBtn').addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  const targetId = activeBridgeTargetTabId || (tab ? tab.id : null);
  if (!targetId) return;
  chrome.tabs.sendMessage(targetId, { action: 'stop_bridge_worker' }).then(() => {
    activeBridgeTargetTabId = null;
    document.getElementById('bridgeStartBtn').style.display = 'block';
    document.getElementById('bridgeStopBtn').style.display = 'none';
    document.getElementById('bridgeStatusBox').innerText = '⏹ Đã dừng Bridge Worker.';
  }).catch(() => {});
});

document.getElementById('bridgeHealthBtn').addEventListener('click', async () => {
  const port = parseInt(document.getElementById('bridgePortInput').value, 10) || 5688;
  document.getElementById('bridgeStatusBox').innerText = '⏳ Đang kiểm tra 127.0.0.1:' + port + '...';
  await checkBridgeHealthBox(port);
});

// ── Auto name từ tiêu đề tab hiện tại ──
document.getElementById('extractAutoNameBtn').addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab) return;
  const title = (tab.title || 'extracted_page')
    .replace(/[-|–—]\s*(Copilot|Gemini|ChatGPT|Microsoft|Google)\s*$/i, '')
    .trim()
    .replace(/[\\/:*?"<>|]/g, '_')
    .replace(/\s+/g, '_')
    .slice(0, 60);
  const date = new Date().toISOString().slice(0, 10).replace(/-/g, '');
  document.getElementById('extractFilenameInput').value = `${title}_${date}.html`;
});

// ── Trích Xuất Logic ──
document.getElementById('extractBtn').addEventListener('click', async () => {
  const platform = document.getElementById('extractPlatformSelect').value;
  let filename = document.getElementById('extractFilenameInput').value.trim();
  filename = filename.replace(/[\\/:*?"<>|]+/g, '_').replace(/^\.+/, '').trim();
  if (!filename) filename = "extracted_page.html";
  if (!filename.endsWith('.html')) filename += '.html';

  const btn = document.getElementById('extractBtn');
  const extractStatus = document.getElementById('extractStatus');
  btn.disabled = true;
  btn.textContent = '⏳ Đang trích xuất...';
  extractStatus.style.display = 'none';
  document.getElementById('status').innerText = 'Đang trích xuất HTML từ trang...';
  
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab) {
    btn.disabled = false;
    btn.textContent = '📥 Trích xuất & Lưu File HTML';
    return;
  }

  try {
    await ensureContentScriptReady(tab);
    const resp = await chrome.tabs.sendMessage(tab.id, { 
      action: "extract_current_page", 
      platform: platform,
      filename: filename
    });
    btn.disabled = false;
    btn.textContent = '📥 Trích xuất & Lưu File HTML';
    const blockCount = resp && resp.blockCount ? resp.blockCount : '?';
    document.getElementById('status').innerText = `✅ Đã trích xuất ${blockCount} block hỏi/đáp → tải về Downloads!`;
    extractStatus.style.display = 'block';
    extractStatus.textContent = `✅ File: ${filename} — xem trong thanh tải xuống của trình duyệt.`;
  } catch (err) {
    btn.disabled = false;
    btn.textContent = '📥 Trích xuất & Lưu File HTML';
    showError(String(err && err.message ? err.message : 'Không tìm thấy Addon trên trang này. Hãy tải lại trang (F5).'));
  }
});
