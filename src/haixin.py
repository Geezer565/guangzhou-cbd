def haixin():
 rng=random.Random(832)
 snow=mat('efede5');oak=mat('a37956',12);alum=mat('9baeb4',8)
 part('06 桥梁/海心桥 · 双层步道与花舟')
 def smooth(p):
  for _ in range(3):p=[p[0]]+[seg(a,b,t) for a,b in zip(p,p[1:]) for t in (.25,.75)]+[p[-1]]
  return p
 def deck(path,main=False):
  p=smooth(path)
  L=np.cumsum([0]+[dist(a,b) for a,b in zip(p,p[1:])])
  def loc(i,u,h=0):
   a,b=p[max(0,i-1)],p[min(len(p)-1,i+1)]
   dx,dy=b[0]-a[0],b[1]-a[1];w=hypot(dx,dy)
   x,y=p[i];f=L[i]/L[-1]
   if main:
    z=.45+13.4*sin(pi*f)**1.35
    width=4.1+3.4*min(1.,min(f,1-f)*4.4)
    z+=1.03*sin(pi*f)**2*min(1,max(0,(.16-u)*3.2))
   else:z=.43+(start-.43)*(1-f);width=3.09
   return x+u*width*dy/w,y-u*width*dx/w,z+h
  for i in range(len(p)-1):
   def panel(a,b,h,k,c):face([loc(i,a,h),loc(i,b,k),loc(i+1,b,k),loc(i+1,a,h)],c)
   panel(-1,1,-1.51,-1.51,metal)
   for a,b,c in [(-1,-.14,oak),(-.14,.16,tile),(.16,1,oak)] if main else [(-1,1,tile)]:panel(a,b,0,0,c)
   for s in [-1,1]:
    panel(s,s*.72,-.24,-1.59,snow);panel(s,s,.03,-.3,sil)
    for z,r,c in [(-.25,.061,milk),(.04,.081,white),(.34,.02,alum),(.65,.02,alum),(.93,.025,alum),(1.22,.069,wood)]:
     beam(loc(i,s,z),loc(i+1,s,z),r,c)
    if i%2==0:beam(loc(i,s),loc(i,s,1.24),.048,alum)
   if main and .21<L[i]/L[-1]<.76:
    if int(L[i])%27<18:
     for a,b,h,k,c in [(-.13,-.13,0,.44,white),(-.13,.17,.44,1.4,green),(.17,.17,1.4,0,white)]:
      panel(a,b,h,k,c)
     for a,h in [(-.13,.46),(.17,1.42),(.174,.89),(.174,.38)]:beam(loc(i,a,h),loc(i+1,a,h),.078,oak)
     if int(L[i])%27 in (0,17):
      for t in (i,i+1):face([loc(t,-.13),loc(t,-.13,.44),loc(t,.17,1.4),loc(t,.17)],white)
     steps=max(1,round((L[i+1]-L[i])/.75))
     for q in range(steps):
      for r in [-.061,.056]:
       h=.464+(.13+r)*3.16
       xyz=seg(loc(i,r,h),loc(i+1,r,h),(q+.5)/steps)
       plant('bougain'+str(int(L[i]/11)%2),*xyz,.92+.13*sin(i*3),i)
     if i%4==0:plant('sedge',*loc(i,-.09,.64),.84,i)
    else:
     for j in range(6):
      u=-.14+.05*j;v=u+.05
      panel(u,v,0,.16,oak);panel(v,v,0,.16,sil)
   if main and i%2==0:
    for s in (-1,1):
     beam(loc(i,s*.985,.13),loc(i,s*.985,1.15),.028,alum)
     beam(loc(i,s,-.118),loc(i+1,s,-.118),.038,alum)
     if i%6==0:
      disc(*loc(i,s)[:2],.135,.135,loc(i,s)[2],loc(i,s)[2]+.105,alum,8)
   if i%26==0 and i>1 and main:
    for q in (-.63,.57):
     if rng.random()<.8:promenade.append((*loc(i,q),rng.random()*tau))
   if not main and i in (3,len(p)//2):beam(loc(i,0,-1),(*loc(i,0)[:2],-4.7),1.2,white,12)
  return p,loc
 path,edge=deck(way(1024168459),True)
 for n,pts in [(13,way(898186209)[::-1]),(24,way(1024168462))]:
  j=min(range(len(path)),key=lambda k:dist(path[k],pts[0]))
  start=edge(j,1)[2]
  deck([edge(j,1)[:2]]+pts)
 part('06 桥梁/海心桥 · 东倾十度的琴弦拱')
 def arch(t):
  rise=56*(1-(2*t-1)**2)
  return -632+rise*tan(radians(10)),19+198*t,rise-1
 def profile(t):
  x,y,z=arch(t);a=atan2(224*(1-2*t),198)
  return [(x+u,y-v*sin(a),z+v*cos(a)) for u,v in [(-2.06,-.76),(-1.46,-1.66),(1.39,-1.66),(2.06,.04),(1.1,1.63),(-1.45,1.63),(-2.06,.83)]]
 for i in range(132):
  a,b=i/132,(i+1)/132
  A,B=profile(a),profile(b)
  wall(A,B,snow)
  for k in (0,3,5):beam(A[k],B[k],.072,milk,6)
  if i%4==2 and 6<i<126:
   j=min(range(len(path)),key=lambda j:abs(path[j][1]-arch(a)[1]))
   for u,k in [(-1.008,2),(-.996,1)]:
    m=A[k];n=edge(j,u,-.18)
    if k==1:n=seg(n,edge(j+1,u,-.18),.39)
    if n[2]+1<m[2]:
     beam(m,n,.062,steel,7);beam(m,seg(m,n,.05),.147,alum)
     beam(n,seg(n,m,min(.54,.99/dist(m,n))),.159,alum,9)
     beam(n,edge(j,-.89,-.18),.174,steel,7)
 for t in (0,1):
  x,y,z=arch(t)
  disc(x,y,5,6.5,-5,.4,stone,24)
  beam((x,y,-1),arch(.067 if not t else .933),2.45,snow,8)
  j=min(range(len(path)),key=lambda j:abs(path[j][1]-y))
  m=edge(j,0,-1);beam((*m[:2],-4.5),m,1.96,sil,10)
 for i in (55,87,221,267):
  x,y,z=edge(i,0,-1.41)
  if y<15 or y>218:beam((x,y,-4.7),(x,y,z),1.17,white,10)
 # Island links 4 and 5
 part('06 桥梁/海心沙 · 四号、五号引桥')
 for points in [[(-491,361),(-471,374),(-454,393),(-439,425)],[(-455,327),(-430,351),(-411,382),(-404,407)]]:
  p=smooth(points)
  for i,(a,b) in enumerate(zip(p,p[1:])):
   r=atan2(b[1]-a[1],b[0]-a[0]);h=.38+2.6*sin(pi*i/(len(p)-2))**1.54
   box(*seg(a,b,.5),dist(a,b)+.44,13,h-1.2,h,stone,r,tile)
   for s in (-1,1):
    x=a[0]-s*6.38*sin(r);y=a[1]+s*6.38*cos(r)
    beam((x,y,h),(x,y,h+1.11),.073,metal)
    beam((x,y,h+1.11),(x+1.4*(b[0]-a[0]),y+1.4*(b[1]-a[1]),h+1.11),.091,milk)
   if i%9==5:beam((*a,-4.5),(*a,h-.7),1.14,stone,8)
haixin()