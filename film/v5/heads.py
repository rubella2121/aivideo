p='head.h'
s=open(p).read().replace('float height=(1-blink)*(girl?.735:.565)*(.89+emotion*.27);','float height=(1-blink)*(girl?.635:.50)*(.82+emotion*.26);')
s=s.replace('ball(S*at({0,.027,-.033}),{.097,.119,.086},mask?sk:hc,mask?GOLD:HAIR,22);','''ball(S*at({0,.028,-.032}),{.094,.119,.096},mask?sk:hc,mask?GOLD:HAIR,26);
 // Wrap the jaw into the temporal region and connect the chin to the neck.
 int edge[]={127,234,93,132,58,172,136,150,149,176,148,152,377,400,378,379,365,397,288,361,323,454,356};
 int startEdge=verts.size();
 for(int a:edge){
  V v=points[a];
  for(int j=0;j<7;j++){
   float u=j/6.f;V q=mix(v,V(v.x*.79,max(-6.f,v.y+1.55f),-5.85),u);
   V n=mix(norm(normals[a]),norm({q.x,-5,-5}),u);
   vertex(A(q),norm(A.d(n)),sk*(.83-.43*u),v.x*.09,u*.12);
  }
 }
 grid(startEdge,23,7,mask?GOLD:SKIN);
 if(mask)ball(S*at({0,.06,.012}),{.087,.083,.074},sk,GOLD,22);''')
s=s.replace('V p(s*.067,.133+.011*r,c*.071-.006);','V p(s*.032,.146+.012*r,c*.042-.006);').replace('j<68','j<107').replace('/68,s=', '/107,s=').replace('V q(s*.138f,.108+.047*r,c*.132);','V q(s*(.112f+.061*r),.082+.086*r,c*.124);')
s=s.replace('V end(s*(.117+.036*r)+w,-.01-h*.31,c*.123-w*.44);','V end(s*(.103+.015*r)+w*.41,-.01-h*(.31+.24*r),c*.119-w*.44);')
s=s.replace('if(role==2){end={s*.159f,-.096+r*.17,.062};q.z=.115;q.x+=.03*(s>0?1:-1);if(abs(s)<.325)continue;}','''if(role==0||role==1){
    float sign=s>-.14?1:-1;
    end={.098*sign-.021*(r-.5),.078+.083*r-.075*abs(s),.046+.038*r};
    q={.018f*(s+.09f),.143+.054*r,.181-.036*abs(s)};
    if(role==1){end.y-=.048;end.z+=.013;}
    if(j%6==1){end.x=.061*s-.019;end.y=.038+.051*r;end.z=.127-.019*abs(s);q.x+=.028;}
   }
   if(role==2){end={s*.146f+(s>0?.029:-.029),-.074+r*.151,.06};q.z=.155;q.x+=.024*(s>0?1:-1);
    if(abs(s)<.34){end={s>0?.113f:-.113f,.022+.053*r,.062};q.x=s>0?.044:-.044;}
   }''')
s=s.replace('if(thor){end={s*.168f,.066+r*.079,.067};q.z=.117;}', 'if(thor){end={s*.158f+w,.087+r*.09,-.093+.04*r};q.z=.192;q.y=.218+r*.077;p={s*.083f,.081+.024*r,.101-.05*abs(s)};}')
s=s.replace('-.41*h+.07*sinf(tt+j*.26)','-.32*h+.052*sinf(tt+j*.26)').replace('s*.164f,.093+h*.11+w','s*.145f+.025*sin(tt*.74+j*.42),.093+h*.11+w')
s=s.replace('.019+r*.012,.00081,hc*(.58+.77*r)', '.008+r*.016,.00038,hc*(.43+.93*r)').replace('if(thor){\n  for(float h:', '''if(thor){
  ball(S*at({0,-.109,.071}),{.074,.057,.063},hc*.64,HAIR,18);
  for(int j=0;j<44;j++){
   float a=(j-22)*.068;
   lock(S,{.074f*sinf(a),-.070f+.043f*abs(sinf(a)),.103f-.068f*(1-cosf(a))},{.091f*sinf(a),-.12,.148f-.034f*abs(sinf(a))},{.039f*sinf(a),-.173-.042*rnd(j),.119+.015*sin(tt+a)},.009,.0015,hc*(.62+.41*rnd(51+j)),HAIR,7);
  }
  for(float h:''')
open(p,'w').write(s)
