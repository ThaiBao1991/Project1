"""Audit learning content without treating a media reference as a delivered asset."""
import argparse
from collections import Counter
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
import zipfile

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from ai.course_db import _read_course, alphabet_only
from ai.media_resolver import is_course_recording, resolve_media_path


def turns(day):
    return [turn for dialogue in day.get("dialogue") or [] for turn in dialogue.get("turns") or []]


def script_key(items):
    normalized = [" ".join(t.get("line_target", "").casefold().split()) for t in items]
    return hashlib.sha256(json.dumps(normalized, ensure_ascii=False).encode()).hexdigest()


def check_day(day, source, images, scripts, archive=None):
    counts = Counter()
    mapped = day.get("media_map") or {}
    for word in day.get("vocab") or []:
        ref = word.get("image_ref")
        rel = mapped.get(ref)
        image = images.get((ref, rel)) if rel else None
        status = "missing" if not rel else (image or "unknown_source")
        counts["image_" + status] += 1
    target, original = turns(day), turns(source)
    if not target:
        counts["no_dialogue"] = 1
    else:
        signature = script_key(target)
        if signature in scripts:
            counts["repeated_script"] = 1
        scripts.add(signature)
    if script_key(original) != script_key(target):
        counts["source_web_differ"] = 1
    counts["source_target_turns"] = sum(bool(t.get("audio_ref")) for t in original)
    counts["web_target_turns"] = sum(bool(mapped.get(t.get("audio_ref"))) or
                                    bool(is_course_recording(t.get("audio_ref")) and resolve_media_path(t["audio_ref"]))
                                    for t in target)
    counts["web_missing_target_turns"] = len(target) - counts["web_target_turns"]
    if archive is not None:
        names = set(archive.namelist())
        for t in target:
            for key in ("audio_ref", "vi_audio_ref"):
                if is_course_recording(t.get(key)):
                    if not resolve_media_path(t[key]):
                        counts["missing_course_recording"] += 1
                    continue
                rel = mapped.get(t.get(key), "")
                name = "/".join(rel.split("/")[2:])
                if name not in names or not archive.read(name):
                    counts["missing_archived_clip"] += 1
    return counts


def pilot_status(root):
    lessons = json.loads((root / "pilot.json").read_bytes())
    clips = json.loads((root / "audio.json").read_bytes())
    from mutagen.mp3 import MP3
    from mutagen import MutagenError
    from PIL import Image
    for slug, days in lessons.items():
        for number, lesson in days.items():
            errors = []
            fingerprint = hashlib.sha256(json.dumps(lesson, ensure_ascii=False, sort_keys=True).encode())
            picture = root / "media" / (lesson["id"] + ".webp")
            try:
                with Image.open(picture) as im:
                    if im.format != "WEBP" or min(im.size) < 300:
                        errors.append("scene_format")
                    im.verify()
                fingerprint.update(picture.read_bytes())
            except (OSError, ValueError):
                errors.append("scene_image")
            roles = lesson.get("roles", [])
            dialogue = lesson.get("turns", [])
            recorded = clips.get(lesson["id"], [])
            if len(set(roles)) != 2 or set(roles) != {turn.get("speaker") for turn in dialogue}:
                errors.append("dialogue_roles")
            if len(dialogue) < 6 or len(recorded) != len(dialogue):
                errors.append("dialogue_length")
            focus = lesson.get("focus", [])
            if len(focus) < 4 or any(not all(item.get(k) for k in ("word", "reading", "meaning")) for item in focus):
                errors.append("focus")
            for i, turn in enumerate(dialogue):
                for field in ("line_target", "line_vi"):
                    clip = recorded[i].get(field, {}) if i < len(recorded) else {}
                    try:
                        path = root / clip["file"]
                        if clip["text"] != turn[field] or clip["speaker"] != turn["speaker"] or MP3(path).info.length <= 0:
                            raise ValueError("stale clip")
                        fingerprint.update(path.read_bytes())
                        fingerprint.update(clip["voice"].encode())
                    except (KeyError, OSError, ValueError, MutagenError) as exc:
                        errors.append(f"turn {i+1} {field}: {type(exc).__name__}")
            quiz = lesson.get("quiz", [])
            valid_items = all(isinstance(q, dict) and q.get("item_id") and q.get("question")
                              and isinstance(q.get("options"), list) and len(q["options"]) >= 2
                              and isinstance(q.get("answer_index"), int) and 0 <= q["answer_index"] < len(q["options"])
                              and ("listen_turn" not in q or isinstance(q["listen_turn"], int)
                                   and 0 <= q["listen_turn"] < len(lesson["turns"])) for q in quiz)
            if (len(quiz) != 5 or not valid_items or len({q["item_id"] for q in quiz}) != 5
                    or not any("listen_turn" in q for q in quiz)):
                errors.append("quiz")
            stamp_path = root / "reviews" / (lesson["id"] + ".json")
            stamp = json.loads(stamp_path.read_bytes()) if stamp_path.exists() else {}
            digest = fingerprint.hexdigest()
            yield {"slug": slug, "day": int(number), "id":lesson["id"], "errors": errors, "fingerprint": digest,
                   "reviewed": bool(stamp.get("reviewer") and stamp.get("fingerprint") == digest and not errors)}


