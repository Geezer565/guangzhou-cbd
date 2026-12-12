def planting_finishes():
 rng=random.Random(647);u=rng.uniform;ch=rng.choice
 def trim(k,x,y,z,scale,angle):
  if k not in ('grove','compact','grove2','car','car2','car3'):return False
  if (abs(x+87)<19 and 525<y<675)or(abs(x-152)<12 and 509<y<668):return True
  if -506<x<-344 and 524<y<660 and abs(x-(-451+.45*(y-540)))<11:return True
  if -286<x<206 and 538<y<632 and y<612-.065*x and y>561:return True
  return False
 instances[:]=[i for i in instances if not trim(*i)]
 # Layered low canopy, thin out stems at the ends of the deck.
 part('@/liriope')
 leafs=[mat(i,10)for i in ['28522b','436826','456339','47612c','567241','617433','667747']]
 for j in range(66):
  a=u(0,tau);w=u(.011,.023);s=u(.116,.361);x=u(-.208,.208);y=u(-.195,.195);h=u(.088,.257)
  dx=s*cos(a);dy=s*sin(a);nx=-sin(a)*w;ny=cos(a)*w
  tip=u(.31,1.16);c=ch(leafs)
  def vertex(t,b):
   return x+dx*t*t+b*nx*(1.-t*t),y+dy*t*t+b*ny*(1.-t*t),h*(sin(t*pi*.95)*.69+tip*t)
  for k in range(3):
   t=k/3;v=(k+1)/3
   face([vertex(t,-1),vertex(t,1),vertex(v,1),vertex(v,-1)],c)
 for i in range(370):
  x=u(-53.66,-51.48);y=u(803.,850.)
  if abs((y-702)%15-4.5)<.42:continue
  instances.append(('liriope',x,y,.667,u(.73,1.27),u(0,tau)))
 part('05 公园/水岸与剧院前庭')
 for side in (-1,1):
  for i in range(44):
   y=752+i*5.54;x=-88+side*51.25
   if abs((y-702)%15-4.5)<.9:continue
   instances.append(('sedge',x,y,.661,u(.61,1.),u(0,tau)))
 # theatre plaza granite, pool to the south and rows of trees
 p=[(-397,777),(-220,779),(-168,789),(-169,889),(-201,940),(-398,946)]
 cap(p,.18,mat('b5aea7',9))
 pond=[(-395,788),(-346,790),(-319,784),(-253,792),(-238,809),(-302,816),(-374,830),(-392,818)]
 prism(pond,.21,.345,steel,mat('427982',11))
 ring(pond,.397,.13,stone)
 for x,y,u1,v in along([(-389,778),(-234,782),(-166,796),(-170,928)],13):
  instances.append((ch(['broad','broad2','compact']),x,y,.175,u(.66,1.08),u(0,tau)))
 for x,y,u1,v in along([(-388,784),(-225,789),(-177,802),(-178,916)],17):lampstand(x,y,.19,4.3)
 for x,y,u1,v in along([(-388,930),(-304,936),(-180,926)],12):
  instances.append(('broad2',x,y,.18,u(.61,.98),u(0,tau)))
 for j in range(13):
  box(-233+j*4.13,777,.74,11,.21,.258,walk)
 for i in range(450):
  x=u(-2580,-1340);y=u(162,469)
  instances.append((ch(['grove','compact','grove2']),x,y,.06,u(.71,1.58),u(0,tau)))
 # low darkening at risers and reveal base under bridge ramps
 for a,b,w,z in [((-85,540),(-90,647),32,5),((153,525),(150,663),15,5)]:
  for x,y in (a,b):
   direction=1 if y>600 else -1
   for j in range(23):
    h=5.-j*.203
    box(x,y+direction*(.75*j),w,.82,0,h,tile)
 for i in range(17):
  box(-95+1.31*i,607,.42,4.66,5.01,5.05,white)
 for x in (-99,-76):
  for y in range(547,647,16):lampstand(x,y,5.,4.7)
planting_finishes()

