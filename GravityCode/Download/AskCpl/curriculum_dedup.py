"""3-axis curriculum deduplication engine (Title + Deliverable/Example + Core Concepts).

Designed to eliminate the root causes of long, repetitive roadmaps:
  1. Uses Vietnamese-aware normalization (accent folding + boilerplate stripping).
  2. Compares along 3 axes instead of only exact/96% title match:
       - Title similarity (SequenceMatcher + token Jaccard + bigram Jaccard)
       - Deliverable / Concrete Example / Details similarity
       - Core Concept / Keyword overlap
  3. Understands multi-day Units (strips shared Unit prefix for sibling days in the
     same unit so legitimate Part 1 / Part 2 splits are NOT false-flagged, while
     real duplicates inside or across chapters ARE caught).
  4. Provides an inverted-index fast realtime gate (< 2ms per candidate against 1000+ days).
"""

from __future__ import annotations

import json
import os
import re
import unicodedata
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

# Common Vietnamese & English stopwords that inflate naive token Jaccard
_STOPWORDS = frozenset({
    "va", "cua", "cac", "cho", "voi", "trong", "tu", "den", "la", "mot", "nhung",
    "ve", "theo", "bang", "qua", "tai", "tren", "duoi", "khi", "nhu", "hay", "hoac",
    "de", "duoc", "khong", "co", "se", "da", "dang", "loai", "phuong", "phap",
    "ky", "thuat", "cong", "nghe", "he", "thong", "ban", "nang", "cao", "chi",
    "tiet", "thuc", "hanh", "tong", "quan", "huong", "dan", "gioi", "thieu",
    "the", "and", "for", "with", "of", "in", "to", "a", "an", "on", "by", "from",
    "part", "day", "bai", "buoc", "giai", "doan", "chuong", "module", "unit",
})

# High-frequency Vietnamese syllables skipped ONLY during inverted-index candidate lookup
# (kept in tokenize_meaningful so Jaccard similarity denominators stay accurate).
_INDEX_SKIP_TOKENS = frozenset({
    "do", "so", "che", "thu", "tinh", "lam", "tao", "dung", "xu", "ly", "xay",
    "kiem", "tra", "phan", "tich", "thiet", "ke", "ung", "chu", "noi", "hoc",
    "tap", "mo", "hinh", "quy", "trinh", "cau", "truc", "du", "lieu", "su",
})

_BOILERPLATE_PREFIX_RE = re.compile(
    r"^(?:day\s*\d+[a-z]?\s*[—–\-:]\s*|capstone\s*[:\-–—]?\s*|ôn\s*tập\s*[:\-–—]?\s*|"
    r"phần\s*\d+\s*[:\-–—]?\s*|bài\s*\d+\s*[:\-–—]?\s*)",
    re.IGNORECASE,
)

_PART_SUFFIX_SPLIT_RE = re.compile(
    r"(?:[-–—]\s*(?:phần|p\.?|bước)\s*\d+\s*[:\-–—]?|\b(?:p|phần)\s*\d+\s*[:\-–—])",
    re.IGNORECASE,
)


def strip_accents(text: str) -> str:
    raw = str(text or "").replace("đ", "d").replace("Đ", "D")
    out: list[str] = []
    for ch in raw:
        # Fold accents on Latin characters while preserving CJK/Kana/Hangul/Cyrillic scripts intact
        if ord(ch) < 0x0300 or (0x1E00 <= ord(ch) <= 0x1EFF):
            norm = unicodedata.normalize("NFKD", ch)
            out.append("".join(c for c in norm if not unicodedata.combining(c)))
        else:
            out.append(ch)
    return "".join(out)


def normalize_vi_text(text: str) -> str:
    cleaned = _BOILERPLATE_PREFIX_RE.sub("", str(text or "").strip())
    folded = strip_accents(cleaned).lower()
    # Keep ASCII alphanumeric plus CJK, Kana, Hangul, and Cyrillic so non-Latin curricula keep distinct terms
    folded = re.sub(r"[^a-z0-9\u0400-\u04ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\s]+", " ", folded)
    return re.sub(r"\s+", " ", folded).strip()


