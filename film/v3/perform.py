import direct as D
from direct import W,H,np,cv,c,pi,exp,sin,cos
import soundfile as sf
import scipy.ndimage as ndi
rig=c.CDLL("v3/points.so").draw
rig.argtypes=D.stage.argtypes;rig.restype=None
N=80*240
C=np.zeros((N,4))
table={'A':(0,.96,0,0),'B':(.31,1.02,.99,0),'C':(.64,1.01,.76,.21),'D':(.97,1,.52,.56),'E':(.68,.81,.51,.19),'F':(.43,.74,.34,0),'G':(.268,.955,1,0),'H':(.5,1,.51,1),'X':(0,1,0,0)}
for l in open('v3/cues.tsv'):
 t,a=l.strip().split()
 C[round(float(t)*240):]=table[a]
raw,sr=sf.read('v3/speech.wav')
level=np.std(raw.reshape(-1,200),axis=1)
energy=np.clip(ndi.gaussian_filter1d(level,7)/.126,0,1.13)
C[:,0]*=(.66+.41*energy)
C[:,0]+=energy*.128
C=ndi.gaussian_filter1d(C,5.26,axis=0)
def frame(i,t,b,cam,p=.5,flash=0):
 cx,cy,z,roll=cam
 a=D.plate(i);dst=np.zeros((H,W,3),np.uint8)
 D.cx=cx;D.cy=cy;D.z=z;D.rot=roll
 params=np.array([b,p,cx,cy,z,roll,36*(p-.5),11*sin(1.6*t),0,flash,1.031,t,*C[min(N-1,round(t*240)+3)]],dtype=np.float32)
 rig(a.ctypes.data,dst.ctypes.data,a.shape[1],a.shape[0],W,H,i,params.ctypes.data)
 if i==15:
  from cable import cable
  cable(dst,params)
 return dst
if __name__=='__main__':
 import time
 a=time.time()
 r=[]
 for i,cx,cy,z,t in [(11,562,498,1.97,7.63),(5,527,612,1.83,29.0),(3,572,305,2.85,40.03),(1,412,241,3.6,64.93),(2,531,375,2.11,67.35),(19,498,581,1.85,58.17)]:
  end=t+1.05
  peak=C[int(240*t):int(240*end),0].argmax()/240+t
  imgs=[frame(i,q,32 if i==5 else 3,(cx,cy,z,0)) for q in [t,peak,end]]
  r.append(np.hstack([v[H//2-162:H//2+146] for v in imgs]))
 print(time.time()-a)
 for i in [0,3]:cv.imwrite('v3/talk%d.jpg'%i,np.vstack(r[i:i+3]))
