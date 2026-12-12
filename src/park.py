# 树木共享五山叶片、树皮与树根
instances=[]
def plant(kind,x,y,z,sc,angle=None):
 instances.append((kind,x,y,z,sc,U(0,tau)if angle==None else angle))
def tree(x,y,s):
 plant(pick(['grove','grove2','compact']),x,y,.21,s*.213)
def lampstand(x,y,z,h=4.2):
 disc(x,y,.18,.18,z,z+.29,titan,10)
 beam((x,y,z),(x,y,z+h),.071,titan,8)
 disc(x,y,.29,.29,z+h-.11,z+h+.03,steel,12);disc(x,y,.22,.22,z+h-.18,z+h-.11,milk,12)
def bench(x,y,z,r):
 def block(dx,dy,w,d,a,b,c):box(x+cos(r)*dx-sin(r)*dy,y+sin(r)*dx+cos(r)*dy,w,d,z+a,z+b,c,r)
 for j in range(6):block(0,-.23+j*.09,2.06,.078,.405,.465,wood)
 for j in range(3):block(0,.247+.02*j,2.06,.055,.574+.104*j,.66+.104*j,wood)
 for k in (-1,1):
  block(k*.76,.02,.11,.41,0,.39,titan);block(k*.76,0,.12,.55,.38,.41,steel)
  block(k*.76,.272,.07,.065,.31,.84,titan)
def fence(p,z):
 for h,r in [(.16,.045),(.49,.026),(.8,.026),(1.12,.061)]:rail(lift(p,z+h),r,metal if h<1 else wood,6)
 for x,y,u,v in along(p,1.77):
  beam((x,y,z),(x,y,z+1.12),.052,steel)
  disc(x,y,.108,.108,z,z+.11,titan,7)
part('05 公园/海心沙 · 亚运场地与水舞台')
def leafplan(f,k):
 return (-245+397*f,447+5*f+k*(88-35*f-49*f**5))
for k in (-1,1):
 for i in range(64):
  a=i/64;b=a+1/64
  for v,w,m in [(0,.11,clear),(.11,.18,white),(.18,.53,tile),(.53,.61,lagoon),(.61,.91,walk),(.91,1,green),(1,1.073,mat('399bb9',9))]:
   face([(*leafplan(t,k*l),.58)for t,l in [(a,v),(b,v),(b,w),(a,w)]],m)
  for v in (.13,.59,.97,1.055):beam((*leafplan(a,k*v),.62),(*leafplan(b,k*v),.62),.18,milk)
 for j in range(10):
  a=(j+.3)/10;beam((*leafplan(a,k*.17),.61),(*leafplan(a,k*.93),.61),.71,lagoon,4)
 for j in range(15):
  a=j/15;u,v=leafplan(a,k*1.08);lampstand(u,v,.65)
for j in range(24):
 a=tau*j/24
 beam((-184+30*cos(a),448+53*sin(a),.59),(-184+27*cos(a),448+48*sin(a),2+3*cos(a)**2),.14,ice)
part('05 公园/海心沙 · 西看台及张拉膜')
def seat(t,r,z):return (-212-r*cos(t),454+(r+37)*sin(t),z)
for i in range(50):
 a=-.789+1.578*i/50;b=a+1.578/50
 for k in range(34):
  r=54+k*1.38;z=.75+k*.64
  face([seat(a,r,z),seat(b,r,z),seat(b,r+1.38,z),seat(a,r+1.38,z)],stone if i%8==0 else mat('cb7645'))
  face([seat(a,r,z-.65),seat(b,r,z-.65),seat(b,r,z),seat(a,r,z)],white if i%8 else zinc)
 face([seat(a,100.92,0),seat(b,100.92,0),seat(b,100.92,21.87),seat(a,100.92,21.87)],metal)
for i in range(22):
 a=-.83+i*1.66/22;b=a+1.66/22
 def roofpt(t,r):return seat(t,r,31+.142*(121-r)+4*sin(3*t)**2+2.3*cos(2*pi*(t-a)/(b-a)))
 for j in range(8):
  t=a+(b-a)*j/8;u=t+(b-a)/8
  face([roofpt(t,42),roofpt(u,42),roofpt(u,123),roofpt(t,123)],white)
 beam(roofpt(a,42),roofpt(a,123),.32,sil)
 beam(roofpt(a,115),seat(a,106,0),.56,steel)
 beam(roofpt(a,42),seat(a,99,16),.27,metal)
 beam(roofpt(a,42),roofpt(b,42),.21,milk)
