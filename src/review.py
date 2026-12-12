from config import *
import subprocess as sp
from PIL import Image
import sys
def grab(src,sec,dest,w):
 sp.run([ffmpeg,'-loglevel','error','-y','-ss',str(sec),'-i',str(src),'-frames:v','1','-vf',f'scale={w}:-2:flags=lanczos','-q:v','2',str(dest)],check=True)
if __name__=='__main__':grab(work/sys.argv[1],float(sys.argv[2]),work/'screen.jpg',int(sys.argv[3]))

