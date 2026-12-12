uniform sampler2D atlas;
vec2 cityUV(vec2 q){return (q-vec2(0.,640.))/4096.+.5;}
float grain(vec2 p){return .54*noise(p)+.27*noise(2.13*p+5.)+.13*noise(4.14*p+9.)+.06*noise(8.31*p+6.);}
vec3 glassEnv(vec3 r,vec3 pos,float d,float night){
 vec3 env=sky(r);
 if(r.z>.52||d>4250.)return env;
 float l=7.;
 for(int j=0;j<18;j++){
  l*=1.357;
  vec3 q=pos+r*l;
  if(q.z<.1){return mix(vec3(.078,.107,.136),vec3(.215,.28,.307),day)+.082*noise(q.xy*.017);}
  vec2 p=cityUV(q.xy);
  float h=textureLod(atlas,p,0.).r;
  if(q.z<640.*h*h&&max(abs(p.x-.5),abs(p.y-.5))<.499){
   vec2 tile=floor(vec2((q.x+q.y)*.29,q.z*.239));
   float on=smoothstep(.7,.92,hash(tile));
   vec3 town=mix(vec3(.035,.072,.139),vec3(.197,.291,.336),day);
   town+=.087*hash(vec2(round(h*87.),.0))+vec3(.38,.251,.117)*on*night;
   town+=vec3(.068,.056,.04)*noise(q.xy*.14);
   return mix(town,atmosphere(r),min(.86,l*.00053));
  }
 }
 return env;
}
void main(){
 vec3 v=P-eye;if(flip>.5)v.z=P.z+eye.z+8.;
 float d=length(v);vec3 ray=v/d;
 vec3 n=N;if(dot(n,ray)>0.)n=-n;
 vec3 base=C.xyz/255.;int m=int(C.a+.5);
 float high=smoothstep(3.,305.,P.z);
 float hd=d*(1.-.50*abs(ray.z));float haze=1.-exp(-.000099*hd-.000000031*hd*hd);
 float vis=seen(P,n);
 vec3 atl=textureLod(atlas,cityUV(P.xy),0.).rgb;
 float ao=1.-min(.79,atl.g)*.388*exp(-max(0.,P.z-.5)*.128);
 float light=max(dot(n,sunVec),0.);
 float farWall=smoothstep(180.,1025.,d);
 if(P.z>8.&&m==0&&base.r>.8&&P.y>1040.&&P.y<1240.&&P.x>18.&&P.x<105.)base=mix(base,vec3(.442,.535,.601),.86*farWall);
 float nw=pow(max(.001,.5+.5*n.z),1.25);
 vec3 diffuse=mix(vec3(.273,.35,.489),vec3(.404,.507,.619),day)*(.66+.34*nw+.10*high)*ao+mix(vec3(.41,.215,.133),vec3(1.06,.849,.638),day)*light*vis;
 vec3 c=base*diffuse;
 float shine=0.;
 vec2 uv=abs(n.z)>.58?P.xy:vec2(abs(n.x)>abs(n.y)?P.y:P.x,P.z);
 float tex=noise(uv*1.2)*.071+noise(uv*.2)*.103+noise(uv*9.3)*.042-.108;
 float close=1.-smoothstep(38.,145.,d);tex+=close*(hash(floor(uv*69.))-.5)*.068;
 vec3 rr=reflect(ray,n);
 float night=1.-smoothstep(.07,.84,day);
 if(m==1||m==2||m==7){
  bool tower=m==7;
  float u=(abs(n.x)>abs(n.y)?P.y:P.x)+.034*(abs(n.x)>abs(n.y)?P.x:P.y);
  vec2 cell=vec2(u/(tower?1.54:(m==1?1.82:3.26)),P.z/(m==1?4.2:(m==7?4.46:3.24)));
  vec2 f=fract(cell),id=floor(cell);
  float a=hash(id+floor(P.xy*.032)),b=hash(vec2(floor(u*.048),id.y));
  float blur=smoothstep(.23,1.21,max(fwidth(cell).x,fwidth(cell).y));
  float mullion=grid(cell,.017);
  float side=abs(n.x)>abs(n.y)?P.x:P.y;
  float seed=floor(side*.116)+floor(base.g*60.)*37.;
  float suite=hash(vec2(floor((id.x+mod(seed,5.))/4.)+seed,id.y));
  float floorLight=hash(vec2(seed,floor(id.y/2.)));
  float on=smoothstep(.54,.77,.46*a+.31*suite+.15*b+.08*floorLight);
  float tint=hash(vec2(id.x,8.66));
  vec3 r=normalize(rr+vec3(.008*(a-.5),.005*(tint-.5),.016*(a-.5)+.006*(f.y-.5))*(1.-blur));
  vec3 reflection=min(glassEnv(r,P+n*1.3,d,night),vec3(1.024));
  float fresnel=.34+.61*pow(1.-abs(dot(n,ray)),3.);
  float layer=clamp((tower?.28:m==1?.17:-.06)+fresnel+.045*(tint-.5),.11,.9);
  float hour=day*.8+.2;
  c=mix(base*(.43+.31*light*vis)*hour,reflection*(vec3(.69,.811,.886)+.23*base),layer);
  c*=.744+.22*vis+.068*(a-.5);
  float frame=smoothstep(.044,.11,f.y)*(1.-smoothstep(.79,.86,f.y));
  float blind=step(f.y,b*.34)*.074*(1.-blur);
  if(m==2){
   float window=smoothstep(.13,.16,f.x)*(1.-smoothstep(.81,.85,f.x))*frame;
   c=mix(base*diffuse*(.865+.069*b),c*.804,mix(window,.46,blur));frame*=window;
   c-=.036*smoothstep(.17,.29,f.y)*(1.-smoothstep(.32,.48,f.y))*(1.-blur);
  }else if(!tower||P.z>60.){
   c*=.746+.254*mix(frame,.7,blur);
   c=mix(c,vec3(.162,.22,.27)*(.63+.46*day),mullion*.62);
  }
  c+=blind*day;
  float warmth=smoothstep(.24,.51,.56*suite+.44*floorLight);
  float windowLight=mix(frame*on,.074+.131*floorLight,blur*.83);
  c+=windowLight*mix(vec3(.57,.764,1.),vec3(1.,.749,.425),warmth)*(.57+.29*a)*(night+.016);
  shine=windowLight*.245*night;
  c+=vec3(1.,.852,.66)*pow(max(dot(rr,sunVec),0.),392.)*vis*day*.274;
 }else if(m==3||m==4){
  bool lattice=m==4&&P.z>12.&&P.z<455.&&length(P.xy-vec2(-87.,-109.))<42.;
  float gain=lattice?.85+.105*max(dot(n,-ray),0.):(m==3?1.02:1.19);
  c=mix(base*gain,mix(vec3(.825,.849,.877),vec3(.512,.606,.674),farWall*.72)*diffuse+base*.032,smoothstep(.05,.72,day));
  shine=(lattice?.53:(m==3?.55:.89))*night;
 }else if(m==5){
  vec2 q=gl_FragCoord.xy/size;
  vec2 delta=vec2(.13,-.19)*timer;
  // Fade subpixel wave detail at low grazing angles before displacing the reflection.
  float footprint=2.*d/(size.y*proj.y*max(.055,abs(ray.z)));
  float fine=1.-smoothstep(.15,1.8,footprint);
  float middle=1.-smoothstep(.75,6.1,footprint);
  vec2 wave=vec2(.978*P.x+.209*P.y,-.209*P.x+.978*P.y);
  float r=noise(wave*vec2(.042,.118)+delta*.58)-.5;
  float s=(grain(wave*vec2(.086,.47)-delta)-.5)*middle;
  float t=(grain(P.xy*vec2(.43,1.73)+delta*2.14)-.5)*fine;
  vec2 offs=vec2(.0028*r+.002*s+.002*t,.022*r+.032*s+.017*t)*clamp(620./d,.39,1.32);
  vec2 at=clamp(q+offs,.003,.997);
  vec2 stepUV=vec2(1.15,1.72+night*1.11)/vec2(textureSize(refl,0));
  vec4 mirror=textureLod(refl,at,0.)*.30+textureLod(refl,q,0.)*.14;
  for(int j=1;j<=3;j++){
   float k=float(j);
   vec2 dv=stepUV*vec2((j==2?-1.:1.)*(.43+.23*k),k*(.64+.28*k));
   float w=j==1?.14:(j==2?.09:.05);
   mirror+=w*(textureLod(refl,clamp(at+dv,.002,.998),0.)+textureLod(refl,clamp(at-dv,.002,.998),0.));
  }
  float fres=.30+.45*pow(1.-abs(ray.z),2.);
  vec3 pearl=mix(vec3(.055,.122,.191),vec3(.118,.271,.292),day)*(.72+.28*vis);
  vec3 ref=max(mirror.rgb,pearl*.63)+night*mirror.a*mirror.rgb*.43;
  c=mix(pearl,ref,fres)*(.989+r*.082+s*.136+t*.154);
  c+=vec3(.85,.691,.417)*pow(max(dot(reflect(ray,normalize(vec3(.14*r,.167*s+.06*t,1.))),sunVec),0.),338.)*vis*day;
  haze*=.3;
 }else if(m==8){
  c=mix(c,sky(rr)*(.34+.57*smoothstep(-.57,.38,rr.z)),.23)+.64*pow(max(0.,dot(rr,sunVec)),66.)*vis*day*.62;
  c+=tex*.24;
 }else if(m==9){
  vec2 p=uv*vec2(1.24,.814);p.x+=floor(p.y)*.5;
  float crack=grid(p,.006);
  float damper=grain(uv*.28);
  c*=(1.+tex+.095*(hash(floor(p))-.5)-.34*crack+.126*(damper-.5));
  c+=pow(1.-abs(dot(ray,n)),4.)*.168*sky(rr)*vis*damper;
 }else if(m==10){
  vec2 leaf=P.xy+P.z*vec2(.61,.39);
  float bush=grain(leaf*1.54),leafMix=grain(leaf*.23),variation=grain(leaf*6.);
  if(n.z>.94&&P.z<1.08&&base.g>base.r){
   float tufts=grain(leaf*14.1);
   c=vec3(.365,.475,.196)*diffuse*(.65+leafMix*.53+bush*.26+tufts*.15);
   c=mix(c,c*vec3(.775,.897,.84),smoothstep(.31,.58,grain(leaf*.09)));
  }else{
   vec3 shade=mix(vec3(.29,.412,.393),vec3(.632,.742,.678),day)*ao;
   float sunlit=(.099+.78*light)*vis;
   float warm=pow(max(0.,dot(ray,sunVec)),3.);
   c=mix(base,vec3(.183,.315,.244),.19*step(base.r,base.g))*(shade+vec3(1.03,.876,.469)*(.31+.69*day)*(sunlit+.27*vis*warm));
   c*=.80+.25*smoothstep(.1,7.,P.z);
   c*=.79+.35*leafMix+.46*(bush-.5)+.31*(variation-.5);
   c=mix(c,c*vec3(1.09,.89,.74),smoothstep(.62,.93,leafMix));
   if(base.g>base.r)c+=vec3(.005,.016,.021);
   c*=mix(vec3(1.),vec3(.731,.801,.867),smoothstep(190.,1200.,d)*.89);
  }
 }else if(m==11){
  c=mix(c*.7,sky(rr),.32)+.079*(grain(uv*vec2(2.86,11.)+timer*.17)-.5);
 }else if(m==12){
  c*=.958+tex+.17*(noise(uv*vec2(.86,29.))-.5)-.24*grid(uv*vec2(.41,6.),.018);
 }else if(m==13){c*=.87+tex*1.2+.156*grain(uv*.149);}
 else if(m==14){c=mix(base,vec3(.139,.419,.724),.54+.39*sin(P.z*.35+P.y*.24))*(.77+.31*light);}
 else{
  c*=1.+tex*.75;
  if(P.z<1.93&&m==0)c+=day*base*.156;
  if(n.z>.68&&P.z<.18&&P.z>-.2){
   c*=vec3(.90,.925,.92)*(.81+.34*grain(uv*.061));c+=vec3(.106,.099,.079);c*=1.-grid(uv*.147,.009)*.17;
  }
  if(n.z<.25)c*=1.-.21*exp(-max(P.z,0.)*.26);
 }
 vec3 fog=mix(mix(vec3(.345,.393,.564),vec3(.612,.733,.803),day),atmosphere(ray),smoothstep(1600.,5700.,hd));
 c=mix(c,fog,haze*(1.-.27*high));
 c=mix(c,atmosphere(ray),smoothstep(3460.,5500.,hd));
 color=vec4(max(c,vec3(.0)),shine*(1.-haze));
}

