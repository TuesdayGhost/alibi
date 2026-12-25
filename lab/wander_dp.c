// EXACT expected number of non-foregone looks, random-order gaze ("wander"). O(L^3).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){int L=atoi(v[1]);double**P=malloc((L+1)*sizeof*P),*R=malloc((L+3)*8);
 for(int i=1;i<L+3;i++)R[i]=1.0/i; double prev=0;
 P[1]=calloc(3,8); // prefix sums of N(1,.)=0
 double*A=malloc((L+1)*8);
 printf("# L looks/L local_exponent [2sqrt2-2=%.6f]\n",2*sqrt(2)-2);
 for(int l=2;l<=L;l++){for(int D=0;D<=l;D++)A[D]=0;
  #pragma omp parallel for schedule(static) if(l>200) reduction(+:A[:L+1])
  for(int i=1;i<l;i++){double*p=P[i];int j=l-i;
   #pragma GCC ivdep
   for(int D=1;D<l;D++){int lo=D>j?D-j:0,hi=D<i?D:i;A[D]+=(p[hi+1]-p[lo])*R[hi-lo+1];}}
  double*p=P[l]=malloc((l+2)*8);p[0]=0;double mid=0;
  for(int D=0;D<=l;D++){double n=(D==0||D==l)?0:1+2*A[D]/(l-1);if(D==l/2)mid=n;p[D+1]=p[D]+n;}
  if((l&(l-1))==0){printf("%d %.8f %.6f\n",l,mid/l,prev?log2(mid/prev):0);prev=mid;fflush(stdout);}
 }}
