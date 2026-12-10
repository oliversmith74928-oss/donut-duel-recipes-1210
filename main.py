"""Donut Duel entry: writes the Classic Glazed Yeast Donuts recipe to entry.txt."""

import os

ENTRY = """Classic Glazed Yeast Donuts (makes 12). Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g salt, 2 eggs, 240ml warm milk (40C), 60g soft butter. Mix and knead 8 min until smooth. Rise 1 hr until doubled. Roll 1.5cm thick, cut 8cm rings, rest 30 min. Fry in oil at 175C, 60 sec per side until golden. Drain 2 min. Glaze: 150g icing sugar, 3 tbsp milk, 1 tsp vanilla; whisk smooth, dip warm donuts, set 10 min."""


def entry_path(out_dir):
    return os.path.join(out_dir, "entry.txt")


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(entry_path(out_dir), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
