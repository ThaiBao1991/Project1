"""Select six consecutive turns, grade their spoken vocabulary and stage Japanese lessons.

Run using fugashi + UniDic-lite. Source archives and staged candidates stay in the
editorial data directory. Course publication is a separate, validated operation.
"""
import argparse
from collections import Counter, defaultdict
import csv
from functools import lru_cache
import gzip
import json
from pathlib import Path
import re
import sys
import unicodedata
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ai import course_db

DATA = Path("D:/VocabularyAppData/editorial_sources/japanese")
SLUG = "tiếng_nhật"
GRADED = "evanclan/OpenJLPT@0d1d3410bec90bd4098a7c72de820543cb4f707c"
BILINGUAL = "bunchaway/tu-dien-nhat-viet@6b1e9248c5382949115ccf1f5e8846d0fc85d6ad"
ARCHIVES = {"everyday": "nu-dialogue/real-persona-chat@28d0b6b3865b29cabc26c230a2db37cdf315e937",
            "travel": "nu-dialogue/jmultiwoz@a78dd334b907e12318b76bb23d0a9ed1498b8d15"}
POS = {"名詞":"Danh từ", "動詞":"Động từ", "形容詞":"Tính từ đuôi い", "形状詞":"Tính từ đuôi な",
       "副詞":"Trạng từ", "連体詞":"Từ bổ nghĩa cho danh từ", "接続詞":"Liên từ"}
SKIP = set("する なる いる ある 有る 在る やる それ そう これ どれ ここ どこ そこ 物 もの 事 こと 彼 彼女 私 自分 方 人 為 ため 何 中 的 一 二 三 上 下 感じ 思う 言う 行く いう くる 為る 成る 良い いい ところ よう みたい だけ 同じ 他 ほか みる 取り あまり いや すごい".split())
OMIT = re.compile(r"https?://|www\.|@|\d{3}[-ー]\d|[A-Z]{5,}|[<>【】〓※〇○●＊]|[😀-🙏]|[\r\n]|(?:住所|電話番号|携帯番号|殺人|自殺|殴り|殴る|死にたい|兵器|爆弾|銃撃|ポルノ|セックス|宗教勧誘|パチンコ|ワクチン|コロナ|感染症|治療法|処方箋|服薬|チャットワークス|クラウドワークス|タスクの終了)")
THEMES = {
 "Ẩm thực":"料理 食事 ご飯 食べ レシピ 野菜 肉 ケーキ ラーメン お菓子 コーヒー 飲食 レストラン 予約の人数",
 "Đi lại":"旅行 駅 電車 バス 車 飛行機 新幹線 空港 交通 観光 タクシー",
 "Trường lớp":"学校 大学 授業 勉強 学生 教室 先生 宿題 試験 卒業 受験",
 "Công việc":"仕事 会社 職場 上司 残業 転職 経営 働 会議 就職 業務 給料 職業",
 "Gia đình và nhà ở":"家族 子供 子ども 娘 息子 親 夫婦 育児 引っ越し 部屋 掃除 住宅",
 "Văn hóa và giải trí":"映画 音楽 漫画 アニメ 小説 読書 ゲーム テレビ 番組 本屋 舞台 歴史 文化",
 "Thể thao":"運動 野球 スポーツ サッカー 水泳 ジム 散歩 試合 テニス 山登り トレーニング",
 "Thiên nhiên":"天気 季節 雨 晴れ 冬 夏 動物 犬 猫 山 海 公園 景色 自然",
 "Công nghệ":"スマホ 機械 パソコン アプリ ネット メール 技術 携帯 画面 端末",
 "Mua sắm và dịch vụ":"買い 店員 店舗 ホテル 宿泊 お店 ショッピング 注文 支払 料金 営業 価格",
 "Sinh hoạt và sở thích":"趣味 休日 友達 友人 時間 休み 日常 生活 写真 手作り 最近 練習",
 "Xã hội và quan điểm":"社会 世界 環境 経済 日本 海外 政策 意見 考え 教育 地域 問題 効果 価値 知識",
}

