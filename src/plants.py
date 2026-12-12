class Garden:
 def mat(self,n,v,*q):return mat(v[1:],10 if '叶'in n else 12)
 def face(self,p,c):face(p,c)
 def mesh(self,v,f,c):
  for t in f:face([v[i]for i in t],c)
 def cyl(self,a,b,r,c,n=6,r2=None):beam(a,b,r,c,n)
 def ball(self,p,d,c,n=6):oval(*p,*d,c,n,3)
g=Garden()
for k,kind,seed,lod in [('broad','tree',4,1),('broad2','tree',7,1),('flower','flower',10,2),('palm','palm',4,0),('kapok','flower',3,1),('shrub','bush',2,1),('detail','tree',9,0),('blossom','flower',8,0),('bush','bush',4,2)]:
 part('@/'+k)
 forest.build(g,kind,seed,lod)
for k in ['grove','grove2','compact']:
 part('@/'+k)
 beam((0,0,0),(.28,.1,6),.26,wood)
 for i in range(6):
  a=i*2.4;x=2*cos(a);y=2*sin(a);z=5+i*.64
  beam((0,0,2.5),(x,y,z),.135,wood,4)
  p=el(x,y,U(2.34,3.1),U(2.23,3.36),7,a)
  for u,v in loop(p):
   face([(*v,z),(*u,z),(x,y,z-2.18)],pick([mat('285533',10),mat('356840',10)]))
   face([(*u,z),(*v,z),(x+.36,y,z+2.54)],pick([mat('4b7638',10),mat('789944',10),mat('537d44',10)]))
for j,k in enumerate(['car','car2','car3']):
 part('@/'+k)
 col=[white,dark,mat('973d31',8)][j]
 prism(bevel(0,0,4.63,1.88,.32,3),.24,.91,col)
 wall(lift(bevel(-.12,0,3.2,1.81,.34,3),.91),lift(bevel(-.32,0,2.02,1.52,.24,3),1.49),blue)
 prism(bevel(-.32,0,2.02,1.52,.24,3),1.49,1.55,col)
 for t in (-1,1):
  beam((-.25,.9*t,.85),(-.25,.76*t,1.5),.06,titan)
  for s in (-1,1):
   x=1.4*s;y=t*.84
   beam((x,y-.153,.34),(x,y+.153,.34),.334,dark,10)
   beam((x,y,t*.0+.34),(x,y+t*.162,.34),.21,metal,9)
   box(2.292*s,t*.58,.063,.45,.55,.72,milk if s>0 else pink)

part('@/petals')
for i in range(88):
 a=U(-.77,.77);b=U(-.64,.64);h=U(.25,.54)
 beam((a,b,-.03),(a,b,h),.007,green,3)
 for k in range(10):
  t=U(0,6.28);z=h*U(.15,.84);r=U(.081,.171)
  u=cos(t)*r;v=sin(t)*r
  face([(a,b,z),(a+u*.58+v*.34,b+v*.58-u*.34,z+.047),(a+u,b+v,z+.079),(a+u*.59-v*.34,b+v*.59+u*.34,z+.048)],pick([mat('467727',10),mat('648b36',10),mat('395823',10)]))
 c=pick([mat('ec5984'),mat('f47a91'),mat('e72d6c'),mat('ffcf70')])
 for k in range(6):
  t=k*tau/6;u=cos(t)*.063;v=sin(t)*.063
  face([(a,b,h),(a+u*.75+v*.46,b+v*.75-u*.46,h+.023),(a+u,b+v,h+.032),(a+u*.75-v*.46,b+v*.75+u*.46,h+.023)],c)
 disc(a,b,.015,.015,h,h+.02,mat('ffd563'),5)

