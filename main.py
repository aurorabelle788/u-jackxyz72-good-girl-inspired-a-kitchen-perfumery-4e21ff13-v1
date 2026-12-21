#!/usr/bin/env python3
"""Write a Good Girl inspired-by kitchen perfumery recipe (<=1000 chars)."""
import os
import sys

ENTRY = """Good Girl, Inspired: 30 g kitchen perfume (~20% parfum)
Inspired-by, from public notes only; not the original formula.
Weigh into a clean glass bottle (0.01 g scale):
Top: almond accord 0.80 g; coffee CO2 0.85 g
Heart: tuberose 1.10 g; jasmine sambac 0.95 g (absolutes)
Base: tonka bean 0.70 g; cacao 0.65 g; vanilla 0.95 g (absolutes)
Perfumer's alcohol (96%) 24.00 g. Total 30.00 g.
Cosmetic-grade only, never food flavourings; obey suppliers' max skin-use rates, reducing a note if needed, topping up with alcohol.
1) Add base, heart, then top, swirling after each. 2) Add half the alcohol, swirl clear, add rest, cap tightly. 3) Macerate 4 weeks cool/dark, shaking gently daily week 1, then weekly; rest 48 h, decant to a spray bottle, label date/ingredients.
Bright tuberose-jasmine over coffee-cacao, drying to sweet almond, tonka and vanilla.
Safety: wear gloves; flammable, keep from flames. Patch-test inside elbow, wait 24 h, stop if red/itchy. External use only; avoid eyes/broken skin.
"""


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
