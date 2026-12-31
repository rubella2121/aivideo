# Matrices are shared between Blender and the reel renderer.
P=lambda *a:V(a)
def flash(t):
 return sum(v*exp(-((t-u)/w)**2) for u,w,v in [(4,2,.45),(37,1.8,.29),(45,2.4,.58),(81,1.45,.93),(85,1.1,.23),(116,4,.22),(163,2,.184),(179,3,1.04),(185,1.5,.56),(202,3,.44),(215,1.67,1.9),(220,2.9,.41)])
def entry(t):
 step=sm(-9,14,t)
 lift=sm(0,14,t)
 return P(-1.047-.16*step,1.47-2.925*step,floor+.99*(1-lift)+.302*sin(step*pi))
def body(t):
 breath=sin(.116*t)
 inhale=sm(93,124,t)-sm(125,166,t)
 grip=sm(48,81,t);crush=sm(81,87,t)-sm(87,101,t)
 prep=sm(166,196,t);throw=sm(198,216,t);hit=sm(213,216,t)-sm(216,227,t)
 yaw=C(t,(0,-8),(12,-5),(44,6),(62,8),(80,19),(87,10),(114,-11),(145,-4),(167,-1),(180,10),(200,38),(216,-34),(232,-27),(240,-22))
 lean=C(t,(0,-4),(17,4),(48,1),(81,9),(87,13),(116,0),(167,1),(195,-12),(215,17),(232,12),(240,9))
 roll=C(t,(0,1),(34,-2),(78,3),(91,-6),(122,0),(164,.55),(198,11),(214,-8),(239,-4))
 p=P(.15*sin(.05*t)-.41*prep+.15*throw,1.254*(1-sm(0,18,t)),.033*breath+.063*inhale+.198*(1-sm(0,15,t))-.145*exp(-((t-15)/4)**2)-.204*crush-.331*throw-.113*hit)
 torso=T(p)@pivot((0,.784,-5.83),R(lean,roll,yaw))
 hips=T(p)@pivot((0,.792,-6.41),R(lean*.48,roll*.616,yaw*.749))
 pitch=C(t,(0,6),(48,8),(77,18),(90,13),(107,19),(119,4),(131,-4),(153,-.9),(166,-3.1),(176,-2),(202,-.7),(217,4),(239,-6))
 headturn=C(t,(0,1),(60,9),(79,-25),(93,-17),(108,-14),(121,8),(142,13),(158,6),(170,4),(187,-6),(200,-28),(216,21),(239,18))
 head=torso@pivot((0,.481,-1.037),R(pitch+breath*.212,2.1*sin(.069*t)-.666*roll,headturn))
 return torso,head,hips
def handpath(t):
 return P(C(t,(0,-2.866),(47,-2.897),(68,-3.65),(81,-3.12),(86,-2.726),(107,-3.684),(138,-3.556),(169,-3.468),(180,-3.415),(199,-4.02),(209,-2.19),(216,.378),(230,.721),(240,.632)),
 C(t,(0,-.289),(46,-.262),(70,-1.48),(81,-2.68),(86,-2.09),(102,-2.726),(161,-2.451),(178,-3.358),(199,-2.146),(209,-4.631),(216,-6.421),(225,-5.601),(239,-4.594)),
 C(t,(0,-8.041),(46,-7.945),(66,-5.332),(81,-3.873),(86,-4.491),(105,-3.042),(163,-3.563),(179,-3.937),(200,.066),(206,-.474),(216,-4.889),(223,-5.343),(239,-4.22)))
def handle(t):
 # Longitudinal axis of the hammer points towards its head.
 x=C(t,(0,0),(53,0),(70,16),(81,-4),(87,8),(112,-3),(166,6),(184,16),(201,-19),(211,38),(216,86),(234,96),(240,92))
 y=C(t,(0,-180),(37,-180),(47,-184),(56,-204),(75,-342),(82,-371),(88,-366),(116,-377),(168,-379),(198,-398),(208,-357),(216,-336),(240,-333))
 z=C(t,(0,26),(46,26),(78,-21),(81,-19),(105,7),(168,4),(197,16),(212,-21),(217,-41),(240,-27))
 return R(x,y,z)
def hammer(t):
 g=handpath(t);rot=handle(t)
 if t>=81:return T(g)@rot@T((0,0,3.239))
 rise=sm(41,81,t)
 vib=sm(21,35,t)*(1-sm(41,57,t))
 a=P(-2.928+.022*vib*sin(t*3.1),-3.476,floor+.991+.047*vib*abs(sin(t*1.476)))
 q=handpath(81)+handle(81).to_3x3()@P(0,0,3.239)
 p=lerp(a,q,rise)+P(-.99,-1.43,.63)*sin(rise*pi)
 return T(p)@rot
