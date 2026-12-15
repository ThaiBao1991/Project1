"""A6 — chất lượng kịch bản: spellcheck tiếng Việt, rubric thoại, validate phụ đề."""

from __future__ import annotations

import unittest
from pathlib import Path

from making_movie.models import SceneSpec, ShotSpec, ShotType
from making_movie.story_engine import rubric_dialogue_lines, spellcheck_vietnamese
from making_movie.subtitle_engine import validate_subtitle_cues


class TestA6SpellcheckVietnamese(unittest.TestCase):
    def test_clean_line_returns_no_issue(self) -> None:
        self.assertEqual(
            spellcheck_vietnamese("Mẹ ơi... mẹ ăn cháo với con, mẹ nhé!"),
            [],
        )

    def test_empty_text_returns_no_issue(self) -> None:
        self.assertEqual(spellcheck_vietnamese(""), [])
        self.assertEqual(spellcheck_vietnamese("   "), [])

    def test_social_abbreviations_flagged(self) -> None:
        issues = spellcheck_vietnamese("Con ko biết nữa, dc chưa mẹ?")
        joined = " | ".join(issues)
        self.assertIn("'ko' → 'không'", joined)
        self.assertIn("'dc' → 'được'", joined)

    def test_bare_words_without_diacritics_flagged_only_in_diacritic_text(self) -> None:
        # Câu có dấu → 'nhung' trần độ phải bị bắt
        issues = spellcheck_vietnamese("Nhưng mà con nhung sợ quá, thiếp không ngủ được")
        self.assertTrue(any("thiếu dấu" in i for i in issues), issues)
        # Câu hoàn toàn không dấu → không ép cờ (tránh nhiễu text thô)
        issues2 = spellcheck_vietnamese("nhung toi ko biet gi het")
        self.assertFalse(any("thiếu dấu" in i for i in issues2), issues2)

    def test_whitespace_and_punctuation_issues(self) -> None:
        issues = spellcheck_vietnamese("Mẹ ơi  , con đây!")
        joined = " | ".join(issues)
        self.assertIn("2 khoảng trắng", joined)
        self.assertIn("khoảng trắng trước dấu câu", joined)

    def test_newline_in_dialogue_flagged(self) -> None:
        issues = spellcheck_vietnamese("Mẹ ơi\nmẹ ăn cháo")
        self.assertTrue(any("xuống dòng" in i for i in issues))

    def test_repeated_punctuation_and_dots(self) -> None:
        self.assertTrue(spellcheck_vietnamese("Chạy nhanh!!"))
        self.assertTrue(spellcheck_vietnamese("Kìa......"))

    def test_legit_repeated_intensifier_not_flagged(self) -> None:
        self.assertEqual(spellcheck_vietnamese("Con rất rất mừng"), [])


