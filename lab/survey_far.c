// Same recursion as survey_dp.c, on a hybrid grid (exact integers to 2^B, geometric after), to L=2^1000.
// For D<=l/2: N_k(D)=1+2/(D+1)*S_{k-1}(D), S=cumulative sum; N_{k-1} symmetric about h/2, h=l/2.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int B=12,J=256; static double *X,*N,*S,*T;static int n0,n;
static int loc(double x){ if(x<=n0)return (int)x; int i=n0+(int)floor((log2(x)-B)*J); if(i<n0)i=n0; while(i+1<n&&X[i+1]<=x)i++; while(X[i]>x)i--; return i;}
static double Sat(double x){ // sum_{d=0}^{x} N(d)
 int i=loc(x); if(x<=n0||i+1>=n) return S[i]; double t=x-X[i],w=X[i+1]-X[i]; double nx=N[i]+(N[i+1]-N[i])*t/w; return S[i]+t*0.5*(N[i]+nx)+0.5*(nx-N[i]);}
int main(int c,char**v){int K=c>1?atoi(v[1]):1000; if(c>2)J=atoi(v[2]); n0=1<<B; n=n0+(K-B+2)*J;
 X=malloc(n*8);N=calloc(n,8);S=calloc(n,8);T=malloc(n*8);
 for(int i=0;i<n;i++)X[i]=i<=n0?i:exp2(B+(double)(i-n0)/J);
 // start from exact level k=1: l=2, N(0)=0,N(1)=1 ; grid stores D<=l/2 only
 double *full=calloc(2*n0+2,8);double*P=malloc((2*n0+3)*8);full[1]=1;double prev=0;
 printf("# k local_exp  alpha_est\n");
 for(int k=2;k<=B+1;k++){int l=1<<k,h=l/2;P[0]=0;for(int i=0;i<=h;i++)P[i+1]=P[i]+full[i];
  for(int D=0;D<=l;D++){int lo=D>h?D-h:0,hi=D<h?D:h;full[D]=(D==0||D==l)?0:1+2*(P[hi+1]-P[lo])/(hi-lo+1);}prev=full[h];}
 // full = level B+1, l=2^(B+1), half range D<=2^B=n0
 for(int i=0;i<=n0;i++)N[i]=full[i];
 double e1=0,lg=log2(prev),one=1; // 'one' = the +1 per look, in rescaled units
 for(int k=B+2;k<=K;k++){ double h=exp2(k-1),q=h/2; int top=n0+(k-2-B)*J; // N valid to X[top]=h/2
  S[0]=N[0];for(int i=1;i<=top;i++){ if(i<=n0)S[i]=S[i-1]+N[i]; else {double w=X[i]-X[i-1];S[i]=S[i-1]+w*0.5*(N[i]+N[i-1])+0.5*(N[i]-N[i-1]);}}
  double Sh=2*S[top]-N[top]; int nt=top+J; int save=n; n=top+1; T[0]=0;
  for(int i=1;i<=nt;i++){double D=X[i],s; if(i<=top)s=S[i]; else {double r=h-D-1; s=r<0?Sh:Sh-Sat(r);} T[i]=one+2*s/(D+1);} T[0]=0;
  n=save; memcpy(N,T,(nt+1)*8); double l2=log2(N[nt]/one),e=l2-lg; lg=l2; {double f=1/N[nt];for(int i=0;i<=nt;i++)N[i]*=f;one*=f;}
  double d=(1+log(log(2)))/log(2)-e, dp=(1+log(log(2)))/log(2)-e1;
  if(k<=27||k%50==0)printf("%d %.8f %.4f\n",k,e,(k>B+3)?log(2)/(1/d-1/dp):0);
  e1=e;}
}
