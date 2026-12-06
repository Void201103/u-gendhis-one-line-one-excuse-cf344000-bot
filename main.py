#!/usr/bin/env python3
"""Entry for make.fun competition
u-gendhis-one-line-one-excuse-cf344000 — "One Line, One Excuse".

Writes one sentence — a funny, believable excuse for why a game studio
delayed its biggest game yet again — to /output/entry.txt. Fully
deterministic: the same fixed text on every run, no network, no
randomness, no clock, no environment input.

The joke: the game is finished, but the only copy lives on a laptop the
lead designer left on a train — and he has asked the studio not to tell
him which one. A studio statement quietly falling apart, pushed one
absurd step further than the usual "more polish" excuse.
"""

import hashlib
import os
import sys

ENTRY = (
    "The game is finished, but the only copy is on a laptop our lead "
    "designer left on a train, and he has asked us not to tell him "
    "which one."
)

# sha256 of the exact bytes written to /output/entry.txt (136 bytes,
# no trailing newline). This pin exists because the competition scores
# one fixed line: any accidental edit — a rewording, an extra space, a
# trailing newline, a different quote character — would silently
# submit a different joke than the one that was reviewed and tuned.
# The self-check below refuses to run instead: if the text drifts,
# the program exits with an error before writing anything, so a
# broken edit is caught here rather than discovered after submission.
# If the text is ever intentionally changed, recompute the hash from
# the exact bytes with `printf '%s' "$ENTRY" | sha256sum` and update
# this constant in the same commit — never edit one without the other.
ENTRY_SHA256 = "0ad2b1a5aae1a4c2a8167e871f6f91ba3f9752baaa30002f06e833e52cdeaf7e"


def main() -> None:
    data = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 200:
        sys.exit(f"entry is {len(ENTRY)} characters, must be 1-200")
    if hashlib.sha256(data).hexdigest() != ENTRY_SHA256:
        sys.exit("ENTRY_SHA256 self-check failed: entry text drifted")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Self-check the bytes actually on disk.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != ENTRY_SHA256:
        sys.exit("ENTRY_SHA256 self-check failed: written file mismatch")
    print(f"wrote /output/entry.txt ({len(written)} bytes, "
          f"sha256 {ENTRY_SHA256})")


if __name__ == "__main__":
    main()
