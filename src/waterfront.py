"""Riverside railings, twin carriageways, and access to the islands."""
def embankment():
 rng=random.Random(1863); rand=rng.random
 ash=mat('888987');bone=mat('d2cbb9');concrete=mat('a29e96')
 roadskin=mat('424b50',13);rust=mat('a44f37');ecru=mat('ecddc2')
 part('06 桥梁/广州大桥 · 新旧桥面与连续箱梁')
 for ix,keys in enumerate([(233932478,448282335,449547602),(233932483,449548999,448280093)]):
  p=[]
  for k in keys:
   a=way(k);p.extend(a if not p else a[1:])
  if not ix:p=p[::-1]
  ls=np.cumsum([0]+[dist(a,b) for a,b in zip(p,p[1:])])
  def pt(t,x,h=0):
   k=min(len(p)-2,max(0,int(np.searchsorted(ls,t))-1))
   a,b=p[k:k+2];dx,dy=b[0]-a[0],b[1]-a[1]
   L=hypot(dx,dy);u,v=seg(a,b,(t-ls[k])/L)
   return u+x*dy/L,v-x*dx/L,13.8+1.18*sin(t*pi/ls[-1])+h
  # slight cantilever and deeper girder at each pier
  spans=14
  for j in range(spans):
   step=ls[-1]/spans
   for m in range(16):
    a=step*(j+m/16);b=a+step/16
    def piece(xa,xb,z0,z1,c):
     face([pt(a,xa,z0),pt(b,xa,z0),pt(b,xb,z1),pt(a,xb,z1)],c)
    piece(-10.04,10.04,0,0,roadskin)
    for s in (-1,1):
     piece(s*6.2,s*10.04,.165,.165,walk)
     piece(s*10.04,s*10.04,.165,-.74,bone)
     piece(s*10.04,s*5.94,-.74,-1.26,concrete)
     ha=-2.72-2.22*abs(2*m/16-1)**2;hb=-2.72-2.22*abs(2*(m+1)/16-1)**2
     face([pt(a,s*5.94,-1.26),pt(b,s*5.94,-1.26),pt(b,s*5.94,hb),pt(a,s*5.94,ha)],ash)
     for z,r,c in [(1.36,.097,steel),(.76,.069,metal),(.25,.118,sil),(-.5,.049,milk)]:
      beam(pt(a,s*10,z),pt(b,s*10,z),r,c)
     for t in (a,(a+b)/2):beam(pt(t,s*10,.2),pt(t,s*10,1.36),.056,metal)
     beam(pt(a,s*6.18,.42),pt(b,s*6.18,.42),.27,stone)
     if not m%3:piece(s*1.89,s*2.03,.04,.04,ecru)
    face([pt(a,-5.94,ha),pt(b,-5.94,hb),pt(b,5.94,hb),pt(a,5.94,ha)],ash)
   a=j*step;z=pt(a,0)[2];ang=atan2(pt(a,1)[1]-pt(a,0)[1],pt(a,1)[0]-pt(a,0)[0])
   box(*pt(a,0)[:2],15.26,6.62,-5,-1.6,stone,ang)
   box(*pt(a,0)[:2],13.35,5.61,-1.8,-.82,rust,ang)
   for s in (-1,1):
    box(*pt(a,s*3.8)[:2],3.7,4.38,-1.24,z-5,stone,ang)
    beam(pt(a,s*3.8,-8.5),pt(a,s*5.73,-4.96),.969,concrete,8)
   box(*pt(a,0)[:2],13.32,4.76,z-5.86,z-4.8,concrete,ang)
   for t in (a,a+step/2):
    s=1 if ix else -1
    rail([pt(t,s*6.5,.1),pt(t,s*6.5,8.1),pt(t,6*s,8.81),pt(t,s*3.3,9.09)],.102,metal,6)
    beam(pt(t,4*s,9.05),pt(t,s*2.7,9.12),.135,milk,6)
   for k in range(5):
    t=a+(k+.28+rand()*.42)*step/5
    if rand()<.21:continue
    q=pt(t,rng.choice([-3.87,0,3.87]),.037)
    plant(rng.choice(['car','car2','car3']),*q,1,pi*.5+ang+(0 if ix else pi))
 # Revetments sit just above the water surface and meet the original terrain cap.
 part('04 珠江/驳岸石阶、系船点与滨水栏杆')
 for idx,p in enumerate((way(29167398),way(29327738),south,north)):
  for a,b in zip(p,p[1:]):
   if min(a[0],b[0])>1420 or max(a[0],b[0])< -1310 or dist(a,b)<.21:continue
   for z,r,c in [(-3.37,.26,mat('47544e')),(-1.18,.16,ash),(-.33,.29,concrete)]:
    beam((*a,z),(*b,z),r,c,5)
   if idx==2 and -460<a[0]<260:continue
   if idx in [0,1,2,3]:
    for z,r,c in [(.67,.032,steel),(1.03,.029,steel),(1.44,.066,wood)]:
     beam((*a,z),(*b,z),r,c,5)
    for x,y,u,v in along([a,b],3.8):
     if abs(x)<1450:beam((x,y,.23),(x,y,1.44),.051,metal)
  for x,y,u,v in along(p,18):
   if abs(x)>1320:continue
   box(x,y,.47,.44,-3.42,.03,titan,atan2(v,u))
   box(x,y,.54,.48,-1.64,-1.33,bone,atan2(v,u))
 # Floating passenger landing with gangways adjoining the existing pontoons
 part('04 珠江/海心沙东岸 · 候船廊与栈桥')
 for j in range(6):
  x=162+j*47;y=345+j*6.75;a=.143
  for k in range(-9,10):
   u=x+2.3*k*cos(a);v=y+2.3*k*sin(a)
   box(u,v,.052,4,-2.35,-2.28,metal,a)
   if k%3==0:beam((u,v-1.94,-2.34),(u,v-1.94,-1.18),.069,steel)
  beam((x-21.4,y-5,-1.18),(x+21.4,y+1.14,-1.18),.061,metal)
  if j%2==0:
   for dx in [-12,-6,0,6,12]:
    for side in (-1,1):
     bx=x+dx*cos(a);by=y+dx*sin(a)+side*1.61
     beam((bx,by,-2.36),(bx,by,.78),.09,steel,6)
   box(x,y,27,4.57,.75,1.02,white,a)
   for s in [-1,1]:beam((x-13.5,y-1.92+s*2.22,.76),(x+13.5,y+1.92+s*2.22,.76),.046,milk,6)
  xb=x+17;yb=y+4.22
  height=next((b[1]+(xb-b[0])*(a[1]-b[1])/(a[0]-b[0]) for a,b in zip(way(29167398),way(29167398)[1:]) if min(a[0],b[0])<=xb<max(a[0],b[0]) and max(a[1],b[1])<415),yb+18)
  for k in [-1,1]:
   p,q=(xb+1.56*k,yb,-2.31),(xb+1.56*k,height+1,.35)
   beam(p,q,.14,metal);beam((*p[:2],-1.12),(*q[:2],1.54),.069,steel)
   for n in range(9):
    a=seg(p,q,n/8);beam(a,(*a[:2],a[2]+1.19),.043,metal)
  face([(xb-1.58,yb,-2.31),(xb+1.58,yb,-2.31),(xb+1.58,height+1,.35),(xb-1.58,height+1,.35)],wood)
embankment()