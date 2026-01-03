from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Set

@dataclass(frozen=True)
class LanguageProfile:
    """
    Profile used for language-aware validation.
    - common_words: frequent words set for hit ratio
    - letter_freq: expected A-Z frequencies (approx)
    - vowels: vowel set (for vowel ratio penalty)
    """
    code: str
    common_words: Set[str]
    letter_freq: Dict[str, float]  # A-Z
    vowels: Set[str]
