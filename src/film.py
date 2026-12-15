from config import *
river_film=os.getenv('GZ_FILM')=='river'
if river_film:
 from flight_river import *
else:
 from flight import *
walk_shots=(4,) if river_film else (6,7)
from PIL import Image,ImageFont,ImageDraw,ImageFilter
import moderngl as gl, sys,subprocess as sp,json,time,assemble
W=int(os.getenv('W',1024));H=W*9//16;fps=24
ctx=gl.create_standalone_context(require=430)
print(ctx.info['GL_RENDERER'],W,H,flush=True)
html=assemble.src()
def chunk(k):
 i=html.index('const '+k+'=`')+len('const '+k+'=`')
 return html[i:html.index('`;',i)]
def shader(k):
 s=chunk(k).replace('`+common+`',chunk('common')).replace('#version 300 es','#version 430').replace('precision highp float;','').replace('uniform highp','uniform')
 return s
vs=shader('vertex').replace('N=vec3(r*norm.xy,norm.z);C=col;', 'N=vec3(r*norm.xy,norm.z)/127.;C=col;')
vs=vs.replace('uniform float flip','uniform float sail;uniform float flip')
vs=vs.replace('if(shadowMode>.5)', '''if(sail>0.5)P.xy+=vec2(2.52,-.093)*(timer-5.);
 if(item.x>837.&&item.x<917.&&item.z>15.95&&item.z<16.15){
  float signY=sign(rot.y);float dy=signY*timer*10.4;P.xy+=vec2(-.0336,1.)*dy;
 }
 if(shadowMode>.5)''')
vs=vs.replace('uniform float sail;', 'in uint walker;uniform sampler2D rig;uniform float movement;uniform float sail;')
vs=vs.replace('if(sail>0.5)',read('walk.glsl')+'\n if(sail>0.5)')
frag=shader('frag')
frag=frag.replace('uniform highp','uniform').replace('uniform sampler2DShadow shadowTex;', '''uniform sampler2DShadow farTex;uniform sampler2DShadow shadowTex;''')
frag=frag.replace('if(any(greaterThan(abs(coord.xy-.5),vec2(.498))))return 1.;','''if(any(greaterThan(abs(coord.xy-.5),vec2(.497)))){vec3 uvF=solar(w+n*.26,vec3(0.,650.,130.),2460.)*.5+.5;return texture(farTex,uvF-vec3(.0,.0,.000207));}''')
quad=shader('quad')
ctx.gc_mode='auto'
prog=ctx.program(vertex_shader=vs,fragment_shader=frag)
shadow=ctx.program(vertex_shader=vs,fragment_shader='#version 430\nvoid main(){}')
sky=ctx.program(vertex_shader=quad,fragment_shader=shader('bgfrag'))
grade=ctx.program(vertex_shader=quad,fragment_shader=read('grade.frag'))
skyvao=ctx.vertex_array(sky,[]);gradevao=ctx.vertex_array(grade,[])
def setv(p,**kwargs):
 for k,v in kwargs.items():
  if k in p:p[k].value=tuple(v)if isinstance(v,np.ndarray) else v
def targets(w,h,depthOnly=False):
 z=ctx.depth_texture((w,h));z.repeat_x=z.repeat_y=False
 if depthOnly:return ctx.framebuffer(depth_attachment=z),z
 z.compare_func='';z.filter=gl.NEAREST,gl.NEAREST
 rgb=ctx.texture((w,h),4,dtype='f2');rgb.repeat_x=rgb.repeat_y=False
 return ctx.framebuffer([rgb],z),rgb,z
def load(f,slot,repeat=False):
 im=Image.open(work/f).convert('RGB');t=ctx.texture(im.size,3,im.tobytes())
 t.repeat_x=repeat;t.repeat_y=False;t.use(slot);return t
