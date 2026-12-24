import sys
from PIL import Image
src,dst,x0,y0,x1,y1=sys.argv[1:7]; sc=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
im=Image.open(src); w,h=im.size
box=(int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h))
c=im.crop(box)
if sc!=1: c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
c.save(dst); print(c.size)
