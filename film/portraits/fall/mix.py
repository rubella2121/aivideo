"""Stereo dub for 240 frames. Frame numbers in the score are zero-based."""
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal
import subprocess
root=Path(__file__).resolve().parent
d=root.parent/'work'/'fall'
library=root.parents[1]/'snd'
tmp=Path('/dev/shm/prayer')
subprocess.run(['ffmpeg','-v','error','-y','-i',str(library/'thor.wav'),'-af','rubberband=tempo=0.8071025:pitch=0.97:window=long:transients=mixed',str(tmp/'voice.wav')],check=True)
R=48000
src={}
for name in ['voice','weather','sea','surf','iron','bell','breath','thud','strike','electric']:
 path=tmp/'voice.wav' if name=='voice' else d/'iron.wav' if name=='thud' else (d if name in ('strike','electric') else library)/(name+'.wav')
 x,r=sf.read(path,always_2d=True)
 assert r==R
 src[name]=x
def filter(x,hi=0,lo=0):
 for cut,typ in ((hi,'highpass'),(lo,'lowpass')):
  if cut:x=signal.sosfilt(signal.butter(2,cut,typ,fs=R,output='sos'),x,axis=0)
 return x
def put(dest,name,at,start,end,gain,speed=1,pan=0,hi=0,lo=0,fi=.006,fo=.063):
 x=src[name][round(start*R):round(end*R)]
 if speed!=1:x=signal.resample_poly(x,100,round(speed*100),axis=0)
 x=filter(x,hi,lo)
 t=np.arange(len(x))/R
 shape=np.minimum(1,t/fi)*np.minimum(1,t[::-1]/fo)
 x=x*gain*shape[:,None]*np.sqrt([1-pan,1+pan])
 a=round(at*R);i=max(-a,0);n=min(len(x),len(dest)-a)
 dest[a+i:a+n]+=x[i:n]
def track():return np.zeros((R*10,2))
def curve(*pairs):return np.interp(np.arange(R*10)/R,*zip(*pairs))[:,None]
def echo(x,decay,cut,amount):
 rng=np.random.default_rng(9421);dt=np.arange(int(R*decay*1.6))/R
 y=track()
 for i in range(2):
  h=rng.normal(size=len(dt))*np.exp(-dt*4.91/decay)*np.clip((dt-.033)*46,0,1)
  h=filter(h,166,cut)
  h/=np.linalg.norm(h)
  for t,gain in zip([.042+i*.011,.099-i*.007,.165+i*.016,.281-i*.015],[.53,.48,.357,.215]):h[int(t*R)]+=gain
  y[:,i]=signal.fftconvolve(x[:,i],h)[:len(x)]
 return x+amount*y
bg=track();foley=track();heavy=track();line=track()
put(bg,'sea',-.2,3,14,2.63,1,hi=35)
put(bg,'surf',-.08,0,10,.531,.911,hi=58)
put(bg,'strike',-.063,0,12,1.073,hi=49)
put(bg,'weather',-1.3,3.276,13.8,.57,.74,lo=268)
bg*=curve((0,.786),(.48,.97),(1.47,.978),(2.87,.694),(3.36,1),(4.146,.487),(5,.338),(6.88,.29),(7.35,.624),(7.59,1),(8.67,.73),(9.6,1),(10,.74))
# The foot, splash and underwater weight. A distant bell precedes the wake-up.
put(heavy,'thud',.437,.82,1.71,.65,.77,.26,lo=510)
put(foley,'iron',.415,0,.86,.242,.79,.24,lo=5500)
put(foley,'bell',.985,0,2.8,.279,.456,-.35,lo=4700)
put(foley,'thud',1.074,2.47,3.275,.94,.776,-.17)
put(foley,'thud',1.327,5.38,6.25,.912,.852,-.33)
put(heavy,'weather',1.261,2.35,3.975,.396,.726,-.13,lo=229,fi=.18,fo=.39)
# Water detaches from the head. Tiny arcs track the bronze on its turn.
put(foley,'strike',1.564,.406,1.506,.614,1.13,-.18,hi=215)
put(foley,'electric',1.381,.089,1.611,.861,.807,-.29,lo=8064)
put(foley,'electric',1.648,4.623,5.98,.437,.948,-.182,hi=153)
put(foley,'electric',2.037,1.935,3.452,.317,1.04,0,lo=6051,fi=.17,fo=.313)
put(foley,'iron',2.591,0,1.05,.38,.687,-.211)
# The hand closes at frame 81, then the plate and wrist settle.
put(heavy,'thud',3.217,7.07,8.189,1.914,.902,-.186,lo=6403)
put(heavy,'weather',3.077,1.347,3.438,.676,.62,-.103,lo=1927,fo=.56)
put(foley,'iron',3.183,0,.95,1.034,.91,-.15)
put(foley,'thud',3.541,3.75,4.706,.613,.84,-.11)
put(foley,'thud',3.891,5.116,6.05,1.838,.827,.24)
put(foley,'breath',4.116,2.41,3.613,1.181,.92,hi=79,lo=7210)
# Dialogue, lifted tail on the last word and short lateral reflections.
put(line,'voice',4.742,1.68,4.588,6.24,hi=57,fi=.11,fo=.156)
line*=curve((0,1.2),(5.29,1.22),(5.471,.896),(5.676,.914),(5.996,1.774),(6.292,1.836),(6.498,1.347),(6.917,1.73),(7.387,1.028))
line+=.317*filter(line,1873,6733)
line=.392*np.tanh(line/.37)
line=echo(line,1.42,3798,.171)
# Discharge on the high guard and final downward impact.
put(foley,'electric',7.188,4.501,6.5,.877,.726,-.252,lo=12200)
put(heavy,'weather',7.186,1.22,4.431,.77,1.061,-.187)
put(foley,'electric',7.411,1.813,3.814,.669,1.322,-.29,lo=7986,fi=.128,fo=.139)
put(foley,'thud',7.85,5.313,6.107,1.144,.93,.235)
put(foley,'iron',8.118,0,.85,.473,.739,-.147,lo=4441)
put(bg,'surf',8.16,2.351,3.421,1.148,1.19,hi=313,fi=.435)
put(heavy,'thud',8.734,.726,1.756,1.02,.926)
put(heavy,'weather',8.78,1.421,2.663,.936,.623)
put(foley,'electric',8.677,4.586,5.945,.59,.549,lo=3223)
put(foley,'thud',8.847,3.748,4.821,1.171,.862,-.06,hi=91)
put(heavy,'weather',8.652,2.598,3.943,.73,.869,lo=1461)
put(foley,'thud',9.072,3.764,4.94,1.168,.96,.381)
put(foley,'thud',9.256,9.65,10,.431,.722,-.38)
put(foley,'electric',9.214,.267,1.395,.428,1.41,.19)
fx=echo(foley,1.204,5922,.177)+echo(heavy,1.76,1789,.161)
mix=filter(bg+line+fx,32)
mix*=curve((0,0),(.028,1),(9.609,1),(9.856,.655),(9.975,.064),(9.9999,0))
mix=.856*np.tanh(1.562*mix)
sf.write(d/'Soundtrack.wav',mix,R,subtype='PCM_16')
for n,y in zip(['dialogue','ambience','effects'],[line,bg,fx]):
 sf.write(tmp/(n+'.wav'),y,R,subtype='FLOAT')