weather=load('cloud.jpg',2,True);atlas=load('depth.png',3)
nearFB,sha=targets(4096,4096,True);farFB,far=targets(4096,4096,True)
canvas,col,z=targets(W,H)
reflect,mirror,zd=targets(W//2,H//2)
final=ctx.framebuffer([ctx.texture((W,H),4)])
sha.use(1);far.use(4);col.use(5);z.use(6)
setv(prog,refl=0,weather=2,atlas=3,shadowTex=1,farTex=4,shadowMode=0.)
setv(sky,weather=2)
setv(grade,sourceTex=5,depthTex=6,words=7,invSize=(1./W,1./H))
def label(end):
 size=(W,H);im=Image.new('RGBA',size);p=ImageDraw.Draw(im)
 def font(name,px):return ImageFont.truetype('C:/Windows/Fonts/'+name,max(9,round(W*px/1920)))
 if not end:
  p.text((W*.061,H*.733),'珠 江 两 岸' if river_film else '珠 江 新 城',font=font('simsun.ttc',65),fill=(255,250,239,252))
  p.text((W*.063,H*.816),'G U A N G Z H O U    /    T W O   B A N K S' if river_film else 'G U A N G Z H O U    /    P E A R L   R I V E R',font=font('arial.ttf',15),fill=(255,245,229,237))
  p.line((W*.063,H*.712,W*.099,H*.712),fill=(255,220,162,243),width=max(1,round(W/850)))
 else:
  p.text((W*.96,H*.944),'广州 · 珠江新城   /   三维漫游      地图数据 © OpenStreetMap contributors   ·   openstreetmap.org/copyright',font=font('msyh.ttc',17),anchor='rs',fill=(250,249,244,224))
 bg=Image.new('RGBA',size);bg.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(max(2,W*.0017))).point(lambda t:min(215,t*1.36)))
 bg.alpha_composite(im);return ctx.texture(size,4,bg.tobytes())
titles=[label(False),label(True)]
ranges,items=json.loads(read(work/'data.json'))
buf=ctx.buffer((work/'raw.bin').read_bytes());loc=ctx.buffer(reserve=(len(items)+1)*24)
rig=np.asarray(json.loads(read(work/'gait.json')),'f')
gait=ctx.texture((3,len(rig)),4,rig.tobytes(),dtype='f4');gait.use(8)
for p in (prog,shadow):setv(p,rig=8,movement=0.)
attributes=[(buf,'3f 3i1 1u1 4u1','pos','norm','walker','col'),(loc,'4f 2f /i','item','rot')]
vaos=[ctx.vertex_array(p,attributes,skip_errors=True) for p in (prog,shadow)]
single=np.array([0,0,0,1,1,0],'f')
origin=np.array([0,650,130.])
def level(j):
 e,c,_,_=camera(j,.5)
 d=np.linalg.norm(e-c)
 if d<320 and np.linalg.norm(c[:2]-[76,-695])<90:return .49
 if d<190 and np.linalg.norm(c[:2]-[-86,1142])<42:return .845
 return -4.
