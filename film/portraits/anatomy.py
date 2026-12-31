from functools import lru_cache
from studio import *
m=shapes.make(who)
x,h,z=m.T
# Anatomical asymmetry in upper lip, brows, nasal root and masseter
m[:,2]+=(.014*np.tanh(x*8)*np.exp(-((z+.76)/.13)**2)+.018*np.tanh(x*7)*np.exp(-((z-.18)/.082)**2))*np.clip((h-.075)*10,0,1)
m[:,0]+=.014*np.exp(-((z+.21)/.19)**2-(x/.12)**2)*np.clip(h*4,0,1)
# strengthen the brow and pinch the glabella
q=np.exp(-((z-.155)/.098)**2-(x/.47)**2)*np.clip(h*7,0,1)
m[:,1]+=q*np.asarray([.071,.033,.02,.022,.044])[who]
m[:,2]-=q*np.exp(-(x/.23)**2)*[.057,.037,.019,.043,.02][who]
if who!=4:
 # Level the upper eyelid against the iris and deepen the orbital rim.
 q=np.exp(-((abs(x)-.33)/.160)**6-((z+.014)/.079)**4)*np.clip((h-.051)*13,0,1)
 m[:,2]-=q*((z+.024)*[.38,.215,.422,.296][who]+.004)
 m[:,1]+=.004*q
 m[:,1]+=.014*np.exp(-((abs(x)-.29)/.21)**2-((z+.112)/.053)**2)*np.clip(h*9,0,1)
if who==4:
 q=np.exp(-((abs(x)-.342)/.175)**6-((z+.023)/.092)**4)*np.clip((h-.061)*13,0,1)
 m[:,2]-=.99*q*(z+.013)
 m[:,1]+=.031*q
p=shapes.polys
p=p[np.all(m[p[:,:,0],2]>-2.49,axis=1)]
use=np.unique(p[:,:,0]);fill=np.zeros(len(m),int);fill[use]=np.arange(len(use))
ff=fill[p[:,:,0]]
def image_map(mat,file,space,x,y):
 n=node(mat,'TexImage',x,y);n.image=bpy.data.images.load(str(base/'src'/file),check_existing=True);n.image.colorspace_settings.name=space;n.interpolation='Cubic'
 return n
def make_skin():
 if who==4:
  b=patina('Fired clay • amber patina','421c13','bb7041',.45,.46,5,62,.0054)
  return b
 mat=shader('Complexion | '+hero,'9a604a',.49)
 b=bs(mat);attr(b,'Specular IOR Level',.31);attr(b,'Subsurface Weight',.168);attr(b,'Subsurface Radius',(1,.41,.21));attr(b,'Subsurface Scale',.027)
 b.subsurface_method='BURLEY'
 skin=image_map(mat,['thor','soldier','mara','mechanic'][who]+'Face.png','sRGB',-862,590)
 mult=node(mat,'MixRGB',-448,644);mult.blend_type='MULTIPLY';mult.inputs[0].default_value=1;mult.inputs[2].default_value=rgba([(.735,.54,.463),(.827,.615,.483),(.8,.708,.68),(.961,.773,.68)][who]);pipe(mat,skin,mult,0,1)
 c=noise(mat,23,6,-1025,195);r=ramp(mat,c,(.53,.35,.24),(1.14,1.1,1.09),-680,228,.31,.68)
 freckles=node(mat,'MixRGB',-127,533);freckles.blend_type='MULTIPLY';freckles.inputs[0].default_value=.69;pipe(mat,mult,freckles,0,1);pipe(mat,r,freckles,0,2);pipe(mat,freckles,b,0,'Base Color')
 rough=ramp(mat,c,(.31,.31,.31),(.59,.59,.59),-286,123,.24,.72);pipe(mat,rough,b,0,'Roughness')
 sm=grain(mat,174,.49,.0033)
 q=noise(mat,61,4,-985,-710);k=node(mat,'Bump',-344,-676);attr(k,'Strength',.29);attr(k,'Distance',.0036);pipe(mat,q,k,0,'Height');pipe(mat,k,sm,0,'Normal')
 if who<2:
  nm=image_map(mat,'nrmFace.png','Non-Color',-1180,-1182);im=node(mat,'NormalMap',-635,-1042);attr(im,'Strength',.39);pipe(mat,nm,im,0,'Color');pipe(mat,im,k,0,'Normal')
 return mat
face=surf(hero+' • portrait topology',m[use],ff.tolist(),make_skin(),head,2)
uv=face.data.uv_layers.new(name='MakeHuman')
uv.data.foreach_set('uv',np.array(shapes.uv[p[:,:,1]],np.float32).flatten())
bpy.context.view_layer.update()
d=face.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
tree=BVHTree.FromPolygons([v.co[:] for v in d.vertices],[v.vertices[:] for v in d.polygons])
@lru_cache(maxsize=120000)
def front(x,z):
 q=tree.ray_cast((float(x),-2.,float(z)),(0.,1.,0.))
 return -q[0].y if q[0]!=None else -.66
