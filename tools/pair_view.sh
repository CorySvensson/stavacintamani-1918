#!/bin/sh
# Side-by-side two-thirds-size view of two 300 dpi page renders: tools/pair_view.sh P1 P2 -> passA/pages/v_pP1_P2.png
python3 -c "
from PIL import Image
import sys
ps=[int(x) for x in sys.argv[1:3]]
ims=[Image.open(f'passA/pages/p-{p:03d}.png').convert('L') for p in ps]
w,h=ims[0].size; s=Image.new('L',(w*2//3*2,h*2//3),255)
for k,im in enumerate(ims): s.paste(im.resize((w*2//3,h*2//3)),(k*w*2//3,0))
s.save(f'passA/pages/v_p{ps[0]:03d}_{ps[1]:03d}.png')" $1 $2
