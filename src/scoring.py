from __future__ import annotations

"""
Scoring functions (linguistic validation)

This module provides:
- word_hit_ratio: measures how many frequent words appear (language indicator)
- letter_freq_score: measures how similar letter distribution is to a real language
- noise_penalty: penalizes outputs that look like gibberish
- global_score: combines all evidence into a single decision score

These functions implement the "criteria of validation" required by the project.
"""

import re
from collections import Counter
from typing import Tuple
from src.languages import LanguageProfile

_WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+")


def word_hit_ratio(text: str, profile: LanguageProfile) -> float:
    """
    Compute the ratio of words that match a frequent-word list for the language.

    Why:
    - Real plaintext in a language contains many frequent function words.
    - Wrong shifts tend to produce random sequences with few matches.

    Returns:
    - hits / total_words (0..1)
    """
    words = [w.lower() for w in _WORD_RE.findall(text)]
    if not words:
        return 0.0

    hits = sum(1 for w in words if w in profile.common_words)
    return hits / len(words)


def letter_freq_score(text: str, profile: LanguageProfile) -> float:
    """
    Compare observed letter frequencies to expected language frequencies using chi-square.

    - Smaller chi-square => closer to expected language distribution.
    - We convert it into a bounded score (0..1] with: score = 1/(1+chi)

    Note:
    - For very short texts, letter statistics are unreliable, so score returns 0.
    """
    letters = [ch.upper() for ch in text if ch.isalpha()]
    if len(letters) < 20:
        return 0.0

    counts = Counter(ch for ch in letters if "A" <= ch <= "Z")
    total = sum(counts.values())
    if total == 0:
        return 0.0

    chi = 0.0
    for L, expected_freq in profile.letter_freq.items():
        observed = counts.get(L, 0)
        expected = total * expected_freq
        if expected > 0:
            chi += ((observed - expected) ** 2) / expected

    return 1.0 / (1.0 + chi)


def noise_penalty(text: str, profile: LanguageProfile) -> float:
    """
    Penalize candidates that do not look like natural plaintext.

    Penalties used:
    - Too many non-letter characters
    - Vowel ratio too low (common sign of random text)
    - Extreme repetition ("AAAAA")
    - Almost no spaces (long blocks of letters)

    Returns:
    - penalty value (>= 0); higher means less credible
    """
    if not text:
        return 10.0

    total = len(text)
    alpha = sum(1 for ch in text if ch.isalpha())
    nonalpha_ratio = 1.0 - (alpha / max(1, total))

    vowel_count = sum(1 for ch in text if ch in profile.vowels)
    vowel_ratio = vowel_count / max(1, alpha)

    penalty = 0.0

    if nonalpha_ratio > 0.45:
        penalty += 2.0

    if vowel_ratio < 0.28:
        penalty += 2.0

    if re.search(r"(.)\1\1\1\1", text):
        penalty += 1.5

    spaces = text.count(" ")
    if total > 0 and (spaces / total) < 0.05:
        penalty += 1.0

    return penalty


def score_for_language(text: str, profile: LanguageProfile) -> Tuple[float, float, float]:
    """
    Compute validation signals for a specific language profile.

    Returns:
    - (word_hit_ratio, letter_freq_score, noise_penalty)
    """
    hr = word_hit_ratio(text, profile)
    fs = letter_freq_score(text, profile)
    pen = noise_penalty(text, profile)
    return hr, fs, pen


def global_score(hit_ratio: float, freq_score: float, penalty: float) -> float:
    """
    Combine all evidence into a single ranking score.

    Design (defendable logic):
    - Word hits are strong evidence, so they get the highest weight.
    - Letter frequency helps when word hits are low or text is technical.
    - Penalties prevent random-looking outputs from winning.

    Returns:
    - decision score (higher is better)
    """
    return (5.0 * hit_ratio) + (2.0 * freq_score) - (2.0 * penalty)
