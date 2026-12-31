from garment import *
nr=np.random.default_rng(who+120531)
def tressmat(name,dark,mid,lit,rough=.41):
 mat=shader(name,mid,rough)
 q=node(mat,'HairInfo',-674,234)
 r=node(mat,'ValToRGB',-416,402)
 r.color_ramp.elements[0].color=rgba(dark);r.color_ramp.elements[1].color=rgba(lit)
 r.color_ramp.elements.new(.66).color=rgba(mid)
 pipe(mat,q,r,'Random','Fac')
 tint=node(mat,'ValToRGB',-413,21)
 tint.color_ramp.elements[0].color=(.36,.28,.27,1);tint.color_ramp.elements[0].position=.01;tint.color_ramp.elements[1].position=.36
 pipe(mat,q,tint,'Intercept','Fac')
 v=node(mat,'MixRGB',-83,242); v.blend_type='MULTIPLY';v.inputs[0].default_value=1;pipe(mat,r,v,0,1);pipe(mat,tint,v,0,2)
 pipe(mat,v,bs(mat),0,'Base Color')
 attr(bs(mat),'Specular IOR Level',.31);attr(bs(mat),'Anisotropic',.49);attr(bs(mat),'Sheen Weight',.044)
 return mat
def bundle(name,v,r,mat):
 q=bpy.data.hair_curves.new(name)
 ob=link(name,q,groom)
 q.add_curves([len(t) for t in v])
 u=np.concatenate(v).astype(np.float32);u[:,1]*=-1
 q.attributes['position'].data.foreach_set('vector',u.flatten())
 if 'radius' not in q.attributes:q.attributes.new('radius','FLOAT','POINT')
 q.attributes['radius'].data.foreach_set('value',np.concatenate(r).astype(np.float32))
 q.materials.append(mat);q.update_tag()
 return ob
def sample(v,m):
 v=np.asarray([v[0]]+v+[v[-1]])
 q=np.linspace(0,len(v)-3-.000001,m)
 k=np.floor(q).astype(int);t=(q-k)[:,None]
 a,b,c,d=(v[k+i] for i in range(4))
 return .5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t)
class Hair:
 def __init__(self):
  self.lines=[];self.rr=[]
 def add(self,v,r):
  self.lines.append(v);self.rr.append(r)
 def clump(self,path,n,spread=.032,r=.002,frizz=.007,segments=18,tip=.8):
  base=sample(path,segments)
  t=np.linspace(0,1,segments)[None,:,None]
  R=nr.normal(0,1,(n,1,1))
  sep=nr.normal(0,spread,(n,1,3))*np.maximum(.15,1-t**1.7)
  f=frizz*nr.uniform(.4,1.5,(n,1,1))
  s=nr.normal(0,1,(n,1,3))*f*np.sin(t*nr.uniform(9,25,(n,1,3))+R)
  u=nr.normal(0,1,(n,1,3))*spread*1.66*t*t*tip
  w=base[None]+sep+s+u+nr.normal(0,.19,(n,segments,3))*f
  lengths=(np.maximum(.42,np.minimum(1.48,.932+R*.26))*r*(.9+.19*np.sin(2.9*t))*(1-.97*t**3.6))[:,:,0]
  self.lines.extend(w);self.rr.extend(lengths)
 def save(self,name,mat):
  if len(self.lines):return bundle(name,self.lines,self.rr,mat)
def scalp():
 col=['492312','100f10','645963','141116'][who]
 # A fitted underlayer on the scalp keeps the parting attached to the skull.
 u=m[use]
 xx,yy,zz=u.T
 bottom=.694-.146*np.abs(xx)**1.52-.21*np.exp(-((np.abs(xx)-.72)/.16)**2)+np.minimum(0,yy+.14)*.89
 mask=(zz>bottom)&(yy<.23)
 ff1=ff[np.all(mask[ff],axis=1)]
 f=np.unique(ff1);v=np.zeros(len(u),int);v[f]=np.arange(len(f))
 z=u[f].copy();z[:,0]*=1.015;z[:,1]=z[:,1]*1.014+.009;z[:,2]=z[:,2]*1.014
 surf('Hairline • shadow',z,v[ff1].tolist(),shader('Undercoat',col,.781),groom,1)
