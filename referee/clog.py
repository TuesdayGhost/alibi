import numpy as np
N=150;KM=1000;M=2**11
I=np.arange(M+1,dtype=float)
g=2.0**(11+np.arange(1,N*(KM-11)+1)/N)
D=np.concatenate([I,g]); lnD=np.log(np.maximum(D,1e-300)); lnD[0]=-1
def idx(k): # index of D=2^k
    return 2**k if k<=11 else M+N*(k-11)
E=np.zeros(len(D));E[1]=1 # l=2
lam=np.e*np.log(2);out={}
for k in range(1,KM-1):
    l=2.0**k;h=idx(k-1) # valid to l/2
    S=np.empty(h+1);m=min(h,M);S[:m+1]=np.cumsum(E[:m+1])
    if h>M:
        inc=np.diff(D[M:h+1])*(E[M:h]+E[M+1:h+1])/2
        S[M+1:]=S[M]+np.cumsum(inc)+(E[M+1:h+1]-E[M])/2
    top=idx(k);tot=2*S[h]-E[h]
    d=D[h+1:top+1];r=l-d-1
    s=np.empty(top+1);s[:h+1]=S
    ls=np.log(np.maximum(S[1:],1e-300))
    v=np.where(r>=1,np.exp(np.interp(np.log(np.maximum(r,1)),lnD[1:h+1],ls)),0.)
    s[h+1:]=tot-v
    E=np.zeros(len(D));E[:top+1]=1+2*s/(D[:top+1]+1);E[0]=0
    out[k+1]=E[top]
for K in [10,20,27]:print(K,out[K])
G=lambda K:np.log(out[K])-K*np.log(lam)
for K in [15,30,60,120,240,480]:
    print(K,"local",np.log2(out[K+1]/out[K]),"beta(K->2K)",-(G(2*K)-G(K))/np.log(2),"R",np.exp(G(K))*K**1.5)
print("exp from 3 pts w/ free beta:")
for K in [60,120,240]:
    A=np.array([[k*np.log(2),np.log(k),1,1/k] for k in (K,2*K,3*K,4*K)]);print(K,np.linalg.solve(A,[np.log(out[k]) for k in (K,2*K,3*K,4*K)])[:2])
