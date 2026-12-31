"""Direct and render a 3D keypoint performance with LivePortrait ONNX."""
from depth import *
import time,math
from scipy.spatial.transform import Rotation
from scipy.special import softmax
from scipy.interpolate import PchipInterpolator
from pathlib import Path
config={1:(273,182,497),3:(239,299,462),7:(301,130,365),10:(205,166,379),16:(328,390,412)}
def angle(x):return float(3*(softmax(x.ravel())@np.arange(66))-97.5)
def rot(a):return Rotation.from_euler('xyz',a,degrees=True).as_matrix().T.astype('f')
def execute(net,*args):return net.run(None,{a.name:v.astype('f') for a,v in zip(net.get_inputs(),args)})
class Actor:
 def __init__(self,id):
    self.img=im=read(id)
    x,y,w=config[id]
    self.m=np.float32([[w/512,0,x-w/2],[0,w/512,y-w/2]])
    self.orig=crop=cv.warpAffine(im,self.m,(512,512),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP,borderMode=cv.BORDER_REFLECT)
    inp=(cv.resize(crop,(256,256))[:,:,::-1]/255).transpose(2,0,1)[None]
    p,y,r,t,e,s,k=execute(motion,inp)
    self.volume=execute(appearance,inp)[0]
    self.pose=angle(p),angle(y),angle(r)
    self.e=e.reshape(1,21,3)
    self.key=k.reshape(1,21,3);self.scale=s[0,0]
    self.t=t[:,None,:];self.t[...,2]=0
    self.src=(self.key@rot(self.pose)+self.e)*self.scale+self.t
    print(id,'Pose',self.pose,'width',self.scale,flush=True)
    yy,xx=np.mgrid[0:512,0:512]
    self.mask=np.float32(np.clip((1-((xx-256)/238)**2-((yy-263)/256)**2)*2.69,0,1))[:,:,None]
 def play(self,p=0,y=0,r=0,jaw=0,eye=0,gaze=0,lift=0,glare=0,roundness=0):
    expr=self.e.copy()
    expr[0,19,:]+=np.array([0,.001,.0001])*jaw
    expr[0,17,1]-=jaw*.0001
    expr[0,14,1]+=roundness*.00094
    expr[0,17,2]-=roundness*.00057
    expr[0,20,2]+=min(0,roundness)*.00086
    expr[0,[11,15],0]+=gaze*.00089
    expr[0,[11,15],1]-=lift*.00095
    expr[0,[11,15],1]-=(eye-lift/2)*.001
    expr[0,[13,16],1]+=(eye-lift/2)*.00033
    expr[0,[1,2],1]+=np.array([1,-1])*(glare*.0007-eye*.00025)
    pose=rot(np.add(self.pose,[p,y,r]))
    dst=(self.key@pose+expr)*self.scale+self.t
    corr=execute(stitch,np.c_[self.src.reshape(1,-1),dst.reshape(1,-1)])[0]
    dst+=corr[:,:63].reshape(1,21,3)
    dst[:,:,:2]+=corr[:,None,63:]
    pred=execute(generator,self.volume,dst,self.src)[0][0].transpose(1,2,0)[:,:,::-1]
    pred=np.uint8(np.rint(np.clip(pred,0,1)*255))
    face=cv.warpAffine(pred,self.m,self.img.shape[1::-1])
    weight=cv.warpAffine(self.mask,self.m,self.img.shape[1::-1])[:,:,None]
    return np.uint8(np.round(self.img*(1-weight)+face*weight))
if __name__=='__main__':
    start=time.time()
    motion,appearance,stitch,generator=map(load,['motion_extractor','appearance_feature_extractor','stitching','gen'])
    print('loaded',time.time()-start,flush=True)
    if len(sys.argv)==1:
      for k in [1,3,7,10]:
        actor=Actor(k)
        row=[actor.img]
        for vals in [(),(9,10,2,-9,-18,-4,-8,3),(-5,-10,-4,15,2,5,4,-2)]:
            row.append(actor.play(*vals));print(time.time()-start,flush=True)
        cv.imwrite(f'build/demo{k}.jpg',cv.resize(np.hstack(row),(915,524)))
    else:
      from blocking import render
      for k in sys.argv[1:]:render(int(k),Actor(int(k)),lp)
