from voice import *
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
S=get('soldier2');J=get('judge2');T=get('thor')
def fade(x,fi=.01,fo=.035):
 l=len(x);i=np.arange(l)
 return x*np.minimum(np.minimum(i/(fi*R),(l-1-i)/(fo*R)),1)
def stretch(x,k):return ss.resample(x,int(len(x)*k))
def band(x,lo=70,hi=15500):return ss.sosfilt(ss.butter(2,(lo,hi),fs=R,btype='bandpass',output='sos'),x)
def master(x):
 x=band(x);peak=gaussian_filter1d(maximum_filter1d(np.abs(x),2400)[::120],10)
 v=np.interp(np.arange(len(x))/120,np.arange(len(peak)),peak)
 x=x/(v+.08*v.max())**.42
 return fade(x/np.max(abs(x))*.64)
lines=[]
def line(pos,x,k=1.,who='s'):
 y=master(stretch(x,k));lines.append((pos,y,who))
line(1.35,seg(S,.35,3.47),1.085)
line(9.5,seg(J,.5,3.19),1.14,'j')
line(12.29,seg(J,3.32,7.77),1.075,'j')
line(17.18,seg(J,7.92,11.22),1.11,'j')
line(21.05,seg(S,4.4,5.8),1.10)
line(22.72,seg(J,11.73,13.18),1.1,'j')
line(24.26,seg(J,13.23,16.16),1.14,'j')
line(28.58,join(seg(m,1.50,2.227),seg(m,5.643,5.744)*.85,seg(m,2.442,2.93)),1.17,'m')
line(32.18,seg(J,16.35,21.9),1.052,'j')
line(37.99,seg(m,3.3,6.56),1.02,'m')
line(42.10,join(seg(m0,7.76,8.62)*.53,seg(m,8.668,10.18)),1.09,'m')
line(45.04,seg(S,6.39,9.01),1.024)
line(49.81,seg(T,1.31,3.7),1.095,'t')
line(52.77,seg(S,9.57,11.43),1.02)
if __name__=='__main__':
 z=np.zeros(60*R)
 for a,y,w in lines:
  z[round(a*R):round(a*R)+len(y)]+=y
  print(w,round(a,2),round(a+len(y)/R,2))
 sf.write('cache/dialog.wav',z,R)
 v=np.std(z.reshape(-1,1000),axis=1)
 np.savetxt('cache/lips.txt',np.minimum(1.0,(v/.135)**.86))
