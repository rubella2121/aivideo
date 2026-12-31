"""The Last Verdict / Thor. Use the original saved bust as the source of the skin mesh and UVs."""
from studio import *
from mathutils import Matrix,Vector
from functools import lru_cache
import bmesh
nr=np.random.default_rng(41514)
dst=out.parent/'thor'
dst.mkdir(exist_ok=True)
with bpy.data.libraries.load(str(out/'Thor.blend'),link=False) as (lib,append):
 append.objects=[n for n in lib.objects if 'portrait topology' in n]
face=append.objects[0];head.objects.link(face)
face.name='Thor   |   Facial sculpt   •   expression keys'
assert len(face.data.vertices)==4560
face.data.materials.clear()
bpy.context.view_layer.objects.active=face
face.select_set(True)
# Refine the original quad cage twice to carry secondary forms.
face.modifiers[0].levels=2
bpy.ops.object.modifier_apply(modifier=face.modifiers[0].name)
def coords(mesh):
 q=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',q)
 a=q.reshape(-1,3).astype(float);a[:,1]*=-1;return a
def pos(a):
 u=a.astype(np.float32);u[:,1]*=-1;return u.flatten()
basepts=coords(face.data)
def calc(grade):
 x,y,z=basepts.T.copy()
 ab=np.abs(x);sg=np.sign(x)
 def g(t,s=1):return np.exp(-(t/s)**2)
 def patch(x0,z0,sx,sz):return g(ab-x0,sx)*g(z-z0,sz)
 mask=np.clip((y+.47)*2.9,0,1)
 temple=np.clip((y+1.46)*1.2,0,1)
 # Angular ramus and masseter, wider chin, thickness behind the ears
 nx=x*(1+.068*temple*g(z-.61,.54)+.155*g(z+1,.399)*np.clip((y+1.14)*1.91,0,1))
 nx+=x*.143*g(z+1.70,.428)
 ny=y+.083*patch(.091,-1.148,.34,.204)*mask+.036*patch(.492,-.921,.17,.327)*mask
 ny+=.071*patch(.13,-1.636,.56,.348)
 nz=z-.013*patch(.246,-1.19,.37,.114)*mask
 nx+=sg*.026*patch(.56,-.202,.16,.169)*mask
 # zygomatic ridge and lower sulcus
 ny+=mask*(.067*patch(.46,-.259,.208,.127)-.031*patch(.517,-.54,.137,.147)+.024*patch(.218,-.415,.126,.195))
 # Dorsal deviation, tip and alar wings
 nx+=mask*(-.016*g(x,.145)*g(z+.239,.148)+.009*g(x,.15)*g(z+.402,.102)+sg*.019*patch(.097,-.332,.075,.209))
 ny+=mask*(.039*patch(.008,-.163,.127,.255)+.016*patch(.086,-.262,.077,.083)+.041*patch(.134,-.505,.061,.083)+.021*patch(.0,-.459,.097,.086))
 nz+=mask*.024*patch(.01,-.488,.11,.07)
 # Orbital pad, lowered glabella and compressed inner third of brow
 ridge=.137+.044*np.sin(5*ab)-.031*grade*g(ab-.14,.18)+.01*sg
 ridge11=.055+.14*z+.01*np.sin(26*z+sg*.4)
 dy=(.026+grade*.027)*patch(.202,ridge,.28,.089)+.028*patch(.443,.149,.12,.087)
 dy+=grade*(.029*patch(.126,.211,.063,.116)-.037*patch(ridge11,.232,.024,.133)-.015*patch(.003,.152,.019,.077))
 dy+=.032*patch(.282,.34,.305,.24)+.016*patch(.09,.37,.264,.192)
 dy+=.011*patch(.385,-.108,.175,.045)
 # deepen inner brow downwards without collapsing eye rim
 dz=-grade*.028*patch(.157,.133,.148,.071)+grade*.015*patch(.44,.09,.083,.085)
 dz+=.005*sg*g(z,.33)*g(ab-.3,.34)
 nx-=sg*mask*.011*grade*patch(.168,.179,.126,.075)
 # natural asymmetry, folds with rounded rim and shallow valley
 def fold(q,s,weight,gate):
  return weight*gate*(.425*g(q-s*1.1,s*1.07)-g(q,s*.68))
 for j,(height,center,reach) in enumerate([(.293,.156,.142),(.362,-.112,.246),(.419,.113,.239),(.474,-.152,.201),(.523,.063,.267)]):
  h=height+.016*np.sin(x*9.1+j*.59)+.006*np.sin(x*25+j*.43)+.004*np.sin(x*41+j*.87)-.31*x*x
  dy+=fold(z-h,.0205,(.012+.012*grade)*(1-.076*j),g(x-center,reach))
 # crow's feet and bags
 for j in range(3):
  dzf=-.047+(.008*np.sin(ab*30+j*.74))+(ab-.465)*(.24-.31*j)
  dy+=fold(z-dzf,.009,.0047,patch(.535,-.037,.087,.11))
 for j in range(2):
  lid=-.137+1.58*(ab-.323)**2-.035*j+.009*np.sin(18*ab+.22*sg)
  dy+=fold(z-lid,.014,.0029,patch(.347,-.134,.151,.091))
 dy+=fold(ab-(.212-.42*(z+.52)-.44*(z+.52)**2),.018,.014,patch(.286,-.68,.19,.187))
 dy+=.023*patch(.326,-.703,.11,.147)
 dz+=grade*.012*g(z+.828,.067)*g(x,.237)-grade*.019*patch(.271,-.754,.081,.076)
 dy+=.013*patch(.068,-.659,.034,.058)+.015*patch(.14,-.803,.167,.05)
 # Subtle healed vertical scar, interrupted by the eye
 wound=x-(.279+.153*z+.005*np.sin(25*z)+.002*np.sin(68*z))
 scar=(g(z-.359,.194)+.77*g(z+.218,.114))*np.clip((np.abs(z)-.1)*30,0,1)
 dy+=fold(wound,.016,.0115,scar)
 pigment=scar*g(wound,.007)
 # muted capillary flush and shadow over eye socket
 flush=.36*patch(.046,-.46,.164,.172)+.32*patch(.419,-.30,.212,.122)+.24*patch(.787,-.136,.117,.32)
 lip=patch(.065,-.79,.184,.061)*mask
 orbit=patch(.323,-.025,.23,.193)
 phil=patch(.086,-.664,.075,.052)
 tint=np.stack([.76+.29*flush+.091*lip-.17*orbit,.591-.223*flush-.22*lip-.151*orbit,.486-.14*flush-.104*lip-.065*orbit],axis=1)
 tint+=pigment[:,None]*[.141,.062,.043]
 tint*=np.clip(1-.38*patch(.335,.108+.075*np.sin(ab*4),.253,.049)*mask-.17*phil[:,None].reshape(-1),.66,1.07)[:,None]
 oil=.62*patch(.06,-.362,.168,.296)+.47*patch(.37,-.291,.22,.196)+.34*patch(.164,.32,.307,.273)
 return np.stack([nx,ny+dy*mask,nz+dz*mask],axis=1),tint,oil
