"""V5 M1/M4b offline tests: bilingual VI|EN i18n, ui_prefs persistence, app/CLI invariance, and V5 models."""

from __future__ import annotations

import gc
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import app
import cli
from making_movie import i18n, models


class TestV5I18nAndLazyPackage(unittest.TestCase):
    def test_i18n_tk_free_and_making_movie_lazy_init(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        probe = (
            "import sys, making_movie\n"
            "assert making_movie.__version__ == '1.0.0'\n"
            "for mod in ('making_movie.i18n', 'making_movie.render_pipeline', 'making_movie.story_engine', "
            "'making_movie.visual_qa_gate', 'tkinter', 'customtkinter'):\n"
            "    assert mod not in sys.modules, f'Unexpected eager import: {mod}'\n"
            "from making_movie import i18n\n"
            "assert 'tkinter' not in sys.modules, 'i18n.py must not import tkinter'\n"
            "assert 'customtkinter' not in sys.modules, 'i18n.py must not import customtkinter'\n"
            "for bad in ('cv2', 'scipy', 'pytest', 'gradio_client'):\n"
            "    assert bad not in sys.modules, f'Forbidden import: {bad}'\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=f"stdout={proc.stdout}\nstderr={proc.stderr}")

    def test_ui_prefs_atomic_persistence_and_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            # Missing file -> default "vi"
            self.assertEqual(i18n.load_ui_language(data_root), "vi")
            self.assertEqual(i18n.normalize_language(" EN "), "en")
            self.assertEqual(i18n.normalize_language("unknown"), "vi")

            # Corrupt JSON -> safe fallback "vi"
            prefs_path = i18n.ui_prefs_path(data_root)
            prefs_path.parent.mkdir(parents=True, exist_ok=True)
            prefs_path.write_text("{broken json", encoding="utf-8")
            self.assertEqual(i18n.load_ui_language(data_root), "vi")

            # Save "en" -> persists atomically and loads back cleanly
            saved = i18n.save_ui_language(data_root, "en")
            self.assertEqual(saved, prefs_path)
            payload = json.loads(prefs_path.read_text(encoding="utf-8"))
            self.assertEqual(payload["version"], 1)
            self.assertEqual(payload["ui_language"], "en")
            self.assertEqual(i18n.load_ui_language(data_root), "en")

            # Safe t() formatting fallback
            self.assertEqual(i18n.t("nonexistent.key", "en"), "nonexistent.key")
            self.assertIn("42", i18n.t("header.status_running", "en", task="42"))

    def test_app_live_vi_en_vi_switch_preserves_canonical_state_and_localizes_v5_controls(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            studio = app.MakingMovieStudioApp(data_root=td)
            try:
                studio.root.withdraw()
                self.assertEqual(studio.current_lang, "vi")
                self.assertEqual(app.APP_GEOMETRY, "1280x800")
                self.assertEqual(
                    app.TAB_NAMES,
                    (
                        "1. Project & Ref",
                        "2. Story & Bible",
                        "3. Quota & Flow",
                        "4. Visual & VFX",
                        "5. Audio & Subtitles",
                        "6. Render & Marathon",
                    ),
                )

                seg_btn = studio.tabview._segmented_button
                vi_tab_labels = [seg_btn._buttons_dict[name].cget("text") for name in app.TAB_NAMES]
                self.assertEqual(vi_tab_labels[0], i18n.t("tab.0", "vi"))
                self.assertEqual(vi_tab_labels[5], i18n.t("tab.5", "vi"))

                # Verify canonical internal segmented variables before switching
                self.assertEqual(studio.var_story_mode.get(), "Idea")
                self.assertEqual(studio.var_quota_mode.get(), "zero_quota")
                vi_allow_aspect = studio.allow_aspect_override_chk.cget("text")
                vi_repair_btn = studio.repair_shot_btn.cget("text")
                self.assertEqual(vi_allow_aspect, i18n.t("tab1.allow_aspect_override", "vi"))
                self.assertEqual(vi_repair_btn, i18n.t("tab4.repair_shot_btn", "vi"))

                # Switch live to EN
                studio._on_language_selected("EN")
                studio.root.update_idletasks()
                self.assertEqual(studio.current_lang, "en")
                self.assertEqual(i18n.load_ui_language(td), "en")
                self.assertEqual(studio.geometry_str, "1280x800")
                en_tab_labels = [seg_btn._buttons_dict[name].cget("text") for name in app.TAB_NAMES]
                for idx, lbl in enumerate(en_tab_labels):
                    self.assertEqual(lbl, i18n.t(f"tab.{idx}", "en"))
                    self.assertNotEqual(lbl, vi_tab_labels[idx] if idx in (0, 1, 3, 4, 5) else "")

                # Canonical internal values must remain invariant
                self.assertEqual(studio.var_story_mode.get(), "Idea")
                self.assertEqual(studio.var_quota_mode.get(), "zero_quota")
                self.assertEqual(studio.allow_aspect_override_chk.cget("text"), i18n.t("tab1.allow_aspect_override", "en"))
                self.assertEqual(studio.repair_shot_btn.cget("text"), i18n.t("tab4.repair_shot_btn", "en"))
                self.assertEqual(studio.preview_sheet_btn.cget("text"), i18n.t("tab4.inspect_sheet_btn", "en"))

                # Switch back to VI
                studio._on_language_selected("VI")
                studio.root.update_idletasks()
                self.assertEqual(studio.current_lang, "vi")
                self.assertEqual(i18n.load_ui_language(td), "vi")
                vi_tab_labels_2 = [seg_btn._buttons_dict[name].cget("text") for name in app.TAB_NAMES]
                self.assertEqual(vi_tab_labels_2, vi_tab_labels)
                self.assertEqual(studio.repair_shot_btn.cget("text"), vi_repair_btn)
            finally:
                studio.dispatcher.stop()
                studio.root.destroy()
                gc.collect()

    def test_cli_lang_en_help_and_json_invariance(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        for args in (["--lang", "en", "--help"], ["repair-shot", "--lang", "en", "--help"]):
            proc = subprocess.run(
                [sys.executable, "-B", "-X", "utf8", "cli.py", *args],
                cwd=str(repo_root),
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=f"args={args} stderr={proc.stderr}")
            self.assertIn("usage:", proc.stdout.lower())

        # Canonical English JSON output remains invariant even with --lang vi vs --lang en
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            rc = cli.main(
                [
                    "--lang",
                    "en",
                    "init-project",
                    "--slug",
                    "i18n_cli_proj",
                    "--title",
                    "Bilingual CLI Test",
                    "--genre",
                    "xianxia_3d_cg",
                    "--data-root",
                    str(data_root),
                ]
            )
            self.assertEqual(rc, 0)

            buf_vi = io.StringIO()
            with redirect_stdout(buf_vi):
                rc_vi = cli.main(["--lang", "vi", "flow-slots", "--data-root", str(data_root), "--json"])
            self.assertEqual(rc_vi, 0)

            buf_en = io.StringIO()
            with redirect_stdout(buf_en):
                rc_en = cli.main(["--lang", "en", "flow-slots", "--data-root", str(data_root), "--json"])
            self.assertEqual(rc_en, 0)

            payload_vi = json.loads(buf_vi.getvalue())
            payload_en = json.loads(buf_en.getvalue())
            self.assertEqual(set(payload_vi.keys()), set(payload_en.keys()))
            self.assertIn("slots", payload_en)


class TestV5Models(unittest.TestCase):
    def test_video_type_style_profile_clamping_and_roundtrip(self) -> None:
        prof = models.VideoTypeStyleProfile.from_dict(
            {
                "video_type": "xianxia_epic",
                "sample_count": "4",
                "brightness_range": [0.99, 0.01],  # swapped & out of [0.08, 0.92]
                "saturation_range": [0.0, 1.0],
                "avg_cut_interval_sec": 99.0,
                "aspect_ratio": "9:16",
            }
        )
        self.assertEqual(prof.sample_count, 4)
        self.assertEqual(prof.brightness_range, (0.08, 0.92))
        self.assertEqual(prof.saturation_range, (0.08, 0.92))
        self.assertEqual(prof.avg_cut_interval_sec, 15.0)
        self.assertEqual(prof.aspect_ratio, "9:16")

        rt = models.VideoTypeStyleProfile.from_dict(prof.to_dict())
        self.assertEqual(rt.video_type, "xianxia_epic")
        self.assertEqual(rt.aspect_ratio, "9:16")

    def test_age_timeline_location_epoch_injury_record_and_legacy_episode_plan(self) -> None:
        tl = models.CharacterAgeTimeline(
            character_id="lam_hao",
            milestones=[
                models.AgeMilestone(from_tick=50, chronological_age=28, age_stage="adult", vocal_pitch_semitones=-1.5),
                models.AgeMilestone(from_tick=10, chronological_age=16, age_stage="young", vocal_pitch_semitones=0.5),
            ],
        )
        self.assertEqual(tl.resolve_at_tick(0).chronological_age, 16)
        self.assertEqual(tl.resolve_at_tick(10).age_stage, "young")
        self.assertEqual(tl.resolve_at_tick(49).age_stage, "young")
        self.assertEqual(tl.resolve_at_tick(50).age_stage, "adult")
        self.assertIsNone(models.CharacterAgeTimeline(character_id="empty").resolve_at_tick(10))

        ep_bad = models.LocationEpoch.from_dict({"epoch_id": "ep1", "structural_state": "invalid_state"})
        self.assertEqual(ep_bad.structural_state, "pristine")

        inj = models.InjuryRecord(
            state_id="inj_1",
            character_id="lam_hao",
            limb_or_region="right_arm",
            condition="severed",
            effective_from_tick=20,
            healed_at_tick=60,
        )
        self.assertFalse(inj.is_active_at(19))
        self.assertTrue(inj.is_active_at(20))
        self.assertTrue(inj.is_active_at(59))
        self.assertFalse(inj.is_active_at(60))
        self.assertTrue(issubclass(models.PhysicalStateConflictError, ValueError))

        # Legacy V4 EpisodePlan JSON without V5 workflow_stage defaults to pass4_locked
        legacy_ep = models.EpisodePlan.from_dict({"episode_num": 1, "title": "Legacy Ep"})
        self.assertEqual(legacy_ep.workflow_stage, "pass4_locked")
        self.assertEqual(legacy_ep.timeline_tick, 0)
        self.assertFalse(legacy_ep.is_flashback)

        cfg = models.ProjectConfig.from_dict({"slug": "p1", "ui_language": "EN"})
        self.assertEqual(cfg.ui_language, "en")


if __name__ == "__main__":
    unittest.main()
