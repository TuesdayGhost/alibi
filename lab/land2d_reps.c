// 2-D land: heights on an LxL grid, neighbours differ by exactly 1. Feasible set at x given pins:
// {h: max(h_p-d)<=h<=min(h_p+d), right parity} (exact, L1 distance). Improviser: uniform over it.
// Reports share of places that had to be asked (rest were foregone), and roughness.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s;static uint32_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>32;}
static int L;static int*lo,*hi,*q,*qe;
static void pin(int x,int h){ // relax outward while bounds improve
 for(int side=0;side<2;side++){int*a=side?hi:lo,sg=side?1:-1;a[x]=h;int n=0,m=0;q[m++]=x;
  while(n!=m){int c=q[n++];if(n==L*L+1)n=0;int cx=c%L,cy=c/L,v=a[c]+sg;
   int nb[4]={cx?c-1:-1,cx<L-1?c+1:-1,cy?c-L:-1,cy<L-1?c+L:-1};
   for(int i=0;i<4;i++){int y=nb[i];if(y>=0&&(side?a[y]>v:a[y]<v)){a[y]=v;q[m++]=y;if(m==L*L+1)m=0;}}}}}
int main(int c,char**v){int mode=atoi(v[1]);int kmax=atoi(v[2]);const char*nm[]={"walk","survey","wander"};
 double pr=0;for(int k=3;k<=kmax;k++){L=(1<<k)+1;int n=L*L;lo=malloc(4*n);hi=malloc(4*n);q=malloc(4*(n+1));int*o=malloc(4*n);
  int R=k<8?1500:200;double A=0,W=0,A2=0;for(int r=0;r<R;r++){s=88172645463325252ull+r*7919+k*104729+mode;for(int i=0;i<20;i++)rnd();
   for(int i=0;i<n;i++){lo[i]=-1000000;hi[i]=1000000;}
   int m=0;if(mode==0)for(int y=0;y<L;y++)for(int x=0;x<L;x++)o[m++]=y*L+(y&1?L-1-x:x);
   else if(mode==2){for(int i=0;i<n;i++)o[i]=i;m=n;for(int i=n-1;i>0;i--){int j=rnd()%(i+1),t=o[i];o[i]=o[j];o[j]=t;}}
   else for(int st=L-1;st;st/=2){int b=m;for(int y=0;y<L;y+=st)for(int x=0;x<L;x+=st)if(st==L-1||(x/st&1)||(y/st&1))o[m++]=y*L+x;
     for(int i=m-1;i>b;i--){int j=b+rnd()%(i-b+1),t=o[i];o[i]=o[j];o[j]=t;}}
   long ask=0;pin(o[0],0);ask++;for(int i=1;i<n;i++){int x=o[i];if(lo[x]==hi[x])continue;ask++;int N=(hi[x]-lo[x])/2+1;pin(x,lo[x]+2*(rnd()%N));}
   A+=(double)ask/n;A2+=(double)ask/n*ask/n;double mu=0,vv=0;for(int i=0;i<n;i++)mu+=lo[i];mu/=n;for(int i=0;i<n;i++)vv+=(lo[i]-mu)*(lo[i]-mu);W+=sqrt(vv/n);}
  A/=R;W/=R;A2=sqrt((A2/R-A*A)/R);printf("%s L=%d asked=%.5f local_exp=%.4f roughness=%.3f se=%.5f\n",nm[mode],L,A,pr?2+log2(A/pr):0,W,A2);pr=A;fflush(stdout);free(lo);free(hi);free(q);free(o);}}
