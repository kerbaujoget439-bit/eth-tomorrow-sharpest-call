#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call — make.fun bounty entry.

Writes one finished ETH forecast for tomorrow to /output/entry.txt.
Pure standard library, no network access, no reads outside this repo:
the forecast is a constant written at build time.
"""

import os

ENTRY = (
    "ETH reclaims $1,450 tomorrow. The $3.76B liquidation on Dec 4 was the "
    "flush: leveraged longs are already out, ETH swept $1,243 and held "
    "above $1,300, and the $155M spot-ETF outflow on Dec 3 is spent flow, "
    "not fresh supply. With open interest reset, the only sellers left are "
    "the shorts who faded the reclaim \u2014 their covering is the fuel "
    "that carries ETH back through the $1,414 open toward $1,450. Wrong if "
    "ETH closes below $1,243: the sweep failed and the sellers never left."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
