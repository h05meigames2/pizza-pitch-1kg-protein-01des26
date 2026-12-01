#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. No network access, no arguments, deterministic output.

Protein maths (total ingredients ~1000 g):
  dough:  250 g flour (~10 g protein / 100 g)        ->  25 g
          200 g Greek yogurt (~10 g / 100 g)        ->  20 g
  sauce:  100 g tomato sauce                         ->   ~0 g
  cheese: 150 g low-fat mozzarella (~24 g / 100 g)   ->  36 g
  topping: 150 g chicken breast (~31 g / 100 g)      ->  46 g
          150 g peppers and mushrooms               ->   ~0 g
  Total protein: 25 + 20 + 36 + 46 = 127 g in a 1 kg pizza.
"""

import os

PITCH = (
    "One kilo of pizza. 127 grams of protein. No diet-pizza sadness. "
    "The dough: 250 g flour kneaded with 200 g Greek yogurt \u2014 soft, "
    "chewy, 45 g of protein before a topping lands. Then 100 g "
    "tomato sauce, 150 g low-fat mozzarella melting golden, "
    "150 g chicken breast and 150 g peppers and mushrooms. "
    "The maths: flour 25 g, yogurt 20 g, chicken 46 g, mozzarella 36 g "
    "\u2014 127 g of protein in a whole kilo of pizza. Bake 15 minutes at "
    "220\u00b0C in a home oven until the crust crackles and the cheese "
    "bubbles. Shop-bought ingredients, one tray, one sitting. A whole "
    "pizza, built like a meal, eaten like a feast."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} outside gate 1-600"
    assert text.strip(), "pitch must not be whitespace only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
