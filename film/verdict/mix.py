from dialogue import *
import sys
bed='inputs/Rain.ogg'
roll='inputs/Rain_and_thunder.ogg'
storm='inputs/Storm_thunderbolts.ogg'
deep='inputs/thunder.mp3'
def pos(t):return round(t*R)
def pan(z,p=0):
 if z.ndim==1:z=z[:,None]
 return np.float32(z*np.sqrt([1-p,1+p]))
def mixcut(small,film=False):
 dur=45.5 if film else 13.5 if small else 96
 size=pos(dur)
 rng=np.random.default_rng(8251)
 def buf():return np.zeros((size,2),np.float32)
 dialog=buf();effects=buf();room=buf();front=buf()
 t=np.arange(size)/R
 def at(ch,start,z):
  x=pos(start);l=max(0,-x);m=min(len(z),len(ch)-x)
  if l<m:ch[x+l:x+m]+=z[l:m]
 def curve(*knots):return np.interp(t,*zip(*knots))[:,None].astype('f')
 def space(z,decay,wet):
  n=pos(decay)
  s=[]
  for k in (0,1):
   tx=np.arange(n)/R
   h=band(rng.normal(size=n),128,4150)*np.exp(-6.51*tx/decay)*np.clip((tx-.031)/.035,0,1)
   h/=np.linalg.norm(h)
   for a,p in [(.045+k*.01,.38),(.127-k*.014,.34),(.214+k*.019,.19)]:h[pos(a)]+=p
   s.append(ss.fftconvolve(z,h)*wet)
  return np.stack(s,axis=1)
 jobs=cues if not small else [(0,*cues[19][1:-1],.984),(2.235,*cues[20][1:]),(4.526,*cues[24][1:-1],1.012),(9.172,*cues[25][1:])]
 if film:
  timing=[(0,0),(2.44,1),(7.206,3),(11.225,4),(12.884,5),(17.088,6),(19.68,8),(23.211,11),(26.659,16),(30.588,19),(34.235,20),(36.526,24),(41.172,25)]
  jobs=[(t0,*cues[k][1:])for t0,k in timing]
  jobs[3]=(*jobs[3][:4],9.62,1.)
  jobs[9]=(*jobs[9][:5],.992)
 for j,(start,ch,f,a,b,rate) in enumerate(jobs):
  z=vowel(ch,f,a,b,rate,-19.75 if ch in 'mtj' else -20.1)
  if ch=='t':z=z*1.126
  if ch=='j' and not small and j in (13,14,22,23):z=.827*z+.217*band(z,62,510)
  if ch=='m' and not small and j in (12,16,17):z*=1.05
  if ch=='n' and not small and j==2:z*=.925
  at(dialog,start,pan(z))
  L,send={'n':(.484,.068),'s':(.783,.138),'j':(2.04,.242),'m':(1.77,.164),'t':(2.12,.294)}[ch]
  at(room,start,space(z,L,send))
  if ch in 'jt':
   at(room,start+.008,pan(band(z,67,189)*.195))
   at(room,start+.22,pan(band(z,166,3700)*.076,-.25))
   at(room,start+.347,pan(band(z,140,3100)*.061,.17))
 def sound(f,start,a,b,peak,rate=1,p=0,fi=.012,fo=.115,lo=47,hi=13526,track=None):
  if track is None:track=effects
  x=read(f)[pos(a):pos(b)]
  if rate!=1:x=ss.resample_poly(x,round(100*rate),100,axis=0)
  z=fade(band(x,lo,hi),fi,fo)
  at(track,start,pan(z*gain(peak)/max(1e-6,np.max(abs(z))),p))
 def rain(a,b,amp,cut=9896):
  t0=a;k=0
  while t0<b:
   off=.83+(k*.84)%1.8
   length=min(7.44,b-t0);spd=[1.04,.9,1.088,.81][k%4]
   sound(bed,t0,off,off+length/spd,amp,spd,(-1)**k*.13,.21 if k==0 else .51,.56,76,cut)
   t0+=length-.51;k+=1
   if length<=.95:break
 def metal(t,vol,rate=1,p=0):
  sound('iron',t-.156*rate,.009,.934,vol,rate,p,fi=.003,fo=.23)
 def water(t,vol,s=16.89,rate=1,p=0):
  sound('bath',t,s,s+1.17,vol,rate,p,fi=.01,fo=.29)
 def bell(t,vol,rate=1.8,length=4):
  z=take('gong',1.859,1.859+length/rate)
  z=fade(ss.resample(z,round(len(z)*rate)),.001,length*.68)
  z=z*gain(vol)/abs(z).max()
  at(front,t-.101*rate,pan(z))
  at(front,t-.101*rate,space(z,1.746,.196))
 def thud(t,vol,rate=1.3):
  sound(storm,t-.144*rate,6.212,6.819,vol,rate,lo=37,hi=273)
 def fight(start):
  rain(start-.53,start+8.4,-17)
  sound(deep,start-.38,10.87,19.762,-13,.957,fi=.45,fo=.624,hi=1134)
  sound(storm,start-.314,5.818,9.812,-9,1.021,.2,.157,.61,hi=4586)
  sound(roll,start+2.048,2.58,8.74,-18,.904,-.27,.423,.37,hi=5835)
  metal(start+1.337,-16,2.63,-.34)
  metal(start+2.16,-19,1.57,.15)
  water(start+3.186,-19,20.69,1.23,.19)
  sound(storm,start+3.865,34.51,38.07,-9,.789,-.07,.39,.58,hi=5210)
  if not small:
   sound(roll,start+6.22,3.184,7.366,-15,1.144,0,.86,.529)
   metal(start+5.46,-19,1.176,-.19)
   thud(start+6.944,-14,1.069)
   start+=3.16
  for i,(x,w) in enumerate([(4.78,-11),(5.39,-12),(6.137,-10)]):
   water(start+x-.071,w,[16.974,6.99,13.21][i],.78+.08*i,-.25)
   thud(start+x,w-2,.85+.13*i)
  metal(start+5.46,-20,1.326,-.19)
  metal(start+6.33,-14,2.527,.11)
  sound(storm,start+6.434,5.73,7.68,-8,1.047,fi=.32,fo=.372)
  hit=start+7.177
  thud(hit,-6,1.49)
  sound('bath',hit-.083,3.662,4.928,-8,.78,.05,fi=.02,fo=.378)
  metal(hit+.017,-7,2.062,.077)
  bell(hit+.119,-11,1.79,4.62)
  bell(hit+.122,-18,2.84,5.096)
  # Brass rings after the wave has left the track.
  effects[:]*=curve((0,1),(hit+.18,1),(hit+.342,.019),(hit+1.523,.082),(hit+3.81,.53))
  sound('bath',hit+.482,14.728,15.753,-22,1.2,.47,track=front)
  rain(hit+1.54,start+13.61,-24)
  sound(deep,hit+.793,11.55,15.961,-21,1.05,.17,.74,.8,hi=700)
 if film:
  rain(-.62,4.9,-20)
  sound(storm,-.384,5.87,9.61,-12,1.02,-.2,.21,.53,hi=2210)
  sound(roll,2.41,2.581,13.5,-18,.907,fi=.71,fo=.57)
  water(.105,-13,6.928,.77,.2)
  thud(.082,-13,.913)
  metal(2.54,-19,1.8)
  metal(4.65,-14,1.176,-.26)
  bell(5.011,-13,1.79,3.372)
  thud(5.156,-14,.784)
  water(5.27,-12,13.178,.931)
  sound(storm,5.82,7.75,13.1,-23,1.41,.23,.72,1.22,lo=89,hi=2720)
  water(6.319,-20,16.917,.888,-.12)
  metal(7.08,-20,1.63,.2)
  metal(10.563,-21,1.43,.14)
  metal(11.72,-21,.812,.25)
  metal(12.207,-8,.729,.18)
  metal(12.231,-11,2.638,-.15)
  water(12.29,-15,17.008,.807)
  thud(12.36,-13,1.53)
  bell(12.84,-21,3.266,6.18)
  sound(deep,12.27,10.52,23.2,-21,.968,-.18,.93,1.27,hi=740)
  water(13.11,-16,6.961,1.19,.08)
  sound(bed,14.62,1,8.15,-27,1.32,.18,1.19,1.41,hi=2380)
  metal(15.412,-19,2.854,.16)
  thud(15.47,-16,1.566)
  for i in range(5):metal(17.311+i*.168,-22+i*.96,1.019+i*.092,.51-.21*i)
  sound(storm,18.355,35.233,38.63,-15,1.268,.162,.05,.77,hi=1952)
  thud(20.483,-15,.821);thud(20.747,-18,.752)
  thud(21.602,-14,.827);thud(21.868,-17,.706)
  water(22,-13,16.958,1.407,.21)
  sound(deep,22.95,10.867,20.37,-20,.991,.212,1,.971,hi=1100)
  sound(roll,23.07,4.92,10.982,-23,1.053,.214,.96,.731,hi=2962)
  bell(23.61,-21,2.976,4.31)
  water(24.52,-17,6.882,1.05,-.12)
  metal(25.29,-21,2.79)
  water(26.96,-19,17.048,1.18,.27)
  water(27.91,-16,16.88,1.01,.12)
  thud(29.352,-12,.814);thud(29.61,-16,.712)
  sound(storm,29.052,5.942,9.542,-12,1.01,.1,.24,.81,hi=3400)
  rain(29.44,32.55,-18)
  metal(31.42,-18,1.62,.31)
  fight(32)
  bell(43.936,-17,3.17,4.12)
  thud(43.896,-13,1.88)
 elif small:
  fight(0)
  bell(11.936,-17,3.17,4.12)
  thud(11.896,-13,1.88)
 else:
  rain(-.352,4.533,-20)
  sound(storm,-.37,5.87,9.61,-13,1.02,-.2,.21,.53,hi=2210)
  sound(roll,2.87,2.581,17.72,-17,.907,fi=.71,fo=.57)
  metal(2.69,-19,1.8)
  bell(5.067,-15,1.79,3.372)
  thud(5.267,-13,.784)
  water(5.25,-12,13.178,.931)
  sound(storm,5.96,7.75,15.1,-21,1.413,.21,.692,1.22,lo=89,hi=2800)
  metal(7.093,-16,1.719,.22)
  water(8.31,-15,16.917,.888,-.12)
  thud(9.83,-10,.812)
  water(9.745,-15,6.702,1.237,.28)
  metal(10.777,-20,.831)
  sound(roll,11.252,3.6,12.53,-19,1.09,.06,.4,.75,hi=3824)
  metal(13.833,-17,1.133,.21)
  metal(14.382,-8,.742,.17);metal(14.4,-14,2.69,-.13)
  water(14.601,-16,17.008,.89)
  thud(14.832,-15,1.42)
  bell(18.848,-21,3.266,6.48)
  for i,q in enumerate((18.77,29.8,39.2,50.16,60.418)):
   sound(deep,q,10.52,23.2,-20-i%2,.948+.021*i,(-1)**i*.18,.964,1.27,hi=718)
   sound(bed,q+1.45,1,8.492,-27,1.4,0,1.8,1.94,hi=2308)
  water(19.154,-19,6.83,1.23,.12)
  metal(21.203,-20,2.79)
  thud(23.528,-13,1.758)
  sound(storm,26.755,35.233,38.63,-16,1.268,.162,.05,.77,hi=1952)
  for i in range(5):metal(28.542+i*.108,-20-i,1.939-.163*i,.48-.2*i)
  thud(31.443,-14,1.751)
  thud(33.201,-18,.736);thud(33.46,-20,.691)
  metal(34.466,-22,.869,.17)
  water(34.58,-14,15.31,1.378,.239)
  thud(36.238,-15,1.29)
  metal(38.86,-18,3.36)
  water(40.639,-13,6.882,1.05,-.117)
  sound(storm,41.862,6.484,12.97,-17,1.54,.084,.53,1.216,hi=1532)
  for i in range(3):metal(43.947+i*.329,-19,1.59+i*.34,-.5+i*.5)
  thud(46.26,-16,1.138)
  thud(51.906,-13,1.102);water(51.822,-17,16.932,.786)
  water(53.831,-16,7.06,1.13,.19)
  water(55.462,-15,13.241,1.53,-.2)
  for t0 in (59.96,61.581,63.492):water(t0,-18,17.032,1.15)
  thud(65.858,-12,.761);thud(66.126,-15,.71)
  fight(66.42)
  water(77.877,-17,14.71,1.65)
  sound('bath',79.585,16.866,18.66,-9,1.077,track=front)
  sound('iron',79.60,.014,.86,-10,3.211,.217,track=front)
  sound(storm,79.618,6.284,7.98,-11,1.529,lo=36,hi=374,track=front)
  sound(deep,81.82,10.835,24.28,-19,1,.1,1.17,1.338,hi=1548)
  rain(82.01,95.23,-27)
  metal(84.33,-17,2.56)
  bell(91.128,-19,3.114,4.94)
  thud(94.70,-12,1.865)
  metal(94.742,-17,2.81)
  captions()
  sf.write('build/dialogue.wav',dialog,R)
  sf.write('build/foley.wav',np.clip(effects+front,-.974,.974),R)
 mix=band(dialog+room+effects+front,30,17670)
 mix*=curve((0,0),(.035,1),(dur-.532,1),(dur-.015,0))
 mix=.899*np.tanh(1.448*mix)
 sf.write('build/short.wav' if film else 'build/spot.wav' if small else out/'Episode-01.wav',mix,R)
 print('spot' if small else 'full',dur,len(mix),np.std(mix),np.max(abs(mix)))
if __name__=='__main__':
 if "film" in sys.argv:mixcut(True,True);sys.exit(0)
 mixcut(True)
 if 'short' not in sys.argv:mixcut(False)
