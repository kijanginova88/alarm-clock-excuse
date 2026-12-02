#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line — the funniest excuse an alarm clock can give for failing to
wake its owner, spoken by the clock itself — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows at most 100 characters; this line is 66 characters.
"""

import os

ENTRY = "I rang. You hit snooze. We both know who the real villain is here."

MAX_LEN = 100  # bounty gate: a single line, at most 100 characters


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= MAX_LEN, f"entry must be 1-{MAX_LEN} chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
