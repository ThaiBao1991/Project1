/* mermaid_lite.js — Zero-dependency 100% offline SVG diagram renderer for AskCpl.
 * Renders flowchart TD/LR, graph TD/LR, and sequenceDiagram into clean responsive SVGs
 * without requiring internet/CDN. If full `window.mermaid` is ever loaded locally, defers to it.
 */
(function (global) {
  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  function wrapLines(text, maxChars, maxLines) {
    const limit = maxLines || 4;
    const words = String(text || "").trim().split(/\s+/);
    const lines = [];
    let cur = "";
    for (const w of words) {
      if (!cur) {
        cur = w;
      } else if ((cur + " " + w).length <= maxChars) {
        cur = cur + " " + w;
      } else {
        lines.push(cur);
        cur = w;
      }
    }
    if (cur) lines.push(cur);
    if (!lines.length) return [""];
    if (lines.length > limit) {
      const sliced = lines.slice(0, limit);
      sliced[limit - 1] = sliced[limit - 1].slice(0, Math.max(4, maxChars - 1)) + "…";
      return sliced;
    }
    return lines;
  }

  function parseNodeToken(tok) {
    const t = String(tok || "").trim();
    if (!t) return null;
    // Allow hyphenated IDs (e.g. web-app, db_main) and quoted/nested brackets
    const idMatch = t.match(/^([A-Za-z0-9_-]+)(.*)$/);
    if (!idMatch) return null;
    const id = idMatch[1];
    const rest = (idMatch[2] || "").trim();
    if (!rest) {
      return { id, label: id, shape: "rect" };
    }
    let rawLabel = id;
    let shape = "rect";
    if (rest.startsWith("((") && rest.endsWith("))")) {
      rawLabel = rest.slice(2, -2);
      shape = "round";
    } else if (rest.startsWith("([") && rest.endsWith("])")) {
      rawLabel = rest.slice(2, -2);
      shape = "round";
    } else if (rest.startsWith("[(") && rest.endsWith(")]")) {
      rawLabel = rest.slice(2, -2);
      shape = "rect";
    } else if (rest.startsWith("[") && rest.endsWith("]")) {
      rawLabel = rest.slice(1, -1);
      shape = "rect";
    } else if (rest.startsWith("(") && rest.endsWith(")")) {
      rawLabel = rest.slice(1, -1);
      shape = "round";
    } else if (rest.startsWith("{") && rest.endsWith("}")) {
      rawLabel = rest.slice(1, -1);
      shape = "diamond";
    } else {
      return null;
    }
    rawLabel = rawLabel.trim();
    if ((rawLabel.startsWith('"') && rawLabel.endsWith('"')) || (rawLabel.startsWith("'") && rawLabel.endsWith("'"))) {
      rawLabel = rawLabel.slice(1, -1);
    }
    const label = rawLabel.replace(/<br\s*\/?>/gi, " · ").replace(/\s+/g, " ").trim() || id;
    return { id, label, shape };
  }

  function renderSequenceDiagram(code) {
    const lines = code.split(/\r?\n/).map(l => l.trim()).filter(l => l && !l.startsWith("%%"));
    const participants = new Map();
    const order = [];
    const steps = [];

    function ensureParticipant(id, label) {
      const cleanId = String(id || "").trim();
      if (!cleanId) return;
      if (!participants.has(cleanId)) {
        participants.set(cleanId, label || cleanId);
        order.push(cleanId);
      } else if (label && participants.get(cleanId) === cleanId) {
        participants.set(cleanId, label);
      }
    }

    for (let i = 1; i < lines.length; i++) {
      const ln = lines[i];
      const partM = ln.match(/^(?:participant|actor)\s+([A-Za-z0-9_-]+)(?:\s+as\s+(.+))?$/i);
      if (partM) {
        ensureParticipant(partM[1], (partM[2] || partM[1]).trim().replace(/^["']|["']$/g, ""));
        continue;
      }
      const noteM = ln.match(/^Note\s+(?:(over|left of|right of)\s+)?([A-Za-z0-9_,-]+)\s*:\s*(.+)$/i);
      if (noteM) {
        const targets = noteM[2].split(",").map(s => s.trim()).filter(Boolean);
        targets.forEach(t => ensureParticipant(t));
        steps.push({ kind: "note", pos: (noteM[1] || "over").toLowerCase(), targets, text: noteM[3].trim() });
        continue;
      }
      const msgM = ln.match(/^([A-Za-z0-9_-]+)\s*(-->>|->>|-->|->|--x|-x)\s*\+?-?\s*([A-Za-z0-9_-]+)\s*:\s*(.*)$/i);
      if (msgM) {
        const from = msgM[1], arrow = msgM[2], to = msgM[3], label = msgM[4].trim();
        ensureParticipant(from);
        ensureParticipant(to);
        steps.push({ kind: "msg", from, to, dashed: arrow.startsWith("--"), label });
      }
    }

    if (order.length === 0) return null;

    const colW = 190, boxW = 150, boxH = 38, padX = 28, topY = 24, rowH = 44;
    const svgW = Math.max(460, padX * 2 + order.length * colW);
    const bodyStartY = topY + boxH + 24;
    const svgH = bodyStartY + Math.max(1, steps.length) * rowH + 54;
    const xOf = new Map();
    order.forEach((id, idx) => xOf.set(id, padX + idx * colW + colW / 2));

    const headerSvg = order.map(id => {
      const cx = xOf.get(id);
      const lbl = wrapLines(participants.get(id) || id, 20, 2);
      const startY = topY + boxH / 2 - ((lbl.length - 1) * 6) + 4;
      const tspans = lbl.map((l, idx) => `<tspan x="${cx}" dy="${idx === 0 ? 0 : 13}">${esc(l)}</tspan>`).join("");
      return `<line x1="${cx}" y1="${topY + boxH}" x2="${cx}" y2="${svgH - 22}" stroke="#334155" stroke-width="1.5" stroke-dasharray="5,5"/>` +
        `<rect x="${cx - boxW / 2}" y="${topY}" width="${boxW}" height="${boxH}" rx="8" fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>` +
        `<text x="${cx}" y="${startY}" text-anchor="middle" fill="#f1f5f9" font-size="12" font-family="Segoe UI,Arial">${tspans}</text>`;
    }).join("");

    const stepSvg = steps.map((st, idx) => {
      const y = bodyStartY + idx * rowH;
      if (st.kind === "note") {
        const xs = st.targets.map(t => xOf.get(t)).filter(v => typeof v === "number");
        const cx = xs.length ? (Math.min(...xs) + Math.max(...xs)) / 2 : svgW / 2;
        const nw = Math.max(150, Math.min(340, st.text.length * 7 + 24));
        return `<rect x="${cx - nw / 2}" y="${y - 14}" width="${nw}" height="26" rx="6" fill="#292524" stroke="#f59e0b" stroke-width="1.2"/>` +
          `<text x="${cx}" y="${y + 3}" text-anchor="middle" fill="#fde68a" font-size="11" font-family="Segoe UI,Arial">${esc(st.text.slice(0, 48))}</text>`;
      }
      const x1 = xOf.get(st.from), x2 = xOf.get(st.to);
      if (typeof x1 !== "number" || typeof x2 !== "number") return "";
      const dash = st.dashed ? ' stroke-dasharray="6,4"' : "";
      const lblText = st.label.length > 46 ? st.label.slice(0, 45) + "…" : st.label;
      if (x1 === x2) {
        return `<path d="M${x1},${y - 4} L${x1 + 42},${y - 4} L${x1 + 42},${y + 14} L${x1 + 4},${y + 14}" stroke="#60a5fa" stroke-width="1.8"${dash} fill="none" marker-end="url(#askcpl-arrow)"/>` +
          `<text x="${x1 + 48}" y="${y + 8}" fill="#cbd5e1" font-size="11" font-family="Segoe UI,Arial">${esc(lblText)}</text>`;
      }
      const dir = x2 > x1 ? 1 : -1;
      const mx = (x1 + x2) / 2;
      return `<line x1="${x1}" y1="${y + 6}" x2="${x2 - dir * 5}" y2="${y + 6}" stroke="#60a5fa" stroke-width="1.8"${dash} marker-end="url(#askcpl-arrow)"/>` +
        `<text x="${mx}" y="${y - 2}" text-anchor="middle" fill="#e2e8f0" font-size="11" font-family="Segoe UI,Arial">${esc(lblText)}</text>`;
    }).join("");

    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${svgW} ${svgH}" style="max-width:100%;height:auto;background:#0f172a;border-radius:10px;display:block;">` +
      `<defs><marker id="askcpl-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#60a5fa"/></marker></defs>` +
      `${headerSvg}${stepSvg}</svg>`;
  }

  function renderFlowchart(code) {
    const lines = code.split(/\r?\n/).map(l => l.trim()).filter(l => l && !l.startsWith("%%"));
    const isLR = /\b(?:LR|RL)\b/i.test(lines[0] || "");
    const nodes = new Map();
    const edges = [];

    for (let i = 1; i < lines.length; i++) {
      const ln = lines[i];
      if (/^(?:subgraph|end|style|classDef|class|linkStyle|direction)\b/i.test(ln)) continue;
      // Split chains: A[x] -->|"lbl"| B[y] --> C[z]
      const edgeRe = /\s*(?:-->|==>|-.->|---)\s*(?:\|([^|]+)\|\s*)?/g;
      const parts = [];
      const labels = [];
      let lastIdx = 0;
      let match;
      while ((match = edgeRe.exec(ln)) !== null) {
        parts.push(ln.slice(lastIdx, match.index).trim());
        labels.push((match[1] || "").replace(/^["']|["']$/g, "").trim());
        lastIdx = edgeRe.lastIndex;
      }
      parts.push(ln.slice(lastIdx).trim());

      if (parts.length >= 2) {
        for (let p = 0; p < parts.length; p++) {
          const parsed = parseNodeToken(parts[p]);
          if (parsed) {
            if (!nodes.has(parsed.id) || parsed.label !== parsed.id) nodes.set(parsed.id, parsed);
            parts[p] = parsed.id;
          }
        }
        for (let p = 0; p < parts.length - 1; p++) {
          if (nodes.has(parts[p]) && nodes.has(parts[p + 1])) {
            edges.push({ from: parts[p], to: parts[p + 1], label: labels[p] || "" });
          }
        }
      } else {
        const single = parseNodeToken(ln);
        if (single && !nodes.has(single.id)) nodes.set(single.id, single);
      }
    }

    if (nodes.size === 0) return null;

    // Assign layers via topological BFS
    const indeg = new Map();
    const adj = new Map();
    for (const id of nodes.keys()) { indeg.set(id, 0); adj.set(id, []); }
    for (const e of edges) {
      adj.get(e.from).push(e.to);
      indeg.set(e.to, (indeg.get(e.to) || 0) + 1);
    }
    const layer = new Map();
    const queue = [];
    for (const [id, d] of indeg.entries()) { if (d === 0) { queue.push(id); layer.set(id, 0); } }
    if (queue.length === 0) { const first = nodes.keys().next().value; queue.push(first); layer.set(first, 0); }
    let guard = 0;
    while (queue.length && guard < 500) {
      guard++;
      const cur = queue.shift();
      const l = layer.get(cur) || 0;
      for (const nxt of adj.get(cur) || []) {
        if (!layer.has(nxt)) {
          layer.set(nxt, l + 1);
          queue.push(nxt);
        }
      }
    }
    let maxLayer = 0;
    for (const id of nodes.keys()) {
      if (!layer.has(id)) layer.set(id, 0);
      maxLayer = Math.max(maxLayer, layer.get(id));
    }

    const groups = Array.from({ length: maxLayer + 1 }, () => []);
    for (const id of nodes.keys()) groups[layer.get(id)].push(id);

    const boxW = 204, boxH = 62, gapX = 52, gapY = 60, pad = 28;
    const pos = new Map();
    let svgW = 0, svgH = 0;

    if (!isLR) {
      const maxCols = Math.max(...groups.map(g => g.length));
      svgW = Math.max(440, pad * 2 + maxCols * boxW + (maxCols - 1) * gapX);
      svgH = pad * 2 + groups.length * boxH + (groups.length - 1) * gapY;
      groups.forEach((g, r) => {
        const rowW = g.length * boxW + (g.length - 1) * gapX;
        const startX = (svgW - rowW) / 2;
        g.forEach((id, c) => pos.set(id, { x: startX + c * (boxW + gapX), y: pad + r * (boxH + gapY) }));
      });
    } else {
      const maxRows = Math.max(...groups.map(g => g.length));
      svgW = pad * 2 + groups.length * boxW + (groups.length - 1) * gapX;
      svgH = Math.max(220, pad * 2 + maxRows * boxH + (maxRows - 1) * gapY);
      groups.forEach((g, c) => {
        const colH = g.length * boxH + (g.length - 1) * gapY;
        const startY = (svgH - colH) / 2;
        g.forEach((id, r) => pos.set(id, { x: pad + c * (boxW + gapX), y: startY + r * (boxH + gapY) }));
      });
    }

    const edgeSvg = edges.map(e => {
      const a = pos.get(e.from), b = pos.get(e.to);
      if (!a || !b) return "";
      const x1 = isLR ? a.x + boxW : a.x + boxW / 2;
      const y1 = isLR ? a.y + boxH / 2 : a.y + boxH;
      const x2 = isLR ? b.x : b.x + boxW / 2;
      const y2 = isLR ? b.y + boxH / 2 : b.y;
      const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
      let lbl = "";
      if (e.label) {
        const shortLbl = e.label.length > 34 ? e.label.slice(0, 33) + "…" : e.label;
        const lblW = Math.max(76, Math.min(220, shortLbl.length * 6.5 + 16));
        lbl = `<rect x="${mx - lblW / 2}" y="${my - 10}" width="${lblW}" height="19" rx="4" fill="#0f172a" stroke="#334155"/>` +
          `<text x="${mx}" y="${my + 3}" text-anchor="middle" fill="#cbd5e1" font-size="10" font-family="Segoe UI,Arial">${esc(shortLbl)}</text>`;
      }
      return `<path d="M${x1},${y1} L${x2},${y2}" stroke="#60a5fa" stroke-width="2" fill="none" marker-end="url(#askcpl-arrow)"/>${lbl}`;
    }).join("");

    const nodeSvg = Array.from(nodes.values()).map(n => {
      const p = pos.get(n.id);
      const textLines = wrapLines(n.label, 26, 4);
      const rx = n.shape === "round" ? 26 : 8;
      const stroke = n.shape === "diamond" ? "#f59e0b" : "#38bdf8";
      const fill = n.shape === "diamond" ? "#292524" : "#1e293b";
      const lineStep = 13;
      const startY = p.y + boxH / 2 - ((textLines.length - 1) * (lineStep / 2)) + 4;
      const tspans = textLines.map((ln, idx) => `<tspan x="${p.x + boxW / 2}" dy="${idx === 0 ? 0 : lineStep}">${esc(ln)}</tspan>`).join("");
      return `<g><rect x="${p.x}" y="${p.y}" width="${boxW}" height="${boxH}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="1.6"/>` +
        `<text x="${p.x + boxW / 2}" y="${startY}" text-anchor="middle" fill="#f1f5f9" font-size="11.5" font-family="Segoe UI,Arial">${tspans}</text></g>`;
    }).join("");

    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${svgW} ${svgH}" style="max-width:100%;height:auto;background:#0f172a;border-radius:10px;display:block;">` +
      `<defs><marker id="askcpl-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#60a5fa"/></marker></defs>` +
      `${edgeSvg}${nodeSvg}</svg>`;
  }

  function renderDiagram(code) {
    const firstLine = (String(code || "").split(/\r?\n/).find(l => l.trim() && !l.trim().startsWith("%%")) || "").trim();
    if (/^sequenceDiagram\b/i.test(firstLine)) {
      return renderSequenceDiagram(code);
    }
    return renderFlowchart(code);
  }

  function renderAll(root) {
    const els = (root || document).querySelectorAll(".mermaid");
    els.forEach(el => {
      if (el.dataset.rendered === "1") return;
      const code = (el.textContent || "").trim();
      if (!code) return;
      if (global.mermaid && typeof global.mermaid.render === "function") {
        el.dataset.rendered = "1";
        return;
      }
      const svg = renderDiagram(code);
      if (svg) {
        el.innerHTML = svg;
        el.dataset.rendered = "1";
      } else {
        el.innerHTML = `<pre class="mermaid-fallback">${esc(code)}</pre>`;
        el.dataset.rendered = "1";
      }
    });
  }

  global.AskCplMermaidLite = { renderAll, renderFlowchart, renderSequenceDiagram, renderDiagram };
})(window);
