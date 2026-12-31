from garment import *
# Surface details use ray hits on the evaluated subdivision surface.
def trace(name,path,width,material):
 t=np.linspace(0,1,len(path))
 widths=(np.sin(t*pi)**.61+.096)*width
 return line(name,path,widths,material,jewels,1)
def scar(u,v,dx,dz,width,seed=24):
 rng=random.Random(seed)
 light=shader('Healed scar','bc8060' if who==1 else 'b37852',.49)
 dark=shader('Scar • edge','6c3323',.59)
 for mat,r,w in [(dark,.0,width),(light,.004,width*.69)]:
  x0=u+(r if who==1 else -r)
  wave=.004
  arr=[]
  for t in np.linspace(0,1,42):
   x=x0+dx*t+wave*sin(t*21)+.003*cos(29*t)
   z=v+dz*t
   p=FP(x,z,.0012)
   if p[1]>.035:arr.append(p)
  if len(arr)>3:trace('Faded scar',arr,w,mat)
def drops():
 glaze=shader('Rainwater',( .29,.327,.322),.101)
 attr(bs(glaze),'IOR',1.333);attr(bs(glaze),'Transmission Weight',.82);attr(bs(glaze),'Specular IOR Level',.58)
 for k in range(52):
  x=U(-.69,.69);z=U(-.7,.692);r=U(.003,.0126)
  if abs(z)<.136 or z<-.435 and abs(x)<.23:continue
  p=FP(x,z,.0018)
  if p[1]<-.037:continue
  if who==0 and z<-.545:continue
  orb('Weather • droplet',p,(r,r*.67,r*U(1.1,2.06)),glaze,n=10)
 for x,z,d in ([(.455,-.129,.221),(-.301,.519,.238),(.217,-.296,.241)] if who==0 else [(-.256,-.224,.305),(-.497,.497,.145),(.156,-.317,.214)]):
  arr=[FP(x+.004*cos(13*t)+.021*t,z-t*d,.0013) for t in np.linspace(0,1,22)]
  trace('Rivulet',arr,.0035,glaze);orb('Water • bead',arr[-1],(.012,.01,.026),glaze,n=14)
if who==1:
 scar(-.446,.375,.094,-.307,.0071)
 scar(-.332,-.112,.049,-.329,.008)
 scar(.51,-.25,-.115,-.145,.0046)
 drops()
if who==0:
 scar(.342,.633,-.094,-.544,.0064)
 scar(.251,-.118,.088,-.253,.008)
 scar(.11,.292,.336,.302,.0039)
 drops()
if who==3:
 # soot flecks
 ash=shader('Carbon dust','2c1b13',.73)
 for i in range(60):
  x,z=G(-.439,.055),G(-.39,.074)
  if front(x,z)>.019:orb('Soot',FP(x,z,.0006),(.0038,.0032,.0017),ash,n=8)
if who==2:
 # silver inlaid marks from the original Keeper portrait
 mat=shader('Lunar inlay','d8b47f',.28,.62)
 trace('Keeper • chin mark',[FP(0,z,.004) for z in np.linspace(-.867,-1.047,19)],.0088,mat)
 for s in [-1,1]:
  trace('Lacrimal inlay',[FP(s*(.362+.051*t),-.09-.168*t,.0031) for t in np.linspace(0,1,18)],.005,mat)
  line('Lapel • silver thread',[(s*.72,.39,-1.21),(s*.49,.65,-1.58),(s*.31,.88,-2.06),(0,1.11,-2.41)],.014,silver)
  line('Lapel • second thread',[(s*.755,.39,-1.21),(s*.557,.65,-1.61),(s*.33,.88,-2.086),(0,1.11,-2.51)],.007,silver)
 stone=shader('Sea glass',( .016,.18,.22),.22,.52)
 attr(bs(stone),'Emission Color',rgba((.035,.36,.45)));attr(bs(stone),'Emission Strength',.42)
 orb('Keeper • tear',(0,1.096,-2.304),(.056,.052,.124),stone)
 loop('Filigree',(0,1.11,-2.301),.082,.139,.012,silver)
