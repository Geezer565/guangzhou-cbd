from refs import *
real=Path(os.environ['GZ_REFERENCE'])
from delivery import ff
if __name__=='__main__':
 for j,(a,b) in enumerate(times):
  if len(sys.argv)>1 and str(j) not in sys.argv:continue
  ff('-ss',a,'-t',round(b-a,3),'-i',real,'-vf',f'scale=1248:702:flags=lanczos,setpts=(PTS-STARTPTS)*{8/(b-a)},fps=24,tpad=stop_mode=clone:stop_duration=1','-an','-frames:v',192,'-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','13',work/f'real_{j}.mp4')
  print(j,flush=True)
