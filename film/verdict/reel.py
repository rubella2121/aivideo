"""The Last Verdict / 45.5s prologue. Edit, virtual cameras, depth passes and simulated FX."""
from pathlib import Path
import numpy as np, cv2 as cv, subprocess as sp, os, sys, math, time
from functools import lru_cache
from blocking import keys
from optics import effects, project, grade, close_wire
B=Path('build')
D=Path(os.environ.get('SCRATCH','/dev/shm/verdict'));D.mkdir(exist_ok=True)
cv.setNumThreads(1)
W,H=720,1280
# frame-in, subject, source viewpoint normalized, zoom as vertical ratio, roll, physical truck in pixels
EDL=[
(0,13,(.664,.51,1.55,-4),(.494,.579,1.21,.1),(-33,17)),
(59,2,(.49,.50,1,0),(.5,.50,1.04,0),(0,0)),
(122,1,(.51,.473,1.081,0),(.569,.411,1.24,-2.3),(19,36)),
(175,1,(.590,.300,1.72,-.82),(.610,.257,1.954,.6),(-18,-15)),
(245,3,(.549,.414,1.59,1.9),(.516,.438,1.28,0),(-21,-16)),
(286,3,(.513,.746,2.12,-2.1),(.577,.665,1.602,1.8),(8,13)),
(310,6,(.501,.66,1.52,1),(.504,.493,1.039,0),(5,-107)),
(369,5,(.569,.312,1.685,5),(.484,.444,1.212,.5),(-44,22)),
(412,4,(.555,.54,1.61,-1.8),(.492,.492,1.041,.1),(-40,-20)),
(473,5,(.469,.623,1.373,-.1),(.404,.773,2.32,-4.5),(24,23)),
(524,15,(.528,.362,1.419,4),(.522,.48,1.092,.1),(-18,31)),
(560,6,(.496,.464,1.15,-1),(.496,.286,1.956,-.05),(-22,-28)),
(585,7,(.507,.502,1.016,.45),(.63,.314,1.635,-2),(-32,29)),
(648,8,(.51,.49,1.034,.6),(.503,.459,2.21,-2.3),(24,13)),
(708,10,(.478,.467,1.082,1.65),(.434,.343,1.513,-1.3),(34,-51)),
(768,9,None,None,None),
(1092,0,None,None,None)]
@lru_cache(2)
def get(i):
 if i in [2,9,11]:
    v=cv.VideoCapture(str(B/'motion'/f'{i:02d}.mp4'));fs=[]
    while True:
        ok,f=v.read()
        if not ok:break
        fs.append(f)
    v.release()
    return fs
 if i in keys:
    a=[cv.imread(f'build/k{i}-{j:02d}.png')for j in range(len(keys[i]))]
    assert all(q is not None for q in a),i
    return a
 return [cv.imread(str(B/'episode/frames'/f'{i:02d}.jpg'))]
@lru_cache(4)
def inverse(i):
 return cv.imread(f'build/z{i}.png',cv.IMREAD_UNCHANGED).astype('f')/65535
def smooth(t):
    t=min(max(t,0),1);return t*t*(3-2*t)
def remap(im,uv):return cv.remap(im,uv,None,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
flow=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_MEDIUM)
flow.setFinestScale(1);flow.setGradientDescentIterations(14);flow.setVariationalRefinementIterations(3)
cache=(None,None,None)
def at(k,u):
    global cache
    fs=get(k)
    u=max(0,min(u,len(fs)-1));i=int(u);t=float(u-i)
    if t<.005:return fs[i]
    if t>.995:return fs[i+1]
    a,b=fs[i:i+2]
    if cache[0]!=(k,i):
        l,r=[cv.cvtColor(c,cv.COLOR_BGR2GRAY) for c in [a,b]]
        f=flow.calc(l,r,None);g=flow.calc(r,l,None)
        cache=((k,i),f,g)
    _,f,g=cache
    uv=grid(*f.shape[:2])
    ma=uv-remap(f,uv-f*t)*t;mb=uv-remap(g,uv-g*(1-t))*(1-t)
    return cv.addWeighted(remap(a,ma),1-t,remap(b,mb),t,0)
