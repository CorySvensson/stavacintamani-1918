#!/usr/bin/env python3
"""Cut a verse block from a 300 dpi page render using ink rows: give the page and the approximate top of the verse
(y in the two-thirds pair-view, i.e. 300 dpi y * 2/3) and the number of printed lines; the helper snaps to the ink.
Usage: python3 tools/verse_crop.py PAGE Y_VIEW NLINES NAME  -> passA/crops/NAME.png (400 dpi), plus NAME_top/NAME_bot
halves. Only locates text; reading is by eye."""
import subprocess, sys
import numpy as np
from PIL import Image
p, yv, n, name = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
im = Image.open(f'passA/pages/p-{p:03d}.png').convert('L'); a = np.asarray(im) < 140
y0 = max(0, int(yv * 1.5 * 1538 / 2000) - 40)   # Y_VIEW is read off the pair view as displayed (2000 px wide)
rows = a[:, 120:-120].sum(1) > 3
# find first ink row at or after y0
y = y0
while y < len(rows) and not rows[y]: y += 1
top = max(0, y - 25); bottom = min(len(rows) - 1, top + n * 118 + 40)
cols = np.where(a[top:bottom].sum(0) > 2)[0]
x0 = max(0, cols.min() - 30) if len(cols) else 0; x1 = min(im.width, cols.max() + 30) if len(cols) else im.width
def crop(t, b, nm):
    subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-r', '400', '-gray', '-png', '-x', str(x0*4//3), '-y', str(t*4//3),
                    '-W', str((x1-x0)*4//3), '-H', str((b-t)*4//3), '-singlefile', 'source/scan.pdf', f'passA/crops/{nm}'], check=True)
mid = (top + bottom) // 2
crop(top, bottom, name)
if len(sys.argv) > 5: crop(top, mid + 20, name + '_top'); crop(mid - 20, bottom, name + '_bot')
print(name, top, bottom, x0, x1)
