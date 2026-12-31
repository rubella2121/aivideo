import cv2 as cv,numpy as np,ctypes as c,os,sys,glob,subprocess,time,random,math
from math import sin,cos,pi,exp
from functools import lru_cache
cv.setNumThreads(1)
W=int(os.getenv('WIDTH','900'));H=W*16//9;fps=24
stage=c.CDLL('src/stage.so').draw;stage.argtypes=[c.c_void_p]*2+[c.c_int]*5+[c.c_void_p]
stage.restype=None
lips=np.loadtxt('cache/lips.txt')
@lru_cache(maxsize=25)
def plate(i):
 if i<13:return cv.imread(glob.glob('../output/episode-01/artwork/%02d*'%i)[0])
 j=i-13
 a=cv.imread('src/'+['war','court','strike'][j//4]+'.png')
 h,w=a.shape[:2];x=w//2*(j%2);y=h//2*(j//2%2)
 return a[y+3:y+h//2-3,x+3:x+w//2-3].copy()
# Center and dolly in the 941 x 1672 stage; camera positions at the head and tail of each cut
shots=[
 (0,13,(431,870,1.07,-.035),(640,636,1.72,.089)),
 (.6667,14,(526,881,1.11,.006),(530,985,1.57,-.14)),
 (1.25,11,(533,440,2.22,-.053),(508,617,1.48,0)),
 (3.21,11,(465,871,1.10,-.02),(386,1096,1.49,.026)),
 (4.79,6,(524,1097,1.66,0),(471,848,1.04,0)),
 (6.67,4,(485,840,1.07,.027),(447,668,1.53,-.016)),
 (8.33,15,(464,924,1.17,0),(573,985,1.47,-.044)),
 (9.29,11,(531,526,1.82,.02),(493,618,1.43,.031)),
 (9.79,5,(386,1233,2.38,-.035),(486,895,1.12,0)),
 (12.68,5,(551,537,1.79,0),(546,427,2.32,.029)),
 (14.66,16,(466,925,1.14,.025),(533,717,1.46,-.041)),
 (17.12,5,(471,831,1.045,.009),(514,675,1.36,0)),
 (19.3,5,(482,454,2.20,-.014),(447,447,2.94,0)),
 (20.88,12,(467,561,1.62,.031),(465,833,1.049,0)),
 (22.93,5,(533,622,1.68,-.04),(564,573,1.85,-.02)),
 (24.20,12,(468,1240,2.16,.049),(460,1016,1.36,0)),
 (25.89,7,(461,696,1.43,-.02),(475,841,1.055,0)),
 (27.42,18,(456,888,1.12,-.019),(525,1131,1.65,.01)),
 (28.57,3,(532,464,1.95,.012),(479,702,1.26,0)),
 (30.57,7,(463,1100,1.73,0),(470,913,1.12,0)),
 (32.51,17,(420,1019,1.34,.03),(475,809,1.09,-.016)),
 (34.13,7,(466,910,1.11,0),(473,568,1.82,.007)),
 (36.48,5,(556,459,2.07,0),(483,651,1.38,-.016)),
 (37.98,3,(466,816,1.07,0),(454,967,1.31,.012)),
 (40.32,18,(500,1095,1.66,0),(463,899,1.126,-.01)),
 (41.38,8,(476,841,1.042,0),(468,858,1.40,0)),
 (42.4,3,(559,523,1.72,-.009),(565,444,2.11,0)),
 (44.61,19,(465,797,1.068,0),(468,632,1.42,.015)),
 (46.92,8,(464,836,1.32,0),(471,850,1.86,0)),
 (47.46,20,(471,818,1.08,.051),(543,799,1.58,-.013)),
 (48.04,21,(500,879,1.13,.016),(470,839,1.046,0)),
 (49.35,1,(498,1042,1.54,.039),(473,821,1.067,.003)),
 (50.62,1,(407,542,1.78,-.027),(406,422,2.18,-.005)),
 (52.47,2,(557,1116,1.59,-.024),(483,818,1.09,.013)),
 (53.14,2,(480,657,1.35,.017),(515,486,1.84,0)),
 (54.49,9,(475,827,1.047,-.01),(489,769,1.265,.042)),
 (55.257,22,(503,740,1.21,.035),(463,964,1.46,-.14)),
 (55.667,23,(482,839,1.09,-.09),(627,1057,1.64,.119)),
 (56.01,10,(463,808,1.097,-.049),(437,738,1.29,0)),
 (57.33,10,(567,633,1.94,0),(638,581,2.17,.014)),
 (58.01,24,(459,833,1.064,0),(514,684,1.52,0)),
 (58.8,0,None,None),(60,0,None,None)]
def sat(x):return min(1,max(0,x))
def bump(t,b,w):return exp(-((t-b)/w)**2)
def smooth(a):a=sat(a);return a*a*(3-2*a)
def view(t):
 n=max(j for j,s in enumerate(shots) if s[0]<=t+.0001);a,i,u,v=shots[n];end=shots[n+1][0]
 p=sat((t-a)/(end-a))
 if i==0:return (i,p,0,0,0,0,0,0,0)
 l=.42*p+.58*smooth(p)
 if i in [13,22,23]:l=p**1.75
 if n in (1,2,4,31,38,18,19):l=1-(1-p)**1.82
 cx,cy,z,rot=np.array(u)*(1-l)+np.array(v)*l
 dx=(p-.5)*[42,-58,57,-49][n%4]
 shake=sum(amp*exp(-13*(t-at)) for at,amp in [(.05,10),(.666,31),(1.25,33),(5.31,5),(8.77,14),(11.46,9),(17.19,13),(24.31,7),(28.14,6),(31.28,10),(32.1,11),(47.94,11),(48.21,26),(49.27,16),(54.90,19),(55.45,32),(56.034,22)] if 0<=t-at<.55)
 cx+=sin(t*153)*shake/z+3*sin(t*3.7);cy+=cos(t*97)*shake/z+2*cos(t*4)
 flash=sum(bump(t,b,w)*amp for b,w,amp in [(48.23,.070,1.12),(48.4,.036,.56),(49.28,.051,1),(50.49,.11,.46),(51.94,.21,.2),(54.50,.098,1.15),(54.93,.05,.65),(55.37,.14,.66),(56.035,.041,1.12),(58.01,.043,.65)])
 return i,p,cx,cy,z,rot,dx,24*sin(1.6*t),flash
def project(x,y):
 x-=cx;y-=cy
 return (int(W*.5+(cos(rot)*x-sin(rot)*y)*W*z/941),int(H*.5+(sin(rot)*x+cos(rot)*y)*W*z/941))
rng=np.random.default_rng(876)
P=rng.random((1100,8))
def fx(dst,t,i,p,flash):
 # Subpixel additive atmospheric pass rendered separately for bloom
 a=np.zeros((H//2,W//2,3),np.uint8);h,w=a.shape[:2]
 hot=i in [5,13,14,15,16]
 cold=i in [3,7,8,17,18,19,20,12]
 rain=i in [1,2,9,10,21,22,23,24]
 if hot or cold:
  k=219 if hot else 184
  s=P[:k];speed=s[:,2]**3
  u=((s[:,0]+.016*t+.013*np.sin(t*1.6+s[:,6]*16)+speed*.017*t) %1)*w
  v=((s[:,1]-(.042 if hot else .009)*t*(.42+speed*4))%1)*h
  strength=s[:,4]*(.5+.48*np.sin(4*t+s[:,6]*24))*(.27+speed)
  for x,y,q,vv in zip(u,v,speed,strength):
   if i in [3,19] and x>.21*w and x<.76*w and y<.53*h:vv*=.1
   if i==12 and y<.66*h:vv*=.21
   col=(42,132,228) if hot else (202,181,148)
   if vv>.12:cv.circle(a,(int(x),int(y)),1+int(q*1.4),tuple(int(vv*C) for C in col),-1,cv.LINE_AA)
 if rain:
  # three curtains of rain in perspective, near streaks travel faster
  q=P[:410];depth=q[:,3]**2
  slow=i in [10,24,23]
  phase=(t if not slow else t*.083)
  y=((q[:,1]+phase*(.77+1.92*depth))%1)*1.24-.16
  x=((q[:,0]-y*.31+phase*.036)%1)*1.18-.09
  length=(.013+depth*.069)*h*(.28 if slow else 1)
  b=(.3+depth*.65)*(.28+.71*q[:,4])*(1+flash*.45)
  for X,Y,L,c1 in zip(x*w,y*h,length,b):
   cv.line(a,(int(X),int(Y)),(int(X-L*.29),int(Y+L)),(int(175*c1),int(148*c1),int(127*c1)),1,cv.LINE_AA)
  if flash>.28 and i in [21,9,1]:
   rr=random.Random(int(t*9))
   def bolt(x0,y0,L,n):
    while L>0:
     dy=rr.randint(8,17);dx=rr.randint(-17,14);xn=x0+dx;yn=y0+dy
     if n>1 and rr.random()<.24:bolt(x0,y0,L*.36,n-1)
     cv.line(a,(x0,y0),(xn,yn),(255*flash*n,236*flash*n,181*flash*n),n,cv.LINE_AA)
     x0,y0=xn,yn;L-=dy
   bolt(int(w*(.25 if i==21 else .875)),0,int(h*.36),2)
 def burst(x,y,dt,kind):
  if dt<0 or dt>1:return
  X,Y=project(x,y);X=X*.5;Y=Y*.5
  for j,(ang,pow0,br,q,m1,k,v,l1) in enumerate(P[:195]):
   f=dt-.14*l1
   if f<0:continue
   th=ang*2*pi
   vx=sin(th)*pow0*1.07;vy=cos(th)*pow0*1.1
   if kind==1:vy=-abs(vy)*1.4
   if kind==2:vx=-abs(vx)*.62;vy*=.36
   L=1-exp(-3*f)
   u=int(X+w*vx*L);v1=int(Y+w*vy*L+w*.96*f*f)
   amt=max(0,1-f*1.25)*(.4+.60*br)
   col=[(76,198,255),(224,220,178),(244,237,220)][kind]
   k=0.039*w*(1-L)
   cv.line(a,(u,v1),(int(u-k*vx),int(v1-k*vy)),tuple(int(amt*i) for i in col),1+int(q*1.7),cv.LINE_AA)
 if i==15:burst(651,944,t-8.716,0)
 if i==9:burst(546,1190,t-54.78,1)
 if i==10:burst(593,618,(t-56.02)*.74,2)
 if i==23:burst(849,1109,t-55.78,0)
 if i==18:burst(570,1209,(p-.32)*.66,1)
 if i in (6,11,4):
  # drifting glass motes
  for x,y,l,q in P[:88,:4]:
   cv.circle(a,(int((x+.017*t)%1*w),int((y+t*.015*l)%1*h)),int(1+q**6*6),(90*l,79*l,60*l),-1,cv.LINE_AA)
 if i==13:
  for x,y,d,b in P[:124,:4]:
   xx=x*w;yy=h*(1.13-y*.2);l=(.05+.23*d)*h;tilt=sin(x*9+t*9)*.13+.41
   pts=np.array([[xx,yy],[xx+5,yy],[xx+l*tilt,yy-l*.65],[xx+l*tilt*2,yy-l],[xx+l*tilt-3,yy-l*.65]],np.int32)
   cv.fillConvexPoly(dst,2*pts,(15+20*b,37+37*b,48+45*b),cv.LINE_AA)
 if i in [13,14]:
  for x,y,depth,u in P[:127,:4]:
   cv.circle(dst,(int((x+t*.13)%1*W),int((y-.47*depth*t)%1*H)),int(depth**4*9+1),(13,17,28),-1,cv.LINE_AA)
 if i not in [0]:
  blur=cv.GaussianBlur(a,(7,7),1.62)
  a=cv.addWeighted(a,.86 if hot else .66,blur,1.10 if hot else .84,0)
  cv.add(dst,cv.resize(a,(W,H)),dst)
def render(f,skip=False):
 global cx,cy,z,rot
 t=f/fps
 i,p,cx,cy,z,rot,tx,ty,flash=view(t)
 dst=np.zeros((H,W,3),np.uint8)
 if not i:return dst
 a=plate(i)
 talk=lips[f*2:f*2+2].mean()
 v=np.array([t,p,cx,cy,z,rot,tx,ty,talk,flash,1.025],np.float32)
 stage(a.ctypes.data,dst.ctypes.data,a.shape[1],a.shape[0],W,H,i,v.ctypes.data)
 fx(dst,t,i,p,flash)
 # match the cut with an optical smear on fast movement
 r=sum(bump(t,beat,.054)*power for beat,power in [(.61,22),(1.243,34),(4.78,21),(6.64,16),(8.31,15),(9.26,16),(12.67,10),(14.632,22),(20.85,17),(24.19,9),(25.89,19),(28.54,10),(32.5,15),(37.93,9),(40.31,9),(41.34,11),(44.57,10),(47.97,29),(49.34,19),(50.59,13),(52.43,10),(54.48,28),(55.26,30),(55.61,29),(56,26)])
 if r>2:
  k=int(r)*2+1
  cv.blur(dst,(3,k) if i%3 else (k,3),dst)
 flare=sum(bump(t,beat,width)*power for beat,width,power in [(1.266,.05,171),(8.82,.05,94),(9.77,.057,92),(17.17,.056,53),(20.86,.051,56),(28.55,.09,72),(32.48,.084,54),(47.94,.102,217),(48.245,.035,101),(54.486,.049,115),(55.93,.062,227),(56.05,.04,102)])
 shade=1-min(.96,.87*bump(t,4.78,.103)+.81*bump(t,20.80,.11)+.78*bump(t,27.37,.1)+.87*bump(t,44.58,.11)+.49*bump(t,52.444,.086))
 if shade<.998 or flare>.5:cv.convertScaleAbs(dst,dst,shade,flare)
 return dst
if __name__=='__main__':
 if sys.argv[1]=='check':
  fs=[round((shots[k][0]*.51+shots[k+1][0]*.49)*fps) for k in range(len(shots)-2)]
  rows=[cv.resize(render(f),(135,240),interpolation=cv.INTER_AREA) for f in fs]
  while len(rows)%8: rows.append(rows[-1]*0)
  cv.imwrite('cache/sheet.jpg',np.vstack([np.hstack(rows[i:i+8]) for i in range(0,len(rows),8)]))
 else:
  start=time.time();a,b=map(int,sys.argv[1:3]);name=sys.argv[3]
  cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-video_size',f'{W}x{H}','-framerate','24','-i','-','-c:v','libx264','-preset','ultrafast','-crf','13','-pix_fmt','yuv420p','-threads','2',name]
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for f in range(a,b):
   frame=render(f)
   proc.stdin.write(frame)
   if f%48==0:print(f,round(time.time()-start,1),flush=True)
  proc.stdin.close()
  assert proc.wait()==0