def elements(j,mode):
 # Determine the union of the five frusta. Don't change trees within a shot.
 st=[camera(j,t)for t in (0,.25,.5,.75,1)]
 cam=np.array([k[0]for k in st])
 basisList=[(*basis(a,b),tan(radians(c*.5)))for a,b,c,_ in st]
 def test(pt,r):
  delta=pt[None,:,:]-cam[:,None,:]
  ds=np.min(np.linalg.norm(delta,axis=2),axis=0)
  valid=np.zeros(len(pt),bool)
  for i,(front,right,up,s) in enumerate(basisList):
   dv=delta[i]
   if mode==1:dv[:,2]=level(j)*2-pt[:,2]-cam[i,2]
   depth=dv@front
   valid|=(depth>-r)&(abs(dv@right)<depth*s*1.815+r*1.61)&(abs(dv@up)<depth*s*1.035+r*1.55)
  if mode==2:valid[:]=True
  return valid,ds
 groups=[k for k in ranges if k[0]!='@']
 bnd=np.array([ranges[k][2:] for k in groups])
 keep,ds=test(bnd[:,:3],bnd[:,3]+19.)
 fixed=[]
 for k,show,dist in zip(groups,keep,ds):
  if not show or (mode and '江水'in k) or (mode==1 and ('游船'not in k and ranges[k][4]+ranges[k][5]<0)):continue
  if mode==1 and ('树下与花池'in k or '广场 · 导视'in k):continue
  fixed.append((k,*ranges[k][:2]))
 pts=np.array([a[1:]for a in items]);pt=pts[:,:3].copy();pt[:,2]+=pts[:,3]*4.6
 keep,ds=test(pt,pts[:,3]*8+6.)
 foliage={}
 for (kind,x,y,z0,k,a),ok,d in zip(items,keep,ds):
  if not ok:continue
  if kind=='liriope' and d>150:continue
  if kind in ('petals','begonia','marigold')and d>330:continue
  if kind.startswith('car')and (d>2200 or (mode==1 and z0<8)):continue
  if kind in ('grove','grove2','compact')and d<136 and mode!=1:kind='broad2' if kind=='grove' else 'broad'
  if kind in ('broad','broad2','kapok')and d>340:
   kind='grove' if kind=='broad' else ('grove2' if kind=='broad2' else 'flower')
  if kind=='shrub'and d>62:kind='bush'
  if kind in ('grove','grove2','compact') and d<435 and mode==0:kind='canopy'+str(('grove','grove2','compact').index(kind))
  if kind.startswith('bougain') and d>210:kind='mound';k*=.52
  if kind in ('broad','broad2','kapok') and d<39:kind='blossom'if kind=='kapok'else 'detail'
  if mode==1 and d>860 and kind in ('sedge','bush','mound','shrub'):continue
  foliage.setdefault(kind,[]).append((x,y,z0,k,cos(a),sin(a)))
 return fixed,[(ranges['@/'+k][:2],np.array(arr,'f'))for k,arr in foliage.items()]
def scene(mode,groups):
 p=shadow if mode==2 else prog
 vao=vaos[int(mode==2)]
 fixed,leaves=groups
 loc.write(single)
 setv(p,sail=0.)
 for name,start0,n in fixed:
  if name.startswith('15 花城广场/喷泉水柱'):
   setv(p,district=5+['主喷','花冠','交织','外弧'].index(name.split(' · ')[-1]))
  boat='游船'in name
  if boat:setv(p,sail=1.)
  vao.render(vertices=n,first=start0,instances=1)
  if boat:setv(p,sail=0.)
  if name.startswith('15 花城广场/喷泉水柱'):setv(p,district=0)
 for (start0,n),ar in leaves:
  loc.write(ar)
  vao.render(vertices=n,first=start0,instances=len(ar))
def light(j,wide=False,walkers=None,tm=0.):
 eye,pt,l,day=camera(j,.5)
 rad=routes[j][-2]
 if wide:rad,pt=2460.,origin
 if j==walk_shots[0] and not wide:pt=eye+(pt-eye)*.87
 fb=farFB if wide else nearFB
 fb.use();fb.clear(depth=1.)
 ctx.enable(gl.DEPTH_TEST)
 ctx.polygon_offset=(1.0,1.45)
 setv(shadow,span=rad,shadowCenter=pt,shadowMode=1.,timer=tm,movement=float(walkers is not None))
 scene(2,walkers if walkers is not None else elements(j,2))
 ctx.polygon_offset=(0.,0.)
 if not wide:setv(prog,span=rad,shadowCenter=pt)
