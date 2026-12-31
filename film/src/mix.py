from cast import *
rng=np.random.default_rng(301)
N=R*60;seconds=np.arange(N)/R
v=np.zeros((N,2));mus=np.zeros_like(v);sfx=np.zeros_like(v)
def db(amp):return 10**(amp/20)
def level(x,vol):return x*db(vol)/max(1e-6,np.max(np.abs(x)))
def rms(x,vol):return x*db(vol)/max(1e-7,np.std(x))
def env(curve):return np.interp(seconds,*zip(*curve))[:,None]
def at(track,time,x,pan=0):
 if x.ndim==1:x=x[:,None]*np.array([1-pan,1+pan])[None,:]
 i=round(time*R);j=min(N,i+len(x))
 track[max(0,i):j]+=x[max(-i,0):j-i]
def noise(d,lo,hi):return band(rng.normal(size=int(d*R)),lo,hi)
def room(x,L,hf):
 n=int(L*R);t=np.arange(n)/R
 y=np.zeros((len(x)+n-1,2))
 for i in range(2):
  ir=band(rng.normal(size=n),110,hf)*np.exp(-6*t/L)*np.clip((t-.021)*50,0,1)
  ir/=np.linalg.norm(ir)
  for k in [.038,.067,.087,.124,.175]:
   if k<L:ir[int((k+i*.003)*R)]+=.31*(1-k/L)
  y[:,i]=ss.fftconvolve(x,ir)
 return y
for a,x,w in lines:
 x=rms(x,-21.2 if w=='s' else -20.2)
 x=.84*np.tanh(x*1.35)
 if w=='t':x=x*1.14
 if w=='m' and a==28.58:x=x*1.1
 at(v,a,x)
 length,send={'j':(2.4,.26),'m':(1.96,.187),'t':(2.2,.29),'s':(.74,.126)}[w]
 at(v,a,room(x,length,4600)*send)
 if w in ['j','t']:
  low=band(x,62,182)
  at(v,a+.008,low*.21)
  at(v,a+.216,band(x,99,3400)*.086,-.17)
  at(v,a+.353,band(x,99,2000)*.051,.18)
sf.write('cache/proof.wav',v,R)
def clip(f,a,start,end,vol,rate=1,pan=0,fi=.03,fo=.10,l=40,h=16900,reverse=False):
 x=seg(get(f),start,end)
 if reverse:x=x[::-1]
 x=fade(band(stretch(x,rate),l,h),fi,fo)
 at(sfx,a,level(x,vol),pan)
def impact(a,vol,dec=.36,f=52):
 t=np.arange(int(dec*5*R))/R
 hit=np.sin(2*np.pi*(f*t-1.7*np.exp(-31*t)))*np.exp(-t/dec)
 hit+=noise(len(t)/R,81,320)[:len(t)]*np.exp(-t*9)*1.7
 at(sfx,a,level(fade(hit,.002,.02),vol))
def rush(a,d,lo,hi,vol,pan=0):
 z=noise(d,lo,hi);t=np.arange(len(z))/len(z)
 z*=np.sin(t*np.pi)**2.2
 at(sfx,a,level(z,vol),pan)
def burst(a,d,lo,hi,vol,pan=0):
 z=noise(d,lo,hi)
 z*=np.exp(-np.arange(len(z))*6/len(z))
 at(sfx,a,level(fade(z,.0006,.005),vol),pan)
def heartbeat(a,vol):
 impact(a,vol,.09,61);impact(a+.185,vol-3,.064,78)
def ring(a,vol,rate):
 b=fade(stretch(get('bell')[:int(R*3.6)],rate),.001,.2)
 b=level(b,vol);at(sfx,a,b);at(sfx,a,room(b,2.94,7000)*.25)
