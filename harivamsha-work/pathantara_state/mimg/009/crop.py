import sys
from PIL import Image
f,out,x0,y0,x1,y1=sys.argv[1:7]
s=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
im=Image.open(f);W,H=im.size
c=im.crop((int(float(x0)*W),int(float(y0)*H),int(float(x1)*W),int(float(y1)*H)))
if s!=1.0: c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(out,quality=90);print(c.size)
