import sys
from PIL import Image
D='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/vimg/04/'
src,out,x0,y0,x1,y1,s=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
im=Image.open(D+src);w,h=im.size
c=im.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1)))
c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(D+out);print(im.size,c.size)