calm,_,_=calc(0);scowl,tint,oil=calc(1)
face.data.vertices.foreach_set('co',pos(calm));face.data.update()
face.shape_key_add(name='Rest • uncompressed')
focus=face.shape_key_add(name='Judgment • corrugator and lip tension')
focus.data.foreach_set('co',pos(scowl));focus.value=1.0
mod=face.modifiers.new('Finish • facial quads','SUBSURF');mod.levels=1;mod.render_levels=1
field(face,tint,'Circulation');field(face,np.repeat(oil[:,None],3,axis=1),'Oil zones')
def region(m,k,x=-600,y=450):
 t=node(m,'VertexColor',x,y);t.layer_name=k;return t
def mult(m,a,b,amount,x,y,mode='MULTIPLY'):
 k=node(m,'MixRGB',x,y);k.blend_type=mode;k.inputs[0].default_value=amount;pipe(m,a,k,0,1);pipe(m,b,k,0,2);return k
def tex(m,k,space,x,y):
 t=node(m,'TexImage',x,y);t.image=bpy.data.images.load(str(base/'src'/k),check_existing=True);t.image.colorspace_settings.name=space;t.interpolation='Cubic';return t
skin=shader('01   /   Thor • dermis and windburn','ab735b',.498)
p=bs(skin);p.location=(620,200)
attr(p,'Specular IOR Level',.34);attr(p,'Subsurface Weight',.22);attr(p,'Subsurface Radius',(1,.367,.184));attr(p,'Subsurface Scale',.024);p.subsurface_method='BURLEY'
tone=tex(skin,'thorFace.png','sRGB',-1450,680)
mix=mult(skin,tone,region(skin,'Circulation',-1420,415),1,-1030,556)
speck=noise(skin,14,5,-1321,9);r=ramp(skin,speck,(.64,.57,.49),(1.068,1.073,1.1),-922,140,.24,.69)
spot=noise(skin,58,3,-851,-197)
stain=ramp(skin,spot,(.54,.303,.205),(1,1,1),-547,-132,.225,.356)
colormix=mult(skin,mult(skin,mix,r,.68,-550,535),stain,.51,-199,564);pipe(skin,colormix,p,0,'Base Color')
normal=tex(skin,'nrmFace.png','Non-Color',-1565,-985)
ng=node(skin,'NormalMap',-1177,-1002);attr(ng,'Strength',.53);pipe(skin,normal,ng,0,'Color')
prev=ng
for i,(f,st,dist) in enumerate([(52,.234,.0031),(163,.344,.0026),(403,.178,.0011)]):
 n=noise(skin,f,2,-1132+i*488,-572)
 q=node(skin,'Bump',-899+i*486,-973)
 attr(q,'Strength',st);attr(q,'Distance',dist)
 pipe(skin,n,q,0,'Height');pipe(skin,prev,q,0,'Normal');prev=q
