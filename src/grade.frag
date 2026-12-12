#version 430
in vec2 uv;out vec4 color;
uniform sampler2D sourceTex,depthTex,words;
uniform vec2 invSize;
uniform float nearZ,day,fade,caption,renderWeight;
float depthAt(vec2 p){float z=textureLod(depthTex,p,0.).r;return nearZ/(1.+nearZ/14600.-z);}
float luma(vec3 a){return dot(a,vec3(.299,.587,.114));}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y);
 vec3 c=textureLod(sourceTex,p,0.).rgb;
 vec3 n=textureLod(sourceTex,p+vec2(0.,invSize.y),0.).rgb;
 vec3 s=textureLod(sourceTex,p-vec2(0.,invSize.y),0.).rgb;
 vec3 w=textureLod(sourceTex,p-vec2(invSize.x,0.),0.).rgb;
 vec3 e=textureLod(sourceTex,p+vec2(invSize.x,0.),0.).rgb;
 float a=luma(n),b=luma(s),f=luma(w),g=luma(e);
 float edge=max(max(a,b),max(f,g))-min(min(a,b),min(f,g));
 vec2 dir=vec2(-(a-b),f-g);dir=dir/(max(abs(dir.x),abs(dir.y))+.003);
 vec3 aa=(textureLod(sourceTex,p+.62*dir*invSize,0.).rgb+textureLod(sourceTex,p-.62*dir*invSize,0.).rgb)*.5;
 c=mix(c,aa,.47*smoothstep(.095,.38,edge));
 c+=.097*(c-.25*(n+s+w+e));
 float z=depthAt(p);
 float ao=0.;
 if(z<3550.){
  for(int i=0;i<10;i++){
   vec2 dir2=vec2(cos(2.39996*i),sin(2.39996*i));
   vec2 off=dir2*invSize*(2.+2.03*i)*(.62+.00017/invSize.x);
   float depth=depthAt(p+off);
   float d=(z-depth)/(z*length(off)+.051);
   ao+=smoothstep(.33,1.48,d)*(1.-smoothstep(1.55,6.,d));
  }
  c*=1.-ao*.042;
 }
 for(int j=2;j<7;j++){
  vec4 blur=textureLod(sourceTex,p,float(j));
  c+=blur.rgb*(blur.a*.104+max(0.,luma(blur.rgb)-.76)*.058);
 }
 c=pow(max(c,vec3(.001)),vec3(.925));
 c=(c-.38)*1.115+.38;
 c=mix(vec3(luma(c)),c,1.038);
 c*=mix(vec3(1.01,.989,1.023),vec3(1.048,1.016,.974),day);
 c*=1.023-.205*dot(uv-.5,uv-.5);
 c=clamp(c,0.,1.);
 if(caption>0.){
  vec4 mark=textureLod(words,uv,0.);
  c=mix(c,mark.rgb,caption*mark.a);
 }
 color=vec4(c*fade,1.)*renderWeight;
}
