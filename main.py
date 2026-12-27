"""Write the one-line pancake recipe to /output/entry.txt."""

import os

LINE = (
    "Mix 2c flour, 2tsp baking powder, ½tsp soda, 1c buttermilk, "
    "¾c sourdough discard, 2 eggs, 3tbsp butter; rest 10min, fry med-low, "
    "flip when bubbles pop, so bites crack tangy crust over tender middles."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
