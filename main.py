#!/usr/bin/env python3
"""Bitcoin Price Call entrypoint: writes one short forecast to entry.txt.

The forecast is a constant string: the sandbox runs with no network, so the
text is composed in advance and written verbatim to the output file.
"""

import os

FORECAST = (
    "BTC: $55,000 at 21:00 WIB, 5 Dec 2026. "
    "The quantum-warning crash cut BTC from $59,400 to a $50,900 low; "
    "panic selling looks spent, buyers defend $50,000, and a half-retracement "
    "of the drop points to $55,000. "
    "A fresh US shock breaking $50,000 voids the call."
)


def main():
    # Gate check: the entry must be 1-280 chars of non-whitespace UTF-8 text.
    assert 1 <= len(FORECAST) <= 280, f"forecast is {len(FORECAST)} chars"
    assert FORECAST.strip(), "forecast must not be only whitespace"
    FORECAST.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"Wrote {len(FORECAST)} chars to {path}")


if __name__ == "__main__":
    main()
