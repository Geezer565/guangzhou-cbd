from geo import *
from math import *
import numpy as np, mapbox_earcut as ear, random,pickle
from pathlib import Path
R=random.Random(222)
U=R.uniform; pick=R.choice
out={}; mats=[]
def mat(hex,k=0):
 m=(*bytes.fromhex(hex),k)
 if m not in mats:mats.append(m)
 return mats.index(m)
def part(key):
 global V,F,M
 V,F,M=out.setdefault(key,([],[],[]))
def face(q,c):
 j=len(V);V.extend(q)
 for i in range(1,len(q)-1):F.append((j,j+i,j+i+1));M.append(c)
def ccw(p):
 if p[-1]==p[0]:p=p[:-1]
 if sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))<0:p=p[::-1]
 return p
def cap(p,z,c):
 j=len(V);V.extend((x,y,z)for x,y in p)
 for t in ear.triangulate_float64(np.asarray(p,dtype='d'),np.array([len(p)],'uint32')).reshape(-1,3)+j:F.append(tuple(t));M.append(c)
def loop(p):return zip(p,p[1:]+p[:1])
def wall(p,q,c):
 j=len(V);n=len(p);V.extend(p+q)
 for a in range(j,j+n):
  b=a+1 if a<j+n-1 else j
  F.extend(((a,b,b+n),(a,b+n,a+n)));M.extend((c,c))
def lift(p,z):return [(x,y,z)for x,y in p]
def prism(p,l,h,c,top=None):
 p=ccw(p)
 if len(p)<3:return
 wall(lift(p,l),lift(p,h),c);cap(p,h,c if top==None else top)
def rect(x,y,w,d,r=0):
 a,b=cos(r),sin(r)
 return [(x+u*w*a-v*d*b,y+u*w*b+v*d*a)for u,v in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]]
def box(x,y,w,d,l,h,c,r=0,top=None):prism(rect(x,y,w,d,r),l,h,c,top)
def el(x,y,w,d,n=24,r=0):
 return [(x+w*cos(t*tau/n+r),y+d*sin(t*tau/n+r))for t in range(n)]
def disc(x,y,w,d,l,h,c,n=24):prism(el(x,y,w,d,n),l,h,c)
def beam(a,b,r,c,n=5):
 x,y,z=a;u,v,w=b;dx,dy,dz=u-x,v-y,w-z
 L=hypot(dx,dy);D=hypot(L,dz)
 if D<.001:return
 s,t=(-dy/L,dx/L) if L else (1,0)
 B=[(r*(s*cos(i*tau/n)-dz/D*t*sin(i*tau/n)),r*(t*cos(i*tau/n)+dz/D*s*sin(i*tau/n)),r*L/D*sin(i*tau/n)) for i in range(n)]
 wall([(x+i,y+j,z+k)for i,j,k in B],[(u+i,v+j,w+k)for i,j,k in B],c)
def rail(p,r,c,n=4):
 for a,b in zip(p,p[1:]):beam(a,b,r,c,n)
def ring(p,z,r,c):rail(lift(p+p[:1],z),r,c)
def way(i):return ways[str(i)][0]
def strip(p,w,z,c):
 for (x,y),(a,b) in zip(p,p[1:]):
  L=hypot(a-x,b-y)
  if L<.01:continue
  u,v=(b-y)*w/2/L,(x-a)*w/2/L
  face([(x+u,y+v,z),(a+u,b+v,z),(a-u,b-v,z),(x-u,y-v,z)],c)
def along(p,step):
 d=step*.42
 for (x,y),(a,b) in zip(p,p[1:]):
  L=hypot(a-x,b-y)
  while d<L:
   yield x+(a-x)*d/L,y+(b-y)*d/L,(a-x)/L,(b-y)/L
   d+=step
  d-=L
