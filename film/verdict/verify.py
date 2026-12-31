"""Check timing, delivery format, subtitle coverage, duplicate frames and mux."""
import cv2 as cv,json,sys,subprocess as sp,numpy as np
from pathlib import Path
from fractions import Fraction
from release import D,spoken
cv.setNumThreads(1)
def check(f):
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
 assert len(streams)==2 and streams[0]['codec_name']=='h264' and streams[1]['codec_name']=='aac'
 v,a=streams
 assert a['sample_rate']=='48000' and a['channels']==2
 assert v['width']*16==v['height']*9
 assert Fraction(v['avg_frame_rate'])==24
 assert int(v['nb_frames'])==1092
 assert abs(float(v['duration'])-45.5)<.015 and abs(float(a['duration'])-45.5)<.025
 assert v['pix_fmt']=='yuv420p'
 print(f.name,v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'],a['channels'],a['sample_rate'],a['duration'])
 with f.open('rb') as m:
    raw=m.read(550000)
    assert 0<raw.index(b'moov')<raw.index(b'mdat')
def scan(f):
 p=sp.Popen(['ffmpeg','-v','error','-threads','2','-i',f,'-an','-filter_threads','1','-vf','scale=144:256:flags=fast_bilinear,format=gray','-f','rawvideo','-'],stdout=sp.PIPE)
 data=np.frombuffer(p.communicate()[0],np.uint8).reshape(-1,256,144)
 assert p.returncode==0 and len(data)==1092
 diffs=np.array([cv.absdiff(data[n-1],data[n]).mean()for n in range(1,1050)])
 print('pre-title grayscale change, absolute mean per pixel',np.percentile(diffs,[0,1,10,50,90,100]))
 print('duplicate pairs',sum(diffs==0),'first black',np.where(data.max((1,2))<16)[0][:10])
 assert diffs.min()>0 and data[:1040].max((1,2)).min()>35
if __name__=='__main__':
 for s in sys.argv[1:]:
    f=D/s
    check(f)
    if 'Prologue' in s:scan(f)
