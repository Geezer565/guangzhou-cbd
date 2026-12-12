import forest
from PIL import Image,ImageFont,ImageDraw
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
# 实体字形
class Pen(BasePen):
 def __init__(self,g):super().__init__(g);self.rows=[]
 def _moveTo(self,p):self.rows.append([p])
 def _lineTo(self,p):self.rows[-1].append(p)
 def _qCurveToOne(self,m,b):
  a=self.rows[-1][-1]
  for i in range(1,6):
   t=i/5;self._lineTo(tuple((1-t)**2*x+2*t*(1-t)*y+t*t*z for x,y,z in zip(a,m,b)))
 def _closePath(self):pass
font=TTFont('C:/Windows/Fonts/msyhbd.ttc',fontNumber=0);gs=font.getGlyphSet();cmap=font.getBestCmap()
def text3(s,x,y,z,h,c,r=0,flat=False):
 sc=h/font['head'].unitsPerEm
 dx=-sum(gs[cmap[ord(q)]].width for q in s)*sc*.5
 for q in s:
  gl=gs[cmap[ord(q)]];p=Pen(gs);gl.draw(p)
  def tf(a,b):
   u=dx+a*sc;v=b*sc
   return (x+u*cos(r)-(v if flat else 0)*sin(r),y+u*sin(r)+(v if flat else 0)*cos(r),z+(0 if flat else v))
  rows=[l for l in p.rows if len(l)>2]
  def area(l):return sum(a*d-b*c for (a,b),(c,d) in loop(l))
  def inside(p,l):
   a,b=p;return sum((v>b)!=(y>b) and a<(x-u)*(b-v)/(y-v)+u for (u,v),(x,y) in loop(l))%2
  for l in rows:
   if area(l)>=0:continue
   rings=[l]+[f for f in rows if area(f)>0 and inside(f[0],l)]
   v=np.array(sum(rings,[]),'d');tri=ear.triangulate_float64(v,np.cumsum(list(map(len,rings)),dtype='uint32')).reshape(-1,3)
   for t in tri:face([tf(*v[i])for i in t],c)
  dx+=sc*gl.width
def oval(x,y,z,w,d,h,c,n=16,m=7):
 for i in range(m):
  a=pi*(i/m-.5);b=a+pi/m
  wall(lift(el(x,y,w*cos(a),d*cos(a),n),z+h*sin(a)),lift(el(x,y,w*cos(b),d*cos(b),n),z+h*sin(b)),c)
def seg(a,b,t):return tuple(x*(1-t)+y*t for x,y in zip(a,b))
def rib(p,z,h,c):wall(lift(p,z),lift(p,z+h),c)
def bevel(x,y,w,d,r,n=7):
 return [(x+u*(w*.5-r)+r*cos((i+j/n)*pi/2),y+v*(d*.5-r)+r*sin((i+j/n)*pi/2))for i,(u,v)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for j in range(n+1)]
metal=mat('bbc7cc',8);steel=mat('657888',8);titan=mat('454e57',8);pane=mat('286080',7);clear=mat('5c99b1',7);tile=mat('d5cec0',9)
clay=mat('ce4227');blue=mat('104060',7);wood=mat('ae7343',12);golden=mat('b88c54',8)
green=mat('71974a',10);walk=mat('b9b2a6',9);road=mat('48505a',13);lagoon=mat('42a0ac',11)
X,Y=-87,-109
part('01 广州塔/裙楼 · 入口雨篷')
for k in range(11):disc(X,Y,99-k*.68,76-k*.68,0,.2+k*.162,walk,96)
for k in range(3):
 p=el(X,Y,67-k,52-k,120);z=1.82+3.61*k
 prism(p,z,z+3.61,pane);prism(scale(p,X,Y,1.04),z+3.28,z+3.68,metal)
 for a,b in p:beam((a,b,z),(a,b,z+3.6),.089,metal,6)
for k in range(4):
 p=el(X,Y,68+k*1.8,53+k*1.8,128);ring(p,12.92+.1*k,.135,white)
text3('广州塔    CANTON TOWER',X,Y+53,8.45,2.8,milk,pi)
part('01 广州塔/钢管柱 · 环梁 · 斜撑')
def cant(k,f):
 a=tau*k/24
 u=40*cos(a)*(1-f)+27*cos(a+2.35619)*f;v=30*sin(a)*(1-f)+20.25*sin(a+2.35619)*f
 return (X+u+.9*f,Y+v-1.6*f,450*f+4*sin(a+2.35619)*f)
spec=[mat(c,4)for c in 'ff4f30 ff2739 ff1763 f11e91 da1cce ad31f2 6d3cfc 374def 196eee 0a9def 05c8e9 10e7bc 74ee5d dee546 ffc145 ff812b ff4437'.split()]
for i in range(46):
 c=spec[round(i*16/45)]
 for j in range(24):
  a=cant(j,i/46);b=cant(j+1,i/46);d=cant(j,(i+1)/46)
  beam(a,b,.385,c,8);beam(a,d,.97-.39*i/46,c,10)
  beam(a,cant(j-1,(i+1)/46),.292,c,7)
  beam(seg(a,d,.05),seg(a,d,.074),1.005-.39*i/46,metal,10)
  if j%3==0:beam(a,(X+(a[0]-X)*.26,Y+(a[1]-Y)*.26,a[2]),.24,steel)
