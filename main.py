#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt: exactly one exact Bitcoin price
in USD for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning naming the level and flow behind that number.

The call was authored on 2026-12-06 ~12:31 WIB, when Bitcoin traded at
$43,990 (CoinGecko), down 2.16% in 24h, after a 7-day flush from $59,963 to
an intraday low of $43,042. The $44,000 level had just broken; the $43,000
shelf was the level in play for the next daily close. $43,217 sits just above
that shelf: sellers keep pressing after the breakdown, but the shelf holds
by a thread, so the close lands a little above $43,000 rather than through it.
"""

import os
import re

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $43,217, as the break below $44,000 keeps "
    "sellers pressing and the $43,000 shelf holds by a thread into the close."
)


def main() -> None:
    # The text is fixed at authoring time: the program must NOT fetch a live
    # price when it runs (the final phase re-runs it after the close), it
    # writes the call exactly as authored above.
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    # Exactly one price CALL ("at $X"); the reasoning sentence may name the
    # $44,000 / $43,000 levels it is built on. No range, no second guess.
    calls = re.findall(r"at \$\d[\d,]*", text)
    assert len(calls) == 1, f"expected exactly one price call, found {calls}"
    assert text.count(".") <= 1, "one sentence of reasoning only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
