import sys
from PIL import Image
D='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/vimg/09/'
f,out,x0,y0,x1,y1=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:7])
im=Image.open(D+f); w,h=im.size
c=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
s=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
if s!=1: c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(D+out); print(im.size,c.size)
