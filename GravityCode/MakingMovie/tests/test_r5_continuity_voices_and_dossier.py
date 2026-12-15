"""R5 black-box acceptance & regression suite: Continuity C1-C4, Persistence, Northern/Aging/NPC Voices, and Guards."""

from __future__ import annotations

import ast
import io
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import numpy as np

import cli
from making_movie import audio_engine, i18n, presets, render_pipeline, story_engine
from making_movie.models import (
    AgeMilestone,
    CharacterAgeTimeline,
    CharacterProfile,
    DialogueTurn,
    EpisodePlan,
    ProjectConfig,
    QuotaMode,
    ResolutionProfile,
    SceneCastContinuityError,
    SceneCastPresence,
    SceneSpec,
    SceneStateSnapshot,
    SceneTier,
    ShotSpec,
    ShotType,
    StoryMemory,
    VoiceAgeGroup,
    VoiceGender,
    VoiceRegion,
    VoiceRole,
    VoiceStateSnapshot,
    WorldBible,
)
from making_movie.shot_director import ShotDirector

REPO_ROOT = Path(__file__).resolve().parent.parent


def _read_wav_mono_f32(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        sr = int(wf.getframerate())
        nch = int(wf.getnchannels())
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        pcm = pcm.reshape(-1, nch).mean(axis=1)
    return pcm, sr


def _spectral_metrics(samples: np.ndarray, sr: int) -> tuple[float, float, float]:
    """Return (peak_hz, spectral_centroid_hz, high_band_energy_ratio_gt4500)."""
    mono = samples.astype(np.float64)
    if mono.size < 64:
        return 0.0, 0.0, 0.0
    win = np.hanning(mono.size)
    spec = np.abs(np.fft.rfft(mono * win))
    freqs = np.fft.rfftfreq(mono.size, d=1.0 / float(sr))
    spec[0] = 0.0
    power = spec * spec
    total_pow = float(np.sum(power)) + 1e-18
    peak_hz = float(freqs[int(np.argmax(spec))])
    centroid_hz = float(np.sum(freqs * power) / total_pow)
    hi_ratio = float(np.sum(power[freqs > 4500.0]) / total_pow)
    return peak_hz, centroid_hz, hi_ratio


def _build_thanh_giong_bible() -> WorldBible:
    chars = {
        "narrator": CharacterProfile(
            char_id="narrator",
            name="Narrator",
            voice_role=VoiceRole.NARRATOR.value,
            entity_type="narrator",
        ),
        "giong": CharacterProfile(
            char_id="giong",
            name="Thánh Gióng",
            voice_role=VoiceRole.MALE_LEAD.value,
            appearance_locked="Phu Dong villager hero",
            outfit_locked="coarse brown hemp tunic",
        ),
        "giong_spirit": CharacterProfile(
            char_id="giong_spirit",
            name="Hồn Gióng",
            voice_role=VoiceRole.MALE_LEAD.value,
            entity_type="spirit",
            no_physical_interaction=True,
            restraint_rule="Silent spectral presence; cannot speak in reality or touch objects.",
        ),
        "me_giong": CharacterProfile(
            char_id="me_giong",
            name="Mẹ Gióng",
            voice_role=VoiceRole.ELDER.value,
            appearance_locked="Resilient mother of Phu Dong",
            outfit_locked="faded indigo peasant blouse",
            restraint_rule="Never breaks down publicly; cries silently behind closed door.",
        ),
        "co_gai": CharacterProfile(
            char_id="co_gai",
            name="Sen",
            voice_role=VoiceRole.FEMALE_LEAD.value,
            voice_profile_id="bac_sen_co_gai",
            appearance_locked="Gentle Phu Dong village maiden",
            outfit_locked="russet village skirt and linen bodice",
            wardrobe_state_id="co_gai_youth",
            wardrobe_catalog={
                "co_gai_girl": "simple brown cotton bodice of a young village girl",
                "co_gai_youth": "everyday russet four-panel peasant tunic, ebony hairpin",
                "co_gai_postwar": "modest everyday brown linen peasant blouse, ebony hairpin",
                "co_gai_bride": "festive crimson-and-gold brocade traditional Vietnamese wedding gown, bridal headscarf, ebony hairpin",
                "co_gai_married": "modest everyday brown-indigo linen blouse of a married village woman, ebony hairpin",
            },
            event_only_wardrobes=["co_gai_bride"],
            wardrobe_min_ticks={"co_gai_bride": 75, "co_gai_married": 76},
        ),
        "ba_hang_xom": CharacterProfile(
            char_id="ba_hang_xom",
            name="Bà Tám",
            voice_role=VoiceRole.ELDER.value,
            voice_profile_id="bac_hang_xom_ba_tam",
        ),
        "co_tu_hang_xom": CharacterProfile(
            char_id="co_tu_hang_xom",
            name="Cô Tư",
            voice_role=VoiceRole.FEMALE_LEAD.value,
            voice_profile_id="bac_hang_xom_co_tu",
        ),
        "peer_01_hung": CharacterProfile(
            char_id="peer_01_hung",
            name="Hùng",
            voice_role=VoiceRole.MALE_LEAD.value,
        ),
        "peer_07_hai": CharacterProfile(
            char_id="peer_07_hai",
            name="Hải",
            voice_role=VoiceRole.MALE_LEAD.value,
        ),
    }
    me_tl = CharacterAgeTimeline(
        character_id="me_giong",
        milestones=[
            AgeMilestone(
                from_tick=0,
                age_stage="me_giong_mother",
                chronological_age=36,
                visual_age_delta_en="warm young mother, jet black hair",
                vocal_pitch_semitones=0.0,
                vocal_cadence_rate=1.00,
            ),
            AgeMilestone(
                from_tick=40,
                age_stage="me_giong_farewell",
                chronological_age=39,
                visual_age_delta_en="weathered middle-aged mother, a few silver strands at temples",
                vocal_pitch_semitones=-0.35,
                vocal_cadence_rate=0.96,
            ),
            AgeMilestone(
                from_tick=72,
                age_stage="me_giong_grieving_wait",
                chronological_age=40,
                visual_age_delta_en="overnight half-grey hair, grief-stricken resilient mother weakening with cough",
                vocal_pitch_semitones=-0.70,
                vocal_cadence_rate=0.93,
            ),
            AgeMilestone(
                from_tick=80,
                age_stage="me_giong_final_peace",
                chronological_age=42,
                visual_age_delta_en="frail serene mother two years post-war in fine garment, half-grey hair",
                vocal_pitch_semitones=-1.05,
                vocal_cadence_rate=0.90,
            ),
        ],
    )
    return WorldBible(
        project_slug="thanh_giong_r5",
        title="Thánh Gióng — R5 Test",
        genre_id="historical_heroic",
        characters=chars,
        age_timelines={"me_giong": me_tl},
    )


class TestR5SchemaAndPersistence(unittest.TestCase):
    def test_new_dataclasses_and_story_memory_json_roundtrip(self) -> None:
        turn = DialogueTurn(
            turn_index=1,
            speaker_id="co_gai",
            speaker_name="Sen",
            speaker_role=VoiceRole.FEMALE_LEAD.value,
            text="Bác ơi, hôm nay cháu mang ít khoai sang biếu bác ạ.",
            voice_profile_id="bac_sen_co_gai",
            emotion_tag="cute_rustic",
            pause_after_ms=220,
            speaking_in_reality=True,
        )
        turn_rt = DialogueTurn.from_dict(json.loads(json.dumps(turn.to_dict(), ensure_ascii=False)))
        self.assertEqual(turn_rt, turn)

        cp = SceneCastPresence(
            char_id="ba_hang_xom",
            role_in_scene="speaker",
            entrance_cue="Bước từ ngõ tre vào sân",
            exit_cue="Chào rồi quay ra cổng",
            squad_group="village_neighbors",
        )
        cp_rt = SceneCastPresence.from_dict(json.loads(json.dumps(cp.to_dict(), ensure_ascii=False)))
        self.assertEqual(cp_rt, cp)

        vs = VoiceStateSnapshot(
            char_id="me_giong",
            timeline_tick=72,
            voice_profile_id="bac_me_giong_bac_dau",
            region=VoiceRegion.BAC.value,
            age_stage="me_giong_grieving_wait",
            pitch_semitones=-0.7,
            cadence_rate=0.93,
            voice_quality_tags=["restrained_grief"],
            episode_num=21,
            scene_id="scene_001",
        )
        vs_rt = VoiceStateSnapshot.from_dict(json.loads(json.dumps(vs.to_dict(), ensure_ascii=False)))
        self.assertEqual(vs_rt, vs)

        ss = SceneStateSnapshot(
            scene_id="scene_001",
            episode_num=21,
            timeline_tick=72,
            setting_key="village_home",
            location_epoch_id="epoch_peace",
            active_characters=["me_giong", "ba_hang_xom"],
            active_speakers=["me_giong", "ba_hang_xom"],
            battlefield_alive_roster=[],
            battlefield_fallen_roster=["peer_01_hung"],
            battlefield_detached_roster=[],
        )
        ss_rt = SceneStateSnapshot.from_dict(json.loads(json.dumps(ss.to_dict(), ensure_ascii=False)))
        self.assertEqual(ss_rt, ss)

        mem = StoryMemory(
            project_slug="tg_mem",
            scene_states={"ep_001::scene_001": ss, "ep_021::scene_001": ss},
            voice_states={"me_giong": vs},
            voice_history=[vs],
            age_snapshots={"me_giong": {0: "me_giong_mother", 72: "me_giong_grieving_wait"}},
            battlefield_roster_state={
                "alive": ["giong"],
                "fallen": ["peer_01_hung"],
                "detached": ["peer_07_hai"],
            },
        )
        raw_json = json.dumps(mem.to_dict(), ensure_ascii=False)
        parsed = json.loads(raw_json)
        # Simulate corrupted non-int key alongside valid tick keys
        parsed["age_snapshots"]["me_giong"]["bad_tick"] = "ignored"
        mem_rt = StoryMemory.from_dict(parsed)

        self.assertIn("ep_001::scene_001", mem_rt.scene_states)
        self.assertIn("ep_021::scene_001", mem_rt.scene_states)
        self.assertIn(72, mem_rt.age_snapshots["me_giong"])
        self.assertTrue(all(isinstance(k, int) for k in mem_rt.age_snapshots["me_giong"].keys()))
        self.assertEqual(mem_rt.age_snapshots["me_giong"][72], "me_giong_grieving_wait")
        self.assertEqual(mem_rt.battlefield_roster_state["fallen"], ["peer_01_hung"])
        self.assertEqual(mem_rt.battlefield_roster_state["detached"], ["peer_07_hai"])

    def test_legacy_v5_json_backward_compat_and_composite_key_idempotency(self) -> None:
        legacy_scene = SceneSpec.from_dict(
            {
                "scene_id": "scene_001",
                "scene_index": 1,
                "setting_key": "village_home",
                "narration_text": "Cảnh cũ V5.",
                "characters_present": ["me_giong"],
            }
        )
        self.assertEqual(legacy_scene.dialogue_turns, [])
        self.assertEqual(legacy_scene.cast_presence, [])
        self.assertEqual(legacy_scene.persisted_voice_states, {})

        legacy_char = CharacterProfile.from_dict({"char_id": "old_npc", "name": "Dân Làng"})
        self.assertEqual(legacy_char.entity_type, "human")
        self.assertFalse(legacy_char.no_physical_interaction)
        self.assertEqual(legacy_char.voice_profile_id, "")

        bible = _build_thanh_giong_bible()
        mem = StoryMemory(project_slug="tg_idemp")

        ep1 = EpisodePlan(
            episode_num=1,
            title="Tập 1",
            timeline_tick=10,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="village_home",
                    timeline_tick=10,
                    characters_present=["me_giong"],
                    dialogue_turns=[
                        DialogueTurn(
                            turn_index=0,
                            speaker_id="me_giong",
                            speaker_name="Mẹ Gióng",
                            speaker_role=VoiceRole.ELDER.value,
                            text="Con ăn thêm bát cơm nữa đi.",
                        )
                    ],
                )
            ],
        )
        ep2 = EpisodePlan(
            episode_num=2,
            title="Tập 2",
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",  # Same scene_id in different episode must NOT collide!
                    scene_index=1,
                    setting_key="village_home",
                    timeline_tick=72,
                    characters_present=["me_giong"],
                    dialogue_turns=[
                        DialogueTurn(
                            turn_index=0,
                            speaker_id="me_giong",
                            speaker_name="Mẹ Gióng",
                            speaker_role=VoiceRole.ELDER.value,
                            text="Mẹ vẫn phần cơm chờ con.",
                        )
                    ],
                )
            ],
        )
        story_engine.update_story_memory(mem, ep1, bible=bible)
        story_engine.update_story_memory(mem, ep2, bible=bible)
        # Re-run ep2 -> voice_history must remain idempotent (no duplicates!)
        story_engine.update_story_memory(mem, ep2, bible=bible)

        self.assertIn("ep_001::scene_001", mem.scene_states)
        self.assertIn("ep_002::scene_001", mem.scene_states)
        self.assertEqual(mem.scene_states["ep_001::scene_001"].timeline_tick, 10)
        self.assertEqual(mem.scene_states["ep_002::scene_001"].timeline_tick, 72)
        self.assertEqual(mem.age_snapshots["me_giong"][10], "me_giong_mother")
        self.assertEqual(mem.age_snapshots["me_giong"][72], "me_giong_grieving_wait")
        self.assertEqual(mem.age_stages["me_giong"], "me_giong_grieving_wait")
        self.assertEqual(len(mem.voice_history), 2)

        # Flashback episode must NOT overwrite linear age/voice/scene/roster states
        ep_fb = EpisodePlan(
            episode_num=99,
            title="Hồi ức",
            timeline_tick=72,
            is_flashback=True,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="village_home",
                    timeline_tick=72,
                    flashback_target_tick=10,
                    is_flashback=True,
                    characters_present=["me_giong"],
                )
            ],
        )
        story_engine.update_story_memory(mem, ep_fb, bible=bible)
        self.assertEqual(mem.age_stages["me_giong"], "me_giong_grieving_wait")
        self.assertNotIn("ep_099::scene_001", mem.scene_states)


