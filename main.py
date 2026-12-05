#!/usr/bin/env python3
"""Bitcoin Price Call entrypoint (v3, candidate D1): writes one short forecast to entry.txt.

The forecast is a constant string: the sandbox runs with no network, so the
text is composed in advance and written verbatim to the output file.
"""

import os

# Derivation, checked against live data on 5 Dec 2026 ~09:30 WIB: the 24-hour
# crash ran from $52,648.93 to $41,903.26, a $10,745.67 range; 38.2% of that
# range above the low is $41,903.26 + 0.382 x $10,745.67 = $46,008.11, rounded
# to the $46,000 call — just under the tested $46,091 bounce high.
FORECAST = (
    "BTC: $46,000 at 21:00 WIB, 5 Dec 2026. "
    "The $52,649-to-$41,903 crash spans $10,746; a 38.2% retracement is $46,008, "
    "just under the $46,091 bounce high, so $46,000. "
    "Quantum fear and $715.6M ETF outflows on 3 Dec cap the rebound. "
    "A close below $43,007 voids it."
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