def scale(p,x,y,k):return [(x+(u-x)*k,y+(v-y)*k)for u,v in p]
# Material flags 1 glass 2 residential 3 light 4 strong light 5 water 6 distant
stone=mat('9e9fa4');sil=mat('cbd3db');white=mat('ebe7df');dark=mat('29384d');zinc=mat('64768a')
glass=mat('376181',1);win=mat('354961',1);deep=mat('1c3651',1);roof=mat('687586')
ice=mat('9ddfff',3);gold=mat('ffb966',3);lamp=mat('ffcb79',4);pink=mat('ff5872',4);cyan=mat('31bcff',4);milk=mat('ffeaca',3)
green=mat('2e685e');ink=mat('294453');walk=mat('b4a6a0');road=mat('405065');lagoon=mat('2987a1')
# Canton Tower
X,Y=-87,-109
part('01 广州塔/江畔基座')
for k in range(6):disc(X,Y,103-k*5,81-k*4,0,1+k*.65,walk,52)
disc(X,Y,64,55,4,11,glass,56);disc(X,Y,66,56,11,12,sil,56)
for r in (70,88,100):ring(el(X,Y,r,.79*r,60),4 if r==70 else 2,.56,gold)
part('01 广州塔/核心筒与观景层')
disc(X,Y,8.2,7.2,0,455,win,40)
def cant(k,f):
 a=tau*k/24
 return (X+40*cos(a)*(1-f)+27*cos(a+2.39)*f,Y+30*sin(a)*(1-f)+21*sin(a+2.39)*f,454*f+6.7*sin(a+2.39)*f)
for l,h in [(14,34),(83,111),(145,167),(336,354),(371,446)]:
 for z in range(l,h,4):
  p=[cant(k,z/454)[:2]for k in range(24)];p=scale(p,X,Y,.86)
  prism(p,z,z+3.95,glass);ring(p,z+3.7,.35,ice if z%12==3 else sil)
part('01 广州塔/扭转钢架与彩灯')
spectrum=[mat(c,4)for c in 'ff460c ff1531 ff0869 ff0eaa b118ff 6720ff 2c41ff 1080ff 02baff 00ebfa 14fbbb 95fd42 ffe30d ff8122 ff2712'.split()]
for i in range(47):
 c=spectrum[round(i*14/46)]
 for j in range(24):
  a=cant(j,i/46);b=cant(j+1,i/46)
  beam(a,b,.68,c if i%2==0 else zinc)
  if i<46:
   beam(a,cant(j,(i+1)/46),1.17-.28*i/46,c,6)
   beam(a,cant(j-1,(i+1)/46),.5,c if j%3!=1 else zinc)
part('01 广州塔/摩天轮与天线')
for j in range(16):
 a=tau*j/16;x=X+23*cos(a);y=Y+18*sin(a);z=456+5.8*sin(a)
 beam((X,Y,451),(x,y,z),.7,sil)
 disc(x,y,1.85,1.85,z,z+3,milk,10)
for z,h,r in [(450,466,5.8),(466,489,4),(489,527,2.9),(527,574,1.95),(574,600,1.1)]:
 disc(X,Y,r,r,z,h,white,16)
 for j in range(z,h,5):disc(X,Y,r+.32,r+.32,j,min(h,j+2.4),pink if j%10<5 else milk,16)
disc(X,Y,1.6,1.6,598,600,pink)
# IFC
part('02 东西双塔/西塔 · 广州国际金融中心')
x,y=-216,1138
def west(k,h,r=0):
 a=tau*k/60;d=(33+2.8*cos(3*a-1.88))*(1+.07*sin(h/440*pi)-.16*(h/440)**2)+r
 return (x+d*cos(a),y+d*sin(a),h)
for i in range(22):
 z=i*20
 p=[west(k,z)for k in range(60)];q=[west(k,z+20)for k in range(60)]
 wall(p,q,deep)
 if i%4==0 or i>=20:ring([a[:2]for a in q],z+20,.66,cyan if i>=20 else ice)
 for j in range(0,60,5):
  for s in [-1,1]:rail([west(j+s*m,z+4*m,.4)for m in range(6)],.51,mat('83b1c5'))
