uniform sampler2D weather;
uniform float timer;
const vec3 sunVec=vec3(.808,-.455,.374);
vec3 solar(vec3 p,vec3 center,float halfW){
 vec3 w=p-center;vec3 a=normalize(cross(vec3(0.,0.,1.),sunVec));
 return vec3(dot(w,a)/halfW,dot(w,cross(sunVec,a))/halfW,-dot(w,sunVec)/2400.);
}
vec3 atmosphere(vec3 ray){
 float h=clamp(ray.z,0.,1.);
 float t=max(dot(ray,sunVec),0.);
 float wt=max(dot(ray,normalize(vec3(-.839,.549,.078))),0.);
 vec3 horizon=mix(vec3(.935,.597,.434),vec3(.589,.548,.678),clamp(.56+.51*ray.x-.18*ray.y,0.,1.));
 vec3 dusk=mix(horizon,vec3(.10,.17,.331),1.-exp(-h*5.26))+.32*vec3(1.,.69,.41)*pow(wt,26.);
 vec3 dayh=mix(vec3(.768,.841,.901),vec3(.937,.867,.786),pow(t,4.));
 vec3 skyblue=mix(dayh,vec3(.155,.405,.689),1.-exp(-4.1*h));
 return mix(dusk,skyblue+vec3(1.,.855,.623)*(.29*pow(t,10.)+.36*pow(t,95.)),day);
}
vec3 sky(vec3 ray){
 float h=max(.0,ray.z);
 vec3 a=atmosphere(ray);float sun=max(dot(ray,sunVec),0.);
 vec2 coord=vec2(atan(ray.y,ray.x)*.159154943+.5+timer*.000115,asin(clamp(h,0.,1.))*.63661977);
 vec3 maps=textureLod(weather,coord,0.).rgb;
 float m=smoothstep(.008,.226,h);
 float alt=maps.z*m*.185;
 vec3 lit=mix(vec3(.944,.569,.373),vec3(1.019,1.009,.984),day);
 vec3 dim=mix(vec3(.184,.214,.358),vec3(.601,.684,.78),day);
 vec3 c=mix(a,lit,alt);
 float back=pow(sun,6.);
 float dens=clamp(maps.x*(1.+.16*(maps.z-.5)),0.,1.);
 vec3 clouds=dim*dens+(lit-dim)*clamp(maps.y*1.38,0.,dens)+vec3(.28,.216,.155)*back*(1.0-dens)*dens;
 c=mix(c,c*(1.-dens)+clouds,m*.94);
 float wh=max(dot(ray,normalize(vec3(-.839,.549,.078))),0.);
 c+=mix(vec3(1.,.76,.461)*(.28*pow(wh,210.)+.75*smoothstep(.999918,.999965,wh)),vec3(1.2,1.,.75)*(.73*pow(sun,780.)+.82*smoothstep(.99991,.99999,sun)),day)*(1.-dens*.93);
 return c;
}

