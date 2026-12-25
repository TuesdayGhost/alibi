import numpy as np, itertools, math
from functools import lru_cache
# 8
def law8(n):
    # returns recursion on (tv pairs) sum of min over lives via classes of size, counting multiplicity: generic explicit
    def rec(size,p):
        if size==1: return [p]
        a=(size+1)//2;b=size//2
        t=(p[0]/2,p[0]/2); mi=(p[1]/2,)*2 if a==b else (p[1],0); dr=(p[2]/2,)*2 if a==b else (0,p[2])
        return rec(a,(t[0],mi[0],dr[0]))+rec(b,(t[1],mi[1],dr[1]))
    L=np.array(rec(n,(1.,1.,1.)));tv=lambda i,j:abs(L[:,i]-L[:,j]).sum()/2
    return tv(0,1),tv(0,2),tv(1,2),(L>0).sum(0)
for n in (65536,65537,80193,65535,98304): print(8,n,law8(n))
# 9 brute force n small + formula n=12
rng=np.random.default_rng(1)
def brute(req,n,order):
    worlds=[x for x in range(1<<n) if all(not(x>>i&1) or (x&req[i])==req[i] for i in range(n))]
    tot=0
    def rec(S,k,p):
        nonlocal tot
        if k==n: tot+=p*bin(S[0]).count('1');return
        i=order[k];Y=[x for x in S if x>>i&1];N=[x for x in S if not x>>i&1]
        if Y and N: rec(Y,k+1,p/2);rec(N,k+1,p/2)
        else: rec(Y or N,k+1,p)
    rec(worlds,0,1.);return tot
def formula(req,n):
    anc=[0]*n
    for i in range(n):
        a=req[i]
        for j in range(i):
            if req[i]>>j&1:a|=anc[j]
        anc[i]=a
    f=sum(2.**-(1+bin(a).count('1')) for a in anc)
    b=sum(1-2.**-(1+sum(anc[j]>>i&1 for j in range(n))) for i in range(n));return f,b
err=0
for t in range(150):
    n=7;p=rng.uniform(.1,.5);req=[sum(1<<j for j in range(i) if rng.random()<p) for i in range(n)]
    f,b=formula(req,n);err=max(err,abs(f-brute(req,n,range(n))),abs(b-brute(req,n,range(n-1,-1,-1))))
print('9 formula vs brute max err',err)
eq=0;less=0;D=[];T=20000
for t in range(T):
    p=.1 if t%2 else rng.uniform(.1,.5);req=[sum(1<<j for j in range(i) if rng.random()<p) for i in range(12)]
    f,b=formula(req,12);D.append(b-f);eq+=b==f;less+=b<f
print('9 n=12: ties',eq,'reversals',less,'mean diff',np.mean(D),'P(no edge|.1)',.9**66)
# 9b respondents: miser/dramatist etc not claimed
# 10 symmetrisation
def sy(g,N):
    # DP over k : log-prob counts and KL(P||symmetrised) , plus prob constant
    P=np.array([1.]);E=0.;H=0.
    const=1.
    for m in range(N):
        k=np.arange(m+1);a=np.exp(-np.logaddexp(0,g*(np.log1p(m-k)-np.log1p(k))))
        e=np.where(a>0,a*np.log2(np.maximum(a,1e-300)),0)+np.where(a<1,(1-a)*np.log2(np.maximum(1-a,1e-300)),0)
        E+=(P*e).sum()
        Q=np.zeros(m+2);Q[1:]+=P*a;Q[:-1]+=P*(1-a);P=Q
    k=np.arange(N+1);lC=np.array([math.lgamma(N+1)-math.lgamma(x+1)-math.lgamma(N-x+1) for x in k])/math.log(2)
    ok=P>0;return E-(P[ok]*(np.log2(P[ok])-lC[ok])).sum(),P[0]+P[-1]
for g in (-1,0,.5,.8,1,1.2,2,3,8):
    print(10,g,[(N,)+tuple(round(float(x),5) for x in sy(g,N)) for N in (3,20,100,1000,4000)])
g=np.linspace(-20,20,400001);f=1+3.**g-2.**(g+1);print('sign-change roots',g[:-1][np.sign(f[:-1])!=np.sign(f[1:])])
# 4 edge cases
from heapq import *
def huff(q):
    h=[(x,i,[i]) for i,x in enumerate(q)];heapify(h);d=[0]*len(q);c=len(q)
    while len(h)>1:
        a=heappop(h);b=heappop(h)
        for i in a[2]+b[2]:d[i]+=1
        heappush(h,(a[0]+b[0],c,a[2]+b[2]));c+=1
    return d
def kl(q):
    d=huff(q);return sum(x*(math.log2(x)+l) for x,l in zip(q,d) if x>0)
mx=0
for t in range(20000):
    n=rng.integers(2,12);q=rng.dirichlet([10**rng.uniform(-1.2,1)]*n);q=np.maximum(q,1e-12);q/=q.sum();mx=max(mx,kl(q))
print('4 max KL',mx,'q=(1,0):',kl([1.,0.]))
# 1/2 three lives
for name,first in(('a|bc',{'a':.5,'b':.25,'c':.25}),('c|ab',{'c':.5,'a':.25,'b':.25})):print(1,name,first)
