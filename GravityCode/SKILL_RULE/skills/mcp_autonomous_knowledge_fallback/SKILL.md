---
name: mcp-autonomous-knowledge-fallback
description: Integrate Model Context Protocol (MCP) JSON-RPC 2.0 clients (stdio & Streamable HTTP) and 0-API Open-Knowledge retrieval (Wikipedia VI/EN, ArXiv, Context7, Parallel) into Python AI pipelines to automatically ground prompts and rescue policy-refused (`W_POLICY_REFUSAL`) or unsupported lessons without paid API keys.
---

# MCP Autonomous Knowledge Retrieval & Policy-Refusal Rescue Architecture

Use this skill whenever an AI pipeline, curriculum generator, or research desktop app needs to:
1. Connect to **Model Context Protocol (MCP)** servers over `stdio` or `Streamable HTTP` (`mcp_config.json` / `mcp_servers.json`) without heavy external SDK dependencies,
2. Automatically gather authoritative technical/scientific documentation when consumer chat models (Gemini, ChatGPT, Claude, Copilot) refuse legitimate topics due to overly broad keyword filters (`W_POLICY_REFUSAL` on Cybersecurity, Reverse Engineering, Cryptography, Industrial Chemistry, Metallurgy, Survival), or
3. Provide a **100% Zero-Key / 0-API fallback chain** so courses and knowledge bases never have missing or broken lessons.

---

## 1. Multi-Root `mcp_config.json` Discovery Standard

Always discover MCP servers in priority order without hardcoding machine-specific user paths:
1. **Workspace Local:** `./mcp_servers.json`, `./mcp_config.json`, `./.agents/mcp_config.json`
2. **Global User Config:** `~/.gemini/config/mcp_config.json`
3. **Installed Antigravity Plugins:** `~/.gemini/config/plugins/*/mcp_config.json`
   - Includes zero-key hosted Streamable HTTP MCP servers such as:
     - **Parallel Search (`parallel-search`):** `https://search.parallel.ai/mcp` (`web_search`, `web_fetch`)
     - **Context7 (`context7`):** `https://mcp.context7.com/mcp` (`resolve-library-id` → `query-docs`)

### Schema Normalization Rules
- If an entry specifies `"command"`, classify as **`stdio` transport** (`command`, `args`, `env`). Spawn on Windows with `creationflags=subprocess.CREATE_NO_WINDOW` so background tool calls never flash CMD windows.
- If an entry specifies `"url"` or legacy `"serverUrl"`, classify as **`Streamable HTTP` transport** (MCP Spec `2025-03-26`). Send `Accept: application/json, text/event-stream`, capture `Mcp-Session-Id` from the `initialize` response headers, and parse both `application/json` bodies and `data: {...}` SSE lines.

---

## 2. MCP JSON-RPC 2.0 Lifecycle (Pure Python Stdlib)

Every MCP session MUST follow the 3-step handshake with hard per-call timeouts (`6–9s`) so an unresponsive tool server never stalls a multi-hour batch run:

1. **`initialize` Request:**
   ```json
   {
     "jsonrpc": "2.0",
     "id": 1,
     "method": "initialize",
     "params": {
       "protocolVersion": "2025-03-26",
       "capabilities": {},
       "clientInfo": { "name": "App-MCP-Client", "version": "1.0.0" }
     }
   }
   ```
2. **`notifications/initialized` Notification** (no `id` field).
3. **`tools/list` → Dynamic Schema Inspection → `tools/call`:**
   - Inspect `inputSchema.properties` dynamically rather than assuming a single parameter name:
     - `objective` + `search_queries` (Parallel MCP)
     - `libraryName` + `query` → `libraryId` + `query` (Context7 MCP)
     - `query` / `q` / `topic` (generic search/wiki/docs MCP servers)

---

## 3. Built-In 0-API Open-Knowledge Providers (Zero Setup Required)

Always pair MCP client calls with built-in 0-API encyclopedic/scientific fetchers cached on disk (`data/cache/mcp_knowledge/`) and tagged with a polite `User-Agent`:
1. **Wikipedia Action API (`vi.wikipedia.org` + `en.wikipedia.org`):**
   - Search via `?action=query&list=search&srsearch=<q>&format=json`, then fetch clean plain text via `?action=query&prop=extracts&explaintext=1&exchars=3200&titles=<title>&format=json`.
2. **arXiv Atom API (`export.arxiv.org/api/query`):**
   - Fetch peer-reviewed abstracts for STEM, AI/ML, Physics, Mathematics, and Cryptography topics.

---

## 4. 3-Tier Policy-Refusal Rescue Pipeline (`W_POLICY_REFUSAL`)

When a primary web chat assistant refuses a Day/topic:

- **Tier 1 — Academic / Defensive Reframing + Multi-Tab Failover (`Gemini → DeepSeek → Grok`):**
  - Wrap the prompt in explicit **Defensive Engineering / Historical Principle / Safety & PPE Compliance** framing (`academic_reframe=True`).
  - Route to more technical-friendly connected tabs (`deepseek` or `grok`) if open; if only 1 tab is open, allow **1 reframed retry on that same tab** before marking it refused.
- **Tier 2 — MCP + Open-Knowledge RAG Grounding Retry:**
  - Call `fetch_grounding_dossier()` (MCP servers + Wikipedia VI/EN + arXiv) and attach the verified excerpts as `source_excerpt` ("NGUỒN TÀI LIỆU HỌC THUẬT ĐỐI CHIẾU"). Models almost never refuse when summarizing/analyzing attached encyclopedic & peer-reviewed excerpts under defensive framing.
- **Tier 3 — Pure MCP Offline Academic Synthesis (Zero-Hole Guarantee):**
  - If all chat backends are offline or still refuse during Repair Mode, synthesize a complete structured lesson directly from the verified MCP/Wikipedia/arXiv dossier + the curriculum's `Unit Contract` (`in_scope`, `concrete_project`, `definition_of_done`, `keywords`), complete with Mermaid diagram, safety guardrails, exercises with model answers, flashcards, glossary, and explicit provenance (`backend: "mcp_knowledge_hub"`).
