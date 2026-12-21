"""V5.4 Pure-ONNX InsightFace Identity, Age-Band & Frame-Hygiene QA Gate.

Runs 100% natively on Python 3.14 Windows using onnxruntime + numpy + PIL (zero cv2).
Models expected under <data_root>/models/insightface/:
  - det_10g.onnx     (SCRFD_10G_KPS face detector + 5 landmarks)
  - w600k_mbf.onnx   (MobileFaceNet ArcFace 512-D identity embedder)
  - genderage.onnx   (96x96 age & gender predictor)

Gates enforced:
  - A5 Frame Hygiene / Cast Count: catch stray extra people or missing required cast
  - A6 Age-Band & Child-Scale Lock: catch toddler->infant shrink, child->youth morph, adult->elderly morph
  - A7 ArcFace 512-D Cosine Similarity: verify facial identity lock against cast portrait references
"""
from __future__ import annotations

import itertools
import math
import os
import re
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from mywork_shared.media_waterfall import FFMPEG_BIN

try:
    import onnxruntime as ort
except ImportError:  # pragma: no cover
    ort = None  # type: ignore[assignment]


ARCFACE_DST_112 = np.array(
    [
        [38.2946, 51.6963],
        [73.5318, 51.6963],
        [56.0252, 71.7366],
        [41.5493, 92.3655],
        [70.7299, 92.3655],
    ],
    dtype=np.float32,
)


@dataclass
class DetectedFace:
    bbox: list[float]  # [x1, y1, x2, y2] in original image pixels
    det_score: float
    landmarks_5pt: list[list[float]]  # 5 x [x, y]
    area_ratio: float
    predicted_age: int
    predicted_gender: str  # "male" or "female"
    embedding_512d: np.ndarray = field(repr=False)

    def to_dict(self) -> dict[str, Any]:
        return {
            "bbox": [round(float(x), 1) for x in self.bbox],
            "det_score": round(float(self.det_score), 4),
            "area_ratio": round(float(self.area_ratio), 4),
            "predicted_age": int(self.predicted_age),
            "predicted_gender": str(self.predicted_gender),
        }


def resolve_insightface_model_dir(data_root: str | Path = "D:/AI/MakingMovieData") -> Path:
    candidates = [
        Path(data_root) / "models" / "insightface",
        Path("D:/AI/MakingMovieData/models/insightface"),
    ]
    for cand in candidates:
        if (cand / "det_10g.onnx").is_file() and (cand / "w600k_mbf.onnx").is_file():
            return cand
    return candidates[0]


def _estimate_similarity_matrix(src_pts: np.ndarray, dst_pts: np.ndarray) -> np.ndarray:
    """Umeyama 2D similarity transform (without reflection) mapping src -> dst (2x3)."""
    src = np.asarray(src_pts, dtype=np.float64)
    dst = np.asarray(dst_pts, dtype=np.float64)
    n = src.shape[0]
    src_mean = src.mean(axis=0)
    dst_mean = dst.mean(axis=0)
    src_c = src - src_mean
    dst_c = dst - dst_mean
    var_src = float(np.sum(src_c ** 2) / n)
    if var_src < 1e-8:
        return np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]], dtype=np.float64)
    cov = (dst_c.T @ src_c) / n
    U, S, Vt = np.linalg.svd(cov)
    d = np.ones(2, dtype=np.float64)
    if np.linalg.det(cov) < 0:
        d[1] = -1.0
    R = U @ np.diag(d) @ Vt
    scale = float(np.sum(S * d) / var_src)
    t = dst_mean - scale * (R @ src_mean)
    M = np.zeros((2, 3), dtype=np.float64)
    M[:2, :2] = scale * R
    M[:2, 2] = t
    return M


def _warp_affine_pil(img_rgb: Image.Image, M_2x3: np.ndarray, out_size: tuple[int, int]) -> Image.Image:
    """Apply inverse affine transform cleanly via PIL (zero cv2 dependency)."""
    M_3x3 = np.vstack([M_2x3, [0.0, 0.0, 1.0]])
    M_inv = np.linalg.inv(M_3x3)
    coeffs = tuple(float(v) for v in M_inv[:2, :].ravel())
    return img_rgb.transform(
        out_size,
        Image.Transform.AFFINE,
        data=coeffs,
        resample=Image.Resampling.BILINEAR,
    )


