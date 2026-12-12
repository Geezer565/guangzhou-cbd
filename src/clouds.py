from config import *
import numpy as np,moderngl as gl
from PIL import Image
ctx=gl.create_standalone_context(require=430)
pr=ctx.program(vertex_shader="""#version 430
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",fragment_shader="""#version 430
uniform sampler3D field;
out vec4 color;
in vec2 uv;
float n(vec3 p){return textureLod(field,p/128.,0.).x-.5;}
float fb(vec3 q){
 return n(q)*.51+n(q*2.07+4.2)*.26+n(q*4.24+1.25)*.13+n(q*8.43+2.13)*.069+n(q*16.25)*.037;
}
float density(vec3 wp){
 vec3 p=wp*vec3(1.38,1.05,1.5)+vec3(2.1,3.1,21.);
 float h=(wp.z-1.)/.42;
 vec3 v=vec3(0.,0.,wp.z);
 float m=fb(p*.44-v*.39)+.067;
 float edge=abs(h-.4)*1.92;
 float vapor=m*1.09+.58*fb(p*2.6-v*1.8)+.17*fb(p*9.64)-.138-.14*edge*edge;
 return max(vapor,0.)*smoothstep(.0,.17,h)*(1.-smoothstep(.6,1.,h));
}
void main(){
 float lon=6.283185*(uv.x-.5),lat=1.570796*uv.y;
 vec3 ray=vec3(cos(lon)*cos(lat),sin(lon)*cos(lat),max(.013,sin(lat)));
 vec3 s=normalize(vec3(.818,-.462,.38));
 float tau=1.,light=0.;
 float ds=.42/(46.*ray.z);
 vec3 start=ray/ray.z;
 for(int j=0;j<46;j++){
  vec3 p=start+ray*(float(j)+.5)*ds;
  float r=density(p);
  if(r<=.0002)continue;
  float absorb=exp(-r*ds*47.);
  float shade=.44*density(p+s*.032)+.29*density(p+s*.088)+.21*density(p+s*.165)+.14*density(p+s*.27);
  float l=exp(-shade*10.9)*.79+.21*clamp((p.z-1.)*2.45,0.,1.);
  light+=tau*(1.-absorb)*l;tau*=absorb;
  if(tau<.005)break;
 }
 vec3 a=start*vec3(1.5,4.4,.8)+vec3(41,25,7);
 float cirrus=smoothstep(-.06,.31,fb(a+fb(a*.6)*1.75)+.12*n(a*7.52));
 color=vec4(1.-tau,light,cirrus,1.);
}""")
np.random.seed(57)
vol=ctx.texture3d((128,128,128),1,np.random.randint(0,256,128**3,dtype='u1').tobytes())
vol.use(0)
w,h=4096,1024
t=ctx.simple_framebuffer((w,h));t.use();v=ctx.vertex_array(pr,[])
for k in range(32):
 ctx.scissor=(0,k*32,w,32);v.render(vertices=3);ctx.finish()
img=Image.frombytes('RGB',(w,h),t.read(components=3))
img.save(work/'cloud.jpg',quality=98,subsampling=0)
img.resize((1080,270)).save(work/'cloudmap.jpg',quality=93)

