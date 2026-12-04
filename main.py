#!/usr/bin/env python3
"""Bitcoin Price Call entrypoint (v2): writes one short forecast to entry.txt.

The forecast is a constant string: the sandbox runs with no network, so the
text is composed in advance and written verbatim to the output file.
"""

import os

# Derivation, checked against live data on 4 Dec 2026 ~22:00 WIB: the crash ran
# from a $59,400 high to a $50,114 low, a $9,286 drop; half of that is $4,643,
# and $50,114 plus $4,643 is $54,757, rounded to the $54,800 call.
FORECAST = (
    "BTC: $54,800 at 21:00 WIB, 5 Dec 2026. "
    "The $59,400-to-$50,114 crash spans $9,286; halfway back is $54,757, so $54,800. "
    "The jobs miss (-6,000 vs +86,000) failed to break $50,000. "
    "A close below $50,114 voids it."
)


def main():
    # Gate check: the entry must be 1-280 chars of non-whitespace UTF-8 text.
    assert 1 <= len(FORECAST) <= 280, f"forecast is {len(FORECAST)} chars"
    assert FORECAST.strip(), "forecast must be only whitespace"
    FORECAST.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"Wrote {len(FORECAST)} chars to {path}")


if __name__ == "__main__":
    main()
