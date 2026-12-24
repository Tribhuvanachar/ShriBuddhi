import sys
from PIL import Image
D='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mimg/026/'
src,out,x0,y0,x1,y1,scale=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
im=Image.open(D+src); w,h=im.size
im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
im.save(D+out,quality=85); print(im.size)
