"""Tests for Milestone M3 (R3):
- Regional Vietnamese voice catalog (Bac/Trung/Nam x gender x age_group) & offline synthesis
- Zero auto-download guard & edge_tts non-Bac fallback notice
- Raw Flow audio extraction (extract_raw_flow_audio) & frame-locked concat (concat_raw_flow_audio_tracks)
- render_episode separated stems (raw_flow_audio, voice_only, bgm, mix) & preview stem isolation
- dialogue_prompt_mode (closeup_only vs always_silent vs all_visible_speakers) credit-saving behavior
- video_motion_router & render_pipeline account affinity / ledger failover integration
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy as np
from mywork_shared import measure_duration_sec
from mywork_shared.media_waterfall import FFMPEG_BIN, MediaWaterfall

from making_movie import audio_engine, render_pipeline, video_motion_router
from making_movie.models import (
    CharacterProfile,
    DialoguePromptMode,
    EpisodePlan,
    ProjectConfig,
    SceneSpec,
    SceneTier,
    ShotSpec,
    ShotType,
    VoiceAgeGroup,
    VoiceGender,
    VoiceProfile,
    VoiceRegion,
    VoiceRole,
    WorldBible,
)
from making_movie.presets import BUILTIN_PRESETS
from making_movie.secrets_store import SecretsConfig
from making_movie.shot_director import ShotDirector


HARVESTED_LIVE_CLIP = Path(
    r"D:\AI\MakingMovieData\thu_nghiem_online_v3\Harvested_Edge_Clip.mp4"
)


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _make_synthetic_clip(
    out_mp4: Path,
    *,
    width: int = 320,
    height: int = 180,
    fps: int = 24,
    duration_sec: float = 1.5,
    audio_freq_hz: float | None = 440.0,
    audio_sample_rate: int = 48000,
) -> Path:
    """Create a real non-rigid synthetic MP4 clip with optional embedded stereo AAC audio."""
    n_frames = max(12, int(round(duration_sec * fps)))
    yy, xx = np.meshgrid(
        np.arange(height, dtype=np.float32),
        np.arange(width, dtype=np.float32),
        indexing="ij",
    )
    base_r = 100.0 + 50.0 * np.sin(xx * 0.06) * np.cos(yy * 0.06)
    base_g = 90.0 + 45.0 * np.cos(xx * 0.05 + yy * 0.04)
    base_b = 120.0 + 50.0 * np.sin(yy * 0.07)
    base = np.stack([base_r, base_g, base_b], axis=-1)

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    raw_vid = out_mp4.with_suffix(".raw_vid_tmp.mp4")

    cmd_v = [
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
        f"{width}x{height}",
        "-r",
        str(fps),
        "-i",
        "pipe:0",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        str(raw_vid),
    ]
    proc_v = subprocess.Popen(
        cmd_v,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        creationflags=_creationflags(),
    )
    assert proc_v.stdin is not None
    try:
        for i in range(n_frames):
            t = (i / float(max(1, n_frames))) * 2.0 * np.pi
            dx = 8.0 * np.sin(yy * 0.04 + t)
            dy = 6.0 * np.cos(xx * 0.04 + t)
            sx = np.clip(np.rint(xx + dx).astype(np.int32), 0, width - 1)
            sy = np.clip(np.rint(yy + dy).astype(np.int32), 0, height - 1)
            frame = np.clip(np.rint(base[sy, sx]), 0, 255).astype(np.uint8)
            proc_v.stdin.write(frame.tobytes())
    finally:
        proc_v.stdin.close()
    _, err_v = proc_v.communicate(timeout=60)
    if proc_v.returncode != 0:
        raise RuntimeError(f"Video encode failed: {err_v.decode('utf-8', errors='replace')}")

    if audio_freq_hz is None:
        os.replace(raw_vid, out_mp4)
        return out_mp4

    try:
        cmd_mux = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(raw_vid),
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency={float(audio_freq_hz)}:sample_rate={int(audio_sample_rate)}:duration={duration_sec:.3f}",
            "-af",
            "aformat=sample_fmts=fltp:channel_layouts=stereo,volume=0.5",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-shortest",
            str(out_mp4),
        ]
        subprocess.run(cmd_mux, check=True, capture_output=True, creationflags=_creationflags(), timeout=60)
    finally:
        raw_vid.unlink(missing_ok=True)
    return out_mp4


def _decode_mono_samples(audio_path: Path) -> tuple[np.ndarray, int]:
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "decoded.wav"
        subprocess.run(
            [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-i",
                str(audio_path),
                "-ar",
                "44100",
                "-ac",
                "2",
                str(wav),
            ],
            capture_output=True,
            check=True,
            creationflags=_creationflags(),
            timeout=30,
        )
        with wave.open(str(wav), "rb") as wf:
            samples = (
                np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
                .reshape(-1, 2)
                .mean(axis=1)
            )
            return samples, wf.getframerate()


def _band_energy(seg: np.ndarray, sr: int, target_hz: float) -> float:
    if len(seg) == 0:
        return 0.0
    freqs = np.fft.rfftfreq(len(seg), 1.0 / sr)
    mags = np.abs(np.fft.rfft(seg))
    mask = np.abs(freqs - target_hz) < 35.0
    if not np.any(mask):
        return 0.0
    return float(mags[mask].max()) / max(1, len(seg))


class TestR3ImportAndForbiddenDeps(unittest.TestCase):
    def test_import_isolation_and_no_forbidden_deps(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        probe = (
            "import sys\n"
            "import making_movie\n"
            "eager = [m for m in ('making_movie.audio_engine', 'making_movie.video_motion_router', "
            "'making_movie.render_pipeline') if m in sys.modules]\n"
            "assert not eager, f'Eagerly imported: {eager}'\n"
            "import making_movie.audio_engine, making_movie.video_motion_router, making_movie.render_pipeline\n"
            "bad = [m for m in ('cv2', 'scipy', 'pytest', 'gradio_client') if m in sys.modules]\n"
            "assert not bad, f'Forbidden modules imported: {bad}'\n"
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


class TestR3RegionalVoicesAndOfflineTTS(unittest.TestCase):
    def test_regional_voice_catalog_coverage_and_filtering(self) -> None:
        cat = audio_engine.REGIONAL_VOICE_CATALOG
        self.assertGreaterEqual(len(cat), 12)
        self.assertLessEqual(len(cat), 24)

        for region in (VoiceRegion.BAC.value, VoiceRegion.TRUNG.value, VoiceRegion.NAM.value):
            for gender in (VoiceGender.MALE.value, VoiceGender.FEMALE.value):
                for age in (VoiceAgeGroup.YOUNG.value, VoiceAgeGroup.ADULT.value):
                    matches = audio_engine.list_voice_profiles(
                        region=region, gender=gender, age_group=age
                    )
                    self.assertTrue(
                        matches,
                        f"Missing voice profile for region={region}, gender={gender}, age={age}",
                    )
            elders = audio_engine.list_voice_profiles(region=region, age_group=VoiceAgeGroup.ELDER.value)
            self.assertTrue(elders, f"Missing elder voice profile for region={region}")

        resolved_nam_female = audio_engine.resolve_voice_profile(
            VoiceRole.FEMALE_LEAD.value, region=VoiceRegion.NAM.value
        )
        self.assertEqual(resolved_nam_female.region, VoiceRegion.NAM.value)
        self.assertEqual(resolved_nam_female.gender, VoiceGender.FEMALE.value)

        resolved_explicit = audio_engine.resolve_voice_profile(
            VoiceRole.NARRATOR.value, profile_id="trung_nam_cao_tuoi"
        )
        self.assertEqual(resolved_explicit.profile_id, "trung_nam_cao_tuoi")
        self.assertEqual(resolved_explicit.age_group, VoiceAgeGroup.ELDER.value)

    def test_offline_synthesis_zero_autodownload_and_regional_distinction(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            # Ensure no urllib/requests download attempts occur during offline synthesis
            with mock.patch("urllib.request.urlopen", side_effect=AssertionError("Auto-download forbidden")):
                p_bac, d_bac, b_bac = audio_engine.synthesize_scene_voice(
                    "Đại trưởng lão đứng lặng trước cổng sơn môn.",
                    VoiceRole.ELDER.value,
                    tmp / "bac_elder.mp3",
                    allow_network_tts=False,
                    voice_profile="bac_nam_cao_tuoi",
                )
                p_nam, d_nam, b_nam = audio_engine.synthesize_scene_voice(
                    "Cô gái mỉm cười giữa buổi chiều nắng ấm.",
                    VoiceRole.FEMALE_LEAD.value,
                    tmp / "nam_girl.mp3",
                    allow_network_tts=False,
                    region=VoiceRegion.NAM.value,
                )
            self.assertEqual(b_bac, "offline_cadence_wav")
            self.assertEqual(b_nam, "offline_cadence_wav")
            self.assertTrue(p_bac.is_file() and p_bac.suffix == ".wav")
            self.assertTrue(p_nam.is_file() and p_nam.suffix == ".wav")
            self.assertGreaterEqual(d_bac, 2.5)
            self.assertGreaterEqual(d_nam, 2.5)

            # Verify spectral fundamental differs cleanly between elder male vs young female
            s_bac, sr = _decode_mono_samples(p_bac)
            s_nam, _ = _decode_mono_samples(p_nam)
            self.assertGreater(_band_energy(s_bac, sr, 95.0), _band_energy(s_nam, sr, 95.0))
            self.assertGreater(_band_energy(s_nam, sr, 235.0), _band_energy(s_bac, sr, 235.0))

    def test_edge_tts_non_bac_notice_and_local_vieneu_offline_priority(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            valid_mp3_stub = tmp / "valid_stub.mp3"
            # Synthesize a real valid short mp3 via ffmpeg for edge_tts mock output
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
                    str(valid_mp3_stub),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=30,
            )
            mp3_bytes = valid_mp3_stub.read_bytes()

            captured_edge_args: list[dict] = []

            class _OkComm:
                def __init__(self, **kwargs) -> None:
                    captured_edge_args.append(kwargs)

                async def save(self, path: str) -> None:
                    Path(path).write_bytes(mp3_bytes)

            fake_edge = mock.MagicMock()
            fake_edge.Communicate = _OkComm

            notices: list[str] = []
            with mock.patch.dict(sys.modules, {"edge_tts": fake_edge}):
                out_p, dur, backend = audio_engine.synthesize_scene_voice(
                    "Miền Trung thử nghiệm giọng online fallback.",
                    VoiceRole.FEMALE_LEAD.value,
                    tmp / "trung_online.mp3",
                    allow_network_tts=True,
                    voice_profile="trung_nu_tre",
                    notices_out=notices,
                )
            self.assertEqual(backend, "edge_tts")
            self.assertTrue(out_p.is_file())
            self.assertGreater(dur, 0.3)
            self.assertEqual(captured_edge_args[0]["voice"], "vi-VN-HoaiMyNeural")
            self.assertEqual(captured_edge_args[0]["rate"], "-3%")
            self.assertEqual(captured_edge_args[0]["pitch"], "+3Hz")
            self.assertTrue(any("trung" in n.lower() for n in notices))

            # Local VieNeu-TTS weights present locally -> used without calling edge_tts
            vieneu_dir = tmp / "models" / "vieneu_tts"
            vieneu_dir.mkdir(parents=True, exist_ok=True)
            (vieneu_dir / "vieneu_trung.onnx").write_bytes(b"ONNX_LOCAL_STUB")

            def _fake_vieneu_synth(*, text, model_dir, out_path, voice_id, speed):
                sr = 44100
                t = np.arange(int(sr * 0.6), dtype=np.float64) / sr
                sig = 0.2 * np.sin(2.0 * np.pi * 310.0 * t)
                audio_engine._write_pcm16_stereo_wav(Path(out_path), sig, sig, sample_rate=sr)

            fake_vieneu = SimpleNamespace(synthesize=_fake_vieneu_synth)
            with mock.patch.dict(sys.modules, {"vieneu_tts": fake_vieneu}):
                vn_p, vn_dur, vn_backend = audio_engine.synthesize_scene_voice(
                    "Dùng mô hình VieNeu cục bộ.",
                    VoiceRole.FEMALE_LEAD.value,
                    tmp / "trung_local.mp3",
                    allow_network_tts=True,
                    voice_profile="trung_nu_tre",
                    vieneu_model_dir=vieneu_dir,
                )
            self.assertEqual(vn_backend, "vieneu_onnx")
            self.assertTrue(vn_p.is_file())
            self.assertGreater(vn_dur, 0.4)


class TestR3RawFlowAudioSeparation(unittest.TestCase):
    def test_extract_and_concat_raw_flow_audio_mixed_and_silent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            clip_with_audio_1 = _make_synthetic_clip(
                tmp / "shot1.mp4", duration_sec=1.2, audio_freq_hz=520.0
            )
            clip_silent = _make_synthetic_clip(
                tmp / "shot2.mp4", duration_sec=1.0, audio_freq_hz=None
            )
            clip_with_audio_3 = _make_synthetic_clip(
                tmp / "shot3.mp4", duration_sec=1.3, audio_freq_hz=1240.0
            )

            raw1 = audio_engine.extract_raw_flow_audio(
                clip_with_audio_1, tmp / "raw1.wav", target_duration_sec=1.2
            )
            raw2 = audio_engine.extract_raw_flow_audio(
                clip_silent, tmp / "raw2.wav", target_duration_sec=1.0
            )
            raw3 = audio_engine.extract_raw_flow_audio(
                clip_with_audio_3, tmp / "raw3.wav", target_duration_sec=1.3
            )

            self.assertIsNotNone(raw1)
            self.assertIsNone(raw2)
            self.assertIsNotNone(raw3)
            assert raw1 is not None and raw3 is not None

            with wave.open(str(raw1), "rb") as wf1:
                self.assertEqual(wf1.getframerate(), 44100)
                self.assertEqual(wf1.getnchannels(), 2)

            # All-silent input returns None by default
            self.assertIsNone(
                audio_engine.concat_raw_flow_audio_tracks(
                    [(None, 1.0), (None, 1.5)], tmp / "all_silent.m4a"
                )
            )

            # Mixed audio + silent middle shot concatenates with exact 3.5s timeline lock
            out_m4a = audio_engine.concat_raw_flow_audio_tracks(
                [(raw1, 1.2), (raw2, 1.0), (raw3, 1.3)],
                tmp / "ep_raw_flow_audio.m4a",
                threads=2,
            )
            self.assertIsNotNone(out_m4a)
            assert out_m4a is not None
            self.assertTrue(out_m4a.is_file())
            self.assertAlmostEqual(measure_duration_sec(out_m4a), 3.5, delta=0.15)

            samples, sr = _decode_mono_samples(out_m4a)
            w1 = samples[int(0.2 * sr) : int(0.9 * sr)]
            w2 = samples[int(1.4 * sr) : int(1.9 * sr)]
            w3 = samples[int(2.4 * sr) : int(3.1 * sr)]
            self.assertGreater(_band_energy(w1, sr, 520.0), 250.0)
            self.assertLess(_band_energy(w1, sr, 1240.0), 50.0)
            self.assertLess(float(np.abs(w2).max()), 150.0, "Middle silent shot must stay silent")
            self.assertGreater(_band_energy(w3, sr, 1240.0), 250.0)
            self.assertLess(_band_energy(w3, sr, 520.0), 50.0)

    @unittest.skipUnless(
        HARVESTED_LIVE_CLIP.is_file(),
        "Live reference clip Harvested_Edge_Clip.mp4 not present on disk",
    )
    def test_extract_raw_flow_audio_from_live_harvested_clip(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_wav = Path(td) / "harvested_raw.wav"
            res = audio_engine.extract_raw_flow_audio(HARVESTED_LIVE_CLIP, out_wav)
            self.assertIsNotNone(res)
            assert res is not None
            self.assertTrue(res.is_file())
            with wave.open(str(res), "rb") as wf_live:
                self.assertEqual(wf_live.getframerate(), 44100)
                self.assertEqual(wf_live.getnchannels(), 2)
            self.assertGreater(measure_duration_sec(res), 3.5)


class TestR3DialogueControlsAndRenderPipeline(unittest.TestCase):
    def test_dialogue_prompt_mode_credit_saving_controls(self) -> None:
        director = ShotDirector()
        preset = BUILTIN_PRESETS["xianxia_3d_cg"]
        bible = WorldBible(
            project_slug="r3_dlg",
            title="R3 Dialogue",
            characters={
                "lam_hao": CharacterProfile(
                    char_id="lam_hao",
                    name="Lâm Hạo",
                    voice_role=VoiceRole.MALE_LEAD.value,
                    visual_dna_en={"age_gender": "20yo male cultivator"},
                )
            },
        )
        scene = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            speaker_role=VoiceRole.MALE_LEAD.value,
            speaker_name="Lâm Hạo",
            narration_text=(
                "Thanh Vân Sơn không thể thất thủ hôm nay. "
                "Tất cả đệ tử lập tức khởi động hộ sơn kiếm trận. "
                "Dù phải trả giá thế nào ta cũng giữ vững sơn môn. "
                "Hãy cùng ta nghênh chiến!"
            ),
            characters_present=["lam_hao"],
        )

        shots_silent = director.split_scene_into_shots(
            scene,
            16.0,
            bible=bible,
            preset=preset,
            dialogue_prompt_mode=DialoguePromptMode.ALWAYS_SILENT.value,
        )
        self.assertTrue(all(not sh.spoken_in_flow_prompt for sh in shots_silent))
        for sh in shots_silent:
            p = director.build_shot_video_prompt(sh, scene, bible=bible, preset=preset)
            self.assertIn("no spoken lines in video", p)

        shots_closeup = director.split_scene_into_shots(
            scene,
            16.0,
            bible=bible,
            preset=preset,
            dialogue_prompt_mode=DialoguePromptMode.CLOSEUP_ONLY.value,
        )
        spoken_closeup = [sh for sh in shots_closeup if sh.spoken_in_flow_prompt]
        silent_closeup = [sh for sh in shots_closeup if not sh.spoken_in_flow_prompt]
        self.assertTrue(spoken_closeup)
        self.assertTrue(silent_closeup, "Non-closeup/action/env shots must stay silent in closeup_only")
        self.assertEqual(spoken_closeup[0].blocking_mode, "closeup_lipsync")
        p_spoken = director.build_shot_video_prompt(
            spoken_closeup[0], scene, bible=bible, preset=preset
        )
        self.assertIn("speaks concisely in Vietnamese", p_spoken)

        shots_all = director.split_scene_into_shots(
            scene,
            16.0,
            bible=bible,
            preset=preset,
            dialogue_prompt_mode=DialoguePromptMode.ALL_VISIBLE_SPEAKERS.value,
        )
        spoken_all = [sh for sh in shots_all if sh.spoken_in_flow_prompt]
        self.assertGreater(len(spoken_all), len(spoken_closeup))

    def test_render_episode_separates_raw_flow_audio_and_isolates_preview(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="r3_sep_audio",
                title="R3 Separated Audio",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode="zero_quota",
                resolution_profile="720p30",
                burn_subtitles=False,
                threads=2,
                min_free_gib=0.1,
                require_generative_motion=True,
                preserve_raw_flow_audio=True,
                dialogue_prompt_mode=DialoguePromptMode.ALWAYS_SILENT.value,
                default_voice_region=VoiceRegion.NAM.value,
                voice_profile_overrides={VoiceRole.MALE_LEAD.value: "nam_nam_tre"},
            )
            bible = WorldBible(
                project_slug=cfg.project_slug,
                title=cfg.title,
                characters={
                    "lam_hao": CharacterProfile(
                        char_id="lam_hao",
                        name="Lâm Hạo",
                        voice_role=VoiceRole.MALE_LEAD.value,
                    )
                },
            )
            plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Tập 1 R3",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        scene_tier=SceneTier.TIER_S.value,
                        speaker_role=VoiceRole.MALE_LEAD.value,
                        speaker_name="Lâm Hạo",
                        narration_text="Lâm Hạo bước ra thềm đá.",
                        characters_present=["lam_hao"],
                        sfx_cues=["bell_chime"],
                    ),
                    SceneSpec(
                        scene_id="scene_002",
                        scene_index=2,
                        scene_tier=SceneTier.TIER_A.value,
                        speaker_role=VoiceRole.NARRATOR.value,
                        speaker_name="Narrator",
                        narration_text="Gió lạnh thổi qua đỉnh núi.",
                        characters_present=[],
                        sfx_cues=[],
                    ),
                ],
            )

            # Seed inbox generative clips: shot 1 has 1450Hz Flow audio, shot 2 is silent
            inbox_dir = data_root / cfg.project_slug / "episodes" / "ep_001" / "inbox_clips"
            inbox_dir.mkdir(parents=True, exist_ok=True)
            _make_synthetic_clip(
                inbox_dir / "scene_001_shot_01.mp4",
                width=480,
                height=270,
                fps=24,
                duration_sec=1.2,
                audio_freq_hz=1450.0,
            )
            _make_synthetic_clip(
                inbox_dir / "scene_002_shot_01.mp4",
                width=480,
                height=270,
                fps=24,
                duration_sec=1.2,
                audio_freq_hz=None,
            )

            captured_voice_kwargs: list[dict] = []
            orig_synth = audio_engine.synthesize_scene_voice

            def _spy_synth(text, role, out_audio, **kwargs):
                captured_voice_kwargs.append({"role": role, **kwargs})
                sr = 44100
                dur = 0.8
                t = np.arange(int(sr * dur), dtype=np.float64) / sr
                freq = 510.0 if role == VoiceRole.MALE_LEAD.value else 680.0
                sig = 0.25 * np.sin(2.0 * np.pi * freq * t)
                wav_out = Path(out_audio).with_suffix(".wav")
                audio_engine._write_pcm16_stereo_wav(wav_out, sig, sig, sample_rate=sr)
                return wav_out, dur, "offline_cadence_wav"

            fake_story = SimpleNamespace(
                save_storyboard=lambda ep, p: Path(p).write_text(
                    json.dumps(ep.to_dict(), ensure_ascii=False), encoding="utf-8"
                ),
                update_story_memory=lambda mem, _ep: mem,
            )

            with (
                mock.patch.dict(sys.modules, {"making_movie.story_engine": fake_story}),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_spy_synth),
            ):
                res_full = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=False,
                    require_generative_motion=True,
                    prefer_nvenc=False,
                )

            self.assertTrue(res_full.ok)
            # Check voice_profile override & region propagated
            self.assertEqual(captured_voice_kwargs[0]["voice_profile"].profile_id, "nam_nam_tre")
            self.assertEqual(captured_voice_kwargs[1]["region"], VoiceRegion.NAM.value)
            # Check dialogue_prompt_mode=always_silent enforced on all shots
            for sc in plan.scenes:
                for sh in sc.shots:
                    self.assertFalse(sh.spoken_in_flow_prompt)

            ep_audio_dir = data_root / cfg.project_slug / "episodes" / "ep_001" / "audio"
            raw_flow_p = ep_audio_dir / "ep_001_raw_flow_audio.m4a"
            voice_only_p = ep_audio_dir / "ep_001_voice_only.m4a"
            bgm_p = ep_audio_dir / "bgm_ep_001.wav"
            mix_p = ep_audio_dir / "ep_001_mix.m4a"

            for p in (raw_flow_p, voice_only_p, bgm_p, mix_p):
                self.assertTrue(p.is_file(), f"Missing expected audio artifact: {p}")

            self.assertEqual(Path(res_full.raw_flow_audio_path), raw_flow_p.resolve())
            self.assertEqual(Path(res_full.audio_artifacts["raw_flow_audio"]), raw_flow_p.resolve())
            self.assertEqual(Path(res_full.audio_artifacts["voice_only"]), voice_only_p.resolve())
            self.assertEqual(Path(res_full.audio_artifacts["bgm"]), bgm_p.resolve())
            self.assertEqual(Path(res_full.audio_artifacts["mix"]), mix_p.resolve())

            # Verify raw_flow_audio contains 1450Hz Flow audio (and NOT 510Hz voiceover)
            rf_samples, rf_sr = _decode_mono_samples(raw_flow_p)
            vo_samples, vo_sr = _decode_mono_samples(voice_only_p)
            self.assertGreater(_band_energy(rf_samples[: int(0.7 * rf_sr)], rf_sr, 1450.0), 300.0)
            self.assertLess(_band_energy(rf_samples[: int(0.7 * rf_sr)], rf_sr, 510.0), 100.0)
            self.assertGreater(_band_energy(vo_samples[: int(0.7 * vo_sr)], vo_sr, 510.0), 400.0)
            self.assertLess(_band_energy(vo_samples[: int(0.7 * vo_sr)], vo_sr, 1450.0), 100.0)

            full_raw_mtime = raw_flow_p.stat().st_mtime_ns
            full_vo_mtime = voice_only_p.stat().st_mtime_ns
            full_mix_mtime = mix_p.stat().st_mtime_ns
            full_bgm_mtime = bgm_p.stat().st_mtime_ns

            # Preview run (max_shots=1) must scope all stems with _preview_1shot_ and NEVER clobber full stems
            with (
                mock.patch.dict(sys.modules, {"making_movie.story_engine": fake_story}),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_spy_synth),
            ):
                res_prev = render_pipeline.render_episode(
                    cfg,
                    bible,
                    EpisodePlan.from_dict(plan.to_dict()),
                    allow_network_tts=False,
                    enforce_qa=False,
                    require_generative_motion=True,
                    prefer_nvenc=False,
                    max_shots=1,
                )

            self.assertTrue(res_prev.ok)
            self.assertEqual(raw_flow_p.stat().st_mtime_ns, full_raw_mtime)
            self.assertEqual(voice_only_p.stat().st_mtime_ns, full_vo_mtime)
            self.assertEqual(mix_p.stat().st_mtime_ns, full_mix_mtime)
            self.assertEqual(bgm_p.stat().st_mtime_ns, full_bgm_mtime)
            self.assertIn("_preview_1shot_raw_flow_audio.m4a", res_prev.raw_flow_audio_path)
            self.assertIn("_preview_1shot_voice_only.m4a", res_prev.audio_artifacts["voice_only"])
            self.assertIn("_preview_1shot_mix.m4a", res_prev.audio_artifacts["mix"])
            self.assertTrue(Path(res_prev.raw_flow_audio_path).is_file())

    def test_presplit_closeup_shots_overridden_to_always_silent_have_no_lipsync_contradiction(self) -> None:
        director = ShotDirector()
        preset = BUILTIN_PRESETS["xianxia_3d_cg"]
        bible = WorldBible(
            project_slug="r3_presplit_override",
            title="R3 Presplit Override",
            characters={
                "lam_hao": CharacterProfile(
                    char_id="lam_hao",
                    name="Lâm Hạo",
                    voice_role=VoiceRole.MALE_LEAD.value,
                )
            },
        )
        scene = SceneSpec(
            scene_id="scene_001",
            scene_index=1,
            speaker_role=VoiceRole.MALE_LEAD.value,
            speaker_name="Lâm Hạo",
            narration_text="Chúng ta phải xuất phát ngay trước bình minh.",
            characters_present=["lam_hao"],
        )
        presplit = director.split_scene_into_shots(
            scene,
            1.2,
            bible=bible,
            preset=preset,
            dialogue_prompt_mode=DialoguePromptMode.CLOSEUP_ONLY.value,
        )
        self.assertEqual(len(presplit), 1)
        self.assertTrue(presplit[0].spoken_in_flow_prompt)
        self.assertIn("speaks concisely in Vietnamese", presplit[0].actor_motion_prompt)

        # Direct ShotDirector sanitization check when spoken_in_flow_prompt is flipped
        direct_flipped = ShotSpec.from_dict(presplit[0].to_dict())
        direct_flipped.spoken_in_flow_prompt = False
        direct_prompt = director.build_shot_video_prompt(
            direct_flipped, scene, bible=bible, preset=preset
        )
        self.assertIn("closed lips and no spoken lines in video", direct_prompt)
        self.assertNotIn("speaks concisely in Vietnamese", direct_prompt)
        self.assertNotIn("lip synchronization", direct_prompt.lower())

        # Full render_pipeline path with pre-split closeup_only shots overridden to always_silent
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            cfg = ProjectConfig(
                project_slug="r3_presplit_override",
                title="R3 Presplit Override",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode="zero_quota",
                resolution_profile="720p30",
                burn_subtitles=False,
                threads=2,
                min_free_gib=0.1,
                require_generative_motion=True,
                dialogue_prompt_mode=DialoguePromptMode.ALWAYS_SILENT.value,
            )
            scene.shots = [ShotSpec.from_dict(presplit[0].to_dict())]
            plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Tập 1 Override",
                scenes=[scene],
            )
            inbox_dir = data_root / cfg.project_slug / "episodes" / "ep_001" / "inbox_clips"
            inbox_dir.mkdir(parents=True, exist_ok=True)
            _make_synthetic_clip(
                inbox_dir / "scene_001_shot_01.mp4",
                width=480,
                height=270,
                fps=24,
                duration_sec=1.2,
                audio_freq_hz=None,
            )

            def _fast_wav(_txt, _role, out_a, **_kw):
                sr = 44100
                dur = 1.2
                t = np.arange(int(sr * dur), dtype=np.float64) / sr
                sig = 0.2 * np.sin(2.0 * np.pi * 440.0 * t)
                wp = Path(out_a).with_suffix(".wav")
                audio_engine._write_pcm16_stereo_wav(wp, sig, sig, sample_rate=sr)
                return wp, dur, "offline_cadence_wav"

            fake_story = SimpleNamespace(
                save_storyboard=lambda ep, p: Path(p).write_text(
                    json.dumps(ep.to_dict(), ensure_ascii=False), encoding="utf-8"
                ),
                update_story_memory=lambda mem, _ep: mem,
            )
            with (
                mock.patch.dict(sys.modules, {"making_movie.story_engine": fake_story}),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_fast_wav),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=False,
                    require_generative_motion=True,
                    prefer_nvenc=False,
                )

            self.assertTrue(res.ok)
            updated_shot = plan.scenes[0].shots[0]
            self.assertFalse(updated_shot.spoken_in_flow_prompt)
            self.assertEqual(updated_shot.blocking_mode, "silent_acting")
            self.assertNotIn("speaks concisely in Vietnamese", updated_shot.actor_motion_prompt)
            self.assertNotIn("lip synchronization", updated_shot.actor_motion_prompt.lower())

            built_prompt = director.build_shot_video_prompt(
                updated_shot, plan.scenes[0], bible=bible, preset=preset
            )
            self.assertIn("Actor Motion:", built_prompt)
            self.assertIn("closed lips and no spoken lines in video", built_prompt)
            self.assertNotIn("speaks concisely in Vietnamese", built_prompt)
            self.assertNotIn("lip synchronization", built_prompt.lower())
            self.assertNotIn("spoken lip-sync", built_prompt.lower())


class TestR3RouterAndBatchAccountIntegration(unittest.TestCase):
    def test_video_motion_router_account_affinity_and_legacy_bridge_compat(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            clip = _make_synthetic_clip(tmp / "clip.mp4", duration_sec=1.0, audio_freq_hz=None)
            seed_png = tmp / "seed.png"
            seed_png.write_bytes(b"stub")
            cfg = ProjectConfig(
                project_slug="r3_router",
                data_root=str(tmp),
                quota_mode="zero_quota",
                require_generative_motion=True,
            )
            bible = WorldBible(project_slug="r3_router", title="Router")
            shot = ShotSpec(
                shot_id="sc1_sh1",
                scene_id="sc1",
                shot_index=1,
                first_frame_path=str(seed_png),
            )
            fake_bridge = SimpleNamespace(
                is_running=True,
                healthy_slots=lambda: ["slot_1"],
            )

            # 1. Modern submit_flow_video_job signature receives account affinity kwargs
            seen_modern: list[dict] = []

            def _modern_submit(
                prompt,
                *,
                ingredient_image_path=None,
                model_mode="omni_flash",
                aspect_ratio="16:9",
                out_path=None,
                bridge=None,
                port=5695,
                data_root="",
                account_id="",
                authuser_index=None,
                target_slot_id="",
                ledger=None,
            ):
                seen_modern.append(
                    {
                        "account_id": account_id,
                        "authuser_index": authuser_index,
                        "target_slot_id": target_slot_id,
                        "ledger": ledger,
                    }
                )
                Path(out_path).write_bytes(clip.read_bytes())
                return Path(out_path)

            fake_ledger = object()
            with mock.patch(
                "making_movie.flow_studio_bridge.submit_flow_video_job",
                side_effect=_modern_submit,
            ):
                tier, out_p = video_motion_router.resolve_shot_video(
                    shot,
                    cfg,
                    bible,
                    tmp / "shots",
                    flow_bridge=fake_bridge,
                    enforce_qa=False,
                    account_id="slot_1:u2",
                    authuser_index=2,
                    target_slot_id="slot_1",
                    account_ledger=fake_ledger,
                )
            self.assertEqual(tier, "tier2_flow_studio")
            self.assertTrue(out_p.is_file())
            self.assertEqual(
                seen_modern[0],
                {
                    "account_id": "slot_1:u2",
                    "authuser_index": 2,
                    "target_slot_id": "slot_1",
                    "ledger": fake_ledger,
                },
            )

            # 2. Legacy submit_flow_video_job signature without new kwargs does NOT raise TypeError
            def _legacy_submit(
                prompt,
                ingredient_image_path=None,
                model_mode="veo_fast",
                aspect_ratio="16:9",
                timeout_sec=240.0,
                *,
                pickup_timeout_sec=15.0,
                out_path=None,
                bridge=None,
                port=5695,
                data_root="",
                stop_check=None,
            ):
                Path(out_path).write_bytes(clip.read_bytes())
                return Path(out_path)

            with mock.patch(
                "making_movie.flow_studio_bridge.submit_flow_video_job",
                side_effect=_legacy_submit,
            ):
                tier2, out_p2 = video_motion_router.resolve_shot_video(
                    shot,
                    cfg,
                    bible,
                    tmp / "shots2",
                    flow_bridge=fake_bridge,
                    enforce_qa=False,
                    account_id="slot_1:u2",
                    authuser_index=2,
                    target_slot_id="slot_1",
                    account_ledger=fake_ledger,
                )
            self.assertEqual(tier2, "tier2_flow_studio")
            self.assertTrue(out_p2.is_file())

    def test_render_episode_with_mocked_account_ledger_switch_and_failover(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            clip = _make_synthetic_clip(
                data_root / "src_clip.mp4", width=480, height=270, fps=24, duration_sec=1.0, audio_freq_hz=880.0
            )
            cfg = ProjectConfig(
                project_slug="r3_ledger_pipe",
                title="R3 Ledger Pipe",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode="zero_quota",
                resolution_profile="720p30",
                burn_subtitles=False,
                threads=2,
                min_free_gib=0.1,
                require_generative_motion=True,
                flow_pool_policy="free_pool",
                allow_watermarked_free=True,
            )
            bible = WorldBible(project_slug=cfg.project_slug, title=cfg.title)
            plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Tập 1 Ledger",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        speaker_role=VoiceRole.NARRATOR.value,
                        speaker_name="Narrator",
                        narration_text="Cảnh một kiểm tra ledger.",
                        shots=[
                            ShotSpec(
                                shot_id="scene_001_shot_01",
                                scene_id="scene_001",
                                shot_index=1,
                                shot_type=ShotType.ENVIRONMENT_DYNAMIC.value,
                                duration_sec=1.0,
                            )
                        ],
                    )
                ],
            )

            deducted: list[tuple[str, int]] = []
            exhausted: list[tuple[str, str]] = []
            switched: list[tuple[str, int]] = []

            class _FakeLedger:
                def __init__(self, _root) -> None:
                    pass

                def refresh_due_resets(self) -> None:
                    pass

                def list_accounts(self):
                    return [
                        SimpleNamespace(
                            account_id="slot_1:u0", slot_id="slot_1", authuser_index=0, tier="free"
                        ),
                        SimpleNamespace(
                            account_id="slot_1:u1", slot_id="slot_1", authuser_index=1, tier="free"
                        ),
                    ]

                def estimated_shot_cost(self, _mode, _dur, _tier) -> int:
                    return 10

                def deduct_credits(self, account_id: str, amount: int) -> None:
                    deducted.append((account_id, amount))

                def mark_account_exhausted(self, account_id: str, err: str) -> None:
                    exhausted.append((account_id, err))

                def select_account(self, *_a, **_kw):
                    return SimpleNamespace(
                        account=SimpleNamespace(
                            account_id="slot_1:u1",
                            slot_id="slot_1",
                            authuser_index=1,
                            tier="free",
                        ),
                        warning_message="⚠️ CẢNH BÁO: Đang dùng tài khoản Free — video xuất ra sẽ có watermark hiển thị bắt buộc!",
                    )

            class _FakePlanner:
                def split_shots_into_batches(self, shots, _ledger, **_kw):
                    return SimpleNamespace(
                        batches=[
                            SimpleNamespace(
                                slot_id="slot_1",
                                account_id="slot_1:u0",
                                authuser_index=0,
                                tier="free",
                                shots=list(shots),
                            )
                        ],
                        warnings=[
                            "⚠️ CẢNH BÁO: Đang dùng tài khoản Free — video xuất ra sẽ có watermark hiển thị bắt buộc!"
                        ],
                    )

            fake_ledger_mod = SimpleNamespace(
                FlowAccountLedger=_FakeLedger,
                BatchShotPlanner=_FakePlanner,
            )
            fake_launcher_mod = SimpleNamespace(
                switch_slot_account=lambda slot_id, target_u, **_kw: switched.append(
                    (slot_id, target_u)
                )
            )
            fake_bridge = SimpleNamespace(
                is_running=True,
                healthy_slots=lambda: ["slot_1"],
                _slots={"slot_1": {"active_authuser_index": 0}},
            )
            fake_story = SimpleNamespace(
                save_storyboard=lambda ep, p: Path(p).write_text(
                    json.dumps(ep.to_dict(), ensure_ascii=False), encoding="utf-8"
                ),
                update_story_memory=lambda mem, _ep: mem,
            )

            resolve_attempts: list[str] = []

            def _fake_resolve(shot, cfg_arg, bible_arg, out_dir, **kwargs):
                acc = kwargs.get("account_id", "")
                resolve_attempts.append(acc)
                if acc == "slot_1:u0":
                    raise video_motion_router.GenerativeMotionUnavailableError("quota_exhausted")
                dst = Path(out_dir) / f"{shot.shot_id}_flow.mp4"
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(clip.read_bytes())
                return "tier2_flow_studio", dst

            def _fast_wav(_txt, _role, out_a, **_kw):
                sr = 44100
                dur = 0.8
                t = np.arange(int(sr * dur), dtype=np.float64) / sr
                sig = 0.2 * np.sin(2.0 * np.pi * 440.0 * t)
                wp = Path(out_a).with_suffix(".wav")
                audio_engine._write_pcm16_stereo_wav(wp, sig, sig, sample_rate=sr)
                return wp, dur, "offline_cadence_wav"

            with (
                mock.patch.dict(
                    sys.modules,
                    {
                        "making_movie.flow_account_ledger": fake_ledger_mod,
                        "making_movie.flow_browser_launcher": fake_launcher_mod,
                        "making_movie.story_engine": fake_story,
                    },
                ),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_fast_wav),
                mock.patch.object(video_motion_router, "resolve_shot_video", side_effect=_fake_resolve),
            ):
                res = render_pipeline.render_episode(
                    cfg,
                    bible,
                    plan,
                    allow_network_tts=False,
                    enforce_qa=False,
                    require_generative_motion=True,
                    flow_bridge=fake_bridge,
                    prefer_nvenc=False,
                )

            self.assertTrue(res.ok)
            self.assertEqual(resolve_attempts, ["slot_1:u0", "slot_1:u1"])
            self.assertEqual(exhausted[0][0], "slot_1:u0")
            self.assertEqual(switched, [("slot_1", 1)])
            self.assertEqual(deducted, [("slot_1:u1", 10)])
            self.assertTrue(any("watermark" in w.lower() for w in res.warnings))
            self.assertTrue(Path(res.raw_flow_audio_path).is_file())

    def test_non_quota_shot_error_preserves_ultra_account_credits(self) -> None:
        from making_movie.flow_account_ledger import FlowAccountLedger

        with tempfile.TemporaryDirectory() as td:
            data_root = Path(td)
            ledger = FlowAccountLedger(data_root=data_root)
            ledger.register_account(
                "slot_1",
                0,
                label="Ultra Main",
                tier="ultra",
                remaining_credits=25023,
            )

            cfg = ProjectConfig(
                project_slug="r3_nonquota_preserve",
                title="R3 Non-Quota Credit Preserve",
                genre_id="xianxia_3d_cg",
                data_root=str(data_root),
                quota_mode="zero_quota",
                resolution_profile="720p30",
                burn_subtitles=False,
                threads=2,
                min_free_gib=0.1,
                require_generative_motion=True,
                flow_pool_policy="ultra_priority",
                allow_watermarked_free=False,
            )
            bible = WorldBible(project_slug=cfg.project_slug, title=cfg.title)
            plan = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title="Tập 1 Preserve",
                scenes=[
                    SceneSpec(
                        scene_id="scene_001",
                        scene_index=1,
                        speaker_role=VoiceRole.NARRATOR.value,
                        speaker_name="Narrator",
                        narration_text="Cảnh một kiểm tra giữ nguyên credit khi lỗi QA.",
                        shots=[
                            ShotSpec(
                                shot_id="scene_001_shot_01",
                                scene_id="scene_001",
                                shot_index=1,
                                shot_type=ShotType.ENVIRONMENT_DYNAMIC.value,
                                duration_sec=4.0,
                            )
                        ],
                    )
                ],
            )

            fake_bridge = SimpleNamespace(
                is_running=True,
                healthy_slots=lambda: ["slot_1"],
                _slots={"slot_1": {"active_authuser_index": 0}},
            )
            fake_story = SimpleNamespace(
                save_storyboard=lambda ep, p: Path(p).write_text(
                    json.dumps(ep.to_dict(), ensure_ascii=False), encoding="utf-8"
                ),
                update_story_memory=lambda mem, _ep: mem,
            )

            def _fast_wav(_txt, _role, out_a, **_kw):
                sr = 44100
                dur = 0.8
                t = np.arange(int(sr * dur), dtype=np.float64) / sr
                sig = 0.2 * np.sin(2.0 * np.pi * 440.0 * t)
                wp = Path(out_a).with_suffix(".wav")
                audio_engine._write_pcm16_stereo_wav(wp, sig, sig, sample_rate=sr)
                return wp, dur, "offline_cadence_wav"

            with (
                mock.patch.dict(sys.modules, {"making_movie.story_engine": fake_story}),
                mock.patch.object(audio_engine, "synthesize_scene_voice", side_effect=_fast_wav),
                mock.patch.object(
                    video_motion_router,
                    "resolve_shot_video",
                    side_effect=video_motion_router.GenerativeMotionUnavailableError(
                        "QA rejected shot: frozen_frame_timeout"
                    ),
                ),
            ):
                with self.assertRaises(video_motion_router.GenerativeMotionUnavailableError):
                    render_pipeline.render_episode(
                        cfg,
                        bible,
                        plan,
                        allow_network_tts=False,
                        enforce_qa=False,
                        require_generative_motion=True,
                        flow_bridge=fake_bridge,
                        prefer_nvenc=False,
                    )

            reloaded = FlowAccountLedger(data_root=data_root)
            ultra_rec = reloaded.get_account("slot_1:u0")
            self.assertIsNotNone(ultra_rec)
            assert ultra_rec is not None
            self.assertEqual(ultra_rec.remaining_credits, 25023)
            self.assertIn("frozen_frame_timeout", ultra_rec.last_error)


if __name__ == "__main__":
    unittest.main()
