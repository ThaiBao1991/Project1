"""Unit & adversarial FFmpeg QA tests for MakingMovie Studio V3 Milestone M1."""

from __future__ import annotations

import math
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import secrets_store, visual_qa_gate, visual_vfx
from making_movie.models import (
    CharacterProfile,
    EpisodePlan,
    ProjectConfig,
    SceneSpec,
    SceneTier,
    ShotSpec,
    ShotType,
    VoiceRole,
    WorldBible,
)
from making_movie.presets import BUILTIN_PRESETS
from making_movie.shot_director import (
    IDEAL_MIN_SHOT_SEC,
    MAX_SHOT_SEC,
    MIN_SHOT_SEC,
    SHOT_TYPE_CYCLE,
    ShotDirector,
)
from making_movie.visual_qa_gate import (
    StaticSlideshowDetectedError,
    VisualQualityError,
    check_non_rigid_video_motion,
)


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _make_rich_scene_image(width: int = 640, height: int = 360) -> Image.Image:
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
    base = 0.5 * np.sin(xs * 8.0 + ys * 5.0) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
    subj = np.exp(-(((xs - 0.50) ** 2) / 0.12 + ((ys - 0.38) ** 2) / 0.14))
    folds = np.tanh(12.0 * np.sin(xs * 65.0 + ys * 45.0)) * (0.25 + 0.75 * subj)
    fine = (
        0.55 * np.sin(xs * 140.0 + ys * 110.0)
        + 0.45 * np.cos(xs * 180.0 - ys * 150.0)
    ) * (0.35 + 1.0 * subj)
    rng = np.random.default_rng(20261206)
    noise = rng.normal(0.0, 8.0, size=(height, width)).astype(np.float32) * (
        0.20 + 1.0 * subj
    )
    r = 95.0 + 55.0 * base + 75.0 * folds + 25.0 * fine + noise
    g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 65.0 * folds + 24.0 * fine + noise
    b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 70.0 * folds + 25.0 * fine + noise
    arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB")


def _write_mp4_from_rgb_frames(
    out_mp4: Path, frames: list[Image.Image], fps: int = 30
) -> Path:
    w, h = frames[0].size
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
        "-crf",
        "16",
        "-pix_fmt",
        "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        creationflags=_creationflags(),
    )
    assert proc.stdin is not None
    for frame in frames:
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close()
    _, err = proc.communicate(timeout=30)
    if proc.returncode != 0:
        raise RuntimeError(
            f"ffmpeg rawvideo encode failed: {err.decode('utf-8', errors='replace')}"
        )
    return out_mp4


