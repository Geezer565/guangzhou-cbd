"""Built on the mapped footprints. Local facade detail is interpretive."""
def pagoda():
 x,y=center(way(1336813586))
 chalk=mat('cebca5');red=mat('87432f');sand=mat('a4664b');capstone=mat('6b6256');jade=mat('3e5753')
 bronze=mat('9f773e',8);shade=mat('281f1d')
 part('03 文化建筑/赤岗塔 · 红砂岩台基与塔园')
 def ring8(r):return el(x,y,r,r,8,pi/8)
 def octa(r,l,h,c):prism(ring8(r),l,h,c)
 for rad,j,z in [(34,30,.47),(31,26,1.45),(26,23,2.83),(21,20,4.12),(16,16,4.55)]:
  disc(x,y,rad,j,.15,z,mat('747052'),44)
  disc(x,y,rad,j,z,z+.19,mat('617542',10),44)
 disc(x,y,14,14,4.58,4.78,stone,48)
 for i in range(30):
  box(x,y-34+i*.76,3.1,.82,0,.52+i*.147,sil)
 for a in range(54):
  r=tau*a/54;f=r+tau/54
  def path(t,w):return x+(46+w+4*sin(3*t))*cos(t),y+(37+w)*sin(t)-7,.49
  face([path(r,-1.7),path(r,1.7),path(f,1.7),path(f,-1.7)],walk)
  if a%2==1:
   plant('broad2',*path(r,6),.72+.34*cos(a*2)**2,r)
   plant('shrub',*path(r,-3.1),.18,r)
  if a%4==1:lampstand(*path(r,-1.6),3.2)
 strip([(x,y-34),(x,y-45),(x+35,y-56),(-128,-684),(-75,-689)],4,.51,tile)
 for k in range(34):
  a=tau*(k+.35)/34
  if sin(a)<-.9 or -.7<sin(a)<.1 and cos(a)>0:continue
  plant(['broad','compact','broad2','kapok'][k%4],x+29*cos(a),y+24*sin(a),1.61,.82+.22*sin(k*7),a)
 for j in range(7):octa(8.8-j*.25,4.75+.146*j,4.90+.146*j,sand)
 part('03 文化建筑/赤岗塔 · 八角九级塔身与拱券')
 z=5.78
 for j in range(9):
  r=6.28-.377*j;h=6.33 if not j else 5.44-.145*j
  p=ring8(r);w=r*cos(pi/8)
  octa(r,z,z+h-.24,chalk)
  for k,(a,b) in enumerate(loop(p)):
   A=tau*k/8+pi/4;nx,ny=cos(A),sin(A)
   def pt(u,v,off=.019):return x+nx*(w+off)-u*ny,y+ny*(w+off)+u*nx,z+v
   beam((*a,z),(*a,z+h-.6),.206 if not j else .147,red,8)
   for v in (.16,h-1.38,h-1.09):beam((*a,z+v),(*b,z+v),.115 if v>.3 else .15,red,6)
   if (k+j)%2==0 or not j and k in [1,3,5]:
    m=.97 if not j else .54-j*.019;spring=h*.51
    for add,c in [(.153,sand),(0,shade)]:
     rad=m+add
     curve=[(-rad,.19)]+[(rad*cos(i*pi/14),spring+rad*sin(i*pi/14))for i in range(14,-1,-1)]+[(rad,.19)]
     face([pt(u,v,.043-add*.126) for u,v in curve],c)
    if j:
     for u in (-.61,0,.61):beam(pt(u*m,.19,.08),pt(u*m,spring+.71*m,.08),.028,wood)
   else:
    face([pt(-.37,.99),pt(.37,.99),pt(.37,h-1.88),pt(-.37,h-1.88)],mat('a68769'))
    for u in [-.41,.41]:beam(pt(u,.98),pt(u,h-1.86),.05,sand)
    for v in (.98,h-1.86):beam(pt(-.41,v),pt(.41,v),.046,sand)
  for a,b in loop(ring8(r+.34)):
   n=max(7,round(dist(a,b)/.27))
   for k in range(n):
    mid=seg(a,b,(k+.5)/n)
    box(*mid,.17,.17,z+h-.927,z+h-.714,capstone,pi*.25)
  for i in range(6):
   rr=r+.11+.112*i
   octa(rr,z+h-1.01+.105*i,z+h-.898+.105*i,[sand,chalk,red][i%3])
  for k,(a,b) in enumerate(loop(ring8(r+1.01))):
   def point(t,rr):
    aa,bb=ring8(r+rr)[k],ring8(r+rr)[(k+1)%8]
    return (*seg(aa,bb,t),z+h-.063-.36*rr+.25*rr*(2*t-1)**4)
   for v in range(12):
    t=v/12;u=t+1/12
    face([point(t,-.39),point(t,1.03),point(u,1.03),point(u,-.39)],jade)
    beam(point(t,1.03),point(u,1.03),.076,capstone,6)
    beam(point(t,-.32),point(t,1.03),.044,capstone)
    beam(point(t,1.04),point(t,1.08),.061,capstone,6)
   beam(point(0,0),point(0,1.26),.097,jade,7)
   beam(point(0,1.12),(*point(0,1.12)[:2],z+h-.7),.02,bronze)
   oval(*point(0,1.12)[:2],z+h-.7,.102,.102,.114,bronze,7,4)
  if j<8:
   octa(r+.24,z+h-.19,z+h+.07,chalk)
   ring(ring8(r+.23),z+h-.08,.034,gold)
  z+=h
 part('03 文化建筑/赤岗塔 · 瓦顶与相轮刹')
 for i in range(6):
  a=i/6;b=(i+1)/6
  wall(lift(ring8(3.52*(1-a)+.34),z-.22+2.9*a*a),lift(ring8(3.52*(1-b)+.34),z-.22+2.9*b*b),jade)
  for p,q in zip(ring8(3.52*(1-a)+.34),ring8(3.52*(1-b)+.34)):beam((*p,z-.22+2.9*a*a),(*q,z-.22+2.9*b*b),.11,capstone)
 beam((x,y,z),(x,y,z+5.73),.133,bronze,10)
 for k in range(7):
  w=.66-.077*k;oval(x,y,z+2.86+.33*k,w,w,.187,bronze,16,5)
 oval(x,y,z+5.43,.24,.24,.385,bronze)
