"""Merge validated AI review outputs into the Japanese editorial staging file.

This only updates the staging JSON. Applying it to the course, audio, or web
exports remains a separate explicit operation in apply_japanese_days.py.
"""
import argparse
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from japanese_curriculum import DATA, SLUG, course_db, graded_entries, load, dump, hira
from check_japanese_alignment import matcher
from review_japanese_curriculum import CHECK, cached_translations, draft_input

STAGING = Path(__file__).with_name("japanese_scenes.json")
DEFAULT_REVIEWS = Path(__file__).resolve().parents[2] / "data" / "logs" / "japanese_curriculum_reviews"
PATTERNS = Path(__file__).with_name("japanese_grammar.tsv")
JAPANESE = re.compile(r"[ぁ-ヿ一-龯]")


def patterns_for(lines):
    found = []
    used = set()
    for row in PATTERNS.read_text(encoding="utf-8").splitlines():
        if not row.strip():
            continue
        fields = row.split("\t")
        if len(fields) != 4:
            continue
        form, meaning, note, expression = fields
        if form in used:
            continue
        regex = re.compile(expression)
        for turn, line in enumerate(lines, 1):
            if form in line and regex.search(line):
                found.append(dict(form=form, meaning=meaning, note=note, turn=turn))
                used.add(form)
                break
        if len(found) == 4:
            break
    return found


@lru_cache(maxsize=2)
def editorial_context(source_path):
    """Load the large lexicon, course, and translation cache once per run."""
    sources = Path(source_path)
    candidates = load(sources / "selected-unmatched-v2.json")
    lex = graded_entries(sources)
    translations = load(sources / "translation-index.json")
    translation_cache = cached_translations(sources)
    course_days = {d["day"]: d for d in
                   course_db._read_course(course_db.course_path(SLUG))["days"]}
    return candidates, lex, translations, translation_cache, course_days, matcher()


def reviewed_scene(day, review_row, candidates, lex, find):
    source = candidates.get(str(day))
    if not source or review_row.get("scene_id") != source.get("id"):
        raise ValueError("Không khớp scene_id với nguồn hiện tại")
    result = review_row.get("review") or {}
    pairs = result.get("turns")
    if (not isinstance(pairs, list) or len(pairs) != 6 or
            any(not isinstance(p, list) or len(p) != 2 or
                not all(isinstance(s, str) and s.strip() for s in p) for p in pairs)):
        raise ValueError("Cần đủ sáu lượt thoại Nhật–Việt")
    if len({row[0] for row in pairs}) != 6:
        raise ValueError("Có lượt thoại Nhật bị trùng")
    lines = [row[0] for row in pairs]
    for _ja, vi in pairs:
        if JAPANESE.search(vi):
            raise ValueError("Bản dịch còn ký tự tiếng Nhật")

    source_words = {(w["word"], hira(w["reading"])): w for w in source.get("words", [])}
    words = []
    seen = set()
    for spoken in review_row.get("verified_spoken_forms", []):
        word = spoken.get("word", "")
        reading = hira(spoken.get("reading", ""))
        key = (word, reading)
        entry = source_words.get(key)
        dictionary_entry = lex.get(key)
        meaning = spoken.get("meaning", "").strip()
        if key in seen or not entry or not dictionary_entry:
            continue
        if (entry.get("romaji", "").casefold() != dictionary_entry.get("romaji", "").casefold() or
                not meaning or JAPANESE.search(meaning)):
            continue
        hit = find(word, lines, standalone=True, reading=reading)
        if not hit or hit["turn"] != spoken.get("turn") or hit["surface"] != spoken.get("surface"):
            continue
        words.append(dict(word=word, reading=dictionary_entry["reading"],
                          romaji=dictionary_entry["romaji"], pos=entry["pos"],
                          meaning=meaning, turn=hit["turn"], surface=hit["surface"]))
        seen.add(key)
    if len(words) < 8:
        raise ValueError(f"Chỉ xác minh được {len(words)}/8 từ đúng cấp có cách đọc và dạng nói khớp")

    patterns = patterns_for(lines)
    if len(patterns) < 4:
        raise ValueError(f"Chỉ khớp {len(patterns)}/4 mẫu ngữ pháp trong câu thoại")
    title = (result.get("title") or "").strip()
    if not title or JAPANESE.search(title):
        raise ValueError("Thiếu tiêu đề tiếng Việt hợp lệ")
    return dict(title=title, turns=pairs, words=words, patterns=patterns)


def materialize(review_dir, sources=DATA, staging_path=STAGING, days=None, write=False):
    candidates, lex, translations, translation_cache, course_days, find = editorial_context(str(sources.resolve()))
    staging = load(staging_path)
    files = ([review_dir / f"{int(day):04}.json" for day in days]
             if days else sorted(review_dir.glob("*.json")))
    additions = {}
    errors = []
    skipped = 0
    for path in files:
        if not path.is_file():
            errors.append(f"{path.stem}: thiếu tệp review")
            continue
        try:
            day = int(path.stem)
            row = load(path)
            if row.get("status") != "adapt":
                skipped += 1
                continue
            if str(day) in staging:
                skipped += 1
                continue
            source = candidates.get(str(day))
            course_day = course_days.get(day)
            if not source or not course_day:
                raise ValueError("Ngày không còn trong nguồn hoặc khóa học")
            original = [t["line_target"] for scene in course_day.get("dialogue", [])
                        for t in scene.get("turns", [])]
            vi = []
            name = translations.get(str(day))
            if name:
                draft = load(sources / "translations" / name)
                if draft.get("source") == source["lines"]:
                    vi = draft.get("vi", [])
            if not vi:
                vi = translation_cache.get(tuple(source["lines"]), [])
            payload = draft_input(course_day, source, original, lex, vi, find)
            expected_signature = hashlib.sha256(
                (CHECK + json.dumps(payload, ensure_ascii=False)).encode()).hexdigest()
            if row.get("signature") != expected_signature:
                raise ValueError("Review cũ không còn khớp chữ ký nội dung hiện tại")
            additions[str(day)] = reviewed_scene(day, row, candidates, lex, find)
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
            errors.append(f"{path.stem}: {error}")
    if write and additions:
        staging.update(additions)
        dump(staging_path, staging)
    return len(additions), skipped, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reviews", type=Path, default=DEFAULT_REVIEWS)
    parser.add_argument("--sources", type=Path, default=DATA)
    parser.add_argument("--staging", type=Path, default=STAGING)
    parser.add_argument("--days", type=int, nargs="*")
    parser.add_argument("--write", action="store_true", help="Ghi các bài đạt vào staging JSON.")
    args = parser.parse_args()
    added, skipped, errors = materialize(args.reviews, args.sources, args.staging,
                                         args.days, args.write)
    action = "Đã thêm" if args.write else "Sẽ thêm"
    print(f"{action} {added} bài adapt đạt; bỏ qua {skipped} bài preserve/đã có.", flush=True)
    for error in errors:
        print(f"HOLD {error}", flush=True)
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
