from config import *
from flight_river import names, start
import subprocess as sp
root=work.parent
def ff(*args):
 sp.run([ffmpeg,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def chapters(title,labels,times,notes):
 p=work/(title+'.ffmeta')
 s=';FFMETADATA1\ntitle='+title+'\ncomment='+notes+'\n'
 for name,a,b in zip(labels,times,times[1:]):
  s+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(a*1000)}\nEND={round(b*1000)}\ntitle={name}\n'
 p.write_text(s,'utf8')
 return p
def finish(src,meta,result):
 ff(*src,'-i','score.wav','-i',meta,'-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters',2,'-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',root/result)
osm='地图数据 © OpenStreetMap contributors https://www.openstreetmap.org/copyright'
if __name__=='__main__':
 p=work/'concat.txt'
 p.write_text('ffconcat version 1.0\n'+''.join("file 'take%02d.mp4'\n"%j for j in range(len(names))))
 meta=chapters('珠江两岸 · 广州三维漫游',names,[start(j) for j in range(len(names)+1)],osm)
 finish(['-f','concat','-safe','0','-i',p],meta,'珠江两岸_4K.mp4')
 ff('-i',root/'珠江两岸_4K.mp4','-vf','scale=1920:1080:flags=lanczos','-c:v','h264_nvenc','-preset','p6','-tune','hq','-b:v','12M','-maxrate','18M','-bufsize','28M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',root/'珠江两岸_1080p.mp4')
