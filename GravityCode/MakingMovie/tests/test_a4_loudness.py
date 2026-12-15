"""A4 — loudness chuẩn phát sóng: mix phim phải về −23 LUFS / TP −2 dBTP / LRA 7."""

from __future__ import annotations

import math
import struct
import tempfile
import unittest
import wave
from pathlib import Path

from making_movie import audio_engine
from making_movie.audio_engine import (
    TARGET_INTEGRATED_LUFS,
    TARGET_LOUDNESS_RANGE,
    TARGET_TRUE_PEAK_DB,
    build_episode_audio_mix,
    check_audio_loudness,
    measure_loudness,
    normalize_loudness,
)


def _write_tone_wav(path: Path, *, seconds: float = 3.0, amp: float = 0.95, freq: float = 220.0) -> Path:
    """Tạo wav 44.1 kHz mono, tần số kép (mô phỏng giọng) — amplitude lớn để mix CÓ thể lệch LUFS."""
    sr = 44100
    n = int(sr * seconds)
    frames = bytearray()
    for i in range(n):
        t = i / sr
        # ADSR nhẹ để không phải sóng vuông vô hồn
        env = min(1.0, t / 0.05) * min(1.0, (seconds - t) / 0.1)
        v = amp * env * (0.7 * math.sin(2 * math.pi * freq * t) + 0.3 * math.sin(2 * math.pi * freq * 2.5 * t))
        frames += struct.pack("<h", int(max(-1.0, min(1.0, v)) * 32767))
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(bytes(frames))
    return path


class TestA4LoudnessConstants(unittest.TestCase):
    def test_targets_match_ebu_r128_spec(self) -> None:
        self.assertEqual(TARGET_INTEGRATED_LUFS, -23.0)
        self.assertEqual(TARGET_TRUE_PEAK_DB, -2.0)
        self.assertEqual(TARGET_LOUDNESS_RANGE, 7.0)


class TestA4MeasureAndNormalize(unittest.TestCase):
    def test_measure_loudness_returns_finite_values(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a4_") as td:
            wav = _write_tone_wav(Path(td) / "loud.wav")
            m = measure_loudness(wav)
            self.assertTrue(math.isfinite(m["input_i"]), m)
            self.assertTrue(math.isfinite(m["input_tp"]), m)
            # 0.95 amplitude ≈ gần 0 dBFS → integrated phải "to" (>-10 LUFS)
            self.assertGreater(m["input_i"], -10.0)

    def test_measure_loudness_missing_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            measure_loudness("does/not/exist.wav")

    def test_normalize_loudness_hits_minus_23_lufs(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a4_") as td:
            wav = _write_tone_wav(Path(td) / "loud.wav", seconds=4.0)
            report = normalize_loudness(wav, threads=2)
            self.assertGreater(report["before_i"], -18.0, "bản gốc phải to hơn đích −23 (−6.8 LUFS)")
            self.assertAlmostEqual(report["after_i"], TARGET_INTEGRATED_LUFS, delta=1.0)
            self.assertLessEqual(report["after_tp"], TARGET_TRUE_PEAK_DB + 0.5)
            # gate kiểm chứng độc lập
            gate = check_audio_loudness(wav)
            self.assertTrue(gate["ok"], gate["detail"])
            self.assertEqual(gate["status"], "pass")

    def test_check_audio_loudness_flags_off_target_file(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a4_") as td:
            # ≥3s để gate không rơi vào nhánh too_short
            wav = _write_tone_wav(Path(td) / "loud.wav", seconds=4.0)
            gate = check_audio_loudness(wav)
            self.assertFalse(gate["ok"], "file −7 LUFS không thể đạt gate −23±1")
            self.assertEqual(gate["status"], "fail")

    def test_check_audio_loudness_skips_short_clip(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a4_") as td:
            wav = _write_tone_wav(Path(td) / "short.wav", seconds=1.0)
            gate = check_audio_loudness(wav)
            self.assertTrue(gate["ok"])
            self.assertEqual(gate["status"], "skipped")
            self.assertIn("too_short", gate["detail"])

    def test_check_audio_loudness_skips_missing_file(self) -> None:
        gate = check_audio_loudness("missing/file.wav")
        self.assertTrue(gate["ok"])
        self.assertEqual(gate["status"], "skipped")


class TestA4EpisodeMixNormalization(unittest.TestCase):
    def test_build_episode_audio_mix_defaults_to_minus_23_lufs(self) -> None:
        """Mix 4 lớp thật (voice + procedural BGM) phải ra −23 LUFS vì normalize=True."""
        with tempfile.TemporaryDirectory(prefix="mm_a4mix_") as td:
            root = Path(td)
            voice = _write_tone_wav(root / "voice.wav", seconds=1.5, amp=0.9)
            bgm = _write_tone_wav(root / "bgm.wav", seconds=4.0, amp=0.5, freq=110.0)
            out = root / "mix.m4a"
            res = build_episode_audio_mix(
                [(voice, 1.5, 1.5, [])],
                bgm,
                out,
                sfx_dir=root / "sfx",
                threads=2,
            )
            self.assertTrue(Path(res).is_file())
            self.assertGreater(Path(res).stat().st_size, 1000)
            gate = check_audio_loudness(res)
            self.assertTrue(gate["ok"], f"mix phải đạt −23±1 LUFS: {gate}")
            self.assertAlmostEqual(
                float(gate["integrated_lufs"]), TARGET_INTEGRATED_LUFS, delta=1.0
            )

    def test_build_episode_audio_mix_can_skip_normalization(self) -> None:
        with tempfile.TemporaryDirectory(prefix="mm_a4mix2_") as td:
            root = Path(td)
            voice = _write_tone_wav(root / "voice.wav", seconds=4.0, amp=0.9)
            bgm = _write_tone_wav(root / "bgm.wav", seconds=5.0, amp=0.5, freq=110.0)
            out = root / "mix_raw.m4a"
            build_episode_audio_mix(
                [(voice, 4.0, 4.0, [])],
                bgm,
                out,
                sfx_dir=root / "sfx",
                threads=2,
                normalize=False,
            )
            gate = check_audio_loudness(out)
            # normalize=False → mix thô phải còn to, KHÔNG bị ép về −23
            self.assertEqual(gate["status"], "fail", gate["detail"])
            self.assertGreater(float(gate["integrated_lufs"]), -20.0)


if __name__ == "__main__":
    unittest.main()
