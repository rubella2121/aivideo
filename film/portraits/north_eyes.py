from north import *
def weteye(side):
 # Pigmented eye, subtly steeper corneal cap, common finite focal distance
 c=np.array([side*.351,.011,-.034+side*.0049])
 n=156
 pupil=shader('Pupil • deep brown','110b07',.162)
 limbus=shader('Iris • fjord blue','44555a',.194)
 white=shader('Sclera • warm shadow','c19987',.27)
 for mat in (pupil,limbus,white):
  pipe(mat,region(mat,'Stroma'),bs(mat),0,'Base Color')
  attr(bs(mat),'Coat Weight',.45)
  attr(bs(mat),'Coat IOR',1.376);attr(bs(mat),'Coat Roughness',.122)
  attr(bs(mat),'Specular IOR Level',.34)
 verts=[];pol=[];rgb=[];ids=[]
 fib=nr.uniform(.74,1.32,n)
 for i,a in enumerate(np.r_[np.linspace(.0003,.406,34),np.linspace(.43,1.5,22),np.linspace(1.63,pi-.0008,12)]):
  r=a/.337
  for j in range(n):
   b=j*2*pi/n
   s=sin(a);u=s*cos(b);v=s*sin(b)
   h=cos(a)+.049*exp(-(r**3.36))
   # The axes converge on a distant opponent.
   yaw=-.127-side*.019
   u,h=cos(yaw)*u+sin(yaw)*h,cos(yaw)*h-sin(yaw)*u
   pitch=-.033
   v,h=cos(pitch)*v+sin(pitch)*h,cos(pitch)*h-sin(pitch)*v
   verts.append(np.array([u,h,v])*[.176,.174,.168])
   f=(.78+.14*cos(17*b+.73*sin(9*r))+.19*cos(48*b+r*3))*fib[j]
   color=np.array([.307,.242,.205])*(1-.49*exp(-((r-1.04)/.46)**2))
   color[1:]*=1-.132*max(0,cos(b*23+3.5*sin(r*4)))**32
   ix=0
   if r<1.047:
    color=(np.array([.069,.116,.135])*(.87+.26*sin(8*r+.4))*f+np.array([.12,.071,.019])*exp(-((r-.483)/.128)**2)*f)
    color*=.222+.778*min(1,(1.045-r)*8.85)
    ix=1
   if r<.398:color=np.array([.002,.0018,.002]);ix=2
   rgb.append(color)
   if i:
    k=(i-1)*n+j;l=(i-1)*n+(j+1)%n
    pol.append((k,k+n,l+n,l));ids.append(ix)
 eye=surf(('L' if side>0 else 'R')+' • rain-grey eye',verts,pol,white,eyes,1)
 eye.location=V(c);eye.data.materials.append(limbus);eye.data.materials.append(pupil)
 eye.data.polygons.foreach_set('material_index',np.array(ids,np.int32))
 field(eye,rgb,'Stroma')
 link_value(eye,'rotation_euler',ctl,'Gaze horizontal',pi/180,0,2)
 link_value(eye,'rotation_euler',ctl,'Gaze vertical',-pi/180,0,0)
 # eyelid margins fitted by tracing the inner rim of the evaluated mesh
 rim=shader('Tear meniscus','996557',.173);attr(bs(rim),'Coat Weight',.36)
 lash=shader('Cilia','271713',.64)
 arr=[];edge=[];upper=[]
 for t in np.linspace(.01,.99,78):
  x=side*(.239+t*.257)
  center=-.038+.005*side
  if front(x,center)>0:continue
  def margin(d):
   z=center
   for _ in range(24):
    z+=d*.002
    if front(x,z)>.0:break
   return FP(x,z+d*.002,.0013)
  lo=margin(-1);hi=margin(1)
  edge.append(lo);upper.append(hi)
  for j in range(2):
   q=hi if j==0 else lo
   if t<.07 or (j==1 and rnd()<.52):continue
   amount=U(.026,.05)*(.62 if j else 1)
   tip=q+np.array([side*(.09+.64*t),.76,.17 if not j else -.61])*amount
   mid=q+np.array([.084*side,.47,-.217 if not j else -.37])*amount
   arr.append(([q,mid,tip],[.00125,.00092,.00011]))
 line('Lower lid • reflected edge',edge,.00173,rim,eyes,2)
 line('Lash base',upper,.00216,lash,eyes,1)
 curves('Lashes',arr,lash,eyes,0,'NURBS')
def brows(s):
 arr=[];calms=[]
 def spec(x,z,b):return FP(x,z,b)
 for j in range(1010):
  r=rnd();t=rnd()
  x0=s*(.059+.488*t);th=.042*(1-.52*t**2)
  z0=.051+.073*sin(2.04*t)-.061*t**4+.006*s+G(0,.53)*th
  extent=U(.68,1.31)
  trace=[];rel=[]
  for k in [0,.25,.55,.8,1]:
   x=x0+s*extent*(.014+.094*t)*k
   z=z0+extent*k*(.048-.072*t-.035*t**4)+.014*sin(k*pi)+.015*sin(29*r)*k
   trace.append(spec(x,z,-.002+.014*sin(2.36*k)+.014*r*k))
   rel.append((0,.031*exp(-((abs(x)-.25)/.257)**2),.026*exp(-((abs(x)-.14)/.175)**2)))
  thick=U(.00099,.00231)
  arr.append((trace,np.array([.36,1,.94,.76,.054])*thick));calms+=rel
 o=curves('Brow • weathered umber',arr,shader('Umber','382017',.588),groom,0,'NURBS')
 o.shape_key_add(name='Tense');k=o.shape_key_add(name='Lift inner brow')
 for v,a in zip(k.data,calms):v.co+=Vector(a)
 link_value(k,'value',ctl,'Expression',-1,1)
for s in [-1,1]:weteye(s);brows(s)
