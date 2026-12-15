from pathlib import Path
source=Path('city.py').read_text('utf-8-sig')
def use(f):exec(compile(Path(f+'.py').read_text('utf-8-sig'),f+'.py','exec'),globals())
exec(source[:source.index('# Canton Tower')])
use('towers');use('twins');use('culture')
exec(source[source.index('# waterfront'):source.index("part('05 公园/海心沙")].replace(',.85,gold)',',.145,gold)').replace(',.93,.93,4.7,5.9',',.24,.24,4.7,4.86').replace(',.28,zinc,4)',',.071,zinc,6)'))
use('park');use('river')
# The replacement spans have their own decks and approaches.
exec(source[source.index("part('06 桥梁/跨江桥面"):source.index("part('04 珠江/游船')")].replace('([(894,-400),(853,820)],32,16),','').replace('([(-950,-320),(-1033,230),(-1040,690)],48,14),','').replace(',([(-488,381),(-429,433)],12,5)','').replace(',.85,gold)',',.22,gold)').replace(',.35,milk)',',.12,white)'))
use('bridges')
# facades
roofplots=[]
def decor(p,x,y,w,d,h):
 if int(key) not in special:roofplots.append((p,x,y,w,d,h))
 if min(w,d)<22:return
 t=R.getstate()
 # Recessed entry, paired glass doors, thin bronze canopy and edge lighting.
 k=abs(int(x*7+y*13))
 if abs(x)<1220 and -720<y<2140 and 25<h<334 and not (abs(x+88)<97 and y>654):
  a,b=max(loop(p),key=lambda ab:dist(*ab))
  if dist(a,b)>15:
   wx,wy=seg(a,b,.5)
   heading=atan2(b[1]-a[1],b[0]-a[0])
   def detail(l,q,w0,d0,z0,z1,m0):
    box(wx+cos(heading)*l+sin(heading)*q,wy+sin(heading)*l-cos(heading)*q,w0,d0,z0,z1,m0,heading)
   trim=(mat('ab9374',8),mat('607985',8),mat('b3b8b6',8))[k%3]
   detail(0,.07,9,.31,.16,4.62,deep)
   detail(0,.76,10,1.78,.15,.36,stone)
   for colx in (-4.48,-2,-.04,2,4.48):detail(colx,.32,.105,.14,.37,4.76,trim)
   detail(0,1.13,10.3,2.55,4.64,4.94,trim)
   detail(0,2.23,9.9,.09,4.61,4.68,milk)
   for side in (-1,1):detail(side*4.76,2.04,.18,.18,.15,4.71,trim)
 if h>55:
  if k%4 in (0,2) and min(w,d)>30 and h<235:
   ring(scale(p,x,y,.958),h+.54,.115,sil)
   if k%4==0:
    for j in range(4):
     box(x,y+(j-1.5)*1.49,min(w*.38,16),1.22,h+6.42,h+6.67,mat('304966',8))
     for side in (-1,1):box(x+side*min(w*.17,6),y+(j-1.5)*1.49,.24,.26,h+2.36,h+6.42,zinc)
   else:
    beam((x,y,h+2),(x,y,h+12),.12,steel)
    disc(x,y,.19,.19,h+12,h+12.28,pink,7)
  for i in range(2+k%2):
   ax,ay=x+(i-1)*min(7,w*.16),y
   box(ax,ay,4.2,6,h+2.35,h+5.9,steel)
   for k in [-1,1]:
    disc(ax,ay+1.45*k,1.3,1.3,h+5.9,h+6.12,dark,10)
    ring(el(ax,ay+1.45*k,1.25,1.25,10),h+6.15,.064,metal)
 if h>85 and -790<x<850 and 600<y<2240:
  pp=scale(p,x,y,1.006)
  for a,b,u,v in along(pp+[pp[0]],pick([2.5,3,4.3,5])):
   beam((a,b,1),(a,b,h),.138,pick([steel,sil,metal]),4)
  for z in np.arange(4.2,h-1,(8.4,12.6,16.8)[k%3]):rib(pp,z,.38,steel)
  for aa,bb in loop(p):
   if dist(aa,bb)>21:
    for d0 in [.14,.5,.86]:
     q=seg(aa,bb,d0);beam((*q,0),(*q,7),.37,metal)
    beam((*aa,7),(*bb,7),.63,metal)
 elif 26<h<123 and abs(x)<1270:
  for a,b in loop(p):
   if dist(a,b)<14:continue
   u,v=seg(a,b,.45);r=atan2(b[1]-a[1],b[0]-a[0]);w=min(dist(a,b)*.43,12)
   for i in range(2,int(h//3.28)):
    if i%2:continue
    box(u,v,w,2.14,i*3.28,i*3.28+.37,sil,r)
    box(u+sin(r)*.95,v-cos(r)*.95,w,.17,i*3.28+.37,i*3.28+1.02,steel,r)
 R.setstate(t)
body=source[source.index('# buildings'):source.index('# foliage')]
body=body.replace('prism(p,.02,h,col,roof);count+=1','prism(p,.02,h,col,roof);count+=1;decor(p,x,y,w,d,h)').replace('h,.85,c','h,.22,c').replace('h+8,.83,c','h+8,.25,c').replace('z,.43,zinc','z,.18,zinc').replace('),.61,c', '),.19,c').replace('490469707:309','490469707:309,312888942:360,240896445:0,521222276:0').replace('x=U(-5900,5900);y=U(-4700,6650)','x=U(-5900,5900);y=U(-4700,6650)').replace('box(x,y,U(33,89),U(34,88),0,h,pick(panels if h>120 else apt),0,roof)','box(x,y,U(33,80),U(34,82),0,h,pick(panels if h>120 else apt),.05,roof)')
# Keep the original RNG progression for the adjacent blocks.
special={1235572212,1336813586,847909993,312876745,295928085,511475343,511475344,511475345,511475346,511475348,511475349,511475350,511475351,511475352,544131099}
body=body.replace(" p=ccw(p);col=", " if i in special:part('replaced')\n p=ccw(p);col=")
exec(body)
out.pop('replaced')

# city beyond the data boundary, clustered groups and mountain outline
for i in range(2000):
 x=U(-5400,5400);y=U(-4050,5700)
 if abs(x)<1890 and -1310<y<2560 or -570<y<800:continue
 for k in range(2):box(x+33*k,y+11*k,25,32,0,U(12,68),pick(apt),.2,roof)
part('09 远景/北侧山脊')
for j in range(3):
 for i in range(164):
  def ridge(t):
   return (-7900+t*91,8060+j*413,172+j*62+174*sin(t*.065+2)**4+46*sin(.41*t+j)+24*sin(1.3*t))
  a,b=ridge(i),ridge(i+1)
  face([a,b,(b[0],b[1]-1350,0),(a[0],a[1]-1350,0)],mat('436356'))
exec(source[source.index("part('05 公园/江岸绿带')"):source.index("part('05 公园/中轴林带')")].replace('if abs(x)<1900:', 'if abs(x)<1900 and not(-366<x<173 and y<130):'))
streets=source[source.index("part('10 街道/道路与行道树')"):source.index('# save')]
streets=streets.replace('if k in [','if (-145<x<-25 and 655<y<1170) or (-350<x<160 and 360<y<541):continue\n if k in [').replace('beam((xx,yy,.84),(xx+u*3.3,yy+v*3.3,.84),.64,pick([lamp,milk,gold,pink]),4)',"plant(pick(['car','car2','car3']),xx,yy,.286,1,atan2(v,u))").replace(',.23,stone,3)',',.089,white,4)').replace(',.72,.72,0,3,lamp,5)',',.11,.11,0,3,lamp,6)')
streets=streets[:streets.index('for j in range(5):\n y=-256')]+streets[streets.index('for x,y in [(-638'): ]
exec(streets)
part('15 花城广场/树下与花池')
for k in range(70):
 u=U(-1,1);v=U(-1,1)
 if abs(u)<.65:plant(pick(['broad','broad2','flower']),-87+u*260,-1-abs(v)*12,.25,U(.62,.92))
for s in [-1,1]:
 for j in range(22):
  x=-88+s*30.3;y=750+12*j
  box(x,y,1.74,10.8,.4,1.04,sil,0,green)
  for u in range(8):plant('petals',x,y+u*1.29-4.5,1.04,1,pick([0,pi]))
  for i in range(40):
   u=x+U(-.73,.73);v=y+U(-4.9,4.9)
   pass
part('15 花城广场/广场 · 导视与城市家具')
for s in [-1,1]:
 x=-88+s*26.5;y=804
 box(x,y,1.28,.21,.43,3.28,titan)
 box(x,y,1.19,.23,2.87,3.24,mat('216459'))
 for j in range(4):
  txt=['花城广场','广州图书馆','广东省博物馆','广州大剧院'][j]
  text3(txt,x,y-.122,2.941-j*.39,.177 if not j else .134,white)
  text3(txt,x,y+.122,2.941-j*.39,.177 if not j else .134,white,pi)
 for j in range(9):
  disc(x-1.5+j*.37,y-1.36,.069,.069,.43,.92,steel,10)
  disc(x-1.5+j*.37,y-1.36,.074,.074,.84,.87,milk,10)
instances=[a for a in instances if not (abs(a[1]+88)<29.1 and 737<a[2]<1100 and a[0] in ['grove','grove2','compact'])]
for j,(kind,x,y,z,k,a) in enumerate(instances):
 if kind in ('grove','grove2','compact') and ((abs(x+88)<100 and 648<y<1190) or (-397<x<224 and 635<y<1040) or (abs(x+87)<250 and -80<y<45)):
  instances[j]=(pick(['broad','broad2']),x,y,z,k,a)
 if kind=='flower' and k>.42:instances[j]=('kapok',x,y,z,k,a)
 if kind=='bush':instances[j]=('shrub',x,y,z,k,a)
use('plants')
if Path('green.py').exists():use('green')
use('edge')
use('streetscape')
use('square')
use('plaza_garden')
use('leafwork')
use('haixin')
use('landmarks')
use('southmall')
use('island')
use('waterfront')
use('courts')
use('neighborhood')
use('people')
from config import work
# save
print('instances',len(instances))
pickle.dump(instances,open(work/'inst.dat','wb'))
exec(source[source.index('packed={}'):].replace(' in out.items():',' in list(out.items()):').replace(' packed[name]', ' del out[name]\n packed[name]'))
