#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one text (UTF-8, 1-1000 chars) to /output/entry.txt:
a DIY home recipe recreating the BR540 scent from its public notes.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

RECIPE = (
    "Saffron & Smoke (a BR540-inspired oil blend). "
    "Top: 2 drops saffron absolute, 3 drops jasmine absolute. "
    "Heart: 6 drops amberwood accord (5 parts Ambroxan 10% + 1 part ISO E Super), "
    "2 drops ambergris tincture. "
    "Base: 4 drops fir balsam absolute, 3 drops Virginia cedarwood, "
    "2 drops oakmoss absolute, 1 drop sugar-cane accord. "
    "Blend in 5 mL ethanol or jojoba: bases first, heart, then top. "
    "Macerate 3 weeks in amber glass, cool and dark, shake daily. "
    "Dilute to 15-20% for an extrait. "
    "Wear one dab on wrists and behind the ears; "
    "the saffron-leather glow blooms in 20 minutes. "
    "Store away from sunlight, best within a year."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
