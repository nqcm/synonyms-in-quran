# Regenerates layouts/assets/background.png for the social cards. Run from repo root: uv run python layouts/background.py
import math
from PIL import Image, ImageDraw, ImageFilter
W,H,SS=1200,630,2
img=Image.new('RGB',(W,H))
top,bot=(0x23,0x27,0x31),(0x15,0x18,0x1e)
d=ImageDraw.Draw(img)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(round(a+(b-a)*t) for a,b in zip(top,bot)))
# 8-point star tiling, drawn supersampled on its own layer
pat=Image.new('L',(W*SS,H*SS),0); p=ImageDraw.Draw(pat)
cell=132*SS; r=cell*0.38
def star(cx,cy):
    for k in (0,1):
        a0=0
        pts=[(cx+r*math.cos(a0+i*math.pi/2+math.pi/4*k),cy+r*math.sin(a0+i*math.pi/2+math.pi/4*k)) for i in range(4)]
        p.polygon(pts,outline=255,width=2*SS)
    p.ellipse((cx-r*0.38,cy-r*0.38,cx+r*0.38,cy+r*0.38),outline=255,width=2*SS)
for gx in range(-1,10):
    for gy in range(-1,6):
        star(gx*cell+cell/2,gy*cell+cell/2)

pat=pat.resize((W,H),Image.LANCZOS)
# fade the pattern in towards the right
mask=Image.new('L',(W,H)); m=ImageDraw.Draw(mask)
for x in range(W):
    t=max(0,(x-560)/(W-560)); m.line([(x,0),(x,H)],fill=round(255*t**1.6*0.22))
from PIL import ImageChops
alpha=ImageChops.multiply(pat,mask)
teal=Image.new('RGB',(W,H),(0x2b,0xc4,0xb3))
img.paste(teal,(0,0),alpha)
# accent bar
ImageDraw.Draw(img).rectangle((0,0,11,H),fill=(0x00,0x94,0x85))
img.save('layouts/assets/background.png',optimize=True)
