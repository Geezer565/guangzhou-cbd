import sys,os
sys.path.insert(0,os.getcwd())
import film as m
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from pathlib import Path
w,h=m.W,m.H
from views import views as choices
m.routes[:]=[(7,p,p,d,r,True)for n,p,d,r in choices]
def static(j,t):
 n,pp,d,r=choices[j]
 return np.array(pp[:3],dtype=float),np.array(pp[3:6],dtype=float),pp[6],d
m.camera=static
m.light(0,True)
def shot(j,aa):
 g=m.bands(j)
 m.setv(m.prog,movement=0.)
 if aa==1:return Image.frombytes('RGBA',(w,h),m.pixels(j,.5,g,aa=1)).convert('RGB')
 acc=np.zeros((h,w,4),np.uint16)
 for i in range(aa):
  x=(((i+.5)*5/aa)%1-.5)*32/9
  y=((i+.5)/aa-.5)*2
  m.frame(j,.5,g,shift=(x,y))
  acc+=np.frombuffer(m.final.read(components=4,alignment=1),np.uint8).reshape(h,w,4)
 acc+=aa//2;acc//=aa
 return Image.fromarray(acc.astype(np.uint8)).convert('RGB')
if w<1600:
 ids=list(map(int,sys.argv[1:]))or list(range(len(choices)))
 wall=Image.new('RGB',(3*480,270*((len(ids)+2)//3)))
 for u,j in enumerate(ids):
  im=shot(j,1).resize((480,270),Image.Resampling.LANCZOS)
  pen=ImageDraw.Draw(im);pen.text((8,6),str(j),font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20),fill='white',stroke_width=2,stroke_fill='black')
  wall.paste(im,((u%3)*480,(u//3)*270))
 wall.save(m.work/'layout_shots.jpg',quality=93)


else:
 dest=m.work.parent/'地标近景' if 'BEFORE' not in os.environ else Path('../build/old')
 dest.mkdir(exist_ok=True)
 for j in list(map(int,sys.argv[1:])) or range(len(choices)):
  name=choices[j][0]
  im=shot(j,int(os.getenv('STILL_AA',8)))
  ex=Image.Exif()
  ex[33432]='Map data (c) OpenStreetMap contributors | https://www.openstreetmap.org/copyright'
  im.save(dest/f'{j:02d}_{name}.jpg',quality=95,subsampling=0,exif=ex)
  print(name,flush=True)