class TestR5ContinuityRulesC1ToC4(unittest.TestCase):
    def test_c1_missing_speaker_and_cast_presence_mismatch(self) -> None:
        bible = _build_thanh_giong_bible()
        ep = EpisodePlan(
            episode_num=21,
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="village_home",
                    characters_present=["me_giong"],
                    cast_presence=[
                        SceneCastPresence(char_id="me_giong", role_in_scene="speaker"),
                        SceneCastPresence(char_id="ba_hang_xom", role_in_scene="active"),
                    ],
                    dialogue_turns=[
                        DialogueTurn(
                            turn_index=0,
                            speaker_id="co_gai",
                            speaker_name="Sen",
                            speaker_role=VoiceRole.FEMALE_LEAD.value,
                            text="Cháu chào bác ạ!",
                        )
                    ],
                )
            ],
        )
        issues = story_engine.audit_episode_continuity(ep, bible)
        codes = {it["code"] for it in issues}
        self.assertIn("missing_speaker_in_cast", codes)
        self.assertIn("cast_presence_mismatch", codes)
        with self.assertRaises(SceneCastContinuityError):
            story_engine.validate_episode_continuity(ep, bible, strict=True)

    def test_c2_no_silent_cast_teleport_across_village_cluster_and_cues_resolve(self) -> None:
        bible = _build_thanh_giong_bible()
        # Bad: Bà Tám disappears between village_home & banyan_gate at same tick without exit_cue,
        # and Sen appears without entrance_cue
        bad_ep = EpisodePlan(
            episode_num=21,
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="village_home",
                    timeline_tick=72,
                    characters_present=["me_giong", "ba_hang_xom"],
                    cast_presence=[
                        SceneCastPresence(char_id="me_giong", role_in_scene="speaker"),
                        SceneCastPresence(char_id="ba_hang_xom", role_in_scene="speaker", exit_cue=""),
                    ],
                ),
                SceneSpec(
                    scene_id="scene_002",
                    scene_index=2,
                    setting_key="banyan_gate",
                    timeline_tick=72,
                    characters_present=["me_giong", "co_gai"],
                    cast_presence=[
                        SceneCastPresence(char_id="me_giong", role_in_scene="active"),
                        SceneCastPresence(char_id="co_gai", role_in_scene="speaker", entrance_cue=""),
                    ],
                ),
            ],
        )
        issues = story_engine.audit_episode_continuity(bad_ep, bible)
        c2_chars = {it["char_id"] for it in issues if it["code"] == "no_silent_cast_teleport"}
        self.assertEqual(c2_chars, {"ba_hang_xom", "co_gai"})

        # Good: explicit exit_cue + entrance_cue yields 0 issues
        good_ep = EpisodePlan.from_dict(bad_ep.to_dict())
        good_ep.scenes[0].cast_presence[1].exit_cue = "Bà Tám chào rồi ra cổng"
        good_ep.scenes[1].cast_presence[1].entrance_cue = "Sen xách giỏ bước tới gốc đa"
        self.assertEqual(story_engine.validate_episode_continuity(good_ep, bible, strict=True), [])

        # Cross-episode check via StoryMemory: if ep 22 scene_001 introduces co_tu without entrance_cue at same tick/cluster
        mem = StoryMemory(project_slug="c2_mem")
        story_engine.update_story_memory(mem, good_ep, bible=bible)
        next_ep = EpisodePlan(
            episode_num=22,
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="banyan_gate",
                    timeline_tick=72,
                    characters_present=["me_giong", "co_gai", "co_tu_hang_xom"],
                    cast_presence=[
                        SceneCastPresence(char_id="me_giong", role_in_scene="active"),
                        SceneCastPresence(char_id="co_gai", role_in_scene="active"),
                        SceneCastPresence(char_id="co_tu_hang_xom", role_in_scene="speaker", entrance_cue=""),
                    ],
                )
            ],
        )
        cross_issues = story_engine.audit_episode_continuity(next_ep, bible, mem)
        self.assertTrue(any(it["code"] == "no_silent_cast_teleport" and it["char_id"] == "co_tu_hang_xom" for it in cross_issues))

    def test_c3_spirit_no_physical_interaction_in_continuity_and_shot_director(self) -> None:
        bible = _build_thanh_giong_bible()
        bad_ep = EpisodePlan(
            episode_num=22,
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="village_home",
                    timeline_tick=72,
                    characters_present=["me_giong", "giong_spirit"],
                    cast_presence=[
                        SceneCastPresence(char_id="me_giong", role_in_scene="active"),
                        SceneCastPresence(char_id="giong_spirit", role_in_scene="spirit_silent"),
                    ],
                    dialogue_turns=[
                        DialogueTurn(
                            turn_index=0,
                            speaker_id="giong_spirit",
                            speaker_name="Hồn Gióng",
                            speaker_role=VoiceRole.MALE_LEAD.value,
                            text="Mẹ ơi con đây.",
                            speaking_in_reality=True,
                        )
                    ],
                )
            ],
        )
        issues = story_engine.audit_episode_continuity(bad_ep, bible)
        self.assertTrue(any(it["rule"] == "C3" and it["code"] == "no_physical_interaction" for it in issues))

        # ShotDirector flags spirit physical verbs in visual_prompt
        director = ShotDirector()
        spirit_sc = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            setting_key="village_home",
            timeline_tick=72,
            characters_present=["me_giong", "giong_spirit"],
            visual_prompt="Hồn Gióng hugs and touches me_giong's shoulder gently",
            narration_text="",
            dialogue_turns=[
                DialogueTurn(
                    turn_index=0,
                    speaker_id="giong_spirit",
                    speaker_name="Hồn Gióng",
                    text="...",
                    speaking_in_reality=False,
                )
            ],
        )
        shots = director.split_scene_into_shots(spirit_sc, 4.0, bible=bible)
        self.assertEqual(len(shots), 1)
        self.assertIn("spirit_physical_interaction", shots[0].defect_reason)

        # Clean silent spirit observation passes both ShotDirector & C3
        clean_ep = EpisodePlan(
            episode_num=22,
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="village_home",
                    timeline_tick=72,
                    characters_present=["me_giong", "giong_spirit"],
                    cast_presence=[
                        SceneCastPresence(char_id="me_giong", role_in_scene="active"),
                        SceneCastPresence(char_id="giong_spirit", role_in_scene="spirit_silent"),
                    ],
                    visual_prompt="Translucent spectral figure of Giong standing silently behind mother in evening mist",
                    dialogue_turns=[
                        DialogueTurn(
                            turn_index=0,
                            speaker_id="giong_spirit",
                            speaker_name="Hồn Gióng",
                            text="",
                            speaking_in_reality=False,
                        )
                    ],
                )
            ],
        )
        self.assertEqual(story_engine.validate_episode_continuity(clean_ep, bible, strict=True), [])
        clean_shots = director.split_scene_into_shots(clean_ep.scenes[0], 4.0, bible=bible)
        self.assertEqual(clean_shots[0].defect_reason, "")

    def test_c4_battlefield_squad_sync_blocks_resurrection_and_detached_until_rejoin(self) -> None:
        bible = _build_thanh_giong_bible()
        mem = StoryMemory(project_slug="c4_sync")
        ep_breakout1 = EpisodePlan(
            episode_num=13,
            timeline_tick=50,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="burning_mountain_ring",
                    timeline_tick=50,
                    characters_present=["giong", "peer_01_hung", "peer_07_hai"],
                    battlefield_alive_roster=["giong"],
                    battlefield_fallen_roster=["peer_01_hung"],
                    battlefield_detached_roster=["peer_07_hai"],
                )
            ],
        )
        story_engine.update_story_memory(mem, ep_breakout1, bible=bible)

        # Next episode tries to resurrect fallen peer_01_hung & bring back detached peer_07_hai without rejoin
        ep_bad = EpisodePlan(
            episode_num=14,
            timeline_tick=50,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="blood_breakout_pass",
                    timeline_tick=50,
                    characters_present=["giong", "peer_01_hung"],
                    battlefield_alive_roster=["giong", "peer_01_hung", "peer_07_hai"],
                )
            ],
        )
        issues = story_engine.audit_episode_continuity(ep_bad, bible, mem)
        codes = {it["code"] for it in issues}
        self.assertIn("fallen_character_reappeared", codes)
        self.assertIn("battlefield_squad_sync", codes)

        # Flashback of fallen peer_01_hung at tick 10 is allowed
        ep_fb = EpisodePlan(
            episode_num=14,
            timeline_tick=50,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="banyan_gate",
                    timeline_tick=50,
                    is_flashback=True,
                    flashback_target_tick=10,
                    characters_present=["giong", "peer_01_hung"],
                )
            ],
        )
        self.assertEqual(story_engine.validate_episode_continuity(ep_fb, bible, mem, strict=True), [])

        # Explicit rejoin removes peer_07_hai from detached
        ep_rejoin = EpisodePlan(
            episode_num=16,
            timeline_tick=50,
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    setting_key="duel_scorched_clearing",
                    timeline_tick=50,
                    characters_present=["giong", "peer_07_hai"],
                    cast_presence=[
                        SceneCastPresence(char_id="giong", role_in_scene="active"),
                        SceneCastPresence(
                            char_id="peer_07_hai",
                            role_in_scene="active",
                            entrance_cue="Hải dẫn viện binh hợp quân trở lại",
                            squad_group="rejoin",
                        ),
                    ],
                    battlefield_alive_roster=["giong", "peer_07_hai"],
                )
            ],
        )
        self.assertEqual(story_engine.validate_episode_continuity(ep_rejoin, bible, mem, strict=True), [])

    def test_c5_wardrobe_event_guard_blocks_premature_or_leaked_wedding_dress_and_reverts_to_daily(self) -> None:
        from making_movie.quota_bridge import WardrobeAssetLibrary

        bible = _build_thanh_giong_bible()
        mem = StoryMemory(project_slug="thanh_giong_r5")
        sd = ShotDirector()

        # 1. Premature wedding dress before tick=75 must fail C5
        ep_premature = EpisodePlan(
            episode_num=21,
            timeline_tick=72,
            scenes=[
                SceneSpec(
                    scene_id="sc_55",
                    scene_index=1,
                    setting_key="banyan_gate",
                    timeline_tick=72,
                    characters_present=["me_giong", "co_gai"],
                    character_wardrobe_overrides={"co_gai": "co_gai_bride"},
                )
            ],
        )
        issues_pre = story_engine.audit_episode_continuity(ep_premature, bible, mem)
        self.assertIn("premature_wardrobe_before_tick", {it["code"] for it in issues_pre})

        # 2. Daily postwar -> Wedding event (sc_58, tick=75) -> Subsequent scene reverts to daily wear
        ep_valid = EpisodePlan(
            episode_num=23,
            timeline_tick=75,
            scenes=[
                SceneSpec(
                    scene_id="sc_57",
                    scene_index=1,
                    setting_key="banyan_gate",
                    timeline_tick=72,
                    characters_present=["me_giong", "co_gai"],
                    character_wardrobe_overrides={"co_gai": "co_gai_postwar"},
                ),
                SceneSpec(
                    scene_id="sc_58",
                    scene_index=2,
                    setting_key="banyan_gate",
                    timeline_tick=75,
                    characters_present=["me_giong", "co_gai"],
                    character_wardrobe_overrides={"co_gai": "co_gai_bride"},
                    shots=[
                        ShotSpec(
                            shot_id="sc_58_shot_01",
                            scene_id="sc_58",
                            scene_cut_reset=True,
                            characters_present=["me_giong", "co_gai"],
                            character_wardrobe_overrides={"co_gai": "co_gai_bride"},
                        )
                    ],
                ),
                SceneSpec(
                    scene_id="sc_61_no_explicit",
                    scene_index=3,
                    setting_key="banyan_gate",
                    timeline_tick=80,
                    characters_present=["me_giong", "co_gai"],
                    shots=[ShotSpec(shot_id="sc_61_shot_01", scene_id="sc_61_no_explicit", scene_cut_reset=True)],
                ),
            ],
        )
        self.assertEqual(story_engine.validate_episode_continuity(ep_valid, bible, mem, strict=True), [])
        sd.direct_episode(ep_valid, [6.0, 6.0, 6.0], bible=bible, memory=mem)

        # Wedding scene shot gets co_gai_bride; next scene automatically reverts to co_gai_postwar (NOT co_gai_bride!)
        self.assertEqual(ep_valid.scenes[1].shots[0].character_wardrobe_overrides.get("co_gai"), "co_gai_bride")
        self.assertEqual(ep_valid.scenes[2].shots[0].character_wardrobe_overrides.get("co_gai"), "co_gai_postwar")
        prompt_wedding = sd.build_shot_video_prompt(ep_valid.scenes[1].shots[0], ep_valid.scenes[1], bible=bible, memory=mem)
        prompt_after = sd.build_shot_video_prompt(ep_valid.scenes[2].shots[0], ep_valid.scenes[2], bible=bible, memory=mem)
        self.assertIn("festive crimson-and-gold brocade traditional Vietnamese wedding gown", prompt_wedding)
        self.assertNotIn("wedding gown", prompt_after)
        self.assertIn("modest everyday brown linen peasant blouse", prompt_after)

        story_engine.update_story_memory(mem, ep_valid, bible=bible)
        self.assertEqual(mem.wardrobe_states.get("co_gai"), "co_gai_postwar")
        self.assertEqual(mem.scene_states["ep_023::sc_58"].active_wardrobes.get("co_gai"), "co_gai_bride")

        # 3. Attempting to wear event-only co_gai_bride again in ep_024 (tick=80) is caught as event_wardrobe_leak
        ep_leak = EpisodePlan(
            episode_num=24,
            timeline_tick=80,
            scenes=[
                SceneSpec(
                    scene_id="sc_61",
                    scene_index=1,
                    setting_key="banyan_gate",
                    timeline_tick=80,
                    characters_present=["me_giong", "co_gai"],
                    character_wardrobe_overrides={"co_gai": "co_gai_bride"},
                )
            ],
        )
        issues_leak = story_engine.audit_episode_continuity(ep_leak, bible, mem)
        self.assertIn("event_wardrobe_leak", {it["code"] for it in issues_leak})

        # 4. WardrobeAssetLibrary renders catalog description cleanly
        with tempfile.TemporaryDirectory() as td:
            wlib = WardrobeAssetLibrary(Path(td))
            p_path = wlib.get_or_build_passport(
                bible.characters["co_gai"],
                age_stage="young",
                wardrobe_state_id="co_gai_married",
                persist=True,
            )
            self.assertIsNotNone(p_path)
            self.assertTrue(p_path.is_file())


