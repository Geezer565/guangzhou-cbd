from delivery import *
from refs import times
from PIL import Image,ImageDraw,ImageFont
import numpy as np,sys
url='https://commons.wikimedia.org/wiki/File:广州印象_2020_4k_timelapse_dronelapse.webm'
lic='https://creativecommons.org/licenses/by/3.0/'
credit='《广州印象 2020 4k timelapse dronelapse》 by ping xiao · Wikimedia Commons · CC BY 3.0'
edits='取用七段实拍，剪辑、缩放、变速，与三维渲染并排合成，另配音乐。'
notes=credit+' '+url+' '+lic+' '+edits+' '+osm
data=[
 ('珠江两岸','沿江东望','从左到右，依次是西塔、东塔和广州塔。模型中还能看到横跨江面的海心桥。','江面'),
 ('广州塔与珠江新城','从海珠向北','广州塔居中，东西双塔分列两侧。留意塔腰最窄处和后方楼顶的相对高度。','广州塔'),
 ('广东省博物馆','广场西侧向东','对照外墙上凹凸的方格。实拍里馆前是开阔的集散空间，模型里的树木更密。','省博物馆'),
 ('海心沙与广州大剧院','越过省博屋顶向西','从省博屋顶往远处看，海心沙看台在左，大剧院在右，两者之间隔着一条水道。','海心沙'),
 ('花城广场中轴线','沿中轴向南','顺着双塔之间的空隙看向广州塔。两侧近处的楼群，在模型里留出了更宽的视野。','中轴线'),
 ('珠江新城东西双塔','从江上向北','左侧西塔的轮廓圆润，右侧东塔逐级收窄。实拍中，广场和裙楼的灯光更亮。','东西双塔'),
 ('广州塔夜色','从海珠回望','看塔身灯光沿着钢结构变化。实拍中，街道的暖光一直延伸到江边。','夜色')]
W,H=2560,1440
ink='#f4efe5';gold='#edc38b';jade='#8dd5cb';dim='#adc0c7';rule='#405360'
def design(j):
 y,x=np.ogrid[0:H,0:W]
 grad=np.clip(.94-.65*y/H-.5*x/W,0,1)
 canvas=Image.fromarray(np.uint8(np.array([10,18,27])+grad[:,:,None]*[11,21,24]))
 p=ImageDraw.Draw(canvas)
 def txt(x,y,t,z,c=ink,f='msyh.ttc',a='lm'):
  p.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/'+f,z),fill=c,anchor=a)
 def line(x,y,x2,y2,c=rule,w=2):p.line((x,y,x2,y2),fill=c,width=w)
 def mark(x,y):
  def path(pts):p.line([(x+a,y+b)for a,b in pts],fill=gold,width=3,joint='curve')
  path([(0,0),(20,0),(20,-58),(31,-64),(43,-58),(43,0),(56,0),(56,-76),(70,-81),(78,-81),(78,-36),(83,-36),(83,0),(98,0)])
  for s in [1,-1]:path([(113+int(s*(7+.002*(k-44)**2)),k-95)for k in range(96)])
  path([(113,-124),(113,-95)]);path([(102,-95),(124,-95)]);path([(127,0),(147,0)])
  path([(0,11),(147,11)])
 if j==7:
  mark(164,299)
  txt(164,438,'珠江两岸   /   影像来源',78,ink,'simsun.ttc')
  line(164,545,2396,545)
  txt(164,638,'实拍影像',35,gold)
  txt(515,638,'《广州印象 2020 4k timelapse dronelapse》   ·   ping xiao',43)
  txt(526,730,url,33,dim)
  txt(526,811,'CC BY 3.0     '+lic,34,dim)
  txt(526,904,edits,34)
  line(164,1015,2396,1015)
  txt(164,1110,'三维场景',35,jade)
  txt(526,1110,'珠江初光  ·  广州珠江新城写实精修版',42)
  txt(526,1201,osm,33,dim)
 else:
  title,angle,caption,short=data[j]
  txt(60,69,'珠 江 两 岸',32,gold,'msyhbd.ttc')
  txt(301,70,'G U A N G Z H O U     /     P E A R L   R I V E R',25,dim,'arial.ttf')
  txt(57,181,title,83,ink,'simsun.ttc')
  x=115+83*len(title)
  line(x,161,x,204,'#667477')
  txt(x+55,184,angle,39,dim)
  mark(2351,202)
  for k,(at,label,origin,c) in enumerate([(32,'实拍','《广州印象》  ·  2020',gold),(1280,'三维复原','近似机位',jade)]):
   left=at+16*k
   line(left+18,298,left+75,298,c,5)
   txt(left+97,296,label,39,c,'msyhbd.ttc')
   txt(left+1227,297,origin,32,dim,a='rm')
  txt(61,1156,'%02d'%(j+1),60,gold,'arial.ttf')
  txt(151,1163,'/  07',33,dim,'arial.ttf')
  line(282,1125,282,1185)
  txt(348,1156,caption,42)
  for n,v in enumerate(data):
   a=60+351*n
   line(a,1284,a+334,1284,gold if j==n else rule,5 if j==n else 2)
   txt(a,1345,'0'+str(n+1),26,gold if j==n else dim,'arial.ttf')
   txt(a+58,1342,v[3],33,ink if j==n else dim)
 out=work/f'frame{j}.png'
 canvas.save(out)
 return out
def build(j):
 path=design(j)
 dest=work/f'side{j}.mp4'
 enc=['-an','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','h264_nvenc','-preset','p5','-tune','hq','-b:v','22M','-g','48','-maxrate','34M','-bufsize','50M',dest]
 inp=['-loop','1','-framerate','24','-i',path]
 if j<7:
  fc='[0:v]scale=out_color_matrix=bt709,format=yuv420p[bg];[bg][1:v]overlay=32:346:shortest=1[tmp];[tmp][2:v]overlay=1296:346:shortest=1[out]'
  ff(*inp,'-i',work/f'real_{j}.mp4','-i',work/f'model_{j}.mp4','-filter_complex',fc,'-map','[out]','-frames:v',192,*enc)
 else:ff(*inp,'-vf','scale=out_color_matrix=bt709,format=yuv420p,fade=t=out:st=3.5:d=0.5','-frames:v',96,*enc)
 print('assembled',j,flush=True)
if __name__=='__main__':
 for j in (list(map(int,sys.argv[1:])) or range(8)):build(j)
 if all((work/f'side{j}.mp4').is_file() for j in range(8)):
  ls=work/'sides.txt'
  ls.write_text('ffconcat version 1.0\n'+''.join("file 'side%d.mp4'\n"%j for j in range(8)))
  meta=chapters('珠江两岸 · 实拍与三维复原',[r[0]for r in data]+['影像来源'],[*range(0,57,8),60],notes)
  finish(['-f','concat','-safe','0','-i',ls],meta,'双镜广州_实拍与三维对比.mp4')
  info=['双镜广州  /  珠江两岸','',credit,url,lic,edits,osm,'','左为实拍延时摄影，右为珠江初光·写实精修版的独立渲染。按画面估算机位与视角，未标定相机参数。两者的年代、天气、照明及人流不同。','','成片起点    原片秒数    地点与朝向']
  for i,((a,b),r) in enumerate(zip(times,data)):info.append(f'00:{i*8:02d}    {a:5.2f} – {b:6.2f}    {r[0]} · {r[1]}')
  (root/'实拍出处与对照时间表.txt').write_text('\n'.join(info),'utf-8-sig')
