from body import *
from cable import points
# Align the socket normal and the eye to the original eyeline in the actor's local coordinates.
eyes=[(65,306,13,.42,.06),(212,337,11,.51,.17),(397,386,8,.40,.16),(332,444,10,.615,.24),(420,514,10,.54,.28),(532,457,9,.28,.27),(128,429,21,.19,.26),(541,685,12,.86,.39),(355,648,16,.565,.49),(395,672,6.4,.66,.49)]
def awaken(p):
 t=47.625+1.79167*p
 # Track through the crowd toward the woman at the front.
 z=1.08+.74*S(p)
 cx=473+78*p;cy=796+169*p
 b=32.51+1.55*p
 params=np.array([b,p,cx,cy,z,-.03+.048*p,36*(p-.5),11*sin(1.6*t),0,0,1.029,t,0,1,0,0],dtype='f')
 dst=np.empty((H,W,3),'uint8');src=D.plate(17)
 draw(src.ctypes.data,dst.ctypes.data,src.shape[1],src.shape[0],W,H,17,params.ctypes.data)
 # Each eye is a convex surface. Darkness under the upper lid, warm reflected light from the court.
 for j,(x,y,r,ang,delay) in enumerate(eyes):
  a=S((p-delay)/.124)*(1-.17*S((p-delay-.15)/.22))
  if a<=.028:continue
  pos=np.array([[x,y],[x+r*cos(ang),y+r*sin(ang)],[x-r*sin(ang),y+r*cos(ang)]],dtype='f')
  pos[:,0]*=941/565;pos[:,1]*=1672/1003
  points4(pos.ctypes.data,3,W,H,17,params.ctypes.data)
  tx,ty=pos[0];U,V=(pos[1:]-pos[0])
  x0=max(0,int(tx-2*r*z*W/565));x1=min(W,int(tx+2*r*z*W/565))
  y0=max(0,int(ty-2*r*z*W/565));y1=min(H,int(ty+2*r*z*W/565))
  if x0>=x1 or y0>=y1:continue
  v,u=np.mgrid[y0:y1,x0:x1].astype('f')
  inv=np.linalg.inv(np.column_stack([U,V]))
  X=inv[0,0]*(u-tx)+inv[0,1]*(v-ty)
  Y=inv[1,0]*(u-tx)+inv[1,1]*(v-ty)
  profile=np.clip(1-X**2,0,1)
  top=-.494*a*profile**.75-.027
  bottom=.106*a*profile+.022
  q=dst[y0:y1,x0:x1]
  irisx=X-.23-.18*S((p-delay-.176)/.09)
  irisy=Y+.156+.139*S((p-delay-.1)/.18)
  rad=np.sqrt(irisx**2+irisy**2)
  sclera=xyz(136-22*X,145-27*X,156-16*X)
  iris=xyz(33+Y*11,68+Y*56,105+Y*78)
  tone=np.clip((rad-.333)*34,0,1)[:,:,None]
  surface=iris*(1-tone)+sclera*tone
  surface*=.59+.41*np.clip((Y-top)*2.43,0,1)[:,:,None]
  pupil=np.clip((.193-rad)*32,0,1)
  surface=surface*(1-pupil[:,:,None])+np.array([16,13,18])*pupil[:,:,None]
  glint=np.exp(-((irisx-.113)**2+(irisy+.051)**2)*130)*.95+.35*np.exp(-((irisx+.14)**2+(irisy-.22)**2)*210)
  surface+=glint[:,:,None]*[175,222,255]
  cover=np.clip(np.minimum(Y-top,bottom-Y)*17+.39,0,1)*np.clip((1-abs(X))*14,0,1)
  lid=np.exp(-np.square((Y-top)*10.6))*np.clip((1.07-abs(X))*6,0,1)
  a1=q+(surface-q)*cover[:,:,None]
  a1=a1+([17,12,16]-a1)*lid[:,:,None]
  gleam=np.exp(-1.56*X**2-(Y+.31)**2*3.6)*B(p,delay+.136,.13)
  q[:]=np.clip(a1+gleam[:,:,None]*[7,17,32],0,255)
 D.fx(dst,b,17,p,0)
 bloom(dst,.56)
 if p<.08:
  cv.convertScaleAbs(dst,dst,1,98*B(p,0,.041))
  if p<.04:cv.blur(dst,(3,13),dst)
 return dst
lib=c.CDLL('v4/procession.so')
points4=lib.locations;points4.argtypes=points.argtypes;points4.restype=None
draw=lib.draw;draw.argtypes=D.stage.argtypes;draw.restype=None
if __name__=='__main__':test(awaken,'awakening',np.linspace(0,.98,10))
