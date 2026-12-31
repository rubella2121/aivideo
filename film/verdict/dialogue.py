# Cut dry, pre-existing performances at word boundaries. Voice IDs stay in the studio.
from pathlib import Path
import numpy as np, soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
from functools import lru_cache
import csv,json,subprocess
R=48000
N=96*R
out=Path('build/episode');out.mkdir(parents=True,exist_ok=True)
def band(x,lo=35,hi=16500):
 return ss.sosfilt(ss.butter(2,[lo,hi],btype='bandpass',fs=R,output='sos'),x,axis=0)
def gain(d):return 10**(d/20)
def fade(x,fi=.018,fo=.05):
 u=np.arange(len(x))/R
 g=np.clip(np.minimum(u/fi,u[::-1]/fo),0,1)
 return x*g.reshape((-1,)+(1,)*(len(x.shape)-1))
@lru_cache(36)
def read(f):
 if f in ('knees','judgment','ruling','mercy'):f='inputs/'+f+'.wav'
 elif '.' not in f:f='../snd/'+f+'.wav'
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',f,'-ar',str(R),'-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 return x
def take(f,a,b):
 return read(f)[round(a*R):round(b*R)].mean(axis=1)
def vowel(label,voice,a,b,ratio=1.,level=-20):
 x=take(voice,a,b) if isinstance(voice,str) else voice
 x=band(ss.resample(x,round(len(x)*ratio)),67,15200)
 p=gaussian_filter1d(maximum_filter1d(abs(x),1951)[::120],11)
 x=x/(np.interp(np.arange(len(x))/120,np.arange(len(p)),p)+p.max()*.075)**.41
 x=x*gain(level)/x.std()
 return fade(.81*np.tanh(x*1.36))
def connect(*pieces):
 y=pieces[0]
 for tail in pieces[1:]:
  n=280;u=np.linspace(0,1,n)
  y=np.r_[y[:-n],y[-n:]*(1-u)+tail[:n]*u,tail[n:]]
 return y
# onsets in seconds, sample selections and channel ("n" is inner thought).
cues=[
(.0,'n','memory',.28,2.77,1.026),
(2.44,'n','memory',2.97,7.57,1),
(7.09,'n','knees',.055,3.86,1.0),
(10.75,'s','soldier2',.32,3.52,1.056),
(14.52,'n','memory',7.9,12.65,1),
(19.27,'n','memory',12.98,17.35,1),
(23.56,'j','judge2',.52,3.18,1.104),
(26.18,'j','judge2',3.29,7.77,1.058),
(31.01,'j','judge2',7.91,11.19,1.072),
(34.46,'s','soldier2',4.36,5.93,1.108),
(36.16,'j','judge2',11.75,13.19,1.109),
(37.70,'j','judge2',13.22,16.25,1.068),
(40.92,'m','mercy',.339,2.40,.962),
(42.80,'j','judgment',.229,7.43,1.051),
(50.22,'j','judgment',7.68,11.21,1.059),
(53.84,'n','memory',17.65,21.06,1.012),
(57.25,'m','mara2',3.23,6.53,1.024),
(60.66,'m',connect(take('mercy',7.407,8.85),take('mercy',9.35,10.185)),0,0,1.056),
(63.25,'s','soldier2',6.35,9.03,1.05),
(66.18,'n','memory',21.32,24.1,1.052),
(69.14,'t','thor',1.24,3.69,1.096),
(71.97,'s','soldier2',9.46,11.44,1.042),
(80.47,'j','ruling',.22,3.76,1.009),
(84.39,'j','ruling',4.42,8.04,1.0),
(88.31,'n','memory',24.32,27.09,1.035),
(91.73,'n','memory',27.31,30.21,1.05)]
script=[
(.17,2.36,'I died twelve times in that war.'),
(2.60,4.93,'Every time the army rang that bell,'),
(5.32,6.97,'I woke up back at the front.'),
(7.34,10.77,'We always woke up on our knees.'),
(11.07,11.91,'Please.'),
(12.21,13.85,'Let me stay dead.'),
(14.69,16.0,'She cut the wire.'),
(16.48,19.13,'She didn’t even know my name.'),
(19.42,20.88,'When I opened my eyes,'),
(21.02,23.52,'the gods were putting humanity on trial.'),
(23.85,26.06,'They sent the dead back to war.'),
(26.39,28.37,'We burned their machine.'),
(28.63,30.78,'They built a thousand more.'),
(31.16,34.33,'At dawn, every human heart stops.'),
(34.79,35.90,'Even hers?'),
(36.35,37.58,'Even hers.'),
(37.98,40.71,'Only the dead may challenge us.'),
(41.02,42.63,'Then look them in the eye.'),
(43.05,44.59,'Eleven fights.'),
(44.88,47.03,'First to six wins.'),
(47.29,50.22,'If you win, humanity lives.'),
(50.43,52.24,'One knee hits the ground,'),
(52.53,53.72,'you lose.'),
(54.06,57.03,'Only Mara could give the dead their bodies back.'),
(57.49,60.39,'Who will fight for the living?'),
(60.79,63.05,'You begged to stay dead.'),
(63.45,64.44,'This time,'),
(64.78,65.95,'you asked.'),
(66.40,68.94,'My first opponent was Thor.'),
(69.57,71.67,'I heard your prayer.'),
(72.15,73.91,'So did she.'),
(80.71,82.01,'Thor.'),
(82.24,83.98,'Stand up.'),
(84.72,87.92,'The humans win the first fight.'),
(88.52,91.06,'That bell only calls the dead.'),
(91.97,94.45,'So why did he answer?')]
def stamp(x):
 n=round(x*1000)
 return '00:%02d:%02d,%03d'%(n//60000,n//1000%60,n%1000)
def wrap(t):
 if len(t)<=27:return t
 words=t.split()
 i=min(range(1,len(words)),key=lambda j:abs(len(' '.join(words[:j]))-len(t)/2)+(3 if words[j-1] in ('the','a','of','to','in','on','that') else 0))
 return ' '.join(words[:i])+'\n'+' '.join(words[i:])
def captions():
 (out/'Episode-01.en.srt').write_text(''.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{wrap(t)}\n\n' for i,(a,b,t) in enumerate(script)))
if __name__=='__main__':captions()
