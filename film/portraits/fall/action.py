"""Ten-second, 24 fps Blender sequencing and model export for I Heard Your Prayer."""
import bpy,numpy as np,struct,os,sys,random,math
from pathlib import Path
from math import sin,cos,pi,sqrt,exp
from mathutils import Matrix as M,Vector as V, Euler
base=Path(__file__).resolve().parent
tmp=Path('/dev/shm/prayer');tmp.mkdir(exist_ok=True)
dst=base.parents[2]/'output'/'prayer';dst.mkdir(exist_ok=True)
s=bpy.context.scene;s.frame_set(1)
bpy.context.preferences.filepaths.save_version=0
ctrl=next(o for o in s.objects if 'Portrait controls' in o.name)
face=next(o for o in s.objects if 'Facial sculpt' in o.name)
ctrl.animation_data_clear()
for m in list(s.timeline_markers):s.timeline_markers.remove(m)
s.name='01   /   I heard your prayer';s.frame_start=1;s.frame_end=240;s.render.fps=24
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
s.cycles.samples=24;s.cycles.max_bounces=3
s.render.image_settings.file_format='PNG';s.render.filepath='//frames/prayer_'
def collection(n):
 g=bpy.data.collections.new(n);s.collection.children.link(g);return g
rig=collection('08  /  Performance • controls')
ward=collection('09  /  Boots and armor')
weapon=collection('10  /  The hammer')
setg=collection('11  /  Shoreline')
rng=random.Random(67481)
def link(name,data=None,c=rig):
 o=bpy.data.objects.new(name,data);c.objects.link(o);return o
def empty(name):
 o=link(name);o.empty_display_size=.2;return o
def lerp(a,b,t):return a+(b-a)*t
def sm(a,b,t):
 y=min(1,max(0,(t-a)/(b-a)));return y*y*(3-2*y)
def C(x,*p):
 for (a,u),(b,v) in zip(p,p[1:]):
  if x<=b:return lerp(u,v,sm(a,b,x))
 return p[-1][-1]
def T(x):return M.Translation(V(x))
def R(x=0,y=0,z=0):return Euler((x*pi/180,y*pi/180,z*pi/180),'XYZ').to_matrix().to_4x4()
def pivot(p,m):return T(p)@m@T(-V(p))
def aim(a,b):
 d=V(b)-V(a)
 return T(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@M.Diagonal((1,1,d.length,1))
def setup_mat(n,color,rough,metal=0,bump=0):
 m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*color,1);b=m.node_tree.nodes.get('Principled BSDF')
 b.inputs['Base Color'].default_value=(*color,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
 if bump:
  t=m.node_tree.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=87;t.inputs['Detail'].default_value=5;t.location=(-531,-56)
  q=m.node_tree.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.47;q.inputs['Distance'].default_value=bump;q.location=(-287,-56)
  m.node_tree.links.new(t.outputs[0],q.inputs['Height']);m.node_tree.links.new(q.outputs[0],b.inputs['Normal'])
 return m
def oldmat(k):return next(m for m in bpy.data.materials if m.name.startswith(k))
iron=oldmat('Blued iron');edge=oldmat('Steel •');hide=oldmat('Harness • waxed');cloth=oldmat('Storm wool');bronze=oldmat('Penannular')
dark=setup_mat('Smoked iron',(.038,.046,.052),.392,.8,.006)
glove=setup_mat('Gauntlet • black hide',(.045,.026,.022),.563,.09,.003)
rock=setup_mat('Basalt',(.049,.056,.064),.45,.15,.014)
ivory=setup_mat('Ivory',(.49,.387,.223),.38)
inside=setup_mat('Mouth interior',(.031,.003,.002),.59)
rune=setup_mat('Inset copper',(.362,.171,.063),.32,.79,.002)
rootnames=['World','Chest','Head','Eye L','Eye R','Jaw','Foot R','Foot L','Shin R','Shin L','Hammer','Hand','Upper R','Forearm R','Upper L','Forearm L','Plait','Hips','Thigh R','Thigh L','Index','Middle','Ring finger','Little finger','Thumb']
roots=[empty(n+'  |  Action') for n in rootnames]
groups={}
def parent(o,i):
 groups[o.name]=i;o.parent=roots[i]
def obj(n,pts,ff,ma,i=0,bev=0,smooth=False,co=None):
 d=bpy.data.meshes.new(n);d.from_pydata(pts,[],ff);d.update()
 o=link(n,d,co or (weapon if i==10 else setg if i==0 else ward))
 o.data.materials.append(ma)
 if smooth:
  d.polygons.foreach_set('use_smooth',np.ones(len(ff),bool))
 if bev:
  b=o.modifiers.new('Worn chamfer','BEVEL');b.segments=2;b.width=bev;b.harden_normals=True
  o.modifiers.new('Weighted facets','WEIGHTED_NORMAL')
 parent(o,i);return o
def box(n,c,ss,ma,i=0,b=.018,angle=0):
 v=[(x*ss[0]*.5,y*ss[1]*.5,z*ss[2]*.5) for z in (-1,1) for y in (-1,1) for x in (-1,1)]
 v=[V(c)+R(0,angle,0).to_3x3()@V(a) for a in v]
 return obj(n,v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],ma,i,b)
