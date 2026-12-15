# -*- coding: utf-8 -*-
"""Test 3 nút chế độ KHÔNG CẦN GUI: _render_lesson_text lọc section theo _study_mode.

Chạy:  python tools/test_3mode.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

COURSE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "data", "ai_courses", "tiếng_nhật", "course.json")

# FIX 2026-11-12 (Gói 2): test phải ổn định, KHÔNG phụ thuộc data thật đang
# được sinh dần. Trước đây test đọc course của 1 khóa cụ thể: nếu khóa đó
# chưa có hội thoại (đang trong lúc sinh dần) ⇒ 3 FAIL vì lý do KHÔNG liên
# quan code. Nay: dựng lesson MẪU (vocab + grammar + hội thoại) — kiểm chứng
# đúng hành vi GUI; nếu muốn test với data thật thì đặt VOCAB_TEST_REAL=1.
_COURSES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "data", "ai_courses")


def _sample_lesson():
    return {
        "day": 1, "title": "Bài 1", "phase": "P", "level": "L", "topic": "T",
        "vocab": [{"word": "猫", "pronunciation": "neko", "meaning_vi": "mèo"}],
        "sentence_patterns": [{"pattern": "〜ています", "meaning_vi": "đang ..."}],
        "common_sentences": [{"sentence": "猫です", "meaning_vi": "là mèo"}],
        "grammar": [{"title": "Động từ", "explanation": "…", "examples": []}],
        "dialogue": [{"title": "T", "situation": "S", "level_tag": "A1",
                      "turns": [{"speaker": "A", "line_target": "猫です"},
                                {"speaker": "B", "line_target": "犬です"}]}],
        "quiz": {"vocab": [], "pattern": [], "common": [], "grammar": [], "mixed": []},
    }


def _pick_lesson():
    """Lesson có hội thoại từ data thật (nếu có), không thì dùng mẫu."""
    if os.environ.get("VOCAB_TEST_REAL") == "1" and os.path.isfile(COURSE):
        try:
            c = json.load(open(COURSE, encoding="utf-8"))
            for d in c.get("days") or []:
                if (d.get("dialogue") or []) and (d.get("vocab") or []):
                    return d
        except Exception:
            pass
    for name in sorted(os.listdir(_COURSES_DIR)):
        p = os.path.join(_COURSES_DIR, name, "course.json")
        if not os.path.isfile(p):
            continue
        try:
            c = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        for d in c.get("days") or []:
            if (d.get("dialogue") or []) and (d.get("vocab") or []):
                return d
    return _sample_lesson()


class _Stub:
    """Mô phỏng StudyTab — chỉ có phần render text (không tạo widget Tk)."""
    _study_mode = "full"
    _course = None

    def _media_index(self):
        return {}

    def _media_file(self, media_index, ref):
        return ""

    def _set_lesson_text(self, content):
        self.out = content


def render(lesson, mode):
    from VocabApp import StudyTab
    s = _Stub()
    s._study_mode = mode
    StudyTab._render_lesson_text(s, lesson)
    return s.out


def check_guided_navigation(ck):
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from types import SimpleNamespace
    from unittest.mock import Mock, patch
    from ai import study_pilot
    from VocabApp import StudyTab

    lesson = study_pilot.get_lesson("tiếng_nhật", 22)
    clips = study_pilot.get_recordings(lesson)
    ck("Nhật 22 có bản thu khớp sáu lượt", len(clips) == len(lesson["turns"]) == 6)
    tab = SimpleNamespace(app=SimpleNamespace(current_language="tiếng_nhật"),
                          _selected_day_num=lambda: 22, _stop_play_seq=Mock(),
                          _update_day_status=Mock(), _load_mode=Mock())
    with patch.object(study_pilot, "PilotDialog") as dialog, patch("VocabApp.stop_audio"):
        window = dialog.return_value
        window.language, window.lesson = tab.app.current_language, lesson
        ck("Hội thoại chọn đúng bài có bản thu", StudyTab._show_guided_lesson(tab, 22))
        ck("Mở lại cùng ngày dùng cùng cửa sổ",
           StudyTab._show_guided_lesson(tab, 22) and dialog.call_count == 1)
        dialog.call_args.kwargs["open_reference"]("dialogue")
        ck("Hội thoại gốc trở về đúng ngày", tab._load_mode.call_args.kwargs == {"day":22, "reference":True}
           and tab._load_mode.call_args.args == ("dialogue",))

    ck("Ngày 31 dùng giáo trình", study_pilot.get_lesson("tiếng_nhật", 31) is None)
    with TemporaryDirectory() as tmp, patch.object(study_pilot, "ROOT", Path(tmp)):
        ck("Thiếu danh mục vẫn mở được giáo trình", study_pilot.get_lesson("tiếng_nhật", 22) is None)
        ck("Thiếu bản thu dùng hội thoại gốc", study_pilot.get_recordings(lesson) == [])


def main():
    lesson = _pick_lesson()
    if not lesson:
        print("[SKIP] Không có lesson nào để test")
        return 0
    fails = []
    total = [0]

    def ck(name, cond):
        total[0] += 1
        print(("PASS " if cond else "FAIL ") + name)
        if not cond:
            fails.append(name)

    check_guided_navigation(ck)
    alphabet = {"day":32, "alphabet":{"title":"Hiragana", "rows":[{"kana":"あ", "romaji":"a"}]}}
    ck("Bài chỉ học chữ hiện ký tự và cách đọc", "あ · a" in render(alphabet, "full"))
    ck("Bảng chữ hiện trong Từ vựng", "あ · a" in render(alphabet, "vocab"))
    ck("Bảng chữ không lẫn vào Ngữ pháp", "あ · a" not in render(alphabet, "grammar"))
    stale = dict(alphabet, dialogue=[{"turns": [{"line_target": "古い会話"}]}])
    ck("Ngày thuần chữ bỏ đoạn cũ khi chọn Hội thoại", "あ · a" in render(stale, "dialogue")
       and "古い会話" not in render(stale, "full"))
    full = render(lesson, "full")
    ck("full có TỪ VỰNG", "TỪ VỰNG CHUYÊN SÂU" in full)
    ck("full có MẪU CÂU", "CÁCH DÙNG CÂU" in full)
    ck("full có NGỮ PHÁP", "📐 NGỮ PHÁP" in full)
    ck("full có HỘI THOẠI", "HỘI THOẠI (ROLEPLAY)" in full)
    ck("full không có banner lọc", "nội dung đã lọc" not in full)

    voc = render(lesson, "vocab")
    ck("vocab có TỪ VỰNG", "TỪ VỰNG CHUYÊN SÂU" in voc)
    ck("vocab KHÔNG có ngữ pháp", "📐 NGỮ PHÁP" not in voc)
    ck("vocab KHÔNG có hội thoại", "HỘI THOẠI (ROLEPLAY)" not in voc)
    ck("vocab có banner", "CHẾ ĐỘ TỪ VỰNG" in voc)

    gra = render(lesson, "grammar")
    ck("grammar có MẪU CÂU", "CÁCH DÙNG CÂU" in gra)
    ck("grammar có NGỮ PHÁP", "📐 NGỮ PHÁP" in gra)
    ck("grammar KHÔNG có từ vựng", "TỪ VỰNG CHUYÊN SÂU" not in gra)
    ck("grammar KHÔNG có hội thoại", "HỘI THOẠI (ROLEPLAY)" not in gra)

    dlg = render(lesson, "dialogue")
    ck("dialogue có HỘI THOẠI", "HỘI THOẠI (ROLEPLAY)" in dlg)
    ck("dialogue KHÔNG có từ vựng", "TỪ VỰNG CHUYÊN SÂU" not in dlg)
    ck("dialogue KHÔNG có ngữ pháp", "📐 NGỮ PHÁP" not in dlg)

    # Panel hội thoại: số lượt = tổng turns của các dialogue
    turns = []
    for d in (lesson.get("dialogue") or []):
        for t in (d.get("turns") or []):
            if str(t.get("line_target") or "").strip():
                turns.append(t)
    ck(f"panel hội thoại có {len(turns)} lượt (>0)", len(turns) > 0)

    # Method GUI tồn tại
    from VocabApp import StudyTab
    for m in ("_load_mode", "_sync_dlg_panel", "_dlg_play_turn",
              "_dlg_play_all", "_dlg_move", "_dlg_stop", "_dlg_step"):
        ck(f"StudyTab.{m} tồn tại", hasattr(StudyTab, m))

    # ── Panel chọn được (📚10 dòng · 📖 ngữ pháp click → chi tiết) ──────────
    for m in ("_render_vocab_panel", "_render_vocab_rows", "_render_grammar_rows",
              "_open_grammar_dialog", "_media_ring"):
        ck(f"StudyTab.{m} tồn tại", hasattr(StudyTab, m))

    from VocabApp import GrammarDetailDialog
    for m in ("_render", "_move", "_speak_first"):
        ck(f"GrammarDetailDialog.{m} tồn tại", hasattr(GrammarDetailDialog, m))

    # Panel ẩn khi ở chế độ hội thoại (dlg_panel đảm nhiệm)
    class _GridPart:
        hidden = False

        def grid_remove(self):
            self.hidden = True

    class _FakeStrip:
        def __init__(self):
            self._parent_canvas = _GridPart()
            self._scrollbar = _GridPart()

        def winfo_children(self):
            return []

    s = _Stub()
    s._study_mode = "dialogue"
    s.media_strip = _FakeStrip()
    s._img_refs = {}
    s._media_cards = {}
    s._update_media_cover = lambda les: None
    StudyTab._render_vocab_panel(s, {"day": 1})
    ck("vocab panel ẩn khi chế độ hội thoại",
       s.media_strip._parent_canvas.hidden and s.media_strip._scrollbar.hidden)

    # GrammarDetailDialog._render: pattern + grammar đầy đủ (không cần GUI)
    class _FakeBox:
        def configure(self, **kw):
            pass

        def delete(self, *a):
            pass

        def insert(self, pos, text):
            self.text = text

    class _FakeLbl:
        def configure(self, **kw):
            pass

    d = object.__new__(GrammarDetailDialog)
    d._lang = "tiếng_nhật"
    d.body = _FakeBox()
    d.lbl_pos = _FakeLbl()
    d._items = [{
        "kind": "pattern", "pattern": "〜たいです", "meaning_vi": "muốn làm gì",
        "structure_note": "động từ stem + たい",
        "example_sentence": "水が飲みたいです", "example_meaning_vi": "tôi muốn uống nước",
    }, {
        "kind": "grammar", "title": "Bài 1: て形",
        "explanation": "Dùng để nối câu, hỏi xin phép.",
        "examples": [{"sentence": "食べてください", "meaning_vi": "xin hãy ăn"}],
        "common_mistakes": [{"wrong": "食べてだ", "right": "食べて",
                             "why_vi": "không dùng だ sau て"}],
        "mini_quiz": [{"question": "Chọn đúng:", "options": ["飲んで", "飲って"],
                       "explanation": "う→んで"}],
    }]
    d._idx = 0
    d._render()
    ck("dialog pattern: hiện cấu trúc + nghĩa VI",
       "〜たいです" in d.body.text and "muốn làm gì" in d.body.text)
    ck("dialog pattern: hiện ví dụ JP + VI",
       "水が飲みたいです" in d.body.text and "tôi muốn uống nước" in d.body.text)
    d._idx = 1
    d._render()
    ck("dialog grammar: title + giải thích",
       "Bài 1" in d.body.text and "て形" in d.body.text)
    ck("dialog grammar: ví dụ + lỗi sai + mini-quiz",
       "食べてください" in d.body.text and "❌" in d.body.text and "🧠" in d.body.text)
    d._move(+1)
    ck("_move wrap-around 2 mục → về pattern", d._idx == 0)

    # ── Mục C: log đổi key/account AI (dễ nhìn theo dõi xoay vòng) ──────────
    try:
        from types import SimpleNamespace
        from api.gemini_safe import GeminiCoordinator
        logs = []
        coord = GeminiCoordinator(models=["gemini-test"], log_fn=logs.append,
                                  key_loader=lambda: [])
        fake_pool = SimpleNamespace(_keys=[{"email": "a@gmail.com", "key": "k1"},
                                           {"email": "b@gmail.com", "key": "k2"}])
        coord._log_key_pick(fake_pool, fake_pool._keys[0], "a@gmail.com")
        ck("log key lần đầu: '🔑 Đang dùng' + [key 1/2]",
           len(logs) == 1 and "Đang dùng key của account: a@gmail.com" in logs[0]
           and "[key 1/2]" in logs[0])
        coord._log_key_pick(fake_pool, fake_pool._keys[0], "a@gmail.com")
        ck("log cùng account → KHÔNG log thêm (không spam)", len(logs) == 1)
        coord._log_key_pick(fake_pool, fake_pool._keys[1], "b@gmail.com")
        ck("log đổi account: '🔄 Đổi sang' + [key 2/2]",
           len(logs) == 2 and "Đổi sang account: b@gmail.com" in logs[1]
           and "[key 2/2]" in logs[1])
    except Exception as e:
        ck(f"test log key (lỗi: {e})", False)

    print()
    print(f"KẾT QUẢ: {total[0] - len(fails)}/{total[0]} pass")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
