# After the referee's report: (1) is the wander exponent strictly above 2sqrt2-2? (2) is the best-gaze minimum 0.7949 or 0.7958?
# Same operator, but non-uniform cells: fine near level ground (y=0), coarser in the tail.
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, math
from multiprocessing import Pool
def grid(Y,c0,c1):
    e=[0.]
    while e[-1]<Y: e.append(e[-1]+1/max(c1,c0/(1+2*e[-1])))
    return np.array(e)
def M(v,e):
    hi=.5*np.exp(-e[:-1]); lo=.5*np.exp(-e[1:]); d=np.sqrt(hi*lo)
    a=(np.maximum(0,d-(1-v))/v)[:,None]; b=(np.minimum(v,d)/v)[:,None]
    ov=lambda L,H: np.clip(np.minimum(H,b)-np.maximum(L,a),0,None)
    return (ov(lo,hi)+ov(1-hi,1-lo))/(b-a)
def lam(T):
    A=T.copy(); logs=0;k=1
    for _ in range(15):
        s=A.max(); A/=s; logs=2*(logs+math.log(s)); A=A@A; k*=2
    return math.exp((logs+math.log(A.sum(1).max()))/k)
def job(a):
    v,Y,c0,c1=a; e=grid(Y,c0,c1); y=(e[:-1]+e[1:])/2
    if v=='w':
        q=2**.5-1; x,w=np.polynomial.legendre.leggauss(48); vs=np.concatenate([(x+1)/4,(x+3)/4]); ws=np.concatenate([w,w])/4
        Ms=[(w,t,M(t,e)) for w,t in zip(ws,vs)]; f=lambda P:sum(2*w*t**P*m for w,t,m in Ms); lo,hi=.82,.84
    else:
        p=np.linspace(-.99,2,300001); q=v**p+(1-v)**p-1; q=q[(p+q).argmin()]
        A,B=M(v,e),M(1-v,e); f=lambda P:v**P*A+(1-v)**P*B; lo,hi=(.785,.85) if v<.3 else (.9,.93)
    D=np.exp(q*(y[:,None]-y[None,:])); g=lambda P:lam(f(P)*D)-1
    fl,fh=g(lo),g(hi)
    for _ in range(4):
        m=lo-fl*(hi-lo)/(fh-fl); fm=g(m)
        if fm>0: lo,fl=m,fm
        else: hi,fh=m,fm
    return a,len(y),m
if __name__=='__main__':
    J=[('w',Y,c,k) for Y,c,k in((40,60,8),(80,60,8),(160,60,6),(80,120,12),(160,120,8))]+[(.11,Y,c,k) for Y,c,k in((12,100,20),(25,100,20),(40,100,12),(40,200,20))]+[(v,40,150,16) for v in(.10,.105,.115,.12,.13)]
    with Pool(4) as p:
        for a,n,m in p.imap(job,J): print('gaze %s  Y=%d cells near level %d, tail %d (n=%d)  exponent %.6f'%(*a,n,m),flush=True)
    print('2sqrt2-2 = %.6f'%(2*2**.5-2))
