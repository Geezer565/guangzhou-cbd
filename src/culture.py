part('03 文化建筑/广州大剧院 · 三角网壳')
for x,y,w,depth,h,r in [(-325,869,68,58,45,-.4),(-233,854,38,32,28,.34)]:
 disc(x,y,w+12,depth+16,.1,1.05,walk,48)
 for j in range(8):disc(x,y,w+6-j*.51,depth+9-j*.44,1,1.15+j*.15,tile,48)
 def point(i,k):
  t=i*tau/12+r;rad=[.74,1,.82,.56,.18][k]*(1+.12*sin(t*3+.4)+.078*cos(t*2.))
  return (x+w*cos(t+.083*k)*rad-k*2,y+depth*sin(t+.083*k)*rad+1.7*k,2.1+h*([.0,.29,.61,.83,.965][k]+[0,.082,.118,.08,.032][k]*sin(t*2+k*.6)))
 def tri(a,b,c,col,n):
  def uv(i,j):return tuple(u+(v-u)*i/n+(w-u)*j/n for u,v,w in zip(a,b,c))
  face([a,b,c],col)
  for i in range(n):
   for p,q in [(uv(i,0),uv(i,n-i)),(uv(0,i),uv(n-i,i)),(uv(i,0),uv(0,i))]:
    beam(p,q,.084,metal if col==blue else zinc,4)
 for i in range(12):
  for k in range(4):
   a,b=point(i,k),point(i+1,k);c,d=point(i+1,k+1),point(i,k+1)
   for m,Q in enumerate([(a,b,d),(d,b,c)]):
    color=blue if k==0 or (k==1 and (i%4!=1 or not m))or(k==2 and i%5==3 and not m)else pick([stone,sil,mat('a3a7aa')]) if h>32 else white
    tri(*Q,color,6)
   beam(d,b,.112,white);beam(a,b,.135,milk if k==1 else metal)
  face([point(i,4),point(i+1,4),(x-8,y+8,h+2)],stone if h>32 else white)
part('03 文化建筑/广东省博物馆 · 雕花外墙与红色深窗')
box(145,821,82,81,0,11,blue)
for j in range(9):box(145,821,112+j*.15,112+j*.15,10+j*.34,10.34+j*.34,titan)
box(145,821,105,105,13,43,titan,0,zinc)
for i in range(4):
 a=i*pi/2
 def panel(u,v,w,d,z,h,c):
  box(145+v*cos(a)-u*sin(a),821+u*cos(a)+v*sin(a),d,w,z,z+h,c,a)
 for k in range(36):
  u=(k-17.5)*3.1
  for j in range(10):
   z=13+j*3
   hole=(((k//3+2*j)%10==1 or (k+2*j)%13<2 or (i+k//2-j)%13==0) and 1<k<34 and j!=9)
   if hole:
    panel(u,52.8,3.1,.38,z,3,pick([clay,mat('98261c'),blue]))
    for s in [-1,1]:panel(u+1.46*s,54,.15,2.24,z,3,clay)
    panel(u,54,3.09,2.4,z,.16,clay)
   else:
    panel(u,55.2,3.065,1.37,z,2.963,pick([mat('3e4957'),mat('51545b'),mat('434950')]))
    if R.random()<.44:panel(u-.69,55.93,.24,.12,z+.42,1.74,steel)
 for j in range(10):panel(0,56,112,.18,13+j*3,.06,titan)
for j in range(12):box(145,753+j*.44,61,1,0,.45+.19*j,tile)
text3('广东省博物馆',145,764.69,37.4,3.65,milk)
part('03 文化建筑/广州图书馆 · 两叠错落书页')
prism(way(240896441),0,6.9,blue)
box(60,984,125,19,6.8,40,clear,-.06)
for s in (-1,1):
 for j in range(9 if s==1 else 7):
  z=6.94+j*4.35
  p=ccw([(5-j*1.27,986+6*s),(55,985+3*s),(125+j*.68,975+5*s),(121,975+s*(34+j*.4)),(61,985+s*39),(8-j*.56,986+33*s)])
  prism(p,z,z+4.34,blue)
  q=scale(p,60,985+s*19,1.029)
  prism(q,z+2.58,z+4.37,white)
  for k,(a,b,u,v) in enumerate(along(q+q[:1],2.36)):
   box(a,b,2.29,.62,z+2.08+U(-.59,.56),z+4.24,white if k%4 else sil,atan2(v,u)+.08)
   beam((a,b,z),(a,b,z+2.9),.072,metal,4)
  ring(q,z+1.96,.086,milk)
for j in range(7):box(-17-j*.5,984,10,46+j*.9,0,1.64-j*.18,walk)
text3('广州图书馆',-5.4,1006,31.6,3.15,dark,-pi/2)


