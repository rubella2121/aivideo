from pathlib import Path
p=Path('v4/fall.py')
s=p.read_text().replace('d=cv.resize(src[405:551,:49],(157,354))','d=cv.resize(src[388:497,:43],(157,354))').replace('return cv.GaussianBlur(g,(15,15),3.2)','''rng=np.random.default_rng(43)
 h,w=g.shape[:2]
 noise=sum(k*cv.resize(rng.normal(size=(i,i)).astype('f'),(w,h),interpolation=cv.INTER_CUBIC) for i,k in [(13,14),(39,11),(92,6),(240,4)])
 y,x=np.mgrid[:h,:w].astype('f')
 g=cv.remap(g,x+noise*1.15,y+noise*.46,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 g=cv.GaussianBlur(g,(15,15),4)
 d=np.exp(-np.square((y-470)/260))[:,:,None]
 return np.clip(g+noise[:,:,None]*d+np.array([-20,-15,12])*d,0,255).astype('uint8')''').replace('0,1)\n  y+=q*(45','0,1)\n  y+=q*(29').replace('+.21*p**3','+.15*p**3').replace('367-375*pos','421-444*pos').replace('318+44*p','292+27*p').replace('-.68),','-.43),').replace('-.42),','-.26),').replace('-.24),','-.14),').replace(',.73)]:',',.61)]:').replace('c=-.38*p','c=-.45*p').replace('c=.66*bend','c=.33*bend').replace('(.00095+.008*r**3)','(.00095+.005*r**3)').replace('D.P[:227]', 'D.P[:170]').replace('D.fx(dst,t,13,p,0)','''D.fx(dst,t,15,p,0)
 # Each blade at a random distance reacts to the air pushed ahead of the body.
 for u,v,z,angle,q,d in D.P[271:575,:6]:
  x=-.17+u*1.51-.13*p*z
  y=1+v*.17
  h=(.09+.29*d)*(.71+z*.43)
  a=.32+.37*q+.22*sin(7*t+5*u)+.24*B(p,.94,.078)
  w=.002+.010*z*z
  def g(u,v):return (int(u*W),int(v*H))
  xy=np.array([g(x-w,y),g(x+.29*a*h-w*.75,y-.54*h),g(x+a*h,y-h),g(x+.29*a*h+w*.75,y-.54*h),g(x+w,y)],np.int32)
  cv.fillConvexPoly(dst,xy,(9+27*q,16+42*q,23+53*q),cv.LINE_AA)
  cv.line(dst,tuple(xy[1]),tuple(xy[2]),(22+q*77,44+q*91,72+q*127),1,cv.LINE_AA)''')
p.write_text(s)
