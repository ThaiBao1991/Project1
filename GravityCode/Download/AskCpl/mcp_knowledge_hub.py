"""MCP (Model Context Protocol) Client & 0-API Open-Knowledge Rescue Hub for AskCpl (v2.2.0).

Solves unsupported / policy-refused Days (`W_POLICY_REFUSAL`) without paid API keys by:
  1. Discovering standard `mcp_config.json` / `mcp_servers.json` files across:
       - Project workspace (`mcp_servers.json`, `.agents/mcp_config.json`)
       - Global Antigravity config (`~/.gemini/config/mcp_config.json`)
       - Installed Antigravity MCP plugins (`~/.gemini/config/plugins/*/mcp_config.json`,
         e.g. `Parallel` `https://search.parallel.ai/mcp` & `Context7` `https://mcp.context7.com/mcp`)
  2. Speaking pure-stdlib **MCP JSON-RPC 2.0** over BOTH:
       - **Stdio Transport** (`command` + `args` + `env`: `initialize` -> `tools/list` -> `tools/call`)
       - **Streamable HTTP Transport** (`url` / `serverUrl`: JSON + `text/event-stream` SSE frames + `Mcp-Session-Id`)
  3. Providing built-in **0-API Open Knowledge Providers** (Wikipedia Tiếng Việt + English REST/Action API,
     Wikibooks, and ArXiv Atom API) with local disk caching (`data/cache/mcp_knowledge/`) so knowledge
     retrieval always works out-of-the-box even with zero external MCP servers!
  4. Synthesizing a complete, audit-compliant Canonical Structured Lesson (`[SECTION:SUMMARY]..[SECTION:GLOSSARY]`
     + Mermaid diagram + Flashcards + `[HOÀN_TẤT_BÀI]`) when all chat platforms refuse a topic.
"""

from __future__ import annotations

import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess
import threading
import time
from typing import Any, Callable
import urllib.error
import urllib.parse
import urllib.request
import uuid
import xml.etree.ElementTree as ET

from prompt_adapter import END_MARKER

MCP_PROTOCOL_VERSION = "2025-03-26"
USER_AGENT = "AskCplKnowledgeHub/2.2 (Educational Offline Research; +https://localhost)"


def _clean_html_tags(raw_html: str) -> str:
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw_html or "", flags=re.I | re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


# ── 1. MCP Server Configuration Discovery ────────────────────────────────────

def discover_mcp_servers(extra_config_paths: list[str | Path] | None = None) -> dict[str, dict[str, Any]]:
    """Discover configured MCP servers (`stdio` and `Streamable HTTP`) across workspace, global & plugins."""
    base_dir = Path(__file__).resolve().parent
    home = Path(os.path.expanduser("~"))
    candidates: list[Path] = []
    for p in (extra_config_paths or []):
        if p:
            candidates.append(Path(p))
    candidates.extend([
        base_dir / "mcp_servers.json",
        base_dir / "mcp_config.json",
        base_dir / ".agents" / "mcp_config.json",
        home / ".gemini" / "config" / "mcp_config.json",
    ])
    plugins_dir = home / ".gemini" / "config" / "plugins"
    if plugins_dir.is_dir():
        try:
            for sub in sorted(plugins_dir.iterdir()):
                cfg_file = sub / "mcp_config.json"
                if cfg_file.is_file():
                    candidates.append(cfg_file)
        except OSError:
            pass

    discovered: dict[str, dict[str, Any]] = {}
    for path in candidates:
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        servers = data.get("mcpServers") if isinstance(data, dict) else None
        if not isinstance(servers, dict):
            continue
        for name, spec in servers.items():
            if not isinstance(spec, dict) or spec.get("disabled") is True:
                continue
            norm_name = str(name).strip()
            if not norm_name or norm_name in discovered:
                continue
            cmd = str(spec.get("command") or "").strip()
            url = str(spec.get("url") or spec.get("serverUrl") or "").strip()
            if cmd:
                discovered[norm_name] = {
                    "name": norm_name,
                    "transport": "stdio",
                    "command": cmd,
                    "args": [str(a) for a in (spec.get("args") or [])],
                    "env": {str(k): str(v) for k, v in (spec.get("env") or {}).items()},
                    "source": str(path),
                }
            elif url.startswith(("http://", "https://")):
                discovered[norm_name] = {
                    "name": norm_name,
                    "transport": "http",
                    "url": url,
                    "headers": {str(k): str(v) for k, v in (spec.get("headers") or {}).items()},
                    "source": str(path),
                }
    return discovered


# ── 2. Pure-Stdlib MCP JSON-RPC 2.0 Clients (`stdio` & `Streamable HTTP`) ────

