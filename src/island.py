def island_detail():
 rng=random.Random(4217);rand=rng.uniform
 part('05 公园/海心沙 · 四桅八帆与拉索')
 for j in range(4):
  x=-152-9*sin(j*pi/3);y=384+j*42
  disc(x,y,4,4,.5,2.13,steel,24)
  for s in [-1,1]:
   def mast(t,k=0):return x+2.7*t*t+k,y+s*(16.4-5.1*t),1+t*85
   for a in range(20):
    beam(mast(a/20),mast((a+1)/20),.42-.13*a/20,white,8)
    beam(mast(a/20,1.4),mast((a+1)/20,1.4),.213,steel,7)
    beam(mast(a/20),mast((a+1)/20,1.4),.132,metal)
   for t in (.43,.79,.992):
    beam(mast(t),(x+33,y+s*18,.59),.078,metal)
    beam(mast(t),(x-29,y+s*18,.59),.073,metal)
   disc(*mast(1)[:2],.37,.37,86,86.46,pink,9)
  for k in (0,1):
   bottom=12+34*k;h=26-2*k;width=28-3*k
   def point(t,v):
    return x-4.21*sin(t*pi)*(1-v*v)+2.3*k,y+width*.5*v*(1-.082*t),bottom+h*t+1.38*v*v+.77*v
   for i in range(14):
    a=i/14;b=(i+1)/14
    for n in range(-7,7):
     l=n/7;r=l+1/7
     face([point(a,l),point(a,r),point(b,r),point(b,l)],mat('a6c6cf',14))
     if i in (0,13):beam(point(int(i>0),l),point(int(i>0),r),.192,white)
    for s in (-1,1):
     beam(point(a,s),point(b,s),.16,white)
     beam(point(a,s),mast((point(a,s)[2]-1)/85),.063,steel)
     if i==13:beam(point(1,s),mast(1),.083,sil)
    rail([point(a,n/7) for n in range(-7,8)],.039,metal)
  for t in (.078,.485,.884,.979):beam(mast(t),(mast(t)[0],2*y-mast(t)[1],mast(t)[2]),.285,white,8)
 part('05 公园/海心沙 · 水景、花带和看台桁架')
 for i in range(22):
  a=-.83+i*1.66/22;b=a+1.66/22
  p=seat(a,112,28.5);q=seat(b,112,28.5)
  beam(p,seat(b,105,1),.29,white);beam(q,seat(a,105,1),.29,white)
  beam(p,q,.48,white)
  beam(seat(a,87,16),seat(a,50,37),.248,metal)
 for s in [-1,1]:
  for j in range(64):
   t=.22+.65*j/64
   a,b=leafplan(t,.88*s);c,d=leafplan(t+.01,.88*s)
   for k in range(4):
    xx,yy=seg((a,b),(c,d),k/4)
    plant(['petals','marigold','begonia'][j//9%3],xx,yy,.68,1.52,0)
   if j%5==0:plant('compact',a,b+4*s,.64,.72,0)
   if j%4==1:
    x,y=leafplan(t,.73*s);promenade.append((x,y,.61,rng.random()*tau))
 for j in range(4):
  x=-80+j*42
  disc(x,449,17,5,.56,.73,mat('5394a0',11),36)
  for n in range(-7,8):
   rail([(x+2*n,445+v*8,.72+(.9+2*cos(n*.25))*4*v*(1-v)) for v in np.arange(0,1.01,.1)],.047,white)
 part('05 公园/海心沙 · 英迪格酒店庭院')
 terra=mat('a5624a');cream=mat('e1c9aa');darkglass=mat('2c4855',8)
 for wayid in sorted(special):
  if not (511475343<=wayid<=511475352 or wayid==544131099):continue
  p=ccw(way(wayid));x,y=center(p)
  floors=4 if x>300 else 3;h=floors*3.76+.49
  prism(p,.23,h,terra,roof);ring(p,h+.18,.21,cream)
  for j in range(floors):
   z=.49+j*3.76
   ring(p,z+.06,.184,cream)
   for a,b in loop(p):
    d=dist(a,b);ang=atan2(b[1]-a[1],b[0]-a[0])
    if d<3:continue
    bays=int(d/3.22) or 1
    for k in range(bays):
     u,v=seg(a,b,(k+.5)/bays)
     box(u,v,d/bays*.77,.26,z+.4,z+3.32,darkglass,ang)
     box(u,v,.112,.31,z+.4,z+3.32,cream,ang)
     box(u,v,d/bays*.84,.42,z+.34,z+.46,cream,ang)
     if d>22:
      box(u+.55*sin(ang),v-.55*cos(ang),d/bays,1.24,z,z+.14,sil,ang)
      box(u+1.11*sin(ang),v-1.11*cos(ang),d/bays,.081,z+.93,z+1,steel,ang)
  if wayid==511475346:
   text3('INDIGO',385,410.59,h-3.55,2.7,milk)
   box(385,432,31,12,.44,.69,wood,0,mat('57a6b4',11))
 strip([(151,452),(224,452),(259,439),(293,436),(351,437),(354,467),(432,469)],5.6,.47,tile)
 for a,b in [(159,410),(205,404),(235,472),(301,412),(347,461),(426,421),(428,451),(295,501),(211,473),(165,491)]:
  for j in range(10):
   x=a+rng.uniform(-10,10);y=b+rng.uniform(-9,9)
   plant(rng.choice(['broad','broad2','kapok','compact']),x,y,.31,rng.uniform(.65,1.19),rand(0,tau))
 for i in range(12):
  x=172+22*i;y=380+.115*(x-172)
  bench(x,y,.44,.11);lampstand(x+2.4,y,.45,4)
island_detail()