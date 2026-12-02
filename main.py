"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt.
The recipe is built on one pound (453 g) each of flour, butter, sugar,
eggs and very ripe bananas, with every amount repeated in grams, mixing
and baking steps with times and temperatures, two variation ideas and
three fail-proof tips. Deterministic: the same text every run.
"""

import os

ENTRY = (
    "One Pound Banana Cake\n"
    "\n"
    "Beat 1 lb (453 g) soft butter with 1 lb (453 g) sugar for 4 minutes "
    "until pale and fluffy. Mash 1 lb (453 g) very ripe, black-spotted "
    "bananas with 1 tsp vanilla. Beat in 1 lb (453 g) eggs, about 8, one "
    "at a time. Fold in 1 lb (453 g) flour with 1 tsp baking powder and "
    "1/2 tsp salt, then the bananas, just until no flour shows. Pour into "
    "a greased 9-inch round pan. Bake at 350°F (175°C) for 55-60 minutes, "
    "until golden and a skewer comes out clean. Cool 15 minutes, then turn "
    "out. The crumb is tender, buttery and moist, smelling of warm banana, "
    "brown butter and caramel in every golden bite.\n"
    "\n"
    "Variations: fold in 100 g dark chocolate chips; or swirl in 2 tbsp "
    "cinnamon and top with sliced banana.\n"
    "\n"
    "Tips: (1) Use bananas black all over for the deepest flavour. "
    "(2) Cream the butter and sugar fully so the cake rises evenly. "
    "(3) Do not overmix once the flour is in, or the crumb turns tough.\n"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
