"""4-Tier Offline Visual & Media Pipeline for AskCpl.

Adapted from VocabularyApp's proven media architecture (image_pipeline.py,
dictionary_image.py, media_store.py) for cross-domain learning & research:
  - Tier 1: Web AI Images (base64 extracted in page-context by Addon from Gemini/Grok)
  - Tier 2: Local Mermaid Diagrams (already validated in lesson_schema, rendered offline)
  - Tier 3: Wikimedia Commons / Wikipedia (0 API key, throttled, persistent cache,
            UTM canonicalization, CC-BY-SA attribution)
  - Tier 4: Optional Gemini Native Image API (paid key only) OR Local Visual Summary
            SVG Card (100% offline fallback so visual-heavy lessons are never blank)

Includes 6-layer junk filtering, 16x16 aHash deduplication, WebP 512px compression,
and atomic read-merge-write manifest (`data/media_manifest.json`) safe on Windows.

Golden Rule: Media errors NEVER break or discard lesson text.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import re
import tempfile
import threading
import time
import unicodedata
from datetime import datetime
from html import escape as html_escape
from pathlib import Path
from typing import Any

import requests

MIN_IMAGE_PX = 150
MIN_IMAGE_BYTES = 5 * 1024
MAX_WIDTH_PX = 768
WEBP_QUALITY = 82

_JUNK_ALT_TOKENS = (
    "nhãn dán", "sticker", "biểu tượng", "icon", "ảnh đại diện",
    "profile picture", "avatar", "logo", "badge", "emoji",
    "executable file", "bsod", "blue screen", "coat of arms", "flag of ",
    "autograph", "signature", "stub icon",
)
_JUNK_URL_TOKENS = ("/rsrc.php", "emoji", "static.xx", "spacer", "blank.gif", "googleusercontent.com/a/")
_UTM_RE = re.compile(r"[?&]utm_[^&]*", re.IGNORECASE)
_DISAMBIG_MARKERS = ("disambiguation", "giải ngữ", "消歧義", "多義", "-disambig")

_CONCEPT_QUERY_EXPANSIONS = {
    "binary": "binary number system diagram",
    "hex": "hexadecimal numeral system table",
    "hexadecimal": "hexadecimal numeral system table",
    "bytes": "byte 8 bits structure diagram",
    "byte": "byte 8 bits structure diagram",
    "ascii": "ASCII character table chart",
    "unicode": "Unicode character encoding diagram",
    "utf8": "UTF-8 byte encoding structure",
    "utf-8": "UTF-8 byte encoding structure",
    "cpu": "CPU fetch decode execute cycle diagram",
    "ram": "computer memory hierarchy pyramid",
    "filesystem": "operating system directory tree structure",
    "process": "operating system process states diagram",
    "git": "git branch merge workflow diagram",
    "git branch": "git branch merge diagram",
    "http": "HTTP request response cycle diagram",
    "dns": "DNS resolution sequence diagram",
    "tcp": "TCP three way handshake diagram",
    "sql": "SQL join types diagram",
    "neural": "artificial neural network architecture diagram",
    "transformer": "transformer model architecture diagram",
}
_GENERIC_QUERY_STOPWORDS = {
    "architecture", "diagram", "illustration", "infographic", "overview",
    "cs0", "basic", "basics", "intro", "introduction", "python", "and", "the", "of", "for",
}

UA = "AskCplStudyApp/2.0 (offline educational research; local)"
_WIKI_SEM = threading.Semaphore(4)
_WIKI_LOCK = threading.Lock()
_WIKI_LAST_TS = 0.0
_WIKI_STRIKES = 0
_WIKI_BLOCK_UNTIL = 0.0
_MANIFEST_LOCK = threading.RLock()


def _hash8(*parts: Any) -> str:
    h = hashlib.sha256()
    for p in parts:
        h.update(str(p or "").encode("utf-8"))
        h.update(b"\x1f")
    return h.hexdigest()[:8]


def canonicalize_media_url(url: str) -> str:
    if not url:
        return ""
    cleaned = _UTM_RE.sub("", url).rstrip("?&")
    cleaned = re.sub(r"&{2,}", "&", cleaned)
    return cleaned


def compute_ahash(pil_img) -> str:
    """16x16 grayscale average hash (256-bit) for duplicate image filtering."""
    try:
        import numpy as np
        from PIL import Image
        resampling = getattr(getattr(Image, "Resampling", Image), "LANCZOS", None)
        if resampling is None:
            return ""
        gray = pil_img.convert("L").resize((16, 16), resampling)
        arr = np.asarray(gray, dtype=np.float64)
        return "".join("1" if v >= arr.mean() else "0" for v in arr.flatten())
    except Exception:
        return ""


def ahash_similarity(h1: str, h2: str) -> float:
    if not h1 or not h2 or len(h1) != len(h2):
        return 0.0
    diff = sum(1 for a, b in zip(h1, h2) if a != b)
    return 1.0 - diff / len(h1)


def is_junk_image_meta(url: str = "", alt: str = "", width: int = 0, height: int = 0, nbytes: int = 0, mime: str = "") -> bool:
    low_alt = (alt or "").lower()
    low_url = (url or "").lower()
    if any(t in low_alt for t in _JUNK_ALT_TOKENS):
        return True
    if any(t in low_url for t in _JUNK_URL_TOKENS):
        return True
    if width and width <= MIN_IMAGE_PX:
        return True
    if height and height <= MIN_IMAGE_PX:
        return True
    if nbytes and nbytes < MIN_IMAGE_BYTES:
        return True
    if mime and (not mime.lower().startswith("image/") or mime.lower() == "image/svg+xml"):
        return True
    return False


def compress_to_webp(raw_bytes: bytes, max_px: int = MAX_WIDTH_PX, quality: int = WEBP_QUALITY) -> tuple[bytes, str, int, int, str]:
    """Decode image bytes, verify dimensions > MIN_IMAGE_PX, compute aHash, and compress to WebP."""
    from PIL import Image

    with Image.open(io.BytesIO(raw_bytes)) as img:
        w, h = img.size
        if w <= MIN_IMAGE_PX or h <= MIN_IMAGE_PX:
            raise ValueError(f"Ảnh quá nhỏ ({w}x{h}px)")
        ah = compute_ahash(img)
        if max(w, h) > max_px:
            resampling = getattr(getattr(Image, "Resampling", Image), "LANCZOS", Image.BICUBIC)
            img.thumbnail((max_px, max_px), resampling)
            w, h = img.size
        if img.mode not in ("RGB", "RGBA"):
            img = img.convert("RGB")
        buf = io.BytesIO()
        img.save(buf, format="WEBP", quality=quality, method=4)
        return buf.getvalue(), "webp", w, h, ah


# ─── Atomic Media Manifest (Windows PermissionError-safe) ────────────────────
def _manifest_path(out_dir: str | Path) -> Path:
    return Path(out_dir) / "data" / "media_manifest.json"


def load_media_manifest(out_dir: str | Path) -> dict[str, Any]:
    p = _manifest_path(out_dir)
    if p.is_file():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("items"), dict):
                return data
        except (OSError, json.JSONDecodeError):
            pass
    return {"format_version": 1, "items": {}}


def save_media_manifest_entries(out_dir: str | Path, new_items: dict[str, dict[str, Any]]) -> None:
    if not new_items:
        return
    p = _manifest_path(out_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    with _MANIFEST_LOCK:
        disk = load_media_manifest(out_dir)
        merged = dict(disk.get("items") or {})
        merged.update(new_items)
        payload = {
            "format_version": 1,
            "updated_at": datetime.now().isoformat(timespec="seconds"),
            "items": merged,
        }
        tmp = p.parent / f".media_manifest.{os.getpid()}.{threading.get_ident()}.tmp"
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        for attempt in range(10):
            try:
                os.replace(tmp, p)
                return
            except PermissionError:
                time.sleep(0.02 * (attempt + 1))
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass


def _save_image_asset(
    out_dir: str | Path,
    day_num: int,
    prefix: str,
    raw_bytes: bytes,
    *,
    source: str,
    alt: str,
    credit: str,
    license_name: str,
    source_url: str,
    seen_hashes: list[str],
) -> dict[str, Any] | None:
    if len(raw_bytes) < MIN_IMAGE_BYTES:
        return None
    try:
        webp_bytes, ext, w, h, ah = compress_to_webp(raw_bytes)
    except Exception:
        return None
    if ah and any(ahash_similarity(ah, prev) >= 0.90 for prev in seen_hashes):
        return None
    if ah:
        seen_hashes.append(ah)

    digest = _hash8(day_num, prefix, source, len(webp_bytes), ah[:16])
    fname = f"{prefix}_{digest}.{ext}"
    rel_path = f"media/d{int(day_num):04d}/{fname}"
    abs_path = Path(out_dir) / rel_path
    abs_path.parent.mkdir(parents=True, exist_ok=True)
    abs_path.write_bytes(webp_bytes)

    entry = {
        "id": f"m_{int(day_num):04d}_{digest}",
        "day": int(day_num),
        "rel_path": rel_path,
        "source": source,
        "alt": alt or f"Minh họa Day {day_num}",
        "width": w,
        "height": h,
        "bytes": len(webp_bytes),
        "ahash": ah,
        "credit": credit,
        "license": license_name,
        "source_url": canonicalize_media_url(source_url),
    }
    save_media_manifest_entries(out_dir, {entry["id"]: entry})
    return entry


# ─── Tier 3: Wikimedia Commons / Wikipedia (0-API Key) ───────────────────────
def _wiki_get(url: str, params: dict[str, Any], timeout: int = 12):
    global _WIKI_LAST_TS, _WIKI_STRIKES, _WIKI_BLOCK_UNTIL
    with _WIKI_LOCK:
        if time.time() < _WIKI_BLOCK_UNTIL:
            return None
    with _WIKI_SEM:
        with _WIKI_LOCK:
            wait = 0.15 - (time.time() - _WIKI_LAST_TS)
            if wait > 0:
                time.sleep(wait)
            _WIKI_LAST_TS = time.time()
        try:
            r = requests.get(url, params=params, headers={"User-Agent": UA}, timeout=timeout)
        except Exception:
            return None
    if r.status_code == 200:
        with _WIKI_LOCK:
            _WIKI_STRIKES = 0
        return r
    if r.status_code in (429, 403, 503):
        with _WIKI_LOCK:
            _WIKI_STRIKES += 1
            if _WIKI_STRIKES >= 5:
                _WIKI_BLOCK_UNTIL = time.time() + 900.0
    return None


def _wiki_cache_path(out_dir: str | Path) -> Path:
    return Path(out_dir) / "data" / "media_wiki_cache.json"


def _load_wiki_cache(out_dir: str | Path) -> dict[str, Any]:
    p = _wiki_cache_path(out_dir)
    if p.is_file():
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            return d if isinstance(d, dict) else {}
        except (OSError, json.JSONDecodeError):
            pass
    return {}


def _save_wiki_cache(out_dir: str | Path, cache: dict[str, Any]) -> None:
    p = _wiki_cache_path(out_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    with _WIKI_LOCK:
        # Merge with latest disk cache to prevent concurrent writers from dropping entries
        disk = _load_wiki_cache(out_dir)
        disk.update(cache)
        tmp = p.parent / f".wiki_cache.{os.getpid()}.{threading.get_ident()}.tmp"
        try:
            tmp.write_text(json.dumps(disk, ensure_ascii=False, indent=1), encoding="utf-8")
            for attempt in range(8):
                try:
                    os.replace(tmp, p)
                    return
                except PermissionError:
                    time.sleep(0.02 * (attempt + 1))
        except OSError:
            pass
        finally:
            try:
                if tmp.exists():
                    tmp.unlink(missing_ok=True)
            except OSError:
                pass


def _strip_html_tags(raw: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw or "")).strip()


def expand_visual_queries(
    queries: list[str] | None,
    *,
    keywords: list[str] | None = None,
    target_count: int = 3,
) -> list[str]:
    """Expand compound fallback queries (e.g. 'binary hex bytes architecture diagram') into 3-6 focused per-concept queries."""
    out: list[str] = []
    seen: set[str] = set()

    def _push(q_str: str) -> None:
        cleaned = re.sub(r"\s+", " ", (q_str or "").replace("_", " ")).strip(" -*•`\"'")
        if len(cleaned) < 3:
            return
        k = cleaned.casefold()
        if k not in seen:
            seen.add(k)
            out.append(cleaned)

    raw_list = [str(q or "").replace("_", " ").strip() for q in (queries or []) if str(q or "").strip()]
    # Separate natural AI queries from mechanical "<kw1> <kw2> <kw3> architecture diagram" fallback strings
    compound_tokens: list[str] = []
    for rq in raw_list:
        low = rq.lower()
        words = [w for w in re.split(r"[^a-z0-9+-]+", low) if w]
        core_words = [w for w in words if w not in _GENERIC_QUERY_STOPWORDS]
        is_mechanical_compound = low.endswith("architecture diagram") and len(core_words) >= 2 and len(raw_list) == 1
        if is_mechanical_compound:
            compound_tokens.extend(core_words)
        else:
            _push(rq)
            if len(raw_list) < target_count and len(core_words) >= 2:
                compound_tokens.extend(core_words)

    for kw in (keywords or []):
        kw_clean = str(kw or "").replace("_", " ").strip().lower()
        if kw_clean and kw_clean not in _GENERIC_QUERY_STOPWORDS:
            compound_tokens.append(kw_clean)

    if len(out) < target_count:
        for tok in compound_tokens:
            if tok in _CONCEPT_QUERY_EXPANSIONS:
                _push(_CONCEPT_QUERY_EXPANSIONS[tok])
            elif len(tok) >= 3:
                _push(f"{tok} diagram")
            if len(out) >= max(target_count + 2, 5):
                break

    for rq in raw_list:
        _push(rq)

    return out[:6]


def _score_commons_candidate(ptitle: str, orig_mime: str, tw: int, th: int) -> int:
    low = ptitle.lower()
    score = 0
    if orig_mime == "image/svg+xml":
        score += 4  # Vector diagrams rendered to PNG are crispest for study!
    if any(k in low for k in ("diagram", "chart", "scheme", "schematic", "architecture", "structure", "table", "hierarchy", "cycle", "encoding", "tree", "workflow")):
        score += 3
    if any(bad in low for bad in ("executable", "screenshot", "hexdump", "hex_dump", "album", "poster", "portrait", "photo_of", "selfie", "game_")):
        score -= 6
    if tw >= 400 and th >= 220:
        score += 1
    return score


def _search_wikimedia_commons_image(q: str) -> dict[str, Any] | None:
    """Search Wikimedia Commons File: namespace directly, ranking crisp educational/SVG diagrams highest."""
    r = _wiki_get(
        "https://commons.wikimedia.org/w/api.php",
        {
            "action": "query",
            "generator": "search",
            "gsrsearch": q,
            "gsrnamespace": 6,  # File: namespace
            "gsrlimit": 8,
            "prop": "imageinfo",
            "iiprop": "url|mime|size|extmetadata",
            "iiurlwidth": 640,
            "format": "json",
        },
    )
    if not r:
        return None
    try:
        pages = (r.json().get("query") or {}).get("pages") or {}
    except Exception:
        return None

    ranked = sorted(
        pages.values(),
        key=lambda p: (
            -_score_commons_candidate(
                str(p.get("title") or ""),
                str(((p.get("imageinfo") or [{}])[0] or {}).get("mime") or "").lower(),
                int(((p.get("imageinfo") or [{}])[0] or {}).get("thumbwidth") or 0),
                int(((p.get("imageinfo") or [{}])[0] or {}).get("thumbheight") or 0),
            ),
            int(p.get("index", 99)),
        ),
    )

    for page in ranked:
        ptitle = str(page.get("title") or "")
        if any(m in ptitle.lower() for m in _DISAMBIG_MARKERS):
            continue
        infos = page.get("imageinfo") or []
        if not infos:
            continue
        ii = infos[0] or {}
        orig_mime = str(ii.get("mime") or "").lower()
        if orig_mime and not orig_mime.startswith("image/"):
            continue
        turl = canonicalize_media_url(str(ii.get("thumburl") or ii.get("url") or ""))
        tw = int(ii.get("thumbwidth") or ii.get("width") or 0)
        th = int(ii.get("thumbheight") or ii.get("height") or 0)
        clean_title = re.sub(r"^File:", "", ptitle, flags=re.IGNORECASE).rsplit(".", 1)[0].replace("_", " ")
        if not turl or turl.lower().endswith(".svg") or is_junk_image_meta(url=turl, alt=clean_title, width=tw, height=th):
            continue
        try:
            img_resp = requests.get(turl, headers={"User-Agent": UA}, timeout=12)
        except Exception:
            continue
        ct = (img_resp.headers.get("content-type") or "").lower()
        if img_resp.status_code == 200 and ct.startswith("image/") and ct != "image/svg+xml" and len(img_resp.content) >= MIN_IMAGE_BYTES:
            extm = ii.get("extmetadata") or {}
            lic = _strip_html_tags((extm.get("LicenseShortName") or {}).get("value") or "") or "CC-BY-SA / Wikimedia Commons"
            artist = _strip_html_tags((extm.get("Artist") or {}).get("value") or "")[:60]
            credit = f"Wikimedia Commons ({clean_title}" + (f" · {artist}" if artist else "") + ")"
            return {
                "thumb_url": turl,
                "alt": clean_title or q,
                "credit": credit,
                "license": lic,
                "source_url": str(ii.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{ptitle.replace(' ', '_')}"),
                "bytes": img_resp.content,
            }
    return None


def fetch_wikimedia_image(query: str, out_dir: str | Path | None = None) -> dict[str, Any] | None:
    """Fetch 1 relevant Wikimedia Commons / Wikipedia thumbnail (0 API key) with CC-BY-SA attribution."""
    q = (query or "").strip()
    if not q:
        return None
    norm_q = "v3:" + unicodedata.normalize("NFKC", q).lower()
    cache = _load_wiki_cache(out_dir) if out_dir else {}
    if norm_q in cache:
        cached = cache[norm_q]
        if cached is None:
            return None
        if isinstance(cached, dict) and cached.get("thumb_url"):
            try:
                resp = requests.get(cached["thumb_url"], headers={"User-Agent": UA}, timeout=12)
                if resp.status_code == 200 and len(resp.content) >= MIN_IMAGE_BYTES:
                    return {**cached, "bytes": resp.content}
            except Exception:
                pass
            # Cached thumbnail failed/expired: evict stale entry and retry fresh search once
            cache.pop(norm_q, None)

    # Build clean query variants (exact + stripped generic suffix like "diagram"/"architecture")
    q_variants = [q]
    simplified = re.sub(r"\b(?:diagram|architecture|wheel|table|chart|illustration|infographic)\b", "", q, flags=re.IGNORECASE)
    simplified = re.sub(r"\s+", " ", simplified).strip()
    if simplified and len(simplified) >= 4 and simplified.lower() != q.lower():
        q_variants.append(simplified)

    # 1. Wikimedia Commons File: search (best source for real technical & scientific diagrams!)
    for qv in q_variants:
        commons_hit = _search_wikimedia_commons_image(qv)
        if commons_hit:
            info = {k: v for k, v in commons_hit.items() if k != "bytes"}
            if out_dir:
                cache[norm_q] = info
                _save_wiki_cache(out_dir, cache)
            return commons_hit

    # 2. Fallback: English Wikipedia then Vietnamese Wikipedia pageimages
    for qv in q_variants:
        for host in ("en.wikipedia.org", "vi.wikipedia.org"):
            r = _wiki_get(
                f"https://{host}/w/api.php",
                {
                    "action": "query",
                    "generator": "search",
                    "gsrsearch": qv,
                    "gsrlimit": 3,
                    "prop": "pageimages|info",
                    "inprop": "url",
                    "piprop": "thumbnail|name",
                    "pithumbsize": 640,
                    "format": "json",
                },
            )
            if not r:
                continue
            try:
                pages = (r.json().get("query") or {}).get("pages") or {}
            except Exception:
                continue
            for page in sorted(pages.values(), key=lambda x: x.get("index", 99)):
                ptitle = str(page.get("title") or "")
                if any(m in ptitle.lower() for m in _DISAMBIG_MARKERS):
                    continue
                thumb = page.get("thumbnail") or {}
                turl = canonicalize_media_url(str(thumb.get("source") or ""))
                if not turl or turl.lower().endswith(".svg") or is_junk_image_meta(url=turl, width=int(thumb.get("width") or 0), height=int(thumb.get("height") or 0)):
                    continue
                try:
                    img_resp = requests.get(turl, headers={"User-Agent": UA}, timeout=12)
                except Exception:
                    continue
                ct = (img_resp.headers.get("content-type") or "").lower()
                if img_resp.status_code == 200 and ct.startswith("image/") and ct != "image/svg+xml" and len(img_resp.content) >= MIN_IMAGE_BYTES:
                    info = {
                        "thumb_url": turl,
                        "alt": ptitle,
                        "credit": f"Wikimedia / Wikipedia ({ptitle})",
                        "license": "CC-BY-SA / Wikimedia",
                        "source_url": str(page.get("fullurl") or f"https://{host}/wiki/{ptitle.replace(' ', '_')}"),
                    }
                    if out_dir:
                        cache[norm_q] = info
                        _save_wiki_cache(out_dir, cache)
                    return {**info, "bytes": img_resp.content}

    if out_dir:
        cache[norm_q] = None
        _save_wiki_cache(out_dir, cache)
    return None


# ─── Tier 4 Fallback: Local Offline Visual Summary Card (SVG) ────────────────
def generate_visual_summary_svg(
    out_dir: str | Path,
    day_num: int,
    title: str,
    chapter_title: str,
    key_points: list[str],
    lesson_type: str = "concept",
) -> dict[str, Any]:
    """Generate a crisp 100% offline SVG visual concept map card (zero API, never fails)."""
    pts = [re.sub(r"^\s*[-*•]\s*", "", p).strip()[:76] for p in key_points if p and p.strip()][:4]
    if not pts:
        pts = [title[:76]]
    height = 175 + len(pts) * 44
    boxes = []
    for idx, pt in enumerate(pts):
        y = 112 + idx * 44
        boxes.append(
            f'<rect x="28" y="{y}" width="664" height="34" rx="8" fill="#1e293b" stroke="#38bdf8" stroke-width="1"/>'
            f'<circle cx="48" cy="{y + 17}" r="10" fill="#0284c7"/>'
            f'<text x="48" y="{y + 21}" text-anchor="middle" fill="#ffffff" font-family="Segoe UI,Arial,sans-serif" font-size="12" font-weight="bold">{idx + 1}</text>'
            f'<text x="68" y="{y + 22}" fill="#e2e8f0" font-family="Segoe UI,Arial,sans-serif" font-size="13">{html_escape(pt)}</text>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{height}" viewBox="0 0 720 {height}">'
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#0f172a"/><stop offset="100%" stop-color="#1e1b4b"/>'
        '</linearGradient></defs>'
        f'<rect width="720" height="{height}" rx="14" fill="url(#bg)"/>'
        f'<rect x="28" y="20" width="120" height="24" rx="12" fill="#0ea5e9" opacity="0.25"/>'
        f'<text x="88" y="36" text-anchor="middle" fill="#7dd3fc" font-family="Segoe UI,Arial,sans-serif" font-size="11" font-weight="bold">DAY {int(day_num)} · {html_escape(lesson_type.upper())}</text>'
        f'<text x="160" y="36" fill="#94a3b8" font-family="Segoe UI,Arial,sans-serif" font-size="12">{html_escape(chapter_title[:58])}</text>'
        f'<text x="28" y="76" fill="#f8fafc" font-family="Segoe UI,Arial,sans-serif" font-size="19" font-weight="bold">{html_escape(title[:58])}</text>'
        '<line x1="28" y1="92" x2="692" y2="92" stroke="#334155" stroke-width="1.5"/>'
        + "".join(boxes)
        + f'<text x="28" y="{height - 16}" fill="#64748b" font-family="Segoe UI,Arial,sans-serif" font-size="11">AskCpl Offline Visual Card · Tóm tắt trực quan cục bộ</text>'
        "</svg>"
    )
    digest = _hash8(day_num, title, len(pts))
    rel_path = f"media/d{int(day_num):04d}/card_{digest}.svg"
    abs_path = Path(out_dir) / rel_path
    abs_path.parent.mkdir(parents=True, exist_ok=True)
    abs_path.write_text(svg, encoding="utf-8")

    entry = {
        "id": f"m_{int(day_num):04d}_svg_{digest}",
        "day": int(day_num),
        "rel_path": rel_path,
        "source": "svg_card",
        "alt": f"Sơ đồ tóm tắt Day {day_num}: {title}",
        "width": 720,
        "height": height,
        "bytes": len(svg.encode("utf-8")),
        "credit": "AskCpl Offline Visual Card",
        "license": "Local Generated",
        "source_url": "",
    }
    save_media_manifest_entries(out_dir, {entry["id"]: entry})
    return entry


# ─── Unified 4-Tier Visual Enricher ──────────────────────────────────────────
def enrich_lesson_visuals(
    out_dir: str | Path,
    day_record: dict[str, Any],
    *,
    web_images: list[dict[str, Any]] | None = None,
    enable_wikimedia: bool = True,
    enable_svg_card_fallback: bool = True,
    max_images: int = 3,
    log_fn=None,
) -> list[dict[str, Any]]:
    """Run the 4-tier visual pipeline for 1 lesson and attach `visual_assets` safely."""
    def _log(msg: str) -> None:
        if log_fn:
            try:
                log_fn(msg)
            except Exception:
                pass

    day_num = int(day_record.get("day") or 1)
    assets: list[dict[str, Any]] = list(day_record.get("visual_assets") or [])
    seen_hashes: list[str] = [str(a.get("ahash")) for a in assets if a.get("ahash")]

    # Tier 1: Web AI images (base64 fetched in page-context by addon)
    for idx, im in enumerate(web_images or [], start=1):
        if len(assets) >= max_images:
            break
        if not isinstance(im, dict) or not im.get("b64"):
            continue
        if is_junk_image_meta(
            url=str(im.get("url") or ""),
            alt=str(im.get("alt") or ""),
            width=int(im.get("width") or 0),
            height=int(im.get("height") or 0),
            mime=str(im.get("mime") or "image/png"),
        ):
            continue
        try:
            raw = base64.b64decode(im["b64"])
        except Exception:
            continue
        saved = _save_image_asset(
            out_dir, day_num, f"web_{idx:02d}", raw,
            source="web",
            alt=str(im.get("alt") or f"Minh họa Web AI Day {day_num}"),
            credit=f"Web AI ({(day_record.get('provenance') or {}).get('provider', 'web')})",
            license_name="AI / Web Capture",
            source_url=str(im.get("url") or ""),
            seen_hashes=seen_hashes,
        )
        if saved:
            assets.append(saved)

    # Tier 2: Mermaid diagrams are already embedded in `day_record["mermaid_blocks"]` (0-API offline)
    has_mermaid = bool(day_record.get("mermaid_blocks"))

    # Tier 3: Wikimedia Commons / Wikipedia (0 API key, auto-expanded per-concept queries)
    if enable_wikimedia and len(assets) < max_images:
        queries = expand_visual_queries(
            day_record.get("visual_queries") or [],
            keywords=day_record.get("keywords") or [],
            target_count=max_images,
        )
        for q_idx, q in enumerate(queries, start=1):
            if len(assets) >= max_images:
                break
            try:
                wiki_res = fetch_wikimedia_image(q, out_dir=out_dir)
            except Exception:
                wiki_res = None
            if not wiki_res or not wiki_res.get("bytes"):
                continue
            saved = _save_image_asset(
                out_dir, day_num, f"wiki_{q_idx:02d}", wiki_res["bytes"],
                source="wiki",
                alt=str(wiki_res.get("alt") or q),
                credit=str(wiki_res.get("credit") or "Wikimedia"),
                license_name=str(wiki_res.get("license") or "CC-BY-SA"),
                source_url=str(wiki_res.get("source_url") or ""),
                seen_hashes=seen_hashes,
            )
            if saved:
                assets.append(saved)

    # Tier 4: Local Offline SVG Visual Card fallback (only if 0 images AND 0 mermaid diagrams)
    if enable_svg_card_fallback and not assets and not has_mermaid:
        summary_lines = [
            ln.strip() for ln in str((day_record.get("sections") or {}).get("summary") or day_record.get("summary") or "").splitlines()
            if ln.strip()
        ]
        if not summary_lines:
            summary_lines = [g["term"] + ": " + g["definition"] for g in (day_record.get("glossary") or [])[:4]]
        card = generate_visual_summary_svg(
            out_dir,
            day_num,
            title=str(day_record.get("title") or f"Day {day_num}"),
            chapter_title=str(day_record.get("chapter_title") or ""),
            key_points=summary_lines,
            lesson_type=str(day_record.get("lesson_type") or "concept"),
        )
        assets.append(card)

    day_record["visual_assets"] = assets
    if assets or has_mermaid:
        _log(f"🖼️ Day {day_num}: {len(assets)} ảnh/card cục bộ + {len(day_record.get('mermaid_blocks') or [])} sơ đồ Mermaid.")
    return assets
