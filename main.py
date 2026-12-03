#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry (program/v1).

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. Pure standard library, deterministic,
no input, no network, no randomness.

Strategy against the judge's brief (deadpan comedy editor, pairwise,
funnier line wins):

1. First person, laptop speaking. The machine owns the line, its battery
   and its last moment — "I've been ... consider this my ..." — never a
   bystander describing a laptop.
2. A real comic turn, not a flat statement. The turn is a resignation:
   the laptop does not beg for a charger, it hands in its notice.
   Employment language applied to a dying battery is the incongruity
   that makes the line a joke instead of a status report.
3. A fresh angle. No charging cable, no "save your work", no update gag
   done straight. The fresh detail is time: the laptop claims it has
   been sitting at one percent since Tuesday, so the death is not
   sudden — it is a slow, deliberate, bureaucratic quit.
4. One breath, every word earning its place. One sentence, two clauses:
   the setup (lingering at one percent since Tuesday) and the punch
   (two-weeks notice, effective immediately). The semicolon is the
   beat between them; "effective immediately" undercuts the notice
   period itself, which is the second, smaller joke inside the line.
5. Concrete and specific. "Since Tuesday" and "two-weeks notice" are
   specific where "I'm dying" is generic — specificity is what keeps
   the line from reading like a plain statement about a dead battery.
6. Self-contained under pairwise judging. Every game is judged twice,
   once in each label order, so the line cannot lean on the opponent
   or on a setup that pays off only against a weak rival. The joke is
   complete inside the one line: setup, turn and punch all present,
   nothing left for the judge to fill in from the other entry.

Output gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only whitespace. This line is 97 characters,
ASCII, a single line, and is written with no trailing newline.
"""

import os
import sys

LINE = "I've been at one percent since Tuesday; consider this my two-weeks notice, effective immediately."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    line = LINE

    # Gate checks, enforced before anything is written.
    assert line, "entry must not be empty"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters, got %d" % len(line)
    assert all(ord(ch) < 128 for ch in line), "entry must be ASCII"
    assert line.strip(), "entry must not be only whitespace"

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # No trailing newline: the file holds exactly the one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)

    return 0


if __name__ == "__main__":
    sys.exit(main())