class TestR4NorthernVoicesAgingAndDSP(unittest.TestCase):
    def test_22_regional_locked_plus_npc_catalog_and_northern_baseline(self) -> None:
        self.assertEqual(len(audio_engine.REGIONAL_VOICE_CATALOG), 22)
        self.assertEqual(len(audio_engine.list_voice_profiles(include_npc=False)), 22)
        with_npc = audio_engine.list_voice_profiles(include_npc=True)
        self.assertGreater(len(with_npc), 22)
        self.assertEqual(ProjectConfig(project_slug="p").default_voice_region, VoiceRegion.BAC.value)

        sen = audio_engine.resolve_voice_profile(
            VoiceRole.FEMALE_LEAD.value,
            char_id="co_gai",
            region=VoiceRegion.BAC.value,
        )
        self.assertEqual(sen.profile_id, "bac_sen_co_gai")
        self.assertEqual(sen.region, VoiceRegion.BAC.value)
        self.assertEqual(sen.gender, VoiceGender.FEMALE.value)
        self.assertEqual(sen.age_group, VoiceAgeGroup.YOUNG.value)

        # Age-differentiated NPC lookups
        child_cry = audio_engine.resolve_voice_profile(VoiceRole.NARRATOR.value, char_id="tre_em_khoc_ba")
        child_play = audio_engine.resolve_voice_profile(VoiceRole.NARRATOR.value, char_id="tre_em_thanh_binh")
        ba_tam = audio_engine.resolve_voice_profile(VoiceRole.ELDER.value, char_id="ba_hang_xom")
        co_tu = audio_engine.resolve_voice_profile(VoiceRole.FEMALE_LEAD.value, char_id="co_tu_hang_xom")
        quan = audio_engine.resolve_voice_profile(VoiceRole.VILLAIN.value, char_id="quan_dia_phuong")
        self.assertEqual(child_cry.profile_id, "bac_tre_em_khoc")
        self.assertEqual(child_play.profile_id, "bac_tre_em_vui")
        self.assertEqual(ba_tam.profile_id, "bac_hang_xom_ba_tam")
        self.assertEqual(co_tu.profile_id, "bac_hang_xom_co_tu")
        self.assertEqual(quan.profile_id, "bac_quan_tham_huyen")

        # Deterministic peer micro-variation
        _p1, d1, s1, _st1 = audio_engine.resolve_character_voice_at_tick("peer_01_hung", 30)
        _p7, d7, s7, _st7 = audio_engine.resolve_character_voice_at_tick("peer_07_hai", 30)
        self.assertTrue(d1 != d7 or s1 != s7)

    def test_progressive_me_giong_aging_produces_measurably_distinct_wavs(self) -> None:
        bible = _build_thanh_giong_bible()
        cfg = ProjectConfig(project_slug="me_aging", default_voice_region=VoiceRegion.BAC.value)
        sample_text = "Con ăn cho no rồi nghỉ ngơi đi con, mẹ vẫn đợi ngoài cổng làng."
        ticks = (10, 50, 72, 80)
        expected_profiles = (
            "bac_me_giong_tre",
            "bac_me_giong_chinh_chien",
            "bac_me_giong_bac_dau",
            "bac_me_giong_an_nhien",
        )
        metrics: list[tuple[float, float, float, float]] = []
        with tempfile.TemporaryDirectory() as td:
            for tick, exp_pid in zip(ticks, expected_profiles):
                prof, pitch_d, speed_m, stage = audio_engine.resolve_character_voice_at_tick(
                    "me_giong", tick, bible=bible, config=cfg
                )
                self.assertEqual(prof.profile_id, exp_pid)
                out_w, dur, backend = audio_engine.synthesize_scene_voice(
                    sample_text,
                    VoiceRole.ELDER.value,
                    Path(td) / f"me_tick_{tick}.wav",
                    allow_network_tts=False,
                    voice_profile=prof,
                    pitch_semitones=pitch_d,
                    speed_rate=speed_m,
                )
                self.assertEqual(backend, "offline_cadence_wav")
                samples, sr = _read_wav_mono_f32(out_w)
                peak_hz, centroid_hz, hi_ratio = _spectral_metrics(samples, sr)
                metrics.append((dur, peak_hz, centroid_hz, hi_ratio))

        # Verify progressive aging slows cadence (longer duration) and lowers F0/centroid
        self.assertGreater(metrics[3][0], metrics[0][0])  # tick 80 slower than tick 10
        self.assertGreater(metrics[0][1], metrics[3][1])  # tick 10 higher F0 peak than tick 80
        self.assertGreater(metrics[0][2], metrics[3][2])  # tick 10 brighter centroid than tick 80
        # All 4 stages have distinct spectral centroids / F0
        self.assertEqual(len({round(m[2], 2) for m in metrics}), 4)

    def test_pure_numpy_prosody_breath_pause_and_age_timbre_dsp(self) -> None:
        fmt = audio_engine._format_vietnamese_prosody_text("Con đi nhé…đừng lo — mẹ vẫn khỏe!")
        self.assertIn("...", fmt)
        self.assertNotIn("—", fmt)

        sr = 44100
        t = np.arange(sr, dtype=np.float32) / float(sr)
        # Mix 200Hz fundamental + 6000Hz harmonic
        tone = (0.4 * np.sin(2.0 * np.pi * 200.0 * t) + 0.4 * np.sin(2.0 * np.pi * 6000.0 * t)).astype(np.float32)
        paused = audio_engine._insert_natural_breath_pauses(tone, sample_rate=sr, pause_ms=220, seed=7, trailing=True)
        self.assertEqual(paused.shape[0], sr + int(round(0.22 * sr)))
        # Room-tone tail must not be dead digital zero
        tail_rms = float(np.sqrt(np.mean(np.square(paused[sr:]))))
        self.assertGreater(tail_rms, 1e-5)

        elder = audio_engine._apply_age_timbre_dsp(tone, sample_rate=sr, age_group="elder", emotion_tag="restrained_grief")
        youth = audio_engine._apply_age_timbre_dsp(tone, sample_rate=sr, age_group="young", emotion_tag="cute_rustic")
        _, _, elder_hi = _spectral_metrics(elder, sr)
        _, _, youth_hi = _spectral_metrics(youth, sr)
        self.assertLess(elder_hi, youth_hi)


