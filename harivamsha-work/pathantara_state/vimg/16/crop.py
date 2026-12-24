import sys
from PIL import Image
f,x0,y0,x1,y1,s,out=sys.argv[1:8]
im=Image.open(f); w,h=im.size
im=im.crop((int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h)))
s=float(s); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
im.save(out,quality=92); print(im.size)