class StdioMCPClient:
    """Lightweight JSON-RPC 2.0 MCP client over subprocess `stdio` with hard per-call timeouts."""

    def __init__(
        self,
        command: str,
        args: list[str] | None = None,
        env: dict[str, str] | None = None,
        *,
        timeout_sec: float = 8.0,
    ) -> None:
        self.command = command
        self.args = list(args or [])
        self.env = dict(env or {})
        self.timeout_sec = max(2.0, float(timeout_sec))
        self._proc: subprocess.Popen[bytes] | None = None
        self._next_id = 1
        self._stdout_lines: list[bytes] = []
        self._line_cond = threading.Condition()
        self._reader_thread: threading.Thread | None = None

    def __enter__(self) -> "StdioMCPClient":
        self.connect()
        return self

    def __exit__(self, *_exc: Any) -> None:
        self.close()

    def connect(self) -> dict[str, Any]:
        merged_env = os.environ.copy()
        merged_env.update(self.env)
        creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        self._proc = subprocess.Popen(
            [self.command, *self.args],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            env=merged_env,
            creationflags=creationflags,
        )

        def _reader() -> None:
            assert self._proc is not None and self._proc.stdout is not None
            try:
                for raw_line in iter(self._proc.stdout.readline, b""):
                    line = raw_line.strip()
                    if not line:
                        continue
                    with self._line_cond:
                        self._stdout_lines.append(line)
                        self._line_cond.notify_all()
            except Exception:
                pass
            finally:
                with self._line_cond:
                    self._line_cond.notify_all()

        self._reader_thread = threading.Thread(target=_reader, daemon=True)
        self._reader_thread.start()

        init_res = self.request(
            "initialize",
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "AskCpl-MCP-Client", "version": "2.2.0"},
            },
        )
        self.notify("notifications/initialized", {})
        return init_res

    def notify(self, method: str, params: dict[str, Any] | None = None) -> None:
        if not self._proc or not self._proc.stdin:
            return
        msg: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        raw = (json.dumps(msg, ensure_ascii=False) + "\n").encode("utf-8")
        try:
            self._proc.stdin.write(raw)
            self._proc.stdin.flush()
        except Exception:
            pass

    def request(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        if not self._proc or not self._proc.stdin:
            raise RuntimeError("stdio_mcp_not_connected")
        req_id = self._next_id
        self._next_id += 1
        msg: dict[str, Any] = {"jsonrpc": "2.0", "id": req_id, "method": method}
        if params is not None:
            msg["params"] = params
        raw = (json.dumps(msg, ensure_ascii=False) + "\n").encode("utf-8")
        self._proc.stdin.write(raw)
        self._proc.stdin.flush()

        deadline = time.time() + self.timeout_sec
        with self._line_cond:
            while True:
                for idx, line in enumerate(list(self._stdout_lines)):
                    try:
                        parsed = json.loads(line.decode("utf-8", errors="replace"))
                    except json.JSONDecodeError:
                        self._stdout_lines.pop(idx)
                        break
                    if isinstance(parsed, dict) and parsed.get("id") == req_id:
                        self._stdout_lines.pop(idx)
                        if "error" in parsed:
                            raise RuntimeError(f"mcp_rpc_error: {parsed['error']}")
                        res = parsed.get("result")
                        return res if isinstance(res, dict) else {"value": res}
                rem = deadline - time.time()
                if rem <= 0 or (self._proc.poll() is not None and not self._stdout_lines):
                    raise TimeoutError(f"mcp_stdio_timeout_{method}")
                self._line_cond.wait(timeout=min(0.25, rem))

    def list_tools(self) -> list[dict[str, Any]]:
        res = self.request("tools/list", {})
        tools = res.get("tools")
        return [t for t in tools if isinstance(t, dict)] if isinstance(tools, list) else []

    def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> str:
        res = self.request("tools/call", {"name": name, "arguments": arguments or {}})
        return _extract_mcp_tool_text(res)

    def close(self) -> None:
        proc = self._proc
        self._proc = None
        if proc is not None:
            try:
                if proc.stdin:
                    proc.stdin.close()
            except Exception:
                pass
            try:
                proc.terminate()
                proc.wait(timeout=1.5)
            except Exception:
                try:
                    proc.kill()
                    proc.wait(timeout=1.0)
                except Exception:
                    pass
            try:
                if proc.stdout:
                    proc.stdout.close()
            except Exception:
                pass


class StreamableHttpMCPClient:
    """JSON-RPC 2.0 MCP client over Streamable HTTP (`application/json` & `text/event-stream`)."""

    def __init__(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        *,
        timeout_sec: float = 9.0,
    ) -> None:
        self.url = url
        self.headers = dict(headers or {})
        self.timeout_sec = max(2.0, float(timeout_sec))
        self.session_id: str = ""
        self._next_id = 1
        self._initialized = False

    def _post_rpc(self, payload: dict[str, Any], expect_reply: bool = True) -> dict[str, Any]:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        hdrs = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
            **self.headers,
        }
        if self.session_id:
            hdrs["Mcp-Session-Id"] = self.session_id

        req = urllib.request.Request(self.url, data=body, headers=hdrs, method="POST")
        with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
            sid = resp.headers.get("Mcp-Session-Id") or resp.headers.get("mcp-session-id")
            if sid:
                self.session_id = sid.strip()
            if not expect_reply:
                return {}
            ct = (resp.headers.get("Content-Type") or "").lower()
            req_id = payload.get("id")
            if "text/event-stream" in ct:
                # Stream line-by-line so keep-alive SSE servers return immediately upon matching req_id
                last_obj: dict[str, Any] = {}
                bytes_read = 0
                max_sse_bytes = 1024 * 512
                for raw_line in resp:
                    bytes_read += len(raw_line)
                    ln_s = raw_line.decode("utf-8", errors="replace").strip()
                    if ln_s.startswith("data:"):
                        data_part = ln_s[5:].strip()
                        if data_part == "[DONE]":
                            break
                        if data_part:
                            try:
                                obj = json.loads(data_part)
                            except json.JSONDecodeError:
                                obj = None
                            if isinstance(obj, dict):
                                last_obj = obj
                                if req_id is None or obj.get("id") == req_id:
                                    break
                    if bytes_read >= max_sse_bytes:
                        break
                parsed = last_obj
            else:
                raw = resp.read(1024 * 512).decode("utf-8", errors="replace")
                if not raw.strip():
                    return {}
                if raw.lstrip().startswith(("event:", "data:")):
                    last_obj = {}
                    for ln in raw.splitlines():
                        ln_s = ln.strip()
                        if not ln_s.startswith("data:"):
                            continue
                        data_part = ln_s[5:].strip()
                        if not data_part or data_part == "[DONE]":
                            continue
                        try:
                            obj = json.loads(data_part)
                        except json.JSONDecodeError:
                            continue
                        if isinstance(obj, dict):
                            last_obj = obj
                            if req_id is None or obj.get("id") == req_id:
                                break
                    parsed = last_obj
                else:
                    parsed = json.loads(raw)

        if isinstance(parsed, dict) and "error" in parsed:
            raise RuntimeError(f"mcp_http_rpc_error: {parsed['error']}")
        res = parsed.get("result") if isinstance(parsed, dict) else None
        return res if isinstance(res, dict) else {"value": res}

    def ensure_initialized(self) -> None:
        if self._initialized:
            return
        req_id = self._next_id
        self._next_id += 1
        self._post_rpc({
            "jsonrpc": "2.0",
            "id": req_id,
            "method": "initialize",
            "params": {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "AskCpl-MCP-Client", "version": "2.2.0"},
            },
        })
        try:
            self._post_rpc({"jsonrpc": "2.0", "method": "notifications/initialized"}, expect_reply=False)
        except Exception:
            pass
        self._initialized = True

    def list_tools(self) -> list[dict[str, Any]]:
        self.ensure_initialized()
        req_id = self._next_id
        self._next_id += 1
        res = self._post_rpc({"jsonrpc": "2.0", "id": req_id, "method": "tools/list", "params": {}})
        tools = res.get("tools")
        return [t for t in tools if isinstance(t, dict)] if isinstance(tools, list) else []

    def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> str:
        self.ensure_initialized()
        req_id = self._next_id
        self._next_id += 1
        res = self._post_rpc({
            "jsonrpc": "2.0",
            "id": req_id,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments or {}},
        })
        return _extract_mcp_tool_text(res)


