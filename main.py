from __future__ import annotations

"""
Main entry point

Input modes:
- File path (recommended): python main.py data\\ciphertext_1.txt
- Direct text: python main.py --text "..."
- Interactive: python main.py --interactive

Console output:
- Only the decrypted plaintext (clean and readable)

File output (outputs/result.txt):
- Full analysis report (shift, language, scoring details, ranking)
"""

import argparse

from src.utils import read_text_file, normalize_text, ensure_dir, write_text_file
from src.analyzer import analyze_ciphertext


def main() -> None:
    parser = argparse.ArgumentParser(
        description="P1-C1: Intelligent Caesar cryptanalysis with EN/FR/IT validation and ranking."
    )

    # Mutually exclusive input options (prevents ambiguous usage)
    group = parser.add_mutually_exclusive_group(required=False)
    group.add_argument("input", nargs="?", help="Path to ciphertext file (e.g., data\\ciphertext_1.txt)")
    group.add_argument("--text", type=str, help="Ciphertext provided directly in the command line")
    group.add_argument("--interactive", action="store_true", help="Type/paste ciphertext in the console")

    # Output report path
    parser.add_argument("--out", default="outputs/result.txt", help="Output report file (default outputs\\result.txt)")

    args = parser.parse_args()

    # Read ciphertext from the selected mode
    if args.text is not None:
        raw = args.text
    elif args.interactive:
        print("Paste/type your ciphertext below and press ENTER:")
        raw = input("> ")
    elif args.input is not None:
        raw = read_text_file(args.input)
    else:
        # No input provided: print usage and exit
        parser.print_help()
        return

    ciphertext = normalize_text(raw)

    # Run the automated cryptanalysis pipeline
    analysis = analyze_ciphertext(ciphertext)
    best = analysis["best"]
    ranked = analysis["ranked"]

    # Console output: plaintext only (clean)
    print("\n=== DECRYPTED PLAINTEXT ===")
    print(best.plaintext)
    print("\nDetailed analysis saved to outputs/result.txt")

    # Save full report to a file (overwrites each run)
    ensure_dir("outputs")

    report_lines: list[str] = []
    report_lines.append("=== P1-C1 Cryptanalysis Report ===\n")
    report_lines.append("Input: Caesar ciphertext (unknown shift)\n")
    report_lines.append("Method: 26 hypotheses (shift 0..25) + language-aware scoring (EN/FR/IT)\n\n")

    report_lines.append("=== Best Candidate ===\n")
    report_lines.append(f"Best shift: {best.shift}\n")
    report_lines.append(f"Detected language: {best.lang}\n")
    report_lines.append(f"Global score: {best.global_score:.3f}\n")
    report_lines.append(f"Word hit ratio: {best.hit_ratio:.3f}\n")
    report_lines.append(f"Letter frequency score: {best.freq_score:.3f}\n")
    report_lines.append(f"Noise penalty: {best.penalty:.2f}\n\n")

    report_lines.append("=== Decrypted Plaintext ===\n")
    report_lines.append(best.plaintext + "\n\n")

    # Include a small ranked summary (top 5) for transparency and defendability
    report_lines.append("=== Ranked Candidates (Top 5) ===\n")
    for i, c in enumerate(ranked[:5], start=1):
        report_lines.append(
            f"{i}. Shift={c.shift:02d} | Lang={c.lang} | Score={c.global_score:.3f} | "
            f"hit={c.hit_ratio:.3f} freq={c.freq_score:.3f} pen={c.penalty:.2f}\n"
        )

    write_text_file(args.out, "".join(report_lines))


if __name__ == "__main__":
    main()
