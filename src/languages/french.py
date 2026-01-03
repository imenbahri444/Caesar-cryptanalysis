from __future__ import annotations

"""
French language profile
"""

from . import LanguageProfile

COMMON_WORDS_FR = {
    "le","la","les","un","une","des","de","du","et","est","que","qui","dans","pour","pas","sur","au","aux",
    "avec","comme","plus","mais","ou","donc","or","ni","car","se","sa","son","ses","ce","cet","cette","ces",
    "il","elle","ils","elles","nous","vous","je","tu","on","me","te","ne","a","ai","as","ont","être","était",
    "fait","faire","tout","très","bien","mal","sans","par","leur","leurs","mon","ma","mes","ton","ta","tes"
}

LETTER_FREQ_FR = {
    "A":0.076, "B":0.009, "C":0.033, "D":0.037, "E":0.147, "F":0.011, "G":0.010, "H":0.011,
    "I":0.075, "J":0.006, "K":0.001, "L":0.054, "M":0.030, "N":0.071, "O":0.053, "P":0.030,
    "Q":0.014, "R":0.066, "S":0.079, "T":0.072, "U":0.063, "V":0.016, "W":0.001, "X":0.004,
    "Y":0.003, "Z":0.001
}

VOWELS_FR = set("aeiouyàâäéèêëîïôöùûüÿAEIOUYÀÂÄÉÈÊËÎÏÔÖÙÛÜŸ")

PROFILE_FR = LanguageProfile(
    code="FR",
    common_words=COMMON_WORDS_FR,
    letter_freq=LETTER_FREQ_FR,
    vowels=VOWELS_FR
)
