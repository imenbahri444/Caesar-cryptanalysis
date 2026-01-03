from __future__ import annotations

"""
Italian language profile
"""

from . import LanguageProfile

COMMON_WORDS_IT = {
    "il","lo","la","i","gli","le","un","uno","una","di","del","dello","della","dei","degli","delle",
    "e","è","che","chi","in","nel","nello","nella","nei","negli","nelle","per","non","su","al","allo",
    "alla","ai","agli","alle","con","come","più","ma","anche","se","si","sono","era","essere","fare","fatto",
    "tutto","molto","bene","male","senza","da","noi","voi","io","tu","lui","lei","loro","quando","dove"
}

LETTER_FREQ_IT = {
    "A":0.117, "B":0.009, "C":0.045, "D":0.037, "E":0.117, "F":0.011, "G":0.016, "H":0.006,
    "I":0.112, "J":0.000, "K":0.000, "L":0.065, "M":0.025, "N":0.068, "O":0.098, "P":0.030,
    "Q":0.005, "R":0.064, "S":0.050, "T":0.056, "U":0.030, "V":0.021, "W":0.000, "X":0.000,
    "Y":0.000, "Z":0.012
}

VOWELS_IT = set("aeiouàèéìòùAEIOUÀÈÉÌÒÙ")

PROFILE_IT = LanguageProfile(
    code="IT",
    common_words=COMMON_WORDS_IT,
    letter_freq=LETTER_FREQ_IT,
    vowels=VOWELS_IT
)
