#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one tight Bitcoin outlook (677 characters) to /output/entry.txt.
Pure standard library, no network: the text is fixed at build time from
live market data checked on 7 December 2026 (BTC ~$47,000, +7% in a day
after a weekend flush to $40,953; record $6.2bn November ETF outflows;
Fed decision 8-9 December with a 25bp hike ~96% priced).
"""

import os

ENTRY = (
    "Bitcoin is $47,000 on 7 December, up 7% in a day after a weekend flush "
    "to $40,953, its lowest since January 2024. The flush liquidated $3.9bn "
    "of leverage \u2014 forced selling is spent, but the trend is still down "
    "38% in a month. What matters into Christmas: the Fed's 8\u20139 December "
    "meeting, where a 25bp hike is ~96% priced and only hawkish 2027 "
    "guidance can hurt; spot ETF flows, after a record $6.2bn November "
    "outflow and $1.4bn more in early December; and thin holiday liquidity, "
    "which exaggerates every move. Call: $49,000 on Christmas Day, range "
    "$43,000\u2013$55,000, confidence 55%. Wrong if the Fed guides to more "
    "2027 hikes or weekly ETF outflows pass $1bn \u2014 then $40,000 breaks."
)


def validate(text):
    """Gate self-check: the sealed scorer wants UTF-8 text of 1-800 chars,
    not only white space. Normalise runs of whitespace first so the count
    the grader sees is the count we checked."""
    text = " ".join(text.split())
    if not text:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-800")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} UTF-8 bytes")


if __name__ == "__main__":
    main()
