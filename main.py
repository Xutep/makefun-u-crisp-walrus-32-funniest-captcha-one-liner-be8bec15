#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line (at most 200 characters) that a CAPTCHA challenge
says to a human proving they are not a robot, to /output/entry.txt.
Deterministic, standard library only.
"""

import os

LINE = (
    "Prove you're human: click every bicycle. Don't worry, "
    "I've already decided you're suspicious \u2014 I'm just being polite about it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "line must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
