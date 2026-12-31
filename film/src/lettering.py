header="""[Script Info]
Title: The Last Verdict
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name,Fontname, Fontsize,PrimaryColour, SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Caption,Open Sans,64,&H00FBFCFF,&H00FFFFFF,&H60060508,&H85000000,-1,0,0,0,100,100,0,0,1,2.3,2,5,0,0,0,1
Style: Name,Noto Serif,116,&H00ECF7FF,&H00FFFFFF,&H70030306,&H90000000,0,0,0,0,100,100,12,0,1,1.2,1,5,0,0,0,1
Style: Title,Open Sans,34,&H0093D2FD,&H00FFFFFF,&H70040406,&H90000000,-1,0,0,0,100,100,7,0,1,0,1,5,0,0,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def ts(t):
 a=int(round(t*100));return '0:%02d:%02d.%02d'%(a//6000,a//100%60,a%100)
def ev(a,b,style,txt,z=1):
 return 'Dialogue: %d,%s,%s,%s,,0,0,0,,%s\n'%(z,ts(a),ts(b),style,txt)
def cap(a,b,s,y):
 place=r'{\an5\pos(540,%d)\fad(50,70)'%y
 return ev(a,b,'Caption',place+r'\bord9\blur12\1a&HFF&\3a&H40&\shad0}'+s,3)+ev(a,b,'Caption',place+r'\blur0.65}'+s,4)
def big(a,b,name,descr,y,sz,top=False):
 out=''
 for pos,font,word,size in [(y,'Name',name,sz),(y+int(sz*.54+23),'Title',descr,36)]:
  an=r'{\an5\move(540,%d,540,%d,0,560)\fs%d\fad(165,170)\fscx94\fscy94\t(0,800,\fscx100\fscy100)'%(pos+17,pos,size)
  out+=ev(a,b,font,an+r'\1a&HFF&\bord17\blur24\3a&H10&\shad0}'+word,0)
  out+=ev(a,b,font,an+r'\blur1}'+word,2)
 return out
names=big(10.29,12.62,'THE FIRST JUDGE','COURT OF THREE',1052,82)+big(28.66,30.60,'MARA','KEEPER OF THE DEAD',1090,117)+big(48.26,50.58,'THOR','FIRST SEAL   /   GOD OF THUNDER',1130,139)
names+=ev(58.8,60,'Name',r'{\an5\pos(540,901)\fs87\fsp7\fad(35,85)\blur0.5\bord0\shad0\t(0,1200,\fsp10)}THE LAST VERDICT')+ev(58.84,60,'Title',r'{\an5\pos(540,1010)\fad(140,85)\shad0\fs33\fsp5}01    /    LET ME STAY DEAD')
cc=[(1.60,2.59,'Please.'),(2.75,4.60,'Let me stay dead.'),(9.79,12.12,'They sent the dead\\Nback to war.'),(12.46,14.43,'We burned their machine.'),(14.76,16.98,'They built a thousand more.'),(17.3,18.44,'At dawn,'),(18.45,20.69,'every human heart stops.'),(21.22,22.60,'Even hers?'),(22.94,24.22,'Even hers.'),(24.67,27.42,'Only the dead\\Nmay challenge us.'),(28.59,30.44,'Then look them in the eye.'),(32.35,33.85,'Three duels.'),(34.00,36.04,'Defeat us all by dawn,'),(36.19,37.95,'and humanity lives.'),(38.13,41.11,'Who will fight for the living?'),(42.15,44.56,'You begged to stay dead.'),(45.13,46.42,'This time,'),(46.45,47.68,'you asked.'),(50.12,52.35,'I heard your prayer.'),(52.82,54.47,'So did she.')]
def stm(t):return '0'+ts(t).replace('.',',')+'0'
open('cache/credits.ass','w').write(header+names)
open('cache/all.ass','w').write(header+names+''.join(cap(a,b,s,1446) for a,b,s in cc))
open('../output/episode-01/The-Last-Verdict.en.srt','w').write('\n'.join('%d\n%s --> %s\n%s\n'%(j+1,stm(a),stm(b),s.replace(chr(92)+'N','\n')) for j,(a,b,s) in enumerate(cc)))
