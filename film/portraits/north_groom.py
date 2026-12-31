from north_eyes import *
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
def wind_modifier(ob,offset):
 att=ob.data.attributes.new('Gale','FLOAT_VECTOR','POINT')
 att.data.foreach_set('vector',pos(offset))
 g=bpy.data.node_groups.new('Gale   /   weighted tips','GeometryNodeTree')
 for io in ('INPUT','OUTPUT'):g.interface.new_socket(name='Geometry',in_out=io,socket_type='NodeSocketGeometry')
 n=g.nodes.new('NodeGroupInput');n.location=(-372,152)
 output=g.nodes.new('NodeGroupOutput');output.location=(342,108)
 read=g.nodes.new('GeometryNodeInputNamedAttribute');read.data_type='FLOAT_VECTOR';read.inputs['Name'].default_value='Gale';read.location=(-510,-118)
 scale=g.nodes.new('ShaderNodeVectorMath');scale.operation='SCALE';scale.location=(-208,-97)
 move=g.nodes.new('GeometryNodeSetPosition');move.location=(83,142)
 g.links.new(n.outputs[0],move.inputs[0]);g.links.new(move.outputs[0],output.inputs[0]);g.links.new(read.outputs[0],scale.inputs[0]);g.links.new(scale.outputs[0],move.inputs['Offset'])
 link_value(scale.inputs['Scale'],'default_value',ctl,'Wind')
 ob.modifiers.new('Wind • root lock','NODES').node_group=g
