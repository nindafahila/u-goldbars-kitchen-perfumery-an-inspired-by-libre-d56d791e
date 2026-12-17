#!/usr/bin/env python3
"""u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e -- make.fun entry for "Kitchen Perfumery: An Inspired-by Libre Recipe".

The entry text is every Libre note family is present in grams for one 10 g bottle (lavender, mandarin, blackcurrant, petitgrain; lavender, orange blossom, jasmine; musk, vanilla, cedar, ambergris accord), with simple mixing, 14-day maceration, and one patch-test safety note a beginner can follow at a kitchen table.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 724 characters, inside the gate of 1 to 800.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "Libre-inspired kitchen perfume, one 10 g bottle (original blend)\nTop: lavender oil 0.60 g, mandarin oil 0.40 g, blackcurrant bud absolute 0.10 g, petitgrain oil 0.25 g.\nHeart: lavender absolute 0.35 g, orange blossom absolute 0.30 g, jasmine absolute 0.20 g.\nBase: synthetic musk 0.50 g, vanilla absolute 0.30 g, cedarwood oil 0.25 g, ambergris accord 0.15 g.\nCarrier: perfumer's alcohol 6.60 g. Total: 10.00 g.\nMixing: stir base, heart, then top in a clean glass vial; add the alcohol, cap, and shake 30 seconds.\nMaceration: rest 14 days in a dark cupboard, shaking daily; rest 48 hours more, then decant into a spray bottle.\nPatch test: dab one drop inside the elbow, wait 24 hours, and stop if redness or itching appears."


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
