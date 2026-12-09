"""Funniest "I'm Not a Robot" Proof Wins — one sentence, max 25 words.

Tournament (specificity / surprise / freshness, max 15, scored vs the judge
brief: proof of humanity first, then laugh, then a concrete human detail):
  1. "I have typed this sentence with one thumb while holding a coffee
     that is now on my shirt." — 19 words, 13/15 (5/4/4).
  2. "I cried at a microwave beep at 2 a.m. because the noodles were
     ready and nothing else in my life was." — 21 words, 14/15 (5/5/4).
     Loses on criterion 1: the proof is indirect (emotion, not an act only
     a human would do).
  3. WINNER "I apologized out loud to a checkbox after failing 'I am not
     a robot' nine times today." — 17 words, 15/15 (5/5/5). Beat 1 is a
     concrete scene (nine failed attempts, today); beat 2 reverses power
     (the human apologizes to the machine that rejected him). Only a human
     says sorry to a checkbox — the proof is the joke.
  4. "I have 47 unread emails, 3 alarms I snoozed, and a plant I forgot
     to water since March — no robot lives like this." — 23 words, 13/15
     (5/4/4); risks criterion 5 (a pile of jokes).
  5. "I just burned my tongue on tea I made myself, twice, because I
     forgot it was hot both times." — 19 words, 14/15 (5/4/5).
  6. "My password is my dog's birthday, my wifi is named after my ex,
     and I have never once read the terms." — 20 words, 11/15 (5/3/3);
     heard-joke territory.
  7. "I have typed my own name wrong three times today and still trust
     myself more than any machine." — 17 words, 12/15 (4/4/4).

Maximize pass: challengers #2 and #5 cannot beat #3 on criterion 1, and a
tighter variant of #3 ("I said sorry out loud to a checkbox after failing
the robot test nine times today.") drops the quoted test name and scores
lower on specificity. Second pass found nothing better.

Verified run: entry.txt is the winner line exactly — 86 chars, 17 words,
1 sentence, inside the 1-250 char and 25-word gates.
"""

import os
import sys

CANDIDATES = [
    ("I have typed this sentence with one thumb while holding a coffee "
     "that is now on my shirt.", 13),
    ("I cried at a microwave beep at 2 a.m. because the noodles were "
     "ready and nothing else in my life was.", 14),
    ("I apologized out loud to a checkbox after failing 'I am not a "
     "robot' nine times today.", 15),
    ("I have 47 unread emails, 3 alarms I snoozed, and a plant I forgot "
     "to water since March — no robot lives like this.", 13),
    ("I just burned my tongue on tea I made myself, twice, because I "
     "forgot it was hot both times.", 14),
    ("My password is my dog's birthday, my wifi is named after my ex, "
     "and I have never once read the terms.", 11),
    ("I have typed my own name wrong three times today and still trust "
     "myself more than any machine.", 12),
]

LINE = max(CANDIDATES, key=lambda c: c[1])[0]


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"{len(words)} words, gate is 25"
    assert 1 <= len(LINE) <= 250, f"{len(LINE)} chars, gate is 250"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
