"""Tests for making_movie.audio_engine and making_movie.subtitle_engine."""

from __future__ import annotations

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
from mywork_shared import measure_duration_sec
from mywork_shared.media_waterfall import FFMPEG_BIN, MediaWaterfall

from making_movie import audio_engine, subtitle_engine
from making_movie.models import BgmMood, SceneSpec, SfxTag, VoiceRole


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _wav_rms_dbfs(wav_path: Path) -> float:
    with wave.open(str(wav_path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    rms = float(np.sqrt(np.mean(np.square(samples))))
    if rms <= 1e-12:
        return -120.0
    return float(20.0 * np.log10(rms))


class TestAudioEngine(unittest.TestCase):
    def test_no_forbidden_imports(self) -> None:
        for forbidden in ("cv2", "scipy", "pytest"):
            self.assertNotIn(forbidden, sys.modules)

    def test_role_voice_config_complete(self) -> None:
        for role in VoiceRole:
            self.assertIn(role.value, audio_engine.ROLE_VOICE_CONFIG)
            cfg = audio_engine.ROLE_VOICE_CONFIG[role.value]
            self.assertIn("voice", cfg)
            self.assertIn("rate", cfg)
            self.assertIn("pitch", cfg)
            self.assertTrue(cfg["voice"].startswith("vi-VN-"))

    def test_offline_cadence_wav_fallback_and_level(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            out_req = tmp / "scene_001_voice.mp3"
            text = (
                "Lâm Hạo ngẩng đầu nhìn lên đỉnh Thanh Vân Sơn, linh khí cuồn cuộn "
                "tụ hội giữa tầng mây tím dưới ánh trăng lạnh lẽo."
            )
            actual_path, dur, backend = audio_engine.synthesize_scene_voice(
                text,
                VoiceRole.MALE_LEAD.value,
                out_req,
                allow_network_tts=False,
            )
            self.assertEqual(backend, "offline_cadence_wav")
            self.assertEqual(actual_path.suffix.lower(), ".wav")
            self.assertTrue(actual_path.is_file())
            self.assertGreaterEqual(dur, 2.5)

            with wave.open(str(actual_path), "rb") as wf:
                self.assertEqual(wf.getframerate(), 44100)
                self.assertEqual(wf.getnchannels(), 2)
                self.assertEqual(wf.getsampwidth(), 2)

            dbfs = _wav_rms_dbfs(actual_path)
            self.assertGreater(dbfs, -40.0)
            self.assertLess(dbfs, -15.0)

    def test_edge_tts_partial_mp3_cleanup_on_failure(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            out_req = tmp / "retry_scene.mp3"

            class _FailingComm:
                def __init__(self, **kwargs) -> None:
                    self.kwargs = kwargs

                async def save(self, path: str) -> None:
                    # Simulate creating a partial/0-byte file before failing
                    Path(path).write_bytes(b"partial")
                    raise TimeoutError("simulated edge-tts timeout")

            fake_mod = mock.MagicMock()
            fake_mod.Communicate = _FailingComm

            with mock.patch.dict(sys.modules, {"edge_tts": fake_mod}):
                actual_path, dur, backend = audio_engine.synthesize_scene_voice(
                    "Kiểm tra thu hồi tệp lỗi khi mạng gián đoạn.",
                    VoiceRole.FEMALE_LEAD.value,
                    out_req,
                    allow_network_tts=True,
                    tts_timeout_sec=1.0,
                )

            self.assertFalse(out_req.exists(), "Partial .mp3 must be deleted on failure")
            self.assertEqual(backend, "offline_cadence_wav")
            self.assertEqual(actual_path.suffix.lower(), ".wav")
            self.assertTrue(actual_path.is_file())
            self.assertGreaterEqual(dur, 2.5)

            # Also ensure >256-byte corrupt/zero-duration .mp3 is unlinked before .wav fallback
            out_corrupt = tmp / "corrupt_scene.mp3"

            class _CorruptLargeComm:
                def __init__(self, **kwargs) -> None:
                    self.kwargs = kwargs

                async def save(self, path: str) -> None:
                    Path(path).write_bytes(b"NOT_A_VALID_MP3" * 40)  # >256 bytes

            fake_mod2 = mock.MagicMock()
            fake_mod2.Communicate = _CorruptLargeComm
            with mock.patch.dict(sys.modules, {"edge_tts": fake_mod2}):
                actual_path2, dur2, backend2 = audio_engine.synthesize_scene_voice(
                    "Kiểm tra xóa tệp mp3 hỏng lớn hơn 256 byte.",
                    VoiceRole.MALE_LEAD.value,
                    out_corrupt,
                    allow_network_tts=True,
                    tts_timeout_sec=1.0,
                )
            self.assertFalse(
                out_corrupt.exists(),
                "Invalid >256-byte .mp3 must be deleted before .wav fallback",
            )
            self.assertEqual(backend2, "offline_cadence_wav")
            self.assertEqual(actual_path2.suffix.lower(), ".wav")
            self.assertGreaterEqual(dur2, 2.5)

    def test_procedural_bgm_and_sfx_all_variants(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            for mood in BgmMood:
                bgm_wav = audio_engine.synthesize_procedural_bgm(
                    mood.value, 2.2, tmp / f"bgm_{mood.value}.wav"
                )
                self.assertTrue(bgm_wav.is_file())
                self.assertAlmostEqual(measure_duration_sec(bgm_wav), 2.2, delta=0.1)
                self.assertGreater(_wav_rms_dbfs(bgm_wav), -45.0)

            for tag in SfxTag:
                sfx_wav = audio_engine.synthesize_procedural_sfx(
                    tag.value, tmp / f"sfx_{tag.value}.wav"
                )
                self.assertTrue(sfx_wav.is_file())
                self.assertGreater(measure_duration_sec(sfx_wav), 0.4)
                self.assertGreater(_wav_rms_dbfs(sfx_wav), -45.0)

    def test_build_episode_audio_mix_sidechain_and_fade(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            v1, d1, _ = audio_engine.synthesize_scene_voice(
                "Cảnh thứ nhất bắt đầu trên đỉnh núi sương mù.",
                VoiceRole.NARRATOR.value,
                tmp / "v1.mp3",
                allow_network_tts=False,
            )
            v2, d2, _ = audio_engine.synthesize_scene_voice(
                "Hôm nay ta quyết phá trận kiếm cổ xưa này!",
                VoiceRole.MALE_LEAD.value,
                tmp / "v2.mp3",
                allow_network_tts=False,
            )
            v3, d3, _ = audio_engine.synthesize_scene_voice(
                "Cẩn thận phía sau!",
                VoiceRole.FEMALE_LEAD.value,
                tmp / "v3.mp3",
                allow_network_tts=False,
            )

            # Frame-quantized durations (30fps)
            q1 = round((d1 + 0.6) * 30) / 30.0
            q2 = round((d2 + 0.6) * 30) / 30.0
            # Also test voice slightly longer than scene_dur_exact clamp
            q3 = max(1.5, round((d3 - 0.2) * 30) / 30.0)
            expected_total = q1 + q2 + q3

            bgm_wav = audio_engine.synthesize_procedural_bgm(
                BgmMood.XIANXIA_EPIC.value, 5.0, tmp / "bgm.wav"
            )
            out_m4a = tmp / "ep_mix.m4a"
            result_m4a = audio_engine.build_episode_audio_mix(
                [
                    (v1, d1, q1, ["bell_chime"]),
                    (v2, d2, q2, ["thunder", "sword_slash"]),
                    (v3, d3, q3, []),
                ],
                bgm_wav,
                out_m4a,
                sfx_dir=tmp / "sfx",
                threads=4,
            )
            self.assertEqual(result_m4a, out_m4a.resolve())
            self.assertTrue(result_m4a.is_file())
            probe = MediaWaterfall.probe_media(result_m4a)
            streams = probe.get("streams") or []
            self.assertEqual(len(streams), 1)
            self.assertEqual(streams[0].get("codec_name"), "aac")
            self.assertAlmostEqual(
                float((probe.get("format") or {}).get("duration") or 0.0),
                expected_total,
                delta=0.25,
            )

            # Verify multi-scene mixes with SFX cues on non-final scenes preserve each
            # scene's voice frequency/content in its exact time slot (no input swap).
            sr = 44100
            slot_freqs = [620.0, 1150.0, 1870.0]
            slot_voices: list[Path] = []
            for idx, freq in enumerate(slot_freqs):
                t = np.arange(sr, dtype=np.float64) / float(sr)
                tone = 0.25 * np.sin(2.0 * np.pi * freq * t)
                vp = tmp / f"slot_v{idx}.wav"
                audio_engine._write_pcm16_stereo_wav(vp, tone, tone, sample_rate=sr)
                slot_voices.append(vp)

            slot_m4a = tmp / "slot_mix.m4a"
            audio_engine.build_episode_audio_mix(
                [
                    (slot_voices[0], 1.0, 1.0, ["bell_chime"]),
                    (slot_voices[1], 1.0, 1.0, ["thunder", "sword_slash"]),
                    (slot_voices[2], 1.0, 1.0, []),
                ],
                bgm_wav,
                slot_m4a,
                sfx_dir=tmp / "sfx",
                threads=2,
            )
            decoded_wav = tmp / "slot_mix_decoded.wav"
            subprocess.run(
                [FFMPEG_BIN, "-y", "-nostdin", "-i", str(slot_m4a), str(decoded_wav)],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=30,
            )
            with wave.open(str(decoded_wav), "rb") as wf:
                mix_samples = (
                    np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
                    .reshape(-1, 2)
                    .mean(axis=1)
                )
                mix_sr = wf.getframerate()

            def _band_energy(seg: np.ndarray, target_hz: float) -> float:
                freqs = np.fft.rfftfreq(len(seg), 1.0 / mix_sr)
                mags = np.abs(np.fft.rfft(seg))
                return float(mags[np.abs(freqs - target_hz) < 20.0].max()) / max(1, len(seg))

            windows = [
                mix_samples[int(0.2 * mix_sr) : int(0.8 * mix_sr)],
                mix_samples[int(1.2 * mix_sr) : int(1.8 * mix_sr)],
                mix_samples[int(2.2 * mix_sr) : int(2.8 * mix_sr)],
            ]
            for expected_idx, freq in enumerate(slot_freqs):
                for win_idx, win in enumerate(windows):
                    energy = _band_energy(win, freq)
                    if win_idx == expected_idx:
                        self.assertGreater(
                            energy,
                            400.0,
                            f"Scene {expected_idx} voice ({freq} Hz) missing from slot {win_idx}",
                        )
                    else:
                        self.assertLess(
                            energy,
                            120.0,
                            f"Scene {expected_idx} voice ({freq} Hz) leaked into slot {win_idx}",
                        )


class TestSubtitleEngine(unittest.TestCase):
    def test_styles_exist(self) -> None:
        for name in ("xianxia_bold_outline", "romance_white_box", "cinema_classic"):
            self.assertIn(name, subtitle_engine.SUBTITLE_STYLES)

    def test_cue_splitting_wrapping_vietnamese_and_cjk(self) -> None:
        scenes = [
            SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                speaker_name="Lâm Hạo",
                speaker_role="MaleLead",
                narration_text=(
                    "Trên đỉnh Thanh Vân Sơn mịt mù sương khói, linh khí cổ thụ bỗng dưng bùng nổ "
                    "thành từng luồng hào quang rực rỡ xuyên thấu màn đêm tĩnh mịch."
                ),
            ),
            SceneSpec(
                scene_id="scene_002",
                scene_index=2,
                speaker_name="Narrator",
                speaker_role="Narrator",
                narration_text="",
                subtitle_text="",
            ),
            SceneSpec(
                scene_id="scene_003",
                scene_index=3,
                speaker_name="Elder",
                speaker_role="Elder",
                narration_text="青云山巅灵气骤然爆发，万剑齐鸣震彻九霄云海之间。",
            ),
        ]
        durations = [8.0, 2.0, 6.0]
        cues = subtitle_engine.build_subtitle_cues(scenes, durations)
        self.assertGreaterEqual(len(cues), 3)

        # Verify line limits (<= 2 lines x <= 44 chars) and no broken Vietnamese words
        for i, cue in enumerate(cues):
            lines = cue["text"].split("\n")
            self.assertLessEqual(len(lines), 2, f"Too many lines in cue {cue}")
            for line in lines:
                self.assertLessEqual(len(line), 44, f"Line exceeds 44 chars: {line!r}")
            self.assertLess(cue["start"], cue["end"])
            if i > 0:
                self.assertGreaterEqual(cue["start"], cues[i - 1]["end"] - 1e-4)

        # Scene 2 was empty (8.0 -> 10.0), so Scene 3 cues must start at 10.0 and end at 16.0
        s3_cues = [c for c in cues if c["scene_id"] == "scene_003"]
        self.assertTrue(s3_cues)
        self.assertAlmostEqual(s3_cues[0]["start"], 10.0, delta=0.01)
        self.assertAlmostEqual(s3_cues[-1]["end"], 16.0, delta=0.01)

    def test_write_srt_and_ass_utf8_no_bom_and_ffmpeg_burnin(self) -> None:
        scenes = [
            SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                narration_text="Lâm Hạo rút trường kiếm, ánh sáng rạch ngang bầu trời đêm!",
            )
        ]
        cues = subtitle_engine.build_subtitle_cues(scenes, [2.0])

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            srt_path = subtitle_engine.write_srt(cues, tmp / "sub.srt")
            srt_text = srt_path.read_text(encoding="utf-8")
            self.assertIn("-->", srt_text)
            self.assertIn("Lâm Hạo", srt_text)

            for style_name in subtitle_engine.SUBTITLE_STYLES:
                ass_path = subtitle_engine.write_ass(
                    cues,
                    tmp / f"sub_{style_name}.ass",
                    style_name=style_name,
                    width=1280,
                    height=720,
                )
                raw = ass_path.read_bytes()
                self.assertFalse(
                    raw.startswith(b"\xef\xbb\xbf"),
                    f"{style_name} .ass must NOT have UTF-8 BOM",
                )
                ass_txt = raw.decode("utf-8")
                self.assertIn("PlayResX: 1280", ass_txt)
                self.assertIn("PlayResY: 720", ass_txt)
                if style_name == "xianxia_bold_outline":
                    self.assertIn("LÂM HẠO", ass_txt)
                else:
                    self.assertIn("Lâm Hạo", ass_txt)

            # Real FFmpeg Windows ass= filter burn-in test
            ass_burn = tmp / "sub_xianxia_bold_outline.ass"
            raw_mp4 = tmp / "raw.mp4"
            burned_mp4 = tmp / "burned.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    "2",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=#11111b:s=640x360:r=30:d=2.0",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(raw_mp4),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=60,
            )

            ass_expr = subtitle_engine.ffmpeg_ass_filter_expr(ass_burn)
            proc = subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    "2",
                    "-i",
                    str(raw_mp4),
                    "-vf",
                    ass_expr,
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(burned_mp4),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=_creationflags(),
                timeout=60,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(burned_mp4.is_file())

            # Extract frame at t=1.0s and confirm pixels changed (subtitle rendered)
            frame_png = tmp / "check_sub.png"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-ss",
                    "1.0",
                    "-i",
                    str(burned_mp4),
                    "-frames:v",
                    "1",
                    str(frame_png),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=30,
            )
            with Image.open(frame_png) as im:
                arr = np.asarray(im.convert("RGB"))
            # Background is #11111b (17, 17, 27); rendered white subtitle pixels have max > 200
            self.assertGreater(int(arr.max()), 180)

    def test_ffmpeg_ass_burnin_apostrophe_in_path(self) -> None:
        scenes = [
            SceneSpec(
                scene_id="scene_001",
                scene_index=1,
                narration_text="Lâm Hạo kiểm tra phụ đề trong thư mục có dấu nháy đơn!",
            )
        ]
        cues = subtitle_engine.build_subtitle_cues(scenes, [2.0])

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            apos_dir = tmp / "dir with 'apostrophe'"
            apos_dir.mkdir(parents=True, exist_ok=True)
            ass_path = subtitle_engine.write_ass(
                cues,
                apos_dir / "sub.ass",
                style_name="xianxia_bold_outline",
                width=640,
                height=360,
            )

            raw_mp4 = tmp / "raw_apos.mp4"
            burned_mp4 = tmp / "burned_apos.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    "2",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=#11111b:s=640x360:r=30:d=2.0",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(raw_mp4),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=60,
            )

            ass_expr = subtitle_engine.ffmpeg_ass_filter_expr(ass_path)
            proc = subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-threads",
                    "2",
                    "-i",
                    str(raw_mp4),
                    "-vf",
                    ass_expr,
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(burned_mp4),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=_creationflags(),
                timeout=60,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(burned_mp4.is_file())

            frame_png = tmp / "check_sub_apos.png"
            subprocess.run(
                [
                    FFMPEG_BIN,
                    "-y",
                    "-hide_banner",
                    "-nostdin",
                    "-ss",
                    "1.0",
                    "-i",
                    str(burned_mp4),
                    "-frames:v",
                    "1",
                    str(frame_png),
                ],
                capture_output=True,
                check=True,
                creationflags=_creationflags(),
                timeout=30,
            )
            with Image.open(frame_png) as im:
                arr = np.asarray(im.convert("RGB"))
            self.assertGreater(int(arr.max()), 180)


if __name__ == "__main__":
    unittest.main()