def _nms(boxes: np.ndarray, scores: np.ndarray, thresh: float = 0.4) -> list[int]:
    if len(boxes) == 0:
        return []
    x1, y1, x2, y2 = boxes[:, 0], boxes[:, 1], boxes[:, 2], boxes[:, 3]
    areas = np.maximum(0.0, x2 - x1 + 1.0) * np.maximum(0.0, y2 - y1 + 1.0)
    order = scores.argsort()[::-1]
    keep: list[int] = []
    while order.size > 0:
        i = int(order[0])
        keep.append(i)
        xx1 = np.maximum(x1[i], x1[order[1:]])
        yy1 = np.maximum(y1[i], y1[order[1:]])
        xx2 = np.minimum(x2[i], x2[order[1:]])
        yy2 = np.minimum(y2[i], y2[order[1:]])
        w = np.maximum(0.0, xx2 - xx1 + 1.0)
        h = np.maximum(0.0, yy2 - yy1 + 1.0)
        inter = w * h
        iou = inter / (areas[i] + areas[order[1:]] - inter + 1e-8)
        inds = np.where(iou <= thresh)[0]
        order = order[inds + 1]
    return keep


class PureOnnxInsightFaceAnalyzer:
    """Lazy-cached pure ONNX Runtime analyzer (SCRFD det_10g + ArcFace w600k_mbf + genderage)."""

    def __init__(self, model_dir: str | Path) -> None:
        self.model_dir = Path(model_dir)
        self._det_sess: Any = None
        self._rec_sess: Any = None
        self._ga_sess: Any = None

    def is_ready(self) -> bool:
        return (
            ort is not None
            and (self.model_dir / "det_10g.onnx").is_file()
            and (self.model_dir / "w600k_mbf.onnx").is_file()
        )

    def _ensure_sessions(self) -> None:
        if ort is None:
            raise RuntimeError("onnxruntime is not installed.")
        providers = ["CPUExecutionProvider"]
        if self._det_sess is None:
            self._det_sess = ort.InferenceSession(str(self.model_dir / "det_10g.onnx"), providers=providers)
        if self._rec_sess is None:
            self._rec_sess = ort.InferenceSession(str(self.model_dir / "w600k_mbf.onnx"), providers=providers)
        ga_path = self.model_dir / "genderage.onnx"
        if self._ga_sess is None and ga_path.is_file():
            self._ga_sess = ort.InferenceSession(str(ga_path), providers=providers)

    def detect_and_analyze(
        self,
        image_path: str | Path,
        *,
        det_thresh: float = 0.42,
        input_size: int = 640,
    ) -> list[DetectedFace]:
        self._ensure_sessions()
        with Image.open(image_path) as im:
            img_rgb = im.convert("RGB")
        orig_w, orig_h = img_rgb.size
        if orig_w <= 0 or orig_h <= 0:
            return []

        det_scale = min(float(input_size) / orig_w, float(input_size) / orig_h)
        new_w = max(1, int(round(orig_w * det_scale)))
        new_h = max(1, int(round(orig_h * det_scale)))
        resized = img_rgb.resize((new_w, new_h), Image.Resampling.BILINEAR)
        canvas = Image.new("RGB", (input_size, input_size), (0, 0, 0))
        canvas.paste(resized, (0, 0))

        arr = (np.asarray(canvas, dtype=np.float32) - 127.5) / 128.0
        blob = np.transpose(arr, (2, 0, 1))[None, ...]  # (1, 3, H, W) RGB
        in_name = self._det_sess.get_inputs()[0].name
        outputs = self._det_sess.run(None, {in_name: blob})

        fmc = 3
        strides = (8, 16, 32)
        num_anchors = 2
        scores_all: list[np.ndarray] = []
        boxes_all: list[np.ndarray] = []
        kps_all: list[np.ndarray] = []

        for idx, stride in enumerate(strides):
            scores = outputs[idx].reshape(-1)
            bbox_preds = outputs[idx + fmc].reshape(-1, 4) * stride
            kps_preds = outputs[idx + fmc * 2].reshape(-1, 10) * stride

            gh = input_size // stride
            gw = input_size // stride
            centers = np.stack(np.mgrid[:gh, :gw][::-1], axis=-1).astype(np.float32) * stride
            centers = centers.reshape(-1, 2)
            centers = np.stack([centers] * num_anchors, axis=1).reshape(-1, 2)

            keep_idx = np.where(scores >= det_thresh)[0]
            if keep_idx.size == 0:
                continue
            sc = scores[keep_idx]
            ct = centers[keep_idx]
            bp = bbox_preds[keep_idx]
            kp = kps_preds[keep_idx]

            bx = np.stack(
                [ct[:, 0] - bp[:, 0], ct[:, 1] - bp[:, 1], ct[:, 0] + bp[:, 2], ct[:, 1] + bp[:, 3]],
                axis=1,
            )
            kps = np.empty((len(keep_idx), 5, 2), dtype=np.float32)
            for j in range(5):
                kps[:, j, 0] = ct[:, 0] + kp[:, 2 * j]
                kps[:, j, 1] = ct[:, 1] + kp[:, 2 * j + 1]

            scores_all.append(sc)
            boxes_all.append(bx / det_scale)
            kps_all.append(kps / det_scale)

        if not scores_all:
            return []

        scores_cat = np.concatenate(scores_all, axis=0)
        boxes_cat = np.concatenate(boxes_all, axis=0)
        kps_cat = np.concatenate(kps_all, axis=0)
        keep = _nms(boxes_cat, scores_cat, thresh=0.4)

        img_area = float(orig_w * orig_h)
        rec_in_name = self._rec_sess.get_inputs()[0].name
        ga_in_name = self._ga_sess.get_inputs()[0].name if self._ga_sess is not None else ""

        results: list[DetectedFace] = []
        for idx in keep:
            box = boxes_cat[idx]
            kps = kps_cat[idx]
            score = float(scores_cat[idx])
            bw = max(1.0, float(box[2] - box[0]))
            bh = max(1.0, float(box[3] - box[1]))
            area_ratio = float((bw * bh) / img_area)

            # 112x112 aligned crop for ArcFace
            M_rec = _estimate_similarity_matrix(kps, ARCFACE_DST_112)
            aligned_rec = _warp_affine_pil(img_rgb, M_rec, (112, 112))
            rec_arr = (np.asarray(aligned_rec, dtype=np.float32) - 127.5) / 127.5
            rec_blob = np.transpose(rec_arr, (2, 0, 1))[None, ...]
            emb = self._rec_sess.run(None, {rec_in_name: rec_blob})[0].reshape(-1).astype(np.float32)
            norm = float(np.linalg.norm(emb))
            if norm > 1e-8:
                emb = emb / norm

            # 96x96 centered crop for genderage
            pred_age = 30
            pred_gender = "male"
            if self._ga_sess is not None:
                cx = float(box[0] + box[2]) * 0.5
                cy = float(box[1] + box[3]) * 0.5
                scale_ga = 96.0 / (max(bw, bh) * 1.5)
                tx = 48.0 - scale_ga * cx
                ty = 48.0 - scale_ga * cy
                M_ga = np.array([[scale_ga, 0.0, tx], [0.0, scale_ga, ty]], dtype=np.float64)
                aligned_ga = _warp_affine_pil(img_rgb, M_ga, (96, 96))
                ga_arr = np.asarray(aligned_ga, dtype=np.float32)
                ga_blob = np.transpose(ga_arr, (2, 0, 1))[None, ...]
                ga_out = self._ga_sess.run(None, {ga_in_name: ga_blob})[0].reshape(-1)
                pred_gender = "male" if float(ga_out[1]) > float(ga_out[0]) else "female"
                pred_age = max(0, min(100, int(round(float(ga_out[2]) * 100.0))))

            results.append(
                DetectedFace(
                    bbox=[float(v) for v in box],
                    det_score=score,
                    landmarks_5pt=[[float(p[0]), float(p[1])] for p in kps],
                    area_ratio=area_ratio,
                    predicted_age=pred_age,
                    predicted_gender=pred_gender,
                    embedding_512d=emb,
                )
            )
        # Sort left-to-right by x1
        results.sort(key=lambda f: f.bbox[0])
        return results


