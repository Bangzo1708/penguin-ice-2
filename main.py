#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entrypoint.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
Deterministic: the same line on every run. No randomness, no network,
no input besides the line itself, and no output besides the one file.
"""

import os
from pathlib import Path

LINE = (
    "The ice under your feet is free \u2014 this cube is glacier-vintage, "
    "hand-chipped, and the only one on the berg with a waiting list. "
    "Buy it before the seal next door does."
)

MAX_CHARS = 199


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line, no line breaks allowed")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(LINE)} characters, must be 1..{MAX_CHARS}"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
