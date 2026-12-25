# Can someone INSIDE catch the land improvising, knowing nothing about the law's statistics?
# Order test: strip of length l pinned at 0 with a free far end. Look at (a then b) or (b then a), compare joint laws.
# All distributions exact. A land that was already there has order effect exactly 0.
import numpy as np, math
from math import lgamma,exp,log
lc=lambda n,k: lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1) if 0<=k<=n else -1e300
def feas(l,D,i): return max(0,D-(l-i)),min(i,D)
rng=np.random.default_rng(1)
def sir(w,m,trials=4000):
    """Answer law of an improviser that imagines m candidate answers (uniform among possible), then
    picks among them in proportion to how many whole worlds each would leave. m=1: coin-tosser. m->inf: scrupulous."""
    N=len(w); w=w/w.max()
    if m==1 or N==1: return np.ones(N)/N
    if m is math.inf: return w/w.sum()
    # exact in the first candidate, Monte Carlo over the total weight of the other m-1
    idx=rng.integers(0,N,(trials,m-1)); R=w[idx].sum(1)
    p=(w[:,None]/(w[:,None]+R[None,:])).mean(1)*m/N
    return p/p.sum()
def joint(a,b,first,m,cache):
    """P(h_a,h_b) as #down steps (Da,Db) for places a<b on a free-ended strip."""
    J=np.zeros((a+1,b+1))
    def law(key,wf):
        if key not in cache: cache[key]=sir(wf(),m)
        return cache[key]
    if first=='a':
        pa=law(('f',a),lambda:np.exp([lc(a,k)-a*log(2) for k in range(a+1)]))
        r=b-a; pr=law(('f',r),lambda:np.exp([lc(r,k)-r*log(2) for k in range(r+1)]))
        for Da in range(a+1): J[Da,Da:Da+r+1]=pa[Da]*pr
    else:
        pb=law(('f',b),lambda:np.exp([lc(b,k)-b*log(2) for k in range(b+1)]))
        for D in range(b+1):
            lo,hi=feas(b,D,a)
            pa=law(('b',b,D,a),lambda:np.exp([lc(a,k)+lc(b-a,D-k)-lc(b,D) for k in range(lo,hi+1)]))
            J[lo:hi+1,D]=pb[D]*pa
    return J
def chernoff(P,Q):
    s=np.linspace(.02,.98,49); 
    with np.errstate(divide='ignore'): lp,lq=np.log(P),np.log(Q)
    ok=(P>0)&(Q>0); return -min(log(np.exp(t*lp[ok]+(1-t)*lq[ok]).sum()) for t in s)
def looks(C): return log(100)/C if C>1e-15 else math.inf   # repeats for ~1% error
if __name__=='__main__':
    print('span b, imaginings m, total-variation order effect, repeats needed (1% error)')
    for b in(16,64,256):
        for m in(1,2,4,8,16,32,64,128,math.inf):
            c={}; A=joint(b//2,b,'a',m,c); B=joint(b//2,b,'b',m,c)
            C=chernoff(A,B); print(b,m,'%.5f %.4g'%(abs(A-B).sum()/2,looks(C) if m!=math.inf else math.inf),flush=True)
