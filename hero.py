#!/usr/bin/env python3
"""Crop a photo to the 600px hero and bake soft fades into it (no CSS needed in the ESP).
    python3 hero.py photo.jpg out.jpg --top "#d9f7ef" --bottom "#fff6e3" [--y 0.3]
--top = hero background colour above the photo, --bottom = body colour below it.
--y = where the crop starts, 0 (top) .. 1 (bottom) of the spare height. Output 1200x1040 (2x retina)."""
import argparse
from PIL import Image
a = argparse.ArgumentParser(); a.add_argument("src"); a.add_argument("out")
a.add_argument("--top", required=True); a.add_argument("--bottom", required=True); a.add_argument("--y", type=float, default=0.3)
o = a.parse_args()
hexc = lambda h: tuple(int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
W, H = 1200, 1040
p = Image.open(o.src).convert("RGB")
ch = int(p.width * H / W)
if ch > p.height:  # too wide: crop sides instead
    cw = int(p.height * W / H); x = (p.width - cw) // 2; box = (x, 0, x + cw, p.height)
else:
    y = int((p.height - ch) * o.y); box = (0, y, p.width, y + ch)
im = p.crop(box).resize((W, H), Image.LANCZOS)
if p.width < 1200: print(f"note: source is {p.width}px wide, upscaled; looks soft on retina")
top, bot, px = hexc(o.top), hexc(o.bottom), im.load()
te, bs = int(H * .30), int(H * .78)
for y in list(range(te)) + list(range(bs, H)):
    k = 1 - y / te if y < te else (y - bs) / (H - bs); c = top if y < te else bot
    k = k * k * (3 - 2 * k)
    for x in range(W):
        r, g, b_ = px[x, y]; px[x, y] = (int(r + (c[0] - r) * k), int(g + (c[1] - g) * k), int(b_ + (c[2] - b_) * k))
im.save(o.out, quality=88); print(o.out)
