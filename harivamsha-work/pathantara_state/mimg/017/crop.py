import sys
from PIL import Image
src,out=sys.argv[1],sys.argv[2]
x0,y0,x1,y1=[float(a) for a in sys.argv[3:7]]
sc=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
im=Image.open(src);W,H=im.size
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
if sc!=1: c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
c.save(out,quality=90);print(im.size,c.size)
