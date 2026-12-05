# Strategy — Cutest Puppy

## Goal
Draw one cute cartoon puppy face as a 1024x1024 PNG, deterministically, with
zero dependencies, inside the harness limits (1 CPU, 512 MiB).

## Approach
- Pure Python 3 standard library only (`math`, `os`, `struct`, `zlib`).
- The puppy is composed from analytic shapes (ellipses for head, ears, muzzle,
  eyes, nose, tongue; rotated ellipses for floppy ears) rasterized into an RGB
  byte buffer with analytic anti-aliasing: each shape's coverage is computed
  from its signed distance so edges blend smoothly instead of aliasing.
- Alpha compositing (`blend`) layers shapes back-to-front: background, ears,
  head, muzzle, features, highlights.
- The PNG is encoded by hand: IHDR/IDAT/IEND chunks with `zlib` compression and
  CRCs via `struct`, so no imaging library is needed.
- Deterministic: no clock, no randomness, no network — identical bytes every
  run, so the judged image is exactly the image tested locally.

## Iteration notes
- Iteration 1 used round bear-like ears; review found them ambiguous, so
  iteration 2 switched to long floppy ears, which read instantly as "puppy".
- Colors are flat cartoon fills with soft shading ellipses for depth; the face
  fills most of the frame so it stays readable at thumbnail size.

## Output contract
Writes `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`),
1024x1024 RGB PNG, well under 1 MiB.
