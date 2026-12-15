"""Unit tests for MakingMovie Studio V5.2 Cinematic Continuity, 2-Stage Flow & 4GB Offline Video."""

from __future__ import annotations

import base64
import io
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image

import cli
from making_movie import (
    audio_engine,
    flow_studio_bridge,
    offline_video_4gb,
    prompt_director,
    quota_bridge,
    render_pipeline,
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
    SfxTag,
    ShotSpec,
    ShotType,
    TransitionKind,
    VoiceRole,
    WorldBible,
    get_resolution_dims,
    read_json,
)
from making_movie.shot_director import FLOW_5S_SAFE_MAX_SEC, ShotDirector
from mywork_shared.media_waterfall import FFMPEG_BIN


def _make_textured_pil(width: int = 1280, height: int = 720, hue_shift: int = 0) -> Image.Image:
    x = np.linspace(0, 1, width, dtype=np.float32)[None, :]
    y = np.linspace(0, 1, height, dtype=np.float32)[:, None]
    rng = np.random.default_rng(101 + hue_shift)
    noise = rng.normal(0.0, 14.0, (height, width)).astype(np.float32)
    r = np.clip(45 + 165 * x + 35 * np.sin(y * 11.0) + hue_shift + noise, 8, 245)
    g = np.clip(35 + 145 * y + 30 * np.cos(x * 13.0) + (hue_shift // 2) + noise, 8, 245)
    b = np.clip(55 + 120 * (1.0 - x * 0.6) + 25 * np.sin((x + y) * 9.0) + noise, 8, 245)
    arr = np.stack([r, g, b], axis=-1).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB")


def _make_non_rigid_test_mp4(out_mp4: Path, duration_sec: float = 3.0, fps: int = 24) -> Path:
    """Synthesize a genuine localized non-rigid moving actor on a static tripod background."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    w, h = 320, 180
    n_frames = max(12, int(round(duration_sec * fps)))
    bg_img = _make_textured_pil(w, h, hue_shift=15)
    bg_arr = np.asarray(bg_img, dtype=np.float32)
    yy, xx = np.meshgrid(np.arange(h, dtype=np.float32), np.arange(w, dtype=np.float32), indexing="ij")

    raw_frames = bytearray()
    for fi in range(n_frames):
        frame = bg_arr.copy()
        cx = 210.0 + 14.0 * np.sin(2.0 * np.pi * fi / max(1, n_frames))
        cy = 92.0 + 10.0 * np.cos(2.0 * np.pi * 2.0 * fi / max(1, n_frames))
        mask = ((xx - cx) ** 2) / (26.0**2) + ((yy - cy) ** 2) / (38.0**2) <= 1.0
        wave = 45.0 * np.sin(0.35 * xx + 0.5 * fi) + 35.0 * np.cos(0.35 * yy - 0.4 * fi)
        frame[mask, 0] = np.clip(150.0 + wave[mask], 15, 245)
        frame[mask, 1] = np.clip(110.0 - 0.6 * wave[mask], 15, 245)
        frame[mask, 2] = np.clip(85.0 + 0.4 * wave[mask], 15, 245)
        raw_frames.extend(frame.astype(np.uint8).tobytes())

    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{w}x{h}",
        "-r",
        str(fps),
        "-i",
        "pipe:0",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-pix_fmt",
        "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.run(cmd, input=bytes(raw_frames), capture_output=True, timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg test mp4 failed: {proc.stderr.decode('utf-8', 'replace')}")
    return out_mp4


class TestV52CinematicContinuity(unittest.TestCase):
    def test_native_24fps_profiles_and_cli_13_subcommands(self) -> None:
        self.assertEqual(get_resolution_dims(ResolutionProfile.P720_24.value), (1280, 720, 24))
        self.assertEqual(get_resolution_dims(ResolutionProfile.P1080_24.value), (1920, 1080, 24))

        cfg = ProjectConfig.from_dict(
            {
                "project_slug": "v52_test",
                "title": "V5.2 Test",
                "resolution_profile": "720p24",
                "enable_offline_4gb_fallback": True,
                "pause_at_keyframes": True,
            }
        )
        self.assertEqual(cfg.resolution_profile, "720p24")
        self.assertTrue(cfg.enable_offline_4gb_fallback)
        self.assertTrue(cfg.pause_at_keyframes)

        parser = cli.build_parser()
        sub_actions = [a for a in parser._actions if hasattr(a, "_name_parser_map")]
        self.assertEqual(len(sub_actions[0]._name_parser_map), 13)
        parsed = parser.parse_args(
            [
                "render-episode",
                "--slug",
                "thanh_giong_90m",
                "--episode",
                "1",
                "--resolution",
                "720p24",
                "--pause-at-keyframes",
                "--offline-4gb",
            ]
        )
        self.assertTrue(parsed.pause_at_keyframes)
        self.assertTrue(parsed.offline_4gb)
        self.assertEqual(parsed.resolution, "720p24")

    def test_180_degree_floorplan_invariance_and_prompt_sanitization(self) -> None:
        fp = SceneFloorplan(
            axis_180_left_char_id="me_giong",
            axis_180_right_char_id="giong",
            prop_progression=["on_porch", "entered_kitchen", "seated_hearth"],
            retired_props_by_state={"entered_kitchen": ["bundle of dry firewood"]},
        )
        char_names = {"me_giong": "Bà Đỗ", "giong": "Gióng"}

        # Alternating speakers MUST NEVER swap screen sides!
        blk_mother = prompt_director.resolve_spatial_blocking(
            "Con ngồi xuống kẻo lạnh",
            "clay hearth kitchen",
            "village_home",
            subject_name="Bà Đỗ",
            subject_char_id="me_giong",
            characters_present=["me_giong", "giong"],
            char_names=char_names,
            floorplan=fp,
        )
        blk_giong = prompt_director.resolve_spatial_blocking(
            "Mẹ ăn cơm trắng đi",
            "clay hearth kitchen",
            "village_home",
            subject_name="Gióng",
            subject_char_id="giong",
            characters_present=["me_giong", "giong"],
            char_names=char_names,
            floorplan=fp,
        )
        self.assertEqual(blk_mother.camera_blocking, "locked_180_axis")
        self.assertIn("positioned on frame-left looking screen-right", blk_mother.actor_gaze_directive)
        self.assertEqual(blk_giong.camera_blocking, "locked_180_axis")
        self.assertIn("positioned on frame-right looking screen-left", blk_giong.actor_gaze_directive)

        # Monotonic prop retirement & wall-text syntax sanitization
        retired_at_1 = fp.retired_props_at("on_porch")
        retired_at_3 = fp.retired_props_at("seated_hearth")
        self.assertEqual(retired_at_1, [])
        self.assertIn("bundle of dry firewood", retired_at_3)

        dirty = (
            "[seed=12345] Bà Đỗ (Mẹ Gióng) sits — beside Gióng (19-year-old broad-shouldered youth) "
            "carrying a bundle of dry firewood (5s, fast mode)."
        )
        cleaned = prompt_director.sanitize_flow_prompt_syntax(dirty, retired_props=retired_at_3)
        self.assertNotIn("[seed=", cleaned)
        self.assertNotIn("(Mẹ Gióng)", cleaned)
        self.assertNotIn("—", cleaned)
        self.assertNotIn("bundle of dry firewood", cleaned.lower())
        self.assertIn("(19-year-old broad-shouldered youth)", cleaned)

    def test_speaker_lipsync_vs_silent_acting_and_no_closed_lips_or_weapon(self) -> None:
        bible = WorldBible(
            project_slug="tg",
            title="Thánh Gióng",
            genre_id="historical_heroic",
            characters={
                "me_giong": CharacterProfile(
                    char_id="me_giong",
                    name="Bà Đỗ",
                    voice_role=VoiceRole.ELDER.value,
                    outfit_locked="patched dark-brown coarse hemp blouse",
                ),
                "giong": CharacterProfile(
                    char_id="giong",
                    name="Gióng",
                    voice_role=VoiceRole.MALE_LEAD.value,
                    outfit_locked="coarse brown linen tunic",
                ),
            },
        )
        fp = SceneFloorplan(axis_180_left_char_id="me_giong", axis_180_right_char_id="giong")
        sz_porch = SceneSubZone(
            sub_zone_id="courtyard_porch",
            zone_type="EXT",
            display_name="Courtyard Porch",
            empty_plate_prompt_en="mud porch exterior with woven bamboo wall and low doorway",
        )
        sz_hearth = SceneSubZone(
            sub_zone_id="kitchen_hearth",
            zone_type="INT",
            display_name="Kitchen Hearth",
            empty_plate_prompt_en="humble thatch kitchen with single glowing clay hearth",
        )
        director = ShotDirector()
        scene = SceneSpec(
            scene_id="sc_01",
            scene_index=1,
            setting_key="village_home",
            characters_present=["me_giong", "giong"],
            speaker_role=VoiceRole.NARRATOR.value,
            speaker_name="Narrator",
            floorplan=fp,
            sub_zones=[sz_porch, sz_hearth],
            dialogue_turns=[
                DialogueTurn(
                    turn_index=0,
                    speaker_id="narrator",
                    speaker_name="Narrator",
                    speaker_role=VoiceRole.NARRATOR.value,
                    text="Chiều muộn nơi túp lều nghèo làng Phù Đổng.",
                ),
                DialogueTurn(
                    turn_index=1,
                    speaker_id="me_giong",
                    speaker_name="Bà Đỗ",
                    speaker_role=VoiceRole.ELDER.value,
                    text="Con vào bếp ngồi cho ấm tay.",
                ),
                DialogueTurn(
                    turn_index=2,
                    speaker_id="giong",
                    speaker_name="Gióng",
                    speaker_role=VoiceRole.MALE_LEAD.value,
                    text="Mẹ ăn bát cơm trắng này đi ạ.",
                ),
            ],
            acting_beats=[
                ActingBeat(
                    beat_id="b01",
                    beat_index=0,
                    beat_kind="silent_acting",
                    duration_sec=2.8,
                    speaker_id="giong",
                    sub_zone_id="courtyard_porch",
                    action_delta_en="Gióng sets bundle outside on porch and wipes sweat from brow",
                    sfx_cues=[SfxTag.BAMBOO_WIND.value],
                ),
                ActingBeat(beat_id="b02", beat_index=1, beat_kind="dialogue", turn_index=0, sub_zone_id="kitchen_hearth"),
                ActingBeat(
                    beat_id="b03",
                    beat_index=2,
                    beat_kind="dialogue",
                    turn_index=1,
                    speaker_id="me_giong",
                    speaker_name="Bà Đỗ",
                    speaker_role=VoiceRole.ELDER.value,
                    sub_zone_id="kitchen_hearth",
                ),
                ActingBeat(
                    beat_id="b04",
                    beat_index=3,
                    beat_kind="silent_acting",
                    duration_sec=2.6,
                    speaker_id="giong",
                    sub_zone_id="kitchen_hearth",
                    action_delta_en="Gióng gently pushes the single bowl of white rice toward Bà Đỗ",
                    sfx_cues=[SfxTag.HEARTH_FIRE_SOFT.value],
                ),
                ActingBeat(
                    beat_id="b05",
                    beat_index=4,
                    beat_kind="dialogue",
                    turn_index=2,
                    speaker_id="giong",
                    speaker_name="Gióng",
                    speaker_role=VoiceRole.MALE_LEAD.value,
                    sub_zone_id="kitchen_hearth",
                ),
            ],
        )
        _fp, setups = director.plan_coverage_setups(scene, bible=bible)
        scene.camera_setups = setups
        self.assertGreaterEqual(len(scene.camera_setups), 4)
        setup_map_local = {cs.setup_id: cs for cs in setups}
        # Assign MCU setups to speaking beats so closeup_only lip-sync activates naturally
        for b_item in scene.acting_beats:
            if b_item.speaker_id == "me_giong" and "SETUP_C_LEFT_MCU" in setup_map_local:
                b_item.setup_id = "SETUP_C_LEFT_MCU"
            elif b_item.speaker_id == "giong" and b_item.beat_kind == "dialogue" and "SETUP_D_RIGHT_MCU" in setup_map_local:
                b_item.setup_id = "SETUP_D_RIGHT_MCU"
            elif b_item.beat_id == "b01" and "SETUP_A_ESTABLISHING" in setup_map_local:
                b_item.setup_id = "SETUP_A_ESTABLISHING"
            elif "SETUP_B_2SHOT_MASTER" in setup_map_local:
                b_item.setup_id = "SETUP_B_2SHOT_MASTER"

        with tempfile.TemporaryDirectory() as td:
            out_wav, total_dur, _backend, timings = audio_engine.synthesize_scene_dialogue_turns(
                scene,
                Path(td) / "sc_01.wav",
                bible=bible,
                allow_network_tts=False,
            )
            self.assertTrue(out_wav.is_file())
            self.assertEqual(len(timings), 5)
            self.assertEqual(timings[0]["beat_kind"], "silent_acting")
            self.assertEqual(timings[3]["beat_kind"], "silent_acting")

            shots = director.split_scene_into_shots(
                scene,
                total_dur,
                bible=bible,
                dialogue_prompt_mode="closeup_only",
                turn_timings=timings,
            )
            self.assertGreaterEqual(len(shots), 5)
            scene.shots = shots

            spoken_shots = [sh for sh in shots if sh.spoken_in_flow_prompt]
            silent_shots = [sh for sh in shots if not sh.spoken_in_flow_prompt]
            self.assertGreaterEqual(len(spoken_shots), 2, "Mother and Giong turns must lip-sync!")
            self.assertGreaterEqual(len(silent_shots), 3, "Silent beats & narrator must stay non-spoken!")

            for sh in shots:
                self.assertLessEqual(sh.duration_sec, FLOW_5S_SAFE_MAX_SEC + 0.01)
                self.assertEqual(sh.flow_job_mode, FlowJobMode.FRAMES_TO_VIDEO.value)
                self.assertIn(
                    sh.transition_kind,
                    {
                        TransitionKind.ANGLE_CUT.value,
                        TransitionKind.RETURN_TO_SETUP.value,
                        TransitionKind.SEAMLESS_CHAIN.value,
                    },
                )
                vp = director.build_shot_video_prompt(sh, scene, bible=bible)
                self.assertNotIn("closed lips", vp.lower())
                self.assertNotIn("gripping weapon", vp.lower())

            cues = subtitle_engine.build_shot_subtitle_cues([scene], [total_dur])
            self.assertEqual(len(cues), 3, "Silent acting beats must emit zero subtitle cues!")

    def test_zero_ui_text_wardrobe_passport_and_subzone_location_library(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = ProjectConfig(project_slug="lib_v52", title="Lib V52", data_root=td)
            w_lib = quota_bridge.WardrobeAssetLibrary(cfg)
            src_im = _make_textured_pil(512, 512, hue_shift=30)
            src_path = Path(td) / "portrait.png"
            src_im.save(src_path, format="PNG")
            giong_prof = CharacterProfile(
                char_id="giong",
                name="Gióng",
                voice_role=VoiceRole.MALE_LEAD.value,
                portrait_path=str(src_path),
                identity_portrait_path=str(src_path),
                outfit_locked="coarse brown linen tunic without firewood",
            )

            passport_p = w_lib.get_or_build_passport(
                giong_prof,
                age_stage="young",
                wardrobe_state_id="coarse_tunic_clean",
                persist=True,
            )
            self.assertIsNotNone(passport_p)
            assert passport_p is not None
            self.assertTrue(passport_p.is_file())
            sidecar = passport_p.with_suffix(".json")
            self.assertTrue(sidecar.is_file())
            meta = read_json(sidecar)
            self.assertEqual(meta["char_id"], "giong")
            self.assertEqual(meta["wardrobe_state_id"], "coarse_tunic_clean")
            self.assertTrue(meta["zero_ui_text_overlay"])
            with Image.open(passport_p) as pim:
                self.assertEqual(pim.size, (1280, 720))

            l_lib = quota_bridge.LocationEpochLibrary(cfg)
            p_porch = Path(td) / "porch.png"
            p_hearth = Path(td) / "hearth.png"
            _make_textured_pil(640, 360, hue_shift=10).save(p_porch, format="PNG")
            _make_textured_pil(640, 360, hue_shift=80).save(p_hearth, format="PNG")

            w1 = l_lib.register_epoch_anchor("village_home", "epoch_00", p_porch, sub_zone_id="courtyard_porch")
            w2 = l_lib.register_epoch_anchor("village_home", "epoch_00", p_hearth, sub_zone_id="kitchen_hearth")
            self.assertNotEqual(w1, w2)
            self.assertEqual(
                l_lib.get_epoch_anchor("village_home", "epoch_00", sub_zone_id="courtyard_porch"), w1
            )
            self.assertEqual(
                l_lib.get_epoch_anchor("village_home", "epoch_00", sub_zone_id="kitchen_hearth"), w2
            )

    def test_flow_image_job_pause_at_keyframes_and_normalized_prev_shot_chaining(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            bridge = flow_studio_bridge.FlowStudioBridge(port=0, data_root=tmp)
            bridge.start()
            try:
                buf = io.BytesIO()
                _make_textured_pil(1280, 720, hue_shift=25).save(buf, format="WEBP", quality=90)
                fake_img_b64 = base64.b64encode(buf.getvalue()).decode("ascii")

                def _worker() -> None:
                    for _ in range(30):
                        hb = bridge.record_heartbeat("slot_1", dispatch_next=True)
                        job = hb.get("job")
                        if job:
                            bridge.record_result(
                                {
                                    "job_id": job["job_id"],
                                    "slot_id": "slot_1",
                                    "ok": True,
                                    "image_b64": fake_img_b64,
                                }
                            )
                            return
                        time.sleep(0.03)

                bridge.record_heartbeat("slot_1", dispatch_next=False)
                t = threading.Thread(target=_worker, daemon=True)
                t.start()
                out_png = tmp / "stage1_keyframe.png"
                got = flow_studio_bridge.submit_flow_image_job(
                    "Tripod master shot of hearth",
                    out_path=out_png,
                    bridge=bridge,
                    timeout_sec=5.0,
                )
                t.join(timeout=2.0)
                self.assertEqual(got, out_png)
                self.assertTrue(out_png.is_file())
                with Image.open(out_png) as im_check:
                    self.assertEqual(im_check.format, "PNG")
                    self.assertEqual(im_check.size, (1280, 720))

                # Verify pause_at_keyframes=True halts cleanly after Stage 1 storyboard_contact_sheet.png
                cfg = ProjectConfig(
                    project_slug="pause_proj",
                    title="Pause Test",
                    data_root=str(tmp),
                    resolution_profile="720p24",
                    require_generative_motion=True,
                )
                bible = WorldBible(project_slug="pause_proj", title="Pause Test")
                sc = SceneSpec(
                    scene_id="sc_01",
                    scene_index=1,
                    narration_text="Một buổi chiều bên bếp lửa.",
                    camera_setups=[
                        CameraSetupSpec(
                            setup_id="SETUP_B_HEARTH_MASTER",
                            sub_zone_id="kitchen_hearth",
                            shot_scale="MS",
                            anchor_keyframe_path=str(out_png),
                        )
                    ],
                )
                ep = EpisodePlan(episode_num=1, episode_code="ep_001", title="Ep 1", scenes=[sc])
                res_pause = render_pipeline.render_episode(
                    cfg,
                    bible,
                    ep,
                    allow_network_tts=False,
                    pause_at_keyframes=True,
                )
                self.assertTrue(res_pause.ok)
                self.assertEqual(res_pause.encoder_used, "paused_at_keyframes")
                self.assertTrue(Path(res_pause.output_mp4).name.endswith("storyboard_contact_sheet.png"))
                self.assertTrue(Path(res_pause.output_mp4).is_file())
            finally:
                bridge.stop()

            # Verify normalized prev_shot_mp4 chaining: 8s raw clip (0..5.2s RED, 5.2..8.0s BLUE) trimmed to ~3.5s shot
            # MUST chain RED last frame (from normalized clip), NEVER BLUE (from raw 8s tail)!
            raw_two_color = tmp / "two_color_8s.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-loglevel",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=red:s=320x180:r=24:d=5.2",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=blue:s=320x180:r=24:d=2.8",
                    "-filter_complex",
                    "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]",
                    "-map",
                    "[v]",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    str(raw_two_color),
                ],
                check=True,
                capture_output=True,
            )
            seen_prev_frames: list[np.ndarray] = []

            def _fake_resolve(shot, config, bible, out_dir, **kwargs):
                prev_mp4 = kwargs.get("prev_shot_mp4")
                if prev_mp4 is not None and Path(prev_mp4).is_file():
                    lf = Path(out_dir) / "_inspect_prev_last.png"
                    video_motion_router.extract_last_frame(prev_mp4, lf)
                    with Image.open(lf) as pim:
                        seen_prev_frames.append(np.asarray(pim.convert("RGB"), dtype=np.float32))
                dst = Path(out_dir) / f"{shot.shot_id}_mock.mp4"
                dst.write_bytes(raw_two_color.read_bytes())
                return "tier2_flow_studio", dst

            cfg2 = ProjectConfig(
                project_slug="chain_proj",
                title="Chain Test",
                data_root=str(tmp),
                resolution_profile="720p24",
                require_generative_motion=True,
                burn_subtitles=False,
            )
            bible2 = WorldBible(project_slug="chain_proj", title="Chain Test")
            sc2 = SceneSpec(
                scene_id="sc_chain",
                scene_index=1,
                shots=[
                    ShotSpec(
                        shot_id="sc_chain_shot_01",
                        scene_id="sc_chain",
                        shot_index=1,
                        duration_sec=2.4,
                        dialogue_text="Buổi chiều sương khói giăng mờ trên mái lá làng Phù Đổng.",
                    ),
                    ShotSpec(
                        shot_id="sc_chain_shot_02",
                        scene_id="sc_chain",
                        shot_index=2,
                        duration_sec=2.4,
                        dialogue_text="Bên bếp lửa hồng hai mẹ con lặng lẽ sẻ chia từng củ khoai nóng.",
                        chain_from_prev_last_frame=True,
                        transition_kind=TransitionKind.SEAMLESS_CHAIN.value,
                    ),
                ],
                narration_text=(
                    "Buổi chiều sương khói giăng mờ trên mái lá làng Phù Đổng. "
                    "Bên bếp lửa hồng hai mẹ con lặng lẽ sẻ chia từng củ khoai nóng."
                ),
            )
            ep2 = EpisodePlan(episode_num=1, episode_code="ep_001", title="Chain Ep", scenes=[sc2])
            with mock.patch("making_movie.video_motion_router.resolve_shot_video", side_effect=_fake_resolve):
                res2 = render_pipeline.render_episode(
                    cfg2,
                    bible2,
                    ep2,
                    allow_network_tts=False,
                    enforce_qa=False,
                )
            self.assertTrue(res2.ok)
            self.assertEqual(len(seen_prev_frames), 1)
            mean_rgb = seen_prev_frames[0].mean(axis=(0, 1))
            self.assertGreater(mean_rgb[0], 180.0, f"Expected RED trimmed frame, got RGB={mean_rgb}")
            self.assertLess(mean_rgb[2], 60.0, f"Unshown BLUE 6s tail leaked into prev_shot_mp4: RGB={mean_rgb}")

    def test_transition_continuity_3branch_and_offline_4gb_adapter(self) -> None:
        im_a = _make_textured_pil(320, 180, hue_shift=10)
        im_a_near = _make_textured_pil(320, 180, hue_shift=12)
        im_reverse_same_palette = im_a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

        r_chain = visual_qa_gate.check_shot_transition_continuity(im_a, im_a_near, "seamless_chain")
        self.assertTrue(r_chain["ok"])

        r_ret = visual_qa_gate.check_shot_transition_continuity(
            Image.new("RGB", (320, 180), (5, 5, 5)),
            im_a_near,
            "return_to_setup",
            setup_anchor_frame=im_a,
        )
        self.assertTrue(r_ret["ok"])

        r_cut = visual_qa_gate.check_shot_transition_continuity(
            im_a,
            im_reverse_same_palette,
            "angle_cut",
        )
        self.assertTrue(r_cut["ok"])

        # Offline 4GB VRAM safety invariants
        self.assertEqual(offline_video_4gb.compute_wan_frame_count(3.0, 16), 49)  # 4*12 + 1
        self.assertEqual((offline_video_4gb.compute_wan_frame_count(4.2, 16) - 1) % 4, 0)
        self.assertEqual(offline_video_4gb.resolve_safe_4gb_gen_dims("16:9"), (832, 480))
        self.assertEqual(offline_video_4gb.resolve_safe_4gb_gen_dims("9:16"), (480, 832))

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            status = offline_video_4gb.probe_offline_4gb_engines(tmp)
            self.assertFalse(status.t2v_ready)
            self.assertFalse(status.ti2v_ready)

            # Create lightweight dummy files to test command builder & opt-in router tier5_offline_4gb
            eng = offline_video_4gb.offline_engines_root(tmp)
            (eng / "sd_cpp").mkdir(parents=True, exist_ok=True)
            (eng / "models").mkdir(parents=True, exist_ok=True)
            sd_exe = eng / "sd_cpp" / "sd-cli.exe"
            sd_exe.write_bytes(b"MZ")
            (eng / "sd_cpp" / "cudart64_12.dll").write_bytes(b"MZ")
            (eng / "sd_cpp" / "cublas64_12.dll").write_bytes(b"MZ")
            t2v_gguf = eng / "models" / "Wan2.1-T2V-1.3B-Q4_K_M.gguf"
            t2v_gguf.write_bytes(b"GGUF")
            umt5 = eng / "models" / "umt5-xxl-encoder-Q4_K_M.gguf"
            umt5.write_bytes(b"GGUF")
            tae1 = eng / "models" / "taew2_1.safetensors"
            tae1.write_bytes(b"SAFETENSORS")

            st2 = offline_video_4gb.probe_offline_4gb_engines(tmp)
            self.assertTrue(st2.t2v_ready)
            cmd, mode_tag = offline_video_4gb.build_sd_cpp_vid_gen_command(
                st2,
                prompt="hearth fire flickering in thatch cottage",
                out_avi_path=tmp / "raw.avi",
                target_duration_sec=2.0,
                aspect_ratio="16:9",
                seed=77,
            )
            self.assertEqual(mode_tag, "sd_cpp_wan21_t2v_1_3b_q4")
            self.assertIn("vid_gen", cmd)
            self.assertIn("--vae-conv-direct", cmd)
            self.assertIn("--offload-to-cpu", cmd)
            self.assertIn("--diffusion-fa", cmd)
            self.assertIn("832", cmd)
            self.assertIn("480", cmd)
            self.assertTrue(cmd[-1].endswith(".avi"))

            # Verify video_motion_router uses tier5_offline_4gb ONLY when enable_offline_4gb_fallback=True
            valid_mp4 = _make_non_rigid_test_mp4(tmp / "valid_non_rigid.mp4", duration_sec=2.5, fps=24)
            cfg_off = ProjectConfig(
                project_slug="off_test",
                title="Off Test",
                data_root=str(tmp),
                resolution_profile="720p24",
                enable_offline_4gb_fallback=True,
            )
            bible_off = WorldBible(project_slug="off_test", title="Off Test")
            seed_img_p = tmp / "seed_off.png"
            im_a.save(seed_img_p, format="PNG")
            shot_off = ShotSpec(
                shot_id="sc_01_shot_01",
                scene_id="sc_01",
                shot_index=1,
                duration_sec=2.5,
                first_frame_path=str(seed_img_p),
            )

            def _fake_offline_gen(prompt, out_mp4, **kwargs):
                Path(out_mp4).write_bytes(valid_mp4.read_bytes())
                return Path(out_mp4), "sd_cpp_wan21_t2v_1_3b_q4"

            with (
                mock.patch("making_movie.ai_media_clients.ZeroKeyMediaClient.generate_shot_i2v", return_value=(None, "cooled_down")),
                mock.patch("making_movie.offline_video_4gb.generate_offline_4gb_video", side_effect=_fake_offline_gen),
            ):
                tier, resolved = video_motion_router.resolve_shot_video(
                    shot_off,
                    cfg_off,
                    bible_off,
                    tmp / "shots_out",
                    flow_bridge=None,
                    enforce_qa=True,
                )
            self.assertEqual(tier, "tier5_offline_4gb")
            self.assertTrue(resolved.is_file())

            # CausVid LoRA MUST embed <lora:STEM:1.0> in -p prompt when reducing steps to 4!
            lora_dir = eng / "models" / "loras"
            lora_dir.mkdir(parents=True, exist_ok=True)
            (lora_dir / "CausVid-1.3B-4step.safetensors").write_bytes(b"SAFETENSORS")
            st_lora = offline_video_4gb.probe_offline_4gb_engines(tmp)
            self.assertEqual(st_lora.causvid_1_3b_lora_stem, "CausVid-1.3B-4step")
            cmd_lora, _ = offline_video_4gb.build_sd_cpp_vid_gen_command(
                st_lora,
                prompt="misty bamboo grove at dawn",
                out_avi_path=tmp / "raw_lora.avi",
            )
            self.assertIn("--lora-model-dir", cmd_lora)
            p_idx = cmd_lora.index("-p")
            self.assertIn("<lora:CausVid-1.3B-4step:1.0>", cmd_lora[p_idx + 1])
            steps_idx = cmd_lora.index("--steps")
            self.assertEqual(cmd_lora[steps_idx + 1], "4")

    def test_listener_reaction_cutaway_stage2_resume_and_490s_frame_cap(self) -> None:
        bible = WorldBible(
            project_slug="tg_lr",
            title="Listener Reaction Test",
            genre_id="historical_heroic",
            characters={
                "me_giong": CharacterProfile(
                    char_id="me_giong",
                    name="Bà Đỗ",
                    voice_role=VoiceRole.ELDER.value,
                    outfit_locked="patched brown hemp blouse, empty hands without props",
                ),
                "giong": CharacterProfile(
                    char_id="giong",
                    name="Gióng",
                    voice_role=VoiceRole.MALE_LEAD.value,
                    outfit_locked="sleeveless brown hemp tunic, empty hands without props",
                ),
            },
        )
        from making_movie import story_engine

        # Prop-free civilians MUST NOT receive fantasy jade seal / spirit weapon artifacts
        story_engine.ensure_character_visual_dna(bible.characters["me_giong"], "historical_heroic")
        self.assertEqual(
            bible.characters["me_giong"].visual_dna_en["weapon_artifact"],
            "empty bare hands without weapons or props",
        )

        fp = SceneFloorplan(axis_180_left_char_id="me_giong", axis_180_right_char_id="giong")
        setups = [
            CameraSetupSpec(
                setup_id="SETUP_C_MOTHER_LEFT_MCU",
                sub_zone_id="kitchen_hearth",
                shot_scale="MCU",
                primary_char_id="me_giong",
                visible_char_ids=["me_giong"],
                framing_prompt_en="Tripod 50mm MCU of Ba Do on frame-left looking screen-right",
            ),
            CameraSetupSpec(
                setup_id="SETUP_D_GIONG_RIGHT_MCU",
                sub_zone_id="kitchen_hearth",
                shot_scale="MCU",
                primary_char_id="giong",
                visible_char_ids=["giong"],
                framing_prompt_en="Tripod 50mm MCU of Giong on frame-right looking screen-left",
            ),
        ]
        scene = SceneSpec(
            scene_id="sc_lr",
            scene_index=1,
            setting_key="village_home",
            characters_present=["narrator", "me_giong", "giong"],
            floorplan=fp,
            camera_setups=setups,
            dialogue_turns=[
                DialogueTurn(
                    turn_index=0,
                    speaker_id="me_giong",
                    speaker_name="Bà Đỗ",
                    speaker_role=VoiceRole.ELDER.value,
                    text=(
                        "Cái thằng ranh, mẹ ăn khoai quen rồi. "
                        "Không có hạt cơm thì lấy sức đâu mà vác đá vác gỗ. "
                        "Ăn đi, chiều mẹ nấu thêm canh rau tập tàng."
                    ),
                )
            ],
            acting_beats=[
                ActingBeat(
                    beat_id="b_long_mother",
                    beat_index=0,
                    beat_kind="dialogue",
                    turn_index=0,
                    setup_id="SETUP_C_MOTHER_LEFT_MCU",
                    sub_zone_id="kitchen_hearth",
                    action_delta_en="Ba Do on frame-left shakes her head softly with an affectionate scolding smile",
                )
            ],
        )
        director = ShotDirector()
        # 11.2s turn -> 3 sub-shots; middle sub-shot MUST cut to listener Gióng silently!
        shots = director.split_scene_into_shots(
            scene,
            11.2,
            bible=bible,
            dialogue_prompt_mode="closeup_only",
            turn_timings=[{"beat_index": 0, "turn_index": 0, "start_sec": 0.0, "end_sec": 11.2, "beat_kind": "dialogue"}],
        )
        self.assertEqual(len(shots), 3)
        listener_shot = shots[1]
        self.assertEqual(listener_shot.setup_id, "SETUP_D_GIONG_RIGHT_MCU")
        self.assertFalse(listener_shot.spoken_in_flow_prompt)
        self.assertEqual(listener_shot.blocking_mode, "listener_reaction")
        self.assertIn("Gióng listens attentively", listener_shot.action_delta_en)
        self.assertNotIn("Ba Do on frame-left shakes her head", listener_shot.action_delta_en)

        vp_listener = director.build_shot_video_prompt(listener_shot, scene, bible=bible)
        self.assertIn("silent expressive acting", vp_listener)
        self.assertIn("zero human voice", vp_listener)
        self.assertNotIn("speaks naturally in Vietnamese", vp_listener)

        # Verify 24fps frame allocation never pushes 4.85s..4.90s shots above 4.90s (117 frames = 4.875s)
        alloc = render_pipeline._allocate_shot_frames(shots, round(11.2 * 24), 24)
        for sh_f in alloc:
            self.assertLessEqual(round(sh_f / 24.0, 3), FLOW_5S_SAFE_MAX_SEC)

        # Stage 1 -> Stage 2 resume in render_episode MUST NOT flip listener_shot.spoken_in_flow_prompt to True!
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            anchor_c = tmp / "anchor_c.png"
            anchor_d = tmp / "anchor_d.png"
            _make_textured_pil(640, 360, hue_shift=20).save(anchor_c, format="PNG")
            _make_textured_pil(640, 360, hue_shift=28).save(anchor_d, format="PNG")
            bible.characters["me_giong"].portrait_path = str(anchor_c)
            bible.characters["giong"].portrait_path = str(anchor_d)
            scene.camera_setups[0].anchor_keyframe_path = str(anchor_c)
            scene.camera_setups[1].anchor_keyframe_path = str(anchor_d)
            scene.shots = shots
            valid_clip = _make_non_rigid_test_mp4(tmp / "clip.mp4", duration_sec=4.8, fps=24)

            def _fake_res(sh_arg, cfg_arg, bib_arg, out_d, **kw):
                dst = Path(out_d) / f"{sh_arg.shot_id}_m.mp4"
                dst.write_bytes(valid_clip.read_bytes())
                return "tier2_flow_studio", dst

            cfg_lr = ProjectConfig(
                project_slug="lr_resume",
                title="LR Resume",
                data_root=str(tmp),
                resolution_profile="720p24",
                require_generative_motion=True,
                burn_subtitles=False,
            )
            ep_lr = EpisodePlan(episode_num=1, episode_code="ep_001", title="LR", scenes=[scene])
            with mock.patch("making_movie.video_motion_router.resolve_shot_video", side_effect=_fake_res):
                res_lr = render_pipeline.render_episode(
                    cfg_lr,
                    bible,
                    ep_lr,
                    allow_network_tts=False,
                    enforce_qa=True,
                )
            self.assertTrue(res_lr.ok)
            saved_ep = EpisodePlan.from_dict(read_json(Path(tmp) / "lr_resume" / "episodes" / "ep_001" / "storyboard.json"))
            saved_listener = saved_ep.scenes[0].shots[1]
            self.assertFalse(saved_listener.spoken_in_flow_prompt)
            self.assertEqual(saved_listener.blocking_mode, "listener_reaction")

    def test_end_frame_plumbing_repair_shot_v52_delta_and_gui_tab1_720p24(self) -> None:
        import gc
        import app

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            start_png = tmp / "start.png"
            end_png = tmp / "end.png"
            _make_textured_pil(320, 180, hue_shift=5).save(start_png, format="PNG")
            _make_textured_pil(320, 180, hue_shift=45).save(end_png, format="PNG")
            valid_clip = _make_non_rigid_test_mp4(tmp / "flow_dual.mp4", duration_sec=3.2, fps=24)

            # 1. ShotSpec.end_frame_path MUST forward to submit_flow_video_job as end_frame_path
            fake_bridge = mock.MagicMock()
            fake_bridge.is_running = True
            fake_bridge.healthy_slots.return_value = ["slot_1"]
            captured_submit_kw: dict[str, object] = {}

            def _fake_submit(prompt_str, **kw):
                captured_submit_kw.update(kw)
                out_p = Path(kw["out_path"])
                out_p.write_bytes(valid_clip.read_bytes())
                return out_p

            dual_shot = ShotSpec(
                shot_id="sc_dual_shot_01",
                scene_id="sc_dual",
                shot_index=1,
                duration_sec=3.0,
                flow_job_mode="frames_to_video",
                first_frame_path=str(start_png),
                end_frame_path=str(end_png),
            )
            cfg_d = ProjectConfig(
                project_slug="dual_proj",
                title="Dual Proj",
                data_root=str(tmp),
                resolution_profile="720p24",
            )
            bible_d = WorldBible(project_slug="dual_proj", title="Dual Proj")
            with mock.patch("making_movie.flow_studio_bridge.submit_flow_video_job", side_effect=_fake_submit):
                tier_d, _ = video_motion_router.resolve_shot_video(
                    dual_shot,
                    cfg_d,
                    bible_d,
                    tmp / "dual_out",
                    flow_bridge=fake_bridge,
                    enforce_qa=False,
                )
            self.assertEqual(tier_d, "tier2_flow_studio")
            self.assertEqual(Path(str(captured_submit_kw.get("start_frame_path"))), start_png)
            self.assertEqual(Path(str(captured_submit_kw.get("end_frame_path"))), end_png)

            # 2. repair_shot() on V5.2 frames_to_video MUST update shot.action_delta_en AND extract trimmed _last.png
            raw_two_color = tmp / "repair_8s.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-loglevel",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=green:s=320x180:r=24:d=4.5",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=blue:s=320x180:r=24:d=3.5",
                    "-filter_complex",
                    "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]",
                    "-map",
                    "[v]",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    str(raw_two_color),
                ],
                check=True,
                capture_output=True,
            )
            cfg_rep = ProjectConfig(
                project_slug="rep_v52",
                title="Repair V52",
                data_root=str(tmp),
                resolution_profile="720p24",
                require_generative_motion=True,
                burn_subtitles=False,
            )
            bible_rep = WorldBible(project_slug="rep_v52", title="Repair V52")
            sc_rep = SceneSpec(
                scene_id="sc_01",
                scene_index=1,
                narration_text="Buổi sáng bình yên dưới mái nhà tranh làng Phù Đổng.",
                shots=[
                    ShotSpec(
                        shot_id="sc_01_shot_01",
                        scene_id="sc_01",
                        shot_index=1,
                        duration_sec=2.5,
                        dialogue_text="Buổi sáng bình yên dưới mái nhà tranh làng Phù Đổng.",
                        flow_job_mode="frames_to_video",
                        first_frame_path=str(start_png),
                        action_delta_en="Original buggy delta prompt",
                    )
                ],
            )
            ep_rep = EpisodePlan(episode_num=1, episode_code="ep_001", title="Rep Ep", scenes=[sc_rep])
            seen_prompts: list[str] = []

            def _fake_rep_resolve(sh_arg, cfg_arg, bib_arg, out_d, **kw):
                vp = ShotDirector().build_shot_video_prompt(sh_arg, kw.get("scene"), bible=bib_arg)
                seen_prompts.append(vp)
                dst = Path(out_d) / f"{sh_arg.shot_id}_raw.mp4"
                dst.write_bytes(raw_two_color.read_bytes())
                return "tier2_flow_studio", dst

            with mock.patch("making_movie.video_motion_router.resolve_shot_video", side_effect=_fake_rep_resolve):
                r_init = render_pipeline.render_episode(
                    cfg_rep,
                    bible_rep,
                    ep_rep,
                    allow_network_tts=False,
                    enforce_qa=False,
                )
                self.assertTrue(r_init.ok)
                r_fix = render_pipeline.repair_shot(
                    cfg_rep,
                    bible_rep,
                    1,
                    "sc_01_shot_01",
                    defect_reason="listener_lipsync_bug",
                    corrective_prompt="Giong listens silently with natural resting lips",
                    enforce_qa=False,
                )
            self.assertTrue(r_fix.ok)
            self.assertIn("Giong listens silently with natural resting lips", seen_prompts[-1])
            last_png = tmp / "rep_v52" / "episodes" / "ep_001" / "shots" / "sc_01_shot_01_last.png"
            with Image.open(last_png) as lim:
                rgb_mean = np.asarray(lim.convert("RGB"), dtype=np.float32).mean(axis=(0, 1))
            self.assertGreater(rgb_mean[1], 100.0, f"Expected GREEN trimmed last frame, got {rgb_mean}")
            self.assertLess(rgb_mean[2], 60.0, f"Untrimmed BLUE tail leaked into repair _last.png: {rgb_mean}")

            # 3. GUI Tab 1 exposes 720p24/1080p24 & _ensure_project_loaded(overlay_ui=False) preserves 720p24
            from making_movie import story_engine

            story_engine.init_project(cfg_rep, title="Repair V52")
            studio = app.MakingMovieStudioApp(data_root=str(tmp))
            try:
                studio.root.withdraw()
                self.assertIn("720p24", studio.tab1_resolution_menu.cget("values"))
                self.assertIn("1080p24", studio.tab1_resolution_menu.cget("values"))
                studio.var_slug.set("rep_v52")
                loaded_cfg, _, _ = studio._ensure_project_loaded(studio._build_current_config(), overlay_ui=False)
                self.assertEqual(loaded_cfg.resolution_profile, "720p24")
            finally:
                studio.dispatcher.stop()
                studio.root.destroy()
                gc.collect()

    def test_cdp_driver_exclusivity_prevents_http_addon_job_stealing(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bridge = flow_studio_bridge.FlowStudioBridge(port=0, data_root=Path(td))
            bridge.start()
            try:
                bridge.record_heartbeat("slot_1", dispatch_next=False, driver_source="cdp_driver")
                jid = bridge.push_job(
                    {
                        "job_type": "generate",
                        "flow_job_mode": "frames_to_video",
                        "prompt": "Tripod silent reaction",
                    }
                )
                # Concurrent MV3 HTTP addon heartbeat MUST NOT steal the pending job while CDP owns slot_1
                hb_addon = bridge.record_heartbeat("slot_1", dispatch_next=True, driver_source="http_addon")
                self.assertIsNone(hb_addon.get("job"))

                # CDP driver claims the job cleanly
                hb_cdp = bridge.record_heartbeat("slot_1", dispatch_next=True, driver_source="cdp_driver")
                self.assertIsNotNone(hb_cdp.get("job"))
                self.assertEqual(hb_cdp["job"]["job_id"], jid)

                # While CDP is generating, an idle MV3 HTTP addon heartbeat MUST NOT reclaim the in-flight job!
                hb_addon_mid = bridge.record_heartbeat("slot_1", job_id=None, dispatch_next=True, driver_source="http_addon")
                self.assertIsNone(hb_addon_mid.get("job"))
                self.assertIn(jid, bridge._inflight)
            finally:
                bridge.stop()

    def test_lru_eviction_order_project_custom_preset_override_and_inspect_composer_modes(self) -> None:
        import os
        from making_movie import presets, story_engine

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            # 1. Out-of-alphabetical-order mtime LRU eviction MUST evict oldest ('z_oldest') before newest ('a_newest')
            w_dir = tmp / "lru_proj" / "characters" / "wardrobes"
            w_dir.mkdir(parents=True, exist_ok=True)
            z_oldest = w_dir / "z_oldest_passport.png"
            a_newest = w_dir / "a_newest_passport.png"
            z_oldest.write_bytes(b"X" * 600)
            z_oldest.with_suffix(".json").write_text('{"id":"z"}', encoding="utf-8")
            a_newest.write_bytes(b"Y" * 600)
            a_newest.with_suffix(".json").write_text('{"id":"a"}', encoding="utf-8")
            now_ts = time.time()
            os.utime(z_oldest, (now_ts - 120.0, now_ts - 120.0))
            os.utime(a_newest, (now_ts, now_ts))

            w_lib = quota_bridge.WardrobeAssetLibrary(tmp / "lru_proj", max_bytes=700)
            evicted = w_lib.evict_lru()
            self.assertEqual(evicted, [z_oldest])
            self.assertFalse(z_oldest.exists())
            self.assertFalse(z_oldest.with_suffix(".json").exists())
            self.assertTrue(a_newest.is_file())
            self.assertTrue(a_newest.with_suffix(".json").is_file())

            # 2. Project-scoped custom_presets/historical_heroic.json MUST override BUILTIN_PRESETS["historical_heroic"]
            cfg_p = ProjectConfig(
                project_slug="van_lang_proj",
                title="Van Lang",
                genre_id="historical_heroic",
                data_root=str(tmp),
            )
            proj_cdir = Path(tmp) / "van_lang_proj" / "custom_presets"
            override_preset = presets.GenrePreset(
                preset_id="historical_heroic",
                display_name="Van Lang Live Action Override",
                description="Custom Van Lang live-action override",
                visual_style_prompt="Authentic Van Lang Dong Son live-action cinema marker",
            )
            presets.save_custom_preset(override_preset, proj_cdir)
            for resolved_p in (
                video_motion_router._get_preset_safe("historical_heroic", cfg_p),
                quota_bridge._get_preset_safe("historical_heroic", cfg_p),
                story_engine._get_preset_safe("historical_heroic", cfg_p),
            ):
                self.assertEqual(resolved_p.display_name, "Van Lang Live Action Override")
                self.assertIn("Authentic Van Lang Dong Son", resolved_p.visual_style_prompt)

            # 3. 0-credit inspect_composer_modes() roundtrip on FlowStudioBridge
            bridge = flow_studio_bridge.FlowStudioBridge(port=0, data_root=tmp)
            bridge.start()
            try:
                bridge.record_heartbeat("slot_1", dispatch_next=False, driver_source="cdp_driver")

                def _inspect_worker() -> None:
                    for _ in range(30):
                        hb = bridge.record_heartbeat("slot_1", dispatch_next=True, driver_source="cdp_driver")
                        job = hb.get("job")
                        if job:
                            bridge.record_result(
                                {
                                    "job_id": job["job_id"],
                                    "slot_id": "slot_1",
                                    "ok": True,
                                    "meta": {"ok": True, "mode": job.get("flow_job_mode"), "summary": "Video · Khung hình · 16:9"},
                                }
                            )
                            return
                        time.sleep(0.02)

                wt = threading.Thread(target=_inspect_worker, daemon=True)
                wt.start()
                meta = flow_studio_bridge.inspect_composer_modes(
                    flow_job_mode="frames_to_video",
                    bridge=bridge,
                    timeout_sec=3.0,
                )
                wt.join(timeout=2.0)
                self.assertIsNotNone(meta)
                assert meta is not None
                self.assertEqual(meta.get("mode"), "frames_to_video")
            finally:
                bridge.stop()

    def test_three_speaker_180_coverage_and_single_char_floorplan_no_axis_flip(self) -> None:
        from making_movie.models import DialogueTurn

        # 1. Single-character floorplan with empty axis_180_right_char_id MUST NOT flip unmapped subject onto frame-right
        solo_fp = SceneFloorplan(axis_180_left_char_id="me_giong")
        solo_blk = prompt_director.resolve_spatial_blocking(
            "Bà Đỗ lặng lẽ nhóm bếp.",
            "Hearth interior",
            "village_home",
            subject_name="Bà Đỗ",
            characters_present=["me_giong"],
            floorplan=solo_fp,
        )
        self.assertIn("remains positioned on frame-left", solo_blk.actor_gaze_directive)
        self.assertNotIn("Right character on frame-right", solo_blk.actor_gaze_directive)

        # 2. 3+ speaking characters MUST each receive an OTS/MCU setup and lip-sync coverage
        bible = WorldBible(
            project_slug="tri_speaker",
            title="Ba Người Đối Thoại",
            characters={
                "narrator": CharacterProfile(char_id="narrator", name="Narrator", voice_role=VoiceRole.NARRATOR.value),
                "me_giong": CharacterProfile(char_id="me_giong", name="Bà Đỗ", voice_role=VoiceRole.FEMALE_LEAD.value),
                "giong": CharacterProfile(char_id="giong", name="Gióng", voice_role=VoiceRole.MALE_LEAD.value),
                "truong_lang": CharacterProfile(char_id="truong_lang", name="Trưởng Làng", voice_role=VoiceRole.ELDER.value),
            },
        )
        scene = SceneSpec(
            scene_id="sc_tri",
            scene_index=1,
            setting_key="village_home",
            characters_present=["narrator", "me_giong", "giong", "truong_lang"],
            sub_zones=[SceneSubZone(sub_zone_id="hearth_room", zone_type="INT")],
            dialogue_turns=[
                DialogueTurn(turn_index=0, speaker_id="me_giong", speaker_name="Bà Đỗ", speaker_role=VoiceRole.FEMALE_LEAD.value, text="Mời ông ngồi uống bát nước chè xanh."),
                DialogueTurn(turn_index=1, speaker_id="giong", speaker_name="Gióng", speaker_role=VoiceRole.MALE_LEAD.value, text="Cháu chào ông trưởng làng ạ."),
                DialogueTurn(turn_index=2, speaker_id="truong_lang", speaker_name="Trưởng Làng", speaker_role=VoiceRole.ELDER.value, text="Sứ giả nhà vua đang truyền lệnh tìm người tài cứu nước."),
            ],
            narration_text="Mời ông ngồi uống bát nước chè xanh. Cháu chào ông trưởng làng ạ. Sứ giả nhà vua đang truyền lệnh tìm người tài cứu nước.",
        )
        director = ShotDirector()
        fp, setups = director.plan_coverage_setups(scene, bible=bible)
        self.assertIsNotNone(fp)
        assert fp is not None
        self.assertIn("truong_lang", fp.eye_line_map)
        setup_ids = {cs.setup_id for cs in setups}
        self.assertIn("SETUP_MCU_TRUONG_LANG", setup_ids)
        est_setup = next(cs for cs in setups if cs.setup_id == "SETUP_A_ESTABLISHING")
        self.assertEqual(est_setup.visible_char_ids, ["me_giong", "giong", "truong_lang"])

        shots = director.split_scene_into_shots(scene, 10.5, bible=bible)
        elder_shots = [sh for sh in shots if sh.speaker_id == "truong_lang"]
        self.assertGreaterEqual(len(elder_shots), 1)
        for sh in elder_shots:
            self.assertEqual(sh.setup_id, "SETUP_MCU_TRUONG_LANG")
            self.assertIn("truong_lang", sh.characters_present)
            self.assertTrue(sh.spoken_in_flow_prompt)
            self.assertEqual(sh.blocking_mode, "closeup_lipsync")

    def test_render_and_repair_anatomy_qa_wiring_wan_no_undershoot_and_cdp_tmp_dir(self) -> None:
        import cli
        from making_movie import flow_cdp_driver, presets, story_engine

        # 1. compute_wan_frame_count never under-shoots target duration (prevents tpad tail freeze)
        self.assertEqual(offline_video_4gb.compute_wan_frame_count(3.0, 16), 49)
        for dur in (2.45, 3.01, 3.09, 3.55, 4.09, 4.85):
            fc = offline_video_4gb.compute_wan_frame_count(dur, 16)
            self.assertEqual((fc - 1) % 4, 0)
            self.assertGreaterEqual(fc / 16.0 + 1e-6, dur, f"Wan frame count {fc} under-shot {dur}s @ 16fps")

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            # 2. CdpFlowSlotDriver._write_compact_upload_file writes inside <data_root>/tmp, not C:\ Temp
            buf = io.BytesIO()
            _make_textured_pil(128, 128, hue_shift=15).save(buf, format="PNG")
            up_file = flow_cdp_driver.CdpFlowSlotDriver._write_compact_upload_file(
                buf.getvalue(),
                "image/png",
                "mm_test_",
                tmp_dir=tmp / "tmp",
            )
            try:
                self.assertTrue(up_file.is_file())
                self.assertEqual(up_file.parent.resolve(), (tmp / "tmp").resolve())
            finally:
                up_file.unlink(missing_ok=True)

            # 3. CLI repair-shot --offline-4gb flag & Pass 1 project-scoped custom_presets override
            parsed_rep = cli.build_parser().parse_args(
                [
                    "repair-shot",
                    "--slug",
                    "p",
                    "--episode",
                    "1",
                    "--shot-id",
                    "sc_01_shot_01",
                    "--offline-4gb",
                ]
            )
            self.assertTrue(parsed_rep.offline_4gb)

            cfg = ProjectConfig(
                project_slug="anat_proj",
                title="Anat Test",
                genre_id="historical_heroic",
                data_root=str(tmp),
                resolution_profile="720p24",
                require_generative_motion=True,
                burn_subtitles=False,
            )
            bible = WorldBible(project_slug="anat_proj", title="Anat Test", genre_id="historical_heroic")
            cfg, bible, mem = story_engine.init_project(cfg, title="Anat Test")
            proj_cdir = tmp / "anat_proj" / "custom_presets"
            presets.save_custom_preset(
                presets.GenrePreset(
                    preset_id="historical_heroic",
                    display_name="Project Custom Override",
                    visual_style_prompt="DISTINCT_PROJECT_PRESET_MARKER",
                ),
                proj_cdir,
            )
            p1 = story_engine.run_pass1_beat_sheet(
                cfg,
                bible,
                mem,
                "Khởi nguồn Văn Lang",
                episode_num=1,
                target_runtime_sec=12.0,
                force=True,
            )
            self.assertTrue(any("DISTINCT_PROJECT_PRESET_MARKER" in s.visual_prompt for s in p1.scenes))

            # 4. check_anatomy_3layer executes with shot_prompt=... in BOTH render_episode and repair_shot (0 network calls)
            bible_clean = WorldBible(project_slug="anat_proj", title="Anat Test", genre_id="historical_heroic")
            anchor_png = tmp / "hands_anchor.png"
            _make_textured_pil(640, 360, hue_shift=22).save(anchor_png, format="PNG")
            sample_clip = _make_non_rigid_test_mp4(tmp / "motion_clip.mp4", duration_sec=3.2, fps=24)
            sc = SceneSpec(
                scene_id="sc_01",
                scene_index=1,
                narration_text="Hai bàn tay bẻ củ khoai nóng bên bếp lửa.",
                camera_setups=[
                    CameraSetupSpec(
                        setup_id="SETUP_E_TRAY_HANDS_INSERT",
                        sub_zone_id="hearth",
                        focal_mm=85,
                        shot_scale="ECU",
                        framing_prompt_en="Tripod-locked 85mm close-up insert framing hands holding baked yam",
                        anchor_keyframe_path=str(anchor_png),
                    )
                ],
                shots=[
                    ShotSpec(
                        shot_id="sc_01_shot_01",
                        scene_id="sc_01",
                        shot_index=1,
                        duration_sec=2.5,
                        setup_id="SETUP_E_TRAY_HANDS_INSERT",
                        flow_job_mode=FlowJobMode.FRAMES_TO_VIDEO.value,
                        first_frame_path=str(anchor_png),
                        camera_prompt="Tripod-locked 85mm close-up insert framing hands holding baked yam",
                        action_delta_en="Hands gently break open a steaming sweet potato over the bamboo tray",
                        dialogue_text="Hai bàn tay bẻ củ khoai nóng bên bếp lửa.",
                    )
                ],
            )
            ep = EpisodePlan(episode_num=1, episode_code="ep_001", title="Ep 1", scenes=[sc])
            story_engine.save_storyboard(ep, tmp / "anat_proj" / "episodes" / "ep_001" / "storyboard.json")

            def _mock_resolve(shot, config, bible_arg, out_dir, **kwargs):
                dst = Path(out_dir) / f"{shot.shot_id}_raw.mp4"
                dst.write_bytes(sample_clip.read_bytes())
                return "tier2_flow_studio", dst

            anat_calls: list[str] = []

            def _spy_anat(frame_or_video, *, shot_prompt="", quota_mode="zero_quota", vlm_fn=None):
                anat_calls.append(shot_prompt)
                return {"ok": False, "defect_reason": "simulated_hand_defect"}

            # Verify V5.2 narration-only scene (camera_setups present, no dialogue_turns/acting_beats) never splits to 0 shots
            narration_only_shots = ShotDirector().split_scene_into_shots(
                SceneSpec(
                    scene_id="sc_narr_v52",
                    scene_index=1,
                    narration_text="Hai bàn tay bẻ củ khoai nóng bên bếp lửa.",
                    camera_setups=sc.camera_setups,
                ),
                3.6,
                bible=bible_clean,
            )
            self.assertGreaterEqual(len(narration_only_shots), 1)

            with (
                mock.patch("making_movie.video_motion_router.resolve_shot_video", side_effect=_mock_resolve),
                mock.patch("making_movie.visual_qa_gate.check_video_segment_quality", return_value={"ok": True}),
                mock.patch("making_movie.visual_qa_gate.check_non_rigid_video_motion", return_value={"ok": True}),
                mock.patch("making_movie.visual_qa_gate.check_anatomy_3layer", side_effect=_spy_anat),
            ):
                res_ep = render_pipeline.render_episode(cfg, bible_clean, ep, allow_network_tts=False, enforce_qa=True)
                self.assertTrue(res_ep.ok)
                self.assertEqual(len(anat_calls), 1)
                self.assertIn("five-fingered natural hands", anat_calls[0].lower())
                self.assertTrue(any("simulated_hand_defect" in w for w in res_ep.warnings))

                res_rep = render_pipeline.repair_shot(
                    cfg,
                    bible_clean,
                    1,
                    "sc_01_shot_01",
                    allow_network_tts=False,
                    enforce_qa=True,
                )
                self.assertTrue(res_rep.ok)
                self.assertEqual(len(anat_calls), 2)
                self.assertIn("five-fingered natural hands", anat_calls[1].lower())
                self.assertTrue(any("simulated_hand_defect" in w for w in res_rep.warnings))


if __name__ == "__main__":
    unittest.main()
