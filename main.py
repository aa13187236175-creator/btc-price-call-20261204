#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case entry.

Writes one short BTC/USD forecast for 21:00 WIB (14:00 UTC) on
5 December 2026, with the reasoning behind the number, to
/output/entry.txt.
"""

import os

CALL = "$54,250"
WHEN = "21:00 WIB, Dec 5"
CASE = (
    "The Dec 3 flush to $50,730 flushed leverage and left RSI at 19, "
    "deeply oversold; buyers defend $52,000. Expect a relief bounce "
    "toward $54,759 resistance, not a reclaim of $59,000."
)
INVALIDATION = "Wrong if $50,700 breaks — then $48,000 opens fast."

TEXT = f"BTC {CALL} at {WHEN}. {CASE} {INVALIDATION}"

# The gate allows 1 to 280 characters; fail loudly instead of writing
# an entry the scorer would refuse.
MAX_CHARS = 280


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
