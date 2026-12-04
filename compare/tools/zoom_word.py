# Writes its temporary page render to the git-ignored check/ folder and removes it.
# zoom_word.py PAGE CROP_PNG FX0 FX1 FY0 FY1 OUT : locate a 400-dpi verse crop on the 1200-dpi page, cut a fraction box
import sys, glob, subprocess, numpy as np
from PIL import Image, ImageOps
p, crop, fx0, fx1, fy0, fy1, out = int(sys.argv[1]), sys.argv[2], *map(float, sys.argv[3:7]), sys.argv[7]
subprocess.run(['pdftoppm','-r','1200','-gray','-png','-f',str(p),'-l',str(p),'source/scan.pdf',f'check/zz{p}'],check=True)
f=glob.glob(f'check/zz{p}-*.png')[0]; im=Image.open(f).convert('L'); W,H=im.size
c=Image.open(crop).convert('L'); cw,ch=c.size
t=np.asarray(c.resize((cw//4,ch//4)),dtype=float); I=np.asarray(im.resize((W//12,H//12)),dtype=float)
th,tw=t.shape; best=(1e18,0,0)
for y in range(I.shape[0]-th):
    for x in range(0,I.shape[1]-tw,2):
        d=((I[y:y+th,x:x+tw]-t)**2).mean()
        if d<best[0]: best=(d,y,x)
_,y,x=best; X,Y=x*12,y*12; w,h=tw*12,th*12
ImageOps.autocontrast(im.crop((X+int(w*fx0),Y+int(h*fy0),X+int(w*fx1),Y+int(h*fy1)))).save(out)
import os; os.remove(f); print(out, best[0])
