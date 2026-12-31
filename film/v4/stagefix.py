from pathlib import Path
p=Path('v4/storm.py')
s=p.read_text().replace('w=(u-282)','w=(u-300-11*np.sin(v*.016+t))').replace('q=(dx+.23*z)','q=(dx+.23*z+53*np.sin(w*.009+t))').replace('uy=v*.93+122*t*f','uy=43*np.sin(u*.015+t)+v*.93+98*t*f')
s=s.replace('235+44*pan','253+26*pan').replace('660-225*pan','606-143*pan').replace('1.45-.64*pan+.37','1.46-.51*pan+.42')
s=s.replace('45*lean,24*lean+17*settle,120*lean,c=-.13*lean','26*lean,8*lean+14*settle,55*lean,c=-.059*lean').replace('b=-.34*lean','b=-.14*lean').replace('143**2-H**2/4))*.55','136**2-H**2/4))*.24').replace('-63*lean-25*settle','-96*lean-32*settle').replace('204+95*lean-52*flight,783-95*flight-37*lean,219*lean-115*flight-16','203+48*lean-21*flight,780-82*flight-2*lean,75*lean-117*flight-12')
s=s.replace('.47*sin(2*pi*q)', '.23*sin(2*pi*q)').replace('-.66*lean-.16*sin(p*4)','-.153*lean-.12*sin(p*4)').replace('.47*lean+.14*sin(p*7)-.077*settle','.16+.13*lean+.158*sin(p*7)-.077*settle').replace('-.50*lean+.21*sin(7*p+.4)+.19*settle','-.077*lean+.13*sin(7*p+.4)+.069*settle').replace('-.37*lean-.28*sin(7*p+.34)+.31*B(p,.69,.13)','-.22*lean-.15*sin(7*p+.34)+.088*B(p,.69,.13)').replace('-.22*lean+.02*sin(t*5)','-.09*lean+.022*sin(t*5)').replace('c=-.32*lean+.12*q','c=.31*lean-.036*q').replace('[(282,282,297)','[(281,282,297)').replace('a=.0','a=.0')
s=s.replace('f=.4 if attack else 1.', 'f=.4 if attack else 1.')
p.write_text(s)