def tokenize_meaningful(text: str) -> set[str]:
    norm = normalize_vi_text(text)
    if not norm:
        return set()
    tokens = [tok for tok in norm.split() if len(tok) >= 2 and tok not in _STOPWORDS and not tok.isdigit()]
    return set(tokens)


def _bigrams(text: str) -> set[tuple[str, str]]:
    words = [w for w in normalize_vi_text(text).split() if len(w) >= 2 and not w.isdigit()]
    if len(words) < 2:
        return set()
    return {(words[i], words[i + 1]) for i in range(len(words) - 1)}


def _jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    union = len(a | b)
    return len(a & b) / union if union else 0.0


def _containment(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    smaller = min(len(a), len(b))
    return len(a & b) / smaller if smaller else 0.0


def text_similarity(left: str, right: str) -> float:
    """Blended Vietnamese-aware similarity in [0.0, 1.0].

    Combines character sequence ratio with meaningful-token Jaccard and bigram
    Jaccard so shared verb prefixes (e.g. 'Gia công mặt ...') do not cause
    false positives when the actual subject tokens differ.
    """
    nl, nr = normalize_vi_text(left), normalize_vi_text(right)
    if not nl or not nr:
        return 0.0
    if nl == nr:
        return 1.0
    seq = SequenceMatcher(None, nl, nr).ratio()
    tl, tr = tokenize_meaningful(left), tokenize_meaningful(right)
    tok_jac = _jaccard(tl, tr)
    bg_jac = _jaccard(_bigrams(left), _bigrams(right))
    weighted = 0.45 * seq + 0.40 * tok_jac + 0.15 * bg_jac
    # Only let raw SequenceMatcher lift the score when lexical overlap is also strong
    if tok_jac >= 0.55:
        return round(min(1.0, max(weighted, 0.75 * seq + 0.25 * tok_jac)), 4)
    return round(min(1.0, weighted), 4)


def _day_title(day: dict[str, Any]) -> str:
    return str(day.get("title") or day.get("topic") or "").strip()


def _day_project_text(day: dict[str, Any]) -> str:
    parts = [
        str(day.get("concrete_example") or "").strip(),
        str(day.get("concrete_project") or "").strip(),
        str(day.get("deliverable") or "").strip(),
    ]
    # Deduplicate identical alias fields
    unique: list[str] = []
    for p in parts:
        if p and p not in unique:
            unique.append(p)
    if not unique and isinstance(day.get("details"), list):
        unique = [str(x).strip() for x in day["details"] if str(x).strip()]
    return " ; ".join(unique)


def _day_concept_set(day: dict[str, Any]) -> set[str]:
    concepts = day.get("core_concepts") or day.get("keywords") or []
    out: set[str] = set()
    if isinstance(concepts, list):
        for c in concepts:
            toks = tokenize_meaningful(str(c))
            out.update(toks)
    return out


def _effective_title_for_pair(day_a: dict[str, Any], day_b: dict[str, Any]) -> tuple[str, str]:
    ta, tb = _day_title(day_a), _day_title(day_b)
    ua, ub = str(day_a.get("unit_id") or "").strip(), str(day_b.get("unit_id") or "").strip()
    # If sibling days in the exact same Unit share a "Unit Name - Phần N: ..." prefix,
    # compare the distinct scope suffixes so legitimate multi-day Unit splits aren't false-flagged.
    if ua and ub and ua == ub:
        pa = _PART_SUFFIX_SPLIT_RE.split(ta, maxsplit=1)
        pb = _PART_SUFFIX_SPLIT_RE.split(tb, maxsplit=1)
        if len(pa) == 2 and len(pb) == 2 and pa[1].strip() and pb[1].strip():
            return pa[1].strip(), pb[1].strip()
    return ta, tb


def compare_days(
    day_a: dict[str, Any],
    day_b: dict[str, Any],
    title_warn: float = 0.68,
    title_error: float = 0.78,
    project_warn: float = 0.72,
    project_error: float = 0.82,
    concept_warn: float = 0.60,
) -> dict[str, Any]:
    """Compare two Day dicts across Title, Deliverable/Example, and Core Concepts."""
    ta, tb = _effective_title_for_pair(day_a, day_b)
    title_score = text_similarity(ta, tb)

    pa, pb = _day_project_text(day_a), _day_project_text(day_b)
    project_score = text_similarity(pa, pb) if (len(pa) >= 8 and len(pb) >= 8) else 0.0

    ca, cb = _day_concept_set(day_a), _day_concept_set(day_b)
    # Require >= 2 meaningful concept tokens on both sides to avoid 1-word coincidence
    concept_overlap = round(_jaccard(ca, cb), 4) if (len(ca) >= 2 and len(cb) >= 2) else 0.0
    concept_contain = round(_containment(ca, cb), 4) if (len(ca) >= 3 and len(cb) >= 3) else 0.0
    concept_score = max(concept_overlap, concept_contain * 0.85)

    # Legitimate spaced review days naturally overlap keywords of prior lessons;
    # only flag a review day if it duplicates ANOTHER review day or copies title verbatim.
    kind_a = str(day_a.get("lesson_type") or day_a.get("kind") or "").casefold()
    kind_b = str(day_b.get("lesson_type") or day_b.get("kind") or "").casefold()
    one_is_review = (kind_a == "review") ^ (kind_b == "review")

    reasons: list[str] = []
    severity = "ok"

    if title_score >= title_error:
        severity = "error"
        reasons.append(f"tiêu đề trùng {title_score:.0%}")
    elif title_score >= title_warn:
        severity = "warn"
        reasons.append(f"tiêu đề gần giống {title_score:.0%}")

    if not one_is_review:
        if project_score >= project_error:
            severity = "error"
            reasons.append(f"sản phẩm/ví dụ trùng {project_score:.0%}")
        elif project_score >= project_warn:
            if severity == "ok":
                severity = "warn"
            reasons.append(f"sản phẩm/ví dụ gần giống {project_score:.0%}")

        if title_score >= 0.58 and concept_score >= 0.65:
            severity = "error"
            reasons.append(f"trùng cả tiêu đề ({title_score:.0%}) lẫn khái niệm cốt lõi ({concept_score:.0%})")
        elif concept_score >= concept_warn and (title_score >= 0.48 or project_score >= 0.55):
            if severity == "ok":
                severity = "warn"
            reasons.append(f"khái niệm cốt lõi trùng {concept_score:.0%}")

    return {
        "severity": severity,
        "title_score": title_score,
        "project_score": project_score,
        "concept_score": round(concept_score, 4),
        "combined_score": round(max(title_score, project_score, 0.6 * title_score + 0.4 * concept_score), 4),
        "reasons": reasons,
    }


def _precompute_day_features(day: dict[str, Any]) -> dict[str, Any]:
    title = _day_title(day)
    proj = _day_project_text(day)
    return {
        "day": day,
        "unit_id": str(day.get("unit_id") or "").strip(),
        "title": title,
        "norm_title": normalize_vi_text(title),
        "title_toks": tokenize_meaningful(title),
        "title_bgs": _bigrams(title),
        "proj": proj,
        "norm_proj": normalize_vi_text(proj),
        "proj_toks": tokenize_meaningful(proj),
        "proj_bgs": _bigrams(proj),
        "concept_toks": _day_concept_set(day),
        "is_review": str(day.get("lesson_type") or day.get("kind") or "").casefold() == "review",
    }


def _fast_sim_from_features(
    na: str, ta: set[str], ba: set[tuple[str, str]],
    nb: str, tb: set[str], bb: set[tuple[str, str]],
    min_bound: float = 0.48,
) -> float:
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    tok_jac = _jaccard(ta, tb)
    # Fast upper-bound prune: if token Jaccard is tiny AND lengths are long, skip expensive SequenceMatcher
    if tok_jac < 0.18 and min(len(na), len(nb)) > 20 and min_bound >= 0.48:
        return round(tok_jac, 4)
    # Length ratio upper bound for SequenceMatcher: 2*min/(lenA+lenB)
    max_seq = (2.0 * min(len(na), len(nb))) / (len(na) + len(nb))
    bg_jac = _jaccard(ba, bb)
    if (0.45 * max_seq + 0.40 * tok_jac + 0.15 * bg_jac) < min_bound and tok_jac < 0.55:
        return round(0.45 * max_seq + 0.40 * tok_jac + 0.15 * bg_jac, 4)
    seq = SequenceMatcher(None, na, nb).ratio()
    weighted = 0.45 * seq + 0.40 * tok_jac + 0.15 * bg_jac
    if tok_jac >= 0.55:
        return round(min(1.0, max(weighted, 0.75 * seq + 0.25 * tok_jac)), 4)
    return round(min(1.0, weighted), 4)


class DedupIndex:
    """Fast precomputed inverted-token index with dynamic DF pruning for O(N) scaling on 1000-6500+ day roadmaps."""

    def __init__(self, max_candidates_per_day: int = 24) -> None:
        self._feats: list[dict[str, Any]] = []
        self._token_to_indices: dict[str, list[int]] = defaultdict(list)
        self._norm_title_to_indices: dict[str, list[int]] = defaultdict(list)
        self._max_candidates = max(12, int(max_candidates_per_day))

    def add(self, day: dict[str, Any]) -> None:
        idx = len(self._feats)
        feat = _precompute_day_features(day)
        self._feats.append(feat)
        if feat["norm_title"]:
            self._norm_title_to_indices[feat["norm_title"]].append(idx)
        toks = (feat["title_toks"] | feat["proj_toks"] | feat["concept_toks"]) - _INDEX_SKIP_TOKENS
        for tok in toks:
            self._token_to_indices[tok].append(idx)

    def add_many(self, days: list[dict[str, Any]]) -> None:
        for d in days:
            self.add(d)

    def check_candidate(
        self,
        candidate: dict[str, Any],
        title_warn: float = 0.68,
        title_error: float = 0.78,
        project_warn: float = 0.72,
        project_error: float = 0.82,
        concept_warn: float = 0.60,
    ) -> list[dict[str, Any]]:
        """Check one candidate Day against indexed Days using DF-pruned top-K candidate selection."""
        cf = _precompute_day_features(candidate)
        n_indexed = len(self._feats)
        if n_indexed == 0:
            return []

        # Exact normalized-title matches are ALWAYS included in O(1) (capped to avoid quadratic blowup on cloned legacy files)
        exact_list = self._norm_title_to_indices.get(cf["norm_title"], ())
        exact_indices = set(exact_list[:8])

        # Tight dynamic document-frequency cutoff prevents O(N^2) collapse on generic syllables
        title_df_limit = min(90, max(25, int(0.10 * n_indexed))) if n_indexed >= 60 else n_indexed + 1
        other_df_limit = min(50, max(20, int(0.07 * n_indexed))) if n_indexed >= 60 else n_indexed + 1
        title_toks = cf["title_toks"] - _INDEX_SKIP_TOKENS
        other_toks = ((cf["proj_toks"] | cf["concept_toks"]) - cf["title_toks"]) - _INDEX_SKIP_TOKENS

        scores: dict[int, int] = defaultdict(int)
        shared_counts: dict[int, int] = defaultdict(int)
        used_any_posting = False

        for tok in title_toks:
            postings = self._token_to_indices.get(tok)
            if not postings or len(postings) > title_df_limit:
                continue
            used_any_posting = True
            for idx in postings:
                scores[idx] += 3
                shared_counts[idx] += 1

        for tok in other_toks:
            postings = self._token_to_indices.get(tok)
            if not postings or len(postings) > other_df_limit:
                continue
            used_any_posting = True
            for idx in postings:
                scores[idx] += 1
                shared_counts[idx] += 1

        # Fallback if every token was pruned as high-DF: sample lowest-DF title tokens
        if not used_any_posting and title_toks:
            rare_title_toks = sorted(
                (t for t in title_toks if t in self._token_to_indices),
                key=lambda t: len(self._token_to_indices[t]),
            )[:3]
            for tok in rare_title_toks:
                for idx in self._token_to_indices[tok][-self._max_candidates:]:
                    scores[idx] += 2
                    shared_counts[idx] += 1

        all_toks_cnt = len(title_toks) + len(other_toks)
        min_shared = 1 if all_toks_cnt <= 2 else 2

        candidate_indices = [
            idx for idx, sh in shared_counts.items()
            if sh >= min_shared and idx not in exact_indices
        ]
        if len(candidate_indices) > self._max_candidates:
            candidate_indices.sort(key=lambda idx: (scores[idx], shared_counts[idx]), reverse=True)
            candidate_indices = candidate_indices[: self._max_candidates]

        eval_indices = list(exact_indices) + candidate_indices
        hits: list[dict[str, Any]] = []
        for idx in eval_indices:
            of = self._feats[idx]
            other = of["day"]
            # Sibling same-unit special handling delegates to compare_days (rare path)
            if cf["unit_id"] and cf["unit_id"] == of["unit_id"]:
                cmp_res = compare_days(
                    candidate, other,
                    title_warn=title_warn, title_error=title_error,
                    project_warn=project_warn, project_error=project_error,
                    concept_warn=concept_warn,
                )
            else:
                title_score = _fast_sim_from_features(
                    cf["norm_title"], cf["title_toks"], cf["title_bgs"],
                    of["norm_title"], of["title_toks"], of["title_bgs"],
                )
                project_score = (
                    _fast_sim_from_features(
                        cf["norm_proj"], cf["proj_toks"], cf["proj_bgs"],
                        of["norm_proj"], of["proj_toks"], of["proj_bgs"],
                    )
                    if (len(cf["proj"]) >= 8 and len(of["proj"]) >= 8)
                    else 0.0
                )
                ca, cb = cf["concept_toks"], of["concept_toks"]
                concept_overlap = round(_jaccard(ca, cb), 4) if (len(ca) >= 2 and len(cb) >= 2) else 0.0
                concept_contain = round(_containment(ca, cb), 4) if (len(ca) >= 3 and len(cb) >= 3) else 0.0
                concept_score = max(concept_overlap, concept_contain * 0.85)
                one_is_review = cf["is_review"] ^ of["is_review"]

                reasons: list[str] = []
                severity = "ok"
                if title_score >= title_error:
                    severity = "error"
                    reasons.append(f"tiêu đề trùng {title_score:.0%}")
                elif title_score >= title_warn:
                    severity = "warn"
                    reasons.append(f"tiêu đề gần giống {title_score:.0%}")

                if not one_is_review:
                    if project_score >= project_error:
                        severity = "error"
                        reasons.append(f"sản phẩm/ví dụ trùng {project_score:.0%}")
                    elif project_score >= project_warn:
                        if severity == "ok":
                            severity = "warn"
                        reasons.append(f"sản phẩm/ví dụ gần giống {project_score:.0%}")
                    if title_score >= 0.58 and concept_score >= 0.65:
                        severity = "error"
                        reasons.append(f"trùng cả tiêu đề ({title_score:.0%}) lẫn khái niệm cốt lõi ({concept_score:.0%})")
                    elif concept_score >= concept_warn and (title_score >= 0.48 or project_score >= 0.55):
                        if severity == "ok":
                            severity = "warn"
                        reasons.append(f"khái niệm cốt lõi trùng {concept_score:.0%}")

                cmp_res = {
                    "severity": severity,
                    "title_score": title_score,
                    "project_score": project_score,
                    "concept_score": round(concept_score, 4),
                    "combined_score": round(max(title_score, project_score, 0.6 * title_score + 0.4 * concept_score), 4),
                    "reasons": reasons,
                }

            if cmp_res["severity"] != "ok":
                hit_row = {
                    "other_day": other.get("day"),
                    "other_title": of["title"],
                    "other_chapter": other.get("chapter_title") or other.get("phase") or "",
                    **cmp_res,
                }
                if "_academy_id" in other:
                    hit_row["other_academy_id"] = other["_academy_id"]
                if "_shelf_order" in other:
                    hit_row["other_shelf_order"] = other["_shelf_order"]
                hits.append(hit_row)
        hits.sort(key=lambda h: (0 if h["severity"] == "error" else 1, -h["combined_score"]))
        return hits


def scan_curriculum_duplicates(
    days: list[dict[str, Any]],
    title_warn: float = 0.68,
    title_error: float = 0.78,
    project_warn: float = 0.72,
    project_error: float = 0.82,
    concept_warn: float = 0.60,
    max_hits_per_day: int = 5,
) -> list[dict[str, Any]]:
    """Scan an entire list of Days and return all duplicate/near-duplicate pairs."""
    index = DedupIndex()
    findings: list[dict[str, Any]] = []
    for day in days:
        hits = index.check_candidate(
            day,
            title_warn=title_warn,
            title_error=title_error,
            project_warn=project_warn,
            project_error=project_error,
            concept_warn=concept_warn,
        )
        for h in hits[:max_hits_per_day]:
            findings.append({
                "day": day.get("day"),
                "title": _day_title(day),
                "chapter": day.get("chapter_title") or day.get("phase") or "",
                "chapter_id": day.get("chapter_id") or "",
                "unit_id": day.get("unit_id") or "",
                **h,
            })
        index.add(day)
    findings.sort(key=lambda f: (0 if f["severity"] == "error" else 1, -f["combined_score"], int(f.get("day") or 0)))
    return findings


def detect_typo_split_chapters(chapters: list[dict[str, Any]], threshold: float = 0.82) -> list[dict[str, Any]]:
    """Detect chapters that were accidentally split by a typo or overlapping scope (e.g. 'Chuyên Nghiệp' vs 'Chuyên Nghệp')."""
    issues: list[dict[str, Any]] = []
    for i in range(len(chapters)):
        ti = str(chapters[i].get("title") or "").strip()
        for j in range(i + 1, len(chapters)):
            tj = str(chapters[j].get("title") or "").strip()
            score = text_similarity(ti, tj)
            if score >= threshold:
                issues.append({
                    "chapter_a_id": chapters[i].get("chapter_id"),
                    "chapter_a_title": ti,
                    "chapter_b_id": chapters[j].get("chapter_id"),
                    "chapter_b_title": tj,
                    "similarity": score,
                })
    return issues


def check_against_registry(
    days: list[dict[str, Any]],
    registry_path: str | Path,
    exclude_roadmap_name: str = "",
    threshold: float = 0.78,
) -> list[dict[str, Any]]:
    """Check curriculum days against existing entries in ``topics_registry.md``."""
    p = Path(registry_path)
    if not p.is_file():
        return []
    entries: list[tuple[str, str, str]] = []
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("|") or line.startswith("| ID ") or line.startswith("|---"):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) >= 3:
            tid, title, rfile = cols[0], cols[1], cols[2]
            if exclude_roadmap_name and os.path.basename(rfile).casefold() == os.path.basename(exclude_roadmap_name).casefold():
                continue
            entries.append((tid, title, rfile))

    if not entries:
        return []

    idx = DedupIndex()
    for pos, (tid, title, rfile) in enumerate(entries, start=1):
        idx.add({"day": pos, "topic_id": tid, "title": title, "chapter_title": rfile})

    matches: list[dict[str, Any]] = []
    for d in days:
        hits = idx.check_candidate(d, title_warn=threshold, title_error=max(threshold, 0.85), project_warn=0.99, concept_warn=0.99)
        if hits:
            top = hits[0]
            matches.append({
                "day": d.get("day"),
                "title": _day_title(d),
                "registry_title": top["other_title"],
                "registry_roadmap": top["other_chapter"],
                "similarity": top["title_score"],
            })
    return matches


