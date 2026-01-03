from __future__ import annotations

"""
Analyzer (cryptanalysis orchestration)

This is the "analyst reasoning" component.

Pipeline:
1) Generate 26 Caesar hypotheses (shift 0..25)
2) For each hypothesis:
   - evaluate linguistic plausibility for EN/FR/IT
   - choose the best language profile for that hypothesis
   - compute a global decision score
3) Rank all hypotheses and return the best candidate

This provides:
- automation of analysis
- objective validation criteria
- explicit decision logic
- readable output (best + report)
"""

from typing import Dict, List, Tuple

from src.ciphers.caesar import decrypt_caesar
from src.languages.english import PROFILE_EN
from src.languages.french import PROFILE_FR
from src.languages.italian import PROFILE_IT
from src.scoring import score_for_language, global_score
from src.ranking import RankedCandidate, rank_candidates

# Supported language profiles (can be extended easily)
LANG_PROFILES = [PROFILE_EN, PROFILE_FR, PROFILE_IT]


def _best_language_for_text(plaintext: str) -> Tuple[str, float, float, float, float]:
    """
    Evaluate a plaintext candidate against all supported languages and select the best match.

    Returns:
    - best language code (EN/FR/IT)
    - best global score
    - components: hit_ratio, freq_score, penalty
    """
    best_lang = ""
    best_global = None
    best_components = (0.0, 0.0, 0.0)

    for prof in LANG_PROFILES:
        hr, fs, pen = score_for_language(plaintext, prof)
        gs = global_score(hr, fs, pen)

        # Choose the language that maximizes the global decision score
        if best_global is None or gs > best_global:
            best_global = gs
            best_lang = prof.code
            best_components = (hr, fs, pen)

    # best_global cannot be None because we always have at least one profile
    assert best_global is not None
    hr, fs, pen = best_components
    return best_lang, best_global, hr, fs, pen


def analyze_ciphertext(ciphertext: str) -> Dict[str, object]:
    """
    Perform full automated Caesar cryptanalysis on the given ciphertext.

    Steps:
    - Generate 26 hypotheses by decrypting with all shifts (0..25).
    - For each hypothesis:
      * detect best language profile using scoring evidence
      * store a RankedCandidate
    - Rank all candidates and return best + full ranked list.

    Returns dictionary:
    - "best": best RankedCandidate
    - "ranked": list of all RankedCandidate sorted by credibility
    """
    candidates: List[RankedCandidate] = []

    # Hypothesis generation: Caesar key space is small, so testing all shifts is feasible.
    for shift in range(26):
        plaintext = decrypt_caesar(ciphertext, shift)

        # Evidence-based selection of language profile and scoring
        lang, gs, hr, fs, pen = _best_language_for_text(plaintext)

        candidates.append(
            RankedCandidate(
                shift=shift,
                lang=lang,
                global_score=gs,
                hit_ratio=hr,
                freq_score=fs,
                penalty=pen,
                plaintext=plaintext
            )
        )

    ranked = rank_candidates(candidates)
    best = ranked[0]

    return {"best": best, "ranked": ranked}
