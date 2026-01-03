# P1-C1 — Cryptanalyse intelligente automatique (Caesar)

## Objective
This project receives a Caesar-encrypted ciphertext (unknown shift) and automatically:
1) generates all 26 decryption hypotheses (shift 0..25)
2) evaluates linguistic plausibility (English/French/Italian profiles)
3) ranks all hypotheses using a global decision score
4) selects the most credible plaintext

## Input
The ciphertext is provided by the user as a text file path:
python main.py data\ciphertext_1.txt

Optional modes:
python main.py --text "WKLV LV D VLPSOH WHVW PHVVDJH"
python main.py --interactive

## Output
Console:
- prints only the final decrypted plaintext

File:
- outputs/result.txt contains the full analysis report:
  shift, detected language, scores, and top ranked candidates