cap([a[:2]for a in q],440,roof);disc(x,y,16,16,440,440.2,dark,36);ring(el(x,y,14,14,36),440.25,.42,milk)
part('02 东西双塔/东塔 · 周大福金融中心')
def curvebox(x,y,w,d,r):
 return [(x+u*(w*.5-r)+r*cos((i+j/5)*pi/2),y+v*(d*.5-r)+r*sin((i+j/5)*pi/2))for i,(u,v)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for j in range(6)]
for x,y,w,d,l,h in [(58,1130,65,64,0,255),(60,1132,60,59,255,375),(57,1134,54,54,375,495),(54,1137,48,48,495,530)]:
 p=curvebox(x,y,w,d,6);prism(p,l,h,glass,roof)
 for a,b,u,v in along(p+[p[0]],2.5):
  beam((a,b,l),(a,b,h),.38,sil,4)
 for z in range(l+16,h,16):ring(p,z,.28,zinc)
 for z in (h-4,h-1):ring(p,z,.83,milk if h<500 else lamp)
 for a,b in [(-1,-1),(1,1),(-1,1),(1,-1)]:
  xx,yy=x+a*(w/2-1.65),y+b*(d/2-1.65)
  beam((xx,yy,l),(xx,yy,h),.74,gold)
for k in range(4):box(55+k*4,1143,15,13,530-3,530,zinc)

part('03 文化建筑/广州大剧院 · 双砾石')
for x,y,w,d,h,r in [(-323,870,65,57,45,-.37),(-242,860,36,34,28,.4)]:
 p=[(x+w*cos(i*tau/9+r)*U(.86,1.07),y+d*sin(i*tau/9+r)*U(.85,1.02))for i in range(9)]
 a=lift(scale(p,x,y,.83),0);b=[(u,v,h*U(.35,.78))for u,v in p]
 q=[(x+(u-x)*U(.34,.78)-4,y+(v-y)*.58,h*U(.77,1.04))for u,v in p]
 for i in range(9):
  k=(i+1)%9
  for j,f in enumerate([[a[i],a[k],b[i]],[a[k],b[k],b[i]],[b[i],b[k],q[k]],[b[i],q[k],q[i]],[q[i],q[k],(x-9,y+3,h)]]):
   col=glass if j==0 or j==1 and i%3 or j==2 and i%4==1 else pick([sil,stone,white])
   face(f,col);rail(f+[f[0]],.41,gold if j==1 else white)
   if col==glass:
    for m in range(1,7):
     rail([tuple(v+(w-v)*m/7 for v,w in zip(f[0],p)) for p in f[1:]],.19,sil)
part('03 文化建筑/广东省博物馆 · 宝盒')
box(145,821,88,82,0,16,deep)
box(145,821,112,113,14,44,mat('694d4e'),zinc)
for i in range(4):
 a=i*pi/2
 for k in range(16):
  for j in range(5):
   d=(k-7.5)*7;v=57+U(0,1.6);z=14+j*6
   c=pick([dark,mat('804845'),mat('a14d42'),mat('d5563d',3)]) if R.random()<.29 else pick([zinc,mat('686474'),mat('827575')])
   box(145+v*cos(a)-d*sin(a),821+d*cos(a)+v*sin(a),3,6.82,z,z+5.8,c,a)
ring(rect(145,821,112,113),44,.62,gold)
part('03 文化建筑/广州图书馆 · 书页')
prism(way(240896441),0,9,stone)
for s in (-1,1):
 for j in range(9):
  z=9+j*4.6
  p=[(4-j*.9,986+6*s),(55,985+3*s),(125+j*.7,975+5*s),(121,975+s*(34+j*.4)),(61,985+s*39),(8-j*.56,986+33*s)]
  prism(p,z,z+4.5,win);prism(scale(p,60,985+s*19,1.03),z+2,z+4.55,white)
  if j%3==0:ring(p,z+1.6,.48,milk)
