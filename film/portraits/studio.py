import bpy,math,random,sys,os,time
from math import sin,cos,pi,sqrt,exp,atan2
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
import shapes
import numpy as np
args=sys.argv[sys.argv.index('--')+1:]
who=int(args[0]); W=int(args[1]);samples=int(args[2]);tag=args[3];stage=int(args[4])
angle=float(args[5]) if len(args)>5 else [22,-19,15,-18,21][who]
hero=['Thor','Soldier','Mara','Mechanic','First-Judge'][who]
out=base.parent.parent/'output'/'models'
rng=random.Random(10404+who*2261)
rnd=rng.random
U=rng.uniform
G=rng.gauss
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.name=hero+' | portrait studio'
sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=.10
sc.render.engine='CYCLES';sc.cycles.device='CPU'
sc.cycles.use_denoising=False;sc.cycles.samples=samples;sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=2;sc.cycles.transparent_max_bounces=4;sc.cycles.sample_clamp_indirect=3.0;sc.cycles.sample_clamp_direct=15;sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.069
sc.render.resolution_x=W;sc.render.resolution_y=int(W*1.25);sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.render.image_settings.color_depth='8';sc.render.image_settings.compression=18
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.18
sc.world=bpy.data.worlds.new('Midnight');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.082,.103,.16,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.27
def col(name):
 c=bpy.data.collections.new(name);sc.collection.children.link(c);return c
head=col('01 • Anatomy');eyes=col('02 • Eyes');groom=col('03 • Groom');cloth=col('04 • Costume');jewels=col('05 • Detail');studio=col('06 • Lighting and lenses')
def V(p):return Vector((p[0],-p[1],p[2]))
def raw(q):return np.array([q[0],-q[1],q[2]])
def link(name,dat,grp):
 o=bpy.data.objects.new(name,dat);grp.objects.link(o);return o
def surf(name,pts,faces,mat,group=cloth,sub=0,smooth=True,flip=False):
 d=bpy.data.meshes.new(name); d.from_pydata([(x,-y,z) for x,y,z in pts],[],faces);d.update()
 if flip:d.flip_normals()
 obj=link(name,d,group)
 if mat:d.materials.append(mat)
 if smooth:d.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
 if sub:
  mod=obj.modifiers.new('Catmull–Clark','SUBSURF');mod.levels=1;mod.render_levels=sub
 return obj
def bevel(obj,w,n=3):
 m=obj.modifiers.new('Rounded cut edges','BEVEL');m.width=w;m.segments=n
def curves(name,paths,mat,group=groom,roundness=0,method='POLY'):
 d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=1;d.resolution_u=2;d.bevel_resolution=roundness;d.use_fill_caps=True
 obj=link(name,d,group)
 for points,r in paths:
  if len(points)<2:continue
  s=d.splines.new(method);s.points.add(len(points)-1)
  t=np.ones((len(points),4),np.float32);t[:,:3]=points;t[:,1]*=-1
  s.points.foreach_set('co',t.flatten())
  s.points.foreach_set('radius',np.broadcast_to(r,len(points)).astype(np.float32))
  if method=='NURBS':s.order_u=min(4,len(points));s.use_endpoint_u=True
 d.materials.append(mat)
 return obj
def line(name,points,r,mat,g=jewels,fillet=2,method='NURBS'):
 return curves(name,[(points,r)],mat,g,fillet,method)
def hexv(txt):
 if not isinstance(txt,str):return tuple(txt)
 return tuple((int(txt[j:j+2],16)/255)**2.2 for j in (0,2,4))
def rgba(v):return (*hexv(v),1)
def attr(node,k,v):
 if k in node.inputs:node.inputs[k].default_value=v
def shader(name,color,rough=.48,metal=0.0):
 m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.location=(300,80)
 attr(b,'Base Color',rgba(color));attr(b,'Roughness',rough);attr(b,'Metallic',metal);m.diffuse_color=rgba(color)
 return m
def bs(m):return m.node_tree.nodes.get('Principled BSDF')
def node(m,s,x,y):
 n=m.node_tree.nodes.new('ShaderNode'+s);n.location=(x,y);return n