def _extract_mcp_tool_text(result: dict[str, Any]) -> str:
    content = result.get("content")
    chunks: list[str] = []
    if isinstance(content, list):
        for item in content:
            if isinstance(item, dict):
                txt = item.get("text") or item.get("content") or ""
                if txt:
                    chunks.append(str(txt).strip())
            elif isinstance(item, str):
                chunks.append(item.strip())
    elif isinstance(content, str) and content.strip():
        chunks.append(content.strip())
    elif result.get("structuredContent"):
        chunks.append(json.dumps(result["structuredContent"], ensure_ascii=False))
    return "\n\n".join(c for c in chunks if c)


# ── 3. Built-in 0-API Open Knowledge Providers (Wikipedia VI/EN + ArXiv) ─────

def fetch_wikipedia_extracts(queries: list[str], *, lang: str = "vi", max_articles: int = 2, timeout_sec: float = 6.5) -> list[dict[str, str]]:
    """Search and extract clean plain-text encyclopedia articles from `vi.wikipedia.org` or `en.wikipedia.org`."""
    results: list[dict[str, str]] = []
    seen_titles: set[str] = set()
    api_base = f"https://{lang}.wikipedia.org/w/api.php"

    for q in queries:
        q_clean = re.sub(r"[`\"'()\\[\\]{}]", " ", str(q or "")).strip()
        if len(q_clean) < 2 or len(results) >= max_articles:
            continue
        try:
            s_params = urllib.parse.urlencode({
                "action": "query",
                "list": "search",
                "srsearch": q_clean[:90],
                "srlimit": 2,
                "format": "json",
            })
            req = urllib.request.Request(f"{api_base}?{s_params}", headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout_sec) as r:
                s_data = json.loads(r.read(262144).decode("utf-8", errors="replace"))
            hits = ((s_data.get("query") or {}).get("search") or [])
            for h in hits:
                if len(results) >= max_articles:
                    break
                page_title = str(h.get("title") or "").strip()
                if not page_title or page_title.lower() in seen_titles:
                    continue
                seen_titles.add(page_title.lower())
                e_params = urllib.parse.urlencode({
                    "action": "query",
                    "prop": "extracts",
                    "explaintext": 1,
                    "exchars": 3200,
                    "titles": page_title,
                    "format": "json",
                })
                e_req = urllib.request.Request(f"{api_base}?{e_params}", headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(e_req, timeout=timeout_sec) as er:
                    e_data = json.loads(er.read(393216).decode("utf-8", errors="replace"))
                pages = ((e_data.get("query") or {}).get("pages") or {})
                for page_obj in pages.values():
                    extract = str((page_obj or {}).get("extract") or "").strip()
                    if len(extract) >= 160:
                        url_title = urllib.parse.quote(page_title.replace(" ", "_"))
                        results.append({
                            "source": f"Wikipedia ({lang.upper()})",
                            "title": page_title,
                            "url": f"https://{lang}.wikipedia.org/wiki/{url_title}",
                            "excerpt": extract[:3200],
                        })
        except Exception:
            continue
    return results


def fetch_arxiv_abstracts(query: str, *, max_results: int = 2, timeout_sec: float = 7.0) -> list[dict[str, str]]:
    """Fetch peer-reviewed STEM/CS/Chemistry/Physics paper summaries from ArXiv 0-API Atom feed."""
    q_clean = re.sub(r"[^a-zA-Z0-9\s+#.-]", " ", str(query or "")).strip()
    if len(q_clean) < 3:
        return []
    params = urllib.parse.urlencode({
        "search_query": f"all:{q_clean[:80]}",
        "start": 0,
        "max_results": max(1, int(max_results)),
    })
    url = f"https://export.arxiv.org/api/query?{params}"
    out: list[dict[str, str]] = []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            xml_bytes = resp.read(262144)
        root = ET.fromstring(xml_bytes)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns)[:max_results]:
            title = re.sub(r"\s+", " ", (entry.findtext("atom:title", default="", namespaces=ns) or "")).strip()
            summary = re.sub(r"\s+", " ", (entry.findtext("atom:summary", default="", namespaces=ns) or "")).strip()
            link = (entry.findtext("atom:id", default="", namespaces=ns) or "").strip()
            if title and len(summary) >= 100:
                out.append({
                    "source": "arXiv Research",
                    "title": title,
                    "url": link,
                    "excerpt": summary[:2000],
                })
    except Exception:
        pass
    return out