def sweep(n,i,ma,rings,N=24,bevel=0,shape=1,rough=0,smooth=True):
 v=[];poly=[]
 for j,q in enumerate(rings):
  z,rx,ry,x,y=(*q,*([0]*(5-len(q))))
  for k in range(N):
   a=k*pi*2/N;co,si=cos(a),sin(a);t=1+rough*(sin(11*a+j*.62)+.48*sin(19*a-j))
   v.append((x+rx*t*math.copysign(abs(co)**shape,co),y+ry*t*math.copysign(abs(si)**shape,si),z))
   if j:
    m=(j-1)*N+k;l=(j-1)*N+(k+1)%N;poly.append((m,l,l+N,m+N))
 poly+=[tuple(range(N-1,-1,-1)),tuple(range(len(v)-N,len(v)))]
 return obj(n,v,poly,ma,i,bevel,smooth)
def cylinder(n,i,ma,z,d,r,ry=None,x=0,y=0,N=18,b=.01):
 return sweep(n,i,ma,[(q,r,ry or r,x,y) for q in (z-d*.5,z+d*.5)],N,b,smooth=False)
def ball(n,i,ma,p,r,h=13):
 x,y,z=p;rx,ry,rz=r
 return sweep(n,i,ma,[(z+rz*sin(t),rx*cos(t),ry*cos(t),x,y) for t in np.linspace(-1.57,1.57,h)],h*2)
def beam(n,i,ma,a,b,r):
 d=V(b)-V(a);q=d.to_track_quat('Z','Y').to_matrix()
 verts=[V(t)+q@V((r*cos(k*pi/4),r*sin(k*pi/4),0)) for t in (a,b) for k in range(8)]
 return obj(n,verts,[(j,(j+1)%8,8+(j+1)%8,j+8) for j in range(8)],ma,i,smooth=True)
# Restore neutral gaze on a common moving skull. No reused camera switches.
for o in list(s.objects):
 if o.type in ('LIGHT','EMPTY','CAMERA'):continue
 col=o.users_collection[0].name[:2]
 if col=='07':
  if o.name.startswith(('Rain track','Water •')):parent(o,2)
  else:bpy.data.objects.remove(o,do_unlink=True)
 elif col=='01':parent(o,2)
 elif 'rain-grey eye' in o.name:parent(o,2)
 elif col=='02':parent(o,2)
 elif col=='03':
  if o.name.startswith(('13 ','14 ','20 ')):parent(o,1)
  elif o.name.startswith(('09 ','10 ','11 ','15 ')):parent(o,16)
  else:parent(o,2)
 elif col=='04':
  parent(o,1)
  if o.name.startswith('Padded doublet'):
   for v in o.data.vertices:
    v.co.x*=1-.32*sm(-3.17,-6.221,v.co.z)
  if o.name.startswith(('Gambeson','Quilt line')):o.hide_render=True;o.hide_viewport=True
 elif col=='05':parent(o,16 if 'Beard keeper' in o.name else 1)
