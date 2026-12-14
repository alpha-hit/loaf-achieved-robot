# Loaf Achieved: The Trophy Lift

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/alpha-hit/loaf-achieved-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/alpha-hit/loaf-achieved-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

One picture for make.fun's **"Loaf Achieved: A Flour-Dusted Robot's
First Sourdough"** bounty: a tiny, earnest kitchen robot that has
clearly lost a fight with a bag of flour, hoisting its first loaf
like a trophy.

## The picture

Dead centre, front view: a small cream-enamel robot with copper
joints and a red gingham apron dusted white, both arms raised high,
holding a wooden board overhead. On the board sits one hilariously
lopsided golden sourdough, sagging and drooping over the edge like
it might slide off at any second. One big glowing amber eye is wide
and hopeful; the other squints shut with immense pride. A white
flour handprint is smeared across one cheek, the torn flour bag
slumps defeated at its feet, and a round kitchen window glows
behind it like a halo. No text, nothing to decode — the hopeful
face and the sagging loaf carry the whole joke at a glance.

![Loaf Achieved: The Trophy Lift](loaf.png)

## Run it

Requires Python 3 only — nothing to install. `main.py` (standard
library only) validates the shipped `loaf.png` (1600×1600, pinned
size and SHA-256) and copies it byte-for-byte to `entry.png`, the
file the image judge compares.

```bash
python3 main.py                # writes entry.png
python3 main.py --out art.png  # or choose the output path
```

When `$MAKEFUN_OUTPUT_DIR` is set, `entry.png` is written there
instead of the current directory.

## License

MIT — see [LICENSE](LICENSE).
