from __future__ import annotations

"""
English language profile
"""

from . import LanguageProfile

# Common English words (small practical list used for scoring).
# This is not a full dictionary; it is a lightweight heuristic.
COMMON_WORDS_EN = {
    "the","and","to","of","in","is","you","that","it","he","was","for","on","are","as","with","his","they",
    "i","at","be","this","have","from","or","one","had","by","but","not","what","all","were","we","when",
    "your","can","said","there","use","an","each","which","she","do","how","their","if","will","up","other",
    "about","out","many","then","them","these","so","some","her","would","make","like","him","into","time",
    "has","two","more","go","see","no","way","could","people","my","than","first","been","who","now"
}

# Approximate English letter frequencies (A-Z).
LETTER_FREQ_EN = {
    "A":0.082, "B":0.015, "C":0.028, "D":0.043, "E":0.127, "F":0.022, "G":0.020, "H":0.061,
    "I":0.070, "J":0.002, "K":0.008, "L":0.040, "M":0.024, "N":0.067, "O":0.075, "P":0.019,
    "Q":0.001, "R":0.060, "S":0.063, "T":0.091, "U":0.028, "V":0.010, "W":0.024, "X":0.002,
    "Y":0.020, "Z":0.001
}

# Vowels used for the vowel-ratio penalty.
VOWELS_EN = set("aeiouyAEIOUY")

PROFILE_EN = LanguageProfile(
    code="EN",
    common_words=COMMON_WORDS_EN,
    letter_freq=LETTER_FREQ_EN,
    vowels=VOWELS_EN
)
