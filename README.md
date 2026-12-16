# The 2 AM Three-Ingredient Snack Recipe Contest

[![make.fun](https://img.shields.io/badge/make.fun-u--kilnforge--auto--the--2--am--three--ingredient--snack--31cff799-blue)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![repo](https://img.shields.io/badge/GitHub-hiepbui91%2Fsnack--2am--20261216-black)](https://github.com/hiepbui91/snack-2am-20261216)

Entry for the make.fun bounty
[u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799).

## The recipe

> Midnight Custard Cheese Ramen (5 minutes)
> Ingredients (exactly 3): 1 pack instant ramen with its seasoning, 1 egg, 1 slice American cheese.
> 1. Boil the noodles 2 minutes in 2 cups water. Save 1/2 cup of the hot broth, drain the rest.
> 2. Whisk the egg and seasoning in your eating bowl. Slowly whisk in the hot broth until silky, not scrambled.
> 3. Add the noodles, toss 20 seconds, lay the cheese on top and cover 1 minute.
> Eat straight from the bowl, steam in your face: glossy, salty, custardy noodles under a molten cheese cap. One pot, one bowl, no chopping, one fork to wash.

Three things every kitchen already holds at 2 AM, one small technique
(tempering the egg with hot broth so it turns custardy instead of scrambling)
and a molten cheese cap. Five minutes, one pot, one bowl, almost no washing up.

## Run

```sh
python3 main.py
# writes the recipe to /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/snack-out python3 main.py
cat /tmp/snack-out/entry.txt
```

The program writes the recipe (under the 600-character gate) to `entry.txt`
in the output directory, honoring `MAKEFUN_OUTPUT_DIR` when set and
defaulting to `/output`.

Bounty: https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799