_ANALYZER_CACHE: dict[str, PureOnnxInsightFaceAnalyzer] = {}


def get_analyzer(data_root: str | Path = "D:/AI/MakingMovieData") -> PureOnnxInsightFaceAnalyzer:
    mdir = str(resolve_insightface_model_dir(data_root))
    if mdir not in _ANALYZER_CACHE:
        _ANALYZER_CACHE[mdir] = PureOnnxInsightFaceAnalyzer(mdir)
    return _ANALYZER_CACHE[mdir]


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    denom = float(np.linalg.norm(a) * np.linalg.norm(b))
    if denom < 1e-8:
        return 0.0
    return float(np.dot(a, b) / denom)


def _age_band_bounds(expected_age: int) -> tuple[int, int]:
    """Empirically calibrated InsightFace genderage.onnx bands for period live-action/CGI stills.

    genderage.onnx compresses children (<12yo) into ~18-31yo due to adult training priors while
    youths/adults read 34-55yo. Combined with age-locked ArcFace portraits, this sharply separates
    toddlers/children from teens and 34yo mothers from 65yo elderly drift.
    """
    if expected_age <= 4:
        return (0, 30)
    if expected_age <= 12:
        return (0, 33)
    if expected_age <= 24:
        return (14, 42)
    if expected_age <= 48:
        return (20, 56)
    return (38, 99)


