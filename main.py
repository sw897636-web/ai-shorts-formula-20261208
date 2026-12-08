#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
30s 9:16 Short, slot-based template: {} marks a slot to fill per Short.
0-2s frame (alarm, +$412, VO, on-screen-text loop), 2-word captions,
retention beats with re-hooks at 8s and 16s, Flux + 11Labs + CapCut.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
"""
import os

TEMPLATE = (
    "30s 9:16,{}=slot.0-2 frame{alarm,+$412},VO{I slept,AI traded},"
    "text{What broke at 2am?}=loop.2-word caps,Montserrat Black 90 "
    "white,60%down,yellow $/times=stakes.2-8{trades};8-16{glitch,"
    "chart};16-26{-$300,fix};26-30{2am}>0s;rehooks 8,16.Flux 9:16,"
    "11Labs Adam 1.1x,CapCut caps,cut/2s"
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