def top(x,y):
 h=tree.ray_cast((x,-y,2.4),(0,0,-1))[0]
 return h[2] if h else .71
def locks():
 scalp()
 main=Hair();fine=Hair();bang=Hair()
 silver=who==2;short=who in [1,3];swept=who in [0,1]
 rad=[.828,.795,.715,.734][who];tall=[1.19,1.19,1.168,1.133][who]
 mat=tressmat('Groom • strands',*[
  ('250e09','752f17','cc7641'),('050506','171315','513932'),('545474','d4cfe2','fffaf0'),('040509','17141a','413135')][who])
 for side in [-1,1]:
  # layered part, parietal ridge and lengths
  for i in range(116):
   f=(i+.48)/116
   y=.094-1.91*f
   rootx=G(-.07 if who==1 else -.18 if who==3 else 0,.056 if swept else .029)
   z=top(rootx,y)
   xx=rad*sin(.91+1.68*f)*side; amp=U(.98,1.21)
   front=y-.15*f
   a=U(.036,.192)
   sweep=(side*.066 if short else .181)
   v=[(rootx,y,z-.044),(rootx+.171*side,y+.108*(1-f),z+a),(.51*xx,front+.021,z+a-.054),(xx*.884,front-.142,z*.76+a),(xx*1.13*amp,front-.336,.33+.07*sin(i*2))]
   if who==3:
    v[1]=(rootx+.16*side,y+.064,z+.083);v[2]=(.43*xx,y,z+.049);v[3]=(xx*.891,y-.184,z*.79+.037)
   if short:
    end=U(-1.22,-.566) if f>.21 else U(-.72,-.31)
    for j in range(1,5):
     q=j/4
     v.append((side*(abs(xx)*amp+.063*cos(i+q*5)+.14*sin(i+q*1.6)*q),front-.346-.327*q+.09*cos(i*5+q*5),.33*(1-q)+end*q))
   else:
    end=U(-3.38,-2.14)
    arc=U(.34,1.64) if who==0 else U(-1.15,.22)
    for j in range(1,9):
     q=j/8
     v.append((xx*1.11*amp+side*(.183*q+.064*sin(i+q*9))+arc*q**1.43,front-.32-.23*q+.14*sin(q*7+i*3),.35*(1-q)+end*q))
   main.clump(v,30,.029,.00236,.0073,24 if short else 30)
   fine.clump(v,4,.048,.00091,.021,28)
  # Temple roots and flyaways
  for i in range(68):
   f=(i+.41)/68
   x=side*(.057+.648*f)
   z=(.723-.17*f-.12*f**4)+G(0,.038)+.022*sin(21*f)
   y=front_at=frontfn(x,z)
   if y<-.52:continue
   v=[(x,y-.034,z),(x+.055*side,y+.052,z+.114),(x*1.139,y+.003,z+.168),(.835*side*rad+.105*x,-.24-.33*f,.775-.39*f),(.914*side,-.747,.334+U(-.14,.27)),(side*.83,-1.223,-.205+U(-.27,.23))]
   if who==0:
    v[3]=(x+.149*side,y-.457,z+.384-.17*f)
    v[4]=(side*(.86+.17*f),-1.08,.617-.42*f)
    v+=[(side*1.075+U(-.27,.33),-1.75,U(-1.31,-.35))]
   if who==2:
    v[3]=(.76*side,-.083,.598-.23*f)
    v[4]=(.95*side,-.21,.075)
    v[5]=(.99*side+G(0,.11),-.273,-.46+U(-.24,.17))
    v.extend([(side*1.22+G(0,.1),-.34,-1.26),(side*1.36-.5,-.48,-2.49)])
   if who==3:
    v[4]=(.825*side,-.41,.031);v[5]=(.79*side,-.17,-.47)
   main.clump(v,19,.019,.00191,.0056,20)
   fine.clump(v,2,.032,.00096,.013,19)
  if who in [1,2,3]:
   for i in range(31):
    f=(i+.2)/31;x=side*(.64+.089*f);y=-.18-.29*f;length=U(.61,1.28)
    v=[(x-.076*side,y,.48),(x+.146*side,y-.018,.33),(x+.136*side,y-.067,.015),(x+.08*side,y+.03,-.38),(x+.025*side,y+.15,-length)]
    if who==2:v.extend([(x+.164*side,y-.048,-1.4),(x+.38*side,y-.171,-2.13),(x+.25*side,y-.08,-3.25)])
    main.clump(v,20,.021,.00196,.006,20)
  if who==1:
   for j in range(33):
    f=U(.31,.71);x=f*side;z=U(.56,.81);r=G(0,.036)
    v=[(x,-.35,z), (side*.638,.06,z+.25), (side*.754,.041,.62), (side*(.71+r),-.054,.38), (side*(.626+r),.086,.19), (side*(.766+r),.057,-.128)]
    bang.clump(v,18,.017,.0019,.006,19)
 if who==1:
  for i in range(39):
   r=G(0,.067)
   x=U(-.43,.37)
   v=[(x,-.33,1.048),(x-.16,.102,1.16+r),(x-.072,.34,1.047+r),(x+.095,.419,.883+r),(x+.123,.438,.672+r),(x+.022,.435,.52+r)]
   if i%4==1:v.extend([(x-.021,.388,.322),(x+.066,.432,.143+.71*r)])
   if x<-.275:v[3:]=[(-.612,.26,.826),(-.758,.093,.351+r),(-.673,.083,.063+r)]
   bang.clump(v,21,.025,.00177,.005,22)
 if who==3:
  for i in range(75):
   u=i/74;end=U(.152,.521) if abs(u-.5)<.36 else U(-.33,.17)
   a=-.603+1.25*u
   v=[(-.34+.56*u,-.312,.942),(-.305+.623*u,.064,1.008),(.75*a,.26,.856),(.82*a,.352-.47*a*a,.61),(a-.042,.393-.684*a*a,end+.116),(a+.029,.436-.71*a*a,end)]
   bang.clump(v,19,.019,.00193,.0054,19)
 if who==2:
  for side in [-1,1]:
   for i in range(14):
    a=G(0,.092)
    v=[(.066*side,.07,.796),(.32*side,.18,.921),(.61*side,.17,.682),(.739*side,.146+a,.21),(.68*side,.159+a,-.29),(.84*side,.20+a,-.96),(1.08*side,.27+a,-1.71),(1.31*side,.03+a,-2.11)]
    bang.clump(v,8,.018,.00155,.0089,28)
 main.save('01 | Crown and lengths',mat);fine.save('02 | Flyaways',mat);bang.save('03 | Face framing',mat)
