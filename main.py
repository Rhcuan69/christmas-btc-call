#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one tight Bitcoin outlook to /output/entry.txt (1-800 chars).
Pure stdlib; no network access; the forecast text is fixed at write time.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,500 on 8 December, after falling from $60,700 "
    "on 1 December to $40,700 on 5 December, its lowest since January "
    "2024, a ninth weekly loss tying the 2022 record. The "
    "washout came from spot ETF outflows of $716m on 3 December and "
    "$536m on 4 December, plus a looming Fed rate hike; Standard "
    "Chartered cut its end-2026 target to $60,000 from $100,000. Yet "
    "the bounce to $47,500 on 7 December (+2.7%) shows sellers exhausted "
    "near $41,000, with cumulative ETF inflows still near $50bn. With "
    "17 days to Christmas, I expect a relief rally that stalls below "
    "the December highs. Christmas Day call: $52,000, range "
    "$44,000-$58,000, confidence 55%. Assumes ETF outflows slow and the "
    "Fed does not hike in December. Wrong if BTC closes below $41,000 "
    "or ETF outflows exceed $1bn in a week."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
