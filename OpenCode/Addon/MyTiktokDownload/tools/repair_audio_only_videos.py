#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quét toàn bộ kho lưu trữ (mặc định D:\\dlvideott), phát hiện các file .mp4 bị lỗi chỉ có nhạc nền
(thiếu luồng hình ISO BMFF 'vide'), xóa sạch các file lỗi đó, gỡ ID khỏi db_bookmarked.js / db_likes.js,
và tự động tải bù lại bản đầy đủ CẢ HÌNH + NHẠC (HD H.264/HEVC + AAC) bằng kiến trúc Pipelined
(1 luồng giải mã API nhịp an toàn + 6 luồng tải CDN song song HTTP Keep-Alive, hỗ trợ resume tự động).
"""
import argparse
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from downloader import TikTokDownloader, mp4_has_video_track, resolve_cookies_file
from ext_sync import ExtensionSync


def _collect_author_hints(sync: ExtensionSync) -> dict:
    """Lấy map {video_id: unique_id} từ db_videos.js + db_authors.js + logs/native_host.log."""
    hints = {}
    try:
        dbv = sync._decode_file(sync.files["videos"], sync.var_names["videos"]) or {}
        dba = sync._decode_file(sync.files["authors"], sync.var_names["authors"]) or {}
        for vid, vinfo in dbv.items():
            if not isinstance(vinfo, dict):
                continue
            aid = str(vinfo.get("authorId") or "")
            aobj = dba.get(aid) or {}
            uids = aobj.get("uniqueIds") or []
            if uids and uids[0]:
                hints[str(vid)] = str(uids[0])
    except Exception as e:
        print(f"[WARN] Không đọc hết db_videos/db_authors: {e}")

    nlog = PROJECT_ROOT / "logs" / "native_host.log"
    if nlog.exists():
        try:
            txt = nlog.read_text(encoding="utf-8", errors="replace")
            for vid, auth in re.findall(r"Đang tải bù video (\d+) \(@([^)]+)\)", txt):
                if auth and vid not in hints:
                    hints[vid] = auth
        except Exception:
            pass
    return hints


def _make_session(pool_size: int = 12) -> requests.Session:
    sess = requests.Session()
    adapter = HTTPAdapter(pool_connections=pool_size, pool_maxsize=pool_size, max_retries=1)
    sess.mount("https://", adapter)
    sess.mount("http://", adapter)
    sess.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
    return sess


def main() -> int:
    parser = argparse.ArgumentParser(description="Xóa file MP4 chỉ có nhạc & tải bù lại bản đủ hình + nhạc")
    parser.add_argument("--archive", default=r"D:\dlvideott", help="Thư mục gốc kho lưu trữ (mặc định: D:\\dlvideott)")
    parser.add_argument("--delete-only", action="store_true", help="Chỉ xóa file lỗi & gỡ khỏi DB, không chạy tải bù")
    args = parser.parse_args()

    archive_root = Path(args.archive)
    if not archive_root.exists():
        print(f"❌ Không tìm thấy thư mục kho lưu trữ: {archive_root}")
        return 1

    sync = ExtensionSync(str(archive_root))
    author_hints = _collect_author_hints(sync)
    pending_manifest = sync.ext_path / "repair_pending_ids.json"

    fav_vdir = archive_root / "data" / "Favorites" / "videos"
    fav_cdir = archive_root / "data" / "Favorites" / "covers"
    likes_vdir = archive_root / "data" / "Likes" / "videos"
    likes_cdir = archive_root / "data" / "Likes" / "covers"

    # Dọn các file tạm _tmp_* còn sót (nếu có)
    for vd in (fav_vdir, likes_vdir):
        if vd.exists():
            for tf in vd.glob("_tmp_*"):
                tf.unlink(missing_ok=True)

    targets = [
        ("bookmarked", "b", fav_vdir, fav_cdir),
        ("likes", "l", likes_vdir, likes_cdir),
    ]

    broken_items = []  # [(db_key, cat_short, vid_id, mp4_path, cover_path)]
    valid_before = 0
    reclaimed_bytes = 0

    print(f"🔍 Đang quét cấu trúc ISO BMFF ('vide' handler) trên {archive_root}...")
    for db_key, cat_short, vdir, cdir in targets:
        if not vdir.exists():
            continue
        with os.scandir(vdir) as it:
            for entry in it:
                if not entry.is_file() or not entry.name.endswith(".mp4"):
                    continue
                p = Path(entry.path)
                if mp4_has_video_track(p):
                    valid_before += 1
                else:
                    vid_id = entry.name[:-4]
                    reclaimed_bytes += p.stat().st_size
                    broken_items.append((db_key, cat_short, vid_id, p, cdir / f"{vid_id}.jpg"))

    # Phục hồi danh sách pending từ repair_pending_ids.json hoặc từ bản backup pre_repair (nếu phiên trước đã xóa file)
    seen_broken = set((k, v) for (k, _c, v, _mp, _cp) in broken_items)
    if pending_manifest.exists():
        try:
            saved_pending = json.loads(pending_manifest.read_text(encoding="utf-8"))
            recovered_on_disk = {"bookmarked": [], "likes": []}
            for row in saved_pending:
                db_k, cat_s, vid = row["db_key"], row["cat_short"], str(row["vid_id"])
                vdir = fav_vdir if db_k == "bookmarked" else likes_vdir
                cdir = fav_cdir if db_k == "bookmarked" else likes_cdir
                mp4_p = vdir / f"{vid}.mp4"
                if mp4_has_video_track(mp4_p):
                    recovered_on_disk.setdefault(db_k, []).append(vid)
                    continue
                if (db_k, vid) not in seen_broken:
                    broken_items.append((db_k, cat_s, vid, mp4_p, cdir / f"{vid}.jpg"))
                    seen_broken.add((db_k, vid))
            for db_k, rec_ids in recovered_on_disk.items():
                if rec_ids:
                    cur_obj = sync._decode_file(sync.files[db_k], sync.var_names[db_k]) or {}
                    cur_dl = cur_obj.setdefault("downloaded", [])
                    cur_set = set(str(x) for x in cur_dl)
                    added = 0
                    for rid in rec_ids:
                        if rid not in cur_set:
                            cur_dl.append(rid)
                            cur_set.add(rid)
                            added += 1
                    if added:
                        sync._encode_file(cur_obj, sync.files[db_k], sync.var_names[db_k])
                        print(f"🔄 Đồng bộ bù {added} video đã tải xong trên ổ đĩa vào db_{db_k}.js.")
        except Exception:
            pass
    else:
        backup_dir = sync.ext_path / "backups"
        pre_files = sorted(backup_dir.glob("db_bookmarked_pre_repair_*.js"))
        if pre_files:
            try:
                pre_obj = sync._decode_file(pre_files[-1], "dbb_base64") or {}
                cur_obj = sync._decode_file(sync.files["bookmarked"], "dbb_base64") or {}
                cur_set = set(str(x) for x in (cur_obj.get("downloaded") or []))
                for vid in (pre_obj.get("downloaded") or []):
                    vid_s = str(vid)
                    if vid_s not in cur_set:
                        mp4_p = fav_vdir / f"{vid_s}.mp4"
                        if mp4_has_video_track(mp4_p):
                            # Đã tải xong ở giây cuối nhưng chưa kịp flush vào cur_obj
                            cur_obj.setdefault("downloaded", []).append(vid_s)
                            cur_set.add(vid_s)
                        elif ("bookmarked", vid_s) not in seen_broken:
                            broken_items.append(("bookmarked", "b", vid_s, mp4_p, fav_cdir / f"{vid_s}.jpg"))
                            seen_broken.add(("bookmarked", vid_s))
                sync._encode_file(cur_obj, sync.files["bookmarked"], "dbb_base64")
            except Exception as e:
                print(f"[WARN] Không đọc bản sao lưu pre_repair: {e}")

    print(f"📊 Trạng thái kho hiện tại:")
    print(f"   - Video hợp lệ (có hình 'vide')        : {valid_before} file")
    print(f"   - Số video cần dọn / tải bù hình + nhạc : {len(broken_items)} video")

    if not broken_items:
        pending_manifest.unlink(missing_ok=True)
        print("✅ Toàn bộ file MP4 trong kho đều đã có đầy đủ luồng hình!")
        return 0

    # 1. Sao lưu DB nếu chưa có bản sao lưu hôm nay
    backup_dir = sync.ext_path / "backups"
    backup_dir.mkdir(parents=True, exist_ok=True)
    if not list(backup_dir.glob("db_bookmarked_pre_repair_*.js")):
        ts_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        for db_key in ("bookmarked", "likes"):
            src_db = sync.files[db_key]
            if src_db.exists():
                shutil.copy2(src_db, backup_dir / f"db_{db_key}_pre_repair_{ts_str}.js")

    # 2. Xóa toàn bộ file MP4 chỉ có nhạc còn trên ổ đĩa
    deleted_now = 0
    broken_by_db = {"bookmarked": set(), "likes": set()}
    for db_key, _cat_short, vid_id, mp4_p, _cov_p in broken_items:
        broken_by_db[db_key].add(vid_id)
        if mp4_p.exists() and not mp4_has_video_track(mp4_p):
            mp4_p.unlink(missing_ok=True)
            deleted_now += 1
    if deleted_now:
        print(f"🗑️ Đã xóa thêm {deleted_now} file .mp4 chỉ có nhạc ({reclaimed_bytes / (1024 * 1024):.1f} MB).")

    # Lưu danh sách pending để an toàn tuyệt đối nếu ngắt giữa chừng
    pending_manifest.write_text(
        json.dumps(
            [{"db_key": k, "cat_short": c, "vid_id": v} for (k, c, v, _mp, _cp) in broken_items],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # 3. Gỡ sạch các ID chưa có video hợp lệ khỏi db_bookmarked.js / db_likes.js
    db_objs = {}
    for db_key in ("bookmarked", "likes"):
        obj = sync._decode_file(sync.files[db_key], sync.var_names[db_key])
        if isinstance(obj, dict) and isinstance(obj.get("downloaded"), list):
            ids_to_remove = broken_by_db[db_key]
            if ids_to_remove:
                before_n = len(obj["downloaded"])
                obj["downloaded"] = [x for x in obj["downloaded"] if str(x) not in ids_to_remove]
                after_n = len(obj["downloaded"])
                if before_n != after_n:
                    sync._encode_file(obj, sync.files[db_key], sync.var_names[db_key])
                    print(f"🧹 Đã gỡ {before_n - after_n} ID lỗi khỏi db_{db_key}.js ({before_n} -> {after_n}).")
            db_objs[db_key] = obj

    if args.delete_only:
        print("✅ Hoàn tất chế độ --delete-only.")
        return 0

    # 4. Kiến trúc Pipelined:
    #    - Luồng chính giải mã stream HD qua persistent HTTP Keep-Alive Session (nhịp ~1.12s chống 429)
    #    - 6 luồng Worker tải nhị phân CDN (.mp4 + .jpg) song song, kiểm định ISO BMFF 'vide', cập nhật DB
    api_sess = _make_session(pool_size=4)
    cdn_sess = _make_session(pool_size=16)
    cookies_path = resolve_cookies_file(ext_path=archive_root)
    fallback_dl = TikTokDownloader(
        output_dir=str(PROJECT_ROOT / "downloads"),
        db_path=str(PROJECT_ROOT / "downloads" / "video_index.db"),
        cookies_file=cookies_path,
        rate_limit="8M",
        max_retries=2,
    )

    db_lock = threading.Lock()
    dbv_obj = sync._decode_file(sync.files["videos"], sync.var_names["videos"]) or {}
    dl_sets = {
        k: set(str(x) for x in (v.get("downloaded") or []))
        for k, v in db_objs.items()
    }
    remaining_ids = set(v for (_k, _c, v, _mp, _cp) in broken_items)

    stats = {"done": 0, "ok": 0, "gone": []}
    start_ts = time.time()
    total = len(broken_items)

    def _flush_state():
        with db_lock:
            for k, obj in db_objs.items():
                sync._encode_file(obj, sync.files[k], sync.var_names[k])
            if dbv_obj:
                sync._encode_file(dbv_obj, sync.files["videos"], sync.var_names["videos"])
            if remaining_ids:
                pending_manifest.write_text(
                    json.dumps(
                        [{"db_key": k, "cat_short": c, "vid_id": v} for (k, c, v, _mp, _cp) in broken_items if v in remaining_ids],
                        ensure_ascii=False,
                    ),
                    encoding="utf-8",
                )
            else:
                pending_manifest.unlink(missing_ok=True)

    def _cdn_download_worker(item_tuple, resolved_streams, resolved_cover, author, url, direct_err):
        db_key, _cat_short, vid_id, mp4_p, cov_p = item_tuple
        mp4_p.parent.mkdir(parents=True, exist_ok=True)
        cov_p.parent.mkdir(parents=True, exist_ok=True)
        tmp_p = mp4_p.parent / f"_tmp_pipe_{vid_id}_{threading.get_ident()}.mp4"
        ok = False
        err_reason = direct_err or ""

        try:
            for su in (resolved_streams or []):
                try:
                    resp = cdn_sess.get(su, headers={"Referer": "https://www.tikwm.com/"}, timeout=45)
                    if resp.status_code in (200, 206) and len(resp.content) >= 8192:
                        tmp_p.write_bytes(resp.content)
                        if mp4_has_video_track(tmp_p):
                            if mp4_p.exists():
                                mp4_p.unlink(missing_ok=True)
                            tmp_p.replace(mp4_p)
                            ok = True
                            break
                        tmp_p.unlink(missing_ok=True)
                except Exception as e:
                    err_reason = str(e)
                    tmp_p.unlink(missing_ok=True)

            # Nếu stream CDN từ resolver không lấy được (và không phải bài ảnh trượt), thử yt-dlp web_default dự phòng
            if not ok and err_reason != "photo_slideshow_post":
                fb = fallback_dl.download_to_custom_path(
                    url=url,
                    video_target=mp4_p,
                    cover_target=cov_p,
                    cookies_file_override=cookies_path,
                    prefer_shop_hd=False,
                )
                if fb.success and mp4_has_video_track(mp4_p):
                    ok = True
                else:
                    mp4_p.unlink(missing_ok=True)
                    err_reason = fb.error or err_reason

            if ok and resolved_cover and not cov_p.exists():
                try:
                    cr = cdn_sess.get(resolved_cover, timeout=15)
                    if cr.status_code == 200 and len(cr.content) > 256:
                        cov_p.write_bytes(cr.content)
                except Exception:
                    pass
        finally:
            tmp_p.unlink(missing_ok=True)

        with db_lock:
            stats["done"] += 1
            done_n = stats["done"]
            if ok and mp4_has_video_track(mp4_p):
                stats["ok"] += 1
                remaining_ids.discard(vid_id)
                sz_b = mp4_p.stat().st_size
                if db_key in db_objs and vid_id not in dl_sets[db_key]:
                    db_objs[db_key]["downloaded"].append(vid_id)
                    dl_sets[db_key].add(vid_id)
                if isinstance(dbv_obj, dict):
                    ent = dbv_obj.get(vid_id) or {}
                    ent["size"] = f"{sz_b / (1024 * 1024):.1f}MB"
                    dbv_obj[vid_id] = ent
            else:
                remaining_ids.discard(vid_id)
                stats["gone"].append((vid_id, author, err_reason))

            should_log = (done_n % 25 == 0 or done_n == total)
            ok_snap = stats["ok"]
            gone_snap = len(stats["gone"])

        if should_log:
            _flush_state()
            elapsed = max(1.0, time.time() - start_ts)
            rate = done_n / elapsed
            eta_min = ((total - done_n) / rate) / 60.0 if rate > 0 else 0.0
            print(
                f"  [{done_n}/{total}] ✅ Đủ hình+nhạc: {ok_snap} | ⚠️ Đã gỡ/Ảnh trượt: {gone_snap} "
                f"| Tốc độ: {rate:.2f} vid/s | ETA: {eta_min:.1f} phút",
                flush=True,
            )

    print(f"\n🚀 Bắt đầu tải bù {total} video (Pipelined Keep-Alive + 6 luồng CDN song song)...")
    last_api_ts = 0.0
    futures = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            for item_tuple in broken_items:
                _db_key, _cat_short, vid_id, _mp4_p, _cov_p = item_tuple
                author = author_hints.get(vid_id, "")
                url = f"https://www.tiktok.com/@{author}/video/{vid_id}" if author else f"https://www.tiktok.com/@_/video/{vid_id}"

                streams = []
                cover_u = ""
                direct_err = ""

                for attempt in range(3):
                    wait_s = 1.12 - (time.time() - last_api_ts)
                    if wait_s > 0:
                        time.sleep(wait_s)
                    last_api_ts = time.time()
                    try:
                        r = api_sess.get("https://www.tikwm.com/api/", params={"url": url, "hd": "1"}, timeout=14)
                        if r.status_code == 429:
                            time.sleep(1.8 + attempt)
                            continue
                        j = r.json()
                        if j.get("code") == -1 and attempt < 2:
                            time.sleep(1.5 + attempt)
                            continue
                        d = j.get("data") or {}
                        if j.get("code") != 0 or not d:
                            direct_err = str(j.get("msg") or "no_data")
                            break
                        if d.get("images"):
                            direct_err = "photo_slideshow_post"
                            break
                        for key in ("hdplay", "play", "wmplay"):
                            val = d.get(key)
                            if val and isinstance(val, str):
                                if val.startswith("/"):
                                    val = "https://www.tikwm.com" + val
                                if val not in streams:
                                    streams.append(val)
                        cov_val = d.get("origin_cover") or d.get("cover") or ""
                        if isinstance(cov_val, str):
                            cover_u = ("https://www.tikwm.com" + cov_val) if cov_val.startswith("/") else cov_val
                        break
                    except Exception as e:
                        direct_err = str(e)
                        time.sleep(1.2)

                # Giới hạn hàng đợi in-flight tối đa 18 tác vụ để không tốn RAM
                if len(futures) >= 18:
                    done_f, not_done_f = concurrent.futures.wait(futures, return_when=concurrent.futures.FIRST_COMPLETED)
                    futures = list(not_done_f)

                futures.append(pool.submit(_cdn_download_worker, item_tuple, streams, cover_u, author, url, direct_err))

            concurrent.futures.wait(futures)
    finally:
        _flush_state()

    # Dọn cả failed_videos.json nếu ID đã hoàn tất
    if sync.failed_json_path.exists():
        try:
            f_list = json.loads(sync.failed_json_path.read_text(encoding="utf-8"))
            if isinstance(f_list, list):
                all_done = set()
                for s_set in dl_sets.values():
                    all_done |= s_set
                cleaned = [x for x in f_list if str(x.get("id") or "") not in all_done]
                if len(cleaned) != len(f_list):
                    sync.failed_json_path.write_text(json.dumps(cleaned, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass

    print("\n==========================================")
    print("🎉 HOÀN TẤT PHỤC HỒI VIDEO ĐẦY ĐỦ HÌNH + NHẠC:")
    print(f"   - Đã tải bù đủ hình + nhạc  : {stats['ok']}/{total}")
    print(f"   - Bài ảnh trượt / đã bị xóa : {len(stats['gone'])}")
    if stats["gone"][:5]:
        print("   - Mẫu bài không còn video   :", stats["gone"][:5])

    sample_repaired = [mp4_p for (_k, _c, _v, mp4_p, _cp) in broken_items if mp4_p.exists()][:3]
    for sp in sample_repaired:
        fp = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "stream=index,codec_type,codec_name,width,height", "-of", "compact", str(sp)],
            capture_output=True,
            text=True,
        )
        print(f"   [ffprobe {sp.name} ({sp.stat().st_size:,} B)]: {fp.stdout.strip().replace(chr(10), ' + ')}")
    print("==========================================")
    return 0


if __name__ == "__main__":
    sys.exit(main())
