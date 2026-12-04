#!/usr/bin/env python3
"""Pass B helper: list ink line bands on a page (rendered at 100 dpi) with their height and x-extent, to locate
large-type lines. Only locates text; reading is by eye.
Usage: python3 tools/lines_b.py SCAN PAGE   (SCAN = main | dli)"""
import subprocess, sys
import numpy as np
from PIL import Image
s, p = sys.argv[1], int(sys.argv[2])
f = 'source/scan_dli.pdf' if s == 'dli' else 'source/scan.pdf'
out = f'passB/pages/ov-{s}-{p}'
subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-r', '100', '-gray', '-png', '-singlefile', f, out], check=True)
a = np.asarray(Image.open(out + '.png').convert('L')) < 128
W = a.shape[1]
rows = a[:, int(W*0.08):int(W*0.92)].sum(1) > 1
i = 0; bands = []
while i < len(rows):
    if rows[i]:
        j = i
        while j < len(rows) and (rows[j] or (j + 1 < len(rows) and rows[j+1]) or (j + 2 < len(rows) and rows[j+2])): j += 1
        if j - i >= 4:
            cols = np.where(a[i:j].sum(0) > 0)[0]
            bands.append((i, j, j - i, cols.min(), cols.max()))
        i = j
    else: i += 1
for b in bands: print('y %4d-%4d h %3d x %3d-%3d' % b)
