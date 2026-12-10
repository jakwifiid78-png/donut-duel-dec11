"""Donut recipe entry: brown-butter miso honey donuts."""

import os

# Recipe lines, joined at write time.
PARTS = [
    "Brown-Butter Miso Honey Donuts (makes 12)",
    "Dough: 500g bread flour, 60g sugar, 10g instant yeast, 8g fine salt, 240ml milk warmed to 40C, 2 large eggs, 60g soft unsalted butter, 1 tsp vanilla.",
    "1. Whisk flour, sugar, yeast, salt. Add milk, eggs, vanilla; knead 5 minutes. Add butter gradually, knead 8 more minutes until smooth and elastic.",
    "2. Cover, rise somewhere warm 60 minutes, until doubled.",
    "3. Roll on floured surface to 1.5cm thick. Cut 8cm rings with 3cm holes. On a floured tray, cover and proof 30 minutes until puffy.",
    "4. Heat 1 litre neutral oil to 175C. Fry 3-4 at a time, 60-75 seconds per side, until deep golden, holding oil near 175C. Drain on a rack 5 minutes.",
    "Glaze: melt 80g butter over medium heat until amber and nutty, 3-4 minutes. Off heat, whisk in 200g icing sugar, 3 tbsp milk, 1 tbsp honey, 1 tsp white miso, pinch of salt. Dip warm donuts; rest 10 minutes to set.",
]
ENTRY = "\n".join(PARTS)


def write_output():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_output()
