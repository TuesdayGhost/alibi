#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t nx(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline long U(long n){return (long)(((__uint128_t)nx()*n)>>64);}
#define M 700
static double E[M+1][M+2],P[M+1][M+2];long L0[1<<20],D0[1<<20];double v;
static long at(long l){long i=(long)floor(v*l+.5);if(i<1)i=1;if(i>l-1)i=l-1;return i;}
static double av(long i,long l,long D){long lo=D-l+i>0?D-l+i:0,hi=i<D?i:D;long r=l-i;
 return (P[i][hi+1]-P[i][lo]+P[r][D-lo+1]-P[r][D-hi])/(hi-lo+1);}
int main(int c,char**a){v=atof(a[1]);int k0=atoi(a[2]),k1=atoi(a[3]),st=atoi(a[4]);double budget=atof(a[5]);s[0]=99;s[1]=atoi(a[6]);for(int i=0;i<50;i++)nx();
for(long l=1;l<=M;l++){for(long D=1;D<l;D++){double e=0;if(v<0){for(long i=1;i<l;i++)e+=av(i,l,D);e/=l-1;}else e=av(at(l),l,D);E[l][D]=1+e;}
 for(long D=0;D<=l;D++)P[l][D+1]=P[l][D]+E[l][D];}
printf("exact L=8:%g 64:%g 512:%g\n",E[8][4],E[64][32],E[512][256]);double pl=0;
for(int K=k0;K<=k1;K+=st){double m=0,m2=0,tot=0;long R=0;while(tot<budget){double x=0;long sp=1;L0[0]=1L<<K;D0[0]=1L<<(K-1);
while(sp){sp--;long l=L0[sp],D=D0[sp];if(D==0||D==l)continue;tot++;if(l<=M){x+=E[l][D];continue;}x++;long i=v<0?1+U(l-1):at(l);
long lo=D-l+i>0?D-l+i:0,hi=i<D?i:D;long j=lo+U(hi-lo+1);L0[sp]=i;D0[sp++]=j;L0[sp]=l-i;D0[sp++]=D-j;}
m+=x;m2+=x*x;R++;}m/=R;m2=sqrt((m2/R-m*m)/R)/m;double lg=log2(m);
printf("v=%.3f K=%d R=%ld mean=%.6g relse=%.4f local=%.4f +1.5log=%.4f\n",v,K,R,m,m2,(lg-pl)/st,(lg-pl)/st+1.5*log2((double)K/(K-st))/st);pl=lg;}}
