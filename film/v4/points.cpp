#include "stage.cpp"
extern "C" void locations(float *arr,int n,int W,int H,int id,float *v){
 Stage a{W,H,941,1672,id,v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[10],nullptr,nullptr};
 a.Mth.setup(id);a.actual=v[11];a.ap=v[12];a.width=v[13];a.teeth=v[14];a.tongue=v[15];
 for(int j=0;j<n;j++){V b=a.vert(arr[0],arr[1]);arr[0]=b.x;arr[1]=b.y;arr+=2;}
}