class TestA6RubricDialogueLines(unittest.TestCase):
    def _scene(self, lines: list[tuple[str, float]]) -> SceneSpec:
        scene = SceneSpec(scene_id="sc_rub", characters_present=["giong"])
        scene.shots = [
            ShotSpec(
                shot_id=f"sc_rub_shot_{i:02d}",
                scene_id="sc_rub",
                shot_type=ShotType.DIALOGUE_SPEAKING.value,
                dialogue_text=text,
                speaker_id="giong",
                speaker_name="Gióng",
                duration_sec=dur,
                setup_id="SETUP_C_CU",
                characters_present=["giong"],
            )
            for i, (text, dur) in enumerate(lines, start=1)
        ]
        return scene

    def test_fast_line_fails_rubric(self) -> None:
        # 14 từ trong 1.5s = 9.3 từ/giây → vượt ngưỡng 3.5
        text = "Mẹ ơi con đói bụng lắm mẹ ơi cho con bát cháo nóng đi mẹ"
        scene = self._scene([(text, 1.5)])
        g = rubric_dialogue_lines([scene])
        self.assertFalse(g["ok"])
        self.assertEqual(g["status"], "fail")
        self.assertTrue(any("từ/giây" in e for e in g["errors"]), g["errors"])

    def test_normal_line_passes_rubric(self) -> None:
        scene = self._scene([("Mẹ ơi... mẹ ăn cháo với con.", 4.0)])
        g = rubric_dialogue_lines([scene])
        self.assertTrue(g["ok"], g["errors"])
        self.assertEqual(g["status"], "pass")
        self.assertEqual(g["score"], 100)
        self.assertEqual(g["checked"], 1)

    def test_spelling_error_fails_rubric(self) -> None:
        scene = self._scene([("Con ko hiểu chuyện gì đang xảy ra", 4.0)])
        g = rubric_dialogue_lines([scene])
        self.assertFalse(g["ok"])
        self.assertTrue(any("ko" in e for e in g["errors"]), g["errors"])

    def test_duplicate_lines_are_warnings_not_errors(self) -> None:
        line = "Mẹ ơi... mẹ ăn cháo với con."
        scene = self._scene([(line, 4.0), (line, 4.0)])
        g = rubric_dialogue_lines([scene])
        self.assertTrue(g["ok"], g["errors"])
        self.assertTrue(any("trùng nguyên văn" in w for w in g["warnings"]))

    def test_no_dialogue_skips(self) -> None:
        scene = self._scene([])
        g = rubric_dialogue_lines([scene])
        self.assertEqual(g["status"], "skipped")
        self.assertTrue(g["ok"])


class TestA6ValidateSubtitleCues(unittest.TestCase):
    def test_good_cues_pass(self) -> None:
        cues = [
            {"start": 0.0, "end": 2.0, "text": "Mẹ ơi...", "shot_id": "s1"},
            {"start": 2.0, "end": 4.5, "text": "Mẹ ăn cháo với con.", "shot_id": "s2"},
        ]
        self.assertEqual(validate_subtitle_cues(cues), [])

    def test_overlapping_cues_flagged(self) -> None:
        cues = [
            {"start": 0.0, "end": 2.0, "text": "Mẹ ơi...", "shot_id": "s1"},
            {"start": 1.5, "end": 3.0, "text": "Con đây.", "shot_id": "s2"},
        ]
        issues = validate_subtitle_cues(cues)
        self.assertTrue(any("chồng lấn" in i for i in issues), issues)

    def test_too_short_cue_flagged(self) -> None:
        cues = [{"start": 0.0, "end": 0.1, "text": "Mẹ!", "shot_id": "s1"}]
        issues = validate_subtitle_cues(cues)
        self.assertTrue(any("0.10s" in i for i in issues), issues)

    def test_reading_speed_too_fast_flagged(self) -> None:
        text = "Đây là một câu thoại rất dài phải đọc thật nhanh trong một giây ngắn"
        cues = [{"start": 0.0, "end": 1.0, "text": text, "shot_id": "s1"}]
        issues = validate_subtitle_cues(cues)
        self.assertTrue(any("ký tự/giây" in i for i in issues), issues)

    def test_empty_cue_flagged(self) -> None:
        issues = validate_subtitle_cues([{"start": 0.0, "end": 1.0, "text": "  "}])
        self.assertTrue(any("rỗng" in i for i in issues))


class TestA6Wiring(unittest.TestCase):
    def test_render_pipeline_runs_rubric_and_cue_validation(self) -> None:
        root = Path(__file__).resolve().parents[1]
        src = (root / "making_movie" / "render_pipeline.py").read_text(encoding="utf-8")
        self.assertIn("rubric_dialogue_lines", src)
        self.assertIn("validate_subtitle_cues", src)
        # A6 chỉ là warning, không được đẩy vào gate_failures chặn render
        self.assertNotIn('gate_failures.append(f"dialogue_rubric', src)
        self.assertNotIn('gate_failures.append(f"subtitle_cues', src)


if __name__ == "__main__":
    unittest.main()
