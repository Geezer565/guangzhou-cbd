"""Street furnishings, tied to actual ground-level junctions and lane geometry."""
def city_streets():
 rng=random.Random(873)
 ivory=mat('dbded6'); yellow=mat('e5b958'); line=mat('c8c9c2')
 red=mat('fc513d',3);go=mat('49d49a',3); teal=mat('217a79')
 def mainroad(p,t):
  x,y=center(p)
  return (t.get('highway') in ('primary','secondary','tertiary','trunk') and
          abs(x)<1500 and -1110<y<2250 and not t.get('bridge') and not t.get('tunnel')
          and num(t.get('layer'))==0 and 'indoor' not in t and t.get('covered')!='yes'
          and not (-145<x<-25 and 655<y<1170 or -350<x<160 and 360<y<541))
 roads=[(p,t) for p,t in ways.values() if mainroad(p,t)]
 junctions=collections.defaultdict(set)
 for p,t in roads:
  for a in p:junctions[a].add(t.get('name',''))
 part('10 街道/斑马线、路口信号与导向标线')
 # Normal vectors point left; positions use metres.
 sites=[];buses=[]
 for p,t in roads:
  width=max(num(t.get('lanes'))*3.6,9)
  for a,b in zip(p,p[1:]):
   length=dist(a,b)
   if length<18:continue
   r=atan2(b[1]-a[1],b[0]-a[0]);u,v=cos(r),sin(r)
   def xy(l,w):return (a[0]+l*u-w*v,a[1]+l*v+w*u)
   def linebox(l,w,dx,dy,z,c):face(lift(rect(*xy(l,w),dx,dy,r),z),c)
   for d in (0,length):
    if len(junctions[a if not d else b])<2:continue
    s=-1 if d else 1
    j=d+s*9.8
    x,y=xy(j,0)
    if any(dist((x,y),q)<9 for q in sites):continue
    sites.append((x,y))
    stripes=int((width-1)/.86)
    for k in range(stripes):linebox(j,(k-(stripes-1)*.5)*.86,3.8,.43,.377,ivory)
    linebox(j+s*3.4,s*width*.24,.29,width*.46,.378,line)
    side=-s*(width*.5+.62)
    x,y=xy(j-1.95*s,side)
    disc(x,y,.157,.157,.23,.87,zinc,8)
    beam((x,y,.61),(x,y,6.17),.097,titan,7)
    ex,ey=xy(j-1.95*s,side+s*3.43)
    beam((x,y,6.04),(ex,ey,6.04),.071,titan)
    box(ex,ey,.28,1.26,5.53,5.99,dark,r)
    for e,col in enumerate((red,yellow,go)):
     pt=xy(j-1.95*s,side+s*3.43+(e-1)*.382)
     beam((*pt,5.76),(pt[0]+u*.16,pt[1]+v*.16,5.76),.151,col if e==(2 if abs(u)>.68 else 0) else zinc,8)
     disc0=xy(j-1.95*s+.163,side+s*3.43+(e-1)*.382)
     # A small face closes the end of the lamp barrel.
     face([(disc0[0]-v*.125*cos(l*tau/10),disc0[1]+u*.125*cos(l*tau/10),5.76+.125*sin(l*tau/10)) for l in range(10)],col if e==(2 if abs(u)>.68 else 0) else dark)
   if length>43 and width>10:
    for l in range(14,int(length)-12,11):
     for h in (-1,1):linebox(l,h*width*.265,4,.13,.35,line)
   if (length>56 and width>=9 and t.get('name') in ('临江大道','华夏路','冼村路','金穗路','花城大道','滨江东路','阅江西路','艺苑路')
       and not any(dist(xy(length*.55,0),b[:2])<200 for b in buses) and rng.random()<.66):
    buses.append((*xy(length*.55,-width*.26),r))
 part('10 街道/蓝绿公交与路口候车区')
 for ix,(x,y,r) in enumerate(buses):
  u,v=cos(r),sin(r)
  instances[:]=[i for i in instances if not(i[0].startswith('car') and i[3]<1 and dist(i[1:3],(x,y))<8)]
  def cub(dx,dy,w,d,z,h,c):box(x+dx*u-dy*v,y+dy*u+dx*v,w,d,z,z+h,c,r)
  color=(teal,mat('27649a'),mat('3a9f94'))[ix%3]
  cub(0,0,10.8,2.51,.74,.86,color);cub(0,0,10.75,2.48,1.6,1.42,deep)
  cub(0,0,10.81,2.52,3.02,.23,white);cub(-.8,0,4.7,1.8,3.25,.24,stone)
  for side in (-1,1):
   cub(0,side*1.25,10.66,.04,1.24,.18,ivory)
   for i in range(9):cub((i-4)*1.29,side*1.25,.082,.052,1.55,1.48,dark)
   for t in (-3.51,3.48):
    a=x+t*u;b=y+t*v
    beam((a,b,.719),(a-v*side*1.31,b+u*side*1.31,.719),.445,dark,12)
   cub(side*5.4,0,.07,1.56,2.61,.31,gold)
   for k in (-1,1):cub(side*5.41,.89*k,.055,.35,.98,.21,milk if side==1 else red)
 print('Crossings, buses',len(sites),len(buses))
city_streets()

