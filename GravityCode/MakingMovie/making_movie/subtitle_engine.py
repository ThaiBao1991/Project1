"""SRT & ASS subtitle cue builder, styling, and Windows FFmpeg filter path escaping."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Self

from making_movie.models import SceneSpec, SubtitleStyleName


MAX_CHARS_PER_LINE: int = 44
MAX_LINES_PER_CUE: int = 2

SUBTITLE_STYLES: dict[str, dict[str, Any]] = {
    SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value: {
        "Fontname": "Arial",
        "Bold": -1,
        "PrimaryColour": "&H00FFFFFF",
        "SecondaryColour": "&H0089B4FA",
        "OutlineColour": "&H0011111B",
        "BackColour": "&H90000000",
        "BorderStyle": 1,
        "Outline": 4.0,
        "Shadow": 2.0,
        "Alignment": 2,
        "uppercase": True,
    },
    SubtitleStyleName.ROMANCE_WHITE_BOX.value: {
        "Fontname": "Arial",
        "Bold": 0,
        "PrimaryColour": "&H001E1E2E",
        "SecondaryColour": "&H0089B4FA",
        "OutlineColour": "&H00FFFFFF",
        "BackColour": "&H10FFFFFF",
        "BorderStyle": 3,
        "Outline": 10.0,
        "Shadow": 0.0,
        "Alignment": 2,
        "uppercase": False,
    },
    SubtitleStyleName.CINEMA_CLASSIC.value: {
        "Fontname": "Arial",
        "Bold": -1,
        "PrimaryColour": "&H00FFFFFF",
        "SecondaryColour": "&H0089B4FA",
        "OutlineColour": "&H00000000",
        "BackColour": "&H90000000",
        "BorderStyle": 1,
        "Outline": 4.0,
        "Shadow": 2.0,
        "Alignment": 2,
        "uppercase": False,
    },
}

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?;。！？；])\s+")

# Common Vietnamese 2-syllable compounds that should stay on the same subtitle line whenever possible
_VI_COMPOUND_PAIRS: frozenset[tuple[str, str]] = frozenset(
    {
        ("mái", "tranh"),
        ("bếp", "lửa"),
        ("cơm", "trắng"),
        ("khoai", "nóng"),
        ("khoai", "sắn"),
        ("chum", "nước"),
        ("gáo", "dừa"),
        ("rửa", "tay"),
        ("bàn", "tay"),
        ("ánh", "mắt"),
        ("nụ", "cười"),
        ("cánh", "đồng"),
        ("đồng", "ruộng"),
        ("đồng", "lúa"),
        ("bờ", "ruộng"),
        ("bờ", "đê"),
        ("gốc", "đa"),
        ("cây", "đa"),
        ("sông", "đuống"),
        ("phù", "đổng"),
        ("dân", "làng"),
        ("dân", "chúng"),
        ("bà", "con"),
        ("mẹ", "con"),
        ("anh", "em"),
        ("bạn", "thân"),
        ("ngựa", "lửa"),
        ("chiến", "trường"),
        ("chiến", "tranh"),
        ("quân", "giặc"),
        ("triều", "đình"),
        ("yên", "bình"),
        ("thanh", "bình"),
        ("hạt", "cơm"),
        ("bát", "cơm"),
        ("bát", "cháo"),
        ("vạt", "áo"),
        ("áo", "nâu"),
        ("nhớ", "mặt"),
    }
)


def _strip_punct_lower(tok: str) -> str:
    return tok.strip(" ,.;:!?…\"'()[]{}-—").lower()


def _wrap_text_lines(text: str, max_chars: int = MAX_CHARS_PER_LINE) -> list[str]:
    """Wrap text into balanced lines of <= max_chars with zero single-word orphan lines.

    Uses dynamic programming to:
      1. Minimize total line count first,
      2. Balance line widths (~50/50 on 2-line cues),
      3. Prefer natural clause punctuation boundaries (`,`, `;`, `:`, `...`),
      4. Protect Vietnamese disyllabic compound words, and
      5. Forbid 1-word orphan lines (`...\nmặt,`, `...\nnhé!`) whenever >= 2 words fit per line.
    Long unspaced runs (such as CJK sequences) are split cleanly at character boundaries.
    """
    cleaned = re.sub(r"\s+", " ", (text or "").strip())
    if not cleaned:
        return []
    if len(cleaned) <= max_chars:
        return [cleaned]

    tokens: list[str] = []
    for raw_tok in cleaned.split(" "):
        if len(raw_tok) <= max_chars:
            tokens.append(raw_tok)
        else:
            for i in range(0, len(raw_tok), max_chars):
                tokens.append(raw_tok[i : i + max_chars])

    n = len(tokens)
    if n <= 1:
        return tokens

    # Prefix lengths for O(1) slice character length lookup
    pref: list[int] = [0] * (n + 1)
    for idx, tok in enumerate(tokens):
        pref[idx + 1] = pref[idx] + len(tok)

    def _span_len(i: int, j: int) -> int:
        # tokens[i:j] joined by single spaces
        return (pref[j] - pref[i]) + max(0, j - i - 1)

    total_chars = _span_len(0, n)
    # Determine minimum feasible line count first via greedy lower-bound check
    greedy_lines = 0
    cur_idx = 0
    while cur_idx < n:
        nxt = cur_idx + 1
        while nxt < n and _span_len(cur_idx, nxt + 1) <= max_chars:
            nxt += 1
        greedy_lines += 1
        cur_idx = nxt

    ideal_len = float(total_chars) / float(max(1, greedy_lines))
    inf_cost = (10**9, 10**12)
    # dp[i] = (num_lines_from_i, penalty_score_from_i), next_cut[i] = j
    dp: list[tuple[int, float]] = [inf_cost] * (n + 1)
    next_cut: list[int] = [n] * (n + 1)
    dp[n] = (0, 0.0)

    for i in range(n - 1, -1, -1):
        best_val: tuple[int, float] = inf_cost
        best_j = i + 1
        for j in range(i + 1, n + 1):
            line_len = _span_len(i, j)
            if line_len > max_chars:
                break
            rem_lines, rem_pen = dp[j]
            if rem_lines >= inf_cost[0]:
                continue
            word_count = j - i
            pen = (line_len - ideal_len) ** 2

            # Strongly penalize 1-word orphan lines (especially trailing 1-word lines like "\nmặt," or "\nnhé!")
            if word_count == 1 and n >= 4:
                pen += 25000.0 if j == n else 12000.0
            elif word_count == 2 and j == n and n >= 6 and line_len <= 7:
                pen += 900.0

            if j < n:
                end_tok = tokens[j - 1]
                # Reward natural punctuation/breath breaks
                if end_tok.endswith((",", ";", ":", "...", "…", "?", "!")):
                    pen -= 220.0
                # Penalize splitting inside common Vietnamese 2-syllable compounds
                pair = (_strip_punct_lower(tokens[j - 1]), _strip_punct_lower(tokens[j]))
                if pair in _VI_COMPOUND_PAIRS and not end_tok.endswith((",", ";", ":", ".", "?", "!")):
                    pen += 180.0

            cand = (1 + rem_lines, pen + rem_pen)
            if cand[0] < best_val[0] or (cand[0] == best_val[0] and cand[1] < best_val[1]):
                best_val = cand
                best_j = j
        dp[i] = best_val
        next_cut[i] = best_j

    lines: list[str] = []
    pos = 0
    while pos < n:
        nxt_pos = next_cut[pos]
        if nxt_pos <= pos:
            nxt_pos = pos + 1
        lines.append(" ".join(tokens[pos:nxt_pos]))
        pos = nxt_pos
    return lines


def _split_into_cue_chunks(
    text: str,
    max_chars: int = MAX_CHARS_PER_LINE,
    max_lines: int = MAX_LINES_PER_CUE,
) -> list[str]:
    """Split scene text into display chunks, each <= max_lines x <= max_chars."""
    cleaned = re.sub(r"\s+", " ", (text or "").strip())
    if not cleaned:
        return []

    sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(cleaned) if s.strip()]
    if not sentences:
        sentences = [cleaned]

    chunks: list[str] = []
    for sent in sentences:
        lines = _wrap_text_lines(sent, max_chars=max_chars)
        for i in range(0, len(lines), max_lines):
            block = lines[i : i + max_lines]
            if block:
                chunks.append("\n".join(block))
    return chunks


def build_subtitle_cues(
    scenes: list[SceneSpec],
    scene_durations_exact: list[float],
) -> list[dict[str, Any]]:
    """Build timed subtitle cues proportionally aligned to frame-quantized scene durations."""
    if len(scenes) != len(scene_durations_exact):
        raise ValueError(
            f"scenes ({len(scenes)}) and scene_durations_exact ({len(scene_durations_exact)}) must match in length"
        )

    cues: list[dict[str, Any]] = []
    cursor = 0.0

    for scene, dur_raw in zip(scenes, scene_durations_exact):
        scene_dur = max(0.05, float(dur_raw))
        scene_end = cursor + scene_dur
        raw_text = (scene.subtitle_text or scene.narration_text or "").strip()

        if raw_text:
            chunks = _split_into_cue_chunks(raw_text)
            if chunks:
                weights = [max(1, len(c.replace("\n", ""))) for c in chunks]
                total_w = float(sum(weights))
                sub_cursor = cursor
                for idx, (chunk, w) in enumerate(zip(chunks, weights)):
                    if idx == len(chunks) - 1:
                        sub_end = scene_end
                    else:
                        sub_end = min(scene_end, sub_cursor + scene_dur * (w / total_w))
                    if sub_end <= sub_cursor:
                        sub_end = min(scene_end, sub_cursor + 0.05)
                    cues.append(
                        {
                            "scene_id": scene.scene_id,
                            "scene_index": int(scene.scene_index),
                            "speaker_name": scene.speaker_name,
                            "speaker_role": scene.speaker_role,
                            "start": round(sub_cursor, 4),
                            "end": round(sub_end, 4),
                            "text": chunk,
                        }
                    )
                    sub_cursor = sub_end

        cursor = scene_end

    return cues


@dataclass
class ShotSubtitleCue:
    """Shot-level timed subtitle cue supporting surgical ripple edits."""

    scene_id: str
    shot_id: str
    scene_index: int = 1
    speaker_name: str = ""
    speaker_role: str = ""
    start: float = 0.0
    end: float = 0.0
    text: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "scene_id": str(self.scene_id),
            "shot_id": str(self.shot_id),
            "scene_index": int(self.scene_index),
            "speaker_name": str(self.speaker_name),
            "speaker_role": str(self.speaker_role),
            "start": round(max(0.0, float(self.start)), 4),
            "end": round(max(float(self.start), float(self.end)), 4),
            "text": str(self.text),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        start_val = max(0.0, float(d.get("start") or 0.0))
        end_val = max(start_val, float(d.get("end") or start_val))
        scene_id = str(d.get("scene_id") or "scene_001")
        shot_id = str(d.get("shot_id") or f"{scene_id}_shot_01")
        return cls(
            scene_id=scene_id,
            shot_id=shot_id,
            scene_index=int(d.get("scene_index") or 1),
            speaker_name=str(d.get("speaker_name") or ""),
            speaker_role=str(d.get("speaker_role") or ""),
            start=round(start_val, 4),
            end=round(end_val, 4),
            text=str(d.get("text") or ""),
        )


def build_shot_subtitle_cues(
    scenes: list[SceneSpec],
    scene_durations_exact: list[float],
) -> list[dict[str, Any]]:
    """Build shot-granular timed subtitle cues aligned to frame-quantized scene durations."""
    if len(scenes) != len(scene_durations_exact):
        raise ValueError(
            f"scenes ({len(scenes)}) and scene_durations_exact ({len(scene_durations_exact)}) must match in length"
        )

    cues: list[dict[str, Any]] = []
    cursor = 0.0

    for scene, dur_raw in zip(scenes, scene_durations_exact):
        scene_dur = max(0.05, float(dur_raw))
        scene_end = cursor + scene_dur
        shots = list(getattr(scene, "shots", None) or [])

        if shots:
            raw_shot_durs = [max(0.05, float(getattr(sh, "duration_sec", 0.05) or 0.05)) for sh in shots]
            total_raw_durs = float(sum(raw_shot_durs))
            shot_windows: list[tuple[Any, float, float]] = []
            sh_cursor = cursor
            for s_idx, (sh, s_dur_raw) in enumerate(zip(shots, raw_shot_durs)):
                if s_idx == len(shots) - 1:
                    sh_end = scene_end
                else:
                    sh_end = min(scene_end, sh_cursor + scene_dur * (s_dur_raw / total_raw_durs))
                if sh_end <= sh_cursor:
                    sh_end = min(scene_end, sh_cursor + 0.05)
                shot_windows.append((sh, sh_cursor, sh_end))
                sh_cursor = sh_end

            has_per_shot_text = any(
                str(getattr(sh, "dialogue_text", "") or "").strip() for sh in shots
            )
            if has_per_shot_text:
                for sh, sh_start, sh_end in shot_windows:
                    sh_text = str(getattr(sh, "dialogue_text", "") or "").strip()
                    if not sh_text:
                        continue
                    chunks = _split_into_cue_chunks(sh_text)
                    if not chunks:
                        continue
                    weights = [max(1, len(c.replace("\n", ""))) for c in chunks]
                    total_w = float(sum(weights))
                    sh_dur = max(0.05, sh_end - sh_start)
                    sub_cursor = sh_start
                    for c_idx, (chunk, w) in enumerate(zip(chunks, weights)):
                        if c_idx == len(chunks) - 1:
                            sub_end = sh_end
                        else:
                            sub_end = min(sh_end, sub_cursor + sh_dur * (w / total_w))
                        if sub_end <= sub_cursor:
                            sub_end = min(sh_end, sub_cursor + 0.05)
                        cues.append(
                            ShotSubtitleCue(
                                scene_id=scene.scene_id,
                                shot_id=str(getattr(sh, "shot_id", "") or f"{scene.scene_id}_shot_01"),
                                scene_index=int(scene.scene_index),
                                speaker_name=str(getattr(sh, "speaker_name", "") or scene.speaker_name),
                                speaker_role=str(getattr(sh, "speaker_role", "") or scene.speaker_role),
                                start=round(sub_cursor, 4),
                                end=round(sub_end, 4),
                                text=chunk,
                            ).to_dict()
                        )
                        sub_cursor = sub_end
            else:
                raw_text = (scene.subtitle_text or scene.narration_text or "").strip()
                if raw_text:
                    chunks = _split_into_cue_chunks(raw_text)
                    if chunks:
                        weights = [max(1, len(c.replace("\n", ""))) for c in chunks]
                        total_w = float(sum(weights))
                        sub_cursor = cursor
                        for c_idx, (chunk, w) in enumerate(zip(chunks, weights)):
                            if c_idx == len(chunks) - 1:
                                sub_end = scene_end
                            else:
                                sub_end = min(scene_end, sub_cursor + scene_dur * (w / total_w))
                            if sub_end <= sub_cursor:
                                sub_end = min(scene_end, sub_cursor + 0.05)
                            mid_t = 0.5 * (sub_cursor + sub_end)
                            matched_sh = shot_windows[-1][0]
                            for sh_cand, w0, w1 in shot_windows:
                                if w0 - 1e-6 <= mid_t <= w1 + 1e-6:
                                    matched_sh = sh_cand
                                    break
                            cues.append(
                                ShotSubtitleCue(
                                    scene_id=scene.scene_id,
                                    shot_id=str(
                                        getattr(matched_sh, "shot_id", "")
                                        or f"{scene.scene_id}_shot_01"
                                    ),
                                    scene_index=int(scene.scene_index),
                                    speaker_name=str(
                                        getattr(matched_sh, "speaker_name", "") or scene.speaker_name
                                    ),
                                    speaker_role=str(
                                        getattr(matched_sh, "speaker_role", "") or scene.speaker_role
                                    ),
                                    start=round(sub_cursor, 4),
                                    end=round(sub_end, 4),
                                    text=chunk,
                                ).to_dict()
                            )
                            sub_cursor = sub_end
        else:
            raw_text = (scene.subtitle_text or scene.narration_text or "").strip()
            if raw_text:
                chunks = _split_into_cue_chunks(raw_text)
                if chunks:
                    weights = [max(1, len(c.replace("\n", ""))) for c in chunks]
                    total_w = float(sum(weights))
                    sub_cursor = cursor
                    fallback_shot_id = f"{scene.scene_id}_shot_01"
                    for c_idx, (chunk, w) in enumerate(zip(chunks, weights)):
                        if c_idx == len(chunks) - 1:
                            sub_end = scene_end
                        else:
                            sub_end = min(scene_end, sub_cursor + scene_dur * (w / total_w))
                        if sub_end <= sub_cursor:
                            sub_end = min(scene_end, sub_cursor + 0.05)
                        cues.append(
                            ShotSubtitleCue(
                                scene_id=scene.scene_id,
                                shot_id=fallback_shot_id,
                                scene_index=int(scene.scene_index),
                                speaker_name=scene.speaker_name,
                                speaker_role=scene.speaker_role,
                                start=round(sub_cursor, 4),
                                end=round(sub_end, 4),
                                text=chunk,
                            ).to_dict()
                        )
                        sub_cursor = sub_end

        cursor = scene_end

    return cues


_SHOT_ORDER_RE = re.compile(r"^(?:scene_(\d+)_)?shot_(\d+)$", re.IGNORECASE)


def _parse_shot_order_key(shot_id: str) -> tuple[int | None, int] | None:
    m = _SHOT_ORDER_RE.match(str(shot_id or "").strip())
    if not m:
        return None
    sc_n = int(m.group(1)) if m.group(1) is not None else None
    sh_n = int(m.group(2))
    return (sc_n, sh_n)


def ripple_from_shot(
    cues: list[dict[str, Any]],
    shot_id: str,
    delta_ms: int,
) -> list[dict[str, Any]]:
    """Return a new cue list rippling timings from `shot_id` by `delta_ms` without mutating inputs."""
    target_sid = str(shot_id or "").strip()
    delta_sec = float(delta_ms) / 1000.0
    out: list[dict[str, Any]] = [dict(c) for c in cues]
    if not out or int(delta_ms) == 0:
        return out

    match_indices = [
        idx for idx, cue in enumerate(out) if str(cue.get("shot_id") or "").strip() == target_sid
    ]

    if match_indices:
        first_idx = match_indices[0]
        last_idx = match_indices[-1]
        if len(match_indices) == 1:
            c = out[first_idx]
            st = float(c.get("start", 0.0))
            en = float(c.get("end", st + 0.05))
            c["start"] = round(st, 4)
            c["end"] = round(max(st + 0.05, en + delta_sec), 4)
        else:
            # Multi-cue shot: pin first start, shift final end, and proportionally adjust inner cuts
            first_c = out[first_idx]
            last_c = out[last_idx]
            span_start = float(first_c.get("start", 0.0))
            old_span_end = max(span_start + 0.05 * len(match_indices), float(last_c.get("end", span_start + 0.1)))
            old_span = max(0.05, old_span_end - span_start)
            new_span_end = max(span_start + 0.05 * len(match_indices), old_span_end + delta_sec)
            new_span = new_span_end - span_start
            prev_end = span_start
            for pos, m_idx in enumerate(match_indices):
                c = out[m_idx]
                old_s = float(c.get("start", span_start))
                old_e = float(c.get("end", old_s + 0.05))
                if pos == 0:
                    new_s = span_start
                else:
                    new_s = prev_end
                if pos == len(match_indices) - 1:
                    new_e = new_span_end
                else:
                    frac = max(0.0, min(1.0, (old_e - span_start) / old_span))
                    new_e = max(new_s + 0.05, span_start + new_span * frac)
                c["start"] = round(new_s, 4)
                c["end"] = round(new_e, 4)
                prev_end = new_e

        for idx in range(last_idx + 1, len(out)):
            c = out[idx]
            new_st = max(0.0, float(c.get("start", 0.0)) + delta_sec)
            new_en = max(new_st + 0.05, float(c.get("end", new_st + 0.05)) + delta_sec)
            c["start"] = round(new_st, 4)
            c["end"] = round(new_en, 4)
        return out

    # Fallback when target shot has zero dialogue cues: ripple cues strictly after target shot order
    target_key = _parse_shot_order_key(target_sid)
    if target_key is None:
        return out
    target_sc, target_sh = target_key
    for c in out:
        c_key = _parse_shot_order_key(str(c.get("shot_id") or ""))
        if c_key is None:
            continue
        c_sc, c_sh = c_key
        if target_sc is not None:
            eff_c_sc = c_sc if c_sc is not None else int(c.get("scene_index") or 0)
            is_after = (eff_c_sc, c_sh) > (target_sc, target_sh)
        elif c_sc is None:
            is_after = c_sh > target_sh
        else:
            is_after = (c_sc, c_sh) > (1, target_sh)
        if is_after:
            new_st = max(0.0, float(c.get("start", 0.0)) + delta_sec)
            new_en = max(new_st + 0.05, float(c.get("end", new_st + 0.05)) + delta_sec)
            c["start"] = round(new_st, 4)
            c["end"] = round(new_en, 4)
    return out


def _fmt_srt_time(seconds: float) -> str:
    total_ms = int(round(max(0.0, float(seconds)) * 1000.0))
    ms = total_ms % 1000
    total_sec = total_ms // 1000
    s = total_sec % 60
    total_min = total_sec // 60
    m = total_min % 60
    h = total_min // 60
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _fmt_ass_time(seconds: float) -> str:
    total_cs = int(round(max(0.0, float(seconds)) * 100.0))
    cs = total_cs % 100
    total_sec = total_cs // 100
    s = total_sec % 60
    total_min = total_sec // 60
    m = total_min % 60
    h = total_min // 60
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def validate_subtitle_cues(
    cues: list[dict[str, Any]],
    *,
    min_duration_sec: float = 0.35,
    max_chars_per_cue: int = 90,
    max_chars_per_sec: float = 21.0,
) -> list[str]:
    """A6 — soát chất lượng cue phụ đề: thời lượng, độ dài, tốc độ đọc, chồng lấn.

    Trả danh sách MÔ TẢ vấn đề (rỗng = sạch). Dùng ở QA gate dạng warning —
    không tự sửa cue vì timing do shot duration quyết định.
    """
    issues: list[str] = []
    prev_end = -1e9
    for idx, cue in enumerate(list(cues or [])):
        try:
            start = float(cue.get("start", 0.0))
            end = float(cue.get("end", 0.0))
        except (TypeError, ValueError):
            issues.append(f"cue[{idx}]: start/end không phải số")
            continue
        text = str(cue.get("text", "") or "").strip()
        label = str(cue.get("shot_id") or cue.get("scene_id") or f"cue[{idx}]")
        if not text:
            issues.append(f"{label}: cue rỗng")
            continue
        flat = " ".join(text.split())
        if end <= start:
            issues.append(f"{label}: end ({end}) <= start ({start})")
            continue
        dur = end - start
        if dur < float(min_duration_sec):
            issues.append(f"{label}: cue chỉ {dur:.2f}s < {min_duration_sec}s")
        if len(flat) > int(max_chars_per_cue):
            issues.append(f"{label}: cue {len(flat)} ký tự > {max_chars_per_cue}")
        cps = len(flat) / dur
        if cps > float(max_chars_per_sec):
            issues.append(
                f"{label}: đọc {cps:.1f} ký tự/giây > {max_chars_per_sec} "
                f"({len(flat)} ký tự / {dur:.2f}s)"
            )
        if start < prev_end - 1e-3:
            issues.append(f"{label}: cue chồng lấn với cue trước (start {start} < {prev_end})")
        prev_end = max(prev_end, end)
    return issues


def write_srt(cues: list[dict[str, Any]], out_srt: Path | str) -> Path:
    """Write UTF-8 `.srt` subtitle file (without BOM)."""
    dst = Path(out_srt).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    blocks: list[str] = []
    for idx, cue in enumerate(cues, start=1):
        start_s = _fmt_srt_time(float(cue.get("start", 0.0)))
        end_s = _fmt_srt_time(float(cue.get("end", 1.0)))
        text = str(cue.get("text") or "").replace("\r\n", "\n").replace("\r", "\n").strip()
        if not text:
            continue
        blocks.append(f"{idx}\n{start_s} --> {end_s}\n{text}\n")
    content = "\n".join(blocks)
    if content and not content.endswith("\n"):
        content += "\n"
    dst.write_text(content, encoding="utf-8")
    return dst


def write_ass(
    cues: list[dict[str, Any]],
    out_ass: Path | str,
    *,
    style_name: str = SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value,
    width: int = 1280,
    height: int = 720,
) -> Path:
    """Write UTF-8 `.ass` subtitle file WITHOUT BOM using one of SUBTITLE_STYLES."""
    dst = Path(out_ass).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)

    w = max(320, int(width))
    h = max(320, int(height))
    style = SUBTITLE_STYLES.get(
        style_name, SUBTITLE_STYLES[SubtitleStyleName.XIANXIA_BOLD_OUTLINE.value]
    )

    font_size = max(22, min(round(h * 0.056), round(w * 0.046)))
    margin_lr = max(24, round(w * 0.045))
    if style_name == SubtitleStyleName.CINEMA_CLASSIC.value:
        margin_v = 95 if h >= 1000 else (64 if h >= 700 else max(28, round(h * 0.088)))
    else:
        margin_v = max(28, round(h * 0.06))

    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {w}\n"
        f"PlayResY: {h}\n"
        "WrapStyle: 0\n"
        "ScaledBorderAndShadow: yes\n"
        "\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
        "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, "
        "BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,{style['Fontname']},{font_size},{style['PrimaryColour']},"
        f"{style['SecondaryColour']},{style['OutlineColour']},{style['BackColour']},"
        f"{style['Bold']},0,0,0,100,100,0,0,{style['BorderStyle']},{style['Outline']},"
        f"{style['Shadow']},{style['Alignment']},{margin_lr},{margin_lr},{margin_v},1\n"
        "\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )

    lines = [header.rstrip("\n")]
    uppercase = bool(style.get("uppercase", False))
    for cue in cues:
        raw_text = str(cue.get("text") or "").replace("\r", "").strip()
        if not raw_text:
            continue
        if uppercase:
            raw_text = raw_text.upper()
        # Escape ASS override tag delimiters so literal { / } render visibly in libass
        ass_text = (
            raw_text.replace("{", r"\{")
            .replace("}", r"\}")
            .replace("\n", r"\N")
        )
        st = _fmt_ass_time(float(cue.get("start", 0.0)))
        en = _fmt_ass_time(float(cue.get("end", 1.0)))
        lines.append(f"Dialogue: 0,{st},{en},Default,,0,0,0,,{ass_text}")

    dst.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return dst


def ffmpeg_ass_filter_expr(ass_path: str | Path) -> str:
    """Return FFmpeg `-vf` ASS filter expression with Windows-escaped path."""
    posix = Path(ass_path).resolve().as_posix()
    escaped = posix.replace(":", r"\:").replace("'", r"'\\\''")
    return f"ass='{escaped}'"


__all__ = [
    "MAX_CHARS_PER_LINE",
    "validate_subtitle_cues",
    "MAX_LINES_PER_CUE",
    "SUBTITLE_STYLES",
    "ShotSubtitleCue",
    "build_shot_subtitle_cues",
    "build_subtitle_cues",
    "ripple_from_shot",
    "write_srt",
    "write_ass",
    "ffmpeg_ass_filter_expr",
]
