from config import work
import bpy as b, numpy as np, math, pickle, ast
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True
sc.render.resolution_x=2160;sc.render.resolution_y=1296;sc.render.resolution_percentage=100
sc.render.filepath='//广州暮色.png';sc.unit_settings.system='METRIC'
b.context.preferences.filepaths.save_version=0
b.context.preferences.filepaths.file_preview_type='NONE'
model,mats=pickle.load(open(work/'model.dat','rb'))
G={};ma=[]
def group(n):
 if n not in G:
  c=b.data.collections.new(n);sc.collection.children.link(c);G[n]=c
 return G[n]
def node(ty,x,y):
 t=nt.nodes.new('ShaderNode'+ty);t.location=x,y;return t
for r,g,bl,k in mats:
 c=tuple((v/255)**2.2 for v in (r,g,bl))+(1,)
 m=b.data.materials.new(['建材','玻璃幕墙','楼宇','灯带','彩灯','江面','远景','弧面玻璃','金属','铺地','园林','池水','木材','路面','风帆'][k]+' · %02X%02X%02X'%(r,g,bl))
 m.diffuse_color=c;m.use_nodes=True;nt=m.node_tree;wire=nt.links.new
 bs=nt.nodes.get('Principled BSDF');inp=bs.inputs;inp['Base Color'].default_value=c
 inp['Roughness'].default_value=[.67,.22,.46,.28,.28,.105,.77,.17,.32,.6,.77,.16,.53,.72,.48][k]
 if k in (1,5,7,8,11):inp['Metallic'].default_value=.48
 if k in (3,4):
  inp['Emission Color'].default_value=c;inp['Emission Strength'].default_value=2.1 if k==3 else 3.4
 if k in (1,2):
  t=node('NewGeometry',-1720,210)
  v=node('VectorMath',-1510,210);v.operation='DIVIDE';v.inputs[1].default_value=(3.65,3.65,4.15 if k==1 else 3.4)
  wire(t.outputs['Position'],v.inputs[0])
  def vec(op,a,x,y):
   q=node('VectorMath',x,y);q.operation=op;wire(a,q.inputs[0]);return q
  f=vec('FLOOR',v.outputs[0],-1300,530);ns=node('TexWhiteNoise',-1080,530);wire(f.outputs[0],ns.inputs[0])
  def calc(op,a,d,x,y):
   q=node('Math',x,y);q.operation=op;wire(a,q.inputs[0])
   if isinstance(d,float):q.inputs[1].default_value=d
   else:wire(d,q.inputs[1])
   return q.outputs[0]
  on=calc('GREATER_THAN',ns.outputs[0],.76,-854,530)
  sep=node('SeparateXYZ',-1295,10);wire(v.outputs[0],sep.inputs[0])
  u=calc('ADD',sep.outputs[0],sep.outputs[1],-1065,0)
  h=calc('GREATER_THAN',calc('FRACT',u,.0,-854,0),.17,-635,0)
  l=calc('GREATER_THAN',calc('FRACT',sep.outputs[2],.0,-854,246),.37,-635,246)
  lit=calc('MULTIPLY',on,calc('MULTIPLY',l,h,-431,0),-233,344)
  inp['Emission Color'].default_value=(1,.60,.29,1);wire(lit,inp['Emission Strength'])
 if k in (5,11):
  t=node('NewGeometry',-980,0);noise=node('TexNoise',-727,0);wire(t.outputs['Position'],noise.inputs[0]);noise.inputs['Scale'].default_value=.45
  bump=node('Bump',-403,0);bump.inputs['Strength'].default_value=.34;bump.inputs['Distance'].default_value=.21;wire(noise.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],inp['Normal'])
 ma.append(m)
types={}
for key,(v,f,m)in model.items():
 gr,n=key.split('/',1);data=b.data.meshes.new(n)
 center=(v.max(axis=0)+v.min(axis=0))/2;center[2]=v[:,2].min()
 if gr=="@":center=np.zeros(3,dtype="f")
 data.vertices.add(len(v));data.vertices.foreach_set("co",(v-center).ravel())
 data.loops.add(f.size);data.loops.foreach_set('vertex_index',f.ravel())
 data.polygons.add(len(f));data.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
 used,idx=np.unique(m,return_inverse=True)
 for i in used:data.materials.append(ma[i])
 data.polygons.foreach_set('material_index',idx.astype('i').ravel())
 data.update(calc_edges=True);data.validate()
 if gr=="@":types[n]=data;continue
 ob=b.data.objects.new(n,data);group(gr).objects.link(ob);ob.location=center
