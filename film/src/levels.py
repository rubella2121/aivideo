import numpy as np,soundfile as sf,glob
for fn in sorted(glob.glob('snd/*.wav')):
 x,sr=sf.read(fn);x=x.mean(axis=1)
 e=20*np.log10(1e-7+np.std(x.reshape(-1,sr//100),axis=-1));i=np.where(e>e.max()-33)[0]; bars=np.split(i,np.where(np.diff(i)>13)[0]+1)
 print(fn,round(e.max(),1),[(b[0].item()/100,b[-1].item()/100) for b in bars][:30])
 if 'mara2' in fn:
  for k in range(0,len(e),50):print(k/100,''.join(' .:;cxiBO#'[int(np.clip((i+55)/5,0,9))] for i in e[k:k+50]))
