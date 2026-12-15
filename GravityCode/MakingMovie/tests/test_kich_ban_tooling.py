"""Nhóm B — tooling kịch bản: gen_scene_yaml / validate_script / report."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

import yaml

from making_movie.models import EpisodePlan, SceneSpec, ShotSpec, ShotType

ROOT = Path(__file__).resolve().parents[1]
KICH_BAN_DIR = ROOT / "docs" / "kich_ban"
EXAMPLE = KICH_BAN_DIR / "sc_01.yaml"
TEMPLATE = KICH_BAN_DIR / "TEMPLATE_sc_XX.yaml"


def _load_tool(name: str):
    path = ROOT / "tools" / "kich_ban" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"kich_ban_{name}", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


validate_script = _load_tool("validate_script")
gen_scene_yaml = _load_tool("gen_scene_yaml")
report_tool = _load_tool("report")


def _example_data() -> dict:
    return yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))


class TestKichBanDocsExist(unittest.TestCase):
    def test_docs_and_template_exist(self) -> None:
        self.assertTrue((ROOT / "docs" / "KICH_BAN_QUY_TRINH.md").is_file())
        self.assertTrue(TEMPLATE.is_file())
        self.assertTrue(EXAMPLE.is_file())

    def test_template_lists_eight_steps(self) -> None:
        doc = (ROOT / "docs" / "KICH_BAN_QUY_TRINH.md").read_text(encoding="utf-8")
        for i in range(1, 9):
            self.assertIn(f"### Bước {i} —", doc, f"thiếu Bước {i}")


class TestValidateScript(unittest.TestCase):
    def test_example_scene_validates_clean(self) -> None:
        scene, err = validate_script._load_scene(EXAMPLE)
        self.assertIsNone(err)
        r = validate_script.validate_scene(scene)
        self.assertEqual(r["errors"], [], r["errors"])
        self.assertEqual(r["warnings"], [], r["warnings"])
        self.assertEqual(r["stats"]["coverage"], 1.0)
        self.assertEqual(r["stats"]["rubric_score"], 100)

    def test_template_itself_validates_clean(self) -> None:
        scene, err = validate_script._load_scene(TEMPLATE)
        self.assertIsNone(err)
        r = validate_script.validate_scene(scene)
        self.assertEqual(r["errors"], [], r["errors"])

    def test_narration_flagged_as_error(self) -> None:
        data = _example_data()
        data["narration_text"] = "Ngày xửa ngày xưa, có một bà mẹ nghèo..."
        scene = SceneSpec.from_dict(data)
        r = validate_script.validate_scene(scene)
        self.assertTrue(any("narration_text" in e for e in r["errors"]), r["errors"])
        # --allow-narration → hạ xuống warning
        r2 = validate_script.validate_scene(scene, allow_narration=True)
        self.assertEqual(r2["errors"], [])
        self.assertTrue(any("narration_text" in w for w in r2["warnings"]))

    def test_speaker_missing_from_cast_flagged(self) -> None:
        data = _example_data()
        data["dialogue_turns"][0]["speaker_id"] = "sen"  # không có trong characters_present
        r = validate_script.validate_scene(SceneSpec.from_dict(data))
        self.assertTrue(any("Rule C1" in e for e in r["errors"]), r["errors"])

    def test_unknown_setup_id_flagged(self) -> None:
        data = _example_data()
        data["shots"][0]["setup_id"] = "SETUP_KHONG_TON_TAI"
        r = validate_script.validate_scene(SceneSpec.from_dict(data))
        self.assertTrue(
            any("không tồn tại trong camera_setups" in e for e in r["errors"]),
            r["errors"],
        )

    def test_typo_dialogue_flagged(self) -> None:
        data = _example_data()
        data["shots"][0]["dialogue_text"] = "Con ko biet gi het dau nhe"
        r = validate_script.validate_scene(SceneSpec.from_dict(data))
        self.assertTrue(any("'ko' → 'không'" in e for e in r["errors"]), r["errors"])

    def test_wide_shot_dialogue_fails_coverage(self) -> None:
        data = _example_data()
        # dời shot thoại cuối sang setup MS (không phải CU/OTS/MCU)
        data["shots"][2]["setup_id"] = "SETUP_C_MS"
        r = validate_script.validate_scene(SceneSpec.from_dict(data))
        self.assertTrue(any("coverage" in e for e in r["errors"]), r["errors"])

    def test_duplicate_shot_id_flagged(self) -> None:
        data = _example_data()
        data["shots"][1]["shot_id"] = data["shots"][0]["shot_id"]
        r = validate_script.validate_scene(SceneSpec.from_dict(data))
        self.assertTrue(any("trùng lặp" in e for e in r["errors"]), r["errors"])

    def test_broken_yaml_returns_error_not_crash(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_bad_") as td:
            bad = Path(td) / "bad.yaml"
            bad.write_text("scene_id: [unclosed", encoding="utf-8")
            scene, err = validate_script._load_scene(bad)
            self.assertIsNone(scene)
            self.assertIn("YAML sai cú pháp", err)


class TestGenSceneYaml(unittest.TestCase):
    def test_create_from_template_fills_scene_id(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_gen_") as td:
            out = gen_scene_yaml.create_from_template(
                "sc_42", out_dir=Path(td), template_path=TEMPLATE
            )
            self.assertEqual(out.name, "sc_42.yaml")
            data = yaml.safe_load(out.read_text(encoding="utf-8"))
            self.assertEqual(data["scene_id"], "sc_42")
            self.assertEqual(data["scene_index"], 42)
            scene = SceneSpec.from_dict(data)  # nạp được vào model
            self.assertEqual(scene.scene_id, "sc_42")

    def test_create_refuses_overwrite_by_default(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_gen2_") as td:
            gen_scene_yaml.create_from_template("sc_09", out_dir=Path(td))
            with self.assertRaises(FileExistsError):
                gen_scene_yaml.create_from_template("sc_09", out_dir=Path(td))
            out = gen_scene_yaml.create_from_template(
                "sc_09", out_dir=Path(td), overwrite=True
            )
            self.assertTrue(out.is_file())

    def test_export_from_storyboard(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_sb_") as td:
            tdp = Path(td)
            scene = SceneSpec(
                scene_id="sc_05",
                scene_index=5,
                scene_tier="TIER_A",
                characters_present=["giong"],
                target_duration_sec=10.0,
            )
            scene.shots = [
                ShotSpec(
                    shot_id="sc_05_shot_01",
                    scene_id="sc_05",
                    shot_type=ShotType.SILENT_ACTING.value
                    if hasattr(ShotType, "SILENT_ACTING")
                    else "silent_acting",
                    duration_sec=4.0,
                )
            ]
            plan = EpisodePlan(episode_num=3, title="Tập 3", scenes=[scene])
            sb = tdp / "storyboard.json"
            from making_movie.story_engine import save_storyboard

            save_storyboard(plan, sb)
            outs = gen_scene_yaml.export_from_storyboard(sb, out_dir=tdp / "out")
            self.assertEqual(len(outs), 1)
            data = yaml.safe_load(outs[0].read_text(encoding="utf-8"))
            self.assertEqual(data["scene_id"], "sc_05")
            r = validate_script.validate_scene(SceneSpec.from_dict(data))
            self.assertEqual(r["errors"], [], r["errors"])

    def test_export_missing_scene_raises(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_sb2_") as td:
            tdp = Path(td)
            plan = EpisodePlan(episode_num=1, title="T1", scenes=[
                SceneSpec(scene_id="sc_01", scene_index=1)
            ])
            from making_movie.story_engine import save_storyboard

            sb = tdp / "storyboard.json"
            save_storyboard(plan, sb)
            with self.assertRaises(ValueError):
                gen_scene_yaml.export_from_storyboard(
                    sb, out_dir=tdp / "out", scene_ids=["sc_99"]
                )


class TestReport(unittest.TestCase):
    def test_build_report_on_example(self) -> None:
        rep = report_tool.build_report([EXAMPLE])
        self.assertEqual(rep["scenes"], 1)
        self.assertEqual(rep["total_errors"], 0)
        self.assertEqual(rep["avg_coverage"], 1.0)
        self.assertEqual(rep["total_shots"], 3)
        self.assertEqual(rep["total_dialogue_shots"], 2)
        self.assertEqual(rep["tier_distribution"], {"TIER_S": 1})

    def test_collect_files_skips_template(self) -> None:
        files = validate_script.collect_files([str(KICH_BAN_DIR)])
        names = {f.name for f in files}
        self.assertIn("sc_01.yaml", names)
        self.assertFalse(any(n.upper().startswith("TEMPLATE") for n in names), names)


class TestCliExitCodes(unittest.TestCase):
    def test_validate_exit_0_on_clean(self) -> None:
        self.assertEqual(validate_script.main([str(EXAMPLE)]), 0)

    def test_validate_exit_1_on_errors(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_cli_") as td:
            bad = Path(td) / "sc_x.yaml"
            data = _example_data()
            data["scene_id"] = "sc_x"
            data["narration_text"] = "Có lời dẫn chuyện."
            bad.write_text(
                yaml.safe_dump(data, allow_unicode=True, sort_keys=False),
                encoding="utf-8",
            )
            self.assertEqual(validate_script.main([str(bad)]), 1)

    def test_validate_exit_2_on_missing_path(self) -> None:
        self.assertEqual(validate_script.main(["khong/ton/tai.yaml"]), 2)

    def test_report_strict_exit_0_when_clean(self) -> None:
        self.assertEqual(report_tool.main(["--strict", str(EXAMPLE)]), 0)

    def test_report_strict_exit_1_when_errors(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_cli2_") as td:
            bad = Path(td) / "sc_y.yaml"
            data = _example_data()
            data["scene_id"] = "sc_y"
            data["shots"][0]["setup_id"] = "SETUP_KO_CO"
            bad.write_text(
                yaml.safe_dump(data, allow_unicode=True, sort_keys=False),
                encoding="utf-8",
            )
            self.assertEqual(report_tool.main(["--strict", str(bad)]), 1)

    def test_gen_cli_creates_file(self) -> None:
        with tempfile.TemporaryDirectory(prefix="kb_cli3_") as td:
            rc = gen_scene_yaml.main(["--new", "sc_88", "--out", td])
            self.assertEqual(rc, 0)
            self.assertTrue((Path(td) / "sc_88.yaml").is_file())

    def test_gen_cli_requires_exactly_one_mode(self) -> None:
        self.assertEqual(gen_scene_yaml.main([]), 2)


if __name__ == "__main__":
    unittest.main()
