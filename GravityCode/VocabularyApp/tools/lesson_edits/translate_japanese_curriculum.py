"""Translate staged Japanese excerpts with a loopback HY-MT server, resuming by text hash."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re
import time
import urllib.error
import urllib.request

from japanese_curriculum import DATA, dump, load

MODEL = "tencent/HY-MT1.5-1.8B-GGUF@265b2e615a7dc9b06c435dc878829ad99a512ba2"
MT3 = "tencent/Hy-MT3-7B-GGUF@4447cb3fa166b0a9b7219fe942a7fa979ac46423"
PROMPT = ("Translate all six numbered lines of this Japanese conversation into natural Vietnamese suitable for learners. "
          "Preserve the speakers' intention, negation, amounts and questions. Keep the six numbers. "
          "Translate names or transliterate them. Only output six Vietnamese lines. "
          "Use these vocabulary hints where they fit the context.\n")
VI = re.compile("[ăâêôơưđàáảạãấầẩẫậắằẳẵặèéẻẽẹếềểễệìíỉĩịòóỏõọốồổỗộớờởỡợùúủũụứừửữựỳýỷỹỵ]",re.I)
JAPANESE = re.compile("[ぁ-ヿ一-鿿]")
def translate(scene, store, port, model=MODEL):
    glossary = "\n".join(w["word"] + " = " + " / ".join(w["senses"][:2]) for w in scene["words"])
    lines = scene["lines"]
    prompt = PROMPT + glossary + "\n\n" + "\n".join(f"{i}. {s}" for i,s in enumerate(lines,1))
    if model == MT3:
        conversation = {f"{'A' if i % 2 == 0 else 'B'}{i+1}":line for i,line in enumerate(lines)}
        prompt = ("Translate the Japanese dialogue in this JSON object into natural Vietnamese. "
                  "A and B alternate as speakers. Preserve each speaker's relation to the action, "
                  "negation, requests and questions. Translate only the six values and keep the keys. "
                  "Return only JSON.\n" + json.dumps(conversation,ensure_ascii=False))
    digest = hashlib.sha256((model+prompt).encode()).hexdigest()
    path = store / (digest+".json")
    if path.exists():
        cached=load(path)
        if cached["source"]==lines and len(cached["vi"])==6:
            return path.name
    issue=""
    for attempt in range(3):
        request = dict(messages=[{"role":"user","content":prompt}], max_tokens=640,
                       temperature=0 if attempt==0 else 0.25, seed=17+attempt)
        if model == MT3:
            request.update(chat_template_kwargs={"enable_thinking":False}, response_format={"type":"json_object"})
        try:
            req=urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions",
                      data=json.dumps(request).encode(),headers={"Content-Type":"application/json"})
            with urllib.request.urlopen(req,timeout=180) as response: answer=json.load(response)["choices"][0]["message"]["content"]
            if model == MT3:
                translated = json.loads(answer)
                if set(translated) != set(conversation):raise ValueError("missing speakers or turns")
                vi = [translated[k] for k in conversation]
                if not all(isinstance(t,str) for t in vi):raise ValueError("invalid translation")
            else:
                matches=list(re.finditer(r"(?m)^\s*(?:\*\*)?(?:\[)?([1-6])(?:\])?[.):：-]?\s*(?:\*\*)?\s*",answer))
                if [m[1] for m in matches]!=list("123456"):raise ValueError("missing line numbers")
                vi=[answer[m.end():matches[i+1].start() if i+1<len(matches) else None].strip().strip("*").strip() for i,m in enumerate(matches)]
            if len(set(vi))<5 or any(not s or len(s)>360 or "\n" in s or JAPANESE.search(s) for s in vi):
                raise ValueError("missing, untranslated or repeated line")
            if sum(bool(VI.search(s)) for s in vi)<5:raise ValueError("translation language")
            if any(len(s)>7*len(ja)+30 for s,ja in zip(vi,lines)):raise ValueError("unexpected length")
            dump(path,dict(source=lines,vi=vi,model=model))
            return path.name
        except (ValueError, OSError, KeyError, IndexError) as exc:
            issue=str(exc)
            time.sleep(attempt+0.1)
    raise RuntimeError(issue)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources",type=Path,default=DATA)
    ap.add_argument("--port",type=int,default=18764);ap.add_argument("--jobs",type=int,default=4)
    ap.add_argument("--days",nargs="*",type=int)
    ap.add_argument("--mt3",action="store_true")
    ap.add_argument("--from-day",type=int,default=1)
    args=ap.parse_args()
    selected=load(args.sources/"selected-unmatched-v2.json")
    store=args.sources/("translations-mt3" if args.mt3 else "translations")
    store.mkdir(exist_ok=True)
    manifest_path=args.sources/("translation-index-mt3.json" if args.mt3 else "translation-index.json")
    manifest=load(manifest_path) if manifest_path.exists() else {}
    todo={n:selected[n] for n in sorted(selected,key=int) if int(n)>=args.from_day and
          (args.days is None or int(n) in args.days)}
    errors={}
    with ThreadPoolExecutor(args.jobs) as pool:
        futures={pool.submit(translate,scene,store,args.port,MT3 if args.mt3 else MODEL):n for n,scene in todo.items()}
        for count, future in enumerate(as_completed(futures),1):
            n=futures[future]
            try:manifest[n]=future.result()
            except RuntimeError as exc:errors[n]=str(exc)
            if count%25==0:
                dump(manifest_path,manifest)
                print(f"{count}/{len(todo)} · {len(errors)} cần đọc lại",flush=True)
    dump(manifest_path,manifest)
    if errors:print("Chưa đạt:",errors)
    return int(bool(errors))

if __name__=="__main__":raise SystemExit(main())

