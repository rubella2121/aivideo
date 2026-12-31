// Reproject the visible surface into the previous shutter position.
// Avoid any blending across an edit or sourcing a second frame of color.
void shutter(){
 if(fr==0||fr==48||fr==111||fr==174)return;
 auto prev=shots[fr-1];
 vector<int> owners(tri.size());
 for(auto g:groups)fill(owners.begin()+g.tr0,owners.begin()+g.tr1,g.id);
 auto p0=pixels;
 #pragma omp parallel for num_threads(2)
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){
  int i=y*W+x;
  auto h=out.hits[i];
  F z=distZ[i];
  V p=eye+(lookdir+rightv*((x-W*.5f)/lens)-up*((y-H*.5f)/lens))*z;
  if(h.id!=-1&&abs(z-h.z)<.001f){
   int g=h.id>=0?owners[h.id]:strands[int(h.b)].id;
   auto& m=pose[g];
   V q=m.inv(p-m.off());
   if(g==8||g==9||(g>=12&&g<=15)||g==18||g==19)q.z/=dot(m.col(2),m.col(2));
   p=moves[fr-1][g]*q;
  }
  V q=prev.mat.inv(p-prev.mat.off());if(q.z>-.23f)continue;
  F k=-W*prev.zoom/q.z;
  F dx=q.x*k+W*.5f-x,dy=-q.y*k+H*.5f-y,mag=sqrtf(dx*dx+dy*dy);
  F extent=min(22.f*scl,mag*(fr>=111&&fr<174?.108f:.157f));
  if(extent<1.07f)continue;
  dx*=extent/mag;dy*=extent/mag;
  V sum=p0[i];F weight=1;
  int samples=min(10,int(1+extent));
  for(int j=-samples;j<=samples;j++)if(j!=0){
   F d=F(j)/samples;
   int xx=int(x+.5f+d*dx),yy=int(y+.5f+d*dy);
   if((unsigned)xx>=W||(unsigned)yy>=H)continue;
   int b=yy*W+xx;
   F w=(1-.54f*abs(d))*(abs(z-distZ[b])<.13f*z?1.f:.206f);
   sum+=p0[b]*w;weight+=w;
  }
  pixels[i]=sum/weight;
 }
}