pagoda()

def art():
 part('03 文化建筑/广州艺术博物院 · 水院与入口')
 x,y=center(way(847909993))
 pool=mat('398084',11)
 box(x,y,115,132,.15,.49,stone,0,pool)
 box(x,y,87,86,.48,10,blue)
 for s in [-1,1]:
  for i in range(18):
   box(x,y+s*(62-i),28,1.01,.43,.52+.11*i,tile)
  box(x,y+s*45,37,7,7.55,7.93,sil)
  box(x,y+s*48.47,29,.285,5.71,7.56,titan)
  for u in range(-39,40,4):beam((x+u,y+s*43,.5),(x+u,y+s*43,9),.24,metal,8)
  text3('广州艺术博物院',x,y+48.61*s,6.26,1.48,white,pi if s>0 else 0)
 part('03 文化建筑/广州艺术博物院 · 四瓣光伏玻璃幕墙')
 def petal(k,u,v,offset=0):
  a=k*pi/2;f=2*u-1
  w=40.5+4.1*v;d=43.8+4.8*(1-f*f)+6.4*v+offset
  return x+w*f*cos(a)+d*sin(a),y+w*f*sin(a)-d*cos(a),7.8+v*(27.7+3.52*(1-f*f)+2.06*f)
 ceramic=[mat(w,8)for w in ['778797','91a4b3','b2bdc2','98adbc','798e9e','b6c3c7']]
 for k in range(4):
  for j in range(32):
   t=j/32;v=t+1/32
   for i in range(80):
    a=i/80;b=a+1/80
    pts=[petal(k,a,t),petal(k,b,t),petal(k,b,v),petal(k,a,v)]
    face(pts,ink)
    mid=petal(k,(a+b)/2,t+.005,.26)
    l=petal(k,a+.0003,t+.009,.208);r=petal(k,b-.0003,t+.009,.208)
    c=ceramic[(i*19+j*11+(j//3+i//8)%5)%6]
    face([l,mid,pts[2],pts[3]],c);face([mid,r,pts[2]],c)
  for i in range(40):
   a=i/40;b=a+.025
   def lip(t,z=34.9):return (x+19.5*cos(k*pi/2+pi/2*(t-1.5)),y+19.5*sin(k*pi/2+pi/2*(t-1.5)),z)
   face([petal(k,a,1),petal(k,b,1),lip(b),lip(a)],sil)
   beam(petal(k,a,1),petal(k,b,1),.155,white)
   beam(lip(a),lip(a,10),.175,metal)
   if i%3==0:beam(lip(a),petal(k,a,1),.11,white)
  a=(k+1)%4
  face([petal(k,1,1),petal(a,0,1),lip(1)],sil)
  beam(petal(k,1,1),petal(a,0,1),.17,white)
  face([petal(k,1,0),petal(k,1,1),petal(a,0,1),petal(a,0,0)],clear)
  for j in range(18):beam(petal(k,1,j/18),petal(a,0,j/18),.085,metal)
 for i in range(72):
  a=i*tau/72;b=(i+1)*tau/72
  face([(x,y,37.1),(x+19.6*cos(a),y+19.6*sin(a),34.89),(x+19.6*cos(b),y+19.6*sin(b),34.89)],[golden,clay,wood,clear,glass,metal][i%6])
  beam((x,y,37.1),(x+19.6*cos(a),y+19.6*sin(a),34.91),.129,white)
 for i in range(2,20,3):ring(el(x,y,i,i,72),37.1-2.21*i/19.6,.129,white)
art()

def youth():
 part('03 文化建筑/广州市第二少年宫 · 探索宝殿')
 p=ccw(way(312876745))
 prism(p,.45,27.7,clear,sil)
 for a,b in loop(p):
  for i in range(1,10):beam((*a,i*2.77),(*b,i*2.77),.113,white,4)
 for x,y,u,v in along(p+p[:1],2.41):
  beam((x,y,.45),(x,y,28),.157,white,6)
 for i in range(19):box(-305+i*7.42,1018,.23,28,27.7,28.17,metal,.019)
 box(-235,993,149,91,.15,.46,tile)
 for x,y,r,h in [(-263,985,15.5,23),(-200,970,11,15)]:
  for a,b in loop(rect(x,y,2*r,2*r)):
   top=(x,y,h)
   face([(*a,.46),(*b,.46),top],mat('407886',8))
   for i in range(14):
    beam((*seg(a,b,i/14),.46),top,.083,sil)
    beam(seg((*a,.46),top,i/14),seg((*b,.46),top,i/14),.082,metal)
 for i in range(5):box(-230,950+i*.94,20,.98,.46,.57+.12*i,sil)
 box(-230,954,20,.53,.48,3.13,titan)
 text3('广州市第二少年宫',-230,953.71,1.42,1.4,milk)
youth()

def pearl_river():
 part('07 珠江新城/珠江城大厦 · 弧面与风洞')
 x,y=center(way(295928085))
 def at(u,z,s):
  v=(17.55+4.9*(1-u*u)+2.58*sin(z*pi/100))*s
  return (x+36*u-.237*v,y+8.53*u+v,z)
 def panel(a,b,z,h,s,c):
  face([at(a,z,s),at(b,z,s),at(b,h,s),at(a,h,s)],c)
 box(x,y,63,22,.26,309,titan,.231)
 for s in [-1,1]:
  for j in range(73):
   z=j*4.24;h=z+4.24
   for i in range(-18,18):
    a=i/18;b=(i+1)/18
    tunnel=j in (23,24,49,50) and (4<=i<13 or -13<=i<-5)
    if not tunnel:
     panel(a,b,z,h,s,pane);beam(at(a,z,s),at(a,h,s),.115,metal)
    else:
     beam(at(a,z,s),at(a,h,s),.068,steel)
    beam(at(a,z,s),at(b,z,s),.28 if j in [23,25,49,51,72] else .109,sil)
   face([at(s,z,-1),at(s,h,-1),at(s,h,1),at(s,z,1)],clear)
   for t in (-1,1):beam(at(s,z,t),at(s,h,t),.41,white)
 for i in range(-18,18):
  face([at(i/18,309.52,-1),at((i+1)/18,309.52,-1),at((i+1)/18,309.52,1),at(i/18,309.52,1)],sil)
 box(x,y,51,21,309.5,312,zinc,.233)
pearl_river()