// EXACT expected number of looks needed to settle an improvised 1-D land, coarse-to-fine gaze.
// Land: l=2^k steps of +-1, D of them down. Improviser: midpoint answer uniform over feasible values.
// N_k(D)=0 if D in {0,l}, else 1 + avg_{D1}(N(D1)+N(D-D1)) ; by symmetry = 1+2 avg N(D1).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){int K=c>1?atoi(v[1]):26;size_t M=((size_t)1<<K)+2;
 double*N=calloc(M,8),*P=malloc((M+1)*8);
 double delta=1-(1+log(log(2)))/log(2); double prev=0;
 printf("# k L looks/L(level pinned) local_exponent  [1-delta=%.6f]\n",1-delta);
 for(int k=1;k<=K;k++){size_t l=(size_t)1<<k,h=l/2;
  P[0]=0;double cc=0;for(size_t i=0;i<=h;i++){double y=N[i]-cc,t=P[i]+y;cc=(t-P[i])-y;P[i+1]=t;}
  for(size_t D=0;D<=l;D++){ if(D==0||D==l){N[D]=0;continue;}
   size_t lo=D>h?D-h:0,hi=D<h?D:h; N[D]=1+2*(P[hi+1]-P[lo])/(double)(hi-lo+1);}
  double q=N[h]; printf("%d %zu %.8f %.6f\n",k,l,q/l,k>1?log2(q/prev):0.0);prev=q;fflush(stdout);}
}
