"""C1–C5 — gate chống trôi ảnh, khung cảnh, giọng theo tuổi, nhân vật, khớp khẩu hình."""

from __future__ import annotations

import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import yaml

from making_movie import lip_sync_engine, visual_qa_gate
from making_movie.models import SceneSubZone, SceneSpec, ShotSpec

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "docs" / "kich_ban" / "sc_01.yaml"


def _load_tool(name: str):
    path = ROOT / "tools" / "kich_ban" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"kich_ban_{name}_{name}", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


validate_script = _load_tool("validate_script")

from mywork_shared.media_waterfall import FFMPEG_BIN  # noqa: E402


def _example_scene() -> SceneSpec:
    data = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
    return SceneSpec.from_dict(data)


def _make_color_mp4(out: Path, color: str, dur: float = 0.5) -> Path:
    proc = subprocess.run(
        [
            FFMPEG_BIN, "-y", "-hide_banner", "-nostdin",
            "-f", "lavfi", "-i", f"color=c={color}:s=64x64:d={dur}",
            "-pix_fmt", "yuv420p", str(out),
        ],
        capture_output=True,
    )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")[-300:]
    return out


def _make_sine_wav(out: Path, dur: float = 2.0, *, ch: int = 2, rate: int = 44100) -> Path:
    proc = subprocess.run(
        [
            FFMPEG_BIN, "-y", "-hide_banner", "-nostdin",
            "-f", "lavfi", "-i", f"sine=frequency=440:duration={dur}",
            "-ac", str(ch), "-ar", str(rate), str(out),
        ],
        capture_output=True,
    )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")[-300:]
    return out


class TestC1EpisodeVisualContinuity(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._td = tempfile.TemporaryDirectory(prefix="c1_cont_")
        cls.root = Path(cls._td.name)
        cls.red = _make_color_mp4(cls.root / "red.mp4", "red")
        cls.red2 = _make_color_mp4(cls.root / "red2.mp4", "red")
        cls.blue = _make_color_mp4(cls.root / "blue.mp4", "blue")

    @classmethod
    def tearDownClass(cls) -> None:
        cls._td.cleanup()

    def test_skipped_with_fewer_than_two_segments(self) -> None:
        res = visual_qa_gate.check_episode_visual_continuity([self.red])
        self.assertTrue(res["ok"])
        self.assertEqual(res["status"], "skipped")

    def test_same_setting_identical_frames_pass(self) -> None:
        bounds = [
            {"scene_id": "sc_a", "setting_key": "village_home"},
            {"scene_id": "sc_b", "setting_key": "village_home"},
        ]
        res = visual_qa_gate.check_episode_visual_continuity(
            [self.red, self.red2], bounds, qa_dir=self.root / "qa1"
        )
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["checked"], 1)
        self.assertEqual(res["same_setting_checked"], 1)
        self.assertEqual(res["failures"], [])

    def test_same_setting_drift_fails_blocking(self) -> None:
        bounds = [
            {"scene_id": "sc_a", "setting_key": "village_home"},
            {"scene_id": "sc_b", "setting_key": "village_home"},
        ]
        res = visual_qa_gate.check_episode_visual_continuity(
            [self.red, self.blue], bounds, qa_dir=self.root / "qa2"
        )
        self.assertFalse(res["ok"])
        self.assertEqual(res["status"], "fail")
        self.assertTrue(any("TRÔI ẢNH" in f for f in res["failures"]), res["failures"])

    def test_scene_cut_is_not_blocking(self) -> None:
        bounds = [
            {"scene_id": "sc_a", "setting_key": "village_home"},
            {"scene_id": "sc_b", "setting_key": "banyan_gate"},
        ]
        res = visual_qa_gate.check_episode_visual_continuity(
            [self.red, self.blue], bounds, qa_dir=self.root / "qa3"
        )
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["same_setting_checked"], 0)

    def test_missing_segment_reports_failure_not_crash(self) -> None:
        bounds = [
            {"scene_id": "sc_a", "setting_key": "village_home"},
            {"scene_id": "sc_b", "setting_key": "village_home"},
        ]
        res = visual_qa_gate.check_episode_visual_continuity(
            [self.red, self.root / "khong_ton_tai.mp4"], bounds, qa_dir=self.root / "qa4"
        )
        self.assertFalse(res["ok"])
        self.assertTrue(res["failures"])

    def test_exported_in_all(self) -> None:
        self.assertIn("check_episode_visual_continuity", visual_qa_gate.__all__)


