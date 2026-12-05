"""Entry for make.fun "Indonesia in One Line" (u-rainaaprilia-indonesia-in-one-line-13ce195d).

Writes the single entry line to /output/entry.txt.
The line is the whole entry: one line, under the contest's 280-character gate.
The program checks the length before writing.
"""

# The LINE below is the whole entry: it is what the judge reads.
import os

LINE = "One midnight plate of gudeg in Yogyakarta, fifty cents, and the warung auntie remembered my name the next night \u2014 Indonesia doesn't just welcome you, it adopts you."
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "entry line outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
