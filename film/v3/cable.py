from props import *
points=c.CDLL('v3/points.so').locations
points.argtypes=[c.c_void_p,c.c_int,c.c_int,c.c_int,c.c_int,c.c_void_p]
points.restype=None
def cable(dst,param):
 a=param[11]
 if a>=12.61:return
 g=Raster(dst,15)
 X=np.linspace(467,889,40)[:,None]
 v=np.linspace(-np.pi*.492,np.pi*.492,44)[None,:]
 q=(X-577)/210
 t=np.clip(q,0,1)
 y0=1033-q*49-7*np.sin(t*np.pi)-.38*np.maximum(0,X-765)+.18*np.maximum(0,543-X)
 # Project the centerline through the same wrist and plier transforms as the glove.
 pts=np.ascontiguousarray(xyz(X,y0),dtype='f')
 points(pts.ctypes.data,len(X),W,H,15,param.ctypes.data)
 b=np.gradient(pts,axis=0);b/=np.linalg.norm(b,axis=2,keepdims=True)
 n=b[:,:,[1,0]]*[-1,1]
 pinch=D.smooth((a-12.31)/.31)
 rr=(49.5-3*t+22*np.exp(-((X-783)/55)**2)+13*np.exp(-((X-585)/57)**2)-6*pinch*np.exp(-((X-651)/37)**2))*(W*param[4]/941)
 arc=pts+rr[:,:,None]*np.sin(v)[:,:,None]*n
 pos=xyz(arc[:,:,0],arc[:,:,1],-20*np.cos(v)+X*.004)
 # The intact jacket is sampled from the same length of black insulated wire.
 uv=xyz(492+21*np.sin(X*.027)+np.sin(v)*12,1057+np.sin(v)*38-6*np.sin(X*.027))
 lam=.89+.12*np.sin(X*.019)+.09*np.cos(v)
 glint=13*np.exp(-np.square((v+.89)*11))+7*np.exp(-np.square((v-.86)*9))+X*0
 g.draw(pos,uv,xyz(lam,glint,34*np.exp(-np.square((X-658)/45))*pinch))
