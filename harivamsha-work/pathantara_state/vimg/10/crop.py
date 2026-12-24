import sys
from PIL import Image
f,x0,y0,x1,y1,out=sys.argv[1:7]
im=Image.open(f); w,h=im.size
c=im.crop((int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h)))
s=float(sys.argv[7]) if len(sys.argv)>7 else 1
if s!=1: c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(out,quality=90); print(c.size)