def norm(s):
    return unicodedata.normalize("NFKC", s or "").strip()

def hira(s):
    return "".join(chr(ord(c)-96) if "ァ" <= c <= "ヶ" else c for c in norm(s))

def dump(path, value):
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, separators=(",",":"))
    temp.replace(path)

def load(path):
    return json.loads(path.read_bytes())

def source_lines(root):
    with ZipFile(root/"dialogues-everyday.zip") as archive:
        for path in archive.namelist():
            if not re.search(r"/dialogues/\d+\.json$",path):
                continue
            d=json.loads(archive.read(path))
            scores=d.get("evaluations") or []
            if any(min(s.get("comprehension",0),s.get("satisfaction",0)) < 3 for s in scores):
                continue
            yield "everyday",d["dialogue_id"],[(t["interlocutor_id"],t["text"]) for t in d["utterances"]]
    with ZipFile(root/"dialogues-travel.zip") as archive:
        path=next(p for p in archive.namelist() if p.endswith("/dialogues.json"))
        with archive.open(path) as f: records=json.load(f)
        for d in records.values():
            yield "travel", d["dialogue_id"],[(t["speaker"],t["utterance"]) for t in d["turns"]]

def load_vocab(root):
    with (root/"bunchaway.csv").open(encoding="utf-8-sig",newline="") as f:
        meanings={norm(w): v for w,v in csv.reader(f)}
    lookup=defaultdict(list)
    for level in range(5,0,-1):
        for w in load(root/f"jlpt-n{level}.json"):
            word=w["word"]
            if word in SKIP: continue
            aliases=list(dict.fromkeys([word,*w.get("other_forms",[])]))
            vi=next((meanings[a] for a in aliases if a in meanings),"")
            senses=[re.sub(r"^\s*\d+[.)]\s*","",s).strip().rstrip(".") for s in vi.splitlines() if s.strip()]
            senses=[s for s in senses if s and len(s)<125 and not re.search(r"\((?:Từ cổ|Từ hiếm)|nghĩa bóng tục",s,re.I)]
            if not senses: continue
            entry=dict(word=word,reading=w["reading"],romaji=w["romaji"],senses=senses[:5],level=level)
            for alias in aliases: lookup[norm(alias),hira(w["reading"])].append(entry)
    return lookup


def graded_entries(root):
    """Index by spelling AND reading so 地方・ちほう and 地方・じかた stay distinct."""
    entries = {}
    for level in range(5, 0, -1):
        for entry in load(root / f"jlpt-n{level}.json"):
            entries.setdefault((entry["word"], hira(entry["reading"])), entry)
    return entries

def opens_topic(line):
    if re.search(r"^(そう|なるほど|はい|いえ|いいえ|でも|確かに|私も|僕も|こちらこそ|ですよね|わかり|分かり|ありがとう|本当|それ|すごい|凄い|じゃあ|ああ|いいですね|良いですね|あら|逆に|やっぱり|そっち|あちら|その|わー|えー|へー|おお|まあ|どういう|さすが|あ、)",line):
        return False
    if re.search(r"この|その|そちら|そんな|そうなん|どちらですか|ですかね",line):
        return False
    return bool(re.search(r"[?？]|(?:ですか|ますか|ませんか|でしょうか)[。！!]?$", line))

