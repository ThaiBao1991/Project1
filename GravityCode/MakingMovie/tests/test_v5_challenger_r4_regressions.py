"""Challenger Shard 2 (R4-R5) regression tests for reproducible boundary/stress bugs."""

from __future__ import annotations

import subprocess
import tempfile
import time
import unittest
from pathlib import Path

import numpy as np
from PIL import Image
from mywork_shared.media_waterfall import FFMPEG_BIN

from making_movie import (
    quota_bridge,
    render_pipeline,
    subtitle_engine,
    visual_qa_gate,
)
from making_movie.models import CharacterProfile, VoiceRole


def _make_noisy_1080p_mp4(
    out_mp4: Path,
    *,
    width: int = 1920,
    height: int = 1080,
    fps: int = 12,
    duration_sec: float = 0.5,
) -> Path:
    rng = np.random.default_rng(42)
    n_frames = max(4, int(round(duration_sec * fps)))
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
    )
    assert proc.stdin is not None
    try:
        for _ in range(n_frames):
            frame = rng.integers(0, 256, size=(height, width, 3), dtype=np.uint8)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        stderr = proc.stderr.read() if proc.stderr else b""
        rc = proc.wait(timeout=60)
        if rc != 0:
            raise RuntimeError(
                f"FFmpeg noisy clip failed: {stderr.decode('utf-8', 'replace')}"
            )
    finally:
        if proc.stdout is not None:
            proc.stdout.close()
        if proc.stderr is not None:
            proc.stderr.close()
        if proc.poll() is None:
            proc.kill()
    return out_mp4


class TestV5ChallengerR4Regressions(unittest.TestCase):
    def test_contact_sheet_png_strictly_respects_max_bytes_on_noisy_1080p(self) -> None:
        """build_3frame_contact_sheet must enforce <= max_bytes for PNG as well as JPEG."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            noisy_mp4 = _make_noisy_1080p_mp4(tmp / "noisy_1080p.mp4")

            jpg_out = visual_qa_gate.build_3frame_contact_sheet(
                noisy_mp4, tmp / "sheet.jpg", max_bytes=64 * 1024
            )
            self.assertLessEqual(jpg_out.stat().st_size, 64 * 1024)

            png_out = visual_qa_gate.build_3frame_contact_sheet(
                noisy_mp4, tmp / "sheet.png", max_bytes=64 * 1024
            )
            self.assertLessEqual(
                png_out.stat().st_size,
                64 * 1024,
                f"PNG contact sheet exceeded max_bytes: {png_out.stat().st_size} > {64 * 1024}",
            )

    def test_ripple_from_shot_no_scene_prefix_silent_shot_preserves_earlier_cues(self) -> None:
        """ripple_from_shot on a cue-less shot_id without scene_ prefix must not shift earlier scenes/shots."""
        cues = [
            {
                "scene_id": "scene_001",
                "shot_id": "shot_001",
                "scene_index": 1,
                "start": 0.0,
                "end": 1.0,
                "text": "Earlier cue 1",
            },
            {
                "scene_id": "scene_001",
                "shot_id": "shot_002",
                "scene_index": 1,
                "start": 1.0,
                "end": 2.0,
                "text": "Earlier cue 2",
            },
            # shot_003 has zero dialogue cues
            {
                "scene_id": "scene_002",
                "shot_id": "shot_004",
                "scene_index": 2,
                "start": 3.0,
                "end": 4.0,
                "text": "Downstream cue",
            },
        ]
        rippled = subtitle_engine.ripple_from_shot(cues, "shot_003", 500)
        self.assertEqual(rippled[0]["start"], 0.0)
        self.assertEqual(rippled[0]["end"], 1.0)
        self.assertEqual(rippled[1]["start"], 1.0)
        self.assertEqual(rippled[1]["end"], 2.0)
        self.assertAlmostEqual(rippled[2]["start"], 3.5, places=4)
        self.assertAlmostEqual(rippled[2]["end"], 4.5, places=4)

    def test_lru_512kb_stress_and_protected_paths(self) -> None:
        """WardrobeAssetLibrary, LocationEpochLibrary (512KB), and manage_normalized_shots_lru protected paths."""
        with tempfile.TemporaryDirectory() as td:
            proj = Path(td) / "lru_stress"
            proj.mkdir(parents=True, exist_ok=True)
            rng = np.random.default_rng(99)

            port = proj / "portrait.png"
            Image.fromarray(
                rng.integers(0, 256, (512, 512, 3), dtype=np.uint8), "RGB"
            ).save(port)
            prof = CharacterProfile(
                char_id="hero",
                name="Hero",
                voice_role=VoiceRole.MALE_LEAD.value,
                portrait_path=str(port),
                identity_portrait_path=str(port),
            )

            w_cap = 512 * 1024
            w_lib = quota_bridge.WardrobeAssetLibrary(proj, max_bytes=w_cap)
            w_paths = []
            for i in range(5):
                p = w_lib.get_or_build_passport(
                    prof,
                    age_stage="young",
                    wardrobe_state_id=f"robe_{i}",
                    physical_state_sig="intact",
                    persist=True,
                )
                self.assertIsNotNone(p)
                w_paths.append(p)
                time.sleep(0.02)
            self.assertLessEqual(
                sum(f.stat().st_size for f in w_lib.wardrobes_dir.glob("*.png")),
                w_cap,
            )
            self.assertTrue(w_paths[-1].exists())
            self.assertFalse(w_paths[0].exists())

            l_cap = 512 * 1024
            l_lib = quota_bridge.LocationEpochLibrary(proj, max_bytes=l_cap)
            l_paths = []
            for i in range(5):
                src = proj / f"loc_{i}.png"
                Image.fromarray(
                    rng.integers(0, 256, (720, 1280, 3), dtype=np.uint8), "RGB"
                ).save(src)
                ep = l_lib.register_epoch_anchor(
                    "sect_hall", f"epoch_{i:02d}", src, max_file_bytes=200 * 1024
                )
                self.assertIsNotNone(ep)
                l_paths.append(ep)
                time.sleep(0.02)
            self.assertLessEqual(
                sum(f.stat().st_size for f in l_lib.epochs_dir.glob("*.webp")),
                l_cap,
            )
            self.assertTrue(l_paths[-1].exists())
            self.assertFalse(l_paths[0].exists())

            ep1_norm = proj / "episodes" / "ep_001" / "normalized_shots"
            ep2_norm = proj / "episodes" / "ep_002" / "normalized_shots"
            ep1_norm.mkdir(parents=True)
            ep2_norm.mkdir(parents=True)
            norm_files = []
            for i in range(8):
                fp = (ep1_norm if i < 4 else ep2_norm) / f"shot_{i:02d}.mp4"
                fp.write_bytes(bytes([65 + i]) * 1024)
                norm_files.append(fp)
                time.sleep(0.015)
            evicted = render_pipeline.manage_normalized_shots_lru(
                proj, max_bytes=4096, protected_paths={norm_files[0], norm_files[1]}
            )
            self.assertTrue(norm_files[0].exists())
            self.assertTrue(norm_files[1].exists())
            self.assertIn(norm_files[2].resolve(), {p.resolve() for p in evicted})
            self.assertLessEqual(
                sum(f.stat().st_size for f in norm_files if f.exists()), 4096
            )


if __name__ == "__main__":
    unittest.main()
