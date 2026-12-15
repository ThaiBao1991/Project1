# PROJECT_MEMORY.md — AskCpl Offline Knowledge Studio

> Companion repo-local memory for the Antigravity Knowledge Item at:
> `C:\Users\games\.gemini\antigravity\knowledge\askcpl_offline_studio\`
> Last updated: 2026-12-04

## Current System State (V6 Production-Hardened)

AskCpl is an offline-first multi-domain curriculum generator, 0-API Web AI / Gemini API lesson builder, and standalone **Offline Knowledge Studio** located at `GravityCode/Download/AskCpl`.

### Key Modules
- **Security, Settings & Health Doctor:**
  - `settings.py`: Deep-copied `DEFAULT_SETTINGS`, recursive merge, thread-safe `RLock`, atomic `mkstemp`+`fsync`+`os.replace`, loopback-default `127.0.0.1` (`ASKCPL_ALLOW_LAN=1` opt-in), Windows DPAPI (`DPAPI:`) encryption with backward-compatible `ENC:` decoding for `github.token` and `gemini.bridge_token`, browser preference normalization. `settings.json` is untracked (`git rm --cached`) and ignored via `.gitignore` (template: `settings.example.json`).
  - `exercise_server.py` (`127.0.0.1:5678`): Loopback/extension CORS allowlist, `X-AskCpl-Token` session auth, `register_allowed_dir()` + strict `Path.is_relative_to()` containment blocking `settings.json`/`.git`/traversal, removed `?dir=` studio override, atomic writes under `_FILE_LOCK`, sub-day stem preservation (`day_001b.md`).
  - `health_doctor.py`: Non-destructive system diagnostic + safe config auto-fixer (never deletes API keys). Exposed in GUI (`🩺 Kiểm tra Hệ thống`) and Headless CLI (`AskCpl.py --doctor [--fix] [--json]`, `--audit <path> [--strict]`, `--export <dir>`, `--build <roadmap>`).
  - `crypto_utils.py`: Authenticated v2 archive format (`ASKCPL2\x00` + PBKDF2-HMAC-SHA256 + chunked AES-256-GCM with AAD) + `SpooledTemporaryFile` (200 MB RAM cap) + backward-compatible v1 AES-CTR decryption.
- **Gemini API & Image Pipeline:**
  - `gemini_safe.py`: `x-goog-api-key` header auth (zero `?key=` URL leaks), cleaned `MODEL_FALLBACKS` (no dead models), separated 404 model-not-found from 403 restriction, thought-part filtering in `extract_text()`, immediate stop on `SAFETY` blocks, thread-safe `AccountPool` with progressive `record_rpm_429`, per-account daily budget (`DAILY_ACCOUNT_BUDGET=1000`), session invalid-key blacklist, persistent `data/state/key_health.json`.
  - `gemini_image_pipeline.py`: Header auth, 2-arg `classify_response`, canonical `list[dict]` visual assets.
- **0-API Web AI, Bridge & Workers:**
  - `web_ai_bridge.py` (`127.0.0.1:5688`, token `X-AskCpl-Bridge`): Rejects orphan/cancelled `_results`, bounded TTL/cap pruning, HTTP 400 on bad JSON, restricted CORS, `secrets.compare_digest`.
  - `ai_transport.py`: Connected-tab-aware retry bounds & per-platform failure tracking; `mcp_knowledge_hub.py`: streaming SSE short-circuit & HTTPS ArXiv; `github_api.py`: 30s timeout, 403/429 `Retry-After`, aborts folder commit if any blob fails (`force: False`).
  - `CopilotWordExportAddon/` (**v2.2.3**): Scoped permissions (zero `<all_urls>`), serialized offscreen keepalive, locked `bridgeTabs` storage mutations, tab-scoped `runningStates`, DOM sanitization in `capHtml()`, aligned `parseMarkdownRoadmap()`, proxied `/api/save_day_content` with token auth, `TextEncoder`/`TextDecoder` Base64.
  - `auto_ai_worker.py`, `chunk_merge.py`, `prompt_adapter.py`, `browser_launcher.py`, `memory_governor.py`, `adaptive_learning.py`, `verified_knowledge.py`.
- **Curriculum V6, 14-Academy Shelf & Dedup:**
  - `thuvien_giaotrinh_v6/ready_to_load/`: **14 Academies · 89 Courses · 6,222 atomic days**, all scoring **100/100 (0E/0W/0I)** under `strict_pacing=True`, 0 NUL bytes, 0 mojibake.
  - `curriculum_schema.py`: Collision-resistant `slugify_id`, `concept` preservation, full V6 Markdown metadata roundtrip (`Unit:`, `Loại bài:`, `~N phút`, `Độ khó X/5`, risk flags), NUL-safe renderers.
  - `curriculum_dedup.py`: Dynamic DF-pruned `DedupIndex` with separate `_INDEX_SKIP_TOKENS` and CJK/Kana/Hangul/Cyrillic preservation (~5–7× faster on 1,132d–6,410d roadmaps without false positives).
  - `roadmap_expander.py`: Sequential `Day 1..M` renumbering with `<!-- orig_day: N part: k/n -->`, fence-aware splitting, lazy `fitz`, preserved non-PDF sources.
  - `roadmap_pipeline.py`: 240-min cap, string-aware JSON key fixer, en/em-dash heading support.
  - Legacy root clutter (61 files) moved cleanly into `archive_legacy/` (with `archive_legacy/README.md`).
- **Zero-CDN Offline Studio, Editor & Importers:**
  - `templates/editor.html` + `static/editor_offline.{css,js}` + `exercise_builder.py`: **0 external CDN**, token-authenticated `/upload` & `/save`, JSON-escaped Jinja vars, DOM sanitization.
  - `offline_viewer/` (`app.js`, `mermaid_lite.js`, `sw.js`, `manifest.json`, `icon.svg`) + `offline_exporter.py`: **0 external CDN**, lesson HTML sanitization, cached `SEARCH_MAP` + debounced search + event delegation + lazy chapter DOM mounting + LRU `dayCache` + in-place Done/Bookmark updates, `sequenceDiagram` + hyphenated flowchart renderer, cache-bypassed `/data/` & `/media/` in `sw.js`.
  - `lesson_schema.py` (thread-safe `_SESSION_META_LOCK`, safe sub-day parsing, `legacy_import` HTML preservation), `legacy_importer.py` (split-day disambiguation & exercise marker boundary), `visual_pipeline.py` (locked cache writes & stale thumb eviction), `knowledge_pack_importer.py`, `nav_injector.py` (escaped `FILE_ORDER` navigation).

### Ports & Conventions
- `127.0.0.1:5678`: `exercise_server.py` (Exercise Editor + Offline Studio `/studio/`)
- `127.0.0.1:5688`: `web_ai_bridge.py` (AskCpl 0-API Local Bridge)
- `127.0.0.1:5690`: Reserved for `VocabularyApp` (do NOT collide)
- **UTF-8 everywhere** (`0` NUL bytes, `0` `U+FFFD` across `ProjectLog.md`, `topics_registry.md`, and `02_javascript_complete_784d.*`); **no `escape`/`unescape`** in JS; **no external CDN** anywhere; **never commit** `settings.json`, `gemini_keys.json`, or `*.pyc`.
- Live tests (`test_auto_ai.py`, `test_e2e_askcpl.py`) are guarded behind `ASKCPL_LIVE_TEST=1` so `unittest discover` runs offline safely.
