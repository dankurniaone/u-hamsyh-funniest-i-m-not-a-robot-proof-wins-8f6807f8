#!/usr/bin/env python3
"""Funniest I'm-Not-a-Robot Proof Wins, round 2.

Mechanism change from round 1: the old line reported a failure
(apologized to a checkbox after failing nine times). This one proves
humanity with a body doing body things: sneeze on the keyboard,
mistype your own name, blame the cat. An agent can claim a failed
test; it cannot claim a sneeze. Three beats escalate, the last one
flips the power: the checkbox ends up believing the human.
"""
import os

# Gate: one sentence, at most 25 words, 1-250 chars in entry.txt.
# This line is 21 words / 117 chars. Any future round-3 fix must keep
# the sneeze beat (the bodily proof) and change the escalation, not the proof.
LINE = "I sneezed on the keyboard, mistyped my own name twice, blamed the cat, and the checkbox finally believed I was human."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
