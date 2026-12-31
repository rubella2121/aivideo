from dialogue import *
folder=Path('build')
style=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Speech,Open Sans Semibold,62,&H00F2F9FC,&H00FFFFFF,&H99100D09,&H52070501,0,0,0,0,100,100,0.4,0,1,2.3,3,2,64,64,465,1
Style: Title,Noto Serif,89,&H00DAEAFA,&H00FFFFFF,&H990F0D08,&H50070501,0,0,0,0,100,100,4,0,1,1,2,5,0,0,0,1
Style: Label,Open Sans Semibold,36,&H0085B7D4,&H00FFFFFF,&HA0140E09,&H60070501,0,0,0,0,100,100,7,0,1,1,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
spot=[(.125,1.448,'My first opponent'),(1.542,2.478,'was Thor.'),(2.621,4.495,'I heard your prayer.'),(4.708,5.542,'That bell'),(5.584,7.08,'only calls the dead.'),(9.441,10.492,'So why'),(10.699,11.821,'did he answer?')]
def timecode(a):return stamp(a)[1:-1].replace(',','.')
def line(a,b,s,t):
 return 'Dialogue: 0,%s,%s,%s,,0,0,0,,%s\n'%(timecode(a),timecode(b),s,t)
def write(seq,name):
 t=11.74 if name=='teaser' else 94.23
 lines=style
 for a,b,words in seq:
  tx=wrap(words).replace('\n','\\N')
  lines+=line(a,b,'Speech',r'{\blur1.1\fad(34,52)}'+tx)
 lines+=line(t,t+1.75,'Title',r'{\pos(540,921)\fad(256,165)\fscx97\fscy97\t(0,1700,\fscx102\fscy102)}THE LAST VERDICT')
 lines+=line(t+.14,t+1.75,'Label',r'{\pos(540,1022)\fad(201,178)}01   /   LET ME STAY DEAD')
 (folder/(name+'.ass')).write_text(lines)
write(spot,'teaser');write(script,'episode')
