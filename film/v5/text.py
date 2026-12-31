from pathlib import Path
s=Path('../v3/subs.py').read_text()
s='from ast import literal_eval\ncues=literal_eval(open("v3/story.py").read().split("cap=")[1].split("if __name__")[0])\n'+'''cues=[(a+10,b+10,c) if a>35.95 else (a,b,c) for a,b,c in cues]
cues+= [(36.11,39.33,'But the gods had sworn an oath.'),(39.75,42.81,r'If one of us challenged\\Nthe verdict,'),(43.03,45.59,r'they had to fight us\\Nthemselves.')]
cues.sort()
'''+s[s.index('from pathlib'):s.index("Path('v3/order")].replace('v3/', 'v5/').replace('E01-V3','E01-V5')
for a in ['39.83','41.63','61.66','63.48','78.61','78.72','50.99']:
 s=s.replace(a,str(round(float(a)+10,2)))
s=s.replace('61.66','71.66').replace('a<54','a<64').replace(",80,'Name'",",90,'Name'").replace(",80,'Title'",",90,'Title'")
Path('subs.py').write_text(s)
