part('02 东西双塔/广州国际金融中心 · 三角弧面')
x,y=-216,1138
# smooth subdivided perimeter
def west(k,h,offset=0):
 a=tau*k/120;d=(33.42+3.5*cos(3*a-1.95)+.48*cos(6*a-3.9))*(1+.086*sin(h/440*pi)-.174*(h/440)**2)+offset
 return x+d*cos(a),y+d*sin(a),h
for i in range(16):
 z=i*27
 wall([west(k,z)for k in range(120)],[west(k,z+27)for k in range(120)],mat('193b52',7))
 for k in range(120):beam(west(k,z,.078),west(k,z+27,.078),.057,steel,4)
 for j in range((8 if i>=11 else 6)):
  h=z+j*27/(8 if i>=11 else 6)
  rib([west(k,h,.14)[:2]for k in range(120)],h,.59 if i<11 else .42,mat('264456',8))
  if j==0 and i in (4,8,11,15):rib([west(k,h,.18)[:2]for k in range(120)],h+.83,.51,gold)
part('02 东西双塔/西塔菱形钢架 · 塔冠')
for i in range(16):
 for j in range((i%2)*4,120,8):
  for s in [-1,1]:rail([west(j+s*m,i*27+m*6.75,.32)for m in range(5)],.58-.21*i/16,mat('517484',8),6)
p=[west(k,432)[:2]for k in range(120)]
prism(p,432,439.8,blue,roof)
for i,(a,b)in enumerate(p):beam((a,b,432),(a,b,440.2),.142,lamp if i%40<13 else metal)
ring(p,440,.19,metal)
disc(x,y,16,16,439.8,440.2,dark,60);ring(el(x,y,14,14,60),440.24,.29,white)
text3('H',x,y-4,440.3,11,white,flat=True)
text3('IFC',x-1,y-28.2,431,7.5,lamp)
for r in (38,42,46):ring(el(x,y,r,r,90),.48,.175,walk)
part('02 东西双塔/广州东塔 · 陶板竖肋与退台')
def east(x,y,w,d,l,h,tilt,stage):
 p=bevel(x,y,w,d,5.4,11)
 def top(a,b):return h-tilt*((a-x)/w+.5)
 wall(lift(p,l),[(a,b,top(a,b))for a,b in p],mat('476b80',7))
 for i,(a,b) in enumerate(loop(p)):
  n=max(1,round(dist(a,b)/1.6))
  for k in range(n):
   u,v=seg(a,b,k/n);z=top(u,v)
   du,dv=b[0]-a[0],b[1]-a[1];r=atan2(dv,du)
   box(u+.135*sin(r),v-.135*cos(r),.225,.54,l,z,white,r)
   if i in [0,12,24,36] and k==0:beam((u,v,l),(u,v,z),.37,milk,6)
  for t in (0,.43,1.31):
   beam((*a,top(*a)-t),(*b,top(*b)-t),.186,metal if t else milk,6)
 for j in range(1,round((h-l)/4.46)):
  z=l+4.46*j
  if z>h-tilt-.7:break
  rib(scale(p,x,y,1.0018),z,.54,steel if j%11 else golden)
  if j%11==0:rib(scale(p,x,y,1.004),z-.75,.28,gold)
 cap(p,h-tilt-.23,roof)
 for k in range(5):
  box(x-8+k*4.2,y,3.7,12,h-tilt-.18,h-tilt+.3,steel)
  for j in range(3):disc(x-8+k*4.2,y+j*3.9-4,1.48,1.48,h-tilt+.3,h-tilt+.5,dark,12)
for k,args in enumerate([(58,1130,65,64,0,268,5),(60.5,1132.5,60,59,262,373,6),(57,1135.5,53,53,366,475,8),(52.4,1139,43.8,46,466,530,19)]):
 east(*args,k)
part('02 东西双塔/东塔入口 · 裙楼和外廊')
for j in range(6):
 p=bevel(79,1151,126-j*3,132-j*2,14)
 prism(p,j*4.95,(j+1)*4.95,blue,walk)
 ring(p,(j+1)*4.95,.46,white)
 for a,b,c,d in along(p+p[:1],3.25):beam((a,b,j*4.95),(a,b,(j+1)*4.95),.108,golden)
for j in range(2):
 box(63,1078-j*2,81,18,5+j,5.43+j,metal)
for u in range(28,105,10):beam((u,1073,0),(u,1073,6.2),.26,golden)
text3('K11',81,1085.9,12,9,lamp)

