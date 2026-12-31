from anatomy import *
gold=patina('Antiqued brass','512812','e3ab64',.86,.38,11,193,.003)
steel=patina('Gunmetal • water marks','202027','84838b',.83,.365,7,126,.005)
edgegold=shader('Burnished edge','cd8d4c',.235,.93)
silver=shader('Sterling','a5b7c3',.287,.91)
black=patina('Stitched suede','100e0f','403536',.03,.68,12,312,.008)
silk=patina('Silk | lining','090b18','282841',.12,.48,7,372,.005)
red=patina('Madder lake • wool','460915','ad2524',.0,.68,13,290,.008)
amber=patina('Saffron canvas','8a440b','e89b16',.0,.639,15,276,.008)
leather=patina('Oiled leather','1e1010','7e5335',.16,.47,8,115,.01)
for mat in [black,silk,red,amber]:attr(bs(mat),'Sheen Weight',.18);attr(bs(mat),'Sheen Tint',rgba((.31,.255,.23)))
def grid(n,rows):return [(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(rows-1) for j in range(n)]
def drape(name,func,mat,N=124,R=32,sub=1):
 points=[func(a,t) for t in np.linspace(0,1,R) for a in np.arange(N)*2*pi/N]
 return surf(name,points,grid(N,R),mat,cloth,sub)
def shell(a,t):
 q=sin(a);c=cos(a);r=.67+2.36*sin(t*1.43)
 d=1+.034*sin(9*a+3*t)+.014*sin(23*a-7*t)+.004*sin(71*a+4*t)
 return (r*q*d,-.933+(.88+.96*t)*c*d,-1.285-1.34*t**.70-.89*t**6+.06*sin(17*a+3*t)-.197*c*c+.14*abs(q))
drape('Shoulder mantle',shell,[black,black,silk,amber,black][who])
def scarf(name,mat,N,fall,width,cy,start,thick,tilt):
 if who in (1,2,3,4):
  # spiral drape with a closed, rolled upper edge and uninterrupted inner lining
  def pt(a,t):
   dx=sin(a);dy=cos(a)
   fold=(N+.23)*t+.17*sin(a*2+7*t)+.224*cos(a+5*t)
   wave=.054*sin(2*pi*fold)+.017*sin(4*pi*fold+1.17)
   r=width-.13+t*(.326+N*.053)+.158*(1-exp(-t*28))-.17*exp(-t*58)+wave
   rip=.016*sin(12*a+11*t)+.009*sin(18*a+6*t)+.006*sin(37*a-8*t)
   r+=rip
   z=start+.136-fall*N*t-.233*t-.185*dy+tilt*(.76*sin(a+.56+3.3*t)+.32*sin(2*a+t*4))+.041*cos(a*3+2*t)+.032*sin(5*a+2*t)
   z-=.04*sin(2*pi*fold)+.104*exp(-t*53)
   return (dx*r,cy+dy*(r+.118),z)
  ob=drape(name,pt,mat,N=148,R=89)
  solid=ob.modifiers.new('Wool backing','SOLIDIFY');solid.thickness=.026
  if who==1:
   for t in (.039,.049):
    line('Selvedge',[pt(a,t) for a in np.linspace(-pi,pi,161)],.0062,red,cloth)
   pp=[pt(U(-1.58,1.58),rnd()) for i in range(1706)]
   curves('Milled wool', [([v,np.array(v)+[U(-.013,.015),.012,U(-.018,.016)]],[.0016,.0001]) for v in pp],mat,cloth)
  return
 for k in range(N):
  phase=3*k
  def pt(a,t):
   h=sin(t*pi)**.7
   bump=1+.027*sin(9*a-1.5*t+phase)+.009*sin(27*a+1.16*t+phase)+.006*sin(39*a-3*t)
   dx=sin(a);dy=cos(a)
   z=start-fall*k-.091*cos(a)+tilt*sin(a+k*2.4)+.036*cos(3*a+k)+.05*sin(2*a+phase)+.09*max(0,-dy)
   w=(width+.116*k+.158*h-.061*t)
   z-=thick*t+.088*sin(2*pi*t+.5)*h
   return (dx*w*bump,cy+dy*(w+.133)*bump,z)
  drape(name+' | '+str(k+1),pt,mat,R=26)
  if who==1:
   pp=[pt(a,.28) for a in np.linspace(-1.49,1.5,254)]
   curves('Wool • frayed edge',[( [v, np.array(v)+[U(-.023,.023),.022,U(-.045,.046)]],[.003,.00012]) for v in pp],red,cloth)
def strap(side,mat):
 def p(t,u):
  z=-1.691-1.93*t-.213*u
  x=side*(1.44-.67*t+.304*u)
  y=-.114+1.178*sin(t*1.78)+.092*u+.032*sin(u*pi*4)+.031*sin(t*4)
  return (x,y,z)
 rows=28;n=11
 ff=[(j+i*n,j+1+i*n,j+1+(i+1)*n,j+(i+1)*n) for i in range(rows-1) for j in range(n-1)]
 o=surf('Harness | worn strap',[p(t,u) for t in np.linspace(0,1,rows) for u in np.linspace(-.5,.5,n)],ff,mat,cloth,1)
 s=o.modifiers.new('Hide weight','SOLIDIFY');s.thickness=.035;bevel(o,.013)
 for u in [-.405,.41]:
  paths=[]
  for t in np.arange(.02,.99,.028):
   paths.append(([np.array(p(f,u))+[0,.045,0] for f in [t,t+.015]],.0058))
  curves('Waxed thread',paths,leather,cloth)
def armour():
 for k in range(3):
  for side in [-1,1]:
   def p(a,t):
    x=.095+2.74*a
    z=-2.17+.38*sin(a*pi)-k*.447-.454*t-.24*a**2
    y=-.81+(1.39+.24*k+.21*t)*cos(a*1.28)+.041*cos(a*8+t*.54)+.025*sin(t*pi)
    return (side*x,y,z)
   n=56
   ff=[(j+i*n,j+1+i*n,j+1+(i+1)*n,j+(i+1)*n) for i in range(6) for j in range(n-1)]
   o=surf('Lamellar breastplate', [p(a,t) for t in np.linspace(0,1,7) for a in np.linspace(0,1,n)],ff,steel,cloth,1)
   mod=o.modifiers.new('Iron gauge','SOLIDIFY');mod.thickness=.055;bevel(o,.021)
   for t in [.88,1]:line('Hammered rim',[p(a,t) for a in np.linspace(0,1,41)],.014,edgegold if t==.88 else steel)
   for a in [.04,.21,.38,.55,.72]:
    x,y,z=p(a,.72)
    orb('Forged rivet',(x,y+.042,z),(.042,.025,.045),gold,n=14)
def cloak():
 for s in [-1,1]:
  for i in range(3):
   def pt(a,t):
    r=.275+.063*i
    z=-1.347-.19*i+(.393+.10*i)*cos(a)-2.86*t
    y=-1.16+.26*i+(.475+i*.133+1.83*t**.61)*cos(a)+.036*cos(14*a+t*3)
    x=s*(.742+.193*i+(.47+.25*i)*sin(a)+.042*cos(8*a+t*2)+.29*t-.5*t*t)
    return x,y,z
   drape('Mantle fold',pt,silk if who==2 else black,N=84,R=24)
   if who==2:
    line('Palladium binding',[pt(-.42,t) for t in np.linspace(0,1,48)],.0135,silver)
if who==0:
 armour();scarf('Wolfskin',black,2,.303,.968,-.861,-1.36,.576,.167)
 for s in [-1,1]:
  x=s*1.297
  disc('Fur pin',(x,.264,-1.857),.239,.045,gold)
  disc('Onyx',(x,.311,-1.857),.19,.029,black)
  loop('Knot',(x,.346,-1.857),.161,.161,.013,gold)
  for u in [-1,1]:
   line('Woven bronze',[(x+.135*sin(3*a),.369+.017*cos(5*a),-1.857+u*.13*cos(2*a)) for a in np.linspace(0,2*pi,56)],.012,edgegold)
if who==1:
 armour();strap(1,leather);scarf('Service scarf',red,4,.218,.963,-.594,-1.237,.521,.125)
if who==2:
 scarf('Stand collar',silk,2,.21,.716,-.79,-1.012,.645,.074)
 cloak()
 for s in [-1,1]:
  x=.837*s
  orb('Stud',(x,-.573,-.387),.042,silver)
  for i in range(8):
   y=-.568+.019*i
   loop('Filigree',(x,y,-.438-i*.075),.016,.053,.0065,silver)
  orb('Pendant',(x,-.394,-1.139),(.029,.029,.185),silver)
 line('Choker',[(.72*sin(a),-.765+.852*cos(a),-1.364-.065*cos(a)) for a in np.linspace(-pi,pi,88)],.016,silver)
if who==3:
 scarf('Neck seal',black,2,.231,.79,-.672,-1.162,.46,.075)
 scarf('Dust hood',amber,2,.299,1.074,-.72,-1.569,.69,.29)
 for s in [-1,1]:
  strap(s,black)
  end=orb('Workshop earcup',(s*.923,-.678,-.167),(.243,.406,.487),black)
  cap=orb('Ochre enamel',(s*1.043,-.636,-.167),(.215,.384,.433),amber)
  for i in range(8):
   a=i*pi/4
   orb('Machine screw',(s*1.174,-.619+.266*cos(a),-.167+.283*sin(a)),.031,steel,n=14)
  line('Ear protection • spring',[(s*1.066,-.53,.034),(s*1.026,-.624,.59),(s*.752,-.58,1.21),(s*.21,-.37,1.26),(0,-.36,1.29)],.081,black)
  line('Copper cord',[(s*1.026,-.36,-.426),(s*1.238,-.037,-.552),(s*1.31,.086,-1.01),(s*1.26,.32,-1.731)],.029,leather)
if who==4:
 cloak();scarf('Shroud',silk,4,.326,.893,-.785,-1.24,.718,.36)
 for i in range(3):
  r=1.84+i*.307
  loop('Orbit '+str(i+1),(-.61,-2.321,.08),r,r,.017+i*.008,gold)
  for k in range(3):
   a=i*4.42+2.094*k
   orb('Witness',(r*sin(a)-.61,-2.321,.08+r*cos(a)),.083+.02*i,gold)
 crack=shader('Earth in fracture','150906',.88)
 for j in range(2):
  f=lambda t:-.414+.115*sin(5*t+1.02)+.032*cos(15*t) if j==0 else .8-.47*t
  z0,z1=[(.966,-1.172),(-.3,-.96)][j]
  path=[]
  for t in np.linspace(0,1,110):
   z=z0+t*(z1-z0);x=f(t)+.011*sin(39*t)+G(0,.008)
   p=FP(x,z,.005)
   if not path or abs(path[-1][1]-p[1])<.12:path.append(p)
  line('Broken clay',path,np.linspace(.012,.005,len(path)),crack)
  for t in ([.141,.26,.715,.847] if j==0 else [.44]):
   x=f(t);z=z0+t*(z1-z0)
   line('Gold suture',[FP(x+u,z+u*.113,.007+.025*cos(u/.1*pi/2)) for u in np.linspace(-.103,.103,22)],.014,edgegold)
def chain(p,q,sag,scale,mat):
 def loc(t):
  return np.array(p)*(1-t)+np.array(q)*t+np.array((0,.146,-sag))*sin(pi*t)
 paths=[]
 for t in np.linspace(0,1,round((np.linalg.norm(np.subtract(q,p))+.32*sag)/(.075*scale))):
  tangent=loc(t+.002)-loc(t-.002);tangent/=np.linalg.norm(tangent)
  b=np.cross(tangent,[0,1,0]);b/=np.linalg.norm(b)
  if len(paths)%2:b=b*.48+np.cross(tangent,b)*.88
  u=loc(t)
  paths.append(([u+scale*(tangent*.053*cos(a)+b*.026*sin(a)) for a in np.linspace(0,2*pi,16)],.009*scale))
 curves('Interlocked links',paths,mat,jewels,1)
if who==4:
 for s in [-1,1]:
  for i in range(2):
   chain((s*1.2,.63,-1.675-.118*i),(s*.132,1.172,-2.12-.084*i),.073+i*.16,1.13,gold)
  disc('Epaulette clasp',(s*1.18,.65,-1.724),.153,.032,gold)
  loop('Etched rim',(s*1.18,.685,-1.724),.101,.101,.009,edgegold)
 disc('Seal of the first court',(0,1.22,-2.181),.253,.062,gold)
 disc('Obsidian',(0,1.279,-2.181),.212,.042,black)
 loop('Halo • chased edge',(0,1.325,-2.181),.18,.18,.014,gold)
 for i in range(12):
  a=pi*i/6
  line('Sunburst',[(r*sin(a),1.341,-2.181+r*cos(a)) for r in [.092,.184]],.0065,edgegold)
 orb('Amber',(0,1.341,-2.181),(.066,.045,.125),edgegold)
 # Fine secondary fractures
 for x0,z0,x1,z1 in [(-.32,.389,-.086,.555),(-.539,-.347,-.388,-.595),(-.503,-.47,-.658,-.524),(-.626,-.51,-.57,-.86),(.54,-.702,.343,-.582),(.41,-.835,.174,-1.058)]:
  a=[FP(x0+(x1-x0)*t+.007*sin(27*t),z0+(z1-z0)*t+.011*sin(24*t),.002) for t in np.linspace(0,1,47)]
  line('Fracture • hairline',a,np.linspace(.006,.0003,len(a)),crack,jewels,0)
