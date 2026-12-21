"""V5 M3 offline tests: 10-genre choreography/grade, Wardrobe/Epoch LRU, 3-slot Flow, 22-preset audio & F0 pitch shift."""

from __future__ import annotations

import base64
import tempfile
import time
import unittest
import wave
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import (
    audio_engine,
    flow_cdp_driver,
    flow_studio_bridge,
    presets,
    prompt_director,
    quota_bridge,
    video_motion_router,
    visual_vfx,
)
from making_movie.models import (
    AgeMilestone,
    CharacterAgeTimeline,
    CharacterProfile,
    InjuryRecord,
    LocationEpoch,
    ProjectConfig,
    SceneSpec,
    SceneTier,
    ShotSpec,
    ShotType,
    StoryMemory,
    VoiceRole,
    WorldBible,
)


def _save_png(path: Path, color: tuple[int, int, int] = (80, 120, 180), size: tuple[int, int] = (320, 180)) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    arr = np.zeros((size[1], size[0], 3), dtype=np.uint8)
    arr[:, :, 0] = color[0]
    arr[:, :, 1] = color[1]
    arr[:, :, 2] = color[2]
    # Add rich spatial gradient so any QA or downscale behaves deterministically
    xs = np.linspace(0, 40, size[0], dtype=np.uint8)[None, :]
    ys = np.linspace(0, 40, size[1], dtype=np.uint8)[:, None]
    arr[:, :, 0] = np.clip(arr[:, :, 0].astype(np.int16) + xs, 0, 255).astype(np.uint8)
    arr[:, :, 1] = np.clip(arr[:, :, 1].astype(np.int16) + ys, 0, 255).astype(np.uint8)
    Image.fromarray(arr, mode="RGB").save(path, format="PNG")
    return path


def _measure_fft_peak_hz(samples: np.ndarray, sr: int) -> float:
    mono = samples[:, 0] if samples.ndim == 2 else samples
    mono = mono.astype(np.float64)
    n = mono.size
    win = np.hanning(n)
    spec = np.abs(np.fft.rfft(mono * win))
    freqs = np.fft.rfftfreq(n, d=1.0 / float(sr))
    # Ignore DC
    spec[0] = 0.0
    return float(freqs[int(np.argmax(spec))])


class TestV5ChoreographyAndColorGrade(unittest.TestCase):
    def test_choreography_3layer_scale_combat_and_10_genre_grade_affine(self) -> None:
        all_ids = {p.preset_id for p in presets.BUILTIN_PRESETS.values()}
        self.assertEqual(len(all_ids), 10)
        self.assertEqual(set(presets.GENRE_CHOREOGRAPHY_SPECS.keys()), all_ids)
        self.assertTrue(all_ids.issubset(set(visual_vfx._GENRE_GRADE_AFFINE.keys())))

        for gid in sorted(all_ids):
            scale_clause = prompt_director.build_epic_scale_clause(gid, SceneTier.TIER_S.value)
            self.assertIn("24mm", scale_clause)
            self.assertIn("foreground", scale_clause.lower())

            combat_clause = prompt_director.build_combat_choreography_clause(gid, is_combat=True)
            self.assertTrue(len(combat_clause) > 15)

            frame = np.full((32, 32, 3), 120, dtype=np.uint8)
            graded = visual_vfx.apply_genre_color_grade(frame, gid)
            self.assertEqual(graded.shape, frame.shape)
            self.assertEqual(graded.dtype, np.uint8)

        # build_location_epoch_prompt appends delta_prompt_en
        ep = LocationEpoch(
            epoch_id="epoch_02",
            location_base_id="ancestral_hall",
            epoch_idx=20,
            structural_state="ruined",
            delta_prompt_en="collapsed roof beams, scorched stone pillars",
        )
        loc_p = prompt_director.build_location_epoch_prompt("Ancient ancestral hall", ep)
        self.assertIn("Ancient ancestral hall", loc_p)
        self.assertIn("collapsed roof beams", loc_p)