# Separate ambience, close foley, music and dialogue returns
music=sf.read('snd/score.wav')[0]
mus+=music*db(env([(0,3),(7,4),(9,1),(10,-9),(15,-10),(18,-9),(20,0),(21,4),(27,7),(28,-1),(29,-7),(31,-4),(32.3,-8),(39,-9),(42,3),(46,4),(47,0),(47.75,-5),(49,-5),(50,-10),(54.29,-10),(54.6,-4),(55.65,-4),(55.94,-60),(60,-60)]))
clip('weather',0,1.38,4.3,-10,.8,fi=.005,fo=.74,h=4400)
rush(.05,.69,86,1250,-13,-.1)
impact(.666,-8,.18);clip('sea',.57,15.77,16.69,-13,.76)
burst(.667,.49,133,2700,-13)
clip('breath',.91,0,.81,-23,.86)
clip('factory',.87,0,2.1,-25,1.59,h=4410)
impact(1.25,-12,.18,69);burst(1.253,.28,283,7305,-16)
clip('stone',1.25,7.82,8.16,-17,.66,.08,fi=.005)
clip('factory',3.56,0,5.23,-14,.96,fi=.36,fo=.52)
clip('breath',3.87,1.02,2.13,-21,.87)
rush(4.41,.61,130,3410,-19,.15);impact(4.85,-12,.38,38)
clip('factory',5.03,1.5,5.14,-17,1.12,-.25,fo=.2)
clip('factory',6.48,6.8,7.41,-17,1.18,.22)
clip('breath',6.71,0,.72,-19)
clip('stone',7.62,6.54,6.92,-22,.77,.19)
clip('factory',8.44,7.31,8.76,-8,.77)
for k in range(11):burst(8.76+rng.random()*.22,.028,2104,11600,-21+rng.random()*6,rng.uniform(-.7,.7))
impact(8.81,-13,.21,62)
clip('breath',9.24,6,7.11,-16,.72)
rush(9.36,.8,80,810,-16);impact(9.78,-12,.48,44)
clip('stone',9.1,0,6.6,-20,1.7)
impact(11.45,-15,.53,41)
for k in range(56):burst(10+rng.random()*8,.05,500,5100,rng.uniform(-46,-29),rng.uniform(-.75,.75))
rush(14.24,.86,140,1453,-20,.18)
clip('stone',15.78,4.8,9.7,-21,1.19)
for a in (15.76,16.45,17.15):impact(a,-13,.28,56-(a-15.76)*13)
heartbeat(20.63,-13)
clip('sea',20.87,.22,18.88,-29,1.28,.13)
clip('surf',21,0,9,-28,1.49,h=1150)
clip('factory',21.64,7.3,8.56,-24,.82,0,fo=.23)
heartbeat(22.43,-19);heartbeat(24.22,-15)
clip('sea',23.67,15.51,17.63,-16,1.04)
clip('stone',24.38,.2,5.2,-23,1.24)
rush(25.4,.9,175,1863,-23)
clip('stone',27.44,4.89,9.4,-16,1.24)
clip('sea',27.44,15.59,16.93,-12,.93)
impact(28.04,-12,.51,45)
clip('surf',27.87,0,8.5,-28,1.27,h=3550)
rush(30.2,.89,338,7250,-23,.16)
impact(31.28,-14,.35,57)
clip('stone',31.57,7.34,9.8,-18,.98)
clip('sea',33.7,.3,14.9,-30,.97,-.13)
clip('stone',34.21,.2,5.8,-22,1.08)
rush(37.56,1.18,300,5600,-25,-.25)
clip('sea',40.42,15.44,16.93,-12,.96)
clip('breath',41.38,0,.75,-26,1.12)
heartbeat(44.32,-18)
clip('surf',43.29,.45,4.37,-31,1.22,h=1932)
clip('breath',47.18,4.21,5.21,-14,.81)
rush(47.10,.95,184,1844,-17);heartbeat(47.62,-9)
clip('weather',46.71,.05,8.68,-8,1.05,fo=.65)
clip('surf',47.89,.11,9.9,-18,.81,fo=.21)
clip('weather',48.24,.77,4.2,-12,1.31,-.12,h=1900)
impact(48.25,-11,.5,41)
clip('stone',49.14,6.17,7.23,-15,.94)
clip('surf',49.45,0,9,-26,.716,.24)
clip('factory',52.68,7.31,7.98,-27,.64,-.23)
clip('weather',54,1.18,2.9,-11,1.04,fo=.08)
impact(54.98,-9,.29,55)
clip('surf',54.63,1.99,3.89,-13,.68)
rush(55.16,.69,125,4113,-8,-.16);rush(55.34,.52,330,7257,-12,.22)
# Bronze, then the sympathetic iron response
ring(55.89,-7,1.48)
ring(55.897,-11,2.27)
impact(56.048,-14,.37,40)
burst(56.154,.28,3800,12500,-29,.26)
clip('surf',56.11,1,2.68,-34,.9,fi=.05,fo=1.1,l=2500)
ring(57.42,-20,3.78)
clip('surf',57.46,1.38,4.5,-25,.92,fi=.98,fo=.61,h=2000)
impact(58.82,-9,.38,44)
rush(58.45,.68,89,900,-16)
ring(58.81,-15,5.1)
mix=v+mus+sfx
mix=ss.sosfilt(ss.butter(2,31,btype='highpass',fs=R,output='sos'),mix,axis=0)
gain=np.maximum(1,gaussian_filter1d(maximum_filter1d(abs(mix).max(1),4800)[::48],10)/.82)
mix/=np.interp(np.arange(len(mix))/48,np.arange(len(gain)),gain)[:,None]
mix*=env([(0,0),(.018,1),(59.68,1),(59.999,0)])
print('mix',abs(mix).max(),np.std(mix))
sf.write('cache/mix.wav',np.clip(mix,-.96,.96),R,subtype='PCM_24')