def raw_pos(verts):
 ar=np.empty(len(verts)*3,np.float32);verts.foreach_get('co',ar);return ar.reshape(-1,3)
p=raw_pos(face.data.vertices)
x,y,z=p.T
u=np.abs(x)
g=lambda x:np.exp(-x*x)
def blendshape(n,delta):
 k=face.shape_key_add(name=n,from_mix=False)
 k.data.foreach_set('co',np.ascontiguousarray(p+delta,dtype=np.float32).flatten());k.value=0
 return k
# Lip separation follows the edge loops of the original sculpt.
# Flood along edge loops, so the lowered corner on the scar side stays on its own lip.
f=np.array([poly.vertices[:] for poly in face.data.polygons])
i,j=f.ravel(),np.roll(f,1,axis=1).ravel()
r=(u<.299)&(y<-.14)&(np.abs(z+.81)<.106)
q=r[i]&r[j];i,j=i[q],j[q]
lo=(-z)>.858
for _ in range(65):
 sel=lo[i]|lo[j]
 lo[i[sel]]=True;lo[j[sel]]=True
lo=np.where(r,lo,(-z)>.825).astype('f')
a=g((x/.213)**2)*np.clip((-y+.07)*5,0,1)*g((z+.819)/.204)
h=g((z+1.064)/.243)*g(x/.477)*np.clip((.37-y)*2,0,1)
jaw=blendshape('Speech  /  jaw opening',np.stack((x*a*.026,.033*h-.012*a,-.081*a*lo+.021*a*(1-lo)-.061*h),1))
rounding=blendshape('Speech  /  round lips',np.stack((-.18*x*a,-.036*a,.009*a*lo),1))
blinkmask=g(((u-.357)/.164)**3)*g((z+.03)/.068)*np.clip((-y-.048)*15,0,1)
blink=blendshape('Lids  /  blink',np.stack((0*x,-.008*blinkmask,-.056*blinkmask*np.clip((z+.035)*48+.37,0,1)+.018*blinkmask*np.clip((-z-.034)*49+.07,0,1)),1))
ball('Palate',2,inside,(0,-.211,-.865),(.281,.051,.123))
for i in range(-4,5):box('Upper incisor',(i*.047,-.252+.0034*i*i,-.827),(.046,.022,.060-.002*abs(i)),ivory,2,.008)
# Original forged hammer, 40 cm across, with recessed lightning cuts and leather binding.
box('Hammer • pitted head',(0,0,0),(3.84,1.815,1.924),iron,10,.179)
for side in (-1,1):
 box('Face • steel', (side*1.883,0,0),(.461,1.99,2.074),dark,10,.131)
 box('Striking end',(side*2.092,0,0),(.158,1.685,1.74),edge,10,.069)
 for a in (1.414,1.508):
  box('Copper hoop',(side*a,0,0),(.067,1.874,1.983),rune,10,.031)
 for sd in [-1,1]:
  for zz in [-.674,.674]:
   for xx in [.38,1.169]:
    ball('Clenched pin',10,bronze,(side*xx,sd*.911,zz),(.057,.035,.057),6)
  for k in range(3):
   xx=k*.26+.435
   points=[(side*xx,.54),(side*(xx+.243),.128),(side*(xx+.074),.128),(side*(xx+.334),-.54)]
   for a,b in zip(points,points[1:]):beam('Thunder cut',10,rune,(a[0],sd*.912,a[1]),(b[0],sd*.912,b[1]),.018)
