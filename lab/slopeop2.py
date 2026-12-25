# slopeop.py had a premature-stopping bug (non-normal matrix, slow transients; gave 1.0000 at Y=80).
# Fix: conjugate by exp(q*y) at the saddle q so rows are balanced, then full eigen-solve.
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, math, sys
from multiprocessing import Pool
from slopeop import Mv, free
def lam(M,q,Y):
    n=len(M); y=(np.arange(n)+.5)*Y/n; T=M*np.exp(np.clip(-q*(y[None,:]-y[:,None]),-700,700))
    # repeated squaring => 2^16 effective iterations, no early exit
    logs=0; A=T.copy(); k=1
    for _ in range(16):
        s=np.abs(A).max(); A/=s; logs=2*(logs+math.log(s)); A=A@A; k*=2
    return math.exp((logs+math.log(np.abs(A).sum(1).max()))/k)
def solve(f,q,Y,lo,hi):
    flo=lam(f(lo),q,Y)-1; fhi=lam(f(hi),q,Y)-1
    for _ in range(7):
        m=lo-flo*(hi-lo)/(fhi-flo); fm=lam(f(m),q,Y)-1
        if abs(fm)<1e-9: return m
        if fm>0: lo,flo=m,fm
        else: hi,fhi=m,fm
    return m
def saddle_q(v):
    p=np.linspace(-.99,2,300001); q=v**p+(1-v)**p-1; return q[(p+q).argmin()]
def job(a):
    v,Y=a; n=8*Y
    if v=='w':
        x,w=np.polynomial.legendre.leggauss(40); vs=(x+1)/2; w=w/2; Ms=[Mv(t,Y,n) for t in vs]
        return a,solve(lambda P:sum(2*wi*t**P*m for wi,t,m in zip(w,vs,Ms)),2**.5-1,Y,.75,.9),2*2**.5-2
    A,B=Mv(v,Y,n),Mv(1-v,Y,n); return a,solve(lambda P:v**P*A+(1-v)**P*B,saddle_q(v),Y,.7,1.0),free(v)
if __name__=='__main__':
    J=[(v,Y) for Y in(25,50) for v in(.5,.3,.2,.17,.15,.14,.13,.12,.11,.10,.09,.07,.05,'w')]
    print('gaze Y exponent barrier-free')
    with Pool(3) as p:
        for a,e,f in p.imap(job,J): print(a[0],a[1],'%.5f %.5f'%(e,f),flush=True)
