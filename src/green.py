"""Layered tree crowns, planting beds and planted setbacks for Zhujiang New Town."""
def city_gardens():
 from PIL import Image, ImageDraw
 rng=random.Random(73349); rnd=rng.random; u=rng.uniform; choose=rng.choice
 def put(name,x,y,z,k,r=None):
  instances.append((name,x,y,z,k,u(0,tau) if r is None else r))
 def fresh(key):
  out.pop('@/'+key,None);part('@/'+key)
 def palette(v,kind=10): return [mat(c,kind)for c in v.split()]
 green_sets=[
  palette('203d2d 2f5032 476439 527644 66844d 819954'),
  palette('1b3930 294d3d 33604a 427551 5b8754 77975a'),
  palette('2c4329 3c552d 556d35 6e8445 8b9d54 a9b362')]
 bark=mat('604e39',12)
 # Billowing crown masses and small, irregular fringe sprigs instead of conical clusters.
 def crown(x,y,z,s,width,height,colors,j):
  a=u(0,tau)
  def pt(k,r,h):
   b=a+k*tau/5
   return x+cos(b)*s*r*width,y+sin(b)*s*r,z+s*h*height
  low=pt(.5,.21,-.85);high=pt(2,.27,.9)
  p=[pt(i,u(.76,1.18),u(-.47,-.11)) for i in range(5)]
  q=[pt(i+.45,u(.67,1.02),u(.36,.73)) for i in range(5)]
  for i in range(5):
   l=i-1
   face([p[i],p[l],low],choose(colors[:2]))
   face([p[l],p[i],q[l]],choose(colors[1:4]))
   face([q[l],p[i],q[i]],choose(colors[j:j+3]))
   face([q[l],q[i],high],choose(colors[j+1:j+4]))
  for i in range(6):
   b=i*2.4;d=cos(b)*s;f=sin(b)*s
   h=u(.07,.78);r=u(.58,.98)
   X=x+r*d*width;Y=y+r*f;Z=z+s*height*h
   face([(X-.36*d,Y-.36*f,Z-.33*s),(X+.24*d-.29*f,Y+.24*f+.29*d,Z-.07*s),
         (X+.29*d+.08*f,Y+.29*f-.08*d,Z+.34*s),(X-.21*d+.26*f,Y-.21*f-.26*d,Z+.19*s)],choose(colors[2:]))
 for j,n in enumerate(('grove','grove2','compact')):
  fresh(n);colors=green_sets[j]
  beam((0,0,-.22),(.23,.18,4.9),.215,bark,5)
  for i in range(7):
   t=i*2.43+u(-.24,.24)
   r=(2.65,2.27,1.94)[j] if i<5 else (1.13 if i==5 else .28)
   x,y=r*cos(t),r*sin(t)
   z=(5.88,6.19,5.64)[j]+i*(.37,.48,.41)[j]+u(-.4,.4)
   beam((.14,.12,u(2.6,3.74)),(x,y,z),.109,bark,3)
   crown(x,y,z,u(1.87,2.6),[1.1,.93,.94][j],[.85,1.06,.91][j],colors,1+(i>2))
 # Mix cooler interior foliage and occasional warm new growth in the shared crowns.
 variation=random.Random(7201)
 for idx,name in enumerate(('broad','broad2','detail','shrub','bush','palm')):
  if '@/'+name not in out:continue
  verts,faces,ids=out['@/'+name]
  colors=green_sets[(1,0,1,2,0,0)[idx]]
  for i,mid in enumerate(ids):
   r,g,b,tag=mats[mid]
   if tag!=10 or r>=g:continue
   x,y,z=verts[faces[i][0]]
   temp=.37*sin(1.27*x+.78*z)+.48*cos(.9*y-.7*z)+variation.uniform(-.43,.43)
   rank=max(0,min(5,round((g-59)/23+.13*(z-5)+temp)))
   ids[i]=colors[rank]
 fresh('mound')
 for i in range(4):
  a=i*2.4; crown(.55*cos(a),.5*sin(a),.48,u(.64,.96),1.09,.69,green_sets[i%3],2)
 # Fine twig tips break up the clipped hedge outline without adding another tree.
 for i in range(43):
  t=i*2.4;d=u(.41,1.08);x=d*cos(t);y=d*sin(t);z=.98-.29*d+u(-.07,.24)
  dx=.18*cos(t);dy=.18*sin(t)
  face([(x-dx,y-dy,z-.13),(x-dy*.35,y+dx*.35,z+.02),(x+dx,y+dy,z+.15),(x+dy*.35,y-dx*.35,z-.05)],choose(green_sets[0][2:]))
 # Narrow tapering blades curve outwards. Seed heads sit on their own stems.
 fresh('sedge')
 for i in range(42):
  t=i*2.399;cs=cos(t);sn=sin(t);h=u(.36,.76)
  d=h*u(.23,.94);x=cs*u(.015,.193);y=sn*u(.015,.193)
  w=u(.007,.018);bend=u(.38,.82)*d;c=choose(choose(green_sets)[1:])
  def blade(f,k):
   r=f*(.18+.82*f)*d;thick=w*(1-f*f)*k
   return (x+cs*r-sn*thick,y+sn*r+cs*thick,-.02+h*f*(1.62-.62*f)-bend*f*f)
  for j in range(2):
   l=j*.36;r=l+.36
   face([blade(l,-1),blade(l,1),blade(r,1),blade(r,-1)],c)
  face([blade(.72,-1),blade(.72,1),blade(1,0)],c)
  if i%8==0:
   tip=(x+cs*d*.47,y+sn*d*.47,h*1.2)
   beam((x,y,0),tip,.003,c,3)
   e=(tip[0]+cs*.066,tip[1]+sn*.066,tip[2]+.106)
   for v in ((.012,0),(0,.012)):
    f=seg(tip,e,.52);face([tip,(f[0]+v[0],f[1]+v[1],f[2]),e,(f[0]-v[0],f[1]-v[1],f[2])],mat('c6b583'))
 # Small curved petals around a raised pollen disk, and two-sided ridged leaf blades.
 petals=[palette('a1264d ca4065 e56b7c eb9294',0),palette('b74c26 d56d34 ed913d f6bc5e',0),
         palette('ad4962 d17a90 efafab f1d6c2',0)]
 pollen=mat('efb743');soil=mat('645237')
 for j,n in enumerate(('petals','begonia','marigold')):
  fresh(n)
  for i in range(56):
   x=(i%8-3.5)*.184+u(-.071,.071);y=(i//8-3)*.173+u(-.06,.06)
   h=u(.215,.382)+.053*cos(5*x+3*y)
   a=u(0,tau);dx=cos(a)*.045;dy=sin(a)*.045
   beam((x-dx,y-dy,-.024),(x,y,h),.003,green_sets[0][2],3)
   for k in range(6):
    t=a+k*2.42;r=u(.091,.162)*(1-.05*k);X=cos(t)*r;Y=sin(t)*r;f=.071+k*.137
    l=x-dx*(1-f);m=y-dy*(1-f);z=h*f;lift=u(.019,.068)
    center=(l,m,z);apex=(l+X,m+Y,z+lift)
    vein=(l+X*.52,m+Y*.52,z+.67*lift+.011)
    colors=green_sets[(i+j)%3];c=choose(colors[1+(k>2):4+(k>3)])
    for sign in (-1,1):
     mid=(l+.5*X+sign*.245*Y,m+.5*Y-sign*.245*X,z+.61*lift+.022)
     face([center,mid,vein],c);face([vein,mid,apex],c)
   if i%6==0:continue
   r=u(.036,.061);c=choose(petals[j]);tilt=u(-.50,.50)
   for k in range(5):
    t=a+tau*k/5;X=cos(t)*r;Y=sin(t)*r;lift=u(.006,.018)
    def floret(f,w,b):
     return (x+X*f-Y*w,y+Y*f+X*w,h+lift*b+tilt*(X*f-Y*w))
    face([(x,y,h),floret(.57,-.44,1.13),floret(.94,-.32,1.35),floret(1.05,.03,1.42),floret(.89,.35,1.23),floret(.55,.41,1.02)],c)
   for k in range(5):
    def disk(i):
     X=.23*r*cos(tau*i/5);return x+X,y+.23*r*sin(tau*i/5),h+.009+tilt*X
    face([disk(k),disk(k+1),(x,y,h+.014)],pollen)
 # Settle the flowerbeds and curb onto the pavement; keep the boulevard clear.
 part('05 公园/中轴花池 · 收边与落叶')
 dried=palette('936640 b99754 c88748 7f7138 9e8253',0)
 for s in [-1,1]:
  for i in range(22):
   x=-88+s*30.3;y=750+12*i
   box(x,y,1.65,10.67,1.039,1.055,soil)
   for k in (-1,1):box(x+.83*k,y,.122,10.82,1.04,1.096,stone)
   for k in (-1,1):box(x,y+5.365*k,1.65,.108,1.04,1.096,stone)
   for k in range(18):
    X=x+s*u(1.01,3.5);Y=y+u(-5,5);a=u(0,tau);r=u(.034,.11)
    d=r*cos(a);f=r*sin(a);z=.411
    face([(X-d,Y-f,z),(X-f*.42,Y+d*.42,z+.006),(X+d,Y+f,z+.01),(X+f*.37,Y-d*.37,z+.005)],choose(dried))
  for j in range(27):
   y=702+15*j
   for b in (-5.4,-2.7,2.7,5.4):
    put('mound',-88+s*(35.85+u(0,1.28)),y+b,.66,u(.44,.86))
    put('sedge',-88+s*u(34.41,34.79),y+b+u(-.4,.4),.67,u(.55,.9))
 # Remove stray greenery on water, bridge deck, fountain, center paving and boardwalk.
 def inside(x,y,p):
  return sum((v>y)!=(b>y) and x<(a-u)*(y-v)/(b-v)+u for (u,v),(a,b) in loop(p))%2==1
 old=list(instances);instances.clear()
 parkisle=way(29167398);westisle=way(29327738)
 far=('grove','grove2','compact')
 crowns=far+('broad','broad2','kapok','flower')
 for kind,x,y,z,k,a in old:
  if kind=='petals':
   segid=round((y-750)/12)
   kind=('petals','petals','begonia','marigold','begonia')[segid%5]
   if variation.random()<.18:kind=variation.choice(('petals','begonia','marigold'))
   a+=variation.uniform(-.065,.065)
   x+=u(-.018,.018);y+=u(-.044,.044);k=u(.93,1.0);z=1.056
  if kind=='shrub':k*=variation.uniform(.78,1.11)
  if kind in crowns:
   if -1810<x<-540 and 212<y<499 and not inside(x,y,westisle):continue
   if 90<x<485 and 374<y<508 and not inside(x,y,parkisle):continue
   if -245<x<60 and 1170<y<2110:
    if inside(x,y,lake):
     if not any(((x-(-89+17*cos(i*3)))/13)**2+((y-(1701+i*64))/17)**2<1 for i in range(3)):continue
     z=.82
    if 1631<y<1907 and abs(x-(-94+18*sin((y-1634)/36)))<4.7:continue
    if 1155<y<1634 and abs(x+84)<12:continue
   if -112<x<-64 and 725<y<1118:continue
   if abs(x+86)<34 and 1118<y<1165:continue
   if (-154<x<-20 and 703<y<1110 and z<.4):
    if abs(x+88)<34: continue
    z=.665
   if kind in far and z<.3:
    z=.095 if 300<y<555 and -470<x<480 else .07
   k*=u(.91,1.07)
  instances.append((kind,x,y,z,k,a))
 # Use an OSM building/road mask to insert grouped street trees and groundcover.
 zone=Image.new('L',(4000,3920),0);brush=ImageDraw.Draw(zone)
 def pix(x,y):return int(x+2000),int(y+1350)
 def path(p):return [pix(x,y)for x,y in p]
 for i,(p,t) in ways.items():
  if len(p)<2 or 'tunnel'in t or t.get('location')=='underground':continue
  if ('building'in t or 'building:part'in t) and p[0]==p[-1]:
   brush.polygon(path(p),fill=255);brush.line(path(p),fill=255,width=7)
  elif 'highway'in t:
   width=7 if t['highway'] in ('steps','pedestrian','footway','cycleway','path') else max(12,int(num(t.get('lanes'))*3.5+5))
   brush.line(path(p),fill=255,width=width)
 def block(x,y,r):
  x,y=pix(x,y);brush.ellipse((x-r,y-r,x+r,y+r),fill=255)
 def allowed(x,y):
  a,b=pix(x,y)
  return 1<a<3999 and 1<b<3919 and zone.getpixel((a,b))==0
 for kind,x,y,*_ in instances:
  if kind=='shrub':k*=variation.uniform(.78,1.11)
  if kind in crowns:block(x,y,4)
 for p in (north,south,westisle,parkisle):
  brush.line(path(p),fill=255,width=13)
 for x,y,w,d in [(-88,888,125,583),(-87,-109,212,159),(-311,861,220,150),(-86,1142,70,54),(-77,447,468,140)]:
  brush.polygon(path(rect(x,y,w,d)),fill=255)
 # Riverside parks, the quieter eastern half of Haixinsha, and museum garden.
 for key,attempts in [(532955178,325),(532955180,300),(938048552,318),(537169643,80),(299687655,112),(299687658,69),(29167398,1320),(1384164873,154),(347808398,51)]:
  p=way(key);a,b,c,d=bbox(p)
  for j in range(attempts):
   x=u(a,b);y=u(c,d)
   if not allowed(x,y) or not inside(x,y,p):continue
   if key==29167398 and (-372<x<158 or x<-389 and y>403):continue
   if -147<x<-31 and 620<y<1210:continue
   if key==1384164873 and y<-38:continue
   if x>75 and x<216 and 734<y<885:continue
   if (x+87)**2/106**2+(y+107)**2/88**2<1:continue
   z=.102 if key==29167398 else .132
   if rnd()<.74:
    put(choose(far),x,y,z,u(.72,1.39));block(x,y,5)
   else:
    put('mound',x,y,z,u(.92,1.91));block(x,y,2)
 # Plant reed clusters around the floating islands. Keep reeds out of the water and off the path.
 for j in range(215):
  a=u(0,tau);r=u(1.005,1.072)
  x=-84+r*46*cos(a)*(1+.19*sin(3*a));y=1770+r*121*sin(a)
  if abs(x+94-18*sin((y-1634)/36))<4.9:continue
  if allowed(x,y):put('sedge',x,y,.26,u(.8,1.61))
 # Eastern fan of the island, two-tone beds flanking the main stage.
 for s in (-1,1):
  for i in range(48):
   t=.55+i*.008
   x,y=leafplan(t,s*u(.926,.979))
   put('mound',x,y,.565,u(.38,.79))
 # Thicken the frame around the walk without touching high-traffic paths.
 for j in range(1040):
  x=u(-203,38);y=u(1184,2101)
  if not allowed(x,y) or not inside(x,y,way(243319596)):continue
  if abs(x+82)<19 or 1630<y<1900 and abs(x+84)<55:continue
  if min(abs(x-(-85+s*w))for s in[-1,1] for w in [34,48,57])<5:continue
  put('mound' if rnd()<.64 else choose(far),x,y,.24,u(.74,1.39));block(x,y,4)
 # Planted lawns between the quayside promenade and arterial road.
 part('05 公园/珠江岸线 · 疏林与草地')
 lawns=[mat(c,10) for c in ('50773d','708b4f','618451')]
 for shore,direction in [(north,1),(south,-1)]:
  for a,b,dx,dy in along(shore,8.7):
   if not 220<a<1590 or dx<.23:continue
   if direction==1 and a<520:continue
   for depth in (19,28,38,51,65,86):
    if rnd()<.24:continue
    x=a-dy*depth*direction+u(-2,2);y=b+dx*depth*direction+u(-2,2)
    if abs(x+.0336*y-881)<25 or not allowed(x,y):continue
    radius=u(4.3,8.9)
    if all(allowed(ax,ay)for ax,ay in el(x,y,radius,radius*.84,6)):
     cap(el(x,y,radius,radius*.84,12),u(.081,.118),choose(lawns))
    put(choose(far),x,y,.147,u(.71,1.41));block(x,y,4)
    if rnd()<.69:put('mound',x+1.75,y-1.53,.12,u(1.,2.1))
 print('gardens' ,len(instances),'far tris',[len(out['@/'+t][1])for t in far],len(mats),'materials')
city_gardens()
