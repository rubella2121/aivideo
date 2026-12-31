import soundfile as sf, numpy as np,scipy.signal as ss
R=48000
def get(f):
 x,sr=sf.read('snd/'+f+'.wav',dtype='float32');assert sr==R;return x.mean(1)
def seg(x,a,b):return x[round(a*R):round(b*R)]
m=get('mara2');m0=get('mara')
def join(*p):
 l=p[0]
 for r in p[1:]:
  n=270;t=np.linspace(0,1,n)
  l=np.r_[l[:-n],l[-n:]*(1-t)+r[:n]*t,r[n:]]
 return l
if __name__=='__main__':
 for i,(a,b,d,e) in enumerate([(2.236,2.457,5.665,5.738),(2.241,2.449,5.671,5.752),(2.238,2.45,5.67,5.747)]):
  sf.write('cache/t'+str(i)+'.wav',join(seg(m,1.54,a),seg(m,d,e)*1.1,seg(m,b,3))*6,R)
