#!/usr/bin/env python3
"""Pick a pixel-art palette from real frames of a game.

    python3 palette.py --colours 40 frames/*.png

Needs numpy and Pillow. Prints one hex string (6 characters per colour). Colours are
clustered in OKLab and weighted towards saturated ones, so small bright things survive.
Use frames from every kind of view, faces included, captured before any palette is applied.
"""
import argparse
import numpy as np
from PIL import Image

M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
M2 = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]])


def oklab(rgb):
    c = rgb / 255
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return np.cbrt(c @ M1.T) @ M2.T


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('frames', nargs='+')
    a.add_argument('--colours', type=int, default=40)
    a.add_argument('--ink', default='1a122c', help='outline colour, always kept')
    a.add_argument('--samples', type=int, default=120000)
    o = a.parse_args()
    rng = np.random.default_rng(4)
    px = np.concatenate([np.asarray(Image.open(f).convert('RGB')).astype(float).reshape(-1, 3) for f in o.frames])
    if len(px) > o.samples:
        px = px[rng.choice(len(px), o.samples, replace=False)]
    lab, k = oklab(px), o.colours - 1
    w = .25 + np.hypot(lab[:, 1], lab[:, 2]) * 6
    near = lambda c: ((lab[:, None] - c[None]) ** 2).sum(-1)
    c = lab[rng.choice(len(lab), 1)]
    while len(c) < k:                                   # spread the starting colours out
        d = near(c).min(1) * w
        if d.sum() <= 0:                                # fewer distinct colours than asked for
            break
        c = np.vstack([c, lab[rng.choice(len(lab), p=d / d.sum())]])
    for _ in range(18):
        q = near(c).argmin(1)
        c = np.array([np.average(lab[q == i], axis=0, weights=w[q == i]) if (q == i).any() else c[i] for i in range(len(c))])
    q = near(c).argmin(1)
    out = [np.average(px[q == i], axis=0, weights=w[q == i]) for i in range(len(c)) if (q == i).any()]
    print(''.join('%02x%02x%02x' % tuple(int(round(v)) for v in p) for p in out) + o.ink)


if __name__ == '__main__':
    main()