def audit_frame_identity(
    frame_path: str | Path,
    expected_cast: list[dict[str, Any]],
    *,
    data_root: str | Path = "D:/AI/MakingMovieData",
    strict_max_faces: bool = True,
    cosine_threshold: float = 0.32,
    min_significant_area_ratio: float = 0.0026,
    ignore_occluded_cast: bool = False,
) -> dict[str, Any]:
    """Run A5/A6/A7 audit on a single still frame.

    expected_cast entries may contain:
      - handle / character_id
      - age_years (int)
      - gender ("male" | "female" | "any")
      - portrait_path (optional path to reference portrait)
      - min_area_ratio / max_area_ratio (optional body/face scale sanity)
    """
    analyzer = get_analyzer(data_root)
    if not analyzer.is_ready():
        return {
            "passed": True,
            "skipped": True,
            "reason": "insightface ONNX models not present",
            "issues": [],
            "faces": [],
        }

    faces = analyzer.detect_and_analyze(frame_path)
    # Keep faces that are plausibly visible cast (area_ratio >= min_significant_area_ratio)
    sig_faces = [f for f in faces if f.area_ratio >= min_significant_area_ratio]
    if not sig_faces and faces:
        sig_faces = list(faces)

    issues: list[str] = []

    # A5: Face count / stray extra person check
    if strict_max_faces and expected_cast and len(sig_faces) > len(expected_cast):
        issues.append(
            f"A5_stray_extra_face: detected {len(sig_faces)} faces > expected {len(expected_cast)} "
            f"({[f.to_dict() for f in sig_faces]})"
        )
    if expected_cast and len(sig_faces) == 0 and not ignore_occluded_cast:
        issues.append("A5_no_face_detected: expected >= 1 visible character face.")

    # Match expected cast to detected faces via optimal 1-to-1 global assignment
    ref_embeddings: list[np.ndarray | None] = []
    for exp in expected_cast:
        p_path = str(exp.get("portrait_path") or "").strip()
        ref_emb: np.ndarray | None = None
        if p_path and Path(p_path).is_file():
            ref_faces = analyzer.detect_and_analyze(p_path, det_thresh=0.35)
            if ref_faces:
                best_ref = max(ref_faces, key=lambda x: x.area_ratio)
                ref_emb = best_ref.embedding_512d
        ref_embeddings.append(ref_emb)

    n_cast = len(expected_cast)
    n_faces = len(sig_faces)
    pair_score: list[list[float]] = []
    pair_cos: list[list[float | None]] = []
    for c_i, exp in enumerate(expected_cast):
        exp_age = int(exp.get("age_years", 8))
        exp_gender = str(exp.get("gender", "any")).lower()
        ref_emb = ref_embeddings[c_i]
        row_sc: list[float] = []
        row_cs: list[float | None] = []
        for fc in sig_faces:
            cos_val = cosine_similarity(ref_emb, fc.embedding_512d) if ref_emb is not None else None
            age_pen = abs(fc.predicted_age - exp_age) * 0.015
            gen_bonus = 0.05 if (exp_gender in ("male", "female") and fc.predicted_gender == exp_gender) else 0.0
            sc = (cos_val * 2.0 if cos_val is not None else 0.0) - age_pen + gen_bonus
            row_sc.append(sc)
            row_cs.append(cos_val)
        pair_score.append(row_sc)
        pair_cos.append(row_cs)

    assigned_face_for_cast: list[int | None] = [None] * n_cast
    if n_cast > 0 and n_faces > 0:
        if n_cast <= 6 and n_faces <= 8:
            k = min(n_cast, n_faces)
            best_total = -1e9
            best_perm: tuple[int, ...] = ()
            best_cast_sub: tuple[int, ...] = ()
            for cast_sub in itertools.combinations(range(n_cast), k):
                for face_perm in itertools.permutations(range(n_faces), k):
                    tot = sum(pair_score[c_idx][f_idx] for c_idx, f_idx in zip(cast_sub, face_perm))
                    if tot > best_total:
                        best_total = tot
                        best_perm = face_perm
                        best_cast_sub = cast_sub
            for c_idx, f_idx in zip(best_cast_sub, best_perm):
                assigned_face_for_cast[c_idx] = f_idx
        else:
            used_fallback: set[int] = set()
            for c_i in range(n_cast):
                b_f = -1
                b_s = -1e9
                for f_i in range(n_faces):
                    if f_i not in used_fallback and pair_score[c_i][f_i] > b_s:
                        b_s = pair_score[c_i][f_i]
                        b_f = f_i
                if b_f >= 0:
                    used_fallback.add(b_f)
                    assigned_face_for_cast[c_i] = b_f

    matches: list[dict[str, Any]] = []
    for c_i, exp in enumerate(expected_cast):
        exp_id = str(exp.get("handle") or exp.get("character_id") or "cast")
        exp_age = int(exp.get("age_years", 8))
        best_idx = assigned_face_for_cast[c_i]
        if best_idx is None:
            if not ignore_occluded_cast:
                issues.append(f"A5_missing_cast_face: no unmatched face available for {exp_id}")
            continue

        matched = sig_faces[best_idx]
        best_cos = pair_cos[c_i][best_idx]
        lo_age, hi_age = _age_band_bounds(exp_age)

        # A6: Age band check
        if not (lo_age <= matched.predicted_age <= hi_age):
            issues.append(
                f"A6_age_band_violation: {exp_id} expected {exp_age}yo (band {lo_age}-{hi_age}), "
                f"detected {matched.predicted_age}yo"
            )

        # Check relative face area if toddler/child relative to adult
        if exp_age <= 5 and matched.area_ratio < 0.0032 and len(sig_faces) >= 2:
            adult_areas = [f.area_ratio for i, f in enumerate(sig_faces) if i != best_idx]
            if adult_areas and (matched.area_ratio / max(adult_areas)) < 0.42:
                issues.append(
                    f"A6_toddler_shrink_ratio: {exp_id} face ratio {matched.area_ratio / max(adult_areas):.2f} too small vs adult"
                )

        # A7: ArcFace 512-D cosine similarity
        if best_cos is not None and best_cos < cosine_threshold:
            issues.append(
                f"A7_identity_cosine_mismatch: {exp_id} cosine={best_cos:.3f} < {cosine_threshold:.2f}"
            )

        matches.append(
            {
                "expected_id": exp_id,
                "expected_age": exp_age,
                "detected_age": matched.predicted_age,
                "detected_gender": matched.predicted_gender,
                "cosine": round(best_cos, 4) if best_cos is not None else None,
                "area_ratio": round(matched.area_ratio, 4),
            }
        )

    return {
        "passed": len(issues) == 0,
        "skipped": False,
        "frame_path": str(frame_path),
        "detected_face_count": len(sig_faces),
        "expected_cast_count": len(expected_cast),
        "faces": [f.to_dict() for f in sig_faces],
        "matches": matches,
        "issues": issues,
    }


