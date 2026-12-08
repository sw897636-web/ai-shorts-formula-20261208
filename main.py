#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
H = hook lock (first 2 seconds), C = caption system, R = retention beat map,
T = tool chain, S = series carry-over of the three locks.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
"""
import os

TEMPLATE = (
    "H:0-2s 06:00 alarm,bal up,VO'I slept,it traded',loop=02:00 broke. "
    "C:2-word Impact 72 bottom,yellow $/times=eyes stop. "
    "R:02:00/03:30/05:00 1 line each,8s glitch rehook,10-25s fix,"
    "25-30s bal+Q loops back. "
    "T:AI script,AI voice,auto caps,CapCut 9:16 30fps. "
    "S:same alarm,caps,rehook."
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
