"""Stage a second bilingual review of Japanese draft dialogue, meanings and grade.

The reviewer runs on loopback. A corrected translation is separate from the
previous draft. Nothing here changes a course, synthesizes speech, or publishes.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re
import socket
import time
from threading import Event, local
import urllib.error
import urllib.request
from fugashi import Tagger

from japanese_curriculum import DATA, graded_entries, hira, load, dump, course_db, SLUG, SKIP

BASE = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = BASE / "data" / "logs" / "japanese_curriculum_reviews"

CHECK = """You are a Japanese–Vietnamese language teacher. Your task is to edit the dialogue
in 'excerpt' using its numbered vocabulary entries, then translate every turn into Vietnamese.
When 'original' is supplied, first check whether it is a coherent exchange correctly using
the old words ('old_matches'), including conjugations. In that case return status preserve.
If old_matches supports six or more supplied words and the exchange is natural for its level,
preserve it verbatim. Family and work context already stated in the original is supplied context;
do not flag it as invented or rewrite it just to make a change.
When there is no original, or the original is off topic or nonsensical, work only on 'excerpt'.
N5: very short concrete clauses, familiar vocabulary, no adult idioms. N4: everyday situations.
N3: workplace or services. N2: discuss reasons and differences. N1: handle nuanced opinions.
Use exactly six connected turns: one speaker asks, the other answers that question; each reply
follows from the previous turn. All six Japanese lines must be different; never repeat a line or
produce six unrelated example sentences. Keep the opening self-contained. Use natural Japanese
for the situation. For N3 to N1 retain a natural source
line verbatim when appropriate. Simplify N5 and N4 lines to the learner's level.
If any source line mentions a business name, named station, address, exact date/time/price or
service rule, replace those details with generic wording in every final Japanese and Vietnamese
turn. Do not merely claim in 'reason' that you adapted them: the actual turns must remove them.
Read the Japanese yourself. Some glosses and draft translations are WRONG. Preserve who did what,
polarity, time, number, tense, questions and politeness. Never infer personal details.
Choose 8–10 numbered dictionary entries genuinely spoken in your final lines, with a
Vietnamese gloss specifically for the supplied reading, English sense and local context. Use only
words at the stated level or easier. Include each chosen headword in the Japanese dialogue using
its exact spelling or a valid inflection; do not list a word that is absent from the final lines.
There are six dialogue turns but you must list at least eight distinct words; naturally use more
than one target word in a turn when needed. Prefer all ten eligible entries. Never stop at six.
Do not select fragments of compounds, particles, grammatical auxiliaries, proper names or words
with ambiguous homophones. If you cannot do this, use status hold. Write Vietnamese with accents.
Never add a named place, business, person, station, exact date, time, price, or number. Replace
such details from the excerpt with generic wording in both Japanese and Vietnamese. If unsure, hold.
Return a JSON object with status (adapt, preserve or hold), title (a specific short Vietnamese
scene title), turns (six arrays [Japanese line, Vietnamese translation] for adapt), words
(arrays [dictionary entry number, contextual Vietnamese meaning]). Keep turns concise and
natural; return compact JSON without explanations or a reason field."""

SOURCE_FIRST_CHECK = """You are a Japanese–Vietnamese curriculum editor. This source conversation already
uses the day's vocabulary. Keep the six Japanese lines verbatim. If the Japanese exchange is not
natural, connected and suitable for its stated level, return suitable=false. Otherwise return
suitable=true. Review all six supplied Vietnamese lines. Return corrections only for lines whose
meaning, speaker, polarity, tense, request, question or register is wrong; omit accurate lines so
their supplied translations remain unchanged. Use correction keys "turn_1" through "turn_6" only.
For every numbered vocabulary entry, read its exact surface in the cited line and choose a concise
Vietnamese meaning for that contextual use. Candidate senses may be wrong or incomplete. Explain
auxiliary/inflected uses in context. Include one meaning for every supplied entry ID. Use Vietnamese
Latin text only: do not put Japanese characters in the title, corrections or meanings; transliterate
names if needed. The title must be Vietnamese with accents; an English title is invalid. Correction
values must be plain Vietnamese lines, not explanation objects. If the dialogue includes a named
person/place/business or an exact date, time, price or quantity, return suitable=false. Do not invent details.
Give a short, specific Vietnamese title based on the dialogue itself, not just the candidate
theme. Always return all entry IDs when suitable=true.
Return compact JSON only: {"suitable":true, "title":"short Vietnamese title",
"corrections":{"turn_3":"corrected Vietnamese line 3"},
"meanings":{"1":"contextual Vietnamese meaning"}}."""

SOURCE_FIRST_BATCH_CHECK = """Review each case independently. Preserve its six Japanese lines verbatim.
Dialogue rows are [Japanese, Vietnamese]; entry rows are [id, word, reading, 1-based turn,
Vietnamese candidate_senses]. The words/readings are already matched, and the level is checked.
Return dialogue_ok=true if the six Japanese turns are understandable, broadly natural, and connected.
Accept colloquial replies and context-specific everyday details. Generic regions/airports, relative
time such as tomorrow, school/work, trips, meals, holidays and deadlines are allowed. Do not judge
whether the topic is generic, and do not reject Japanese because a Vietnamese line or word gloss is
wrong. Set false only for clearly broken Japanese, disconnected turns, a named person/place/business,
or exact numeric dates/times/prices/quantities. If false, give a short Vietnamese reason. Omit
reason when dialogue_ok=true.
Review all six Vietnamese lines one by one. Independently paraphrase each Japanese line before
checking its supplied translation; preserve the actor and timing exactly. Return corrections as an
object keyed turn_1 through turn_6 only for material errors. Each value must be the corrected full
Vietnamese line; use an empty object only after checking all six and finding no error. Do not output
translation status arrays or per-entry translation checks. Correction values must be plain Vietnamese
strings. For example, 飛行機に乗るまでの間に会う means
meet before boarding, not travel together. Choose each entry's contextual Vietnamese gloss from
candidate_senses by its 1-based index. Return gloss_choices as a positional array with one integer
per entry, in entry order. Use 0 only if you provide a replacement in meaning_corrections keyed by
that entry ID. Do this even when dialogue_ok=false. Give a short Vietnamese title with accents based
on the dialogue. There are more entries than dialogue lines: return one gloss choice or correction
for every entry, never stop after six.
Never use Japanese characters in Vietnamese fields.
Return compact JSON only: {"reviews":[{"day":123,"dialogue_ok":true,"title":"...",
"corrections":{"turn_2":"bản dịch đã sửa"},"gloss_choices":[1,1,2],
"meaning_corrections":{}}].
Include one review for every case, in the same order."""


def ask(prompt, data, port, max_tokens=1600):
    body = dict(messages=[{"role":"system","content":prompt},
                          {"role":"user","content":json.dumps(data, ensure_ascii=False)}],
                temperature=0.1, seed=31, max_tokens=max_tokens,
                chat_template_kwargs={"enable_thinking":False},
                response_format={"type":"json_object"})
    req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions",
                                 data=json.dumps(body).encode(), headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req, timeout=480) as response:
            content = json.load(response)["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as error:
        detail = error.read(1200).decode("utf-8", "replace").strip()
        raise ValueError(f"Máy chủ rà trả HTTP {error.code}: {detail}") from error
    result=json.loads(content)
    if not isinstance(result,dict):
        raise ValueError("Thiếu đối tượng JSON")
    return result


def probe_server(port):
    """Confirm generation works before creating checkpoints or queuing a batch."""
    body = dict(messages=[{"role":"system","content":"Return a short JSON object with ready=true."},
                          {"role":"user","content":"Return {\"ready\":true}."}],
                temperature=0, seed=31, max_tokens=32,
                chat_template_kwargs={"enable_thinking":False},
                response_format={"type":"json_object"})
    req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            result = json.load(response)
        content = result["choices"][0]["message"]["content"]
        if not isinstance(content, str) or not content.strip():
            raise ValueError("máy chủ trả nội dung rỗng")
        if json.loads(content).get("ready") is not True:
            raise ValueError("máy chủ không trả đúng JSON kiểm tra")
    except urllib.error.HTTPError as error:
        detail = error.read(1200).decode("utf-8", "replace").strip()
        raise ValueError(f"HTTP {error.code}: {detail}") from error
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, TypeError) as error:
        raise ValueError(f"không nhận được phản hồi sinh hợp lệ: {error}") from error


def server_slots(port):
    """Use the server's real generation capacity instead of queueing workers blindly."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/slots", timeout=3) as response:
            slots = json.load(response)
        if isinstance(slots, list) and slots:
            return len(slots)
    except (urllib.error.URLError, TimeoutError, ValueError, TypeError):
        pass
    return 1


def duration_text(seconds):
    seconds = max(0, int(seconds))
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    return f"{hours}h{minutes:02}" if hours else f"{minutes}m{seconds:02}s" if minutes else f"{seconds}s"


NUMBER_DETAIL = re.compile(r"(?:[0-9０-９]|[〇零一二三四五六七八九十百千]+(?:日|泊|円|時|分|年|月|週間|週|歳|分間|人|個|階|番))")
VIETNAMESE_TONE_MARKS = set("áàảãạăắằẳẵặâấầẩẫậđéèẻẽẹêếềểễệíìỉĩịóòỏõọôốồổỗộơớờởỡợúùủũụưứừửữựýỳỷỹỵ")


def has_vietnamese_title_accent(value):
    return isinstance(value,str) and any(char in VIETNAMESE_TONE_MARKS for char in value.casefold())


def has_named_place(lines, tagger):
    for line in lines:
        tokens = list(tagger(line))
        for index, token in enumerate(tokens):
            feature = token.feature
            if feature.pos1 == "名詞" and feature.pos2 == "固有名詞":
                if token.surface == "日本" and index + 1 < len(tokens) and tokens[index + 1].surface == "語":
                    continue
                return True
    return False


def draft_input(day, scene, originals, lex, vi, find):
    targets = []
    target_level = int(scene["level"])
    for w in scene["words"]:
        e = lex.get((w["word"],hira(w["reading"])))
        if not e or not e.get("meanings"):
            continue
        level = e.get("level","")
        try:
            if int(str(level).lstrip("Nn")) < target_level:
                continue
        except ValueError:
            continue
        targets.append([w["word"],w["reading"],e["meanings"],w["senses"],level])
    data = dict(level="N"+str(scene["level"]), excerpt=scene["lines"], first_translation=vi,
                entries={str(i):w for i,w in enumerate(targets,1)})
    hits = {v["word"]:hit for v in day["vocab"]
            if (hit:=find(v["word"],originals,reading=v.get("pronunciation")))}
    if hits:
        data.update(original=originals, old_matches=hits)
    return data


def review(n, output, port, scene, day, lex, find, vi, tagger):
    originals = [t["line_target"] for c in day["dialogue"] for t in c["turns"]]
    payload = draft_input(day, scene, originals, lex, vi, find)
    signature = hashlib.sha256((CHECK+json.dumps(payload,ensure_ascii=False)).encode()).hexdigest()
    target = output / f"{n:04}.json"
    if target.exists():
        cached=load(target)
        if (cached.get("signature")==signature and cached.get("fast_source") is not True and
                cached.get("status") in ("preserve","adapt","hold_preflight")):
            return cached["status"]
    if len(payload["entries"]) < 8:
        dump(target,dict(signature=signature,status="hold_preflight",scene_id=scene["id"],
                         source=scene["kind"],review={"status":"hold"},verified_spoken_forms=[]))
        return f"hold (chỉ có {len(payload['entries'])}/8 từ đúng cấp trong từ điển)"
    result = ask(CHECK, payload, port)
    status = result.get("status")
    if status not in ("hold","preserve","adapt"):
        raise ValueError("Trạng thái không hợp lệ")
    words = []
    if status == "adapt":
        pairs = result.get("turns",[])
        if len(pairs)!=6 or any(not isinstance(row,list) or len(row)!=2 or
                                not all(isinstance(s,str) and s.strip() for s in row) for row in pairs):
            raise ValueError("Thiếu lượt nói hoặc bản dịch")
        lines = [ja for ja,_ in pairs]
        if len(set(lines)) != 6 or any(not re.search("[ぁ-ヿ一-龯]",ja) or re.search("[ぁ-ヿ一-龯]",vi)
                                        for ja,vi in pairs):
            raise ValueError("Sai ngôn ngữ hoặc lặp câu")
        translations = [vi for _,vi in pairs]
        unsafe_detail = (any(NUMBER_DETAIL.search(text) for text in lines + translations) or
                         has_named_place(lines, tagger))
        for key,meaning in result.get("words",[]) if not unsafe_detail else []:
            e = payload["entries"].get(str(key)) or next(
                (e for e in payload["entries"].values() if e[0] == key), None)
            if not e or not isinstance(meaning,str) or not meaning.strip():
                continue
            hit = find(e[0],lines,standalone=True,reading=e[1])
            if hit and e[0] not in {w["word"] for w in words}:
                source = next(w for w in scene["words"] if w["word"]==e[0] and w["reading"]==e[1])
                words.append(dict(source,**hit,meaning=meaning))
        if unsafe_detail or len(words)<8:
            status = "hold"
    dump(target,dict(signature=signature,status=status,scene_id=scene["id"],source=scene["kind"],
                     review=result,verified_spoken_forms=words))
    return status


def source_first_payload(scene, lex, find, vi):
    """Build a short review only when the existing source already teaches the words."""
    lines = scene.get("lines", [])
    if (len(lines) != 6 or len(set(lines)) != 6 or len(vi) != 6 or
            any(not isinstance(line, str) or not line.strip() for line in lines + vi)):
        return None

    entries = []
    for number, word in enumerate(scene.get("words", []), 1):
        if (word.get("word") in SKIP or hira(word.get("reading", "")) in SKIP or
                word.get("pos") in ("Từ bổ nghĩa cho danh từ", "Liên từ")):
            continue
        candidate_senses=word.get("senses",[])
        if not isinstance(candidate_senses,list) or not any(
                isinstance(sense,str) and sense.strip() for sense in candidate_senses):
            continue
        key = (word.get("word"), hira(word.get("reading", "")))
        dictionary = lex.get(key)
        try:
            level_ok = int(str(dictionary.get("level", "")).lstrip("Nn")) >= int(scene["level"])
            turn = int(word.get("turn", 0))
        except (AttributeError, TypeError, ValueError, KeyError):
            continue
        if not dictionary or not dictionary.get("meanings") or not level_ok:
            continue
        if not 1 <= turn <= len(lines):
            continue
        hit = find(word["word"], [lines[turn - 1]], standalone=True,
                   reading=word.get("reading", ""))
        if not hit:
            continue
        entries.append(dict(id=number, word=word["word"], reading=dictionary["reading"],
                            surface=hit["surface"], turn=turn, context=lines[turn - 1],
                            candidate_senses=word.get("senses", []),
                            dictionary_senses=dictionary["meanings"]))
    if len(entries) < 8:
        return None
    return dict(level="N" + str(scene["level"]),
                theme=scene.get("theme", scene.get("kind", "")),
                dialogue=[[ja, vi_line] for ja, vi_line in zip(lines, vi)], entries=entries)


def review_source_first(n, output, port, scene, draft, payload, find, result=None,
                        source_signature_override=None):
    """Preserve aligned Japanese; use one short model call to review quality and contextual glosses."""
    signature = hashlib.sha256((CHECK + json.dumps(draft, ensure_ascii=False)).encode()).hexdigest()
    source_signature = source_signature_override or hashlib.sha256(
        (SOURCE_FIRST_CHECK + json.dumps(payload, ensure_ascii=False)).encode()).hexdigest()
    target = output / f"{n:04}.json"
    if result is None and target.exists():
        cached = load(target)
        if (cached.get("signature") == signature and
                cached.get("fast_source") is True and
                cached.get("source_signature") == source_signature and
                cached.get("status") in ("adapt", "hold_source")):
            return "source-preserve" if cached.get("status") == "adapt" else "hold_source"

    if result is None:
        try:
            result = ask(SOURCE_FIRST_CHECK, payload, port, max_tokens=800)
        except json.JSONDecodeError as error:
            result = dict(suitable=False, reason=f"Model trả JSON không hoàn chỉnh: {error}")
            dump(target, dict(signature=signature, source_signature=source_signature,
                              status="hold_source", fast_source=True, scene_id=scene["id"],
                              source=scene["kind"], review=result, verified_spoken_forms=[]))
            return "hold_source"
    if result.get("suitable") is not True and result.get("dialogue_ok") is not True:
        dump(target, dict(signature=signature, source_signature=source_signature,
                          status="hold_source", fast_source=True,
                          scene_id=scene["id"],
                          source=scene["kind"], review=result, verified_spoken_forms=[]))
        return "hold_source"

    title = result.get("title", "")
    title = title.strip() if isinstance(title, str) else ""
    meanings = result.get("meanings", {})
    if not isinstance(meanings,dict):
        meanings={}
    choices=result.get("meaning_choices",{})
    meaning_fixes=result.get("meaning_corrections",{})
    scene_words=scene.get("words",[])
    if isinstance(choices,dict) or isinstance(meaning_fixes,dict):
        for entry in payload.get("entries",[]):
            key=str(entry["id"])
            value=choices.get(key) if isinstance(choices,dict) else None
            try:
                choice=int(value)
            except (TypeError,ValueError):
                choice=0
            candidates=scene_words[entry["id"]-1].get("senses",[])
            if 1<=choice<=len(candidates) and isinstance(candidates[choice-1],str):
                meanings[key]=candidates[choice-1]
                continue
            fixed=meaning_fixes.get(key) if isinstance(meaning_fixes,dict) else None
            if isinstance(fixed,dict):
                fixed=fixed.get("correction")
            if isinstance(fixed,str) and fixed.strip():
                meanings[key]=fixed.strip()
    lines = scene.get("lines", [])
    translations = [pair[1] for pair in payload["dialogue"]]
    if isinstance(result.get("translations"), list) and len(result["translations"]) == 6:
        translations = result["translations"]
    corrections = result.get("corrections", {})
    if isinstance(corrections, dict):
        for key, correction in corrections.items():
            match = re.fullmatch(r"turn_([1-6])", str(key))
            if not match:
                match = re.fullmatch(r"([1-6])", str(key))
            turn = int(match.group(1)) if match else 0
            if isinstance(correction,dict):
                correction=correction.get("correction")
            if not 1 <= turn <= 6 or not isinstance(correction, str) or not correction.strip():
                translations = []
                break
            translations[turn - 1] = correction.strip()
    if "dialogue_ok" in result and not isinstance(corrections,dict):
        translations=[]
    if (len(lines) != 6 or len(translations) != 6 or
            any(not isinstance(line, str) or not line.strip() or re.search("[ぁ-ヿ一-龯]", line)
                for line in translations)):
        result["status"] = "hold"
        result["reason"] = result.get("reason") or "Thiếu sáu câu Nhật–Việt hợp lệ."
        dump(target, dict(signature=signature, source_signature=source_signature,
                          status="hold_source", fast_source=True,
                          scene_id=scene["id"], source=scene["kind"],
                          review=result, verified_spoken_forms=[]))
        return "hold_source"

    spoken = []
    selected = []
    for entry in payload["entries"]:
        meaning = meanings.get(str(entry["id"]), "") if isinstance(meanings, dict) else ""
        if not isinstance(meaning, str) or not meaning.strip() or re.search("[ぁ-ヿ一-龯]", meaning):
            continue
        word = scene_words[entry["id"] - 1]
        hit = find(word["word"], [lines[entry["turn"] - 1]], standalone=True,
                   reading=entry["reading"])
        if not hit:
            continue
        selected.append([entry["id"], meaning.strip()])
        spoken_row = dict(word)
        spoken_row.update(reading=entry["reading"], turn=entry["turn"],
                          surface=hit["surface"], meaning=meaning.strip())
        spoken.append(spoken_row)

    if (not title or re.search("[ぁ-ヿ一-龯]", title) or
            not has_vietnamese_title_accent(title) or len(spoken) < 8):
        result["status"] = "hold"
        result["reason"] = result.get("reason") or "Tiêu đề chưa là tiếng Việt có dấu hoặc dưới 8 nghĩa từ đạt kiểm tra."
        dump(target, dict(signature=signature, source_signature=source_signature,
                          status="hold_source", fast_source=True,
                          scene_id=scene["id"],
                          source=scene["kind"], review=result, verified_spoken_forms=[]))
        return "hold_source"

    result.update(status="adapt", title=title, words=selected,
                  turns=[[ja, vi_line] for ja, vi_line in zip(lines, translations)])
    dump(target, dict(signature=signature, source_signature=source_signature,
                      status="adapt", fast_source=True,
                      scene_id=scene["id"],
                      source=scene["kind"], review=result, verified_spoken_forms=spoken))
    return "source-preserve"


def compact_source_case(day, payload):
    """Use compact positional rows; local IDs map back to original candidate IDs."""
    entries=[]
    source_ids=[]
    for entry in payload["entries"]:
        local_id=len(entries)+1
        source_ids.append(entry["id"])
        entries.append([local_id,entry["word"],entry["reading"],entry["turn"],
                        entry.get("candidate_senses", [])[:4]])
    return (dict(day=day, level=payload["level"], dialogue=payload["dialogue"], entries=entries),
            source_ids)


def review_source_first_batch(rows, output, port, find):
    """Review up to four days in one model request; retain per-day checkpoints."""
    pending=[]
    statuses={}
    for n, scene, draft, payload in rows:
        signature=hashlib.sha256((CHECK+json.dumps(draft,ensure_ascii=False)).encode()).hexdigest()
        target=output/f"{n:04}.json"
        legacy=hashlib.sha256((SOURCE_FIRST_CHECK+json.dumps(payload,ensure_ascii=False)).encode()).hexdigest()
        case,source_ids=compact_source_case(n,payload)
        case_signature=hashlib.sha256((SOURCE_FIRST_BATCH_CHECK+
                            json.dumps(case,ensure_ascii=False)).encode()).hexdigest()
        if target.exists():
            cached=load(target)
            if (cached.get("signature")==signature and cached.get("fast_source") is True and
                    cached.get("source_signature") in (legacy,case_signature) and
                    cached.get("status")=="adapt"):
                statuses[n]="cached_source"
                continue
        pending.append((n,scene,draft,payload,case,signature,case_signature,source_ids))
    if not pending:
        return statuses

    try:
        response=ask(SOURCE_FIRST_BATCH_CHECK,
                     {"cases":[row[4] for row in pending]},port,
                     max_tokens=min(900,220*len(pending)))
        reviews=response.get("reviews")
        by_day={}
        if isinstance(reviews,list):
            for item in reviews:
                if isinstance(item,dict) and isinstance(item.get("day"),int):
                    by_day[item["day"]]=item
        if set(by_day)!={row[0] for row in pending}:
            raise ValueError("Phản hồi lô thiếu hoặc lặp mã ngày")
    except (ValueError, json.JSONDecodeError, TimeoutError, OSError) as error:
        reason=f"Lô model không hợp lệ: {type(error).__name__}: {error}"
        for n,scene,draft,payload,case,signature,case_signature,source_ids in pending:
            dump(output/f"{n:04}.json",dict(signature=signature,
                 source_signature=case_signature,status="hold_source",fast_source=True,
                 scene_id=scene["id"],source=scene["kind"],
                 review={"suitable":False,"reason":reason},verified_spoken_forms=[]))
            statuses[n]="hold_source"
        return statuses

    for n,scene,draft,payload,case,signature,case_signature,source_ids in pending:
        item=dict(by_day[n])
        choices=item.pop("gloss_choices",None)
        if isinstance(choices,list):
            item["meaning_choices"]={str(index):value
                                      for index,value in enumerate(choices,1)}
        for field in ("meaning_choices","meaning_corrections"):
            mapping=item.get(field)
            if not isinstance(mapping,dict):
                continue
            remapped={}
            for key,value in mapping.items():
                try:
                    index=int(key)
                except (TypeError,ValueError):
                    continue
                if 1<=index<=len(source_ids):
                    remapped[str(source_ids[index-1])]=value
            item[field]=remapped
        statuses[n]=review_source_first(n,output,port,scene,draft,payload,find,
                                        result=item,source_signature_override=case_signature)
    return statuses


def cached_translations(root):
    """Index existing translations by the exact six source lines, not day id.

    The day manifest can lag after the selected curriculum is rebuilt. An exact
    source match safely reuses the cached draft without trusting a stale day key.
"""
    result={}
    for folder in ("translations", "translations-mt3"):
        directory=root/folder
        if not directory.is_dir():
            continue
        for path in directory.glob("*.json"):
            try:
                row=load(path)
                source=tuple(row.get("source",()))
                translated=row.get("vi",())
                if len(source)==6 and len(translated)==6 and all(isinstance(x,str) and x.strip() for x in translated):
                    result.setdefault(source,list(translated))
            except (OSError,ValueError,TypeError):
                continue
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources",type=Path,default=DATA)
    selected=parser.add_mutually_exclusive_group(required=True)
    selected.add_argument("--days",type=int,nargs="+",
                          help="Một hoặc nhiều mã ngày cần rà.")
    selected.add_argument("--all-unmatched",action="store_true",
                          help="Rà hết ngày trong selected-unmatched-v2.json; có thể tiếp tục nhờ checkpoint.")
    parser.add_argument("--port",type=int,default=18765,
                        help="Cổng model rà Qwen (mặc định 18765; MT3 dịch dùng cổng riêng).")
    parser.add_argument("--jobs",type=int,default=0,
                        help="Số yêu cầu model đồng thời; mặc định tự dò slot sinh của máy chủ.")
    parser.add_argument("--batch-size",type=int,default=250,
                        help="Số ngày mỗi lô (mặc định 250); kết quả từng ngày được lưu ngay.")
    parser.add_argument("--stage-adapted",action="store_true",
                        help="Sau mỗi lô, đưa bài adapt đã qua từ điển/ngữ pháp vào japanese_scenes.json.")
    parser.add_argument("--source-first",action="store_true",
                        help="Rà nhanh nguồn đã khớp >=8 từ; ngày hold để lại cho lượt biên tập đầy đủ sau.")
    parser.add_argument("--request-batch-size",type=int,choices=(1,2,4),default=4,
                        help="Số bài nguồn rà trong một lần sinh (mặc định 4; giảm số lần gọi model).")
    parser.add_argument("--staging",type=Path,
                        help="Tệp staging đích khi dùng --stage-adapted.")
    parser.add_argument("--include-staged",action="store_true",
                        help="Rà lại cả ngày đã có trong staging (chỉ dùng cùng --stage-adapted).")
    parser.add_argument("--output",type=Path,
                        help="Thư mục lưu bản rà (mặc định là <sources>/reviews).")
    args=parser.parse_args()
    if args.jobs<0 or args.batch_size<1:
        parser.error("--jobs không được âm và --batch-size phải từ 1 trở lên")
    if args.include_staged and not args.stage_adapted:
        parser.error("--include-staged chỉ dùng cùng --stage-adapted")
    root=args.sources
    scenes=load(root/"selected-unmatched-v2.json"); translations=load(root/"translation-index.json")
    translation_cache=cached_translations(root)
    lex=graded_entries(root)
    days={d["day"]:d for d in course_db._read_course(course_db.course_path(SLUG))["days"]}
    worker=local()
    stop=Event()

    # Do not let an absent model consume one 480-second timeout per day.
    try:
        with socket.create_connection(("127.0.0.1",args.port),timeout=1.5):
            pass
    except OSError as error:
        raise SystemExit(f"Không có máy chủ rà ở 127.0.0.1:{args.port}; dừng trước khi gửi lô. ({error})")

    try:
        probe_server(args.port)
    except ValueError as error:
        raise SystemExit(f"Máy chủ rà chưa sinh được nội dung; dừng trước khi tạo checkpoint/gửi lô. ({error})")

    slots = server_slots(args.port)
    jobs = min(args.jobs or slots, slots)
    if args.source_first and args.request_batch_size == 4 and jobs > 2:
        jobs=2
        print("Giữ tối đa 2 worker khi gộp 4 ngày/yêu cầu: các slot cùng chia sẻ một GPU.",flush=True)
    if args.jobs > slots:
        print(f"Giới hạn {args.jobs} worker xuống {jobs}: máy chủ chỉ có {slots} slot sinh.", flush=True)
    else:
        print(f"Máy chủ có {slots} slot sinh; dùng {jobs} worker.", flush=True)

    # Verify the tokenizer once before creating outputs or queueing work. A
    # missing dictionary must fail once, not become one hold per day.
    try:
        from check_japanese_alignment import matcher
        matcher()
    except (ImportError, RuntimeError, OSError) as error:
        raise SystemExit(f"Thiếu bộ phân tích tiếng Nhật fugashi/UniDic trong Python hiện tại: {error}")

    output=args.output or DEFAULT_OUTPUT;output.mkdir(parents=True,exist_ok=True)

    def is_infrastructure_failure(error):
        message=str(error).lower()
        return bool(re.search(r"http(?:error)?\s*[45]\d\d",message)) or any(marker in message for marker in (
            "errordevice", "connection refused", "connection reset", "timed out",
            "remote end closed", "temporarily unavailable", "bad gateway", "service unavailable"))

    def process(n):
        task_started = time.monotonic()
        if stop.is_set():
            return n,"skipped (máy chủ rà lỗi)",time.monotonic()-task_started
        scene=scenes[str(n)]; day=days[n]; name=translations.get(str(n));vi=[]
        originals=[t["line_target"] for c in day.get("dialogue", []) for t in c.get("turns", [])]
        if name:
            draft=load(root/"translations"/name)
            if draft["source"]==scene["lines"]:
                vi=draft["vi"]
        if not vi:
            vi=translation_cache.get(tuple(scene["lines"]),[])
        try:
            # Fugashi's native Tagger is kept thread-local; each worker owns its
            # own tokenizer and cache while sharing only immutable curriculum data.
            if not hasattr(worker,"find"):
                from check_japanese_alignment import matcher
                worker.find=matcher()
            if not hasattr(worker,"tagger"):
                worker.tagger=Tagger()
            if args.source_first:
                fast_payload=source_first_payload(scene,lex,worker.find,vi)
                if fast_payload is not None:
                    draft=draft_input(day,scene,originals,lex,vi,worker.find)
                    fast_status=review_source_first(n,output,args.port,scene,draft,
                                                    fast_payload,worker.find)
                    return n,fast_status,time.monotonic()-task_started
            status=review(n,output,args.port,scene,days[n],lex,worker.find,vi,worker.tagger)
        except (ValueError,KeyError,IndexError,TypeError,TimeoutError,OSError) as error:
            status=f"hold ({type(error).__name__}: {error})"
            if is_infrastructure_failure(error):
                stop.set()
        return n,status,time.monotonic()-task_started

    def process_batch(numbers):
        if not args.source_first or len(numbers)<2:
            return [process(n) for n in numbers]
        task_started=time.monotonic()
        try:
            if not hasattr(worker,"find"):
                from check_japanese_alignment import matcher
                worker.find=matcher()
            rows=[]
            for n in numbers:
                scene=scenes[str(n)];day=days[n];name=translations.get(str(n));vi=[]
                originals=[t["line_target"] for c in day.get("dialogue",[])
                           for t in c.get("turns",[])]
                if name:
                    draft_translation=load(root/"translations"/name)
                    if draft_translation["source"]==scene["lines"]:
                        vi=draft_translation["vi"]
                if not vi:
                    vi=translation_cache.get(tuple(scene["lines"]),[])
                payload=source_first_payload(scene,lex,worker.find,vi)
                if payload is None:
                    return [process(item) for item in numbers]
                draft=draft_input(day,scene,originals,lex,vi,worker.find)
                rows.append((n,scene,draft,payload))
            statuses=review_source_first_batch(rows,output,args.port,worker.find)
            elapsed=time.monotonic()-task_started
            return [(n,"source-preserve" if statuses.get(n)=="cached_source" else statuses.get(n,"hold_source"),
                     0.0 if statuses.get(n)=="cached_source" else elapsed) for n in numbers]
        except (ValueError,KeyError,IndexError,TypeError,TimeoutError,OSError) as error:
            message=str(error).lower()
            if any(marker in message for marker in (
                    "connection refused","connection reset","timed out","remote end closed",
                    "temporarily unavailable","bad gateway","service unavailable","errordevice")):
                stop.set()
            return [(n,f"hold ({type(error).__name__}: {error})",time.monotonic()-task_started)
                    for n in numbers]

    requested = list(scenes) if args.all_unmatched else [str(day) for day in args.days]
    days_to_review=list(dict.fromkeys(int(day) for day in requested))
    unknown=[day for day in days_to_review if str(day) not in scenes or day not in days]
    if unknown:
        raise SystemExit(f"Ngày không có trong nguồn/khóa học: {unknown[:20]}")

    if args.source_first and days_to_review:
        from check_japanese_alignment import matcher
        source_find=matcher()
        source_tagger=Tagger()
        source_ready=[];source_rewrite=[]
        unsafe_details=0
        for day in days_to_review:
            scene=scenes[str(day)];vi=[]
            name=translations.get(str(day))
            if name:
                draft=load(root/"translations"/name)
                if draft["source"]==scene["lines"]:
                    vi=draft["vi"]
            if not vi:
                vi=translation_cache.get(tuple(scene["lines"]),[])
            fast_payload=source_first_payload(scene,lex,source_find,vi)
            contains_detail=(any(NUMBER_DETAIL.search(line) for line in scene.get("lines",[])) or
                             has_named_place(scene.get("lines",[]),source_tagger))
            if fast_payload and not contains_detail:
                source_ready.append(day)
            else:
                source_rewrite.append(day)
                unsafe_details+=int(bool(fast_payload and contains_detail))
        days_to_review=source_ready
        print(f"Lọc nguồn trước: {len(source_ready)} bài đủ điều kiện rà nhanh; "
              f"{len(source_rewrite)} bài để lại cho lượt biên tập đầy đủ sau "
              f"(trong đó {unsafe_details} bài có tên riêng/số liệu cần biên tập).",flush=True)

    already_staged=0
    if args.stage_adapted and not args.include_staged:
        staging_path=args.staging or Path(__file__).with_name("japanese_scenes.json")
        staged=load(staging_path) if staging_path.is_file() else {}
        before=len(days_to_review)
        days_to_review=[day for day in days_to_review if str(day) not in staged]
        already_staged=before-len(days_to_review)
        if already_staged:
            print(f"Bỏ qua {already_staged} ngày đã có trong staging; còn {len(days_to_review)} ngày cần rà.",flush=True)

    holds=skipped=completed=staged=0
    total=len(days_to_review)
    processed=0
    run_started=time.monotonic()
    if already_staged:
        print(f"Tiến độ tổng: {already_staged}/{already_staged+total} ngày đã staging; rà tiếp {total} ngày.",flush=True)
    for start in range(0,total,args.batch_size):
        batch=days_to_review[start:start+args.batch_size]
        batch_holds=batch_skipped=0
        done_in_batch=0
        print(f"Lô {start//args.batch_size+1}: ngày {start+1}–{start+len(batch)}/{total} ({len(batch)} ngày)",flush=True)
        request_batch_size=args.request_batch_size if args.source_first else 1
        units=[batch[index:index+request_batch_size]
               for index in range(0,len(batch),request_batch_size)]
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures=[pool.submit(process_batch,unit) for unit in units]
            for future in as_completed(futures):
                try:
                    results=future.result()
                except Exception as error:
                    results=[("?",f"hold ({type(error).__name__}: {error})",0)]
                for n,status,task_seconds in results:
                    done_in_batch+=1
                    batch_holds += status.startswith("hold")
                    batch_skipped += status.startswith("skipped")
                    processed+=1
                    elapsed=time.monotonic()-run_started
                    rate=processed/elapsed if elapsed else 0
                    eta=(total-processed)/rate if rate else 0
                    print(f"{start+done_in_batch}/{total} ngày · {n} {status} · {task_seconds:.1f}s · "
                          f"{rate*60:.1f} ngày/phút · ETA {duration_text(eta)}",flush=True)
        holds+=batch_holds;skipped+=batch_skipped;completed+=len(batch)-batch_skipped
        if args.stage_adapted:
            from materialize_japanese_reviews import STAGING, materialize
            review_days=[n for n in batch if (output/f"{n:04}.json").is_file()]
            if review_days:
                added, _ignored, errors=materialize(output,root,args.staging or STAGING,review_days,write=True)
                staged+=added;holds+=len(errors)
                for error in errors:
                    print(f"HOLD staging {error}",flush=True)
                print(f"Staging checkpoint: thêm {added} bài adapt đã đạt; tổng {staged}.",flush=True)
        print(f"Checkpoint lô {start//args.batch_size+1}: {completed}/{total} đã chạy, {holds} cần xem lại, {skipped} chưa gửi do lỗi máy chủ.",flush=True)
        if stop.is_set():
            break
    print(f"Tổng: {completed}/{total} ngày cần rà đã chạy, bỏ qua {already_staged} ngày đã staging, {holds} cần xem lại, {skipped} chưa gửi, {staged} bài mới vào staging; kết quả đạt được giữ theo từng ngày.",flush=True)
    if holds:
        print(f"Cần xử lý lại {holds} ngày; không coi các mục hold là đã đạt.",flush=True)
    return int(holds > 0 or skipped > 0)


if __name__=="__main__":
    raise SystemExit(main())