for sd in [-1,1]:
 for j in range(4):
  a=j*pi/2;b=a+pi/2
  beam('Forge seal',10,bronze,(.367*sin(a),sd*.925,.559*cos(a)),(.367*sin(b),sd*.925,.559*cos(b)),.027)
cylinder('Haft',10,hide,-2.814,3.982,.183,N=32)
for i in range(25):
 z=-1.113-i*.146
 cylinder('Hide grip',10,glove if i%3 else hide,z,.141,.208,N=24,b=.019)
for z,r,w in [(-1,.342,.209),(-1.18,.262,.13),(-1.274,.231,.068),(-4.692,.269,.139),(-4.838,.294,.142)]:
 cylinder('Ferrule',10,bronze if w<.14 else dark,z,w,r,N=20,b=.029)
# Armored grip. Finger pivots curl around the moving handle.
ball('Palm',11,glove,(.051,.238,-.037),(.526,.303,.583))
box('Back of hand',(.034,.428,.003),(.91,.246,.924),iron,11,.105)
for i in range(4):
 idx=20+i
 length=1.0-.109*abs(i-1);r=.116 if i<3 else .102
 for k,(a,b) in enumerate([((0,0,0),(-.183,-.364,0)),((-.183,-.364,0),(.015,-.605,0)),((.015,-.605,0),(.287,-.622,.007))]):
  v0,v1=V(a),V(b)
  beam('Wrapped finger',idx,glove,v0,v1,r)
  ball('Knuckle',idx,glove,a,(r*1.1,r*1.14,r*1.08),7)
  if k==2:
   box('Finger plate',(.134,-.705,0),(.211,.091,r*1.72),iron,idx,.034)
   ball('Fingertip',idx,glove,b,(r,r,r),7)
ball('Thumb base',24,glove,(0,0,0),(.207,.256,.212))
beam('Opposing thumb',24,glove,(0,0,0),(-.106,-.522,.089),.164)
beam('Opposing thumb',24,glove,(-.106,-.522,.089),(-.38,-.756,-.063),.143)
ball('Thumb joint',24,iron,(-.106,-.522,.089),(.168,.189,.154),7)
ball('Thumb tip',24,glove,(-.38,-.756,-.063),(.153,.145,.151),7)
for i in (12,14):
 sweep('Heavy wool • sleeve',i,cloth,[(z,r,r*.97) for z,r in [(-.213,.46),(-.117,.839),(.057,1.113),(.237,1.036),(.356,.991),(.48,.914),(.63,.86),(.83,.691),(.921,.722),(1.02,.574)]],37,0,1,.038)
 for k in range(4):
  r=.978-k*.069
  cylinder('Upper arm • lamella',i,iron,.348+k*.121,.136,r,r*.961,b=.013)
for i in (13,15):
 sweep('Forearm • braced',i,hide,[(q,r,r*.961) for q,r in [(-.113,.331),(0,.611),(.131,.736),(.327,.656),(.639,.511),(.892,.42),(1.026,.363)]],32)
 for j in range(6):
  r=.768-.057*j
  cylinder('Vambrace',i,dark if j%2 else iron,.16+j*.129,.133,r,r*.95,N=16,b=.009)
  cylinder('Edges',i,bronze if j in (1,5) else edge,.217+j*.129,.019,r+.012,r*.955,N=18,b=.005)
ball('Off-hand fist',15,glove,(0,0,1.073),(.471,.391,.182),12)
for j in range(4):
 x=(j-1.5)*.223
 ball('Folded fingers',15,glove,(x,-.282,1.091),(.152,.187,.131),8)
 box('Fist • plate',(x,-.431,1.057),(.182,.091,.108),iron,15,.025)
ball('Thumb • left',15,glove,(-.372,-.295,1.051),(.198,.24,.101),8)
sweep('Waist • tunic',17,cloth,[(z,w,d,0,.96) for z,w,d in [(-10.7,2.149,1.646),(-9.361,2.035,1.457),(-8.52,2,1.387),(-7.34,1.94,1.443),(-5.62,2.677,1.796)]],42,0,1,.029)
for j in range(3):
 z=-6.006-j*.429
 cylinder('Cuirass • lower',17,iron,z,.465,2.581-.097*j,1.866-.108*j,0,.936,32,.022)