# waterfront
part('04 珠江/江水')
face([(-12000,-8500,-4),(12000,-8500,-4),(12000,9500,-4),(-12000,9500,-4)],mat('257295',5))
part('04 珠江/两岸与岛屿')
north=[(-9000,700)]+way(9768213)[151:189]+way(380359132)[2:]+[(9000,400)]
south=[(-9000,-400)]+way(9768213)[:63][::-1]+way(467773224)[::-1]+way(467773222)[::-1]+way(428129119)[::-1]+[(9000,-560)]
prism(north+[(9000,9300),(-9000,9300)],-7,0,zinc,mat('586272'))
prism(south+[(9000,-8300),(-9000,-8300)],-7,0,zinc,mat('556375'))
for i in (29167398,29327738):prism(way(i),-7,.1,stone,green)
for p in (north,south,way(29167398),way(29327738)):
 strip(p,7,.21,walk);rail(lift(p,.35),.85,gold)
 for x,y,u,v in along(p,24):
  if abs(x)<2150:beam((x,y,.35),(x,y,4.8),.28,zinc,4);disc(x,y,.93,.93,4.7,5.9,lamp,5)
part('05 公园/海心沙 · 水舞台与风帆')
box(-80,451,321,155,.12,.32,walk)
box(-74,449,300,126,.32,.48,lagoon)
for i in range(12):
 box(-247-6*i,457,6.1,155+i,0,2+i*1.85,sil if i%2 else zinc)
for i in range(16):
 a=pi*(.72+.56*i/16);b=a+pi*.56/16
 def canopy(a,k):return (-200-110*k*-cos(a),457+122*sin(a),32+10*k+9*cos(a))
 face([canopy(a,.5),canopy(b,.5),canopy(b,1.27),canopy(a,1.27)],white)
 beam(canopy(a,1.18),(*canopy(a,1.18)[:2],0),.92,zinc);beam(canopy(a,.5),canopy(b,.5),.88,milk)
for i in range(4):
 x=43;y=383+44*i
 beam((x,y,0),(x,y,87),1.25,sil)
 for s in [-1,1]:
  a=(x,y+s*1.4,79);b=(x-3,y+s*20,14);d=(x,y+s*1.4,12)
  face([a,b,d],mat('439acc',3) if i%2 else mat('6689e5',3));rail([a,b,d,a],.64,milk)
  beam((x,y,87),(x+31,y+s*18,1),.26,white)
for x in (-210,-160,-110,-60,-10):
 for k in range(12):
  y=400+k*9;beam((x,y,0),(x+2,y,U(3,10)),.6,ice)
part('05 公园/花城广场')
prism(way(243319596),.03,.21,green)
strip([(-86,622),(-89,1640),(-69,2140)],39,.34,walk)
for y,w in [(727,50),(867,42),(1000,49),(1145,49),(1273,72),(1414,72),(1600,75),(1740,81),(1880,56),(2010,36)]:
 x=-88 if y<1700 else -79
 disc(x,y,w,w*.91,.23,.44,walk,44)
 for s in (1,-1):
  a=x+s*w
  strip([(a,y-61),(a,y+61)],5,.48,walk)
  for j in range(-4,5):disc(a,y+j*12,.98,.98,.5,2.3,lamp,5)
 if y in [727,1145,1600,1880]:
  disc(x,y,w*.71,w*.57,.44,.63,lagoon,40)
  ring(el(x,y,w*.7,w*.55,44),.72,.78,ice)
  for k,(a,b) in enumerate(el(x,y,w*.46,w*.33,24)):beam((a,b,.6),(a+(x-a)*.25,b+(y-b)*.25,5+4*sin(k*pi/6)**2),.66,ice)
