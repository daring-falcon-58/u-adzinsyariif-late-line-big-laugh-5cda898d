#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes exactly one funny excuse for being late to work to /output/entry.txt.
Deterministic: no input, no network, no randomness, no time dependence.
The line is a fixed string literal; every run writes byte-identical output.

Selection (42 candidates written in-session, scored 0-5 on each of the judge's
five criteria — on-subject, twist, freshness, tightness, straight-faced believability):
the chosen line scored 21/25, tied top, and won the tie-break as the tightest
clean-angle line (60 chars) with the twist in the last word ("stairs"). Five
higher first-pass scorers were discarded after a mandatory originality check
against all 2,490 live entry titles — near-duplicates of live entries (bed-custody,
hearse/tortoise, bed counter-offer, alarm-resigned, old-office) or crowded angles
(goose-with-authority, 55 live titles). Full table: CANDIDATES.md in this repo.
"""

import os

LINE = "The elevator apologized for the delay, then took the stairs."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the competition requires 1-140 chars, exactly one
    # line. Fail loudly here instead of submitting a disqualified entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