# Use hierarchical clumps and small variation within each clump.
class Swell(Hair):
 def __init__(self):
  super().__init__();self.offset=[]
 def tuft(self,pts,end,n,sigma,r,amp,length=29,rootspread=.74):
  h=sample(pts,length)
  d=sample(end,length)-h if end is not None else np.zeros_like(h)
  t=np.linspace(0,1,length)[None,:,None]
  for j in range(max(1,n//13)):
   k=min(n,13)
   sub=nr.normal(0,sigma*.69,(1,1,3))
   var1=nr.normal(0,1,(1,1,3))*amp*np.sin(t*U(8,18)+U(-3,3))
   var2=nr.normal(0,1,(k,1,3))*.27*amp*np.sin(t*nr.uniform(10,26,(k,1,1))+nr.uniform(-3,3,(k,1,1)))
   lengthfactor=nr.normal(.96,.144,(k,1,1))
   radius=np.clip(lengthfactor,.57,1.31)*r*(1-.954*t**4.1)
   sep=(sub+nr.normal(0,sigma*.58,(k,1,3)))*(rootspread+(1-rootspread)*np.sin(t*pi))*(1-.72*t**3)
   y=h[None]+sep+(.117+.883*t**.56)*(var1+var2)+nr.normal(0,.045*amp,(k,length,3))
   y+=nr.normal(0,1,(k,1,3))*t**4*sigma*.89
   self.lines.extend(y);self.rr.extend(radius[:,:,0])
   if end is not None:self.offset.append(np.broadcast_to(d,(k,length,3)))
 def save(self,name,mat):
  obj=super().save(name,mat)
  if len(self.offset):wind_modifier(obj,np.concatenate([x.reshape(-1,3) for x in self.offset]))
  return obj
def waves():
 hair=tressmat('Copper • wild auburn','1b0e0a','562819','a45e39',.487)
 glints=tressmat('Copper • sun lightened','2f1910','693822','b37750',.469)
 main=Swell();fine=Swell();temples=Hair()
 # fan from an uneven receding line, swept away from the eyes
 for s in (-1,1):
  for i in range(102):
   u=(i+rnd())/102
   x=s*(.006+.712*u)
   z=.693+.04*sin(5.51*u)-.192*u**2+.024*cos(17*u+.76*s)+G(0,.02)
   y=front(x,z)
   if y<-.655:continue
   lift=U(.019,.179)
   swept=s*U(.037,.23)
   a0=[(x,y-.039,z-.033),(x+.16*swept,y+.025,z+lift*.41),
       (x+.53*swept,y-.069,z+.108+lift*.59),(x+.96*swept,y-.27,z+.261+lift*.87-.095*u),
       (s*(.172+.621*u)+swept*.85,-.65-.112*u,z+.411+lift-.367*u)]
   b=U(.84,1.079);w=U(-.118,.118)
   a0.extend([(s*b*(.501+.44*u),-1.18+.19*u,1.115-.613*u+lift*.66),(s*b*(.706+.34*u),-1.64+.598*u,.632-.448*u+w)])
   n=U(2.17,3.81);v=U(1.58,3.32);phase=i*.61+U(-1.,1.)
   a=a0[:];gale=a0[:]
   toss=U(.05,2.38)
   for j in range(1,11):
    t=j/10;w1=sin(phase+9.6*t+t*t*3.5);w2=cos(phase+8.77*t+3*t*t)
    h=a0[-1]
    a.append((h[0]+s*(.14*t+.078*w1),h[1]-.311*t+.093*w2,h[2]-n*t))
    if s>0:
     gale.append((h[0]+v*t**1.23+.168*w1,-1.33-.28*t+.33*w2+.197*u,h[2]+.26*sin(t*5.4+phase)-t*t*toss+.15*t))
    else:
     gale.append((h[0]+.113*w1-.112*t+.517*t*t,h[1]-.373*t+.191*w2,h[2]-n*t*.937))
   main.tuft(a,gale,52,.035,.00163,.027,38)
   fine.tuft(a,gale,5,.049,.00091,.034,34)
  # Temporal strands grow above and behind the ear
  for j in range(65):
   u=(j+rnd())/65
   x=s*(.596+.147*(u**.51));z=.52-.656*u+G(0,.037)
   y=front(x,z)
   if y<-.867:continue
   h=U(.02,.157)
   a=[(x,y-.033,z),(x+.059*s,y-.088,z+.042+h*.34),(s*(.779+.062*u),y-.294,z+h),(s*U(.826,.929),-.737,z+.16+h*.64),(s*U(.891,1.048),-1.033,z+.151)]
   b=a.copy();start=a[-1];drop=U(2.63,3.4);extent=U(1.5,3.32)
   rot=U(.02,pi*2);lift=U(-2.56,.37)
   for k in range(1,11):
    t=k/10;u1=.096*sin(t*9+rot+.73*t*t);u2=.116*cos(t*8+rot)
    base1=(start[0]+s*(u1+.258*t),start[1]+u2-.417*t,start[2]-drop*t+.061*u1)
    a.append(base1)
    if s<0:b.append((base1[0]-.135*t,base1[1]-.29*t,base1[2]+.421*t))
    else:b.append((start[0]+extent*t+u1*1.23,start[1]+.37*t+u2*2,start[2]+2.43*u1+lift*t-.45*t*t+.071*sin(t*17+rot)))
   main.tuft(a,b,39,.039,.00152,.015,35)
   fine.tuft(a,b,6,.027,.00084,.038,32)
  # locks over the occipital bone and the nape
  for j in range(92):
   u=(j+rnd())/92
   x=s*(.009+.686*u);y=U(-1.48,-.225)
   z=top(x,y)
   if z<.21:continue
   arch=U(.08,.17)
   a=[(x,y,z-.038),(x+s*.091,y-.11,z+arch*.62),(x+s*.142,-1.14,z+arch),(x+s*.158,-1.69,.908-.552*u*u),(x+s*.164,-2.023+.3*u,.46-.255*u)]
   b=a[:];p=a[-1];drop=U(2.88,4.234);fall=U(-3.6,-1.02);ext=U(.41,2.34);w=U(0,6.28)
   for k in range(1,11):
    t=k/10;cx=p[0]+s*(.083*sin(t*11+w)+.211*t);cy=p[1]+.103*cos(9*t+w)-.207*t
    a.append((cx,cy,p[2]-t*drop))
    b.append((cx+ext*t**1.4,cy+.242*t,p[2]+fall*t+.113*sin(w+10*t)))
   main.tuft(a,b,39,.044,.00169,.021,34)
  for i in range(268):
   u=rnd()
   x=s*(.014+.682*u)
   z=.692+.04*sin(5.51*u)-.192*u**2+.024*cos(17*u+.76*s)+G(0,.043)
   p=FP(x,z,-.009)
   if p[1]<-.46:continue
   k=U(.68,1.74)
   temples.clump([p,p+[s*.031,0,.042*k],p+[s*.082,-.033,.093*k],p+[s*.135,-.13,.164*k]],4,.0042,.00082,.004,10)
  for i in range(5):
   ix=.307+.054*i+U(-.03,.041)
   a=[FP(s*ix,.69,-.051),FP(s*(ix+.029),.674,.053),FP(s*(ix+.068),.56,.033),FP(s*(ix+.074),.477,.022),FP(s*(ix+.045),.396,.038)]
   a+=[FP(s*(ix+.091),.314,.035),FP(s*(ix+.103),.249,.021)]
   if min(q[1] for q in a)<-.583:continue
   temples.clump(a,2 if i%2 else 4,.0038,.00085,.002,20)
 # Outer group follows the line of the crown in longer arcs
 for j in range(77):
  u=rnd();x=U(-.15,.611);z=.681-.15*x+.034*sin(j)
  y=front(x,z)
  if y<-.42:continue
  p=[x,y-.031,z-.033];lift=U(.012,.26)
  v=[p,[x+.073,y+.009,z+.111],[x+.154,y-.184,z+.222+lift],[.537+.196*u,-.463,.944+lift],[.773+.104*u,-.877,.776+lift],[.872+.186*u,-1.119,.593+lift]]
  w=v[:];am=U(1.21,2.87);fall=U(-1.97,.246);ph=U(-3.14,3.14)
  for t in np.linspace(.125,1,9):
   a=sin(t*10+ph);b=cos(t*10+ph);r=v[5]
   v.append([r[0]+.148*t+.11*a,r[1]-.36*t+.173*b,r[2]-3.33*t])
   w.append([r[0]+t*am+.084*a,r[1]+.12*t+.23*b,r[2]+t*fall+.173*a-.033*t*t])
  main.tuft(v,w,13,.019,.00139,.02,37);fine.tuft(v,w,3,.03,.00094,.037,34)
 main.save('01   /   Copper • settled to gale',hair)
 fine.save('02   /   Filaments • settled to gale',glints)
 temples.save('03   /   Recession and temples',hair)
waves()
def character_locks():
 crown=Hair()
 for side in (-1,1):
  for j in range(22):
   u=U(.26,.626);x=side*u;z=.686-.15*u+.04*sin(j)
   o=FP(x,z,-.023);v=U(.076,.269)
   if o[1]<-.41:continue
   vtx=[o,[x+side*.083,o[1]+.072,z+v*.64],[x+side*.158,o[1]-.02,z+v],[side*.697,-.062,z+.179],[side*.808,-.331,z+.113],[side*U(.843,1.029),-.618,z-.027],[side*.942,-1.083,z-.17]]
   crown.clump(vtx,10,.0087,.00123,.005,27)
 for j in range(6):
  a=U(.045,.18);ph=U(0,3)
  path0=[FP(a,.74,-.032),FP(a-.021,.743,.056),FP(a-.07,.687,.032),FP(a-.064,.61,.026),FP(a-.018,.526,.034),FP(a-.051,.421+.02*sin(ph),.021)]
  crown.clump(path0,2,.0021,.00095,.002,19)
 crown.save('12   /   Displaced locks',tressmat('Copper • dry fringe','2b1910','613017','a36432'))
character_locks()
def ironmat():
 m=patina('Ring • burnished black iron','212227','615b56',.825,.351,14,138,.0033)
 return m
def beard():
 mat=tressmat('Beard • deep russet','210f09','5c2e1a','a45b35',.47)
 light=tressmat('Beard • tawny ends','301a11','794125','b87745',.481)
 dust=tressmat('Jaw • softer regrowth','261711','4b2614','835338',.58)
 a=Hair();b=Swell();c=Swell();short=Hair();moustache=Swell()
 # sideburn, cheek and loose jaw
 for s in (-1,1):
  for j in range(134):
   u=rnd();x=s*(.227+.502*u)
   z=-.733+.33*u+.164*u**3+G(-.072,.097)
   if u>.837:z+=.177*rnd()
   p=FP(x,z,-.018)
   if p[1]<-.628:continue
   ph=U(-pi,pi)
   end=U(-1.61,-1.997) if u<.83 else U(-1.46,-1.88)
   r=U(.041,.147);taper=U(.35,.96)
   v=[p,p+[s*.024,.043,-.047],p+[s*.027,.102,-.179],
      [x+.057*s+.045*sin(ph),.39-.57*u+.079*sin(ph),-.972+.196*u],
      [x+.046*s+.061*sin(ph+1.2),.527-.597*u+.081*sin(ph+2),-1.186+.154*u],
      [x*.938+.046*sin(ph+3),.602-.433*u+r*sin(ph+2.92),-1.335+.077*u],
      [x*.844+s*.041+.047*sin(ph+5),.627-.373*u+r*sin(ph+4),-1.494+.112*u],
      [x*.806*taper+.071*sin(ph+5.72),.742-.455*u+.107*sin(ph+5.2),end]]
   b.tuft(v,None,26,.019,.00188,.021,27)
   c.tuft(v,None,4,.028,.00105,.03,25)
  for j in range(77):
   x=U(.651,.743)*s;z=U(-.484,.176)
   p=FP(x,z,-.014)
   if p[1]<-.642:continue
   v=[p,p+[s*.018,.007,-.041],[x+.028*s,p[1]-.007,z-.139],[x+s*.067,p[1]+.011,z-.319],[x+s*.064,p[1]+.121,z-.526],[x,p[1]+.218,z-.726]]
   a.clump(v,13,.013,.00149,.007,15)
  # Follow the mandibular angle around to the ear, filling in the profile
  for j in range(138):
   z=U(-1.13,-.418);y=U(-.569,-.031)
   h=tree.ray_cast((s*1.51,-y,z),(-s,0,0))[0]
   if not h:continue
   x=h.x
   p=np.array([x-s*.012,y,z]);size=U(.17,.663);w=U(.07,.171);amp=U(-.05,.043)
   v=[p,p+[s*.039,.021,-.083],[x+s*w,y+.098,z-.183],[x+s*(w+.018),y+.214,z-.335],[x+s*amp,y+.371,z-.423-size*.38],[x*.81+s*amp,y+.526,z-.513-size*.55]]
   b.tuft(v,None,13,.017,.00161,.013,19)
  # Core volume behind the outer shell, waves overlap braid
  for j in range(108):
   u=rnd();x=s*(.003+.404*u);z=U(-1.177,-.893)
   p=FP(x,z,-.008)
   if p[1]<-.35:continue
   w=U(-.11,.09);ph=U(0,2*pi);ld=U(-1.69,-2.06)
   v=[p,p+[s*.028,.067,-.052], [x*1.053,.479+w-.167*u,-1.151],
    [x+.051*sin(ph),.635+w-.173*u,-1.292],
    [x*.94+.068*sin(ph+1.64),.651+w-.134*u,-1.463],
    [x*.76+.049*sin(ph+2.44),.632+w-.083*u,-1.594],
    [x*.44+.075*sin(ph+3.92),.709+w-.024*u,ld]]
   b.tuft(v,None,26,.021,.00199,.019,26)
  for j in range(54):
   # brushed from philtrum, exposes the mouth
   u=rnd();x=s*(.003+.166*u)
   z=U(-.686,-.579)+.014*u
   p=FP(x,z,-.009)
   w=U(-.021,.043);rise=U(-.019,.061)
   v=[p,p+[s*.022,.049,.017],[x+s*.049,.442-.144*u+w,-.65+rise],
      [x+s*.089,.439-.144*u+w,-.713+rise],
      [x+s*.157,.391-.137*u+w,-.772+rise-.036*u],
      [x+s*.219,.354-.063*u+w,-.899+.057*sin(j)],
      [x+s*.254,.408-.054*u+w,-1.038+.071*cos(j)]]
   if j%5==0:v=v[:-2]
   if j%5==1:v=v[:-1]
   moustache.tuft(v,None,26,.009,.00159,.0065,24)
  for j in range(720):
   x=s*U(.233,.701)
   z=-.773+.64*(abs(x)-.24)+U(-.048,.207)+.22*(abs(x)/.71)**5
   p=FP(x,z,-.0008)
   if p[1]<-.403:continue
   w=np.array([s*.0075,.014,-U(.017,.069)])
   short.add([p,p+w*.5+[0,.007,0],p+w],[.00104,.00084,.00006])
 a.save('04   /   Sideburns',mat)
 b.save('05   /   Jaw • broad loose growth',mat)
 c.save('06   /   Tawny filaments',light)
 short.save('07   /   Follicle transition',dust)
 moustache.save('08   /   Moustache • split center',mat)
 # Three crossing bundles. The depth reverses at each crossing.
 # Each bundle carries secondary spirals and a lightly fanned end.
 braid=Swell();broken=Hair()
 def path(t):
  return np.array([.046*sin(t*4.6)+.043*t,.683+.521*t+.081*sin(t*pi),-1.491-2.137*t])
 for k in range(3):
  for j in range(50):
   w=U(-pi,pi);size=U(.016,.117);end=U(.946,1.039);o=G(0,.014)
   pts=[]
   for t in np.linspace(0,end,29):
    q=t**1.15
    ang=2*pi*k/3+pi*(.19+2.32*t+.055*sin(t*7)+.205*t*t)
    # Plait alternates under and over, with variable width and local compression.
    f=1.12-.407*q-.53*np.clip((t-.804)*5.3,0,1)
    a=(.228+.028*sin(7*t))*(1-.442*q)
    arc=ang*.91+w
    dx=(a*sin(ang)+size*cos(arc)+.014*sin(23*t+w))*f
    dy=(.125*sin(ang*2)+size*sin(arc)*.87+.013*cos(24*t+w))*f
    pts.append(path(t)+[dx,dy+o,.016*sin(w+t*14)])
   braid.tuft(pts,None,39,.017,.00185,.011,50)
   if j%2==1:broken.clump(pts[:int(U(12,29))],3,.023,.00103,.021,37)
 braid.save('09   /   Braid • three woven bundles',mat);broken.save('10   /   Braid • broken lengths',light)
 knot=path(.956)
 tails=Swell()
 for j in range(94):
  w=U(0,pi*2);ln=U(.549,1.104);a=U(.021,.096)
  points=[knot+[a*cos(w),a*sin(w),.091],knot+[a*.73*cos(w),a*.86*sin(w),0.]]
  for t in np.linspace(.15,1,6):
   points.append(knot+[a*1.64*cos(w+t*2.13)+t*.133,a*1.51*sin(w+t*2)+t*.207,-t*ln])
  tails.tuft(points,None,26,.011,.00165,.017,24)
 tails.save('11   /   Free ends',mat)
 ring=ironmat()
 for j in [-1,0,1]:
  line('Beard keeper • wrought iron',[knot+[.144*cos(t),.145*sin(t),.037*j-.025*cos(t)+.015*sin(t)] for t in np.linspace(0,2*pi,104)],.027 if j==0 else .019,ring,jewels,3)
beard()
ctl['Wind']=1.;ctl.update_tag()
print('GROOM',sum(len(o.data.curves) for o in groom.objects if o.type=='CURVES'),flush=True)
# Compressed internal fibers fill the plait. Strands along the jaw vary in length.
def infill():
 core=Swell();locks=Hair()
 for j in range(106):
  w=U(0,2*pi);r=U(.026,.106);pts=[]
  for t in np.linspace(-.031,1.,24):
   arc=w+6.9*t
   scale=1.04-.388*t
   pts.append((.046*sin(t*4.6)+.043*t+r*cos(arc)*scale,.662+.521*t+.081*sin(t*pi)+r*sin(arc)*scale,-1.491-2.137*t))
  core.tuft(pts,None,26,.013,.00173,.009,38)
 for s in (-1,1):
  for j in range(49):
   u=rnd()
   x=s*(.315+.356*u)
   z=-.566+.283*u+G(0,.061)
   p=FP(x,z,-.011)
   if p[1]<-.58:continue
   ph=U(0,6);size=U(.57,1.19)
   v=[p,p+[s*.015,.056,-.067]]
   for t in np.arange(.12,1.01,.1):
    thick=.013+.049*t
    v.append([x+thick*sin(13*t+ph)*s+s*.061*sin(t*pi),p[1]+.079+.465*t+thick*cos(13*t+ph),z-.051-size*t])
   locks.clump(v,10,.012,.00132,.012,26)
 core.save('15   /   Plait core',tressmat('Plait • deepest fibers','24150e','4c2516','814126',.57))
 locks.save('16   /   Loosened ends',tressmat('Loose beard • burnished ends','271914','65301c','ab6840',.47))
infill()
def accents():
 air=Swell();layer=Hair()
 for j in range(47):
  u=rnd();x=U(-.049,.537);z=.691-.19*x+.047*sin(j);p=FP(x,z,-.031)
  r=U(.053,.232)
  path=[p,p+[.067,.019,.131],[x+.131,.112,z+r+.249],[x+.281,.018,z+.263+r],[x+.449,-.345,z+.197+r],[x+.688,-.726,z+.197]]
  gale=path.copy()
  w=U(.051,.363);phase=U(.0,6.28);far=U(2.547,4.26);y=U(-1.247,-.524);high=U(-1.74,.456)
  for t in np.linspace(.11,1,10):
   path.append([.996+.132*sin(8*t+phase),-1.12-.573*t+.09*cos(9*t+phase),1.06-3.358*t])
   gale.append([path[5][0]+(far-path[5][0])*t+.08*sin(10*t+phase),y+.226*cos(7*t+phase),path[5][2]+t*high-.259*t*t+w*sin(9*t+phase)])
  air.tuft(path,gale,13 if j%4==0 else 5,.0088,.00141,.014,39)
 for s in (-1,1):
  for j in range(27):
   u=U(.281,.526);z=U(.577,.726)
   root=FP(s*u,z,-.019)
   r=U(.03,.088)
   v=[root,root+[s*.039,.028,.035],[s*.608,.123,.724+r],[s*.731,.04,.643+r],[s*.796,-.048,.51+r],[s*.809,-.202,.486+r],[s*.83,-.369,.404+r],[s*.846,-.568,.271+r]]
   if j%4==1:v=v[:4]+[[s*.683,.031,.516],[s*.726,-.12,.365],[s*.756,-.216,.186],[s*.744,-.276,.073]]
   layer.clump(v,10,.009,.00129,.004,22)
 air.save('17   /   Crown • long gusts',tressmat('Copper • accents','281307','63311c','ae7445'))
 layer.save('18   /   Raked locks',tressmat('Copper • temples','2e160b','6d3722','ad6642'))
accents()
# The back of the part turns into a radial whorl. Its roots follow the skull.
def nape():
 fill=Swell()
 for j in range(135):
  x=G(0,.127);y=U(-1.29,-.752);z=top(x,y)
  if z<.12:continue
  x2=x*.61+G(0,.098);q=U(.035,.14)
  a=[[x,y,z-.031],[.86*x,y-.134,z+.044],[x2-.047,-1.527,1.051+q],[x2+.061,-1.872,.831+q],[x2,-2.069,.381+q]]
  b=a[:];ph=U(-3.1,3.1);v=U(2.937,4.612);shift=U(.237,2.157)
  for t in np.linspace(.117,1,9):
   x3=x2+.087*sin(11*t+ph)+.156*t*sin(4*t+ph)
   y3=-2.079+.113*cos(11*t+ph)-.197*t
   a.append([x3,y3,.381+q-v*t])
   b.append([x3+shift*t**1.62,y3-.163*t,.381+q-(v-.7*shift)*t])
  fill.tuft(a,b,26,.037,.00161,.019,33)
 fill.save('19   /   Occipital whorl',tressmat('Nape • chestnut','1f110c','502917','904825',.505))
nape()
