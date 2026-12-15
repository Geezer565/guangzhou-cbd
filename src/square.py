# 花城广场 · 广场中区下沉庭院、花城汇步级和沿街面
def build_square():
 x0=-84; front=1391; rear=1443; half=19
 top=.50; low=-3.34
 # Subtract the open court footprint, including the terrain and underlying paths.
 edges=((0,x0-half,1),(0,x0+half,-1),(1,front,1),(1,rear,-1))
 def side(poly,axis,e,sg):
  a=[];b=[]
  for p,q in loop(poly):
   d=(p[axis]-e)*sg;h=(q[axis]-e)*sg
   (a if d>=0 else b).append(p)
   if (d>=0)!=(h>=0):
    t=seg(p,q,d/(d-h));a.append(t);b.append(t)
  return a,b
 for key,(verts,faces,colors) in list(out.items()):
  if not faces or key.startswith(('@','01 ','02 ','03 ','06 ','09 ','16 ')):continue
  pts=np.asarray(verts,dtype='f')
  if pts[:,0].min()>x0+half or pts[:,0].max()<x0-half or pts[:,1].min()>rear or pts[:,1].max()<front:continue
  ids=np.asarray(faces,dtype='i');z=pts[:,2][ids]
  ok=(z.min(1)>-3.35)&(z.max(1)<=.65)
  for axis,e,sg in edges:ok&=((pts[:,axis][ids]-e)*sg).max(1)>.00001
  if not ok.any():continue
  part(key);fragments=[]
  for i in np.nonzero(ok)[0]:
   inside=[verts[j] for j in faces[i]]
   for axis,e,sg in edges:
    if len(inside)<3:break
    inside,rem=side(inside,axis,e,sg)
    if len(rem)>2:fragments.append((rem,colors[i]))
  faces[:]=[f for f,s in zip(faces,ok) if not s];colors[:]=[c for c,s in zip(colors,ok) if not s]
  for poly,c in fragments:face(poly,c)
 instances[:]=[a for a in instances if not(abs(a[1]-x0)<26 and front-6<a[2]<rear+6)
               and not(a[3]<.82 and ((a[1]+88)/21)**2+((a[2]-702)/18)**2<1)]
 part('15 花城广场/花城汇 · 下沉庭院与步级')
 def block(dx,y,w,d,l,h,c,roof=None):box(x0+dx,y,w,d,l,h,c,0,roof)
 block(0,1417,38,52,-3.9,low,stone,tile)
 block(0,front-2.5,50,5,.28,top,tile);block(0,rear+2.5,50,5,.28,top,tile)
 for s in [-1,1]:
  block(s*22,1417,6,52,.25,top,tile)
  block(s*18.85,1417,.30,52,low,top,titan)
  block(s*14.6,front+.20,8.8,.4,low,top,stone)
  block(s*14.65,front+4.69,8.7,9.4,low,.62,stone,green)
  for j in range(4):
   plant('palm',x0+s*(12.13+4.6*(j%2)),1393.3+4.64*(j//2),.62,.68,1.23*j)
  for j in range(5):
   for i in range(5):plant('shrub',x0+s*(11.2+1.595*i),1392+j*1.76,.62,.122,i*2.4)
  fence([(x0+s*10.38,1391),(x0+s*10.38,1400.44),(x0+s*19.16,1400.44),(x0+s*19.16,1443.3),(x0+s*10,1443.3)],top)
  for j in range(5):lampstand(x0+s*21.6,1393+12*j,top)
 for i in range(24):
  h=top-(i+1)*.16
  y=front+.176+.352*i+(1.23 if i>=12 else 0)
  block(0,y,13.6,.352,low-.12,h,sil if i%2 else tile)
  block(0,y-.144,13.6,.062,h,h+.008,golden if i%3 else milk)
  for s in (-1,1):
   block(s*8.52,front+.14+.28*i,2.89,.28,low-.05,h,titan)
   block(s*8.52,front+.029+.28*i,2.89,.054,h,h+.009,golden)
 block(0,front+12*.352+.615,13.6,1.23,low-.12,top-12*.16,tile)
 for x in [-6.73,-2.26,2.26,6.73]:
  path=[(x0+x,1390.5,1.39),(x0+x,1391,1.39),(x0+x,1395.224,-.53),(x0+x,1396.454,-.53),(x0+x,1400.678,-2.45),(x0+x,1401.2,-2.45)]
  rail(path,.064,steel,8)
  for a,b in zip(path,path[1:]):
   for i in range(ceil(dist(a,b)/1.24)):
    x1,y,z=seg(a,b,i/ceil(dist(a,b)/1.24));beam((x1,y,z-1.07),(x1,y,z),.044,steel)
 for x in (-10.08,-8.52,-6.96,6.96,8.52,10.08):
  path=[(x+x0,1390.08,1.46),(x+x0,1391,1.46),(x+x0,1397.72,low+.96),(x+x0,1398.62,low+.96)]
  for a,b in zip(path,path[1:]):
   face([a,b,(*b[:2],b[2]-1.15),(*a[:2],a[2]-1.15)],clear)
  rail(path,.096,titan,8);rail([(u,v,z-.16) for u,v,z in path],.029,milk)
 for j in range(17):block(0,1401.55+j*2.36,37,.064,low,low+.007,zinc)
 for j in range(15):block((j-7)*2.36,1421,.065,42,low+.007,low+.013,zinc)
 part('15 花城广场/花城汇 · 商铺与廊柱')
 for s in [-1,1]:
  block(s*17.25,1421.5,3.46,43,-.14,.58,sil,green)
  block(s*15.53,1421.5,.092,43,-.16,.11,golden)
  block(s*15.48,1421.5,.036,43,-.12,-.044,milk)
  for j in range(8):
   y=1400.4+j*5.13
   block(s*18.54,y+2.55,.22,5.08,low,-.11,pane)
   block(s*18.33,y+2.55,.23,5.08,-.78,-.09,[wood,titan,clay][(j+int(s))%3])
   for n in range(4):block(s*18.29,y+n*1.28,.14,.083,low,-.77,metal)
   disc(x0+s*15.93,y,.29,.29,low,-.11,sil,12)
   disc(x0+s*15.93,y,.32,.32,-.53,-.45,gold,12)
   block(s*16,y+2.49,.37,.36,-.214,-.144,milk)
   for k in [-1,1]:plant('shrub',x0+s*17.15,y+2.54+k*1.39,.58,.165,j)
  for j in range(3):
   y=1408+11*j;disc(x0+s*11,y,2.23,2.23,low,-2.73,walk,32);disc(x0+s*11,y,1.92,1.92,-2.73,-2.69,green,32)
   plant('palm',x0+s*11,y,-2.69,1.2,2*j)
   ring(el(x0+s*11,y,2.12,2.12,32),-2.69,.17,wood)
   bench(x0+s*11,y-2.84,low+.015,0)
 block(0,1442.82,38,.36,low,top,titan)
 for j in range(22):
  u=(j-10.5)*1.53
  block(u,1442.54,1.44,.21,low,-.37,deep if j%3==0 else clear)
  block(u+.765,1442.29,.092,.11,low,-.26,metal)
  block(u,1442.43,1.46,.08,-.57,-.43,milk)
 block(0,1441,38,4.03,-.29,.52,sil,tile)
 fence([(x0-19,1440),(x0+19,1440)],.52)
 part('15 花城广场/花城汇 · 绿墙弧形门楣')
 # Curved lightbox with a planted edge and brushed metal returns.
 for u in range(-17,17):
  arch=lambda t:1430.9+.017*t*t
  p=[(x0+t,arch(t)+d) for t,d in [(u,0),(u+1,0),(u+1,2.4),(u,2.4)]]
  prism(p,.19,2.26,titan,green)
  for h,r,c in [(.24,.064,milk),(2.24,.092,golden),(2.11,.037,milk)]:beam((*p[0],h),(*p[1],h),r,c,8)
  for j in range(2):plant('shrub',x0+u+.45,arch(u+.45)+.4+1.4*j,2.26,.098,j+u)
  if u%4==0:disc(x0+u,arch(u)+.35,.18,.18,low,.22,steel,10)
 for j,ch in enumerate('花城汇'):
  u=(j-1)*1.95;text3(ch,x0+u,arch(u)-.082,.95,1.36,milk,atan(.034*u))
 text3('MALL OF THE WORLD',x0,1430.79,.47,.342,gold)
 for s in [-1,1]:
  block(s*14.86,1437.51,6.06,3.15,low,.45,wood,green)
  for j in range(8):plant('shrub',x0+s*(12.2+j*.72),1436.45,.45,.11,j)
 # Square inlaid patterns, lanterns and south-side venue name
 part('15 花城广场/南广场 · 石材拼花与落地标识')
 for j in range(64):
  y=732+5.94*j
  strip([(-116,y),(-60,y)],.065,.437,zinc)
 for j in range(-9,10):
  x=-88+2.97*j;strip([(x,728),(x,1110)],.051,.439,zinc)
 for s in [-1,1]:
  x=-88+27.9*s
  for j in range(16):
   y=735+j*23.4
   box(x,y,.55,.55,.417,.577,titan);box(x,y,.225,.225,.577,3.86,titan)
   box(x,y,.39,.39,3.85,4.89,milk);box(x,y,.56,.56,4.89,4.98,golden)
   for i in (-1,1):
    for k in (-1,1):box(x+.18*i,y+.18*k,.044,.044,3.84,4.91,titan)
  for j in range(34):
   y=734+j*11.15
   strip([(x-1.15*s,y),(x-1.15*s,y+6.7)],.099,.449,gold)
 for r in [22,22.43,23.6,25.1]:ring(el(-88,702,r,r*.852,112),.46,.074,golden if r<23 else stone)
 x=-108.3;y=730
 prism(bevel(x,y,12.8,1.43,.32),.43,.84,titan)
 prism(bevel(x,y,12.39,.79,.18),.84,3.26,mat('824038',8))
 text3('花城广场',x,y-.421,1.72,1.53,milk)
 text3('HUACHENG SQUARE',x,y-.422,1.067,.48,gold)
 text3('花城广场',x,y+.42,1.61,1.42,milk,pi)
 for j in range(7):box(x-5.6+j*.22,y-.438,.082,.081,.99,3.07,golden)
build_square()