frontfn=front
if who<4:locks()
def whiskers():
 copper=tressmat('Fen copper • beard','1f0b07','812f11','de8243',.443)
 a=Hair()
 for s in [-1,1]:
  # Sideburns fan forward to join the ropes at the jaw
  for i in range(145):
   u=rnd()
   x=s*(.226+.527*u)
   z=-.754+.428*(u**1.15)+U(-.247,.051)+.026*sin(14*u)
   if u>.83:z+=.17*rnd()
   p=FP(x,z,-.007);w=U(.11,.38);end=U(-1.95,-1.39)-.196*(1-u)
   if p[1]<-.872:continue
   v=[p,p+[s*.027,.047,-.063],[x+s*.065,p[1]+.123,z-.259],[x+s*.051,.33-.59*u+.06*sin(i),-1.09],[x*.85+s*.06,.471-.405*u+.091*sin(i*3),-1.32],[.707*x+.07*sin(i*3),.63-.18*u,end],[x*.1+G(0,.064),.77+U(-.075,.11),-2.04]]
   a.clump(v,21,.017,.0023,.015,23,.49)
  for i in range(90):
   x=U(.01,.463)*s;z=U(-1.11,-.85)
   p=FP(x,z,-.006)
   v=[p,p+[0,.112,-.057],[x*1.04,.54+G(0,.041),-1.24],[x*.83+.046*sin(i),.59+G(0,.058),-1.446],[x*.802+G(0,.056),.71+G(0,.061),-1.754],[x*.225+G(0,.046),.863+G(0,.05),-2.13]]
   a.clump(v,24,.02,.0026,.0116,22,.52)
  for i in range(52):
   x=U(.003,.185)*s;z=U(-.713,-.586)
   p=FP(x,z,-.014)
   v=[p,p+[s*.031,.087,-.027],[x+s*.111,.465+G(0,.025),-.706],[x+s*.213,.427+G(0,.025),-.82],[x+s*.262,.424+G(0,.026),-1.089],[x+s*.246,.63+G(0,.053),U(-1.63,-1.27)]]
   a.clump(v,25,.012,.00191,.0065,23,.72)
  for i in range(27):
   x=s*U(.69,.78);p=FP(x,U(-.235,.28),-.012)
   v=[p,[x,-.232,-.26],[x+.042*s,-.318,-.67],[x*.938,-.16,-.981],[x*.924,-.14,-1.21]]
   if p[1]>-.66:a.clump(v,21,.017,.00172,.011,18)
 # Three gathered tresses
 for i in range(3):
  for j in range(28):
   dx,dy=G(0,.046),G(0,.036)
   v=[]
   for u in np.linspace(0,1,22):
    phase=pi*4.67*u+2.09*i
    v.append((.027+.049*u+.132*(1-.46*u)*sin(phase)+dx,.828+.19*u+.073*cos(phase*2)+dy,-1.87-1.39*u))
   a.clump(v,18,.026,.00221,.0065,36)
 a.save('04 | Flax and copper • beard',copper)
 for t in [.11,.148,.58]:
  c=(.023+.049*t,.827+.19*t,-1.87-1.39*t)
  line('Torc',[(c[0]+.246*cos(i),c[1]+.209*sin(i),c[2]+.019*cos(i)) for i in np.linspace(0,2*pi,70)],.031,gold)
 # fur on mantle
 fur=Hair()
 for s in [-1,1]:
  for j in range(140):
   u=rnd()
   root=np.array([s*(.64+1.89*u),U(-.61,.31),-1.413-.431*u])
   end=root+np.array([s*U(.36,.74),U(.13,.29),U(-.51,-.21)])
   fur.clump([root,(root+end)*.5+[0,.035,.132],end],15,.065,.0028,.014,10)
 fur.save('05 | Sable mantle',tressmat('Guard hairs','0a0807','282222','6b5343',.6))
def stubble():
 a=Hair()
 for i in range(20771):
  x=U(-.74,.74); z=U(-1.29,-.315)
  if z>-.83+.55*abs(x)+U(-.08,.034) and not (abs(x)<.24 and -.691<z<-.56):continue
  if abs(x)<.282 and -.851<z<-.697:continue
  if (z+.4)**2+.81*x*x>.73:continue
  p=FP(x,z,.0008)
  if p[1]<-.35:continue
  w=np.array([x*.019,.013+G(0,.006),-U(.005,.019)])*U(.55,1.43)
  a.add([p,p+w*.5,p+w],[.00106,.00087,.00011])
 a.save('04 | Two-day stubble',tressmat('Stubble','0c0807','2b1911','583221'))
if who==0:whiskers()
if who==1:stubble()