def target_errors(day, lesson, targets, english):
    """Check the editor's word/turn pairs in the actual curriculum and spoken script."""
    if alphabet_only(day):
        return [] if not targets else ["bài chỉ học chữ có mục tiêu hội thoại"]
    if not targets:
        return ["thiếu liên kết giữa từ mới và lượt nói"]
    def norm(text):
        return unicodedata.normalize("NFKC", text).casefold().replace("’", "'")
    words = {norm(v["word"]) for v in day.get("vocab") or []}
    errors = []
    for item in targets:
        word, number = item["word"], item["turn"]
        if norm(word) not in words:
            errors.append(f"từ ngoài bài: {word}")
        if not 1 <= number <= len(lesson["turns"]):
            errors.append(f"thiếu lượt {number}")
            continue
        pattern = re.escape(norm(item.get("surface", word)))
        if english:
            pattern = r"(?<!\w)" + pattern + r"(?!\w)"
        text = norm(lesson["turns"][number - 1]["line_target"])
        if not re.search(pattern, text):
            errors.append(f"lượt {number} thiếu {word}")
    return errors


def audit_alignment(languages):
    lessons = json.loads((BASE/"web/lessons/pilot.json").read_bytes())
    targets = json.loads((BASE/"tools/lesson_edits/dialogue_targets.json").read_bytes())
    checked = failures = 0
    for slug, days in lessons.items():
        if languages and slug not in languages:
            continue
        course = _read_course(str(BASE/"data/ai_courses"/slug/"course.json"))
        desktop = {int(d["day"]):d for d in course["days"]}
        for number, guide in days.items():
            day = desktop[int(number)]
            web = json.loads((BASE/"web/data"/slug/"day"/f"{int(number):04d}.json").read_bytes())
            pairs = targets.get(guide["id"], [])
            errors = target_errors(day, guide, pairs, slug == "tiếng_anh")
            errors += target_errors(web, guide, pairs, slug == "tiếng_anh")
            if [(v["word"],v["meaning_vi"]) for v in day["vocab"]] != [(v["word"],v["meaning_vi"]) for v in web["vocab"]]:
                errors.append("danh sách từ hoặc nghĩa khác nhau giữa Windows và web")
            failures += bool(errors)
            checked += 1
            print(guide["id"], " / ".join(sorted(set(errors))) if errors else f"OK · {len(pairs)} liên kết")
    print(f"{checked - failures}/{checked} bài đạt")
    return int(not checked or failures > 0)


