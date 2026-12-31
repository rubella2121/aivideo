from pathlib import Path
import onnxruntime as ort,cv2 as cv,numpy as np,sys,os
lp=Path(os.environ.get('LP','/dev/shm/lp'))
cv.setNumThreads(2)
def load(model):
    opts=ort.SessionOptions();opts.intra_op_num_threads=2;opts.log_severity_level=3
    return ort.InferenceSession(str(lp/(model+'.onnx')),opts,providers=['CPUExecutionProvider'])
def read(n):return cv.imread('build/episode/frames/%02d.jpg'%n)
if __name__=='__main__':
 s=load('depth')
 for k in map(int,sys.argv[1:]):
    f=read(k)
    img=((cv.resize(f,(392,644))[:,:,::-1]/255-[.485,.456,.406])/[.229,.224,.225]).astype('f').transpose(2,0,1)[None]
    d=s.run(None,{'pixel_values':img})[0][0]
    d=(d-d.min())/(d.max()-d.min())
    cv.imwrite(f'build/z{k}.png',np.uint16(cv.resize(d,f.shape[1::-1])*65535));print(k,flush=True)