def pipe(m,a,b,src=0,dst=0):m.node_tree.links.new(a.outputs[src],b.inputs[dst])
def noise(m,freq,detail=3,x=-600,y=130):
 n=node(m,'TexNoise',x,y);attr(n,'Scale',freq);attr(n,'Detail',detail);attr(n,'Roughness',.63)
 tc=node(m,'TexCoord',x-218,y);pipe(m,tc,n,'Object','Vector');return n
def ramp(m,q,a,b,x=-254,y=310,lo=.24,hi=.76):
 g=node(m,'ValToRGB',x,y)
 for e,v,c in zip(g.color_ramp.elements,[lo,hi],[a,b]):e.position=v;e.color=rgba(c)
 pipe(m,q,g);return g
def grain(m,f,strength,distance):
 q=noise(m,f,3,-610,-390)
 bb=node(m,'Bump',5,-346);attr(bb,'Strength',strength);attr(bb,'Distance',distance);pipe(m,q,bb,0,'Height');pipe(m,bb,bs(m),0,'Normal')
 return bb
def patina(name,a,b,metal=.6,r=.44,f=16,scale=187,depth=.003):
 m=shader(name,b,r,metal);q=noise(m,f);tone=ramp(m,q,a,b);pipe(m,tone,bs(m),0,'Base Color')
 rough=ramp(m,q,(r-.155,)*3,(r+.125,)*3,-220,38)
 pipe(m,rough,bs(m),0,'Roughness');grain(m,scale,.43,depth);return m
