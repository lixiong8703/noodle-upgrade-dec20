# One Packet, One Genius Upgrade

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/lixiong8703/noodle-upgrade-dec20/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/lixiong8703/noodle-upgrade-dec20/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040).

One mouth-watering sentence, at most 180 characters, naming the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

## The entry

Fry chopped kimchi until its edges caramelize and its chili juices turn glossy, then toss it through the steaming noodles for tangy, fiery crunch in every slippery, savory bite.

## Why this upgrade

A seasoning packet gives salt, heat and soft strands. Fried kimchi answers all three: fermented tang cuts the salt, caramelized edges add sweetness and crunch, and the glossy chili juices coat every strand. It is one cheap ingredient from a jar that keeps for months, chopped and fried in two minutes in one pan.

## How it was chosen

Twenty candidate sentences were measured by script for length and sentence count, then run through an elimination tournament judged in the chef brief's order: deliciousness first, then practicality for an ordinary home cook, then vivid sensory detail. The full pool, every elimination reason and the final against the strongest crowded alternative (egg yolk) are in [CANDIDATES.md](CANDIDATES.md).

## Run

```sh
python3 -P -s main.py
```

Writes the sentence as UTF-8 text to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable. The program validates its own entry before writing: single line, exactly one sentence, at most 180 characters. Output is deterministic.

## License

MIT. See [LICENSE](LICENSE).