inst=pickle.load(open(work/'inst.dat','rb'))
for i,(kind,x,y,z,k,a)in enumerate(inst):
 if kind in ('broad','broad2') and -147<x<-31 and 747<y<823:kind='detail'
 if kind=='kapok' and 740<y<885:kind='blossom'
 tree=not kind.startswith('car')
 gr='12 园林' if tree else '13 街景车辆'
 data=types[kind];ob=b.data.objects.new(('绿植'if tree else '车')+' %05d'%i,data)
 group(gr).objects.link(ob);ob.location=(x,y,z);ob.rotation_euler.z=a;ob.scale=(k,k,k)
world=b.data.worlds.new("珠江日落");sc.world=world;world.use_nodes=True
nt=world.node_tree;wire=nt.links.new;bg=nt.nodes.get('Background')
tex=node("TexCoord",-897,40);sep=node("SeparateXYZ",-666,40);ramp=node('ValToRGB',-321,80)
wire(tex.outputs['Normal'],sep.inputs[0]);nm=node('Math',-510,40);nm.operation='MULTIPLY';nm.inputs[1].default_value=-1;wire(sep.outputs['Z'],nm.inputs[0]);wire(nm.outputs[0],ramp.inputs[0])
ramp.color_ramp.elements[0].color=(1.15,.51,.36,1);ramp.color_ramp.elements[1].color=(.034,.086,.27,1);ramp.color_ramp.elements.new(.23).color=(.205,.24,.51,1)
wire(ramp.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.7
sun=b.data.lights.new('斜阳','SUN');sun.energy=1.34;sun.color=(1,.68,.46);sun.angle=.12
o=b.data.objects.new('斜阳',sun);group('11 镜头与灯光').objects.link(o);o.rotation_euler=Vector((.82,-.3,-.45)).to_track_quat('-Z','Y').to_euler()
s=Path('live.html').read_text(encoding='utf-8-sig')
shots=ast.literal_eval(s.split('const shots=')[1].split(';')[0])
for i,(name,x,y,z,a,d,c,f)in enumerate(shots):
 cam=b.data.cameras.new(name);cam.lens=36/(2*math.tan(math.radians(f/2))*2160/1296);cam.clip_end=18000;cam.clip_start=.065
 o=b.data.objects.new(str(i+1).zfill(2)+' · '+name,cam);group('11 镜头与灯光').objects.link(o);o.location=(x,y,z);o.rotation_euler=Vector((a-x,d-y,c-z)).to_track_quat('-Z','Y').to_euler()
 mark=sc.timeline_markers.new(name,frame=i+1);mark.camera=o
 if i==0:sc.camera=o
sc.frame_end=len(shots);sc.frame_set(1)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.clip_end=25000;v.clip_start=1
  v.shading.color_type='MATERIAL';v.shading.light='STUDIO';v.shading.show_cavity=True;v.overlay.show_overlays=False
  v.region_3d.view_distance=2670;v.region_3d.view_location=(-43,589,191);v.region_3d.view_rotation=sc.camera.rotation_euler.to_quaternion();v.region_3d.view_perspective='CAMERA'
b.data.texts.new('关于 · 珠江新城').write("""广州 · 珠江新城与广州塔
时间线第 1 至 28 帧对应 28 个静态视角。单位为米，北向为 +Y，地面为零。建筑按地标和街区编组。默认打开为便于编辑的实体视图，渲染可看材质。离线网页的水波、灯光、窗户和雾效单独生成，和工程内渲染会有差异。
这是用于城市景观展示的城市外景，部分楼高、建筑细节和植被为估算，远景楼群为示意，不适合工程测量。
地图数据 © OpenStreetMap contributors  https://www.openstreetmap.org/copyright
""")
for img in b.data.images:
 if img.packed_file:img.filepath='//'+Path(img.filepath).name
for sound in b.data.sounds:
 if sound.packed_file:sound.filepath='//'+Path(sound.filepath).name
path=str((work.parent/'Guangzhou-CBD.blend').resolve())
b.ops.wm.save_as_mainfile(filepath=path,compress=True)
b.ops.wm.open_mainfile(filepath=path)
sc=b.context.scene
assert len(b.data.cameras)==len(shots) and sc.camera and len([o for o in sc.objects if o.type=='MESH'])==len(model)-len(types)+len(inst)
print('checked',sc.camera.name,len(sc.objects),sum(len(m.polygons)for m in b.data.meshes))

