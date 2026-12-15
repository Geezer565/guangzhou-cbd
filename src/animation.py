from config import *
source=read('blend.py')
source=source.replace('sc.render.resolution_x=2160;sc.render.resolution_y=1296','sc.render.resolution_x=3840;sc.render.resolution_y=2160')
source=source[:source.index('for r,g,bl,k in mats:')]+"""
def sun_curve(inp,v0,v1):
 for f,t in ((1,0),(904,0),(1080,.47),(1248,.88),(1340,1),(1440,1)):
  inp.default_value=v0*(1.-t)+v1*t;inp.keyframe_insert(data_path="default_value",frame=f)
"""+source[source.index('for r,g,bl,k in mats:'):]
source=source.replace("inp['Emission Strength'].default_value=2.1 if k==3 else 3.4","""sun_curve(inp['Emission Strength'],.021,1.82 if k==3 else 2.9)
  ramp=node('MixRGB',-345,350);ramp.inputs[1].default_value=(.74,.756,.771,1);ramp.inputs[2].default_value=c
  sun_curve(ramp.inputs[0],.08,1.);wire(ramp.outputs[0],inp['Base Color'])""")
source=source.replace("wire(lit,inp['Emission Strength'])","""light=node('Math',-222,-60);light.operation='MULTIPLY';wire(lit,light.inputs[0]);sun_curve(light.inputs[1],.018,1.14);wire(light.outputs[0],inp['Emission Strength'])""")
source=source.replace(' ma.append(m)',""" if k in [9,10,12,13,0]:
  geo=node('NewGeometry',-1175,-70)
  noise=node('TexNoise',-824,45);wire(geo.outputs['Position'],noise.inputs[0])
  noise.inputs['Scale'].default_value={9:4.5,10:1.25,12:7.0,13:9.2,0:2.7}[k]
  noise.inputs['Detail'].default_value=4.
  ramp=node('ValToRGB',-551,95);cr=ramp.color_ramp
  cr.elements[0].color=tuple(v*.59 for v in c[:3])+(1,);cr.elements[1].color=tuple(v*1.26 for v in c[:3])+(1,)
  wire(noise.outputs[0],ramp.inputs[0]);wire(ramp.outputs[0],inp['Base Color'])
  bmap=node('Bump',-308,-324);wire(noise.outputs[0],bmap.inputs['Height'])
  bmap.inputs['Strength'].default_value=.232;bmap.inputs['Distance'].default_value=.057 if k==10 else .011
  wire(bmap.outputs[0],inp['Normal'])
 if k in (1,7):inp['Metallic'].default_value=.62;inp['Roughness'].default_value=.153
 ma.append(m)""")
source=source[:source.index('tex=node("TexCoord"')]+"""
mix=node('MixRGB',-370,104)
for k in range(2):
 sky=node('TexEnvironment',-794,k*325)
 sky.image=b.data.images.load(str(work/('Sky%d.jpg'%k)));sky.image.pack()
 wire(sky.outputs['Color'],mix.inputs[1+k])
wire(mix.outputs[0],bg.inputs[0]);sun_curve(mix.inputs[0],1,0)
sun_curve(bg.inputs[1],.93,.37)
sun=b.data.lights.new("岭南日光",'SUN');sun.color=(1.,.812,.597);sun.angle=.035
for f,e in [(1,3.02),(910,3.02),(1090,1.26),(1256,.21),(1440,.078)]:
 sun.energy=e;sun.keyframe_insert(data_path="energy",frame=f)
o=b.data.objects.new('晨光',sun);group('11 镜头与灯光').objects.link(o);o.rotation_euler=Vector((-.808,.455,-.374)).to_track_quat('-Z','Y').to_euler()
from flight import camera,routes,start
sc.render.fps=24;sc.frame_start=1;sc.frame_end=1440
shots=['三塔同框', '广州艺术博物院', '赤岗塔与广州塔', '海心桥', '桥上花径', '海心沙亚运公园', '音乐喷泉', '花城广场', '猎德大桥', '江上暮色', '中轴望塔']
for j,(sec,*_)in enumerate(routes):
 name='%02d · %s'%(j+1,shots[j]);cam=b.data.cameras.new(name)
 cam.clip_start=.06 if j in (4,6) else .84;cam.clip_end=16000
 o=b.data.objects.new(name,cam);group('11 镜头与灯光').objects.link(o)
 marker=sc.timeline_markers.new(name,frame=1+start(j)*24);marker.camera=o
 o.rotation_mode='QUATERNION'
 previous=None
 for i in range(sec*24):
  frame=1+start(j)*24+i
  eye,tar,fov,_=camera(j,i/(sec*24-1))
  cam.lens=18/(math.tan(math.radians(fov*.5))*16/9)
  o.location=eye
  q=Vector(tar-eye).to_track_quat('-Z','Y')
  if previous is not None and previous.dot(q)<0:q.negate()
  o.rotation_quaternion=q;previous=q
  o.keyframe_insert(data_path="location",frame=frame);o.keyframe_insert(data_path="rotation_quaternion",frame=frame)
  cam.keyframe_insert(data_path="lens",frame=frame)
 if j==0:sc.camera=o
strip=sc.sequence_editor_create().strips.new_sound('珠江初光',str(Path('score.wav').resolve()),1,1)
strip.sound.pack();sc.render.use_sequencer=False;sc.frame_set(1)
""" +source[source.index('for area in b.context.screen.areas:'):]
source=source.replace('时间线第 1 至 28 帧对应 28 个静态视角。','时间线为一分钟的十一段航拍镜头，原声已内嵌。视频中的植被随风摆动、车船移动、玻璃反射、雾气、波光与调色由单独拍摄程序计算，工程内渲染有差异。')
source=source.replace('视频中的植被','视频中的行人步态、植被')
source=source.replace("print('checked'", """assert sc.frame_end==1440 and len(sc.timeline_markers)==11 and sc.sequence_editor.strips[0].sound.packed_file
sc.frame_set(1360);assert sc.camera.name.startswith("11")
print('checked'""")
exec(compile(source,'blend.py','exec'))

