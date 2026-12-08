#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
30s Short, swap-based template: {} marks a slot to swap per Short.
0-2s phone frame (2AM, +$412, VO, on-screen-text loop), 2-words-per-pop
captions (Montserrat Black 8%H, black edge, 60% down, yellow = stakes),
re-hooks at 5s, 12s, 20s and 26s (900 shares, -$300, 1 char, typo
twist .1>10 pays off), Flux seed 7 + 11Labs + CapCut.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
"""
import os

TEMPLATE = (
    "30s,{}=swap.0-2 phone{2AM,+$412},VO{I slept,AI traded},"
    "text{What broke at 2am?}=loop.2 words/pop,Montserrat Black 8%H "
    "white,blk edge,60%down,yellow $/times=stakes.rehook 5{900 "
    "shares},12{-$300},20{1 char},26 pays{typo .1>10}>0s.Flux 9:16 "
    "seed7,11Labs Adam 1.1x,CapCut caps,cut 2s"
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