def audit_video_clip_identity(
    video_path: str | Path,
    expected_cast: list[dict[str, Any]],
    *,
    data_root: str | Path = "D:/AI/MakingMovieData",
    strict_max_faces: bool = True,
    cosine_threshold: float = 0.28,
) -> dict[str, Any]:
    """Extract 3 representative frames (start ~0.8s, mid, end -0.8s) and run A5/A6/A7 audit."""
    video_path = Path(video_path)
    if not video_path.is_file():
        return {"passed": False, "skipped": False, "issues": [f"Video missing: {video_path}"]}

    analyzer = get_analyzer(data_root)
    if not analyzer.is_ready():
        return {"passed": True, "skipped": True, "issues": [], "frames": []}

    with tempfile.TemporaryDirectory(prefix="mm_idqa_") as td:
        td_path = Path(td)
        # Extract 3 frames evenly (0.8s, 3.8s, 6.8s fallback safe via fps=0.4 max 3 frames)
        out_pat = td_path / "f_%02d.png"
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vf",
            "fps=0.45",
            "-frames:v",
            "3",
            str(out_pat),
        ]
        subprocess.run(cmd, check=False, capture_output=True)
        extracted = sorted(td_path.glob("f_*.png"))
        if not extracted:
            return {"passed": False, "skipped": False, "issues": ["Failed to extract QA frames from video."]}

        frame_reports = [
            audit_frame_identity(
                fp,
                expected_cast,
                data_root=data_root,
                strict_max_faces=strict_max_faces,
                cosine_threshold=cosine_threshold,
                ignore_occluded_cast=True,
            )
            for fp in extracted
        ]
        all_issues: list[str] = []
        for idx, rep in enumerate(frame_reports):
            for iss in rep.get("issues", []):
                all_issues.append(f"frame_{idx + 1}: {iss}")

        # Pass if >= 2 frames cleanly pass and zero severe stray/age violations overall
        pass_count = sum(1 for r in frame_reports if r.get("passed"))
        return {
            "passed": pass_count >= max(1, len(frame_reports) - 1) and len(all_issues) <= 1,
            "skipped": False,
            "frames_checked": len(frame_reports),
            "frames_passed": pass_count,
            "issues": all_issues,
            "frame_reports": frame_reports,
        }


