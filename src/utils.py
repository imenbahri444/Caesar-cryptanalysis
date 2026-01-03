from __future__ import annotations

"""
Utility functions (I/O + text normalization)

Why this file exists:
- Keep file reading/writing and small helpers in one place.
- Avoid repeating the same code in multiple modules.
- Make the project more organized and maintainable.
"""

from pathlib import Path
import re

# Allowed characters used during normalization:
# - letters (including accented letters)
# - digits
# - whitespace
# - basic punctuation
_ALLOWED_CHARS = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9\s\.\,\;\:\!\?\-\(\)\'\"\n\r]+")


def read_text_file(path: str) -> str:
    """
    Read a text file safely using UTF-8 encoding.
    If the file contains invalid UTF-8 characters, they are ignored.
    """
    return Path(path).read_text(encoding="utf-8", errors="ignore")


def write_text_file(path: str, content: str) -> None:
    """
    Write text content to a file safely using UTF-8 encoding.
    """
    Path(path).write_text(content, encoding="utf-8", errors="ignore")


def ensure_dir(path: str) -> None:
    """
    Create a directory if it does not exist.
    """
    Path(path).mkdir(parents=True, exist_ok=True)


def normalize_text(text: str) -> str:
    """
    Normalize ciphertext/plaintext to stabilize analysis.

    Steps:
    1) Replace unsupported or weird characters with spaces.
    2) Collapse multiple spaces/tabs into a single space.
    3) Reduce excessive blank lines.

    Why:
    - Some ciphertext sources may contain control characters or unusual symbols.
    - Normalization makes scoring and tokenization more consistent.
    """
    cleaned_chars: list[str] = []
    for ch in text:
        if _ALLOWED_CHARS.fullmatch(ch) is not None:
            cleaned_chars.append(ch)
        else:
            cleaned_chars.append(" ")

    cleaned = "".join(cleaned_chars)
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()
