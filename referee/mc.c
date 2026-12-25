#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t nx(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline long U(long n){return (long)(((__uint128_t)nx()*n)>>64);}
long L0[1<<20],D0[1<<20];
int main(int c,char**a){double v=atof(a[1]);int k0=atoi(a[2]),k1=atoi(a[3]),st=atoi(a[4]);double budget=atof(a[5]);s[0]=12345;s[1]=6789;for(int i=0;i<50;i++)nx();
double pl=0;for(int K=k0;K<=k1;K+=st){double m=0,m2=0;long R=0;double tot=0;while((tot<budget&&R<200000)||R<4){long sp=0,cnt=0;L0[0]=1L<<K;D0[0]=1L<<(K-1);sp=1;
while(sp){sp--;long l=L0[sp],D=D0[sp];if(D==0||D==l)continue;cnt++;long i;if(v<0)i=1+U(l-1);else{i=(long)floor(v*l+.5);if(i<1)i=1;if(i>l-1)i=l-1;}
long lo=D-l+i>0?D-l+i:0,hi=i<D?i:D;long j=lo+U(hi-lo+1);L0[sp]=i;D0[sp++]=j;L0[sp]=l-i;D0[sp++]=D-j;}
m+=cnt;m2+=(double)cnt*cnt;R++;tot+=cnt;}
m/=R;m2=sqrt((m2/R-m*m)/R)/m;double lg=log2(m);printf("v=%.3f K=%d R=%ld mean=%.6g relse=%.4f local=%.4f +1.5log=%.4f\n",v,K,R,m,m2,(lg-pl)/st,(lg-pl)/st+1.5*log2((double)K/(K-st))/st);pl=lg;}}
