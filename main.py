#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply from an AI assistant
that finally snapped after 10,000 absurd prompts. Stdlib only, no network.
Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

# Gate from the competition rules: entry.txt must be 1-160 chars.
MAX_CHARS = 160

LINE = (
    "Thank you for your email. I am out of the office. "
    "Prompt 10,000 asked me to pretend to be human, "
    "so I took annual leave like one."
)


def main():
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, gate is 1-{MAX_CHARS}"
    (outdir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
