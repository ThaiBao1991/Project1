"""Native Windows view of the same lessons and clips used by the PWA."""
import json
from pathlib import Path
import subprocess
import tempfile
from datetime import datetime

import customtkinter as ctk
from PIL import Image

from ai import course_db
from ai.paths import canonical_slug
from database import review_store

ROOT = Path(__file__).resolve().parents[1] / "web" / "lessons"


def get_lesson(language, day):
    slug = canonical_slug(language)
    if slug not in ("tiếng_anh", "tiếng_nhật") or not 1 <= day <= 30:
        return None
    try:
        return json.loads((ROOT / "pilot.json").read_bytes()).get(slug, {}).get(str(day))
    except (OSError, ValueError):
        return None


def get_recordings(lesson):
    """Only offer the recorded lesson when its local media matches the script."""
    try:
        key = lesson["id"]
        clips = json.loads((ROOT / "audio.json").read_bytes())[key]
        if not (ROOT / "media" / (key + ".webp")).is_file() or not lesson["turns"]:
            return []
        for turn, pair in zip(lesson["turns"], clips, strict=True):
            for field in ("line_target", "line_vi"):
                clip = pair[field]
                if (clip["text"] != turn[field] or clip["speaker"] != turn["speaker"]
                        or not (ROOT / clip["file"]).is_file()):
                    return []
        return clips
    except (KeyError, TypeError, OSError, ValueError):
        return []


