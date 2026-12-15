/* AskCpl Offline Exercise & Note Editor — 100% Zero-CDN Local Controller */
(function () {
  "use strict";

  const cfg = window.__ASKCPL_EDITOR_CONFIG__ || {};
  const DAY = String(cfg.day || "");
  const TARGET_DIR = String(cfg.targetDir || "");
  const SERVER_TOKEN = String(cfg.serverToken || "");

  const editorEl = document.getElementById("editor");
  const previewEl = document.getElementById("preview-body");
  const statusLabel = document.getElementById("status-label");
  const debugPanel = document.getElementById("debug-panel");

  function escHtml(s) {
    return String(s || "").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function sanitizeHtml(rawHtml) {
    const tpl = document.createElement("template");
    tpl.innerHTML = String(rawHtml || "");
    const forbidden = tpl.content.querySelectorAll("script, iframe, object, embed, link, meta, base");
    forbidden.forEach(function (el) { el.remove(); });
    tpl.content.querySelectorAll("*").forEach(function (el) {
      Array.from(el.attributes).forEach(function (attr) {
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

  function notify(message, kind) {
    const container = document.getElementById("toast-container");
    if (!container) return;
    const item = document.createElement("div");
    item.className = "toast toast-" + (kind || "info");
    item.textContent = String(message || "");
    container.appendChild(item);
    setTimeout(function () {
      item.remove();
    }, 3200);
  }

  function addDebugLog(msg) {
    if (!debugPanel) return;
    const line = document.createElement("div");
    const time = new Date().toLocaleTimeString();
    line.textContent = "[" + time + "] " + String(msg || "");
    debugPanel.appendChild(line);
    debugPanel.scrollTop = debugPanel.scrollHeight;
  }

  function authHeaders(extra) {
    const headers = Object.assign({}, extra || {});
    if (SERVER_TOKEN) {
      headers["X-AskCpl-Token"] = SERVER_TOKEN;
    }
    return headers;
  }

  function syncPreview() {
    if (!editorEl || !previewEl) return;
    previewEl.innerHTML = sanitizeHtml(editorEl.innerHTML);
  }

  function insertHtmlAtCursor(html) {
    if (!editorEl) return;
    editorEl.focus();
    const safe = sanitizeHtml(html);
    if (document.queryCommandSupported && document.queryCommandSupported("insertHTML")) {
      document.execCommand("insertHTML", false, safe);
    } else {
      editorEl.insertAdjacentHTML("beforeend", safe);
    }
    syncPreview();
  }

  function insertCodeBlock() {
    if (!editorEl) return;
    editorEl.focus();
    const sel = window.getSelection ? String(window.getSelection()) : "";
    const codeText = sel && sel.trim() ? sel : "// Nhập mã nguồn tại đây...";
    insertHtmlAtCursor('<pre class="ql-syntax"><code>' + escHtml(codeText) + "</code></pre><p><br></p>");
  }

  function uploadFile(file, callback) {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("target_dir", TARGET_DIR);
    notify("Đang tải lên " + (file.name || "tệp") + "...", "info");

    fetch("/upload", {
      method: "POST",
      headers: authHeaders(),
      body: formData
    })
      .then(function (resp) { return resp.json(); })
      .then(function (data) {
        if (data.error) {
          notify("Lỗi tải lên: " + data.error, "danger");
          addDebugLog("Upload error: " + data.error);
        } else {
          callback(data.url, data.type, data.filename);
          notify("Đã đính kèm " + data.filename, "success");
          addDebugLog("Uploaded: " + data.filename + " -> " + data.url);
        }
      })
      .catch(function (err) {
        notify("Lỗi kết nối khi tải lên!", "danger");
        addDebugLog("Upload exception: " + err.message);
      });
  }

  function bindToolbar() {
    document.querySelectorAll("[data-cmd]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const cmd = btn.getAttribute("data-cmd");
        const val = btn.getAttribute("data-val") || null;
        editorEl.focus();
        if (cmd === "createLink") {
          const url = window.prompt("Nhập đường dẫn (https://...):", "https://");
          if (url && /^https?:\/\//i.test(url.trim())) {
            document.execCommand("createLink", false, url.trim());
          }
        } else {
          document.execCommand(cmd, false, val);
        }
        syncPreview();
      });
    });

    const headingSel = document.getElementById("tb-heading");
    if (headingSel) {
      headingSel.addEventListener("change", function () {
        editorEl.focus();
        document.execCommand("formatBlock", false, headingSel.value || "p");
        syncPreview();
      });
    }

    const codeBtn = document.getElementById("tb-code-block");
    if (codeBtn) {
      codeBtn.addEventListener("click", insertCodeBlock);
    }

    const mediaBtn = document.getElementById("tb-media-btn");
    const mediaInput = document.getElementById("media-input");
    if (mediaBtn && mediaInput) {
      mediaBtn.addEventListener("click", function () { mediaInput.click(); });
      mediaInput.addEventListener("change", function () {
        if (!mediaInput.files || !mediaInput.files.length) return;
        const file = mediaInput.files[0];
        uploadFile(file, function (url, type, filename) {
          const safeUrl = escHtml(url);
          const safeName = escHtml(filename);
          if (type === "image") {
            insertHtmlAtCursor('<p><img src="/' + safeUrl.replace(/^\/+/, "") + '" alt="' + safeName + '"></p><p><br></p>');
          } else if (type === "audio") {
            insertHtmlAtCursor('<p><audio controls><source src="' + safeUrl + '"></audio></p><p><br></p>');
          } else if (type === "video") {
            insertHtmlAtCursor('<p><video controls width="100%"><source src="' + safeUrl + '"></video></p><p><br></p>');
          } else {
            insertHtmlAtCursor('<p><a href="' + safeUrl + '" download>' + safeName + "</a></p>");
          }
        });
        mediaInput.value = "";
      });
    }

    const attachBtn = document.getElementById("custom-attachment-btn");
    const fileInput = document.getElementById("file-input");
    if (attachBtn && fileInput) {
      attachBtn.addEventListener("click", function () { fileInput.click(); });
      fileInput.addEventListener("change", function () {
        if (!fileInput.files || !fileInput.files.length) return;
        const file = fileInput.files[0];
        uploadFile(file, function (url, _type, filename) {
          const ext = String(filename || "").split(".").pop().toLowerCase();
          let icon = "📁";
          if (["zip", "rar", "7z"].includes(ext)) icon = "📦";
          if (["py", "js", "html", "css", "json", "md"].includes(ext)) icon = "📄";
          const safeUrl = escHtml(url);
          const safeName = escHtml(filename);
          const btnHtml =
            '<div class="ex-file" style="margin-bottom: 15px;">' +
            '<a href="' + safeUrl + '" download style="display:inline-block;padding:10px 15px;background:#2ea043;color:white;text-decoration:none;border-radius:5px;font-weight:bold;">' +
            icon + " Tải xuống file đính kèm: " + safeName +
            "</a></div><p><br></p>";
          insertHtmlAtCursor(btnHtml);
        });
        fileInput.value = "";
      });
    }
  }

  function saveContent() {
    addDebugLog("Bắt đầu lưu bài tập...");
    const btn = document.getElementById("btn-save");
    const originalText = btn.textContent;
    btn.textContent = "⏳ Đang lưu...";
    btn.disabled = true;

    try {
      const htmlContent = sanitizeHtml(editorEl.innerHTML);
      const isCompleted = !!document.getElementById("chk-completed").checked;
      const mode = document.getElementById("select-mode").value;
      const payload = {
        day: DAY,
        target_dir: TARGET_DIR,
        html_content: htmlContent,
        is_completed: isCompleted,
        mode: mode
      };
      addDebugLog("Day: " + DAY + " | Mode: " + mode + " | Length: " + htmlContent.length);

      fetch("/save", {
        method: "POST",
        headers: authHeaders({ "Content-Type": "application/json" }),
        body: JSON.stringify(payload)
      })
        .then(function (resp) {
          addDebugLog("HTTP " + resp.status + " " + resp.statusText);
          return resp.json();
        })
        .then(function (data) {
          btn.textContent = originalText;
          btn.disabled = false;
          if (data.error) {
            addDebugLog("Lỗi server: " + data.error);
            notify("Lỗi: " + data.error, "danger");
          } else {
            addDebugLog("Lưu bài tập hoàn tất!");
            if (statusLabel) {
              statusLabel.style.display = "inline-block";
              setTimeout(function () { statusLabel.style.display = "none"; }, 3000);
            }
            notify("Đã lưu bài tập thành công!", "success");
          }
        })
        .catch(function (err) {
          btn.textContent = originalText;
          btn.disabled = false;
          addDebugLog("Lỗi kết nối /save: " + err.message);
          notify("Lỗi kết nối khi lưu!", "danger");
        });
    } catch (e) {
      btn.textContent = originalText;
      btn.disabled = false;
      addDebugLog("Lỗi JS trước khi gửi /save: " + e.message);
      notify("Lỗi trình soạn thảo: " + e.message, "danger");
    }
  }

  if (editorEl) {
    editorEl.innerHTML = sanitizeHtml(editorEl.innerHTML);
    editorEl.addEventListener("input", syncPreview);
    editorEl.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
        e.preventDefault();
        saveContent();
      }
    });
  }

  const saveBtn = document.getElementById("btn-save");
  if (saveBtn) {
    saveBtn.addEventListener("click", saveContent);
  }
  window.saveContent = saveContent;

  bindToolbar();
  syncPreview();
  addDebugLog("Trình soạn thảo Offline (0-CDN) sẵn sàng.");
})();
