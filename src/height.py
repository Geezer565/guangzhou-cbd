from config import *
import moderngl as gl,numpy as np,json,pickle
from PIL import Image
c=gl.create_standalone_context(require=430)
p=c.program(vertex_shader="""#version 430
in vec3 pos;
void main(){ gl_Position=vec4((pos.xy-vec2(0.,640.))/2048.,.96-pos.z/328.,1.);}
""",fragment_shader="""#version 430
out float val;
void main(){val=(.98-gl_FragCoord.z)*1.08;}""")
w=4096
z=c.depth_renderbuffer((w,w))
t=c.texture((w,w),1,dtype='f4')
f=c.framebuffer([t],z);f.use();f.clear(depth=1);c.enable(gl.DEPTH_TEST)
data=json.loads((work/'data.json').read_text())[0]
buf=c.buffer((work/'raw.bin').read_bytes())
vao=c.vertex_array(p,[(buf,'3f 8x','pos')])
for k,(a,n,*v) in data.items():
 if k.startswith(('01','02','03','07','08','09','05 公园/海心沙','06 ','15 ')):vao.render(vertices=n,first=a)
h=np.frombuffer(t.read(),dtype=np.float32).reshape(w,w).copy()*656/1.08
from PIL import ImageDraw,ImageFilter
ins=pickle.load(open(work/'inst.dat','rb'))
plants=Image.new("L",(w,w));d=ImageDraw.Draw(plants)
for k,x,y,zz,r,angle in ins:
 if k.startswith('car')or r<.23:continue
 u=x+2048;v=y+1408;m=r*4.4
 d.ellipse((u-m,v-m,u+m,v+m),fill=172)
h8=np.clip(np.sqrt(h.clip(min=0.)/640.)*255,0,255).astype('u1')
shade=Image.fromarray(np.minimum(255,h*14.).astype('u1'))
def blur(i,n):return np.array(i.filter(ImageFilter.GaussianBlur(n)),'f')
occ=.47*blur(shade,4)+.35*blur(shade,17)+.18*blur(shade,44)+.94*blur(plants,2.5)
im=Image.merge('RGB',(Image.fromarray(h8),Image.fromarray(np.minimum(255,occ).astype('u1')),plants))
im.save(work/'depth.png',compress_level=4)
print((work/'depth.png').stat().st_size)

