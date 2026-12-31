import glob,cv2 as cv,numpy as np
a=sorted(glob.glob('v3/row*.jpg'))
for i in range(0,len(a),6):
 cv.imwrite('v3/sh%d.jpg'%(i//6),np.vstack([cv.imread(f) for f in a[i:i+6]]))
