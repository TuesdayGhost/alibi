// EXACT expected looks for a fixed-ratio gaze (first look at fraction v of every unsettled interval)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double **P;static double v;
static double* get(int l){ if(P[l])return P[l]; double*r=malloc((l+2)*8);r[0]=0;
 if(l==1){r[1]=r[2]=0;return P[l]=r;}
 int i=(int)(v*l+.5);if(i<1)i=1;int j=l-i;double*a=get(i),*b=get(j);
 for(int D=0;D<=l;D++){double n=0;if(D&&D<l){int lo=D>j?D-j:0,hi=D<i?D:i;n=1+(a[hi+1]-a[lo]+b[D-lo+1]-b[D-hi])/(hi-lo+1);}r[D+1]=r[D]+n;}
 return P[l]=r;}
int main(int c,char**V){double vs[]={.5,.3,.2,.15,.13,.11,.10,.09,.07,.05,.02,.005};int n=c>1?atoi(V[1]):17;
 printf("# v  looks/L at L=2^10,2^13,2^16..; last local exponent\n");
 for(int t=0;t<12;t++){v=vs[t];printf("%.3f",v);double pr=0,e=0;
  for(int k=n-7;k<=n;k++){int L=1<<k;P=calloc(L+1,sizeof*P);double*r=get(L);double m=r[L/2+1]-r[L/2];
   if((n-k)%3==0)printf(" %.5f",m/L);e=log2(m/pr);pr=m;for(int i=0;i<=L;i++)free(P[i]);free(P);}
  printf("  %.5f\n",e);fflush(stdout);}}
