"""Apply edited Japanese or English lessons after building their content-addressed clips.

Run from VocabularyApp with --write to update the course, day export and card list.
Pass --vi-model to build missing clips with the same local voices as the guided lessons.
"""
import argparse
from datetime import datetime
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from uuid import uuid4

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE))
from ai import course_db
from ai.media_resolver import course_media_refs, is_course_recording
from tools.build_pilot_audio import publish_file, synthesize, VOICES
from tools.publish_online import _export_vocab

SLUG = "tiếng_nhật"
DATA = Path(__file__).with_name("japanese_days.json")
WEB = BASE / "web"
WORD_VOICE, REPLY_VOICE = VOICES[SLUG]
VI_VOICE = "vi_VN-vais1000-medium"


def question(prompt, choices, answer, explanation):
    return dict(question=prompt, options=choices, answer_index=answer, explanation=explanation)


def match_quiz(rows, key, meaning, prompt):
    result = []
    for i, row in enumerate(rows):
        choices = [rows[(i + offset) % len(rows)][meaning] for offset in range(1, min(4, len(rows)))]
        position = i % (len(choices) + 1)
        choices.insert(position, row[meaning])
        result.append(question(prompt.format(row[key]), choices, position, row[key] + " — " + row[meaning]))
    return result


def edited_day(old, edit, audio):
    vocab = []
    for word, reading, romanization, pos, meaning, example, translation in edit["words"]:
        vocab.append(dict(word=word, reading=reading, pronunciation=romanization, part_of_speech=pos,
                          meaning_vi=meaning, example_sentence=example, example_meaning_vi=translation,
                          example_target=example, example_vi=translation,
                          audio_ref=audio(reading, WORD_VOICE), meaning_audio_ref=audio(meaning, VI_VOICE)))
    patterns = [dict(pattern=p, meaning_vi=m, structure_note=note, example_sentence=s,
                     example_meaning_vi=vi) for p, m, note, s, vi in edit["patterns"]]
    common = [dict(sentence=s, meaning_vi=m, situation=use) for s, m, use in edit["common"]]
    grammar = [dict(title=title, explanation=note, examples=[dict(sentence=s, meaning_vi=m)])
               for title, note, s, m in edit["grammar"]]
    turns = [dict(speaker="A" if i % 2 == 0 else "B", line_target=line, line_vi=vi,
                  audio_ref=audio(line, WORD_VOICE if i % 2 == 0 else REPLY_VOICE),
                  vi_audio_ref=audio(vi, VI_VOICE)) for i, (line, vi) in enumerate(edit["turns"])]
    quiz = dict(vocab=match_quiz(vocab, "word", "meaning_vi", "Trong bài, 「{}」 có nghĩa gì?"),
                pattern=match_quiz(patterns, "pattern", "meaning_vi", "Mẫu 「{}」 dùng để diễn đạt ý nào?"),
                common=match_quiz(common, "sentence", "meaning_vi", "Người nói muốn nói gì với câu 「{}」?"),
                grammar=[question(*q) for q in edit["grammar_quiz"]], mixed=[])
    lesson = dict(old, vocab=vocab, sentence_patterns=patterns, common_sentences=common, grammar=grammar,
                quiz=quiz, dialogue=[dict(title=edit["scene"], level_tag="A1", turns=turns)],
                media=dict(vocab_audio={v["word"]:v["audio_ref"] for v in vocab}, dialogue_audio={}))
    if old.get("words"):
        lesson["words"] = [v["word"] for v in vocab]
    return lesson


def japanese_scene(old, scene, audio):
    turns = scene["turns"]
    words = []
    if len(turns) != 6 or len(set(row[0] for row in turns)) != 6:
        raise ValueError(f"Ngày {old['day']}: cần sáu lượt thoại phân biệt.")
    for entry in scene["words"]:
        if not 1 <= entry["turn"] <= len(turns):
            raise ValueError(f"Ngày {old['day']}: sai số lượt của {entry['word']}.")
        line, vi = turns[entry["turn"] - 1]
        if entry.get("surface", entry["word"]) not in line:
            raise ValueError(f"Ngày {old['day']}: thiếu {entry['word']} trong {line}")
        words.append([entry["word"], entry["reading"], entry["romaji"], entry["pos"], entry["meaning"], line, vi])
    ps = scene["patterns"]
    patterns = []
    quizzes = []
    for i, item in enumerate(ps):
        if not 1 <= item["turn"] <= len(turns):
            raise ValueError(f"Ngày {old['day']}: sai số lượt của mẫu câu.")
        line, vi = turns[item["turn"] - 1]
        if item["form"] not in line:
            raise ValueError(f"Ngày {old['day']}: mẫu câu lệch lời thoại.")
        patterns.append([item["form"], item["meaning"], item["note"], line, vi])
        choices = [p["meaning"] for p in ps]
        start = (2 * i + 1) % len(choices)
        choices = choices[start:] + choices[:start]
        quizzes.append([f"Trong câu 「{line}」, 「{item['form']}」 diễn tả ý nào?", choices,
                        choices.index(item["meaning"]), item["note"]])
    edit = dict(scene=scene["title"], words=words, turns=turns, patterns=patterns,
                common=[[line, vi, scene["title"]] for line, vi in turns],
                grammar=[[p, note, line, vi] for p, _, note, line, vi in patterns], grammar_quiz=quizzes)
    result = edited_day(old, edit, audio)
    result.update(topic=scene["title"], title=f"Ngày {old['day']} — {scene['title']}", editorial_scene=True)
    result.pop("dialogue_backup", None)
    result["dialogue"][0]["level_tag"] = old.get("level") or ""
    for i, turn in enumerate(result["dialogue"][0]["turns"], 1):
        turn["focus_words"] = [w["word"] for w in scene["words"] if w["turn"] == i]
    return result


