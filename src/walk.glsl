// Each moving figure has a local forward axis and consecutive ranges for legs, torso, arms.
if(walker!=0u && movement>.5){
 int i=int(walker)-1;
 vec4 home=texelFetch(rig,ivec2(0,i),0);
 vec4 model=texelFetch(rig,ivec2(1,i),0);
 vec4 limits=texelFetch(rig,ivec2(2,i),0);
 vec2 side=vec2(cos(home.w),sin(home.w));
 vec2 forward=vec2(-side.y,side.x);
 float lr=sign(dot(pos.xy-home.xy,side));
 float t=timer-2.35;
 float rate=mix(.89,1.37,model.z);
 float phase=6.2831853*(t*rate+model.w);
 float stride=mix(.295,.423,model.z);
 float h=(P.z-home.z)/model.x;
 float dd=0.,dz=0.;
 float bob=(.028+.021*model.z)*pow(cos(phase),2.);
 if(float(gl_VertexID)<limits.y){
  float foot=clamp((.91-h)/.805,0.,1.);
  float knee=1.-abs(2.*foot-1.);
  float lift=max(cos(phase)*lr,0.);
  float lifted=step(lr*model.y,0.);
  dd=foot*lr*(stride*sin(phase)-model.y)+lift*knee*.064;
  dz=foot*(lift*lift*mix(.132,.29,model.z)-lifted*mix(.052,.216,model.z))
       +knee*(lift-.72*lifted)*.085*model.z;
  bob*=1.-foot;
 }else if(float(gl_VertexID)>=limits.z && float(gl_VertexID)<limits.w){
  float arm=clamp((1.42-h)/mix(.475,.135,model.z),0.,1.);
  dd=lr*(model.y-stride*.82*sin(phase))*arm;
  dz=.043*arm*(sin(phase)*sin(phase)-.6);
 }
 P.xy+=forward*model.x*(dd+t*rate*4.*stride);
 P.z+=model.x*(bob+dz);
}
