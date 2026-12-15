from config import *
import base64
def src():
 s=read('live.html')
 def swap(a,b):
  nonlocal s
  assert a in s,a;s=s.replace(a,b)
 def splice(a,b,v):
  nonlocal s
  s=s[:s.index(a)]+v+s[s.index(b,s.index(a)):]
 splice('const vec3 sunVec=', '`;', read('sky.glsl'))
 splice('void main(){\n vec3 v=P-eye;', '`;',read('surface.frag'))
 swap('))/4000.', '))/4800.')
 swap('N=vec3(r*norm.xy,norm.z);C=col;', '''N=vec3(r*norm.xy,norm.z);C=col;
 if(col.a==10.&&pos.z>.25&&item.w<2.8){
   P.xy+=vec2(.012,.006)*min(9.,pos.z)*item.w*(.62*sin(timer*1.9+item.x+pos.z*.51)+.31*sin(timer*3.1+pos.y*.8+item.y));
 }''')
 swap('珠江新城 · 精细版','珠江初光 · 写实精修版')
 swap('let raw=Uint8Array','''for(let [unit,key] of [[2,"weather"],[3,"atlas"]]){
  let im=new Image();im.src=document.getElementById(key).textContent;await im.decode();
  g.activeTexture(g.TEXTURE0+unit);g.bindTexture(g.TEXTURE_2D,g.createTexture());
  g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);
  if(unit===3)g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);
  g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);
  g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im)
  for(let prog of [mesh,bg]){g.useProgram(prog);g.uniform1i(loc(prog,key),unit)}
 }
 g.activeTexture(g.TEXTURE0);
 let raw=Uint8Array''')
 swap('g.uniform1f(loc(p,\'day\'),day);',"g.uniform1f(loc(p,'day'),day);g.uniform1f(loc(p,'timer'),travel);")
 swap('function tick(t){if(auto){','let travel=0;function tick(t){if(auto){travel+=Math.min(.1,(t-prev)/1000);')
 swap('g.drawArraysInstanced(g.TRIANGLES,a,n,1)','g.drawArraysInstanced(g.TRIANGLES,a,n,1)')
 swap('if(ds<3000','if(ds<1800')
 swap('if(ds<39200','if(ds<14400')
 swap('  (trees[kind]??=[]).push','''  if(ds>170000&&kind.startsWith('broad'))kind=kind==='broad'?'grove':'grove2';
  if(ds>70000&&kind==='shrub')kind='bush';
  if(!sh&&!pass&&ds<172000&&['grove','grove2','compact'].includes(kind))kind='canopy'+['grove','grove2','compact'].indexOf(kind);
  if(ds>45000&&kind.startsWith('bougain')){kind='mound';k*=.52}
  (trees[kind]??=[]).push''')
 swap('1.6,2,3590','1.56,2,3590')
 swap("if(g.checkFramebufferStatus","if(g.checkFramebufferStatus")
 swap('(.064+.015*float(i))','(.072+.018*float(i))')
 swap('1.066+.365','1.095+.365')
 swap('1.055-.30','1.062-.27')
 swap("['两岸全景',1070,-2050,688,-43,589,191,22]","['两岸全景',-1560,-1690,443,-80,536,205,22]")
 swap('id="data" type=', 'id="weather" type="text/plain">WEATHERDATA</script><script id="atlas" type="text/plain">DEPTHDATA</script><script id="data" type=')
 swap("['江上望城',1655,144,138,-100,477,164,34]","['江上望城',1650,123,138,-104,395,171,34.5]")
 swap("['树下座椅',-55.8,816,1.97,-54.3,838,2.95,54]","['树下座椅',-56.15,815.2,2.05,-56.6,838,3.75,52]")
 swap("['花城广场步道',-104,759,2.12,-112,820,10,56]", "['花城广场步道',-94,752,2.12,-91,835,12,51]")
 return s
def asset(file):return 'data:image/'+('png' if file.endswith('png')else 'jpeg')+';base64,'+base64.b64encode((work/file).read_bytes()).decode()
if __name__=='__main__':
 s=src().replace('WEATHERDATA',asset('cloud.jpg')).replace('DEPTHDATA',asset('depth.png')).replace('DATAJSON',read(work/'data.json')).replace('DATAHERE',read(work/'buffer.txt'))
 Path('../index.html').write_text(s,'utf8')

