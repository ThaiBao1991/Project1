"""Unit & regression tests for MakingMovie Studio V5.3:
- Zero-Narrator Cinema Mode (Rule C6) & Pass 1 visual-only planning
- CausalActionBridgePlanner (EXT -> courtyard water-jar hand wash -> doorway -> INT hearth)
- 7-Setup WS/MS/OTS/CU/ECU dynamic camera coverage & safe stove-arm geometry
- Stage-1 State_B post-action keyframes, Start+End Frame dual binding & Stateful Setup Anchor Mutation (zero prop respawn)
- Stage-2 Frames-to-Video exact Northern Vietnamese spoken cadence + interpersonal emotion directives
- Local VieNeu-TTS & Multi-Model Piper/Sherpa-ONNX priority for Northern (`bac`); V5.4: neural `edge-tts` (giọng Bắc vi-VN) được dùng khi ONLINE, Piper chỉ còn fallback OFFLINE
- Multi-age voice progression for Gióng (toddler -> child -> teen -> youth -> commander), 15 peers & Mẹ Gióng
- 4-Layer Walter Murch audio (clean sidechain dialogue stem, Karplus-Strong/Waveguide Sáo Trúc + Đàn Tranh BGM, timed foley & Veo ambient bed)
- Balanced 2-line Vietnamese subtitle breaking (zero single-word orphan lines)
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import types
import unittest
import wave
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image

from making_movie import (
    audio_engine,
    render_pipeline,
    story_engine,
    subtitle_engine,
    video_motion_router,
    visual_qa_gate,
)
from making_movie.models import (
    ActingBeat,
    CameraSetupSpec,
    CharacterProfile,
    DialogueTurn,
    EpisodePlan,
    FlowJobMode,
    ProjectConfig,
    ResolutionProfile,
    SceneFloorplan,
    SceneSpec,
    SceneSubZone,
    ShotSpec,
    StoryMemory,
    TransitionKind,
    VoiceRegion,
    VoiceRole,
    WorldBible,
)
from making_movie.shot_director import ShotDirector
from mywork_shared.media_waterfall import FFMPEG_BIN


def _solid_pil(rgb: tuple[int, int, int], w: int = 1280, h: int = 720) -> Image.Image:
    x = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    rng = np.random.default_rng(sum(rgb) + 17)
    noise = rng.normal(0.0, 26.0, (h, w, 3)).astype(np.float32)
    r = np.clip(rgb[0] * (0.55 + 0.75 * x) + 32.0 * np.sin(y * 14.0) + noise[:, :, 0], 5, 250)
    g = np.clip(rgb[1] * (0.55 + 0.75 * y) + 32.0 * np.cos(x * 16.0) + noise[:, :, 1], 5, 250)
    b = np.clip(rgb[2] * (0.55 + 0.75 * (1.0 - x * 0.5)) + 28.0 * np.sin((x + y) * 12.0) + noise[:, :, 2], 5, 250)
    arr = np.stack([r, g, b], axis=-1).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB")


def _read_wav_f32(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        sr = int(wf.getframerate())
        nch = int(wf.getnchannels())
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        pcm = pcm.reshape(-1, nch)
    return pcm, sr


class TestV53CausalStorytellingAndNorthernAudio(unittest.TestCase):
    def test_balanced_vietnamese_subtitles_eliminate_single_word_orphans(self) -> None:
        problematic_lines = [
            "Cha mất sớm từ khi thằng bé còn chưa nhớ mặt,",
            "Chiều con bắt thêm cặp cá suối về cho mẹ nhé!",
            "Mẹ đừng thức khuya se sợi nữa, mắt mẹ dạo này hay đỏ lắm.",
            "Sương dày nhưng củi khô dưới chân đồi dễ vớ lắm mẹ ạ.",
            "Vai áo lại toạc một vệt rồi kia, ngồi xuống đây mẹ khâu cho kẻo gió lùa.",
            "Con rửa tay ngoài chum nước cho sạch bùn rồi vào ăn củ khoai nóng kẻo nguội.",
        ]
        for sent in problematic_lines:
            lines = subtitle_engine._wrap_text_lines(sent, max_chars=44)
            self.assertGreaterEqual(len(lines), 1)
            for idx, ln in enumerate(lines):
                self.assertLessEqual(len(ln), 44, msg=f"Line exceeded 44 chars: {ln!r}")
                words = [w for w in ln.split(" ") if w]
                if len(lines) >= 2:
                    self.assertGreaterEqual(
                        len(words),
                        2,
                        msg=f"Orphan single-word line {idx + 1} in {lines!r} for {sent!r}",
                    )
            if len(lines) == 2:
                # Balanced width check: second line must carry meaningful visual weight (>= 30% of first line)
                self.assertGreaterEqual(len(lines[1]), int(len(lines[0]) * 0.30), msg=f"Unbalanced lines: {lines!r}")

    def test_rule_c6_zero_narrator_mode_and_pass1_zero_narrator_planning(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = ProjectConfig(
                project_slug="tg_zero_narr",
                title="Thánh Gióng Zero Narrator",
                genre_id="historical_heroic",
                data_root=td,
                zero_narrator_mode=True,
            )
            cfg, bible, mem = story_engine.init_project(cfg, title=cfg.title)
            plan = story_engine.run_pass1_beat_sheet(
                cfg,
                bible,
                mem,
                "Mẹ tảo tần nuôi Gióng nhỏ, chiều về rửa tay bên chum nước ăn khoai nóng.",
                episode_num=1,
                target_runtime_sec=90.0,
            )
            self.assertGreaterEqual(len(plan.scenes), 2)
            for sc in plan.scenes:
                self.assertNotIn("narrator", [c.lower() for c in sc.characters_present])
                self.assertNotEqual(sc.speaker_role, VoiceRole.NARRATOR.value)
            self.assertEqual(
                story_engine.validate_episode_continuity(plan, bible, mem, strict=True, zero_narrator=True),
                [],
            )

            # Injecting a narrator turn when zero_narrator=True MUST trigger Rule C6
            bad_plan = EpisodePlan.from_dict(plan.to_dict())
            bad_plan.scenes[0].dialogue_turns = [
                DialogueTurn(
                    turn_index=0,
                    speaker_id="narrator",
                    speaker_name="Narrator",
                    speaker_role=VoiceRole.NARRATOR.value,
                    text="Lời dẫn truyện bị cấm.",
                )
            ]
            issues = story_engine.audit_episode_continuity(bad_plan, bible, mem, zero_narrator=True)
            self.assertTrue(any(it["rule"] == "C6" and it["code"] == "zero_narrator_violation" for it in issues))

    def test_causal_action_bridge_planner_and_7setup_dynamic_coverage(self) -> None:
        bible = WorldBible(
            project_slug="tg_bridge",
            title="Thánh Gióng",
            characters={
                "me_giong": CharacterProfile(char_id="me_giong", name="Bà Đỗ", voice_role=VoiceRole.ELDER.value),
                "giong": CharacterProfile(char_id="giong", name="Gióng", voice_role=VoiceRole.MALE_LEAD.value),
            },
        )
        scene = SceneSpec(
            scene_id="sc_03",
            scene_index=3,
            setting_key="village_home",
            characters_present=["me_giong", "giong"],
            sub_zones=[
                SceneSubZone(sub_zone_id="courtyard_porch", zone_type="EXT", display_name="Courtyard Water Jar & Porch"),
                SceneSubZone(sub_zone_id="kitchen_hearth", zone_type="INT", display_name="Kitchen Hearth"),
            ],
            acting_beats=[
                ActingBeat(
                    beat_id="b01",
                    beat_index=0,
                    beat_kind="silent_acting",
                    speaker_id="giong",
                    sub_zone_id="courtyard_porch",
                    action_delta_en="Young Gióng runs into courtyard carrying dry twigs and sets them beside porch",
                ),
                ActingBeat(
                    beat_id="b02",
                    beat_index=1,
                    beat_kind="dialogue",
                    turn_index=0,
                    speaker_id="me_giong",
                    speaker_name="Bà Đỗ",
                    speaker_role=VoiceRole.ELDER.value,
                    dialogue_text="Con ngồi xuống ăn củ khoai nóng đi.",
                    sub_zone_id="kitchen_hearth",
                    emotion_directive_en="affectionate maternal teasing smile, loving warm eyes",
                ),
            ],
        )

        gaps = story_engine.diagnose_causal_action_gaps(scene)
        self.assertTrue(any(g["kind"] == "missing_ext_to_int_bridge" for g in gaps))

        bridged = story_engine.plan_causal_action_bridges(scene, bible=bible)
        self.assertEqual(len(bridged), 4)
        self.assertIn("rainwater jar", bridged[1].action_delta_en.lower())
        self.assertIn("water_splash", bridged[1].sfx_cues)
        self.assertIn("doorway", bridged[2].action_delta_en.lower())
        self.assertEqual(story_engine.diagnose_causal_action_gaps(scene), [])

        director = ShotDirector()
        _fp, setups = director.plan_coverage_setups(scene, bible=bible)
        setup_ids = {s.setup_id for s in setups}
        self.assertIn("SETUP_F_LEFT_CU", setup_ids)
        self.assertIn("SETUP_G_RIGHT_CU", setup_ids)
        ecu_setup = next(s for s in setups if s.setup_id == "SETUP_E_PROP_INSERT")
        self.assertIn("zero flame blocking arms", ecu_setup.framing_prompt_en.lower())

        # Verify Stage-2 Frames to Video prompt includes Northern Hanoi accent, exact spoken phrase & maternal emotion
        scene.camera_setups = setups
        scene.acting_beats[-1].setup_id = "SETUP_C_LEFT_MCU"
        shots = director.split_scene_into_shots(scene, 12.0, bible=bible, dialogue_prompt_mode="closeup_only")
        spoken_sh = next(sh for sh in shots if sh.spoken_in_flow_prompt)
        f2v_prompt = director.build_shot_video_prompt(spoken_sh, scene, bible=bible)
        self.assertIn("Northern Vietnamese Hanoi accent", f2v_prompt)
        self.assertIn("affectionate maternal teasing smile", f2v_prompt)
        self.assertIn("Con ngồi xuống ăn củ khoai nóng đi", f2v_prompt)
        self.assertIn("strictly zero burned-in subtitles", f2v_prompt)

    def test_stateful_setup_anchor_mutation_prevents_eaten_potato_respawn(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            state_a_png = tmp / "state_a_3_potatoes.png"
            state_b_png = tmp / "state_b_2_potatoes_1_in_hand.png"
            _solid_pil((210, 45, 45)).save(state_a_png, format="PNG")   # RED = 3 untouched potatoes
            _solid_pil((40, 195, 70)).save(state_b_png, format="PNG")   # GREEN = 2 potatoes on tray, 1 in hand

            setup_d = CameraSetupSpec(
                setup_id="SETUP_D_RIGHT_MCU",
                sub_zone_id="kitchen_hearth",
                shot_scale="OTS",
                primary_char_id="giong",
                visible_char_ids=["me_giong", "giong"],
                anchor_keyframe_path=str(state_a_png),
            )
            setup_c = CameraSetupSpec(
                setup_id="SETUP_C_LEFT_MCU",
                sub_zone_id="kitchen_hearth",
                shot_scale="OTS",
                primary_char_id="me_giong",
                visible_char_ids=["me_giong", "giong"],
                anchor_keyframe_path=str(state_a_png),
            )

            sc = SceneSpec(
                scene_id="sc_potato",
                scene_index=1,
                setting_key="village_home",
                characters_present=["me_giong", "giong"],
                camera_setups=[setup_c, setup_d],
                shots=[
                    ShotSpec(
                        shot_id="sc_potato_shot_01",
                        scene_id="sc_potato",
                        shot_index=1,
                        duration_sec=2.5,
                        setup_id="SETUP_D_RIGHT_MCU",
                        transition_kind=TransitionKind.RETURN_TO_SETUP.value,
                        flow_job_mode=FlowJobMode.FRAMES_TO_VIDEO.value,
                        end_frame_path=str(state_b_png),
                        mutates_setup_ids=["SETUP_D_RIGHT_MCU"],
                        post_action_state_tag="potato_2_left",
                        dialogue_text="",
                    ),
                    ShotSpec(
                        shot_id="sc_potato_shot_02",
                        scene_id="sc_potato",
                        shot_index=2,
                        duration_sec=2.5,
                        setup_id="SETUP_C_LEFT_MCU",
                        transition_kind=TransitionKind.ANGLE_CUT.value,
                        flow_job_mode=FlowJobMode.FRAMES_TO_VIDEO.value,
                        dialogue_text="Ăn từ từ kẻo phỏng tay con.",
                    ),
                    ShotSpec(
                        shot_id="sc_potato_shot_03",
                        scene_id="sc_potato",
                        shot_index=3,
                        duration_sec=2.5,
                        setup_id="SETUP_D_RIGHT_MCU",
                        transition_kind=TransitionKind.RETURN_TO_SETUP.value,
                        flow_job_mode=FlowJobMode.FRAMES_TO_VIDEO.value,
                        dialogue_text="Khoai ngọt lắm mẹ ạ!",
                    ),
                ],
                narration_text="Ăn từ từ kẻo phỏng tay con. Khoai ngọt lắm mẹ ạ!",
            )
            cfg = ProjectConfig(
                project_slug="potato_proj",
                title="Potato Persistence",
                data_root=str(tmp),
                resolution_profile=ResolutionProfile.P720_24.value,
                require_generative_motion=True,
                burn_subtitles=False,
                min_free_gib=0.0,
            )
            bible = WorldBible(project_slug="potato_proj", title="Potato Persistence")
            ep = EpisodePlan(episode_num=1, episode_code="ep_001", title="Ep 1", scenes=[sc])

            captured_starts: dict[str, str] = {}
            captured_ends: dict[str, str] = {}

            def _fake_submit_video(_prompt: str, **kwargs):
                s_p = kwargs.get("start_frame_path") or kwargs.get("ingredient_image_path")
                e_p = kwargs.get("end_frame_path")
                out_p = Path(kwargs["out_path"])
                shot_key = out_p.stem.replace("_flow", "")
                captured_starts[shot_key] = str(s_p) if s_p else ""
                captured_ends[shot_key] = str(e_p) if e_p else ""
                ref_img_p = Path(e_p) if (e_p and Path(e_p).is_file()) else Path(s_p)
                # Render real textured clip from ref_img_p so Visual QA Gate passes unique_colors & entropy checks
                import subprocess
                from mywork_shared.media_waterfall import FFMPEG_BIN

                subprocess.run(
                    [
                        FFMPEG_BIN, "-y", "-hide_banner", "-loglevel", "error",
                        "-loop", "1", "-i", str(ref_img_p), "-t", "3.0", "-r", "24",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(out_p),
                    ],
                    check=True,
                    capture_output=True,
                )
                return out_p

            fake_bridge = types.SimpleNamespace(is_running=True, healthy_slots=lambda: ["slot_1"])
            with (
                mock.patch("making_movie.flow_studio_bridge.get_active_flow_bridge", return_value=fake_bridge),
                mock.patch("making_movie.flow_studio_bridge.submit_flow_video_job", side_effect=_fake_submit_video),
                mock.patch("making_movie.video_motion_router._validate_generative_clip", return_value=None),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    ep,
                    allow_network_tts=False,
                    enforce_qa=True,
                    prefer_nvenc=False,
                )
            self.assertTrue(res.ok)
            # Shot 1 started from State_A (3 potatoes) and bound State_B (2 potatoes) as End Frame
            self.assertEqual(Path(captured_starts["sc_potato_shot_01"]), state_a_png)
            self.assertEqual(Path(captured_ends["sc_potato_shot_01"]), state_b_png)
            # Shot 3 returned to SETUP_D_RIGHT_MCU -> MUST start from mutated State_B (2 potatoes), NOT State_A!
            self.assertEqual(Path(captured_starts["sc_potato_shot_03"]), state_b_png)
            qa_persist = visual_qa_gate.check_stateful_prop_persistence(
                state_a_png, state_b_png, Path(captured_starts["sc_potato_shot_03"])
            )
            self.assertTrue(qa_persist["ok"])

    def test_northern_multi_age_progression_local_vieneu_priority_and_southern_edge_ban(self) -> None:
        # 1. Gióng progresses across all 5 age presets by timeline_tick
        p_toddler, _, _, st_toddler = audio_engine.resolve_character_voice_at_tick("giong", 5)
        p_child, _, _, st_child = audio_engine.resolve_character_voice_at_tick("giong", 8)
        p_teen, _, _, _ = audio_engine.resolve_character_voice_at_tick("giong", 12)
        p_youth, _, _, _ = audio_engine.resolve_character_voice_at_tick("giong", 25)
        p_cmd, _, _, _ = audio_engine.resolve_character_voice_at_tick("giong", 50)
        self.assertEqual((p_toddler.profile_id, st_toddler), ("bac_giong_au_tho", "giong_toddler"))
        self.assertEqual((p_child.profile_id, st_child), ("bac_giong_thieu_nhi", "giong_young_child"))
        self.assertEqual(p_teen.profile_id, "bac_giong_nho")
        self.assertEqual(p_youth.profile_id, "bac_giong_thanh_nien")
        self.assertEqual(p_cmd.profile_id, "bac_giong_tuong")

        # Childhood peers at tick=8 use joyful child voice, then mature at tick=30
        peer_young, _, _, _ = audio_engine.resolve_character_voice_at_tick("peer_01_hung", 8)
        peer_adult, _, _, _ = audio_engine.resolve_character_voice_at_tick("peer_01_hung", 30)
        self.assertEqual(peer_young.profile_id, "bac_tre_em_vui")
        self.assertEqual(peer_adult.profile_id, "bac_dan_binh_tre")

        # 2. Local VieNeu-TTS runs FIRST for Northern (`bac`); V5.4: edge_tts neural chỉ bị cấm khi OFFLINE
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            vn_dir = tmp / "models" / "vieneu_tts"
            sh_dir = tmp / "models" / "tts_vi"
            vn_dir.mkdir(parents=True)
            sh_dir.mkdir(parents=True)
            (vn_dir / "vieneu_bac.onnx").write_bytes(b"ONNX_STUB")

            edge_called = [False]

            class _ForbiddenEdge:
                def __init__(self, **kwargs):
                    edge_called[0] = True
                    raise AssertionError("Southern edge-tts MUST NOT be called when local Northern models exist!")

            def _fake_vn_synth(*, text, model_dir, out_path, voice_id, speed):
                sr = 24000
                t = np.arange(int(sr * 1.2), dtype=np.float32) / sr
                sig = 0.25 * np.sin(2.0 * np.pi * 180.0 * t)
                audio_engine._write_pcm16_stereo_wav(Path(out_path), sig, sig, sample_rate=sr)

            fake_edge_mod = types.SimpleNamespace(Communicate=_ForbiddenEdge)
            fake_vn_mod = types.SimpleNamespace(synthesize=_fake_vn_synth)

            with mock.patch.dict(sys.modules, {"edge_tts": fake_edge_mod, "vieneu_tts": fake_vn_mod}):
                out_p, dur, backend = audio_engine.synthesize_scene_voice(
                    "Mẹ ăn bát cơm trắng này đi ạ.",
                    VoiceRole.MALE_LEAD.value,
                    tmp / "bac_test.mp3",
                    allow_network_tts=True,
                    sherpa_model_dir=sh_dir,
                    vieneu_model_dir=vn_dir,
                    region=VoiceRegion.BAC.value,
                    voice_profile=p_child,
                )
            self.assertFalse(edge_called[0])
            self.assertEqual(backend, "vieneu_onnx")
            self.assertTrue(out_p.is_file())
            self.assertGreater(dur, 0.5)

            # 2b. V5.4: VieNeu unavailable -> neural `edge_tts` (giọng BẮC vi-VN) ĐƯỢC DÙNG cho `bac`
            # thay vì rơi vào giọng máy Piper (sherpa_onnx).
            (vn_dir / "vieneu_bac.onnx").unlink()
            valid_stub = tmp / "valid_edge.mp3"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=frequency=220:sample_rate=44100:duration=0.6",
                    "-c:a",
                    "libmp3lame",
                    "-b:a",
                    "64k",
                    str(valid_stub),
                ],
                capture_output=True,
                check=True,
                timeout=30,
                creationflags=0x08000000 if sys.platform == "win32" else 0,
            )
            mp3_bytes = valid_stub.read_bytes()
            edge_voices: list[str] = []

            class _OkEdge:
                def __init__(self, **kwargs) -> None:
                    edge_voices.append(str(kwargs.get("voice", "")))

                async def save(self, path: str) -> None:
                    Path(path).write_bytes(mp3_bytes)

            fake_edge_ok = types.SimpleNamespace(Communicate=_OkEdge)
            with mock.patch.dict(sys.modules, {"edge_tts": fake_edge_ok}):
                out_p2, dur2, backend2 = audio_engine.synthesize_scene_voice(
                    "Gióng gọi mẹ giữa sân vào mỗi sáng.",
                    VoiceRole.MALE_LEAD.value,
                    tmp / "bac_edge.mp3",
                    allow_network_tts=True,
                    sherpa_model_dir=sh_dir,
                    vieneu_model_dir=vn_dir,
                    region=VoiceRegion.BAC.value,
                    voice_profile=p_child,
                )
            self.assertEqual(backend2, "edge_tts")
            self.assertTrue(edge_voices)
            self.assertTrue(edge_voices[0].startswith("vi-VN-"))
            self.assertTrue(out_p2.is_file())
            self.assertGreater(dur2, 0.3)

            # 2c. OFFLINE (allow_network_tts=False) -> edge_tts VẪN BỊ CẤM, fallback local (sherpa/offline).
            edge_called[0] = False
            with mock.patch.dict(sys.modules, {"edge_tts": fake_edge_mod}):
                out_p3, _dur3, backend3 = audio_engine.synthesize_scene_voice(
                    "Không bao giờ dùng giọng Sài Gòn cho vai Phù Đổng.",
                    VoiceRole.MALE_LEAD.value,
                    tmp / "bac_offline.mp3",
                    allow_network_tts=False,
                    sherpa_model_dir=sh_dir,
                    vieneu_model_dir=vn_dir,
                    region=VoiceRegion.BAC.value,
                    voice_profile=p_child,
                )
            self.assertFalse(edge_called[0])
            self.assertNotEqual(backend3, "edge_tts")
            self.assertTrue(out_p3.is_file())

    def test_4layer_clean_sidechain_acoustic_folk_bgm_and_timed_foley(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            sc = SceneSpec(
                scene_id="sc_sound",
                scene_index=1,
                setting_key="village_home",
                characters_present=["me_giong", "giong"],
                dialogue_turns=[
                    DialogueTurn(
                        turn_index=0,
                        speaker_id="me_giong",
                        speaker_name="Bà Đỗ",
                        speaker_role=VoiceRole.ELDER.value,
                        text="Con rửa tay sạch rồi vào ăn khoai.",
                    )
                ],
                acting_beats=[
                    ActingBeat(
                        beat_id="b_wash",
                        beat_index=0,
                        beat_kind="silent_acting",
                        duration_sec=2.0,
                        sfx_cues=["water_splash"],
                        foley_offset_ms=400,
                    ),
                    ActingBeat(
                        beat_id="b_talk",
                        beat_index=1,
                        beat_kind="dialogue",
                        turn_index=0,
                        speaker_id="me_giong",
                    ),
                ],
            )
            voice_wav, v_dur, _bk, timings = audio_engine.synthesize_scene_dialogue_turns(
                sc, tmp / "sc_sound_voice.wav", allow_network_tts=False
            )
            pcm, sr = _read_wav_f32(voice_wav)
            # First 1.8s (inside the 2.0s silent_acting beat) MUST be quiet room tone << sidechain threshold 0.03!
            silent_slice = pcm[: int(1.8 * sr)]
            silent_peak = float(np.max(np.abs(silent_slice)))
            self.assertLess(silent_peak, 0.02, f"Foley burst leaked onto clean voice sidechain stem: peak={silent_peak}")
            self.assertEqual(timings[0]["beat_kind"], "silent_acting")

            # Acoustic folk BGM (`romantic_soft` Sáo Trúc + Đàn Tranh) & water_splash foley
            bgm_wav = audio_engine.synthesize_procedural_bgm("romantic_soft", 6.0, tmp / "folk_bgm.wav")
            water_wav = audio_engine.synthesize_procedural_sfx("water_splash", tmp / "water.wav")
            amb_wav = audio_engine.synthesize_procedural_sfx("bamboo_wind", tmp / "veo_amb.wav")
            self.assertTrue(bgm_wav.is_file() and bgm_wav.stat().st_size > 10000)
            self.assertTrue(water_wav.is_file() and water_wav.stat().st_size > 10000)

            mix_m4a = audio_engine.build_episode_audio_mix(
                [(voice_wav, v_dur, v_dur, [])],
                bgm_wav,
                tmp / "ep_mix.m4a",
                sfx_dir=tmp / "sfx",
                timed_sfx_events=[("water_splash", 400, 0.55)],
                ambient_bed_entries=[(amb_wav, 0, 2.0)],
            )
            self.assertTrue(mix_m4a.is_file())
            self.assertAlmostEqual(audio_engine.measure_duration_sec(mix_m4a), v_dur, delta=0.15)


if __name__ == "__main__":
    unittest.main()
