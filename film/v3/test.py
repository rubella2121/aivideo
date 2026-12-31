from episode import *
for k,y in enumerate(beats[:-1]):
 nums=list(range(int(np.ceil(y[0]*24)),int(np.ceil(beats[k+1][0]*24))))
 if y[1] in [25,26,27,28,29,30,31]:continue
 for n in nums[::max(1,len(nums)//12)]+[nums[-1]]:
  img=shot(n)
  z=img.max(axis=2)
  idx=(z==0)
  if idx.sum()>.00022*idx.size or np.mean(z[0]<5)>.91 or np.mean(z[-1]<5)>.91:
   v,u=np.where(idx)
   print(k,n,len(u),[min(u),max(u),min(v),max(v)] if len(u) else 'dark',flush=True)
