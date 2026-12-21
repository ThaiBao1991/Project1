"""A2 — khóa identity: retry prompt không được gỡ mô tả mặt/tuổi + face QA opt-in."""

from __future__ import annotations

import unittest
from pathlib import Path
from types import SimpleNamespace

from making_movie.models import SceneSpec, ShotSpec, ShotType
from making_movie.video_motion_router import _identity_lock_clause
from making_movie.visual_qa_gate import check_face_identity, compute_face_embedding


class _FakeCharProfile:
    def __init__(self, name: str, dna: str) -> None:
        self.name = name
        self._dna = dna

    def visual_dna_prompt(self, wardrobe_id: str = "") -> str:
        return self._dna


def _fake_bible() -> SimpleNamespace:
    return SimpleNamespace(
        characters={
            "giong": _FakeCharProfile(
                "Gióng",
                "10-year-old Vietnamese boy, round face, black bowl-cut hair, dark brown eyes",
            ),
            "me_giong": _FakeCharProfile(
                "Bà Đỗ", "30-year-old Vietnamese woman, gaunt face, black hair in bun"
            ),
        }
    )


class TestA2IdentityLockClause(unittest.TestCase):
    def test_clause_contains_character_dna_and_lock_language(self) -> None:
        shot = ShotSpec(
            shot_id="sc_shot_01",
            scene_id="sc_01",
            shot_type=ShotType.DIALOGUE_SPEAKING.value,
            characters_present=["giong", "me_giong"],
        )
        scene = SceneSpec(scene_id="sc_01", characters_present=["giong", "me_giong"])
        clause = _identity_lock_clause(shot, scene, _fake_bible())
        self.assertIn("Gióng", clause)
        self.assertIn("bowl-cut hair", clause)
        self.assertIn("Bà Đỗ", clause)
        self.assertIn("No facial redesign", clause)
        self.assertIn("passport", clause.lower())

    def test_clause_empty_without_bible_or_characters(self) -> None:
        shot = ShotSpec(shot_id="s", scene_id="sc")
        self.assertEqual(_identity_lock_clause(shot, None, None), "")
        self.assertEqual(_identity_lock_clause(shot, None, SimpleNamespace(characters={})), "")

    def test_retry_block_in_router_appends_identity_lock(self) -> None:
        """Retry prompt (policy-neutralized + minimal kinematic) phải gắn id_lock."""
        root = Path(__file__).resolve().parents[1]
        src = (root / "making_movie" / "video_motion_router.py").read_text(encoding="utf-8")
        self.assertIn("id_lock = _identity_lock_clause(shot, scene, bible)", src)
        self.assertIn("safe_delta = f\"{safe_delta}{id_lock}\"", src)
        self.assertIn('+ id_lock', src)


class TestA2FaceIdentityOptIn(unittest.TestCase):
    def test_check_face_identity_skips_without_model(self) -> None:
        res = check_face_identity("nonexistent.mp4", face_onnx_path=None)
        self.assertEqual(res["status"], "skipped")
        self.assertEqual(res["detail"], "face_onnx_missing")
        self.assertTrue(res["ok"])

    def test_check_face_identity_skips_when_model_file_missing(self) -> None:
        res = check_face_identity(
            "nonexistent.mp4",
            reference_images=["ref.png"],
            face_onnx_path="does/not/exist/arcface.onnx",
        )
        self.assertEqual(res["status"], "skipped")
        self.assertIn(res["detail"], {"onnxruntime_or_model_unavailable", "face_onnx_missing"})

    def test_compute_face_embedding_returns_none_without_model(self) -> None:
        self.assertIsNone(compute_face_embedding("missing.onnx", "missing.png"))


if __name__ == "__main__":
    unittest.main()
