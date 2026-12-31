from north_groom import *
worn=shader('Steel • polished nicks','87847f',.385,.845)
iron=patina('Blued iron • mill scale','151923','4c5052',.768,.484,6.6,156,.0043)
leather=patina('Harness • waxed hide','1b1311','5c3b2b',.068,.557,13,206,.0048)
binding=patina('Harness • welt','281e1c','564130',.032,.655,21,144,.0046)
linen=shader('Twisted flax','8a7760',.665)
linen2=shader('Greased thread','38291c',.582)
brass=patina('Penannular brooch • aged brass','513923','b08c52',.858,.396,11,205,.0031)
broad=patina('Storm wool • indigo charcoal','0d1015','26242a',.011,.793,13,167,.0086)
attr(bs(broad),'Sheen Weight',.171);attr(bs(broad),'Sheen Tint',(.316,.295,.253,1))
def weather(mat,substance,amt):
 b=bs(mat);rw=b.inputs['Roughness'];wet=node(mat,'Value',6,-866);wet.label='Rain'
 link_value(wet.outputs[0],'default_value',ctl,'Rain',amt)
 n=node(mat,'Math',142,-296);n.operation='MULTIPLY'
 pipe(mat,wet,n,0,0);pipe(mat,substance,n,0,1)
 r=node(mat,'Math',352,-199);r.operation='SUBTRACT';r.use_clamp=True
 if rw.links:pipe(mat,rw.links[0].from_node,r)
 else:r.inputs[0].default_value=rw.default_value
 pipe(mat,n,r,0,1);pipe(mat,r,b,0,'Roughness')
wetmask=noise(skin,13,6,-1809,1100)
weather(skin,wetmask,.35)
weather(iron,noise(iron,11,5,-736,-879),.429)
weather(leather,noise(leather,17,4,-702,-881),.266)
def striation(m,amt=1):
 tex=node(m,'TexCoord',-1552,-1034)
 vec=node(m,'VectorMath',-1329,-1034);vec.operation='MULTIPLY';vec.inputs[1].default_value=(2,6,61)
 pipe(m,tex,vec,'Object',0)
 n=node(m,'TexNoise',-1128,-1034);attr(n,'Scale',4.65);attr(n,'Detail',3.12);pipe(m,vec,n)
 tone=ramp(m,n,(.065,)*3,(.76,)*3,-789,-1153,.515,.743)
 bb=node(m,'Bump',104,-1094);attr(bb,'Distance',.0036);attr(bb,'Strength',.395*amt)
 pipe(m,tone,bb,0,'Height');pipe(m,bs(m).inputs['Normal'].links[0].from_node,bb,0,'Normal');pipe(m,bb,bs(m),0,'Normal')
striation(iron);striation(leather,.62)
def panel(name,fn,mat,n,r,thick=.02,width=.012,edge=None,closed=False,sub=0):
 pts=[fn(b/n if closed else b/(n-1),a/(r-1)) for a in range(r) for b in range(n)]
 ff=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(r-1) for j in range(n if closed else n-1)]
 ob=surf(name,pts,ff,mat,cloth,sub)
 if thick:
  solid=ob.modifiers.new('Gauge','SOLIDIFY');solid.offset=0;solid.thickness=thick
 if width:
  m1=ob.modifiers.new('Rolled edge','BEVEL');m1.width=width;m1.segments=3;m1.harden_normals=True;m1.angle_limit=.71
  if edge:ob.data.materials.append(edge);m1.material=1
  m2=ob.modifiers.new('Plate normals','WEIGHTED_NORMAL');m2.keep_sharp=True
 return ob
def shell(t,u):
 a=t*2*pi
 dent=.018*sin(18*a+u*6)+.018*sin(7*a-u*4)+.009*sin(32*a+u*2)
 w=.754+2.71*(1-exp(-u*11))-.193*u
 d=.847+.969*(1-exp(-u*4.6))
 x=w*sin(a)*(1+dent*.79)
 y=-1.075+d*cos(a)*(1+dent)
 z=-1.383-.247*cos(a)**2-4.65*u-.232*abs(sin(a))*(1-exp(-u*16))+.043*sin(a*8+u*3)
 return (x,y,z)
panel('Padded doublet • shoulder foundation',shell,broad,192,42,.064,0,None,True,1)
for s in (-1,1):
 def sleeve(a,t):
  q=2*pi*a
  f=1+.032*sin(13*q-t*9)+.017*sin(26*q+t*13)+.035*sin(17*t+3*q)
  return (s*(2.31+.467*t+(.683+.361*t)*sin(q)*f),-1.017+(1.13+.25*t)*cos(q)*f,-1.777-2.87*t-.491*sin(q)**2-.26*cos(q)**2)
 panel('Gambeson • folded wool',sleeve,broad,98,34,.086,0,None,True,1)
 for k in range(37):
  aa=(k+.34)/37
  line('Quilt line',[sleeve(aa+.008*sin(t*5),t) for t in np.linspace(.06,.982,21)],.014,broad,cloth,1)
def chest(x,z):
 return .435+.514*(1-exp(-.931*max(0,(-z-2.14))))-.159*x*x
