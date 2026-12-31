"""Type and lay out the camera and surface proof sheets without changing the render content."""
from pathlib import Path
import subprocess,sys
from north_deliver import get,frame,out,work
serif='/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf'
sans='/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf'
white='#eae3d9'
muted='#afb9bd'
accent='#d5a477'
def layout(key,title,heading,width,cards):
 gap=14;pad=39;height=int(width*1.25);W=2*pad+3*width+gap*2;h0=146;H=h0+2*(height+82)+36
 cmd=['magick','-size',f'{W}x{H}','xc:#111619','-gravity','NorthWest']
 def text(x,y,c,font,pt,label,space=0):
  cmd.extend(['-fill',c,'-font',font,'-pointsize',str(pt),'-kerning',str(space),'-annotate',f'+{x}+{y}',label])
 def rule(y):
  cmd.extend(['-stroke','#5f5146','-strokewidth','1','-draw',f'line {pad},{y} {W-pad},{y}','+stroke'])
 text(pad,26,accent,sans,13,'THE LAST VERDICT     /     THOR     /     02',2.6)
 text(pad-2,49,white,serif,43,title)
 text(W-pad-219,77,muted,sans,13,heading,2.1)
 rule(125)
 for j,(k,label) in enumerate(cards):
  x=pad+(j%3)*(width+gap);y=h0+int(j/3)*(height+82)
  cmd.extend(['(',str(get(k)),'-resize',f'{width}x{height}','-background','#111619','-gravity','center','-extent',f'{width}x{height}',')','-gravity','NorthWest','-geometry',f'+{x}+{y}','-composite'])
  text(x+1,y+height+12,white,serif,21,label)
  text(x+1,y+height+46,accent,sans,10,frame(k).upper(),2)
 rule(H-38)
 text(pad,H-29,muted,sans,10,'BLENDER    /    CYCLES',2)
 cmd.extend(['-sampling-factor','4:4:4','-quality','96',str(out/('Thor-'+key+'.jpg'))])
 subprocess.run(cmd,check=True)
 subprocess.run(['magick',str(out/('Thor-'+key+'.jpg')),'-resize','810x',str(work/('Proof-'+key+'.jpg'))],check=True)
if 'craft' in sys.argv:
 layout('Craft','Surface studies','DETAIL      /      02',410,[('v7','Expression'),('v9','Hairline'),('v8','Beard and plait'),('v10','Forged iron'),('clay','Clay sculpt'),('wire','Facial topology')])
else:
 layout('Views','Studio views','ROTATION     /     01',296,[('v2','Left three-quarter'),('v1','Front at rest'),('v3','Right three-quarter'),('v4','Left profile'),('v6','Rear'),('v5','Right profile')])
