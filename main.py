#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes one deterministic two-sentence SOL price call for tomorrow,
Friday 5 December 2026, to /output/entry.txt (also ./output/entry.txt
when run locally). No network, no randomness, stdlib only.
"""

import os
from pathlib import Path

ENTRY = (
    "Tomorrow SOL closes $64-$68: dip-buyers defended the $62.35 flush low "
    "on Dec 3 while sellers cap every push toward $70, so range-bound chop "
    "wins over trend. Wrong if SOL closes below $62 -- that breaks the low "
    "and opens a fresh leg down."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 300, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    # Exactly two sentences: ". " separators plus a final full stop
    # (decimal points like $62.35 do not count).
    sentences = text.count(". ") + (1 if text.endswith(".") else 0)
    assert sentences == 2, f"entry must be 1-2 sentences, got {sentences}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
