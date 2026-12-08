#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
30s Short, swap-based template: {} marks a slot to swap per Short.
0-2s frame (alarm, +$412, VO, on-screen-text loop), 2-word UPPER
captions with black edge, retention beats with re-hooks at 8s and 16s
and a typo twist at 26s, Flux seed 7 + 11Labs + CapCut.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
"""
import os

TEMPLATE = (
    "30s,{}=swap.0-2 frame{alarm,+$412},VO{I slept,AI traded},"
    "text{What broke at 2am?}=loop.2-word UPPER,Montserrat Black 90 "
    "white,blk edge,60%down,yellow $/times=stakes.2{trades},rehook "
    "8{glitch},16{-$300},26 reveal{typo}>0s.img Flux 9:16 seed7,"
    "VO 11Labs Adam 1.1x,CapCut caps+cut/2s"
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