if who==0:
 # Lateral canthal folds and frontalis creases
 shade=shader('Weathered creases','a5664b',.624)
 def wrinkle(xs,zbase,width):
  arr=[FP(x,zbase(x)+.0011*sin(139*x),-.0004) for x in xs]
  if len(arr)>2:trace('Expression crease',arr,width,shade)
 for i in range(4):
  z0=.287+.072*i
  wrinkle(np.linspace(-.377+.02*i,.46-.041*i,81),lambda x:z0+.022*sin(10*x+.021*i)+.011*sin(23*x)+.004*sin(36*x+i)-.132*x*x,.00135+.00021*i)
 for s in [-1,1]:
  trace('Corrugator',[FP(s*(.055+.059*t+.013*sin(5*t)),.129+.242*t,.0007) for t in np.linspace(0,1,27)],.0025,shade)
  for j in range(3):
   wrinkle(np.linspace(.46*s,.641*s,29),lambda x:-.047-(abs(x)-.444)*(.34*j-.22)+.027*sin(x*9.32),.0018)
  for j in range(2):
   wrinkle(np.linspace(.204*s,.485*s,33),lambda x:-.125+1.31*(abs(x)-.315)**2-.023*j-.01*sin(12*x),.0017)
  # Thin copper locks at the temples
 from hair import Hair,tressmat
 winds=Hair()
 for s in (-1,1):
  for i in range(24):
   a=U(.67,1.22)
   r=U(.822,.986)*s
   root=FP(s*U(.409,.61),U(.43,.613),-.008)
   v=[root,[s*.68,.072,.704],[s*.839,-.07,.536],[r,-.21,.23],[r+.131,-.347,.112],[r+.149,-.629,.33-a*.15],[r+.452,-.931,.183-a*.42],[r+.943,-.835,.096-a*.47],[r+1.524,-1.22,-a*.54]]
   if s<0:v=v[:5]+[[r-.053,-.36,-.27],[r-.23,-.474,-.592],[r-.29,-.727,-.98]]
   winds.clump(v,5,.024,.00124,.016,27)
 winds.save('06 | Tempest • flyaways',tressmat('Copper wire','442317','78371e','c58046'))
if who==1:
 from hair import Hair,tressmat
 wind=Hair()
 for k in range(67):
  u=U(-.55,.35)
  pts=[(u,-.312,1.093),(u-.166,.084,1.158+G(0,.102)),(u-.081,.271,.876+G(0,.085)),(u+.106,.354,.648+G(0,.095)),(u+.165,.44,.453+G(0,.107)),(u+.119,.418,.292+G(0,.093))]
  if k%5==0:pts.extend([(u+.102,.418,.21),(u+.118,.402,U(-.18,.171))])
  wind.clump(pts,5,.017,.00131,.007,22)
 for s in [-1,1]:
  for k in range(37):
   mx=U(.709,.874)
   v=[(s*.53,-.09,.71),(s*mx,.124,.702),(s*(mx+.153),.054,.241),(s*(mx+.114),-.206,.16),(s*(mx+.079),-.26,-.201),(s*mx,-.166,U(-.61,-.3))]
   wind.clump(v,4,.014,.00107,.0131,24)
 wind.save('05 | Fringe • loose strands',tressmat('Fringe','0d0b0c','271d1a','51321f'))
if who in (2,3):
 from hair import Hair,tressmat
 fringe=Hair()
 if who==2:
  for side in [-1,1]:
   for j in range(39):
    a=U(-.073,.098);w=G(0,.043);end=U(-3.1,-1.97)
    r=1+G(0,.092)
    v=[(side*.12,.093,.777),(.36*side,.244,1+a),(.641*side,.205,.712+a),(.759*side,.192+w,.322),(.79*side,.146+w,.01),(.749*side,.278+w,-.436),(.86*side,.318+w,-.843),(side*.888,.609+w,-1.195),(side*.98,.861+w,-1.55),(side*1.173*r,1.14+w,-1.97),(side*1.324*r,1.374+w,end-.18)]
    fringe.clump(v,18,.024,.00183,.0081,34)
   for j in range(21):
    a=U(.48,.886);y=U(-.38,.13)
    v=[(side*.44,y,a),(side*.506,y+.12,a+.116),(side*.79,y+.216,a-.058),(side*.976,y+.107,.29+G(0,.165)),(side*1.14,y+.152,-.34),(side*1.42,y+.287,U(-1.58,-.501))]
    fringe.clump(v,4,.028,.00117,.014,32)
  fringe.save('05 | Silver locks • over mantle',tressmat('Frost • pearl','545474','c0c2d3','fffaf0'))
 else:
  for j in range(73):
   x=U(-.693,.593);z=U(.075,.448);a=U(-.1,.04)
   v=[(.167*x-.163,-.481,1.014),(.377*x-.081,-.166,1.11+a),(.71*x,.18,.889+a),(.92*x,.327-.312*x*x,.666),(1.07*x,.347-.551*x*x,.54+a),(x+.023,.423-.741*x*x,z),(.903*x+.114,.408-.713*x*x,z-.073)]
   fringe.clump(v,8,.016,.00151,.003,21)
  fringe.save('05 | Workshop fringe',tressmat('Flyaway • coal','050609','101018','443631'))
