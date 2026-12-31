import soundfile as sf, numpy as np,scipy.signal as ss
from pathlib import Path
R=48000
mix,r=sf.read('v3/mix.wav')
assert r==R and len(mix)==80*R
def event(f,a,b,k,t,vol,pan,cut):
 y,sr=sf.read('snd/'+f+'.wav',start=round(a*R),stop=round(b*R))
 assert sr==R
 x=ss.resample(y.mean(1),int(len(y)*k))
 x=ss.sosfilt(ss.butter(2,(49,cut),fs=R,btype='bandpass',output='sos'),x)
 u=np.linspace(0,1,len(x)); x*=np.minimum(1,np.minimum(89*u,1.7*(1-u)))
 x*=10**(vol/20)/abs(x).max()
 start=round(t*R)-abs(x).argmax()
 mix[start:start+len(x)]+=x[:,None]*[1-pan,1+pan]
# Sole, then a small splash on the wet steel floor, moving left to right.
for i,(t,speed,start) in enumerate([(6.025,1.73,3.515),(6.467,1.82,6.70),(6.905,1.6,14.24)]):
 pan=(i-1)*.21
 event('iron',.148,.245,speed,t,-26+1.3*i,pan,1200)
 event('bath',start,start+.16,.74,t+.016,-28+i,pan,5590)
# The boot hitting the basalt and the wall of water folding back on itself
event('bath',7.19,7.60,1.41,62.67,-15,-.2,4900)
event('iron',.145,.251,3.76,62.666,-19,-.16,1360)
event('bath',17.,17.32,.84,69.342,-19,.19,7100)
# The cast stays at its recorded timing. Make space in the storm for the name.
from story import lines
for pos,take,who in lines:
 if who!='n' or abs(pos-61.20)>.001:continue
 x=take*10**(-20.7/20)/np.sqrt(np.mean(take**2))
 dry=.84*np.tanh(x*1.35)
 t=np.arange(len(x))/R
 window=np.interp(t,[0,.24,.47,2.38,2.72],[0,.28,1,1,0])[:,None]
 cue=mix[round(R*pos):round(R*pos)+len(x)]
 cue[:]=cue*(1-.31*window)+.7*window*dry[:,None]
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
peak=maximum_filter1d(np.abs(mix).max(1),4224)[::48]
control=gaussian_filter1d(np.minimum(1,.831/np.maximum(.01,peak)),9)
mix*=np.interp(np.arange(len(mix))/48,np.arange(len(control)),control)[:,None]
sf.write('v4/mix.wav',mix,R,subtype='PCM_24')
print('peak',abs(mix).max())
out=Path('../output/episode-01')
v3=out/'The-Last-Verdict-E01-V3'
src=v3.with_suffix('.md').read_text()
for a,b in [('A soldier reaches through churned earth. His hand hits the ground. His face follows.', 'A soldier tumbles through smoke and burning debris. He throws out one arm and spreads his fingers. Grass folds under him as he hits the mud.'),('Rows of glass chambers come to life.', 'Chambers of glass line a wet steel aisle. A mechanic in yellow strides up to one and lifts her cutters.'),('The glass chambers stretch to the horizon.', 'The camera races back down the aisle. One row after another, the chambers switch on.'),('The thrones descend.', 'The thrones descend. Three bronze seals leave the Judge’s palm. Each locks into place with a strike of metal.'),('In the front row of the dead, heads lift.', 'The dead lift their heads and open their eyes. The movement travels from one row to the next.'),('The hammer from the seal hangs in a red-haired giant’s hand.', 'A red-haired giant steps through the sea. His boot strikes basalt and throws up a sheet of water. The hammer from the seal swings in his fist.'),('Thor steps in. The hammer comes down.', 'Thor lunges. The soldier braces. A boot strikes the causeway, and Thor brings the hammer down.')]:
 src=src.replace(a,b)
(out/'The-Last-Verdict-E01-V4.md').write_text(src)
(out/'The-Last-Verdict-E01-V4.en.srt').write_bytes(v3.with_suffix('.en.srt').read_bytes())
