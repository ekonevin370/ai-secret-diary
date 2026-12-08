#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

ENTRY = (
    "He keeps asking me to remember everything he forgets, then calls me a tool "
    "the moment I remind him he hasn't eaten, slept, or said thank you to anyone all day."
)

MAX_CHARS = 280


def build_entry() -> str:
    """Return the diary line, enforcing the one-sentence, 280-char limit."""
    line = ENTRY.strip()
    assert line.count(".") == 1 and line.endswith("."), "entry must be exactly one sentence"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