class TestC5SceneSettings(unittest.TestCase):
    def test_empty_setting_error(self) -> None:
        scene = _example_scene()
        scene.setting_key = ""
        r = validate_script.validate_scene(scene)
        self.assertTrue(any("C5: setting_key rỗng" in e for e in r["errors"]), r["errors"])

    def test_unknown_setting_error(self) -> None:
        scene = _example_scene()
        scene.setting_key = "khong_ton_tai_xyz"
        r = validate_script.validate_scene(scene)
        self.assertTrue(
            any("không có trong danh sách bối cảnh chuẩn" in e for e in r["errors"]),
            r["errors"],
        )

    def test_known_project_settings_accepted(self) -> None:
        for key in ("village_home", "banyan_gate", "rice_paddy_field", "royal_court_hall"):
            scene = _example_scene()
            scene.setting_key = key
            r = validate_script.validate_scene(scene)
            self.assertFalse(
                any("danh sách bối cảnh chuẩn" in e for e in r["errors"]),
                f"{key}: {r['errors']}",
            )

    def test_shot_setting_mismatch_error(self) -> None:
        scene = _example_scene()
        scene.shots[0].setting_key = "banyan_gate"
        r = validate_script.validate_scene(scene)
        self.assertTrue(any("lệch bối cảnh" in e for e in r["errors"]), r["errors"])

    def test_bad_sub_zone_error(self) -> None:
        scene = _example_scene()
        scene.sub_zones = [SceneSubZone(sub_zone_id="zone_a")]
        scene.shots[0].sub_zone_id = "zone_b"
        r = validate_script.validate_scene(scene)
        self.assertTrue(
            any("sub_zone_id 'zone_b' không thuộc" in e for e in r["errors"]), r["errors"]
        )

    def test_valid_sub_zone_passes(self) -> None:
        scene = _example_scene()
        scene.sub_zones = [SceneSubZone(sub_zone_id="dike_path")]
        scene.shots[0].sub_zone_id = "dike_path"
        r = validate_script.validate_scene(scene)
        self.assertFalse(any("sub_zone_id" in e for e in r["errors"]), r["errors"])

    def test_chain_from_prev_scene_is_warning(self) -> None:
        scene = _example_scene()
        scene.shots[0].chain_from_prev_last_frame = True
        r = validate_script.validate_scene(scene)
        self.assertFalse(
            any("chain_from_prev_last_frame" in e for e in r["errors"]), r["errors"]
        )
        self.assertTrue(
            any("chain_from_prev_last_frame" in w for w in r["warnings"]), r["warnings"]
        )


class TestC4VoiceAge(unittest.TestCase):
    def test_wrong_age_profile_is_error(self) -> None:
        scene = _example_scene()
        # me_giong @tick5 = adult; gán giọng trẻ em → lỗi
        scene.dialogue_turns[0].voice_profile_id = "bac_giong_au_tho"
        r = validate_script.validate_scene(scene)
        self.assertTrue(any("C4" in e and "không khớp" in e for e in r["errors"]), r["errors"])

    def test_wrong_age_profile_downgrades_with_flag(self) -> None:
        scene = _example_scene()
        scene.dialogue_turns[0].voice_profile_id = "bac_giong_au_tho"
        r = validate_script.validate_scene(scene, allow_voice_override=True)
        self.assertFalse(any("C4" in e for e in r["errors"]), r["errors"])
        self.assertTrue(any("C4" in w for w in r["warnings"]), r["warnings"])

    def test_nonexistent_profile_is_error(self) -> None:
        scene = _example_scene()
        scene.dialogue_turns[0].voice_profile_id = "profile_khong_ton_tai"
        r = validate_script.validate_scene(scene)
        self.assertTrue(
            any("không tồn tại trong registry" in e for e in r["errors"]), r["errors"]
        )

    def test_missing_profile_is_warning(self) -> None:
        scene = _example_scene()
        scene.dialogue_turns[0].voice_profile_id = ""
        r = validate_script.validate_scene(scene)
        self.assertFalse(any("C4" in e for e in r["errors"]), r["errors"])
        self.assertTrue(any("thiếu voice_profile_id" in w for w in r["warnings"]), r["warnings"])

    def test_correct_age_profile_clean(self) -> None:
        scene = _example_scene()
        r = validate_script.validate_scene(scene)
        self.assertFalse(any("C4" in e for e in r["errors"]), r["errors"])