def compile_catalog(root):
    from fugashi import Tagger
    tag=Tagger()
    lex=load_vocab(root)
    patterns=[line.split("\t") for line in Path(__file__).with_name("japanese_grammar.tsv").read_text(encoding="utf-8").splitlines() if line.strip()]
    grammar=[(meaning,note,re.compile(expr)) for _,meaning,note,expr in patterns]
    @lru_cache(maxsize=32000)
    def analyse(text):
        if not 4<=len(text)<=105 or OMIT.search(text): return None
        tokens=list(tag(text))
        terms=[]
        for i,t in enumerate(tokens):
            pos=POS.get(t.feature.pos1)
            if not pos or t.feature.pos2 in ("固有名詞","数詞","非自立可能") and t.feature.pos1=="名詞":continue
            for key in dict.fromkeys((t.feature.orthBase,t.feature.lemma,t.surface)):
                items=lex.get((key,hira(t.feature.kanaBase)),())
                if len(items)!=1:continue
                w=items[0]
                if w["word"] in SKIP or (len(t.surface)==1 and not re.search(r"[一-龯]",t.surface)):break
                surface=t.surface
                if pos.startswith(("Động","Tính")):
                    for tail in tokens[i+1:i+5]:
                        if tail.feature.pos1!="助動詞" and tail.surface not in ("て","で"):break
                        surface+=tail.surface
                terms.append((w,surface,pos));break
        return terms
    output=[]
    for kind,ident,rows in source_lines(root):
        clean=[(role,norm(line)) for role,line in rows]
        choices=[]
        for start in range(len(clean)-5):
            window=clean[start:start+6]
            if not opens_topic(window[0][1]):continue
            if len(set(r for r,_ in window))!=2 or any(a[0]==b[0] for a,b in zip(window,window[1:])):continue
            lines=[line for _,line in window]
            if len(set(lines))!=6 or len(set("".join(lines)))<32 or sum(map(len,lines))>405:continue
            if all(line.count("。")>=2 for line in lines):continue
            joined=" ".join(lines)
            tags={k:sum(joined.count(key) for key in keys.split()) for k,keys in THEMES.items()}
            theme,score=max(tags.items(),key=lambda x:x[1])
            if score<2: continue
            analyses=[analyse(line) for line in lines]
            if any(x is None for x in analyses):continue
            terms={}
            for index,group in enumerate(analyses,1):
                for w,surface,pos in group:
                    terms.setdefault(w["word"],dict(w,surface=surface,pos=pos,turn=index))
            if len(terms)<7:continue
            pats=[]
            for meaning,note,reg in grammar:
                for index,line in enumerate(lines,1):
                    match=reg.search(line)
                    if match and all(match[0] not in p["form"] and p["form"] not in match[0] for p in pats):
                        pats.append(dict(form=match[0],meaning=meaning,note=note,turn=index));break
            if len(pats)<4:continue
            distinct=len({p["turn"] for p in pats})
            item=dict(kind=kind,id=ident,start=start,lines=lines,words=list(terms.values()),patterns=pats,theme=theme)
            choices.append((min(distinct,4)+min(len(terms),16)*0.2+min(score,6)*0.22, item))
        for _,best in sorted(choices,key=lambda v:-v[0])[:4]:
            output.append(best)
    return output

def level_for(n):
    if n<=300:return 5
    if n<=860:return 4
    if n<=1560:return 3
    if n<=2160:return 2
    return 1

