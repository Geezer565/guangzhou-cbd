from config import *
from flight import *
from review import grab
import subprocess as sp,shutil
from PIL import Image
def ff(*args):
 return sp.run([ffmpeg,'-loglevel','error','-y',*map(str,args)],check=True)
names=['三塔同框', '广州艺术博物院', '赤岗塔与广州塔', '海心桥', '桥上花径', '海心沙亚运公园', '音乐喷泉', '花城广场', '猎德大桥', '江上暮色', '中轴望塔']
meta=';FFMETADATA1\ntitle=珠江初光 · 广州珠江新城\ncomment=三维城市景观，原创配乐。地图数据 © OpenStreetMap contributors · https://www.openstreetmap.org/copyright\n'
for j,n in enumerate(names):meta+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={start(j)*1000}\nEND={start(j+1)*1000}\ntitle={n}\n'
(work/'chapter.txt').write_text(meta,encoding='utf8')
(work/'list.ffconcat').write_text('ffconcat version 1.0\n'+''.join("file 'take%02d.mp4'\n"%j for j in range(len(routes))),encoding='utf8')
file=work.parent/'珠江初光_广州航拍_4K.mp4'
light=Path('../珠江初光_广州航拍_1080p.mp4')
ff('-f','concat','-safe','0','-i',work/'list.ffconcat','-i','score.wav','-f','ffmetadata','-i',work/'chapter.txt','-map','0:v','-map','1:a','-map_metadata','2','-map_chapters','2','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',file)
ff('-i',file,'-map','0:v','-map','0:a','-vf','scale=1920:1080:flags=lanczos','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-b:v','10M','-maxrate','13M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',work/'finalHD.mp4')
if shutil.disk_usage('..').free> (work/'finalHD.mp4').stat().st_size+56_000_000:shutil.copyfile(work/'finalHD.mp4',light)
else:light=work/'finalHD.mp4'
print(file,file.stat().st_size,light,light.stat().st_size,flush=True)
for f in [file,light]:
 r=sp.run([ffmpeg,'-hide_banner','-i',str(f)],stderr=sp.PIPE,encoding='utf8',errors='replace').stderr
 print('\n'.join(i for i in r.splitlines() if any(s in i for s in ['Duration:','Video:','Audio:'])))
wall=Image.new('RGB',(1440,5*270))
for n,t in enumerate([2.8,8.5,13.7,17.4,21.21,24.2,29.55,35.9,42.3,48.55,54.1,58.3,59.90]):
 grab(light,t,work/'frame.jpg',480)
 wall.paste(Image.open(work/'frame.jpg'),((n%3)*480,n//3*270))
wall.crop((0,0,1440,1350)).save(work/'finalsheet.jpg',quality=94)
grab(file,55.4,'../珠江初光_封面.jpg',2160)

