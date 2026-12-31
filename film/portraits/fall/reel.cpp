#include "fx.h"
int main(int argc,char**argv){
 init();W=atoi(argv[1]);H=W*16/9;
 for(int i=2;i<argc;i++){
  int n=atoi(argv[i]); auto t=clock();poseFrame(n);raster();effects();
  vector<Byte> arr(W*H*3);
  for(int j=0;j<W*H;j++){
   V p=pixels[j];arr[j*3]=clamp(p.x,0.f,255.f);arr[j*3+1]=clamp(p.y,0.f,255.f);arr[j*3+2]=clamp(p.z,0.f,255.f);
  }
  auto fp=fopen((dir+"shot"+to_string(n)+".ppm").c_str(),"wb");
  fprintf(fp,"P6\n%d %d\n255\n",W,H);fwrite(arr.data(),1,arr.size(),fp);fclose(fp);
  cerr<<n<<" "<<(clock()-t)*1./CLOCKS_PER_SEC<<"s\n";
 }
}
