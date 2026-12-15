"""Small groups on the plaza, garden walk and boardwalk. Local +Y faces forward."""
def plaza_visitors():
 rng=random.Random(7861)
 pick1,u=rng.choice,rng.uniform
 def palette(c):return [mat(i) for i in c.split()]
 skin=palette('c88760 e9ae83 e1a276 d19a75 f1bf9c')
 hair=palette('211e21 302321 483731 736b64')
 tees=palette('efe8d9 e9e5df 819aab b86445 42666f 919b79 d8ac68 a84a41 305479 c88789 374158 e8d5b7 768ea1')
 pants=palette('273039 343341 435773 2c4360 71675d b29c7c 616e6b')
 shoes=palette('e6e1d7 f4ece5 343a42 41382f')
 black=mat('1c2226'); canvas=mat('9e683f');sole=mat('dcd7ca')
 count=0;spots=[];tracks=[]
 stems=[(x,y) for k,x,y,z,s,a in instances if -161<x<-20 and 600<y<1920 and k not in ('petals','begonia','marigold')]
 def human(x,y,z,a,pose):
  nonlocal count
  if any(abs(v-y)<.86 and (v-y)**2+(q-x)**2<.86**2 for q,v in spots):return
  if any(abs(v-y)<1.12 and (v-y)**2+(q-x)**2<1.12**2 for q,v in stems):return
  spots.append((x,y));count+=1
  jog=pose=='jog';photo=pose=='photo';walk=pose=='walk'
  slender=rng.random()<.52
  h=u(.895,1.028) if slender else u(.956,1.07)
  w=h*u(.90,.99) if slender else h*u(.99,1.11)
  tee=pick1(tees);leg=pick1(pants);shoe=pick1(shoes)
  complexion=pick1(skin);locks=pick1(hair[:3] if rng.random()>.12 else hair)
  ca,sa=cos(a),sin(a)
  def point(l,b,f):return (x+w*l*ca-h*b*sa,y+w*l*sa+h*b*ca,z+h*f)
  def shell(rows,c,n=7):
   # sweeps with changing waist, shoulder, ankle and calf widths
   prev=None
   for l,b,f,rx,ry in rows:
    row=[point(l+rx*cos(i*tau/n),b+ry*sin(i*tau/n),f) for i in range(n)]
    if prev is None:face(row[::-1],c)
    else:wall(prev,row,c)
    prev=row
   face(prev,c)
  def link(p,q,r,c):beam(point(*p),point(*q),r*w,c,6)
  def slab(l,b,f,dx,dy,dz,c):
   v=point(l,b,f);box(v[0],v[1],w*dx,h*dy,v[2],v[2]+h*dz,c,a)
  side=pick1((-1,1))
  step=side*(u(.244,.328) if jog else u(.124,.249) if walk else u(.015,.095))
  shoulder=.164 if slender else .191
  lean=.106 if jog else .034 if walk else .01
  hip=.853 if jog else .902
  shoulder_z=hip+.552
  shorts=jog or (walk and rng.random()<.18)
  first=len(F)
  for s in (-1,1):
   fwd=step*s; lifted=(fwd<0)
   ankle=(s*.112,fwd,.096+(.216 if jog and lifted else .052 if lifted and walk else 0))
   knee=(s*.11,(.198 if jog else .034)+fwd*.49,.469+(.092 if jog and lifted else 0))
   l,b,f=ankle
   shell([(l,b+.044,f-.096,.057,.125),(l,b+.046,f-.071,.062,.136)],sole)
   shell([(l,b+.046,f-.071,.061,.133),(l,b+.025,f-.031,.056,.114),(l,b,f+.018,.05,.061)],shoe)
   shell([(l,b,f,.044,.047),(l,b,f+.10,.045,.05)],sole if shorts else leg,6)
   k,m,g=knee
   shell([(l,b,f+.057,.048,.054),(l,b*.5+m*.5,(g+f)*.5,.068,.079),
          (k,m,g,.066,.073),(s*.104,m*.77,g+.124,.081,.089)],complexion if shorts else leg)
   shell([(s*.104,m*.77,g+.112,.096,.091),(s*.098,m*.22,hip-.062,.094,.116),
          (s*.088,0,hip+.068,.10,.114)],leg)
  torso=len(F)
  shell([(0,0,hip-.012,.193,.128),(0,.014,hip+.114,.177,.124)],leg)
  shell([(0,0,hip+.018,.208,.138),(0,lean*.42,hip+.192,.167 if slender else .186,.136),
         (0,lean*.79,hip+.389,.197,.142),(0,lean,shoulder_z-.01,shoulder+.032,.123),
         (0,lean,shoulder_z+.043,.092,.09)],tee,10)
  link((0,lean,shoulder_z),(0,lean+.022,shoulder_z+.14),.065,complexion)
  # head, jaw, asymmetric fringe and nape
  zz=shoulder_z+.186;yy=lean+.036
  shell([(0,yy+.034,zz-.107,.05,.061),(0,yy+.013,zz-.053,.079,.087),
         (0,yy,zz+.033,.086,.105),(0,yy-.01,zz+.102,.067,.076)],complexion,9)
  shell([(0,yy-.059,zz-.055,.076,.057),(0,yy-.034,zz+.035,.096,.093),
         (0,yy-.008,zz+.08,.091,.106),(0,yy-.017,zz+.129,.036,.048)],locks,9)
  if jog or photo and rng.random()<.35:
   c=pick1([tee,black,sole]);slab(0,yy+.114,zz+.04,.172,.123,.014,c)
   shell([(0,yy,zz+.041,.101,.122),(0,yy,zz+.10,.092,.096),(0,yy,zz+.14,.03,.04)],c,10)
  elif slender:
   b=yy-.104
   shell([(.025,b-.048,zz-.236,.024,.04),(0,b-.032,zz-.115,.044,.045),
          (0,b,zz+.037,.053,.054)],locks,7)
  arms=len(F)
  for s in (-1,1):
   sh=(s*shoulder,lean,shoulder_z-.031)
   swing=-step*s
   if photo:
    elbow=(s*.236,lean+.186,shoulder_z-.223);hand=(s*.072,lean+.337,shoulder_z+.121)
   elif jog:
    elbow=(s*.25,lean+swing*.58,shoulder_z-.275);hand=(s*.179,lean+swing*.78+.18,shoulder_z-.13+swing*.43)
   else:
    elbow=(s*.246,lean+swing*.44-.01,shoulder_z-.287);hand=(s*.238,lean+swing+.082,shoulder_z-.528+abs(swing)*.24)
   link(sh,elbow,.055,complexion);link(sh,tuple(.28*a+.72*b for a,b in zip(sh,elbow)),.071,tee)
   link(elbow,hand,.044,complexion)
   l,b,f=hand
   shell([(l,b,f-.071,.028,.032),(l,b,f-.016,.041,.044),(l,b,f+.042,.029,.031)],complexion,6)
  wrists=len(F)
  if photo:
   slab(0,lean+.342,shoulder_z+.093,.17,.024,.087,black)
   slab(.052,lean+.357,shoulder_z+.14,.026,.005,.023,sil)
  elif not jog and rng.random()<.45:
   bag=pick1([canvas,black,leg])
   shell([(0,lean-.189,hip+.096,.125,.072),(0,lean-.193,hip+.172,.157,.09),
          (0,lean-.173,hip+.454,.147,.084),(0,lean-.149,hip+.528,.10,.059)],bag,8)
   slab(0,lean-.293,hip+.169,.22,.051,.114,bag)
   for s in (-1,1):
    rail([point(s*.116,b,f+hip) for b,f in [(lean-.184,.41),(lean-.06,.585),(lean+.056,.572),(lean+.122,.407),(-.01,.179)]],.017*w,bag,5)
  if (walk or jog) and 738<y<1099:
   group=next(k for k in reversed(out) if out[k][0] is V)
   tracks.append((group,first,torso,arms,wrists,len(F),x,y,z,a,h,step,jog))
 def group(x,y,a,n,pose,z=.405):
  for j in range(n):
   d=(j-(n-1)*.5)*1.17;v=u(-.28,.28)
   human(x+d*cos(a)-v*sin(a),y+d*sin(a)+v*cos(a),z,a+u(-.12,.12),pose if j==0 or pose!='photo' else 'stand')
 # Keep the north-south skyline view and the flower-border dolly unobstructed.
 part('14 城市生活/南广场 · 散步与晨跑')
 for k,y in enumerate((735,747,761,775,781,804,813,829,844,857,874,883,901,925,944,956,978,989,1011,1034,1059,1073,1095)):
  for s in (-1,1):
   if rng.random()<.22:continue
   x=-88+s*u(6.1,21.36)
   a=(0 if (k+s*3)%5<3 else pi)+u(-.32,.32)
   group(x,y+u(-3,3),a,pick1([1,1,2,2,2,3]),'jog' if k in (3,10,15) else 'photo' if k in (5,8,16,20) else 'walk')
 part('14 城市生活/树荫步道 · 旅人')
 for x,y,a in [(-55.91,848,0),(-56.06,878,pi),(-55.84,930,0),(-55.81,991,pi),
               (-120,772,0),(-120,804,pi),(-120,883,pi),(-120,928,0),(-120,1004,pi)]:
  group(x,y,a,1,'walk')
 part('14 城市生活/音乐喷泉 · 游客与摄影者')
 for j in (0,1,3,4,5,6,8,9,10,12,14,15,17,18,20):
  a=tau*j/21+.056
  group(-86+32.4*cos(a),1142+22.8*sin(a),a+pi/2,pick1([1,2,2,3]),'photo' if j%3==0 else 'stand')
 part('14 城市生活/花城汇与浮岛木栈道')
 for y in (1187,1248,1269,1297,1332,1386,1461,1529,1553,1587,1608):
  group(-84+u(-5,5),y,pick1([0,pi]),pick1([1,2,3]),'walk',.48)
 for y in (1650,1672,1689,1744,1786,1822,1866):
  group(-94+18*sin((y-1634)/36),y,pick1([0,pi]),pick1([1,2]),'walk',1.14)
 part('14 城市生活/海心桥与水舞台')
 for x,y,z,a in promenade:human(x,y,z,a,pick1(['stand','photo','walk']))
 from config import work
 import json
 (work/'walkers.json').write_text(json.dumps(tracks),'utf8')
 print('Plaza visitors' ,count)
plaza_visitors()
