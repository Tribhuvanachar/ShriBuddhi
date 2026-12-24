import sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]; x0,y0,x1,y1,sc=map(float,sys.argv[3:8]); n=int(sys.argv[8]) if len(sys.argv)>8 else 2
im=Image.open(src); w,h=im.size
im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))); w,h=im.size
step=w//n; ov=40
parts=[im.crop((max(0,i*step-ov),0,min(w,(i+1)*step+ov),h)) for i in range(n)]
o=Image.new('RGB',(max(p.width for p in parts),h*n),'white')
for i,p in enumerate(parts): o.paste(p,(0,i*h))
o=o.resize((int(o.width*sc),int(o.height*sc)),Image.LANCZOS); o.save(dst,quality=88); print(o.size)
