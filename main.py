#!/usr/bin/env python3
"""Draw one cute cartoon puppy to $MAKEFUN_OUTPUT_DIR/entry.png.

Pure Python stdlib: shapes are rasterized with analytic anti-aliasing into an
RGB byte buffer, then encoded as a PNG with zlib. Deterministic, no network.
"""
import math
import os
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def blend(x, y, rgb, a):
    """Alpha-composite rgb into the canvas at integer pixel (x, y)."""
    if a <= 0 or not (0 <= x < W and 0 <= y < H):
        return
    if a > 1:
        a = 1.0
    a8 = int(a * 255)
    ia = 255 - a8
    i = (y * W + x) * 3
    buf[i] = (rgb[0] * a8 + buf[i] * ia) // 255
    buf[i + 1] = (rgb[1] * a8 + buf[i + 1] * ia) // 255
    buf[i + 2] = (rgb[2] * a8 + buf[i + 2] * ia) // 255


def ellipse(cx, cy, rx, ry, rgb, rot=0.0, alpha=1.0, feather=1.2):
    """Filled (optionally rotated) ellipse with a soft edge `feather` px wide."""
    ca, sa = math.cos(rot), math.sin(rot)
    rmin = min(rx, ry)
    pad = feather * 2 + 2
    x0, x1 = max(0, int(cx - max(rx, ry) - pad)), min(W - 1, int(cx + max(rx, ry) + pad))
    y0, y1 = max(0, int(cy - max(rx, ry) - pad)), min(H - 1, int(cy + max(rx, ry) + pad))
    for y in range(y0, y1 + 1):
        dy = y + 0.5 - cy
        for x in range(x0, x1 + 1):
            dx = x + 0.5 - cx
            u = (dx * ca + dy * sa) / rx
            v = (-dx * sa + dy * ca) / ry
            q = math.sqrt(u * u + v * v)
            a = (1.0 - q) * rmin / feather + 0.5
            if a > 0:
                blend(x, y, rgb, (a if a < 1 else 1.0) * alpha)


def stroke(points, width, rgb, alpha=1.0):
    """Round-capped polyline stroke (cute hand-drawn mouth lines)."""
    r = width / 2.0
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        x0 = max(0, int(min(ax, bx) - r - 2))
        x1 = min(W - 1, int(max(ax, bx) + r + 2))
        y0 = max(0, int(min(ay, by) - r - 2))
        y1 = min(H - 1, int(max(ay, by) + r + 2))
        ex, ey = bx - ax, by - ay
        el = ex * ex + ey * ey or 1e-9
        for y in range(y0, y1 + 1):
            py = y + 0.5
            for x in range(x0, x1 + 1):
                px = x + 0.5
                t = ((px - ax) * ex + (py - ay) * ey) / el
                t = 0.0 if t < 0 else (1.0 if t > 1 else t)
                dx = px - (ax + ex * t)
                dy = py - (ay + ey * t)
                d = math.sqrt(dx * dx + dy * dy)
                a = (r - d) + 0.5
                if a > 0:
                    blend(x, y, rgb, (a if a < 1 else 1.0) * alpha)


