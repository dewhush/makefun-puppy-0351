# Cutest Puppy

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
