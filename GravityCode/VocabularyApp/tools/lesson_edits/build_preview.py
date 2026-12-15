"""Package the active guided lessons and their corresponding course days for local review."""
import argparse
import json
import os
from pathlib import Path
import sys
from uuid import uuid4
from zipfile import ZIP_DEFLATED, ZipFile

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE))
from ai.media_resolver import is_course_recording
from tools.audit_learning_quality import audit_alignment, course_scene_status, pilot_status

WEB = BASE / "web"
GUIDES = WEB / "lessons"


def payload(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def build(destination, include_scenes=False):
    lessons = json.loads((GUIDES/"pilot.json").read_bytes())
    recordings = json.loads((GUIDES/"audio.json").read_bytes())
    reviews = list(pilot_status(GUIDES))
    if audit_alignment([]) or any(row["errors"] for row in reviews):
        raise ValueError("Lỗi đối chiếu nội dung hoặc học liệu.")
    scenes = list(course_scene_status()) if include_scenes else []
    for scene in scenes:
        if scene["errors"]:
            raise ValueError(scene)
        lessons[scene["slug"]][str(scene["day"])] = None
    files = {WEB/name for name in ("index.html", "dashboard.html", "script.js", "style.css", "lesson.js",
                                   "sw.js", "data-config.js", "zipreader.js", "paths.js")}
    files.update(p for p in (WEB/"icons").iterdir() if p.is_file())
    files.update([WEB/"manifest.json", GUIDES/"pilot.json", GUIDES/"CREDITS.md"])
    extra = {}
    branch = json.loads((WEB/"data"/"index.json").read_bytes())
    extra["web/data/index.json"] = {"languages": list(lessons), "names": {s:branch["names"][s] for s in lessons}}
    audio = {}
    for slug, guides in lessons.items():
        directory = WEB/"data"/slug
        nums = {int(n) for n in guides}
        index = json.loads((directory/"index.json").read_bytes())
        index["days"] = [d for d in index["days"] if d["day"] in nums]
        index["total_days"] = len(index["days"])
        months = {d["month"] for d in index["days"]}
        index["months"] = [m for m in index["months"] if m["key"] in months]
        extra[f"web/data/{slug}/index.json"] = index
        vocabs = json.loads((WEB/"data"/(slug+".json")).read_bytes())["vocabularies"]
        dates = {f"Day {n}" for n in nums}
        extra[f"web/data/{slug}.json"] = {"vocabularies": [v for v in vocabs if v["date_tag"] in dates]}
        for n, guide in guides.items():
            if guide:
                key = guide["id"]
                audio[key] = recordings[key]
                files.add(GUIDES/"media"/(key+".webp"))
                for pair in audio[key]:
                    files.update(GUIDES/clip["file"] for clip in pair.values())
            path = directory/"day"/f"{int(n):04d}.json"
            files.add(path)
            day = json.loads(path.read_bytes())
            media_rows = list(day["vocab"]) + [t for dlg in day["dialogue"] for t in dlg["turns"]]
            for row in media_rows:
                files.update(WEB/ref for ref in row.values() if is_course_recording(ref))
    extra["web/lessons/audio.json"] = audio
    extra["doi-chieu-tu-va-luot-noi.json"] = json.loads((Path(__file__).with_name("dialogue_targets.json")).read_bytes())
    extra["phien-ban.json"] = [{k: row[k] for k in ("id", "fingerprint", "reviewed")} for row in reviews]
    instructions = """# Học thử các bài giao tiếp tiếng Anh và tiếng Nhật

Giải nén ZIP. Mở terminal ở thư mục chứa hướng dẫn này và chạy lệnh

```powershell
python -m http.server 4721 --bind 127.0.0.1 --directory web
```

Mở http://127.0.0.1:4721/?mode=static&lang=ti%E1%BA%BFng_nh%E1%BA%ADt&day=10 để học ngày 10 tiếng Nhật. Chọn Từ vựng để nghe từng từ. Trong Hội thoại, chọn Nghe cả đoạn để nghe hai vai hoặc Hội thoại gốc của ngày để mở phần giao tiếp của giáo trình.

Để dùng ngoại tuyến, bấm Tải bài để học offline và đợi thông báo tải xong rồi mở lại cùng địa chỉ. Ngày Nhật 4, 8, 9, 10, 15, 16, 22, 24 và 25 có sẵn âm từ vựng, nghĩa, lời thoại gốc và bản dịch. Một số tài liệu giáo trình ngày khác dùng gói media công khai khi có mạng. Hồ sơ học được lưu trong trình duyệt. Trạng thái duyệt từng bài nằm trong phien-ban.json.
"""
    if scenes:
        extra["danh-muc-bai-bien-tap.json"] = scenes
        instructions += ("\n## Các ngày vừa biên tập\n\n"
                         "Mỗi liên kết mở hội thoại của ngày trong giáo trình. Chọn Từ vựng để nghe từ và nghĩa, "
                         "hoặc Ngữ pháp để xem mẫu câu. Gói chứa tệp âm thanh của cả hai vai và bản dịch "
                         "cho tất cả các ngày bên dưới. Các nút mũi tên chuyển giữa những ngày có trong gói.\n\n")
        from urllib.parse import quote
        for scene in scenes:
            slug, n = scene["slug"], scene["day"]
            url = f"http://127.0.0.1:4721/?mode=static&lang={quote(slug)}&day={n}"
            instructions += f"- [{slug.replace('_',' ').capitalize()} {n} · {scene['title']}]({url})\n"
    staged = destination.with_name(destination.name + "." + uuid4().hex + ".tmp")
    try:
        with ZipFile(staged, "w", ZIP_DEFLATED) as archive:
            for path in sorted(files):
                archive.write(path, path.relative_to(BASE).as_posix())
            for name, item in extra.items():
                archive.writestr(name, payload(item))
            archive.writestr("HUONG_DAN.md", instructions.encode("utf-8"))
        with ZipFile(staged) as archive:
            if archive.testzip() is not None:
                raise ValueError("Gói học lỗi CRC.")
        os.replace(staged, destination)
    finally:
        staged.unlink(missing_ok=True)
    print(f"{destination}: {len(reviews)+len(scenes)} bài, {destination.stat().st_size:,} byte")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--include-scenes", action="store_true")
    args = parser.parse_args()
    build(args.destination, args.include_scenes)
