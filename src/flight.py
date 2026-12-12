import numpy as np
from math import *
# time, first pose, last pose, daylight, shadow radius, river pass
routes=[
(7,(-1560,-1750,383,-89,500,215,23.8),(-1220,-1692,438,-90,501,215,24.4),1.,2070,True),
(5,(-41,-180,494,-89,-108,450,37),(-76,-191,491,-88,-108,449,36),1.,108,True),
(6,(-63,48,419,-84,826,184,53),(-90,166,386,-86,984,207,54),1.,959,True),
(5,(-247,631,84,-305,861,22,37),(-183,666,63,-294,860,22,37),1.,275,False),
(4,(-85,720,15.7,-103,855,12,48),(-89,752,9.3,-106,872,14,50),1.,163,False),
(5,(-56.33,812,1.89,-56.3,830,2.44,48),(-55.99,818.1,2.13,-57.15,839,3.31,49),1.,49,False),
(6,(-94,1063,288,-232,1135,320,55),(-140,1012,349,-196,1138,381,54),.95,214,True),
(7,(-482,180,186,-72,1147,221,42),(-311,211,218,-82,1170,227,43),.68,964,True),
(7,(1665,100,141,-95,415,182,34.5),(1537,194,156,-95,413,197,36.5),.17,1704,True),
(8,(-91,2143,403,-86,694,213,39),(-88,2013,383,-87,720,224,42),0.,1608,True)]
assert sum(r[0] for r in routes)==60
def camera(j,t):
 secs,p,q,day,span,r=routes[j]
 f=t*.68+.32*t*t*(3-2*t)
 a=np.array(p)+(np.array(q)-np.array(p))*f
 if j in (1,6):
  anchor=np.array([-87,-109] if j==1 else [-216,1138])
  st=np.array(p[:2])-anchor;en=np.array(q[:2])-anchor
  r0=atan2(st[1],st[0]);r1=atan2(en[1],en[0]);r=r0+(r1-r0)*f
  a[:2]=anchor+np.array([cos(r),sin(r)])*(np.linalg.norm(st)*(1-f)+np.linalg.norm(en)*f)
 if j==7:day=.90-.38*f
 if j==8:day=.34-.22*f
 if j==9:day=.16*(1-f)
 return a[:3],a[3:6],a[6],day
def basis(pos,tar):
 def unit(v):return v/np.linalg.norm(v)
 v=unit(tar-pos);r=unit(np.cross(v,[0,0,1.]));u=unit(np.cross(r,v))
 return v,r,u
def start(j):return sum(i[0]for i in routes[:j])

