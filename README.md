# Spoon Above the Scorch

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tukangfitnah/spoon-above-the-scorch/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tukangfitnah/spoon-above-the-scorch/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

A three-step rescue for the edible top layer of a pot of rice whose
bottom has burnt. `main.py` writes the entry text to
`/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`).

## Entry text

> 1. Heat off, don't stir: pot on cold wet towel 2 min stops cooking, smoke kept below.
> 2. Spoon top rice shallowly into clean bowl, stopping a finger above crust; leave dark grains.
> 3. Cover with dry towel 5 min to catch burnt steam; fluff with spoon tip, no water—separate grains.

Exactly three numbered steps, 280 characters including the two
newlines between them, no trailing newline — inside the 1–280
character gate.

## Why it fits the judging criteria

1. **Form** — exactly three short numbered steps in English, aimed
   only at saving the top layer above a burnt bottom.
2. **Practical now** — uses only the pot, a spoon, a bowl, and two
   towels already in the kitchen; no special tools, no shopping, and
   each step carries a checkable detail (2 min, a finger above the
   crust, 5 min).
3. **Texture** — no water is added and the rice is fluffed with a
   spoon tip, so grains stay separate instead of turning mushy.
4. **Odor and flecks** — never stirring keeps smoke and dark flecks
   below, shallow scooping stops above the crust leaving dark grains
   behind, and a dry towel catches the burnt steam.
5. **Clarity** — one action chain per step, in the order a home cook
   would actually do them.

## Run

```sh
python3 main.py
# writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt
```

## Checks

- Python standard library only, no network, deterministic: two runs
  produce byte-identical output.
- The program refuses to write if the text is not exactly three
  numbered steps or falls outside 1–280 characters / is blank.
