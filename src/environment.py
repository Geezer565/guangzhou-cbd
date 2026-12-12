from config import *
from PIL import Image
import moderngl as gl
c=gl.create_standalone_context(require=430)
pr=c.program(vertex_shader="""#version 430
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",fragment_shader="""#version 430
uniform float day;
in vec2 uv;out vec4 col;
"""+read('sky.glsl')+"""
void main(){
 float a=6.283185*(.5-uv.x),b=3.14159265*(.5-uv.y);
 vec3 d=vec3(cos(a)*cos(b),sin(a)*cos(b),sin(b));
 vec3 c=sky(d);col=vec4(mix(c,vec3(.217,.249,.302),smoothstep(.0,.21,-d.z)),1.);
}""")
im=Image.open(work/'cloud.jpg').convert('RGB')
tex=c.texture(im.size,3,im.tobytes());tex.repeat_y=False;tex.use(0)
t=c.simple_framebuffer((4096,2048));t.use()
v=c.vertex_array(pr,[])
for j in [0,1]:
 pr['day']=float(j);v.render(vertices=3)
 Image.frombytes('RGB',t.size,t.read(components=3)).save(work/('Sky%d.jpg'%j),quality=98,subsampling=0)

