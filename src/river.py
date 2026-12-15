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