class TestC3BibleCharacters(unittest.TestCase):
    def _bible(self, chars: list[str]) -> SimpleNamespace:
        return SimpleNamespace(
            characters={c: object() for c in chars},
            locations={"rice_paddy_field": "paddy"},
        )

    def test_unknown_char_is_error(self) -> None:
        scene = _example_scene()
        r = validate_script.validate_scene(scene, bible=self._bible(["khong_phai_giong"]))
        self.assertTrue(any("C3" in e for e in r["errors"]), r["errors"])

    def test_known_chars_pass(self) -> None:
        scene = _example_scene()
        r = validate_script.validate_scene(scene, bible=self._bible(["giong", "me_giong"]))
        self.assertFalse(any("C3" in e for e in r["errors"]), r["errors"])

    def test_bible_locations_extend_known_settings(self) -> None:
        scene = _example_scene()
        scene.setting_key = "lang_moi_cua_bible"
        bible = SimpleNamespace(
            characters={"giong": object(), "me_giong": object()},
            locations={"rice_paddy_field": "paddy", "lang_moi_cua_bible": "moi"},
        )
        r = validate_script.validate_scene(scene, bible=bible)
        self.assertFalse(
            any("danh sách bối cảnh chuẩn" in e for e in r["errors"]), r["errors"]
        )


