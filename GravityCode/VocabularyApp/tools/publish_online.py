# -*- coding: utf-8 -*-
"""tools/publish_online.py — ĐÓNG GÓI & ĐẨY DỮ LIỆU LÊN GITHUB để học trên ĐIỆN THOẠI.

BỐI CẢNH (17/11): dữ liệu hiện tại quá lớn để push lên repo:
    course.json  8 × ~55 MB  = 443 MB   (>50 MB ⇒ cảnh báo)
    media/       211.549 file = 2,6 GB  (repo >5 GB ⇒ GitHub cảnh báo)
    manifest     103 MB                  (>100 MB ⇒ BỊ CHẶN push)
⇒ Không thể push thẳng. Chiến lược **2 tầng**:

  TẦNG 1 — NỘI DUNG (nhỏ, tải nhanh) → **GitHub Pages** (repo hiện tại)
      web/data/<slug>/index.json          ~ danh sách 2.520 ngày + metadata
      web/data/<slug>/day/<n>.json        nội dung 1 ngày (~25 KB)
      ⇒ 8 khóa × 2.520 × 25 KB ≈ 500 MB (dưới giới hạn Pages 1 GB)

  TẦNG 2 — MEDIA (nặng, tải theo nhu cầu) → **GitHub Releases**
      1 asset .zip cho mỗi (khóa × tháng) ≈ 11 MB
      ⇒ 8 khóa × 84 tháng = 672 asset (1 release/khóa ⇒ 84 asset/release)
      Điện thoại tải gói tháng khi học tới tháng đó (~11 MB), giải nén client-side.

  TẦNG 3 — TIẾN ĐỘ → localStorage trên máy (không cần server, không tốn băng thông).

Cách dùng:
  python tools/publish_online.py --pack --lang tiếng_nhật     # đóng gói 1 khóa
  python tools/publish_online.py --pack --all                 # đóng gói tất cả
  python tools/publish_online.py --pages                     # copy sang web/ (Pages)
  python tools/publish_online.py --upload --lang tiếng_nhật --tag v1
      (cần $env:GITHUB_TOKEN hoặc --token)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import time
import unicodedata
import urllib.request
import urllib.error
import urllib.parse
import zipfile
import tempfile
from pathlib import Path
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CD = os.path.join(BASE, "data", "ai_courses")
MEDIA_DIR = os.path.join(BASE, "data", "media")
OUT = os.path.join(BASE, "publish")
WEB = os.path.join(BASE, "web")
GITHUB_REPO = os.environ.get("GITHUB_REPO", "ThaiBao1991/Project1")
RAW_MEDIA = "https://raw.githubusercontent.com/ThaiBao1991/VocabularyData/main/media"
from ai.course_db import _read_course
from ai.media_resolver import course_media_refs, is_course_recording


def raw_media_base(month, base=RAW_MEDIA):
    commit = month.get("media_commit", "")
    if len(commit) == 40 and all(c in "0123456789abcdef" for c in commit):
        return base.replace("/main/media", f"/{commit}/media")
    return base


def pack_month(destination, slug, day_nums, media_dir, previous=None, fetch=urllib.request.urlretrieve,
               required=()):
    """Overlay available assets on a verified earlier ZIP after local cleanup."""
    destination = Path(destination)
    previous = previous or {}
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        previous_zip = destination
        staged = Path(temp) / "updated.zip"
        if previous.get("files"):
            digest = previous.get("revision")
            valid_local = previous_zip.is_file() and previous_zip.stat().st_size == previous["bytes"]
            if valid_local and digest:
                valid_local = hashlib.sha256(previous_zip.read_bytes()).hexdigest() == digest
            if not valid_local:
                previous_zip = Path(temp) / "base.zip"
                fetch(f"{raw_media_base(previous)}/{ascii_slug(slug)}/{destination.name}", str(previous_zip))
            if previous_zip.stat().st_size != previous["bytes"]:
                raise ValueError(f"{slug}/{destination.name}: kích thước ZIP gốc sai")
            if digest and hashlib.sha256(previous_zip.read_bytes()).hexdigest() != digest:
                raise ValueError(f"{slug}/{destination.name}: sai phiên bản ZIP gốc")
        local = {}
        for day in day_nums:
            folder = Path(media_dir) / f"d{day:04d}"
            for path in sorted(folder.glob("*")):
                if path.is_file():
                    local[folder.name + "/" + path.name] = path
        with zipfile.ZipFile(staged, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as out:
            if previous.get("files"):
                with zipfile.ZipFile(previous_zip) as old:
                    if len(old.namelist()) != previous["files"] or old.testzip() is not None:
                        raise ValueError(f"{slug}/{destination.name}: ZIP gốc lỗi")
                    for item in old.infolist():
                        if item.filename not in local:
                            out.writestr(item, old.read(item))
            for name, path in local.items():
                out.write(path, name)
            count = len(out.namelist())
        if not count:
            raise ValueError(f"{slug}/{destination.name}: gói rỗng")
        with zipfile.ZipFile(staged) as archive:
            missing = set(required).difference(archive.namelist())
            if missing:
                raise ValueError(f"{slug}/{destination.name}: thiếu {len(missing)} tệp, ví dụ {min(missing)}")
        size = staged.stat().st_size
        revision = hashlib.sha256(staged.read_bytes()).hexdigest()
        # Copy into a sibling inheriting the destination directory's Windows ACL.
        _copy_atomic(staged, destination)
    return count, size, revision


def _log(m):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {m}", flush=True)


def _slug_dirs(slug: str):
    """(media dir, day-json dir) cho 1 khóa."""
    from ai.paths import canonical_slug
    cs = canonical_slug(slug)
    return (os.path.join(MEDIA_DIR, cs), os.path.join(OUT, cs, "day"))


_MANIFEST_DAYS = None


def _manifest_days() -> dict:
    """{(slug, day): {ref: rel_path}} đọc MỘT LẦN từ data/media/index.json.

    VÌ SAO CẦN (đo thật 17/11/2026): checkpoint `_pipeline/days/dXXXX/*.json`
    chỉ có 14/31 ref của ngày 1 tiếng Trung (14/23 của tiếng Anh) ⇒ web thiếu
    ảnh/audio dù file ĐÃ nằm trong gói zip. Manifest 103 MB có ĐỦ 211.636 entry
    (ref → rel_path) nên là nguồn bản đồ chính xác.

    Chỉ đọc 1 lần cho cả 8 khóa × 2.520 ngày (không đọc lại 2.520 lần).
    """
    from ai.paths import canonical_slug
    global _MANIFEST_DAYS
    if _MANIFEST_DAYS is not None:
        return _MANIFEST_DAYS
    out: dict = {}
    p = os.path.join(MEDIA_DIR, "index.json")
    t0 = time.time()
    if os.path.isfile(p):
        try:
            with open(p, encoding="utf-8") as f:
                m = json.load(f)
            for ref, e in (m.get("items") or {}).items():
                if not isinstance(e, dict):
                    continue
                lang = e.get("lang") or ""
                try:
                    day = int(e.get("day") or 0)
                except Exception:
                    day = 0
                rel = e.get("rel_path") or ""
                if lang and day and rel:
                    out.setdefault((canonical_slug(lang), day), {})[ref] = rel
            _log(f"manifest: {len(m.get('items') or {})} entry · "
                 f"{len(out)} (khóa, ngày) · đọc {time.time()-t0:.1f}s")
        except Exception as e:
            _log(f"⚠ không đọc được manifest: {e}")
    else:
        _log("⚠ không thấy data/media/index.json — chỉ dùng checkpoint/overlay")
    # Overlay bù các ref media_map web bị thiếu trong manifest (Trung/Nhật…).
    ovp = os.path.join(MEDIA_DIR, "webmap_overlay.json")
    if os.path.isfile(ovp):
        try:
            with open(ovp, encoding="utf-8") as f:
                ov = json.load(f)
            n_ov = 0
            for e in [*(ov.get("items") or {}).values(), *(ov.get("scoped_items") or {}).values()]:
                if not isinstance(e, dict):
                    continue
                lang = e.get("lang") or ""
                try:
                    day = int(e.get("day") or 0)
                except Exception:
                    day = 0
                rel = e.get("rel_path") or ""
                if lang and day and rel:
                    out.setdefault((canonical_slug(lang), day), {})[e["id"]] = rel
                    n_ov += 1
            _log(f"overlay webmap: {n_ov} ref")
        except Exception as e:
            _log(f"⚠ không đọc được overlay: {e}")
    _MANIFEST_DAYS = out
    return out


def _day_media_map(slug: str, day: int) -> dict:
    """{ref: rel_path} cho media của 1 ngày.

    Nguồn 1: checkpoint `_pipeline/days/dXXXX/{images,audio}.json` (nhỏ, nhanh).
    Nguồn 2: manifest `data/media/index.json` — GHI ĐÈ để bù các ref checkpoint
             thiếu (bug 17/11: thiếu 17/31 ref ⇒ mất ảnh/audio trên web).
    """
    out = {}
    base = os.path.join(CD, slug, "_pipeline", "days", f"d{day:04d}")
    for stage in ("images", "audio"):
        fp = os.path.join(base, stage + ".json")
        if not os.path.isfile(fp):
            continue
        try:
            with open(fp, encoding="utf-8") as f:
                cp = json.load(f)
        except Exception:
            continue
        data = cp.get("data") or {}
        for e in (data.get("images") or []):
            if isinstance(e, dict) and e.get("id") and e.get("rel_path"):
                out[e["id"]] = e["rel_path"]
        for tr in (data.get("tracks") or []) + (data.get("dialogue_tracks") or []):
            if not isinstance(tr, dict):
                continue
            rid = tr.get("ref") or tr.get("id")
            rel = tr.get("file") or tr.get("rel_path")
            if rid and rel:
                out[rid] = rel
    # Bù từ manifest (nguồn đầy đủ) — ghi đè nếu trùng.
    out.update(_manifest_days().get((slug, int(day)), {}))
    return out


def pack_course(slug: str, zip_month: bool = True) -> dict:
    """Tách course.json thành: index.json + day/<n>.json + media/<YYYY-MM>.zip."""
    src = os.path.join(CD, slug, "course.json")
    if not (os.path.isfile(src) or os.path.isfile(src + ".gz")):
        return {"slug": slug, "error": "không có course.json"}
    _log(f"đọc {slug} …")
    course = _read_course(src)
    days = course.get("days") or []
    if not days:
        raise ValueError(f"{slug}: khóa không có dữ liệu ngày")
    old_dir = Path(WEB) / "data" / slug
    old_index = old_dir / "index.json"
    old_months = {m["key"]: m for m in json.loads(old_index.read_bytes())["months"]} if old_index.exists() else {}
    media_dir, day_dir = _slug_dirs(slug)
    zip_dir = os.path.join(OUT, slug, "media")
    os.makedirs(day_dir, exist_ok=True)
    os.makedirs(zip_dir, exist_ok=True)
    packing = Path(OUT) / slug / ".packing"
    packing.touch()

    index = {"slug": slug, "level": course.get("level", ""),
             "total_days": len(days), "days": [], "months": []}
    months = {}
    required = {}
    n_day = 0
    for d in days:
        try:
            n = int(d.get("day", 0))
        except Exception:
            continue
        # 1) nội dung 1 ngày (bỏ phần media khỏi lesson để nhẹ)
        lesson = {k: v for k, v in d.items() if k != "media"}
        lesson["media"] = {"vocab_audio": (d.get("media") or {}).get("vocab_audio", {}),
                           "dialogue_audio": (d.get("media") or {}).get("dialogue_audio", {})}
        # 1b) MAP ref → đường dẫn file (để web tải đúng file trong gói zip).
        # Đọc từ CHECKPOINT (nhỏ) thay vì manifest 103 MB.
        old_day = old_dir / "day" / f"{n:04d}.json"
        carried = json.loads(old_day.read_bytes()).get("media_map", {}) if old_day.exists() else {}
        scoped = {**carried, **_day_media_map(slug, n)} if zip_month else carried
        refs = course_media_refs(d)
        direct = {ref for ref in refs if is_course_recording(ref)}
        if direct:
            for ref in direct:
                if not (Path(WEB)/ref).is_file():
                    raise ValueError(f"{slug}/{n}: thiếu bản thu {ref}")
            scoped = {ref: path for ref, path in scoped.items() if ref in refs and ref not in direct}
        prefix = f"media/{slug}/d{n:04d}/"
        for dialogue in d.get("dialogue") or []:
            for turn in dialogue.get("turns") or []:
                for field in ("audio_ref", "vi_audio_ref"):
                    ref = turn.get(field)
                    if ref in direct:
                        continue
                    if ref and not scoped.get(ref, "").startswith(prefix):
                        raise ValueError(f"{slug}/{n}: thiếu đường dẫn gói cho {ref} ({field})")
        lesson["media_map"] = scoped
        with open(os.path.join(day_dir, f"{n:04d}.json"), "w", encoding="utf-8") as f:
            json.dump(lesson, f, ensure_ascii=False, separators=(",", ":"))
        n_day += 1
        # 2) gom media theo tháng
        mkey = f"{n // 30 + 1:02d}"          # 30 ngày ≈ 1 "tháng học"
        required.setdefault(mkey, set()).update(rel.removeprefix(f"media/{slug}/")
            for rel in lesson["media_map"].values() if rel.startswith(prefix))
        months.setdefault(mkey, []).append(n)
        index["days"].append({"day": n, "title": d.get("title", ""),
                               "phase": d.get("phase", ""),
                               "level": d.get("level", ""),
                               "month": mkey,
                               "n_vocab": len(d.get("vocab") or []),
                               "n_quiz": sum(len(v) for v in (d.get("quiz") or {}).values()
                                             if isinstance(v, list))})

    # 3) đóng gói media theo nhóm 30 ngày
    n_zip = 0
    total_mb = 0
    if not zip_month:
        for mkey, day_nums in sorted(months.items()):
            index["months"].append(old_months.get(mkey) or {"key": mkey, "days": [day_nums[0], day_nums[-1]],
                                    "zip": f"media/m{mkey}.zip", "files": 0, "bytes": 0})
        with open(os.path.join(OUT, slug, "index.json"), "w", encoding="utf-8") as f:
            json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
        packing.unlink()
        _log(f"✅ {slug}: {n_day} ngày (KHÔNG nén media)")
        return {"slug": slug, "days": n_day, "zips": 0, "media_mb": 0}
    for mkey, day_nums in sorted(months.items()):
        zpath = os.path.join(zip_dir, f"m{mkey}.zip")
        n_files, sz, revision = pack_month(zpath, slug, day_nums, media_dir, old_months.get(mkey),
                                           required=required[mkey])
        total_mb += sz / 1024 / 1024
        n_zip += 1
        index["months"].append({"key": mkey, "days": [day_nums[0], day_nums[-1]],
                                "zip": f"media/m{mkey}.zip", "files": n_files,
                                "bytes": sz, "revision": revision})
        _log(f"   gói {slug} m{mkey}: {n_files} file, {sz/1024/1024:.1f} MB")

    with open(os.path.join(OUT, slug, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
    packing.unlink()
    _log(f"✅ {slug}: {n_day} ngày · {n_zip} gói media · tổng media {total_mb:.0f} MB")
    return {"slug": slug, "days": n_day, "zips": n_zip, "media_mb": total_mb}


def publish_pages() -> int:
    """Copy web/ + dữ liệu đã đóng gói vào web/data/ (để GitHub Pages phục vụ)."""
    dst = os.path.join(WEB, "data")
    os.makedirs(dst, exist_ok=True)
    n = 0
    total = 0
    langs = []
    names = {}
    for slug in sorted(os.listdir(OUT)):
        sdir = os.path.join(OUT, slug)
        if (Path(sdir) / ".packing").exists():
            raise ValueError(f"{slug}: cần hoàn tất đóng gói trước khi xuất bản")
        if not os.path.isfile(os.path.join(sdir, "index.json")):
            continue
        ddir = os.path.join(dst, slug)
        index_path = Path(sdir) / "index.json"
        index = json.loads(index_path.read_bytes())
        numbers = [int(d["day"]) for d in index.get("days", [])]
        expected = set(range(1, 2521))
        if len(numbers) != 2520 or set(numbers) != expected:
            raise ValueError(f"{slug}: chỉ phát hành khi đủ 2.520 ngày")
        sources = [Path(sdir) / "day" / f"{n:04d}.json" for n in numbers]
        if not all(p.is_file() for p in sources):
            raise ValueError(f"{slug}: bản đóng gói còn thiếu tệp ngày")
        target = Path(ddir)
        (target / "day").mkdir(parents=True, exist_ok=True)
        for source in sources:
            _copy_atomic(source, target / "day" / source.name)
        _copy_atomic(index_path, target / "index.json")
        for root, _d, files in os.walk(os.path.join(ddir, "day")):
            for fn in files:
                total += os.path.getsize(os.path.join(root, fn))
                n += 1
        langs.append(slug)
        names[slug] = _display_name(slug)
        # File TỪ VỰNG (tab Danh sách · Flashcard · Ôn tập) — export từ course.json
        vp = os.path.join(dst, slug + ".json")
        vocab = _export_vocab(slug)
        with open(vp, "w", encoding="utf-8") as f:
            json.dump({"vocabularies": vocab}, f, ensure_ascii=False,
                      separators=(",", ":"))
        total += os.path.getsize(vp)
        n += 1
        _log(f"  {slug}: index.json + day/*.json + {slug}.json ({len(vocab)} từ)")

    # Danh sách khóa cho web (dropdown ngôn ngữ) — MERGE với bản đang có.
    # FIX 2026-11-18: trước đây ghi đè bằng đúng các khóa có trong `publish/`
    # ⇒ pack lẻ 1 khóa rồi `--pages` sẽ làm web MẤT 7 khóa còn lại.
    idx_path = os.path.join(dst, "index.json")
    old = {}
    if os.path.isfile(idx_path):
        try:
            with open(idx_path, encoding="utf-8") as f:
                old = json.load(f) or {}
        except Exception:
            old = {}
    all_langs = sorted(set(old.get("languages") or []) | set(langs))
    all_names = dict(old.get("names") or {})
    all_names.update(names)
    with open(idx_path, "w", encoding="utf-8") as f:
        json.dump({"languages": all_langs, "names": all_names}, f,
                  ensure_ascii=False, indent=1)
    _log(f"✅ Pages: {n} file · {total/1024/1024:.0f} MB trong {dst} · "
         f"{len(all_langs)} khóa")
    return 0


def _copy_atomic(source, target):
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as dest:
        name = Path(dest.name)
    try:
        shutil.copyfile(source, name)
        os.replace(name, target)
    finally:
        name.unlink(missing_ok=True)


def _display_name(slug: str) -> str:
    """Tên hiển thị: 'tiếng_nhật' → 'Tiếng Nhật'."""
    return slug.replace("tiếng_", "Tiếng ").replace("_", " ").title()


def _export_vocab(slug: str, limit_per_day: int = 0) -> list:
    """Xuất danh sách từ vựng (tab Danh sách · Flashcard · Ôn tập)."""
    src = os.path.join(CD, slug, "course.json")
    out = []
    if not (os.path.isfile(src) or os.path.isfile(src + ".gz")):
        return out
    course = _read_course(src)
    for d in (course.get("days") or []):
        dn = d.get("day")
        for v in (d.get("vocab") or []):
            if not isinstance(v, dict):
                continue
            out.append({
                "word": v.get("word", ""),
                "meaning": v.get("meaning_vi", ""),
                "reading": v.get("reading", "") or v.get("pronunciation", ""),
                "type": v.get("part_of_speech", "") or v.get("pos", ""),
                "topic": d.get("topic", "") or d.get("title", ""),
                "date_tag": f"Day {dn}",
                "example": v.get("example_sentence", ""),
                "image_ref": v.get("image_ref", ""),
                "audio_ref": v.get("audio_ref", ""),
            })
    return out


def ascii_slug(slug: str) -> str:
    """Slug ASCII cho tag release (URL GitHub không nhận Unicode thoải mái).

    'tiếng_nhật' → 'tieng-nhat'  (bỏ dấu, space → '-')
    Lưu ý: 'đ' KHÔNG tách được bằng NFD ⇒ phải thay tay thành 'd'.
    """
    s = (slug or "").replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("_", "-").replace(" ", "-")
    s = re.sub(r"[^A-Za-z0-9-]", "", s).strip("-").lower()
    return s or "lang"


def release_tag(slug: str, ver: str = "v1") -> str:
    return f"data-{ascii_slug(slug)}-{ver}"


def _github_token() -> str:
    """Lấy token GitHub có quyền GHI lên repo — KHÔNG bật hộp thoại đăng nhập.

    Xem tools/gh_token.py. Thứ tự: $env:GITHUB_TOKEN → file token cục bộ
    (%LOCALAPPDATA%\\VocabularyApp\\github_token.txt) → settings.json →
    `git credential fill` (chế độ không tương tác, 15 giây).
    """
    from gh_token import get_token
    return get_token()


def upload_release(slug: str, tag: str, token: str) -> int:
    """Đẩy gói media của 1 khóa lên 1 GitHub Release."""
    zdir = os.path.join(OUT, slug, "media")
    if not os.path.isdir(zdir):
        _log(f"⚠ chưa đóng gói {slug}")
        return 1
    api = f"https://api.github.com/repos/{GITHUB_REPO}"
    headers = {"Authorization": f"Bearer {token}",
               "Accept": "application/vnd.github+json",
               "User-Agent": "VocabularyApp-publisher"}

    def _req(url, data=None, method=None, headers_extra=None):
        h = dict(headers)
        if headers_extra:
            h.update(headers_extra)
        body = json.dumps(data).encode() if data is not None else None
        if body:
            h["Content-Type"] = "application/json"
        r = urllib.request.Request(url, data=body, headers=h, method=method)
        with urllib.request.urlopen(r, timeout=180) as resp:
            return json.loads(resp.read().decode() or "{}")

    # Tìm release đã có. ⚠ KHÔNG dùng /releases/tags/<tag>: GitHub cho phép
    # NHIỀU draft trùng tag (đo thật 17/11: 2 release `data-tieng-nhat-v1`,
    # 1 rỗng + 1 có 43 asset) ⇒ endpoint đó trả bản rỗng ⇒ upload 404.
    # Nay: liệt kê tất cả release, chọn bản cùng tag có NHIỀU asset nhất.
    rel = None
    try:
        all_rels = _req(f"{api}/releases?per_page=100")
        same = [r for r in all_rels if r.get("tag_name") == tag]
        if same:
            same.sort(key=lambda r: len(r.get("assets") or []), reverse=True)
            rel = same[0]
            _log(f"release {tag} đã tồn tại — dùng lại "
                 f"({len(rel.get('assets') or [])} asset)")
            # dọn các bản trùng RỖNG (không có asset) để khỏi gây nhiễu
            for r in same[1:]:
                if not (r.get("assets") or []):
                    try:
                        _req(f"{api}/releases/{r['id']}", method="DELETE")
                        _log(f"   đã xoá release trùng rỗng id={r['id']}")
                    except Exception:
                        pass
    except Exception as e:
        _log(f"⚠ không liệt kê được release: {e}")
    if rel is None:
        rel = _req(f"{api}/releases", {
            "tag_name": tag, "name": f"Vocabulary data — {slug}",
            "body": f"Nội dung học + media của khóa {slug} (gói theo 30 ngày).",
            "draft": False}, method="POST")
        _log(f"đã tạo release {tag}")

    existing = {a.get("name") for a in (rel.get("assets") or [])}
    # Draft ⇒ điện thoại KHÔNG tải được (chỉ user đã đăng nhập thấy).
    # Luôn xuất bản release trước khi coi là xong.
    if rel.get("draft"):
        try:
            rel = _req(f"{api}/releases/{rel['id']}", {"draft": False}, method="PATCH")
            _log(f"đã xuất bản release {tag} (draft → public)")
        except Exception as e:
            _log(f"⚠ không xuất bản được release: {e}")
    n = 0
    for fn in sorted(os.listdir(zdir)):
        if fn in existing:
            continue
        fp = os.path.join(zdir, fn)
        if os.path.getsize(fp) == 0:
            continue          # gói rỗng (media chưa bù tới) ⇒ bỏ qua
        # ⚠ Upload asset phải dùng host **uploads.github.com** (đo thật 17/11:
        # POST api.github.com/repos/.../releases/{id}/assets trả **404 Not Found**
        # với repo này, còn uploads.github.com thì OK).
        url = (f"https://uploads.github.com/repos/{GITHUB_REPO}/releases/"
               f"{rel['id']}/assets?name={urllib.parse.quote(fn)}")
        h = dict(headers)
        h["Content-Type"] = "application/octet-stream"
        with open(fp, "rb") as fh:
            data = fh.read()
        r = urllib.request.Request(url, data=data, headers=h, method="POST")
        with urllib.request.urlopen(r, timeout=3600) as resp:
            resp.read()
        n += 1
        _log(f"   ↑ {fn} ({os.path.getsize(fp)/1024/1024:.1f} MB)")
    _log(f"✅ {slug}: đã đẩy {n} asset vào release {tag}")
    return 0


def main() -> int:
    global GITHUB_REPO
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--pack", action="store_true", help="đóng gói nội dung + media")
    ap.add_argument("--no-zip", action="store_true",
                    help="chỉ tách ngày (bỏ qua nén media) — dùng để thử nhanh")
    ap.add_argument("--pages", action="store_true", help="copy sang web/ (Pages)")
    ap.add_argument("--upload", action="store_true", help="đẩy lên GitHub Release")
    ap.add_argument("--tag", default="")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPO", GITHUB_REPO))
    args = ap.parse_args()
    GITHUB_REPO = args.repo

    if args.pack:
        slugs = ([args.lang] if args.lang else
                 [s for s in sorted(os.listdir(CD))
                  if any((Path(CD) / s / f).is_file() for f in ("course.json", "course.json.gz"))])
        for s in slugs:
            pack_course(s, zip_month=not args.no_zip)
    if args.pages:
        publish_pages()
    if args.upload:
        tok = args.token or _github_token()
        if not tok:
            print("⚠ thiếu GITHUB_TOKEN (--token, $env:GITHUB_TOKEN hoặc settings.json)")
            return 1
        slugs = ([args.lang] if args.lang else
                 [s for s in sorted(os.listdir(OUT))
                  if os.path.isdir(os.path.join(OUT, s, "media"))])
        for s in slugs:
            upload_release(s, args.tag or release_tag(s), tok)
    return 0


if __name__ == "__main__":
    import urllib.parse
    sys.exit(main())