ring([cant(k,1)[:2]for k in range(24)],447,.18,metal)
part('01 广州塔/观景厅 · 玻璃分格与空中栈道')
disc(X,Y,7.4,6.58,0,450,stone,64)
for a,b in el(X,Y,7.45,6.63,36):beam((a,b,0),(a,b,449),.081,metal)
for l,h in [(14,34),(83,111),(145,167),(336,354),(365,444)]:
 for z in range(l,h,4):
  p=scale([cant(k/3,z/450)[:2]for k in range(72)],X,Y,.825)
  prism(p,z,z+4,pane);rib(scale(p,X,Y,1.007),z+3.36,.64,titan)
  ring(p,z+3.57,.11,milk if z%12==3 else metal)
  for a,b in p:beam((a,b,z),(a,b,z+3.95),.062,metal,4)
for i in range(576):
 a=i*.0436;b=a+.0436;z=166+i*.29
 def stair(t,r,h):return (X+r*cos(t),Y+r*.86*sin(t),h)
 face([stair(a,7.2,z),stair(a,9.1,z),stair(b,9.1,z),stair(b,7.2,z)],metal)
 beam(stair(a,9.1,z+1),stair(b,9.1,z+1.29),.052,steel)
 if i%4==0:beam(stair(a,9.1,z),stair(a,9.1,z+1),.042,steel)
part('01 广州塔/塔顶观景台 · 轨道')
disc(X,Y,19.5,15.1,444,447,steel,96)
for i in range(9):
 r=18.75-i*1.06;z=447.16+.18*i
 disc(X,Y,r,.76*r,z-.22,z,tile,96)
 for a,b in el(X,Y,r-.26,(r-.26)*.76,64):disc(a,b,.081,.081,z,z+.048,lamp,6)
def track(a,r,z):return X+(25+r)*cos(a),Y-1.6+(19+r)*sin(a),451.15+4*sin(a)+z
for i in range(192):
 a=i*pi/96;b=a+pi/96
 for r,h,w,c in [(-1.52,0,.19,metal),(1.52,0,.19,metal),(-1,0,.1,steel),(1,0,.1,steel),(-1.62,1.22,.034,sil),(1.62,1.22,.034,sil),(-1.62,.58,.026,steel),(1.62,.58,.026,steel)]:
  beam(track(a,r,h),track(b,r,h),w,c,5)
 face([track(a,-1.62,-.1),track(a,1.62,-.1),track(b,1.62,-.1),track(b,-1.62,-.1)],titan)
 for s in (-1,1):beam(track(a,s*1.62,0),track(a,s*1.62,1.22),.037,metal,5)
 if i%4==0:
  beam(track(a,0,-.46),(X+18*cos(a),Y+13*sin(a),445),.23,white)
  beam(track(a,-1.6,-.36),track(a,1.6,-.36),.14,metal)
for i in range(16):
 a=tau*i/16;x,y,z=track(a,0,2.03)
 part('01 广州塔/摩天轮 · %02d 号舱'%(i+1))
 disc(x,y,1.01,1.01,z-1.93,z-1.39,titan,24)
 oval(x,y,z,1.63,1.63,1.69,clear,48,20)
 for k in range(10):
  t=a+k*tau/10
  rail([(x+1.638*cos(t)*cos(b),y+1.638*sin(t)*cos(b),z+1.694*sin(b))for b in np.linspace(-.99,.96,13)],.048,clay if k%5<2 else metal,5)
 for q in [-1.18,-.96,.91,1.13]:ring(el(x,y,1.653*cos(q),1.653*cos(q),48),z+1.69*sin(q),.052,clay)
 disc(x,y,1.02,1.02,z+1.315,z+1.695,white,48)
 ring(el(x,y,.948,.948,48),z+1.697,.033,clay)
 ring(el(x,y,.81,.81,48),z+1.697,.018,clay)
 for m in range(4):
  r=a+m*pi/2
  f,g=x+1.62*cos(r),y+1.62*sin(r)
  beam((f,g,z-.2),(f,g,z+.25),.052,titan)
  for s in (-1,1):
   beam((f,g,z+s*.13),(f-.08*sin(r),g+.08*cos(r),z+s*.13),.036,metal)
 disc(x,y,.69,.69,z+1.697,z+1.708,dark,32)
 text3(str(i+1),x,y-.23,z+1.719,.73,white,flat=True)
part('01 广州塔/桅杆 · 平台和格构支撑')
disc(X,Y,5,5,448,489,titan,16)
for i in range(8):
 a=pi*i/4
 def mast(j,z):
  r=6.3-max(0,z-466)*.065;t=a+j*pi/4
  return (X+r*cos(t),Y+r*sin(t),z)
 for z in range(449,504,5):
  beam(mast(0,z),mast(0,z+5),.36,white,8)
  beam(mast(0,z),mast(1,z+5),.108,metal)
  beam(mast(1,z),mast(0,z+5),.108,metal)
  beam(mast(0,z),mast(1,z),.16,metal)
for z,h,r in [(489,522,2.51),(522,565,1.83),(565,590,1.19),(590,600,.58)]:
 disc(X,Y,r,r,z,h,white,24)
 for j in range(z,h,6):
  disc(X,Y,r+.06,r+.06,j,min(h,j+2.3),clay,24)
  ring(el(X,Y,r+.1,r+.1,24),j,.094,milk)
 for k in range(8):
  a=k*pi/4;beam((X+r*cos(a),Y+r*sin(a),z),(X+r*cos(a),Y+r*sin(a),h),.093,metal)
for z,r in [(466,7.5),(486,6.5),(508,4),(523,3.2),(564,2.5)]:
 disc(X,Y,r,r,z,z+.32,steel,32);ring(el(X,Y,r,r,32),z+1.42,.072,metal)
 for a,b in el(X,Y,r,r,32):beam((a,b,z),(a,b,z+1.42),.048,white)
disc(X,Y,.67,.67,599,600,pink)

