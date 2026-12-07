"""Christmas Day Bitcoin Call entry.

Writes the chosen BTC forecast to /output/entry.txt.
Forecast drafted from market facts verified on 7 Dec 2026.
"""

import os

# One sentence per part; joined with single spaces.
# Gate: entry.txt must be 1-800 chars of UTF-8 text; the joined text is 793 chars.
# Falsification is explicit: a close below $41,500 or another $1bn of ETF outflows
# before 15 Dec proves the call wrong.
PARTS = [
    "Bitcoin trades near $47,000 on 7 Dec, up 7% after falling from $59,642 on 3 Dec to $41,541 on 5 Dec, a 30% slide in 45 hours that liquidated $2.2bn of longs and pushed the Fear & Greed Index to 8, extreme fear.",
    "The flush cleared leverage: futures open interest fell 18% in dollars from 30 Nov to 4 Dec and funding reset near neutral, so no crowded long is left to unwind.",
    "US spot ETFs lost a record $6.2bn in November, but they took in $190.2m on 2 Dec, showing demand near $45,000.",
    "The Fed is priced to hike 25bp to 4.00-4.25% on 9 Dec, and November CPI lands 10 Dec.",
    "A cleared-out market with buyers under $45,000 grinds back to the round number.",
    "Call: $50,000 on Christmas Day, range $44,000-55,000, confidence 60%.",
    "Wrong if BTC closes below $41,500 or ETFs lose another $1bn before 15 Dec.",
]

TEXT = " ".join(PARTS)


def main() -> None:
    assert 1 <= len(TEXT) <= 800, f"entry length {len(TEXT)} outside gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