def english_scene(old, scene, audio):
    first, second = VOICES["tiếng_anh"]
    vocab = [dict(word) for word in old["vocab"]]
    entries = {v["word"]: v for v in vocab}
    for word, (meaning, explanation) in scene.get("corrections", {}).items():
        entries[word].update(meaning_vi=meaning, explanation=explanation)
    if len(scene["turns"]) != 6 or len({line for line, _ in scene["turns"]}) != 6:
        raise ValueError(f"Ngày {old['day']}: cần sáu lượt thoại phân biệt.")
    for word in vocab:
        word["audio_ref"] = audio(word["word"], first)
        word["meaning_audio_ref"] = audio(word["meaning_vi"], VI_VOICE)
    turns = []
    for i, (line, vi) in enumerate(scene["turns"]):
        turns.append(dict(speaker="B" if i % 2 else "A", line_target=line, line_vi=vi,
                          audio_ref=audio(line, second if i % 2 else first), vi_audio_ref=audio(vi, VI_VOICE),
                          focus_words=[]))
    for item in scene["targets"]:
        word = item["word"]
        target = item.get("surface", word)
        if not 1 <= item["turn"] <= len(turns):
            raise ValueError(f"Ngày {old['day']}: sai số lượt của {word}.")
        turn = turns[item["turn"] - 1]
        if word not in entries or not re.search(r"(?<!\w)" + re.escape(target) + r"(?!\w)", turn["line_target"], re.I):
            raise ValueError(f"Ngày {old['day']}: không khớp từ đích {word!r}.")
        turn["focus_words"].append(word)
    dialogue = dict(title=scene["title"], turns=turns)
    media = dict(old.get("media") or {}, dialogue_audio={}, vocab_audio={w["word"]:w["audio_ref"] for w in vocab})
    result = dict(old, editorial_scene=True, dialogue=[dialogue], vocab=vocab, media=media)
    for change in scene.get("quiz_edits", []):
        group = change["group"]
        rows = list(result["quiz"][group])
        matches = [i for i, q in enumerate(rows) if q["question"] in (change["original"], change["question"])]
        if len(matches) != 1:
            raise ValueError(f"Ngày {old['day']}: không xác định được câu hỏi cần biên tập.")
        i = matches[0]
        rows[i] = dict(rows[i], question=change["question"], explanation=change["explanation"])
        result["quiz"] = dict(result["quiz"], **{group: rows})
    result.pop("dialogue_backup", None)
    return result


def backup(path, archive):
    if archive.exists():
        return
    archive.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=archive.parent, delete=False) as f:
        tmp = Path(f.name)
    try:
        with gzip.open(tmp, "wb") as stream:
            stream.write(path.read_bytes())
        tmp.replace(archive)
    finally:
        tmp.unlink(missing_ok=True)