# bridges
part('06 桥梁/海心桥')
p=way(1024168459)
def deck(x,y):return 1+13*max(0,sin(pi*(y+11)/278))
for (x,y),(a,b) in zip(p,p[1:]):
 r=atan2(b-y,a-x);w=hypot(b-y,a-x)
 box((x+a)/2,(y+b)/2,w+1,13,deck(x,y)-2,deck(x,y),walk,r)
for s in [-1,1]:
 rail([(x+s*6,y,deck(x,y)+1.1)for x,y in p],.8,lamp)
arch=[]
for i in range(45):
 t=i/44;y=238-235*t;x=-581-67*sin(pi*t)-13*t;z=3+57*sin(pi*t)**.84
 arch.append((x,y,z))
 if 2<i<42:
  a,b=min(p,key=lambda v:abs(v[1]-y)+.28*abs(v[0]-x))
  beam((x,y,z),(a,b,deck(a,b)),.33,white)
rail(arch,2.35,white,8);rail([(x,y,z+2.15)for x,y,z in arch],.72,milk)
part('06 桥梁/猎德大桥')
for z in [-1,1]:
 pp=[]
 for j in range(27):
  t=j/26;pp.append((870+z*(16+10*sin(pi*t)-15*t**4),322+8*sin(t*pi),16+116*t))
 rail(pp,4.9,stone,8);rail([(x+z*4.8,y,a)for x,y,a in pp],.95,gold)
 for s,L in [(1,227),(-1,288)]:
  line=[]
  for j in range(31):
   t=j/30;y=322+s*t*L;a=20+109*(1-t)**2;b=881-.034*y+z*15
   line.append((b,y,a))
   if j and j%2==0:beam((b,y,16),(b,y,a),.45,milk)
  rail(line,1.05,lamp)
part('06 桥梁/跨江桥面与桥墩')
for p,w,z in [([(894,-400),(853,820)],32,16),([(-950,-320),(-1033,230),(-1040,690)],48,14),([(-85,540),(-90,647)],32,5),([(153,525),(150,663)],15,5),([(-451,540),(-397,661)],14,5),([(-488,381),(-429,433)],12,5)]:
 for (x,y),(a,b)in zip(p,p[1:]):
  r=atan2(b-y,a-x);L=hypot(a-x,b-y)
  box((x+a)/2,(y+b)/2,L+1,w,z-3,z,stone,r,road)
  for s in [-1,1]:
   u,v=sin(r)*s*w/2,-cos(r)*s*w/2
   beam((x+u,y+v,z),(a+u,b+v,z),.85,gold)
 for x,y,u,v in along(p,78 if z>10 else 35):
  if abs(x-870)<60 and 35<y<530 and abs(y-322)>40:continue
  box(x,y,w*.62,6,-5,z-2,zinc,atan2(v,u)+pi/2)
 for x,y,u,v in along(p,14):beam((x,y,z+.2),(x+u*6,y+v*6,z+.2),.35,milk)
part('04 珠江/游船')
for x,y,r in [(-253,177,-.04),(261,290,3.2),(506,120,.18),(-824,70,.23),(1124,248,3.1),(-531,593,3.2)]:
 def boat(a,b,z):return (x+a*cos(r)-b*sin(r),y+b*cos(r)+a*sin(r),z)
 for j,w in enumerate([41,35,27]):
  p=[boat(a,b,0)[:2]for a,b in [(-w/2,-4),(w*.33,-4),(w/2,-2),(w/2,2),(w*.33,4),(-w/2,4)]]
  prism(p,-4+j*3,-1+j*3,win if j else sil,stone);ring(p,-1+j*3,.49,lamp if j!=1 else cyan)
 for s in (-1,1):
  for j in range(3):beam(boat(-13,3*s,-3.8),boat(-65-j*8,s*(10+j*2),-3.8),.39,sil)

