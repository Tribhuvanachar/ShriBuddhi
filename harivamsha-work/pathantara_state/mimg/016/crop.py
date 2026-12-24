import sys
from PIL import Image
# usage: crop.py src out scale x0,y0,x1,y1 [x0,y0,x1,y1 ...]
src,out,scale=sys.argv[1],sys.argv[2],float(sys.argv[3])
im=Image.open(src)
parts=[]
for a in sys.argv[4:]:
    b=[int(v) for v in a.split(',')]
    c=im.crop(b); c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS); parts.append(c)
W=max(p.width for p in parts);H=sum(p.height for p in parts)+10*len(parts)
o=Image.new('RGB',(W,H),'white');y=0
for p in parts:
    o.paste(p,(0,y));y+=p.height+10
o.save(out,quality=90)
