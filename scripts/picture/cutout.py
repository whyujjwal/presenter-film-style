"""Magenta behind a grey object becomes transparent: cutout.py drawn pictures/drawings [name ...]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
for name in sys.argv[3:] or sorted(p.parent.name for p in src.glob("*/out.png")):
    im = np.asarray(Image.open(src / name / "out.png").convert("RGB")).astype(np.float32)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    edge = np.concatenate([im[:12].reshape(-1, 3), im[-12:].reshape(-1, 3)])
    bg = np.median(edge, 0)
    full = min(bg[0], bg[2]) - bg[1]
    if full < 120:
        print(name, "has no magenta background, draw it again"); continue
    a = np.clip((1 - np.clip((np.minimum(r, b) - g) / full, 0, 1) - .06) / .88, 0, 1)
    # Green is the one channel magenta leaves alone, so it holds the grey of the drawing.
    v = np.clip((g - (1 - a) * bg[1]) / np.maximum(a, .05), 0, 255)
    x = Image.fromarray(np.stack([v, v, v, a * 255], -1).round().astype(np.uint8), "RGBA")
    x = x.crop(Image.fromarray(((a > .2) * 255).astype(np.uint8)).getbbox())
    x.thumbnail((1000, 1000), Image.LANCZOS)
    x.save(out / f"{name}.webp", quality=82, alpha_quality=90, method=6)
    print(name, x.size, (out / f"{name}.webp").stat().st_size // 1024, "KB")
