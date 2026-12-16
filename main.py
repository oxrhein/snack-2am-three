"""Write the 2 AM three-ingredient snack recipe entry."""

import os

ENTRY = """Peanut-Chili Noodles, 85g in 4 Minutes
Ingredients: 1 pack instant noodles (85g, seasoning saved for later), 2 tbsp peanut butter, 1 tsp chili crisp.
1. Boil the noodles 3 minutes; save 60ml of the hot water, then drain.
2. In the same pot, stir peanut butter, chili crisp and hot water into a glossy sauce.
3. Toss noodles through the sauce for 20 seconds. Eat straight from the pot: salty, spicy, sticky, done."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 600
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
