"""Unit tests for making_movie.models, making_movie.presets, and package metadata."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import making_movie
from making_movie.models import (
    BgmMood,
    CharacterProfile,
    DialoguePromptMode,
    EpisodePlan,
    GenrePreset,
    ProjectConfig,
    QuotaMode,
    RefAnalysisResult,
    RenderJobResult,
    RESOLUTION_PROFILES,
    ResolutionProfile,
    SceneSpec,
    SceneTier,
    SfxTag,
    ShotSpec,
    StoryMemory,
    SubtitleStyleName,
    VoiceAgeGroup,
    VoiceGender,
    VoiceProfile,
    VoiceRegion,
    VoiceRole,
    WorldBible,
    atomic_write_json,
    episode_dir,
    get_resolution_dims,
    project_dir,
    read_json,
)
from making_movie.presets import (
    BUILTIN_PRESETS,
    VOICE_ROLE_MAP,
    get_preset,
    list_presets,
    preset_from_ref_analysis,
    save_custom_preset,
)


class TestModelsAndPresets(unittest.TestCase):
    def test_package_lightweight_init(self) -> None:
        self.assertEqual(making_movie.__version__, "1.0.0")
        self.assertIs(making_movie.models.ProjectConfig, ProjectConfig)

        repo_root = Path(__file__).resolve().parent.parent
        probe_code = (
            "import sys, making_movie\n"
            "assert making_movie.__version__ == '1.0.0'\n"
            "assert making_movie.models.ProjectConfig is not None\n"
            "forbidden = (\n"
            "    'making_movie.story_engine',\n"
            "    'making_movie.quota_bridge',\n"
            "    'making_movie.visual_vfx',\n"
            "    'making_movie.audio_engine',\n"
            "    'making_movie.subtitle_engine',\n"
            "    'making_movie.render_pipeline',\n"
            "    'cv2',\n"
            "    'scipy',\n"
            "    'pytest',\n"
            ")\n"
            "loaded = [m for m in forbidden if m in sys.modules]\n"
            "assert not loaded, f'Unexpectedly loaded: {loaded}'\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe_code],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            msg=f"Isolated import check failed:\nstdout={proc.stdout}\nstderr={proc.stderr}",
        )

    def test_constants_and_resolution_profiles(self) -> None:
        self.assertEqual(QuotaMode.ZERO_QUOTA, "zero_quota")
        self.assertEqual(QuotaMode.HYBRID_QUOTA, "hybrid_quota")
        self.assertEqual(SceneTier.TIER_S, "TIER_S")
        self.assertEqual(VoiceRole.MALE_LEAD, "MaleLead")
        self.assertEqual(SubtitleStyleName.XIANXIA_BOLD_OUTLINE, "xianxia_bold_outline")
        self.assertEqual(BgmMood.XIANXIA_EPIC, "xianxia_epic")
        self.assertEqual(SfxTag.SWORD_SLASH, "sword_slash")

        self.assertEqual(RESOLUTION_PROFILES[ResolutionProfile.P720_30], (1280, 720, 30))
        self.assertEqual(get_resolution_dims("1080p30"), (1920, 1080, 30))
        self.assertEqual(get_resolution_dims("shorts_720"), (720, 1280, 30))
        self.assertEqual(get_resolution_dims("shorts_1080"), (1080, 1920, 30))
        self.assertEqual(get_resolution_dims("unknown"), (1280, 720, 30))

    def test_all_9_dataclasses_roundtrip_unicode_and_defaults(self) -> None:
        preset = GenrePreset(
            preset_id="xianxia_test",
            display_name="Tiên Hiệp 仙俠",
            description="Thử nghiệm tiếng Việt & 中文",
            palette_hex=["#0d1321", "#f0a500", "#72efdd", "#ffffff"],
            avg_shot_sec=4.0,
            subtitle_style="xianxia_bold_outline",
            bgm_mood="xianxia_epic",
            default_vfx=["embers", "sword_aura"],
            camera_style="dynamic_parallax",
            visual_style_prompt="Thanh Vân Sơn 清雲山",
        )
        self.assertEqual(GenrePreset.from_dict(preset.to_dict()), preset)

        ref = RefAnalysisResult(
            source_path=r"D:\AI\ThamKhao.mp4",
            duration_sec=99.05,
            width=1920,
            height=1080,
            fps=30.0,
            video_codec="hevc",
            audio_codec="aac",
            sampled_sec=45.0,
            estimated_cuts=9,
            avg_shot_sec=4.5,
            dominant_palette_hex=["#11111b", "#89b4fa", "#f5e0dc", "#a6e3a1"],
            avg_brightness=0.52,
            avg_saturation=0.41,
            suggested_preset_id="romance_urban_25d",
            recommended_subtitle_style="romance_white_box",
        )
        self.assertEqual(RefAnalysisResult.from_dict(ref.to_dict()), ref)

        char = CharacterProfile(
            char_id="lam_hao",
            name="Lâm Hạo 林昊",
            voice_role="MaleLead",
            appearance_locked="Mắt sáng, tóc đen buộc cao, kiếm khí thanh lam",
            outfit_locked="Trường bào xanh ngọc viền vàng 青雲宗",
            accent_color_hex="#72efdd",
            seed=101,
            notes="Đệ tử ngoại môn",
        )
        self.assertEqual(CharacterProfile.from_dict(char.to_dict()), char)

        bible = WorldBible(
            project_slug="tien_hiep_unicode",
            title="Thiên Kiếp Thanh Vân 天劫青雲",
            genre_id="xianxia_3d_cg",
            world_rules=["Linh khí hồi phục", "Cấm kỵ Vạn Kiếm Trận"],
            locations={"spirit_tree": "Linh Thụ cổ thụ phát sáng"},
            characters={"lam_hao": char},
            locked_at="2026-12-05T13:00:00+00:00",
        )
        self.assertEqual(WorldBible.from_dict(bible.to_dict()), bible)

        scene = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            scene_tier="TIER_S",
            setting_key="spirit_tree",
            speaker_role="MaleLead",
            speaker_name="Lâm Hạo",
            narration_text="Kiếm khí phá tan màn sương, Thiên Kiếp giáng lâm Thanh Vân Sơn!",
            visual_prompt="Lâm Hạo đứng dưới Linh Thụ",
            characters_present=["lam_hao"],
            camera_motion="zoom_in",
            vfx_effects=["embers", "sword_aura"],
            sfx_cues=["sword_slash", "thunder"],
            bgm_mood="xianxia_epic",
            target_duration_sec=12.5,
        )
        self.assertEqual(scene.subtitle_text, scene.narration_text)
        self.assertEqual(SceneSpec.from_dict(scene.to_dict()), scene)

        ep = EpisodePlan(
            episode_num=1,
            title="Tập 1: Thiên Kiếp Thanh Vân Sơn",
            synopsis="Mở đầu đại chiến",
            bgm_mood="xianxia_epic",
            scenes=[scene],
            created_at="2026-12-05T13:00:00+00:00",
        )
        self.assertEqual(ep.episode_code, "ep_001")
        self.assertEqual(EpisodePlan.from_dict(ep.to_dict()), ep)

        mem = StoryMemory(
            project_slug="tien_hiep_unicode",
            episode_summaries=[
                {"episode_num": 1, "title": ep.title, "summary": "Tóm tắt tập 1"}
            ],
            active_threads=["Truy tìm Thanh Vân Kiếm"],
            character_states={"lam_hao": "Đột phá Trúc Cơ kỳ"},
            updated_at="2026-12-05T13:00:00+00:00",
        )
        self.assertEqual(StoryMemory.from_dict(mem.to_dict()), mem)

        cfg = ProjectConfig(
            project_slug="tien_hiep_unicode",
            title="Thiên Kiếp Thanh Vân",
            genre_id="xianxia_3d_cg",
            created_at="2026-12-05T13:00:00+00:00",
        )
        self.assertEqual(ProjectConfig.from_dict(cfg.to_dict()), cfg)
        self.assertEqual(
            project_dir(cfg), Path(cfg.data_root) / "tien_hiep_unicode"
        )
        self.assertEqual(
            episode_dir(cfg, 2),
            Path(cfg.data_root) / "tien_hiep_unicode" / "episodes" / "ep_002",
        )

        res = RenderJobResult(
            ok=True,
            episode_num=1,
            output_mp4="Episode_001.mp4",
            srt_path="Episode_001.srt",
            ass_path="Episode_001.ass",
            qa_frames=["qa_start.png", "qa_mid.png", "qa_end.png"],
            duration_sec=142.5,
            size_bytes=12345678,
            encoder_used="h264_nvenc",
            scene_sources={"tier3_procedural": 12},
            warnings=[],
        )
        self.assertEqual(RenderJobResult.from_dict(res.to_dict()), res)

        # Tolerant partial defaults check
        partial_scene = SceneSpec.from_dict({"narration_text": "Xin chào 世界"})
        self.assertEqual(partial_scene.scene_id, "scene_001")
        self.assertEqual(partial_scene.subtitle_text, "Xin chào 世界")
        self.assertEqual(ProjectConfig.from_dict({}).quota_mode, "zero_quota")

    def test_atomic_write_json_utf8_no_bom_and_no_tmp_leftover(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "story_unicode.json"
            payload = {
                "title": "Huyết Chiến Vạn Kiếm Trận — 血戰萬劍陣",
                "characters": ["Lâm Hạo", "Tô Linh Nhi", "Trưởng Lão Huyền Cơ"],
            }
            out_path = atomic_write_json(target, payload)
            self.assertEqual(out_path, target)
            raw_bytes = target.read_bytes()
            self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"))
            raw_text = raw_bytes.decode("utf-8")
            self.assertIn("Huyết Chiến Vạn Kiếm Trận — 血戰萬劍陣", raw_text)
            self.assertNotIn("\\u1ebf", raw_text)
            loaded = read_json(target)
            self.assertEqual(loaded, payload)
            leftovers = [p for p in target.parent.iterdir() if p.name != target.name]
            self.assertEqual(leftovers, [])

    def test_builtin_and_custom_presets(self) -> None:
        self.assertIsInstance(BUILTIN_PRESETS, dict)
        self.assertEqual(len(BUILTIN_PRESETS), 10)
        builtins = list_presets()
        ids = [p.preset_id for p in builtins]
        self.assertEqual(
            ids,
            [
                "xianxia_3d_cg",
                "romance_urban_25d",
                "historical_heroic",
                "scifi_apocalypse",
                "horror_spiritual",
                "urban_modern",
                "action_martial",
                "western_magic",
                "mystery_detective",
                "slice_of_life_healing",
            ],
        )
        self.assertEqual(get_preset("xianxia_3d_cg").subtitle_style, "xianxia_bold_outline")
        self.assertEqual(get_preset("romance_urban_25d").subtitle_style, "romance_white_box")
        self.assertEqual(get_preset("historical_heroic").bgm_mood, "battle_intense")
        self.assertIn("night_rain", get_preset("scifi_apocalypse").default_vfx)
        self.assertEqual(get_preset("horror_spiritual").bgm_mood, "mystery_dark")
        self.assertEqual(get_preset("urban_modern").bgm_mood, BgmMood.ROMANTIC_SOFT.value)
        self.assertEqual(get_preset("action_martial").bgm_mood, BgmMood.BATTLE_INTENSE.value)
        self.assertEqual(get_preset("western_magic").bgm_mood, BgmMood.XIANXIA_EPIC.value)
        self.assertEqual(get_preset("mystery_detective").bgm_mood, BgmMood.MYSTERY_DARK.value)
        self.assertEqual(get_preset("slice_of_life_healing").bgm_mood, BgmMood.ROMANTIC_SOFT.value)
        self.assertIn("Villain", VOICE_ROLE_MAP)

        with self.assertRaises(KeyError):
            get_preset("nonexistent_preset")

        with tempfile.TemporaryDirectory() as tmp:
            cdir = Path(tmp)
            ref = RefAnalysisResult(
                source_path="demo_ref.mp4",
                duration_sec=120.0,
                width=1280,
                height=720,
                fps=30.0,
                avg_shot_sec=3.8,
                dominant_palette_hex=["#101820", "#fee715", "#00a896"],
                avg_brightness=0.35,
                avg_saturation=0.62,
                suggested_preset_id="xianxia_3d_cg",
                recommended_subtitle_style="xianxia_bold_outline",
            )
            derived = preset_from_ref_analysis(
                ref, "my_xianxia_custom", "Tiên Hiệp Tùy Chỉnh 劍俠"
            )
            self.assertEqual(len(derived.palette_hex), 4)
            self.assertEqual(derived.avg_shot_sec, 3.8)
            saved = save_custom_preset(derived, cdir)
            self.assertTrue(saved.exists())

            merged = list_presets(custom_dir=cdir)
            self.assertEqual(len(merged), 11)
            loaded = get_preset("my_xianxia_custom", custom_dir=cdir)
            self.assertEqual(loaded.display_name, "Tiên Hiệp Tùy Chỉnh 劍俠")

    def test_v4_voice_models_and_backward_compat_defaults(self) -> None:
        self.assertEqual([r.value for r in VoiceRegion], ["bac", "trung", "nam"])
        self.assertEqual([g.value for g in VoiceGender], ["male", "female", "neutral"])
        self.assertEqual([a.value for a in VoiceAgeGroup], ["child", "young", "adult", "elder"])
        self.assertEqual(
            [m.value for m in DialoguePromptMode],
            ["closeup_only", "always_silent", "all_visible_speakers"],
        )
        self.assertEqual(len(list(BgmMood)), 4)

        vp = VoiceProfile(
            profile_id="nam_nu_tre",
            display_name="Giọng Nữ Miền Nam (Trẻ)",
            region=VoiceRegion.NAM.value,
            gender=VoiceGender.FEMALE.value,
            age_group=VoiceAgeGroup.YOUNG.value,
            offline_backend="vieneu_onnx",
            offline_model_hint="vieneu_nam_nu.onnx",
            offline_speaker_id=2,
            offline_speed=1.05,
            offline_pitch_semitones=1.5,
            edge_voice="vi-VN-HoaiMyNeural",
            edge_rate="+4%",
            edge_pitch="+5Hz",
        )
        self.assertEqual(VoiceProfile.from_dict(vp.to_dict()), vp)

        # Legacy JSON missing all V4 keys still parses cleanly
        legacy_shot = ShotSpec.from_dict({"shot_id": "s1_01", "scene_id": "s1"})
        self.assertFalse(legacy_shot.spoken_in_flow_prompt)
        self.assertEqual(legacy_shot.blocking_mode, "offscreen_narration")
        self.assertEqual(legacy_shot.camera_blocking, "")
        self.assertEqual(legacy_shot.gaze_target, "")

        legacy_cfg = ProjectConfig.from_dict({"project_slug": "legacy_v3"})
        self.assertTrue(legacy_cfg.preserve_raw_flow_audio)
        self.assertEqual(legacy_cfg.dialogue_prompt_mode, "closeup_only")
        self.assertEqual(legacy_cfg.default_voice_region, "bac")
        self.assertEqual(legacy_cfg.voice_profile_overrides, {})
        self.assertEqual(legacy_cfg.flow_pool_policy, "ultra_priority")
        self.assertFalse(legacy_cfg.allow_watermarked_free)

        legacy_res = RenderJobResult.from_dict({"ok": True, "episode_num": 1})
        self.assertEqual(legacy_res.raw_flow_audio_path, "")
        self.assertEqual(legacy_res.audio_artifacts, {})

        # Full V4 roundtrip
        v4_cfg = ProjectConfig(
            project_slug="v4_proj",
            genre_id="western_magic",
            preserve_raw_flow_audio=False,
            dialogue_prompt_mode=DialoguePromptMode.ALWAYS_SILENT.value,
            default_voice_region=VoiceRegion.TRUNG.value,
            voice_profile_overrides={"MaleLead": "trung_nam_tre"},
            flow_pool_policy="free_pool",
            allow_watermarked_free=True,
        )
        self.assertEqual(ProjectConfig.from_dict(v4_cfg.to_dict()), v4_cfg)

        v4_res = RenderJobResult(
            ok=True,
            episode_num=2,
            raw_flow_audio_path="audio/ep_002_raw_flow_audio.m4a",
            audio_artifacts={"voice_only": "audio/ep_002_voice_only.m4a", "mix": "audio/ep_002_mix.m4a"},
        )
        self.assertEqual(RenderJobResult.from_dict(v4_res.to_dict()), v4_res)


if __name__ == "__main__":
    unittest.main()