def _extract_days_from_v6_payload(payload: dict[str, Any]) -> list[dict[str, Any]]:
    if isinstance(payload.get("chapters"), list):
        out: list[dict[str, Any]] = []
        for ch in payload["chapters"]:
            if not isinstance(ch, dict):
                continue
            for u in ch.get("units") or []:
                if not isinstance(u, dict):
                    continue
                for d in u.get("days") or []:
                    if isinstance(d, dict):
                        out.append(d)
        return out
    if isinstance(payload.get("skeleton"), list):
        return [d for d in payload["skeleton"] if isinstance(d, dict)]
    return []


def scan_against_v6_library(
    days: list[dict[str, Any]],
    manifest_path: str | Path,
    *,
    exclude_course_ids: set[str] | None = None,
    title_warn: float = 0.68,
    title_error: float = 0.78,
    project_warn: float = 0.72,
    project_error: float = 0.82,
    concept_warn: float = 0.60,
    max_hits_per_day: int = 3,
) -> list[dict[str, Any]]:
    """Scan candidate curriculum days against all registered V6 academies in `library_manifest.json`."""
    mp = Path(manifest_path).resolve()
    if not mp.is_file() or not days:
        return []
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    v6_root = mp.parent
    askcpl_root = v6_root.parent
    excluded = {str(x).strip() for x in (exclude_course_ids or set()) if str(x).strip()}

    index = DedupIndex()
    for entry in manifest.get("academies") or []:
        if not isinstance(entry, dict):
            continue
        uid = str(entry.get("unified_course_id") or "").strip()
        src_out = str(entry.get("source_output_dir") or "").strip()
        src_path = Path(src_out) if src_out else Path("")
        acad_id = (
            src_path.parent.name
            if src_out and src_path.name.lower() == "output"
            else (src_path.name if src_out else uid)
        )
        if excluded and (uid in excluded or acad_id in excluded):
            continue

        shelf_order = str(entry.get("shelf_order") or "").strip()
        ready_name = str(entry.get("ready_v6_json") or "").strip()
        candidates: list[Path] = []
        if ready_name:
            candidates.append(v6_root / "ready_to_load" / ready_name)
        if src_out and uid:
            candidates.append(askcpl_root / src_out / f"{uid}.v6.json")
            candidates.append(v6_root / src_out / f"{uid}.v6.json")
            candidates.append(src_path / f"{uid}.v6.json")

        v6_file = next((c for c in candidates if c.is_file()), None)
        if v6_file is None:
            continue
        try:
            payload = json.loads(v6_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for existing_day in _extract_days_from_v6_payload(payload):
            tagged = dict(existing_day)
            tagged["_academy_id"] = acad_id or uid
            tagged["_shelf_order"] = shelf_order
            index.add(tagged)

    findings: list[dict[str, Any]] = []
    for day in days:
        hits = index.check_candidate(
            day,
            title_warn=title_warn,
            title_error=title_error,
            project_warn=project_warn,
            project_error=project_error,
            concept_warn=concept_warn,
        )
        for h in hits[:max_hits_per_day]:
            findings.append({
                "day": day.get("day"),
                "title": _day_title(day),
                "chapter": day.get("chapter_title") or day.get("phase") or "",
                "chapter_id": day.get("chapter_id") or "",
                "unit_id": day.get("unit_id") or "",
                "other_academy_id": h.get("other_academy_id", ""),
                "other_shelf_order": h.get("other_shelf_order", ""),
                "other_day": h.get("other_day"),
                "other_title": h.get("other_title", ""),
                "other_chapter": h.get("other_chapter", ""),
                "severity": h["severity"],
                "title_score": h["title_score"],
                "project_score": h["project_score"],
                "concept_score": h["concept_score"],
                "combined_score": h["combined_score"],
                "reasons": h.get("reasons", []),
            })
    findings.sort(key=lambda f: (0 if f["severity"] == "error" else 1, -f["combined_score"], int(f.get("day") or 0)))
    return findings
