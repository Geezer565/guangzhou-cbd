"""Huacheng Square: a layered fountain, a planted kapok medallion and shaded borders.
Only objects beginning with 喷泉水柱 should pulse, around pool level 0.845 m.
"""
def plaza_garden():
 rng=random.Random(120572)
 u=rng.uniform;choice=rng.choice
 frost=mat('d5f6ff',3);azure=mat('519fdf',3)
 roses=[mat(v)for v in ['a1264d','ca4065','e56b7c','eb9294']]
 orange=[mat(v)for v in ['b74c26','d56d34','ed913d','f6bc5e']]
 cream=[mat(v)for v in ['d17a90','efafab','f1d6c2']]
 leaves=[mat(v,10)for v in ['294d3d','33604a','476439','527644','6e8445','8b9d54']]
 level=.845
 def bead(x,y,z,w,h,c):
  a=(x-w,y,z);b=(x,y-w,z);d=(x+w,y,z);e=(x,y+w,z)
  for p,q in ((a,b),(b,d),(d,e),(e,a)):
   face([p,q,(x,y,z+h)],c);face([q,p,(x,y,z-h)],c)
 def border(cx,cy,w,d):
  # Segment joints and a recessed warm-white ring under the coping.
  def loc(k,a,z):return cx+(w+k)*cos(a),cy+(d+k)*sin(a),z
  n=112 if w>20 else 88
  for i in range(n):
   a=i*tau/n+.00062;b=(i+1)*tau/n-.00062
   for r,t,h,l,c in [(.42,.42,.61,.91,titan),(.42,.49,.91,.955,sil),
                     (.49,1.45,.955,.955,walk if i%4 else tile),
                     (1.45,1.50,.955,.911,sil),(1.50,1.50,.911,.83,stone),
                     (1.5,1.32,.83,.818,zinc),(1.32,1.32,.818,.76,gold),
                     (1.32,1.32,.76,.617,titan)]:
    face([loc(r,a,h),loc(t,a,l),loc(t,b,l),loc(r,b,h)],c)
   if not i%4:
    p=loc(2.02,a,.624);disc(*p[:2],.123,.123,.618,.636,titan,8)
    disc(*p[:2],.086,.086,.637,.646,milk,8)
 part('15 花城广场/音乐喷泉 · 花岗岩坐凳与洗墙灯')
 border(-86,1142,27.4,17.5)
 def pool(r,a):return -86+27.4*r*cos(a),1142+17.5*r*sin(a)
 # The existing outer 80 arcs run from r=.80 to r=.57. Keep their hardware in place.
 part('15 花城广场/音乐喷泉 · 水下灯阵和喷头')
 def nozzle(x,y,r,c):
  disc(x,y,r*2.4,r*2.4,level-.01,level+.026,steel,12)
  disc(x,y,r*2,r*2,level+.025,level+.043,c,12)
  disc(x,y,r*1.22,r*1.22,level+.042,level+.099,golden,10)
  disc(x,y,r*.93,r*.93,level+.099,level+.101,blue,10)
 for j in range(80):
  a=j*tau/80;x,y=pool(.823,a)
  disc(x,y,.208,.208,level-.006,level+.022,titan,10)
  disc(x,y,.167,.167,level+.022,level+.035,gold if j%5==0 else ice,10)
  x,y=pool(.57,a)
  if not j%2:ring(el(x,y,.33,.22,12,a),.871,.015,ice)
 for f,c in ((.933,gold),(.928,steel),(.72,azure)):
  ring(el(-86,1142,27.4*f,17.5*f,176),level+.023,.019,c)
 jets={label:[] for label in ('主喷','花冠','交织','外弧')}
 def plan(label,start,end,height,r,c):
  nozzle(*start,r,c);jets[label].append((start,end,height,r,c))
 plan('主喷',(-86,1142),(-85.79,1142.28),15.3,.219,frost)
 for j in range(12):
  a=tau*j/12
  plan('主喷',pool(.047,a),pool(.17,a+.09),u(10.6,13.8),.096,ice if j%3 else frost)
 for j in range(24):
  a=tau*j/24
  plan('花冠',pool(.13,a),pool(.42,a+.24),7.1+2.65*cos(3*a)**2,
       .084,gold if j%4==0 else frost if j%2 else ice)
 for j in range(32):
  a=tau*j/32
  plan('交织',pool(.45,a),pool(.209,a+(-.62 if j%2 else .62)),
       4.28+2.04*abs(sin(4*a)),.071,pink if j%8==1 else azure if j%2 else ice)
 for j in range(40):
  a=tau*(j+.5)/40
  plan('外弧',pool(.526,a),pool(.709,a+.084),1.1+1.56*cos(5*a)**2,.059,gold if j%5==0 else ice)
 def spray(start,end,h,r,c):
  # Cross-sections are normal to the local ballistic tangent, including near the apex.
  x,y=start;dx=end[0]-x;dy=end[1]-y;d=hypot(dx,dy)
  ex=dx/d;ey=dy/d;k=24 if h>7 else 16
  def axis(t):
   return x+dx*t,y+dy*t,level+.054*(1-t)+4*h*t*(1-t)
  prev=None
  for j in range(k+1):
   t=j/k
   # Narrow continuous lower stream. The return side breaks into separate droplets.
   w=r*(.92+.29*sin(t*pi)-.56*t)*u(.93,1.07)
   if j>=k-1:w*=.65
   x0,y0,z0=axis(t)
   slope=4*h*(1-2*t)-.054;length=hypot(slope,d)
   p=[]
   for q in range(5):
    a=q*tau/5
    b=w*cos(a);f=w*sin(a)/length
    p.append((x0-ey*b-ex*f*slope,y0+ex*b-ey*f*slope,z0+f*d))
   if prev is not None:
    for q in range(5):
     col=c if q!=1 or c==pink else frost
     if j>k*.72 and q%2==0 and rng.random()<.24:continue
     face([prev[q-1],prev[q],p[q],p[q-1]],col)
   prev=p
  mist=random.Random(int((x+500)*1235+y*137))
  for j in range(69 if h>7 else 27):
   t=mist.uniform(.37,.97)
   X,Y,Z=axis(t);scatter=r*(1.25+3.74*t)
   w=mist.uniform(.011,.041)
   bead(X+mist.gauss(0,scatter),Y+mist.gauss(0,scatter),max(level+.054,Z+mist.gauss(0,scatter)),w,w*mist.uniform(1.4,3.8),ice)
  for j in range(24 if h>7 else 10):
   t=u(.39,.57) if j%3==0 else u(.48,.996)
   X,Y,Z=axis(t);w=r*u(.14,.51);scatter=(.46+t)*r*3.1
   bead(X+u(-scatter,scatter),Y+u(-scatter,scatter),max(level+.09,Z+u(-scatter,scatter)),
        w,w*u(1.1,2.35),choice((ice,frost,c)))
  for j in range(6):
   a=j*2.4;s=u(.064,.38);w=u(.022,.048)
   bead(end[0]+s*cos(a),end[1]+s*sin(a),level+u(.08,.28),w,w*1.52,choice((frost,ice)))
 for label,data in jets.items():
  part('15 花城广场/喷泉水柱 · '+label)
  for row in data:spray(*row)
 # Flower compositions use dense heads on planted, slightly domed beds rather than flat decals.
 def bloom(x,y,z,r,col):
  # Small mixed heads; the folded perimeter and yellow center stay visible in grazing views.
  a=u(0,pi);p=[]
  for i in range(8):
   t=a+i*pi/4;w=r*(1 if i%2==0 else .64)
   p.append((x+w*cos(t),y+w*sin(t),z+u(.04,.45)*r))
  face([p[0],p[1],p[2],(x,y,z),p[6],p[7]],col)
  face([p[4],p[5],p[6],(x,y,z),p[2],p[3]],col)
  if r>.089:
   face([(x-r*.22,y-r*.16,z+.28*r),(x+r*.25,y-r*.19,z+.31*r),(x,y+.286*r,z+.37*r)],orange[3])
 part('15 花城广场/南广场 · 木棉花坛与石座')
 border(-88,702,19,16)
 # Five recurved petals modelled as planted mounds of red and coral flowers.
 for j in range(5):
  a=j*tau/5+pi/2
  def kapok(t,s):
   v=1.66+t*11.1;w=(.08+.92*sin(t*pi)**.56)*4.28
   b=w*s+.85*sin(t*pi)
   z=.886+sin(pi*t)**.76*(.59+.65*(1-s*s))+.29*t*t
   return -88+v*cos(a)-b*sin(a),702+.84*(v*sin(a)+b*cos(a)),z
  for k in range(18):
   l=k/18;r=(k+1)/18
   for i in range(8):
    m=-1+i/4;n=m+.25
    c=choice(roses[:2] if i in (0,7) else orange[:2] if i in (3,4) else roses[1:3])
    face([kapok(l,m),kapok(r,m),kapok(r,n),kapok(l,n)],c)
   for s in (-1,1):
    p=kapok(l,s);q=kapok(r,s)
    face([(*p[:2],.845),(*q[:2],.845),q,p],choice(leaves[:3]))
    beam(p,q,.046,choice(leaves[2:]),4)
  for k in range(310):
   t=u(.025,.985);s=u(-.986,.986);x,y,z=kapok(t,s)
   bloom(x,y,z+u(.024,.065),u(.087,.195),choice(roses[1:] if abs(s)>.29 else orange[1:]))
  for k in range(11):
   b=a+.54+u(-.1,.1);r=u(7.3,11.7)
   instances.append(('mound',-88+r*cos(b),702+.84*r*sin(b),.845,u(.48,.89),b))
  for k in range(5):
   t=.22+k*.164;X,Y,Z=kapok(t,1)
   disc(X,Y,.088,.088,Z,Z+.062,gold,7)
 disc(-88,702,2.46,2.12,.84,1.29,leaves[2],42)
 for j in range(66):
  a=j*2.4;r=2.12*sqrt((j+.5)/66);h=1.86-.153*r+u(-.076,.14)
  x=-88+r*cos(a);y=702+.85*r*sin(a)
  beam((-88+.65*r*cos(a),702+.57*r*sin(a),1.29),(x,y,h),.056,golden,4)
  bead(x,y,h,.118,.147,gold if j%5==0 else orange[3])
 # Beds stop inside the old raised planters, leaving the seating and pedestrian corridor free.
 part('15 花城广场/林带 · 曲线花境与低位庭灯')
 for side in (-1,1):
  for i in range(1,27):
   y0=702+15*i
   def band(t,s):
    w=.66+.17*cos(2*pi*t)
    offset=35.07+s*w+.21*sin(2*pi*t+.53*i)
    return -88+side*offset,y0+12.7*(t-.5),.725+.17*sin(pi*t)**.44+.115*(s+1)
   colors=(roses,cream,roses,orange)[(i//2)%4]
   for k in range(16):
    a=k/16;b=(k+1)/16
    for s,t in [(-1,-.52),(-.52,.31),(.31,1)]:
     face([band(a,s),band(b,s),band(b,t),band(a,t)],choice(leaves[1:4] if s!=-.52 else colors[:2]))
    p=band(a,-1);q=band(b,-1)
    face([(*p[:2],.661),(*q[:2],.661),q,p],leaves[1])
   for k in range(64):
    t=(k+u(.1,.95))/64;s=u(-.8,.57)
    x,y,z=band(t,s);bloom(x,y,z+u(.013,.051),u(.055,.129),choice(colors))
   for k in [-1,1]:
    x,y,z=band(.28 if k<0 else .75,-.78)
    disc(x,y,.084,.084,.665,1.14,titan,7)
    disc(x,y,.109,.109,1.14,1.256,milk,9)
    disc(x,y,.143,.143,1.256,1.292,steel,9)
 print('plaza gardens',sum(len(f)for name,(v,f,m) in out.items()if name.startswith('15 ')),'faces')
plaza_garden()