# buildings
panels=[mat(c,1)for c in '3b6780 37657b 36506a 456685 526781 67718a 486173 4a7088 40587e'.split()]
apt=[mat(c,2)for c in 'ada39a 9d928d 899098 a4a3ac 7d879d 718398'.split()]
override={299687659:26,299812753:24,299687658:26,299687657:24,334124301:23,312888482:26,312876745:30,299812754:69,312888483:152,543830124:178,543830125:147,543830127:146,543830128:123,586026851:166,586026852:138,589848492:134,589994625:141,490469707:309,334125147:116,547065944:178,503962045:223,507573198:20,589994626:145,503962044:0,511404891:0,589994627:0,511404889:0,240896441:0,240896442:0,584204634:0,184738716:0}
count=0
def num(t):
 try:return float(str(t).split(';')[0].split(' ')[0])
 except:return 0
for key,(p,t) in ways.items():
 i=int(key);x,y=center(p);a,b,e,f=bbox(p);w=b-a;d=f-e
 if not ('building'in t or 'building:part'in t) or p[0]!=p[-1] or num(t.get('layer'))<0 or t.get('building') in ['roof','train_station','construction','trn'] or t.get('location')=='underground' or abs(x)>1900 or not -1320<y<2540 or min(w,d)<3:continue
 if 'building:part'in t and not(-450<x<300 and 800<y<2140):continue
 near=abs(x)<1000 and 610<y<2200
 lv=num(t.get('building:levels'))
 h=override.get(i,num(t.get('height')) or lv*(3.88 if near else 3.16))
 if h==0 and i in override:continue
 if not h:
  if w*d<350:h=U(4,16)
  elif 300<y<560 or max(w,d)>105:h=U(12,28)
  elif near and w*d>1150:h=U(74,172)
  else:h=U(18,85) if w*d>550 else U(9,24)
 h=min(h,365)
 part(('07 珠江新城/' if near else '08 两岸街区/')+(t.get('name','') if h>148 and t.get('name') else ('北岸楼群' if y>590 else '南岸及岛上楼群')+str(int(x//450))))
 p=ccw(p);col=pick(panels if near and h>65 or h>138 else apt)
 prism(p,.02,h,col,roof);count+=1
 if h>40 and w*d>380:
  q=scale(p,x,y,.82);prism(q,h,h+2.4,zinc)
  box(x,y,min(16,w*.32),min(14,d*.3),h,h+U(3,6),stone)
 if h>85:
  c=pick([ice,ice,gold,milk,mat('5a96fa',3)])
  ring(p,h,.85,c)
  if near:
   for z in np.arange(24,h,24):ring(p,z,.43,zinc if int(z)%72 else c)
   for k,(a,b) in enumerate(p):
    if k%max(1,len(p)//6)==0:beam((a,b,0),(a,b,h),.61,c if h>140 and k%2==0 else sil,4)
 if h>195:
  prism(scale(p,x,y,.64),h+2,h+8,col);ring(scale(p,x,y,.64),h+8,.83,c)
  disc(x,y,1,1,h+8,h+10,pink,6)
print('mapped buildings',count)
part('09 远景/城市天际线')
for i in range(2850):
 x=U(-5900,5900);y=U(-4700,6650)
 if abs(x)<1860 and -1260<y<2500 or -620<y<800:continue
 h=U(22,154)*U(.5,1.35)
 box(x,y,U(33,89),U(34,88),0,h,pick(panels if h>120 else apt),0,roof)
# foliage
leaf=[mat(c)for c in ['245247','336758','316554','326d5d','49765f','597966','27575a']]
def tree(x,y,s):
 c=pick(leaf);p=el(x,y,s,s*.88,6,U(0,2))
 wall(lift(scale(p,x,y,.38),.3),lift(p,s*1.35),c)
 for a,b in loop(p):face([(*a,s*1.35),(*b,s*1.35),(x+.17*s,y,s*2.5)],c)
part('05 公园/江岸绿带')
for pp in (south,north):
 for x,y,u,v in along(pp,9):
  if abs(x)<1900:
   sign=1 if pp==north else -1
   tree(x-v*10*sign,y+u*10*sign,U(3,5))
for j in range(1800):
 x=U(-1710,-680);y=U(222,484)
 if y>324+.28*(x+450):tree(x,y,U(4,10))
for j in range(178):
 x=U(103,463);y=U(387,490)
 if not(155<x<413 and 392<y<480):tree(x,y,U(3,7))
part('05 公园/中轴林带')
for j in range(960):
 y=U(658,2110);x=-88+(1 if R.random()>.5 else -1)*U(27,55+46*exp(-((y-1570)/365)**2))
 if min(abs(y-z)for z in (727,867,1000,1145,1273,1414,1600,1740,1880,2010))>35 or abs(x+88)>69:tree(x,y,U(2.5,5.1))
part('10 街道/道路与行道树')
for i,(p,t) in ways.items():
 k=t.get('highway');x,y=center(p)
 if not k or abs(x)>1940 or not -1410<y<2570 or 'tunnel'in t or num(t.get("layer"))<0 or t.get('bridge') or t.get('indoor') or t.get('covered')=='yes':continue
 if k in ['steps','footway','pedestrian','cycleway','path','track']:
  if abs(x)<1110 and -430<y<2250:strip(p,3.3,.39,walk)
  continue
 major=k in ['motorway','primary','secondary','trunk','tertiary']
 w=max(num(t.get('lanes'))*3.6,9 if major else 5)
 strip(p,w+2,.22,zinc);strip(p,w,.27 if major else .25,road)
 if not major:continue
 for a,b,u,v in along(p,19):
  if abs(a)>1900 or not -1310<b<2530:continue
  if R.random()<.65:tree(a-v*(w*.5+3.2),b+u*(w*.5+3.2),U(2.1,4.2))
  if R.random()<.54:
   xx=a+v*w*.28;yy=b-u*w*.28
   beam((xx,yy,.84),(xx+u*3.3,yy+v*3.3,.84),.64,pick([lamp,milk,gold,pink]),4)
  beam((a,b,.36),(a+u*7,b+v*7,.36),.23,stone,3)
part('05 公园/城市绿地与广州塔广场')
for i,(p,t)in ways.items():
 x,y=center(p);a,b,d,e=bbox(p)
 if not (t.get('landuse')=='grass' or t.get('leisure') in ('park','pitch','garden')) or p[0]!=p[-1] or i in ('243319596','29167398') or abs(x)>1830 or y>2450 or y<-1290:continue
 cap(ccw(p),.136,green if t.get('leisure')!='pitch' else mat('457876'))
 if t.get('leisure')!='pitch':
  for a,b,u,v in along(p,11):
   if R.random()<.69:tree(a,b,U(2.5,5.2))
for j in range(5):
 y=-256-j*50
 for s in [-1,1]:
  x=-91+s*(55+6*cos(j))
  box(x,y,50,43,0,6,glass,0,green)
  ring(rect(x,y,50,43),6.2,.6,gold)
  for k in (-1,1):disc(x+k*11,y,9,14,6,6.35,lagoon,22)
for s in (-1,1):
 for j in range(28):
  x=-91+s*24;y=-198-j*11
  tree(x,y,3.7);disc(x+4*s,y,.72,.72,0,3,lamp,5)
for x,y in [(-638,-430),(-527,-419),(-381,-408),(-254,-399)]:
 for j in range(3):
  a=x+17*j;b=y+33*j
  box(a,b,44,20,0,53+j*6,pick(apt),-.13,roof)
  box(a,b,36,16,53+j*6,55+j*6,zinc,-.13)
# save
packed={}
for name,(v,f,m) in out.items():
 if not f:continue
 v=np.asarray(v,'f');f=np.asarray(f,'i');m=np.asarray(m,'uint16')
 packed[name]=(v,f,m)
print('groups',len(packed),'faces',sum(len(a[1])for a in packed.values()),'materials',len(mats))
pickle.dump((packed,mats),open(work/'model.dat','wb'),protocol=5)

