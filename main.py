#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
30s 9:16 Short. H = hook lock (first 2 seconds), C = caption system,
R = retention beat map, T = tool chain.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
"""
import os

TEMPLATE = (
    "30s 9:16 H0-2:6am alarm,+$412;VO 'I slept. AI traded' text "
    "'What broke at 2am?'=loop.C:2-word,Montserrat Black 90 white,"
    "black stroke,60%up,yellow $/times=stakes.R:2-8 log;rehook 8 "
    "glitch,16 -$300;16-26 fix;26-30 2am reveal>6am.T:GPT-4o,"
    "ElevenLabs Adam 1.1x,Flux,CapCut caps cut/2s"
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
