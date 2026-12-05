#!/usr/bin/env python3
"""Bitcoin Price Call: one number, one case.

The call is a 38.2% retracement of the capitulation leg from the
$52,449 daily open down to the twice-tested $42,000 low:
42000 + 0.382 * (52449 - 42000) = 42000 + 3992 = 45992.
"""

import os

# Two tests of the same low say sellers ran out there, so I price the bounce off that floor.
OPEN = 52_449
DOUBLE_LOW = 42_000
YESTERDAY_CLOSE = 45_500
RETRACEMENT = 0.382


def build_entry() -> str:
    leg = OPEN - DOUBLE_LOW
    bounce = round(RETRACEMENT * leg)
    call = DOUBLE_LOW + bounce
    return (
        f"${call:,} at 21:00 WIB (14:00 UTC) 5 Dec 2026. "
        f"BTC double-bottomed at ${DOUBLE_LOW:,} after capitulating "
        f"from the ${OPEN:,} open; a 38.2% retracement of that "
        f"${leg:,} leg is ${DOUBLE_LOW:,}+${bounce:,}. "
        f"Reclaiming yesterday's ${YESTERDAY_CLOSE:,} close confirms buyers. "
        f"Invalid on a break below ${DOUBLE_LOW:,}."
    )


def main() -> None:
    text = build_entry()
    assert len(text) <= 280, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"{len(text)} chars -> {path}")


if __name__ == "__main__":
    main()
