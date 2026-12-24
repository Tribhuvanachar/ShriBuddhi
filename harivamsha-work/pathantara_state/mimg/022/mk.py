import sys
from PIL import Image
src,out,x0,y0,x1,y1,s=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
im=Image.open(src);W,H=im.size
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS);c.save(out,quality=85);print(c.size)
