"""Retime the two Wan motion takes with two-way optical flow at shot boundaries."""
import os,subprocess as sp,numpy as np,cv2 as cv
from pathlib import Path
cv.setNumThreads(2)
W,H=720,1280
S=Path('build')
fps=24
def src(i):
    m=cv.VideoCapture(str(S/f'motion/{i:02d}.mp4'))
    frames=[]
    while True:
        ok,f=m.read()
        if not ok:break
        frames.append(f)
    m.release()
    return frames
close,wide=src(9),src(11)
flow=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_MEDIUM)
flow.setFinestScale(0);flow.setGradientDescentIterations(16)
flow.setVariationalRefinementIterations(4)
def coords(h,w):return np.stack(np.meshgrid(np.arange(w,dtype='f'),np.arange(h,dtype='f')),axis=-1)
uv=coords(*wide[0].shape[:2])
def read(img,field):return cv.remap(img,field,None,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def inbetween(arr,u):
    global cache
    i=int(u);a=float(u-i)
    if a<.01 or i+1>=len(arr):return arr[i]
    if a>.99:return arr[i+1]
    A,B=arr[i:i+2]
    if cache[0]!=id(A):
        l,r=[cv.cvtColor(c,cv.COLOR_BGR2GRAY) for c in [A,B]]
        F=flow.calc(l,r,None);R=flow.calc(r,l,None)
        cache=(id(A),F,R)
    _,f,r=cache
    ma=uv-f*a;mb=uv-r*(1-a)
    ma=uv-read(f,ma)*a;mb=uv-read(r,mb)*(1-a)
    return cv.addWeighted(read(A,ma),1-a,read(B,mb),a,0)
def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
def grade(im,t):
    flash=.091*np.exp(-((t-.25)/.109)**2)+.15*np.exp(-((t-4.57)/.09)**2)+.115*np.exp(-((t-6.79)/.145)**2)+.48*np.exp(-((t-7.175)/.072)**2)
    x=np.arange(256,dtype='f')[:,None]/255
    lut=(x+(.069*np.sin((x-.44)*np.pi*2))*np.exp(-((x-.44)*3.5)**2))*.975+.007
    lut=lut*np.array([[1.011,1.,1.04]])+flash*np.array([[.893,.841,.717]])
    lut[:]+=np.array([[.03,.009,-.007]])*np.exp(-x*5.43)
    q=np.uint8(np.clip(lut*255,0,255)).reshape(256,1,3)
    im=cv.LUT(im,q)
    if t>=11.45:im=cv.convertScaleAbs(im,alpha=1-smooth((t-11.45)/.64))
    return im
cache=(None,None,None)
proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','720x1280','-pix_fmt','bgr24','-r','24','-i','-','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','12','-threads','2',str(S/'picture.mp4')],stdin=sp.PIPE)
for frame in range(324):
    t=frame/24
    if frame<108:
        a=close
        u=np.interp(frame,[0,54,65,75,90,107],[0,24,29,33,40,47])
        z=1 if frame<55 else 1.14+.061*smooth((frame-55)/52)
        ycen=.5 if frame<55 else .5/z+.06*smooth((frame-55)/53)
        xcen=.513
    elif frame<216:
        a=wide
        u=np.interp(frame,[108,125,142,158,172,180,200,215],[0,7,14,21,30,34,46.8,55.9])
        z=1
        xcen=.499; ycen=.5
        if 124<=frame<=144:
            z=1.512+.041*(frame-124)/20;xcen=.427;ycen=.518
        if frame>=145: z=1.037+.057*np.exp(-((frame-173)/7)**2)
        ycen+=.014*np.exp(-((frame-175)/5)**2)*np.sin(1.53*frame)
    elif frame<291:
        a=close
        u=np.interp(frame,[216,246,272,290],[51.5,63,74,80])
        z=1.075+.093*smooth((frame-216)/74)
        ycen=.492-.048*smooth((frame-216)/74)
        xcen=.521
    else:
        proc.stdin.write(bytes(W*H*3));continue
    img=inbetween(a,u)
    h,w=img.shape[:2];m=h/z/H
    x=np.clip(xcen*w-m*W/2,0,w-m*W);y=np.clip(ycen*h-m*H/2,0,h-m*H)
    res=cv.warpAffine(grade(img,t),np.array([[m,0,x],[0,m,y]],np.float32),(W,H),flags=cv.INTER_CUBIC|cv.WARP_INVERSE_MAP,borderMode=cv.BORDER_REPLICATE)
    proc.stdin.write(res.tobytes())
    if frame%36==0:print(frame,flush=True)
proc.stdin.close()
assert proc.wait()==0
