#!/usr/bin/env python3
"""Wi-Fi router confession, at most 280 characters (kit gate).

Judge brief: one-line confession of why it dies at the worst moment
every night; specific and absurd grudge from surviving movie nights,
deadpan; funny punchline; surprising; short enough for two seconds.

Candidates considered:
1. Dying at the plot twist as a lunch break -- already the obvious
   angle in this field, and the confession has no grudge behind it.
2. Embarrassment over a silly network name and a weak password --
   specific, but it explains shame, not the nightly worst moment.
3. Four hundred movie nights of hearing the same whispered
   "buffering?" -- a grudge only this router could hold, and dying
   at the reveal becomes revenge with a deadpan last clause.
Option 3 wins: movie-night history first, motive revealed at the end.
"""
import os
import sys

LINE = (
    "After 400 movie nights of you whispering 'buffering?' at me, "
    "I die at the reveal every night just to hear something new."
)
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