def frame(j,t,groups,shift=(0,0),wt=1.,fade=1.,caption=0.):
 pos,tar,fov,day=camera(j,t)
 v,r,u=basis(pos,tar)
 a=1/tan(radians(fov/2))
 v=v+r*shift[0]/W/a+u*shift[1]/H/a
 near=min(5.,max(.122,np.linalg.norm(pos-tar)*.008))
 timer=t*routes[j][0]
 for mode in ([1,0]if groups[1] else [0]):
  fb=reflect if mode else canvas
  fb.use();fb.clear(depth=1.)
  (weather if mode else mirror).use(0)
  for p in (sky,prog):setv(p,eye=pos,front=v,right=r,up=u,proj=(a*9/16,a),nearZ=near,day=day,size=tuple(map(float,fb.size)),flip=float(mode),timer=timer,mirrorLevel=level(j))
  ctx.disable(gl.DEPTH_TEST);skyvao.render(vertices=3)
  ctx.enable(gl.DEPTH_TEST);scene(mode,groups[mode])
 ctx.disable(gl.DEPTH_TEST);col.build_mipmaps(0,6);col.use(5)
 final.use()
 setv(grade,nearZ=near,day=day,caption=caption,fade=fade,renderWeight=wt)
 if wt<1:ctx.enable(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE
 gradevao.render(vertices=3)
 if wt<1:ctx.disable(gl.BLEND)
def bands(j):
 setv(prog,movement=float(j in walk_shots))
 light(j)
 titles[int(j==len(routes)-1)].use(7)
 return [elements(j,0),elements(j,1)if routes[j][-1] or level(j)>0 else None]
def pixels(j,t,groups,aa=1,full=False):
 secs=routes[j][0];tm=t*secs;remain=(1-t)*secs
 def ramp(t):
  f=max(0,min(1,t));return f*f*(3-2*f)
 fade=1;caption=0.
 if full and j==0:fade=ramp((tm+.04)/.57);caption=ramp((tm-.51)/.73)*ramp((5.4-tm)/.75)
 if full and j==len(routes)-1:fade=ramp(remain/.95);caption=ramp((tm-3.74)/.66)
 final.use();final.clear(0.,0.,0.,0.)
 xy=[(0,0)] if aa==1 else [(-.79,-.36),(.79,.36)] if aa==2 else [(-1.28,-.26),(.43,-.74),(1.28,.26),(-.43,.74)]
 for i,p in enumerate(xy):
  frame(j,np.clip(t+((i+.5)/aa-.5)*.5/(secs*fps),0,1),groups,p,1./aa,fade,caption)
 return final.read(components=4,alignment=1)
def shoot(j,op):
 tic=time.time();tr=bands(j)
 crowd=elements(j,2) if j in walk_shots else None
 n=round(routes[j][0]*fps)
 if op=='film':
  dest=str(work/('take%02d.mp4'%j))
  cmd=[ffmpeg,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(fps),'-i','-','-an','-vf','scale=out_color_matrix=bt709','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','h264_nvenc','-preset','p5','-tune','hq','-cq','15','-b:v','45M','-maxrate','69M','-bufsize','110M','-g','48',dest]
  proc=sp.Popen(cmd,stdin=sp.PIPE)
  for i in range(n):
   if crowd:light(j,walkers=crowd,tm=i/(n-1)*routes[j][0])
   proc.stdin.write(pixels(j,i/(n-1),tr,int(os.getenv('AA',2)),True))
  proc.stdin.close();assert proc.wait()==0
 else:
  steps=(0,.5,1) if op=='check' else (.5,)
  for i,t in enumerate(steps):
   if crowd:light(j,walkers=crowd,tm=t*routes[j][0])
   im=Image.frombytes('RGBA',(W,H),pixels(j,t,tr,int(os.getenv('AA',1)),op=='still')).convert('RGB')
   im.save(work/f'{op}{j}_{i}.jpg',quality=96)
 print(j,op,round(time.time()-tic,2),flush=True)
if __name__=='__main__':
 op=sys.argv[1];ids=list(map(int,sys.argv[2:]))or range(len(routes))
 light(0,True)
 for j in ids:shoot(j,op)

