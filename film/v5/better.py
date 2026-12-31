p='actor.h'
s=open(p).read().replace('if(item==1&&j==1)bell(root*at(target+V(0,-.137,.012))*rz(.168*sin(t*7)+heat*.7),heat);','''if(item==1&&j==1){
    V u=H({0,-.089,.043});V top=u-root.d(Y*.052);
    rod(u,top,.005,.004,leather);
    bell(at(top)*ry(.37)*rz(.136*sin(t*7)+heat*.7)*at({0,-.026,0}),heat);
   }''').replace('T q=B*at({0,.565+j*.021,.003})','T q=B*at({0,.515+j*.023,.003})').replace('thor?.064:.038','thor?.044:.039').replace('T U=B;U.i=U.i*muscle;', 'T U=B;U.i=U.i*muscle;')
s=s.replace('int s=verts.size(),n=48;', 'int s=verts.size(),n=64;').replace('i==0||i==47||j==14','i<2||i>62||j==14').replace('(.015+.018*h)','(.009+.013*h)').replace('T foot=root*at(end)','if(sage||maiden)end={side*.068f,.093,0};T foot=root*at(end)')
s=s.replace('profile(U,{{.057','''if(!poor){
    for(int i:{-1,1}){
     T ep=U*at({i*.174,.535,.087})*rz(i*.38);
     ball(ep,{.041,.041,.021},trim,GOLD);
     ball(ep*at({0,0,.018}),{.026,.026,.011},thor?V(52,186,254):leather,thor?GLOW:METAL);
     if(soldier||thor)for(int k=0;k<7;k++){
      T q=U*at({i*.122,.15+.052*k,.118+.005*k});
      ball(q,{.006,.006,.005},bronze,GOLD,6);
     }
    }
   }
   profile(U,{{.057''')
open(p,'w').write(s)
p='render.h'
s=open(p).read().replace('float rust=sm(.68,.85,grain);','''float rust=sm(.57,.83,grain);
  float scratch=noise(U*670+V0*980,V0*58);base=base*(.77+.36*fine);
  if(scratch<.12f)base=base*.5;
  if(scratch>.91f)base+=V(36,31,24);
  if(m==GOLD)base=base*(.94+.20*broad);''').replace('*(.84+grain*.26+.083','*(.66+grain*.55+.116').replace('float edge=1-sat(dot(n,view));','float edge=1-sat(dot(n,view));')
s=s.replace('return mix(out,sky2+','''if(m==METAL||m==GOLD)out=out*(.82+.29*grain);
 if(m==SKIN)out=out*(.94+.097*fine);
 return mix(out,sky2+''')
open(p,'w').write(s)