def course_scene_status(languages=()):
    """Cross-check the edited course, public-format export, card list and voice/text hashes."""
    from tools.build_pilot_audio import VOICES
    from mutagen import MutagenError
    from mutagen.mp3 import MP3
    for slug, filename in (("tiếng_nhật","japanese_scenes"), ("tiếng_anh","english_scenes")):
        if languages and slug not in languages:
            continue
        scenes = json.loads((BASE/"tools/lesson_edits"/(filename+".json")).read_bytes())
        local = {d["day"]:d for d in _read_course(str(BASE/"data/ai_courses"/slug/"course.json"))["days"]}
        folder = BASE/"web/data"/slug
        index = {row["day"]:row for row in json.loads((folder/"index.json").read_bytes())["days"]}
        cards = json.loads(folder.with_suffix(".json").read_bytes())["vocabularies"]
        voices = VOICES[slug]
        for n, scene in scenes.items():
            day = local[int(n)]
            web = json.loads((folder/"day"/f"{int(n):04d}.json").read_bytes())
            actual = day["dialogue"][0]
            pairs = scene.get("targets") or scene["words"]
            errors = target_errors(day, actual, pairs, slug == "tiếng_anh")
            if (day != {k:v for k,v in web.items() if k!="media_map"} or not day.get("editorial_scene")
                    or actual["title"] != scene["title"] or index[int(n)]["title"] != day["title"]):
                errors.append("lệch nguồn, web hoặc chỉ mục")
            if [(v["word"],v["meaning_vi"]) for v in day["vocab"]] != [
                    (v["word"],v["meaning"]) for v in cards if v["date_tag"]=="Day "+n]:
                errors.append("thẻ từ khác giáo trình")
            if [(t["line_target"],t["line_vi"]) for t in actual["turns"]] != [tuple(t) for t in scene["turns"]]:
                errors.append("lời thoại khác bản biên tập")
            recordings = []
            for v in day["vocab"]:
                spoken = v.get("reading") if slug == "tiếng_nhật" else v["word"]
                recordings.extend([(v["audio_ref"], spoken, voices[0]), (v["meaning_audio_ref"],v["meaning_vi"],"vi_VN-vais1000-medium")])
            for i,t in enumerate(actual["turns"]):
                recordings.extend([(t["audio_ref"], t["line_target"], voices[i % 2]), (t["vi_audio_ref"],t["line_vi"],"vi_VN-vais1000-medium")])
            for ref, utterance, voice in recordings:
                digest = hashlib.sha256((voice+"\n"+utterance).encode()).hexdigest()[:16]
                try:
                    if ref != f"course-audio/{digest}.mp3" or MP3(BASE/"web"/ref).info.length <= 0:
                        errors.append(f"sai bản thu {ref}")
                except (OSError, MutagenError, ValueError):
                    errors.append(f"tệp âm thanh lỗi {ref}")
            yield {"slug":slug,"day":int(n),"title":scene["title"],"words":len(day["vocab"]),
                   "targets":len(pairs),"turns":len(actual["turns"]),"errors":errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", action="append")
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--alignment", action="store_true", help="Đối chiếu từ mới với lượt nói trên Windows và web")
    parser.add_argument("--course-scenes", action="store_true", help="Kiểm tra các ngày biên tập trong giáo trình Nhật và Anh")
    parser.add_argument("--require-reviewed", action="store_true")
    parser.add_argument("--details", action="store_true", help="JSON theo từng ngày")
    parser.add_argument("--zip-root", type=Path, help="Thư mục chứa <slug>/media/mNN.zip")
    args = parser.parse_args()
    if args.course_scenes:
        rows = list(course_scene_status(args.lang))
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
        good = sum(not row["errors"] for row in rows)
        print(f"{good}/{len(rows)} ngày đạt")
        return int(not rows or good != len(rows))
    if args.alignment:
        return audit_alignment(args.lang)
    if args.pilot or args.require_reviewed:
        results = [r for r in pilot_status(BASE / "web/lessons") if not args.lang or r["slug"] in args.lang]
        for result in results:
            print(json.dumps(result, ensure_ascii=False))
        return int(not results or any(r["errors"] or args.require_reviewed and not r["reviewed"] for r in results))
    root = BASE / "web/data"
    manifest = json.loads((BASE / "data/media/index.json").read_bytes())["items"]
    images = {(ref, v.get("rel_path")): v.get("source") for ref, v in manifest.items() if v.get("type") == "image"}
    del manifest
    for slug in args.lang or json.loads((root / "index.json").read_bytes())["languages"]:
        source = _read_course(str(BASE / "data/ai_courses" / slug / "course.json"))
        original = {int(d["day"]): d for d in source["days"]}
        counts, seen = Counter(), set()
        with ExitStack() as stack:
            archives = {}
            for f in sorted((root / slug / "day").glob("*.json")):
                n = int(f.stem)
                d = json.loads(f.read_bytes())
                archive = None
                if args.zip_root:
                    month = n // 30 + 1
                    if month not in archives:
                        archives[month] = stack.enter_context(zipfile.ZipFile(args.zip_root / slug / "media" / f"m{month:02d}.zip"))
                    archive = archives[month]
                result = check_day(d, original.get(n, {}), images, seen, archive)
                counts.update(result)
                counts["days"] += 1
                if args.details:
                    print(json.dumps({"slug":slug, "day":n, **result}, ensure_ascii=False))
        print(json.dumps({"slug": slug, **counts}, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
