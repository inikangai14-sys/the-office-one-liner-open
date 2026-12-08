#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes one short joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. No network, no third-party packages, no input
files: the line is a constant in the program, so every run produces
byte-identical output.
"""

import os

JOKE = "The coffee machine broke, so for one morning the whole office made eye contact."


def output_dir() -> str:
    """Directory the entry text goes to.

    The kit driver hands the directory over through MAKEFUN_OUTPUT_DIR;
    fall back to the absolute /output path the bounty names.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    text = JOKE
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"joke is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise SystemExit("joke must not be only whitespace")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the joke, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("round-trip check failed: entry.txt differs")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
