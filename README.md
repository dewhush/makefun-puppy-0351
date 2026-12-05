# Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/dewhush/makefun-puppy-0351/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/dewhush/makefun-puppy-0351/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

Bounty: https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8

A tiny, dependency-free program that draws one cartoon puppy and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

- Pure Python 3 standard library: shapes are rasterized with analytic
  anti-aliasing, PNG is encoded by hand with `zlib` + `struct`.
- 1024x1024 RGB PNG, well under 1 MiB.
- Deterministic: identical bytes on every run.
- No network, no randomness, no third-party packages.

## Run

```sh
python3 main.py
# or choose a directory:
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The puppy: oversized sparkly eyes, floppy ears, tiny nose, blush cheeks and a
little tongue, on a soft warm gradient.

## License

MIT
