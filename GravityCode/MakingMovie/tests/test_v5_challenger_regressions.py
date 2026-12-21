"""Gate 2 Empirical Challenger (Shard 1) regression tests for reproducible V5 R1-R3 bugs."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import numpy as np

from making_movie import audio_engine, shot_director
from making_movie.models import InjuryRecord, PhysicalStateConflictError


class TestV5ChallengerShard1Regressions(unittest.TestCase):
    def test_vietnamese_bimanual_chap_hai_tay_and_hai_tay_sanitization(self) -> None:
        """'chắp hai tay' must rewrite as single-handed Vietnamese (not 'chắp remaining left hand')."""
        injuries = [
            InjuryRecord(
                state_id="inj_right_arm",
                character_id="lam_hao",
                limb_or_region="right_arm",
                condition="severed",
                effective_from_tick=50,
                visual_prompt_override_en="missing right arm below shoulder",
            )
        ]

        out_chap = shot_director.sanitize_prompt_for_injuries(
            "Lâm Hạo chắp hai tay hành lễ.",
            injuries,
            strict=False,
        )
        self.assertNotIn("chắp", out_chap.lower())
        self.assertNotIn("remaining left hand", out_chap.lower())
        self.assertIn("bàn tay trái còn lại", out_chap.lower())

        out_hai_tay = shot_director.sanitize_prompt_for_injuries(
            "Nhân vật giơ hai tay lên.",
            injuries,
            strict=False,
        )
        self.assertNotIn("hai tay", out_hai_tay.lower())
        self.assertNotIn("remaining left hand", out_hai_tay.lower())
        self.assertIn("bàn tay trái còn lại", out_hai_tay.lower())

        with self.assertRaises(PhysicalStateConflictError):
            shot_director.sanitize_prompt_for_injuries(
                "Lâm Hạo chắp hai tay.",
                injuries,
                strict=True,
            )

    def test_apply_ffmpeg_pitch_cadence_extreme_035x_speed_and_inplace(self) -> None:
        """apply_ffmpeg_pitch_cadence must chain atempo for 0.35x speed instead of clamping to 0.5x."""
        sr = 22050
        dur_sec = 1.5
        t = np.linspace(0.0, dur_sec, int(sr * dur_sec), endpoint=False, dtype=np.float32)
        sine = (0.45 * np.sin(2.0 * np.pi * 220.0 * t)).astype(np.float32)

        with tempfile.TemporaryDirectory() as td:
            wav_path = Path(td) / "sample.wav"
            audio_engine._write_pcm16_stereo_wav(wav_path, sine, sine, sample_rate=sr)
            orig_dur = audio_engine.measure_duration_sec(wav_path)

            out_path = audio_engine.apply_ffmpeg_pitch_cadence(
                wav_path,
                wav_path,
                pitch_semitones=0.0,
                speed_rate=0.35,
            )
            self.assertEqual(out_path.resolve(), wav_path.resolve())
            new_dur = audio_engine.measure_duration_sec(out_path)
            expected_dur = orig_dur / 0.35
            self.assertLessEqual(
                abs(new_dur - expected_dur),
                0.25,
                f"Expected ~{expected_dur:.3f}s at 0.35x speed, got {new_dur:.3f}s (clamped to 0.5x?)",
            )


if __name__ == "__main__":
    unittest.main()
