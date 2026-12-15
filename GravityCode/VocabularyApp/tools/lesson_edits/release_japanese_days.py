"""Release selected verified Japanese course days without replacing the other courses.

Audio goes to VocabularyData first. The Pages update fast-forwards the current
published branch after the new audio commit exists. --publish enables both pushes.
"""
import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import quote
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/"tools"))
from ai.media_resolver import course_media_refs, is_course_recording
from ai import course_db
from tools.build_pilot_audio import VOICES
from tools.deploy_pages import _push_env, _token
from tools.audit_learning_quality import pilot_status
from mutagen.mp3 import MP3

SLUG="tiếng_nhật"
WEB=ROOT/"web"
MEDIA_REPO="ThaiBao1991/VocabularyData"
PAGES_REPO="ThaiBao1991/Project1"
def compact(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(",",":")).encode()

def read(path):
    return json.loads(path.read_bytes())

class ReleaseTree:
    def __init__(self,root,repo,branch,env):
        self.root=root
        self.repo=repo
        self.branch=branch
        self.env=dict(env,GIT_INDEX_FILE=str(root/"release.index"),GIT_CONFIG_NOSYSTEM="1")
        subprocess.run(["git","clone","--quiet","--bare","--depth","1","--single-branch","--branch",branch,
                        "--filter=blob:none","https://github.com/"+repo+".git",str(root)],env=env,check=True,timeout=420)
        self.parent=self.git("rev-parse","HEAD").decode().strip()
        self.git("read-tree",self.parent)
        self.files={}
    def git(self,*args,input=None):
        return subprocess.run(["git","-C",str(self.root),*args],input=input,env=self.env,
                              stdout=subprocess.PIPE,check=True,timeout=720).stdout
    def read_json(self,path,default=None):
        if default is not None and not self.git("ls-tree","HEAD","--",path):
            return default
        return json.loads(self.git("show",self.parent+":"+path))
    def stage(self,files):
        if not files:return
        entries=list(files.items())
        paths="\n".join(str(Path(p).resolve()) for _,p in entries)+"\n"
        hashes=self.git("hash-object","-w","--no-filters","--stdin-paths",input=paths.encode()).decode().splitlines()
        if len(hashes)!=len(entries):raise RuntimeError("Git chưa lưu đủ tệp")
        changes=b"".join(("100644 "+oid+"\t"+name).encode()+b"\0" for (name,_),oid in zip(entries,hashes))
        self.git("update-index","-z","--index-info",input=changes)
    def finish(self,message,push):
        # Unchanged public media are promised blobs in this filtered clone. Checking
        # their local existence here would download every old recording and ZIP.
        tree=self.git("write-tree","--missing-ok").decode().strip()
        original=self.git("rev-parse","HEAD^{tree}").decode().strip()
        if tree==original:return self.parent
        head=self.git("-c","user.name=Thai Bao","-c","user.email=thaibao1991dn@gmail.com",
                      "commit-tree",tree,"-p",self.parent,"-m",message).decode().strip()
        delta=self.git("diff-tree","--no-renames","--no-commit-id","--name-status","-r","-z",self.parent,head).split(b"\0")
        if b"D" in delta[::2]:raise RuntimeError("Có tệp bị xóa trong bản cập nhật")
        if push:self.git("push","--quiet","origin",head+":refs/heads/"+self.branch)
        print(self.repo,self.branch,len(delta)//2,"files",head,"published" if push else "dry run",flush=True)
        return head

def export_days(numbers):
    files={};audio={}
    local = {day["day"]: day for day in course_db._read_course(course_db.course_path(SLUG))["days"]}
    for n in numbers:
        key=f"data/{SLUG}/day/{n:04}.json"
        src=WEB/key
        d=read(src)
        if d.get("day") != n or {k:v for k,v in d.items() if k != "media_map"} != local[n]:
            raise ValueError(f"Giáo trình và bản web khác nhau ở ngày {n}")
        voices = VOICES[SLUG]
        clips = [(v["audio_ref"], v["reading"], voices[0]) for v in d["vocab"]]
        clips += [(v["meaning_audio_ref"], v["meaning_vi"], "vi_VN-vais1000-medium") for v in d["vocab"]]
        for dialog in d["dialogue"]:
            for i, turn in enumerate(dialog["turns"]):
                clips.extend([(turn["audio_ref"], turn["line_target"], voices[i % 2]),
                              (turn["vi_audio_ref"], turn["line_vi"], "vi_VN-vais1000-medium")])
        for ref, text, voice in clips:
            digest = hashlib.sha256((voice + "\n" + text).encode()).hexdigest()[:16]
            if ref != f"course-audio/{digest}.mp3":
                raise ValueError(f"Ngày {n} có bản thu lệch lời: {ref}")
        for ref in course_media_refs(d):
            if not is_course_recording(ref):continue
            path=WEB/ref
            if not path.is_file() or MP3(path).info.length<=0:raise ValueError(ref)
            audio["course-audio/"+path.name[:2]+"/"+path.name]=path
        files[key]=src
    return files,audio

def run(numbers,publish):
    token=_token() if publish else None
    if publish and not token:raise SystemExit("Thiếu thông tin xác thực để cập nhật GitHub.")
    env=_push_env(token) if token else dict(os.environ,GIT_TERMINAL_PROMPT="0")
    with tempfile.TemporaryDirectory(prefix="vocab_japanese_release_") as tmp:
        root=Path(tmp);stage=root/"files";stage.mkdir()
        pages=ReleaseTree(root/"pages",PAGES_REPO,"gh-pages",env)
        files,audio=export_days(numbers)
        if not audio:raise ValueError("Không có bản thu trong đợt phát hành")
        def put(path,value):
            dest=stage/path;dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(compact(value));files[path]=dest
        index_name=f"data/{SLUG}/index.json"
        index=pages.read_json(index_name)
        local={d["day"]:d for d in read(WEB/index_name)["days"]}
        if {d["day"] for d in index["days"]}!=set(local) or len(local)!=2520:raise ValueError("Chỉ mục ngày lệch")
        index["days"]=[local[d["day"]] if d["day"] in numbers else d for d in index["days"]]
        put(index_name,index)
        cards_name=f"data/{SLUG}.json"
        cards=pages.read_json(cards_name)
        changed={f"Day {n}" for n in numbers}
        by_date=defaultdict(list)
        for v in read(WEB/cards_name)["vocabularies"]:
            if v["date_tag"] in changed:by_date[v["date_tag"]].append(v)
        if set(by_date)!=changed:raise ValueError("Thiếu danh sách thẻ từ")
        old=cards["vocabularies"]
        keep=defaultdict(list)
        for row in old:keep[row["date_tag"]].append(row)
        keep.update(by_date)
        cards["vocabularies"]=[v for group in keep.values() for v in group]
        put(cards_name,cards)
        for name in ("index.html","script.js","data-config.js","lesson.js","style.css","sw.js","paths.js","zipreader.js"):
            files[name]=WEB/name
        # Keep existing public guides and include only signed Japanese guides.
        pilot=pages.read_json("lessons/pilot.json",{})
        clips=pages.read_json("lessons/audio.json",{})
        catalog=read(WEB/"lessons/pilot.json")
        audio_catalog=read(WEB/"lessons/audio.json")
        for info in pilot_status(WEB/"lessons"):
            if info["slug"]!=SLUG or not info["reviewed"] or info["errors"]:continue
            n=str(info["day"]);key=info["id"];pilot.setdefault(SLUG,{})[n]=catalog[SLUG][n]
            clips[key]=audio_catalog[key]
            for f in ["media/"+key+".webp"]+[c["file"] for turn in clips[key] for c in turn.values()]:
                files["lessons/"+f]=WEB/"lessons"/f
        put("lessons/pilot.json",pilot);put("lessons/audio.json",clips)
        files["lessons/CREDITS.md"]=WEB/"lessons/CREDITS.md"
        media=ReleaseTree(root/"audio",MEDIA_REPO,"main",env)
        media.stage(audio)
        media_sha=media.finish("Japanese course recordings for "+str(len(numbers))+" edited days",publish)
        # Check representative released bytes before making any new day reference them.
        if publish:
            paths=sorted(audio);base="https://raw.githubusercontent.com/"+MEDIA_REPO+"/"+media_sha+"/"
            for name in dict.fromkeys([paths[0],paths[len(paths)//2],paths[-1]]):
                with urlopen(base+name,timeout=35) as r:actual=r.read()
                if hashlib.sha256(actual).digest()!=hashlib.sha256(audio[name].read_bytes()).digest():raise ValueError(name)
        pages.stage(files)
        return pages.finish("Publish Japanese course days and hear both dialogue roles online",publish)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--publish",action="store_true")
    parser.add_argument("--days",type=int,nargs="+")
    parser.add_argument("--edited",action="store_true")
    args=parser.parse_args()
    numbers=set(args.days or ())
    if args.edited:
        for name in ("japanese_scenes.json","japanese_days.json"):
            numbers.update(map(int,read(Path(__file__).with_name(name))))
    if not numbers or min(numbers)<1 or max(numbers)>2520:parser.error("Chọn ngày hợp lệ")
    print(run(numbers,args.publish))

if __name__=="__main__":main()

