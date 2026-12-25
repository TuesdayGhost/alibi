import numpy as np
from math import lgamma,log
def lC(n,k):return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
xg,wg=np.polynomial.legendre.leggauss(40)
def sir(w,m):
    # output law when m iid uniform draws from len(w) values, choose prop to w
    w=np.asarray(w,float);w=w/w.mean();n=len(w)
    if m==1:return np.ones(n)/n
    # p(x)=m/n * w int phi(t)^(m-1) e^{-tw} dt ; phi=mean e^{-tw}; composite log panels
    e=np.concatenate([[0],np.geomspace(1e-4/m,1e4*max(1,1/w.min()/50),90)])
    t=np.concatenate([(b-a)/2*xg+(a+b)/2 for a,b in zip(e[:-1],e[1:])]);wt=np.concatenate([(b-a)/2*wg for a,b in zip(e[:-1],e[1:])])
    X=np.exp(-np.outer(t,w));phi=X.mean(1)
    p=m/n*w*((wt*phi**(m-1))@X);return p
def brute():
    import itertools
    w=np.array([1,4,6,4,1.]);p=np.zeros(5)
    for c in itertools.product(range(5),repeat=3):
        for i in c:p[i]+=w[i]/sum(w[k] for k in c)/125
    return p,sir(w,3)
print("quadrature vs brute",brute())
def joint(n,m,order):
    # n=L/2; a=downs in first half 0..n, c=downs total 0..2n
    J=np.zeros((n+1,2*n+1));bn=np.exp([lC(n,k) for k in range(n+1)])
    if order=="HE":
        pa=sir(bn,m);pb=sir(bn,m)
        for a in range(n+1):J[a,a:a+n+1]=pa[a]*pb
    else:
        pc=sir(np.exp([lC(2*n,k)-lC(2*n,n) for k in range(2*n+1)]),m)
        for c in range(2*n+1):
            r=np.arange(max(0,c-n),min(c,n)+1);w=np.exp([lC(n,a)+lC(n,c-a)-lC(2*n,n) for a in r]);w=w/w.max()
            J[r,c]=pc[c]*sir(w,m)
    return J
for n in [2,8,32]:
    base=None;prev=None
    for m in [1,2,4,8,16,32,64,128,256]:
        A=joint(n,m,"HE");B=joint(n,m,"EH");k=A>0
        H=1-np.sqrt(A*B).sum(); C=((np.sqrt(A)-np.sqrt(B))**2).sum()/2/((A.sum()+B.sum())/2)
        # Chernoff ~ Bhattacharyya
        chi=((A-B)**2/(A+B+1e-300)).sum()
        if m==1:base=C
        print(f"L={2*n} m={m} sum={A.sum():.8f},{B.sum():.8f} Hell2={C:.4g} symchi={chi:.4g} ratio/m^2={base/C/m**2:.3f}",f"slope={np.log2(prev/C):.3f}" if prev else "");prev=C