pipe(skin,prev,p,0,'Normal')
oilm=region(skin,'Oil zones',-772,-29)
rough=mult(skin,ramp(skin,spot,(.362,)*3,(.62,)*3,-203,78,.224,.749),oilm,.13,95,47,'SUBTRACT')
pipe(skin,rough,p,0,'Roughness')
face.data.materials.append(skin)
bpy.context.view_layer.update()
d=face.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
tree=BVHTree.FromPolygons([v.co[:] for v in d.vertices],[v.vertices[:] for v in d.polygons])
@lru_cache(90000)
def front(x,z):
 q=tree.ray_cast((float(x),-2.,float(z)),(0.,1.,0.))[0]
 return -q.y if q else -2.3
def FP(x,z,b=.0):return np.array([x,front(x,z)+b,z])
def top(x,y):
 q=tree.ray_cast((float(x),-float(y),2.31),(0,0,-1))[0]
 return q.z if q else -1.87
def link_value(ob,datapath,controller,key,scale=1,offset=0,idx=-1):
 f=ob.driver_add(datapath,idx) if idx>=0 else ob.driver_add(datapath)
 f.driver.type='AVERAGE'
 var=f.driver.variables.new();var.type='SINGLE_PROP';var.name='dial'
 var.targets[0].id=controller;var.targets[0].data_path='["'+key+'"]'
 mod=f.modifiers.new(type='GENERATOR');mod.poly_order=1;mod.coefficients=[offset,scale]
def dial(obj,name,d,lo,hi):
 obj[name]=float(d);obj.id_properties_ui(name).update(default=float(d),min=float(lo),max=float(hi),description=name)
ctl=link('00    THOR    |    Portrait controls',None,sc.collection)
ctl.empty_display_size=.48
dial(ctl,'Expression',1,0,1);dial(ctl,'Gaze horizontal',0,-15,15);dial(ctl,'Gaze vertical',0,-8,9);dial(ctl,'Rain',0,0,1);dial(ctl,'Wind',0,0,1)
link_value(focus,'value',ctl,'Expression')
print('HEAD',len(face.data.vertices),len(face.data.polygons),flush=True)
# Multiscale facial relief is evaluated on the sculpt in head-local coordinates.
tc=node(skin,'TexCoord',-1825,-1462);xz=node(skin,'SeparateXYZ',-1586,-1425);pipe(skin,tc,xz,'Object','Vector')
combine=node(skin,'CombineXYZ',-1081,-1441)
for k,source in enumerate('XZ'):
 ma=node(skin,'Math',-1344,-1425-217*k);ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.5;ma.inputs[2].default_value=.50+.08*k
 pipe(skin,xz,ma,source,0);pipe(skin,ma,combine,0,k)
tx=tex(skin,'../work/north-relief.png','Non-Color',-828,-1416)
tx.extension='EXTEND'
pipe(skin,combine,tx,0,'Vector')
w=node(skin,'Bump',132,-1237);attr(w,'Strength',.74);attr(w,'Distance',.0132);pipe(skin,prev,w,0,'Normal');pipe(skin,tx,w,0,'Height');pipe(skin,w,p,0,'Normal')