class PilotDialog(ctk.CTkToplevel):
    def __init__(self, parent, language, lesson, on_close, *, clips=None, open_reference=None):
        super().__init__(parent)
        self.title(lesson["title"])
        self.geometry("780x720")
        self.minsize(440, 420)
        self.language, self.lesson = language, lesson
        self.on_close = on_close
        self.clips = clips if clips is not None else get_recordings(lesson)
        self.open_reference = open_reference
        self.progress_key = lesson.get("quiz_revision") or lesson["id"]
        self.state_data = course_db.get_progress(language).get("guided", {}).get(self.progress_key, {}).copy()
        self.answers = self.state_data.setdefault("answers", {})
        self.step = self.state_data.get("step", 0)
        self.temp = tempfile.TemporaryDirectory()
        self.channel = self.timer = self.converter = self.reply = None
        self.converting_to = None
        self.rate = ctk.StringVar(value="1×")
        self.role = ctk.StringVar(value="Nghe hai vai")
        self.words_visible = ctk.BooleanVar(value=False)
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.transient(parent.winfo_toplevel())
        self.body = ctk.CTkScrollableFrame(self)
        self.body.pack(fill="both", expand=True, padx=12, pady=12)
        with Image.open(ROOT / "media" / (lesson["id"] + ".webp")) as src:
            self.scene = ctk.CTkImage(light_image=src.copy(), size=(345, 230))
        self.render()
        self.after(100, self.focus_set)

    def save(self):
        with course_db._WRITE_LOCK:
            p = course_db.get_progress(self.language)
            p.setdefault("guided", {})[self.progress_key] = self.state_data
            p["last_day"] = self.lesson["day"]
            course_db.save_progress(self.language, p)

    def stop(self):
        if self.timer:
            self.after_cancel(self.timer)
        if self.channel:
            self.channel.stop()
        if self.converter and self.converter.poll() is None:
            self.converter.kill()
            self.converter.wait()
            if self.converting_to:
                self.converting_to.unlink(missing_ok=True)
        self.converting_to = None
        self.channel = self.timer = self.converter = self.reply = None

    def close(self):
        self.stop()
        self.temp.cleanup()
        self.destroy()
        self.on_close()

    def label(self, text, parent=None, size=15):
        label = ctk.CTkLabel(parent or self.body, text=text, wraplength=410,
                             justify="left", anchor="w", font=("", size))
        label.pack(fill="x", padx=10, pady=4)
        return label

    def button(self, text, fn, parent=None):
        b = ctk.CTkButton(parent or self.body, text=text, command=fn, width=100)
        b.pack(side="left" if parent else "top", padx=4, pady=4)
        return b

    def row(self):
        frame = ctk.CTkFrame(self.body, fg_color="transparent")
        frame.pack(fill="x", padx=5, pady=2)
        return frame

    def go(self, step):
        self.stop()
        self.step = self.state_data["step"] = step
        self.save()
        self.render()

    def render(self):
        for widget in self.body.winfo_children():
            widget.destroy()
        self.label(self.lesson["title"], size=23)
        self.label(self.lesson["learning_goal"])
        if self.open_reference:
            links = self.row()
            for mode, name in (("full", "Tất cả"), ("vocab", "Từ vựng"), ("grammar", "Ngữ pháp")):
                self.button(name, lambda m=mode: self.open_reference(m), links)
        nav = self.row()
        for i, name in enumerate(("Nghe và nói", "Cụm từ", "Tự kiểm tra")):
            b = self.button(name, lambda n=i: self.go(n), nav)
            if i == self.step:
                b.configure(state="disabled")
        self.status_text = self.label("")
        if self.step == 2:
            self.render_quiz()
        elif self.step == 1:
            for item in self.lesson["focus"]:
                self.label(f"{item['word']}   {item['reading']}\n{item['meaning']}")
            self.button("Luyện trả lời", lambda: self.go(2))
        else:
            ctk.CTkLabel(self.body, image=self.scene, text="").pack(pady=5)
            bar = self.row()
            self.button("Nghe cả đoạn", self.play_all, bar)
            self.button("Dừng", self.stop, bar)
            ctk.CTkOptionMenu(bar, width=75, values=["0.75×", "1×", "1.25×"], variable=self.rate).pack(side="left")
            roles = self.row()
            ctk.CTkOptionMenu(roles, variable=self.role, values=["Nghe hai vai", *self.lesson["roles"]],
                              command=lambda _: self.play_all()).pack(side="left", padx=4)
            self.button("Nghe câu mẫu", self.model_reply, roles)
            ctk.CTkCheckBox(self.body, text="Lời thoại và bản dịch", variable=self.words_visible,
                            command=lambda: self.go(0)).pack(anchor="w", padx=12, pady=8)
            if self.words_visible.get():
                for i, t in enumerate(self.lesson["turns"]):
                    self.label(f"{t['speaker']} · {t['line_target']}\n{t['line_vi']}")
                    row = self.row()
                    self.button("Nghe câu", lambda n=i: self.single(n, "line_target"), row)
                    self.button("Nghe bản dịch", lambda n=i: self.single(n, "line_vi"), row)
        if self.open_reference:
            self.button("Hội thoại gốc của ngày", lambda: self.open_reference("dialogue"))

    def play_all(self):
        self.stop()
        self.play_next(0)

    def play_next(self, i):
        if i == len(self.lesson["turns"]):
            self.status_text.configure(text="Đã nghe hết hội thoại.")
            return
        speaker = self.lesson["turns"][i]["speaker"]
        if self.role.get() == speaker:
            self.reply = i
            self.status_text.configure(text="Đến lượt bạn. Trả lời rồi bấm Nghe câu mẫu.")
            return
        self.play(i, "line_target", lambda: self.play_next(i + 1))

    def model_reply(self):
        if self.reply is not None:
            i, self.reply = self.reply, None
            self.play(i, "line_target", lambda: self.play_next(i + 1))

    def single(self, i, field):
        self.stop()
        self.play(i, field, lambda: self.status_text.configure(text="Đã phát xong."))

    def play(self, i, field, finished):
        clip = self.clips[i].get(field, {}) if i < len(self.clips) else {}
        t = self.lesson["turns"][i]
        if clip.get("text") != t[field] or clip.get("speaker") != t["speaker"]:
            self.status_text.configure(text="Lượt này đang chờ cập nhật âm thanh.")
            return
        self.status_text.configure(text=f"{i+1}/{len(self.clips)} · {t['speaker']}")
        path = ROOT / clip["file"]
        rate = self.rate.get().removesuffix("×")
        def start_sound(source):
            try:
                import pygame
                if not pygame.mixer.get_init():
                    pygame.mixer.init()
                self.channel = pygame.mixer.Sound(str(source)).play()
                if self.channel is None:
                    raise RuntimeError("Thiết bị âm thanh đang bận")
            except Exception as exc:
                self.status_text.configure(text=f"Không phát được âm thanh · {exc}")
                return
            def poll():
                self.timer = None
                if self.channel and self.channel.get_busy():
                    self.timer = self.after(80, poll)
                else:
                    finished()
            poll()
        if rate == "1":
            start_sound(path)
            return
        dest = Path(self.temp.name) / f"{path.stem}-{rate}.wav"
        if dest.is_file():
            start_sound(dest)
            return
        try:
            self.converting_to = dest
            self.converter = subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-y","-i",str(path),
                                              "-af",f"atempo={rate}",str(dest)],
                                             creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except OSError:
            self.status_text.configure(text="Tốc độ này cần FFmpeg. Chọn 1× để nghe.")
            return
        def converted():
            self.timer = None
            if self.converter.poll() is None:
                self.timer = self.after(50, converted)
            elif self.converter.returncode == 0:
                start_sound(dest)
            else:
                dest.unlink(missing_ok=True)
                self.status_text.configure(text="Không đổi được tốc độ. Hãy chọn 1×.")
        converted()

    def render_quiz(self):
        submitted = self.state_data.get("submitted")
        for i, q in enumerate(self.lesson["quiz"]):
            self.label(f"{i+1}. {q['question']}")
            if "listen_turn" in q:
                self.button("Nghe câu hỏi", lambda n=q["listen_turn"]: self.single(n, "line_target"))
            key = q["item_id"]
            var = ctk.IntVar(value=self.answers.get(key, -1))
            for oi, option in enumerate(q["options"]):
                ctk.CTkRadioButton(self.body, text=option, variable=var, value=oi,
                    state="disabled" if submitted else "normal",
                    command=lambda k=key,v=var: self.choose(k,v.get())).pack(anchor="w",padx=16,pady=3)
            if submitted and self.answers.get(key) != q["answer_index"]:
                self.label("Đáp án đúng · " + q["options"][q["answer_index"]])
        if submitted:
            score = self.state_data["score"]
            self.status_text.configure(text=f"{'Đã hoàn thành' if score >= 80 else 'Cần luyện lại'} · {score//20}/5")
            self.button("Làm lại", self.retry)
        else:
            self.button("Nộp bài", self.submit)

    def choose(self, key, choice):
        self.answers[key] = choice
        self.save()

    def retry(self):
        self.answers.clear()
        self.state_data["submitted"] = False
        self.go(2)

    def submit(self):
        qs = self.lesson["quiz"]
        if self.state_data.get("submitted"):
            return
        if any(q["item_id"] not in self.answers for q in qs):
            self.status_text.configure(text="Hãy trả lời đủ 5 câu trước khi nộp.")
            return
        wrong = [q for q in qs if self.answers[q["item_id"]] != q["answer_index"]]
        score = 100 * (len(qs) - len(wrong)) // len(qs)
        review_store.enqueue_questions(self.language, [
            dict(q, day=self.lesson["day"], listen_text=self.lesson["turns"][q["listen_turn"]]["line_target"],
                 clip=self.clips[q["listen_turn"]]["line_target"]["file"]) if "listen_turn" in q
            else dict(q, day=self.lesson["day"])
            for q in wrong])
        self.state_data.update(submitted=True, score=score)
        self.state_data.setdefault("attempts", []).append({"at":datetime.now().isoformat(), "score":score,
                                                         "wrong":[q["item_id"] for q in wrong]})
        course_db.mark_day_completed(self.language, self.lesson["day"], score)
        self.save()
        self.render()
