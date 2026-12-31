from cast import *
import subprocess,glob
# First-person narrative from the approved soldier voice, all on-screen lines use the original recordings.
L=lines.copy();lines.clear()
for i,pos in enumerate([7.5,21.1,23.96,28.86,32.57,34.28,35.96,39.85,41.87,51.14,55.28,58.28,64.31,67.28]):
 lines.append((pos,*L[i][1:]))
A=get('memory')
for a,b,d in [(.21,2.79,.08),(3.0,7.53,2.70),(7.92,12.67,11.99),(12.99,17.28,16.90),(17.72,20.98,47.68),(21.38,24.1,61.20),(24.31,27.04,72.8),(27.34,30.12,75.86)]:
 line(d,seg(A,a,b),1.043,'n')
lines.sort(key=lambda a:a[0])
sec=80
cap=[
(.31,2.64,'I died twelve times in that war.'),
(2.86,5.33,'Every time the army rang that bell,'),
(5.69,7.38,'I woke up back at the front.'),
(7.76,8.62,'Please.'),(8.88,10.7,'Let me stay dead.'),
(12.14,13.64,'She cut the wire.'),
(14.08,16.72,"She didn’t even know my name."),
(17.03,18.63,'When I opened my eyes,'),
(18.74,21.17,'the gods were putting\\Nhumanity on trial.'),
(21.38,23.69,'They sent the dead back to war.'),
(24.13,26.10,'We burned their machine.'),
(26.44,28.60,'They built a thousand more.'),
(28.95,30.12,'At dawn,'),
(30.16,32.27,'every human heart stops.'),
(32.74,33.95,'Even hers?'),(34.45,35.77,'Even hers.'),
(36.29,39.10,'Only the dead may challenge us.'),
(39.86,41.57,'Then look them in the eye.'),
(42.03,43.57,'Three duels.'),
(43.69,45.7,'Defeat us all by dawn,'),
(45.86,47.64,'and humanity lives.'),
(47.87,50.92,'Only Mara could give the dead\\Ntheir bodies back.'),
(51.25,54.28,'Who will fight for the living?'),
(55.34,57.77,'You begged to stay dead.'),
(58.37,59.64,'This time,'),(59.71,60.83,'you asked.'),
(61.40,63.82,'My first opponent was Thor.'),
(64.55,66.84,'I heard your prayer.'),(67.34,69,'So did she.'),
(73.00,75.44,'That bell only calls the dead.'),
(76.08,78.42,'So why did he answer?')]
if __name__=='__main__':
 z=np.zeros(sec*R)
 for a,y,w in lines:
  if w!='n':z[round(a*R):round(a*R)+len(y)]+=y
  print(w,round(a,2),round(a+len(y)/R,2))
 sf.write('v3/speech.wav',z,R)
 open('v3/spoken.txt','w').write(' '.join(s for a,b,s in cap if 7.65<a<11 or 21.29<a<47.7 or 51<a<61 or 64<a<70))
 subprocess.run([glob.glob('v3/*/rhubarb')[0],'--quiet','-d','v3/spoken.txt','-f','tsv','--threads','2','-o','v3/cues.tsv','v3/speech.wav'],check=True)
