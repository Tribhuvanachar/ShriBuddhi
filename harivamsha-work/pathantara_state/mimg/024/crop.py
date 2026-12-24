import sys
from PIL import Image
src,dst,x0,y0,x1,y1=sys.argv[1:7]
sc=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
im=Image.open(src); w,h=im.size
im=im.crop((int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h)))
if sc!=1.0: im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
im.convert('RGB').save(dst,quality=90); print(im.size)
