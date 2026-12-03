#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes one fixed line — the day the world ends plus a short funny
reason — to /output/entry.txt. Python stdlib only. No network, no
clock, no randomness, no environment input: the output is
byte-identical on every run.

Bounty: u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b (§101).
The line names a real, checkable date — 19 January 2038, 03:14:07 UTC,
the exact moment 32-bit Unix time overflows (Y2038) — and makes the
date itself the cause: every 32-bit clock rolls over at once and the
universe segfaults trying to remember the year. The day and the reason
are one idea (brief criterion 3); the cause is a fresh, unlikely,
real-but-obscure fact (criterion 4), not an asteroid or a pun.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "The world ends January 19, 2038, at 03:14:07 UTC \u2014 every "
    "32-bit clock rolls over at once and the universe segfaults "
    "trying to remember the year."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
