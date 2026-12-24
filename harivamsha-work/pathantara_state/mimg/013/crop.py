import sys
from PIL import Image
# usage: crop.py file y0frac y1frac [x0frac x1frac] out
a=sys.argv
im=Image.open(a[1]); W,H=im.size
y0,y1=float(a[2]),float(a[3])
x0,x1=(float(a[4]),float(a[5])) if len(a)>6 else (0,1)
c=im.crop((int(W*x0),int(H*y0),int(W*x1),int(H*y1)))
c.save(a[-1],quality=90)
print(c.size)
