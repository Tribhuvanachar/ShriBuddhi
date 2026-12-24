import sys
from PIL import Image
src,out,x0,y0,x1,y1,sc=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
im=Image.open(src); w,h=im.size
c=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
c.save(out,quality=90); print(c.size)
