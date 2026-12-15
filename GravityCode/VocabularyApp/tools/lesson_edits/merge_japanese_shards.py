"""Validate independent Japanese editorial batches, then merge once in the coordinator."""
import argparse
import json
from pathlib import Path
import re
import tempfile

from apply_japanese_days import japanese_scene
from check_japanese_alignment import matcher
from japanese_curriculum import DATA, SLUG, course_db, graded_entries, hira, load

STAGING = Path(__file__).with_name("japanese_scenes.json")
JAPANESE = re.compile(r"[ぁ-ヿ一-龯]")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def validate(scene, course_day, level, lex, find):
    original = [turn["line_target"] for dialogue in course_day["dialogue"] for turn in dialogue["turns"]]
    if course_db.alphabet_only(course_day) or any(
        find(word["word"], original, reading=word.get("reading")) for word in course_day["vocab"]
    ):
        raise ValueError("Giữ nguyên bài chữ cái hoặc hội thoại đang dùng từ của ngày")
    turns = scene["turns"]
    if len(turns) != 6 or any(not JAPANESE.search(ja) or not vi.strip() or JAPANESE.search(vi) for ja, vi in turns):
        raise ValueError("Cần sáu cặp câu Nhật–Việt")
    if len({w["word"] for w in scene["words"]}) != len(scene["words"]) or len(scene["words"]) < 8:
        raise ValueError("Cần ít nhất tám từ khác nhau")
    for word in scene["words"]:
        key = (word["word"], hira(word["reading"]))
        entry = lex.get(key)
        if (not entry or int(entry["level"][1:]) < int(level)
                or entry["romaji"].casefold() != word["romaji"].casefold()):
            raise ValueError(f"Sai mục từ, cách đọc, romaji hoặc cấp độ: {key}")
        if not word["meaning"].strip() or JAPANESE.search(word["meaning"]):
            raise ValueError(f"Thiếu nghĩa tiếng Việt: {key}")
        turn = word["turn"]
        if not 1 <= turn <= len(turns):
            raise ValueError(f"Sai lượt thoại: {key}")
        hit = find(key[0], [turns[turn - 1][0]], reading=key[1], standalone=True)
        if not hit or hit["surface"] != word["surface"]:
            raise ValueError(f"Sai dạng nói trong lượt {turn}: {key}")
    if len({p["form"] for p in scene["patterns"]}) < 4:
        raise ValueError("Cần bốn mẫu câu")
    lesson = japanese_scene(course_day, scene, lambda *args: "preview")
    if any(len(set(q["options"])) != len(q["options"]) for group in lesson["quiz"].values() for q in group):
        raise ValueError("Đáp án trùng nhau")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shards", nargs="+", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    original = STAGING.read_bytes()
    staged = json.loads(original, object_pairs_hook=unique_keys)
    candidates = load(DATA / "selected-unmatched-v2.json")
    alignment = load(DATA / "existing-alignment.json")
    course = {str(d["day"]): d for d in course_db._read_course(course_db.course_path(SLUG))["days"]}
    lex, find = graded_entries(DATA), matcher()
    seen = set()
    added = []
    for path in args.shards:
        shard = json.loads(path.read_bytes(), object_pairs_hook=unique_keys)
        for day, scene in shard.items():
            if day in seen:
                raise ValueError(f"{day} được giao cho nhiều luồng")
            seen.add(day)
            if day in staged and scene == staged[day]:
                continue
            if day in staged or alignment.get(day, {}).get("status") != "unmatched":
                raise ValueError(f"{day}: xung đột với bài đã lưu hoặc cần giữ")
            try:
                validate(scene, course[day], candidates[day]["level"], lex, find)
            except (ValueError, KeyError, TypeError) as error:
                raise ValueError(f"{path.name}, ngày {day}: {error}") from error
            staged[day] = scene
            added.append(day)
    if args.write and added:
        with tempfile.NamedTemporaryFile(dir=STAGING.parent, delete=False) as f:
            temp = Path(f.name)
        try:
            temp.write_text(json.dumps(staged, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            if STAGING.read_bytes() != original:
                raise RuntimeError("Staging đã thay đổi trong lúc rà. Cần đọc lại trước khi ghép.")
            temp.replace(STAGING)
        finally:
            temp.unlink(missing_ok=True)
    print(f"{'Đã ghép' if args.write else 'Đủ điều kiện ghép'} {len(added)} ngày: {', '.join(added)}")
    print(f"Đã có sẵn {len(seen) - len(added)} ngày giống hệt.")


if __name__ == "__main__":
    main()
