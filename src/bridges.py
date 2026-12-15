"""Z north-channel crossings. Model coordinates in metres, z=0 quay top."""
promenade=[]
def liede():
 pearl=mat('ece9e0');ivory=mat('dadcd7');reveal=mat('7c8587');cable=mat('c2c6c2',8)
 ang=atan(.0336)
 def at(x,y,z):return (881-.0336*y+x,y+x*.0336,z)
 def slab(x,y,w,d,z,h,c,top=None):
  a,b,_=at(x,y,0);box(a,b,w,d,z,h,c,ang,top)
 part('06 桥梁/猎德大桥 · 六车道与钢箱梁')
 for x,w,z,h,c in [(0,27,12.62,15.83,zinc),(0,36.1,15.62,16,mat('424b52',13)),(0,.9,16,16.82,sil)]:
  slab(x,210,w,1220,z,h,c)
 for s in (-1,1):
  for y in [-400,-35,100,322,490,820]:
   if y==820:continue
   end={-400:-35,-35:100,100:322,322:490,490:820}[y]
   face([at(s*x,v,z) for x,v,z in [(13.4,y,12.62),(18,y,15.62),(18,end,15.62),(13.4,end,12.62)]],stone)
  for x,w,z,h,c in [(14.86,4.7,16,16.22,walk),(12.19,.52,16,16.92,sil),(17.64,.52,15.3,16.46,ivory),(.81,.14,16,16.042,white),(11.66,.14,16,16.042,white)]:
   slab(x*s,210,w,1220,z,h,c)
  for z,r,c in [(15.29,.084,milk),(16.76,.04,metal),(17.04,.04,metal),(17.38,.086,steel)]:
   beam(at(s*17.74,-400,z),at(s*17.74,820,z),r,c,6)
  for y in range(-400,820,3):beam(at(17.74*s,y,16.39),at(17.74*s,y,17.4),.063,metal)
  for y in range(-400,820,12):
   for x in [4.36,8.01]:slab(x*s,y,.16,5,16,16.04,white)
  for y in range(-394,820,28):
   x=s*12.75
   rail([at(x,y,16),at(x,y,24),at(x-.32*s,y,24.66),at(x-1.14*s,y,24.92),at(x-2.5*s,y,25)],.105,steel,7)
   slab(x-2.7*s,y,1.41,.39,24.89,25.08,milk)
 # Keep adjacent street randomisation unchanged.
 for y in range(-298,720,18):
  for s in [-1,1]:
   if R.random()<.69:plant(pick(['car','car2','car3']),*at(s*pick([9.84,6.2,2.57]),y+U(-5,5),16.045),1,s*pi/2+ang)
 part('06 桥梁/猎德大桥 · 承台与锚固跨')
 cy=322
 for y in [-372,-294,-213,-136,-53,22,56,103,489,536,615,697,776]:
  for s in (-1,1):
   slab(8.8*s,y,6.8,6,-5,12.7,stone)
   slab(8.8*s,y,9.4,6.3,10.7,12.62,ivory)
   slab(8.8*s,y,10,8.6,-5,-1.7,zinc)
  slab(0,y,26,6,9,11,stone)
 for s in (-1,1):
  x,y,_=at(20*s,cy,0)
  for u,v,z,h,c in [(11.6,15.1,-6,-2.65,stone),(11.7,15.2,-2.65,-1.91,mat('a84b31')),(9.3,11.6,-1.9,.2,stone),(7.9,9.6,.2,1.2,sil)]:
   disc(x,y,u,v,z,h,c,40)
  for i in range(18):
   a=i*tau/18;disc(x+10.1*cos(a),y+13.6*sin(a),.44,.44,-2,0,titan,8)
 slab(0,cy,44,8.45,8.8,12.53,ivory)
 # A lenticular beam joins two fluted shells. Separate outer and inner curves form the eye.
 part('06 桥梁/猎德大桥 · 贝壳索塔与珠孔')
 levels=[(0,14.6,23.3,4.58),(11,16.7,25.1,4.5),(25,18.8,26.9,4.22),(44,20.05,28,3.96),(60,19.1,27.6,3.95),(75,16.6,26.1,4.06),(88,13.2,23.6,4.36),(98,9.6,20.9,4.57),(104,8.9,19.2,4.48),(110,9.15,17.2,4.17),(116,7.5,14.7,3.68),(120,4.1,12.28,3.31),(121.4,0,11.17,3.07),(124,0,8.9,2.69),(127,0,5.37,1.75),(128,0,.14,.17)]
 def section(z):
  k=min(len(levels)-2,max(0,np.searchsorted([l[0] for l in levels],z)-1))
  q,p=levels[k:k+2];a=levels[max(0,k-1)];b=levels[min(k+2,len(levels)-1)]
  f=(z-q[0])/(p[0]-q[0])
  def curve(i):
   m=(p[i]-a[i])/(p[0]-a[0]);n=(b[i]-q[i])/(b[0]-q[0])
   return q[i]+(p[i]-q[i])*f*f*(3-2*f)+(p[0]-q[0])*f*(1-f)*((1-f)*m-f*n)
  return max(0,curve(1)),curve(2),curve(3)
 for s in (-1,1):
  for t in (-1,1):
   def shell(z,u):
    a,b,r=section(z)
    return at(s*((a if z<121 else -.08)+(b-a)*u),cy+t*r*(.26+.74*max(0,sin(pi*u))**.58),z+.24)
   for j in range(128):
    for k in range(14):
     u=k/14;v=(k+1)/14
     face([shell(j,u),shell(j,v),shell(j+1,v),shell(j+1,u)],ivory if k in (1,12) else pearl)
    for u in (.12,.86):beam(shell(j,u),shell(j+1,u),.064,milk)
   for u in (0,1):
    if t<0:continue
    for z in range(128):
     a=shell(z,u);b=shell(z+1,u)
     def flip(p):return (p[0],2*(cy+(p[0]-881+cy*.0336)*.0336)-p[1],p[2])
     face([a,flip(a),flip(b),b],reveal if u else ivory)
     if u:beam(seg(a,flip(a),.5),seg(b,flip(b),.5),.18,gold)
 def cross(t):
  x=t*17;return [at(x,cy+4.14*cos(a),98.25+(5.18-2.7*t*t)*sin(a)) for a in np.arange(0,tau,.19635)]
 for i in range(-20,20):wall(cross(i/20),cross((i+1)/20),pearl)
 for s in (-1,1):
  if s==1:
   for t in (-1,1):text3('猎德大桥',*at(0,cy+4.24*t,96.98),2.44,mat('943728'),ang+(pi if t>0 else 0))
  slab(s*13.3,cy,4.6,10,99.8,103.7,metal)
  slab(s*13.3,cy,4.5,9.8,103.7,104.1,ivory)
 part('06 桥梁/猎德大桥 · 双主缆与二十八对吊索')
 for s in (-1,1):
  for side,L,n in [(-1,219,16),(1,167,12)]:
   def line(t):
    return at(s*(13.3+3.64*t+1.84*4*t*(1-t)),cy+side*L*t,103.8-86.9*t-4*L/12.5*t*(1-t))
   rail([line(i/96) for i in range(97)],.355,cable,10)
   for j in range(1,n+1):
    t=j*12/L;pt=line(t)
    beam(line(t-.35/L),line(t+.35/L),.512,steel,8)
    for off in (-.21,.21):
     a=line(t+off/L);b=at(17.4*s,cy+side*(12*j+off),15.74)
     beam(a,b,.087,cable,6);beam(b,seg(b,a,.027),.185,metal,8)
   slab(16.87*s,cy+side*L,2.14,6,15.99,17.5,stone)
liede()