cylinder('Waistbelt',17,hide,-7.535,.732,2.261,1.591,0,.863,32)
box('Buckle',(0,-.741,-7.585),(.849,.133,.636),bronze,17,.08)
box('Buckle • inset',(0,-.819,-7.585),(.714,.056,.495),hide,17,.044)
for j in (-1,1):
 for k in range(4):
  a=j*(.29+k*.23)
  ball('Belt rivet',17,bronze,(2.261*sin(a),.86-1.591*cos(a),-7.545),(.061,.055,.055),6)
 for k in range(2):
  a=j*(.79+k*.59)
  ball('Keeper',17,glove,(2.269*sin(a),.859-1.59*cos(a),-7.559),(.133,.111,.481),9)
beam('Buckle • pin',17,bronze,(-.367,-.855,-7.611),(.099,-.853,-7.542),.047)
for j in (18,19):
 sweep('Thigh',j,cloth,[(z,r,.976*r) for z,r in [(0,1.01),(.26,1.053),(.611,.876),(.843,.767),(1,.658)]],24,0,1,.027)
for i in [6,7]:
 sweep('Boot • ankle and toe',i,hide,[(.16,.714,1.465,0,-.446),(.315,.737,1.466,0,-.446),(.437,.709,1.419,0,-.446),(.61,.709,1.307,0,-.335),(.757,.67,1.007,0,-.207),(1.07,.636,.74,0,-.042),(1.431,.631,.686),(1.872,.647,.729)],32,.026,.66,.017)
 sweep('Sole • tread',i,glove,[(z,.737,1.496,0,-.453) for z in (.021,.238)],32,.034,.664)
 sweep('Boot • toe cap',i,iron,[(.203,.751,.639,0,-1.382),(.436,.729,.621,0,-1.37),(.571,.69,.524,0,-1.301),(.661,.547,.372,0,-1.266)],27,.031,.736)
 for j in range(3):
  zz=1.058+j*.262
  cylinder('Ankle buckle',i,glove,zz,.16,.672,.797,N=27,b=.02)
  box('Strap keeper',(.441,-.597,zz),(.243,.186,.169),bronze,i,.017)
 for j in range(6):
  box('Tread',(0,-1.634+j*.441,.066),(1.384,.229,.142),dark,i,.044)
for i in [8,9]:
 sweep('Shin',i,cloth,[(z,r,.979*r) for z,r in [(-.162,.49),(.085,.613),(.526,.729),(.86,.633),(1,.693)]],23,.01,1,.019)
 for j in range(5):
  r=.706+.042*sin(j*.97)
  cylinder('Greave',i,iron,.124+.169*j,.179,r,r*1.07,N=23,b=.02)
 ball('Kneecap',i,iron,(0,-.356,.994),(.685,.516,.172),10)
# Shore. Real displacement passes into the render data.
floor=-17.75
for i in range(106):
 x=rng.uniform(-21,21);y=rng.uniform(-8,17)
 if -5.5<x<3 and -6<y<4:continue
 h=rng.uniform(.082,.98)*(1 if y<6 else 1.84)
 sweep('Wet basalt',0,rock,[(floor+h*z,h*r,h*r*.81,x,y) for z,r in [(-.63,1.485),(.136,1.32),(.518,.759),(.713,.33)]],8,.044,1,.213,False)
water=setup_mat('Shore • water',(.031,.116,.138),.127,.5,.002)
pond=obj('Still water',[(-55,-55,floor),(55,-55,floor),(55,55,floor),(-55,55,floor)],[(0,1,2,3)],water)
print('ASSETS',len(s.objects),flush=True)
exec((base/'motion.py').read_text())
