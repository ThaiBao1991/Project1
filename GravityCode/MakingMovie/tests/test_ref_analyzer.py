"""Tests for making_movie.ref_analyzer (synthetic FFmpeg clips + bounded real video smoke)."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie.ref_analyzer import (
    analyze_reference_video,
    compute_sample_windows,
    format_analysis_report,
)


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


class TestRefAnalyzer(unittest.TestCase):
    def test_solid_color_short_clip_palette_guard_and_sampled_sec(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "solid_short.mp4"
            cmd = [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-threads",
                "4",
                "-f",
                "lavfi",
                "-i",
                "color=c=#18243a:s=320x180:r=30:d=2.5",
                "-f",
                "lavfi",
                "-i",
                "anullsrc=r=44100:cl=stereo",
                "-t",
                "2.5",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                str(clip),
            ]
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                creationflags=_creationflags(),
                timeout=60,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)

            res = analyze_reference_video(clip, sample_duration_sec=45.0, num_palette_colors=5)
            self.assertEqual(res.width, 320)
            self.assertEqual(res.height, 180)
            self.assertAlmostEqual(res.fps, 30.0, delta=0.5)
            self.assertLess(res.sampled_sec, 5.0)
            self.assertAlmostEqual(res.sampled_sec, res.duration_sec, delta=0.25)
            self.assertEqual(len(res.dominant_palette_hex), 5)
            for hex_code in res.dominant_palette_hex:
                self.assertRegex(hex_code, r"^#[0-9a-f]{6}$")
            self.assertGreaterEqual(res.avg_shot_sec, 1.5)
            self.assertLessEqual(res.avg_shot_sec, 20.0)
            report = format_analysis_report(res)
            self.assertIn("320x180", report)
            self.assertIn("Suggested Preset", report)

    def test_multi_cut_synthetic_clip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "multicut.mp4"
            cmd = [
                FFMPEG_BIN,
                "-y",
                "-hide_banner",
                "-nostdin",
                "-threads",
                "4",
                "-f",
                "lavfi",
                "-i",
                "color=c=#ff3333:s=320x180:r=30:d=1.5",
                "-f",
                "lavfi",
                "-i",
                "color=c=#22cc66:s=320x180:r=30:d=1.5",
                "-f",
                "lavfi",
                "-i",
                "color=c=#2255ff:s=320x180:r=30:d=1.5",
                "-filter_complex",
                "[0:v][1:v][2:v]concat=n=3:v=1:a=0[v]",
                "-map",
                "[v]",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                str(clip),
            ]
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                creationflags=_creationflags(),
                timeout=60,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)

            res = analyze_reference_video(clip, sample_duration_sec=15.0, scene_threshold=0.25)
            self.assertGreaterEqual(res.estimated_cuts, 2)
            self.assertGreater(res.avg_saturation, 0.4)
            self.assertEqual(len(res.dominant_palette_hex), 5)

    def test_bounded_windows_and_no_forbidden_imports(self) -> None:
        for forbidden in ("cv2", "scipy", "pytest"):
            self.assertNotIn(forbidden, sys.modules)
        self.assertEqual(compute_sample_windows(0.0, 45.0), [(0.0, 0.0)])
        self.assertEqual(compute_sample_windows(6.0, 45.0), [(0.0, 6.0)])
        self.assertEqual(
            compute_sample_windows(50945.3, 45.0),
            [(60.0, 22.5), (3600.0, 22.5)],
        )

    def test_missing_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            analyze_reference_video(r"D:\AI\__definitely_missing_ref__.mp4")

    @unittest.skipUnless(Path(r"D:\AI\ThamKhao.mp4").exists(), "ThamKhao.mp4 not present")
    def test_real_ref_thamkhao_bounded_smoke(self) -> None:
        res = analyze_reference_video(r"D:\AI\ThamKhao.mp4", sample_duration_sec=3.0)
        self.assertEqual(res.width, 1920)
        self.assertEqual(res.height, 1080)
        self.assertAlmostEqual(res.fps, 30.0, delta=0.5)
        self.assertLessEqual(res.sampled_sec, 10.5)
        self.assertEqual(len(res.dominant_palette_hex), 5)

    @unittest.skipUnless(
        Path(r"D:\AI\phimvideo_(HD).mp4").exists(), "phimvideo_(HD).mp4 not present"
    )
    def test_real_ref_phimvideo_14h_bounded_smoke(self) -> None:
        res = analyze_reference_video(r"D:\AI\phimvideo_(HD).mp4", sample_duration_sec=3.0)
        self.assertEqual(res.width, 1280)
        self.assertEqual(res.height, 720)
        self.assertAlmostEqual(res.fps, 30.0, delta=0.5)
        self.assertGreater(res.duration_sec, 40000.0)
        self.assertLessEqual(res.sampled_sec, 10.5)
        self.assertEqual(len(res.dominant_palette_hex), 5)


if __name__ == "__main__":
    unittest.main()
