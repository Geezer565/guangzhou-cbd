"""Landscape and threshold detail, all positions local metres."""
def courts():
 rng=random.Random(12711);u=rng.uniform
 ash=mat('908d86',9);pave=mat('c3bbac',9);grass=mat('53784c',10);cream=mat('e4daca')
 bark=mat('805d4d',12);bronze=mat('a48155',8);darkpane=mat('335867',8);clad=mat('aba397')
 def planter(x,y,w,d,z=.42,h=.46):
  prism(bevel(x,y,w,d,min(w*.32,d*.3,1.65),4),z-.24,z+h,clad,grass)
  rib(bevel(x,y,w+.08,d+.08,min(w*.32,d*.3,1.65),4),z+h-.073,.084,cream)
  for i in range(max(1,int(w*d/5))):
   plant('mound',x+u(-.4,.4)*w,y+u(-.4,.4)*d,z+h,u(.66,1.38),u(0,tau))
 def treebed(x,y,z=.41,k=1,palm=False):
  disc(x,y,2.1,2.1,.16,z+.27,clad,18)
  disc(x,y,1.9,1.9,z+.27,z+.31,grass,18)
  plant('palm' if palm else rng.choice(['broad2','broad','grove']),x,y,z+.29,k,rng.random()*tau)
  for j in range(6):
   a=j*tau/6
   plant('mound',x+1.14*cos(a),y+1.14*sin(a),z+.31,.68,a)
 part('03 文化建筑/广州艺术博物院 · 临水平台与林荫前场')
 # Independent low annex. The long thin footprint was previously assigned a residential high-rise.
 p=ccw(way(1235572212));prism(p,.19,5.7,darkpane,grass)
 ring(p,5.65,.23,cream);ring(p,1.35,.127,bronze)
 for x,y,dx,dy in along(p+p[:1],2.63):beam((x,y,.19),(x,y,5.7),.114,clad,6)
 for y in range(-737,-644,8):
  box(140,y,4.72,2.84,5.7,6,steel,0,clear)
  for s in [-1,1]:plant('mound',140+s*4,y,5.75,1.58,0)
 x0,y0=76,-695
 box(79,-699,173,184,.126,.337,pave)
 for j in range(-8,9):
  box(x0+9.17*j,-698,.17,181,.339,.358,ash)
 for j in range(-9,10):
  box(77,y0+9.27*j,165,.18,.338,.372,ash)
 for s in [-1,1]:
  y=y0+s*66
  for k in (-1,1):
   box(x0+36*k,y,43.5,.56,.32,.69,cream)
   box(x0+14.36*k,y0+56*s,.66,20,.46,.684,metal)
   beam((x0+14.36*k,y0+64*s,.71),(x0+14.36*k,y0+44*s,2.58),.157,cream)
   for xx in [17.7,53.9]:
    lampstand(x0+k*xx,y+s*3.14,.34,4.9)
   for i in range(3):
    a=x0+k*(23+13.45*i)
    planter(a,y+s*9.3,10.4,7.8,.345)
    plant('broad2',a,y+s*9.3,.82,u(.78,1.27),u(0,tau))
    for r in [-1,1]:
     bench(a+r*1.28,y+4.75*s,.34,pi if s<0 else 0)
    for j in range(7):plant('begonia',a+j*1.22-3.7,y+s*6.36,.81,1.03,0)
  for j in range(15):
   xx=x0-12.6+1.8*j
   box(xx,y0+s*44,.097,2,2.14,7.64,bronze)
  box(x0,y0+s*44.5,28,1.1,2.15,6.6,darkpane)
  box(x0,y0+s*44,28,1.75,.39,2.51,clad)
  for k in range(14):box(x0-12.38+k*1.91,y0+s*45.07,.089,.15,2.48,6.62,sil)
  for k in range(4):
   xx=x0+(k-1.5)*5.43
   box(xx,y0+s*48.74,.16,.22,7.49,7.65,milk)
  box(x0,y0+64.12*s,28.12,4.84,.21,.549,pave)
  for j in range(17):
   xx=x0-14+j*1.75
   box(xx,y0+67.2*s,.24,.24,.32,1,metal);box(xx,y0+67.2*s,.25,.25,.87,.943,milk)
 for y in range(-756,-629,12):
  treebed(7,y,.34,u(.88,1.24))
  treebed(155,y,.34,u(.91,1.41))
 for x in [19,133]:
  for y in range(-750,-638,18):lampstand(x,y,.54,3.94)
 # Art space: small, folded bronze ribbon on a plinth
 def ribbon(t,v):return 37+4.9*cos(t)+v*cos(1.5*t)*cos(t),-611+2.44*sin(t)+v*cos(1.5*t)*sin(t),4.12+2.41*sin(2*t)+v*sin(1.5*t)
 disc(37,-611,6.58,4,.35,.88,stone,48)
 for i in range(96):
  a=tau*i/96;b=tau*(i+1)/96
  face([ribbon(a,-1),ribbon(a,1),ribbon(b,1),ribbon(b,-1)],bronze)
  for k in (-1,1):beam(ribbon(a,k),ribbon(b,k),.071,golden)
 box(102,-622,15.6,.91,.33,2.95,titan)
 box(102,-622,16.3,1.67,.33,.64,clad)
 text3('广州艺术博物院',102,-621.51,1.56,1.13,milk,pi)
 text3('GUANGZHOU MUSEUM OF ART',102,-621.51,.85,.419,cream,pi)
 for xx,yy in [(74,-621),(79,-626),(70,-624),(93,-612),(99,-616),(61,-616),(86,-771)]:
  for k in range(2):promenade.append((xx+k,yy+u(-.23,.23),.373,u(-.86,.88)+pi))
 part('03 文化建筑/广州市第二少年宫 · 连廊、屋顶与小广场')
 # Light fins on the long volume and a recessed arrival canopy
 for i in range(5):
  x=-293+i*25.5;y=1018+(x+295)*.021
  box(x,y,17,12,27.72,28.64,clad,.02)
  for k in range(6):box(x+(k-2.5)*2.6,y,2.39,10,28.7,28.87,darkpane,.02)
  for s in (-1,1):
   for j in range(4):box(x-6+j*4,y+6.2*s,3.61,.44,28.5,28.76,metal)
 for xx,yy,n in [(-289,962,4)]:
  for i in range(n):treebed(xx-5+i*6,yy-7,.46,u(.71,.93),i%2==1)
 for i in range(7):
  y=957+6.57*i
  treebed(-303.4,y,.46,u(.71,.97),True)
  if i%2==0:bench(-299,y,.47,pi/2)
 for j in range(10):
  x=-285+12*j
  if abs(x+230)>15:
   planter(x,951.3,9.46,3.33,.46)
   for k in range(5):plant('petals',x-3.4+k*1.6,950.56,.946,1.28,0)
 for j in range(20):box(-249+1.87*j,963,.049,12,.46,.477,bronze)
 for j in range(12):
  x=-244+j*2.44
  beam((x,982,.46),(x,982,5.16),.107,metal,8)
  beam((x,982,5.16),(x,976,5.16),.137,metal,6)
 box(-230,978.8,28.77,6.33,5.19,5.44,clear)
 for i in range(12):
  x=-244+i*2.41
  if x< -239:continue
  box(x,976.13,2.37,.29,5.23,5.46,cream)
 for xx,yy in [(-225,964),(-233,967),(-226,971),(-211,959),(-287,995)]:
  for i in range(3):promenade.append((xx+i*.99,yy+u(-.31,.31),.48,u(-1.66,1.66)))
 part('15 花城广场/喷泉广场 · 弧形树池和路灯')
 for side in (-1,1):
  for k in range(6):
   x=-86+side*(41-3*cos(k));y=1115+11.67*k
   planter(x,y,6.7,8.3,.409,.41)
   plant('palm' if k%3!=0 else 'kapok',x,y,.845,u(.95,1.46),u(0,tau))
   for i in range(6):plant('marigold' if k%2 else 'petals',x-2.28*side,y-3+i*1.16,.85,1.15,pi/2)
   if k%2==1:lampstand(x-side*4.15,y-2,.413,5.46)
   bench(x-side*4.18,y+.6,.418,side*pi/2)
  for i in range(72):
   a=(i/72-.5)*pi
   for r in [1.14,1.32]:
    def arc(v):return -86+side*27.4*r*cos(v),1142+17.5*r*sin(v),.429
    beam(arc(a),arc(a+pi/72),.066,ash,4)
  for j in range(6):
   y=903+j*29
   for x in [-88+side*32.1]:
    lampstand(x,y,.61,5.)
 # Plant across the large empty shoulder behind the museum and along east bank.
 part('05 公园/赤岗塔公园 · 园路与林缘')
 for k in range(119):
  x=u(-330,-61);y=u(-729,-603)
  if ((x+272)/50)**2+((y+627)/45)**2<1 or (abs(y+685)<6) or (x<-238 and y<-685):continue
  if abs(x+264)<30 and y<-650:continue
  if y<-691 and x>-125:continue
  if abs(x+150)<38 and y<-671:continue
  plant(rng.choice(['grove','grove2','compact','kapok']),x,y,.157,u(.68,1.34),u(0,tau))
  plant('mound',x+2,y-1,.164,u(1.1,2.33),u(0,tau))
courts()