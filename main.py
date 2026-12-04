#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Produces a short BTC/USD forecast for 21:00 WIB (14:00 UTC) on
5 December 2026, with the case behind the number, and saves it
as entry.txt.
"""

from pathlib import Path
import os

CALL = "$54,250"
WHEN = "21:00 WIB, Dec 5"
CASE = (
    "The Dec 3 flush to $50,730 flushed leverage and left RSI at 19, deeply "
    "oversold; buyers defend $52,000. Look for a relief bounce toward $54,759 "
    "resistance, not a reclaim of $59,000."
)
INVALIDATION = "Wrong if $50,700 breaks — then $48,000 opens fast."

FORECAST = f"BTC {CALL} at {WHEN}. {CASE} {INVALIDATION}"

LIMIT = 280


def destination() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    assert 1 <= len(FORECAST) <= LIMIT, f"entry is {len(FORECAST)} chars"
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