def plan(root, catalog):
    days=course_db._read_course(course_db.course_path(SLUG))["days"]
    alignment_path=root/"existing-alignment.json"
    if not alignment_path.is_file():
        raise RuntimeError(f"Cần chạy check_japanese_alignment.py trước khi chọn ngày: {alignment_path}")
    alignment=load(alignment_path)
    staged={}
    for name in ("japanese_days.json","japanese_scenes.json"):
        path=Path(__file__).with_name(name)
        if path.is_file():staged.update(load(path))
    staged_days=set(staged)
    usage=Counter(); themes=Counter(); sources=set();scripts=set()
    schedule={}
    for d in days:
        for w in d.get("vocab",[]) if d["day"]<=104 or d.get("editorial_scene") else []:
            usage[w["word"]]+=1
    for edit in staged.values():
        for word in edit.get("words",[]):
            if isinstance(word,dict) and word.get("word"):
                usage[word["word"]]+=1
            elif isinstance(word,(list,tuple)) and word and isinstance(word[0],str):
                usage[word[0]]+=1
    # Allocate the scarcer advanced windows first. The lower-level stages have stricter length limits.
    for level in [3,5,2,1,4]:
        numbers=[d["day"] for d in days if d["day"]>=105 and level_for(d["day"])==level
                 and alignment.get(str(d["day"]),{}).get("status")=="unmatched"
                 and str(d["day"]) not in staged_days
                 and not d.get("editorial_scene") and not course_db.alphabet_only(d)]
        candidates=[]
        for x in catalog:
            first=x["lines"][0]
            if first.startswith(("そう", "なるほど", "はい", "いえ", "いいえ", "確かに", "私も", "僕も", "ですよね",
                                 "わかりま", "分かりま", "ありがとう", "本当です", "こちらこそ", "それは", "こんにちは", "ですね")):
                continue
            if re.search(r"(?:[?？]|ですか。|ますか。)$", x["lines"][-1]):
                continue
            content=" ".join(x["lines"])
            if re.search(r"[(（]|[)）]|[wｗ]{2}|[♪☆]|笑[。!！]?$",content):
                continue
            eligible=[w for w in x["words"] if w["level"]>=level]
            anchors=[w["word"] for w in eligible if w["level"]==level]
            if not anchors or len(eligible)<6:continue
            lens=[len(s) for s in x["lines"]]
            if level==5 and (max(lens)>40 or sum(lens)>147):continue
            if level==4 and sum(lens)>282:continue
            if level<=2 and sum(lens)<105:continue
            if level==3 and x["kind"]!="travel" and not re.search("仕事|職場|会社|働|作業|営業|業務|勤務|職業|販売|研修|就職|お客様|相談|手続|打ち合わせ|接客|注文|担当|面接",first):continue
            if level==2 and not re.search("理由|意見|思う|思いま|考え|文化|知識|理解|経験|研究|習慣|違い|意味|感じ|作品|教育|影響|専門|重要|比べ|効果|印象",content):continue
            candidates.append((x,eligible,anchors))
        print("N",level,"eligible excerpts",len(candidates),"unmatched days",len(numbers),flush=True)
        for i,n in enumerate(numbers):
            # Sample at deterministic offsets across the corpus; prefer unseen anchors and themes.
            if not candidates:break
            size=len(candidates); sample=[candidates[(n*317+k*71)%size] for k in range(min(250,size))]
            def score(row):
                x,words,anchors=row
                if (x["kind"],x["id"]) in sources or tuple(x["lines"]) in scripts:return -1000000
                return (4/(1+min(usage[w] for w in anchors))+
                        sum(1/(1+usage[w["word"]]) for w in words)/len(words)+
                        1/(1+themes[level,x["theme"]]/9)+min(len(anchors),3)*0.18)
            best=max(sample,key=score)
            if score(best)<0:best=max(candidates,key=score)
            if score(best)<0:raise RuntimeError(f"N{level} hết đoạn độc lập ở ngày {n}.")
            x,options,anchors=best
            words=sorted(options,key=lambda w:(w["level"]!=level,usage[w["word"]],abs(w["level"]-level),w["turn"]))[:10]
            words.sort(key=lambda w:w["turn"])
            sources.add((x["kind"],x["id"]));scripts.add(tuple(x["lines"]));themes[level,x["theme"]]+=1
            usage.update(w["word"] for w in words)
            schedule[n]=dict(x,words=words,patterns=x["patterns"][:4],level=level)
        print("selected",len(numbers),flush=True)
    return schedule

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources",type=Path,default=DATA)
    ap.add_argument("--rebuild",action="store_true");args=ap.parse_args()
    path=args.sources/"candidates-v1.json.gz"
    if args.rebuild or not path.is_file():
        rows=compile_catalog(args.sources)
        tmp=path.with_suffix(".tmp")
        with gzip.open(tmp,"wt",encoding="utf-8",compresslevel=4) as f:json.dump(rows,f,ensure_ascii=False,separators=(",",":"))
        tmp.replace(path)
    else:
        with gzip.open(path,"rt",encoding="utf-8") as f:rows=json.load(f)
    out=plan(args.sources,rows)
    dump(args.sources/"selected-unmatched-v2.json",out)
    print(len(rows),"candidates;",len(out),"selected;",len({w["word"] for s in out.values() for w in s["words"]}),"distinct headwords")

if __name__=="__main__":main()