@lru_cache(6)
def grid(h,w):return np.stack(np.meshgrid(np.arange(w,dtype='f'),np.arange(h,dtype='f')),axis=-1)
def fight(frame):
    if frame<108:
        k=9
        u=np.interp(frame,[0,54,65,75,90,107],[0,24,29,33,40,47])
        z=1 if frame<55 else 1.14+.061*smooth((frame-55)/52)
        ycen=.5 if frame<55 else .5/z+.06*smooth((frame-55)/53)
        xcen=.513
    elif frame<216:
        k=11
        u=np.interp(frame,[108,125,142,158,172,180,200,215],[0,7,14,21,30,34,46.8,55.9])
        z=1
        xcen=.499;ycen=.5
        if 124<=frame<=144:
            z=1.47+.05*(frame-124)/20;xcen=.421;ycen=.518
        if frame>=145:z=1.037+.057*np.exp(-((frame-173)/7)**2)
        ycen+=.014*np.exp(-((frame-175)/5)**2)*np.sin(1.53*frame)
    elif frame<291:
        k=9
        u=np.interp(frame,[216,246,272,290],[51.5,63,74,80])
        z=1.075+.093*smooth((frame-216)/74)
        ycen=.492-.048*smooth((frame-216)/74)
        xcen=.521
    else:return np.zeros((H,W,3),np.uint8)
    im=at(k,u)
    h,w=im.shape[:2];m=h/z/H
    x=np.clip(xcen*w-m*W/2,0,w-m*W);y=np.clip(ycen*h-m*H/2,0,h-m*H)
    return cv.warpAffine(grade(im,k,frame/24+32),np.float32([[m,0,x],[0,m,y]]),(W,H),flags=cv.INTER_CUBIC|cv.WARP_INVERSE_MAP,borderMode=cv.BORDER_REPLICATE)
def shot(n):
    if n>=768:return fight(n-768)
    j=next(ix-1 for ix,row in enumerate(EDL) if row[0]>n)
    a,k,v0,v1,truck=EDL[j]
    t=n/24
    u=(n-a)/(EDL[j+1][0]-a-1)
    f=.61*u+.39*smooth(u)
    if k in (6,4) and j!=11:f=1-(1-u)**1.76
    if k==8:f=.62*u+.38*u**3
    cam=np.array(v0)+(np.array(v1)-np.array(v0))*f
    cam[3]+=.23*math.sin(5.1*t)
    if k in keys:
        dur=(n-{1:122,3:245,7:585,10:708}[k])/24
        ts=[s[0] for s in keys[k]]
        im=at(k,np.interp(dur,ts,np.arange(len(ts))))
    elif k==2:
        im=at(k,np.interp(n,[59,75,103,121],[0,8,17,24]))
    else:im=get(k)[0]
    if k==3 and n>=286:im=close_wire(im,t)
    im=effects(im,k,t,u)
    if k==2:
        h,w=im.shape[:2];w1=round(h*W/H);res=im[:,(w-w1)//2:(w+w1)//2]
    else:
        res=project(im,inverse(k),k,t,f,cam,truck)
    return cv.resize(grade(res,k,t),(W,H),interpolation=cv.INTER_CUBIC)
def segment(a,b):
    fp=D/f'{a:04d}.mp4'
    if fp.exists():return
    dest=D/f'{a:04d}-part.mp4'
    proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','720x1280','-pix_fmt','bgr24','-r','24','-i','-','-an','-filter_threads','1','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','13','-threads','1','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',str(dest)],stdin=sp.PIPE)
    start=time.time()
    for n in range(a,b):proc.stdin.write(shot(n).tobytes())
    proc.stdin.close()
    assert proc.wait()==0
    dest.replace(fp)
    print(a,b,'complete',round(time.time()-start,2),time.ctime(),flush=True)
if __name__=='__main__':
 if sys.argv[1]=='stills':
    for n in map(int,sys.argv[2:]):cv.imwrite(f'build/test{n}.jpg',shot(n))
 else:
    for a in map(int,sys.argv[1:]):
        j=next(j for j,row in enumerate(EDL)if row[0]==a)
        segment(a,EDL[j+1][0])
