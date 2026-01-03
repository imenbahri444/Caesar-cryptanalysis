from __future__ import annotations

"""
Caesar cipher (decryption)

The Caesar cipher shifts each letter by a constant amount k (0..25).
Decryption shifts letters backward by the same k.

In this project, we do not know k, so we generate 26 hypotheses (k=0..25).
"""


def decrypt_caesar(text: str, shift: int) -> str:
    """
    Decrypt a Caesar-encrypted text using a given shift.

    Rules:
    - Only A-Z and a-z are shifted.
    - Case is preserved.
    - Spaces, punctuation, digits remain unchanged.

    Parameters:
    - text: ciphertext to decrypt
    - shift: the Caesar key hypothesis (0..25)

    Returns:
    - decrypted candidate plaintext
    """
    shift = shift % 26
    out: list[str] = []

    for ch in text:
        # Lowercase letters
        if "a" <= ch <= "z":
            base = ord("a")
            out.append(chr((ord(ch) - base - shift) % 26 + base))

        # Uppercase letters
        elif "A" <= ch <= "Z":
            base = ord("A")
            out.append(chr((ord(ch) - base - shift) % 26 + base))

        # Non-letters are copied unchanged
        else:
            out.append(ch)

    return "".join(out)
