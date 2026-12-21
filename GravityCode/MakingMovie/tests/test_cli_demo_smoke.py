"""End-to-end smoke tests for cli.py (all 12 subcommands, V4 flow-accounts/backup, and 0-Quota demo-pilot)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

import cli
from making_movie import audio_engine, render_pipeline, story_engine
from making_movie.ai_media_clients import ZeroKeyMediaClient, estimate_local_depth_map
from making_movie.models import read_json


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


_RICH_IMG_CACHE: dict[tuple[int, int], np.ndarray] = {}


def _make_rich_3d_png(out_png: Path, width: int = 1280, height: int = 720, *, shift_x: float = 0.0) -> Path:
    key = (int(width), int(height))
    base_arr = _RICH_IMG_CACHE.get(key)
    if base_arr is None:
        xs = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
        ys = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
        base = 0.5 * np.sin(xs * 8.0 + ys * 5.0) + 0.35 * np.cos(xs * 19.0 - ys * 13.0)
        subject = np.exp(-(((xs - 0.50) ** 2) / 0.12 + ((ys - 0.38) ** 2) / 0.14))
        folds = np.tanh(20.0 * np.sin(xs * 130.0 + ys * 95.0)) * subject
        fine = (0.55 * np.sin(xs * 520.0 + ys * 390.0) + 0.45 * np.cos(xs * 770.0 - ys * 610.0)) * (
            0.25 + 1.15 * subject
        )
        rng = np.random.default_rng(777)
        noise = rng.normal(0.0, 16.0, size=(height, width)).astype(np.float32) * (0.20 + 1.45 * subject)
        r = 95.0 + 55.0 * base + 85.0 * folds + 30.0 * fine + noise
        g = 82.0 + 50.0 * np.cos(xs * 11.0 + ys * 9.0) + 75.0 * folds + 28.0 * fine + noise
        b = 112.0 + 55.0 * np.sin(xs * 7.0 - ys * 15.0) + 80.0 * folds + 30.0 * fine + noise
        base_arr = np.clip(np.rint(np.stack([r, g, b], axis=-1)), 0, 255).astype(np.uint8)
        _RICH_IMG_CACHE[key] = base_arr
    shift_px = int(round(float(shift_x) * width))
    arr = np.roll(base_arr, shift_px, axis=1) if shift_px else base_arr
    out_png.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr, mode="RGB").save(out_png, format="PNG", compress_level=1)
    return out_png


class TestCliDemoSmoke(unittest.TestCase):
    def test_no_forbidden_imports(self) -> None:
        for forbidden in ("cv2", "scipy", "pytest"):
            self.assertNotIn(forbidden, sys.modules)

    def test_parser_exposes_all_7_subcommands(self) -> None:
        parser = cli.build_parser()
        subparsers_action = next(
            a for a in parser._actions if isinstance(a, cli.argparse._SubParsersAction)
        )
        expected = {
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
        }
        self.assertEqual(set(subparsers_action.choices.keys()), expected)

    def test_v4_init_project_and_flow_accounts_cli(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            slug = "urban_v4_cli"
            rc = cli.main(
                [
                    "init-project",
                    "--slug",
                    slug,
                    "--title",
                    "Pho Dem Sai Gon",
                    "--genre",
                    "urban_modern",
                    "--data-root",
                    str(data_root),
                    "--region",
                    "nam",
                    "--dialogue-mode",
                    "always_silent",
                    "--flow-policy",
                    "free_pool",
                    "--allow-watermarked-free",
                ]
            )
            self.assertEqual(rc, 0)
            cfg_data = read_json(data_root / slug / "project.json")
            self.assertEqual(cfg_data["genre_id"], "urban_modern")
            self.assertEqual(cfg_data["default_voice_region"], "nam")
            self.assertEqual(cfg_data["dialogue_prompt_mode"], "always_silent")
            self.assertEqual(cfg_data["flow_pool_policy"], "free_pool")
            self.assertTrue(cfg_data["allow_watermarked_free"])

            rc = cli.main(
                [
                    "plan-episode",
                    "--slug",
                    slug,
                    "--data-root",
                    str(data_root),
                    "--idea",
                    "Nhan vat chinh dung duoi anh den pho dem",
                    "--episodes",
                    "1",
                    "--scenes",
                    "2",
                ]
            )
            self.assertEqual(rc, 0)

            self.assertEqual(
                cli.main(
                    [
                        "flow-accounts",
                        "--add",
                        "--slot",
                        "slot_1",
                        "--u",
                        "0",
                        "--tier",
                        "ultra",
                        "--credits",
                        "25023",
                        "--reset-period",
                        "monthly",
                        "--label",
                        "Main Ultra",
                        "--data-root",
                        str(data_root),
                    ]
                ),
                0,
            )
            self.assertEqual(
                cli.main(
                    [
                        "flow-accounts",
                        "--update-credits",
                        "--account",
                        "slot_1:u0",
                        "--credits",
                        "120",
                        "--data-root",
                        str(data_root),
                    ]
                ),
                0,
            )
            self.assertEqual(
                cli.main(
                    [
                        "flow-accounts",
                        "--plan-batches",
                        "--slug",
                        slug,
                        "--episode",
                        "1",
                        "--policy",
                        "ultra_priority",
                        "--data-root",
                        str(data_root),
                    ]
                ),
                0,
            )

            # Without --policy/--model, --plan-batches must honor cfg.flow_pool_policy == "free_pool"
            import io
            from contextlib import redirect_stdout

            plan_buf = io.StringIO()
            with redirect_stdout(plan_buf):
                rc_default_pol = cli.main(
                    [
                        "flow-accounts",
                        "--plan-batches",
                        "--slug",
                        slug,
                        "--episode",
                        "1",
                        "--data-root",
                        str(data_root),
                        "--json",
                    ]
                )
            self.assertEqual(rc_default_pol, 0)
            plan_payload = json.loads(plan_buf.getvalue())
            self.assertEqual(plan_payload["policy"], "free_pool")

            self.assertEqual(
                cli.main(["flow-accounts", "--list", "--data-root", str(data_root)]),
                0,
            )

    def test_backup_cli_bare_prints_help_without_creating_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            fake_repo = Path(td)
            rc = cli.main(["backup", "--repo-root", str(fake_repo)])
            self.assertEqual(rc, 0)
            self.assertFalse((fake_repo / "backups").exists())

    def test_v4_all_genres_and_render_episode_flags(self) -> None:
        import io
        from contextlib import redirect_stdout
        from making_movie import presets
        from making_movie.models import RenderJobResult

        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            all_presets = presets.list_presets()
            self.assertGreaterEqual(len(all_presets), 10)
            for idx, preset in enumerate(all_presets, start=1):
                slug = f"v4_genre_{idx:02d}"
                rc = cli.main(
                    [
                        "init-project",
                        "--slug",
                        slug,
                        "--title",
                        f"Genre {preset.preset_id}",
                        "--genre",
                        preset.preset_id,
                        "--data-root",
                        str(data_root),
                        "--flow-pool-policy",
                        "balanced",
                        "--voice-region",
                        "trung",
                        "--dialogue-mode",
                        "closeup_only",
                        "--no-preserve-raw-flow-audio",
                    ]
                )
                self.assertEqual(rc, 0)
                cfg_data = read_json(data_root / slug / "project.json")
                self.assertEqual(cfg_data["genre_id"], preset.preset_id)
                self.assertEqual(cfg_data["flow_pool_policy"], "balanced")
                self.assertEqual(cfg_data["default_voice_region"], "trung")
                self.assertFalse(cfg_data["preserve_raw_flow_audio"])

            rc_bad = cli.main(
                [
                    "init-project",
                    "--slug",
                    "bad_genre_proj",
                    "--title",
                    "Bad",
                    "--genre",
                    "does_not_exist_genre",
                    "--data-root",
                    str(data_root),
                ]
            )
            self.assertEqual(rc_bad, 2)

            rc = cli.main(
                [
                    "plan-episode",
                    "--slug",
                    "v4_genre_01",
                    "--data-root",
                    str(data_root),
                    "--idea",
                    "Nhan vat nhin len trang do",
                    "--episodes",
                    "1",
                    "--scenes",
                    "2",
                ]
            )
            self.assertEqual(rc, 0)

            dummy_mp4 = data_root / "v4_genre_01" / "episodes" / "ep_001" / "Episode_001.mp4"
            dummy_mp4.parent.mkdir(parents=True, exist_ok=True)
            dummy_mp4.write_bytes(b"\x00\x00\x00\x18ftypmp42")
            captured = {}

            def _fake_render(cfg, bible, plan, **kw):
                captured["policy"] = cfg.flow_pool_policy
                captured["allow_wm"] = cfg.allow_watermarked_free
                captured["dlg"] = cfg.dialogue_prompt_mode
                captured["region"] = cfg.default_voice_region
                captured["preserve_raw"] = cfg.preserve_raw_flow_audio
                return RenderJobResult(
                    ok=True,
                    episode_num=1,
                    output_mp4=str(dummy_mp4),
                    srt_path="ep.srt",
                    ass_path="ep.ass",
                    duration_sec=4.0,
                    size_bytes=16,
                    encoder_used="libx264",
                    scene_sources={"tier2_flow_studio": 1},
                    warnings=["VISIBLE_WATERMARK_WARNING_SMOKE"],
                    raw_flow_audio_path="ep_001_raw_flow_audio.m4a",
                    audio_artifacts={
                        "raw_flow_audio": "ep_001_raw_flow_audio.m4a",
                        "voice_only": "ep_001_voice_only.m4a",
                        "mix": "ep_001_mix.m4a",
                    },
                )

            buf = io.StringIO()
            with (
                mock.patch.object(render_pipeline, "render_episode", side_effect=_fake_render),
                mock.patch.object(cli, "_probe_media_json", return_value={}),
                redirect_stdout(buf),
            ):
                rc = cli.main(
                    [
                        "render-episode",
                        "--slug",
                        "v4_genre_01",
                        "--episode",
                        "1",
                        "--data-root",
                        str(data_root),
                        "--flow-pool-policy",
                        "free_pool",
                        "--allow-watermarked-free",
                        "--dialogue-mode",
                        "all_visible_speakers",
                        "--voice-region",
                        "nam",
                        "--no-preserve-raw-flow-audio",
                        "--legacy-depth3d",
                    ]
                )
            self.assertEqual(rc, 0)
            self.assertEqual(captured["policy"], "free_pool")
            self.assertTrue(captured["allow_wm"])
            self.assertEqual(captured["dlg"], "all_visible_speakers")
            self.assertEqual(captured["region"], "nam")
            self.assertFalse(captured["preserve_raw"])
            out_txt = buf.getvalue()
            self.assertIn("VISIBLE_WATERMARK_WARNING_SMOKE", out_txt)
            self.assertIn("ep_001_raw_flow_audio.m4a", out_txt)
            self.assertIn("ep_001_voice_only.m4a", out_txt)

    def test_init_plan_modes_and_export_flow_pack(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            slug = "cli_smoke_proj"

            rc = cli.main(
                [
                    "init-project",
                    "--slug",
                    slug,
                    "--title",
                    "Kiểm Thử Thanh Vân",
                    "--genre",
                    "xianxia_3d_cg",
                    "--data-root",
                    str(data_root),
                    "--quota-mode",
                    "zero_quota",
                    "--resolution",
                    "720p30",
                ]
            )
            self.assertEqual(rc, 0)
            pdir = data_root / slug
            self.assertTrue((pdir / "project.json").is_file())
            self.assertTrue((pdir / "world_bible.json").is_file())

            # Mode 1: --idea
            rc = cli.main(
                [
                    "plan-episode",
                    "--slug",
                    slug,
                    "--data-root",
                    str(data_root),
                    "--idea",
                    "Lâm Hạo tầm đạo trên đỉnh Thanh Vân",
                    "--episodes",
                    "1",
                    "--scenes",
                    "4",
                ]
            )
            self.assertEqual(rc, 0)
            self.assertTrue((pdir / "episodes" / "ep_001" / "storyboard.json").is_file())

            # Mode 2: --novel
            novel_path = data_root / "sample_novel.md"
            novel_path.write_text(
                "Chương 1: Khởi Nguyên\nLâm Hạo bước vào sương mù cổ thụ.\n\n"
                "Chương 2: Quyết Chiến\nTô Linh Nhi dựng kết giới bảo hộ đại điện.\n",
                encoding="utf-8",
            )
            rc = cli.main(
                [
                    "plan-episode",
                    "--slug",
                    slug,
                    "--data-root",
                    str(data_root),
                    "--novel",
                    str(novel_path),
                    "--episodes",
                    "2",
                    "--scenes",
                    "4",
                ]
            )
            self.assertEqual(rc, 0)
            self.assertTrue((pdir / "episodes" / "ep_002" / "storyboard.json").is_file())

            # Mode 3: --storyboard
            sb_in = data_root / "custom_sb.json"
            sb_in.write_text(
                json.dumps(
                    {
                        "title": "Hồi Đặc Biệt",
                        "scenes": [
                            {
                                "scene_id": "scene_001",
                                "scene_tier": "TIER_S",
                                "speaker_role": "MaleLead",
                                "speaker_name": "Lâm Hạo",
                                "narration_text": "Kiếm quang rực sáng giữa bầu trời đêm Thanh Vân.",
                            }
                        ],
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            rc = cli.main(
                [
                    "plan-episode",
                    "--slug",
                    slug,
                    "--data-root",
                    str(data_root),
                    "--storyboard",
                    str(sb_in),
                    "--episode",
                    "3",
                ]
            )
            self.assertEqual(rc, 0)
            ep3_sb = read_json(pdir / "episodes" / "ep_003" / "storyboard.json")
            self.assertEqual(ep3_sb["episode_num"], 3)

            # export-flow-pack
            rc = cli.main(
                [
                    "export-flow-pack",
                    "--slug",
                    slug,
                    "--episode",
                    "1",
                    "--data-root",
                    str(data_root),
                ]
            )
            self.assertEqual(rc, 0)
            pack_dir = pdir / "episodes" / "ep_001" / "Google_Flow_Pack"
            for fname in (
                "README.txt",
                "character_ingredients.json",
                "character_ingredients.md",
                "character_sheet.png",
                "prompts.json",
                "prompts.txt",
            ):
                self.assertTrue((pack_dir / fname).is_file(), f"Missing Flow Pack file: {fname}")

    def test_analyze_ref_synthetic_video(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            vid = tmp / "ref_synth.mp4"
            cmd = [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-f",
                "lavfi",
                "-i",
                "color=c=#1d2d44:s=320x180:r=30:d=1.2",
                "-c:v",
                "libx264",
                "-preset",
                "ultrafast",
                "-pix_fmt",
                "yuv420p",
                str(vid),
            ]
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                creationflags=_creationflags(),
                timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)

            out_json = tmp / "ref_out.json"
            cdir = tmp / "custom_presets"
            rc = cli.main(
                [
                    "analyze-ref",
                    "--video",
                    str(vid),
                    "--out-json",
                    str(out_json),
                    "--save-preset-id",
                    "ref_smoke_preset",
                    "--custom-presets-dir",
                    str(cdir),
                    "--sample-sec",
                    "1.0",
                ]
            )
            self.assertEqual(rc, 0)
            self.assertTrue(out_json.is_file())
            self.assertTrue((cdir / "ref_smoke_preset.json").is_file())
            data = read_json(out_json)
            self.assertEqual(data["width"], 320)
            self.assertEqual(data["height"], 180)

    def test_demo_pilot_offline_e2e_and_lossless_stitch(self) -> None:
        img_cache: dict[tuple[int, int, int], Path] = {}
        depth_cache: dict[tuple[int, int], Path] = {}

        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cache_dir = data_root / "_test_cache"
            cache_dir.mkdir(parents=True, exist_ok=True)

            def _mock_0k_gen_img(_self, _prompt, out_path, *, width=1280, height=720, seed=42, **kw):
                import shutil

                key = (int(width), int(height), int(seed) % 7)
                if key not in img_cache:
                    tpl = cache_dir / f"tpl_{key[0]}_{key[1]}_{key[2]}.png"
                    _make_rich_3d_png(tpl, width=width, height=height, shift_x=(seed % 7) * 0.02)
                    img_cache[key] = tpl
                dst = Path(out_path)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(img_cache[key], dst)
                return dst, "mock_0k_flux"

            def _mock_0k_est_depth(_self, image_path, out_path, *, width=1280, height=720, **kw):
                import shutil

                key = (int(width), int(height))
                if key not in depth_cache:
                    tpl = cache_dir / f"depth_{key[0]}_{key[1]}.png"
                    estimate_local_depth_map(image_path, tpl, width=width, height=height)
                    depth_cache[key] = tpl
                dst = Path(out_path)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(depth_cache[key], dst)
                return dst, "local_depth_smooth"

            def _mock_fast_wav(_text, _role, out_audio, **_kw):
                wav_p = Path(out_audio).with_suffix(".wav")
                wav_p.parent.mkdir(parents=True, exist_ok=True)
                sr = 44100
                dur = 0.05
                n = int(round(dur * sr))
                t = np.arange(n, dtype=np.float64) / float(sr)
                pcm = (0.12 * np.sin(2.0 * np.pi * 240.0 * t) * 32767.0).astype(np.int16)
                inter = np.empty(n * 2, dtype=np.int16)
                inter[0::2] = pcm
                inter[1::2] = pcm
                with wave.open(str(wav_p), "wb") as wf:
                    wf.setnchannels(2)
                    wf.setsampwidth(2)
                    wf.setframerate(sr)
                    wf.writeframes(inter.tobytes())
                return wav_p, dur, "mock_wav"

            orig_render_ep = render_pipeline.render_episode
            orig_encode_nvenc = render_pipeline.encode_with_nvenc_or_cpu
            from making_movie import visual_vfx as _vfx_mod

            orig_render_seg = _vfx_mod.render_scene_video_segment
            seg_cache: dict[tuple[int, int, int, float], tuple[Path, str]] = {}

            def _cached_render_seg(scene, visual_asset, audio_path=None, duration_sec=4.0, out_mp4=Path("s.mp4"), **kw):
                import shutil

                skey = (
                    int(kw.get("width", 1280)),
                    int(kw.get("height", 720)),
                    int(kw.get("fps", 30)),
                    round(float(duration_sec), 3),
                )
                if skey not in seg_cache:
                    tpl_seg = cache_dir / f"seg_{skey[0]}x{skey[1]}_{skey[2]}_{int(skey[3]*1000)}.mp4"
                    _, enc_used = orig_render_seg(
                        scene, visual_asset, audio_path=audio_path, duration_sec=duration_sec, out_mp4=tpl_seg, **kw
                    )
                    seg_cache[skey] = (tpl_seg, enc_used)
                tpl_seg, enc_used = seg_cache[skey]
                dst = Path(out_mp4)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(tpl_seg, dst)
                return dst, enc_used

            def _fast_cpu_render_ep(*args, **kwargs):
                kwargs["prefer_nvenc"] = False
                kwargs["enforce_qa"] = False
                return orig_render_ep(*args, **kwargs)

            def _fast_cpu_encode(builder, **kwargs):
                kwargs["prefer_nvenc"] = False
                kwargs["cpu_preset"] = "superfast"
                return orig_encode_nvenc(builder, **kwargs)

            with (
                mock.patch.object(
                    cli.SmartAIRouter,
                    "generate",
                    side_effect=AssertionError("demo-pilot must remain 100% 0-Quota"),
                ),
                mock.patch.object(ZeroKeyMediaClient, "generate_image", _mock_0k_gen_img),
                mock.patch.object(ZeroKeyMediaClient, "estimate_depth", _mock_0k_est_depth),
                mock.patch.object(
                    ZeroKeyMediaClient,
                    "generate_i2v",
                    return_value=(None, "i2v_unavailable_fallback_depth3d"),
                ),
                mock.patch.object(story_engine, "_scene_duration_floor", return_value=0.3),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_mock_fast_wav),
                mock.patch.object(_vfx_mod, "render_scene_video_segment", side_effect=_cached_render_seg),
                mock.patch.object(render_pipeline, "render_episode", side_effect=_fast_cpu_render_ep),
                mock.patch.object(
                    render_pipeline, "encode_with_nvenc_or_cpu", side_effect=_fast_cpu_encode
                ),
                mock.patch("making_movie.visual_qa_gate.check_video_segment_quality", return_value={}),
                mock.patch("making_movie.visual_qa_gate.check_image_quality", return_value={}),
                mock.patch("making_movie.quota_bridge.check_image_quality", return_value={}),
                mock.patch("mywork_shared.gpu_mutex.unload_ollama_models", return_value=None),
            ):
                rc = cli.main(
                    [
                        "demo-pilot",
                        "--slug",
                        "pilot_smoke",
                        "--data-root",
                        str(data_root),
                        "--scenes",
                        "2",
                        "--target-sec",
                        "0.5",
                        "--offline-tts",
                        "--min-free-gib",
                        "0.1",
                    ]
                )
            self.assertEqual(rc, 0)

            pdir = data_root / "pilot_smoke"
            cfg_data = read_json(pdir / "project.json")
            self.assertEqual(cfg_data["quota_mode"], "zero_quota")

            # Verify V2 3D CG character portraits generated on disk
            for cid in ("lam_hao", "to_linh_nhi", "huyen_co", "huyet_anh"):
                self.assertTrue((pdir / "characters" / f"{cid}_portrait.png").is_file())

            ep1_mp4 = pdir / "episodes" / "ep_001" / "Episode_001.mp4"
            ep2_mp4 = pdir / "episodes" / "ep_002" / "Episode_002.mp4"
            marathon_mp4 = pdir / "marathon" / "Marathon_Full_Ep01_02.mp4"
            self.assertTrue(ep1_mp4.is_file())
            self.assertTrue(ep2_mp4.is_file())
            self.assertTrue(marathon_mp4.is_file())

            # Verify Flow packs (+ ingredients), subtitles (no BOM), and QA frames
            for ep_num in (1, 2):
                ep_d = pdir / "episodes" / f"ep_{ep_num:03d}"
                self.assertTrue((ep_d / "Google_Flow_Pack" / "prompts.json").is_file())
                self.assertTrue((ep_d / "Google_Flow_Pack" / "ingredients" / "lam_hao_portrait.png").is_file())
                ass_path = ep_d / "subtitles" / f"Episode_{ep_num:03d}.ass"
                srt_path = ep_d / "subtitles" / f"Episode_{ep_num:03d}.srt"
                self.assertTrue(ass_path.is_file())
                self.assertTrue(srt_path.is_file())
                self.assertFalse(ass_path.read_bytes().startswith(b"\xef\xbb\xbf"))
                for qf in ("qa_start.png", "qa_mid.png", "qa_end.png"):
                    self.assertTrue((ep_d / "qa_frames" / qf).is_file())

            ep1_info = render_pipeline._probe_stream_info(ep1_mp4)
            ep2_info = render_pipeline._probe_stream_info(ep2_mp4)
            m_info = render_pipeline._probe_stream_info(marathon_mp4)
            self.assertTrue(render_pipeline._is_canonical_episode_stream(m_info, 1280, 720, 30))
            self.assertAlmostEqual(
                m_info["duration_sec"],
                ep1_info["duration_sec"] + ep2_info["duration_sec"],
                delta=0.35,
            )
            self.assertFalse((pdir / "tmp").exists())


if __name__ == "__main__":
    unittest.main()