def steelwork():
 # Horizontal ranks of formed scales overlap the next, with domed iron pins.
 stitch=[]
 for row in range(7):
  for col in range(-4,5):
   drift=U(-.018,.018)
   width=.438+row*.013;X=col*width
   if row==0 and abs(col)>3:continue
   top=-2.116-row*.476-.228*exp(-(X/1.043)**2)+drift
   tilt=U(-.047,.047)
   def plate(a,t):
    x=X+(a-.5)*(width-.013-.097*max(0,t-.811)**1.1*5)
    z=top-.594*t+(a-.51)*tilt+.015*abs(a-.5)**3
    y=chest(x,z)+.092*t+.029*sin(a*pi)+.005*sin(a*12+t*7+col)-.038*row/7
    return np.array([x,y,z])
   o=panel('Lame %02d • %02d'%(row+1,col+5),plate,iron,11,12,.051,.01,worn)
   for j in [.174,.847]:
    x,y,z=plate(j,.811)
    orb('Peened rivet',(x,y+.031,z),(.032,.022,.034),worn,cloth,12)
   for j in range(3):
    u=U(.121,.724);v=U(.13,.791);slope=U(-.159,.16)
    pt=[plate(u+t*.193,v+t*slope)+[0,.027,0] for t in np.linspace(0,1,6)]
    stitch.append((pt,[.0004,.0019,.0021,.0015,.0011,.0002]))
 curves('Old blows and scoring',stitch,worn,cloth)
steelwork()
# One aged leather load strap per side
for s in (-1,1):
 def strap(u,t):
  x=s*(1.212+.977*sin(1.42*t)+.424*(u-.5))
  z=-1.739-3.924*t+.031*sin(t*14)
  y=chest(x,z)+.186+.074*sin(u*3.14159)-.502*exp(-t*19)
  return np.array((x,y,z))
 panel('Hide • stitched strap',strap,leather,13,60,.048,.013,binding)
 holes=[]
 for u in (.088,.902):
  line('Welt',[strap(u,t)+[0,.021,0] for t in np.linspace(0,1,71)],.013,binding,cloth)
  u2=u+.074 if u<.5 else u-.074
  for t in np.arange(.014,.981,.0179):
   holes.append(([strap(u2,v)+[0,.028,0] for v in [t,t+.007,t+.011]],[.004,.006,.004]))
 curves('Double saddle stitch',holes,linen2,cloth)
 for t in [.207,.253,.592,.637]:
  q=strap(.5,t)
  orb('Harness stud',q+[0,.026,0],(.046,.023,.046),iron,cloth,18)
def pelts():
 fur=Swell();tips=Hair()
 for s in (-1,1):
  def foundation(a,t):
   q=a*2*pi
   x=s*(.872+2.283*t+.242*sin(q))
   y=-.894+(1.101+.063*cos(t*11)+.187*t)*cos(q)
   z=-1.517-.838*t**1.62+.252*sin(q)-.18*cos(q)**2
   return x,y,z
  panel('Wolfskin • hide',foundation,broad,62,32,.036,0,None,True,1)
  for j in range(507):
   t=rnd();a=U(-.18,.67);p0=np.array(foundation(a,t))
   amp=U(.178,.569)
   w=np.array([s*U(.215,.569),.43*cos(a*2*pi)+U(-.086,.146),-amp])
   c=U(.056,.175)
   pts=[p0,p0+w*.247+[s*.012,.022,c*.77],p0+w*.523+[s*.042,.014,c],p0+w*.86+[0,.012,c*.817],p0+w]
   fur.tuft(pts,None,13,.039,.00182,.014,9)
   tips.clump(pts,3,.05,.00136,.022,10)
 fur.save('13   /   Mantle underfur',tressmat('Wolfskin • charcoal','0b0b0d','232225','514946',.621))
 tips.save('14   /   Guard hairs',tressmat('Silvered tips','1b191a','4b433f','817267',.58))
pelts()
# Offset bronze penannular clasp
q=np.array([1.319,.616,-2.034])
disc('Leather rosette',q-[0,.065,0],.31,.047,leather)
line('Crescent fibula',[q+[.249*sin(t),.006*sin(3*t),.235*cos(t)] for t in np.linspace(-2.36,3.116,72)],.037,brass,jewels,3)
line('Clasp pin',[q+[.118,.031,.237],q+[-.031,.049,-.133],q+[-.247,.052,-.553]],[.039,.028,.004],brass,jewels,3)
for t in [-2.36,3.116]:orb('Turned finial',q+[.249*sin(t),0,.235*cos(t)],(.05,.043,.052),brass)
def wolfskin():
 under=Hair()
 for s in (-1,1):
  for i in range(585):
   a=U(-1.28,1.47)
   t=rnd();x=s*(2.51+.682*t+.235*sin(a))
   y=-.894+(1.1+.136*t)*cos(a)*(1 if rnd()>.48 else -1)
   z=-1.905-.492*t+.245*sin(a)-.163*cos(a)**2
   p=np.array([x,y,z]);tip=p+[s*U(.359,.654),(.11 if y>-.8 else -.119)*rnd(),U(-.743,-.336)]
   under.clump([p,.82*p+.18*tip+[.077*s,0,.113],.56*p+.44*tip+[.122*s,.033,.179],.259*p+.741*tip+[.106*s,.024,.084],tip],12,.033,.00203,.013,10)
 under.save('20   /   Mantle • sideguard',tressmat('Underfur • charcoal','0b0a09','211d19','50453a',.623))
wolfskin()
