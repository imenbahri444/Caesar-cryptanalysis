from __future__ import annotations

from dataclasses import dataclass
from typing import List

@dataclass
class RankedCandidate:
    """
    One evaluated hypothesis.
    shift: Caesar key hypothesis (0..25)
    lang: detected best language (EN/FR/IT)
    global_score: final ranking score
    hit_ratio/freq_score/penalty: explainable components
    plaintext: candidate output
    """
    shift: int
    lang: str
    global_score: float
    hit_ratio: float
    freq_score: float
    penalty: float
    plaintext: str

def rank_candidates(cands: List[RankedCandidate]) -> List[RankedCandidate]:
    """
    Sort candidates by decision logic:
    1) higher global_score
    tie-breakers (defendable):
    2) higher hit_ratio (more language words)
    3) higher freq_score (more natural letter distribution)
    4) lower penalty (less noise)
    """
    return sorted(
        cands,
        key=lambda c: (c.global_score, c.hit_ratio, c.freq_score, -c.penalty),
        reverse=True
    )