class TestR3R4PipelineAndCliAppIntegration(unittest.TestCase):
    def test_manual_override_preserved_and_multi_turn_render_plus_repair_shot(self) -> None:
        bible = _build_thanh_giong_bible()
        cfg = ProjectConfig(
            project_slug="r5_pipe",
            title="R5 Pipeline",
            default_voice_region=VoiceRegion.BAC.value,
            voice_profile_overrides={"co_gai": "nam_nu_tre"},  # manual override must NOT be clobbered!
        )
        sc_ovr = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            speaker_role=VoiceRole.FEMALE_LEAD.value,
            speaker_name="Sen",
            characters_present=["co_gai"],
            timeline_tick=75,
        )
        prof, _reg, _pd, _cr = render_pipeline._resolve_scene_voice_aging(cfg, sc_ovr, bible=bible)
        self.assertIsNotNone(prof)
        self.assertEqual(prof.profile_id, "nam_nu_tre")

        # Multi-turn synthesis skips speaking_in_reality=False and delegates to synthesize_scene_voice
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg.data_root = str(data_root)
            cfg.voice_profile_overrides = {}
            mem = StoryMemory(project_slug=cfg.project_slug)
            sc = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                setting_key="banyan_gate",
                timeline_tick=72,
                target_duration_sec=3.0,
                characters_present=["me_giong", "co_gai", "giong_spirit"],
                dialogue_turns=[
                    DialogueTurn(
                        turn_index=0,
                        speaker_id="me_giong",
                        speaker_name="Mẹ Gióng",
                        speaker_role=VoiceRole.ELDER.value,
                        text="Sen đấy à cháu?",
                        emotion_tag="restrained_grief",
                        speaking_in_reality=True,
                    ),
                    DialogueTurn(
                        turn_index=1,
                        speaker_id="co_gai",
                        speaker_name="Sen",
                        speaker_role=VoiceRole.FEMALE_LEAD.value,
                        text="Dạ cháu chào bác ạ.",
                        emotion_tag="cute_rustic",
                        speaking_in_reality=True,
                    ),
                    DialogueTurn(
                        turn_index=2,
                        speaker_id="giong_spirit",
                        speaker_name="Hồn Gióng",
                        speaker_role=VoiceRole.MALE_LEAD.value,
                        text="Silent spirit thought",
                        speaking_in_reality=False,
                    ),
                ],
                shots=[
                    ShotSpec(
                        shot_id="scene_001_shot_01",
                        scene_id="scene_001",
                        shot_index=1,
                        duration_sec=1.5,
                        audio_slice_start=0.0,
                        audio_slice_end=1.5,
                        characters_present=["me_giong", "co_gai"],
                    ),
                    ShotSpec(
                        shot_id="scene_001_shot_02",
                        scene_id="scene_001",
                        shot_index=2,
                        duration_sec=1.5,
                        audio_slice_start=1.5,
                        audio_slice_end=3.0,
                        characters_present=["co_gai"],
                    ),
                ],
            )
            ep = EpisodePlan(episode_num=21, title="Tập 21", timeline_tick=72, scenes=[sc])

            orig_synth = audio_engine.synthesize_scene_voice
            calls: list[tuple[str, str]] = []

            def _spy_synth(text, role, out_audio, **kwargs):
                vp = kwargs.get("voice_profile")
                calls.append((vp.profile_id if vp else "", text))
                return orig_synth(text, role, out_audio, **kwargs)

            with mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_spy_synth):
                out_wav, dur, backend, timings = audio_engine.synthesize_scene_dialogue_turns(
                    sc,
                    Path(td) / "turn_mix.wav",
                    config=cfg,
                    bible=bible,
                    memory=mem,
                    episode_plan=ep,
                    allow_network_tts=False,
                )
            self.assertTrue(out_wav.is_file())
            self.assertGreater(dur, 2.0)
            self.assertIn("offline_cadence_wav", backend)
            self.assertEqual(len(calls), 2)
            self.assertEqual([c[0] for c in calls], ["bac_me_giong_bac_dau", "bac_sen_co_gai"])
            self.assertEqual([t["speaker_id"] for t in timings], ["me_giong", "co_gai"])
            self.assertEqual(sc.persisted_age_stages.get("me_giong"), "me_giong_grieving_wait")
            self.assertIn("ep_021", f"ep_{ep.episode_num:03d}")

            # End-to-end render_episode + repair_shot compatibility
            cfg.burn_subtitles = False
            cfg.min_free_gib = 0.0
            story_engine.save_storyboard(ep, Path(td) / cfg.project_slug / "episodes" / "ep_021" / "storyboard.json")
            from making_movie import video_motion_router

            def _fake_resolve(shot, *args, **kwargs):
                mp4 = Path(td) / f"{shot.shot_id}.mp4"
                render_pipeline._render_nonrigid_mock_clip(
                    mp4,
                    width=320,
                    height=180,
                    fps=12,
                    duration_sec=float(shot.duration_sec),
                )
                return "tier2_flow_studio", mp4

            with (
                mock.patch.object(video_motion_router, "resolve_shot_video", side_effect=_fake_resolve),
                mock.patch.object(story_engine, "ensure_character_portraits", return_value={}),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    ep,
                    memory=mem,
                    allow_network_tts=False,
                    enforce_qa=False,
                    prefer_nvenc=False,
                )
                self.assertTrue(res.ok)
                self.assertTrue(Path(res.output_mp4).is_file())

                mem_disk = StoryMemory.from_dict(
                    json.loads((Path(td) / cfg.project_slug / "story_memory.json").read_text(encoding="utf-8"))
                )
                self.assertIn("ep_021::scene_001", mem_disk.scene_states)
                self.assertIn(72, mem_disk.age_snapshots["me_giong"])
                me_vs = mem_disk.voice_states["me_giong"]
                self.assertEqual(me_vs.voice_profile_id, "bac_me_giong_bac_dau")
                self.assertNotEqual(me_vs.pitch_semitones, 0.0)
                self.assertLess(me_vs.cadence_rate, 1.0)
                self.assertEqual(me_vs.age_stage, "me_giong_grieving_wait")
                self.assertEqual(me_vs.region, "bac")
                self.assertTrue(me_vs.voice_quality_tags)
                self.assertIn("bac", me_vs.voice_quality_tags)
                self.assertIn("elder", me_vs.voice_quality_tags)

                sen_vs = mem_disk.voice_states["co_gai"]
                self.assertEqual(sen_vs.voice_profile_id, "bac_sen_co_gai")
                self.assertAlmostEqual(sen_vs.pitch_semitones, 4.5, places=3)
                self.assertGreater(sen_vs.cadence_rate, 1.0)
                self.assertEqual(sen_vs.region, "bac")
                self.assertIn("bac", sen_vs.voice_quality_tags)
                self.assertIn("young", sen_vs.voice_quality_tags)
                self.assertIn("me_giong", ep.scenes[0].persisted_voice_states)
                self.assertIn("co_gai", ep.scenes[0].persisted_voice_states)

                # Remove _voice.* so repair_shot Mode B exercises _synthesize_scene_audio_with_turns fallback
                for vp in (Path(td) / cfg.project_slug / "episodes" / "ep_021" / "audio").glob("scene_001_voice*"):
                    vp.unlink()
                rep = render_pipeline.repair_shot(
                    cfg,
                    bible,
                    21,
                    "scene_001_shot_01",
                    memory=mem_disk,
                    target_duration_sec=1.8,
                    allow_network_tts=False,
                    enforce_qa=False,
                    prefer_nvenc=False,
                )
                self.assertTrue(rep.ok)
                self.assertTrue(Path(rep.output_mp4).is_file())

    def test_cli_13_subcommands_list_voices_and_validate_continuity(self) -> None:
        parser = cli.build_parser("vi")
        sub_actions = [a for a in parser._actions if hasattr(a, "choices") and isinstance(a.choices, dict)]
        self.assertTrue(sub_actions)
        cmds = set(sub_actions[0].choices.keys())
        self.assertEqual(len(cmds), 13)
        self.assertEqual(
            cmds,
            {
                "analyze-ref",
                "init-project",
                "plan-episode",
                "export-flow-pack",
                "render-episode",
                "stitch-marathon",
                "demo-pilot",
                "flow-slots",
                "launch-flow-slot",
                "render-sample-30s",
                "flow-accounts",
                "backup",
                "repair-shot",
            },
        )

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli.main(["init-project", "--list-voices", "--include-npc", "--json"])
        self.assertEqual(rc, 0)
        listed = json.loads(buf.getvalue())
        ids = {row["profile_id"] for row in listed}
        self.assertIn("bac_sen_co_gai", ids)
        self.assertIn("bac_me_giong_bac_dau", ids)

        with tempfile.TemporaryDirectory() as td:
            rc_init = cli.main(
                [
                    "init-project",
                    "--slug",
                    "cli_c",
                    "--title",
                    "CLI Continuity",
                    "--genre",
                    "historical_heroic",
                    "--data-root",
                    td,
                ]
            )
            self.assertEqual(rc_init, 0)
            bad_sb = Path(td) / "bad_sb.json"
            bad_sb.write_text(
                json.dumps(
                    {
                        "episode_num": 1,
                        "title": "Bad Ep",
                        "scenes": [
                            {
                                "scene_id": "scene_001",
                                "scene_index": 1,
                                "setting_key": "village_home",
                                "characters_present": ["lam_hao"],
                                "dialogue_turns": [
                                    {
                                        "turn_index": 0,
                                        "speaker_id": "to_linh_nhi",
                                        "speaker_name": "Tô Linh Nhi",
                                        "speaker_role": "female_lead",
                                        "text": "Missing speaker!",
                                        "speaking_in_reality": True,
                                    }
                                ],
                            }
                        ],
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            with self.assertRaises(SceneCastContinuityError):
                cli.main(
                    [
                        "plan-episode",
                        "--slug",
                        "cli_c",
                        "--data-root",
                        td,
                        "--storyboard",
                        str(bad_sb),
                        "--strict-continuity",
                    ]
                )

    def test_app_tab2_bible_viewer_and_tab5_npc_voice_menu(self) -> None:
        import app as app_mod

        bible = _build_thanh_giong_bible()
        mem = StoryMemory(
            project_slug="ui_test",
            scene_states={
                "ep_021::scene_001": SceneStateSnapshot(
                    scene_id="scene_001",
                    episode_num=21,
                    timeline_tick=72,
                    setting_key="village_home",
                    active_characters=["me_giong", "ba_hang_xom"],
                    active_speakers=["me_giong"],
                )
            },
            voice_states={
                "me_giong": VoiceStateSnapshot(
                    char_id="me_giong",
                    timeline_tick=72,
                    voice_profile_id="bac_me_giong_bac_dau",
                    age_stage="me_giong_grieving_wait",
                )
            },
            age_snapshots={"me_giong": {10: "me_giong_mother", 72: "me_giong_grieving_wait"}},
        )

        class _DummyVar:
            def __init__(self, val):
                self._val = val

            def get(self):
                return self._val

            def set(self, val):
                self._val = val

        class _DummyMenu:
            def __init__(self):
                self.values = []

            def configure(self, **kwargs):
                if "values" in kwargs:
                    self.values = list(kwargs["values"])

        class _DummyBox:
            def __init__(self):
                self.content = ""

            def delete(self, *_args):
                self.content = ""

            def insert(self, _idx, text):
                self.content += text

        class _DummyDispatcher:
            def post(self, fn):
                fn()

        dummy = object.__new__(app_mod.MakingMovieStudioApp)
        dummy.current_lang = "vi"
        dummy.dispatcher = _DummyDispatcher()
        dummy.bible_viewer = _DummyBox()
        dummy.var_voice_region = _DummyVar(VoiceRegion.BAC.value)
        dummy.var_voice_gender = _DummyVar(VoiceGender.FEMALE.value)
        dummy.var_voice_age = _DummyVar(VoiceAgeGroup.YOUNG.value)
        dummy.var_include_npc_voices = _DummyVar(True)
        dummy.var_voice_preset = _DummyVar("")
        dummy.voice_preset_menu = _DummyMenu()

        dummy._refresh_bible_viewer(bible, mem)
        self.assertIn("ep_021::scene_001", dummy.bible_viewer.content)
        self.assertIn("bac_me_giong_bac_dau", dummy.bible_viewer.content)
        self.assertIn("tick72->me_giong_grieving_wait", dummy.bible_viewer.content)

        dummy._refresh_voice_preset_menu()
        self.assertIn("bac_sen_co_gai", dummy.voice_preset_menu.values)
        self.assertIn("bac_me_giong_tre", dummy.voice_preset_menu.values)


class TestR5ArchitecturalGuards(unittest.TestCase):
    def test_no_forbidden_imports_across_repo(self) -> None:
        forbidden = {"cv2", "scipy", "pytest", "gradio_client"}
        targets = (
            list((REPO_ROOT / "making_movie").rglob("*.py"))
            + list((REPO_ROOT / "tests").rglob("*.py"))
            + [REPO_ROOT / "app.py", REPO_ROOT / "cli.py"]
        )
        hits: list[tuple[str, int, str]] = []
        for path in targets:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top = alias.name.split(".")[0]
                        if top in forbidden:
                            hits.append((str(path), node.lineno, top))
                elif isinstance(node, ast.ImportFrom) and node.module:
                    top = node.module.split(".")[0]
                    if top in forbidden:
                        hits.append((str(path), node.lineno, top))
        self.assertEqual(hits, [])

    def test_lazy_init_tk_free_i18n_headless_app_and_10_presets(self) -> None:
        self.assertEqual(len(presets.BUILTIN_PRESETS), 10)
        i18n_tree = ast.parse((REPO_ROOT / "making_movie" / "i18n.py").read_text(encoding="utf-8"))
        for node in ast.walk(i18n_tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    self.assertNotIn(alias.name.split(".")[0], {"tkinter", "customtkinter"})
            elif isinstance(node, ast.ImportFrom) and node.module:
                self.assertNotIn(node.module.split(".")[0], {"tkinter", "customtkinter"})

        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                "-X",
                "utf8",
                "-c",
                (
                    "import sys, tkinter, making_movie; "
                    "assert 'making_movie.i18n' not in sys.modules; "
                    "assert 'making_movie.audio_engine' not in sys.modules; "
                    "import app; "
                    "assert tkinter._default_root is None; "
                    "assert app.APP_GEOMETRY == '1280x800'; "
                    "assert len(app.TAB_NAMES) == 6; "
                    "print('R5_GUARDS_OK')"
                ),
            ],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        self.assertIn("R5_GUARDS_OK", proc.stdout)


class TestR1R2DossierAudit(unittest.TestCase):
    DOSSIER_DIR = REPO_ROOT / "docs" / "thanh_giong_90m"
    DOSSIER_FILES = (
        "00_TONG_QUAN_KE_HOACH_SAN_XUAT.md",
        "01_NGUYEN_TAC_VA_PIPELINE_KICH_BAN.md",
        "02_PHAN_TICH_MAKINGMOVIE_V5_VA_LENH_MOI.md",
        "03_HE_THONG_NHAN_VAT_VA_NHAT_QUAN_HINH_ANH.md",
        "04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md",
        "05_KE_HOACH_DIEN_XUAT_KHUNG_CANH_VA_THOI_GIAN.md",
    )

    @staticmethod
    def _parse_04_scenes(text04: str) -> dict[str, dict]:
        import re

        parts = re.split(r"(?=^#### CẢNH `sc_\d+`)", text04, flags=re.M)
        out: dict[str, dict] = {}
        for blk in parts:
            m_hdr = re.match(r"^#### CẢNH `(sc_\d+)`", blk)
            if not m_hdr:
                continue
            sc_id = m_hdr.group(1)
            m_meta = re.search(
                r"Mã tập:\*\*\s*`(ep_\d+)`\s*\|\s*\*\*Thời lượng:\*\*\s*`(\d+)\s*giây`\s*\|\s*\*\*Số shots:\*\*\s*`(\d+)`",
                blk,
            )
            m_chars = re.search(r"-\s*\*\*Nhân vật \(`char_id`\):\*\*\s*(.+)", blk)
            chars_raw = m_chars.group(1) if m_chars else ""
            char_ids = set(re.findall(r"`([a-z0-9_]+)`", chars_raw))
            speakers = re.findall(r"-\s*\*\*`([a-z0-9_]+)`(?:\s*\([^)]*\))?:\*\*", blk)
            out[sc_id] = {
                "episode": m_meta.group(1) if m_meta else "",
                "seconds": int(m_meta.group(2)) if m_meta else -1,
                "shots": int(m_meta.group(3)) if m_meta else -1,
                "chars_raw": chars_raw,
                "char_ids": char_ids,
                "speakers": speakers,
                "body": blk,
            }
        return out

    @staticmethod
    def _parse_05_scenes(text05: str) -> dict[str, dict]:
        import re

        out: dict[str, dict] = {}
        for line in text05.splitlines():
            m = re.match(
                r"^\|\s*`(sc_\d+)`\s*\|\s*`(ep_\d+)`\s*\|\s*`(TIER_[SAB])`\s*\|\s*`(\d+)`\s*\|",
                line,
            )
            if not m:
                continue
            cols = [c.strip() for c in line.strip("|").split("|")]
            sc_id = m.group(1)
            sec = int(cols[5].strip("`"))
            shots_m = re.match(r"`(\d+)`", cols[6])
            shots = int(shots_m.group(1)) if shots_m else -1
            ch_col = cols[7].split("·")[0]
            char_ids = set(re.findall(r"`([a-z0-9_]+)`", ch_col))
            out[sc_id] = {
                "episode": m.group(2),
                "tier": m.group(3),
                "tick": int(m.group(4)),
                "seconds": sec,
                "shots": shots,
                "chars_raw": ch_col,
                "char_ids": char_ids,
            }
        return out

    def test_dossier_utf8_no_bom_and_zero_forbidden_phrasings(self) -> None:
        import re

        forbidden = (
            "trai Phù Đổng",
            "chàng trai Phù Đổng",
            "trai tráng Phù Đổng",
            "thanh niên Phù Đổng",
            "tráng sĩ Phù Đổng",
        )
        for fname in self.DOSSIER_FILES:
            fpath = self.DOSSIER_DIR / fname
            self.assertTrue(fpath.is_file(), msg=f"Missing dossier file: {fpath}")
            raw = fpath.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), msg=f"UTF-8 BOM found in {fname}")
            text = raw.decode("utf-8")
            for phrase in forbidden:
                matches = re.findall(re.escape(phrase), text, flags=re.IGNORECASE)
                self.assertEqual(
                    len(matches),
                    0,
                    msg=f"Forbidden phrase '{phrase}' found {len(matches)} time(s) in {fname}",
                )

    def test_dossier_exact_runtime_totals_tiers_and_04_05_parity(self) -> None:
        text04 = (self.DOSSIER_DIR / "04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md").read_text(encoding="utf-8")
        text05 = (self.DOSSIER_DIR / "05_KE_HOACH_DIEN_XUAT_KHUNG_CANH_VA_THOI_GIAN.md").read_text(encoding="utf-8")

        s04 = self._parse_04_scenes(text04)
        s05 = self._parse_05_scenes(text05)

        expected_ids = {f"sc_{i:02d}" for i in range(1, 65)}
        self.assertEqual(set(s04.keys()), expected_ids)
        self.assertEqual(set(s05.keys()), expected_ids)

        total_sec = sum(v["seconds"] for v in s05.values())
        total_shots = sum(v["shots"] for v in s05.values())
        all_eps = {v["episode"] for v in s05.values()}
        self.assertEqual(len(all_eps), 24)
        self.assertEqual(total_sec, 7440)
        self.assertEqual(total_shots, 1691)

        p1 = {k: v for k, v in s05.items() if int(k.split("_")[1]) <= 53}
        p2 = {k: v for k, v in s05.items() if int(k.split("_")[1]) >= 54}
        self.assertEqual(len(p1), 53)
        self.assertEqual(len({v["episode"] for v in p1.values()}), 19)
        self.assertEqual(sum(v["seconds"] for v in p1.values()), 5940)
        self.assertEqual(sum(v["shots"] for v in p1.values()), 1350)

        self.assertEqual(len(p2), 11)
        self.assertEqual(len({v["episode"] for v in p2.values()}), 5)
        self.assertEqual(sum(v["seconds"] for v in p2.values()), 1500)
        self.assertEqual(sum(v["shots"] for v in p2.values()), 341)

        self.assertEqual(sum(1 for v in s05.values() if v["tier"] == "TIER_S"), 16)
        self.assertEqual(sum(1 for v in s05.values() if v["tier"] == "TIER_A"), 22)
        self.assertEqual(sum(1 for v in s05.values() if v["tier"] == "TIER_B"), 26)

        for sc_id in sorted(expected_ids):
            d4, d5 = s04[sc_id], s05[sc_id]
            self.assertEqual(d4["episode"], d5["episode"], msg=sc_id)
            self.assertEqual(d4["seconds"], d5["seconds"], msg=sc_id)
            self.assertEqual(d4["shots"], d5["shots"], msg=sc_id)
            self.assertEqual(d4["char_ids"], d5["char_ids"], msg=f"char_id parity mismatch on {sc_id}")
            self.assertNotIn("narrator", d4["char_ids"], msg=f"Narrator must be eliminated in V4.0 ({sc_id})")
            self.assertNotIn("narrator", d4["speakers"], msg=f"Narrator line found in V4.0 ({sc_id})")

            for raw_col in (d4["chars_raw"], d5["chars_raw"]):
                self.assertNotIn("peer_01..15", raw_col, msg=f"Abbreviation in {sc_id}")
                if "15 bạn" in raw_col.lower():
                    peers = {c for c in d4["char_ids"] if c.startswith("peer_")}
                    self.assertEqual(len(peers), 15, msg=f"Abbreviated peer list in {sc_id}: {peers}")

            for spk in d4["speakers"]:
                self.assertIn(
                    spk,
                    d4["char_ids"],
                    msg=f"Speaker '{spk}' missing from char_id list in {sc_id}",
                )

    def test_dossier_anchors_r2_beats_new_chars_and_battlefield_roster_sync(self) -> None:
        text03 = (self.DOSSIER_DIR / "03_HE_THONG_NHAN_VAT_VA_NHAT_QUAN_HINH_ANH.md").read_text(encoding="utf-8")
        text04 = (self.DOSSIER_DIR / "04_KICH_BAN_CHI_TIET_THANH_GIONG_90_PHUT.md").read_text(encoding="utf-8")
        text05 = (self.DOSSIER_DIR / "05_KE_HOACH_DIEN_XUAT_KHUNG_CANH_VA_THOI_GIAN.md").read_text(encoding="utf-8")
        s05 = self._parse_05_scenes(text05)

        # All 6 new char_ids present in 03_, 04_, 05_
        new_chars = (
            "co_tu_hang_xom",
            "ba_bay_hang_xom",
            "me_ngheo_doi_khat",
            "tre_em_khoc_ba",
            "thieu_nu_phu_dong",
            "tre_em_thanh_binh",
        )
        all_05_chars = set().union(*(v["char_ids"] for v in s05.values()))
        for cid in new_chars:
            self.assertIn(cid, text03)
            self.assertIn(cid, text04)
            self.assertIn(cid, all_05_chars)

        # Preserved anchors + R2 beats
        for marker in (
            "ngựa lửa về trời",
            "no_physical_interaction=True",
            "bạc nửa đầu",
            "2 chén cơm",
            "cây tán rộng",
            "làm phản",
            "dân đen",
            "toàn bộ đều là dân chúng",
            "trốn trong nhà",
            "ném xương",
        ):
            self.assertIn(marker.lower(), text04.lower(), msg=f"Missing story marker '{marker}' in 04_")

        # Battlefield fallen synchronization across sc_36..sc_53 (excluding sc_52 flashback)
        fallen_after_scene = {
            36: {"peer_09_loc"},
            38: {"peer_02_dung", "peer_03_khanh", "peer_05_cuong"},
            39: {"peer_06_dat", "peer_13_vinh"},
            40: {"nguoi_cha_luu_lac", "nguoi_cha_lang_khac"},
            41: {"peer_08_son", "peer_10_phuc", "peer_11_thinh", "peer_12_long", "peer_14_thanh"},
            42: {"peer_01_hung", "peer_04_tuan", "peer_15_binh"},
            50: {"tuong_dich"},
        }
        cumulative_fallen: set[str] = set()
        for sc_num in range(36, 54):
            sc_id = f"sc_{sc_num:02d}"
            if sc_num != 52:  # sc_52 has explicit t=10 / t=40 flashbacks
                reappeared = cumulative_fallen & s05[sc_id]["char_ids"]
                self.assertEqual(
                    reappeared,
                    set(),
                    msg=f"Fallen character(s) {reappeared} reappeared in non-flashback {sc_id}",
                )
            cumulative_fallen |= fallen_after_scene.get(sc_num, set())

        # chien_ma dies in sc_52 and must not appear physically in sc_54..sc_64
        for sc_num in range(54, 65):
            sc_id = f"sc_{sc_num:02d}"
            self.assertNotIn("chien_ma", s05[sc_id]["char_ids"], msg=f"chien_ma appeared in {sc_id}")

        # 64/64 explicit wardrobe/injury locks in 04_, Sen bridal gown strictly only in sc_60, and polished dialogue lines
        s04 = self._parse_04_scenes(text04)
        for sc_id, sc_data in s04.items():
            self.assertIn(
                "[Trang phục & Thương tích khóa cố định]:",
                sc_data["body"],
                msg=f"Missing explicit wardrobe/injury lock in {sc_id}",
            )
            if sc_id == "sc_60":
                self.assertIn("co_gai_bride", sc_data["body"])
            else:
                self.assertNotIn("co_gai_bride", sc_data["body"], msg=f"co_gai_bride leaked into {sc_id}")
        self.assertIn("co_gai_married", s04["sc_63"]["body"])
        self.assertIn("co_gai_married", s04["sc_64"]["body"])

        self.assertIn("Con thề với mẹ! Đánh tan lũ giặc này, con sẽ cưỡi ngựa quay về với mẹ!", s04["sc_30"]["body"])
        self.assertNotIn("quay về đúng dưới gốc đa này đón mẹ", text04)
        self.assertNotIn("ăn xong mẹ lại ra gốc đa chờ con", text04)
        self.assertIn("Mẹ, con để mẹ chờ lâu rồi.", s04["sc_62"]["body"])
        self.assertIn("Con trai... đi thôi.", s04["sc_62"]["body"])
        self.assertIn("Chị Đỗ ơi... chị ra đi thanh thản rồi...", s04["sc_63"]["body"])
        self.assertNotIn("sao bác cười hiền thế này", text04)
        self.assertNotIn("trên môi vẫn còn cười kìa", text04)


if __name__ == "__main__":
    unittest.main()
