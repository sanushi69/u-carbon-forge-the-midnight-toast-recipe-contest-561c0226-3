#!/usr/bin/env python3
"""Midnight Harissa-Hummus Toast — entry 3 for The Midnight Toast Recipe Contest.

Writes one short toast recipe to /output/entry.txt, per the kit's RULES.txt:
one slice of bread, at most four ordinary pantry ingredients.
"""

import os

RECIPE = (
    "One thick slice of sourdough, toasted until the edges crackle and the "
    "middle stays chewy. "
    "Spread it edge to edge with 3 tablespoons of creamy hummus, then swirl "
    "in 1 teaspoon of harissa so the red paste ribbons through the pale gold. "
    "Pile on a small handful of pickled red onion for a sharp pink crunch, "
    "and finish with a drizzle of the pickle brine. Smoky, spicy, tangy, "
    "creamy \u2014 no pan, no waiting, gone in four bites at 2 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
