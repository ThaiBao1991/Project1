"""Unit tests for making_movie.story_engine."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from making_movie.models import (
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    SceneSpec,
    SceneTier,
    episode_dir,
    project_dir,
)
from making_movie.story_engine import (
    enforce_tier_distribution,
    import_storyboard_json,
    init_project,
    load_storyboard,
    plan_episodes_from_idea,
    plan_episodes_from_novel,
    save_storyboard,
    update_story_memory,
)


class _ForbiddenRouter:
    def generate(self, *args, **kwargs):  # pragma: no cover - must never run in zero_quota
        raise AssertionError("SmartAIRouter.generate MUST NOT be called in zero_quota mode!")


class _MockHybridRouter:
    def __init__(self, response_text: str, ok: bool = True) -> None:
        self.response_text = response_text
        self.ok = ok
        self.calls = 0

    def generate(self, prompt: str, **kwargs):
        self.calls += 1
        return {"ok": self.ok, "provider": "mock", "model": "mock-model", "text": self.response_text}


class TestStoryEngine(unittest.TestCase):
    def test_init_project_creates_eager_dirs_and_locked_bible(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="pilot_huyenhuyen",
                data_root=tmp,
                genre_id="xianxia_3d_cg",
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg_out, bible, mem = init_project(
                cfg,
                title="Thiên Kiếp Thanh Vân",
                idea_seed="Lâm Hạo bảo vệ Thanh Vân Sơn",
            )
            pdir = project_dir(cfg_out)
            for sub in ("inbox_clips", "episodes", "marathon", "logs", "tmp"):
                self.assertTrue((pdir / sub).is_dir(), f"Missing eager dir: {sub}")
            self.assertTrue((pdir / "project.json").exists())
            self.assertTrue((pdir / "world_bible.json").exists())
            self.assertTrue((pdir / "story_memory.json").exists())

            names = {c.name for c in bible.characters.values()}
            for expected in (
                "Lâm Hạo",
                "Tô Linh Nhi",
                "Trưởng Lão Huyền Cơ",
                "Ma Tôn Huyết Ảnh",
                "Narrator",
            ):
                self.assertIn(expected, names)
            self.assertEqual(mem.project_slug, "pilot_huyenhuyen")

    def test_zero_quota_pilot_ep1_ep2_continuity_and_duration_floor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="pilot_huyenhuyen",
                data_root=tmp,
                genre_id="xianxia_3d_cg",
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = init_project(cfg, title="Thanh Vân Kiếm Ký")

            bible, plans, mem = plan_episodes_from_idea(
                cfg,
                bible,
                mem,
                "Thiên Kiếp Thanh Vân Sơn và Huyết Chiến Vạn Kiếm Trận",
                num_episodes=2,
                scenes_per_episode=12,
                target_episode_sec=150.0,
                router=_ForbiddenRouter(),  # type: ignore[arg-type]
            )
            self.assertEqual(len(plans), 2)
            ep1, ep2 = plans
            self.assertEqual(ep1.title, "Thiên Kiếp Thanh Vân Sơn")
            self.assertEqual(ep2.title, "Huyết Chiến Vạn Kiếm Trận")
            self.assertEqual(len(ep1.scenes), 12)
            self.assertEqual(len(ep2.scenes), 12)

            # Ep 2 consumes Ep 1 StoryMemory
            self.assertIn("Thiên Kiếp Thanh Vân Sơn", ep2.synopsis)
            self.assertEqual(len(mem.episode_summaries), 2)
            self.assertEqual(mem.episode_summaries[0]["episode_num"], 1)
            self.assertEqual(mem.episode_summaries[1]["episode_num"], 2)

            for ep in (ep1, ep2):
                ep_dir = episode_dir(cfg, ep.episode_num)
                self.assertTrue((ep_dir / "storyboard.json").exists())
                self.assertTrue((ep_dir / "inbox_clips").is_dir())
                total_dur = sum(s.target_duration_sec for s in ep.scenes)
                self.assertGreaterEqual(total_dur, 138.0)
                tiers = [s.scene_tier for s in ep.scenes]
                self.assertEqual(tiers.count(SceneTier.TIER_S.value), 3)
                self.assertEqual(tiers.count(SceneTier.TIER_A.value), 4)
                self.assertEqual(tiers.count(SceneTier.TIER_B.value), 5)
                for sc in ep.scenes:
                    self.assertGreaterEqual(sc.target_duration_sec, 11.5)
                    self.assertGreaterEqual(len(sc.narration_text.split()), 30)

            reloaded = load_storyboard(episode_dir(cfg, 1) / "storyboard.json")
            self.assertEqual(reloaded.title, ep1.title)
            self.assertEqual(len(reloaded.scenes), 12)

    def test_hybrid_quota_router_and_malformed_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="hybrid_test",
                data_root=tmp,
                genre_id="romance_urban_25d",
                quota_mode=QuotaMode.HYBRID_QUOTA.value,
            )
            cfg, bible, mem = init_project(cfg, title="Chiều Hoàng Hôn")

            bad_router = _MockHybridRouter("not valid json {{{")
            _, plans_fallback, _ = plan_episodes_from_idea(
                cfg,
                bible,
                mem,
                "Hoàng hôn trên sân thượng",
                num_episodes=1,
                scenes_per_episode=6,
                router=bad_router,  # type: ignore[arg-type]
            )
            self.assertEqual(bad_router.calls, 1)
            self.assertEqual(len(plans_fallback[0].scenes), 6)

            valid_payload = json.dumps(
                {
                    "episodes": [
                        {
                            "episode_num": 1,
                            "title": "Hoàng Hôn Sân Thượng",
                            "synopsis": "Cuộc gặp gỡ đầu tiên",
                            "bgm_mood": "romantic_soft",
                            "scenes": [
                                {
                                    "scene_id": f"scene_{i:03d}",
                                    "scene_index": i,
                                    "scene_tier": "TIER_A",
                                    "setting_key": "sunset_classroom",
                                    "speaker_role": "FemaleLead",
                                    "speaker_name": "An Nhiên",
                                    "narration_text": f"Cảnh {i}: Nắng chiều rọi qua khung cửa sổ lớp học cũ.",
                                    "visual_prompt": "Warm sunset classroom",
                                    "characters_present": ["female_lead"],
                                    "camera_motion": "orbit_drift",
                                    "vfx_effects": ["petals_bokeh"],
                                    "sfx_cues": ["bell_chime"],
                                    "target_duration_sec": 12.0,
                                }
                                for i in range(1, 5)
                            ],
                        }
                    ]
                },
                ensure_ascii=False,
            )
            good_router = _MockHybridRouter(f"```json\n{valid_payload}\n```")
            _, plans_llm, _ = plan_episodes_from_idea(
                cfg,
                bible,
                mem,
                "Hoàng hôn",
                num_episodes=1,
                scenes_per_episode=4,
                router=good_router,  # type: ignore[arg-type]
            )
            self.assertEqual(good_router.calls, 1)
            self.assertEqual(plans_llm[0].title, "Hoàng Hôn Sân Thượng")
            self.assertEqual(len(plans_llm[0].scenes), 4)

    def test_plan_episodes_from_novel_chapters_and_utf8(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(
                project_slug="novel_test",
                data_root=tmp,
                genre_id="xianxia_3d_cg",
                quota_mode=QuotaMode.ZERO_QUOTA.value,
            )
            cfg, bible, mem = init_project(cfg, title="Vạn Kiếm Truyền Kỳ")
            novel_path = Path(tmp) / "novel_utf8.md"
            novel_path.write_text(
                "Chương 1: Khởi đầu Thanh Vân 山巔\n"
                "Lâm Hạo bước ra khỏi Linh Thụ giữa màn sương. Tiếng chuông vang vọng.\n\n"
                "Chương 2: Huyết Chiến Đêm Mưa 血戰\n"
                "Ma Tôn Huyết Ảnh vung đao chém xuống vách đá. Sấm chớp rạch ngang trời.\n",
                encoding="utf-8",
            )
            _, plans, mem = plan_episodes_from_novel(
                cfg,
                bible,
                mem,
                novel_path,
                max_episodes=2,
                scenes_per_episode=5,
                router=_ForbiddenRouter(),  # type: ignore[arg-type]
            )
            self.assertEqual(len(plans), 2)
            self.assertIn("Khởi đầu Thanh Vân", plans[0].title)
            self.assertIn("Huyết Chiến Đêm Mưa", plans[1].title)
            self.assertEqual(len(plans[0].scenes), 5)
            self.assertTrue(any("Linh Thụ" in s.narration_text for s in plans[0].scenes))
            self.assertEqual(len(mem.episode_summaries), 2)

    def test_import_storyboard_json_all_shapes_and_tier_enforcement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = ProjectConfig(project_slug="import_sb", data_root=tmp)
            cfg, bible, mem = init_project(cfg, title="Imported Story")

            # Shape 1: raw list of scenes + episode_num_override
            sb_list = Path(tmp) / "raw_list.json"
            sb_list.write_text(
                json.dumps(
                    [
                        {
                            "narration_text": f"Lời thoại cảnh {i} tiếng Việt có dấu.",
                            "setting_key": "grand_palace",
                            "characters_present": ["lam_hao", "nhan_vat_moi"],
                        }
                        for i in range(1, 9)
                    ],
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            bible, eps, mem = import_storyboard_json(cfg, bible, mem, sb_list, episode_num_override=3)
            self.assertEqual(len(eps), 1)
            self.assertEqual(eps[0].episode_num, 3)
            self.assertEqual(eps[0].episode_code, "ep_003")
            self.assertIn("nhan_vat_moi", bible.characters)
            self.assertTrue((episode_dir(cfg, 3) / "inbox_clips").is_dir())
            self.assertTrue((episode_dir(cfg, 3) / "storyboard.json").exists())
            tiers = [s.scene_tier for s in eps[0].scenes]
            self.assertIn(SceneTier.TIER_S.value, tiers)
            self.assertIn(SceneTier.TIER_A.value, tiers)
            self.assertIn(SceneTier.TIER_B.value, tiers)

            # Shape 2: {"episodes": [...]}
            sb_multi = Path(tmp) / "multi.json"
            sb_multi.write_text(
                json.dumps(
                    {
                        "episodes": [
                            {"episode_num": 4, "title": "Tập 4", "scenes": [{"narration_text": "Cảnh A"}]},
                            {"episode_num": 5, "title": "Tập 5", "scenes": [{"narration_text": "Cảnh B"}]},
                        ]
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            _, eps2, mem = import_storyboard_json(cfg, bible, mem, sb_multi)
            self.assertEqual([e.episode_num for e in eps2], [4, 5])
            self.assertGreaterEqual(len(mem.episode_summaries), 3)

            # save_storyboard direct test
            custom_ep = EpisodePlan(episode_num=9, title="Custom", scenes=[SceneSpec(scene_id="scene_001")])
            saved_p = save_storyboard(custom_ep, episode_dir(cfg, 9) / "storyboard.json")
            self.assertTrue(saved_p.exists())
            self.assertTrue((episode_dir(cfg, 9) / "inbox_clips").is_dir())
            updated = update_story_memory(mem, custom_ep)
            self.assertTrue(any(e["episode_num"] == 9 for e in updated.episode_summaries))

            # enforce_tier_distribution direct test on 12 uniform TIER_B scenes
            uniform = [SceneSpec(scene_id=f"s_{i}", scene_index=i, scene_tier="TIER_B") for i in range(1, 13)]
            enforced = enforce_tier_distribution(uniform)
            self.assertEqual([s.scene_tier for s in enforced].count("TIER_S"), 3)
            self.assertEqual([s.scene_tier for s in enforced].count("TIER_A"), 4)
            self.assertEqual([s.scene_tier for s in enforced].count("TIER_B"), 5)


if __name__ == "__main__":
    unittest.main()
