"""Use the original outlines to keep the planted setbacks off the mapped streets."""
def neighborhood():
 from PIL import Image,ImageDraw
 rng=random.Random(1576);u=rng.uniform;ch=rng.choice
 trees=['grove','compact','grove2','grove','grove2','compact','grove2','flower']
 mask=Image.new('L',(3800,3600),0);draw=ImageDraw.Draw(mask)
 def px(x,y):return round(x+1900),round(y+1270)
 def poly(p):return [px(x,y) for x,y in p]
 def inside(x,y):return abs(x)<1830 and -1220<y<2222 and mask.getpixel(px(x,y))==0
 def stop(x,y,r):
  a,b=px(x,y);draw.ellipse((a-r,b-r,a+r,b+r),fill=255)
 blocks=[]
 for i,(p,t) in ways.items():
  if t.get('tunnel') or num(t.get('layer'))<0 or t.get('location')=='underground':continue
  if ('building' in t or 'building:part'in t) and len(p)>2 and p[0]==p[-1]:
   draw.polygon(poly(p),fill=255);draw.line(poly(p),fill=255,width=6)
   x,y=center(p)
   if abs(x)<1780 and (-1190<y<-90 or 660<y<2130) and int(i) not in special:blocks.append((x,y,p))
  elif 'highway'in t and len(p)>1:
   w=7 if t['highway'] in ('footway','path','steps','pedestrian','cycleway') else max(13,int(num(t.get('lanes'))*3.6+7))
   draw.line(poly(p),fill=255,width=w)
 for x0,x1,y0,y1 in [(-223,203,-795,-74),(-412,240,645,1070),(-166,0,1020,2150),(-342,-46,-740,-560),(-745,-451,-90,355)]:
  draw.rectangle([px(x0,y0),px(x1,y1)],fill=255)
 for k,x,y,z,r,a in instances:
  if not k.startswith('car') and r>.37:stop(x,y,5)
 part('05 公园/两岸街坊 · 宅间绿地与树池')
 curb=mat('96938d');grass=mat('48724c',10);rock=mat('86887f')
 n=0
 for x0,y0,p in blocks:
  if abs(x0)>1380 and rng.random()<.64:continue
  q=ccw(p)
  for a,b in loop(q):
   L=dist(a,b)
   if L<18 or rng.random()<.34:continue
   r=atan2(b[1]-a[1],b[0]-a[0]);dx=cos(r);dy=sin(r)
   gap=u(6.6,11.9)
   for j in range(7,int(L)-4,11):
    x=a[0]+dx*j+dy*gap;y=a[1]+dy*j-dx*gap
    if not inside(x,y):continue
    w=u(7,10);d=u(3.6,5.8)
    if not all(inside(i,k) for i,k in rect(x,y,w,d,r)):continue
    box(x,y,w,d,.01,.21,curb,r,grass)
    plant(ch(trees),x,y,.21,u(.67,1.27),u(0,tau))
    for s in [-1,1]:plant('mound',x+s*dx*w*.33,y+s*dy*w*.33,.22,u(.9,1.66),r)
    stop(x,y,6);n+=1
  if n>1730:break
 # Infill larger parcels of bare flat terrain between southern apartment buildings.
 for j in range(4700):
  x=u(-1130,1090);y=u(-1170,-101)
  if not inside(x,y) or not all(inside(i,k) for i,k in el(x,y,6,6,7)):continue
  disc(x,y,u(5.4,7.74),u(4.9,6.1),.017,u(.064,.123),grass,12)
  for k in range(3):plant(ch(trees),x+u(-4,4),y+u(-3,3),.113,u(.73,1.44),u(0,tau))
  stop(x,y,9)
 # Streetside edges at tower bases. Work with the built roof Z, not guessed levels.
 part('08 两岸街区/住宅阳台、百叶和屋顶机房')
 charcoal=mat('46525b',8);light=mat('bdbcb5');grille=mat('727a78',8)
 count=0
 for p,x,y,w,d,h in roofplots:
  if h<18 or h>155 or max(w,d)>96 or min(w,d)<17 or abs(x)>1170 or y>1880 or (abs(x+84)<92 and y>580):continue
  if y>650 and h>78:continue
  if not (-1170<y<-50 or 690<y<1800):continue
  a,b=max(loop(p),key=lambda q:dist(*q))
  L=dist(a,b)
  if L<17:continue
  r=atan2(b[1]-a[1],b[0]-a[0]);dx,dy=cos(r),sin(r)
  def loc(l,t):return a[0]+dx*l+dy*t,a[1]+dy*l-dx*t
  if L>24:
   for l in [4.4,L-4.4]:
    box(*loc(l,0),2.34,.71,.13,h+.37,charcoal,r)
    for i in range(3,round(h),3):box(*loc(l,.38),2.5,.51,i,i+.27,light,r)
  for i in range(2):
   l=L*(.27+i*.46)
   if h<39:continue
   box(*loc(l,-5.3),5.6,4.5,h,h+2.96,grille,r)
   for k in [-1,1]:
    q=loc(l+k*1.29,-5.3)
    disc(*q,1.06,1.06,h+2.94,h+3.19,charcoal,10)
    disc(*q,.49,.49,h+3.19,h+3.22,stone,9)
  if h>36:
   for k in [0,1]:beam((*loc(L*.5+k*2.4,-3),h),(*loc(L*.5+k*2.4,-3),h+u(3.7,7)),.069,metal)
  count+=1
 print('Garden plots and residential facades',n,count)
neighborhood()