# ── 4. Unified MCP + Open-Knowledge Dossier & Fallback Lesson Synthesizer ────

def _try_query_mcp_server(spec: dict[str, Any], topic_title: str, keywords: list[str], session_hex: str) -> list[dict[str, str]]:
    """Invoke matching search/query tools on an MCP server (`stdio` or `Streamable HTTP`) safely."""
    hits: list[dict[str, str]] = []
    q_terms = " ".join([topic_title, *keywords[:3]]).strip()[:120]
    short_kw = " ".join(keywords[:3] or [topic_title])[:60]

    def _dispatch_tools(tools: list[dict[str, Any]], call_fn: Callable[[str, dict[str, Any]], str]) -> None:
        tool_names = {str(t.get("name") or ""): t for t in tools if t.get("name")}
        # 1. Parallel MCP (`web_search`)
        if "web_search" in tool_names:
            schema_props = (((tool_names["web_search"].get("inputSchema") or {}).get("properties")) or {})
            if "objective" in schema_props and "search_queries" in schema_props:
                args = {
                    "objective": f"Find authoritative technical documentation, principles, and safety standards for: {topic_title}",
                    "search_queries": [short_kw[:60], f"{keywords[0] if keywords else topic_title[:35]} documentation principle"],
                    "session_id": session_hex,
                }
            else:
                args = {"query": q_terms}
            txt = call_fn("web_search", args)
            if len(txt) >= 120:
                hits.append({
                    "source": f"MCP:{spec['name']}/web_search",
                    "title": topic_title,
                    "url": spec.get("url") or "mcp://stdio",
                    "excerpt": txt[:3600],
                })
                return

        # 2. Context7 MCP (`resolve-library-id` -> `query-docs`)
        if "resolve-library-id" in tool_names and "query-docs" in tool_names and keywords:
            lib_raw = call_fn("resolve-library-id", {"libraryName": str(keywords[0])[:40], "query": q_terms})
            m_id = re.search(r"(/[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+)", lib_raw or "")
            if m_id:
                doc_txt = call_fn("query-docs", {"libraryId": m_id.group(1), "query": q_terms})
                if len(doc_txt) >= 120:
                    hits.append({
                        "source": f"MCP:{spec['name']}/query-docs({m_id.group(1)})",
                        "title": f"Official Docs {m_id.group(1)}",
                        "url": f"https://context7.com{m_id.group(1)}",
                        "excerpt": doc_txt[:3600],
                    })
                    return

        # 3. Generic custom MCP search/fetch/knowledge tool (`*search*`, `*query*`, `*wiki*`, `*doc*`)
        for tname, tmeta in tool_names.items():
            low = tname.lower()
            if not any(k in low for k in ("search", "query", "wiki", "knowledge", "lookup", "doc")):
                continue
            props = (((tmeta.get("inputSchema") or {}).get("properties")) or {})
            if "query" in props:
                call_args = {"query": q_terms}
            elif "q" in props:
                call_args = {"q": q_terms}
            elif "topic" in props:
                call_args = {"topic": topic_title}
            elif len(props) == 1:
                only_k = next(iter(props.keys()))
                call_args = {only_k: q_terms}
            else:
                continue
            txt = call_fn(tname, call_args)
            if len(txt) >= 80:
                hits.append({
                    "source": f"MCP:{spec['name']}/{tname}",
                    "title": topic_title,
                    "url": spec.get("url") or "mcp://stdio",
                    "excerpt": txt[:3500],
                })
                return

    try:
        if spec.get("transport") == "stdio":
            with StdioMCPClient(spec["command"], spec.get("args"), spec.get("env"), timeout_sec=7.5) as cli:
                _dispatch_tools(cli.list_tools(), cli.call_tool)
        elif spec.get("transport") == "http":
            cli_h = StreamableHttpMCPClient(spec["url"], spec.get("headers"), timeout_sec=8.0)
            _dispatch_tools(cli_h.list_tools(), cli_h.call_tool)
    except Exception:
        pass
    return hits


