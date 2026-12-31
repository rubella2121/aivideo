from tools.analysis.frame_sampler import FrameSampler
from tools.analysis.audio_probe import AudioProbe
import sys
from pathlib import Path
p=str(Path(sys.argv[1]).resolve())
r=AudioProbe().execute({'input_path':p})
print(r.success,str(r.data)[:400] if hasattr(r,"data") else r.error)
if len(sys.argv)>2:
 r=FrameSampler().execute({'input_path':p,'output_dir':str(Path(sys.argv[2]).resolve()),'strategy':'timestamps','timestamps':[.35,.888,1.9,2.94,3.8,5.55,7.62,8.75,9.45,11.3,13,15.3,17.9,20.22,21.55,23.52,24.7,26.3,27.8,29.5,31.1,33.3,35.45,36.9,39.26,40.85,42,43.18,45.4,47.27,47.75,48.62,49.7,51,52.85,53.72,54.79,55.45,55.79,56.34,57.72,58.54,59.26]})
 print(r.success, r.error)
