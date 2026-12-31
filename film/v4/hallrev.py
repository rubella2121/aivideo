from pathlib import Path
p=Path('v4/factory.py')
s=p.read_text().replace('y=692-3','y=690-3').replace('11.8*max','7.5*max').replace('35**2','33.3**2').replace('x0+62*k+62*S(a)','x0+62*k+62*S(a)').replace('q1[0]-344','q1[0]-348').replace('pivot=(344,base','pivot=(348,base').replace('33 if base==692 else 29','33 if base==692 else 29')
s=s.replace('(685,340,348),(692,336,354),(704,336,354),(720,339,354),(726,340,352),(730,341,350)','(685,344,350),(692,339,352),(704,341,352),(714,343,354),(720,343.3,354),(726,343.5,354),(730,345,352)').replace('(718,343,352),(724,338,354),(733,338,353),(743,340,351),(752,343,351),(757,342,350)','(719,346,352),(724,343.6,354),(733,343,352),(743,343,351),(752,345,351),(757,345,349)').replace('(740,345,350),(748,343,351),(756,343,351)','(740,346,350),(748,344,350),(756,344,351)').replace('345,350),(748','345,350),(748')
s=s.replace('floor=a[878:1416,385:507].copy()','floor=a[785:1156,398:502].copy()').replace('dx=(u-.5)/1.2','dx=(u-.5)/1.2').replace('ay=(y+12+6*sin(t*.7))*1.63','ay=(y+12+4*sin(t*.7))*1.64 if iswalk else (y+259-52*p+3*sin(t*.7))*(532/(589-52*p))')
s=s.replace('bx=x*1.47+4.4*np.sin(y*.34+3*t)','bx=66+(x-282)*.65+1.65*np.sin(y*.34+3*t)').replace("by=(y-530)*1.63+travel*167+2.8*np.cos(y*.84+t*4)","by=(y-546)*1.07+travel*126+1.27*np.cos(y*.84+t*4)")
s=s.replace("cv.copyTo(ch,cv.resize(top.astype('uint8'),(W,H),interpolation=cv.INTER_NEAREST),dst)","""cv.copyTo(ch,cv.resize(top.astype('uint8'),(W,H),interpolation=cv.INTER_NEAREST),dst)
 # A bank of mist breaks the far edge of the floor and diffuses the skylight.
 mist=np.exp(-((y-vp)/41)**2) * (1.0-.32*np.clip(abs(x-282)/340,0,1))
 fog=cv.resize(mist.astype('f'),(W,H))
 dst[:]=cv.blendLinear(dst,np.full_like(dst,(211,187,154)),1-fog,fog)
 for side in (-1,1):
  for r in [112,117]:
   z=project(np.array([[[282+side*r,789,-500],[282+side*r,789,12900]]]))[0,:,:2]
   cv.line(dst,tuple(z[0].astype(int)),tuple(z[1].astype(int)),(38,86,112),max(1,int(W*.0018)),cv.LINE_AA)""")
s=s.replace('104','104').replace('if iswalk or j<4-travel:', 'if iswalk or j<5-travel:').replace("if j>16:continue","if j>14:continue").replace('glow(281,330,0,152,31,(64,50,39))','glow(281,330,0,240,13,(63,54,39))').replace('6.1*S(p*.86+.12)','5.55*S(p*.86+.11)').replace("4.4*np.sin","2.5*np.sin")
p.write_text(s)
