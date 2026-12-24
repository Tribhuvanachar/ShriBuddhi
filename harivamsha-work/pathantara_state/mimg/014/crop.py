import sys
from PIL import Image
src,dst,y0,y1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
x0=float(sys.argv[5]) if len(sys.argv)>5 else 0; x1=float(sys.argv[6]) if len(sys.argv)>6 else 1
sc=float(sys.argv[7]) if len(sys.argv)>7 else 1
im=Image.open(src);w,h=im.size
c=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
if sc!=1:c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
c.save(dst,quality=90);print(im.size,c.size)
