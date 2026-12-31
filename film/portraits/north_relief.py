"""Generate a 4K single-channel facial height texture in object space."""
from pathlib import Path
import struct,zlib
import numpy as np
D=4096
q=np.linspace(-1,1,D,dtype=np.float32);x=q[None,:];a=np.abs(x);z=q[::-1,None]-.16
d=np.zeros((D,D),np.float32)
def fold(m,w,weight,area,bank=.28):
 # Height of compressed tissue beside the crease
 d[:]+=area*weight*(bank*np.exp(-((m-w)/(w*.97))**2)-np.exp(-(m/w)**2))
def g(r):return np.exp(-(r*r))
for j,(k,r,s,e) in enumerate([(.292,.176,-.22,.33),(.368,-.22,.173,.219),(.436,.091,.237,.24),(.484,.17,-.112,.15),(.537,-.056,.16,.26),(.576,-.155,.03,.20)]):
 h=k+.014*np.sin(x*9+j*.81)+.006*np.cos(26*x+.62*j)+.0023*np.sin(56*x+j)-.25*x*x
 width=.0041+.0012*np.sin(12*x+j)
 fold(z-h,width,.32,g((x-s)/e)*(.81+.18*np.sin(41*x+j))+.46*g((x-r)/(.52*e)))
for s in (-1,1):
 fold(x-s*(.049+.15*z+.009*np.sin(24*z+.44*s)),.0051,.36,g((z-.249)/.105),.38)
 fold(x-s*(.093+.18*z+.016*np.cos(16*z-.15*s)),.00355,.242,g((z-.245)/.071),.37)
 for j in range(3):
  h=-.043+(.474-a)*(.41*j-.295)+.005*np.sin(x*64+s*.32+j)
  fold(z-h,.00383,.199,g((x-s*(.536+.013*j))/.067))
 # slightly diagonal runs below the cheekbone
 for j in range(4):
  y=-.16-.031*j-.114*(a-.353)+.014*np.sin(11*a-j)+1.356*(a-.395)**2
  fold(y-z,.0031,.136,g((x-s*(.351+.025*j))/.086))
 for j in range(6):
  fold(x-(.031*j+.023)*s+.005*np.sin(z*89+j),.0025,.15,g((z+.825)/.037))
# A healed cut interrupted at the lid, plus weathering on opposite cheek
for x0,z0,k,r,w in [(.265,.37,.136,.166,.007),(.298,-.251,.091,.115,.006),(-.447,-.347,.276,.122,.0048)]:
 fold(x-x0-k*(z-z0)+.004*np.sin(z*36)+.0025*np.cos(z*76),w,.4,g((z-z0)/r),.385)
def u32(n):return struct.pack('>I',n)
def chunk(k,s):return u32(len(s))+k+s+u32(zlib.crc32(k+s))
rows=np.clip(128+d*242,0,255).astype('uint8')
raw=b''.join(b'\0'+row.tobytes() for row in rows)
path=Path('work/north-relief.png')
path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',u32(D)*2+bytes([8,0,0,0,0]))+chunk(b'IDAT',zlib.compress(raw,5))+chunk(b'IEND',b''))