def save_export(path, obj):
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if path.is_file() and path.read_bytes() == data:
        return
    staged = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        staged.write_bytes(data)
        os.replace(staged, path)
    finally:
        staged.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--vi-model", type=Path)
    parser.add_argument("--batch", choices=["first-days", "japanese-scenes", "english-scenes"], default="first-days")
    args = parser.parse_args()
    slug = SLUG
    builder = edited_day
    data = DATA
    if args.batch == "japanese-scenes":
        data = DATA.with_name("japanese_scenes.json")
        builder = japanese_scene
    elif args.batch == "english-scenes":
        data = DATA.with_name("english_scenes.json")
        builder = english_scene
        slug = "tiếng_anh"
    edits = json.loads(data.read_bytes())
    if args.batch == "japanese-scenes":
        alignment_path = Path("D:/VocabularyAppData/editorial_sources/japanese/existing-alignment.json")
        if not alignment_path.is_file():
            raise SystemExit(f"Cần đối chiếu hội thoại trước khi áp dụng: {alignment_path}")
        alignment = json.loads(alignment_path.read_bytes())
        skipped = {n: alignment.get(n, {}).get("status", "missing")
                   for n in edits if alignment.get(n, {}).get("status") != "unmatched"}
        if skipped:
            print(f"Giữ nguyên hội thoại đang khớp/đã rà ({len(skipped)} ngày); chỉ xử lý ngày unmatched.", flush=True)
        edits = {n: edit for n, edit in edits.items()
                 if alignment.get(n, {}).get("status") == "unmatched"}
        if not edits:
            raise SystemExit("Không có ngày unmatched để áp dụng.")
    guides = json.loads((WEB/"lessons"/"pilot.json").read_bytes())[SLUG]
    for number, edit in edits.items():
        if edit.get("use_guided_dialogue"):
            guide = guides[number]
            edit["scene"] = guide["title"]
            edit["turns"] = [(t["line_target"], t["line_vi"]) for t in guide["turns"]]
    path = Path(course_db.course_path(slug))
    real = Path(course_db._course_file(str(path))).resolve()
    stamp = real.stat().st_mtime_ns
    course = course_db._read_course(str(path))
    lessons = {str(d["day"]): d for d in course["days"]}
    refs = {}

    def audio(text, voice):
        digest = hashlib.sha256((voice + "\n" + text).encode()).hexdigest()[:16]
        ref = "course-audio/" + digest + ".mp3"
        refs[ref] = (text, voice)
        return ref

    changed = {n:builder(lessons[n], edit, audio) for n, edit in edits.items()}
    for n, lesson in changed.items():
        if len(lesson["sentence_patterns"]) < 4 or len(lesson["common_sentences"]) < 5 or len(lesson["quiz"]["grammar"]) < 3:
            raise ValueError(f"Ngày {n} chưa đủ mẫu câu, câu thông dụng hoặc câu hỏi ngữ pháp.")
        if builder != english_scene:
            assert len({v["word"] for v in lesson["vocab"]}) == len(edits[n]["words"])
            for group in lesson["quiz"].values():
                assert all(len(set(q["options"])) == len(q["options"]) for q in group)
    pending = [(ref, text, voice) for ref,(text,voice) in refs.items() if not (WEB/ref).is_file()]
    print(f"{len(changed)} edited days, {len(refs)} distinct recordings, {len(pending)} missing", flush=True)
    if not args.write:
        return
    if pending:
        (WEB/"course-audio").mkdir(exist_ok=True)
        voice = None
        with tempfile.TemporaryDirectory() as folder:
            for ref, text, speaker in pending:
                reusable = WEB/"lessons"/"media"/Path(ref).name
                if reusable.is_file():
                    publish_file(reusable, WEB/ref)
                    continue
                if speaker == VI_VOICE and voice is None:
                    if args.vi_model is None:
                        raise SystemExit("Cần --vi-model để tạo các bản thu tiếng Việt còn thiếu.")
                    from piper_tts import PiperVoice
                    voice = PiperVoice.load(str(args.vi_model))
                synthesize(text, speaker, WEB/ref, Path(folder), None, str(args.vi_model), voice)
    for ref in refs:
        if (WEB/ref).stat().st_size < 512:
            raise ValueError(f"Incomplete recording: {ref}")
    archive = real.parents[2]/"editorial_backups"/"2026-12-09"
    if args.batch != "first-days":
        archive = archive/args.batch
    web_data = WEB/"data"
    day_files = {n:web_data/slug/"day"/f"{int(n):04d}.json" for n in edits}
    index_file = web_data/slug/"index.json"
    cards_file = web_data/(slug + ".json")
    prefix = "en" if slug == "tiếng_anh" else "ja"
    for file in [*day_files.values(), index_file, cards_file]:
        backup(file, archive/(prefix + "-web-" + file.name + ".gz"))
    with tempfile.TemporaryDirectory() as folder:
        plain = Path(folder)/"original.json"
        for n in edits:
            if lessons[n] != changed[n]:
                plain.write_text(json.dumps(lessons[n], ensure_ascii=False), encoding="utf-8")
                backup(plain, archive/f"{prefix}-course-{int(n):04d}.json.gz")
    if stamp != real.stat().st_mtime_ns:
        raise RuntimeError("The course changed during recording. Rerun to use the latest course.")
    if any(lessons[n] != d for n,d in changed.items()):
        for n, day in changed.items():
            lessons[n].clear()
            lessons[n].update(day)
        course["updated_at"] = datetime.now().isoformat(timespec="seconds")
        course_db._atomic_write_course(str(path), course)
    index = json.loads(index_file.read_bytes())
    for n, day in changed.items():
        # Older ZIPs remain valid for other days. Superseded audio and images must not be attached.
        old_map = json.loads(day_files[n].read_bytes()).get("media_map") or {}
        active = course_media_refs(day)
        media_map = {key: rel for key, rel in old_map.items() if key in active and not is_course_recording(key)}
        save_export(day_files[n], dict(day, media_map=media_map))
        meta = next(row for row in index["days"] if row["day"] == int(n))
        meta.update(title=day["title"], n_vocab=len(day["vocab"]), n_quiz=sum(map(len, day["quiz"].values())))
    save_export(index_file, index)
    save_export(cards_file, {"vocabularies":_export_vocab(slug)})
    print("Saved course, day files, index and flashcards. Backups:", archive)


if __name__ == "__main__":
    main()
