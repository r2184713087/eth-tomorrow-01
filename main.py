#!/usr/bin/env python3
"""Write one ETH forecast for tomorrow to /output/entry.txt.

ETH Tomorrow: Sharpest Price Call Wins $3 ($3, ends 2026-12-07 00:40 CST):
one short forecast for where ETH trades over the next day — a price call,
a thesis with a specific mechanism, and a checkable invalidation level.
Gate: 1 to 600 characters. Judge: blind head-to-head, sharpest reasoning
wins, not the call that lands closest.

Fresh context (2026-12-06 ~12:50 CST): ETH ~$1,390, down ~16% in a week
after a flush to $1,243 on Dec 4; $600M of leveraged longs liquidated;
US spot ETH ETFs saw $70M net outflows on Dec 4; nearest big
short-liquidation cluster sits near $1,495; pivot $1,312, support $1,276.
"""
import os

LINE = (
    "Call: ETH $1,450 by tomorrow's close, from ~$1,390 now. Thesis: the "
    "$1,243 flush did the market's dirty work — $600M of leveraged longs "
    "liquidated in one sweep, and ETH has since reclaimed the $1,312 pivot "
    "while the nearest big short-liquidation cluster sits at $1,495, so the "
    "path of least resistance is up as trapped shorts cover into Monday's "
    "thin book. Invalidation: a daily close below $1,276 — that breaks "
    "the pivot reclaim and reopens $1,243."
)

def main() -> None:
    assert 1 <= len(LINE) <= 600, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
