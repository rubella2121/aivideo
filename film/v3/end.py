from episode import *
for j in (list(map(int,sys.argv[1:])) if len(sys.argv)>1 else range(8)):
 print('REEL',j,flush=True)
 start=j*240;stop=start+240
 path='v3/reels/end.mp4'
 cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-video_size',f'{W}x{H}','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','ultrafast','-crf','11','-pix_fmt','yuv420p','-threads','2',path]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 import av
 with av.open('v3/reels/swing.mp4') as first:
  imgs=list(first.decode(video=0))
  assert len(imgs)==7
  sample=[cv.resize(imgs[5].to_ndarray(format='bgr24'),(162,288),interpolation=cv.INTER_AREA)]
 start+=7
 stamp=time.time()
 for n in range(start,stop):
  img=shot(n)
  small=cv.resize(img,(180,320))
  if n%12==5:sample.append(cv.resize(img,(162,288),interpolation=cv.INTER_AREA))
  if n<1886 and ((small.max(2)<2).mean()>.0006 or np.mean(small[0]<4)>.9 or np.mean(small[-1]<4)>.9):
   print('edge',n,flush=True)
  proc.stdin.write(img)
  if n%48==0:print(n,round(time.time()-stamp,1),flush=True)
 proc.stdin.close();assert proc.wait()==0
 cv.imwrite('v3/reels/%02d.jpg'%j,np.vstack([np.hstack(sample[k:k+5]) for k in range(0,20,5)]))
