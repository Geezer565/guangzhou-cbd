"""Keep denser leaf silhouettes at middle distances. Model at real scale."""
def leafwork():
 rng=random.Random(831);u=rng.uniform;ch=rng.choice
 palette=[[mat(k,10) for k in s.split()] for s in ['1f432d 346339 46713b 728749 8d9f57','1e4637 285743 386146 52815a 769863','344124 445d2a 5b7b36 778b46 a1ab69']]
 for j,name in enumerate(['grove','grove2','compact']):
  V0,F0,M0=out['@/'+name]
  part('@/canopy'+str(j))
  faceM=palette[j]
  # Resample each branch end in whorls, retaining the shaded core.
  V.extend(V0);F.extend(F0);M.extend(M0)
  for i,(a,b,c) in enumerate(F0):
   if mats[M0[i]][3]!=10:continue
   A,B,C=V0[a],V0[b],V0[c]
   for t in range(3):
    x,y,z=seg(seg(A,B,u(.06,.94)),C,u(.11,.74))
    s=u(.28,.62);w=u(.54,.92)
    d=u(0,tau);cs=cos(d);sn=sin(d)
    def point(h,k,b):return x+s*(cs*h-w*sn*k),y+s*(sn*h+w*cs*k),z+s*b
    k=max(1,min(4,round(1.54+.37*(z-5.3)+u(-1.34,1.34))))
    face([point(-.93,.14,-.59),point(.1,-.75,.06),point(1,.13,.79),point(-.26,.85,.13)],faceM[k])
    if t==1:face([point(.41,-.98,-.18),point(.32,.29,.89),point(-.22,.89,-.61)],faceM[k-1])
 for j in range(2):
  part('@/bougain'+str(j))
  bracts=[mat(v)for v in ('8f1446 d52667 f34878 f88d9d' if j==0 else 'a03e39 cd452b e7713e f49162').split()]
  leaf=palette[1-j]
  for k in range(63):
   a=u(0,tau);s=sqrt(u(0,1));x=.45*s*cos(a);y=.44*s*sin(a)
   h=.28+u(.05,.23)+.18*(1-s);r=u(.094,.31)
   def shoot(f):return x+r*cos(a)*f,y+r*sin(a)*f,.013+h*f
   beam(shoot(0),shoot(1),.0048,leaf[0],3)
   for i in range(9):
    x0,y0,z0=shoot(.073+i*.105);d=a+2.47*i;w=u(.066,.142)
    dx=w*cos(d);dy=w*sin(d);hh=u(-.05,.087)
    e=(x0,y0,z0);f=(x0+dx,y0+dy,z0+hh)
    mid=(x0+.48*dx,y0+.48*dy,z0+.5*hh+.023)
    for g in [-1,1]:
     u0=(x0+dx*.45+.34*g*dy,y0+dy*.45-.34*g*dx,z0+.5*hh)
     face([e,mid,u0],ch(leaf[1:4]));face([mid,u0,f],ch(leaf[1:]))
   if k%4==1:continue
   for ix in range(4):
    x0,y0,z0=shoot(1)
    x0+=u(-.062,.062);y0+=u(-.062,.062);z0+=u(-.031,.027)
    for b in range(3):
     d=a+ix+b*tau/3;w=u(.023,.054);dx=w*cos(d);dy=w*sin(d)
     face([(x0,y0,z0),(x0+dx*.43-dy*.56,y0+dy*.43+dx*.56,z0+.026),(x0+dx,y0+dy,z0+.043),(x0+dx*.48+dy*.61,y0+dy*.48-dx*.61,z0+.016)],ch(bracts))
leafwork()