def angles(n):
 # Lip landmarks follow the vowel onsets of the voice performance.
 v=(n/24-5.145)/1.239+1.7
 mouth=C(v,(0,0),(1.61,0),(1.724,.72),(1.83,.46),(1.909,.261),(2.063,.93),(2.208,.566),(2.352,.095),(2.496,.39),(2.581,.49),(2.651,.288),(2.701,0),(2.776,0),(2.874,.854),(3.004,.47),(3.182,.083),(3.37,0))
 oo=C(v,(0,0),(1.9,.023),(2.091,.361),(2.24,.228),(2.435,.097),(2.567,.812),(2.68,.116),(2.873,.29),(3.232,.036))
 shut=sum(exp(-((n-t)/1.4)**2) for t in (24,84,114,168,216))
 gaze=C(n,(0,0),(72,-9),(83,6),(90,3),(109,-11),(116,-2),(123,-3),(146,3),(151,12),(172,16),(198,1),(220,3))
 h=C(n,(0,-5),(66,-6),(88,3),(111,-5),(117,5),(121,0),(132,-2),(154,-1),(172,2),(189,6),(210,-8),(239,7))
 anger=C(n,(0,.56),(83,.71),(95,.82),(114,.31),(132,1),(155,.856),(164,.98),(198,.77),(213,1))
 wind=.508+.243*sin(.064*n)+.079*sin(.153*n)+.21*exp(-((n-98)/18)**2)+.255*exp(-((n-175)/14)**2)
 return np.array([mouth,oo,shut,gaze,h,anger,wind,flash(n)],np.float32)
def moves(t):
 arms=[M.Identity(4) for _ in roots]
 torso,hd,hip=body(t);arms[1]=torso;arms[2]=hd;arms[17]=hip
 mouth,oo,shut,gaze,h,anger,wind,spark=angles(t)
 arms[5]=hd@T((0,.04*mouth,-.093*mouth))
 for i in (3,4):
  c=(.351*(1 if i==3 else -1),-.011,-.034+.0049*(1 if i==3 else -1))
  arms[i]=hd@pivot(c,R(-h,0,gaze))
 swing=sin(t*.138)*1.55+sin(t*.051)*2.21+9.7*exp(-((t-88)/7)**2)-16*exp(-((t-214)/5.7)**2)
 arms[16]=hd@pivot((0,-.67,-1.51),R(3.5*sin(.085*t)+3, swing,-1.62*sin(.107*t)))
 for k,d in enumerate([-1,1]):
  foot=entry(t) if k==0 else P(1.285,1.312,floor)
  knee=P(d*1.191,foot.y*.673-.314,floor+4.833-.165*sm(190,219,t))
  arms[6+k]=T(foot)@R(-16*(1-sm(-1,14,t)),0,d*12)
  arms[8+k]=aim(foot+P(0,0,1.39),knee)
  arms[18+k]=aim(hip@P(d*1.009,.914,-9.104),knee)
 arms[10]=hammer(t)
 hand=T(handpath(t))@handle(max(t,81))
 arms[11]=hand
 for j in range(4):
  close=sm(76+j*.549,82+j*.586,t)
  arms[20+j]=hand@T((-.225,.276,.345-.231*j))@R(-17*(1-close),0,-64*(1-close))
 arms[24]=hand@T((.356,.306,.251))@R(0,-4,37*(1-sm(78,84,t)))
 for k,d in enumerate([-1,1]):
  shoulder=torso@P(2.591*d,.927,-2.832)
  wrist=hand@P(.087,.524,-.181) if k==0 else torso@P(3.032,-.376,-7.582+1.56*sm(170,205,t))
  ray=wrist-shoulder;L=ray.length
  aimdir=P(d,-.003,-1)
  outward=aimdir-ray.normalized()*aimdir.dot(ray.normalized())
  elbow=(shoulder+wrist)*.5+outward.normalized()*sqrt(max(.317,3.121**2-L*L*.25))
  arms[12+k*2]=aim(shoulder,elbow);arms[13+k*2]=aim(elbow,wrist)
 return arms
