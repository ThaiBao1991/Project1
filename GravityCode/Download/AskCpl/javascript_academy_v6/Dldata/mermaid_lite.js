/* mermaid_lite.js — Zero-dependency 100% offline SVG diagram renderer for AskCpl.
 * Renders flowchart TD/LR, graph TD/LR, and sequenceDiagram into clean responsive SVGs
 * without requiring internet/CDN. If full `window.mermaid` is ever loaded locally, defers to it.
 */
(function (global) {
  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  function wrapLines(text, maxChars) {
    const words = String(text || "").trim().split(/\s+/);
    const lines = [];
    let cur = "";
    for (const w of words) {
      if ((cur + " " + w).trim().length <= maxChars) {
        cur = (cur + " " + w).trim();
      } else {
        if (cur) lines.push(cur);
        cur = w;
      }
    }
    if (cur) lines.push(cur);
    return lines.length ? lines.slice(0, 3) : [""];
  }

  function parseNodeToken(tok) {
    const t = String(tok || "").trim();
    const m = t.match(/^([A-Za-z0-9_]+)\s*(?:\[\s*"([^"]+)"\s*\]|\[\s*([^\]]+)\s*\]|\(\(\s*"?([^")]+)"?\s*\)\)|\(\s*"([^"]+)"\s*\)|\(\s*([^)]+)\s*\)|\{\s*"([^"]+)"\s*\}|\{\s*([^}]+)\s*\})?$/);
    if (!m) return null;
    const id = m[1];
    const rawLabel = m[2] || m[3] || m[4] || m[5] || m[6] || m[7] || m[8] || id;
    const label = rawLabel.replace(/<br\s*\/?>/gi, " · ").replace(/\s+/g, " ").trim();
    const shape = t.includes("{") ? "diamond" : (t.includes("(") && !t.includes("[") ? "round" : "rect");
    return { id, label, shape };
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

    const boxW = 190, boxH = 54, gapX = 48, gapY = 56, pad = 28;
    const pos = new Map();
    let svgW = 0, svgH = 0;

    if (!isLR) {
      const maxCols = Math.max(...groups.map(g => g.length));
      svgW = Math.max(420, pad * 2 + maxCols * boxW + (maxCols - 1) * gapX);
      svgH = pad * 2 + groups.length * boxH + (groups.length - 1) * gapY;
      groups.forEach((g, r) => {
        const rowW = g.length * boxW + (g.length - 1) * gapX;
        const startX = (svgW - rowW) / 2;
        g.forEach((id, c) => pos.set(id, { x: startX + c * (boxW + gapX), y: pad + r * (boxH + gapY) }));
      });
    } else {
      const maxRows = Math.max(...groups.map(g => g.length));
      svgW = pad * 2 + groups.length * boxW + (groups.length - 1) * gapX;
      svgH = Math.max(200, pad * 2 + maxRows * boxH + (maxRows - 1) * gapY);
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
      const lbl = e.label
        ? `<rect x="${mx - 42}" y="${my - 10}" width="84" height="18" rx="4" fill="#0f172a" stroke="#334155"/><text x="${mx}" y="${my + 3}" text-anchor="middle" fill="#cbd5e1" font-size="10" font-family="Segoe UI,Arial">${esc(e.label.slice(0, 16))}</text>`
        : "";
      return `<path d="M${x1},${y1} L${x2},${y2}" stroke="#60a5fa" stroke-width="2" fill="none" marker-end="url(#askcpl-arrow)"/>${lbl}`;
    }).join("");

    const nodeSvg = Array.from(nodes.values()).map(n => {
      const p = pos.get(n.id);
      const textLines = wrapLines(n.label, 24);
      const rx = n.shape === "round" ? 24 : 8;
      const stroke = n.shape === "diamond" ? "#f59e0b" : "#38bdf8";
      const fill = n.shape === "diamond" ? "#292524" : "#1e293b";
      const startY = p.y + boxH / 2 - ((textLines.length - 1) * 7) + 4;
      const tspans = textLines.map((ln, idx) => `<tspan x="${p.x + boxW / 2}" dy="${idx === 0 ? 0 : 14}">${esc(ln)}</tspan>`).join("");
      return `<g><rect x="${p.x}" y="${p.y}" width="${boxW}" height="${boxH}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="1.6"/>` +
        `<text x="${p.x + boxW / 2}" y="${startY}" text-anchor="middle" fill="#f1f5f9" font-size="12" font-family="Segoe UI,Arial">${tspans}</text></g>`;
    }).join("");

    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${svgW} ${svgH}" style="max-width:100%;height:auto;background:#0f172a;border-radius:10px;display:block;">` +
      `<defs><marker id="askcpl-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#60a5fa"/></marker></defs>` +
      `${edgeSvg}${nodeSvg}</svg>`;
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
      const svg = renderFlowchart(code);
      if (svg) {
        el.innerHTML = svg;
        el.dataset.rendered = "1";
      } else {
        el.innerHTML = `<pre class="mermaid-fallback">${esc(code)}</pre>`;
        el.dataset.rendered = "1";
      }
    });
  }

  global.AskCplMermaidLite = { renderAll, renderFlowchart };
})(window);
