import sys
from PIL import Image
f,out,x0,y0,x1,y1,w=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
im=Image.open(f); W,H=im.size
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
w=int(w); c=c.resize((w,int(c.size[1]*w/c.size[0])),Image.LANCZOS)
c.save(out,quality=88)