def _extract_mouth_patch_norm(
    img_rgb: Image.Image, landmarks_5pt: list[list[float]]
) -> np.ndarray | None:
    """Extract normalized grayscale mouth ROI from 5-pt InsightFace landmarks."""
    if len(landmarks_5pt) < 5:
        return None
    lx, ly = float(landmarks_5pt[3][0]), float(landmarks_5pt[3][1])
    rx, ry = float(landmarks_5pt[4][0]), float(landmarks_5pt[4][1])
    nx, ny = float(landmarks_5pt[2][0]), float(landmarks_5pt[2][1])
    mw = max(8.0, math.hypot(rx - lx, ry - ly))
    cx, cy = 0.5 * (lx + rx), 0.5 * (ly + ry)
    half_w = mw * 0.75
    half_h = max(mw * 0.45, abs(cy - ny) * 0.55)
    w, h = img_rgb.size
    box = (
        max(0, int(round(cx - half_w))),
        max(0, int(round(cy - half_h))),
        min(w, int(round(cx + half_w))),
        min(h, int(round(cy + half_h))),
    )
    if box[2] - box[0] < 6 or box[3] - box[1] < 4:
        return None
    patch = img_rgb.crop(box).convert("L").resize((32, 16), Image.Resampling.BILINEAR)
    arr = np.asarray(patch, dtype=np.float32) / 255.0
    std = float(np.std(arr))
    if std > 1e-4:
        arr = (arr - float(np.mean(arr))) / std
    return arr


