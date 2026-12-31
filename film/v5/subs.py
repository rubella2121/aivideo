from ast import literal_eval
cues=literal_eval(open("v3/story.py").read().split("cap=")[1].split("if __name__")[0])
cues=[(a+10,b+10,c) if a>35.95 else (a,b,c) for a,b,c in cues]
cues+= [(36.11,39.33,'But the gods had sworn an oath.'),(39.75,42.81,r'If one of us challenged\Nthe verdict,'),(43.03,45.59,r'they had to fight us\Nthemselves.')]
cues.sort()
from pathlib import Path
exec(open('src/lettering.py').read().split('names=big(')[0])
names=big(19.44,21.18,'THE FIRST JUDGE','COURT OF THREE',1068,79)+big(49.83,51.63,'MARA','KEEPER OF THE DEAD',1085,112)+big(71.66,73.48,'THOR','FIRST SEAL   /   GOD OF THUNDER',1130,129)
names+=ev(88.61,90,'Name',r'{\an5\pos(540,901)\fs86\fsp6\fad(35,80)\blur0.5\bord0\shad0\t(0,1370,\fsp11)}THE LAST VERDICT')+ev(88.72,90,'Title',r'{\an5\pos(540,1015)\fad(160,85)\shad0\fs34\fsp5}01    /    LET ME STAY DEAD')
def wrap(s):
 for a,b in [('Every time the army rang that bell,','Every time the army\\Nrang that bell,'),('I woke up back at the front.','I woke up back at the front.'),('She didn’t even know my name.','She didn’t even know my name.'),('They sent the dead back to war.','They sent the dead\\Nback to war.'),('Only the dead may challenge us.','Only the dead\\Nmay challenge us.'),('Who will fight for the living?','Who will fight for the living?'),('I died twelve times in that war.','I died twelve times\\Nin that war.')]:
  if a==s:return b
 return s
header=header.replace('Caption,Open Sans,64','Caption,Open Sans,61')
open('v5/clean.ass','w').write(header+names)
open('v5/sub.ass','w').write(header+names+''.join(cap(a,b,wrap(s),1440 if not (60.99<a<64 or 12<a<13) else 1380) for a,b,s in cues))
def stm(t):return '0'+ts(t).replace('.',',')+'0'
out=Path('../output/episode-01')
(out/'The-Last-Verdict-E01-V5.en.srt').write_text('\n'.join('%d\n%s --> %s\n%s\n'%(j+1,stm(a),stm(b),wrap(s).replace(chr(92)+'N','\n')) for j,(a,b,s) in enumerate(cues)))
