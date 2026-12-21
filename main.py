"""One-line printer excuse entry.

Writes exactly one line of English, in the printer's own first-person
voice, to /output/entry.txt. The line is capped at 160 characters by
the competition rules, so the program checks that before writing.
"""

import os

LINE = (
    "I jammed on page 2 of your boarding pass because you fed me the "
    "damp sheet from under your coffee mug, and I refuse to die "
    "tasting oat milk."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} characters"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs without a writable /output still show the line.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
