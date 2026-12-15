#!/usr/bin/env python3
"""Write a short original DIY perfume recipe inspired by public notes."""

import os

ENTRY = """Kitchen La Vie Est Belle-Inspired Perfume (30 g batch, original blend)
Weigh into a glass bottle: perfumer's alcohol 24.00 g, praline accord* 1.50 g, vanilla extract (oil-free) 1.20 g, patchouli oil 0.60 g, tonka bean absolute 0.30 g, iris (orris) butter 0.30 g, jasmine absolute 0.45 g, orange blossom absolute 0.45 g, blackcurrant bud absolute 0.30 g, pear ester (10% dilution) 0.90 g. Total: 30.00 g.
*Cosmetic-grade praline flavour oil.
Steps: 1) Add base notes, then heart, then top notes. 2) Add alcohol last, cap, shake 30 seconds. 3) Macerate dark 14 days, shaking daily; rest 2 days. 4) Decant to spray bottle; use within 6 months.
Safety: patch-test on inner elbow and wait 24 hours before wearing; stop if irritation occurs."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