def bezier(p0, p1, p2, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        s = 1 - t
        out.append((s * s * p0[0] + 2 * s * t * p1[0] + t * t * p2[0],
                    s * s * p0[1] + 2 * s * t * p1[1] + t * t * p2[1]))
    return out


# ---- palette -------------------------------------------------------------
EAR_DARK = (92, 56, 36)
EAR = (138, 88, 56)
EAR_IN = (218, 158, 118)
FUR = (245, 203, 146)
FUR_LIGHT = (252, 232, 199)
OUTLINE = (74, 46, 32)
EYE_WHITE = (255, 252, 246)
IRIS = (72, 44, 30)
PUPIL = (38, 24, 18)
PINK = (244, 143, 148)
NOSE = (62, 38, 28)
BG_TOP = (255, 243, 231)
BG_BOTTOM = (255, 216, 194)

# ---- background: soft vertical gradient -------------------------------
for y in range(H):
    t = y / (H - 1)
    r = int(BG_TOP[0] + (BG_BOTTOM[0] - BG_TOP[0]) * t)
    g = int(BG_TOP[1] + (BG_BOTTOM[1] - BG_TOP[1]) * t)
    b = int(BG_TOP[2] + (BG_BOTTOM[2] - BG_TOP[2]) * t)
    row = bytes((r, g, b)) * W
    buf[y * W * 3:(y + 1) * W * 3] = row

# warm glow behind the puppy
ellipse(512, 560, 470, 480, (255, 250, 240), alpha=0.45, feather=160)
# ground shadow
ellipse(512, 918, 330, 42, (150, 96, 74), alpha=0.30, feather=26)

# ---- floppy ears (behind head, drooping along the cheeks) --------------
for side in (-1, 1):
    cx = 512 + side * 322
    rot = -side * 0.18  # long axis flares outward toward the bottom
    ellipse(cx, 530, 126, 272, OUTLINE, rot=rot, feather=1.8)
    ellipse(cx, 530, 115, 261, EAR_DARK, rot=rot, feather=1.8)
    ellipse(cx, 530, 103, 249, EAR, rot=rot, feather=1.8)
    ellipse(cx + side * 24, 620, 52, 128, EAR_IN, rot=rot, feather=1.6)

# ---- head + tuft -------------------------------------------------------
ellipse(512, 500, 384, 358, OUTLINE, feather=1.8)
ellipse(512, 500, 374, 348, FUR, feather=1.8)
ellipse(512, 152, 74, 50, FUR, rot=-0.15, feather=1.6)
ellipse(556, 132, 42, 34, FUR, rot=0.35, feather=1.6)
ellipse(472, 136, 38, 30, FUR, rot=-0.5, feather=1.6)

# ---- muzzle ------------------------------------------------------------
ellipse(512, 652, 198, 142, FUR_LIGHT, feather=2.0)

# ---- oversized eyes ----------------------------------------------------
for ex in (397, 627):
    ellipse(ex, 498, 104, 116, OUTLINE, feather=1.5)
    ellipse(ex, 498, 96, 108, EYE_WHITE, feather=1.5)
    ellipse(ex, 507, 72, 82, IRIS, feather=1.5)
    ellipse(ex, 512, 54, 62, PUPIL, feather=1.5)
    # highlights
    ellipse(ex - 24, 476, 27, 30, (255, 255, 255), alpha=0.95, feather=2)
    ellipse(ex + 20, 546, 12, 13, (255, 255, 255), alpha=0.85, feather=1.5)

# ---- nose with shine ---------------------------------------------------
ellipse(512, 626, 50, 36, OUTLINE, feather=1.4)
ellipse(512, 626, 43, 29, NOSE, feather=1.4)
ellipse(497, 616, 15, 9, (255, 255, 255), alpha=0.85, feather=1.5)

# ---- smile + tongue ----------------------------------------------------
stroke([(512, 654), (512, 672)], 10, OUTLINE)
stroke(bezier((512, 672), (470, 700), (436, 672)), 10, OUTLINE)
stroke(bezier((512, 672), (554, 700), (588, 672)), 10, OUTLINE)
ellipse(512, 690, 33, 24, PINK, feather=1.4)
stroke([(479, 690), (545, 690)], 4, (208, 106, 112), alpha=0.8)

# ---- blush -------------------------------------------------------------
for bx in (272, 752):
    ellipse(bx, 640, 78, 46, PINK, alpha=0.45, feather=30)

# ---- sparkles ----------------------------------------------------------
for sx, sy, sr in ((170, 250, 9), (866, 214, 7), (128, 760, 6), (890, 780, 8)):
    ellipse(sx, sy, sr, sr, (255, 255, 255), alpha=0.75, feather=3)

# ---- PNG encode --------------------------------------------------------
def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))


raw = bytearray()
for y in range(H):
    raw.append(0)  # filter: none
    raw += buf[y * W * 3:(y + 1) * W * 3]

png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
       + chunk(b"IEND", b""))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
with open(out, "wb") as f:
    f.write(png)
print(f"wrote {out} ({len(png)} bytes, {W}x{H})")
