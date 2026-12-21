"""Unit tests for MakingMovie Studio V4 R1 report, R4 spatial blocking, concept separation, and genres."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

from making_movie import story_engine
from making_movie.models import (
    VISUAL_DNA_KEYS,
    DialoguePromptMode,
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    ShotType,
    VoiceRole,
)
from making_movie.presets import BUILTIN_PRESETS, get_preset
from making_movie.prompt_director import (
    resolve_spatial_blocking,
    separate_paired_concepts,
)
from making_movie.shot_director import ShotDirector


REPO_ROOT = Path(__file__).resolve().parent.parent


class TestR1ResearchReport(unittest.TestCase):
    def test_vietnamese_report_exists_utf8_no_bom_and_covers_all_5_questions(self) -> None:
        report_path = REPO_ROOT / "docs" / "BAO_CAO_NGHIEN_CUU_KIEN_TRUC_V4.md"
        self.assertTrue(report_path.is_file(), f"Missing report: {report_path}")
        raw = report_path.read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), "Report must be UTF-8 without BOM")
        text = raw.decode("utf-8")

        for marker in (
            "Câu Hỏi 1",
            "Câu Hỏi 2",
            "Câu Hỏi 3",
            "Câu Hỏi 4",
            "Câu Hỏi 5",
            "0 credit",
            "50",
            "25,023",
            "Visible watermarking",
            "Harvested_Edge_Clip.mp4",
            "scene_001_shot_01.mp4",
            "4GB VRAM",
            "https://github.com/Rudrabha/Wav2Lip",
            "https://github.com/TMElyralab/MuseTalk",
            "https://github.com/bytedance/LatentSync",
            "https://github.com/fudan-generative-vision/hallo",
            "https://github.com/guoyww/MotionCtrl",
            "https://github.com/hehao13/CameraCtrl",
            "https://github.com/HVision-NKU/StoryDiffusion",
            "https://github.com/hako-mikan/sd-webui-regional-prompter",
            "https://github.com/helblazer811/ConceptAttention",
            "https://github.com/pnnbao97/VieNeu-TTS",
            "https://github.com/k2-fsa/sherpa-onnx",
            "https://github.com/rhasspy/piper",
            "https://github.com/rany2/edge-tts",
        ):
            self.assertIn(marker, text, f"Missing expected report evidence/link: {marker}")


class TestR4PromptBlockingAndConceptSeparation(unittest.TestCase):
    def test_prompt_director_import_isolation(self) -> None:
        probe = (
            "import sys, making_movie.prompt_director\n"
            "forbidden = (\n"
            "    'cv2', 'scipy', 'pytest', 'gradio_client',\n"
            "    'making_movie.story_engine', 'making_movie.audio_engine',\n"
            "    'making_movie.render_pipeline', 'making_movie.visual_vfx',\n"
            "    'making_movie.quota_bridge',\n"
            ")\n"
            "bad = [m for m in forbidden if m in sys.modules]\n"
            "assert not bad, f'Unexpected heavy imports: {bad}'\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)

    def test_gaze_at_moon_spatial_blocking_overrides_frontal_portrait(self) -> None:
        narr = (
            "Đại trưởng lão Huyền Cơ đứng trước thềm Tổ Đường, "
            "ánh mắt trầm mặc nhìn lên vầng trăng đỏ rực trên bầu trời báo hiệu đại kiếp."
        )
        blocking = resolve_spatial_blocking(
            narr,
            setting_key="ancestral_hall",
            subject_name="Trưởng Lão Huyền Cơ",
            characters_present=["huyen_co"],
        )
        self.assertTrue(blocking.overrides_frontal_speaking)
        self.assertEqual(blocking.camera_blocking, "three_quarter_ots_gaze")
        self.assertIn("crimson blood moon", blocking.gaze_target)
        self.assertIn("Three-quarter side-profile or over-the-shoulder", blocking.camera_directive)
        self.assertIn("NEVER face the camera directly", blocking.camera_directive)

        director = ShotDirector()
        scene = SceneSpec(
            scene_id="scene_002",
            scene_index=2,
            setting_key="ancestral_hall",
            speaker_role=VoiceRole.NARRATOR.value,
            speaker_name="Narrator",
            narration_text=narr,
            visual_prompt="Đại trưởng lão Huyền Cơ đứng trước thềm Tổ Đường nhìn lên vầng trăng đỏ rực",
            characters_present=["huyen_co"],
        )
        shots = director.split_scene_into_shots(scene, 4.5, preset=BUILTIN_PRESETS["xianxia_3d_cg"])
        self.assertEqual(len(shots), 1)
        sh = shots[0]
        self.assertEqual(sh.camera_blocking, "three_quarter_ots_gaze")
        self.assertIn("crimson blood moon", sh.gaze_target)
        self.assertNotIn("Medium eye-level 50mm speaking shot", sh.camera_prompt)

        prompt = director.build_shot_video_prompt(sh, scene, preset=BUILTIN_PRESETS["xianxia_3d_cg"])
        self.assertIn("Three-quarter side-profile or over-the-shoulder", prompt)
        self.assertIn("NEVER face the camera directly", prompt)
        self.assertIn("Actor Motion:", prompt)
        self.assertIn("Environment Motion:", prompt)
        self.assertIn("Camera:", prompt)

    def test_separate_paired_concepts_eliminates_chimera_bleed_and_is_idempotent(self) -> None:
        raw = "solemn ancient timber Daoist ancestral hall with dragon-and-phoenix carved pillars and warm lanterns"
        cleaned = separate_paired_concepts(raw)
        self.assertNotIn("dragon-and-phoenix", cleaned.lower())
        self.assertIn("left pillar carved exclusively with", cleaned)
        self.assertIn("NO wings, NO feathers", cleaned)
        self.assertIn("right pillar carved exclusively with", cleaned)
        self.assertIn("NO dragon scales", cleaned)
        self.assertEqual(separate_paired_concepts(cleaned), cleaned)

        # Sibling paired motifs
        tiger_dragon = separate_paired_concepts("temple gate with tiger-and-dragon reliefs")
        self.assertIn("NO feline fur", tiger_dragon)
        self.assertIn("NO dragon scales", tiger_dragon)
        sun_moon = separate_paired_concepts("altar carved with sun-and-moon")
        self.assertIn("golden sun disc on the left", sun_moon)
        self.assertIn("crescent moon on the right", sun_moon)
        generic = separate_paired_concepts("wolf-and-crane carved murals on stone wall")
        self.assertIn("left mural carved exclusively with a wolf motif (NO crane traits)", generic)
        self.assertIn("right mural carved exclusively with a crane motif (NO wolf traits)", generic)

    def test_story_engine_enriches_bleed_free_and_spatially_blocked_prompts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="r4_enrichment",
                data_root=tmp,
                genre_id="xianxia_3d_cg",
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title="Đêm Huyết Nguyệt")
            self.assertNotIn("rồng phượng", bible.locations["ancestral_hall"].lower())
            self.assertIn("cột trái", bible.locations["ancestral_hall"].lower())
            self.assertIn("cột phải", bible.locations["ancestral_hall"].lower())

            novel_path = Path(tmp) / "moon_story.txt"
            novel_path.write_text(
                "Đại trưởng lão Huyền Cơ đứng trước thềm Tổ Đường, ánh mắt trầm mặc nhìn lên vầng trăng đỏ rực trên bầu trời báo hiệu đại kiếp.",
                encoding="utf-8",
            )
            _, plans, _ = story_engine.plan_episodes_from_novel(
                cfg,
                bible,
                mem,
                novel_path,
                max_episodes=1,
                scenes_per_episode=1,
            )
            sc = plans[0].scenes[0]
            self.assertNotIn("dragon-and-phoenix", sc.image_prompt_en.lower())
            self.assertNotIn("dragon-and-phoenix", sc.video_prompt_en.lower())
            self.assertIn("left pillar carved exclusively", sc.video_prompt_en)
            self.assertIn("Three-quarter side-profile or over-the-shoulder", sc.video_prompt_en)

    def test_dialogue_prompt_mode_controls_and_no_contradiction(self) -> None:
        director = ShotDirector()
        speaking_scene = SceneSpec(
            scene_id="scene_dlg",
            scene_index=1,
            setting_key="urban_skyline",
            speaker_role=VoiceRole.MALE_LEAD.value,
            speaker_name="Hoàng Minh",
            narration_text="Chúng ta phải hành động ngay trước khi trời tối. Đừng chần chừ nữa.",
            characters_present=["lam_hao"],
        )

        # closeup_only -> DIALOGUE_SPEAKING gets spoken_in_flow_prompt=True; CHARACTER_ACTION stays silent
        shots_cu = director.split_scene_into_shots(
            speaking_scene,
            8.4,
            dialogue_prompt_mode=DialoguePromptMode.CLOSEUP_ONLY.value,
        )
        self.assertGreaterEqual(len(shots_cu), 2)
        self.assertEqual(shots_cu[0].shot_type, ShotType.DIALOGUE_SPEAKING.value)
        self.assertTrue(shots_cu[0].spoken_in_flow_prompt)
        self.assertEqual(shots_cu[0].blocking_mode, "closeup_lipsync")
        self.assertEqual(shots_cu[1].shot_type, ShotType.CHARACTER_ACTION.value)
        self.assertFalse(shots_cu[1].spoken_in_flow_prompt)
        self.assertEqual(shots_cu[1].blocking_mode, "silent_acting")

        spoken_prompt = director.build_shot_video_prompt(shots_cu[0], speaking_scene)
        self.assertIn("speaks concisely in Vietnamese matching natural lip movement", spoken_prompt)
        self.assertNotIn("silent expressive acting", spoken_prompt)
        self.assertNotIn("without spoken English dialogue", spoken_prompt)

        silent_prompt = director.build_shot_video_prompt(shots_cu[1], speaking_scene)
        self.assertIn("silent expressive acting without spoken English dialogue", silent_prompt)
        self.assertNotIn("speaks concisely in Vietnamese", silent_prompt)

        # always_silent -> all shots keep spoken_in_flow_prompt=False
        shots_silent = director.split_scene_into_shots(
            speaking_scene,
            8.4,
            dialogue_prompt_mode=DialoguePromptMode.ALWAYS_SILENT.value,
        )
        self.assertTrue(all(not s.spoken_in_flow_prompt for s in shots_silent))

    def test_all_10_genres_init_visual_dna_and_shot_prompts(self) -> None:
        required_genres = {
            "urban_modern",
            "action_martial",
            "xianxia_3d_cg",
            "western_magic",
            "mystery_detective",
            "slice_of_life_healing",
            "romance_urban_25d",
            "historical_heroic",
            "scifi_apocalypse",
            "horror_spiritual",
        }
        self.assertEqual(set(BUILTIN_PRESETS.keys()), required_genres)

        director = ShotDirector()
        with tempfile.TemporaryDirectory() as tmp:
            for gid in sorted(required_genres):
                preset = get_preset(gid)
                cfg = ProjectConfig(
                    project_slug=f"genre_{gid}",
                    data_root=tmp,
                    genre_id=gid,
                    quota_mode=QuotaMode.ZERO_QUOTA.value,
                )
                _, bible, mem = story_engine.init_project(cfg, title=f"Demo {gid}")
                non_narr = [p for p in bible.characters.values() if p.char_id != "narrator"]
                self.assertGreaterEqual(len(non_narr), 4)
                for prof in non_narr:
                    for k in VISUAL_DNA_KEYS:
                        self.assertTrue(str(prof.visual_dna_en.get(k) or "").strip())

                _, plans, _ = story_engine.plan_episodes_from_idea(
                    cfg,
                    bible,
                    mem,
                    f"Câu chuyện thể loại {preset.display_name}",
                    num_episodes=1,
                    scenes_per_episode=4,
                )
                sc = plans[0].scenes[0]
                shots = director.split_scene_into_shots(sc, 4.2, bible=bible, preset=preset)
                prompt = director.build_shot_video_prompt(shots[0], sc, bible=bible, preset=preset)
                self.assertIn("Setting:", prompt)
                self.assertIn("Camera:", prompt)

    def test_nfd_unicode_normalization_matches_nfc_for_blocking_and_concepts(self) -> None:
        nfc_narr = (
            "Đại trưởng lão đứng trước thềm Tổ Đường, "
            "ánh mắt trầm mặc nhìn lên vầng trăng đỏ rực trên bầu trời."
        )
        nfd_narr = unicodedata.normalize("NFD", nfc_narr)
        self.assertNotEqual(nfc_narr, nfd_narr)

        res_nfc = resolve_spatial_blocking(
            nfc_narr,
            setting_key="ancestral_hall",
            subject_name="Huyền Cơ",
            characters_present=["huyen_co"],
        )
        res_nfd = resolve_spatial_blocking(
            nfd_narr,
            setting_key="ancestral_hall",
            subject_name=unicodedata.normalize("NFD", "Huyền Cơ"),
            characters_present=["huyen_co"],
        )
        self.assertTrue(res_nfd.overrides_frontal_speaking)
        self.assertEqual(res_nfd, res_nfc)

        nfc_motif = "điện thờ trang nghiêm chạm khắc rồng phượng trên cột gỗ lim"
        nfd_motif = unicodedata.normalize("NFD", nfc_motif)
        self.assertNotEqual(nfc_motif, nfd_motif)
        cleaned_nfc = separate_paired_concepts(nfc_motif)
        cleaned_nfd = separate_paired_concepts(nfd_motif)
        self.assertEqual(cleaned_nfd, cleaned_nfc)
        self.assertIn("left pillar carved exclusively with", cleaned_nfd)
        self.assertNotIn("rồng phượng", cleaned_nfd.lower())

    def test_downward_abyss_cliff_gaze_triggers_horizon_lookout(self) -> None:
        for narr in (
            "Nàng đứng bên vực sâu nhìn xuống chân trời mù sương.",
            unicodedata.normalize("NFD", "Nàng đứng bên vực sâu nhìn xuống chân trời mù sương."),
            "She stands on the cliff edge looking down into the misty abyss.",
            "He pauses at the precipice to gaze down at the distant horizon.",
            "Peering down into the abyss beyond the cliff edge.",
        ):
            with self.subTest(narr=narr):
                res = resolve_spatial_blocking(
                    narr,
                    subject_name="Tô Linh Nhi",
                    characters_present=["to_linh_nhi"],
                )
                self.assertTrue(res.overrides_frontal_speaking)
                self.assertEqual(res.matched_rule, "horizon_lookout")
                self.assertEqual(res.camera_blocking, "three_quarter_ots_gaze")
                self.assertIn("Three-quarter side-profile or over-the-shoulder", res.camera_directive)
                self.assertNotIn("upward", res.actor_gaze_directive.lower())


if __name__ == "__main__":
    unittest.main()
