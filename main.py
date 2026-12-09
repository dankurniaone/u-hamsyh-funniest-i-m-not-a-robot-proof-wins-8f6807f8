#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" proof: one sentence, max 25 words.

The proof works by mechanism, not assertion: the CAPTCHA choice itself
is the evidence. A robot can click a bicycle; only a human clicks it
because his grandma rode one exactly like it to market every Sunday.
"""
import os

LINE = (
    "I clicked the bicycle with the wicker basket because my grandma "
    "rode one exactly like it to market every Sunday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 250, "gate: 1-250 chars"
    assert len(LINE.split()) <= 25, "gate: max 25 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
