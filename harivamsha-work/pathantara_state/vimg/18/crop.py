import sys
from PIL import Image
# usage: crop.py src out x0 y0 x1 y1 (fractions) [scale]
src,out=sys.argv[1],sys.argv[2]
x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]]
s=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
im=Image.open(src); w,h=im.size
c=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
if s!=1.0: c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(out,quality=92); print(im.size,c.size)