part('05 公园/海心沙 · 四组八面风帆')
for j in range(4):
 x=-161-10*sin(pi*j/3);y=383+j*43
 disc(x,y,3,3,.48,4,titan,20)
 for s in [-1,1]:
  beam((x,y+s*.8,1),(x,y+s*.21,87),.47,white,8)
  for k in range(18):
   u=k/18;v=u+1/18
   def sail(t,a):return(x-4*sin(pi*t)*a,y+s*(1+18.65*a*(1-.69*t)),7+t*(67-9*a))
   face([sail(u,0),sail(u,1),sail(v,1),sail(v,0)],mat('72bcdf',14))
   for a in (0,1):beam(sail(u,a),sail(v,a),.18,white)
   beam(sail(u,0),sail(u,1),.068,metal)
  beam((x,y,87),sail(1,1),.081,sil)
  beam((x,y,85),(x+20*s,y+6*s,1),.071,metal)
  beam((x,y,4),(x-4,y+19*s,4),.42,white)
 disc(x,y,.5,.5,86.7,87.2,pink,8)
# South plaza
part('05 公园/花城广场 · 铺地与中轴花坛')
prism(way(243319596),.04,.26,green)
box(-88,896,117,548,.26,.405,tile)
for i in range(10):
 y=665+46*i
 for s in [-1,1]:
  strip([(-117,y),(-59,y+46*s)],1.41,.432,stone)
  strip([(-88+29*s,654),(-88+29*s,1116)],.61,.46,stone) if i==0 else None
for s in (-1,1):
 for i in range(27):
  y=702+i*15;x=-88+s*42.5
  box(x,y,17.2,14,.41,.67,walk,0,green)
  plant(pick(['broad','broad2','flower' if i%4==1 else 'broad']),x+s*2.2,y,.67,U(.83,1.24))
  plant('compact',x-s*3,y+3,.64,U(.44,.67))
  for j in range(3):plant('bush',x-s*6,y+j*3-3,.67,.151)
  bench(x-s*9.3,y,.411,-s*pi/2)
  lampstand(x-s*9.4,y+4.5,.41,5.5)
  if i%2==0:plant('palm',x-s*5.9,y+5.2,.65,1.02)
 for i in range(20):
  x=-88+s*24.2;y=715+i*19.2
  disc(x,y,.36,.36,.41,.46,titan,10);disc(x,y,.277,.277,.46,.47,milk,10)
for x,y,w,d in [(-88,702,19,16),(-86,1142,27.4,17.5)]:
 disc(x,y,w+2.4,d+2.4,.43,.62,stone,84)
 disc(x,y,w+.46,d+.46,.61,.81,titan,84)
 disc(x,y,w,d,.8,.845,lagoon if y>800 else green,84)
 ring(el(x,y,w+1,d+1,80),.73,.17,sil)
 if y<800:
  for j in range(45):
   a=tau*j/45;plant('flower',x+15*cos(a),y+12*sin(a),.84,.155)
 else:
  for j in range(80):
   a=tau*j/80
   disc(x+w*.8*cos(a),y+d*.8*sin(a),.16,.16,.845,.96,golden,8)
   h=2.3+1.8*sin(4*a)**2
   rail([(x+w*(.8-.23*t)*cos(a),y+d*(.8-.23*t)*sin(a),.93+h*4*t*(1-t)) for t in np.linspace(0,1,10)],.065,ice,4)
part('05 公园/花城汇 · 木栈道与浮岛湖')
for s in (-1,1):
 strip([(-85+s*29,1152),(-85+s*50,1290),(-82+s*39,1500),(-85+s*59,1710),(-89+s*36,1910),(-70+s*13,2127)],9,.482,walk)
 strip([(-84+s*48,1250),(-84+s*99,1306),(-83+s*47,1378)],5,.46,tile)
strip([(-85,1154),(-83,1522),(-82,1634)],20,.48,tile)
for y in (1210,1350,1480):
 for i in range(21):
  u=i/20;box(-84,y+i*1.28,21,1.23,.49,.58+sin(pi*u)*1.88,clear)
  beam((-94.5,y+i*1.28,.59+sin(pi*u)*1.88),(-73.5,y+i*1.28,.59+sin(pi*u)*1.88),.102,metal)
lake=[(-84+46*cos(t)*(1+.19*sin(3*t)),1770+121*sin(t))for t in np.arange(0,tau,.06283)]
prism(lake,.26,.46,lagoon)
for k in range(3):
 x=-89+17*cos(k*3);y=1701+k*64
 disc(x,y,13,17,.42,.83,green,24)
 for i in range(6):tree(x+U(-8,8),y+U(-10,10),U(2,5))
q=[(-94+18*sin(k/12),1634+k*3)for k in range(91)]
strip(q,5,1.14,wood)
for s in (-1,1):fence([(x+s*2.6,y)for x,y in q],1.14)
for j in range(1290):
 y=U(1166,2112);s=pick([-1,1]);w=28+94*exp(-((y-1510)/407)**2)
 u=U(15,w);x=-83+s*u
 if 1630<y<1902 and u<55 or u<33 and y<1276 or abs(y-1317)<8:continue
 if s==1 and x>0 and y<1735 or s==-1 and x<-162 and y<1740:continue
 tree(x,y,U(3.4,6.3))

