import sys
from PIL import Image
D='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mimg/006/'
f,out,x0,y0,x1,y1=sys.argv[1:7]; sc=float(sys.argv[7]) if len(sys.argv)>7 else 1
src=f if ':' in f else D+f
im=Image.open(src); W,H=im.size
im=im.crop((int(float(x0)*W),int(float(y0)*H),int(float(x1)*W),int(float(y1)*H)))
if sc!=1: im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
im.save(D+out,quality=85); print(im.size)