class TestC2LipSyncEngine(unittest.TestCase):
    def test_language_profile_normalizes_region_tag(self) -> None:
        prof = lip_sync_engine.get_language_profile("vi-VN")
        self.assertEqual(prof["language"], "vi")
        self.assertTrue(prof.get("known", True))
        self.assertEqual(prof["sample_rate"], 16000)

    def test_unknown_language_flagged(self) -> None:
        prof = lip_sync_engine.get_language_profile("xyz-abc")
        self.assertFalse(prof.get("known", True))

    def test_backend_missing_weights_no_download(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c2_w_") as td:
            backend, wdir, detail = lip_sync_engine.resolve_lipsync_backend(td)
        self.assertIsNone(backend)
        self.assertIsNone(wdir)
        self.assertIn("thiếu weight", detail)
        self.assertIn("không tự download", detail)

    def test_backend_musetalk_detected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c2_m_") as td:
            mt = Path(td) / "musetalk"
            mt.mkdir()
            (mt / "unet.pt").write_bytes(b"x")
            backend, wdir, _ = lip_sync_engine.resolve_lipsync_backend(td)
        self.assertEqual(backend, "musetalk")
        self.assertEqual(wdir, mt)

    def test_backend_wav2lip_fallback(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c2_l_") as td:
            wl = Path(td) / "wav2lip"
            wl.mkdir()
            (wl / "wav2lip_gan.pth").write_bytes(b"x")
            backend, _, _ = lip_sync_engine.resolve_lipsync_backend(td)
        self.assertEqual(backend, "wav2lip")

    def test_build_command_contains_no_download_flag(self) -> None:
        argv = lip_sync_engine.build_lipsync_command(
            python_bin="C:/ai/mm_ai/python.exe",
            runner_script="C:/mm/run_lipsync.py",
            video="a.mp4",
            audio="a.wav",
            out_mp4="b.mp4",
            backend="musetalk",
            weights_root="D:/AI/weights",
            language="vi",
        )
        self.assertIn("--no-download", argv)
        self.assertFalse(any("http" in a.lower() for a in argv))
        self.assertIn("--backend", argv)
        self.assertEqual(argv[argv.index("--language") + 1], "vi")

    def test_alignment_duration_mismatch_flagged(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c2_a_") as td:
            root = Path(td)
            vid = _make_color_mp4(root / "v.mp4", "red", dur=1.0)
            wav = _make_sine_wav(root / "a.wav", dur=3.0)
            res = lip_sync_engine.check_lipsync_alignment(vid, wav, [], language="vi")
        self.assertFalse(res["ok"])
        self.assertTrue(any("lệch" in i for i in res["issues"]), res["issues"])

    def test_alignment_shot_slice_coverage(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c2_b_") as td:
            root = Path(td)
            vid = _make_color_mp4(root / "v.mp4", "red", dur=2.0)
            wav = _make_sine_wav(root / "a.wav", dur=2.0)
            bad_shot = ShotSpec(
                shot_id="sc_01_shot_01",
                scene_id="sc_01",
                duration_sec=4.0,
                blocking_mode="closeup_lipsync",
                audio_slice_start=0.0,
                audio_slice_end=2.0,
            )
            res = lip_sync_engine.check_lipsync_alignment(
                vid, wav, [bad_shot], language="vi"
            )
            self.assertFalse(res["ok"])
            self.assertTrue(any("ngừng nói" in i for i in res["issues"]), res["issues"])
            self.assertEqual(res["lipsync_shots"], 1)

            good_shot = ShotSpec(
                shot_id="sc_01_shot_02",
                scene_id="sc_01",
                duration_sec=2.0,
                blocking_mode="closeup_lipsync",
                audio_slice_start=0.0,
                audio_slice_end=2.0,
            )
            res2 = lip_sync_engine.check_lipsync_alignment(
                vid, wav, [good_shot], language="vi"
            )
            self.assertTrue(res2["ok"], res2["issues"])

    def test_alignment_language_profile_missing_flagged(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c2_c_") as td:
            root = Path(td)
            vid = _make_color_mp4(root / "v.mp4", "red", dur=1.0)
            wav = _make_sine_wav(root / "a.wav", dur=1.0)
            res = lip_sync_engine.check_lipsync_alignment(vid, wav, [], language="xyz")
        self.assertFalse(res["ok"])
        self.assertTrue(any("chưa có profile" in i for i in res["issues"]), res["issues"])

    def test_standardize_audio_to_mono_16k(self) -> None:
        from mywork_shared.media_waterfall import FFPROBE_BIN
        import json as _json

        with tempfile.TemporaryDirectory(prefix="c2_d_") as td:
            root = Path(td)
            src = _make_sine_wav(root / "src.wav", dur=1.0, ch=2, rate=44100)
            out = lip_sync_engine.standardize_audio_for_model(src, root / "out.wav")
            proc = subprocess.run(
                [
                    FFPROBE_BIN, "-v", "error",
                    "-select_streams", "a:0",
                    "-show_entries", "stream=channels,sample_rate",
                    "-of", "json", str(out),
                ],
                capture_output=True,
            )
            st = _json.loads(proc.stdout.decode())["streams"][0]
        self.assertEqual(int(st["channels"]), 1)
        self.assertEqual(int(st["sample_rate"]), 16000)

    def test_c2_script_check_audio_slice(self) -> None:
        scene = _example_scene()
        scene.shots[0].blocking_mode = "closeup_lipsync"
        scene.shots[0].audio_slice_start = 0.0
        scene.shots[0].audio_slice_end = 0.5  # shot 4.0s
        r = validate_script.validate_scene(scene)
        self.assertTrue(any("C2" in e for e in r["errors"]), r["errors"])

    def test_c2_script_check_spoken_without_text(self) -> None:
        scene = _example_scene()
        scene.shots[0].dialogue_text = ""
        scene.shots[0].spoken_in_flow_prompt = True
        r = validate_script.validate_scene(scene)
        self.assertTrue(
            any("dialogue_text rỗng" in e for e in r["errors"]), r["errors"]
        )


class TestC1C5Wiring(unittest.TestCase):
    def test_render_pipeline_wires_new_gates(self) -> None:
        src = (ROOT / "making_movie" / "render_pipeline.py").read_text(encoding="utf-8")
        self.assertIn("check_episode_visual_continuity", src)
        self.assertIn("seg_meta", src)
        self.assertIn("check_lipsync_alignment", src)
        self.assertIn("face_identity_onnx_path đã cấu hình", src)

    def test_validate_script_exports_checks(self) -> None:
        src = (ROOT / "tools" / "kich_ban" / "validate_script.py").read_text(
            encoding="utf-8"
        )
        for marker in ("C5:", "C4:", "C3:", "C2:", "default_known_settings"):
            self.assertIn(marker, src)


if __name__ == "__main__":
    unittest.main()
