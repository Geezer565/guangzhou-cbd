import os,sys
from refs import *
from flight_river import *
poses=[
 ((-1610,-255,238,-55,443,228,32),(-1545,-225,240,-55,492,306,32),(.69,.58),1620),
 ((-94,-1630,233,-87,-109,274,31),(-71,-1580,224,-87,-109,272,31),(1,1),1630),
 ((-18,818,4.4,90,815,20,44),(-13,823,4.7,90,817,20,46),(.99,1),180),
 ((331,866,172,60,818,23,45),(321,871,173,40,816,89,45),(.36,.27),745),
 ((-72,2200,254,-92,1150,284,50),(-73,2140,252,-92,1150,286,50),(.38,.099),1150),
 ((-85,74,331,-82,1110,215,48),(-83,133,331,-82,1110,218,48),(.018,.01),1350),
 ((-68,-1550,214,-72,-109,272,32),(-127,-1480,201,-98,-109,272,32),(.005,0.),1630)]
def cam(j,t):
 p,q,day,_=poses[j]
 a=np.array(p)*(1-t)+np.array(q)*t
 return a[:3],a[3:6],a[6],day[0]+(day[1]-day[0])*t
if __name__=='__main__':
 preview=sys.argv[1]=='test'
 os.environ['W']='640' if preview else '1664'
 import assemble
 orig=assemble.src
 def night():
  return orig().replace('return mix(dusk,skyblue','dusk=mix(vec3(.133,.153,.218)*(.38+.62*exp(-7.*h)),dusk,smoothstep(.015,.24,day));return mix(dusk,skyblue').replace('c+=windowLight*','windowLight*=1.+.69*night; c+=windowLight*').replace('shine=windowLight*.245','shine=windowLight*.69').replace('shine=windowLight*.69*night;', '''shine=windowLight*.69*night;
   float west=length(P.xy-vec2(-216.,1138.));
   float east=length(P.xy-vec2(56.,1132.));
   if(P.z>30. && min(west,east)<66.){
    float rim=pow(1.-abs(dot(n,ray)),3.);
    float crown=smoothstep(.942,1.,P.z/(west<east?440.:530.));
    vec3 led=west<east?vec3(.1,.71,.925):vec3(1.,.735,.395);
    c+=night*led*(.099+rim*.78+crown*.52);
    shine+=night*(rim+crown)*.65;
   }''').replace('m*.94);','m*.94*smoothstep(.0,.25,day));').replace('vec3(.345,.393,.564)','mix(vec3(.099,.121,.191),vec3(.345,.393,.564),smoothstep(.015,.30,day))').replace('c+=mix(vec3(1.,.76,.461)','c+=smoothstep(.0,.20,day)*mix(vec3(1.,.76,.461)')
 assemble.src=night
 import film as m
 m.routes[:]=[(8,span,j!=2)for j,(p,q,light,span) in enumerate(poses)];m.camera=cam
 m.light(0,True)
 ids=list(map(int,sys.argv[2:]))or range(len(poses))
 wall=Image.new('RGB',(1200,len(ids)*224))
 for row,j in enumerate(ids):
  g=m.bands(j)
  if preview:
   for i,t in enumerate([0.,.5,1.]):
    im=Image.frombytes('RGBA',(m.W,m.H),m.pixels(j,t,g)).convert('RGB')
    wall.paste(im.resize((400,224)),(i*400,row*224))
  else:
   out=sp.Popen([ffmpeg,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{m.W}x{m.H}','-r','24','-i','-','-vf','scale=1248:702:flags=lanczos:out_color_matrix=bt709','-pix_fmt','yuv420p','-c:v','h264_nvenc','-preset','p6','-cq','13','-b:v','32M','-colorspace','bt709',str(work/f'model_{j}.mp4')],stdin=sp.PIPE)
   for k in range(192):out.stdin.write(m.pixels(j,k/191,g,4))
   out.stdin.close();assert out.wait()==0
  print(j,flush=True)
 if preview:wall.save(work/'tests.jpg',quality=94)