class TestV5ContinuityLibrariesAnd3SlotFlow(unittest.TestCase):
    def test_wardrobe_and_location_epoch_lru_and_3slot_resolution_with_flashback(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(project_slug="cont_proj", title="Continuity Test", data_root=str(data_root))
            proj_root = Path(td) / "cont_proj"
            portrait_png = _save_png(proj_root / "characters" / "lam_hao_portrait.png")

            prof = CharacterProfile(
                char_id="lam_hao",
                name="Lâm Hạo",
                voice_role=VoiceRole.MALE_LEAD.value,
                appearance_locked="young swordsman",
                outfit_locked="azure daoist robe",
                portrait_path=str(portrait_png),
                identity_portrait_path=str(portrait_png),
                wardrobe_state_id="sect_robe",
            )
            w_lib = quota_bridge.WardrobeAssetLibrary(proj_root, max_bytes=35 * 1024)
            # persist=False & reuse_count < 3 returns None cleanly
            self.assertIsNone(w_lib.get_or_build_passport(prof, persist=False, reuse_count=1))

            p_a = w_lib.get_or_build_passport(
                prof,
                age_stage="young",
                wardrobe_state_id="sect_robe",
                physical_state_sig="intact",
                persist=True,
            )
            self.assertIsNotNone(p_a)
            self.assertEqual(p_a.name, "lam_hao__young__sect_robe__intact_passport.png")
            # Build additional passports to trigger LRU eviction under tiny cap
            time.sleep(0.02)
            p_b = w_lib.get_or_build_passport(
                prof,
                age_stage="adult",
                wardrobe_state_id="battle_armor",
                physical_state_sig="right_arm_severed",
                persist=True,
            )
            self.assertIsNotNone(p_b)
            self.assertTrue(p_b.is_file())
            total_w_bytes = sum(p.stat().st_size for p in w_lib.wardrobes_dir.glob("*.png"))
            self.assertLessEqual(total_w_bytes, 35 * 1024)

            # LocationEpochLibrary offline None + LRU eviction
            l_lib = quota_bridge.LocationEpochLibrary(proj_root, max_bytes=20 * 1024)
            self.assertIsNone(l_lib.get_epoch_anchor("ancestral_hall", "epoch_missing"))
            ep_src1 = _save_png(proj_root / "tmp_ep1.png", color=(40, 80, 140), size=(640, 360))
            ep_src2 = _save_png(proj_root / "tmp_ep2.png", color=(140, 60, 40), size=(640, 360))
            ep_a = l_lib.register_epoch_anchor("ancestral_hall", "epoch_00", ep_src1)
            self.assertIsNotNone(ep_a)
            time.sleep(0.02)
            ep_b = l_lib.register_epoch_anchor("ancestral_hall", "epoch_01", ep_src2)
            self.assertIsNotNone(ep_b)
            total_l_bytes = sum(p.stat().st_size for p in l_lib.epochs_dir.glob("*.webp"))
            self.assertLessEqual(total_l_bytes, 20 * 1024)

            # 3-slot resolve_shot_ingredients + flashback isolation
            # Re-create unconstrained libraries in fresh project dir for exact 3-slot priority check
            cfg3 = ProjectConfig(project_slug="slot3_proj", title="3-Slot Test", data_root=str(data_root))
            proj3 = data_root / "slot3_proj"
            port3 = _save_png(proj3 / "characters" / "lam_hao_portrait.png")
            prof3 = CharacterProfile(
                char_id="lam_hao",
                name="Lâm Hạo",
                voice_role=VoiceRole.MALE_LEAD.value,
                portrait_path=str(port3),
                identity_portrait_path=str(port3),
                wardrobe_state_id="sect_robe",
            )
            ep_anchor_3 = quota_bridge.LocationEpochLibrary(proj3).register_epoch_anchor(
                "ancestral_hall", "epoch_00", ep_src1
            )
            bible = WorldBible(
                project_slug="slot3_proj",
                title="3-Slot Test",
                characters={"lam_hao": prof3},
                age_timelines={
                    "lam_hao": CharacterAgeTimeline(
                        character_id="lam_hao",
                        milestones=[
                            AgeMilestone(from_tick=0, chronological_age=16, age_stage="young"),
                            AgeMilestone(from_tick=40, chronological_age=32, age_stage="adult"),
                        ],
                    )
                },
                location_epochs={
                    "ancestral_hall": [
                        LocationEpoch(
                            epoch_id="epoch_00",
                            location_base_id="ancestral_hall",
                            epoch_idx=0,
                            structural_state="pristine",
                            anchor_image_path=str(ep_anchor_3),
                        )
                    ]
                },
            )
            memory = StoryMemory(
                project_slug="slot3_proj",
                physical_states={
                    "lam_hao": [
                        InjuryRecord(
                            state_id="inj_arm",
                            character_id="lam_hao",
                            limb_or_region="right_arm",
                            condition="severed",
                            effective_from_tick=30,
                            visual_prompt_override_en="empty right sleeve",
                        )
                    ]
                },
            )
            prev_frame = _save_png(proj3 / "prev_last.png")
            # Flashback to tick 10 -> young + intact (not adult + severed!)
            fb_scene = SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                setting_key="ancestral_hall",
                characters_present=["lam_hao"],
                timeline_tick=50,
                flashback_target_tick=10,
                is_flashback=True,
                location_epoch_id="epoch_00",
            )
            shot = ShotSpec(
                shot_id="scene_001_shot_02",
                scene_id="scene_001",
                shot_index=2,
                shot_type=ShotType.CHARACTER_ACTION.value,
                characters_present=["lam_hao"],
                setting_key="ancestral_hall",
                chain_from_prev_last_frame=True,
                scene_cut_reset=False,
            )
            ings = quota_bridge.resolve_shot_ingredients(
                shot, fb_scene, cfg3, bible, memory=memory, prev_last_frame=prev_frame, max_slots=3
            )
            self.assertEqual(len(ings), 3)
            self.assertEqual(ings[0].resolve(), prev_frame.resolve())
            self.assertIn("young__sect_robe__intact_passport.png", ings[1].name)
            self.assertEqual(ings[2].resolve(), ep_anchor_3.resolve())

    def test_flow_bridge_3slot_24mib_budget_cdp_driver_and_router_pre_qa_hook(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            img1 = _save_png(tmp / "i1.png", (100, 50, 50), (120, 80))
            img2 = _save_png(tmp / "i2.png", (50, 100, 50), (120, 80))
            img3 = _save_png(tmp / "i3.png", (50, 50, 100), (120, 80))
            img4 = _save_png(tmp / "i4.png", (90, 90, 90), (120, 80))

            # Max 3 slots + 24 MiB budget downscaling check
            encoded = flow_studio_bridge._encode_ingredient_images(
                [img1, img2, img3, img4],
                max_slots=3,
                max_total_raw_bytes=24 * 1024 * 1024,
            )
            self.assertEqual(len(encoded), 3)
            self.assertEqual([e["ingredient_name"] for e in encoded], ["i1.png", "i2.png", "i3.png"])

            # Budget enforcement: force tiny max_total_raw_bytes and verify total stays bounded
            large_png = tmp / "large.png"
            rng = np.random.default_rng(123)
            noisy = rng.integers(0, 255, size=(640, 640, 3), dtype=np.uint8)
            Image.fromarray(noisy, mode="RGB").save(large_png, format="PNG")
            self.assertGreater(large_png.stat().st_size, 100 * 1024)
            budgeted = flow_studio_bridge._encode_ingredient_images(
                [large_png, img2],
                max_slots=3,
                max_total_raw_bytes=350 * 1024,
            )
            self.assertEqual(len(budgeted), 2)
            decoded_sum = sum(len(base64.b64decode(item["ingredient_b64"])) for item in budgeted)
            self.assertLess(decoded_sum, large_png.stat().st_size)
            self.assertLessEqual(decoded_sum, 350 * 1024)

            # FlowStudioBridge push_job & _pop_job_for_slot_locked preserve both ingredients_b64 and 1-slot ingredient_b64
            bridge = flow_studio_bridge.FlowStudioBridge(data_root=tmp)
            bridge._slots["slot_1"] = {
                "slot_id": "slot_1",
                "status": "ready",
                "last_seen": time.monotonic(),
                "last_dispatched_at": 0.0,
            }
            bridge.push_job(
                {
                    "job_id": "job_3slot",
                    "prompt": "test 3 slots",
                    "ingredient_paths": [str(img1), str(img2), str(img3)],
                }
            )
            with bridge._lock:
                popped = bridge._pop_job_for_slot_locked("slot_1", time.monotonic())
            self.assertIsNotNone(popped)
            self.assertEqual(len(popped["ingredients_b64"]), 3)
            self.assertEqual(popped["ingredient_b64"], popped["ingredients_b64"][0]["ingredient_b64"])
            self.assertEqual(popped["ingredient_name"], "i1.png")

            # flow_cdp_driver._attach_ingredient_if_present attaches 3 files & cleans temp files
            driver = flow_cdp_driver.CdpFlowSlotDriver(bridge, slot_id="slot_1", data_root=tmp)
            cdp_calls: list[tuple[str, dict]] = []

            def _fake_cdp_call(ws_url, method, params=None, timeout=15.0):
                cdp_calls.append((method, params or {}))
                if method == "Runtime.evaluate":
                    return {"result": {"result": {"objectId": "obj-1"}}}
                return {"result": {}}

            attached_tmp_paths: list[Path] = []
            orig_set_files = _fake_cdp_call

            def _capture_cdp(ws_url, method, params=None, timeout=15.0):
                if method == "DOM.setFileInputFiles":
                    for f in (params or {}).get("files", []):
                        attached_tmp_paths.append(Path(f))
                return orig_set_files(ws_url, method, params=params, timeout=timeout)

            with (
                mock.patch.object(flow_cdp_driver, "_eval_js", return_value=None),
                mock.patch.object(flow_cdp_driver, "cdp_call", side_effect=_capture_cdp),
                mock.patch.object(flow_cdp_driver.time, "sleep", return_value=None),
            ):
                driver._attach_ingredient_if_present("ws://127.0.0.1:9222/fake", popped)
            self.assertEqual(len(attached_tmp_paths), 3)
            for tp in attached_tmp_paths:
                self.assertFalse(tp.exists(), f"Temp ingredient file was not cleaned up: {tp}")

            # video_motion_router.resolve_shot_video invokes on_flow_harvested BEFORE _validate_generative_clip
            cfg = ProjectConfig(project_slug="router_v5", title="Router V5", data_root=str(tmp))
            bible = WorldBible(
                project_slug="router_v5",
                title="Router V5",
                characters={
                    "lam_hao": CharacterProfile(
                        char_id="lam_hao",
                        name="Lâm Hạo",
                        portrait_path=str(img1),
                        identity_portrait_path=str(img1),
                    )
                },
            )
            scene = SceneSpec(scene_id="scene_001", scene_index=1, characters_present=["lam_hao"], timeline_tick=10)
            shot = ShotSpec(
                shot_id="scene_001_shot_01",
                scene_id="scene_001",
                shot_index=1,
                characters_present=["lam_hao"],
                first_frame_path=str(img1),
            )
            fake_bridge = mock.MagicMock()
            fake_bridge.is_running = True
            fake_bridge.healthy_slots.return_value = ["slot_1"]

            events: list[str] = []
            dummy_mp4 = tmp / "router_out" / "scene_001_shot_01_flow.mp4"
            dummy_mp4.parent.mkdir(parents=True, exist_ok=True)
            dummy_mp4.write_bytes(b"\x00\x00\x00\x18ftypmp42")

            def _fake_submit(*args, **kwargs):
                self.assertIn("ingredient_paths", kwargs)
                self.assertGreaterEqual(len(kwargs["ingredient_paths"]), 1)
                return dummy_mp4

            def _on_harvest(tier: str, path: Path) -> None:
                events.append(f"harvested:{tier}:{path.name}")

            def _fake_validate(*args, **kwargs):
                events.append("validate_qa")
                raise RuntimeError("simulated_qa_reject")

            with (
                mock.patch.object(flow_studio_bridge, "submit_flow_video_job", side_effect=_fake_submit),
                mock.patch.object(video_motion_router, "_validate_generative_clip", side_effect=_fake_validate),
                mock.patch.object(video_motion_router, "_try_gemini_veo", return_value=None),
                mock.patch.object(
                    video_motion_router.ZeroKeyMediaClient,
                    "generate_shot_i2v",
                    side_effect=RuntimeError("hf_disabled"),
                ),
            ):
                with self.assertRaises(video_motion_router.GenerativeMotionUnavailableError):
                    video_motion_router.resolve_shot_video(
                        shot,
                        cfg,
                        bible,
                        tmp / "router_out",
                        scene=scene,
                        flow_bridge=fake_bridge,
                        memory=StoryMemory(project_slug="router_v5"),
                        on_flow_harvested=_on_harvest,
                    )
            self.assertEqual(events[:2], ["harvested:tier2_flow_studio:scene_001_shot_01_flow.mp4", "validate_qa"])


class TestV5RegionalVoicesAndPitchShift(unittest.TestCase):
    def test_22_regional_presets_villain_and_child_lookups(self) -> None:
        self.assertEqual(len(audio_engine.REGIONAL_VOICE_CATALOG), 22)
        for pid in ("trung_thieu_nhi", "nam_thieu_nhi", "trung_nu_cao_tuoi", "nam_nu_cao_tuoi"):
            self.assertIn(pid, audio_engine.REGIONAL_VOICE_CATALOG)

        # Villain lookup bug fix: gender="male" / age_group="adult" must resolve bac_nam_phan_dien
        v_default = audio_engine.resolve_voice_profile(VoiceRole.VILLAIN.value, region="bac")
        v_explicit = audio_engine.resolve_voice_profile(
            VoiceRole.VILLAIN.value, region="bac", gender="male", age_group="adult"
        )
        self.assertEqual(v_default.profile_id, "bac_nam_phan_dien")
        self.assertEqual(v_explicit.profile_id, "bac_nam_phan_dien")

        # Child lookup checks neutral child in region BEFORE relaxing age_group
        for reg, expected_pid in (
            ("bac", "bac_thieu_nhi"),
            ("trung", "trung_thieu_nhi"),
            ("nam", "nam_thieu_nhi"),
        ):
            child_prof = audio_engine.resolve_voice_profile(
                VoiceRole.MALE_LEAD.value, region=reg, gender="male", age_group="child"
            )
            self.assertEqual(child_prof.profile_id, expected_pid)

    def test_wsola_and_ffmpeg_pitch_shift_shift_f0_genuinely(self) -> None:
        sr = 22050
        dur = 0.50
        t = np.arange(int(round(dur * sr)), dtype=np.float32) / float(sr)
        f0 = 220.0
        tone = (0.55 * np.sin(2.0 * np.pi * f0 * t)).astype(np.float32)

        shifted_up = audio_engine._apply_pitch_shift_samples(tone, +7.0, sample_rate=sr)
        self.assertEqual(shifted_up.shape, tone.shape)
        peak_orig = _measure_fft_peak_hz(tone, sr)
        peak_up = _measure_fft_peak_hz(shifted_up, sr)
        expected_up = f0 * (2.0 ** (7.0 / 12.0))  # ~329.6 Hz
        self.assertGreater(peak_up, peak_orig * 1.35)
        self.assertAlmostEqual(peak_up, expected_up, delta=20.0)

        shifted_down = audio_engine._apply_pitch_shift_samples(tone, -5.0, sample_rate=sr)
        peak_down = _measure_fft_peak_hz(shifted_down, sr)
        expected_down = f0 * (2.0 ** (-5.0 / 12.0))  # ~164.8 Hz
        self.assertLess(peak_down, peak_orig * 0.85)
        self.assertAlmostEqual(peak_down, expected_down, delta=15.0)

        # FFmpeg apply_ffmpeg_pitch_cadence verification (if ffmpeg is available on PATH/system)
        if FFMPEG_BIN:
            with tempfile.TemporaryDirectory() as td:
                in_wav = Path(td) / "in_tone.wav"
                out_wav = Path(td) / "out_tone.wav"
                audio_engine._write_pcm16_stereo_wav(in_wav, tone, tone, sample_rate=sr)
                audio_engine.apply_ffmpeg_pitch_cadence(
                    in_wav, out_wav, pitch_semitones=5.0, speed_rate=1.0
                )
                self.assertTrue(out_wav.is_file())
                with wave.open(str(out_wav), "rb") as wf:
                    out_sr = wf.getframerate()
                    pcm = (
                        np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
                        .astype(np.float32)
                        .reshape(-1, wf.getnchannels())
                        / 32768.0
                    )
                peak_ff = _measure_fft_peak_hz(pcm, out_sr)
                expected_ff = f0 * (2.0 ** (5.0 / 12.0))  # ~293.7 Hz
                self.assertAlmostEqual(peak_ff, expected_ff, delta=15.0)


if __name__ == "__main__":
    unittest.main()