def FP(x,z,b=.0018):return np.array([x,front(x,z)+b,z])
def nearest(a):
 p,n,_,_=tree.find_nearest(V(a));return raw(p),raw(n)
def iris(side):
 ep=m[shapes.indices('helper-'+('l' if side==1 else 'r')+'-eye')]
 ctr=ep.mean(0)
 rad=(ep.max(0)-ep.min(0))/2
 ctr[2]+=(-.021,-.019,-.009,-.013,-.019)[who];ctr[1]+=-.015 if who==4 else .007
 rr=rad*np.array([1.00,.995,1.0]);C=96
 a0=[.196,-.233,.129,-.206,.015][who]-.035*side
 b0=(-.132,-.028,.003,.002,-.057)[who]
 name=('L' if side>0 else 'R')+' • '
 color=[(.087,.234,.282),(.108,.037,.013),(.054,.085,.078),(.071,.023,.007),(.84,.32,.026)][who]
 mat=shader(name+'wet cornea',(.7,.65,.61),.181)
 at=node(mat,'VertexColor',-320,460);at.layer_name='pigment';pipe(mat,at,bs(mat),0,'Base Color');attr(bs(mat),'Coat Weight',.64);attr(bs(mat),'Coat Roughness',.102)
 pts=[];fs=[];data=[]
 for i,a in enumerate(np.r_[np.linspace(.001,.55,34),np.linspace(.61,pi-.0001,48)]):
  for j in range(C):
   b=2*pi*j/C;u=sin(a)*cos(b);v=sin(a)*sin(b);r=a/.388
   g=cos(a)+.049*exp(-((a/.34)**3))
   u,g=cos(a0)*u+sin(a0)*g,cos(a0)*g-sin(a0)*u
   v,g=cos(b0)*v+sin(b0)*g,cos(b0)*g-sin(b0)*v
   pts.append(ctr+rr*[u,g,v])
   f=np.array([.417,.348,.302])*(.55+.45*exp(-((r-1)/.57)**2))
   if r<1.06:
    glint=(.86+.28*sin(b*49)+.19*cos(b*29+1.67*r)+.21*sin(b*18+r*5)+U(-.18,.18))*(.32+.85*sin((r-.21)*pi*1.26)**2)
    f=np.array(color)*glint+np.array([.175,.066,.011])*exp(-((r-.55)/.16)**2)
    if r>.88:f*=.25
    if r<.402:f=np.array([.003,.002,.0016])
   data.append(f)
   if i:
    k=(i-1)*C+j;l=(i-1)*C+(j+1)%C;fs.append((k,k+C,l+C,l))
 eye=surf(name+'iris and limbal ring',pts,fs,mat,eyes,1)
 field(eye,data)
 if who==4:pipe(mat,at,bs(mat),0,'Emission Color');attr(bs(mat),'Emission Strength',.21)
def edge(side):
 l='l' if side>0 else 'r';arr=[]
 for upper in [True,False]:
  e=m[shapes.indices('helper-'+l+'-eyelashes-'+('2' if upper else '1'))]
  # eyelash bases track the curvature of the lid
  for k in range(102 if upper else 46):
   t=U(.08,.934); x=side*(.208+.271*t)*([1.027,1,.962,.957,1.03][who])
   ref=e[np.argsort(abs(e[:,0]-x))[:6]]
   z=np.percentile(ref[:,2],30 if upper else 69)+(.001 if upper else -.011)
   y=front(x,z)
   if y<.075 or y>.24:continue
   origin=np.array([x,y,z])
   length=U(.042,.081)*(1 if upper else .56)*(.88 if who<2 else 1.17)
   tip=origin+np.array([side*(.07+.74*t+G(0,.078)),.67,(1 if upper else -1)*(.41+t*.28+G(0,.08))])*length
   mid=origin+np.array([.063*side,.58,-.1 if upper else -.34])*length
   arr.append(([origin,mid,tip],(.00165,.00105,.00008)))
 if arr:curves(l+' • lashes',arr,shader(l+' • lashes','1b1012',.53),eyes,0,'NURBS')
def brow(side):
 paths=[]
 for i in range(705 if who==0 else 465):
  t=U(0,1)
  thick=.037*(.89+.29*sin(5*t))*(1-.54*t**3)*(1 if who<2 else .73)
  x=side*(.094+.502*t)
  z=.119+.073*sin(2.31*t)-.073*t**5+(.014 if side>0 else -.014)+(.045 if who==2 else .021 if who==3 else -.047 if who==0 else .0)+G(0,.52)*thick
  points=[FP(x+side*k*(.033+.068*t),z+k*(.017+.03*(1-t)-.046*t**3)+.008*sin(k*3),.002+.008*sin(2.3*k)) for k in [0,.38,.72,1.]]
  r=U(.00088,.00235)
  paths.append((points,[r*.37,r,r*.69,r*.05]))
 curves(('Right' if side<0 else 'Left')+' • brow',paths,shader('Sable',['4f2211','1c1413','332223','181115'][who],.57),groom,0,'NURBS')
for side in [-1,1]:
 iris(side)
 if who!=4:edge(side);brow(side)
