import numpy as np, soundfile as sf, scipy.signal as ss
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
R=48000
def data(f):
 x,r=sf.read(f+'.wav',always_2d=True)
 assert r==R
 return x
def band(x,l,h): return ss.sosfilt(ss.butter(2,[l,h],'bandpass',fs=R,output='sos'),x,axis=0)
def gain(db):return 10**(db/20)
def samp(t):return round(R*t)
def fade(x,a=.01,b=.06):
 t=np.arange(len(x))/R
 return x*np.minimum(1,np.minimum(t/a,(t[-1]-t)/b))[:,None]
old=data('../v4/mix');cut=863*2000
v=np.vstack([fade(old[:cut],.001,.10),np.zeros((10*R,2)),fade(old[cut:],.09,.001)])
def add(t,x):
 i=samp(t)
 v[i:i+len(x)]+=x
def effect(f,t,a,b,db,r=1,fi=.009,fo=.16,pan=0,lo=42,hi=15600):
 x=src[f][samp(a):samp(b)]
 if r!=1: x=ss.resample_poly(x,round(r*100),100,axis=0)
 x=fade(band(x,lo,hi),fi,fo)
 x*=np.array([1-pan,1+pan])*gain(db)/np.abs(x).max()
 add(t,x)
src={k:data('../snd/'+k) for k in ['bath','iron','sea','stone','score']}
src['f']=data('contact')
# An audible breath, an opening in the old score, then the two plates falling into position.
x=band(data('oath').mean(axis=1),72,13500)
p=np.arange(len(x))/R
x=x*np.interp(p,[0,1,2.95,3.6,5.8,6.62,7.05,8.9,9.8,10.2],[.81,.81,1.05,.94,.85,.95,1.63,1.89,1.58,0])
x=.84*np.tanh(x*1.35*gain(-20.3)/x.std())
add(cut/R,np.stack([x,x],axis=1))
for i,(delay,k) in enumerate([(.039,.034),(.064,.026),(.127,.021),(.176,.019)]):
 y=band(x,162,4880)*k
 add(cut/R+delay,np.stack([y,np.roll(y,(-1)**i*162)],axis=1))
effect('score',35.59,18.43,29.16,-16,fi=.48,fo=1.21)
effect('sea',35.21,3.07,14.95,-21,fi=.93,fo=1.12,hi=5100)
effect('stone',36.13,.73,4.41,-17,fi=.58,fo=.87)
effect('bath',36.50,16.93,18.64,-17,1.11)
effect('f',37.0,11.16,13.60,-19,.93,.32,.28,-.18)
effect('iron',37.941,.002,.91,-17,1.5,pan=.13)
effect('iron',38.306,.002,.99,-21,1.34,pan=-.17)
effect('f',39.71,7.72,9.7,-18,1.03)
effect('bath',40.13,6.86,8.34,-19,.89)
effect('stone',41.12,4.92,9.45,-18,fi=1.97,fo=1.12)
effect('iron',43.98,.003,1.01,-11,1.81)
effect('iron',44.072,.003,.84,-14,1.17,pan=.12)
effect('f',44.24,9.74,11.04,-19,1.03)
# Contacts stay quieter than dialogue. No transition sweeps.
effect('f',1.006,0,2.81,-12,lo=39)
effect('f',5.873,7.53,9.39,-19,.86)
effect('f',11.23,4.56,5.47,-20,pan=.18)
effect('f',12.21,6.11,6.93,-13)
effect('f',12.97,7.49,9.42,-22)
effect('bath',17.52,6.88,7.64,-20,.81,pan=-.13)
effect('bath',18.62,16.9,18.27,-19,.87,pan=.13)
effect('f',19.84,11.11,13.51,-17,1.29)
effect('f',25.16,10.06,10.86,-18,1.18)
effect('bath',32.796,17.02,17.87,-22,.8)
effect('f',48.76,7.57,9.25,-20,.98)
effect('bath',49.41,16.85,18.48,-21,.79)
effect('bath',58.68,6.64,8.92,-17,1.08)
effect('bath',59.56,16.75,18.75,-18,1.16,pan=.20)
effect('bath',65.11,6.78,8.35,-19,.94)
effect('f',70.15,8.67,9.76,-18,.83)
effect('f',71.27,13.75,20.59,-10,lo=31,hi=11080,fo=1)
effect('bath',72.45,6.76,8.37,-12,1.64,pan=-.12)
effect('f',74.0,7.63,10.78,-18,.91)
effect('f',78.935,13.74,15.19,-12,.97,fo=.25)
effect('f',79.46,9.29,10.38,-18,.86,fo=.09)
effect('bath',81.44,11.91,13.2,-25,1.35,pan=-.12)
g=np.maximum(1,gaussian_filter1d(maximum_filter1d(abs(v).max(1),4800)[::48],10)/.829)
v/=np.interp(np.arange(len(v))/48,np.arange(len(g)),g)[:,None]
print(v.shape,abs(v).max(),v.std(),[round(v[i*R:i*R+R].std(),3) for i in range(34,48)])
sf.write('mix.wav',np.clip(v,-.93,.93),R,subtype='PCM_24')
