def mall():
 part('03 文化建筑/广州塔广场 · 双中庭与市民平台')
 sand=mat('cabaa6',9);bronze=mat('a18263',8);lightstone=mat('ede5d2')
 instances[:]=[(k,x,y,z,r,a) for k,x,y,z,r,a in instances if not (-181<x<-24 and -509<y<-227)]
 x=-98
 def podium(y,j):
  def at(a,f,z):
   c,s=cos(a),sin(a)
   woodline=(1+.149*cos(3*a+.7*j)+.056*sin(4*a))
   lens=(36*woodline*c+7*sin(j*3),45*woodline*s)
   w=1/(abs(c)**6+abs(s)**6)**(1/6)
   return x+lens[0]*(1-f)+f*w*c*(76+j*10),y+lens[1]*(1-f)+f*w*s*68,z
  n=120
  for i in range(n):
   a=tau*i/n;b=tau*(i+1)/n
   for f,t,l,h,c in [(.018,.018,.56,6.48,clear),(-.056,.018,6.54,6.48,white),(-.056,-.056,6.48,7.25,lightstone),(-.056,1,7.25,7.25,sand),(1,1,6.42,7.25,white),(.975,.975,.14,6.42,glass),(1,.975,6.42,6.42,white),(.94,1,7.25,7.31,green),(.72,.94,7.29,7.29,mat('537044',10))]:
    face([at(a,f,l),at(b,f,l),at(b,t,h),at(a,t,h)],c)
   face([at(a,.05,.59),at(b,.05,.59),(x,y,.59)],tile)
   for f,z in [(0,7.35),(.35,7.29),(.993,7.33),(-.05,8.38),(-.05,7.73),(-.05,6.56)]:
    beam(at(a,f,z),at(b,f,z),.066 if z>7.5 else .089,milk if z<7.21 else bronze)
   for f in [.017,.976]:beam(at(a,f,.28),at(a,f,6.58),.14,metal,6)
   beam(at(a,-.05,7.25),at(a,-.05,8.38),.048,steel)
   if i%3==0 and abs(c)>.47:
    plant('compact',*at(a,.84,7.27),.49+.15*cos(a*6),a)
    plant('shrub',*at(a,.78,7.27),.17,a)
   if i%5==0:
    lampstand(*at(a,.43,7.29),3.64)
    if abs(c)>.52:bench(*at(a,.62,7.32),a+pi/2)
   if not j:
    def net(a,t):
     b=at(a,.067,14.5+3.8*cos(3*a))
     return seg((x,y,10.9),b,t)
    if i%4==0:
     beam(at(a,.067,7.26),net(a,1),.152,white,6)
     beam(net(a,.04),net(a,1),.043,sil)
    for k in range(1,13):
     t=k/12
     beam(net(a,t),net(b,t),.088 if k==12 else .029,white)
    if i%5 in (0,3):
     face([net(a,.09),net(b,.09),net(b,1),net(a,1)],mat('afc4c8',8))
   elif i%4==0:
    plant('shrub',*at(a,-.18,.62),.154,a)
  if j:disc(x,y,16,22,.58,.68,mat('328291',11),70)
  for k in range(32):
   box(x,y+(1 if j else -1)*(84-k*.52),22,.56,0,.53+.212*k,sil)
 podium(-432,0);podium(-296,1)
 box(x,-364,108,8,.35,7.27,glass,0,tile)
 for s in (-1,1):
  for j in range(20):
   a=x+s*(80+3*sin(j*.5)+j*.46);b=-495+j*13.4
   plant('broad2',a,b,.43,.66+.22*cos(j*4),0)
   if j%2:lampstand(a+2*s,b,.4,4.23)
 text3('广州塔广场',-62,-498.93,3.75,2.46,milk)
mall()