def _make_talking_head_i2v_frames(base_img: Image.Image, n: int = 24) -> list[Image.Image]:
    """Subtle localized talking-head I2V clip: calm background, localized mouth/blink/head sway."""
    base_arr = np.asarray(base_img, dtype=np.float32)
    h, w = base_arr.shape[:2]
    cx0, cy0 = w // 2, int(h * 0.42)
    yy, xx = np.meshgrid(
        np.arange(h, dtype=np.float32), np.arange(w, dtype=np.float32), indexing="ij"
    )
    frames: list[Image.Image] = []
    for t in range(n):
        arr = base_arr.copy()
        phase = 2.0 * math.pi * t / 10.0
        mouth_open = 0.5 + 0.5 * math.sin(phase)
        blink = max(0.0, math.sin(2.0 * math.pi * t / 18.0)) ** 6
        sway_x = 3.0 * math.sin(2.0 * math.pi * t / max(1, n))
        sway_y = 1.5 * math.cos(2.0 * math.pi * t / max(1, n // 2))
        cx, cy = cx0 + sway_x, cy0 + sway_y
        face_dist = ((xx - cx) / 56.0) ** 2 + ((yy - cy) / 68.0) ** 2
        face_mask = face_dist <= 1.0
        skin_tex = 12.0 * np.sin((xx - sway_x) * 0.25) * np.cos((yy - sway_y) * 0.25)
        arr[face_mask, 0] = np.clip(
            210.0 + skin_tex[face_mask] - 25.0 * face_dist[face_mask], 0, 255
        )
        arr[face_mask, 1] = np.clip(
            170.0 + skin_tex[face_mask] - 22.0 * face_dist[face_mask], 0, 255
        )
        arr[face_mask, 2] = np.clip(
            145.0 + skin_tex[face_mask] - 20.0 * face_dist[face_mask], 0, 255
        )
        pil = Image.fromarray(arr.astype(np.uint8), mode="RGB")
        draw = ImageDraw.Draw(pil)
        icx, icy = int(round(cx)), int(round(cy))
        eye_h = max(1, int(round(6 * (1.0 - 0.85 * blink))))
        for ex in (icx - 22, icx + 22):
            draw.ellipse(
                (ex - 10, icy - 16 - eye_h, ex + 10, icy - 16 + eye_h),
                fill=(245, 245, 250),
                outline=(45, 35, 35),
                width=2,
            )
            if eye_h > 2:
                draw.ellipse(
                    (
                        ex - 4,
                        icy - 16 - min(4, eye_h),
                        ex + 4,
                        icy - 16 + min(4, eye_h),
                    ),
                    fill=(35, 25, 30),
                )
        brow_dy = int(round(3.5 * math.sin(phase * 0.5)))
        draw.line(
            [(icx - 32, icy - 28 + brow_dy), (icx - 10, icy - 31 + brow_dy)],
            fill=(40, 30, 30),
            width=3,
        )
        draw.line(
            [(icx + 10, icy - 31 + brow_dy), (icx + 32, icy - 28 + brow_dy)],
            fill=(40, 30, 30),
            width=3,
        )
        mh = int(round(2 + 11 * mouth_open))
        mw = int(round(17 - 4 * mouth_open))
        my = icy + 26 + int(round(3 * mouth_open))
        draw.ellipse(
            (icx - mw, my - mh, icx + mw, my + mh),
            fill=(55, 18, 22),
            outline=(175, 80, 85),
            width=2,
        )
        if mh >= 5:
            draw.rectangle(
                (icx - mw + 4, my - mh + 2, icx + mw - 4, my - mh + 5),
                fill=(235, 230, 225),
            )
        frames.append(pil.filter(ImageFilter.GaussianBlur(radius=1.0)))
    return frames


def _make_action_i2v_frames(base_img: Image.Image, n: int = 24) -> list[Image.Image]:
    """Full-scene non-rigid action I2V clip: independent fluid warp + swinging blade."""
    base_arr = np.asarray(base_img, dtype=np.float32)
    h, w = base_arr.shape[:2]
    yy, xx = np.meshgrid(
        np.arange(h, dtype=np.float32), np.arange(w, dtype=np.float32), indexing="ij"
    )
    frames: list[Image.Image] = []
    for t in range(n):
        prog = t / max(1, n - 1)
        dx = 12.0 * np.sin(yy * 0.03 + prog * 6.0) + 6.0 * np.cos(xx * 0.02 - prog * 4.0)
        dy = 10.0 * np.cos(xx * 0.025 + prog * 5.0) - 5.0 * np.sin(yy * 0.03 + prog * 7.0)
        sx = np.clip(np.rint(xx + dx).astype(np.intp), 0, w - 1)
        sy = np.clip(np.rint(yy + dy).astype(np.intp), 0, h - 1)
        pil = Image.fromarray(base_arr[sy, sx].astype(np.uint8), mode="RGB")
        draw = ImageDraw.Draw(pil)
        ang = -0.9 + 1.8 * math.sin(prog * math.pi)
        pivot = (int(w * 0.48), int(h * 0.55))
        tip = (
            int(pivot[0] + 140 * math.cos(ang)),
            int(pivot[1] + 140 * math.sin(ang)),
        )
        draw.line([pivot, tip], fill=(220, 245, 255), width=7)
        frames.append(pil)
    return frames


class TestV3ModelsAndSecrets(unittest.TestCase):
    def test_v3_shot_models_roundtrip_and_v1_v2_backward_compat(self) -> None:
        self.assertEqual(ShotType.DIALOGUE_SPEAKING, "dialogue_speaking")
        self.assertEqual(ShotType.CHARACTER_ACTION, "character_action")
        self.assertEqual(ShotType.ENVIRONMENT_DYNAMIC, "environment_dynamic")
        self.assertEqual(ShotType.FIRST_LAST_CHAIN, "first_last_chain")

        shot = ShotSpec(
            shot_id="scene_001_shot_02",
            scene_id="scene_001",
            shot_index=2,
            shot_type=ShotType.FIRST_LAST_CHAIN.value,
            duration_sec=4.25,
            audio_slice_start=4.1,
            audio_slice_end=8.35,
            actor_motion_prompt="Lâm Hạo xoay cổ tay vung kiếm khí",
            environment_motion_prompt="Lá trúc lay động, sương bay ngang",
            camera_prompt="35mm tracking dolly",
            chain_from_prev_last_frame=True,
            dialogue_text="Kiếm ý chấn động thanh vân!",
            speaker_role=VoiceRole.MALE_LEAD.value,
            speaker_name="Lâm Hạo",
            setting_key="spirit_tree",
            characters_present=["lam_hao"],
            visual_source_tier="google_flow_bridge",
            visual_asset_path="shots/scene_001_shot_02.mp4",
            first_frame_path="shots/scene_001_shot_01_last.png",
        )
        self.assertEqual(ShotSpec.from_dict(shot.to_dict()), shot)

        scene = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            narration_text="Kiếm ý chấn động thanh vân!",
            shots=[shot],
        )
        self.assertEqual(SceneSpec.from_dict(scene.to_dict()), scene)

        # V1/V2 JSON without shots or require_generative_motion preserves defaults
        legacy_scene = SceneSpec.from_dict({"scene_id": "scene_001", "narration_text": "Xin chào"})
        self.assertEqual(legacy_scene.shots, [])
        legacy_cfg = ProjectConfig.from_dict({"project_slug": "v2_proj"})
        self.assertFalse(legacy_cfg.require_generative_motion)

        v3_cfg = ProjectConfig(project_slug="v3_proj", require_generative_motion=True)
        self.assertTrue(ProjectConfig.from_dict(v3_cfg.to_dict()).require_generative_motion)
        self.assertEqual(ProjectConfig.from_dict(v3_cfg.to_dict()), v3_cfg)

    def test_secrets_store_multi_hf_tokens_flow_bridge_token_and_masking(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)

            # Single hf_token syncs into hf_tokens
            c1 = secrets_store.SecretsConfig(hf_token="hf_single_11111")
            self.assertEqual(c1.hf_tokens, ["hf_single_11111"])
            self.assertEqual(c1.hf_token, "hf_single_11111")

            # Comma/semicolon/newline hf_tokens syncs hf_token == hf_tokens[0]
            c2 = secrets_store.SecretsConfig(
                hf_tokens=["hf_tok_A_1111, hf_tok_B_2222; hf_tok_A_1111\nhf_tok_C_3333"],
                flow_bridge_token="abcd1234ef567890abcd1234ef567890",
            )
            self.assertEqual(
                c2.hf_tokens,
                ["hf_tok_A_1111", "hf_tok_B_2222", "hf_tok_C_3333"],
            )
            self.assertEqual(c2.hf_token, "hf_tok_A_1111")

            secrets_store.save_secrets(c2, data_root)
            loaded = secrets_store.load_secrets(data_root)
            self.assertEqual(loaded, c2)

            masked = loaded.masked_dict()
            self.assertEqual(
                masked["hf_tokens"],
                ["hf_t...****", "hf_t...****", "hf_t...****"],
            )
            self.assertEqual(masked["hf_token"], "hf_t...****")
            self.assertEqual(masked["flow_bridge_token"], "abcd...****")
            rep = repr(loaded)
            for raw in (
                "hf_tok_A_1111",
                "hf_tok_B_2222",
                "hf_tok_C_3333",
                "abcd1234ef567890abcd1234ef567890",
            ):
                self.assertNotIn(raw, rep)

            # ensure_flow_bridge_token persists once and stays identical across reloads
            fresh_root = data_root / "fresh"
            tok1 = secrets_store.ensure_flow_bridge_token(fresh_root)
            self.assertEqual(len(tok1), 32)
            int(tok1, 16)
            tok2 = secrets_store.ensure_flow_bridge_token(fresh_root)
            self.assertEqual(tok1, tok2)

            # resolve_runtime_secrets reads HF_TOKENS + HF_TOKEN without writing disk
            env_root = data_root / "env_only"
            with mock.patch.dict(
                os.environ,
                {
                    "HF_TOKENS": "hf_env_list_1, hf_env_list_2",
                    "HF_TOKEN": "hf_env_single_0",
                },
                clear=False,
            ):
                res = secrets_store.resolve_runtime_secrets(env_root)
            self.assertEqual(
                res.hf_tokens,
                ["hf_env_single_0", "hf_env_list_1", "hf_env_list_2"],
            )
            self.assertEqual(res.hf_token, "hf_env_single_0")
            self.assertFalse(secrets_store.secrets_file_path(env_root).exists())


class TestV3ShotDirector(unittest.TestCase):
    def setUp(self) -> None:
        self.director = ShotDirector()
        self.bible = WorldBible(
            project_slug="test_v3",
            title="Test V3",
            locations={"spirit_tree": "Linh Thụ cổ thụ phát sáng trong sương"},
            characters={
                "lam_hao": CharacterProfile(
                    char_id="lam_hao",
                    name="Lâm Hạo",
                    voice_role=VoiceRole.MALE_LEAD.value,
                    visual_dna_en={
                        "age_gender": "19yo male cultivator",
                        "face": "resolute jawline",
                        "weapon_artifact": "cyan spirit sword",
                    },
                )
            },
        )
        self.preset = BUILTIN_PRESETS["xianxia_3d_cg"]

    def test_short_scenes_keep_exact_1x_single_shot_and_shot1_never_chains(self) -> None:
        for dur in (1.75, 2.95, 5.5):
            sc = SceneSpec(
                scene_id="scene_short",
                scene_index=1,
                speaker_role=VoiceRole.MALE_LEAD.value,
                speaker_name="Lâm Hạo",
                narration_text="Kiếm khí xuất thủ!",
                characters_present=["lam_hao"],
            )
            shots = self.director.split_scene_into_shots(
                sc, dur, bible=self.bible, preset=self.preset, prefer_chain=True
            )
            self.assertEqual(len(shots), 1)
            s = shots[0]
            self.assertEqual(s.shot_index, 1)
            self.assertAlmostEqual(s.duration_sec, dur, places=3)
            self.assertEqual(s.audio_slice_start, 0.0)
            self.assertAlmostEqual(s.audio_slice_end, dur, places=3)
            self.assertFalse(s.chain_from_prev_last_frame)
            self.assertTrue(s.actor_motion_prompt.strip())
            self.assertTrue(s.environment_motion_prompt.strip())
            self.assertTrue(s.camera_prompt.strip())

    def test_long_scenes_split_into_valid_windows_with_cycle_and_no_midword_split(self) -> None:
        # 1) Multi-clause scene (~14.2s -> 3 shots in [3.5, 5.5])
        sc_multi = SceneSpec(
            scene_id="scene_multi",
            scene_index=1,
            speaker_role=VoiceRole.MALE_LEAD.value,
            speaker_name="Lâm Hạo",
            narration_text=(
                "Lâm Hạo siết chặt chuôi kiếm giữa màn sương lạnh lẽo. "
                "Luồng linh khí thanh lam bùng nổ quanh thân thể chàng. "
                "Đỉnh Thanh Vân Sơn chấn động trước một kiếm phá không!"
            ),
            characters_present=["lam_hao"],
            vfx_effects=["embers", "sword_aura"],
        )
        shots = self.director.split_scene_into_shots(
            sc_multi, 14.2, bible=self.bible, preset=self.preset, prefer_chain=True
        )
        self.assertGreaterEqual(len(shots), 3)
        self.assertEqual(shots[0].audio_slice_start, 0.0)
        self.assertAlmostEqual(shots[-1].audio_slice_end, 14.2, places=3)
        self.assertAlmostEqual(sum(s.duration_sec for s in shots), 14.2, delta=0.002)
        self.assertFalse(shots[0].chain_from_prev_last_frame)
        for idx, s in enumerate(shots):
            self.assertEqual(s.shot_index, idx + 1)
            self.assertEqual(s.shot_type, SHOT_TYPE_CYCLE[idx % len(SHOT_TYPE_CYCLE)])
            self.assertGreaterEqual(s.duration_sec, IDEAL_MIN_SHOT_SEC - 0.001)
            self.assertLessEqual(s.duration_sec, MAX_SHOT_SEC + 0.001)
            if idx > 0:
                self.assertAlmostEqual(s.audio_slice_start, shots[idx - 1].audio_slice_end, places=3)

        # 2) Long single clause (NO punctuation) across 18.0s (4 shots) -> zero mid-word split
        long_single = (
            "Lâm Hạo bước qua vách đá dựng đứng trong đêm mưa bão "
            "cùng thanh cổ kiếm phát sáng rực rỡ giữa trời đất"
        )
        sc_single_clause = SceneSpec(
            scene_id="scene_nowrap",
            scene_index=2,
            narration_text=long_single,
            characters_present=["lam_hao"],
        )
        shots_nw = self.director.split_scene_into_shots(
            sc_single_clause, 18.0, bible=self.bible, preset=self.preset, prefer_chain=True
        )
        self.assertEqual(len(shots_nw), 4)
        # Reconstructed word sequence must match original word-for-word with zero duplicates or cut words
        rejoined_words = " ".join(s.dialogue_text for s in shots_nw).split()
        self.assertEqual(rejoined_words, long_single.split())
        # Shot 4 (index 4) is FIRST_LAST_CHAIN -> chains from prev
        self.assertEqual(shots_nw[3].shot_type, ShotType.FIRST_LAST_CHAIN.value)
        self.assertTrue(shots_nw[3].chain_from_prev_last_frame)

        # 3) 5.5 < dur < 7.0 regime (6.4s -> 2 shots in [3.0, 5.5])
        shots_mid = self.director.split_scene_into_shots(
            sc_single_clause, 6.4, bible=self.bible, preset=self.preset
        )
        self.assertEqual(len(shots_mid), 2)
        for s in shots_mid:
            self.assertGreaterEqual(s.duration_sec, MIN_SHOT_SEC - 0.001)
            self.assertLessEqual(s.duration_sec, MAX_SHOT_SEC + 0.001)

    def test_direct_episode_and_build_shot_video_prompt(self) -> None:
        ep = EpisodePlan(
            episode_num=1,
            title="Tập 1",
            scenes=[
                SceneSpec(
                    scene_id="scene_001",
                    scene_index=1,
                    narration_text="Câu một. Câu hai. Câu ba.",
                    characters_present=["lam_hao"],
                ),
                SceneSpec(
                    scene_id="scene_002",
                    scene_index=2,
                    narration_text="Ngắn.",
                    characters_present=["lam_hao"],
                ),
            ],
        )
        all_shots = self.director.direct_episode(
            ep,
            {"scene_001": 10.5, "scene_002": 2.4},
            bible=self.bible,
            preset=self.preset,
        )
        self.assertEqual(len(all_shots), len(ep.scenes[0].shots) + len(ep.scenes[1].shots))
        self.assertEqual(len(ep.scenes[1].shots), 1)
        prompt = self.director.build_shot_video_prompt(
            ep.scenes[0].shots[0], ep.scenes[0], bible=self.bible, preset=self.preset
        )
        self.assertIn("19yo male cultivator", prompt)
        self.assertIn("cyan spirit sword", prompt)
        self.assertIn("Actor Motion:", prompt)
        self.assertIn("Environment Motion:", prompt)
        self.assertIn("Camera:", prompt)

    def test_v31_deduplicated_flow_prompt_and_integer_seconds(self) -> None:
        sc = SceneSpec(
            scene_id="scene_v31",
            scene_index=1,
            narration_text="Trưởng Lão Huyền Cơ đứng trước từ đường Thanh Vân Môn dưới ánh huyết nguyệt.",
            visual_prompt=f"{self.preset.visual_style_prompt}. Setting context: Trường Lão đứng lặng.",
            image_prompt_en="ancient stone Daoist sect ancestral hall under a glowing crimson moon",
            characters_present=["lam_hao"],
        )
        shots = self.director.split_scene_into_shots(
            sc, 4.95, bible=self.bible, preset=self.preset
        )
        self.assertEqual(len(shots), 1)
        prompt = self.director.build_shot_video_prompt(
            shots[0],
            sc,
            bible=self.bible,
            preset=self.preset,
            aspect_ratio="16:9",
            model_mode="omni_flash",
        )
        self.assertIn("Create 1 landscape 16:9 video (5s, fast mode)", prompt)
        self.assertNotIn("4.95s", prompt)
        self.assertNotIn("Setting context:", prompt)
        self.assertNotIn("Scene context:", prompt)
        self.assertLessEqual(prompt.count(self.preset.visual_style_prompt[:40]), 1)
        self.assertIn("silent expressive acting without spoken English dialogue", prompt)

        from making_movie.models import ProjectConfig

        cfg = ProjectConfig(project_slug="v31_cfg")
        self.assertEqual(cfg.flow_model_mode, "omni_flash")
        cfg2 = ProjectConfig.from_dict({**cfg.to_dict(), "flow_model_mode": "veo_quality"})
        self.assertEqual(cfg2.flow_model_mode, "veo_quality")

    def test_unspaced_cjk_dialogue_splits_proportionally_without_empty_gaps(self) -> None:
        raw_single = "林浩握紧长剑站在青云山顶的寒风之中剑气纵横"
        sc_single = SceneSpec(
            scene_id="scene_cjk_single",
            scene_index=1,
            narration_text=raw_single,
            characters_present=["lam_hao"],
        )
        shots_single = self.director.split_scene_into_shots(
            sc_single, 18.0, bible=self.bible, preset=self.preset
        )
        self.assertEqual(len(shots_single), 4)
        self.assertTrue(all(s.dialogue_text for s in shots_single))
        self.assertEqual("".join(s.dialogue_text for s in shots_single), raw_single)

        raw_multi = "林浩握紧长剑。站在青云山顶看云海翻涌。剑气破空而出！"
        sc_multi = SceneSpec(
            scene_id="scene_cjk_multi",
            scene_index=2,
            narration_text=raw_multi,
            characters_present=["lam_hao"],
        )
        shots_multi = self.director.split_scene_into_shots(
            sc_multi, 14.2, bible=self.bible, preset=self.preset
        )
        self.assertGreaterEqual(len(shots_multi), 3)
        self.assertTrue(all(s.dialogue_text for s in shots_multi))
        self.assertEqual("".join(s.dialogue_text for s in shots_multi), raw_multi)

        raw_skewed = "初入青云山。林浩独自一人握紧手中那柄散发着微弱灵光的古老长剑站在悬崖边缘凝望漫天风雪。"
        sc_skewed = SceneSpec(
            scene_id="scene_cjk_skewed",
            scene_index=3,
            narration_text=raw_skewed,
            characters_present=["lam_hao"],
        )
        shots_skewed = self.director.split_scene_into_shots(
            sc_skewed, 18.0, bible=self.bible, preset=self.preset
        )
        self.assertEqual(len(shots_skewed), 4)
        self.assertTrue(all(s.dialogue_text for s in shots_skewed))
        self.assertEqual("".join(s.dialogue_text for s in shots_skewed), raw_skewed)


class TestV3NonRigidQaGate(unittest.TestCase):
    def test_qa_gate_import_isolation_and_error_hierarchy(self) -> None:
        self.assertTrue(issubclass(StaticSlideshowDetectedError, VisualQualityError))
        repo_root = Path(__file__).resolve().parent.parent
        probe = (
            "import sys, making_movie.visual_qa_gate\n"
            "forbidden = ('cv2', 'scipy', 'pytest', 'gradio_client', 'making_movie.render_pipeline')\n"
            "bad = [m for m in forbidden if m in sys.modules]\n"
            "assert not bad, f'Forbidden modules loaded: {bad}'\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)

    def test_adversarial_non_rigid_motion_gate_suite(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            rich = _make_rich_scene_image(480, 270)
            rich_png = tmp / "rich.png"
            rich.save(rich_png)

            # (a) Static clip -> StaticSlideshowDetectedError
            static_mp4 = _write_mp4_from_rgb_frames(tmp / "static.mp4", [rich] * 18, fps=24)
            with self.assertRaises(StaticSlideshowDetectedError):
                check_non_rigid_video_motion(static_mp4, context="static")

            # (b1) Slow zoompan -> StaticSlideshowDetectedError
            slow_zp = tmp / "slow_zp.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-nostdin",
                    "-hide_banner",
                    "-loglevel",
                    "error",
                    "-i",
                    str(rich_png),
                    "-vf",
                    "zoompan=z='min(zoom+0.002,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=18:s=480x270:fps=24",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    str(slow_zp),
                ],
                check=True,
                creationflags=_creationflags(),
            )
            with self.assertRaises(StaticSlideshowDetectedError):
                check_non_rigid_video_motion(slow_zp, context="slow_zoompan")

            # (b2) Fast zoompan -> StaticSlideshowDetectedError
            fast_zp = tmp / "fast_zp.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-nostdin",
                    "-hide_banner",
                    "-loglevel",
                    "error",
                    "-i",
                    str(rich_png),
                    "-vf",
                    "zoompan=z='min(zoom+0.010,1.5)':x='iw/2-(iw/zoom/2)+on*2':y='ih/2-(ih/zoom/2)':d=18:s=480x270:fps=24",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    str(fast_zp),
                ],
                check=True,
                creationflags=_creationflags(),
            )
            with self.assertRaises(StaticSlideshowDetectedError):
                check_non_rigid_video_motion(fast_zp, context="fast_zoompan")

            # (c) Real visual_vfx.render_depth_3d_motion_clip with embers + sword_aura + lightning -> MUST FAIL
            sc_vfx = SceneSpec(
                scene_id="sc_depth_vfx",
                scene_index=1,
                scene_tier=SceneTier.TIER_S.value,
                camera_motion="slow_push_in",
                vfx_effects=["embers", "sword_aura", "lightning"],
            )
            depth_mp4, _ = visual_vfx.render_depth_3d_motion_clip(
                rich_png,
                None,
                sc_vfx,
                tmp / "depth3d_vfx.mp4",
                duration_sec=0.75,
                width=480,
                height=270,
                fps=24,
                preset=BUILTIN_PRESETS["xianxia_3d_cg"],
                prefer_nvenc=False,
                enforce_qa=False,
            )
            with self.assertRaises(StaticSlideshowDetectedError):
                check_non_rigid_video_motion(depth_mp4, context="depth3d_vfx")

            # (d) Subtle localized talking-head I2V -> PASSES
            talk_mp4 = _write_mp4_from_rgb_frames(
                tmp / "talking_i2v.mp4", _make_talking_head_i2v_frames(rich, 18), fps=24
            )
            m_talk = check_non_rigid_video_motion(talk_mp4, context="talking_i2v")
            self.assertEqual(m_talk["motion_regime"], "localized_non_rigid")

            # (e) Full-scene non-rigid action I2V -> PASSES
            act_mp4 = _write_mp4_from_rgb_frames(
                tmp / "action_i2v.mp4", _make_action_i2v_frames(rich, 18), fps=24
            )
            m_act = check_non_rigid_video_motion(act_mp4, context="action_i2v")
            self.assertEqual(m_act["motion_regime"], "full_scene_non_rigid")


if __name__ == "__main__":
    unittest.main()
