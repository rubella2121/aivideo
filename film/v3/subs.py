from story import cap as cues
from pathlib import Path
exec(open('src/lettering.py').read().split('names=big(')[0])
names=big(19.44,21.18,'THE FIRST JUDGE','COURT OF THREE',1068,79)+big(39.83,41.63,'MARA','KEEPER OF THE DEAD',1085,112)+big(61.66,63.48,'THOR','FIRST SEAL   /   GOD OF THUNDER',1130,129)
names+=ev(78.61,80,'Name',r'{\an5\pos(540,901)\fs86\fsp6\fad(35,80)\blur0.5\bord0\shad0\t(0,1370,\fsp11)}THE LAST VERDICT')+ev(78.72,80,'Title',r'{\an5\pos(540,1015)\fad(160,85)\shad0\fs34\fsp5}01    /    LET ME STAY DEAD')
def wrap(s):
 for a,b in [('Every time the army rang that bell,','Every time the army\\Nrang that bell,'),('I woke up back at the front.','I woke up back at the front.'),('She didn’t even know my name.','She didn’t even know my name.'),('They sent the dead back to war.','They sent the dead\\Nback to war.'),('Only the dead may challenge us.','Only the dead\\Nmay challenge us.'),('Who will fight for the living?','Who will fight for the living?'),('I died twelve times in that war.','I died twelve times\\Nin that war.')]:
  if a==s:return b
 return s
header=header.replace('Caption,Open Sans,64','Caption,Open Sans,61')
open('v3/clean.ass','w').write(header+names)
open('v3/sub.ass','w').write(header+names+''.join(cap(a,b,wrap(s),1440 if not (50.99<a<54 or 12<a<13) else 1380) for a,b,s in cues))
def stm(t):return '0'+ts(t).replace('.',',')+'0'
out=Path('../output/episode-01')
(out/'The-Last-Verdict-E01-V3.en.srt').write_text('\n'.join('%d\n%s --> %s\n%s\n'%(j+1,stm(a),stm(b),wrap(s).replace(chr(92)+'N','\n')) for j,(a,b,s) in enumerate(cues)))
Path('v3/order.txt').write_text(''.join("file 'reels/%02d.mp4'\n"%i for i in range(8)))
