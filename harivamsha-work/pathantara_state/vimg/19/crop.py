import sys
from PIL import Image
# usage: crop.py in out x0 y0 x1 y1 (fractions) [scale]
a=sys.argv
im=Image.open(a[1]); w,h=im.size
box=(int(float(a[3])*w),int(float(a[4])*h),int(float(a[5])*w),int(float(a[6])*h))
c=im.crop(box)
s=float(a[7]) if len(a)>7 else 1
if s!=1: c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(a[2])
print(c.size)
