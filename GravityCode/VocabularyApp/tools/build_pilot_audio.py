"""Build recordings for the guided lessons. Reuse unchanged utterances."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import wave
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1] / "web" / "lessons"
VOICES = {
    "tiếng_anh": ("enUS_Zira", "enUS_David"),
    "tiếng_nhật": ("jaJP_Haruka", "jaJP_Ichiro"),
}


def publish_file(source, destination):
    sibling = destination.with_name(destination.name + "." + uuid4().hex + ".tmp")
    try:
        shutil.copyfile(source, sibling)
        os.replace(sibling, destination)
    finally:
        sibling.unlink(missing_ok=True)


def synthesize(text, voice, output, temp, piper, model, local_voice=None):
    if voice == "vi_VN-vais1000-medium":
        raw = temp / "voice.wav"
        if local_voice:
            with wave.open(str(raw), "wb") as wav:
                local_voice.synthesize_wav(text, wav)
        else:
            subprocess.run([piper, "--model", model, "--output_file", str(raw)],
                           input=text.encode("utf-8"), check=True, timeout=90)
    else:
        import win32com.client as com
        token = com.Dispatch("SAPI.SpObjectToken")
        token.SetId("HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech_OneCore\\Voices\\Tokens\\MSTTS_V110_" + voice + "M")
        speaker = com.Dispatch("SAPI.SpVoice")
        speaker.Voice = token
        raw = temp / "voice.wav"
        stream = com.Dispatch("SAPI.SpFileStream")
        stream.Open(str(raw), 3, False)
        try:
            speaker.AudioOutputStream = stream
            speaker.Speak(text)
        finally:
            stream.Close()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw),
                    "-af", "loudnorm=I=-18:TP=-1.5:LRA=9", "-ar", "24000",
                    "-ac", "1", "-b:a", "48k", str(temp / "clip.mp3")], check=True)
    publish_file(temp / "clip.mp3", output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--piper", help="Đường dẫn đến Piper chạy cục bộ")
    parser.add_argument("--vi-model", help="Mô hình vi_VN-vais1000-medium.onnx")
    parser.add_argument("--catalog", type=Path, default=ROOT / "pilot.json", help="Bản nháp cần dựng trước khi đưa vào ứng dụng")
    args = parser.parse_args()
    (ROOT / "media").mkdir(exist_ok=True)
    lessons = json.loads(args.catalog.read_text(encoding="utf-8"))
    local_voice = None
    index_path = ROOT / "audio.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {}
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        temp = Path(folder)
        for lang, days in lessons.items():
            for lesson in days.values():
                clips = []
                for turn in lesson["turns"]:
                    clip = {}
                    for field, voice in (("line_target", VOICES[lang][lesson["roles"].index(turn["speaker"])]),
                                         ("line_vi", "vi_VN-vais1000-medium")):
                        text = turn[field]
                        signature = hashlib.sha256((voice + "\n" + text).encode()).hexdigest()[:16]
                        name = "media/" + signature + ".mp3"
                        path = ROOT / name
                        if not path.is_file():
                            if field == "line_vi" and not args.vi_model:
                                raise SystemExit(f"{lesson['id']}: cần --vi-model để tạo âm tiếng Việt còn thiếu")
                            if field == "line_vi" and local_voice is None and not args.piper:
                                try:
                                    from piper_tts import PiperVoice
                                except ImportError:
                                    args.piper = "piper"
                                else:
                                    local_voice = PiperVoice.load(args.vi_model)
                            synthesize(text, voice, path, temp, args.piper, args.vi_model, local_voice)
                        clip[field] = {"text": text, "speaker": turn["speaker"], "voice": voice, "file": name}
                    clips.append(clip)
                index[lesson["id"]] = clips
                staged = temp / "audio.json"
                staged.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                publish_file(staged, index_path)
                print(lesson["id"], len(clips), flush=True)


if __name__ == "__main__":
    main()
