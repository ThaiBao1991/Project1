"""A3 — letterbox 2.39:1 (thanh đen, không kéo méo) + film grain + color grade."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from mywork_shared.media_waterfall import FFMPEG_BIN
from making_movie.models import ProjectConfig
from making_movie.visual_vfx import build_cinematic_finishing_vf, letterbox_dims


class TestA3LetterboxMath(unittest.TestCase):
    def test_letterbox_dims_1080p_239(self) -> None:
        w, ah, top, bottom = letterbox_dims(1920, 1080, 2.39)
        self.assertEqual(w, 1920)
        self.assertEqual(ah, 802)  # 1920/2.39 = 803.3 -> làm tròn chẵn 802
        self.assertEqual(top, 139)
        self.assertEqual(bottom, 139)
        self.assertEqual(top + ah + bottom, 1080)

    def test_letterbox_dims_720p_239(self) -> None:
        w, ah, top, bottom = letterbox_dims(1280, 720, 2.39)
        self.assertEqual(ah, 536)  # 1280/2.39 = 535.6 -> làm tròn chẵn 536
        self.assertEqual(top + ah + bottom, 720)

    def test_disabled_aspect_returns_full_frame(self) -> None:
        self.assertEqual(letterbox_dims(1920, 1080, 0), (1920, 1080, 0, 0))


class TestA3FinishingFilterChain(unittest.TestCase):
    def test_chain_has_letterbox_grade_grain_and_black_bars_last(self) -> None:
        vf = build_cinematic_finishing_vf(1920, 1080, aspect=2.39, grain=6, grade=True, fps=24)
        self.assertIn("scale=1920:802:force_original_aspect_ratio=increase", vf)
        self.assertIn("crop=1920:802:", vf)
        self.assertIn("eq=contrast=", vf)
        self.assertIn("noise=alls=6:allf=t+u", vf)
        self.assertIn("pad=1920:1080:0:139:color=black", vf)
        self.assertIn("fps=24", vf)
        self.assertTrue(vf.endswith("format=yuv420p"))
        # grain/grade phải chạy TRƯỚC khi đổ thanh đen (thanh đen phải tuyệt đối sạch)
        self.assertLess(vf.index("noise="), vf.index("pad=1920:1080:0:139"))

    def test_no_distortion_scale_uses_aspect_ratio_guard(self) -> None:
        vf = build_cinematic_finishing_vf(1920, 1080, aspect=2.39, grain=0, grade=False)
        self.assertIn("force_original_aspect_ratio=", vf)
        self.assertNotIn("setsar", vf)

    def test_returns_empty_when_all_disabled(self) -> None:
        self.assertEqual(
            build_cinematic_finishing_vf(1920, 1080, aspect=0, grain=0, grade=False), ""
        )

    def test_config_defaults_enable_cinematic_output(self) -> None:
        cfg = ProjectConfig(project_slug="a3_proj")
        self.assertAlmostEqual(float(cfg.output_aspect_ratio), 2.39)
        self.assertGreater(int(cfg.film_grain_strength), 0)
        self.assertTrue(bool(cfg.cinematic_grade))
        # round-trip through dict (config được lưu/tải lại giữa các phiên)
        cfg2 = ProjectConfig.from_dict(cfg.to_dict())
        self.assertAlmostEqual(float(cfg2.output_aspect_ratio), 2.39)
        self.assertEqual(int(cfg2.film_grain_strength), int(cfg.film_grain_strength))


class TestA3RealFfmpegLetterbox(unittest.TestCase):
    def test_real_encode_produces_black_bars_and_keeps_canvas(self) -> None:
        vf = build_cinematic_finishing_vf(640, 360, aspect=2.39, grain=4, grade=True)
        with tempfile.TemporaryDirectory(prefix="mm_a3_") as td:
            tdp = Path(td)
            src = tdp / "src.mp4"
            out = tdp / "out.mp4"
            subprocess.run(
                [
                    FFMPEG_BIN, "-y", "-hide_banner", "-nostdin",
                    "-f", "lavfi", "-i", "testsrc2=size=640x360:rate=24:duration=1",
                    "-pix_fmt", "yuv420p", str(src),
                ],
                capture_output=True, timeout=120,
            )
            self.assertTrue(src.is_file(), "không tạo được clip mẫu")
            proc = subprocess.run(
                [
                    FFMPEG_BIN, "-y", "-hide_banner", "-nostdin",
                    "-i", str(src),
                    "-vf", vf,
                    "-frames:v", "12",
                    str(out),
                ],
                capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=180,
            )
            self.assertEqual(proc.returncode, 0, f"ffmpeg lỗi: {proc.stderr[-800:]}")
            self.assertTrue(out.is_file())
            # Lấy 1 frame PNG ở giây 0.4 để đo pixel
            frame = tdp / "frame.png"
            subprocess.run(
                [
                    FFMPEG_BIN, "-y", "-hide_banner", "-nostdin",
                    "-ss", "0.4", "-i", str(out), "-frames:v", "1", str(frame),
                ],
                capture_output=True, timeout=120,
            )
            from PIL import Image
            import numpy as np

            with Image.open(frame) as im:
                arr = np.asarray(im.convert("RGB"), dtype=np.int16)
            self.assertEqual(arr.shape[0], 360)
            self.assertEqual(arr.shape[1], 640)
            # 640/2.39 = 268 -> bar = (360-268)/2 = 46 px
            top_bar = arr[:40, :, :]
            bottom_bar = arr[-40:, :, :]
            mid = arr[160:200, :, :]
            self.assertLess(int(top_bar.max()), 12, "thanh đen trên phải gần tuyệt đối đen")
            self.assertLess(int(bottom_bar.max()), 12, "thanh đen dưới phải gần tuyệt đối đen")
            self.assertGreater(int(mid.max()), 40, "phần picture ở giữa phải có nội dung")


if __name__ == "__main__":
    unittest.main()
