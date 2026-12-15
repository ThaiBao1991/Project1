"""Regression tests for scoped media, package retention and pilot review."""
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile
from unittest.mock import patch

import audit_learning_quality as quality
from ai import media_resolver
from deploy_pages import copy_reviewed_lessons
import export_days_keep_media as text_export
from tools.enrich_course_content import _build_dialogue, enrich_day
import publish_online as publish
from upload_media_api import pin_uploaded_months
from ai import course_db
from database import review_store


class LearningQuality(unittest.TestCase):
    def test_japanese_editor_rejects_unspoken_words_patterns_and_invalid_turns(self):
        from tools.lesson_edits.apply_japanese_days import japanese_scene
        path = quality.BASE / "tools/lesson_edits/japanese_scenes.json"
        original = next(iter(json.loads(path.read_bytes()).values()))
        for section, field, value in (("words", "surface", "存在しない語"), ("patterns", "form", "存在しない形"),
                                      ("words", "turn", 0), ("patterns", "turn", 7)):
            with self.subTest(section=section, field=field):
                scene = dict(original)
                rows = [dict(entry) for entry in scene[section]]
                rows[0][field] = value
                scene[section] = rows
                with self.assertRaises(ValueError):
                    japanese_scene({"day": 1}, scene, lambda *args: self.fail("Unexpected audio request"))

    def test_english_editor_preserves_a_spoken_inflection_and_replaces_obsolete_audio(self):
        from tools.lesson_edits.apply_japanese_days import english_scene
        old = {"day": 89, "vocab": [{"word": "sip", "meaning_vi": "nhấp", "audio_ref": "old"}],
               "media": {"dialogue_audio": {"0": "old"}}, "dialogue_backup": ["old"]}
        turns = [["I'm sipping tea.", "Tôi đang nhấp trà."]] + [[str(i), str(i)] for i in range(5)]
        target = {"word": "sip", "surface": "sipping", "turn": 1}
        scene = {"turns": turns, "title": "Trà", "targets": [target]}
        def ref(text, voice):
            return voice + "-" + text
        result = english_scene(old, scene, ref)
        self.assertEqual(result["dialogue"][0]["turns"][0]["focus_words"], ["sip"])
        self.assertEqual(result["media"]["dialogue_audio"], {})
        self.assertEqual(result["media"]["vocab_audio"]["sip"], result["vocab"][0]["audio_ref"])
        self.assertNotIn("dialogue_backup", result)
        for invalid in (dict(target, turn=0), dict(target, surface="sip")):
            with self.assertRaises(ValueError):
                english_scene(old, dict(scene, targets=[invalid]), ref)

    def test_enrichment_requires_spoken_word_and_skips_alphabet_days(self):
        alphabet = {"day":1, "alphabet":{"rows":[{"kana":"あ", "romaji":"a"}]}}
        unchanged = json.loads(json.dumps(alphabet))
        self.assertFalse(enrich_day(alphabet, "tiếng_nhật", {})["needs_dialogue_review"])
        self.assertEqual(alphabet, unchanged)
        def scenario(line):
            return {"turns":[{"line_target":line, "vi_audio_ref":"old"}, {"line_target":"Of course."}]}
        vocab = [{"word":"cat"}]
        def choose(pool):
            return _build_dialogue(3, "tiếng_anh", "N5", [], [], pool, vocab)
        self.assertFalse(choose([scenario("Can you locate it?")]))
        selected = choose([scenario("Can you locate it?"), scenario("Can you see the cat?")])
        self.assertEqual(selected[0]["turns"][0], {"line_target":"Can you see the cat?"})

    def test_word_must_belong_to_the_day_and_be_spoken_in_the_selected_turn(self):
        day = {"vocab": [{"word": "cat"}, {"word": "laugh"}]}
        lesson = {"turns": [{"line_target": "I laughed.", "line_vi": "cat"}, {"line_target": "Locate it."}]}
        def check(word, turn, surface):
            return quality.target_errors(day, lesson, [{"word": word, "turn": turn, "surface": surface}], True)
        self.assertFalse(check("laugh", 1, "laughed"))
        self.assertTrue(check("cat", 1, "cat"))
        self.assertTrue(check("cat", 2, "cat"))
        self.assertTrue(check("laugh", 3, "laughed"))
        self.assertTrue(check("smile", 1, "laughed"))

    def test_only_pure_alphabet_days_skip_dialogue_alignment(self):
        day = {"alphabet": {"rows": [{"kana": "ち", "romaji": "chi"}]}}
        lesson = {"turns": [{"line_target": "父は家にいます。"}]}
        target = [{"word": "chichi", "turn": 1, "surface": "父"}]
        self.assertFalse(quality.target_errors(day, lesson, [], False))
        self.assertTrue(quality.target_errors(day, lesson, target, False))
        day["vocab"] = [{"word": "chichi"}]
        self.assertTrue(quality.target_errors(day, lesson, [], False))
        self.assertFalse(quality.target_errors(day, lesson, target, False))

    def test_real_pilot_assets(self):
        rows = list(quality.pilot_status(quality.BASE / "web/lessons"))
        ids = {r["id"] for r in rows}
        expected = {f"{lang}{day:02}" for lang in ("en", "ja") for day in range(1, 31)}
        self.assertFalse(expected - ids, f"Missing guided lessons: {sorted(expected - ids)}")
        self.assertEqual(len(ids), len(rows))
        self.assertEqual([r for r in rows if r["errors"]], [])

    def test_reviewed_release_excludes_drafts_and_invalidates_changed_lines(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "lessons"
            shutil.copytree(quality.BASE / "web/lessons", root)
            for stamp in (root / "reviews").glob("*.json"):
                stamp.unlink()
            row = next(quality.pilot_status(root))
            (root / "reviews").mkdir(exist_ok=True)
            (root / "reviews" / (row["id"] + ".json")).write_text(json.dumps({
                "reviewer": "fixture", "fingerprint": row["fingerprint"]}), encoding="utf-8")
            dest = Path(temp) / "release"
            copy_reviewed_lessons(root, dest)
            self.assertEqual(list(json.loads((dest/"audio.json").read_bytes())), [row["id"]])
            catalog = json.loads((root / "pilot.json").read_bytes())
            catalog[row["slug"]][str(row["day"])]["turns"][0]["line_target"] += " changed"
            (root / "pilot.json").write_text(json.dumps(catalog), encoding="utf-8")
            changed = next(quality.pilot_status(root))
            self.assertFalse(changed["reviewed"])
            self.assertTrue(changed["errors"])

    def test_gzip_with_stub(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "ja"
            path.mkdir()
            (path / "course.json").write_text("{}", encoding="utf-8")
            with gzip.open(path / "course.json.gz", "wt", encoding="utf-8") as f:
                json.dump({"days":[{"day":1,"vocab":[{"word":"水"}]}]}, f)
            with patch.object(publish, "CD", temp):
                self.assertEqual(publish._export_vocab("ja")[0]["word"], "水")

    def test_exports_drop_superseded_media_and_detect_missing_word_recording(self):
        slug = "tiếng_nhật"
        ref = "course-audio/0123456789abcdef.mp3"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root/"courses"/slug/"course.json"
            source.parent.mkdir(parents=True)
            lesson = {"day":1, "vocab":[{"word":"水", "audio_ref":ref, "image_ref":"current"}]}
            source.write_text(json.dumps({"days":[lesson]}), encoding="utf-8")
            web = root/"web"
            (web/ref).parent.mkdir(parents=True)
            (web/ref).write_bytes(b"fixture")
            day = web/"data"/slug/"day"/"0001.json"
            day.parent.mkdir(parents=True)
            photo = f"media/{slug}/d0001/water.webp"
            previous = {"media_map":{"current":photo, "superseded":"old"}}
            with (patch.object(publish, "CD", source.parent.parent), patch.object(publish, "WEB", web),
                  patch.object(publish, "OUT", root/"output"), patch.object(text_export, "CD", source.parent.parent),
                  patch.object(text_export, "WEB_DATA", web/"data"), patch.object(media_resolver, "WEB_DIR", web)):
                day.write_text(json.dumps(previous), encoding="utf-8")
                publish.pack_course(slug, zip_month=False)
                packed = root/"output"/slug/"day"/day.name
                self.assertEqual(json.loads(packed.read_bytes())["media_map"], {"current":photo})
                self.assertNotIn("error", text_export.export(slug))
                self.assertEqual(json.loads(day.read_bytes())["media_map"], {"current":photo})
                (web/ref).unlink()
                self.assertIn("error", text_export.export(slug, dry=True))
                with self.assertRaisesRegex(ValueError, "thiếu bản thu"):
                    publish.pack_course(slug, zip_month=False)

    def test_repack_fetches_immutable_version_after_remote_update(self):
        commit = "a" * 40
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = root / "original.zip"
            with zipfile.ZipFile(original, "w") as archive:
                archive.writestr("d0030/saved.mp3", b"previous")
            entry = {"key": "02", "zip": "media/m02.zip", "files": 1,
                     "bytes": original.stat().st_size, "revision": hashlib.sha256(original.read_bytes()).hexdigest()}
            index_path = root / "index.json"
            index_path.write_text(json.dumps({"months": [entry]}), encoding="utf-8")
            pin_uploaded_months(index_path, {"m02.zip"}, commit)
            pinned = json.loads(index_path.read_bytes())["months"][0]
            def fetch(url, target):
                self.assertTrue(url.endswith(f"/{commit}/media/tieng-nhat/m02.zip"))
                shutil.copyfile(original, target)
            dest = root / "m02.zip"
            publish.pack_month(dest, "tiếng_nhật", [], root, pinned, fetch)
            with zipfile.ZipFile(dest) as archive:
                self.assertEqual(archive.read("d0030/saved.mp3"), b"previous")

    def test_repack_preserves_cleaned_media_and_refuses_missing_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            z = root / "m02.zip"
            with zipfile.ZipFile(z, "w") as previous:
                previous.writestr("d0030/old.mp3", b"old")
            prior = {"files":1, "bytes":z.stat().st_size}
            (root/"d0031").mkdir()
            (root/"d0031/new.mp3").write_bytes(b"new")
            with self.assertRaises(ValueError):
                publish.pack_month(z, "ja", [30,31], root, prior, required=["d0030/missing.mp3"])
            with zipfile.ZipFile(z) as original:
                self.assertEqual(original.namelist(), ["d0030/old.mp3"])
            count, _, _ = publish.pack_month(z, "ja", [30,31], root, prior)
            with zipfile.ZipFile(z) as updated:
                self.assertEqual(updated.read("d0031/new.mp3"), b"new")
                self.assertEqual(updated.read("d0030/old.mp3"), b"old")
            self.assertEqual(count, 2)

    def test_no_false_completion_and_deduplicated_review(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(course_db, "COURSES_DIR", temp), patch.object(review_store, "REVIEWS_DIR", temp):
            course_db.mark_day_completed("ja", 1, 60)
            self.assertEqual(course_db.get_progress("ja")["completed_days"], [])
            course_db.mark_day_completed("ja", 1, 80)
            course_db.mark_day_completed("ja", 1, 40)
            p = course_db.get_progress("ja")
            self.assertEqual(p["completed_days"], [1])
            self.assertEqual(p["quiz_scores"]["1"]["score"], 80)
            q = {"item_id":"ja01-q1","question":"いつ？","options":["朝"],"answer_index":0}
            for _ in range(2):
                review_store.enqueue_questions("ja", [q])
            self.assertEqual(list(review_store.load_states("ja")), ["quiz:ja01-q1"])


if __name__ == "__main__":
    unittest.main()