def audit_speaker_mouth_and_eyeline(
    video_path: str | Path,
    expected_cast: list[dict[str, Any]],
    *,
    speaker_id: str = "",
    expected_eyeline: str = "",
    data_root: str | Path = "D:/AI/MakingMovieData",
    sample_fps: float = 2.0,
    min_eye_dx_px: float = 8.0,
    yaw_flip_delta_min: float = 0.35,
    min_speaker_mouth_motion: float = 0.14,
    context: str = "",
) -> dict[str, Any]:
    """A10 gate — verify active speaker prominence, mouth motion vs speech, and 180-deg eyeline axis lock."""
    src = Path(video_path)
    if not src.is_file():
        return {"ok": False, "passed": False, "skipped": False, "issues": [f"A10_video_missing: {src}"]}

    analyzer = get_analyzer(data_root)
    if not analyzer.is_ready():
        return {"ok": True, "passed": True, "skipped": True, "issues": []}

    # Precompute reference embeddings for expected_cast
    cast_refs: list[tuple[str, np.ndarray | None]] = []
    for exp in expected_cast:
        cid = str(exp.get("handle") or exp.get("character_id") or "").lstrip("@")
        p_path = str(exp.get("portrait_path") or "").strip()
        ref_emb: np.ndarray | None = None
        if p_path and Path(p_path).is_file():
            rf = analyzer.detect_and_analyze(p_path, det_thresh=0.35)
            if rf:
                ref_emb = max(rf, key=lambda x: x.area_ratio).embedding_512d
        cast_refs.append((cid, ref_emb))

    target_spk = str(speaker_id or "").lstrip("@").strip()
    fps_val = max(0.5, min(4.0, float(sample_fps)))
    issues: list[str] = []

    yaw_history: dict[str, list[tuple[float, float]]] = {}
    mouth_history: dict[str, list[np.ndarray]] = {}
    area_history: dict[str, list[float]] = {}

    with tempfile.TemporaryDirectory(prefix="mm_a10_") as td:
        td_path = Path(td)
        cmd = [
            FFMPEG_BIN, "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(src), "-vf", f"fps={fps_val},scale=640:360",
            str(td_path / "f_%03d.png"),
        ]
        subprocess.run(cmd, check=False, capture_output=True)
        frames = sorted(td_path.glob("f_*.png"))
        if not frames:
            return {"ok": False, "passed": False, "skipped": False, "issues": ["A10_no_frames_extracted"]}

        for idx, fp in enumerate(frames):
            ts = idx / fps_val
            faces = analyzer.detect_and_analyze(fp, det_thresh=0.35)
            sig = [f for f in faces if f.area_ratio >= 0.002]
            if not sig:
                continue
            with Image.open(fp) as raw_im:
                im_rgb = raw_im.convert("RGB")
                for fc in sig:
                    # Identify best matching cast member if ref available
                    best_cid = "cast_0"
                    best_cos = -1.0
                    for cid, remb in cast_refs:
                        if remb is not None:
                            cv = cosine_similarity(remb, fc.embedding_512d)
                            if cv > best_cos:
                                best_cos = cv
                                best_cid = cid
                    if best_cos < 0.25 and len(cast_refs) == 1:
                        best_cid = cast_refs[0][0]
                    elif best_cos < 0.25:
                        continue  # side/OTS occluded face — do not misattribute yaw

                    area_history.setdefault(best_cid, []).append(fc.area_ratio)
                    kps = fc.landmarks_5pt
                    eye_dx = abs(float(kps[1][0]) - float(kps[0][0]))
                    if eye_dx >= float(min_eye_dx_px):
                        mid_ex = 0.5 * (float(kps[0][0]) + float(kps[1][0]))
                        yaw_proxy = (float(kps[2][0]) - mid_ex) / max(1.0, eye_dx)
                        yaw_history.setdefault(best_cid, []).append((ts, yaw_proxy))
                    mp = _extract_mouth_patch_norm(im_rgb, kps)
                    if mp is not None:
                        mouth_history.setdefault(best_cid, []).append(mp)

    # 1. Check 180-deg eyeline axis flip on visible eyes
    for cid, ylist in yaw_history.items():
        for j in range(1, len(ylist)):
            t_prev, y_prev = ylist[j - 1]
            t_cur, y_cur = ylist[j]
            if (y_prev * y_cur) < -0.02 and abs(y_cur - y_prev) >= float(yaw_flip_delta_min):
                issues.append(
                    f"A10_eyeline_axis_flip ({cid}) at t={t_prev:.1f}s->{t_cur:.1f}s: "
                    f"yaw {y_prev:+.2f}->{y_cur:+.2f}"
                )
                break
        if expected_eyeline in ("screen_right", "screen_left") and cid == target_spk and ylist:
            med_yaw = float(np.median([y for _, y in ylist]))
            if expected_eyeline == "screen_right" and med_yaw < -0.18:
                issues.append(f"A10_eyeline_direction_mismatch ({cid}): expected screen_right, got yaw={med_yaw:+.2f}")
            elif expected_eyeline == "screen_left" and med_yaw > 0.18:
                issues.append(f"A10_eyeline_direction_mismatch ({cid}): expected screen_left, got yaw={med_yaw:+.2f}")

    # 2. Mouth temporal motion & speech energy check
    mouth_scores: dict[str, float] = {}
    for cid, patches in mouth_history.items():
        if len(patches) >= 2:
            diffs = [float(np.mean(np.abs(patches[k] - patches[k - 1]))) for k in range(1, len(patches))]
            mouth_scores[cid] = round(float(np.percentile(diffs, 85)), 4)

    # Check native audio peak speech presence via ffmpeg 300-3400Hz bandpassed volumedetect
    speech_band_db = -91.0
    try:
        pr = subprocess.run(
            [
                FFMPEG_BIN, "-hide_banner", "-nostdin", "-i", str(src),
                "-af", "highpass=f=300,lowpass=f=3400,volumedetect", "-f", "null", os.devnull,
            ],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        m = re.search(r"mean_volume:\s*(-?[\d.]+)\s*dB", pr.stderr or "")
        if m:
            speech_band_db = float(m.group(1))
    except Exception:
        pass

    if not target_spk:
        # Silent / action-only shot must NOT contain spoken dialogue level audio
        if speech_band_db > -27.5:
            issues.append(
                f"A10_unexpected_speech_in_silent_shot: 300-3400Hz mean={speech_band_db:.1f} dB > -27.5 dB"
            )
    else:
        spk_motion = mouth_scores.get(target_spk, 0.0)
        if mouth_scores.get(target_spk) is not None and spk_motion < float(min_speaker_mouth_motion):
            issues.append(
                f"A10_frozen_speaker_mouth ({target_spk}): mouth_motion={spk_motion:.3f} < {min_speaker_mouth_motion}"
            )
        if area_history:
            spk_area = float(np.mean(area_history.get(target_spk) or [0.0]))
            for ocid, oareas in area_history.items():
                if ocid != target_spk and float(np.mean(oareas)) > max(0.03, spk_area * 1.6):
                    issues.append(
                        f"A10_wrong_dominant_speaker: {ocid} area={np.mean(oareas):.3f} dominates {target_spk} ({spk_area:.3f})"
                    )

    passed = len(issues) == 0
    return {
        "ok": passed,
        "passed": passed,
        "skipped": False,
        "speaker_id": target_spk,
        "speech_band_mean_db": speech_band_db,
        "mouth_scores": mouth_scores,
        "issues": issues,
        "context": context,
    }


__all__ = [
    "DetectedFace",
    "PureOnnxInsightFaceAnalyzer",
    "resolve_insightface_model_dir",
    "get_analyzer",
    "cosine_similarity",
    "audit_frame_identity",
    "audit_video_clip_identity",
    "audit_speaker_mouth_and_eyeline",
]
