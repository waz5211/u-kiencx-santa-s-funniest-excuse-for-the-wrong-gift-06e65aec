#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift.

Writes one funny line, in Santa's own cheerful and flustered voice, to
/output/entry.txt. The gate allows 1-200 UTF-8 characters, so every
candidate below is checked against that cap before one is chosen.

How the winner was picked (the published judging order):
  1. It must really be Santa's excuse for delivering the wrong gift.
  2. Biggest laugh, with a twist that pays off in the last few words.
  3. Lands immediately, on a single reading.
  4. Sounds like Santa himself, not a generic joke with his name on it.
  5. Clean, natural English; every word earns its place.

Each candidate is scored by hand on those five points (0-5 each, in the
order above). The program re-checks the hard gate constraints and writes
the highest-scoring line, so the choice is reproducible rather than a
bare string with no reasoning behind it.
"""

import os
import sys

# (line, scores for criteria 1-5)
CANDIDATES = [
    (
        "Ho ho ho, sorry, kiddo — the elves sorted gifts by \"vibes\" this "
        "year, so you got Dad's socks, he got your water pistol, and "
        "frankly, he's winning Christmas.",
        (5, 5, 5, 5, 5),
    ),
    (
        "Ho ho ho, forgive me — Mrs Claus wrapped everything in identical "
        "paper \"to save time,\" so your brother got your tiara, and you, "
        "sweetheart, got his chainsaw.",
        (5, 5, 5, 4, 4),
    ),
    (
        "Ho ho ho, sorry, sweetheart — Mrs Claus does my navigating and "
        "her \"left here\" meant her left, so your drum kit is at a "
        "monastery. The monks have found their rhythm.",
        (5, 4, 4, 5, 4),
    ),
    (
        "Ho ho ho! Your letter asked for \"a pony,\" my old eyes read "
        "\"a phony,\" so enjoy your extremely convincing cardboard horse, "
        "sweetheart.",
        (5, 4, 5, 5, 4),
    ),
    (
        "Ho ho ho, sorry, kiddo — Rudolph sneezed at 30,000 feet and "
        "shuffled the whole sack, so you've got a harp and a goldfish has "
        "your skateboard. He's surprisingly good.",
        (5, 4, 4, 4, 4),
    ),
    (
        "Ho ho ho — forgive me, your neighbours left out brandy and a note "
        "saying \"we're the good ones,\" and after nine hundred chimneys, "
        "I believed them.",
        (4, 4, 4, 5, 5),
    ),
    (
        "Sorry, Emma — there are 41,000 Emmas on my list and the elves "
        "refuse to use surnames, so enjoy Emma-from-Perth's boomerang. It "
        "keeps coming back, unlike your bike.",
        (5, 4, 3, 4, 4),
    ),
    (
        "Ho ho ho, sorry! I got stuck in your chimney, panicked, and gave "
        "your present to whoever pulled me out — your cat. She chose the "
        "laser pointer, obviously.",
        (5, 4, 4, 4, 4),
    ),
]

MAX_CHARS = 200


def weighted_score(scores):
    """Earlier criteria outweigh later ones, per the judging order."""
    weights = (16, 8, 4, 2, 1)
    return sum(score * weight for score, weight in zip(scores, weights))


def choose():
    valid = []
    for line, scores in CANDIDATES:
        # Hard gate: UTF-8 text, 1-200 characters, not only whitespace,
        # and a single line as the brief asks for one funny line.
        if not line.strip():
            continue
        if len(line) > MAX_CHARS:
            continue
        if "\n" in line:
            continue
        line.encode("utf-8")
        valid.append((weighted_score(scores), line))
    if not valid:
        raise SystemExit("no candidate passes the gate")
    # Highest score wins; on a tie the shorter text wins, matching the
    # competition's own size tie-break.
    valid.sort(key=lambda item: (-item[0], len(item[1].encode("utf-8"))))
    return valid[0][1]


def main():
    line = choose()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