def orb(name,p,r,mat,g=jewels,n=28):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=n,ring_count=max(10,n//2),radius=1,location=V(p))
 obj=bpy.context.object;obj.name=name
 for c in list(obj.users_collection):c.objects.unlink(obj)
 g.objects.link(obj);obj.scale=r if isinstance(r,tuple) else (r,r,r);obj.data.materials.append(mat);obj.data.polygons.foreach_set('use_smooth',np.ones(len(obj.data.polygons),bool))
 return obj
def disc(name,c,r,t,mat,n=64,g=jewels):
 pts=[(c[0]+r*sin(2*pi*j/n),c[1]+d,c[2]+r*cos(2*pi*j/n)) for d in [-t,t] for j in range(n)]
 ff=[(j,n+j,n+(j+1)%n,(j+1)%n) for j in range(n)]+[tuple(range(n)),tuple(reversed(range(n,2*n)))]
 ob=surf(name,pts,ff,mat,g,smooth=False);bevel(ob,min(t*.54,r*.15));return ob
def loop(name,c,rx,rz,w,m,g=jewels):
 return line(name,[(c[0]+rx*sin(a),c[1],c[2]+rz*cos(a)) for a in np.linspace(0,2*pi,84)],w,m,g,2,'POLY')
def field(obj,data,name='pigment'):
 c=obj.data.color_attributes.new(name,'FLOAT_COLOR','POINT')
 a=np.ones((len(data),4),np.float32);a[:,:3]=np.array(data,dtype=np.float32);c.data.foreach_set('color',a.flatten())
def light(name,loc,target,power,w,h,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=color
 o=link(name,d,studio);o.location=V(loc);o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
def camera(name,a,h,span,active=False):
 a=math.radians(a);d=bpy.data.cameras.new(name);d.lens=91;d.sensor_fit='HORIZONTAL';d.sensor_width=36
 o=link(name,d,studio);z=-.56 if stage>0 else -.21
 dist=span*d.lens/36
 o.location=V((sin(a)*dist,-.32+cos(a)*dist,h));o.rotation_euler=(V((0,-.32,z))-o.location).to_track_quat('-Z','Y').to_euler()
 d.dof.use_dof=False;d.dof.focus_distance=dist-.35;d.dof.aperture_fstop=8.
 if active:sc.camera=o
 return o
def stage_lights():
 warm=[(1,.704,.516),(1,.773,.632),(1,.762,.63),(1,.785,.632),(1,.546,.25)][who]
 cool=[(.26,.66,1),(.39,.64,1),(.33,.55,1),(.21,.69,1),(.97,.26,.105)][who]
 s=1 if angle>0 else -1
 light('A • overhead octa',(-s*3.88,3.96,4.19),(0,0,-.25),[680,815,787,754,865][who],2.78,3.28,warm)
 light('B • edge strip',(s*3.34,-2.37,2.28),(0,0,-.24),1060,1.13,3.16,cool)
 light('C • soft return',(s*3.76,4.01,.24),(0,0,-.69),[135,162,144,123,176][who],4,3.5,(.48,.68,1))
 light('D • top edge',(-s*.94,-2.7,3.1),(0,0,-.4),1230,2.35,1.18,(.79,.9,1) if who in (2,3) else (1,.42,.20))
 light('E • eye reflection',(-.7,3.71,1.24),(0,0,.14),[24,24,26,21,27][who],.34,.24,(1,.91,.8))
 camera('Hero • 91 mm',angle,[-1.29,-.37,.04,.32,1.19][who],[3.75,3.59,3.54,3.49,3.82][who] if stage>0 else 2.48,True)
 camera('Front • 91 mm',0,.05,3.86);camera('Reverse • 91 mm',-angle*1.75,.26,3.76);camera('Profile • 91 mm',74,.33,4.85)
 # Graduated horizon behind the bust
 b=shader('Backdrop • slate',(0,0,0));ns=b.node_tree.nodes
 em=node(b,'Emission',34,370);pipe(b,em,ns.get('Material Output'))
 q=node(b,'TexCoord',-845,355);le=node(b,'VectorMath',-600,326);le.operation='LENGTH';pipe(b,q,le,'Object',0)
 div=node(b,'Math',-425,409);div.operation='MULTIPLY';div.inputs[1].default_value=.19;pipe(b,le,div,'Value')
 c=[(.043,.111,.171),(.095,.129,.148),(.079,.084,.161),(.045,.113,.139),(.126,.054,.031)][who]
 grad=ramp(b,div,c,(.003,.005,.013),-233,451,.11,.96);pipe(b,grad,em)
 v=surf('Cyclorama',[(-70,0,-60),(70,0,-60),(70,0,60),(-70,0,60)],[(0,1,2,3)],b,studio)
 v.location=V((-sin(math.radians(angle))*4.0,-5.65,-.47));v.visible_shadow=False;v.visible_diffuse=False
def finish():
 stage_lights()
 sc.render.filepath=str(base/'work'/(tag+'.png'))
 if stage>=2:
  bpy.context.preferences.filepaths.save_version=0
  sc.render.resolution_x=1200;sc.render.resolution_y=1500;sc.cycles.samples=80
  sc.render.filepath='//'+hero+'-render.png'
  for window in bpy.context.screen.areas:
   if window.type=='VIEW_3D':
    sp=window.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.overlay.show_overlays=False
    sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO'
  bpy.ops.object.select_all(action='DESELECT')
  bpy.ops.file.pack_all()
  bpy.ops.wm.save_as_mainfile(filepath=str(out/(hero+'.blend')),compress=True)
  sc.render.resolution_x=W;sc.render.resolution_y=int(W*1.25);sc.cycles.samples=samples;sc.render.filepath=str(base/'work'/(tag+'.png'))
 sc.view_layers[0].cycles.denoising_store_passes=True
 sc.view_layers[0].use_pass_normal=True;sc.view_layers[0].use_pass_diffuse_color=True
 sc.render.image_settings.file_format="OPEN_EXR_MULTILAYER";sc.render.image_settings.color_depth="16";sc.render.image_settings.exr_codec="ZIP"
 sc.render.filepath=str(base/"work"/(tag+".exr"))
 bpy.ops.render.render(write_still=True)
 sc.render.image_settings.file_format="PNG";sc.render.image_settings.color_depth="8";sc.render.image_settings.color_mode="RGB"
 bpy.data.images["Render Result"].save_render(str(base/"work"/(tag+".png")),scene=sc)
