#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = '1 KG HIGH-PROTEIN DONUTS (MAKES 24)\nDough: 1000 g high-protein flour, 430 g warm milk (38 C), 100 g beaten egg (2 large), 90 g sugar, 14 g instant yeast, 16 g fine salt, 90 g soft butter.\n1. Stir flour, milk, egg, sugar and yeast to a shaggy dough; rest 20 min - strong flour must drink first.\n2. Add salt, butter; knead 10-12 min until smooth and windowpane-thin.\n3. Proof covered 60-90 min at 25 C, until doubled.\n4. Rest 10 min, roll 1 cm thick, cut rings; proof 30-45 min until puffy - a cut ring floats in water.\n5. Fry at 175-180 C, 75 seconds per side, to deep golden; drain on a rack.\nGlaze A, vanilla: whisk 200 g icing sugar, 40 g milk, 1 tsp vanilla; dip warm donuts twice.\nGlaze B, chocolate: melt 150 g dark chocolate with 50 g butter; dip, rest 10 min.\nTips: 1) Greasy = cool oil: hold 175-180 C, thermometer-checked, fry 3-4 at a time. 2) Flat = under-proofed: wait for the float test. 3) Stale = air: glaze warm, store airtight; milk and butter keep them soft 2 days.'


def main():
    # The gate accepts 1 to 1000 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-1000")
    # The brief anchors the recipe on 1 kg of high-protein flour; if a
    # future edit drops that anchor, the entry is off-brief - refuse.
    if "1000 g high-protein flour" not in ENTRY:
        raise SystemExit("entry lost its 1 kg high-protein flour anchor")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