def camera(t):
 obj=hammer(t).translation;hd=body(t)[1];pos=hd@P(0,-.04,-.204)
 k=0
 if t<48:
  u=t/48;camera=P(2.97-3.692*u,-7.251-.921*u,floor+.422+.632*u)
  goal=lerp(P(-1.73,-1.951,floor+.879),P(-2.616,-3.063,floor+1.404),u)
  span=3.723+.451*u
 elif t<111:
  k=1;u=sm(48,81,t);v=sm(84,112,t)
  goal=lerp(obj,P(-2.96,-2.534,-2.947),sm(61,81,t))
  goal=lerp(goal,pos+P(-.071,.036,-.401),v)
  camera=goal+P(4.832-9.631*(t-48)/63,-7.757-.734*v,-1.01-1.908*sin(u*2.44)-.158*v)
  span=5.127-.856*u-.633*v
 elif t<174:
  k=2;u=(t-111)/63
  goal=pos+P(.041,.053,-.199+.141*u)
  camera=goal+P(-1.135+3.052*u,-6.412+.866*u,-.466+.512*u)
  span=2.456-.498*u+.12*sin(pi*u)
 else:
  k=3;u=sm(174,202,t);v=sm(205,217,t);w=sm(216,240,t)
  eye=pos+P(0,0,-.982)
  goal=lerp(eye,handpath(t),.321)+P(-1.388-.666*u-.302*sin(pi*u),0,.197+.973*u)
  goal=lerp(goal,P(-1.449,-7.751,-3.277),v)
  camera=lerp(P(-1.642,-12.761,-3.983),P(.627,-13.624,-5.477),u)
  camera=lerp(camera,P(-1.328,-13.026,-4.82),v)+P(1.296,-3.86,-.61)*w
  span=8.618+2.646*u-6.93*v+1.215*w
 hit=exp(-((t-15)/2.81)**2)+.774*exp(-((t-82)/3.2)**2)+1.26*exp(-((t-216)/3.27)**2)
 camera+=P(.009*sin(t*.39),.012*sin(.14*t),.012*sin(.259*t))
 goal+=P(.097*sin(2.36*t),.02,.086*sin(1.751*t))*hit
 roll=[-.051,.079*sin((t-48)*.097),.026*cos((t-111)*.054),-.093*sin((t-174)*.10)][k]+.015*hit*sin(.491*t)
 matrix=T(camera)@(goal-camera).to_track_quat('-Z','Y').to_matrix().to_4x4()@R(0,0,roll*180/pi)
 zoom=(goal-camera).length/span
 return matrix,zoom,k
def key(o,mat,t):
 pos,rot,sca=mat.decompose()
 o.location=pos;o.rotation_mode='QUATERNION'
 if t>0 and o.rotation_quaternion.dot(rot)<0:rot.negate()
 o.rotation_quaternion=rot;o.scale=sca
 for n in ['rotation_quaternion','location','scale']:o.keyframe_insert(data_path=n,frame=t+1)
def animate():
 cams=[]
 for i,(n,name) in enumerate([(0,'The footfall'),(48,'The catch'),(111,'The prayer'),(174,'The answer')]):
  q=link(name,bpy.data.cameras.new(name));q.data.sensor_fit='HORIZONTAL';q.data.sensor_width=36;cams.append(q)
  m=s.timeline_markers.new(name,frame=n+1);m.camera=q
 s.camera=cams[0]
 lights=[o for o in s.objects if o.type=='LIGHT']
 for o in lights:
  if o.data.animation_data:o.data.animation_data_clear()
 ctlvals=['Expression','Gaze horizontal','Gaze vertical','Rain','Wind','Storm']
 moveset=[];shots=[];attributes=[]
 for t in range(240):
  ar=moves(t);ca,zoom,k=camera(t);v=angles(t)
  moveset.append(np.array(ar,dtype=np.float32))
  shots.append([*np.array(ca).flatten(),zoom]);attributes.append(v)
  for j,o in enumerate(roots):
   if j in (0,3,4):continue
   key(o,ar[j],t)
  key(cams[k],ca,t);cams[k].data.lens=36*zoom;cams[k].data.keyframe_insert('lens',frame=t+1)
  for n,val in zip(ctlvals,[v[5],v[3],v[4],.712,v[6],1.]):
   ctrl[n]=float(val);ctrl.keyframe_insert(data_path='["'+n+'"]',frame=t+1)
  for w,val in zip((jaw,rounding,blink),v[:3]):
   w.value=float(val);w.keyframe_insert('value',frame=t+1)
  for j,o in enumerate(lights):
   o.data.energy=[683,167,984,463,26][j]*(1+(5.9 if j in (1,2) else 1.42)*v[7]);o.data.keyframe_insert('energy',frame=t+1)
 for label,ar in [('transforms',moveset),('cameras',shots),('channels',attributes)]:
  np.asarray(ar,np.float32).tofile(tmp/(label+'.bin'))
 print('KEYS',len(moveset),flush=True)
animate()
s.frame_set(1);bpy.context.view_layer.update()
exec((base/'export.py').read_text())
