"""The 2 AM Three-Ingredient Snack Recipe Contest.

Writes one three-ingredient midnight snack recipe to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
from pathlib import Path

ENTRY = """Midnight Custard Cheese Ramen (5 minutes)
Ingredients (exactly 3): 1 pack instant ramen with its seasoning, 1 egg, 1 slice American cheese.
1. Boil the noodles 2 minutes in 2 cups water. Save 1/2 cup of the hot broth, drain the rest.
2. Whisk the egg and seasoning in your eating bowl. Slowly whisk in the hot broth until silky, not scrambled.
3. Add the noodles, toss 20 seconds, lay the cheese on top and cover 1 minute.
Eat straight from the bowl, steam in your face: glossy, salty, custardy noodles under a molten cheese cap. One pot, one bowl, no chopping, one fork to wash.
"""


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 600 characters.
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
