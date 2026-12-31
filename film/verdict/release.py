"""Master the 45.5 second cut. The 96 second program uses its own mix and edit."""
from reel import D,EDL
from lettering import style,wrap,line,stamp
import subprocess as sp,sys,os
from pathlib import Path
B=Path('build')
P=Path('../../output/verdict')
P.mkdir(exist_ok=True,parents=True)
spoken=[
(.12,2.28,'I died twelve times in that war.'),
(2.56,4.98,'Every time the army rang that bell,'),
(5.30,6.94,'I woke up back at the front.'),
(7.51,8.37,'Please.'),
(8.63,10.28,'Let me stay dead.'),
(11.37,12.76,'She cut the wire.'),
(13.00,14.5,'When I opened my eyes,'),
(14.65,17.1,'the gods were putting humanity on trial.'),
(17.31,19.55,'They sent the dead back to war.'),
(19.85,22.99,'At dawn, every human heart stops.'),
(23.48,26.36,'Only the dead may challenge us.'),
(26.90,29.81,'Who will fight for the living?'),
(30.76,32.03,'My first opponent'),
(32.12,33.24,'was Thor.'),
(34.60,36.51,'I heard your prayer.'),
(36.74,37.65,'That bell'),
(37.69,39.16,'only calls the dead.'),
(41.42,42.51,'So why'),
(42.68,43.76,'did he answer?')]
def captions():
 lines=style
 srt=''
 for i,(a,b,words) in enumerate(spoken):
    tx=wrap(words).replace('\n','\\N')
    breaks={0:"I died twelve times",1:"Every time the army",2:"I woke up",7:"the gods were putting",8:"They sent the dead",9:"At dawn,",10:"Only the dead",11:"Who will fight"}
    if i in breaks:
        left=breaks[i]
        assert words.startswith(left+' ')
        tx=left+'\\N'+words[len(left)+1:]
    assert tx.replace('\\N',' ')==words
    lines+=line(a,b,'Speech',r'{\blur1.04\fad(28,47)}'+tx)
    srt+=f'{i+1}\n{stamp(a)} --> {stamp(b)}\n'+tx.replace('\\N','\n')+'\n\n'
 title=line(43.74,45.49,'Title',r'{\pos(540,921)\fad(256,165)\fscx97\fscy97\t(0,1700,\fscx102\fscy102)}THE LAST VERDICT')
 title+=line(43.88,45.49,'Label',r'{\pos(540,1022)\fad(201,178)}PROLOGUE   /   LET ME STAY DEAD')
 (B/'film.ass').write_text(lines+title)
 (B/'title.ass').write_text(style+title)
 (P/'Prologue.en.srt').write_text(srt)
def run(*a):
 sp.run(['ffmpeg','-v','error','-nostdin','-y',*map(str,a)],check=True)
def finish():
 files=[D/('%04d.mp4'%s[0])for s in EDL[:-1]]
 for a,b,fp in zip(EDL,EDL[1:],files):
    n=sp.check_output(['ffprobe','-loglevel','error','-show_entries','stream=nb_frames','-of','csv=p=0',fp]).decode().strip()
    assert int(n)==b[0]-a[0],fp
 (D/'cut.txt').write_text(''.join("file '"+str(fp.resolve())+"'\n"for fp in files))
 run('-f','concat','-safe',0,'-i',D/'cut.txt','-i',B/'short.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','240k','-ar',48000,'-movflags','+faststart','-metadata','title=The Last Verdict • Prologue • Textless',D/'Clean.mp4')
 print('Textless ready',flush=True)
 run('-threads',2,'-i',D/'Clean.mp4','-filter_threads',2,'-vf','scale=1080:1920:flags=lanczos,setsar=1,ass=build/film.ass,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads',2,'-crf',16,'-maxrate','15000k','-bufsize','21M','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g',48,'-force_key_frames',','.join('%.4f'%(q[0]/24)for q in EDL[1:-1])+',36.5000,41.0000,43.8000','-c:a','copy','-metadata','title=The Last Verdict • Prologue • Let Me Stay Dead','-movflags','+faststart',D/'The-Last-Verdict-Prologue.mp4')
 print('Subtitled master ready',flush=True)
 run('-threads',2,'-i',D/'Clean.mp4','-filter_threads',2,'-vf','ass=build/title.ass','-c:v','libx264','-preset','veryfast','-threads',2,'-crf','17','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-g',48,'-c:a','copy','-metadata','title=The Last Verdict • Prologue','-movflags','+faststart',D/'The-Last-Verdict-Clean.mp4')
 print('Clean version ready',flush=True)
if __name__=='__main__':
 captions()
 if 'encode' in sys.argv:finish()
