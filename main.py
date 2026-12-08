#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
25s Short, swap-based template: {} marks a slot to swap per Short.
0-2s phone frame (+$412, VO, on-screen-text loop "What broke?"),
2-word pop captions (Montserrat Black 8%H, 60% down, yellow $ = stakes),
re-hooks at 5s, 10s, 15s and 20s (900 shares, -$300, meant 9, typo
twist 9>900 pays off), Flux dev seed 7 'phone,dark' + Kling zoom +
11Labs + CapCut.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
"""
import os

TEMPLATE = (
    "25s,{}=swap.0-2 phone{+$412},VO{I slept,AI traded},"
    "txt{What broke?}=loop.2-word pop,Montserrat Black 8%H "
    "white,60%down,yellow $=stakes.rehook 5{900 shares},10{-$300},"
    "15{meant 9},20 pays{9>900 typo}>0s.Flux dev 9:16 seed7"
    "'phone,dark',Kling zoom,11Labs Adam 1.1x,CapCut caps,cut 2s"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEMPLATE
    assert 1 <= len(text) <= 280, "entry is %d chars" % len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