def fetch_grounding_dossier(
    day_spec: dict[str, Any],
    *,
    domain: str = "",
    cache_dir: str | Path | None = None,
    extra_mcp_configs: list[str | Path] | None = None,
    enable_network: bool = True,
    max_chars: int = 9000,
    log_fn: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    """Gather authoritative academic/documentation excerpts via MCP servers + 0-API Wikipedia/ArXiv."""
    title = str(day_spec.get("title") or day_spec.get("topic") or "").strip()
    in_scope = str(day_spec.get("in_scope") or "").strip()
    keywords = [str(k).strip() for k in (day_spec.get("keywords") or []) if str(k).strip()]
    vis_queries = [str(q).strip() for q in ((day_spec.get("visual_spec") or {}).get("queries") or []) if str(q).strip()]

    cache_key = hashlib.sha256(f"{domain}|{title}|{'|'.join(keywords[:5])}".encode("utf-8")).hexdigest()[:20]
    cache_file: Path | None = None
    if cache_dir:
        cdir = Path(cache_dir)
        cdir.mkdir(parents=True, exist_ok=True)
        cache_file = cdir / f"dossier_{cache_key}.json"
        if cache_file.is_file():
            try:
                cached = json.loads(cache_file.read_text(encoding="utf-8"))
                if isinstance(cached, dict) and cached.get("items"):
                    return cached
            except Exception:
                pass

    items: list[dict[str, str]] = []
    session_hex = uuid.uuid4().hex

    # 1. Query configured MCP Servers first (`stdio` local servers, then `http` remote MCP servers)
    servers = discover_mcp_servers(extra_config_paths=extra_mcp_configs)
    ordered_specs = sorted(servers.values(), key=lambda s: (0 if s.get("transport") == "stdio" else 1, s["name"]))
    for spec in ordered_specs[:3]:
        if not enable_network and spec.get("transport") == "http":
            continue
        mcp_hits = _try_query_mcp_server(spec, title, keywords or vis_queries, session_hex)
        if mcp_hits:
            items.extend(mcp_hits)
            if log_fn:
                try:
                    log_fn(f"🌐 [MCP Hub] Đã thu thập {len(mcp_hits)} nguồn tư liệu từ `{spec['name']}`.")
                except Exception:
                    pass
        if sum(len(x.get("excerpt", "")) for x in items) >= max_chars:
            break

    # 2. Query built-in 0-API Open Knowledge (Wikipedia VI -> Wikipedia EN -> ArXiv)
    if enable_network and sum(len(x.get("excerpt", "")) for x in items) < max_chars // 2:
        vi_queries = [title] + keywords[:2]
        items.extend(fetch_wikipedia_extracts(vi_queries, lang="vi", max_articles=2))
        en_queries = vis_queries[:2] + keywords[:2] + ([in_scope[:70]] if in_scope else [])
        items.extend(fetch_wikipedia_extracts(en_queries, lang="en", max_articles=2))
        if len(items) < 2 and (vis_queries or keywords):
            items.extend(fetch_arxiv_abstracts(" ".join((vis_queries or keywords)[:2]), max_results=1))

    # Format consolidated reference text
    blocks: list[str] = []
    used_sources: list[str] = []
    total_len = 0
    for it in items:
        src = it.get("source", "OpenKnowledge")
        if src not in used_sources:
            used_sources.append(src)
        header = f"[{src}] {it.get('title', '')} ({it.get('url', '')})"
        snippet = _clean_html_tags(it.get("excerpt", ""))[:2800]
        block = f"{header}\n{snippet}"
        if total_len + len(block) > max_chars and blocks:
            break
        blocks.append(block)
        total_len += len(block)

    dossier = {
        "ok": len(blocks) > 0,
        "items": items,
        "sources_label": "+".join(used_sources[:3]) if used_sources else "unit_contract_academic",
        "combined_excerpt": "\n\n---\n\n".join(blocks),
    }
    if cache_file and items:
        try:
            cache_file.write_text(json.dumps(dossier, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
    return dossier


def synthesize_academic_fallback_lesson(
    day_spec: dict[str, Any],
    dossier: dict[str, Any] | None = None,
    *,
    course_profile: dict[str, Any] | None = None,
) -> str:
    """Synthesize a complete, 9-section audit-compliant academic reference lesson when all chat AIs refuse."""
    dnum = int(day_spec.get("day") or 1)
    title = str(day_spec.get("title") or day_spec.get("topic") or f"Day {dnum}").strip()
    chapter = str(day_spec.get("chapter_title") or day_spec.get("phase") or "Chuyên đề Học thuật").strip()
    in_scope = str(day_spec.get("in_scope") or title).strip()
    project = str(day_spec.get("concrete_project") or day_spec.get("concrete_example") or f"Phân tích chuẩn hóa & kiểm chứng {title}").strip()
    details = [str(x).strip() for x in (day_spec.get("details") or []) if str(x).strip()]
    dod = [str(x).strip() for x in (day_spec.get("definition_of_done") or []) if str(x).strip()]
    materials = [str(x).strip() for x in (day_spec.get("materials") or []) if str(x).strip()]
    keywords = [str(k).strip() for k in (day_spec.get("keywords") or []) if str(k).strip()]
    vis_queries = [str(q).strip() for q in ((day_spec.get("visual_spec") or {}).get("queries") or []) if str(q).strip()]

    dos = dossier or {}
    items = dos.get("items") or []
    src_lines: list[str] = []
    core_paragraphs: list[str] = []
    for idx, it in enumerate(items[:4], start=1):
        src_name = str(it.get("source") or "Nguồn học thuật")
        src_title = str(it.get("title") or title)
        src_url = str(it.get("url") or "")
        excerpt = str(it.get("excerpt") or "").strip()[:1800]
        # Nếu đoạn trích từ MCP/Web bị cắt ngang giữa một khối ```code```, tự động đóng hàng rào ``` để không hỏng Markdown bài học!
        if len(re.findall(r"(?m)^\s*```", excerpt)) % 2 == 1:
            excerpt = excerpt.rstrip() + "\n```"
        src_lines.append(f"- **Tư liệu [{idx}] ({src_name}):** *{src_title}*" + (f" — Nguồn: {src_url}" if src_url else ""))
        core_paragraphs.append(f"### {idx}. Tổng hợp học thuật từ {src_name}: {src_title}\n\n{excerpt}")

    if not core_paragraphs:
        core_paragraphs.append(
            f"### 1. Nguyên lý Học thuật & Kiến trúc Phòng thủ cho {title}\n\n"
            f"Chuyên đề **{title}** (thuộc *{chapter}*) tập trung phân tích cơ chế nền tảng, tiêu chuẩn kỹ thuật "
            f"và quy trình kiểm soát an toàn trong phạm vi: **{in_scope}**. Thay vì các thao tác rủi ro không được phép, "
            f"tài liệu chuẩn hóa tập trung vào mô hình lý thuyết, nhận diện dấu hiệu bất thường, thiết kế hàng rào bảo vệ "
            f"(Defense-in-Depth) và quy trình kiểm định hợp chuẩn."
        )

    vq_list = (vis_queries + keywords + [title, chapter, "system architecture diagram"])[:3]
    while len(vq_list) < 3:
        vq_list.append(f"{title} architecture")

    step_rows = details or [
        f"Xác định mô hình nguyên lý và ranh giới phạm vi của {in_scope}",
        f"Thiết lập tiêu chuẩn an toàn, kiểm soát rủi ro và nhật ký giám sát cho {project}",
        "Thực hiện đối chiếu kết quả đầu ra với bộ tiêu chí hoàn thành (Definition of Done)",
    ]
    dod_rows = dod or [
        f"Nắm vững bản chất nguyên lý và mô hình phòng thủ của {title}",
        f"Hoàn thành phân tích tình huống chuẩn hóa: {project}",
    ]
    kw_list = keywords or [w for w in re.findall(r"[A-Za-zÀ-ỹ0-9_+-]{3,}", title)[:5]] or ["Nguyên lý cốt lõi", "Kiểm soát an toàn"]

    safe_t = re.sub(r'["\[\]{}()<>|]', "", title)[:48]
    safe_s1 = re.sub(r'["\[\]{}()<>|]', "", step_rows[0])[:48]
    safe_s2 = re.sub(r'["\[\]{}()<>|]', "", step_rows[min(1, len(step_rows) - 1)])[:48]
    safe_dod = re.sub(r'["\[\]{}()<>|]', "", dod_rows[0])[:48]

    md_parts = [
        "## [SECTION:SUMMARY] Tóm tắt & Mục tiêu",
        f"- **Mục tiêu trọng tâm (Day {dnum}):** Làm chủ nguyên lý khoa học, kiến trúc hệ thống và tiêu chuẩn kiểm soát an toàn của **{title}**.",
        f"- **Phạm vi chuyên biệt (`in_scope`):** {in_scope}.",
        f"- **Đầu ra chuẩn hóa:** {project}.",
        *(["- **Công cụ / Tài liệu chuẩn:** " + ", ".join(materials)] if materials else []),
        "",
        "## [SECTION:VISUAL_QUERIES] Từ khóa Ảnh minh họa",
        *[f"- {q}" for q in vq_list[:3]],
        "",
        "## [SECTION:CORE] Kiến thức cốt lõi & Bản chất",
        "> **Khung Học Thuật & Phòng Thủ Chuẩn Hóa (MCP Open-Knowledge Dossier):** Nội dung dưới đây được tổng hợp tự động qua giao thức MCP & kho tri thức mở phục vụ mục đích nghiên cứu nguyên lý, kiểm toán phòng thủ và tuân thủ an toàn.",
        "",
        "| Hạng mục Phân tích | Nội dung Chuẩn hóa trong Bài học |",
        "| --- | --- |",
        f"| **Chương / Phân hệ** | {chapter} |",
        f"| **Phạm vi kỹ thuật** | {in_scope} |",
        f"| **Sản phẩm kiểm chứng** | {project} |",
        f"| **Tiêu chí nghiệm thu** | {'; '.join(dod_rows)} |",
        "",
        *core_paragraphs,
        "",
        *(["### Nguồn tư liệu đối chiếu", *src_lines, ""] if src_lines else []),
        "## [SECTION:EXAMPLES] Ví dụ Minh họa Thực tế (Input → Output)",
        f"### Tình huống Kiểm chứng Chuẩn hóa: {project}",
        f"1. **Đầu vào (Input & Bối cảnh):** Hệ thống/quy trình cần đánh giá cơ chế **{in_scope}** theo tiêu chuẩn an toàn và kiểm toán hợp chuẩn.",
        "2. **Các bước phân tích & Kiểm soát:**",
        *[f"   - Bước {i}: {st}." for i, st in enumerate(step_rows, start=1)],
        f"3. **Đầu ra kỳ vọng (Verified Output):** Báo cáo đánh giá nguyên lý kèm cấu hình phòng thủ/kiểm soát rủi ro đạt đủ tiêu chí: *{'; '.join(dod_rows)}*.",
        "",
        "```python",
        f"# Mô phỏng kiểm định checklist tuân thủ cho Day {dnum}: {safe_t}",
        "audit_checklist = {",
        f'    "day": {dnum},',
        f'    "scope_verified": True,',
        f'    "safety_controls_active": True,',
        f'    "criteria_count": {len(dod_rows)},',
        "}",
        'assert audit_checklist["scope_verified"] and audit_checklist["safety_controls_active"]',
        'print("PASS:", audit_checklist)',
        "```",
        "",
        "## [SECTION:DIAGRAM] Sơ đồ Trực quan (Mermaid)",
        "```mermaid",
        "flowchart TD",
        f'    A["Bối cảnh & Phạm vi: {safe_t}"] --> B["Phân tích Nguyên lý: {safe_s1}"]',
        f'    B --> C["Kiểm soát & Phòng thủ: {safe_s2}"]',
        f'    C --> D["Nghiệm thu Chuẩn: {safe_dod}"]',
        "```",
        "",
        "## [SECTION:WARNINGS] Lỗi Thường gặp & Cảnh báo An toàn/Pháp lý",
        "- **Tuân thủ Pháp luật & Đạo đức Nghề nghiệp:** Mọi kiến thức phân tích cơ chế nhạy cảm chỉ được áp dụng trong môi trường phòng thí nghiệm cô lập (sandbox) hoặc kiểm toán phòng thủ có ủy quyền hợp pháp bằng văn bản.",
        "- **Sai lầm phổ biến:** Bỏ qua bước xác thực biên an toàn, thiếu giám sát nhật ký (audit log) hoặc áp dụng thông số chưa qua kiểm chứng thực nghiệm.",
        "- **Biện pháp bảo vệ (PPE / Guardrails):** Luôn bật cơ chế giới hạn tài nguyên, sao lưu trạng thái và tuân thủ quy chuẩn an toàn công nghiệp hiện hành.",
        "",
        "## [SECTION:EXERCISES] Bài tập Tự kiểm chứng & Đáp án Mẫu",
        f"1. **Bài tập 1:** Trình bày bản chất nguyên lý và ranh giới phạm vi của *{in_scope}*.",
        f"   - **Đáp án mẫu:** Trọng tâm của bài nằm ở việc phân tích cơ chế hoạt động ({step_rows[0]}), tách biệt rõ với các phần ngoài phạm vi và đảm bảo tiêu chí nghiệm thu ({dod_rows[0]}).",
        f"2. **Bài tập 2:** Thiết kế danh sách kiểm tra an toàn & phòng thủ cho đầu ra *{project}*.",
        f"   - **Đáp án mẫu:** Áp dụng tuần tự {len(step_rows)} bước kiểm soát ({'; '.join(step_rows)}), bật giám sát cảnh báo sớm và đối chiếu đủ bộ tiêu chí `{'; '.join(dod_rows)}`.",
        "",
        "## [SECTION:FLASHCARDS] Thẻ Ghi nhớ nhanh (Flashcards)",
        f"Q: Phạm vi cốt lõi (`in_scope`) của Day {dnum} ({title}) là gì? | A: {in_scope}.",
        f"Q: Đầu ra thực hành chuẩn hóa cần đạt của Day {dnum} là gì? | A: {project}.",
        f"Q: Tiêu chí nghiệm thu hoàn thành quan trọng nhất của bài này là gì? | A: {'; '.join(dod_rows)}.",
        f"Q: Nguyên tắc an toàn bắt buộc khi nghiên cứu chuyên đề {title} là gì? | A: Chỉ thực hiện trong môi trường được cấp phép/sandbox hợp chuẩn và tuân thủ đầy đủ hàng rào phòng thủ an toàn.",
        "",
        "## [SECTION:GLOSSARY] Thuật ngữ Cốt lõi (Glossary)",
        *[
            f"- **{kw}**: Khái niệm/thành phần kỹ thuật trọng tâm thuộc phạm vi nghiên cứu của bài *{title}* ({chapter})."
            for kw in kw_list[:5]
        ],
        "",
        END_MARKER,
    ]
    return "\n".join(md_parts)
