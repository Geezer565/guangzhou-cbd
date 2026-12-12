part('04 珠江/北岸亲水平台')
# smooth, continuously curved wooden deck
p=way(1024168459)
part('06 桥梁/海心桥 · 木桥面、护栏与吊索')
for _ in range(3):p=[p[0]]+[seg(a,b,t)for a,b in zip(p,p[1:]) for t in (.25,.75)]+[p[-1]]
def deck(y):return .46+13.02*max(0,sin(pi*(y+11)/278))**1.34
def edge(i,s,h):
 a,b=p[max(0,i-1)],p[min(len(p)-1,i+1)]
 u,v=b[0]-a[0],b[1]-a[1];x,y=p[i];w=hypot(u,v)
 return (x+s*v/w,y-s*u/w,deck(y)+h)
for i in range(len(p)-1):
 for s,t,h,c in [(-6,-4,0,stone),(-4,4,0,wood),(4,6,0,stone),(-6,6,-1.53,white)]:
  face([edge(i,s,h),edge(i,t,h),edge(i+1,t,h),edge(i+1,s,h)],c)
 for s in (-1,1):
  face([edge(i,s*6,0),edge(i+1,s*6,0),edge(i+1,s*5,-1.55),edge(i,s*5,-1.55)],sil)
  for h,r,c in [(0,.18,white),(.34,.028,steel),(.59,.028,steel),(.85,.028,steel),(1.18,.068,wood),(-.33,.093,lamp)]:
   beam(edge(i,s*6,h),edge(i+1,s*6,h),r,c)
  beam(edge(i,s*6,0),edge(i,s*6,1.18),.04,metal)
arch=[]
for i in range(71):
 t=i/70;y=237-235*t;x=-582-65*sin(pi*t)-15*t;z=-2+62*(sin(pi*t)**.83)
 arch.append((x,y,z))
 if i%2==1 and 3<i<67:
  j=min(range(len(p)),key=lambda j:abs(p[j][1]-y)+.35*abs(p[j][0]-x))
  beam((x,y,z),edge(j,5.7,.02),.092,steel,6)
rail(arch,2.17,white,12);rail([(x,y,z+2.14)for x,y,z in arch],.15,milk)
part('04 珠江/广州塔码头 · 亲水步道')
for a,b in zip(south,south[1:]):
 if min(a[0],b[0])>257 or max(a[0],b[0])<-474:continue
 fence([a,b],.45)
for a,b,u,v in along(south,12):
 if -385<a<233:
  bench(a+v*3,b-u*3,.24,atan2(v,u)+pi);lampstand(a+v*2,b-u*2,.24,4.6)
for j in range(6):
 x=162+j*47;y=345+j*6.75
 box(x,y,45,4.1,-4,-2.32,wood,.143)
 for s in (-1,1):disc(x+20*s,y+2.87*s,.29,.29,-4,-1.2,titan,8)
part('04 珠江/珠江夜游 · 游船甲板与船舱')
for x,y,r in [(-253,177,-.04),(261,290,3.2),(506,120,.18),(-824,70,.23),(1124,248,3.1),(-531,593,3.2)]:
 def boat(a,b,z):return (x+a*cos(r)-b*sin(r),y+b*cos(r)+a*sin(r),z)
 for j,w in enumerate([43,34,26]):
  z=-3.96+j*2.89
  p=[boat(a,b,0)[:2]for a,b in [(-w/2,-4),(w*.33,-4),(w/2,-1.1),(w/2,1.1),(w*.33,4),(-w/2,4)]]
  prism(p,z,z+2.86,blue if j else white,wood)
  rib(scale(p,x,y,1.009),z+2.33,.53,white);ring(p,z+2.36,.095,lamp if j!=1 else cyan)
  if j:
   for a,b,u,v in along(p+p[:1],1.45):beam((a,b,z),(a,b,z+2.6),.068,white)
  fence(p+p[:1],z+2.86) if j==2 else None
 for s in (-1,1):
  for j in range(9):
   a,b,c=boat(-10+j*2,s*2,4.7);box(a,b,1.36,.54,c,c+.46,white,r)
  # Broken crests taper and spread astern. Keep their random sequence local.
  foam=random.Random(round(7*x+3*y+s))
  for j in range(3):
   for i in range(24):
    t=(i+foam.random())/24
    if foam.random()<.12+.61*t:continue
    a=-17.-t*(40.+j*5.)
    b=s*(3.87+t*(6.+j*2.)+foam.uniform(-.45,.45))
    w=(.18-.112*t)*foam.uniform(.45,1.12)
    end=a-foam.uniform(.66,2.55)
    face([boat(a,b-w,-3.91),boat(a,b+w,-3.91),boat(end,b+s*.28,-3.91)],mat('b6cecc' if t<.43 else '749ca5'))
 beam(boat(8,0,4),boat(8,0,8),.079,metal)
 ax,ay,az=boat(8,0,8);disc(ax,ay,.38,.38,az,az+.15,pink,12)

