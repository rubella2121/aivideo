# Evaluated in the Blender stage with the active hero camera.
weatherSet=col('07 • Squall   /   set and rain')
def luminous(name,tone,power=1):
 m=shader(name,tone,.6);e=node(m,'Emission',224,426)
 e.inputs[0].default_value=rgba(tone);e.inputs[1].default_value=power
 outm=m.node_tree.nodes.get('Material Output');outm.location=(481,444);pipe(m,e,outm)
 return m,e
def world_coords(x,z,distance):
 q=heroCam.location+heroCam.rotation_euler.to_matrix()@Vector((x,z,-distance))
 return raw(q)
def veil(ob):
 ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_glossy=False;ob.visible_transmission=False
 return ob
# Billowing cloud layers on a camera-distant sky plane. The foreground remains geometry.
def thunder():
 sky,e=luminous('Squall • cold depth',(.108,.174,.193))
 n=noise(sky,2.74,7,-1256,196)
 attr(n,'Roughness',.703);attr(n,'Distortion',.22)
 mist=noise(sky,12,6,-1259,-236)
 attr(mist,'Roughness',.675)
 mix=mult(sky,n,mist,.312,-912,86,'MIX')
 tone=ramp(sky,mix,(.008,.018,.022),(.398,.574,.603),-648,117,.298,.757)
 tone.color_ramp.elements.new(.514).color=(.076,.149,.16,1)
 tc=node(sky,'TexCoord',-1131,666)
 dist=node(sky,'VectorMath',-925,643);dist.operation='DISTANCE'
 dist.inputs[1].default_value=(.673,.501,.5)
 pipe(sky,tc,dist,'Generated',0)
 lite=ramp(sky,dist,(1.43,1.63,1.66),(.194,.238,.27),-544,585,.036,.489)
 pipe(sky,dist,lite,'Value',0)
 clouds=mult(sky,tone,lite,1,-166,358);pipe(sky,clouds,e)
 dist0=29.5
 def layer(t,z):return world_coords(19.1*t,23.9*z,dist0)
 v=veil(surf('Rain front   /   sky',[(x,0,z) for x,z in [(-9.55,-11.95),(9.55,-11.95),(9.55,11.95),(-9.55,11.95)]],[(0,1,2,3)],sky,weatherSet))
 v.rotation_euler=(heroCam.rotation_euler.to_matrix()@Matrix.Rotation(-pi/2,3,'X')).to_euler()
 v.location=V(world_coords(0,0,dist0))
 # Noise and radial falloff use generated coordinates. Map the vertical axis of the plane.
 for nd in sky.node_tree.nodes:
  if nd.type=='TEX_COORD' and nd!=tc:
   for li in list(nd.outputs['Object'].links):pipe(sky,nd,li.to_node,'Generated',li.to_socket.name)
 dist.inputs[1].default_value=(.662,.5,.484)
 bolt,_=luminous('Distant discharge • core',(.768,.947,1.),5)
 spark,_=luminous('Distant discharge • branches',(.447,.763,.884),2.17)
 def lightning(u,v,depth,start,finish,w,mat):
  pts=[(start,finish)]
  def split(p1,p2,n):
   a,b=p1;c,d=p2
   if not n:return [p1,p2]
   mid=((a+c)*.5+G(0,.122)*abs(b-d),(b+d)*.5+G(0,.039)*abs(b-d))
   return split(p1,mid,n-1)[:-1]+split(mid,p2,n-1)
  xy=split((u,v),(start,finish),depth)
  loc=[world_coords(x,z,26) for x,z in xy]
  veil(line('Forked light',loc,np.linspace(w,w*.22,len(loc)),mat,weatherSet,1,'POLY'))
  return xy
 xy=lightning(6.76,4.27,7,4.178,-3.492,.025,bolt)
 for j in range(8):
  x,z=xy[int(U(22,118))]
  lightning(x,z,5,x+U(-1.623,.721),z-U(.204,1.726),.009,spark)
 # Wind streaks at varying depth. Sparse in front of the face.
 for k in range(3):
  drops=[]
  rain,_=luminous('Squall • backlit spray',[(.217,.296,.328),(.275,.399,.446),(.147,.191,.195)][k])
  for j in range([386,223,117][k]):
   dist1=U(12,22) if k<2 else U(5.9,8.9)
   x=U(-.254,.254)*dist1;y=U(-.314,.314)*dist1
   if k==2 and x<.063*dist1 and y>0:continue
   ht=U(.012,.042)*dist1
   p=world_coords(x,y,dist1)
   end=world_coords(x+.365*ht,y-ht,dist1-.168*ht)
   r=U(.000091,.000223)*dist1
   drops.append(([p,p*.47+end*.53,end],[r*.026,r,r*.044]))
  veil(curves('Windblown rain',drops,rain,weatherSet,0))
thunder()
def beads():
 mat=shader('Rainwater • collected beads',(.39,.418,.423),.126)
 attr(bs(mat),'Transmission Weight',.776);attr(bs(mat),'IOR',1.333);attr(bs(mat),'Coat Weight',.241)
 verts=[];f=[]
 def drop(p,r,length):
  n=len(verts);N=9
  for j in range(7):
   a=pi*(j+.001)/6.002
   for i in range(N):
    q=2*pi*i/N
    verts.append(p+[r*sin(a)*cos(q),r*.72*sin(a)*sin(q),r*length*cos(a)])
    if j:
     v=n+(j-1)*N+i;w=n+(j-1)*N+(i+1)%N
     f.append((v,w,w+N,v+N))
 for j in range(174):
  x=U(-.623,.615);z=U(-.649,.622)
  if abs(z)<.097 or (abs(x)<.27 and z<-.534):continue
  p=FP(x,z,.0008)
  if p[1]<.093:continue
  r=.0015+.0067*rnd()**3
  drop(p,r,U(1.12,1.78))
 for x,z,depth in [(-.425,.472,.174),(.46,-.175,.198),(-.36,-.223,.21),(.237,.518,.185),(-.157,-.253,.118)]:
  path=[FP(x-.013*t+.006*sin(8*t),z-t*depth,.00066) for t in np.linspace(0,1,28)]
  line('Rain track',path,np.linspace(.00038,.00244,28),mat,weatherSet,1)
  drop(path[-1],.0077,1.83)
 for i in range(42):
  x=U(-1.99,1.97);z=U(-4.92,-2.37)
  drop(np.array([x,chest(x,z)+.059,z]),U(.0038,.0087),U(1,2.23))
 for nm in ['11   /   Free ends','16   /   Loosened ends']:
  q=bpy.data.objects[nm].data
  for j in range(17):
   c=q.curves[int(U(0,len(q.curves)-1))]
   drop(raw(c.points[-1].position),U(.003,.0097),U(1.1,2.38))
 ob=surf('Water • collected droplets',verts,f,mat,weatherSet)
beads()
for ob in weatherSet.objects:
 link_value(ob,'hide_render',ctl,'Storm',-1,1)
 link_value(ob,'hide_viewport',ctl,'Storm',-1,1)
