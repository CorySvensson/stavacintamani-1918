#!/usr/bin/env python3
"""Locate large-type (root verse) lines on a 300 dpi page render and save one crop per run of them.
Usage: python3 tools/verse_bands.py PAGE [PAGE ...]  (reads passA/pages/p-PAGE.png; writes passA/pages/bands_pPAGE_k.png).
In this print the large type's top strokes (headline, ि ी े ै ॅ) stand apart from the letter bodies, so a large-type
line shows as a short ink band (h <= 30 px) followed within 10 px by a taller one; commentary lines are one band.
Only locates text; it does not read it."""
import sys
import numpy as np
from PIL import Image
for p in map(int, sys.argv[1:]):
    im = Image.open(f'passA/pages/p-{p:03d}.png').convert('L'); a = np.asarray(im) < 140
    rows = a[:, 100:-100].sum(1) > 3
    bands = []; i = 0
    while i < len(rows):
        if rows[i]:
            j = i
            while j < len(rows) and rows[j]: j += 1
            if j - i > 8: bands.append((i, j))
            i = j
        else: i += 1
    lines = [(b[0], n[1]) for b, n in zip(bands, bands[1:]) if b[1] - b[0] <= 30 and n[0] - b[1] <= 10 and n[1] - n[0] >= 35]
    runs = []
    for l in lines:
        if runs and l[0] - runs[-1][1] < 60: runs[-1] = (runs[-1][0], l[1])
        else: runs.append(l)
    for k, (y0, y1) in enumerate(runs):
        im.crop((0, max(0, y0 - 12), im.width, min(im.height, y1 + 14))).save(f'passA/pages/bands_p{p:03d}_{k}.png')
        print(p, k, y0, y1)
