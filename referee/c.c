#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(){int KM=28;long N=1L<<(KM-2);double*E=calloc(N+2,8),*F=calloc(N+2,8);
// E holds E_l(D), D<=l/2 ; start l=2
E[0]=0;E[1]=1;double prev=0;
for(int k=1;k<KM;k++){long l=1L<<k; // compute E_{2l}(D), D<=l
 double S=0;double last=0;long half=l/2;
 for(long D=0;D<=l;D++){S+=E[D<=half?D:l-D];double e=D?1+2*S/(D+1):0; if(D<=N)F[D]=e; last=e;}
 double*t=E;E=F;F=t; if(k+1>=8)printf("K=%d E=%.8g local=%.5f plus1.5log=%.5f\n",k+1,last,log2(last/prev),log2(last/prev)+1.5*log2((k+1.)/k));prev=last;}
}
