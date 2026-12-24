import sys
from PIL import Image
d='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/vimg/17/'
src,out,x0,y0,x1,y1,sc=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
im=Image.open(d+src);w,h=im.size
c=im.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1)))
c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS);c.save(d+out,quality=92)
print(im.size,c.size)
